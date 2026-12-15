"""Genera TyO R2 Bloque 2 completo (Trauma Complejo de Miembro Inferior):
5 temas amplios (>=1,750 palabras c/u en una sola pasada), 12 tarjetas, 8 preguntas R2,
casos quirúrgicos, láminas NB3 + diagramas clínicos SVG y guiones didácticos v4.
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r2_helpers import card, fig_png, fig_svg, preg, save_r2_block, write_clinical_svg


def build_r2_b2() -> list[dict]:
    write_clinical_svg(
        "r2-inf-femur-extremos",
        "Fracturas subtrocantéricas y de fémur distal (R2)",
        "Control de vectores musculares extremos, fractura de Hoffa y principios MIPO",
        [
            ("Subtrocantérica", "Flexión, abducción y rotación externa", "Psoas + abductores en proximal; aductores en distal. Exige reducción sin varo + clavo cefalomedular largo."),
            ("Fémur distal", "Gastrocnemios en recurvatum + Hoffa", "TC obligatoria para detectar fractura coronal de Hoffa (cóndilo lateral > medial) en hasta 38 % de 33C."),
            ("Placa LISS / MIPO", "Fijador interno preservando biología", "Puenteo metafisario respetando periostio; longitud de trabajo adecuada y tornillos bicorticales/bloqueados."),
            ("Clavo retrógrado", "Alternativa axial en 33A y 33C1–C2", "Ideal en obesos, rodilla flotante o prótesis de cadera ipsilateral; requiere entrada en escotadura intercondílea."),
        ],
        "En fracturas periprotésicas o hueso osteoporótico severo valorar constructo clavo-placa combinado.",
    )
    write_clinical_svg(
        "r2-inf-meseta-schatzker",
        "Meseta tibial: Schatzker I–VI y concepto de tres columnas",
        "La TC axial descubre el fragmento posteromedial que cambia el abordaje quirúrgico",
        [
            ("Baja energía (I–III)", "Platillo lateral: cizallamiento y depresión", "Tipo I cizallamiento puro, II cizallamiento + depresión (más común), III depresión central pura."),
            ("Alta energía (IV–VI)", "Platillo medial, bicondílea y disociación", "Tipo IV (medial) equivale a luxación de rodilla: vigilar arteria poplítea y nervio peroneo común."),
            ("Tres columnas (Luo)", "Lateral, medial y columna posterior", "La columna posteromedial exige abordaje posteromedial de Lobenhoffer + placa de sostén antiglide."),
            ("Protocolo en 2 tiempos", "Span, Scan and Plan en alta energía", "Fijador externo puente inmediato → TC tras ligamentotaxis → ORIF definitiva a los 7–14 días con piel arrugada."),
        ],
        "Objetivo articular: restaurar eje mecánico, anchura condílea y escalón <2 mm para movilidad precoz.",
    )
    write_clinical_svg(
        "r2-inf-pilon-etapas",
        "Pilón tibial: estrategia en dos tiempos ('Span, Scan and Plan')",
        "Respetar la envoltura cutánea reduce la infección profunda de >35 % a <5 %",
        [
            ("Etapa 1 (Urgencia)", "Fijador externo en delta transarticular", "Restaura longitud y alineación por ligamentotaxis; flictenas y edema ceden en 7–14 días hasta signo de la arruga."),
            ("Etapa 2 (TC axial)", "Mapa de 3 fragmentos constantes", "Chaput (anterolateral), Volkmann (posterolateral) y fragmento medial; guían la ventana quirúrgica exacta."),
            ("Cuatro pasos Rüedi", "Peroné → Articulación → Injerto → Placa medial", "Reconstruir superficie articular bajo visión directa preservando puentes cutáneos ≥7 cm entre incisiones."),
            ("Abordajes", "Anterolateral (Böhler), anteromedial y posterolateral", "Elegir según ubicación del fragmento principal e integridad de la piel; usar sutura Allgöwer-Donati."),
        ],
        "La calidad de la reducción articular y el cuidado de las partes blandas dictan el pronóstico a largo plazo.",
    )
    write_clinical_svg(
        "r2-inf-retropie-complejo",
        "Calcáneo (Sanders) y Astrágalo (Hawkins): cirugía de precisión",
        "Congruencia subtalar, vascularización retrógrada y preservación del colgajo lateral",
        [
            ("Calcáneo Sanders", "Cortes coronales TC en carilla posterior", "Tipo I no desplazada, II dos fragmentos, III tres fragmentos, IV altamente conminuta (valorar artrodesis primaria)."),
            ("Seno del tarso", "Abordaje mínimamente invasivo de elección", "Reduce dehiscencia cutánea de ~20 % (L extensa) a <5 % logrando excelente reducción de la carilla posterior."),
            ("Astrágalo Hawkins", "I (<15 %), II (20–50 %), III–IV (80–100 %) AVN", "Reducción urgente de luxaciones; doble abordaje anteromedial/anterolateral evitando acortamiento en varo del cuello."),
            ("Seguimiento", "Signo de Hawkins a 6–8 semanas", "Radiolucidez subcondral en la cúpula astragalina = hueso vivo vascularizado (buen pronóstico)."),
        ],
        "Cese estricto de tabaco y espera del signo de la arruga son decisivos en cirugía del retropié.",
    )
    write_clinical_svg(
        "r2-inf-rodilla-chopart",
        "Luxación de rodilla (Schenck) y mediopié complejo (Lisfranc/Chopart)",
        "Emergencia vascular en rodilla y conservación de columnas medial y lateral del pie",
        [
            ("Schenck KD I–V", "Clasificación anatómica multiligamentaria", "KD-III (LCA + LCP + colateral) y KD-IV (todos los ligamentos); KD-V implica fractura periarticular."),
            ("Protocolo vascular", "Signos duros → quirófano; blandos → ITB", "ITB <0.9 exige angiotomografía urgente; ITB ≥0.9 requiere vigilancia hospitalaria seriada 24–48 h."),
            ("Lisfranc complejo", "ORIF frente a artrodesis primaria", "Fijación anatómica puente en fracturas; artrodesis primaria de columnas 1–3 superior en roturas ligamentarias puras."),
            ("Chopart (navicular/cuboides)", "Longitud de columna medial y lateral", "Conservar longitud del navicular (medial) y cuboides (lateral) para evitar pie plano abducido o cavo aducido."),
        ],
        "Hasta 50 % de las luxaciones de rodilla llegan autorreducidas: sospecha siempre ante inestabilidad multiligamentaria.",
    )

    # =========================================================================
    # TEMA R2-2.1: Subtrocantéricas y fémur distal
    # =========================================================================
    t1 = {
        "esquema": 1,
        "slug": "r2-inf-subtrocanterica-femur-distal",
        "titulo": "Fracturas subtrocantéricas y de fémur distal",
        "anio": "R2",
        "bloque": 2,
        "numero": 1,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "AO Surgery Reference — Subtrochanteric & Distal Femur Fractures", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/distal-femur"},
            {"nombre": "Nork SE et al. The association between supracondylar-intercondylar distal femoral fractures and coronal plane fractures (Hoffa, JBJS)", "anio": 2005, "url": "https://pubmed.ncbi.nlm.nih.gov/15741623/"},
        ],
        "ilustracion": "Ambos extremos del fémur concentran las fuerzas deformantes más intensas del esqueleto: la subtrocantérica exige reducción sin varo antes de fresar; el fémur distal exige TC para descartar Hoffa y osteosíntesis biológica MIPO o clavo retrógrado.",
        "preguntaInicial": "Al preparar el enclavado cefalomedular largo de una fractura subtrocantérica, el fragmento proximal está flexionado y abducido en varo: ¿por qué nunca debes confiar en que 'el clavo lo va a enderezar al entrar'?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Las fracturas subtrocantéricas y del fémur distal comparten dos desafíos críticos del segundo año: fuerzas musculares extremas que desplazan los fragmentos cortos y tasas históricamente altas de consolidación viciosa y seudoartrosis si el cirujano intenta improvisar en quirófano. Dominar su reducción previa a la fijación y sus implantes modernos evita fracasos catastróficos.",
            "secciones": [
                {
                    "titulo": "Biomecánica extrema y fuerzas deformantes en la región subtrocantérica",
                    "rotulos": ["Los cinco centímetros de máximo esfuerzo del esqueleto", "Deformidad clásica en flexión, abducción y rotación externa", "Por qué el hueso cortical subtrocantérico consolida más lento"],
                    "puntos": [
                        "La región subtrocantérica abarca los cinco centímetros inmediatamente distales al borde inferior del trocánter menor. Bajo carga monopodal, la cortical posteromedial soporta enormes fuerzas de compresión mientras la cortical lateral soporta fuerzas de tensión igualmente intensas, generando el mayor momento flexor de todo el cuerpo humano.",
                        "Las inserciones musculares deforman ferozmente el foco: el psoas ilíaco flexiona y rota externamente el fragmento proximal; el glúteo medio y menor lo abducen hacia lateral; y los potentes aductores jalan la diáfisis distal hacia medial y proximal produciendo acortamiento y varo pronunciado.",
                        "A diferencia de la región intertrocantérica rica en hueso esponjoso, la zona subtrocantérica es predominantemente hueso cortical denso con menor aporte vascular endóstico. Por eso cualquier distracción, desperiostización agresiva o varo residual dispara la seudoartrosis y la rotura por fatiga del clavo.",
                    ],
                    "figura": fig_png("inf-nb3-femur-fuerzas", "Vectores musculares deformantes del fémur proximal y distal que exigen neutralización y reducción anatómica antes de insertar el implante."),
                },
                {
                    "titulo": "Reducción antes de fresar y enclavado cefalomedular largo",
                    "rotulos": ["Error fatal: entrar lateral y fresar en varo", "Herramientas de reducción cerrada y mini-abierta (cerclaje respetuoso)", "Clavo cefalomedular largo con TAD <25 mm"],
                    "puntos": [
                        "La regla de oro en cirugía subtrocantérica es reducir ANTES de abrir el canal y fresar. Si insertas el alambre guía con el fragmento proximal flexionado y abducido, el punto de entrada queda demasiado lateral en el trocánter mayor y el clavo fijará definitivamente la fractura en varo —la causa número uno de rotura del clavo por fatiga.",
                        "Para derrotar la deformidad proximal utiliza maniobras escalonadas: pinza de joystick (Schanz o gancho óseo) para extender y aducir el fragmento proximal, barra de muleta bajo el foco contra la gravedad o, en trazos oblicuos largos y espiroideos, una mini-incisión lateral respetuosa del periostio para aplicar una pinza de puntas grandes (Weber o colineal) y uno o dos cables de cerclaje percutáneos con pasador atraumático que cierran anatómicamente la cortical medial sin desvascularizar el hueso.",
                        "Una vez alineado el eje sin varo, se implanta un clavo cefalomedular largo bloqueado en la cabeza femoral (TAD menor de veinticinco milímetros) y distalmente en el fémur distal. Evita las placas laterales antiguas en ángulo fijo (95°) salvo en anatomías con canal obstruido, pues presentan mayor tasa de falla mecánica que los clavos intramedulares largos.",
                    ],
                    "figura": fig_png("inf-nb3-cadera-implantes", "Principio de fijación intramedular cefalomedular que reduce el brazo de palanca medial frente a las cargas extremas del fémur proximal."),
                    "ejercicio": {
                        "pregunta": "Durante el enclavado de una fractura subtrocantérica notas que el punto de entrada en el trocánter mayor quedó 8 mm demasiado lateral y el foco queda en 12° de varo. ¿Qué complicación tardía casi inevitable ocurrirá si lo dejas así?",
                        "respuesta": "Retraso de consolidación o seudoartrosis con falla por fatiga y rotura del clavo cefalomedular a nivel del orificio del tornillo cefálico.",
                    },
                },
                {
                    "titulo": "Fracturas de fémur distal (AO 33) y la trampa coronal de Hoffa",
                    "rotulos": ["Recurvatum distal por tracción de los gastrocnemios", "Clasificación AO 33A, 33B y 33C", "Fractura de Hoffa en casi 40 % de las 33C: TC obligatoria"],
                    "puntos": [
                        "En el fémur distal, los músculos gastrocnemios insertados en la cara posterior de los cóndilos flexionan el fragmento articular distal hacia posterior (deformidad en recurvatum/extensión del foco) poniendo en riesgo la arteria poplítea, mientras el cuádriceps y los isquiotibiales acortan la extremidad.",
                        "La clasificación AO/OTA 33 distingue fracturas extraarticulares (33A), articulares parciales unicondíleas (33B, donde el subtipo 33B3 corresponde a la fractura en plano coronal de Hoffa) y articulares completas supracondíleas-intercondíleas (33C1 simple, 33C2 conminución metafisaria y 33C3 conminución articular completa).",
                        "Estudios con tomografía computarizada demuestran que hasta treinta y ocho por ciento de las fracturas intraarticulares 33C ocultan un trazo coronal de Hoffa (más frecuente en el cóndilo lateral que en el medial) que pasa inadvertido en radiografías simples. La TC preoperatoria es obligatoria para planear tornillos anteroposteriores o posteroanteriores hundidos bajo el cartílago que fijen el fragmento coronal antes de colocar la placa lateral.",
                    ],
                    "figura": fig_svg("r2-inf-femur-extremos", "Resumen biomecánico y táctico de fracturas subtrocantéricas y de fémur distal incluyendo deformidades musculares, fractura de Hoffa y elección entre LISS y clavo retrógrado."),
                },
                {
                    "titulo": "Reducción mínimamente invasiva (MIPO) con placa LISS y abordaje lateral parapatelar",
                    "rotulos": ["Anatomía trapezoidal de los cóndilos femorales", "Técnica MIPO respetando el foco metafisario", "Evitar rigidez excesiva: longitud de trabajo y tornillos bicorticales"],
                    "puntos": [
                        "La forma del fémur distal en corte axial NO es rectangular, sino trapezoidal: la cortical medial se inclina hacia medial mientras la lateral se inclina unos diez grados hacia anterior. Ignorar esta geometría hace que tornillos que parecen perfectos en la AP sobresalgan dolorosamente en la cara medial irritando el ligamento colateral medial o la pata de ganso.",
                        "En fracturas 33A y 33C con conminución metafisaria, el abordaje parapatelar lateral (Swashbuckler modificado en casos 33C3 bilaterales) expone y reduce anatómicamente el bloque articular bajo visión directa, fijándolo con tornillos de compresión fuera de la huella de la placa; luego se desliza submuscularmente una placa bloqueada anatómica (LISS o LCP distal) por técnica MIPO sin abrir el foco metafisario para preservar el periostio.",
                        "Para evitar la seudoartrosis atrófica por constructo 'demasiado rígido' en placas bloqueadas largas de fémur distal (descrita en hasta quince a veinte por ciento de las series clásicas), usa placas largas (mínimo trece a quince orificios), deja cuatro a cinco orificios vacíos sobre la zona conminuta para lograr adecuada longitud de trabajo y combina tornillos corticales convencionales con bloqueados (o técnica far-cortical locking) en la diáfisis.",
                    ],
                },
                {
                    "titulo": "Clavo retrógrado femoral y constructo combinado clavo-placa",
                    "rotulos": ["Indicaciones ideales del clavo retrógrado", "Punto de entrada exacto frente a la línea de Blumensaat", "Constructo clavo-placa en ancianos osteoporóticos y periprotésicas"],
                    "puntos": [
                        "El clavo intramedular retrógrado insertado a través de la rodilla es una excelente alternativa a la placa lateral en fracturas extraarticulares (33A), articulares simples (33C1–C2), pacientes con obesidad mórbida, embarazadas, rodilla flotante (una sola incisión para fémur y tibia) y pacientes con implante o prótesis proximal de cadera (asegurando superposición de implantes para no crear un elevador de estrés entre ambos).",
                        "El punto de entrada anatómico del clavo retrógrado se localiza en el centro de la escotadura intercondílea, inmediatamente anterior a la inserción femoral del ligamento cruzado posterior y alineado con el eje diafisario justo en el vértice anterior de la línea de Blumensaat en la lateral; entrar demasiado posterior daña el LCP y deja la fractura en recurvatum.",
                        "En adultos mayores con osteoporosis grave o fracturas periprotésicas sobre prótesis total de rodilla (clasificación de Rorabeck) donde el objetivo vital es permitir carga completa inmediata, el constructo híbrido 'clavo retrógrado + placa lateral' (o doble placa medial y lateral en conminución medial severa) multiplica la resistencia al varo y evita el fracaso mecánico.",
                    ],
                    "figura": fig_png("bases-nb3-carga-implantes", "Comparación biomecánica entre osteosíntesis extramedular lateral y soporte intramedular axial en huesos largos de carga."),
                },
                {
                    "titulo": "Complicaciones mayores, fractura de cadera/fémur atípica y rehabilitación",
                    "rotulos": ["Consolidación viciosa en valgo, recurvatum o malrotación", "Seudoartrosis de fémur distal y doble placa de rescate", "Protocolo de movilidad temprana de rodilla"],
                    "puntos": [
                        "En el fémur distal, los tres errores de alineación más frecuentes son el varo o valgo residual (debes restaurar el ángulo anatómico femorotibial de cinco a siete grados de valgo con el método del cable del cauterio del centro de la cadera al centro del tobillo), la extensión/recurvatum distal por falta de soporte bajo el muslo distal (usa siempre un triángulo radiotransparente bajo la rodilla flexionada a treinta grados) y la malrotación.",
                        "Si una fractura de fémur distal evoluciona a seudoartrosis aséptica con falla de placa lateral, la revisión añadiendo una placa medial complementaria más autoinjerto de cresta ilíaca o RIA (Reamer-Irrigator-Aspirator) logra tasas de unión superiores a noventa por ciento.",
                        "En el postoperatorio, la movilización activa y pasiva inmediata de la rodilla desde las primeras cuarenta y ocho horas previene la artrofibrosis y adherencias del cuádriceps; la carga progresiva se individualiza según calidad ósea, soporte medial y tipo de constructo (carga inmediata en clavo-placa o clavo estable, y carga parcial progresiva a las seis a ocho semanas en placas puente aisladas).",
                    ],
                    "ejercicio": {
                        "pregunta": "Un adulto mayor de 78 años con osteoporosis severa presenta fractura supracondílea conminuta de fémur distal con defecto cortical medial. ¿Qué estrategia quirúrgica le permite caminar con carga temprana sin colapso en varo?",
                        "respuesta": "Un constructo combinado de alta estabilidad (clavo retrógrado más placa lateral, o doble placa medial y lateral) o reemplazo femoral distal protésico en casos articulares irreparables.",
                    },
                },
            ],
            "perlas": [
                "En fractura subtrocantérica REDUCE ANTES DE FRESAR: nunca entres lateral ni dejes varo residual o el clavo se romperá por fatiga.",
                "Solicita SIEMPRE TC preoperatoria en fracturas 33C de fémur distal para cazar fracturas coronales de Hoffa ocultas (hasta 38 %).",
                "En placa LISS/MIPO de fémur distal usa placa larga con adecuada longitud de trabajo (4–5 orificios libres sobre el foco) y recuerda la forma trapezoidal condílea para no sobresalir en medial.",
                "Un triángulo bajo la rodilla neutraliza los gastrocnemios evitando el recurvatum, y en mayores osteoporóticos el constructo clavo-placa permite carga precoz.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cómo se deforma el fragmento proximal en una fractura subtrocantérica de fémur?", "Flexión (psoas), abducción (glúteos medio/menor) y rotación externa."),
            card(2, "¿Cuál es la causa técnica número uno de rotura por fatiga de un clavo cefalomedular en subtrocantérica?", "Punto de entrada demasiado lateral y consolidación/fijación en varo residual."),
            card(3, "¿Cuál es la regla de oro antes de fresar el canal en una fractura subtrocantérica?", "Lograr reducción anatómica sin varo ANTES de pasar la guía y fresar (usando joysticks, pinzas o cerclaje percutáneo atraumático)."),
            card(4, "¿Qué músculo produce la deformidad en recurvatum (flexión posterior del fragmento distal) en el fémur distal?", "Los músculos gastrocnemios insertados en la cara posterior de los cóndilos femorales."),
            card(5, "¿Qué es una fractura de Hoffa (AO 33B3) y en qué cóndilo es más frecuente?", "Fractura articular en el plano coronal del cóndilo femoral (lateral más frecuente que medial); presente hasta en 38 % de las 33C."),
            card(6, "¿Por qué es obligatoria la tomografía computarizada en fracturas intraarticulares del fémur distal?", "Para detectar trazos coronales de Hoffa ocultos y planear la trayectoria de tornillos anteroposteriores independientes."),
            card(7, "¿Qué forma geométrica en corte axial tiene el fémur distal y qué error técnico previene conocerla?", "Forma trapezoidal (cortical lateral inclinada ~10°); previene colocar tornillos demasiado largos que protruyen en la cara medial dolorosa."),
            card(8, "¿Cómo se evita la seudoartrosis por 'rigidez excesiva' al usar una placa bloqueada LISS en fémur distal?", "Usando placa larga con 4–5 orificios vacíos sobre la conminución (buena longitud de trabajo) y combinando tornillos no bloqueados."),
            card(9, "¿Dónde se localiza el punto de entrada correcto de un clavo intramedular retrógrado femoral?", "Centro de la escotadura intercondílea, inmediatamente anterior a la inserción del LCP y en el vértice de la línea de Blumensaat."),
            card(10, "¿Qué maniobra simple de posicionamiento en la mesa neutraliza los gastrocnemios al operar un fémur distal?", "Colocar un triángulo o soporte radiotransparente bajo el fémur distal flexionando la rodilla ~30°."),
            card(11, "¿Cuál es la principal ventaja del constructo combinado clavo retrógrado + placa lateral en mayores con fémur distal?", "Soporta las dos columnas con altísima rigidez y permite carga completa temprana en hueso osteoporótico."),
            card(12, "¿Qué es el método del cable del electrocauterio en quirófano de fémur distal?", "Trazar una línea recta bajo fluoroscopia del centro de la cabeza femoral al centro del tobillo para verificar que el eje mecánico cruza el centro de la rodilla."),
        ],
        "preguntas": [
            preg(1, "Al operar una fractura subtrocantérica espiroidea larga, el fragmento proximal se mantiene flexionado y abducido en varo. ¿Cuál es la conducta quirúrgica más segura?", [
                ("Reducir primero la fractura sin varo (mediante joystick, pinza reductora o cerclaje percutáneo respetuoso del periostio) antes de definir el punto de entrada y fresar para un clavo cefalomedular largo", True, "Reducir antes de fresar evita entrar lateral y fijar en varo, que es el principal predictor de rotura del clavo."),
                ("Introducir el clavo sin reducir confiando en que el clavo enderezará el fragmento", False, "El canal proximal ancho permite que el clavo fije y bloquee la deformidad en varo."),
                ("Desperiostizar 360° toda la diáfisis para poner una placa lateral corta", False, "Destruye el aporte vascular cortical y eleva el riesgo de seudoartrosis."),
                ("Usar un clavo corto que termine 2 cm debajo del foco", False, "En subtrocantéricas siempre se usa clavo cefalomedular largo."),
            ]),
            preg(2, "Un paciente de 36 años sufre fractura bicondílea del fémur distal (AO 33C2) en un accidente de auto. ¿Por qué es imprescindible solicitar TC preoperatoria antes de entrar a quirófano?", [
                ("Porque hasta 38 % de las fracturas 33C asocian un trazo coronal de Hoffa que suele pasar inadvertido en radiografías simples", True, "Detectar un fragmento de Hoffa obliga a fijarlo con tornillos en plano sagital antes de colocar la placa lateral."),
                ("Porque la radiografía simple nunca muestra si el fémur está fracturado", False, "La fractura mayor es obvia en Rx; la TC descubre el trazo coronal oculto."),
                ("Para evitar tener que realizar reducción anatómica articular", False, "Al contrario, permite planificar una reducción articular anatómica exacta."),
                ("Únicamente para medir el grosor de la piel", False, "Incorrecto."),
            ]),
            preg(3, "Al operar un fémur distal con placa lateral bloqueada, el fragmento distal rota constantemente hacia posterior (recurvatum). ¿Qué músculo causa esa deformidad y cómo la neutralizas en la mesa?", [
                ("Los gastrocnemios; se neutralizan colocando un soporte o triángulo bajo el fémur distal flexionando la rodilla unos 30°", True, "Flexionar ligeramente la rodilla relaja los gastrocnemios y corrige el recurvatum."),
                ("El psoas ilíaco; se corrige extendiendo la rodilla a 0°", False, "El psoas actúa sobre el trocánter menor proximal."),
                ("El tibial anterior; se corrige con dorsiflexión forzada del tobillo", False, "La dorsiflexión tensa más los gastrocnemios y empeora el recurvatum."),
                ("El glúteo medio; se corrige abduciendo la cadera", False, "Actúa en el trocánter mayor."),
            ]),
            preg(4, "¿Qué diseño técnico de osteosíntesis puente con placa bloqueada lateral en fémur distal reduce la tasa de seudoartrosis por 'rigidez excesiva'?", [
                ("Usar placa larga (13–15 orificios) dejando 4–5 orificios libres sobre la zona conminuta para dar longitud de trabajo adecuada", True, "Permite micromovimiento controlado (2–10 % strain) que estimula el callo perióstico sin fatigar la placa."),
                ("Rellenar todos los orificios de una placa corta con tornillos bloqueados pegados al foco", False, "Crea rigidez excesiva y concentra esfuerzos rompiendo la placa."),
                ("Usar solo dos tornillos unicorticales en la diáfisis", False, "Riesgo de arrancamiento precoz."),
                ("Abrir ampliamente el foco metafisario para retirar todo el hematoma", False, "Destruye la biología de consolidación."),
            ]),
            preg(5, "¿En cuál escenario resulta especialmente ventajoso un clavo intramedular retrógrado femoral frente a una placa lateral aislada?", [
                ("Fractura extraarticular 33A en un paciente con obesidad mórbida y fractura ipsilateral de tibia (rodilla flotante)", True, "Permite fijar ambos huesos por una misma incisión anterior con mínimo daño blando y fijación en el eje mecánico."),
                ("Fractura de Hoffa aislada (33B3)", False, "Se fija con tornillos de compresión anteroposteriores/posteroanteriores."),
                ("Infección séptica activa dentro de la articulación de la rodilla", False, "La artritis séptica activa contraindica un clavo transarticular retrógrado."),
                ("Rodilla anquilosada rígidamente en 0° de extensión", False, "Impide flexionar la rodilla para acceder a la escotadura intercondílea."),
            ]),
            preg(6, "Un paciente operado hace dos meses de fémur distal con placa lateral presenta dolor punzante persistente en la cara medial de la rodilla sobre el cóndilo medial. ¿Qué error anatómico frecuente explica este síntoma?", [
                ("Tornillos bloqueados demasiado largos que sobresalen en la cortical medial debido a la forma trapezoidal del fémur distal", True, "Una AP estándar sin vista oblicua o conocimiento de la inclinación medial oculta fácilmente puntas sobresaliendo medialmente."),
                ("Placa colocada demasiado medial", False, "La placa se colocó lateral."),
                ("Lesión del nervio cubital", False, "Pertenece al brazo."),
                ("Rotura espontánea del tendón de Aquiles", False, "Sin relación."),
            ]),
            preg(7, "En el enclavado retrógrado de fémur distal, ¿qué complicación ocurre si colocas el punto de entrada demasiado posterior en la escotadura intercondílea?", [
                ("Lesión de la inserción femoral del ligamento cruzado posterior y tendencia a deformidad en recurvatum", True, "El punto correcto queda justo anterior al LCP en el vértice de la línea de Blumensaat."),
                ("Fractura del trocánter mayor", False, "No guarda relación."),
                ("Lesión de la arteria tibial anterior", False, "Distal a la rodilla."),
                ("Imposibilidad de bloquear proximalmente", False, "El peligro directo es el LCP y el eje sagital."),
            ]),
            preg(8, "En un adulto mayor con osteoporosis grave y fractura supracondílea de fémur distal con defecto cortical medial que necesita carga precoz, ¿qué montaje ofrece mayor resistencia al colapso en varo?", [
                ("Constructo combinado clavo retrógrado + placa lateral bloqueada (o doble placa medial y lateral)", True, "Aporta soporte de columna medial y lateral permitiendo carga temprana sin falla mecánica."),
                ("Férula de yeso por doce semanas", False, "Conlleva morbilidad extrema y consolidación viciosa."),
                ("Placa lateral corta con tornillos unicorticales", False, "Falla rápidamente en varo en hueso osteoporótico con defecto medial."),
                ("Tracción cutánea en cama", False, "Improcedente."),
            ]),
        ],
        "caso": {
            "titulo": "Fractura bicondílea de fémur distal en adulto de 44 años",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un conductor de 44 años sufre fractura cerrada supracondílea-intercondílea del fémur distal derecho (AO 33C2). Pulsos pedios normales y simétricos. Antes de entrar a quirófano, ¿qué estudio es indispensable además de las radiografías?",
                    "opciones": [
                        {"t": "Tomografía computarizada con cortes axiales y sagitales para descartar fractura coronal de Hoffa y planear los tornillos articulares", "fb": "Hasta 38 % de las 33C tienen un trazo coronal de Hoffa oculto que cambia por completo la estrategia de fijación.", "ir": "n1", "ok": True},
                        {"t": "Subirlo directo a placa lateral sin TC porque la AP ya muestra la fractura", "fb": "Omitir un fragmento de Hoffa provoca desplazamiento articular secundario y artrosis rápida.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "La TC muestra un fragmento de Hoffa lateral más conminución metafisaria. ¿Cuál es la secuencia quirúrgica correcta?",
                    "opciones": [
                        {"t": "Reducir anatómicamente la superficie articular fijando primero el Hoffa con tornillos hundidos, luego puentear la metáfisis por MIPO con placa larga lateral respetando longitud de trabajo y comprobando eje mecánico", "fb": "Combina estabilidad absoluta articular con estabilidad relativa biológica en la metáfisis.", "ir": "fin", "ok": True},
                        {"t": "Fijar solo la diáfisis dejando el Hoffa libre y llenando todos los orificios de una placa corta", "fb": "Destruye la congruencia articular y crea rigidez excesiva con alto riesgo de no unión.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "La TC preoperatoria, el soporte bajo la rodilla contra el recurvatum y la técnica MIPO con buena longitud de trabajo aseguran una rodilla funcional.",
                },
            },
        },
        "guion": {
            "entrada": "Arrancamos el bloque de trauma complejo de miembro inferior con los dos extremos más exigentes del fémur: la región subtrocantérica y el fémur distal. Aquí el secreto no es la fuerza del implante, sino dominar los músculos antes de fijar.",
            "puentes": [
                "Empecemos arriba entendiendo por qué los cinco centímetros subtrocantéricos soportan las fuerzas más extremas del esqueleto.",
                "Veamos la regla de oro de quirófano: reducir sin varo antes de fresar e implantar un clavo cefalomedular largo.",
                "Bajemos al fémur distal para estudiar los gastrocnemios, la clasificación AO 33 y la trampa coronal de Hoffa.",
                "Entremos a la técnica MIPO con placa LISS, la forma trapezoidal de los cóndilos y cómo evitar la rigidez excesiva.",
                "Comparemos ahora el clavo retrógrado femoral y el constructo combinado clavo-placa en ancianos osteoporóticos.",
                "Cerremos repasando las deformidades a evitar, el manejo de la seudoartrosis y la rehabilitación temprana de rodilla.",
            ],
            "cierre": "Grábate dos reglas de oro del fémur complejo: en subtrocantéricas reduce sin varo antes de fresar, y en fémur distal pide siempre TC para detectar Hoffa y usa placa larga MIPO o constructo combinado que permita mover la rodilla desde el inicio.",
        },
    }

    # =========================================================================
    # TEMA R2-2.2: Meseta tibial (Schatzker y tres columnas)
    # =========================================================================
    t2 = {
        "esquema": 1,
        "slug": "r2-inf-meseta-tibial",
        "titulo": "Fracturas de meseta tibial",
        "anio": "R2",
        "bloque": 2,
        "numero": 2,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Schatzker J, Kfuri M. Revisiting the management of tibial plateau fractures (Injury / 3D concept)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35491294/"},
            {"nombre": "Luo CF et al. Three-column fixation for complex tibial plateau fractures (JOT)", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/20926961/"},
        ],
        "ilustracion": "En meseta tibial de alta energía las partes blandas mandan sobre el reloj: aplica 'span, scan and plan', clasifica en 3D con Schatzker y las tres columnas de Luo, y recuerda que Schatzker IV equivale a luxación de rodilla.",
        "preguntaInicial": "Un motociclista llega con fractura bicondílea Schatzker VI de meseta tibial, rodilla muy edematosa y flictenas nacientes: ¿por qué operar de inmediato con doble placa es un error grave y qué debes hacer esta noche?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Las fracturas de meseta tibial abarcan dos enfermedades distintas: caídas de baja energía en hueso osteoporótico con hundimiento del platillo lateral, y colisiones de alta energía con explosión bicondílea, sufrimiento severo de piel, síndrome compartimental y lesión vascular. Dominar el manejo por etapas y la anatomía de las tres columnas transforma los resultados.",
            "secciones": [
                {
                    "titulo": "Clasificación clásica de Schatzker y las tres columnas de Luo",
                    "rotulos": ["Schatzker I, II y III: platillo lateral (baja energía)", "Schatzker IV, V y VI: medial y alta energía", "Concepto moderno de tres columnas en cortes axiales de TC"],
                    "puntos": [
                        "Schatzker clasificó las fracturas de meseta tibial en seis tipos: tipo uno cizallamiento puro del platillo lateral (jóvenes con hueso denso); tipo dos cizallamiento más depresión del platillo lateral (el más frecuente en adultos); tipo tres depresión central aislada del platillo lateral (hueso osteoporótico); tipo cuatro fractura del platillo medial (alta energía, frecuentemente fractura-luxación de rodilla con grave riesgo poplíteo y peroneo); tipo cinco bicondílea respetando continuidad metafisodiafisaria; y tipo seis bicondílea con disociación completa entre metáfisis y diáfisis.",
                        "La radiografía AP bidimensional pasa por alto trazos en plano coronal posterior presentes hasta en cincuenta por ciento de las fracturas complejas. Luo propuso el concepto de las tres columnas en cortes axiales de TC: columna lateral, columna medial y columna posterior (posteromedial y posterolateral).",
                        "Identificar un fragmento cizallante posteromedial o posterolateral en la TC axial es decisivo: una placa lateral aislada con tornillos dirigidos de lateral a medial no captura ni sostiene un trazo coronal posterior, permitiendo que el cóndilo femoral se subluxe hacia atrás al flexionar la rodilla.",
                    ],
                    "figura": fig_svg("r2-inf-meseta-schatzker", "Mapa diagnóstico de Schatzker I–VI, concepto tridimensional de tres columnas de Luo y protocolo escalonado 'Span, Scan and Plan'."),
                },
                {
                    "titulo": "Protocolo en dos tiempos ('Span, Scan and Plan') y alertas neurovasculares",
                    "rotulos": ["Por qué diferir la osteosíntesis definitiva en alta energía", "Schatzker IV = luxación de rodilla hasta demostrar lo contrario", "Vigilancia de síndrome compartimental y lesión meniscal"],
                    "puntos": [
                        "Históricamente, operar en las primeras veinticuatro horas una meseta tibial Schatzker cinco o seis con edema severo mediante una incisión anterior única producía tasas de infección profunda superiores a treinta a cincuenta por ciento. El protocolo moderno en dos tiempos ('Span, Scan and Plan') bajó esa infección por debajo de cinco a diez por ciento: primero se aplica en urgencias un fijador externo puente fémur-tibia (clavos bien alejados de la futura zona de placas) restaurando longitud y alineación por ligamentotaxis; segundo se realiza TC con reconstrucción 3D ya alineada; y tercero se opera definitivamente cuando baja el edema, sanan las flictenas y aparece el signo de la arruga cutánea (habitualmente siete a catorce días).",
                        "Recuerda siempre que una fractura del platillo medial Schatzker cuatro (en especial con extensión a las espinas tibiales) equivale biomecánicamente a una luxación de rodilla reducida: exige calcular el índice tobillo-brazo (<0.9 = angio-TC urgente) y explorar el nervio peroneo común antes de cualquier manipulación.",
                        "Además, las mesetas tibiales de alta energía conllevan alto riesgo de síndrome compartimental agudo de la pierna y asocian desgarro del menisco lateral (frecuentemente atrapado dentro de la fractura en Schatzker tipo dos) o lesión de ligamentos cruzados hasta en cincuenta a setenta por ciento de los casos.",
                    ],
                    "figura": fig_png("proc-nb3-fijador-tibia", "Principios de estabilización externa temporal alejada del foco quirúrgico futuro para proteger la envoltura cutánea de la rodilla."),
                    "ejercicio": {
                        "pregunta": "En un paciente con fractura Schatzker IV del platillo medial tras accidente de moto, ¿qué dos estructuras neurovasculares críticas debes evaluar de inmediato aunque los pulsos parezcan presentes?",
                        "respuesta": "La arteria poplítea (midiendo índice tobillo-brazo y vigilancia seriada porque Schatzker IV equivale a luxación de rodilla) y el nervio peroneo común (dorsiflexión de tobillo y hallux).",
                    },
                },
                {
                    "titulo": "Indicaciones quirúrgicas y umbrales de reducción en meseta tibial",
                    "rotulos": ["Inestabilidad articular, escalón y ensanchamiento condíleo", "Cuándo es válido el manejo conservador"],
                    "puntos": [
                        "Las indicaciones claras de cirugía en meseta tibial incluyen: inestabilidad articular en varo o valgo mayor de diez grados en extensión completa (o apertura asimétrica marcada comparada con la rodilla sana), escalón o depresión articular que compromete la zona de carga (clásicamente mayor de dos a tres milímetros en pacientes activos, aunque hoy se evalúa sobre todo la estabilidad mecánica y congruencia de la zona de apoyo), ensanchamiento del platillo mayor de cinco milímetros, cualquier fractura del platillo medial (Schatzker cuatro por su tendencia al varo), fracturas bicondíleas (cinco y seis) y fracturas expuestas o con lesión vascular/compartimental.",
                        "El manejo conservador con rodillera articulada desbloqueada tempranamente (movilidad sin carga durante seis a ocho semanas) es excelente en fracturas laterales mínimamente desplazadas (<2 mm) con rodilla completamente estable en extensión y en adultos mayores de baja demanda con depresiones leves estables.",
                    ],
                },
                {
                    "titulo": "Abordajes anterolateral y posteromedial y técnica de 'rafting' subcondral",
                    "rotulos": ["Abordaje anterolateral en palo de hockey y artrotomía submeniscal", "Elevación del hundimiento, injerto y tornillos en balsa (rafting)", "Abordaje posteromedial de Lobenhoffer para columna medial y posterior"],
                    "puntos": [
                        "Para los platillos laterales (Schatzker uno a tres y componente lateral de cinco y seis), el abordaje anterolateral curvo centrado sobre el tubérculo de Gerdy levanta el tibial anterior y realiza una artrotomía submeniscal (elevando el menisco lateral con suturas de referencia para repararlo intacto al final). Esto permite ver directamente el cartílago articular: se eleva el fragmento hundido en bloque desde una ventana cortical metafisaria usando un impactador ancho, se rellena el vacío subcondral con autoinjerto, aloinjerto o cemento de fosfato cálcico, y se fija con una placa lateral anatómica colocando múltiples tornillos pequeños (3.5 mm) en empalizada justo debajo del cartílago ('rafting') para impedir el rehundimiento.",
                        "En fracturas bicondíleas o con fragmento posteromedial, la regla es usar DOS incisiones separadas por un puente cutáneo amplio (mínimo siete centímetros) evitando desperiostizar la cresta tibial anterior. El abordaje posteromedial (intervalo entre el semimembranoso/pata de ganso y la cabeza medial del gastrocnemio) expone directamente el vértice del fragmento posteromedial para aplicar una placa de sostén antiglide en el ápice del trazo (que neutraliza las fuerzas de cizallamiento mucho mejor que una placa lateral bloqueada sola).",
                        "En trazos posterolaterales puros de difícil acceso, los abordajes posterolaterales (Frosch o Carlson, protegiendo el nervio peroneo común y el ramo de la arteria tibial anterior a 4–5 cm distal a la interlínea) permiten sostén posterior directo.",
                    ],
                    "figura": fig_png("bases-nb3-artroscopia-rodilla", "Visualización directa del cartílago tibial y el menisco, cuya reparación submeniscal y sostén con tornillos en balsa previenen la artrosis precoz."),
                },
                {
                    "titulo": "Inestabilidad residual, rehabilitación y pronóstico a largo plazo",
                    "rotulos": ["Prueba de ligamentos al concluir la osteosíntesis", "Movilización inmediata sin carga durante 8–12 semanas", "Artrosis postraumática y riesgo en futura prótesis de rodilla"],
                    "puntos": [
                        "Al finalizar la fijación ósea estable, explora bajo anestesia la estabilidad colateral y cruzada de la rodilla: las avulsiones óseas de la espina tibial (LCA) se fijan en el mismo acto, mientras las roturas intrasustancia de cruzados suelen manejarse en forma diferida tras consolidar la fractura y recuperar rango de movimiento.",
                        "La rehabilitación postoperatoria sigue un equilibrio estricto: movilización pasiva y activa inmediata de la rodilla (objetivo cero a noventa grados en las primeras dos a tres semanas) para evitar rigidez y nutrir el cartílago, combinada con descarga o apoyo mínimo de punta de pie durante ocho a doce semanas hasta confirmar consolidación trabecular subcondral y evitar el colapso tardío.",
                        "Recuerda finalmente que la infección profunda tras una meseta tibial complicada puede arruinar el resultado de una eventual prótesis total de rodilla años después: respetar las partes blandas en dos tiempos y restaurar el eje mecánico son tus dos mejores inversiones para el futuro del paciente.",
                    ],
                    "figura": fig_png("bases-nb3-compartimentos-pierna", "Vigilancia anatómica de los cuatro compartimentos de la pierna y paquetes vasculares durante toda la evolución de una meseta tibial de alta energía."),
                },
            ],
            "perlas": [
                "Meseta tibial de alta energía (Schatzker V–VI) con edema o flictenas = 'Span, Scan and Plan' (fijador externo puente → TC → ORIF a los 7–14 días con signo de la arruga).",
                "Schatzker IV (platillo medial) equivale a luxación de rodilla: mide ITB y explora siempre el nervio peroneo común.",
                "Usa TC axial (3 columnas de Luo) para detectar fragmentos posteromediales que exigen abordaje posteromedial y placa antiglide (con puente cutáneo ≥7 cm respecto a la incisión lateral).",
                "Eleva el hundimiento en bloque, rellena el defecto subcondral, sostén con tornillos en balsa (rafting) y repara el menisco tras la artrotomía submeniscal.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuál es el tipo más frecuente de fractura de meseta tibial en la clasificación de Schatzker?", "Schatzker tipo II: cizallamiento más depresión del platillo lateral."),
            card(2, "¿Por qué una fractura Schatzker tipo IV (platillo medial) conlleva tan alto riesgo neurovascular?", "Porque equivale a una fractura-luxación de rodilla de alta energía con riesgo directo sobre la arteria poplítea y el nervio peroneo común."),
            card(3, "¿Qué diferencia a Schatzker V de Schatzker VI?", "Ambas son bicondíleas, pero Schatzker VI presenta disociación completa entre la metáfisis y la diáfisis tibial."),
            card(4, "¿Qué aporta la clasificación de las tres columnas de Luo en cortes axiales de TC?", "Identifica fracturas de la columna posterior (posteromedial/posterolateral) que pasan inadvertidas en AP y exigen sostén posterior dedicado."),
            card(5, "¿En qué consiste la estrategia 'Span, Scan and Plan' en mesetas tibiales de alta energía?", "Fijador externo puente inmediato → TC tras ligamentotaxis → fijación definitiva diferida 7–14 días cuando ceden edema y flictenas."),
            card(6, "¿Qué distancia mínima de puente cutáneo debe respetarse entre la incisión anterolateral y la posteromedial en meseta tibial?", "Al menos 7 centímetros (manteniendo incisiones bien separadas para evitar necrosis de piel)."),
            card(7, "¿Qué es la técnica de 'rafting' (tornillos en balsa) en una meseta tibial?", "Colocar varios tornillos subcondrales paralelos de pequeño diámetro (3.5 mm) justo debajo de la superficie articular elevada para evitar su rehundimiento."),
            card(8, "¿Qué maniobra permite ver directamente el platillo lateral sin dañar el menisco durante el abordaje anterolateral?", "La artrotomía submeniscal (elevando temporalmente el menisco lateral con suturas y reinsertándolo al cierre)."),
            card(9, "¿Por qué el abordaje posteromedial de Lobenhoffer es superior a una placa lateral sola ante un fragmento posteromedial?", "Permite colocar una placa de sostén antiglide directamente sobre el ápice del trazo coronal medial-posterior."),
            card(10, "¿Qué estructura vascular cruza la membrana interósea a 4–5 cm distal a la interlínea articular limitando la extensión distal del abordaje posterolateral?", "La arteria tibial anterior."),
            card(11, "¿Cuánto tiempo suele mantenerse la descarga (sin apoyo completo) tras fijar una fractura de meseta tibial con hundimiento?", "Habitualmente 8 a 12 semanas, manteniendo movilidad precoz de la rodilla desde la primera semana."),
            card(12, "¿Qué lesión de partes blandas intraarticulares ocurre con mayor frecuencia atrapada en una Schatzker II?", "Desgarro o desinserción periférica del menisco lateral."),
        ],
        "preguntas": [
            preg(1, "Un motociclista de 35 años llega con fractura bicondílea Schatzker VI de meseta tibial, edema masivo a tensión y flictenas hemorrágicas en la cara anterior de la rodilla. ¿Cuál es la conducta quirúrgica más segura esta noche?", [
                ("Colocar un fijador externo puente fémur-tibia con clavos alejados de futuras incisiones, vigilar compartimentos, pedir TC y diferir la ORIF definitiva 7–14 días hasta el signo de la arruga", True, "El protocolo 'Span, Scan and Plan' reduce drásticamente las infecciones profundas frente a la osteosíntesis aguda sobre piel edematosa."),
                ("Realizar reducción abierta inmediata con doble placa por una incisión anterior única", False, "Asocia tasas de necrosis cutánea e infección profunda superiores a 35–50 %."),
                ("Colocar un yeso circular cerrado y dar de alta", False, "Riesgo grave de síndrome compartimental y colapso articular."),
                ("Implantar una prótesis total de rodilla primaria de urgencia en un joven de 35 años", False, "Contraindicado en un adulto joven con trauma agudo."),
            ]),
            preg(2, "Un paciente sufre una fractura desplazada del platillo medial (Schatzker IV) con extensión a la espina tibial. ¿Qué evaluación inmediata es obligatoria en urgencias?", [
                ("Evaluación vascular estricta (pulsos e índice tobillo-brazo; angio-TC si ITB <0.9) y exploración del nervio peroneo común, además de vigilancia compartimental", True, "Schatzker IV es equivalente a una luxación de rodilla con alto riesgo de lesión de arteria poplítea y nervio peroneo."),
                ("Solicitar solo radiografía lateral sin revisar pulsos", False, "Puede omitir una isquemia poplítea devastadora."),
                ("Dar carga completa inmediata porque el platillo lateral está intacto", False, "El platillo medial soporta la mayor proporción de carga y se colapsa en varo."),
                ("Hacer artroscopia inmediata con bomba a alta presión", False, "La irrigación artroscópica a presión en fracturas de alta energía puede precipitar síndrome compartimental por extravasación."),
            ]),
            preg(3, "En la tomografía axial de una fractura bicondílea de meseta tibial identificas un gran fragmento cizallante en la columna posteromedial con trazo coronal. ¿Por qué una placa lateral bloqueada aislada suele fallar en este caso?", [
                ("Porque los tornillos laterales no logran buen agarre perpendicular en el fragmento posteromedial coronal; requiere abordaje posteromedial dedicado y placa de sostén antiglide", True, "Es la gran lección clínica del modelo de tres columnas de Luo."),
                ("Porque las placas laterales no pueden llevar tornillos bloqueados", False, "Sí los llevan, pero la trayectoria lateral no neutraliza el cizallamiento coronal posteromedial."),
                ("Porque el fragmento posteromedial nunca consolida", False, "Consolida muy bien cuando se sostiene con placa antiglide posteromedial."),
                ("Porque el platillo medial no soporta peso", False, "Al contrario, el compartimento medial soporta ~60 % de la carga articular."),
            ]),
            preg(4, "¿Qué maniobra quirúrgica específica se utiliza en el abordaje anterolateral para visualizar directamente la depresión del platillo tibial lateral preservando el menisco?", [
                ("Artrotomía submeniscal (incisión bajo el menisco lateral con suturas de referencia y reinserción al cierre)", True, "Expone completamente el cartílago hundido y permite reparar desgarros periféricos del menisco."),
                ("Meniscectomía lateral total rutinaria en todos los pacientes", False, "Acelera dramáticamente la artrosis postraumática."),
                ("Osteotomía transversal de la rótula", False, "No se emplea para el platillo lateral."),
                ("Sección del ligamento colateral lateral", False, "Genera inestabilidad en varo."),
            ]),
            preg(5, "Después de elevar en bloque un platillo lateral hundido 10 mm en una fractura Schatzker II y rellenar el defecto metafisario con sustituto óseo/injerto, ¿qué técnica evita que el cartílago vuelva a hundirse?", [
                ("Colocar una empalizada de tornillos subcondrales de pequeño diámetro ('rafting') justo debajo del cartílago elevados junto con la placa lateral", True, "Los tornillos en balsa sostienen mecánicamente la placa subcondral durante la consolidación."),
                ("Dejar el defecto metafisario vacío sin tornillos subcondrales", False, "El fragmento articular colapsa rápidamente bajo la tensión muscular."),
                ("Permitir trote a las dos semanas", False, "La carga completa precoz hunde la reparación antes de consolidar."),
                ("Colocar solo un clavo intramedular tibial", False, "Un clavo no sostiene un hundimiento articular periférico."),
            ]),
            preg(6, "Cuando se planifica una fijación con doble abordaje (anterolateral y posteromedial) en una meseta tibial Schatzker V, ¿qué distancia mínima de piel intacta debe mantenerse entre ambas incisiones?", [
                ("Al menos 7 centímetros de puente cutáneo bien perfundido", True, "Minimiza el riesgo de necrosis del puente cutáneo y dehiscencia sobre las placas."),
                ("1 centímetro basta en la tibia proximal", False, "Garantiza necrosis isquémica de la piel intermedia."),
                ("Se deben unir ambas incisiones en una sola curva anterior", False, "La incisión única anterior amplia fue abandonada por altísima necrosis cutánea."),
                ("No importa la separación si se usa sutura continua", False, "La perfusión cutánea depende del ancho del puente, no del tipo de hilo."),
            ]),
            preg(7, "Al realizar un abordaje posterolateral a la meseta tibial, ¿qué estructura arterial limita la disección distal al atravesar la membrana interósea a unos 4–5 cm por debajo de la interlínea articular?", [
                ("La arteria tibial anterior", True, "Limita la extensión distal del abordaje posterolateral; lesionarla causa hemorragia profunda difícil de controlar."),
                ("La arteria femoral profunda", False, "Se ubica en el muslo proximal."),
                ("La arteria dorsal del pie", False, "Se ubica en el tobillo y pie."),
                ("La arteria circunfleja humeral posterior", False, "Pertenece al hombro."),
            ]),
            preg(8, "Tras una osteosíntesis estable de fractura Schatzker II de meseta tibial, ¿cuál es el equilibrio correcto entre movilidad y carga en el postoperatorio?", [
                ("Movilización pasiva y activa inmediata de la rodilla desde la primera semana manteniendo descarga (sin apoyo completo) por 8–12 semanas", True, "Previene artrofibrosis y nutre el cartílago sin hundir la superficie articular antes de consolidar."),
                ("Yeso rígido en extensión durante 12 semanas", False, "Deja rigidez severa de rodilla."),
                ("Carga completa sin muletas al tercer día", False, "Provoca rehundimiento del platillo lateral."),
                ("Mantener el fijador externo puente durante cuatro meses tras poner la placa", False, "El fijador se retira al realizar la fijación definitiva."),
            ]),
        ],
        "caso": {
            "titulo": "Meseta tibial bicondílea tras colisión en motocicleta",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Recibes a un hombre de 32 años con fractura cerrada de meseta tibial Schatzker VI, rodilla muy tensa y dos flictenas serosas anteriores. Pulsos normales, ITB 1.0 y compartimentos aún blandos. ¿Qué plan de dos tiempos activas?",
                    "opciones": [
                        {"t": "Fijador externo puente fémur-tibia esta noche con clavos lejos de futuras placas, vigilancia de compartimentos y TC 3D una vez alineado ('Span, Scan and Plan')", "fb": "Protege la piel, reduce el edema por ligamentotaxis y permite planear con precisión las columnas en TC.", "ir": "n1", "ok": True},
                        {"t": "Doble placa inmediata en la madrugada antes de que aparezcan más flictenas", "fb": "Operar a través de piel traumatizada aguda eleva masivamente la necrosis e infección profunda.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "Diez días después el signo de la arruga es positivo y la TC muestra un gran fragmento cizallante posteromedial más hundimiento lateral. ¿Qué estrategia quirúrgica eliges?",
                    "opciones": [
                        {"t": "Doble abordaje separado (≥7 cm): posteromedial para placa de sostén antiglide en el ápice medial y anterolateral con artrotomía submeniscal, elevación, injerto y tornillos en balsa (rafting)", "fb": "Controla las tres columnas con estabilidad absoluta articular respetando el puente cutáneo.", "ir": "fin", "ok": True},
                        {"t": "Una sola placa lateral bloqueada sin abordar el fragmento posteromedial", "fb": "Deja sin sostén la columna posteromedial y arriesga colapso en varo y subluxación posterior.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "El respeto riguroso por las partes blandas en dos tiempos y la fijación específica por columnas definen la cirugía moderna de meseta tibial.",
                },
            },
        },
        "guion": {
            "entrada": "La meseta tibial es una lección de humildad y paciencia quirúrgica: si corres a operar sobre una piel edematosa pierdes la rodilla por infección, y si ignoras la columna posterior en la tomografía la fijación fracasa en varo. Hoy vamos a dominar Schatzker, las tres columnas y el manejo en dos tiempos.",
            "puentes": [
                "Empecemos uniendo la clasificación clásica de Schatzker con el mapa axial de las tres columnas de Luo.",
                "Revisemos el protocolo 'Span, Scan and Plan' y por qué toda Schatzker cuatro exige pensar en luxación de rodilla.",
                "Precisemos ahora los umbrales reales que llevan una meseta tibial a quirófano frente al manejo conservador.",
                "Entremos a la técnica quirúrgica: artrotomía submeniscal, tornillos en balsa y abordaje posteromedial de Lobenhoffer.",
                "Cerremos con la evaluación ligamentaria final, la movilidad precoz sin carga y la protección a largo plazo de la rodilla.",
            ],
            "cierre": "Llévate cuatro reglas de oro en meseta tibial: en alta energía aplica siempre 'Span, Scan and Plan', en Schatzker cuatro mide el ITB, revisa la columna posterior en TC axial y mantén al menos siete centímetros entre incisiones.",
        },
    }

    # =========================================================================
    # TEMA R2-2.3: Pilón tibial
    # =========================================================================
    t3 = {
        "esquema": 1,
        "slug": "r2-inf-pilon-tibial",
        "titulo": "Fracturas de pilón tibial",
        "anio": "R2",
        "bloque": 2,
        "numero": 3,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Sirkin M et al. A staged protocol for soft tissue management in the treatment of complex pilon fractures (JOT)", "anio": 1999, "url": "https://pubmed.ncbi.nlm.nih.gov/10052780/"},
            {"nombre": "AO Surgery Reference — Distal Tibia (Pilon) Fractures", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/distal-tibia"},
        ],
        "ilustracion": "El pilón tibial nace de compresión axial brutal sobre una piel mínima sin músculo: el protocolo escalonado de Sirkin con fijador en delta, mapa TC de los fragmentos constantes (Chaput, Volkmann y medial) y reconstrucción articular precisa determinan el destino del tobillo.",
        "preguntaInicial": "Un paciente cae de un andamio con fractura conminuta del plafón tibial (Rüedi-Allgöwer III) y tobillo extremadamente edematoso: ¿por qué los cuatro principios históricos de Rüedi solo funcionan hoy cuando se aplican en dos tiempos?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Pocas fracturas en toda la ortopedia ponen tan a prueba la disciplina del cirujano como el pilón tibial (plafón tibial distal). A diferencia de las fracturas maleolares por rotación, aquí el astrágalo actúa como un martillo empujado hacia arriba contra la tibia distal bajo piel casi sin tejido subcutáneo. Operar antes de que la piel sane conduce a necrosis, osteomielitis y amputación.",
            "secciones": [
                {
                    "titulo": "Mecanismo de carga axial, Rüedi-Allgöwer y clasificación AO/OTA 43",
                    "rotulos": ["El astrágalo como martillo en dorsiflexión o flexión plantar", "Rüedi-Allgöwer I, II y III", "Clasificación AO 43A, 43B y 43C"],
                    "puntos": [
                        "El pilón tibial se produce por compresión axial de alta energía (caída de altura o choque frontal contra el pedal). La posición del pie en el impacto dicta qué parte del plafón estalla: en flexión plantar se impacta el borde posterior, en posición neutra explota todo el plafón formando un trazo en Y, y en dorsiflexión se impacta el reborde anterior.",
                        "Rüedi y Allgöwer clasificaron las fracturas del pilón tibial en tres tipos: tipo uno fractura intraarticular sin desplazamiento significativo; tipo dos desplazamiento articular importante sin gran conminución ni impactación; y tipo tres conminución e impactación severa de la superficie articular y metáfisis.",
                        "La clasificación AO/OTA 43 aporta mayor precisión quirúrgica: 43A extraarticular metafisaria distal, 43B articular parcial (donde una columna conserva continuidad con la diáfisis, guiando el lado de la placa de sostén) y 43C articular completa (C1 simple, C2 conminución metafisaria y C3 conminución articular y metafisaria completa).",
                    ],
                    "figura": fig_svg("r2-inf-pilon-etapas", "Estrategia en dos tiempos para pilón tibial: fijador externo en delta, mapa de los tres fragmentos constantes en TC y reconstrucción ordenada de la superficie articular."),
                },
                {
                    "titulo": "Protocolo en dos tiempos de Sirkin y el fijador externo en delta",
                    "rotulos": ["Cómo Sirkin desplomó las complicaciones de herida", "Montaje correcto del marco en delta y prevención del equino", "¿Fijar el peroné en la etapa uno o diferirlo?"],
                    "puntos": [
                        "En los años ochenta y noventa, la osteosíntesis abierta inmediata de pilones de alta energía provocaba necrosis de herida e infección profunda en treinta a cincuenta por ciento de los pacientes. El protocolo escalonado en dos tiempos de Sirkin y Patterson cambió la historia: etapa uno en urgencias con fijador externo transarticular en delta que restaura longitud y alineación y descomprime la piel; espera hospitalaria o ambulatoria vigilada de siete a catorce (a veces veintiún) días hasta que desaparezcan las flictenas y aparezca el signo de la arruga cutánea; y etapa dos de reconstrucción definitiva planeada con TC.",
                        "Un marco en delta bien construido lleva dos clavos de Schanz de 5 mm en la cara anteromedial tibial bien proximales a la futura zona de placa, un clavo transcalcáneo de medial a lateral (protegiendo el paquete tibial posterior) y un clavo adicional en el primer metatarsiano (o barra al antepié) manteniendo el tobillo a noventa grados para impedir contractura en equino y úlceras del talón.",
                        "Un matiz moderno importante: anteriormente se fijaba siempre el peroné en la etapa uno, pero fijar mal un peroné conminuto o sin TC previa puede dejar el peroné malrotado o estorbar las incisiones definitivas; hoy muchos traumatólogos difieren el peroné a la etapa dos salvo fracturas simples donde la piel lateral esté impecable y el abordaje no choque con la incisión tibial planeada.",
                    ],
                    "figura": fig_png("proc-nb3-fijador-tibia", "Estabilización externa modular proximal alejada de la futura zona quirúrgica para permitir la recuperación de la envoltura cutánea distal."),
                    "ejercicio": {
                        "pregunta": "Al planear un marco en delta en urgencias por pilón tibial AO 43C3, ¿por qué conviene añadir un clavo o soporte al antepié (primer metatarsiano) y dónde debes colocar los clavos tibiales?",
                        "respuesta": "El soporte al antepié mantiene el tobillo a 90° evitando contractura en equino; los clavos tibiales deben quedar bien proximales en la diáfisis anteromedial, completamente fuera de la futura huella de la placa distal.",
                    },
                },
                {
                    "titulo": "Anatomía en TC de los fragmentos constantes y elección del abordaje",
                    "rotulos": ["Los tres fragmentos constantes del pilón (Chaput, Volkmann y medial)", "Abordaje anterolateral (Böhler) frente a anteromedial y posterolateral", "Regla de la piel y sutura de Allgöwer-Donati"],
                    "puntos": [
                        "La tomografía computarizada realizada DESPUÉS de colocar el fijador externo revela casi siempre tres fragmentos articulares constantes ligados a inserciones ligamentarias firmes: el fragmento anterolateral de Tillaux-Chaput (anclado al ligamento tibioperoneo anteroinferior), el fragmento posterolateral de Volkmann (anclado al ligamento tibioperoneo posteroinferior) y el fragmento del maléolo medial (anclado al deltoideo), rodeando frecuentemente un fragmento central impactado ('die-punch').",
                        "La orientación del trazo y la piel sana determinan el abordaje definitivo: el abordaje anterolateral (entre peroné y tibia protegiendo el nervio peroneo superficial) brinda excelente cobertura muscular del compartimento anterior y acceso directo al fragmento de Chaput y a la columna lateral; el abordaje anteromedial (medial al tibial anterior) expone la columna medial y la superficie articular medial (con piel más delgada sobre la placa); y el abordaje posterolateral (entre tendón de Aquiles y peroneos protegiendo el nervio sural) permite fijar simultáneamente el peroné y el fragmento posterior de Volkmann.",
                        "Si necesitas dos incisiones, conserva siempre un puente cutáneo amplio (idealmente mayor de siete centímetros), maneja los bordes sin pinzas dentadas y cierra la piel estrictamente sin tensión mediante puntos modificados de Allgöwer-Donati.",
                    ],
                    "figura": fig_png("proc-nb3-suturas-donati", "La sutura modificada de Allgöwer-Donati protege la perfusión del borde dérmico en la delicada envoltura cutánea del tobillo distal."),
                },
                {
                    "titulo": "Principios clásicos de Rüedi-Allgöwer adaptados y fijación moderna",
                    "rotulos": ["Reconstrucción articular de posterior a anterior", "Relleno de defectos metafisarios y placas anatómicas de bajo perfil", "Alternativas en pilón catastrófico: fijación circular o artrodesis primaria"],
                    "puntos": [
                        "Los cuatro pasos clásicos de Rüedi-Allgöwer (reconstruir longitud del peroné, reconstruir anatómicamente la superficie articular tibial, rellenar el defecto esponjoso metafisario con injerto y aplicar placa de sostén medial o anterolateral) siguen vigentes, pero hoy se construye la articulación de atrás hacia adelante: se toma el fragmento posterior de Volkmann como bloque de referencia estable, se desimpactan los fragmentos centrales contra la cúpula astragalina, se reduce Chaput y el maléolo medial con tornillos interfragmentarios de 2.7/3.5 mm y finalmente se puentea la metáfisis con placas anatómicas bloqueadas de bajo perfil.",
                        "En deformidades primarias en varo (falla por compresión medial) se requiere placa de sostén medial resistente; en deformidades primarias en valgo (falla lateral) la placa anterolateral de sostén contrarresta directamente el colapso.",
                        "En pacientes con pilón AO 43C3 devastado no reconstructible, pérdida masiva de cartílago o partes blandas sumamente comprometidas (diabéticos graves, fumadores intensos, fracturas expuestas IIIB), el fijador externo circular de Ilizarov con alambres tensados o una artrodesis tibiotalar primaria planificada evitan múltiples cirugías fallidas y amputaciones tardías.",
                    ],
                    "figura": fig_png("inf-nb3-tobillo-orif", "Restauración de la congruencia del plafón tibial, la longitud del peroné y la estabilidad de la mortaja."),
                },
                {
                    "titulo": "Complicaciones mayores, rehabilitación y expectativas realistas",
                    "rotulos": ["Dehiscencia, infección profunda y seudoartrosis metafisaria", "Artrosis postraumática: expectativas honestas con el paciente", "Carga diferida y protección del tobillo"],
                    "puntos": [
                        "Aun en manos expertas con protocolo en dos tiempos, las fracturas complejas de pilón tibial conllevan un riesgo no despreciable de dehiscencia cutánea, infección profunda, rigidez de tobillo y artrosis postraumática sintomática (que deriva en artrodesis o reemplazo tardío en diez a veinte por ciento de los tipos C3). Hablar honestamente desde el primer día sobre la gravedad de la lesión evita falsas expectativas.",
                        "Si aparece drenaje persistente o dehiscencia temprana con implante expuesto, actúa pronto: desbridamiento agresivo, cultivos profundos, antibióticos dirigidos y cobertura temprana con colgajo vascularizado antes de que se establezca osteomielitis crónica.",
                        "En el postoperatorio se inicia movilidad activa suave del tobillo al cicatrizar la herida (~2–3 semanas) manteniendo descarga estricta durante diez a doce semanas hasta documentar consolidación metafisaria y articular firme.",
                    ],
                },
            ],
            "perlas": [
                "Pilón tibial de alta energía = protocolo en dos tiempos de Sirkin: fijador externo en delta hoy → TC alineada → ORIF definitiva a los 7–14 días al aparecer el signo de la arruga.",
                "Identifica en la TC los tres fragmentos constantes: Chaput (anterolateral), Volkmann (posterolateral) y medial; construye la articulación de posterior a anterior.",
                "Elige el abordaje según el patrón de colapso (placa medial en falla en varo, anterolateral en valgo), respeta puentes cutáneos ≥7 cm y cierra con Allgöwer-Donati.",
                "En pilones devastados no reconstructibles o huéspedes muy comprometidos, el fijador circular o la artrodesis primaria salvan la extremidad.",
            ],
        },
        "tarjetas": [
            card(1, "¿Qué mecanismo diferencia fundamentalmente a una fractura de pilón tibial de una fractura maleolar común?", "Carga axial de alta energía donde el astrágalo impacta el plafón tibial (vs. trauma rotacional en maleolares)."),
            card(2, "¿Cuáles son los tres tipos de la clasificación de Rüedi-Allgöwer para pilón tibial?", "Tipo I: no desplazada; Tipo II: desplazamiento articular sin gran conminución; Tipo III: conminución e impactación severa."),
            card(3, "¿Qué demostró el protocolo en dos tiempos de Sirkin en pilón tibial?", "Diferir la ORIF definitiva 7–14 días bajo fijador externo puente hasta el signo de la arruga desplomó las complicaciones graves de herida e infección."),
            card(4, "¿Qué componentes integran un fijador externo en delta para pilón tibial?", "Dos clavos tibiales proximales anteromediales, un clavo transcalcáneo (de medial a lateral) y soporte/clavo al antepié manteniendo el tobillo a 90°."),
            card(5, "¿Cuáles son los tres fragmentos articulares constantes del pilón tibial en la TC?", "Fragmento anterolateral de Tillaux-Chaput, fragmento posterolateral de Volkmann y fragmento del maléolo medial."),
            card(6, "¿A qué ligamento permanece unido el fragmento anterolateral de Chaput?", "Al ligamento tibioperoneo anteroinferior (AITFL)."),
            card(7, "¿A qué ligamento permanece unido el fragmento posterolateral de Volkmann?", "Al ligamento tibioperoneo posteroinferior (PITFL)."),
            card(8, "¿En qué orden se reconstruye el bloque articular del pilón tibial en quirófano?", "De posterior a anterior: tomando el fragmento posterior de Volkmann como referencia, desimpactando fragmentos centrales y cerrando Chaput y medial."),
            card(9, "¿Qué tipo de placa de sostén se requiere ante una fractura de pilón que falló en varo frente a una que falló en valgo?", "Falla en varo → placa de sostén medial; falla en valgo → placa de sostén anterolateral."),
            card(10, "¿Qué ventaja principal tiene el abordaje anterolateral (Böhler) sobre el anteromedial puro en pilón tibial?", "Mejor cobertura de tejido blando sobre la placa (músculos del compartimento anterior) y acceso directo a Chaput."),
            card(11, "¿Qué nervio corre peligro superficial en el abordaje anterolateral y cuál en el posterolateral?", "Nervio peroneo superficial en el anterolateral; nervio sural en el posterolateral."),
            card(12, "¿Cuándo se valora un fijador circular de Ilizarov o artrodesis primaria en un pilón tibial?", "En fracturas AO 43C3 devastadas no reconstructibles o en pacientes con partes blandas muy comprometidas/diabetes grave."),
        ],
        "preguntas": [
            preg(1, "Un obrero cae de un segundo piso y llega con fractura AO 43C3 del pilón tibial, edema masivo y piel tensa brillante alrededor del tobillo. ¿Cuál es la primera etapa correcta del manejo?", [
                ("Estabilización inmediata con fijador externo en delta manteniendo el pie a 90°, elevación, TC una vez alineado y diferir la fijación definitiva hasta que aparezca el signo de la arruga (7–14 días)", True, "El protocolo en dos tiempos de Sirkin es el estándar de oro para evitar necrosis cutánea e infección catastrófica."),
                ("Reducción abierta inmediata con dos placas de gran tamaño esa misma noche", False, "Asocia tasas inaceptables de dehiscencia e infección profunda."),
                ("Férula simple y alta a casa por un mes", False, "Permite acortamiento, equino y necrosis de piel por fragmentos desplazados."),
                ("Amputación infrarrotuliana primaria sin evaluar reconstrucción", False, "Improcedente en extremidad viable y perfundida."),
            ]),
            preg(2, "Al revisar la TC axial post-fijador externo de un pilón tibial, identificas los tres fragmentos constantes clásicos. ¿Cómo se llaman el fragmento anterolateral y el posterolateral?", [
                ("Tillaux-Chaput (anterolateral) y Volkmann (posterolateral)", True, "Permanecen anclados respectivamente al AITFL y al PITFL y sirven de anclas geométricas para la reconstrucción."),
                ("Hoffa y Hill-Sachs", False, "Pertenecen a fémur distal y hombro."),
                ("Bennett y Rolando", False, "Pertenecen a la base del primer metacarpiano."),
                ("Thurston-Holland y Maisonneuve", False, "Pertenecen a fisis pediátrica y peroné proximal."),
            ]),
            preg(3, "Una fractura de pilón tibial AO 43C2 muestra su principal deformidad inicial en varo con conminución de la cortical medial. ¿Qué principio de colocación de placa contrarresta directamente esta fuerza deformante?", [
                ("Colocar una placa de sostén (contrafuerte) en la columna medial además de estabilizar la superficie articular", True, "La placa debe actuar como contrafuerte del lado hacia donde tiende a colapsarse la fractura (medial en varo, anterolateral en valgo)."),
                ("Colocar únicamente un tornillo en el peroné sin fijar la tibia medial", False, "El plafón colapsará inevitablemente en varo."),
                ("Colocar solo una aguja de Kirschner percutánea", False, "Insuficiente para resistir el cizallamiento medial."),
                ("Usar yeso sin soporte quirúrgico", False, "Evoluciona a consolidación viciosa en varo y artrosis severa."),
            ]),
            preg(4, "¿Cuál es la razón moderna para NO fijar rutinariamente el peroné en la etapa uno de todos los pilones tibiales antes de tener la TC?", [
                ("Porque una reducción imprecisa del peroné o una incisión lateral mal ubicada puede bloquear la reducción tibial posterior o comprometer el puente cutáneo para la etapa dos", True, "Solo se fija en etapa uno si el trazo peroneo es simple, la piel lateral está excelente y su incisión no compromete el abordaje tibial definitivo."),
                ("Porque el peroné nunca se fija en ningún pilón tibial", False, "Se fija con frecuencia en la etapa dos cuando ayuda a restaurar longitud y estabilidad."),
                ("Porque el peroné no tiene irrigación", False, "Falso."),
                ("Porque el fijador externo no permite radiografías", False, "Al contrario, la TC se toma con el fijador ya puesto."),
            ]),
            preg(5, "Durante un abordaje anterolateral del pilón tibial, ¿qué estructura nerviosa subcutánea cruza el campo quirúrgico y debe identificarse y protegerse desde la incisión?", [
                ("El nervio peroneo superficial", True, "Emergiendo del compartimento lateral en el tercio distal, cruza oblicuamente hacia el dorso del pie justo sobre la incisión anterolateral."),
                ("El nervio tibial posterior", False, "Discurre detrás del maléolo medial."),
                ("El nervio ciático mayor", False, "Se bifurca mucho más proximal en el muslo."),
                ("El nervio obturador", False, "Inerva los aductores del muslo."),
            ]),
            preg(6, "¿Cuál es la técnica de cierre cutáneo de elección en las incisiones del pilón tibial para preservar al máximo la microcirculación del borde dérmico?", [
                ("Sutura colchonero vertical modificada de Allgöwer-Donati sin tensión", True, "Mantiene el flujo capilar en el lado vulnerable evitando necrosis de bordes."),
                ("Grapas metálicas colocadas bajo gran tensión", False, "Aplastan la dermis comprometida y aumentan la necrosis."),
                ("Sutura continua apretada de seda", False, "Estrangula la piel y provoca reacción inflamatoria."),
                ("Dejar la placa metálica expuesta al aire", False, "Conduce a infección segura del implante."),
            ]),
            preg(7, "En la reconstrucción quirúrgica definitiva del plafón tibial, ¿cuál es la secuencia lógica para rearmar los fragmentos articulares?", [
                ("De posterior a anterior: estabilizar primero el fragmento posterior de Volkmann como referencia, desimpactar fragmentos centrales contra el astrágalo y cerrar con Chaput y el maléolo medial", True, "Evita que los fragmentos anteriores bloqueen la vista del plafón posterior."),
                ("Fijar primero la diáfisis anterior y dejar el cartílago posterior sin reducir", False, "Deja escalones posteriores imposibles de corregir después."),
                ("Retirar todos los fragmentos articulares impactados sin sustituirlos", False, "Destruye la superficie articular de carga."),
                ("Comprimir ambos maléolos rompiendo el astrágalo", False, "Improcedente."),
            ]),
            preg(8, "Un paciente diabético con neuropatía severa y tabaquismo intenso presenta un pilón tibial AO 43C3 sumamente conminuto con flictenas extensas y mala piel medial. ¿Qué alternativa a las placas abiertas reduce drásticamente el riesgo de infección profunda?", [
                ("Fijación definitiva con fijador externo circular (Ilizarov/hexápodo) con reducción limitada percutánea de la superficie articular", True, "Evita incisiones extensas y placas voluminosas bajo piel comprometida manteniendo estabilidad tridimensional."),
                ("Doble placa abierta de gran perfil en las primeras 12 horas", False, "Riesgo altísimo de infección y amputación."),
                ("Vendaje elástico simple", False, "Inaceptable."),
                ("Clavo femoral retrógrado", False, "Es un implante del fémur, no del tobillo."),
            ]),
        ],
        "caso": {
            "titulo": "Caída de altura con pilón tibial AO 43C3",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un albañil de 40 años cae de cuatro metros sobre el pie derecho. La radiografía muestra explosión intraarticular del plafón tibial distal (Rüedi-Allgöwer III / AO 43C3) con tobillo severamente hinchado y flictenas nacientes. ¿Qué haces en las primeras 24 horas?",
                    "opciones": [
                        {"t": "Colocar fijador externo en delta manteniendo el tobillo a 90° con clavos tibiales proximales, elevar la pierna y solicitar TC 3D una vez alineado", "fb": "Aplica el protocolo en dos tiempos de Sirkin protegiendo la piel y permitiendo planificar los fragmentos constantes.", "ir": "n1", "ok": True},
                        {"t": "Operar de inmediato con placa medial y lateral por dos incisiones amplias", "fb": "Operar en fase aguda edematosa dispara la dehiscencia y la infección profunda.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "A los doce días el signo de la arruga es positivo y la TC revela colapso en valgo con fragmentos grandes de Volkmann y Chaput e impactación central. ¿Qué estrategia definitiva eliges?",
                    "opciones": [
                        {"t": "Abordaje anterolateral (protegiendo peroneo superficial), reconstruir de posterior a anterior con injerto en defecto subcondral, placa de sostén anterolateral de bajo perfil y cierre Allgöwer-Donati", "fb": "El abordaje anterolateral da excelente cobertura muscular, acceso directo a Chaput y sostén contra el colapso en valgo.", "ir": "fin", "ok": True},
                        {"t": "Cerrar con grapas a tensión sobre la cara medial sin reconstruir la impactación central", "fb": "Genera necrosis cutánea e incongruencia articular dolorosa.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "En pilón tibial, la paciencia en dos tiempos, la lectura tridimensional en TC y el respeto extremo por la piel salvan el tobillo.",
                },
            },
        },
        "guion": {
            "entrada": "El pilón tibial es probablemente la fractura que mejor enseña a un R2 que el hueso nunca se cura si la piel muere. Hoy vamos a dominar el protocolo en dos tiempos de Sirkin, los fragmentos constantes de la tomografía y cómo reconstruir un plafón destrozado sin caer en infección.",
            "puentes": [
                "Empecemos viendo cómo el astrágalo actúa como un martillo axial y cómo ordenar la fractura con Rüedi-Allgöwer y AO 43.",
                "Pasemos al protocolo en dos tiempos de Sirkin y la anatomía exacta del fijador externo en delta.",
                "Leamos la tomografía post-fijador para reconocer a Chaput, Volkmann y el fragmento medial y elegir el abordaje exacto.",
                "Revisemos cómo adaptar hoy los cuatro principios de Rüedi construyendo siempre de atrás hacia adelante.",
                "Cerremos con el manejo honesto de complicaciones, la descarga prolongada y las alternativas de rescate en pilones devastados.",
            ],
            "cierre": "Recuerda la fórmula de supervivencia del pilón tibial: marco en delta en urgencias, TC tras alinear, esperar el signo de la arruga, reconstruir de posterior a anterior respetando puentes de siete centímetros y cerrar con Allgöwer-Donati.",
        },
    }

    # =========================================================================
    # TEMA R2-2.4: Calcáneo y astrágalo complejos
    # =========================================================================
    t4 = {
        "esquema": 1,
        "slug": "r2-inf-calcaneo-astragalo",
        "titulo": "Fracturas complejas de calcáneo y astrágalo",
        "anio": "R2",
        "bloque": 2,
        "numero": 4,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Sanders R et al. Operative treatment in 120 displaced intraarticular calcaneal fractures (CORR)", "anio": 1993, "url": "https://pubmed.ncbi.nlm.nih.gov/8472475/"},
            {"nombre": "Vallier HA et al. Talar neck fractures: results and outcomes (JBJS)", "anio": 2004, "url": "https://pubmed.ncbi.nlm.nih.gov/15292407/"},
        ],
        "ilustracion": "En calcáneo la clasificación de Sanders en TC coronal y el abordaje mínimamente invasivo del seno del tarso han revolucionado el cuidado cutáneo; en astrágalo, el doble abordaje anatómico evita la consolidación viciosa en varo y reduce las secuelas de necrosis.",
        "preguntaInicial": "Un paciente de 38 años sufre fractura intraarticular desplazada de calcáneo Sanders III con Böhler negativo: ¿por qué el abordaje por el seno del tarso está desplazando al abordaje lateral en L extendido?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "En R1 aprendiste a medir el ángulo de Böhler, revisar la columna lumbar y reconocer la irrigación retrógrada del astrágalo. En R2 entras al quirófano del retropié: interpretar la clasificación de Sanders en TC, dominar el abordaje del seno del tarso, reconstruir sin varo el cuello del astrágalo con doble vía y decidir cuándo una artrodesis subtalar primaria es la opción más sabia.",
            "secciones": [
                {
                    "titulo": "Clasificación de Sanders en TC y anatomía del fragmento sustentacular",
                    "rotulos": ["El sustentaculum tali como bloque constante", "Sanders I a IV en el corte coronal más ancho", "Línea de fractura primaria, ángulo de Gissane y ensanchamiento del talón"],
                    "puntos": [
                        "En casi todas las fracturas intraarticulares desplazadas de calcáneo, la fuerza de cizallamiento axial del proceso lateral del astrágalo divide el calcáneo en dos grandes bloques: el fragmento anteromedial (sustentaculum tali), que permanece anclado firmemente al astrágalo por los ligamentos talocalcáneo interóseo y deltoideo ('fragmento constante'), y el fragmento de la tuberosidad posterolateral, que se acorta, se ensancha hacia lateral (atrapando los tendones peroneos bajo el maléolo peroneo) y se desvía en varo.",
                        "La clasificación de Sanders se lee en el corte coronal de TC en el punto más ancho de la carilla subtalar posterior: tipo uno son todas las no desplazadas (<2 mm); tipo dos presenta un solo trazo articular (dos fragmentos: A lateral, B central, C medial); tipo tres presenta dos trazos (tres fragmentos, usualmente con fragmento central deprimido); y tipo cuatro presenta tres o más trazos (cuatro o más fragmentos sumamente conminutos). Sanders correlaciona directamente con el pronóstico funcional.",
                        "Además del ángulo de Böhler (normal veinte a cuarenta grados), mide en la lateral el ángulo crucial de Gissane (normal ciento veinticinco a ciento cuarenta grados, que se agranda o colapsa al hundirse la carilla posterior) y en la axial el ensanchamiento y varo de la tuberosidad.",
                    ],
                    "figura": fig_png("inf-nb3-calcaneo-bohler", "Anatomía lateral del calcáneo con hundimiento de la carilla posterior y pérdida del ángulo de Böhler respecto al contorno fisiológico."),
                },
                {
                    "titulo": "Abordaje del seno del tarso frente a abordaje lateral extendido y artrodesis primaria",
                    "rotulos": ["Arteria calcánea lateral y riesgo de necrosis en la L extensa", "Ventajas comprobadas del abordaje por el seno del tarso", "Cuándo indicar manejo conservador o artrodesis subtalar primaria"],
                    "puntos": [
                        "El clásico abordaje lateral extendido en L permite una visión panorámica del calcáneo y la articulación calcaneocuboidea, pero el vértice de su colgajo de espesor total depende exclusivamente de la arteria calcánea lateral y presenta tasas de dehiscencia y necrosis cutánea de quince a veinticinco por ciento (incluso esperando el signo de la arruga).",
                        "Por ello, el abordaje mínimamente invasivo por el seno del tarso (incisión recta de tres a cinco centímetros desde la punta del peroné hacia la base del cuarto metatarsiano) se ha convertido en el abordaje de primera línea para la mayoría de las fracturas Sanders dos y tres: ofrece visualización directa excelente de la carilla posterior y de la articulación calcaneocuboidea, permite restaurar altura, corregir el varo con un clavo de Schanz en la tuberosidad y fijar con placa dedicada de seno del tarso o tornillos percutáneos, desplomando las complicaciones de herida por debajo de cuatro a cinco por ciento.",
                        "Dos decisiones de criterio R2 evitan cirugías innecesarias o condenadas al fracaso: el ensayo UK Heel demostró que en adultos mayores, fumadores intensos, diabéticos con neuropatía o vasculopatía periférica el manejo conservador ofrece menos complicaciones graves; y en fracturas Sanders tipo cuatro sumamente conminutas con cartílago destruido, la reducción del volumen/altura del talón más artrodesis subtalar primaria en un solo tiempo evita una segunda cirugía previsible por artrosis dolorosa.",
                    ],
                    "figura": fig_svg("r2-inf-retropie-complejo", "Comparación de clasificación de Sanders, abordaje del seno del tarso frente a lateral extendido y principios vasculares en el cuello del astrágalo."),
                    "ejercicio": {
                        "pregunta": "Un paciente de 34 años no fumador presenta fractura de calcáneo Sanders IIB con ángulo de Böhler de 0° y varo de la tuberosidad. ¿Qué abordaje actual ofrece excelente reducción de la carilla posterior con mínima tasa de necrosis cutánea?",
                        "respuesta": "El abordaje mínimamente invasivo del seno del tarso (3–5 cm desde la punta del maléolo peroneo hacia la base del 4.º metatarsiano), que evita vulnerar la arteria calcánea lateral.",
                    },
                },
                {
                    "titulo": "Fracturas complejas del cuello y cuerpo del astrágalo: urgencia y doble abordaje",
                    "rotulos": ["Luxaciones Hawkins II–IV: reducir urgente, fijar definitivo con precisión", "Doble abordaje anteromedial y anterolateral contra el varo", "Fracturas del cuerpo astragalino y osteotomía del maléolo medial"],
                    "puntos": [
                        "En fracturas del cuello del astrágalo con luxación subtalar o tibiotalar (Hawkins dos a cuatro), los estudios modernos (Vallier et al.) aclararon una distinción clave: la reducción de la LUXACIÓN para descomprimir piel, nervio tibial y vasos es una emergencia inmediata, pero la osteosíntesis abierta definitiva NO necesita improvisarse a las tres de la madrugada si la articulación ya está reducida —la tasa de necrosis avascular depende sobre todo del grado de desplazamiento inicial y conminución, y realizar una reducción anatómica impecable al día siguiente por un equipo experto da mejores resultados.",
                        "El error mecánico más frecuente al fijar el cuello del astrágalo por una sola incisión es acortar la columna medial conminuta, generando una consolidación viciosa en VARO del retropié que bloquea la inversión/eversión y sobrecarga el borde lateral del pie. Por eso el estándar de oro es el doble abordaje anteromedial (entre tibial anterior y posterior, respetando el deltoideo y los vasos del canal del tarso bajo el cuello) y anterolateral (entre peroneo tercero y extensor común), verificando la reducción en ambos lados antes de fijar con minipacas o tornillos canulados (evitando tornillos de compresión en la cara conminuta para no colapsar en varo).",
                        "En fracturas desplazadas del cuerpo del astrágalo (posteriores al proceso lateral, comprometiendo simultáneamente las articulaciones tibiotalar y subtalar), frecuentemente se requiere una osteotomía controlada del maléolo medial (perforando previamente los orificios de los tornillos antes de cortar el hueso) para obtener visión directa anatómica.",
                    ],
                    "figura": fig_png("inf-nb3-astragalo-vascular", "Anatomía arterial retrógrada del cuello del astrágalo que obliga a evitar disecciones innecesarias en la cara inferior del cuello y a usar doble vía anatómica."),
                },
                {
                    "titulo": "Lesiones ocultas del retropié: proceso lateral y proceso posterior del astrágalo",
                    "rotulos": ["Fractura del snowboarder y del proceso posterior", "Proyección de Canale para verificar el cuello astragalino"],
                    "puntos": [
                        "Dos fracturas periféricas del astrágalo se disfrazan constantemente de 'esguince lateral o medial de tobillo rebelde' en urgencias: la fractura del proceso lateral del astrágalo ('fractura del snowboarder', producida por dorsiflexión e inversión forzada, que afecta tanto la articulación subtalar como la peroneoastragalina) y la fractura del proceso posterior (tubérculo lateral o fractura de Shepherd frente al os trigonum benigno, y tubérculo medial o fractura de Cedell). Si son desplazadas más de dos milímetros y grandes, requieren fijación con minitornillos (o escisión si son pequeños fragmentos conminutos) para evitar artrosis subtalar crónica.",
                        "Para evaluar correctamente la alineación en varo o valgo del cuello astragalino durante la cirugía y en el seguimiento, utiliza la proyección de Canale y Kelly: pie en equino máximo, pronado quince grados y rayo inclinado setenta y cinco grados hacia cefálico, que despliega de frente toda la longitud del cuello del astrágalo.",
                    ],
                },
                {
                    "titulo": "Complicaciones tardías del retropié y manejo de necrosis avascular del astrágalo",
                    "rotulos": ["Artrosis subtalar y pinzamiento subfibular en calcáneo", "Osteonecrosis astragalina: diferenciar esclerosis de colapso", "Descarga estricta y alternativas de salvamento"],
                    "puntos": [
                        "En el seguimiento del calcáneo, las dos causas principales de dolor crónico son la artrosis subtalar postraumática (dolor al caminar en terreno irregular) y el pinzamiento lateral subfibular de los tendones peroneos por ensanchamiento de la pared lateral del calcáneo (que se trata mediante exostectomía lateral y liberación de peroneos, o artrodesis subtalar con distracción).",
                        "En el astrágalo, observar aumento de densidad (esclerosis) en el cuerpo astragalino a los tres a seis meses confirma osteonecrosis parcial o total, pero NO significa automáticamente fracaso ni obliga a cirugía inmediata: muchos pacientes con esclerosis sin colapso de la cúpula caminan con dolor mínimo mediante descarga protegida o plantilla amortiguada durante el proceso de revascularización lenta (creeping substitution). Solo cuando la cúpula astragalina se colapsa con artrosis severa e incapacitante se procede a artrodesis tibiotalar, tibiotalocalcánea o reemplazo personalizado.",
                        "Tanto en calcáneo como en astrágalo, el manejo postoperatorio combina movilización precoz sin carga de tobillo y subtalar tras cicatrizar la piel con descarga estricta durante diez a doce semanas.",
                    ],
                },
            ],
            "perlas": [
                "Calcáneo Sanders II–III en buen huésped: el abordaje mínimamente invasivo del seno del tarso reduce las complicaciones cutáneas a <5 % con excelente visión de la carilla posterior.",
                "En astrágalo Hawkins II–IV reduce la luxación DE URGENCIA y fija definitivamente por doble abordaje (anteromedial + anterolateral) evitando acortar y colapsar en varo la columna medial.",
                "Usa la proyección de Canale (equino + pronación 15° + rayo 75° cefálico) para comprobar que el cuello del astrágalo no quedó en varo.",
                "Sospecha fractura del proceso lateral del astrágalo ('snowboarder') en todo 'esguince de tobillo' doloroso que no mejora a las dos semanas.",
            ],
        },
        "tarjetas": [
            card(1, "¿Qué bloque óseo del calcáneo permanece casi siempre en posición anatómica anclado al astrágalo?", "El fragmento anteromedial (sustentaculum tali), llamado 'fragmento constante'."),
            card(2, "¿En qué plano de la TC se aplica la clasificación de Sanders para calcáneo?", "En el corte coronal más ancho de la carilla articular subtalar posterior."),
            card(3, "¿Qué diferencia a Sanders II, III y IV?", "II: 1 trazo (2 fragmentos); III: 2 trazos (3 fragmentos); IV: ≥3 trazos (≥4 fragmentos altamente conminutos)."),
            card(4, "¿Qué arteria irriga el vértice del colgajo lateral extendido en L del calcáneo?", "La arteria calcánea lateral (su lesión explica el 15–25 % de dehiscencia en el abordaje extenso)."),
            card(5, "¿Cuál es la principal ventaja del abordaje por el seno del tarso frente al lateral extendido?", "Disminuye las complicaciones de herida por debajo de 5 % manteniendo excelente exposición directa de la carilla posterior."),
            card(6, "¿Cuándo se considera la artrodesis subtalar primaria en fractura aguda de calcáneo?", "En fracturas Sanders tipo IV con destrucción severa e irreconstructible del cartílago subtalar."),
            card(7, "¿Cuál es la deformidad más frecuente y discapacitante al fijar una fractura del cuello del astrágalo por una sola vía?", "Consolidación viciosa en VARO por acortamiento de la columna medial conminuta."),
            card(8, "¿Cómo se previene el varo residual al operar una fractura desplazada del cuello del astrágalo?", "Mediante doble abordaje anteromedial y anterolateral evitando sobrecomprimir la columna medial conminuta (usando placas de puente o tornillos de posición)."),
            card(9, "¿Cómo se obtiene la proyección de Canale y Kelly para evaluar el cuello del astrágalo?", "Pie en equino máximo, pronación de 15° y rayo inclinado 75° hacia cefálico."),
            card(10, "¿Qué fractura del astrágalo se conoce como 'fractura del snowboarder'?", "La fractura del proceso lateral del astrágalo (frecuentemente confundida con un esguince lateral de tobillo)."),
            card(11, "¿Qué es el pinzamiento subfibular tras una fractura de calcáneo?", "Atrapamiento doloroso de los tendones peroneos entre la pared lateral ensanchada del calcáneo y la punta del maléolo peroneo."),
            card(12, "¿La aparición de esclerosis por osteonecrosis en el cuerpo astragalino sin colapso obliga a artrodesis inmediata?", "No; muchos pacientes evolucionan con poco dolor sin colapso y solo requieren artrodesis si aparece colapso sintomático incapacitante."),
        ],
        "preguntas": [
            preg(1, "Un paciente de 36 años no fumador sufre fractura intraarticular de calcáneo Sanders tipo IIB con ángulo de Böhler de 4° y ensanchamiento lateral. ¿Cuál es el abordaje quirúrgico contemporáneo con menor riesgo de necrosis de herida?", [
                ("Abordaje mínimamente invasivo por el seno del tarso", True, "Permite visión directa de la carilla posterior y fijación estable reduciendo la necrosis cutánea de ~20 % a <5 %."),
                ("Abordaje lateral extendido en L el mismo día con edema tenso", False, "Altísima tasa de necrosis del vértice del colgajo dependiente de la arteria calcánea lateral."),
                ("Abordaje medial aislado a través del túnel del tarso", False, "No permite reducir la carilla posterior lateral hundida y arriesga el paquete tibial posterior."),
                ("Incisión plantar directa sobre el talón", False, "Deja cicatriz dolorosa en la superficie de carga."),
            ]),
            preg(2, "¿Cuál es el fragmento anatómico del calcáneo que permanece establemente unido al astrágalo y sirve de referencia para reducir el resto del hueso?", [
                ("El sustentaculum tali (fragmento anteromedial constante)", True, "Sostenido por los potentes ligamentos deltoideo e interóseo talocalcáneo."),
                ("La pared lateral cortical", False, "Suele estallar y desplazarse hacia lateral."),
                ("La tuberosidad posterior", False, "Se acorta y desvía en varo por tracción del tendón de Aquiles."),
                ("El hueso cuboides", False, "Es un hueso separado del mediopié."),
            ]),
            preg(3, "Un varón de 45 años con fractura Sanders IV altamente conminuta del calcáneo presenta múltiples fragmentos diminutos sin cartílago reconstruible en la carilla posterior. ¿Qué opción quirúrgica evita con mayor probabilidad una reoperación previsible por artrosis subtalar incapacitante?", [
                ("Restaurar la altura, anchura y eje del calcáneo combinando artrodesis subtalar primaria en un solo tiempo", True, "En Sanders IV irreconstructible la artrodesis subtalar primaria ofrece mejor recuperación temprana y menos reoperaciones."),
                ("Resecar completamente el calcáneo", False, "Destruye el retropié."),
                ("Colocar un solo tornillo percutáneo sin corregir el varo", False, "Deja retropié ensanchado, en varo y doloroso."),
                ("Artrodesis tibiotalar dejando la subtalar destruida", False, "La articulación dañada es la subtalar, no la tibiotalar."),
            ]),
            preg(4, "Al fijar una fractura del cuello del astrágalo Hawkins tipo II con conminución medial, colocas un tornillo de tracción que comprime fuertemente el lado medial desde una sola incisión. ¿Qué secuela mecánica estás provocando?", [
                ("Consolidación viciosa en VARO del cuello astragalino con pérdida de movilidad subtalar y sobrecarga del borde lateral del pie", True, "Se previene mediante doble abordaje anteromedial y anterolateral manteniendo la longitud medial con minipaca o tornillos de posición."),
                ("Deformidad en valgo extremo", False, "Acortar la columna medial desvía el cuello en varo."),
                ("Aumento del ángulo de Böhler", False, "El ángulo de Böhler pertenece al calcáneo."),
                ("Mejoría de la irrigación retrógrada", False, "El colapso medial no mejora la vascularización."),
            ]),
            preg(5, "Un motociclista llega con fractura-luxación del cuello del astrágalo Hawkins tipo III (cuerpo luxado posteromedialmente tensando la piel). ¿Cuál es la prioridad inmediata frente al tiempo de la fijación definitiva?", [
                ("Reducción cerrada (o abierta si es irreducible) de urgencia inmediata para descomprimir la piel y el paquete tibial posterior; la osteosíntesis definitiva anatómica puede hacerse enseguida o de forma programada temprana por un cirujano experto", True, "Estudios de Vallier mostraron que descomprimir la luxación es la urgencia real, mientras la reducción anatómica perfecta define el resultado."),
                ("Dejar el cuerpo luxado tensando la piel durante cinco días hasta tener sala electiva", False, "Provoca necrosis cutánea y síndrome compartimental/neuropatía tibial."),
                ("Realizar astragalectomía primaria en urgencias", False, "Es un recurso extremo de salvamento séptico, nunca manejo agudo."),
                ("Inmovilizar sin reducir con vendaje elástico", False, "Catastrófico."),
            ]),
            preg(6, "¿Qué proyección radiográfica especial te permite evaluar con claridad la longitud medial y lateral del cuello del astrágalo sin superposición del calcáneo?", [
                ("Proyección de Canale y Kelly (equino máximo, 15° de pronación, rayo 75° cefálico)", True, "Es el estándar intraoperatorio y de seguimiento para descartar varo del cuello astragalino."),
                ("Proyección de Zanca", False, "Corresponde a la articulación acromioclavicular."),
                ("Proyección de Merchant", False, "Evalúa la articulación patelofemoral."),
                ("Proyección de Judet", False, "Evalúa las columnas acetabulares."),
            ]),
            preg(7, "Un joven vuelve a consulta tres semanas después de un 'esguince de tobillo' practicando snowboard con dolor persistente justo anterior e inferior a la punta del maléolo peroneo. La TC muestra un fragmento articular desplazado de 12 mm. ¿Qué fractura se omitió inicialmente?", [
                ("Fractura del proceso lateral del astrágalo ('fractura del snowboarder')", True, "Frecuentemente invisible en AP/lateral inicial; si es grande y desplazada (>2 mm) requiere reducción y fijación interna."),
                ("Fractura de Jones", False, "Se ubica en la base del quinto metatarsiano."),
                ("Fractura de Maisonneuve", False, "Se ubica en el peroné proximal."),
                ("Fractura de Chaput", False, "Se ubica en el reborde tibial anterolateral."),
            ]),
            preg(8, "Un paciente fumador de dos cajetillas diarias con diabetes mal controlada y enfermedad vascular periférica sufre fractura desplazada de calcáneo Sanders II. ¿Qué opción de manejo minimiza el riesgo de complicaciones catastróficas (infección profunda y amputación)?", [
                ("Manejo conservador (control de edema, elevación, movilidad precoz y descarga) con cese estricto de tabaco, reservando cirugía reconstructiva diferida solo si desarrolla secuela sintomática", True, "Tabaquismo intenso, diabetes mal controlada y vasculopatía son contraindicaciones relativas fuertes para cirugía abierta de calcáneo."),
                ("Abordaje lateral extendido en L inmediato", False, "Tasa altísima de necrosis masiva e infección profunda."),
                ("Infiltración intrarticular de esteroides en urgencias", False, "Contraindicado."),
                ("Carga completa inmediata sin muletas", False, "Agrava el dolor y colapso."),
            ]),
        ],
        "caso": {
            "titulo": "Cuello del astrágalo con conminución medial",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un varón de 29 años sufre caída de motocicleta con fractura del cuello del astrágalo Hawkins tipo II (subluxación subtalar) y piel íntegra. Reducen la subluxación en urgencias y la TC muestra conminución en el lado medial del cuello. ¿Qué abordaje planeas para la osteosíntesis definitiva?",
                    "opciones": [
                        {"t": "Doble abordaje anteromedial y anterolateral evitando sobrecomprimir la columna medial conminuta y verificando longitud en vista de Canale", "fb": "El doble abordaje permite controlar ambas caras del cuello y prevenir la consolidación viciosa en varo.", "ir": "n1", "ok": True},
                        {"t": "Un solo abordaje lateral comprimiendo a fondo con un tornillo de esponjosa medial", "fb": "Comprimir una columna medial conminuta acorta el cuello en varo y arruina la marcha.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "A los cinco meses el cuello está completamente consolidado en posición anatómica, el paciente camina casi sin dolor, pero la AP muestra mayor densidad (esclerosis) en el cuerpo astragalino sin hundimiento de la cúpula. ¿Qué conducta corresponde?",
                    "opciones": [
                        {"t": "Observación clínica y radiográfica periódica con calzado amortiguado: esclerosis sin colapso ni dolor incapacitante NO indica artrodesis inmediata", "fb": "Muchos astrágalos esclerosados revascularizan parcialmente sin colapsar y mantienen buena función.", "ir": "fin", "ok": True},
                        {"t": "Artrodesis tibiotalocalcánea urgente aunque no tenga colapso ni dolor", "fb": "Sobretratamiento injustificado.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "La precisión del doble abordaje, la proyección de Canale y el criterio sereno frente a la esclerosis sin colapso definen el manejo experto del astrágalo.",
                },
            },
        },
        "guion": {
            "entrada": "El retropié complejo exige cirugía milimétrica y enorme respeto por la piel y la irrigación. Hoy elevamos a nivel R2 las fracturas de calcáneo y astrágalo: clasificación de Sanders, abordaje del seno del tarso, doble vía en astrágalo y manejo realista de sus secuelas.",
            "puentes": [
                "Empecemos leyendo el calcáneo en cortes coronales de TC con Sanders y entendiendo por qué el sustentaculum tali es nuestra ancla.",
                "Comparemos el abordaje del seno del tarso frente a la vieja L extendida y cuándo elegir artrodesis subtalar primaria.",
                "Pasemos al cuello y cuerpo del astrágalo para dominar la doble vía quirúrgica que previene la deformidad en varo.",
                "Revisemos las dos fracturas ocultas que se disfrazan de esguince rebelde y la proyección de Canale.",
                "Cerremos con las secuelas tardías del retropié y por qué una esclerosis astragalina sin colapso no obliga a operar de inmediato.",
            ],
            "cierre": "Llévate estas cuatro claves del retropié: usa el seno del tarso en calcáneo Sanders dos y tres, evita siempre el varo del cuello astragalino mediante doble abordaje y vista de Canale, respeta las contraindicaciones en fumadores vasculares y no operes una esclerosis astragalina sin colapso sintomático.",
        },
    }

    # =========================================================================
    # TEMA R2-2.5: Lesiones ligamentarias graves de rodilla y pie (Luxación rodilla + Lisfranc/Chopart)
    # =========================================================================
    t5 = {
        "esquema": 1,
        "slug": "r2-inf-ligamentos-rodilla-pie",
        "titulo": "Lesiones ligamentarias graves de rodilla y pie",
        "anio": "R2",
        "bloque": 2,
        "numero": 5,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Schenck RC Jr. Classification of knee dislocations (Oper Tech Sports Med / PMC)", "anio": 2018, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6052908/"},
            {"nombre": "Ly TV, Coetzee JC. Treatment of primarily ligamentous Lisfranc joint injuries: primary arthrodesis vs ORIF (JBJS)", "anio": 2006, "url": "https://pubmed.ncbi.nlm.nih.gov/16510816/"},
        ],
        "ilustracion": "En la luxación multiligamentaria de rodilla prioriza la arteria poplítea antes que los ligamentos y planea reconstrucción temprana ordenada; en el mediopié complejo distingue Lisfranc ligamentario (artrodesis primaria) de fractura-luxación y protege las columnas de Chopart.",
        "preguntaInicial": "Un paciente sufre luxación de rodilla autorreducida con rotura de LCA, LCP y esquina posterolateral (Schenck KD-IIIL) y pulsos inicialmente palpables: ¿qué estudio vascular define tu conducta y en qué orden reconstruyes los ligamentos?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Las luxaciones multiligamentarias de rodilla y las disrupciones complejas del mediopié (Lisfranc y Chopart) tienen algo en común: pueden presentarse con radiografías aparentemente 'alineadas' tras autorreducción espontánea, pero esconden amenazas vasculares y una inestabilidad mecánica capaz de incapacitar permanentemente a un adulto joven.",
            "secciones": [
                {
                    "titulo": "Clasificación de Schenck y evaluación vascular obligatoria en luxación de rodilla",
                    "rotulos": ["KD-I a KD-V: clasificar por los ligamentos rotos", "Signo del hoyuelo medial (luxación irreducible)", "Protocolo estricto de arteria poplítea y nervio peroneo"],
                    "puntos": [
                        "Como hasta cincuenta por ciento de las luxaciones tibiofemorales se reducen espontáneamente antes de urgencias, la clasificación moderna anatómica de Schenck prescinde de la dirección del desplazamiento y clasifica según los ligamentos desgarrados: KD-I lesión de un solo ligamento cruzado más colaterales; KD-II ambos cruzados (LCA + LCP) con colaterales íntegros; KD-IIIM ambos cruzados más complejo medial (LCM); KD-IIIL ambos cruzados más esquina posterolateral (EPL); KD-IV los cuatro complejos (LCA + LCP + LCM + EPL); y KD-V cualquier luxación con fractura periarticular (añadiendo sufijos C si hay lesión arterial y N si hay lesión nerviosa).",
                        "Un hallazgo clínico patognomónico de urgencias es el 'signo del hoyuelo' (dimple sign) en la cara medial de la rodilla en una luxación posterolateral: el cóndilo femoral medial perfora la cápsula medial formando un ojal que atrapa al ligamento colateral medial y hace la luxación IRREDUCIBLE por maniobras cerradas. Intentar forzarla necrosa la piel; exige reducción abierta urgente.",
                        "La lesión de la arteria poplítea ocurre en veinte a treinta por ciento (y el nervio peroneo común se lesiona hasta en cuarenta por ciento en lesiones KD-IIIL). Sigue el algoritmo sin atajos: signos duros de isquemia → quirófano directo con cirugía vascular (ventana <6 horas); signos blandos o pulsos presentes → medir ITB bilateral (<0.9 = angio-TC inmediata; ≥0.9 = hospitalización y reexploración vascular seriada cada 2–4 horas durante 24–48 horas).",
                    ],
                    "figura": fig_svg("r2-inf-rodilla-chopart", "Clasificación anatómica de Schenck, algoritmo vascular del índice tobillo-brazo y toma de decisiones en Lisfranc complejo y articulación de Chopart."),
                },
                {
                    "titulo": "Estrategia quirúrgica en rodilla multiligamentaria y esquina posterolateral",
                    "rotulos": ["Cuándo usar fijador externo puente temporal", "Reparación aguda de esquina posterolateral frente a reconstrucción", "Secuencia de tensado ligamentario y prevención de rigidez"],
                    "puntos": [
                        "Tras descartar lesión vascular, una rodilla que permanece congruente tras reducir se inmoviliza en rodillera bloqueada a veinte a treinta grados de flexión y se realiza resonancia magnética completa para mapear cada ligamento, menisco y tendón poplíteo. El fijador externo puente temporal se reserva para rodillas irreducibles/inestables tras reducción, lesiones vasculares reparadas (protegiendo el injerto venoso), fracturas expuestas o pacientes politraumatizados/obesidad mórbida.",
                        "En lesiones agudas (primeras dos a tres semanas), la reconstrucción anatómica temprana en un solo tiempo de LCA, LCP y esquina posterolateral (usando técnica de LaPrade para restaurar el ligamento colateral lateral, el tendón poplíteo y el ligamento popliteofibular) ofrece resultados muy superiores a la sutura aislada de la esquina posterolateral, que tiene tasas de falla superiores a treinta y cinco por ciento; en cambio, las avulsiones óseas de la cabeza del peroné ('signo arcuato') o del fémur pueden reinsertarse anatómicamente reforzadas con reconstrucción.",
                        "Al tensar múltiples injertos en quirófano sigue siempre una regla biomecánica fija: fija primero el LCP a noventa grados de flexión restaurando el escalón tibial anterior normal (paso clave para no dejar la tibia subluxada hacia atrás), luego fija el LCA cerca de extensión completa y finalmente tensa los complejos colaterales (EPL a treinta grados en ligero valgo y rotación neutra).",
                    ],
                    "figura": fig_png("bases-nb3-artroscopia-rodilla", "Integridad conjunta de los ligamentos cruzados, meniscos y superficies condrales en la reconstrucción de rodilla multiligamentaria."),
                    "ejercicio": {
                        "pregunta": "Durante una reconstrucción simultánea de LCA, LCP y esquina posterolateral en una luxación Schenck KD-IIIL, ¿qué ligamento debes tensar y fijar primero y por qué?",
                        "respuesta": "El ligamento cruzado posterior (LCP) en flexión de 90° restaurando el escalón tibial anterior normal; si fijas primero el LCA con la tibia hundida hacia posterior, bloquearás la rodilla en subluxación posterior crónica.",
                    },
                },
                {
                    "titulo": "Lesiones complejas de Lisfranc: ORIF puente frente a artrodesis primaria",
                    "rotulos": ["Clasificación de Myerson y estabilidad de las tres columnas del pie", "Evidencia del ensayo Ly y Coetzee en lesiones ligamentarias puras", "Reducción anatómica <2 mm y técnica sin dañar cartílago"],
                    "puntos": [
                        "El complejo tarsometatarsiano (Lisfranc) une la columna medial (primero), la columna media rígida (segundo y tercero) y la columna lateral móvil (cuarto y quinto). Myerson clasificó las luxofracturas en tipo A (incongruencia total homolateral), tipo B (incongruencia parcial: B1 medial, B2 lateral) y tipo C (divergente parcial o total). Un principio esencial es que las columnas medial y media son rígidas y admiten fusión si el cartílago está destruido, pero la columna lateral (cuarto y quinto metatarsianos con cuboides) DEBE conservar movilidad y jamás se artrodesa primariamente.",
                        "En fracturas-luxaciones con trazos óseos grandes reparables se prefiere reducción abierta y fijación interna con placas puente dorsales (evitando atravesar y dañar el cartílago articular con tornillos transarticulares) más fijación del tornillo de Lisfranc (primera cuña a base del segundo metatarsiano) o botón-sutura.",
                        "En contraste, el ensayo clínico aleatorizado de Ly y Coetzee demostró que en lesiones de Lisfranc PURAMENTE LIGAMENTARIAS (donde la cicatrización ligamento-ligamento es pobre y evoluciona frecuentemente a artrosis dolorosa) la artrodesis primaria de las articulaciones tarsometatarsianas primera, segunda y tercera (preservando móviles la cuarta y quinta con agujas temporales) produce mejores puntajes funcionales, mayor retorno al nivel previo y muchas menos reoperaciones que la fijación interna sola.",
                    ],
                    "figura": fig_png("inf-nb3-lisfranc", "Anatomía dorsal del complejo de Lisfranc ilustrando la ruptura del ligamento oblicuo, la divergencia lateral y las tres columnas del mediopié."),
                },
                {
                    "titulo": "Lesiones de la articulación de Chopart: navicular y cuboides ('fractura en cascanueces')",
                    "rotulos": ["Qué huesos integran la articulación transversa de Chopart", "Fracturas del navicular (Sangeorzan) y riesgo de necrosis", "Fractura en cascanueces del cuboides y equilibrio de columnas"],
                    "puntos": [
                        "La articulación transversa del tarso o de Chopart comprende dos articulaciones que trabajan acopladas: la astragaloescafoidea (columna medial) y la calcaneocuboidea (columna lateral). Hasta cuarenta por ciento de las subluxaciones y fracturas de Chopart se pierden en la primera consulta si no revisas el arco de Cyma (curva lisa en S en la lateral formada por ambas interlíneas).",
                        "Las fracturas del cuerpo del navicular (clasificación de Sangeorzan tipos uno a tres) amenazan el pilar principal del arco longitudinal medial y presentan alto riesgo de osteonecrosis del tercio central por irrigación precaria. Cualquier desplazamiento mayor de dos milímetros o acortamiento medial exige reducción anatómica abierta y placa puente o tornillos mediales/dorsales.",
                        "La compresión por abducción forzada del antepié aplasta el cuboides entre el calcáneo y los metatarsianos cuarto y quinto ('fractura en cascanueces' o nutcracker fracture). Si el cuboides se acorta más de dos a tres milímetros o pierde congruencia articular, el pie se desvía en abducción y plano doloroso; requiere restauración de la longitud lateral mediante mini-distractor, injerto óseo y placa puente temporal lateral.",
                    ],
                    "figura": fig_png("inf-nb3-astragalo-vascular", "Continuidad biomecánica entre la cabeza del astrágalo, el navicular y el retropié en las lesiones transversas de la articulación de Chopart."),
                },
                {
                    "titulo": "Rehabilitación, complicaciones y criterios de retorno funcional",
                    "rotulos": ["Artrofibrosis frente a laxitud residual en luxación de rodilla", "Descarga, soporte de arco y retiro de implantes en pie"],
                    "puntos": [
                        "Tras reconstruir una rodilla multiligamentaria, el mayor enemigo temprano es la artrofibrosis (rigidez) seguida por la laxitud residual del LCP o la esquina posterolateral. Se inicia pronto extensión completa pasiva (evitando caída posterior de la tibia mediante soporte bajo la pantorrilla), activación isométrica de cuádriceps y flexión progresiva guiada; la recuperación funcional completa toma nueve a doce meses y el retorno a deportes de pivote se individualiza con pruebas de fuerza simétrica.",
                        "En el mediopié (Lisfranc y Chopart), la descarga estricta se mantiene ocho a doce semanas, los clavos temporales de la columna lateral (cuarto y quinto metatarsianos) se retiran a las seis a ocho semanas para recuperar movilidad, las placas puente dorsales suelen retirarse a los cuatro a seis meses para evitar rotura metálica, y el paciente utiliza plantillas rígidas con soporte de arco longitudinal durante al menos seis a doce meses.",
                    ],
                },
            ],
            "perlas": [
                "Luxación de rodilla = urgencia vascular aunque llegue reducida: signos duros → quirófano directo; pulsos presentes → mide ITB (<0.9 = angio-TC, ≥0.9 = vigilancia 24–48 h).",
                "Signo del hoyuelo medial (dimple sign) en luxación posterolateral de rodilla = irreducible por maniobras cerradas → reducción abierta urgente.",
                "En reconstrucción multiligamentaria fija primero el LCP a 90° para restaurar el escalón tibial anterior antes de tensar el LCA.",
                "En Lisfranc puramente ligamentario la artrodesis primaria de columnas 1–3 supera a la ORIF sola; jamás fusiones la columna lateral móvil (4.º–5.º MTT).",
            ],
        },
        "tarjetas": [
            card(1, "¿Qué describe el estadio KD-IIIL de la clasificación de Schenck para luxación de rodilla?", "Ruptura de ambos cruzados (LCA + LCP) más la esquina posterolateral (con alto riesgo de lesión del nervio peroneo común)."),
            card(2, "¿Qué indica el 'signo del hoyuelo' (dimple sign) en la cara medial de una rodilla luxada?", "Atrapamiento de la cápsula medial y el cóndilo femoral en ojal (luxación posterolateral irreducible): requiere reducción abierta urgente."),
            card(3, "¿Cuál es el algoritmo vascular ante una luxación de rodilla sin signos duros de isquemia?", "Medir índice tobillo-brazo (ITB): si <0.9 realizar angio-TC inmediata; si ≥0.9 vigilancia vascular hospitalaria seriada 24–48 horas."),
            card(4, "¿Qué porcentaje aproximado de luxaciones de rodilla se reducen espontáneamente antes de llegar al hospital?", "Hasta 50 %; sospechar siempre ante inestabilidad de dos o más ligamentos mayores."),
            card(5, "¿Qué ligamento debe tensarse y fijarse primero al reconstruir simultáneamente LCA y LCP?", "El LCP en 90° de flexión para restaurar la posición tibial neutra antes de fijar el LCA."),
            card(6, "¿Por qué se prefiere reconstrucción anatómica (LaPrade) sobre reparación aislada en desgarros de la esquina posterolateral?", "Porque la reparación aislada tiene tasas de falla >35 % frente a <10 % con reconstrucción anatómica."),
            card(7, "¿Qué hallazgo principal aportó el ensayo de Ly y Coetzee en lesiones de Lisfranc puramente ligamentarias?", "La artrodesis primaria de las articulaciones 1.ª–3.ª logra mejores puntajes funcionales y menos reoperaciones que la ORIF aislada."),
            card(8, "¿Qué columna del mediopié en una lesión de Lisfranc NUNCA debe artrodesarse primariamente?", "La columna lateral (4.º y 5.º metatarsianos con el cuboides) porque su movilidad esencial absorbe terreno irregular."),
            card(9, "¿Qué ventaja tienen las placas puente dorsales frente a los tornillos transarticulares en ORIF de Lisfranc?", "Evitan perforar y dañar adicionalmente el cartílago articular tarsometatarsiano."),
            card(10, "¿Qué dos articulaciones conforman la articulación transversa de Chopart?", "La articulación astragaloescafoidea (columna medial) y la articulación calcaneocuboidea (columna lateral)."),
            card(11, "¿Qué es la 'fractura en cascanueces' (nutcracker fracture) del pie?", "Fractura por compresión y acortamiento del cuboides causada por abducción forzada del antepié."),
            card(12, "¿Qué referencia radiográfica lateral ayuda a detectar subluxaciones sutiles de Chopart?", "La continuidad suave en forma de S del arco de Cyma (interlíneas astragaloescafoidea y calcaneocuboidea)."),
        ],
        "preguntas": [
            preg(1, "Un motociclista llega con una luxación posterolateral de rodilla y un pliegue profundo en la piel de la cara medial ('signo del hoyuelo'). ¿Cuál es la conducta correcta?", [
                ("No forzar intentos repetidos cerrados; llevar a reducción abierta urgente porque el cóndilo medial está atrapado a través de la cápsula medial", True, "El signo del hoyuelo es patognomónico de luxación posterolateral irreducible; forzarla necrosa la piel."),
                ("Hacer tres intentos vigorosos de tracción cerrada en urgencias", False, "Aumenta el daño cutáneo, capsular y vascular."),
                ("Colocar yeso en la posición luxada y citar en una semana", False, "Catastrófico para la piel y la arteria poplítea."),
                ("Realizar artroscopia diagnóstica con bomba a alta presión", False, "Riesgo grave de síndrome compartimental por extravasación capsular."),
            ]),
            preg(2, "Un jugador de futbol americano sufre luxación de rodilla que se reduce en el campo. En urgencias tiene rodilla groseramente inestable en LCA, LCP y esquina posterolateral (KD-IIIL), pulsos pedios palpables simétricos e ITB de 0.82 en la pierna lesionada. ¿Cuál es el siguiente paso obligatorio?", [
                ("Solicitar angiotomografía (angio-TC) urgente por ITB menor de 0.9 y notificar a cirugía vascular", True, "Un ITB <0.9 tiene altísima sensibilidad para desgarro intimal oculto de la arteria poplítea incluso con pulsos palpables."),
                ("Dar de alta con rodillera y resonancia ambulatoria en dos semanas porque tiene pulso", False, "Un desgarro intimal puede trombosar en horas y costar la pierna."),
                ("Iniciar anticoagulación plena sin estudiar la arteria", False, "Improcedente sin diagnóstico vascular."),
                ("Operar el LCA de inmediato esa noche sin estudio vascular", False, "Pone en riesgo la extremidad si existe lesión arterial oculta."),
            ]),
            preg(3, "En un paciente con luxación de rodilla KD-IIIL (ambos cruzados + esquina posterolateral), ¿qué nervio tiene una tasa de lesión de hasta 30–40 % y debe documentarse siempre antes y después de reducir?", [
                ("El nervio peroneo común (explorar dorsiflexión de tobillo y primer dedo y sensibilidad dorsal del pie)", True, "Se elonga al abrirse el compartimento lateral en varo y posterior."),
                ("El nervio femoral en el triángulo de Scarpa", False, "No es el nervio típicamente lesionado en luxación de rodilla."),
                ("El nervio obturador", False, "Inerva aductores en el muslo medial."),
                ("El nervio safeno únicamente", False, "Rama puramente sensitiva medial con mucho menor impacto funcional."),
            ]),
            preg(4, "Según la evidencia clínica del ensayo aleatorizado de Ly y Coetzee, ¿qué tratamiento quirúrgico ofrece mejores resultados y menos reoperaciones en una lesión de Lisfranc PURAMENTE LIGAMENTARIA desplazada?", [
                ("Artrodesis primaria de las columnas medial y media (1.ª, 2.ª y 3.ª tarsometatarsianas) preservando móvil la columna lateral (4.ª y 5.ª)", True, "Las roturas puramente ligamentarias cicatrizan mal y evolucionan frecuentemente a artrosis dolorosa tras ORIF aislada."),
                ("Artrodesis completa de las cinco articulaciones tarsometatarsianas incluida la 4.ª y 5.ª", False, "Fusionar la columna lateral móvil produce sobrecarga dolorosa y fracturas por estrés."),
                ("Manejo con vendaje elástico y carga inmediata", False, "Conduce a pie plano abducido doloroso."),
                ("Fijación únicamente del quinto metatarsiano", False, "No estabiliza el complejo medial de Lisfranc."),
            ]),
            preg(5, "Un paciente sufre un traumatismo por abducción forzada del antepié con dolor lateral intenso en mediopié. La TC muestra fractura conminuta del cuboides con acortamiento de 5 mm de la columna lateral ('fractura en cascanueces'). ¿Cuál es el objetivo quirúrgico principal?", [
                ("Restaurar la longitud exacta de la columna lateral y la congruencia calcaneocuboidea mediante distracción, injerto óseo y placa puente lateral", True, "El acortamiento del cuboides desvía el antepié en abducción y colapsa el arco longitudinal."),
                ("Resecar el cuboides completamente", False, "Provoca abducción severa e inestabilidad crónica del mediopié."),
                ("Artrodesar el tobillo", False, "No guarda relación."),
                ("Tratar con sandalia blanda y trote precoz", False, "Deja deformidad permanente."),
            ]),
            preg(6, "Al reconstruir en un tiempo una luxación de rodilla con rotura completa de LCA, LCP y esquina posterolateral, ¿por qué se prefiere reconstrucción anatómica con injertos de la esquina posterolateral frente a sutura directa aislada?", [
                ("Porque la reparación primaria aislada de la esquina posterolateral tiene tasas de falla superiores al 35 %, mientras la reconstrucción anatómica (LaPrade) logra estabilidad mucho más duradera", True, "Los tejidos desgarrados en sustancia cicatrizan con laxitud; la reconstrucción anatómica restaura LCL, poplíteo y popliteofibular."),
                ("Porque nunca se puede reconstruir el LCA si se repara el LCL", False, "El motivo es la alta tasa de fracaso mecánico de la sutura directa aislada."),
                ("Porque la reconstrucción anatómica elimina el riesgo de lesión arterial", False, "La evaluación arterial es previa e independiente."),
                ("Porque no requiere túneles óseos", False, "Al contrario, utiliza túneles anatómicos precisos en fémur, tibia y peroné."),
            ]),
            preg(7, "¿Qué dos articulaciones conforman la articulación transversa de Chopart y qué referencia lateral alerta de su subluxación?", [
                ("Astragaloescafoidea y calcaneocuboidea; la interrupción del arco de Cyma en la radiografía lateral", True, "Revisar el arco de Cyma evita pasar por alto hasta 40 % de lesiones sutiles de Chopart."),
                ("Tibiotalar y subtalar; el ángulo de Böhler", False, "Corresponden al tobillo y retropié."),
                ("Primera a quinta tarsometatarsianas; el fleck sign", False, "Corresponden a la articulación de Lisfranc."),
                ("Metatarsofalángica del hallux e interfalángica", False, "Corresponden al antepié."),
            ]),
            preg(8, "Tras realizar fijación interna con placas puente dorsales y agujas temporales en la 4.ª y 5.ª articulaciones por una fractura-luxación de Lisfranc, ¿cuándo se retiran habitualmente las agujas de la columna lateral?", [
                ("A las 6 a 8 semanas para recuperar la movilidad esencial de la columna lateral antes de autorizar carga completa", True, "La columna lateral debe movilizarse pronto tras estabilizarse las columnas medial y media."),
                ("A las 48 horas de la cirugía", False, "Demasiado pronto; perdería la reducción."),
                ("Se dejan de por vida atravesando la articulación", False, "Se rompen y producen dolor y rigidez en la columna móvil."),
                ("A los dos años", False, "Innecesario y dañino para el cartílago."),
            ]),
        ],
        "caso": {
            "titulo": "Rodilla inestable tras accidente vehicular con placa 'normal'",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un varón de 26 años llega tras atropellamiento con rodilla muy edematosa. La radiografía muestra la rodilla aparentemente reducida sin fracturas, pero al explorarla notas bostezo severo en varo a 0° y 30°, cajón posterior marcado y Lachman positivo. ¿Cuál es tu diagnóstico y acción prioritaria?",
                    "opciones": [
                        {"t": "Luxación de rodilla autorreducida (Schenck KD-IIIL); realizar evaluación vascular inmediata con ITB (angio-TC si <0.9 o vigilancia seriada 24–48 h si ≥0.9) y explorar nervio peroneo común", "fb": "Hasta 50 % de las luxaciones de rodilla se autorreducen; el riesgo poplíteo es idéntico al de una luxación franca.", "ir": "n1", "ok": True},
                        {"t": "Esguince de rodilla simple; dar alta con rodillera y cita ambulatoria en tres semanas", "fb": "Omitir una lesión oculta de arteria poplítea puede llevar a isquemia y amputación.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "La angio-TC descarta lesión arterial y la RM confirma rotura completa de LCA, LCP y esquina posterolateral. ¿Cuál es la estrategia quirúrgica más efectiva?",
                    "opciones": [
                        {"t": "Reconstrucción anatómica temprana (2–3 semanas) de LCP, LCA y esquina posterolateral (LaPrade), tensando primero el LCP a 90° antes del LCA", "fb": "Evita la alta tasa de falla de las suturas aisladas de EPL y restaura el escalón tibial neutro.", "ir": "fin", "ok": True},
                        {"t": "Fijar primero el LCA sin reconstruir el LCP ni la esquina posterolateral", "fb": "Un LCA aislado fracasa rápidamente si no se estabilizan el LCP y la esquina posterolateral.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Sospechar luxación autorreducida, blindar el protocolo vascular y reconstruir ordenadamente desde el LCP y la esquina posterolateral salvan la extremidad y la función.",
                },
            },
        },
        "guion": {
            "entrada": "Cerramos el bloque de trauma complejo de miembro inferior con dos lesiones que engañan en las radiografías iniciales porque a menudo se autorreducen: la luxación multiligamentaria de rodilla y las disrupciones complejas de Lisfranc y Chopart.",
            "puentes": [
                "Empecemos por la luxación de rodilla: clasificación de Schenck, signo del hoyuelo irreducible y algoritmo vascular sin atajos.",
                "Pasemos a la estrategia quirúrgica de la rodilla multiligamentaria, la esquina posterolateral y el orden exacto de tensado.",
                "Bajemos al mediopié para separar cuándo elegir placas puente y cuándo artrodesis primaria en Lisfranc complejo.",
                "Revisemos ahora la articulación de Chopart, el arco de Cyma, el navicular y la fractura en cascanueces del cuboides.",
                "Cerremos con los tiempos de descarga, retiro de agujas laterales y metas realistas de rehabilitación.",
            ],
            "cierre": "Recuerda cuatro reflejos de alto nivel: ante inestabilidad de dos ligamentos en rodilla sospecha luxación autorreducida y mide el ITB, tensa siempre el LCP antes que el LCA, artrodesa las columnas uno a tres en Lisfranc puramente ligamentario y nunca fusiones la columna lateral móvil.",
        },
    }

    lessons = [t1, t2, t3, t4, t5]
    save_r2_block(2, lessons)
    return lessons


if __name__ == "__main__":
    build_r2_b2()
