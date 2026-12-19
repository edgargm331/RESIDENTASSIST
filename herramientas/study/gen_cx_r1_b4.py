"""Generador de Cirugía General R1 Bloque 4: Pared Abdominal y Hernias (Nivel R1).
Produce apps/study/galeria/cx-r1-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r1-b4-svg-anatomia-inguinal",
        "Anatomía quirúrgica de la pared abdominal e ingle",
        "Capas anterolaterales · Conducto inguinal · Triángulo de Hesselbach · Orificio de Fruchaud",
        [
            ("Capas y Arcuata", "Arriba de Douglas: vaina completa · Abajo: solo anterior", "La línea arcuata (de Douglas) queda 3–5 cm bajo el ombligo. Debajo de ella solo fascia transversalis y peritoneo cubren la cara posterior del recto."),
            ("Conducto Inguinal", "4 paredes · Anillo profundo lateral a vasos epigástricos", "Contenido: cordón espermático (hombre) o ligamento redondo (mujer), rama genital del genitofemoral y nervio ilioinguinal. Paso de hernias indirectas."),
            ("Hesselbach", "Medial: borde del recto · Lateral: epigástricos · Inferior: lig. inguinal", "Zona débil de la fascia transversalis donde protuyen las hernias inguinales directas (mediales en EHS). Respetar la vejiga en protrusiones grandes."),
            ("Fruchaud y Espacios", "Orificio miopectíneo único: indirectas, directas y femorales", "Delimitado por arco del transverso, recto, ligamento de Cooper e iliopsoas. Espacios de Retzius (central) y Bogros (lateral) alojan mallas preperitoneales."),
        ],
        nota="La clave en hernia inguinal abierta es preservar los 3 nervios (ilioinguinal, iliohipogástrico, rama genital) y distinguir los vasos epigástricos inferiores.",
    )
    write_clinical_svg(
        "cx-r1-b4-svg-hernia-inguinal",
        "Hernia inguinal y femoral: clasificación y técnica",
        "Clasificación Nyhus / EHS · Lichtenstein paso a paso · Estrangulación · Prevención de inguinodinia",
        [
            ("Nyhus y EHS", "EHS: L (lateral/indirecta) · M (medial/directa) · F (femoral) + 1/2/3", "Nyhus integra tipo y pared posterior: I indirecta anillo normal, II anillo dilatado, IIIa directa, IIIb indirecta grande/pantalón, IIIc femoral, IV recurrente."),
            ("Lichtenstein", "Malla plana macroporosa 7.5×15 cm sobre pared posterior", "Solapar 1.5–2 cm medial sobre tubérculo púbico, fijar borde inferior al ligamento inguinal y cruzar colas laterales rodeando el cordón sin estrangularlo."),
            ("Urgencia / Femoral", "Femorales: bajo lig. inguinal, alto riesgo de estrangulación", "Sospechar estrangulación ante dolor intenso, eritema, fiebre, lactato alto o leucocitosis. Prohibida la taxis forzada; revisar vitalidad intestinal siempre."),
            ("Inguinodinia", "Identificar y proteger los 3 nervios · Malla ligera macroporosa", "La inguinodinia (>3 meses) se previene evitando fijación en la espina del pubis (periostio), suturas profundas al ligamento y atrapamiento neural."),
        ],
        nota="En hernias femorales se opera sin espera vigilada; ante perforación intestinal o peritonitis fecal se prefiere reparación tisular sobre malla sintética.",
    )
    write_clinical_svg(
        "cx-r1-b4-svg-hernias-ventrales",
        "Hernias umbilicales, epigástricas y de Spiegel",
        "Criterios EHS/AHS 2020 · Umbral de malla de 1 cm · Spiegel en línea semilunar · Biomateriales",
        [
            ("Umbilical / Epigástrica", "Defecto <=1 cm: sutura no absorbible · >1 cm: malla plana", "En defectos >=1 cm la malla preperitoneal/retromuscular con solapamiento de 2–3 cm reduce recidiva. La epigástrica frecuentemente es grasa preperitoneal."),
            ("Hernia de Spiegel", "Línea semilunar bajo la línea arcuata · Intramural", "Defecto oculto bajo aponeurosis del oblicuo externo; difícil a la palpación. USG o TC confirman diagnóstico. Alto riesgo de encarceración: siempre operar."),
            ("Biomateriales", "Polipropileno macroporoso ligero (>1 mm) para plano extraperitoneal", "Evitar contacto directo de polipropileno simple con intestino (fístulas y adherencias). Mallas recubiertas/compuestas se reservan para contacto visceral."),
            ("Casos Especiales", "Cirrosis con ascitis y embarazo requieren optimización previa", "Controlar ascitis antes de reparar hernia umbilical en cirrótico (riesgo de fuga/peritonitis). En embarazo posponer cirugía electiva hasta posparto."),
        ],
        nota="La guía EHS/AHS 2020 fija el umbral de 1 cm para malla en hernias umbilicales y epigástricas; las de Spiegel se reparan por su riesgo de estrangulación.",
    )
    write_clinical_svg(
        "cx-r1-b4-svg-small-bites",
        "Cierre de pared abdominal y evisceración aguda",
        "Guía EHS/AHS 2022 · Técnica small bites · Relación SL:WL >=4:1 · Manejo de dehiscencia",
        [
            ("Riesgo y Prevención", "IMC alto, tabaquismo, esteroides, desnutrición, ISQ y urgencia", "La hernia incisional ocurre en 10–20 % de laparotomías medias; suspender tabaco 4 semanas antes, controlar glucosa y profilaxis antibiótica previenen falla."),
            ("Small Bites (STITCH)", "Puntos de 5 mm del borde × 5 mm entre pasos · Solo aponeurosis", "Usar monofilamento lentamente absorbible (PDS 2-0 o polibuteéster) con aguja pequeña en sutura continua, evitando músculo y grasa subcutánea."),
            ("Relación SL:WL >=4:1", "Medir hilo gastado frente a longitud de la herida (ej. 80 cm / 20 cm)", "Una proporción menor a 4:1 dispara la tasa de eventración; apretar sin estrangular la aponeurosis para evitar necrosis isquémica del borde facial."),
            ("Dehiscencia Aguda", "Signo del salmón (drenaje serosanguinolento súbito) -> alarma", "Ante evisceración: cubrir asas con compresas húmedas tibias estériles, analgesia, antibiótico, evitar esfuerzo y llevar de urgencia a reexploración."),
        ],
        nota="Small bites con PDS 2-0 continuo y proporción sutura-herida >=4:1 reduce hernia incisional de 21 % a 13 % según el ensayo STITCH.",
    )
    write_clinical_svg(
        "cx-r1-b4-svg-necrotizantes",
        "Infecciones necrotizantes de tejidos blandos",
        "Celulitis vs absceso vs fascitis · Escala LRINEC · Gangrena de Fournier · Desbridamiento radical",
        [
            ("Espectro Clínico", "Celulitis: eritema difuso · Absceso: fluctuación · NSTI: dolor extremo", "La fascitis necrotizante avanza por fascias profundas bajo piel inicialmente sana. Dolor desproporcionado, ampollas hemorrágicas y crepitación son alerta."),
            ("Escala LRINEC", "PCR, leucos, Hb, Na, Cr y glucosa · >=6 sospecha · >=8 alto riesgo", "PCR >=150 mg/L aporta 4 puntos. Un LRINEC bajo NO descarta infección necrotizante si la sospecha clínica es alta; la cirugía jamás espera la TC."),
            ("Gangrena de Fournier", "Fascitis polimicrobiana de periné, genitales y pared abdominal", "Más frecuente en DM2, alcoholismo, inmunosupresión o absceso perianal. Inicia con edema/eritema perineal que progresa a necrosis oscura y choque séptico."),
            ("Tratamiento Radical", "Reanimación + antibiótico amplio + desbridamiento <6–12 h", "Piperacilina-tazobactam o meropenem + vancomicina + clindamicina (efecto antitoxina). Resecar hasta tejido sangrante sano y planear second look en 24–48 h."),
        ],
        nota="En infecciones necrotizantes la mortalidad depende del tiempo al quirófano: desbridamiento radical urgente, clindamicina antitoxina y second look obligatorio.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b4-anatomia-pared-inguinal",
            "numero": 1,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Anatomía quirúrgica de la pared abdominal y región inguinal",
            "subtitulo": "Capas anterolaterales, línea arcuata, conducto inguinal, triángulo de Hesselbach, orificio de Fruchaud y espacios preperitoneales",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Capas de la pared anterolateral, conducto inguinal, triángulo de Hesselbach, orificio miopectíneo de Fruchaud y espacios de Retzius/Bogros",
            "preguntaInicial": "Durante tu primera plastia inguinal abierta en el R1 observas un saco que emerge medial a los vasos epigástricos inferiores y superior al ligamento inguinal: ¿qué espacio anatómico atraviesa y qué estructura venosa profunda debes evitar si desciendes hacia el ligamento de Cooper?",
            "resumen": {
                "intro": "Todo residente de primer año de Cirugía General opera la pared abdominal desde sus primeras guardias: hernioplastias, accesos laparoscópicos y cierres de laparotomía exigen dominar con precisión tridimensional sus planos musculofasciales, referencias vasculares y nervios sensitivos. Conocer la arquitectura del conducto inguinal, el triángulo de Hesselbach, el orificio miopectíneo de Fruchaud y los espacios preperitoneales evita lesiones iatrogénicas, reduce recurrencias tempranas y permite comprender tanto el abordaje anterior abierto como los planos posteriores preperitoneales que usarás progresivamente.",
                "secciones": [
                    {
                        "titulo": "Capas de la pared abdominal anterolateral y línea arcuata",
                        "rotulos": [
                            "Planos de superficie a profundidad",
                            "Vaina de los rectos y línea arcuata",
                            "Línea alba y línea semilunar",
                            "Vascularización superficial y profunda"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-anatomia-inguinal", "Esquema quirúrgico integrado de capas de la pared anterolateral, conducto inguinal, triángulo de Hesselbach y orificio de Fruchaud."),
                        "puntos": [
                            "De superficie a profundidad, la pared abdominal anterolateral integra piel, tejido celular subcutáneo dividido en fascia de Camper (adiposa superficial) y fascia de Scarpa (membranosa profunda que da firmeza al cierre subcutáneo), tres músculos planos laterales —oblicuo externo, oblicuo interno y transverso del abdomen—, fascia transversalis, grasa preperitoneal y peritoneo parietal.",
                            "La vaina de los rectos cambia drásticamente a nivel de la línea arcuata o semicircular de Douglas, situada aproximadamente 3 a 5 cm por debajo del ombligo. Por encima de ella, la aponeurosis del oblicuo interno se divide rodeando anterior y posteriormente al músculo recto; por debajo, las tres aponeurosis pasan exclusivamente por delante y la cara posterior queda protegida únicamente por fascia transversalis y peritoneo.",
                            "La línea alba constituye un rafe fibroso avascular formado por el entrecruzamiento de las aponeurosis bilaterales, ideal para la laparotomía media por su rapidez y escaso sangrado, pero más ancha en el epigastrio. Lateralmente, la línea semilunar de Spiegel marca la transición muscular del transverso a su aponeurosis y constituye el sitio de asiento de las hernias de Spiegel.",
                            "La irrigación principal proviene de dos ejes anastomóticos verticales dentro de la vaina del recto: la arteria epigástrica superior (rama de la torácica interna) y la arteria epigástrica inferior (rama de la iliaca externa), ambas situadas en la cara posterior del músculo recto. Lesionar los vasos epigástricos inferiores al colocar trócares laterales produce hematomas expansivos o hemoperitoneo posoperatorio; por ello se recomienda colocarlos bajo visión directa lateral o medial al trayecto vascular y recordar que el drenaje venoso superficial bajo el ombligo fluye hacia la vena femoral vía epigástrica superficial."
                        ]
                    },
                    {
                        "titulo": "Conducto inguinal: paredes, anillos y contenido en ambos sexos",
                        "rotulos": [
                            "Trayecto y cuatro paredes del conducto",
                            "Anillo inguinal profundo y superficial",
                            "Contenido masculino y femenino",
                            "Tres nervios inguinales de riesgo"
                        ],
                        "puntos": [
                            "El conducto inguinal es un trayecto oblicuo de unos 4 a 5 cm dirigido de lateral-profundo a medial-superficial sobre la mitad medial del ligamento inguinal (de Poupart). Posee cuatro límites clásicos: pared anterior (aponeurosis del oblicuo externo y fibras laterales del interno), pared posterior (fascia transversalis reforzada medialmente por el tendón conjunto o hoz inguinal), techo (arcos del oblicuo interno y transverso) y piso (ligamento inguinal y ligamento lacunar de Gimbernat).",
                            "El anillo inguinal profundo es un orificio ovalado en la fascia transversalis localizado aproximadamente a mitad de camino entre la espina iliaca anterosuperior y el tubérculo púbico, inmediatamente lateral a los vasos epigástricos inferiores. El anillo inguinal superficial es una abertura triangular en la aponeurosis del oblicuo externo situada por encima y medial al tubérculo del pubis.",
                            "En el varón, el conducto contiene el cordón espermático envuelto en tres capas derivadas de la pared (fascia espermática externa, músculo cremáster con fascia cremastérica y fascia espermática interna), albergando conducto deferente, arterias testicular, cremastérica y del deferente, plexo venoso pampiniforme y vasos linfáticos. En la mujer contiene el ligamento redondo uterino, cuyas venas acompañantes sangran si se seccionan sin ligadura.",
                            "Tres nervios sensitivos críticos atraviesan la región: ilioinguinal (discurre anterior al cordón y sale por el anillo superficial hacia raíz del escroto o labios mayores), iliohipogástrico (perfora el oblicuo interno sobre el anillo profundo) y la rama genital del genitofemoral (acompaña al músculo cremáster junto a la vena espermática externa en el borde inferior del cordón). Identificarlos desde el inicio evita lesión y dolor crónico."
                        ]
                    },
                    {
                        "titulo": "Triángulo de Hesselbach y ligamentos clave de la región inguinal",
                        "rotulos": [
                            "Límites anatómicos de Hesselbach",
                            "Hernias directas frente a indirectas",
                            "Ligamento de Cooper y tracto iliopúbico",
                            "Referencia de vasos epigástricos"
                        ],
                        "figura": fig_png("mi-r1-nb3-b1-preop", "Evaluación preoperatoria sistemática de la región inguinal y de la pared abdominal antes de definir el plano quirúrgico."),
                        "puntos": [
                            "El triángulo inguinal de Hesselbach delimita la zona de mayor debilidad medial de la pared posterior. Sus tres bordes son: medialmente el borde lateral de la vaina del músculo recto del abdomen, lateralmente los vasos epigástricos inferiores e inferiormente el ligamento inguinal de Poupart. En este triángulo la fascia transversalis carece de refuerzo muscular aponeurótico suficiente en muchos adultos.",
                            "Esta referencia vascular define con exactitud la clasificación anatómica intraoperatoria: toda hernia que protruye lateral a los vasos epigástricos inferiores entrando por el anillo profundo es una hernia indirecta (lateral), casi siempre asociada a persistencia del proceso vaginal; la que protruye medial a dichos vasos abombando el triángulo de Hesselbach es una hernia directa (medial), secundaria a debilitamiento fascial adquirido.",
                            "Profundamente al ligamento inguinal se hallan dos fijaciones fibrosas esenciales: el tracto iliopúbico (de Thomson), banda aponeurótica de la fascia transversalis que separa el canal inguinal del compartimento femoral en la cara posterior, y el ligamento pectíneo de Cooper, densa condensación perióstica adherida a la rama superior del pubis, fundamental en reparaciones preperitoneales y de hernia femoral.",
                            "Al explorar un saco herniario directo voluminoso que protruye en Hesselbach nunca debe abrirse de forma imprudente hacia su vertiente inferomedial: en esa ubicación puede deslizarse la vejiga urinaria (hernia por deslizamiento), ocasionando una cistotomía inadvertida. Asimismo, en hernias indirectas izquierdas puede deslizarse el colon sigmoides y en las derechas el ciego o apéndice."
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la disección de una hernia inguinal derecha encuentras un saco cuya pared medial es gruesa y se continúa con tejido vesical justo en el suelo del triángulo de Hesselbach. ¿Qué tipo de hernia es y cómo la manejas?",
                            "respuesta": "Se trata de una hernia inguinal directa (medial) por deslizamiento vesical. No debes abrir ni resecar el saco medialmente; se invagina con cuidado hacia el espacio preperitoneal preservando la vejiga y reforzando la pared posterior."
                        }
                    },
                    {
                        "titulo": "Orificio miopectíneo de Fruchaud y conducto femoral",
                        "rotulos": [
                            "Concepto unificador de Fruchaud",
                            "Límites del orificio miopectíneo",
                            "Compartimentos superior e inferior",
                            "Canal femoral y corona mortis"
                        ],
                        "puntos": [
                            "En 1956, Henri Fruchaud demostró que todas las hernias inguinales (directas e indirectas) y las hernias femorales emergen a través de una única ventana osteomusculotendinosa de la pared abdominal inferior denominada orificio miopectíneo. Este concepto explica por qué cualquier prótesis que cubra de forma amplia esta ventana desde el espacio preperitoneal protege simultáneamente los tres sitios herniarios posibles.",
                            "El orificio miopectíneo queda delimitado superiormente por el arco muscular del oblicuo interno y transverso del abdomen, medialmente por el borde lateral del músculo recto del abdomen y su vaina, inferiormente por el ligamento pectíneo de Cooper sobre la rama superior del pubis y lateralmente por el músculo iliopsoas. El ligamento inguinal lo cruza en diagonal dividiéndolo en dos pisos.",
                            "El piso superior (por encima del ligamento inguinal) aloja el paso del cordón espermático o ligamento redondo, siendo sede de las hernias inguinales indirectas y directas. El piso inferior (por debajo del ligamento inguinal) comprende la laguna muscular lateral (nervio femoral y músculo iliopsoas) y la laguna vascular medial (arteria femoral, vena femoral y conducto femoral).",
                            "El conducto femoral ocupa la posición más medial de la vaina femoral y tiene límites rígidos: ligamento inguinal por delante, ligamento de Cooper por detrás, ligamento lacunar de Gimbernat medialmente y vena femoral lateralmente. Su estrechez explica la alta tasa de estrangulación femoral. Sobre el ligamento de Cooper puede cruzar la corona mortis (anastomosis entre vasos obturatrices y epigástricos inferiores/iliacos externos), fuente de hemorragia grave."
                        ]
                    },
                    {
                        "titulo": "Espacios preperitoneales: Retzius, Bogros y planos de disección",
                        "rotulos": [
                            "Anatomía del espacio preperitoneal",
                            "Espacio retropúbico de Retzius",
                            "Espacio retroinguinal lateral de Bogros",
                            "Fascia espermática y lámina urogenital"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-anatomia-inguinal", "Referencia visual de los espacios preperitoneales medial (Retzius) y lateral (Bogros) sobre el orificio miopectíneo de Fruchaud."),
                        "puntos": [
                            "Entre la fascia transversalis por delante y el peritoneo parietal por detrás se extiende el espacio preperitoneal, relleno de tejido areolar y grasa laxa casi avascular. En realidad comprende dos compartimentos continuos —medial y lateral— que se comunican libremente detrás del ligamento de Cooper y alrededor de los vasos epigástricos inferiores, facilitando la colocación de mallas planas amplias sin tensión.",
                            "El espacio de Retzius (retropúbico o prevesical) ocupa la línea media por detrás del pubis y por delante de la vejiga urinaria. Su disección permite exponer la sínfisis púbica, el ligamento de Cooper bilateral y la cara medial de la vena iliaca externa; resulta indispensable asegurar la hemostasia meticulosa de las ramas venosas retropúbicas del plexo venoso de Santorini y de la corona mortis antes de apoyar el borde inferior de una prótesis, evitando hematomas pélvicos compresivos que pueden desplazar el implante.",
                            "El espacio de Bogros es la continuación retroinguinal lateral del plano preperitoneal, extendiéndose lateralmente a los vasos epigástricos inferiores hacia la espina iliaca anterosuperior sobre el músculo psoas e iliaca. Contiene tejido adiposo fácil de disecar de forma roma y aloja el extremo lateral de la malla; aquí discurren los nervios cutáneo femoral lateral y genitofemoral cubiertos por la fascia iliaca.",
                            "Para no lesionar nervios ni vasos durante la disección preperitoneal se respeta la fascia espermática interna y el plano avascular pegado a la cara posterior del músculo transverso. Si se transgrede la fascia iliaca en el piso lateral de Bogros quedan expuestos los nervios a compresión o grapado, originando parestesias en la cara anterolateral del muslo (meralgia parestésica) o neuralgia femoral persistente."
                        ]
                    },
                    {
                        "titulo": "Zonas neurovasculares de peligro y correlación con el abordaje abierto",
                        "rotulos": [
                            "Triángulo de la muerte (vasos iliacos)",
                            "Triángulo del dolor (nervios laterales)",
                            "Doble piso nervioso en región inguinal",
                            "Referencia segura para residente R1"
                        ],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Delimitación del campo estéril inguinal y respeto riguroso de los planos anatómicos para colocación segura de prótesis."),
                        "puntos": [
                            "Desde la vista posterior preperitoneal se describen dos zonas de exclusión para suturas o grapas. El triángulo de la muerte (de Doom) se ubica entre el conducto deferente medialmente y los vasos gonadales lateralmente, con vértice en el anillo profundo: contiene la arteria y vena iliacas externas. Cualquier grapa o punto profundo en esa área puede provocar una hemorragia catastrófica.",
                            "Inmediatamente lateral al triángulo de la muerte y por debajo del tracto iliopúbico se encuentra el triángulo del dolor, limitado medialmente por los vasos gonadales y superiormente por el tracto iliopúbico. Aloja los nervios cutáneo femoral lateral, rama femoral del genitofemoral y nervio femoral. La fijación traumática en este cuadrante explica neuralgias posoperatorias refractarias que muchas veces requieren reexploración.",
                            "Durante la cirugía abierta que realiza el R1 también existe un mapa de riesgo nervioso anterior: el nervio ilioinguinal y la rama genital corren junto al cordón y pueden atraparse al cerrar la aponeurosis del oblicuo externo o ligar el cremáster; el iliohipogástrico puede incluirse al suturar la malla sobre el oblicuo interno; y en el tubérculo púbico nunca se debe atravesar el periostio para evitar osteítis dolorosa.",
                            "Como regla práctica de orientación anatómica en sala de operaciones: superior a la línea arcuata hay vaina posterior completa; en la ingle, lateral a los vasos epigástricos inferiores es hernia indirecta y medial es directa; bajo el ligamento inguinal y medial a la vena femoral es hernia femoral; y frente a dudas sobre un nervio lesionado o atrapado, una neurectomía pragmática limpia es preferible a dejarlo estrangulado en una sutura."
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una disección preperitoneal observas una anastomosis arterial gruesa que desciende sobre la rama superior del pubis y el ligamento de Cooper. ¿Cómo se llama esta variante y por qué importa?",
                            "respuesta": "Se denomina corona mortis (anastomosis entre arteria/vena obturatriz e iliaca externa o epigástrica inferior). Si se desgarra durante la disección o fijación al Cooper puede producir un sangrado pélvico grave y retracción vascular."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Referencias anatómicas esenciales de la pared abdominal e ingle",
                    "columnas": ["Estructura", "Límites / ubicación clave", "Relevancia quirúrgica R1"],
                    "filas": [
                        ["Línea arcuata (Douglas)", "3–5 cm por debajo del ombligo", "Debajo no hay vaina posterior; solo fascia transversalis y peritoneo"],
                        ["Triángulo de Hesselbach", "Recto medial, epigástricos lateral, lig. inguinal abajo", "Sitio de hernias inguinales directas (mediales); riesgo vesical"],
                        ["Orificio de Fruchaud", "Arco del transverso, recto, lig. Cooper e iliopsoas", "Ventana única de hernias indirectas, directas y femorales"],
                        ["Conducto femoral", "Lig. inguinal, Cooper, lacunar medial, vena femoral lateral", "Canal estrecho; máxima tasa de estrangulación herniaria"],
                        ["Espacios Retzius / Bogros", "Preperitoneal medial (prevesical) y lateral (retroinguinal)", "Plano avascular para mallas preperitoneales amplias"],
                        ["Triángulo muerte / dolor", "Deferente-gonadales / gonadales-tracto iliopúbico", "Zonas prohibidas para grapas o suturas profundas"]
                    ]
                },
                "banderas_rojas": [
                    "Confundir la vejiga urinaria con un saco herniario directo en la vertiente inferomedial del triángulo de Hesselbach y abrirla accidentalmente.",
                    "Colocar suturas o fijaciones en el periostio del tubérculo púbico (produce pubalgia crónica incapacitante).",
                    "Disecar profundamente sobre el ligamento de Cooper sin descartar la presencia de una corona mortis vascular.",
                    "Fijar prótesis o suturas debajo del tracto iliopúbico lateralmente (zona del triángulo del dolor y vasos iliacos)."
                ],
                "perlas": [
                    "Los vasos epigástricos inferiores constituyen la brújula definitiva en quirófano: lateral es hernia indirecta y medial es hernia directa.",
                    "Por debajo de la línea arcuata de Douglas toda la fuerza estructural de la pared depende de la vaina anterior de los rectos.",
                    "El orificio miopectíneo de Fruchaud unifica el origen de las hernias indirectas, directas y femorales en una sola ventana anatómica.",
                    "En mujeres en edad fértil o con hernia inguinal se debe inspeccionar siempre el espacio femoral para no pasar por alto una hernia femoral oculta.",
                    "Preservar el tejido conectivo sobre la fascia iliaca en el espacio de Bogros protege los nervios cutáneo femoral lateral y genitofemoral.",
                    "El punto de referencia clásico del anillo inguinal profundo en la piel es aproximadamente 1 a 2 cm por encima del punto medio entre la espina iliaca anterosuperior y el tubérculo del pubis."
                ]
            },
            "guion": {
                "entrada": "Bienvenidos al bloque cuatro de Cirugía General R1: Pared Abdominal y Hernias. Iniciamos con los cimientos que te darán seguridad desde tu primera hernioplastia: la anatomía quirúrgica real de la pared anterolateral, el conducto inguinal, el triángulo de Hesselbach, el orificio de Fruchaud y los espacios preperitoneales.",
                "puentes": [
                    "Comencemos recorriendo las capas de la pared anterolateral y por qué la línea arcuata de Douglas cambia el cierre abdominal.",
                    "Ahora entremos al conducto inguinal para fijar sus cuatro paredes, los anillos y el contenido exacto junto a los tres nervios de riesgo.",
                    "Definamos la brújula vascular de la ingle: el triángulo de Hesselbach, los vasos epigástricos inferiores y la prevención de lesiones vesicales.",
                    "Subamos un nivel de integración con el concepto unificador de Fruchaud y la anatomía estrecha del conducto femoral y la corona mortis.",
                    "Exploremos los espacios preperitoneales de Retzius y Bogros, planos avasculares que permiten comprender la colocación moderna de mallas.",
                    "Cerraremos con las zonas prohibidas de fijación —triángulo de la muerte y del dolor— y las reglas prácticas para orientarte en cada guardia."
                ],
                "cierre": "Cuando dominas la anatomía de Hesselbach, Fruchaud y los tres nervios inguinales, cada plano quirúrgico deja de intimidar y se vuelve predecible. Úsala como mapa mental antes de cada incisión."
            },
            "tarjetas": [
                card("¿Qué cambia en la vaina de los rectos por debajo de la línea arcuata de Douglas?", "Las tres aponeurosis abdominales laterales pasan exclusivamente por delante del recto; la cara posterior queda cubierta solo por fascia transversalis y peritoneo."),
                card("¿Cuáles son los cuatro límites del conducto inguinal?", "Anterior: oblicuo externo y fibras del interno; posterior: fascia transversalis y tendón conjunto; techo: arcos del oblicuo interno y transverso; piso: ligamento inguinal y lacunar."),
                card("¿Qué estructura vascular diferencia una hernia inguinal indirecta de una directa?", "Los vasos epigástricos inferiores: las hernias indirectas protruyen lateralmente por el anillo profundo y las directas medialmente por el triángulo de Hesselbach."),
                card("¿Cuáles son los tres bordes del triángulo inguinal de Hesselbach?", "Medial: borde lateral del músculo recto; lateral: vasos epigástricos inferiores; inferior: ligamento inguinal de Poupart."),
                card("¿Qué tres nervios sensitivos deben identificarse durante la plastia inguinal abierta?", "El nervio ilioinguinal, el nervio iliohipogástrico y la rama genital del nervio genitofemoral."),
                card("¿Qué tres tipos de hernia comparten salida por el orificio miopectíneo de Fruchaud?", "Las hernias inguinales indirectas, las hernias inguinales directas y las hernias femorales."),
                card("¿Cuál es la localización y riesgo vascular de la corona mortis en la ingle?", "Es una anastomosis arterial o venosa entre los vasos obturatrices y los epigástricos inferiores o iliacos externos que cruza sobre el ligamento de Cooper y puede causar hemorragia grave."),
                card("¿Cuáles son los límites del conducto femoral y por qué se estrangula con frecuencia?", "Ligamento inguinal delante, ligamento de Cooper atrás, ligamento lacunar medial y vena femoral lateral; es un anillo rígido y estrecho con alta tasa de isquemia."),
                card("¿Qué diferencia topográfica existe entre el espacio de Retzius y el espacio de Bogros?", "Retzius es el espacio preperitoneal medial retropúbico (prevesical) y Bogros es su extensión retroinguinal lateral a los vasos epigástricos inferiores sobre el iliopsoas."),
                card("¿Qué estructura anatómica delimita y qué vasos contiene el triángulo de la muerte (Doom)?", "Delimitado medialmente por el conducto deferente y lateralmente por los vasos gonadales; contiene la arteria y vena iliacas externas."),
                card("¿Qué nervios se alojan dentro del triángulo del dolor en la vista posterior inguinal?", "Los nervios cutáneo femoral lateral, rama femoral del genitofemoral y nervio femoral, situados lateralmente a los vasos gonadales y bajo el tracto iliopúbico."),
                card("¿Qué órgano se desliza con mayor frecuencia en una hernia inguinal directa voluminosa?", "La vejiga urinaria en la pared inferomedial del saco herniario dentro del triángulo de Hesselbach.")
            ],
            "preguntas": [
                preg("Durante una laparotomía media por debajo del ombligo, a 5 cm del borde umbilical, ¿qué capas componen la pared posterior del músculo recto del abdomen?",
                     ["Fascia transversalis y peritoneo parietal exclusivamente", "Aponeurosis del oblicuo interno y del transverso", "Aponeurosis del oblicuo externo y fascia de Scarpa", "Tendón conjunto y músculo piramidal"], 0,
                     "Por debajo de la línea arcuata de Douglas (3–5 cm bajo el ombligo), las aponeurosis de los tres músculos planos pasan por delante del recto y solo quedan fascia transversalis y peritoneo por detrás."),
                preg("En la exploración de una región inguinal abierta identificas un saco herniario que emerge medial a los vasos epigástricos inferiores y superior al ligamento inguinal. ¿Cómo se clasifica anatómicamente?",
                     ["Hernia inguinal indirecta (lateral)", "Hernia inguinal directa (medial)", "Hernia femoral", "Hernia de Spiegel"], 1,
                     "El triángulo de Hesselbach queda medial a los vasos epigástricos inferiores y por encima del ligamento inguinal; los defectos en esta zona corresponden a hernias inguinales directas o mediales."),
                preg("Un residente identifica un anillo estrecho localizado inferior al ligamento inguinal, medial a la vena femoral y lateral al ligamento lacunar de Gimbernat. ¿Qué estructura acaba de localizar?",
                     ["Anillo inguinal profundo", "Anillo inguinal superficial", "Anillo/conducto femoral", "Orificio de Spiegel"], 2,
                     "El conducto femoral ocupa la posición más medial de la vaina femoral por debajo del ligamento inguinal, limitado medialmente por el ligamento lacunar y lateralmente por la vena femoral."),
                preg("Durante la disección retropúbica en una hernia complicada se produce un sangrado pulsátil intenso justo sobre la rama superior del pubis cerca del ligamento de Cooper. ¿Qué variante vascular sospechas principalmente?",
                     ["Arteria pudenda interna", "Corona mortis", "Arteria epigástrica superior", "Arteria testicular"], 1,
                     "La corona mortis es una conexión vascular frecuente entre el sistema obturatriz y el sistema epigástrico inferior/iliaco externo que cruza el ligamento de Cooper."),
                preg("¿Cuáles son los límites clásicos del triángulo de la muerte (de Doom) que prohíben la colocación de suturas o grapas en la anatomía inguinal posterior?",
                     ["Medial: conducto deferente; lateral: vasos gonadales", "Medial: recto del abdomen; lateral: epigástricos inferiores", "Superior: ligamento inguinal; inferior: ligamento de Cooper", "Medial: vasos gonadales; superior: tracto iliopúbico"], 0,
                     "El triángulo de la muerte queda entre el conducto deferente (medial) y los vasos gonadales (lateral), albergando los vasos iliacos externos."),
                preg("¿Cuál de los siguientes nervios discurre clásicamente en la cara anterior del cordón espermático, emerge por el anillo inguinal superficial y brinda sensibilidad a la raíz del escroto o labios mayores?",
                     ["Nervio cutáneo femoral lateral", "Nervio ilioinguinal", "Rama femoral del genitofemoral", "Nervio obturador"], 1,
                     "El nervio ilioinguinal acompaña la cara anterior del cordón espermático dentro del conducto inguinal y sale por el anillo superficial."),
                preg("En la clasificación anatómica del espacio preperitoneal, ¿a qué corresponde el espacio de Bogros?",
                     ["Al espacio prevesical medial situado detrás de la sínfisis púbica", "Al compartimento retroinguinal lateral a los vasos epigástricos inferiores entre fascia transversalis y peritoneo", "A la cavidad ubicada entre oblicuo externo e interno", "Al canal osteofibroso de la arteria y vena femorales"], 1,
                     "El espacio de Bogros es la extensión lateral preperitoneal sobre el músculo iliopsoas, continua con el espacio medial retropúbico de Retzius."),
                preg("Una paciente de 60 años presenta un saco herniario inguinal izquierdo que no se reduce fácilmente y cuya pared lateral es muy gruesa. ¿Qué víscera es la más frecuentemente implicada en una hernia indirecta por deslizamiento del lado izquierdo?",
                     ["Ciego y apéndice cecal", "Vejiga urinaria", "Colon sigmoides", "Estómago"], 2,
                     "En las hernias inguinales indirectas por deslizamiento del lado izquierdo la víscera retroperitoneal/extraperitoneal más implicada es el colon sigmoides; en el derecho es el ciego y en las directas la vejiga.")
            ],
            "caso": {
                "titulo": "Primera hernioplastia inguinal abierta del R1: navegación anatómica segura",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Asistes en la reparación abierta de una hernia inguinal derecha voluminosa en un hombre de 62 años. Al incidir la aponeurosis del oblicuo externo observas un cordón brillante cruzando anterior al cordón espermático hacia el anillo superficial, además de una prominencia medial a los vasos epigástricos inferiores. ¿Cuál es tu primer paso anatómico correcto?",
                        "opciones": [
                            {"t": "Identificar y referir con cuidado el nervio ilioinguinal, además de buscar los nervios iliohipogástrico y rama genital, y reconocer el abombamiento como hernia directa en el triángulo de Hesselbach", "ok": True, "ir": "n2", "fb": "Excelente técnica anatómica: proteges los tres nervios antes de disecar y clasificas correctamente el defecto medial a los vasos epigástricos."},
                            {"t": "Seccionar sistemáticamente el nervio visible con electrocauterio para trabajar con más espacio", "ok": False, "ir": "n1", "fb": "Error técnico: no debe seccionarse de rutina el nervio sin indicación clara; la lesión térmica aumenta dolor neuropático e hipoestesia."},
                            {"t": "Clasificar la prominencia medial a los epigástricos como hernia indirecta y buscar el saco dentro de las fibras del cremáster exclusivamente", "ok": False, "ir": "n1", "fb": "Confusión anatómica: medial a los vasos epigástricos inferiores corresponde al triángulo de Hesselbach (hernia directa), aunque siempre debe descartarse una indirecta concomitante (en pantalón)."}
                        ]
                    },
                    "n2": {
                        "texto": "Mientras separas el saco directo en la porción inferomedial del triángulo de Hesselbach notas una pared gruesa, musculosa y vascularizada sin plano claro de separación. El cirujano adjunto te pregunta qué debes hacer con esa porción del saco.",
                        "opciones": [
                            {"t": "Sospechar deslizamiento vesical, evitar abrir o resecar esa pared medial e invaginar el saco completo suavemente hacia el espacio preperitoneal", "ok": True, "ir": "n3", "fb": "Decisión segura: evitas una cistotomía iatrogénica reconociendo una hernia directa por deslizamiento."},
                            {"t": "Abrir longitudinalmente la pared gruesa con tijera para resecar el exceso de saco hasta el cuello", "ok": False, "ir": "n2", "fb": "Peligroso: abrir la cara inferomedial de un saco directo engrosado conlleva alto riesgo de lesión vesical."},
                            {"t": "Aplicar pinza de Kelly y sutura transfixiante profunda hacia el periostio púbico", "ok": False, "ir": "n2", "fb": "Riesgo grave de lesionar la vejiga y provocar osteítis púbica dolorosa."}
                        ]
                    },
                    "n3": {
                        "texto": "Ya reducido el saco directo, procedes a revisar la región profunda antes de fijar la prótesis sobre la pared posterior. ¿Qué dos reglas anatómicas finales garantizan evitar hemorragia pélvica y pubalgia posoperatoria?",
                        "opciones": [
                            {"t": "Revisar integridad del orificio femoral bajo el ligamento inguinal (atento a variante corona mortis si se expone Cooper) y fijar la malla sobre tejido aponeurótico que cubre el tubérculo púbico sin perforar el periostio", "ok": True, "ir": "fin", "fb": "Integración quirúrgica impecable: previenes hernias femorales olvidadas, hemorragia de corona mortis y osteítis del pubis."},
                            {"t": "Colocar dos puntos profundos penetrando el hueso del tubérculo púbico y avanzar hacia el espacio retropúbico a ciegas", "ok": False, "ir": "n3", "fb": "Práctica proscrita: el periostio púbico genera dolor crónico incapacitante y la disección ciega retropúbica puede desgarrar vasos iliacos o corona mortis."},
                            {"t": "Dar puntos profundos en el borde lateral bajo el tracto iliopúbico para asegurar mayor fijación", "ok": False, "ir": "n3", "fb": "Bajo el tracto iliopúbico lateral se ubica el triángulo del dolor con los nervios cutáneo femoral lateral y femoral."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Integraste la orientación del triángulo de Hesselbach, la protección de los tres nervios inguinales, el reconocimiento del deslizamiento vesical y la fijación segura fuera del periostio púbico."
                    }
                }
            },
            "guias": [
                {"nombre": "HerniaSurge Group — Update of the international HerniaSurge guidelines for groin hernia management", "anio": 2023, "url": "https://doi.org/10.1093/bjsopen/zrad080"},
                {"nombre": "HerniaSurge Group — International guidelines for groin hernia management (Hernia)", "anio": 2018, "url": "https://doi.org/10.1007/s10029-017-1668-x"},
                {"nombre": "European Hernia Society — Classification of groin hernias (Miserez et al., Hernia)", "anio": 2007, "url": "https://doi.org/10.1007/s10029-007-0198-3"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b4-hernia-inguinal-femoral",
            "numero": 2,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Hernia inguinal y femoral",
            "subtitulo": "Clasificación Nyhus/EHS, técnica abierta sin tensión de Lichtenstein, manejo urgente de hernia estrangulada y prevención de inguinodinia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación Nyhus y EHS, reparación de Lichtenstein sin tensión, algoritmo de hernia estrangulada/femoral y prevención de inguinodinia",
            "preguntaInicial": "Acude a urgencias una mujer de 68 años con dolor inguinal derecho intenso, vómito biliar y aumento de volumen irreductible bajo el ligamento inguinal de 10 horas de evolución: ¿por qué no debes intentar taxis forzada y qué vía quirúrgica y criterios definen el uso o exclusión de malla?",
            "resumen": {
                "intro": "La reparación de la hernia inguinal es una de las intervenciones más practicadas por el cirujano general en el mundo, con más de 20 millones de procedimientos anuales. Las guías internacionales HerniaSurge 2018 y su actualización 2023 establecen recomendaciones sólidas para clasificar cada defecto (Nyhus/EHS), ejecutar de forma reproducible la técnica abierta sin tensión de Lichtenstein, reconocer con prontitud una hernia femoral o estrangulada y prevenir la inguinodinia crónica, la complicación que más afecta la calidad de vida posoperatoria.",
                "secciones": [
                    {
                        "titulo": "Epidemiología, diagnóstico clínico y clasificaciones Nyhus / EHS",
                        "rotulos": [
                            "Presentación inguinal vs femoral",
                            "Espera vigilada en varones asintomáticos",
                            "Clasificación clásica de Nyhus",
                            "Clasificación EHS (L, M, F y tamaño)"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-hernia-inguinal", "Algoritmo de clasificación Nyhus/EHS, técnica abierta sin tensión de Lichtenstein, hernia estrangulada y prevención de inguinodinia."),
                        "puntos": [
                            "La hernia inguinal indirecta es la más frecuente en ambos sexos, con claro predominio masculino; la hernia femoral representa menos del 5 % de todas las hernias inguinocrurales, pero es mucho más común en mujeres adultas y presenta un riesgo acumulado de estrangulación de hasta 30–40 % al año. Toda masa crural dolorosa o irreductible por debajo del ligamento inguinal es una hernia femoral hasta demostrar lo contrario.",
                            "El diagnóstico es clínico en la gran mayoría de los casos mediante exploración de pie y en decúbito con maniobra de Valsalva. El ultrasonido dinámico se reserva para dudas diagnósticas, pacientes obesos o dolor inguinal oculto. Según HerniaSurge, en varones adultos con hernia inguinal mínimamente sintomática puede considerarse espera vigilada tras informar que cerca de dos tercios requerirán cirugía en años posteriores; en mujeres y en toda hernia femoral la espera vigilada está contraindicada.",
                            "La clasificación de Nyhus integra tipo anatómico y competencia de la pared posterior: Tipo I (indirecta con anillo profundo normal), Tipo II (indirecta con anillo dilatado pero pared posterior íntegra), Tipo IIIa (directa por debilidad de Hesselbach), Tipo IIIb (indirecta grande que destruye el piso o hernia en pantalón/deslizamiento), Tipo IIIc (hernia femoral) y Tipo IV (hernia recurrente: IVa directa, IVb indirecta, IVc femoral, IVd combinada).",
                            "La clasificación EHS (European Hernia Society) resulta la más práctica para estandarizar registros: añade P (primaria) o R (recurrente), el sitio anatómico L (lateral/indirecta), M (medial/directa) o F (femoral) y el diámetro del orificio en dedos (1: <=1.5 cm, 2: 1.5–3 cm, 3: >3 cm). Por ejemplo, una hernia inguinal indirecta primaria de 2.5 cm se consigna como P L2."
                        ]
                    },
                    {
                        "titulo": "Selección de técnica quirúrgica según las guías HerniaSurge 2018/2023",
                        "rotulos": [
                            "Malla como estándar en el adulto",
                            "Cuándo elegir Lichtenstein vs laparoendoscópica",
                            "Reparación tisular sin malla (Shouldice)",
                            "Manejo especial en mujeres y bilaterales"
                        ],
                        "puntos": [
                            "Para la hernia inguinal sintomática en adultos, HerniaSurge recomienda fuertemente la reparación con malla protésica por reducir significativamente la recurrencia frente a las plastias con sutura tisular. Las técnicas laparoendoscópicas (TAPP/TEP) y la técnica abierta de Lichtenstein alcanzan tasas comparables de recurrencia (<2–4 %) cuando son ejecutadas por cirujanos con entrenamiento adecuado en cada modalidad.",
                            "La técnica abierta de Lichtenstein es el procedimiento fundamental que todo R1 debe dominar: resulta idónea bajo anestesia local o regional en pacientes con alto riesgo anestésico, hernias inguinoescrotales gigantes, cirugías pélvicas previas extensas o ausencia de equipo laparoscópico. Las técnicas TEP/TAPP ofrecen menor dolor agudo y recuperación más rápida, destacando en hernias bilaterales y recidivas tras abordaje anterior. En hernias electivas limpias con bajo riesgo en entornos de baja infección, HerniaSurge señala que la profilaxis antibiótica no es obligatoria de rutina, pero sí se administra en ambientes de mayor riesgo o comorbilidad.",
                            "Las reparaciones puramente tisulares (sin malla) mantienen un lugar definido cuando existe contaminación severa (peritonitis fecal, perforación intestinal) o rechazo explícito del paciente a prótesis sintéticas. Entre ellas, la técnica de Shouldice (sutura continua en cuatro planos de la fascia transversalis) ofrece los mejores resultados de recurrencia (<3 %) en manos entrenadas, superando a Bassini y McVay en hernias inguinales electivas.",
                            "En mujeres con hernia inguinocrural, HerniaSurge prefiere el abordaje laparoendoscópico preperitoneal porque permite explorar directamente y cubrir el orificio femoral con la misma prótesis, evitando pasar por alto una hernia femoral oculta responsable de pseudorecidivas. Si en la mujer se realiza abordaje abierto, debe abrirse sistemáticamente la fascia transversalis para descartar patología femoral concomitante."
                        ]
                    },
                    {
                        "titulo": "Técnica abierta sin tensión de Lichtenstein paso a paso",
                        "rotulos": [
                            "Incisión, apertura e identificación neural",
                            "Tratamiento del saco indirecto y directo",
                            "Configuración y solapamiento de la malla",
                            "Fijación sin tensión y cierre por planos"
                        ],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Preparación estéril y colocación precisa de prótesis plana macroporosa respetando solapamientos medial y lateral en Lichtenstein."),
                        "puntos": [
                            "Tras incisión inguinal oblicua de 5–7 cm paralela al ligamento inguinal se abre la aponeurosis del oblicuo externo respetando el nervio ilioinguinal. Se moviliza el cordón espermático en bloque a nivel del tubérculo púbico, preservando el iliohipogástrico sobre el oblicuo interno y la rama genital del genitofemoral pegada al cremáster junto a la vena espermática externa.",
                            "El saco indirecto se diseca en la cara anteromedial del cordón hasta su cuello en el anillo profundo, identificando los vasos epigástricos y comprobando ausencia de contenido antes de ligarlo o simplemente invaginarlo al espacio preperitoneal (invaginar suele producir menos dolor posoperatorio que ligar y resecar). Los sacos directos se invaginan mediante sutura absorbible tipo jareta o imbricación laxa que aplane la pared posterior.",
                            "Se recorta una malla plana sintética macroporosa de polipropileno ligero (habitualmente 7.5 × 15 cm) redondeando su extremo medial. El solapamiento es crucial para evitar recidivas: debe cubrir 1.5–2 cm medial al tubérculo púbico, 2–3 cm por encima sobre el tendón conjunto/oblicuo interno y al menos 5 cm lateral al anillo profundo, formando dos colas (2/3 superior y 1/3 inferior) que rodean el cordón.",
                            "Se fija el borde inferior al borde libre del ligamento inguinal con sutura continua de polipropileno o PDS 2-0 (sin atravesar el ligamento ni tocar los vasos femorales) evitando siempre clavar la aguja en el periostio púbico. El borde superior se fija con puntos sueltos laxos al músculo oblicuo interno o su aponeurosis evitando atrapar el nervio iliohipogástrico. Las colas se cruzan por detrás del cordón sin estrangularlo (debe pasar holgadamente la punta del índice)."
                        ],
                        "ejercicio": {
                            "pregunta": "¿Cuál es la causa técnica más frecuente de recurrencia temprana tras una reparación abierta de Lichtenstein?",
                            "respuesta": "Insuficiente solapamiento medial de la malla sobre el tubérculo púbico (<1.5–2 cm) o un cruce inadecuado de las colas laterales que deja abierto el anillo inguinal profundo."
                        }
                    },
                    {
                        "titulo": "Hernia incarcelada, estrangulada y reparación de urgencia",
                        "rotulos": [
                            "Diferencia encarcelada vs estrangulada",
                            "Prohibición de taxis en isquemia",
                            "Evaluación intestinal y grado CDC",
                            "Decisión sobre malla en campo contaminado"
                        ],
                        "figura": fig_png("mi-r1-nb3-b1-preop", "Estratificación de riesgo en urgencias ante hernia inguinal o femoral encarcelada/estrangulada antes del control quirúrgico."),
                        "puntos": [
                            "Una hernia encarcelada es irreductible pero mantiene perfusión visceral conservada; una hernia estrangulada cursa con compromiso vascular progresivo que conduce a edema, trombosis venosa, isquemia arterial, necrosis y perforación intestinal. Signos de estrangulación son dolor intenso continuo, eritema o cambio de coloración cutánea, fiebre, taquicardia, leucocitosis con desviación izquierda, elevación de lactato sérico y datos de obstrucción intestinal.",
                            "En una hernia encarcelada temprana (<4–6 horas) sin signos de isquemia, peritonitis ni sepsis puede intentarse una reducción manual suave (taxis) bajo analgesia y posición de Trendelenburg. La taxis está estrictamente contraindicada ante sospecha de estrangulación o duración prolongada por riesgo de perforar un asa necrótica o provocar reducción en masa (el asa estrangulada regresa dentro del abdomen aún atrapada por el anillo del saco).",
                            "En quirófano debe abrirse cuidadosamente el saco y evaluar la viabilidad de la víscera ANTES de soltarla hacia la cavidad abdominal (o localizarla de inmediato por laparotomía si resbaló). Si el asa está violácea se libera el anillo constrictor, se cubre con compresas tibias durante 5–10 minutos y se evalúa recuperación del color rosado, brillo seroso, pulso mesentérico y peristalsis; si persiste necrosis o perforación se realiza resección y anastomosis.",
                            "De acuerdo con la guía WSES 2017 de hernias complicadas, en campos limpios (CDC clase I) o limpios-contaminados (CDC clase II, resección intestinal sin derrame macroscópico ni peritonitis) puede implantarse malla sintética macroporosa de polipropileno con bajo riesgo de infección. En campos contaminados o sucios con peritonitis fecal o absceso (CDC III–IV) se evita malla sintética permanente y se opta por reparación tisular primaria (ej. McVay/Shouldice) o prótesis biológica/biosintética según estabilidad."
                        ]
                    },
                    {
                        "titulo": "Hernia femoral: manejo urgente y vías de abordaje",
                        "rotulos": [
                            "Presentación clínica bajo ligamento inguinal",
                            "Riesgo alto de obstrucción y Richter",
                            "Abordajes abierto infrainguinal vs preperitoneal",
                            "Cierre del defecto (McVay o tapón/malla)"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-hernia-inguinal", "Integración visual de las opciones de reparación femoral abierta, preperitoneal y manejo de isquemia intestinal."),
                        "puntos": [
                            "La hernia femoral protruye por debajo del ligamento inguinal y lateral al tubérculo púbico, frecuentemente como una tumefacción pequeña y firme en el triángulo de Scarpa. En mujeres obesas puede pasar inadvertida hasta debutar con vómito y distensión abdominal por obstrucción de intestino delgado; siempre explora ambos pliegues crurales ante cualquier cuadro oclusivo sin cirugías previas.",
                            "Una variante particularmente engañosa es la hernia de Richter, en la que solo se estrangula el borde antimesentérico de una asa intestinal dentro del estrecho anillo femoral. El paciente puede continuar canalizando gases y evacuando parcialmente mientras ese segmento progresa hacia gangrena y perforación, retrasando peligrosamente el diagnóstico si el clínico confía solo en la ausencia de oclusión completa.",
                            "Por su alta probabilidad de estrangulación, toda hernia femoral diagnosticada tiene indicación quirúrgica electiva o urgente sin espera vigilada. En urgencia con sospecha de intestino comprometido es preferible el abordaje preperitoneal (Nyhus/Stoppa o laparoscópico) o suprainguinal porque permite liberar con seguridad el anillo, evaluar ampliamente el intestino y resecar sin dificultad si resulta necesario.",
                            "En hernias femorales no complicadas reparadas por vía abierta anterior se realiza reparación de McVay (sutura del tendón conjunto al ligamento de Cooper con incisión de descarga en la vaina del recto para disminuir tensión), o bien colocación de prótesis plana/cilíndrica en el plano preperitoneal cubriendo todo el orificio femoral sin comprimir la vena femoral adyacente. Al concluir cualquier plastia femoral o inguinal compleja debe verificarse la integridad de la hemostasia y el paso libre del cordón espermático."
                        ]
                    },
                    {
                        "titulo": "Prevención y abordaje inicial de la inguinodinia crónica",
                        "rotulos": [
                            "Definición y frecuencia posoperatoria",
                            "Causas nociceptivas vs neuropáticas",
                            "Seis medidas intraoperatorias preventivas",
                            "Escalamiento diagnóstico y terapéutico"
                        ],
                        "puntos": [
                            "La inguinodinia crónica (dolor inguinal persistente moderado a grave durante más de 3 meses tras la cirugía que interfiere con actividades cotidianas) afecta entre 5 % y 12 % de los pacientes y representa el principal parámetro moderno de calidad en hernioplastia. Supera ampliamente a la recidiva como causa de insatisfacción posoperatoria y litigios quirúrgicos en cirugía de pared.",
                            "Se distinguen dos patrones fisiopatológicos: dolor nociceptivo (sordo, relacionado con fibrosis densa alrededor de una malla pesada, arrugamiento tipo 'meshoma' o sutura en el periostio púbico) y dolor neuropático (ardoroso, punzante, alodinia o descarga eléctrica en la distribución del ilioinguinal, iliohipogástrico o genitofemoral por sección parcial, atrapamiento en sutura o compresión térmica).",
                            "Las medidas preventivas en sala de operaciones incluyen: identificar y proteger los tres nervios, evitar el uso de mallas pesadas microporosas (preferir macroporosas ligeras), no colocar suturas en el periostio del pubis, emplear fijación atraumática o sutura mínima sin tensión (pegamento de fibrina cuando aplique), evitar la resección innecesaria del cremáster y no dejar mallas dobladas o enrolladas.",
                            "Ante un paciente con dolor crónico mayor a 3 meses se descarta primero recidiva oculta, hematoma o meshoma mediante exploración dirigida y ultrasonido o resonancia magnética. El tratamiento inicial es multidisciplinario durante al menos 3–6 meses con AINE, neuromoduladores (gabapentina o pregabalina), fisioterapia y bloqueos nerviosos diagnósticos-terapéuticos guiados por ultrasonido antes de considerar neurectomía o retiro de malla en un centro experto."
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente masculino de 45 años desarrolla dolor tipo quemante que irradia hacia la raíz del escroto 4 meses después de una plastia de Lichtenstein, sin bulto palpable y con alodinia al roce. ¿Qué nervio está más probablemente implicado y cuál es el primer paso?",
                            "respuesta": "Se trata probablemente de inguinodinia neuropática por atrapamiento o irritación del nervio ilioinguinal (o rama genital del genitofemoral). Primero se descarta recidiva o meshoma por ultrasonido y se inicia manejo conservador con neuromoduladores y bloqueo guiado por USG antes de reoperar."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de hernia inguinal y femoral (R1)",
                    "columnas": ["Aspecto", "Criterio / referencia", "Conducta recomendada"],
                    "filas": [
                        ["EHS / Nyhus", "L (indirecta), M (directa), F (femoral) + 1/2/3", "Registrar siempre tipo anatómico, primaria/recurrente y tamaño"],
                        ["Espera vigilada", "Solo varón adulto mínimamente sintomático", "Contraindicada en mujeres y en toda hernia femoral"],
                        ["Lichtenstein", "Malla macroporosa ligera 7.5×15 cm", "Solapar 1.5–2 cm pubis, 2–3 cm arriba y 5 cm lateral"],
                        ["Urgencia estrangulada", "Dolor intenso, eritema, fiebre, lactato alto", "Cero taxis forzada; evaluar viabilidad intestinal antes de reducir"],
                        ["Uso de malla urgente", "CDC I–II vs CDC III–IV (peritonitis fecal)", "Malla posible en CDC I–II; tisular en CDC III–IV contaminado"],
                        ["Inguinodinia (>3 m)", "Neuropática vs nociceptiva / meshoma", "Prevención neural; manejo con USG, neuromoduladores y bloqueo"]
                    ]
                },
                "banderas_rojas": [
                    "Intentar reducción manual forzada (taxis) en una hernia con signos de estrangulación, eritema, peritonitis o más de 6 horas de evolución dolorosa intensa.",
                    "Permitir espera vigilada en una hernia femoral o en una mujer con hernia inguinocrural sintomática.",
                    "Liberar un asa incarcerada hacia la cavidad abdominal sin haber inspeccionado antes su coloración, brillo seroso y vitalidad.",
                    "Colocar malla sintética permanente en presencia de peritonitis fecal o absceso grave dentro del saco herniario."
                ],
                "perlas": [
                    "La hernia femoral es menos frecuente pero tiene la mayor tasa de estrangulación: toda masa dolorosa bajo el ligamento inguinal es urgencia quirúrgica.",
                    "En una hernia de Richter se estrangula solo el borde antimesentérico del intestino, por lo que puede haber gangrena sin oclusión completa.",
                    "Invaginar un saco indirecto pequeño causa menos dolor posoperatorio que resecarlo y ligarlo alto sin necesidad.",
                    "Un solapamiento medial de al menos 1.5 a 2 cm sobre el tubérculo púbico (sin perforar el periostio) es la mejor defensa contra la recidiva en Lichtenstein.",
                    "En hernias estranguladas con resección intestinal limpia-contaminada (CDC II) sin sepsis ni peritonitis, la malla de polipropileno sigue siendo segura según WSES.",
                    "La hernia de Amyand contiene el apéndice cecal dentro de una hernia inguinal derecha; la de Garengeot contiene el apéndice dentro de una hernia femoral."
                ]
            },
            "guion": {
                "entrada": "Pasemos al tema dos: Hernia inguinal y femoral. Aquí traducimos la anatomía que acabamos de dominar a decisiones clínicas reales: clasificar con Nyhus y EHS, ejecutar paso a paso la técnica abierta sin tensión de Lichtenstein, actuar con rapidez en la hernia estrangulada y prevenir la inguinodinia crónica.",
                "puentes": [
                    "Empecemos diferenciando clínicamente la hernia inguinal de la femoral y dominando las clasificaciones de Nyhus y EHS.",
                    "Revisemos ahora qué dice HerniaSurge 2018 y 2023 para elegir entre Lichtenstein, laparoendoscopia y reparaciones tisulares.",
                    "Entremos al quirófano paso a paso con la técnica abierta sin tensión de Lichtenstein y sus solapamientos críticos.",
                    "Abordemos el escenario de guardia más peligroso: la hernia encarcelada y estrangulada, la taxis prohibida y cuándo poner malla.",
                    "Dediquemos un bloque específico a la hernia femoral y a la engañosa hernia de Richter en pacientes obstruidos.",
                    "Cerraremos con el principal indicador moderno de calidad quirúrgica: prevenir y abordar a tiempo la inguinodinia crónica."
                ],
                "cierre": "Un buen residente R1 no solo coloca una malla sin tensión: clasifica bien, nunca retrasa una femoral estrangulada y protege cada nervio para que el paciente vuelva a su vida sin dolor."
            },
            "tarjetas": [
                card("¿Qué representan las siglas L, M y F en la clasificación EHS de hernias inguinocrurales?", "L: lateral (indirecta); M: medial (directa); F: femoral. Se acompañan de P (primaria) o R (recurrente) y el tamaño 1 (<=1.5 cm), 2 (1.5–3 cm) o 3 (>3 cm)."),
                card("¿En qué consiste el tipo IIIc y el tipo IV de la clasificación de Nyhus?", "Tipo IIIc corresponde a la hernia femoral y Tipo IV a las hernias recurrentes (IVa directa, IVb indirecta, IVc femoral y IVd combinada)."),
                card("¿En qué pacientes está estrictamente contraindicada la estrategia de espera vigilada para hernia inguinocrural?", "En todas las hernias femorales y en las hernias sintomáticas; tampoco se recomienda espera vigilada en mujeres por riesgo de hernia femoral oculta."),
                card("¿Cuál es el tamaño y tipo de malla estándar recomendado para la técnica abierta de Lichtenstein?", "Malla plana sintética macroporosa de polipropileno ligero de aproximadamente 7.5 × 15 cm."),
                card("¿Qué solapamientos mínimos debe lograr la malla en Lichtenstein para evitar recidiva?", "1.5–2 cm medial sobre el tubérculo púbico, 2–3 cm superior sobre el oblicuo interno/tendón conjunto y >=5 cm lateral al anillo profundo."),
                card("¿Por qué está prohibida la reducción manual (taxis) ante signos de estrangulación herniaria?", "Por riesgo de perforación visceral, choque séptico o reducción en masa (devolver el asa isquémica al abdomen aún estrangulada por el cuello del saco)."),
                card("¿Cuándo permite la guía WSES 2017 colocar malla sintética en una hernia estrangulada operada de urgencia?", "En campos limpios (CDC I) y limpios-contaminados (CDC II, incluso con resección intestinal sin peritonitis ni derrame macroscópico), evitando malla sintética en campos CDC III–IV."),
                card("¿Qué es la hernia de Richter y por qué retrasa el diagnóstico de estrangulación?", "Atrapamiento exclusivo del borde antimesentérico de una asa intestinal; permite tránsito parcial de gases/heces mientras progresa hacia necrosis y perforación."),
                card("¿Qué maniobra intraoperatoria es obligatoria antes de soltar un asa intestinal encarcelada hacia la cavidad abdominal?", "Evaluar su vitalidad (recuperación de color rosado, brillo seroso, pulso mesentérico y peristalsis tras compresas tibias durante 5–10 minutos) tras liberar el anillo."),
                card("¿Cómo se define cronológicamente la inguinodinia crónica posoperatoria?", "Dolor inguinal moderado a severo que persiste más de 3 meses después de la hernioplastia y limita las actividades habituales."),
                card("¿Qué técnica tisular sin malla tiene la menor tasa de recurrencia cuando no puede colocarse prótesis en cirugía electiva?", "La reparación de Shouldice (reconstrucción en cuatro planos continuos de la fascia transversalis), superior a Bassini y McVay en manos entrenadas."),
                card("¿Por qué debe evitarse la fijación con sutura en el periostio del tubérculo púbico durante Lichtenstein?", "Porque desencadena osteítis púbica y dolor nociceptivo crónico severo; la malla debe anclarse solo al tejido fibroso superficial sobre el pubis.")
            ],
            "preguntas": [
                preg("Un hombre de 54 años presenta una hernia inguinal indirecta primaria cuyo anillo interno admite aproximadamente 2 dedos (2.5 cm). ¿Cómo se registra correctamente según la clasificación EHS?",
                     ["P M2", "P L2", "R L3", "P F1"], 1,
                     "En la clasificación EHS, P indica primaria, L lateral (indirecta) y 2 un orificio entre 1.5 y 3 cm (aproximadamente dos dedos)."),
                preg("Mujer de 66 años acude con dolor intenso, fiebre y vómito por un aumento de volumen eritematoso e irreductible de 14 horas de evolución por debajo del ligamento inguinal derecho. ¿Cuál es la conducta inmediata correcta?",
                     ["Realizar taxis bajo sedación intravenosa en urgencias", "Iniciar antibióticos orales y agendar consulta electiva en 2 semanas", "Reanimación IV, antibiótico amplio y reparación quirúrgica de urgencia descartando compromiso intestinal", "Indicar espera vigilada con faja inguinal"], 2,
                     "Es una probable hernia femoral estrangulada. La taxis está contraindicada y exige reanimación y cirugía urgente inmediata para revisar viabilidad intestinal."),
                preg("Durante una plastia de Lichtenstein en un hombre de 48 años, ¿cuál de los siguientes detalles técnicos reduce específicamente el riesgo de recidiva medial temprana?",
                     ["Recortar la malla justa al borde del tubérculo púbico sin solaparla", "Solapar la malla de 1.5 a 2 cm medial sobre el tubérculo púbico fijándola al tejido fibroso sin perforar el periostio", "Suturar firmemente el cremáster alrededor del cordón", "Dejar las colas laterales sin cruzar alrededor del anillo profundo"], 1,
                     "El déficit de cobertura medial sobre el pubis es la causa más común de recurrencia tras Lichtenstein; se recomienda solapar 1.5–2 cm sin lesionar el periostio."),
                preg("Un paciente operado de urgencia por hernia inguinal estrangulada presenta un segmento corto de íleon necrótico sin perforación ni contaminación fecal evidente; se realiza resección y anastomosis primaria limpia (CDC II) en un paciente hemodinámicamente estable. Según las guías WSES 2017, ¿qué opción de reparación es adecuada?",
                     ["Está prohibido colocar cualquier tipo de malla en presencia de resección intestinal", "Puede colocarse malla sintética macroporosa de polipropileno con seguridad relativa o valorar reparación según criterio quirúrgico", "Dejar el abdomen abierto siempre durante 72 horas", "Cerrar únicamente la piel sin reparar el defecto herniario"], 1,
                     "WSES 2017 respalda que en campos limpios-contaminados (CDC II) sin sepsis ni derrame fecal la colocación de malla sintética macroporosa es segura y reduce recurrencias."),
                preg("¿En qué situación clínica se prefiere el abordaje laparoendoscópico preperitoneal (TAPP/TEP) frente al abierto de Lichtenstein según HerniaSurge 2023?",
                     ["Hernia bilateral o recidiva tras abordaje anterior, y en mujeres por exploración simultánea del orificio femoral", "Pacientes inestables con peritonitis fecal", "Solo en varones ancianos bajo anestesia local", "Hernia inguinoescrotal gigante con pérdida de dominio"], 0,
                     "HerniaSurge favorece TAPP/TEP en hernias bilaterales, recidivas de plastia anterior y en mujeres para cubrir sistemáticamente el espacio femoral."),
                preg("Un paciente de 70 años con hernia crural derecha evacua pequeñas cantidades líquidas y no presenta distensión masiva, pero refiere dolor abdominal progresivo y fiebre de 38.4 °C. En cirugía se descubre necrosis limitada al borde antimesentérico del íleon atrapado en el anillo femoral. ¿Qué variante presentó?",
                     ["Hernia de Littre", "Hernia de Amyand", "Hernia de Richter", "Hernia de Garengeot"], 2,
                     "La hernia de Richter atrapa únicamente el borde antimesentérico del intestino; puede permitir tránsito parcial y aun así evolucionar a gangrena y perforación."),
                preg("Un paciente acude 5 meses después de una hernioplastia de Lichtenstein refiriendo ardor eléctrico intermitente que irradia hacia la cara interna del muslo y escroto, sin masa reducible ni cambios con Valsalva. ¿Cuál es el manejo inicial más apropiado?",
                     ["Reoperar al día siguiente para retirar la malla sin estudios", "Descartar recidiva oculta/meshoma con ultrasonido e iniciar neuromoduladores, fisioterapia y eventual bloqueo diagnóstico guiado", "Indicar antibiótico IV durante 14 días", "Aplicar faja compresiva permanente"], 1,
                     "En inguinodinia crónica (>3 meses) primero se descartan causas anatómicas con imagen y se agota manejo conservador/intervencionista antes de reintervenir."),
                preg("¿Qué estructura forma el límite medial del anillo femoral que con frecuencia debe incidirse cuidadosamente (atento a corona mortis) para liberar una hernia femoral estrangulada?",
                     ["Vena femoral", "Ligamento lacunar (de Gimbernat)", "Tracto iliopúbico lateral", "Aponeurosis del oblicuo externo"], 1,
                     "El ligamento lacunar de Gimbernat forma el borde medial del anillo femoral; incidirlo medialmente amplía el orificio protegiendo la vena femoral lateral.")
            ],
            "caso": {
                "titulo": "Urgencia nocturna: masa dolorosa bajo el ligamento inguinal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 02:00 h llega una mujer de 71 años con 12 horas de dolor inguinal derecho intenso, náusea y dos vómitos biliares. FC 108 lpm, TA 112/70 mmHg, T 37.9 °C, leucocitos 15,200/µL y lactato 3.1 mmol/L. En la exploración detectas un nódulo tenso, doloroso y con eritema leve justo debajo del ligamento inguinal derecho. ¿Cuál es tu diagnóstico y conducta inmediata?",
                        "opciones": [
                            {"t": "Sospechar hernia femoral estrangulada; iniciar reanimación con cristaloides, SNG si distensión, antibiótico IV y activar quirófano de urgencia sin intentar taxis", "ok": True, "ir": "n2", "fb": "Excelente juicio clínico: reconoces una hernia femoral con signos claros de isquemia (eritema, taquicardia, leucocitosis y lactato elevado) y evitas maniobras peligrosas."},
                            {"t": "Administrar morfina IV y aplicar compresión firme sostenida durante 10 minutos para intentar reducirla antes de decidir cirugía", "ok": False, "ir": "n1", "fb": "Error crítico: intentar taxis con eritema, fiebre y lactato elevado arriesga perforación visceral y reducción en masa de intestino necrótico."},
                            {"t": "Solicitar resonancia magnética pélvica programada para confirmar si es adenopatía antes de llamar a quirófano", "ok": False, "ir": "n1", "fb": "Retraso peligroso: el diagnóstico es clínico-quirúrgico de urgencia; retrasar el quirófano aumenta dramáticamente la mortalidad por necrosis intestinal."}
                        ]
                    },
                    "n2": {
                        "texto": "En quirófano realizas un abordaje preperitoneal suprainguinal y liberas el cuello del saco femoral (vigilando la vena femoral y posible corona mortis). Encuentras un asa de íleon violácea pero brillante. ¿Cuál es el paso correcto en este instante?",
                        "opciones": [
                            {"t": "Cubrir el asa con compresas tibias húmedas durante 5–10 minutos, comprobar recuperación de color rosado, brillo, pulso y peristalsis antes de devolverla al abdomen", "ok": True, "ir": "n3", "fb": "Conducta exacta: permites diferenciar isquemia reversible de necrosis establecida antes de decidir resección."},
                            {"t": "Introducir de inmediato el asa violácea al abdomen y cerrar la pared rápido para ahorrar tiempo quirúrgico", "ok": False, "ir": "n2", "fb": "Peligroso: devolver un asa no evaluada puede causar perforación posoperatoria y peritonitis letal."},
                            {"t": "Resecar 40 cm de intestino inmediatamente sin dar oportunidad a reperfusión tras liberar el anillo", "ok": False, "ir": "n2", "fb": "Prematuro: muchas asas congestivas recuperan perfusión tras 5–10 minutos de calentamiento y liberación."}
                        ]
                    },
                    "n3": {
                        "texto": "Tras 8 minutos el asa recupera coloración rosada uniforme, brillo seroso y buena peristalsis sin perforación ni líquido purulento (campo CDC I). ¿Cómo concluyes la reparación femoral?",
                        "opciones": [
                            {"t": "Reparar el orificio femoral con malla de polipropileno en plano preperitoneal sin comprimir la vena femoral (o reparación de McVay/sutura segura si se prefiere tisular sin malla)", "ok": True, "ir": "fin", "fb": "Resolución impecable basada en WSES 2017: al no haber contaminación ni necrosis, la prótesis preperitoneal protege todo el orificio miopectíneo con baja recurrencia."},
                            {"t": "Colocar sutura apretada directamente sobre la pared anterior de la vena femoral para cerrar completamente el orificio", "ok": False, "ir": "n3", "fb": "Error técnico grave: puede producir trombosis venosa profunda masiva o desgarro vascular."},
                            {"t": "Dejar abierto el orificio femoral sin reparar y cerrar únicamente la piel", "ok": False, "ir": "n3", "fb": "El riesgo de re-estrangulación inmediata sería altísimo."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Salvaste a la paciente evitando la taxis en isquemia, reevaluaste la viabilidad intestinal con técnica estándar y cerraste un campo limpio protegiendo la vena femoral."
                    }
                }
            },
            "guias": [
                {"nombre": "HerniaSurge Group — Update of the international HerniaSurge guidelines for groin hernia management", "anio": 2023, "url": "https://doi.org/10.1093/bjsopen/zrad080"},
                {"nombre": "WSES — 2017 update of guidelines for emergency repair of complicated abdominal wall hernias", "anio": 2017, "url": "https://doi.org/10.1186/s13017-017-0149-y"},
                {"nombre": "HerniaSurge Group — International guidelines for groin hernia management", "anio": 2018, "url": "https://doi.org/10.1007/s10029-017-1668-x"},
                {"nombre": "European Hernia Society — Classification of groin hernias (Miserez et al.)", "anio": 2007, "url": "https://doi.org/10.1007/s10029-007-0198-3"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b4-hernias-umbilical-spiegel",
            "numero": 3,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Hernias umbilicales, epigástricas y de Spiegel",
            "subtitulo": "Criterios EHS/AHS 2020 de cierre primario frente a malla, hernia de Spiegel oculta y principios de biomateriales protésicos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Criterios de tamaño (umbral 1 cm) para malla en umbilicales/epigástricas, anatomía de Spiegel y selección de biomateriales protésicos",
            "preguntaInicial": "A tu consulta llega un paciente obeso (IMC 34 kg/m²) con hernia umbilical primaria sintomática de 1.8 cm de diámetro: ¿por qué un cierre simple con sutura no absorbible falla con frecuencia y qué plano y biomaterial protésico prefieres según las guías EHS/AHS 2020?",
            "resumen": {
                "intro": "Las hernias ventrales primarias —umbilicales, epigástricas y de Spiegel— representan una proporción muy alta de la consulta diaria y la cirugía ambulatoria del residente de primer año. Aunque suelen percibirse como defectos 'pequeños' y sencillos, su reparación inadecuada produce tasas inaceptables de recurrencia o complicaciones viscerales graves. Las guías conjuntas EHS/AHS 2020 unificaron el umbral de 1 cm para indicar malla en defectos umbilicales y epigástricos, mientras que el conocimiento de los biomateriales protésicos evita adherencias, fístulas y erosiones.",
                "secciones": [
                    {
                        "titulo": "Hernia umbilical del adulto: fisiopatología y clasificación EHS",
                        "rotulos": [
                            "Origen adquirido en el adulto",
                            "Factores predisponentes frecuentes",
                            "Clasificación EHS por diámetro",
                            "Escenarios de urgencia y cirrosis"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-hernias-ventrales", "Criterios EHS/AHS 2020 para hernias umbilicales, epigástricas y de Spiegel junto a principios de selección de mallas protésicas."),
                        "puntos": [
                            "A diferencia de la hernia umbilical pediátrica (congénita y con alta tasa de cierre espontáneo antes de los 4–5 años), más del 90 % de las hernias umbilicales del adulto son adquiridas por debilitamiento gradual del anillo fascial umbilical. El saco herniario adhiere íntimamente a la dermis del ombligo, por lo que su disección cuidadosa resulta clave para evitar necrosis cutánea o infección de sitio quirúrgico.",
                            "Predisponen a su aparición el embarazo repetido, la obesidad visceral, la ascitis crónica, la diálisis peritoneal, la tos crónica y los esfuerzos físicos repetidos. La diástasis de los rectos (separación >2 cm de la línea alba sin defecto aponeurótico verdadero) suele coexistir con hernias umbilicales o epigástricas pequeñas; identificarla evita suturar músculo bajo tensión sobre tejido atenuado.",
                            "La clasificación EHS agrupa las hernias umbilicales y epigástricas primarias según su diámetro transverso máximo en tres categorías prácticas: pequeñas (<2 cm), medianas (2 a 4 cm) y grandes (>4 cm). Esta medición clínica o por imagen (USG/TC en pacientes obesos) determina directamente la decisión entre cierre primario por sutura, malla plana preperitoneal o abordaje mínimamente invasivo.",
                            "Dos grupos exigen atención especial antes de operar electivamente: en el embarazo asintomático se difiere la plastia hasta el posparto (salvo estrangulación), y en el paciente cirrótico con ascitis descompensada la reparación debe acompañarse de control médico estricto de la ascitis (diuréticos, paracentesis o TIPS cuando corresponda) porque la fuga de líquido ascítico dispara el riesgo de infección protésica y peritonitis bacteriana."
                        ]
                    },
                    {
                        "titulo": "Hernias epigástricas y criterios EHS/AHS 2020 (cierre primario vs malla)",
                        "rotulos": [
                            "Anatomía de la hernia epigástrica",
                            "Defecto <=1 cm: sutura no absorbible",
                            "Defecto >1 cm: malla con solapamiento",
                            "Factores que adelantan el uso de malla"
                        ],
                        "puntos": [
                            "Las hernias epigástricas emergen a lo largo de la línea alba entre el apéndice xifoides y el ombligo. Con frecuencia se trata de defectos aponeuróticos pequeños (5–15 mm) por los cuales protruye únicamente grasa preperitoneal estrangulada en un pedículo vascular, produciendo dolor punzante focal desproporcionado al tamaño del bulto. Dado que hasta 20 % son múltiples, debe palparse siempre toda la línea alba superior antes de cerrar.",
                            "De acuerdo con la guía conjunta EHS/AHS 2020 para hernias umbilicales y epigástricas primarias, en defectos menores o iguales a 1 cm (<=1 cm) en pacientes sin factores de alto riesgo se sugiere cierre primario con sutura no absorbible o lentamente absorbible (ej. polipropileno o PDS), evitando soltar excesivamente los planos y asegurando nudos planos sin isquemia del borde fascial. Se debe evertir o resecar cuidadosamente el saco adiposo antes de afrontar ambos bordes aponeuróticos con seguridad.",
                            "En defectos mayores de 1 cm (>1 cm) la guía recomienda fuertemente la colocación de una malla plana sintética macroporosa, preferentemente en el plano preperitoneal o retromuscular (sublay), con un solapamiento circunferencial de al menos 2 cm para defectos de 1–4 cm y de 3 cm para defectos más grandes. Este umbral de 1 cm redujo significativamente la recurrencia frente al cierre con sutura simple (1–3 % frente a 10–14 %).",
                            "Incluso en defectos cercanos a 1 cm debe favorecerse la colocación de malla si el paciente presenta obesidad (IMC >=30 kg/m²), diástasis de rectos marcada, defectos múltiples en la línea alba, tabaquismo activo o trabajo físico pesado. En contraste, durante cirugía contaminada o con asa perforada se evita la malla sintética permanente y se prioriza un cierre primario seguro, o bien se reserva el uso de prótesis biológicas o biosintéticas absorbibles de degradación lenta en centros con experiencia cuando el defecto impide el cierre directo."
                        ]
                    },
                    {
                        "titulo": "Hernia de Spiegel: localización oculta y riesgo de estrangulación",
                        "rotulos": [
                            "Cinturón de Spiegel en línea semilunar",
                            "Presentación intramural engañosa",
                            "Confirmación por USG o tomografía",
                            "Indicación quirúrgica sistemática"
                        ],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Preparación estéril y planeación cuidadosa del plano preperitoneal/retromuscular en hernias ventrales primarias y de Spiegel."),
                        "puntos": [
                            "La hernia de Spiegel representa solo el 1–2 % de todas las hernias abdominales. Surge a través de un defecto en la aponeurosis de Spiegel (porción lateral de la fascia del transverso del abdomen) a lo largo de la línea semilunar, más comúnmente en el denominado 'cinturón de Spiegel': una franja de 6 cm situada inmediatamente por debajo del ombligo, cerca de la línea arcuata de Douglas.",
                            "Su mayor dificultad diagnóstica radica en que el saco herniario atraviesa el transverso y el oblicuo interno pero suele quedar contenido POR DEBAJO de la aponeurosis íntegra del músculo oblicuo externo (hernia intraparietal o interparietal). Por ello no genera un abultamiento superficial nítido y con frecuencia solo se percibe como dolor focal o masa mal definida al contraer el abdomen.",
                            "Ante sospecha clínica de dolor persistente lateral al recto abdominal sin explicación ginecológica o urológica, se solicita ultrasonido de pared con maniobra de Valsalva o tomografía computarizada abdominal. La TC resulta especialmente valiosa en pacientes obesos porque delimita con exactitud el cuello herniario, su relación con la línea semilunar y el contenido visceral o epiploico.",
                            "El anillo aponeurótico de la hernia de Spiegel suele ser rígido y estrecho, por lo que conlleva una tasa estimada de encarceración o estrangulación de hasta 20–25 %. En consecuencia, toda hernia de Spiegel diagnosticada tiene indicación de reparación quirúrgica (preferentemente laparoscópica IPOM/preperitoneal o abierta con malla preperitoneal/retromuscular), sin papel para el manejo conservador prolongado."
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 58 años con IMC de 33 kg/m² refiere dolor punzante recurrente 4 cm inferior y lateral izquierdo al ombligo sin bulto evidente al estar acostada. ¿Qué hernia debes descartar y qué estudio solicitas primero?",
                            "respuesta": "Debes descartar una hernia de Spiegel (hernia interparietal en la línea semilunar bajo la aponeurosis del oblicuo externo). Solicita ultrasonido dinámico de pared abdominal o TC abdominal para confirmar el defecto y programar su reparación."
                        }
                    },
                    {
                        "titulo": "Principios de biomateriales protésicos: porosidad, peso y capas",
                        "rotulos": [
                            "Macroporosidad (>1 mm) y antibiosis tisular",
                            "Mallas ligeras frente a pesadas",
                            "Polipropileno, poliéster y PTFEe",
                            "Mallas compuestas con barrera visceral"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-hernias-ventrales", "Clasificación práctica de biomateriales protésicos según peso, tamaño de poro y contacto visceral permitido."),
                        "puntos": [
                            "El tamaño del poro define la respuesta biológica e infecciosa de una prótesis. Las mallas macroporosas (poro >1 mm, clásicamente >75 µm para entrada de macrófagos y fibroblastos) permiten adecuada angiogénesis, integración fibrocolágena flexible y paso de células inmunes, tolerando mejor la colonización bacteriana que las mallas microporosas donde las bacterias (<1 µm) quedan protegidas del sistema inmune.",
                            "Según densidad (g/m²) se clasifican en mallas ligeras (<40–50 g/m²), de peso medio (50–80 g/m²) y pesadas (>80–90 g/m²). Las mallas macroporosas ligeras y de peso medio producen menos reacción a cuerpo extraño, menor retracción cicatricial ('shrinkage') y menor sensación de rigidez o dolor crónico, manteniendo resistencia biomecánica superior a las presiones fisiológicas de la pared abdominal.",
                            "Los tres polímeros sintéticos clásicos son: polipropileno monofilamento (rígido, hidrofóbico, el más empleado en planos extraperitoneales), poliéster multifilamento (más blando y maleable, pero mayor susceptibilidad teórica a infección crónica si se expone) y politetrafluoroetileno expandido o PTFEe (microporoso, suave y con menor adherencia visceral pero pobre integración tisular y alto riesgo de infección si contamina).",
                            "Principio de seguridad innegociable: una malla simple de polipropileno o poliéster NUNCA debe colocarse en contacto directo con asas intestinales porque desencadena adherencias firmes, erosión visceral y fístulas enterocutáneas catastróficas. Cuando la malla deba ubicarse intraperitonealmente se exigen mallas compuestas o recubiertas con barrera antiadherente absorbible (colágeno, celulosa oxidada, hidrogel)."
                        ]
                    },
                    {
                        "titulo": "Planos anatómicos para colocación de malla en pared ventral",
                        "rotulos": [
                            "Onlay (supraaponeurótico)",
                            "Sublay / retromuscular y preperitoneal",
                            "Inlay (puente, evitar como estándar)",
                            "IPOM (intraperitoneal con barrera)"
                        ],
                        "figura": fig_png("proc-nb3-suturas-donati", "Aproximación sin tensión de los bordes fasciales y cierre tisular ordenado tras posicionar el plano de soporte protésico."),
                        "puntos": [
                            "En el plano onlay (supraaponeurótico) la malla se fija por delante de la vaina anterior de los rectos tras disecar colgajos subcutáneos. Aunque resulta técnicamente rápido, genera mayor disección de grasa, interrupción de perforantes cutáneas y tasas más altas de seroma e infección superficial de sitio quirúrgico (ISQ), además de estar en desventaja biomecánica ante la presión intraabdominal.",
                            "Los planos sublay (retromuscular o preperitoneal) se consideran el estándar de oro abierto. La prótesis queda protegida del subcutáneo por músculo y aponeurosis anterior (reduciendo ISQ) y aislada de las vísceras por la vaina posterior o el peritoneo (reduciendo adherencias). La propia presión intraabdominal empuja la malla contra la pared, aplicando el principio mecánico de la ley de Pascal.",
                            "La técnica inlay (sutura de malla como puente borde a borde del defecto sin cerrar la fascia) produce elevadas tasas de recurrencia y abombamiento (eventración residual); solo se emplea excepcionalmente cuando es imposible aproximar la línea media. En toda plastia ventral convencional se busca cerrar la línea media fascial siempre que no exista tensión excesiva.",
                            "En el plano IPOM (intraperitoneal onlay mesh), usualmente laparoscópico, la malla se fija contra el peritoneo parietal desde la cavidad abdominal. Requiere obligatoriamente prótesis compuesta recubierta con cara visceral antiadherente y cierre idealmente del defecto fascial (IPOM-plus) para restaurar la función mecánica y prevenir abultamiento central ('pseudorecidiva' o bulging)."
                        ]
                    },
                    {
                        "titulo": "Complicaciones posoperatorias tempranas y cuidados del ombligo",
                        "rotulos": [
                            "Seroma posoperatorio y conducta",
                            "Hematoma e infección superficial vs malla",
                            "Preservación de la piel umbilical",
                            "Prevención de recurrencia y egreso"
                        ],
                        "puntos": [
                            "El seroma es la complicación más frecuente tras plastia ventral con malla, especialmente cuando existe disección amplia del saco o plano onlay. Los seromas pequeños y asintomáticos se reabsorben espontáneamente en semanas y solo requieren vigilancia; no deben puncionarse de rutina por riesgo de contaminar la malla. Solo se drenan bajo estricta asepsia si son tensos, dolorosos o comprometen la herida.",
                            "Debe diferenciarse la infección superficial de la herida (eritema y secreción limitada sobre la aponeurosis, tratable con drenaje cutáneo y antibiótico si corresponde) de la infección profunda de la prótesis (fístula persistente, colección sobre la malla, exposición protésica o sepsis). Las mallas macroporosas de polipropileno en ocasiones logran salvarse con drenaje, antibióticos y terapia de presión negativa (TPN); las microporosas suelen exigir explantación.",
                            "Al reparar una hernia umbilical debe realizarse preferentemente una incisión curvilínea infraumbilical o transumbilical discreta, evitando esqueletizar en exceso la dermis del ombligo. La desvascularización de la cicatriz umbilical conduce a necrosis cutánea, exposición de sutura o malla y mal resultado estético; la fijación final de la dermis profunda a la fascia (umbilicoplastia) reconstituye su forma natural. Asimismo, debe realizarse antisepsia minuciosa del fondo del ombligo antes de la incisión porque su flora cutánea residual es una causa frecuente de infección superficial posoperatoria.",
                            "La mayoría de las hernias umbilicales, epigástricas y de Spiegel no complicadas se manejan en cirugía ambulatoria con analgesia multimodal y movilización temprana. Se instruye al paciente evitar esfuerzos intensos de levantamiento pesado (>5–10 kg) durante 3 a 6 semanas según el tamaño del defecto, suspender el tabaco y acudir de urgencia ante fiebre, eritema expansivo, secreción purulenta o dolor abdominal progresivo."
                        ],
                        "ejercicio": {
                            "pregunta": "Diez días después de una plastia umbilical con malla preperitoneal de polipropileno, un paciente afebril presenta una colección blanda de 3 cm, indolora y sin eritema en el sitio quirúrgico. ¿Cuál es la conducta correcta?",
                            "respuesta": "Observación y seguimiento ambulatorio. Es un seroma posoperatorio típico; la punción rutinaria de un seroma asintomático introduce riesgo innecesario de infectar la prótesis subyacente."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Matriz de decisión para hernias ventrales primarias (EHS/AHS 2020)",
                    "columnas": ["Tipo / escenario", "Umbral o característica", "Manejo quirúrgico recomendado"],
                    "filas": [
                        ["Umbilical / Epigástrica <=1 cm", "Sin obesidad severa ni alto riesgo", "Cierre primario con sutura no absorbible o lentamente absorbible"],
                        ["Umbilical / Epigástrica >1 cm", "Mayor recurrencia con sutura sola", "Malla plana macroporosa preperitoneal/retromuscular (+2–3 cm solape)"],
                        ["Hernia de Spiegel", "Línea semilunar bajo oblicuo externo", "Reparación sistemática con malla (laparoscópica o abierta)"],
                        ["Malla extraperitoneal", "Plano retromuscular o preperitoneal", "Polipropileno macroporoso ligero/peso medio (ley de Pascal)"],
                        ["Malla intraperitoneal (IPOM)", "Contacto directo con intestino", "Prótesis compuesta recubierta con barrera antiadherente"],
                        ["Seroma pequeño asintomático", "Sin eritema, calor ni fiebre", "Observación clínica; evitar punción rutinaria"]
                    ]
                },
                "banderas_rojas": [
                    "Colocar una malla simple de polipropileno o poliéster en contacto directo con asas intestinales (alto riesgo de fístula enterocutánea).",
                    "Puncionar de forma rutinaria un seroma pequeño y asintomático sobre una malla protésica recién implantada.",
                    "Reparar electivamente una hernia umbilical en un paciente cirrótico con ascitis a tensión no controlada.",
                    "Descartar una hernia de Spiegel únicamente porque no se palpa un bulto evidente en decúbito."
                ],
                "perlas": [
                    "La guía EHS/AHS 2020 establece el umbral práctico de 1 cm: <=1 cm sutura y >1 cm malla plana en hernias umbilicales y epigástricas.",
                    "Hasta el 20 % de las hernias epigástricas son múltiples: revisa toda la línea alba superior antes de dar por terminado el procedimiento.",
                    "En la hernia de Spiegel la aponeurosis del oblicuo externo suele permanecer intacta por delante, ocultando un defecto rígido de alto riesgo.",
                    "El plano sublay (retromuscular o preperitoneal) protege la malla tanto de la piel como del intestino y aprovecha la ley de Pascal.",
                    "Las mallas macroporosas (>1 mm) integran colágeno flexible y permiten mejor defensa contra la infección que las microporosas como el PTFEe.",
                    "Las hernias umbilicales suelen encarcerar epiplón antes que intestino; en defectos muy pequeños el dolor focal puede imitar enfermedad biliar o péptica."
                ]
            },
            "guion": {
                "entrada": "Avancemos al tema tres: Hernias umbilicales, epigástricas y de Spiegel. En este episodio fijaremos cuándo basta una sutura simple frente a cuándo es obligatoria una malla, cómo reconocer la elusiva hernia de Spiegel y qué principios rigen la elección segura de biomateriales protésicos.",
                "puentes": [
                    "Comencemos por la hernia umbilical del adulto, su clasificación EHS y los cuidados en embarazo y cirrosis con ascitis.",
                    "Ahora apliquemos el umbral exacto de las guías EHS/AHS 2020 en hernias epigástricas y umbilicales: el corte de 1 centímetro.",
                    "Conozcamos una trampa clásica de guardia: la hernia de Spiegel intraparietal en la línea semilunar y por qué siempre se opera.",
                    "Revisemos la ingeniería detrás de las prótesis: porosidad, peso, polímeros clásicos y el peligro de las mallas sin barrera visceral.",
                    "Ubiquemos cada prótesis en su plano correcto: onlay, sublay/preperitoneal, inlay e IPOM.",
                    "Cerraremos con el manejo sensato del seroma posoperatorio, la infección de malla y el cuidado vascular del ombligo."
                ],
                "cierre": "Cuando respetas el umbral de 1 cm, proteges el intestino del polipropileno desnudo y eliges el plano retromuscular o preperitoneal, tus hernioplastias ventrales duran toda la vida."
            },
            "tarjetas": [
                card("¿Qué umbral de tamaño fija la guía EHS/AHS 2020 para indicar malla en hernias umbilicales y epigástricas primarias?", "Defectos <=1 cm pueden cerrarse con sutura primaria; defectos >1 cm deben repararse con malla plana (solapamiento de 2–3 cm)."),
                card("¿Por qué el cirujano debe palpar toda la línea alba supraumbilical al operar una hernia epigástrica?", "Porque hasta el 20 % de las hernias epigástricas son múltiples y pueden quedar defectos vecinos inadvertidos."),
                card("¿Dónde se localiza exactamente la hernia de Spiegel?", "En la aponeurosis de Spiegel (línea semilunar), con mayor frecuencia en el cinturón de Spiegel inferior al ombligo cerca de la línea arcuata."),
                card("¿Por qué la hernia de Spiegel suele ser difícil de palpar en la exploración física?", "Porque el saco suele quedar oculto por debajo de la aponeurosis íntegra del músculo oblicuo externo (hernia interparietal)."),
                card("¿Cuál es la tasa aproximada de estrangulación en la hernia de Spiegel y qué conducta obliga?", "Aproximadamente 20–25 % por su anillo rígido; obliga siempre a reparación quirúrgica sin espera vigilada."),
                card("¿Qué caracteriza a una malla macroporosa y qué ventaja biológica ofrece?", "Poros >1 mm (al menos >75 µm) que permiten ingreso de macrófagos, fibroblastos y angiogénesis, otorgando mayor resistencia a la infección y flexibilidad."),
                card("¿Por qué nunca debe dejarse una malla simple de polipropileno en contacto directo con asas intestinales?", "Porque provoca adherencias densas, erosión parietal y alto riesgo de fístula enterocutánea."),
                card("¿Qué diferencia biomecánica favorece al plano sublay (retromuscular/preperitoneal) sobre el plano onlay?", "Queda aislado tanto de la piel como del intestino y la presión intraabdominal empuja la malla contra la pared reforzando la fijación (ley de Pascal)."),
                card("¿Qué diferencia existe entre una hernia umbilical y una diástasis de los rectos?", "La hernia tiene un anillo o defecto aponeurótico verdadero con riesgo de estrangulación; la diástasis es solo un ensanchamiento atenuado de la línea alba >2 cm sin defecto real."),
                card("¿Qué requisito es indispensable antes de programar una hernioplastia umbilical electiva en un paciente cirrótico?", "Controlar adecuadamente la ascitis (diuréticos/paracentesis) para evitar fuga de líquido, dehiscencia, infección de malla y peritonitis bacteriana."),
                card("¿Por qué no debe puncionarse de rutina un seroma pequeño y asintomático tras colocar una malla ventral?", "Porque tiende a reabsorberse espontáneamente y la punción introduce riesgo de contaminar e infectar la prótesis."),
                card("¿Qué tipo de malla se exige para una reparación intraperitoneal laparoscópica (IPOM)?", "Una malla compuesta o recubierta con una cara antiadherente absorbible orientada hacia las vísceras abdominales.")
            ],
            "preguntas": [
                preg("Un hombre de 49 años con IMC de 28 kg/m² presenta una hernia umbilical primaria sintomática con un defecto confirmado de 1.7 cm de diámetro. Según las guías EHS/AHS 2020, ¿cuál es la reparación recomendada?",
                     ["Cierre primario simple con catgut crómico", "Colocación de malla plana macroporosa en plano preperitoneal o retromuscular con solapamiento de al menos 2 cm", "Observación clínica con faja abdominal", "Colocación de malla de polipropileno desnuda intraperitoneal"], 1,
                     "Para defectos umbilicales y epigástricos >1 cm, EHS/AHS 2020 recomienda malla plana en plano extraperitoneal con >=2 cm de solapamiento para reducir recurrencia."),
                preg("¿Qué defecto anatómico suele permanecer intacto por delante de una hernia de Spiegel dificultando su diagnóstico clínico?",
                     ["Piel periumbilical", "Aponeurosis del músculo oblicuo externo", "Línea alba media", "Fascia transversalis posterior"], 1,
                     "La hernia de Spiegel atraviesa transverso y oblicuo interno, pero usualmente permanece contenida bajo la aponeurosis del oblicuo externo."),
                preg("Una paciente obesa (IMC 35 kg/m²) presenta dolor focal persistente lateral al recto abdominal izquierdo, inferior al ombligo, sin masa franca en decúbito. ¿Cuál es el estudio de mayor precisión para confirmar una hernia de Spiegel?",
                     ["Radiografía simple de abdomen en decúbito", "Endoscopia digestiva alta", "Tomografía computarizada abdominal (o ultrasonido dinámico de pared con Valsalva)", "Gammagrafía ósea"], 2,
                     "La TC abdominal (y el ultrasonido dinámico) permiten visualizar defectos intraparietales pequeños en la línea semilunar incluso en pacientes con panículo adiposo grueso."),
                preg("¿Cuál de los siguientes biomateriales protésicos presenta la mayor seguridad frente a adherencias intestinales y fístulas cuando debe ubicarse en posición intraperitoneal (IPOM)?",
                     ["Polipropileno monofilamento simple de alto peso", "Poliéster multifilamento sin recubrimiento", "Malla compuesta recubierta con barrera antiadherente orientada hacia las vísceras", "Seda quirúrgica trenzada"], 2,
                     "Las mallas compuestas con barrera antiadherente evitan el contacto directo entre las fibras sintéticas y la serosa intestinal."),
                preg("¿Por qué las mallas macroporosas (>1 mm) suelen comportarse mejor ante una contaminación bacteriana leve que las mallas microporosas?",
                     ["Porque destruyen químicamente todas las bacterias por electrólisis", "Porque sus poros permiten el acceso de macrófagos, neutrófilos y vascularización, evitando que las bacterias se escondan en nichos inaccesibles", "Porque son completamente absorbibles en 48 horas", "Porque repelen el agua y no permiten la formación de colágeno"], 1,
                     "Los macrófagos requieren poros suficientemente amplios para ingresar y eliminar bacterias; los microporos dejan pasar bacterias pero impiden el paso celular inmune."),
                preg("Durante una consulta posoperatoria a los 12 días de una plastia umbilical con malla preperitoneal, el paciente está afebril y sin eritema, pero notas una fluctuación blanda indolora de 2.5 cm. ¿Cuál es el manejo correcto?",
                     ["Antibióticos IV de amplio espectro durante 10 días", "Incisión y retiro inmediato de la malla", "Tranquilizar al paciente y vigilancia expectante porque se trata de un seroma simple asintomático", "Punción repetida cada 48 horas con aguja gruesa"], 2,
                     "Los seromas pequeños y asintomáticos se reabsorben solos; manipularlos con punciones repetidas eleva el riesgo de infección protésica."),
                preg("Un paciente cirrótico Child-Pugh B con ascitis moderada a tensión acude por hernia umbilical de 3 cm asintomática con piel íntegra. ¿Cuál es la secuencia terapéutica correcta?",
                     ["Operarlo el mismo día sin optimizar la ascitis", "Optimizar y controlar primero la ascitis médicamente antes de programar la plastia quirúrgica", "Realizar paracentesis y dar el alta sin volver a evaluar la pared", "Retirar el líquido colocando un drenaje peritoneal abierto definitivo"], 1,
                     "La ascitis descompensada dispara la dehiscencia, fuga de líquido, infección de malla y peritonitis bacteriana; debe controlarse antes de una reparación electiva."),
                preg("¿En qué plano anatómico ofrece una malla la peor relación biomecánica y mayores tasas de recurrencia si se utiliza como puente sin aproximar la fascia?",
                     ["Sublay retromuscular", "Preperitoneal", "Inlay (puente borde a borde)", "Rives-Stoppa"], 2,
                     "El montaje inlay actúa como puente sin respaldo muscular ni cierre fascial, asociándose a abombamiento y elevada recurrencia.")
            ],
            "caso": {
                "titulo": "Consulta de pared abdominal: tres decisiones clave en hernia ventral primaria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Evalúas en consulta a un paciente masculino de 52 años, IMC 32 kg/m², diabético bien controlado, con una hernia umbilical dolorosa pero reducible cuyo defecto fascial mide 2.2 cm por exploración y ultrasonido. Te pregunta si se puede reparar solo con puntos 'para no meter cuerpo extraño'. ¿Cuál es tu recomendación basada en evidencia?",
                        "opciones": [
                            {"t": "Recomendar reparación con malla plana macroporosa en plano preperitoneal o retromuscular con solapamiento de 2–3 cm, explicando que sobre 1 cm la sutura simple tiene alta recurrencia", "ok": True, "ir": "n2", "fb": "Alineado con EHS/AHS 2020: ante un defecto >1 cm (y más con IMC 32), la prótesis extraperitoneal reduce drásticamente el riesgo de recidiva."},
                            {"t": "Aceptar cierre primario simple con sutura absorbible rápida porque 2.2 cm sigue siendo una hernia muy pequeña", "ok": False, "ir": "n1", "fb": "Error: con defecto de 2.2 cm y obesidad, el cierre simple con sutura supera 10–15 % de recurrencia y más aún con sutura absorbible rápida."},
                            {"t": "Programar malla de polipropileno simple directamente sobre las asas intestinales para ahorrar disección", "ok": False, "ir": "n1", "fb": "Peligro inaceptable: el polipropileno desnudo en contacto visceral genera adherencias graves y fístulas enterocutáneas."}
                        ]
                    },
                    "n2": {
                        "texto": "Durante la misma semana revisas en urgencias a una mujer de 61 años con dolor punzante intermitente en fosa iliaca izquierda inferior al ombligo. La TC abdominal muestra un pequeño saco graso e íleon que atraviesa la línea semilunar bajo la aponeurosis íntegra del oblicuo externo. ¿Cuál es el diagnóstico y conducta?",
                        "opciones": [
                            {"t": "Hernia de Spiegel; programar reparación quirúrgica con malla (laparoscópica o abierta preperitoneal) por alto riesgo de encarceración/estrangulación", "ok": True, "ir": "n3", "fb": "Correcto: reconoces la localización clásica intraparietal y el alto riesgo de estrangulación de su anillo estrecho."},
                            {"t": "Diástasis de los rectos; indicar únicamente ejercicios abdominales", "ok": False, "ir": "n2", "fb": "Error diagnóstico: la diástasis ocurre en la línea media sin defecto fascial, no en la línea semilunar con saco visceral."},
                            {"t": "Variante anatómica benigna; dar alta definitiva sin seguimiento", "ok": False, "ir": "n2", "fb": "Peligroso: la hernia de Spiegel estrangula en cerca del 20–25 % de los casos."}
                        ]
                    },
                    "n3": {
                        "texto": "El paciente de la hernia umbilical regresa 14 días posoperado: se siente bien, sin fiebre, herida limpia sin eritema, pero palpas una colección blanda de 3 cm sobre la aponeurosis. ¿Qué indicas?",
                        "opciones": [
                            {"t": "Explicar que probablemente es un seroma posoperatorio benigno, indicar vigilancia ambulatoria y evitar punción rutinaria mientras siga asintomático y sin datos de infección", "ok": True, "ir": "fin", "fb": "Manejo ejemplar: proteges la malla estéril evitando contaminarla con una punción innecesaria."},
                            {"t": "Puncionar y aspirar con aguja inmediatamente en el consultorio sin importar que no duela", "ok": False, "ir": "n3", "fb": "Innecesario y riesgoso: la punción introduce bacterias cutáneas hacia el espacio protésico."},
                            {"t": "Iniciar esquema IV de vancomicina y reexplorar la herida en quirófano", "ok": False, "ir": "n3", "fb": "Sobretratamiento injustificado en ausencia de eritema, fiebre, pus o dolor."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Dominaste el umbral de 1 cm de EHS/AHS 2020, el diagnóstico oportuno de la hernia de Spiegel y el manejo conservador del seroma sobre malla."
                    }
                }
            },
            "guias": [
                {"nombre": "EHS / AHS — Guidelines for treatment of umbilical and epigastric hernias (BJS)", "anio": 2020, "url": "https://doi.org/10.1002/bjs.11489"},
                {"nombre": "WSES — 2017 update of guidelines for emergency repair of complicated abdominal wall hernias", "anio": 2017, "url": "https://doi.org/10.1186/s13017-017-0149-y"},
                {"nombre": "EHS / AHS — Updated guideline for closure of abdominal wall incisions (BJS)", "anio": 2022, "url": "https://doi.org/10.1093/bjs/znac302"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b4-hernias-incisionales-evisceracion",
            "numero": 4,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Hernias incisionales iniciales y evisceración",
            "subtitulo": "Factores de riesgo, cierre correcto de pared abdominal (relación 4:1, small bites STITCH / EHS 2022) y manejo de dehiscencia aguda",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Técnica small bites (5×5 mm), relación longitud sutura-herida >=4:1, factores de riesgo de falla fascial y rescate de evisceración",
            "preguntaInicial": "Al terminar tu primera laparotomía media electiva de 20 cm el adjunto te pide cerrar la línea alba: ¿qué sutura eliges, qué separación exacta das entre cada punto y cuánta longitud mínima de hilo debes consumir para cumplir la relación 4:1 recomendada por las guías EHS/AHS 2022?",
            "resumen": {
                "intro": "La hernia incisional (eventración) es una complicación tardía frecuente que aparece en 10 % a 20 % de las laparotomías medias, cifra que supera el 30 % en pacientes de alto riesgo. Por su parte, la evisceración o dehiscencia fascial aguda constituye una verdadera urgencia quirúrgica con mortalidad significativa si se retrasa su reconocimiento. La buena noticia para el residente R1 es que el cierre correcto de la pared abdominal mediante la técnica small bites y una relación sutura-herida >=4:1 depende directamente de tus manos en cada cirugía.",
                "secciones": [
                    {
                        "titulo": "Factores de riesgo de hernia incisional y dehiscencia aguda",
                        "rotulos": [
                            "Incidencia y carga de morbimortalidad",
                            "Factores sistémicos del paciente",
                            "Factores locales e infección (ISQ)",
                            "Errores técnicos dependientes del cirujano"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-small-bites", "Técnica small bites del ensayo STITCH, relación sutura-herida >=4:1 y algoritmo de rescate ante dehiscencia aguda/evisceración."),
                        "puntos": [
                            "La hernia incisional resulta de la falla cicatricial de la fascia tras una incisión abdominal previa. Se manifiesta en los primeros dos años en más del 75 % de los casos. En cambio, la dehiscencia fascial aguda (con o sin evisceración visible) ocurre habitualmente entre el quinto y el décimo día posoperatorio, coincidiendo con el periodo de máxima colagenólisis antes del pico de síntesis de colágeno tipo I.",
                            "Los factores sistémicos de riesgo incluyen obesidad (IMC >=30 kg/m²), tabaquismo activo, diabetes mellitus mal controlada, desnutrición o hipoalbuminemia (<3.0 g/dL), uso crónico de esteroides o inmunosupresores, enfermedad pulmonar obstructiva crónica (tos crónica), insuficiencia renal, anemia severa, edad avanzada y trastornos del colágeno (aneurisma de aorta abdominal).",
                            "Entre los factores locales destaca sobremanera la infección de sitio quirúrgico (ISQ), que multiplica hasta por cuatro el riesgo de eventración al degradar enzimáticamente la matriz de colágeno recién formada. También contribuyen la cirugía de urgencia, el cierre a tensión por distensión o hipertensión intraabdominal, la ascitis, los seromas/hematomas profundos y la reintervención por la misma cicatriz.",
                            "Muchos factores técnicos son enteramente modificables por el R1: utilizar suturas de absorción rápida en lugar de lentamente absorbibles, tomar bocados grandes que incluyen músculo y grasa (estrangulando tejido), apretar excesivamente el nudo causando necrosis isquémica del borde fascial, o cerrar con una relación longitud sutura-herida inferior a 4:1. Las incisiones transversas presentan menor tasa de eventración que las medias cuando son factibles."
                        ]
                    },
                    {
                        "titulo": "Optimización preoperatoria y elección de incisión preventiva",
                        "rotulos": [
                            "Cese tabáquico y control glucémico",
                            "Nutrición, peso y profilaxis antibiótica",
                            "Selección de incisión media vs transversa",
                            "Malla profiláctica en alto riesgo"
                        ],
                        "figura": fig_png("mi-r1-nb3-b1-preop", "Evaluación preoperatoria de factores de riesgo modificables antes de laparotomía electiva para prevenir falla fascial."),
                        "puntos": [
                            "En cirugía electiva la prevención inicia semanas antes del quirófano: suspender el tabaquismo al menos 4 semanas antes mejora la perfusión y la oxigenación fibroblástica; controlar la glucemia perioperatoria (idealmente HbA1c <7–7.5 % en electiva y glucosa hospitalaria 140–180 mg/dL) reduce notablemente tanto ISQ como dehiscencia fascial.",
                            "Corregir anemia severa y optimizar el estado nutricional proteico en pacientes frágiles u oncológicos contribuye a una cicatrización robusta. En el intraoperatorio, la profilaxis antibiótica oportuna (30–60 minutos antes de la incisión), el mantenimiento de normotermia (>36 °C) y el cambio de guantes/uso de protectores de bordes en cirugía contaminada disminuyen significativamente la ISQ.",
                            "Aunque la laparotomía media sigue siendo la vía más rápida en urgencia y exploración amplia, las guías EHS/AHS 2022 sugieren preferir incisiones transversas o no medias cuando el objetivo quirúrgico lo permite sin comprometer exposición, dado su menor riesgo documentado de hernia incisional. Asimismo, siempre se prefiere la laparoscopía para minimizar el trauma aponeurótico.",
                            "En pacientes seleccionados de muy alto riesgo sometidos a laparotomía media electiva (como reparación de aneurisma de aorta abdominal u obesidad severa IMC >35–40 kg/m²), EHS/AHS 2022 sugiere considerar refuerzo profiláctico con malla sintética macroporosa (en plano retromuscular o onlay), ponderando siempre el riesgo de contaminación y seroma en cada caso particular."
                        ]
                    },
                    {
                        "titulo": "Técnica small bites (STITCH) y relación sutura-herida >=4:1",
                        "rotulos": [
                            "Sutura monofilamento lentamente absorbible",
                            "Bocados 5 mm × 5 mm solo en aponeurosis",
                            "Cálculo práctico de relación SL:WL >=4:1",
                            "Tensión suave y nudos seguros"
                        ],
                        "figura": fig_png("proc-nb3-suturas-donati", "Precisión geométrica en la toma de bordes aponeuróticos con técnica small bites para distribuir tensión sin isquemia."),
                        "puntos": [
                            "Según las guías EHS/AHS 2022 basadas en el ensayo aleatorizado STITCH (Lancet 2015), la laparotomía media electiva debe cerrarse en un plano continuo utilizando sutura monofilamento lentamente absorbible (polidioxanona —PDS— o policarbonato/poliglecaprona de larga duración) calibre 2-0 montada en aguja curva pequeña (ej. 26 mm, 1/2 círculo). El monofilamento reduce colonización bacteriana y la absorción lenta protege la fascia durante 6 semanas.",
                            "La técnica small bites (bocados pequeños) consiste en introducir la aguja a 5 mm del borde libre de la aponeurosis y avanzar 5 mm longitudinalmente entre cada puntada, incluyendo EXCLUSIVAMENTE aponeurosis limpia libre de grasa subcutánea y sin abarcar músculo recto. Este patrón distribuye uniformemente la tensión a lo largo de la línea alba y reduce la hernia incisional a un año del 21 % (large bites 10×10 mm) al 13 %, sin incrementar la infección de sitio quirúrgico ni el tiempo operatorio de forma relevante.",
                            "La relación entre la longitud de sutura utilizada (SL) y la longitud de la herida (WL) debe ser como mínimo de 4:1 (SL:WL >=4:1). En la práctica: para una laparotomía de 20 cm debes consumir al menos 80 cm de hilo (descontando los cabos sobrantes antes y después de anudar). Una relación menor implica puntos muy espaciados que cortan la fascia ante el primer aumento de presión abdominal.",
                            "El objetivo al tensar cada pasada es simplemente aproximar ambos bordes aponeuróticos sin estrangular el tejido ('aproximar, no estrangular'), evitando que las ondas de presión abdominal colapsen la microcirculación del borde. Se finaliza con nudos autobloqueantes (como el nudo de Aberdeen o nudos cuadrados de 6–8 seminudos seguros) con cabos recortados a 1 cm, recordando mantener óptima relajación muscular anestésica durante todo el cierre y controlar la tos y la náusea posoperatoria para no someter el cierre recién terminado a picos bruscos de presión intraabdominal."
                        ],
                        "ejercicio": {
                            "pregunta": "Cierras una laparotomía media de 15 cm usando un hilo PDS 2-0 que inicialmente mide 90 cm; al terminar te sobran 25 cm entre ambos extremos. ¿Cumpliste la relación SL:WL >=4:1?",
                            "respuesta": "Sí: consumiste 90 − 25 = 65 cm de sutura en una herida de 15 cm. La proporción SL:WL es 65 / 15 = 4.33:1, superando el umbral protector de 4:1."
                        }
                    },
                    {
                        "titulo": "Reconocimiento clínico y manejo urgente de la dehiscencia aguda y evisceración",
                        "rotulos": [
                            "Signo del salmón (alarma precoz)",
                            "Dehiscencia cubierta vs evisceración",
                            "Medidas inmediatas a pie de cama",
                            "Reexploración quirúrgica segura"
                        ],
                        "puntos": [
                            "La dehiscencia fascial aguda puede anunciarse horas antes por un signo clásico de alerta en piso: el 'signo del salmón', consistente en la salida súbita y abundante de líquido serosanguinolento rosado claro a través de los bordes de la herida cutánea (frecuentemente tras un acceso de tos, vómito o esfuerzo), incluso antes de que se abran las grapas o puntos de piel.",
                            "Si la piel permanece íntegra pero la fascia se separó se trata de una dehiscencia cubierta (que generará una hernia incisional precoz o puede abrirse días después); si además se separa la piel y las vísceras (epiplón o intestino delgado) salen al exterior se define como evisceración aguda, emergencia quirúrgica con alto riesgo de desecación, lesión intestinal, hipotermia y sepsis.",
                            "La conducta inmediata a pie de cama del R1 ante evisceración es: no intentar reintroducir las asas a la fuerza en piso, mantener al paciente en decúbito supino con rodillas semiflexionadas (reduce tensión abdominal), cubrir delicadamente las vísceras con compresas estériles húmedas en solución salina tibia, iniciar líquidos IV, analgesia potente para evitar pujo, SNG si hay vómito/distensión y antibiótico de amplio espectro IV.",
                            "Una vez estabilizado se traslada urgentemente a quirófano bajo anestesia general y relajación óptima. Se lavan abundantemente las vísceras y la cavidad descartando focos ocultos (absceso, fuga anastomótica o lesión intestinal —causa frecuente de dehiscencia en el posoperatorio—), se desbridan bordes fasciales necróticos y se realiza re-cierre fascial con sutura continua lenta o refuerzo cuidadoso; ante sepsis grave o edema masivo se considera cierre temporal con presión negativa."
                        ]
                    },
                    {
                        "titulo": "Puntos de retención, faja abdominal y terapia de presión negativa",
                        "rotulos": [
                            "Papel actual de los puntos totales",
                            "Qué hacer con la piel en re-cierre",
                            "Uso racional de la faja abdominal",
                            "Cierre temporal con presión negativa"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-small-bites", "Opciones de rescate en dehiscencia fascial aguda: re-cierre primario frente a abdomen abierto con presión negativa y control de sepsis."),
                        "puntos": [
                            "Los antiguos 'puntos totales de retención' (suturas gruesas transcutáneas que atraviesan todas las capas apoyadas en tubos de látex) provocan dolor intenso, isquemia cutánea, necrosis en 'vía de ferrocarril' y mayor infección de herida. Las guías modernas desaconsejan su uso rutinario tanto en el cierre inicial como en re-cierres limpios, prefiriendo sutura continua lenta adecuada o malla de refuerzo en casos seleccionados.",
                            "Tras reparar la fascia en una evisceración contaminada o asociada a absceso de pared, dejar la piel parcialmente abierta (cierre diferido o cierre secundario) o utilizar terapia de presión negativa (TPN) incisional disminuye notablemente la tasa de nueva infección profunda. Cuando el lecho está limpio y bien perfundido puede aproximarse la piel de forma laxa vigilando estrechamente.",
                            "En el manejo posoperatorio o en una dehiscencia cubierta en paciente inestable que no tolera reintervención inmediata, la faja abdominal elástica brinda confort y soporte mecánico subjetivo, pero NO reemplaza una reparación quirúrgica ni previene científicamente la formación de hernia incisional si la aponeurosis ya cedió. Debe vigilarse que no aumente excesivamente la presión intraabdominal en pacientes con EPOC.",
                            "Si durante la reexploración por evisceración resulta imposible cerrar la fascia sin elevar la presión intraabdominal o existe peritonitis activa/edema visceral severo (síndrome compartimental inminente), se evita forzar el cierre y se emplea un sistema de abdomen abierto con terapia de presión negativa y tracción fascial gradual para lograr cierre secuencial en reintervenciones planificadas."
                        ]
                    },
                    {
                        "titulo": "Hernia incisional inicial: evaluación y cuándo referir a reconstrucción",
                        "rotulos": [
                            "Diferencia hernia incisional vs abultamiento",
                            "Clasificación EHS medial y lateral (W1–W3)",
                            "Papel de la tomografía preoperatoria",
                            "Preparación y referencia oportuna"
                        ],
                        "puntos": [
                            "Una hernia incisional inicial suele diagnosticarse meses después de la cirugía mediante masa reducible en el trayecto de la cicatriz que protruye con la maniobra de Valsalva. Debe diferenciarse de un granuloma por sutura, seroma crónico o simple diástasis residual; la exploración física determina el tamaño, si existen múltiples defectos ('en queso suizo') y si el contenido se reduce libremente.",
                            "La clasificación EHS para hernias incisionales utiliza la zona (M1–M5 en línea media desde subxifoidea hasta suprapúbica; L1–L4 lateral) y la anchura transversal del defecto: W1 (<4 cm), W2 (4–10 cm) y W3 (>10 cm). Los defectos W1–W2 iniciales representan el escenario básico que el residente aborda progresivamente, mientras que los W3 o aquellos con pérdida de dominio (volumen del saco herniario superior al 20–25 % del volumen abdominal) requieren centros de reconstrucción avanzada y preparación con toxina botulínica o neumoperitoneo progresivo.",
                            "La tomografía computarizada abdominal es el estándar preoperatorio para planear cualquier hernia incisional: define el número y anchura exacta de los orificios, la integridad y grosor de los músculos rectos, el contenido del saco y el grado de retracción lateral. También detecta hernias ocultas simultáneas y permite calcular índices volumétricos en casos complejos.",
                            "Toda hernia incisional sintomática requiere optimización previa (peso, tabaco, glucemia) antes de la plastia electiva; en cambio, si cursa con dolor agudo, irreductibilidad nueva o datos de oclusión se aborda como urgencia. El residente R1 debe saber distinguir cuándo un caso es apto para reparación retromuscular simple (Rives-Stoppa en años posteriores) y cuándo derivarlo a cirugía de pared compleja."
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente en su día 7 posoperatorio de laparotomía media por perforación colónica presenta salida súbita de abundante líquido rosado acuoso ('salmón') por la herida tras toser. ¿Qué sospechas y cuál es la prioridad?",
                            "respuesta": "Sospechas dehiscencia fascial aguda (evisceración inminente). Prioridad: revisar suavemente bajo técnica estéril para confirmar integridad fascial, colocar faja/compresas húmedas tibias estériles si se abre, controlar tos/dolor y preparar reexploración quirúrgica urgente."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Estándares de cierre de laparotomía media (EHS/AHS 2022 / STITCH)",
                    "columnas": ["Parámetro", "Estándar recomendado", "Qué evitar"],
                    "filas": [
                        ["Sutura", "Monofilamento lentamente absorbible 2-0 (ej. PDS)", "Catgut, sutura absorbible rápida o trenzada gruesa"],
                        ["Tamaño de bocado", "Small bites: 5 mm borde × 5 mm paso", "Large bites (>=10 mm) o incluir músculo y grasa"],
                        ["Relación SL:WL", ">=4:1 (ej. >=80 cm hilo en herida de 20 cm)", "SL:WL <4:1 (puntos distanciados, alta eventración)"],
                        ["Tensión de cierre", "Aproximar bordes aponeuróticos sin estrangular", "Apretar en exceso (necrosis isquémica fascial)"],
                        ["Signo del salmón", "Drenaje serosanguinolento súbito días 5–10", "Ignorarlo como simple seroma superficial"],
                        ["Evisceración aguda", "Compresas húmedas tibias + reexploración urgente", "Forzar reducción de asas en cama o usar faja sola"]
                    ]
                },
                "banderas_rojas": [
                    "Desestimar la salida súbita de líquido serosanguinolento ('signo del salmón') entre los días 5 y 10 posoperatorios.",
                    "Intentar reintroducir a la fuerza asas intestinales evisceradas en la cama del hospital o cubrirlas con gasas secas.",
                    "Cerrar una laparotomía media con sutura de absorción rápida, puntos espaciados o relación sutura-herida <4:1.",
                    "Forzar el cierre fascial primario en una evisceración con peritonitis grave o edema visceral masivo (riesgo de síndrome compartimental abdominal)."
                ],
                "perlas": [
                    "La técnica small bites (5×5 mm, solo aponeurosis, PDS 2-0 continuo) redujo la hernia incisional de 21 % a 13 % en el ensayo STITCH.",
                    "Mide tu cierre al menos una vez al inicio del R1: resta el hilo sobrante a la longitud inicial y divide entre la herida para verificar SL:WL >=4:1.",
                    "En una evisceración aguda siempre busca una causa intraabdominal desencadenante en quirófano (absceso o fuga anastomótica).",
                    "El principio de oro del cierre fascial es 'aproximar sin estrangular': la isquemia del borde corta la aponeurosis antes de que cicatrice.",
                    "En la clasificación EHS de hernia incisional, W1 (<4 cm), W2 (4–10 cm) y W3 (>10 cm) guían rápidamente la complejidad reconstructiva.",
                    "Para el cierre de aponeurosis en incisiones medias, las suturas con triclosán pueden añadirse en pacientes con alto riesgo de ISQ junto con la técnica small bites."
                ]
            },
            "guion": {
                "entrada": "Bienvenidos al tema cuatro: Hernias incisionales iniciales y evisceración. Aquí nos enfocamos en la prevención técnica que está 100 % en tus manos como residente R1: cerrar cada laparotomía media con técnica small bites, proporción 4:1 y reconocer a tiempo la dehiscencia aguda.",
                "puentes": [
                    "Repasemos los factores de riesgo sistémicos, locales y técnicos que convierten una cicatriz normal en una hernia o evisceración.",
                    "Veamos cómo preparar al paciente electivo y elegir la incisión más protectora según EHS/AHS 2022.",
                    "Detallaremos la técnica small bites del ensayo STITCH y cómo comprobar en quirófano la relación sutura-herida >=4:1.",
                    "Revisemos el signo del salmón y el protocolo inmediato ante una evisceración aguda en piso.",
                    "Conozcamos qué lugar tienen hoy los puntos totales, la faja abdominal y la terapia de presión negativa en el re-cierre.",
                    "Cerraremos con la clasificación EHS (W1–W3) y el uso de la tomografía para planear hernias incisionales iniciales."
                ],
                "cierre": "Cada laparotomía media cerrada con small bites y relación 4:1 es una hernia incisional que evitaste hoy. Tu mejor plastia siempre será un buen cierre inicial."
            },
            "tarjetas": [
                card("¿Qué parámetros geométricos definen la técnica small bites del ensayo STITCH?", "Bocados de 5 mm desde el borde libre de la aponeurosis y 5 mm entre cada paso, incluyendo únicamente aponeurosis en sutura continua."),
                card("¿Qué tipo y calibre de sutura recomiendan EHS/AHS 2022 para el cierre continuo small bites de una laparotomía media?", "Sutura monofilamento lentamente absorbible calibre 2-0 (como polidioxanona, PDS) en aguja pequeña."),
                card("¿Qué significa la relación SL:WL >=4:1 en el cierre de pared abdominal?", "La longitud total de sutura consumida (SL) debe ser al menos cuatro veces la longitud de la herida (WL); por ejemplo, >=80 cm de hilo en una herida de 20 cm."),
                card("¿Cuánto redujo la hernia incisional la técnica small bites frente a large bites en el ensayo STITCH?", "De 21 % con large bites a 13 % con small bites a un año de seguimiento."),
                card("¿Qué factor local multiplica con mayor fuerza el riesgo de desarrollar una hernia incisional?", "La infección de sitio quirúrgico (ISQ), que degrada enzimáticamente el colágeno recién formado."),
                card("¿En qué días posoperatorios ocurre con mayor frecuencia la dehiscencia fascial aguda?", "Habitualmente entre los días 5 y 10 posoperatorios, durante el periodo de máxima colagenólisis."),
                card("¿Qué es el 'signo del salmón' y qué complicación anuncia en el posoperatorio?", "Salida súbita y abundante de líquido serosanguinolento rosado claro por la herida cutánea; anuncia dehiscencia fascial aguda o evisceración inminente."),
                card("¿Cuál es el manejo inmediato a pie de cama ante una evisceración abdominal aguda?", "No reintroducir asas a la fuerza; cubrir con compresas estériles húmedas tibias, posición en decúbito con rodillas flexionadas, analgesia, líquidos IV, antibiótico y cirugía urgente."),
                card("¿Qué causa intraabdominal oculta debe buscarse siempre al reexplorar a un paciente con evisceración?", "Un absceso intraabdominal, fuga anastomótica, perforación o hipertensión intraabdominal desencadenante."),
                card("¿Cuál es la clasificación por ancho transversal (W) de las hernias incisionales según la EHS?", "W1: <4 cm; W2: 4–10 cm; W3: >10 cm."),
                card("¿Cuántas semanas antes de una cirugía electiva debe suspenderse el tabaco para mejorar la cicatrización fascial?", "Al menos 4 semanas antes del procedimiento quirúrgico."),
                card("¿Por qué se desaconseja el uso rutinario de puntos totales de retención transcutáneos?", "Porque causan dolor intenso, isquemia y necrosis cutánea ('vía de ferrocarril') y mayores tasas de infección de sitio quirúrgico.")
            ],
            "preguntas": [
                preg("Cierras una laparotomía media electiva de 18 cm utilizando técnica small bites y un solo hilo de PDS 2-0 de 90 cm. Para cumplir estrictamente la relación SL:WL >=4:1, ¿cuál es la longitud máxima de hilo sobrante (descartado al final) que puedes tener?",
                     ["18 cm", "45 cm", "60 cm", "5 cm solo en el extremo distal"], 0,
                     "Una herida de 18 cm requiere al menos 18 × 4 = 72 cm consumidos; por tanto, de una sutura de 90 cm no deben sobrar más de 18 cm."),
                preg("Según las guías EHS/AHS 2022 y el ensayo STITCH, ¿qué tejido debe incluirse exclusivamente en cada puntada small bites al cerrar la línea alba?",
                     ["Piel, grasa subcutánea y aponeurosis", "Músculo recto, fascia posterior y peritoneo", "Exclusivamente aponeurosis limpia libre de grasa y músculo", "Fascia de Scarpa junto con peritoneo"], 2,
                     "La técnica small bites incluye solo aponeurosis a 5 mm del borde para evitar necrosis muscular/adiposa y lograr una aproximación fascial uniforme."),
                preg("Un paciente de 65 años en su séptimo día posoperatorio tras colectomía de urgencia tose vigorosamente y empapa los apósitos de líquido rosado claro acuoso ('signo del salmón'). Al retirar suavemente una curación ves un segmento de epiplón asomando entre dos grapas. ¿Cuál es la acción inmediata correcta?",
                     ["Empujar el epiplón hacia adentro con un dedo sin guantes y reforzar con cinta adhesiva", "Cubrir con compresas estériles húmedas en solución salina tibia, iniciar medidas de soporte/antibiótico y trasladar de urgencia a quirófano", "Dejar gasas secas apretadas y reevaluar al día siguiente en el pase de visita", "Indicar faja abdominal y alta domiciliaria"], 1,
                     "Es una evisceración aguda; requiere protección húmeda tibia estéril, analgesia, antibiótico y reexploración urgente en quirófano."),
                preg("¿Qué calibre y tipo de sutura se recomienda como estándar actual para ejecutar el cierre continuo small bites en la línea alba?",
                     ["Catgut crómico calibre 1", "Seda trenzada calibre 2-0", "Monofilamento lentamente absorbible (PDS) calibre 2-0", "Ácido poliglicólico rápido calibre 4-0"], 2,
                     "El monofilamento lentamente absorbible (PDS 2-0) minimiza la colonización bacteriana y sostiene la resistencia tensil durante la fase crítica de cicatrización fascial."),
                preg("En un paciente obeso (IMC 36 kg/m²) que va a laparotomía media electiva por aneurisma de aorta abdominal, ¿qué estrategia adicional sugiere la guía EHS/AHS 2022 para reducir el altísimo riesgo de hernia incisional?",
                     ["Dejar la fascia abierta de forma profiláctica", "Considerar refuerzo profiláctico con malla sintética macroporosa", "Cerrar exclusivamente con sutura de absorción rápida", "Evitar por completo la profilaxis antibiótica"], 1,
                     "En grupos selectos de muy alto riesgo (AAA, obesidad severa electiva), EHS/AHS 2022 sugiere considerar malla profiláctica macroporosa."),
                preg("Durante la reexploración por una evisceración aguda tras anastomosis intestinal se observa edema visceral masivo que impide acercar la fascia sin disparar la presión en vía aérea. ¿Cuál es la conducta segura?",
                     ["Forzar el cierre a toda costa apretando la sutura hasta lograr el borde", "Evitar cierre a tensión y dejar abdomen abierto temporal con terapia de presión negativa", "Cerrar la piel con sutura metálica dejando las asas libres", "Resecar intestino sano para hacer espacio"], 1,
                     "Cerrar a tensión extrema precipita síndrome compartimental abdominal; el abdomen abierto temporal con TPN protege las vísceras y permite cierre diferido."),
                preg("¿Qué dimensión anatómica utiliza la clasificación EHS de hernias incisionales para catalogar un defecto como W2?",
                     ["Anchura transversal entre 4 y 10 cm", "Longitud vertical entre 2 y 4 cm", "Profundidad del saco mayor a 10 cm", "Diámetro menor a 2 cm"], 0,
                     "EHS clasifica la anchura transversal del defecto incisional en W1 (<4 cm), W2 (4–10 cm) y W3 (>10 cm)."),
                preg("¿Cuál de las siguientes afirmaciones sobre el uso de faja abdominal elástica es correcta?",
                     ["Impide científicamente el desarrollo de hernia incisional si se usa 6 meses", "Reemplaza el cierre quirúrgico en una evisceración cubierta", "Aporta confort y soporte subjetivo, pero no sustituye un cierre fascial adecuado ni repara una dehiscencia", "Está recomendada apretada al máximo en pacientes con síndrome compartimental"], 2,
                     "La faja ayuda al control del dolor y confort posoperatorio, pero carece de eficacia para sustituir la reparación fascial o prevenir científicamente eventraciones.")
            ],
            "caso": {
                "titulo": "Del cierre preventivo en quirófano al rescate de una evisceración en piso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Concluyes una laparotomía media electiva de 20 cm en una paciente de 59 años con IMC 31 kg/m². Tu adscrito te supervisa el cierre de la línea alba. ¿Qué selección de sutura y geometría aplicas?",
                        "opciones": [
                            {"t": "PDS 2-0 continuo en aguja pequeña, bocados small bites 5×5 mm incluyendo solo aponeurosis, consumiendo al menos 80 cm de sutura (SL:WL >=4:1) sin estrangular los bordes", "ok": True, "ir": "n2", "fb": "Técnica perfecta acorde a EHS/AHS 2022 y al ensayo STITCH."},
                            {"t": "Vicryl 1 en puntos separados de 15×15 mm tomando músculo recto y grasa subcutánea para 'agarrar más fuerte'", "ok": False, "ir": "n1", "fb": "Error técnico: incluir músculo y grasa produce necrosis isquémica y la sutura multifilamento/absorción más rápida eleva riesgo de infección y falla fascial."},
                            {"t": "Sutura continua con 50 cm de hilo (SL:WL 2.5:1) muy apretada para que no se abra", "ok": False, "ir": "n1", "fb": "Doble error: proporción insuficiente (<4:1) y tensión excesiva generan desgarro aponeurótico precoz."}
                        ]
                    },
                    "n2": {
                        "texto": "Esa misma noche cubres la guardia en piso y enfermería te avisa por un paciente distinto (día 6 posoperatorio de laparotomía de urgencia por diverticulitis perforada): tras un episodio de vómito empapó la cama con abundante líquido serosanguinolento claro rosado y se aprecian dos asas de intestino delgado asomando por la herida abierta. ¿Cuál es tu acción inmediata en piso?",
                        "opciones": [
                            {"t": "Cubrir las asas suavemente con compresas estériles húmedas en solución salina tibia, flexionar rodillas, indicar analgesia, SNG, líquidos IV y antibiótico amplio, y activar quirófano de urgencia", "ok": True, "ir": "n3", "fb": "Manejo de libro: proteges la perfusión y humedad intestinal evitando manipulación traumática en piso."},
                            {"t": "Colocar guantes estériles y empujar las asas hacia la cavidad abdominal en la cama para después colocar grapas cutáneas", "ok": False, "ir": "n2", "fb": "Error grave: no permite lavar, no inspecciona lesiones ni descarta la causa intraabdominal oculta y arriesga perforación intestinal."},
                            {"t": "Cubrir con gasas secas y faja compresiva hasta la visita de la mañana siguiente", "ok": False, "ir": "n2", "fb": "Las gasas secas lesionan la serosa visceral y retrasar la cirugía eleva la mortalidad."}
                        ]
                    },
                    "n3": {
                        "texto": "En quirófano encuentran un pequeño absceso interasas residual como causa de la falla fascial y moderado edema intestinal sin necrosis; tras lavar y drenar el foco, las fascias pueden acercarse con tensión aceptable pero la piel luce contaminada. ¿Cómo procedes?",
                        "opciones": [
                            {"t": "Desbridar bordes fasciales no viables, cerrar fascia con monofilamento lentamente absorbible sin tensión excesiva y manejar piel con cierre diferido o terapia de presión negativa (sin malla sintética permanente si contaminación)", "ok": True, "ir": "fin", "fb": "Resolución impecable: trataste la causa intraabdominal, cerraste de forma segura y redujiste el riesgo de infección profunda."},
                            {"t": "Colocar una malla sintética pesada onlay y cerrar la piel herméticamente con sutura intradérmica", "ok": False, "ir": "n3", "fb": "Peligroso en presencia de absceso y contaminación: alta tasa de infección grave de prótesis."},
                            {"t": "Colocar puntos totales apretados atravesando toda la pared y dar antibiótico oral por 3 días", "ok": False, "ir": "n3", "fb": "Práctica obsoleta que induce necrosis cutánea, dolor intenso e infección persistente."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Integraste la prevención primaria mediante small bites 4:1 y la atención urgente ordenada de una evisceración asociada a absceso."
                    }
                }
            },
            "guias": [
                {"nombre": "EHS / AHS — Updated guideline for closure of abdominal wall incisions (BJS)", "anio": 2022, "url": "https://doi.org/10.1093/bjs/znac302"},
                {"nombre": "STITCH Trial — Small bites versus large bites for closure of abdominal midline incisions (Lancet)", "anio": 2015, "url": "https://doi.org/10.1016/S0140-6736(15)60459-7"},
                {"nombre": "WSES — 2017 update of guidelines for emergency repair of complicated abdominal wall hernias", "anio": 2017, "url": "https://doi.org/10.1186/s13017-017-0149-y"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b4-infecciones-necrotizantes-fournier",
            "numero": 5,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Infecciones necrotizantes de tejidos blandos",
            "subtitulo": "Celulitis, abscesos, gangrena de Fournier, fascitis necrotizante (escala LRINEC), antibioticoterapia y desbridamiento quirúrgico radical",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Espectro celulitis-absceso-NSTI, escala LRINEC, anatomía fascial de Fournier y algoritmo de desbridamiento radical con second look",
            "preguntaInicial": "Un hombre de 57 años con DM2 descontrolada ingresa febril (38.9 °C) y taquicárdico (118 lpm) por edema y dolor perineal excruciante desproporcionado al eritema cutáneo, con hiponatremia (129 mEq/L) y PCR de 210 mg/L: ¿por qué no debes retrasar el quirófano esperando una tomografía y qué triple esquema antibiótico inicias de inmediato?",
            "resumen": {
                "intro": "Las infecciones de piel y tejidos blandos (SSTI) abarcan desde cuadros superficiales tratables en consulta hasta las infecciones necrotizantes de tejidos blandos (NSTI), emergencias quirúrgicas fulminantes con mortalidad del 20 % al 40 % si se retrasa el control de foco. Para el residente de primer año de Cirugía General, la habilidad clínica decisiva consiste en distinguir con prontitud una celulitis o absceso simple de una fascitis necrotizante o gangrena de Fournier, evitando perder horas valiosas esperando estudios innecesarios.",
                "secciones": [
                    {
                        "titulo": "Diferenciación clínica: celulitis, absceso e infección necrotizante",
                        "rotulos": [
                            "Celulitis no purulenta e erisipela",
                            "Absceso cutáneo y drenaje primario",
                            "Fascitis necrotizante y signos duros",
                            "Avance rápido por planos profundos"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-necrotizantes", "Diferenciación de SSTI, puntuación LRINEC, anatomía de la gangrena de Fournier y secuencia de desbridamiento radical."),
                        "puntos": [
                            "La erisipela afecta dermis superficial y linfáticos con bordes bien delimitados y eritema brillante; la celulitis involucra dermis profunda y tejido subcutáneo con bordes difusos, edema y calor local, pero sin fluctuación ni datos de toxicidad desproporcionada. Ambas suelen deberse a Streptococcus pyogenes o Staphylococcus aureus y responden habitualmente a antibióticos adecuados sin intervención quirúrgica.",
                            "El absceso cutáneo representa una colección purulenta localizada, dolorosa y fluctuante en el tejido subcutáneo. Según las guías IDSA 2014 y WSES 2018, su tratamiento fundamental es la incisión y drenaje quirúrgico completo (explorando y rompiendo lóculos); los antibióticos solo se añaden ante celulitis extensa asociada, fiebre/SIRS, inmunosupresión o localización facial/perineal compleja.",
                            "La infección necrotizante de tejidos blandos (fascitis necrotizante, mionecrosis, gangrena de Fournier) destruye velozmente fascias profundas y tejido celular subcutáneo mediante trombosis microvascular. El signo clínico más temprano y característico es el dolor EXTREMO desproporcionado respecto al aspecto cutáneo inicial; signos tardíos (omisos si se esperan) incluyen ampollas hemorrágicas, anestesia cutánea por necrosis nerviosa, crepitación gaseosa, necrosis negra/violácea y choque séptico.",
                            "Debido a que la infección corre horizontalmente por la fascia profunda a razón de hasta 2–3 cm por hora mientras la piel suprayacente puede verse inicialmente solo eritematosa, debe marcarse siempre el borde del eritema con tinta indeleble e incluir la hora. La progresión rápida fuera de la marca o el deterioro hemodinámico pese a antibióticos obliga a sospechar necrosis profunda y activar quirófano."
                        ]
                    },
                    {
                        "titulo": "Microbiología (tipos I–IV) y escala LRINEC con sus limitaciones",
                        "rotulos": [
                            "Clasificación microbiológica (I a IV)",
                            "Seis variables de la escala LRINEC",
                            "Interpretación de puntajes (>=6 y >=8)",
                            "Por qué un LRINEC bajo no excluye NSTI"
                        ],
                        "puntos": [
                            "Clásicamente se distinguen cuatro tipos microbiológicos: Tipo I (polimicrobiana, 70–80 %), típica de pacientes diabéticos, ancianos, obesos o tras trauma/cirugía, con sinergia de aerobios gramnegativos (E. coli, Klebsiella), cocos grampositivos y anaerobios (Bacteroides, Clostridium), responsable habitual de la gangrena de Fournier. Tipo II (monomicrobiana, 20–30 %), causada principalmente por Streptococcus beta-hemolítico grupo A o S. aureus (incluido SARM), capaz de afectar jóvenes sanos. Menos frecuentes pero letales son el Tipo III (bacilos gramnegativos marinos como Vibrio vulnificus o Aeromonas y mionecrosis clostridial por Clostridium perfringens con gas abundante) y el Tipo IV (fúngica agresiva por Candida o mucormicosis en pacientes quemados o gravemente inmunosuprimidos).",
                            "La escala LRINEC (Laboratory Risk Indicator for Necrotizing Fasciitis, Wong 2004) suma 6 parámetros de laboratorio rutinarios (máximo 13 puntos): PCR (>=150 mg/L = 4 pts), leucocitos (<15 mil = 0; 15–25 mil = 1 pt; >25 mil = 2 pts), hemoglobina (>13.5 = 0; 11–13.5 = 1 pt; <11 = 2 pts), sodio (<135 mEq/L = 2 pts), creatinina (>1.6 mg/dL = 2 pts) y glucosa (>180 mg/dL = 1 pt). Dominar este desglose permite calcularla rápidamente en urgencias sin depender de aplicaciones externas.",
                            "Un puntaje LRINEC <=5 puntos sugiere bajo riesgo (<50 % probabilidad), 6–7 puntos indica riesgo intermedio/sospecha clínica (50–75 %) y >=8 puntos denota alto riesgo (>75 % de probabilidad de fascitis necrotizante). Su mayor utilidad reside en alertar al médico de urgencias ante cuadros ambiguos que parecen una simple celulitis acompañada de hiponatremia, anemia o PCR muy elevada.",
                            "Limitación crítica obligatoria para el R1: aunque su especificidad es buena, la sensibilidad del LRINEC ronda apenas el 50–70 % en estudios recientes. Por lo tanto, un puntaje LRINEC bajo NO descarta una infección necrotizante cuando persiste sospecha clínica firme (dolor desproporcionado, toxicidad sistémica o crepitación). Nunca uses un LRINEC bajo para retrasar la valoración quirúrgica."
                        ]
                    },
                    {
                        "titulo": "Gangrena de Fournier: anatomía de propagación y factores de riesgo",
                        "rotulos": [
                            "Definición y comorbilidades típicas",
                            "Fascias de Colles, Dartos y Scarpa",
                            "Preservación habitual de testículos y ano",
                            "Orígenes urológico, colorrectal y cutáneo"
                        ],
                        "figura": fig_png("infec-nb3-fascitis", "Compromiso necrotizante progresivo por planos fasciales profundos y su relación con la trombosis microvascular cutánea."),
                        "puntos": [
                            "La gangrena de Fournier es una fascitis necrotizante polimicrobiana sinérgica rápidamente progresiva de las regiones perineal, genital y perianal. Predomina en varones de edad media o avanzada con diabetes mellitus descontrolada, alcoholismo crónico, obesidad, desnutrición, inmunosupresión o enfermedad renal crónica; también puede presentarse en mujeres (vulvoperineal) con mortalidad similar o superior.",
                            "Su velocidad de extensión obedece a la continuidad anatómica de las fascias superficiales: desde el periné (fascia de Colles) se continúa sin barrera con la fascia de Dartos del escroto y pene, y asciende hacia la pared abdominal anterior a través de la fascia de Scarpa. En cuestión de horas puede extenderse desde el margen anal hasta la región umbilical o incluso los flancos.",
                            "Un detalle anatómico clave de gran valor quirúrgico: los testículos y la túnica albugínea suelen permanecer viables aunque todo el escroto esté necrótico, porque su irrigación proviene directamente de las arterias gonadales retroperitoneales (no de los vasos pudendos ni escrotales superficiales). Por ello la orquiectomía rara vez es necesaria salvo necrosis gonadal directa.",
                            "Identificar el foco inicial orienta la extensión del desbridamiento: los tres orígenes principales son colorrectal (absceso perianal profundo, fisura, perforación rectal), urológico (estenosis uretral, absceso periuretral, infección urinaria) y dermatológico (infección escrotal o úlcera por presión). La presencia de secreción fecaloide o daño del esfínter obliga a valorar derivación fecal (colostomía)."
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el desbridamiento amplio de una gangrena de Fournier encuentras ambos testículos expuestos pero de color rosado brillante y con buena turgencia tras resecar la piel escrotal necrótica. ¿Cuál es la conducta quirúrgica correcta?",
                            "respuesta": "Preservar ambos testículos: su irrigación depende de las arterias gonadales independientes del escroto. Se protegen con gasas húmedas o se entierran temporalmente en bolsillos subcutáneos del muslo durante la reconstrucción diferida."
                        }
                    },
                    {
                        "titulo": "Papel de la imagen y diagnóstico intraoperatorio (prueba del dedo)",
                        "rotulos": [
                            "Regla: la imagen jamás retrasa cirugía",
                            "Utilidad de TC y ultrasonido si hay duda",
                            "Hallazgos quirúrgicos diagnósticos",
                            "Cultivos profundos y biopsia intraoperatoria"
                        ],
                        "figura": fig_svg("cx-r1-b4-svg-necrotizantes", "Algoritmo de decisión rápida: cuándo ir directo a quirófano sin TC y hallazgos clásicos de la prueba del dedo."),
                        "puntos": [
                            "En pacientes inestables o con clínica evidente de infección necrotizante (crepitación, necrosis cutánea, ampollas hemorrágicas, choque séptico o progresión rápida), solicitar una tomografía computarizada está contraindicado porque retrasa el control quirúrgico de foco y eleva directamente la mortalidad. El diagnóstico definitivo de NSTI es SIEMPRE intraoperatorio.",
                            "Cuando el paciente está hemodinámicamente estable y existe verdadera duda diagnóstica temprana, la TC con contraste es el estudio de mayor rendimiento: busca gas en tejidos blandos (muy específico aunque ausente en hasta 50 % de los casos), engrosamiento fascial asimétrico, colecciones profundas y edema interfascial. El ultrasonido a pie de cama puede agilizar la detección de líquido fascial grueso.",
                            "Si la duda persiste en quirófano puede realizarse una incisión exploradora sobre el área de mayor dolor o la 'prueba del dedo' (finger test): bajo anestesia se infiltra un corte de 2 cm hasta la fascia profunda; la salida de líquido turbio acuoso grisáceo fétido ('agua de lavar platos'), la ausencia de sangrado al cortar y la facilidad anormal para deslizar el dedo disecando la fascia sin resistencia confirman fascitis necrotizante.",
                            "Durante la cirugía deben tomarse siempre cultivos profundos de tejido y fascia viable en el margen (no solo hisopados superficiales) junto con hemocultivos previos al antibiótico si no retrasan el tratamiento, además de enviar una muestra de tejido a patología cuando la etiología no esté clara. Estos cultivos permitirán desescalar el esquema antimicrobiano de forma dirigida en UCI."
                        ]
                    },
                    {
                        "titulo": "Reanimación, antibioticoterapia empírica y efecto antitoxina",
                        "rotulos": [
                            "Reanimación guiada por sepsis (cristaloides)",
                            "Triple esquema empírico de amplio espectro",
                            "Clindamicina o linezolid (antitoxina)",
                            "Ajuste rápido con cultivos y vacunas"
                        ],
                        "figura": fig_png("infec-nb3-fascitis", "Interacción sinérgica de reanimación séptica, bloqueo de toxinas bacterianas y desbridamiento quirúrgico radical."),
                        "puntos": [
                            "Las NSTI cursan rápidamente con choque séptico distributivo, acidosis láctica, lesión renal aguda y coagulopatía. Se inicia de inmediato reanimación vigorosa con cristaloides balanceados según respuesta hemodinámica, sonda Foley para vigilar gasto urinario, acceso venoso adecuado, vasopresor temprano (norepinefrina) si persiste hipotensión y corrección agresiva de electrolitos y glucemia.",
                            "Según las guías IDSA 2014 y WSES 2018, el esquema antibiótico empírico IV debe cubrir simultáneamente aerobios gramnegativos, anaerobios y grampositivos incluyendo SARM. La combinación de elección es un betalactámico de amplio espectro (piperacilina-tazobactam o un carbapenémico como meropenem) MÁS cobertura anti-SARM (vancomicina ajustada a función renal, daptomicina o linezolid), iniciados idealmente en la primera hora tras la sospecha clínica y sin esperar resultados de hemocultivos.",
                            "Es indispensable añadir un agente inhibidor de síntesis proteica ribosomal —clindamicina (600–900 mg IV c/8 h) o linezolid— por su efecto antitoxina: apaga la producción de exotoxinas superantigénicas de Streptococcus grupo A y Clostridium (efecto Eagle), reduciendo la respuesta inflamatoria catastrófica y mejorando la supervivencia independientemente de la sensibilidad bacteriana aislada.",
                            "Debe recordarse también verificar el estado de inmunización antitetánica en infecciones asociadas a heridas o trauma sucio, corregir rigurosamente la hiperglucemia en pacientes diabéticos (meta 140–180 mg/dL) y brindar soporte nutricional hiperproteico temprano una vez estabilizada la sepsis para favorecer la granulación masiva tras los desbridamientos. Ningún esquema antibiótico —por potente o costoso que sea— sustituye ni compensa un desbridamiento quirúrgico insuficiente o tardío: la trombosis microvascular de la fascia impide que el fármaco alcance el tejido muerto y perpetúa la descarga masiva de citocinas y toxinas."
                        ]
                    },
                    {
                        "titulo": "Desbridamiento quirúrgico radical, second look y manejo reconstructivo",
                        "rotulos": [
                            "Meta de tiempo al quirófano (<6–12 h)",
                            "Resección radical hasta tejido sangrante",
                            "Second look obligatorio en 24–48 horas",
                            "Derivación fecal/urinaria y TPN"
                        ],
                        "puntos": [
                            "El factor pronóstico modificable más poderoso en NSTI y gangrena de Fournier es el tiempo transcurrido hasta el primer desbridamiento quirúrgico adecuado. La literatura y las guías WSES recomiendan intervenir de urgencia idealmente dentro de las primeras 6 horas (y nunca más allá de 12 horas) desde la sospecha diagnóstica, sin esperar normalización de laboratorios.",
                            "En quirófano se practica una escisión agresiva y completa de toda la piel, grasa y fascia necrótica, grisácea o fácilmente desprendible hasta exponer bordes con tejido francamente sano, rojo y con sangrado activo vivo. Quedarse corto por 'conservar piel' condena al paciente a extensión séptica letal; en la primera intervención jamás se cierra la herida, empaquetándola con gasas húmedas o apósitos absorbentes.",
                            "Una reexploración quirúrgica programada ('second look') en 24 a 48 horas es obligatoria —o antes si hay incremento de lactato, fiebre persistente, leucocitosis en ascenso o mayor requerimiento de vasopresores— ya que la trombosis microvascular continúa demarcando zonas necróticas inicialmente ocultas. Suelen requerirse de dos a cuatro lavados seriados bajo anestesia general antes de considerar la herida limpia, bien perfundida y apta para granulación dirigida o reconstrucción.",
                            "En la gangrena de Fournier extensa con contaminación fecal continua del periné o daño esfinteriano se realiza derivación fecal (colostomía derivativa o sistema de manejo fecal temporal intrarrectal en casos selectos) y, si hay estenosis o fístula uretral, cistostomía suprapúbica. Una vez controlado el foco séptico y verificada la ausencia de nueva necrosis, la terapia de presión negativa (TPN) acelera la granulación preparando el lecho para injertos de espesor parcial o colgajos reconstructivos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el primer desbridamiento por fascitis necrotizante de pared abdominal dudas si dejar un colgajo de piel violácea que no sangra al corte para facilitar el cierre futuro. ¿Cuál es la decisión correcta?",
                            "respuesta": "Resecar sin vacilar hasta tejido sano que sangre activamente. Dejar tejido desvitalizado perpetúa el foco séptico y dispara la mortalidad; la reconstrucción cutánea se resuelve después con TPN e injertos una vez salvada la vida del paciente."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de infecciones necrotizantes y gangrena de Fournier (R1)",
                    "columnas": ["Componente", "Dato clave / criterio", "Conducta obligatoria"],
                    "filas": [
                        ["Signo temprano #1", "Dolor extremo desproporcionado a la piel", "Sospechar NSTI y marcar bordes con hora"],
                        ["LRINEC (Wong 2004)", "6 labs: PCR, leucos, Hb, Na, Cr, Glu", ">=6 sospecha, >=8 alto riesgo; bajo NO descarta"],
                        ["Gangrena de Fournier", "Colles -> Dartos -> Scarpa (polimicrobiana)", "Preservar testículos (irrigación gonadal independiente)"],
                        ["Prueba del dedo", "Fascia laxa + líquido 'agua de lavar platos'", "Confirma fascitis necrotizante en quirófano"],
                        ["Antibiótico empírico", "Betalactámico amplio + anti-SARM + antitoxina", "Pip/tazo o meropenem + vanco + clindamicina IV"],
                        ["Control quirúrgico", "Desbridamiento radical ideal <6–12 h", "Resecar hasta sangrar; second look 24–48 h"]
                    ]
                },
                "banderas_rojas": [
                    "Retrasar el quirófano para solicitar una tomografía computarizada en un paciente inestable o con datos claros de fascitis necrotizante.",
                    "Descartar una infección necrotizante apoyándose únicamente en un puntaje LRINEC <6 pese a dolor desproporcionado o toxicidad sistémica.",
                    "Omitir clindamicina (o linezolid) antitoxina en el esquema empírico inicial ante sospecha de infección necrotizante.",
                    "Realizar un desbridamiento conservador dejando fascia grisácea no sangrante o cerrar primariamente la herida tras la primera cirugía."
                ],
                "perlas": [
                    "El dolor extremo desproporcionado a la apariencia superficial de la piel es el dato temprano más fiable de fascitis necrotizante.",
                    "La escala LRINEC ayuda a elevar la sospecha (>=6–8), pero su sensibilidad limitada impide usarla para descartar la enfermedad.",
                    "En la gangrena de Fournier la infección avanza por Colles, Dartos y Scarpa, pero los testículos casi siempre se salvan gracias a su irrigación gonadal.",
                    "En la 'prueba del dedo', líquido fétido 'agua de lavar platos', falta de sangrado y disección fascial sin resistencia confirman NSTI.",
                    "La clindamicina no solo mata anaerobios: bloquea la síntesis de exotoxinas bacterianas en el ribosoma, reduciendo la respuesta séptica fulminante.",
                    "Un second look quirúrgico programado en 24–48 horas forma parte inseparable del tratamiento de toda infección necrotizante."
                ]
            },
            "guion": {
                "entrada": "Cerramos el bloque cuatro con una urgencia que pone a prueba tu instinto quirúrgico: las infecciones necrotizantes de tejidos blandos y la gangrena de Fournier. Aquí las horas salvan vidas y el antibiótico jamás sustituye al bisturí.",
                "puentes": [
                    "Diferenciemos primero la celulitis y el absceso simple de los signos tempranos y tardíos de una infección necrotizante.",
                    "Revisemos la microbiología clásica y cómo interpretar la escala LRINEC sin caer en la trampa de descartar casos con puntaje bajo.",
                    "Entremos en la anatomía fascial de la gangrena de Fournier y por qué casi siempre logramos preservar ambos testículos.",
                    "Aclaremos cuándo sirve una tomografía y cómo ejecutar la prueba del dedo si persiste duda diagnóstica.",
                    "Repasemos la reanimación agresiva y el triple esquema empírico con efecto antitoxina mediante clindamicina o linezolid.",
                    "Finalicemos con el estándar de salvamento: desbridamiento radical hasta tejido sangrante, second look obligatorio y reconstrucción diferida."
                ],
                "cierre": "Cuando sospechas fascitis necrotizante, marcas la piel, arrancas triple antibiótico con clindamicina y llevas al paciente al quirófano sin demora. Tu rapidez marca la frontera entre la vida y la muerte."
            },
            "tarjetas": [
                card("¿Cuál es el signo clínico temprano más característico de la fascitis necrotizante?", "Dolor extremo desproporcionado respecto a los hallazgos cutáneos superficiales iniciales."),
                card("¿Qué dos signos clásicos sugieren infección necrotizante avanzada en el examen cutáneo?", "Ampollas hemorrágicas (bulas violáceas), crepitación gaseosa, anestesia cutánea focal o placas de necrosis oscura."),
                card("¿Qué seis parámetros de laboratorio integran la escala LRINEC de Wong (2004)?", "Proteína C reactiva (PCR), leucocitos, hemoglobina, sodio sérico, creatinina y glucosa."),
                card("¿Cómo se interpreta la puntuación LRINEC y cuál es su principal limitación clínica?", ">=6 puntos sospecha y >=8 alto riesgo; su sensibilidad es limitada (~50–70 %), por lo que un puntaje bajo NO descarta NSTI si la clínica sugiere necrosis."),
                card("¿Qué parámetro de la escala LRINEC aporta el mayor puntaje individual (4 puntos)?", "La proteína C reactiva (PCR) >=150 mg/L."),
                card("¿Cuál es la diferencia microbiológica entre fascitis necrotizante Tipo I y Tipo II?", "Tipo I es polimicrobiana sinérgica (aerobios + anaerobios, típica de Fournier y DM2); Tipo II es monomicrobiana (S. pyogenes grupo A o SARM)."),
                card("¿Por qué planos fasciales se propaga rápidamente la gangrena de Fournier hacia el abdomen?", "Por continuidad entre la fascia de Colles (periné), la fascia de Dartos (escroto/pene) y la fascia de Scarpa (pared abdominal anterior)."),
                card("¿Por qué casi siempre se preservan los testículos durante el desbridamiento de una gangrena de Fournier?", "Porque reciben irrigación directa de las arterias gonadales retroperitoneales, independientes de la circulación escrotal superficial."),
                card("¿Qué hallazgos confirman fascitis necrotizante en la 'prueba del dedo' (finger test)?", "Líquido acuoso grisáceo fétido ('agua de lavar platos'), ausencia de sangrado fascial y disección roma sin resistencia a lo largo de la fascia."),
                card("¿Por qué se añade clindamicina (o linezolid) al antibiótico empírico en infecciones necrotizantes?", "Por su efecto antitoxina ribosomal: inhibe la producción de exotoxinas superantigénicas de estreptococo y clostridios."),
                card("¿Cuál es la meta ideal de tiempo desde la sospecha hasta el primer desbridamiento quirúrgico en NSTI?", "Idealmente <6 horas (y nunca >12 horas), sin retrasar la cirugía esperando una tomografía en pacientes inestables."),
                card("¿Cuándo debe programarse obligatoriamente el second look tras el primer desbridamiento de NSTI?", "Entre las 24 y 48 horas posteriores (o antes si empeora el estado hemodinámico o el lactato).")
            ],
            "preguntas": [
                preg("Un hombre de 59 años con DM2 mal controlada refiere dolor perineal severo que le impide sentarse; la piel escrotal luce apenas edematosa con una pequeña placa violácea. TA 88/54 mmHg, FC 124 lpm, lactato 4.6 mmol/L. ¿Cuál es la prioridad absoluta?",
                     ["Solicitar tomografía abdominal con contraste y esperar el reporte definitivo", "Iniciar reanimación séptica, triple antibiótico IV (incluida clindamicina) y pasar urgentemente a quirófano para desbridamiento radical", "Administrar cefalexina oral y reevaluar en 48 horas en consulta externa", "Calcular LRINEC y suspender la cirugía si resulta <6 puntos"], 1,
                     "En un paciente inestable con sospecha clara de gangrena de Fournier la imagen retrasa el control de foco y aumenta la mortalidad; requiere reanimación, antibiótico amplio y desbridamiento inmediato."),
                preg("¿Qué combinación de antibióticos empíricos intravenosos recomiendan las guías IDSA/WSES ante sospecha de infección necrotizante de tejidos blandos?",
                     ["Amoxicilina sola en dosis bajas", "Piperacilina-tazobactam (o meropenem) + vancomicina (anti-SARM) + clindamicina (antitoxina)", "Ciprofloxacino oral + fluconazol", "Cefazolina sola como profilaxis quirúrgica"], 1,
                     "Cubre simultáneamente gramnegativos, anaerobios, grampositivos incluido SARM y apaga la síntesis de toxinas bacterianas mediante clindamicina."),
                preg("Un paciente con dolor intenso en pierna tiene PCR de 190 mg/L (4 pts), leucos de 26,500/µL (2 pts), Hb de 10.5 g/dL (2 pts), Na de 132 mEq/L (2 pts), Cr de 1.9 mg/dL (2 pts) y Glu de 210 mg/dL (1 pt). ¿Cuál es su puntaje LRINEC e interpretación?",
                     ["4 puntos — bajo riesgo, descartar fascitis", "7 puntos — riesgo intermedio, solo observación", "13 puntos — máximo riesgo muy elevado de fascitis necrotizante", "9 puntos — indica absceso cutáneo superficial simple"], 2,
                     "La suma de los seis parámetros alcanza 13/13 puntos (>=8 indica muy alto riesgo de infección necrotizante)."),
                preg("Durante un desbridamiento por gangrena de Fournier con necrosis extensa de la piel escrotal observas ambos testículos expuestos pero de aspecto rosado y vital. ¿Qué decisión quirúrgica corresponde?",
                     ["Realizar orquiectomía bilateral de rutina", "Preservar ambos testículos y protegerlos para reconstrucción diferida", "Suturarlos a la próstata", "Dejar piel necrótica alrededor para taparlos"], 1,
                     "La irrigación testicular proviene directamente de las arterias gonadales retroperitoneales, por lo que casi siempre permanecen viables y deben preservarse."),
                preg("¿Cuál es la secuencia correcta de continuidad fascial que explica el ascenso rápido de una gangrena de Fournier hacia el abdomen anterior?",
                     ["Fascia de Camper -> músculo recto -> peritoneo", "Fascia de Colles -> fascia de Dartos -> fascia de Scarpa", "Ligamento inguinal -> conducto femoral -> espacio de Retzius", "Vaina femoral -> músculo psoas -> línea arcuata"], 1,
                     "Las fascias superficiales del periné (Colles), escroto/pene (Dartos) y pared abdominal inferior (Scarpa) forman un plano continuo sin barreras."),
                preg("Un paciente con sospecha dudosa temprana de fascitis necrotizante está estable y se realiza una incisión exploradora de 2 cm en quirófano ('prueba del dedo'). ¿Qué hallazgo confirma el diagnóstico?",
                     ["Pus espeso amarillo aislado con fascia blanca nacarada muy firme", "Sangrado rojo abundante desde tejido subcutáneo normal", "Líquido acuoso grisáceo fétido ('agua de lavar platos'), ausencia de sangrado y disección roma de la fascia sin resistencia", "Seroma claro estéril sin olor"], 2,
                     "La tríada de líquido 'agua de lavar platos', falta de sangrado y fácil desprendimiento fascial al dedo es diagnóstica de fascitis necrotizante."),
                preg("¿Cuál es el manejo indicado de un absceso cutáneo glúteo simple de 4 cm, fluctuante, sin celulitis extensa ni datos de respuesta inflamatoria sistémica en un adulto sano?",
                     ["Antibióticos orales únicamente sin abrir el absceso", "Incisión y drenaje quirúrgico completo explorando lóculos (generalmente no requiere antibiótico sistémico)", "Desbridamiento radical hasta el hueso bajo anestesia general", "Compresas frías durante dos semanas"], 1,
                     "IDSA 2014 establece la incisión y drenaje como tratamiento principal del absceso cutáneo simple; el antibiótico se reserva para casos complicados o sistémicos."),
                preg("Tras un primer desbridamiento radical exitoso en fascitis necrotizante de flanco, ¿cuándo y por qué debe realizarse un second look quirúrgico?",
                     ["Solo a las 4 semanas si el paciente pide revisión estética", "Programado en 24–48 horas porque la trombosis microvascular continúa demarcando tejido necrótico no evidente en la primera cirugía", "No es necesario si ya recibió 2 dosis de vancomicina", "Únicamente si se infecta un injerto cutáneo"], 1,
                     "La reexploración en 24–48 h es obligatoria para resecar nuevas zonas que progresan a necrosis antes de cerrar o iniciar reconstrucción.")
            ],
            "caso": {
                "titulo": "Guardia crítica: dolor perineal desproporcionado en el paciente diabético",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a urgencias un hombre de 57 años con DM2 descontrolada (HbA1c 10.8 %) por 36 horas de dolor perineal y escrotal excruciante que no cede con ketorolaco. TA 92/58 mmHg, FC 122 lpm, T 38.8 °C. En la exploración ves eritema escrotal difuso, una pequeña ampolla hemorrágica y crepitación fina al palpar el periné. Sus laboratorios reportan PCR 220 mg/L, leucos 24,800/µL, Hb 11.4 g/dL, Na 129 mEq/L, Cr 2.1 mg/dL y Glu 340 mg/dL. ¿Cuál es tu conducta inmediata?",
                        "opciones": [
                            {"t": "Diagnosticar gangrena de Fournier/NSTI con LRINEC alto (>=8), marcar bordes, iniciar cristaloides, norepinefrina si requiere, piperacilina-tazobactam (o meropenem) + vancomicina + clindamicina IV y activar quirófano de urgencia sin esperar TC", "ok": True, "ir": "n2", "fb": "Acción de vida o muerte impecable: integras la clínica fulminante, la cobertura antitoxina y el control quirúrgico urgente."},
                            {"t": "Solicitar primero tomografía pélvica y valoración por urología para la mañana siguiente mientras recibe ceftriaxona sola", "ok": False, "ir": "n1", "fb": "Error mortal: la demora quirúrgica y la cobertura insuficiente permiten que la necrosis avance por Scarpa hacia el abdomen."},
                            {"t": "Realizar punción con jeringa en el escroto en urgencias y dar egreso con amoxicilina-clavulanato", "ok": False, "ir": "n1", "fb": "Inaceptable ante choque séptico incipiente, crepitación y bula hemorrágica."}
                        ]
                    },
                    "n2": {
                        "texto": "En quirófano, 90 minutos después, confirmas líquido fétido 'agua de lavar platos' y fascia de Colles/Dartos necrótica que se desprende al dedo hasta la base abdominal inferior; ambos testículos lucen rosados y turgentes. ¿Cuál es tu técnica correcta en esta primera cirugía?",
                        "opciones": [
                            {"t": "Resecar radicalmente toda piel, grasa y fascia necrótica hasta tejido rojo sangrante vivo, preservar ambos testículos, tomar cultivos profundos y empaquetar herida abierta", "ok": True, "ir": "n3", "fb": "Estándar de oro quirúrgico: eliminas todo el tejido desvitalizado salvando las gónadas y evitando cerrar un lecho séptico."},
                            {"t": "Resecar solo la ampolla hemorrágica y cerrar primariamente la piel escrotal con drenaje Penrose", "ok": False, "ir": "n2", "fb": "Control de foco fallido: dejar fascia necrótica y cerrar la piel desencadena progresión séptica fulminante."},
                            {"t": "Practicar orquiectomía bilateral preventiva aunque los testículos estén rosados y sanos", "ok": False, "ir": "n2", "fb": "Cirugía mutilante innecesaria: los testículos poseen irrigación gonadal independiente."}
                        ]
                    },
                    "n3": {
                        "texto": "El paciente pasa a UCI estabilizado con vasopresor en descenso. ¿Qué orden quirúrgica obligatoria dejas en el expediente al salir de quirófano?",
                        "opciones": [
                            {"t": "Programar second look quirúrgico en 24–48 horas (o antes si deterioro), continuar antibiótico dirigido según cultivos, valorar derivación fecal si hay contaminación perianal continua y planear TPN/reconstrucción una vez limpio el lecho", "ok": True, "ir": "fin", "fb": "Continuidad perfecta de manejo crítico en NSTI."},
                            {"t": "No volver a revisar la herida durante 7 días para evitar molestar al paciente", "ok": False, "ir": "n3", "fb": "Riesgo muy alto de necrosis progresiva inadvertida."},
                            {"t": "Suspender la clindamicina y todo antibiótico IV al terminar la primera cirugía", "ok": False, "ir": "n3", "fb": "Debe sostenerse el esquema amplio hasta estabilidad clínica, control de foco completo y ajuste microbiológico."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Reconociste la gangrena de Fournier sin retrasarte en la TC, aplicaste triple esquema antitoxina, desbridaste radicalmente preservando testículos y aseguraste el second look."
                    }
                }
            },
            "guias": [
                {"nombre": "WSES / SIS-E — 2018 consensus conference recommendations for skin and soft-tissue infections", "anio": 2018, "url": "https://doi.org/10.1186/s13017-018-0219-9"},
                {"nombre": "IDSA — Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections", "anio": 2014, "url": "https://academic.oup.com/cid/article/59/2/e10/366929"},
                {"nombre": "Wong et al. — The LRINEC score for distinguishing necrotizing fasciitis (Crit Care Med)", "anio": 2004, "url": "https://doi.org/10.1097/01.ccm.0000129486.35458.7d"}
            ],
            "estado": "educativo",
            "aprobado": None
        }
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(4, build_lessons(), anio="R1")
