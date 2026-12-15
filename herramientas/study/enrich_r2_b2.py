"""Enriquece los 5 temas de TyO R2 Bloque 2 (Trauma Complejo de Miembro Inferior)
a >=1,750 palabras reales con tácticas de quirófano, periprotésicas y prevención de secuelas.
"""
from __future__ import annotations

import json
import pathlib

GALERIA = pathlib.Path(__file__).resolve().parents[2] / "apps" / "study" / "galeria"


def fig(archivo: str, descripcion: str, fmt: str = "png") -> dict:
    d = {"archivo": archivo, "descripcion": descripcion}
    if fmt != "svg":
        d["formato"] = fmt
    return d


def enrich() -> None:
    path = GALERIA / "tyo-r2-b2.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    add = {
        "r2-inf-subtrocanterica-femur-distal": (
            [
                {
                    "titulo": "Fracturas periprotésicas de fémur distal (Rorabeck) y subtrocantéricas atípicas",
                    "rotulos": ["Clasificación de Rorabeck sobre prótesis total de rodilla", "Interacción entre caja femoral cerrada y clavo retrógrado", "Planificación ante fractura femoral atípica por bifosfonatos"],
                    "puntos": [
                        "Con el envejecimiento poblacional, las fracturas supracondíleas alrededor de una prótesis total de rodilla son cada vez más frecuentes. La clasificación de Rorabeck-Lewis divide el problema en tres escenarios prácticos: tipo uno no desplazada con prótesis estable (raramente conservadora); tipo dos desplazada con componente femoral estable (osteosíntesis con placa bloqueada lateral MIPO o clavo retrógrado si el diseño de la caja intercondílea del implante es abierto); y tipo tres con componente femoral flojo o stock óseo distal insuficiente (revisión protésica con vástago largo o megaprótesis femoral distal).",
                        "Antes de indicar un clavo retrógrado en una fractura periprotésica de rodilla, verifica SIEMPRE el modelo exacto de la prótesis implantada: muchos diseños estabilizados posteriores tienen caja intercondílea metálica cerrada que bloquea físicamente el paso del clavo retrógrado, obligando a usar placa bloqueada lateral larga o doble placa.",
                        "En fracturas subtrocantéricas atípicas por uso prolongado de bifosfonatos, la cortical lateral es sumamente dura y esclerótica: fresa cuidadosamente un milímetro y medio por encima del diámetro del clavo para no estallar el canal, evita dejar cualquier brecha en la cortical lateral, suspende el bifosfonato y solicita siempre radiografía del fémur contralateral por alta bilateralidad.",
                    ],
                    "figura": fig("r2-inf-femur-extremos", "Integración de principios biomecánicos en fracturas periprotésicas, atípicas y complejas de ambos extremos femorales.", fmt="svg"),
                },
                {
                    "titulo": "Checklist de quirófano del R2 para extremos femorales",
                    "rotulos": ["Control de longitud, eje mecánico y rotación antes de bloquear", "Errores técnicos letales y criterios de revisión temprana", "Cierre, drenajes y profilaxis tromboembólica prolongada"],
                    "puntos": [
                        "En cualquier osteosíntesis de subtrocantérica o fémur distal, antes de apretar los tornillos finales ejecuta el triple control fluoroscópico: primero eje coronal con el cable del electrocauterio cruzando el centro de la rodilla sin varo ni valgo; segundo eje sagital evitando recurvatum distal o flexión proximal; y tercero rotación simétrica comparando el perfil del trocánter menor y la rotación de la cadera con el lado sano.",
                        "Los tres errores técnicos que condenan al fracaso mecánico son: iniciar el punto de entrada demasiado lateral en el trocánter mayor abriendo la fractura en varo, usar una placa lateral demasiado corta en fémur distal con todos los orificios llenos sobre la conminución creando un constructo excesivamente rígido que impide el callo, y omitir una placa medial de apoyo cuando la brecha cortical medial supera dos centímetros en fémur osteoporótico o conminuto. Ante un varo residual mayor de cinco grados o falla de fijación en la radiografía postoperatoria inmediata, la reintervención precoz es preferible a esperar meses de pseudoartrosis y rotura del implante.",
                        "Al concluir, recuerda que el fémur proximal y distal conllevan altísimo riesgo tromboembólico: prescribe tromboprofilaxis farmacológica prolongada (veintiocho a treinta y cinco días) más compresión neumática intermitente, ácido tranexámico perioperatorio y rehabilitación temprana enfocada en extensión completa de rodilla y activación de cuádriceps, revisando la consolidación seriada a las seis, doce y veinticuatro semanas antes de liberar carga irrestricta.",
                    ],
                    "figura": fig("inf-nb3-femur-fuerzas", "Verificación final de eje mecánico, rotación y estabilidad axial en cirugía compleja del fémur."),
                },
            ],
            [
                "Sumemos dos escenarios frecuentes de R2: las fracturas periprotésicas sobre prótesis de rodilla y las subtrocantéricas atípicas.",
                "Cerremos con el triple control fluoroscópico de quirófano y el protocolo tromboembólico postoperatorio.",
            ],
        ),
        "r2-inf-meseta-tibial": (
            [
                {
                    "titulo": "Sustitutos óseos, artroscopia asistida y reconstrucción de fracturas bicondíleas",
                    "rotulos": ["Autoinjerto, aloinjerto y cemento de fosfato cálcico en meseta", "Cuándo aporta valor real la asistencia artroscópica", "Secuencia ordenada en meseta Schatzker VI"],
                    "puntos": [
                        "Al elevar un platillo tibial hundido queda un vacío metafisario subcondral que debe rellenarse para evitar el colapso secundario. Aunque el autoinjerto de cresta ilíaca es el patrón biológico clásico, el cemento injectable de fosfato cálcico (biodegradable y osteoconductor) ha demostrado en ensayos clínicos mayor resistencia compresiva inmediata y menor pérdida de reducción tardía que el injerto esponjoso tradicional, sin morbilidad en la zona donadora.",
                        "La fijación asistida por artroscopia (ARIF) es una técnica elegante reservada exclusivamente para fracturas de baja energía Schatzker tipos uno, dos y tres sin disrupción capsular grave: permite confirmar reducción milimétrica del cartílago y suturar desgarros meniscales periféricos con mínima disección, pero está CONTRAINDICADA en fracturas de alta energía tipos cuatro a seis por riesgo de extravasación masiva de líquido y síndrome compartimental agudo.",
                        "En una fractura compleja Schatzker seis con disociación metafisodiafisaria, reconstruye primero la columna medial/posteromedial por vía posteromedial (estableciendo la longitud, controlando el fragmento coronal posterior y evitando el varo), luego reconstruye el bloque articular lateral y su hundimiento por vía anterolateral con elevador subcondral e injerto de soporte más tornillos subcondrales en balsa ('rafting'), y finalmente conecta el bloque articular completo a la diáfisis tibial verificando el eje mecánico con el cable del electrocauterio y la estabilidad ligamentaria bajo anestesia antes de cerrar.",
                    ],
                    "figura": fig("r2-inf-meseta-schatzker", "Integración de injerto subcondral, tornillos en balsa y secuencia medial-antes-que-lateral en fracturas bicondíleas.", fmt="svg"),
                },
                {
                    "titulo": "Complicaciones mayores y checklist final del R2 en meseta tibial",
                    "rotulos": ["Infección profunda, artrofibrosis y varo residual", "Abordaje posterolateral de Frosch para el cuadrante posterolateral", "Manejo de la artritis postraumática y cuidados de piel"],
                    "puntos": [
                        "Las tres complicaciones que determinan la discapacidad a largo plazo tras una meseta tibial son: infección profunda de sitio quirúrgico (casi siempre ligada a operar demasiado pronto o a puentes cutáneos estrechos), pérdida de extensión completa de la rodilla por artrofibrosis (incluso diez grados de flexo residual producen cojera dolorosa y fatiga del cuádriceps) y colapso en varo por falta de soporte posteromedial. Recuerda además que las fracturas de meseta tibial Schatzker cuatro a seis conllevan hasta un diez a quince por ciento de lesiones meniscales, de ligamento cruzado anterior o de la arteria poplítea que deben documentarse desde urgencias.",
                        "Cuando la tomografía axial demuestra un fragmento hundido o cizallado en la columna posterolateral que no puede reducirse ni sostenerse adecuadamente con una placa anterolateral estándar, el abordaje posterolateral de Frosch ofrece una solución elegante sin osteotomía del peroné: a través de una sola incisión cutánea lateral abre dos ventanas profundas, una anterior al ligamento colateral lateral para ver la articulación y otra posterior al tendón del bíceps femoral protegiendo sistemáticamente el nervio peroneo común para colocar una placa de sostén directa posterior, deteniendo la disección distal a unos cuatro o cinco centímetros bajo la línea articular para no lesionar la arteria tibial anterior al cruzar la membrana interósea.",
                        "En el pase de visita postoperatorio exige desde el día uno una almohada bajo el TALÓN —nunca debajo de la rodilla— para garantizar extensión completa a cero grados, inicia movilización pasiva y activa asistida tan pronto las heridas estén secas, vigila cualquier drenaje seroso persistente más allá del quinto día como alarma de infección precoz y refuerza con el paciente que el respeto estricto de las ocho a doce semanas sin carga completa protege directamente el cartílago reconstruido frente a la artrosis postraumática.",
                    ],
                    "figura": fig("inf-nb3-tibia-clavo", "Alineación del eje mecánico tibial completo para prevenir sobrecarga compartimental y artrosis acelerada de la rodilla."),
                    "ejercicio": {
                        "pregunta": "¿Por qué está contraindicada la asistencia artroscópica con bomba de irrigación a presión en fracturas de meseta tibial Schatzker V y VI?",
                        "respuesta": "Porque la disrupción capsular y metafisaria extensa permite la extravasación masiva de líquido hacia los compartimentos de la pierna, precipitando un síndrome compartimental agudo iatrogénico.",
                    },
                },
            ],
            [
                "Revisemos el relleno subcondral con fosfato cálcico, cuándo sirve la asistencia artroscópica y el orden exacto en Schatzker seis.",
                "Cerremos con la prevención de infección, el truco de la almohada bajo el talón contra el flexo y el checklist postoperatorio.",
            ],
        ),
        "r2-inf-pilon-tibial": (
            [
                {
                    "titulo": "Planificación por columnas en pilón tibial y control de la mortaja",
                    "rotulos": ["Lectura axial de la incisura peronea y techo anterior", "Abordaje posterolateral para Volkmann + peroné en un solo plano", "Tornillos independientes frente a placas de bajo perfil"],
                    "puntos": [
                        "En la TC axial del pilón tibial observa detenidamente tres detalles que evitan sorpresas en quirófano: primero si el fragmento posterior de Volkmann está rotado o desplazado proximalmente (lo cual indica iniciar por vía posterolateral en decúbito prono para fijar simultáneamente peroné y borde posterior); segundo si existe impactación central del techo tibial que requiere ventana a través del trazo anterior de Chaput abriéndolo 'como un libro' para desimpactar los fragmentos contra la cúpula del astrágalo; y tercero la congruencia de la incisura peronea para evitar diástasis sindesmal.",
                        "El abordaje posterolateral en decúbito prono (entre el tendón de Aquiles y los tendones peroneos, elevando el flexor largo del hallux para proteger el paquete tibial posterior medial) es una herramienta invaluable de R2 cuando el fragmento de Volkmann es grande: permite colocar una placa antiglide posterior que convierte una fractura AO 43C en un patrón mucho más sencillo de completar por delante.",
                        "Usa siempre implantes anatómicos precontorneados de bajo perfil (2.7 o 3.5 mm) en lugar de placas gruesas de 4.5 mm bajo la piel delgada medial, verifica en las vistas fluoroscópicas de mortaja y lateral que el ángulo distal tibial anterior (normal ~80°), el ángulo distal tibial lateral (normal ~89°) y la relación centrada del domo astragalino bajo la tibia queden completamente restaurados, y evita proyectar tornillos largos dentro del espacio articular subcondral.",
                    ],
                    "figura": fig("r2-inf-pilon-etapas", "Lectura tridimensional de las columnas del pilón tibial para combinar abordaje posterolateral y anterolateral respetando puentes cutáneos.", fmt="svg"),
                },
                {
                    "titulo": "Pilón abierto, defectos óseos y checklist de seguridad de partes blandas",
                    "rotulos": ["Manejo ortoplástico urgente en pilón tibial expuesto", "Elección de incisiones según columna y respeto del puente cutáneo", "Cuándo elegir clavo retrógrado tibiotalocalcáneo de salvamento", "Cuidados estrictos de herida y prevención de equino"],
                    "puntos": [
                        "En un pilón tibial expuesto (frecuentemente herida transversal medial por salida de la metáfisis tibial en valgo), administra antibiótico IV en menos de una hora, realiza desbridamiento meticuloso de todo hueso cortical suelto avascular y coloca fijador externo en delta junto con espaciador de cemento con antibiótico si hay pérdida metafisaria, coordinando cobertura temprana con colgajo libre si existe defecto cutáneo medial.",
                        "La planificación de los abordajes definitivos depende del mapa de la tomografía axial y del estado real de la piel: el abordaje anterolateral de Bohler (entre el compartimento anterior y el peroné, protegiendo la rama superficial del nervio peroneo) brinda cobertura muscular directa sobre la placa y exposición excelente del fragmento de Chaput y la columna lateral; el abordaje anteromedial (medial al tibial anterior) expone el maléolo medial y la columna medial pero exige manipulación exquisitamente atraumática sin despegar colgajos subcutáneos; y cuando combinas dos incisiones, conserva siempre un puente cutáneo sano de al menos seis a siete centímetros para evitar necrosis de banda central.",
                        "En adultos mayores frágiles, diabéticos con neuropatía avanzada o pilones catastróficos con cartílago irrecuperable, una artrodesis primaria con clavo intramedular retrógrado tibiotalocalcáneo (TTC) a través de incisiones mínimas ofrece estabilidad inmediata, baja morbilidad cutánea y retorno rápido a la marcha con calzado cómodo.",
                        "Al terminar todo procedimiento de pilón tibial confirma que no exista tensión al cerrar con puntos atraumáticos de Allgöwer-Donati, coloca férula bien almohadillada manteniendo el pie a noventa grados neutros para prevenir contractura en equino, eleva estrictamente la extremidad durante las primeras setenta y dos horas e inicia dorsiflexión activa suave en cuanto los bordes cutáneos sellen sin flictenas ni exudado.",
                    ],
                    "figura": fig("asepsia-nb3-vestido-quirurgico", "Disciplina estéril estricta y manejo atraumático de la piel distal como pilares contra la infección en cirugía del pilón tibial."),
                    "ejercicio": {
                        "pregunta": "En un pilón tibial con un gran fragmento posterior de Volkmann desplazado hacia proximal y fractura desplazada del peroné, ¿qué abordaje único permite fijar ambas estructuras con excelente cobertura muscular?",
                        "respuesta": "El abordaje posterolateral (entre el tendón de Aquiles y los tendones peroneos, protegiendo el nervio sural y elevando el flexor largo del hallux para cuidar el paquete tibial posterior).",
                    },
                },
            ],
            [
                "Profundicemos en el abordaje posterolateral en prono, la apertura 'en libro' de Chaput y los implantes de bajo perfil.",
                "Cerremos revisando el pilón expuesto, el salvamento con clavo tibiotalocalcáneo en huéspedes frágiles y los cuidados de herida.",
            ],
        ),
        "r2-inf-calcaneo-astragalo": (
            [
                {
                    "titulo": "Detalles técnicos de reducción en calcáneo y protección de estructuras mediales",
                    "rotulos": ["Corrección del varo con clavo de Schanz en la tuberosidad", "Cuidado del paquete neurovascular medial y flexor largo del hallux", "Verificación en vistas de Broden y axial de Harris"],
                    "puntos": [
                        "Al reducir un calcáneo por el abordaje del seno del tarso, el truco técnico que desbloquea toda la cirugía es insertar un clavo de Schanz de cinco milímetros desde posterior en la tuberosidad calcánea para aplicar tracción axial hacia abajo y atrás seguida de valguización: esto desimpacta el talón acortado, corrige el varo y abre espacio para elevar limpiamente la carilla posterior contra el astrágalo.",
                        "Al colocar los tornillos transversales desde la pared lateral hacia el sustentaculum tali medial, controla cuidadosamente la longitud y dirección del taladro: perforar en exceso la cortical medial lesiona el tendón flexor largo del hallux (causando dedo en garra del hallux por atrapamiento) o las ramas del nervio tibial posterior.",
                        "Verifica siempre la calidad de la reducción bajo fluoroscopia con dos vistas especiales: la vista axial de Harris (confirma corrección del varo y estrechamiento del talón) y la serie de Broden (rotación interna de cuarenta y cinco grados inclinando el haz de diez a cuarenta grados cefálico para barrer de adelante atrás toda la congruencia de la carilla subtalar posterior).",
                    ],
                    "figura": fig("inf-nb3-calcaneo-bohler", "Restauración tridimensional de altura, longitud, ángulo de Böhler y congruencia subtalar verificable en proyecciones de Harris y Broden."),
                },
                {
                    "titulo": "Fracturas complejas de cuello/cuerpo del astrágalo y cuidados postoperatorios",
                    "rotulos": ["Tornillos posteroanteriores frente a anteroposteriores y minipacas", "Qué hacer en extrusión completa del astrágalo (astrágalo faltante)", "Urgencia cutánea en fractura en lengüeta y vigilancia de artrosis subtalar"],
                    "puntos": [
                        "Biomecánicamente, los tornillos insertados de posterior a anterior (desde el proceso posterolateral hacia la cabeza astragalina) ofrecen mayor resistencia que los anteroposteriores, pero requieren gran cuidado para no lesionar el flexor largo del hallux ni la arteria tibial posterior; en conminución medial o lateral del cuello, combinar una minipaca anatómica de sostén (2.0/2.4 mm) en el lado conminuto con tornillos de posición en el lado opuesto es hoy la técnica más segura contra el varo.",
                        "En traumatismos extremos con extrusión abierta completa del astrágalo ('missing talus'), si el hueso se recupera relativamente íntegro y puede desbridarse rigurosamente de inmediato (lavado abundante con salina y clorhexidina/betadine diluido) sin contaminación masiva de granja, muchos centros realizan reimplantación inmediata (con fijador externo temporal) para preservar el stock óseo, aun aceptando alto riesgo de necrosis y posible artrodesis diferida.",
                        "En la guardia jamás confundas una fractura de calcáneo en lengüeta ('tongue-type' de Essex-Lopresti) con un calcáneo convencional que puede esperar dos semanas: la tracción del tendón de Aquiles levanta la tuberosidad posterior contra la piel del talón y provoca isquemia cutánea con necrosis de espesor total en menos de seis a doce horas, por lo que exige reducción urgente y fijación percutánea inmediata. En ambos huesos del retropié, mantén vigilancia estricta de heridas, elevación continua, prohibición absoluta de tabaco, profilaxis tromboembólica y movilidad temprana sin carga de tobillo y articulación subtalar, advirtiendo desde el inicio sobre el riesgo real de artrosis subtalar que a futuro podría requerir artrodesis in situ.",
                    ],
                    "figura": fig("inf-nb3-astragalo-vascular", "Preservación del aporte vascular remanente y prevención de colapso en varo en las fracturas complejas del cuello y cuerpo astragalino."),
                    "ejercicio": {
                        "pregunta": "¿Qué dos proyecciones fluoroscópicas especiales confirman respectivamente el eje axial (varo/ancho) y la congruencia completa de la carilla subtalar posterior durante una cirugía de calcáneo?",
                        "respuesta": "La proyección axial de Harris confirma la corrección del varo y anchura del talón, y las proyecciones seriadas de Broden barren de adelante hacia atrás toda la carilla subtalar posterior.",
                    },
                },
            ],
            [
                "Revisemos los gestos finos del seno del tarso en calcáneo, la protección del flexor largo del hallux y las vistas de Harris y Broden.",
                "Cerremos profundizando en fijación con minipacas en astrágalo, manejo del astrágalo extruido y seguimiento funcional.",
            ],
        ),
        "r2-inf-ligamentos-rodilla-pie": (
            [
                {
                    "titulo": "Lesiones de esquina posteromedial, nervio peroneo y estadificación en rodilla",
                    "rotulos": ["Anatomía del complejo medial (LCM superficial, profundo y POL)", "Manejo del pie caído por parálisis peronea en luxación de rodilla", "Cirugía en un tiempo frente a dos tiempos en KD-IV"],
                    "puntos": [
                        "En una luxación Schenck KD-IIIM o KD-IV, además de ambos cruzados se desgarra el complejo medial: ligamento colateral medial superficial, cápsula profunda y ligamento oblicuo posterior (POL). Mientras las lesiones mediales en el origen femoral suelen cicatrizar bien, las avulsiones distales bajo la pata de ganso (lesión tipo Stener de la rodilla) quedan interpuestas fuera de su lecho y requieren reparación o reconstrucción quirúrgica para evitar valgo e inestabilidad rotatoria anteromedial.",
                        "Cuando el paciente presenta pie caído por lesión del nervio peroneo común tras luxación de rodilla (hasta cuarenta por ciento en KD-IIIL), la recuperación espontánea completa ocurre en menos de la mitad de los casos. Indica desde el primer día una ortesis tobillo-pie (AFO) para prevenir contractura en equino, explora el nervio directamente durante el abordaje lateral de la esquina posterolateral para descartar sección completa y, si no hay recuperación eléctrica a los seis meses, considera transferencia del tendón tibial posterior al dorso del pie.",
                        "En lesiones masivas KD-IV con gran rigidez inicial o lesiones vasculares reparadas, algunos centros dividen la reconstrucción en dos etapas (primero LCP y esquinas colaterales o fijador temporal, y después LCA), aunque la tendencia moderna con buena movilidad preoperatoria es la reconstrucción anatómica temprana en un solo tiempo dentro de las primeras tres semanas.",
                    ],
                    "figura": fig("r2-inf-rodilla-chopart", "Integración de la estrategia quirúrgica en rodilla multiligamentaria (KD-I a KD-V) junto con el manejo de secuelas neurológicas y del mediopié.", fmt="svg"),
                },
                {
                    "titulo": "Complicaciones tardías en Lisfranc y Chopart y checklist de mediopié",
                    "rotulos": ["Evaluación de reducción anatómica en los tres planos del pie", "Fractura en cascanueces del cuboides y artrosis de mediopié", "Errores clásicos del R2 en rodilla y mediopié complejos"],
                    "puntos": [
                        "En una cirugía de Lisfranc o Chopart, la calidad de la reducción anatómica (escalón y diástasis menores de dos milímetros en las tres columnas y arco longitudinal medial preservado en la proyección lateral) es el único predictor técnico que controla el cirujano para evitar dolor crónico. Confirma además la línea de Meary entre el eje del astrágalo y el primer metatarsiano para evitar un pie plano postraumático rígido.",
                        "Ante abducción forzada del antepié en lesiones de Chopart, busca siempre la fractura por aplastamiento lateral en cascanueces ('nutcracker') del cuboides: si la columna lateral queda acortada, el pie se desvía en abducción y sobrecarga el borde medial, por lo que requiere distracción temporal con fijador puente o minipaca puente lateral con injerto óseo. Cuando persiste dolor artrósico incapacitante años después de una osteosíntesis de Lisfranc o de una lesión perdida, la artrodesis selectiva realineadora de las articulaciones tarsometatarsianas primera a tercera (o triple artrodesis en Chopart grave) ofrece alivio predecible del dolor y recuperación estable de la marcha.",
                        "Evita tres errores graves de segundo año: dar de alta una rodilla multiligamentaria 'estable en la radiografía' sin medir índice tobillo-brazo y vigilar veinticuatro horas, fijar el ligamento cruzado anterior dejando el cruzado posterior flojo en subluxación posterior fija, y artrodesar la cuarta y quinta articulaciones tarsometatarsianas destruyendo la flexibilidad natural de la columna lateral del pie.",
                    ],
                    "figura": fig("inf-nb3-lisfranc", "Verificación final de alineación anatómica sin diástasis (>2 mm) en las columnas medial y media preservando la movilidad de la columna lateral."),
                    "ejercicio": {
                        "pregunta": "En una luxación de rodilla KD-IIIL con parálisis completa del nervio peroneo común, ¿qué dispositivo sencillo debes indicar desde el primer día y qué cirugía reconstructiva existe si el nervio no recupera?",
                        "respuesta": "Una ortesis tobillo-pie (AFO) desde el día uno para prevenir contractura en equino; si no hay recuperación tras 6–12 meses, se puede realizar transferencia del tendón tibial posterior al dorso del pie para restaurar la dorsiflexión activa.",
                    },
                },
            ],
            [
                "Revisemos el complejo medial (incluida la lesión tipo Stener tibial), el manejo del pie caído peroneo y la cirugía en uno o dos tiempos.",
                "Cerremos con las metas de reducción en mediopié, la artrodesis de salvamento y los tres errores críticos de R2 en rodilla y pie.",
            ],
        ),
    }

    for t in data:
        slug = t["slug"]
        if slug in add:
            secs, bridges = add[slug]
            t["resumen"]["secciones"].extend(secs)
            t["guion"]["puentes"].extend(bridges)

    path.write_bytes((json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print("OK: R2 Bloque 2 enriquecido.")


if __name__ == "__main__":
    enrich()
