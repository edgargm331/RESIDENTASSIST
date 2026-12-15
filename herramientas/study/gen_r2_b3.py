"""Generador de TyO R2 Bloque 3: Ortopedia Pediátrica I (Trauma y Cadera Infantil).
Produce apps/study/galeria/tyo-r2-b3.json, 6 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,750 palabras/tema en un solo paso).
"""
from __future__ import annotations

import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r2_helpers import card, fig_png, fig_svg, preg, save_r2_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r2-ped1-salter-harris",
        "Lesiones fisarias: Salter-Harris I a V y pronóstico",
        "Capa hipertrófica vulnerable · Remodelación vs arresto fisario · Fracturas transicionales",
        [
            ("SH I y II (75%)", "Trazo por zona hipertrófica sin cruzar la capa germinal", "SH I: separación fisaria pura (frecuente en neonatos/niños pequeños). SH II: signo de Thurston-Holland metafisario. Reducción cerrada suave antes de 7 días; excelente pronóstico."),
            ("SH III y IV (Intraarticular)", "Atraviesan la capa germinal y la superficie articular", "SH III (Tillaux en tibia distal) y SH IV (cóndilo lateral de húmero, maléolo medial): exigen reducción anatómica (<2 mm) y fijación con pines o tornillos paralelos sin cruzar la fisis."),
            ("SH V y Barra Fisaria", "Compresión axial de la zona germinal y cierre prematuro", "Diagnóstico retrospectivo por puente óseo (barra). Si la barra es <50% del área fisaria y quedan >2 años de crecimiento, resección de barra (Langenskiöld) con interposición grasa/cemento."),
            ("Transicionales de Tobillo", "Cierre asimétrico de fisis tibial distal (12-15 años)", "Cierra medial → central → posterolateral → anterolateral. Tillaux (SH III anterolateral por AITFL) y Triplanar (SH IV en 3 planos: sagital epifisario, axial fisario, coronal metafisario)."),
        ],
        nota="Nunca hagas reducciones cerradas repetidas o tardías (>7-10 días) en fisis: dañarás la capa germinal.",
    )
    write_clinical_svg(
        "r2-ped1-codo-gartland",
        "Trauma de codo pediátrico: Gartland, CRITOE y cóndilo lateral",
        "Centros de osificación · Líneas radiográficas · Algoritmo mano rosa sin pulso",
        [
            ("CRITOE y Líneas", "Capitellum 1 · Radio 3 · Interna 5 · Tróclea 7 · Olécranon 9 · Externa 11", "Línea humeral anterior debe cruzar el tercio medio del capitellum; línea radiocapitelar debe apuntar siempre al centro del capitellum en TODAS las proyecciones (descarta Monteggia)."),
            ("Gartland I a IV", "Supracondílea por extensión (98%): AIN es el nervio más lesionado", "Tipo I: yeso braquipalmar. Tipo II: reducción + 2 clavos laterales. Tipo III/IV: reducción cerrada y 2-3 clavos laterales divergentes (evitan nervio cubital; medial solo con miniabordaje)."),
            ("Mano Rosa Sin Pulso", "Perfusión capilar tibia vs isquemia blanca/fría", "Si mano blanca y fría tras reducir: exploración vascular urgente. Si mano rosa, tibia y bien perfundida sin pulso palpable: observar estrictamente 24-48 h en hospitalización con Doppler."),
            ("Cóndilo Lateral", "Salter-Harris IV (Milch II / Jakob I-III) con alto riesgo de pseudoartrosis", "Desplazamiento <2 mm: inmovilización y Rx semanal sin yeso/en 5-7 días. Desplazamiento >=2 mm o inestable: RAFI por vía lateral (Kocher) sin disecar la cara posterior (irrigación del capitellum)."),
        ],
        nota="En epicóndilo medial tras luxación de codo, busca siempre fragmento encarcelado intraarticular en la tróclea.",
    )
    write_clinical_svg(
        "r2-ped1-femur-maltrato",
        "Fémur pediátrico por edad y detección de maltrato infantil",
        "Estrategia escalonada de 0 a 16 años · Banderas rojas de trauma no accidental (TNA)",
        [
            ("0-6 meses / 6 m - 5 años", "Arnés de Pavlik (0-6 m) y yeso pelvipédico inmediato (<5 años)", "Menores de 6 meses consolidan en 3 semanas con Pavlik. De 6 meses a 5 años con acortamiento <2 cm: yeso espica precoz aceptando hasta 15° varo/valgo y 20° antecurvatum."),
            ("5-11 años / >11 años", "Clavos elásticos de titanio (TEN) vs placa submuscular vs clavo trocantérico", "5-11 años <49 kg longitud estable: TEN (80% del istmo). Inestable o >49 kg: placa puente submuscular o clavo rígido con entrada LATERAL trocantérica (jamás fosa piriforme por necrosis avascular)."),
            ("Fracturas de Alta Especificidad", "Lesión metafisaria clásica (esquina/asa de cubo) y arcos costales posteriores", "Fracturas de escápula, esternón, apófisis espinosas, fémur en niño no deambulador o húmero en <18 meses con historia inconsistente o retraso en consulta exigen activar protocolo de protección infantil."),
            ("Estudio Esquelético", "Serie ósea completa + fondo de ojo + trabajo social y notificación legal", "En menores de 2 años con sospecha de TNA: serie esquelética estándar (repetir en 2 semanas para detectar callo oculto), descartar osteogénesis imperfecta y raquitismo, y notificar obligatoriamente."),
        ],
        nota="La entrada en fosa piriforme en niños con fisis abierta lesiona la arteria circunfleja medial → NAV de cabeza femoral.",
    )
    write_clinical_svg(
        "r2-ped1-ddc-graf",
        "Displasia del desarrollo de la cadera (DDC): cribado y tratamiento",
        "Exploración neonatal · Ecografía de Graf (<4-6 meses) · Escalera terapéutica por edad",
        [
            ("Clínica y Factores (4F)", "Femenino, Primogénito, Podálico (nalgas) y Familia positiva", "Ortolani = cadera luxada que REDUCE con resalte ('clunk' en abducción). Barlow = cadera reducida que SE LUXA en aducción/pistón. Tras 3 meses predomina limitación de abducción (<60°) y Galeazzi."),
            ("Ecografía Graf (<4-6 m)", "Ángulo alfa (techo óseo >=60°) y ángulo beta (techo cartilaginoso <55°)", "Graf I normal (>=60°). Graf IIa inmadurez fisiológica (<3 m). Graf IIb (>3 m, 50-59°), IIc, D, III y IV son patológicas y requieren tratamiento activo. En >4-6 meses: Rx AP pelvis (Perkin, Hilgenreiner, Shenton)."),
            ("Arnés de Pavlik (0-6 m)", "Flexión 90-100° y abducción suave (zona segura de Ramsey)", "Éxito >90% si inicia temprano. Si no reduce a las 3-4 semanas: SUSPENDER (riesgo de 'enfermedad de Pavlik' con desgaste acetabular posterior). Hiperflexión (>120°) causa parálisis del nervio femoral."),
            ("6-18 m y >18-24 meses", "Reducción cerrada + artrografía vs reducción abierta y osteotomías", "6-18 m: reducción cerrada bajo anestesia + tenotomía de aductores + espica (zona segura, <60° abducción contra NAV). >18 m: reducción abierta (anterior Smith-Petersen) + osteotomía pélvica (Salter/Pemberton/Dega) +/- acortamiento femoral."),
        ],
        nota="El riesgo más temido del tratamiento de DDC es la necrosis avascular (NAV) por abducción forzada en posición de rana.",
    )
    write_clinical_svg(
        "r2-ped1-cadera-dolorosa",
        "Cadera dolorosa pediátrica: Sinovitis, Artritis, Perthes y SCFE",
        "Diagnóstico diferencial por edad · Criterios de Kocher · Clasificaciones de pronóstico",
        [
            ("Sinovitis vs Artritis Séptica", "Criterios de Kocher: Fiebre >38.5°, No apoya, VSG >40, Leucos >12,000 (+PCR >20)", "0-1 criterio: muy probable sinovitis transitoria (AINEs, reposo, vigilar). >=3 criterios (>93% probabilidad de artritis séptica): ecografía + artrocentesis urgente y drenaje quirúrgico en <6-12 h."),
            ("Enfermedad de Perthes", "Osteonecrosis idiopática de epífisis femoral (4-8 años, varones 4:1)", "Fases de Waldenström: inicial/necrosis, fragmentación, reosificación y residual. Pronóstico: edad (<6-8 años mejor) y Pilar Lateral de Herring (A excelente; B/C y >8 años requieren contención quirúrgica)."),
            ("Epifisiolistesis (SCFE)", "Deslizamiento metafisario sobre epífisis (adolescente 11-15 años, sobrepeso)", "Signo de Drehmann (rotación externa obligada al flexionar la cadera). Rx AP: línea de Klein no corta la epífisis; Rx axial de rana: ángulo de Southwick. Descartar hipotiroidismo/renal si <10 años o talla baja."),
            ("Estable vs Inestable (Loder)", "Capacidad de apoyar (aun con muletas) define el riesgo de NAV", "SCFE estable: fijación in situ urgente con 1 tornillo canulado perpendicular al centro de la epífisis (sin penetrar articulación). SCFE inestable (NAV 20-50%): descompresión urgente + reducción suave o Dunn modificada."),
        ],
        nota="Hasta 20% de los niños con patología de cadera (Perthes o SCFE) consultan SOLO por dolor referido en la RODILLA.",
    )
    write_clinical_svg(
        "r2-ped1-remodelacion",
        "Reglas de remodelación ósea pediátrica y fijación respetuosa",
        "Leyes de Wolff y Hueter-Volkmann · Potencial de corrección por plano y región",
        [
            ("Mayor Remodelación", "Niño pequeño (>2 años crecimiento), cerca de fisis muy activas y en plano de movimiento", "Las fisis más fértiles son húmero proximal (80%), muñeca distal (75-80%), rodilla (fémur distal 70% + tibia proximal 60%). La deformidad en flexión/extensión remodela mucho mejor que en varo/valgo."),
            ("Cero Remodelación", "Deformidad ROTACIONAL pura y fracturas intraarticulares desplazadas", "La malrotación diafisaria (ej. antebrazo o tibia) y los escalones intraarticulares NO remodelan: requieren reducción anatómica o alineación rotacional exacta en el momento inicial."),
            ("Fenómeno de Cozen y Sobrecrecimiento", "Valgo progresivo en tibia proximal y sobrecrecimiento femoral (1-1.5 cm)", "En metáfisis proximal de tibia pediátrica, el estímulo medial asimétrico genera valgo progresivo (Cozen) durante 12-18 meses. En fémur (2-10 años) existe sobrecrecimiento esperado de 1-1.5 cm tras fractura."),
            ("Principios de Fijación Pediátrica", "Clavos lisos si cruzan fisis, tornillos paralelos y respeto del periostio", "Si necesitas cruzar una fisis usa agujas de Kirschner lisas en un solo intento (nunca tornillos roscados cruzándola). Conserva el manguito perióstico grueso: acelera la consolidación y actúa como bisagra."),
        ],
        nota="El niño no es un adulto pequeño: su periostio grueso, fisis abiertas y capacidad biológica cambian cada decisión.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Biología del hueso inmaduro y lesiones fisarias
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped1-hueso-inmaduro-fisis",
            "titulo": "Biología del hueso inmaduro y lesiones fisarias",
            "anio": "R2",
            "bloque": 3,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Biología ósea pediátrica y clasificación de Salter-Harris",
            "minutos": 18,
            "preguntaInicial": "Un niño de 11 años llega 16 días después de una fractura Salter-Harris II de radio distal con 22° de angulación dorsal: ¿por qué forzar una reducción cerrada tardía es mucho más peligroso que aceptar y vigilar la remodelación?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "objetivo": "Dominar la histología y biomecánica del hueso inmaduro, clasificar y tratar lesiones fisarias (Salter-Harris I–V y fracturas transicionales de tobillo), predecir la remodelación ósea y prevenir o tratar el arresto fisario.",
                "secciones": [
                    {
                        "titulo": "Diferencias anatómicas, biomecánicas y biológicas del hueso pediátrico",
                        "rotulos": [
                            "Periostio grueso, hueso poroso y patrones exclusivos pediátricos",
                            "Crecimiento longitudinal y contribución asimétrica de las fisis",
                            "Leyes de Wolff y Hueter-Volkmann aplicadas a ortopedia infantil",
                        ],
                        "puntos": [
                            "El esqueleto inmaduro difiere del adulto en tres propiedades físicas que dictan tanto el patrón de fractura como su tratamiento: primero, el hueso cortical infantil tiene menor densidad mineral, canales de Havers más amplios y mayor porosidad, lo cual absorbe energía antes de romperse y genera fracturas incompletas exclusivas de la infancia como la deformación plástica (arqueamiento sin línea cortical visible), la fractura en rodete o torus (compresión metafisaria cortical estable) y la fractura en tallo verde (tensión en una cortical con cortical opuesta intacta). Segundo, el periostio pediátrico es mucho más grueso, vascularizado y fácil de despegar, pero rara vez se desgarra circunferencialmente; actúa como una bisagra biológica que estabiliza la reducción cerrada y genera callo exuberante en tres a seis semanas.",
                            "El crecimiento longitudinal ocurre en las placas fisarias mediante osificación endocondral, pero su aportación es altamente asimétrica entre los extremos de un mismo hueso largo. Una regla mnemotécnica esencial para el R2 es 'hacia el codo voy, de la rodilla huyo': en el miembro superior las fisis más activas se alejan del codo (húmero proximal aporta el 80% del crecimiento humeral; radio y cúbito distales aportan el 75–80% del antebrazo), mientras que en el miembro inferior las fisis más activas rodean la rodilla (fémur distal aporta el 70% del crecimiento femoral —unos 9 mm/año— y tibia proximal aporta el 55–60% del tibial —unos 6 mm/año—). Conocer estos porcentajes explica por qué una barra fisaria en fémur distal produce discrepancias catastróficas mientras que en radio proximal apenas repercute en la longitud.",
                            "Dos leyes mecánicas gobiernan la respuesta del hueso en crecimiento: la ley de Wolff establece que el hueso remodela su arquitectura trabecular y cortical en respuesta a las cargas mecánicas que recibe, corrigiendo angulaciones a lo largo del tiempo; y el principio de Hueter-Volkmann dicta que la compresión excesiva sostenida sobre una fisis frena el crecimiento endocondral mientras que la descarga relativa lo acelera, fundamento tanto de la progresión de deformidades (como Blount o escoliosis) como del tratamiento quirúrgico mediante crecimiento guiado (hemiepifisiodesis temporal con placas en ocho).",
                        ],
                        "figura": fig_png("bases-nb3-consolidacion", "Biología de la osificación endocondral y consolidación acelerada mediada por el manguito perióstico grueso en el esqueleto inmaduro."),
                    },
                    {
                        "titulo": "Histología de la fisis, irrigación epifisaria y vulnerabilidad mecánica",
                        "rotulos": [
                            "Cuatro zonas histológicas y el plano de fractura en la zona hipertrófica",
                            "Anillo pericondral de LaCroix y surco de Ranvier",
                            "Irrigación epifisaria frente a metafisaria y riesgo de necrosis",
                        ],
                        "puntos": [
                            "Microscópicamente, la placa de crecimiento se organiza desde la epífisis hacia la metáfisis en cuatro capas funcionales bien diferenciadas: la zona de reserva o germinal (almacén de condrocitos madre y matriz rica en colágeno tipo II, nutrida desde la epífisis), la zona proliferativa (columnas ordenadas de condrocitos en mitosis activa responsables del crecimiento longitudinal, muy sensible a hipoxia e isquemia), la zona hipertrófica (subdividida en maduración, degeneración y calcificación provisional, donde las células aumentan cinco veces de tamaño y la matriz se vuelve escasa) y la esponjosa primaria metafisaria donde invaden los vasos capilares y osteoblastos.",
                            "La zona hipertrófica —específicamente su capa de calcificación provisional— es el eslabón mecánicamente más débil de toda la fisis porque posee gran volumen celular y poca matriz extracelular colágena; por ello, las fuerzas de cizallamiento de las fracturas Salter-Harris I y II atraviesan este plano dejando íntegras las capas germinal y proliferativa adheridas a la epífisis. Por fuera, la fisis queda rodeada por dos estructuras periféricas vitales: el surco de osificación de Ranvier (que aporta condrocitos para el crecimiento en anchura) y el anillo fibroso pericondral de LaCroix (que brinda estabilidad mecánica contra el cizallamiento; su lesión por quemaduras, infección o traumatismo abierto desencadena barras periféricas muy angulantes).",
                            "La irrigación arterial de la fisis proviene de tres fuentes independientes: las arterias epifisarias (que nutren exclusivamente las zonas de reserva y proliferativa), las arterias metafisarias (que forman asas terminales en la zona de calcificación provisional sin cruzar hacia la epífisis después de los dieciocho meses de edad) y los vasos pericondrales. Cuando una fractura luxa o separa completamente una epífisis cuya irrigación cruza el cuello intraarticular —como la cabeza femoral proximal o la cabeza radial—, el riesgo de necrosis avascular epifisaria es elevado incluso si el trazo respetó la capa germinal.",
                        ],
                        "figura": fig_svg("r2-ped1-salter-harris", "Correlación entre las zonas histológicas de la fisis, la clasificación de Salter-Harris I a V y el riesgo de barra fisaria."),
                    },
                    {
                        "titulo": "Clasificación de Salter-Harris (I a V) y su correlación clínica directa",
                        "rotulos": [
                            "Salter-Harris I y II: patrones extraarticulares de buen pronóstico",
                            "Salter-Harris III y IV: fracturas intraarticulares que cruzan la capa germinal",
                            "Salter-Harris V y la variante VI de Rang (anillo pericondral)",
                        ],
                        "puntos": [
                            "La clasificación de Salter-Harris sigue siendo el lenguaje universal del trauma fisario porque correlaciona el trazo anatómico con el pronóstico de crecimiento (mnemotecnia S-A-L-T-E-R). El tipo I (Straight across, ~6–8%) separa la epífisis de la metáfisis a través de la zona hipertrófica sin fragmento óseo; cuando no está desplazado las radiografías pueden parecer normales, por lo que el diagnóstico es CLÍNICO ante dolor puntual exquisito sobre la fisis (clásico en maléolo lateral del niño, que nunca debe catalogarse a la ligera como 'esguince simple'). El tipo II (Above, ~75%, el más frecuente) cruza la fisis y sale por la metáfisis llevando un fragmento triangular metafisario llamado signo de Thurston-Holland; el periostio intacto del lado del fragmento facilita la reducción cerrada suave.",
                            "El tipo III (Lower, ~8–10%) recorre la fisis y gira hacia la epífisis alcanzando la superficie articular; el ejemplo paradigmático es la fractura de Tillaux en la tibia distal. El tipo IV (Through everything, ~10%) atraviesa verticalmente la metáfisis, toda la placa fisaria (incluida la capa germinal) y la epífisis hasta la articulación; los ejemplos clásicos son la fractura del cóndilo lateral del húmero y la fractura del maléolo medial infantil. Tanto el tipo III como el IV tienen doble amenaza: incongruencia articular (artrosis precoz) y contacto directo entre hueso metafisario y epifisario que genera un puente óseo (barra fisaria). Por eso exigen reducción anatómica (<1–2 mm) habitualmente quirúrgica.",
                            "El tipo V (ERasure / crush, <1%) resulta de una compresión axial severa que aplasta la zona germinal; sus radiografías iniciales suelen lucir normales y el diagnóstico se establece meses después al observar cierre fisario prematuro, acortamiento o deformidad angular progresiva. Mercer Rang añadió el tipo VI para describir la avulsión periférica del anillo pericondral de LaCroix (por ejemplo, lesión por podadora o quemadura eléctrica en el tobillo), que forma con altísima frecuencia una barra periférica con angulación rápida en varo o valgo.",
                        ],
                        "figura": fig_svg("r2-ped1-salter-harris", "Esquema práctico de Salter-Harris I a V diferenciando trazos por zona hipertrófica frente a trazos que cruzan la zona germinal."),
                        "ejercicio": {
                            "pregunta": "Un niño de 9 años sufre caída con inversión forzada de tobillo. La radiografía AP y lateral es normal, pero presenta edema localizado y dolor puntual exquisito exactamente sobre la fisis distal del peroné (no sobre el ligamento peroneoastragalino anterior). ¿Cuál es el diagnóstico más probable y su manejo?",
                            "respuesta": "Fractura Salter-Harris tipo I no desplazada del peroné distal (los ligamentos en el niño son más resistentes que la fisis). Se inmoviliza 3–4 semanas con bota corta de yeso o férula removible y control clínico/radiográfico.",
                        },
                    },
                    {
                        "titulo": "Reglas técnicas de reducción y fijación en fracturas fisarias",
                        "rotulos": [
                            "Ventana de tiempo de 7 a 10 días y prohibición de remanipulaciones bruscas",
                            "Principios de osteosíntesis respetuosa con la placa de crecimiento",
                            "Tratamiento de las fracturas en rodete, tallo verde y deformación plástica",
                        ],
                        "puntos": [
                            "La regla de oro en lesiones Salter-Harris I y II desplazadas es realizar UNA sola reducción cerrada suave bajo sedación adecuada con tracción axial previa antes de corregir la angulación, evitando raspar la epífisis contra el borde metafisario dentado. Si la fractura lleva más de siete a diez días de evolución, ya existe callo fibroso y vascularización incipiente: intentar una reducción cerrada forzada tardía destroza la capa germinal y produce arresto fisario seguro. En ese escenario, en tipos I y II es preferible aceptar la deformidad y confiar en la remodelación (o hacer una osteotomía correctora tardía lejos de la fisis), mientras que en tipos III y IV intraarticulares se realiza reducción abierta cuidadosa.",
                            "Cuando se requiere osteosíntesis en una fractura fisaria, la fijación debe respetar rigurosamente la placa de crecimiento: en Salter-Harris III y IV la técnica ideal consiste en colocar tornillos canulados paralelos a la fisis —exclusivamente dentro de la epífisis y/o exclusivamente en la metáfisis— logrando compresión interfragmentaria del cartílago articular sin atravesar la placa. Si la anatomía obliga a cruzar la fisis (como en húmero proximal, fémur proximal o cóndilo lateral pequeño), utiliza únicamente agujas de Kirschner LISAS (nunca roscadas), del menor calibre eficaz, en dirección perpendicular y central si es posible, en un solo paso sin múltiples perforaciones, y retíralas en tres a cuatro semanas.",
                            "No sobretrates las fracturas incompletas estables: una fractura en rodete (torus) de radio distal es mecánicamente estable, nunca se desplaza y múltiples ensayos clínicos aleatorizados (incluido el estudio FORCE) demuestran que una férula removible de muñeca durante tres semanas ofrece igual curación, mejor confort y menor costo que un yeso circunferencial sin necesidad de radiografías seriadas. En contraste, las fracturas en tallo verde de antebrazo con angulación significativa requieren completar suavemente la cortical intacta o lograr un moldeo en tres puntos impecable para evitar la reangulación en el yeso; y la deformación plástica del antebrazo mayor de quince a veinte grados en niños mayores de seis años limita la pronosupinación y debe reducirse aplicando fuerza lenta y sostenida durante tres a cinco minutos sobre un fulcro acolchado.",
                        ],
                        "figura": fig_png("ao-yesos-material", "Inmovilización anatómica con moldeo en tres puntos y respeto de la circulación en fracturas pediátricas estables."),
                    },
                    {
                        "titulo": "Fracturas transicionales del tobillo adolescente: Tillaux y Triplanar",
                        "rotulos": [
                            "Secuencia fisiológica asimétrica de cierre de la fisis tibial distal",
                            "Fractura de Tillaux juvenil (Salter-Harris III anterolateral)",
                            "Fractura triplanar (Salter-Harris IV en tres planos) y valor de la TC",
                        ],
                        "puntos": [
                            "Entre los doce y quince años (antes en niñas que en niños), la fisis distal de la tibia no se fusiona de golpe, sino que sigue una secuencia asimétrica predecible durante dieciocho meses conocida como la joroba de Kump: comienza a cerrarse en la región anteromedial/central, progresa hacia medial, después hacia posterolateral y deja abierta al final la esquina anterolateral. Esta ventana de cierre parcial explica las llamadas 'fracturas transicionales del tobillo adolescente', donde una fuerza de rotación externa arranca los sectores aún abiertos mientras los ya fusionados actúan como bisagra rígida.",
                            "La fractura de Tillaux juvenil ocurre cuando toda la fisis tibial distal ya cerró excepto el cuadrante anterolateral; una rotación externa del pie tensa el ligamento tibioperoneo anteroinferior (AITFL), que avulsiona el fragmento epifisario anterolateral generando una Salter-Harris tipo III pura. La fractura triplanar ocurre unos meses antes, cuando solo cerró la región anteromedial pero permanecen abiertas tanto la porción anterolateral como la posterior: el trazo se extiende en los tres planos ortogonales —sagital en la epífisis (visto en la AP), axial a lo largo de la fisis y coronal en la metáfisis posterior (visto en la lateral)—, lo que la convierte en una lesión Salter-Harris tipo IV funcional.",
                            "Ante cualquier sospecha de Tillaux o fractura triplanar, solicita SIEMPRE tomografía computarizada con reconstrucciones axiales y coronales antes de decidir el manejo, pues las radiografías simples subestiman el escalón articular hasta en un cincuenta por ciento. El umbral quirúrgico estándar es un desplazamiento o brecha articular mayor de dos milímetros (aunque algunos autores reducen incluso más de 1–2 mm en adolescentes activos): en Tillaux suele lograrse reducción cerrada por rotación interna o percutánea con pinza de puntas y fijación con un tornillo canulado epifisario paralelo a la fisis; en fracturas triplanares que no reducen anatómicamente por vía cerrada (por interposición perióstica), se realiza reducción abierta anterolateral directa y tornillos paralelos epifisario y metafisario.",
                        ],
                        "figura": fig_png("inf-nb3-tobillo-orif", "Fijación anatómica con tornillos paralelos a la fisis para restaurar la congruencia articular exacta (<2 mm) en fracturas transicionales de tobillo."),
                        "ejercicio": {
                            "pregunta": "En una adolescente de 13 años con fractura de tobillo que parece Salter-Harris III en la proyección AP y Salter-Harris II en la proyección lateral, ¿qué lesión debes diagnosticar y qué estudio es obligatorio antes de tratarla?",
                            "respuesta": "Una fractura triplanar (equivalente a Salter-Harris IV en tres planos). Es obligatorio realizar tomografía computarizada (TC) para cuantificar el escalón articular y definir si requiere reducción y fijación (>=2 mm de desplazamiento).",
                        },
                    },
                    {
                        "titulo": "Leyes de remodelación ósea pediátrica y fenómenos propios del crecimiento",
                        "rotulos": [
                            "Los cuatro factores que predicen cuánta angulación va a remodelar",
                            "Lo que NUNCA remodela: malrotación y escalón intraarticular",
                            "Fenómeno de Cozen y sobrecrecimiento postfractura del fémur",
                        ],
                        "puntos": [
                            "Aceptar una reducción imperfecta en un niño sin saber si remodelará es temerario, pero operar una angulación que habría corregido sola en doce meses también es un error. La capacidad de remodelación depende de cuatro variables concretas: primera, la edad biológica y el tiempo de crecimiento remanente (al menos dos años de crecimiento abierto para remodelación sustancial); segunda, la cercanía a una fisis muy fértil (una angulación de cuarenta grados en el húmero proximal de un niño de siete años remodela por completo, mientras que quince grados en la diáfisis media del antebrazo de un niño de doce años permanecerán fijos); tercera, el plano de la deformidad (las angulaciones en el plano de movimiento articular —flexión/extensión— remodelan mucho mejor que en varo/valgo); y cuarta, la alineación rotacional.",
                            "Graba a fuego las dos excepciones absolutas que NO remodelan jamás en el esqueleto infantil: la deformidad rotacional pura (por ejemplo, malrotación de dedos que se cruzan al cerrar el puño, malrotación en antebrazo que bloquea la supinación o rotación externa en tibia) y los escalones intraarticulares desplazados. Por ello, al revisar un yeso de antebrazo, tibia o mano pediátrica, controla con lupa el eje rotacional desde el primer día.",
                            "Dos fenómenos paradójicos del crecimiento exigen advertir a los padres por escrito desde la primera consulta: el fenómeno de Cozen, que consiste en una deformidad progresiva en valgo de la tibia proximal tras una fractura metafisaria simple (incluso no desplazada) en niños de dos a ocho años por sobreestimulación medial asimétrica o interposición de la pata de ganso —se observa expectantemente durante doce a veinticuatro meses porque la gran mayoría corrige espontáneamente sin cirugía temprana—, y el sobrecrecimiento longitudinal del fémur tras una fractura diafisaria en niños de dos a diez años (habitualmente de 1 a 1.5 cm por hiperemia fisaria), razón por la cual se tolera e incluso conviene dejar un cabalgamiento de un centímetro en yesos pelvipédicos.",
                        ],
                        "figura": fig_svg("r2-ped1-remodelacion", "Factores que determinan la remodelación ósea infantil, deformidades que no corrigen y fenómeno de Cozen."),
                    },
                    {
                        "titulo": "Arresto fisario, clasificación de barras y estrategias de reconstrucción",
                        "rotulos": [
                            "Detección precoz con líneas de detención de Park-Harris y RM",
                            "Clasificación topográfica de barras (central, periférica y lineal)",
                            "Algoritmo de tratamiento: resección de Langenskiöld, epifisiodesis y alargamiento",
                        ],
                        "puntos": [
                            "Todo niño que sufrió una fractura Salter-Harris de riesgo (tipos III, IV, V o tipo II de fémur distal y tibia distal, donde el arresto fisario alcanza hasta el 30–50%) debe ser seguido radiográficamente a los seis y doce meses buscando signos tempranos de cierre prematuro. Un aliado sutil pero poderosísimo son las líneas de detención del crecimiento de Park-Harris (finas líneas transversales radiodensas metafisarias que aparecen tras un episodio de estrés o fractura): si la línea se aleja de manera PARALELA a la fisis conforme el niño crece, la fisis está sana; si la línea converge o queda anclada en un punto contra la placa de crecimiento, existe una barra fisaria incipiente que debe mapearse de inmediato con resonancia magnética o TC.",
                            "Según su geometría en el mapeo por resonancia magnética, las barras fisarias se clasifican en tres patrones con impacto mecánico diferente: barras periféricas (situadas en el borde de la fisis, provocan angulación rápida y progresiva en varo, valgo, recurvatum o procurvatum), barras centrales (en el núcleo de la fisis, producen acortamiento puro y deformidad 'en tienda de campaña' de la metáfisis al seguir creciendo los bordes) y barras lineales (típicas tras Salter-Harris III o IV mal reducidas, atraviesan de un borde a otro).",
                            "El tratamiento del arresto fisario depende de dos cifras decisivas: el porcentaje de área fisaria ocupada por el puente óseo y el crecimiento remanente estimado. Si la barra ocupa menos del cincuenta por ciento de la fisis y el paciente tiene más de dos años de crecimiento remanente (al menos dos centímetros de crecimiento esperado en esa fisis), se indica la resección quirúrgica de la barra (técnica de Langenskiöld) con fresado bajo visión directa hasta ver cartílago fisario brillante circunferencial e interposición de injerto graso autólogo o cemento acrílico de baja densidad para evitar que el puente se vuelva a formar. Si la barra supera el cincuenta por ciento o queda poco crecimiento, se completa la epifisiodesis de la fisis afectada (para frenar la angulación), combinada según la discrepancia predicha con epifisiodesis contralateral (<5 cm proyectados) u osteotomía correctora con distracción osteogénica (>5 cm).",
                        ],
                        "figura": fig_png("bases-nb3-remodelacion", "Remodelación adaptativa y vigilancia de la simetría de las líneas de Park-Harris frente a la formación de puentes óseos fisarios."),
                    },
                ],
                "guias": [
                    {"texto": "AAOS / POSNA — Principios de fracturas fisarias y remodelación pediátrica", "url": "https://www.aaos.org/quality/quality-programs/pediatric-programs/"},
                    {"texto": "AO Surgery Reference — Pediatric Trauma Modules & Physeal Injuries", "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/pediatric-trauma"},
                    {"texto": "PubMed — FORCE Randomized Clinical Trial (Torus Fractures of the Distal Radius)", "url": "https://pubmed.ncbi.nlm.nih.gov/35779557/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Qué capa histológica de la fisis es mecánicamente más débil y por dónde pasan las Salter-Harris I y II?", "La zona hipertrófica (específicamente la capa de calcificación provisional), dejando íntegras las capas germinal y proliferativa adheridas a la epífisis."),
                card(2, "¿Qué porcentaje del crecimiento longitudinal aportan el húmero proximal, el radio distal, el fémur distal y la tibia proximal?", "Húmero proximal 80%, radio distal 75–80%, fémur distal 70% y tibia proximal 55–60% ('hacia el codo voy, de la rodilla huyo')."),
                card(3, "¿Qué es el signo de Thurston-Holland y a qué tipo de Salter-Harris corresponde?", "El fragmento triangular metafisario que permanece unido a la epífisis en una fractura Salter-Harris tipo II (la más frecuente, ~75%)."),
                card(4, "¿Qué dos estructuras periféricas rodean la fisis y qué provoca su lesión (Salter-Harris VI de Rang)?", "El surco de osificación de Ranvier (crecimiento en anchura) y el anillo pericondral de LaCroix (estabilidad); su lesión genera barras periféricas muy angulantes."),
                card(5, "¿Cuál es la diferencia esencial de manejo entre Salter-Harris I/II y III/IV?", "SH I y II suelen tratarse con reducción cerrada suave precoz (<7 días); SH III y IV cruzan capa germinal y articulación, por lo que exigen reducción anatómica (<1–2 mm) y fijación paralela a la fisis."),
                card(6, "¿Por qué está contraindicada la reducción cerrada forzada en una Salter-Harris II con más de 7–10 días de evolución?", "Porque el callo fibroso incipiente hace que la manipulación raspe y destruya la capa germinal, provocando arresto fisario; es preferible dejar remodelar o hacer osteotomía tardía."),
                card(7, "¿Qué es la fractura de Tillaux juvenil y qué ligamento la avulsiona?", "Una fractura Salter-Harris III del cuadrante anterolateral de la tibia distal en adolescentes (12–15 años) causada por tracción del ligamento tibioperoneo anteroinferior (AITFL) en rotación externa."),
                card(8, "¿En qué tres planos se extiende una fractura triplanar de tobillo y qué estudio es obligatorio?", "Sagital en epífisis, axial en la fisis y coronal en la metáfisis posterior (funcionalmente Salter-Harris IV); la TC es obligatoria para medir el escalón articular (>=2 mm es quirúrgico)."),
                card(9, "¿Qué dos deformidades NO remodelan nunca en el esqueleto infantil?", "La deformidad rotacional pura y los escalones intraarticulares desplazados."),
                card(10, "¿Qué es el fenómeno de Cozen y cuál es su manejo inicial?", "Deformidad progresiva en valgo de la tibia proximal tras una fractura metafisaria simple en niños de 2–8 años; se maneja inicialmente con observación 12–24 meses porque suele remodelar sola."),
                card(11, "¿Cómo se interpretan las líneas de Park-Harris en el seguimiento tras una fractura fisaria?", "Si la línea transversal metafisaria corre paralela a la fisis, el crecimiento es simétrico; si converge o queda anclada a la fisis, indica barra fisaria incipiente."),
                card(12, "¿Cuándo está indicada la resección de una barra fisaria (procedimiento de Langenskiöld)?", "Cuando la barra ocupa <50% del área fisaria en RM/TC y el niño conserva >2 años de crecimiento remanente, interponiendo grasa autóloga o cemento."),
            ],
            "preguntas": [
                preg(1, "Un niño de 8 años sufre caída sobre la muñeca y presenta una fractura metafisaria compresiva en rodete (torus) de radio distal sin desplazamiento cortical completo. Según la evidencia clínica actual (estudio FORCE), ¿cuál es el tratamiento óptimo?", [
                    ("Férula removible de muñeca durante 3 semanas con control sintomático sin necesidad de radiografías seriadas.", True, "Correcto: las fracturas en rodete son estables, consolidan sin desplazarse y la férula removible iguala resultados al yeso con mayor comodidad."),
                    ("Yeso braquipalmar por encima del codo durante 6 semanas con control radiográfico semanal.", False, "Sobretratamiento innecesario que añade rigidez y morbilidad en una lesión intrínsecamente estable."),
                    ("Reducción cerrada bajo anestesia general y fijación con dos agujas de Kirschner.", False, "Jamás se indica cirugía ni manipulación en una fractura en rodete."),
                    ("Inmovilización con vendaje elástico y deporte de contacto inmediato.", False, "Requiere protección básica 2–3 semanas para confort y evitar un nuevo golpe sobre hueso debilitado."),
                ]),
                preg(2, "¿En cuál de las siguientes zonas histológicas de la placa de crecimiento ocurre el plano de cizallamiento típico de las fracturas Salter-Harris I y II?", [
                    ("Zona hipertrófica (capa de calcificación provisional).", True, "Correcto: el gran volumen celular y la escasa matriz extracelular la convierten en la zona mecánicamente más débil, preservando la zona germinal."),
                    ("Zona de reserva o germinal.", False, "La zona germinal permanece adherida a la epífisis en SH I y II; su daño ocurre en SH III, IV y V."),
                    ("Zona proliferativa superior.", False, "Está protegida por encima de la zona hipertrófica junto con la epífisis."),
                    ("Anillo fibroso pericondral de LaCroix exclusivamente.", False, "La lesión del anillo periférico corresponde al tipo VI de Rang."),
                ]),
                preg(3, "Un niño de 11 años llega a consulta 16 días después de una fractura Salter-Harris II de radio distal con angulación dorsal de 22 grados, sin déficit neurovascular. ¿Cuál es la conducta más segura?", [
                    ("Aceptar la posición actual, inmovilizar hasta consolidar y permitir la remodelación fisiológica del radio distal.", True, "Correcto: pasados 7–10 días una remanipulación brusca lesiona la capa germinal; además el radio distal (75–80% del crecimiento) en plano sagital remodela notablemente."),
                    ("Realizar reducción cerrada enérgica bajo anestesia general para corregir los 22 grados.", False, "Una manipulación tardía sobre callo incipiente conlleva altísimo riesgo de barra fisaria."),
                    ("Colocar tornillos canulados transfisarios para comprimir el fragmento de Thurston-Holland.", False, "Los tornillos roscados jamás deben cruzar una fisis abierta."),
                    ("Realizar epifisiodesis inmediata del cúbito distal para igualar ambos huesos.", False, "Totalmente innecesario ante una lesión con potencial de remodelación intacto."),
                ]),
                preg(4, "Una adolescente de 14 años sufre traumatismo de tobillo en rotación externa. La TC muestra un trazo epifisario sagital anterolateral puro sin componente metafisario y un escalón articular de 3.5 mm. ¿Qué fractura es y cómo se trata?", [
                    ("Fractura de Tillaux juvenil (Salter-Harris III); reducción anatómica (cerrada o abierta) y fijación con tornillo epifisario paralelo a la fisis.", True, "Correcto: desplazamiento >=2 mm en Tillaux exige reducción anatómica y tornillo exclusivamente epifisario sin violar la fisis restante."),
                    ("Fractura triplanar (Salter-Harris IV); yeso corto sin carga durante 6 semanas.", False, "No tiene componente metafisario posterior y 3.5 mm de escalón articular exige cirugía."),
                    ("Fractura de Bosworth; reducción cerrada de urgencia sin osteosíntesis.", False, "Bosworth es una luxación irreductible del peroné detrás de la tibia."),
                    ("Fractura Salter-Harris I de peroné; bota walker y apoyo inmediato.", False, "La lesión descrita afecta la epífisis anterolateral de la tibia."),
                ]),
                preg(5, "¿Cuál de las siguientes deformidades postfractura en un niño de 6 años tiene MENOR capacidad de remodelación espontánea?", [
                    ("Deformidad rotacional pura de 25 grados en la diáfisis del antebrazo.", True, "Correcto: las deformidades rotacionales puras y los escalones intraarticulares prácticamente NO remodelan."),
                    ("Angulación de 30 grados en el plano de flexo-extensión en la metáfisis proximal del húmero.", False, "El húmero proximal aporta el 80% del crecimiento y remodela angulaciones incluso mayores a los 6 años."),
                    ("Cabalgamiento de 1 cm en una fractura diafisaria de fémur.", False, "El sobrecrecimiento esperado de 1–1.5 cm en fémur compensa ese cabalgamiento."),
                    ("Angulación dorsal de 20 grados en la metáfisis distal del radio.", False, "El radio distal aporta el 75–80% del crecimiento y la deformidad está en el plano de movimiento."),
                ]),
                preg(6, "Un niño de 4 años sufrió hace 8 meses una fractura metafisaria proximal simple no desplazada de tibia, tratada con yeso y consolidada. Ahora los padres notan que la rodilla se está inclinando progresivamente en valgo. ¿Cuál es el fenómeno y la primera conducta?", [
                    ("Fenómeno de Cozen; explicar a los padres y observar durante 12–24 meses porque suele remodelar espontáneamente.", True, "Correcto: el valgo postfractura metafisaria proximal tibial en niños pequeños suele alcanzar su pico al año y corregir solo; la osteotomía temprana recurre con frecuencia."),
                    ("Enfermedad de Blount infantil; osteotomía valguizante inmediata.", False, "Blount produce tibia vara, no valgo, y no es secundario a fractura metafisaria."),
                    ("Pseudoartrosis congénita de tibia; amputación de Syme.", False, "La fractura ya consolidó y la pseudoartrosis congénita cursa con arqueamiento anterolateral y fractura patológica."),
                    ("Barra fisaria central; resección de Langenskiöld de urgencia.", False, "El patrón de Cozen es un sobrecrecimiento medial asimétrico, no una barra central."),
                ]),
                preg(7, "Diez meses después de una fractura Salter-Harris IV de fémur distal en un niño de 8 años, la radiografía muestra que la línea de Park-Harris se encuentra anclada al borde lateral de la fisis, y la RM confirma una barra periférica que ocupa el 28% del área fisaria. ¿Cuál es el tratamiento de elección?", [
                    ("Resección quirúrgica de la barra fisaria (Langenskiöld) con interposición de grasa autóloga o cemento.", True, "Correcto: barra <50% del área fisaria con >2 años de crecimiento remanente es la indicación clásica de resección e interposición."),
                    ("Completar la epifisiodesis de todo el fémur distal de inmediato.", False, "A los 8 años destruiría el 70% del crecimiento femoral restante creando una discrepancia masiva evitable."),
                    ("Observación clínica hasta el final del crecimiento sin estudios.", False, "Una barra periférica lateral en fémur distal a los 8 años generará un genu valgo severo progresivo."),
                    ("Colocar un clavo endomedular rígido cruzando la fisis.", False, "Empeoraría el arresto fisario por completo."),
                ]),
                preg(8, "Si necesitas fijar una fractura fisaria inestable atravesando temporalmente la placa de crecimiento en un niño de 7 años, ¿qué principio técnico reduce al máximo el riesgo de crear una barra fisaria iatrogénica?", [
                    ("Usar agujas de Kirschner lisas de pequeño calibre en un solo intento, lo más perpendiculares posible, y retirarlas en 3–4 semanas.", True, "Correcto: los pines lisos finos colocados en un único paso perpendicular producen daño mínimo (<7% de área fisaria) y rara vez provocan cierre."),
                    ("Usar tornillos esponjosos roscados de 4.5 mm cruzando la fisis y dejarlos de por vida.", False, "Los tornillos roscados a través de la fisis producen epifisiodesis directa."),
                    ("Realizar múltiples perforaciones guía hasta conseguir el trayecto perfecto.", False, "Las pasadas repetidas de broca o clavo multiplican el riesgo de puente óseo."),
                    ("Colocar una placa puente con tornillos epifisarios y metafisarios por 18 meses.", False, "Una placa rígida que puentea una fisis abierta bloquea el crecimiento longitudinal."),
                ]),
            ],
            "caso": {
                "titulo": "Adolescente de 13 años con fractura transicional de tobillo",
                "intro": "Un varón de 13 años cae jugando futbol con el pie fijo y rotación externa forzada del tobillo derecho. Presenta aumento de volumen anterolateral y dolor intenso sin heridas abiertas.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La radiografía AP muestra un trazo vertical en la epífisis tibial distal (aspecto Salter-Harris III) y la proyección lateral sugiere un fragmento triangular metafisario posterior (aspecto Salter-Harris II). ¿Cuál es el paso diagnóstico imprescindible antes de definir el plan?",
                        "opciones": [
                            {"t": "Solicitar tomografía computarizada (TC) de tobillo con reconstrucciones axiales y coronales para mapear la fractura triplanar y medir el escalón articular.", "ok": True, "next": "n2", "fb": "Exacto: una lesión con aspecto SH III en AP y SH II en lateral es una fractura triplanar, y la TC es indispensable para cuantificar el desplazamiento intraarticular."},
                            {"t": "Colocar bota corta de yeso sin TC porque en la lateral parece una Salter-Harris II benigna.", "ok": False, "next": "n1", "fb": "Las radiografías simples subestiman hasta la mitad de los escalones intraarticulares en fracturas triplanares."},
                            {"t": "Solicitar gammagrafía ósea y diferir la valoración 10 días.", "ok": False, "next": "n1", "fb": "La gammagrafía no evalúa geometría articular y retrasar el manejo complica la reducción."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "La TC confirma una fractura triplanar de dos fragmentos con un escalón articular de 4 mm en la superficie tibial distal. El intento de reducción cerrada bajo anestesia deja aún 3.5 mm de separación por interposición perióstica. ¿Cuál es la conducta quirúrgica correcta?",
                        "opciones": [
                            {"t": "Reducción abierta por abordaje anterolateral para retirar el periostio interpuesto, restaurar la congruencia articular (<2 mm) y fijar con tornillos canulados paralelos a la fisis (epifisario y metafisario).", "ok": True, "next": "n3", "fb": "Correcto: con >=2 mm irreductible por vía cerrada, la reducción abierta anatómica y la fijación paralela sin cruzar la fisis protegen tanto la articulación como el crecimiento remanente."},
                            {"t": "Aceptar 3.5 mm de escalón porque en niños las fracturas intraarticulares remodelan completamente.", "ok": False, "next": "n2", "fb": "Los escalones intraarticulares NUNCA remodelan y conducen a artrosis postraumática precoz."},
                            {"t": "Fijar con dos tornillos roscados oblicuos cruzando el centro de la fisis tibial.", "ok": False, "next": "n2", "fb": "Debe evitarse cruzar la fisis con tornillos roscados; la fijación paralela epifisaria y metafisaria logra compresión sin atravesarla."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "A los 6 meses postoperatorios la fractura consolidó con articulación anatómica. ¿Qué elemento radiográfico debes revisar en el control anual para vigilar arresto fisario residual?",
                        "opciones": [
                            {"t": "Verificar que la línea de detención del crecimiento de Park-Harris se aleje de forma paralela a la fisis y comparar simetría clínica de ambos tobillos.", "ok": True, "next": "fin", "fb": "Excelente: una línea de Park-Harris paralela confirma crecimiento simétrico sin barra fisaria."},
                            {"t": "Dar de alta definitiva al mes del retiro de yeso sin controles posteriores.", "ok": False, "next": "n3", "fb": "Incluso en adolescentes cercanos al cierre conviene vigilar hasta confirmar madurez o simetría fisaria."},
                            {"t": "Indicar epifisiodesis profiláctica del tobillo contralateral sano de rutina.", "ok": False, "next": "n3", "fb": "Nunca se realiza epifisiodesis contralateral sin discrepancia real proyectada."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: identificaste la fractura triplanar por su firma biplanar, usaste la TC para medir el escalón intraarticular, ejecutaste reducción abierta con tornillos paralelos a la fisis y vigilaste el crecimiento con líneas de Park-Harris.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Arrancamos Ortopedia Pediátrica en segundo año con una regla que te va a salvar en cada guardia infantil: un niño no es un adulto pequeño. Hoy vamos a entender cómo funciona el hueso inmaduro, por qué la fisis se fractura por un plano histológico exacto, cómo manejar Salter-Harris, Tillaux y triplanares, y cómo vigilar las barras fisarias antes de que deformen la extremidad.",
                "puentes": [
                    "Empecemos por las tres propiedades físicas del hueso infantil y la regla de las fisis más activas en brazo y pierna.",
                    "Ahora miremos la placa de crecimiento al microscopio para ver por qué la zona hipertrófica falla y cómo la nutren los vasos.",
                    "Con la histología clara, repasemos Salter-Harris uno a cinco y el tipo seis periférico con sus decisiones concretas.",
                    "Pasemos a las reglas prácticas de reducción y fijación en quirófano: cuándo detenerte a los siete días y cómo no sobretratar un rodete.",
                    "Veamos ahora las fracturas transicionales del tobillo adolescente —Tillaux y triplanar— donde la tomografía cambia por completo tu plan.",
                    "Enseguida definamos qué angulaciones remodelan solas, qué deformidades nunca corrigen y qué son Cozen y el sobrecrecimiento femoral.",
                    "Cerremos con la vigilancia de barras fisarias usando líneas de Park-Harris y el algoritmo de resección de Langenskiöld.",
                ],
                "cierre": "Excelente base de ortopedia pediátrica. Llévate tres reflejos de oro: jamás fuerces una reducción fisaria tardía después de siete a diez días, recuerda que la malrotación y el escalón intraarticular nunca remodelan, y revisa siempre la línea de Park-Harris en tus controles. En la siguiente clase nos metemos de lleno al trauma de codo pediátrico.",
            },
        },

        # =====================================================================
        # TEMA 2: Trauma de codo pediátrico
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped1-codo-pediatrico",
            "titulo": "Trauma de codo pediátrico",
            "anio": "R2",
            "bloque": 3,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Gartland, cóndilo lateral, epicóndilo medial y radio proximal",
            "minutos": 18,
            "preguntaInicial": "Tras reducir y fijar con tres clavos laterales divergentes una fractura supracondílea Gartland III, la mano queda rosada y tibia pero sin pulso radial palpable: ¿exploras la arteria braquial de inmediato o vigilas hospitalariamente?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "objetivo": "Interpretar radiografías de codo inmaduro con CRITOE y líneas anatómicas, ejecutar el manejo completo de fracturas supracondíleas (Gartland I–IV y mano rosa sin pulso) y tratar lesiones de cóndilo lateral, epicóndilo medial, cuello radial y Monteggia pediátrica.",
                "secciones": [
                    {
                        "titulo": "Lectura sistemática del codo pediátrico: CRITOE, líneas y signo de la almohadilla grasa",
                        "rotulos": [
                            "Orden de aparición de los seis núcleos de osificación (CRITOE)",
                            "Línea humeral anterior, línea radiocapitelar y ángulo de Baumann",
                            "Signo de la almohadilla grasa posterior y radiografía comparativa",
                        ],
                        "puntos": [
                            "Interpretar una radiografía de codo infantil es uno de los mayores retos diagnósticos de urgencias porque la mayor parte de la epífisis distal del húmero es cartílago radiolúcido que se osifica en una secuencia fija entre el primer y undécimo año de vida. La mnemotecnia CRITOE resume el orden y la edad promedio de aparición en años impares: Capitellum (1 año), cabeza del Radio (3 años), epicóndilo Interno o medial (5 años), Tróclea (7 años), Olécranon (9 años) y epicóndilo Externo o lateral (11 años). La regla diagnóstica vital es que la tróclea NUNCA aparece antes que el epicóndilo medial; por lo tanto, si ves un fragmento óseo en la región de la tróclea pero falta el epicóndilo medial en su sitio anatómico, ese fragmento ES el epicóndilo medial encarcelado dentro de la articulación tras una luxación de codo.",
                            "Además de CRITOE, debes trazar sistemáticamente tres referencias geométricas en todo codo pediátrico: primero, la línea humeral anterior (en la lateral verdadera, desciende por la cortical anterior del húmero y debe cruzar el tercio medio del capitellum; si pasa por delante o apenas roza su borde anterior indica una fractura supracondílea en extensión); segundo, la línea radiocapitelar de Storen (el eje longitudinal del cuello radial DEBE apuntar al centro del capitellum en TODAS las proyecciones; cualquier pérdida de esta alineación descubre una luxación de cabeza radial o lesión de Monteggia); y tercero, el ángulo de Baumann en la AP (entre el eje diafisario humeral y la fisis del capitellum, normal de 64 a 81 grados y siempre comparable con el codo sano contralateral), útil para detectar cúbito varo residual.",
                            "El signo de la almohadilla grasa posterior visible en la proyección lateral verdadera con el codo a noventa grados indica derrame hemático intraarticular (hemartrosis) y se correlaciona con una fractura oculta —generalmente supracondílea Gartland I o cuello radial no desplazada— en más del setenta y cinco por ciento de los casos; requiere inmovilización confortable con férula posterior a noventa grados y control clínico-radiográfico a los diez a catorce días para confirmar callo o movilidad indolora.",
                        ],
                        "figura": fig_svg("r2-ped1-codo-gartland", "Lectura del codo infantil con núcleos CRITOE, líneas anatómicas, clasificación de Gartland y cóndilo lateral."),
                    },
                    {
                        "titulo": "Fractura supracondílea de húmero: clasificación de Gartland y exploración neurovascular",
                        "rotulos": [
                            "Mecanismo en extensión (98%) frente a flexión (2%) y clasificación de Gartland",
                            "Lesiones neurológicas específicas: AIN, radial y cubital",
                            "Puckering sign (signo de la hoyuela) y vigilancia de síndrome compartimental",
                        ],
                        "puntos": [
                            "La fractura supracondílea de húmero representa el 60% de las fracturas de codo en niños, con pico entre los cinco y siete años tras caer con la mano extendida e hiperextensión del codo (98% son en extensión; solo 2% son por golpe directo en flexión). La clasificación de Gartland modificada por Wilkins guía directamente el quirófano: tipo I no desplazada (o desplazada <2 mm con línea humeral anterior intacta); tipo II desplazada con cortical posterior intacta actuando como bisagra (IIA sin rotación, IIB con malrotación o colapso medial); tipo III completamente desplazada sin contacto cortical (generalmente posteromedial o posterolateral); y tipo IV con inestabilidad multidireccional completa en flexión y extensión por rotura circunferencial del periostio (confirmada habitualmente bajo anestesia).",
                            "Antes de tocar o inmovilizar el brazo documenta detalladamente la exploración neurológica y vascular, ya que ocurre neuropraxia en 10–15% de las fracturas desplazadas: en las fracturas en extensión el nervio más lesionado es el nervio interóseo anterior (AIN, rama del mediano), que se explora pidiendo al niño hacer el signo de 'OK' (flexión interfalángica distal del índice y del pulgar —FDP del índice y FPL—); en desplazamientos posteromediales suele elongarse el nervio radial (extensión de muñeca y pulgar, signo de 'pulgar arriba'); y en fracturas en flexión o tras colocación ciega de un clavo medial se lesiona el nervio cubital (abducción de dedos e interóseos, 'cruzar los dedos'). La gran mayoría son neuropraxias que recuperan espontáneamente en ocho a doce semanas sin exploración nerviosa.",
                            "Busca dos signos de alarma cutáneos y compartimentales críticos: el 'puckering sign' o signo de la hoyuela equimótica en la fosa antecubital (indica que el fragmento proximal del húmero perforó el músculo braquial y quedó atrapado bajo la dermis, anticipando reducción difícil y posible lesión de la arteria braquial o nervio mediano) y la tríada de alarma de síndrome compartimental del antebrazo en niños (las '3 A': Ansiedad, Agitación y Aumento progresivo de requerimientos de Analgésicos), especialmente peligrosa en el 'codo flotante' (fractura supracondílea + radio distal ipsilateral) y en pacientes con lesión concomitante del nervio mediano que enmascara el dolor.",
                        ],
                        "figura": fig_png("sup-nb3-codo-mason-olecranon", "Anatomía osteoarticular y relaciones neurovasculares anteriores y mediales críticas del codo."),
                    },
                    {
                        "titulo": "Reducción cerrada, fijación percutánea con clavos laterales y algoritmo vascular",
                        "rotulos": [
                            "Técnica de reducción cerrada y regla de los clavos laterales divergentes",
                            "Cuándo y cómo colocar un clavo medial sin lesionar el nervio cubital",
                            "Algoritmo riguroso de la 'mano rosa sin pulso' frente a la mano blanca fría",
                        ],
                        "puntos": [
                            "El tratamiento estándar de las supracondíleas Gartland tipo II desplazadas, III y IV es la reducción cerrada bajo fluoroscopia (tracción longitudinal suave con el codo ligeramente flexionado, corrección coronal del varo/valgo, seguida de hiperflexión suave empujando el olécranon hacia adelante y pronando el antebrazo si el desplazamiento era posteromedial) seguida de fijación percutánea con agujas de Kirschner. El estándar biomecánico y de seguridad actual son DOS (o tres en tipo III/IV) clavos laterales divergentes de 1.6 a 2.0 mm: deben entrar por el capitellum, cruzarse lo más ampliamente separados posible en el foco de fractura (idealmente >1/3 del ancho humeral), anclar la columna lateral y la columna medial, y lograr toma bicortical firme sin salir a partes blandas.",
                            "Aunque históricamente se usaban clavos cruzados (uno lateral y uno medial), el clavo medial colocado a ciegas en hiperflexión conlleva un riesgo de 3–5% de lesión iatrogénica del nervio cubital porque el nervio se subluxa hacia adelante al flexionar el codo. Por ello, los clavos cruzados se reservan solo para casos que permanecen inestables tras dos o tres clavos laterales (por ejemplo, conminución medial severa o fractura en flexión), y SIEMPRE realizando una mini-incisión medial de 2 cm con el codo extendido a menos de 60 grados para identificar y proteger visualmente el nervio cubital antes de insertar el clavo.",
                            "La decisión más estresante de guardia es el niño con supracondílea Gartland III y ausencia de pulso radial. Primero: reduce la fractura y fíjala de inmediato en quirófano, porque hasta el 70% de los pulsos ausentes regresan en cuanto se descomprime la arteria braquial acodada. Después de fijar, evalúa la perfusión distal: si la mano queda BLANCA, fría, sin llenado capilar o sin señal Doppler palmar (isquemia crítica), requiere exploración inmediata de la arteria braquial por vía anterior junto con cirugía vascular. Si en cambio la mano está ROSA, tibia, con llenado capilar rápido (<2 s) pero sin pulso radial palpable ('pink pulseless hand'), la guía AAOS respalda hospitalización y vigilancia neurovascular horaria estricta por 24–48 horas, interviniendo solo si la perfusión se deteriora o si coexiste déficit severo del nervio mediano que sugiere atrapamiento del paquete completo en el foco.",
                        ],
                        "figura": fig_svg("r2-ped1-codo-gartland", "Configuración segura de clavos laterales divergentes y árbol de decisión ante la mano rosa sin pulso frente a la isquemia fría."),
                        "ejercicio": {
                            "pregunta": "Tras reducir y fijar con tres clavos laterales divergentes una fractura supracondílea Gartland III, la mano del niño está tibia, rosada y con llenado capilar de 1 segundo, pero el pulso radial sigue sin palparse aunque hay señal monofásica en el arco palmar. ¿Cuál es la conducta recomendada?",
                            "respuesta": "Observación hospitalaria estricta durante 24–48 horas con evaluaciones neurovasculares horarias y codo en flexión moderada (<60–70°), sin exploración vascular inmediata mientras la mano se mantenga perfectamente perfundida y sin empeoramiento neurológico.",
                        },
                    },
                    {
                        "titulo": "Fracturas del cóndilo lateral del húmero: la trampa silenciosa del codo infantil",
                        "rotulos": [
                            "Clasificación de Milch y Jakob, y por qué la oblicua interna es obligatoria",
                            "Criterio de los 2 mm y vigilancia estrecha del desplazamiento tardío",
                            "Abordaje lateral respetando la irrigación posterior del capitellum",
                        ],
                        "puntos": [
                            "La fractura del cóndilo lateral es la segunda fractura más frecuente del codo pediátrico (~15%) y la más peligrosa en cuanto a complicaciones si se subestima, porque es una lesión intraarticular Salter-Harris tipo IV (o tipo II de Milch cuando el trazo atraviesa el surco troclear generando inestabilidad cubital). Su aspecto radiográfico suele parecer engañosamente inocente en la AP y lateral simples porque el desplazamiento real es posterior y rotacional; por ello, ante cualquier sospecha es OBLIGATORIO pedir una proyección oblicua interna del codo para medir la brecha real del fragmento metafisario lateral.",
                            "La clasificación de Jakob divide el desplazamiento y dicta la conducta: estadio I (<2 mm de desplazamiento con bisagra cartilaginosa articular intacta), estadio II (2–4 mm con disrupción completa del cartílago articular) y estadio III (>4 mm con rotación completa del fragmento que gira 90–180 grados dejando la superficie articular hacia afuera). Las fracturas Jakob I (<2 mm) pueden manejarse con yeso braquipalmar en supinación, PERO exigen control radiográfico semanal (sin yeso si hay duda o con oblicua interna nítida) durante las primeras tres semanas, ya que hasta el 15% se desplazan tardíamente por la tracción de los extensores del antebrazo; si supera 2 mm se opera sin demora.",
                            "Las fracturas con desplazamiento mayor o igual a 2 mm requieren reducción anatómica y fijación (RAFI) mediante abordaje lateral (intervalo de Kocher entre ancóneo y ECU o entre braquiorradial y tríceps), fijando con dos o tres agujas de Kirschner divergentes o un tornillo canulado metafisario paralelo a la fisis (retirando pines a las 4–6 semanas solo tras confirmar callo). Regla anatómica sagrada: JAMÁS diseques la cara posterior del cóndilo lateral, porque toda la irrigación arterial del capitellum entra por su porción posterior y despegarla desencadena necrosis avascular y deformidad en 'cola de pez'. Ignorar un cóndilo lateral desplazado desemboca en pseudoartrosis, cúbito valgo progresivo y parálisis tardía del nervio cubital años después.",
                        ],
                        "figura": fig_svg("r2-ped1-codo-gartland", "Diferenciación práctica entre fractura supracondílea y fractura intraarticular de cóndilo lateral (Jakob I–III)."),
                    },
                    {
                        "titulo": "Fractura de epicóndilo medial y luxación de codo pediátrica",
                        "rotulos": [
                            "Asociación del 50% con luxación de codo y signo del fragmento encarcelado",
                            "Indicaciones absolutas frente a relativas de cirugía en epicóndilo medial",
                            "Fijación con tornillo canulado frente a rehabilitación precoz",
                        ],
                        "puntos": [
                            "La avulsión de la apófisis del epicóndilo medial (~10–15% de las fracturas de codo, típica entre 9 y 14 años) ocurre por estrés en valgo y tracción brusca de la masa flexopronadora; hasta el 50% se asocia a luxación posterolateral del codo (que a veces se redujo espontáneamente antes de llegar a urgencias). Como la apófisis del epicóndilo medial es extraarticular y no contribuye al crecimiento longitudinal del húmero, una consolidación fibrosa indolora suele tolerarse sorprendentemente bien en la vida diaria, pero existe una urgencia absoluta que no puedes dejar pasar jamás: el encarcelamiento intraarticular del fragmento.",
                            "Las cuatro indicaciones ABSOLUTAS de cirugía en una fractura de epicóndilo medial son: primera, fragmento encarcelado dentro de la articulación humerocubital (lo sospechas al ver bloqueo mecánico de la extensión/flexión o al aplicar CRITOE y notar que 'falta' el epicóndilo medial y aparece un núcleo extra sobre la tróclea); segunda, fractura abierta; tercera, atrapamiento o neuropatía progresiva del nervio cubital; y cuarta, inestabilidad grave en valgo del codo persistente tras reducir la luxación. En niños con desplazamiento mayor de 5 mm sin encarcelamiento (especialmente atletas lanzadores o gimnastas), la fijación abierta con un tornillo canulado de 4.0 mm con arandela (protegiendo el nervio cubital) es una indicación relativa frecuente que permite movilidad más rápida y previene inestabilidad en valgo.",
                            "En lesiones no desplazadas o mínimamente desplazadas (<5 mm) sin bloqueo articular, el tratamiento conservador con inmovilización breve de solo una a dos semanas seguido de movilidad activa precoz evita la rigidez en flexión —complicación mucho más incapacitante que una pseudoartrosis fibrosa asintomática.",
                        ],
                        "figura": fig_png("sup-nb3-codo-mason-olecranon", "Relación anatómica del epicóndilo medial, ligamento colateral cubital y nervio cubital en el codo en crecimiento."),
                    },
                    {
                        "titulo": "Fracturas del cuello radial pediátrico y lesión de Monteggia oculta",
                        "rotulos": [
                            "Criterios de angulación aceptable (30°) y técnica de Metaizeau",
                            "Prohibición absoluta de resección de cabeza radial en niños",
                            "Detección de Monteggia pediátrica y deformación plástica cubital",
                        ],
                        "puntos": [
                            "Las fracturas del cuello radial (frecuentemente Salter-Harris II o metafisarias proximales, 5–10% del codo infantil) se producen por caída en valgo forzado. Por su excelente potencial de remodelación en niños menores de diez años, se acepta una angulación residual de hasta treinta grados con menos de tres milímetros de traslación, tratándolas con férula breve de una a dos semanas y movilidad temprana. Si la angulación supera los treinta grados (o >15–20° en mayores de diez años) o existe bloqueo de la pronosupinación, se intenta primero una reducción cerrada mediante la maniobra de Patterson o presión directa con el pulgar (Israeli) bajo anestesia.",
                            "Cuando la reducción cerrada falla, la técnica de elección moderna es la reducción cerrada intramedular elástica de Metaizeau: se introduce una aguja o clavo elástico de titanio (1.5–2.0 mm) retrógrado desde el radio distal (cuidando la rama sensitiva del nervio radial), se engancha la epífisis radial proximal con la punta doblada del clavo y se rota 180 grados para alinear suavemente el cuello radial sin abrir el codo ni dañar su delicada irrigación. La reducción abierta queda como último recurso porque eleva bruscamente las tasas de necrosis avascular, sinostosis radiocubital y pérdida de pronosupinación; y recuerda que en niños está TOTALMENTE PROHIBIDA la resección de la cabeza radial porque causa migración proximal del radio y deformidad en valgo progresiva.",
                            "Por último, nunca des de alta una fractura aislada de diáfisis o metáfisis cubital —ni siquiera una simple deformación plástica cubital sin trazo completo— sin verificar la línea radiocapitelar en TODAS las vistas del codo para descartar una lesión de Monteggia (Bado tipo I anterior en el 70% de los niños). En fase aguda, restablecer la longitud y rectitud exactas del cúbito (yeso moldeado si es estable o clavo elástico intramedular en fracturas oblicuas/inestables) reduce automáticamente la cabeza radial; una Monteggia crónica pasada por alto (>4 semanas) requiere osteotomía compleja de alargamiento y angulación cubital más reconstrucción del ligamento anular.",
                        ],
                        "figura": fig_png("sup-nb3-monteggia", "Verificación obligatoria de la línea radiocapitelar ante cualquier fractura o deformación plástica del cúbito infantil."),
                        "ejercicio": {
                            "pregunta": "Un niño de 8 años presenta fractura del cuello radial con angulación de 55 grados que no mejora tras maniobra cerrada bajo anestesia. ¿Cuál es el siguiente paso quirúrgico ideal antes de recurrir a una reducción abierta?",
                            "respuesta": "Reducción cerrada asistida por clavo intramedular elástico retrógrado (técnica de Metaizeau), que alinea la cabeza radial rotando el clavo desde el radio distal sin violar el aporte vascular ni abrir la cápsula del codo.",
                        },
                    },
                    {
                        "titulo": "Secuelas clásicas del codo pediátrico y checklist postoperatorio del R2",
                        "rotulos": [
                            "Cúbito varo (deformidad en culata de rifle) frente a cúbito valgo",
                            "Retiro de clavos, rehabilitación sin fisioterapia agresiva y seguimiento",
                            "Errores críticos que debes evitar en cada guardia pediátrica",
                        ],
                        "puntos": [
                            "El cúbito varo ('deformidad en culata de rifle') es la complicación tardía más común tras una supracondílea mal reducida por colapso de la columna medial y malrotación interna residual (no por arresto fisario). Aunque suele conservar buena flexo-extensión, genera deformidad estética notoria, inestabilidad rotatoria posterolateral tardía y predisposición a fracturas secundarias del cóndilo lateral; si es significativo (>15–20°), se corrige con osteotomía valguizante y desrotadora supracondílea. El cúbito valgo, en cambio, suele derivar de una pseudoartrosis de cóndilo lateral y predispone a neuropatía cubital tardía por elongación crónica del nervio.",
                            "El cuidado postoperatorio del codo pediátrico tiene dos reglas de oro: primera, retira los clavos percutáneos en consulta externa a las tres o cuatro semanas en supracondíleas (y cuatro a seis semanas en cóndilo lateral una vez visible el callo); y segunda, NUNCA indiques estiramientos pasivos forzados de fisioterapia en un codo infantil tras una fractura, porque los niños recuperan espontáneamente el arco de movilidad en seis a doce semanas jugando activamente y la movilización pasiva agresiva provoca inflamación y miositis osificante.",
                            "Graba cuatro reglas antes de cerrar cualquier consulta de codo infantil: traza siempre la línea radiocapitelar y la humeral anterior, verifica CRITOE buscando el epicóndilo medial encarcelado, solicita proyección oblicua interna ante cualquier sospecha de cóndilo lateral, y no olvides documentar el signo de 'OK' (AIN), el pulgar arriba (radial) y el llenado capilar antes y después de colocar el yeso.",
                        ],
                        "figura": fig_png("r2-sup-nb3-humero-distal", "Preservación de la alineación bicondílea distal y prevención del cúbito varo y valgo residual en el codo infantil."),
                    },
                ],
                "guias": [
                    {"texto": "AAOS Clinical Practice Guideline — Management of Pediatric Supracondylar Humerus Fractures", "url": "https://www.aaos.org/quality/quality-programs/pediatric-programs/"},
                    {"texto": "AO Surgery Reference — Pediatric Distal Humerus & Proximal Forearm", "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/pediatric-trauma/distal-humerus"},
                    {"texto": "PubMed — Management of the Pink Pulseless Hand in Pediatric Supracondylar Fractures", "url": "https://pubmed.ncbi.nlm.nih.gov/30829727/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuál es el orden y edad aproximada de aparición de los núcleos de osificación del codo (CRITOE)?", "Capitellum (1 año), cabeza del Radio (3), epicóndilo Interno (5), Tróclea (7), Olécranon (9) y epicóndilo Externo (11)."),
                card(2, "En un codo pediátrico, ¿qué significa ver un núcleo óseo en la región de la tróclea cuando el epicóndilo medial no está en su posición normal?", "Epicóndilo medial encarcelado intraarticularmente tras luxación de codo (la tróclea nunca aparece antes que el epicóndilo medial). Es indicación quirúrgica absoluta."),
                card(3, "¿Qué estructura se lesiona con mayor frecuencia en la fractura supracondílea en extensión y cómo se explora?", "El nervio interóseo anterior (AIN, rama del mediano); se explora pidiendo hacer el signo de 'OK' (flexión IFD del índice y del pulgar)."),
                card(4, "¿Qué indica el signo de la hoyuela equimótica ('puckering sign') en la fosa antecubital en una fractura supracondílea?", "Que el fragmento humeral proximal perforó el músculo braquial y quedó atrapado bajo la dermis, anticipando reducción difícil y riesgo neurovascular braquial."),
                card(5, "¿Cuál es la configuración de fijación percutánea estándar en supracondíleas Gartland II desplazadas y III?", "2 a 3 agujas de Kirschner laterales divergentes bien separadas en el foco con toma bicortical, evitando el riesgo de lesión cubital del clavo medial."),
                card(6, "¿Cuál es la conducta ante una 'mano rosa sin pulso' tras reducción y fijación estable de una supracondílea Gartland III?", "Hospitalización y vigilancia neurovascular horaria estricta 24–48 h (sin exploración vascular inmediata mientras esté rosa, tibia y con llenado capilar rápido y sin empeoramiento)."),
                card(7, "¿Qué proyección radiográfica es obligatoria en toda sospecha de fractura de cóndilo lateral y cuál es el umbral quirúrgico?", "La proyección oblicua interna del codo; un desplazamiento >=2 mm (Jakob II–III) requiere RAFI anatómica."),
                card(8, "¿Por qué está prohibido disecar la cara posterior del cóndilo lateral durante una RAFI?", "Porque toda la irrigación arterial del capitellum entra por posterior; disecarla produce necrosis avascular y deformidad en cola de pez."),
                card(9, "¿Cuáles son las indicaciones absolutas de cirugía en fractura del epicóndilo medial?", "Encarcelamiento intraarticular del fragmento, fractura abierta, atrapamiento/lesión progresiva del nervio cubital e inestabilidad severa en valgo tras reducir luxación."),
                card(10, "¿En qué consiste la técnica de Metaizeau y cuándo se indica en fracturas de cuello radial pediátricas?", "Reducción intramedular retrógrada con clavo elástico de titanio desde el radio distal rotándolo 180°; se indica cuando la angulación supera 30° y falla la reducción cerrada."),
                card(11, "¿Por qué jamás se debe resecar la cabeza radial en un niño?", "Porque elimina el tope longitudinal proximal, causando migración proximal del radio, dolor de muñeca y cúbito valgo progresivo."),
                card(12, "¿Por qué NO se indica fisioterapia pasiva forzada tras retirar clavos en un codo infantil?", "Porque el niño recupera la movilidad activamente jugando en 6–12 semanas y los estiramientos pasivos agresivos provocan inflamación y miositis osificante."),
            ],
            "preguntas": [
                preg(1, "Un niño de 6 años cae sobre la mano extendida. En la radiografía lateral de codo la línea humeral anterior pasa completamente por delante del capitellum y no existe contacto cortical entre el fragmento proximal y distal. Al pedirle hacer el signo de 'OK' no logra flexionar las falanges distales del índice y pulgar. ¿Qué clasificación de Gartland y qué nervio están involucrados?", [
                    ("Gartland tipo III en extensión con neuropraxia del nervio interóseo anterior (AIN).", True, "Correcto: pérdida completa de contacto cortical define Gartland III y la incapacidad para el signo de 'OK' (FDP índice + FPL) es el sello clásico del AIN."),
                    ("Gartland tipo II con lesión del nervio cubital.", False, "Sin contacto cortical es tipo III, y el nervio cubital controla los interóseos y la abducción de dedos."),
                    ("Gartland tipo I con lesión del nervio radial.", False, "El tipo I es no desplazado y el radial extiende muñeca y dedos."),
                    ("Fractura en flexión con lesión del nervio musculocutáneo.", False, "La línea humeral anterior pasando por delante del capitellum indica desplazamiento posterior (mecanismo en extensión)."),
                ]),
                preg(2, "Tras reducir y fijar con tres clavos laterales divergentes una fractura supracondílea Gartland III, la mano queda pálida, fría, con llenado capilar >4 segundos y ausencia total de señal Doppler palmar. ¿Cuál es la acción inmediata?", [
                    ("Retirar cualquier flexión excesiva y realizar exploración vascular urgente de la arteria braquial por abordaje anterior.", True, "Correcto: una mano blanca/fría isquémica tras reducción estable exige exploración vascular inmediata para evitar necrosis e isquemia de Volkmann."),
                    ("Observar 24 horas en cama porque la mayoría de los espasmos arteriales ceden solos.", False, "La observación solo aplica a la mano ROSA, tibia y bien perfundida, jamás a una mano blanca y fría."),
                    ("Colocar un yeso braquipalmar cerrado a 110 grados de flexión para mantener la reducción.", False, "La hiperflexión y el yeso cerrado empeoran el colapso arterial y precipitan síndrome compartimental."),
                    ("Administrar aspirina oral y revalorar en consulta externa en 7 días.", False, "Error crítico que conduce a pérdida de la extremidad o contractura isquémica de Volkmann."),
                ]),
                preg(3, "Un niño de 7 años cae sobre el codo. En la radiografía AP parece haber un pequeño fragmento metafisario lateral con apenas 1.5 mm de separación, pero la oblicua interna muestra un desplazamiento real de 3.5 mm con rotación del cóndilo lateral. ¿Cuál es el manejo correcto?", [
                    ("Reducción abierta por abordaje lateral (sin disecar la cara posterior) y fijación con pines divergentes o tornillo paralelo.", True, "Correcto: todo cóndilo lateral con desplazamiento >=2 mm es inestable (Salter-Harris IV / Jakob II–III) y exige RAFI anatómica preservando la vascularización posterior."),
                    ("Yeso braquipalmar por 4 semanas y alta al mes.", False, "Un cóndilo lateral desplazado >=2 mm tratado con yeso evoluciona con altísima frecuencia a pseudoartrosis y cúbito valgo."),
                    ("Resección quirúrgica del fragmento desplazado por ser pequeño.", False, "Destruiría la articulación radiocapitelar y la fisis distal humeral."),
                    ("Reducción abierta por abordaje posterior transolecraniano despegando todo el capitellum.", False, "Despegar el periostio posterior del capitellum provoca necrosis avascular segura."),
                ]),
                preg(4, "Un niño de 10 años sufre luxación posterolateral de codo que se reduce en urgencias. En la radiografía postreducción el codo parece centrado, pero hay un bloque óseo en el espacio articular medial y el epicóndilo medial no se observa en su sitio habitual. Además el niño no puede extender el codo por bloqueo mecánico. ¿Cuál es el diagnóstico y conducta?", [
                    ("Fractura de epicóndilo medial con fragmento encarcelado intraarticularmente; cirugía urgente para extracción y fijación.", True, "Correcto: el encarcelamiento intraarticular del epicóndilo medial es indicación quirúrgica absoluta."),
                    ("Núcleo normal de osificación de la tróclea; férula 2 semanas.", False, "A los 10 años el epicóndilo medial debe estar visible en su lugar; si falta y hay un cuerpo intraarticular, está atrapado."),
                    ("Miositis osificante aguda; radioterapia profiláctica.", False, "La miositis osificante no aparece inmediatamente el día del trauma."),
                    ("Fractura de cabeza radial Mason I; cabestrillo.", False, "La lesión afecta la columna medial del húmero distal."),
                ]),
                preg(5, "Un niño de 6 años llega por caída sobre el antebrazo. La radiografía muestra únicamente un arqueamiento plástico suave del cúbito medio sin línea de fractura evidente, pero al trazar la línea radiocapitelar en la lateral del codo, esta pasa por delante del capitellum. ¿Cuál es el diagnóstico?", [
                    ("Lesión de Monteggia pediátrica (Bado tipo I) con luxación anterior de la cabeza radial asociada a deformación plástica cubital.", True, "Correcto: la línea radiocapitelar siempre debe cruzar el centro del capitellum; su pérdida junto a deformación cubital define una Monteggia pediátrica."),
                    ("Fractura aislada en tallo verde del cúbito; yeso corto sin preocuparse del codo.", False, "Ignorar la luxación de la cabeza radial produce una Monteggia crónica devastadora."),
                    ("Variante anatómica normal de los 6 años.", False, "La línea radiocapitelar jamás es normal si no apunta al capitellum."),
                    ("Fractura de Galeazzi pediátrica.", False, "Galeazzi afecta la diáfisis radial distal con luxación radiocubital distal."),
                ]),
                preg(6, "Durante la fijación de una supracondílea Gartland IV sumamente inestable decides añadir un clavo medial tras haber colocado dos clavos laterales. ¿Qué precaución técnica es obligatoria?", [
                    ("Extender el codo a menos de 60 grados y realizar una mini-incisión medial para identificar y proteger el nervio cubital.", True, "Correcto: extender el codo relaja y retrae el nervio cubital hacia posterior y la mini-incisión elimina el riesgo de lesión ciega."),
                    ("Hiperflexionar el codo a 130 grados e introducir el clavo percutáneo a ciegas por detrás del epicóndilo medial.", False, "En hiperflexión el nervio cubital se subluxa hacia adelante directamente en el trayecto del clavo."),
                    ("Insertar el clavo medial a través del olécranon.", False, "Bloquea la articulación y no estabiliza la columna medial supracondílea."),
                    ("Usar un tornillo cortical de 3.5 mm cruzando la fosa olecraniana.", False, "Inapropiado e innecesariamente destructivo en hueso infantil."),
                ]),
                preg(7, "¿Cuál es la causa principal del cúbito varo ('deformidad en culata de rifle') tras una fractura supracondílea de húmero pediátrica?", [
                    ("Consolidación viciosa por colapso en varo de la columna medial y malrotación residual no corregidas inicialmente.", True, "Correcto: el cúbito varo post-supracondílea casi siempre es una consolidación viciosa por reducción incompleta, no un arresto fisario."),
                    ("Arresto fisario lateral de la cabeza radial.", False, "La lesión supracondílea es metafisaria extra-fisaria."),
                    ("Sobrecrecimiento del cóndilo lateral tras retiro precoz de clavos.", False, "El sobrecrecimiento lateral solo ocurre ocasionalmente en fracturas de cóndilo lateral."),
                    ("Parálisis del nervio interóseo anterior.", False, "El AIN no causa deformidad angular ósea del húmero distal."),
                ]),
                preg(8, "Un niño de 5 años fue tratado con yeso por una fractura de cóndilo lateral Jakob I (1 mm de desplazamiento). ¿Cuál es el seguimiento obligatorio más importante?", [
                    ("Control radiográfico semanal (idealmente con oblicua interna nítida) durante las primeras 2–3 semanas para detectar desplazamiento tardío.", True, "Correcto: hasta 15% de los cóndilos laterales Jakob I se desplazan dentro del yeso en las primeras 2 semanas y requieren conversión a cirugía si superan 2 mm."),
                    ("Cita única a las 6 semanas para retirar el yeso sin radiografías intermedias.", False, "Si se desplaza en la primera semana y lo descubres a las 6 semanas, el riesgo de pseudoartrosis y NAV se dispara."),
                    ("Fisioterapia pasiva forzada desde la segunda semana.", False, "Contraindicada por dolor, desplazamiento y riesgo de rigidez/miositis."),
                    ("Cambiar a cabestrillo a los 5 días.", False, "El cóndilo lateral es intraarticular y requiere inmovilización estricta 4 semanas mínimo si es estable."),
                ]),
            ],
            "caso": {
                "titulo": "Niña de 6 años con supracondílea desplazada y signo de la hoyuela",
                "intro": "Una niña de 6 años cae de un columpio sobre la mano extendida. Llega a urgencias con gran deformidad en 'S' del codo izquierdo y equimosis con hundimiento de la piel en la fosa antecubital ('puckering sign').",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La radiografía confirma una fractura supracondílea Gartland III con desplazamiento posteromedial. No hace el signo de 'OK' con el pulgar e índice, su mano está rosada y tibia pero el pulso radial no se palpa. ¿Cuál es la prioridad inmediata?",
                        "opciones": [
                            {"t": "Inmovilizar provisionalmente en extensión suave (30–40°), analgesia adecuada y pasar a quirófano urgente para reducción cerrada y fijación percutánea con clavos laterales divergentes.", "ok": True, "next": "n2", "fb": "Exacto: reducir y fijar la fractura descomprime de inmediato la arteria braquial acodada y la tracción sobre el AIN; nunca hiperflexiones un codo sin pulso antes de reducir."},
                            {"t": "Colocar yeso braquipalmar cerrado a 110 grados de flexión y programar cirugía electiva en 5 días.", "ok": False, "next": "n1", "fb": "Flexionar un codo edematoso sin pulso comprime aún más la arteria braquial y precipita síndrome compartimental."},
                            {"t": "Solicitar angiotomografía de miembro superior antes de reducir la fractura.", "ok": False, "next": "n1", "fb": "La angiotomografía retrasa la reducción sin cambiar la necesidad inmediata de estabilizar el hueso."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "En quirófano realizas la maniobra de tracción y 'ordeñamiento' suave del músculo braquial para liberar el puckering sign, reduces anatómicamente la fractura y colocas 3 clavos laterales divergentes bicorticales con excelente estabilidad. Al liberar el campo, la mano está tibia, rosada y con llenado capilar de 1 segundo, pero sigue sin pulso radial palpable (señal Doppler audible en arco palmar). ¿Qué decides?",
                        "opciones": [
                            {"t": "Colocar férula posterior amplia a 50–60° de flexión, hospitalizar y vigilar perfusión, dolor y estado neurológico cada hora durante 24–48 horas.", "ok": True, "next": "n3", "fb": "Correcto: es el escenario clásico de mano rosa sin pulso bien perfundida; la vigilancia estrecha evita exploraciones arteriales innecesarias mientras se mantiene vigilancia ante deterioro o síndrome compartimental."},
                            {"t": "Llamar a vascular para explorar y resecar de inmediato la arteria braquial aunque la mano esté tibia y rosada.", "ok": False, "next": "n2", "fb": "La exploración inmediata se reserva para mano blanca/fría isquémica o deterioro progresivo en la vigilancia."},
                            {"t": "Dar de alta a domicilio con ibuprofeno y cita en 3 semanas.", "ok": False, "next": "n2", "fb": "Jamás se da de alta una mano sin pulso ni una lesión con neuropraxia del mediano/AIN por riesgo de isquemia diferida o síndrome compartimental silente."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "A las 18 horas el pulso radial reaparece espontáneamente y a las 3 semanas retiras los clavos en consulta externa. Los padres preguntan cuándo recuperará el movimiento del pulgar (AIN) y si deben llevarla a fisioterapia intensa para estirar el codo. ¿Qué les explicas?",
                        "opciones": [
                            {"t": "La neuropraxia del AIN suele recuperar espontáneamente en 8–12 semanas y el codo recuperará su movilidad jugando activamente sin estiramientos pasivos forzados.", "ok": True, "next": "fin", "fb": "Excelente: las neuropraxias cerradas resuelven en su inmensa mayoría solas y la movilidad activa libre previene rigidez y miositis osificante."},
                            {"t": "Debe operarse esta misma semana para explorar el nervio mediano.", "ok": False, "next": "n3", "fb": "La neuropraxia en supracondílea cerrada se observa 3 meses antes de considerar estudios eléctricos o exploración."},
                            {"t": "Iniciar estiramientos pasivos forzados diarios por fisioterapia para evitar anquilosis.", "ok": False, "next": "n3", "fb": "Los estiramientos pasivos forzados están contraindicados en codo pediátrico."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: aplicaste reducción urgente ante ausencia de pulso, manejaste correctamente la mano rosa sin pulso con vigilancia estrecha y guiaste una recuperación segura sin fisioterapia agresiva.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Bienvenido a una de las clases más prácticas de toda tu residencia: trauma de codo pediátrico. Si dominas CRITOE, las líneas radiográficas, los clavos laterales divergentes en Gartland y no te dejas engañar por el cóndilo lateral ni por una Monteggia oculta, vas a resolver el noventa por ciento de las urgencias infantiles con seguridad quirúrgica.",
                "puentes": [
                    "Comencemos por la lectura obligatoria de toda radiografía de codo infantil: CRITOE, las líneas anatómicas y la almohadilla grasa posterior.",
                    "Entremos a la fractura más frecuente: supracondílea de húmero, clasificación de Gartland y signos de alarma neurovasculares.",
                    "Ahora pasemos al quirófano: cómo reducir, cómo colocar los clavos laterales divergentes y qué hacer exactamente con la mano rosa sin pulso.",
                    "Cambiemos a la trampa silenciosa del codo infantil: el cóndilo lateral, la oblicua interna y el respeto sagrado de su cara posterior.",
                    "Revisemos la fractura del epicóndilo medial tras luxación de codo y el diagnóstico de fragmento encarcelado.",
                    "Veamos ahora el cuello radial con la elegante técnica de Metaizeau y cómo cazar una Monteggia pediátrica desde el día uno.",
                    "Cerremos con el cúbito varo, el retiro de clavos y por qué nunca debes forzar pasivamente un codo infantil.",
                ],
                "cierre": "Gran clase. Antes de cerrar cualquier guardia con un codo infantil haz tu checklist mental: CRITOE, línea radiocapitelar, oblicua interna si duele el lado lateral, signo de OK para el AIN y vigilancia estrecha en la mano rosa sin pulso. En la próxima clase veremos fracturas diafisarias pediátricas y detección de maltrato infantil.",
            },
        },

        # =====================================================================
        # TEMA 3: Trauma diafisario pediátrico y maltrato infantil
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped1-diafisis-maltrato",
            "titulo": "Trauma diafisario pediátrico y maltrato infantil",
            "anio": "R2",
            "bloque": 3,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Fémur pediátrico por edad, antebrazo, tibia y trauma no accidental",
            "minutos": 18,
            "preguntaInicial": "Un lactante de 7 meses que aún no camina llega con fractura diafisaria de fémur y hematomas detrás de la oreja: ¿qué protocolo clínico-legal debes activar hoy y qué implante jamás se usa en adolescentes con fisis abierta?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "objetivo": "Seleccionar el tratamiento por grupos de edad para fracturas diafisarias de fémur, tibia y antebrazo en niños, evitar la necrosis avascular por entrada femoral errónea y ejecutar el protocolo clínico-legal completo ante sospecha de maltrato infantil.",
                "secciones": [
                    {
                        "titulo": "Fracturas diafisarias de fémur pediátrico: algoritmo estratificado por edad y peso",
                        "rotulos": [
                            "Lactantes (0–6 meses) y preescolares (6 meses–5 años): Pavlik y yeso espica",
                            "Escolares (5–11 años): clavos elásticos de titanio (TEN) frente a placa submuscular",
                            "Adolescentes (>11 años o >49 kg): clavo rígido con entrada trocantérica lateral",
                        ],
                        "puntos": [
                            "El tratamiento de la fractura diafisaria de fémur en niños es el ejemplo más limpio de medicina estratificada por edad y peso corporal, tal como consagra la guía clínica de la AAOS. En lactantes de 0 a 6 meses el tratamiento de elección es el arnés de Pavlik durante tres a cuatro semanas: consolida con rapidez extraordinaria, tolera angulaciones importantes que remodelan en meses y evita las complicaciones cutáneas y de higiene de un yeso pelvipédico. En niños de 6 meses a 5 años con acortamiento inicial menor de dos centímetros, la colocación temprana de un yeso pelvipédico (espica) bajo sedación —aceptando hasta 15 grados de varo/valgo, 20 grados de antecurvatum y 1–2 cm de cabalgamiento por el sobrecrecimiento esperado— ofrece resultados excelentes con mínima morbilidad; solo si el acortamiento supera 2 cm se requiere tracción breve o fijación flexible.",
                            "En escolares de 5 a 11 años con peso menor de 49 kg y fracturas de longitud estable (transversas u oblicuas cortas del tercio medio), el estándar de oro son los clavos intramedulares elásticos de titanio (TEN o Nancy), insertados de manera retrógrada desde la metáfisis distal evitando la fisis. Su principio biomecánico es la fijación elástica en tres puntos con dos clavos precurvados del mismo diámetro, donde la suma de ambos diámetros debe ocupar el 80% del istmo medular (diámetro de cada clavo = 40% del canal). Sin embargo, en fracturas longitudinalmente inestables (espiroideas largas o conminutas) o en niños que pesan más de 49 kg, los clavos elásticos presentan altas tasas de acortamiento, varo y prominencia dolorosa distal; en esos casos se indica una placa puente submuscular (MIPO) que respeta el periostio y la fisis.",
                            "En adolescentes mayores de 11 años o con peso superior a 49 kg, la fijación ideal es un clavo intramedular rígido bloqueado diseñado específicamente con angulación lateral para entrar por la PUNTA DEL TROCÁNTER MAYOR. Esta regla anatómica es de cumplimiento absoluto: JAMÁS utilices un clavo con entrada en la fosa piriforme en un paciente con fisis abierta, porque las ramas ascendentes de la arteria circunfleja femoral medial discurren exactamente a través de la fosa piriforme y su lesión provoca necrosis avascular catastrófica de la cabeza femoral (hasta 2–5% con clavos piriformes frente a casi 0% con entrada trocantérica lateral).",
                        ],
                        "figura": fig_svg("r2-ped1-femur-maltrato", "Estrategia por edad en fracturas diafisarias de fémur pediátrico y banderas rojas de maltrato infantil."),
                    },
                    {
                        "titulo": "Cuidados del yeso pelvipédico, errores con TEN y fracturas de fémur en obesidad",
                        "rotulos": [
                            "Reglas de seguridad del yeso pelvipédico (posición y vigilancia cutánea)",
                            "Errores técnicos frecuentes con clavos elásticos (TEN) en fémur",
                            "Fractura en niño no deambulador: alarma inmediata de trauma no accidental",
                        ],
                        "puntos": [
                            "Un yeso pelvipédico mal colocado puede causar complicaciones graves incluso en fracturas sencillas: el antiguo yeso '90-90' con tracción por la pantorrilla está proscrito porque comprime la arteria poplítea y el compartimento posterior generando síndrome compartimental y necrosis de piel. El yeso moderno de una pierna y media ('walking' o 'single-leg spica' con flexión de cadera de 45–60°, abducción de 30° y rodilla a 45°) permite higiene fácil, se cabe en sillas infantiles adaptadas y requiere control radiográfico a los siete y catorce días para detectar pérdida de reducción en varo o acortamiento excesivo.",
                            "Con los clavos elásticos de titanio evita tres errores clásicos de segundo año: primero, usar clavos de distinto diámetro (produce desviación angular asimétrica); segundo, dejar el vértice de la curva fuera del foco de fractura o enrollar un clavo alrededor del otro ('fenómeno en sacacorchos'), lo que anula la estabilidad en tres puntos; y tercero, dejar los extremos distales sobresaliendo más de 1.5–2 cm o doblados en ángulo agudo contra el tracto iliotibial, causa número uno de irritación dolorosa, bursitis y limitación de la flexión de rodilla. Los TEN se retiran habitualmente a los seis a nueve meses una vez confirmada consolidación cortical completa.",
                            "Finalmente, aplica siempre el filtro etiológico según la edad de marcha: una fractura de fémur en un niño menor de doce a dieciocho meses que todavía NO camina tiene una asociación documentada del 30% al 80% con maltrato infantil (o en menor medida osteogénesis imperfecta), por lo que exige automáticamente exploración física exhaustiva, trabajo social y serie esquelética completa.",
                        ],
                        "figura": fig_png("inf-nb3-femur-fuerzas", "Balance de fuerzas musculares y prevención del varo en fracturas diafisarias femorales."),
                    },
                    {
                        "titulo": "Fracturas diafisarias de antebrazo pediátrico: límites de remodelación y fijación",
                        "rotulos": [
                            "Angulación aceptable según edad y tercio diafisario",
                            "Técnica de moldeo del yeso braquipalmar e índice de yeso",
                            "Indicaciones de clavos elásticos intramedulares (ESIN) en radio y cúbito",
                        ],
                        "puntos": [
                            "Las fracturas diafisarias de ambos huesos del antebrazo son extremadamente comunes en niños y la gran mayoría consolidan excelentemente con reducción cerrada y yeso braquipalmar bien moldeado durante seis semanas. A diferencia del radio distal, la diáfisis media y proximal tiene menor capacidad de remodelación porque está lejos de la fisis distal y el arco radial es indispensable para la pronosupinación: como regla clínica práctica, en niños menores de ocho a diez años (con al menos dos años de crecimiento remanente) se toleran hasta 15 grados de angulación en el tercio distal/medio y hasta 10 grados en el tercio proximal, mientras que en mayores de diez años el límite cae a menos de 10 grados y malrotación cero, sin aceptar nunca pérdida completa del espacio interóseo.",
                            "El secreto para que una fractura de antebrazo no se desplace dentro del yeso no es apretarlo, sino el moldeo interóseo de tres puntos y el índice de yeso ('cast index', definido en la radiografía lateral como el diámetro interno sagital del yeso dividido entre el diámetro interno coronal en la AP a nivel de la fractura): un yeso correctamente ovalado (plano por las caras palmar y dorsal empujando la membrana interósea) tiene un índice de yeso menor de 0.7–0.8, lo cual reduce drásticamente el riesgo de reangulación. Además, exige control radiográfico semanal durante las primeras dos a tres semanas porque hasta el 20% se redesplazan cuando cede el edema inicial.",
                            "Las indicaciones de fijación quirúrgica en antebrazo pediátrico son: fractura irreductible o pérdida de reducción más allá de los límites aceptables, fractura abierta, codo flotante, re-fractura (especialmente frecuente en los primeros seis meses) y adolescentes cercanos a la madurez esquelética (en mayores de 14–15 años con canal estrecho y fisis casi cerradas se prefiere osteosíntesis con placas de 3.5 mm como en adultos). En escolares, el método de elección es el enclavado intramedular elástico (ESIN) de ambos huesos (clavo radial retrógrado desde la metáfisis distal lateral evitando el nervio radial superficial y clavo cubital anterógrado desde el olécranon o retrógrado), cuidando no realizar más de tres intentos cerrados repetidos para evitar síndrome compartimental iatrogénico.",
                        ],
                        "figura": fig_png("sup-nb3-galeazzi", "Preservación del arco radial y del espacio interóseo en las fracturas diafisarias de ambos huesos del antebrazo."),
                        "ejercicio": {
                            "pregunta": "¿Qué es el índice de yeso ('cast index') en una fractura diafisaria de antebrazo pediátrico y qué valor confirma un moldeo ovalado eficaz contra el redesplazamiento?",
                            "respuesta": "Es el cociente entre el diámetro interno sagital y el diámetro interno coronal del yeso a nivel de la fractura; un valor menor de 0.7–0.8 confirma un buen moldeo ovalado sobre la membrana interósea.",
                        },
                    },
                    {
                        "titulo": "Fracturas diafisarias de tibia pediátrica y fractura de los primeros pasos (toddler)",
                        "rotulos": [
                            "Fractura del niño pequeño ('toddler fracture') y diagnóstico diferencial",
                            "Límites de alineación en tibia diafisaria y vigilancia de síndrome compartimental",
                            "Opciones quirúrgicas: clavos elásticos (TEN) frente a fijación externa",
                        ],
                        "puntos": [
                            "La fractura 'toddler' o de los primeros pasos es una fractura espiroidea no desplazada del tercio distal de la tibia con peroné intacto que ocurre en niños de nueve meses a tres años tras un giro menor del pie al tropezar o bajar de una resbaladilla. A menudo la radiografía inicial es normal o muestra una línea capilar apenas visible en la proyección oblicua; el niño rechaza apoyar la pierna sin fiebre ni signos inflamatorios (diferencia clave frente a artritis séptica o osteomielitis). Se trata con bota corta o yeso corto por tres semanas (muchos centros usan bota removible) con curación absoluta sin secuelas.",
                            "En fracturas diafisarias desplazadas de tibia en niños mayores, el manejo conservador con yeso inguinopédico (largo) durante tres a cuatro semanas seguido de bota corta (PTB o Sarmiento) sigue siendo eficaz en la mayoría de los casos cerrados de baja energía. Los límites de alineación aceptables son más estrictos que en fémur porque la tibia remodela peor en el plano coronal: máximo 5 grados de varo (el varo NO remodela bien y empeora con peroné intacto), máximo 10 grados de valgo o recurvatum/procurvatum, menos de 1 cm de acortamiento y cero malrotación. Vigila estrechamente los compartimentos de la pierna, especialmente en fracturas abiertas, alta energía o politrauma, recordando las '3 A' pediátricas.",
                            "Se indica fijación quirúrgica en fracturas de tibia pediátrica inestables, abiertas (Gustilo II–III), politrauma, rodilla flotante, adolescentes con pérdida de reducción o síndrome compartimental. En escolares con fisis abiertas se prefieren dos clavos elásticos de titanio (TEN) anterógrados desde la metáfisis proximal (respetando la tuberosidad tibial anterior para no causar recurvatum por cierre de la apófisis) o fijación externa temporal en fracturas expuestas graves con pérdida de cobertura.",
                        ],
                        "figura": fig_png("inf-nb3-tibia-clavo", "Alineación coronal estricta de la tibia evitando varo residual y respetando la fisis proximal y la tuberosidad anterior."),
                    },
                    {
                        "titulo": "Maltrato infantil (trauma no accidental): banderas rojas clínicas y radiográficas",
                        "rotulos": [
                            "Incongruencia historia-desarrollo y signos cutáneos de alarma (TEN-4-FACESp)",
                            "Fracturas de alta especificidad diagnóstica: esquina, asa de cubo y costillas posteriores",
                            "Fracturas de especificidad moderada y diagnóstico diferencial obligado",
                        ],
                        "puntos": [
                            "El traumatólogo pediátrico y el residente de guardia son frecuentemente la primera y única barrera capaz de salvar la vida de un niño víctima de maltrato físico (trauma no accidental, TNA): hasta el 30–50% de los niños fallecidos por abuso tuvieron consultas previas por fracturas o hematomas que pasaron desapercibidos. Las banderas rojas de la historia clínica son: mecanismo incompatible con la energía de la fractura (ejemplo: fractura femoral o craneal tras 'caerse de un colchón bajo'), historia incoherente con la etapa de desarrollo motor (bebé de tres meses 'que rodó y se cayó solo'), versiones cambiantes entre cuidadores y retraso injustificado en buscar atención médica. En la piel aplica la regla TEN-4-FACESp: cualquier hematoma en Torso, Orejas o Cuello en menores de 4 años, o CUALQUIER hematoma en un lactante menor de 4 meses ('those who don't cruise rarely bruise'), es altamente sospechoso de maltrato.",
                            "Radiográficamente, las fracturas con ALTA ESPECIFICIDAD para maltrato infantil son: primero, la lesión metafisaria clásica (CML) en forma de fractura en esquina ('corner fracture') o en asa de cubo ('bucket-handle fracture') en fémur distal, tibia proximal/distal o húmero proximal, producida por sacudida violenta o torsión forzada al sujetar al lactante por las extremidades; segundo, fracturas de arcos costales posteriores (por compresión anteroposterior del tórax al sujetar al bebé); y tercero, fracturas de escápula, apófisis espinosas o esternón en ausencia de accidente vehicular grave.",
                            "Las fracturas de especificidad moderada pero alto valor de alerta según el contexto incluyen: fracturas múltiples en distintos estadios de consolidación (unas agudas, otras con callo blando y otras remodeladas), fracturas bilaterales, fractura de fémur en niño no deambulador (<12–18 meses), fractura diafisaria de húmero en menores de 18 meses (especialmente no supracondílea) y fracturas complejas de cráneo. Antes de concluir el diagnóstico, descarta siempre causas médicas imitadoras mediante laboratorio y clínica dirigida: osteogénesis imperfecta (escleras azules, historia familiar, huesos wormianos), raquitismo carencial o renal (calcio, fósforo, fosfatasa alcalina, 25-OH vitamina D, PTH), enfermedad de Menkes y escorbuto.",
                        ],
                        "figura": fig_svg("r2-ped1-femur-maltrato", "Patrones fracturarios de alta especificidad en maltrato infantil frente a lesiones accidentales comunes."),
                        "ejercicio": {
                            "pregunta": "Ingresa un lactante de 5 meses con llanto irritable y edema del muslo izquierdo. La madre refiere que 'se atoró en los barrotes de la cuna'. La radiografía muestra una fractura metafisaria en asa de cubo del fémur distal y callo antiguo en dos arcos costales posteriores. ¿Qué sospechas y qué dos pasos obligatorios debes activar?",
                            "respuesta": "Altísima sospecha de maltrato infantil (trauma no accidental). Debes: 1) hospitalizar al lactante para garantizar su seguridad física inmediata y notificar al equipo de protección infantil/trabajo social y autoridades legales conforme a la ley; y 2) completar serie esquelética completa, fondo de ojo y laboratorio metabólico/coagulación.",
                        },
                    },
                    {
                        "titulo": "Protocolo médico-legal completo ante sospecha de trauma no accidental",
                        "rotulos": [
                            "Serie esquelética estandarizada y repetición a las 2 semanas",
                            "Estudios complementarios: fondo de ojo, neuroimagen y perfil óseo",
                            "Documentación objetiva sin confrontación y obligación legal de notificación",
                        ],
                        "puntos": [
                            "Cuando existe sospecha razonable de maltrato en un niño menor de dos años (y selectivamente entre dos y cinco años), solicita una SERIE ESQUELÉTICA COMPLETA según protocolo radiológico estandarizado (radiografías dedicadas individuales de cada hueso largo, manos, pies, tórax AP y oblicuas para costillas, columna y cráneo; nunca un 'babygram' de cuerpo entero que oculta lesiones metafisarias sutiles). Además, programa una segunda serie esquelética de seguimiento a las dos semanas (excluyendo cráneo y pelvis si fueron normales), porque hasta el 20% de las fracturas costales y metafisarias ocultas solo se hacen visibles cuando aparece el callo perióstico.",
                            "El abordaje integral es multidisciplinario: solicita valoración oftalmológica urgente con fondo de ojo dilatado (para descartar hemorragias retinianas multilaminares del síndrome del niño sacudido), tomografía o resonancia cerebral en menores de seis a doce meses o ante signos neurológicos, pruebas de coagulación (BH, TP, TTPa, factor von Willebrand si predominan hematomas) y perfil de metabolismo óseo (calcio, fósforo, fosfatasa alcalina, PTH y vitamina D).",
                            "En tu nota clínica y trato con los cuidadores mantén una postura estrictamente profesional, empática y NO acusatoria (confrontar agresivamente a los padres puede hacer que huyan del hospital poniendo en riesgo vital al menor): documenta textualmente entre comillas la historia relatada, mide y fotografía las lesiones cutáneas, ingresa al menor para protección mientras interviene el equipo de trabajo social y pediatría, y cumple la obligación legal de notificación ante el Ministerio Público o procuraduría de protección de niñas, niños y adolescentes.",
                        ],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Rigor diagnóstico, documentación clínica objetiva y deber legal de protección del menor ante sospecha de maltrato."),
                    },
                    {
                        "titulo": "Fracturas patológicas infantiles benignas y checklist de guardia pediátrica",
                        "rotulos": [
                            "Quiste óseo simple (unicameral) y signo del fragmento caído",
                            "Fibroma no osificante y quiste óseo aneurismático",
                            "Checklist de alta y red flags para padres en trauma diafisario infantil",
                        ],
                        "puntos": [
                            "No toda fractura de baja energía en un niño es maltrato: al revisar cualquier radiografía pediátrica inspecciona la arquitectura del hueso buscando lesiones líticas subyacentes. La causa más común de fractura patológica benigna infantil es el quiste óseo simple o unicameral (localizado típicamente en la metáfisis proximal de húmero o fémur, central y bien delimitado): cuando se fractura, un fragmento cortical cae al fondo líquido del quiste formando el clásico 'signo del fragmento caído'. La mayoría de los quistes humerales consolidan tras la fractura con cabestrillo o inmovilización conservadora, y si recurren se tratan con aspiración e inyección o curetaje e injerto; en cuello femoral requieren fijación profiláctica por alto riesgo de coxa vara o necrosis.",
                            "Las otras dos lesiones benignas frecuentes son el fibroma no osificante (lesión cortical excéntrica 'no tocar' con borde esclerótico festoneado en metáfisis de rodilla; solo requiere vigilancia o curetaje si supera el 50% del diámetro cortical con riesgo de fractura) y el quiste óseo aneurismático (lesión excéntrica expansiva con niveles líquido-líquido en la resonancia magnética que exige biopsia para descartar osteosarcoma telangiectásico antes del curetaje agresivo).",
                            "Antes de egresar a cualquier paciente pediátrico con yeso diafisario entrega instrucciones escritas claras sobre los signos de alarma (dolor que escala pese a analgesia, irritabilidad inconsolable, dedos pálidos, fríos o entumecidos, mal olor o humedad del yeso), programa su control radiográfico a los siete días y verifica siempre que el hogar y la historia clínica sean completamente seguros.",
                        ],
                        "figura": fig_png("bases-nb3-consolidacion", "Evaluación de la arquitectura ósea cortical y seguimiento seriado de la consolidación pediátrica."),
                    },
                ],
                "guias": [
                    {"texto": "AAOS Clinical Practice Guideline — Management of Pediatric Diaphyseal Femur Fractures", "url": "https://www.aaos.org/quality/quality-programs/pediatric-programs/"},
                    {"texto": "AO Surgery Reference — Pediatric Femoral Shaft & Forearm Shaft", "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/pediatric-trauma"},
                    {"texto": "PubMed — American Academy of Pediatrics: Evaluating Children With Fractures for Child Physical Abuse", "url": "https://pubmed.ncbi.nlm.nih.gov/24470642/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuál es el tratamiento de elección de una fractura diafisaria de fémur en un lactante de 0 a 6 meses?", "Arnés de Pavlik durante 3–4 semanas (consolidación rápida, excelente remodelación y mejor higiene que el yeso espica)."),
                card(2, "¿Cuál es el tratamiento estándar en fémur diafisario de 6 meses a 5 años con acortamiento <2 cm?", "Yeso pelvipédico (espica) precoz bajo sedación, tolerando 1–2 cm de cabalgamiento por el sobrecrecimiento fisiológico esperado."),
                card(3, "¿Qué requisitos debe cumplir un niño de 5 a 11 años para elegir clavos elásticos de titanio (TEN) en fémur?", "Peso <49 kg y fractura longitudinalmente estable (transversa u oblicua corta); cada clavo debe medir ~40% del diámetro del istmo (80% entre ambos)."),
                card(4, "¿Por qué está prohibido usar un clavo femoral con punto de entrada en la fosa piriforme en adolescentes con fisis abierta?", "Porque lesiona las ramas ascendentes de la arteria circunfleja femoral medial y causa necrosis avascular de la cabeza femoral; se debe usar clavo con entrada trocantérica lateral."),
                card(5, "¿Qué implante se prefiere en fracturas femorales conminutas/espiroideas largas o en niños de 5–11 años con peso >49 kg?", "Placa puente submuscular (MIPO) respetando la fisis distal y el periostio, evitando acortamiento y varo de los TEN."),
                card(6, "¿Cuál es el límite de angulación aceptable en fracturas diafisarias de antebrazo en mayores de 10 años?", "Menos de 10 grados de angulación, cero malrotación y conservación del espacio interóseo."),
                card(7, "¿Qué es el 'cast index' (índice de yeso) en antebrazo pediátrico y cuál es el valor ideal?", "Cociente diámetro interno sagital / coronal del yeso a nivel de la fractura; ideal <0.7–0.8 para evitar reangulación."),
                card(8, "¿Qué es una fractura 'toddler' (de los primeros pasos)?", "Fractura espiroidea no desplazada de tibia distal con peroné intacto en niños de 9 meses a 3 años tras giro menor; curación completa con yeso corto o bota 3 semanas."),
                card(9, "¿Qué fracturas tienen ALTA especificidad diagnóstica para maltrato infantil (trauma no accidental)?", "Lesión metafisaria clásica (en esquina o asa de cubo), fracturas de arcos costales posteriores, escápula, esternón y apófisis espinosas."),
                card(10, "¿Qué significa la regla dermatológica TEN-4-FACESp en maltrato infantil?", "Hematomas en Torso, Orejas o Cuello en menores de 4 años, o cualquier hematoma en lactantes menores de 4 meses, son banderas rojas de maltrato."),
                card(11, "¿Por qué se repite la serie esquelética a las 2 semanas en menores de 2 años con sospecha de maltrato?", "Porque hasta el 20% de las fracturas ocultas (costillas y metáfisis) solo se vuelven visibles al formarse callo perióstico."),
                card(12, "¿Qué es el signo del fragmento caído y en qué lesión benigna infantil aparece?", "Un fragmento cortical que cae al fondo líquido de un quiste óseo simple (unicameral) fracturado, clásicamente en húmero proximal."),
            ],
            "preguntas": [
                preg(1, "Un niño de 8 años que pesa 32 kg sufre fractura transversa de tercio medio de fémur derecho tras caída en bicicleta. ¿Cuál es el tratamiento quirúrgico de primera línea?", [
                    ("Dos clavos intramedulares elásticos de titanio (TEN) retrógrados ocupando el 80% del istmo.", True, "Correcto: edad 5–11 años, peso <49 kg y patrón transverso estable es la indicación ideal de TEN."),
                    ("Clavo intramedular rígido anterógrado con entrada por la fosa piriforme.", False, "Contraindicado en fisis abierta por riesgo de necrosis avascular de la cabeza femoral."),
                    ("Arnés de Pavlik durante 6 semanas.", False, "El arnés de Pavlik es solo para lactantes de 0 a 6 meses."),
                    ("Prótesis total de cadera cementada.", False, "Absolutamente inapropiado en traumatología pediátrica."),
                ]),
                preg(2, "Un adolescente de 13 años que pesa 62 kg presenta una fractura diafisaria de fémur. Seleccionas un clavo intramedular rígido bloqueado pediátrico. ¿Dónde debe ubicarse el punto de entrada proximal?", [
                    ("En la punta del trocánter mayor (entrada trocantérica lateral).", True, "Correcto: la entrada trocantérica lateral evita la fosa piriforme y protege la arteria circunfleja femoral medial."),
                    ("En el centro exacto de la fosa piriforme.", False, "La fosa piriforme atraviesa el territorio vascular de la cabeza femoral en crecimiento."),
                    ("A través de la fisis capital femoral.", False, "Destruiría la placa de crecimiento proximal y la articulación."),
                    ("En el trocánter menor por vía medial.", False, "No es un punto de entrada anatómico seguro."),
                ]),
                preg(3, "Un niño de 9 años con peso de 54 kg sufre una fractura diafisaria de fémur espiroidea larga altamente conminuta. ¿Cuál es la opción más estable que protege las fisis y evita acortamiento?", [
                    ("Placa puente submuscular lateral (MIPO) respetando las fisis.", True, "Correcto: en fracturas inestables longitudinalmente y peso >49 kg, los TEN fallan por acortamiento y varo; la placa submuscular es superior."),
                    ("Dos clavos elásticos de titanio de 2.0 mm.", False, "Insuficientes en peso >49 kg y patrón conminuto inestable."),
                    ("Yeso pelvipédico inmediato por 10 semanas.", False, "En niños mayores de 5–6 años el yeso espica genera alta tasa de consolidación viciosa y pésima tolerancia."),
                    ("Reposo en cama sin inmovilización.", False, "Conduce a dolor intenso y deformidad grave."),
                ]),
                preg(4, "Una niña de 22 meses llega porque desde ayer se niega a apoyar el pie derecho tras bajar de un sillón. Está afebril, alegre al jugar sentada y tiene sensibilidad leve en la tibia distal sin edema importante; la radiografía AP parece normal pero la oblicua revela un trazo espiroideo capilar en tibia distal con peroné intacto. ¿Cuál es el diagnóstico y manejo?", [
                    ("Fractura 'toddler' (de los primeros pasos); bota corta de yeso o bota removible durante 3 semanas.", True, "Correcto: cuadro clásico de fractura de los primeros pasos con pronóstico excelente."),
                    ("Artritis séptica de tobillo; artrotomía de urgencia.", False, "Está afebril, sin signos inflamatorios y tiene fractura demostrada en la oblicua."),
                    ("Enclavado elástico con TEN de urgencia.", False, "Es una fractura estable no desplazada que cura sin cirugía."),
                    ("Sospecha definitiva de osteosarcoma; biopsia incisional.", False, "No hay lesión lítica ni destructiva."),
                ]),
                preg(5, "¿Cuál de los siguientes hallazgos radiográficos posee la MAYOR especificidad para maltrato infantil (trauma no accidental)?", [
                    ("Fractura metafisaria en esquina o en asa de cubo y fracturas de arcos costales posteriores en un lactante.", True, "Correcto: las lesiones metafisarias clásicas y las costales posteriores tienen la máxima especificidad para trauma no accidental."),
                    ("Fractura en tallo verde de clavícula en un niño de 7 años que cayó de bicicleta.", False, "Fractura accidental común compatible con la edad y mecanismo."),
                    ("Fractura en rodete de radio distal en un niño de 9 años jugando futbol.", False, "Fractura accidental clásica de baja energía."),
                    ("Fractura espiroidea no desplazada de tibia distal en un niño de 2 años que camina.", False, "Corresponde habitualmente a fractura toddler accidental."),
                ]),
                preg(6, "Un niño de 4 meses que aún no rueda ni camina ingresa con fractura diafisaria de fémur derecho. Los padres dan historias contradictorias y notas un hematoma en el pabellón auricular izquierdo. ¿Qué combinación de estudios y acciones es OBLIGATORIA?", [
                    ("Hospitalizar para protección, notificar a trabajo social/autoridad legal, solicitar serie esquelética dedicada completa, fondo de ojo, neuroimagen y perfil de metabolismo óseo/coagulación.", True, "Correcto: combina protección inmediata del menor, cumplimiento legal, búsqueda de lesiones ocultas (serie esquelética + retina + SNC) y descarte de imitadores médicos."),
                    ("Colocar arnés de Pavlik y dar de alta a domicilio con cita en 2 semanas para no incomodar a los padres.", False, "Devolver un lactante a un entorno posiblemente abusivo conlleva alto riesgo de muerte o lesión cerebral grave."),
                    ("Tomar una sola radiografía panorámica de cuerpo entero ('babygram') y no notificar hasta tener confesión.", False, "El babygram pierde lesiones metafisarias y costales; la notificación se basa en sospecha razonable, nunca en confesión."),
                    ("Confrontar agresivamente a los padres en la sala de espera sin avisar a pediatría.", False, "La confrontación hostil puede precipitar fuga y daño al menor; se actúa con calma profesional y en equipo."),
                ]),
                preg(7, "En el tratamiento conservador de una fractura diafisaria de tibia pediátrica, ¿qué deformidad residual es la MENOS tolerada por su escasa remodelación y tendencia a empeorar cuando el peroné está intacto?", [
                    ("Deformidad en varo (>5 grados).", True, "Correcto: el varo tibial remodela pobremente y tiende a progresar cuando el peroné intacto actúa como puntal lateral."),
                    ("Acortamiento de 5 mm.", False, "Un acortamiento leve (<1 cm) se compensa fácilmente con el crecimiento."),
                    ("Valgo leve de 5 grados.", False, "Hasta 10 grados de valgo suele ser mejor tolerado en niños pequeños."),
                    ("Traslación lateral del 30% con ejes paralelos.", False, "La traslación lateral con buena alineación angular remodela completamente en niños."),
                ]),
                preg(8, "Un niño de 10 años sufre caída leve jugando basquetbol y presenta dolor en el hombro. La radiografía muestra fractura de húmero proximal a través de una cavidad lítica central bien delimitada con una esquirla ósea en el fondo de la lesión. ¿Qué diagnóstico y signo radiográfico identificas?", [
                    ("Quiste óseo simple (unicameral) con el signo del fragmento caído.", True, "Correcto: es la lesión patológica benigna más frecuente del húmero proximal infantil y el fragmento caído es patognomónico de cavidad líquida."),
                    ("Osteosarcoma convencional con triángulo de Codman.", False, "El osteosarcoma produce destrucción cortical agresiva, reacción perióstica en sol naciente y masa de partes blandas."),
                    ("Fibroma no osificante con matriz condroide.", False, "El fibroma no osificante es excéntrico cortical, no central líquido."),
                    ("Osteomielitis crónica con secuestro diafisario.", False, "No hay fiebre, esclerosis reactiva ni secuestro inflamatorio."),
                ]),
            ],
            "caso": {
                "titulo": "Lactante de 7 meses con fractura femoral y hematomas atípicos",
                "intro": "Un lactante varón de 7 meses (que aún no se pone de pie ni camina) es traído por su padrastro 48 horas después de 'haberse golpeado el muslo con un juguete de plástico'. El niño luce irritable y protege el muslo izquierdo.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La radiografía confirma una fractura diafisaria transversa de fémur izquierdo. Al desvestirlo por completo notas un hematoma amarillo-verdoso detrás de la oreja derecha y otro en la espalda. ¿Cuál es tu primera valoración clínica y ortopédica?",
                        "opciones": [
                            {"t": "Sospecha alta de maltrato infantil (fémur en no deambulador + retraso en consulta + hematomas en oreja y torso TEN-4); hospitalizar para protección, inmovilizar el fémur y activar protocolo multidisciplinario.", "ok": True, "next": "n2", "fb": "Exacto: múltiples banderas rojas obligan a proteger al menor mediante ingreso hospitalario antes de cualquier otra gestión."},
                            {"t": "Colocar arnés de Pavlik en urgencias y citar en 10 días en consulta externa.", "ok": False, "next": "n1", "fb": "Nunca des de alta a un lactante con sospecha de maltrato; además a los 7 meses suele preferirse yeso espica tras completar el protocolo."},
                            {"t": "Operar de urgencia con clavo rígido trocantérico esa misma noche.", "ok": False, "next": "n1", "fb": "Un lactante de 7 meses jamás lleva clavo rígido; se trata ortopédicamente tras garantizar seguridad y estudios completos."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Con el lactante ingresado y analgésico IV instalado, ¿qué estudios debes solicitar junto con pediatría para documentar lesiones ocultas y descartar diagnósticos diferenciales médicos?",
                        "opciones": [
                            {"t": "Serie esquelética completa dedicada (no babygram), fondo de ojo dilatado, TC/RM craneal, tiempos de coagulación y perfil de metabolismo óseo (Ca, P, FA, PTH, vitamina D).", "ok": True, "next": "n3", "fb": "Correcto: el protocolo completo busca fracturas ocultas y hemorragias intracraneales/retinianas al tiempo que descarta trastornos óseos o hemorrágicos."},
                            {"t": "Solo una radiografía panorámica de cuerpo entero ('babygram').", "ok": False, "next": "n2", "fb": "El babygram carece de resolución para fracturas metafisarias en esquina y arcos costales posteriores."},
                            {"t": "Ningún otro estudio porque la fractura femoral ya está diagnosticada.", "ok": False, "next": "n2", "fb": "Hasta un tercio de los lactantes maltratados presentan fracturas ocultas o lesiones intracraneales silenciosas."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "La serie esquelética detecta dos fracturas costales posteriores con callo y una fractura en esquina en la tibia contralateral; el metabolismo óseo y la coagulación son normales. Trabajo social y la autoridad de protección infantil están notificados. ¿Qué tratamiento ortopédico eliges para el fémur de este niño de 7 meses?",
                        "opciones": [
                            {"t": "Yeso pelvipédico (espica) precoz bajo sedación en posición fisiológica segura (evitando 90-90) y seguimiento radiográfico, además de repetir serie esquelética a las 2 semanas.", "ok": True, "next": "fin", "fb": "Excelente: entre 6 meses y 5 años el yeso pelvipédico precoz es el tratamiento de elección y la serie esquelética de control a las 2 semanas completa la documentación legal."},
                            {"t": "Clavos elásticos de titanio (TEN) retrógrados.", "ok": False, "next": "n3", "fb": "Los TEN se indican a partir de los 5 años, no a los 7 meses."},
                            {"t": "Fijador externo monolateral por 3 meses.", "ok": False, "next": "n3", "fb": "Innecesario en una fractura femoral cerrada simple de un lactante."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: reconociste la regla TEN-4 y las banderas rojas de maltrato, activaste protección hospitalaria y estudios completos sin confrontar, y trataste el fémur conforme a la edad del lactante.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "En esta clase unimos dos habilidades críticas del R2 de ortopedia: cómo tratar fracturas diafisarias de fémur, antebrazo y tibia según la edad exacta del niño, y cómo detectar y proteger a un menor víctima de maltrato infantil. Lo que aprendas hoy literalmente puede salvar una vida en una guardia nocturna.",
                "puentes": [
                    "Empecemos por la escalera por edad y peso del fémur pediátrico, desde el arnés de Pavlik hasta el clavo trocantérico lateral.",
                    "Revisemos ahora los detalles que evitan complicaciones en el yeso pelvipédico y con los clavos elásticos de titanio.",
                    "Pasemos al antebrazo pediátrico: cuánto remodela, qué es el índice de yeso y cuándo pasar a clavos elásticos.",
                    "Veamos la tibia infantil, desde la fractura toddler de los primeros pasos hasta el cuidado contra el varo residual.",
                    "Entremos al bloque más delicado de la clase: las banderas rojas clínicas TEN-4 y las fracturas de alta especificidad en maltrato infantil.",
                    "Revisemos paso a paso el protocolo médico-legal: serie esquelética dedicada, fondo de ojo, descarte de imitadores y notificación sin confrontación.",
                    "Cerremos diferenciando las fracturas patológicas benignas infantiles como el quiste óseo simple con el signo del fragmento caído.",
                ],
                "cierre": "Bien hecho. Recuerda siempre: entrada trocantérica lateral en adolescentes para proteger la irrigación de la cabeza femoral, índice de yeso menor de 0.7 en antebrazo, y cero tolerancia a dejar pasar un fémur en no deambulador o una fractura en asa de cubo. En la siguiente clase nos vamos a la cadera infantil: displasia del desarrollo de la cadera.",
            },
        },

        # =====================================================================
        # TEMA 4: Displasia del desarrollo de la cadera (DDC)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped1-ddc",
            "titulo": "Displasia del desarrollo de la cadera (DDC)",
            "anio": "R2",
            "bloque": 3,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Cribado neonatal, ecografía de Graf, Pavlik y reducción de DDC",
            "minutos": 18,
            "preguntaInicial": "Una lactante de 2 meses lleva 4 semanas con arnés de Pavlik por una cadera Graf IV que sigue luxada en la ecografía: ¿por qué debes suspender el arnés hoy mismo en vez de apretar las correas?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "objetivo": "Ejecutar el cribado clínico y ecográfico (Graf) de la displasia del desarrollo de la cadera, interpretar radiografías de pelvis en lactantes mayores, indicar correctamente el arnés de Pavlik evitando sus complicaciones y dominar el algoritmo quirúrgico de los 6 meses en adelante.",
                "secciones": [
                    {
                        "titulo": "Espectro clínico, epidemiología y factores de riesgo de la DDC",
                        "rotulos": [
                            "Del término 'luxación congénita' al espectro dinámico de la DDC",
                            "Las 4F de riesgo y la tríada de empaquetamiento intrauterino",
                            "Por qué la cadera izquierda es la más afectada",
                        ],
                        "puntos": [
                            "La displasia del desarrollo de la cadera (DDC) abarca un espectro continuo de inestabilidad y malformación acetabular que va desde una displasia acetabular leve sin luxación, pasando por la cadera subluxable o luxable, hasta la luxación teratológica irreductible. Se abandonó el viejo término 'luxación congénita' porque la cadera puede parecer normal al nacer y evolucionar hacia displasia o luxación en las primeras semanas por factores posnatales como envolver al bebé con las piernas extendidas y juntas ('taco' o swaddling apretado), mientras que el porteo ergonómico con caderas flexionadas y abducidas protege el desarrollo acetabular.",
                            "La regla clínica de las '4F' resume los factores de riesgo más consistentes: sexo Femenino (relación 4–6:1 por mayor sensibilidad a la relaxina materna), Primogénito ('First-born' por útero más tenso), presentación pélvica o podálica ('Feet-first' / breech, el factor de riesgo individual más fuerte con incremento de 5–10 veces incluso si nace por cesárea) y antecedente Familiar de primer grado. También se asocia a oligohidramnios y a las deformidades de empaquetamiento intrauterino (tortícolis muscular congénita y metatarso aducto), por lo que encontrar cualquiera de ellas obliga a explorar con lupa las caderas.",
                            "La cadera izquierda se afecta hasta en el 60% de los casos (y es bilateral en el 20%) debido a la posición intrauterina fetal más común —occipitoilíaca izquierda anterior—, en la cual la cadera izquierda del feto queda comprimida en aducción contra el promontorio sacro materno, limitando su abducción fisiológica durante el tercer trimestre.",
                        ],
                        "figura": fig_svg("r2-ped1-ddc-graf", "Espectro clínico de la DDC, factores de riesgo 4F, ecografía de Graf y escalera terapéutica por edad."),
                    },
                    {
                        "titulo": "Exploración física secuencial según la edad del lactante",
                        "rotulos": [
                            "Recién nacido (<2–3 meses): maniobras de Ortolani y Barlow sin confundir clics",
                            "Lactante mayor (>3 meses): limitación de abducción y signo de Galeazzi",
                            "Niño deambulador (>12 meses): marcha de Trendelenburg y cojera indolora",
                        ],
                        "puntos": [
                            "La exploración de cadera debe realizarse siempre con el recién nacido relajado, tibio y sobre una superficie firme, evaluando UNA cadera a la vez mientras la otra mano estabiliza firmemente la pelvis. En menores de dos a tres meses las dos maniobras diagnósticas son Ortolani y Barlow (recuerda 'O = Open/In, B = Back/Out'): la maniobra de Ortolani se realiza con cadera y rodilla a noventa grados abduciendo suavemente el muslo mientras los dedos medio y anular levantan el trocánter mayor hacia adelante; es POSITIVA cuando una cadera que estaba luxada se REDUCE dentro del acetábulo produciendo un resalte palpable grave ('clunk'). La maniobra de Barlow parte de una cadera reducida, realiza ligera aducción y aplica presión axial suave hacia posterior ('pistón'); es POSITIVA cuando la cabeza femoral SE LUXA saliendo por el reborde posterior. Los chasquidos agudos secos ('clics') sin sensación de desplazamiento articular suelen ser benignos (fascia lata o ligamento redondo) y no equivalen a Ortolani positivo.",
                            "A partir de los tres meses de vida, la contractura progresiva de los músculos aductores e iliopsoas fija la cabeza femoral fuera del acetábulo, por lo que Ortolani y Barlow se vuelven negativos incluso en caderas francamente luxadas. Desde esa edad el signo clínico MÁS sensible en DDC unilateral es la limitación asimétrica de la abducción de cadera (<60 grados en flexión de noventa grados), acompañado del signo de Galeazzi o Allis (acortamiento aparente del fémur con la rodilla afectada más baja al flexionar ambas caderas y rodillas sobre la camilla). La asimetría de pliegues glúteos o del muslo es inespecífica (presente en hasta 30% de bebés sanos), pero nunca debe ignorarse si se acompaña de limitación de abducción.",
                            "En el niño que ya comenzó a caminar (mayor de 12–18 meses) con una DDC no diagnosticada, la presentación es una cojera indolora con marcha de Trendelenburg (caída de la hemipelvis contralateral al apoyar el lado afectado por insuficiencia del glúteo medio) en casos unilaterales, o marcha 'de pato' con hiperlordosis lumbar exagerada y ensanchamiento del periné en luxaciones bilaterales.",
                        ],
                        "figura": fig_png("bases-nb3-irrigacion-cadera", "Anatomía de la cabeza femoral, cápsula e irrigación circunfleja medial vulnerable en el lactante con DDC."),
                    },
                    {
                        "titulo": "Diagnóstico por imagen: ecografía de Graf (<4–6 meses) y radiografía de pelvis (>4–6 meses)",
                        "rotulos": [
                            "Cuándo pedir ecografía de cribado selectivo (6 semanas)",
                            "Medición de los ángulos alfa y beta de Graf y porcentaje de cobertura",
                            "Líneas de Hilgenreiner, Perkin, Shenton e índice acetabular en radiografía",
                        ],
                        "puntos": [
                            "Durante los primeros cuatro a seis meses de vida el núcleo de osificación de la cabeza femoral aún es cartilaginoso y radiolúcido, lo que hace que las radiografías simples sean poco confiables y que la ECOGRAFÍA DINÁMICA Y ESTÁTICA DE CADERA sea el estándar de oro. En recién nacidos con exploración normal pero factores de riesgo mayores (presentación podálica o antecedente familiar de primer grado), la guía AAOS recomienda realizar ecografía selectiva a las seis semanas de edad (no antes de las cuatro semanas para evitar falsos positivos por laxitud fisiológica neonatal), mientras que si existe Ortolani o Barlow positivo se remite de inmediato al ortopedista pediátrico sin esperar.",
                            "En el método estático de Graf (corte coronal estándar mostrando íleon recto, reborde acetabular y labrum), se miden dos ángulos: el ángulo ALFA (entre la línea basal del íleon y el techo ÓSEO acetabular; normal >=60 grados) y el ángulo BETA (entre la línea basal y el techo CARTILAGINOSO/labrum; normal <55 grados). Además se evalúa el porcentaje de cobertura de la cabeza femoral (normal >=50%). La clasificación de Graf ordena el manejo: tipo I es cadera madura normal (alfa >=60°); tipo IIa es inmadurez fisiológica en menores de 3 meses (alfa 50–59°, requiere vigilancia ecográfica); tipo IIb (50–59° en >3 meses), IIc (43–49°, cadera crítica), D (descentrada), III (subluxada/luxada con labrum evertido hacia arriba) y IV (luxada alta con labrum invertido interpuesto) son patológicas y requieren tratamiento activo.",
                            "A partir de los cuatro a seis meses, al aparecer el núcleo de osificación femoral, la radiografía AP de pelvis neutra pasa a ser el estudio de elección. Traza siempre cuatro referencias obligatorias: la línea horizontal de Hilgenreiner (por los cartílagos trirradiados), las líneas verticales de Perkin (desde el borde superolateral de cada acetábulo; la cabeza femoral debe ubicarse en el cuadrante INFEROMEDIAL), el arco continuo de Shenton (borde inferior del cuello femoral alineado con el borde superior del agujero obturador; su interrupción indica migración superior) y el índice acetabular (ángulo entre Hilgenreiner y el techo óseo; normal <30° al nacer, <25° a los seis meses y <20° a los dos años).",
                        ],
                        "figura": fig_svg("r2-ped1-ddc-graf", "Criterios cuantitativos de la ecografía de Graf (ángulos alfa/beta) y referencias radiográficas en lactantes mayores."),
                        "ejercicio": {
                            "pregunta": "Una lactante de 7 semanas nacida por cesárea en presentación pélvica tiene exploración normal, pero su ecografía de cadera reporta ángulo alfa de 46 grados y cobertura femoral del 38% (Graf IIc). ¿Cuál es la conducta correcta?",
                            "respuesta": "Iniciar tratamiento activo inmediato con arnés de Pavlik y control ecográfico en 2–3 semanas, pues un Graf IIc (alfa 43–49°) es una cadera críticamente displásica en riesgo inminente de descentrarse.",
                        },
                    },
                    {
                        "titulo": "Tratamiento de 0 a 6 meses: arnés de Pavlik, reglas de oro y complicaciones",
                        "rotulos": [
                            "Colocación exacta del arnés de Pavlik y mecanismo de reducción dinámica",
                            "La regla de las 3 a 4 semanas y prevención de la 'enfermedad de Pavlik'",
                            "Parálisis del nervio femoral y contraindicaciones del arnés",
                        ],
                        "puntos": [
                            "Entre el nacimiento y los seis meses de edad, el arnés de Pavlik es el tratamiento de primera línea para caderas displásicas, subluxadas o luxadas reductibles, alcanzando tasas de éxito superiores al 85–95% cuando se inicia precozmente. Es una ortesis DINÁMICA que posiciona las caderas en flexión de 90 a 100 grados (mediante las correas anteriores) y limita la aducción permitiendo abducción espontánea suave de 45 a 60 grados por gravedad (correas posteriores, sin forzarlas nunca), dirigiendo la cabeza femoral contra el centro del acetábulo para estimular su remodelación concéntrica mientras el bebé patea libremente.",
                            "El error más grave con el arnés de Pavlik es insistir indefinidamente en una cadera que no reduce: realiza SIEMPRE control clínico y ecográfico semanal o quincenal, y si tras TRES A CUATRO SEMANAS la cabeza femoral sigue luxada sin centrarse en el acetábulo, SUSPENDE DE INMEDIATO el arnés. Mantener un Pavlik fallido presiona la cabeza contra la pared posterior del acetábulo erosionándola y generando la llamada 'enfermedad de Pavlik', que dificulta enormemente la reducción quirúrgica posterior. Si la cadera sí reduce y estabiliza, el arnés se mantiene habitualmente seis a doce semanas (o hasta normalizar el ángulo alfa >=60° en ecografía) con retiro gradual según protocolo.",
                            "Vigila dos complicaciones técnicas clásicas del Pavlik: primero, la parálisis del nervio femoral (el niño deja de extender activamente la rodilla al patear), causada por hiperflexión excesiva (>110–120°) que comprime el nervio bajo el ligamento inguinal —se resuelve aflojando las correas anteriores o suspendiendo brevemente el arnés—; y segundo, la necrosis avascular (NAV) de la cabeza femoral si las correas posteriores se tensan forzando una abducción extrema. El Pavlik está contraindicado en luxaciones teratológicas rígidas (artrogriposis, mielomeningocele), en lactantes mayores de seis a ocho meses que ya se voltean con fuerza y en familias incapaces de cumplir el seguimiento semanal.",
                        ],
                        "figura": fig_svg("r2-ped1-ddc-graf", "Reglas técnicas del arnés de Pavlik: flexión 90–100°, abducción segura y regla de suspensión a las 3–4 semanas."),
                    },
                    {
                        "titulo": "Tratamiento de 6 a 18 meses: reducción cerrada, artrografía y zona segura de Ramsey",
                        "rotulos": [
                            "Evaluación bajo anestesia, tenotomía de aductores y artrografía dinámica",
                            "Concepto de zona segura de Ramsey y prevención de necrosis avascular",
                            "Confirmación obligatoria de reducción concéntrica con TC o RM en yeso",
                        ],
                        "puntos": [
                            "En lactantes de seis a dieciocho meses (o cuando fracasó el arnés de Pavlik), el manejo de elección es el examen bajo anestesia general, artrografía dinámica de cadera y reducción cerrada con yeso pelvipédico. La artrografía con medio de contraste define si la cabeza femoral asienta profundamente en el acetábulo (estancamiento medial de contraste menor de 2–3 mm) o si existen obstáculos anatómicos que bloquean la reducción concéntrica. Con frecuencia se realiza una tenotomía percutánea del tendón del aductor largo para relajar la tensión y ampliar la zona de estabilidad.",
                            "La maniobra clave para evitar la complicación más devastadora de la DDC —la necrosis avascular (NAV) de la cabeza femoral por compresión de la arteria circunfleja medial— es calcular la 'zona segura de Ramsey': el arco entre el ángulo de abducción máximo cómodo (sin tensión) y el ángulo mínimo en el que la cadera se vuelve a reluxar. El yeso pelvipédico debe inmovilizar la cadera en la llamada posición humana de Salter (flexión de 95 a 100 grados y abducción moderada de 45 a 55 grados, JAMÁS mayor de 60 grados ni en la vieja posición forzada 'de rana' con abducción extrema). Si la cadera solo se mantiene reducida con más de 60 grados de abducción o la artrografía muestra un gran acúmulo medial de contraste (>4–5 mm), la reducción cerrada ha fracasado y debes pasar a reducción abierta.",
                            "Inmediatamente después de colocar el yeso pelvipédico en quirófano (o al día siguiente), confirma OBLIGATORIAMENTE la reducción concéntrica dentro del yeso mediante resonancia magnética sin sedación (ideal, sin radiación y visualiza el cartílago) o tomografía de baja dosis en un solo corte axial. El yeso se cambia a las seis semanas bajo anestesia y suele completarse durante doce semanas totales, seguido a menudo de una férula de abducción nocturna para fomentar la maduración acetabular.",
                        ],
                        "figura": fig_png("bases-nb3-irrigacion-cadera", "Protección de la arteria circunfleja femoral medial evitando abducción forzada >60° durante la inmovilización en yeso pelvipédico."),
                    },
                    {
                        "titulo": "Reducción abierta y obstáculos anatómicos en DDC mayor de 18 meses",
                        "rotulos": [
                            "Obstáculos extraarticulares e intraarticulares que impiden la reducción",
                            "Abordaje medial (Ludloff/Ferguson) frente a anterior (Smith-Petersen)",
                            "Osteotomía de acortamiento femoral en luxaciones altas (>2–3 años)",
                        ],
                        "puntos": [
                            "Cuando la reducción cerrada falla o el niño se diagnostica después de los dieciocho meses de vida, la reducción abierta quirúrgica es indispensable para retirar sistemáticamente los obstáculos que bloquean la entrada de la cabeza femoral. Los obstáculos extraarticulares son el tendón tenso del iliopsoas (que comprime la cápsula anterior formando una constricción 'en reloj de arena') y los músculos aductores acortados. Los obstáculos intraarticulares clásicos son: el ligamento redondo engrosado y elongado, el tejido fibroadiposo pulvinar ocupando el fondo acetabular, el ligamento transverso acetabular contraído (que debe seccionarse inferiormente para abrir el acetábulo), la cápsula anteroinferior redundante y el limbus (labrum hipertrofiado e invertido; se realiza incisión radial o eversión suave pero JAMÁS se reseca porque contiene cartílago de crecimiento acetabular).",
                            "En menores de 12–18 meses algunos centros emplean el abordaje medial (Ludloff o Ferguson, entre pectíneo y aductor largo o entre gracilis y aductor largo), que da acceso directo al iliopsoas y ligamento transverso con mínima cicatriz, pero no permite realizar capsulorrafia ni osteotomía pélvica y conlleva riesgo teórico sobre la arteria circunfleja medial. Por ello, en mayores de dieciocho meses el abordaje estándar universal es el abordaje anterior de Smith-Petersen (con incisión estética en 'bikini' paralela al pliegue inguinal), que permite liberar todos los obstáculos, realizar una capsulorrafia en T firme para estabilizar la articulación y ejecutar simultáneamente una osteotomía pélvica si es necesario.",
                            "En niños mayores de dos a tres años con luxación alta crónica, bajar forzadamente la cabeza femoral hasta el acetábulo sin acortar el fémur genera una presión brutal sobre el cartílago y dispara la tasa de necrosis avascular; en esos casos se añade una osteotomía femoral subtrocantérica de acortamiento (1–2 cm, generalmente con corrección simultánea de la anteversión excesiva y ligero varo) fijada con placa pediátrica, logrando una reducción suave y sin tensión.",
                        ],
                        "figura": fig_png("inf-nb3-cadera-fracturas", "Relaciones anatómicas anteriores de la cadera y planificación de osteotomías femorales y pélvicas en DDC tardía."),
                    },
                    {
                        "titulo": "Osteotomías pélvicas para displasia acetabular residual y seguimiento hasta la madurez",
                        "rotulos": [
                            "Principios de Salter (redirección), Pemberton y Dega (acetabuloplastias)",
                            "Osteotomía periacetabular (PAO de Ganz) en adolescentes con trirradiado cerrado",
                            "Clasificación de Severin y vigilancia de displasia residual hasta el cierre fisario",
                        ],
                        "puntos": [
                            "Después de los dieciocho a veinticuatro meses —o cuando persiste displasia acetabular residual significativa (índice acetabular >25–30° que no mejora) tras una reducción temprana—, el potencial de remodelación espontánea del acetábulo disminuye y se indican osteotomías pélvicas reconstructivas. Las tres osteotomías clásicas con cartílago trirradiado abierto son: la osteotomía innominada de Salter (osteotomía completa a través de la escotadura ciática que rota todo el hemipelvis distal sobre la sínfisis del pubis hacia adelante y afuera, manteniendo el volumen acetabular e indicada cuando la cobertura deficiente es anterolateral con reducción concéntrica); la acetabuloplastia de Pemberton (osteotomía incompleta del techo acetabular que usa el cartílago trirradiado como bisagra, corrigiendo mayor déficit anterolateral y reduciendo ligeramente el volumen de un acetábulo muy amplio); y la acetabuloplastia de Dega (incompleta sobre la escotadura ciática, muy versátil para cobertura posterior y lateral, popular en DDC y parálisis cerebral).",
                            "En adolescentes y adultos jóvenes sintomáticos con displasia acetabular residual cuyo cartílago trirradiado ya se cerró (pero con articulación congruente sin artrosis avanzada), el procedimiento de elección es la osteotomía periacetabular (PAO) de Ganz, que libera el acetábulo manteniendo intacta la columna posterior para reorientar tridimensionalmente la cobertura femoral y retrasar décadas la necesidad de prótesis total de cadera.",
                            "Todo niño tratado por DDC debe mantenerse en seguimiento radiográfico periódico hasta alcanzar la madurez esquelética (evaluando la congruencia final con la clasificación de Severin), porque la displasia acetabular residual silente o el cierre prematuro de la fisis lateral femoral (NAV tipo II de Kalamchi-MacEwen) pueden manifestarse recién en la pubertad.",
                        ],
                        "figura": fig_png("inf-nb3-cadera-implantes", "Estabilidad estructural de la cadera y vigilancia radiográfica periódica hasta la madurez esquelética."),
                        "ejercicio": {
                            "pregunta": "Durante la reducción abierta de una DDC en una niña de 2 años, el cirujano encuentra el labrum acetabular invertido hacia adentro bloqueando parcialmente el borde superior. ¿Debe resecar completamente el labrum para ampliar el acetábulo?",
                            "respuesta": "NO: jamás debe resecarse el labrum (limbus) porque contiene células germinales de crecimiento del borde acetabular y asegura la estabilidad y sellado articular; solo se realizan incisiones radiales descompresivas o eversión suave tras resecar el pulvinar y seccionar el ligamento transverso.",
                        },
                    },
                ],
                "guias": [
                    {"texto": "AAOS Clinical Practice Guideline — Detection and Nonoperative Management of Pediatric Developmental Dysplasia of the Hip", "url": "https://www.aaos.org/quality/quality-programs/pediatric-programs/"},
                    {"texto": "PubMed — Developmental Dysplasia of the Hip: Diagnosis and Management Review", "url": "https://pubmed.ncbi.nlm.nih.gov/31108586/"},
                    {"texto": "PMC — Graf Ultrasound Method and Treatment Outcomes in DDH", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6440301/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuáles son las '4F' de riesgo para displasia del desarrollo de la cadera (DDC) y cuál es la más potente?", "Sexo Femenino, Primogénito (First-born), Presentación podálica (Feet-first / breech, el factor individual más potente) y antecedente Familiar."),
                card(2, "¿Cuál es la diferencia exacta entre la maniobra de Ortolani y la maniobra de Barlow?", "Ortolani REDUCE una cadera luxada al abducir con resalte ('clunk'); Barlow LUXA hacia posterior una cadera reducida al aducir y empujar suavemente."),
                card(3, "¿Por qué Ortolani y Barlow pierden sensibilidad después de los 3 meses y cuál pasa a ser el signo clínico más sensible?", "Por contractura fija de aductores e iliopsoas; el signo más sensible en DDC unilateral >3 meses es la limitación asimétrica de abducción (<60°), junto con Galeazzi."),
                card(4, "¿A partir de qué edad se prefiere radiografía simple de pelvis sobre la ecografía en el diagnóstico de DDC?", "A partir de los 4 a 6 meses de edad, cuando aparece el núcleo de osificación de la cabeza femoral; antes de esa edad el estándar es la ecografía de Graf."),
                card(5, "¿Qué miden los ángulos alfa y beta en la ecografía de Graf y cuáles son sus valores normales (Graf I)?", "Ángulo alfa mide el techo óseo acetabular (normal >=60°); ángulo beta mide el techo cartilaginoso/labrum (normal <55°)."),
                card(6, "¿En qué cuadrante formado por las líneas de Hilgenreiner y Perkin debe situarse normalmente la cabeza femoral?", "En el cuadrante inferomedial (junto con un arco de Shenton continuo e índice acetabular <30° al nacer y <25° a los 6 meses)."),
                card(7, "¿Cuál es la regla de las 3 a 4 semanas con el arnés de Pavlik?", "Si la cadera luxada no se ha reducido ecográficamente en 3–4 semanas, se debe SUSPENDER el Pavlik de inmediato para evitar desgaste acetabular posterior ('enfermedad de Pavlik')."),
                card(8, "¿Qué complicación neurológica provoca la hiperflexión (>110–120°) con el arnés de Pavlik?", "Parálisis del nervio femoral (pérdida de extensión activa de la rodilla), reversible al reducir la flexión o retirar brevemente el arnés."),
                card(9, "¿Qué es la zona segura de Ramsey y cuál es el límite máximo de abducción en yeso pelvipédico para prevenir NAV?", "El arco entre abducción cómoda y ángulo de reluxación; en yeso pelvipédico la abducción NUNCA debe superar los 60 grados (ideal 45–55° con flexión 95–100°)."),
                card(10, "¿Qué estudio es obligatorio inmediatamente tras colocar un yeso pelvipédico por reducción cerrada de DDC?", "Resonancia magnética (sin radiación) o TC de corte único de baja dosis para confirmar reducción concéntrica real dentro del yeso."),
                card(11, "¿Cuáles son los principales obstáculos anatómicos intraarticulares que impiden reducir una DDC en reducción abierta?", "Ligamento redondo hipertrofiado, grasa pulvinar, ligamento transverso acetabular contraído, cápsula en reloj de arena y limbus invertido (nunca resecar el limbus)."),
                card(12, "¿Cuándo se añade una osteotomía femoral de acortamiento durante la reducción abierta de una DDC?", "En niños mayores de 2–3 años con luxación alta crónica para reducir la presión sobre la cabeza femoral y disminuir el riesgo de necrosis avascular."),
            ],
            "preguntas": [
                preg(1, "En la exploración de un recién nacido de 5 días, al abducir suavemente la cadera izquierda flexionada a 90° sientes un resalte palpable claro conforme la cabeza femoral entra en el acetábulo. ¿Qué maniobra fue positiva y cuál es el manejo inmediato?", [
                    ("Maniobra de Ortolani positiva; referencia inmediata al ortopedista pediátrico para iniciar arnés de Pavlik.", True, "Correcto: Ortolani positivo indica cadera luxada reductible y amerita tratamiento precoz con arnés de Pavlik sin esperar semanas."),
                    ("Maniobra de Barlow positiva; doble pañal durante 3 meses.", False, "El doble pañal es completamente ineficaz y la reducción en abducción corresponde a Ortolani."),
                    ("Clic benigno de fascia lata; alta sin seguimiento.", False, "Un resalte palpable de entrada de la cabeza ('clunk') no es un clic benigno."),
                    ("Signo de Galeazzi; cirugía de reducción abierta la próxima semana.", False, "Al nacer el manejo inicial de la cadera reductible es Pavlik, no cirugía."),
                ]),
                preg(2, "Una lactante de 6 semanas nació por cesárea en presentación pélvica. Su exploración física de caderas es completamente normal. Según las guías AAOS, ¿cuál es la conducta de cribado adecuada?", [
                    ("Solicitar ecografía de cadera (método de Graf) a las 6 semanas de edad por el factor de riesgo mayor de presentación pélvica.", True, "Correcto: la presentación pélvica (breech) es el factor de riesgo más potente y amerita cribado ecográfico selectivo alrededor de las 6 semanas incluso con exploración normal."),
                    ("No requiere ningún estudio porque nació por cesárea y no por parto vaginal.", False, "El riesgo de la presentación pélvica deriva de la posición intrauterina prolongada, no de la vía de nacimiento."),
                    ("Solicitar radiografía AP de pelvis hoy a las 6 semanas.", False, "A las 6 semanas la cabeza femoral es cartilaginosa y la radiografía es poco útil; el estudio indicado es ecografía."),
                    ("Iniciar arnés de Pavlik empírico durante 3 meses sin estudio de imagen.", False, "Con exploración normal primero se confirma displasia real mediante ecografía para evitar sobretratamiento."),
                ]),
                preg(3, "Una niña de 5 meses acude a control de niño sano. Las maniobras de Ortolani y Barlow son negativas, pero la cadera izquierda solo abduce 40 grados (frente a 75 grados la derecha) y su rodilla izquierda queda más baja en decúbito supino con rodillas flexionadas. ¿Qué estudio diagnóstico debes pedir hoy?", [
                    ("Radiografía AP de pelvis neutra para evaluar líneas de Hilgenreiner, Perkin, Shenton e índice acetabular.", True, "Correcto: a los 5–6 meses con limitación de abducción y Galeazzi positivo, la radiografía AP de pelvis es el estudio estándar de confirmación."),
                    ("Ninguno, porque Ortolani y Barlow negativos descartan luxación de cadera.", False, "Después de los 3 meses Ortolani y Barlow se negativizan en caderas luxadas fijas por contractura de aductores."),
                    ("Gammagrafía ósea con tecnecio-99.", False, "No tiene ningún papel diagnóstico en DDC."),
                    ("Artroscopia diagnóstica de cadera.", False, "Inapropiada en un lactante de 5 meses."),
                ]),
                preg(4, "Un lactante de 2 meses lleva 4 semanas con arnés de Pavlik por una cadera izquierda luxada (Graf IV). En la ecografía de control la cabeza femoral sigue completamente luxada fuera del acetábulo. ¿Cuál es la decisión correcta?", [
                    ("Suspender inmediatamente el arnés de Pavlik y planificar reducción cerrada bajo anestesia con artrografía (o reducción abierta si persiste bloqueada).", True, "Correcto: insistir con Pavlik más allá de 3–4 semanas en una cadera no reducida causa erosión acetabular posterior ('enfermedad de Pavlik')."),
                    ("Apretar al máximo las correas posteriores para forzar abducción de 85 grados durante 4 semanas más.", False, "La abducción forzada con Pavlik falla y dispara el riesgo de necrosis avascular."),
                    ("Mantener el arnés exactamente igual hasta los 6 meses de edad.", False, "Genera enfermedad de Pavlik y retrasa la reducción efectiva."),
                    ("Realizar osteotomía periacetabular de Ganz a los 2 meses.", False, "La PAO de Ganz es exclusivamente para adolescentes/adultos con cartílago trirradiado cerrado."),
                ]),
                preg(5, "A los 10 días de iniciar un arnés de Pavlik, los padres notan que el bebé dejó de extender activamente la rodilla derecha al patear. ¿Cuál es la causa más probable y cómo se corrige?", [
                    ("Neuropraxia del nervio femoral por hiperflexión excesiva (>110–120°) de la cadera en el arnés; aflojar la flexión o suspender temporalmente el arnés.", True, "Correcto: la hiperflexión comprime el nervio femoral bajo el ligamento inguinal y suele recuperarse por completo al corregir las correas."),
                    ("Lesión irreversible del nervio ciático por abducción insuficiente.", False, "El nervio femoral (extensión de rodilla), no el ciático, es el clásico afectado por hiperflexión en Pavlik."),
                    ("Fractura patológica de la diáfisis femoral.", False, "El cuadro típico indoloro de falta de extensión de rodilla en Pavlik es parálisis femoral."),
                    ("Mielomeningocele oculto de aparición súbita.", False, "Es una complicación mecánica reversible del arnés."),
                ]),
                preg(6, "Durante una reducción cerrada con artrografía de DDC en una niña de 11 meses, la cadera se reduce bien pero solo se mantiene estable con 75 grados de abducción; si bajas a 55 grados se reluxa de inmediato. ¿Cuál es la conducta quirúrgica correcta?", [
                    ("No inmovilizar en 75 grados de abducción (altísimo riesgo de NAV); realizar tenotomía de aductores si falta o convertir a reducción abierta para retirar obstáculos.", True, "Correcto: abducción >60° en yeso pelvipédico comprime la arteria circunfleja medial y provoca necrosis avascular severa."),
                    ("Colocar el yeso pelvipédico en 80 grados de abducción (posición de rana) por 12 semanas.", False, "La posición de rana forzada está proscrita por su elevada incidencia de NAV."),
                    ("Dejar la cadera luxada dentro del yeso esperando que entre sola en 6 semanas.", False, "Una cadera luxada jamás entra sola dentro de un yeso."),
                    ("Colocar un clavo intramedular rígido femoral.", False, "No tiene ningún papel en la reducción de una DDC infantil."),
                ]),
                preg(7, "Una niña de 3 años presenta luxación congénita alta no tratada de cadera derecha con marcha de Trendelenburg. Al planificar la cirugía por abordaje anterior de Smith-Petersen, ¿qué dos gestos complementarios suelen combinarse con la reducción abierta a esta edad?", [
                    ("Osteotomía femoral de acortamiento subtrocantérico (para evitar tensión excesiva y NAV) y osteotomía pélvica reconstructiva (como Salter, Pemberton o Dega).", True, "Correcto: a los 3 años el acortamiento femoral descomprime la cabeza y la osteotomía pélvica corrige la displasia acetabular que ya no remodelará sola."),
                    ("Solo yeso pelvipédico sin reducción abierta ni osteotomías.", False, "A los 3 años la reducción cerrada tiene altísima tasa de fracaso y NAV."),
                    ("Artrodesis primaria de cadera.", False, "Contraindicada en una niña de 3 años con cartílago reconstruible."),
                    ("Resección completa del labrum y del ligamento iliofemoral.", False, "Jamás se reseca el labrum."),
                ]),
                preg(8, "¿Qué osteotomía pélvica es el procedimiento de elección en una adolescente de 16 años con cartílago trirradiado cerrado y displasia acetabular sintomática sin artrosis avanzada?", [
                    ("Osteotomía periacetabular (PAO) de Ganz.", True, "Correcto: la PAO de Ganz reorienta tridimensionalmente el acetábulo tras el cierre del trirradiado preservando la integridad de la columna posterior."),
                    ("Acetabuloplastia de Pemberton.", False, "Pemberton requiere cartílago trirradiado abierto para usarlo como bisagra."),
                    ("Osteotomía innominada de Salter simple.", False, "En mayores de 8–10 años la rigidez de la sínfisis púbica limita la corrección de Salter."),
                    ("Arnés de Pavlik nocturno.", False, "Solo sirve en los primeros 6 meses de vida."),
                ]),
            ],
            "caso": {
                "titulo": "Lactante de 8 meses con limitación de abducción de cadera izquierda",
                "intro": "Acude a consulta una lactante femenina de 8 meses, primogénita, nacida en presentación pélvica sin ecografía de cribado previa. La madre nota que al cambiar el pañal 'una pierna abre menos que la otra'.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "En la exploración Ortolani y Barlow son negativos, pero la abducción izquierda llega solo a 35 grados y existe signo de Galeazzi positivo. ¿Qué estudio solicitas y qué esperas encontrar?",
                        "opciones": [
                            {"t": "Radiografía AP de pelvis neutra; esperas ver la cabeza femoral izquierda en el cuadrante superolateral (fuera de Perkin), arco de Shenton roto e índice acetabular aumentado (>30°).", "ok": True, "next": "n2", "fb": "Exacto: a los 8 meses la radiografía AP de pelvis confirma la luxación y cuantifica la displasia acetabular."},
                            {"t": "Ecografía de Graf exclusiva porque las radiografías nunca sirven antes de los 2 años.", "ok": False, "next": "n1", "fb": "A partir de los 4–6 meses la osificación limita la penetración ecográfica y la radiografía AP pasa a ser el estándar."},
                            {"t": "Ningún estudio y dar ejercicios de estiramiento en casa.", "ok": False, "next": "n1", "fb": "Retrasar el diagnóstico empeora el pronóstico y aumenta la probabilidad de cirugía mayor."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "La radiografía confirma luxación completa de la cadera izquierda con índice acetabular de 36 grados. ¿Cuál es el tratamiento indicado a los 8 meses de edad?",
                        "opciones": [
                            {"t": "Examen bajo anestesia general, tenotomía percutánea de aductores si requiere, artrografía dinámica y reducción cerrada dentro de la zona segura de Ramsey con yeso pelvipédico.", "ok": True, "next": "n3", "fb": "Correcto: entre los 6 y 18 meses el arnés de Pavlik ya tiene altísima tasa de fallo y el estándar es la reducción cerrada con artrografía (o abierta si existe bloqueo articular)."},
                            {"t": "Iniciar arnés de Pavlik por 12 semanas.", "ok": False, "next": "n2", "fb": "Después de los 6 meses el niño es demasiado grande y fuerte para el Pavlik y la cadera suele estar fija."},
                            {"t": "Esperar hasta los 2 años para operar todo en un solo tiempo.", "ok": False, "next": "n2", "fb": "Mientras antes se logre reducción concéntrica, mayor es el potencial de remodelación espontánea del acetábulo."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "En quirófano logras una reducción cerrada suave tras tenotomía de aductores; la artrografía muestra estancamiento medial <2 mm y zona segura excelente en 50° de abducción y 100° de flexión. Colocas el yeso pelvipédico. ¿Qué paso final confirma que tu procedimiento fue exitoso antes del alta?",
                        "opciones": [
                            {"t": "Realizar RM sin sedación (o TC de corte único de baja dosis) para confirmar objetivamente la reducción concéntrica de la cabeza femoral dentro del yeso.", "ok": True, "next": "fin", "fb": "Excelente: nunca asumas una reducción concéntrica solo por palpación a través del yeso; la confirmación axial con RM o TC es obligatoria."},
                            {"t": "Citar a la paciente en 3 meses sin estudios de imagen intermedios.", "ok": False, "next": "n3", "fb": "Si la cadera se reluxó posteriormente al aplicar el yeso, 3 meses de yeso en luxación son catastróficos."},
                            {"t": "Abrir el yeso a los 10 días para iniciar marcha temprana.", "ok": False, "next": "n3", "fb": "La estabilización en yeso pelvipédico requiere típicamente 12 semanas."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: reconociste los signos tardíos (>3 meses), confirmaste con radiografía AP, ejecutaste reducción cerrada respetando la zona segura de Ramsey (<60°) y verificaste la reducción concéntrica con imagen axial.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos de una de las patologías donde el diagnóstico oportuno cambia literalmente la vida entera de un paciente: la displasia del desarrollo de la cadera. Vamos a recorrer el algoritmo desde el cunero con Ortolani y Graf hasta las osteotomías pélvicas del niño mayor, cuidando en todo momento al gran enemigo: la necrosis avascular.",
                "puentes": [
                    "Empecemos entendiendo el espectro de la DDC, las 4F de riesgo y por qué el lado izquierdo se afecta más.",
                    "Ahora repasemos cómo cambia la exploración física con la edad: por qué Ortolani sirve al nacer pero a los cuatro meses manda la abducción.",
                    "Pasemos a las imágenes: ángulos alfa y beta de Graf en menores de seis meses y las líneas radiográficas después.",
                    "Revisemos el arnés de Pavlik, la regla inquebrantable de suspenderlo a las tres o cuatro semanas si no reduce y la parálisis femoral.",
                    "De los seis a los dieciocho meses entra en escena la reducción cerrada con artrografía y la zona segura de Ramsey.",
                    "Cuando la reducción cerrada falla o el niño supera los dieciocho meses, conozcamos los obstáculos anatómicos de la reducción abierta y el acortamiento femoral.",
                    "Cerremos con las osteotomías pélvicas —Salter, Pemberton, Dega y PAO de Ganz— y la vigilancia hasta la madurez esquelética.",
                ],
                "cierre": "Excelente recorrido por la DDC. Llévate cuatro reglas de memoria: presentación pélvica exige ecografía a las seis semanas, Pavlik que no reduce a las tres o cuatro semanas se suspende, abducción en yeso jamás mayor de sesenta grados, y toda reducción cerrada se confirma con RM o TC. Vamos ahora a cerrar el bloque con Perthes, epifisiolistesis y sinovitis transitoria.",
            },
        },

        # =====================================================================
        # TEMA 5: Enfermedad de Perthes, epifisiolistesis y sinovitis transitoria
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped1-perthes-epifisiolistesis",
            "titulo": "Enfermedad de Perthes, epifisiolistesis y sinovitis transitoria",
            "anio": "R2",
            "bloque": 3,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Criterios de Kocher, Perthes (Herring) y SCFE (Loder/Southwick)",
            "minutos": 18,
            "preguntaInicial": "Un adolescente de 12 años con obesidad consulta solo por dolor en la rodilla derecha y al flexionar su cadera el muslo gira en rotación externa: ¿cuál es tu primera orden inmediata antes de mandarlo a rayos X?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "objetivo": "Diferenciar sistemáticamente la cadera dolorosa infantil por edad (sinovitis transitoria vs artritis séptica con criterios de Kocher), estadificar y tratar la enfermedad de Legg-Calvé-Perthes según edad y pilar lateral de Herring, y diagnosticar y estabilizar la epifisiolistesis femoral proximal (SCFE) estable e inestable.",
                "secciones": [
                    {
                        "titulo": "Enfoque diagnóstico del niño con cojera o dolor de cadera y criterios de Kocher",
                        "rotulos": [
                            "La regla de oro del dolor referido a la rodilla y estratificación por edad",
                            "Criterios de Kocher modificados: sinovitis transitoria frente a artritis séptica",
                            "Algoritmo con ecografía, artrocentesis y vigilancia estrecha",
                        ],
                        "puntos": [
                            "Ante cualquier niño que consulta por cojera o dolor en el muslo o la RODILLA, la primera regla inviolable de ortopedia pediátrica es explorar SIEMPRE la cadera ipsilateral: el nervio obturador inerva sensitivamente tanto la cápsula de la cadera como la cara medial de la rodilla, por lo que hasta el 20% de los pacientes con enfermedad de Perthes o epifisiolistesis se presentan exclusivamente por 'dolor de rodilla' con radiografías de rodilla normales. El diagnóstico diferencial se ordena inmediatamente por grupo de edad: entre 3 y 8 años predominan la sinovitis transitoria, la artritis séptica y la enfermedad de Perthes; entre 10 y 16 años manda la epifisiolistesis femoral proximal (SCFE).",
                            "En el niño pequeño con inicio agudo de dolor inguinal y rechazo a la marcha, la urgencia absoluta es distinguir la sinovitis transitoria (inflamación viral benigna autolimitada tras infección respiratoria reciente) de la artritis séptica de cadera (emergencia quirúrgica que destruye el cartílago en horas). Los cuatro criterios clínicos-analíticos clásicos de Kocher estiman la probabilidad de artritis séptica: 1) fiebre >38.5 °C, 2) incapacidad para soportar peso en la extremidad, 3) VSG >40 mm/h y 4) leucocitos >12,000/mm³; posteriormente Caird añadió un quinto predictor muy potente: PCR >20 mg/L (2.0 mg/dL). Con 0–1 criterios la probabilidad es <3%; con 2 criterios ~40%; con 3 criterios ~93%; y con 4 criterios >99%.",
                            "La sinovitis transitoria (0–1 criterio, niño con buen estado general y arco de movilidad parcialmente conservado) se maneja con AINEs, reposo relativo y reevaluación clínica en 24–48 horas (resuelve habitualmente en una semana). Ante dos o más criterios de Kocher o PCR elevada, solicita ecografía urgente de cadera: si demuestra derrame articular, procede a artrocentesis guiada (>50,000 leucocitos/mm³ con >75% PMN confirma sepsis, aunque en niños un recuento limítrofe con clínica fuerte no descarta infección) y drenaje quirúrgico inmediato (artrotomía anterior con lavado exhaustivo y antibiótico IV empírico cubriendo S. aureus y Kingella kingae en menores de 4 años). Recuerda también que la osteomielitis pélvica o piomiositis del psoas pueden imitar ambos cuadros y requieren resonancia magnética si la artrocentesis es negativa pese a fiebre y PCR alta.",
                        ],
                        "figura": fig_svg("r2-ped1-cadera-dolorosa", "Diagnóstico diferencial de la cadera dolorosa pediátrica: criterios de Kocher, Perthes y SCFE."),
                    },
                    {
                        "titulo": "Enfermedad de Legg-Calvé-Perthes: fisiopatología, clínica y estadios de Waldenström",
                        "rotulos": [
                            "Osteonecrosis idiopática en el niño de 4 a 8 años y signo de la uña (crescent)",
                            "Las cuatro fases radiográficas evolutivas de Waldenström",
                            "Diagnóstico diferencial cuando el compromiso es bilateral y simétrico",
                        ],
                        "puntos": [
                            "La enfermedad de Legg-Calvé-Perthes es una osteonecrosis avascular idiopática autolimitada de la epífisis femoral proximal que afecta característicamente a varones (relación 4–5:1) entre los cuatro y ocho años de edad, frecuentemente hiperactivos, de talla ligeramente menor para su edad cronológica y con edad ósea retrasada. El cuadro clínico típico es una cojera indolora o dolor inguinal/de rodilla de semanas de evolución que empeora con la actividad física; en la exploración destacan pérdida temprana de la rotación interna y de la abducción de cadera (por sinovitis y contractura de aductores).",
                            "A lo largo de dos a cuatro años la cadera recorre las cuatro fases radiográficas de Waldenström: primero, fase inicial o de necrosis (epífisis más pequeña y esclerótica, ensanchamiento medial del espacio articular y fractura subcondral lineal llamada signo de la semiluna o de Caffey en la proyección de rana); segundo, fase de fragmentación (reabsorción osteoclástica con aspecto moteado/fragmentado y colapso potencial de la cabeza; es la etapa donde se mide el pilar lateral); tercero, fase de reosificación (formación de hueso nuevo desde la periferia hacia el centro); y cuarto, fase residual (remodelación definitiva que determina si la cabeza quedó esférica o aplanada como coxa magna y coxa plana).",
                            "En el 10–15% de los casos la enfermedad de Perthes es bilateral, pero casi siempre es ASINCRÓNICA (una cadera en fase distinta a la otra). Si encuentras afectación bilateral estrictamente SIMÉTRICA y sincrónica de ambas epífisis femorales, detente y descarta enfermedades sistémicas como displasia epifisaria múltiple (MED), hipotiroidismo, enfermedad de Gaucher, anemia de células falciformes o necrosis por corticoides.",
                        ],
                        "figura": fig_png("bases-nb3-irrigacion-cadera", "Isquemia transitoria de la epífisis femoral proximal y fases de revascularización en la enfermedad de Perthes."),
                    },
                    {
                        "titulo": "Pronóstico y manejo de Perthes: edad, pilar lateral de Herring y principio de contención",
                        "rotulos": [
                            "Clasificación del pilar lateral de Herring (A, B, B/C y C) y signos de cabeza en riesgo",
                            "El principio de contención: cuándo observar frente a cuándo operar",
                            "Secuelas tardías (Stulberg I–V) e impacto del pinzamiento femoroacetabular",
                        ],
                        "puntos": [
                            "Los dos factores pronósticos más determinantes en la enfermedad de Perthes son la EDAD al inicio de la enfermedad (mejor pronóstico en menores de seis años por enorme remodelación, pronóstico reservado en mayores de ocho años) y la extensión de la afectación evaluada durante la fase de fragmentación mediante la clasificación del pilar lateral de Herring: Grupo A (altura del tercio lateral de la epífisis 100% preservada: excelente pronóstico sin cirugía); Grupo B (altura del pilar lateral >50% conservada); Grupo B/C limítrofe (justo en el 50% o pilar estrecho/pobremente osificado); y Grupo C (pilar lateral colapsado a <50% de su altura original: peor pronóstico). También se vigilan los 'signos de cabeza en riesgo' de Catterall (signo de Gage en V lateral, calcificación lateral a la epífisis, subluxación lateral, fisis horizontal y quistes metafisarios).",
                            "Todo el tratamiento moderno del Perthes se basa en dos metas: primero, recuperar y mantener la movilidad (especialmente la abducción) mediante reposo relativo, AINEs, fisioterapia suave y a veces tracción breve o tenotomía de aductores (jamás se opera una cadera rígida); y segundo, aplicar el principio de CONTENCIÓN —mantener la cabeza femoral blanda moldeable profundamente cubierta dentro de la copa esférica del acetábulo mientras se reosifica—. Según los estudios prospectivos multicéntricos de Herring: los niños menores de 8 años con Herring A o B casi siempre evolucionan bien con manejo conservador sintomático; en cambio, los niños MAYORES DE 8 AÑOS al inicio en los grupos Herring B o B/C se benefician significativamente de la contención quirúrgica (osteotomía femoral varizante desrotadora, osteotomía pélvica de Salter o técnica combinada/shelf) para alcanzar una cabeza más esférica. Los niños en grupo C presentan resultados pobres independientemente del tratamiento.",
                            "Al llegar a la madurez esquelética, la congruencia final se gradúa con la clasificación de Stulberg (clases I y II: cabeza esférica congruente con riesgo mínimo de artrosis; clase III: ovoide/en hongo; clase IV: plana congruente; clase V: plana incongruente con artrosis temprana antes de los 50 años). En adolescentes con secuelas de coxa magna y trocánter mayor alto que generan pinzamiento femoroacetabular (FAI) o marcha de Trendelenburg, la luxación quirúrgica segura de Ganz con osteoplastia femoral y descenso del trocánter mayor ofrece gran alivio funcional.",
                        ],
                        "figura": fig_svg("r2-ped1-cadera-dolorosa", "Estratificación de Perthes por edad y pilar lateral de Herring para decidir observación frente a contención quirúrgica."),
                        "ejercicio": {
                            "pregunta": "Un niño de 9 años con enfermedad de Perthes en fase inicial de fragmentación conserva el 60% de la altura del pilar lateral (Herring B) y tras fisioterapia tiene buena movilidad de cadera. ¿Cuál es la estrategia con mejor evidencia para mejorar su pronóstico de esfericidad?",
                            "respuesta": "Contención quirúrgica temprana (osteotomía femoral varizante o pélvica de Salter), pues los estudios multicéntricos de Herring demostraron un beneficio claro de la cirugía en niños >=8 años con grupos B y B/C.",
                        },
                    },
                    {
                        "titulo": "Epifisiolistesis femoral proximal (SCFE): clínica, radiología y estudio endocrino",
                        "rotulos": [
                            "Anatomía real del deslizamiento, perfil del paciente y signo de Drehmann",
                            "Línea de Klein en AP y ángulo de Southwick en proyección axial de rana",
                            "Cuándo sospechar SCFE endocrino/atípico y bilateralidad (20–40%)",
                        ],
                        "puntos": [
                            "La epifisiolistesis femoral proximal (SCFE o deslizamiento epifisario capital femoral) es la patología de cadera más frecuente del adolescente (pico de 11 a 15 años, predominio masculino y fuerte asociación con sobrepeso/obesidad por aumento de fuerzas de cizallamiento sobre una fisis debilitada en su zona hipertrófica). Aclaración biomecánica clave: la epífisis (cabeza femoral) en realidad permanece quieta dentro del acetábulo sujeta por el ligamento redondo, mientras que la METÁFISIS (cuello femoral) se desplaza hacia ANTERIOR y SUPERIOR, dejando la epífisis en posición relativa posterior e inferior. En la exploración física el sello patognomónico es el signo de Drehmann: al flexionar pasivamente la cadera, el muslo rota obligatoriamente hacia afuera (rotación externa forzada), con pérdida marcada de la rotación interna.",
                            "Solicita SIEMPRE radiografía AP de pelvis Y proyección axial de rana bilateral (si el paciente puede mover la cadera sin dolor agudo; en casos agudos inestables usa proyección lateral cruzada de mesa para no agravar el deslizamiento). En la AP busca dos signos precoces: el signo de Trethowan o línea de Klein (una línea trazada a lo largo del borde superior del cuello femoral debe cortar normalmente una porción de la epífisis lateral; en SCFE pasa por fuera o corta mucho menos que el lado sano) y el signo de blanqueamiento de Steel (doble densidad en semiluna por superposición de la epífisis posterior sobre la metáfisis). En la proyección axial de rana mide el ángulo epifisodiafisario de Southwick respecto al lado sano: leve (<30°), moderado (30–50°) y severo (>50°).",
                            "Aunque el 90% de las SCFE son idiopáticas en adolescentes con sobrepeso, exige un perfil endocrino y renal completo (TSH, T4 libre, creatinina, calcio, fósforo, hormona de crecimiento si aplica) ante cualquier paciente 'atípico': edad menor de 10 años o mayor de 16 años, talla por debajo del percentil 50 o bajo peso corporal (descartar hipotiroidismo, osteodistrofia renal, panhipopituitarismo o terapia con hormona de crecimiento). Recuerda que el 20–40% de los casos son bilaterales (y hasta 60–80% en endocrinopatías), por lo que se recomienda fijación profiláctica contralateral en pacientes menores de 10 años, con endocrinopatía, osteodistrofia renal o difícil seguimiento.",
                        ],
                        "figura": fig_png("inf-nb3-cadera-fracturas", "Geometría del deslizamiento epifisario en SCFE, línea de Klein y medición de gravedad en proyección lateral."),
                    },
                    {
                        "titulo": "Clasificación de Loder y tratamiento quirúrgico de la SCFE estable e inestable",
                        "rotulos": [
                            "Criterio funcional de Loder: SCFE estable frente a SCFE inestable",
                            "Fijación in situ con un solo tornillo canulado: principios técnicos exactos",
                            "Manejo urgente de la SCFE inestable y procedimiento de Dunn modificado",
                        ],
                        "puntos": [
                            "La clasificación de Loder —basada en un solo dato clínico sumamente práctico— es el predictor más poderoso de necrosis avascular en SCFE: una SCFE es ESTABLE si el adolescente es capaz de apoyar peso sobre la pierna afectada (aun con dolor o ayudándose con muletas; tasa de NAV <1–2%), y es INESTABLE si el dolor es tan intenso que le impide por completo apoyar peso incluso con muletas (comportándose como una fractura aguda del cuello femoral con tasa de NAV del 20% al 50%).",
                            "En toda SCFE estable (leve, moderada e incluso muchas severas crónicas) el tratamiento estándar es la fijación in situ urgente con UN SOLO TORNILLO CANULADO roscado de 6.5 a 7.3 mm (sin intentar reducción forzada cerrada, ya que la manipulación brusca de un deslizamiento crónico desgarra los vasos retinaculares posteriores). Los tres principios técnicos de quirófano son: primero, el punto de entrada debe ser ANTERIOR en el cuello femoral (no lateral subtrocantérico, para poder dirigir el tornillo hacia la epífisis desplazada hacia atrás sin penetrar la pared posterior del cuello); segundo, la punta del tornillo debe terminar en el centro-centro de la epífisis perpendicular a la fisis con al menos cuatro a cinco roscas cruzando la placa; y tercero, comprobar en TODAS las rotaciones fluoroscópicas ('approach-withdraw') que la punta del tornillo queda a al menos 5 mm del cartílago subcondral evitando la penetración articular que provoca condrolisis.",
                            "La SCFE inestable es una urgencia quirúrgica (<24 horas): coloca al paciente de inmediato en reposo estricto sin apoyo ni manipulaciones bruscas, y en quirófano realiza descompresión capsular del hematoma intracapsular (para aliviar la presión venosa sobre los vasos epifisarios) seguida de posicionamiento suave en mesa de fracturas y fijación con uno o dos tornillos canulados. En centros con experiencia en preservación de cadera, ante deslizamientos inestables severos se realiza también el procedimiento de Dunn modificado mediante luxación quirúrgica controlada de Ganz con colgajo retinacular extendido, que permite reducir anatómicamente la epífisis bajo control visual directo de la vascularización posterior.",
                        ],
                        "figura": fig_png("inf-nb3-cadera-implantes", "Trayectoria anterior y posición centro-centro del tornillo canulado único en SCFE estable evitando la penetración articular."),
                        "ejercicio": {
                            "pregunta": "¿Por qué en la fijación in situ de una SCFE estable el punto de entrada del tornillo canulado se coloca en la cara ANTERIOR del cuello femoral y no en la cortical lateral debajo del trocánter mayor?",
                            "respuesta": "Porque la epífisis femoral está desplazada hacia posterior; entrar por la cara anterior del cuello permite llegar perpendicularmente al centro-centro de la epífisis sin perforar la cortical posterior (donde corren los vasos retinaculares) y evitando entrar en la esquina superolateral.",
                        },
                    },
                    {
                        "titulo": "Complicaciones mayores de la SCFE: necrosis avascular, condrolisis y deformidad en empuñadura de pistola",
                        "rotulos": [
                            "Necrosis avascular (NAV) y zona prohibida del cuadrante superolateral",
                            "Condrolisis aguda por penetración del tornillo (>50% pérdida del espacio articular)",
                            "Pinzamiento femoroacetabular (tipo CAM) y osteotomía intertrocantérica de Imhäuser",
                        ],
                        "puntos": [
                            "Las dos complicaciones agudas catastróficas de la cirugía de SCFE son la necrosis avascular (NAV) y la condrolisis. La NAV ocurre casi siempre en SCFE inestables, tras reducciones cerradas enérgicas o por colocar tornillos en el cuadrante superolateral de la epífisis (zona de entrada de los vasos epifisarios laterales) o al perforar la cortical posterosuperior del cuello femoral. Se manifiesta meses después con dolor inguinal progresivo, rigidez y colapso subcondral en la radiografía.",
                            "La condrolisis es la destrucción rápida del cartílago articular de la cadera (estrechamiento del espacio articular a menos de 3 mm o pérdida >50% respecto al lado sano) acompañada de dolor intenso y rigidez global en flexión-abducción-rotación externa. Su causa iatrogénica principal es la penetración intraarticular inadvertida de la punta del tornillo (por eso es obligatorio realizar la prueba fluoroscópica continua de rotación completa desde rotación interna hasta posición de rana en quirófano). Su manejo consiste en retirar o recambiar de inmediato el tornillo prominente, AINEs, descarga protegida y rehabilitación progresiva suave.",
                            "A mediano y largo plazo, incluso tras una fijación in situ impecable de una SCFE moderada o severa, la prominencia anterior de la metáfisis femoral forma una 'deformidad en empuñadura de pistola' que choca contra el labrum y el cartílago acetabular al flexionar la cadera (pinzamiento femoroacetabular tipo CAM), provocando artrosis precoz. En adolescentes con rigidez o pinzamiento severo secundario a SCFE consolidada se valoran osteoplastia artroscópica/abierta del cuello o osteotomía intertrocantérica flexora-valguizante-desrotadora de Imhäuser.",
                        ],
                        "figura": fig_svg("r2-ped1-cadera-dolorosa", "Prevención de necrosis avascular, condrolisis y pinzamiento tipo CAM en el seguimiento de SCFE."),
                    },
                    {
                        "titulo": "Resumen integrado de guardia: protocolo rápido para la cadera dolorosa pediátrica",
                        "rotulos": [
                            "Cuatro preguntas rápidas para clasificar en 3 minutos al niño que cojea",
                            "Errores fatales de urgencias que todo R2 debe erradicar",
                            "Seguimiento y educación familiar en patología de cadera infantil",
                        ],
                        "puntos": [
                            "En tu guardia, cuatro preguntas ordenan de inmediato cualquier cadera dolorosa infantil: primera, ¿qué edad tiene? (3–8 años piensa en sinovitis, artritis séptica y Perthes; 11–15 años piensa en SCFE); segunda, ¿cumple criterios de Kocher o tiene PCR >20 mg/L? (si sí, descarta artritis séptica con ecografía y punción hoy mismo); tercera, ¿puede apoyar peso? (en el adolescente con SCFE define estabilidad de Loder y urgencia quirúrgica); y cuarta, ¿exploraste la cadera aunque diga que solo le duele la rodilla?",
                            "Erradica cuatro errores fatales de segundo año: pedir solo radiografía de rodilla sin explorar la rotación interna de la cadera; solicitar solo proyección AP de pelvis sin proyección axial de rana (que oculta hasta el 30% de las SCFE leves); intentar una reducción cerrada forzada en una SCFE crónica estable; y mandar a caminar al niño a radiología cuando sospechas SCFE (si sospechas SCFE en urgencias, sienta de inmediato al paciente en silla de ruedas o camilla para impedir que una SCFE estable se convierta en inestable al caminar).",
                            "Educa siempre a los padres sobre la naturaleza prolongada de Perthes (2–4 años de remodelación con controles periódicos) y sobre el riesgo real de afectación contralateral en SCFE (deben acudir de inmediato ante cualquier dolor de muslo, ingle o rodilla en la otra pierna).",
                        ],
                        "figura": fig_png("infec-nb3-artritis-septica", "Diferenciación urgente entre sinovitis transitoria benigna y artritis séptica de cadera guiada por criterios de Kocher y artrocentesis."),
                    },
                ],
                "guias": [
                    {"texto": "PubMed — Kocher Criteria for Differentiating Septic Arthritis From Transient Synovitis of the Hip", "url": "https://pubmed.ncbi.nlm.nih.gov/10608376/"},
                    {"texto": "PubMed — Herring Lateral Pillar Classification & Multicenter Prospective Study in Legg-Calvé-Perthes Disease", "url": "https://pubmed.ncbi.nlm.nih.gov/15466721/"},
                    {"texto": "PubMed — Loder Classification of Slipped Capital Femoral Epiphysis (Stable vs Unstable)", "url": "https://pubmed.ncbi.nlm.nih.gov/8354672/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Por qué hasta el 20% de los niños con Perthes o SCFE consultan solo por dolor de rodilla?", "Por dolor referido a través del nervio obturador, que inerva sensitivamente tanto la cápsula de la cadera como la cara medial de la rodilla."),
                card(2, "¿Cuáles son los 4 criterios originales de Kocher (y el 5.º añadido por Caird) para artritis séptica de cadera?", "Fiebre >38.5 °C, incapacidad para apoyar peso, VSG >40 mm/h, leucocitos >12,000/mm³ (+ PCR >20 mg/L). Con >=3 criterios la probabilidad supera 93%."),
                card(3, "¿Qué microorganismo atípico debe cubrirse además de S. aureus en la artritis séptica de niños menores de 4 años?", "Kingella kingae (bacilo gramnegativo de crecimiento lento, frecuente en lactantes y preescolares)."),
                card(4, "¿Cuáles son las 4 fases radiográficas de Waldenström en la enfermedad de Perthes?", "1) Inicial/necrosis (signo de la semiluna de Caffey), 2) Fragmentación, 3) Reosificación y 4) Residual."),
                card(5, "¿Qué sospechas si un niño presenta 'enfermedad de Perthes' estrictamente bilateral y simétrica en la misma fase?", "Enfermedad sistémica imitadora: displasia epifisaria múltiple (MED), hipotiroidismo, Gaucher, anemia falciforme o corticoides."),
                card(6, "¿Qué grupos de la clasificación del pilar lateral de Herring se benefician claramente de contención quirúrgica?", "Niños >=8 años al inicio con Herring grupo B (>50% altura lateral) o grupo B/C limítrofe, una vez recuperada la movilidad articular."),
                card(7, "¿Qué es el signo de Drehmann y de qué patología es patognomónico?", "Rotación externa obligatoria del muslo al flexionar pasivamente la cadera; es el hallazgo exploratorio clásico de la epifisiolistesis femoral proximal (SCFE)."),
                card(8, "¿Qué muestran la línea de Klein (AP) y el ángulo de Southwick (axial de rana) en la SCFE?", "La línea de Klein a lo largo del borde superior del cuello no corta (o corta menos) la epífisis lateral; Southwick gradúa la severidad: leve <30°, moderada 30–50°, severa >50°."),
                card(9, "¿Cuándo es obligatorio solicitar perfil endocrino/renal en un paciente con SCFE?", "Si es 'atípico': edad <10 años o >16 años, talla baja (<percentil 50) o bajo peso corporal (descartar hipotiroidismo, osteodistrofia renal, deficiencia/terapia de GH)."),
                card(10, "¿Cómo define Loder una SCFE estable frente a una inestable y cuál es la diferencia de riesgo de NAV?", "Estable: puede apoyar peso (aun con muletas), NAV <1–2%. Inestable: incapaz de apoyar peso ni con muletas, NAV 20–50%."),
                card(11, "¿Por qué el tornillo canulado en una SCFE estable debe entrar por la cara ANTERIOR del cuello femoral y evitar el cuadrante superolateral?", "Entrar por anterior permite alcanzar perpendicularmente el centro-centro de la epífisis desplazada hacia atrás, y evitar el cuadrante superolateral protege los vasos epifisarios laterales contra NAV."),
                card(12, "¿Qué es la condrolisis post-SCFE y cuál es su causa quirúrgica más común?", "Destrucción rápida del cartílago (>50% pérdida del espacio articular o <3 mm) causada frecuentemente por penetración intraarticular inadvertida de la punta del tornillo."),
            ],
            "preguntas": [
                preg(1, "Un niño de 4 años acude con 24 horas de fiebre de 39.2 °C, rechazo absoluto a apoyar la pierna izquierda y dolor intenso con cualquier micromovimiento de cadera. Laboratorio: leucocitos 16,400/mm³, VSG 58 mm/h, PCR 85 mg/L. ¿Cuál es la conducta inmediata?", [
                    ("Ecografía urgente de cadera, artrocentesis diagnóstica y drenaje quirúrgico (artrotomía + lavado) con antibiótico IV inmediato.", True, "Correcto: cumple 4/4 criterios de Kocher + PCR muy elevada (>99% probabilidad de artritis séptica), lo cual es una emergencia quirúrgica."),
                    ("Ibuprofeno oral y reposo en casa por probable sinovitis transitoria.", False, "Una artritis séptica sin drenaje destruye el cartílago femoral en menos de 24–48 horas."),
                    ("Solicitar radiografía de rodilla y citar en una semana.", False, "Ignora los criterios de sepsis articular de cadera."),
                    ("Iniciar arnés de Pavlik por 6 semanas.", False, "No tiene relación con una infección articular aguda."),
                ]),
                preg(2, "Un niño de 6 años, previamente sano y afebril, presenta cojera progresiva de 5 semanas y refiere dolor en la cara medial de la rodilla derecha tras correr. La rodilla es normal, pero la cadera derecha tiene marcada limitación de rotación interna y abducción. La radiografía AP muestra epífisis femoral derecha más pequeña, densa y con línea subcondral en semiluna. ¿Cuál es el diagnóstico?", [
                    ("Enfermedad de Legg-Calvé-Perthes en fase inicial de Waldenström (signo de la semiluna de Caffey).", True, "Correcto: edad típica (4–8 años), dolor referido a rodilla, limitación de rotación interna/abducción y signo de la semiluna subcondral."),
                    ("Epifisiolistesis femoral proximal inestable.", False, "SCFE afecta adolescentes de 11–15 años y el cuadro agudo inestable impide caminar."),
                    ("Sinovitis transitoria de cadera.", False, "La sinovitis transitoria es aguda (<7 días) y no altera la densidad ni la morfología ósea de la epífisis."),
                    ("Osteosarcoma de fémur distal.", False, "La lesión está en la epífisis femoral proximal y es osteonecrosis."),
                ]),
                preg(3, "Un niño de 9 años con enfermedad de Perthes presenta en fase de fragmentación una preservación del 65% del pilar lateral (Herring B) y buena movilidad tras reposo breve. ¿Cuál es el manejo con mejor resultado de esfericidad a largo plazo?", [
                    ("Contención quirúrgica mediante osteotomía femoral varizante u osteotomía pélvica de Salter.", True, "Correcto: en niños >=8 años con Herring B o B/C, la contención quirúrgica supera al manejo conservador según los estudios multicéntricos de Herring."),
                    ("Observación sin cirugía porque el grupo B siempre evoluciona igual sin importar la edad.", False, "Eso es cierto en menores de 8 años, pero a partir de los 8 años la cirugía mejora significativamente el Stulberg final."),
                    ("Reemplazo total de cadera primario a los 9 años.", False, "Totalmente contraindicado en la infancia."),
                    ("Inmovilización con yeso espica en hiperextensión durante 12 meses.", False, "Los yesos prolongados causan rigidez severa y ya no son el estándar frente a la contención quirúrgica."),
                ]),
                preg(4, "Un adolescente de 13 años con sobrepeso consulta por dolor en muslo y rodilla izquierda de 3 semanas; todavía camina cojeando con apoyo. Al flexionar su cadera izquierda el muslo gira involuntariamente en rotación externa (signo de Drehmann). ¿Cuál es la primera medida de seguridad en urgencias antes de enviarlo a rayos X?", [
                    ("Prohibir de inmediato el apoyo (trasladarlo en silla de ruedas o camilla) y solicitar radiografía AP de pelvis y proyección axial de rana.", True, "Correcto: la descarga inmediata evita que una SCFE estable progrese súbitamente a inestable al caminar hacia radiología."),
                    ("Hacerlo caminar a paso rápido hasta la sala de rayos X para valorar su marcha.", False, "Caminar con sospecha de SCFE puede precipitar un deslizamiento agudo inestable con alto riesgo de NAV."),
                    ("Pedir únicamente una radiografía AP de rodilla izquierda.", False, "El signo de Drehmann localiza la patología en la cadera."),
                    ("Realizar reducción cerrada enérgica en la camilla de urgencias.", False, "Manipular enérgicamente una SCFE crónica desgarra los vasos retinaculares y produce NAV."),
                ]),
                preg(5, "Una niña de 8 años, delgada y con talla por debajo del percentil 10, presenta una epifisiolistesis femoral proximal izquierda estable. Además de fijar la cadera afectada, ¿qué dos conductas adicionales son obligatorias?", [
                    ("Solicitar perfil endocrino y renal completo (descartar hipotiroidismo, osteodistrofia renal, trastorno de GH) y valorar fijación profiláctica de la cadera contralateral.", True, "Correcto: una SCFE en menor de 10 años y baja talla es 'atípica' (fuerte asociación endocrina/renal) y tiene altísimo riesgo de bilateralidad."),
                    ("Tratarla con reposo y muletas por 6 meses sin cirugía.", False, "Toda SCFE requiere estabilización quirúrgica para evitar progresión y colapso."),
                    ("Fijar solo la cadera izquierda sin estudiar endocrinopatías ni vigilar la derecha.", False, "Omitiría la enfermedad sistémica subyacente y dejaría desprotegida la cadera contralateral."),
                    ("Indicar osteotomía pélvica de Pemberton bilateral.", False, "Pemberton es para displasia acetabular, no para SCFE."),
                ]),
                preg(6, "¿Cuál es el estándar de tratamiento quirúrgico para una SCFE estable con ángulo de Southwick de 25 grados?", [
                    ("Fijación in situ con un solo tornillo canulado roscado insertado por la cara anterior del cuello hacia el centro-centro de la epífisis, sin intentar reducción forzada.", True, "Correcto: un solo tornillo canulado centro-centro ofrece máxima estabilidad con mínimo riesgo de penetración articular y NAV."),
                    ("Reducción cerrada forzada en mesa ortopédica seguida de tres tornillos en el cuadrante superolateral.", False, "Tanto la manipulación brusca como los tornillos en el cuadrante superolateral multiplican la NAV."),
                    ("Tracción cutánea durante 8 semanas.", False, "No previene la progresión del deslizamiento."),
                    ("Hemiprótesis bipolar de cadera.", False, "Completamente inapropiada en un adolescente con epífisis viable."),
                ]),
                preg(7, "A los 4 meses de una fijación con tornillo canulado por SCFE estable, el adolescente desarrolla dolor intenso y rigidez global severa de cadera. La radiografía muestra que el espacio articular se estrechó a 2 mm (>50% menos que la cadera sana) y la punta del tornillo parece rozar el acetábulo. ¿Qué complicación presenta?", [
                    ("Condrolisis secundaria a penetración intraarticular del tornillo.", True, "Correcto: la penetración del implante desencadena destrucción rápida del cartílago articular con estrechamiento >50% del espacio."),
                    ("Sinovitis transitoria viral.", False, "No causa pérdida severa del espacio articular radiográfico ni se asocia a prominencia del tornillo."),
                    ("Enfermedad de Perthes sobreagregada.", False, "No es el mecanismo ni la edad."),
                    ("Consolidación fisiológica normal de la fisis.", False, "El cierre fisario no estrecha el espacio articular cartilaginoso."),
                ]),
                preg(8, "Un adolescente de 14 años sufre caída leve y llega en ambulancia con dolor inguinal insoportable, pierna acortada en rotación externa e incapacidad TOTAL para apoyar peso incluso con muletas. La radiografía muestra SCFE severa de 60 grados. Según Loder, ¿cómo se clasifica y cuál es su principal riesgo?", [
                    ("SCFE inestable de Loder, con riesgo elevado de necrosis avascular (20–50%) que exige estabilización quirúrgica urgente (<24 h).", True, "Correcto: la incapacidad absoluta para apoyar peso define inestabilidad de Loder y marca urgencia quirúrgica con descompresión capsular y fijación suave (o Dunn modificada en centros expertos)."),
                    ("SCFE estable de Loder, que puede programarse electivamente en 3 semanas.", False, "No poder apoyar peso la clasifica como inestable."),
                    ("Fractura de cadera Delbet I no quirúrgica.", False, "Es una SCFE inestable y requiere cirugía urgente."),
                    ("Sinovitis aguda postraumática con riesgo de NAV de 0%.", False, "La SCFE inestable conlleva el mayor riesgo de NAV de toda la cadera adolescente."),
                ]),
            ],
            "caso": {
                "titulo": "Adolescente de 12 años que consulta por 'dolor de rodilla'",
                "intro": "Un varón de 12 años con obesidad (IMC percentil 98) acude a urgencias acompañado de su madre por dolor sordo en la rodilla derecha y cojera progresiva de 4 semanas. Niega fiebre y logra caminar despacio apoyando el pie.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La rodilla derecha luce completamente normal, sin derrame ni dolor a la palpación. ¿Qué maniobra exploratoria y medida inmediata debes realizar antes de pedir cualquier radiografía?",
                        "opciones": [
                            {"t": "Explorar la cadera derecha buscando signo de Drehmann y limitación de rotación interna; al confirmar Drehmann positivo, sentarlo en silla de ruedas (descarga inmediata) y pedir Rx AP de pelvis y axial de rana.", "ok": True, "next": "n2", "fb": "Exacto: el dolor referido por el nervio obturador engaña con frecuencia; identificar Drehmann y suspender la carga protege la epífisis."},
                            {"t": "Solicitar solo radiografía AP y lateral de rodilla derecha porque ahí señala el dolor.", "ok": False, "next": "n1", "fb": "Error clásico que retrasa semanas el diagnóstico de una SCFE y puede acabar en deslizamiento inestable."},
                            {"t": "Recetar paracetamol y fisioterapia de rodilla durante 4 semanas.", "ok": False, "next": "n1", "fb": "Dejar caminar una SCFE sin diagnóstico arriesga un colapso agudo con necrosis avascular."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "En la AP de pelvis la línea de Klein derecha no cruza la epífisis y la proyección de rana confirma una epifisiolistesis con ángulo de Southwick de 32 grados; la cadera izquierda está normal. ¿Cómo la clasificas según Loder y cuál es el plan quirúrgico?",
                        "opciones": [
                            {"t": "SCFE estable moderada; fijación in situ urgente con UN solo tornillo canulado roscado entrando por la cara anterior del cuello hacia el centro-centro de la epífisis, sin manipulación forzada.", "ok": True, "next": "n3", "fb": "Correcto: al poder apoyar peso es estable (Loder) y la fijación in situ con un tornillo único tiene <1–2% de riesgo de NAV."},
                            {"t": "SCFE inestable; reducción cerrada enérgica en mesa de tracción hasta lograr 0 grados.", "ok": False, "next": "n2", "fb": "El paciente apoyaba peso (estable) y forzar una reducción cerrada crónica provoca necrosis avascular."},
                            {"t": "Enfermedad de Perthes Herring B; osteotomía de Salter.", "ok": False, "next": "n2", "fb": "A los 12 años con signo de Drehmann y línea de Klein alterada es una SCFE, no Perthes."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Durante la cirugía colocas el tornillo canulado en posición centro-centro. ¿Qué verificación fluoroscópica es OBLIGATORIA antes de cerrar la herida para prevenir la condrolisis?",
                        "opciones": [
                            {"t": "Realizar la prueba fluoroscópica continua ('approach-withdraw') rotando la cadera desde rotación interna máxima hasta posición de rana completa verificando que la punta quede >=5 mm bajo el hueso subcondral.", "ok": True, "next": "fin", "fb": "Excelente: una vista AP y lateral aisladas pueden ocultar una punta protruyendo por el borde esférico; el barrido dinámico descarta penetración articular."},
                            {"t": "Basta con una sola proyección AP porque el tornillo se ve dentro del hueso.", "ok": False, "next": "n3", "fb": "En una esfera (cabeza femoral), una punta puede parecer intraósea en AP y estar fuera del cartílago en oblicua."},
                            {"t": "Avanzar la punta del tornillo 2 mm dentro del acetábulo para dar más fijación.", "ok": False, "next": "n3", "fb": "Cruzar la articulación provoca condrolisis devastadora segura."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: detectaste una SCFE oculta tras dolor referido a rodilla, suspendiste la carga de inmediato, ejecutaste fijación in situ centro-centro y descartaste penetración articular con barrido fluoroscópico.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Cerramos nuestro primer bloque de ortopedia pediátrica con uno de los cuadros más evaluados en exámenes y más críticos en urgencias: el niño que llega cojeando o quejándose de la rodilla. Hoy vas a dominar los criterios de Kocher, la enfermedad de Perthes con el pilar lateral de Herring y la epifisiolistesis femoral proximal estable e inestable.",
                "puentes": [
                    "Empecemos por el filtro de urgencias: el dolor referido a rodilla y los criterios de Kocher para separar sinovitis transitoria de artritis séptica.",
                    "Entremos a la enfermedad de Perthes: el niño de cuatro a ocho años, el signo de la semiluna y las cuatro fases de Waldenström.",
                    "Ahora definamos quién en Perthes solo se observa y quién se beneficia de cirugía usando la edad y el pilar lateral de Herring.",
                    "Pasemos al adolescente: epifisiolistesis femoral proximal, signo de Drehmann, línea de Klein y cuándo pedir perfil endocrino.",
                    "Revisemos la clasificación de Loder entre estable e inestable y las reglas exactas de quirófano del tornillo canulado único.",
                    "Hablemos de las complicaciones que no debemos producir: necrosis avascular, condrolisis por penetración articular y pinzamiento tipo CAM.",
                    "Cerremos con las cuatro preguntas rápidas y los cuatro errores fatales que nunca cometerás ante una cadera dolorosa pediátrica.",
                ],
                "cierre": "¡Bloque 3 de TyO R2 completado! Ya dominas la biología fisaria, el codo infantil, el trauma diafisario y maltrato, la displasia de cadera y toda la patología dolorosa de la cadera pediátrica. En el siguiente bloque continuamos con Ortopedia Pediátrica II: PEVAC, alteraciones torsionales, pie plano, parálisis cerebral y displasias esqueléticas.",
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r2_block(3, lessons)


if __name__ == "__main__":
    main()
