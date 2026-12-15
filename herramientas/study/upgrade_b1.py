"""Actualiza Bloque 1 (TyO R1) al estándar ampliado (~2,000+ palabras/tema),
integra las 12 láminas Nano Banana 3 (PNG) y agrega guiones didácticos orales v4.
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
GALERIA = ROOT / "apps" / "study" / "galeria"
B1_PATH = GALERIA / "tyo-r1-b1.json"
B1_DRAFT = pathlib.Path.home() / "Downloads" / "Resident-Study-TyO-R1" / "respaldo-sesion" / "tyo-r1-b1-ampliado.json"


def _fig_png(archivo: str, descripcion: str) -> dict:
    return {"archivo": archivo, "formato": "png", "descripcion": descripcion}


def upgrade_b1() -> None:
    data = json.loads(B1_PATH.read_text(encoding="utf-8"))
    draft = json.loads(B1_DRAFT.read_text(encoding="utf-8"))

    # =========================================================================
    # TEMA 1: bases-consolidacion (partir del borrador ampliado de 14 secciones + NB3)
    # =========================================================================
    t1 = draft[0]
    t1["minutos"] = 22
    t1["resumen"]["secciones"][3]["figura"] = _fig_png(
        "bases-nb3-remodelacion",
        "Unidad básica de remodelación ósea en corte tridimensional: osteoclasto multinucleado reabsorbiendo matriz (izquierda), osteoblastos alineados depositando osteoide sobre la laguna (derecha), osteocitos interconectados en la matriz mineralizada y capilar nutricio central.",
    )
    t1["resumen"]["secciones"][5]["figura"] = _fig_png(
        "bases-nb3-consolidacion",
        "Comparación directa de consolidación ósea: arriba, consolidación primaria con placa de compresión, reducción anatómica y estabilidad absoluta (sin callo perióstico visible); abajo, consolidación secundaria con estabilidad relativa, neovascularización y puente de callo perióstico.",
    )
    data[0] = t1

    # =========================================================================
    # TEMA 2: bases-miembro-superior
    # =========================================================================
    t2 = data[1]
    t2["minutos"] = 22
    # Integrar láminas NB3 en plexo braquial (S4) y abordaje deltopectoral (S8)
    t2["resumen"]["secciones"][3]["figura"] = _fig_png(
        "bases-nb3-plexo-braquial",
        "Trayecto anatómico del plexo braquial y la arteria subclavia-axilar emergiendo del desfiladero interescalénico hacia la axila y el brazo. Permite correlacionar lesiones supraclaviculares e infraclaviculares con su déficit neurológico y vascular.",
    )
    t2["resumen"]["secciones"][7]["figura"] = _fig_png(
        "bases-nb3-deltopectoral",
        "Abordaje deltopectoral del hombro: intervalo entre el deltoides y el pectoral mayor marcado por la vena cefálica, exponiendo la apófisis coracoides y el tendón conjunto como frontera de seguridad medial para proteger el plexo braquial y el nervio musculocutáneo.",
    )
    # Añadir 4 secciones profundas de aplicación clínica R1 (~820 palabras extra)
    extra_t2 = [
        {
            "titulo": "Localiza la altura de una lesión nerviosa paso a paso",
            "rotulos": [
                "Nervio radial en el surco espiral",
                "Nervio interóseo posterior frente a tronco radial",
                "Mediano proximal frente a túnel del carpo",
                "Cubital en el codo frente al canal de Guyon",
            ],
            "puntos": [
                "Cuando una fractura diafisaria de húmero lesiona el nervio radial en el surco espiral, el tríceps suele conservar fuerza porque sus ramas proximales nacen antes del surco, mientras fallan el braquiorradial, los extensores de muñeca y la extensión de las metacarpofalángicas. Documentar la extensión activa del codo junto con la muñeca caída localiza el nivel exacto antes de manipular el brazo.",
                "En el codo, el nervio radial se divide en rama sensitiva superficial y nervio interóseo posterior. Si un paciente pierde la extensión de los dedos en las metacarpofalángicas pero conserva sensibilidad en el primer espacio dorsal y todavía extiende parcialmente la muñeca con desviación radial gracias al extensor radial largo del carpo, el compromiso es motor puro en la arcada de Frohse.",
                "Para distinguir una lesión alta del nervio mediano de una compresión distal en el túnel del carpo, explora la flexión de la interfalángica distal del índice y de la interfalángica del pulgar: ambos dependen del nervio interóseo anterior, que nace en el antebrazo proximal. Si el signo del círculo falla o hay debilidad del pronador redondo, la lesión está por encima de la muñeca y no solo en el retináculo flexor.",
                "La misma lógica separa una neuropatía cubital en el túnel cubital del codo de una compresión en el canal de Guyon en la muñeca. La rama cutánea dorsal del nervio cubital se desprende cinco a ocho centímetros antes de la muñeca; por eso, la pérdida sensitiva en el dorso cubital de la mano indica lesión proximal al canal de Guyon y orienta hacia el codo.",
            ],
            "figura": _fig_png(
                "bases-nb3-plexo-braquial",
                "Mapa anatómico del plexo braquial y su transición axilar para relacionar el nivel de la lesión nerviosa con la pérdida motora y sensitiva observada en la guardia.",
            ),
            "ejercicio": {
                "pregunta": "Un paciente con fractura cerrada del tercio medio de húmero presenta muñeca caída y pérdida sensitiva en el primer espacio interdigital dorsal, pero extiende el codo contra resistencia. ¿Dónde es más probable la lesión?",
                "respuesta": "En el surco espiral del húmero: las ramas proximales al tríceps nacen por encima del foco fracturario, por lo que la extensión del codo se conserva mientras se afectan los extensores de muñeca, los extensores digitales y la rama sensitiva superficial.",
            },
        },
        {
            "titulo": "Zonas de peligro quirúrgico del hombro a la muñeca",
            "rotulos": [
                "Nervio axilar bajo el borde del acromion",
                "Nervio musculocutáneo bajo la coracoides",
                "Nervio radial lateral en el húmero distal",
                "Rama sensitiva radial en el tercio distal",
            ],
            "puntos": [
                "En el abordaje lateral transdeltoideo del hombro, el nervio axilar rodea el cuello quirúrgico del húmero en la cara profunda del deltoides a una distancia promedio de cinco centímetros del borde lateral del acromion. Prolongar la disección distal sin identificarlo o colocar separadores de palanca agresivos compromete la abducción y la sensibilidad de la zona en charretera.",
                "Durante el abordaje deltopectoral, la regla de oro es trabajar lateral al tendón conjunto porque el nervio musculocutáneo perfora el coracobraquial entre tres y ocho centímetros por debajo de la punta de la coracoides. Una tracción sostenida hacia medial puede provocar neuropraxia del bíceps y parestesias en el borde anterolateral del antebrazo.",
                "En el tercio distal del húmero, el nervio radial perfora el tabique intermuscular lateral aproximadamente diez a doce centímetros proximal al epicóndilo lateral para pasar al compartimento anterior entre el braquial y el braquiorradial. Por eso cualquier colocación percutánea de clavos laterales o una placa anterolateral requiere identificación directa y protección continua.",
                "En la muñeca, la rama sensitiva superficial del nervio radial emerge bajo el tendón del braquiorradial en el tercio distal del antebrazo y cruza superficialmente la tabaquera anatómica. Al colocar agujas de Kirschner percutáneas en la estiloides radial, se realiza una pequeña incisión cutánea y disección roma hasta el hueso con protector de partes blandas para evitar neuromas dolorosos.",
            ],
            "figura": _fig_png(
                "bases-nb3-deltopectoral",
                "Referencias de seguridad en el abordaje deltopectoral: la vena cefálica guía el plano intermuscular y el tendón conjunto actúa como escudo medial frente a las estructuras neurovasculares.",
            ),
        },
        {
            "titulo": "Compartimentos del antebrazo y examen neurovascular seriado",
            "rotulos": [
                "Tres compartimentos con un bloque crítico",
                "Dolor al estiramiento pasivo específico",
                "Arcos palmares y prueba de Allen modificada",
                "Registro basal que evita omisiones en guardia",
            ],
            "puntos": [
                "El antebrazo se organiza en tres compartimentos fasciales: volar, dorsal y el móvil radial o wad of Henry. Dentro del volar, el plano profundo que aloja al flexor profundo de los dedos y al flexor largo del pulgar es el primero en sufrir isquemia cuando aumenta la presión intracompartimental tras fracturas supracondíleas o diafisarias de antebrazo.",
                "La exploración dirigida busca dolor desproporcionado al estiramiento pasivo de los músculos contenidos en cada compartimento: extensión pasiva de los dedos y la muñeca para el compartimento volar, y flexión pasiva de muñeca y dedos para el dorsal. Confiar únicamente en la presencia del pulso radial es un error clásico porque la necrosis muscular ocurre mucho antes de desaparecer el pulso.",
                "La mano recibe doble irrigación a través de las arterias radial y cubital, conectadas por los arcos palmares superficial y profundo. Antes de instrumentar la arteria radial o ante heridas en la muñeca, la prueba de Allen modificada confirma si la perfusión colateral cubital mantiene el llenado capilar de todos los dedos.",
                "En urgencias, toda ficha de trauma de miembro superior debe registrar antes y después de cualquier reducción o férula cinco datos verificables: pulso radial, llenado capilar menor de dos segundos, extensión activa del pulgar para radial, flexión interfalángica distal del índice para interóseo anterior y abducción de dedos con sensibilidad del meñique para cubital.",
            ],
            "figura": {
                "archivo": "bases-superior-grupos",
                "descripcion": "Distribución por compartimentos del brazo y el antebrazo para relacionar grupos musculares, trayectos nerviosos y evaluación seriada en urgencias.",
            },
            "ejercicio": {
                "pregunta": "Tras una fractura desplazada de ambos huesos del antebrazo, el pulso radial es palpable pero el paciente grita de dolor cuando intentas extender pasivamente sus dedos. ¿Qué sospechas y por qué el pulso no descarta el problema?",
                "respuesta": "Sospecha síndrome compartimental agudo del compartimento volar del antebrazo. La presión necesaria para colapsar la microcirculación capilar y necrosar el músculo es mucho menor que la presión arterial sistólica que mantiene palpable el pulso radial.",
            },
        },
        {
            "titulo": "Integra la exploración de la mano en sesenta segundos",
            "rotulos": [
                "Postura en reposo y efecto tenodesis",
                "Separación de flexor superficial y profundo",
                "Bandas extensora y deformidades clásicas",
                "Pinza clave frente a pinza terminal",
            ],
            "puntos": [
                "Incluso en un paciente poco cooperador o con dolor intenso, la cascada digital normal en reposo muestra flexión progresiva desde el índice hacia el meñique. Si un dedo queda extendido fuera de la cascada y no se flexiona al extender suavemente la muñeca mediante el efecto tenodesis, sospecha rotura de ambos tendones flexores.",
                "Para explorar de manera aislada el flexor superficial de los dedos, mantén los demás dedos completamente extendidos y pide doblar la interfalángica proximal; así neutralizas al flexor profundo común. Luego estabiliza la interfalángica proximal en extensión y pide flexionar la punta para evaluar exclusivamente al flexor profundo.",
                "En la cara dorsal, la lesión de la banda central del aparato extensor sobre la interfalángica proximal permite la migración volar de las bandas laterales y genera deformidad en ojal o boutonnière. En contraste, la avulsión del tendón extensor terminal en la falange distal produce dedo en martillo con caída de la interfalángica distal.",
                "Al evaluar la pinza, distingue dos pruebas rápidas: el signo de Froment, donde el paciente flexiona la interfalángica del pulgar con el flexor largo inervado por el mediano para compensar un aductor del pulgar débil por lesión cubital; y el signo del círculo perfecto, que comprueba al flexor largo del pulgar y al flexor profundo del índice dependientes del interóseo anterior.",
            ],
            "figura": {
                "archivo": "bases-superior-mano",
                "descripcion": "Relación entre la exploración sensitiva, motora y tendinosa de la mano para documentar déficits precisos antes de suturar o inmovilizar.",
            },
        },
    ]
    t2["resumen"]["secciones"].extend(extra_t2)
    t2["guion"] = {
        "entrada": "Imagina que recibes en urgencias a un paciente con fractura cerrada de húmero que todavía cierra el puño. Si no descompones la exploración por niveles anatómicos, puedes pasar por alto una lesión nerviosa real. Hoy vamos a recorrer el miembro superior desde las raíces cervicales hasta la punta de los dedos, conectando la anatomía con las decisiones quirúrgicas y de guardia.",
        "puentes": [
            "Empecemos por la base: cómo salen las raíces del cuello y se reorganizan en el hombro.",
            "Bajemos ahora por el brazo y el antebrazo para ordenar qué nervio gobierna cada compartimento.",
            "Antes de entrar en detalles complejos, fíjate en tres pruebas rápidas que resumen la mano.",
            "Ahora sí, construyamos el plexo braquial en cinco columnas para que puedas deducir cualquier nivel sin memorizar listas sueltas.",
            "Con el plexo claro, observemos cómo trabaja en equipo la cintura escapular cuando elevas el brazo.",
            "Pasemos a los compartimentos del brazo y del antebrazo para entender qué movimiento falla en cada lesión.",
            "Aterricemos todo esto en una exploración sistemática y reproducible de la mano.",
            "Ahora entremos al quirófano: revisemos el abordaje deltopectoral y sus referencias de seguridad.",
            "Para completar los accesos básicos de R1, analicemos la vía palmar de Henry modificada en el radio distal.",
            "Demos un paso clínico decisivo: cómo localizar exactamente a qué altura está lesionado un nervio.",
            "Y ya que conoces los trayectos, identifiquemos las cuatro zonas de peligro quirúrgico donde nunca debes perder la orientación.",
            "En la guardia, la anatomía fascial del antebrazo salva extremidades; revisemos sus compartimentos y la exploración neurovascular.",
            "Por último, integremos la exploración de la mano completa en menos de sesenta segundos.",
        ],
        "cierre": "Cuando explores un miembro superior en urgencias, traduce siempre el síntoma a nivel anatómico: plexo, surco, codo o muñeca, y deja escrito el estado neurovascular basal antes de tocar la fractura.",
    }
    data[1] = t2

    # =========================================================================
    # TEMA 3: bases-miembro-inferior
    # =========================================================================
    t3 = data[2]
    t3["minutos"] = 22
    t3["resumen"]["secciones"][4]["figura"] = _fig_png(
        "bases-nb3-irrigacion-cadera",
        "Irrigación arterial de la cabeza femoral: anillo extracapsular formado por las arterias circunflejas femorales medial y lateral, del cual ascienden los vasos retinaculares intracapsulares a lo largo del cuello femoral, altamente vulnerables en fracturas desplazadas.",
    )
    t3["resumen"]["secciones"][8]["figura"] = _fig_png(
        "bases-nb3-abordaje-tobillo",
        "Abordaje lateral del maléolo peroneo: disección controlada protegiendo las ramas del nervio peroneo superficial en plano anterior y los tendones peroneos con el nervio sural hacia posterior.",
    )
    extra_t3 = [
        {
            "titulo": "Cuatro compartimentos de la pierna en corte axial",
            "rotulos": [
                "Compartimento anterior y nervio peroneo profundo",
                "Compartimento lateral y eversión",
                "Posterior superficial y tendón de Aquiles",
                "Posterior profundo y paquete tibial posterior",
            ],
            "puntos": [
                "El compartimento anterior es el sitio más frecuente de síndrome compartimental agudo tras una fractura diafisaria de tibia. Contiene al tibial anterior, extensor largo de los dedos, extensor largo del primer dedo y peroneo tercero, junto con la arteria tibial anterior y el nervio peroneo profundo, cuya rama sensitiva inerva únicamente el primer espacio interdigital del pie.",
                "El compartimento lateral aloja a los músculos peroneos largo y corto, encargados de la eversión del pie, atravesados por el nervio peroneo superficial. Este nervio perfora la fascia crural en el tercio distal lateral de la pierna para hacerse subcutáneo y dar sensibilidad a casi todo el dorso del pie, por lo que queda expuesto en abordajes laterales del peroné.",
                "El compartimento posterior superficial reúne al gastrocnemio, sóleo y plantar delgado, que convergen en el tendón de Aquiles para generar la flexión plantar potente. Su posición superficial y amplia distensibilidad lo hacen menos propenso a necrosis aislada que los compartimentos anterior o posterior profundo, aunque debe liberarse en toda fasciotomía completa.",
                "El compartimento posterior profundo contiene al tibial posterior, flexor largo de los dedos y flexor largo del hallux, además de las arterias tibial posterior y peronea con el nervio tibial. Es el compartimento que más fácilmente se omite en una descompresión incompleta; su compromiso produce dolor con la extensión pasiva de los dedos y pérdida sensitiva plantar.",
            ],
            "figura": _fig_png(
                "bases-nb3-compartimentos-pierna",
                "Corte axial de la pierna mostrando los cuatro compartimentos fasciales (anterior, lateral, posterior superficial y posterior profundo), la membrana interósea entre tibia y peroné y los paquetes neurovasculares principales.",
            ),
            "ejercicio": {
                "pregunta": "Un paciente con fractura cerrada de diáfisis tibial presenta dolor intolerable al flexionar plantarmente el primer dedo de forma pasiva y parestesias en el primer espacio interdigital dorsal. ¿Qué compartimento y nervio están principalmente comprometidos?",
                "respuesta": "El compartimento anterior y el nervio peroneo profundo: la flexión plantar pasiva del hallux estira al extensor largo del primer dedo y la rama sensitiva del peroneo profundo corresponde al primer espacio interdigital dorsal.",
            },
        },
        {
            "titulo": "Irrigación de la cabeza femoral y el astrágalo: zonas críticas",
            "rotulos": [
                "Circunfleja femoral medial como vaso dominante",
                "Efecto del desplazamiento y del hematoma intracapsular",
                "Irrigación retrógrada del cuerpo del astrágalo",
                "Regla clínica para dos huesos con riesgo de necrosis",
            ],
            "puntos": [
                "En el adulto, más de dos terceras partes del flujo sanguíneo de la cabeza femoral proceden de la arteria circunfleja femoral medial, rama de la femoral profunda, que da origen a los vasos retinaculares posterosuperiores. La arteria del ligamento redondo aporta un flujo mínimo e insuficiente para sostener la cabeza tras una fractura desplazada del cuello.",
                "Cuando el cuello femoral se fractura dentro de la cápsula articular, el desplazamiento desgarra o acoda los vasos retinaculares adheridos al periostio cervical y el sangrado queda atrapado a presión dentro de la cápsula. Por eso las fracturas intracapsulares desplazadas tienen riesgo mucho mayor de osteonecrosis y seudoartrosis que las fracturas intertrocantéricas extracapsulares.",
                "Un principio vascular paralelo ocurre en el astrágalo, cuya superficie está cubierta en más de sesenta por ciento por cartílago articular y carece de inserciones musculares. Su irrigación principal penetra por el cuello desde la arteria del canal del tarso, rama de la tibial posterior, y fluye de forma retrógrada hacia el cuerpo.",
                "Por esa anatomía retrógrada, una fractura desplazada del cuello del astrágalo interrumpe el aporte al cuerpo astragalino y eleva el riesgo de necrosis avascular en proporción directa al grado de desplazamiento y luxación articular. Comprender ambos mapas vasculares explica por qué la reducción anatómica urgente importa tanto en el cuello femoral joven como en el astrágalo.",
            ],
            "figura": _fig_png(
                "bases-nb3-irrigacion-cadera",
                "Detalle vascular del cuello femoral mostrando cómo el anillo arterial extracapsular emite ramas retinaculares ascendentes vulnerables al desplazamiento intracapsular.",
            ),
        },
        {
            "titulo": "Correlación de dermatomas, miotomas y nervios periféricos",
            "rotulos": [
                "Raíz L4 frente a nervio tibial anterior",
                "Raíz L5 frente a nervio peroneo común",
                "Raíz S1 y estabilidad del retropié",
                "Cómo distinguir radiculopatía de lesión periférica",
            ],
            "puntos": [
                "La raíz L4 controla principalmente al cuádriceps y al tibial anterior, otorga sensibilidad a la cara medial de la pierna y el maléolo medial y gobierna el reflejo rotuliano. En una lesión aislada del nervio femoral se debilita la extensión de la rodilla pero se respeta la aducción de cadera, que depende del nervio obturador.",
                "La raíz L5 inerva al extensor largo del hallux, al tibial posterior y al glúteo medio, y recoge la sensibilidad del dorso del pie hasta el primer espacio. En cambio, una lesión del nervio peroneo común en la cabeza del peroné debilita la dorsiflexión y la eversión, pero conserva intactos la inversión del tibial posterior y la abducción de cadera del glúteo medio.",
                "La raíz S1 gobierna la flexión plantar mediante el tríceps sural, la sensibilidad del borde lateral y la planta del pie, y el reflejo aquíleo. Su valoración siempre debe compararse con el lado sano pidiendo elevación repetida sobre la punta de un solo pie si el trauma lo permite.",
                "En el pase de visita, esa comparación entre tibial posterior, glúteo medio y peroneos resuelve en treinta segundos la pregunta clásica de guardia: un pie caído con inversión fuerte apunta a compresión periférica del peroneo común, mientras un pie caído con inversión débil y dolor irradiado orienta hacia radiculopatía L5 o lesión del nervio ciático.",
            ],
            "figura": {
                "archivo": "bases-inferior-piecaido",
                "descripcion": "Algoritmo clínico para diferenciar una radiculopatía L5 de una neuropatía periférica del peroneo común mediante tres movimientos clave.",
            },
            "ejercicio": {
                "pregunta": "Un paciente tras colocación de un yeso suropedálico apretado presenta pie caído, debilidad para evertir el pie y conservación completa de la inversión y de la abducción de cadera. ¿Cuál es la estructura afectada y cuál la primera acción?",
                "respuesta": "El nervio peroneo común a nivel del cuello del peroné. La primera acción inmediata es retirar o bivalvar el yeso y el vendaje hasta la piel para aliviar la compresión extrínseca.",
            },
        },
        {
            "titulo": "Zonas seguras de abordajes e inserción de clavos en miembro inferior",
            "rotulos": [
                "Nervio ciático en la cadera y el acetábulo",
                "Paquete poplíteo detrás de la rodilla",
                "Nervio safeno y vena safena magna medial",
                "Nervio sural y peroneo superficial en tobillo",
            ],
            "puntos": [
                "En la cadera posterior, el nervio ciático emerge bajo el músculo piriforme y desciende sobre los rotadores externos cortos protegido por ellos. Mantener la cadera extendida y la rodilla flexionada durante los abordajes posteriores reduce la tensión sobre el nervio y disminuye el riesgo de lesión por retracción.",
                "Detrás de la rodilla, la arteria poplítea queda fija proximalmente en el hiato del aductor y distalmente en el arco fibroso del sóleo, pegada a la cápsula posterior. Esta doble fijación explica su alta tasa de ruptura o trombosis intimal tras luxaciones de rodilla y el peligro al perforar la cortical posterior de la meseta tibial.",
                "En la cara anteromedial del tobillo, la vena safena magna y el nervio safeno discurren justo por delante del maléolo medial. Al realizar abordajes mediales o colocar tornillos maleolares, proteger ese paquete evita sangrado molesto e hipoestesia dolorosa en el borde interno del pie.",
                "En la cara lateral del tobillo, el nervio peroneo superficial cruza por delante del peroné distal mientras el nervio sural acompaña a la vena safena menor por detrás de los tendones peroneos. Respetar el plano subperióstico sobre la cresta peronea y evitar disecciones subcutáneas ciegas mantiene seguras ambas estructuras.",
            ],
            "figura": _fig_png(
                "bases-nb3-abordaje-tobillo",
                "Plano quirúrgico lateral del tobillo señalando la relación entre el maléolo peroneo, el nervio peroneo superficial hacia anterior y los tendones peroneos hacia posterior.",
            ),
        },
    ]
    t3["resumen"]["secciones"].extend(extra_t3)
    t3["guion"] = {
        "entrada": "Recorrer el miembro inferior en traumatología es seguir tres sistemas que nunca se separan: el anillo óseo que transmite tu peso, los vasos que nutren las articulaciones y los nervios que viajan dentro de compartimentos cerrados. Vamos de la pelvis al pie con visión directa de guardia y quirófano.",
        "puentes": [
            "Arranquemos por la pelvis: por qué nunca debes mirar una sola fractura en un anillo rígido.",
            "Bajemos unos centímetros hacia la cadera y entendamos la arquitectura vascular de la cabeza femoral.",
            "En la rodilla y el cuello del peroné aparece una bifurcación nerviosa que todo R1 debe dominar.",
            "Ahora analicemos el anillo pélvico como un circuito cerrado de fuerzas y lesiones combinadas.",
            "Observemos de cerca el trayecto de los vasos del cuello femoral y por qué el desplazamiento cambia el pronóstico.",
            "Pasemos a la rodilla para conectar cada ligamento con la dirección exacta de estabilidad que controla.",
            "Apliquemos la neuroanatomía a un clásico de guardia: localizar un pie caído sin depender de un solo signo.",
            "Bajemos al tobillo y al pie para ordenar mortaja, retropié, mediopié y antepié sin confundir términos.",
            "Entremos al laboratorio quirúrgico para practicar el abordaje lateral del maléolo peroneo.",
            "Ahora hagamos un corte transversal de la pierna: dominar sus cuatro compartimentos salva extremidades en urgencias.",
            "Comparemos las dos zonas vasculares más frágiles del miembro inferior: la cabeza femoral y el cuerpo del astrágalo.",
            "Ordenemos dermatomas, miotomas y nervios periféricos para separar en segundos una raíz lumbar de una compresión periférica.",
            "Cerremos revisando las zonas de peligro quirúrgico desde el nervio ciático hasta el tobillo.",
        ],
        "cierre": "Recuerda la regla del miembro inferior: en pelvis busca siempre la segunda lesión, en cadera y astrágalo piensa en la irrigación, en la pierna vigila los cuatro compartimentos y en el pie caído prueba siempre la inversión.",
    }
    data[2] = t3

    # =========================================================================
    # TEMA 4: bases-tejidos
    # =========================================================================
    t4 = data[3]
    t4["minutos"] = 22
    t4["resumen"]["secciones"][3]["figura"] = _fig_png(
        "bases-nb3-cartilago-capas",
        "Histología tridimensional del cartílago articular hialino: zona superficial tangencial resistente al cizallamiento, zona media transicional, zona profunda columnar perpendicular a la línea de marea (tidemark), cartílago calcificado y hueso subcondral vascularizado.",
    )
    t4["resumen"]["secciones"][7]["figura"] = _fig_png(
        "bases-nb3-tendon-entesis",
        "Organización jerárquica de la unidad músculo-tendón-hueso: haces musculares, fascículos de colágeno tipo I con patrón ondulado (crimp) e irrigación por paratendón, y transición gradual en la entesis fibrocartilaginosa hacia el hueso.",
    )
    t4["resumen"]["secciones"][8]["figura"] = _fig_png(
        "bases-nb3-artroscopia-rodilla",
        "Visión artroscópica de la articulación femorotibial mostrando un defecto osteocondral de espesor completo evaluado con gancho palpador frente al cartílago hialino sano y el menisco subyacente.",
    )
    extra_t4 = [
        {
            "titulo": "Matriz extracelular del cartílago: agua, colágeno II y proteoglicanos",
            "rotulos": [
                "Agua y lubricación bifásica bajo carga",
                "Colágeno tipo II frente a tipo I",
                "Agrecano y presión osmótica de hinchamiento",
                "Nutrición por difusión y efecto de la inmovilización",
            ],
            "puntos": [
                "El cartílago articular hialino contiene entre sesenta y cinco y ochenta por ciento de agua en peso húmedo. Cuando la articulación soporta carga, el desplazamiento lento del agua a través de una matriz muy poco permeable absorbe la mayor parte del esfuerzo compresivo y reduce drásticamente la fricción sobre la red sólida de colágeno.",
                "El colágeno tipo II constituye alrededor de noventa por ciento del colágeno del cartílago hialino sano y forma arcadas de Benninghoff que resisten la tensión y el cizallamiento en la superficie. Cuando una lesión profunda se repara mediante fibrocartílago, predomina el colágeno tipo I, que carece de esa arquitectura y tolera peor las cargas repetidas.",
                "Los proteoglicanos, encabezados por el agrecano unido al ácido hialurónico, poseen cargas negativas fijas en sus cadenas de sulfato de condroitina y queratán que atraen cationes y agua. Esa presión osmótica mantiene la matriz tensa y da al cartílago su rigidez frente a la compresión, mientras la red de colágeno frena su expansión excesiva.",
                "Como el cartílago adulto es avascular, aneural y alinfático, sus condrocitos se nutren casi por completo mediante difusión desde el líquido sinovial bombeado por la carga cíclica. Por eso la inmovilización rígida prolongada adelgaza el cartílago y reduce proteoglicanos, mientras la movilización precoz controlada preserva su trofismo.",
            ],
            "figura": _fig_png(
                "bases-nb3-cartilago-capas",
                "Arquitectura laminar del cartílago articular ilustrando cómo cambia la orientación de fibras y condrocitos desde la superficie articular hasta el hueso subcondral.",
            ),
            "ejercicio": {
                "pregunta": "Si un paciente con una lesión osteocondral focal recibe microfracturas que reclutan médula ósea subcondral, ¿qué tipo de tejido y colágeno predominan en el tejido de relleno y por qué difiere del cartílago original?",
                "respuesta": "Predomina el fibrocartílago rico en colágeno tipo I en lugar de cartílago hialino rico en colágeno tipo II y agrecano, por lo que tiene menor resistencia a largo plazo frente al cizallamiento y la carga cíclica.",
            },
        },
        {
            "titulo": "Entesis, tendón y ligamento: por qué fallan en sitios distintos",
            "rotulos": [
                "Cuatro zonas de la entesis fibrocartilaginosa",
                "Efecto del patrón ondulado (crimp) en la curva",
                "Zonas hipovasculares críticas en clínica",
                "Diferencia estructural entre tendón y ligamento",
            ],
            "puntos": [
                "La inserción directa o entesis fibrocartilaginosa amortigua el cambio brusco de rigidez entre un tejido blando y el hueso mediante cuatro capas continuas: tejido fibroso denso, fibrocartílago no calcificado, fibrocartílago calcificado separado por la línea de marea y hueso cortical. Esta transición evita concentraciones de esfuerzo destructivas.",
                "En reposo, las fibrillas de colágeno tipo I del tendón presentan un ondulamiento microscópico llamado crimp. Al iniciar la tracción, las fibras primero se enderezan en la región en pie o toe region con poca fuerza; luego responden de forma lineal elástica hasta cerca del cuatro por ciento de elongación y sufren microrroturas plásticas por encima de ese umbral.",
                "Algunos tendones presentan segmentos con irrigación precaria donde se concentran las roturas degenerativas: la zona crítica del tendón de Aquiles a dos a seis centímetros de su inserción calcánea, y la porción distal del supraespinoso cerca de su huella en el troquíter. Conocer estas zonas explica por qué fallan con traumas de baja energía.",
                "Aunque tendones y ligamentos comparten colágeno tipo I, los tendones alinean sus fibras casi de forma estrictamente paralela para transmitir tensión unidireccional del músculo al hueso, mientras los ligamentos tienen mayor proporción de elastina y fibras más entrecruzadas para resistir cargas multidireccionales entre dos huesos.",
            ],
            "figura": _fig_png(
                "bases-nb3-tendon-entesis",
                "Transición progresiva desde el vientre muscular y los fascículos tendinosos ondulados hasta la inserción ósea fibrocartilaginosa.",
            ),
        },
        {
            "titulo": "Fases de cicatrización tendinosa y principios de rehabilitación",
            "rotulos": [
                "Fase inflamatoria y debilidad inicial",
                "Fase proliferativa de colágeno tipo III",
                "Remodelación dirigida por carga controlada",
                "Adherencias en vainas sinoviales frente a paratendón",
            ],
            "puntos": [
                "Durante los primeros cinco a siete días tras una rotura o sutura tendinosa, la fase inflamatoria recluta neutrófilos y macrófagos para retirar tejido necrótico. En esta etapa la resistencia mecánica depende casi exclusivamente del calibre y la técnica de la sutura, pues el callo fibroso todavía no soporta tracción.",
                "Entre la primera y la sexta semana, los fibroblastos depositan abundante colágeno tipo III desorganizado en la fase proliferativa. Aunque el volumen tisular aumenta rápidamente, la resistencia a la tracción sigue siendo baja y una sobrecarga brusca provoca separación o gap en la reparación.",
                "A partir de la sexta semana y durante varios meses, la remodelación reemplaza progresivamente colágeno tipo III por colágeno tipo I alineado a lo largo del eje de tensión. Aplicar carga controlada y movilización precoz guiada estimula esa alineación y mejora la resistencia final frente a la inmovilización absoluta.",
                "Los tendones rodeados de vaina sinovial, como los flexores en zona dos de la mano, cicatrizan mediante mecanismos intrínsecos y extrínsecos con alto riesgo de adherencias que bloquean el deslizamiento. En contraste, los tendones envueltos por paratendón, como el de Aquiles, tienen mejor aporte vascular periférico pero requieren equilibrar protección contra elongación y movilidad temprana.",
            ],
            "figura": {
                "archivo": "bases-tejido-fibras",
                "descripcion": "Comparación de las fases de cicatrización tendinosa y muscular y cómo la carga controlada orienta las fibras de colágeno.",
            },
            "ejercicio": {
                "pregunta": "A las dos semanas de una reparación tendinosa, ¿por qué el tendón sigue teniendo alto riesgo de dehiscencia ante una contracción fuerte aunque ya exista tejido cicatricial abundante?",
                "respuesta": "Porque en la fase proliferativa predomina colágeno tipo III desorganizado con baja resistencia mecánica; la sustitución por colágeno tipo I alineado ocurre en la fase de remodelación a partir de la sexta semana.",
            },
        },
        {
            "titulo": "Lesiones musculares y efecto de la velocidad de carga",
            "rotulos": [
                "Unión miotendinosa como eslabón débil",
                "Contracción excéntrica y desgarros frecuentes",
                "Cicatriz fibrosa frente a regeneración por células satélite",
                "Velocidad de carga y patrón de falla ósea o ligamentosa",
            ],
            "puntos": [
                "La mayoría de los desgarros musculares por estiramiento ocurren en la unión miotendinosa, justo donde las miofibrillas se interdigitan con el tejido colágeno del tendón. Los músculos biarticulares con alto porcentaje de fibras rápidas tipo dos, como isquiotibiales, recto femoral y gastrocnemio medial, concentran la mayor incidencia.",
                "El mecanismo lesional típico es la contracción excéntrica, en la que el músculo intenta frenar un movimiento mientras es alargado por una fuerza externa. Como la tensión generada en contracción excéntrica supera la fuerza isométrica máxima, la sobrecarga supera con facilidad el límite estructural de la unión miotendinosa.",
                "El músculo esquelético posee capacidad real de regeneración gracias a las células satélite situadas bajo la lámina basal, que se activan para formar nuevas miofibrillas. Sin embargo, cuando el hematoma es grande o el tejido queda inmovilizado sin carga gradual, la proliferación de fibroblastos deposita cicatriz fibrosa que acorta el músculo y favorece recaídas.",
                "Finalmente, los tejidos viscoelásticos cambian su comportamiento según la velocidad de deformación: a baja velocidad de carga, un complejo ligamento-hueso suele fallar por avulsión ósea en la inserción; a alta velocidad de carga, el hueso se comporta más rígido y la falla tiende a ocurrir en el espesor del propio ligamento.",
            ],
            "figura": _fig_png(
                "bases-nb3-artroscopia-rodilla",
                "Evaluación directa de superficies articulares y estructuras intraarticulares que integra mecánica tisular y toma de decisiones quirúrgicas.",
            ),
        },
    ]
    t4["resumen"]["secciones"].extend(extra_t4)
    t4["guion"] = {
        "entrada": "En ortopedia no tratamos solo huesos: cada articulación depende de una superficie que amortigua, un cable que transmite fuerza, una banda que guía el movimiento y un motor contráctil. Hoy vamos a conectar la histología y la viscoelasticidad de estos cuatro tejidos con lo que realmente sucede cuando se lesionan y cicatrizan.",
        "puentes": [
            "Empecemos preguntándonos por qué el cartílago articular tiene tan poca capacidad de repararse por sí mismo.",
            "Para entender tendones y ligamentos, necesitamos ver cómo el tiempo cambia su respuesta mecánica.",
            "Y antes de entrar a las capas celulares, distingamos entre reparar con cicatriz y restaurar la función original.",
            "Bajemos al microscopio: recorramos las cuatro capas del cartílago articular desde la superficie hasta el hueso subcondral.",
            "Comparemos ahora dos defectos del mismo ancho pero distinta profundidad para ver cómo cambia el destino biológico.",
            "Interpretemos juntos los dos ensayos clásicos que definen a un material viscoelástico: fluencia y relajación.",
            "Observemos un ciclo completo de carga y descarga para entender la histéresis y la disipación de energía.",
            "Comparemos ahora cómo cicatriza un tendón frente a cómo se regenera el músculo esquelético.",
            "Apliquemos todo en el simulador de artroscopia de rodilla para describir con precisión una lesión condral.",
            "Profundicemos en la química del cartílago: cómo interactúan agua, colágeno tipo dos y proteoglicanos bajo carga.",
            "Veamos de cerca la entesis y el patrón ondulado del tendón para entender dónde y por qué ocurren las roturas.",
            "Repasemos las tres fases de cicatrización tendinosa y por qué la movilización controlada supera a la inmovilización rígida.",
            "Cerremos analizando las lesiones musculares excéntricas y cómo la velocidad de carga decide si falla el hueso o el ligamento.",
        ],
        "cierre": "Cuando planees una rehabilitación o una cirugía de partes blandas, piensa siempre en la biología del tejido: el cartílago vive de la carga cíclica, el tendón necesita tensión guiada para remodelar colágeno tipo uno y la velocidad de carga cambia dónde se rompe la estructura.",
    }
    data[3] = t4

    # =========================================================================
    # TEMA 5: bases-biomecanica
    # =========================================================================
    t5 = data[4]
    t5["minutos"] = 22
    t5["resumen"]["secciones"][6]["figura"] = _fig_png(
        "bases-nb3-carga-implantes",
        "Comparación mecánica de implantes en una diáfisis larga: placa cortical lateral con brazo de palanca excéntrico (izquierda) frente a clavo intramedular alineado con el eje mecánico central del hueso (derecha).",
    )
    t5["resumen"]["secciones"][7]["figura"] = _fig_png(
        "bases-nb3-biomateriales",
        "Biomateriales en cirugía ortopédica: clavo intramedular y placa bloqueada de aleación metálica junto a una prótesis total de cadera con par tribológico cabeza metálica sobre inserto de polietileno de ultra alto peso molecular.",
    )
    extra_t5 = [
        {
            "titulo": "Momento de inercia: por qué el radio domina la rigidez",
            "rotulos": [
                "Flexión y tercera potencia del espesor",
                "Torsión y cuarta potencia del radio",
                "Por qué un clavo más grueso cambia tanto",
                "Hueso tubular frente a barra maciza",
            ],
            "puntos": [
                "Cuando una placa se dobla bajo carga, su resistencia a la flexión no crece de forma lineal con el grosor, sino proporcional al cubo del espesor. Duplicar el grosor de una placa del mismo material multiplica por ocho su rigidez a la flexión, lo que explica por qué dos milímetros extra cambian radicalmente la estabilidad de un montaje.",
                "En un cilindro sometido a torsión o flexión, como un clavo intramedular o la diáfisis femoral, el momento polar de inercia crece con la cuarta potencia del radio externo menos la cuarta potencia del radio interno. Aumentar ligeramente el diámetro externo del clavo eleva de forma desproporcionada su resistencia a la torsión y a la fatiga.",
                "Este principio tiene aplicación directa en el quirófano: pasar de un clavo de ocho milímetros a uno de diez milímetros representa un incremento de apenas veinticinco por ciento en diámetro, pero más que duplica la rigidez torsional. Por eso elegir el diámetro adecuado tras el fresado protege al implante mientras consolida la fractura.",
                "La naturaleza aprovecha la misma ecuación en los huesos largos: distribuir la cortical lejos del eje neutro en forma de tubo hueco proporciona gran resistencia a la flexión y la torsión con mucho menos peso que una barra sólida del mismo diámetro.",
            ],
            "figura": _fig_png(
                "bases-nb3-carga-implantes",
                "Geometría y eje mecánico: una placa trabaja excéntricamente alejada del eje de carga, mientras un clavo intramedular comparte la carga alineado con el centro del hueso.",
            ),
            "ejercicio": {
                "pregunta": "Si duplicas el espesor de una placa rectangular manteniendo intactos el material, el ancho y la longitud, ¿por cuánto se multiplica su rigidez a la flexión?",
                "respuesta": "Se multiplica por ocho, porque el momento de inercia de área de una sección rectangular en flexión es proporcional al cubo del espesor (dos al cubo igual a ocho).",
            },
        },
        {
            "titulo": "Placa frente a clavo: brazo de palanca y carga compartida",
            "rotulos": [
                "Concepto de dispositivo que soporta carga frente a carga compartida",
                "Importancia del soporte cortical opuesto",
                "Longitud de trabajo en una placa puente",
                "Efecto del tornillo bloqueado como fijador interno",
            ],
            "puntos": [
                "Un implante que soporta toda la carga, llamado load-bearing, absorbe las fuerzas cuando existe conminución o defecto óseo sin contacto cortical; un ejemplo típico es una placa puente sobre una fractura conminuta. En cambio, un clavo intramedular fresado en una fractura transversa estable actúa como dispositivo load-sharing porque el hueso y el implante comparten la carga axial.",
                "Al colocar una placa sobre la superficie lateral del fémur, la carga axial del peso corporal genera un momento flexor por el brazo de palanca entre el eje mecánico y la placa. Si la cortical medial está intacta y reducida en contacto, la placa trabaja en tensión y el hueso absorbe compresión; si existe un defecto medial sin soporte, toda la flexión cicla sobre la placa y la lleva a falla por fatiga.",
                "En una placa puente, la distancia entre los dos tornillos más cercanos al foco de fractura se denomina longitud de trabajo. Una longitud de trabajo muy corta concentra la deformación en un segmento diminuto de placa y la vuelve excesivamente rígida o propensa a rotura; aumentarla moderadamente distribuye la flexión y estimula la formación de callo.",
                "En un tornillo convencional, la estabilidad depende de la fricción entre la placa y el hueso, lo que falla con facilidad en hueso osteoporótico. Un tornillo bloqueado se enrosca directamente en el orificio de la placa formando un ángulo fijo, de modo que el conjunto funciona como un fijador interno que resiste el arrancamiento incluso en hueso frágil sin comprimir el periostio.",
            ],
            "figura": _fig_png(
                "bases-nb3-carga-implantes",
                "Distribución de fuerzas en montaje extramedular frente a intramedular y papel de la longitud de trabajo y los bloqueos.",
            ),
        },
        {
            "titulo": "Acero inoxidable, titanio y cromo-cobalto: cómo elegir",
            "rotulos": [
                "Módulo de Young y blindaje por estrés",
                "Resistencia a fatiga, corrosión y sensibilidad a muescas",
                "Compatibilidad con resonancia magnética",
                "Cromo-cobalto en superficies articulares protésicas",
            ],
            "puntos": [
                "El hueso cortical tiene un módulo de Young cercano a dieciocho gigapascales. Las aleaciones de titanio rondan los ciento diez gigapascales, mientras el acero inoxidable 316L alcanza doscientos gigapascales y el cromo-cobalto supera doscientos veinte. Como el titanio se acerca más a la elasticidad del hueso, reduce el blindaje por estrés o stress shielding frente a aleaciones mucho más rígidas.",
                "El acero inoxidable es dúctil, económico y tolera bien el moldeado intraoperatorio, aunque contiene níquel y presenta menor resistencia a la fatiga que el titanio. El titanio forma una capa pasiva de óxido altamente biocompatible y resistente a la fatiga, pero es sensible a muescas: un rasguño superficial hecho con una pinza puede iniciar una grieta bajo carga cíclica.",
                "En estudios de imagen postoperatoria, los implantes de titanio generan mucho menos artefacto de susceptibilidad en resonancia magnética que el acero inoxidable, lo cual resulta valioso en cirugía de columna, tumores musculoesqueléticos o articulaciones que requerirán seguimiento por resonancia.",
                "Las aleaciones de cromo-cobalto destacan por su dureza superficial, baja tasa de desgaste y alto módulo de elasticidad. Por esas razones se emplean sobre todo en cabezas femorales y componentes femorales de rodilla que articulan contra polietileno, y rara vez en placas de osteosíntesis.",
            ],
            "figura": _fig_png(
                "bases-nb3-biomateriales",
                "Comparación visual de implantes de osteosíntesis y componentes protésicos según el equilibrio requerido entre módulo elástico, resistencia a fatiga y resistencia al desgaste.",
            ),
            "ejercicio": {
                "pregunta": "Un cirujano raya accidentalmente una barra de titanio con un instrumento metálico al moldearla. ¿Qué fenómeno mecánico hace que ese rasguño sea más peligroso en titanio que en acero inoxidable?",
                "respuesta": "La alta sensibilidad a muescas (notch sensitivity) del titanio: un defecto superficial actúa como concentrador de esfuerzos que reduce marcadamente el número de ciclos necesarios para iniciar una fractura por fatiga.",
            },
        },
        {
            "titulo": "Tribología, desgaste del polietileno y aflojamiento aséptico",
            "rotulos": [
                "Polietileno altamente entrecruzado",
                "Desgaste adhesivo, abrasivo y por tercer cuerpo",
                "Osteólisis mediada por macrófagos",
                "Carrera entre consolidación ósea y fatiga del implante",
            ],
            "puntos": [
                "En una artroplastia de cadera o rodilla, la superficie de soporte más utilizada es el polietileno de ultra alto peso molecular altamente entrecruzado mediante irradiación controlada. El entrecruzamiento reduce de forma notable la tasa de desgaste volumétrico frente al polietileno convencional, aunque disminuye ligeramente su resistencia a la fractura en bordes muy delgados.",
                "El desgaste en una prótesis ocurre por tres mecanismos principales: desgaste adhesivo entre microasperidades, desgaste abrasivo cuando una superficie dura raya a una más blanda y desgaste por tercer cuerpo cuando partículas de cemento o hueso quedan atrapadas en la interfaz articular.",
                "Las partículas submicrométricas de desgaste de polietileno son fagocitadas por macrófagos periprotésicos que liberan citocinas proinflamatorias como factor de necrosis tumoral alfa e interleucina uno. Esta señal activa osteoclastos mediante la vía RANK-RANKL, provocando osteólisis progresiva y aflojamiento aséptico del implante.",
                "Para el residente de primer año, la lección más importante de toda la biomecánica es que ningún metal dura para siempre bajo carga cíclica: toda osteosíntesis es una carrera contra el tiempo entre la consolidación biológica del hueso y la falla por fatiga del implante. Si el hueso no une, el implante inevitablemente se romperá o se aflojará.",
            ],
            "figura": _fig_png(
                "bases-nb3-biomateriales",
                "Par articular protésico metal-polietileno y mecanismos clave que determinan la longevidad de los biomateriales implantados.",
            ),
        },
    ]
    t5["resumen"]["secciones"].extend(extra_t5)
    t5["guion"] = {
        "entrada": "Dos barras del mismo metal pueden comportarse de maneras completamente distintas si cambias su grosor o su longitud. En ortopedia, cada tornillo, placa, clavo o prótesis obedece las mismas leyes físicas. Hoy vamos a traducir la biomecánica y los biomateriales a decisiones claras que usarás desde tu primera guardia en quirófano.",
        "puentes": [
            "Empecemos ordenando dos conceptos que nunca deben confundirse: fuerza aplicada y esfuerzo interno.",
            "Con el esfuerzo claro, pasemos de la pendiente de la curva a la rigidez real de un constructo.",
            "Antes de entrar en fórmulas, veamos por qué elegimos materiales distintos según la tarea mecánica.",
            "Hagamos ahora un cálculo guiado con unidades reales para que estas magnitudes dejen de ser abstractas.",
            "Separemos de una vez por todas qué depende del material y qué depende de la geometría del implante.",
            "Leamos juntos una curva completa de esfuerzo y deformación para ubicar el punto de fluencia y la falla.",
            "Pasemos al escenario real de quirófano: cómo responden distintos implantes cuando soportan millones de ciclos.",
            "Observemos una prótesis de cadera pieza por pieza y qué propiedad exige cada componente.",
            "Veamos ahora la ecuación que manda en el quirófano: el momento de inercia y por qué el grosor domina la rigidez.",
            "Comparemos placa lateral frente a clavo intramedular usando el brazo de palanca y la longitud de trabajo.",
            "Contrastemos acero inoxidable, titanio y cromo-cobalto para saber cuándo conviene cada aleación.",
            "Cerremos con tribología y desgaste del polietileno, y la gran ley de la osteosíntesis: consolidación frente a fatiga.",
        ],
        "cierre": "Llévate esta regla al quirófano: la geometría domina la rigidez por potencias de tres y cuatro, los tornillos bloqueados actúan como fijador interno y toda osteosíntesis es una carrera que el hueso debe ganar antes de que el metal se fatigue.",
    }
    data[4] = t5

    B1_PATH.write_bytes((json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print("OK: Bloque 1 actualizado con 5 temas ampliados, 12 láminas NB3 y guiones didácticos v4.")


if __name__ == "__main__":
    upgrade_b1()
