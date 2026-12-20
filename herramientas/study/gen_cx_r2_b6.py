"""Generador de Cirugía General R2 Bloque 6: Trauma Intermedio y Cirugía de Control de Daños.
Produce apps/study/galeria/cx-r2-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,870–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r2-b6-svg-control-danos",
        "Cirugía de control de daños (CCD) y diamante letal",
        "Diamante letal · Reanimación 1:1:1 y TXA · Fase I abreviada · Fase II UCI · Fase III definitiva",
        [
            (
                "DIAMANTE LETAL",
                "Hipotermia, acidosis, coagulopatía e hipocalcemia",
                "T <35 °C, pH <7.2 o déficit de base >-8, coagulopatía aguda del trauma y Ca2+ iónico <1.0 mmol/L se retroalimentan y exigen truncar la cirugía.",
            ),
            (
                "REANIMACIÓN RCD",
                "Hipotensión permisiva, balance 1:1:1 y TXA <3 h",
                "PAS 80–90 mmHg salvo TCE grave, cristaloides mínimos, CE:PFC:plaquetas 1:1:1, ácido tranexámico temprano (<3 h) y reposición activa de calcio IV.",
            ),
            (
                "FASE I (<60–90 MIN)",
                "Laparotomía abreviada y cierre abdominal temporal",
                "Empaquetamiento de 4 cuadrantes, hemostasia rápida y control de contaminación con ligadura/engrapado sin anastomosis ni estomas; TPN o bolsa de Bogotá.",
            ),
            (
                "FASES II Y III",
                "Normalización en UCI y reexploración a 24–48 h",
                "Fase II: recalentar, aclarar lactato y corregir coagulopatía guiada por TEG/ROTEM. Fase III: desempaquetar, reconstruir tránsito y cierre fascial.",
            ),
        ],
        nota="En el paciente exsanguinado la prioridad no es la perfección anatómica inicial sino restaurar la fisiología antes de alcanzar el punto de no retorno.",
    )
    write_clinical_svg(
        "cx-r2-b6-svg-trauma-organo-solido",
        "Trauma abdominal cerrado de órgano sólido",
        "AAST I–V y WSES I–IV · MNO estructurado · Angioembolización · Hemostasia hepática y esplénica",
        [
            (
                "AAST / WSES",
                "Integrar anatomía en TC con estabilidad hemodinámica",
                "AAST clasifica grados I–V en bazo, hígado y riñón (lesión vascular = alto grado); WSES (I–IV) prioriza la hemodinamia para definir MNO o cirugía.",
            ),
            (
                "MNO Y BLUSH",
                "Criterios estrictos y angioembolización selectiva/proximal",
                "MNO exige estabilidad, sin peritonitis ni otra lesión quirúrgica, TC contrastada y quirófano 24/7. Extravasación activa o pseudoaneurisma indica embolización.",
            ),
            (
                "HEMOSTASIA HEPÁTICA",
                "Compresión, Pringle <=15–20 min y empaquetamiento",
                "Pringle distingue sangrado arterial/portal (cede) de venas suprahepáticas o cava retrohepática (persiste); empaquetar restaurando anatomía o realizar hepatotomía.",
            ),
            (
                "BAZO Y OPSI",
                "Esplenectomía rápida en inestabilidad y vacunación",
                "Ante falla del MNO o choque: movilización medial y esplenectomía rápida sobre esplenorrafia prolongada; vacunar contra encapsulados (idealmente día 14) para evitar OPSI.",
            ),
        ],
        nota="La falla del manejo no operatorio se identifica por inestabilidad hemodinámica, caída persistente de Hb, peritonitis o síndrome compartimental abdominal.",
    )
    write_clinical_svg(
        "cx-r2-b6-svg-trauma-duodeno-pancreas",
        "Trauma de víscera hueca, duodeno y páncreas",
        "Signo del cinturón · Intestino y colon · Kocher y duodeno AAST I–V · Wirsung en páncreas",
        [
            (
                "DETECCIÓN TEMPRANA",
                "Signo del cinturón, líquido libre y exámenes seriados",
                "Sospechar lesión intestinal ante líquido libre en TC sin órgano sólido roto, neumoperitoneo o hematoma mesentérico; laparoscopía diagnóstica en penetrante selecto.",
            ),
            (
                "DELGADO Y COLON",
                "Reparación primaria vs. resección y control de daños",
                "Lesión <50 % sin choque ni retraso: cierre primario; >50 % o desvascularización: resección y anastomosis primaria. Derivación o engrapado si inestabilidad o sepsis masiva.",
            ),
            (
                "DUODENO (AAST I–V)",
                "Kocher completo, hematoma conservador y exclusión pilórica",
                "Hematoma intramural estable: SNG + NPT. Laceración simple: duodenorrafia transversal sin tensión. Lesiones complejas: exclusión pilórica o triple ostomía.",
            ),
            (
                "PÁNCREAS (WIRSUNG)",
                "Integridad del conducto principal define conducta",
                "Grados I–II sin lesión ductal: drenaje cerrado sin suturar conducto. Grado III distal: pancreatectomía distal. Grados IV–V proximales: drenaje/CCD y referencia HPB.",
            ),
        ],
        nota="Un retraso >24 horas en diagnosticar perforación intestinal o duodenal eleva drásticamente la mortalidad por peritonitis química, fístula y sepsis abdominal.",
    )
    write_clinical_svg(
        "cx-r2-b6-svg-trauma-cervical-toracico",
        "Trauma cervical y torácico intermedio",
        "Zonas I–III y enfoque no-zone · Hemotórax masivo · Ventana pericárdica · Toracotomía de reanimación",
        [
            (
                "CUELLO NO-ZONE",
                "Signos duros a quirófano vs. signos blandos a angio-TC",
                "Zonas I (clavícula-cricoides), II (cricoides-ángulo mandibular), III (ángulo-base cráneo). Signos duros = exploración inmediata; estables = angio-TC + estudio aerodigestivo.",
            ),
            (
                "HEMOTÓRAX / VÍA AÉREA",
                "Criterios de toracotomía y lesión traqueobronquial",
                "Toracotomía urgente si >1,500 mL inicial o >200 mL/h x 2–4 h. Fuga aérea masiva sin reexpansión pulmonar exige broncoscopía para descartar rotura traqueobronquial.",
            ),
            (
                "VENTANA PERICÁRDICA",
                "Trauma precordial oculto en paciente estable",
                "En heridas de la caja cardiaca con eFAST dudoso o sospecha de hemopericardio oculto, la ventana subxifoidea o transdiafragmática define esternotomía/toracotomía.",
            ),
            (
                "TORACOTOMÍA EDT",
                "Anterolateral izquierda 5.º EIC y pinzamiento aórtico",
                "Indicada en trauma torácico penetrante con paro presenciado y signos de vida: pericardiotomía anterior al nervio frénico, cardiorrafia y pinza aórtica supradiafragmática.",
            ),
        ],
        nota="El enfoque no-zone evita cervicotomías negativas innecesarias en pacientes estables sin retrasar jamás la exploración en quienes presentan signos duros.",
    )
    write_clinical_svg(
        "cx-r2-b6-svg-trauma-vascular",
        "Trauma vascular periférico y de extremidades",
        "Signos duros vs. API <0.9 · Control proximal/distal · Shunts <6 h · Safena invertida · Fasciotomía",
        [
            (
                "SIGNOS DUROS VS. API",
                "Exploración inmediata vs. angio-TC con índice <0.9",
                "Sangrado pulsátil, hematoma expansivo, ausencia de pulsos, 6 P o soplo/frémito = quirófano directo. Signos blandos: medir API/ITB y solicitar angio-TC si <0.9.",
            ),
            (
                "CONTROL Y SHUNTS",
                "Proximal/distal antes del hematoma y perfusión <6 h",
                "Torniquete prehospitalario con hora registrada; preparar pierna contralateral. En CCD o fractura inestable, colocar shunt intravascular temporal para limitar isquemia caliente.",
            ),
            (
                "RECONSTRUCCIÓN",
                "Fogarty, desbridamiento intimal y safena contralateral",
                "Desbridar hasta íntima sana, embolectomía con Fogarty y heparina regional. Reparación primaria sin tensión o injerto autólogo de safena magna contralateral invertida.",
            ),
            (
                "FASCIOTOMÍA",
                "Cuatro compartimentos de pierna por dos incisiones",
                "Profiláctica o terapéutica ante isquemia >4–6 h, lesión arteriovenosa combinada o delta P <30 mmHg: incisión anterolateral y posteromedial liberando los 4 compartimentos.",
            ),
        ],
        nota="Nunca abras un hematoma vascular de extremidad sin control arterial proximal y distal previo; la ventana crítica de isquemia caliente muscular es menor a 6 horas.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b6-cirugia-control-danos",
            "numero": 1,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Cirugía de control de daños (CCD)",
            "subtitulo": "Diamante letal, reanimación de control de daños 1:1:1, laparotomía abreviada Fase I, normalización en UCI Fase II y reconstrucción definitiva Fase III",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Diamante letal (hipotermia, acidosis, coagulopatía e hipocalcemia), RCD 1:1:1 y secuencia de CCD en fases I, II y III",
            "preguntaInicial": "Un varón de 31 años con múltiples heridas por proyectil abdominal llega con PAS 72/44 mmHg, FC 138 lpm, temperatura de 34.6 °C, pH arterial 7.14, déficit de base de −11 mEq/L y calcio ionizado de 0.86 mmol/L: ¿por qué debes abandonar la reparación anatómica definitiva, qué metas de reanimación activas y cómo ejecutas las tres fases de la cirugía de control de daños?",
            "resumen": {
                "intro": "La cirugía de control de daños (CCD) transformó el manejo del paciente politraumatizado exsanguinado al anteponer la supervivencia fisiológica sobre la reconstrucción anatómica en un solo tiempo. Cuando la reserva metabólica se agota por hemorragia masiva, intentar anastomosis intestinales o reparaciones complejas en un paciente frío, acidótico y coagulopático conduce inexorablemente a muerte en quirófano. Para el residente de Cirugía General R2, el dominio de la CCD implica reconocer precozmente el diamante letal, acoplar la reanimación de control de daños desde el arribo y ejecutar con disciplina las fases I, II y III hasta lograr un cierre seguro.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología del diamante letal y agotamiento de la reserva fisiológica",
                        "rotulos": [
                            "Hipotermia crítica (<35 °C)",
                            "Acidosis metabólica grave",
                            "Coagulopatía aguda del trauma",
                            "Hipocalcemia: el cuarto vértice",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b6-svg-control-danos",
                            "Integración fisiopatológica del diamante letal, reanimación de control de daños y fases I a III de la CCD.",
                        ),
                        "puntos": [
                            "La hipotermia central menor de 35 °C deteriora la cascada enzimática de la coagulación y reduce de forma abrupta la adhesión plaquetaria dependiente del factor de von Willebrand. Por debajo de 34 °C la mortalidad en trauma hemorrágico se eleva exponencialmente, y cada grado perdido tras abrir la cavidad peritoneal acelera la hemorragia difusa en capa no susceptible de ligadura mecánica.",
                            "La hipoperfusión tisular sostenida obliga al metabolismo anaerobio con acumulación de ácido láctico, generando acidosis metabólica grave definida operativamente por un pH arterial menor de 7.20 o un déficit de base peor de −8 mEq/L. Un pH de 7.2 reduce en más de 50 % la actividad del complejo factor VIIa-factor tisular y frena la generación de trombina, perpetuando el sangrado microvascular.",
                            "La coagulopatía aguda inducida por trauma surge minutos después del golpe incluso antes de la hemodilución por fluidos. La combinación de daño tisular masivo e hipoperfusión activa la vía de la proteína C, degrada el glucocálix endotelial (endoteliopatía del trauma), agota el fibrinógeno e induce hiperfibrinólisis temprana, cuadro que se agrava dramáticamente si se administran cristaloides en exceso.",
                            "El concepto contemporáneo amplía la tríada clásica hacia el diamante letal al incorporar la hipocalcemia (calcio ionizado <1.0–1.1 mmol/L). Tanto la hipoperfusión inicial como el citrato contenido en los concentrados eritrocitarios y el plasma fresco quelan el calcio sérico; sin calcio ionizado adecuado fallan simultáneamente la formación del coágulo de fibrina, la contractilidad miocárdica y el tono vasomotor periférico.",
                        ],
                    },
                    {
                        "titulo": "Selección temprana para CCD y reanimación de control de daños (RCD)",
                        "rotulos": [
                            "Umbrales de decisión precoz",
                            "Hipotensión permisiva selectiva",
                            "Transfusión balanceada 1:1:1",
                            "TXA <3 h y cristaloides mínimos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Metas hemodinámicas de la reanimación de control de daños y monitorización del choque hemorrágico grave.",
                        ),
                        "puntos": [
                            "El error más letal en control de daños es decidirlo demasiado tarde, cuando ya existe coagulopatía incontrolable tras dos horas de cirugía. Se anticipa CCD ante mecanismos de alta energía con lesiones multicavitarias, necesidad de transfusión masiva, pH <7.2, temperatura <35 °C, déficit de base >-8, coagulopatía clínica manifiesta o requerimiento estimado de tiempo quirúrgico reconstructivo superior a 90 minutos.",
                            "La reanimación de control de daños (RCD) comienza desde urgencias y acompaña la cirugía. Mientras la hemorragia no esté controlada quirúrgicamente se aplica hipotensión permisiva manteniendo presión arterial sistólica entre 80 y 90 mmHg (PAM 50–65 mmHg) para evitar desprender el coágulo primario y limitar dilución; esta estrategia está contraindicada en traumatismo craneoencefálico moderado-grave o lesión medular, donde se exige PAS >=100–110 mmHg.",
                            "En hemorragia exsanguinante se activa inmediatamente el protocolo de transfusión masiva con proporción balanceada 1:1:1 de concentrados eritrocitarios, plasma fresco congelado y plaquetas (ensayo PROPPR) o sangre total O de bajo título cuando esté disponible. A la par se administra calcio intravenoso empírico (1 g de cloruro de calcio o 2–3 g de gluconato cada 4 unidades de sangre) vigilando calcio ionizado >1.1 mmol/L.",
                            "Basado en el ensayo CRASH-2, el ácido tranexámico (1 g IV en 10 minutos seguido de 1 g en 8 horas) debe administrarse dentro de las primeras 3 horas tras la lesión para reducir mortalidad por hemorragia; pasadas 3 horas su uso empeora el pronóstico. Paralelamente se restringen los cristaloides balanceados al mínimo indispensable (<1 L inicial), evitando soluciones salinas 0.9 % que producen acidosis hiperclorémica y edema visceral.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparotomía por herida abdominal por proyectil con lesión hepática y colónica, a los 25 minutos el anestesiólogo informa pH 7.16, temperatura 34.4 °C, lactato 7.8 mmol/L, 6 unidades de paquete globular transfundidas y sangrado difuso en bordes. ¿Qué decisión intraoperatoria tomas?",
                            "respuesta": "Declarar inmediatamente cirugía de control de daños: abortar cualquier anastomosis colónica o reconstrucción definitiva, empaquetar el hígado, engrapar en discontinuidad los cabos del colon para contener la contaminación, colocar cierre temporal abdominal y trasladar a UCI bajo reanimación 1:1:1, calcio IV y recalentamiento activo.",
                        },
                    },
                    {
                        "titulo": "Fase I: laparotomía abreviada, empaquetamiento y control de contaminación",
                        "rotulos": [
                            "Incisión y empaquetamiento",
                            "Hemostasia rápida y shunts",
                            "Contaminación sin anastomosis",
                            "Cierre temporal abdominal",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Soporte transfusional masivo 1:1:1 y vigilancia de coagulopatía durante la Fase I de la laparotomía abreviada.",
                        ),
                        "puntos": [
                            "La Fase I debe completarse idealmente en menos de 60 a 90 minutos. Se realiza laparotomía media amplia desde apéndice xifoides hasta sínfisis del pubis, evacuando coágulos rápidamente y empaquetando sistemáticamente los cuatro cuadrantes (suprahepático, esplénico, parietocólicos y hueco pélvico) con compresas quirúrgicas tibias para restaurar temporalmente la presión arterial y permitir que anestesia alcance volumen circulante.",
                            "Tras unos minutos de estabilización se retiran las compresas secuencialmente comenzando por el cuadrante menos sospechoso para exponer el foco sangrante principal. Se priorizan maniobras rápidas: ligadura de vasos prescindibles, esplenectomía o nefrectomía expeditas, empaquetamiento perihepático o pélvico firme, reparación vascular simple o colocación de un shunt intravascular temporal en vasos mayores críticos (arteria mesentérica superior o ilíaca).",
                            "El control de la contaminación gastrointestinal debe ser veloz y definitivo para la fase aguda: las perforaciones pequeñas se cierran con sutura continua en una capa o se resecan los segmentos destruidos mediante grapadora lineal dejando los cabos intestinales cerrados en discontinuidad dentro del abdomen. Está contraindicado realizar anastomosis intestinales o confeccionar estomas en Fase I por el alto riesgo de fuga, necrosis y pérdida de tiempo crítico.",
                            "La laparotomía concluye con un cierre temporal abdominal (CTA) sin tensión para prevenir síndrome compartimental abdominal y facilitar reexploración. La técnica preferida es el cierre asistido por vacío (sistema comercial ABThera o técnica artesanal de Barker con lámina fenestrada visceral, compresas/esponja, drenajes y película adhesiva con succión a −125 mmHg), reservando la bolsa de Bogotá cuando no se dispone de presión negativa.",
                        ],
                    },
                    {
                        "titulo": "Fase II: reanimación fisiológica en UCI y hemostasia guiada por viscoelastometría",
                        "rotulos": [
                            "Recalentamiento y perfusión",
                            "Corrección de lactato y pH",
                            "Guía por TEG y ROTEM",
                            "Vigilancia de abdomen abierto",
                        ],
                        "puntos": [
                            "En la Fase II el paciente pasa a la unidad de cuidados intensivos con el objetivo exclusivo de revertir el diamante letal en las siguientes 24 a 48 horas. Se implementa recalentamiento activo multimodal (mantas de aire forzado, calentamiento de gases respiratorios, líquidos y hemoderivados tibios a 39–40 °C, elevación térmica ambiental) hasta sostener una temperatura central superior a 36.0 °C.",
                            "La normalización de la perfusión tisular se guía con metas dinámicas objetivas: aclaramiento sostenido del lactato sérico hacia <2 mmol/L, corrección del déficit de base a valores mejores de −4 mEq/L, normalización del pH >7.30, estabilidad hemodinámica sin escalada de vasopresores y recuperación del calcio ionizado >1.1 mmol/L. Nunca se utiliza bicarbonato de sodio de forma rutinaria salvo acidosis extrema refractaria.",
                            "Una vez detenido el sangrado quirúrgico mecánico, la reposición empírica 1:1:1 transiciona hacia una terapia dirigida por tromboelastografía (TEG) o tromboelastometría rotacional (ROTEM). El tiempo R prolongado indica déficit de factores (plasma), el ángulo alfa bajo o amplitud máxima disminuida orientan a hipofibrinogenemia (crioprecipitado/fibrinógeno para meta >150–200 mg/dL) o trombocitopenia (plaquetas), y la lisis a 30 minutos (LY30 >3 %) traduce hiperfibrinólisis.",
                            "La vigilancia estrecha del abdomen abierto en UCI busca detectar precozmente hemorragia quirúrgica persistente que obligue a retorno no planeado a quirófano (por ejemplo, gasto hemático sostenido por el sistema de vacío, inestabilidad refractaria tras corregir coagulopatía o necesidad continua de transfusión). Además se mide presión intraabdominal (PIA) a través de la sonda vesical porque incluso con abdomen abierto puede aparecer síndrome compartimental abdominal secundario.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las 8 horas de UCI tras Fase I por trauma hepático empaquetado, el paciente tiene T 36.5 °C, pH 7.34, INR 1.1 y fibrinógeno 210 mg/dL, pero drena 900 mL de sangre roja fresca en 2 horas por el sistema de vacío y requiere aumento progresivo de noradrenalina. ¿Cuál es la interpretación y conducta?",
                            "respuesta": "Con el diamante letal corregido, el sangrado persistente de alto débito traduce hemorragia quirúrgica mecánica no controlada (o arterial susceptible de embolización). Debe indicarse retorno inmediato no planeado a quirófano o arteriografía con angioembolización urgente según disponibilidad y estabilidad.",
                        },
                    },
                    {
                        "titulo": "Fase III: reexploración programada, reconstrucción definitiva y cierre fascial",
                        "rotulos": [
                            "Ventana ideal de 24–48 horas",
                            "Desempaquetamiento secuencial",
                            "Reconstrucción del tránsito",
                            "Cierre fascial definitivo",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Reexploración quirúrgica estéril en Fase III para desempaquetamiento, reconstrucción anatómica y cierre fascial.",
                        ),
                        "puntos": [
                            "La Fase III se programa de manera óptima entre las 24 y 48 horas posteriores a la laparotomía inicial, una vez revertidos hipotermia, acidosis y coagulopatía. Retirar compresas antes de 24 horas incrementa el riesgo de resangrado hepático o pélvico, mientras que diferir el desempaquetamiento más allá de 48 a 72 horas eleva drásticamente la incidencia de abscesos intraabdominales, sepsis y fracaso del cierre fascial.",
                            "En quirófano, el desempaquetamiento se realiza irrigando generosamente con solución salina tibia para desprender las compresas sin arrancar el coágulo superficial de la cápsula hepática ni del lecho retroperitoneal. Se inspeccionan sistemáticamente todas las vísceras sólidas y huecas en busca de lesiones inadvertidas durante el caos de la Fase I, verificando viabilidad intestinal y hemostasia definitiva.",
                            "Con el paciente normotérmico y estable se restablece la continuidad intestinal mediante anastomosis primarias término-terminales o latero-laterales sin tensión (o derivación selectiva únicamente si persiste edema severo, hipoperfusión o alto riesgo de fuga), se sustituyen shunts vasculares temporales por injertos autólogos definitivos y, si existe necesidad nutricional previsible, se coloca sonda nasoyeyunal distal.",
                            "La meta final es lograr el cierre fascial primario sin tensión (<20 mmHg de presión pico aérea y sin aumento crítico de PIA) idealmente dentro de los primeros 7 días. Cuando el edema visceral impide el cierre inmediato, se continúa terapia de presión negativa combinada con tracción fascial mediada por malla (mesh-mediated fascial traction) con reexploraciones cada 48 horas para evitar hernias ventrales planeadas y fístulas enteroatmosféricas.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones mayores del abdomen abierto y prevención de secuelas",
                        "rotulos": [
                            "Síndrome compartimental (SCA)",
                            "Fístula enteroatmosférica",
                            "Infección y sepsis abdominal",
                            "Soporte nutricional y profilaxis",
                        ],
                        "puntos": [
                            "El síndrome compartimental abdominal (PIA sostenida >20 mmHg asociada a disfunción orgánica nueva: oliguria, hipoxemia con presiones pico elevadas o caída del gasto cardiaco) puede desarrollarse incluso bajo cierre temporal si las compresas están excesivamente apretadas o persiste hemorragia retroperitoneal. Exige descompresión inmediata en quirófano o UCI abriendo el dispositivo temporal y evitando reanimación cristaloide desmedida.",
                            "La fístula enteroatmosférica es la complicación más temida del abdomen abierto prolongado, asociada a mortalidad de hasta 20–40 %. Su prevención exige cubrir siempre las asas con una lámina protectora visceral no adherente, evitar contacto directo de esponjas de succión sobre suturas intestinales, manipular suavemente el intestino edematizado y lograr el cierre fascial definitivo en el menor plazo fisiológicamente seguro.",
                            "Las colecciones intraabdominales y la sepsis terciaria aumentan conforme se multiplican las reoperaciones y los días de exposición visceral. El lavado meticuloso en Fase III, la suspensión temprana de antibióticos profilácticos cuando no existe peritonitis establecida (24 horas en trauma hueco sin infección residual) y la vigilancia microbiológica dirigida reducen sobreinfecciones nosocomiales y resistencia antimicrobiana.",
                            "El manejo integral en UCI incluye nutrición enteral trófica o temprana tan pronto el paciente supera el choque y no tiene intestino en discontinuidad (reduciendo edema parietal y acelerando el cierre fascial), tromboprofilaxis mecánica inmediata seguida de heparina de bajo peso molecular a las 24–48 horas una vez asegurada la hemostasia, y balance hídrico estricto hacia neutralidad tras estabilización.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Cronología operativa de las fases de la cirugía de control de daños",
                    "columnas": ["Fase", "Escenario y tiempo", "Objetivos centrales", "Conductas prohibidas o errores"],
                    "filas": [
                        ["RCD (Fase 0)", "Prehospitalario / Urgencias", "Hipotensión permisiva (salvo TCE), 1:1:1, TXA <3 h, Ca2+", "Bolos masivos de cristaloides (>1–2 L) o retrasar quirófano"],
                        ["Fase I", "Quirófano (<60–90 min)", "Empaquetamiento 4 cuadrantes, hemostasia rápida, control contaminación, CTA", "Realizar anastomosis, estomas o cierre fascial bajo tensión"],
                        ["Fase II", "UCI (24–48 h)", "Recalentar >36 °C, aclarar lactato, guiar coagulación por TEG/ROTEM", "Ignorar sangrado quirúrgico continuo o PIA elevada con CTA"],
                        ["Fase III", "Quirófano (24–48 h)", "Desempaquetar suave, revisar lesiones ocultas, reconstruir y cerrar fascia", "Retirar compresas <24 h (resangrado) o >72 h (sepsis/falla cierre)"],
                    ],
                },
                "banderas_rojas": [
                    "Prolongar una laparotomía >90 minutos intentando anastomosis o reconstrucciones complejas en un paciente con T <35 °C y pH <7.2.",
                    "Aplicar hipotensión permisiva (PAS 80–90 mmHg) en un politraumatizado con traumatismo craneoencefálico moderado-grave concurrente.",
                    "Omitir la reposición de calcio intravenoso durante transfusión masiva: la hipocalcemia por citrato bloquea hemostasia e inotropismo.",
                    "Administrar ácido tranexámico después de 3 horas de ocurrido el trauma: pierde eficacia e incrementa la mortalidad hemorrágica.",
                    "Cerrar la fascia abdominal bajo tensión al término de Fase I, precipitando síndrome compartimental abdominal y necrosis visceral.",
                ],
                "perlas": [
                    "La decisión de activar CCD debe tomarse en los primeros 15–20 minutos según fisiología y mecanismo, nunca como último recurso tras la exanguinación.",
                    "El diamante letal suma hipocalcemia (<1.0–1.1 mmol/L) a hipotermia, acidosis y coagulopatía aguda del trauma.",
                    "En Fase I los cabos intestinales lesionados se engrapan en discontinuidad; las anastomosis y los estomas pertenecen a la Fase III.",
                    "Si el paciente ya está caliente, sin acidosis ni coagulopatía en UCI pero continúa sangrando por el vacío, el problema es quirúrgico y requiere retorno inmediato.",
                    "Irrigar con salina tibia al desempaquetar en Fase III evita arrancar el coágulo hepático y reduce resangrado al retirar compresas.",
                    "La terapia de presión negativa con lámina visceral no adherente y tracción fascial mediada por malla maximiza el cierre fascial definitivo y previene fístulas enteroatmosféricas.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos el Bloque 6 de Cirugía General R2 sobre Trauma Intermedio y Cirugía de Control de Daños. En esta primera sesión analizaremos el diamante letal, la reanimación balanceada y la ejecución ordenada de las fases I, II y III de la CCD.",
                "puentes": [
                    "Comencemos por la fisiopatología del diamante letal y por qué la hipotermia, acidosis, coagulopatía e hipocalcemia obligan a cambiar el plan operatorio.",
                    "Ahora definamos cuándo activar precozmente la CCD y cómo integrar la reanimación de control de daños con proporción 1:1:1 y ácido tranexámico.",
                    "Entremos al quirófano en Fase I: laparotomía abreviada, empaquetamiento sistemático, control de contaminación sin anastomosis y cierre abdominal temporal.",
                    "Acompañemos al paciente a la UCI en Fase II para revertir el diamante letal, interpretar TEG o ROTEM y vigilar sangrado persistente.",
                    "Revisemos la Fase III entre las 24 y 48 horas: desempaquetamiento seguro, reconstrucción definitiva y estrategias para lograr el cierre fascial.",
                    "Cerremos revisando las complicaciones mayores del abdomen abierto, especialmente el síndrome compartimental abdominal y la fístula enteroatmosférica.",
                ],
                "cierre": "Dominar la cirugía de control de daños consiste en saber cuándo detenerse a tiempo: salvar la fisiología en Fase I te permite reconstruir la anatomía con éxito en Fase III.",
            },
            "tarjetas": [
                card("¿Cuáles son los cuatro componentes fisiopatológicos del diamante letal en el trauma hemorrágico grave?", "Hipotermia (<35 °C), acidosis metabólica (pH <7.2 o déficit de base >-8), coagulopatía aguda del trauma e hipocalcemia (Ca2+ ionizado <1.0–1.1 mmol/L)."),
                card("¿Por qué la hipocalcemia agrava el choque hemorrágico durante la reanimación masiva en CCD?", "Porque el citrato de los hemocomponentes quela el calcio ionizado, indispensable para la cascada de coagulación, la contractilidad miocárdica y el tono vascular."),
                card("¿Cuál es la meta de presión arterial sistólica en la hipotensión permisiva de RCD y cuál es su contraindicación principal?", "PAS de 80–90 mmHg (PAM 50–65 mmHg) hasta control quirúrgico; está contraindicada en traumatismo craneoencefálico moderado-grave o lesión medular (meta PAS >=100–110 mmHg)."),
                card("¿En qué ventana temporal máxima debe administrarse el ácido tranexámico según CRASH-2 y cuál es su dosis estándar?", "Dentro de las primeras 3 horas tras el trauma: 1 g IV en 10 minutos seguido de 1 g en infusión continua durante 8 horas (pasadas 3 h aumenta mortalidad)."),
                card("¿Cuál es la proporción transfusional de referencia respaldada por el ensayo PROPPR en reanimación de control de daños?", "Relación balanceada 1:1:1 de concentrados eritrocitarios, plasma fresco congelado y plaquetas (o sangre total O de bajo título cuando está disponible)."),
                card("¿Cuál es la duración máxima recomendada y las tres metas técnicas de la Fase I de la cirugía de control de daños?", "Duración ideal <60–90 minutos: control rápido de hemorragia (empaquetamiento/ligadura/shunt), control de contaminación sin anastomosis ni estomas y cierre abdominal temporal."),
                card("¿Qué debe hacerse con las lesiones intestinales destructivas durante la Fase I de una laparotomía de control de daños?", "Resecar rápidamente el segmento destruido y dejar los cabos engrapados en discontinuidad dentro del abdomen, difiriendo anastomosis o estomas para la Fase III."),
                card("¿Qué ventajas ofrece el cierre temporal abdominal con terapia de presión negativa (ABThera/Barker) sobre la bolsa de Bogotá?", "Evacúa líquido rico en citocinas, cuantifica pérdidas hemáticas, protege las asas con lámina no adherente y facilita tracción fascial para mayores tasas de cierre primario."),
                card("¿Qué hallazgo en TEG o ROTEM durante la Fase II en UCI orienta específicamente a transfundir crioprecipitado o concentrado de fibrinógeno?", "Un ángulo alfa disminuido o una amplitud máxima/MCF reducida en FIBTEM que reflejan hipofibrinogenemia (meta terapéutica de fibrinógeno >150–200 mg/dL)."),
                card("En un paciente en Fase II con T 36.4 °C, pH 7.35 y coagulación normal que sigue drenando sangre abundante por el cierre temporal, ¿qué indica?", "Hemorragia quirúrgica mecánica no controlada (o sangrado arterial activo) que exige retorno urgente no planeado a quirófano o angioembolización inmediata."),
                card("¿Cuál es la ventana temporal óptima para la Fase III (reexploración definitiva) tras empaquetamiento abdominal y por qué?", "Entre 24 y 48 horas: retirar antes de 24 h aumenta el riesgo de resangrado y diferir más de 48–72 h incrementa sepsis intraabdominal y falla de cierre fascial."),
                card("¿Cuál es la medida intraoperatoria clave para prevenir la fístula enteroatmosférica durante el manejo del abdomen abierto?", "Interponer siempre una lámina visceral protectora no adherente entre el intestino y la esponja de vacío, manipular suavemente las asas y lograr el cierre fascial lo antes posible."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 29 años con múltiples heridas por arma de fuego en abdomen lleva 30 minutos en quirófano. Presenta T 34.5 °C, pH 7.15, déficit de base −10 mEq/L, Ca2+ iónico 0.88 mmol/L y sangrado difuso en capa tras 7 unidades de paquete globular. Tiene laceración hepática profunda y lesión colónica destructiva. ¿Cuál es la conducta quirúrgica más adecuada?",
                    [
                        "Continuar con resección colónica, anastomosis primaria colo-cólica y colostomía derivativa protectora",
                        "Empaquetamiento perihepático, resección rápida con cabos colónicos engrapados en discontinuidad y cierre abdominal temporal",
                        "Hepatectomía derecha anatómica formal seguida de cierre fascial hermético con puntos de retención",
                        "Administrar 4 litros de solución salina 0.9 % tibia y cerrar abdomen dejando drenajes pasivos",
                    ],
                    1,
                    "El paciente cumple todos los criterios del diamante letal; debe ejecutarse Fase I de CCD sin anastomosis ni estomas y trasladarse a UCI para reanimación fisiológica.",
                ),
                preg(
                    "¿Cuál es el mecanismo principal por el cual la hipocalcemia severa se considera el cuarto vértice del diamante letal en trauma masivo?",
                    [
                        "El exceso de bicarbonato aumenta la excreción renal de fosfato sin afectar la hemostasia",
                        "El calcio ionizado elevado induce vasoconstricción coronaria y fibrinólisis excesiva",
                        "El citrato de los hemoderivados quela el Ca2+ ionizado, deteriorando cascada de coagulación, inotropismo y tono vascular",
                        "La hipocalcemia únicamente produce espasmo carpopedal tardío sin impacto hemodinámico agudo",
                    ],
                    2,
                    "La quelación de calcio por citrato sumada a la hipoperfusión bloquea la formación del coágulo dependiente de calcio y deprime directamente la función miocárdica.",
                ),
                preg(
                    "Un paciente politraumatizado con hemoperitoneo masivo y traumatismo craneoencefálico grave (Glasgow 6, hematoma subdural en expansión) espera entrada a quirófano. ¿Qué meta de presión arterial sistólica debes mantener durante la RCD?",
                    [
                        "Hipotensión permisiva estricta de PAS 70–80 mmHg para evitar resangrado abdominal",
                        "PAS >=100–110 mmHg para preservar la presión de perfusión cerebral, evitando hipotensión permisiva",
                        "PAS de 60 mmHg con infusión de nitroprusiato hasta completar el empaquetamiento",
                        "PAS >180 mmHg mediante bolos de cristaloides salinos al 0.9 %",
                    ],
                    1,
                    "La hipotensión permisiva (PAS 80–90 mmHg) está contraindicada en TCE moderado-grave o lesión medular por el alto riesgo de isquemia cerebral secundaria.",
                ),
                preg(
                    "Respecto al uso de ácido tranexámico (TXA) en el trauma hemorrágico grave basado en el estudio CRASH-2, señala la afirmación correcta:",
                    [
                        "Reduce la mortalidad por hemorragia cuando se administra dentro de las primeras 3 horas tras la lesión",
                        "Su mayor beneficio se obtiene cuando se administra entre las 6 y 12 horas posteriores al trauma",
                        "Solo está indicado si el INR basal supera 2.5 en el laboratorio central",
                        "Debe sustituir por completo a la transfusión de plasma y crioprecipitado en proporción 1:1:1",
                    ],
                    0,
                    "CRASH-2 demostró beneficio claro en supervivencia si TXA (1 g + 1 g en 8 h) se inicia <3 horas desde el trauma; después de 3 horas se asocia a mayor mortalidad por sangrado.",
                ),
                preg(
                    "Durante la Fase II en UCI, un paciente en abdomen abierto presenta un trazado ROTEM con FIBTEM muy reducido y fibrinógeno sérico de 95 mg/dL, mientras el tiempo R/CT y el recuento plaquetario son normales. ¿Qué hemocomponente está específicamente indicado?",
                    [
                        "Concentrados eritrocitarios aislados sin otros hemoderivados",
                        "Infusión de protamina intravenosa",
                        "Crioprecipitado o concentrado de fibrinógeno para restaurar fibrinógeno >150–200 mg/dL",
                        "Vitamina K oral en dosis única diaria",
                    ],
                    2,
                    "El fibrinógeno es el primer factor de coagulación en agotarse en hemorragia masiva; un FIBTEM bajo exige crioprecipitado o concentrado de fibrinógeno.",
                ),
                preg(
                    "En un paciente en Fase II tras CCD por trauma pélvico y abdominal cerrado empaquetado, se registra presión intraabdominal (PIA) sostenida de 24 mmHg por sonda vesical, presiones pico respiratorias en ascenso y oliguria progresiva pese a tener una bolsa de Bogotá. ¿Cuál es la conducta inmediata?",
                    [
                        "Aumentar la PEEP y administrar furosemida en bolo sin modificar el cierre abdominal",
                        "Reconocer síndrome compartimental abdominal secundario y descomprimir inmediatamente el cierre abdominal temporal",
                        "Esperar hasta completar 72 horas para realizar la Fase III programada",
                        "Infundir 2 litros adicionales de solución salina 0.9 % para forzar la diuresis",
                    ],
                    1,
                    "El síndrome compartimental abdominal puede ocurrir incluso con abdomen abierto si el cierre temporal está tenso o hay resangrado/edema; exige descompresión inmediata.",
                ),
                preg(
                    "¿Cuál es el momento óptimo para realizar la Fase III (reexploración programada y desempaquetamiento) en un paciente que normalizó temperatura, lactato y coagulación en UCI?",
                    [
                        "A las 4 a 6 horas de la cirugía inicial, antes de que las compresas se humedezcan",
                        "Entre las 24 y 48 horas tras la Fase I",
                        "Al séptimo día posoperatorio para asegurar cicatrización hepática completa",
                        "Únicamente si desarrolla fiebre >39 °C o leucocitosis >25,000/µL",
                    ],
                    1,
                    "La ventana de 24–48 horas equilibra hemostasia estable del lecho empaquetado con menor riesgo de abscesos, sepsis y pérdida de dominio fascial.",
                ),
                preg(
                    "Durante la Fase III, el edema intestinal moderado impide aproximar la línea media sin elevar la presión pico inspiratoria y la PIA >20 mmHg. ¿Qué estrategia optimiza la probabilidad de cierre fascial definitivo sin crear una fístula enteroatmosférica?",
                    [
                        "Forzar el cierre fascial con suturas de acero de retención totales sin importar la tensión",
                        "Colocar esponja de vacío directamente sobre las asas intestinales sin lámina protectora",
                        "Mantener cierre temporal con presión negativa, lámina visceral no adherente y tracción fascial mediada por malla con reevaluación cada 48 horas",
                        "Dejar el abdomen completamente descubierto con gasas secas al aire ambiente",
                    ],
                    2,
                    "La combinación de lámina protectora visceral, terapia de presión negativa y tracción fascial secuencial (mesh-mediated fascial traction) maximiza el cierre fascial seguro.",
                ),
            ],
            "caso": {
                "titulo": "Decisión intraoperatoria de CCD: del diamante letal a la Fase III",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en sala de choque a un motociclista de 28 años con trauma abdominal cerrado de alta energía, PAS 76/48 mmHg, FC 136 lpm, Glasgow 15, eFAST ampliamente positivo en Morrison y hueco pélvico, T 35.0 °C y lactato de 8.2 mmol/L. ¿Cuál es tu estrategia inmediata de reanimación antes de entrar a quirófano?",
                        "opciones": [
                            {"t": "Administrar 4 litros de solución salina 0.9 % en bolo y enviarlo a TC contrastada para estadificar el grado hepático", "ok": False, "ir": "n1", "fb": "Error crítico: la inestabilidad con eFAST positivo contraindica la TC y los cristaloides masivos agravan la coagulopatía y la acidosis hiperclorémica."},
                            {"t": "Activar PTM 1:1:1, administrar ácido tranexámico 1 g IV (<3 h) y calcio IV, mantener hipotensión permisiva (PAS 80–90 mmHg) y pasar de inmediato a quirófano", "ok": True, "ir": "n2", "fb": "Correcto: aplicas reanimación de control de daños sin demorar el control quirúrgico de la hemorragia."},
                            {"t": "Iniciar noradrenalina en dosis altas sin hemoderivados y observar 2 horas en urgencias", "ok": False, "ir": "n1", "fb": "Los vasopresores sin reposición hemática ni control quirúrgico empeoran la isquemia esplácnica y la mortalidad."},
                        ],
                    },
                    "n2": {
                        "texto": "En la laparotomía media encuentras hemoperitoneo de 2.5 L, laceración hepática profunda con sangrado venoso activo, desgarro mesentérico y segmento de 25 cm de yeyuno desvascularizado. A los 35 minutos el anestesiólogo reporta T 34.4 °C, pH 7.17, déficit de base −11 mEq/L y rezumado difuso. ¿Cómo concluyes la Fase I?",
                        "opciones": [
                            {"t": "Realizar resección yeyunal con anastomosis manual en dos planos, colecistectomía y cierre fascial definitivo", "ok": False, "ir": "n2", "fb": "Peligroso: construir una anastomosis y prolongar la cirugía en pleno diamante letal dispara el riesgo de fuga y muerte por exanguinación."},
                            {"t": "Empaquetamiento perihepático firme, ligadura del vaso mesentérico, resección rápida con cabos yeyunales engrapados en discontinuidad y cierre temporal abdominal con TPN", "ok": True, "ir": "n3", "fb": "Ejecución impecable de Fase I: controlaste hemorragia y contaminación en <60–90 minutos sin exponer al paciente a anastomosis ni tensión fascial."},
                            {"t": "Construir una yeyunostomía terminal y fístula mucosa en cuadrante inferior derecho antes de empaquetar", "ok": False, "ir": "n2", "fb": "Los estomas consumen tiempo valioso, dañan la pared abdominal y tienen alta tasa de necrosis durante el choque; deben evitarse en Fase I."},
                        ],
                    },
                    "n3": {
                        "texto": "A las 36 horas en UCI el paciente tiene T 36.8 °C, pH 7.36, lactato 1.4 mmol/L, Ca2+ iónico 1.18 mmol/L, TEG normal y gasto mínimo serohemático por el sistema de vacío. ¿Cuál es la conducta apropiada ahora?",
                        "opciones": [
                            {"t": "Esperar hasta el día 5 para garantizar que el hígado haya cicatrizado por completo", "ok": False, "ir": "n3", "fb": "Diferir más allá de 48–72 horas incrementa drásticamente abscesos perihepáticos, sepsis y pérdida de dominio fascial."},
                            {"t": "Programar Fase III en quirófano: desempaquetar con irrigación tibia, revisar lesiones ocultas, realizar anastomosis yeyuno-yeyunal y cierre fascial si no hay tensión", "ok": True, "ir": "fin", "fb": "Decisión óptima: aprovechas la ventana de 24–48 horas con fisiología normalizada para completar la reconstrucción definitiva segura."},
                            {"t": "Retirar las compresas a la cabecera en UCI sin anestesia ni soporte quirúrgico", "ok": False, "ir": "n3", "fb": "Inaceptable: el desempaquetamiento puede reactivar sangrado mayor y requiere quirófano preparado además de reconstrucción intestinal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia. Integraste la reanimación de control de daños, la detección intraoperatoria del diamante letal y la secuencia completa de fases I, II y III.",
                    },
                },
            },
            "guias": [
                {"nombre": "EAST — Damage Control Resuscitation in Patients with Severe Traumatic Hemorrhage: Practice Management Guideline (Cannon JW et al., J Trauma Acute Care Surg)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28248952/"},
                {"nombre": "WSES — The Open Abdomen in Trauma and Non-Trauma Patients: WSES Guidelines (Coccolini F et al., World J Emerg Surg)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29434652/"},
                {"nombre": "PROPPR Randomized Clinical Trial — Transfusion of Plasma, Platelets, and Red Blood Cells in a 1:1:1 vs 1:1:2 Ratio (Holcomb JB et al., JAMA)", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/25671255/"},
                {"nombre": "CRASH-2 Trial — Effects of Tranexamic Acid on Death, Vascular Occlusive Events, and Blood Transfusion in Trauma Patients (Lancet)", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/20554319/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b6-trauma-organo-solido",
            "numero": 2,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Trauma abdominal cerrado de órgano sólido",
            "subtitulo": "Escalas AAST I–V y WSES para bazo, hígado y riñón, manejo no operatorio, angioembolización, criterios de falla y hemostasia quirúrgica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "AAST I–V y WSES, criterios de MNO, angioembolización de blush arterial, maniobra de Pringle y esplenectomía con profilaxis OPSI",
            "preguntaInicial": "Un varón de 34 años tras choque vehicular frontal llega estable (PA 118/72 mmHg, FC 92 lpm) y la TC contrastada muestra lesión esplénica AAST grado IV con extravasación activa de contraste ('blush' arterial) y hemoperitoneo moderado sin neumoperitoneo: ¿cómo estratificas la lesión por AAST/WSES, qué papel tiene la angioembolización y cuándo conviertes a hemostasia quirúrgica?",
            "resumen": {
                "intro": "El manejo contemporáneo del trauma abdominal cerrado de bazo, hígado y riñón ha evolucionado de la laparotomía obligatoria hacia el manejo no operatorio (MNO) selectivo, logrando tasas de preservación orgánica superiores al 80–90 % en pacientes estables. Sin embargo, el éxito del MNO no es pasivo: exige estratificación precisa mediante las escalas AAST y WSES, detección oportuna de lesiones vasculares para angioembolización, reconocimiento temprano de falla del MNO y dominio técnico de las maniobras quirúrgicas de hemostasia hepática y esplénica cuando la inestabilidad impone el paso a quirófano.",
                "secciones": [
                    {
                        "titulo": "Escala AAST (grados I–V) y clasificación WSES para bazo, hígado y riñón",
                        "rotulos": [
                            "Actualización AAST 2018",
                            "Clasificación WSES I–IV",
                            "Bazo e hígado: grados altos",
                            "Riñón: vascular y colector",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b6-svg-trauma-organo-solido",
                            "Estratificación AAST/WSES, algoritmo de manejo no operatorio, angioembolización y técnicas de hemostasia quirúrgica.",
                        ),
                        "puntos": [
                            "La escala de lesión orgánica de la AAST (actualizada en 2018) clasifica el trauma de bazo, hígado y riñón en grados I a V integrando hallazgos de tomografía, operatorios y patológicos. Un aporte crucial de la revisión 2018 fue incorporar explícitamente la presencia de lesión vascular intraparenquimatosa (pseudoaneurisma o fístula arteriovenosa) o sangrado activo con extensión peritoneal para elevar automáticamente la lesión a grado IV o V.",
                            "Mientras la AAST es estrictamente anatómica, las guías WSES integran la gravedad anatómica con el estado hemodinámico en cuatro clases: WSES I (lesión menor AAST I–II estable), WSES II (moderada AAST III estable), WSES III (severa AAST IV–V estable) y WSES IV (cualquier grado anatómico en paciente hemodinámicamente inestable). Esta matriz recuerda que la fisiología siempre gobierna sobre la imagen.",
                            "En el bazo, los grados I–II incluyen hematomas subcapsulares <50 % o laceraciones <3 cm; el grado III abarca laceraciones >3 cm; el grado IV comprende lesión vascular o desvascularización >25 %, y el grado V corresponde a bazo estallado o avulsión hiliar. En el hígado, el grado IV compromete 25–75 % de un lóbulo o sangrado activo intraperitoneal, y el grado V involucra >75 % del lóbulo o lesiones venosas yuxtahepáticas (cava retrohepática o venas suprahepáticas).",
                            "En el trauma renal, los grados I–II corresponden a contusión o laceración cortical <1 cm sin afectación del sistema colector; el grado III supera 1 cm sin fuga urinaria; el grado IV implica laceración del sistema colector con extravasación urinaria, lesión vascular segmentaria o infarto parcial; y el grado V denota riñón estallado, avulsión del pedículo o trombosis arterial principal. La fase excretora tardía (5–10 minutos) en TC es obligatoria para identificar fugas urinarias.",
                        ],
                    },
                    {
                        "titulo": "Criterios de manejo no operatorio (MNO) y vigilancia estructurada",
                        "rotulos": [
                            "Requisitos absolutos de MNO",
                            "TC multifase en el estable",
                            "Protocolo de monitoreo clínico",
                            "Tromboprofilaxis y movilización",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Valoración seriada a la cabecera con ultrasonido eFAST para vigilar evolución de hemoperitoneo y estabilidad clínica.",
                        ),
                        "puntos": [
                            "El MNO es el estándar de oro para lesiones cerradas de hígado, bazo y riñón independientemente del grado AAST siempre que se cumplan cuatro requisitos absolutos: estabilidad hemodinámica sostenida (o respuesta completa y estable a reanimación inicial), ausencia de peritonitis difusa, ausencia de otra lesión intraabdominal que requiera laparotomía (por ejemplo, perforación de víscera hueca) y disponibilidad institucional de monitoreo continuo, banco de sangre, radiología intervencionista y quirófano 24/7.",
                            "La tomografía computarizada abdominopélvica con contraste intravenoso en fases arterial y venosa portal (añadiendo fase excretora tardía si hay hematuria o sospecha renal) constituye la piedra angular en el paciente estable. Permite cuantificar el hemoperitoneo, graduar con exactitud la lesión AAST, identificar extravasación activa o pseudoaneurismas y descartar signos indirectos de lesión de víscera hueca o mesenterio.",
                            "Los pacientes con lesiones AAST grados III a V ingresan a UCI o intermedios para examen abdominal seriado por el mismo equipo quirúrgico, monitoreo continuo y hemoglobina cada 4–6 horas durante las primeras 24 horas. La TC de control rutinaria en pacientes asintomáticos de bajo grado no está indicada y se reserva para cambios clínicos o seguimiento selectivo de pseudoaneurismas.",
                            "Iniciar tromboprofilaxis con heparina de bajo peso molecular entre las 24 y 48 horas tras confirmar estabilidad de hemoglobina y ausencia de sangrado activo es seguro, no aumenta la falla del MNO y reduce la tromboembolia pulmonar. El reposo absoluto prolongado carece de sustento y se sustituye por movilización temprana progresiva tras 24 horas estables.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 42 años con trauma cerrado presenta lesión hepática AAST grado IV, PA 124/76 mmHg, FC 86 lpm, abdomen blando sin irritación peritoneal y sin extravasación activa en TC. ¿Es candidata a manejo no operatorio o el grado IV obliga a laparotomía?",
                            "respuesta": "Es excelente candidata a manejo no operatorio (WSES III): en trauma hepático cerrado el grado anatómico AAST por sí solo no indica cirugía mientras exista estabilidad hemodinámica, ausencia de peritonitis y disponibilidad de vigilancia estrecha, angioembolización y quirófano inmediato.",
                        },
                    },
                    {
                        "titulo": "Papel de la angioembolización selectiva y proximal en lesiones vasculares",
                        "rotulos": [
                            "Blush arterial y pseudoaneurisma",
                            "Embolización proximal vs. distal",
                            "Angiografía en hígado y riñón",
                            "Complicaciones posembolización",
                        ],
                        "puntos": [
                            "La angioembolización transcatéter ha elevado la tasa de éxito del MNO por encima del 90 % en lesiones de alto grado. Sus indicaciones primarias en el paciente hemodinámicamente estable (o respondedor transitorio en centro con sala híbrida inmediata) son la extravasación activa de medio de contraste ('blush' arterial), los pseudoaneurismas postraumáticos y las fístulas arteriovenosas identificados en la TC contrastada.",
                            "En el trauma esplénico existen dos técnicas complementarias: la embolización proximal del tronco de la arteria esplénica (con coils o tapones vasculares) reduce la presión de perfusión intraparenquimatosa manteniendo viable el órgano mediante colaterales gástricas cortas y gastroepiploicas, ideal en lesiones multifocales o grados AAST IV–V incluso sin blush evidente; la embolización distal supraselectiva ocluye un vaso focal sangrante pero conlleva mayor riesgo de infarto segmentario.",
                            "En el trauma hepático, la angioembolización supraselectiva de ramas de la arteria hepática controla con alta eficacia el sangrado arterial activo y funciona también como complemento esencial tras un empaquetamiento perihepático exitoso en pacientes sometidos a CCD que persisten con blush arterial en TC posoperatoria. En el riñón, la embolización superselectiva detiene el sangrado preservando al máximo las nefronas funcionales, evitando nefrectomías innecesarias.",
                            "Aunque es altamente efectiva, la angioembolización no está exenta de complicaciones que el R2 debe vigilar: síndrome posembolización (fiebre autolimitada y dolor en hipocondrio), infarto o absceso esplénico, necrosis hepática o biliar isquémica (especialmente tras embolización de arteria hepática principal con trombosis portal concomitante), bilomas, hemobilia tardía y nefropatía por contraste.",
                        ],
                    },
                    {
                        "titulo": "Criterios de falla del manejo no operatorio y complicaciones tardías",
                        "rotulos": [
                            "Inestabilidad hemodinámica",
                            "Descenso persistente de Hb",
                            "Peritonitis y SCA secundario",
                            "Complicaciones biliopancreáticas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Criterios hemodinámicos y gasométricos de falla del manejo no operatorio que obligan a conversión quirúrgica inmediata.",
                        ),
                        "puntos": [
                            "La causa más frecuente y urgente de falla del MNO es el desarrollo de inestabilidad hemodinámica (taquicardia progresiva, hipotensión refractaria, elevación de lactato o deterioro neurológico por hipoperfusión), la cual ocurre predominantemente en las primeras 24 a 48 horas, aunque la ruptura esplénica tardía puede manifestarse días o semanas después. Ante inestabilidad manifiesta se abandona de inmediato el MNO y se procede a laparotomía exploradora.",
                            "También constituye criterio de falla la caída progresiva de la hemoglobina acompañada de requerimiento transfusional creciente (clásicamente necesidad de más de 2 a 4 unidades de concentrados eritrocitarios en 24 horas atribuibles exclusivamente al órgano sólido, sin respuesta a embolización o sin disponibilidad de angiografía). Persistir con transfusiones repetidas retrasa peligrosamente el control definitivo y desencadena coagulopatía dilucional.",
                            "La aparición de signos de irritación peritoneal, fiebre persistente con leucocitosis creciente o abdomen a tensión con PIA >20 mmHg y oliguria obliga a descartar una lesión de víscera hueca inicialmente inadvertida, peritonitis biliar masiva o síndrome compartimental abdominal por hemoperitoneo voluminoso. En presencia de peritonitis generalizada la laparotomía es obligatoria.",
                            "Las complicaciones tardías del MNO hepático —bilomas sintomáticos, fístulas biliares persistentes, hemobilia (tríada de Quincke: dolor en hipocondrio derecho, ictericia y hemorragia digestiva) o abscesos perihepáticos— suelen resolverse mediante un enfoque multidisciplinario mínimamente invasivo que combina drenaje percutáneo guiado por imagen, CPRE con esfinterotomía/prótesis biliar para descomprimir la vía biliar y angioembolización en caso de hemobilia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 38 años en día 6 de MNO por laceración hepática grado IV desarrolla fiebre de 38.6 °C, dolor en hipocondrio derecho, bilirrubina total de 3.8 mg/dL y la TC muestra una colección perihepática homogénea de 9 cm sin aire libre ni peritonitis generalizada. ¿Cuál es la conducta de elección?",
                            "respuesta": "Sospechar biloma infectado o colección biliar postraumática: indicar drenaje percutáneo guiado por TC/ultrasonido con cultivo y antibiótico dirigido; si persiste fístula biliar de alto gasto, complementar con CPRE y colocación de prótesis biliar para descomprimir el árbol biliar, evitando laparotomía innecesaria.",
                        },
                    },
                    {
                        "titulo": "Maniobras quirúrgicas de hemostasia hepática escalonada",
                        "rotulos": [
                            "Compresión manual directa",
                            "Maniobra de Pringle <=15–20 min",
                            "Empaquetamiento perihepático",
                            "Hepatotomía y ligadura selectiva",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Secuencia escalonada de control hemorrágico hepático en quirófano: compresión, Pringle, empaquetamiento y tractotomía.",
                        ),
                        "puntos": [
                            "Al ingresar a una laparotomía por trauma hepático sangrante, el primer paso inmediato es la compresión manual bimanual del parénquima restableciendo su anatomía natural contra la columna y el diafragma mientras se evacúa el hemoperitoneo y anestesia recupera volemia. Las laceraciones superficiales con sangrado venoso de baja presión suelen controlarse con electrocauterio de argón, agentes hemostáticos tópicos (celulosa oxidada, matriz de gelatina-trombina) o un parche pediculado de epiplón mayor.",
                            "Si el sangrado persiste tras compresión manual, se ejecuta la maniobra de Pringle pinzando de forma atraumática el ligamento hepatoduodenal (arteria hepática, vena porta y colédoco) a través del hiato de Winslow por periodos intermitentes <=15 a 20 minutos (con intervalos de reperfusión de 5 minutos). Esta maniobra tiene valor diagnóstico inmediato: si la hemorragia cede, el origen es arterial hepático o portal; si continúa profusamente sangre venosa oscura, indica lesión de venas suprahepáticas o de la vena cava retrohepática.",
                            "Ante hemorragia masiva, lesión venosa yuxtahepática o inicio del diamante letal, la técnica salvadora de elección es el empaquetamiento perihepático formal. Se colocan compresas dobladas sobre la cara diafragmática y debajo de la cara visceral para comprimir el parénquima entre sí —sin introducir compresas dentro de la fisura lacerada porque la abren más— y evitando comprimir excesivamente la vena cava inferior, lo cual comprometería el retorno venoso.",
                            "Cuando el paciente está estable y el sangrado arterial o biliar profundo no cede con compresión simple, se recurre a hepatotomía o tractotomía con fractura digital o grapadora vascular lineal para exponer y ligar selectivamente los vasos y conductos biliares lesionados bajo visión directa. Las resecciones hepáticas anatómicas formales rara vez se indican en la urgencia y se reservan para destrucción lobar masiva o necrosis tardía, mientras que el sangrado retrohepático incontrolable puede requerir exclusión vascular total o derivación atriocava en centros expertos.",
                        ],
                    },
                    {
                        "titulo": "Hemostasia esplénica quirúrgica, exploración renal y profilaxis OPSI",
                        "rotulos": [
                            "Esplenectomía rápida en choque",
                            "Esplenorrafia en casos selectos",
                            "Exploración de hematoma renal",
                            "Prevención y vacunación OPSI",
                        ],
                        "puntos": [
                            "En un paciente hemodinámicamente inestable por trauma esplénico o con falla del MNO, la esplenectomía rápida prevalece sobre cualquier intento de preservación prolongada. Se tracciona suavemente el bazo en sentido medial, se incide el ligamento esplenorrenal lateralmente en el plano avascular retroperitoneal, se elevan bazo y cola del páncreas hacia la línea media, se ligan los vasos cortos protegiendo la curvatura mayor gástrica y se controla el hilio esplénico preservando la cola pancreática.",
                            "Las técnicas de preservación quirúrgica —esplenorrafia con suturas con pledgets, aplicación de hemostáticos tópicos, envoltura en malla absorbible o esplenectomía parcial— se reservan estrictamente para pacientes hemodinámicamente estables operados por otra causa que presentan lesiones esplénicas limitadas (grados I–III) sin coagulopatía ni lesiones múltiples amenazantes. Nunca debe sacrificarse la vida del paciente por salvar el bazo.",
                            "Durante una laparotomía por trauma abdominal cerrado, un hematoma retroperitoneal lateral (zona II perirrenal) estable y no expansivo NO debe explorarse si se conoce o presume un riñón contralateral funcional, ya que abrir la fascia de Gerota libera el efecto de taponamiento y eleva drásticamente la tasa de nefrectomía. La exploración renal se reserva para hematomas expansivos o pulsátiles, sangrado activo no contenido o avulsión del pedículo, idealmente obteniendo control vascular hiliar previo.",
                            "Todo paciente sometido a esplenectomía enfrenta riesgo de por vida (mayor en los primeros 2 años) de infección fulminante posesplenectomía (OPSI) causada principalmente por bacterias encapsuladas: Streptococcus pneumoniae, Neisseria meningitidis y Haemophilus influenzae tipo b. Debe administrarse vacunación completa idealmente a los 14 días posoperatorios (o antes del egreso si existe riesgo de pérdida de seguimiento), educar sobre fiebre como urgencia médica absoluta y prescribir antibiótico de rescate inicial cuando corresponda.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz decisional WSES/AAST en trauma cerrado de órgano sólido",
                    "columnas": ["Clase WSES", "Grado AAST y hemodinamia", "Conducta de primera línea", "Recurso adjunto clave"],
                    "filas": [
                        ["WSES I (Menor)", "AAST I–II · Estable", "Manejo no operatorio (MNO) y vigilancia clínica", "Analgesia, Hb seriada y tromboprofilaxis 24–48 h"],
                        ["WSES II (Moderada)", "AAST III · Estable", "MNO en intermedios/UCI + TC multifase", "Angioembolización si aparece blush o pseudoaneurisma"],
                        ["WSES III (Severa)", "AAST IV–V · Estable", "MNO en UCI + alta consideración de angiografía", "Embolización proximal/selectiva; quirófano listo 24/7"],
                        ["WSES IV (Inestable)", "AAST I–V · Inestable", "Laparotomía exploradora inmediata (sin TC)", "Pringle + empaquetamiento hepático o esplenectomía rápida"],
                    ],
                },
                "banderas_rojas": [
                    "Trasladar a tomografía a un paciente hemodinámicamente inestable con eFAST positivo solo para conocer el grado AAST.",
                    "Empaquetar el hígado metiendo compresas dentro de la laceración parenquimatosa o comprimiendo la cava inferior: agrava el sangrado y colapsa el retorno venoso.",
                    "Abrir un hematoma retroperitoneal zona II perirrenal estable y no expansivo durante una laparotomía por trauma cerrado sin indicación vascular.",
                    "Prolongar intentos de esplenorrafia en un paciente con choque hemorrágico, hipotermia o múltiples lesiones intraabdominales.",
                    "Dar de alta a un paciente esplenectomizado sin plan documentado de vacunación contra bacterias encapsuladas ni educación sobre signos de OPSI.",
                ],
                "perlas": [
                    "La clasificación WSES prioriza la estabilidad hemodinámica sobre el grado anatómico AAST: cualquier grado inestable es WSES IV y va a quirófano.",
                    "Si la maniobra de Pringle (<=15–20 min) NO detiene el sangrado hepático, sospecha lesión de venas suprahepáticas o de la vena cava retrohepática.",
                    "En trauma esplénico estable con blush arterial o grado AAST IV–V, la angioembolización proximal reduce la presión intraparenquimatosa conservando perfusión por vasos cortos.",
                    "La tromboprofilaxis con HBPM iniciada a las 24–48 horas tras confirmar estabilidad de hemoglobina es segura y no aumenta la falla del MNO.",
                    "Durante la esplenectomía de urgencia, incidir el ligamento esplenorrenal para movilizar el bazo hacia la línea media permite controlar rápidamente el hilio sin lesionar la cola del páncreas.",
                    "La vacunación contra S. pneumoniae, N. meningitidis y H. influenzae tipo b se programa idealmente al día 14 posesplenectomía para lograr mejor respuesta inmune, o previo al alta si peligra el seguimiento.",
                ],
            },
            "guion": {
                "entrada": "Continuamos el Bloque 6 de Cirugía General R2 analizando el trauma abdominal cerrado de órgano sólido: cómo combinar las escalas AAST y WSES, seleccionar el manejo no operatorio, indicar angioembolización y ejecutar hemostasia quirúrgica hepática y esplénica.",
                "puentes": [
                    "Primero revisemos cómo la escala AAST 2018 y la clasificación WSES integran anatomía tomográfica y hemodinamia en bazo, hígado y riñón.",
                    "A continuación establezcamos los criterios estrictos para el manejo no operatorio seguro y el protocolo de vigilancia en sala crítica.",
                    "Exploremos el papel decisivo de la angioembolización selectiva y proximal ante extravasación activa o pseudoaneurisma.",
                    "Identifiquemos con claridad los signos clínicos y gasométricos que definen la falla del MNO y el manejo de complicaciones tardías.",
                    "Entremos al quirófano para repasar paso a paso la hemostasia hepática escalonada: compresión, maniobra de Pringle, empaquetamiento y hepatotomía.",
                    "Concluyamos con la hemostasia esplénica rápida frente a esplenorrafia, el manejo del hematoma renal zona II y la profilaxis contra OPSI.",
                ],
                "cierre": "El manejo no operatorio exitoso depende de vigilancia activa y humildad quirúrgica: emboliza temprano cuando haya blush y opera sin demora ante la menor señal de falla hemodinámica.",
            },
            "tarjetas": [
                card("¿Qué cambio fundamental incorporó la actualización 2018 de la escala AAST para bazo, hígado y riñón?", "Integró explícitamente las lesiones vasculares (pseudoaneurisma, fístula arteriovenosa o sangrado activo con extensión peritoneal) para elevarlas automáticamente a grados IV o V."),
                card("¿Qué diferencia a la clasificación WSES (clases I–IV) respecto de la escala AAST en trauma de órgano sólido?", "La WSES combina la gravedad anatómica AAST con el estado hemodinámico; cualquier lesión anatómica con inestabilidad corresponde a WSES IV e indica cirugía inmediata."),
                card("¿Cuáles son los cuatro requisitos obligatorios para indicar manejo no operatorio (MNO) en trauma cerrado de órgano sólido?", "Estabilidad hemodinámica sostenida, ausencia de peritonitis, ausencia de otra indicación de laparotomía y disponibilidad 24/7 de monitoreo, TC, radiología intervencionista y quirófano."),
                card("¿Qué fase tomográfica adicional es indispensable solicitar cuando se sospecha lesión renal AAST grado IV?", "La fase excretora tardía (5 a 10 minutos tras el contraste IV) para detectar extravasación urinaria del sistema colector o lesión pieloureteral."),
                card("En trauma esplénico estable con blush arterial o grado AAST IV–V, ¿cómo actúa la angioembolización proximal de la arteria esplénica?", "Reduce la presión de perfusión parenquimatosa deteniendo el sangrado mientras conserva la viabilidad del bazo a través de vasos gástricos cortos y gastroepiploicos."),
                card("¿Qué cuatro eventos clínicos definen la falla del manejo no operatorio en trauma abdominal cerrado de órgano sólido?", "Inestabilidad hemodinámica, descenso persistente de Hb con requerimiento transfusional creciente (>2–4 U sin control), aparición de peritonitis o desarrollo de síndrome compartimental abdominal."),
                card("¿Cuál es la duración segura recomendada de cada ciclo de maniobra de Pringle y qué estructuras anatómicas pinza?", "Pinza el ligamento hepatoduodenal (arteria hepática, vena porta y colédoco) durante <=15 a 20 minutos continuos con periodos de reperfusión de 5 minutos."),
                card("Durante una laparotomía por trauma hepático, si la maniobra de Pringle NO reduce el sangrado venoso oscuro masivo, ¿qué lesión sospechas?", "Lesión venosa yuxtahepática de las venas suprahepáticas o de la vena cava inferior retrohepática."),
                card("¿Cuál es la técnica correcta del empaquetamiento perihepático para evitar agravar la hemorragia o el choque?", "Colocar compresas sobre la cara diafragmática y bajo la cara visceral restaurando la anatomía hepática sin introducir gasas dentro de la laceración ni colapsar la vena cava."),
                card("¿Cuándo debe explorarse un hematoma retroperitoneal lateral (zona II perirrenal) hallado durante laparotomía por trauma cerrado?", "Solo si es expansivo, pulsátil o presenta sangrado activo no contenido; si es estable y contenido se deja intacto para evitar pérdida del taponamiento y nefrectomía innecesaria."),
                card("¿Cuándo es segura iniciar tromboprofilaxis con heparina de bajo peso molecular en el MNO de trauma hepático o esplénico?", "Entre las 24 y 48 horas tras confirmar estabilidad hemodinámica, hemoglobina estable y ausencia de sangrado activo, sin elevar la tasa de falla del MNO."),
                card("¿Contra qué bacterias encapsuladas y en qué momento ideal se indica la vacunación profiláctica contra OPSI tras esplenectomía de urgencia?", "Contra Streptococcus pneumoniae, Neisseria meningitidis y Haemophilus influenzae tipo b, idealmente al día 14 posoperatorio (o antes del egreso si peligra el seguimiento)."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 36 años tras colisión vehicular ingresa con PA 116/74 mmHg, FC 90 lpm y abdomen blando. La TC contrastada demuestra laceración esplénica con extravasación activa de contraste ('blush' arterial) hacia el parénquima y hemoperitoneo moderado sin neumoperitoneo. Según las guías WSES y AAST 2018, ¿cuál es la conducta de elección?",
                    [
                        "Laparotomía inmediata con esplenectomía por tratarse automáticamente de lesión inestable",
                        "Observación en sala general sin monitoreo ni intervención vascular por estar normotenso",
                        "Manejo no operatorio en unidad monitorizada complementado con angioembolización esplénica urgente",
                        "Lavado peritoneal diagnóstico antes de decidir cualquier medida",
                    ],
                    2,
                    "Es un trauma esplénico WSES III (AAST IV por lesión vascular en paciente estable); la angioembolización urgente maximiza el rescate esplénico dentro del MNO.",
                ),
                preg(
                    "Durante una laparotomía de urgencia por trauma hepático grave en choque hemorrágico, ejecutas compresión manual y aplicas una maniobra de Pringle efectiva, pero persiste sangrado venoso oscuro masivo desde la profundidad posterior del lóbulo derecho. ¿Cuál es el origen anatómico más probable y la maniobra prioritaria?",
                    [
                        "Rama periférica de la arteria hepática izquierda; realizar colecistectomía y ligadura de arteria cística",
                        "Lesión de venas suprahepáticas o vena cava retrohepática; aplicar empaquetamiento perihepático firme y activar CCD",
                        "Hemorragia de la vena gástrica izquierda; realizar vagotomía troncular inmediata",
                        "Sangrado del conducto colédoco; insertar sonda en T de Kehr",
                    ],
                    1,
                    "Cuando la maniobra de Pringle no controla el sangrado hepático, el flujo proviene de las venas suprahepáticas o la cava retrohepática; el empaquetamiento perihepático bien orientado es la primera medida salvadora.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en un paciente con trauma hepático cerrado AAST grado III bajo manejo no operatorio constituye una indicación absoluta de conversión a cirugía?",
                    [
                        "Elevación transitoria de transaminasas hepáticas al doble del valor basal en el día 2",
                        "Aparición de dolor abdominal difuso con rebote, rigidez parietal y deterioro hemodinámico",
                        "Persistencia de líquido libre escaso en la pelvis en ultrasonido de control sin caída de Hb",
                        "Fiebre aislada de 37.9 °C a las 36 horas de una angioembolización selectiva",
                    ],
                    1,
                    "La peritonitis generalizada y el deterioro hemodinámico representan falla franca del MNO (o lesión de víscera hueca inadvertida) y exigen laparotomía inmediata.",
                ),
                preg(
                    "Un motociclista estable presenta hematuria macroscópica tras golpe en flanco derecho. La TC en fase venosa muestra laceración renal profunda de 2.5 cm que alcanza el seno renal con líquido perirrenal. ¿Qué estudio complementario confirma una lesión AAST grado IV del sistema colector?",
                    [
                        "Fase excretora tardía de la TC contrastada (5–10 minutos) para identificar extravasación urinaria",
                        "Radiografía simple de abdomen en decúbito dorsal",
                        "Ultrasonido abdominal simple sin Doppler ni contraste",
                        "Endoscopía digestiva alta de urgencia",
                    ],
                    0,
                    "La fase excretora tardía en TC es indispensable para documentar extravasación de orina desde cálices o pelvis renal (AAST grado IV) y guiar posible colocación de catéter doble J.",
                ),
                preg(
                    "Durante una laparotomía por perforación yeyunal traumática en un paciente estable, adviertes un hematoma retroperitoneal derecho (zona II perirrenal) contenido, no expansivo y no pulsátil; la TC preoperatoria mostró laceración renal grado III sin fuga urinaria ni lesión pedicular. ¿Cuál es la conducta correcta?",
                    [
                        "Abrir de rutina la fascia de Gerota para suturar el parénquima renal bajo visión directa",
                        "Realizar nefrectomía derecha profiláctica para prevenir hipertensión tardía",
                        "Respetar el hematoma perirrenal sin explorarlo para conservar el efecto de taponamiento",
                        "Empaquetar dentro de la cápsula renal con compresas quirúrgicas",
                    ],
                    2,
                    "Un hematoma zona II perirrenal cerrado, estable y no expansivo no debe abrirse porque romper la fascia de Gerota precipita sangrado incontrolable y nefrectomía innecesaria.",
                ),
                preg(
                    "Un paciente politraumatizado con choque hemorrágico persistente (PA 74/42 mmHg, T 34.8 °C) entra a laparotomía y presenta bazo AAST grado V con sangrado hiliar profuso. ¿Qué procedimiento es el indicado?",
                    [
                        "Esplenorrafia con suturas reabsorbibles y aplicación de malla hemostática durante 60 minutos",
                        "Movilización medial rápida desde el ligamento esplenorrenal y esplenectomía total preservando la cola del páncreas",
                        "Cerrar el abdomen sin tocar el bazo y trasladarlo a radiología intervencionista",
                        "Ligadura exclusiva de la vena porta para disminuir la congestión esplénica",
                    ],
                    1,
                    "En inestabilidad hemodinámica con bazo estallado o avulsión hiliar (grado V), la esplenectomía expedita salva la vida; los intentos de preservación están contraindicados.",
                ),
                preg(
                    "Un paciente de 45 años en día 10 de manejo no operatorio por trauma hepático grado IV presenta dolor en hipocondrio derecho, ictericia súbita y melena (tríada de Quincke). ¿Cuál es el diagnóstico más probable y el tratamiento inicial de elección?",
                    [
                        "Colecistitis alitiásica; colecistectomía laparoscópica inmediata",
                        "Hemobilia por pseudoaneurisma de arteria hepática; angiografía con embolización arterial selectiva",
                        "Úlcera duodenal perforada; parche de Graham urgente",
                        "Trombosis de vena porta; anticoagulación oral sin estudios de imagen",
                    ],
                    1,
                    "La tríada de Quincke tras trauma hepático orienta a hemobilia secundaria a fístula arterio-biliar o pseudoaneurisma; la angioembolización selectiva es el tratamiento de primera línea.",
                ),
                preg(
                    "¿Cuál es la conducta recomendada respecto a la profilaxis de sepsis fulminante posesplenectomía (OPSI) en un adulto operado de esplenectomía de urgencia por trauma?",
                    [
                        "No se requiere vacunación en adultos mayores de 18 años por inmunidad adquirida previa",
                        "Administrar vacunas contra S. pneumoniae, N. meningitidis y H. influenzae tipo b idealmente a los 14 días posoperatorios (o antes del alta si peligra seguimiento)",
                        "Aplicar únicamente vacuna contra influenza estacional a los 6 meses",
                        "Administrar antibióticos carbapenémicos intravenosos de forma profiláctica durante un año",
                    ],
                    1,
                    "Vacunar alrededor del día 14 posoperatorio mejora la respuesta de anticuerpos frente a los gérmenes encapsulados responsables de OPSI; si existe riesgo de pérdida de seguimiento, vacunar antes del egreso.",
                ),
            ],
            "caso": {
                "titulo": "Trauma cerrado de órgano sólido: del MNO con embolización al quirófano",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 33 años atropellado hace 45 minutos. Ingresa con PA 120/76 mmHg, FC 94 lpm, Glasgow 15 y dolor leve en hipocondrio izquierdo sin rebote. El eFAST muestra líquido escaso en espacio esplenorrenal. ¿Cuál es el siguiente paso correcto?",
                        "opciones": [
                            {"t": "Laparotomía exploradora inmediata únicamente por el eFAST positivo", "ok": False, "ir": "n1", "fb": "Incorrecto: en el trauma cerrado hemodinámicamente estable sin peritonitis, un eFAST positivo indica TC contrastada, no cirugía automática."},
                            {"t": "TC abdominopélvica contrastada multifase para graduar la lesión AAST, buscar lesiones vasculares y descartar daño de víscera hueca", "ok": True, "ir": "n2", "fb": "Correcto: la TC contrastada en el paciente estable define el grado AAST/WSES y guía el MNO o la angioembolización."},
                            {"t": "Dar de alta con analgésicos orales y ultrasonido ambulatorio en 72 horas", "ok": False, "ir": "n1", "fb": "Peligroso: el eFAST positivo en trauma cerrado obliga a estadificación completa y vigilancia hospitalaria."},
                        ],
                    },
                    "n2": {
                        "texto": "La TC muestra laceración esplénica AAST grado IV con foco de extravasación arterial activa ('blush'), hemoperitoneo moderado y sin neumoperitoneo ni daño intestinal. El paciente sigue estable (PA 116/72 mmHg, FC 96 lpm). ¿Qué conducta eliges?",
                        "opciones": [
                            {"t": "Observación pasiva en piso convencional sin radiología intervencionista", "ok": False, "ir": "n2", "fb": "Alto riesgo de falla del MNO: el blush arterial activo exige embolización para prevenir ruptura y choque."},
                            {"t": "Activar angioembolización esplénica urgente (proximal o selectiva) manteniendo vigilancia estricta en UCI y quirófano disponible", "ok": True, "ir": "n3", "fb": "Excelente decisión WSES III: la angioembolización en paciente estable controla el blush y preserva el bazo en la gran mayoría de los casos."},
                            {"t": "Administrar estreptocinasa para disolver el hematoma periesplénico", "ok": False, "ir": "n2", "fb": "Contraindicado absolutamente: los fibrinolíticos causarían exanguinación fatal."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de iniciar la angiografía el paciente deteriora bruscamente: PA 78/46 mmHg, FC 134 lpm, diaforesis y distensión abdominal creciente pese a 2 unidades de sangre balanceada. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {"t": "Insistir en completar la angiografía aunque persista hipotenso con choque activo", "ok": False, "ir": "n3", "fb": "Error grave: la inestabilidad hemodinámica convierte el caso en WSES IV y obliga a suspender MNO/angiografía para ir a quirófano."},
                            {"t": "Convertir de inmediato a laparotomía exploradora para esplenectomía rápida, control de hemostasia y planificar vacunación contra bacterias encapsuladas (OPSI)", "ok": True, "ir": "fin", "fb": "Conducta impecable: reconociste la falla del MNO a tiempo, resolviste la hemorragia en quirófano y completaste la prevención posoperatoria de OPSI."},
                            {"t": "Repetir la TC abdominopélvica para confirmar si aumentó el hemoperitoneo", "ok": False, "ir": "n3", "fb": "Jamás se envía a un paciente en choque hemorrágico al tomógrafo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste estadificación AAST/WSES, indicación de angioembolización, reconocimiento de falla del MNO y esplenectomía segura con profilaxis OPSI.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES — Liver Trauma: WSES 2020 Guidelines (Coccolini F et al., World J Emerg Surg)", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7106618/"},
                {"nombre": "WSES — Splenic Trauma: WSES Classification and Guidelines for Adult and Pediatric Patients (Coccolini F et al., World J Emerg Surg)", "anio": 2017, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5568165/"},
                {"nombre": "WSES-AAST — Kidney and Uro-Trauma Guidelines (Coccolini F et al., World J Emerg Surg)", "anio": 2019, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6889429/"},
                {"nombre": "AAST — Organ Injury Scaling 2018 Update: Spleen, Liver, and Kidney (Kozar RA et al., J Trauma Acute Care Surg)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/30462622/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b6-trauma-viscera-duodeno-pancreas",
            "numero": 3,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Trauma de víscera hueca, duodeno y páncreas",
            "subtitulo": "Detección temprana de perforación cerrada, manejo de intestino delgado y colon, trauma duodenal (Kocher y exclusión pilórica) y lesiones pancreáticas según el conducto de Wirsung",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Signo del cinturón y líquido libre en TC, reparación primaria vs. resección intestinal, maniobra de Kocher en duodeno y algoritmo ductal de Wirsung en páncreas",
            "preguntaInicial": "Un pasajero de 26 años tras choque frontal con equimosis transversa abdominal ('signo del cinturón') está hemodinámicamente estable; la TC muestra líquido libre moderado entre asas sin lesión de bazo ni hígado y discreto engrosamiento yeyunal: ¿cómo confirmas a tiempo una lesión de víscera hueca y cómo cambian tus decisiones técnicas si afecta intestino delgado, colon, duodeno o conducto pancreático principal?",
            "resumen": {
                "intro": "A diferencia del trauma de órgano sólido, donde el manejo no operatorio predomina en el paciente estable, las lesiones de víscera hueca, duodeno y páncreas castigan severamente el retraso diagnóstico. Sus manifestaciones iniciales en trauma cerrado suelen ser sutiles o retroperitoneales, y demorar la laparotomía más de 24 horas multiplica la morbimortalidad por peritonitis, fístula pancreatoduodenal y sepsis. El residente R2 debe dominar las claves clínicas y tomográficas tempranas, los criterios actuales para reparación primaria frente a resección en intestino y colon, la exposición duodenal mediante maniobra de Kocher y la estratificación pancreática gobernada por la integridad del conducto de Wirsung.",
                "secciones": [
                    {
                        "titulo": "Diagnóstico temprano en trauma cerrado y papel de la laparoscopía selectiva",
                        "rotulos": [
                            "Signo del cinturón y Chance",
                            "Hallazgos clave en TC abdominal",
                            "Exámenes clínicos seriados",
                            "Laparoscopía en penetrante",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b6-svg-trauma-duodeno-pancreas",
                            "Claves diagnósticas en trauma de víscera hueca y algoritmos terapéuticos para intestino, duodeno y páncreas.",
                        ),
                        "puntos": [
                            "La presencia del signo del cinturón de seguridad (equimosis o abrasión transversal sobre la pared abdominal inferior) multiplica drásticamente la probabilidad de lesión intestinal, desgarro mesentérico y fractura vertebral por flexión-distracción de Chance en la columna lumbar. Ante este hallazgo jamás se da de alta precoz al paciente aunque la exploración inicial parezca benigna.",
                            "En la tomografía contrastada, los hallazgos específicos de perforación —neumoperitoneo extraluminal, extravasación de contraste oral o discontinuidad franca de la pared intestinal— indican laparotomía inmediata. Sin embargo, los signos indirectos son los más frecuentes: líquido libre intraperitoneal moderado en ausencia de lesión de órgano sólido, engrosamiento parietal focal, hematoma o estriación mesentérica y extravasación arterial mesentérica ('blush'), los cuales obligan a intervención o vigilancia quirúrgica intensiva.",
                            "Cuando el paciente permanece estable con hallazgos tomográficos equívocos (por ejemplo, líquido libre escaso sin peritonitis), el protocolo de la Western Trauma Association recomienda exámenes abdominales seriados cada 4–6 horas por el mismo cirujano, vigilancia de leucocitos, lactato y temperatura, y una TC repetida a las 6–8 horas si persiste incertidumbre clínica. Cualquier aparición de defensa abdominal, taquicardia progresiva o empeoramiento tomográfico impone laparotomía antes de las 24 horas.",
                            "En el trauma abdominal penetrante por arma blanca toracoabdominal izquierda o tangencial en paciente hemodinámicamente estable sin peritonitis ni evisceración, la laparoscopía diagnóstica es una herramienta altamente eficaz para descartar violación peritoneal y lesiones diafragmáticas ocultas. Su precisión para explorar todo el intestino delgado y retroperitoneo depende de la experiencia del equipo; ante hallazgo positivo complejo o inestabilidad se convierte sin vacilar a laparotomía.",
                        ],
                    },
                    {
                        "titulo": "Manejo quirúrgico de lesiones de intestino delgado y colon",
                        "rotulos": [
                            "Intestino delgado: cierre/resección",
                            "Colon: reparación primaria <50 %",
                            "Anastomosis en lesiones >50 %",
                            "Cuándo derivar o hacer CCD",
                        ],
                        "puntos": [
                            "En el intestino delgado, el principio rector es preservar longitud funcional evaluando perfusión mesentérica y porcentaje de circunferencia comprometida. Las perforaciones únicas que abarcan menos del 50 % de la circunferencia con bordes viables se desbridan mínimamente y se cierran mediante sutura transversal en uno o dos planos para evitar estenosis; las perforaciones múltiples agrupadas, las lesiones >50 % o los segmentos con avulsión mesentérica en 'asa de cubeta' requieren resección segmentaria y anastomosis primaria.",
                            "La evidencia contemporánea (guías EAST) abandonó la colostomía obligatoria en trauma colónico. Las lesiones no destructivas del colon —que afectan menos del 50 % de la circunferencia, sin desvascularización mesentérica, sin choque sostenido ni retraso diagnóstico excesivo— se tratan de manera segura con desbridamiento local y reparación primaria en uno o dos planos, logrando menor morbilidad que la derivación sistemática.",
                            "Las lesiones colónicas destructivas (>50 % de la circunferencia, laceración masiva o segmento desvascularizado) en pacientes hemodinámicamente estables sin comorbilidad grave ni transfusión masiva se manejan preferentemente con resección del segmento afectado y anastomosis primaria (ileocolónica o colocolónica) en un solo tiempo, sin diferencia significativa de fugas entre colon derecho e izquierdo cuando la técnica y perfusión son óptimas.",
                            "La derivación con ostomía (procedimiento de Hartmann o ileostomía de protección) o la estrategia de cirugía de control de daños (resección rápida con cabos engrapados en discontinuidad y reconstrucción en Fase III) se reservan para escenarios de alto riesgo: choque hemorrágico persistente, requerimiento de transfusión masiva (>6 U de CE), coagulopatía, contaminación fecal masiva con retraso prolongado, edema intestinal severo o lesiones rectales extraperitoneales complejas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hombre de 30 años estable sufre herida por arma blanca abdominal hace 3 horas. En la laparotomía hallas una perforación única en colon descendente que afecta el 30 % de la circunferencia, mínima contaminación local, buena perfusión y sin otras lesiones. ¿Realizas reparación primaria o colostomía de Hartmann?",
                            "respuesta": "Reparación primaria tras desbridar suavemente los bordes y lavar la cavidad. Cumple todos los criterios de lesión colónica no destructiva (<50 % circunferencia, sin choque, sin retraso prolongado ni desvascularización), donde la colostomía rutinaria añade morbilidad sin reducir fugas.",
                        },
                    },
                    {
                        "titulo": "Trauma duodenal (AAST I–V): exposición completa y técnicas de reparación",
                        "rotulos": [
                            "Sospecha y maniobra de Kocher",
                            "Hematoma intramural (AAST I–II)",
                            "Laceración simple y duodenorrafia",
                            "Lesiones complejas (AAST III–V)",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Exposición sistemática del retroperitoneo duodenal mediante maniobra de Kocher y Cattell-Braasch para reparación segura.",
                        ),
                        "puntos": [
                            "El duodeno es mayoritariamente retroperitoneal y sus perforaciones pueden cursar inicialmente sin peritonitis franca; aire retroperitoneal perirrenal derecho, líquido alrededor de la cabeza pancreática o tinción biliar/crepitación en el mesocolon transverso durante laparotomía obligan a inspeccionar los cuatro segmentos duodenales. La maniobra de Kocher completa expone D1 y D2, mientras que la rotación visceral medial derecha (Cattell-Braasch) y la movilización del ligamento de Treitz permiten revisar íntegramente D3 y D4.",
                            "Los hematomas intramurales duodenales aislados (AAST grado I o II sin perforación) suelen ocurrir por compresión contra la columna en accidentes de bicicleta o manubrio y producen obstrucción gástrica alta en 24–72 horas. En pacientes estables sin extravasación en TC/tránsito hidrosoluble el tratamiento de elección es conservador: descompresión con sonda nasogástrica y nutrición parenteral total durante 10 a 14 días; si la obstrucción no resuelve tras dos semanas se considera drenaje laparoscópico o abierto del hematoma.",
                            "Entre 75 y 85 % de las laceraciones duodenales (AAST grado II y muchas grado III <50 % sin daño ampular) pueden tratarse mediante desbridamiento conservador y reparación primaria transversal sin tensión (duodenorrafia), reforzada opcionalmente con parche de epiplón y drenaje cerrado cercano. La prioridad técnica es evitar estenosis luminal y no violar la ampolla de Vater al suturar D2.",
                            "En lesiones duodenales complejas (AAST grado III >50–75 % con gran pérdida parietal, retraso >24 h o lesión combinada pancreática AAST IV–V sin disrupción ampular irreparable) se emplean técnicas de protección como la exclusión pilórica (cierre temporal del píloro por gastrotomía con sutura absorbible + gastroyeyunoanastomosis), el parche seroso de yeyuno o la descompresión con triple ostomía (gastrostomía, duodenostomía retrógrada y yeyunostomía de alimentación). La pancreatoduodenectomía (Whipple) se reserva únicamente para destrucción masiva combinada con desvascularización duodeno-pancreática o avulsión ampular irreparable, habitualmente en dos tiempos bajo CCD.",
                        ],
                    },
                    {
                        "titulo": "Trauma pancreático (AAST I–V): el conducto de Wirsung como eje decisional",
                        "rotulos": [
                            "Integridad del Wirsung",
                            "Grados I–II: drenaje sin sutura",
                            "Grado III: pancreatectomía distal",
                            "Grados IV–V: CCD y drenaje",
                        ],
                        "puntos": [
                            "En el trauma pancreático, la morbilidad (fístula pancreática, seudoquiste, absceso y hemorragia erosiva) depende directamente de un factor anatómico determinante: la integridad del conducto pancreático principal (conducto de Wirsung). Dado que la amilasa y lipasa iniciales pueden ser normales en las primeras horas, su elevación persistente y la TC contrastada de alta resolución deben complementarse en el paciente estable con colangiopancreatografía por resonancia magnética (CPRM) o CPRE diagnóstica/terapéutica para definir si existe disrupción ductal.",
                            "Las lesiones pancreáticas AAST grados I y II (contusión menor o laceración superficial/parenquimatosa sin compromiso del conducto principal) diagnosticadas por imagen en pacientes estables se manejan de manera no operatoria. Si se descubren durante una laparotomía por otras lesiones, la conducta recomendada es hemostasia cuidadosa y colocación de drenajes cerrados de succión (tipo Jackson-Pratt) evitando suturar profundamente el parénquima o el conducto, lo cual incrementa seudoquistes y fístulas.",
                            "El trauma pancreático AAST grado III corresponde a transección distal o lesión parenquimatosa con rotura del conducto de Wirsung a la izquierda de los vasos mesentéricos superiores (cuerpo o cola). El tratamiento quirúrgico definitivo estándar es la pancreatectomía distal (con preservación esplénica solo si el paciente está completamente estable, o en bloque con esplenectomía si existe inestabilidad), cerrando el muñón pancreático con grapadora lineal o sutura reforzada y dejando drenaje cerrado aspirativo.",
                            "Las lesiones AAST grado IV (transección proximal a la derecha de los vasos mesentéricos superiores afectando cabeza o ampolla) y grado V (disrupción masiva de la cabeza pancreática) conllevan altísima mortalidad. En agudo se evita la cirugía resectiva mayor innecesaria: se realiza control de hemorragia, drenaje cerrado amplio y cirugía de control de daños cuando hay inestabilidad, derivando el manejo definitivo (CPRE con prótesis transpapilar, drenaje de colecciones o pancreatoduodenectomía diferida solo si es irreconstruible) a equipos con experiencia hepatopancreatobiliar.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparotomía en un paciente estable de 24 años golpeado por un volante en epigastrio encuentras una transección completa del cuerpo pancreático a la izquierda de la vena mesentérica superior con fuga clara de líquido pancreático por el conducto de Wirsung (AAST grado III). ¿Qué procedimiento realizas?",
                            "respuesta": "Pancreatectomía distal (con preservación esplénica si la anatomía y estabilidad lo permiten, o esplenopancreatectomía distal si es técnicamente más segura y rápida), cierre seguro del muñón proximal y drenaje cerrado de succión.",
                        },
                    },
                    {
                        "titulo": "Complicaciones pancreatoduodenales y manejo escalonado posoperatorio",
                        "rotulos": [
                            "Fístula pancreática posoperatoria",
                            "Fuga duodenal y control de gasto",
                            "Hemorragia tardía por erosión",
                            "Soporte nutricional distal",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "Relaciones anatómicas pancreatoduodenales, conducto de Wirsung y complicaciones peripancreáticas tras trauma abdominal.",
                        ),
                        "puntos": [
                            "La fístula pancreática es la complicación más común tras trauma pancreático (15–35 %). Se diagnostica cuando el líquido del drenaje presenta concentración de amilasa mayor a tres veces el límite superior normal sérico a partir del tercer día posoperatorio. La mayoría de las fístulas bien drenadas sin sepsis cierran espontáneamente con drenaje adecuado, soporte nutricional y, en lesiones ductales proximales seleccionadas, esfinterotomía con prótesis pancreática endoscópica por CPRE.",
                            "La dehiscencia de una reparación duodenal genera fístulas laterales de alto gasto ricas en bilis y enzimas proteolíticas que erosionan rápidamente la piel y provocan deshidratación, hipopotasemia y acidosis metabólica. Su manejo sigue la disciplina del control de sepsis: drenaje percutáneo guiado de colecciones, protección cutánea especializada, reposición precisa de líquidos y electrolitos, inhibidores de bomba de protones y evitar reoperaciones tempranas hostiles salvo peritonitis no contenida.",
                            "Las secreciones pancreáticas no controladas o infectadas pueden erosionar la pared de arterias vecinas (gastroduodenal, esplénica o mesentérica superior) generando pseudoaneurismas y hemorragia centinela grave a través de los drenajes entre la primera y tercera semana. Ante cualquier sangrado por un drenaje peripancreático debe realizarse angio-TC urgente y embolización transcatéter inmediata antes de un colapso catastrófico.",
                            "Asegurar acceso nutricional distal al sitio lesionado resulta fundamental en lesiones duodenales y pancreáticas grados III a V: colocar una sonda nasoyeyunal intraoperatoria o una yeyunostomía de alimentación permite iniciar nutrición enteral temprana sin estimular la secreción ácida duodenal ni depender prolongadamente de nutrición parenteral total, reduciendo infecciones sépticas y mejorando la cicatrización visceral.",
                        ],
                    },
                    {
                        "titulo": "Lesiones rectales traumáticas y principios de control infeccioso",
                        "rotulos": [
                            "Recto intra vs. extraperitoneal",
                            "Criterios de derivación rectal",
                            "Antibioticoterapia acotada 24 h",
                            "Revisión sistemática en cierre",
                        ],
                        "puntos": [
                            "La distinción anatómica entre trauma rectal intraperitoneal y extraperitoneal gobierna la conducta quirúrgica. Las perforaciones del recto intraperitoneal (tercio superior anterior y lateral) se manejan con los mismos principios que el colon: reparación primaria o resección con anastomosis primaria en pacientes estables sin destrucción masiva, reservando la derivación para inestabilidad o contaminación grave.",
                            "Las lesiones del recto extraperitoneal (dos tercios inferiores) requieren proctoscopía rígida para confirmar ubicación y extensión ante sangre en el tacto rectal o fractura pélvica abierta. Según las guías EAST actualizadas, las lesiones extraperitoneales no destructivas accesibles pueden repararse si son visibles, mientras que las inaccesibles o destructivas se manejan primariamente mediante colostomía derivativa proximal en asa sin necesidad rutinaria de drenaje presacro ni lavado rectal distal sistemático.",
                            "En el trauma penetrante o cerrado de víscera hueca intervenido oportunamente sin peritonitis establecida ni sepsis residual, la profilaxis antibiótica de amplio espectro (cobertura aerobia gramnegativa y anaerobia) debe limitarse a 24 horas posteriores al control quirúrgico. Prolongar antibióticos sin evidencia de infección activa no reduce los abscesos intraabdominales y promueve resistencia bacteriana y colitis por Clostridioides difficile.",
                            "Antes de cerrar cualquier laparotomía por trauma de víscera hueca es indispensable completar una revisión metodológica de todo el tubo digestivo desde el ligamento de Treitz hasta la válvula ileocecal por ambas caras, inspeccionar la transcavidad de los epiplones (cara posterior gástrica y páncreas) y evaluar ambos hemidiafragmas; una perforación retroperitoneal o mesentérica olvidada es la causa prevenible más frecuente de sepsis mortal posoperatoria.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Algoritmo terapéutico del trauma duodenal y pancreático por grado AAST",
                    "columnas": ["Órgano y grado AAST", "Hallazgo anatómico clave", "Conducta quirúrgica o conservadora", "Punto técnico esencial"],
                    "filas": [
                        ["Duodeno I–II (hematoma)", "Hematoma intramural sin perforación", "Manejo conservador: SNG + NPT 10–14 días", "Descartar perforación oculta; evacuar solo si obstrucción >14 d"],
                        ["Duodeno II–III simple", "Laceración <50 % sin lesión ampular", "Duodenorrafia primaria transversal sin tensión", "Maniobra de Kocher + Cattell-Braasch completa para D1–D4"],
                        ["Duodeno III–V complejo", "Pérdida >50–75 % o daño pancreatoduodenal", "Exclusión pilórica, parche seroso o triple ostomía", "Whipple en 2 tiempos solo si destrucción ampular irreparable"],
                        ["Páncreas I–II", "Contusión/laceración con Wirsung intacto", "MNO o drenaje cerrado aspirativo (JP)", "Nunca suturar profundamente parénquima ni conducto intacto"],
                        ["Páncreas III", "Rotura de Wirsung distal (izquierda VMS)", "Pancreatectomía distal + cierre muñón + drenaje", "Preservar bazo solo si paciente completamente estable"],
                        ["Páncreas IV–V", "Rotura de Wirsung proximal / cabeza masiva", "Drenaje amplio, CCD y referencia especializada", "Evaluar CPRE con prótesis; evitar Whipple en choque"],
                    ],
                },
                "banderas_rojas": [
                    "Dar de alta temprana a un paciente con signo del cinturón de seguridad o líquido libre en TC sin lesión de órgano sólido.",
                    "Omitir la maniobra de Kocher y Cattell-Braasch al encontrar bilis, crepitación o hematoma periduodenal en laparotomía.",
                    "Suturar de forma hermética y profunda el parénquima pancreático sobre una laceración grado I–II o sin evaluar el conducto de Wirsung.",
                    "Intentar una pancreatoduodenectomía de urgencia en un solo tiempo en un paciente inestable con trauma pancreático grado IV–V.",
                    "Ignorar un sangrado centinela por un drenaje peripancreático en lugar de solicitar angio-TC y embolización de pseudoaneurisma.",
                ],
                "perlas": [
                    "Líquido libre intraperitoneal en TC sin lesión de hígado, bazo ni riñón es lesión de víscera hueca o mesenterio hasta demostrar lo contrario.",
                    "En trauma colónico <50 % de la circunferencia sin choque ni retraso prolongado, la reparación primaria supera a la colostomía en morbilidad.",
                    "Los hematomas intramurales duodenales aislados se tratan de entrada de manera conservadora con SNG y NPT durante 10 a 14 días.",
                    "En trauma pancreático toda la toma de decisiones gira en torno a una sola pregunta anatómica: ¿está íntegro o roto el conducto de Wirsung?",
                    "En lesión pancreática grado III (distal a la izquierda de vasos mesentéricos superiores), la pancreatectomía distal resuelve definitivamente la fuga ductal.",
                    "En lesiones de víscera hueca reparadas oportunamente sin sepsis residual, los antibióticos perioperatorios se suspenden a las 24 horas.",
                ],
            },
            "guion": {
                "entrada": "En esta tercera clase del Bloque 6 abordamos uno de los retos diagnósticos más exigentes para el cirujano R2: el trauma de víscera hueca, duodeno y páncreas, donde identificar a tiempo una perforación o rotura ductal define la supervivencia.",
                "puentes": [
                    "Empecemos reconociendo las señales clínicas y tomográficas precoces en trauma cerrado y cuándo usar la laparoscopía diagnóstica.",
                    "Revisemos las reglas contemporáneas para decidir entre reparación primaria, resección con anastomosis o derivación en intestino delgado y colon.",
                    "Ahora exploremos el retroperitoneo duodenal: maniobra de Kocher completa, manejo del hematoma intramural y opciones para lesiones complejas.",
                    "Pasemos al páncreas y comprendamos por qué la integridad del conducto de Wirsung divide completamente el manejo de los grados I–II, III y IV–V.",
                    "Veamos cómo diagnosticar y tratar precozmente fístulas pancreáticas, fugas duodenales y hemorragias erosivas posoperatorias.",
                    "Concluyamos integrando las reglas actuales del trauma rectal intra y extraperitoneal junto con el uso racional de antibióticos por 24 horas.",
                ],
                "cierre": "Recuerda dos principios inquebrantables: busca activamente perforaciones ante líquido libre sin daño de órgano sólido y define siempre el estado del conducto de Wirsung en cualquier lesión pancreática.",
            },
            "tarjetas": [
                card("¿Qué tríada lesional debe sospecharse obligatoriamente ante el signo del cinturón de seguridad tras choque vehicular?", "Lesión de víscera hueca (perforación intestinal), desgarro o avulsión mesentérica y fractura lumbar por flexión-distracción de Chance."),
                card("En un paciente estable con trauma abdominal cerrado, ¿qué significa encontrar líquido libre moderado en TC sin lesión de órgano sólido?", "Es el signo tomográfico indirecto más importante de lesión de víscera hueca o mesentérica hasta demostrar lo contrario; exige vigilancia quirúrgica estrecha, TC repetida o laparotomía."),
                card("¿Qué criterios permiten realizar reparación primaria en lugar de resección o colostomía en una lesión traumática de colon?", "Compromiso <50 % de la circunferencia colónica, buena perfusión sin desvascularización mesentérica, estabilidad hemodinámica y ausencia de retraso prolongado o contaminación masiva."),
                card("¿Cuándo está indicada la derivación intestinal o engrapado en discontinuidad (CCD) frente a anastomosis primaria en trauma colónico destructivo (>50 %)?", "En presencia de choque hemorrágico persistente, requerimiento de transfusión masiva (>6 U CE), coagulopatía, edema severo o contaminación fecal masiva con retraso."),
                card("¿Qué maniobras quirúrgicas permiten inspeccionar por completo las cuatro porciones del duodeno durante una laparotomía por trauma?", "Maniobra de Kocher completa (expone D1 y D2), rotación visceral medial derecha de Cattell-Braasch (expone D3) y movilización del ligamento de Treitz (expone D4)."),
                card("¿Cuál es el manejo de primera línea de un hematoma intramural duodenal aislado (AAST I–II) sin perforación en paciente estable?", "Tratamiento conservador con descompresión mediante sonda nasogástrica y nutrición parenteral total durante 10 a 14 días; solo se evacua si la obstrucción persiste >2 semanas."),
                card("¿En qué consiste la exclusión pilórica utilizada en lesiones duodenales complejas (AAST III–IV)?", "A través de una gastrotomía se cierra temporalmente el píloro con sutura absorbible (o grapadora sin cortar) y se confecciona una gastroyeyunoanastomosis para desviar el flujo gástrico."),
                card("¿Qué estructura anatómica determina principalmente el manejo terapéutico y el pronóstico del trauma pancreático?", "La integridad del conducto pancreático principal (conducto de Wirsung), evaluada mediante TC de alta resolución, CPRM o CPRE."),
                card("¿Cuál es el manejo intraoperatorio adecuado de una lesión pancreática AAST grado I o II sin lesión del conducto de Wirsung?", "Hemostasia cuidadosa y colocación de drenaje cerrado de succión (Jackson-Pratt), evitando suturar profundamente el parénquima o el conducto."),
                card("¿Cuál es el tratamiento quirúrgico estándar del trauma pancreático AAST grado III (rotura ductal a la izquierda de vasos mesentéricos superiores)?", "Pancreatectomía distal (con preservación esplénica solo si está estable o esplenopancreatectomía distal), cierre del muñón pancreático y drenaje cerrado."),
                card("¿Cuál es la conducta recomendada en lesiones pancreáticas proximales AAST grados IV–V en la urgencia quirúrgica?", "Control de hemorragia, drenaje cerrado amplio y cirugía de control de daños con referencia especializada (valorando CPRE con prótesis); evitar Whipple de urgencia en choque."),
                card("¿Cuál es la duración recomendada de antibióticos perioperatorios tras reparar oportunamente una perforación intestinal traumática sin sepsis establecida?", "Máximo 24 horas posteriores al control quirúrgico definitivo; prolongarlos no reduce abscesos y eleva infecciones oportunistas y resistencia."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 27 años tras accidente vehicular presenta equimosis transversal en abdomen inferior ('signo del cinturón'), PA 122/78 mmHg, FC 98 lpm y dolor epigástrico-periumbilical moderado. La TC contrastada no muestra lesión hepática, esplénica ni renal, pero revela líquido libre moderado entre asas y engrosamiento focal de un asa yeyunal. ¿Cuál es la interpretación más apropiada?",
                    [
                        "Hallazgo benigno sin trascendencia; alta hospitalaria con analgésicos orales",
                        "Alta sospecha de lesión de víscera hueca o mesentérica; requiere evaluación quirúrgica estrecha y bajo umbral para laparotomía exploradora oportuna",
                        "Indicación automática de angioembolización mesentérica sin revisión clínica",
                        "Diagnóstico confirmado de pancreatitis crónica agudizada",
                    ],
                    1,
                    "Líquido libre en ausencia de lesión de órgano sólido asociado al signo del cinturón y engrosamiento parietal es altamente predictivo de lesión intestinal o mesentérica.",
                ),
                preg(
                    "Durante una laparotomía por herida por arma de fuego en paciente estable sin transfusión masiva, encuentras una lesión que destruye el 70 % de la circunferencia del colon ascendente con desvascularización de 6 cm y contaminación fecal moderada reciente (2 horas). Según las guías EAST, ¿cuál es el manejo recomendado?",
                    [
                        "Sutura simple transversal sin resecar el tejido desvascularizado",
                        "Resección segmentaria (hemicolectomía derecha limitada) con anastomosis primaria ileocolónica",
                        "Exteriorización obligatoria de ambos cabos en todos los pacientes independientemente de su estabilidad",
                        "Colocar únicamente un drenaje cerrado junto al colon perforado sin repararlo",
                    ],
                    1,
                    "Las lesiones colónicas destructivas (>50 % o desvascularizadas) en pacientes estables sin choque ni comorbilidad severa se manejan de elección con resección y anastomosis primaria.",
                ),
                preg(
                    "Un adolescente de 19 años recibe impacto directo del manubrio de bicicleta en abdomen superior. A las 36 horas inicia vómitos biliosos persistentes sin fiebre ni peritonitis. La TC con contraste muestra un hematoma intramural en D2 que ocluye parcialmente la luz, sin aire libre ni fuga de contraste. ¿Cuál es el tratamiento inicial de elección?",
                    [
                        "Pancreatoduodenectomía de urgencia",
                        "Exclusión pilórica con gastroyeyunoanastomosis inmediata",
                        "Manejo conservador con descompresión nasogástrica y nutrición parenteral total durante 10–14 días",
                        "Administración de trombolíticos sistémicos para reabsorber el hematoma",
                    ],
                    2,
                    "El hematoma intramural duodenal aislado (AAST I–II) sin perforación se resuelve espontáneamente en la mayoría de los casos con SNG y NPT en 10–14 días.",
                ),
                preg(
                    "Durante la exploración abdominal por herida penetrante retroperitoneal derecha observas tinción biliar y enfisema en la raíz del mesocolon transverso. ¿Qué maniobra debes ejecutar de inmediato para descartar lesión duodenal oculta?",
                    [
                        "Maniobra de Pringle exclusiva sobre el hilio hepático",
                        "Maniobra de Kocher completa complementada con Cattell-Braasch y movilización del ángulo de Treitz",
                        "Esplenectomía exploradora para visualizar el retroperitoneo izquierdo",
                        "Cierre rápido sin abrir el retroperitoneo para conservar el taponamiento",
                    ],
                    1,
                    "La presencia de bilis o aire retroperitoneal en el cuadrante superior derecho exige exposición completa de las cuatro porciones duodenales (Kocher + Cattell-Braasch + Treitz).",
                ),
                preg(
                    "Un paciente estable sufre trauma abdominal cerrado por volante. La TC inicial muestra laceración en el cuerpo pancreático a la izquierda de los vasos mesentéricos superiores. ¿Qué estudio es más útil para confirmar en un paciente estable si existe rotura del conducto de Wirsung (AAST grado III) antes de decidir manejo no operatorio vs. quirúrgico?",
                    [
                        "Amilasa sérica aislada a la hora del trauma",
                        "Colangiopancreatografía por resonancia magnética (CPRM) o CPRE",
                        "Radiografía simple de abdomen en bipedestación",
                        "Colonoscopía diagnóstica de urgencia",
                    ],
                    1,
                    "La integridad del conducto de Wirsung define el manejo en trauma pancreático; en el paciente estable la CPRM (no invasiva) o la CPRE (diagnóstica y terapéutica) son los estudios definitivos.",
                ),
                preg(
                    "Durante una laparotomía por lesión esplénica detectas concomitantemente una laceración superficial en la cola del páncreas de 1.5 cm sin lesión del conducto de Wirsung (AAST grado II). ¿Cuál es el manejo pancreático más adecuado?",
                    [
                        "Hemostasia local y colocación de drenaje cerrado de succión sin suturar profundamente el parénquima",
                        "Pancreatectomía total profiláctica para evitar fístula",
                        "Sutura hermética transmural con seda gruesa a través de todo el espesor pancreático",
                        "Pancreatoyeyunoanastomosis en Y de Roux de urgencia",
                    ],
                    0,
                    "Las lesiones pancreáticas AAST grados I–II con Wirsung intacto requieren únicamente hemostasia y drenaje cerrado aspirativo; las suturas parenquimatosas profundas aumentan necrosis y seudoquistes.",
                ),
                preg(
                    "Un paciente de 35 años presenta una lesión pancreática AAST grado III con transección completa distal a la izquierda de la vena mesentérica superior y fuga clara del conducto de Wirsung. ¿Cuál es el procedimiento quirúrgico de elección?",
                    [
                        "Colocar únicamente un tapón de celulosa oxidada y cerrar sin drenajes",
                        "Pancreatectomía distal con cierre del muñón pancreático y drenaje cerrado de succión",
                        "Exclusión pilórica sin intervenir el páncreas",
                        "Derivación biliodigestiva aislada",
                    ],
                    1,
                    "La rotura ductal distal (grado III) tiene alta tasa de fístula refractaria y sepsis si solo se drena; la pancreatectomía distal es el tratamiento quirúrgico definitivo estándar.",
                ),
                preg(
                    "Al día 11 posoperatorio de un trauma pancreatoduodenal complejo drenado, el paciente presenta súbitamente 250 mL de sangre roja rutilante a través del drenaje cerrado peripancreático con taquicardia transitoria de 118 lpm (hemorragia centinela). ¿Cuál es la acción prioritaria?",
                    [
                        "Retirar el drenaje de inmediato para taponar el trayecto",
                        "Solicitar angio-TC urgente y activar radiología intervencionista para embolizar un posible pseudoaneurisma por erosión enzimática",
                        "Administrar únicamente vitamina K oral y observar por 24 horas",
                        "Aumentar la nutrición parenteral sin realizar estudios de imagen",
                    ],
                    1,
                    "La hemorragia centinela por un drenaje peripancreático anuncia ruptura inminente de un pseudoaneurisma arterial erosivo (gastroduodenal o esplénica); la angio-TC y embolización urgentes salvan la vida.",
                ),
            ],
            "caso": {
                "titulo": "Trauma cerrado epigástrico: lesión duodenal y pancreática oculta",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a un conductor de 25 años que impactó el epigastrio contra el volante. Está estable (PA 118/74 mmHg, FC 96 lpm), presenta equimosis en cinturón y dolor epigástrico moderado. La TC contrastada muestra líquido libre periduodenal, pequeñas burbujas de aire retroperitoneal junto a D2 y laceración del cuerpo pancreático a la izquierda de la VMS. ¿Cuál es tu conducta?",
                        "opciones": [
                            {"t": "Manejo no operatorio expectante por estar hemodinámicamente estable", "ok": False, "ir": "n1", "fb": "Error grave: el aire retroperitoneal periduodenal traduce perforación duodenal y obliga a intervención quirúrgica temprana antes de las 24 horas."},
                            {"t": "Indicar laparotomía exploradora temprana para exponer completamente duodeno y páncreas", "ok": True, "ir": "n2", "fb": "Correcto: el neumoretroperitoneo periduodenal es una indicación formal de laparotomía inmediata para evitar peritonitis biliar y sepsis."},
                            {"t": "Esperar 48 horas a que se eleve la amilasa sérica para confirmar lesión pancreática", "ok": False, "ir": "n1", "fb": "Retrasar una perforación duodenal más de 24 horas multiplica drásticamente las fístulas y la mortalidad."},
                        ],
                    },
                    "n2": {
                        "texto": "En la laparotomía realizas maniobra de Kocher completa y Cattell-Braasch, encontrando una laceración transversal limpia de D2 de 2 cm (<40 % de la circunferencia, lejos de la ampolla de Vater) sin necrosis ni retraso. ¿Cómo reparas la lesión duodenal?",
                        "opciones": [
                            {"t": "Pancreatoduodenectomía (Whipple) inmediata en un solo tiempo", "ok": False, "ir": "n2", "fb": "Excesivo y peligroso: una lesión duodenal simple <50 % sin daño ampular no requiere Whipple."},
                            {"t": "Desbridamiento mínimo de bordes y duodenorrafia primaria transversal sin tensión con refuerzo de epiplón y drenaje cercano", "ok": True, "ir": "n3", "fb": "Excelente técnica: 75–85 % de las lesiones duodenales simples se resuelven óptimamente con cierre primario transversal libre de tensión."},
                            {"t": "Dejar la perforación abierta y colocar únicamente una sonda nasogástrica", "ok": False, "ir": "n2", "fb": "Generaría una fístula duodenal no controlada con peritonitis química severa."},
                        ],
                    },
                    "n3": {
                        "texto": "Al abrir la transcavidad de los epiplones confirmas transección completa del cuerpo pancreático a la izquierda de la vena mesentérica superior con rotura evidente del conducto de Wirsung (AAST grado III); el paciente sigue estable. ¿Qué realizas para el páncreas y el soporte nutricional?",
                        "opciones": [
                            {"t": "Suturar directamente los dos extremos del conducto de Wirsung roto con nylon 3-0", "ok": False, "ir": "n3", "fb": "La sutura ductal directa fracasa sistemáticamente provocando estenosis, pancreatitis y fístula de alto gasto."},
                            {"t": "Pancreatectomía distal con cierre seguro del muñón pancreático, drenaje cerrado aspirativo y colocación de sonda nasoyeyunal distal para nutrición enteral temprana", "ok": True, "ir": "fin", "fb": "Resolución quirúrgica impecable: trataste la lesión ductal grado III según guías WSES-AAST/EAST y aseguraste acceso nutricional distal."},
                            {"t": "Cerrar sin drenajes ni resección y solicitar CPRE dentro de dos semanas", "ok": False, "ir": "n3", "fb": "Dejar una transección distal sin resección ni drenaje precipita absceso, seudoquiste y hemorragia erosiva."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con maestría. Combinaste detección precoz de aire retroperitoneal, maniobra de Kocher con duodenorrafia primaria y pancreatectomía distal por lesión AAST grado III de Wirsung.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES-AAST — Duodeno-Pancreatic and Extrahepatic Biliary Tree Trauma Guidelines (Coccolini F et al., World J Emerg Surg)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31867050/"},
                {"nombre": "EAST — Management of Adult Pancreatic Injuries: Practice Management Guideline (Ho VP et al., J Trauma Acute Care Surg)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27787438/"},
                {"nombre": "EAST — Management of Penetrating Intraperitoneal Colon Injuries: Practice Management Guideline (Cullinane DC et al., J Trauma Acute Care Surg)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30793035/"},
                {"nombre": "WTA — Evaluation and Management of Bowel and Mesenteric Injuries After Blunt Trauma (Weinberg JA et al., J Trauma Acute Care Surg)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34162796/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b6-trauma-cervical-toracico",
            "numero": 4,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Trauma cervical y torácico intermedio",
            "subtitulo": "Zonas cervicales I–III y enfoque no-zone, criterios de toracotomía en hemotórax masivo, ventana pericárdica, lesión traqueobronquial y toracotomía de reanimación",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Zonas cervicales I–III y signos duros vs. blandos, criterios de toracotomía por hemotórax masivo, ventana pericárdica y toracotomía anterolateral izquierda EDT",
            "preguntaInicial": "Un paciente de 32 años con herida penetrante por arma blanca en la región anterior izquierda del cuello (zona II) arriba con hematoma cervical en rápida expansión y estridor inspiratorio progresivo: ¿cómo aplicas el enfoque 'no-zone' frente a un paciente estable con signos blandos y qué decisiones quirúrgicas gobiernan el hemotórax masivo, la ventana pericárdica y la toracotomía de reanimación?",
            "resumen": {
                "intro": "El cuello y el tórax concentran en un espacio anatómico reducido estructuras vasculares mayores, la vía aérea central, el esófago y el corazón, por lo que una mala secuencia diagnóstica puede resultar fatal en minutos. En el trauma cervical penetrante, el paradigma moderno 'no-zone' ha sustituido la exploración obligatoria de la zona II por una estratificación clínica precisa entre signos duros y blandos guiada por angio-TC multidetector. En el trauma torácico intermedio, el cirujano R2 debe reconocer exactamente cuándo pasar de una sonda pleural a una toracotomía urgente, cuándo realizar una ventana pericárdica, cómo detectar una lesión traqueobronquial y cómo ejecutar una toracotomía anterolateral izquierda de reanimación.",
                "secciones": [
                    {
                        "titulo": "Trauma cervical penetrante: zonas anatómicas I–III y paradigma 'no-zone'",
                        "rotulos": [
                            "Anatomía de zonas I, II y III",
                            "Violación del músculo platisma",
                            "Signos duros = quirófano directo",
                            "Signos blandos y angio-TC eje",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b6-svg-trauma-cervical-toracico",
                            "Algoritmo 'no-zone' en trauma cervical penetrante y pilares quirúrgicos del trauma torácico intermedio.",
                        ),
                        "puntos": [
                            "El cuello se divide en tres zonas anatómicas: Zona I (clavículas/escotadura esternal hasta cartílago cricoides: vasos subclavios, tronco braquiocefálico, vértices pulmonares, tráquea distal y esófago torácico), Zona II (cricoides hasta ángulo mandibular: carótidas, yugulares internas, laringe, tráquea cervical y faringe/esófago) y Zona III (ángulo mandibular hasta base de cráneo: carótida interna distal y pares craneales altos).",
                            "El umbral de riesgo es la violación del músculo platisma; nunca sondees la herida en urgencias porque desprende coágulos y precipita hemorragia exsanguinante o embolia aérea. Ante sangrado profundo incoercible en zona I o III durante el traslado a quirófano, el taponamiento temporal con balón de sonda Foley inflado dentro del trayecto de la herida permite ganar tiempo vital. Las heridas estrictamente superficiales al platisma solo requieren manejo local.",
                            "El enfoque contemporáneo 'no-zone' (WTA/EAST) abandona la exploración obligatoria por zona y estratifica por clínica. Los signos duros —hemorragia pulsátil activa, hematoma expansivo/pulsátil, soplo o frémito, burbujeo de aire por la herida, estridor o hemoptisis masiva, choque refractario o déficit neurológico focal— exigen vía aérea inmediata y traslado directo a quirófano.",
                            "En pacientes estables sin signos duros (asintomáticos o con signos blandos: hematoma estable, disfagia, odinofagia, disfonía, hemoptisis menor o enfisema subcutáneo), la angio-TC multidetector de cuello es el estudio eje en cualquier zona: descarta lesiones arteriales mayores (~98–100 % sensibilidad) y traza la trayectoria para definir estudios aerodigestivos.",
                        ],
                    },
                    {
                        "titulo": "Estudio aerodigestivo selectivo y abordaje quirúrgico cervical",
                        "rotulos": [
                            "Descartar lesión esofágica",
                            "Laringoscopía y broncoscopía",
                            "Incisión y control vascular",
                            "Reparación carotídea y aérea",
                        ],
                        "puntos": [
                            "Aunque la angio-TC es excelente para vasos y trayecto, puede pasar por alto perforaciones pequeñas del esófago cervical, cuya detección tardía (>12–24 h) provoca mediastinitis fulminante. Si la trayectoria cruza la línea media, pasa adyacente al eje visceral o existen signos blandos (disfagia, enfisema profundo), se combina esofagograma con contraste hidrosoluble (seguido de bario diluido si negativo) y endoscopía digestiva flexible, alcanzando sensibilidad cercana al 100 %.",
                            "Ante sospecha de lesión laringotraqueal en el paciente estable (disfonía, enfisema subcutáneo o herida adyacente a la vía aérea), la nasofibrolaringoscopía y broncoscopía flexible permiten visualizar desgarros mucosos, fracturas cartilaginosas o luxaciones aritenoideas y guían una intubación vigil segura sin crear falsas vías.",
                            "En quirófano, el abordaje estándar de la zona II es la cervicotomía oblicua a lo largo del borde anterior del músculo esternocleidomastoideo (o incisión en collar de Kocher para lesiones bilaterales/transcervicales), obteniendo control vascular proximal y distal antes de abrir el hematoma. Las lesiones de zona I pueden requerir extensión mediante esternotomía media o incisión en puerta de trampa, mientras que las lesiones vasculares de zona III inaccesibles suelen tratarse preferentemente mediante terapia endovascular (stent recubierto o embolización).",
                            "En arterias carótidas comunes o internas lesionadas se privilegia la reparación primaria o injerto autólogo de safena (usando shunt carotídeo si el flujo retrógrado es pobre) salvo coma profundo irreversible con oclusión total; la vena yugular interna unilateral puede ligarse sin secuelas si existe inestabilidad. Las heridas esofágicas se reparan en dos planos con interposición de colgajo muscular (esternocleidomastoideo) y drenaje cerrado para prevenir fístulas traqueoesofágicas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 29 años sufre herida por arma blanca en zona II izquierda violando el platisma. Está estable (PA 124/76 mmHg, FC 88 lpm), sin hemorragia activa ni hematoma expansivo, pero refiere odinofagia y tiene mínimo enfisema subcutáneo. ¿Cuál es la secuencia diagnóstica moderna bajo el enfoque 'no-zone'?",
                            "respuesta": "Evitar cervicotomía exploradora inmediata automática y solicitar angio-TC multidetector de cuello para evaluar vasos y trayectoria; por la presencia de signos blandos aerodigestivos (odinofagia y enfisema), complementar con esofagograma contrastado más endoscopía flexible y broncoscopía/laringoscopía para descartar perforación esofágica o traqueal oculta.",
                        },
                    },
                    {
                        "titulo": "Hemotórax masivo, criterios de toracotomía urgente y ventana pericárdica",
                        "rotulos": [
                            "Definición de hemotórax masivo",
                            "Criterios de toracotomía urgente",
                            "Caja cardiaca y trauma oculto",
                            "Ventana pericárdica diagnóstica",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Evaluación ecográfica pericárdica y pleural a la cabecera (eFAST) en trauma precordial y hemotórax traumático.",
                        ),
                        "puntos": [
                            "El hemotórax masivo (>1,500 mL o >1/3 de la volemia en pleura) cursa con choque hipovolémico, matidez a la percusión, abolición del murmullo vesicular y colapso venoso yugular. Su manejo inicial simultáneo incluye reanimación hemostática balanceada 1:1:1 y colocación de una sonda endopleural gruesa (28–32 Fr) en el triángulo de seguridad conectada a sello de agua, evaluando autotransfusión si está disponible y no hay contaminación digestiva.",
                            "Las indicaciones de toracotomía urgente por sangrado intratorácico son: débito inmediato >=1,500 mL al insertar la sonda pleural, sangrado sostenido >200 mL/hora por 2 a 4 horas, dependencia transfusional para sostener hemodinamia o hemotórax retenido coagulado masivo con compromiso ventilatorio.",
                            "Toda herida penetrante en la 'caja cardiaca' (clavículas a epigastrio, entre líneas medioclaviculares) conlleva alto riesgo de lesión cardiaca aun en pacientes estables. Aunque el eFAST pericárdico es altamente sensible, un hemotórax izquierdo concomitante puede descomprimir el hemopericardio hacia la pleura generando falsos negativos.",
                            "En el paciente estable con herida precordial y eFAST equívoco o hemotórax izquierdo, la ventana pericárdica subxifoidea (o transdiafragmática durante laparotomía por trauma toracoabdominal) es el estándar de oro diagnóstico. Se efectúa bajo anestesia general en quirófano con tórax completamente preparado para esternotomía media: la salida de sangre roja o coágulos frescos obliga a conversión inmediata para cardiorrafia definitiva; si persiste líquido serohemático dudoso se irriga suavemente con salina tibia hasta aclarar.",
                        ],
                    },
                    {
                        "titulo": "Lesión traqueobronquial traumática: sospecha, broncoscopía y abordaje",
                        "rotulos": [
                            "Clínica de fuga aérea masiva",
                            "Confirmación por broncoscopía",
                            "Aseguramiento de vía aérea",
                            "Abordaje torácico según lado",
                        ],
                        "puntos": [
                            "Las lesiones traqueobronquiales ocurren tanto por trauma penetrante como por desaceleración cerrada de alta energía (donde más del 80 % suceden dentro de los 2.5 cm cercanos a la carina, con mayor frecuencia en el bronquio principal derecho). Se manifiestan con neumotórax persistente que no reexpande el pulmón tras colocar una o dos sondas pleurales, fuga aérea masiva continua con burbujeo vigoroso en el sello de agua, enfisema subcutáneo y mediastínico progresivo, disnea severa y hemoptisis.",
                            "En la radiografía de tórax, el signo del 'pulmón caído' (el pulmón colapsado desciende hacia el fondo de la cavidad torácica en lugar de retraerse hacia el hilio) sugiere avulsión completa de un bronquio principal. Sin embargo, el método diagnóstico definitivo es la broncoscopía flexible temprana, que localiza el sitio exacto, mide la extensión del desgarro y evalúa compromiso de la pars membranacea frente a anillos cartilaginosos.",
                            "La prioridad absoluta es asegurar una vía aérea distal a la rotura bajo visión broncoscópica (intubación selectiva al bronquio principal sano o avance del tubo más allá de un desgarro traqueal), evitando intubación a ciegas que puede agrandar la laceración o crear una falsa vía mediastinal. Las lesiones pequeñas (<2 cm, <1/3 de la circunferencia, sin fuga persistente ni lesión esofágica) en pacientes estables pueden manejarse ocasionalmente de forma conservadora con vigilancia broncoscópica.",
                            "La elección del abordaje quirúrgico depende estrictamente de la anatomía broncoscópica: la toracotomía posterolateral derecha en el 4.º–5.º espacio intercostal expone óptimamente la tráquea intratorácica distal, la carina, el bronquio principal derecho y el origen proximal del bronquio principal izquierdo; la toracotomía posterolateral izquierda se reserva exclusivamente para lesiones distales del bronquio principal izquierdo o bronquios lobares izquierdos. La reparación se realiza con sutura absorbible interrumpida reforzada con colgajo pleural, pericárdico o intercostal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un motociclista de 30 años con trauma torácico cerrado grave recibe sonda endopleural derecha por neumotórax grande, pero persiste fuga aérea masiva continua, el pulmón derecho no reexpande en absoluto y el enfisema subcutáneo asciende rápidamente al cuello. ¿Cuál es el diagnóstico más probable, cómo lo confirmas y qué abordaje quirúrgico repararías?",
                            "respuesta": "Sospechar lesión traqueobronquial mayor (probablemente bronquio principal derecho o región carinal). Confirmar mediante broncoscopía flexible temprana asegurando ventilación selectiva al pulmón sano y abordar quirúrgicamente mediante toracotomía posterolateral derecha (4.º–5.º EIC) para reparación primaria con colgajo de refuerzo.",
                        },
                    },
                    {
                        "titulo": "Toracotomía anterolateral izquierda de reanimación (EDT): indicaciones y técnica",
                        "rotulos": [
                            "Indicaciones EAST basadas en SOL",
                            "Incisión en 5.º EIC izquierdo",
                            "Pericardiotomía anterior al frénico",
                            "Control cardiaco y pinza aórtica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Objetivos fisiológicos de la toracotomía de reanimación: descompresión pericárdica, hemostasia cardiaca y perfusión coronaria/cerebral.",
                        ),
                        "puntos": [
                            "La toracotomía de reanimación en urgencias (EDT) sigue indicaciones EAST (Seamon et al.): indicación fuerte en trauma torácico penetrante sin pulso CON signos de vida (supervivencia 15–35 %, mayor en arma blanca cardiaca); condicional en penetrante sin signos de vida (<15 min RCP); fútil (<1–2 %) en trauma cerrado sin signos de vida.",
                            "En decúbito supino con intubación endotraqueal, se incide el 5.º espacio intercostal izquierdo (surco inframamario) desde borde esternal hasta línea axilar posterior, sobre el borde superior de la costilla inferior. El separador Finochietto se coloca con cremallera hacia la axila (lateral) para no bloquear una posible extensión clamshell.",
                            "Se identifica el nervio frénico izquierdo sobre el pericardio y se practica pericardiotomía longitudinal ANTERIOR y paralela al nervio frénico. Se evacúan coágulos, se controla la herida miocárdica digitalmente (o con Foley/grapas) y se sutura con polipropileno 2-0/3-0 con pledgets evitando arterias coronarias.",
                            "Si persiste paro o choque profundo se efectúa masaje cardiaco interno bimanual (evitando perforar ventrículos con los pulgares), desfibrilación interna si hay fibrilación ventricular y pinzamiento aórtico supradiafragmático: se retrae el pulmón izquierdo en sentido anterosuperior, se divide el ligamento pulmonar inferior y se pinza la aorta descendente anterior a la columna (distinguiéndola del esófago anterior ayudado por sonda orogástrica) para redirigir flujo hacia cerebro y coronarias. Si existe lesión derecha o mediastinal mayor, se secciona transversalmente el esternón convirtiendo a toracotomía bilateral en 'clamshell'.",
                        ],
                    },
                    {
                        "titulo": "Lesiones torácicas asociadas y traslado seguro a quirófano definitivo",
                        "rotulos": [
                            "Lesión pulmonar y tractotomía",
                            "Trauma aórtico cerrado (TEVAR)",
                            "Conversión a clamshell o esternotomía",
                            "Control fisiológico post-EDT",
                        ],
                        "puntos": [
                            "Durante una toracotomía urgente por hemotórax masivo de origen parenquimatoso pulmonar, las laceraciones sangrantes periféricas se resuelven mediante resección en cuña con grapadora lineal, mientras que los trayectos transfixiantes profundos se manejan óptimamente mediante tractotomía pulmonar (abriendo el puente parenquimatoso entre dos ramas de grapadora lineal para ligar selectivamente vasos y bronquios sangrantes). La neumonectomía traumática conlleva mortalidad >50–70 % por falla ventricular derecha aguda y solo se realiza como último recurso ante destrucción hiliar irreparable.",
                            "En el trauma torácico cerrado de alta desaceleración con ensanchamiento mediastinal (>8 cm) en paciente estable, la angio-TC descarta lesión aórtica torácica cerrada (generalmente en el istmo aórtico distal a la subclavia izquierda). Su manejo inicial exige control estricto anti-impulso con betabloqueadores IV (esmolol o labetalol, meta FC <80–100 lpm y PAS <100–120 mmHg) seguido de reparación endovascular torácica (TEVAR) para grados II–IV, reservando manejo médico para lesiones intimales mínimas grado I.",
                            "Al recuperar pulso y presión sistólica tras una EDT exitosa en urgencias, el paciente jamás permanece en la sala de choque: se traslada de inmediato a quirófano para completar la hemostasia definitiva, ligar las arterias mamarias internas seccionadas si se realizó extensión en clamshell, irrigar la cavidad pleural, colocar sondas torácicas de drenaje y revertir el diamante letal bajo principios de control de daños.",
                            "El seguimiento posoperatorio inmediato exige radiografía portátil de control, vigilancia estricta del gasto pleural, prevención de neumonía mediante analgesia multimodal (bloqueo paravertebral/serrato o epidural cuando la coagulación lo permite) y monitoreo del pinzamiento aórtico, cuyo tiempo debe ser el menor posible (<30 minutos idealmente) para limitar isquemia medular, renal y mesentérica.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen decisional: trauma cervical penetrante y torácico intermedio",
                    "columnas": ["Escenario clínico", "Hallazgo detonante", "Conducta inmediata", "Detalle técnico crítico"],
                    "filas": [
                        ["Cuello · Signos duros", "Sangrado pulsátil, hematoma expansivo, burbujeo, estridor", "Vía aérea + exploración quirúrgica directa", "No sondear herida; control vascular proximal/distal"],
                        ["Cuello · Signos blandos estable", "Disfagia, enfisema, hematoma estable (cualquier zona)", "Angio-TC cuello + estudio aerodigestivo selectivo", "Enfoque no-zone; esofagograma + endoscopía si trayectoria cercana"],
                        ["Hemotórax masivo", ">=1,500 mL inicial o >200 mL/h x 2–4 h", "Sonda 28–32 Fr + RCD -> toracotomía urgente", "Tractotomía pulmonar evita neumonectomía traumática"],
                        ["Trauma precordial oculto", "Herida en caja cardiaca estable con eFAST dudoso", "Ventana pericárdica subxifoidea/transdiafragmática", "Quirófano listo para esternotomía si ventana positiva"],
                        ["Paro por trauma torácico penetrante", "Sin pulso con signos de vida presenciados", "Toracotomía anterolateral izquierda (5.º EIC)", "Pericardiotomía anterior al frénico + pinza aórtica supradiafragmática"],
                    ],
                },
                "banderas_rojas": [
                    "Explorar o sondear una herida cervical penetrante en la sala de urgencias: puede desprender un coágulo y desencadenar hemorragia fatal o embolia aérea.",
                    "Confiar en un eFAST pericárdico negativo aislado en una herida precordial con hemotórax izquierdo concomitante sin considerar ventana pericárdica.",
                    "Incindir el pericardio posterior al nervio frénico durante una EDT o colocar la cremallera del Finochietto hacia el esternón impidiendo extensión clamshell.",
                    "Ejecutar una toracotomía de reanimación en un paciente con trauma cerrado sin signos de vida prolongados (>10–15 min RCP): procedimiento fútil y de alto riesgo biológico.",
                    "Intentar intubación endotraqueal a ciegas repetida ante sospecha de rotura traqueobronquial con fuga aérea masiva.",
                ],
                "perlas": [
                    "El enfoque 'no-zone' estratifica el trauma cervical penetrante por signos duros vs. blandos, usando angio-TC multidetector como eje en pacientes estables de cualquier zona.",
                    "Una perforación esofágica cervical puede no verse en angio-TC: ante trayectoria cercana o signos blandos combina esofagograma contrastado con endoscopía flexible.",
                    "En hemotórax masivo, tanto el débito inicial >=1,500 mL como el sangrado sostenido >200 mL/h durante 2–4 horas indican toracotomía de urgencia.",
                    "La ventana pericárdica subxifoidea siempre se realiza en quirófano con el tórax preparado y vestido para conversión inmediata a esternotomía media.",
                    "En la toracotomía anterolateral izquierda de reanimación (5.º EIC), la pericardiotomía debe hacerse longitudinal y ANTERIOR al nervio frénico.",
                    "Para lesiones de la tráquea distal, carina o bronquio principal derecho el abordaje quirúrgico de elección es la toracotomía posterolateral derecha.",
                ],
            },
            "guion": {
                "entrada": "En la cuarta sesión del Bloque 6 revisaremos el trauma cervical y torácico intermedio: desde el paradigma moderno 'no-zone' en heridas penetrantes del cuello hasta el hemotórax masivo, la ventana pericárdica, las lesiones traqueobronquiales y la toracotomía de reanimación.",
                "puentes": [
                    "Iniciemos delimitando las tres zonas anatómicas del cuello y comprendiendo cómo el enfoque 'no-zone' separa signos duros de signos blandos.",
                    "Continuemos con la evaluación aerodigestiva selectiva para no pasar por alto una lesión esofágica y las claves del abordaje quirúrgico cervical.",
                    "Pasemos al tórax revisando los criterios estrictos de toracotomía en hemotórax masivo y el valor diagnóstico de la ventana pericárdica en la caja cardiaca.",
                    "Analicemos la sospecha clínica, confirmación broncoscópica y abordaje quirúrgico según el lado en las lesiones traqueobronquiales.",
                    "Detengámonos paso a paso en las indicaciones EAST y la técnica precisa de la toracotomía anterolateral izquierda de reanimación en el quinto espacio intercostal.",
                    "Cerremos integrando la tractotomía pulmonar, el manejo inicial del trauma aórtico cerrado y la estabilización definitiva tras una EDT exitosa.",
                ],
                "cierre": "En cuello y tórax la disciplina algorítmica salva vidas: respeta los signos duros, confirma el eje aerodigestivo cuando la trayectoria amenaza y ejecuta cada paso técnico de la toracotomía con precisión anatómica.",
            },
            "tarjetas": [
                card("¿Cuáles son los límites anatómicos de las zonas cervicales I, II y III en el trauma penetrante de cuello?", "Zona I: clavículas/escotadura esternal a cartílago cricoides; Zona II: cricoides a ángulo mandibular; Zona III: ángulo mandibular a base de cráneo."),
                card("¿Qué estructura anatómica define que una herida penetrante cervical requiere evaluación formal bajo el protocolo 'no-zone'?", "La violación del músculo platisma; nunca debe sondearse la herida en urgencias por riesgo de desprender coágulos o provocar embolia aérea."),
                card("¿Qué signos duros en trauma cervical penetrante obligan a exploración quirúrgica inmediata sin angio-TC previa?", "Hemorragia pulsátil activa, hematoma expansivo o pulsátil, soplo/frémito, burbujeo de aire por la herida, estridor/hemoptisis masiva, choque o déficit neurológico focal."),
                card("En un paciente estable con trauma cervical penetrante (cualquier zona) y signos blandos, ¿cuál es el estudio diagnóstico eje y qué lo complementa si el trayecto es cercano al esófago?", "Angio-TC multidetector de cuello como estudio inicial; si el trayecto amenaza el eje visceral o hay disfagia/enfisema, añadir esofagograma contrastado + endoscopía flexible y broncoscopía."),
                card("¿Por qué las lesiones vasculares penetrantes de la zona III cervical suelen tratarse preferentemente por vía endovascular cuando el paciente lo permite?", "Porque la exposición quirúrgica de la arteria carótida interna distal cercana a la base del cráneo es técnicamente muy difícil y con alto riesgo de lesión de pares craneales."),
                card("¿Cuáles son los dos criterios cuantitativos de gasto pleural que indican toracotomía urgente en un hemotórax masivo?", "Débito hemático inmediato >=1,500 mL al colocar la sonda endopleural o sangrado persistente >200 mL/hora durante 2 a 4 horas continuas (o dependencia transfusional/inestabilidad)."),
                card("¿Por qué un eFAST pericárdico puede dar un falso negativo en una herida penetrante de la caja cardiaca?", "Porque la presencia de un hemotórax izquierdo concomitante permite que la sangre del saco pericárdico se descomprima hacia la cavidad pleural ocultando el hemopericardio."),
                card("¿Cuándo está indicada la ventana pericárdica subxifoidea o transdiafragmática en trauma torácico penetrante?", "En pacientes hemodinámicamente estables con herida en la caja cardiaca y eFAST equívoco o hemotórax izquierdo asociado para descartar lesión cardiaca oculta antes de esternotomía."),
                card("¿Qué signos clínicos y radiográficos hacen sospechar una lesión traqueobronquial mayor tras trauma torácico?", "Fuga aérea masiva persistente con falta de reexpansión pulmonar pese a sonda pleural adecuada, enfisema subcutáneo/mediastínico progresivo, hemoptisis y signo del 'pulmón caído'."),
                card("¿Qué abordaje torácico expone adecuadamente la tráquea intratorácica distal, la carina y el bronquio principal derecho?", "La toracotomía posterolateral derecha en el 4.º–5.º espacio intercostal (la izquierda se reserva para lesión distal del bronquio principal izquierdo)."),
                card("Según las guías EAST, ¿en qué grupo de pacientes tiene su indicación más fuerte la toracotomía de reanimación en urgencias (EDT)?", "En pacientes con trauma torácico penetrante que ingresan sin pulso pero CON signos de vida presenciados (actividad eléctrica, reflejo pupilar, esfuerzo ventilatorio o movimiento)."),
                card("Durante la toracotomía anterolateral izquierda (5.º EIC), ¿en qué relación anatómica con el nervio frénico debe abrirse el pericardio y hacia dónde se orienta la cremallera del separador Finochietto?", "Pericardiotomía longitudinal ANTERIOR y paralela al nervio frénico izquierdo; la cremallera del Finochietto se orienta hacia la axila (lateral) para no bloquear una posible extensión clamshell."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 28 años sufre herida por arma blanca en la región cervical lateral derecha (zona II) que viola el platisma. Llega con hematoma rápidamente expansivo, disfonía intensa, estridor inspiratorio y PA 86/54 mmHg. ¿Cuál es la conducta inmediata más apropiada?",
                    [
                        "Realizar angio-TC de cuello y esofagograma contrastado antes de decidir cirugía",
                        "Sondear suavemente la herida en sala de choque para confirmar si compromete la carótida",
                        "Asegurar de inmediato la vía aérea y trasladar directamente a quirófano para exploración cervical",
                        "Colocar un collarín cervical rígido apretado y observar evolución durante 4 horas",
                    ],
                    2,
                    "El hematoma expansivo con estridor e hipotensión constituyen signos duros claros que contraindican estudios de imagen y exigen vía aérea inmediata más exploración quirúrgica.",
                ),
                preg(
                    "Bajo el enfoque contemporáneo 'no-zone' para trauma cervical penetrante, un paciente hemodinámicamente estable con herida por proyectil en zona II que viola el platisma, sin signos duros y con discreto enfisema subcutáneo debe estudiarse inicialmente con:",
                    [
                        "Cervicotomía exploradora obligatoria inmediata por encontrarse en zona II",
                        "Angio-TC multidetector de cuello, complementada con estudio aerodigestivo dirigido (esofagograma/endoscopía y broncoscopía) según trayectoria",
                        "Ultrasonido Doppler cervical aislado como único estudio definitivo",
                        "Alta domiciliaria tras suturar la piel con antibiótico oral",
                    ],
                    1,
                    "El paradigma 'no-zone' reemplaza la exploración obligatoria de zona II por angio-TC multidetector en el paciente estable, sumando evaluación esofágica/traqueal cuando la trayectoria o signos blandos lo ameritan.",
                ),
                preg(
                    "Un paciente de 39 años con herida por arma blanca en hemitórax izquierdo ingresa con choque hemorrágico. Al colocar sonda endopleural 32 Fr drenan inmediatamente 1,100 mL de sangre; durante las siguientes 3 horas drena 260 mL/hora de forma continua y requiere 4 unidades de concentrados eritrocitarios para mantener PAS en 90 mmHg. ¿Cuál es la conducta indicada?",
                    [
                        "Pinzar la sonda endopleural para generar efecto de taponamiento pleural",
                        "Mantener manejo expectante mientras el drenaje inicial haya sido menor a 1,500 mL",
                        "Indicar toracotomía urgente por sangrado persistente >200 mL/h durante 2–4 horas con dependencia transfusional",
                        "Administrar estreptocinasa intrapleural para evitar hemotórax coagulado",
                    ],
                    2,
                    "Un gasto sostenido >200 mL/h durante 2–4 horas o la inestabilidad/dependencia transfusional son indicaciones formales de toracotomía de urgencia aunque el débito inicial fuese <1,500 mL.",
                ),
                preg(
                    "Un varón de 24 años con herida punzocortante en el 4.º espacio intercostal paraesternal izquierdo ('caja cardiaca') está normotenso (PA 118/76 mmHg, FC 94 lpm). La radiografía muestra hemotórax izquierdo moderado y el eFAST pericárdico resulta técnicamente equívoco. ¿Cuál es el estándar de oro para descartar una lesión cardiaca oculta?",
                    [
                        "Pericardiocentesis diagnóstica a ciegas en la sala de urgencias",
                        "Ventana pericárdica subxifoidea en quirófano con el tórax preparado para esternotomía",
                        "Observación en piso general con electrocardiograma cada 12 horas",
                        "Toracotomía anterolateral de reanimación en el cubículo de urgencias",
                    ],
                    1,
                    "Ante trauma precordial estable con eFAST equívoco o hemotórax izquierdo que puede dar falsos negativos, la ventana pericárdica en quirófano es el método diagnóstico definitivo.",
                ),
                preg(
                    "Un paciente politraumatizado con trauma torácico cerrado presenta neumotórax derecho refractario con fuga aérea masiva continua pese a dos sondas pleurales bien posicionadas y signo radiográfico del 'pulmón caído'. La broncoscopía confirma rotura del bronquio principal derecho a 1.5 cm de la carina. ¿Qué abordaje quirúrgico proporciona la exposición óptima?",
                    [
                        "Toracotomía posterolateral izquierda en el 6.º espacio intercostal",
                        "Laparotomía media xifopúbica con frenotomía",
                        "Toracotomía posterolateral derecha en el 4.º–5.º espacio intercostal",
                        "Incisión supraclavicular izquierda aislada",
                    ],
                    2,
                    "La toracotomía posterolateral derecha (4.º–5.º EIC) ofrece exposición ideal de la tráquea distal, la carina y el bronquio principal derecho.",
                ),
                preg(
                    "De acuerdo con las guías de práctica clínica de la EAST, ¿cuál de los siguientes pacientes constituye una indicación FUERTE para realizar una toracotomía de reanimación en urgencias (EDT)?",
                    [
                        "Trauma torácico penetrante que pierde el pulso en el departamento de urgencias con signos de vida presentes",
                        "Trauma craneoencefálico cerrado aislado sin signos de vida tras 25 minutos de RCP prehospitalaria",
                        "Trauma abdominal cerrado sin pulso ni signos de vida en la escena durante 20 minutos",
                        "Herida penetrante de extremidad inferior con pulso carotídeo fuerte y hemorragia controlada por torniquete",
                    ],
                    0,
                    "La indicación más fuerte y de mayor supervivencia de la EDT es el trauma torácico penetrante que llega sin pulso pero con signos de vida presenciados.",
                ),
                preg(
                    "Durante una toracotomía anterolateral izquierda de reanimación en el 5.º espacio intercostal, encuentras el saco pericárdico tenso y violáceo. ¿Cuál es la maniobra correcta para realizar la pericardiotomía y luego pinzar la aorta descendente?",
                    [
                        "Abrir el pericardio transversalmente detrás del nervio frénico y pinzar la aorta inmediatamente anterior a la tráquea",
                        "Incindir el pericardio longitudinalmente ANTERIOR y paralelo al nervio frénico izquierdo; retraer pulmón, dividir ligamento pulmonar inferior y pinzar la aorta supradiafragmática anterior a la columna",
                        "Puncionar el ventrículo izquierdo con aguja gruesa sin abrir el pericardio",
                        "Colocar una pinza en bloque sobre el hilio pulmonar izquierdo sin liberar el taponamiento",
                    ],
                    1,
                    "Abrir el pericardio longitudinalmente anterior al frénico protege dicho nervio; la aorta descendente se localiza inmediatamente anterior a los cuerpos vertebrales tras dividir el ligamento pulmonar inferior.",
                ),
                preg(
                    "En una toracotomía de urgencia por herida por arma de fuego transfixiante profunda en el lóbulo inferior izquierdo pulmonar que sangra profusamente del trayecto, ¿qué técnica quirúrgica ahorradora de parénquima se prefiere sobre la neumonectomía traumática?",
                    [
                        "Tractotomía pulmonar con grapadora lineal abriendo el trayecto y ligando selectivamente vasos y bronquios sangrantes",
                        "Neumonectomía izquierda inmediata de rutina por ser más rápida y con menor mortalidad",
                        "Sutura superficial únicamente de la pleura visceral dejando cavidad hemorrágica cerrada a presión",
                        "Empaquetamiento del mediastino anterior sin abrir la pleura",
                    ],
                    0,
                    "La tractotomía pulmonar controla el sangrado profundo preservando parénquima y evitando la elevadísima mortalidad (>50–70 %) de la neumonectomía traumática.",
                ),
            ],
            "caso": {
                "titulo": "Trauma penetrante cervicotorácico: del algoritmo 'no-zone' a la toracotomía",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 31 años con dos heridas por arma blanca: una en cuello zona II izquierda que viola el platisma (sin sangrado activo ni hematoma expansivo) y otra en el 4.º espacio intercostal paraesternal izquierdo. Al ingreso tiene PA 112/70 mmHg, FC 102 lpm, murmullo izquierdo disminuido y eFAST pericárdico indeterminado con hemotórax izquierdo moderado. ¿Qué priorizas primero?",
                        "opciones": [
                            {"t": "Sondear la herida cervical en urgencias y enviarlo a esofagograma antes de tratar el tórax", "ok": False, "ir": "n1", "fb": "Doble error: nunca se sondea una herida cervical y la amenaza torácica/precordial tiene prioridad fisiológica inmediata."},
                            {"t": "Colocar sonda endopleural izquierda 32 Fr, iniciar reanimación hemostática balanceada y reevaluar de inmediato gasto pleural y hemodinamia", "ok": True, "ir": "n2", "fb": "Correcto: descomprimes y cuantificas el hemotórax izquierdo sin retrasar el soporte hemodinámico."},
                            {"t": "Realizar cervicotomía exploradora inmediata ignorando la herida en la caja cardiaca", "ok": False, "ir": "n1", "fb": "En el enfoque no-zone el cuello sin signos duros no exige exploración inmediata, mientras la caja cardiaca sí representa amenaza vital inminente."},
                        ],
                    },
                    "n2": {
                        "texto": "La sonda pleural drena 700 mL de sangre inicialmente, pero 8 minutos después el paciente sufre colapso brusco en la sala de choque: pierde pulso palpable mientras conserva ritmo sinusal en monitor y reflejo pupilar presente (signos de vida). ¿Qué intervención salvadora realizas de inmediato?",
                        "opciones": [
                            {"t": "Iniciar 30 minutos de compresiones torácicas externas cerradas y solicitar ecocardiograma formal", "ok": False, "ir": "n2", "fb": "Las compresiones externas son ineficaces en taponamiento cardiaco o exanguinación penetrante; retrasar la EDT condena al paciente."},
                            {"t": "Ejecutar toracotomía anterolateral izquierda de reanimación en el 5.º EIC, pericardiotomía longitudinal anterior al nervio frénico, evacuación de coágulos y control digital de la herida cardiaca", "ok": True, "ir": "n3", "fb": "Indicación fuerte de EAST ejecutada con técnica exacta: liberas el taponamiento y controlas la lesión cardiaca."},
                            {"t": "Colocar una segunda sonda endopleural derecha antes de abrir el tórax", "ok": False, "ir": "n2", "fb": "No resuelve el paro por taponamiento o lesión cardiaca penetrante izquierda."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras evacuar coágulos y suturar temporalmente una herida de 1.5 cm en ventrículo derecho, el corazón recupera latido vigoroso y PAS de 95 mmHg. En quirófano completas la hemostasia torácica y el paciente se estabiliza. ¿Cómo manejas la herida cervical zona II sin signos duros antes de concluir su valoración?",
                        "opciones": [
                            {"t": "Ignorarla por completo ya que no sangró durante la toracotomía", "ok": False, "ir": "n3", "fb": "Una perforación esofágica o lesión intimal carotídea oculta puede manifestarse tardíamente con desenlace fatal."},
                            {"t": "Realizar estudio completo bajo enfoque no-zone (angio-TC multidetector de cuello y evaluación aerodigestiva con esofagograma/endoscopía y broncoscopía si el trayecto es cercano) una vez estable", "ok": True, "ir": "fin", "fb": "Manejo integral de excelencia: resolviste la amenaza letal cardiaca y aplicaste con precisión el protocolo no-zone para la herida cervical concomitante."},
                            {"t": "Administrar anticoagulación plena profiláctica sin imagen cervical", "ok": False, "ir": "n3", "fb": "Contraindicado tras una cardiorrafia urgente y sin diagnóstico vascular cervical."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste manejo de hemotórax, indicación fuerte y técnica de EDT en trauma penetrante precordial y evaluación 'no-zone' del trauma cervical.",
                    },
                },
            },
            "guias": [
                {"nombre": "EAST — An Evidence-Based Approach to Patient Selection for Emergency Department Thoracotomy: Practice Management Guideline (Seamon MJ et al., J Trauma Acute Care Surg)", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/26091859/"},
                {"nombre": "WTA — Critical Decisions in Trauma: Penetrating Neck Trauma (Sperry JL et al., J Trauma Acute Care Surg)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/24256663/"},
                {"nombre": "EAST — Clinical Practice Guideline: Penetrating Zone II Neck Trauma (Tisherman SA et al., J Trauma)", "anio": 2008, "url": "https://pubmed.ncbi.nlm.nih.gov/18469667/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b6-trauma-vascular-periferico",
            "numero": 5,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Trauma vascular periférico y de extremidades",
            "subtitulo": "Signos duros vs. índice de presión lesionada <0.9, control proximal/distal, shunts temporales (<6 h), injerto de safena invertida y fasciotomía de 4 compartimentos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Signos duros vs. blandos (API <0.9), torniquete y control proximal/distal, shunt intravascular temporal <6 h, injerto de safena contralateral y fasciotomía en dos incisiones",
            "preguntaInicial": "Un varón de 26 años recibe una herida por proyectil en el muslo distal con fractura femoral conminuta, hematoma expansivo, extremidad pálida y fría sin pulso pedio ni tibial posterior: ¿por qué debes pasar directo a quirófano sin angio-TC, en qué orden combinas el shunt intravascular con la fijación ortopédica y cómo previenes el síndrome compartimental posreperfusión?",
            "resumen": {
                "intro": "El trauma vascular periférico de extremidades amenaza simultáneamente la vida por hemorragia exsanguinante y la viabilidad del miembro por isquemia caliente prolongada. Cuando el flujo arterial se interrumpe más allá de 6 horas, la necrosis muscular irreversible, la rabdomiólisis y el síndrome compartimental disparan la tasa de amputación secundaria. Para el cirujano general R2, el éxito descansa en distinguir signos duros de blandos mediante el índice de presión lesionada, lograr control vascular proximal y distal fuera del hematoma, emplear shunts temporales en escenarios complejos, ejecutar reconstrucción con safena contralateral invertida y realizar fasciotomías oportunas de los cuatro compartimentos.",
                "secciones": [
                    {
                        "titulo": "Signos duros frente a signos blandos y uso del índice de presión lesionada (API/ITB)",
                        "rotulos": [
                            "Signos duros = quirófano directo",
                            "Las 6 P de isquemia aguda",
                            "Signos blandos y cálculo API",
                            "Angio-TC y luxación de rodilla",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b6-svg-trauma-vascular",
                            "Algoritmo clínico del trauma vascular de extremidades: signos duros, API <0.9, shunts temporales, injerto autólogo y fasciotomía.",
                        ),
                        "puntos": [
                            "Los signos duros confirman daño arterial mayor y exigen traslado inmediato a quirófano sin demorar con imagen en lesiones localizables: hemorragia pulsátil activa, hematoma expansivo/pulsátil, ausencia de pulsos distales tras reducir fracturas/luxaciones, isquemia aguda manifiesta y soplo audible o frémito palpable.",
                            "La isquemia arterial aguda se evalúa mediante las seis 'P': dolor desproporcionado (Pain), palidez (Pallor), poiquilotermia (Poikilothermia), parestesias (Paresthesia), parálisis (Paralysis) y ausencia de pulso (Pulselessness). El déficit sensitivo-motor anuncia isquemia avanzada y acorta la ventana de salvamento.",
                            "Los signos blandos —sangrado previo en la escena, hematoma estable no expansivo, herida o fractura próxima a un eje vascular o déficit nervioso vecino— se estudian midiendo el índice de presión arterial lesionada (API o ITB): presión sistólica Doppler distal lesionada dividida entre presión sistólica braquial sana.",
                            "Un API/ITB >=0.90 descarta lesión arterial quirúrgica (valor predictivo negativo >99 %), bastando vigilancia seriada. Un API <0.90 —así como luxación posterior de rodilla o heridas por escopeta multifocales— indica angio-TC multidetector o arteriografía intraoperatoria para localizar el daño.",
                        ],
                    },
                    {
                        "titulo": "Control hemorrágico prehospitalario, preparación de campo y control proximal/distal",
                        "rotulos": [
                            "Torniquete y registro de hora",
                            "Preparar ambas extremidades",
                            "Control fuera del hematoma",
                            "Exposición de ejes clave",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b7-acceso-venoso-usg",
                            "Principios de identificación vascular anatómica y control proximal-distal seguro previo a la exploración del lecho lesionado.",
                        ),
                        "puntos": [
                            "Ante hemorragia arterial exsanguinante de extremidad en la escena o sala de choque, la presión directa firme y la aplicación inmediata de un torniquete comercial ancho proximal a la herida hasta detener el sangrado y abolir el pulso distal salvan la vida sin elevar la tasa de amputación cuando el tiempo de aplicación se mantiene menor a 2 horas. Siempre debe anotarse la hora exacta de colocación y evitar aflojarlo en urgencias fuera de un entorno listo para control definitivo.",
                            "Antes de realizar la incisión en quirófano, una regla cardinal del cirujano vascular y de trauma es preparar y vestir con campos estériles la extremidad lesionada completa (incluyendo la ingle o axila para control proximal amplio y el pie o mano para palpar pulsos/Doppler al final) Y simultáneamente la extremidad inferior contralateral sana desde el ligamento inguinal hasta el tobillo, garantizando acceso inmediato para cosechar la vena safena magna contralateral.",
                            "El principio técnico más importante en cirugía vascular traumática es jamás incidir directamente sobre un hematoma expansivo sin haber obtenido previamente control vascular proximal y distal en planos anatómicos sanos. Se realizan incisiones longitudinales amplias sobre el trayecto anatómico del vaso, disecando y rodeando la arteria proximal y distal con asas vasculares (vessel loops) o pinzas atraumáticas antes de evacuar el hematoma.",
                            "El control proximal de la arteria femoral común se obtiene bajo el ligamento inguinal (o mediante incisión extraperitoneal sobre la arteria ilíaca externa si la herida es inguinal alta); la arteria braquial se aborda por el surco bicipital medial; y los vasos poplíteos se exponen preferentemente por vía medial (seccionando tendones de la pata de ganso y cabeza medial del gastrocnemio si se requiere). Ante sangrado catastrófico en la zona de transición, la compresión manual o un balón endovascular temporal (Fogarty o REBOA selectivo) facilita disecar con seguridad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llegas a quirófano con un paciente estable que tiene una herida por proyectil en el tercio medio del muslo izquierdo con hematoma pulsátil grande y ausencia de pulso pedio. ¿Qué dos errores de preparación o abordaje debes evitar antes de abrir el hematoma?",
                            "respuesta": "Primero, nunca preparar solo la pierna izquierda: debes incluir en el campo estéril la extremidad inferior derecha sana para poder cosechar la vena safena magna contralateral si se requiere injerto. Segundo, jamás abrir directamente el hematoma sin disecar y controlar primero la arteria femoral proximal y distal en tejido sano.",
                        },
                    },
                    {
                        "titulo": "Shunts intravasculares temporales y coordinación ortopédica (<6 h de isquemia)",
                        "rotulos": [
                            "Ventana crítica de <6 horas",
                            "Indicaciones de shunt temporal",
                            "Secuencia con fractura inestable",
                            "Técnica de inserción y fijación",
                        ],
                        "puntos": [
                            "El músculo esquelético tolera aproximadamente 4 a 6 horas de isquemia caliente completa antes de sufrir mionecrosis extensa y deterioro neurológico irreversible; cuando existe choque hemorrágico o lesión venosa asociada, esta ventana se acorta aún más. Restaurar precozmente el flujo arterial constituye la variable modificable más poderosa para rescatar la extremidad.",
                            "Los shunts intravasculares temporales (como Argyle, Pruitt-Inahara, Sundt o, en ausencia de dispositivos comerciales, un tubo estéril de venoclisis o sonda torácica pequeña adecuadamente adaptada) están indicados en tres escenarios clásicos: cirugía de control de daños en pacientes con diamante letal o múltiples lesiones cavitarias letales, fracturas o luxaciones severamente inestables que requieren fijación ortopédica extensa antes de la sutura definitiva, y traslados interhospitalarios urgentes desde centros sin capacidad reconstructiva.",
                            "Cuando coexisten lesión arterial y fractura ósea inestable con isquemia aguda de la extremidad, la secuencia óptima consiste en colocar primero un shunt intravascular temporal (arterial, y venoso en lesión poplítea/femoral mayor combinada si es factible) para restablecer inmediatamente la perfusión distal dentro de las 6 horas; a continuación ortopedia realiza la fijación externa rápida estabilizando longitud y alineación, y finalmente cirugía ejecuta la reconstrucción vascular definitiva sin riesgo de tracción ni rotura de la anastomosis.",
                            "Para insertar un shunt se desbridan los bordes destrozados, se realiza embolectomía proximal y distal con catéter Fogarty, se irriga con solución salina heparinizada y se selecciona un calibre ligeramente menor al lumen arterial para evitar lesión intimal. El shunt se asegura con ligaduras de seda 0 o 2-0 circunferenciales sobre los cabos arteriales (zona que luego será resecada al reconstruir), se purga el aire y se verifica señal Doppler distal; habitualmente permanece permeable 24–48 horas sin necesidad de anticoagulación sistémica plena.",
                        ],
                    },
                    {
                        "titulo": "Técnicas de reconstrucción arterial definitiva y manejo de lesiones venosas",
                        "rotulos": [
                            "Desbridamiento intimal y Fogarty",
                            "Heparinización regional segura",
                            "Reparación primaria vs. safena",
                            "Manejo de venas mayores",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-pocus-vexus-tvp",
                            "Evaluación del retorno venoso profundo y criterios entre reparación o ligadura venosa en trauma vascular de extremidades.",
                        ),
                        "puntos": [
                            "Toda reconstrucción definitiva inicia resecando los segmentos arteriales contusionados o con efecto de onda expansiva hasta visualizar íntima sana y adherida sin colgajos disecantes. A continuación se pasa un catéter balón de Fogarty (habitualmente 3–4 Fr en arterias de extremidades) en sentido proximal hasta obtener flujo pulsátil vigoroso y en sentido distal hasta extraer cualquier trombo secundario y lograr reflujo retrógrado adecuado.",
                            "En el paciente politraumatizado donde la anticoagulación sistémica plena puede resultar riesgosa por trauma craneoencefálico o lesiones de órgano sólido, se emplea heparinización regional instilando directamente 15–25 mL de solución salina heparinizada (aproximadamente 50–100 UI/mL) dentro de los extremos arteriales proximal y distal antes de pinzar nuevamente. Si no hay contraindicación hemorrágica se puede administrar un bolo sistémico moderado de heparina no fraccionada.",
                            "Los defectos arteriales limpios menores de 1 a 2 cm que se aproximan sin tensión alguna tras movilización limitada se reconstruyen mediante anastomosis primaria término-terminal espatulada (biselada) con sutura monofilamento no absorbible 5-0 o 6-0 (polipropileno). Cuando el defecto supera 2 cm o existe tensión, el conducto de elección indiscutible es el injerto de interposición autólogo con vena safena magna cosechada de la extremidad CONTRALATERAL (para preservar el drenaje venoso superficial de la pierna lesionada) e INVERTIDA para que sus válvulas no obstruyan el flujo anterógrado. Los injertos sintéticos (PTFE) deben evitarse en heridas contaminadas o por debajo de la rodilla por su alta tasa de infección y trombosis.",
                            "Las lesiones venosas mayores (vena poplítea o vena femoral común) deben repararse idealmente (sutura lateral o injerto) en pacientes estables porque la hipertensión venosa aguda compromete la permeabilidad del injerto arterial y precipita síndrome compartimental. No obstante, en inestabilidad hemodinámica o control de daños la ligadura venosa es aceptable, siempre acompañada de elevación del miembro, vendaje compresivo cuidadoso y fasciotomía profiláctica ante congestión venosa marcada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Al reconstruir una arteria poplítea lesionada por proyectil con un defecto de 4 cm en un paciente con lesión venosa poplítea concomitante, ¿qué injerto utilizas, de qué extremidad lo cosechas y cómo orientas sus válvulas?",
                            "respuesta": "Se utiliza un injerto autólogo de vena safena magna cosechado de la extremidad CONTRALATERAL sana (para no sacrificar el drenaje venoso superficial colateral del miembro lesionado) y se coloca en posición INVERTIDA para permitir flujo arterial anterógrado sin obstrucción valvular.",
                        },
                    },
                    {
                        "titulo": "Verificación de permeabilidad, cobertura tisular y extremidad gravemente mutilada",
                        "rotulos": [
                            "Comprobación de flujo distal",
                            "Angiografía de terminación",
                            "Cobertura con tejido viable",
                            "Decisión de salvamento vs. amputación",
                        ],
                        "puntos": [
                            "Al completar las anastomosis y liberar las pinzas (despinzando primero distal para purgar aire y luego proximal), se evalúa sistemáticamente la recuperación del pulso distal palpable y de una señal Doppler trifásica o bifásica nítida en arterias pedia y tibial posterior (o radial y cubital). Nunca se atribuye un pulso ausente tras una reparación a 'espasmo arterial' sin comprobar objetivamente la anatomía del vaso.",
                            "Ante cualquier asimetría de pulso, señal Doppler amortiguada o reconstrucción distal compleja (especialmente en arteria poplítea o vasos tibiales), debe realizarse una angiografía intraoperatoria de terminación (completion angiography) inyectando contraste directamente proximal a la reparación. Detectar y corregir en el mismo acto un defecto técnico, estenosis anastomótica, colgajo intimal o trombo distal previene el fracaso precoz del injerto.",
                            "Un injerto vascular expuesto al aire o a tejido necrótico se deseca, infecta y sufre ruptura catastrófica ('blowout'). Toda reparación arterial requiere desbridamiento riguroso del tejido desvitalizado y cobertura inmediata con músculo viable adyacente (por ejemplo, transposición de gastrocnemio o sóleo), colgajo local o apósito biológico/presión negativa protegida en casos de pérdida extensa de partes blandas.",
                            "En extremidades gravemente mutiladas con fractura abierta Gustilo IIIC, pérdida nerviosa irreparable, aplastamiento masivo e isquemia prolongada (>6–8 h), escalas como MESS (Mangled Extremity Severity Score >=7) orientan pero no deciden por sí solas de forma rígida. La decisión entre salvamento multidisciplinario y amputación primaria se toma conjuntamente entre cirugía, ortopedia y cirugía plástica priorizando siempre 'vida antes que extremidad' en el paciente inestable.",
                        ],
                    },
                    {
                        "titulo": "Síndrome compartimental de extremidades y fasciotomía de 4 compartimentos",
                        "rotulos": [
                            "Fisiopatología y diagnóstico",
                            "Criterios de delta P <30 mmHg",
                            "Fasciotomía profiláctica",
                            "Técnica pierna: dos incisiones",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Técnica quirúrgica de fasciotomía descompresiva de los cuatro compartimentos de la pierna mediante dos incisiones amplias.",
                        ),
                        "puntos": [
                            "El síndrome compartimental agudo (SCA) surge cuando el edema por isquemia-reperfusión, hemorragia o hipertensión venosa eleva la presión intracompartimental por encima de la perfusión capilar, causando mionecrosis aun con pulsos distales presentes. El diagnóstico es clínico: dolor desproporcionado refractario que empeora al estiramiento pasivo, compartimento tenso y parestesias (la pérdida de pulso es tardía).",
                            "En pacientes sedados, intubados o con bloqueo regional se mide la presión intracompartimental (PIC): una PIC >30 mmHg o una presión diferencial delta P (presión arterial diastólica menos PIC) <30 mmHg confirma SCA e indica fasciotomía descompresiva inmediata.",
                            "Las guías WTA/EAST recomiendan fasciotomía profiláctica durante la revascularización ante alto riesgo: isquemia caliente >4–6 horas, lesión arterial y venosa mayor combinada, ligadura venosa poplítea/femoral, choque masivo, aplastamiento o uso previo de shunt intravascular.",
                            "La fasciotomía de los cuatro compartimentos de la pierna usa dos incisiones amplias (15–20 cm). La incisión anterolateral (entre cresta tibial y peroné) libera los compartimentos anterior y lateral protegiendo el nervio peroneo superficial. La incisión posteromedial (1–2 cm detrás del borde tibial, protegiendo vena y nervio safenos) libera el compartimento posterior superficial y luego desinserta el músculo sóleo de la tibia para descomprimir el compartimento posterior profundo.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de decisiones en trauma vascular periférico y compartimentos",
                    "columnas": ["Escenario", "Criterio diagnóstico", "Acción quirúrgica inmediata", "Detalle técnico crítico"],
                    "filas": [
                        ["Signos duros", "Sangrado pulsátil, hematoma expansivo, 6 P, sin pulso, soplo", "Quirófano inmediato sin angio-TC", "Control proximal/distal antes de abrir hematoma"],
                        ["Signos blandos", "Hematoma estable, proximidad, déficit nervioso", "Calcular API/ITB con Doppler", "API <0.9 -> angio-TC; API >=0.9 -> vigilancia"],
                        ["CCD o fractura inestable", "Isquemia caliente <6 h + choque o hueso inestable", "Shunt intravascular temporal", "Shunt primero -> fijación externa -> injerto definitivo"],
                        ["Defecto arterial >2 cm", "Imposible cierre primario sin tensión", "Injerto de vena safena magna", "Cosechar pierna CONTRALATERAL e INVERTIR válvulas"],
                        ["Riesgo/diagnóstico SCA", "Dolor estiramiento pasivo, delta P <30 mmHg, >4–6 h isquemia", "Fasciotomía pierna 4 compartimentos", "Dos incisiones (anterolateral + posteromedial) liberando sóleo"],
                    ],
                },
                "banderas_rojas": [
                    "Incindir directamente un hematoma vascular expansivo sin haber obtenido control arterial proximal y distal en tejido sano.",
                    "Atribuir la ausencia de pulso distal tras una reparación arterial a 'vasoespasmo' sin confirmar permeabilidad con Doppler y angiografía de terminación.",
                    "Cosechar la vena safena magna de la MISMA extremidad lesionada cuando existe daño venoso profundo concomitante.",
                    "Retrasar la fasciotomía esperando que desaparezcan los pulsos distales: el pulso suele mantenerse presente hasta fases irreversibles de necrosis muscular.",
                    "Omitir la desinserción del músculo sóleo en la incisión posteromedial, dejando el compartimento posterior profundo sin descomprimir (error técnico más común en fasciotomía).",
                ],
                "perlas": [
                    "Un índice de presión arterial lesionada (API/ITB) >=0.90 descarta lesión arterial quirúrgica con valor predictivo negativo >99 %; un API <0.90 obliga a angio-TC.",
                    "Prepara siempre en quirófano la extremidad lesionada completa Y la extremidad inferior contralateral sana antes de hacer la incisión.",
                    "En fracturas inestables con isquemia aguda, coloca primero un shunt intravascular temporal para restablecer perfusión (<6 h), luego fija el hueso y finalmente reconstruye el vaso.",
                    "El injerto autólogo de vena safena magna se cosecha de la extremidad contralateral y se coloca INVERTIDO; evita prótesis PTFE en heridas contaminadas o infrageniculares.",
                    "La presión diferencial delta P = PAD − PIC <30 mmHg confirma síndrome compartimental en pacientes sedados o intubados.",
                    "Los dos errores más frecuentes en la fasciotomía de pierna son incisiones cutáneas demasiado cortas y no abrir el compartimento posterior profundo tras desinsertar el sóleo.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 6 de Cirugía General R2 con el trauma vascular periférico y de extremidades: aprenderás a distinguir signos duros de blandos, ganar control proximal y distal, utilizar shunts temporales, reconstruir con safena contralateral y descomprimir los cuatro compartimentos de la pierna.",
                "puentes": [
                    "Comencemos diferenciando signos duros que exigen quirófano inmediato de signos blandos donde el índice de presión lesionada guía la angio-TC.",
                    "Revisemos el control hemorrágico con torniquete, la preparación obligatoria de ambas extremidades y el control vascular proximal y distal fuera del hematoma.",
                    "Veamos cómo los shunts intravasculares temporales salvan extremidades dentro de las 6 horas de isquemia caliente en control de daños y fracturas inestables.",
                    "Detengámonos en la reconstrucción definitiva: desbridamiento intimal, Fogarty, heparinización regional, reparación sin tensión e injerto de safena contralateral invertida.",
                    "Analicemos la verificación de permeabilidad mediante angiografía de terminación, la cobertura con tejido viable y el juicio ante extremidades mutiladas.",
                    "Finalicemos con el diagnóstico del síndrome compartimental agudo y la técnica paso a paso de la fasciotomía de cuatro compartimentos mediante dos incisiones.",
                ],
                "cierre": "Recuerda la secuencia que salva vidas y extremidades: control proximal y distal primero, flujo restablecido antes de seis horas, safena contralateral invertida y umbral bajo para fasciotomía completa.",
            },
            "tarjetas": [
                card("¿Qué signos duros de trauma vascular periférico obligan a exploración quirúrgica inmediata sin angio-TC previa?", "Sangrado pulsátil activo, hematoma expansivo o pulsátil, ausencia de pulsos distales tras reducción, signos de isquemia aguda (6 P) y soplo audible o frémito palpable."),
                card("¿Cómo se calcula el índice de presión arterial lesionada (API/ITB) y qué umbral obliga a realizar angio-TC?", "Presión sistólica Doppler distal de la extremidad lesionada dividida entre la presión sistólica braquial de un miembro sano; un API <0.90 exige angio-TC multidetector."),
                card("¿Por qué en toda cirugía por trauma vascular de extremidad inferior debe prepararse estérilmente también la pierna contralateral sana?", "Para disponer de acceso inmediato y seguro para cosechar la vena safena magna contralateral como injerto autólogo, preservando el drenaje venoso superficial de la pierna lesionada."),
                card("¿Cuál es la regla técnica fundamental antes de abrir un hematoma expansivo en trauma vascular de extremidad?", "Obtener primero control vascular proximal y distal en planos anatómicos sanos fuera del hematoma mediante asas vasculares o pinzas atraumáticas."),
                card("¿Cuál es la ventana crítica de isquemia caliente muscular que determina el riesgo de necrosis irreversible en trauma arterial de extremidades?", "Menos de 6 horas (habitualmente 4 a 6 horas, y menos aún si existe choque hemorrágico o lesión venosa mayor asociada)."),
                card("¿Cuáles son las principales indicaciones para insertar un shunt intravascular temporal en trauma vascular periférico?", "Cirugía de control de daños (inestabilidad/diamante letal), fracturas o luxaciones inestables que requieren fijación externa previa a reconstrucción definitiva y traslado interhospitalario urgente."),
                card("En una fractura femoral inestable con sección de arteria femoral superficial e isquemia aguda, ¿en qué orden se ejecutan shunt, fijación ósea y reparación definitiva?", "1) Control proximal/distal y colocación de shunt intravascular temporal para restablecer flujo (<6 h); 2) fijación ortopédica externa; 3) retiro del shunt y reconstrucción vascular definitiva."),
                card("¿Por qué el injerto autólogo de vena safena magna debe colocarse en posición INVERTIDA al reconstruir una arteria periférica?", "Porque las válvulas venosas unidireccionales obstruirían el flujo arterial anterógrado si no se invierte el segmento venoso."),
                card("¿Cuándo se prefiere heparinización regional en lugar de anticoagulación sistémica plena durante una reparación vascular en politrauma?", "Cuando existen lesiones concurrentes con alto riesgo hemorrágico (TCE, órgano sólido en MNO o coagulopatía), instilando salina heparinizada directamente en los cabos proximal y distal."),
                card("¿Qué debe hacerse si al terminar una reparación arterial periférica no se palpa pulso distal o la señal Doppler está amortiguada?", "Nunca atribuirlo a 'espasmo': realizar una angiografía intraoperatoria de terminación para detectar y corregir de inmediato estenosis, colgajo intimal o trombo distal."),
                card("¿Qué valor de presión diferencial delta P confirma el diagnóstico de síndrome compartimental agudo en un paciente intubado o sedado?", "Delta P (presión arterial diastólica menos presión intracompartimental) <30 mmHg (o presión intracompartimental absoluta sostenida >30 mmHg)."),
                card("En la fasciotomía de los cuatro compartimentos de la pierna mediante dos incisiones, ¿qué compartimentos libera cada incisión y qué estructuras críticas se protegen?", "Anterolateral libera compartimentos anterior y lateral (proteger nervio peroneo superficial); posteromedial (1–2 cm detrás de tibia) libera posterior superficial y posterior profundo tras desinsertar el sóleo (proteger vena/nervio safenos)."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 25 años recibe herida por arma blanca en la cara medial del muslo distal derecho. Ingresa hemodinámicamente estable, sin sangrado activo ni hematoma expansivo, con pulsos pedio y tibial posterior presentes pero ligeramente disminuidos. La presión Doppler en tobillo derecho es de 96 mmHg y la presión braquial izquierda es de 120 mmHg. ¿Cuál es tu cálculo de API y conducta inmediata?",
                    [
                        "API = 0.80 (<0.90); solicitar angio-TC multidetector de la extremidad inferior derecha",
                        "API = 1.25 (>0.90); dar de alta domiciliaria inmediata",
                        "API = 0.80; observar sin estudios porque tiene pulso pedio presente",
                        "API = 0.96; realizar exploración quirúrgica inmediata sin imagen",
                    ],
                    0,
                    "API = 96 / 120 = 0.80; al ser menor de 0.90 con signo blando en proximidad vascular, está indicada una angio-TC multidetector para descartar lesión arterial significativa.",
                ),
                preg(
                    "Un motociclista de 30 años sufre fractura abierta conminuta de fémur distal izquierdo con luxación severa y sección completa de arteria femoral superficial distal. Lleva 3.5 horas de isquemia caliente y presenta inestabilidad esquelética importante. ¿Cuál es la secuencia quirúrgica óptima?",
                    [
                        "Realizar primero el injerto venoso definitivo antes de manipular el hueso y luego colocar clavo centromedular",
                        "Esperar 6 horas a completar fijación definitiva en placa antes de tocar el vaso arterial",
                        "Control vascular proximal/distal, colocar shunt intravascular temporal para restablecer perfusión, fijación ortopédica externa rápida y luego reconstrucción arterial definitiva",
                        "Ligar la arteria femoral superficial y observar la circulación colateral durante 24 horas",
                    ],
                    2,
                    "El shunt temporal restaura de inmediato el flujo dentro de la ventana de <6 horas y permite que ortopedia estabilice el hueso sin desgarrar la anastomosis definitiva.",
                ),
                preg(
                    "Durante la exploración de una herida por proyectil en fosa poplítea izquierda se identifica un defecto arterial de 4.5 cm que impide reparación primaria sin tensión, acompañado de lesión de vena poplítea en un paciente hemodinámicamente estable. ¿Cuál es el conducto de elección para reconstruir la arteria?",
                    [
                        "Injerto sintético de PTFE de 6 mm por ser más rápido en heridas contaminadas",
                        "Vena safena magna cosechada de la pierna derecha (contralateral) colocada en posición invertida",
                        "Vena safena magna cosechada de la misma pierna izquierda en posición no invertida",
                        "Sutura primaria bajo máxima tensión flexionando la rodilla a 90 grados",
                    ],
                    1,
                    "La vena safena magna autógola contralateral invertida preserva el retorno venoso superficial del miembro lesionado, resiste infección y ofrece la mejor permeabilidad infragenicular.",
                ),
                preg(
                    "Tras realizar un puente con vena safena invertida en la arteria femoral superficial, retiras las pinzas vasculares y notas buen latido proximal, pero el pie permanece frío y sin señal Doppler en arterias tibiales. ¿Cuál es la conducta correcta en quirófano?",
                    [
                        "Cerrar la herida asumiendo vasoespasmo transitorio y reevaluar en piso a las 6 horas",
                        "Realizar angiografía intraoperatoria de terminación (y revisar con catéter Fogarty si existe trombo o colgajo intimal) antes de salir de quirófano",
                        "Administrar únicamente vasodilatadores orales por sonda nasogástrica",
                        "Retirar el injerto y ligar la arteria femoral común",
                    ],
                    1,
                    "Nunca se asume vasoespasmo ante falla de flujo distal: la angiografía intraoperatoria de terminación identifica defectos anastomóticos, colgajos intimales o trombos corregibles en el acto.",
                ),
                preg(
                    "Un paciente intubado en UCI a las 6 horas de una revascularización poplítea por trauma tiene PA de 112/64 mmHg (PAD 64 mmHg). La pierna está edematizada y tensa, aunque conserva señal Doppler pedia. Mides la presión intracompartimental anterior con resultado de 40 mmHg. ¿Cuál es el valor de delta P y tu decisión clínica?",
                    [
                        "Delta P = 72 mmHg; observar porque la señal Doppler pedia está presente",
                        "Delta P = 24 mmHg (<30 mmHg); realizar fasciotomía inmediata de los cuatro compartimentos de la pierna",
                        "Delta P = 40 mmHg; elevar la extremidad por encima del corazón y aplicar hielo",
                        "Delta P = 104 mmHg; administrar manitol intravenoso y repetir medición en 12 horas",
                    ],
                    1,
                    "Delta P = PAD (64) − PIC (40) = 24 mmHg (<30 mmHg), confirmando síndrome compartimental agudo; la presencia de pulso/Doppler no descarta SCA y exige fasciotomía inmediata.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones constituye una indicación sólida para realizar fasciotomía profiláctica durante el mismo procedimiento de revascularización arterial de extremidad inferior?",
                    [
                        "Lesión arterial penetrante limpia reparada a los 60 minutos en paciente normotenso sin daño venoso ni fractura",
                        "Isquemia caliente de 5.5 horas combinada con lesión de arteria y vena poplítea en paciente con choque hemorrágico",
                        "Herida superficial muscular del muslo con API de 1.0 y compartimentos blandos",
                        "Esguince de tobillo grado II sin compromiso vascular",
                    ],
                    1,
                    "Isquemia prolongada (>4–6 h), lesión combinada arteriovenosa mayor (especialmente poplítea) y choque son indicaciones clásicas de fasciotomía profiláctica.",
                ),
                preg(
                    "Al realizar una fasciotomía descompresiva de pierna mediante dos incisiones, ¿cuál es el error técnico más frecuente en la incisión posteromedial que deja sin descomprimir el compartimento posterior profundo?",
                    [
                        "Colocar la incisión demasiado posterior sobre el tendón de Aquiles sin abrir la piel",
                        "Abrir únicamente la fascia del compartimento posterior superficial sin desinsertar el músculo sóleo de la tibia para liberar el compartimento posterior profundo",
                        "Proteger la vena safena magna durante la disección subcutánea",
                        "Usar una incisión cutánea de 18 cm de longitud",
                    ],
                    1,
                    "No desinsertar las inserciones tibiales del sóleo deja comprimido el compartimento posterior profundo (tibial posterior y flexores largos), causando necrosis silenciosa y contractura.",
                ),
                preg(
                    "En la incisión anterolateral de la fasciotomía de pierna (entre la cresta tibial y la diáfisis del peroné), ¿qué nervio periférico corre inmediatamente adyacente al tabique intermuscular anterior y debe identificarse y protegerse cuidadosamente?",
                    [
                        "Nervio safeno interno",
                        "Nervio peroneo superficial",
                        "Nervio tibial posterior distal",
                        "Nervio obturador accesorio",
                    ],
                    1,
                    "El nervio peroneo superficial emerge a través de la fascia junto al tabique intermuscular anterior en el tercio medio-distal de la pierna y puede lesionarse durante la fasciotomía lateral si no se protege.",
                ),
            ],
            "caso": {
                "titulo": "Trauma vascular poplíteo con fractura inestable: rescate de extremidad",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a un hombre de 27 años tras accidente en motocicleta hace 2.5 horas con luxación posterior de rodilla izquierda reducida en ambulancia y fractura abierta de tibia proximal. La pierna izquierda está pálida, fría, con hematoma poplíteo en expansión y ausencia de pulso pedio y tibial posterior al Doppler. ¿Cuál es tu conducta inmediata?",
                        "opciones": [
                            {"t": "Solicitar angio-TC y resonancia magnética de rodilla para planear cirugía electiva mañana", "ok": False, "ir": "n1", "fb": "Error grave: presenta signos duros claros (hematoma expansivo, isquemia aguda y ausencia de pulsos); demorar con estudios agota la ventana de <6 horas."},
                            {"t": "Trasladar directamente a quirófano preparando estérilmente AMBAS extremidades inferiores (lesionada completa y contralateral sana) para exploración con control proximal/distal", "ok": True, "ir": "n2", "fb": "Excelente decisión: reconoces los signos duros y preparas la pierna contralateral desde el inicio para cosecha de vena safena magna."},
                            {"t": "Administrar heparina en infusión continua y observar en cama 4 horas esperando que regrese el pulso", "ok": False, "ir": "n1", "fb": "Jamás se observa una extremidad sin flujo con hematoma expansivo: perderías la extremidad por necrosis muscular."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano obtienes control proximal y distal de los vasos poplíteos por abordaje medial y hallas transección de arteria poplítea con defecto de 4 cm y desgarro de vena poplítea. La rodilla es groseramente inestable y ortopedia necesita colocar un fijador externo. Llevas 3.5 horas de isquemia caliente. ¿Qué haces primero?",
                        "opciones": [
                            {"t": "Hacer de inmediato la anastomosis definitiva de safena antes de que ortopedia reduzca y fije la rodilla", "ok": False, "ir": "n2", "fb": "Riesgo alto de desgarrar o trombosar el injerto definitivo durante la tracción y manipulación ortopédica."},
                            {"t": "Realizar embolectomía con Fogarty, colocar shunt intravascular temporal para restablecer perfusión distal de inmediato, permitir la fijación externa y luego sustituir por injerto de safena contralateral invertida", "ok": True, "ir": "n3", "fb": "Secuencia magistral de WTA/EAST: acortas la isquemia caliente con el shunt, estabilizas el esqueleto y construyes un injerto autólogo definitivo sin tensión."},
                            {"t": "Colocar un injerto sintético de PTFE sobre la articulación de la rodilla en una herida abierta", "ok": False, "ir": "n2", "fb": "Los injertos protésicos en zona poplítea y heridas contaminadas presentan altísimas tasas de infección y trombosis."},
                        ],
                    },
                    "n3": {
                        "texto": "Completas la reparación de la vena poplítea y el puente arterial con safena magna derecha invertida; la angiografía intraoperatoria de terminación confirma excelente permeabilidad y señal Doppler trifásica en el pie. La isquemia total duró casi 4.5 horas con lesión arteriovenosa combinada. ¿Cuál es el paso final imprescindible antes de salir de quirófano?",
                        "opciones": [
                            {"t": "Cerrar la piel herméticamente sin fasciotomía porque el pulso pedio ya regresó fuerte", "ok": False, "ir": "n3", "fb": "Error peligroso: tras 4.5 horas de isquemia y lesión arteriovenosa poplítea combinada el riesgo de síndrome compartimental posreperfusión es altísimo aunque haya pulso."},
                            {"t": "Ejecutar fasciotomía profiláctica de los cuatro compartimentos de la pierna mediante dos incisiones (anterolateral y posteromedial desinsertando el sóleo)", "ok": True, "ir": "fin", "fb": "Cierre perfecto de caso: previenes el síndrome compartimental posreperfusión y aseguras el salvamento funcional de la extremidad."},
                            {"t": "Realizar únicamente una miniincisión de 4 cm sobre el compartimento anterior", "ok": False, "ir": "n3", "fb": "Una fasciotomía incompleta o con incisión cutánea corta deja compartimentos comprimidos (especialmente el posterior profundo) con mionecrosis secundaria."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 6 completado con excelencia. Dominaste la detección de signos duros, la secuencia shunt-fijación-safena contralateral invertida, la angiografía de terminación y la fasciotomía completa de cuatro compartimentos.",
                    },
                },
            },
            "guias": [
                {"nombre": "EAST — Evaluation and Management of Penetrating Lower Extremity Arterial Trauma: Practice Management Guideline (Fox N et al., J Trauma Acute Care Surg)", "anio": 2012, "url": "https://pubmed.ncbi.nlm.nih.gov/23114487/"},
                {"nombre": "WTA — Critical Decisions in Trauma: Evaluation and Management of Peripheral Vascular Injury, Part 1 (Feliciano DV et al., J Trauma)", "anio": 2011, "url": "https://pubmed.ncbi.nlm.nih.gov/21817992/"},
                {"nombre": "WTA — Critical Decisions in Trauma: Evaluation and Management of Peripheral Vascular Injury, Part 2 (Feliciano DV et al., J Trauma Acute Care Surg)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23928739/"},
                {"nombre": "AAOS — Clinical Practice Guideline: Management of Acute Compartment Syndrome (Coe MP et al., J Am Acad Orthop Surg)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33201042/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(6, build_lessons(), anio="R2")
