"""Actualiza Bloque 3 (Principios AO y Manejo Conservador de Fracturas)
a ~1,950-2,150 palabras/tema con secciones clínicas profundas, láminas NB3 y guiones v4,
preservando intactas las secciones, laboratorios y pruebas existentes.
"""
from __future__ import annotations

import json
import pathlib

GALERIA = pathlib.Path(__file__).resolve().parents[2] / "apps" / "study" / "galeria"


def fig(archivo: str, descripcion: str, formato: str = "png") -> dict:
    d = {"archivo": archivo, "descripcion": descripcion}
    if formato != "svg":
        d["formato"] = formato
    return d


def upgrade_b3() -> None:
    path = GALERIA / "tyo-r1-b3.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    updates = {
        "ao-principios": {
            "extra": [
                {
                    "titulo": "Evolución de los cuatro principios AO: de mecánica pura a biología",
                    "rotulos": ["Los cuatro principios AO modernos", "De reducción anatómica universal a reducción funcional diafisaria", "Respeto del periostio y del hematoma fracturario"],
                    "puntos": [
                        "Los cuatro principios modernos de la fundación AO resumen toda la cirugía moderna de fracturas: primero, reducción y fijación para restaurar las relaciones anatómicas (anatómica exacta en articulaciones; longitud, eje y rotación en diáfisis); segundo, fijación que brinde estabilidad absoluta o relativa según la personalidad de la fractura; tercero, preservación del aporte sanguíneo tanto de los tejidos blandos como del hueso mediante técnicas atraumáticas; y cuarto, movilización activa precoz y segura tanto de la extremidad lesionada como del paciente.",
                        "La gran transformación histórica de la ortopedia fue entender que desperiostizar agresivamente una diáfisis conminuta para atornillar cada esquirla ('carpintería ósea') destruye la vascularización y causa seudoartrosis e infección. Hoy reservamos la exposición abierta y reducción anatómica milimétrica para las superficies articulares y el antebrazo, mientras en diáfisis conminutas de fémur, tibia o húmero aplicamos reducción indirecta y osteosíntesis mínimamente invasiva (MIPO o clavo cerrado).",
                        "Conservar el hematoma fracturario y las inserciones musculares sobre los fragmentos intermedios mantiene vivos los factores de crecimiento y células osteoprogenitoras: en biología de fracturas, un fragmento ligeramente desplazado pero vascularizado vale mucho más que un fragmento perfectamente alineado pero completamente desvascularizado.",
                    ],
                    "figura": fig("bases-nb3-consolidacion", "Contraste directo entre estabilidad absoluta con consolidación primaria (arriba) y estabilidad relativa con formación de callo perióstico vascularizado (abajo)."),
                },
                {
                    "titulo": "Teoría de la deformación de Perren y el error fatal de la rigidez intermedia",
                    "rotulos": ["Menos de 2 %, de 2 a 10 % y más de 10 %", "Por qué una brecha diminuta con movilidad fracasa", "Cómo ajustar la rigidez del constructo al patrón de fractura"],
                    "puntos": [
                        "La teoría de la deformación (strain) de Perren explica cómo el micromovimiento local controla qué tejido puede sobrevivir en el foco de fractura. La deformación equivale al cambio de longitud dividido entre el ancho inicial de la brecha. El hueso laminar tolera menos de dos por ciento de deformación (estabilidad absoluta → consolidación directa); el cartílago y el callo blando toleran entre dos y diez por ciento (estabilidad relativa → consolidación secundaria con callo); y por encima de diez por ciento solo sobrevive tejido de granulación fibroso, llevando a seudoartrosis hipertrófica.",
                        "De aquí surge la trampa más importante de toda la osteosíntesis: una fractura transversa simple con una brecha diminuta de un milímetro que se fija con una placa demasiado flexible sin compresión experimenta enorme deformación relativa (un movimiento de solo medio milímetro ya representa cincuenta por ciento de deformación) y fracasa en seudoartrosis; en cambio, esa misma movilidad repartida entre diez fragmentos de una fractura conminuta produce baja deformación local y consolida rápidamente con callo abundante.",
                        "Por eso debes elegir conscientemente UN solo modo mecánico por foco: o compresión con estabilidad absoluta (reducción anatómica sin brecha) o puente con estabilidad relativa (dejando suficiente longitud de trabajo para repartir la carga), nunca un término medio ambiguo.",
                    ],
                    "figura": fig("bases-nb3-carga-implantes", "Correlación entre la elección del implante (placa frente a clavo), la distribución de deformación y el patrón esperado de consolidación."),
                },
                {
                    "titulo": "Personalidad de la fractura y planificación preoperatoria paso a paso",
                    "rotulos": ["Tres pilares de la personalidad de la fractura", "Dibujar el plan táctico antes de entrar a sala", "Evaluación de calidad de la reducción en quirófano"],
                    "puntos": [
                        "Antes de elegir implante, define siempre la 'personalidad de la fractura' analizando tres factores juntos: la fractura misma (localización, conminución, compromiso articular), la envoltura de partes blandas (edema, flictenas, exposición, Tscherne) y el paciente (edad fisiológica, calidad ósea, diabetes, tabaco y metas funcionales).",
                        "La planificación preoperatoria formal de la AO incluye cuatro elementos escritos o digitales: posicionamiento del paciente y acceso del arco en C, abordaje quirúrgico, táctica paso a paso de reducción (tracción, pinzas, placas de asistencia) y secuencia de implantes con plan B de rescate si la calidad ósea falla.",
                        "Al finalizar cualquier fijación interna, comprueba tres criterios antes de cerrar: alineación en dos planos ortogonales, congruencia articular sin tornillos intraarticulares bajo fluoroscopia dinámica y movilidad pasiva fluida de las articulaciones vecinas para autorizar rehabilitación precoz.",
                    ],
                    "ejercicio": {
                        "pregunta": "Una fractura simple transversa de diáfisis humeral se fija con placa puente dejando una brecha abierta de 2 mm sin compresión y tornillos muy pegados al foco. ¿Qué problema mecánico predice la teoría de Perren?",
                        "respuesta": "Genera alta deformación local (>10 %) concentrada en una brecha única pequeña junto con alta concentración de esfuerzos en la placa, predisponiendo a retraso de consolidación, seudoartrosis y rotura de la placa por fatiga.",
                    },
                },
            ],
            "guion": {
                "entrada": "Los principios AO son la brújula de toda la cirugía de fracturas. No se trata de memorizar nombres de placas, sino de entender qué estabilidad necesita cada hueso para que la biología haga su trabajo. Hoy vamos a unir mecánica, deformación y biología con casos concretos.",
                "puentes": [
                    "Empecemos separando el problema de la superficie articular del problema de la diáfisis.",
                    "Comparemos ahora estabilidad absoluta frente a estabilidad relativa y el tipo de callo que produce cada una.",
                    "Traduzcamos el movimiento entre fragmentos a porcentaje de deformación en el foco.",
                    "Practiquemos en la estación de reducción articular por qué aquí cada milímetro cuenta.",
                    "Pasemos a la reducción indirecta, donde preservar la vascularización manda sobre el contacto exacto.",
                    "Veamos cómo traducir la estabilidad conseguida en una prescripción segura de movilidad temprana.",
                    "Apliquemos todo en un taller de lectura en dos proyecciones.",
                    "Repasemos ahora los cuatro principios AO modernos y el giro histórico hacia la osteosíntesis biológica.",
                    "Profundicemos en la teoría de deformación de Perren y el error clásico de la rigidez intermedia.",
                    "Cerremos integrando la personalidad de la fractura y la planificación preoperatoria paso a paso.",
                ],
                "cierre": "Recuerda la regla AO de oro: reducción anatómica y estabilidad absoluta en articulaciones y trazos simples comprimidos; longitud, eje, rotación y estabilidad relativa en diáfisis conminutas, siempre protegiendo la biología de partes blandas.",
            },
        },
        "ao-implantes": {
            "extra": [
                {
                    "titulo": "Anatomía del tornillo ortopédico y principios de tracción (lag screw)",
                    "rotulos": ["Diámetro externo, diámetro de núcleo y paso de rosca", "Tornillo cortical frente a tornillo de esponjosa", "Técnica de tracción por deslizamiento y orientación ideal"],
                    "puntos": [
                        "Para elegir y colocar bien un tornillo debes conocer sus partes: el diámetro externo (cresta de rosca) determina la resistencia al arrancamiento en hueso; el diámetro de núcleo (alma) determina la resistencia a la torsión y rotura (proporcional al cubo del diámetro); y el paso es la distancia entre dos crestas consecutivas. Los tornillos corticales tienen rosca fina y paso estrecho para cortical dura, mientras los de esponjosa tienen rosca profunda y paso ancho para maximizar agarre en metáfisis blanda.",
                        "Un tornillo de compresión interfragmentaria (lag screw) funciona únicamente cuando la rosca agarra el fragmento lejano y se desliza libremente por el fragmento cercano. Esto se consigue de dos maneras: usando un tornillo parcialmente roscado de esponjosa (asegurando que TODAS las roscas crucen más allá del trazo) o usando un tornillo cortical totalmente roscado mediante técnica de sobreperforación (orificio deslizador del diámetro externo en la cortical cercana y orificio roscado del diámetro de núcleo en la cortical lejana).",
                        "En trazos oblicuos diafisarios, el tornillo de tracción debe colocarse bisectando la perpendicular al eje del hueso y la perpendicular al plano de fractura para maximizar la compresión sin deslizar los fragmentos. Además, un tornillo de tracción aislado en una diáfisis de carga nunca resiste solo las fuerzas de torsión y flexión: siempre se protege con una placa de neutralización.",
                    ],
                    "figura": fig("bases-nb3-biomateriales", "Componentes y geometría de placas bloqueadas, tornillos corticales y clavos intramedulares empleados en osteosíntesis moderna."),
                },
                {
                    "titulo": "Cinco funciones de las placas y reglas de uso de tornillos bloqueados",
                    "rotulos": ["Neutralización, compresión, contrafuerte, puente y tirante", "Por qué nunca se mezclan mal tornillos convencionales y bloqueados", "Longitud de placa, densidad de tornillos y longitud de trabajo"],
                    "puntos": [
                        "Una misma placa anatómica cambia de nombre según la función biomecánica que le das en quirófano: placa de neutralización (protege un tornillo de tracción interfragmentaria), placa de compresión dinámica (usa orificios ovalados excéntricos para comprimir un trazo transverso), placa de contrafuerte o sostén (resiste fuerzas de cizallamiento en metáfisis como meseta tibial o Barton volar), placa puente (salta una zona conminuta manteniendo longitud y eje con estabilidad relativa) y placa en banda de tensión (colocada en el lado convexo de tensión, como cara lateral del fémur o posterior del olécranon).",
                        "Si combinas tornillos convencionales y bloqueados en la misma placa (placas LCP), recuerda la regla de orden obligatoria: primero coloca los tornillos convencionales para reducir el hueso contra la placa o generar compresión axial, y solo DESPUÉS coloca los tornillos bloqueados de ángulo fijo; si bloqueas primero ambos lados, el hueso queda rígidamente congelado en su posición y un tornillo convencional posterior no podrá moverlo.",
                        "En osteosíntesis puente con placa larga, la regla AO recomienda una relación de longitud de placa dos a tres veces la longitud de la zona conminuta en diáfisis, ocupando solo alrededor de cuarenta a cincuenta por ciento de los orificios (densidad de tornillos menor de cero punto cinco) para distribuir la flexión y evitar rigidez excesiva o rotura de placa.",
                    ],
                    "figura": fig("bases-nb3-carga-implantes", "Contraste biomecánico entre placa lateral excéntrica y clavo intramedular central en la distribución de cargas axiales y flexoras."),
                },
                {
                    "titulo": "Clavos intramedulares: fresado, bloqueo estático frente a dinámico y complicaciones",
                    "rotulos": ["Ventajas biológicas y mecánicas del fresado", "Bloqueo estático, dinámico y poliaxial", "Prevención de falla de implantes por fatiga"],
                    "puntos": [
                        "El clavo intramedular trabaja en el eje mecánico central del hueso largo con brazo de palanca mínimo. Fresar progresivamente el canal medular permite introducir un clavo de mayor diámetro (aumentando la rigidez torsional a la cuarta potencia del radio), incrementa la superficie de contacto hueso-clavo y deposita autoinjerto biológico osteoinductor del propio fresado en el foco fracturario.",
                        "Los tornillos de bloqueo proximales y distales controlan la longitud y la rotación: en bloqueo estático el tornillo pasa por un orificio redondo impidiendo acortamiento; en bloqueo dinámico pasa por un orificio ovalado permitiendo compresión axial controlada en fracturas transversas estables o durante el rescate de un retraso de consolidación.",
                        "Finalmente, recuerda que las complicaciones de implantes —tornillos rotos, placas dobladas o aflojamiento— casi siempre reflejan una discrepancia mecánica o biológica previa (defecto cortical medial sin soporte, longitud de trabajo mal elegida o infección oculta), no un 'metal defectuoso'.",
                    ],
                    "ejercicio": {
                        "pregunta": "Al fijar una fractura con una placa combinada (LCP) usando un tornillo de tracción o compresión dinámica más tornillos bloqueados, ¿cuál debe colocarse primero y por qué?",
                        "respuesta": "Primero el tornillo convencional (para aproximar el hueso a la placa o comprimir el foco) y después los tornillos bloqueados, porque una vez bloqueados fijan rígidamente el ángulo e impiden cualquier compresión o acercamiento ulterior.",
                    },
                },
            ],
            "guion": {
                "entrada": "Dos cirujanos pueden tomar exactamente la misma placa metálica y lograr funciones mecánicas completamente distintas según dónde y en qué orden pongan cada tornillo. Hoy vamos a dominar tornillos, placas y clavos intramedulares desde su función biomecánica real.",
                "puentes": [
                    "Empecemos identificando cada implante no por su apodo comercial, sino por la función mecánica que cumple.",
                    "Veamos el principio clásico de la compresión interfragmentaria con tornillo de tracción.",
                    "Comparemos cuándo una placa comprime directamente y cuándo simplemente neutraliza fuerzas.",
                    "Pasemos a las funciones de contrafuerte en metáfisis y de puente sobre zonas conminutas.",
                    "Distingamos cómo trabaja un tornillo convencional por fricción frente a un tornillo bloqueado de ángulo fijo.",
                    "Analicemos ahora el clavo intramedular sobre un modelo real de tibia.",
                    "Practiquemos en un taller cómo elegir el montaje ideal ante distintos patrones de fractura.",
                    "Revisemos la anatomía exacta del tornillo ortopédico y la técnica correcta de sobreperforación.",
                    "Afiancemos el orden obligatorio al combinar tornillos convencionales y bloqueados en placas LCP.",
                    "Cerremos con las ventajas del fresado y la diferencia entre bloqueo estático y dinámico en clavos.",
                ],
                "cierre": "Piensa siempre en la función antes que en la marca: sobreperfora para comprimir con lag screw, coloca tornillos convencionales antes que los bloqueados en placas LCP y protege siempre el soporte cortical para ganar la carrera contra la fatiga del metal.",
            },
        },
        "ao-fijacion-externa": {
            "extra": [
                {
                    "titulo": "Control de daños ortopédico (DCO) y conversión segura a fijación interna",
                    "rotulos": ["Criterios de paciente en el límite (borderline) e in extremis", "Ventana de conversión segura a clavo o placa", "Cuándo no conviene convertir de inmediato"],
                    "puntos": [
                        "En el paciente politraumatizado grave, el fijador externo es la herramienta reina del control de daños ortopédico: en menos de treinta minutos, con mínimo sangrado y sin fresado intramedular, estabiliza fracturas de pelvis, fémur o tibia, disminuye el dolor, reduce la liberación de mediadores inflamatorios y facilita la movilización y cuidados en terapia intensiva.",
                        "Una vez resucitado el paciente (normalización de lactato, temperatura, coagulación y función pulmonar), se planea la conversión del fijador externo a osteosíntesis definitiva (clavo intramedular o placa) idealmente dentro de los primeros diez a catorce días siempre que los trayectos de los clavos de Schanz estén completamente limpios y sin eritema ni secreción purulenta.",
                        "Si el fijador permaneció colocado más de dos a tres semanas o presenta infección activa en los sitios de entrada de los clavos (pin-tract infection), convertir directamente a un clavo intramedular en un solo tiempo eleva drásticamente el riesgo de osteomielitis endomedular; en esos casos se retiran los clavos, se curetan los trayectos, se da cobertura antibiótica y se difiere el enclavado definitivo unos días tras normalizar piel y marcadores.",
                    ],
                    "figura": fig("proc-nb3-fijador-tibia", "Fijador externo unilateral modular de control de daños colocado en el corredor seguro anteromedial tibial con clavos alejados de la futura zona quirúrgica definitiva."),
                },
                {
                    "titulo": "Fijadores transarticulares de rodilla y tobillo y cuidado de los clavos",
                    "rotulos": ["Puenteo de rodilla y marco en delta en pilón tibial", "Clasificación de Checketts-Otterburn para infección de clavos", "Regla de oro al colocar clavos pensando en la cirugía definitiva"],
                    "puntos": [
                        "En fracturas complejas de meseta tibial, rodilla flotante o luxación multiligamentaria de rodilla se utiliza un fijador externo transarticular fémur-tibia con la rodilla en quince a veinte grados de flexión. En fracturas de pilón tibial con edema masivo, el marco en delta (dos clavos en diáfisis tibial anteromedial, un clavo transcalcáneo de medial a lateral evitando el paquete tibial posterior y a veces un clavo en primer metatarsiano para evitar equino) alinea la mortaja por ligamentotaxis mientras se recuperan las partes blandas.",
                        "Al colocar cualquier fijador temporal, piensa SIEMPRE en el cirujano que hará la fijación definitiva: inserta los clavos de Schanz bien alejados de la futura zona de incisión de las placas o de la zona de fractura para no contaminar el campo definitivo.",
                        "La infección del trayecto de los clavos es la complicación más común de la fijación externa (clasificación de Checketts-Otterburn de grados uno a seis). Se previene liberando cualquier tensión cutánea alrededor del clavo en quirófano, evitando necrosis térmica al perforar y realizando aseo diario sencillo con solución salina o clorhexidina; los grados leves (enrojecimiento y exudado escaso sin aflojamiento) responden a limpieza y antibiótico oral, mientras un clavo aflojado o con osteólisis debe retirarse y recolocarse en otro sitio.",
                    ],
                    "figura": fig("proc-nb3-fijador-tibia", "Principios de cuidado del trayecto de los clavos de Schanz y geometría cerca-lejos para maximizar la estabilidad del marco."),
                },
                {
                    "titulo": "Corredores seguros en pelvis, fémur y húmero: anatomía esencial",
                    "rotulos": ["Cresta ilíaca frente a supraacetabular en pelvis", "Corredor lateral en fémur y precaución neurovascular", "Nervio radial y axilar en fijación externa de húmero"],
                    "puntos": [
                        "Además del corredor anteromedial subcutáneo de la tibia, todo R1 debe conocer tres corredores seguros adicionales: en la pelvis, los clavos pueden colocarse en la cresta ilíaca anterosuperior (rápidos en urgencias) o en la región supraacetabular bajo fluoroscopia (hueso mucho más denso y mayor control mecánico del anillo posterior, protegiendo el nervio femorocutáneo lateral).",
                        "En el fémur, el corredor seguro es estrictamente lateral (o anterolateral) evitando la cara medial donde corren los vasos femorales; sin embargo, los clavos atraviesan el vasto lateral y la fascia lata, lo que puede limitar temporalmente la flexión de la rodilla.",
                        "En el húmero, el riesgo de lesión nerviosa iatrogénica es alto: los clavos proximales laterales deben colocarse protegiendo el nervio axilar (zona cinco centímetros distal al acromion) y los clavos distales deben insertarse mediante mini-abordaje abierto con disección roma directa hasta el hueso —nunca percutáneos a ciegas— para proteger el nervio radial en la cara lateral distal.",
                    ],
                    "ejercicio": {
                        "pregunta": "Al colocar un clavo transcalcáneo para un fijador externo en delta por fractura de pilón tibial, ¿desde qué lado debes iniciar la inserción (medial o lateral) y por qué?",
                        "respuesta": "De medial a lateral (en el cuadrante posteroinferior del calcáneo), porque así entras bajo control directo en el lado donde corre el paquete neurovascular tibial posterior y el nervio calcáneo medial, alejándote de ellos al avanzar hacia lateral.",
                    },
                },
            ],
            "guion": {
                "entrada": "Un fijador externo bien puesto estabiliza una extremidad catastrófica en minutos, salva partes blandas y controla el sangrado; uno mal puesto lesiona nervios, afloja clavos y contamina la cirugía definitiva. Hoy vamos a dominar su biomecánica, sus corredores seguros y su cuidado diario.",
                "puentes": [
                    "Empecemos definiendo con claridad qué problemas clínicos resuelve un fijador externo.",
                    "Reconozcamos cada componente del marco: clavos de Schanz, rótulas y barras de carbono.",
                    "Ubiquemos en el mapa anatómico de la tibia por qué la cara anteromedial es nuestro corredor seguro.",
                    "Planifiquemos la inserción en simulador evitando necrosis térmica y tensión cutánea.",
                    "Armemos paso a paso un fijador modular que permita reducir después de colocar los clavos.",
                    "Apliquemos los principios de rigidez: grosor del clavo, distancia hueso-barra y separación cerca-lejos.",
                    "Aprendamos a vigilar el marco y los puntos de entrada en el pase de visita diario.",
                    "Conectemos ahora la fijación externa con el control de daños ortopédico y la ventana de conversión segura.",
                    "Revisemos los marcos transarticulares de rodilla y en delta de tobillo más la escala de infección de clavos.",
                    "Cerremos ampliando los corredores seguros hacia pelvis, fémur y húmero donde nunca se perfora a ciegas.",
                ],
                "cierre": "Cuando montes un fijador externo recuerda cuatro leyes: preperfora refrigerado en el corredor seguro, coloca clavos lejos de las futuras incisiones definitivas, acerca la barra a la piel sin tocarla y libera siempre cualquier tensión en la piel alrededor de cada clavo.",
            },
        },
        "ao-yesos-ferulas": {
            "extra": [
                {
                    "titulo": "Complicaciones graves de yesos y férulas: prevención y manejo inmediato",
                    "rotulos": ["Quemaduras térmicas por reacción exotérmica", "Úlceras por presión, parálisis peronea y síndrome compartimental", "Bivalvado correcto hasta la piel ante dolor progresivo"],
                    "puntos": [
                        "El fraguado del yeso de París es una reacción exotérmica que libera calor proporcional al grosor de la férula y a la temperatura del agua. Para evitar quemaduras de espesor total: usa siempre agua templada o fresca (nunca caliente), limita el grosor a ocho a doce capas en miembro superior y doce a quince en miembro inferior, y jamás apoyes una férula recién fraguando sobre una almohada plástica que atrape el calor.",
                        "Las tres complicaciones mecánicas evitables en urgencias son: úlceras por presión sobre talón, maléolos o apófisis estiloides por arrugas del algodón o apoyar la punta de los dedos al moldear (usa siempre la eminencia tenar plana); neuropraxia del nervio peroneo común si un yeso suropedálico termina apretando la cabeza del peroné; y síndrome compartimental desencadenado por un yeso circular colocado sobre una extremidad aún edematizándose.",
                        "Si un paciente con yeso circular refiere dolor creciente o sensación de opresión, abrir solamente la capa rígida de yeso reduce apenas un treinta a cuarenta por ciento la presión: debes bivalvar ambos lados y cortar completamente la guata y la media tubular hasta ver la piel desnuda, porque la venda seca empapada en sangre actúa como un torniquete rígido.",
                    ],
                    "figura": fig("inf-nb3-tobillo-ottawa", "Relieves óseos prominentes del tobillo y pie que exigen almohadillado uniforme sin arrugas para prevenir úlceras por presión y neuropraxias."),
                },
            ],
            "guion": {
                "entrada": "Colocar una férula o un yeso es uno de los gestos que más veces harás como R1, pero hacerlo bien es un arte mecánico: moldeo en tres puntos para sostener la fractura sin comprimir vasos, nervios ni piel. Hoy repasamos la técnica exacta de las principales inmovilizaciones de urgencias.",
                "puentes": [
                    "Antes de mojar una sola venda, definamos cuándo corresponde férula abierta y cuándo yeso circular.",
                    "Ordenemos la mesa de materiales y entendamos qué protege cada capa.",
                    "Practiquemos la preparación del paciente y la física del moldeo en tres puntos.",
                    "Veamos la técnica y los límites anatómicos de la férula volar de muñeca.",
                    "Pasemos a la pinza de azúcar del antebrazo cuando necesitamos controlar también la pronosupinación.",
                    "Revisemos la canaleta cubital para fracturas del cuarto y quinto metacarpiano en posición segura.",
                    "Veamos la espica de pulgar para escafoides y lesiones de la columna del pulgar.",
                    "Subamos al codo con la férula posterior larga de brazo vigilando el nervio cubital.",
                    "Bajemos al miembro inferior con la férula posterior de tobillo manteniendo siempre noventa grados.",
                    "Sumemos el estribo en U cuando el tobillo necesita control extra de varo y valgo.",
                    "Revisemos el yeso o fibra circular de antebrazo una vez resuelto el edema agudo.",
                    "Organicemos la vigilancia, el registro neurovascular y las instrucciones escritas al alta.",
                    "Cerremos revisando cómo prevenir quemaduras térmicas, úlceras y cómo bivalvar correctamente un yeso hasta la piel.",
                ],
                "cierre": "Recuerda las cuatro leyes del yeso seguro: agua tibia nunca caliente, moldea con las palmas planas y nunca con las yemas, deja libres las articulaciones sanas y, ante dolor progresivo, corta el yeso y toda la guata hasta la piel.",
            },
        },
        "ao-traccion": {
            "extra": [
                {
                    "titulo": "Sitios seguros exactos y anatomía de los clavos de tracción esquelética",
                    "rotulos": ["Tibia proximal: de lateral a medial protegiendo el peroneo", "Fémur distal: de medial a lateral protegiendo el conducto de Hunter", "Calcáneo: de medial a lateral evitando el paquete tibial posterior"],
                    "puntos": [
                        "La regla mnemotécnica universal de inserción de clavos de tracción esquelética es simple y salva nervios y arterias: entra SIEMPRE por el lado donde está la estructura neurovascular más peligrosa para controlarla directamente en la entrada y alejarte de ella al cruzar el hueso.",
                        "En la tibia proximal, el sitio seguro se ubica dos centímetros distal y dos centímetros posterior a la tuberosidad tibial anterior, entrando de LATERAL a medial para permanecer alejado y en control respecto al nervio peroneo común que rodea la cabeza del peroné. En el fémur distal, entra a nivel del polo superior de la rótula (o tubérculo del aductor) de MEDIAL a lateral para alejarte de la arteria femoral superficial en el hiato del aductor y nunca penetrar la bolsa suprapatelar articular.",
                        "En el calcáneo, entra de MEDIAL a lateral aproximadamente dos centímetros inferior y dos centímetros posterior al maléolo medial para mantener lejos el paquete neurovascular tibial posterior y el nervio calcáneo medial. Recuerda que en niños con fisis abiertas se evita siempre atravesar cualquier placa de crecimiento y se prefiere reducción o fijación pediátrica apropiada.",
                    ],
                    "figura": fig("bases-nb3-compartimentos-pierna", "Relación anatómica de los paquetes neurovasculares de la pierna que justifica la dirección estricta de entrada de los clavos de tracción."),
                },
                {
                    "titulo": "Cálculo del peso, contraindicaciones y errores frecuentes en tracción",
                    "rotulos": ["Regla del peso en tracción cutánea frente a esquelética", "Contraindicación de tracción en luxación o inestabilidad de rodilla", "Efectos sistémicos del encamamiento prolongado"],
                    "puntos": [
                        "El peso aplicado debe calcularse y verificarse, nunca colgar bolsas al azar: la tracción cutánea (como Buck) no debe exceder dos a cuatro punto cinco kilogramos (máximo diez por ciento del peso corporal, idealmente solo dos a tres kilos por periodos muy cortos) porque fuerzas mayores despegan la epidermis y producen flictenas y necrosis. La tracción esquelética en fémur o acetábulo suele utilizar aproximadamente diez a quince por ciento del peso corporal (entre siete y doce kilogramos en adultos), ajustándolo con radiografía portátil para evitar tanto el acortamiento como la sobredistracción que retarda la unión.",
                        "Nunca apliques tracción tibial proximal en una fractura de fémur si sospechas rotura ligamentaria grave de rodilla, porque toda la fuerza estirará y desgarrará los ligamentos y la arteria poplítea; en ese escenario el clavo debe colocarse en el fémur distal. Evita también la tracción cutánea rutinaria en fracturas de cadera geriátricas (los ensayos demuestran falta de beneficio y daño cutáneo).",
                        "Cuando un paciente permanece varios días en tracción esquelética en cama (por ejemplo, esperando cirugía compleja de acetábulo), el cuidado integral es obligatorio: tromboprofilaxis farmacológica y mecánica, movilización activa de tobillo y cuádriceps, fisioterapia respiratoria para evitar atelectasias, protección del talón y sacro contra úlceras por presión y limpieza diaria de los sitios de entrada del clavo.",
                    ],
                    "figura": fig("inf-nb3-femur-fuerzas", "Alineación longitudinal de fuerzas deformantes del fémur mediante tracción temporal previa al enclavado definitivo."),
                },
                {
                    "titulo": "Paso a paso de la colocación estéril de tracción esquelética en urgencias",
                    "rotulos": ["Anestesia local profunda hasta el periostio en ambos lados", "Inserción perpendicular sin necrosis térmica y estribo giratorio", "Comprobación radiográfica y vigilancia neurovascular posterior"],
                    "puntos": [
                        "Colocar un clavo de tracción esquelética en urgencias o quirófano requiere antisepsia estricta como un procedimiento quirúrgico: marca las referencias óseas, infiltra lidocaína con adrenalina (salvo contraindicación) tanto en la piel y subcutáneo como directamente sobre el periostio en el sitio de entrada Y en el sitio previsto de salida contralateral, pues el periostio es lo que más duele.",
                        "Realiza una pequeña incisión longitudinal de un centímetro, diseca con pinza hemostática hasta el hueso, inserta el clavo (Steinmann liso o roscado centralmente tipo Denham para evitar deslizamiento en hueso osteoporótico) exactamente perpendicular al eje longitudinal del hueso sin generar calor excesivo, libera la piel si queda tensa en entrada o salida, coloca tapones protectores en ambas puntas afiladas y conecta el estribo de Böhler con peso colgando libremente sin tocar la cama ni el suelo.",
                        "Termina siempre verificando pulsos distales, movilidad del hallux y sensibilidad peronea, tomando radiografía portátil de control para comprobar alineación y registrando el peso exacto en kilogramos en las indicaciones de enfermería.",
                    ],
                    "ejercicio": {
                        "pregunta": "Necesitas colocar un clavo de tracción esquelética en el fémur distal por una luxofractura de acetábulo. ¿En qué dirección lo insertas y qué estructura vascular proteges?",
                        "respuesta": "De medial a lateral a nivel del polo superior de la rótula/tubérculo del aductor, protegiendo directamente la arteria femoral superficial que sale del conducto de Hunter en la cara posteromedial.",
                    },
                },
            ],
            "guion": {
                "entrada": "Aunque hoy la fijación interna temprana domina la traumatología moderna, saber indicar y colocar una tracción esquelética limpia y segura sigue siendo una destreza indispensable para fracturas de acetábulo, fémur o traslados complejos. Hoy dominaremos su mecánica, sus sitios seguros y sus cuidados.",
                "puentes": [
                    "Empecemos preguntándonos cuándo sigue teniendo sentido indicar tracción y cuándo es innecesaria.",
                    "Sigamos el recorrido real de las fuerzas desde las poleas y pesas hasta el foco de fractura.",
                    "Revisemos la estación de tracción cutánea y sus límites estrictos de peso y tiempo.",
                    "Pasemos a la tracción esquelética y el instrumental necesario para montarla sin improvisar.",
                    "Identifiquemos las tres regiones anatómicas donde la tracción cambia de sitio o de plan.",
                    "Coordinemos el pase de enfermería para vigilar piel, pesos colgantes y estado neurovascular.",
                    "Resolvamos juntos una incidencia real de guardia con un sistema de tracción.",
                    "Memoriza ahora la dirección exacta de entrada en tibia proximal, fémur distal y calcáneo para proteger vasos y nervios.",
                    "Revisemos el cálculo preciso del peso, las contraindicaciones y la prevención de complicaciones del encamamiento.",
                    "Cerremos repasando paso a paso la técnica estéril de colocación de un clavo de tracción en urgencias.",
                ],
                "cierre": "Recuerda la regla mnemotécnica de la tracción esquelética: entra siempre por el lado del peligro —lateral en tibia proximal, medial en fémur distal y medial en calcáneo—, anestesia ambos periostios y verifica que las pesas cuelguen siempre libres.",
            },
        },
    }

    for t in data:
        u = updates.get(t["slug"])
        if u:
            t["minutos"] = 22
            t["resumen"]["secciones"].extend(u["extra"])
            t["guion"] = u["guion"]

    path.write_bytes((json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print("OK: Bloque 3 actualizado a ~2,000+ palabras y guiones didácticos v4.")


if __name__ == "__main__":
    upgrade_b3()
