"""Genera el Bloque 5 completo de TyO R1 (Trauma Básico de Extremidad Superior):
5 temas amplios (~2,000 palabras c/u), 12 tarjetas, 8 preguntas, casos clínicos,
láminas Nano Banana 3 (PNG), pósteres SVG y guiones didácticos v4.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
GALERIA = ROOT / "apps" / "study" / "galeria"
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from poster_svg import write_poster


def fig(archivo: str, descripcion: str) -> dict:
    return {"archivo": archivo, "formato": "png", "descripcion": descripcion}


def card(i: int, f: str, r: str) -> dict:
    return {"id": f"t{i}", "f": f, "r": r}


def preg(i: int, pregunta: str, opciones: list[tuple[str, bool, str]]) -> dict:
    return {
        "id": f"p{i}",
        "pregunta": pregunta,
        "opciones": [{"t": t, "ok": ok, "e": e} for t, ok, e in opciones],
    }


def build_b5() -> list[dict]:
    # =========================================================================
    # TEMA 5.1: Clavícula y luxaciones AC / EC
    # =========================================================================
    t1 = {
        "esquema": 1,
        "slug": "superior-clavicula-ac",
        "titulo": "Fracturas de clavícula y luxación acromioclavicular/esternoclavicular",
        "anio": "R1",
        "bloque": 5,
        "numero": 1,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "AAOS Clinical Practice Guideline: Treatment of Clavicle Fractures", "anio": 2022, "url": "https://www.aaos.org/quality/quality-programs/upper-extremity-programs/clavicle-fractures/"},
            {"nombre": "Rockwood and Green's Fractures in Adults — Clavicle and AC/SC Joints", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7156436/"},
        ],
        "ilustracion": "La clavícula conecta el esqueleto axial con la cintura escapular y protege el paquete subclavio. Su manejo depende de acortamiento, desplazamiento, integridad cutánea y estabilidad ligamentaria.",
        "preguntaInicial": "¿Por qué una fractura de clavícula con piel tensa o una luxación esternoclavicular posterior exigen acción urgente aunque el paciente llegue caminando?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "La clavícula es el único puntal óseo entre el tronco y la extremidad superior. La mayoría de las fracturas del tercio medio consolidan con cabestrillo, pero tres errores clásicos de guardia cuestan caro: omitir piel en riesgo de perforación, no buscar lesiones neurovasculares o pulmonares y pasar por alto una luxación esternoclavicular posterior que comprime mediastino.",
            "secciones": [
                {
                    "titulo": "Anatomía deformante y relaciones vitales de la clavícula",
                    "rotulos": ["Doble curvatura y punto más débil", "Fuerzas musculares opuestas", "Paquete subclavio y cúpula pleural"],
                    "puntos": [
                        "La clavícula tiene forma de S itálica: convexa hacia adelante en sus dos tercios mediales para alojar el paquete subclavio y cóncava hacia adelante en el tercio lateral. La transición del tercio medio es la zona más estrecha, carece de inserciones musculares protectoras y concentra cerca del ochenta por ciento de todas las fracturas.",
                        "Cuando el tercio medio se fractura, el fragmento medial se eleva por tracción del esternocleidomastoideo, mientras el fragmento lateral cae hacia abajo y adelante por el peso del brazo y la tracción del pectoral mayor y el dorsal ancho. Esta deformidad explica por qué los vendajes en ocho rara vez logran una reducción anatómica sostenida.",
                        "Inmediatamente por debajo de la clavícula discurren la vena subclavia, la arteria subclavia, los troncos del plexo braquial y, en profundidad, la cúpula pleural. En traumatismos de alta energía debes auscultar ambos campos pulmonares, palpar pulsos distales y documentar sensibilidad y fuerza distal antes de indicar cualquier inmovilización.",
                    ],
                    "figura": fig("sup-nb3-clavicula", "Fractura del tercio medio de clavícula con fuerzas deformantes opuestas (esternocleidomastoideo hacia superior y peso del brazo hacia inferior) en íntima relación con la arteria subclavia, la vena subclavia y el plexo braquial."),
                    "ejercicio": {
                        "pregunta": "¿Qué músculo jala hacia superior y posterior el fragmento proximal en una fractura diafisaria de clavícula?",
                        "respuesta": "El músculo esternocleidomastoideo eleva el fragmento medial, mientras el peso del miembro superior y el pectoral mayor desplazan el fragmento distal hacia inferior y medial.",
                    },
                },
                {
                    "titulo": "Clasificación de Allman y patrón del tercio distal (Neer)",
                    "rotulos": ["Allman grupo uno: tercio medio", "Allman grupo dos: tercio distal y ligamentos coracoclaviculares", "Allman grupo tres: tercio medial"],
                    "puntos": [
                        "La clasificación de Allman divide las fracturas de clavícula por localización anatómica. El grupo uno corresponde al tercio medio, representa aproximadamente ochenta por ciento de los casos y suele producirse por caída directa sobre la cara lateral del hombro más que sobre la mano extendida.",
                        "El grupo dos abarca el tercio distal, cerca de quince por ciento del total, y se subclasifica con Neer según la integridad de los ligamentos coracoclaviculares conoide y trapezoide. En el tipo dos de Neer el trazo queda medial o entre los ligamentos rotos, el fragmento proximal asciende sin control y la tasa de seudoartrosis sin cirugía supera veinticinco a treinta por ciento.",
                        "El grupo tres afecta el tercio medial, menos de cinco por ciento de los casos, y casi siempre implica trauma torácico de alta energía. Su evaluación en urgencias exige buscar lesión mediastínica, neumotórax o fracturas costales asociadas, y suele requerir tomografía para caracterizar el desplazamiento posterior.",
                    ],
                    "figura": fig("sup-nb3-clavicula", "Localización anatómica del tercio medio y su proximidad al paquete vasculonervioso subclavio, clave para interpretar la clasificación de Allman y las lesiones asociadas."),
                },
                {
                    "titulo": "Evaluación radiográfica y signos de alarma en urgencias",
                    "rotulos": ["Dos proyecciones obligatorias", "Signo de tienda de campaña cutánea", "Hombro flotante y lesiones asociadas"],
                    "puntos": [
                        "Una sola radiografía anteroposterior subestima el desplazamiento vertical y el acortamiento. Solicita siempre una proyección anteroposterior estándar y una proyección con inclinación cefálica de veinte a treinta grados para despejar la clavícula de la parrilla costal y medir con precisión el acortamiento real.",
                        "Explora la piel sobre el pico óseo sin ropa ni vendajes. Si un fragmento afilado blanquea, abomba o tensa la dermis —el llamado signo de tienda de campaña o skin tenting—, existe peligro inminente de necrosis cutánea y conversión a fractura expuesta, lo cual constituye una indicación quirúrgica urgente.",
                        "La combinación de fractura desplazada de clavícula con fractura del cuello de la escápula configura el hombro flotante, una interrupción doble del complejo suspensorio superior del hombro que suele requerir fijación quirúrgica para evitar consolidación viciosa y debilidad crónica.",
                    ],
                },
                {
                    "titulo": "Manejo conservador frente a quirúrgico en clavícula",
                    "rotulos": ["Indicaciones absolutas de cirugía", "Indicaciones relativas según evidencia AAOS", "Cabestrillo simple frente a vendaje en ocho", "Riesgos de la osteosíntesis con placa"],
                    "puntos": [
                        "Las indicaciones absolutas de fijación quirúrgica son fractura expuesta, piel en riesgo inminente de perforación, lesión neurovascular asociada, hombro flotante con desplazamiento significativo y politraumatismo que necesita carga temprana con extremidades superiores.",
                        "Las indicaciones relativas en adultos activos incluyen acortamiento mayor de quince a veinte milímetros, desplazamiento completo sin contacto cortical mayor de cien por ciento y conminución con tercer fragmento verticalizado. La cirugía reduce la tasa de seudoartrosis y acelera el retorno funcional, aunque a largo plazo las escalas funcionales entre grupos que consolidan son similares.",
                        "Cuando el manejo es conservador, la evidencia actual favorece un cabestrillo simple sobre el vendaje en ocho: logra la misma tasa de consolidación con menos dolor, menos parestesias del plexo braquial y menor irritación cutánea axilar. Se inicia movilización pendular a las dos semanas según dolor.",
                        "Antes de operar, informa claramente al paciente los riesgos propios de la placa superior o anteroinferior: irritación del material bajo la piel delgada que motiva retiro en quince a veinte por ciento de los casos, hipoestesia infraclavicular por ramas del nervio supraclavicular y lesión subclavia si la broca atraviesa en exceso la cortical inferior.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un adulto joven sano sufre fractura cerrada del tercio medio de clavícula con diez milímetros de acortamiento, contacto cortical conservado y piel completamente sana. ¿Qué tratamiento inicial tiene mayor respaldo?",
                        "respuesta": "Manejo conservador con cabestrillo simple, analgesia y movilización precoz progresiva: el contacto cortical conservado y un acortamiento menor de quince a veinte milímetros predicen alta tasa de unión sin los riesgos quirúrgicos.",
                    },
                },
                {
                    "titulo": "Luxación acromioclavicular: biomecánica y clasificación de Rockwood",
                    "rotulos": ["Estabilizadores horizontales y verticales", "Rockwood tipos uno, dos y tres", "Rockwood tipos cuatro, cinco y seis", "Proyección de Zanca y axilar"],
                    "puntos": [
                        "La articulación acromioclavicular está estabilizada en el plano anteroposterior por la cápsula y los ligamentos acromioclaviculares, y en el plano vertical por los ligamentos coracoclaviculares: el conoide (medial) y el trapezoide (lateral). Comprender qué ligamento se rompió predice el grado de deformidad.",
                        "En Rockwood tipo uno hay esguince acromioclavicular con radiografías normales; en tipo dos se rompen los ligamentos acromioclaviculares con coracoclaviculares íntegros y ligera subluxación; en tipo tres se rompen ambos complejos con aumento del espacio coracoclavicular entre veinticinco y cien por ciento y signo de la tecla palpable.",
                        "Los tipos cuatro, cinco y seis son lesiones de alta energía: en el tipo cuatro la clavícula distal se desplaza hacia posterior perforando el trapecio; en el tipo cinco hay desinserción de la fascia deltotrapezoidea con elevación extrema mayor de cien a trescientos por ciento; y en el tipo seis la clavícula queda atrapada en posición inferior subcoracoidea o subacromial.",
                        "La proyección de Zanca, con rayo inclinado diez a quince grados hacia cefálico y mitad de penetración estándar, permite comparar ambos espacios coracoclaviculares en una sola placa. Añade siempre una proyección axilar para no pasar por alto un desplazamiento posterior tipo cuatro.",
                    ],
                    "figura": fig("sup-nb3-acromioclavicular", "Luxación acromioclavicular completa con ruptura de la cápsula acromioclavicular y de los ligamentos coracoclaviculares conoide y trapezoide, provocando ascenso de la clavícula lateral respecto al acromion y la coracoides."),
                },
                {
                    "titulo": "Decisión terapéutica en luxación acromioclavicular",
                    "rotulos": ["Tipos uno y dos: siempre conservadores", "El debate actual en el tipo tres", "Tipos cuatro, cinco y seis: manejo quirúrgico"],
                    "puntos": [
                        "Los tipos uno y dos de Rockwood se tratan de forma conservadora con cabestrillo corto por una a dos semanas para confort, hielo, analgesia y rehabilitación temprana enfocada en el control escapular. El retorno deportivo suele ocurrir entre dos y seis semanas.",
                        "En el tipo tres la mayoría de los pacientes recuperan excelente fuerza y movilidad sin cirugía, incluso persistiendo una prominencia estética en el hombro. Hoy se prefiere iniciar manejo conservador y reservar la reconstrucción para trabajadores manuales pesados, lanzadores de élite o pacientes con discinesia escapular sintomática tras rehabilitación.",
                        "Los tipos cuatro, cinco y seis requieren reducción y estabilización quirúrgica debido a la pérdida completa de la suspensión escapular, el dolor persistente y la interposición muscular del trapecio o compromiso subcoracoideo. Se reconstruyen los ligamentos coracoclaviculares y la fascia deltotrapezoidea.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un paciente cae sobre el hombro y presenta prominencia en la articulación acromioclavicular; en la proyección axilar el extremo distal de la clavícula está desplazado posteriormente dentro del músculo trapecio. ¿Qué tipo de Rockwood es y cuál es su manejo?",
                        "respuesta": "Es un Rockwood tipo cuatro. A diferencia del tipo tres, el desplazamiento posterior fijo dentro del trapecio constituye una indicación quirúrgica de reducción y estabilización.",
                    },
                },
                {
                    "titulo": "Luxación esternoclavicular anterior frente a posterior",
                    "rotulos": ["Mecanismo de palanca en accidentes de alta energía", "Por qué la posterior es una emergencia vital", "Tomografía con contraste y equipo preparado"],
                    "puntos": [
                        "La articulación esternoclavicular es la menos congruente del cuerpo y depende de sus ligamentos capsulares y costoclaviculares. Las luxaciones anteriores son nueve veces más frecuentes y se palpan como un bulto firme sobre el manubrio; rara vez comprometen estructuras profundas y casi siempre se manejan de manera conservadora porque tienden a reluxarse tras reducción cerrada.",
                        "La luxación esternoclavicular posterior es una verdadera urgencia potencialmente letal. El extremo medial de la clavícula desplazado detrás del manubrio puede comprimir o lacerar los vasos braquiocefálicos, la vena cava superior, la tráquea o el esófago, produciendo disnea, disfagia, disfonía, congestión venosa cervical o pulso radial disminuido.",
                        "La radiografía estándar suele ser confusa por superposición mediastínica, incluso con proyección de serendipia. Ante sospecha clínica solicita tomografía de tórax con contraste intravenoso y coordina la reducción cerrada bajo anestesia general en quirófano con disponibilidad inmediata de cirugía cardiotorácica o vascular.",
                    ],
                },
                {
                    "titulo": "Trampas pediátricas y errores frecuentes del R1",
                    "rotulos": ["Fisis medial de la clavícula hasta los veinticinco años", "Nunca reducir a ciegas en urgencias una EC posterior", "Seguimiento clínico del callo palpable"],
                    "puntos": [
                        "La epífisis medial de la clavícula es la última fisis del cuerpo en cerrarse, fusionándose habitualmente entre los veintidós y veinticinco años. Por ello, lo que aparenta ser una luxación esternoclavicular en un adolescente o adulto joven suele ser en realidad una lesión fisaria Salter-Harris tipo uno o dos con gran potencial de remodelación si se reduce correctamente.",
                        "Tres errores frecuentes del primer año deben evitarse sistemáticamente: intentar reducir una luxación esternoclavicular posterior en la camilla de urgencias sin anestesia ni respaldo vascular, inmovilizar clavículas no desplazadas durante seis semanas rígidas provocando rigidez de hombro, y olvidar revalorar la piel a las setenta y dos horas en fracturas con fragmentos prominentes.",
                        "Finalmente, explica siempre al paciente tratado de forma conservadora que durante la consolidación de una clavícula se palpará un bulto firme por el callo óseo, el cual se remodela parcialmente en meses sin significar mal resultado funcional.",
                    ],
                },
            ],
            "perlas": [
                "En toda fractura de clavícula revisa la piel desnuda en busca de tienda de campaña cutánea y explora pulsos, plexo braquial y tórax.",
                "El cabestrillo simple iguala los resultados del vendaje en ocho con menor morbilidad; solicita siempre AP y proyección con inclinación cefálica de veinte a treinta grados.",
                "En luxación acromioclavicular, la proyección axilar es indispensable para no confundir un Rockwood tipo cuatro quirúrgico con un tipo tres.",
                "Toda sospecha de luxación esternoclavicular posterior requiere tomografía contrastada y reducción en quirófano con respaldo vascular o torácico.",
            ],
        },
        "tarjetas": [
            card(1, "¿Qué porcentaje de fracturas de clavícula ocurre en el tercio medio (Allman I)?", "Aproximadamente 80 %, por ser la zona más estrecha y sin cobertura muscular protectora."),
            card(2, "¿Qué músculo desplaza hacia arriba el fragmento medial en una fractura diafisaria de clavícula?", "El esternocleidomastoideo; el fragmento lateral cae por el peso del brazo y el pectoral mayor."),
            card(3, "¿Qué indica el signo de tienda de campaña cutánea (skin tenting) en clavícula?", "Riesgo inminente de necrosis de piel y exposición ósea: indicación quirúrgica urgente."),
            card(4, "¿Qué define una fractura de clavícula distal Neer tipo II?", "Trazo medial o entre los ligamentos coracoclaviculares rotos con ascenso del fragmento proximal y alta tasa de seudoartrosis."),
            card(5, "¿Qué umbral de acortamiento se usa como indicación relativa de cirugía en clavícula del adulto activo?", "Acortamiento mayor de 15 a 20 mm o desplazamiento mayor de 100 % sin contacto cortical."),
            card(6, "¿Por qué el cabestrillo simple se prefiere hoy al vendaje en ocho?", "Consigue la misma consolidación con menos dolor, menos compresión axilar y mejor tolerancia."),
            card(7, "¿Qué ligamentos controlan la estabilidad vertical de la articulación acromioclavicular?", "Los ligamentos coracoclaviculares: conoide (medial) y trapezoide (lateral)."),
            card(8, "¿Qué caracteriza a la luxación acromioclavicular Rockwood tipo IV?", "Desplazamiento posterior del extremo distal de la clavícula dentro del músculo trapecio; requiere cirugía."),
            card(9, "¿Qué proyección radiográfica es esencial para evaluar el espacio coracoclavicular en luxación AC?", "La proyección de Zanca (inclinación cefálica de 10–15° con menor penetración) junto a una axilar."),
            card(10, "¿Cuál es la complicación más peligrosa de una luxación esternoclavicular posterior?", "Compresión o lesión de grandes vasos mediastínicos, tráquea o esófago."),
            card(11, "¿Cuál es el estudio de elección para confirmar una luxación esternoclavicular posterior?", "Tomografía computarizada de tórax con contraste intravenoso."),
            card(12, "¿Hasta qué edad puede ocurrir una lesión fisaria medial de clavícula que simule luxación EC?", "Hasta los 22–25 años, porque es la última fisis del esqueleto en fusionarse."),
        ],
        "preguntas": [
            preg(1, "Un ciclista de 28 años llega tras caer sobre el hombro derecho. Tiene fractura del tercio medio de clavícula con un pico óseo que blanquea y abomba intensamente la piel intacta. ¿Cuál es la conducta más apropiada?", [
                ("Programar reducción abierta y fijación interna urgente por riesgo inminente de perforación cutánea", True, "La piel blanquecina y tensa (skin tenting) amenaza con necrosarse y convertir la fractura en expuesta; es indicación quirúrgica absoluta."),
                ("Colocar vendaje en ocho apretado y citar en consulta externa en dos semanas", False, "El vendaje en ocho no garantiza reducción del pico óseo y retrasar la valoración arriesga necrosis dérmica."),
                ("Infiltrar anestésico local y manipular la clavícula en urgencias", False, "La manipulación cerrada rara vez mantiene la reducción de un fragmento afilado contra la tracción del esternocleidomastoideo."),
                ("Indicar cabestrillo simple y vigilancia domiciliaria porque la piel aún no sangra", False, "Esperar a que la piel se abra transforma una fractura cerrada en una fractura expuesta con riesgo infeccioso."),
            ]),
            preg(2, "En una fractura del tercio distal de clavícula, ¿qué hallazgo anatómico aumenta drásticamente la probabilidad de seudoartrosis si se trata de forma conservadora?", [
                ("Ruptura de los ligamentos coracoclaviculares con desplazamiento superior del fragmento medial (Neer tipo II)", True, "Al perder el anclaje coracoclavicular, las fuerzas opuestas separan el foco y elevan la seudoartrosis por encima de 25–30 %."),
                ("Trazo lateral a los ligamentos coracoclaviculares intactos (Neer tipo I)", False, "Los ligamentos íntegros estabilizan los fragmentos y la gran mayoría consolida con cabestrillo."),
                ("Trazo intraarticular sin desplazamiento (Neer tipo III)", False, "Aunque puede generar artrosis acromioclavicular tardía, rara vez evoluciona a seudoartrosis inestable."),
                ("Edad menor de 35 años sin comorbilidades", False, "La juventud favorece la biología ósea; el problema en Neer II es mecánico."),
            ]),
            preg(3, "Un paciente de 32 años sufre caída lateral jugando futbol. En la proyección de Zanca el espacio coracoclavicular está aumentado 60 % respecto al lado sano y en la proyección axilar no hay desplazamiento posterior. ¿Qué tipo de Rockwood presenta?", [
                ("Rockwood tipo III", True, "Ruptura de ligamentos acromioclaviculares y coracoclaviculares con aumento del espacio coracoclavicular entre 25 y 100 % sin desplazamiento posterior."),
                ("Rockwood tipo II", False, "En el tipo II los ligamentos coracoclaviculares permanecen íntegros y el espacio coracoclavicular es menor de 25 %."),
                ("Rockwood tipo IV", False, "El tipo IV se define por desplazamiento posterior fijo dentro del músculo trapecio."),
                ("Rockwood tipo V", False, "El tipo V muestra desinserción deltotrapezoidea con aumento del espacio coracoclavicular entre 100 y 300 %."),
            ]),
            preg(4, "Al evaluar una probable luxación acromioclavicular, ¿por qué resulta obligatoria una proyección axilar además de la proyección de Zanca?", [
                ("Para detectar desplazamiento posterior de la clavícula distal correspondiente a un Rockwood tipo IV", True, "La proyección AP o Zanca sola puede subestimar un desplazamiento posterior que cambia el manejo a quirúrgico."),
                ("Para descartar fractura del tercio medial de la clavícula", False, "El tercio medial requiere proyecciones dedicadas o tomografía, no axilar."),
                ("Para medir la densidad mineral ósea de la coracoides", False, "La radiografía simple no cuantifica densidad mineral."),
                ("Para evaluar el manguito rotador mediante radiografía simple", False, "Los tendones del manguito no se valoran directamente en radiografía simple."),
            ]),
            preg(5, "Un joven de 20 años sufre aplastamiento torácico lateral en un choque. Refiere dolor retroesternal, disfagia leve y sensación de opresión al respirar, con depresión palpable en la articulación esternoclavicular derecha. ¿Qué estudio y conducta corresponden?", [
                ("Tomografía de tórax con contraste urgente y coordinación en quirófano con respaldo vascular o torácico", True, "El cuadro sugiere luxación esternoclavicular posterior o lesión fisaria posterior con compresión mediastínica."),
                ("Reducción cerrada inmediata en la camilla de urgencias con analgesia oral", False, "Reducir a ciegas en urgencias conlleva riesgo de hemorragia catastrófica si el fragmento tampona un gran vaso."),
                ("Cabestrillo y alta con cita en traumatología en siete días", False, "El compromiso mediastínico es una urgencia potencialmente fatal."),
                ("Ultrasonido articular y vendaje en ocho", False, "El ultrasonido no evalúa adecuadamente los grandes vasos retroesternales ni reemplaza a la TC contrastada."),
            ]),
            preg(6, "Respecto al manejo conservador de una fractura diafisaria de clavícula sin criterios quirúrgicos, ¿qué afirmación coincide con la evidencia clínica actual?", [
                ("El cabestrillo simple logra la misma tasa de unión que el vendaje en ocho con mayor comodidad y menos complicaciones cutáneas o nerviosas", True, "Ensayos aleatorizados y guías AAOS respaldan el cabestrillo simple como estándar de confort."),
                ("El vendaje en ocho logra reducción anatómica permanente y evita el callo palpable", False, "El vendaje en ocho no corrige el acortamiento definitivo y aumenta dolor y parestesias."),
                ("Debe mantenerse inmovilización estricta sin mover el codo durante ocho semanas", False, "El codo y la mano deben movilizarse desde el primer día y el hombro inicia péndulos hacia la segunda semana."),
                ("La infiltración con corticoesteroide acelera la consolidación ósea", False, "Los corticoesteroides locales no aceleran la consolidación y aumentan riesgo de infección."),
            ]),
            preg(7, "¿Qué complicación sensitiva debes advertir explícitamente antes de fijar una clavícula con placa superior?", [
                ("Hipoestesia en la región anterior del tórax por lesión de ramas del nervio supraclavicular", True, "Las ramas cutáneas del nervio supraclavicular cruzan directamente sobre la clavícula y con frecuencia producen adormecimiento infraclavicular."),
                ("Parálisis del nervio radial en la mano", False, "El nervio radial se afecta con mayor frecuencia en fracturas de la diáfisis humeral."),
                ("Pérdida de la flexión del codo por lesión del nervio cubital", False, "El nervio cubital discurre medial en brazo y codo, no sobre la clavícula."),
                ("Atrofia del músculo deltoides por lesión del nervio axilar", False, "El nervio axilar rodea el cuello quirúrgico del húmero."),
            ]),
            preg(8, "¿Qué combinación de fracturas integra el concepto de hombro flotante?", [
                ("Fractura desplazada de clavícula combinada con fractura del cuello de la escápula", True, "Representa una doble disrupción del complejo suspensorio superior del hombro con inestabilidad glenoidea."),
                ("Fractura de clavícula y fractura de radio distal ipsilateral", False, "Eso constituye trauma en dos niveles pero no interrumpe doblemente el complejo suspensorio del hombro."),
                ("Luxación acromioclavicular tipo I y fractura de costilla", False, "No desestabiliza la glena."),
                ("Fractura de troquíter y fractura de olécranon", False, "No compromete el anillo suspensorio clavicular-escapular."),
            ]),
        ],
        "caso": {
            "titulo": "Dolor sobre la clavícula tras accidente en moto",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Recibes a un motociclista de 26 años con deformidad evidente en la clavícula derecha. Antes de pedir radiografías, notas un pico óseo blanqueando la piel suprayacente. ¿Cuál es tu prioridad inmediata?",
                    "opciones": [
                        {"t": "Explorar estado neurovascular y tórax, y documentar riesgo inminente de perforación cutánea para cirugía urgente", "fb": "El skin tenting amenaza con abrir la fractura y el trauma de alta energía obliga a descartar neumotórax y lesión subclavia.", "ir": "n1", "ok": True},
                        {"t": "Colocar vendaje en ocho firme para bajar el pico óseo en urgencias", "fb": "Un vendaje en ocho puede aumentar la presión cutánea y no resuelve un fragmento que amenaza la piel.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "Los pulsos, el plexo y el tórax están íntegros. Al planificar las radiografías de clavícula, ¿qué proyecciones solicitas?",
                    "opciones": [
                        {"t": "Solo una proyección AP de hombro", "fb": "Una vista aislada oculta desplazamiento anteroposterior y subestima el acortamiento.", "ir": "fin", "ok": False},
                        {"t": "Proyección AP y proyección con inclinación cefálica de 20 a 30 grados", "fb": "Despejan la clavícula de las costillas y muestran el desplazamiento real en dos planos.", "ir": "fin", "ok": True},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "La fractura con piel en riesgo es indicación quirúrgica urgente; se estabiliza con placa previa profilaxis antibiótica y vigilancia del paquete subclavio al perforar la cortical inferior.",
                },
            },
        },
        "guion": {
            "entrada": "Una clavícula fracturada parece un motivo rutinario de guardia hasta que un pico óseo perfora la piel o una luxación esternoclavicular posterior comprime la tráquea. Hoy vamos a dominar clavícula, articulación acromioclavicular y esternoclavicular con criterio práctico de urgencias.",
            "puentes": [
                "Empecemos por la anatomía que explica por qué se deforma la clavícula y qué estructuras vitales pasan justo debajo.",
                "Ordenemos ahora las zonas anatómicas con Allman y el patrón especial del tercio distal de Neer.",
                "Antes de decidir tratamiento, aprendamos qué proyecciones pedir y cómo reconocer la piel en peligro.",
                "Comparemos con evidencia actual cuándo basta un cabestrillo simple y cuándo está indicada la placa.",
                "Pasemos a la articulación acromioclavicular para leer la clasificación de Rockwood a partir de sus ligamentos.",
                "Aterricemos Rockwood en decisiones reales: qué tipos se rehabilitan y cuáles van a quirófano.",
                "Ahora revisemos una urgencia que nunca debes subestimar: la luxación esternoclavicular posterior.",
                "Cerremos con las trampas pediátricas de la fisis medial y los errores más frecuentes del residente de primer año.",
            ],
            "cierre": "Llévate cuatro reflejos de guardia: revisa la piel desnuda sobre toda clavícula, prefiere cabestrillo sobre vendaje en ocho, pide axilar en toda luxación acromioclavicular y solicita tomografía contrastada ante cualquier sospecha esternoclavicular posterior.",
        },
    }

    # =========================================================================
    # TEMA 5.2: Húmero proximal y diáfisis humeral
    # =========================================================================
    t2 = {
        "esquema": 1,
        "slug": "superior-humero-proximal-diafisis",
        "titulo": "Fracturas de húmero proximal y diáfisis humeral",
        "anio": "R1",
        "bloque": 5,
        "numero": 2,
        "minutos": 22,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Neer CS. Displaced proximal humeral fractures (clasificación de 4 segmentos)", "anio": 1970, "url": "https://pubmed.ncbi.nlm.nih.gov/5455339/"},
            {"nombre": "PROFHER Trial: Surgical vs Nonsurgical Treatment of Proximal Humeral Fractures (JAMA)", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/25756440/"},
        ],
        "ilustracion": "En el húmero proximal la clasificación de Neer depende del desplazamiento real de cuatro segmentos y de la irrigación de la cabeza; en la diáfisis, la amplia tolerancia angular permite tratar la mayoría con férula funcional vigilando el nervio radial.",
        "preguntaInicial": "Un paciente llega con fractura diafisaria de húmero y muñeca caída desde el accidente: ¿debes llevarlo de inmediato a explorar el nervio radial o puedes tratarlo de forma conservadora?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "El húmero proximal y la diáfisis humeral concentran dos de las decisiones más frecuentes de tu rotación en urgencias: saber cuándo un adulto mayor con fractura de hombro evoluciona igual de bien sin cirugía, y saber exactamente cómo actuar frente a una parálisis radial asociada a fractura de la diáfisis.",
            "secciones": [
                {
                    "titulo": "Cuatro segmentos de Neer y fuerzas del manguito rotador",
                    "rotulos": ["Los cuatro bloques anatómicos", "Regla cuantitativa del desplazamiento", "Vectores musculares deformantes"],
                    "puntos": [
                        "Neer propuso clasificar el húmero proximal no por la cantidad de líneas visibles, sino por el desplazamiento real de cuatro segmentos anatómicos: la superficie articular (cuello anatómico), el troquíter o tuberosidad mayor, el troquín o tuberosidad menor y la diáfisis (cuello quirúrgico).",
                        "Un segmento solo cuenta como desplazado si se separa más de un centímetro o se angula más de cuarenta y cinco grados respecto a su posición anatómica; en el troquíter muchos cirujanos aplican hoy un umbral más estricto de cinco milímetros porque un ascenso pequeño choca contra el acromion y limita la elevación.",
                        "Cada segmento obedece a la tracción del músculo que se inserta en él: el supraespinoso y el infraespinoso arrastran el troquíter hacia superior y posterior; el subescapular jala el troquín hacia medial; y el pectoral mayor desplaza la diáfisis hacia medial y anterior. Leer estos vectores te permite anticipar si un fragmento perderá reducción.",
                    ],
                    "figura": fig("sup-nb3-humero-neer", "Anatomía de los cuatro segmentos de Neer en el húmero proximal: cabeza articular, tuberosidad mayor traccionada por el supraespinoso, tuberosidad menor traccionada por el subescapular y diáfisis desplazada medialmente por el pectoral mayor."),
                    "ejercicio": {
                        "pregunta": "Una radiografía muestra líneas de fractura en el cuello quirúrgico y el troquíter, pero ambos segmentos están separados menos de tres milímetros y angulados veinte grados. ¿Cuántas partes tiene según Neer?",
                        "respuesta": "Es una fractura en una parte (mínimamente desplazada) según Neer: las líneas sin desplazamiento que superen el umbral no cuentan como partes independientes y se tratan de forma conservadora.",
                    },
                },
                {
                    "titulo": "Irrigación de la cabeza humeral y serie radiográfica de trauma",
                    "rotulos": ["Arterias circunflejas humerales y riesgo de necrosis", "Criterios de Hertel", "Serie de trauma de hombro en tres vistas"],
                    "puntos": [
                        "La cabeza humeral recibe su irrigación de las arterias circunflejas humerales anterior (a través de la rama arcuata en la corredera bicipital) y, en mayor proporción según estudios modernos, de la arteria circunfleja humeral posterior. Las fracturas del cuello anatómico y las de cuatro partes interrumpen este aporte y elevan el riesgo de osteonecrosis.",
                        "Los criterios de Hertel ayudan a predecir isquemia cefálica en la radiografía: una extensión metafisaria medial adherida a la cabeza menor de ocho milímetros, la disrupción de la bisagra perióstica medial mayor de dos milímetros y un trazo que atraviesa el cuello anatómico multiplican la probabilidad de necrosis avascular.",
                        "Nunca clasifiques un hombro con una sola radiografía. La serie de trauma consta de tres proyecciones ortogonales respecto al plano escapular: AP verdadera (Grashey), escapular en Y y proyección axilar (o de Velpeau modificada si el dolor impide abducir el brazo). Cuando hay duda en fracturas complejas, la tomografía con reconstrucción tridimensional define el plan quirúrgico.",
                    ],
                    "figura": fig("sup-nb3-humero-neer", "Relación entre los trazos de cuello anatómico, cuello quirúrgico y tuberosidades que determinan la viabilidad vascular de la cabeza humeral."),
                },
                {
                    "titulo": "Decisiones en húmero proximal: manejo conservador, placa o prótesis",
                    "rotulos": ["Ochenta por ciento responde a manejo conservador", "Fijación con placa bloqueada y calcar medial", "Artroplastia reversa en el adulto mayor", "Lección del ensayo PROFHER"],
                    "puntos": [
                        "Cerca del ochenta por ciento de las fracturas de húmero proximal son mínimamente desplazadas y consolidan favorablemente con cabestrillo corto por una a dos semanas seguido de ejercicios pendulares de Codman y movilización pasiva asistida temprana para prevenir rigidez capsular.",
                        "En pacientes jóvenes o activos con fracturas desplazadas de dos, tres o cuatro partes reconstructibles, la reducción abierta con placa bloqueada anatómica exige restaurar la columna medial (calcar) con tornillos de soporte inferomedial y evitar el colapso en varo o la perforación articular de tornillos.",
                        "En adultos mayores con fracturas conminutas en cuatro partes, cabeza hendida (head-split), luxofracturas complejas o mala calidad ósea, la artroplastia reversa de hombro ofrece recuperación más predecible que la hemiartroplastia porque depende del deltoides incluso si las tuberosidades se reabsorben.",
                        "El ensayo clínico PROFHER demostró que en adultos con fracturas desplazadas del cuello quirúrgico sin luxación ni fractura abierta, el manejo conservador bien rehabilitado alcanzó desenlaces funcionales equivalentes a la cirugía a dos y cinco años, con menos reintervenciones. La edad fisiológica y la demanda del paciente pesan tanto como la radiografía.",
                    ],
                },
                {
                    "titulo": "Fracturas de la diáfisis humeral y lesión del nervio radial",
                    "rotulos": ["Mecanismos y fractura de Holstein-Lewis", "Neuropraxia primaria frente a lesión secundaria", "Exploración basal de muñeca y pulgar"],
                    "puntos": [
                        "Las fracturas diafisarias de húmero pueden deberse a caídas de baja energía con trazo espiroideo en ancianos o a traumas de alta energía con trazos transversos o conminutos en jóvenes. La fractura espiroidea del tercio distal descrita por Holstein y Lewis es célebre por atrapar o elongar el nervio radial al atravesar el tabique intermuscular lateral.",
                        "La lesión del nervio radial ocurre en aproximadamente diez a doce por ciento de las fracturas diafisarias cerradas, siendo la lesión nerviosa más común asociada a fracturas de huesos largos. Más de ochenta y cinco por ciento corresponde a una neuropraxia por estiramiento o contusión que se recupera espontáneamente en semanas a meses.",
                        "Por esa alta tasa de recuperación espontánea, una parálisis radial primaria en fractura cerrada NO obliga por sí sola a exploración quirúrgica inmediata. En contraste, las fracturas expuestas con déficit radial, las fracturas de alta energía con sospecha de transección o un déficit que aparece después de manipular la fractura merecen evaluación quirúrgica estrecha.",
                    ],
                    "figura": fig("sup-nb3-humero-radial", "Vista posterior de fractura del tercio medio-distal de la diáfisis humeral mostrando el íntimo contacto del nervio radial en el surco espiral con el trazo fracturario."),
                    "ejercicio": {
                        "pregunta": "Un hombre de 35 años llega tras una caída con fractura cerrada del tercio medio de húmero y muñeca caída desde el momento del golpe. La alineación con férula en U es aceptable. ¿Cuál es la conducta inicial recomendada?",
                        "respuesta": "Manejo conservador con transición a brace funcional de Sarmiento, férula dinámica o estática de extensión de muñeca para evitar contracturas y vigilancia neurológica clínica (esperando recuperación inicial hacia las 8–12 semanas; electromiografía a las 3–4 semanas si persiste parálisis completa).",
                    },
                },
                {
                    "titulo": "Criterios de alineación aceptable y brace funcional de Sarmiento",
                    "rotulos": ["Regla 20–30–3 en diáfisis humeral", "Cómo funciona el brace de Sarmiento", "Por qué se evita el yeso colgante pesado"],
                    "puntos": [
                        "Gracias a la extraordinaria movilidad compensatoria del hombro y el codo, la diáfisis humeral tolera deformidades que serían inaceptables en tibia o antebrazo: hasta veinte grados de angulación anterior o posterior, hasta treinta grados de varo o valgo y hasta tres centímetros de acortamiento sin repercusión funcional significativa.",
                        "El tratamiento conservador estándar comienza con una férula en pinza de azúcar (coaptación en U) durante siete a catorce días hasta disminuir el edema agudo, y luego se cambia por una ortesis funcional de Sarmiento. Este brazalete circunferencial estabiliza el foco por compresión hidráulica de los compartimentos musculares mientras deja libres el hombro y el codo.",
                        "El movimiento activo del codo y el péndulo temprano bajo la gravedad alinean el húmero y estimulan el callo perióstico con tasas de consolidación superiores al noventa por ciento. Es fundamental revisar la piel axilar y mantener las correas ajustadas a medida que baja el edema.",
                    ],
                    "figura": fig("sup-nb3-sarmiento", "Ortesis funcional humeral tipo Sarmiento: compresión circunferencial de partes blandas que alinea la diáfisis humeral permitiendo flexoextensión libre del codo y movilidad temprana del hombro."),
                },
                {
                    "titulo": "Indicaciones quirúrgicas en la diáfisis humeral",
                    "rotulos": ["Indicaciones absolutas de fijación", "Codo flotante y fracturas bilaterales", "Placa de compresión frente a clavo anterógrado"],
                    "puntos": [
                        "Las indicaciones quirúrgicas en la diáfisis humeral comprenden fracturas expuestas, lesión vascular braquial asociada, fractura bilateral de húmero, politraumatismo, codo flotante (fractura ipsilateral de húmero y antebrazo), extensión intraarticular, obesidad severa o mama voluminosa que impida alinear con brace y falla de la reducción conservadora.",
                        "La reducción abierta con placa de compresión (4.5 mm o placa bloqueada) mediante abordaje anterolateral o posterior ofrece tasas de consolidación superiores a noventa y cinco por ciento y respeta el manguito rotador, aunque requiere mayor disección de partes blandas e identificación directa del nervio radial.",
                        "El clavo intramedular anterógrado es útil en fracturas segmentarias, patológicas o con mala piel, pero presenta mayor incidencia de dolor subacromial y rigidez de hombro por transgresión del supraespinoso. En fracturas muy distales, las placas anatómicas posteriores evitan invadir la fosa olecraneana.",
                    ],
                },
                {
                    "titulo": "Seguimiento del nervio radial y prevención de rigidez",
                    "rotulos": ["Signo más temprano de recuperación: braquiorradial", "Cuándo solicitar electromiografía", "Cuidado del hombro y la muñeca durante la recuperación"],
                    "puntos": [
                        "La regeneración axonal avanza aproximadamente un milímetro al día. En una neuropraxia del surco espiral, el primer músculo en mostrar recuperación suele ser el braquiorradial, seguido del extensor radial largo del carpo (extensión de muñeca) y finalmente los extensores de los dedos y del pulgar.",
                        "Si no hay signos clínicos de recuperación hacia la tercera o cuarta semana, una electromiografía basal confirma si existe continuidad axonal o denervación completa; si hacia las doce a dieciséis semanas no hay recuperación clínica ni eléctrica, se valora exploración quirúrgica o, más tarde, transferencias tendinosas.",
                        "Mientras el nervio se recupera, indica siempre una férula dorsal o palmar que mantenga la muñeca en extensión neutra de veinte grados con dedos libres para terapia pasiva diaria: evitar la contractura en flexión de muñeca y metacarpofalángicas es tan importante como consolidar el hueso.",
                    ],
                    "ejercicio": {
                        "pregunta": "Durante el seguimiento de una neuropraxia radial por fractura del tercio medio de húmero, ¿cuál es el orden anatómico esperado de recuperación motora?",
                        "respuesta": "De proximal a distal según el trayecto nervioso: primero braquiorradial, luego extensores radiales de la muñeca y por último extensores de los dedos y del pulgar.",
                    },
                },
            ],
            "perlas": [
                "En húmero proximal, la serie de trauma exige tres vistas (AP verdadera, Y escapular y axilar/Velpeau) y la mayoría consolida sin cirugía.",
                "En diáfisis humeral recuerda la regla 20–30–3: hasta 20° anteroposterior, 30° varo/valgo y 3 cm de acortamiento son funcionalmente aceptables.",
                "Una parálisis radial primaria en fractura cerrada de húmero se observa con férula funcional y rehabilitación de muñeca: más del 85 % se recupera espontáneamente.",
                "Explora y registra la función del nervio radial antes Y después de colocar cualquier férula en U o manipular el brazo.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuáles son los cuatro segmentos anatómicos de la clasificación de Neer?", "Cabeza articular, tuberosidad mayor (troquíter), tuberosidad menor (troquín) y diáfisis."),
            card(2, "¿Qué desplazamiento clásico define una 'parte' desplazada en Neer?", "Separación mayor de 1 cm o angulación mayor de 45° (en troquíter suele aplicarse >5 mm para evitar pinzamiento)."),
            card(3, "¿Qué tres radiografías componen la serie de trauma de hombro?", "AP verdadera (Grashey), escapular en Y y proyección axilar (o de Velpeau modificada)."),
            card(4, "¿Qué criterios de Hertel predicen isquemia de la cabeza humeral?", "Extensión metafisaria medial <8 mm, disrupción de la bisagra medial >2 mm y trazo en cuello anatómico."),
            card(5, "¿Qué demostró el ensayo PROFHER en fracturas desplazadas de cuello quirúrgico del húmero?", "Resultados funcionales similares entre manejo conservador y cirugía a 2 y 5 años, con menos complicaciones en manejo conservador."),
            card(6, "¿Cuándo suele preferirse prótesis reversa sobre osteosíntesis en húmero proximal?", "En adultos mayores con fracturas conminutas de 4 partes, head-split o hueso osteoporótico no reconstructible."),
            card(7, "¿Qué es la fractura de Holstein-Lewis?", "Fractura espiroidea del tercio distal de la diáfisis humeral con alto riesgo de atrapamiento del nervio radial."),
            card(8, "¿Qué porcentaje de parálisis radial primaria en fractura cerrada de húmero se recupera espontáneamente?", "Más de 85 % (la mayoría son neuropraxias)."),
            card(9, "¿Cuáles son los límites de alineación aceptable (regla 20–30–3) en la diáfisis humeral?", "Hasta 20° de angulación anteroposterior, 30° de varo/valgo y 3 cm de acortamiento."),
            card(10, "¿Cómo estabiliza la fractura el brace funcional de Sarmiento?", "Por compresión hidráulica circunferencial de partes blandas permitiendo movilidad temprana de hombro y codo."),
            card(11, "¿Qué es un 'codo flotante' y cómo se trata?", "Fractura ipsilateral de diáfisis humeral y antebrazo; es indicación quirúrgica de fijación interna."),
            card(12, "¿Qué músculo suele mostrar la primera señal de recuperación tras neuropraxia radial en el surco espiral?", "El braquiorradial, seguido del extensor radial largo del carpo."),
        ],
        "preguntas": [
            preg(1, "Una mujer de 74 años cae en casa y presenta fractura del cuello quirúrgico de húmero con 6 mm de desplazamiento y 25° de angulación. Vive sola y es independiente. ¿Cuál es el manejo de primera elección?", [
                ("Cabestrillo corto por 1–2 semanas y ejercicios pendulares tempranos con rehabilitación progresiva", True, "Es una fractura en 1 parte de Neer; el manejo conservador con movilización precoz ofrece alta consolidación y evita rigidez."),
                ("Artroplastia reversa urgente", False, "Se reserva para fracturas complejas en 3–4 partes no reconstructibles o luxofracturas en ancianos."),
                ("Inmovilización estricta con yeso toracobraquial durante seis semanas", False, "La inmovilización rígida prolongada produce hombro congelado severo."),
                ("Fijación con placa bloqueada en menos de 24 horas", False, "No hay indicación quirúrgica en fracturas mínimamente desplazadas."),
            ]),
            preg(2, "En una fractura desplazada de húmero proximal, ¿qué desplazamiento del troquíter suele considerarse umbral quirúrgico en un paciente activo por riesgo de pinzamiento subacromial?", [
                ("Mayor de 5 milímetros hacia superior o posterior", True, "Un ascenso incluso de 5 mm del troquíter bloquea la elevación y debilita el supraespinoso."),
                ("Mayor de 25 milímetros únicamente", False, "Esperar 25 mm garantiza pinzamiento subacromial grave."),
                ("Cualquier fisura no desplazada visible en TC", False, "Las fracturas no desplazadas del troquíter consolidan sin cirugía."),
                ("Desplazamiento inferior mayor de 2 milímetros", False, "El supraespinoso tracciona el troquíter hacia superior y posterior, no hacia inferior."),
            ]),
            preg(3, "Un paciente de 30 años sufre fractura cerrada del tercio medio de húmero con muñeca caída desde el momento del impacto. Tras colocar férula en U queda con 15° de varo, 10° de angulación anterior y 1.5 cm de acortamiento. ¿Cuál es la conducta adecuada?", [
                ("Manejo conservador con transición a brace de Sarmiento, férula de extensión de muñeca y vigilancia neurológica", True, "Cumple los criterios 20–30–3 y la neuropraxia radial primaria en fractura cerrada tiene >85 % de recuperación espontánea."),
                ("Exploración inmediata del nervio radial y osteosíntesis urgente por el déficit nervioso", False, "La parálisis radial primaria en fractura cerrada no obliga a exploración urgente."),
                ("Fijación externa transarticular de codo y hombro", False, "No existe indicación de fijación externa en fractura cerrada estable."),
                ("Yeso colgante durante 12 semanas sin mover el codo", False, "El brace funcional permite mover el codo desde el inicio y evita rigidez y distracción."),
            ]),
            preg(4, "¿En cuál de las siguientes situaciones de fractura diafisaria de húmero SÍ está indicada la fijación quirúrgica primaria?", [
                ("Fractura ipsilateral de diáfisis humeral y antebrazo (codo flotante)", True, "La inestabilidad en dos segmentos adyacentes impide el control con ortesis y exige fijación quirúrgica."),
                ("Fractura cerrada aislada con 18° de varo en adulto sano", False, "Está dentro de los 30° de varo tolerados por la diáfisis humeral."),
                ("Neuropraxia radial primaria en fractura cerrada bien alineada", False, "Se maneja expectantemente con férula de muñeca y seguimiento clínico."),
                ("Fractura espiroidea cerrada con 2 cm de acortamiento", False, "Se acepta hasta 3 cm de acortamiento."),
            ]),
            preg(5, "Al planificar la fijación con placa bloqueada de una fractura en 3 partes del húmero proximal, ¿qué error técnico produce con mayor frecuencia falla del montaje y perforación articular?", [
                ("Dejar la cabeza humeral en varo sin soporte en el calcar medial", True, "La falta de restauración de la columna medial conduce al colapso en varo y penetración intraarticular de los tornillos cefálicos."),
                ("Usar tornillos inferomediales hacia el calcar", False, "Los tornillos de calcar precisamente previenen el colapso en varo."),
                ("Reparar las tuberosidades con suturas a los orificios de la placa", False, "Las suturas de descarga de los tendones del manguito mejoran la estabilidad."),
                ("Iniciar ejercicios pendulares a las dos semanas si el montaje es estable", False, "La movilización pasiva protegida previene rigidez."),
            ]),
            preg(6, "¿Cuál es la principal desventaja del clavo intramedular anterógrado frente a la placa en fracturas de la diáfisis humeral?", [
                ("Mayor incidencia de dolor de hombro y afectación del manguito rotador en el punto de entrada", True, "El acceso a través del supraespinoso causa dolor subacromial y rigidez con más frecuencia que la placa."),
                ("Imposibilidad de utilizarse en fracturas patológicas", False, "Las fracturas patológicas son precisamente una indicación clásica del clavo."),
                ("Mayor riesgo de infección que una placa abierta en piel quemada", False, "El clavo es menos invasivo en piel comprometida."),
                ("Prohibición absoluta de movilizar el codo", False, "El clavo estable permite movilidad precoz del codo."),
            ]),
            preg(7, "Si un paciente con fractura diafisaria de húmero tenía extensión normal de muñeca y dedos al ingresar, pero desarrolla muñeca caída inmediatamente después de una manipulación cerrada en urgencias, ¿qué debes sospechar?", [
                ("Atrapamiento o compresión secundaria del nervio radial entre los fragmentos fracturarios", True, "Un déficit secundario tras reducción sugiere encarcelamiento nervioso y obliga a reevaluación inmediata y consideración de exploración quirúrgica."),
                ("Evolución esperada e inocua de cualquier férula en U", False, "Un déficit motor nuevo tras manipulación nunca debe ignorarse."),
                ("Lesión aislada del nervio cubital", False, "La muñeca caída corresponde al nervio radial."),
                ("Espasmo transitorio del bíceps braquial", False, "El bíceps depende del musculocutáneo y no causa muñeca caída."),
            ]),
            preg(8, "¿Qué músculos desvían el troquín y la diáfisis hacia medial en una fractura desplazada del cuello quirúrgico del húmero?", [
                ("El subescapular jala el troquín y el pectoral mayor jala la diáfisis hacia medial", True, "Reconocer estos vectores explica la deformidad clásica en aducción y rotación interna de la diáfisis."),
                ("El deltoides jala la diáfisis hacia inferior y medial", False, "El deltoides abduce la diáfisis distal si la fractura es proximal a su inserción."),
                ("El supraespinoso jala el troquín hacia medial", False, "El supraespinoso se inserta en el troquíter y lo jala hacia superior."),
                ("El tríceps jala el troquíter hacia anterior", False, "El tríceps no se inserta en el troquíter."),
            ]),
        ],
        "caso": {
            "titulo": "Muñeca caída tras caída en escalera",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un varón de 42 años llega con fractura cerrada del tercio medio-distal de húmero derecho. Desde el accidente no puede extender la muñeca ni los dedos, con pulsos distales normales. ¿Qué decides primero?",
                    "opciones": [
                        {"t": "Inmovilizar con férula en U, colocar férula neutra de muñeca y documentar el examen basal para manejo conservador inicial", "fb": "La lesión radial primaria en fractura cerrada suele ser neuropraxia con alta recuperación espontánea si la alineación cumple 20–30–3.", "ir": "n1", "ok": True},
                        {"t": "Llevarlo de urgencia a quirófano solo para explorar el nervio radial", "fb": "En fractura cerrada aislada, la exploración temprana rutinaria no mejora los resultados y añade riesgo quirúrgico.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "A los diez días el edema cedió y la radiografía muestra 18° de varo y 12° de angulación anterior. ¿Cuál es el siguiente paso?",
                    "opciones": [
                        {"t": "Cambiar a brace funcional de Sarmiento e iniciar movilidad activa de codo y péndulos de hombro", "fb": "La alineación está dentro de 20–30–3; el brace funcional consolida >90 % preservando el rango articular.", "ir": "fin", "ok": True},
                        {"t": "Operar porque 18° de varo superan el límite aceptable", "fb": "La diáfisis humeral tolera hasta 30° de varo/valgo y 20° anteroposterior.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Se mantiene vigilancia clínica mensual del braquiorradial y extensores de muñeca; con férula de muñeca y terapia pasiva se evita la rigidez mientras consolida el húmero.",
                },
            },
        },
        "guion": {
            "entrada": "Dos de las consultas más frecuentes en tu guardia de R1 son el adulto mayor con fractura de hombro y el paciente con fractura diafisaria de húmero y muñeca caída. Hoy vas a aprender exactamente cuándo operar, cuándo elegir un brace funcional y cómo manejar el nervio radial sin caer en pánico ni omisiones.",
            "puentes": [
                "Empecemos arriba: cómo leer una fractura de húmero proximal en cuatro bloques con la lógica de Neer.",
                "Antes de elegir implante, revisemos la irrigación de la cabeza humeral y las tres vistas obligatorias de trauma.",
                "Traduzcamos todo a decisiones reales: rehabilitación temprana, placa bloqueada o prótesis reversa.",
                "Bajemos a la diáfisis humeral para enfrentar la pregunta clásica de guardia sobre el nervio radial.",
                "Conozcamos la regla veinte treinta tres y cómo el brace funcional de Sarmiento logra consolidación sin yesos pesados.",
                "Repasemos ahora las indicaciones claras que sí llevan una diáfisis humeral a quirófano.",
                "Cerremos aprendiendo cómo seguir mes a mes la recuperación del nervio radial y proteger la muñeca.",
            ],
            "cierre": "Recuerda tres números y una regla: en húmero proximal pide siempre tres vistas y respeta la edad fisiológica; en diáfisis aplica veinte treinta tres con Sarmiento y observa toda parálisis radial primaria en fractura cerrada.",
        },
    }

    # =========================================================================
    # TEMA 5.3: Codo y diáfisis de antebrazo (Mason, olécranon, Monteggia, Galeazzi)
    # =========================================================================
    t3 = {
        "esquema": 1,
        "slug": "superior-codo-antebrazo",
        "titulo": "Trauma de codo y diáfisis de antebrazo",
        "anio": "R1",
        "bloque": 5,
        "numero": 3,
        "minutos": 22,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "AO Surgery Reference — Forearm Shaft, Monteggia & Galeazzi", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/forearm-shaft"},
            {"nombre": "Mason ML. Some observations on fractures of the head of the radius (clasificación de Mason)", "anio": 1954, "url": "https://pubmed.ncbi.nlm.nih.gov/13219315/"},
        ],
        "ilustracion": "El antebrazo funciona como una sola articulación bicondílea en anillo: toda fractura aislada de cúbito o radio obliga a descartar luxación en la articulación vecina (Monteggia, Galeazzi o Essex-Lopresti).",
        "preguntaInicial": "Un paciente llega con fractura aparentemente aislada del cúbito proximal: ¿qué línea geométrica debes trazar en todas las proyecciones del codo antes de decir que la cabeza radial está en su sitio?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "El radio y el cúbito forman un anillo óseo-ligamentario unido por la articulación radiocubital proximal, la membrana interósea y la articulación radiocubital distal. En el adulto, una fractura desplazada de la diáfisis del antebrazo se comporta como una fractura intraarticular: si pierdes la longitud o la curvatura radial, pierdes la pronosupinación.",
            "secciones": [
                {
                    "titulo": "El antebrazo como articulación y la regla de las dos articulaciones",
                    "rotulos": ["Pronosupinación y arco radial", "Nunca aceptar una placa cortada", "Signo de la almohadilla grasa en codo"],
                    "puntos": [
                        "Durante la pronosupinación el radio rota alrededor de un cúbito relativamente fijo describiendo una curva fisiológica lateral conocida como arco radial. Si el radio consolida angulado o acortado, choca contra el cúbito o altera la congruencia distal, produciendo una pérdida permanente de rotación que ninguna terapia física corrige.",
                        "Por esa mecánica en anillo cerrado, toda radiografía de diáfisis de antebrazo debe incluir por completo el codo y la muñeca en dos proyecciones ortogonales. Aceptar una placa que corta la cabeza radial o la radiocubital distal es la causa número uno de diagnósticos perdidos de Monteggia y Galeazzi.",
                        "En el codo agudo, un derrame articular levanta las almohadillas grasas intracapsulares: la almohadilla grasa anterior se abomba formando el signo de la vela, y la aparición de cualquier almohadilla grasa posterior en una lateral verdadera a noventa grados indica fractura oculta intraarticular (frecuentemente cabeza radial en adultos o supracondílea en niños) hasta demostrar lo contrario.",
                    ],
                    "figura": fig("sup-nb3-monteggia", "Lesión de Monteggia: fractura de la diáfisis proximal del cúbito asociada a luxación anterior de la cabeza radial respecto al cóndilo humeral (capitelum)."),
                },
                {
                    "titulo": "Fracturas de cabeza radial (Mason) y prueba de bloqueo mecánico",
                    "rotulos": ["Clasificación de Mason tipos uno a cuatro", "Cómo evaluar bloqueo mecánico real", "Cuándo conservar, fijar o reemplazar"],
                    "puntos": [
                        "La clasificación de Mason ordena las fracturas de cabeza radial: tipo uno, no desplazada o desplazada menos de dos milímetros sin bloqueo; tipo dos, fractura marginal desplazada mayor de dos milímetros o con escalón articular; tipo tres, fractura conminuta de toda la cabeza; y tipo cuatro (modificación de Johnston), cualquier fractura de cabeza radial asociada a luxación de codo.",
                        "El dato clínico decisivo entre manejo conservador y quirúrgico en una Mason tipo dos es el bloqueo mecánico real a la pronosupinación o flexoextensión. Como el dolor agudo simula bloqueo, la maniobra correcta consiste en aspirar la hemartrosis e infiltrar lidocaína intraarticular de forma estéril para explorar el arco de movimiento real sin dolor.",
                        "Las Mason tipo uno se tratan con cabestrillo breve por pocos días y movilización temprana inmediata: inmovilizar un codo más de dos semanas provoca rigidez severa. Las tipo dos con bloqueo o gran fragmento se fijan con minitornillos en la zona segura no articular; en las tipo tres no reconstructibles con inestabilidad ligamentaria se coloca prótesis de cabeza radial y nunca se reseca la cabeza si sospechas lesión de membrana interósea.",
                    ],
                    "figura": fig("sup-nb3-codo-mason-olecranon", "Anatomía lateral del codo mostrando una fractura de olécranon separada por tracción del tríceps junto con una fractura desplazada de la cabeza radial."),
                    "ejercicio": {
                        "pregunta": "Un adulto presenta fractura de cabeza radial con 2.5 mm de desplazamiento y dolor intenso al rotar el antebrazo. ¿Cómo distingues un bloqueo mecánico verdadero de una limitación por dolor?",
                        "respuesta": "Mediante artrocentesis estéril de la hemartrosis e infiltración intraarticular de anestésico local para explorar la pronosupinación pasiva sin dolor.",
                    },
                },
                {
                    "titulo": "Fracturas de olécranon y pérdida del aparato extensor",
                    "rotulos": ["Tracción del tríceps y signo clave en urgencias", "Clasificación de Mayo", "Banda de tensión frente a placa posterior"],
                    "puntos": [
                        "El olécranon forma la escotadura troclear mayor del codo y recibe la inserción del tendón del tríceps. En toda fractura de olécranon debes probar la extensión activa del codo contra gravedad: si el paciente no puede extender el codo, el mecanismo extensor está interrumpido y el manejo será quirúrgico en casi todos los adultos activos.",
                        "La clasificación de Mayo simplifica las decisiones: tipo uno no desplazada (se trata conservadoramente con férula breve y control radiográfico para vigilar desplazamiento); tipo dos desplazada con articulación cubitohumeral estable (dos A simple, dos B conminuta); y tipo tres desplazada con inestabilidad articular del codo.",
                        "En fracturas transversas simples estables (Mayo dos A), el cerclaje con banda de tensión en ocho sobre dos agujas de Kirschner convierte la fuerza distractora del tríceps en compresión articular y permite movilidad temprana. En fracturas conminutas, oblicuas distales a la coronoides o inestables (Mayo dos B y tres), se indica placa anatómica posterior.",
                    ],
                    "figura": fig("sup-nb3-codo-mason-olecranon", "Separación proximal del olécranon por acción del tríceps y relación con la estabilidad articular de la cabeza radial."),
                },
                {
                    "titulo": "Lesión de Monteggia y clasificación de Bado",
                    "rotulos": ["Línea radiocapitelar en todas las vistas", "Cuatro tipos de Bado", "Principio quirúrgico: reducir el cúbito primero", "Riesgo del nervio interóseo posterior"],
                    "puntos": [
                        "La lesión de Monteggia combina fractura del cúbito (usualmente proximal) con luxación de la cabeza radial. Para no pasarla por alto jamás, traza siempre la línea radiocapitelar: una línea que recorre el eje del cuello y diáfisis proximal del radio debe cruzar el centro del capitelum en TODAS las proyecciones del codo, sin importar el ángulo de flexión.",
                        "La clasificación de Bado describe la dirección de la luxación radial: tipo uno, luxación anterior (la más común en niños y muy frecuente en adultos); tipo dos, luxación posterior (la más frecuente en adultos mayores con fractura asociada de cabeza radial); tipo tres, luxación lateral; y tipo cuatro, fractura de ambos huesos con luxación de la cabeza radial.",
                        "La regla terapéutica es elegante y exacta: en casi todos los casos, restaurar de manera anatómica la longitud y alineación del cúbito (en adultos con placa de compresión de 3.5 mm) reduce espontáneamente la cabeza radial. Si la cabeza no reduce tras alinear el cúbito, sospecha interposición del ligamento anular o una mala reducción cubital.",
                        "Explora siempre el nervio interóseo posterior (extensión activa del pulgar y de las metacarpofalángicas de los dedos) porque es la lesión nerviosa más frecuente en Monteggia por compresión contra la cabeza radial luxada.",
                    ],
                    "figura": fig("sup-nb3-monteggia", "Relación patológica de la línea radiocapitelar en la fractura-luxación de Monteggia: el eje del radio pasa por delante del cóndilo humeral."),
                    "ejercicio": {
                        "pregunta": "Tras fijar el cúbito con placa en una lesión de Monteggia Bado tipo I, la cabeza radial sigue subluxada hacia anterior en la fluoroscopia. ¿Qué es lo primero que debes comprobar?",
                        "respuesta": "Primero verifica que la longitud y alineación anatómica del cúbito sean exactas (un acortamiento o angulación residual del cúbito impide la reducción radial); si el cúbito está perfecto, busca interposición del ligamento anular o cápsula.",
                    },
                },
                {
                    "titulo": "Lesión de Galeazzi y la fractura de necesidad",
                    "rotulos": ["Radio distal más luxación de la radiocubital distal", "Signos radiográficos de inestabilidad DRUJ", "Por qué se llama fractura de necesidad"],
                    "puntos": [
                        "La lesión de Galeazzi consiste en una fractura de la diáfisis del radio —típicamente en la unión del tercio medio con el distal— acompañada de ruptura de la articulación radiocubital distal y del complejo fibrocartílago triangular. Cuanto más cerca de la muñeca esté el trazo radial (a menos de siete punto cinco centímetros de la superficie articular), mayor es la probabilidad de lesión radiocubital distal.",
                        "Busca cuatro pistas radiográficas de disrupción radiocubital distal: fractura de la estiloides cubital en su base, ensanchamiento del espacio radiocubital distal en la AP, subluxación dorsal o volar del cúbito en una lateral estricta y acortamiento del radio mayor de cinco milímetros.",
                        "A la Galeazzi se le conoce históricamente como la 'fractura de necesidad' porque el manejo conservador en el adulto fracasa en más de noventa por ciento de los casos por tracción del pronador cuadrado y del braquiorradial. Requiere siempre reducción abierta anatómica y placa en el radio, seguida de prueba intraoperatoria de estabilidad radiocubital distal en supinación.",
                    ],
                    "figura": fig("sup-nb3-galeazzi", "Lesión de Galeazzi: fractura del tercio distal de la diáfisis radial acompañada de disrupción del complejo fibrocartílago triangular y luxación de la articulación radiocubital distal."),
                },
                {
                    "titulo": "Lesión de Essex-Lopresti y fracturas de ambos huesos del antebrazo",
                    "rotulos": ["Tríada de Essex-Lopresti y trampa fatal", "Osteosíntesis anatómica en fracturas de ambos huesos", "Excepción: fractura aislada de cúbito (porrazo)"],
                    "puntos": [
                        "La lesión de Essex-Lopresti es una disrupción longitudinal del antebrazo: fractura conminuta de cabeza radial, ruptura completa de la membrana interósea y luxación de la articulación radiocubital distal. En todo paciente con fractura de cabeza radial debes palpar la muñeca y el antebrazo; si resecas la cabeza radial sin reconocer una Essex-Lopresti, el radio migra proximalmente de forma irreversible y destruye la muñeca.",
                        "En adultos, las fracturas desplazadas de ambos huesos del antebrazo requieren reducción abierta y fijación interna con placas de compresión de 3.5 mm (al menos seis corticales a cada lado) mediante abordajes separados (Henry volar para radio y subcutáneo posterior para cúbito) para disminuir el riesgo de sinostosis radiocubital.",
                        "La única excepción frecuente al manejo quirúrgico en la diáfisis del adulto es la fractura aislada del cúbito por trauma directo ('fractura de bastonazo o nightstick') en el tercio medio-distal: si está desplazada menos de cincuenta por ciento y angulada menos de diez grados con codo y muñeca estables, consolida muy bien con ortesis funcional o férula corta.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un paciente cae sobre la mano extendida, presenta fractura conminuta de cabeza radial y además refiere dolor intenso sobre el borde cubital de la muñeca. ¿Qué lesión debes descartar y qué procedimiento está estrictamente contraindicado?",
                        "respuesta": "Debes descartar una lesión de Essex-Lopresti (disrupción de la membrana interósea y DRUJ). Está estrictamente contraindicada la resección aislada de la cabeza radial sin reemplazo protésico, pues causaría migración proximal del radio.",
                    },
                },
            ],
            "perlas": [
                "Traza la línea radiocapitelar en TODAS las proyecciones de codo: debe apuntar al centro del capitelum siempre.",
                "Toda radiografía de antebrazo debe incluir completas las articulaciones del codo y la muñeca para no perder Monteggia ni Galeazzi.",
                "En Mason tipo I moviliza temprano; en tipo II infiltra para probar bloqueo real; nunca reseques la cabeza radial sin descartar dolor de muñeca (Essex-Lopresti).",
                "En adultos, las fracturas de ambos huesos del antebrazo, Monteggia y Galeazzi son quirúrgicas porque el antebrazo es una articulación funcional.",
            ],
        },
        "tarjetas": [
            card(1, "¿Qué representa la línea radiocapitelar normal en las radiografías de codo?", "El eje longitudinal del cuello y radio proximal debe intersectar el centro del capitelum en todas las proyecciones."),
            card(2, "¿Qué sugiere una almohadilla grasa posterior visible en la lateral estricta de codo?", "Hemartrosis por fractura intraarticular oculta hasta demostrar lo contrario (cabeza radial en adultos, supracondílea en niños)."),
            card(3, "¿Cómo se clasifica la cabeza radial según Mason?", "Tipo I: <2 mm sin bloqueo; Tipo II: >2 mm o bloqueo mecánico; Tipo III: conminuta completa; Tipo IV: asociada a luxación de codo."),
            card(4, "¿Cómo diferenciar bloqueo mecánico real de dolor en una fractura Mason II?", "Aspirando la hemartrosis e infiltrando anestésico local intraarticular antes de explorar la pronosupinación."),
            card(5, "¿Qué hallazgo clínico en una fractura de olécranon indica pérdida del mecanismo extensor?", "Incapacidad para extender activamente el codo contra gravedad."),
            card(6, "¿Cuándo usar banda de tensión frente a placa en olécranon?", "Banda de tensión en fractura transversa simple estable (Mayo IIA); placa posterior en fractura conminuta, oblicua distal o inestable."),
            card(7, "¿Qué define una lesión de Monteggia?", "Fractura de la diáfisis cubital asociada a luxación de la cabeza radial."),
            card(8, "¿Qué nervio se lesiona con mayor frecuencia en la fractura-luxación de Monteggia?", "El nervio interóseo posterior (debilidad de extensión de dedos y pulgar sin déficit sensitivo)."),
            card(9, "¿Qué define una lesión de Galeazzi?", "Fractura del tercio medio-distal de la diáfisis radial asociada a luxación o disrupción de la articulación radiocubital distal (DRUJ)."),
            card(10, "¿Qué tríada integra la lesión de Essex-Lopresti?", "Fractura de cabeza radial + ruptura de la membrana interósea + luxación de la articulación radiocubital distal."),
            card(11, "¿Por qué está contraindicada la resección aislada de la cabeza radial en Essex-Lopresti?", "Porque sin membrana interósea ni tope radial proximal, el radio migra proximalmente generando impactación cubitocarpiana irreversible."),
            card(12, "¿Cuándo puede tratarse conservadoramente una fractura aislada diafisaria de cúbito (nightstick)?", "Cuando está en tercio medio-distal, desplazada <50 %, angulada <10° y sin inestabilidad de codo ni muñeca."),
        ],
        "preguntas": [
            preg(1, "En una radiografía lateral estricta de codo tras una caída, no ves un trazo franco pero observas una clara almohadilla grasa posterior elevada. ¿Cuál es la interpretación más correcta?", [
                ("Existe derrame intraarticular muy sugestivo de fractura oculta (como cabeza radial no desplazada); requiere manejo analgésico, cabestrillo breve y control", True, "La almohadilla grasa posterior en reposo está escondida en la fosa olecraneana; verla implica hemartrosis por fractura intraarticular oculta."),
                ("Es un hallazgo anatómico normal presente en todos los codos sanos", False, "Solo una pequeña almohadilla anterior lineal puede verse normalmente, nunca la posterior."),
                ("Confirma luxación completa del olécranon", False, "La luxación sería obvia en la congruencia articular."),
                ("Descarta cualquier lesión ósea", False, "Al contrario, eleva fuertemente la sospecha de fractura oculta."),
            ]),
            preg(2, "Un paciente de 36 años sufre fractura del tercio proximal del cúbito con luxación anterior de la cabeza radial. ¿Qué clasificación corresponde y cuál es el nervio más vulnerable?", [
                ("Monteggia Bado tipo I; nervio interóseo posterior", True, "Bado I es luxación anterior de cabeza radial y el nervio interóseo posterior es el más lesionado por vecindad al cuello radial."),
                ("Galeazzi tipo I; nervio cubital", False, "Galeazzi afecta al radio distal y la DRUJ."),
                ("Essex-Lopresti; nervio mediano", False, "Essex-Lopresti combina cabeza radial, membrana interósea y DRUJ."),
                ("Monteggia Bado tipo III; nervio axilar", False, "Bado III es luxación lateral y el axilar está en el hombro."),
            ]),
            preg(3, "Una mujer de 45 años presenta fractura del tercio distal de la diáfisis radial con acortamiento radial de 7 mm y subluxación dorsal de la cabeza cubital. ¿Cuál es el manejo definitivo?", [
                ("Reducción abierta anatómica y placa del radio con valoración intraoperatoria de estabilidad de la radiocubital distal", True, "Es una lesión de Galeazzi ('fractura de necesidad'); requiere osteosíntesis anatómica del radio y verificar estabilidad DRUJ."),
                ("Reducción cerrada y yeso braquiopalmar durante seis semanas", False, "El manejo conservador en adultos fracasa en >90 % de las lesiones de Galeazzi."),
                ("Resección de la cabeza del cúbito en urgencias", False, "No es el tratamiento de una Galeazzi aguda."),
                ("Cabestrillo y movilización temprana sin inmovilizar", False, "Provocaría consolidación viciosa y subluxación crónica dolorosa."),
            ]),
            preg(4, "Un adulto tiene fractura de cabeza radial Mason tipo I sin bloqueo mecánico. ¿Cuál es la duración óptima de inmovilización antes de iniciar movimiento activo?", [
                ("Cabestrillo breve por 3 a 5 días y movilización activa inmediata según tolerancia", True, "El codo se vuelve rígido rápidamente; las Mason I requieren movilidad muy temprana."),
                ("Yeso braquiopalmar rígido durante 6 semanas", False, "Garantiza rigidez articular severa."),
                ("Fijación con placa bloqueada", False, "Las fracturas no desplazadas no requieren cirugía."),
                ("Resección artroscópica de la cabeza radial", False, "Totalmente injustificada en Mason I."),
            ]),
            preg(5, "Un paciente cae sobre la palma extendida con fractura conminuta de cabeza radial Mason tipo III y dolor agudo con inflamación en la muñeca cubital. ¿Qué estructura está lesionada además del codo?", [
                ("La membrana interósea y la articulación radiocubital distal (lesión de Essex-Lopresti)", True, "El dolor de muñeca en una fractura de cabeza radial obliga a descartar Essex-Lopresti."),
                ("El ligamento coracoclavicular", False, "Corresponde al hombro."),
                ("El tendón del bíceps distal únicamente", False, "No explica el dolor agudo en la DRUJ."),
                ("El túnel del carpo aislado", False, "No es el mecanismo clásico de inestabilidad longitudinal."),
            ]),
            preg(6, "¿Cuál es la ventaja principal de usar dos incisiones separadas al fijar una fractura de ambos huesos del antebrazo en adultos?", [
                ("Disminuye el riesgo de formar sinostosis radiocubital que bloquearía la pronosupinación", True, "Cruzar la membrana interósea por un solo abordaje aumenta el hematoma común y la formación de puentes óseos entre radio y cúbito."),
                ("Evita tener que lograr reducción anatómica", False, "La reducción anatómica sigue siendo obligatoria."),
                ("Permite usar únicamente agujas de Kirschner", False, "En adultos se requieren placas de compresión de 3.5 mm."),
                ("Elimina la necesidad de proteger el nervio interóseo posterior", False, "Siempre debe protegerse según el abordaje elegido."),
            ]),
            preg(7, "En una fractura transversa simple y desplazada de olécranon sin conminución ni luxación cubitohumeral (Mayo IIA), ¿qué principio mecánico explica el éxito de la banda de tensión?", [
                ("Convierte las fuerzas de tracción del tríceps durante la flexión del codo en compresión a través de la superficie articular", True, "El cerclaje posterior en ocho actúa como tirante dinámico sobre la cortical de tensión."),
                ("Inmoviliza rígidamente la pronosupinación del antebrazo", False, "No bloquea la pronosupinación."),
                ("Sustituye el ligamento colateral medial", False, "Actúa sobre el mecanismo extensor posterior."),
                ("Evita completamente cualquier irritación de piel sobre el olécranon", False, "De hecho, la prominencia del alambre es la complicación más común y a menudo requiere retiro posterior."),
            ]),
            preg(8, "Un paciente sufre golpe directo en el borde cubital del antebrazo al defenderse y presenta fractura aislada del tercio distal del cúbito con 20 % de desplazamiento y 5° de angulación, sin dolor en codo ni muñeca. ¿Cuál es el manejo recomendado?", [
                ("Manejo conservador con ortesis funcional o férula corta y seguimiento radiográfico", True, "Cumple los criterios de fractura de bastonazo (nightstick): desplazamiento <50 % y angulación <10° con articulaciones íntegras."),
                ("Osteosíntesis urgente con dos placas", False, "No está indicada cirugía primaria si cumple criterios conservadores."),
                ("Tracción esquelética del olécranon", False, "No tiene papel en una fractura aislada estable del cúbito."),
                ("Resección de la estiloides cubital", False, "Completamente improcedente."),
            ]),
        ],
        "caso": {
            "titulo": "Fractura 'aislada' del cúbito tras caída",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un técnico de 29 años llega con dolor en antebrazo proximal tras caer sobre la mano. La radiografía de antebrazo muestra fractura del tercio proximal del cúbito pero corta el codo. ¿Qué haces antes de decidir tratamiento?",
                    "opciones": [
                        {"t": "Solicitar radiografías dedicadas del codo y muñeca y trazar la línea radiocapitelar", "fb": "Nunca aceptes una placa cortada en el antebrazo: una fractura cubital proximal obliga a buscar luxación de la cabeza radial (Monteggia).", "ir": "n1", "ok": True},
                        {"t": "Colocar férula braquiopalmar porque el radio se ve intacto en la diáfisis", "fb": "Puedes pasar por alto una cabeza radial luxada y causar incapacidad permanente del codo.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "Confirmas luxación anterior de la cabeza radial (Monteggia Bado I). Antes de subirlo a quirófano, ¿qué déficit motor debes explorar específicamente?",
                    "opciones": [
                        {"t": "Extensión activa de los dedos y del pulgar (nervio interóseo posterior)", "fb": "Es el nervio más vulnerable en Monteggia y su déficit es puramente motor.", "ir": "fin", "ok": True},
                        {"t": "Solo sensibilidad en el meñique", "fb": "Esa exploración evalúa el cubital, no al interóseo posterior.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "La reducción anatómica y fijación del cúbito con placa restaura la longitud y reduce la cabeza radial; siempre se confirma la línea radiocapitelar bajo fluoroscopia.",
                },
            },
        },
        "guion": {
            "entrada": "El error más famoso del primer año en trauma de miembro superior es llamar 'aislada' a una fractura de cúbito o de radio sin mirar las dos articulaciones vecinas. Hoy vamos a ver el antebrazo como una sola unidad funcional para que nunca se te escape un Monteggia, un Galeazzi ni un Essex-Lopresti.",
            "puentes": [
                "Empecemos entendiendo por qué el antebrazo funciona como un anillo rígido y por qué una placa cortada es una trampa.",
                "Pasemos a la cabeza radial: cómo clasificarla con Mason y cómo comprobar un bloqueo mecánico real.",
                "Revisemos ahora el olécranon, donde la extensión activa del codo define el rumbo.",
                "Entremos de lleno en la lesión de Monteggia y la línea radiocapitelar que debes trazar en cada guardia.",
                "Bajemos hacia la muñeca para dominar la lesión de Galeazzi y entender por qué es una fractura de necesidad.",
                "Cerremos con la tríada de Essex-Lopresti, las fracturas de ambos huesos y la única excepción conservadora del cúbito.",
            ],
            "cierre": "Antes de firmar cualquier nota de trauma de antebrazo, haz tres comprobaciones: codo y muñeca completos en la radiografía, línea radiocapitelar centrada en el capitelum y muñeca sin dolor cuando haya fractura de cabeza radial.",
        },
    }

    # =========================================================================
    # TEMA 5.4: Fracturas de radio distal
    # =========================================================================
    t4 = {
        "esquema": 1,
        "slug": "superior-radio-distal",
        "titulo": "Fracturas de radio distal",
        "anio": "R1",
        "bloque": 5,
        "numero": 4,
        "minutos": 22,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "AAOS Clinical Practice Guideline: Management of Distal Radius Fractures", "anio": 2020, "url": "https://www.aaos.org/quality/quality-programs/upper-extremity-programs/distal-radius-fractures/"},
            {"nombre": "Lafontaine M et al. Stability assessment of distal radius fractures", "anio": 1989, "url": "https://pubmed.ncbi.nlm.nih.gov/2592089/"},
        ],
        "ilustracion": "En radio distal debes separar tres preguntas: qué geometría se perdió (altura, inclinación radial e inclinación palmar), qué riesgo existe de perder la reducción (criterios de Lafontaine) y qué demanda funcional tiene el paciente.",
        "preguntaInicial": "Lograste una reducción cerrada excelente de una fractura de radio distal en una mujer de 68 años con conminución dorsal y 25° de inclinación dorsal inicial: ¿por qué debes citarla a control radiográfico a la semana aunque el yeso se vea perfecto hoy?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Las fracturas de radio distal son las fracturas más frecuentes del miembro superior en urgencias, con distribución bimodal: alta energía en jóvenes y caídas de baja energía por fragilidad ósea en adultos mayores. Dominar sus parámetros radiográficos, su reducción en urgencias y los criterios de inestabilidad evita consolidaciones viciosas dolorosas y cirugías innecesarias.",
            "secciones": [
                {
                    "titulo": "Parámetros radiográficos normales que todo R1 debe medir",
                    "rotulos": ["Inclinación radial normal", "Altura radial y varianza cubital", "Inclinación palmar en la lateral", "Escalón intraarticular"],
                    "puntos": [
                        "En la radiografía posteroanterior de muñeca mide dos valores esenciales: la inclinación radial, que normalmente es de veintidós a veintitrés grados (rango diecinueve a veinticinco), y la altura radial desde la punta de la estiloides hasta la superficie cubital, que promedia once a doce milímetros.",
                        "Complementa esas medidas con la varianza cubital (relación de longitud entre las superficies articulares de radio y cúbito), normalmente neutra o ligeramente negativa. Un acortamiento radial que produce varianza cubital positiva mayor de tres a cinco milímetros sobrecarga el lado cubital del carpo y limita la rotación.",
                        "En la proyección lateral estricta, la carilla articular del radio apunta normalmente hacia palmar unos once grados (rango diez a doce grados). La pérdida de esa inclinación hacia dorsal —inclinación dorsal— es el hallazgo característico de la fractura de Colles en dorso de tenedor.",
                        "Por último, busca siempre escalones o separaciones en la superficie articular radiocarpiana o en la fosa sigmoidea: un escalón intraarticular mayor de dos milímetros en pacientes activos eleva significativamente el riesgo de artrosis postraumática radiocarpiana.",
                    ],
                    "figura": fig("sup-nb3-radio-distal", "Comparación en vista lateral de fracturas del radio distal: angulación y desplazamiento dorsal clásico (patrón Colles) frente a angulación y desplazamiento palmar (patrón Smith o Barton volar)."),
                    "ejercicio": {
                        "pregunta": "En la lateral postreducción de un paciente de 40 años observas 12° de inclinación dorsal residual y un escalón articular de 3 mm. ¿Cumple los criterios de reducción aceptable?",
                        "respuesta": "No. En un adulto activo se busca inclinación dorsal menor de 10° (idealmente neutra o palmar), acortamiento radial menor de 3 mm y escalón intraarticular menor de 2 mm.",
                    },
                },
                {
                    "titulo": "Patrones epónimos y clasificaciones (Frykman y AO/OTA)",
                    "rotulos": ["Colles, Smith, Barton y Chauffeur", "Clasificación de Frykman", "Clasificación AO/OTA (A, B, C)"],
                    "puntos": [
                        "Los epónimos describen rápidamente la dirección y mecánica de la fractura: Colles es extraarticular con angulación y desplazamiento dorsal; Smith ('Colles invertido') presenta angulación y desplazamiento volar; Barton es una fractura-luxación marginal articular volar o dorsal que arrastra al carpo; y Chauffeur o Hutchinson es una fractura oblicua de la estiloides radial que suele asociarse a lesión escafolunar.",
                        "La clasificación de Frykman utiliza ocho tipos basándose en dos variables simples: si el trazo invade la articulación radiocarpiana, si invade la articulación radiocubital distal y si coexiste fractura de la estiloides cubital (números impares sin estiloides cubital, pares con estiloides cubital). Aunque clásica en exámenes, no predice bien el desplazamiento ni el tipo de implante.",
                        "Para la toma de decisiones quirúrgicas modernas resulta mucho más útil la clasificación AO/OTA: tipo A extraarticular, tipo B articular parcial (incluye Barton volar, Barton dorsal y estiloides radial) y tipo C articular completa con disociación entre la superficie articular y la metáfisis.",
                    ],
                    "figura": fig("sup-nb3-radio-distal", "Diferencia biomecánica entre fracturas con desplazamiento dorsal y patrones volares inestables que requieren sostén palmar."),
                },
                {
                    "titulo": "Criterios de inestabilidad de Lafontaine: predecir el redesplazamiento",
                    "rotulos": ["Los cinco criterios clásicos de Lafontaine", "Por qué tres o más cambian tu vigilancia", "Separar clasificar de predecir estabilidad"],
                    "puntos": [
                        "Una fractura de radio distal puede quedar aparentemente bien reducida el día del accidente y colapsar en la segunda semana dentro del yeso. Lafontaine identificó cinco factores en la radiografía inicial que predicen pérdida secundaria de la reducción: angulación dorsal inicial mayor de veinte grados, conminución metafisaria dorsal, compromiso intraarticular radiocarpiano, fractura asociada del cúbito y edad mayor de sesenta años.",
                        "Cuando coinciden tres o más criterios de Lafontaine, la probabilidad de colapso secundario bajo tratamiento conservador supera cincuenta por ciento. En pacientes jóvenes o de alta demanda funcional, identificar esta inestabilidad desde el inicio orienta hacia fijación quirúrgica temprana en lugar de esperar el colapso.",
                        "Un error conceptual frecuente es mezclar tres decisiones distintas: primero clasificas el patrón anatómico, segundo evalúas si la reducción es estable o inestable y tercero ponderas la edad fisiológica y la demanda funcional del paciente antes de proponer cirugía.",
                    ],
                },
                {
                    "titulo": "Reducción cerrada con bloqueo de hematoma y moldeo en tres puntos",
                    "rotulos": ["Bloqueo anestésico del foco", "Maniobra de tracción, desimpactación y flexión controlada", "Reglas de seguridad del yeso o férula"],
                    "puntos": [
                        "En urgencias, el bloqueo del hematoma fracturario —infiltrando lidocaína al uno o dos por ciento en el foco dorsal bajo antisepsia estricta tras aspirar sangre oscura— ofrece excelente analgesia en diez minutos sin los riesgos de sedación profunda. Confirma siempre el examen del nervio mediano antes de inyectar.",
                        "La maniobra de reducción aplica primero tracción longitudinal sostenida (idealmente con dedales chinos durante cinco minutos para vencer el espasmo), luego exagera brevemente la deformidad dorsal para desimpactar la cortical, y finalmente desliza el fragmento distal hacia palmar y cubital sin forzar flexión extrema de la muñeca.",
                        "Coloca una férula en pinza de azúcar o antebraquipalmar bien almohadillada con moldeo en tres puntos, dejando completamente libres las articulaciones metacarpofalángicas para que el paciente cierre el puño desde el primer día. Nunca inmovilices la muñeca en flexión palmar y desviación cubital extremas (posición de Cotton-Loder) porque dispara la presión dentro del túnel del carpo y produce neuropatía mediana aguda.",
                    ],
                },
                {
                    "titulo": "Umbrales quirúrgicos y papel de la edad según guías AAOS",
                    "rotulos": ["Criterios radiográficos de reducción aceptable", "Evidencia AAOS en mayores de sesenta y cinco años", "Placa volar bloqueada frente a agujas percutáneas"],
                    "puntos": [
                        "Las guías AAOS señalan como parámetros de reducción postreducción que orientan hacia cirugía en pacientes no geriátricos: acortamiento radial mayor de tres milímetros, inclinación dorsal mayor de diez grados o escalón intraarticular mayor de dos milímetros. Además, las fracturas articulares parciales de cizallamiento (Barton volar o dorsal) y las bilaterales o expuestas casi siempre requieren fijación interna.",
                        "En adultos mayores de sesenta y cinco años con baja demanda funcional, ensayos aleatorizados de alta calidad demuestran que una deformidad radiográfica moderada tolerada con manejo conservador ofrece resultados clínicos y de calidad de vida equivalentes a la cirugía al año, evitando complicaciones quirúrgicas. La cirugía en mayores se individualiza para pacientes muy activos, inestabilidad grave o compresión nerviosa.",
                        "Cuando se decide operar, la placa volar bloqueada de ángulo fijo mediante abordaje de Henry modificado es el método predominante: ofrece soporte subcondral rígido y permite movilización temprana de la muñeca. Las agujas de Kirschner percutáneas conservan utilidad en fracturas extraarticulares simples con buena calidad ósea y sin conminución dorsal extensa.",
                    ],
                    "ejercicio": {
                        "pregunta": "Una mujer de 78 años, independiente en actividades básicas en casa, sufre fractura extraarticular de radio distal; tras reducción cerrada queda con 12° de inclinación dorsal y 3 mm de acortamiento, sin compresión del nervio mediano. ¿Cuál es el enfoque más respaldado por las guías AAOS?",
                        "respuesta": "Manejo conservador con seguimiento clínico-radiográfico y rehabilitación temprana de dedos: en mayores de 65 años de baja demanda, la cirugía por desviaciones radiográficas leves no mejora los desenlaces funcionales frente al yeso.",
                    },
                },
                {
                    "titulo": "Complicaciones críticas: túnel del carpo agudo, rotura del EPL y SDRC",
                    "rotulos": ["Síndrome del túnel del carpo agudo", "Rotura tardía del extensor largo del pulgar", "Irritación tendinosa por placa y síndrome doloroso regional complejo"],
                    "puntos": [
                        "El síndrome del túnel del carpo agudo por hematoma y desplazamiento volar es una urgencia real: si aparecen parestesias progresivas en pulgar, índice y medio que no ceden al abrir el vendaje y neutralizar la muñeca, requiere liberación quirúrgica urgente del túnel del carpo junto con fijación de la fractura.",
                        "Una complicación clásica entre cuatro y ocho semanas después de fracturas mínimamente desplazadas tratadas con yeso es la rotura espontánea del tendón extensor largo del pulgar (EPL) por isquemia y roce en el tubérculo de Lister. El paciente refiere imposibilidad súbita para elevar el pulgar y suele requerir transferencia del extensor propio del índice.",
                        "En pacientes operados con placa volar, colocar la placa distal a la línea divisoria de aguas (watershed line) irrita y puede romper el flexor largo del pulgar, mientras tornillos dorsales demasiado largos rompen tendones extensores. Finalmente, la movilización digital inmediata y la analgesia adecuada reducen el riesgo de síndrome doloroso regional complejo (distrofia simpática refleja).",
                    ],
                },
            ],
            "perlas": [
                "Recuerda las cifras normales de radio distal: inclinación radial 22°, altura radial 11–12 mm e inclinación palmar 11°.",
                "Tres o más criterios de Lafontaine (dorsal >20°, conminución dorsal, intraarticular, cúbito asociado, edad >60) alertan de alto riesgo de colapso en el yeso: cita a control en 7–10 días.",
                "Jamás inmovilices una muñeca en flexión palmar extrema (Cotton-Loder) y libera siempre las metacarpofalángicas para mover los dedos desde el día uno.",
                "En mayores de 65 años de baja demanda, trata al paciente y su función, no solo la radiografía.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuáles son los valores normales de inclinación radial, altura radial e inclinación palmar?", "Inclinación radial ~22–23°, altura radial ~11–12 mm, inclinación palmar ~11°."),
            card(2, "¿Qué distingue a una fractura de Colles de una de Smith?", "Colles tiene angulación/desplazamiento dorsal ('dorso de tenedor'); Smith tiene angulación/desplazamiento palmar."),
            card(3, "¿Qué es una fractura de Barton?", "Fractura-luxación marginal intraarticular (volar o dorsal) del radio distal donde el carpo se subluxa junto con el fragmento; casi siempre quirúrgica."),
            card(4, "¿Cuáles son los 5 criterios de inestabilidad de Lafontaine?", "Angulación dorsal >20°, conminución dorsal, compromiso intraarticular, fractura cubital asociada y edad >60 años."),
            card(5, "¿Qué criterios radiográficos postreducción sugieren cirugía en adultos jóvenes según AAOS?", "Acortamiento radial >3 mm, inclinación dorsal >10° o escalón intraarticular >2 mm."),
            card(6, "¿Por qué debe evitarse la inmovilización en posición de Cotton-Loder (flexión palmar extrema)?", "Aumenta drásticamente la presión en el túnel del carpo y precipita compresión aguda del nervio mediano."),
            card(7, "¿Qué dice la evidencia AAOS sobre mayores de 65 años con radio distal de baja demanda?", "La fijación quirúrgica no mejora de forma consistente los resultados funcionales respecto al manejo conservador bien seguido."),
            card(8, "¿Qué articulaciones deben quedar completamente libres en una férula o yeso de radio distal?", "Las articulaciones metacarpofalángicas (MF) y el pulgar distal para prevenir rigidez digital."),
            card(9, "¿Qué tendón se rompe con mayor frecuencia semanas después de una fractura no desplazada de radio distal?", "El extensor largo del pulgar (EPL) por isquemia y fricción en el tubérculo de Lister."),
            card(10, "¿Qué estructura anatómica delimita el límite distal seguro de una placa volar en radio distal?", "La línea divisoria de aguas (watershed line); rebasarla arriesga rotura del flexor largo del pulgar (FPL)."),
            card(11, "¿Cuándo debe hacerse el primer control radiográfico tras reducción cerrada de radio distal?", "A los 7 a 10 días para detectar a tiempo pérdida secundaria de la reducción."),
            card(12, "¿Cuál es la conducta ante parestesias progresivas del nervio mediano tras fractura de radio distal que no ceden al abrir la férula?", "Descompresión quirúrgica urgente del túnel del carpo y estabilización de la fractura."),
        ],
        "preguntas": [
            preg(1, "¿Cuáles son los parámetros radiográficos anatómicos normales del radio distal en un adulto sano?", [
                ("Inclinación radial ~22°, altura radial ~11–12 mm e inclinación palmar ~11°", True, "Son las tres referencias clave para juzgar cualquier reducción de muñeca."),
                ("Inclinación radial 5°, altura radial 25 mm e inclinación dorsal 15°", False, "Esos valores reflejan deformidad severa, no anatomía normal."),
                ("Inclinación radial 45°, altura radial 3 mm e inclinación palmar 0°", False, "No corresponden a la geometría fisiológica."),
                ("Inclinación radial 10°, altura radial 20 mm e inclinación dorsal 10°", False, "La carilla normal siempre apunta hacia palmar, no hacia dorsal."),
            ]),
            preg(2, "Un adulto de 52 años presenta fractura de radio distal con 24° de inclinación dorsal inicial, conminución dorsal extensa y trazo intraarticular radiocarpiano. ¿Qué implica la presencia de estos hallazgos según Lafontaine?", [
                ("Alto riesgo de redesplazamiento secundario dentro del yeso (tres o más criterios de inestabilidad)", True, "Con ≥3 criterios de Lafontaine la pérdida de reducción es muy frecuente; en un adulto activo orienta a fijación quirúrgica o seguimiento estricto."),
                ("Garantiza consolidación estable con férula corta sin controles", False, "Al contrario, predice colapso secundario."),
                ("Contraindica el uso de placa volar bloqueada", False, "La placa volar bloqueada es precisamente el implante estándar en fracturas inestables."),
                ("Indica que la fractura es exclusivamente de la estiloides cubital", False, "Los criterios evalúan la inestabilidad del radio distal."),
            ]),
            preg(3, "Tras reducir en urgencias una fractura de Colles, el residente inmoviliza la muñeca en flexión palmar de 45° y desviación cubital forzada. Horas después el paciente refiere adormecimiento intenso en pulgar, índice y dedo medio. ¿Cuál es la causa y la acción inmediata?", [
                ("Compresión aguda del nervio mediano por posición de Cotton-Loder; abrir el vendaje y recolocar la muñeca en posición neutra de inmediato", True, "La flexión extrema eleva la presión en el túnel del carpo; si los síntomas no revierten rápidamente tras liberar y neutralizar, requiere descompresión quirúrgica."),
                ("Compresión del nervio cubital; dar analgésico oral y citar en una semana", False, "Pulgar, índice y medio corresponden al territorio del nervio mediano."),
                ("Efecto normal del bloqueo del hematoma que dura 48 horas", False, "La lidocaína del bloqueo dura 1–2 horas, nunca empeora progresivamente."),
                ("Rotura aguda del tendón extensor largo del pulgar", False, "La rotura del EPL es tardía y produce pérdida motora, no parestesias medianas."),
            ]),
            preg(4, "Seis semanas después de una fractura de radio distal mínimamente desplazada tratada con yeso, un paciente nota súbitamente que no puede levantar el pulgar del plano de la mesa. ¿Cuál es el diagnóstico más probable?", [
                ("Rotura tardía del tendón extensor largo del pulgar (EPL) en el tubérculo de Lister", True, "Es una complicación clásica por compromiso vascular y desgaste mecánico en el tercer compartimento dorsal."),
                ("Compresión del nervio interóseo anterior", False, "El interóseo anterior afecta la flexión de la IF del pulgar y la IFD del índice."),
                ("Síndrome compartimental agudo", False, "No se presenta de forma indolora a las seis semanas."),
                ("Luxación de la articulación radiocubital distal", False, "Afecta la pronosupinación, no la extensión aislada del pulgar."),
            ]),
            preg(5, "Un joven de 27 años cae en bicicleta y presenta fractura marginal volar del radio distal con subluxación palmar de todo el carpo (Barton volar). ¿Cuál es el tratamiento de elección?", [
                ("Reducción abierta y placa volar de soporte (contrafuerte)", True, "Las fracturas de cizallamiento marginal tipo Barton son intrínsecamente inestables y requieren soporte volar anatómico."),
                ("Yeso antebraquipalmar en extensión por seis semanas", False, "El carpo se reluxa sistemáticamente sin placa de contrafuerte."),
                ("Cabestrillo y movilización inmediata", False, "Causaría luxación crónica e incapacidad severa."),
                ("Resección de la primera fila del carpo", False, "Es un procedimiento de salvamento tardío, no tratamiento agudo."),
            ]),
            preg(6, "Durante una osteosíntesis con placa volar de radio distal, ¿qué complicación específica se asocia con colocar la placa demasiado distal sobrepasando la línea divisoria de aguas (watershed line)?", [
                ("Irritación y rotura tardía del tendón flexor largo del pulgar (FPL)", True, "El FPL discurre directamente sobre la prominencia volar distal del radio y se desgasta contra placas mal posicionadas."),
                ("Rotura del nervio radial en el codo", False, "No guarda relación anatómica."),
                ("Seudoartrosis del escafoides", False, "No depende del borde distal de la placa."),
                ("Fractura del olécranon", False, "Es una estructura proximal del codo."),
            ]),
            preg(7, "¿Cuál de estos hallazgos en un adulto de 38 años tras reducción cerrada de radio distal indica tratamiento quirúrgico según las guías AAOS?", [
                ("Escalón articular radiocarpiano de 3 mm y acortamiento radial de 5 mm", True, "Supera ambos umbrales (>2 mm de escalón articular y >3 mm de acortamiento radial)."),
                ("Inclinación palmar de 8° y altura radial de 11 mm", False, "Son valores prácticamente anatómicos."),
                ("Varianza cubital neutra con inclinación radial de 21°", False, "Es una reducción excelente."),
                ("Trazo extraarticular sin desplazamiento con estiloides cubital intacta", False, "Se trata con yeso o férula."),
            ]),
            preg(8, "En un paciente con fractura de radio distal tratada conservadoramente, ¿qué instrucción diaria es la más efectiva para prevenir rigidez y síndrome doloroso regional complejo?", [
                ("Elevación de la extremidad y movilización activa completa de los dedos, pulgar, codo y hombro desde el primer día", True, "Mantener las MF libres y mover activamente los dedos controla el edema y previene adherencias y SDRC."),
                ("Mantener la mano colgando en reposo absoluto sin mover los dedos", False, "Favorece edema masivo, rigidez y distrofia refleja."),
                ("Vendar los dedos juntos a la férula para mayor estabilidad", False, "Error técnico grave que genera rigidez digital."),
                ("Aplicar calor intenso directo sobre el yeso húmedo", False, "Aumenta el edema y puede provocar quemaduras."),
            ]),
        ],
        "caso": {
            "titulo": "Muñeca en dorso de tenedor en urgencias",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Una arquitecta activa de 54 años cae sobre la palma extendida. La radiografía muestra fractura de radio distal con 26° de inclinación dorsal, conminución dorsal y trazo intraarticular. ¿Cuál es el primer paso en urgencias?",
                    "opciones": [
                        {"t": "Explorar el nervio mediano y perfusión, realizar bloqueo de hematoma, reducir e inmovilizar en posición neutra con MF libres", "fb": "Aun cuando probablemente requerirá cirugía por inestabilidad (Lafontaine), toda deformidad importante se reduce e inmoviliza en urgencias protegiendo el túnel del carpo.", "ir": "n1", "ok": True},
                        {"t": "Inmovilizar en flexión palmar de 50° para que no se mueva hasta la cirugía", "fb": "La flexión extrema dispara la presión del túnel del carpo y puede causar parálisis aguda del mediano.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "En el control radiográfico persiste escalón articular de 3 mm y acortamiento radial de 4 mm. Dada su demanda funcional y criterios de inestabilidad, ¿qué plan propones?",
                    "opciones": [
                        {"t": "Osteosíntesis programada con placa volar bloqueada respetando la línea watershed", "fb": "Restaura la congruencia articular (<2 mm), la altura radial y permite rehabilitación precoz.", "ir": "fin", "ok": True},
                        {"t": "Mantener el yeso seis semanas sin más controles", "fb": "En una paciente activa de 54 años con escalón de 3 mm y conminución dorsal, el riesgo de colapso y artrosis sintomática es alto.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "La combinación de reducción segura en urgencias, medición objetiva de parámetros y selección correcta entre yeso y placa volar protege la función de la muñeca.",
                },
            },
        },
        "guion": {
            "entrada": "La fractura de radio distal es probablemente el procedimiento que más veces vas a reducir en tu primer año. Pero reducir bien en urgencias es solo la mitad del trabajo: hoy vamos a separar claramente cómo medir la radiografía, cómo predecir si se va a colapsar con Lafontaine y cuándo operar según la edad y demanda del paciente.",
            "puentes": [
                "Empecemos por las tres medidas normales que debes saber de memoria frente al negatoscopio.",
                "Ordenemos los epónimos clásicos y cómo la clasificación AO guía mucho mejor la cirugía que Frykman.",
                "Ahora aprendamos a predecir el futuro de un yeso con los cinco criterios de Lafontaine.",
                "Pasemos a la práctica de urgencias: bloqueo del hematoma, reducción suave y reglas de seguridad del yeso.",
                "Revisemos cuándo operar y qué nos enseñan las guías AAOS sobre los adultos mayores de sesenta y cinco años.",
                "Cerremos repasando las tres complicaciones que nunca debes pasar por alto: túnel del carpo agudo, rotura del extensor largo del pulgar y rigidez.",
            ],
            "cierre": "Recuerda la regla de oro del radio distal: mide inclinación radial, altura e inclinación palmar; evita siempre la flexión extrema del yeso; libera las metacarpofalángicas y cita a control en una semana.",
        },
    }

    # =========================================================================
    # TEMA 5.5: Trauma básico de mano y muñeca (Escafoides, metacarpianos, falanges, tendones)
    # =========================================================================
    t5 = {
        "esquema": 1,
        "slug": "superior-mano-muneca",
        "titulo": "Trauma básico de mano y muñeca",
        "anio": "R1",
        "bloque": 5,
        "numero": 5,
        "minutos": 22,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "NICE Guideline NG38: Fractures (non-complex) — Suspected Scaphoid Fractures", "anio": 2016, "url": "https://www.nice.org.uk/guidance/ng38"},
            {"nombre": "AO Surgery Reference — Hand: Metacarpals and Phalanges", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/hand"},
        ],
        "ilustracion": "En la mano, pequeños errores de diagnóstico o rotación tienen consecuencias funcionales enormes: sospecha siempre escafoides aunque la primera placa sea normal, comprueba la malrotación en flexión y coloca férulas en posición intrínseca plus.",
        "preguntaInicial": "Un joven cae sobre la mano, tiene dolor intenso en la tabaquera anatómica y la radiografía inicial parece completamente normal: ¿puedes darle alta como esguince simple de muñeca?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "La mano es un órgano de precisión donde un escafoides perdido deriva en artrosis carpiana, una rotación de cinco grados en un metacarpiano cruza los dedos al cerrar el puño y una férula mal moldeada deja rigidez irreversible en semanas. Este tema reúne los cinco pilares que todo R1 debe dominar en urgencias de mano.",
            "secciones": [
                {
                    "titulo": "Fractura de escafoides: irrigación retrógrada y el diagnóstico oculto",
                    "rotulos": ["Por qué el polo proximal sufre necrosis", "Tres signos clínicos clave en urgencias", "Conducta ante radiografía inicial normal"],
                    "puntos": [
                        "El escafoides es el hueso del carpo que se fractura con mayor frecuencia y cerca de ochenta por ciento de su superficie está cubierta por cartílago articular. Su aporte vascular principal ingresa distalmente a través de la rama carpiana dorsal de la arteria radial y fluye de forma retrógrada hacia el polo proximal; por eso las fracturas del polo proximal presentan tasas muy altas de necrosis avascular y seudoartrosis.",
                        "En urgencias busca tres signos complementarios: dolor a la palpación en el fondo de la tabaquera anatómica, dolor en el tubérculo volar del escafoides y dolor al aplicar compresión axial a través del primer metacarpiano. Cuando los tres son positivos, la sospecha clínica es muy alta incluso sin trazo visible.",
                        "Hasta veinte por ciento de las fracturas no desplazadas de escafoides son invisibles en las radiografías iniciales, incluso solicitando una serie dedicada de cuatro vistas (PA, lateral, oblicua y PA en desviación cubital). Jamás des de alta como esguince simple: inmoviliza con férula antebraquipalmar (las guías recientes muestran que incluir el pulgar no siempre es obligatorio, aunque la férula corta de pulgar sigue siendo segura) y solicita resonancia magnética temprana o reevaluación con nuevas radiografías en diez a catorce días.",
                    ],
                    "figura": fig("sup-nb3-escafoides", "Vista dorsal del carpo destacando una fractura de cintura de escafoides y el flujo arterial retrógrado desde la rama carpiana dorsal de la arteria radial hacia el vulnerable polo proximal."),
                    "ejercicio": {
                        "pregunta": "Un paciente de 22 años cae jugando baloncesto y presenta dolor en la tabaquera anatómica y en la compresión axial del pulgar, pero la serie de escafoides del día uno es normal. ¿Cuál es la conducta segura?",
                        "respuesta": "Tratar como fractura oculta de escafoides: inmovilizar la muñeca y solicitar resonancia magnética precoz (estándar de oro para confirmar o descartar de inmediato) o repetir examen y serie radiográfica a los 10–14 días.",
                    },
                },
                {
                    "titulo": "Manejo del escafoides según localización y desplazamiento",
                    "rotulos": ["Cintura no desplazada frente a desplazada", "Polo proximal: indicación quirúrgica habitual", "Complicación tardía: muñeca SNAC"],
                    "puntos": [
                        "Las fracturas de cintura de escafoides estrictamente no desplazadas (menor de un milímetro de separación y sin angulación en joroba o humpback) consolidan en más de noventa por ciento de los casos con inmovilización por ocho a doce semanas, aunque la fijación percutánea con tornillo canulado sin cabeza acelera el retorno laboral y deportivo en adultos activos.",
                        "Las fracturas desplazadas más de un milímetro, con deformidad en joroba, inestabilidad carpiana o las localizadas en el polo proximal requieren fijación quirúrgica con tornillo de compresión sin cabeza por su alto riesgo de seudoartrosis y necrosis avascular.",
                        "Cuando una fractura de escafoides no se diagnostica o no consolida, el carpo sufre colapso progresivo y artrosis degenerativa conocida como muñeca SNAC (scaphoid nonunion advanced collapse), que inicia en la estiloides radial y avanza hacia el mediocarpo, incapacitando a un paciente joven de por vida.",
                    ],
                    "figura": fig("sup-nb3-escafoides", "Localización del trazo en la cintura y polo proximal del escafoides y su relación directa con la vascularización retrógrada."),
                },
                {
                    "titulo": "Metacarpianos, fractura del boxeador y regla de tolerancia angular",
                    "rotulos": ["Tolerancia creciente del segundo al quinto metacarpiano", "Mordida de pelea (fight bite): trampa infecciosa", "Malrotación: tolerancia cero"],
                    "puntos": [
                        "En las fracturas del cuello del quinto metacarpiano ('fractura del boxeador'), la cabeza se angula hacia palmar por acción de los músculos intrínsecos. La tolerancia de angulación palmar aumenta de radial a cubital gracias a la movilidad compensatoria de las articulaciones carpometacarpianas: aproximadamente diez grados en el segundo, veinte en el tercero, treinta en el cuarto y hasta cuarenta a cincuenta grados en el quinto metacarpiano.",
                        "Siempre que atiendas una herida puntiforme sobre los nudillos tras un puñetazo, asume que golpeó un diente humano ('fight bite') con penetración articular hasta demostrar lo contrario. Nunca cierres primariamente esa herida en urgencias: requiere lavado quirúrgico, exploración articular y cobertura antibiótica contra flora oral polimicrobiana incluyendo Eikenella corrodens (amoxicilina-clavulanato).",
                        "A diferencia de la angulación palmar, la malrotación tiene tolerancia CERO en cualquier metacarpiano o falange. Para detectarla, pide al paciente semiflexionar activamente todos los dedos: todas las puntas deben converger hacia el tubérculo del escafoides y los planos ungueales deben verse paralelos; incluso cinco grados de rotación en un metacarpiano produce cabalgamiento digital al cerrar el puño.",
                    ],
                    "figura": fig("sup-nb3-boxeador", "Vista lateral del quinto metacarpiano con fractura del cuello (fractura del boxeador) y angulación palmar característica de la cabeza metacarpiana."),
                    "ejercicio": {
                        "pregunta": "Un paciente sufre fractura del cuello del quinto metacarpiano con 35° de angulación palmar, sin pseudogarra ni cabalgamiento digital al flexionar los dedos, y piel intacta. ¿Requiere cirugía?",
                        "respuesta": "No. Hasta 40–50° de angulación palmar en el cuello del quinto metacarpiano sin malrotación ni pseudogarra se manejan conservadoramente con férula cubital en posición intrínseca plus y movilización precoz.",
                    },
                },
                {
                    "titulo": "Falanges, dedo en martillo y posición segura intrínseca plus",
                    "rotulos": ["Fracturas de falanges y base del pulgar (Bennett/Rolando)", "Dedo en martillo (mallet finger)", "Férula en posición intrínseca plus (Edinburgo)"],
                    "puntos": [
                        "Las fracturas de falanges estables y sin malrotación suelen manejarse con sindactilia elástica (buddy taping) al dedo vecino y movilización activa inmediata para evitar adherencias tendinosas. En la base del primer metacarpiano, la fractura-luxación intraarticular de Bennett (dos fragmentos) y la conminuta de Rolando se desplazan por tracción del abductor largo del pulgar y casi siempre requieren reducción y fijación quirúrgica.",
                        "El dedo en martillo (mallet finger) es la avulsión del tendón extensor terminal en la base de la falange distal con caída de la interfalángica distal. Cuando es tendinoso puro o con fragmento óseo sin subluxación articular, se trata con férula continua de extensión solo de la interfalángica distal (dejando libre la interfalángica proximal) durante seis a ocho semanas ininterrumpidas: si el dedo cae un solo segundo al asearse, el reloj de seis semanas vuelve a cero.",
                        "Siempre que inmovilices una mano con férula, utiliza la posición segura intrínseca plus (posición de Edinburgo): muñeca en extensión de veinte a treinta grados, articulaciones metacarpofalángicas flexionadas a setenta a noventa grados (para tensar al máximo los ligamentos colaterales excéntricos) e interfalángicas completamente extendidas a cero grados (para evitar contractura de la placa volar).",
                    ],
                },
                {
                    "titulo": "Lesiones tendinosas de la mano y zonas flexoras",
                    "rotulos": ["Efecto tenodesis y cascada digital", "Zona dos flexora y poleas A2 y A4", "Principios de manejo inicial en urgencias"],
                    "puntos": [
                        "Toda herida palmar o dorsal de la mano exige exploración sistemática de cada tendón y de la discriminación sensitiva de dos puntos en ambos bordes radial y cubital de cada dedo antes de aplicar anestesia local. Comprueba la cascada digital en reposo, el efecto tenodesis, la flexión aislada de la interfalángica proximal (flexor superficial) y de la interfalángica distal (flexor profundo).",
                        "En la cara palmar, la zona dos (desde el pliegue palmar distal hasta la inserción del flexor superficial en la falange media) se conoce históricamente como 'tierra de nadie' porque ambos tendones flexores corren apretados dentro de la vaina fibrosa. Las poleas anulares A2 (falange proximal) y A4 (falange media) son biomecánicamente indispensables para evitar el efecto en cuerda de arco (bowstringing) y deben preservarse o reconstruirse siempre.",
                        "En urgencias, las lesiones completas de tendones flexores no se reparan apresuradamente en un cubículo sin magnificación: se lava la herida, se descarta cuerpo extraño con radiografía, se actualiza tétanos, se aplica cobertura antibiótica si procede, se cierra o afronta la piel de forma limpia y se inmoviliza en bloqueo dorsal con muñeca y metacarpofalángicas en flexión suave para reparación especializada temprana (idealmente dentro de siete a catorce días).",
                    ],
                    "figura": fig("sup-nb3-flexores-mano", "Anatomía palmar del sistema flexor digital en zona dos: tendón flexor profundo atravesando el quiasma del flexor superficial dentro de la vaina digital guiada por las poleas anulares A2 y A4."),
                },
            ],
            "perlas": [
                "Dolor en tabaquera anatómica con radiografía inicial normal = inmoviliza y haz RM precoz o repite Rx en 10–14 días; jamás lo des de alta como esguince simple.",
                "En metacarpianos y falanges la malrotación tiene tolerancia CERO: revisa siempre que los dedos converjan al escafoides al semiflexionar.",
                "Toda herida sobre un nudillo tras un golpe es mordida humana (fight bite) hasta probar lo contrario: no la cierres en urgencias y cubre Eikenella corrodens.",
                "Inmoviliza la mano siempre en posición intrínseca plus: muñeca 20–30° extensión, MF 70–90° flexión e IF en 0° extensión.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cómo es la irrigación principal del escafoides y qué consecuencia clínica tiene?", "Retrógrada de distal a proximal por la rama carpiana dorsal de la arteria radial; expone al polo proximal a necrosis avascular y seudoartrosis."),
            card(2, "¿Qué conducta corresponde ante dolor en tabaquera anatómica con radiografía inicial normal?", "Inmovilizar como fractura oculta y realizar RM temprana o repetir examen y radiografías en 10–14 días."),
            card(3, "¿Qué significa muñeca SNAC?", "Colapso avanzado por seudoartrosis de escafoides (scaphoid nonunion advanced collapse), artrosis progresiva tras fractura no consolidada."),
            card(4, "¿Qué angulación palmar se tolera en el cuello del quinto metacarpiano (boxeador) sin malrotación?", "Hasta 40–50° gracias a la movilidad compensatoria de la articulación carpometacarpiana del quinto dedo."),
            card(5, "¿Cómo se detecta clínicamente la malrotación de un metacarpiano o falange?", "Pidiendo semiflexión activa de los dedos: deben converger hacia el tubérculo del escafoides sin cabalgarse ni rotar los planos ungueales."),
            card(6, "¿Qué patógeno clásico debes cubrir en una herida por puñetazo en nudillo (fight bite) y qué está prohibido hacer?", "Cubrir flora oral incluyendo Eikenella corrodens (amoxicilina-clavulanato); está prohibido cerrar primariamente la herida sin lavado quirúrgico."),
            card(7, "¿Qué es la fractura de Bennett y qué músculo la desplaza?", "Fractura-luxación intraarticular en dos fragmentos de la base del primer metacarpiano desplazada por el abductor largo del pulgar."),
            card(8, "¿Cómo se trata un dedo en martillo (mallet finger) tendinoso puro?", "Férula de extensión continua únicamente de la interfalángica distal (IFP libre) durante 6–8 semanas sin permitir una sola flexión."),
            card(9, "¿Cuáles son los ángulos exactos de la posición segura intrínseca plus (Edinburgo)?", "Muñeca en 20–30° de extensión, MF en 70–90° de flexión e IF en 0° de extensión completa."),
            card(10, "¿Por qué las articulaciones metacarpofalángicas se inmovilizan flexionadas a 70–90° en posición segura?", "Porque por su anatomía en leva los ligamentos colaterales están en máxima tensión en flexión, evitando su acortamiento y rigidez en extensión."),
            card(11, "¿Cuáles son las dos poleas anulares más críticas para prevenir el efecto cuerda de arco (bowstringing) en los flexores?", "Las poleas A2 (sobre falange proximal) y A4 (sobre falange media)."),
            card(12, "¿Cómo se explora de forma aislada el flexor superficial frente al flexor profundo de un dedo?", "FDS: mantener los demás dedos extendidos y flexionar la IFP; FDP: bloquear la IFP en extensión y flexionar la IFD."),
        ],
        "preguntas": [
            preg(1, "Un estudiante de 21 años cae sobre la palma extendida. Tiene dolor focal en la tabaquera anatómica y dolor a la compresión axial del pulgar, pero las cuatro proyecciones iniciales de escafoides no muestran fractura. ¿Cuál es la conducta correcta?", [
                ("Inmovilizar la muñeca y solicitar resonancia magnética precoz o reevaluación con nuevas placas a los 10–14 días", True, "Hasta 20 % de las fracturas de escafoides son radiográficamente ocultas al inicio; tratarla como esguince arriesga seudoartrosis y muñeca SNAC."),
                ("Dar de alta con vendaje elástico y analgésicos sin seguimiento", False, "Es la causa clásica de fracturas de escafoides perdidas."),
                ("Programar cirugía exploratoria abierta al día siguiente sin imagen", False, "La RM o TC confirman el diagnóstico sin cirugía innecesaria."),
                ("Aplicar infiltración con corticoide en la tabaquera anatómica", False, "Completamente contraindicado."),
            ]),
            preg(2, "¿Por qué las fracturas del polo proximal del escafoides tienen un riesgo tan elevado de necrosis avascular y seudoartrosis?", [
                ("Porque la irrigación principal entra por el polo distal y fluye de forma retrógrada hacia el polo proximal", True, "Un trazo proximal deja al segmento aislado de su aporte vascular."),
                ("Porque el polo proximal carece completamente de hueso trabecular", False, "El problema es vascular, no ausencia de trabéculas."),
                ("Porque el músculo braquiorradial se inserta directamente en el polo proximal", False, "El braquiorradial se inserta en la estiloides radial."),
                ("Porque siempre son fracturas expuestas", False, "Casi todas son cerradas."),
            ]),
            preg(3, "Un paciente de 24 años llega con una herida de 6 mm sobre la tercera articulación metacarpofalángica tras golpear la boca de otra persona. ¿Cuál es la conducta correcta en urgencias?", [
                ("No cerrar la herida primariamente; solicitar radiografía, iniciar amoxicilina-clavulanato y coordinar lavado quirúrgico y exploración articular", True, "Es un 'fight bite' contaminado con flora oral polimicrobiana incluyendo Eikenella corrodens y alto riesgo de artritis séptica."),
                ("Suturar la herida herméticamente con nylon y dar cefalexina oral", False, "Cerrar una mordida humana encierra la infección y cefalexina no cubre Eikenella."),
                ("Colocar solo vendaje compresivo porque la herida es pequeña", False, "El tamaño pequeño no descarta perforación capsular."),
                ("Esperar 72 horas a ver si aparece pus antes de iniciar antibióticos", False, "Retrasar lavado y antibióticos destruye el cartílago articular."),
            ]),
            preg(4, "Un varón sufre fractura diafisaria oblicua del cuarto metacarpiano con solo 15° de angulación palmar, pero al semiflexionar los dedos el anular se monta sobre el dedo medio. ¿Cuál es la indicación terapéutica?", [
                ("Reducción y estabilización quirúrgica porque existe malrotación", True, "La tolerancia a la malrotación en metacarpianos y falanges es cero; causa cabalgamiento incapacitante."),
                ("Férula simple porque 15° está por debajo de 30°", False, "La tolerancia angular nunca compensa una deformidad rotacional."),
                ("Sindactilia por una semana y alta definitiva", False, "El cabalgamiento activo requiere corrección rotacional exacta."),
                ("Observación sin férula", False, "Consolidaría con entrecruzamiento permanente de los dedos."),
            ]),
            preg(5, "Al confeccionar una férula de mano en posición intrínseca plus (Edinburgo), ¿qué ángulos debes dar a la muñeca, a las metacarpofalángicas y a las interfalángicas?", [
                ("Muñeca en 20–30° de extensión, MF en 70–90° de flexión e IF en 0° de extensión", True, "Mantiene tensos los ligamentos colaterales MF y extendida la placa volar IF."),
                ("Muñeca en 30° de flexión, MF en 0° de extensión e IF en 90° de flexión", False, "Esa es la posición intrínseca minus (en garra), que produce la peor rigidez posible."),
                ("Todas las articulaciones completamente rectas a 0°", False, "Las MF en extensión acortan sus ligamentos colaterales y pierden flexión."),
                ("Muñeca neutra y dedos empuñados a 90° en todas las articulaciones", False, "Causa contractura en flexión de las interfalángicas."),
            ]),
            preg(6, "Un paciente sufre lesión en dedo en martillo (mallet finger) puramente tendinosa sin fractura ósea. A la tercera semana retira la férula para bañarse y dobla el dedo unos segundos. ¿Qué debes indicarle?", [
                ("Reiniciar el conteo completo de seis semanas continuas con la férula en extensión estricta de la interfalángica distal", True, "Cualquier flexión de la IFD separa nuevamente el tendón terminal en cicatrización y obliga a reiniciar las seis semanas."),
                ("Suspender la férula porque tres semanas ya son suficientes", False, "Tres semanas son insuficientes y dejarán caída permanente de la punta."),
                ("Inmovilizar también la interfalángica proximal en flexión de 90°", False, "La IFP debe permanecer libre para evitar rigidez."),
                ("Realizar artrodesis inmediata de la IFD", False, "Es un recurso de salvamento tardío, no ante un reinicio de férula."),
            ]),
            preg(7, "¿Qué dos poleas digitales de la vaina flexora son esenciales para evitar el efecto cuerda de arco (bowstringing) y deben conservarse siempre durante una reparación en zona II?", [
                ("Las poleas anulares A2 y A4", True, "A2 en la falange proximal y A4 en la falange media mantienen el brazo de palanca fisiológico del flexor."),
                ("Las poleas A1 y A5 únicamente", False, "A1 y A5 pueden resecarse si es necesario sin causar cuerda de arco severa."),
                ("El retináculo extensor dorsal", False, "Pertenece al aparato extensor en la muñeca."),
                ("El ligamento anular del codo", False, "Estabiliza la cabeza radial en el codo."),
            ]),
            preg(8, "En un paciente con herida palmar en el dedo medio, ¿cómo compruebas de manera aislada que el tendón flexor profundo (FDP) está íntegro?", [
                ("Estabilizando la articulación interfalángica proximal en extensión y pidiendo flexionar activamente la articulación interfalángica distal", True, "El FDP es el único tendón que flexiona la interfalángica distal."),
                ("Pidiendo cerrar el puño con los cuatro dedos a la vez", False, "El FDS y los intrínsecos pueden flexionar el dedo ocultando una sección del FDP."),
                ("Pidiendo extender la punta del dedo contra resistencia", False, "Eso explora el aparato extensor."),
                ("Palpando el pulso radial únicamente", False, "No evalúa continuidad tendinosa."),
            ]),
        ],
        "caso": {
            "titulo": "Caída sobre la muñeca con placa 'normal'",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un futbolista de 20 años cae sobre la palma extendida. Refiere dolor claro en la tabaquera anatómica y en la compresión axial del pulgar. La serie radiográfica de escafoides de hoy no muestra trazo visible. ¿Qué haces?",
                    "opciones": [
                        {"t": "Inmovilizar la muñeca y programar resonancia magnética precoz (o repetir Rx en 10–14 días)", "fb": "Hasta una quinta parte de las fracturas de escafoides no se ven el día uno; ignorar la clínica conduce a seudoartrosis y muñeca SNAC.", "ir": "n1", "ok": True},
                        {"t": "Dar alta como esguince leve sin férula ni control", "fb": "Nunca des de alta un dolor franco en tabaquera anatómica con una sola placa negativa.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "La resonancia a los tres días confirma fractura del polo proximal del escafoides. ¿Cuál es la consideración terapéutica más importante?",
                    "opciones": [
                        {"t": "Valoración quirúrgica para tornillo sin cabeza debido al alto riesgo de necrosis avascular y seudoartrosis por irrigación retrógrada", "fb": "Las fracturas del polo proximal tienen mal aporte sanguíneo y consolidan con mucha menor predictibilidad sin fijación.", "ir": "fin", "ok": True},
                        {"t": "Retirar la férula a las tres semanas porque es un fragmento pequeño", "fb": "El polo proximal es la zona que más tarda en unir y más riesgo tiene de necrosis.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Sospechar clínicamente el escafoides oculto y reconocer la vulnerabilidad vascular del polo proximal evita la degeneración carpiana temprana en un adulto joven.",
                },
            },
        },
        "guion": {
            "entrada": "La mano perdona menos que cualquier otro segmento del esqueleto: un escafoides dado de alta como esguince destruye una muñeca joven, una mínima rotación cruza los dedos y una férula mal colocada deja rigidez en semanas. Hoy vamos a dominar los cinco fundamentos de urgencias de mano y muñeca.",
            "puentes": [
                "Empecemos por el gran clásico de guardia: la fractura de escafoides y por qué una placa inicial normal no te deja tranquilo.",
                "Veamos cómo cambia el tratamiento del escafoides según el trazo esté en la cintura o en el polo proximal.",
                "Pasemos a los metacarpianos, la fractura del boxeador, la trampa infecciosa del nudillo golpeado y la regla de rotación cero.",
                "Revisemos falanges, dedo en martillo y los ángulos exactos de la posición segura intrínseca plus.",
                "Cerremos con las lesiones tendinosas de la mano, las poleas críticas A2 y A4 y qué hacer en urgencias antes de quirófano.",
            ],
            "cierre": "Guarda cuatro reglas de oro en la mano: sospecha siempre escafoides en tabaquera dolorosa, tolerancia cero a la malrotación, nunca cierres un fight bite e inmoviliza siempre en posición intrínseca plus.",
        },
    }

    lessons = [t1, t2, t3, t4, t5]
    # Generar pósteres SVG para cada tema
    for t in lessons:
        write_poster(t["slug"], t["titulo"], t["bloque"], t["numero"], t["ilustracion"])

    # Guardar tyo-r1-b5.json
    dst = GALERIA / "tyo-r1-b5.json"
    dst.write_bytes((json.dumps(lessons, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    # Registrar lote "tyo-r1-b5" en apps/study/galeria/tyo.json si no está
    tyo_path = GALERIA / "tyo.json"
    tyo = json.loads(tyo_path.read_text(encoding="utf-8"))
    if tyo[4].get("lote") != "tyo-r1-b5":
        tyo[4]["lote"] = "tyo-r1-b5"
        tyo_path.write_bytes((json.dumps(tyo, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    print(f"OK: {dst.name} generado con 5 temas + 5 pósteres SVG y lote registrado en tyo.json.")
    return lessons


if __name__ == "__main__":
    build_b5()
