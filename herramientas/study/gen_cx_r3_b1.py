"""Generador de Cirugía General R3 Bloque 1: Oncología Quirúrgica de Tracto Digestivo Superior.
Produce apps/study/galeria/cx-r3-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,850–2,100 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r3-b1-svg-cancer-esofago",
        "Cáncer de esófago y unión esofagogástrica",
        "Siewert I–III · TC/PET/USE/laparoscopía · CROSS y FLOT · Esofagectomía · Fuga y quilotórax",
        [
            (
                "SIEWERT Y ESTADIO",
                "Epicentro tumoral y estadificación multimodal",
                "Siewert I (+1 a +5 cm), II (-2 a +1 cm) y III (-5 a -2 cm). TC, PET-TC, ultrasonido endoscópico y laparoscopía en adenocarcinoma UEG.",
            ),
            (
                "NEOADYUVANCIA",
                "CROSS en escamoso y FLOT perioperatorio en adeno",
                "CROSS (carboplatino/paclitaxel + 41.4 Gy) estándar en escamoso. Según ESOPEC, FLOT perioperatorio supera a CROSS en adenocarcinoma.",
            ),
            (
                "ESOFAGECTOMÍA",
                "Ivor Lewis, McKeown y vía transhiatal",
                "Ivor Lewis (anastomosis intratorácica) para distal/Siewert I–II. McKeown (cervical) en proximal/medio. Transhiatal en reserva limitada.",
            ),
            (
                "FUGA Y QUILOTÓRAX",
                "Rescate endoluminal y control de quilotórax",
                "Fuga contenida: antibióticos, drenaje dirigido, stent o terapia de vacío endoluminal. Quilotórax >1 L/día: nutrición parenteral y ligadura.",
            ),
        ],
        nota="EndoVAC y stent rescatan fugas sin necrosis; en quilotórax >1 L/día ligar el conducto torácico.",
    )
    write_clinical_svg(
        "cx-r3-b1-svg-cancer-gastrico",
        "Cáncer gástrico: estadificación y cirugía D2",
        "Lauren y Borrmann · Lavado peritoneal · FLOT · Subtotal vs. total · D2 y Y de Roux · CDH1",
        [
            (
                "HISTOLOGÍA",
                "Lauren, Borrmann y conducta ante variante difusa",
                "Tipo intestinal (glándulas, mejor pronóstico) vs. difuso (células en anillo de sello, infiltrante). Borrmann I–IV define aspecto macroscópico.",
            ),
            (
                "ESTADIFICACIÓN",
                "TC, USE y laparoscopía diagnóstica",
                "Desde cT1b o cN+ realizar laparoscopía con lavado peritoneal citológico para descartar carcinomatosis oculta antes de iniciar FLOT.",
            ),
            (
                "CIRUGÍA Y D2",
                "Gastrectomía subtotal o total con disección D2",
                "Subtotal si margen proximal sano (3–5 cm según Lauren) en distal; total en proximal o difuso. D2 preserva bazo y páncreas, >=16 ganglios.",
            ),
            (
                "CDH1 Y SECUELAS",
                "Cáncer hereditario CDH1 y vigilancia",
                "Mutación patogénica CDH1: gastrectomía profiláctica total con confirmación de mucosa duodenal/esofágica. Vigilar fuga duodenal, dumping y B12.",
            ),
        ],
        nota="Una linfadenectomía D2 adecuada exige >=16 ganglios analizados y margen proximal sano sin bazo.",
    )
    write_clinical_svg(
        "cx-r3-b1-svg-gist-linfoma",
        "GIST avanzado y linfoma gástrico",
        "Miettinen/AFIP · Joensuu · KIT/PDGFRA · Imatinib · R0 sin ruptura · MALT y DLBCL",
        [
            (
                "RIESGO Y GENOTIPO",
                "Miettinen/AFIP, Joensuu y perfil molecular",
                "Riesgo según tamaño, mitosis, sitio y ruptura capsular. KIT exón 11 sensible a 400 mg; exón 9 requiere 800 mg; PDGFRA D842V es resistente.",
            ),
            (
                "IMATINIB",
                "Neoadyuvancia preservadora y adyuvancia 3 años",
                "Neoadyuvancia si el tamaño o sitio impiden resección con preservación orgánica. Adyuvancia por 3 años en riesgo alto o ruptura tumoral.",
            ),
            (
                "CIRUGÍA R0",
                "Resección en bloque sin ruptura tumoral",
                "Obtener margen R0 preservando la pseudocápsula; no se requiere disección ganglionar. En oligometástasis resecable combinar con imatinib.",
            ),
            (
                "LINFOMA GÁSTRICO",
                "MALT por H. pylori y DLBCL con esquema R-CHOP",
                "MALT estadio I–IIa suele remitir al erradicar H. pylori; DLBCL se trata con R-CHOP. Cirugía solo ante perforación, sangrado u obstrucción.",
            ),
        ],
        nota="La ruptura capsular de un GIST eleva el riesgo peritoneal; en DLBCL operar solo urgencias.",
    )
    write_clinical_svg(
        "cx-r3-b1-svg-bariatrica-revision",
        "Cirugía bariátrica avanzada y de revisión",
        "Hernia interna · Úlcera marginal · Estenosis · ERGE pos-LSG · Conversiones · Micronutrientes",
        [
            (
                "HERNIA INTERNA",
                "Petersen, brecha mesentérica y remolino",
                "Dolor cólico pos-BGYR obliga a descartar hernia interna aunque la TC sea dudosa; explorar ante sospecha clínica y cerrar ambas brechas.",
            ),
            (
                "ÚLCERA MARGINAL",
                "Tabaco, AINE, fístula gastrogástrica y estenosis",
                "IBP dosis alta, suspender tabaco y AINE, descartar H. pylori y fístula gastrogástrica. Estenosis: dilatación progresiva con balón.",
            ),
            (
                "ERGE Y REVISIÓN",
                "Barrett pos-LSG y conversiones escalonadas",
                "ERGE refractario o Barrett pos-LSG: convertir a BGYR. En reganancia: banda a LSG/BGYR; LSG a BGYR o SADI-S/switch según perfil metabólico.",
            ),
            (
                "DEFICIENCIAS",
                "Tiamina, B12, hierro, calcio y zinc de por vida",
                "Vómito persistente agota tiamina en semanas: administrar tiamina IV antes de dextrosa. Vigilar ferritina, vitamina D, calcio, B12 y zinc.",
            ),
        ],
        nota="En pos-BGYR, dolor cólico con TC en remolino obliga a explorar; dar tiamina antes de dextrosa.",
    )
    write_clinical_svg(
        "cx-r3-b1-svg-reoperacion-hiatal",
        "Reoperación antirreflujo y acalasia persistente",
        "Falla de Nissen · Estudio completo · Preservación vagal · Conversión BGYR · Re-Heller y POEM",
        [
            (
                "PATRÓN DE FALLA",
                "Envoltura deslizada, herniada o disrumpida",
                "Causas frecuentes: slipped Nissen, herniación intratorácica, rotación/tensión excesiva, disrupción o acalasia no diagnosticada al inicio.",
            ),
            (
                "ESTUDIO INTEGRAL",
                "Esofagograma, endoscopía, TC, manometría y pH",
                "Nunca reoperar a ciegas: documentar anatomía con trago baritado, TC y endoscopía; confirmar función y reflujo con manometría e impedancia.",
            ),
            (
                "REHACER O BGYR",
                "Desmantelamiento y elección reconstructiva",
                "Liberar adherencias sin abrir esófago y preservar ambos vagos. Rehacer funduplicatura parcial/floja o convertir a BGYR en IMC >=35 kg/m².",
            ),
            (
                "ACALASIA FALLIDA",
                "Miotomía contralateral, POEM o esofagectomía",
                "Identificar miotomía incompleta, fibrosis o esófago sigmoideo. POEM contralateral o re-Heller en casos seleccionados; esofagectomía terminal.",
            ),
        ],
        nota="Nunca reoperar sin esofagograma, endoscopía y manometría; proteger ambos vagos al desmantelar.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b1-cancer-esofago-ueg",
            "numero": 1,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Cáncer de esófago y unión esofagogástrica",
            "subtitulo": "Estadificación multimodal, clasificación Siewert I–III, CROSS frente a FLOT, abordajes de esofagectomía, linfadenectomía y rescate de fuga anastomótica y quilotórax",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación Siewert I–III, estadificación TC/PET-TC/USE/laparoscopía, CROSS vs. FLOT, Ivor Lewis/McKeown/transhiatal y rescate con EndoVAC, stent y ligadura del conducto torácico",
            "preguntaInicial": "Un hombre de 61 años con disfagia progresiva presenta un adenocarcinoma con epicentro justo en la línea Z (Siewert II), estadificado como cT3N1M0 en ultrasonido endoscópico y sin metástasis en PET-TC: ¿qué paso de estadificación aún falta antes de iniciar neoadyuvancia, elegirías FLOT o CROSS y cómo decides entre esofagectomía Ivor Lewis, McKeown o gastrectomía total extendida?",
            "resumen": {
                "intro": "El cáncer de esófago y de la unión esofagogástrica concentra una de las mayores exigencias técnicas y oncológicas de la Cirugía General R3. Su pronóstico depende de una estadificación multimodal rigurosa, la selección precisa de terapia multimodal según estirpe histológica y la ejecución segura de esofagectomías con linfadenectomía adecuada. Igual de decisivo resulta el reconocimiento temprano y el rescate endoluminal o quirúrgico de complicaciones letales como la fuga anastomótica mediastinal y el quilotórax de alto gasto.",
                "secciones": [
                    {
                        "titulo": "Estadificación multimodal y clasificación de Siewert I–III",
                        "rotulos": [
                            "TC y PET-TC corporal",
                            "Ultrasonido endoscópico",
                            "Laparoscopía en UEG",
                            "Epicentro Siewert I–III",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b1-svg-cancer-esofago",
                            "Algoritmo integrado de estadificación, Siewert I–III, neoadyuvancia CROSS/FLOT, abordajes de esofagectomía y rescate de fuga y quilotórax.",
                        ),
                        "puntos": [
                            "La estadificación inicial exige endoscopía digestiva alta con biopsias múltiples (incluyendo ubicación exacta del tumor respecto a los arcos dentarios, longitud, extensión gástrica y estado del fondo para eventual tubo gástrico), además de tomografía computarizada de tórax, abdomen y pelvis con contraste intravenoso y oral para definir relación con tráquea, aorta, pericardio y metástasis viscerales.",
                            "La tomografía por emisión de positrones integrada con tomografía computarizada (PET-TC con fluorodesoxiglucosa) está indicada en toda neoplasia localmente avanzada (cT2 o superior o ganglionar positiva) candidata a tratamiento curativo, pues detecta metástasis ocultas en 15 a 20 % de los pacientes y evita esofagectomías fútiles. En tumores proximales o medios cerca de la carina se agrega broncoscopía para descartar invasión de la vía aérea.",
                            "El ultrasonido endoscópico (USE) con biopsia por aspiración de ganglios sospechosos ofrece la mayor precisión locorregional para distinguir lesiones superficiales cT1a candidatas a resección mucosa endoscópica de tumores cT2–T4a y para definir el estadio ganglionar. En adenocarcinoma de la unión esofagogástrica o cardias cT1b/cT2 o mayor se añade laparoscopía diagnóstica con lavado peritoneal para excluir carcinomatosis radiológicamente oculta.",
                            "La clasificación de Siewert define la táctica según la distancia del epicentro tumoral respecto a la línea Z: el tipo I (+1 a +5 cm proximal) se comporta como adenocarcinoma esofágico distal y se aborda con esofagectomía; el tipo II (-2 a +1 cm, cardial verdadero) admite esofagectomía Ivor Lewis o gastrectomía total extendida según infiltración; y el tipo III (-5 a -2 cm, subcardial) se trata como cáncer gástrico proximal.",
                        ],
                    },
                    {
                        "titulo": "Selección de neoadyuvancia: esquemas CROSS, FLOT e inmunoterapia adyuvante",
                        "rotulos": [
                            "Carcinoma escamoso: CROSS",
                            "Adenocarcinoma: ESOPEC/FLOT",
                            "Intervalo y reestadificación",
                            "Nivolumab adyuvante",
                        ],
                        "puntos": [
                            "En el carcinoma epidermoide esofágico localmente avanzado resecable, la quimiorradioterapia neoadyuvante según el protocolo CROSS (carboplatino y paclitaxel semanales por cinco ciclos concurrentes con radioterapia de 41.4 Gy) continúa siendo el estándar de referencia en Occidente, logrando respuestas patológicas completas cercanas al 49 % en esta estirpe y elevando sustancialmente la tasa de resección R0.",
                            "En el adenocarcinoma de esófago distal y unión esofagogástrica, el ensayo fase III ESOPEC (publicado en 2025) comparó directamente quimioterapia perioperatoria FLOT (fluorouracilo, leucovorina, oxaliplatino y docetaxel: cuatro ciclos preoperatorios y cuatro posoperatorios) contra CROSS en pacientes aptos. FLOT incrementó significativamente la supervivencia global (mediana de 66 frente a 37 meses) al reducir las metástasis a distancia con morbilidad posoperatoria comparable.",
                            "Por ello, hoy la elección entre FLOT y CROSS en adenocarcinoma depende de la condición funcional, la extensión nodal, la proximidad a estructuras mediastinales y la decisión de comité multidisciplinario: FLOT predomina en pacientes con buen estado general y alto riesgo sistémico, mientras CROSS conserva utilidad en pacientes menos tolerantes a triple quimioterapia, tumores voluminosos con margen radial amenazado o carcinoma epidermoide.",
                            "Tras completar neoadyuvancia se realiza reestadificación con TC o PET-TC para confirmar ausencia de progresión metastásica; la cirugía suele programarse de 4 a 6 semanas después de FLOT o de 6 a 8 semanas después de CROSS. En quienes recibieron quimiorradioterapia tipo CROSS y presentan enfermedad patológica residual (ypT+ o ypN+) tras resección R0, nivolumab adyuvante por un año duplica la supervivencia libre de enfermedad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 58 años sin comorbilidades graves tiene un adenocarcinoma Siewert I cT3N1M0 en esófago distal con laparoscopía y PET-TC negativas para metástasis. De acuerdo con la evidencia comparativa actual entre FLOT y CROSS, ¿qué esquema favorece la mayor supervivencia global?",
                            "respuesta": "La quimioterapia perioperatoria con cuatro ciclos preoperatorios y cuatro posoperatorios de FLOT (ensayo ESOPEC), pues demostró mayor supervivencia global frente a CROSS gracias a un control sistémico superior con mortalidad operatoria equivalente.",
                        },
                    },
                    {
                        "titulo": "Abordajes de esofagectomía: Ivor Lewis, McKeown y transhiatal",
                        "rotulos": [
                            "Ivor Lewis intratorácica",
                            "McKeown en tres campos",
                            "Vía transhiatal selectiva",
                            "Conducto y perfusión",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Planificación oncológica multidisciplinaria e integración de terapia sistémica perioperatoria, biopsias y biomarcadores en tumores de esófago y unión esofagogástrica.",
                        ),
                        "puntos": [
                            "La esofagectomía de Ivor Lewis (laparoscopía o laparotomía abdominal seguida de toracoscopía o toracotomía derecha) realiza la anastomosis esofagogástrica intratorácica alta sobre o por encima del arco de la ácigos. Es el abordaje preferido para tumores del tercio distal y Siewert I o II porque ofrece excelente exposición mediastinal, linfadenectomía amplia, menor tensión en el conducto y menor tasa de lesión recurrencial y fuga cervical.",
                            "La esofagectomía de McKeown (tres fases: abdominal, torácica derecha y cervical izquierda) coloca la anastomosis en el cuello, siendo indispensable en tumores de tercio medio o superior donde se requiere margen proximal amplio (>5 cm en escamoso). Aunque la fuga cervical suele controlarse localmente con menor mortalidad mediastinal, conlleva mayor incidencia de fuga, estenosis y parálisis del nervio laríngeo recurrente.",
                            "La esofagectomía transhiatal (Orringer) evita la toracotomía mediante disección mediastinal roma desde el hiato y anastomosis cervical. Sus desventajas son una linfadenectomía mediastinal limitada y el riesgo de sangrado a ciegas cerca de la ácigos o carina; por ello se reserva para tumores distales muy tempranos, pacientes con reserva pulmonar deteriorada o indicaciones paliativas o benignas seleccionadas.",
                            "El conducto gástrico vascularizado exclusivamente por la arteria gastroepiploica derecha es el reemplazo estándar. Durante su confección es crítico preservar dicha arcada, respetar un ancho uniforme de 4 a 5 cm, evitar torsión y valorar perfusión distal con fluorescencia de verde de indocianina si está disponible. La yeyunostomía de alimentación rutinaria asegura soporte enteral temprano durante la recuperación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una esofagectomía Ivor Lewis notas que la punta distal del tubo gástrico luce violácea tras ascender al tórax antes de suturar la anastomosis. ¿Qué causas técnicas inmediatas revisas antes de completar la unión?",
                            "respuesta": "Descartar torsión del pedículo o constricción en el hiato diafragmático, confirmar integridad y pulso de la arteria gastroepiploica derecha, liberar tensión y resecar cualquier segmento apical hipoperfundido confirmado con verde de indocianina o inspección directa.",
                        },
                    },
                    {
                        "titulo": "Extensión de la linfadenectomía y principios oncológicos R0",
                        "rotulos": [
                            "Mínimo de 15 ganglios",
                            "Campos 2F frente a 3F",
                            "Preservación recurrencial",
                            "Margen proximal y radial",
                        ],
                        "puntos": [
                            "La calidad oncológica de la esofagectomía exige obtener márgenes proximal, distal y circunferencial libres de tumor (resección R0) y extirpar al menos 15 ganglios linfáticos para una estadificación confiable, aunque en centros de alto volumen suelen recuperarse 20 a 30 ganglios. En adenocarcinoma distal se busca idealmente un margen proximal macroscópico mínimo de 5 cm en fresco (o confirmación con corte congelado cuando la anatomía limita la longitud).",
                            "En el mundo occidental, la linfadenectomía estándar para adenocarcinoma distal y unión esofagogástrica es de dos campos (abdominal incluyendo tronco celíaco, gástrica izquierda, esplénica y hepática común, más mediastinal inferior y medio hasta la región subcarinal). La disección de dos campos extendida añade las cadenas paratraqueales bilaterales alrededor de los nervios laríngeos recurrentes.",
                            "La linfadenectomía de tres campos (agregando vaciamiento cervical bilateral supraclavicular y yugular interno bajo) se emplea sobre todo en Asia y en casos seleccionados de carcinoma epidermoide de tercio medio o superior con sospecha ganglionar cervical. Mejora la precisión estadificadora, pero incrementa de forma considerable el tiempo operatorio, la morbilidad pulmonar y la lesión bilateral del nervio laríngeo recurrente.",
                            "Una complicación subestimada de la disección paratraqueal es la paresia del nervio laríngeo recurrente izquierdo, que altera el cierre glótico, precipita tos inefectiva y dispara la neumonía aspirativa. El uso selectivo de neuromonitorización, la disección fría o sin energía térmica cerca del surco traqueoesofágico y la movilización ordenada del arco de la ácigos reducen estas lesiones neurológicas evitables.",
                        ],
                    },
                    {
                        "titulo": "Prevención, diagnóstico y rescate de la fuga anastomótica",
                        "rotulos": [
                            "Prevención técnica y clínica",
                            "Sospecha y clasificación ECCG",
                            "EndoVAC y stent esofágico",
                            "Reoperación por necrosis",
                        ],
                        "puntos": [
                            "La fuga anastomótica ocurre en 8 a 15 % de las esofagectomías intratorácicas y hasta 20 % en las cervicales, y constituye la principal causa de mortalidad hospitalaria cuando deriva en mediastinitis. Su prevención depende de optimizar albúmina y estado nutricional, suspender tabaco, evitar hipotensión vasopresora excesiva, confeccionar un tubo gástrico sin tensión ni congestión venosa y omentoplastiar la anastomosis cuando sea factible.",
                            "Los signos precoces incluyen taquicardia persistente, fiebre, leucocitosis, elevación sostenida de proteína C reactiva, fibrilación auricular de nueva aparición, débito turbio o bilioso por drenaje pleural o empeoramiento respiratorio entre los días tres y siete. El estándar diagnóstico combina tomografía con contraste oral hidrosoluble (y endovenoso) junto con endoscopía flexible suave con dióxido de carbono para evaluar directamente tamaño del defecto y viabilidad de la mucosa.",
                            "El consenso ECCG clasifica las fugas en tipo I (manejo médico), tipo II (intervención endoscópica o percutánea sin reoperación) y tipo III (rescate quirúrgico). En fugas intratorácicas contenidas con conducto viable, la terapia de vacío endoluminal (EndoVAC, con esponja de poliuretano recambiada cada 3 a 5 días) ha demostrado tasas de cicatrización superiores al 80 %, superando en colecciones complejas a la prótesis metálica autoexpandible cubierta (stent), que sigue útil en defectos pequeños sin cavidad séptica extensa.",
                            "En contraste, toda fuga acompañada de sepsis incontrolable, choque séptico refractario, colección mediastinal no drenable o necrosis transmural del tubo gástrico exige reoperación urgente: lavado y desbridamiento mediastinal, resección del segmento necrótico, esofagostoma cervical derivativo de salvamento, devolución del estómago viable al abdomen (o gastrostomía de descompresión) y nutrición enteral por yeyunostomía, planeando reconstrucción diferida con colon meses después.",
                        ],
                        "ejercicio": {
                            "pregunta": "En el día cinco posoperatorio de una esofagectomía Ivor Lewis, un paciente desarrolla fiebre de 38.6 °C, taquicardia de 122 lpm y proteína C reactiva de 260 mg/L. La TC muestra colección mediastinal contenida de 4 cm junto a la anastomosis y la endoscopía revela dehiscencia de 30 % con mucosa gástrica rosada y viable. ¿Cuál es el manejo de primera elección?",
                            "respuesta": "Antibióticos de amplio espectro, antifúngico según riesgo, drenaje pleural dirigido si existe derrame contaminado, nutrición enteral por yeyunostomía y terapia de vacío endoluminal (EndoVAC) con recambios seriados cada 3 a 5 días.",
                        },
                    },
                    {
                        "titulo": "Diagnóstico y escalonamiento terapéutico del quilotórax posoperatorio",
                        "rotulos": [
                            "Anatomía del conducto torácico",
                            "Criterios bioquímicos pleurales",
                            "Manejo conservador escalonado",
                            "Ligadura supradiafragmática",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Protocolos estrictos de asepsia, control de drenajes pleurales y manejo quirúrgico seguro en reexploración mediastinal por fuga o quilotórax pos-esofagectomía.",
                        ),
                        "puntos": [
                            "El conducto torácico nace en la cisterna del quilo, asciende por el mediastino posterior entre la aorta y la vena ácigos cruzando hacia la izquierda a nivel de T4–T6, por lo que queda íntimamente expuesto durante la linfadenectomía esofágica. La lesión inadvertida ocurre en 1 a 4 % de las resecciones y puede provocar pérdida masiva de linfocitos, inmunoglobulinas, proteínas y lípidos con mortalidad elevada si no se corrige.",
                            "La sospecha surge cuando el drenaje torácico adopta un aspecto lechoso al iniciar dieta enteral o mantiene un débito seroso persistentemente abundante en ayuno. El diagnóstico se confirma enviando líquido pleural para triglicéridos (>110 mg/dL lo apoya firmemente; entre 50 y 110 mg/dL solicitar quilomicrones en electroforesis de lipoproteínas como estándar de oro) y descartando simultáneamente fuga anastomótica u otras colecciones.",
                            "En quilotórax de bajo gasto (<500 mL en 24 horas o en franco descenso) se intenta manejo conservador por un periodo acotado: ayuno enteral con nutrición parenteral total (o dieta estricta libre de grasas con triglicéridos de cadena media), reposición hidroelectrolítica y proteica, y análogo de somatostatina (octreótido subcutáneo). La linfangiografía con embolización percutánea del conducto torácico es una alternativa mínimamente invasiva eficaz en centros especializados.",
                            "Cuando el débito supera 1,000 mL en 24 horas de forma sostenida (o persiste >500–800 mL/día tras 5 a 7 días de tratamiento médico óptimo, o existe deterioro nutricional e inmunológico rápido), está indicada la reoperación mediante toracoscopía o toracotomía derecha para ligadura en masa supradiafragmática entre la aorta y la ácigos. Administrar crema de leche o aceite por la yeyunostomía dos horas antes facilita localizar la fuga activa.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección de abordaje quirúrgico en cáncer de esófago y unión esofagogástrica",
                    "columnas": ["Abordaje", "Sitio tumoral preferente", "Anastomosis / Linfadenectomía", "Riesgo principal"],
                    "filas": [
                        ["Ivor Lewis", "Tercio distal, Siewert I y II", "Intratorácica alta / 2 campos", "Fuga mediastinal grave"],
                        ["McKeown (3 campos)", "Tercio medio y superior", "Cervical izquierda / 2 o 3 campos", "Lesión recurrencial y fuga cervical"],
                        ["Transhiatal (Orringer)", "Distal temprano o reserva baja", "Cervical / mediastinal limitada", "Sangrado ciego y menor conteo nodal"],
                        ["Gastrectomía total extendida", "Siewert III y II seleccionado", "Esofagoyeyunal Y de Roux / D2", "Margen proximal corto en infiltración alta"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar esofagectomía directa en un cáncer cT2+ o cN+ sin PET-TC ni ultrasonido endoscópico, o sin laparoscopía diagnóstica en adenocarcinoma de la unión esofagogástrica.",
                    "Confeccionar el tubo gástrico lesionando la arteria gastroepiploica derecha o dejando torsión en el ascenso mediastinal.",
                    "Colocar una prótesis esofágica (stent) o intentar cierre simple sobre una fuga anastomótica asociada a necrosis franca del conducto gástrico en choque séptico.",
                    "Prolongar manejo conservador semanas enteras ante un quilotórax >1,000 mL/día, precipitando depleción linfocitaria severa y sepsis nosocomial.",
                    "Pasar por alto la parálisis del nervio laríngeo recurrente al reiniciar la vía oral, causando broncoaspiración fulminante posoperatoria.",
                ],
                "perlas": [
                    "En adenocarcinoma esofágico y de la unión esofagogástrica resecable, el ensayo ESOPEC consolidó FLOT perioperatorio sobre CROSS en supervivencia global para pacientes aptos.",
                    "Todo adenocarcinoma de la unión esofagogástrica cT1b/cT2 o mayor amerita laparoscopía diagnóstica con lavado peritoneal antes de iniciar neoadyuvancia.",
                    "El tubo gástrico sobrevive únicamente por la arteria gastroepiploica derecha: protegerla intacta desde la disección inicial previene la catástrofe necrótica.",
                    "La linfadenectomía esofágica de calidad recupera al menos 15 ganglios y respeta ambos nervios laríngeos recurrentes para evitar neumonía aspirativa.",
                    "En fuga intratorácica contenida con conducto viable, la terapia de vacío endoluminal (EndoVAC) supera al manejo pasivo y rescata el esófago en la mayoría de los casos.",
                    "Un quilotórax con triglicéridos pleurales >110 mg/dL y gasto >1 L/día sostenido exige ligadura supradiafragmática oportuna entre aorta y vena ácigos.",
                ],
            },
            "guion": {
                "entrada": "Comenzamos Cirugía General R3 analizando una de las operaciones más demandantes de la especialidad: el cáncer de esófago y de la unión esofagogástrica. Revisaremos la estadificación moderna, la transición de CROSS a FLOT en adenocarcinoma, los abordajes de esofagectomía y el rescate oportuno de la fuga mediastinal y el quilotórax.",
                "puentes": [
                    "Arranquemos con la estadificación multimodal y cómo el epicentro de Siewert nos dicta el mapa quirúrgico antes de tocar un solo vaso.",
                    "Pasemos a la neoadyuvancia actual: por qué el carcinoma escamoso conserva el protocolo CROSS y cómo el ensayo ESOPEC reposicionó a FLOT en adenocarcinoma.",
                    "Exploremos ahora en quirófano la elección entre Ivor Lewis, McKeown y la vía transhiatal, cuidando siempre la arcada gastroepiploica derecha.",
                    "Revisemos la extensión de la linfadenectomía de dos y tres campos, el mínimo ganglionar y la preservación rigurosa de los nervios laríngeos recurrentes.",
                    "Abordemos la complicación más temida: cómo diagnosticar rápido una fuga anastomótica y decidir entre vacío endoluminal, stent o reoperación de salvamento.",
                    "Terminemos con el quilotórax posoperatorio, sus criterios bioquímicos y el momento exacto en que debemos regresar al tórax a ligar el conducto torácico.",
                ],
                "cierre": "En esofagectomía oncológica no existe margen para improvisaciones: estadifica por completo, alinea la neoadyuvancia a la histología, protege el conducto gástrico y los nervios recurrenciales, y rescata de inmediato cada fuga o quilotórax.",
            },
            "tarjetas": [
                card("En el cáncer de la unión esofagogástrica, ¿qué rangos anatómicos definen a los tipos Siewert I, II y III respecto a la línea Z?", "Siewert I: epicentro de +1 a +5 cm proximal a la línea Z; Siewert II: de -2 a +1 cm (cardial verdadero); Siewert III: de -5 a -2 cm distal (subcardial)."),
                card("¿Por qué se añade laparoscopía diagnóstica con lavado peritoneal antes de neoadyuvancia en el adenocarcinoma de la unión esofagogástrica cT1b/cT2 o mayor?", "Porque detecta implantes peritoneales milimétricos o citología positiva ocultos en TC y PET-TC, evitando terapias curativas fútiles y ajustando el plan oncológico."),
                card("¿Cuál fue el hallazgo principal del ensayo fase III ESOPEC (2025) al comparar FLOT perioperatorio frente a CROSS en adenocarcinoma esofágico resecable?", "FLOT perioperatorio mejoró significativamente la supervivencia global (mediana de 66 vs. 37 meses) al reducir metástasis a distancia, con mortalidad perioperatoria similar a CROSS."),
                card("¿En qué situación tras esofagectomía R0 por cáncer esofágico se indica nivolumab adyuvante durante un año?", "Cuando el paciente recibió quimiorradioterapia neoadyuvante tipo CROSS y la pieza quirúrgica muestra enfermedad patológica residual (ypT+ o ypN+)."),
                card("¿Qué arteria nutre de forma casi exclusiva al tubo gástrico empleado en la reconstrucción tras esofagectomía?", "La arteria gastroepiploica derecha, cuya preservación meticulosa en el epiplón mayor evita la isquemia y necrosis del neoesófago."),
                card("¿Qué ventaja y qué desventaja principal tiene la esofagectomía de McKeown (anastomosis cervical) frente a la de Ivor Lewis (intratorácica)?", "Ventaja: permite mayor margen proximal para tumores medios/altos y fuga más fácil de drenar localmente; desventaja: mayor riesgo de fuga cervical, estenosis y lesión del nervio laríngeo recurrente."),
                card("¿Cuál es el número mínimo de ganglios linfáticos recomendado para considerar estadificada una esofagectomía oncológica?", "Al menos 15 ganglios linfáticos evaluados por patología, aunque la disección sistemática de dos campos suele recuperar entre 20 y 30 ganglios."),
                card("¿Cómo se define una fuga anastomótica tipo II frente a tipo III según la clasificación ECCG pos-esofagectomía?", "Tipo II requiere manejo intervencionista (endoscópico con EndoVAC/stent o drenaje percutáneo) sin reoperación; tipo III exige reintervención quirúrgica formal."),
                card("¿Cuándo es preferible la terapia de vacío endoluminal (EndoVAC) frente a un stent metálico cubierto en una fuga intratorácica pos-esofagectomía?", "Cuando existe cavidad séptica perianastomótica que requiere drenaje activo continuo, desbridamiento y granulación, siempre que el tubo gástrico conserve viabilidad."),
                card("¿Qué conducta quirúrgica salvadora exige una necrosis transmural extensa del tubo gástrico con choque séptico pos-esofagectomía?", "Reoperación inmediata con resección del conducto necrótico, desbridamiento mediastinal, esofagostoma cervical derivativo, yeyunostomía y reconstrucción diferida ulterior."),
                card("¿Qué nivel de triglicéridos en líquido pleural confirma con alta especificidad un quilotórax pos-esofagectomía y qué prueba dirime el rango dudoso?", "Triglicéridos >110 mg/dL confirman quilotórax; entre 50 y 110 mg/dL la confirmación definitiva requiere detectar quilomicrones en el líquido pleural."),
                card("¿Qué umbral de gasto diario en un quilotórax pos-esofagectomía obliga habitualmente a ligar el conducto torácico por toracoscopía o toracotomía derecha?", "Débito sostenido >1,000 mL/24 horas (o persistente >500–800 mL/día pese a 5–7 días de manejo conservador óptimo), ligando en masa entre aorta y vena ácigos."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un hombre de 60 años acude con adenocarcinoma de la unión esofagogástrica cuyo epicentro está a 0.5 cm por debajo de la línea Z, sin invasión gástrica extensa. TC y PET-TC descartan enfermedad a distancia y el ultrasonido endoscópico informa cT3N1. ¿Cuál es la clasificación y qué estudio falta antes de iniciar neoadyuvancia?",
                    [
                        ("Siewert II; falta laparoscopía diagnóstica con lavado peritoneal para descartar carcinomatosis oculta", True, "Exacto: un epicentro entre -2 y +1 cm es Siewert II y, por ser cT3N1, la laparoscopía diagnóstica descarta siembra peritoneal no vista en imagen."),
                        ("Siewert I; falta colonoscopía de estadificación de rutina", False, "Un epicentro a -0.5 cm corresponde a Siewert II, no Siewert I (+1 a +5 cm), y la colonoscopía no estadifica el peritoneo."),
                        ("Siewert III; falta mediastinoscopía cervical obligatoria", False, "Siewert III se sitúa de -5 a -2 cm; la mediastinoscopía cervical no forma parte de la rutina en adenocarcinoma cardial."),
                        ("Siewert II; no falta ningún estudio y debe operarse de inmediato sin neoadyuvancia", False, "Un cT3N1 requiere evaluación peritoneal y terapia multimodal neoadyuvante o perioperatoria antes de la resección."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 56 años, funcionalmente apta, presenta carcinoma epidermoide del tercio medio del esófago estadificado como cT3N1M0 tras broncoscopía y PET-TC negativas. ¿Cuál es el esquema neoadyuvante estándar más respaldado y qué abordaje quirúrgico suele elegirse?",
                    [
                        ("Quimioterapia sola con capecitabina y esofagectomía transhiatal", False, "La quimioterapia oral sola es insuficiente y la vía transhiatal limita peligrosamente la linfadenectomía en tumores de tercio medio."),
                        ("Quimiorradioterapia neoadyuvante tipo CROSS (carboplatino/paclitaxel + 41.4 Gy) seguida de esofagectomía de McKeown", True, "Correcto: en carcinoma escamoso de tercio medio, CROSS logra altas tasas de respuesta completa y McKeown asegura margen proximal y disección torácica."),
                        ("Cirugía inmediata seguida de radioterapia aislada sin quimioterapia", False, "La neoadyuvancia supera claramente a la cirugía directa en estadios localmente avanzados cT3N1."),
                        ("Imatinib neoadyuvante por seis meses y gastrectomía total", False, "Imatinib es específico para tumores estromales gastrointestinales (GIST), no para carcinoma epidermoide esofágico."),
                    ],
                ),
                preg(
                    3,
                    "Con base en el ensayo aleatorizado ESOPEC (2025), un paciente de 62 años en excelente estado funcional con adenocarcinoma de esófago distal cT3N2M0 obtiene la mayor supervivencia global con:",
                    [
                        ("Esofagectomía directa sin terapia sistémica", False, "Omitir terapia sistémica en cT3N2 condena a muy alta recaída a distancia y menor supervivencia."),
                        ("Radioterapia paliativa exclusiva de 30 Gy", False, "El paciente tiene enfermedad potencialmente curativa y excelente estado funcional, no perfil paliativo."),
                        ("Quimioterapia perioperatoria FLOT (4 ciclos preoperatorios y 4 posoperatorios) más esofagectomía", True, "Exacto: en ESOPEC, FLOT perioperatorio superó en supervivencia global a CROSS (66 vs. 37 meses de mediana) en adenocarcinoma resecable."),
                        ("Mucosectomía endoscópica y vigilancia anual", False, "La resección endoscópica se reserva para cT1a sin invasión submucosa ni sospecha ganglionar."),
                    ],
                ),
                preg(
                    4,
                    "Durante una esofagectomía Ivor Lewis, ¿cuál maniobra intraoperatoria resulta indispensable para asegurar la viabilidad del tubo gástrico ascendido al tórax?",
                    [
                        ("Ligar de rutina la arteria gastroepiploica derecha en su origen", False, "Ligarla provocaría isquemia y necrosis inmediata del conducto gástrico."),
                        ("Realizar esplenectomía profiláctica junto con la sección de los vasos cortos", False, "La esplenectomía no mejora la perfusión del tubo y aumenta las complicaciones infecciosas y pancreáticas."),
                        ("Seccionar el píloro con ligadura de la arteria gastroduodenal", False, "La gastroduodenal da origen a la arteria gastroepiploica derecha; ligarla destruye la irrigación del neoesófago."),
                        ("Preservar íntegramente la arteria gastroepiploica derecha y confeccionar el tubo sin torsión ni tensión excesiva", True, "Exacto: la arcada gastroepiploica derecha es el único eje vascular del tubo gástrico tras ligar gástrica izquierda y vasos cortos."),
                    ],
                ),
                preg(
                    5,
                    "Un paciente de 64 años sometido a esofagectomía de McKeown desarrolla en el día cuatro disfonía ronca, tos débil y episodios de aspiración al intentar líquidos claros. ¿Qué lesión anatómica explica el cuadro y cómo se previene mejor?",
                    [
                        ("Lesión del nervio laríngeo recurrente izquierdo durante la disección paratraqueal; se previene evitando energía térmica y disección agresiva en el surco traqueoesofágico", True, "Exacto: la paresia recurrencial altera el cierre glótico y eleva la neumonía aspirativa; la disección cuidadosa sin calor lateral reduce este riesgo."),
                        ("Lesión del nervio frénico derecho por drenaje abdominal", False, "La parálisis frénica eleva el hemidiafragma pero no provoca disfonía ni falla directa del cierre glótico."),
                        ("Estenosis precoz del conducto torácico en el cuello", False, "La lesión del conducto torácico causa quilotórax o fístula quilosa cervical, no disfonía."),
                        ("Síndrome de dumping temprano posprandial", False, "El dumping genera diaforesis, taquicardia y diarrea tras ingesta rica en carbohidratos, no disfonía."),
                    ],
                ),
                preg(
                    6,
                    "En el día seis pos-Ivor Lewis, un paciente presenta choque séptico con lactato de 5.2 mmol/L y drenaje pleural fétido oscuro. La endoscopía urgente evidencia necrosis negra circunferencial de los 5 cm proximales del tubo gástrico. ¿Cuál es la conducta correcta?",
                    [
                        ("Colocar una prótesis esofágica cubierta y observar en piso general", False, "Un stent no revierte tejido necrótico ni controla la mediastinitis séptica letal."),
                        ("Reoperación urgente con desbridamiento mediastinal, resección del segmento necrótico, esofagostoma cervical derivativo y yeyunostomía de alimentación", True, "Correcto: la necrosis del conducto con choque séptico es fuga ECCG tipo III que exige control inmediato del foco y reconstrucción diferida."),
                        ("Mantener en ayuno con sonda nasogástrica a derivación y repetir TC en una semana", False, "La espera expectante en necrosis del tubo gástrico deriva en mortalidad casi universal."),
                        ("Realizar sutura primaria de la anastomosis sin resecar el tejido oscuro", False, "Suturar sobre tejido necrótico garantiza dehiscencia inmediata y perpetúa el choque séptico."),
                    ],
                ),
                preg(
                    7,
                    "Un paciente estable en el día cinco pos-Ivor Lewis tiene fiebre leve, cavidad mediastinal contenida de 3.5 cm y una dehiscencia anastomótica del 25 % con mucosa completamente rosada. ¿Qué estrategia ofrece altas tasas de cierre preservando el conducto?",
                    [
                        ("Esofagostoma cervical de emergencia en todos los casos", False, "Es excesivo en un paciente estable con conducto completamente viable y cavidad contenida."),
                        ("Retirar todos los drenajes torácicos e iniciar dieta blanda", False, "Retirar drenajes y alimentar por boca contaminaría aún más el mediastino."),
                        ("Terapia de vacío endoluminal (EndoVAC) con recambios seriados, soporte antibiótico y nutrición por yeyunostomía", True, "Exacto: el EndoVAC drena activamente la cavidad séptica, reduce edema y estimula granulación con cierre >80 % en conductos viables."),
                        ("Radioterapia mediastinal de baja dosis para sellar la fístula", False, "La radioterapia empeora la cicatrización anastomótica y agrava la necrosis tisular."),
                    ],
                ),
                preg(
                    8,
                    "En el día cuatro pos-Ivor Lewis el drenaje pleural drena 1,450 mL en 24 horas de líquido blanquecino con triglicéridos de 380 mg/dL, que permanece >1,200 mL/día pese a ayuno y nutrición parenteral total durante 48 horas. ¿Cuál es el siguiente paso más adecuado?",
                    [
                        ("Reiniciar dieta grasa completa para diluir el líquido pleural", False, "La dieta grasa dispara la producción de quilo y empeora la pérdida linfocitaria."),
                        ("Sustituir la nutrición parenteral por agua oral exclusiva indefinidamente", False, "Induce desnutrición severa y depleción inmunológica sin sellar una fuga de alto gasto."),
                        ("Retirar la sonda pleural de inmediato para provocar taponamiento", False, "Provocaría un quilotórax a tensión con colapso pulmonar e insuficiencia respiratoria."),
                        ("Ligar quirúrgicamente en masa el conducto torácico supradiafragmático entre la aorta y la ácigos (o embolizarlo por linfangiografía si está disponible)", True, "Correcto: un débito >1,000 mL/día sostenido exige intervención definitiva temprana para frenar la desnutrición y la linfopenia grave."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Adenocarcinoma Siewert I: de la estadificación al rescate posoperatorio",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Presentas en comité oncológico a un hombre de 59 años con adenocarcinoma esofágico distal (Siewert I, +2 cm proximal a la línea Z), cT3N1M0 en ultrasonido endoscópico, con PET-TC sin metástasis y excelente estado funcional. ¿Cuál es tu propuesta diagnóstica-terapéutica inicial?",
                        "opciones": [
                            {"t": "Operar de inmediato por vía transhiatal sin neoadyuvancia ni evaluación peritoneal", "ok": False, "ir": "n1", "fb": "Inadecuado: omite la laparoscopía diagnóstica recomendada en adenocarcinoma UEG y priva al paciente de terapia multimodal con impacto en supervivencia."},
                            {"t": "Completar laparoscopía diagnóstica con lavado peritoneal; al resultar negativa, iniciar FLOT perioperatorio (o CROSS si hubiera intolerancia) previo a esofagectomía", "ok": True, "ir": "n2", "fb": "Excelente criterio R3: descartas carcinomatosis oculta y alineas el tratamiento a la evidencia ESOPEC para adenocarcinoma resecable."},
                            {"t": "Indicar radioterapia definitiva paliativa sin valoración quirúrgica", "ok": False, "ir": "n1", "fb": "Incorrecto en un paciente apto con enfermedad localizada potencialmente curativa."},
                        ],
                    },
                    "n2": {
                        "texto": "Completados cuatro ciclos de FLOT sin progresión en la reestadificación, planeas la resección curativa. ¿Qué abordaje ofrece el mejor equilibrio oncológico y anatómico para este tumor Siewert I?",
                        "opciones": [
                            {"t": "Esofagectomía Ivor Lewis con linfadenectomía de dos campos (>=15 ganglios), preservación de la arteria gastroepiploica derecha y yeyunostomía de alimentación", "ok": True, "ir": "n3", "fb": "Exacto: en Siewert I, Ivor Lewis aporta disección mediastinal amplia, margen proximal seguro, menor lesión recurrencial y tubo gástrico bien perfundido."},
                            {"t": "Resección mucosa endoscópica con ablación por radiofrecuencia", "ok": False, "ir": "n2", "fb": "Contraindicado en un tumor inicialmente cT3N1 por altísimo riesgo de invasión transmural y enfermedad ganglionar."},
                            {"t": "Gastrectomía subtotal sin disección mediastinal ni toracoscopia", "ok": False, "ir": "n2", "fb": "Insatisfactorio: en Siewert I deja margen proximal insuficiente y omite los ganglios mediastinales críticos."},
                        ],
                    },
                    "n3": {
                        "texto": "En el día cinco posoperatorio presenta taquicardia de 124 lpm, fiebre de 38.4 °C y proteína C reactiva en ascenso. La TC detecta una colección mediastinal contenida de 3.8 cm junto a la anastomosis; la endoscopía muestra dehiscencia de 25 % con tubo gástrico completamente rosado y viable. ¿Cuál es tu decisión?",
                        "opciones": [
                            {"t": "Iniciar antibióticos, retirar drenajes y dar líquidos por vía oral", "ok": False, "ir": "n3", "fb": "Peligroso: perpetuaría la contaminación mediastinal y desencadenaría choque séptico."},
                            {"t": "Resecar de inmediato el tubo gástrico sano y hacer esofagostoma cervical", "ok": False, "ir": "n3", "fb": "Desproporcionado cuando el conducto está viable y el paciente está estable para rescate endoluminal."},
                            {"t": "Drenaje dirigido, antibióticos de amplio espectro, nutrición por yeyunostomía y terapia de vacío endoluminal (EndoVAC) con vigilancia estrecha", "ok": True, "ir": "fin", "fb": "Manejo de vanguardia: controlas la sepsis, preservas el neoesófago y favoreces la granulación y cierre definitivo de la fuga."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor R3. Integraste laparoscopía de estadificación, FLOT perioperatorio, esofagectomía Ivor Lewis con linfadenectomía de dos campos y rescate con EndoVAC en conducto viable.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESMO — Oesophageal Cancer: Clinical Practice Guideline", "anio": 2022, "url": "https://doi.org/10.1016/j.annonc.2022.07.003"},
                {"nombre": "ESOPEC Trial — Perioperative FLOT vs. CROSS in Esophageal Adenocarcinoma (NEJM)", "anio": 2025, "url": "https://doi.org/10.1056/NEJMoa2409408"},
                {"nombre": "CROSS Trial — Preoperative Chemoradiotherapy for Esophageal Cancer (NEJM)", "anio": 2012, "url": "https://doi.org/10.1056/NEJMoa1112088"},
                {"nombre": "NCCN — Esophageal and Esophagogastric Junction Cancers", "anio": 2025, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b1-cancer-gastrico-d2",
            "numero": 2,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Cáncer gástrico",
            "subtitulo": "Clasificaciones de Lauren, Borrmann y Siewert, estadificación con lavado peritoneal, FLOT perioperatorio, gastrectomía subtotal frente a total, linfadenectomía D2, Y de Roux y síndrome CDH1",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Lauren (intestinal/difuso), Borrmann I–IV, lavado peritoneal, FLOT, gastrectomía subtotal vs. total, linfadenectomía D2 (>=16 ganglios), reconstrucción Y de Roux y CDH1",
            "preguntaInicial": "Ingresa una mujer de 54 años con adenocarcinoma gástrico antral cT3N1M0 de tipo difuso con células en anillo de sello según la clasificación de Lauren: ¿qué cambia en su estadificación preoperatoria, el margen proximal que exigirás en quirófano, la elección entre gastrectomía subtotal o total con linfadenectomía D2 y el asesoramiento genético si tuvo una hermana con cáncer gástrico a los 34 años?",
            "resumen": {
                "intro": "El cáncer gástrico mantiene una alta mortalidad en México debido al diagnóstico frecuente en estadios localmente avanzados. El dominio del residente R3 implica correlacionar biología tumoral —clasificaciones de Lauren, Borrmann y Siewert— con una estadificación laparoscópica minuciosa, quimioterapia perioperatoria basada en FLOT, gastrectomía reglada con linfadenectomía D2 preservadora de bazo y páncreas, reconstrucción funcional en Y de Roux, vigilancia de variantes hereditarias CDH1 y manejo certero de sus complicaciones.",
                "secciones": [
                    {
                        "titulo": "Clasificaciones de Lauren, Borrmann y Siewert y su impacto quirúrgico",
                        "rotulos": [
                            "Lauren intestinal vs. difuso",
                            "Borrmann macroscópico",
                            "Integración de Siewert",
                            "Biomarcadores esenciales",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b1-svg-cancer-gastrico",
                            "Síntesis operativa de cáncer gástrico: Lauren y Borrmann, estadificación laparoscópica, FLOT, disección D2 y reconstrucción en Y de Roux.",
                        ),
                        "puntos": [
                            "La clasificación histológica de Lauren divide el adenocarcinoma gástrico en intestinal, difuso y mixto. El tipo intestinal forma estructuras glandulares cohesivas, predomina en varones mayores, se asocia a gastritis atrófica y metaplasia por Helicobacter pylori y se disemina principalmente por vía hematógena y linfática. El tipo difuso se compone de células poco cohesivas en anillo de sello, afecta a pacientes jóvenes, infiltra la submucosa a distancia y tiende a la siembra peritoneal temprana.",
                            "La clasificación macroscópica de Borrmann aplica al cáncer gástrico avanzado: el tipo I es polipoide bien delimitado; el tipo II es ulcerado con bordes elevados y nítidos; el tipo III es ulcerado infiltrante con bordes mal definidos; y el tipo IV corresponde a infiltración difusa parietal (linitis plástica), cuyo pronóstico es sumamente sombrío por extensión submucosa y peritoneal casi constante.",
                            "En lesiones proximales, la clasificación de Siewert define la frontera terapéutica con el esófago: los tumores Siewert III (epicentro 2 a 5 cm distal a la línea Z) se tratan íntegramente como cáncer gástrico proximal mediante gastrectomía total y linfadenectomía D2 con resección esofágica distal según margen; los Siewert II se individualizan entre gastrectomía extendida o esofagectomía Ivor Lewis.",
                            "Toda biopsia endoscópica inicial de adenocarcinoma avanzado o metastásico debe incluir perfil molecular indispensable para planeación sistémica: estado de HER2 (inmunohistoquímica e hibridación in situ en casos 2+), inestabilidad microsatelital o deficiencia de reparación de apareamientos (MSI-H/dMMR), expresión de PD-L1 (puntaje combinado positivo) y claudina 18.2, que guían terapias dirigidas e inmunoterapia en escenarios avanzados o seleccionados.",
                        ],
                    },
                    {
                        "titulo": "Estadificación clínica y laparoscopía diagnóstica con lavado peritoneal",
                        "rotulos": [
                            "TC toracoabdominal óptima",
                            "Papel del USE y PET",
                            "Laparoscopía y citología",
                            "Interpretación de P0CY1",
                        ],
                        "puntos": [
                            "El pilar inicial de estadificación es la tomografía computarizada de tórax, abdomen y pelvis con contraste intravenoso y distensión gástrica oral neutra (agua o medio hidrosoluble), capaz de evaluar invasión de órganos vecinos, ganglios regionales, metástasis hepáticas y ascitis. El ultrasonido endoscópico (USE) aporta máxima precisión para diferenciar lesiones cT1a candidatas a resección endoscópica de tumores cT1b o más profundos.",
                            "La tomografía por emisión de positrones (PET-TC) tiene sensibilidad limitada en subtipos mucinosos, difusos y con células en anillo de sello por baja avidez a fluorodesoxiglucosa; por lo tanto, no sustituye la evaluación peritoneal directa y se utiliza de forma selectiva ante hallazgos indeterminados en tomografía o tumores intestinales voluminosos.",
                            "Según las guías europeas y estadounidenses, todo paciente con cáncer gástrico cT1b o superior (especialmente cT3–T4, cN+ o histología difusa) candidato a tratamiento curativo requiere laparoscopía diagnóstica de estadificación antes de comenzar quimioterapia perioperatoria. Se inspeccionan sistemáticamente ambos lóbulos hepáticos, superficie diafragmática, epiplón, fondo de saco de Douglas, mesenterio y saco menor.",
                            "La citología de lavado peritoneal con solución salina tibia completa la laparoscopía: una citología positiva sin implantes visibles (enfermedad P0CY1) equivale a enfermedad metastásica M1 en la clasificación AJCC y modifica de raíz el enfoque, desaconsejando gastrectomía curativa inmediata y orientando a quimioterapia sistémica con eventual reevaluación según respuesta y contexto de ensayo clínico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la laparoscopía de estadificación de un cáncer gástrico cT3N1 de tipo difuso no ves nódulos peritoneales macroscópicos, pero el reporte citológico del lavado peritoneal resulta positivo para adenocarcinoma. ¿Cuál es su estadio M y qué implica para la gastrectomía?",
                            "respuesta": "Se clasifica como enfermedad metastásica M1 (P0CY1). Contraindica la gastrectomía curativa directa y obliga a iniciar quimioterapia sistémica, reservando la cirugía para paliación de urgencias o protocolos muy seleccionados tras negativización citológica.",
                        },
                    },
                    {
                        "titulo": "Quimioterapia perioperatoria FLOT y selección de manejo multimodal",
                        "rotulos": [
                            "Esquema FLOT4 estándar",
                            "Beneficio frente a adyuvancia",
                            "Papel de MSI-H/dMMR",
                            "Vía asiática frente a occidental",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Integración de quimioterapia perioperatoria FLOT, biomarcadores moleculares e inmunoterapia junto con resección gástrica reglada D2.",
                        ),
                        "puntos": [
                            "En Occidente, la quimioterapia perioperatoria basada en FLOT (cuatro ciclos preoperatorios y cuatro posoperatorios de docetaxel, oxaliplatino, leucovorina y fluorouracilo) establecida por el ensayo FLOT4 constituye el estándar para adenocarcinoma gástrico cT2 o mayor o con sospecha ganglionar (cN+) en pacientes con estado funcional preservado, aumentando las resecciones R0 y la supervivencia global frente a tripletes antiguos basados en epirrubicina.",
                            "La administración neoadyuvante ofrece ventajas decisivas: trata de forma precoz micrometástasis ocultas, disminuye el estadio tumoral facilitando resección R0, prueba la sensibilidad biológica in vivo y logra tasas mucho mayores de cumplimiento terapéutico que la quimioterapia posoperatoria exclusiva, pues la recuperación de una gastrectomía total limita frecuentemente el inicio de citotóxicos.",
                            "En pacientes frágiles o que no toleran docetaxel se emplean dobletes basados en platino y fluoropirimidina (por ejemplo, FOLFOX o CAPOX), mientras en pacientes operados de primera intención (por urgencia o subestadificación) corresponde quimioterapia adyuvante según estadio patológico. Las guías de la Asociación Japonesa de Cáncer Gástrico (JGCA) continúan validando cirugía D2 directa seguida de adyuvancia en poblaciones seleccionadas.",
                            "El subgrupo con inestabilidad microsatelital alta o deficiencia de reparación (MSI-H/dMMR), presente en cerca del 8 al 10 % de los tumores resecables, muestra un pronóstico basal superior y escaso beneficio con quimioterapia convencional citotóxica; por ello, el comité multidisciplinario debe considerar su estado molecular al definir el esquema perioperatorio y el potencial papel de inhibidores de punto de control inmunitario.",
                        ],
                    },
                    {
                        "titulo": "Gastrectomía subtotal frente a total, linfadenectomía D2 y Y de Roux",
                        "rotulos": [
                            "Márgenes y tipo de resección",
                            "Estaciones D2 (>=16 ganglios)",
                            "Preservación de bazo y páncreas",
                            "Reconstrucción Y de Roux",
                        ],
                        "puntos": [
                            "La elección entre gastrectomía subtotal (distal) y total depende de lograr un margen proximal libre sin sacrificar innecesariamente función nutricional. En tumores distales o antrales se realiza gastrectomía subtotal cuando se obtiene un margen proximal macroscópico mínimo de 3 cm para patrones expansivos/intestinales y de 5 a 8 cm para patrones infiltrativos o difusos (confirmando con corte transoperatorio en casos limítrofes). En lesiones de cuerpo alto, fondo, cardias o linitis plástica corresponde gastrectomía total.",
                            "La linfadenectomía D2 es el estándar oncoquirúrgico curativo: en la gastrectomía subtotal incluye estaciones perigástricas 1, 3, 4sb, 4d, 5 y 6 (grupo D1) más 7, 8a, 9, 11p y 12a (gástrica izquierda, hepática común, tronco celíaco, esplénica proximal y arteria hepática propia en ligamento hepatoduodenal). En la total se suman estaciones 2, 4sa y 11d. Debe recuperarse un mínimo de 16 ganglios linfáticos (idealmente >=25) para estadificación óptima.",
                            "Los ensayos clásicos occidentales (MRC y Dutch D1 vs. D2) demostraron que la mayor mortalidad inicial de D2 se debía a esplenectomía y pancreatectomía distal rutinarias. Hoy se preserva el páncreas y el bazo salvo invasión directa macroscópica o metástasis evidente del hilio esplénico (estación 10) en tumores proximales que comprometan la curvatura mayor.",
                            "Tras gastrectomía total la reconstrucción obligada es la esofagoyeyunoanastomosis en Y de Roux con asa alimentaria de 45 a 60 cm para prevenir reflujo biliar alcalino; tras subtotal puede elegirse Y de Roux (de preferencia actual por menor reflujo biliar y gastritis del muñón) o Billroth II. No se recomiendan bolsas yeyunales rutinarias de complejidad innecesaria en centros sin experiencia extensa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una gastrectomía distal por adenocarcinoma antral intestinal cT3N1, ¿qué estaciones ganglionares definen el componente D2 adicional al perigástrico D1 y qué órganos deben preservarse si no hay invasión directa?",
                            "respuesta": "Se agregan las estaciones 8a (hepática común), 9 (tronco celíaco), 11p (arteria esplénica proximal) y 12a (ligamento hepatoduodenal/hepática propia), preservando el bazo y la cola pancreática para minimizar morbimortalidad.",
                        },
                    },
                    {
                        "titulo": "Cáncer gástrico difuso hereditario y manejo de portadores de CDH1",
                        "rotulos": [
                            "Herencia autosómica dominante",
                            "Criterios de prueba genética",
                            "Gastrectomía profiláctica total",
                            "Vigilancia y mama lobulillar",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de sutura intestinal, cierre reforzado del muñón duodenal y anastomosis segura en reconstrucción gástrica en Y de Roux.",
                        ),
                        "puntos": [
                            "Entre 1 y 3 % de los cánceres gástricos obedecen al síndrome de cáncer gástrico difuso hereditario (CGDH), de herencia autosómica dominante causado con mayor frecuencia por variantes germinales patogénicas en el gen CDH1 (que codifica E-cadherina, molécula clave de adhesión epitelial). Los portadores enfrentan un riesgo acumulado de por vida muy elevado de carcinoma gástrico difuso en anillo de sello y, en mujeres, de cáncer de mama lobulillar.",
                            "Según las guías internacionales de consenso (Blair et al., 2020), debe indicarse asesoramiento y prueba genética ante antecedentes de dos casos de cáncer gástrico en la familia con al menos un difuso, cualquier cáncer gástrico difuso en menores de 50 años, historia personal o familiar de cáncer gástrico difuso y cáncer de mama lobulillar antes de los 70 años, o asociación con labio y paladar hendido.",
                            "La endoscopía con biopsias aleatorias tiene sensibilidad imperfecta porque los focos tempranos de células en anillo de sello permanecen ocultos bajo mucosa sana. Por ello, en portadores confirmados de mutación patogénica de CDH1 se recomienda gastrectomía profiláctica total (usualmente entre los 20 y 30 años, individualizada según árbol familiar) con disección D1 limitada.",
                            "Una regla técnica irreemplazable durante la gastrectomía profiláctica total por CDH1 es verificar mediante corte transoperatorio que el margen proximal muestre exclusivamente mucosa esofágica escamosa (sin glándulas gástricas remanentes) y el distal mucosa duodenal confirmada, pues cualquier remanente gástrico mantiene riesgo oncológico. Las mujeres portadoras requieren además tamizaje mamario intensivo con resonancia magnética anual o mastectomía bilateral reductora de riesgo.",
                        ],
                        "ejercicio": {
                            "pregunta": "En una gastrectomía profiláctica total por variante germinal patogénica de CDH1, el patólogo reporta en corte transoperatorio foco residual de mucosa cardial gástrica en el margen esofágico proximal. ¿Qué haces antes de confeccionar la esofagoyeyunoanastomosis?",
                            "respuesta": "Ampliar de inmediato la resección esofágica distal y enviar un nuevo anillo a corte congelado hasta confirmar exclusivamente mucosa escamosa esofágica libre de glándulas gástricas, evitando dejar tejido en riesgo neoplásico residual.",
                        },
                    },
                    {
                        "titulo": "Complicaciones posoperatorias: fuga duodenal, dumping y déficit de B12",
                        "rotulos": [
                            "Fuga del muñón duodenal",
                            "Fuga esofagoyeyunal",
                            "Síndrome de dumping",
                            "Déficit de B12 e hierro",
                        ],
                        "puntos": [
                            "La fuga del muñón duodenal es una complicación temida tras gastrectomía subtotal o total con reconstrucción en Y de Roux o Billroth II (1 a 3 %), asociada a disección excesiva de la irrigación, cierre con tensión u obstrucción aferente. Se manifiesta con dolor súbito derecho, fiebre, taquicardia y débito biliar; en paciente estable con fuga contenida se prioriza drenaje percutáneo, antibióticos, octreótido y nutrición parenteral o yeyunal distal, reservando cirugía para peritonitis difusa o duodenostomía controlada.",
                            "La fuga de la esofagoyeyunoanastomosis tiene mayor letalidad mediastinal y abdominal; ante fiebre, taquicardia o elevación de proteína C reactiva hacia los días cuatro a siete se realiza TC con contraste oral hidrosoluble y endoscopía. Según tamaño, estabilidad y contaminación se maneja con drenaje dirigido, prótesis cubierta, terapia de vacío endoluminal o reexploración quirúrgica con lavado y yeyunostomía.",
                            "El síndrome de dumping temprano (15 a 30 minutos posprandial) resulta del paso rápido de quimo hiperosmolar al yeyuno con secuestro de líquido intraluminal, causando cólicos, diarrea, palpitaciones y diaforesis; el dumping tardío (1 a 3 horas) refleja hipoglucemia hiperinsulinémica reactiva. Ambos se tratan inicialmente fraccionando comidas pequeñas, bajas en carbohidratos simples, ricas en fibra y proteína, evitando líquidos con los alimentos; los casos refractarios responden a acarbosa u octreótido.",
                            "La pérdida del fondo y cuerpo gástricos elimina la producción de factor intrínseco y ácido clorhídrico. Por ello, todo paciente tras gastrectomía total (y muchos tras subtotal) requiere reposición parenteral o sublingual/oral de dosis altas de vitamina B12 de por vida, suplementación de hierro (preferentemente ferroso con vitamina C o intravenoso si hay malabsorción), calcio citrato y vitamina D, junto con vigilancia densitométrica ósea anual o bianual.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de márgenes, linfadenectomía y reconstrucción en cáncer gástrico",
                    "columnas": ["Escenario", "Resección indicada", "Linfadenectomía / Margen", "Reconstrucción y clave"],
                    "filas": [
                        ["Antral/distal intestinal", "Gastrectomía subtotal", "D2 sin bazo/páncreas · >=3 cm proximal", "Y de Roux o Billroth II"],
                        ["Antral/cuerpo difuso (Lauren)", "Total o subtotal ampliada", "D2 · 5–8 cm proximal + corte congelado", "Y de Roux (asa 45–60 cm)"],
                        ["Proximal, fondo o Siewert III", "Gastrectomía total", "D2 (sumar 2, 4sa, 11d) · >=16 ganglios", "Esofagoyeyunal en Y de Roux"],
                        ["Portador CDH1 asintomático", "Gastrectomía profiláctica total", "D1 · confirmar mucosa esófago/duodeno", "Y de Roux + tamizaje mamario"],
                        ["Citología positiva P0CY1", "No cirugía curativa inicial", "Estadio M1 (AJCC)", "Quimioterapia sistémica + reevaluación"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar FLOT u operar de forma curativa un adenocarcinoma gástrico cT3–T4 o difuso sin laparoscopía diagnóstica ni lavado peritoneal.",
                    "Realizar esplenectomía y pancreatectomía distal de rutina durante una linfadenectomía D2 sin invasión directa tumoral.",
                    "Dejar mucosa gástrica residual en el borde proximal o distal durante una gastrectomía profiláctica total por mutación CDH1.",
                    "Descuidar la obstrucción distal del asa biliopancreática, causa mecánica oculta que rompe el muñón duodenal recién cerrado.",
                    "Omitir la suplementación vitalicia de vitamina B12, hierro, calcio y vitamina D tras una gastrectomía total.",
                ],
                "perlas": [
                    "El subtipo difuso de Lauren infiltra en profundidad bajo mucosa aparentemente sana, exigiendo márgenes proximales amplios (5–8 cm) y corte congelado.",
                    "Una citología peritoneal positiva sin implantes macroscópicos (P0CY1) equivale a metástasis M1 y cambia radicalmente la conducta quirúrgica.",
                    "La linfadenectomía D2 moderna preserva bazo y páncreas salvo infiltración directa, y exige al menos 16 ganglios evaluados por patología.",
                    "FLOT perioperatorio (cuatro ciclos pre y cuatro posoperatorios) constituye el estándar occidental para cáncer gástrico cT2+ o cN+ en pacientes aptos.",
                    "En portadores de CDH1, el corte transoperatorio debe confirmar mucosa escamosa esofágica arriba y epitelio duodenal abajo sin restos gástricos.",
                    "El dumping temprano responde al vaciamiento osmótico en 15–30 minutos y el tardío a hipoglucemia reactiva a las 1–3 horas: ambos inician con dieta fraccionada.",
                ],
            },
            "guion": {
                "entrada": "Continuamos el Bloque 1 de R3 con el cáncer gástrico, una neoplasia donde la técnica meticulosa cambia la curva de supervivencia. Integraremos biología histológica, estadificación laparoscópica con lavado peritoneal, quimioterapia perioperatoria FLOT, linfadenectomía D2 preservadora y la conducta frente a CDH1 y las complicaciones posoperatorias.",
                "puentes": [
                    "Iniciemos revisando cómo Lauren, Borrmann y Siewert predicen el patrón de infiltración y qué biomarcadores debemos exigir desde la biopsia inicial.",
                    "Avancemos ahora al valor insustituible de la laparoscopía diagnóstica con lavado peritoneal y qué significa encontrar una citología positiva oculta.",
                    "Analicemos la quimioterapia perioperatoria FLOT, por qué supera a los esquemas antiguos y qué ocurre en tumores con inestabilidad microsatelital.",
                    "Entremos al quirófano para decidir entre gastrectomía subtotal o total, definir las estaciones D2 sin tocar bazo ni páncreas y reconstruir en Y de Roux.",
                    "Revisemos el cáncer gástrico difuso hereditario ligado a CDH1 y las dos confirmaciones histológicas obligatorias en la gastrectomía profiláctica.",
                    "Cerraremos dominando el manejo de la fuga del muñón duodenal, el síndrome de dumping temprano y tardío y la reposición vitalicia de vitamina B12.",
                ],
                "cierre": "El cirujano R3 opera el cáncer gástrico respetando la biología: estadifica el peritoneo antes de iniciar FLOT, asegura márgenes acordes a Lauren, entrega una D2 limpia con al menos 16 ganglios y acompaña al paciente en su vida sin estómago.",
            },
            "tarjetas": [
                card("¿Cómo difieren el tipo intestinal y el difuso de Lauren en morfología y patrón de diseminación del cáncer gástrico?", "El intestinal forma glándulas cohesivas asociadas a gastritis crónica/H. pylori y diseminación hematógena/linfática; el difuso muestra células en anillo de sello poco cohesivas, infiltración submucosa extensa y siembra peritoneal precoz."),
                card("¿Qué caracteriza al tipo IV de Borrmann en el cáncer gástrico avanzado?", "La infiltración difusa y rígida de la pared gástrica (linitis plástica), sin úlcera ni masa delimitada, asociada a diseminación submucosa/peritoneal temprana y pronóstico reservado."),
                card("En cáncer gástrico cT3N1, ¿qué aporta el lavado peritoneal durante la laparoscopía de estadificación y cómo se clasifica P0CY1?", "Detecta células neoplásicas libres sin implantes visibles; la citología positiva (P0CY1) equivale a enfermedad metastásica M1 según AJCC y desaconseja gastrectomía curativa inmediata."),
                card("¿Qué cuatro fármacos integran el régimen perioperatorio estándar FLOT4 en adenocarcinoma gástrico resecable?", "Docetaxel, oxaliplatino, leucovorina y fluorouracilo (cuatro ciclos preoperatorios y cuatro posoperatorios en pacientes con estado funcional adecuado)."),
                card("¿Qué biomarcadores se recomiendan en la biopsia de adenocarcinoma gástrico avanzado o metastásico para guiar terapias dirigidas?", "HER2, estado MSI-H/dMMR, expresión de PD-L1 (puntaje combinado positivo) y claudina 18.2."),
                card("¿Qué margen proximal macroscópico se exige en una gastrectomía subtotal según el subtipo de Lauren?", "Al menos 3 cm en tumores expansivos o intestinales y de 5 a 8 cm en variantes infiltrativas o difusas (apoyado con corte congelado ante duda)."),
                card("En una gastrectomía subtotal con linfadenectomía D2, ¿qué estaciones extraperigástricas se agregan al grupo D1?", "Las estaciones 8a (hepática común), 9 (tronco celíaco), 11p (esplénica proximal) y 12a (arteria hepática propia en ligamento hepatoduodenal), además de la 7 si se agrupa como N2 clásica."),
                card("¿Por qué la linfadenectomía D2 occidental moderna ya no incluye esplenectomía ni pancreatectomía distal rutinarias?", "Porque los ensayos Dutch y MRC demostraron que esas resecciones accesorias disparaban la mortalidad posoperatoria sin mejorar la supervivencia salvo infiltración directa del bazo o páncreas."),
                card("¿Cuál es el mínimo de ganglios linfáticos analizados exigido para una estadificación N confiable tras gastrectomía D2?", "Un mínimo de 16 ganglios linfáticos recuperados en el estudio anatomopatológico (idealmente 25 o más en centros de alto volumen)."),
                card("En portadores de mutación germinal patogénica de CDH1 sometidos a gastrectomía profiláctica total, ¿qué debe confirmar el corte transoperatorio de ambos márgenes?", "Mucosa escamosa esofágica exclusiva en el margen proximal y mucosa duodenal en el margen distal, garantizando ausencia total de epitelio gástrico residual."),
                card("¿Qué diferencia fisiopatológica y temporal separa al síndrome de dumping temprano del dumping tardío posgastrectomía?", "El temprano (15–30 min) ocurre por desplazamiento osmótico rápido de líquido hacia el yeyuno; el tardío (1–3 h) se debe a hipoglucemia reactiva por pico excesivo de insulina."),
                card("¿Por qué todo paciente con gastrectomía total necesita reposición de vitamina B12 de por vida aunque ingiera dieta variada?", "Porque al resecar fondo y cuerpo gástrico se pierde definitivamente la secreción de factor intrínseco y ácido clorhídrico necesarios para absorber la cobalamina dietética."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un hombre de 49 años presenta adenocarcinoma gástrico en cuerpo distal con células en anillo de sello (Lauren difuso), cT3N0 en tomografía y ultrasonido endoscópico. ¿Cuál es el siguiente paso antes de planear cualquier terapia perioperatoria?",
                    [
                        ("Iniciar laparoscopía diagnóstica de estadificación con lavado peritoneal citológico", True, "Exacto: en todo cáncer gástrico cT1b/cT2 o superior, y particularmente en histología difusa, la laparoscopía con citología detecta siembra peritoneal oculta."),
                        ("Indicar PET-TC exclusiva porque detecta el 100 % de las células en anillo de sello", False, "Los carcinomas difusos y mucinosos suelen tener baja captación de fluorodesoxiglucosa y falsos negativos en PET-TC."),
                        ("Practicar gastrectomía subtotal directa sin estadificación adicional", False, "Omitir estadificación peritoneal y neoadyuvancia incrementa cirugías fútiles y recaídas."),
                        ("Solicitar únicamente CEA y CA 19-9 para excluir carcinomatosis", False, "Los marcadores séricos normales no descartan enfermedad peritoneal."),
                    ],
                ),
                preg(
                    2,
                    "En una gastrectomía subtotal con linfadenectomía D2 por cáncer gástrico antral cT3N1, ¿qué hallazgo obligaría a convertir el procedimiento a gastrectomía total o añadir resección esplénica?",
                    [
                        ("Tener un tumor de Lauren tipo intestinal bien delimitado a 7 cm de la unión esofagogástrica", False, "Un intestinal a 7 cm del cardias permite margen proximal adecuado con gastrectomía subtotal."),
                        ("Margen proximal positivo en corte congelado o invasión macroscópica directa del hilio esplénico que impida obtener R0", True, "Correcto: la imposibilidad de margen proximal sano obliga a total, y la esplenectomía solo se justifica ante infiltración directa o afectación macroscópica del hilio."),
                        ("Identificar un ganglio en la estación 6 infrapilórica", False, "La estación 6 pertenece a la disección D1 habitual de la gastrectomía subtotal."),
                        ("Haber completado cuatro ciclos preoperatorios de FLOT sin progresión", False, "La neoadyuvancia FLOT es compatible con gastrectomía subtotal cuando el margen proximal es seguro."),
                    ],
                ),
                preg(
                    3,
                    "Un varón de 63 años es intervenido con gastrectomía subtotal y reconstrucción en Y de Roux tras FLOT; patología reporta margen proximal libre, 22 ganglios evaluados (4 positivos) y ausencia de invasión vascular macroscópica. ¿Qué afirmación describe mejor la calidad quirúrgica y conducta siguiente?",
                    [
                        ("La linfadenectomía es insuficiente porque se exigen al menos 50 ganglios", False, "El mínimo aceptado para estadificación óptima es de 16 ganglios; 22 ganglios es adecuado."),
                        ("Se debe realizar esplenectomía diferida en seis semanas", False, "La esplenectomía profiláctica no aporta beneficio y aumenta morbilidad."),
                        ("La pieza cumple estándares R0 y >=16 ganglios; corresponde completar los cuatro ciclos posoperatorios de FLOT según tolerancia", True, "Exacto: el protocolo FLOT4 contempla cuatro ciclos preoperatorios y cuatro posoperatorios tras recuperación quirúrgica."),
                        ("El reporte contraindica cualquier quimioterapia ulterior", False, "Al contrario, la positividad ganglionar respalda concluir la fase posoperatoria del esquema perioperatorio."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 26 años sin síntomas resulta portadora de una variante germinal patogénica en CDH1 tras diagnosticarse cáncer gástrico difuso en su madre y cáncer de mama lobulillar en su tía. Su endoscopía con 30 biopsias aleatorias es negativa. ¿Cuál es la recomendación más sólida?",
                    [
                        ("Suspender todo seguimiento porque una endoscopía negativa excluye riesgo vitalicio", False, "Las lesiones tempranas en anillo de sello son submucosas y escapan con frecuencia a biopsias aleatorias."),
                        ("Administrar erradicación de Helicobacter pylori como única medida preventiva", False, "El riesgo en CDH1 es genético autosómico dominante y no se elimina erradicando H. pylori."),
                        ("Realizar antrectomía parcial con preservación de fondo gástrico", False, "Una gastrectomía parcial deja intacto el riesgo neoplásico en el remanente gástrico."),
                        ("Recomendar gastrectomía profiláctica total con confirmación transoperatoria de mucosa esofágica proximal y duodenal distal, además de vigilancia mamaria con resonancia", True, "Correcto: la gastrectomía profiláctica total sin remanente gástrico previene el cáncer difuso hereditario y la resonancia mamaria cubre el riesgo lobulillar."),
                    ],
                ),
                preg(
                    5,
                    "En el día cinco tras gastrectomía total con Y de Roux, un paciente presenta dolor súbito en hipocondrio derecho, fiebre de 38.7 °C y salida de líquido amarillo-verdoso por el drenaje subhepático (bilirrubina elevada en drenaje). Está hemodinámicamente estable. ¿Qué complicación sospechas y cuál es la prioridad?",
                    [
                        ("Fuga del muñón duodenal; estabilizar, antibióticos, drenaje dirigido/percutáneo, descartar obstrucción del asa biliopancreática y dar soporte nutricional parenteral o yeyunal", True, "Exacto: el débito bilioso derecho con estabilidad clínica orienta a fuga duodenal contenida tratable inicialmente con drenaje, antibióticos y descompresión."),
                        ("Dumping temprano fisiológico; reiniciar azúcares simples", False, "El dumping nunca produce salida de bilis por el drenaje ni fiebre."),
                        ("Trombosis venosa profunda aislada; iniciar anticoagulación terapéutica sin TC", False, "Anticoagular sin aclarar un abdomen séptico biliar retrasaría el control del foco y agravaría hemorragia."),
                        ("Estreñimiento posoperatorio; indicar laxante estimulante oral", False, "Contraindicado ante sospecha de fuga visceral intraabdominal."),
                    ],
                ),
                preg(
                    6,
                    "Tres meses después de una gastrectomía total, un paciente refiere episodios de palpitaciones, sudoración fría, temblor y confusión leve exactamente 2 horas después de ingerir comidas ricas en pan blanco y jugos dulces. ¿Cuál es el mecanismo y la primera medida terapéutica?",
                    [
                        ("Reflujo alcalino biliar por asa de Roux corta; colocar stent esofágico", False, "El reflujo alcalino genera pirosis amarga y esofagitis, no hipoglucemia neuroglucopénica a las 2 horas."),
                        ("Síndrome de dumping tardío (hipoglucemia hiperinsulinémica reactiva); fraccionar la dieta reduciendo carbohidratos simples y añadiendo fibra y proteína", True, "Correcto: el dumping tardío aparece 1–3 horas posprandial por pico exagerado de insulina y responde primariamente a ajuste dietético."),
                        ("Fuga tardía esofagoyeyunal; reoperar de inmediato", False, "La presentación episódica posprandial sin fiebre ni sepsis corresponde a dumping tardío, no a fuga."),
                        ("Déficit agudo de zinc; infundir sulfato de zinc en bolo intravenoso", False, "El déficit de zinc causa dermatitis y alopecia, no hipoglucemia reactiva posprandial."),
                    ],
                ),
                preg(
                    7,
                    "En la clasificación macroscópica de Borrmann, ¿a qué corresponde un adenocarcinoma gástrico ulcerado con bordes elevados, bien delimitados y sin infiltración difusa parietal evidente?",
                    [
                        ("Borrmann tipo IV (linitis plástica)", False, "El tipo IV es infiltración difusa rígida sin lesión bien delimitada."),
                        ("Borrmann tipo I (polipoide no ulcerado)", False, "El tipo I es una masa polipoide exofítica sin ulceración predominante."),
                        ("Borrmann tipo II (ulcerado circunscrito de bordes elevados)", True, "Exacto: el tipo II presenta úlcera definida con bordes netos elevados; el tipo III tiene úlcera infiltrante con márgenes difusos."),
                        ("Cáncer gástrico temprano intramucoso 0-IIa", False, "Borrmann clasifica únicamente el cáncer gástrico avanzado, no las lesiones tempranas 0."),
                    ],
                ),
                preg(
                    8,
                    "A los dos años de una gastrectomía total en Y de Roux, un paciente presenta fatiga progresiva, parestesias en pies y anemia macrocítica (VCM 112 fL) con ferritina normal. ¿Qué deficiencia es más probable y qué factor omitido la explica?",
                    [
                        ("Déficit de vitamina K por consumo de antibióticos orales", False, "Causa coagulopatía con INR prolongado, no anemia megaloblástica ni neuropatía."),
                        ("Déficit de calcio por falta de exposición solar", False, "Se asocia a osteomalacia y tetania, no a macrocitosis."),
                        ("Déficit de cobre exclusivo sin alteración del ácido gástrico", False, "Aunque puede dar neuropatía, tras gastrectomía total la causa clásica ampliamente prevalente es B12."),
                        ("Déficit de vitamina B12 por ausencia de factor intrínseco tras resecar fondo y cuerpo gástricos", True, "Exacto: la pérdida definitiva de células parietales requiere suplementación parenteral o de altas dosis de B12 de por vida."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Decisión integral en cáncer gástrico difuso avanzado y riesgo hereditario",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente de 46 años con adenocarcinoma gástrico en cuerpo medio-distal, Lauren difuso con células en anillo de sello, cT3N1 en TC y USE. Su hermana falleció de cáncer gástrico difuso a los 36 años. ¿Cuál es el paso diagnóstico inmediato antes de comenzar quimioterapia?",
                        "opciones": [
                            {"t": "Laparoscopía diagnóstica con lavado peritoneal citológico y referencia paralela a genética para estudio germinal de CDH1", "ok": True, "ir": "n2", "fb": "Brillante integración R3: excluyes siembra peritoneal oculta antes de FLOT y activas consejo genético por criterios claros de CGDH."},
                            {"t": "Operarla mañana con gastrectomía subtotal simple de 1 cm de margen", "ok": False, "ir": "n1", "fb": "Doble error grave: omite estadificación peritoneal/FLOT y deja un margen proximal completamente insuficiente para histología difusa."},
                            {"t": "Realizar únicamente una PET-TC y asumir peritoneo sano si no capta", "ok": False, "ir": "n1", "fb": "La histología difusa presenta alta tasa de falsos negativos en PET-TC."},
                        ],
                    },
                    "n2": {
                        "texto": "La laparoscopía y citología peritoneal son negativas y completa 4 ciclos de FLOT sin progresión. Dada la histología difusa y posible mutación CDH1 pendiente de reporte, ¿qué resección y linfadenectomía planificas?",
                        "opciones": [
                            {"t": "Antrectomía sin linfadenectomía para evitar fístulas", "ok": False, "ir": "n2", "fb": "Oncológicamente inaceptable en un adenocarcinoma cT3N1."},
                            {"t": "Gastrectomía total con linfadenectomía D2 preservando bazo y páncreas (>=16 ganglios), corte congelado de márgenes esofágico y duodenal y reconstrucción en Y de Roux", "ok": True, "ir": "n3", "fb": "Exacto: eliminas todo el tejido gástrico en riesgo por Lauren difuso/CDH1, obtienes D2 segura y reconstruyes sin reflujo biliar."},
                            {"t": "Gastrectomía total con esplenectomía y pancreatectomía distal rutinarias aunque no haya infiltración", "ok": False, "ir": "n2", "fb": "Innecesario: eleva morbimortalidad sin ventaja en supervivencia en ausencia de invasión directa."},
                        ],
                    },
                    "n3": {
                        "texto": "La pieza confirma ypT2N1 (24 ganglios examinados), márgenes R0 y el estudio genético confirma variante patogénica en CDH1. Tras recuperarse sin complicaciones, ¿qué seguimiento integral indicas?",
                        "opciones": [
                            {"t": "Alta definitiva sin quimioterapia adicional ni vigilancia nutricional o mamaria", "ok": False, "ir": "n3", "fb": "Omite los 4 ciclos posoperatorios de FLOT, la reposición obligatoria de B12 y el tamizaje de mama lobulillar."},
                            {"t": "Radioterapia abdominal total sin suplementos vitamínicos", "ok": False, "ir": "n3", "fb": "No es el estándar tras D2 R0 y deja sin tratar el déficit nutricional y el riesgo mamario."},
                            {"t": "Completar 4 ciclos posoperatorios de FLOT, reposición vitalicia de B12, hierro, calcio y vitamina D, vigilancia oncológica y protocolo mamario por CDH1 (resonancia anual)", "ok": True, "ir": "fin", "fb": "Manejo completo de excelencia R3 cubriendo fase sistémica, nutrición posgastrectomía y riesgo hereditario familiar."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido con éxito. Dominaste la clasificación de Lauren, la estadificación laparoscópica con citología, FLOT perioperatorio, gastrectomía total D2 en Y de Roux y manejo integral de CDH1.",
                    },
                },
            },
            "guias": [
                {"nombre": "JGCA — Japanese Gastric Cancer Treatment Guidelines 2021 (6th ed.)", "anio": 2023, "url": "https://doi.org/10.1007/s10120-022-01331-8"},
                {"nombre": "ESMO — Gastric Cancer: Clinical Practice Guideline", "anio": 2022, "url": "https://doi.org/10.1016/j.annonc.2022.07.004"},
                {"nombre": "FLOT4 Trial — Perioperative FLOT vs. ECF/ECX (The Lancet)", "anio": 2019, "url": "https://doi.org/10.1016/S0140-6736(18)32557-1"},
                {"nombre": "IGCLC — Hereditary Diffuse Gastric Cancer Guidelines (Blair et al., Lancet Oncology)", "anio": 2020, "url": "https://doi.org/10.1016/S1470-2045(20)30219-9"},
                {"nombre": "NCCN — Gastric Cancer Guidelines", "anio": 2025, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b1-gist-avanzado-linfoma",
            "numero": 3,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Tumores estromales (GIST) avanzados y linfoma gástrico",
            "subtitulo": "Estratificación de Miettinen/AFIP y Joensuu, mutaciones KIT exón 11/9 y PDGFRA D842V, imatinib neoadyuvante y adyuvante, cirugía R0 sin ruptura, oligometástasis y manejo de MALT y DLBCL",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Miettinen/AFIP, Joensuu, KIT exón 11/9 y PDGFRA D842V, imatinib neoadyuvante/adyuvante 3 años, cirugía R0 sin ruptura, oligometástasis y linfoma MALT/DLBCL",
            "preguntaInicial": "Un hombre de 58 años presenta una masa gástrica submucosa de 11 cm en el cardias sin metástasis cuya biopsia por ultrasonido endoscópico confirma GIST con mutación en KIT exón 11, y esa misma tarde valoras a una mujer de 64 años con linfoma difuso de células B grandes gástrico perforado: ¿en qué paciente operas primero, cuándo prefieres imatinib neoadyuvante y por qué la estrategia quirúrgica es opuesta en ambas neoplasias?",
            "resumen": {
                "intro": "En las neoplasias gástricas no epiteliales el éxito del cirujano R3 radica en saber cuándo detener el bisturí y cuándo operar con precisión extrema. Mientras los tumores del estroma gastrointestinal (GIST) son radiorresistentes y quimiorresistentes pero sensibles a inhibidores de tirosina cinasa guiados por genotipo —exigiendo resección R0 sin ruptura capsular—, los linfomas gástricos (MALT y difuso de células B grandes) se curan con erradicación de Helicobacter pylori o inmunoquimioterapia R-CHOP, relegando la cirugía exclusivamente a urgencias.",
                "secciones": [
                    {
                        "titulo": "Estratificación de riesgo en GIST: Miettinen/AFIP y criterios de Joensuu",
                        "rotulos": [
                            "Cuatro variables pronósticas",
                            "Gástrico vs. intestino delgado",
                            "Criterios de Joensuu y ruptura",
                            "Inmunohistoquímica CD117/DOG1",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b1-svg-gist-linfoma",
                            "Esquema de decisión en tumores gástricos no epiteliales: riesgo y genotipo en GIST, imatinib, cirugía R0 y algoritmos de MALT y DLBCL.",
                        ),
                        "puntos": [
                            "Los GIST se originan en las células intersticiales de Cajal y expresan clásicamente CD117 (c-KIT) en cerca del 95 % de los casos y DOG1 con altísima sensibilidad, siendo este último fundamental para diagnosticar los raros GIST negativos a CD117. Su potencial maligno no se clasifica de forma binaria como benigno o maligno, sino como un continuo probabilístico de recurrencia basado en tamaño tumoral, índice mitótico por 5 mm², localización anatómica y presencia de ruptura capsular.",
                            "La clasificación de Miettinen/AFIP demostró que la localización modifica drásticamente el pronóstico para un mismo tamaño y número de mitosis: los GIST gástricos presentan un comportamiento notablemente más favorable que los de duodeno, yeyuno-íleon o recto. Por ejemplo, un tumor de 6 a 10 cm con <=5 mitosis por 5 mm² conlleva riesgo bajo-intermedio en estómago (cerca de 3–12 %), pero riesgo intermedio-alto o superior en intestino delgado.",
                            "Los criterios modificados de Joensuu (esquema del NIH modificado) incorporaron la ruptura tumoral espontánea o intraoperatoria como un determinante independiente de alto riesgo: todo GIST que se rompe hacia la cavidad peritoneal pasa automáticamente a la categoría de alto riesgo de recurrencia por siembra microscópica, independientemente de su tamaño inicial o bajo índice mitótico.",
                            "Es crucial que el reporte patológico mida las mitosis en un área estandarizada de 5 mm² (equivalente aproximado a 50 campos de alto poder en microscopios antiguos, o alrededor de 20–25 en lentes modernas de campo amplio), ya que sobreestimar o subestimar dicha área altera directamente la indicación de imatinib adyuvante por tres años.",
                        ],
                    },
                    {
                        "titulo": "Genotipificación molecular: KIT exón 11, exón 9, PDGFRA D842V y resistencia",
                        "rotulos": [
                            "KIT exón 11 y 9",
                            "PDGFRA exón 18 D842V",
                            "GIST sin mutación KIT/PDGFRA",
                            "Resistencia secundaria",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Medicina de precisión en GIST: correlación entre genotipo KIT/PDGFRA, respuesta a imatinib y selección de inhibidores de tirosina cinasa en enfermedad avanzada.",
                        ),
                        "puntos": [
                            "Las guías ESMO y NCCN exigen genotipificación molecular obligatoria en prácticamente todos los GIST candidatos a tratamiento médico (riesgo intermedio-alto, neoadyuvancia o enfermedad avanzada), pues el genotipo predice sensibilidad y dosis óptima. La mutación más frecuente reside en KIT exón 11 (65–70 %), altamente sensible a imatinib estándar de 400 mg diarios tanto en neoadyuvancia como en adyuvancia y enfermedad metastásica.",
                            "Las mutaciones en KIT exón 9 (aproximadamente 10 %) predominan en intestino delgado y muestran menor sensibilidad a la dosis habitual de imatinib; por ello, en enfermedad localmente avanzada o metastásica se recomienda escalar a 800 mg diarios (400 mg cada 12 horas), alcanzando mayor supervivencia libre de progresión que con la dosis estándar. La evidencia para usar 800 mg en adyuvancia sigue siendo individualizada según guías.",
                            "El descubrimiento más trascendente para evitar toxicidad inútil es la mutación PDGFRA exón 18 D842V (alrededor de 5 %, típica de GIST gástricos epitelioides): confiere resistencia primaria absoluta a imatinib, por lo que no se indica imatinib adyuvante ni neoadyuvante; en enfermedad irresecable o metastásica el tratamiento de elección es avapritinib, un inhibidor altamente selectivo frente a dicha variante.",
                            "En el subgrupo sin mutaciones en KIT ni PDGFRA (anteriormente llamado wild-type, frecuentemente con deficiencia de succinato deshidrogenasa SDH en jóvenes o asociado a neurofibromatosis tipo 1), la respuesta a imatinib es pobre y pueden ocurrir metástasis ganglionares que excepcionalmente justifican biopsia nodal. Cuando un GIST inicialmente sensible progresa, las mutaciones secundarias en KIT (exones 13/14 o 17/18) obligan a escalar a sunitinib, regorafenib o ripretinib.",
                        ],
                    },
                    {
                        "titulo": "Imatinib neoadyuvante para preservación orgánica y adyuvancia por tres años",
                        "rotulos": [
                            "Neoadyuvancia y preservación",
                            "Evaluación temprana con TC/PET",
                            "Adyuvancia por 3 años",
                            "Seguimiento y suspensión",
                        ],
                        "puntos": [
                            "El imatinib neoadyuvante (400 mg/día en KIT exón 11 sensible) está indicado cuando la resección inicial R0 exigiría una operación mutilante de alta morbilidad —como gastrectomía total por tumor yuxtacardial, esofagectomía, pancreatoduodenectomía de Whipple por lesión duodenal o amputación abdominoperineal rectal— o cuando existe alto riesgo de ruptura tumoral por tamaño excesivo. Antes de iniciarlo es obligatorio confirmar histología y genotipo para excluir PDGFRA D842V.",
                            "La respuesta al imatinib neoadyuvante se evalúa de manera precoz con tomografía contrastada (aplicando criterios de Choi que valoran reducción de densidad tumoral además del tamaño) o PET-TC a las 4 a 8 semanas para detectar resistencia primaria; el tratamiento suele mantenerse entre 6 y 12 meses hasta alcanzar la meseta de máxima reducción antes de proceder a la cirugía con preservación orgánica.",
                            "Tras resección completa R0, los pacientes con GIST de alto riesgo según Miettinen o Joensuu —y aquellos con ruptura tumoral espontánea o iatrogénica— deben recibir imatinib adyuvante durante al menos tres años. El ensayo aleatorizado SSGXVIII/AIO demostró que tres años de imatinib superan claramente a un año tanto en supervivencia libre de recurrencia como en supervivencia global.",
                            "Los tumores de muy bajo y bajo riesgo (por ejemplo, gástricos <2 cm o 2–5 cm con pocas mitosis) se curan con vigilancia o resección sin adyuvancia. Como muchas recurrencias aparecen tras suspender imatinib al tercer año, el seguimiento con tomografía abdominal cada 3 a 6 meses se intensifica en los primeros años posteriores a la suspensión, manteniéndose a largo plazo dada la posibilidad de recaídas tardías.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 62 años tiene un GIST gástrico de 9 cm adyacente a la unión esofagogástrica confirmado por biopsia endoscópica. El genotipo reporta mutación en PDGFRA exón 18 D842V. ¿Le iniciarías imatinib neoadyuvante para intentar reducirlo antes de operar?",
                            "respuesta": "No. La mutación PDGFRA D842V confiere resistencia primaria absoluta a imatinib; administrarlo retrasaría innecesariamente la cirugía con riesgo de progresión. Debe planearse resección quirúrgica R0 directa por equipo experimentado (o valorar avapritinib solo si fuera irresecable/metastásico en protocolo apropiado).",
                        },
                    },
                    {
                        "titulo": "Cirugía R0 sin ruptura tumoral y manejo de enfermedad oligometastásica",
                        "rotulos": [
                            "Resección sin linfadenectomía",
                            "Prevención de ruptura capsular",
                            "Oligometástasis hepática/peritoneal",
                            "Rescate en progresión focal",
                        ],
                        "puntos": [
                            "El objetivo quirúrgico cardinal en GIST localizado es la resección completa macroscópica y microscópica (R0) con un margen macroscópico sano estrecho (1 a 2 cm suele bastar en estómago mediante resección en cuña o manga atípica) sin necesidad de linfadenectomía sistemática, pues los GIST KIT/PDGFRA mutados metastatizan por vía hematógena o peritoneal y excepcionalmente a ganglios (<2 %).",
                            "Evitar la ruptura de la frágil pseudocápsula tumoral es la prioridad técnica absoluta: no se deben traccionar directamente el tumor ni perforarlo con pinzas laparoscópicas; se manipula el estómago sano circundante y toda pieza se extrae protegida en bolsa extractora sin morcelación. La laparoscopía es segura en tumores <=5 cm o mayores bien posicionados cuando se garantiza extracción íntegra.",
                            "En enfermedad metastásica u oligometastásica (predominantemente hepática o implantes peritoneales aislados), la primera línea sigue siendo imatinib sistémico. Sin embargo, en pacientes altamente seleccionados con enfermedad inicialmente sensible que logran respuesta máxima o estabilización tras 6 a 12 meses de imatinib, la metastasectomía hepática o citorreducción de implantes residuales puede considerarse dentro de comité multidisciplinario manteniendo imatinib indefinidamente.",
                            "De igual forma, cuando un paciente en imatinib presenta progresión unifocal o limitada (uno o dos nódulos que crecen mientras el resto permanece controlado por el fármaco), la resección quirúrgica focal —seguida de continuación inmediata del mismo inhibidor— permite prolongar el control antes de agotar líneas sistémicas más tóxicas como sunitinib o regorafenib. La cirugía carece de beneficio en progresión multifocal difusa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 59 años con GIST metastásico hepático sensible a imatinib mantiene estables cinco lesiones, pero una única metástasis periférica del segmento III aumenta de tamaño tras dos años de tratamiento. ¿Tiene sentido quirúrgico una resección focal?",
                            "respuesta": "Sí. En progresión unifocal limitada tras respuesta global previa, la metastasectomía hepática focal manteniendo imatinib continuo permite controlar el clon resistente y prolongar el beneficio antes de escalar a sunitinib.",
                        },
                    },
                    {
                        "titulo": "Linfoma gástrico MALT: vínculo con H. pylori y alternativas no quirúrgicas",
                        "rotulos": [
                            "Estudio y ecoendoscopía",
                            "Erradicación H. pylori",
                            "Traslocación t(11;18)",
                            "Radioterapia si refractario",
                        ],
                        "puntos": [
                            "El linfoma extranodal de la zona marginal tipo MALT representa alrededor del 40 a 50 % de los linfomas gástricos primarios y se origina por estimulación antigénica crónica inducida por Helicobacter pylori. Su evaluación incluye endoscopía con biopsias múltiples de lesiones y mucosa sana, inmunohistoquímica, prueba para H. pylori, tomografía toracoabdominal, estudio medular selectivo y ultrasonido endoscópico para estadificar profundidad parietal y ganglios (sistema Lugano).",
                            "En el estadio temprano localizado (Lugano I y II1) con H. pylori positivo, la terapia de primera línea exclusiva es la erradicación antibiótica triple o cuádruple optimizada contra la bacteria (aun en algunos casos aparentemente negativos). Esta sencilla intervención induce remisión histológica completa en 70 a 80 % de los pacientes, si bien puede tardar de 6 a 12 meses en confirmarse en biopsias seriadas.",
                            "La detección por hibridación in situ de la traslocación t(11;18)(q21;q21) (fusión API2-MALT1) identifica tumores biológicamente independientes del estímulo bacteriano que rara vez responden a la erradicación de H. pylori y conllevan mayor riesgo de enfermedad más extensa; no obstante, si la bacteria está presente igual debe erradicarse.",
                            "En linfoma MALT localizado refractario tras confirmar erradicación exitosa o con t(11;18) persistente, la radioterapia de campo involucrado a dosis moderadas (24 a 30 Gy) logra tasas de control local superiores al 90 % preservando el estómago. En estadios diseminados se emplea rituximab solo o inmunoquimioterapia. La gastrectomía carece de lugar en el tratamiento electivo del linfoma MALT.",
                        ],
                    },
                    {
                        "titulo": "Linfoma difuso de células B grandes gástrico (DLBCL) e indicaciones quirúrgicas",
                        "rotulos": [
                            "Estándar inmunoquimioterápico",
                            "Por qué evitar cirugía electiva",
                            "Urgencias: perforación y sangrado",
                            "Riesgo en quimioterapia",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-linfoma-mieloma",
                            "Abordaje diagnóstico-hematológico de linfomas extranodales MALT y DLBCL: estadificación Lugano, inmunoquimioterapia R-CHOP y vigilancia multidisciplinaria.",
                        ),
                        "puntos": [
                            "El linfoma difuso de células B grandes (DLBCL) gástrico es la estirpe más frecuente y agresiva de los linfomas primarios del estómago. Su estadificación sigue la clasificación de Lugano apoyada por PET-TC con fluorodesoxiglucosa y biopsia representativa (diferenciándolo de linfoma MALT transformado). El tratamiento curativo estándar en prácticamente todos los estadios es la inmunoquimioterapia sistémica R-CHOP (rituximab, ciclofosfamida, doxorrubicina, vincristina y prednisona), con o sin radioterapia consolidatoria.",
                            "La cirugía electiva profiláctica ya no tiene ninguna indicación en el DLBCL gástrico: estudios comparativos demostraron supervivencias equivalentes con R-CHOP solo frente a gastrectomía más quimioterapia, pero con morbilidad sustancialmente menor y preservación completa del estómago cuando se evita resecarlo.",
                            "El papel del cirujano general en linfoma gástrico —tanto MALT como DLBCL— se limita estrictamente al manejo de urgencias potencialmente mortales: perforación libre (espontánea o secundaria a necrosis tumoral inducida por los primeros ciclos de R-CHOP), hemorragia digestiva masiva refractaria a endoscopía y embolización transarterial, u obstrucción pilórica o gástrica intratable.",
                            "En una perforación gástrica por DLBCL durante quimioterapia suele presentarse un defecto amplio con bordes friables y neutropenia concurrente; según la estabilidad hemodinámica se ejecuta reparación con parche de epiplón y biopsias o, cuando hay necrosis tumoral extensa y el paciente tolera resección, gastrectomía de control del foco. Es fundamental retrasar la reanudación de quimioterapia hasta confirmar cicatrización segura y recuperación hematológica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el primer ciclo de R-CHOP por un DLBCL gástrico transmural, un paciente desarrolla abdomen en tabla y neumoperitoneo libre por perforación de 3 cm en antro con bordes necróticos. ¿Cuál es el rol de la cirugía en este escenario?",
                            "respuesta": "Aquí sí está plenamente indicada la cirugía de urgencia: reanimación, antibióticos y laparotomía/laparoscopía para controlar la sepsis abdominal mediante gastrectomía de control de daños o cierre con parche de epiplón según estabilidad, grado de necrosis y reserva fisiológica.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa terapéutica de neoplasias gástricas no epiteliales",
                    "columnas": ["Entidad", "Primera línea", "Rol quirúrgico", "Clave molecular/clínica"],
                    "filas": [
                        ["GIST KIT exón 11", "Cirugía R0; imatinib 400 mg si alto riesgo/neoady.", "Pilar curativo sin linfadenectomía", "No romper pseudocápsula; 3 años adyuvancia"],
                        ["GIST KIT exón 9", "Imatinib 800 mg/día en avanzado", "Resección R0 si localizado/preservable", "Más frecuente en intestino delgado"],
                        ["GIST PDGFRA D842V", "Cirugía R0 directa (avapritinib si irresecable)", "Evitar retraso con imatinib", "Resistencia primaria absoluta a imatinib"],
                        ["Linfoma MALT I–II1", "Erradicación de H. pylori", "Solo urgencias complicadas", "t(11;18) predice no respuesta -> RT 24–30 Gy"],
                        ["DLBCL gástrico", "R-CHOP +/- radioterapia", "Solo perforación, sangrado u obstrucción", "Preservar estómago; vigilar necrosis en ciclo 1"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar imatinib neoadyuvante sin genotipificación previa, exponiendo a pacientes con PDGFRA D842V a progresión por resistencia primaria.",
                    "Manipular directamente o morcelar un GIST provocando ruptura capsular, lo que lo reclasifica automáticamente como de alto riesgo peritoneal según Joensuu.",
                    "Realizar linfadenectomía D2 rutinaria en GIST gástrico típico KIT/PDGFRA mutado.",
                    "Programar una gastrectomía electiva de primera línea para un linfoma MALT localizado o un DLBCL gástrico no complicado.",
                    "Reanudar R-CHOP de forma precoz tras reparar una perforación por DLBCL antes de comprobar cicatrización segura y recuperación de neutrófilos.",
                ],
                "perlas": [
                    "En Miettinen/AFIP, un GIST gástrico siempre tiene mejor pronóstico que uno de intestino delgado o recto del mismo tamaño y conteo mitótico.",
                    "Cualquier ruptura tumoral espontánea o iatrogénica convierte un GIST en alto riesgo de recurrencia peritoneal según Joensuu.",
                    "KIT exón 11 responde a 400 mg de imatinib; KIT exón 9 avanzado requiere 800 mg; PDGFRA D842V es completamente resistente a imatinib.",
                    "En GIST de alto riesgo se indican tres años de imatinib adyuvante (ensayo SSGXVIII/AIO) para mejorar supervivencia libre de recurrencia y global.",
                    "La erradicación de H. pylori cura entre 70 y 80 % de los linfomas MALT gástricos tempranos; ante falla o t(11;18) se indica radioterapia.",
                    "En el DLBCL gástrico la cirugía se reserva estrictamente para perforación, hemorragia refractaria u obstrucción mecánica.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema de R3 abordamos dos tumores gástricos no epiteliales con estrategias opuestas: el GIST avanzado guiado por genotipo y los linfomas gástricos MALT y difuso de células B grandes. Aprenderemos exactamente cuándo operar para preservar el órgano y cuándo el mejor bisturí es el que no se usa.",
                "puentes": [
                    "Comencemos revisando la estratificación de riesgo en GIST según Miettinen/AFIP y el peso decisivo que agregó Joensuu a la ruptura capsular.",
                    "Pasemos a la genotipificación molecular: cómo distinguir KIT exón 11, KIT exón 9 y la trampa de resistencia primaria PDGFRA D842V.",
                    "Revisemos cuándo indicar imatinib neoadyuvante para rescatar un órgano, cómo evaluar su respuesta temprana y por qué la adyuvancia dura tres años.",
                    "Entremos ahora a los principios de la cirugía R0 sin linfadenectomía ni ruptura, y el nicho selectivo de la resección en enfermedad oligometastásica.",
                    "Demos un giro hacia el linfoma gástrico MALT, el papel curativo de erradicar Helicobacter pylori y qué predice la traslocación t(11;18).",
                    "Concluiremos con el linfoma difuso de células B grandes, el triunfo de R-CHOP sobre la gastrectomía electiva y las tres urgencias que sí requieren quirófano.",
                ],
                "cierre": "Dos reglas de oro resumen este tema: en GIST opera con genotipo en mano, extrae íntegro sin romper la cápsula y completa tres años de imatinib cuando sea de alto riesgo; en linfoma gástrico trata con erradicación o R-CHOP y reserva el quirófano solo para las urgencias.",
            },
            "tarjetas": [
                card("Según la estratificación de Miettinen/AFIP, ¿qué localización de GIST conlleva mejor pronóstico para igual tamaño e índice mitótico: estómago o yeyuno-íleon?", "El estómago presenta un riesgo sustancialmente menor de progresión y recurrencia que el duodeno, yeyuno-íleon o recto para el mismo tamaño y conteo mitótico."),
                card("¿Qué evento incorporado en los criterios modificados de Joensuu convierte automáticamente a un GIST en alto riesgo de recurrencia?", "La ruptura tumoral espontánea o iatrogénica hacia la cavidad peritoneal, por riesgo elevado de implantes peritoneales difusos."),
                card("En un GIST gástrico con inmunohistoquímica CD117 negativa, ¿qué marcador confirma con mayor sensibilidad el diagnóstico?", "DOG1, expresado en la gran mayoría de los GIST incluso cuando c-KIT (CD117) resulta negativo o débil."),
                card("¿Qué mutación en GIST avanzado justifica duplicar la dosis de imatinib a 800 mg/día (400 mg cada 12 h)?", "La mutación en el exón 9 del gen KIT, más común en GIST de intestino delgado y menos sensible a la dosis estándar de 400 mg."),
                card("¿Qué implicación terapéutica inmediata tiene detectar la mutación PDGFRA exón 18 D842V en un GIST gástrico?", "Confiere resistencia primaria absoluta a imatinib: no se da imatinib adyuvante ni neoadyuvante; se opera directamente si es resecable o se considera avapritinib en enfermedad irresecable/metastásica."),
                card("¿Cuál es el objetivo principal y la duración típica del imatinib neoadyuvante en un GIST localmente avanzado sensible?", "Reducir volumen tumoral para lograr resección R0 con preservación orgánica (evitando gastrectomía total, Whipple o esofagectomía) y menor riesgo de ruptura; suele darse 6 a 12 meses hasta meseta de respuesta."),
                card("Según el ensayo SSGXVIII/AIO, ¿cuánto tiempo se indica imatinib adyuvante tras resección R0 de un GIST de alto riesgo con mutación sensible?", "Al menos tres años, lo que incrementa significativamente la supervivencia libre de recurrencia y la supervivencia global frente a un año."),
                card("¿Qué criterios evalúa el método de Choi en la tomografía temprana de un GIST tratado con imatinib?", "No solo la reducción de tamaño tumoral, sino también la disminución de densidad (hipodensidad por degeneración mixoide/necrosis) en unidades Hounsfield."),
                card("¿En qué dos escenarios de GIST metastásico puede justificarse la cirugía dentro de un comité multidisciplinario?", "En enfermedad oligometastásica residual estabilizada/respondida tras 6–12 meses de imatinib, o en progresión focal limitada (unifocal) continuando luego el inhibidor sistémico."),
                card("¿Cuál es el tratamiento de primera línea en el linfoma gástrico MALT localizado (Lugano I–II1) positivo para Helicobacter pylori?", "Erradicación antibiótica de Helicobacter pylori, que induce remisión histológica completa en aproximadamente 70 a 80 % de los casos."),
                card("¿Qué predice la presencia de la traslocación t(11;18)(q21;q21) en un linfoma gástrico MALT y qué rescate local suele utilizarse?", "Predice independencia antigénica y muy baja respuesta a la erradicación bacteriana; el rescate de elección en enfermedad localizada es radioterapia de campo involucrado (24–30 Gy)."),
                card("En el linfoma difuso de células B grandes (DLBCL) gástrico, ¿cuáles son las únicas indicaciones aceptadas de intervención quirúrgica?", "Urgencias por complicaciones agudas: perforación libre (espontánea o durante R-CHOP), hemorragia masiva refractaria u obstrucción mecánica intratable."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 57 años tiene un GIST yeyunal resecado R0 de 7.5 cm con 4 mitosis por 5 mm², sin ruptura capsular. Comparado con un GIST gástrico del mismo tamaño y mitosis, ¿cómo se comporta su riesgo según Miettinen/AFIP?",
                    [
                        ("Mayor riesgo de recurrencia por ser de intestino delgado frente al estómago", True, "Exacto: en Miettinen/AFIP la localización no gástrica (duodeno, yeyuno-íleon, recto) confiere un riesgo sensiblemente más elevado que la gástrica."),
                        ("Riesgo estrictamente nulo porque no superó 5 mitosis", False, "Un tumor de 7.5 cm en intestino delgado ya posee potencial significativo de recaída aunque tenga <=5 mitosis."),
                        ("Menor riesgo porque el yeyuno carece de drenaje portal", False, "El yeyuno drena precisamente al sistema porta y su localización empeora el pronóstico."),
                        ("Riesgo idéntico independientemente del órgano de origen", False, "El sitio anatómico es una de las tres variables centrales de la tabla de Miettinen."),
                    ],
                ),
                preg(
                    2,
                    "Un paciente de 63 años es diagnosticado con un GIST gástrico de 10 cm adyacente al cardias. La biopsia guiada por ultrasonido endoscópico demuestra CD117 (+), DOG1 (+) y mutación en KIT exón 11. No hay metástasis en TC. ¿Cuál estrategia optimiza preservación gástrica y seguridad oncológica?",
                    [
                        ("Esofagectomía total de urgencia sin evaluar neoadyuvancia", False, "Operar de entrada implicaría una resección mayor mórbida cuando el tumor tiene una mutación altamente sensible a imatinib."),
                        ("Imatinib neoadyuvante (400 mg/día) con reevaluación temprana por TC para reducir tamaño y realizar resección R0 preservadora", True, "Correcto: en KIT exón 11 sensible, imatinib neoadyuvante encoge la masa y permite una resección en cuña o proximal segura sin romper la cápsula."),
                        ("Quimioterapia con esquema FLOT durante cuatro ciclos", False, "Los GIST son refractarios a la quimioterapia citotóxica convencional como FLOT."),
                        ("Radioterapia externa de 50 Gy exclusiva sin cirugía", False, "Los GIST son tumores radiorresistentes y requieren resección quirúrgica R0."),
                    ],
                ),
                preg(
                    3,
                    "Un varón de 60 años con GIST gástrico de 8 cm en curvatura mayor presenta genotipo PDGFRA exón 18 D842V sin metástasis. ¿Qué fármaco se debe evitar como neoadyuvancia o adyuvancia?",
                    [
                        ("Omeprazol en caso de sangrado mucoso", False, "Los inhibidores de bomba de protones no interfieren con la decisión oncológica."),
                        ("Profilaxis antibiótica cefazolina preoperatoria", False, "La profilaxis quirúrgica habitual sigue indicada."),
                        ("Imatinib, por resistencia primaria absoluta asociada a D842V", True, "Exacto: D842V impide la unión eficaz de imatinib; debe operarse directamente R0 o emplear avapritinib si fuera irresecable o metastásico."),
                        ("Heparina de bajo peso molecular para tromboprofilaxis", False, "La tromboprofilaxis perioperatoria sigue siendo obligatoria."),
                    ],
                ),
                preg(
                    4,
                    "Durante una resección laparoscópica de un GIST gástrico de 4.5 cm, el trócar o una pinza rompen accidentalmente la pseudocápsula tumoral, derramando contenido friable en el cuadrante superior izquierdo. Patología reporta 2 mitosis/5 mm². Según Joensuu, ¿cómo cambia el manejo posoperatorio?",
                    [
                        ("No cambia nada porque tuvo pocas mitosis y tamaño <5 cm", False, "Falso: la ruptura capsular eleva drásticamente el riesgo de siembra peritoneal aun con bajo conteo mitótico."),
                        ("Se indica quimioterapia intraperitoneal con R-CHOP", False, "R-CHOP es para linfomas de células B, no para GIST."),
                        ("Se debe completar esplenectomía y pancreatectomía distal inmediata", False, "La resección esplenopancreática no elimina células libres ya diseminadas en el peritoneo."),
                        ("Se reclasifica automáticamente como alto riesgo y se recomienda imatinib adyuvante durante al menos tres años (si el genotipo es sensible)", True, "Exacto: Joensuu sitúa toda ruptura tumoral en categoría de alto riesgo con beneficio claro de imatinib adyuvante prolongado."),
                    ],
                ),
                preg(
                    5,
                    "Un paciente con GIST intestinal metastásico porta mutación en el exón 9 de KIT. ¿Qué ajuste terapéutico recomiendan las guías ESMO/NCCN para optimizar el control tumoral?",
                    [
                        ("Escalar imatinib a 800 mg/día (400 mg cada 12 h) desde el inicio o ante respuesta subóptima", True, "Correcto: los GIST con mutación KIT exón 9 requieren mayor exposición a imatinib (800 mg/día) para lograr mejor supervivencia libre de progresión."),
                        ("Reducir imatinib a 100 mg/día en días alternos", False, "Infradosificar acelera la progresión tumoral en el exón 9."),
                        ("Cambiar inmediatamente a linfadenectomía D2 retroperitoneal", False, "No resuelve la enfermedad metastásica ni el comportamiento hematógeno."),
                        ("Indicar erradicación triple para Helicobacter pylori", False, "H. pylori se vincula con linfoma MALT y adenocarcinoma, no con GIST."),
                    ],
                ),
                preg(
                    6,
                    "Un hombre de 52 años asintomático salvo dispepsia leve es diagnosticado con linfoma gástrico MALT estadio Lugano I, H. pylori positivo y sin traslocación t(11;18). ¿Cuál es el tratamiento inicial de elección?",
                    [
                        ("Gastrectomía subtotal con linfadenectomía D2", False, "La cirugía electiva es innecesaria y mórbida en el linfoma MALT temprano."),
                        ("Esquema de erradicación antibiótica contra Helicobacter pylori y seguimiento endoscópico con biopsias seriadas", True, "Exacto: la erradicación induce remisión histológica completa en 70 a 80 % de los casos tempranos sin traslocación t(11;18)."),
                        ("Quimioterapia R-CHOP de seis ciclos más trasplante autólogo", False, "Totalmente desproporcionado para un MALT estadio I dependiente de H. pylori."),
                        ("Imatinib 400 mg diarios por tres años", False, "Imatinib es el fármaco para GIST, no para linfomas gástricos."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente con linfoma gástrico MALT Lugano I erradicó exitosamente H. pylori hace 9 meses, pero las biopsias de control muestran linfoma persistente sin transformación de alto grado; el análisis FISH revela t(11;18)(q21;q21). ¿Cuál es la mejor estrategia curativa preservadora?",
                    [
                        ("Gastrectomía total con esofagoyeyunoanastomosis", False, "Mutilante e innecesaria existiendo terapia conservadora altamente curativa."),
                        ("Suspender toda vigilancia por tratarse de lesión indolente", False, "La enfermedad persistente requiere rescate terapéutico dirigido o seguimiento estrecho según síntomas y carga."),
                        ("Radioterapia gástrica de campo involucrado a dosis moderadas (24–30 Gy)", True, "Correcto: en MALT localizado refractario o positivo para t(11;18), la radioterapia alcanza >90 % de control local preservando el estómago."),
                        ("Segunda cirugía de resección en cuña más esplenectomía", False, "El linfoma MALT suele ser multifocal en la mucosa y no se cura con cuñas quirúrgicas."),
                    ],
                ),
                preg(
                    8,
                    "Un varón de 66 años es diagnosticado por endoscopía con linfoma difuso de células B grandes (DLBCL) gástrico Lugano II1 sin sangrado activo, obstrucción ni perforación. ¿Cuál es la indicación quirúrgica correcta?",
                    [
                        ("Gastrectomía total profiláctica antes del primer ciclo para evitar perforación", False, "La cirugía profiláctica no mejora supervivencia y añade morbilidad sustancial."),
                        ("Resección en cuña laparoscópica con márgenes de 1 cm", False, "Los linfomas difusos son enfermedades sistémicas infiltrativas que no se curan con resecciones locales."),
                        ("Esplenectomía con biopsia hepática de estadificación", False, "La estadificación actual se basa en PET-TC, no en laparotomía exploradora ni esplenectomía."),
                        ("Ninguna cirugía electiva: iniciar inmunoquimioterapia R-CHOP y reservar al cirujano únicamente para perforación, hemorragia refractaria u obstrucción", True, "Exacto: R-CHOP es el estándar curativo con preservación del estómago; la cirugía queda reservada a urgencias complicadas."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Dos masas gástricas no epiteliales en el mismo pase de visita",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valora primero a un paciente de 55 años con GIST gástrico de 10 cm que abraza la unión esofagogástrica sin metástasis. La biopsia endoscópica demuestra CD117 (+) y DOG1 (+), pero aún no tienes el reporte de mutaciones KIT/PDGFRA. ¿Cuál es tu paso inmediato?",
                        "opciones": [
                            {"t": "Esperar genotipificación molecular KIT/PDGFRA antes de iniciar terapia neoadyuvante; si es KIT exón 11 dar imatinib para reducir tamaño y preservar el órgano", "ok": True, "ir": "n2", "fb": "Criterio de excelencia R3: evitas dar un fármaco inútil ante un posible PDGFRA D842V y aprovechas la neoadyuvancia si resulta sensible."},
                            {"t": "Programar gastrectomía total radical con linfadenectomía D2 mañana mismo sin genotipo", "ok": False, "ir": "n1", "fb": "Subóptimo: innecesariamente mórbido si el tumor responde a imatinib y erróneo al añadir linfadenectomía D2 a un GIST."},
                            {"t": "Iniciar R-CHOP por tratarse de una neoplasia submucosa gástrica grande", "ok": False, "ir": "n1", "fb": "Grave error: el diagnóstico histológico ya confirmó GIST, no linfoma."},
                        ],
                    },
                    "n2": {
                        "texto": "El genotipo resulta KIT exón 11. Tras 8 meses de imatinib 400 mg/día la lesión reduce de 10 a 4.8 cm y se separa del cardias. Entras a quirófano: ¿qué técnica aplicas?",
                        "opciones": [
                            {"t": "Resección en cuña R0 laparoscópica con márgenes sanos de 1–2 cm sin linfadenectomía, manipulando tejido sano y extrayendo en bolsa sin romper la cápsula", "ok": True, "ir": "n3", "fb": "Ejecución quirúrgica impecable: logras preservación gástrica R0 y evitas la siembra peritoneal por ruptura."},
                            {"t": "Morcelar el tumor dentro del abdomen para extraerlo por trócar de 5 mm", "ok": False, "ir": "n2", "fb": "Catastrófico: la morcelación equivale a ruptura tumoral iatrogénica masiva y diseminación peritoneal."},
                            {"t": "Ejecutar linfadenectomía celíaca y esplenectomía de rutina", "ok": False, "ir": "n2", "fb": "Innecesario en GIST mutado en KIT, con morbilidad evitable."},
                        ],
                    },
                    "n3": {
                        "texto": "Ese mismo día, en el primer ciclo de R-CHOP por un DLBCL gástrico, otro paciente desarrolla dolor súbito intenso, abdomen en tabla y aire libre subdiafragmático. ¿Cómo respondes?",
                        "opciones": [
                            {"t": "Mantener observación en cama e infundir el segundo ciclo de R-CHOP", "ok": False, "ir": "n3", "fb": "Mortal: una perforación libre con peritonitis durante quimioterapia exige control quirúrgico urgente del foco."},
                            {"t": "Indicar erradicación antibiótica ambulatoria para Helicobacter pylori", "ok": False, "ir": "n3", "fb": "Completamente inapropiado en una peritonitis aguda por perforación visceral."},
                            {"t": "Llevar a quirófano de urgencia tras reanimación para controlar la perforación (parche de epiplón o resección según estabilidad y necrosis), posponiendo R-CHOP hasta cicatrización segura", "ok": True, "ir": "fin", "fb": "Exacto: distingues perfectamente entre la ausencia de cirugía electiva en DLBCL y la indicación absoluta de cirugía ante perforación aguda."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con precisión R3. Diferenciaste el abordaje guiado por genotipo en GIST avanzado del manejo no quirúrgico electivo —y rescate urgente— de los linfomas gástricos.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESMO–EURACAN–GENTURIS — Gastrointestinal Stromal Tumours Guidelines", "anio": 2022, "url": "https://doi.org/10.1016/j.annonc.2021.09.005"},
                {"nombre": "NCCN — Gastrointestinal Stromal Tumors (GIST)", "anio": 2025, "url": "https://www.nccn.org/guidelines/category_1"},
                {"nombre": "ESMO — Marginal Zone Lymphomas (MALT) Guidelines", "anio": 2020, "url": "https://doi.org/10.1016/j.annonc.2019.10.010"},
                {"nombre": "NCCN — B-Cell Lymphomas (Gastric MALT & DLBCL)", "anio": 2025, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b1-bariatrica-revision",
            "numero": 4,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Cirugía bariátrica avanzada y de revisión",
            "subtitulo": "Complicaciones tardías pos-BGYR y LSG: hernia interna, úlcera marginal, estenosis, reflujo refractario y Barrett, respuesta clínica subóptima, conversiones escalonadas y micronutrientes",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Hernia interna (Petersen y mesentérica, signo de remolino), úlcera marginal y fístula gastrogástrica, estenosis gastroyeyunal, ERGE/Barrett pos-LSG, conversiones y déficits nutricionales",
            "preguntaInicial": "Un hombre de 41 años operado hace tres años de bypass gástrico en Y de Roux acude por tercera vez a urgencias con dolor abdominal cólico periumbilical posprandial y taquicardia leve, con tomografía que reporta giro sutil de los vasos mesentéricos: ¿por qué no puedes darle alta con antiespasmódicos, qué brechas anatómicas inspeccionarás en laparoscopía y cómo abordarías en consulta a una paciente con esófago de Barrett y reganancia de peso cinco años después de manga gástrica?",
            "resumen": {
                "intro": "Con el crecimiento sostenido de la cirugía bariátrica y metabólica, el residente R3 atiende cada vez más urgencias tardías y reoperaciones de alta complejidad. Reconocer en guardia una hernia interna con riesgo de necrosis intestinal masiva, resolver úlceras marginales o fístulas gastrogástricas, tratar estenosis, indicar conversiones fundamentadas ante reflujo intratable o respuesta clínica subóptima y prevenir secuelas neurológicas por déficit de tiamina y otros micronutrientes define la excelencia bariátrica avanzada.",
                "secciones": [
                    {
                        "titulo": "Hernia interna pos-BGYR: espacios anatómicos y signo de remolino",
                        "rotulos": [
                            "Espacios de Petersen y Brolin",
                            "Clínica engañosa intermitente",
                            "TC y signo de remolino",
                            "Exploración y cierre definitivo",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b1-svg-bariatrica-revision",
                            "Mapa diagnóstico-terapéutico de complicaciones tardías pos-BGYR y LSG, conversiones bariátricas de revisión y vigilancia de micronutrientes.",
                        ),
                        "puntos": [
                            "La hernia interna representa una de las causas más frecuentes de obstrucción intestinal tardía y pérdida catastrófica de intestino delgado tras bypass gástrico en Y de Roux (BGYR), especialmente tras pérdida masiva de grasa mesentérica que ensancha defectos inicialmente pequeños. Las dos brechas principales en reconstrucción antecólica son el espacio de Petersen (entre el mesocolon transverso y el mesenterio del asa alimentaria) y el defecto mesentérico en la yeyunoyeyunoanastomosis (brecha de Brolin); en vía retrocólica se añade el defecto mesocólico.",
                            "La presentación clásica es dolor abdominal cólico, periumbilical o posprandial intenso que suele ser intermitente durante semanas o meses y frecuentemente desproporcionado a una exploración física casi normal. Puede acompañarse de náusea o distensión escasa (porque el asa biliopancreática cerrada no comunica directamente con el reservorio), llevando a falsas altas con diagnóstico de gastritis o síndrome de intestino irritable.",
                            "La tomografía computarizada abdominal con contraste intravenoso y oral es el estudio inicial, aunque conserva una tasa de falsos negativos cercana al 15 a 30 %. Su hallazgo más específico es el signo de remolino (swirl sign: rotación de los vasos mesentéricos superiores y su grasa), complementado por desplazamiento de la yeyunoyeyunoanastomosis al cuadrante superior derecho, ingurgitación venosa o apariencia en champiñón del mesenterio.",
                            "Ante sospecha clínica firme en un paciente pos-BGYR —incluso con tomografía normal o dudosa— existe umbral bajo para laparoscopía diagnóstica inmediata. En quirófano se recorre todo el intestino delgado de manera retrógrada desde la válvula ileocecal (donde se identifica fácilmente intestino colapsado), se reduce la hernia, se evalúa viabilidad intestinal y se cierran ambas brechas con sutura no absorbible continua para evitar recurrencias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente operada de BGYR hace dos años llega con dolor cólico posprandial severo, lactato ligeramente elevado y TC descrita como 'sin dilatación clásica de asas, pero discreto remolino mesentérico en hemiabdomen izquierdo'. ¿Cuál es tu conducta segura?",
                            "respuesta": "Laparoscopía exploradora urgente sin esperar obstrucción franca ni acidosis marcada: recorrer desde el ciego en sentido retrógrado, reducir el asa herniada en Petersen o brecha yeyunoyeyunal, revisar viabilidad y cerrar ambos defectos con sutura no absorbible.",
                        },
                    },
                    {
                        "titulo": "Úlcera marginal, fístula gastrogástrica y estenosis gastroyeyunal",
                        "rotulos": [
                            "Factores de úlcera marginal",
                            "Fístula gastrogástrica oculta",
                            "Manejo médico y revisión",
                            "Estenosis gastroyeyunal",
                        ],
                        "puntos": [
                            "La úlcera marginal (en el lado yeyunal de la gastroyeyunoanastomosis) afecta hasta al 5 a 15 % de los pacientes pos-BGYR y se manifiesta con epigastralgia urente, disfagia, intolerancia oral, sangrado o perforación aguda. Sus detonantes principales modificables son el tabaquismo activo, el consumo crónico de antiinflamatorios no esteroideos (AINE), los corticoesteroides, la persistencia de Helicobacter pylori, un reservorio gástrico excesivamente grande (mayor masa ácida) o material de sutura no absorbible expuesto.",
                            "Toda úlcera marginal refractaria o recurrente obliga a descartar una fístula gastrogástrica mediante endoscopía alta y serie esofagogastroduodenal o TC con contraste oral. Dicha fístula crea una comunicación anómala entre el reservorio gástrico y el estómago excluido, permitiendo el paso de ácido clorhídrico hacia la gastroyeyunoanastomosis y perpetuando tanto las úlceras como la reganancia de peso.",
                            "El tratamiento inicial de la úlcera marginal no complicada consiste en inhibidores de bomba de protones a dosis altas (preferentemente cápsulas abiertas o líquidos para mejor absorción), sucralfato, cese absoluto de tabaco y AINE y erradicación de H. pylori. Si persiste sin cicatrizar, sangra de forma recurrente o se asocia a fístula gastrogástrica o bolsa dilatada, se indica cirugía de revisión con resección del complejo ulceroso, reconstrucción de la gastroyeyunoanastomosis y exclusión definitiva de la fístula (con resección parcial del remanente).",
                            "La estenosis de la gastroyeyunoanastomosis suele presentarse semanas a meses tras el BGYR con vómitos progresivos primero de sólidos y luego de líquidos. El diagnóstico se confirma con endoscopía digestiva alta y su tratamiento de elección es la dilatación endoscópica escalonada con balón (llevándola habitualmente hasta 12–15 mm para resolver la obstrucción sin desencadenar dilatación y reganancia de peso); la revisión quirúrgica se reserva para estenosis fibróticas refractarias a sesiones repetidas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente pos-BGYR acude con úlcera marginal profunda persistente tras cuatro meses de omeprazol y niega AINE, pero admite fumar cigarrillos electrónicos y el trago hidrosoluble revela paso mínimo hacia el estómago excluido. ¿Cuál es la conducta correcta?",
                            "respuesta": "Exigir abstinencia completa de nicotina (tabaco y vapeo), optimizar terapia ácida y programar revisión quirúrgica para resecar el complejo ulceroso, reconstruir la gastroyeyunoanastomosis y seccionar o resecar definitivamente la fístula gastrogástrica.",
                        },
                    },
                    {
                        "titulo": "Reflujo intratable, esófago de Barrett y complicaciones crónicas pos-LSG",
                        "rotulos": [
                            "Mecanismos de ERGE pos-LSG",
                            "Tamizaje de Barrett posmanga",
                            "BGYR como estándar antirreflujo",
                            "Estenosis y torsión de manga",
                        ],
                        "puntos": [
                            "La manga gástrica laparoscópica (LSG) transforma el estómago en un tubo de baja distensibilidad y alta presión intraluminal que favorece el reflujo gastroesofágico de novo o agrava el preexistente en 20 a 30 % de los casos. Además de la fisiología hipertensiva, contribuyen la migración intratorácica de la manga, una hernia hiatal no reparada al inicio, la dilatación o persistencia del fondo y la estenosis angular en la incisura angularis.",
                            "Dada la asociación entre reflujo crónico pos-LSG y metaplasia intestinal especializada, las sociedades bariátricas (ASMBS/IFSO) recomiendan vigilancia endoscópica estructurada —usualmente a los 3 a 5 años y periódicamente según hallazgos— para detectar oportunamente esofagitis severa o esófago de Barrett, incluso en pacientes con síntomas atenuados por supresores de ácido.",
                            "El manejo inicial del reflujo pos-LSG incluye optimización de inhibidores de bomba de protones, corrección dietética y descartar anomalías anatómicas con trago baritado, TC y endoscopía. Ante reflujo refractario, esofagitis erosiva grave (Los Ángeles C o D) o esófago de Barrett confirmado, el procedimiento de revisión de elección indiscutible es la conversión de manga gástrica a bypass gástrico en Y de Roux con reparación hiatal concomitante, que desvía ácido y bilis de forma simultánea.",
                            "Cuando el paciente pos-LSG acude por disfagia severa e intolerancia alimentaria, debe buscarse una estenosis o torsión helicoidal a nivel de la incisura angularis mediante esofagograma y endoscopía. Las estenosis cortas tempranas pueden responder a dilataciones endoscópicas con balón neumático de acalasia o prótesis temporal; sin embargo, las estenosis rígidas, tortuosas o recurrentes se resuelven definitivamente convirtiendo la manga en BGYR.",
                        ],
                    },
                    {
                        "titulo": "Respuesta clínica subóptima, reganancia de peso y evaluación previa",
                        "rotulos": [
                            "Definición moderna de reganancia",
                            "Descarte multidisciplinario",
                            "Evaluación anatómica completa",
                            "Optimización no quirúrgica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Evaluación preoperatoria integral y optimización nutricional, psicológica, anatómica y anestésica obligatorias antes de cualquier cirugía bariátrica de revisión.",
                        ),
                        "puntos": [
                            "Actualmente se sustituye el término peyorativo de 'fracaso' por respuesta clínica inicial subóptima (pérdida menor al 20 % del peso total o remisión inadecuada de comorbilidades) o pérdida de peso recurrente (reganancia significativa desde el nadir). La cirugía de revisión siempre conlleva mayor riesgo de fuga, sangrado y mortalidad que una primaria, por lo que no se indica precipitadamente.",
                            "El primer paso es la reevaluación integral multidisciplinaria por nutrición, psicología o psiquiatría y medicina interna para descartar causas conductuales o médicas reversibles: alimentación por picoteo continuo (grazing), consumo oculto de calorías líquidas, depresión no controlada, trastorno por atracón, medicamentos obesogénicos, hipotiroidismo o incumplimiento del seguimiento.",
                            "Simultáneamente se investiga la anatomía del procedimiento previo mediante endoscopía alta y serie esofagogastroduodenal o volumetría tomográfica tridimensional: en banda gástrica se buscan deslizamiento o erosión; en LSG, dilatación del fondo residual o de la manga completa; y en BGYR, fístula gastrogástrica, dilatación del reservorio gástrico o ensanchamiento de la gastroyeyunoanastomosis.",
                            "Antes de escalar a un quirófano de revisión puede optimizarse la farmacoterapia adyuvante con agonistas del receptor de GLP-1 o duales GIP/GLP-1 junto con intervención conductual intensiva. Solo cuando existe indicación anatómica clara, comorbilidades metabólicas reactivadas o falla sostenida pese a manejo óptimo se procede a cirugía de revisión.",
                        ],
                    },
                    {
                        "titulo": "Conversiones bariátricas: banda a LSG/BGYR y LSG a BGYR o SADI-S",
                        "rotulos": [
                            "Retiro de banda y conversión",
                            "LSG a BGYR",
                            "LSG a SADI-S o switch duodenal",
                            "Revisión pos-BGYR compleja",
                        ],
                        "puntos": [
                            "La banda gástrica ajustable acumula altas tasas de retiro tardío por intolerancia, deslizamiento, erosión intraluminal o reganancia. Ante erosión o infección aguda suele preferirse extracción sola (o endoscópica en erosiones completas) y conversión diferida en dos tiempos para evitar grapar sobre tejido inflamado y disparar fugas. En pacientes sin inflamación grave, la conversión de banda a BGYR logra mejor pérdida de peso y menor reflujo que la conversión a LSG.",
                            "Al convertir una LSG fallida, el BGYR es el estándar cuando coexisten reflujo gastroesofágico, hernia hiatal, esófago de Barrett o disfagia por estenosis de la incisura. Ofrece resultados excelentes sobre el reflujo y mejora adicional metabólica, aunque produce una pérdida ponderal adicional más moderada que las derivaciones hipoabsortivas cuando el problema aislado es obesidad severa residual sin reflujo.",
                            "En pacientes sin reflujo ni Barrett con respuesta ponderal muy subóptima o IMC aún >=40–45 kg/m² pos-LSG, las conversiones de mayor potencia metabólica son el bypass duodeno-ileal de una anastomosis con manga (SADI-S, preservando el píloro con canal común de 250 a 300 cm) o el switch duodenal clásico (BPD-DS). Ambos inducen marcada pérdida ponderal y remisión diabética, a cambio de exigir seguimiento nutricional estricto por mayor riesgo malabsortivo.",
                            "Ante reganancia pos-BGYR sin fístula gastrogástrica, las opciones quirúrgicas incluyen reducción de la bolsa o estoma (ya sea por vía endoscópica transoral con sutura o quirúrgica) o distalización controlada del bypass acortando ligeramente el canal común —siempre preservando al menos 200 a 300 cm de longitud intestinal total funcional para evitar desnutrición proteicocalórica catastrófica—.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 46 años operada de LSG hace 4 años acude con pirosis diaria refractaria a doble dosis de omeprazol, esófago de Barrett segmento corto en biopsias e IMC de 37 kg/m² con diabetes tipo 2 descontrolada. ¿Cuál conversión bariátrica elegirías?",
                            "respuesta": "Conversión de manga gástrica a bypass gástrico en Y de Roux (con reparación hiatal si existe hernia), pues trata simultáneamente el reflujo y el Barrett evitando el riesgo de reflujo biliar de SADI-S o de una remanga.",
                        },
                    },
                    {
                        "titulo": "Déficits críticos de micronutrientes: tiamina, B12, hierro, calcio y zinc",
                        "rotulos": [
                            "Tiamina y encefalopatía",
                            "Vitamina B12 y hierro",
                            "Calcio, vitamina D y hueso",
                            "Zinc, cobre y malnutrición",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Vigilancia estructurada de micronutrientes, prevención de encefalopatía de Wernicke por tiamina y soporte nutricional tras procedimientos bariátricos primarios y de revisión.",
                        ),
                        "puntos": [
                            "Las reservas corporales de tiamina (vitamina B1) se agotan en apenas dos a tres semanas ante vómitos prolongados, estenosis o ingesta inadecuada tras cualquier cirugía bariátrica. La tríada clásica de encefalopatía de Wernicke (ataxia, oftalmoplejía y confusión) puede resultar irreversible; por regla absoluta, se administra tiamina intravenosa a dosis altas (200–500 mg) antes de cualquier solución glucosada en un paciente bariátrico con vómito o alteración neurológica.",
                            "La vitamina B12 disminuye por menor acidez gástrica y separación del factor intrínseco en BGYR o procedimientos malabsortivos, requiriendo reposición oral de alta dosis, sublingual o intramuscular vitalicia (meta habitual >300–400 pg/mL). El hierro se absorbe en duodeno y yeyuno proximal (excluidos en BGYR y SADI-S), generando anemia ferropénica frecuente, sobre todo en mujeres en edad reproductiva, que exige suplementación continua o hierro intravenoso.",
                            "El calcio debe reponerse preferentemente en forma de citrato de calcio (absorbible sin requerir acidez gástrica) en dosis fraccionadas separadas al menos dos horas del hierro para evitar competencia absortiva, acompañado de vitamina D3 para prevenir hiperparatiroidismo secundario, desmineralización ósea y fracturas a largo plazo.",
                            "El zinc y el cobre también resultan vulnerables tras BGYR, BPD-DS o SADI-S: el déficit de zinc produce alopecia, disgeusia, lesiones cutáneas periorificiales y mala cicatrización; sin embargo, suplementar exceso de zinc bloquea la absorción intestinal de cobre causando mielopatía y neutropenia. Además, tras conversiones hipoabsortivas es obligatoria la vigilancia estrecha de albúmina, prealbúmina y vitaminas liposolubles (A, D, E, K).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía de selección de cirugía bariátrica de revisión",
                    "columnas": ["Escenario primario", "Problema dominante", "Revisión preferente", "Advertencia clave"],
                    "filas": [
                        ["Banda gástrica", "Erosión o infección aguda", "Retiro (diferir conversión)", "Evitar grapar sobre tejido inflamado"],
                        ["Banda gástrica", "Reganancia o intolerancia sin erosión", "BGYR (mejor que LSG)", "Menor ERGE y mayor pérdida ponderal"],
                        ["LSG previa", "ERGE refractario, Barrett o estenosis", "BGYR + reparación hiatal", "SADI-S no corrige reflujo ácido/biliar"],
                        ["LSG previa", "Reganancia severa sin reflujo", "SADI-S o switch duodenal", "Mayor riesgo malabsortivo y seguimiento"],
                        ["BGYR previa", "Úlcera refractaria / fístula GG", "Revisión anastomosis + resección", "Exigir cese total de tabaco y AINE"],
                    ],
                },
                "banderas_rojas": [
                    "Dar de alta con analgésicos a un paciente pos-BGYR con dolor cólico intermitente o signo de remolino en TC sin descartar hernia interna.",
                    "Infundir soluciones con dextrosa antes de administrar tiamina intravenosa en un paciente bariátrico con vómitos persistentes.",
                    "Convertir a SADI-S o practicar una remanga en un paciente pos-LSG con esófago de Barrett o reflujo gastroesofágico severo.",
                    "Rehacer quirúrgicamente una úlcera marginal por BGYR en un paciente que continúa fumando o consumiendo AINE sin descartar fístula gastrogástrica.",
                    "Distalizar un BGYR dejando una longitud total funcional insuficiente, desencadenando desnutrición proteica grave e insuficiencia hepática.",
                ],
                "perlas": [
                    "La tomografía normal no descarta hernia interna pos-BGYR en un 15–30 % de los casos: ante sospecha clínica firme, la laparoscopía exploradora salva intestino.",
                    "Al explorar una hernia interna pos-BGYR, recorrer el intestino delgado de forma retrógrada desde el ciego reduce confusión anatómica y evita lesiones.",
                    "Toda úlcera marginal refractaria pos-BGYR exige descartar tabaco oculto, AINE, H. pylori y fístula gastrogástrica oculta.",
                    "El bypass gástrico en Y de Roux es la conversión de elección para reflujo intratable, esófago de Barrett o estenosis rígida tras manga gástrica.",
                    "SADI-S y switch duodenal logran máxima potencia metabólica pos-LSG cuando no hay reflujo, pero obligan a vigilancia nutricional de por vida.",
                    "La tiamina intravenosa siempre precede a la dextrosa en el paciente bariátrico vomitador; el citrato de calcio debe separarse dos horas del hierro.",
                ],
            },
            "guion": {
                "entrada": "En este cuarto tema damos el salto a la cirugía bariátrica avanzada y de revisión que enfrenta todo residente R3. Revisaremos la trampa diagnóstica de la hernia interna, las úlceras marginales con fístula gastrogástrica, el manejo del reflujo y Barrett posmanga, el diseño racional de conversiones y la prevención de déficits nutricionales graves.",
                "puentes": [
                    "Empecemos en urgencias con la hernia interna pos-bypass en Y de Roux, sus dos brechas anatómicas, el signo de remolino y cuándo explorar sin dudar.",
                    "Revisemos ahora la úlcera marginal, la fístula gastrogástrica oculta y la estenosis gastroyeyunal, destacando por qué primero debemos eliminar tabaco y AINE.",
                    "Analicemos la manga gástrica fallida por reflujo severo o esófago de Barrett y por qué el bypass en Y de Roux es el estándar antirreflujo de rescate.",
                    "Abordemos la respuesta clínica subóptima y la reganancia de peso con rigor multidisciplinario antes de siquiera proponer una nueva cirugía.",
                    "Entremos a la selección técnica entre conversiones desde banda y desde manga hacia BGYR, SADI-S o switch duodenal según el perfil metabólico.",
                    "Cerraremos con los cinco micronutrientes críticos —tiamina, B12, hierro, calcio y zinc— y las reglas sencillas que previenen secuelas irreversibles.",
                ],
                "cierre": "La cirugía bariátrica de revisión premia la prudencia y la anatomía: explora temprano la hernia interna, investiga fístula y tabaco antes de revisar una úlcera, convierte el Barrett a bypass en Y de Roux y nunca olvides la tiamina antes de la dextrosa.",
            },
            "tarjetas": [
                card("¿Qué dos defectos anatómicos principales originan hernia interna en un BGYR con reconstrucción antecólica?", "El espacio de Petersen (entre mesocolon transverso y mesenterio del asa alimentaria) y la brecha mesentérica en la yeyunoyeyunoanastomosis (defecto de Brolin)."),
                card("¿Cuál es el signo tomográfico más específico de hernia interna pos-BGYR y qué limitación conserva la TC?", "El signo de remolino (rotación de vasos mesentéricos superiores); sin embargo, hasta 15–30 % de las hernias internas pueden cursar con TC normal o dudosa."),
                card("Durante una laparoscopía exploradora por sospecha de hernia interna pos-BGYR, ¿desde qué referencia anatómica conviene iniciar el conteo intestinal?", "Desde la válvula ileocecal (ciego) en sentido retrógrado, pues el intestino colapsado distal facilita orientarse y reducir el asa herniada sin confusión."),
                card("¿Qué complicación anatómica debe descartarse siempre ante una úlcera marginal refractaria acompañada de reganancia de peso pos-BGYR?", "Una fístula gastrogástrica entre el reservorio gástrico y el estómago excluido, que baña de ácido la gastroyeyunoanastomosis y permite mayor ingesta."),
                card("¿Hasta qué diámetro suele dilatarse progresivamente con balón endoscópico una estenosis de la gastroyeyunoanastomosis pos-BGYR?", "Habitualmente de 12 a 15 mm de manera escalonada, para resolver la disfagia sin provocar un estoma excesivamente ancho que favorezca reganancia de peso."),
                card("¿Por qué la manga gástrica laparoscópica (LSG) favorece reflujo gastroesofágico de novo y esófago de Barrett?", "Porque convierte el estómago en un tubo de baja distensibilidad y alta presión intraluminal, agravado si hay hernia hiatal no reparada, torsión o migración intratorácica."),
                card("¿Cuál es la cirugía de revisión preferida para un paciente pos-LSG con reflujo refractario, esofagitis grave o esófago de Barrett?", "Conversión a bypass gástrico en Y de Roux con reparación hiatal concomitante, ya que reduce presión intragástrica y desvía tanto ácido como bilis."),
                card("En un paciente con banda gástrica erosionada hacia la luz o infectada, ¿por qué suele evitarse convertir a LSG o BGYR en el mismo acto?", "Porque grapar sobre tejido inflamado, edematoso o colonizado incrementa drásticamente el riesgo de fuga anastomótica; conviene retirar la banda y diferir la conversión."),
                card("¿Qué conversión pos-LSG aporta mayor pérdida de peso adicional en un paciente sin reflujo ni Barrett pero con IMC >=40–45 kg/m² o diabetes refractaria?", "SADI-S (bypass duodeno-ileal de una anastomosis con preservación pilórica) o switch duodenal clásico (BPD-DS), asumiendo mayor vigilancia malabsortiva."),
                card("¿En cuánto tiempo se agotan las reservas corporales de tiamina tras vómitos persistentes en cirugía bariátrica y qué regla de infusión IV es obligatoria?", "Se agotan en aproximadamente 2 a 3 semanas; debe infundirse tiamina intravenosa (200–500 mg) antes de administrar cualquier solución con dextrosa."),
                card("¿Qué sal de calcio es de elección pos-BGYR y cuánto tiempo debe separarse de los suplementos de hierro?", "Citrato de calcio (no requiere acidez gástrica para absorberse), separado al menos dos horas del hierro para evitar competencia en la absorción intestinal."),
                card("¿Qué deficiencia secundaria puede desencadenarse cuando se administran dosis excesivas y prolongadas de zinc tras cirugía bariátrica malabsortiva?", "Deficiencia de cobre (por inducción de metalotioneína intestinal que bloquea la absorción de cobre), causando anemia, neutropenia y mielopatía."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un hombre de 39 años operado hace 30 meses de BGYR antecólico consulta por episodios intermitentes de dolor cólico periumbilical severo 20 minutos después de comer. Su abdomen está blando y la TC muestra rotación de los vasos mesentéricos (signo de remolino) sin líquido libre. ¿Cuál es la conducta indicada?",
                    [
                        ("Laparoscopía diagnóstica urgente con recorrido intestinal desde la válvula ileocecal, reducción y cierre de las brechas de Petersen y mesentérica con sutura no absorbible", True, "Exacto: el signo de remolino en pos-BGYR traduce hernia interna con riesgo inminente de vólvulo y necrosis aunque no exista aún irritación peritoneal."),
                        ("Alta domiciliaria con inhibidor de bomba de protones y cita en tres meses", False, "Riesgo inaceptable de estrangulación y síndrome de intestino corto catastrófico."),
                        ("Colonoscopía programada la próxima semana para descartar pólipos", False, "No diagnostica ni resuelve una hernia interna del intestino delgado."),
                        ("Colocar sonda nasogástrica y observar por cinco días hasta que suba el lactato", False, "Esperar elevación de lactato implica llegar cuando ya existe isquemia o necrosis intestinal."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 45 años pos-BGYR acude por epigastralgia refractaria y melena intermitente; la endoscopía documenta úlcera marginal recurrente de 2 cm. Niega AINE, pero fuma una cajetilla diaria y ha reganado 12 kg. ¿Qué estudio complementario es indispensable para no omitir una causa anatómica oculta?",
                    [
                        ("Gammagrafía tiroidea con yodo radiactivo", False, "No guarda relación con úlcera marginal ni reganancia anatómica pos-BGYR."),
                        ("Serie esofagogastroduodenal o TC con contraste oral para descartar fístula gastrogástrica, además de biopsias para H. pylori y cese estricto de tabaco", True, "Correcto: una fístula gastrogástrica vierte ácido del remanente gástrico a la anastomosis y explica simultáneamente úlcera persistente y reganancia."),
                        ("Manometría anorrectal de alta resolución", False, "Estudio sin relación anatómica con el reservorio gástrico."),
                        ("Únicamente duplicar la dosis de hierro oral sin más estudios", False, "No aborda la etiología ácida, tabáquica ni la probable fístula."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente de 48 años sometida hace cinco años a manga gástrica laparoscópica desarrolla regurgitación ácida nocturna refractaria a doble dosis de IBP. La endoscopía confirma esofagitis Los Ángeles grado C y un segmento de 2 cm de esófago de Barrett sin displasia; su IMC es de 36 kg/m². ¿Cuál es la mejor opción quirúrgica?",
                    [
                        ("Realizar una segunda manga gástrica más estrecha", False, "Aumentaría aún más la presión intragástrica y agravaría el Barrett."),
                        ("Convertir la manga a bypass duodeno-ileal (SADI-S)", False, "SADI-S conserva un tubo gástrico de alta presión y no controla de forma óptima el reflujo ni el Barrett."),
                        ("Convertir la manga gástrica a bypass gástrico en Y de Roux con evaluación y reparación del hiato", True, "Exacto: el BGYR es el estándar de revisión ante ERGE refractario y Barrett pos-LSG por descompresión y desvío ácido-biliar."),
                        ("Colocar una banda gástrica ajustable sobre la manga", False, "Incrementa la obstrucción distal y empeora gravemente el reflujo."),
                    ],
                ),
                preg(
                    4,
                    "Un hombre de 50 años con IMC actual de 44 kg/m² y diabetes tipo 2 persistente cuatro años después de una manga gástrica intacta no presenta reflujo, hernia hiatal ni Barrett en endoscopía, y ya optimizó dieta y fármacos. ¿Qué conversión bariátrica ofrece la mayor pérdida de peso adicional y remisión metabólica?",
                    [
                        ("Extracción de banda gástrica inexistente", False, "El paciente tiene una manga gástrica, no banda."),
                        ("Fundoplicatura de Nissen aislada", False, "No trata la obesidad severa ni la diabetes tipo 2."),
                        ("Únicamente dilatación endoscópica con balón de 15 mm", False, "La dilatación ensancharía la manga y empeoraría la reganancia ponderal."),
                        ("Conversión a SADI-S (o switch duodenal clásico BPD-DS) con compromiso estricto de seguimiento nutricional", True, "Correcto: en ausencia de ERGE/Barrett y con IMC alto, SADI-S y BPD-DS brindan la mayor potencia ponderal y metabólica."),
                    ],
                ),
                preg(
                    5,
                    "Un paciente de 34 años operado hace seis semanas de BGYR ingresa a urgencias por tres semanas de vómitos continuos y disfagia severa (probable estenosis gastroyeyunal), confusión leve, marcha inestable y nistagmo horizontal. ¿Qué intervención farmacológica debe ejecutarse antes de cualquier carga de glucosa intravenosa?",
                    [
                        ("Administrar tiamina intravenosa a dosis altas (200–500 mg) antes de soluciones dextrosadas", True, "Exacto: presenta encefalopatía de Wernicke aguda; dar glucosa sin tiamina precipita daño neurológico permanente o síndrome de Korsakoff."),
                        ("Infundir 1,000 mL de dextrosa al 10 % en bolo rápido y luego observar", False, "Precipita un colapso metabólico mitocondrial cerebral irreversible en depleción de tiamina."),
                        ("Administrar solo antieméticos orales y esperar resonancia en una semana", False, "El tratamiento de Wernicke es empírico e inmediato; no se retrasa por imagen."),
                        ("Administrar calcio intravenoso para revertir el nistagmo", False, "El nistagmo con confusión y ataxia tras vómitos bariátricos es clásico de déficit de tiamina, no de calcio."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente operada hace dos años de banda gástrica ajustable acude por intolerancia oral, infección repetida del puerto y endoscopía que muestra erosión del 40 % de la banda hacia la luz gástrica. ¿Cuál es el abordaje más seguro?",
                    [
                        ("Convertir en el mismo tiempo quirúrgico a SADI-S con engrapado gástrico inmediato", False, "Grapar tejido inflamado y erosionado conlleva tasas prohibitivas de fuga y sepsis."),
                        ("Retirar la banda contaminada (en forma quirúrgica o endoscópica cuando complete erosión), permitir cicatrización y planificar conversión diferida en un segundo tiempo", True, "Correcto: el retiro en dos tiempos reduce drásticamente fugas e infecciones al operar posteriormente sobre tejido sano."),
                        ("Inflar al máximo la banda para sellar la erosión", False, "Acelera la necrosis parietal, la migración y la perforación gástrica."),
                        ("Indicar antibióticos indefinidos dejando la banda erosionada intacta", False, "El cuerpo extraño colonizado nunca erradicará la infección mientras permanezca in situ."),
                    ],
                ),
                preg(
                    7,
                    "Seis semanas después de un BGYR, un paciente tolera solo pequeños sorbos líquidos y vomita cualquier papilla; la endoscopía muestra estenosis fibrosa limpia de 5 mm en la gastroyeyunoanastomosis sin úlcera ni isquemia. ¿Cuál es el tratamiento de primera línea?",
                    [
                        ("Reoperación inmediata para deshacer el bypass y regresar a anatomía normal", False, "Completamente desproporcionado para una estenosis benigna corta."),
                        ("Colocar una sonda nasogástrica durante tres meses sin intervenir la estenosis", False, "No resuelve la cicatriz fibrosa anular de la anastomosis."),
                        ("Dilatación endoscópica progresiva con balón hasta 12–15 mm, valorando sesiones adicionales si recurre", True, "Exacto: resuelve la gran mayoría de las estenosis gastroyeyunales tempranas con baja morbilidad y sin comprometer el efecto ponderal."),
                        ("Iniciar inmunosupresores orales de alta dosis", False, "No tiene indicación en una estenosis anastomótica posquirúrgica benigna."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente pos-BGYR de tres años pregunta por qué presenta anemia ferropénica y osteopenia progresiva si toma diariamente una tableta combinada de carbonato de calcio con sulfato ferroso en ayuno. ¿Qué ajuste nutricional correcto le indicarías?",
                    [
                        ("Suspender toda suplementación para evitar toxicidad hepática", False, "Agravaría rápidamente la anemia y el riesgo de fracturas."),
                        ("Triplicar el carbonato de calcio y tomarlo exactamente junto con el hierro", False, "El carbonato requiere ácido gástrico y el calcio bloquea la absorción intestinal del hierro."),
                        ("Sustituir ambos por zinc en dosis altas exclusivas", False, "El zinc no sustituye hierro ni calcio y en exceso induce déficit de cobre."),
                        ("Cambiar a citrato de calcio (absorbible sin ácido gástrico), separar su toma al menos 2 horas del hierro y añadir vitamina D3/vitamina C o hierro IV si persiste refractariedad", True, "Exacto: optimiza la biodisponibilidad tras excluir el duodeno y el fondo gástrico."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Urgencia nocturna pos-BGYR y decisión de revisión pos-LSG",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te llaman a urgencias por un hombre de 42 años operado de BGYR hace 4 años con dolor abdominal cólico severo posprandial de 8 horas de evolución y FC 108 lpm. La TC reporta discreta ingurgitación mesentérica con signo de remolino y desplazamiento de la yeyunoyeyunoanastomosis, sin aire libre. ¿Cuál es tu acción?",
                        "opciones": [
                            {"t": "Ingresar a laparoscopía exploradora urgente, recorrer desde el ciego en forma retrógrada, reducir la hernia interna, valorar viabilidad y cerrar ambas brechas con sutura no absorbible", "ok": True, "ir": "n2", "fb": "Excelente decisión R3: evitas que una hernia interna en evolución progrese a isquemia y necrosis masiva del intestino delgado."},
                            {"t": "Indicar alta con butilhioscina oral y dieta líquida", "ok": False, "ir": "n1", "fb": "Error crítico potencialmente fatal ante un signo tomográfico de remolino en paciente pos-BGYR."},
                            {"t": "Solicitar manometría esofágica antes de avisar a quirófano", "ok": False, "ir": "n1", "fb": "Sin relación con una obstrucción intestinal por hernia interna."},
                        ],
                    },
                    "n2": {
                        "texto": "Resuelves la hernia interna en el espacio de Petersen con intestino totalmente rosado y viable. Al día siguiente en consulta externa atiendes a una paciente de 47 años con LSG de hace 5 años, reflujo nocturno refractario, esófago de Barrett sin displasia e IMC 36. ¿Qué procedimiento recomiendas?",
                        "opciones": [
                            {"t": "Remanga gástrica más ajustada con bujía de 32 Fr", "ok": False, "ir": "n2", "fb": "Contraindicado: eleva aún más la presión intragástrica y empeora el daño esofágico."},
                            {"t": "Conversión a bypass gástrico en Y de Roux con inspección y reparación hiatal", "ok": True, "ir": "n3", "fb": "Correcto: el BGYR es la técnica de revisión de elección ante ERGE refractario y Barrett pos-LSG."},
                            {"t": "Colocar banda gástrica sobre la manga previa", "ok": False, "ir": "n2", "fb": "Incrementa la obstrucción distal y dispara reflujo severo."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de dar de alta a otra paciente pos-BGYR que ingresó con vómitos durante tres semanas por una estenosis gastroyeyunal (ya dilatada con balón), notas leve confusión y nistagmo. ¿Qué indicas de inmediato antes de iniciar suero glucosado?",
                        "opciones": [
                            {"t": "Iniciar dextrosa al 10 % sin vitaminas para aportar energía rápida", "ok": False, "ir": "n3", "fb": "Peligroso: precipita encefalopatía de Wernicke irreversible."},
                            {"t": "Dar de alta con antidepresivos sin suplementación", "ok": False, "ir": "n3", "fb": "Ignora un déficit neurológico agudo de tiamina."},
                            {"t": "Administrar tiamina intravenosa a dosis altas (200–500 mg) antes de cualquier dextrosa y ajustar suplementación vitalicia de B12, hierro, citrato de calcio, vitamina D y zinc", "ok": True, "ir": "fin", "fb": "Sobresaliente: previenes daño neurológico irreversible y blindas el seguimiento metabólico integral."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste rescate urgente de hernia interna, conversión óptima de LSG con Barrett a BGYR y prevención de encefalopatía de Wernicke.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASMBS/IFSO — Indications for Metabolic and Bariatric Surgery (SOARD)", "anio": 2022, "url": "https://doi.org/10.1016/j.soard.2022.08.013"},
                {"nombre": "ASMBS — Integrated Health Nutritional Guidelines: Micronutrients (Parrott et al.)", "anio": 2017, "url": "https://doi.org/10.1016/j.soard.2016.12.018"},
                {"nombre": "IFSO — Position Statement on SADI-S / OADS (Update 2020)", "anio": 2020, "url": "https://doi.org/10.1007/s11695-020-05134-7"},
                {"nombre": "IFSO — Consensus Statement on One-Anastomosis Gastric Bypass (OAGB)", "anio": 2020, "url": "https://doi.org/10.1007/s11695-020-04519-y"},
                {"nombre": "Multi-Society Consensus Conference and Guideline on GERD", "anio": 2023, "url": "https://doi.org/10.1007/s00464-022-09773-2"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b1-reoperacion-antirreflujo-acalasia",
            "numero": 5,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Reoperaciones por falla de cirugía antirreflujo y acalasia",
            "subtitulo": "Patrones de falla de funduplicatura, estudio anatómico y funcional completo, desmantelamiento laparoscópico/robótico con preservación vagal, rehacer vs. conversión a BGYR y manejo de acalasia persistente y megaesófago",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Envoltura deslizada (slipped Nissen), herniación intratorácica, rotación/tensión, estudio completo (esofagograma/endoscopía/TC/MAR/pH-impedancia), preservación vagal, BGYR y POEM contralateral/re-Heller/esofagectomía",
            "preguntaInicial": "Un paciente de 55 años con IMC de 37 kg/m² regresa tres años después de una funduplicatura de Nissen con disfagia persistente y reflujo recurrente: ¿qué cinco estudios mínimos exiges antes de programar reoperación, cómo proteges ambos nervios vagos al desmantelar una envoltura deslizada adherida al hiato y cuándo eliges convertir a bypass en Y de Roux o realizar un POEM contralateral en acalasia persistente?",
            "resumen": {
                "intro": "La cirugía hiatal de revisión representa una de las pruebas técnicas más delicadas para el cirujano R3 de tracto digestivo superior. Las adherencias mediastinales, la pérdida de planos quirúrgicos y el alto riesgo de perforación esofágica o lesión vagal explican que las reoperaciones tengan significativamente mayor morbilidad y menor tasa de éxito que las primarias. Un diagnóstico etiológico preciso, el estudio funcional completo, la técnica de desmantelamiento paciente y la elección individualizada del procedimiento de rescate determinan un resultado duradero.",
                "secciones": [
                    {
                        "titulo": "Patrones anatómicos y funcionales de falla de la cirugía antirreflujo",
                        "rotulos": [
                            "Herniación intratorácica",
                            "Envoltura deslizada (slipped)",
                            "Rotación, tensión y disrupción",
                            "Acalasia mal diagnosticada",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b1-svg-reoperacion-hiatal",
                            "Algoritmo clínico-quirúrgico para falla de funduplicatura y acalasia persistente: patrones de falla, estudio integral, preservación vagal y rescate.",
                        ),
                        "puntos": [
                            "La causa más frecuente de falla sintomática tardía tras funduplicatura laparoscópica es la herniación intratorácica (transdiafragmática) de la envoltura por falla de la cruroplastia o acortamiento esofágico no reconocido. Suele manifestarse con combinación de disfagia, dolor retroesternal, saciedad temprana o recurrencia de reflujo, y con frecuencia se precipita por náusea violenta, arcadas tempranas, tos crónica o esfuerzos bruscos durante el posoperatorio.",
                            "La envoltura deslizada o telescópica (slipped Nissen) ocurre cuando la funduplicatura se fija demasiado abajo sobre el cuerpo gástrico o el estómago asciende a través de la válvula, dejando una bolsa gástrica proximal por encima de la envoltura (configuración en reloj de arena o dos compartimentos). Produce simultáneamente reflujo ácido intenso desde el fondo supravalvular y disfagia obstructiva.",
                            "Otras fallas mecánicas clásicas incluyen la envoltura torcida o mal construida (por tomar el cuerpo gástrico en vez del fondo verdadero tras no seccionar los vasos cortos), la funduplicatura demasiado larga (>2 cm) o apretada que genera disfagia y síndrome gas-bloat severo, y la disrupción total o parcial de la envoltura, que reproduce nuevamente la esofagitis y pirosis originales.",
                            "Por último, nunca debe olvidarse la falla diagnóstica primaria: operar una acalasia, una obstrucción del tracto de salida de la unión esofagogástrica o una gastroparesia severa como si fuese enfermedad por reflujo simple. Esta equivocación explica disfagias catastróficas inmediatas tras una funduplicatura técnicamente perfecta y demuestra por qué la manometría es innegociable antes de toda intervención.",
                        ],
                    },
                    {
                        "titulo": "Estudio diagnóstico integral obligatorio antes de reoperar el hiato",
                        "rotulos": [
                            "Esofagograma baritado",
                            "Endoscopía con retrovisión",
                            "TC y manometría MAR",
                            "pHmetría con impedancia",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Planeación preoperatoria rigurosa en cirugía hiatal de revisión: revisión de nota operatoria previa, imagen anatómica, manometría, pHmetría y optimización del paciente.",
                        ),
                        "puntos": [
                            "Ningún cirujano debe regresar a un hiato operado sin revisar minuciosamente la nota quirúrgica previa y completar una evaluación anatómica y funcional exhaustiva. El esofagograma con bario (o contraste hidrosoluble si se sospecha perforación) define el nivel de la unión esofagogástrica, el eje esofágico, una posible dilatación o morfología sigmoidea en acalasia, la migración intratorácica de la envoltura y el vaciamiento distal.",
                            "La endoscopía digestiva alta en visión frontal y retroversión es esencial para descartar estenosis péptica, esófago de Barrett, neoplasia, esofagitis por Candida o retención alimentaria. En retroversión se identifica si los pliegues de la funduplicatura permanecen intactos y alineados, si la válvula está deslizada con bolsa gástrica superior o si se ha roto parcial o totalmente.",
                            "La tomografía toracoabdominal contrastada complementa la evaluación espacial en hernias recurrentes grandes, presencia de malla previa erosionada o adherida al esófago, desplazamiento de órganos vecinos y exclusión de pseudoacalasia tumoral. Asimismo, la manometría de alta resolución (MAR) descarta acalasia no diagnosticada previamente, evalúa reserva contráctil del cuerpo esofágico y orienta hacia envoltura parcial frente a completa.",
                            "La monitorización de pHmetría con impedancia de 24 horas (idealmente sin inhibidores de bomba cuando se busca confirmar reflujo recurrente verdadero, o con fármacos en síntomas refractarios bien documentados) distingue el reflujo ácido y débilmente ácido patológico de trastornos funcionales como la hipersensibilidad esofágica o la pirosis funcional, evitando reoperaciones fútiles que solo añadirían disfagia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente remitido por 'disfagia por Nissen apretado' presenta en la endoscopía dilatación esofágica con saliva espumosa y ausencia de esofagitis. ¿Qué par de estudios no puede faltar antes de decidir desmantelar y convertir a Toupet?",
                            "respuesta": "Esofagograma baritado (para morfología, eje y calibre esofágico) y manometría de alta resolución (para descartar acalasia mal diagnosticada desde la cirugía original, en cuyo caso requiere desmantelamiento más miotomía de Heller).",
                        },
                    },
                    {
                        "titulo": "Desmantelamiento laparoscópico o robótico seguro con preservación vagal",
                        "rotulos": [
                            "Acceso desde pilares sanos",
                            "Identificación de vagos",
                            "Desmantelamiento completo",
                            "Prueba neumática y malla",
                        ],
                        "puntos": [
                            "La disección reoperatoria del hiato debe comenzar siempre en zonas anatómicas vírgenes o con planos más predecibles —habitualmente sobre el pilar diafragmático derecho a nivel de la pars flaccida o la superficie visceral del hígado— en lugar de atacar directamente la cara anterior fibrótica de la envoltura. El abordaje robótico ofrece una ventaja ergonómica notable gracias a la visión tridimensional estable y pinzas articuladas en el mediastino estrecho.",
                            "Identificar y preservar ambos nervios vagos (anterior y posterior) es un objetivo técnico central; la vagotomía bilateral inadvertida ocurre hasta en 5 a 15 % de las reoperaciones complejas y genera gastroparesia debilitante, diarrea crónicamente intratable y vaciamiento alterado. El vago posterior suele adherirse detrás de la envoltura o sobre el pilar derecho, mientras el anterior cruza oblicuamente hacia la curvatura menor y puede confundirse con bridas fibrosas.",
                            "Una vez liberado el hiato y movido extensamente el esófago hacia el mediastino para asegurar al menos 3 cm intraabdominales sin tensión, se desmantela por completo la funduplicatura previa identificando y seccionando las suturas antiguas hasta restaurar la anatomía original (tomando precaución extrema ante engrapaduras o mallas previas sintéticas que erosionan la serosa). No debe dejarse un 'segundo Nissen' montado sobre una envoltura antigua deformada.",
                            "Concluida la disección se realiza habitualmente una prueba de integridad esofagogástrica mediante endoscopía transoperatoria con insuflación o prueba neumática bajo agua para detectar microperforaciones iatrogénicas en el acto y repararlas primariamente con cobertura serosa o muscular. En esófago corto verdadero refractario a disección mediastinal alta se considera gastroplastía de Collis. La cruroplastia posterior se refuerza selectivamente según calidad tisular, evitando mallas sintéticas rígidas permanentes en contacto directo con el esófago.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el desmantelamiento laparoscópico de un Nissen deslizado con adherencias mediastinales densas observas una pequeña apertura de 4 mm en la mucosa esofágica distal al retirar un punto previo. ¿Cuál es tu manejo intraoperatorio inmediato?",
                            "respuesta": "Completar la liberación sin tensión, reparar la mucosa con sutura fina absorbible a puntos separados y aproximar la capa muscular encima, comprobar hermeticidad con endoscopía o prueba neumática bajo agua, reforzar con tejido vascularizado y dejar drenaje cerrado vigilando estrictamente el posoperatorio.",
                        },
                    },
                    {
                        "titulo": "Rehacer funduplicatura frente a conversión a bypass gástrico en Y de Roux",
                        "rotulos": [
                            "Cuándo rehacer Toupet/Nissen",
                            "Ventajas de conversión a BGYR",
                            "Perfil ideal de obesidad",
                            "Limitaciones y consentimiento",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Precisión técnica en reconstrucción hiatal, cruroplastia posterior sin tensión, puntos de fijación sin isquemia y sutura intracorpórea en reoperaciones.",
                        ),
                        "puntos": [
                            "Cuando el paciente tiene índice de masa corporal normal, integridad vagal preservada, anatomía restaurable tras desmantelar y primera recurrencia confirmada de reflujo o falla mecánica simple, rehacer una funduplicatura —con frecuencia parcial posterior de Toupet 270° si existe dismotilidad, disfagia previa o dudas contráctiles— ofrece tasas satisfactorias de control sintomático cercanas al 75 a 85 %.",
                            "Sin embargo, cada reoperación antirreflujo sucesiva exhibe eficacia progresivamente menor (por debajo del 60 % en terceros intentos) y mayor riesgo de perforación y lesión vagal. Por ello, cuando se documenta obesidad asociada (IMC >=35 kg/m² o 30–34.9 kg/m² con síndrome metabólico), múltiples fallas previas de funduplicatura, hernia hiatal masiva recurrente o gastroparesia coexistente, la conversión a bypass gástrico en Y de Roux (BGYR) emerge como el procedimiento de rescate más duradero.",
                            "El BGYR resuelve el problema desde un paradigma mecánico y fisiológico distinto: no depende de crear una válvula de alta presión contra un hiato debilitado; en su lugar construye un reservorio gástrico pequeño de baja presión, reduce peso disminuyendo el gradiente intraabdominal y desvía por completo secreciones ácidas y biliares mediante el asa alimentaria larga (habitualmente 100 a 150 cm).",
                            "El consentimiento informado debe exponer con transparencia que toda cirugía hiatal de revisión conlleva mayor riesgo de perforación esofágica, neumotórax, esplenectomía accidental, lesión vagal y conversión a cirugía abierta, y en caso de BGYR requiere compromiso vitalicio con micronutrientes y abstención de tabaco y AINE para evitar úlceras marginales.",
                        ],
                    },
                    {
                        "titulo": "Acalasia persistente o recurrente: miotomía incompleta, POEM contralateral y re-Heller",
                        "rotulos": [
                            "Causas de falla en acalasia",
                            "Estudio con FLIP y MAR",
                            "POEM posterior contralateral",
                            "Re-Heller y dilatación",
                        ],
                        "puntos": [
                            "Aproximadamente 10 a 15 % de los pacientes tratados con miotomía de Heller o POEM presentan síntomas persistentes o recurrentes (puntaje de Eckardt >3). Las causas principales se dividen en falla temprana —casi siempre una miotomía distal incompleta (insuficiente extensión de 2 a 3 cm sobre la vertiente gástrica) o envoltura antirreflujo demasiado apretada/herniada— y falla tardía por fibrosis cicatricial, esófago sigmoideo o rara evolución a neoplasia esofágica.",
                            "La evaluación obliga a descartar obstrucción mecánica de la funduplicatura, pseudoacalasia neoplásica (especialmente si hay pérdida ponderal rápida o edad avanzada) y tipo residual de motilidad mediante endoscopía, esofagograma cronometrado (timed barium esophagogram), manometría de alta resolución y, cuando esté disponible, planimetría de impedancia funcional endoluminal (EndoFLIP) para cuantificar distensibilidad real de la unión esofagogástrica.",
                            "Cuando el estudio demuestra esófago recto o levemente dilatado con miotomía incompleta tras un Heller laparoscópico previo (donde la cara anterior está cicatrizada), la miotomía endoscópica peroral (POEM) posterior contralateral evita por completo la fibrosis abdominal previa y ofrece excelentes tasas de alivio (>80–90 %) con mínima morbilidad, aunque conlleva mayor riesgo de reflujo gastroesofágico posprocedimiento que exige vigilancia.",
                            "La reoperación con nueva miotomía de Heller laparoscópica o robótica resulta preferible cuando coexiste una funduplicatura herniada, deslizada o excesivamente apretada que debe desmantelarse obligatoriamente, permitiendo efectuar la nueva miotomía en un plano lateral virgen y reconstruir una válvula parcial laxa (Dor o Toupet). En pacientes seleccionados con cicatriz moderada o alto riesgo quirúrgico, la dilatación neumática graduada es una alternativa puente válida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 44 años tratado hace tres años con miotomía anterior de Heller + Dor refiere reaparición de disfagia con Eckardt de 7. El esofagograma cronometrado muestra columna de bario persistente con esófago recto de 4 cm y la endoscopía descarta funduplicatura apretada o hernia. ¿Qué rescate mínimamente invasivo evita la fibrosis previa?",
                            "respuesta": "Una miotomía endoscópica peroral (POEM) por pared posterior (orientación contralateral a la miotomía anterior previa), logrando nueva sección muscular segura sin disecar adherencias abdominales previas.",
                        },
                    },
                    {
                        "titulo": "Megaesófago terminal sigmoideo y criterios de esofagectomía de salvamento",
                        "rotulos": [
                            "Definición de etapa terminal",
                            "Vigilancia por cáncer escamoso",
                            "Cuándo indicar esofagectomía",
                            "Reconstrucción y pronóstico",
                        ],
                        "puntos": [
                            "La acalasia terminal (end-stage achalasia) se define típicamente por un diámetro esofágico mayor de 6 cm acompañado de tortuosidad grave, angulación en 'S' o 'calcetín' (esófago sigmoideo) que impide el vaciamiento por gravedad incluso tras múltiples miotomías. En esta etapa, la estasis crónica provoca esofagitis por fermentación, broncoaspiración repetida, pérdida ponderal severa y desnutrición progresiva.",
                            "Un aspecto oncológico frecuentemente subestimado en la acalasia crónica de larga evolución (>10–15 años) es el incremento sustancial en la incidencia de carcinoma epidermoide esofágico (y ocasionalmente adenocarcinoma), derivado de la irritación inflamatoria crónica por estasis alimentaria y nitrosaminas. Toda reevaluación de disfagia recurrente exige endoscopía meticulosa con lavado del esófago y biopsias dirigidas.",
                            "Aunque algunos grupos expertos intentan todavía un POEM o Heller modificado con rectificación esofágica en pacientes seleccionados sin angulación extrema, cuando persisten estasis masiva, infecciones respiratorias aspirativas recurrentes, fístula, neoplasia sospechada o falla tras múltiples miotomías previas, el tratamiento definitivo de salvamento es la esofagectomía.",
                            "La esofagectomía por enfermedad benigna terminal se realiza mediante abordaje mínimamente invasivo (Ivor Lewis, McKeown o transhiatal según calibre y adherencias mediastinales), utilizando preferentemente tubo gástrico si el estómago está sano (o interposición colónica cuando el estómago fue comprometido por múltiples cirugías previas). Aunque conlleva morbilidad mayor que una re-miotomía, elimina el riesgo aspirativo y ofrece alivio nutricional duradero en pacientes cuidadosamente preparados.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estrategia de rescate ante falla de cirugía antirreflujo y acalasia",
                    "columnas": ["Escenario fallido", "Causa principal típica", "Estudio dirimente", "Procedimiento de rescate preferido"],
                    "filas": [
                        ["Nissen con ERGE/disfagia (IMC <30)", "Herniación o slipped Nissen", "Esofagograma + endoscopía + MAR", "Desmantelar y rehacer (Toupet/Nissen flojo)"],
                        ["Nissen fallido repetido o IMC >=35", "Falla estructural + obesidad", "TC + endoscopía + pH-impedancia", "Conversión a bypass gástrico en Y de Roux"],
                        ["Nissen con disfagia severa inmediata", "Acalasia mal diagnosticada", "Manometría de alta resolución", "Desmantelar + Heller + parcial (o POEM)"],
                        ["Heller previo recto con Eckardt >3", "Miotomía gástrica incompleta", "Esofagograma cronometrado + FLIP", "POEM posterior contralateral"],
                        ["Megaesófago sigmoideo >6 cm refract.", "Acalasia en etapa terminal", "TC + esofagograma + biopsias", "Esofagectomía de salvamento"],
                    ],
                },
                "banderas_rojas": [
                    "Reoperar un hiato fallido sin esofagograma, endoscopía, manometría de alta resolución y evidencia objetiva de reflujo o trastorno motor.",
                    "Abordar la disección reoperatoria directamente sobre la cara anterior cicatricial de la envoltura sin iniciar desde planos sanos de los pilares.",
                    "Omitir la prueba neumática o endoscópica intraoperatoria al concluir el desmantelamiento, dejando una microperforación esofágica inadvertida.",
                    "Realizar una tercera funduplicatura en un paciente con obesidad severa o múltiples fallas previas en lugar de considerar conversión a BGYR.",
                    "Pasar por alto la vigilancia de carcinoma epidermoide esofágico ante una disfagia nueva o recurrente en un paciente con acalasia de >10–15 años.",
                ],
                "perlas": [
                    "La herniación intratorácica y la envoltura deslizada (slipped Nissen) son las causas mecánicas más frecuentes de falla tardía tras cirugía antirreflujo.",
                    "Desmantelar una funduplicatura siempre exige identificar ambos nervios vagos: la vagotomía accidental provoca gastroparesia y diarrea debilitantes.",
                    "En fallas múltiples de Nissen, hernia masiva recurrente o IMC >=35 kg/m², la conversión a bypass gástrico en Y de Roux supera a rehacer una tercera funduplicatura.",
                    "En acalasia recurrente tras Heller con esófago recto y sin envoltura apretada, el POEM posterior contralateral evita la fibrosis abdominal previa.",
                    "Todo Nissen con disfagia severa inmediata obliga a sospechar acalasia no diagnosticada previamente mediante manometría de alta resolución.",
                    "El megaesófago terminal sigmoideo (>6 cm) con aspiración recurrente o falla múltiple a miotomía tiene su rescate definitivo en la esofagectomía.",
                ],
            },
            "guion": {
                "entrada": "Cerramos este primer bloque de Cirugía General R3 con un reto técnico de alto calibre: las reoperaciones por falla de cirugía antirreflujo y acalasia persistente. Estudiaremos por qué fallan las válvulas, qué estudios son innegociables antes de entrar a sala, cómo desmantelar protegiendo ambos vagos y cuándo optar por BGYR, POEM contralateral o esofagectomía.",
                "puentes": [
                    "Identifiquemos primero los patrones clásicos de falla: herniación intratorácica, envoltura deslizada, rotación, disrupción y la trampa de la acalasia mal diagnosticada.",
                    "Revisemos la batería diagnóstica completa —esofagograma, endoscopía, tomografía, manometría y pHmetría con impedancia— sin la cual nunca se entra a reoperar.",
                    "Entremos al paso más delicado en quirófano: cómo disecar desde planos vírgenes, preservar ambos nervios vagos y verificar integridad esofágica antes de reconstruir.",
                    "Comparemos ahora cuándo conviene rehacer una funduplicatura parcial frente a convertir a un bypass gástrico en Y de Roux más durable.",
                    "Analicemos la acalasia persistente o recurrente tras Heller y el papel brillante del POEM posterior contralateral frente al re-Heller laparoscópico.",
                    "Terminemos con el megaesófago terminal sigmoideo, el riesgo latente de carcinoma epidermoide y las indicaciones definitivas de esofagectomía de salvamento.",
                ],
                "cierre": "En la reoperación hiatal no gana el cirujano más rápido sino el más metódico: confirma la causa antes de cortar, diseca desde territorio virgen protegiendo ambos vagos, comprueba ausencia de fugas y adapta el rescate a la anatomía, el peso y la motilidad real del paciente.",
            },
            "tarjetas": [
                card("En cirugía antirreflujo de revisión, ¿en qué consiste exactamente un 'slipped Nissen' (envoltura deslizada)?", "La válvula queda situada sobre el cuerpo gástrico (o el estómago se hernia a través de ella), dejando una bolsa gástrica proximal supravalvular que genera reflujo y disfagia simultáneos."),
                card("¿Qué error diagnóstico previo puede ocasionar disfagia grave inmediata tras una funduplicatura de Nissen técnicamente bien ejecutada?", "Omitir la manometría de alta resolución y operar una acalasia u obstrucción del tracto de salida esofagogástrico como si fuera ERGE simple."),
                card("¿Qué cinco estudios conforman la evaluación estándar antes de reoperar una funduplicatura fallida?", "Esofagograma baritado, endoscopía alta con retrovisión, tomografía contrastada, manometría de alta resolución y pHmetría con impedancia de 24 horas."),
                card("¿Desde qué zona anatómica conviene iniciar la disección al reoperar un hiato con adherencias densas tras Nissen?", "Desde planos anatómicos vírgenes o predecibles (pilar derecho, pars flaccida o cara visceral hepática), evitando atacar directamente la cara anterior fibrótica de la envoltura."),
                card("¿Qué consecuencias clínicas graves provoca la lesión inadvertida de ambos nervios vagos durante una reoperación hiatal?", "Gastroparesia debilitante, retención alimentaria, distensión gástrica crónica y diarrea secretora intratable por vagotomía bilateral."),
                card("¿Qué maniobra intraoperatoria se realiza al finalizar el desmantelamiento de una funduplicatura previa para detectar lesiones ocultas?", "Endoscopía transoperatoria con insuflación o prueba neumática bajo agua para descartar microperforaciones esofágicas o gástricas y repararlas de inmediato."),
                card("¿Cuándo es preferible convertir una funduplicatura fallida a bypass gástrico en Y de Roux (BGYR) en lugar de rehacer otra funduplicatura?", "Ante obesidad asociada (IMC >=35 kg/m² o 30–34.9 con enfermedad metabólica), múltiples fallas previas de funduplicatura, hernia masiva recurrente o gastroparesia coexistente."),
                card("¿Cuál es la causa técnica más común de falla temprana tras una miotomía de Heller laparoscópica en acalasia?", "Una miotomía distal incompleta (extensión insuficiente menor de 2–3 cm sobre la vertiente gástrica) o una funduplicatura antirreflujo demasiado apretada o herniada."),
                card("¿Por qué el POEM posterior contralateral es atractivo en acalasia recurrente tras miotomía de Heller anterior previa?", "Porque permite crear una nueva miotomía endoscópica en un plano muscular sano y virgen, evitando por completo la fibrosis y adherencias de la cirugía abdominal previa."),
                card("¿Qué información adicional aporta EndoFLIP durante la evaluación o tratamiento de acalasia persistente?", "Mide objetivamente la distensibilidad y diámetro de la unión esofagogástrica en tiempo real para confirmar liberación adecuada o estenosis residual."),
                card("¿Qué hallazgos anatómicos definen al megaesófago o acalasia terminal (end-stage) candidata a esofagectomía de salvamento?", "Dilatación esofágica grave (>6 cm) con tortuosidad sigmoidea ('en calcetín'), estasis masiva refractaria a miotomías previas, broncoaspiración repetida o sospecha de neoplasia."),
                card("¿Qué riesgo oncológico a largo plazo obliga a realizar endoscopía con biopsias dirigidas ante nueva disfagia en un paciente con acalasia crónica?", "Mayor riesgo de carcinoma epidermoide esofágico secundario a estasis alimentaria e inflamación crónica de la mucosa durante más de 10–15 años."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 52 años refiere pirosis intensa y disfagia dos años después de una funduplicatura de Nissen laparoscópica. La endoscopía en retroversión y el esofagograma revelan una bolsa gástrica proximal situada por encima de la envoltura con pliegues íntegros debajo de ella. ¿Cuál es el patrón de falla?",
                    [
                        ("Envoltura deslizada (slipped Nissen) con configuración en dos compartimentos", True, "Exacto: el desplazamiento del fondo sobre el cuerpo gástrico deja una bolsa ácida proximal generando reflujo y obstrucción simultáneos."),
                        ("Disrupción completa de la funduplicatura sin bolsa residual", False, "La disrupción se caracteriza por desaparición total o parcial de los pliegues en retroversión."),
                        ("Síndrome de gas-bloat fisiológico normal sin defecto anatómico", False, "El esofagograma demuestra claramente alteración estructural grave, no aerofagia aislada."),
                        ("Divertículo faringoesofágico de Zenker", False, "El Zenker se ubica en el triángulo de Killian cervical, no sobre el cardias."),
                    ],
                ),
                preg(
                    2,
                    "Un hombre de 49 años se sometió hace seis meses a un Nissen por 'reflujo atípico con disfagia' sin manometría previa. Desde el día posterior presenta disfagia total a sólidos, regurgitación no digerida y pérdida de 9 kg. ¿Qué estudio es prioritario para descubrir el error original?",
                    [
                        ("Ecografía hepatobiliar en ayuno", False, "No evalúa motilidad esofágica ni la válvula cardiaca."),
                        ("Manometría de alta resolución (MAR) complementada con esofagograma y endoscopía para descartar acalasia mal diagnosticada", True, "Correcto: operar una acalasia como si fuera ERGE simple explica la disfagia catastrófica inmediata."),
                        ("Colonoscopía con biopsias escalonadas de colon derecho", False, "Sin relación con el cuadro obstructivo esofágico."),
                        ("Solo repetir inhibidores de bomba de protones a triple dosis", False, "Nunca corrige una obstrucción mecánica ni un trastorno motor hipertensivo."),
                    ],
                ),
                preg(
                    3,
                    "Durante la reoperación laparoscópica de un Nissen herniado con fibrosis mediastinal severa, ¿qué estrategia anatómica reduce significativamente las perforaciones esofágicas y lesiones vagales?",
                    [
                        ("Seccionar en bloque todos los tejidos fibrosos anteriores con energía monopolar alta", False, "Conlleva riesgo altísimo de quemadura esofágica y vagotomía bilateral."),
                        ("Montar un segundo Nissen por encima de la envoltura deslizada sin desmantelarla", False, "Crea doble válvula obstructiva con falla asegurada y disfagia intratable."),
                        ("Iniciar la disección en planos vírgenes (pilar derecho/pars flaccida), identificar ambos vagos, desmantelar por completo y confirmar integridad con endoscopía o prueba neumática", True, "Exacto: respetar la anatomía no cicatricial, proteger los vagos y probar el cierre esofágico definen la seguridad hiatal."),
                        ("Aplicar malla sintética de polipropileno directamente circunferencial sobre la muscular esofágica", False, "Provoca alto riesgo de erosión hacia la luz esofágica y disfagia severa."),
                    ],
                ),
                preg(
                    4,
                    "Un paciente de 58 años con IMC de 38 kg/m² y diabetes tipo 2 acude con segunda recurrencia sintomática de hernia hiatal y reflujo confirmado por pH-impedancia tras dos funduplicaturas de Nissen previas. ¿Cuál es la intervención reconstructiva más durable?",
                    [
                        ("Tercera funduplicatura de Nissen apretada sin reparar el hiato", False, "Un tercer intento tiene tasa de falla >40 % y sin cruroplastia fracasa rápidamente."),
                        ("Cricofaringomiotomía cervical unilateral", False, "Solo se emplea en patología cricofaríngea o divertículo de Zenker."),
                        ("Gastrostomía percutánea permanente como único tratamiento", False, "No controla la hernia ni el reflujo patológico."),
                        ("Desmantelamiento con preservación vagal, reparación hiatal y conversión a bypass gástrico en Y de Roux", True, "Exacto: en obesidad severa y fallas repetidas, el BGYR ofrece control antirreflujo superior y beneficio metabólico concomitante."),
                    ],
                ),
                preg(
                    5,
                    "Un paciente sometido hace dos años a una tercera reoperación hiatal refiere saciedad temprana extrema, vómitos tardíos de comida sin digerir horas después de comer y diarrea líquida crónica desde la cirugía; la endoscopía descarta obstrucción pilórica mecánica. ¿Qué lesión intraoperatoria explica mejor el cuadro?",
                    [
                        ("Lesión bilateral de ambos nervios vagos (vagotomía accidental)", True, "Correcto: produce gastroparesia severa y diarrea posvagotomía, una complicación clásica en reoperaciones hiatales complejas."),
                        ("Lesión del nervio laríngeo recurrente izquierdo", False, "Produce disfonía y aspiración, no gastroparesia con diarrea."),
                        ("Fístula gastrogástrica entre fundus y duodeno", False, "No es el mecanismo tras una funduplicatura ni produce el cuadro posvagotomía."),
                        ("Lesión del conducto torácico a nivel T4", False, "Causa quilotórax pleural, no retención alimentaria gástrica."),
                    ],
                ),
                preg(
                    6,
                    "Un hombre de 41 años operado hace cuatro años con miotomía de Heller anterior y Dor presenta recurrencia de disfagia (Eckardt 6). El esofagograma cronometrado muestra esófago recto de 4.5 cm sin hernia ni funduplicatura apretada. ¿Qué opción terapéutica destaca por evitar la fibrosis abdominal previa?",
                    [
                        ("Esofagectomía total inmediata en primera línea de rescate", False, "Desproporcionado en un esófago recto y levemente dilatado sin criterios de etapa terminal."),
                        ("POEM (miotomía endoscópica peroral) posterior contralateral", True, "Exacto: el abordaje posterior endoscópico evita el plano anterior cicatrizado del Heller previo con alta tasa de alivio."),
                        ("Funduplicatura de Nissen 360° completa adicional", False, "Aumentaría drásticamente la resistencia al vaciamiento agravando la disfagia."),
                        ("Erradicación empírica de Helicobacter pylori", False, "No tiene efecto sobre la presión residual del esfínter esofágico inferior."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 63 años con acalasia diagnosticada hace 18 años y dos miotomías previas ingresa con pérdida de 14 kg y neumonía aspirativa por tercera ocasión este año. La TC y el esofagograma muestran esófago tortuoso sigmoideo de 8 cm con retención masiva de residuos. ¿Cuál es el procedimiento definitivo más apropiado?",
                    [
                        ("Tercera dilatación neumática suave de 20 mm", False, "Incapaz de vaciar un megaesófago sigmoideo terminal que ya perdió eje gravitatorio."),
                        ("Colocar prótesis metálica autoexpandible permanente benigna", False, "Alto riesgo de migración, perforación y empeoramiento erosivo en acalasia terminal."),
                        ("Esofagectomía de salvamento con reconstrucción (previas biopsias para descartar carcinoma escamoso oculto)", True, "Correcto: en megaesófago sigmoideo >6 cm con aspiración recurrente y falla múltiple, la esofagectomía elimina el saco atónico y el riesgo oncológico."),
                        ("Únicamente inhibidores de bomba de protones a doble dosis", False, "No corrige la estasis alimentaria ni la broncoaspiración."),
                    ],
                ),
                preg(
                    8,
                    "¿En qué situación tras un Heller laparoscópico fallido sigue siendo preferible una reoperación laparoscópica o robótica (re-Heller) en lugar de un POEM contralateral?",
                    [
                        ("En pacientes con esófago recto y ausencia de hernia o envoltura apretada", False, "Ese escenario favorece claramente al POEM contralateral."),
                        ("En pacientes con acalasia espástica tipo III que requieren miotomía torácica larga", False, "El POEM es superior para miotomías proximales largas en tipo III."),
                        ("En cualquier paciente menor de 30 años independientemente del hallazgo anatómico", False, "La edad no contraindica el POEM si la anatomía no tiene defecto hiatal mecánico."),
                        ("Cuando coexiste una funduplicatura herniada, deslizada o apretada que comprime la unión esofagogástrica y debe desmantelarse quirúrgicamente", True, "Exacto: el POEM no puede reducir una hernia ni desmantelar una válvula quirúrgica obstructiva; ahí la reoperación abdominal es obligatoria."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Dos reoperaciones hiatales: falla de Nissen y acalasia persistente",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a un paciente de 56 años con IMC de 37 kg/m² que consulta por segunda recurrencia de reflujo ácido severo y disfagia tras dos funduplicaturas de Nissen previas. Te pide que 'lo operes rápido esta misma semana' sin repetir estudios. ¿Qué haces?",
                        "opciones": [
                            {"t": "Explicar que no se reopera un hiato sin estudio completo: esofagograma, endoscopía con retrovisión, TC, manometría de alta resolución y pHmetría con impedancia", "ok": True, "ir": "n2", "fb": "Disciplina quirúrgica ejemplar: definir el patrón exacto de falla y la motilidad esofágica es obligatorio antes de cualquier revisión."},
                            {"t": "Programar una tercera funduplicatura de Nissen mañana mismo sin nuevos estudios", "ok": False, "ir": "n1", "fb": "Error de alto riesgo: operar a ciegas dispara lesiones vagales, perforaciones y fallas repetidas."},
                            {"t": "Indicar erradicación empírica de H. pylori y dar de alta sin seguimiento", "ok": False, "ir": "n1", "fb": "No resuelve la falla estructural de una funduplicatura recurrente."},
                        ],
                    },
                    "n2": {
                        "texto": "Los estudios confirman herniación parcial de la válvula, reflujo ácido objetivo con índice elevado, ausencia de acalasia y obesidad grado II (IMC 37). ¿Qué plan quirúrgico ofrece mayor durabilidad?",
                        "opciones": [
                            {"t": "Montar un tercer Nissen sobre la válvula previa sin tocar los pilares", "ok": False, "ir": "n2", "fb": "Técnicamente inaceptable y condenado a recurrencia precoz."},
                            {"t": "Desmantelamiento cuidadoso desde planos vírgenes con preservación de ambos vagos, prueba neumática/endoscópica de integridad, cruroplastia y conversión a BGYR", "ok": True, "ir": "n3", "fb": "Excelente criterio R3: resuelves definitivamente el reflujo en un paciente obeso multifallido protegiendo vagos y pared esofágica."},
                            {"t": "Realizar una esofagectomía total de entrada", "ok": False, "ir": "n2", "fb": "Excesivo e injustificado sin acalasia terminal, neoplasia ni destrucción esofágica."},
                        ],
                    },
                    "n3": {
                        "texto": "El mismo mes valoras a otro paciente con acalasia operado hace tres años de Heller + Dor; vuelve con Eckardt de 7. El esofagograma muestra esófago recto de 4 cm y la endoscopía descarta hernia o válvula apretada. ¿Qué opción eliges?",
                        "opciones": [
                            {"t": "Agregar un Nissen 360° apretado", "ok": False, "ir": "n3", "fb": "Agravaría catastróficamente la obstrucción funcional."},
                            {"t": "Esofagectomía total inmediata en esófago recto de 4 cm", "ok": False, "ir": "n3", "fb": "Desproporcionado antes de agotar un rescate miotómico conservador."},
                            {"t": "POEM posterior contralateral (o re-Heller en plano lateral virgen si no hubiera experiencia endoscópica), con vigilancia ulterior de reflujo", "ok": True, "ir": "fin", "fb": "Decisión de precisión R3: evitas la fibrosis abdominal previa y restableces el vaciamiento esofágico con mínima morbilidad."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 1 de Cirugía General R3 completado con excelencia. Dominaste la oncoquirurgia de tracto digestivo superior, la bariátrica de revisión y el rescate técnico de las reoperaciones hiatales y de acalasia.",
                    },
                },
            },
            "guias": [
                {"nombre": "SAGES — Guidelines for the Surgical Treatment of Gastroesophageal Reflux (GERD)", "anio": 2021, "url": "https://doi.org/10.1007/s00464-021-08625-5"},
                {"nombre": "Multi-Society Consensus Conference and Guideline on GERD", "anio": 2023, "url": "https://doi.org/10.1007/s00464-022-09773-2"},
                {"nombre": "SAGES — Guidelines for the Surgical Treatment of Hiatal Hernias", "anio": 2024, "url": "https://doi.org/10.1007/s00464-024-11092-3"},
                {"nombre": "SAGES — Guidelines for Peroral Endoscopic Myotomy (POEM) in Achalasia", "anio": 2021, "url": "https://doi.org/10.1007/s00464-020-08282-0"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(1, build_lessons(), anio="R3")
