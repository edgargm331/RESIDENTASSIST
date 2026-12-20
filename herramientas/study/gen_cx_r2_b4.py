"""Generador de Cirugía General R2 Bloque 4: Cirugía de Pared Abdominal Intermedia y Laparoscopía.
Produce apps/study/galeria/cx-r2-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,870–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r2-b4-svg-hernia-inguinal-lap",
        "Reparación laparoscópica de hernia inguinal",
        "Orificio miopectíneo de Fruchaud · TAPP vs. totalmente extraperitoneal · Visión crítica · Zonas de peligro",
        [
            ("Anatomía Posterior", "Orificio miopectíneo de Fruchaud y referencias clave", "Exponer ligamento de Cooper, tracto iliopúbico, vasos epigástricos inferiores, conducto deferente y vasos espermáticos cubriendo fosas directa, indirecta y femoral."),
            ("Visión Crítica", "Nueve pasos de Daes antes de desplegar la malla", "Disecar espacios de Retzius y Bogros, cruzar línea media, reducir sacos y lipomas del cordón, parietalizar elementos del cordón y confirmar plano libre de peritoneo."),
            ("Zonas de Peligro", "Triángulo de la muerte y triángulo del dolor", "Triángulo de la muerte (deferente y vasos espermáticos): vasos ilíacos externos. Triángulo del dolor (lateral): nervios femorocutáneo lateral y genitofemoral. Jamás engrapar."),
            ("Malla y Fijación", "Dimensiones >=10x15 cm y fijación atraumática", "Malla macroporosa de polipropileno >=10x15 cm cubriendo todo el orificio; preferir pegamento de fibrina, malla autofijable o sin fijación salvo defectos mediales >3 cm."),
        ],
        nota="El abordaje laparoscópico es de elección en hernias bilaterales, recidivas tras plastia anterior y en mujeres para explorar sistemáticamente el canal femoral.",
    )
    write_clinical_svg(
        "cx-r2-b4-svg-hernias-ventrales",
        "Hernias ventrales e incisionales intermedias",
        "Clasificación EHS · Optimización preoperatoria · Planos Rives-Stoppa vs. IPOM-plus · Biomateriales",
        [
            ("Clasificación EHS", "Localización anatómica y anchura del defecto", "Línea media M1-M5 (subxifoidea a suprapúbica) y lateral L1-L4; anchura W1 <4 cm, W2 4-10 cm y W3 >10 cm. Define complejidad, abordaje y necesidad de preparación parietal."),
            ("Optimización Preop", "Modificación de riesgo antes de cirugía electiva", "Cese estricto de tabaco >=4 semanas, control glucémico HbA1c <7.5 %, reducción ponderal (IMC <35-40) y toxina botulínica A en pérdida de domicilio o tensión anticipada."),
            ("Planos de Malla", "Retromuscular Rives-Stoppa vs. IPOM-plus", "Sublay retromuscular (Rives-Stoppa) es el estándar abierto por menor infección y recidiva; IPOM-plus cierra el defecto fascial y coloca malla recubierta con traslape >=5 cm."),
            ("Biomateriales", "Selección según plano y grado de contaminación", "Sintética macroporosa de polipropileno/poliéster en campo limpio; malla compuesta antiadherente en contacto visceral; biosintética o biológica en campos contaminados VHWG/CDC."),
        ],
        nota="Cerrar siempre la línea media sin tensión y asegurar traslape mínimo de 5 cm en todas las direcciones reduce significativamente la recidiva y la formación de seroma.",
    )
    write_clinical_svg(
        "cx-r2-b4-svg-abdomen-abierto-sca",
        "Abdomen abierto y síndrome compartimental abdominal",
        "PIA intravesical · HIA grados I-IV (WSACS) · Björck 1A-4 · TPN con tracción fascial dinámica",
        [
            ("Medición PIA / HIA", "Técnica intravesical estandarizada y grados WSACS", "Instilar 25 mL de solución salina en vejiga, decúbito supino, cero en línea axilar media y lectura al final de la espiración. HIA: I 12-15, II 16-20, III 21-25, IV >25 mmHg."),
            ("Diagnóstico SCA", "PIA sostenida >20 mmHg con nueva disfunción orgánica", "Oliguria refractaria, aumento de presión pico ventilatoria e hipoxemia, caída de gasto cardiaco e hipoperfusión esplácnica; tras fallo de manejo médico exige descompresión quirúrgica."),
            ("Escala de Björck", "Estratificación evolutiva del abdomen abierto (1A-4)", "Grado 1 (sin adherencias: 1A limpio, 1B contaminado, 1C fuga entérica), 2 (adherencias en desarrollo), 3 (abdomen congelado) y 4 (fístula enteroatmosférica establecida)."),
            ("Cierre Temporal", "TPN con lámina visceral y tracción fascial dinámica", "Evitar contacto directo de espuma con intestino usando lámina visceral fenestrada (ABThera) más tracción fascial con malla para prevenir retracción lateral y cerrar en <7-10 días."),
        ],
        nota="Cada día adicional de abdomen abierto aumenta el riesgo de fístula enteroatmosférica y pérdida de dominio; priorizar balance hídrico neutro y cierre fascial temprano.",
    )
    write_clinical_svg(
        "cx-r2-b4-svg-fistulas-sowats",
        "Fístulas enterocutáneas y protocolo SOWATS",
        "Clasificación por gasto · Acrónimo FRIENDS · Estabilización SOWATS · Resección definitiva diferida",
        [
            ("Gasto y Pronóstico", "Clasificación diaria y factores FRIENDS", "Bajo <200 mL/d, moderado 200-500 mL/d y alto >500 mL/d. FRIENDS impide cierre espontáneo: cuerpo extraño, radiación, infección/EII, epitelización, neoplasia, obstrucción distal y trayecto <2 cm."),
            ("S-O (Estabilización)", "Control de sepsis y optimización nutricional", "Prioridad cero: drenar abscesos y antibióticos dirigidos. Reposición hidroelectrolítica estricta, soporte enteral si >120-150 cm funcionales o NPT con metas de 25-35 kcal/kg y 1.5-2.0 g/kg proteína."),
            ("W-A (Herida/Mapa)", "Protección cutánea y definición anatómica precisa", "Bolsas colectoras de ostomía, barreras cutáneas y TPN selectiva en heridas complejas; mapear origen, longitud y continuidad distal con fistulografía y tomografía con contraste."),
            ("T-S (Cirugía Final)", "Timing diferido >=3-6 meses y resección en bloque", "Esperar abdomen blando sin adherencias densas, sepsis resuelta y albúmina optimizada (>3.0-3.5 g/dL); realizar resección segmentaria con anastomosis primaria y evitar cierre simple."),
        ],
        nota="Operar de manera prematura una fístula enterocutánea en un abdomen hostil multiplica el riesgo de enterotomías inadvertidas, recurrencia fistulosa y mortalidad.",
    )
    write_clinical_svg(
        "cx-r2-b4-svg-complicaciones-lap",
        "Complicaciones de la cirugía laparoscópica",
        "Acceso seguro · Lesión vascular e intestinal · Embolia por CO2 · Puertos y conversión temprana",
        [
            ("Acceso Seguro", "Veress, Hasson abierto, trocar óptico y punto de Palmer", "Confirmar presión inicial <8-10 mmHg y pruebas de seguridad con Veress; preferir técnica abierta de Hasson o punto de Palmer (hipocondrio izquierdo) ante cicatrices medias previas."),
            ("Lesiones Mayores", "Vascular retroperitoneal e intestinal mecánica o térmica", "En lesión de aorta, ilíacas o cava: dejar el trocar in situ, compresión inmediata, laparotomía media y control vascular. El daño térmico intestinal debuta tardíamente a las 24-72 h."),
            ("Embolia por CO2", "Caída súbita de EtCO2, soplo en rueda de molino y choque", "Detener insuflación y desinflar neumoperitoneo, colocar en posición de Durant (decúbito lateral izquierdo y Trendelenburg), administrar O2 al 100 % y aspirar por catéter venoso central."),
            ("Pared y Conversión", "Vasos epigástricos, hernia de puerto y criterio de seguridad", "Insertar puertos bajo visión directa evitando vasos epigástricos; cerrar fascia en puertos >=10 mm (y >=5 mm en pediatría). Convertir temprano ante anatomía oscura o hemorragia no controlada."),
        ],
        nota="Más de la mitad de las lesiones vasculares y viscerales graves en laparoscopía ocurren durante el acceso inicial; la conversión temprana es una decisión de juicio, nunca un fracaso.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b4-hernia-inguinal-laparoscopica",
            "numero": 1,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Reparación laparoscópica de hernia inguinal",
            "subtitulo": "Anatomía posterior del orificio miopectíneo de Fruchaud, TAPP vs. abordaje totalmente extraperitoneal, visión crítica de Daes, zonas de peligro y fijación atraumática",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Anatomía posterior de Fruchaud, técnicas TAPP y totalmente extraperitoneal, nueve pasos de Daes, triángulos de peligro y fijación atraumática",
            "preguntaInicial": "Un varón de 48 años con hernia inguinal bilateral sintomática y antecedente de plastia anterior derecha hace 6 años acude para reparación laparoscópica: ¿qué referencias definen la visión crítica del orificio miopectíneo, qué zonas prohíben colocar tachuelas y cómo seleccionas la malla y su fijación para prevenir recidiva e inguinodinia crónica?",
            "resumen": {
                "intro": "La reparación laparoendoscópica de la hernia inguinal refuerza integralmente el orificio miopectíneo de Fruchaud desde su cara posterior, cubriendo simultáneamente los sitios directo, indirecto y femoral. Para el residente de segundo año, el reto técnico radica en invertir la orientación anatómica clásica aprendida en cirugía abierta y dominar el espacio preperitoneal. Integrar las guías internacionales de HerniaSurge, los nueve pasos de la visión crítica de Daes y el respeto absoluto a las zonas neurovasculares de peligro reduce drásticamente las recurrencias y el dolor inguinal crónico.",
                "secciones": [
                    {
                        "titulo": "Anatomía laparoscópica posterior del orificio miopectíneo de Fruchaud",
                        "rotulos": [
                            "Orificio miopectíneo",
                            "Hitos óseos y vasculares",
                            "Y invertida y fosas",
                            "Cordón y espacios",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b4-svg-hernia-inguinal-lap",
                            "Mapa posterior del orificio miopectíneo de Fruchaud, visión crítica de Daes, zonas de peligro y dimensiones mínimas de malla.",
                        ),
                        "puntos": [
                            "Desde la vista laparoscópica posterior, toda hernia de la región inguinocrural emerge a través de una única ventana musculofascial denominada orificio miopectíneo de Fruchaud. Está limitado superiormente por el arco del transverso y oblicuo interno, medialmente por el borde lateral del músculo recto abdominal, inferiormente por la rama superior del pubis con el ligamento pectíneo de Cooper y lateralmente por el músculo psoas ilíaco.",
                            "Las referencias fijas que orientan la disección son el ligamento de Cooper en posición inferomedial, el tracto iliopúbico que divide el orificio en un compartimiento superior inguinal y uno inferior femoral, y los vasos epigástricos inferiores que ascienden hacia el recto abdominal. Reconocer la anastomosis vascular aberrante sobre el pubis conocida como corona mortis evita hemorragias venosas o arteriales difíciles de controlar en el espacio retropúbico.",
                            "Los vasos epigástricos inferiores, el conducto deferente en sentido inferomedial y los vasos espermáticos en sentido inferolateral conforman la clásica Y invertida laparoscópica. Esta figura divide el campo en tres fosas herniarias: la fosa directa o medial situada entre los vasos epigástricos y el borde del recto, la fosa indirecta o lateral por fuera de los epigástricos en el anillo inguinal profundo, y el canal femoral por debajo del tracto iliopúbico y medial a la vena ilíaca externa.",
                            "Dos planos avasculares comunican y estructuran la disección posterior: el espacio retropúbico de Retzius medialmente, entre la sínfisis del pubis y la vejiga, y el espacio retroinguinal de Bogros lateralmente, continuo con el retroperitoneo del psoas. En mujeres, el ligamento redondo sustituye al conducto deferente y a los vasos espermáticos; conservarlo o seccionarlo proximalmente al anillo interno facilita una cobertura lisa de la malla sin lesionar la rama genital del genitofemoral.",
                        ],
                    },
                    {
                        "titulo": "Selección del abordaje: TAPP frente a técnica totalmente extraperitoneal",
                        "rotulos": [
                            "Indicaciones preferentes",
                            "Abordaje TAPP",
                            "Técnica extraperitoneal",
                            "Criterios de selección",
                        ],
                        "puntos": [
                            "Las guías HerniaSurge señalan el abordaje laparoendoscópico posterior como preferente en hernias bilaterales, recidivas tras plastia anterior y mujeres, dada la alta frecuencia de hernias femorales ocultas en el sexo femenino. Además reduce el dolor agudo, acelera el retorno laboral y disminuye la inguinodinia crónica en manos entrenadas.",
                            "La técnica transabdominal preperitoneal (TAPP) crea neumoperitoneo intracavitario, permite exploración bilateral completa y levanta un colgajo peritoneal transverso desde la espina ilíaca anterosuperior hasta el ligamento umbilical medial, 3 a 4 cm por encima del defecto. Brinda un campo amplio ideal en hernias grandes o encarceladas, exigiendo un cierre hermético del colgajo.",
                            "La técnica totalmente extraperitoneal diseca directamente el plano preperitoneal posterior a la vaina del recto con disección roma o balón sin entrar a la cavidad peritoneal. Evita adherencias y hernias del colgajo peritoneal, aunque presenta una cámara de trabajo menor, mayor curva de aprendizaje y vulnerabilidad ante desgarros peritoneales.",
                            "Ambos abordajes logran tasas equivalentes de recidiva y dolor crónico en manos experimentadas. Ante prostatectomía radical previa, irradiación pélvica, incisión infraumbilical extensa o contraindicación para anestesia general, el espacio preperitoneal suele estar obliterado y resulta más segura una plastia anterior tipo Lichtenstein.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 52 años presenta abultamiento doloroso en la ingle derecha y antecedente de cirugía umbilical mínima; en el examen físico no se logra diferenciar con certeza entre hernia inguinal indirecta y hernia femoral. ¿Qué abordaje quirúrgico recomiendan las guías HerniaSurge y por qué?",
                            "respuesta": "Se recomienda reparación laparoendoscópica posterior (TAPP o técnica totalmente extraperitoneal), ya que permite visualizar y cubrir directamente el canal femoral junto con los anillos directo e indirecto, reduciendo drásticamente el riesgo de hernia femoral inadvertida o recidivante que ocurre tras abordajes anteriores en mujeres.",
                        },
                    },
                    {
                        "titulo": "Visión crítica del orificio miopectíneo: los nueve pasos de Daes",
                        "rotulos": [
                            "Disección medial y pubis",
                            "Reducción de sacos",
                            "Parietalización lateral",
                            "Verificación final",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación del campo estéril y rigor técnico al introducir e implantar la malla protésica en el espacio preperitoneal.",
                        ),
                        "puntos": [
                            "Inspirada en la visión crítica de seguridad de la colecistectomía, la visión crítica del orificio miopectíneo estandarizada por Daes y Felix exige cumplir nueve pasos antes de desplegar la prótesis para eliminar errores técnicos causantes de recidiva temprana. Los primeros pasos comprenden disecar ampliamente el espacio de Retzius hasta identificar la sínfisis del pubis y el ligamento de Cooper, cruzando la línea media al menos 2 centímetros hacia el lado contralateral para evitar recurrencias mediales.",
                            "A continuación debe descartarse sistemáticamente una hernia directa o femoral oculta limpiando completamente la grasa sobre el ligamento de Cooper y visualizando la vena ilíaca externa en el anillo femoral. En defectos directos grandes, la fascia transversalis redundante se invierte y puede fijarse suavemente al ligamento de Cooper o a la pared anterior para obliterar el espacio muerto y prevenir pseudorecidivas por seroma persistente.",
                            "El paso más crítico en hernias indirectas consiste en disecar el espacio de Bogros lateralmente hasta exponer el músculo psoas y parietalizar minuciosamente los elementos del cordón espermático, separando el peritoneo del conducto deferente y de los vasos espermáticos hasta que el peritoneo descienda por debajo del cruce del deferente sobre los vasos ilíacos. Paralelamente, debe explorarse siempre el canal inguinal en busca de un lipoma del cordón y reducirlo completamente.",
                            "Antes de introducir la prótesis, el cirujano verifica que todo el orificio miopectíneo esté despejado en su totalidad, sin pliegues peritoneales interpuestos ni sangrado activo, y con un bolsillo suficientemente amplio para alojar una malla plana sin arrugas. En defectos inguinoescrotales muy extensos donde la disección distal completa del saco conlleva alto riesgo de orquitis isquémica, es válido transectar el saco en el anillo profundo y dejar su segmento distal abierto.",
                        ],
                    },
                    {
                        "titulo": "Zonas anatómicas de peligro: triángulo de la muerte y triángulo del dolor",
                        "rotulos": [
                            "Triángulo de la muerte",
                            "Triángulo del dolor",
                            "Círculo de la muerte",
                            "Reglas de seguridad",
                        ],
                        "puntos": [
                            "El triángulo de la muerte, descrito por Spaw, es una región triangular de vértice superior en el anillo inguinal profundo, limitada medialmente por el conducto deferente, lateralmente por los vasos espermáticos e inferiormente por el pliegue peritoneal reflejado. En su piso discurren directamente los vasos ilíacos externos (arteria y vena), cuya punción inadvertida con una grapa helicoidal o un instrumento electroquirúrgico provoca hemorragia catastrófica retroperitoneal.",
                            "Inmediatamente lateral al triángulo de la muerte se ubica el triángulo del dolor, limitado superomedialmente por los vasos espermáticos, superolateralmente por el tracto iliopúbico e inferiormente por el borde peritoneal sobre el músculo psoas. A través de esta área cruzan el nervio cutáneo femoral lateral, la rama femoral y la rama genital del nervio genitofemoral, y más profundamente el nervio femoral; cualquier grapa, punto o quemadura térmica en este territorio desencadena neuralgia crónica incapacitante.",
                            "A estas dos zonas clásicas se suma el denominado círculo de la muerte o corona mortis, una arcada anastomótica variable entre los vasos epigástricos inferiores y los vasos obturadores que cruza perpendicularmente sobre el ligamento de Cooper. Su lesión venosa produce sangrado profuso que suele requerir compresión inmediata con gasa laparoscópica, clips hemostáticos precisos o energía bipolar controlada evitando cauterización ciega en profundidad.",
                            "La regla operativa inquebrantable durante la reparación laparoscópica inguinal es no aplicar jamás medios de fijación penetrantes ni electrocauterio monopolar por debajo del tracto iliopúbico ni por detrás de los vasos espermáticos y del deferente. Todo punto o grapa, cuando esté indicado, debe colocarse exclusivamente por encima del tracto iliopúbico, medial a los vasos epigástricos sobre el ligamento de Cooper o en la pared abdominal anterior palpando con la mano externa.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las 24 horas de una reparación TAPP derecha con fijación mediante tackers metálicos, un paciente refiere dolor urente severo y parestesias en la cara anterolateral del muslo derecho que empeoran al extender la cadera. ¿Qué estructura anatómica se lesionó, en qué triángulo ocurrió y cuál es la conducta indicada?",
                            "respuesta": "Se lesionó o atrapó el nervio cutáneo femoral lateral al colocar un tacker por debajo del tracto iliopúbico dentro del triángulo del dolor. Ante neuralgia neurogénica aguda intensa inmediatamente posoperatoria atribuible a fijación mecánica, está indicada la reexploración laparoscópica temprana para retirar la grapa responsable antes de que se cronifique la fibrosis perineural.",
                        },
                    },
                    {
                        "titulo": "Selección de la malla, dimensiones mínimas y fijación atraumática",
                        "rotulos": [
                            "Tamaño mínimo 10x15 cm",
                            "Propiedades del material",
                            "Fijación atraumática",
                            "Cierre peritoneal TAPP",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Manejo cuidadoso de planos tisulares, sutura sin tensión y prevención de atrapamiento nervioso durante la reconstrucción.",
                        ),
                        "puntos": [
                            "Para garantizar un refuerzo duradero de todo el orificio miopectíneo y compensar la contracción cicatricial posoperatoria del biomaterial, las guías HerniaSurge recomiendan utilizar una malla de al menos 10 por 15 centímetros (incluso 12 por 17 centímetros en defectos directos amplios mayores de 3 a 4 centímetros). Una prótesis subdimensionada se desliza progresivamente hacia el defecto bajo la presión intraabdominal y constituye la primera causa técnica de recidiva.",
                            "Se prefieren mallas sintéticas planas, monofilamento, macroporosas (poro mayor de 1 milímetro) de polipropileno o poliéster de peso ligero a mediano (35 a 80 g/m²), que favorecen la integración fibroblástica flexible, disminuyen la sensación de cuerpo extraño y toleran mejor el manejo laparoscópico sin plegarse. La prótesis debe reposar completamente lisa, superando la línea media sobre el pubis y cubriendo el espacio de Bogros hasta la espina ilíaca.",
                            "La fijación traumática rutinaria con tackers metálicos o absorbibles ha perdido vigencia porque la propia presión intraabdominal mantiene la malla adosada como una válvula entre el peritoneo y la pared muscular. En hernias indirectas y directas pequeñas o medianas, no fijar la prótesis o emplear fijación atraumática con sellante de fibrina, cianoacrilato o mallas autofijables con microganchos ofrece igual tasa de recidiva con significativamente menor dolor agudo y crónico; la fijación mecánica se reserva para hernias directas grandes (>3 cm) limitándose estrictamente a zonas seguras.",
                            "Al finalizar una reparación TAPP, el colgajo peritoneal debe cerrarse por completo sin brechas mediante sutura continua absorbible barbada, evitando el uso excesivo de grapas que generen dolor o adherencias. Una brecha peritoneal abierta expone asas de intestino delgado directamente a la malla de polipropileno, predisponiendo a obstrucción intestinal mecánica temprana por hernia interna preperitoneal o erosión entérica tardía.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones posoperatorias y prevención integral de inguinodinia crónica",
                        "rotulos": [
                            "Seroma y hematoma",
                            "Lesión del cordón",
                            "Inguinodinia crónica",
                            "Manejo escalonado",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Estratificación preoperatoria de riesgo de dolor crónico, seguimiento clínico y prevención de complicaciones posoperatorias.",
                        ),
                        "puntos": [
                            "El seroma inguinal es la complicación más común tras plastia laparoscópica, especialmente en defectos directos grandes o sacos escrotales, simulando una recidiva precoz. Su manejo es expectante pues se reabsorbe en 6 a 12 semanas; la punción se evita salvo dolor intenso o compromiso cutáneo por riesgo de infectar la malla.",
                            "El hematoma retroperitoneal, la retención urinaria y la orquitis isquémica por trauma a los vasos espermáticos o plexo pampiniforme se previenen con hemostasia cuidadosa y disección atraumática. En el abordaje totalmente extraperitoneal, un desgarro peritoneal con neumoperitoneo se controla cerrando el orificio y descomprimiendo temporalmente con aguja de Veress.",
                            "La inguinodinia crónica persiste más de 3 meses afectando la vida diaria; sus factores de riesgo son edad joven, sexo femenino, dolor preoperatorio intenso, cirugía por recidiva y fijación con tackers. Se previene evitando cauterio sobre el psoas, respetando la fascia espermática y usando fijación atraumática o ausente.",
                            "Ante dolor posoperatorio debe diferenciarse el origen nociceptivo por malla plegada del neuropático urente en territorio genitofemoral o femorocutáneo lateral. El manejo escalonado incluye analgesia multimodal, neuromoduladores y bloqueos guiados por ultrasonido, reservando retirada de grapas, explantación parcial o neurectomía selectiva para casos refractarios.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa clínica: TAPP frente a técnica totalmente extraperitoneal",
                    "columnas": ["Característica", "TAPP (transabdominal preperitoneal)", "Técnica totalmente extraperitoneal", "Implicación para el R2"],
                    "filas": [
                        ["Acceso al plano", "Entrada peritoneal y creación de colgajo", "Disección directa preperitoneal sin entrar a cavidad", "Elegir según experiencia y antecedentes quirúrgicos"],
                        ["Espacio de trabajo", "Amplio, permite inspección visceral bilateral", "Más estrecho; sensible a desgarros peritoneales", "TAPP facilita hernias grandes o encarceladas"],
                        ["Cierre peritoneal", "Obligatorio y hermético (sutura barbada)", "Solo si ocurre desgarro peritoneal accidental", "Evitar brechas que causen obstrucción intestinal"],
                        ["Malla y fijación", "Malla >=10x15 cm; fijación atraumática preferente", "Malla >=10x15 cm; sin fijación o fibrina", "Fijar solo en defectos directos >3 cm en zona segura"],
                    ],
                },
                "banderas_rojas": [
                    "Colocar grapas helicoidales o electrocauterio por debajo del tracto iliopúbico dentro del triángulo de la muerte o del triángulo del dolor.",
                    "Implantar una malla menor de 10 por 15 centímetros o sin cruzar la línea media en hernias directas, causando recidiva medial precoz.",
                    "Dejar brechas en el colgajo peritoneal tras TAPP que permitan herniación de asas intestinales en contacto con malla descubierta.",
                    "Aspirar rutinariamente un seroma posoperatorio asintomático e inocular infección profunda hacia la prótesis.",
                    "Omitir la exploración sistemática del canal femoral en mujeres o la búsqueda de un lipoma del cordón en hernias indirectas.",
                ],
                "perlas": [
                    "La Y invertida laparoscópica formada por vasos epigástricos inferiores, deferente y vasos espermáticos orienta en segundos las fosas directa, indirecta y femoral.",
                    "Completar los nueve pasos de la visión crítica del orificio miopectíneo de Daes antes de desplegar la malla es el mejor seguro contra la recidiva.",
                    "La parietalización del cordón solo es adecuada cuando el peritoneo desciende libremente por debajo del cruce del deferente con los vasos ilíacos externos.",
                    "En hernias directas grandes mayores de 3 cm, invertir la fascia transversalis y fijar la malla en zona segura sobre Cooper reduce seroma y recidiva.",
                    "Si surge dolor neuropático intenso inmediato en la cara anterolateral del muslo tras fijación mecánica, la reexploración temprana para retirar la grapa cambia el pronóstico.",
                    "En cirugía pélvica previa o irradiación con fibrosis preperitoneal densa, la reparación abierta anterior de Lichtenstein es una alternativa más segura que insistir por vía posterior.",
                ],
            },
            "guion": {
                "entrada": "En este primer tema del bloque de pared abdominal intermedia para Cirugía General R2 vamos a invertir la perspectiva clásica de la ingle para dominar la reparación laparoscópica posterior del orificio miopectíneo de Fruchaud, comparando el abordaje TAPP con la técnica totalmente extraperitoneal.",
                "puentes": [
                    "Primero ubicaremos cada referencia anatómica posterior de la Y invertida y los espacios de Retzius y Bogros.",
                    "Ahora compararemos las indicaciones y ventajas operativas del abordaje TAPP frente a la técnica totalmente extraperitoneal.",
                    "Revisemos la visión crítica del orificio miopectíneo de Daes en nueve pasos obligatorios antes de colocar la prótesis.",
                    "Identifiquemos con precisión el triángulo de la muerte, el triángulo del dolor y la corona mortis para operar sin lesiones catastróficas.",
                    "Pasemos a las reglas de oro de la prótesis: dimensiones mínimas de diez por quince centímetros, fijación atraumática y cierre peritoneal hermético.",
                    "Cerraremos con el manejo juicioso del seroma y las estrategias actuales para prevenir y abordar la inguinodinia crónica.",
                ],
                "cierre": "Cuando dominas la anatomía posterior, respetas los triángulos de peligro y aplicas la visión crítica de Daes con fijación atraumática, la reparación laparoscópica inguinal se convierte en una cirugía segura, elegante y reproducible.",
            },
            "tarjetas": [
                card("¿Qué tres estructuras anatómicas conforman la Y invertida en la vista laparoscópica posterior de la ingle?", "Los vasos epigástricos inferiores hacia arriba, el conducto deferente en sentido inferomedial y los vasos espermáticos en sentido inferolateral."),
                card("¿Qué estructura anatómica divide el orificio miopectíneo de Fruchaud en compartimiento inguinal superior y compartimiento femoral inferior?", "El tracto iliopúbico, prolongación profunda aponeurótica paralela al ligamento inguinal que separa el plano seguro superior de las zonas de peligro inferiores."),
                card("¿En qué tres escenarios clínicos recomiendan preferentemente las guías HerniaSurge el abordaje laparoendoscópico posterior de la hernia inguinal?", "En hernias inguinales bilaterales, en recidivas tras reparación abierta anterior y en mujeres para descartar y cubrir simultáneamente hernias femorales."),
                card("¿Cuál es la diferencia fundamental de acceso entre la técnica TAPP y la técnica totalmente extraperitoneal?", "TAPP ingresa a la cavidad peritoneal y crea un colgajo peritoneal que luego debe cerrarse, mientras la técnica totalmente extraperitoneal diseca directo el plano preperitoneal sin abrir peritoneo."),
                card("¿Qué estructura vascular aberrante cruza el ligamento de Cooper y puede causar hemorragia severa en la disección del espacio de Retzius?", "La corona mortis, una anastomosis venosa o arterial entre el sistema epigástrico inferior y el obturador sobre la rama superior del pubis."),
                card("¿Qué límites definen el triángulo de la muerte de Spaw y qué vasos críticos alberga en su piso?", "Está limitado medialmente por el conducto deferente, lateralmente por los vasos espermáticos e inferiormente por el peritoneo reflejado; contiene la arteria y vena ilíacas externas."),
                card("¿Qué límites definen el triángulo del dolor laparoscópico y qué nervios se encuentran en riesgo al engrapar en esa zona?", "Está limitado por los vasos espermáticos medialmente y el tracto iliopúbico superolateralmente; contiene el nervio cutáneo femoral lateral, el genitofemoral y, más profundo, el nervio femoral."),
                card("¿En qué consiste la parietalización del cordón dentro de los nueve pasos de la visión crítica de Daes?", "En separar el peritoneo del conducto deferente y de los vasos espermáticos hasta que el peritoneo descienda por debajo del cruce del deferente sobre los vasos ilíacos, evitando recidiva bajo el borde inferior de la malla."),
                card("¿Cuáles son las dimensiones mínimas recomendadas por HerniaSurge para la malla en reparación inguinal laparoscópica?", "Al menos 10 por 15 centímetros (ampliable a 12 por 17 centímetros en defectos directos grandes >3–4 cm) para cubrir completamente el orificio miopectíneo con traslape suficiente."),
                card("¿Cuándo está justificada la fijación mecánica de la malla en hernia inguinal laparoscópica y en qué zonas se permite?", "Principalmente en hernias directas grandes mayores de 3 centímetros; solo se permite por encima del tracto iliopúbico, sobre el ligamento de Cooper y medial a los vasos epigástricos, prefiriendo fijación atraumática siempre que sea posible."),
                card("¿Qué complicación grave puede provocar un cierre incompleto del colgajo peritoneal tras una reparación TAPP?", "Herniación interna de intestino delgado hacia el espacio preperitoneal con obstrucción intestinal aguda o adherencias y erosión entérica por contacto directo con malla sintética descubierta."),
                card("¿Cuál es la conducta de primera línea ante un seroma inguinal posoperatorio asintomático tras plastia laparoscópica?", "Manejo expectante con observación y tranquilidad al paciente, pues suele reabsorberse en 6 a 12 semanas; evitar punciones innecesarias que puedan infectar la malla."),
            ],
            "preguntas": [
                preg(
                    "Durante una reparación TAPP izquierda, el residente identifica los vasos epigástricos inferiores y observa un defecto herniario situado medial a estos vasos y por encima del tracto iliopúbico. ¿Qué tipo de hernia corresponde a esa localización?",
                    [
                        "Hernia inguinal directa",
                        "Hernia inguinal indirecta",
                        "Hernia femoral o crural",
                        "Hernia obturatriz intrapélvica",
                    ],
                    0,
                    "En la vista posterior, las hernias directas protruyen en la fosa medial entre los vasos epigástricos inferiores y el borde lateral del recto, siempre por encima del tracto iliopúbico.",
                ),
                preg(
                    "Un varón de 56 años con antecedente de prostatectomía radical abierta hace 4 años acude por hernia inguinal izquierda primaria sintomática. ¿Cuál es el abordaje más seguro y recomendado?",
                    [
                        "Técnica totalmente extraperitoneal obligatoria con balón disector",
                        "Reparación abierta anterior tipo Lichtenstein por fibrosis esperada del espacio preperitoneal",
                        "Cierre simple laparoscópico del anillo sin malla",
                        "Colocación intraperitoneal de malla de polipropileno simple sin recubrimiento",
                    ],
                    1,
                    "Tras cirugía retropúbica mayor como prostatectomía radical existe cicatrización densa en el espacio de Retzius con alto riesgo de lesión vesical o vascular; la plastia anterior abierta de Lichtenstein es el abordaje recomendado.",
                ),
                preg(
                    "Al completar los nueve pasos de la visión crítica del orificio miopectíneo de Daes en una hernia indirecta derecha, ¿qué hallazgo adicional en el conducto inguinal debe buscarse y reducirse siempre para evitar síntomas persistentes o pseudorecidiva?",
                    [
                        "Un divertículo de Meckel deslizado en el espacio de Retzius",
                        "El ligamento umbilical mediano o uraco",
                        "Un lipoma del cordón espermático",
                        "La aponeurosis del oblicuo externo anterior",
                    ],
                    2,
                    "Los lipomas del cordón son frecuentes y, si no se reducen durante la disección del anillo profundo, causan abultamiento doloroso persistente interpretado como recidiva herniaria.",
                ),
                preg(
                    "Durante la colocación de una prótesis laparoscópica se dispara una grapa helicoidal inferior al tracto iliopúbico y lateral a los vasos espermáticos. ¿Qué estructura nerviosa tiene mayor probabilidad de lesión produciendo disestesia en la cara anterolateral del muslo?",
                    [
                        "Nervio obturador medial",
                        "Nervio pudendo interno",
                        "Nervio iliohipogástrico superficial",
                        "Nervio cutáneo femoral lateral en el triángulo del dolor",
                    ],
                    3,
                    "El nervio cutáneo femoral lateral cruza sobre el músculo psoas dentro del triángulo del dolor, inferior al tracto iliopúbico y lateral a los vasos espermáticos.",
                ),
                preg(
                    "¿Cuál de los siguientes enunciados describe correctamente las dimensiones mínimas y características ideales de la malla en reparación inguinal laparoscópica según las guías HerniaSurge?",
                    [
                        "Malla sintética macroporosa plana de al menos 10 por 15 centímetros cubriendo todo el orificio miopectíneo",
                        "Malla microporosa pesada de 6 por 8 centímetros recortada con ventana para el cordón",
                        "Malla biológica absorbible de 8 por 10 centímetros fijada con diez grapas metálicas",
                        "Malla doble capa recubierta de 7 por 12 centímetros suturada al músculo psoas",
                    ],
                    0,
                    "Las guías HerniaSurge recomiendan malla sintética monofilamento macroporosa sin hendidura de al menos 10x15 cm para asegurar cobertura completa y evitar migración.",
                ),
                preg(
                    "Durante la disección medial sobre la rama superior del pubis en el espacio de Retzius aparece un sangrado venoso pulsátil intenso procedente de un vaso que cruza perpendicularmente el ligamento de Cooper. ¿Qué estructura se ha lesionado?",
                    [
                        "Vena mesentérica inferior",
                        "Corona mortis (anastomosis epigástrica-obturatriz)",
                        "Arteria ilíaca interna proximal",
                        "Vena epigástrica superficial",
                    ],
                    1,
                    "La corona mortis es una conexión vascular variable entre vasos epigástricos inferiores y obturadores que cruza el ligamento de Cooper y requiere hemostasia controlada sin cauterización ciega profunda.",
                ),
                preg(
                    "Una mujer de 44 años presenta hernia inguinal unilateral primaria sintomática sin cirugías pélvicas previas. ¿Por qué las guías HerniaSurge prefieren un abordaje laparoendoscópico posterior en esta paciente?",
                    [
                        "Porque las mujeres no toleran mallas en el plano anterior",
                        "Porque el abordaje laparoscópico evita siempre el uso de anestesia general",
                        "Porque permite identificar y cubrir de manera sistemática hernias femorales ocultas concomitantes",
                        "Porque elimina la necesidad de disecar el espacio de Bogros",
                    ],
                    2,
                    "Las mujeres tienen una incidencia significativamente mayor de hernia femoral primaria o concomitante, cuyo diagnóstico físico es difícil y se resuelve integralmente con cobertura posterior del orificio miopectíneo.",
                ),
                preg(
                    "Un paciente sometido a reparación TAPP por hernia indirecta mediana sin complicaciones desarrolla a los 5 días una tumoración inguinal blanda, fluctuante, indolora, sin eritema ni fiebre. ¿Cuál es la conducta clínica más adecuada?",
                    [
                        "Reexploración laparoscópica urgente por recidiva precoz confirmada",
                        "Punción y aspiración repetida en consultorio cada 48 horas",
                        "Inicio inmediato de vancomicina intravenosa por infección de malla",
                        "Conducta expectante con tranquilización y vigilancia, pues corresponde a seroma autolimitado",
                    ],
                    3,
                    "El seroma posoperatorio asintomático es benigno y suele resolverse espontáneamente en 6 a 12 semanas; la aspiración innecesaria aumenta el riesgo de infectar la prótesis.",
                ),
            ],
            "caso": {
                "titulo": "Quirófano R2: reparación laparoscópica segura en hernia inguinal bilateral",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 49 años con hernia inguinal bilateral sintomática (directa derecha grande de 4 cm e indirecta izquierda mediana), sin cirugías abdominales previas y apto para anestesia general. ¿Qué estrategia quirúrgica eliges según las guías HerniaSurge?",
                        "opciones": [
                            {"t": "Reparación abierta anterior bilateral simultánea por ser superior en dolor crónico y recuperación", "ok": False, "ir": "n1", "fb": "Incorrecto: en hernias bilaterales primarias sin contraindicación, el abordaje laparoendoscópico ofrece menor dolor, recuperación más rápida y trata ambos lados por los mismos puertos."},
                            {"t": "Reparación laparoendoscópica posterior bilateral (TAPP o técnica totalmente extraperitoneal) con mallas macroporosas >=10x15 cm", "ok": True, "ir": "n2", "fb": "Elección impecable: indicación clase A de HerniaSurge para hernia inguinal bilateral primaria."},
                            {"t": "Reparación con cierre tisular puro sin malla por ambos lados para evitar cuerpo extraño", "ok": False, "ir": "n1", "fb": "Inadecuado: las plastias sin malla presentan tasas inaceptablemente altas de recidiva en defectos bilaterales y directos grandes."},
                        ],
                    },
                    "n2": {
                        "texto": "Inicias abordaje TAPP. En el lado izquierdo ya disecaste el espacio de Retzius y el ligamento de Cooper, pero al reducir el saco indirecto observas un acúmulo adiposo que penetra el anillo profundo junto al cordón y el peritoneo aún cubre el cruce del deferente sobre los vasos ilíacos. ¿Cuál es el siguiente paso obligatorio antes de colocar la malla?",
                        "opciones": [
                            {"t": "Desplegar la malla de inmediato para acortar tiempo quirúrgico y fijarla con grapas sobre el psoas", "ok": False, "ir": "n2", "fb": "Doblemente peligroso: omitir la visión crítica causa recidiva y engrapar sobre el psoas lesiona los nervios del triángulo del dolor."},
                            {"t": "Reducir el lipoma del cordón y completar la parietalización del deferente y vasos espermáticos hasta cumplir los nueve pasos de Daes", "ok": True, "ir": "n3", "fb": "Correcto: completar la visión crítica del orificio miopectíneo y retirar el lipoma previene recidiva inferior y dolor persistente."},
                            {"t": "Seccionar los vasos espermáticos para facilitar el despliegue de la malla sin pliegues", "ok": False, "ir": "n2", "fb": "Error grave: compromete la irrigación testicular provocando orquitis isquémica y atrofia testicular."},
                        ],
                    },
                    "n3": {
                        "texto": "En el lado derecho el defecto directo mide 4 cm. Ya invertiste la fascia transversalis y desplegaste una malla de 12x15 cm cruzando la línea media. ¿Cómo ejecutas la fijación y el cierre final con seguridad?",
                        "opciones": [
                            {"t": "Fijar con sellante de fibrina o mínimos puntos/grapas solo en zona segura (Cooper y por encima del tracto iliopúbico) evitando ambos triángulos de peligro, seguido de cierre peritoneal continuo hermético", "ok": True, "ir": "fin", "fb": "Técnica magistral: estabilizas el defecto directo grande sin lesionar vasos ilíacos ni nervios y aíslas completamente la malla del intestino."},
                            {"t": "Aplicar una corona de grapas metálicas alrededor de todo el borde inferior de la malla incluyendo el psoas y vasos ilíacos", "ok": False, "ir": "n3", "fb": "Error catastrófico: viola el triángulo de la muerte y el triángulo del dolor con riesgo de sangrado masivo o inguinodinia severa."},
                            {"t": "Dejar abierto el colgajo peritoneal para evitar seroma posoperatorio", "ok": False, "ir": "n3", "fb": "Riesgo severo: expone el intestino delgado a la malla sintética y provoca hernia interna preperitoneal con obstrucción intestinal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia. Aplicaste indicaciones HerniaSurge, los nueve pasos de Daes, protección estricta de los triángulos de peligro y cierre peritoneal seguro.",
                    },
                },
            },
            "guias": [
                {"nombre": "HerniaSurge Group — Update of the International HerniaSurge Guidelines for Groin Hernia Management (Stabilini C et al., BJS Open)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37669460/"},
                {"nombre": "HerniaSurge Group — International Guidelines for Groin Hernia Management (Hernia)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29862398/"},
                {"nombre": "Daes J, Felix E — Critical View of the Myopectineal Orifice (Ann Surg)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27984213/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b4-hernias-ventrales-incisionales",
            "numero": 2,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Hernias ventrales e incisionales intermedias",
            "subtitulo": "Clasificación EHS (M1–M5, L1–L4, W1–W3), optimización preoperatoria, planos de malla (Rives-Stoppa vs. IPOM-plus), biomateriales VHWG y prevención de seroma e infección",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación EHS de hernias ventrales, optimización preoperatoria, planos retromuscular Rives-Stoppa e IPOM-plus y selección de biomateriales",
            "preguntaInicial": "Un paciente diabético con hemoglobina glucosilada de 8.9 %, fumador activo y portador de una hernia incisional media M3 de 7 cm de anchura (W2) solicita cirugía electiva el próximo mes: ¿cómo estratificas el defecto según la EHS, qué metas de optimización debes exigir antes de operar y qué plano y tipo de malla ofrecen menor recidiva e infección?",
            "resumen": {
                "intro": "Las hernias ventrales primarias e incisionales representan un reto diario en cirugía intermedia, pues 15 a 20 por ciento de las laparotomías medias desarrollan una hernia incisional y cada fallo endurece la pared. El cirujano R2 debe clasificar el defecto con el sistema de la Sociedad Europea de Hernia, optimizar los factores modificables antes de operar y elegir con precisión el plano anatómico —Rives-Stoppa frente a IPOM-plus— y el biomaterial adecuado para cada grado de contaminación.",
                "secciones": [
                    {
                        "titulo": "Clasificación EHS de hernias primarias e incisionales y planeación por tomografía",
                        "rotulos": [
                            "Primarias vs. incisionales",
                            "Zonas M1–M5 y L1–L4",
                            "Anchura W1, W2 y W3",
                            "Valor de la TC",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b4-svg-hernias-ventrales",
                            "Clasificación EHS, metas de optimización preoperatoria, planos anatómicos de malla y criterios de biomateriales.",
                        ),
                        "puntos": [
                            "La clasificación de la Sociedad Europea de Hernia (EHS) separa estrictamente las hernias ventrales primarias (epigástricas, umbilicales, de Spiegel y lumbares, clasificadas por diámetro en pequeñas <2 cm, medianas 2–4 cm y grandes >4 cm) de las hernias incisionales secundarias a cicatrices previas, ya que estas últimas conllevan alteración estructural de la matriz de colágeno, adherencias viscerales y tasas mucho más altas de complicación.",
                            "Las hernias incisionales se mapean topográficamente en cinco zonas de la línea media: M1 subxifoidea, M2 epigástrica, M3 umbilical (3 cm por encima y por debajo del ombligo), M4 infraumbilical y M5 suprapúbica. Las hernias laterales se dividen en cuatro zonas fuera del borde lateral de la vaina de los rectos: L1 subcostal, L2 de flanco, L3 ilíaca y L4 lumbar; los defectos cercanos a rebordes óseos (M1, M5, L1, L3) dificultan lograr un traslape protésico seguro.",
                            "La dimensión transversal máxima del defecto fascial —o distancia entre bordes más externos si existen múltiples orificios en queso suizo— define la categoría de anchura: W1 menor de 4 centímetros, W2 entre 4 y 10 centímetros y W3 mayor de 10 centímetros. Este parámetro predice mejor que la longitud la probabilidad de lograr cierre primario de la línea media o la necesidad de técnicas avanzadas como la liberación del músculo transverso abdominal.",
                            "En toda hernia incisional intermedia (W2 o W3), recurrente, lateral o en paciente obeso, la tomografía computarizada abdominopélvica preoperatoria es indispensable. Permite medir con exactitud la anchura fascial real, identificar defectos ocultos satélites, evaluar la calidad y atrofia de los músculos rectos, cuantificar el volumen del saco frente a la cavidad abdominal para detectar pérdida de domicilio y reconocer mallas previas.",
                        ],
                    },
                    {
                        "titulo": "Optimización preoperatoria modificable y preparación de la pared abdominal",
                        "rotulos": [
                            "Cese de tabaquismo",
                            "Control glucémico",
                            "Peso y nutrición",
                            "Toxina botulínica A",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Estrategia estructurada de prehabilitación médica y control metabólico previo a reconstrucción electiva de pared abdominal.",
                        ),
                        "puntos": [
                            "En cirugía electiva de hernia incisional, operar sin prehabilitación triplica el riesgo de necrosis cutánea, infección de sitio quirúrgico y pérdida de malla. Suspender totalmente tabaco y nicotina al menos 4 semanas antes (idealmente 6–8 semanas) revierte la vasoconstricción microvascular y mejora la síntesis de colágeno.",
                            "La hiperglucemia crónica deteriora la función leucocitaria y multiplica las infecciones protésicas profundas. Las guías EHS recomiendan diferir la cirugía electiva hasta lograr hemoglobina glucosilada (HbA1c) menor de 7.5 % (idealmente <7.0 %), manteniendo glucemias perioperatorias por debajo de 180 mg/dL.",
                            "La obesidad mórbida eleva la presión intraabdominal crónica, la tensión del cierre y la incidencia de seroma e infección; se indica reducción ponderal buscando IMC <35 kg/m² (al menos <40 kg/m²), corrigiendo además desnutrición proteica e hipoalbuminemia.",
                            "En defectos grandes con retracción lateral o pérdida de domicilio (>20–25 % del volumen abdominal), la inyección ecoguiada de toxina botulínica A en los músculos oblicuos y transverso 4 semanas antes induce parálisis flácida reversible que elonga la pared lateral y permite cerrar la línea media con menor tensión.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 58 años con hernia incisional M3 W2 (6.5 cm) asintomática salvo molestia leve presenta IMC de 41 kg/m², HbA1c de 9.2 % y fuma 15 cigarrillos diarios. ¿Cuál es la conducta preoperatoria apropiada?",
                            "respuesta": "Diferir la cirugía electiva e iniciar prehabilitación obligatoria durante al menos 4 a 12 semanas: suspensión total de tabaco mínimo 4 semanas antes, optimización diabetológica hasta HbA1c <7.5 % y programa de descenso ponderal (meta IMC <35–40 kg/m²), vigilando únicamente signos de alarma de encarcelación.",
                        },
                    },
                    {
                        "titulo": "Planos anatómicos de colocación de malla: onlay, inlay, sublay y preperitoneal",
                        "rotulos": [
                            "Onlay e inlay",
                            "Sublay Rives-Stoppa",
                            "Plano preperitoneal",
                            "Ventaja biomecánica",
                        ],
                        "puntos": [
                            "El plano de implantación de la prótesis determina tanto la resistencia biomecánica como el riesgo infeccioso. La colocación onlay (suprafascial, sobre la vaina anterior de los rectos) es técnicamente rápida pero exige amplios colgajos subcutáneos con desvascularización cutánea, generando altas tasas de seroma, necrosis de bordes e infección de malla; la colocación inlay (en puente unida únicamente a los bordes del defecto sin cubrir fascia sana) presenta tasas inaceptables de recidiva y se reserva solo a situaciones extremas de rescate.",
                            "La reparación retromuscular o sublay descrita por Rives y Stoppa constituye el estándar de oro en cirugía abierta para hernias incisionales de línea media W1 a W3. Consiste en incidir la hoja posterior de la vaina de los rectos cerca de la línea alba, disecar el espacio avascular posterior al vientre muscular del recto hasta la línea semilunar preservando los paquetes neurovasculares perforantes, cerrar la vaina posterior para aislar las vísceras, colocar una malla sintética amplia y cerrar finalmente la vaina anterior reconstruyendo la línea alba.",
                            "El plano preperitoneal verdadero —situado entre el peritoneo y la fascia transversalis— comparte los beneficios protectores del sublay y resulta especialmente útil en hernias umbilicales pequeñas, epigástricas, subxifoideas o suprapúbicas donde ya no existe vaina posterior por debajo de la línea arcuata de Douglas. En esta región inferior la malla puede extenderse ampliamente dentro del espacio de Retzius y fijarse incluso al ligamento de Cooper para evitar recidivas bajas.",
                            "Desde el punto de vista fisiológico, los planos retromuscular y preperitoneal aprovechan el principio de la ley de Pascal: la propia presión intraabdominal empuja la malla contra la cara posterior de la musculatura abdominal en lugar de desprenderla. Además, el contacto íntimo con el músculo recto altamente vascularizado promueve una rápida integración fibroblástica, reduce la infección profunda y mantiene la prótesis totalmente separada de la piel y del intestino.",
                        ],
                    },
                    {
                        "titulo": "Reparación laparoscópica IPOM-plus, cierre fascial y traslape protésico",
                        "rotulos": [
                            "Concepto IPOM-plus",
                            "Cierre del defecto",
                            "Traslape >=5 cm",
                            "Fijación y límites",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de aproximación fascial sin tensión y reconstrucción de la línea media para restaurar la dinámica parietal.",
                        ),
                        "puntos": [
                            "La técnica laparoscópica intraperitoneal onlay con cierre del defecto fascial, conocida como IPOM-plus, está indicada principalmente en hernias primarias e incisionales pequeñas a intermedias (generalmente W1 y W2 seleccionadas menores de 8 cm), en pacientes con obesidad moderada donde la mínima invasión reduce drásticamente la infección de herida quirúrgica, y en defectos múltiples en queso suizo a lo largo de una laparotomía previa.",
                            "A diferencia del IPOM puente antiguo sin cierre, el componente plus incorpora la sutura primaria del defecto fascial —intracorpórea o transfascial asistida con aguja pasahilos disminuyendo la presión del neumoperitoneo a 8 mmHg— antes de fijar la malla recubierta. Cerrar la línea media reduce significativamente la formación de seromas, evita el abultamiento paradójico (bulging), mejora el área de contacto prótesis-pared y restablece la función biomecánica de los músculos rectos.",
                            "Tanto en cirugía abierta Rives-Stoppa como en IPOM-plus, la malla debe proporcionar un traslape mínimo de 5 centímetros en todas las direcciones más allá de los bordes del defecto cerrado (e idealmente una relación de área malla-defecto superior a 16:1 en defectos medianos). Un traslape insuficiente permite que la malla se invagine dentro de la brecha fascial ante aumentos súbitos de presión al toser o incorporarse.",
                            "En IPOM-plus la fijación suele realizarse mediante doble corona de tackers absorbibles combinada o no con puntos transfasciales estratégicos, evitando colocar tachuelas cerca del diafragma (riesgo de taponamiento cardiaco), del nervio ilioinguinal o sobre vasos epigástricos. Hoy en día, las técnicas laparoscópicas extraperitoneales extendidas buscan emular el plano Rives-Stoppa sin dejar prótesis ni tackers dentro de la cavidad abdominal, reduciendo dolor crónico y adherencias viscerales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una reparación laparoscópica de una hernia incisional umbilical de 5 cm de anchura por 6 cm de longitud en un paciente con IMC de 34 kg/m², ¿por qué prefieres IPOM-plus en lugar de IPOM puente y qué tamaño mínimo de malla recubierta debes seleccionar?",
                            "respuesta": "IPOM-plus cierra la brecha fascial antes de colocar la malla, lo que disminuye seroma, abultamiento paradójico y recidiva, además de restaurar la línea media. Con un defecto de 5x6 cm y traslape mínimo de 5 cm por cada lado, se requiere una malla compuesta antiadherente de al menos 15 por 16 centímetros.",
                        },
                    },
                    {
                        "titulo": "Selección de biomateriales según contaminación (VHWG/CDC) y plano anatómico",
                        "rotulos": [
                            "Sintéticas macroporosas",
                            "Recubiertas antiadherentes",
                            "Campos contaminados",
                            "Biosintéticas y biológicas",
                        ],
                        "puntos": [
                            "En campos limpios (clase I del CDC o grado 1–2 del Ventral Hernia Working Group) cuando la malla queda aislada de las vísceras en posición retromuscular o preperitoneal, la prótesis de elección es una malla sintética permanente, monofilamento, macroporosa (poro >1 mm) de polipropileno o poliéster de densidad media. Su arquitectura permite la penetración de macrófagos y fibroblastos, logrando una resistencia definitiva a bajo costo.",
                            "Cuando la prótesis queda inevitablemente en contacto directo con asas intestinales —como ocurre en el abordaje IPOM-plus— está estrictamente contraindicado usar polipropileno simple descubierto por el alto riesgo de adherencias firmes, obstrucción intestinal y fístula enterocutánea. En este plano deben utilizarse mallas compuestas o recubiertas con barrera antiadherente visceral (colágeno absorbible, hidrogel, celulosa oxidada o ePTFE microporoso) orientando con precisión la cara lisa hacia las vísceras.",
                            "En escenarios limpios-contaminados o contaminados (clase II–III del CDC, apertura controlada del tracto gastrointestinal, cierre simultáneo de estoma o retiro de malla infectada previa), la evidencia contemporánea demuestra que las mallas sintéticas macroporosas de polipropileno colocadas en plano retromuscular bien vascularizado ofrecen menores tasas de recidiva y costos muy inferiores frente a las mallas biológicas, con un perfil de infección comparable cuando el foco séptico está controlado.",
                            "Las mallas biosintéticas lentamente absorbibles (polímeros como poli-4-hidroxibutirato o ácido poliglicólico-carbonato de trimetileno) y las matrices dérmicas biológicas (porcina, bovina o humana acelular) representan alternativas en campos muy contaminados o sucios (grado 3–4 VHWG) donde se desea evitar un cuerpo extraño permanente. No obstante, las mallas biológicas sufren degradación enzimática progresiva que conlleva mayores tasas de recurrencia a mediano plazo, por lo que no deben emplearse como puente definitivo.",
                        ],
                    },
                    {
                        "titulo": "Prevención y manejo de seroma, infección de malla y recurrencia",
                        "rotulos": [
                            "Asepsia y drenajes",
                            "Manejo del seroma",
                            "Salvamento de malla",
                            "Cuándo explantar",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Control estricto de esterilidad, cambio de guantes al manipular la malla y vigilancia temprana de la herida reconstructiva.",
                        ),
                        "puntos": [
                            "Prevenir la infección protésica exige profilaxis con cefazolina ajustada por peso, clorhexidina alcohólica, normotermia, cambio de guantes antes de tocar la malla y técnica sin contacto cutáneo. En disecciones retromusculares o colgajos amplios, los drenajes cerrados de succión se retiran al bajar de 30 mL en 24 horas.",
                            "El seroma se previene extirpando el saco cuando es seguro, obliterando espacios muertos y usando faja abdominal posoperatoria. Solo los seromas encapsulados dolorosos o con sospecha de infección requieren punción estéril o drenaje quirúrgico.",
                            "Ante infección profunda en paciente estable, las mallas sintéticas macroporosas monofilamento de polipropileno en plano retromuscular frecuentemente pueden salvarse mediante apertura selectiva, desbridamiento, antibiótico dirigido según cultivos y terapia de presión negativa sobre la prótesis integrada.",
                            "Por el contrario, las mallas microporosas recubiertas con ePTFE, el poliéster multifilamento colonizado, las fístulas crónicas o la sepsis refractaria obligan a explantar completamente la prótesis, difiriendo la reconstrucción definitiva tras erradicar el foco.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de planos de colocación de malla en hernia ventral e incisional",
                    "columnas": ["Plano", "Ubicación anatómica", "Ventajas clave", "Limitaciones principales"],
                    "filas": [
                        ["Onlay", "Sobre vaina anterior de rectos", "Técnica sencilla y rápida", "Mayor seroma, necrosis cutánea e infección de malla"],
                        ["Inlay", "Puente unido al borde fascial", "Solo salvamento extremo sin cierre", "Tasa muy alta de recidiva y evento adverso parietal"],
                        ["Sublay (Rives-Stoppa)", "Retromuscular, detrás de rectos", "Estándar de oro abierto: menor recidiva e infección", "Requiere disección precisa preservando perforantes"],
                        ["IPOM-plus", "Intraperitoneal tras cerrar defecto", "Menor infección cutánea en obesidad y defectos múltiples", "Requiere malla recubierta; riesgo de dolor por tackers y adherencias"],
                    ],
                },
                "banderas_rojas": [
                    "Programar una reparación incisional electiva en un fumador activo o con HbA1c >8.5 % sin optimización preoperatoria previa.",
                    "Colocar una malla de polipropileno descubierta en contacto directo con asas intestinales por riesgo alto de fístula enterocutánea.",
                    "Reparar una hernia ventral con malla en posición inlay (puente) o con traslape menor de 5 centímetros desde el borde del defecto.",
                    "Lesionar los paquetes neurovasculares perforantes en el borde lateral de la vaina de los rectos (línea semilunar) durante una disección Rives-Stoppa.",
                    "Conservar una malla recubierta microporosa de ePTFE infectada con sepsis persistente esperando respuesta solo con antibióticos orales.",
                ],
                "perlas": [
                    "En la clasificación EHS, la anchura del defecto (W1 <4 cm, W2 4–10 cm, W3 >10 cm) es el mejor predictor de tensión al cerrar la línea media.",
                    "Suspender el tabaco al menos 4 semanas y llevar la HbA1c por debajo de 7.5 % reduce drásticamente la necrosis de colgajos y la pérdida de malla.",
                    "La reparación retromuscular de Rives-Stoppa protege la malla detrás del músculo recto bien irrigado y la aísla tanto de la piel como de las vísceras.",
                    "En laparoscopía, IPOM-plus supera al IPOM tradicional porque cerrar la brecha fascial reduce el seroma, el abultamiento paradójico y la recurrencia.",
                    "Un traslape mínimo de 5 centímetros en todas las direcciones es esencial para impedir que la prótesis se deslice hacia el defecto con el tiempo.",
                    "Las mallas macroporosas monofilamento de polipropileno toleran mejor el salvamento con desbridamiento y terapia de presión negativa que las mallas microporosas recubiertas.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema de pared abdominal para Cirugía General R2 abordaremos el manejo sistemático de las hernias ventrales e incisionales intermedias: desde la clasificación europea y la prehabilitación obligatoria hasta la elección entre Rives-Stoppa, IPOM-plus y biomateriales según el grado de contaminación.",
                "puentes": [
                    "Empecemos midiendo y clasificando correctamente cada defecto según el sistema EHS y la tomografía preoperatoria.",
                    "Ahora repasemos los pilares de la optimización preoperatoria: tabaco, glucemia, peso y preparación parietal con toxina botulínica.",
                    "Analicemos los planos anatómicos de colocación de malla para entender por qué el retromuscular Rives-Stoppa es el estándar abierto.",
                    "Pasemos al abordaje mínimamente invasivo IPOM-plus, la importancia de cerrar el defecto y la regla del traslape mínimo de cinco centímetros.",
                    "Revisemos cómo seleccionar entre mallas sintéticas macroporosas, recubiertas antiadherentes, biosintéticas y biológicas según el campo quirúrgico.",
                    "Finalizaremos con estrategias prácticas para prevenir seromas, rescatar mallas infectadas cuando es factible y saber cuándo explantar.",
                ],
                "cierre": "Una reconstrucción exitosa de pared abdominal se gana semanas antes de entrar al quirófano mediante prehabilitación rigurosa, cierre de línea media sin tensión y colocación del biomaterial correcto en el plano adecuado.",
            },
            "tarjetas": [
                card("¿Cómo clasifica la Sociedad Europea de Hernia (EHS) la anchura transversal de las hernias incisionales?", "En tres categorías: W1 menor de 4 cm, W2 entre 4 y 10 cm y W3 mayor de 10 cm, siendo el mejor predictor de complejidad de cierre."),
                card("¿Cuáles son las cinco zonas de localización de la línea media (M1 a M5) en la clasificación EHS de hernias incisionales?", "M1 subxifoidea, M2 epigástrica, M3 umbilical (3 cm por arriba y abajo del ombligo), M4 infraumbilical y M5 suprapúbica."),
                card("¿Qué metas mínimas de cesación tabáquica y control glucémico se exigen antes de una reparación electiva de hernia incisional?", "Suspensión estricta de tabaco y nicotina durante al menos 4 semanas previas y hemoglobina glucosilada (HbA1c) menor de 7.5 %."),
                card("¿Qué efecto fisiológico produce la aplicación preoperatoria de toxina botulínica A en hernias ventrales grandes o con pérdida de domicilio?", "Induce parálisis flácida reversible de los músculos laterales (oblicuos y transverso) aplicada ~4 semanas antes, elongando la pared para cerrar la línea media con menor tensión."),
                card("¿En qué plano anatómico se coloca la malla en la técnica abierta de Rives-Stoppa y por qué es el estándar de oro?", "En el plano retromuscular (sublay), detrás de los músculos rectos y sobre la hoja posterior de la vaina cerrada; ofrece menor tasa de recidiva e infección al aislar la malla de piel y vísceras."),
                card("¿Qué estructuras anatómicas limitan lateralmente la disección retromuscular de Rives-Stoppa y deben preservarse estrictamente?", "La línea semilunar y los paquetes neurovasculares perforantes que inervan e irrigan los músculos rectos abdominales."),
                card("¿Qué distingue a la técnica laparoscópica IPOM-plus frente al IPOM puente tradicional?", "El cierre primario del defecto fascial antes de fijar la malla recubierta intraperitoneal, lo que reduce seroma, abultamiento paradójico (bulging) y recurrencia."),
                card("¿Cuál es el traslape mínimo recomendado de la malla más allá de los bordes del defecto en hernias ventrales e incisionales?", "Un mínimo de 5 centímetros en todas las direcciones alrededor del defecto fascial cerrado."),
                card("¿Por qué está contraindicado colocar malla de polipropileno simple descubierta en posición intraperitoneal (IPOM)?", "Porque el contacto directo del polipropileno sin barrera con las asas intestinales desencadena adherencias densas, obstrucción intestinal y fístula enterocutánea."),
                card("¿Qué tipo de malla se prefiere en el plano retromuscular Rives-Stoppa durante una reparación incisional limpia?", "Una malla sintética permanente, monofilamento y macroporosa (poro >1 mm) de polipropileno o poliéster de peso mediano."),
                card("¿Qué ventaja y qué limitación principal presentan las mallas biológicas en campos ventrales muy contaminados (VHWG 3–4)?", "Evitan dejar un cuerpo extraño sintético permanente en terreno séptico, pero sufren degradación progresiva con altas tasas de recidiva a mediano plazo y alto costo."),
                card("¿En qué escenario puede intentarse el salvamento de una malla ventral infectada sin explantarla de inmediato?", "En pacientes estables con malla sintética macroporosa monofilamento bien integrada, usando drenaje, desbridamiento, antibióticos dirigidos y terapia de presión negativa."),
            ],
            "preguntas": [
                preg(
                    "Un paciente presenta una hernia incisional a través de una laparotomía infraumbilical media con dos orificios separados cuya distancia total entre los bordes laterales extremos es de 7.5 cm. Según la clasificación EHS, ¿cómo se clasifica este defecto?",
                    [
                        "M4 W2",
                        "M2 W1",
                        "L3 W3",
                        "M5 W1",
                    ],
                    0,
                    "Una hernia en la línea media infraumbilical corresponde a la zona M4 y una anchura transversal combinada entre 4 y 10 cm corresponde a W2.",
                ),
                preg(
                    "Una mujer de 61 años con hernia incisional M3 W2 (6 cm) no complicada fuma 10 cigarrillos al día y tiene una HbA1c de 8.6 %. ¿Cuál es la decisión quirúrgica más segura según las guías EHS?",
                    [
                        "Operar de inmediato por vía abierta onlay añadiendo antibióticos por 14 días",
                        "Diferir la cirugía electiva hasta cumplir >=4 semanas sin tabaco y llevar la HbA1c por debajo de 7.5 %",
                        "Realizar únicamente sutura primaria sin malla para evitar infección protésica",
                        "Administrar insulina intravenosa el día de la cirugía sin modificar el tabaquismo",
                    ],
                    1,
                    "Tabaquismo activo e hiperglucemia crónica multiplican el riesgo de necrosis cutánea e infección de malla; en hernias electivas debe diferirse la operación hasta optimizar ambos factores.",
                ),
                preg(
                    "¿Por qué el plano retromuscular sublay (técnica de Rives-Stoppa) presenta menor tasa de recidiva e infección que el plano onlay en hernias incisionales de línea media?",
                    [
                        "Porque prescinde de cerrar la vaina anterior de los rectos",
                        "Porque coloca la malla directamente en contacto con el epiplón y las asas",
                        "Porque evita grandes colgajos subcutáneos y sitúa la malla detrás del músculo recto bien vascularizado, favorecida por la presión intraabdominal",
                        "Porque permite emplear mallas de menor tamaño con traslape de 1 cm",
                    ],
                    2,
                    "El plano retromuscular aísla la malla tanto del tejido subcutáneo como de las vísceras y aprovecha la vascularización del músculo recto y la fuerza biomecánica de la presión intraabdominal.",
                ),
                preg(
                    "Durante una disección retromuscular de Rives-Stoppa, el cirujano extiende el plano lateralmente más allá del borde externo de la vaina de los rectos y secciona estructuras neurovasculares segmentarias. ¿Qué complicación funcional producirá este error técnico?",
                    [
                        "Isquemia aguda del colon sigmoide",
                        "Parálisis del músculo diafragma ipsilateral",
                        "Trombosis de la vena ilíaca externa",
                        "Denervación, atrofia y abultamiento crónico de la musculatura del recto abdominal",
                    ],
                    3,
                    "En el límite lateral del espacio retromuscular (línea semilunar) ingresan los paquetes neurovasculares perforantes del recto; seccionarlos provoca denervación y debilidad parietal irreversible.",
                ),
                preg(
                    "¿Cuál es el objetivo clínico principal de agregar el cierre del defecto fascial en la técnica laparoscópica IPOM-plus frente al IPOM puente convencional?",
                    [
                        "Reducir la formación de seroma, prevenir el abultamiento paradójico y restaurar la línea media funcional",
                        "Permitir el uso de malla de polipropileno simple sin recubrimiento antiadherente",
                        "Eliminar por completo la necesidad de traslape protésico de 5 cm",
                        "Evitar cualquier tipo de fijación laparoscópica de la malla",
                    ],
                    0,
                    "Cerrar la brecha fascial (IPOM-plus) disminuye el espacio muerto, reduce seroma y abultamiento (bulging) y mejora la integridad biomecánica de la reparación.",
                ),
                preg(
                    "Se planea una reparación laparoscópica IPOM-plus para una hernia incisional M3 de 5 cm de diámetro en un paciente con obesidad grado I. ¿Qué biomaterial es obligatorio seleccionar para este plano?",
                    [
                        "Malla sintética simple de polipropileno macroporoso sin barrera",
                        "Malla compuesta con recubrimiento antiadherente visceral orientado hacia las asas intestinales",
                        "Malla absorbible de ácido poliglicólico simple como único soporte",
                        "Gasa hemostática de celulosa oxidada fijada con tackers",
                    ],
                    1,
                    "En posición intraperitoneal la malla contacta directamente las vísceras, por lo que es obligatorio utilizar una prótesis compuesta con barrera antiadherente en su cara visceral.",
                ),
                preg(
                    "Un paciente sometido a plastia ventral con malla recubierta microporosa de ePTFE desarrolla a los 3 meses un absceso profundo persistente con fístula cutánea crónica y aislamiento de estafilococo áureo resistente a meticilina pese a drenaje y antibióticos dirigidos. ¿Cuál es el tratamiento definitivo?",
                    [
                        "Prolongar antibióticos orales por seis meses manteniendo intacta la malla",
                        "Colocar una segunda malla sintética onlay por encima de la fístula",
                        "Explantación completa de la malla microporosa infectada con control de foco y reconstrucción diferida",
                        "Aspiración mensual con aguja fina sin intervención quirúrgica",
                    ],
                    2,
                    "Las mallas microporosas recubiertas con ePTFE forman biopelícula inaccesible a macrófagos y antibióticos; ante infección crónica con sinus requieren explantación completa.",
                ),
                preg(
                    "En un paciente con hernia incisional W3 de 12 cm y retracción muscular lateral considerable programado en 6 semanas, ¿qué intervención adyuvante preoperatoria facilita el cierre de la línea media sin tensión excesiva?",
                    [
                        "Administración de esteroides sistémicos a dosis altas durante 4 semanas",
                        "Suspensión de toda ingesta proteica en el mes previo",
                        "Colocación de vendaje compresivo estricto por 24 horas antes de la cirugía",
                        "Inyección guiada por ultrasonido de toxina botulínica A en la musculatura lateral abdominal 4 semanas antes",
                    ],
                    3,
                    "La toxina botulínica A paraliza transitoriamente los músculos oblicuos y el transverso, alargando la pared lateral y facilitando la aproximación fascial con menos tensión.",
                ),
            ],
            "caso": {
                "titulo": "Planeación integral R2: reconstrucción de hernia incisional intermedia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras en consulta externa a una mujer de 56 años con hernia incisional tras laparotomía media por colecistectomía complicada hace 2 años. La TC muestra un defecto único en línea media umbilical de 7 cm de anchura por 9 cm de longitud sin pérdida de domicilio. Tiene IMC de 33 kg/m², HbA1c de 8.8 % y fuma 12 cigarrillos diarios. ¿Cuál es tu primera decisión?",
                        "opciones": [
                            {"t": "Clasificarla como EHS M3 W2, diferir la cirugía electiva e indicar prehabilitación: cese total de tabaco >=4 semanas y optimización hasta HbA1c <7.5 %", "ok": True, "ir": "n2", "fb": "Decisión basada en evidencia EHS: clasificar correctamente el defecto y corregir factores de alto riesgo antes de operar."},
                            {"t": "Programar cirugía la próxima semana por riesgo inminente de estrangulación en toda hernia W2", "ok": False, "ir": "n1", "fb": "Incorrecto: en ausencia de encarcelación aguda, operar con tabaquismo activo y HbA1c de 8.8 % dispara la infección de malla."},
                            {"t": "Clasificarla como L2 W1 y ofrecer cierre simple con nylon sin malla en consulta", "ok": False, "ir": "n1", "fb": "Error de clasificación y técnica: es línea media umbilical (M3), anchura W2 (4–10 cm) y requiere refuerzo protésico."},
                        ],
                    },
                    "n2": {
                        "texto": "Tres meses después la paciente regresa sin fumar hace 8 semanas y con HbA1c de 6.9 %. Optas por reparación abierta electiva limpia de línea media. ¿Qué plano anatómico y qué tipo de prótesis eliges como estándar de oro?",
                        "opciones": [
                            {"t": "Plano inlay uniendo la malla biológica únicamente a los bordes del defecto sin cerrar línea media", "ok": False, "ir": "n2", "fb": "Inadecuado: el plano inlay con malla biológica tiene una tasa muy elevada de recidiva precoz."},
                            {"t": "Plano retromuscular sublay (Rives-Stoppa) con cierre de vaina posterior, malla sintética macroporosa de polipropileno con traslape >=5 cm y cierre de línea alba", "ok": True, "ir": "n3", "fb": "Estándar de oro: máxima resistencia biomecánica, menor tasa de infección y aislamiento total de piel y vísceras."},
                            {"t": "Plano onlay con malla microporosa de ePTFE sin drenajes y colgajos subcutáneos extensos", "ok": False, "ir": "n2", "fb": "Alto riesgo de seroma, necrosis cutánea e infección protésica difícil de rescatar."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día 10 posoperatorio presenta eritema localizado y salida de exudado purulento por el tercio medio de la herida con exposición puntual de un fragmento de malla macroporosa retromuscular bien integrada, pero la paciente está afebril, normotensa y sin peritonitis. ¿Cuál es la conducta inicial apropiada?",
                        "opciones": [
                            {"t": "Explantación inmediata urgente de toda la malla en bloque dejando abdomen abierto", "ok": False, "ir": "n3", "fb": "Excesivamente agresivo en este escenario: una malla macroporosa de polipropileno monofilamento en paciente estable suele poder rescatarse."},
                            {"t": "Abrir selectivamente el segmento infectado, tomar cultivos, desbridar tejido necrótico, dar antibiótico dirigido y aplicar terapia de presión negativa para salvamento protésico", "ok": True, "ir": "fin", "fb": "Manejo excelente: las mallas sintéticas macroporosas monofilamento bien vascularizadas tienen alta tasa de salvamento con TPN y control local."},
                            {"t": "Cerrar la piel nuevamente con grapas sobre el pus y dar analgésicos orales", "ok": False, "ir": "n3", "fb": "Error peligroso: encapsula la infección profunda y precipita sepsis de pared o pérdida total de la reparación."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste clasificación EHS, prehabilitación preoperatoria, reconstrucción Rives-Stoppa y salvamento basado en evidencia de una malla macroporosa.",
                    },
                },
            },
            "guias": [
                {"nombre": "EHS — Midline Incisional Hernia Guidelines: European Hernia Society (Sanders DL et al., Br J Surg)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37877239/"},
                {"nombre": "EHS — Classification of Primary and Incisional Abdominal Wall Hernias (Muysoms FE et al., Hernia)", "anio": 2009, "url": "https://pubmed.ncbi.nlm.nih.gov/19495920/"},
                {"nombre": "SAGES — Guidelines for Laparoscopic Ventral Hernia Repair (Earle D et al., Surg Endosc)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27405477/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b4-abdomen-abierto-sca",
            "numero": 3,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Abdomen abierto y síndrome compartimental abdominal",
            "subtitulo": "Medición estandarizada de PIA, grados WSACS de hipertensión intraabdominal, manejo médico escalonado, descompresión quirúrgica, clasificación de Björck y cierre fascial temprano",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Medición intravesical de PIA, grados WSACS de HIA y SCA, escala de Björck 1A-4 y cierre temporal con TPN y tracción fascial dinámica",
            "preguntaInicial": "Un paciente de 54 años con pancreatitis aguda grave reanimado con 9 litros de cristaloides en 24 horas evoluciona con abdomen tenso, presión pico en ventilador de 38 cmH2O, oliguria de 12 mL/h y presión intraabdominal intravesical sostenida de 24 mmHg: ¿cómo confirmas el síndrome compartimental abdominal, qué medidas médicas intentas antes de descomprimir y cómo evitas que un abdomen abierto termine congelado o con fístula enteroatmosférica?",
            "resumen": {
                "intro": "La cavidad abdominal actúa como un compartimiento cerrado de distensibilidad limitada cuya presión repercute directamente en la perfusión renal, esplácnica, respiratoria y hemodinámica. Cuando la reanimación hídrica masiva, pancreatitis grave, peritonitis o trauma elevan sin freno la presión intraabdominal, el cuadro progresa de hipertensión intraabdominal a síndrome compartimental abdominal con mortalidad superior al 50 por ciento. Dominar la medición intravesical estándar, el manejo médico escalonado WSACS, la clasificación de Björck y el cierre temporal con tracción fascial dinámica permite salvar vidas y cerrar la fascia tempranamente.",
                "secciones": [
                    {
                        "titulo": "Medición estandarizada de la presión intraabdominal y grados WSACS de HIA",
                        "rotulos": [
                            "Técnica intravesical",
                            "Cero y espiración",
                            "Grados I a IV WSACS",
                            "Perfusión abdominal",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b4-svg-abdomen-abierto-sca",
                            "Estándar intravesical de PIA, estratificación WSACS de HIA/SCA, escala de Björck y cierre fascial temprano con TPN.",
                        ),
                        "puntos": [
                            "La exploración física abdominal tiene una sensibilidad inferior al 50 por ciento para detectar hipertensión intraabdominal, por lo que todo paciente crítico con factores de riesgo requiere medición objetiva seriada cada 4 a 6 horas. El método de referencia universal establecido por la Sociedad Mundial del Síndrome Compartimental Abdominal (WSACS) es la medición indirecta intravesical a través de una sonda de Foley conectada a un transductor de presión.",
                            "Para obtener una lectura fiable y reproducible debe colocarse al paciente en decúbito supino estricto, asegurar ausencia de contracción muscular abdominal voluntaria, instilar exactamente 25 mililitros de solución salina estéril en la vejiga previamente vaciada (volúmenes mayores sobrestiman falsamente la presión por distensión del detrusor), calibrar el punto cero del transductor a nivel de la línea axilar media sobre la cresta ilíaca y registrar el valor en milímetros de mercurio al final de la espiración tras esperar 30 a 60 segundos.",
                            "En condiciones normales la presión intraabdominal (PIA) en adultos críticos oscila entre 5 y 7 mmHg. La hipertensión intraabdominal (HIA) se define como una elevación patológica sostenida o repetida igual o superior a 12 mmHg y se clasifica en cuatro grados: grado I de 12 a 15 mmHg, grado II de 16 a 20 mmHg, grado III de 21 a 25 mmHg y grado IV mayor de 25 mmHg.",
                            "Un concepto hemodinámico complementario de gran utilidad en terapia intensiva es la presión de perfusión abdominal (PPA), calculada restando la PIA a la presión arterial media (PPA igual a PAM menos PIA). Mantener una PPA igual o superior a 60 mmHg refleja una perfusión visceral y renal adecuada, aunque las guías actuales recalcan que las decisiones terapéuticas se fundamentan primordialmente en la tendencia de la PIA y la presencia de nueva disfunción orgánica.",
                        ],
                    },
                    {
                        "titulo": "Fisiopatología y diagnóstico clínico del síndrome compartimental abdominal",
                        "rotulos": [
                            "Definición de SCA",
                            "Impacto hemodinámico",
                            "Falla renal y pulmonar",
                            "Tipos primario y secundario",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Interacción cardiorrespiratoria y caída del retorno venoso por compresión de vena cava inferior en el síndrome compartimental abdominal.",
                        ),
                        "puntos": [
                            "El síndrome compartimental abdominal (SCA) se define estrictamente por una PIA sostenida mayor de 20 mmHg (con o sin PPA menor de 60 mmHg) asociada a la aparición de una nueva disfunción o falla orgánica. No basta una cifra aislada elevada: debe demostrarse repercusión fisiológica progresiva atribuible a la compresión intracavitaria.",
                            "En el sistema cardiovascular, el aumento de la presión comprime la vena cava inferior y la circulación portal, desplomando el retorno venoso y el gasto cardiaco mientras eleva la poscarga sistémica y la presión venosa central de manera artificial. Este fenómeno engaña a monitores basados solo en presiones estáticas de llenado, induciendo a veces nuevos bolos de cristaloides que empeoran aún más el edema intestinal y cierran un círculo vicioso fatal.",
                            "Sobre el riñón, la compresión directa del parénquima y de las venas renales —más que la hipotensión arterial aislada— reduce el filtrado glomerular y desencadena oliguria desde PIA de 15 mmHg y anuria por encima de 25 a 30 mmHg. En el tórax, el desplazamiento cefálico del diafragma colapsa las bases pulmonares, reduce la distensibilidad torácica, dispara las presiones pico y meseta en ventilación mecánica y genera hipoxemia refractaria e hipercapnia.",
                            "Clínicamente se distinguen tres variantes: SCA primario originado en patología abdominopélvica directa (trauma abdominal, ruptura de aneurisma aórtico, pancreatitis grave o peritonitis), SCA secundario derivado de reanimación masiva con fluidos en sepsis extrabdominal o grandes quemados, y SCA recurrente cuando reaparece tras un cierre fascial o incluso bajo un cierre abdominal temporal demasiado apretado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente quemado extenso sin trauma abdominal previo recibe 11 litros de Ringer lactato en 18 horas y desarrolla PIA sostenida de 23 mmHg, presiones pico ventilatorias de 40 cmH2O y diuresis de 10 mL/h pese a norepinefrina. ¿Qué tipo de síndrome compartimental presenta y por qué la presión venosa central puede encontrarse falsamente elevada?",
                            "respuesta": "Presenta un síndrome compartimental abdominal secundario (grado III de HIA con falla renal y respiratoria) desencadenado por edema visceral y fuga capilar tras reanimación masiva. La PVC se eleva falsamente porque la alta presión intraabdominal se transmite a través del diafragma hacia la cavidad torácica, pese a que la precarga real y el retorno venoso están severamente disminuidos.",
                        },
                    },
                    {
                        "titulo": "Manejo médico escalonado de la HIA y criterios de descompresión quirúrgica",
                        "rotulos": [
                            "Vaciamiento luminal",
                            "Distensibilidad parietal",
                            "Balance hídrico neutro",
                            "Laparotomía descompresiva",
                        ],
                        "puntos": [
                            "El algoritmo WSACS aplica cinco pilares médicos antes de operar en HIA grados I a III sin falla fulminante. Primero, evacuar contenido intraluminal con sonda nasogástrica y rectal, procinéticos (metoclopramida o eritromicina), neostigmina en pseudoobstrucción colónica y pausa temporal de nutrición enteral ante distensión progresiva.",
                            "Segundo, drenar ascitis o colecciones libres ocupantes de espacio mediante paracentesis o drenaje percutáneo guiado por imagen, muy útil en SCA secundario por quemaduras, cirrosis o pancreatitis. Tercero, mejorar la distensibilidad parietal con sedación y analgesia óptimas, retiro de vendajes apretados y bloqueo neuromuscular breve cuando persiste HIA severa.",
                            "Cuarto y quinto, optimizar balance hídrico y perfusión: evitar excesos de cristaloides isotónicos, buscar balances neutros o negativos con diuréticos o ultrafiltración si la hemodinámica lo permite y considerar albúmina hiperoncótica en edema intersticial severo.",
                            "Ante SCA refractario al manejo médico máximo con falla orgánica progresiva (anuria, hipoxemia con presiones ventilatorias críticas, choque o isquemia mesentérica), está indicada laparotomía media descompresiva amplia xifopúbica. La apertura mejora de inmediato ventilación y perfusión renal, aunque debe anticiparse hipotensión transitoria por síndrome de reperfusión.",
                        ],
                    },
                    {
                        "titulo": "Indicaciones de abdomen abierto y clasificación evolutiva de Björck (1A–4)",
                        "rotulos": [
                            "Indicaciones principales",
                            "Björck grados 1 y 2",
                            "Björck grado 3",
                            "Björck grado 4",
                        ],
                        "figura": fig_png(
                            "infec-nb3-fascitis",
                            "Principios de manejo de defectos abdominales abiertos complejos, control de foco y protección estricta de tejidos profundos.",
                        ),
                        "puntos": [
                            "Además de la descompresión por SCA refractario, el cirujano R2 emplea el abdomen abierto en tres escenarios fundamentales: cirugía de control de daños por trauma abdominal grave con tríada letal, sepsis intraabdominal catastrófica que requiere lavados planeados o control de foco diferido con reevaluación de viabilidad intestinal (second look en isquemia mesentérica), e imposibilidad técnica de aproximar la fascia sin desencadenar HIA.",
                            "Para estandarizar el lenguaje entre turnos y definir el pronóstico de cierre, la clasificación enmendada de Björck (2016) gradúa el abdomen abierto del 1A al 4 según adherencias visceroparietales, contaminación y fístulas. El grado 1 corresponde a un abdomen sin adherencias ni fijación (1A limpio, 1B contaminado, 1C con fuga entérica controlada) y el grado 2 indica adherencias en desarrollo que comienzan a fijar asas a la pared (2A limpio, 2B contaminado, 2C con fuga entérica).",
                            "El grado 3 define el temido abdomen congelado (3A limpio, 3B contaminado), donde las asas intestinales forman un bloque fibroso rígido íntimamente adherido entre sí y a los bordes fasciales laterales, imposibilitando el cierre fascial primario y exponiendo a enterotomías masivas si se intenta una disección forzada.",
                            "El grado 4 representa el escenario más grave y complejo: una fístula enteroatmosférica establecida en medio de un abdomen abierto cubierto por tejido de granulación, sin piel ni tejido subcutáneo alrededor que permita sellar fácilmente el efluente corrosivo. Documentar el grado de Björck en cada nota operatoria orienta la urgencia del cierre y audita la calidad del cuidado temporal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el segundo lavado planeado al día 4 de un abdomen abierto por peritonitis secundaria, encuentras asas edematosas limpias sin secreción purulenta pero que comienzan a formar adherencias laxas hacia los bordes laterales de la fascia sin fuga intestinal. ¿Qué grado de Björck registras y cuál es tu objetivo inmediato?",
                            "respuesta": "Corresponde a un abdomen abierto grado 2A de Björck (limpio con adherencias en desarrollo). El objetivo inmediato es interponer una barrera visceral no adherente hasta las correderas parietocólicas, aplicar terapia de presión negativa con tracción fascial dinámica y planear el cierre fascial definitivo en las siguientes 48 a 72 horas antes de que progrese a abdomen congelado grado 3.",
                        },
                    },
                    {
                        "titulo": "Técnicas de cierre temporal abdominal y prevención de fístula enteroatmosférica",
                        "rotulos": [
                            "Bolsa de Bogotá",
                            "TPN con lámina visceral",
                            "Tracción fascial dinámica",
                            "Prevención de fístulas",
                        ],
                        "puntos": [
                            "El cierre temporal abdominal (CTA) ideal debe contener las vísceras sin elevar la PIA, cuantificar y evacuar el exudado inflamatorio, proteger las asas de la desecación y la abrasión mecánica, impedir la adherencia intestinal a la pared lateral y contrarrestar la retracción progresiva de la fascia. La bolsa de Bogotá —una lámina de plástico estéril suturada a la piel o fascia— es económica, rápida y útil en escenarios sin recursos avanzados, pero no ejerce tracción medial ni controla eficazmente los fluidos peritoneales.",
                            "La terapia de presión negativa (TPN) abdominal comercial con lámina visceral fenestrada protectora (tipo ABThera) constituye el estándar actual recomendado por la WSES y la WSACS. La lámina plástica microperforada se introduce profundamente hasta las correderas parietocólicas, pelvis y espacio subdiafragmático, aislando completamente el intestino de la espuma de poliuretano superior y evitando que las asas se adhieran a la cara interna de la pared abdominal.",
                            "Pese a su eficacia para drenar líquido rico en citocinas y reducir el edema visceral, la TPN aislada no impide por sí sola que los músculos oblicuos retraigan lateralmente los bordes de la vaina de los rectos. Combinar la TPN con un sistema de tracción fascial dinámica —como la técnica de tracción mediada por malla (suturando una malla de polipropileno en los bordes fasciales y tensándola progresivamente por la línea media en cada revisión cada 48 horas) o dispositivos de tracción elástica— eleva las tasas de cierre fascial primario por encima del 80 al 90 por ciento.",
                            "Para prevenir las devastadoras fístulas enteroatmosféricas (incidencia del 5 al 15 por ciento en abdomenes abiertos prolongados) existen reglas innegociables: jamás colocar espuma de TPN en contacto directo con serosa intestinal ni sobre anastomosis recientes, mantener presiones de succión moderadas (−75 a −125 mmHg), manipular las asas edematosas con extrema suavidad, evitar suturar dispositivos directamente a la fascia de forma traumática y cerrar el abdomen lo antes posible.",
                        ],
                    },
                    {
                        "titulo": "Estrategia de cierre fascial definitivo temprano y manejo del fallo de cierre",
                        "rotulos": [
                            "Ventana <7–10 días",
                            "Revisión cada 24–48 h",
                            "Cierre definitivo seguro",
                            "Hernia ventral planeada",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Control de la respuesta inflamatoria, fuga endotelial y balance hídrico en UCI para posibilitar el cierre fascial definitivo temprano.",
                        ),
                        "puntos": [
                            "La ventana óptima para lograr el cierre fascial primario sin complicaciones mayores son los primeros 7 a 10 días desde la laparotomía inicial. Pasado este lapso, la retracción lateral, las adherencias firmes y el riesgo de fístula enteroatmosférica crecen drásticamente con cada revisión.",
                            "El éxito exige reevaluación en quirófano cada 24 a 48 horas tras corregir choque y coagulopatía, restricción hídrica juiciosa para resolver el edema intestinal, nutrición enteral trófica temprana y aproximación progresiva de los bordes fasciales vigilando siempre presión pico y PIA.",
                            "En el cierre definitivo se verifica que la presión meseta no suba bruscamente ni la PIA supere 15 a 20 mmHg al aproximar la línea alba, empleando sutura continua monofilamento de absorción lenta con pequeños pasos (small bites) sin tensión excesiva.",
                            "Si hacia el día 10 a 14 persiste un abdomen congelado (Björck 3) o retracción irreducible, se abandona el cierre forzado y se opta por hernia ventral planeada: cobertura cutánea sola o injerto cutáneo de espesor parcial sobre granulación uniforme, difiriendo la reconstrucción parietal definitiva 6 a 12 meses.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación WSACS de hipertensión intraabdominal y síndrome compartimental",
                    "columnas": ["Categoría", "PIA intravesical (mmHg)", "Manifestación clave", "Conducta prioritaria"],
                    "filas": [
                        ["HIA Grado I", "12–15 mmHg", "Elevación inicial, generalmente asintomática", "Monitoreo c/4–6 h, evitar sobrecarga hídrica, descompresión GI"],
                        ["HIA Grado II", "16–20 mmHg", "Oliguria incipiente, aumento leve presión pico", "Manejo médico escalonado WSACS, drenaje de ascitis, balance neutro"],
                        ["HIA Grado III", "21–25 mmHg", "Riesgo alto de disfunción orgánica (SCA si aparece)", "Relajación neuromuscular breve; descompresión quirúrgica si SCA refractario"],
                        ["HIA Grado IV", ">25 mmHg", "Falla renal, respiratoria y hemodinámica severa", "Laparotomía descompresiva urgente y cierre temporal con TPN"],
                    ],
                },
                "banderas_rojas": [
                    "Instilar más de 25 mL de solución salina en la vejiga o medir la PIA sin decúbito supino ni cero en línea axilar media, generando lecturas erróneas.",
                    "Administrar bolos masivos repetidos de cristaloides para tratar oliguria secundaria a HIA/SCA sin medir la PIA, empeorando el edema intestinal.",
                    "Colocar espuma de terapia de presión negativa directamente en contacto con asas intestinales sin lámina visceral protectora, precipitando fístulas enteroatmosféricas.",
                    "Mantener un abdomen abierto con bolsa de Bogotá sin tracción fascial durante semanas permitiendo retracción irreversible y abdomen congelado grado 3.",
                    "Forzar el cierre fascial primario bajo alta tensión provocando elevación brusca de presión meseta ventilatoria y síndrome compartimental recurrente.",
                ],
                "perlas": [
                    "La medición intravesical estándar usa exactamente 25 mL de solución salina, decúbito supino, cero en línea axilar media y lectura al final de la espiración.",
                    "El diagnóstico de SCA exige una PIA sostenida mayor de 20 mmHg acompañada obligatoriamente de una nueva disfunción orgánica.",
                    "En el SCA la presión venosa central suele estar falsamente alta por transmisión diafragmática aunque el retorno venoso real esté colapsado.",
                    "La combinación de TPN con lámina visceral fenestrada más tracción fascial dinámica con malla supera el 80 % de cierre fascial definitivo.",
                    "El objetivo crítico en todo abdomen abierto es lograr el cierre fascial definitivo temprano dentro de los primeros 7 a 10 días.",
                    "Si el abdomen evoluciona a grado 3 congelado sin posibilidad de cierre seguro, la hernia ventral planeada con reconstrucción a 6–12 meses salva de enterotomías catastróficas.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema del bloque cuatro de Cirugía General R2 estudiaremos dos situaciones críticas estrechamente enlazadas: el reconocimiento oportuno del síndrome compartimental abdominal y el manejo moderno del abdomen abierto para recuperar la pared sin fístulas enteroatmosféricas.",
                "puentes": [
                    "Primero estandarizaremos la medición intravesical de la presión intraabdominal y los cuatro grados de hipertensión intraabdominal de la WSACS.",
                    "Ahora analizaremos cómo el síndrome compartimental abdominal colapsa simultáneamente la hemodinámica, el riñón y la ventilación mecánica.",
                    "Revisemos el algoritmo médico escalonado de cinco pilares antes de pasar a la laparotomía descompresiva de rescate.",
                    "Clasifiquemos el abdomen abierto con la escala enmendada de Björck del grado uno A al grado cuatro para orientar cada revisión quirúrgica.",
                    "Comparemos las técnicas de cierre temporal y veamos por qué la terapia de presión negativa con lámina visceral y tracción fascial dinámica es el estándar actual.",
                    "Cerraremos con la estrategia multidisciplinaria para lograr el cierre fascial definitivo en menos de siete a diez días o decidir una hernia ventral planeada.",
                ],
                "cierre": "Medir la presión intraabdominal a tiempo, descomprimir sin demora cuando falla el manejo médico y aplicar cierre temporal con tracción dinámica define la diferencia entre cerrar un abdomen en una semana o enfrentar meses de catástrofe abdominal.",
            },
            "tarjetas": [
                card("¿Cuáles son los cuatro requisitos técnicos de la medición intravesical estandarizada de la presión intraabdominal (WSACS)?", "Instilar exactamente 25 mL de solución salina en vejiga vacía, paciente en decúbito supino estricto, cero del transductor en línea axilar media y lectura al final de la espiración."),
                card("¿Cuáles son los rangos exactos de los cuatro grados de hipertensión intraabdominal (HIA) según la WSACS?", "Grado I: 12–15 mmHg; Grado II: 16–20 mmHg; Grado III: 21–25 mmHg; Grado IV: mayor de 25 mmHg."),
                card("¿Cómo se define el síndrome compartimental abdominal (SCA) según el consenso WSACS?", "Una presión intraabdominal sostenida mayor de 20 mmHg (con o sin PPA <60 mmHg) asociada obligatoriamente a una nueva disfunción o falla orgánica."),
                card("¿Cómo se calcula la presión de perfusión abdominal (PPA) y cuál es su valor meta orientativo?", "PPA = Presión arterial media (PAM) − Presión intraabdominal (PIA); se busca mantenerla igual o superior a 60 mmHg."),
                card("¿Qué provoca la elevación paradójica de la presión venosa central (PVC) durante un síndrome compartimental abdominal?", "La transmisión directa de la presión intraabdominal elevada a través del diafragma hacia el tórax, pese a que la compresión de la vena cava inferior desploma el retorno venoso real."),
                card("¿Qué diferencia al síndrome compartimental abdominal primario del secundario?", "El primario deriva de patología abdominopélvica directa (trauma, pancreatitis, peritonitis), mientras el secundario ocurre sin patología abdominal inicial, usualmente por reanimación hídrica masiva en sepsis extrabdominal o quemaduras."),
                card("¿Cuáles son los cinco pilares del manejo médico escalonado de la HIA según la WSACS?", "Evacuación de contenido luminal GI, drenaje de colecciones/ascitis, mejora de distensibilidad parietal (sedación/relajación), optimización de balance hídrico y soporte de perfusión orgánica."),
                card("¿Qué describe el grado 3 de la clasificación enmendada de Björck del abdomen abierto?", "Un abdomen congelado (3A limpio, 3B contaminado) con adherencias densas e irreducibles entre asas intestinales y pared abdominal que impiden el cierre fascial primario."),
                card("¿Qué representa el grado 4 en la clasificación enmendada de Björck (2016) del abdomen abierto?", "La presencia de una fístula enteroatmosférica establecida en el lecho de un abdomen abierto, categoría de máxima gravedad y complejidad."),
                card("¿Por qué la terapia de presión negativa (TPN) abdominal requiere siempre una lámina visceral fenestrada hasta las correderas parietocólicas?", "Para impedir el contacto directo de la espuma con la serosa intestinal (evitando fístulas enteroatmosféricas) y prevenir adherencias entre el intestino y la pared abdominal lateral."),
                card("¿Qué estrategia técnica combinada con TPN maximiza la probabilidad de lograr el cierre fascial primario en el abdomen abierto?", "La tracción fascial dinámica mediada por malla (o tracción elástica) tensada progresivamente cada 48 horas, logrando tasas de cierre fascial superiores al 80–90 %."),
                card("¿Cuál es la ventana temporal ideal para lograr el cierre fascial definitivo de un abdomen abierto y qué se hace si fracasa por abdomen congelado?", "Idealmente dentro de los primeros 7 a 10 días; si evoluciona a abdomen congelado irreducible se opta por hernia ventral planeada con injerto cutáneo y reconstrucción diferida a los 6–12 meses."),
            ],
            "preguntas": [
                preg(
                    "Al medir la presión intraabdominal por vía intravesical en un paciente crítico con sospecha de HIA, el residente instila 100 mL de solución salina con la cabecera elevada a 45 grados. ¿Qué error produce esta técnica?",
                    [
                        "Sobrestima falsamente la PIA por contracción del detrusor y peso hidrostático; debe usarse 25 mL en decúbito supino con cero en línea axilar media",
                        "Subestima la PIA en 10 mmHg por dilución vesical",
                        "Produce exactamente la misma lectura que el estándar WSACS",
                        "Invalida únicamente la lectura de presión de perfusión cerebral",
                    ],
                    0,
                    "Instilar más de 25 mL distiende el músculo detrusor y elevar la cabecera incrementa la presión hidrostática abdominal, generando falsos positivos de HIA/SCA.",
                ),
                preg(
                    "Un paciente de 47 años con pancreatitis aguda necrotizante registra PIA intravesical de 24 mmHg en dos mediciones separadas por 2 horas, PAM de 72 mmHg, presión pico ventilatoria de 39 cmH2O y caída súbita de diuresis a 10 mL/h. ¿Cuál es su diagnóstico exacto y su presión de perfusión abdominal?",
                    [
                        "HIA grado II aislada; PPA de 96 mmHg",
                        "Síndrome compartimental abdominal (HIA grado III con disfunción renal y respiratoria); PPA de 48 mmHg",
                        "HIA grado IV sin disfunción orgánica; PPA de 72 mmHg",
                        "Oliguria prerrenal simple sin repercusión compartimental; PPA de 60 mmHg",
                    ],
                    1,
                    "PIA 21–25 mmHg corresponde a HIA grado III; al superar 20 mmHg sostenidamente con falla renal y ventilatoria cumple criterios de SCA, con PPA = PAM (72) − PIA (24) = 48 mmHg (<60 mmHg).",
                ),
                preg(
                    "¿Cuál es el mecanismo fisiopatológico predominante que explica la lesión renal aguda y oliguria progresiva en el síndrome compartimental abdominal?",
                    [
                        "Necrosis tubular tóxica directa por solución salina intravesical",
                        "Vasodilatación excesiva de la arteriola aferente glomerular",
                        "Compresión directa del parénquima y de las venas renales con aumento de resistencia vascular renal y caída del filtrado glomerular",
                        "Obstrucción ureteral bilateral por cálculos de ácido úrico",
                    ],
                    2,
                    "La compresión venosa y parenquimatosa renal junto con el bajo gasto cardiaco reduce drásticamente el gradiente de filtración glomerular desde presiones de 15 mmHg.",
                ),
                preg(
                    "Un paciente con gran quemadura corporal y ascitis abundante en ultrasonido presenta PIA de 22 mmHg y deterioro ventilatorio incipiente sin lesión intraabdominal quirúrgica. Antes de realizar una laparotomía media descompresiva, ¿qué medida de rescate del algoritmo WSACS puede disminuir rápidamente la PIA?",
                    [
                        "Infundir un bolo rápido de 3 litros de solución salina al 0.9 %",
                        "Iniciar nutrición enteral hipercalórica en bolo por sonda nasogástrica",
                        "Colocar un vendaje abdominal elástico apretado para contener el edema",
                        "Drenaje percutáneo guiado por ultrasonido de la ascitis junto con sedación óptima y bloqueo neuromuscular breve",
                    ],
                    3,
                    "En SCA secundario con líquido libre abundante, el drenaje percutáneo de ascitis y mejorar la distensibilidad parietal pueden revertir rápidamente la HIA y evitar una laparotomía descompresiva.",
                ),
                preg(
                    "Durante el quinto día de manejo de un abdomen abierto tras cirugía de control de daños por trauma abdominal penetrante, aparece salida espontánea de contenido entérico bilioso en el centro del lecho granulado expuesto sin cobertura cutánea. Según la clasificación enmendada de Björck (2016), ¿qué grado corresponde?",
                    [
                        "Grado 4 (fístula enteroatmosférica establecida)",
                        "Grado 1C (sin adherencias con fuga controlada)",
                        "Grado 2B (adherencias en desarrollo contaminado)",
                        "Grado 3A (abdomen congelado limpio)",
                    ],
                    0,
                    "La enmienda de Björck 2016 asigna el grado 4 a la fístula enteroatmosférica establecida dentro de un abdomen abierto por representar el grado de mayor morbilidad y mortalidad.",
                ),
                preg(
                    "¿Qué técnica de cierre temporal abdominal ofrece la mayor tasa de cierre fascial definitivo temprano y mejor protección visceral según las guías WSES?",
                    [
                        "Cierre cutáneo solo con pinzas de campo metálicas durante 14 días",
                        "Terapia de presión negativa con lámina visceral fenestrada hasta correderas combinada con tracción fascial dinámica mediada por malla",
                        "Colocación de espuma de poliuretano directamente sobre las asas intestinales a −200 mmHg",
                        "Bolsa de Bogotá suturada a piel sin cambios ni reevaluación hasta las 3 semanas",
                    ],
                    1,
                    "Combinar TPN con barrera visceral fenestrada y tracción fascial dinámica controlada previene adherencias laterales, controla exudados y alcanza cierres fasciales >80–90 %.",
                ),
                preg(
                    "Al intentar el cierre fascial definitivo en el día 6 de un abdomen abierto, al aproximar la línea alba la presión meseta en el ventilador sube bruscamente de 22 a 37 cmH2O y la presión arterial cae. ¿Cuál es la conducta intraoperatoria más segura?",
                    [
                        "Completar el cierre fascial apretado y subir la PEEP a 18 cmH2O",
                        "Extubar al paciente en quirófano para eliminar la presión positiva",
                        "Abandonar el cierre forzado para evitar SCA recurrente, reinstalar cierre temporal con TPN y tracción dinámica, optimizar balance negativo y reevaluar en 48 h",
                        "Resecar un segmento de intestino delgado sano para ganar espacio intracavitario",
                    ],
                    2,
                    "Un incremento brusco de la presión meseta (>10 cmH2O o >30–35 cmH2O) al aproximar fascia anuncia SCA recurrente; debe mantenerse cierre temporal hasta reducir el edema visceral.",
                ),
                preg(
                    "¿Cuál es la estrategia más apropiada cuando un abdomen abierto alcanza el día 14 convertido en abdomen congelado grado 3B de Björck sin posibilidad de aproximación fascial segura?",
                    [
                        "Disección extensa con tijera para despegar todas las asas congeladas y cerrar con malla sintética",
                        "Mantener el abdomen completamente abierto sin cobertura durante tres meses",
                        "Aplicar tracción fascial agresiva desgarrando la vaina de los rectos",
                        "Adoptar estrategia de hernia ventral planeada: granulación protegida e injerto cutáneo de espesor parcial, difiriendo reconstrucción definitiva 6 a 12 meses",
                    ],
                    3,
                    "Forzar la enterólisis en un abdomen congelado grado 3 provoca perforaciones múltiples y fístulas enteroatmosféricas; la hernia ventral planeada con reconstrucción diferida es la vía segura.",
                ),
            ],
            "caso": {
                "titulo": "UCI y quirófano R2: rescate del síndrome compartimental y abdomen abierto",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te llaman a la UCI por un varón de 51 años con pancreatitis aguda grave al día 2 tras recibir 8.5 litros de cristaloides. Presenta abdomen muy distendido, diuresis de 14 mL/h, presión pico de 38 cmH2O y taquicardia de 124 lpm. La enfermera te pregunta cómo medir la PIA. ¿Qué indicación exacta das?",
                        "opciones": [
                            {"t": "Palpar el abdomen y estimar la tensión clínicamente sin sondar la vejiga", "ok": False, "ir": "n1", "fb": "Error: la exploración clínica tiene sensibilidad menor al 50 % para HIA/SCA."},
                            {"t": "Paciente en decúbito supino, instilar 25 mL de solución salina en vejiga vacía, cero en línea axilar media y leer al final de la espiración", "ok": True, "ir": "n2", "fb": "Técnica estándar WSACS exacta que garantiza una medición fiable y reproducible."},
                            {"t": "Instilar 150 mL de agua estéril con cabecera a 30 grados y medir al final de la inspiración", "ok": False, "ir": "n1", "fb": "Incorrecto: sobrestima gravemente la PIA por contracción del detrusor y presión inspiratoria."},
                        ],
                    },
                    "n2": {
                        "texto": "La PIA resulta en 25 mmHg sostenida en dos tomas. Ya instalaste sonda nasogástrica, drenaste 1.2 L de ascitis por paracentesis, iniciaste relajación neuromuscular y suspendiste cristaloides en bolo, pero 4 horas después la PIA sube a 27 mmHg con anuria, lactato en ascenso y presión meseta de 36 cmH2O. ¿Cuál es la decisión obligatoria?",
                        "opciones": [
                            {"t": "Indicar laparotomía media descompresiva urgente y colocar cierre temporal abdominal con TPN y lámina visceral fenestrada", "ok": True, "ir": "n3", "fb": "Conducta salvadora: ante SCA refractario al manejo médico máximo, la descompresión quirúrgica inmediata revierte la falla orgánica."},
                            {"t": "Administrar 2 litros adicionales de Ringer lactato y furosemida en infusión por 24 horas más", "ok": False, "ir": "n2", "fb": "Fatal: agrava el edema visceral y perpetúa la isquemia esplácnica y renal del SCA grado IV."},
                            {"t": "Esperar 48 horas a que actúen los procinéticos porque la cirugía en pancreatitis siempre está prohibida", "ok": False, "ir": "n2", "fb": "Incorrecto: el SCA refractario es una indicación quirúrgica de urgencia incluso en pancreatitis aguda temprana (descompresión sin necrosectomía prematura)."},
                        ],
                    },
                    "n3": {
                        "texto": "La descompresión normaliza la diuresis y las presiones ventilatorias. A las 48 horas regresas a quirófano: abdomen limpio sin adherencias firmes (Björck 1A), pero el edema intestinal aún impide aproximar la línea alba en un solo tiempo. ¿Qué estrategia eliges para lograr el cierre en menos de 7 a 10 días?",
                        "opciones": [
                            {"t": "Cerrar la fascia forzadamente bajo tensión máxima para evitar otra cirugía", "ok": False, "ir": "n3", "fb": "Alto riesgo de SCA recurrente, necrosis fascial y dehiscencia aguda."},
                            {"t": "Dejar una bolsa de Bogotá simple sin tracción y reevaluar hasta el día 15", "ok": False, "ir": "n3", "fb": "Favorece retracción fascial lateral severa y evolución hacia abdomen congelado Björck 3."},
                            {"t": "Instalar TPN con lámina visceral hasta correderas parietocólicas asociada a tracción fascial dinámica mediada por malla, balance negativo controlado y revisión cada 48 horas", "ok": True, "ir": "fin", "fb": "Estrategia óptima WSES: previene fístulas y retracción lateral, permitiendo cierre fascial definitivo temprano y seguro."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Aplicaste la medición estándar WSACS, el manejo escalonado, la descompresión oportuna y el cierre temporal dinámico para lograr un cierre temprano sin fístulas.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSACS — Intra-abdominal Hypertension and the Abdominal Compartment Syndrome: Consensus Definitions and Guidelines (Kirkpatrick AW et al., Intensive Care Med)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23673550/"},
                {"nombre": "WSES — The Open Abdomen in Trauma and Non-Trauma Patients: WSES Guidelines (Coccolini F et al., World J Emerg Surg)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29434658/"},
                {"nombre": "Björck M et al. — Amended Classification of the Open Abdomen (Scand J Surg)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26929286/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b4-fistulas-enterocutaneas",
            "numero": 4,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Fístulas enterocutáneas",
            "subtitulo": "Etiología posoperatoria, clasificación por gasto, factores FRIENDS que impiden el cierre espontáneo y aplicación sistemática del protocolo SOWATS hasta la resección definitiva",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación de fístulas enterocutáneas por gasto, acrónimo FRIENDS, protocolo SOWATS paso a paso y estrategia quirúrgica diferida",
            "preguntaInicial": "Un varón de 62 años desarrolla al día 9 tras una lisis de adherencias salida de 750 mL diarios de líquido bilioso corrosivo por la herida abdominal junto con fiebre de 38.6 °C e hipokalemia: ¿cómo clasificas esta fístula, qué factores predicen que no cerrará espontáneamente y cómo aplicas paso a paso el protocolo SOWATS evitando el error fatal de reoperar de inmediato?",
            "resumen": {
                "intro": "Una fístula enterocutánea (FEC) es una comunicación anormal entre la luz gastrointestinal y la piel que constituye una de las complicaciones más complejas de la cirugía abdominal. Entre 75 y 85 por ciento son posoperatorias —por fuga anastomótica, enterotomía inadvertida o lesión térmica— y 15 a 25 por ciento espontáneas por Crohn, neoplasia, diverticulitis o radiación. La mortalidad ha descendido por debajo del 10 al 15 por ciento gracias al protocolo SOWATS, que prioriza sepsis, nutrición y paciencia biológica sobre la cirugía precipitada.",
                "secciones": [
                    {
                        "titulo": "Clasificación integral de las fístulas enterocutáneas y acrónimo FRIENDS",
                        "rotulos": [
                            "Clasificación por gasto",
                            "Anatomía y etiología",
                            "Cierre espontáneo",
                            "Factores FRIENDS",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b4-svg-fistulas-sowats",
                            "Clasificación por gasto diario, determinantes FRIENDS de no cierre espontáneo y secuencia completa del protocolo SOWATS.",
                        ),
                        "puntos": [
                            "La clasificación fisiológica según el volumen diario del efluente es el predictor más inmediato de morbilidad metabólica y probabilidad de cierre: fístulas de gasto bajo (<200 mL/día), gasto moderado (200 a 500 mL/día) y gasto alto (>500 mL/día). Las fístulas proximales (duodeno, yeyuno proximal) suelen generar gastos elevados ricos en bicarbonato, potasio, sodio, zinc y enzimas digestivas que provocan deshidratación rápida, acidosis metabólica y excoriación cutánea severa.",
                            "Desde la perspectiva anatómica se describe el órgano de origen (gástrica, duodenal, yeyunal, ileal o colónica), si el trayecto es simple o complejo con cavidad de absceso intermedia, y si compromete menos o más del 50 por ciento de la circunferencia intestinal (fístula lateral frente a terminal o completa). La etiología se divide en posoperatoria (75–85 por ciento, con mayor potencial de cierre espontáneo si el intestino remanente está sano) y espontánea (15–25 por ciento, casi siempre quirúrgica tras controlar la enfermedad de base).",
                            "Aproximadamente el 30 al 50 por ciento de las fístulas posoperatorias favorables —de bajo gasto, trayecto largo mayor de 2 centímetros, origen colónico o ileal distal, sin sepsis ni obstrucción— cierran espontáneamente en las primeras 4 a 6 semanas bajo manejo conservador óptimo. Si tras 6 a 8 semanas sin sepsis ni desnutrición el gasto permanece estable sin tendencia al descenso, el cierre espontáneo resulta improbable y debe planificarse reconstrucción diferida.",
                            "Los factores anatómicos y biológicos que impiden definitivamente el cierre espontáneo se resumen en el acrónimo clásico FRIENDS: Foreign body (cuerpo extraño como malla o sutura gruesa en el trayecto), Radiation (intestino irradiado isquémico), Infection o Inflammatory bowel disease (sepsis no drenada o enfermedad inflamatoria intestinal activa), Epithelialization (epitelización mucocutánea directa tipo labio), Neoplasm (neoplasia maligna en el origen), Distal obstruction (obstrucción intestinal distal) y Short tract (trayecto corto menor de 2 cm o disrupción >50 % de la circunferencia).",
                        ],
                    },
                    {
                        "titulo": "S de SOWATS: control inmediato de sepsis y reanimación hidroelectrolítica",
                        "rotulos": [
                            "Sepsis como causa #1",
                            "Drenaje y antibióticos",
                            "Reanimación y electrolitos",
                            "Cuándo reoperar pronto",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Control prioritario del foco séptico intraabdominal y corrección del choque e inflamación endotelial en la fase aguda.",
                        ),
                        "puntos": [
                            "La sepsis intraabdominal no controlada constituye la causa principal de muerte (hasta el 75 por ciento de los decesos) en pacientes con fístula enterocutánea y bloquea cualquier anabolismo nutricional. Por ello, la letra S del protocolo SOWATS exige investigar de inmediato focos ocultos mediante tomografía abdominopélvica con contraste oral e intravenoso ante fiebre, leucocitosis, taquicardia o deterioro general.",
                            "Las colecciones encapsuladas y abscesos intraabdominales deben evacuarse preferentemente mediante drenaje percutáneo guiado por tomografía o ultrasonido, evitando una reintervención abdominal abierta innecesaria en plena fase de adherencias inflamatorias friables. La antibioticoterapia empírica de amplio espectro se reserva para pacientes con sepsis clínica o infección sistémica comprobada, ajustándola por cultivos y suspendiéndola una vez controlado el foco para no seleccionar patógenos multirresistentes ni candidiasis.",
                            "De forma simultánea se corrigen la hipovolemia y los trastornos ácido-base y electrolíticos específicos de cada segmento: las fístulas gástricas generan alcalosis metabólica hipoclorémica e hipokalémica; las duodenales, pancreatobiliares y yeyunales proximales producen acidosis metabólica hiperclorémica por pérdida masiva de bicarbonato, sodio, potasio y magnesio. Debe cuantificarse rigurosamente el gasto de la fístula cada 24 horas y reponerlo volumen por volumen con soluciones balanceadas suplementadas.",
                            "Solo existe una indicación de cirugía urgente en las primeras semanas: peritonitis difusa generalizada con fuga libre no contenida, isquemia intestinal o hemorragia no controlable, en cuyo caso la meta no es una anastomosis arriesgada en terreno séptico sino lavar, drenar y exteriorizar los cabos como estoma proximal controlado (operación de control de foco).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente con fístula yeyunal proximal de alto gasto (1,100 mL/día) presenta hipotensión leve, bicarbonato sérico de 14 mEq/L, potasio de 2.9 mEq/L, magnesio de 1.2 mg/dL y fiebre de 38.7 °C. ¿Cuáles son tus tres acciones inmediatas en las primeras 6 horas?",
                            "respuesta": "1) Reanimación hidroelectrolítica dirigida con cristaloides balanceados más reposición IV de potasio, magnesio y bicarbonato midiendo estrictamente el gasto cada 24 h; 2) Búsqueda y control de foco séptico mediante TC abdominopélvica con contraste para drenaje percutáneo de cualquier colección y antibióticos dirigidos; 3) Protección inmediata de la piel perifistulosa evitando cualquier intento de cierre quirúrgico prematuro.",
                        },
                    },
                    {
                        "titulo": "O de SOWATS: optimización nutricional enteral, parenteral y control farmacológico",
                        "rotulos": [
                            "Metas calórico-proteicas",
                            "Vía enteral vs. NPT",
                            "Fistuloclisis y oligoelementos",
                            "Reducción del gasto",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Soporte nutricional enteral y parenteral, prevención del síndrome de realimentación y monitoreo metabólico estrecho.",
                        ),
                        "puntos": [
                            "Una vez resuelta la inestabilidad hemodinámica y drenada la sepsis, la optimización nutricional busca revertir el catabolismo severo y alcanzar balance nitrogenado positivo. Las guías ASPEN-FELANPE recomiendan aportar entre 25 y 35 kilocalorías/kg/día y 1.5 a 2.0 gramos/kg/día de proteína (hasta 2.5 g/kg/día en fístulas de muy alto gasto o abdomen abierto), iniciando con precaución y tiamina para prevenir síndrome de realimentación en pacientes previamente desnutridos.",
                            "La selección entre nutrición enteral y nutrición parenteral total (NPT) depende del gasto y de la longitud de intestino delgado funcional disponible. Si el paciente conserva más de 120 a 150 centímetros de intestino delgado funcional sin obstrucción distal y el gasto permanece manejable (<500 mL/día), la vía enteral u oral es preferible por preservar la barrera mucosa, la inmunidad intestinal y evitar colestasis e infecciones de catéter central; en fístulas proximales de alto gasto o intolerancia enteral, la NPT resulta indispensable (sola o combinada con aporte enteral trófico).",
                            "En fístulas con boca distal accesible y al menos 120 centímetros de intestino distal sano, la fistuloclisis —infusión controlada de fórmula enteral o reinfusión del quimo recogido hacia el asa eferente— permite suspender la NPT, revertir el daño hepático asociado a parenteral y preparar el intestino distal antes de la cirugía. Además deben suplementarse rutinariamente zinc, selenio, cobre, vitamina C y vitaminas hidrosolubles perdidas en el efluente.",
                            "Para disminuir un gasto excesivo (>500 mL/día) que dificulte el equilibrio hidroelectrolítico o el cuidado de la herida se aplican medidas secuenciales: restringir líquidos hipotónicos orales prefiriendo soluciones de rehidratación oral isoosmolares, inhibidores de bomba de protones a dosis plena (omeprazol IV/VO), antidiarreicos de motilidad como loperamida (hasta 16–32 mg/día en dosis divididas) o codeína, y análogos de somatostatina (octreótide) seleccionados por periodos cortos cuando el gasto alto impide el manejo cutáneo o hídrico.",
                        ],
                    },
                    {
                        "titulo": "W y A de SOWATS: cuidado avanzado de la herida y definición anatómica precisa",
                        "rotulos": [
                            "Protección perifistulosa",
                            "TPN selectiva en heridas",
                            "Fistulografía directa",
                            "TC y tránsito intestinal",
                        ],
                        "puntos": [
                            "La letra W (Wound care) protege la piel de la autodigestión por bilis y jugo pancreático, que provoca dermatitis erosiva severa e impide sellar bolsas. Con apoyo de estomaterapia se aplican barreras hidrocoloides, pasta de karaya o pectina, óxido de zinc y bolsas colectoras a medida para cuantificar exactamente el gasto diario.",
                            "En heridas abiertas complejas donde la bolsa no sella, puede usarse selectivamente terapia de presión negativa (TPN) aislando la boca fistulosa mediante un anillo o puente hacia una bolsa separada mientras la TPN granula la herida periférica, jamás succionando directamente sobre intestino expuesto.",
                            "La letra A (Anatomy) se realiza tras controlar la sepsis (habitualmente entre la segunda y cuarta semana) para identificar segmento de origen, longitud del trayecto, cavidades de absceso, permeabilidad distal y longitud de intestino sano remanente.",
                            "El estudio anatómico combina fistulografía directa con contraste hidrosoluble por catéter fino, tomografía abdominopélvica con contraste oral e intravenoso y tránsito intestinal o enema hidrosoluble para descartar obstrucción distal, neoplasia o enfermedad inflamatoria subyacente.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un paciente estable con fístula ileocutánea persistente a la cuarta semana, la fistulografía demuestra un trayecto corto de 1.2 cm, disrupción mayor del 60 % de la circunferencia y una estenosis distal fibrosa. ¿Qué implica este hallazgo anatómico respecto al cierre espontáneo y al momento de operar?",
                            "respuesta": "Reúne dos factores FRIENDS claros (trayecto corto <2 cm con gran disrupción y obstrucción distal), por lo que la probabilidad de cierre espontáneo es prácticamente nula. Sin embargo, NO debe operarse de inmediato en la cuarta semana: se completa la optimización nutricional y se difiere la resección definitiva hasta que el abdomen esté blando (>=3–6 meses).",
                        },
                    },
                    {
                        "titulo": "T de SOWATS: momento quirúrgico óptimo (timing diferido) y criterios de maduración",
                        "rotulos": [
                            "Regla de 3 a 6 meses",
                            "Obliteración adhesiva",
                            "Signos de abdomen blando",
                            "Metas nutricionales preop",
                        ],
                        "puntos": [
                            "Uno de los principios más importantes que debe interiorizar el cirujano R2 es que el momento de operar una fístula enterocutánea (Timing) define el pronóstico técnico tanto como la habilidad manual. Entre las semanas 2 y 12 tras una laparotomía complicada, la cavidad peritoneal desarrolla la denominada peritonitis adhesiva obliterativa: adherencias densas, hipervascularizadas y friables que convierten cualquier enterólisis prematura en una lluvia de enterotomías inadvertidas y nuevas fístulas recurrentes.",
                            "Por ello, las series modernas y el protocolo SOWATS recomiendan diferir la cirugía reconstructiva definitiva un mínimo de 3 a 6 meses desde la última laparotomía (frecuentemente 6 meses o más en pacientes con abdomen abierto previo o múltiples reintervenciones). Esta espera planificada —frecuentemente con nutrición parenteral domiciliaria o apoyo enteral ambulatorio— permite que las adherencias maduren en planos avasculares disecables y que el paciente recupere masa muscular.",
                            "Existen signos clínicos clásicos en la exploración física que anuncian que la cavidad abdominal ha madurado lo suficiente para operar con seguridad: abdomen blando y depresible al palparlo, ausencia de induración leñosa perifistulosa, movilidad libre de la piel o del injerto cutáneo al pellizcarlo sobre las asas subyacentes (signo del pellizco positivo) y prolapso suave de la mucosa fistulosa.",
                            "Antes de fijar la fecha quirúrgica deben verificarse criterios objetivos de preparación: sepsis totalmente erradicada por semanas, reactantes inflamatorios normalizados (PCR normal), albúmina sérica optimizada por encima de 3.0 a 3.5 g/dL, prealbúmina y peso corporal en ascenso estable, ausencia de anemia severa y anatomía completa documentada con todo el equipo multidisciplinario coordinado.",
                        ],
                    },
                    {
                        "titulo": "S final de SOWATS: estrategia quirúrgica definitiva y reconstrucción parietal",
                        "rotulos": [
                            "Acceso en zona virgen",
                            "Enterólisis completa",
                            "Resección y anastomosis",
                            "Cierre de pared seguro",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de anastomosis intestinal libre de tensión, perfusión adecuada y cierre parietal definitivo en reconstrucción de fístulas.",
                        ),
                        "puntos": [
                            "La estrategia quirúrgica definitiva exige tiempo operatorio amplio, reserva sanguínea y acceso abdominal siempre en una zona virgen alejada de la cicatriz previa y de la fístula para entrar al peritoneo libre sin lesionar asas adheridas.",
                            "Dentro de la cavidad se completa enterólisis desde el ligamento de Treitz hasta la válvula ileocecal descartando obstrucciones distales ocultas y reparando cualquier desgarro seromuscular con técnica fría para evitar perforaciones térmicas tardías.",
                            "El gesto definitivo de elección es la resección segmentaria en bloque del asa fistulosa y del segmento enfermo o estenótico seguida de anastomosis primaria bien perfundida sin tensión en tejido sano; el cierre simple (rafia aislada) recurre en más de 35 a 40 por ciento y debe evitarse.",
                            "La anastomosis se protege interponiendo epiplón mayor y cerrando la pared preferentemente de forma primaria sin tensión; si un defecto amplio exige refuerzo en campo contaminado, se evita malla sintética en contacto visceral directo, optando por plano retromuscular o refuerzo biosintético/biológico.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Protocolo SOWATS paso a paso en fístulas enterocutáneas",
                    "columnas": ["Fase SOWATS", "Objetivo clínico principal", "Herramientas clave", "Error crítico a evitar"],
                    "filas": [
                        ["S — Sepsis", "Erradicar foco infeccioso y reanimar", "TC contrastada, drenaje percutáneo, reposición hidroelectrolítica", "Reoperar de urgencia sin peritonitis difusa ni drenar abscesos"],
                        ["O — Optimización", "Balance nitrogenado positivo y control de gasto", "Enteral/NPT 25–35 kcal/kg, proteína 1.5–2.0 g/kg, IBP, loperamida", "Mantener ayuno prolongado sin soporte ni reponer magnesio/zinc"],
                        ["W — Wound care", "Proteger piel perifistulosa y medir efluente", "Estomaterapia, bolsas a medida, barreras cutáneas, TPN con aislamiento", "Dejar bilis en contacto con piel o aplicar succión directa sobre intestino"],
                        ["A — Anatomía", "Mapear origen, trayecto y permeabilidad distal", "Fistulografía hidrosoluble, TC con contraste, estudio distal", "Entrar a quirófano sin descartar obstrucción distal o neoplasia"],
                        ["T — Timing", "Esperar maduración adhesiva y anabolismo", "Diferir >=3–6 meses, abdomen blando, albúmina >3.0–3.5 g/dL", "Operar entre semanas 2 y 12 en plena peritonitis obliterativa"],
                        ["S — Strategy", "Resección definitiva sin recurrencia", "Acceso en zona virgen, enterólisis total, resección + anastomosis", "Intentar cierre simple (rafia) del orificio fistuloso"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar reoperar para cerrar una fístula enterocutánea entre la segunda y la duodécima semana durante la fase de peritonitis adhesiva obliterativa.",
                    "Subestimar las pérdidas de bicarbonato, potasio, magnesio y zinc en una fístula yeyunal de alto gasto (>500 mL/día), precipitando acidosis y arritmias.",
                    "Descuidar el cuidado de la piel perifistulosa permitiendo excoriación química severa que impide colocar bolsas y prolonga la estancia.",
                    "Realizar sutura simple o rafia aislada sobre el orificio fistuloso en lugar de resección segmentaria con anastomosis en intestino sano.",
                    "Entrar a reconstrucción definitiva con sepsis oculta persistente, hipoalbuminemia grave (<2.5 g/dL) o sin descartar obstrucción intestinal distal.",
                ],
                "perlas": [
                    "Entre el 75 y 85 por ciento de las fístulas enterocutáneas son posoperatorias y la sepsis no controlada es su principal causa de mortalidad.",
                    "Las fístulas de alto gasto (>500 mL/día) suelen originarse en duodeno o yeyuno proximal y exigen reposición estricta volumen por volumen y apoyo con NPT.",
                    "El acrónimo FRIENDS identifica con precisión qué fístulas no cerrarán espontáneamente y requerirán reconstrucción quirúrgica planificada.",
                    "Si hay más de 120–150 cm de intestino delgado funcional sin obstrucción distal, utilizar la vía enteral o la fistuloclisis protege la mucosa y evita complicaciones de la NPT.",
                    "Esperar al menos 3 a 6 meses hasta obtener abdomen blando, signo del pellizco positivo y albúmina >3.0–3.5 g/dL reduce drásticamente enterotomías y recurrencia.",
                    "La resección segmentaria con anastomosis primaria en tejido sano supera ampliamente al cierre simple del orificio fistuloso, que recurre en más de un tercio de los casos.",
                ],
            },
            "guion": {
                "entrada": "En este cuarto tema de Cirugía General R2 desmenuzaremos uno de los mayores retos de paciencia y criterio clínico en cirugía abdominal: las fístulas enterocutáneas, su clasificación por gasto, los factores FRIENDS y la ejecución rigurosa del protocolo SOWATS.",
                "puentes": [
                    "Primero clasificaremos cada fístula según su gasto diario, anatomía y los siete factores FRIENDS que impiden el cierre espontáneo.",
                    "Ahora atacaremos la prioridad cero del protocolo SOWATS: control de sepsis por drenaje percutáneo y corrección hidroelectrolítica dirigida.",
                    "Revisemos la optimización nutricional enteral y parenteral, la fistuloclisis y las estrategias farmacológicas para frenar fístulas de alto gasto.",
                    "Pasemos al cuidado avanzado de la herida perifistulosa y al mapeo anatómico preciso mediante fistulografía y tomografía contrastada.",
                    "Analicemos por qué el momento quirúrgico diferido de tres a seis meses protege contra la peritonitis adhesiva obliterativa.",
                    "Cerraremos en el quirófano definitivo: acceso en zona virgen, enterólisis completa y resección segmentaria con anastomosis libre de recurrencia.",
                ],
                "cierre": "En fístulas enterocutáneas, la disciplina del protocolo SOWATS demuestra una verdad quirúrgica fundamental: el mejor cirujano no es el que reopera más rápido, sino el que controla la sepsis, nutre al paciente y opera en el momento exacto.",
            },
            "tarjetas": [
                card("¿Qué porcentaje de las fístulas enterocutáneas son de origen posoperatorio y cuál es la causa principal de mortalidad?", "Del 75 al 85 % son posoperatorias (fuga anastomótica o enterotomía inadvertida) y la sepsis intraabdominal no controlada causa hasta el 75 % de las muertes."),
                card("¿Cómo se clasifican las fístulas enterocutáneas según su gasto diario en 24 horas?", "Bajo gasto: <200 mL/día; gasto moderado: 200 a 500 mL/día; alto gasto: >500 mL/día."),
                card("¿Qué significan las siete letras del acrónimo FRIENDS que impiden el cierre espontáneo de una fístula enterocutánea?", "Foreign body (cuerpo extraño), Radiation (radiación), Infection/IBD (infección o EII), Epithelialization (epitelización), Neoplasm (neoplasia), Distal obstruction (obstrucción distal) y Short tract (trayecto <2 cm)."),
                card("¿Qué alteración ácido-base y electrolítica predomina en una fístula yeyunal proximal o pancreatobiliar de alto gasto?", "Acidosis metabólica hiperclorémica por pérdida abundante de bicarbonato, acompañada de hipovolemia, hiponatremia, hipokalemia, hipomagnesemia y deficiencia de zinc."),
                card("¿Qué significan las seis letras del protocolo SOWATS para el manejo estructurado de fístulas enterocutáneas?", "Sepsis control, Optimization of nutrition, Wound care, Anatomy definition, Timing of surgery y Surgical strategy."),
                card("¿Cuál es el método preferente para controlar un absceso intraabdominal encapsulado asociado a una fístula enterocutánea sin peritonitis difusa?", "Drenaje percutáneo guiado por tomografía o ultrasonido más antibióticos dirigidos, evitando reoperar en fase de adherencias inflamatorias friables."),
                card("¿Cuáles son las metas calóricas y proteicas recomendadas por las guías ASPEN-FELANPE en adultos con fístula enterocutánea?", "Energía de 25 a 35 kcal/kg/día y proteína de 1.5 a 2.0 g/kg/día (hasta 2.5 g/kg/día en gastos muy altos o abdomen abierto)."),
                card("¿En qué consiste la fistuloclisis y qué requisito anatómico exige?", "Es la infusión controlada de nutrición enteral (o reinfusión del efluente) a través del orificio mucoso hacia el intestino distal, requiriendo al menos 120 cm de intestino delgado distal sano y permeable."),
                card("¿Qué medidas farmacológicas ayudan a reducir el volumen de una fístula enterocutánea de alto gasto?", "Restricción de líquidos hipotónicos orales, inhibidores de bomba de protones a dosis plena, loperamida (o codeína) y análogos de somatostatina (octreótide) en casos seleccionados."),
                card("¿Qué estudios definen mejor la anatomía (letra A de SOWATS) de una fístula enterocutánea una vez estabilizado el paciente?", "La fistulografía directa con contraste hidrosoluble combinada con tomografía abdominopélvica contrastada y estudio de tránsito o enema para descartar obstrucción distal."),
                card("¿Cuánto tiempo debe diferirse la cirugía definitiva de una fístula enterocutánea y qué signos clínicos confirman maduración abdominal?", "Al menos 3 a 6 meses desde la última laparotomía, esperando abdomen blando y depresible, signo del pellizco positivo sobre piel o injerto, sepsis resuelta y albúmina >3.0–3.5 g/dL."),
                card("¿Cuál es la técnica quirúrgica definitiva de elección para erradicar una fístula enterocutánea y por qué se evita el cierre simple?", "Resección segmentaria del asa afectada con anastomosis primaria en tejido sano; el cierre simple (rafia aislada) presenta tasas de recurrencia superiores al 35–40 %."),
            ],
            "preguntas": [
                preg(
                    "Un paciente posoperado de colectomía presenta al día 10 salida de 680 mL/día de contenido bilioso por el drenaje y la herida. ¿Cómo se clasifica esta fístula por gasto y cuál es su localización más probable?",
                    [
                        "Fístula de alto gasto (>500 mL/día), sugestiva de origen en intestino delgado proximal (duodeno o yeyuno)",
                        "Fístula de bajo gasto (<200 mL/día), típica de colon sigmoide",
                        "Fístula de gasto moderado (200–500 mL/día), exclusiva de estómago distal",
                        "Fístula espontánea benigna con cierre garantizado en 72 horas",
                    ],
                    0,
                    "Un efluente mayor de 500 mL/día define una fístula de alto gasto y su aspecto bilioso orienta a duodeno o yeyuno proximal con alto riesgo hidroelectrolítico.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en una fístula enterocutánea posoperatoria NO forma parte del acrónimo FRIENDS y, por tanto, favorece el cierre espontáneo?",
                    [
                        "Presencia de una estenosis mecánica distal al sitio fistuloso",
                        "Trayecto fistuloso largo de 4.5 cm sin sepsis ni cuerpo extraño en paciente bien nutrido",
                        "Epitelización completa entre la mucosa intestinal y la piel circundante",
                        "Antecedente de radioterapia pélvica intensa sobre el segmento afectado",
                    ],
                    1,
                    "Un trayecto largo (>2 cm) sin obstrucción, sepsis, radiación, neoplasia, epitelización ni cuerpo extraño ofrece la mayor probabilidad de cierre espontáneo con manejo conservador.",
                ),
                preg(
                    "Un paciente de 59 años con fístula enterocutánea de 12 días de evolución desarrolla fiebre de 38.8 °C, leucocitos de 18,000/µL y la TC revela un absceso pélvico encapsulado de 7 cm sin aire libre ni peritonitis difusa. Según el protocolo SOWATS, ¿cuál es la intervención prioritaria?",
                    [
                        "Laparotomía inmediata para resecar la fístula y realizar anastomosis primaria",
                        "Iniciar únicamente nutrición enteral hipercalórica y observar la fiebre",
                        "Drenaje percutáneo guiado por imagen del absceso más antibioticoterapia dirigida y reanimación hidroelectrolítica",
                        "Aplicar pegamento de fibrina por el orificio cutáneo para sellar la fístula",
                    ],
                    2,
                    "Controlar la sepsis (primera S de SOWATS) mediante drenaje percutáneo evita una reintervención traumática en fase inflamatoria y permite luego optimizar la nutrición.",
                ),
                preg(
                    "Un paciente con fístula ileal de 350 mL/día conserva 210 cm de intestino delgado proximal sano, sin obstrucción distal ni íleo, y se encuentra hemodinámicamente estable tras drenar un absceso. Según las guías ASPEN-FELANPE, ¿qué estrategia nutricional es más adecuada inicialmente?",
                    [
                        "Ayuno absoluto estricto con soluciones glucosadas periféricas por 6 semanas",
                        "NPT exclusiva prohibiendo permanentemente cualquier estímulo enteral",
                        "Ingesta libre de grandes volúmenes de agua simple y jugos hipotónicos",
                        "Prueba estructurada de nutrición enteral u oral con vigilancia del gasto, complementando con NPT solo si no se cubren metas calórico-proteicas o el gasto se descontrola",
                    ],
                    3,
                    "Si existe longitud intestinal funcional suficiente (>120–150 cm) sin obstrucción distal y gasto manejable, la vía enteral preserva la mucosa y reduce complicaciones de la NPT.",
                ),
                preg(
                    "En una fístula yeyunal proximal de alto gasto, ¿qué efecto contraproducente produce permitir que el paciente beba grandes cantidades de agua simple o líquidos hipotónicos para calmar la sed?",
                    [
                        "Incrementa bruscamente el gasto fistuloso y empeora la pérdida neta de sodio y bicarbonato",
                        "Acelera el cierre espontáneo del trayecto al lavar las enzimas pancreáticas",
                        "Induce alcalosis hipoclorémica grave en menos de 6 horas",
                        "Disminuye el volumen del efluente por ósmosis inversa inmediata",
                    ],
                    0,
                    "Los líquidos hipotónicos orales inducen secreción neta de sodio hacia el yeyuno proximal, disparando el volumen del efluente; deben reemplazarse por soluciones isoosmolares de rehidratación.",
                ),
                preg(
                    "¿Cuál es la razón biológica principal por la cual el protocolo SOWATS prohíbe intentar la cirugía reconstructiva definitiva de una fístula enterocutánea entre la tercera y la décima semana posoperatoria?",
                    [
                        "Porque las suturas absorbibles pierden fuerza exclusivamente en ese intervalo",
                        "Por la presencia de peritonitis adhesiva obliterativa densa e hipervascularizada que multiplica enterotomías inadvertidas y recurrencia fistulosa",
                        "Porque las pruebas de imagen no pueden realizarse antes de las 12 semanas",
                        "Porque el riesgo de fístula solo existe si se opera después de los 6 meses",
                    ],
                    1,
                    "Entre las semanas 2 y 12 las adherencias peritoneales son sumamente densas y friables; diferir >=3–6 meses hasta que maduren reduce drásticamente la morbimortalidad quirúrgica.",
                ),
                preg(
                    "Al llegar al sexto mes con abdomen blando, sepsis resuelta y albúmina de 3.6 g/dL, entras a quirófano para reparar una fístula ileocutánea con trayecto epitelizado. ¿Cuál es la estrategia técnica correcta para entrar al abdomen y resolver la fístula?",
                    [
                        "Incindir directamente sobre el orificio fistuloso y colocar tres puntos simples de cierre sin resecar intestino",
                        "Realizar únicamente un bypass intestinal dejando la fístula in situ sin resecar",
                        "Acceder por una zona virgen alejada de la cicatriz, completar enterólisis de Treitz a válvula ileocecal, resecar en bloque el segmento fistuloso y realizar anastomosis primaria en tejido sano",
                        "Colocar una malla de polipropileno directamente sobre el asa fistulosa para sellarla",
                    ],
                    2,
                    "El acceso en zona virgen evita lesiones iniciales, la enterólisis completa descarta obstrucciones distales y la resección segmentaria con anastomosis primaria minimiza la recurrencia.",
                ),
                preg(
                    "¿Qué signo clínico en la exploración física del abdomen indica mejor que las adherencias intraabdominales han madurado lo suficiente para programar la reconstrucción definitiva tras un abdomen abierto con fístula?",
                    [
                        "Abdomen rígido en tabla con piel adherida inmóvil sobre las asas",
                        "Elevación persistente de proteína C reactiva superior a 120 mg/L",
                        "Incremento súbito del gasto fistuloso de 200 a 900 mL/día",
                        "Abdomen blando y depresible con signo del pellizco positivo (deslizamiento libre de la piel o injerto sobre las asas subyacentes)",
                    ],
                    3,
                    "El signo del pellizco positivo sobre la cicatriz o el injerto junto con un abdomen blando y prolapso mucoso suave indica remodelación de las adherencias y plano seguro de disección.",
                ),
            ],
            "caso": {
                "titulo": "Protocolo SOWATS en acción: de la fístula aguda a la reconstrucción segura",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A los 10 días de una laparotomía por obstrucción intestinal con lisis de adherencias difíciles, un paciente de 60 años drena 820 mL/día de líquido amarillo-verdoso por la herida media, presenta fiebre de 38.5 °C, FC 114 lpm, K+ 3.0 mEq/L, HCO3- 16 mEq/L y eritema doloroso en la piel perifistulosa. La TC muestra una colección encapsulada de 6 cm adyacente sin peritonitis difusa. ¿Cuál es tu conducta inicial?",
                        "opciones": [
                            {"t": "Llevarlo de inmediato a laparotomía para intentar cerrar el orificio con sutura simple", "ok": False, "ir": "n1", "fb": "Error crítico: operar sin peritonitis difusa en fase inflamatoria con rafia simple conlleva enorme recurrencia y mortalidad."},
                            {"t": "Aplicar S-O-W de SOWATS: drenaje percutáneo de la colección, antibiótico dirigido, reposición hidroelectrolítica estricta, NPT inicial y estomaterapia con bolsa colectora", "ok": True, "ir": "n2", "fb": "Inicio impecable: controlas la sepsis sin reoperar, corriges acidosis/hipokalemia, proteges la piel y aseguras nutrición."},
                            {"t": "Permitir dieta libre con abundante agua simple y retirar todos los drenajes sin imagen", "ok": False, "ir": "n1", "fb": "Contraproducente: dispara el gasto de la fístula y deja sin control el absceso intraabdominal."},
                        ],
                    },
                    "n2": {
                        "texto": "Al mes el paciente está afebril, sin abscesos y con gasto reducido a 380 mL/día gracias a omeprazol, loperamida y nutrición controlada. La fistulografía hidrosoluble y la TC muestran origen en íleon medio con trayecto corto de 1.3 cm, cuerpo extraño (sutura/malla previa) y una estenosis distal parcial. ¿Qué concluyes sobre el pronóstico y cuándo operas?",
                        "opciones": [
                            {"t": "Presenta tres factores FRIENDS (trayecto corto, cuerpo extraño y obstrucción distal), por lo que no cerrará sola; continuar optimización nutricional y diferir cirugía definitiva >=3–6 meses hasta abdomen blando", "ok": True, "ir": "n3", "fb": "Razonamiento quirúrgico experto: reconoces la necesidad de cirugía definitiva pero respetas el tiempo biológico contra la peritonitis obliterativa."},
                            {"t": "Programar laparotomía mañana mismo en la semana 4 porque ya sabemos que no cerrará espontáneamente", "ok": False, "ir": "n2", "fb": "Demasiado temprano: entre las semanas 2 y 12 las adherencias obliterativas causan múltiples enterotomías y fracaso quirúrgico."},
                            {"t": "Dar de alta sin seguimiento asumiendo que cerrará sola en dos semanas más", "ok": False, "ir": "n2", "fb": "Incorrecto: los factores FRIENDS impiden el cierre espontáneo y el paciente requiere soporte estructurado hasta su cirugía."},
                        ],
                    },
                    "n3": {
                        "texto": "A los 5 meses el paciente tiene abdomen blando con signo del pellizco positivo, peso recuperado, PCR normal y albúmina de 3.7 g/dL. Entras a quirófano para cirugía definitiva. ¿Cuál es la secuencia técnica correcta?",
                        "opciones": [
                            {"t": "Abrir directamente sobre la boca fistulosa y aplicar dos puntos simples sin explorar el resto del intestino", "ok": False, "ir": "n3", "fb": "Doble error: alto riesgo de lesionar asas al entrar y recurrencia >35 % por cierre simple sin resolver la estenosis distal."},
                            {"t": "Acceder en zona virgen, enterólisis completa descartando obstrucciones distales, resección segmentaria en bloque de la fístula y estenosis con anastomosis primaria sana e interposición de epiplón", "ok": True, "ir": "fin", "fb": "Ejecución quirúrgica definitiva de libro: máxima seguridad y mínima tasa de recurrencia."},
                            {"t": "Colocar únicamente terapia de presión negativa definitiva sin resecar el intestino", "ok": False, "ir": "n3", "fb": "La TPN no corrige una fístula con obstrucción distal, cuerpo extraño y trayecto corto."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia. Aplicaste cada fase del protocolo SOWATS, identificaste los factores FRIENDS y ejecutaste la resección definitiva en el momento biológico óptimo.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASPEN-FELANPE — Clinical Guidelines: Nutrition Support of Adult Patients With Enterocutaneous Fistula (Kumpf VJ et al., JPEN)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27913762/"},
                {"nombre": "Visschers RG et al. — Treatment Strategies in 135 Consecutive Patients with Enterocutaneous Fistulas: Protocolo SOWATS (World J Surg)", "anio": 2008, "url": "https://pubmed.ncbi.nlm.nih.gov/18175171/"},
                {"nombre": "Evenson AR, Fischer JE — Current Management of Enterocutaneous Fistula (J Gastrointest Surg)", "anio": 2006, "url": "https://pubmed.ncbi.nlm.nih.gov/16504787/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b4-complicaciones-laparoscopia",
            "numero": 5,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Complicaciones de la cirugía laparoscópica",
            "subtitulo": "Técnicas de acceso seguro (Veress, Hasson, óptico y Palmer), manejo de lesión vascular mayor e intestinal térmica, embolia por CO2, hernias de puerto y conversión temprana",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Acceso seguro Veress/Hasson/Palmer, rescate de lesión vascular mayor e intestinal térmica, embolia gaseosa por CO2 y criterios de conversión segura",
            "preguntaInicial": "Al introducir el primer trocar umbilical en un paciente delgado se observa sangre roja pulsátil por el puerto acompañada de descenso brusco de la presión arterial a 65/40 mmHg, mientras en otra sala un paciente durante la insuflación presenta caída súbita del EtCO2 de 36 a 11 mmHg con soplo cardiaco en rueda de molino: ¿cómo actúas en los primeros 60 segundos ante cada crisis y qué reglas previenen las complicaciones laparoscópicas graves?",
            "resumen": {
                "intro": "La laparoscopía reduce dolor, infección y estancia hospitalaria, pero introduce complicaciones graves asociadas al acceso inicial, al neumoperitoneo con CO2 y a la energía electroquirúrgica. Más de la mitad de las lesiones vasculares mayores y viscerales ocurren al establecer el neumoperitoneo e insertar los puertos. Para el cirujano R2, dominar las técnicas de acceso seguro, rescatar en segundos una lesión aortoilíaca o una embolia gaseosa, detectar el daño térmico tardío y convertir a tiempo resulta indispensable.",
                "secciones": [
                    {
                        "titulo": "Técnicas de acceso laparoscópico seguro: Veress, Hasson, trocar óptico y punto de Palmer",
                        "rotulos": [
                            "Aguja de Veress",
                            "Técnica abierta Hasson",
                            "Trocar óptico directo",
                            "Punto de Palmer",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b4-svg-complicaciones-lap",
                            "Estrategias de acceso laparoscópico seguro, rescate de lesión vascular mayor e intestinal, embolia por CO2 y cierre de puertos.",
                        ),
                        "puntos": [
                            "El acceso cerrado con aguja de Veress exige elevar la pared, angular a 45 grados hacia la pelvis en delgados (90 grados en obesos) y percibir dos clics. Antes de insuflar a alto flujo se confirman aspiración negativa, prueba de la gota salina y, sobre todo, presión inicial menor de 8 a 10 mmHg a flujo bajo, que es el indicador más fiable de posición intraperitoneal.",
                            "La técnica abierta de Hasson incide fascia y peritoneo bajo visión directa con fijación fascial y trocar romo antes de insuflar. Aunque puede lesionar un asa firmemente adherida bajo la cicatriz, elimina prácticamente las lesiones vasculares retroperitoneales mayores del primer puerto.",
                            "El trocar óptico transparente aloja la cámara de cero grados dentro del obturador para visualizar cada plano parietal hasta cruzar el peritoneo con rotación suave, resultando muy útil en pacientes con obesidad severa sin empujar ciegamente contra la columna.",
                            "Ante cicatrices medias o peritonitis previas, el acceso alternativo más seguro es el punto de Palmer: hipocondrio izquierdo, 3 cm bajo el reborde costal en la línea medioclavicular, siempre tras descomprimir el estómago con sonda orogástrica y descartar esplenomegalia o cirugías locales.",
                        ],
                    },
                    {
                        "titulo": "Reconocimiento y rescate inmediato de lesión vascular mayor retroperitoneal",
                        "rotulos": [
                            "Anatomía de riesgo",
                            "Dejar trocar in situ",
                            "Laparotomía inmediata",
                            "Control y reparación",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Coordinación estéril inmediata del equipo quirúrgico para transición sin demora desde laparoscopía a laparotomía de rescate.",
                        ),
                        "puntos": [
                            "En pacientes delgados bajo decúbito supino, la bifurcación aórtica y los vasos ilíacos comunes se encuentran a apenas 2 a 4 centímetros por detrás del ombligo, siendo la arteria ilíaca común derecha el vaso mayor más frecuentemente lesionado durante la inserción ciega de la aguja de Veress o del primer trocar. Su incidencia es baja (0.04 a 0.1 por ciento), pero conlleva una mortalidad del 10 al 20 por ciento si el reconocimiento se retrasa porque la hemorragia puede quedar oculta inicialmente en el retroperitoneo.",
                            "Los signos de alarma inmediata incluyen salida de sangre roja pulsátil o venosa masiva por el trocar, aparición de un hematoma retroperitoneal expansivo en línea media o pelvis al introducir la cámara, o hipotensión súbita inexplicable inmediatamente después del acceso. Ante esta emergencia rige una regla absoluta: dejar el trocar o la aguja in situ para que actúe temporalmente como tapón hemostático y guía anatómica del sitio exacto de punción, mientras se avisa de inmediato a anestesiología y se activa el protocolo de transfusión masiva.",
                            "Jamás debe perderse tiempo valioso intentando reparar por vía laparoscópica una lesión de aorta, vena cava inferior o vasos ilíacos comunes. La conducta obligatoria es realizar una laparotomía media xifopúbica amplia en segundos, ejercer compresión digital o con torunda directa sobre la aorta suprarrenal o el sitio sangrante, evacuar coágulos y solicitar apoyo urgente de cirugía vascular mientras se reanima con hemoderivados 1:1:1.",
                            "Una vez obtenido el control vascular proximal y distal adecuado, se inspeccionan siempre tanto la pared anterior como la pared posterior del vaso lesionado (las punciones por trocar suelen ser transfixiantes) y se repara con sutura vascular fina de polipropileno 4-0 o 5-0 o parche/injerto según la magnitud del desgarro. También debe revisarse todo el intestino interpuesto antes de cerrar para descartar perforación asociada por el mismo trayecto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el acceso umbilical con aguja de Veress en una paciente de 50 kg con IMC de 19 kg/m², al aspirar con jeringa obtienes sangre roja rutilante a presión y la presión arterial cae a 70/45 mmHg. ¿Cuál es la secuencia inmediata de los primeros 60 segundos?",
                            "respuesta": "Dejar la aguja de Veress in situ sin retirarla para mantener efecto de taponamiento y señalar el sitio exacto, suspender cualquier intento de insuflación, alertar a anestesiología activando protocolo de transfusión masiva, solicitar instrumental vascular y ejecutar laparotomía media inmediata con compresión directa del vaso lesionado.",
                        },
                    },
                    {
                        "titulo": "Lesión intestinal mecánica y térmica inadvertida: diagnóstico de peritonitis tardía",
                        "rotulos": [
                            "Mecanismos de daño",
                            "Acoplamiento eléctrico",
                            "Presentación 24–72 h",
                            "Conducta ante sospecha",
                        ],
                        "puntos": [
                            "La perforación de intestino delgado, colon o estómago es la causa líder de mortalidad tardía en laparoscopía porque 40 a 60 por ciento pasa inadvertida inicialmente. Ocurre por trauma mecánico directo (trocar, Veress o pinzas fuera de cámara) o lesión térmica por energía monopolar o ultrasónica.",
                            "El programa FUSE de SAGES identifica cuatro causas de daño electroquirúrgico oculto: dispersión térmica lateral, defectos de aislamiento en la vaina, acoplamiento directo al tocar otra pinza o la cámara, y acoplamiento capacitivo en cánulas híbridas metal-plástico. Una quemadura transmural suele lucir intacta al inicio y perforarse días después.",
                            "Mientras la perforación mecánica debuta en las primeras 12 a 24 horas, la lesión térmica se manifiesta tardíamente entre las 24 y 72 horas (hasta el día 5–7) con dolor progresivo, taquicardia, fiebre y leucocitosis o leucopenia antes de precipitar peritonitis fecal y choque séptico.",
                            "Las lesiones reconocidas en quirófano se reparan de inmediato (cierre primario en dos planos si es limpia <50 % de circunferencia, o resección y anastomosis ante daño térmico extenso). En el posoperatorio, todo paciente laparoscópico que empeora a las 24–48 horas requiere TC con contraste hidrosoluble y reexploración temprana.",
                        ],
                    },
                    {
                        "titulo": "Fisiopatología y manejo de emergencia de la embolia gaseosa por CO2",
                        "rotulos": [
                            "Mecanismo y factores",
                            "Descenso de EtCO2",
                            "Posición de Durant",
                            "Soporte y reanimación",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Fisiopatología del bloqueo de cavidades derechas por embolia gaseosa venosa con caída abrupta del gasto cardiaco y del EtCO2.",
                        ),
                        "puntos": [
                            "La embolia gaseosa venosa clínicamente significativa por dióxido de carbono (CO2) es un evento raro (menos de 0.1 por ciento) pero fulminante, causado por la insuflación directa de gas dentro de un vaso venoso mayor mal canalizado con la aguja de Veress o por entrada de gas bajo presión hacia senos venosos abiertos durante resecciones hepáticas o pélvicas. Aunque el CO2 es mucho más soluble en sangre que el aire ambiental, un volumen rápido masivo forma un tapón gaseoso en el tracto de salida del ventrículo derecho (air-lock), obstruyendo el flujo hacia la circulación pulmonar.",
                            "El signo monitorizado más precoz y sensible en quirófano es una caída súbita y profunda del dióxido de carbono al final de la espiración (EtCO2) en la capnografía por aumento masivo del espacio muerto alveolar, seguida en segundos por hipoxemia severa, hipotensión refractaria, elevación de la presión venosa central, arritmias ventriculares y el hallazgo auscultatorio clásico de un soplo precordial áspero en rueda de molino.",
                            "El manejo de emergencia exige acción sincronizada inmediata: primero, detener instantáneamente la insuflación y abrir todas las válvulas para evacuar por completo el neumoperitoneo (impidiendo el ingreso adicional de gas); segundo, colocar al paciente en posición de Durant (decúbito lateral izquierdo estricto con Trendelenburg pronunciado) para atrapar la burbuja de gas en el ápex del ventrículo derecho y liberar el tracto de salida pulmonar.",
                            "Tercero, ventilar con oxígeno al 100 por ciento suspendiendo óxido nitroso si se utilizaba, hiperventilar moderadamente para depurar el CO2 disuelto y expandir volumen intravascular con vasopresores para sostener la perfusión coronaria. Si existe o se coloca un catéter venoso central en aurícula derecha, se intenta aspirar el émbolo gaseoso directamente; ante paro cardiorrespiratorio se inician compresiones torácicas que además fragmentan mecánicamente la burbuja obstructiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Treinta segundos después de iniciar la insuflación rápida con CO2 a través de una aguja de Veress, el anestesiólogo anuncia una caída abrupta del EtCO2 de 35 a 9 mmHg, desaturación a 78 % e hipotensión súbita de 62/35 mmHg. ¿Cuál es tu diagnóstico inmediato y qué tres maniobras ejecutas sin esperar confirmación?",
                            "respuesta": "Diagnóstico: embolia gaseosa venosa por CO2. Maniobras inmediatas: 1) Detener la insuflación y desinflar por completo el neumoperitoneo; 2) Colocar al paciente en posición de Durant (decúbito lateral izquierdo y Trendelenburg); 3) Administrar oxígeno al 100 %, soporte hemodinámico con líquidos/vasopresores y aspiración por catéter venoso central si está disponible.",
                        },
                    },
                    {
                        "titulo": "Hipercapnia, enfisema subcutáneo, vasos epigástricos y hernia de sitio de puerto",
                        "rotulos": [
                            "Hipercapnia y acidosis",
                            "Enfisema y neumotórax",
                            "Vasos epigástricos",
                            "Hernia de puerto",
                        ],
                        "puntos": [
                            "La absorción peritoneal continua de CO2 y la limitación mecánica del diafragma por el neumoperitoneo producen hipercapnia y acidosis respiratoria, acentuadas en pacientes con enfermedad pulmonar obstructiva crónica, procedimientos largos o presiones de insuflación elevadas (>15 mmHg). El manejo incluye aumentar la ventilación minuto, disminuir la presión de trabajo a 10–12 mmHg y realizar pausas de desinsuflación si la PaCO2 y el pH se descompensan pese al ajuste ventilatorio.",
                            "El enfisema subcutáneo resulta de la migración de gas hacia el plano preperitoneal o subcutáneo por un trocar desplazado, múltiples intentos de punción o cirugías prolongadas en hiato esofágico y espacio extraperitoneal; se identifica por crepitación en abdomen, tórax o cuello acompañada de elevación rápida de la PaCO2. Suele ser autolimitado y se reabsorbe en 24 horas tras reducir la presión del neumoperitoneo, pero obliga siempre a descartar neumomediastino o neumotórax (capnotórax) con compromiso ventilatorio.",
                            "La lesión de los vasos epigástricos inferiores —que discurren en la cara posterior del músculo recto abdominal a unos 4 a 8 centímetros de la línea media— es la causa más común de hemorragia parietal en laparoscopía. Se previene transiluminando los vasos superficiales e insertando todos los puertos accesorios bajo visión laparoscópica directa perpendicularmente; si sangra un puerto, se controla comprimiendo temporalmente con balón de sonda de Foley inflado dentro del orificio, cauterización bipolar o ligadura transfascial con aguja de Carter-Thomason.",
                            "La hernia de sitio de puerto (incidencia 0.5 a 3 por ciento) conlleva un riesgo elevado de encarcelación tipo Richter con estrangulación parcial de la pared intestinal sin obstrucción completa inicial. Para prevenirla, es obligatorio cerrar sistemáticamente el plano aponeurótico de todo puerto de 10 milímetros o mayor en adultos (y de 5 mm en niños o tras dilatación extensa del orificio), preferiblemente bajo visión directa con aguja pasahilos, y retirar los puertos vigilando que no se arrastre epiplón ni asa intestinal hacia el trayecto.",
                        ],
                    },
                    {
                        "titulo": "Criterios de conversión temprana y segura a cirugía abierta",
                        "rotulos": [
                            "Juicio, no fracaso",
                            "Indicadores tempranos",
                            "Seguridad fisiológica",
                            "Cultura de aprendizaje",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación amplia del campo abdominal desde el inicio para permitir una conversión ordenada y cierre seguro en todo procedimiento laparoscópico.",
                        ),
                        "puntos": [
                            "Convertir a cirugía abierta no es un fracaso técnico, sino un acto de juicio clínico maduro que protege la vida del paciente; persistir con visión de túnel en un campo hostil genera lesiones biliares, vasculares o intestinales irreversibles.",
                            "Son criterios objetivos de conversión temprana: incapacidad de identificar anatomía segura o avanzar tras 20 a 30 minutos, hemorragia que oscurece la cámara sin control rápido, lesión visceral o vascular compleja que supera la capacidad intracorpórea, adherencias congeladas o tumor localmente avanzado que requiere resección R0.",
                            "Los criterios fisiológicos anestésicos incluyen inestabilidad hemodinámica refractaria, acidosis hipercápnica grave (pH <7.20), hipoxemia persistente y sospecha de embolia gaseosa o lesión retroperitoneal; preparar un campo amplio con caja abierta disponible ahorra segundos vitales.",
                            "Anunciar la conversión con serenidad al equipo, controlar temporalmente cualquier sangrado antes de retirar la óptica, elegir la incisión más directa y documentar claramente los hallazgos consolida una cultura quirúrgica segura.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de emergencias laparoscópicas críticas y respuesta inmediata",
                    "columnas": ["Complicación", "Señal de alarma principal", "Acción en los primeros 60 s", "Prevención clave"],
                    "filas": [
                        ["Lesión vascular mayor", "Sangre pulsátil por trocar, hematoma retroperitoneal, choque", "Dejar trocar in situ, compresión, laparotomía media, PTM 1:1:1", "Técnica abierta de Hasson o punto de Palmer; no empujar a ciegas"],
                        ["Lesión intestinal térmica", "Dolor creciente, taquicardia, peritonitis a las 24–72 h", "TC contrastada y reexploración quirúrgica temprana", "FUSE: revisar aislamientos, evitar monopolar ciego cerca de asas"],
                        ["Embolia gaseosa CO2", "Caída súbita de EtCO2, hipoxemia, soplo en rueda de molino", "Parar insuflación, desinflar, posición de Durant, O2 100 %", "Confirmar presión inicial <8–10 mmHg antes de flujo alto"],
                        ["Lesión vasos epigástricos", "Goteo pulsátil por puerto lateral o hematoma parietal", "Compresión con balón de Foley o sutura transfascial directa", "Colocar puertos accesorios bajo visión directa evitando rectos"],
                    ],
                },
                "banderas_rojas": [
                    "Retirar inmediatamente la aguja de Veress o el primer trocar tras detectar sangre roja pulsátil y choque, perdiendo el efecto de taponamiento y la guía anatómica.",
                    "Iniciar insuflación a alto flujo con una presión inicial mayor de 10 mmHg sin confirmar ubicación intraperitoneal, disparando riesgo de embolia gaseosa o enfisema masivo.",
                    "Dar de alta o minimizar el dolor abdominal progresivo y la taquicardia a las 24–72 h tras laparoscopía sin descartar lesión térmica intestinal inadvertida.",
                    "Omitir el cierre fascial en puertos de 10 mm o mayores predisponiendo a hernia de sitio de puerto con estrangulación de Richter.",
                    "Retrasar la conversión a cirugía abierta ante anatomía irreconocible, hemorragia no controlada o inestabilidad fisiológica por orgullo técnico.",
                ],
                "perlas": [
                    "La presión de insuflación inicial baja (<8–10 mmHg) a flujo lento es la prueba de seguridad más fiable de ubicación intraperitoneal correcta con aguja de Veress.",
                    "Ante cicatrices en línea media, el punto de Palmer (3 cm bajo el reborde costal izquierdo en línea medioclavicular, previa sonda gástrica) es el acceso alternativo más seguro.",
                    "Si sospechas lesión de aorta, cava o vasos ilíacos durante el acceso, deja el trocar in situ y realiza laparotomía media inmediata.",
                    "Una lesión intestinal térmica puede parecer normal en quirófano y perforarse 24 a 72 horas después: el paciente laparoscópico debe mejorar cada día, nunca empeorar.",
                    "En embolia gaseosa por CO2, la caída súbita del EtCO2 precede al paro; detén la insuflación, desinfla el abdomen y coloca al paciente en posición de Durant con O2 al 100 %.",
                    "Convertir temprano a cirugía abierta ante anatomía oscura o hemorragia no controlada demuestra criterio quirúrgico maduro y salva vidas.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque cuatro de Cirugía General R2 con un tema decisivo para toda tu carrera quirúrgica: cómo prevenir, reconocer en segundos y rescatar las complicaciones mayores de la cirugía laparoscópica desde el primer acceso hasta la conversión segura.",
                "puentes": [
                    "Empecemos dominando las cuatro técnicas de acceso seguro: aguja de Veress, técnica abierta de Hasson, trocar óptico y punto de Palmer.",
                    "Ahora repasaremos el protocolo exacto de rescate en sesenta segundos ante una lesión vascular mayor retroperitoneal.",
                    "Analicemos los mecanismos de lesión intestinal mecánica y térmica del programa FUSE y por qué su perforación debuta entre veinticuatro y setenta y dos horas después.",
                    "Revisemos la fisiopatología y el rescate inmediato de la embolia gaseosa por dióxido de carbono con la posición de Durant.",
                    "Abordemos el manejo práctico de la hipercapnia, el enfisema subcutáneo, las lesiones de vasos epigástricos y la prevención de hernias de puerto.",
                    "Finalizaremos definiendo los criterios objetivos que convierten la transición temprana a cirugía abierta en un acto de excelencia clínica.",
                ],
                "cierre": "La seguridad en laparoscopía se construye con un acceso metódico, respeto absoluto a la energía electroquirúrgica, vigilancia activa de cada cambio hemodinámico y la sabiduría para convertir a tiempo.",
            },
            "tarjetas": [
                card("¿Cuál es la prueba de seguridad más confiable de que la aguja de Veress se encuentra correctamente en la cavidad peritoneal antes de aumentar el flujo?", "Una presión inicial de insuflación baja menor de 8 a 10 mmHg durante la insuflación a flujo lento, acompañada de aspiración negativa y descenso libre en la prueba de la gota."),
                card("¿Dónde se localiza exactamente el punto de Palmer y qué precauciones exige antes de puncionar?", "En el hipocondrio izquierdo, 3 cm por debajo del reborde costal en la línea medioclavicular; exige descomprimir el estómago con sonda y descartar esplenomegalia o cirugías previas locales."),
                card("¿Cuál es el gran vaso retroperitoneal más frecuentemente lesionado durante la inserción ciega de la aguja de Veress o el primer trocar umbilical?", "La arteria ilíaca común derecha, que junto con la bifurcación aórtica se sitúa a solo 2 a 4 cm por detrás del ombligo en pacientes delgados."),
                card("¿Qué regla de oro debes aplicar inmediatamente con el trocar si aparece sangre pulsátil y colapso hemodinámico durante el acceso laparoscópico?", "Dejar el trocar in situ como tapón hemostático y guía anatómica, suspender insuflación, activar transfusión masiva y ejecutar laparotomía media inmediata con compresión vascular."),
                card("¿En qué ventana temporal suele debutar clínicamente una perforación intestinal por lesión térmica electroquirúrgica inadvertida?", "Característicamente de forma tardía entre las 24 y 72 horas posoperatorias (e incluso hasta el día 5–7), cuando la zona quemada evoluciona a necrosis transmural."),
                card("¿Qué es el acoplamiento capacitivo en electrocirugía laparoscópica y qué dispositivo lo precipita?", "La transferencia de corriente eléctrica desde un instrumento monopolar activo hacia una cánula metálica aislada de la pared abdominal por un collar plástico (trocar híbrido), quemando asas fuera de cámara."),
                card("¿Cuál es el signo monitorizado más precoz en quirófano de una embolia gaseosa venosa clínicamente significativa por CO2?", "Un descenso súbito y profundo del dióxido de carbono al final de la espiración (EtCO2) en la capnografía, seguido de hipoxemia, hipotensión y soplo en rueda de molino."),
                card("¿En qué consiste la posición de Durant y cuál es su objetivo fisiológico en la embolia gaseosa por CO2?", "Decúbito lateral izquierdo estricto combinado con Trendelenburg pronunciado, para atrapar la burbuja de gas en el ápex del ventrículo derecho y destapar el tracto de salida pulmonar."),
                card("¿Cuáles son los cuatro pasos inmediatos ante sospecha de embolia gaseosa por CO2 en laparoscopía?", "Detener insuflación y desinflar el neumoperitoneo, colocar en posición de Durant, ventilar con oxígeno al 100 % y sostener hemodinámica (aspirando por catéter central si está disponible)."),
                card("¿Cómo se previene y controla el sangrado por lesión de los vasos epigástricos inferiores al colocar un trocar lateral?", "Se previene insertando puertos accesorios bajo visión laparoscópica directa; si sangra, se controla mediante taponamiento con balón de sonda de Foley, electrocoagulación bipolar o sutura transfascial con aguja pasahilos."),
                card("¿A partir de qué diámetro de puerto laparoscópico es obligatorio cerrar la fascia en adultos y qué tipo de hernia grave previene?", "En todo puerto de 10 mm o mayor (y en puertos de 5 mm si se dilataron o en pediatría), para prevenir la hernia de sitio de puerto con estrangulación parcial tipo Richter."),
                card("¿Qué tres criterios clínicos obligan a una conversión temprana y segura de laparoscopía a cirugía abierta?", "Imposibilidad de identificar anatomía segura o de progresar tras 20–30 minutos, hemorragia o lesión visceral/vascular no controlable por vía laparoscópica e inestabilidad hemodinámica o acidosis hipercápnica refractaria."),
            ],
            "preguntas": [
                preg(
                    "Al introducir la aguja de Veress por el ombligo y conectar el insuflador a flujo lento de 1 L/min, la presión inicial marca inmediatamente 18 mmHg pese a que la prueba de la gota pareció dudosa. ¿Cuál es la conducta correcta?",
                    [
                        "Detener la insuflación, retirar y reposicionar la aguja o cambiar a técnica abierta de Hasson por ubicación probablemente extraperitoneal",
                        "Subir el flujo a 20 L/min para vencer la resistencia tisular",
                        "Avanzar 4 centímetros adicionales la aguja sin aspirar",
                        "Colocar el primer trocar de 12 mm de inmediato sobre la misma trayectoria",
                    ],
                    0,
                    "Una presión inicial mayor de 10 mmHg indica ubicación incorrecta (preperitoneal, omental o visceral); continuar insuflando a alto flujo genera enfisema severo o embolia gaseosa.",
                ),
                preg(
                    "Una paciente con antecedente de dos laparotomías medias previas por peritonitis requiere laparoscopía diagnóstica. ¿Qué punto anatómico alternativo ofrece el acceso cerrado u óptico más seguro tras colocar sonda orogástrica?",
                    [
                        "Punto de McBurney en fosa ilíaca derecha",
                        "Punto de Palmer (3 cm debajo del reborde costal izquierdo en línea medioclavicular)",
                        "Línea media suprapúbica directamente sobre la cicatriz antigua",
                        "Cuarto espacio intercostal derecho en línea axilar anterior",
                    ],
                    1,
                    "El punto de Palmer es el sitio menos propenso a adherencias tras cirugías medias, siempre verificando estómago descomprimido y ausencia de esplenomegalia.",
                ),
                preg(
                    "Durante la inserción del primer trocar umbilical se evidencia sangre arterial abundante saliendo por el puerto con caída súbita de la presión arterial a 60/35 mmHg. ¿Cuál es la acción inmediata más importante?",
                    [
                        "Retirar rápidamente el trocar, cerrar la piel y solicitar una tomografía computarizada",
                        "Aumentar la presión del neumoperitoneo a 25 mmHg para taponar el vaso",
                        "Dejar el trocar in situ, suspender insuflación, activar transfusión masiva y realizar laparotomía media inmediata con compresión vascular",
                        "Introducir tres puertos adicionales para suturar la aorta por laparoscopía",
                    ],
                    2,
                    "Dejar el trocar in situ provee taponamiento temporal y localización exacta del vaso durante la laparotomía de rescate, evitando exanguinación fulminante.",
                ),
                preg(
                    "Un paciente sometido a colecistectomía laparoscópica difícil con uso extenso de gancho monopolar egresa a las 24 horas, pero reingresa a las 52 horas con dolor abdominal difuso creciente, fiebre de 38.4 °C, FC 122 lpm y leucocitosis de 17,500/µL. ¿Cuál es la complicación prioritaria a descartar?",
                    [
                        "Enfisema subcutáneo benigno autolimitado",
                        "Embolia gaseosa tardía por absorción de CO2",
                        "Seroma superficial sin repercusión sistémica",
                        "Perforación intestinal tardía por lesión térmica inadvertida",
                    ],
                    3,
                    "Las lesiones térmicas del intestino delgado o colon debutan clásicamente entre las 24 y 72 horas con deterioro progresivo y peritonitis; exigen imagen urgente y reexploración temprana.",
                ),
                preg(
                    "En quirófano, al iniciar la insuflación de CO2 ocurre una caída súbita del EtCO2 de 37 a 10 mmHg acompañada de desaturación, colapso hemodinámico y soplo cardiaco en rueda de molino. Además de detener y evacuar el neumoperitoneo y dar O2 al 100 %, ¿en qué posición debes colocar al paciente?",
                    [
                        "Posición de Durant: decúbito lateral izquierdo y Trendelenburg",
                        "Posición de Fowler sentado a 60 grados",
                        "Decúbito lateral derecho con anti-Trendelenburg",
                        "Decúbito prono con extensión lumbar",
                    ],
                    0,
                    "La posición de Durant (decúbito lateral izquierdo y Trendelenburg) desplaza la burbuja hacia el ápex del ventrículo derecho y libera el tracto de salida hacia la arteria pulmonar.",
                ),
                preg(
                    "Al retirar un trocar lateral de 5 mm en el cuadrante inferior derecho durante una apendicectomía laparoscópica, observas por cámara un chorro pulsátil activo que cae desde el trayecto de la pared abdominal. ¿Qué estructura sangra y cómo lo resuelves en quirófano?",
                    [
                        "Arteria mesentérica superior; requiere laparotomía inmediata",
                        "Vasos epigástricos inferiores; controlar mediante compresión con balón de sonda de Foley, cauterización bipolar o ligadura transfascial con aguja pasahilos",
                        "Arteria ilíaca externa; dejar un drenaje cerrado y cerrar piel",
                        "Vena porta hepática; administrar vitamina K intravenosa",
                    ],
                    1,
                    "Los vasos epigástricos inferiores corren por la cara posterior del recto y su hemorragia parietal se resuelve eficazmente bajo visión directa con taponamiento por sonda de Foley o ligadura transfascial.",
                ),
                preg(
                    "Diez días después de una cirugía laparoscópica en la que no se cerró la fascia de un puerto umbilical de 12 mm, una paciente consulta por dolor localizado en el ombligo, náuseas leves pero aún canaliza gases, y en la TC se observa pellizcamiento del borde antimesentérico de un asa de íleon en el defecto fascial. ¿Qué entidad presenta y cómo se previene?",
                    [
                        "Absceso superficial benigno; se previene con antibióticos por 7 días",
                        "Hematoma de la vaina de los rectos; se previene evitando anticoagulantes",
                        "Hernia de sitio de puerto con encarcelación tipo Richter; se previene cerrando sistemáticamente la fascia en todo puerto >=10 mm",
                        "Íleo paralítico fisiológico; se previene manteniendo sonda nasogástrica",
                    ],
                    2,
                    "Las hernias de puerto suelen producir atrapamiento parcial de la pared intestinal (hernia de Richter) con estrangulación rápida pese a tránsito parcial conservado; cerrar la fascia >=10 mm las previene.",
                ),
                preg(
                    "Durante una cirugía laparoscópica abdominal prolongada por adherencias densas, la PaCO2 asciende a 64 mmHg con pH de 7.18 pese a hiperventilación máxima, aparece crepitación subcutánea cervical y la disección no ha avanzado en 35 minutos. ¿Cuál es la decisión quirúrgica apropiada?",
                    [
                        "Aumentar la presión del neumoperitoneo a 20 mmHg para mejorar la exposición",
                        "Mantener la laparoscopía dos horas más ignorando la gasometría",
                        "Administrar bicarbonato oral por sonda nasogástrica y continuar",
                        "Desinflar el neumoperitoneo y realizar una conversión temprana y ordenada a cirugía abierta",
                    ],
                    3,
                    "La acidosis hipercápnica refractaria junto con enfisema progresivo y falta de avance anatómico constituyen indicaciones claras de desinsuflación y conversión segura a cirugía abierta.",
                ),
            ],
            "caso": {
                "titulo": "Crisis en quirófano laparoscópico: acceso seguro y respuesta en 60 segundos",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Vas a realizar una colecistectomía laparoscópica en una paciente de 53 años con antecedente de laparotomía media supra e infraumbilical por trauma hace 8 años. ¿Qué estrategia de acceso inicial eliges para minimizar lesiones viscerales y vasculares?",
                        "opciones": [
                            {"t": "Punción ciega con aguja de Veress directamente sobre la cicatriz umbilical media", "ok": False, "ir": "n1", "fb": "Alto riesgo: la cicatriz media previa suele tener asas intestinales adheridas directamente debajo del peritoneo."},
                            {"t": "Colocar sonda orogástrica y establecer acceso en el punto de Palmer (hipocondrio izquierdo) o acceso abierto de Hasson lejos de la cicatriz, verificando presión inicial <8–10 mmHg", "ok": True, "ir": "n2", "fb": "Acceso seguro basado en evidencia: evitas la zona de adherencias probables y confirmas ingreso intraperitoneal controlado."},
                            {"t": "Introducir un trocar metálico cortante de 12 mm sin neumoperitoneo previo en el ombligo", "ok": False, "ir": "n1", "fb": "Técnica insegura con riesgo elevado de perforación intestinal o vascular mayor."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante otra cirugía en el mismo turno, al introducir el primer puerto umbilical en un paciente delgado, el anestesiólogo avisa caída repentina de EtCO2 de 36 a 11 mmHg, desaturación de 99 a 80 %, hipotensión de 68/38 mmHg y ausculta un soplo áspero en rueda de molino. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {"t": "Subir el flujo de CO2 a 15 L/min y colocar al paciente en anti-Trendelenburg", "ok": False, "ir": "n2", "fb": "Letal: inyecta más gas en el sistema venoso y atrapa el émbolo en el tracto de salida ventricular."},
                            {"t": "Reconocer embolia gaseosa por CO2: detener insuflación y desinflar abdomen, colocar en posición de Durant (decúbito lateral izquierdo y Trendelenburg), O2 al 100 % y reanimar", "ok": True, "ir": "n3", "fb": "Respuesta salvadora exacta en los primeros 60 segundos ante embolia gaseosa venosa."},
                            {"t": "Esperar 5 minutos a que se reabsorba el gas sin modificar la posición ni el neumoperitoneo", "ok": False, "ir": "n2", "fb": "Retrasar la desinsuflación y la posición de Durant conduce rápidamente a paro cardiaco."},
                        ],
                    },
                    "n3": {
                        "texto": "Ya estabilizado el caso inicial, concluyes la cirugía con un puerto de 12 mm y tres puertos de 5 mm, observando al retirar el puerto lateral de 5 mm un sangrado arterial pulsátil del trayecto parietal. ¿Cómo resuelves el sangrado y cómo cierras los puertos?",
                        "opciones": [
                            {"t": "Cerrar solo la piel con grapas sobre el sangrado y dejar abierta la fascia del puerto de 12 mm", "ok": False, "ir": "n3", "fb": "Doble error: provocará un hematoma parietal mayor o hemoperitoneo y una hernia de puerto de Richter."},
                            {"t": "Controlar los vasos epigástricos bajo visión directa con sutura transfascial o balón de Foley y cerrar obligatoriamente la fascia del puerto de 12 mm antes de retirar la óptica bajo control", "ok": True, "ir": "fin", "fb": "Cierre ejemplar: aseguras hemostasia definitiva del vaso epigástrico y previenes hernias de sitio de puerto."},
                            {"t": "Realizar laparotomía media completa sin intentar control transfascial bajo visión laparoscópica", "ok": False, "ir": "n3", "fb": "Desproporcionado cuando el sangrado de vasos epigástricos puede controlarse en segundos bajo visión directa con aguja pasahilos o Foley."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 4 completado con excelencia. Dominaste acceso seguro, rescate de embolia gaseosa y lesión vascular, prevención de hernias de puerto y conversión oportuna.",
                    },
                },
            },
            "guias": [
                {"nombre": "Cochrane Review — Laparoscopic Entry Techniques (Ahmad G et al., Cochrane Database Syst Rev)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30657163/"},
                {"nombre": "EAES — Clinical Practice Guidelines on the Pneumoperitoneum for Laparoscopic Surgery (Neudecker J et al., Surg Endosc)", "anio": 2002, "url": "https://pubmed.ncbi.nlm.nih.gov/12015619/"},
                {"nombre": "SAGES — Fundamental Use of Surgical Energy Program (FUSE): History, Development, and Purpose (Surg Endosc)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29858606/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(4, build_lessons(), anio="R2")
