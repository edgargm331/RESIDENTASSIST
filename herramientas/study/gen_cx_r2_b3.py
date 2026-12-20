"""Generador de Cirugía General R2 Bloque 3: Cirugía de Intestino Delgado, Colon y Recto (Nivel R2).
Produce apps/study/galeria/cx-r2-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,870–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r2-b3-svg-anastomosis-estomas",
        "Anastomosis intestinal segura y estomas",
        "Perfusión/ICG · Sin tensión · Manual vs. mecánica · Fuga días 4–7 · Brooke",
        [
            ("Pilares Biológicos", "Irrigación, tensión nula y submucosa íntegra", "Verificar pulsatilidad marginal o verde de indocianina (ICG), movilización sin tracción, aposición seromuscular con submucosa intacta y luz distal permeable."),
            ("Técnica y Pruebas", "Manual (1 vs. 2 planos) y mecánica (lineal/EEA)", "Un plano seromuscular continuo/interrumpido equivale a dos planos con menos estenosis; en EEA revisar donas completas y prueba hidroneumática/neumática."),
            ("Fuga Anastomótica", "Diagnóstico precoz entre días 4 y 7", "Sospechar ante taquicardia >100 lpm, fiebre o íleo. PCR en día 3–4 >150 mg/L dispara alarma; confirmar con TC abdominopélvica con contraste oral/rectal."),
            ("Estomas y Cierre", "Marcaje preoperatorio, Brooke y alto gasto", "Ileostomía evertida 2–3 cm (Brooke) y colostomía plana. Vigilar isquemia, retracción, prolapso, hernia paraestomal y alto gasto (>1.5–2 L/día); cerrar tras enema/endoscopía."),
        ],
        nota="La submucosa provee casi toda la fuerza tensil de la anastomosis intestinal; una anastomosis a tensión o hipoperfundida fracasa independientemente del hilo o grapadora.",
    )
    write_clinical_svg(
        "cx-r2-b3-svg-diverticular-complicada",
        "Enfermedad diverticular complicada (Hinchey / WSES)",
        "Abscesos Ib–II · Drenaje TC >=3–4 cm · Hinchey III–IV · DIVA/LADIES · Colonoscopía",
        [
            ("Hinchey Ia–Ib y II", "Flemón, absceso pericólico y absceso pélvico", "Abscesos <3–4 cm se tratan con antibióticos IV y vigilancia estrecha; abscesos >=3–4 cm (Ib–II) requieren drenaje percutáneo guiado por TC y control clínico."),
            ("Hinchey III y IV", "Peritonitis purulenta frente a peritonitis fecal", "Exigen cirugía urgente tras reanimación y antibióticos de amplio espectro. El lavado laparoscópico aislado tiene rol muy limitado y altas tasas de reintervención."),
            ("Hartmann vs. Primaria", "Evidencia DIVA/LADIES según estabilidad hemodinámica", "En pacientes hemodinámicamente estables seleccionados (Hinchey III–IV), resección sigmoidea + anastomosis primaria +/- ileostomía supera a Hartmann en sobrevida libre de estoma."),
            ("Electiva y Seguimiento", "Indicaciones precisas y descarte oncológico", "Cirugía electiva por fístula colovesical/colovaginal, estenosis, inmunosupresión o calidad de vida. Colonoscopía diferida 6–8 semanas tras episodio agudo para descartar cáncer."),
        ],
        nota="Las guías ASCRS y WSES abandonaron la regla rígida de operar tras dos episodios: la colectomía electiva se individualiza según complicaciones y calidad de vida.",
    )
    write_clinical_svg(
        "cx-r2-b3-svg-isquemia-mesenterica",
        "Isquemia mesentérica aguda y crónica",
        "4 etiologías · Angio-TC trifásica · Revascularizar antes de resecar · Second look",
        [
            ("Cuatro Etiologías", "Embolia AMS, trombosis arterial, TVM y NOMI", "Embolia de AMS (~50 %): dolor desproporcionado en fibrilación auricular. Trombosis arterial: aterosclerosis. TVM: trombofilia/anticoagulación. NOMI: bajo gasto/vasopresores."),
            ("Diagnóstico y Soporte", "Angio-TC trifásica y reanimación inmediata", "Angio-TC trifásica (sin contraste, arterial y venosa portal) es estándar de oro. Iniciar cristaloides, heparina no fraccionada IV, antibióticos y corregir acidosis."),
            ("Cirugía y Rescate", "Revascularización, control de daños y second look", "Revascularizar primero (endovascular o embolectomía Fogarty/bypass) antes de resecar intestino marginal; dejar asas en discontinuidad y planear second look a las 24–48 h."),
            ("Isquemia Crónica", "Angina abdominal, sitofobia y revascularización", "Dolor posprandial a 30–60 min, temor a comer y pérdida ponderal por estenosis de >=2 vasos viscerales. Angioplastia/stent endovascular es primera línea; bypass en fallas."),
        ],
        nota="El lactato elevado y los signos peritoneales son hallazgos tardíos de infarto transmural: sospechar isquemia mesentérica aguda ante dolor intenso con abdomen blando.",
    )
    write_clinical_svg(
        "cx-r2-b3-svg-eii-quirurgica",
        "Enfermedad inflamatoria intestinal quirúrgica",
        "Crohn preservador · Estricturoplastias · CUCI Truelove-Witts · Cirugía en 3 tiempos",
        [
            ("Crohn Preservador", "Resección limitada y estricturoplastias", "Resecar solo enfermedad macroscópica sin márgenes amplios para evitar intestino corto. Estricturoplastia Heineke-Mikulicz (<10 cm), Finney (10–20 cm) y Michelassi (>20 cm)."),
            ("Crohn Penetrante", "Abscesos, fístulas y enfermedad perianal", "Drenar abscesos intraabdominales por TC y optimizar antes de resección electiva. En Crohn perianal: drenaje + setón laxo no cortante + terapia biológica anti-TNF."),
            ("CUCI Aguda Grave", "Truelove-Witts, rescate y urgencia quirúrgica", "Criterios de Truelove-Witts sin respuesta a esteroides IV (3–5 d) ni rescate (infliximab/ciclosporina), megacolon tóxico, perforación o sangrado masivo indican colectomía."),
            ("Estrategia 3 Tiempos", "Colectomía subtotal, IPAA en J y perioperatorio", "Urgencia: colectomía subtotal + ileostomía terminal + muñón rectal/fístula mucosa. Luego IPAA en J + ileostomía en asa y cierre final. Destetar prednisona >20 mg/d y nutrir."),
        ],
        nota="En colitis ulcerosa aguda grave nunca realizar proctectomía ni reservorio ileoanal de urgencia: la colectomía subtotal salva la vida y preserva la reconstrucción futura.",
    )
    write_clinical_svg(
        "cx-r2-b3-svg-coloproctologia",
        "Coloproctología intermedia",
        "Parks y LIFT · Pilonidal fuera de línea media · Prolapso rectal · Vólvulos",
        [
            ("Fístulas Complejas", "Parks, Goodsall, RM pélvica y preservación", "Clasificación de Parks (interesfintérica, trans, supra y extraesfintérica). RM pélvica mapea trayectos altos; preservar esfínter con setón de drenaje, colgajo de avance o LIFT."),
            ("Sinus Pilonidal", "Drenaje agudo y cierre fuera de línea media", "Absceso agudo: drenaje con incisión lateral a línea media. Enfermedad crónica/recurrente: escisión con aplanamiento del surco tipo Bascom cleft-lift o colgajo Karydakis."),
            ("Prolapso Rectal", "Abordaje abdominal frente a perineal", "En pacientes aptos: rectopexia ventral laparoscópica con malla (menor recurrencia). En ancianos frágiles o alto riesgo: Altemeier (proctosigmoidectomía) o Delorme."),
            ("Vólvulo Colónico", "Sigmoides (endoscopía) vs. ciego (cirugía ya)", "Sigmoides sin isquemia/perforación: detorsión endoscópica + sigmoidectomía electiva en el mismo ingreso o pronto. Vólvulo de ciego: laparotomía y hemicolectomía derecha urgente."),
        ],
        nota="Ante cualquier fístula anal compleja que involucre >30 % del esfínter externo o sea anterior en mujer, evitar la fistulotomía directa para prevenir incontinencia irreversible.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b3-anastomosis-estomas",
            "numero": 1,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Técnicas de anastomosis intestinal y estomas",
            "subtitulo": "Principios biológicos de cicatrización anastomótica, suturas manuales frente a grapadoras mecánicas, detección temprana de fuga y construcción, complicaciones y cierre de estomas",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Perfusión intestinal con verde de indocianina, anastomosis manual vs. grapadora EEA, algoritmo de fuga anastomótica y construcción de ileostomía de Brooke",
            "preguntaInicial": "Un paciente de 62 años operado de resección anterior baja laparoscópica con anastomosis colorrectal mecánica y prueba hidroneumática negativa desarrolla al día 4 taquicardia de 114 lpm, íleo persistente y PCR de 212 mg/L: ¿qué fallas técnicas o biológicas condicionan una fuga anastomótica, cómo la confirmas y cuándo decides derivación con ileostomía de protección?",
            "resumen": {
                "intro": "Construir una anastomosis intestinal segura y confeccionar un estoma funcional sin complicaciones son destrezas definitorias del cirujano R2. El tubo digestivo cicatriza en un ambiente con carga bacteriana alta, colagenasas activas y presiones intraluminales cambiantes, por lo que cualquier falla de perfusión, tensión o aposición produce dehiscencia con elevada mortalidad. Asimismo, la creación y reversión de ileostomías y colostomías exige planeación desde el marcaje preoperatorio hasta la evaluación radiológica previa al cierre.",
                "secciones": [
                    {
                        "titulo": "Principios biológicos y requisitos técnicos de una anastomosis segura",
                        "rotulos": [
                            "Perfusión y verde ICG",
                            "Ausencia de tensión",
                            "Submucosa y seromuscular",
                            "Terreno y luz distal",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b3-svg-anastomosis-estomas",
                            "Mapa clínico integrado de principios anastomóticos, técnica manual vs. mecánica, detección precoz de fuga y manejo de estomas.",
                        ),
                        "puntos": [
                            "La irrigación arterial y el drenaje venoso adecuados en ambos cabos determinan la viabilidad anastomótica. Además de confirmar sangrado rojo brillante en bordes, pulsos en vasos rectos y ausencia de congestión, la angiografía por fluorescencia con verde de indocianina (ICG) intravenoso visualiza la perfusión microvascular en tiempo real y permite modificar el nivel de sección ante irrigación colónica limítrofe.",
                            "Toda anastomosis debe quedar libre de tensión en reposo y tras retirar los separadores. En resecciones izquierdas o colorrectales, esto exige movilizar el ángulo esplénico, seccionar la vena mesentérica inferior junto al borde pancreático y liberar el mesocolon preservando la arcada marginal de Drummond, evitando tracciones que estrangulen la microcirculación parietal.",
                            "La submucosa intestinal, rica en colágeno tipo I y III, aporta casi toda la resistencia tensil durante la primera semana, cuando la colagenólisis alcanza su pico entre los días 3 y 5. Una aposición seromuscular precisa con inversión mucosa e inclusión sistemática de la submucosa evita isquemia por puntos apretados o fugas por eversión mucosa hacia peritoneo.",
                            "Incluso una anastomosis técnicamente impecable fracasa si existe obstrucción distal, hematoma perianastomótico o sepsis local no controlada. Antes de reconstruir hay que comprobar permeabilidad distal, controlar la contaminación fecal y valorar el estado sistémico: hipoalbuminemia (<3.0 g/dL), inestabilidad con vasopresores, desnutrición severa o radioterapia pélvica previa obligan a proteger con estoma derivativo o diferir la anastomosis.",
                        ],
                    },
                    {
                        "titulo": "Anastomosis manuales frente a mecánicas y pruebas de hermeticidad",
                        "rotulos": [
                            "Manual: uno vs. dos planos",
                            "Grapadora lineal cortante",
                            "Grapadora circular EEA",
                            "Prueba hidroneumática",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Aposición tisular sin estrangulamiento, manejo atraumático de bordes y control de tensión aplicables a suturas intestinales.",
                        ),
                        "puntos": [
                            "Las anastomosis manuales emplean sutura monofilamento absorbible sintética (polidioxanona 3-0 o 4-0, o poliglactina) en técnica de un plano extramucoso seromuscular —continuo o con puntos separados— o en dos planos (interno transmural hemostático y externo seromuscular de Lembert). La evidencia clínica demuestra tasas equivalentes de fuga entre uno y dos planos, con ventaja del plano único en menor tiempo operatorio, menor isquemia de borde y menor riesgo de estenosis luminal.",
                            "Las anastomosis mecánicas con grapadora lineal cortante (GIA/Endo-GIA) permiten reconstrucciones latero-laterales isoperistálticas o anisoperistálticas (técnica funcional término-terminal de Barcelona) con luz amplia y gran reproducibilidad, ideales en intestino delgado y hemicolectomía derecha. Es imprescindible elegir la altura adecuada de la grapa según el grosor parietal (cartucho azul o dorado en intestino estándar, verde en tejido edematoso o grueso), aguardar 15 a 30 segundos de compresión antes de disparar y revisar la línea de grapas por sangrado intraluminal.",
                            "En anastomosis colorrectales bajas y coloanales, la grapadora circular intraluminal (EEA) facilita el trabajo en pelvis estrecha mediante técnica de doble grapado: yunque en el cabo proximal y cabezal transanal perforando el muñón rectal cerca de su línea de grapas. Debe evitarse incorporar vagina, vejiga o grasa mesentérica en el cierre, confirmar que no exista torsión mesentérica y examinar ambos anillos tisulares ('donas'), que deben ser circunferenciales y completos.",
                            "Toda anastomosis izquierda o pélvica debe someterse a prueba neumática o hidroneumática (llenando la pelvis con solución salina tibia e insuflando aire por rectoscopio o sonda Foley mientras se ocluye suavemente el colon proximal). El burbujeo intraoperatorio identifica defectos técnicos corregibles en el acto mediante puntos de refuerzo, rehacer la anastomosis o adicionar una ileostomía derivativa de protección.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una resección anterior baja con grapadora circular EEA 29 mm, la prueba hidroneumática muestra burbujeo claro en la cara anterior de la anastomosis y la dona distal resulta incompleta en un cuadrante. ¿Cuál es la conducta intraoperatoria más segura?",
                            "respuesta": "Reparar directamente el defecto con puntos seromusculares reforzados (o rehacer la anastomosis si el defecto es extenso o hipoperfundido), repetir la prueba hidroneumática hasta confirmar hermeticidad total y proteger con una ileostomía en asa derivativa.",
                        },
                    },
                    {
                        "titulo": "Factores de riesgo y diagnóstico temprano de la fuga anastomótica",
                        "rotulos": [
                            "Riesgo del paciente",
                            "Riesgo técnico y anatómico",
                            "Ventana clínica días 4–7",
                            "PCR día 3–4 y TC",
                        ],
                        "puntos": [
                            "Los factores sistémicos que disparan el riesgo de dehiscencia incluyen desnutrición (albúmina <3.0 g/dL o pérdida ponderal >10 %), tabaquismo activo, uso crónico de esteroides o inmunosupresores, diabetes mal controlada, enfermedad vascular periférica, anemia con transfusión intraoperatoria y sexo masculino en anastomosis pélvicas estrechas. Corregir preoperatoriamente la anemia, suspender tabaco al menos 4 semanas y nutrir reduce de forma mensurable las fugas.",
                            "A nivel anatómico, la altura de la anastomosis es el predictor más potente: las anastomosis de intestino delgado fugan en 1–2 %, las ileocólicas en 2–4 %, las colocolónicas en 3–5 %, mientras que las colorrectales extraperitoneales bajas (<5–6 cm del margen anal) alcanzan 8–15 %. Otros determinantes críticos son cirugía de urgencia contaminada, duración prolongada, hipotensión con necesidad de vasopresores y radioterapia pélvica previa.",
                            "La presentación clásica ocurre entre los días 4 y 7 posoperatorios, aunque existen fugas fulminantes en las primeras 72 horas por necrosis franca o fallas técnicas mayores. El signo más sensible y precoz suele ser una taquicardia sinusal inexplicable (>100–110 lpm), acompañada frecuentemente de fiebre, íleo prolongado, dolor abdominal progresivo, taquipnea, oliguria, confusión incipiente o salida de contenido turbio, purulento o fecaloide por un drenaje.",
                            "La proteína C reactiva (PCR) seriada tiene un alto valor predictivo negativo (>95 %): si en el día 3 o 4 permanece por debajo de 120–150 mg/L es muy improbable una fuga mayor; en cambio, valores >150 mg/L o un ascenso secundario obligan a estudio de imagen inmediato. El estándar diagnóstico en el paciente estable es la TC abdominopélvica con contraste intravenoso y contraste hidrosoluble oral o rectal, buscando extravasación luminal, colecciones con gas perianastomótico o neumoperitoneo creciente.",
                        ],
                    },
                    {
                        "titulo": "Manejo estratificado de la fuga anastomótica según severidad clínica",
                        "rotulos": [
                            "Grados ISREC A, B y C",
                            "Manejo conservador/percutáneo",
                            "Rescate quirúrgico urgente",
                            "Endoprótesis y endosponja",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Respuesta endotelial, fuga capilar y sepsis intraabdominal desencadenadas por una fuga anastomótica no contenida.",
                        ),
                        "puntos": [
                            "El International Study Group of Rectal Cancer (ISREC) clasifica la fuga en grado A (solo hallazgo radiológico sin cambio terapéutico), grado B (requiere intervención no quirúrgica como antibióticos, drenaje percutáneo o terapia endoscópica) y grado C (exige relaparotomía o relaparoscopía). Esta estratificación permite escalar la agresividad terapéutica con precisión sin sobretratar colecciones contenidas ni retrasar el rescate en peritonitis difusa.",
                            "En el paciente hemodinámicamente estable con fuga contenida, sin peritonitis generalizada y especialmente si cuenta con estoma derivativo previo, el manejo incluye ayuno, reanimación, antibióticos de amplio espectro contra bacilos gramnegativos y anaerobios, y drenaje percutáneo guiado por TC para abscesos >=3–4 cm. El drenaje transanal o transanastomótico en fugas pélvicas bajas resuelve con eficacia cavidades presacras seleccionadas.",
                            "La peritonitis difusa, el choque séptico, la necrosis del cabo o el fracaso del manejo percutáneo constituyen indicaciones absolutas de reexploración quirúrgica inmediata. En defectos amplios (>30 % de la circunferencia) o tejido isquémico se debe desmontar la anastomosis, lavar exhaustivamente la cavidad y construir un estoma terminal (procedimiento tipo Hartmann o ileostomía terminal con fístula mucosa); solo en defectos puntiformes muy tempranos y viables en paciente estable puede considerarse lavado, reparación y derivación proximal.",
                            "En centros especializados, la terapia endoscópica de vacío intraluminal (Endo-SPONGE) en fugas colorrectales bajas contenidas acelera la granulación de la cavidad presacra y facilita la preservación del tránsito en pacientes previamente derivados. Paralelamente, todo paciente con fuga grado B o C requiere soporte nutricional temprano (enteral distal o parenteral si existe íleo prolongado) y tromboprofilaxis para prevenir complicaciones sépticas secundarias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 58 años en día 5 tras resección anterior baja con ileostomía de protección presenta fiebre de 38.2 °C, PA 124/76 mmHg, abdomen blando y una TC con colección presacra contenida de 4.5 cm con pequeña extravasación del contraste rectal. ¿Qué grado ISREC corresponde y cuál es el manejo inicial indicado?",
                            "respuesta": "Corresponde a una fuga anastomótica grado B (clínicamente estable, contenida y con derivación proximal previa). El manejo indicado es antibióticos IV de amplio espectro y drenaje percutáneo guiado por TC (o drenaje transanal/terapia de vacío endoscópico) sin desmontar la anastomosis.",
                        },
                    },
                    {
                        "titulo": "Principios técnicos de construcción de ileostomías y colostomías",
                        "rotulos": [
                            "Marcaje preoperatorio",
                            "Ileostomía técnica Brooke",
                            "Colostomía terminal y asa",
                            "Fijación y túnel parietal",
                        ],
                        "puntos": [
                            "El marcaje preoperatorio del estoma —realizado por cirujano o enfermera estomaterapeuta con el paciente despierto en decúbito, sedestación y bipedestación— reduce significativamente fugas del dispositivo, dermatitis y hernia paraestomal. El sitio ideal se ubica dentro del músculo recto abdominal, en el vértice del montículo infraumbilical, alejado al menos 5 cm de cicatrices, pliegues cutáneos, ombligo, reborde costal y crestas ilíacas, y completamente visible para el paciente.",
                            "La ileostomía —terminal o en asa— produce efluente líquido, alcalino y rico en enzimas proteolíticas que queman rápidamente la piel peristomal. Por ello es obligatoria la maduración evertida con técnica de Brooke, construyendo un pezón protruyente de 2 a 3 cm sobre el plano cutáneo mediante puntos seromusculares-subdérmicos en tres puntos (mucosa del borde, seromuscular a 4–5 cm y dermis) para dirigir el gasto directo hacia la bolsa colectora.",
                            "La colostomía terminal (típica de Hartmann o resección abdominoperineal) elimina materia fecal más formada y menos corrosiva, por lo que basta una protrusión discreta de 0.5 a 1 cm tras maduración primaria mucocutánea. La ileostomía en asa suele preferirse sobre la colostomía transversa en asa para derivación temporal protectora de anastomosis pélvicas, pues presenta menor tasa de prolapso, menos hernia incisional al cierre y menor olor, a cambio de mayor riesgo de deshidratación.",
                            "El trayecto a través de la pared abdominal debe atravesar el vientre del músculo recto (dividiendo sus fibras longitudinalmente sin seccionar los vasos epigástricos inferiores) con una apertura fascial calibrada a dos dedos (aproximadamente 2.5–3 cm) para evitar tanto isquemia por estrangulación como herniación temprana. Antes de madurar, el asa exteriorizada debe descender sin tensión ni torsión, confirmando su coloración rosada tras cerrar la laparotomía.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones de los estomas y criterios seguros de cierre",
                        "rotulos": [
                            "Isquemia y retracción",
                            "Prolapso y hernia paraestomal",
                            "Ileostomía de alto gasto",
                            "Criterios de reversión",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Manejo de pérdidas hidroelectrolíticas, deshidratación y soporte nutricional en pacientes con ileostomía de alto gasto.",
                        ),
                        "puntos": [
                            "La isquemia estomal temprana (primeras 24–72 h) se evalúa explorando la mucosa con un tubo de ensayo transparente o endoscopio flexible: si la necrosis es superficial y por encima del plano fascial puede observarse (con riesgo posterior de estenosis), pero si se extiende por debajo de la fascia exige revisión quirúrgica inmediata para evitar perforación intraperitoneal. La retracción por tensión mesentérica u obesidad dificulta el sellado de la barrera y causa dermatitis grave, pudiendo requerir convexidad o rehacer el estoma.",
                            "El prolapso estomal es más frecuente en colostomías transversas en asa; si es reducible y viable se maneja conservadoramente con azúcar osmótica o revisión electiva, pero la estrangulación requiere cirugía urgente. La hernia paraestomal constituye la complicación tardía más común (hasta 30–50 % en colostomías terminales); las asintomáticas se vigilan con faja de soporte, reservando la reparación con malla (técnica Sugarbaker o keyhole modificada) o reubicación para dolor incapacitante, obstrucción o falla del dispositivo.",
                            "Una ileostomía de alto gasto se define por volumen >1,500–2,000 mL/24 h (o >1,000–1,200 mL sostenidos con deshidratación, hiponatremia, hipokalemia, hipomagnesemia y lesión renal aguda). El manejo escalonado prohíbe restringir líquidos hipotónicos sin reposición oral isotónica (suero de rehidratación oral OMS), descarta sepsis intraabdominal o Clostridioides difficile, indica loperamida (hasta 16 mg/día 30 min antes de alimentos), inhibidor de bomba de protones para reducir secreción gástrica, colestiramina o tintura de opio si persiste.",
                            "El cierre electivo de una ileostomía en asa suele programarse entre 8 y 12 semanas tras la cirugía índice (o tras concluir quimioterapia adyuvante), una vez resuelta la inflamación peritoneal y recuperado el estado nutricional. Antes de cerrar es mandatorio verificar integridad de la anastomosis distal sin fuga ni estenosis mediante enema con contraste hidrosoluble (gastrografin) y/o endoscopía flexible; el cierre de la herida cutánea con técnica en bolsa de tabaco (purse-string) reduce drásticamente la infección del sitio quirúrgico frente al cierre lineal primario.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa operativa: Ileostomía vs. Colostomía y pruebas clave",
                    "columnas": ["Parámetro", "Ileostomía (Brooke)", "Colostomía terminal", "Implicación clínica R2"],
                    "filas": [
                        ["Altura de maduración", "Evertida 2–3 cm (pezón)", "Plana o 0.5–1 cm", "Protege piel del efluente enzimático ileal"],
                        ["Gasto basal esperado", "500–1,000 mL/día líquido", "Heces semisólidas/formadas", "Alto gasto ileal (>1.5–2 L/d) causa LRA e hipomagnesemia"],
                        ["Complicación predominante", "Deshidratación, dermatitis, LRA", "Hernia paraestomal y prolapso", "Marcaje preoperatorio y tránsito por músculo recto"],
                        ["Requisito previo al cierre", "Enema hidrosoluble / endoscopía", "Colonoscopía y estado funcional", "Descartar fuga oculta, estenosis o recurrencia tumoral"],
                    ],
                },
                "banderas_rojas": [
                    "Crear una anastomosis colorrectal bajo tensión sin movilizar el ángulo esplénico o sobre bordes con perfusión dudosa sin verificar con ICG.",
                    "Ignorar una prueba hidroneumática positiva o una dona incompleta de grapadora circular EEA sin reparar y proteger la anastomosis.",
                    "Subestimar una taquicardia sostenida >100 lpm o una PCR >150 mg/L en los días 3–4 posoperatorios retrasando la TC con contraste.",
                    "Dejar en observación un estoma negruzco con necrosis por debajo del plano fascial, que conduce a perforación intraabdominal y peritonitis.",
                    "Indicar agua libre abundante en un paciente con ileostomía de alto gasto, empeorando el efluente osmótico y la hiponatremia grave.",
                    "Cerrar una ileostomía protectora sin haber comprobado previamente la integridad y permeabilidad de la anastomosis distal por imagen o endoscopía.",
                ],
                "perlas": [
                    "La capa submucosa aporta casi toda la fuerza tensil de la anastomosis intestinal; su inclusión sin estrangulación es innegociable.",
                    "La angiografía intraoperatoria con verde de indocianina (ICG) evalúa perfusión microvascular en tiempo real y reduce fugas en resecciones colorrectales izquierdas.",
                    "Una PCR <120–150 mg/L en el día 3–4 posoperatorio tiene un valor predictivo negativo superior al 95 % para descartar fuga anastomótica mayor.",
                    "La maduración evertida de Brooke (2–3 cm) es obligatoria en toda ileostomía para evitar quemadura química de la piel peristomal.",
                    "Ante isquemia estomal, la inspección con tubo de ensayo o endoscopio distingue necrosis mucosa superficial (vigilable) de necrosis subfascial (revisión urgente).",
                    "El cierre cutáneo en bolsa de tabaco (purse-string) tras la reversión de ileostomía disminuye drásticamente la infección del sitio quirúrgico.",
                ],
            },
            "guion": {
                "entrada": "Comenzamos el Bloque 3 de Cirugía General R2 con uno de los pilares del cirujano gastrointestinal: cómo construir una anastomosis intestinal segura, detectar precozmente una fuga y confeccionar o cerrar un estoma sin complicaciones evitables.",
                "puentes": [
                    "Primero revisemos las leyes biológicas que sostienen cualquier anastomosis: perfusión con ICG, ausencia de tensión, submucosa intacta y terreno limpio.",
                    "A continuación compararemos suturas manuales frente a grapadoras lineales y circulares EEA, junto con la prueba hidroneumática obligatoria.",
                    "Luego analizaremos los factores de riesgo de fuga anastomótica y cómo la taquicardia, la PCR del día 3–4 y la TC contrastada adelantan el diagnóstico.",
                    "Veremos después cómo estratificar el rescate de una fuga según los grados ISREC, desde el drenaje percutáneo hasta el desmontaje urgente.",
                    "En la quinta sección repasaremos el marcaje preoperatorio, la técnica de Brooke en ileostomías y los pasos técnicos de una colostomía.",
                    "Cerraremos con el manejo de complicaciones como isquemia, hernia paraestomal y alto gasto, más los requisitos estrictos antes de cerrar un estoma.",
                ],
                "cierre": "Una anastomosis segura nace mucho antes del primer punto: se asegura en la movilización sin tensión, la perfusión verificada, la prueba de fuga y la vigilancia implacable de los días 3 a 7.",
            },
            "tarjetas": [
                card("En cirugía gastrointestinal, ¿qué capa histológica proporciona casi toda la fuerza tensil de una anastomosis intestinal?", "La submucosa, por su alto contenido de fibras de colágeno tipo I y III; debe incluirse en cada punto sin estrangular el borde."),
                card("¿Qué utilidad intraoperatoria ofrece la fluorescencia con verde de indocianina (ICG) al construir una anastomosis colorrectal?", "Permite verificar en tiempo real la perfusión microvascular de los cabos intestinales y modificar el sitio de sección si existe hipoperfusión oculta."),
                card("Al disparar una grapadora circular EEA en una anastomosis colorrectal, ¿qué dos comprobaciones intraoperatorias son obligatorias?", "Confirmar que ambos anillos tisulares ('donas') estén circunferenciales e íntegros y realizar prueba neumática o hidroneumática negativa bajo solución salina."),
                card("¿En qué ventana posoperatoria suele manifestarse clínicamente la fuga anastomótica y cuál es su signo más precoz?", "Clásicamente entre los días 4 y 7 posoperatorios (pico de colagenólisis), siendo la taquicardia sinusal sostenida (>100 lpm) el signo clínico más temprano y sensible."),
                card("¿Cómo orienta la PCR de los días 3–4 posoperatorios el cribado temprano de fuga anastomótica colorrectal?", "Un valor <120–150 mg/L otorga valor predictivo negativo >95 %; en cambio, una PCR >150 mg/L o ascendente obliga a realizar TC con contraste oral o rectal."),
                card("Según la clasificación ISREC, ¿cómo se diferencian las fugas anastomóticas grados A, B y C?", "Grado A: hallazgo radiológico sin cambio terapéutico; Grado B: intervención activa no quirúrgica (antibióticos/drenaje/endoscopía); Grado C: requiere reintervención quirúrgica."),
                card("¿Por qué la ileostomía debe madurarse siempre con técnica de Brooke (eversión de 2–3 cm) a diferencia de la colostomía?", "Porque el efluente ileal es líquido, alcalino y rico en enzimas proteolíticas; un pezón protruyente de 2–3 cm evita el contacto con la piel y la dermatitis química severa."),
                card("¿Qué criterios anatómicos guían el marcaje preoperatorio óptimo de un estoma intestinal?", "Ubicarlo dentro del músculo recto abdominal, en el montículo infraumbilical visible para el paciente y alejado >=5 cm de cicatrices, pliegues, ombligo y prominencias óseas."),
                card("¿Cómo se determina en la cama del paciente si una isquemia estomal temprana requiere revisión quirúrgica urgente?", "Inspeccionando la mucosa con un tubo de ensayo transparente o endoscopio: si la necrosis se extiende por debajo del plano fascial exige reoperación inmediata."),
                card("¿Cómo se define una ileostomía de alto gasto y cuáles son los pilares iniciales de su tratamiento?", "Gasto >1,500–2,000 mL/24 h con riesgo de deshidratación y LRA; se trata restringiendo líquidos hipotónicos, aportando suero oral isotónico, loperamida, IBP y corrigiendo Mg2+/K+."),
                card("¿Qué estudio es obligatorio antes de programar el cierre electivo de una ileostomía protectora de anastomosis pélvica?", "Un enema con contraste hidrosoluble (y/o rectoscopía flexible) que descarte fuga anastomótica oculta, trayecto sinusal o estenosis distal."),
                card("¿Qué ventaja ofrece el cierre cutáneo en bolsa de tabaco (purse-string) tras la reversión de una ileostomía en asa?", "Permite drenaje central controlado mientras granula el orificio contaminado, reduciendo drásticamente la infección de sitio quirúrgico frente al cierre lineal primario."),
            ],
            "preguntas": [
                preg(
                    "Al realizar una anastomosis intestinal manual en un plano seromuscular extramucoso, ¿qué estructura parietal debe incluirse indispensablemente en cada puntada para asegurar la resistencia mecánica?",
                    [
                        "Únicamente el peritoneo visceral superficial",
                        "La capa submucosa rica en colágeno",
                        "Exclusivamente la mucosa y la muscularis mucosae",
                        "El mesenterio graso adyacente al borde antimesentérico",
                    ],
                    1,
                    "La submucosa provee casi toda la fuerza tensil de la anastomosis intestinal durante la fase inflamatoria y de colagenólisis temprana.",
                ),
                preg(
                    "Durante una sigmoidectomía laparoscópica electiva, el cabo colónico proximal llega tenso hacia el promontorio sacro para anastomosarse al recto superior. ¿Cuál es la maniobra técnica prioritaria?",
                    [
                        "Forzar el descenso mediante puntos de tracción serosa hacia el promontorio",
                        "Utilizar una grapadora circular de menor calibre para compensar la tensión",
                        "Movilizar completamente el ángulo esplénico y dividir la vena mesentérica inferior preservando la arcada marginal",
                        "Realizar una anastomosis en dos planos con seda no absorbible",
                    ],
                    2,
                    "Liberar el ángulo esplénico y la vena mesentérica inferior otorga longitud libre de tensión sin comprometer la irrigación de la arcada marginal de Drummond.",
                ),
                preg(
                    "Un paciente de 65 años en día 4 posoperatorio de hemicolectomía izquierda presenta FC 112 lpm, febrícula de 37.9 °C, íleo persistente y PCR de 218 mg/L (día 2 fue 125 mg/L). Está hemodinámicamente estable. ¿Cuál es el paso diagnóstico de elección?",
                    [
                        "TC abdominopélvica con contraste intravenoso y contraste hidrosoluble rectal/oral",
                        "Radiografía simple de abdomen en decúbito y revaloración en 48 horas",
                        "Colonoscopía total con insuflación máxima de aire ambiente",
                        "Repetir PCR aislada al séptimo día antes de solicitar imagen",
                    ],
                    0,
                    "Una PCR ascendente >150 mg/L en día 3–4 con taquicardia obliga a descartar fuga anastomótica de inmediato mediante TC contrastada.",
                ),
                preg(
                    "En una anastomosis colorrectal baja con grapadora circular EEA, se realiza prueba hidroneumática y se observan burbujas en la cara lateral izquierda, aunque ambas donas están completas. ¿Cuál es la conducta correcta?",
                    [
                        "Colocar únicamente un drenaje cerrado y cerrar la pared abdominal",
                        "Ignorar el burbujeo porque las donas circulares están íntegras",
                        "Administrar antibióticos por 14 días sin tocar la anastomosis",
                        "Reforzar el defecto con suturas seromusculares (o rehacer la anastomosis), repetir la prueba hasta negativizarla y considerar ileostomía derivativa",
                    ],
                    3,
                    "Una prueba hidroneumática positiva delata una brecha real que debe corregirse intraoperatoriamente y protegerse antes de salir de quirófano.",
                ),
                preg(
                    "Un paciente operado de resección anterior con ileostomía en asa presenta a las 36 horas un estoma de color violáceo negruzco. Al introducir un tubo de ensayo transparente se observa mucosa oscura y necrótica extendiéndose 5 cm por debajo del plano aponeurótico. ¿Qué conducta procede?",
                    [
                        "Observación expectante con vaselina tópica porque la mucosa siempre se regenera",
                        "Revisión quirúrgica urgente del estoma para resecar el segmento isquémico y confeccionar uno viable",
                        "Cambiar la bolsa recolectora por una barrera convexa y administrar heparina",
                        "Realizar dilatación digital diaria para prevenir estenosis tardía",
                    ],
                    1,
                    "La necrosis estomal que rebasa el plano fascial hacia la cavidad abdominal conlleva alto riesgo de perforación y peritonitis; exige revisión quirúrgica inmediata.",
                ),
                preg(
                    "Una mujer de 54 años con ileostomía en asa reciente acude a urgencias a los 12 días por gasto ileal de 2,800 mL/24 h, mareo ortostático, creatinina 2.1 mg/dL, Na+ 128 mEq/L y Mg2+ 1.2 mg/dL. Refiere beber 3 litros diarios de agua simple y té para calmar la sed. ¿Cuál medida es esencial en su manejo?",
                    [
                        "Aumentar la ingesta libre de agua simple a 5 litros diarios",
                        "Indicar cierre urgente de la ileostomía esa misma noche",
                        "Restringir líquidos hipotónicos, aportar solución de rehidratación oral isotónica, iniciar loperamida e IBP, reponer electrolitos IV y descartar sepsis o C. difficile",
                        "Prescribir laxantes osmóticos suaves para regular el tránsito ileal",
                    ],
                    2,
                    "Los líquidos hipotónicos disparan el efluente de la ileostomía por secreción osmótica de sodio; se requiere suero oral isotónico, frenadores del tránsito (loperamida), IBP y reposición electrolítica.",
                ),
                preg(
                    "¿Cuál es la diferencia fundamental en la técnica de maduración entre una ileostomía terminal y una colostomía terminal?",
                    [
                        "La ileostomía requiere eversión protruyente de 2–3 cm (Brooke), mientras que la colostomía se madura casi plana (0.5–1 cm)",
                        "La colostomía debe protruir 5 cm y la ileostomía debe quedar retraída bajo la piel",
                        "Ambas se dejan sin madurar para que cicatricen por segunda intención",
                        "La ileostomía se exterioriza fuera del músculo recto y la colostomía por la línea media",
                    ],
                    0,
                    "El efluente ileal enzimático requiere un pezón evertido de Brooke de 2–3 cm para proteger la piel, mientras que las heces colónicas toleran maduración plana.",
                ),
                preg(
                    "Han transcurrido 10 semanas desde una resección anterior baja con ileostomía en asa protectora y el paciente está recuperado para reversión del estoma. ¿Qué combinación representa la práctica más segura?",
                    [
                        "Cerrar directamente la ileostomía sin estudios previos y suturar la piel de forma hermética con nylon",
                        "Confirmar integridad anastomótica mediante enema con contraste hidrosoluble y/o endoscopía, realizar anastomosis ileoileal sin tensión y cerrar la piel con técnica en bolsa de tabaco",
                        "Esperar obligatoriamente 2 años antes de considerar cualquier reversión",
                        "Realizar laparotomía media completa siempre, aunque la ileostomía sea en asa",
                    ],
                    1,
                    "Siempre debe confirmarse una anastomosis distal íntegra y permeable antes del cierre, y la técnica cutánea en bolsa de tabaco minimiza la infección del sitio quirúrgico.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R2: anastomosis colorrectal, sospecha de fuga e ileostomía",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Asistes en una resección anterior baja laparoscópica por neoplasia de recto medio a 7 cm del margen anal. Antes de seccionar el colon descendente, notas que el borde tiene discreta palidez bajo luz blanca y que el mesocolon aún queda tenso al descenderlo a la pelvis. ¿Cuál es tu prioridad técnica?",
                        "opciones": [
                            {"t": "Completar la anastomosis con grapadora circular de inmediato para acortar tiempo quirúrgico", "ok": False, "ir": "n1", "fb": "Alto riesgo de fuga: unir tejido con perfusión dudosa y bajo tensión garantiza isquemia de la línea de grapas."},
                            {"t": "Movilizar completamente el ángulo esplénico para eliminar tensión y evaluar la perfusión del cabo proximal con verde de indocianina (ICG) antes de anastomosar", "ok": True, "ir": "n2", "fb": "Excelente criterio R2: aseguras longitud sin tensión y confirmas perfusión microvascular objetiva antes del grapado."},
                            {"t": "Aplicar sellante de fibrina sobre el cabo pálido sin movilizar el ángulo esplénico", "ok": False, "ir": "n1", "fb": "Ningún sellante sustituye la irrigación adecuada ni compensa una anastomosis sometida a tensión mecánica."},
                        ],
                    },
                    "n2": {
                        "texto": "Con el ángulo esplénico liberado y perfusión ICG excelente, disparas la grapadora circular EEA 29 mm obteniendo dos donas completas y prueba hidroneumática negativa. Se decide construir una ileostomía en asa de protección en el punto marcado previamente. ¿Cómo debes confeccionarla?",
                        "opciones": [
                            {"t": "Maduración plana al ras de la piel fuera del borde lateral del músculo recto para mayor comodidad estética", "ok": False, "ir": "n2", "fb": "Error técnico: una ileostomía plana quema la piel peristomal y salir fuera del músculo recto dispara la hernia paraestomal."},
                            {"t": "Exteriorizar a través del vientre del músculo recto con apertura calibrada a 2 dedos y madurar el cabo proximal evertido 2–3 cm con técnica de Brooke", "ok": True, "ir": "n3", "fb": "Técnica impecable: el trayecto transrectal previene herniación y el pezón de Brooke dirige el efluente enzimático dentro de la bolsa."},
                            {"t": "Dejar el asa cerrada sin abrir hasta el quinto día posoperatorio para disminuir contaminación", "ok": False, "ir": "n2", "fb": "Obsoleto y peligroso: la maduración primaria inmediata en quirófano evita serositis, obstrucción y estenosis temprana."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día 5 posoperatorio, el paciente está normotenso (PA 126/78 mmHg), FC 104 lpm, temperatura 38.1 °C, abdomen blando, ileostomía funcionante y PCR que subió de 112 a 188 mg/L. La TC con contraste rectal revela una colección presacra contenida de 4 cm con mínima fuga posterior. ¿Cuál es el manejo indicado?",
                        "opciones": [
                            {"t": "Laparotomía urgente inmediata para desmontar la anastomosis y convertir a procedimiento de Hartmann", "ok": False, "ir": "n3", "fb": "Excesivo: el paciente está hemodinámicamente estable, sin peritonitis difusa y ya cuenta con ileostomía derivativa."},
                            {"t": "Alta hospitalaria con antibióticos orales porque la ileostomía evita cualquier complicación pélvica", "ok": False, "ir": "n3", "fb": "Riesgoso: una colección pélvica de 4 cm requiere control de foco activo para evitar sepsis progresiva o seno crónico."},
                            {"t": "Clasificar como fuga ISREC grado B, iniciar antibióticos IV de amplio espectro y realizar drenaje percutáneo guiado por TC (o transanal/endoscópico) vigilando respuesta clínica", "ok": True, "ir": "fin", "fb": "Manejo óptimo basado en evidencia: controlas el foco séptico pélvico y preservas la anastomosis para futuro cierre del estoma tras comprobación radiológica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste movilización sin tensión, perfusión ICG, construcción correcta de ileostomía de Brooke y manejo escalonado de una fuga anastomótica grado B.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCRS — Clinical Practice Guidelines for Ostomy Surgery (Davis BR et al., Dis Colon Rectum)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35616900/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Use of Bowel Preparation in Elective Colorectal Surgery (Migaly J et al., Dis Colon Rectum)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31306355/"},
                {"nombre": "ERAS Society — Guidelines for Perioperative Care in Elective Colorectal Surgery (Gustafsson UO et al., World J Surg)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30727067/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b3-diverticular-complicada",
            "numero": 2,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Enfermedad diverticular complicada",
            "subtitulo": "Clasificación de Hinchey modificada y WSES, drenaje percutáneo de abscesos, cirugía urgente en peritonitis (Hartmann vs. anastomosis primaria), rol del lavado laparoscópico y manejo electivo",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estadios Hinchey modificados Ia–IV, algoritmo de absceso >=3–4 cm, evidencia DIVA/LADIES entre Hartmann y anastomosis primaria y colonoscopía diferida",
            "preguntaInicial": "Un varón de 61 años sin comorbilidades mayores ingresa con peritonitis difusa y neumoperitoneo por diverticulitis perforada Hinchey III, con PA 118/72 mmHg tras reanimación inicial y sin requerimiento de vasopresores: ¿debemos realizar obligatoriamente un procedimiento de Hartmann o existe evidencia para resección sigmoidea con anastomosis primaria y derivación protectora?",
            "resumen": {
                "intro": "La diverticulitis aguda complicada constituye una de las emergencias colorrectales más frecuentes en la guardia de cirugía general y ha experimentado una transformación radical durante la última década. Del dogma histórico que imponía el procedimiento de Hartmann ante cualquier perforación y la colectomía automática tras dos episodios no complicados, hoy avanzamos hacia un manejo estratificado por tomografía, hemodinámica y evidencia de ensayos aleatorizados como LADIES-DIVA. El cirujano R2 debe dominar la clasificación de Hinchey modificada y WSES, indicar drenaje percutáneo oportuno, elegir con criterio la reconstrucción en peritonitis y planear la colonoscopía diferida y la cirugía electiva.",
                "secciones": [
                    {
                        "titulo": "Clasificación de Hinchey modificada y estratificación WSES por tomografía",
                        "rotulos": [
                            "Hinchey Ia y Ib",
                            "Hinchey II pélvico",
                            "Hinchey III y IV",
                            "Clasificación WSES",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b3-svg-diverticular-complicada",
                            "Estratificación terapéutica de la enfermedad diverticular complicada según Hinchey modificada y guías WSES/ASCRS.",
                        ),
                        "puntos": [
                            "La tomografía abdominopélvica con contraste intravenoso (y rectal si hay duda diagnóstica) es el estándar de oro con sensibilidad y especificidad cercanas al 95–98 % para confirmar diverticulitis complicada y definir su estadio. En la clasificación de Hinchey modificada por Wasvary, el estadio Ia corresponde a inflamación pericólica confinada o flemón sin colección drenable, mientras que el estadio Ib representa un absceso pericólico o mesocólico limitado en vecindad inmediata del sigmoides.",
                            "El estadio Hinchey II define un absceso distante —pélvico, retroperitoneal o interasas— originado por perforación contenida que rebasa el mesocolon sigmoideo pero permanece bloqueado por epiplón o vísceras vecinas. Aunque estos pacientes suelen cursar con fiebre, leucocitosis y dolor localizado intenso, carecen de peritonitis difusa generalizada y habitualmente responden a control de foco no quirúrgico sin necesidad de laparotomía de urgencia.",
                            "Los estadios Hinchey III y IV reflejan perforación libre hacia la cavidad peritoneal y requieren intervención quirúrgica urgente. En Hinchey III existe peritonitis purulenta generalizada (usualmente por rotura de un absceso pericólico o pélvico sin comunicación luminal franca), mientras que Hinchey IV corresponde a peritonitis fecal por perforación macroscópica abierta del colon hacia el peritoneo, con carga bacteriana masiva y mortalidad sustancialmente superior.",
                            "La World Society of Emergency Surgery (WSES) complementa a Hinchey con una clasificación tomográfica pragmática orientada al tratamiento: estadio 0 (no complicada), 1a (burbujas pericólicas <=5 cm sin líquido libre), 1b (absceso <=4 cm), 2a (absceso >4 cm susceptible de drenaje), 2b (gas distante >5 cm), estadio 3 (líquido libre difuso sin gas distante) y estadio 4 (líquido libre difuso con gas distante), facilitando decisiones uniformes desde urgencias.",
                        ],
                    },
                    {
                        "titulo": "Manejo de abscesos diverticulares (Hinchey Ib–II): antibióticos vs. drenaje percutáneo",
                        "rotulos": [
                            "Umbral de 3 a 4 cm",
                            "Antibioticoterapia inicial",
                            "Drenaje guiado por TC",
                            "Criterios de falla",
                        ],
                        "puntos": [
                            "El tamaño y la accesibilidad anatómica del absceso dictan la estrategia inicial en Hinchey Ib y II. Los abscesos pequeños (<3 a 4 cm, especialmente los pericólicos menores de 3 cm) tienen tasas de resolución cercanas al 75–85 % únicamente con antibioticoterapia intravenosa de amplio espectro, reposo intestinal inicial y vigilancia clínica estrecha, evitando un catéter en colecciones donde la aguja conlleva riesgo de perforar asas vecinas.",
                            "El esquema antimicrobiano empírico debe cubrir enterobacterias gramnegativas (Escherichia coli, Klebsiella) y anaerobios (Bacteroides fragilis), empleando combinaciones como ceftriaxona más metronidazol, piperacilina-tazobactam o ertapenem en riesgo de microorganismos productores de betalactamasas de espectro extendido. La duración suele acotarse a 4–7 días tras lograr control adecuado del foco y resolución de fiebre y leucocitosis.",
                            "En abscesos >=3–4 cm (WSES 2a, Hinchey Ib grande o Hinchey II), el drenaje percutáneo guiado por TC o ultrasonido combinado con antibióticos constituye el tratamiento de elección, permitiendo enfriar el proceso agudo, evitar una cirugía urgente con estoma y convertir la resección —si resulta necesaria— en un procedimiento electivo en un solo tiempo. El catéter se retira cuando el gasto es <10–20 mL/24 h, el líquido es seroso y la imagen confirma colapso de la cavidad.",
                            "Cuando el absceso es inaccesible por vía percutánea (por interposición de asas o vasos), es multiloculado o el paciente presenta deterioro séptico persistente pese a 48–72 horas de antibióticos y drenaje correcto, se indica intervención quirúrgica. La salida de materia fecal por el catéter delata una fístula colocutánea de bajo gasto que suele mantenerse drenada hasta permitir resección sigmoidea electiva definitiva una vez resuelta la sepsis.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 68 años estable hemodinámicamente ingresa por dolor en fosa ilíaca izquierda y fiebre de 38.5 °C. La TC muestra diverticulitis sigmoidea con absceso pélvico uniloculado de 5.5 cm sin aire libre difuso ni líquido libre generalizado. ¿Qué estadio Hinchey/WSES tiene y cuál es el tratamiento de primera línea?",
                            "respuesta": "Corresponde a Hinchey II (WSES 2a). El tratamiento de primera línea es reanimación, antibióticos intravenosos contra gramnegativos y anaerobios y drenaje percutáneo guiado por TC del absceso de 5.5 cm.",
                        },
                    },
                    {
                        "titulo": "Peritonitis diverticular (Hinchey III–IV): reanimación y control de foco urgente",
                        "rotulos": [
                            "Reanimación y sepsis",
                            "Neumoperitoneo sin peritonitis",
                            "Principios de resección",
                            "Rol del lavado laparoscópico",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Activación endotelial, fuga capilar y respuesta séptica intraabdominal en la peritonitis diverticular Hinchey III–IV.",
                        ),
                        "puntos": [
                            "Todo paciente con sospecha de peritonitis diverticular generalizada requiere reanimación intensiva inmediata previa al quirófano: cristaloides balanceados dirigidos por metas, corrección de acidosis e hipokalemia, antibióticos intravenosos en la primera hora, sonda vesical para medir gasto urinario y evaluación rápida de riesgo anestésico. Operar sin corregir choque hipovolémico severo incrementa la mortalidad perioperatoria y la isquemia esplácnica.",
                            "Una distinción clínica esencial es el paciente con pequeñas burbujas de aire pericólico o neumoperitoneo mínimo distante (WSES 1a/2b) pero hemodinámicamente estable y sin signos peritoneales difusos: en casos altamente seleccionados con vigilancia hospitalaria estricta, las guías WSES admiten manejo no operatorio con antibióticos IV, reservando la cirugía inmediata ante cualquier empeoramiento del dolor, taquicardia o elevación de reactantes.",
                            "Al realizar cirugía de urgencia por Hinchey III o IV, la resección sigmoidea debe cumplir dos reglas técnicas innegociables para evitar recurrencia: el margen distal debe situarse en el recto superior sano (donde confluyen las tenias colónicas, distal al segmento afectado, nunca en sigmoides engrosado) y el margen proximal debe alcanzar colon blando y bien perfundido, sin necesidad de resecar todos los divertículos no inflamados del colon descendente.",
                            "El lavado peritoneal laparoscópico aislado sin resección en Hinchey III —evaluado en los ensayos SCANDIV, DILALA y LADIES-LOLA— mostró tasas inaceptablemente elevadas de abscesos residuales, sepsis no controlada, cáncer sigmoideo oculto no diagnosticado y reintervenciones urgentes frente a la resección sigmoidea. En consecuencia, las guías ASCRS y WSES no lo recomiendan como práctica estándar, limitándolo a escenarios muy seleccionados con alta experiencia y sin perforación abierta visible.",
                        ],
                    },
                    {
                        "titulo": "Procedimiento de Hartmann frente a resección con anastomosis primaria (DIVA/LADIES)",
                        "rotulos": [
                            "Cuándo indicar Hartmann",
                            "Evidencia DIVA / LADIES",
                            "Ileostomía de protección",
                            "Control de daños abierto",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Estratificación hemodinámica y requerimiento de vasopresores para definir entre Hartmann, control de daños o anastomosis primaria.",
                        ),
                        "puntos": [
                            "El procedimiento de Hartmann (sigmoidectomía con colostomía terminal y cierre del muñón rectal) sigue siendo el estándar más seguro en pacientes hemodinámicamente inestables, con choque séptico que requiere vasopresores, acidosis severa, inmunosupresión profunda, hipoalbuminemia grave, comorbilidad ASA IV o incontinencia fecal previa. Su gran limitación histórica es que entre 30 y 45 % de los pacientes nunca logran reconexión intestinal por la elevada morbimortalidad de revertir una colostomía terminal.",
                            "El brazo DIVA del ensayo aleatorizado multicéntrico LADIES (Lambrichts et al., Lancet Gastroenterol Hepatol 2019), junto con ensayos previos como Oberkofler y Bridoux, demostró que en pacientes hemodinámicamente estables e inmunocompetentes con diverticulitis perforada Hinchey III e incluso Hinchey IV seleccionados, la sigmoidectomía con anastomosis primaria (+/- ileostomía derivativa) ofrece mortalidad y morbilidad a corto plazo comparables al Hartmann, pero una sobrevida libre de estoma a 12 meses drásticamente superior (94.6 % frente a 71.7 %).",
                            "Cuando se opta por resección con anastomosis primaria en el escenario de urgencia contaminada, se exige movilización sin tensión del ángulo esplénico, perfusión impecable de ambos cabos y habitualmente confección de una ileostomía en asa derivativa temporal. Revertir una ileostomía en asa conlleva menor estancia, menor sangrado y mucho menor tasa de complicaciones mayores que desmontar una colostomía de Hartmann y reexplorar una pelvis congelada.",
                            "En el extremo de máxima gravedad —choque séptico refractario, lactato en ascenso, coagulopatía o necesidad de altas dosis de noradrenalina en Hinchey IV— aplica la estrategia de cirugía de control de daños (WSES): resección rápida del segmento perforado con grapadoras dejando cabos cerrados en discontinuidad, lavado peritoneal, abdomen abierto con terapia de presión negativa y reanimación en UCI durante 24–48 horas antes de decidir en la segunda mirada entre anastomosis protegida o estoma definitivo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa un varón de 56 años sano con diverticulitis perforada Hinchey III. En quirófano está normotenso sin vasopresores, con lactato 1.8 mmol/L y colon proximal sano y bien perfundido tras lavar la cavidad. ¿Qué opción quirúrgica respalda la evidencia del ensayo LADIES-DIVA frente al Hartmann clásico?",
                            "respuesta": "Resección sigmoidea hasta recto superior sano con anastomosis colorrectal primaria protegida con ileostomía en asa derivativa: logra mortalidad similar al Hartmann con mucha mayor probabilidad de quedar libre de estoma al año y menor morbilidad al cierre.",
                        },
                    },
                    {
                        "titulo": "Complicaciones crónicas: estenosis y fístulas colovesical o colovaginal",
                        "rotulos": [
                            "Fístula colovesical",
                            "Estudio de fístulas",
                            "Fístula colovaginal",
                            "Estenosis sigmoidea",
                        ],
                        "puntos": [
                            "La inflamación recurrente y los microabscesos pericólicos que drenan hacia órganos vecinos originan fístulas internas en 2 a 5 % de los pacientes con enfermedad diverticular complicada. La más frecuente es la fístula colovesical (~65 % de los casos, predominantemente en varones y mujeres histerectomizadas), caracterizada por neumaturia, fecaluria e infecciones urinarias polimicrobianas recurrentes.",
                            "La TC abdominopélvica con contraste oral o rectal (antes de administrar contraste intravenoso) detecta aire intravesical y engrosamiento de la cúpula vesical adyacente al sigmoides en >90 % de los casos; la cistoscopía visualiza edema bulloso focal y descarta neoplasia vesical, mientras que la colonoscopía es obligatoria para excluir cáncer de colon o enfermedad de Crohn antes de la resección electiva.",
                            "La fístula colovaginal afecta casi exclusivamente a mujeres con antecedente de histerectomía y se manifiesta por salida de gas o heces a través de la cúpula vaginal. El tratamiento quirúrgico definitivo de ambas fístulas consiste en resección electiva del sigmoides afectado con anastomosis colorrectal primaria, separación del órgano blanco (cierre vesical simple si el defecto es visible o solo descompresión con sonda Foley 7–14 días en defectos puntiformes) e interposición de epiplón sano.",
                            "La estenosis fibrosa sigmoidea secundaria a episodios inflamatorios repetidos produce cuadro suboclusivo progresivo y puede resultar radiológicamente indistinguible de un adenocarcinoma estenosante. Si la colonoscopía no logra atravesar la estenosis o las biopsias no excluyen malignidad de manera concluyente, la resección sigmoidea electiva debe realizarse con principios oncológicos completos (ligadura vascular alta y linfadenectomía adecuada).",
                        ],
                    },
                    {
                        "titulo": "Indicaciones de cirugía electiva y colonoscopía diferida de control",
                        "rotulos": [
                            "Abandono regla 2 episodios",
                            "Indicaciones absolutas",
                            "Inmunosuprimidos y calidad",
                            "Colonoscopía 6–8 semanas",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación intestinal combinada, antisepsia cutánea y seguridad quirúrgica en sigmoidectomía electiva laparoscópica.",
                        ),
                        "puntos": [
                            "Las guías ASCRS 2020 y WSES 2020 abandonaron definitivamente la antigua regla de recomendar sigmoidectomía automática tras dos episodios de diverticulitis no complicada o por edad menor de 50 años. Los estudios poblacionales demostraron que la perforación grave suele ocurrir en el primer episodio y que las recurrencias posteriores no aumentan progresivamente el riesgo de perforación libre ni de mortalidad.",
                            "Las indicaciones claras de sigmoidectomía electiva comprenden enfermedad complicada con fístula (colovesical, colovaginal o colocutánea), estenosis sintomática o imposibilidad de descartar neoplasia, y episodios complicados con absceso grande drenado por vía percutánea (especialmente pélvico o multiloculado), donde el riesgo de recurrencia complicada supera 25–40 % y se recomienda discutir resección electiva.",
                            "En pacientes inmunosuprimidos crónicos (trasplantados, esteroides crónicos, quimioterapia o insuficiencia renal crónica avanzada) existe un umbral mucho más bajo para ofrecer cirugía electiva tras un episodio bien recuperado, dado su mayor riesgo de perforación silenciosa y mortalidad urgente. En diverticulitis no complicada recurrente o crónica 'ardiente' (smoldering), la decisión se individualiza en función del deterioro de la calidad de vida (evidencia del ensayo DIRECT).",
                            "Tras todo episodio de diverticulitis complicada (absceso, perforación tratada conservadoramente o flemón intenso) —y en cualquier paciente sin colonoscopía de calidad reciente— debe programarse una colonoscopía completa diferida a las 6–8 semanas una vez resuelta la inflamación aguda. La prevalencia de carcinoma colorrectal oculto tras una diverticulitis complicada ronda el 7–11 %, por lo que omitir este estudio representa un error clínico grave.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Algoritmo terapéutico: Enfermedad diverticular complicada (Hinchey / WSES)",
                    "columnas": ["Estadio Hinchey (WSES)", "Hallazgo en TC / Quirófano", "Tratamiento de elección", "Consideración clave R2"],
                    "filas": [
                        ["Ia (1a)", "Flemón pericólico / burbujas <=5 cm", "Antibióticos IV y observación", "Descartar deterioro en 48–72 h"],
                        ["Ib–II <3–4 cm (1b)", "Absceso pericólico pequeño", "Antibióticos IV exclusivos", "Alta tasa de resolución sin catéter"],
                        ["Ib–II >=3–4 cm (2a)", "Absceso pericólico grande o pélvico", "Antibióticos IV + drenaje percutáneo TC", "Evita cirugía urgente con estoma"],
                        ["III–IV estable (3–4)", "Peritonitis purulenta o fecal", "Sigmoidectomía + anastomosis primaria +/- ileostomía", "Respaldado por ensayo LADIES-DIVA"],
                        ["III–IV inestable / ASA IV", "Choque séptico, vasopresores, inmunosupresión", "Hartmann o cirugía de control de daños", "Priorizar control rápido de sepsis y vida"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar colonoscopía o enema baritado durante la fase aguda de diverticulitis por el alto riesgo de perforación iatrogénica.",
                    "Indicar lavado laparoscópico aislado en peritonitis fecal (Hinchey IV) o como rutina en Hinchey III ignorando las altas tasas de reintervención y cáncer oculto.",
                    "Anastomosar sobre colon sigmoideo distal engrosado en lugar de resecar hasta el recto superior sano, causando recurrencia temprana de diverticulitis.",
                    "Construir una anastomosis primaria en un paciente con choque séptico, vasopresores altos o inmunosupresión severa en vez de realizar Hartmann o control de daños.",
                    "Omitir la colonoscopía diferida a las 6–8 semanas tras un episodio de diverticulitis complicada, dejando pasar un cáncer colorrectal en 7–11 % de los casos.",
                ],
                "perlas": [
                    "El punto de corte práctico para drenaje percutáneo guiado por TC en abscesos diverticulares Hinchey Ib–II es >=3–4 cm.",
                    "En el ensayo LADIES-DIVA, la resección con anastomosis primaria (+/- ileostomía) logró 94.6 % de sobrevida libre de estoma al año frente a 71.7 % del Hartmann.",
                    "El margen distal obligado en toda sigmoidectomía por enfermedad diverticular es el recto superior sano (donde desaparecen las tenias), no la unión rectosigmoidea inflamada.",
                    "No es necesario resecar todos los divertículos no inflamados del colon descendente o transverso durante una sigmoidectomía electiva.",
                    "La neumaturia y fecaluria en un varón con antecedente diverticular obligan a buscar fístula colovesical y descartar cáncer colónico antes de operar.",
                    "La prevalencia de adenocarcinoma colorrectal oculto tras una diverticulitis complicada alcanza 7–11 %: siempre programa colonoscopía diferida a las 6–8 semanas.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al segundo tema del Bloque 3: enfermedad diverticular complicada. Aquí integramos la clasificación Hinchey modificada y WSES con la evidencia actual para decidir cuándo drenar, cuándo resecar con anastomosis primaria y cuándo hacer un Hartmann.",
                "puentes": [
                    "Empecemos delimitando con precisión los estadios Hinchey Ia a IV y la escala tomográfica WSES que guían la guardia.",
                    "En segundo término revisaremos el umbral de 3 a 4 centímetros que separa el manejo antibiótico exclusivo del drenaje percutáneo guiado por TC.",
                    "Luego pasaremos a la urgencia quirúrgica en Hinchey III y IV, las reglas técnicas de resección y por qué el lavado laparoscópico tiene un rol muy restringido.",
                    "En la cuarta sección confrontaremos el procedimiento de Hartmann frente a la anastomosis primaria protegida a la luz del ensayo LADIES-DIVA.",
                    "Después abordaremos las complicaciones crónicas como fístulas colovesicales, colovaginales y estenosis que simulan cáncer.",
                    "Finalizaremos actualizando las indicaciones de colectomía electiva y la obligación de realizar colonoscopía diferida a las 6–8 semanas.",
                ],
                "cierre": "El manejo moderno de la diverticulitis complicada reemplaza dogmas rígidos por estratificación precisa: drenar abscesos accesibles, personalizar la cirugía urgente según la fisiología y nunca olvidar la colonoscopía diferida.",
            },
            "tarjetas": [
                card("En la clasificación de Hinchey modificada, ¿qué diferencia a los estadios Ia, Ib y II?", "Ia es inflamación pericólica/flemón sin absceso; Ib es absceso pericólico o mesocólico limitado; II es absceso distante pélvico, retroperitoneal o interasas."),
                card("¿Qué distingue a Hinchey III de Hinchey IV en la diverticulitis perforada?", "Hinchey III corresponde a peritonitis purulenta generalizada (usualmente sin perforación abierta visible), mientras que Hinchey IV es peritonitis fecal por perforación libre del colon."),
                card("¿Cuál es el umbral de tamaño de absceso diverticular Hinchey Ib–II para indicar drenaje percutáneo guiado por TC?", "Abscesos >=3–4 cm (WSES 2a) se tratan con antibióticos IV más drenaje percutáneo guiado por TC; los <3 cm suelen resolverse solo con antibióticos IV."),
                card("¿Cuál fue el resultado principal del brazo DIVA del ensayo aleatorizado LADIES en diverticulitis perforada Hinchey III–IV?", "En pacientes hemodinámicamente estables, la resección sigmoidea con anastomosis primaria (+/- ileostomía) logró mortalidad similar al Hartmann pero mayor sobrevida libre de estoma a 12 meses (94.6 % vs. 71.7 %)."),
                card("¿En qué pacientes con diverticulitis perforada Hinchey III–IV sigue siendo preferible el procedimiento de Hartmann o control de daños?", "En inestabilidad hemodinámica, choque séptico con vasopresores, inmunosupresión severa, comorbilidad ASA IV, desnutrición grave o incontinencia fecal previa."),
                card("¿Por qué las guías ASCRS y WSES no recomiendan el lavado laparoscópico aislado como manejo estándar en Hinchey III?", "Porque los ensayos aleatorizados (SCANDIV, LADIES-LOLA) demostraron mayores tasas de abscesos residuales, sepsis persistente, reintervenciones urgentes y neoplasias sigmoideas no detectadas."),
                card("¿Cuál es el margen anatómico distal obligatorio durante una sigmoidectomía por enfermedad diverticular?", "El recto superior sano (donde confluyen las tenias colónicas); anastomosar sobre sigmoides distal remanente multiplica la recurrencia de diverticulitis."),
                card("¿Qué tríada clínica sugiere una fístula colovesical secundaria a enfermedad diverticular complicada?", "Neumaturia, fecaluria e infecciones de vías urinarias polimicrobianas recurrentes, más frecuente en varones y mujeres histerectomizadas."),
                card("¿Cómo se maneja el defecto vesical al resecar una fístula colovesical diverticular electiva?", "Tras resecar el sigmoides y separar la vejiga, los defectos pequeños se descomprimen con sonda Foley 7–14 días (o cierre primario en defectos grandes) interponiendo epiplón."),
                card("¿Por qué las guías ASCRS 2020 abandonaron la recomendación automática de cirugía electiva tras dos episodios de diverticulitis no complicada?", "Porque los episodios recurrentes no incrementan progresivamente el riesgo de perforación ni mortalidad; hoy la cirugía electiva se individualiza por complicaciones, inmunosupresión o calidad de vida."),
                card("¿En qué plazo y con qué objetivo debe realizarse una colonoscopía diferida tras un episodio de diverticulitis complicada?", "A las 6–8 semanas de resuelto el cuadro agudo para descartar cáncer colorrectal oculto, cuya prevalencia en diverticulitis complicada es de 7–11 %."),
                card("¿Cuál es la estrategia de cirugía de control de daños recomendada por WSES en Hinchey IV con choque séptico refractario?", "Resección rápida del sigmoides perforado dejando cabos cerrados en discontinuidad, lavado, abdomen abierto con presión negativa y reevaluación en 24–48 h tras estabilizar en UCI."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 59 años ingresa por diverticulitis aguda con fiebre de 38.4 °C, signos vitales estables y abdomen blando con dolor localizado en hipogastrio. La TC revela un absceso pélvico uniloculado de 5.2 cm sin neumoperitoneo libre. ¿Cuál es la conducta inicial de elección?",
                    [
                        "Antibióticos intravenosos de amplio espectro más drenaje percutáneo guiado por TC",
                        "Procedimiento de Hartmann urgente por laparotomía media",
                        "Lavado peritoneal laparoscópico sin resección intestinal",
                        "Colonoscopía diagnóstica de urgencia en las primeras 24 horas",
                    ],
                    0,
                    "En abscesos diverticulares Hinchey II >=3–4 cm en paciente estable, el drenaje percutáneo guiado por TC más antibióticos IV es el estándar de oro.",
                ),
                preg(
                    "Una mujer de 64 años sin comorbilidades graves presenta diverticulitis perforada Hinchey III. En quirófano se encuentra hemodinámicamente estable sin vasopresores, con tejido colónico viable tras lavado exhaustivo. Según el ensayo LADIES-DIVA y las guías WSES/ASCRS, ¿cuál es la opción quirúrgica preferida?",
                    [
                        "Colostomía transversa en asa sin resecar el sigmoides",
                        "Resección sigmoidea hasta recto superior sano con anastomosis primaria y consideración de ileostomía en asa protectora",
                        "Cierre simple de la perforación con parche de epiplón únicamente",
                        "Lavado laparoscópico aislado sin resección colónica",
                    ],
                    1,
                    "En pacientes estables seleccionados con Hinchey III, la resección con anastomosis primaria (+/- ileostomía) ofrece mortalidad equivalente al Hartmann y mayor sobrevida libre de estoma al año.",
                ),
                preg(
                    "Un paciente de 78 años trasplantado renal con choque séptico (noradrenalina a 0.35 µg/kg/min, lactato 5.6 mmol/L) es operado de urgencia hallándose peritonitis fecal generalizada (Hinchey IV). ¿Cuál es la estrategia quirúrgica más apropiada?",
                    [
                        "Anastomosis colorrectal primaria sin derivación para evitar un estoma",
                        "Lavado laparoscópico y colocación de drenajes cerrados únicamente",
                        "Procedimiento de Hartmann o resección en control de daños con abdomen abierto y reanimación en UCI",
                        "Colectomía total con ileorrectoanastomosis primaria",
                    ],
                    2,
                    "La inestabilidad con vasopresores altos, acidosis e inmunosupresión contraindican una anastomosis primaria; corresponde Hartmann o cirugía de control de daños.",
                ),
                preg(
                    "Durante una sigmoidectomía electiva por diverticulitis recurrente, ¿qué detalle técnico es determinante para prevenir la recurrencia posoperatoria de la enfermedad diverticular?",
                    [
                        "Resecar todo el colon que presente divertículos, llegando frecuentemente hasta el ciego",
                        "Realizar ligadura proximal obligatoria de la arteria mesentérica superior",
                        "Conservar siempre 8 cm de colon sigmoideo distal para facilitar la anastomosis",
                        "Establecer el margen distal de resección en el recto superior sano donde confluyen las tenias colónicas",
                    ],
                    3,
                    "Dejar sigmoides distal remanente es el principal factor técnico asociado a diverticulitis recurrente; el margen distal debe ubicarse en el recto superior sano.",
                ),
                preg(
                    "Un paciente de 66 años acude a consulta por neumaturia e infecciones urinarias recurrentes tras dos episodios previos de diverticulitis. La TC con contraste rectal demuestra gas en la vejiga y engrosamiento de la cúpula vesical adherida al sigmoides. ¿Qué estudio preoperatorio es indispensable antes de la cirugía electiva?",
                    [
                        "Colonoscopía completa (y cistoscopía) para descartar neoplasia colónica o vesical oculta",
                        "Enema baritado a alta presión para medir el diámetro exacto del trayecto",
                        "Laparoscopía exploradora de urgencia en la misma noche",
                        "Biopsia transrectal prostática sistemática",
                    ],
                    0,
                    "Antes de operar electivamente una fístula colovesical se requiere colonoscopía para excluir carcinoma de colon o enfermedad de Crohn y cistoscopía para descartar neoplasia vesical.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes tiene una indicación más sólida de sigmoidectomía electiva según las guías ASCRS 2020?",
                    [
                        "Varón sano de 44 años con un único episodio de diverticulitis no complicada resuelto ambulatoriamente",
                        "Paciente trasplantado renal inmunosuprimido que acaba de recuperarse de un episodio de diverticulitis complicada con absceso drenado",
                        "Mujer de 72 años con diverticulosis incidental asintomática en colonoscopía de tamizaje",
                        "Varón sano de 55 años con dos episodios leves no complicados separados por 6 años y excelente calidad de vida",
                    ],
                    1,
                    "Los inmunosuprimidos y los pacientes tras diverticulitis complicada con absceso drenado presentan alto riesgo de recurrencia grave y mortalidad urgente, justificando discutir colectomía electiva.",
                ),
                preg(
                    "Una mujer de 62 años fue tratada exitosamente con antibióticos IV y drenaje percutáneo de un absceso diverticular pericólico de 4.5 cm (Hinchey Ib). Al egresar completamente asintomática, ¿qué seguimiento es obligatorio?",
                    [
                        "Ningún estudio endoscópico si la TC inicial describió divertículos típicos",
                        "Sigmoidoscopía rígida inmediata al día siguiente del retiro del catéter",
                        "Colonoscopía completa diferida a las 6–8 semanas para descartar cáncer colorrectal oculto",
                        "Repetir antibióticos orales mensualmente durante un año",
                    ],
                    2,
                    "Tras diverticulitis complicada la tasa de cáncer colorrectal oculto es de 7–11 %; debe realizarse colonoscopía completa a las 6–8 semanas cuando haya cedido la inflamación.",
                ),
                preg(
                    "En la clasificación tomográfica WSES de diverticulitis aguda, ¿a qué estadio corresponde un absceso pericólico o pélvico mayor de 4 cm sin líquido ni aire libre difuso?",
                    [
                        "Estadio WSES 0",
                        "Estadio WSES 1a",
                        "Estadio WSES 4",
                        "Estadio WSES 2a",
                    ],
                    3,
                    "En WSES, el estadio 1b agrupa abscesos <=4 cm y el estadio 2a agrupa abscesos >4 cm susceptibles de drenaje percutáneo guiado por imagen.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R2: escalamiento terapéutico en diverticulitis complicada",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a un varón de 60 años previamente sano con 48 horas de dolor en fosa ilíaca izquierda y fiebre de 38.6 °C. Signos vitales: PA 128/76 mmHg, FC 96 lpm, abdomen doloroso en cuadrante inferior izquierdo sin rigidez difusa. La TC contrastada informa diverticulitis sigmoidea con absceso pélvico uniloculado de 4.8 cm, sin líquido libre difuso. ¿Qué conducta eliges?",
                        "opciones": [
                            {"t": "Laparotomía urgente inmediata con procedimiento de Hartmann", "ok": False, "ir": "n1", "fb": "Sobretatamiento: en Hinchey II estable con absceso accesible, la cirugía urgente conlleva mayor morbimortalidad y tasa de estoma innecesaria."},
                            {"t": "Hospitalizar, iniciar antibióticos IV de amplio espectro y solicitar drenaje percutáneo guiado por TC del absceso de 4.8 cm", "ok": True, "ir": "n2", "fb": "Conducta de elección (Hinchey II / WSES 2a): controlas el foco séptico evitando laparotomía urgente."},
                            {"t": "Egreso a domicilio con antibióticos orales y colonoscopía en 72 horas", "ok": False, "ir": "n1", "fb": "Peligroso: un absceso de 4.8 cm requiere hospitalización y drenaje, y la colonoscopía aguda conlleva alto riesgo de perforación."},
                        ],
                    },
                    "n2": {
                        "texto": "Veinticuatro horas después, antes de poder retirar el catéter, el paciente empeora súbitamente con dolor generalizado, abdomen en madera, FC 108 lpm, PA 116/70 mmHg tras 1 L de cristaloides y lactato 2.1 mmol/L. En laparoscopía diagnóstica se confirma peritonitis purulenta generalizada (Hinchey III) por rotura del absceso; permanece normotenso sin vasopresores. ¿Qué procedimiento eliges?",
                        "opciones": [
                            {"t": "Realizar únicamente lavado peritoneal laparoscópico y dejar dos drenajes sin resecar el sigmoides", "ok": False, "ir": "n2", "fb": "Evidencia en contra (SCANDIV/LADIES-LOLA): el lavado aislado se asocia a altas tasas de sepsis residual, reoperaciones y cáncer oculto."},
                            {"t": "Sigmoidectomía hasta recto superior sano con anastomosis colorrectal primaria protegida con ileostomía en asa derivativa", "ok": True, "ir": "n3", "fb": "Decisión excelente basada en LADIES-DIVA: paciente estable e inmunocompetente que logra máxima probabilidad de quedar libre de estoma."},
                            {"t": "Colostomía transversa de descarga sin resecar el colon perforado", "ok": False, "ir": "n2", "fb": "Obsoleto: deja el foco séptico perforado in situ perpetuando la peritonitis."},
                        ],
                    },
                    "n3": {
                        "texto": "El paciente evoluciona favorablemente y egresa al día 7 con ileostomía funcionante y patología que reporta diverticulitis perforada benigna. ¿Qué paso es imprescindible antes de revertir la ileostomía en 8–12 semanas?",
                        "opciones": [
                            {"t": "Cerrar la ileostomía directamente a los 14 días sin estudios previos", "ok": False, "ir": "n3", "fb": "Riesgoso: requiere maduración de adherencias (8–12 semanas) y comprobación previa de la anastomosis distal."},
                            {"t": "Mantener la ileostomía de por vida porque el paciente tuvo Hinchey III", "ok": False, "ir": "n3", "fb": "Justamente la ventaja del abordaje DIVA es la alta tasa de reversión segura en pacientes recuperados."},
                            {"t": "Realizar enema con contraste hidrosoluble y evaluación endoscópica/colonoscopía del colon remanente para confirmar anastomosis íntegra y descartar lesiones sincrónicas antes del cierre", "ok": True, "ir": "fin", "fb": "Protocolo completo y seguro: garantizas una anastomosis sin fuga ni estenosis y un colon libre de neoplasia sincrónica antes de restaurar el tránsito."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Aplicaste el algoritmo WSES/ASCRS desde el drenaje percutáneo en Hinchey II hasta la resección con anastomosis primaria protegida en Hinchey III estable.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES — 2020 Update of Guidelines for the Management of Acute Colonic Diverticulitis in the Emergency Setting (Sartelli M et al., World J Emerg Surg)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32377055/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Treatment of Left-Sided Colonic Diverticulitis (Hall J et al., Dis Colon Rectum)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32446175/"},
                {"nombre": "LADIES Trial (DIVA arm) — Hartmann's Procedure vs. Sigmoidectomy with Primary Anastomosis for Perforated Diverticulitis (Lambrichts DPV et al., Lancet Gastroenterol Hepatol)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31182372/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b3-isquemia-mesenterica",
            "numero": 3,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Isquemia mesentérica aguda y crónica",
            "subtitulo": "Cuatro etiologías de isquemia mesentérica aguda, angio-TC trifásica, revascularización antes de resección, cirugía de control de daños con second look y manejo de isquemia crónica",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Embolia y trombosis de AMS, TVM y NOMI, algoritmo de angio-TC trifásica, revascularización Fogarty/endovascular, second look 24–48 h y angina abdominal",
            "preguntaInicial": "Un varón de 74 años con fibrilación auricular mal anticoagulada acude con 4 horas de dolor abdominal periumbilical súbito 10/10, vómito y evacuación diarreica, pero a la exploración el abdomen está blando y sin rebote, con lactato aún en 2.0 mmol/L: ¿por qué debes solicitar de inmediato una angio-TC trifásica y en qué orden ejecutas la revascularización frente a la resección intestinal?",
            "resumen": {
                "intro": "La isquemia mesentérica aguda (IMA) es una emergencia vascular con mortalidad del 50–70 % cuando se diagnostica tras instaurado el infarto transmural, pero salvable si el cirujano sospecha el cuadro antes de aparecer signos peritoneales o acidosis láctica severa. La clave reside en diferenciar sus cuatro etiologías, indicar angio-TC trifásica inmediata y aplicar el principio de revascularizar primero y resecar después, junto con control de daños y second look a las 24–48 h, además de reconocer oportunamente la isquemia mesentérica crónica.",
                "secciones": [
                    {
                        "titulo": "Las cuatro etiologías de la isquemia mesentérica aguda y su perfil clínico",
                        "rotulos": [
                            "Embolia de AMS (~50 %)",
                            "Trombosis arterial aguda",
                            "Trombosis venosa mesentérica",
                            "Isquemia no oclusiva (NOMI)",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b3-svg-isquemia-mesenterica",
                            "Mapa diagnóstico y terapéutico de las cuatro etiologías de isquemia mesentérica aguda y la isquemia crónica.",
                        ),
                        "puntos": [
                            "La embolia arterial mesentérica superior (~45–50 % de las IMA) suele tener origen cardiaco (fibrilación auricular, trombo mural postinfarto, valvulopatías o endocarditis). El émbolo se impacta clásicamente en la arteria mesentérica superior (AMS) a 3–8 cm de su origen, distal a la arteria cólica media, respetando yeyuno proximal y colon transverso; produce dolor abdominal súbito y extremo desproporcionado a una exploración física inicialmente blanda.",
                            "La trombosis arterial mesentérica (15–25 %) ocurre sobre aterosclerosis crónica severa en el ostium o primeros 2 cm de la AMS (frecuentemente con afectación celíaca). Su inicio puede ser más insidioso por colaterales previas, con antecedente de angina abdominal y pérdida ponderal, pero al trombosarse causa isquemia extensa desde el ángulo de Treitz hasta el colon transverso.",
                            "La trombosis venosa mesentérica (TVM, 5–15 %) compromete la vena mesentérica superior o porta en estados protrombóticos (factor V Leiden, protrombina G20210A, déficit de proteína C/S o antitrombina, neoplasias JAK2, cirrosis, pancreatitis o sepsis). Cursa de forma subaguda con dolor sordo, ascitis y edema parietal, siendo su tratamiento inicial la anticoagulación sistémica.",
                            "La isquemia mesentérica no oclusiva (NOMI, ~20 %) resulta de vasoconstricción esplácnica intensa sin trombo oclusivo, por choque cardiogénico, hipovolemia, cirugía cardiaca, diálisis hipotensiva o vasopresores alfa (noradrenalina, vasopresina) y digoxina. El manejo es hemodinámico —corregir bajo gasto, retirar vasoconstrictores y valorar papaverina intraarterial— operando solo ante necrosis transmural.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico temprano: angio-TC trifásica y falacias de los marcadores de laboratorio",
                        "rotulos": [
                            "Angio-TC trifásica estándar",
                            "Hallazgos vasculares y pared",
                            "Limitaciones del lactato",
                            "Errores diagnósticos críticos",
                        ],
                        "puntos": [
                            "La angiografía por tomografía computarizada (angio-TC) trifásica con cortes finos (<=1 mm) constituye el estándar diagnóstico de oro (sensibilidad y especificidad >93–96 %) y nunca debe retrasarse por elevación aislada de creatinina sérica, pues la nefrotoxicidad por contraste es secundaria frente a la mortalidad de un infarto intestinal no diagnosticado. Sus tres fases —sin contraste, arterial precoz y venosa portal— permiten identificar calcificaciones ostiales, defectos de llenado en AMS o VMS y evaluar el realce mucoso intestinal.",
                            "En la angio-TC se distinguen hallazgos vasculares directos (émbolo con signo del menisco distal al origen de la AMS, trombosis ostial calcificada, trombo en vena mesentérica superior o vasoespasmo difuso 'en rosario' en NOMI) y signos parietales de sufrimiento intestinal: adelgazamiento 'en papel' o engrosamiento edematoso, hiporrealce mucoso, ingurgitación mesentérica, neumatosis intestinal y gas venoso portomesentérico (signos de infarto avanzado).",
                            "No existe ningún biomarcador sérico lo suficientemente sensible ni específico para descartar IMA temprana. La leucocitosis marcada, la hemoconcentración, la acidosis metabólica con brecha aniónica elevada y la hiperlactatemia (>2–4 mmol/L) reflejan hipoperfusión avanzada o necrosis transmural ya instaurada; esperar a que suba el lactato o aparezca rebote abdominal para pedir una angio-TC condena al paciente a resección masiva o fallecimiento.",
                            "Los errores diagnósticos clásicos que el R2 debe erradicar incluyen confundir la diarrea sanguinolenta inicial con gastroenteritis infecciosa, administrar contraste oral positivo (que oscurece los vasos mesentéricos y retrasa la tomografía) o confiar en una radiografía simple de abdomen normal. Ante cualquier adulto mayor con cardiopatía embolígena y dolor abdominal intenso con abdomen blando, el algoritmo exige angio-TC trifásica inmediata.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 78 años con fibrilación auricular sin anticoagulación consulta a las 3 horas de dolor abdominal súbito 9/10. El abdomen está blando sin defensa, los leucocitos son 14,200/µL, lactato 1.7 mmol/L y creatinina 1.9 mg/dL. ¿Cuál es la decisión diagnóstica inmediata?",
                            "respuesta": "Solicitar angio-TC abdominal trifásica inmediata con contraste IV (sin contraste oral) pese a la creatinina de 1.9 mg/dL y el lactato normal: el lactato normal no descarta IMA temprana y la ventana terapéutica salvable dura pocas horas.",
                        },
                    },
                    {
                        "titulo": "Reanimación inicial, anticoagulación sistémica y manejo específico de TVM y NOMI",
                        "rotulos": [
                            "Reanimación y descompresión",
                            "Heparina y antibióticos IV",
                            "Manejo de TVM aguda",
                            "Manejo de NOMI grave",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Interacción entre bajo gasto cardiaco, vasopresores, perfusión esplácnica y reanimación dirigida en IMA y NOMI.",
                        ),
                        "puntos": [
                            "Al establecer la sospecha firme o confirmación por angio-TC, se inicia inmediatamente reanimación con cristaloides balanceados para restaurar precarga y perfusión esplácnica, descompresión con sonda nasogástrica, corrección de acidosis metabólica e hiperkalemia, y tipificación sanguínea. Deben evitarse en la medida de lo posible vasopresores vasoconstrictores puros (vasopresina, fenilefrina); si se requiere soporte presor, se prefieren dobutamina o dosis mínimas tituladas de noradrenalina una vez optimizada la volemia.",
                            "Salvo hemorragia activa incontrolable, se administra de inmediato heparina no fraccionada intravenosa (bolo de 80 U/kg seguido de infusión continua titulada por TTPa) para frenar la propagación distal del trombo en las arcadas mesentéricas. Asimismo, se inician antibióticos intravenosos de amplio espectro cubriendo gramnegativos y anaerobios desde el diagnóstico, pues la isquemia mucosa rompe tempranamente la barrera epitelial y desencadena translocación bacteriana masiva.",
                            "En la trombosis venosa mesentérica (TVM) sin signos peritoneales ni necrosis intestinal en TC, la anticoagulación terapéutica inmediata con heparina no fraccionada (y posterior transición a anticoagulación oral durante al menos 3–6 meses o indefinida según trombofilia) logra resolución sin cirugía en más del 80 % de los pacientes. La trombólisis dirigida por catéter o trombectomía mecánica endovascular se reservan para deterioro progresivo sin infarto transmural, mientras que la peritonitis obliga a laparotomía y resección.",
                            "En la isquemia mesentérica no oclusiva (NOMI), la prioridad es revertir el estado de bajo gasto cardiaco, suspender fármacos vasoconstrictores o digitálicos y corregir arritmias o sepsis subyacente. Si persiste vasoespasmo severo confirmado en angiografía sin peritonitis franca, la infusión selectiva intraarterial de papaverina (30–60 mg/h) o prostaglandina E1 en la AMS puede revertir la isquemia; la laparotomía solo se indica ante signos clínicos o tomográficos de necrosis transmural.",
                        ],
                    },
                    {
                        "titulo": "Revascularización endovascular frente a abierta: revascularizar antes de resecar",
                        "rotulos": [
                            "Principio revascularizar primero",
                            "Terapia endovascular precoz",
                            "Embolectomía Fogarty abierta",
                            "Bypass mesentérico retrógrado",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Cascada de isquemia-reperfusión, lesión endotelial microvascular y translocación bacteriana en la revascularización mesentérica.",
                        ),
                        "puntos": [
                            "El principio técnico central en la IMA arterial oclusiva es restaurar el flujo de la AMS ANTES de resecar intestino de viabilidad dudosa (salvo asas perforadas que se controlan rápido con grapadoras). Tras reperfundir y esperar 15–30 minutos con compresas tibias, asas inicialmente cianóticas suelen recuperar color y vitalidad, salvando longitud de intestino delgado.",
                            "En pacientes sin peritonitis ni necrosis transmural en angio-TC, la estrategia 'endovascular primero' (WSES 2022 y ESVS) mediante tromboaspiración, trombólisis dirigida o stent ostial reduce morbimortalidad frente a cirugía abierta exclusiva. En trombosis ostial con peritonitis, el abordaje híbrido con stent retrógrado abierto de AMS (ROAMS) permite revascularizar rápido sin prótesis en campo contaminado.",
                            "Ante laparotomía inmediata por embolia de AMS, se expone su tronco en la raíz del mesocolon transverso (borde inferior pancreático), se controla proximal y distalmente y se realiza arteriotomía transversa (o longitudinal con parche venoso si hay aterosclerosis) para efectuar embolectomía con catéter balón de Fogarty (3–4 Fr distal y 4–5 Fr proximal) hasta lograr flujo anterógrado vigoroso y reflujo distal.",
                            "Si existe trombosis ostial calcificada no franqueable por Fogarty ni stent retrógrado, se construye un bypass mesentérico —habitualmente retrógrado desde ilíaca común derecha o aorta infrarrenal hacia AMS distal en C suave—, empleando vena safena magna autóloga en campo contaminado para evitar infección del injerto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparotomía urgente por embolia de la AMS, encuentras 60 cm de íleon medio francamente necrótico y 180 cm de yeyuno-íleon adyacente violáceo de viabilidad dudosa. ¿Cuál es la secuencia técnica obligatoria?",
                            "respuesta": "Primero revascularizar la AMS (embolectomía con Fogarty) y reevaluar con compresas tibias tras 15–30 min antes de resecar el intestino marginal; solo se resecan los 60 cm inequívocamente necróticos, dejando los cabos cerrados en discontinuidad y programando second look en 24–48 h.",
                        },
                    },
                    {
                        "titulo": "Evaluación de viabilidad intestinal, control de daños y laparotomía de segunda mirada",
                        "rotulos": [
                            "Evaluación de viabilidad",
                            "Intestino en discontinuidad",
                            "Second look a las 24–48 h",
                            "Prevención intestino corto",
                        ],
                        "puntos": [
                            "Una vez restaurado el flujo arterial, la evaluación clínica de viabilidad —color rosado, peristalsis espontánea o provocada, pulsos en vasos rectos y sangrado arterial en bordes— puede complementarse con Doppler portátil sobre el borde antimesentérico, fluoresceína intravenosa bajo lámpara de Wood o angiografía por fluorescencia con verde de indocianina (ICG). Incluso así, el límite entre isquemia reversible e infarto mucoso progresivo suele definirse con certeza solo horas después de la reperfusión.",
                            "Confeccionar una anastomosis primaria durante la cirugía índice de isquemia mesentérica aguda se asocia a tasas inaceptablemente altas de dehiscencia por extensión tardía de la isquemia y síndrome de reperfusión. Por ello, las guías WSES 2022 recomiendan el protocolo de cirugía de control de daños: resecar únicamente los segmentos francamente necróticos o perforados, dejar los cabos intestinales grapados en discontinuidad dentro del abdomen y cerrar temporalmente la pared con terapia de presión negativa (abdomen abierto).",
                            "La laparotomía programada de segunda mirada (second look) entre las 24 y 48 horas siguientes —tras reanimación intensiva en UCI, optimización hemodinámica y corrección de acidosis— permite demarcar definitivamente el tejido inviable, detectar trombosis precoz del vaso revascularizado y definir con seguridad si corresponde reconstrucción con anastomosis primaria o confección de estomas, cerrando entonces la pared abdominal.",
                            "Preservar la máxima longitud posible de intestino delgado viable resulta vital para evitar el síndrome de intestino corto dependiente de nutrición parenteral total de por vida (riesgo crítico cuando queda <100 cm de intestino delgado sin colon o <50–60 cm con colon en continuidad). En pacientes con necrosis masiva irreversible de todo el intestino delgado y colon derecho (especialmente ancianos con falla multiorgánica), el cirujano debe reconocer la futilidad terapéutica y orientar medidas de confort junto con la familia.",
                        ],
                    },
                    {
                        "titulo": "Isquemia mesentérica crónica: presentación clínica, diagnóstico y revascularización",
                        "rotulos": [
                            "Tríada clínica clásica",
                            "Territorios y colaterales",
                            "Diagnóstico no invasivo",
                            "Endovascular vs. bypass",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Evaluación de desnutrición severa por sitofobia y rehabilitación nutricional segura en isquemia mesentérica crónica.",
                        ),
                        "puntos": [
                            "La isquemia mesentérica crónica (IMC) se debe en >90 % de los casos a aterosclerosis avanzada que compromete al menos dos de los tres troncos viscerales principales (tronco celíaco, arteria mesentérica superior y arteria mesentérica inferior), pues la rica red colateral (arcada pancreatoduodenal, arco de Riolano y arteria marginal de Drummond) suele compensar la estenosis aislada de un único vaso.",
                            "La presentación clásica consiste en angina abdominal: dolor epigástrico o periumbilical tipo cólico que aparece 30 a 60 minutos después de comer y cede en 1–2 horas conforme disminuye la demanda metabólica posprandial. Por miedo al dolor el paciente desarrolla sitofobia, fracciona al mínimo sus comidas y sufre pérdida ponderal severa con caquexia, lo que con frecuencia obliga a descartar previamente una neoplasia gastrointestinal mediante endoscopía y tomografía.",
                            "El diagnóstico se establece con ultrasonido Doppler dúplex mesentérico en ayuno (velocidad sistólica pico >275 cm/s en AMS o >200 cm/s en tronco celíaco sugiere estenosis >=70 %) y se confirma con angio-TC de alta resolución para planificar la anatomía de revascularización. En pacientes asintomáticos con estenosis incidental no está indicada la intervención profiláctica, salvo escenarios excepcionales de oclusión severa de los tres troncos.",
                            "En la IMC sintomática, las guías ESVS y SVS 2021 recomiendan la revascularización endovascular (angioplastia con colocación de stent cubierto o balón-expandible en la AMS como vaso objetivo prioritario) como tratamiento de primera línea por su baja morbilidad y rápida recuperación, incluso en pacientes desnutridos. La cirugía abierta (bypass aortomesentérico anterógrado o retrógrado) ofrece mayor permeabilidad a largo plazo y se reserva para anatomías no aptas para stent (oclusiones largas muy calcificadas), fracaso endovascular recurrente o pacientes jóvenes de bajo riesgo quirúrgico.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen comparativo: Cuatro etiologías de Isquemia Mesentérica Aguda",
                    "columnas": ["Etiología (Frecuencia)", "Perfil típico", "Hallazgo clave angio-TC", "Tratamiento prioritario"],
                    "filas": [
                        ["Embolia AMS (~50 %)", "FA, dolor súbito desproporcionado", "Defecto de llenado 3–8 cm distal al ostium", "Heparina + revascularización (endovascular/Fogarty) + second look"],
                        ["Trombosis arterial (15–25 %)", "Aterosclerosis, angina previa", "Oclusión calcificada en ostium de AMS", "Heparina + stent/ROAMS o bypass venoso + second look"],
                        ["TVM (5–15 %)", "Trombofilia, cirrosis, dolor subagudo", "Trombo en VMS/porta + edema parietal", "Anticoagulación sistémica IV; cirugía solo si necrosis"],
                        ["NOMI (~20 %)", "Choque, UCI, vasopresores", "Vasoespasmo difuso sin trombo oclusivo", "Optimizar gasto, retirar vasopresores, papaverina IA"],
                    ],
                },
                "banderas_rojas": [
                    "Descartar isquemia mesentérica aguda porque el abdomen está blando o el lactato sérico inicial es normal: ambos se alteran solo en fase tardía de infarto.",
                    "Retrasar la angio-TC trifásica por miedo a nefropatía por contraste o por esperar tránsito de contraste oral positivo.",
                    "Resecar grandes segmentos de intestino de viabilidad dudosa ANTES de revascularizar la arteria mesentérica superior, provocando síndrome de intestino corto evitable.",
                    "Realizar anastomosis intestinal primaria en la laparotomía índice de isquemia mesentérica aguda en vez de control de daños con second look a las 24–48 h.",
                    "Utilizar prótesis vasculares sintéticas (Dacron/PTFE) en un campo abdominal contaminado por necrosis intestinal cuando se dispone de vena safena autóloga.",
                    "Indicar anticoagulación insuficiente o laparotomía innecesaria de primera línea en una trombosis venosa mesentérica sin signos peritoneales ni necrosis en TC.",
                ],
                "perlas": [
                    "Dolor abdominal severo desproporcionado a una exploración física inicialmente benigna en un paciente con fibrilación auricular equivale a embolia de AMS hasta demostrar lo contrario.",
                    "La angio-TC trifásica (sin contraste, arterial y venosa portal) sin contraste oral tiene >93 % de sensibilidad y es el estándar de oro diagnóstico.",
                    "Regla de oro quirúrgica: revascularizar primero la AMS (endovascular, Fogarty o bypass) y esperar 15–30 minutos antes de decidir qué intestino marginal resecar.",
                    "La cirugía de control de daños con cabos en discontinuidad, abdomen abierto y second look a las 24–48 horas reduce fugas anastomóticas y preserva longitud intestinal.",
                    "En la trombosis venosa mesentérica sin peritonitis, la anticoagulación sistémica inmediata evita la cirugía en más del 80 % de los pacientes.",
                    "En la isquemia mesentérica crónica sintomática, la angioplastia con stent de la AMS es la primera línea según SVS/ESVS, reservando el bypass abierto para fallas o anatomías complejas.",
                ],
            },
            "guion": {
                "entrada": "Entramos al tema más tiempo-dependiente del Bloque 3: isquemia mesentérica aguda y crónica. Aquí cada hora sin diagnóstico duplica el riesgo de necrosis irreversible, así que repasaremos cómo reconocer las cuatro etiologías y ejecutar la secuencia exacta de revascularización y second look.",
                "puentes": [
                    "Comencemos diferenciando el perfil clínico de las cuatro etiologías de isquemia mesentérica aguda: embolia, trombosis arterial, trombosis venosa y NOMI.",
                    "Después veremos por qué la angio-TC trifásica inmediata supera cualquier biomarcador y por qué esperar un lactato elevado es un error fatal.",
                    "En tercer lugar revisaremos la reanimación inicial, el inicio precoz de heparina y antibióticos, y el manejo médico específico de la TVM y la NOMI.",
                    "Luego nos adentraremos al quirófano y la sala híbrida para aplicar la regla de revascularizar primero —endovascular, Fogarty o bypass— antes de resecar intestino marginal.",
                    "A continuación explicaremos la evaluación objetiva de viabilidad, el control de daños en discontinuidad y la laparotomía de segunda mirada a las 24–48 horas.",
                    "Cerraremos con la isquemia mesentérica crónica: angina abdominal, sitofobia, criterios Doppler/angio-TC y elección entre stent endovascular y bypass abierto.",
                ],
                "cierre": "Recuerda la fórmula que salva vidas e intestino en guardia: sospecha precoz ante dolor desproporcionado, angio-TC trifásica inmediata, revascularización antes de resecar y second look sin prisas.",
            },
            "tarjetas": [
                card("¿Cuál es la etiología más frecuente de isquemia mesentérica aguda y en qué sitio anatómico suele impactarse?", "La embolia arterial mesentérica superior (~50 % de los casos), que se impacta clásicamente en la AMS a 3–8 cm de su origen, distal a la arteria cólica media."),
                card("¿Cuál es la presentación clínica patognomónica temprana de la embolia de la arteria mesentérica superior?", "Dolor abdominal periumbilical súbito e intenso completamente desproporcionado a una exploración abdominal inicialmente blanda y sin signos peritoneales, típicamente en pacientes con fibrilación auricular."),
                card("¿Por qué un lactato sérico normal no descarta una isquemia mesentérica aguda temprana?", "Porque el lactato y la acidosis metabólica se elevan tardíamente cuando ya existe hipoperfusión severa o infarto transmural irreversible; su ausencia nunca debe retrasar la angio-TC."),
                card("¿Cuál es el estudio diagnóstico de elección ante sospecha de isquemia mesentérica aguda y qué fases incluye?", "La angio-TC abdominal trifásica sin contraste oral (fase simple, arterial precoz y venosa portal), con sensibilidad y especificidad superiores al 93 %."),
                card("¿Qué dos medidas médicas intravenosas deben iniciarse inmediatamente al confirmar isquemia mesentérica aguda (salvo contraindicación mayor)?", "Anticoagulación sistémica con heparina no fraccionada IV para evitar propagación trombótica y antibióticos de amplio espectro contra gramnegativos y anaerobios por translocación bacteriana."),
                card("¿Cuál es el tratamiento inicial de elección en la trombosis venosa mesentérica (TVM) sin signos de peritonitis ni necrosis en TC?", "Anticoagulación sistémica inmediata con heparina no fraccionada IV (y estudio posterior de trombofilias), evitando cirugía en >80 % de los casos."),
                card("¿Qué fisiopatología produce la isquemia mesentérica no oclusiva (NOMI) y cuál es su manejo fundamental?", "Vasoconstricción esplácnica severa por bajo gasto cardiaco, choque o vasopresores alfa; se trata optimizando gasto cardiaco, retirando vasoconstrictores y considerando papaverina intraarterial."),
                card("En cirugía abierta por embolia aguda de la AMS con intestino marginal, ¿qué se debe realizar primero: resección o revascularización?", "Siempre revascularizar primero la AMS (embolectomía con catéter Fogarty o abordaje endovascular/bypass) y reevaluar con compresas tibias 15–30 min antes de resecar intestino marginal."),
                card("¿Qué significa la estrategia de cirugía de control de daños con second look en isquemia mesentérica aguda?", "Resecar solo intestino francamente necrótico dejando cabos cerrados en discontinuidad y abdomen abierto con presión negativa, para reexplorar a las 24–48 h y definir viabilidad y reconstrucción."),
                card("¿Qué conducto vascular se prefiere para un bypass mesentérico urgente cuando existe contaminación peritoneal por necrosis intestinal?", "Injerto autólogo de vena safena magna (evitando prótesis sintéticas como PTFE o Dacron por su alto riesgo de infección en campo contaminado)."),
                card("¿Cuál es la tríada clínica clásica de la isquemia mesentérica crónica (IMC)?", "Angina abdominal posprandial (dolor a 30–60 min tras ingerir alimentos), sitofobia (temor a comer) y pérdida ponderal severa, generalmente con estenosis >=70 % de al menos dos troncos viscerales."),
                card("Según las guías SVS y ESVS, ¿cuál es el tratamiento de primera línea para la isquemia mesentérica crónica sintomática?", "La revascularización endovascular mediante angioplastia con colocación de stent (priorizando la arteria mesentérica superior), reservando el bypass abierto para fallas o anatomías no aptas."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 76 años con fibrilación auricular crónica sin anticoagulación acude por dolor abdominal súbito 10/10 de 3 horas de evolución. A la exploración el abdomen está blando sin rebote; lactato 1.8 mmol/L y creatinina 1.7 mg/dL. ¿Cuál es la conducta inmediata más apropiada?",
                    [
                        "Solicitar angio-TC abdominal trifásica inmediata sin contraste oral e iniciar reanimación",
                        "Observar 12 horas con analgésicos IV y repetir lactato antes de pedir estudios contrastados",
                        "Realizar ultrasonido abdominal y diferir TC hasta normalizar la creatinina sérica",
                        "Administrar contraste baritado oral y radiografías seriadas de abdomen",
                    ],
                    0,
                    "El dolor desproporcionado en fibrilación auricular exige angio-TC trifásica inmediata; el lactato normal no descarta IMA y la creatinina limítrofe no debe retrasar el diagnóstico salvador.",
                ),
                preg(
                    "En una embolia arterial mesentérica superior clásica, ¿qué segmento intestinal suele permanecer inicialmente respetado debido a la anatomía típica del sitio de impactación del émbolo?",
                    [
                        "El íleon terminal y el ciego",
                        "El yeyuno proximal y el colon transverso (el émbolo se impacta distal a la arteria cólica media)",
                        "Exclusivamente el colon sigmoideo y el recto",
                        "Todo el colon izquierdo y la flexura esplénica",
                    ],
                    1,
                    "Los émbolos cardiacos suelen alojarse 3–8 cm distales al origen de la AMS, por debajo del nacimiento de la arteria cólica media y primeras ramas yeyunales.",
                ),
                preg(
                    "Un varón de 46 años con antecedente de trombosis venosa profunda previa y mutación heterocigota del factor V Leiden consulta por 4 días de dolor abdominal progresivo. La angio-TC muestra trombosis extensa de la vena mesentérica superior y engrosamiento edematoso yeyunal con realce conservado, sin neumatosis ni líquido libre. El abdomen está blando. ¿Cuál es el manejo de primera línea?",
                    [
                        "Laparotomía exploradora inmediata con resección preventiva del segmento edematoso",
                        "Infusión intraarterial de papaverina a través de la arteria mesentérica superior",
                        "Anticoagulación sistémica inmediata con heparina no fraccionada IV, reposo intestinal, hidratación y vigilancia clínica estrecha",
                        "Administración de vasopresina intravenosa para reducir el edema venoso",
                    ],
                    2,
                    "En la trombosis venosa mesentérica sin signos peritoneales ni necrosis transmural en TC, la anticoagulación sistémica inmediata resuelve >80 % de los casos sin cirugía.",
                ),
                preg(
                    "Un paciente de 71 años en UCI posoperado de cirugía cardiaca con fracción de eyección de 25 %, requiriendo noradrenalina y vasopresina a dosis crecientes, desarrolla distensión y dolor abdominal. La angio-TC demuestra arterias mesentéricas permeables sin trombo pero con vasoespasmo difuso severo y sin necrosis transmural. ¿Cuál es el diagnóstico y pilar terapéutico?",
                    [
                        "Embolia de AMS; embolectomía abierta urgente con catéter de Fogarty",
                        "Trombosis venosa mesentérica; bypass portocava urgente",
                        "Isquemia mesentérica crónica; stent electivo ambulatorio en 4 semanas",
                        "Isquemia mesentérica no oclusiva (NOMI); optimizar gasto cardiaco, retirar vasopresores vasoconstrictores y valorar papaverina intraarterial",
                    ],
                    3,
                    "La NOMI se produce por vasoespasmo esplácnico severo sin trombo oclusivo; el manejo central es corregir el bajo gasto, suspender vasopresores alfa y valorar vasodilatadores intraarteriales.",
                ),
                preg(
                    "Durante una laparotomía urgente por oclusión arterial aguda de la AMS, encuentras 50 cm de íleon distal francamente necrótico y 200 cm de intestino delgado adyacente violáceo con peristalsis ausente pero sin perforación. ¿Cuál es la estrategia quirúrgica recomendada por las guías WSES 2022?",
                    [
                        "Revascularizar primero la AMS, resecar solo el intestino inequívocamente necrótico dejando cabos cerrados en discontinuidad y programar second look en 24–48 h",
                        "Resecar los 250 cm completos en un solo tiempo y confeccionar una anastomosis primaria término-terminal",
                        "Cerrar el abdomen sin revascularizar y reevaluar con nueva angio-TC en 72 horas",
                        "Confeccionar una yeyunostomía terminal alta sobre el intestino violáceo antes de explorar la AMS",
                    ],
                    0,
                    "Restaurar primero el flujo salva intestino marginal, y la cirugía de control de daños con cabos en discontinuidad más second look a las 24–48 h evita fugas anastomóticas y síndrome de intestino corto.",
                ),
                preg(
                    "Al realizar una laparotomía por trombosis aterosclerótica ostial aguda de la AMS con contaminación peritoneal por un segmento perforado, decides construir un bypass aortomesentérico o iliomesentérico. ¿Cuál es el conducto de elección?",
                    [
                        "Injerto sintético de PTFE anillado de 8 mm",
                        "Vena safena magna autóloga",
                        "Prótesis bifurcada de Dacron impregnada en plata",
                        "Tubo de polipropileno rígido temporal",
                    ],
                    1,
                    "En presencia de contaminación intraabdominal o resección intestinal necrótica, la vena safena magna autóloga resiste mucho mejor la infección que cualquier prótesis sintética.",
                ),
                preg(
                    "Una mujer de 69 años fumadora crónica refiere desde hace 8 meses dolor epigástrico cólico 40 minutos después de cada comida, temor a comer y pérdida de 14 kg. Endoscopía y colonoscopía son normales; la angio-TC muestra estenosis calcificada del 85 % en tronco celíaco y del 90 % en origen de AMS. ¿Cuál es el tratamiento de primera línea según las guías SVS/ESVS?",
                    [
                        "Anticoagulación oral aislada sin intervención vascular",
                        "Pancreatoduodenectomía paliativa por dolor posprandial",
                        "Revascularización endovascular mediante angioplastia y colocación de stent en la AMS",
                        "Nutrición parenteral total definitiva sin revascularizar",
                    ],
                    2,
                    "En la isquemia mesentérica crónica sintomática, la angioplastia con stent de la AMS constituye la primera línea por baja morbimortalidad y recuperación nutricional rápida.",
                ),
                preg(
                    "¿Cuál es el propósito principal de la laparotomía programada de segunda mirada (second look) a las 24–48 horas tras revascularización por isquemia mesentérica aguda?",
                    [
                        "Administrar antibióticos tópicos directamente sobre el peritoneo parietal",
                        "Evitar definitivamente el uso de anticoagulación posoperatoria",
                        "Realizar colecistectomía y apendicectomía profilácticas en todos los pacientes",
                        "Reevaluar con certeza la viabilidad del intestino marginal tras la reperfusión, descartar retrombosis y decidir reconstrucción segura",
                    ],
                    3,
                    "Entre las 24 y 48 horas se demarca claramente qué segmentos sobrevivieron a la isquemia-reperfusión, permitiendo resecciones precisas y reconstrucción segura tras estabilizar al paciente en UCI.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R2: sospecha temprana y control de daños en isquemia mesentérica aguda",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 02:00 h valoras a un varón de 73 años con fibrilación auricular que suspendió su anticoagulante hace 2 semanas. Presenta 5 horas de dolor periumbilical súbito 10/10 con dos vómitos. PA 134/82 mmHg, FC 110 lpm irregular, abdomen blando sin defensa ni rebote; lactato 2.1 mmol/L. ¿Cuál es tu acción diagnóstica inmediata?",
                        "opciones": [
                            {"t": "Indicar omeprazol y analgesia IV observando evolución clínica hasta las 08:00 h porque el abdomen está blando", "ok": False, "ir": "n1", "fb": "Error potencialmente mortal: el dolor desproporcionado en fibrilación auricular es la ventana de oro antes del infarto transmural."},
                            {"t": "Solicitar angio-TC abdominal trifásica inmediata (sin contraste oral), iniciar cristaloides balanceados, heparina no fraccionada IV y antibióticos de amplio espectro", "ok": True, "ir": "n2", "fb": "Conducta de libro: diagnosticas en ventana salvable y frenas la propagación trombótica y translocación bacteriana."},
                            {"t": "Solicitar amilasa, lipasa y ultrasonido vesicular y esperar resultados antes de considerar TC", "ok": False, "ir": "n1", "fb": "Retrasa innecesariamente el estándar diagnóstico (angio-TC trifásica) en un paciente de altísimo riesgo embólico."},
                        ],
                    },
                    "n2": {
                        "texto": "La angio-TC confirma un émbolo oclusivo en la AMS a 5 cm de su origen con adelgazamiento parietal e hiporrealce en íleon medio; en los últimos 30 minutos aparece dolor con defensa localizada. Llevas al paciente a quirófano y hallas 45 cm de íleon medio necrótico y 160 cm de intestino adyacente violáceo sin pulso marginal claro. ¿Qué secuencia ejecutas?",
                        "opciones": [
                            {"t": "Resecar de inmediato los 205 cm de intestino afectado y construir una anastomosis primaria término-terminal", "ok": False, "ir": "n2", "fb": "Error doble: resecar antes de revascularizar sacrifica intestino recuperable y anastomosar en fase aguda dispara la fuga."},
                            {"t": "Realizar primero embolectomía de la AMS con catéter de Fogarty, esperar 15–30 min con compresas tibias para reevaluar viabilidad y resecar solo el segmento francamente necrótico", "ok": True, "ir": "n3", "fb": "Secuencia óptima: tras restaurar el flujo, 130 cm del intestino marginal recuperan color rosado y pulso."},
                            {"t": "Cerrar la cavidad sin resecar ni revascularizar y trasladar a radiología intervencionista en 24 horas", "ok": False, "ir": "n2", "fb": "Inaceptable ante necrosis intestinal establecida y acceso quirúrgico ya abierto a la AMS."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras la embolectomía exitosa y resección de 55 cm de íleon necrótico, aún persisten 30 cm de íleon con perfusión limítrofe y el paciente requirió noradrenalina baja intraoperatoria. ¿Cómo finalizas esta primera intervención?",
                        "opciones": [
                            {"t": "Confeccionar una anastomosis manual primaria sobre el segmento limítrofe y cerrar definitivamente la fascia", "ok": False, "ir": "n3", "fb": "Alto riesgo de dehiscencia catastrófica por isquemia-reperfusión progresiva y necesidad de vasopresores."},
                            {"t": "Dejar los cabos intestinales grapados en discontinuidad, colocar sistema de abdomen abierto con presión negativa, optimizar en UCI con anticoagulación y programar laparotomía de second look en 24–48 h", "ok": True, "ir": "fin", "fb": "Excelente cirugía de control de daños: a las 36 horas el segmento limítrofe se declara viable, permitiendo anastomosis segura y preservando >250 cm de intestino delgado."},
                            {"t": "Resecar preventivamente todo el intestino remanente hasta el duodeno para evitar una reintervención", "ok": False, "ir": "n3", "fb": "Catastrófico: condenaría innecesariamente al paciente a síndrome de intestino corto incompatible con independencia nutricional."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Aplicaste sospecha precoz, angio-TC trifásica, revascularización prioritaria con Fogarty y cirugía de control de daños con second look.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES — Acute Mesenteric Ischemia: Updated Guidelines of the World Society of Emergency Surgery (Bala M et al., World J Emerg Surg)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/36261857/"},
                {"nombre": "ESVS — Management of the Diseases of Mesenteric Arteries and Veins: Clinical Practice Guidelines (Björck M et al., Eur J Vasc Endovasc Surg)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28359440/"},
                {"nombre": "SVS — Chronic Mesenteric Ischemia: Clinical Practice Guidelines from the Society for Vascular Surgery (Huber TS et al., J Vasc Surg)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33171195/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b3-eii-quirurgica",
            "numero": 4,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Enfermedad inflamatoria intestinal quirúrgica",
            "subtitulo": "Cirugía preservadora de intestino y estricturoplastias en enfermedad de Crohn, manejo de Crohn perianal, colitis ulcerosa aguda grave (Truelove-Witts), estrategia en 3 tiempos con reservorio en J y manejo perioperatorio",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estricturoplastias Heineke-Mikulicz/Finney/Michelassi, Crohn perianal con setón, criterios Truelove-Witts y cirugía en 3 tiempos con reservorio ileoanal en J",
            "preguntaInicial": "Un paciente de 31 años con colitis ulcerosa extensa en brote grave (10 evacuaciones sanguinolentas/día, FC 116 lpm, Hb 8.6 g/dL, PCR 96 mg/L) no responde al quinto día de hidrocortisona IV ni al rescate con infliximab, y la radiografía muestra colon transverso de 6.8 cm: ¿qué cirugía urgente debes ejecutar y por qué está contraindicado construir el reservorio ileoanal en este momento?",
            "resumen": {
                "intro": "El abordaje quirúrgico de la enfermedad inflamatoria intestinal (EII) refleja dos filosofías opuestas: la enfermedad de Crohn es panentérica, transmural y recidivante, por lo que la cirugía paliativa busca preservar la máxima longitud intestinal posible; en contraste, la colitis ulcerosa crónica inespecífica (CUCI) se limita a la mucosa colorrectal y la proctocolectomía ofrece curación definitiva. El R2 debe dominar las estricturoplastias, el Crohn perianal, la colectomía urgente en 3 tiempos y la optimización perioperatoria.",
                "secciones": [
                    {
                        "titulo": "Enfermedad de Crohn: indicaciones quirúrgicas y principios de preservación intestinal",
                        "rotulos": [
                            "Filosofía preservadora",
                            "Márgenes macroscópicos",
                            "Anastomosis ileocólica",
                            "Indicaciones quirúrgicas",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b3-svg-eii-quirurgica",
                            "Estrategia quirúrgica diferenciada entre enfermedad de Crohn (preservación intestinal) y colitis ulcerosa (cirugía en 3 tiempos).",
                        ),
                        "puntos": [
                            "Hasta el 50–70 % de los pacientes con enfermedad de Crohn requerirán al menos una cirugía abdominal durante su vida, y muchos enfrentarán recurrencias múltiples. Por ello, el principio rector innegociable es la preservación extrema del intestino delgado: operar solo segmentos sintomáticos o complicados y evitar resecciones extensas preventivas que conduzcan al temido síndrome de intestino corto.",
                            "Los ensayos clínicos aleatorizados clásicos (Fazio et al.) demostraron que dejar márgenes de resección amplios (12 cm) o buscar márgenes histológicamente libres de inflamación microscópica NO disminuye la recurrencia posoperatoria frente a resecciones limitadas a 2 cm de intestino macroscópicamente sano (borde blando y flexible sin engrosamiento mesentérico). La 'grasa trepadora' (creeping fat) guía visualmente los límites de la enfermedad transmural activa.",
                            "La indicación más común de cirugía abdominal en Crohn es la enfermedad ileocecal estenosante o fibroestenótica refractaria a tratamiento médico (donde el ensayo LIR!C mostró que la resección ileocecal laparoscópica temprana es una alternativa equiparable y costo-efectiva frente a escalar a infliximab en enfermedad ileocecal limitada <40 cm). Otras indicaciones incluyen perforación libre, hemorragia masiva, abscesos/fístulas sintomáticas, retraso ponderoestatural en jóvenes y displasia o cáncer.",
                            "Al reconstruir tras resección ileocecal, se prefiere tradicionalmente una anastomosis latero-lateral grapada amplia (o anastomosis tipo Kono-S antimesentérica en centros especializados, diseñada para aislar el mesenterio inflamado y reducir la recurrencia endoscópica y quirúrgica). La colonoscopía de vigilancia a los 6–12 meses (índice de Rutgeerts) orienta el reinicio de terapia profiláctica para prevenir nuevas estenosis.",
                        ],
                    },
                    {
                        "titulo": "Estricturoplastias en Crohn y manejo de abscesos, fístulas y enfermedad perianal",
                        "rotulos": [
                            "Heineke-Mikulicz (<10 cm)",
                            "Finney y Michelassi",
                            "Abscesos y fístulas internas",
                            "Crohn perianal y setón",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-eii-crohn-cuci",
                            "Contraste anatomopatológico entre afectación transmural segmentaria con estenosis/fístulas en Crohn y afectación mucosa continua en CUCI.",
                        ),
                        "puntos": [
                            "Las estricturoplastias amplían la luz de estenosis fibrosas de intestino delgado sin sacrificar longitud absortiva, siendo ideales en estenosis múltiples, resecciones previas extensas o riesgo de intestino corto. La técnica de Heineke-Mikulicz se aplica en estenosis cortas (<10 cm): enterotomía longitudinal en el borde antimesentérico extendida 2 cm hacia intestino sano a cada lado y cierre transversal en uno o dos planos.",
                            "Para estenosis intermedias (10–20 cm) se emplea la estricturoplastia de Finney (plegamiento en U con enterotomía longitudinal amplia y anastomosis latero-lateral); en segmentos largos estenosados o múltiples estenosis contiguas (>20 cm) se realiza la estricturoplastia isoperistáltica latero-lateral de Michelassi. Todas las estricturoplastias están contraindicadas ante perforación libre, absceso/fístula local, desnutrición severa o sospecha de adenocarcinoma (siempre biopsiar mucosa ulcerada sospechosa).",
                            "Ante un absceso intraabdominal espontáneo en Crohn penetrante, la cirugía inmediata conlleva elevadas tasas de estoma, fuga y resecciones desproporcionadas. El estándar actual consiste en antibióticos IV, drenaje percutáneo guiado por TC, suspensión temporal de inmunosupresores y optimización nutricional, difiriendo la resección ileocecal electiva (idealmente laparoscópica) 4–8 semanas después cuando cede la inflamación. En fístulas enteroentéricas o enterovesicales se reseca únicamente el segmento enfermo de Crohn y se repara de forma simple el órgano 'víctima' inocente.",
                            "La enfermedad de Crohn perianal compleja (fístulas transesfintéricas altas, en herradura o rectovaginales con proctitis activa) requiere manejo médico-quirúrgico coordinado tras mapeo por RM pélvica y exploración bajo anestesia. La regla absoluta es drenar toda colección séptica y colocar setones laxos NO cortantes de silastic/vessel loop para mantener drenaje continuo sin lesionar el esfínter, iniciando a continuación terapia biológica anti-TNF (infliximab/adalimumab); la fistulotomía agresiva produce incontinencia fecal y heridas crónicas que no cicatrizan.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 34 años con antecedente de dos resecciones previas de intestino delgado por Crohn (le restan 160 cm) presenta obstrucción parcial recurrente con tres estenosis fibrosas cortas (4, 5 y 6 cm) sin absceso ni fístula. ¿Qué técnica quirúrgica debes elegir?",
                            "respuesta": "Tres estricturoplastias tipo Heineke-Mikulicz (incisión longitudinal antimesentérica y cierre transversal) en lugar de resecar más intestino, preservando los 160 cm restantes y evitando síndrome de intestino corto.",
                        },
                    },
                    {
                        "titulo": "Colitis ulcerosa (CUCI) aguda grave: criterios de Truelove-Witts y rescate médico",
                        "rotulos": [
                            "Criterios Truelove-Witts",
                            "Evaluación inicial obligatoria",
                            "Falla a esteroides y rescate",
                            "Urgencias absolutas CUCI",
                        ],
                        "puntos": [
                            "La colitis ulcerosa aguda grave (CUAG) es una emergencia médico-quirúrgica definida por los criterios de Truelove y Witts: >=6 evacuaciones sanguinolentas en 24 horas acompañadas de al menos un signo de toxicidad sistémica: temperatura >37.8 °C, frecuencia cardiaca >90 lpm, hemoglobina <10.5 g/dL o elevación de VSG >30 mm/h (o PCR >30 mg/L). Su manejo exige co-manejo diario entre gastroenterología y cirugía colorrectal desde el día del ingreso.",
                            "Al ingreso se debe descartar sobreinfección por Clostridioides difficile y citomegalovirus (rectosigmoidoscopía flexible sin preparación ni insuflación excesiva con biopsias, evitando colonoscopía completa por riesgo de perforación), iniciar tromboprofilaxis con heparina de bajo peso molecular (la CUAG es altamente protrombótica), reponer electrolitos (especialmente potasio y magnesio para evitar íleo), transfundir si Hb <7–8 g/dL y evitar anticolinérgicos u opioides que precipiten megacolon tóxico.",
                            "La primera línea médica consiste en corticosteroides intravenosos (hidrocortisona 100 mg cada 6–8 h o metilprednisolona 60 mg/día). Al día 3 se reevalúa objetivamente con criterios de Oxford (Travis): >8 evacuaciones/día, o 3–8 evacuaciones con PCR >45 mg/L predicen un 85 % de probabilidad de colectomía; los no respondedores pasan a terapia de rescate médico (infliximab IV o ciclosporina IV) durante máximo 5–7 días. Persistir más de 7 días sin respuesta clara con esteroides y rescate dispara la mortalidad quirúrgica.",
                            "Existen cuatro indicaciones absolutas de colectomía de urgencia en CUCI independientemente de los días de tratamiento médico: perforación libre, megacolon tóxico (dilatación del colon transverso >=6 cm con toxicidad sistémica) sin respuesta rápida en 24–48 h o con empeoramiento, hemorragia digestiva masiva incontrolable con inestabilidad hemodinámica, y falla documentada al tratamiento esteroideo y de rescate médico.",
                        ],
                    },
                    {
                        "titulo": "Cirugía de urgencia en 3 tiempos y proctocolectomía restauradora con reservorio en J",
                        "rotulos": [
                            "Tiempo 1: colectomía subtotal",
                            "Manejo del muñón rectal",
                            "Tiempo 2: reservorio IPAA",
                            "Tiempo 3 y complicaciones",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Abordaje de urgencia de la hemorragia digestiva baja grave, colitis fulminante y megacolon tóxico en colitis ulcerosa.",
                        ),
                        "puntos": [
                            "En el paciente agudamente enfermo, desnutrido, inmunosuprimido o con megacolon tóxico por CUCI, la cirugía de urgencia estándar según guías ECCO 2022 y ASCRS 2021 es el primer tiempo de una estrategia en 3 tiempos: colectomía abdominal subtotal (colectomía total preservando el recto) con ileostomía terminal tipo Brooke. Nunca se debe realizar disección pélvica ni reservorio ileoanal en fase aguda por el altísimo riesgo de sepsis pélvica, lesión de nervios autonómicos y pérdida del reservorio.",
                            "El muñón rectosigmoideo distal puede manejarse de tres formas seguras para evitar dehiscencia pélvica (blowout del muñón): exteriorizarlo como fístula mucosa, fijarlo en el tejido subcutáneo de la incisión inferior (implante subcutáneo: si fuga produce solo infección superficial manejable) o dejarlo grapado intraperitoneal a nivel del promontorio dejando una sonda rectal transanal de descompresión durante varios días. Además, la pieza patológica de colectomía subtotal permite confirmar definitivamente CUCI y descartar enfermedad de Crohn colónica.",
                            "Una vez que el paciente recupera su estado nutricional, suspende totalmente los esteroides y transcurren 3 a 6 meses, se realiza el segundo tiempo: proctectomía restauradora con construcción de reservorio ileoanal en J (IPAA, de 15–20 cm de longitud) anastomosado al conducto anal distal (grapado conservando 1–2 cm de zona de transición anal o mucosectomía con anastomosis manual en displasia distal), protegido habitualmente con una ileostomía en asa derivativa.",
                            "El tercer tiempo (8–12 semanas después, tras enema de contraste del reservorio o pouchografía normal y pouchoscopía sin fuga) consiste en el cierre de la ileostomía en asa. Aunque el IPAA logra excelente calidad de vida con 5–7 evacuaciones diarias y continencia preservada, el cirujano debe informar riesgos específicos: pouchitis (inflamación del reservorio, complicación tardía más frecuente, tratable con ciprofloxacino/metronidazol), fuga pélvica, obstrucción por bridas y reducción de la fertilidad femenina por adherencias tubáricas (atenuada con abordaje laparoscópico).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 28 años con CUCI grave refractaria a esteroides e infliximab, albúmina 2.3 g/dL y dilatación colónica de 6.5 cm entra a quirófano de urgencia. ¿Por qué se realiza colectomía subtotal + ileostomía terminal + muñón rectal subcutáneo/cerrado en lugar de proctocolectomía con reservorio en J en un tiempo?",
                            "respuesta": "Porque en un paciente séptico, hipoalbuminémico y bajo esteroides/infliximab, la disección pélvica y la anastomosis ileoanal conllevan altísima tasa de fuga pélvica, sepsis mortal y pérdida definitiva del reservorio; además, la histología confirma CUCI antes del IPAA.",
                        },
                    },
                    {
                        "titulo": "Indicaciones electivas de cirugía en CUCI y vigilancia de displasia colorrectal",
                        "rotulos": [
                            "Refractariedad crónica",
                            "Displasia y riesgo tumoral",
                            "Cirugía electiva en 2 tiempos",
                            "Alternativas al IPAA",
                        ],
                        "puntos": [
                            "En el escenario electivo de la CUCI, las indicaciones principales de cirugía incluyen enfermedad crónica refractaria o corticodependiente pese a biológicos o pequeñas moléculas (anti-TNF, vedolizumab, ustekinumab, inhibidores JAK), efectos adversos intolerables de la inmunosupresión, retraso del crecimiento en niños/adolescentes y neoplasia colorrectal.",
                            "El riesgo acumulado de cáncer colorrectal en CUCI aumenta a partir de los 8–10 años de evolución en pancolitis y se multiplica dramáticamente si coexiste colangitis esclerosante primaria (CEP). La presencia de adenocarcinoma, displasia de alto grado no resecable endoscópicamente, displasia multifocal invisible o estenosis colónica no franqueable son indicaciones absolutas de proctocolectomía total (con principios oncológicos y linfadenectomía).",
                            "En pacientes electivos bien nutridos, sin esteroides y con diagnóstico seguro de CUCI, suele emplearse la estrategia en 2 tiempos: proctocolectomía total con reservorio ileoanal en J e ileostomía en asa derivativa en el primer procedimiento, seguida del cierre de la ileostomía 8–12 semanas después. El abordaje en 2 tiempos modificado (colectomía subtotal + ileostomía terminal y luego proctectomía + IPAA sin ileostomía protectora) es una opción creciente en pacientes seleccionados tras optimizar nutrición y suspender inmunosupresores.",
                            "No todos los pacientes con CUCI son candidatos ideales a reservorio ileoanal en J: en adultos mayores con disfunción esfinteriana o incontinencia previa, pacientes con cáncer de recto ultrabajo que requiere resección del aparato esfinteriano o aquellos que rechazan múltiples tiempos quirúrgicos, la proctocolectomía total con ileostomía terminal definitiva de Brooke ofrece una curación definitiva en un solo tiempo con excelente adaptación funcional.",
                        ],
                    },
                    {
                        "titulo": "Manejo perioperatorio de esteroides, biológicos y optimización nutricional en EII",
                        "rotulos": [
                            "Destete de esteroides",
                            "Biológicos e inmunomoduladores",
                            "Nutrición preoperatoria",
                            "Tromboprofilaxis extendida",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Protocolo de optimización nutricional preoperatoria, soporte enteral exclusivo y prevención del síndrome de realimentación en EII.",
                        ),
                        "puntos": [
                            "Los corticosteroides sistémicos (especialmente prednisona >=20 mg/día o equivalente durante más de 4–6 semanas) constituyen el factor farmacológico más consistentemente asociado a sepsis intraabdominal, fuga anastomótica e infección de sitio quirúrgico en EII. Antes de cirugía electiva debe intentarse su destete completo o reducción por debajo de 20 mg/día; si el paciente tomó esteroides crónicos, se cubre con dosis de estrés perioperatorio (hidrocortisona IV) para evitar insuficiencia suprarrenal aguda.",
                            "A diferencia de los esteroides, la evidencia contemporánea de gran escala (estudio PUCCINI y guías ECCO/ASCRS) demostró que las tiopurinas (azatioprina/6-mercaptopurina) y los agentes biológicos (infliximab, adalimumab, vedolizumab, ustekinumab) NO incrementan significativamente las complicaciones sépticas ni las fugas anastomóticas por sí mismos. Por tanto, no es obligatorio retrasar una cirugía necesaria por exposición reciente a biológicos, aunque en cirugía electiva suele programarse al final del intervalo entre dosis.",
                            "La desnutrición proteico-calórica (pérdida de peso >10 % en 6 meses, IMC <18.5 kg/m² o albúmina <3.0 g/dL sin inflamación aguda aislada) dispara las complicaciones anastomóticas en Crohn y CUCI. Siempre que la cirugía pueda diferirse 2 a 4 semanas, se indica optimización nutricional mediante nutrición enteral exclusiva (NEE, especialmente eficaz en Crohn estenosante para desinflamar y mejorar parámetros nutricionales) o nutrición parenteral preoperatoria si existe obstrucción grave, corrigiendo además anemia ferropénica con hierro intravenoso.",
                            "Los pacientes hospitalizados y posoperados por EII presentan un riesgo de tromboembolia venosa (TVP/TEP) entre 2 y 3 veces superior al de otros pacientes quirúrgicos, incluso cuando presentan rectorragia moderada. Las guías ECCO y ASCRS recomiendan tromboprofilaxis farmacológica con heparina de bajo peso molecular más compresión mecánica durante toda la hospitalización y tromboprofilaxis extendida posoperatoria por 28 días tras resecciones mayores de EII.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Contraste quirúrgico: Enfermedad de Crohn vs. Colitis Ulcerosa (CUCI)",
                    "columnas": ["Aspecto quirúrgico", "Enfermedad de Crohn", "Colitis Ulcerosa (CUCI)", "Principio rector R2"],
                    "filas": [
                        ["Objetivo de la cirugía", "Paliativo (preservar intestino)", "Curativo (erradicar mucosa colónica)", "Nunca resecciones amplias en Crohn"],
                        ["Márgenes / Extensión", "2 cm macroscópicamente sano / estricturoplastia", "Colectomía subtotal urgente -> proctocolectomía + IPAA", "Heineke-Mikulicz <10, Finney 10–20, Michelassi >20 cm"],
                        ["Urgencia típica", "Absceso (drenaje TC primero), obstrucción, perforación", "Truelove-Witts refractaria, megacolon >=6 cm, sangrado", "En CUCI urgente nunca hacer IPAA (cirugía 3 tiempos)"],
                        ["Enfermedad perianal", "Drenaje + setón no cortante + anti-TNF", "Rara; sospechar Crohn si hay fístulas complejas", "Evitar fistulotomía agresiva en Crohn perianal"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar resecciones amplias con márgenes histológicos libres en enfermedad de Crohn, precipitando síndrome de intestino corto sin reducir la recurrencia.",
                    "Practicar fistulotomía agresiva en una fístula compleja de Crohn perianal con proctitis activa, provocando incontinencia fecal y herida crónica no cicatrizante.",
                    "Ejecutar una estricturoplastia sobre intestino perforado, con absceso/fístula local o con úlcera sospechosa de cáncer sin biopsiar.",
                    "Prolongar >5–7 días el rescate médico sin respuesta clara en una colitis ulcerosa aguda grave, elevando drásticamente la perforación y mortalidad.",
                    "Realizar proctectomía y reservorio ileoanal en J (IPAA) de urgencia en un paciente con megacolon tóxico, desnutrición grave o altas dosis de esteroides.",
                    "Omitir la tromboprofilaxis farmacológica en una colitis ulcerosa aguda grave hospitalizada por temor injustificado al sangrado rectal moderado.",
                ],
                "perlas": [
                    "En enfermedad de Crohn, resecar a 2 cm de intestino macroscópicamente sano ofrece la misma tasa de recurrencia que resecciones amplias, salvando longitud absortiva.",
                    "Selección de estricturoplastia por longitud: Heineke-Mikulicz (<10 cm), Finney (10–20 cm) y Michelassi isoperistáltica latero-lateral (>20 cm).",
                    "En Crohn perianal complejo, el estándar es drenaje del absceso más setón laxo no cortante seguido de terapia biológica anti-TNF.",
                    "Los criterios de Oxford al día 3 de esteroides IV (>8 evacuaciones/día o 3–8 con PCR >45 mg/L) identifican falla temprana en colitis ulcerosa aguda grave.",
                    "La colectomía abdominal subtotal con ileostomía terminal y muñón rectal cerrado/subcutáneo (tiempo 1 de 3) salva la vida en CUCI urgente sin comprometer el futuro IPAA.",
                    "La prednisona >=20 mg/día aumenta significativamente la sepsis y fuga anastomótica; en cambio, los biológicos anti-TNF por sí solos no contraindican la cirugía (estudio PUCCINI).",
                ],
            },
            "guion": {
                "entrada": "Llamamos a consulta conjunta a gastroenterología y cirugía para abordar la enfermedad inflamatoria intestinal quirúrgica. Veremos por qué Crohn exige preservar cada centímetro de intestino mientras que la colitis ulcerosa exige saber exactamente cuándo ejecutar una colectomía subtotal que salva la vida.",
                "puentes": [
                    "Primero estableceremos la filosofía preservadora en la enfermedad de Crohn, el concepto de márgenes macroscópicos y el papel de la resección ileocecal temprana.",
                    "A continuación detallaremos las tres estricturoplastias —Heineke-Mikulicz, Finney y Michelassi— junto con el manejo del Crohn penetrante y perianal.",
                    "Luego cambiaremos a la colitis ulcerosa aguda grave: criterios de Truelove-Witts, evaluación de Oxford al día 3 y cuándo declarar falla al rescate médico.",
                    "En la cuarta sección recorreremos paso a paso la cirugía de urgencia en 3 tiempos y la reconstrucción con reservorio ileoanal en J (IPAA).",
                    "Después repasaremos las indicaciones electivas en CUCI, la vigilancia de displasia y la elección entre cirugía en 2 tiempos o ileostomía definitiva.",
                    "Finalizaremos con el manejo perioperatorio de esteroides, la evidencia actual sobre biológicos (PUCCINI), nutrición preoperatoria y tromboprofilaxis extendida.",
                ],
                "cierre": "Dominar la cirugía en EII significa conservar intestino en Crohn, operar a tiempo con colectomía subtotal en la CUCI grave y optimizar nutrición y esteroides antes de cualquier anastomosis electiva.",
            },
            "tarjetas": [
                card("¿Por qué en la enfermedad de Crohn quirúrgica se realizan resecciones limitadas a 2 cm macroscópicamente sanos sin buscar márgenes microscópicos libres?", "Porque la enfermedad es panentérica y recidivante; los márgenes amplios no disminuyen la recurrencia y aumentan el riesgo de síndrome de intestino corto."),
                card("¿Qué estricturoplastia está indicada según la longitud de la estenosis en enfermedad de Crohn de intestino delgado?", "Heineke-Mikulicz para estenosis cortas (<10 cm), Finney para estenosis intermedias (10–20 cm) y Michelassi isoperistáltica latero-lateral para segmentos largos (>20 cm)."),
                card("¿Cuáles son las principales contraindicaciones para realizar una estricturoplastia en enfermedad de Crohn?", "Perforación libre, absceso o fístula activa en el segmento, desnutrición severa, colitis inflamatoria activa o sospecha de neoplasia (siempre biopsiar lesiones sospechosas)."),
                card("¿Cuál es la estrategia óptima ante un absceso intraabdominal espontáneo secundario a enfermedad de Crohn penetrante?", "Antibióticos IV, drenaje percutáneo guiado por TC, optimización nutricional y suspensión temporal de inmunosupresores, difiriendo la resección electiva 4–8 semanas."),
                card("¿Cuál es el manejo quirúrgico estándar de la enfermedad de Crohn perianal compleja con absceso o fístula transesfintérica alta?", "Exploración bajo anestesia con drenaje del absceso y colocación de setón laxo no cortante de drenaje, combinados con terapia biológica anti-TNF (evitando fistulotomía agresiva)."),
                card("¿Cuáles son los criterios de Truelove-Witts que definen una colitis ulcerosa aguda grave (CUAG)?", ">=6 evacuaciones sanguinolentas al día más al menos uno de: fiebre >37.8 °C, FC >90 lpm, Hb <10.5 g/dL o VSG >30 mm/h (o PCR >30 mg/L)."),
                card("¿Qué predicen los criterios de Oxford (Travis) al día 3 de esteroides IV en colitis ulcerosa aguda grave?", ">8 evacuaciones/día, o 3–8 evacuaciones/día con PCR >45 mg/L predicen ~85 % de riesgo de colectomía y obligan a iniciar terapia de rescate (infliximab/ciclosporina) o cirugía."),
                card("¿Cómo se define el megacolon tóxico y cuál es su implicación quirúrgica en colitis ulcerosa?", "Dilatación segmentaria o total del colon >=6 cm (especialmente transverso) con toxicidad sistémica; exige colectomía abdominal subtotal urgente si no responde en 24–48 h o si deteriora."),
                card("¿En qué consiste el primer tiempo de la cirugía de urgencia en 3 tiempos para colitis ulcerosa aguda grave?", "Colectomía abdominal subtotal con ileostomía terminal de Brooke y preservación del muñón rectal (cerrado intraperitoneal, subcutáneo o fístula mucosa), evitando disección pélvica urgente."),
                card("¿Cuáles son el segundo y tercer tiempo de la reconstrucción restauradora tras colectomía subtotal por CUCI?", "Tiempo 2 (3–6 meses después): proctectomía + reservorio ileoanal en J (IPAA) + ileostomía en asa; Tiempo 3 (8–12 semanas después): cierre de ileostomía tras pouchografía normal."),
                card("¿Qué fármaco se asocia con mayor riesgo de fuga anastomótica y sepsis posoperatoria en EII, frente a los agentes biológicos (estudio PUCCINI)?", "Los corticosteroides sistémicos (prednisona >=20 mg/día) elevan significativamente la sepsis y fugas, mientras que los biológicos anti-TNF por sí solos no incrementan significativamente las infecciones posoperatorias."),
                card("¿Por qué se indica tromboprofilaxis farmacológica con HBPM en todo paciente hospitalizado por brote grave de CUCI incluso si presenta rectorragia?", "Porque la EII activa conlleva un riesgo de tromboembolia venosa 2–3 veces mayor y la HBPM profiláctica es segura salvo hemorragia masiva con inestabilidad hemodinámica."),
            ],
            "preguntas": [
                preg(
                    "Durante una laparotomía por enfermedad de Crohn ileocecal estenosante refractaria, al inspeccionar el intestino se identifica engrosamiento transmural con grasa trepadora en los últimos 25 cm del íleon terminal. ¿Qué margen de resección proximal es el recomendado?",
                    [
                        "Resecar a 2 cm proximalmente al límite de intestino macroscópicamente sano y blando",
                        "Resecar al menos 15 cm de intestino sano para asegurar márgenes microscópicos libres de granulomas",
                        "Solicitar biopsia transoperatoria por congelación y ampliar resección hasta erradicar toda inflamación microscópica",
                        "Realizar colectomía total con ileorrectoanastomosis profiláctica",
                    ],
                    0,
                    "Los ensayos aleatorizados demostraron que los márgenes amplios o microscópicos no reducen la recurrencia en Crohn y solo incrementan el riesgo de intestino corto.",
                ),
                preg(
                    "Un paciente de 36 años con enfermedad de Crohn y dos resecciones previas presenta una estenosis fibrosa aislada de 26 cm en yeyuno distal sin absceso ni fístula. ¿Qué técnica quirúrgica preserva mejor la longitud intestinal?",
                    [
                        "Resección segmentaria con margen de 10 cm a cada lado",
                        "Estricturoplastia isoperistáltica latero-lateral de Michelassi",
                        "Estricturoplastia de Heineke-Mikulicz estándar",
                        "Derivación yeyunocólica saltando el segmento estenosado",
                    ],
                    1,
                    "La estricturoplastia de Michelassi es la técnica de elección para estenosis largas (>20 cm) en intestino delgado, mientras que Heineke-Mikulicz se reserva para <10 cm y Finney para 10–20 cm.",
                ),
                preg(
                    "Un varón de 29 años con enfermedad de Crohn acude con fiebre de 38.4 °C y dolor en fosa ilíaca derecha. Está normotenso y la TC revela un absceso interasas de 5 cm adyacente al íleon terminal inflamado, sin perforación libre. ¿Cuál es el manejo inicial recomendado?",
                    [
                        "Laparotomía urgente con resección ileocecal inmediata y anastomosis primaria",
                        "Iniciar prednisona a dosis altas de 60 mg/día sin drenar el absceso",
                        "Antibióticos IV, drenaje percutáneo guiado por TC y optimización nutricional para programar resección electiva en 4–8 semanas",
                        "Estricturoplastia urgente a través de la pared del absceso",
                    ],
                    2,
                    "Drenar percutáneamente el absceso, enfriar el cuadro con antibióticos y optimizar nutrición permite luego una resección electiva segura con mucho menor riesgo de fuga y estoma.",
                ),
                preg(
                    "Una mujer de 32 años con enfermedad de Crohn y proctitis moderada presenta un absceso perianal asociado a fístula transesfintérica alta compleja confirmada por RM pélvica. ¿Cuál es la conducta quirúrgica más adecuada?",
                    [
                        "Fistulotomía directa de todo el trayecto en un solo tiempo",
                        "Proctectomía abdominoperineal de primera intención",
                        "Observación únicamente con antibióticos orales sin drenar el absceso",
                        "Exploración bajo anestesia, drenaje del absceso y colocación de setón laxo no cortante combinados con terapia biológica anti-TNF",
                    ],
                    3,
                    "En Crohn perianal complejo, el drenaje más setón no cortante combinado con anti-TNF controla la sepsis preservando la continencia; la fistulotomía causa incontinencia y mala cicatrización.",
                ),
                preg(
                    "Un paciente de 27 años hospitalizado por colitis ulcerosa aguda grave (9 evacuaciones sanguinolentas/día, FC 108 lpm, Hb 9.4 g/dL) recibe hidrocortisona IV durante 3 días. Al tercer día persiste con 9 evacuaciones/día y PCR de 68 mg/L. Según los criterios de Oxford, ¿cuál es la conducta correcta?",
                    [
                        "Reconocer falla a esteroides IV (riesgo ~85 % de colectomía), coordinar con cirugía e iniciar rescate médico (infliximab o ciclosporina) con reevaluación estricta en 48–72 h",
                        "Continuar hidrocortisona IV aislada durante 14 días más antes de modificar conducta",
                        "Realizar colonoscopía completa con preparación osmótica para biopsiar el ciego",
                        "Administrar loperamida a dosis máximas para disminuir el número de evacuaciones",
                    ],
                    0,
                    "Los criterios de Oxford al día 3 (>8 evacuaciones o 3–8 con PCR >45 mg/L) exigen escalar inmediatamente a rescate médico (infliximab/ciclosporina) o colectomía, evitando loperamida y colonoscopía completa.",
                ),
                preg(
                    "Un varón de 33 años con CUCI refractaria a esteroides e infliximab desarrolla distensión abdominal, fiebre de 38.9 °C, FC 124 lpm y radiografía con colon transverso de 7.2 cm sin neumoperitoneo. ¿Qué intervención quirúrgica de urgencia está indicada?",
                    [
                        "Proctocolectomía total con construcción inmediata de reservorio ileoanal en J sin estoma",
                        "Colectomía abdominal subtotal con ileostomía terminal de Brooke y preservación del muñón rectal (cirugía en 3 tiempos)",
                        "Ileostomía en asa descompresiva dejando el megacolon tóxico in situ",
                        "Hemicolectomía derecha laparoscópica con anastomosis ileotransversa",
                    ],
                    1,
                    "En megacolon tóxico o CUAG refractaria se indica colectomía abdominal subtotal + ileostomía terminal + muñón rectal cerrado/subcutáneo (primer tiempo de 3), difiriendo proctectomía e IPAA.",
                ),
                preg(
                    "Respecto al manejo farmacológico preoperatorio de un paciente programado para resección ileocecal electiva por enfermedad de Crohn, ¿cuál afirmación es correcta según la evidencia actual (PUCCINI y ECCO)?",
                    [
                        "El infliximab es el principal factor causal de fuga anastomótica y debe suspenderse obligatoriamente 6 meses antes",
                        "La prednisona a 40 mg/día protege las anastomosis intestinales al reducir el edema mucoso",
                        "La prednisona >=20 mg/día aumenta significativamente la sepsis y fuga anastomótica, por lo que debe destetarse si es posible; los biológicos por sí solos no obligan a diferir cirugía",
                        "La tromboprofilaxis con HBPM está contraindicada en pacientes con EII por riesgo hemorrágico",
                    ],
                    2,
                    "Los corticosteroides sistémicos (>=20 mg/día) son el predictor farmacológico más fuerte de complicaciones sépticas en EII, a diferencia de los anti-TNF (estudio PUCCINI).",
                ),
                preg(
                    "¿Cuál es la complicación tardía más frecuente tras una proctocolectomía restauradora con reservorio ileoanal en J (IPAA) por colitis ulcerosa y cómo suele tratarse inicialmente?",
                    [
                        "Isquemia mesentérica aguda; embolectomía de urgencia",
                        "Carcinoma epidermoide del íleon; radioterapia pélvica",
                        "Vólvulo del reservorio; desmontaje definitivo inmediato",
                        "Pouchitis (inflamación aguda del reservorio); antibióticos orales como ciprofloxacino o metronidazol",
                    ],
                    3,
                    "La pouchitis afecta hasta al 40–50 % de los pacientes con IPAA a lo largo del seguimiento y responde habitualmente a cursos cortos de ciprofloxacino o metronidazol.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta R2: colitis ulcerosa aguda grave refractaria y cirugía en 3 tiempos",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Gastroenterología solicita valoración quirúrgica conjunta de una mujer de 29 años con colitis ulcerosa extensa que ingresa con 10 evacuaciones sanguinolentas diarias, temperatura 38.3 °C, FC 114 lpm, Hb 9.1 g/dL y PCR 82 mg/L. ¿Cuál medida inicial debe acompañarse junto con los esteroides IV desde el primer día?",
                        "opciones": [
                            {"t": "Programar colonoscopía total con preparación de polietilenglicol y administrar loperamida para frenar la diarrea", "ok": False, "ir": "n1", "fb": "Contraindicado: tanto la colonoscopía completa como los antidiarreicos precipitan megacolon tóxico y perforación en CUAG."},
                            {"t": "Descartar C. difficile y CMV (rectosigmoidoscopía flexible limitada), iniciar tromboprofilaxis con HBPM, corregir K+/Mg2+ y reevaluar respuesta al día 3 con criterios de Oxford", "ok": True, "ir": "n2", "fb": "Manejo integral perfecto: proteges contra trombosis, descartas patógenos simuladores y defines el hito objetivo del día 3."},
                            {"t": "Llevarla a proctocolectomía total urgente esa misma noche antes de probar esteroides IV", "ok": False, "ir": "n1", "fb": "Prematuro sin complicaciones agudas (perforación, megacolon o sangrado masivo): ~60 % de los pacientes responden a esteroides IV."},
                        ],
                    },
                    "n2": {
                        "texto": "Al día 3 persiste con 9 evacuaciones/día y PCR 74 mg/L; se administra infliximab de rescate. Cuatro días después la paciente presenta mayor dolor abdominal, FC 126 lpm, albúmina 2.2 g/dL y la radiografía muestra colon transverso de 6.7 cm (megacolon tóxico). ¿Qué cirugía de urgencia realizas?",
                        "opciones": [
                            {"t": "Proctocolectomía total con reservorio ileoanal en J (IPAA) e ileostomía protectora en un solo tiempo", "ok": False, "ir": "n2", "fb": "Alto riesgo de mortalidad y pérdida del reservorio: nunca se hace disección pélvica ni IPAA en megacolon tóxico con albúmina 2.2 g/dL y esteroides altos."},
                            {"t": "Colectomía abdominal subtotal con ileostomía terminal tipo Brooke y manejo seguro del muñón rectal (subcutáneo o cerrado con sonda rectal descompresiva)", "ok": True, "ir": "n3", "fb": "Cirugía salvadora estándar (tiempo 1 de 3): erradicas el colon tóxico rápidamente, evitas sepsis pélvica y preservas la opción reconstructiva."},
                            {"t": "Aumentar esteroides IV y esperar otros 7 días con sonda nasogástrica", "ok": False, "ir": "n2", "fb": "Retraso fatal ante falla a rescate médico y megacolon tóxico instaurado: el riesgo de perforación libre es inminente."},
                        ],
                    },
                    "n3": {
                        "texto": "Cinco meses después, la patología confirmó CUCI sin rasgos de Crohn; la paciente recuperó 9 kg de peso, tiene albúmina 4.1 g/dL y suspendió por completo esteroides e inmunosupresores. Desea reconstrucción del tránsito. ¿Cuál es el siguiente paso?",
                        "opciones": [
                            {"t": "Anastomosar directamente el íleon al muñón rectal remanente sin retirar el recto enfermo", "ok": False, "ir": "n3", "fb": "Inadecuado en la mayoría de CUCI con proctitis activa por alto riesgo de recurrencia inflamatoria y cáncer rectal residual."},
                            {"t": "Realizar el segundo tiempo: proctectomía laparoscópica con reservorio ileoanal en J (IPAA) e ileostomía en asa protectora, para cerrar el estoma 8–12 semanas después tras pouchografía normal", "ok": True, "ir": "fin", "fb": "Reconstrucción óptima en 3 tiempos: el abordaje laparoscópico además reduce adherencias pélvicas y protege mejor la fertilidad en una mujer joven."},
                            {"t": "Mantener la ileostomía terminal de forma permanente obligatoria por haber tenido megacolon tóxico", "ok": False, "ir": "n3", "fb": "Falso: haber requerido colectomía subtotal de urgencia no impide una reconstrucción exitosa con reservorio en J una vez recuperada."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste criterios de Truelove-Witts y Oxford, cirugía salvadora en 3 tiempos y reconstrucción segura con reservorio ileoanal en J.",
                    },
                },
            },
            "guias": [
                {"nombre": "ECCO — Guidelines on Therapeutics in Crohn's Disease: Surgical Treatment (Adamina M et al., J Crohns Colitis)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31804570/"},
                {"nombre": "ECCO — Guidelines on Therapeutics in Ulcerative Colitis: Surgical Treatment (Spinelli A et al., J Crohns Colitis)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/34643668/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Surgical Management of Crohn's Disease (Lightner AL et al., Dis Colon Rectum)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32692069/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Surgical Management of Ulcerative Colitis (Holubar SD et al., Dis Colon Rectum)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33853087/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b3-coloproctologia-intermedia",
            "numero": 5,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Coloproctología intermedia",
            "subtitulo": "Fístulas anales complejas (Parks, Goodsall, RM pélvica y cirugía preservadora LIFT/colgajo), enfermedad pilonidal fuera de línea media, prolapso rectal completo y vólvulo de sigmoides frente a ciego",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación de Parks y técnica LIFT, colgajo de Karydakis y Bascom cleft-lift, rectopexia ventral vs. Altemeier/Delorme y algoritmo de vólvulo sigmoideo y cecal",
            "preguntaInicial": "Un varón de 42 años presenta un orificio fistuloso externo a 4 cm del margen anal en cuadrante anterior con supuración crónica y una RM pélvica que confirma trayecto transesfintérico alto atravesando >50 % del esfínter anal externo: ¿por qué está contraindicada la fistulotomía directa y qué estrategia escalonada preservadora de esfínter debes emplear?",
            "resumen": {
                "intro": "La coloproctología intermedia reúne cuatro entidades frecuentes donde una decisión técnica errónea produce incontinencia fecal, recurrencia crónica o perforación mortal: fístulas anales complejas, enfermedad pilonidal, prolapso rectal completo y vólvulos colónicos. Dominar técnicas preservadoras de esfínter como LIFT o colgajo de avance, el cierre fuera de línea media pilonidal, la elección abdominal o perineal en prolapso y la diferencia crítica entre vólvulo de sigmoides y ciego define la práctica coloproctológica R2.",
                "secciones": [
                    {
                        "titulo": "Anatomía de fístulas anales complejas: clasificación de Parks, regla de Goodsall y RM pélvica",
                        "rotulos": [
                            "Clasificación de Parks",
                            "Fístula simple vs. compleja",
                            "Regla de Goodsall",
                            "Valor de la RM pélvica",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b3-svg-coloproctologia",
                            "Algoritmos R2 de coloproctología intermedia: fístulas anales complejas, sinus pilonidal, prolapso rectal y vólvulo colónico.",
                        ),
                        "puntos": [
                            "La clasificación de Parks agrupa las fístulas criptoglandulares según su relación con los esfínteres en cuatro tipos: interesfintérica (~45 %, entre esfínter interno y externo), transesfintérica (~30 %, atraviesa el esfínter externo hacia la fosa isquiorrectal), supraesfintérica (~20 %, asciende sobre el puborrectal) y extraesfintérica (~5 %, atraviesa elevadores desde el recto por trauma, Crohn o iatrogenia).",
                            "Las guías ASCRS 2022 distinguen fístulas simples (interesfintéricas o transesfintéricas bajas con <30 % del esfínter externo, trayecto único, sin Crohn ni radioterapia) de fístulas complejas: compromiso >30 % del esfínter externo, trayectos supra/extraesfintéricos, anteriores en mujeres (esfínter anterior más corto), múltiples o en herradura, recurrentes, Crohn, irradiación o incontinencia previa.",
                            "La regla de Goodsall predice el trayecto trazando una línea transversal anal: orificios externos anteriores siguen un trayecto recto radial hacia la cripta vecina, mientras que los posteriores curvan hacia la línea media posterior (excepción: anteriores a >3 cm del margen anal suelen curvarse hacia atrás). Nunca debe forzarse un estilete creando falsa vía.",
                            "Ante toda fístula compleja, recurrente, en herradura o con enfermedad de Crohn, la resonancia magnética (RM) pélvica con protocolo de fístula anal es el estándar de oro preoperatorio (precisión >90 % para mapear altura esfinteriana, colecciones ocultas y extensiones supraelevadoras); la ecografía endoanal 3D complementa la evaluación de defectos esfinterianos previos.",
                        ],
                    },
                    {
                        "titulo": "Manejo quirúrgico de fístulas anales: fistulotomía simple frente a cirugía preservadora de esfínter",
                        "rotulos": [
                            "Fistulotomía en bajas simples",
                            "Setón de drenaje laxo",
                            "Colgajo de avance endorrectal",
                            "Técnica LIFT paso a paso",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de sutura sin tensión y cierre preciso aplicables a colgajos de avance, técnica LIFT y reconstrucción fuera de línea media.",
                        ),
                        "puntos": [
                            "La fistulotomía (puesta a plano abriendo el trayecto y legrando granulación) logra curación >90–95 %, pero se reserva estrictamente para fístulas bajas simples (<30 % del esfínter externo) con continencia basal íntegra y fuera de la cara anterior femenina; dividir más de un tercio del esfínter externo o el puborrectal provoca incontinencia devastadora.",
                            "En fístulas complejas con sepsis activa o trayecto inmaduro, el primer paso es drenar cualquier absceso y colocar un setón laxo de drenaje (silastic o vessel loop sin apretar) durante 6–12 semanas para controlar la infección y madurar el trayecto antes del cierre definitivo, evitando setones cortantes apretados por su elevada incontinencia.",
                            "El colgajo de avance endorrectal (mucosa, submucosa y fibras superficiales del esfínter interno) oblitera el orificio interno sin dividir el esfínter externo, con éxito del 60–75 % e incontinencia mínima. Exige base ancha (relación base:vértice >=2:1), avance sin tensión sobre el orificio suturado y ausencia de proctitis activa.",
                            "La ligadura del trayecto fistuloso en el plano interesfintérico (técnica LIFT) aborda el surco interesfintérico, diseca el trayecto maduro, lo liga doblemente y lo secciona sin dividir fibras esfinterianas. Alcanza 65–80 % de curación con prácticamente 0 % de incontinencia de novo, consolidándose como primera línea en fístulas transesfintéricas altas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 35 años multípara acude con fístula anal transesfintérica anterior que involucra el 40 % del esfínter externo según RM pélvica, sin absceso activo y con trayecto ya maduro tras 8 semanas con setón de drenaje. ¿Por qué evitas la fistulotomía y qué dos opciones definitivas son ideales?",
                            "respuesta": "Una fistulotomía anterior en mujer que divide >30 % del esfínter externo conlleva altísimo riesgo de incontinencia fecal. Las dos opciones preservadoras de elección son la técnica LIFT (ligadura interesfintérica del trayecto) o un colgajo de avance endorrectal.",
                        },
                    },
                    {
                        "titulo": "Enfermedad y sinus pilonidal: absceso agudo y cierre fuera de línea media",
                        "rotulos": [
                            "Fisiopatología del surco",
                            "Absceso pilonidal agudo",
                            "Falla del cierre en línea media",
                            "Bascom cleft-lift y Karydakis",
                        ],
                        "puntos": [
                            "La enfermedad pilonidal es adquirida por inserción de vello suelto en folículos dilatados de la línea media del surco interglúteo bajo fricción y presión negativa, generando reacción a cuerpo extraño, fositas (pits) y trayectos sinusales subcutáneos cefálicos o laterales.",
                            "En el absceso pilonidal agudo, el tratamiento urgente es incisión y drenaje LATERAL a la línea media bajo anestesia local o sedación, evacuando pus y vello. Las guías ASCRS 2019 evitan antibióticos sistémicos de rutina salvo celulitis extensa, inmunosupresión o toxicidad; hasta 40–50 % curan tras drenaje correcto y depilación.",
                            "En enfermedad crónica, la escisión con cierre primario en línea media tiene alta dehiscencia y recurrencia (15–30 %) al perpetuar el surco profundo e hipóxico; la escisión abierta por segunda intención reduce algo la recidiva pero implica 2–3 meses de curaciones dolorosas.",
                            "El estándar moderno (ASCRS 2019) son las técnicas de escisión con cierre FUERA de línea media y aplanamiento del surco: colgajo de Karydakis (escisión elíptica excéntrica con avance contralateral) y Bascom cleft-lift (colgajo cutáneo delgado que remodela el surco sin llegar a fascia sacra), ambos con recurrencia <5 %; en enfermedad mínima pueden usarse técnicas mínimamente invasivas (pit-picking).",
                        ],
                    },
                    {
                        "titulo": "Prolapso rectal completo: evaluación funcional y abordajes abdominales vs. perineales",
                        "rotulos": [
                            "Prolapso completo vs. mucoso",
                            "Estudio preoperatorio",
                            "Abordaje abdominal (rectopexia)",
                            "Perineales Altemeier y Delorme",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Control de campo estéril, selección de abordaje laparoscópico o perineal y manejo seguro de implantes protésicos en coloproctología.",
                        ),
                        "puntos": [
                            "El prolapso rectal completo (procidencia) consiste en la protrusión circunferencial de TODAS las capas de la pared rectal a través del ano, caracterizado clásicamente por pliegues mucosos concéntricos (a diferencia de los pliegues radiales del prolapso mucoso o las hemorroides grado IV). Afecta sobre todo a mujeres mayores multíparas y se asocia con incontinencia fecal (50–75 %), estreñimiento severo, úlcera rectal solitaria y piso pélvico debilitado.",
                            "Antes de elegir la operación se requiere colonoscopía (para descartar una lesión neoplásica actuando como cabeza de intususcepción), evaluación de continencia, estreñimiento y prolapso multicompartimental (vesical/uterino) mediante defecografía por RM si existe sospecha de enterocele o rectocele asociado, así como estratificación cuidadosa del riesgo anestésico y fragilidad fisiológica.",
                            "En pacientes médicamente aptos, los abordajes abdominales (preferentemente laparoscópicos o robóticos) ofrecen las tasas más bajas de recurrencia (<5–10 %) y mejor recuperación de continencia. La rectopexia ventral laparoscópica con malla (técnica de D'Hoore) diseca únicamente el tabique rectovaginal anterior preservando los ligamentos laterales y nervios autonómicos, por lo que mejora tanto la continencia como el estreñimiento; en pacientes con dolicosigmoides y estreñimiento severo de tránsito lento se puede optar por rectopexia con resección sigmoidea (procedimiento de Frykman-Goldberg) sin malla.",
                            "En ancianos frágiles, alto riesgo anestésico (ASA III–IV) o prolapso incarcerado con isquemia que impide reducción (intentar azúcar granulada osmótica si es viable sin estrangulación), se prefieren abordajes perineales bajo anestesia regional o general ligera: el procedimiento de Altemeier (proctosigmoidectomía perineal con anastomosis coloanal y plastia de elevadores, ideal para prolapsos largos >5 cm o estrangulados) y el procedimiento de Delorme (mucosectomía circunferencial y plicatura de la capa muscular, ideal para prolapsos cortos <4–5 cm). Aunque tienen menor morbilidad perioperatoria, su recurrencia es mayor (15–30 %).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 84 años frágil (ASA IV, cardiopatía isquémica grave) presenta prolapso rectal completo de 8 cm irreductible pero viable con incontinencia severa. ¿Qué intervención ofrece mejor balance riesgo-beneficio y por qué?",
                            "respuesta": "Procedimiento perineal de Altemeier (proctosigmoidectomía perineal con plastia anterior de elevadores) bajo bloqueo regional: evita la morbilidad abdominal/neumoperitoneo en una paciente ASA IV y resuelve prolapsos largos (>5 cm) o irreductibles.",
                        },
                    },
                    {
                        "titulo": "Vólvulo de sigmoides: diagnóstico, descompresión endoscópica y cirugía definitiva",
                        "rotulos": [
                            "Factores y clínica clásica",
                            "Signos en radiografía y TC",
                            "Detorsión endoscópica urgente",
                            "Sigmoidectomía definitiva",
                        ],
                        "puntos": [
                            "El vólvulo de sigmoides representa el 60–75 % de los vólvulos colónicos y ocurre por torsión axial de un colon sigmoideo redundante (dolicosigmoides) alrededor de un mesocolon largo con base estrecha. Predomina en ancianos institucionalizados, pacientes con trastornos neurológicos o psiquiátricos, estreñimiento crónico, laxantes crónicos o megacolon chagásico, presentándose con distensión abdominal masiva asimétrica, timpanismo intenso y ausencia de canalización de gases.",
                            "La radiografía simple de abdomen muestra un asa sigmoidea masivamente dilatada en forma de 'grano de café' o 'U invertida' que emerge desde la pelvis hacia el cuadrante superior derecho con convergencia de tres líneas hacia la pelvis. En pacientes estables, la TC abdominopélvica confirma el diagnóstico con certeza (signo del remolino mesentérico o whirl sign) y descarta neumoperitoneo, neumatosis parietal o isquemia.",
                            "En el paciente sin peritonitis, sin choque ni signos de necrosis o perforación en la TC, el tratamiento urgente de primera línea (guías ASCRS 2021) es la descompresión endoscópica con sigmoidoscopio flexible (éxito del 75–90 %), que permite visualizar directamente la mucosa para descartar isquemia negruzca y dejar temporalmente una sonda rectal suave (24–48 h) para evitar retorsión inmediata. Si durante la endoscopía se observa mucosa necrótica o hemorrágica oscura, se suspende de inmediato y se pasa a cirugía urgente.",
                            "Dado que la tasa de recurrencia tras descompresión endoscópica exclusiva supera el 40–60 % —con elevada mortalidad en episodios sucesivos—, se recomienda realizar sigmoidectomía electiva con anastomosis primaria (idealmente durante la misma hospitalización índice una vez preparada y estabilizada la paciente). Cuando existe peritonitis, perforación, necrosis endoscópica o falla a la detorsión, se indica laparotomía urgente con resección sigmoidea (Hartmann si inestable/contaminado o anastomosis primaria si estable y viable); nunca debe hacerse detorsión simple intraoperatoria de un colon gangrenado antes de controlar el pedículo vascular.",
                        ],
                    },
                    {
                        "titulo": "Vólvulo de ciego: fisiopatología distinta e indicación de cirugía urgente inmediata",
                        "rotulos": [
                            "Anatomía y paciente típico",
                            "Imagenología diferenciadora",
                            "Fracaso de endoscopía",
                            "Hemicolectomía derecha ya",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Compromiso vascular mesentérico, isquemia colónica y prevención de perforación en la obstrucción en asa cerrada del vólvulo cecal y sigmoideo.",
                        ),
                        "puntos": [
                            "El vólvulo de ciego (25–40 % de los vólvulos colónicos) se debe a una fijación embriológica incompleta del ciego y colon ascendente al retroperitoneo, permitiendo su rotación axial (90 % de los casos, generalmente en sentido horario junto con el íleon terminal) o su plegamiento anterior sobre el colon ascendente (báscula cecal, ~10 %). A diferencia del vólvulo de sigmoides, afecta característicamente a pacientes más jóvenes (40–60 años), con predominio femenino o antecedente de cirugía abdominal previa o embarazo.",
                            "El cuadro clínico simula una obstrucción intestinal aguda con dolor cólico intenso, distensión, náusea y vómitos tempranos (por obstrucción a nivel de la válvula ileocecal). La radiografía abdominal muestra un ciego enormemente dilatado desplazado hacia el cuadrante superior izquierdo con un único gran nivel hidroaéreo y ausencia de gas en el colon distal; la TC confirma el signo del remolino en los vasos ileocólicos, el 'pico de pájaro' en el colon ascendente y evalúa signos de estrangulación.",
                            "A diferencia radical del vólvulo de sigmoides, el intento de descompresión colonoscópica en el vólvulo de ciego tiene tasas de éxito muy bajas (<20–30 %), altísimo riesgo de perforación iatrogénica y demora fatalmente la cirugía definitiva. Por ello, las guías ASCRS 2021 contraindican la descompresión endoscópica de rutina y establecen que el vólvulo de ciego es una indicación de cirugía urgente sin demora.",
                            "El procedimiento de elección en el vólvulo de ciego —esté el ciego viable o necrótico— es la hemicolectomía derecha (resección ileocecal y de colon ascendente) con anastomosis ileocólica primaria en pacientes estables, o ileostomía terminal con fístula mucosa en pacientes con choque séptico, peritonitis fecal o inestabilidad grave. Las técnicas no resectivas (cecopexia o cecostomía) presentan recurrencias de 15–40 % y alta tasa de complicaciones, por lo que se reservan exclusivamente a pacientes moribundos con ciego completamente viable incapaces de tolerar una resección.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Tabla decisoria R2: Coloproctología intermedia",
                    "columnas": ["Entidad clínica", "Estudio diagnóstico clave", "Manejo de primera línea", "Error crítico que evitar"],
                    "filas": [
                        ["Fístula anal compleja (>30 % EAE)", "RM pélvica + exploración bajo anestesia", "Drenaje + setón laxo -> LIFT o colgajo de avance", "Fistulotomía directa (incontinencia fecal)"],
                        ["Sinus pilonidal crónico", "Evaluación clínica del surco interglúteo", "Cierre fuera de línea media (Bascom cleft-lift / Karydakis)", "Cierre primario en línea media (alta recurrencia)"],
                        ["Prolapso rectal completo", "Colonoscopía + valoración funcional/ASA", "Rectopexia ventral lap. (aptos) vs. Altemeier/Delorme (frágiles)", "Confundir con hemorroides (pliegues radiales vs. concéntricos)"],
                        ["Vólvulo de sigmoides estable", "Rx ('grano de café') + TC ('remolino')", "Detorsión endoscópica + sigmoidectomía electiva", "Alta sin cirugía electiva (recurrencia 40–60 %)"],
                        ["Vólvulo de ciego", "TC con signo del remolino ileocólico", "Cirugía urgente inmediata: hemicolectomía derecha", "Intentar colonoscopía descompresiva retrasando cirugía"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar fistulotomía directa en una fístula transesfintérica alta (>30 % del esfínter externo), supraesfintérica o anterior femenina, causando incontinencia fecal irreversible.",
                    "Colocar un setón cortante apretado en lugar de un setón de drenaje laxo en fístulas complejas o enfermedad de Crohn.",
                    "Suturar en la línea media del surco interglúteo tras resecar un quiste pilonidal crónico, garantizando dehiscencia y recurrencia elevada.",
                    "Intentar descompresión colonoscópica en un vólvulo de ciego (bajo éxito y alto riesgo de perforación) en vez de realizar hemicolectomía derecha urgente.",
                    "Persistir en detorsión endoscópica de un vólvulo de sigmoides al visualizar mucosa colónica violácea o necrótica o ante signos peritoneales.",
                    "Egresar a un paciente tras detorsión endoscópica exitosa de vólvulo sigmoideo sin planificar sigmoidectomía electiva pronta pese a ser candidato quirúrgico.",
                ],
                "perlas": [
                    "La técnica LIFT (ligadura interesfintérica del trayecto fistuloso) cura 65–80 % de las fístulas transesfintéricas altas con prácticamente 0 % de incontinencia de novo.",
                    "En enfermedad pilonidal crónica, desplazar la cicatriz fuera de la línea media y aplanar el surco (Bascom cleft-lift o Karydakis) reduce la recurrencia por debajo del 5 %.",
                    "El prolapso rectal completo presenta pliegues mucosos concéntricos de espesor total; el prolapso mucoso y hemorroidal presenta pliegues radiales.",
                    "En prolapso rectal completo: rectopexia ventral laparoscópica en pacientes aptos (recurrencia <5–10 %) y Altemeier (>5 cm) o Delorme (<4–5 cm) en ancianos frágiles.",
                    "Vólvulo de sigmoides sin necrosis: descompresión endoscópica urgente + sigmoidectomía electiva en el mismo ingreso o a corto plazo.",
                    "Vólvulo de ciego: nunca confiar en descompresión endoscópica; corresponde hemicolectomía derecha urgente sin demora.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 3 con coloproctología intermedia: cuatro patologías frecuentes donde la anatomía y el criterio R2 marcan la diferencia entre curar sin secuelas o provocar incontinencia, recurrencia o perforación colónica.",
                "puentes": [
                    "Empecemos mapeando las fístulas anales complejas mediante la clasificación de Parks, la regla de Goodsall y el papel indispensable de la RM pélvica.",
                    "A continuación contrastaremos la fistulotomía simple frente a las técnicas preservadoras de esfínter: setón laxo, colgajo de avance endorrectal y técnica LIFT.",
                    "En tercer lugar revisaremos la enfermedad pilonidal: cómo drenar el absceso agudo lateralmente y por qué Bascom cleft-lift y Karydakis superan al cierre en línea media.",
                    "Luego abordaremos el prolapso rectal completo y cómo elegir entre rectopexia ventral laparoscópica y los procedimientos perineales de Altemeier y Delorme.",
                    "Después analizaremos el vólvulo de sigmoides: signos radiológicos, descompresión endoscópica segura y la necesidad de sigmoidectomía definitiva.",
                    "Finalizaremos comparándolo cara a cara con el vólvulo de ciego, explicando por qué exige hemicolectomía derecha urgente sin demora endoscópica.",
                ],
                "cierre": "Preservar el esfínter en fístulas complejas, salir de la línea media en enfermedad pilonidal, individualizar el prolapso según fragilidad y distinguir sigmoides de ciego en vólvulos completan tu arsenal coloproctológico R2.",
            },
            "tarjetas": [
                card("¿Cuáles son los cuatro tipos de fístula anal en la clasificación de Parks?", "Interesfintérica (~45 %), transesfintérica (~30 %), supraesfintérica (~20 %) y extraesfintérica (~5 %), definidos según su relación con los esfínteres interno, externo y elevadores."),
                card("¿Qué predice la regla de Goodsall sobre el trayecto de una fístula anal criptoglandular?", "Orificios externos anteriores a la línea transversa anal suelen ir rectos a la cripta más cercana; orificios posteriores suelen curvarse hacia la línea media posterior (excepción: anteriores >3 cm)."),
                card("¿Qué criterios definen una fístula anal compleja según las guías ASCRS 2022?", "Compromiso >30 % del esfínter externo, trayecto supra/extraesfintérico, localización anterior en mujer, trayectos múltiples o en herradura, recurrencia, enfermedad de Crohn, radioterapia o incontinencia previa."),
                card("¿En qué consiste exactamente la técnica LIFT para fístulas anales complejas?", "Ligadura del trayecto fistuloso en el plano interesfintérico: se aborda el surco interesfintérico, se liga doblemente y se secciona el trayecto maduro sin dividir fibras del esfínter (0 % incontinencia de novo)."),
                card("¿Qué papel cumple el setón laxo de drenaje antes de realizar LIFT o un colgajo de avance endorrectal?", "Controla la sepsis aguda y permite la maduración fibrosa del trayecto durante 6–12 semanas sin lesionar el aparato esfinteriano."),
                card("¿Cómo debe realizarse el drenaje urgente de un absceso pilonidal agudo?", "Incisión y drenaje desplazados lateralmente fuera de la línea media del surco interglúteo, evacuando pus y vello, sin antibióticos sistémicos de rutina salvo celulitis extensa o inmunosupresión."),
                card("¿Por qué los procedimientos de Bascom cleft-lift y Karydakis son superiores al cierre primario en línea media en sinus pilonidal crónico?", "Porque lateralizan la cicatriz fuera del surco hipóxico y aplanan el pliegue interglúteo, logrando tasas de recurrencia <5 % y menor dehiscencia frente al 15–30 % del cierre medial."),
                card("¿Cómo se distingue clínicamente en la exploración un prolapso rectal completo de un prolapso mucoso o hemorroidal?", "El prolapso rectal completo (espesor total) exhibe pliegues mucosos concéntricos circunferenciales, mientras que el prolapso mucoso o hemorroidal muestra pliegues radiales."),
                card("¿Qué abordaje quirúrgico se prefiere en prolapso rectal completo en pacientes aptos frente a ancianos frágiles ASA IV?", "En aptos: abordaje abdominal como rectopexia ventral laparoscópica (recurrencia <5–10 %); en ancianos frágiles: abordaje perineal tipo Altemeier (prolapso largo >5 cm) o Delorme (corto <4–5 cm)."),
                card("¿Cuál es el manejo de primera línea del vólvulo de sigmoides sin signos de necrosis, peritonitis ni perforación?", "Descompresión urgente mediante sigmoidoscopía flexible (evaluando viabilidad mucosa) con sonda rectal temporal, seguida de sigmoidectomía electiva para evitar recurrencia del 40–60 %."),
                card("¿Cuál es la diferencia fundamental en el manejo urgente entre el vólvulo de sigmoides estable y el vólvulo de ciego?", "El vólvulo de sigmoides estable se descomprime primero por endoscopía; el vólvulo de ciego contraindica la endoscopía de rutina y exige cirugía urgente inmediata (hemicolectomía derecha)."),
                card("¿Por qué la hemicolectomía derecha supera a la cecopexia en el tratamiento quirúrgico del vólvulo de ciego?", "Porque elimina el riesgo de recurrencia (15–40 % con cecopexia) y resuelve cualquier isquemia oculta; se completa con anastomosis ileocólica primaria si el paciente está estable."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 38 años presenta una fístula anal con orificio externo a 3.5 cm del margen anal en el cuadrante posterolateral derecho. Según la RM pélvica, el trayecto atraviesa el 55 % del esfínter anal externo y no tiene absceso activo tras 10 semanas con setón de drenaje. ¿Cuál es la conducta quirúrgica más apropiada?",
                    [
                        "Técnica LIFT (ligadura interesfintérica del trayecto) o colgajo de avance endorrectal preservando el esfínter",
                        "Fistulotomía directa de todo el trayecto en un solo tiempo",
                        "Sustituir por un setón cortante fuertemente apretado semanalmente",
                        "Resección abdominoperineal con colostomía definitiva",
                    ],
                    0,
                    "Al involucrar >30 % del esfínter externo se trata de una fístula compleja donde la fistulotomía y los setones cortantes generan alta incontinencia; LIFT y colgajo de avance preservan el esfínter.",
                ),
                preg(
                    "Una mujer de 30 años presenta una fístula criptoglandular única con orificio externo a 1.5 cm del margen anal en posición posterior izquierda (hora 5). Según la regla de Goodsall, ¿dónde se espera encontrar con mayor probabilidad el orificio interno?",
                    [
                        "En la cripta más cercana siguiendo un trayecto recto radial en hora 5",
                        "En la línea media posterior (hora 6) siguiendo un trayecto curvo",
                        "En la línea media anterior (hora 12) rodeando todo el ano",
                        "Directamente en el tabique rectovaginal alto",
                    ],
                    1,
                    "Según la regla de Goodsall, los orificios externos situados detrás de la línea transversal anal suelen drenar mediante un trayecto curvo hacia la línea media posterior (hora 6).",
                ),
                preg(
                    "Un joven de 22 años acude con enfermedad pilonidal crónica recurrente tras dos drenajes previos, múltiples pits en el surco interglúteo profundo y trayecto crónico sin absceso agudo. ¿Qué técnica quirúrgica ofrece la menor tasa de recurrencia y dehiscencia según las guías ASCRS?",
                    [
                        "Escisión amplia hasta la fascia presacra con cierre primario hermético en la línea media",
                        "Antibióticos orales prolongados durante 8 semanas sin procedimiento quirúrgico",
                        "Escisión con cierre fuera de la línea media y aplanamiento del surco (Bascom cleft-lift o colgajo de Karydakis)",
                        "Fistulotomía anal interesfintérica combinada",
                    ],
                    2,
                    "Las técnicas fuera de línea media con aplanamiento del surco (Bascom cleft-lift y Karydakis) logran recurrencias <5 % y cicatrización rápida, superando al cierre en línea media.",
                ),
                preg(
                    "Una mujer de 58 años previamente sana (ASA I) consulta por prolapso rectal completo de 6 cm con pliegues concéntricos, acompañado de incontinencia a gases y heces líquidas. La colonoscopía es normal. ¿Cuál es el procedimiento quirúrgico con menor tasa de recurrencia a largo plazo?",
                    [
                        "Hemorroidectomía excisional de Milligan-Morgan",
                        "Ligadura con bandas elásticas en consultorio",
                        "Procedimiento perineal de Delorme exclusivo",
                        "Rectopexia ventral laparoscópica con malla (preservando nervios laterales)",
                    ],
                    3,
                    "En pacientes aptos para cirugía abdominal, la rectopexia ventral laparoscópica logra las tasas más bajas de recurrencia (<5–10 %) y mejora tanto la continencia como el estreñimiento.",
                ),
                preg(
                    "Un varón de 86 años institucionalizado, con insuficiencia cardiaca avanzada y EPOC dependiente de oxígeno (ASA IV), presenta un prolapso rectal completo de 7 cm muy sintomático con sangrado frecuente. ¿Cuál es la intervención quirúrgica más adecuada?",
                    [
                        "Proctosigmoidectomía perineal (procedimiento de Altemeier) con plastia de elevadores bajo anestesia regional",
                        "Rectopexia con resección sigmoidea abierta bajo anestesia general prolongada",
                        "Colectomía total laparoscópica con ileorrectoanastomosis",
                        "Colostomía transversa sin tratar el prolapso",
                    ],
                    0,
                    "En ancianos muy frágiles (ASA IV) con prolapso largo (>5 cm), el procedimiento perineal de Altemeier minimiza el estrés cardiopulmonar y corrige eficazmente el prolapso.",
                ),
                preg(
                    "Un paciente de 74 años acude con distensión abdominal masiva y radiografía con signo clásico en 'grano de café' dirigido hacia el cuadrante superior derecho. Está afebril, normotenso y con abdomen timpanizado sin signos peritoneales ni isquemia en TC. ¿Cuál es la conducta inicial y el plan definitivo?",
                    [
                        "Laparotomía urgente con hemicolectomía derecha inmediata",
                        "Descompresión endoscópica urgente con sigmoidoscopio flexible (evaluando mucosa) seguida de sigmoidectomía electiva durante el ingreso o a corto plazo",
                        "Alta inmediata tras enema evacuante sin seguimiento quirúrgico",
                        "Administración de neostigmina IV como tratamiento curativo definitivo",
                    ],
                    1,
                    "El vólvulo de sigmoides sin signos de necrosis ni peritonitis se descomprime por endoscopía flexible y luego requiere sigmoidectomía electiva por su altísima recurrencia (40–60 %).",
                ),
                preg(
                    "Una mujer de 52 años consulta por dolor abdominal cólico agudo, vómitos y distensión. La TC muestra un ciego enormemente dilatado desplazado al cuadrante superior izquierdo con signo del remolino en vasos ileocólicos y ausencia de neumoperitoneo. Está hemodinámicamente estable. ¿Cuál es el tratamiento indicado?",
                    [
                        "Colonoscopía descompresiva seriada durante 48 horas y alta si resuelve",
                        "Sonda rectal de descompresión y neostigmina intravenosa",
                        "Cirugía urgente sin demora: hemicolectomía derecha con anastomosis ileocólica primaria",
                        "Observación con líquidos IV y prueba con gastrografin oral",
                    ],
                    2,
                    "En el vólvulo de ciego la colonoscopía tiene muy bajo éxito y alto riesgo de perforación; las guías ASCRS indican hemicolectomía derecha urgente sin demora.",
                ),
                preg(
                    "Durante la sigmoidoscopía urgente de un vólvulo de sigmoides en un paciente inicialmente estable, el endoscopista observa mucosa colónica violácea negruzca con ulceración hemorrágica a 25 cm del margen anal. ¿Qué acción debe ejecutarse de inmediato?",
                    [
                        "Insistir en completar la detorsión a máxima insuflación para recuperar el flujo",
                        "Dejar sonda rectal y vigilar evolución clínica durante 24 horas en piso",
                        "Administrar antibióticos orales y programar sigmoidectomía electiva en 4 semanas",
                        "Abortar de inmediato la endoscopía y trasladar al paciente a quirófano para laparotomía y resección sigmoidea urgente",
                    ],
                    3,
                    "La presencia de mucosa necrótica o isquémica grave en la endoscopía contraindica completar la detorsión por riesgo inminente de perforación y obliga a cirugía resectiva urgente.",
                ),
            ],
            "caso": {
                "titulo": "Consulta y guardia R2: decisiones críticas en coloproctología intermedia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "En consulta evalúas a un varón de 40 años con supuración perianal crónica y un orificio externo a 3.5 cm del margen anal en cuadrante anterior izquierdo. La RM pélvica describe una fístula transesfintérica alta que cruza el 50 % del esfínter anal externo con una pequeña colección interesfintérica de 2 cm. ¿Cuál es tu primer paso quirúrgico?",
                        "opciones": [
                            {"t": "Fistulotomía completa inmediata para lograr curación definitiva en una sola visita a quirófano", "ok": False, "ir": "n1", "fb": "Error grave: dividir 50 % del esfínter externo conlleva altísimo riesgo de incontinencia fecal permanente."},
                            {"t": "Exploración bajo anestesia con drenaje de la colección y colocación de setón laxo de drenaje durante 6–12 semanas para madurar el trayecto y luego realizar LIFT o colgajo de avance", "ok": True, "ir": "n2", "fb": "Estrategia impecable basada en ASCRS 2022: controlas la sepsis sin dañar el esfínter y preparas un cierre definitivo preservador."},
                            {"t": "Colocar un setón cortante apretado al máximo para dividir progresivamente el esfínter en 2 semanas", "ok": False, "ir": "n1", "fb": "Desaconsejado: los setones cortantes presentan tasas elevadas de incontinencia y dolor intenso frente a LIFT o colgajo de avance."},
                        ],
                    },
                    "n2": {
                        "texto": "Esa misma noche en guardia llega una mujer de 54 años con dolor cólico agudo, náuseas y distensión abdominal progresiva. PA 122/74 mmHg, FC 98 lpm, afebril. La TC abdominal demuestra un ciego de 11 cm rotado hacia el cuadrante superior izquierdo con signo del remolino en los vasos ileocólicos y leve edema parietal sin aire libre. ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {"t": "Solicitar colonoscopía urgente para descomprimir el vólvulo de ciego y observarla 48 horas", "ok": False, "ir": "n2", "fb": "Error clásico de examen y guardia: a diferencia del sigmoides, la colonoscopía en vólvulo de ciego fracasa en >70 % y arriesga perforación."},
                            {"t": "Indicar laparotomía o laparoscopía urgente sin demora para realizar hemicolectomía derecha con anastomosis ileocólica primaria", "ok": True, "ir": "n3", "fb": "Decisión exacta (ASCRS 2021): el vólvulo de ciego exige cirugía urgente inmediata, y la hemicolectomía derecha evita recurrencia e isquemia oculta."},
                            {"t": "Colocar sonda rectal gruesa y administrar neostigmina IV asumiendo síndrome de Ogilvie", "ok": False, "ir": "n2", "fb": "Contraindicado: existe torsión mecánica confirmada con signo del remolino, no pseudoobstrucción funcional."},
                        ],
                    },
                    "n3": {
                        "texto": "Al amanecer llega un segundo caso de vólvulo: un varón de 76 años con dolicosigmoides, abdomen masivamente timpanizado pero blando, sin fiebre ni acidosis, y TC con vólvulo de sigmoides típico sin signos de isquemia ni perforación. La sigmoidoscopía flexible logra detorsión exitosa con mucosa rosada viable. ¿Cómo completas su plan terapéutico?",
                        "opciones": [
                            {"t": "Egreso definitivo a casa sin cirugía porque la endoscopía resolvió por completo el vólvulo", "ok": False, "ir": "n3", "fb": "Alto riesgo de recurrencia (40–60 %) con mayor mortalidad en episodios subsecuentes si el paciente es candidato quirúrgico."},
                            {"t": "Dejar sonda rectal temporal 24–48 h, optimizar comorbilidades y programar sigmoidectomía electiva con anastomosis primaria (idealmente durante el mismo ingreso)", "ok": True, "ir": "fin", "fb": "Plan perfecto: la descompresión endoscópica transforma una urgencia en una colectomía electiva segura que previene la recidiva."},
                            {"t": "Realizar hemicolectomía derecha profiláctica porque el colon sigmoideo ya está descomprimido", "ok": False, "ir": "n3", "fb": "Incorrecto anatómicamente: el segmento redundante responsable es el colon sigmoideo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 3 completado con excelencia. Dominaste la cirugía preservadora de esfínter en fístulas complejas, la urgencia inmediata del vólvulo de ciego y el manejo escalonado del vólvulo de sigmoides.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Management of Anorectal Abscess, Fistula-in-Ano, and Rectovaginal Fistula (Gaertner WB et al., Dis Colon Rectum)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35850021/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Management of Pilonidal Disease (Johnson EK et al., Dis Colon Rectum)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30640830/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Treatment of Rectal Prolapse (Bordeianou L et al., Dis Colon Rectum)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28991074/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Management of Colonic Volvulus and Acute Colonic Pseudo-Obstruction (Alavi K et al., Dis Colon Rectum)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34016826/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(3, build_lessons(), anio="R2")
