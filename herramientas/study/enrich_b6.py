"""Enriquece los 5 temas de Bloque 6 (Extremidad Inferior) a >=1,900 palabras reales
con secciones clínicas profundas de quirófano, rehabilitación, complicaciones y ejercicios.
"""
from __future__ import annotations

import json
import pathlib

GALERIA = pathlib.Path(__file__).resolve().parents[2] / "apps" / "study" / "galeria"


def fig(archivo: str, descripcion: str) -> dict:
    return {"archivo": archivo, "formato": "png", "descripcion": descripcion}


def enrich_b6() -> None:
    path = GALERIA / "tyo-r1-b6.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    additions: dict[str, tuple[list[dict], list[str]]] = {
        "inferior-cadera-adulto-mayor": (
            [
                {
                    "titulo": "Optimización médica exprés: anticoagulantes, anemia y comorbilidades",
                    "rotulos": ["Qué SÍ justifica una espera breve y qué NO", "Manejo práctico de warfarina, DOAC y antiagregantes", "Ácido tranexámico y umbral transfusional restrictivo"],
                    "puntos": [
                        "El trabajo conjunto entre traumatología, medicina interna y geriatría evita retrasos innecesarios. Solo condiciones agudas descompensadas y reversibles en pocas horas —como insuficiencia cardíaca aguda, arritmia con respuesta ventricular rápida incontrolada, anemia severa con hemoglobina menor de ocho gramos por decilitro, hiponatremia grave o sepsis activa— justifican posponer brevemente el quirófano mientras se estabiliza al paciente.",
                        "En pacientes anticoagulados con warfarina, la administración de vitamina K intravenosa (y concentrado de complejo protrombínico si se requiere reversión urgente) permite bajar el INR a menos de uno punto cinco en menos de veinticuatro horas. En usuarios de anticoagulantes orales directos (apixabán, rivaroxabán, dabigatrán), la mayoría de los centros operan de forma segura tras veinticuatro a cuarenta y ocho horas según función renal sin retrasar días enteros; los antiagregantes simples como ácido acetilsalicílico o clopidogrel NO deben retrasar la cirugía de fractura de cadera.",
                        "La administración de ácido tranexámico intravenoso al inicio de la cirugía reduce de forma comprobada el sangrado y la necesidad de transfusión sin incrementar eventos tromboembólicos. Además, el ensayo FOCUS demostró que un umbral transfusional restrictivo (transfundir si hemoglobina menor de ocho gramos por decilitro o síntomas de isquemia) es tan seguro como un umbral liberal de diez gramos.",
                    ],
                    "figura": fig("inf-nb3-cadera-implantes", "Planificación quirúrgica en adulto mayor equilibrando optimización médica rápida dentro de 24 a 48 horas con selección de implante estable para carga inmediata."),
                },
                {
                    "titulo": "Complicaciones postoperatorias y protocolo de prevención de delirium",
                    "rotulos": ["Cut-out, luxación protésica e infección", "Prevención no farmacológica del delirium", "Plan de rehabilitación desde el día uno"],
                    "puntos": [
                        "Las tres complicaciones mecánico-infecciosas principales que debes vigilar en el pase de visita son: el fallo por migración superior del tornillo cefálico (cut-out) en osteosíntesis con reducción en varo o TAD mayor de veinticinco milímetros; la luxación precoz de la prótesis (menor riesgo con abordaje anterolateral directo frente al posterior en pacientes con demencia); y la infección de herida quirúrgica, que obliga a revisar drenajes persistentes más allá del quinto día.",
                        "Hasta la mitad de los adultos mayores con fractura de cadera desarrollan delirium postoperatorio, lo que prolonga la estancia y duplica la mortalidad. La prevención eficaz es multimodal: analgesia basada en bloqueo regional y paracetamol evitando anticolinérgicos y benzodiacepinas, retiro temprano de sonda urinaria en las primeras veinticuatro horas, hidratación adecuada, corrección de gafas y audífonos y orientación frecuente por familiares.",
                        "Salvo inestabilidad extrema excepcional, TODO implante colocado en un adulto mayor con fractura de cadera debe elegirse para permitir carga completa a tolerancia desde el primer día postoperatorio. Prescribir 'descarga estricta seis semanas' a un paciente de ochenta y cuatro años equivale en la práctica a condenarlo a la cama y a sus complicaciones fatales.",
                    ],
                    "figura": fig("inf-nb3-cadera-fracturas", "Correlación anatómica entre el patrón de fractura, el implante elegido y la meta ortogeriátrica fundamental: deambulación asistida desde el primer día."),
                },
                {
                    "titulo": "Fracturas subtrocantéricas y fracturas atípicas por bifosfonatos",
                    "rotulos": ["Definición y biomecánica de la región subtrocantérica", "Reconocer una fractura femoral atípica", "Obligación de radiografiar el fémur contralateral"],
                    "puntos": [
                        "Las fracturas subtrocantéricas ocurren dentro de los cinco centímetros distales al trocánter menor, la zona de mayores esfuerzos compresivos mediales y tensiles laterales de todo el esqueleto humano. Por esa carga extrema, requieren clavo cefalomedular largo con reducción cerrada o mínimamente abierta sin varo residual; dejar una subtrocantérica en varo conduce casi inevitablemente a rotura del clavo por fatiga.",
                        "Un patrón especial que todo residente debe reconocer en adultos mayores tratados más de cinco años con bifosfonatos o denosumab es la fractura femoral atípica: traumatismo mínimo o nulo, dolor prodómico en el muslo semanas antes, engrosamiento focal de la cortical lateral ('pico lateral'), trazo transverso simple y ausencia de conminución.",
                        "Ante una fractura femoral atípica se suspende el antirresortivo, se estabiliza con clavo cefalomedular largo abarcando todo el fémur y es OBLIGATORIO tomar radiografía completa del fémur contralateral porque hasta treinta a cuarenta por ciento presentan lesiones incompletas bilaterales que pueden requerir enclavado profiláctico.",
                    ],
                    "ejercicio": {
                        "pregunta": "Una mujer de 75 años que toma alendronato hace 8 años sufre fractura transversa subtrocantérica izquierda al dar un paso, con engrosamiento cortical lateral y dolor previo en ambos muslos. ¿Qué estudio adicional es obligatorio?",
                        "respuesta": "Radiografía completa del fémur contralateral (y RM si hay dolor con placa dudosa) porque las fracturas atípicas por bifosfonatos son frecuentemente bilaterales.",
                    },
                },
            ],
            [
                "Veamos cómo optimizar rápido a un adulto mayor anticoagulado o anémico sin perder la ventana de cuarenta y ocho horas.",
                "Revisemos las complicaciones postoperatorias clave, la prevención del delirium y por qué la carga inmediata es innegociable.",
                "Cerremos con las fracturas subtrocantéricas y las fracturas atípicas asociadas al uso prolongado de bifosfonatos.",
            ],
        ),
        "inferior-femur-rotula": (
            [
                {
                    "titulo": "Complicaciones sistémicas y locales de la diáfisis femoral",
                    "rotulos": ["Síndrome de embolia grasa en las primeras 72 horas", "Lesión vascular femoral y vigilancia en fracturas distales", "Retraso de consolidación, dinamización e infección"],
                    "puntos": [
                        "Las fracturas diafisarias de fémur (especialmente bilaterales o manejadas tardíamente) son la causa principal de síndrome de embolia grasa entre las veinticuatro y setenta y dos horas del trauma. Vigila la tríada clásica de Gurd —hipoxemia o dificultad respiratoria, confusión o agitación neurológica y petequias en axilas, conjuntivas o tórax anterior— y recuerda que la fijación temprana dentro de veinticuatro horas es la mejor medida preventiva.",
                        "En fracturas del tercio distal del fémur donde los gastrocnemios flexionan el fragmento distal hacia posterior, la arteria femoral superficial al salir del hiato del aductor y la arteria poplítea quedan expuestas a laceración o compresión. Calcula siempre el índice tobillo-brazo (ITB) cuando exista asimetría de pulsos: un valor menor de cero punto nueve exige angiotomografía inmediata.",
                        "Cuando una diáfisis femoral enclavada muestra retraso de consolidación sin infección a los cuatro a seis meses, las opciones incluyen dinamizar el clavo (retirando los tornillos del extremo más alejado del foco para permitir compresión axial) o realizar recambio a un clavo fresado de mayor diámetro, que aporta autoinjerto local del fresado y mayor estabilidad mecánica.",
                    ],
                    "figura": fig("inf-nb3-femur-fuerzas", "Alineación del fémur distal y proximal en relación con las fuerzas musculares y la estabilización endomedular temprana que previene embolia grasa."),
                },
                {
                    "titulo": "Fracturas de rótula complejas, polo inferior y rehabilitación",
                    "rotulos": ["Rótula bipartita: variante normal que simula fractura", "Opciones en fracturas conminutas y del polo inferior", "Protocolo de rehabilitación temprana tras osteosíntesis estable"],
                    "puntos": [
                        "Antes de diagnosticar una fractura del cuadrante superolateral de la rótula en un paciente con dolor leve, verifica que no se trate de una rótula bipartita: una variante anatómica del desarrollo presente en dos por ciento de la población, de bordes lisos y corticalizados, ubicada casi siempre en el polo superolateral (Saupe tipo tres) y frecuentemente bilateral.",
                        "En fracturas muy conminutas donde el cerclaje simple en ocho colapsaría los fragmentos, las placas bloqueadas anatómicas de bajo perfil o la combinación de tornillos interfragmentarios más cerclaje circunferencial de descarga permiten preservar el hueso rotuliano. En avulsiones pequeñas del polo inferior sin hueso suficiente para tornillos, las suturas transóseas en Krackow o anclas de sutura reinsertan firmemente el tendón rotuliano protegiendo la altura patelar.",
                        "En el postoperatorio de una banda de tensión o placa estable, el paciente suele iniciar carga completa con rodillera bloqueada en extensión desde el día uno, flexionando activamente la rodilla sin resistencia de cero a treinta grados en las primeras dos semanas y progresando hasta noventa grados hacia la sexta semana; en manejo conservador la flexión inicia suavemente hacia la tercera o cuarta semana según control radiográfico.",
                    ],
                    "figura": fig("inf-nb3-rotula-obenque", "Construcción anatómica del cerclaje anterior en banda de tensión respetando la congruencia articular femororrotuliana."),
                },
                {
                    "titulo": "Evaluación de lesiones ligamentarias asociadas en el fémur",
                    "rotulos": ["Rodilla flotante (fémur más tibia ipsilateral)", "Lesiones ocultas de ligamentos cruzados y meniscos", "Exploración obligatoria bajo anestesia tras el enclavado"],
                    "puntos": [
                        "La combinación de fractura ipsilateral de fémur y tibia se denomina 'rodilla flotante' y traduce altísima energía con alta tasa de lesiones vasculares, fracturas expuestas y daño ligamentario intraarticular. Requiere estabilización quirúrgica temprana de ambos huesos (frecuentemente mediante una sola incisión anterior para clavo retrógrado femoral y clavo tibial o dos clavos anterógrados).",
                        "Hasta treinta por ciento de los pacientes con fractura diafisaria de fémur presentan una lesión ligamentaria o meniscal oculta en la rodilla ipsilateral que no puede explorarse antes de fijar el hueso por el dolor y la movilidad del foco fracturario.",
                        "Por eso existe una regla técnica de gran elegancia al terminar todo enclavado femoral: antes de despertar al paciente, ya con el fémur rígidamente estabilizado, realiza en la mesa quirúrgica una exploración sistemática de la rodilla (Lachman, cajón posterior, bostezo en varo y valgo) y regístrala en la nota postoperatoria.",
                    ],
                    "ejercicio": {
                        "pregunta": "¿Por qué todo residente debe realizar una exploración de estabilidad ligamentaria de la rodilla bajo anestesia justo al terminar de fijar un fémur diafisario?",
                        "respuesta": "Porque hasta 30 % de las fracturas diafisarias femorales de alta energía asocian roturas ocultas de ligamentos de rodilla que solo pueden evaluarse de forma segura una vez estabilizado el fémur.",
                    },
                },
            ],
            [
                "Repasemos las complicaciones sistémicas y locales del fémur, desde la embolia grasa hasta el retraso de consolidación.",
                "Profundicemos ahora en rótula bipartita, fracturas conminutas del polo inferior y la rehabilitación segura.",
                "Cerremos con la rodilla flotante y la exploración ligamentaria obligatoria de la rodilla al terminar todo enclavado femoral.",
            ],
        ),
        "inferior-tibia-perone": (
            [
                {
                    "titulo": "Clasificación de Tscherne para partes blandas y manejo escalonado",
                    "rotulos": ["Los cuatro grados de Tscherne en fracturas cerradas", "Por qué la energía blanda importa tanto como el hueso", "Protocolo de elevación, hielo intermitente y férula bien moldeada"],
                    "puntos": [
                        "Dos fracturas cerradas de tibia con exactamente la misma radiografía pueden tener pronósticos opuestos según el estado de las partes blandas. La clasificación de Tscherne y Oestern gradúa las lesiones cerradas de C0 (daño mínimo por mecanismo indirecto) y C1 (abrasión superficial o contusión desde adentro) hasta C2 (abrasión profunda contaminada con edema muscular tenso y riesgo alto de síndrome compartimental) y C3 (contusión extensa, despegamiento subcutáneo tipo Morel-Lavallée, flictenas hemorrágicas o síndrome compartimental establecido).",
                        "En una fractura Tscherne C2 o C3 de tibia distal o meseta, intentar una reducción abierta inmediata con placas voluminosas dispara la tasa de dehiscencia de herida e infección profunda por encima de veinte a treinta por ciento. La estrategia moderna en esos casos es estabilización temporal (fijador externo o clavo endomedular si la piel proximal está sana) respetando la biología de la envoltura cutánea.",
                        "En urgencias, toda férula suropedálica o inguinopédica en tibia debe colocarse con almohadillado generoso en talón y cabeza del peroné (para no comprimir el nervio peroneo común), manteniendo el tobillo a noventa grados neutros para prevenir equino, con la pierna elevada a la altura del corazón (no exageradamente arriba si hay sospecha de síndrome compartimental, donde elevar por encima del corazón reduce la presión de perfusión arterial).",
                    ],
                    "figura": fig("inf-nb3-tibia-clavo", "Protección de la envoltura biológica de partes blandas mediante osteosíntesis endomedular cerrada alejada del foco fracturario."),
                },
                {
                    "titulo": "Seudoartrosis, consolidación viciosa y cuidados postoperatorios en tibia",
                    "rotulos": ["Tercio distal de tibia y factores de riesgo de no unión", "Carga progresiva tras enclavado bloqueado", "Vigilancia de infección profunda en fracturas expuestas"],
                    "puntos": [
                        "La diáfisis tibial —en especial el tercio distal— es el hueso largo con mayor tasa global de seudoartrosis en traumatología (cinco a diez por ciento en cerradas y hasta veinte a treinta por ciento en expuestas Gustilo tres B). Los factores modificables más potentes son el tabaquismo (que duplica el riesgo de no unión), la diabetes mal controlada, los antiinflamatorios prolongados sin control y un defecto cortical o brecha abierta tras el enclavado.",
                        "Una gran ventaja del enclavado tibial fresado bloqueado en trazos axialmente estables (transversos u oblicuos cortos con contacto cortical) es que permite carga precoz a tolerancia con muletas desde las primeras semanas, lo que estimula mecánicamente la formación de callo; en trazos conminutos o espiroideos largos sin soporte cortical se inicia apoyo parcial progresivo según control radiográfico a las seis semanas.",
                        "Ante retraso de consolidación aséptico (descartando siempre infección oculta con PCR, VSG y clínica local), el recambio a un clavo fresado de mayor diámetro o la dinamización del bloqueo logra consolidación en más de ochenta y cinco por ciento de los casos. Si existen signos de infección profunda con implante, se requiere desbridamiento radical, cultivos profundos, supresión o retiro según estabilidad y terapia antibiótica dirigida.",
                    ],
                    "figura": fig("inf-nb3-tibia-clavo", "Seguimiento clínico-radiográfico de las cuatro corticales tibiales (escala RUST) durante la progresión de carga tras el enclavado."),
                },
                {
                    "titulo": "Fracturas de tibia por estrés y dolor tibial en deportistas",
                    "rotulos": ["Borde posteromedial de bajo riesgo frente a cortical anterior de alto riesgo", "Signo de la línea negra temida (dreaded black line)", "Diagnóstico con RM y manejo diferenciado"],
                    "puntos": [
                        "En corredores, militares y bailarines con dolor focal progresivo en la espinilla sin traumatismo agudo, debes distinguir dos localizaciones opuestas de fractura tibial por estrés. La más frecuente afecta la cortical posteromedial (lado de compresión), tiene bajo riesgo y consolida habitualmente con reposo deportivo de seis a ocho semanas y retorno gradual.",
                        "En cambio, la fractura por estrés de la cortical anterior del tercio medio tibial (lado de tensión, típica en saltadores) es de ALTO riesgo de seudoartrosis y fractura completa. En la radiografía lateral puede verse una hendidura radiolúcida horizontal conocida como 'línea negra temida' (dreaded black line), que con frecuencia requiere enclavado intramedular profiláctico o placa anterior de tensión.",
                        "Al igual que en la cadera oculta, las radiografías iniciales de una fractura por estrés suelen ser normales durante dos a tres semanas; la resonancia magnética es el estudio diagnóstico de elección por su alta sensibilidad y porque permite graduar la gravedad del edema óseo.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un saltador de altura consulta por dolor crónico en la cara anterior media de la tibia; la lateral muestra una fisura transversa en la cortical anterior ('dreaded black line'). ¿Por qué es de alto riesgo?",
                        "respuesta": "Porque la cortical anterior de la tibia trabaja bajo fuerzas de tensión cíclica con escasa irrigación, lo que provoca alta tasa de seudoartrosis y progresión a fractura completa si solo se observa.",
                    },
                },
            ],
            [
                "Veamos cómo evaluar el daño de partes blandas en fracturas cerradas con Tscherne y cómo proteger la piel desde la férula inicial.",
                "Pasemos al seguimiento postoperatorio: cuándo autorizar carga, cómo prevenir la no unión y cómo actuar si se retrasa el callo.",
                "Cerremos con las fracturas tibiales por estrés y por qué la cortical anterior es una zona de alto riesgo.",
            ],
        ),
        "inferior-tobillo": (
            [
                {
                    "titulo": "Fracturas del maléolo posterior, pilón tibial y diabetes en tobillo",
                    "rotulos": ["Concepto moderno del maléolo posterior y TC obligatoria", "Distinguir fractura maleolar de fractura de pilón tibial", "El paciente diabético con neuropatía: riesgo extremo"],
                    "puntos": [
                        "Durante décadas se enseñó que el maléolo posterior solo se fijaba si superaba veinticinco a treinta por ciento de la superficie articular en la radiografía lateral. Hoy, gracias a la tomografía computarizada (clasificación de Bartoníček-Rammelt), sabemos que la morfología del fragmento, la impactación osteocondral y la restauración de la incisura peronea son más importantes que el simple porcentaje: fijar un maléolo posterior desplazado con placa posterolateral restaura directamente la estabilidad de la sindesmosis porque el ligamento tibioperoneo posteroinferior permanece adherido a ese fragmento.",
                        "Nunca confundas una fractura maleolar rotacional (baja energía) con una fractura del pilón tibial (carga axial de alta energía con conminución de la superficie articular de carga y edema masivo de partes blandas). El pilón tibial exige protocolo escalonado ('span, scan and plan'): fijador externo transarticular inmediato, tomografía una vez alineado y fijación definitiva diferida siete a catorce días cuando las partes blandas se recuperan.",
                        "Los pacientes con diabetes mellitus complicada con neuropatía periférica o enfermedad vascular tienen tasas de infección, dehiscencia y pérdida de fijación tres a cinco veces mayores que la población general. En ellos el manejo exige control glucémico estricto, fijación rígida suplementaria ('superconstruct' con múltiples tornillos transindesmales o placas robustas), inmovilización prolongada (el doble de tiempo habitual) y vigilancia estrecha de neuroartropatía de Charcot.",
                    ],
                    "figura": fig("inf-nb3-tobillo-orif", "Planificación integral de la mortaja considerando el peroné, el complejo medial, el maléolo posterior y la calidad de partes blandas."),
                },
                {
                    "titulo": "Esguince alto de tobillo (sindesmal) y evaluación en consulta",
                    "rotulos": ["Mecanismo por rotación externa y dorsiflexión", "Prueba de compresión (squeeze) y rotación externa", "Por qué tarda el doble en recuperarse que un esguince lateral"],
                    "puntos": [
                        "A diferencia del esguince lateral común por inversión, el llamado 'esguince alto de tobillo' lesiona los ligamentos de la sindesmosis tibioperonea distal por dorsiflexión forzada y rotación externa del pie. El paciente refiere dolor por encima de la interlínea articular en la cara anterolateral que empeora al empujar con la punta del pie.",
                        "En la exploración física busca positividad en dos maniobras específicas: la prueba de compresión (squeeze test), que reproduce dolor en la sindesmosis distal al apretar la tibia contra el peroné en la mitad de la pantorrilla, y la prueba de rotación externa con el tobillo en dorsiflexión neutra. Comprueba siempre radiografías en carga o estrés para descartar diástasis sindesmal franca.",
                        "Un esguince sindesmal estable sin diástasis se trata de forma conservadora con descarga o bota caminadora protegida durante tres a cuatro semanas seguida de rehabilitación gradual; advierte siempre al deportista que un esguince alto requiere el doble de tiempo de recuperación (seis a doce semanas) que un esguince lateral convencional.",
                    ],
                    "figura": fig("inf-nb3-tobillo-weber", "Anatomía de los ligamentos sindesmales distales (AITFL y membrana interósea), estructuras clave tanto en el esguince alto de tobillo como en las fracturas Weber B y C."),
                },
                {
                    "titulo": "Técnica de férula en U más posterior en tobillo y rehabilitación postoperatoria",
                    "rotulos": ["Inmovilización inicial correcta en urgencias", "Protocolo de carga y retiro de tornillo sindesmal", "Complicaciones: rigidez, artrosis e inestabilidad crónica"],
                    "puntos": [
                        "En urgencias, toda fractura inestable o luxofractura de tobillo reducida se inmoviliza con una férula suropedálica bien almohadillada combinando una valva posterior y una valva en U (estribo) que controla tanto la flexión plantar como el varo/valgo, manteniendo el tobillo exactamente a noventa grados para evitar acortamiento del tendón de Aquiles y sin apretar la cabeza del peroné.",
                        "Tras la osteosíntesis estable de una fractura maleolar en paciente no diabético, la movilidad activa suave del tobillo suele iniciarse a las dos semanas al retirar puntos (previniendo rigidez) y la carga progresiva con bota se introduce entre las cuatro y seis semanas según estabilidad y calidad ósea. Si se colocó un tornillo rígido transindesmal, no es obligatorio retirarlo rutinariamente en todos los pacientes asintomáticos (a menudo basta informar que puede aflojarse o fracturarse sin síntomas, retirándolo solo si causa dolor o limitación tras tres a cuatro meses).",
                        "En el seguimiento a largo plazo, informa que el edema vespertino del tobillo tarda entre cuatro y seis meses en desaparecer por completo, y que lograr una reducción anatómica sin escalón articular ni diástasis sindesmal es el único factor que realmente previene la artrosis postraumática.",
                    ],
                    "figura": fig("inf-nb3-tobillo-ottawa", "Referencias anatómicas del tobillo y pie útiles tanto para el examen inicial como para vigilar puntos de presión dentro de la férula o bota."),
                },
            ],
            [
                "Profundicemos ahora en tres escenarios clave de alto nivel: el maléolo posterior en TC, la diferencia con el pilón tibial y el paciente diabético.",
                "Veamos cómo diagnosticar un esguince alto de la sindesmosis y por qué su recuperación es más lenta que un esguince lateral.",
                "Cerremos con la técnica correcta de férula en urgencias y los tiempos reales de rehabilitación y seguimiento postoperatorio.",
            ],
        ),
        "inferior-pie": (
            [
                {
                    "titulo": "Síndrome compartimental del pie y fracturas de metatarsianos centrales y falanges",
                    "rotulos": ["Los nueve compartimentos del pie y secuelas en garra", "Metatarsianos segundo a cuarto: plano sagital importa", "Falanges del pie y el hallux como pilar de impulso"],
                    "puntos": [
                        "Los traumatismos por aplastamiento, las fracturas de calcáneo de alta energía y las lesiones complejas de Lisfranc pueden desencadenar un síndrome compartimental agudo del pie (que contiene nueve compartimentos fasciales agrupados en cuatro regiones principales). Si no se diagnostica, evoluciona a retracción isquémica con dedos en garra rígidos, pie cavo doloroso y neuropatía plantar crónica.",
                        "En las fracturas de los metatarsianos centrales (segundo, tercero y cuarto), la alineación en el plano horizontal tolera desplazamientos moderados, pero las angulaciones en el plano sagital (especialmente desplazamiento plantar de la cabeza metatarsiana) sobrecargan la planta del pie y producen metatarsalgia de transferencia y callosidades dolorosas persistentes. Cualquier desplazamiento plantar mayor de tres a cuatro milímetros o angulación sagital mayor de diez grados merece reducción y fijación.",
                        "Las fracturas no desplazadas de los dedos menores (segundo a quinto) se manejan cómodamente con sindactilia elástica acolchada ('buddy taping') al dedo vecino y zapato de suela rígida durante tres a cuatro semanas. En contraste, el primer dedo (hallux) soporta hasta cuarenta por ciento de la fuerza de despegue al caminar: sus fracturas intraarticulares desplazadas (>2 mm) o inestables requieren reducción anatómica y fijación.",
                    ],
                    "figura": fig("inf-nb3-lisfranc", "Arquitectura del antepié y mediopié que explica cómo el equilibrio sagital de los metatarsianos distribuye la carga plantar al caminar."),
                },
                {
                    "titulo": "Lesiones del tendón de Aquiles en urgencias: diagnóstico clínico con Thompson",
                    "rotulos": ["Mecanismo típico y error del 'esguince posterior'", "Prueba de Thompson y brecha palpable", "Manejo funcional acelerado frente a reparación quirúrgica"],
                    "puntos": [
                        "Aunque no es una fractura ósea, la rotura aguda del tendón de Aquiles se presenta con enorme frecuencia en la guardia de trauma de pie y hasta veinte por ciento se diagnostica erróneamente al inicio como 'esguince de tobillo' porque el paciente todavía logra algo de flexión plantar débil usando el tibial posterior y los flexores de los dedos.",
                        "El diagnóstico es clínico: historia de chasquido súbito como 'una pedrada en el talón' al arrancar una carrera, pérdida de la postura en equino fisiológico en decúbito prono respecto al lado sano (signo de Matles), brecha palpable a dos a seis centímetros sobre el calcáneo y prueba de Thompson positiva (al comprimir la pantorrilla en prono, el pie NO hace flexión plantar). El ultrasonido dinámico solo se solicita en casos dudosos.",
                        "En urgencias se inmoviliza de inmediato con férula anterior o posterior en equino gravitacional (veinte a treinta grados de flexión plantar) para aproximar los cabos tendinosos. Estudios aleatorizados modernos demuestran que tanto la reparación quirúrgica (abierta o mínimamente invasiva) como el manejo conservador con rehabilitación funcional acelerada (bota con cuñas progresivas y carga temprana) logran excelentes resultados funcionales, con tasa de rerrotura ligeramente menor en cirugía pero sin riesgo de infección ni lesión del nervio sural en manejo funcional.",
                    ],
                    "figura": fig("inf-nb3-calcaneo-bohler", "Relación directa entre la inserción del tendón de Aquiles y la tuberosidad posterior del calcáneo, clave tanto en roturas tendinosas como en avulsiones en pico de pato."),
                    "ejercicio": {
                        "pregunta": "Un paciente de 42 años sintió un chasquido brusco en la parte posterior del tobillo jugando pádel; logra doblar débilmente el pie hacia abajo, pero al apretar su pantorrilla en decúbito prono el pie no se mueve (Thompson positivo). ¿Por qué todavía podía mover algo el pie?",
                        "respuesta": "Porque el tibial posterior, los peroneos y los flexores largos de los dedos siguen intactos y producen una flexión plantar débil compensatoria; la prueba de Thompson positiva confirma rotura completa del tendón de Aquiles.",
                    },
                },
                {
                    "titulo": "Abordajes seguros y rehabilitación en trauma de calcáneo, astrágalo y Lisfranc",
                    "rotulos": ["Seno del tarso frente a abordaje lateral extenso en calcáneo", "Descarga estricta y vigilancia de artrosis subtalar", "Importancia del abandono del tabaco en cirugía del pie"],
                    "puntos": [
                        "En cirugía de calcáneo, el abordaje lateral en L extenso tiene alto riesgo de necrosis del vértice del colgajo cutáneo porque depende de la arteria calcánea lateral; por eso hoy se prefiere cada vez más el abordaje mínimamente invasivo por el seno del tarso, que reduce drásticamente las complicaciones de herida manteniendo excelente visión de la carilla posterior.",
                        "Tanto el calcáneo como el astrágalo y la lesión de Lisfranc exigen disciplina en la descarga postoperatoria (usualmente ocho a doce semanas sin apoyo completo) mientras se inicia movilidad precoz no cargada de tobillo y dedos para evitar rigidez, seguida de plantillas de soporte de arco en Lisfranc y evaluación periódica de la articulación subtalar.",
                        "Finalmente, el tabaquismo activo multiplica por cuatro a seis veces el riesgo de necrosis de herida, infección y seudoartrosis en cirugía del retropié y calcáneo: asesorar firmemente el cese del tabaco y optimizar la glucemia forman parte inseparable del tratamiento ortopédico.",
                    ],
                    "figura": fig("inf-nb3-astragalo-vascular", "Cuidado extremo de la vascularización ósea y cutánea en el retropié, determinante directo del éxito quirúrgico y funcional."),
                },
            ],
            [
                "Complementemos el pie con tres temas diarios de guardia: síndrome compartimental del pie, metatarsianos centrales y falanges.",
                "No cerramos el pie sin revisar una lesión que nunca debe pasarse como esguince: la rotura aguda del tendón de Aquiles y la prueba de Thompson.",
                "Por último, revisemos las claves de partes blandas, abordaje por seno del tarso y descarga postoperatoria en cirugía del pie.",
            ],
        ),
    }

    for t in data:
        slug = t["slug"]
        if slug in additions:
            secs, bridges = additions[slug]
            t["resumen"]["secciones"].extend(secs)
            t["guion"]["puentes"].extend(bridges)

    path.write_bytes((json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print("OK: Bloque 6 enriquecido.")


if __name__ == "__main__":
    enrich_b6()
