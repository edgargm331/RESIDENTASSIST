"""Genera TyO R2 Bloque 1 completo (Trauma Complejo de Miembro Superior):
5 temas amplios (>=1,800 palabras c/u), 12 tarjetas, 8 preguntas R2, casos quirúrgicos,
láminas NB3 + diagramas clínicos SVG resaltables paso a paso y guiones didácticos v4.
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r2_helpers import card, fig_png, fig_svg, preg, save_r2_block, write_clinical_svg


def build_r2_b1() -> list[dict]:
    # Diagramas clínicos SVG dedicados (resaltables por fila en las videoclases)
    write_clinical_svg(
        "r2-sup-hombro-algoritmo",
        "Decisión quirúrgica en húmero proximal complejo (R2)",
        "Integra edad fisiológica, criterios de Hertel, calidad ósea y calcar medial",
        [
            ("Osteosíntesis", "Placa bloqueada + soporte de calcar", "Pacientes jóvenes/activos, 2–3 partes o 4 partes en valgo impactado; restaurar columna medial sin varo."),
            ("Hemiartroplastia", "Consolidación crítica de tuberosidades", "Adulto de mediana edad no reconstructible con manguito intacto; exige fijación anatómica de troquíter."),
            ("Prótesis reversa", "Independiente del manguito en mayor", "Mayores >65–70 años con 3–4 partes, head-split o hueso osteoporótico; resultados predecibles vía deltoides."),
            ("Criterios Hertel", "Predictores de isquemia cefálica", "Extensión metafisaria <8 mm, bisagra medial rota >2 mm y trazo en cuello anatómico."),
        ],
        "Nota docente: evitar siempre el colapso en varo y la perforación intraarticular de tornillos.",
    )
    write_clinical_svg(
        "r2-sup-escapula-criterios",
        "Indicaciones quirúrgicas en fracturas de escápula",
        "La mayoría son conservadoras; opera cuando fallan la glena, el ángulo GPA o el SSSC",
        [
            ("Intraarticular", "Escalón glenoideo >4–5 mm o inestabilidad", "Fracturas de Ideberg con subluxación humeral o afectación >20–25 % del borde anterior/posterior."),
            ("Cuello glenoideo", "Ángulo glenopolar (GPA) <20°–22°", "Normal 30°–45°; angulación >40° o desplazamiento medial >20 mm alteran la palanca del manguito."),
            ("Doble lesión SSSC", "Hombro flotante desplazado", "Fractura desplazada de clavícula + cuello escapular; fijar clavícula suele alinear indirectamente la glena."),
            ("Abordaje Judet", "Intervalo infraespinoso–redondo menor", "Proteger el nervio supraescapular en la escotadura espinoglenoidea y el nervio axilar en el espacio cuadrangular."),
        ],
        "En toda fractura de escápula descarta lesiones torácicas mayores (neumotórax, contusión pulmonar, aorta).",
    )
    write_clinical_svg(
        "r2-sup-codo-columnas",
        "Fijación en doble columna del húmero distal (O'Driscoll)",
        "Principios de estabilidad absoluta para permitir flexoextensión precoz",
        [
            ("Osteotomía olécranon", "Exposición máxima de AO 13C3", "Chevron de vértice distal; preservar tendón/tríceps o usar ventana paratricipital en trazos extraarticulares."),
            ("Doble placa 180°", "Placas paralelas medial y lateral", "Superan en rigidez torsional y de fatiga a placas perpendiculares 90°-90° en hueso osteoporótico distal."),
            ("Interdigitación", "Tornillos largos cruzando la tróclea", "Cada tornillo distal agarra el fragmento opuesto formando un arco rígido supracondíleo."),
            ("Nervio cubital", "Identificación sistemática al inicio", "Descompresión in situ o transposición anterior subcutánea si existe irritación sobre la placa medial."),
        ],
        "En mayores >70 años con conminución articular extrema no reconstructible, valorar artroplastia total de codo.",
    )
    write_clinical_svg(
        "r2-sup-perilunar-mayfield",
        "Estadios de inestabilidad perilunar de Mayfield",
        "Progresión progresiva alrededor del semilunar tras hiperextensión y desviación cubital",
        [
            ("Estadio I", "Disociación escafolunar", "Ruptura del ligamento escafolunar; signo de Terry-Thomas (>3 mm) y ángulo escafolunar >60° (DISI)."),
            ("Estadio II", "Luxación lunocapitada", "El hueso grande se luxa hacia dorsal sobre el semilunar; interrupción de los arcos I y II de Gilula."),
            ("Estadio III", "Disrupción lunopiramidal", "Lesión del complejo lunopiramidal o fractura del piramidal (luxación perilunar completa)."),
            ("Estadio IV", "Luxación palmar del semilunar", "Signo de la 'taza derramada' en la lateral y 'pedazo de pastel' en la AP; compresión aguda del mediano."),
        ],
        "Urgencia quirúrgica: reducción cerrada inmediata + fijación interna y reparación ligamentaria temprana.",
    )
    write_clinical_svg(
        "r2-sup-nervios-sunderland",
        "Lesiones nerviosas periféricas (Seddon y Sunderland)",
        "Base anatómica para decidir observación, neurorrafia primaria o injerto nervioso",
        [
            ("Neuropraxia (I)", "Desmielinización focal sin degeneración", "Axón y envolturas íntegros; recuperación completa espontánea en semanas a 3 meses."),
            ("Axonotmesis (II–IV)", "Degeneración walleriana distal", "Grado II (endoneuro intacto) recupera a ~1 mm/día; grados III–IV presentan fibrosis variable y recuperación incompleta."),
            ("Neurotmesis (V)", "Transección completa del tronco nervioso", "Sin recuperación espontánea; exige reparación quirúrgica sin tensión (epineural o fascicular) o injerto autólogo."),
            ("Regla de reparación", "Cero tensión en la sutura", "Si hay brecha que exige tensión, interponer injerto de nervio sural o conducto nervioso en defectos cortos."),
        ],
        "El signo de Tinel progresivo distal (~1 mm/día) orienta regeneración axonal; la EMG se solicita a las 3–4 semanas.",
    )
    write_clinical_svg(
        "r2-sup-reimplante-colgajos",
        "Criterios de reimplante y cobertura de punta digital",
        "Decisión rápida en urgencias según isquemia, nivel anatómico y tipo de amputación",
        [
            ("Indicaciones fuertes", "Pulgar, dedos múltiples, niños y muñeca", "También dedo único distal a la inserción del FDS (zona I) por excelente pronóstico funcional."),
            ("Tiempo de isquemia", "Dedo: 12 h caliente / 24 h fría", "Nivel proximal con músculo (antebrazo/brazo): máximo 6 h caliente / 12 h fría; conservar en gasa húmeda sobre hielo."),
            ("Colgajos punta", "Atasoy V-Y, Kutler y Moberg", "Atasoy en oblicua dorsal/transversa; Moberg de avance palmar en pulgar (<1.5–2 cm); cross-finger en oblicua palmar."),
            ("Contraindicaciones", "Aplastamiento multinivel y lesión vital", "La vida siempre precede a la extremidad; evitar reimplante en dedo único zona II en adulto trabajador manual."),
        ],
        "Jamás colocar el segmento amputado en contacto directo con hielo ni sumergido en agua o alcohol.",
    )

    # =========================================================================
    # TEMA R2-1.1: Fracturas complejas de húmero proximal y escápula
    # =========================================================================
    t1 = {
        "esquema": 1,
        "slug": "r2-sup-humero-escapula",
        "titulo": "Fracturas complejas de húmero proximal y escápula",
        "anio": "R2",
        "bloque": 1,
        "numero": 1,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Hertel R et al. Predictors of humeral head ischemia after intracapsular fracture of the proximal humerus (JSES)", "anio": 2004, "url": "https://pubmed.ncbi.nlm.nih.gov/15220884/"},
            {"nombre": "AO Surgery Reference — Proximal Humerus & Scapula", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/proximal-humerus"},
        ],
        "ilustracion": "En húmero proximal complejo la decisión entre placa bloqueada, hemiartroplastia y prótesis reversa depende del calcar medial, los criterios de Hertel y la edad fisiológica; en escápula mandan la glena, el ángulo glenopolar y el complejo suspensorio.",
        "preguntaInicial": "Un paciente de 72 años llega con fractura en cuatro partes del húmero proximal y cabeza hendida (head-split) en hueso osteoporótico: ¿por qué la prótesis reversa ofrece un resultado mucho más predecible que una placa o una hemiartroplastia?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Cuando pasas a R2, las fracturas del hombro dejan de ser solo 'cuello quirúrgico en cabestrillo' para convertirse en reconstrucciones de tres y cuatro partes, luxofracturas con riesgo de osteonecrosis y fracturas de escápula de alta energía. Aquí se unen la planificación en tomografía 3D, la restauración mecánica del calcar medial y la selección racional entre osteosíntesis y artroplastia.",
            "secciones": [
                {
                    "titulo": "Predicción de isquemia cefálica (Hertel) y patrón impactado en valgo",
                    "rotulos": ["Los tres predictores mayores de Hertel", "Por qué el patrón impactado en valgo tiene mejor pronóstico", "Planificación obligatoria con TC 3D"],
                    "puntos": [
                        "En fracturas complejas de húmero proximal, determinar si la cabeza humeral conservará vitalidad vascular guía la elección quirúrgica. Hertel identificó tres criterios radiográficos con valor predictivo positivo cercano a noventa y siete por ciento cuando coexisten: una extensión metafisaria posteromedial adherida a la cabeza menor de ocho milímetros, la disrupción de la bisagra perióstica medial mayor de dos milímetros y un trazo que compromete el cuello anatómico.",
                        "No todas las fracturas en cuatro partes son iguales: el subtipo impactado en valgo (donde la cabeza se encaja en valgo sobre la metáfisis manteniendo intacta la bisagra perióstica medial y los vasos posteromediales) presenta tasas de osteonecrosis mucho menores (veinte a treinta por ciento) que las cuatro partes desplazadas en varo o luxofracturas, y suele ser ideal para preservación con reducción suave y placa bloqueada en pacientes jóvenes.",
                        "La tomografía computarizada con reconstrucción tridimensional eliminando la escápula es obligatoria en toda fractura compleja: cuantifica el desplazamiento posterior del troquíter, identifica trazos ocultos de cabeza hendida (head-split) y demuestra la conminución del calcar medial antes de entrar a sala.",
                    ],
                    "figura": fig_png("sup-nb3-humero-neer", "Anatomía de los cuatro segmentos de Neer y las fuerzas del manguito rotador que desplazan troquíter, troquín y diáfisis en las fracturas complejas."),
                },
                {
                    "titulo": "Osteosíntesis con placa bloqueada: soporte de calcar y prevención de falla",
                    "rotulos": ["El calcar medial como pilar anticolapso", "Suturas de descarga del manguito e injerto peroneo", "Cómo evitar la perforación intraarticular de tornillos"],
                    "puntos": [
                        "El motivo número uno de fracaso mecánico en placas bloqueadas de húmero proximal (tasa de complicaciones hasta veinte a treinta por ciento) es fijar la cabeza en varo residual sin soporte en la columna medial. El objetivo técnico clave consiste en restaurar un ángulo cervicodiafisario anatómico cercano a ciento treinta y cinco grados y colocar tornillos inferomediales largos en el calcar denso subcondral, a menos de cinco milímetros de la cortical inferior del cuello.",
                        "En hueso osteoporótico con conminución medial severa, tres gestos multiplican la resistencia al colapso: pasar suturas no absorbibles gruesas a través de las inserciones tendinosas del supraespinoso, infraespinoso y subescapular anudándolas a los orificios de la placa (neutralizando el tirón del manguito), rellenar defectos metafisarios con aloinjerto estructural de peroné intramedular que apunta la columna medial, y posicionar la placa cinco a ocho milímetros distal al borde superior del troquíter y lateral a la corredera bicipital para evitar pinzamiento subacromial.",
                        "Para evitar la temida perforación articular de tornillos (cut-out), utiliza siempre la técnica de palpación con medidor romo ('woodpecker technique') sin atravesar la cortical subcondral con la broca, elige tornillos tres a cinco milímetros más cortos que el borde articular y confirma en fluoroscopia rotando el brazo completamente en rotación interna y externa máximas.",
                    ],
                    "figura": fig_png("r2-sup-nb3-hombro-placa", "Reconstrucción quirúrgica compleja del húmero proximal comparando prótesis de hombro frente a placa anatómica bloqueada con tornillos de soporte inferomedial en el calcar."),
                    "ejercicio": {
                        "pregunta": "Al fijar una fractura en 3 partes del húmero proximal con placa bloqueada, colocas la placa demasiado proximal al ras del troquíter y dejas la cabeza en 115° de varo sin tornillos inferomediales. ¿Qué dos complicaciones estás precipitando?",
                        "respuesta": "Pinzamiento subacromial mecánico por la placa alta y colapso secundario en varo con perforación intraarticular (cut-out) de los tornillos cefálicos por falta de soporte en el calcar medial.",
                    },
                },
                {
                    "titulo": "Hemiartroplastia frente a prótesis reversa de hombro en fracturas complejas",
                    "rotulos": ["Por qué la hemiartroplastia depende totalmente del troquíter", "Ventaja biomecánica de la prótesis reversa en mayores", "Importancia de reconstruir las tuberosidades aun en reversa"],
                    "puntos": [
                        "Cuando una fractura en tres o cuatro partes, luxofractura o cabeza hendida no es reconstructible de forma fiable (o existe alto riesgo de necrosis avascular en paciente mayor), la artroplastia reemplaza la cabeza fracturada. Durante décadas se utilizó la hemiartroplastia, pero su resultado funcional depende críticamente de restaurar la altura exacta del vástago (aproximadamente cinco punto cinco centímetros por encima del borde superior del tendón del pectoral mayor) y lograr que el troquíter consolide en posición anatómica; si el troquíter se reabsorbe o migra, el paciente queda con seudoparálisis.",
                        "Por ello, en adultos mayores de sesenta y cinco a setenta años, la artroplastia reversa de hombro se ha convertido en el estándar de oro: al medializar y descender el centro de rotación articular, aumenta el brazo de palanca del músculo deltoides y permite una elevación activa predecible incluso cuando el manguito rotador es deficiente o el hueso es osteoporótico.",
                        "Incluso al implantar una prótesis reversa, la evidencia moderna demuestra que reinsertar y consolidar las tuberosidades alrededor del vástago mejora de forma significativa la rotación externa activa, la estabilidad protésica y la satisfacción del paciente.",
                    ],
                    "figura": fig_svg("r2-sup-hombro-algoritmo", "Algoritmo de decisión quirúrgica en fracturas complejas de húmero proximal integrando placa bloqueada, hemiartroplastia, prótesis reversa y criterios de Hertel."),
                },
                {
                    "titulo": "Fracturas de escápula: trauma torácico asociado y criterios quirúrgicos",
                    "rotulos": ["Marcador de alta energía (80–90 % lesiones asociadas)", "Ángulo glenopolar, escalón glenoideo y medialización", "Complejo suspensorio superior del hombro (SSSC)"],
                    "puntos": [
                        "La escápula está protegida por una gruesa envoltura muscular y rara vez se fractura salvo en impactos de altísima energía (accidentes en moto, atropellamientos, caídas de altura). Entre ochenta y noventa por ciento de los pacientes tienen lesiones asociadas potencialmente letales —fracturas costales múltiples, neumotórax, hemotórax, contusión pulmonar, lesión de plexo braquial o trauma aórtico— que siempre tienen prioridad sobre la escápula.",
                        "Más de ochenta y cinco por ciento de las fracturas del cuerpo escapular consolidan bien con cabestrillo y movilización precoz gracias a su rica irrigación muscular. Las indicaciones quirúrgicas aceptadas se concentran en cuatro escenarios cuantitativos: fractura intraarticular de la glena (clasificación de Ideberg) con escalón mayor de cuatro a cinco milímetros o inestabilidad glenohumeral; desplazamiento medial del borde lateral mayor de veinte milímetros; angulación del cuello o cuerpo mayor de cuarenta a cuarenta y cinco grados; y un ángulo glenopolar (GPA, ángulo entre la línea de los polos superior-inferior de la glena y la línea del polo superior al ángulo inferior escapular, normal treinta a cuarenta y cinco grados) menor de veinte a veintidós grados.",
                        "El cuarto escenario quirúrgico es la doble interrupción desplazada del Complejo Suspensorio Superior del Hombro (hombro flotante: fractura desplazada de clavícula + cuello escapular). Con frecuencia, fijar primero anatómicamente la clavícula con placa reduce indirectamente el cuello glenoideo; si persiste desplazamiento inaceptable del cuello o GPA menor de veinte grados, se fija también la escápula por vía posterior.",
                    ],
                    "figura": fig_png("r2-sup-nb3-escapula", "Vista anatómica posterior de la escápula mostrando fracturas de cuello glenoideo y cuerpo en íntima relación con el trayecto del nervio supraescapular en las escotaduras supraescapular y espinoglenoidea."),
                },
                {
                    "titulo": "Abordaje posterior de Judet modificado y nervios en peligro",
                    "rotulos": ["Intervalo internervioso infraespinoso–redondo menor", "Protección del nervio supraescapular y del nervio axilar", "Rehabilitación postoperatoria temprana"],
                    "puntos": [
                        "El abordaje clásico para el cuello glenoideo posterior y el borde lateral escapular es el abordaje de Judet modificado (o ventana de Brodsky sin desinsertar por completo el infraespinoso): utiliza el plano internervioso entre el músculo infraespinoso (inervado por el nervio supraescapular) y el redondo menor (inervado por el nervio axilar).",
                        "Dos nervios corren peligro directo durante la disección posterior: el nervio supraescapular, que rodea el borde lateral de la espina escapular a través de la escotadura espinoglenoidea a menos de dos centímetros del reborde glenoideo posterior (una retracción excesiva medial del infraespinoso lo lesiona); y el nervio axilar junto a la arteria circunfleja humeral posterior saliendo por el espacio cuadrangular justo por debajo del redondo menor.",
                        "Tras la fijación estable de columna lateral y borde medial con placas de reconstrucción de 2.7 o 3.5 mm, la movilización pasiva asistida inicia en las primeras dos semanas y la elevación activa hacia la cuarta a sexta semana, vigilando especialmente la recuperación de rotación externa.",
                    ],
                    "figura": fig_svg("r2-sup-escapula-criterios", "Resumen de umbrales quirúrgicos en escápula (Ideberg, ángulo glenopolar, hombro flotante) y referencias de seguridad del abordaje de Judet."),
                    "ejercicio": {
                        "pregunta": "Durante un abordaje posterior de Judet modificado para fijar una fractura del cuello glenoideo, ¿qué plano internervioso utilizas y qué dos nervios debes proteger?",
                        "respuesta": "El plano entre infraespinoso (nervio supraescapular) y redondo menor (nervio axilar), protegiendo el nervio supraescapular en la escotadura espinoglenoidea y el nervio axilar en el espacio cuadrangular inferior.",
                    },
                },
            ],
            "perlas": [
                "En húmero proximal complejo, la TC 3D sin escápula es obligatoria y los 3 criterios de Hertel (<8 mm metafisario, bisagra rota >2 mm, cuello anatómico) predicen necrosis avascular.",
                "En placa bloqueada de húmero proximal restaura el ángulo en 135°, apoya el calcar medial con tornillos inferomediales y usa suturas de descarga en las tuberosidades.",
                "En mayores de 65–70 años con 3–4 partes no reconstructibles, la prótesis reversa ofrece resultados más predecibles que la hemiartroplastia.",
                "Toda fractura de escápula exige descartar trauma torácico mayor; opera ante escalón glenoideo >4–5 mm, GPA <20–22°, medialización >20 mm o hombro flotante desplazado.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuáles son los 3 predictores principales de Hertel para isquemia de la cabeza humeral?", "Extensión metafisaria medial <8 mm, disrupción de la bisagra perióstica medial >2 mm y fractura del cuello anatómico."),
            card(2, "¿Por qué el patrón en 4 partes impactado en valgo tiene menor tasa de osteonecrosis?", "Porque suele preservar intacta la bisagra perióstica posteromedial y sus vasos retinaculares."),
            card(3, "¿Cuál es la causa técnica más común de falla mecánica y cut-out en placas bloqueadas de húmero proximal?", "Dejar la cabeza humeral en varo residual sin soporte óseo ni tornillos inferomediales en el calcar."),
            card(4, "¿Qué distancia distal al troquíter debe colocarse una placa de húmero proximal para evitar pinzamiento subacromial?", "Aproximadamente 5 a 8 mm distal al borde superior del troquíter y lateral a la corredera bicipital."),
            card(5, "¿Qué referencia anatómica ayuda a restaurar la altura correcta del vástago en una hemiartroplastia de hombro?", "Aproximadamente 5.5 cm proximal al borde superior de la inserción del tendón del pectoral mayor."),
            card(6, "¿Por qué la prótesis reversa supera a la hemiartroplastia en adultos mayores con fractura en 4 partes?", "Medializa y desciende el centro de rotación, permitiendo elevación activa mediante el deltoides incluso si el manguito es deficiente."),
            card(7, "¿Qué porcentaje de pacientes con fractura de escápula presenta lesiones torácicas o sistémicas asociadas?", "Entre 80 % y 90 % por tratarse de traumas de altísima energía."),
            card(8, "¿Cuál es el valor normal del ángulo glenopolar (GPA) y el umbral quirúrgico en escápula?", "Normal 30°–45°; un GPA menor de 20°–22° constituye indicación quirúrgica relativa."),
            card(9, "¿Qué escalón intraarticular de la glena (Ideberg) suele indicar reducción abierta y fijación interna?", "Escalón mayor de 4–5 mm o inestabilidad/subluxación de la cabeza humeral."),
            card(10, "¿Qué intervalo internervioso emplea el abordaje posterior de Judet modificado para escápula?", "Entre el músculo infraespinoso (nervio supraescapular) y el redondo menor (nervio axilar)."),
            card(11, "¿Dónde corre peligro el nervio supraescapular durante la fijación posterior de la glena?", "Al rodear el borde lateral de la espina escapular en la escotadura espinoglenoidea (<2 cm medial al reborde glenoideo)."),
            card(12, "¿Qué es el Complejo Suspensorio Superior del Hombro (SSSC)?", "Anillo óseo-ligamentario formado por glena, coracoides, ligamentos CC, clavícula distal, articulación AC y acromion; su doble disrupción desplazada es inestable."),
        ],
        "preguntas": [
            preg(1, "Un paciente de 74 años, activo en su domicilio, sufre fractura conminuta en 4 partes de húmero proximal con trazo en cuello anatómico y cabeza hendida (head-split) en hueso osteoporótico. ¿Qué opción quirúrgica ofrece los resultados funcionales más predecibles?", [
                ("Artroplastia reversa de hombro con reinserción de tuberosidades", True, "En mayores con 4 partes no reconstructibles y head-split, la prótesis reversa evita necrosis/cut-out y no depende de la integridad perfecta del manguito."),
                ("Fijación con placa bloqueada estándar sin injerto", False, "Altísima tasa de necrosis avascular, colapso y cut-out en cabeza hendida osteoporótica del anciano."),
                ("Clavo intramedular sin fijar las tuberosidades", False, "No reconstruye una cabeza hendida."),
                ("Yeso colgante durante ocho semanas", False, "Produce rigidez extrema y seudoartrosis dolorosa."),
            ]),
            preg(2, "Según los criterios de Hertel, ¿cuál combinación de hallazgos predice con mayor fuerza isquemia de la cabeza humeral?", [
                ("Extensión metafisaria medial <8 mm, bisagra medial rota >2 mm y trazo en cuello anatómico", True, "La tríada combinada tiene un valor predictivo positivo cercano a 97 % para isquemia cefálica."),
                ("Fractura aislada no desplazada del cuello quirúrgico", False, "Riesgo muy bajo de isquemia."),
                ("Extensión metafisaria medial de 25 mm con bisagra intacta", False, "Es un predictor favorable de vascularización conservada."),
                ("Fractura en 4 partes impactada en valgo con bisagra medial íntegra", False, "Conserva mejor riego posteromedial."),
            ]),
            preg(3, "Al fijar con placa bloqueada una fractura en 3 partes del húmero proximal en un varón de 48 años con conminución medial, ¿qué maniobra técnica reduce más eficazmente el riesgo de colapso en varo?", [
                ("Restaurar el ángulo cervicodiafisario anatómico, colocar tornillos inferomediales en el calcar y considerar aloinjerto de peroné intramedular más suturas de manguito", True, "El soporte de la columna medial y la neutralización de fuerzas del manguito son determinantes clave de estabilidad."),
                ("Colocar la placa al ras superior del troquíter y omitir tornillos inferiores", False, "Causa pinzamiento subacromial y colapso en varo."),
                ("Perforar deliberadamente la cortical articular con la broca para mayor agarre", False, "Provoca perforación intraarticular y destrucción glenoidea."),
                ("No reparar las tuberosidades para ahorrar tiempo", False, "Las fuerzas del manguito desplazan secundariamente los fragmentos."),
            ]),
            preg(4, "Un motociclista de 30 años sufre fractura del cuello de la escápula con ángulo glenopolar de 16°, desplazamiento medial de 25 mm y fractura desplazada de clavícula ipsilateral (hombro flotante). ¿Cuál es el manejo indicado?", [
                ("Descartar primero lesiones torácicas/vasculares bajo ATLS y luego realizar fijación quirúrgica (iniciando por clavícula y fijando escápula si persiste GPA <20°)", True, "Combina doble disrupción del SSSC con GPA <20° y medialización >20 mm, criterios claros de cirugía tras estabilización sistémica."),
                ("Cabestrillo simple sin estudiar el tórax", False, "Hasta 90 % de fracturas escapulares asocian trauma torácico grave y el hombro flotante desplazado requiere cirugía."),
                ("Artroplastia reversa inmediata", False, "No es un problema de cabeza humeral en un joven de 30 años."),
                ("Resección del cuerpo escapular", False, "Improcedente."),
            ]),
            preg(5, "Durante un abordaje posterior de Judet modificado a la escápula, una retracción medial enérgica del músculo infraespinoso lesiona un nervio que rodea la base de la espina escapular. ¿Qué nervio se afectó?", [
                ("Nervio supraescapular en la escotadura espinoglenoidea", True, "El nervio supraescapular pasa a menos de 2 cm medial al reborde glenoideo posterior inervando al infraespinoso."),
                ("Nervio musculocutáneo", False, "Discurre anterior en la coracoides."),
                ("Nervio radial en el surco espiral", False, "Se ubica en la diáfisis humeral."),
                ("Nervio torácico largo", False, "Inerva el serrato anterior en la pared torácica lateral."),
            ]),
            preg(6, "¿Por qué incluso al colocar una prótesis reversa de hombro por fractura compleja sigue siendo muy importante reparar las tuberosidades?", [
                ("Mejora significativamente la rotación externa activa y la estabilidad protésica", True, "El deltoides aporta elevación, pero el infraespinoso/redondo menor en el troquíter restauran la rotación externa y estabilizan el implante."),
                ("Porque sin tuberosidades el deltoides no puede elevar el brazo", False, "La reversa sí eleva mediante el deltoides, pero pierde rotación externa sin troquíter."),
                ("Para evitar tener que usar componente glenoideo", False, "El componente glenoideo siempre es parte de la prótesis reversa."),
                ("No tiene ningún efecto funcional", False, "Estudios clínicos demuestran mejores escalas y rotación externa al consolidar tuberosidades."),
            ]),
            preg(7, "En una fractura intraarticular de la cavidad glenoidea (Ideberg), ¿qué hallazgo en la TC indica con mayor claridad la necesidad de osteosíntesis?", [
                ("Escalón articular de 6 mm con subluxación anterior persistente de la cabeza humeral", True, "Supera el umbral de 4–5 mm y compromete la estabilidad glenohumeral."),
                ("Fisura no desplazada de 1 mm sin subluxación", False, "Consolida excelentemente de forma conservadora."),
                ("Fractura aislada no desplazada del cuerpo escapular inferior", False, "Más de 85 % de las fracturas del cuerpo son conservadoras."),
                ("Dolor leve con rango articular conservado", False, "No es indicación quirúrgica por sí solo."),
            ]),
            preg(8, "Al realizar una hemiartroplastia de hombro por fractura de 4 partes en un adulto de 56 años, ¿qué error técnico causa con mayor frecuencia fracaso funcional grave?", [
                ("Colocar el vástago demasiado bajo o en retroversión excesiva causando migración/reabsorción del troquíter", True, "La restauración exacta de altura (~5.5 cm sobre el pectoral mayor), retroversión (~20–30°) y consolidación del troquíter definen el éxito de la hemiartroplastia."),
                ("Usar suturas no absorbibles para fijar las tuberosidades al vástago y la diáfisis", False, "Es la técnica correcta."),
                ("Iniciar ejercicios pendulares pasivos supervisados tras confirmar estabilidad", False, "Previene rigidez sin sobrecargar el troquíter."),
                ("Pedir tomografía preoperatoria", False, "Es una buena práctica obligatoria."),
            ]),
        ],
        "caso": {
            "titulo": "Trauma de alta energía con escápula y hombro flotante",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Ingresa un motociclista de 34 años con dolor intenso en hombro derecho y deformidad clavicular. La radiografía muestra fractura desplazada de clavícula y fractura del cuello escapular con ángulo glenopolar de 17°. ¿Cuál es tu prioridad antes de planificar la cirugía ortopédica?",
                    "opciones": [
                        {"t": "Completar protocolo ATLS y descartar neumotórax, contusión pulmonar, fracturas costales y lesión neurovascular subclavia/plexo", "fb": "Hasta 90 % de las fracturas de escápula asocian lesiones torácicas o vasculares potencialmente mortales.", "ir": "n1", "ok": True},
                        {"t": "Llevarlo de inmediato a fijar la escápula sin tomografía de tórax", "fb": "Nunca priorices una fractura escapular sobre el descarte de trauma torácico mayor.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "El tórax y el estado neurovascular están estabilizados. La TC 3D confirma hombro flotante desplazado con GPA de 17°. ¿Cuál es la secuencia quirúrgica más racional?",
                    "opciones": [
                        {"t": "Fijar primero anatómicamente la clavícula y reevaluar el GPA bajo fluoroscopia; si persiste <20° o desplazamiento grave, fijar la escápula por abordaje de Judet modificado", "fb": "Estabilizar primero la clavícula a menudo alinea indirectamente la glena y evita cirugías innecesarias; si persiste inestabilidad, se aborda por vía posterior protegiendo el nervio supraescapular.", "ir": "fin", "ok": True},
                        {"t": "Dejar en cabestrillo sin operar porque las escápulas nunca se operan", "fb": "El hombro flotante desplazado con GPA <20° provoca discinesia severa, dolor y debilidad crónica.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Integrar ATLS, medición objetiva del GPA y reconstrucción secuencial del complejo suspensorio define el manejo de nivel R2.",
                },
            },
        },
        "guion": {
            "entrada": "Bienvenido al bloque de trauma complejo de miembro superior de R2. Hoy subimos el nivel en el hombro: dejaremos atrás las fracturas simples para dominar las decisiones quirúrgicas en húmero proximal en tres y cuatro partes, el soporte del calcar, la prótesis reversa y las fracturas complejas de escápula.",
            "puentes": [
                "Empecemos midiendo el riesgo biológico de la cabeza humeral con los criterios de Hertel y el papel de la tomografía tridimensional.",
                "Entremos al quirófano para ver cómo una placa bloqueada triunfa o fracasa según el soporte del calcar medial.",
                "Comparemos ahora cuándo elegir hemiartroplastia y por qué la prótesis reversa domina en el adulto mayor.",
                "Pasemos a la escápula para recordar sus lesiones torácicas asociadas y sus cuatro umbrales quirúrgicos exactos.",
                "Cerremos repasando el abordaje posterior de Judet modificado y los dos nervios que nunca debes perder de vista.",
            ],
            "cierre": "Recuerda las claves de R2 en hombro complejo: pide TC 3D, apoya siempre el calcar medial en placas bloqueadas, elige prótesis reversa en mayores no reconstructibles y en escápula descarta trauma torácico y mide siempre el ángulo glenopolar.",
        },
    }

    # =========================================================================
    # TEMA R2-1.2: Húmero distal y tríada terrible del codo
    # =========================================================================
    t2 = {
        "esquema": 1,
        "slug": "r2-sup-humero-distal-triada",
        "titulo": "Fracturas de húmero distal y tríada terrible del codo",
        "anio": "R2",
        "bloque": 1,
        "numero": 2,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "O'Driscoll SW. Optimizing stability in distal humeral fracture fixation (JSES)", "anio": 2005, "url": "https://pubmed.ncbi.nlm.nih.gov/15726080/"},
            {"nombre": "Pugh DM et al. Standard surgical protocol to treat elbow dislocations with radial head and coronoid fractures (JBJS)", "anio": 2004, "url": "https://pubmed.ncbi.nlm.nih.gov/15173283/"},
        ],
        "ilustracion": "El húmero distal funciona como un triángulo rígido de dos columnas y un carrete articular: exige reconstrucción anatómica en doble placa con estabilidad absoluta; la tríada terrible se domina reparando de profundo a superficial sin resecar jamás la cabeza radial.",
        "preguntaInicial": "Un paciente de 45 años sufre fractura bicondílea conminuta del húmero distal (AO 13C3): ¿qué abordaje te da la mejor visión articular y por qué las placas paralelas a 180° superan a las perpendiculares en hueso frágil?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "El codo es una de las articulaciones más exigentes e implacables de toda la traumatología: una incongruencia mínima genera artrosis rápida y tres semanas de inmovilización rígida producen rigidez severa. Como R2 debes dominar tanto la arquitectura de doble columna del húmero distal como el protocolo escalonado de la tríada terrible.",
            "secciones": [
                {
                    "titulo": "Arquitectura en triángulo del húmero distal y clasificación AO/OTA 13",
                    "rotulos": ["Columna medial, columna lateral y puente troclear", "Clasificación AO 13A, 13B y 13C", "Fracturas de cizallamiento coronal (capitelum/tróclea)"],
                    "puntos": [
                        "El húmero distal se comporta mecánicamente como un triángulo formado por dos columnas divergentes (medial y lateral) unidas en su base por el carrete articular (tróclea y capitelum), con un bloque articular inclinado hacia anterior unos treinta grados respecto al eje diafisario. Si falla cualquiera de los tres lados del triángulo, la estabilidad del codo colapsa.",
                        "La clasificación AO/OTA ordena el húmero distal en tipo 13A (extraarticular supracondílea o apofisaria), tipo 13B (articular parcial unicondílea o de cizallamiento coronal) y tipo 13C (articular completa con separación de ambas columnas y de la superficie articular respecto a la diáfisis: C1 simple, C2 conminución metafisaria y C3 conminución articular compleja).",
                        "Un patrón sutil que exige tomografía preoperatoria es la fractura de cizallamiento coronal del capitelum y la tróclea (clasificación de Bryan-Morrey / Dubberley): en la radiografía lateral produce el 'signo del doble arco' característico y requiere fijación con tornillos sin cabeza hundidos bajo el cartílago por vía lateral extendida.",
                    ],
                    "figura": fig_png("r2-sup-nb3-humero-distal", "Fractura articular completa bicondílea del húmero distal (AO 13C) reconstruida con placas bloqueadas anatómicas paralelas en doble columna tras osteotomía en chevron del olécranon."),
                },
                {
                    "titulo": "Abordajes posteriores y principios de O'Driscoll de doble placa",
                    "rotulos": ["Osteotomía de olécranon en chevron frente a abordajes preservadores del tríceps", "Placas paralelas 180° frente a ortogonales 90°-90°", "Las ocho reglas mecánicas de O'Driscoll y manejo del nervio cubital"],
                    "puntos": [
                        "En fracturas extraarticulares (13A) o articulares simples (13C1), los abordajes que preservan el mecanismo extensor —como la ventana paratricipital de Alonso-Llames o el levantamiento de Bryan-Morrey— evitan una osteotomía adicional. Sin embargo, en fracturas articulares complejas conminutas (13C3), la osteotomía del olécranon en chevron con vértice distal (realizada en la 'zona desnuda' no articular de la escotadura sigmoidea) proporciona la máxima exposición directa de la tróclea.",
                        "El principio quirúrgico consiste en reconstruir primero el bloque articular (reducción anatómica sin estrechar la tróclea si hay pérdida ósea central, usando injerto si es necesario) y luego fijarlo rígidamente a ambas columnas. Los ensayos biomecánicos demuestran que las placas paralelas a ciento ochenta grados (una estrictamente medial y otra lateral) con tornillos largos interdigitados que cruzan hacia el cóndilo opuesto ofrecen mayor rigidez a la flexión y resistencia a la fatiga que la configuración ortogonal a noventa grados, especialmente en hueso osteoporótico.",
                        "Al inicio de TODO abordaje posterior del húmero distal identifica, libera y protege el nervio cubital con un asa vascular; al final de la cirugía valora si queda libre de roce sobre la placa medial o si requiere transposición anterior subcutánea. En adultos mayores de setenta años con fractura 13C3 sumamente conminuta e irreconstructible en hueso osteoporótico y baja demanda (límite de carga de dos a cinco kilogramos), la artroplastia total de codo ofrece recuperación más rápida y menos reoperaciones que una fijación precaria.",
                    ],
                    "figura": fig_svg("r2-sup-codo-columnas", "Principios de exposición, fijación paralela a 180°, interdigitación de tornillos y protección del nervio cubital en húmero distal."),
                    "ejercicio": {
                        "pregunta": "Al reconstruir una fractura conminuta de la tróclea (13C3) con pérdida de un fragmento central, ¿por qué nunca debes comprimir a toda fuerza ambos cóndilos con un tornillo de tracción?",
                        "respuesta": "Porque sobrecomprimir un defecto central estrecha el ancho anatómico de la tróclea, genera incongruencia con la escotadura cubital y conduce a bloqueo y artrosis rápida; se debe usar un tornillo de posición manteniendo el ancho troclear.",
                    },
                },
                {
                    "titulo": "Tríada terrible del codo: anatomía de estabilizadores y clasificación de Regan-Morrey",
                    "rotulos": ["Estabilizadores primarios y secundarios del codo", "Clasificación de coronoides (Regan-Morrey y O'Driscoll)", "Mecanismo de lesión en círculo de Horii"],
                    "puntos": [
                        "La estabilidad del codo descansa sobre tres estabilizadores primarios —la articulación cubitohumeral (en especial la apófisis coronoides), el fascículo anterior del ligamento colateral medial (LCM) y el complejo ligamentario colateral lateral (en particular el ligamento colateral cubital lateral o LUCL)— y estabilizadores secundarios encabezados por la cabeza radial y la cápsula anterior.",
                        "En la tríada terrible (luxación posterior del codo + fractura de cabeza radial + fractura de coronoides), la falla progresa habitualmente de lateral a medial siguiendo el círculo de Horii: primero se avulsiona el LUCL del epicóndilo lateral, luego la cápsula anterior y la coronoides, y finalmente puede desgarrarse el LCM medial. Las fracturas de coronoides se clasifican según Regan-Morrey (tipo uno punta, tipo dos hasta cincuenta por ciento y tipo tres más de cincuenta por ciento) o según O'Driscoll (punta, faceta anteromedial y base).",
                        "Recuerda una trampa de nivel R2: una fractura de la faceta anteromedial de la coronoides (mecanismo en varo posteromedial rotatorio) suele presentarse SIN fractura de cabeza radial pero con desgarro del LUCL y conduce a artrosis rápida en meses si no se fija con placa de soporte anteromedial.",
                    ],
                    "figura": fig_png("r2-sup-nb3-triada-codo", "Anatomía lateral de la tríada terrible del codo mostrando la interacción entre la cabeza radial protésica, la apófisis coronoides y la reinserción del ligamento colateral lateral en el epicóndilo."),
                },
                {
                    "titulo": "Protocolo quirúrgico paso a paso de Pugh-McKee en tríada terrible",
                    "rotulos": ["Acceso lateral de profundo a superficial", "Coronoides y prótesis de cabeza radial sin sobrellenado", "Reinserción del LUCL y prueba de estabilidad a 30°"],
                    "puntos": [
                        "El protocolo estandarizado de Pugh y McKee transformó el pronóstico de la tríada terrible trabajando ordenadamente de lo más profundo a lo más superficial a través de un abordaje lateral (Kocher o Kaplan) aprovechando la ventana que deja la cabeza radial fracturada.",
                        "Paso uno: fijar la coronoides (con sutura en lazo transóseo sobre la cápsula anterior para fragmentos pequeños de la punta, o tornillos/placa medial para fragmentos grandes de la base). Paso dos: reconstruir la cabeza radial con minitornillos si tiene tres o menos fragmentos estables, o sustituirla por una prótesis metálica de cabeza radial si es conminuta (sin 'sobrellenar' la articulación: el borde proximal de la prótesis debe alinearse exactamente con el borde lateral de la escotadura sigmoidea menor del cúbito). Jamás se realiza resección aislada de la cabeza radial en una tríada terrible.",
                        "Paso tres: reinsertar firmemente el complejo ligamentario colateral lateral (LUCL) en el punto isométrico del epicóndilo lateral mediante anclas de sutura o túneles transóseos. Paso cuatro: comprobar la estabilidad bajo fluoroscopia extendiendo suavemente el codo en pronación hasta treinta grados: si la articulación cubitohumeral permanece concéntrica, se cierra; si persiste subluxación posterior, se repara el ligamento colateral medial por vía medial y, en última instancia, se añade un fijador externo articulado o estabilizador interno.",
                    ],
                    "figura": fig_svg("r2-sup-codo-columnas", "Integración de estabilidad ósea y ligamentaria en el codo complejo para habilitar la rehabilitación temprana sin reluxación."),
                },
                {
                    "titulo": "Complicaciones mayores del codo complejo y rehabilitación protegida",
                    "rotulos": ["Neuropatía cubital y falta de unión de la osteotomía", "Rigidez postraumática y férulas dinámicas", "Protocolo de movilidad temprana en pronación/neutro"],
                    "puntos": [
                        "Las cuatro complicaciones principales tras cirugía de húmero distal o tríada terrible son: rigidez articular (contractura capsular), neuropatía cubital (hasta diez a quince por ciento), seudoartrosis o intolerancia del material de la osteotomía de olécranon y osificación heterotópica.",
                        "Para derrotar la rigidez sin comprometer la estabilidad, una vez confirmada una fijación rígida en húmero distal o una tríada concéntrica hasta treinta grados, se inicia movilización activa asistida suave en los primeros cinco a siete días (en tríada terrible evitando la abducción en varo del hombro, que somete a estrés gravitacional en varo al LUCL recién reparado, y manteniendo el antebrazo en pronación o neutro si el LCM está intacto).",
                        "Si persiste rigidez limitante tras varios meses con fractura consolidada, las ortesis progresivas estáticas y, de ser necesario, la artrólisis artroscópica o abierta permiten recuperar el arco funcional de Morrey (treinta a ciento treinta grados).",
                    ],
                },
            ],
            "perlas": [
                "En húmero distal AO 13C3, la osteotomía en chevron del olécranon ofrece la mejor exposición y las placas paralelas a 180° con tornillos largos interdigitados maximizan la rigidez.",
                "Identifica y protege el nervio cubital al inicio de TODO abordaje posterior del codo.",
                "Protocolo de tríada terrible de profundo a superficial: 1) coronoides/cápsula, 2) fijar o reemplazar cabeza radial (NUNCA resecar), 3) reinsertar LUCL, 4) probar estabilidad a 30°.",
                "Al implantar prótesis de cabeza radial evita el sobrellenado (overstuffing): alinéala con el borde proximal de la escotadura sigmoidea menor.",
            ],
        },
        "tarjetas": [
            card(1, "¿Qué tres elementos forman el triángulo mecánico estable del húmero distal?", "Columna medial, columna lateral y el carrete articular (tróclea y capitelum)."),
            card(2, "¿Qué fractura produce el 'signo del doble arco' en la radiografía lateral de codo?", "La fractura por cizallamiento coronal del capitelum y parte lateral de la tróclea (Bryan-Morrey / Dubberley)."),
            card(3, "¿Qué abordaje ofrece la máxima visualización articular en fracturas AO 13C3 del húmero distal?", "Abordaje posterior con osteotomía en chevron del olécranon de vértice distal."),
            card(4, "¿Qué configuración de doble placa ofrece mayor rigidez biomecánica según O'Driscoll en húmero distal?", "Placas paralelas a 180° (medial y lateral) con tornillos largos interdigitados cruzando el bloque distal."),
            card(5, "¿Cuándo se considera la artroplastia total de codo primaria en una fractura de húmero distal?", "En adultos mayores (>70 años) de baja demanda con fractura 13C3 sumamente conminuta e irreconstructible en hueso osteoporótico."),
            card(6, "¿Cuáles son los tres componentes de la tríada terrible del codo?", "Luxación posterior de codo + fractura de cabeza radial + fractura de apófisis coronoides."),
            card(7, "¿En qué orden progresa habitualmente la lesión ligamentaria del codo (círculo de Horii)?", "De lateral a medial: LUCL lateral → cápsula anterior/coronoides → ligamento colateral medial."),
            card(8, "¿Cuál es la secuencia quirúrgica paso a paso de Pugh-McKee en tríada terrible?", "1) Coronoides/cápsula, 2) fijación o prótesis de cabeza radial, 3) reinserción del LUCL, 4) prueba de estabilidad (y LCM/fijador solo si aún se subluxa)."),
            card(9, "¿Por qué está estrictamente contraindicada la resección aislada de la cabeza radial en tríada terrible?", "Porque la cabeza radial es estabilizador crítico en valgo y posterior; resecarla deja reluxación recurrente e inestabilidad grave."),
            card(10, "¿Qué referencia anatómica evita el sobrellenado (overstuffing) al colocar una prótesis de cabeza radial?", "Alinear el borde proximal de la prótesis exactamente con el borde proximal de la escotadura sigmoidea menor del cúbito."),
            card(11, "¿Qué fractura especial de coronoides ocurre por mecanismo en varo posteromedial rotatorio?", "Fractura de la faceta anteromedial de la coronoides (O'Driscoll) + ruptura de LUCL, sin fractura de cabeza radial."),
            card(12, "¿Qué postura del hombro debe evitarse en la rehabilitación temprana de una tríada terrible?", "La abducción en varo del hombro (bajar el brazo abierto al costado), que estresa por gravedad el ligamento colateral lateral reparado."),
        ],
        "preguntas": [
            preg(1, "Un hombre de 50 años sufre fractura articular compleja bicondílea del húmero distal (AO 13C3). ¿Qué abordaje y montaje maximizan la exposición y la estabilidad para movilización precoz?", [
                ("Osteotomía en chevron del olécranon con placas paralelas a 180° (medial y lateral) y tornillos largos interdigitados", True, "Combina la exposición articular más completa con el montaje biomecánicamente más rígido según O'Driscoll."),
                ("Abordaje medial aislado con una sola placa lateral", False, "No permite controlar ambas columnas ni reconstruir una tróclea conminuta."),
                ("Yeso braquiopalmar seis semanas sin cirugía", False, "Produce incongruencia articular severa y rigidez incapacitante en un adulto activo."),
                ("Fijación únicamente con dos agujas de Kirschner percutáneas", False, "Totalmente insuficiente en adultos; impide movilidad precoz."),
            ]),
            preg(2, "Una mujer de 78 años, independiente en actividades livianas en casa, sufre fractura AO 13C3 del húmero distal con extrema conminución articular en hueso severamente osteoporótico no reconstructible. ¿Qué opción terapéutica ofrece recuperación más rápida y confiable?", [
                ("Artroplastia total de codo (con restricción permanente de carga pesada)", True, "Ensayos aleatorizados demuestran mejores puntajes funcionales y menos reoperaciones que la osteosíntesis fallida en ancianos con 13C3 irreconstructible."),
                ("Resección de ambos cóndilos humerales", False, "Deja un codo inestable y no funcional."),
                ("Fijador externo estático durante cuatro meses", False, "Provoca anquilosis severa."),
                ("Cabestrillo sin control", False, "Evoluciona a dolor crónico e inestabilidad."),
            ]),
            preg(3, "En una cirugía por tríada terrible del codo con cabeza radial conminuta Mason III, el ayudante sugiere resecar simplemente la cabeza radial para ahorrar tiempo. ¿Por qué rechazas esa propuesta?", [
                ("Porque la cabeza radial es un estabilizador secundario crítico del codo; resecarla sin prótesis en una tríada terrible precipita reluxación recurrente", True, "Cuando no puede fijarse anatómicamente, la cabeza radial debe reemplazarse con prótesis metálica."),
                ("Porque el radio distal perdería inmediatamente su irrigación", False, "El problema inmediato es la inestabilidad en valgo y posterior del codo (y migración proximal si hay lesión de membrana interósea)."),
                ("Porque la resección está prohibida únicamente en niños mayores de 15 años", False, "Está contraindicada en toda tríada terrible e inestabilidad ligamentaria."),
                ("Porque la prótesis impide reparar el ligamento colateral lateral", False, "Al contrario, restaura la tensión lateral y facilita la reparación del LUCL."),
            ]),
            preg(4, "Al implantar una prótesis metálica de cabeza radial en una tríada terrible, notas en fluoroscopia que el espacio cubitohumeral lateral está ensanchado y la prótesis sobrepasa 4 mm la escotadura sigmoidea menor. ¿Qué complicación técnica has detectado?", [
                ("Sobrellenado (overstuffing) de la articulación radiocapitelar; debes reducir el grosor del cuello/cabeza protésica para evitar erosión del capitelum y rigidez", True, "El borde proximal de la prótesis debe quedar al ras de la escotadura sigmoidea menor del cúbito."),
                ("Subllenado excesivo; debes colocar una cabeza más alta", False, "El ensanchamiento asimétrico cubitohumeral indica altura excesiva, no insuficiente."),
                ("Hallazgo normal deseable en toda prótesis", False, "El overstuffing destruye el cartílago del capitelum rápidamente."),
                ("Luxación del nervio cubital", False, "No guarda relación."),
            ]),
            preg(5, "Tras fijar la coronoides, implantar una prótesis de cabeza radial y reinsertar el ligamento colateral lateral en una tríada terrible, pruebas la estabilidad y el codo se subluxa posteriormente al llegar a 45° de extensión. ¿Cuál es el siguiente paso del protocolo?", [
                ("Abordar y reparar el ligamento colateral medial (y valorar fijador externo articulado si persiste inestabilidad)", True, "Es el cuarto escalón del protocolo de Pugh-McKee cuando la reparación ósea + lateral no logra estabilidad hasta 30°."),
                ("Cerrar la piel e inmovilizar el codo a 120° durante ocho semanas", False, "Una inestabilidad residual no resuelta genera subluxación crónica y rigidez."),
                ("Retirar la prótesis de cabeza radial", False, "Empeoraría gravemente la inestabilidad."),
                ("Resecar la coronoides", False, "Destruiría el tope anterior cubitohumeral."),
            ]),
            preg(6, "En una radiografía lateral de codo tras una caída sobre la mano extendida observas el 'signo del doble arco' anterior al húmero distal. ¿Qué fractura sospechas?", [
                ("Fractura por cizallamiento coronal del capitelum y parte de la tróclea", True, "Representa el hueso subcondral desplazado del capitelum y la cresta lateral troclear; requiere TC y fijación con tornillos sin cabeza."),
                ("Fractura transversa del olécranon", False, "Se observa posterior al codo."),
                ("Luxación de Monteggia", False, "Se identifica por pérdida de la línea radiocapitelar."),
                ("Fractura aislada del epicóndilo medial", False, "No genera el signo del doble arco anterior."),
            ]),
            preg(7, "Un paciente sufre mecanismo en varo posteromedial rotatorio del codo; la TC muestra fractura de la faceta anteromedial de la coronoides con cabeza radial intacta y avulsión del LUCL. ¿Por qué es tan importante fijarla?", [
                ("Porque sin soporte anteromedial la articulación cubitohumeral sufre subluxación en varo y artrosis postraumática rápida en meses", True, "Requiere reducción abierta y placa de sostén anteromedial más reparación del LUCL."),
                ("Porque siempre se asocia a rotura de la arteria braquial", False, "Su amenaza clásica es la inestabilidad en varo posteromedial y artrosis acelerada."),
                ("Porque suele consolidar con yeso sin secuelas", False, "El manejo conservador en facetas desplazadas lleva a incongruencia crónica."),
                ("Porque requiere prótesis de cabeza radial", False, "La cabeza radial suele estar intacta en este patrón."),
            ]),
            preg(8, "¿Qué gesto obligatorio protege al nervio cubital al iniciar cualquier abordaje posterior del húmero distal?", [
                ("Identificarlo, descomprimirlo cuidadosamente en el túnel cubital y protegerlo durante todo el procedimiento, valorando transposición si roza la placa medial", True, "Previene la neuropatía cubital postoperatoria, una de las complicaciones más frecuentes."),
                ("No disecarlo nunca para no verlo", False, "No identificarlo eleva el riesgo de sección o atrapamiento bajo la placa medial."),
                ("Seccionarlo y repararlo al final", False, "Absolutamente contraindicado."),
                ("Aplicar torniquete por tres horas continuas", False, "El límite seguro del torniquete es 120 minutos."),
            ]),
        ],
        "caso": {
            "titulo": "Tríada terrible en adulto activo tras caída de bicicleta",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un arquitecto de 38 años llega tras caer de su bicicleta con luxación posterior del codo, fractura conminuta de la cabeza radial (4 fragmentos) y fractura de la punta de la coronoides. Tras reducción cerrada en urgencias, el codo se vuelve a subluxar al bajarlo de 60° de flexión. ¿Cuál es el plan definitivo?",
                    "opciones": [
                        {"t": "Solicitar TC de codo y programar cirugía bajo protocolo de Pugh-McKee (coronoides/cápsula, prótesis de cabeza radial y reinserción del LUCL)", "fb": "La tríada terrible inestable exige reconstrucción escalonada de profundo a superficial para permitir movilidad temprana.", "ir": "n1", "ok": True},
                        {"t": "Mantener férula a 110° durante seis semanas para que cicatrice solo", "fb": "La inestabilidad persistente y la inmovilización prolongada garantizan reluxación y rigidez grave.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "En quirófano fijas la cápsula anterior/coronoides con lazo transóseo, colocas prótesis de cabeza radial al ras de la escotadura sigmoidea menor y reinsertas el LUCL. Bajo fluoroscopia el codo permanece concéntrico hasta 20° de extensión. ¿Qué haces a continuación?",
                    "opciones": [
                        {"t": "Cerrar la herida sin abordar el lado medial e iniciar rehabilitación activa protegida en la primera semana evitando estrés en varo", "fb": "Con estabilidad concéntrica hasta 30° de extensión no es necesario abrir el lado medial ni colocar fijador externo.", "ir": "fin", "ok": True},
                        {"t": "Abrir de todos modos el lado medial y dejar yeso rígido un mes", "fb": "Añade morbilidad innecesaria y dispara la rigidez y la osificación heterotópica.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Seguir metódicamente el protocolo de Pugh-McKee sin resecar la cabeza radial ni sobrellenar la prótesis transforma una lesión 'terrible' en un codo funcional.",
                },
            },
        },
        "guion": {
            "entrada": "El codo complejo separa rápidamente a un residente que memoriza clasificaciones de uno que entiende biomecánica quirúrgica. Hoy vamos a dominar dos retos mayores de R2: la reconstrucción en doble columna del húmero distal y el protocolo paso a paso de la tríada terrible.",
            "puentes": [
                "Empecemos viendo el húmero distal como un triángulo de dos columnas y reconociendo la trampa del cizallamiento coronal.",
                "Entremos a quirófano para dominar la osteotomía en chevron del olécranon y las placas paralelas a ciento ochenta grados de O'Driscoll.",
                "Pasemos a la tríada terrible entendiendo sus estabilizadores primarios y el círculo de lesión de Horii.",
                "Recorramos los cuatro pasos exactos del protocolo de Pugh-McKee trabajando siempre de profundo a superficial.",
                "Cerremos revisando cómo prevenir la neuropatía cubital, la rigidez y el estrés en varo durante la rehabilitación.",
            ],
            "cierre": "Recuerda dos mantras en el codo complejo: en húmero distal reconstruye el ancho troclear y fija en doble columna paralela protegiendo el cubital; en tríada terrible repara coronoides, sustituye la cabeza radial sin sobrellenar, reinserta el LUCL y prueba estabilidad a treinta grados.",
        },
    }

    # =========================================================================
    # TEMA R2-1.3: Radio distal complejo y carpo (perilunar y seudoartrosis escafoides)
    # =========================================================================
    t3 = {
        "esquema": 1,
        "slug": "r2-sup-radio-carpo-complejo",
        "titulo": "Fracturas complejas de radio distal y carpo",
        "anio": "R2",
        "bloque": 1,
        "numero": 3,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Mayfield JK et al. Carpal dislocations: pathomechanics and progressive perilunar instability (JHS)", "anio": 1980, "url": "https://pubmed.ncbi.nlm.nih.gov/7400560/"},
            {"nombre": "AO Surgery Reference — Distal Radius & Carpal Fractures/Dislocations", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/distal-radius"},
        ],
        "ilustracion": "En radio distal complejo identifica las tres columnas de Rikli y el fragmento marginal lunar volar; en el carpo, no dejes pasar una luxación perilunar (Mayfield I–IV) ni subestimes la deformidad en joroba de la seudoartrosis de escafoides.",
        "preguntaInicial": "Un paciente cae de una altura de tres metros sobre la muñeca y en la radiografía lateral ves el semilunar inclinado hacia palmar como una 'taza derramada' con el hueso grande cabalgando dorsal: ¿cuál es el diagnóstico y por qué es urgencia quirúrgica?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "En R1 dominaste la reducción de Colles y los criterios de Lafontaine; en R2 entras al terreno quirúrgico fino de la muñeca: fracturas intraarticulares multifragmentarias del radio distal, fragmentos marginales del borde lunar volar que se escapan a una placa estándar, luxaciones perilunares que comprimen el mediano y el rescate de la seudoartrosis de escafoides.",
            "secciones": [
                {
                    "titulo": "Teoría de las tres columnas del radio distal y el fragmento lunar volar",
                    "rotulos": ["Columna radial, intermedia (lunar) y cubital", "El fragmento marginal volar lunar: la pesadilla que se escapa", "Fijación específica de fragmentos (fragment-specific)"],
                    "puntos": [
                        "El modelo biomecánico de las tres columnas de Rikli y Regazzoni divide la muñeca en columna radial (estiloides radial y fosa escafoidea), columna intermedia (fosa semilunar y fosa sigmoidea, responsable de transmitir la mayor parte de la carga axial) y columna cubital (cabeza del cúbito y complejo fibrocartílago triangular). Restaurar la columna intermedia es el verdadero eje del éxito quirúrgico.",
                        "La trampa quirúrgica más célebre del radio distal complejo es el fragmento marginal volar de la fosa semilunar (volar ulnar corner o 'teardrop' fragment): es el anclaje de los potentes ligamentos radiocarpianos volares cortos. Si es pequeño y distal a la línea watershed, una placa volar estándar puede dejarlo sin sostener, permitiendo que todo el carpo se subluxe hacia palmar pocos días después de la cirugía.",
                        "Reconocer ese fragmento en cortes sagitales de TC preoperatoria permite planear fijación dedicada: placa volar distal con ganchos específicos (hook plate), tornillos canulados independientes, alambre de contención o abordaje volar extendido con liberación del túnel del carpo.",
                    ],
                    "figura": fig_png("sup-nb3-radio-distal", "Geometría sagital del radio distal destacando la importancia del sostén palmar subcondral de la columna intermedia para impedir subluxación carpiana."),
                },
                {
                    "titulo": "Abordaje de Henry extendido, placa puente dorsal y control fluoroscópico",
                    "rotulos": ["Acceso volar de Henry y liberación del braquiorradial", "Placa puente dorsal (spanning plate) en fracturas devastadas", "Tres vistas fluoroscópicas que evitan complicaciones"],
                    "puntos": [
                        "En el abordaje palmar de Henry modificado (a través del lecho del flexor radial del carpo), liberar la inserción distal del tendón del braquiorradial en la estiloides radial elimina la principal fuerza deformante de acortamiento y desviación radial, facilitando enormemente la reducción anatómica de fracturas conminutas.",
                        "Cuando el radio distal presenta conminución articular extrema metafisaria (AO 23C3) o el paciente politraumatizado necesita apoyar muletas de inmediato, una placa puente dorsal interna (desde la diáfisis radial proximal hasta el segundo o tercer metacarpiano pasando bajo los extensores) mantiene longitud y alineación por ligamentotaxis durante ocho a doce semanas antes de retirarla, con mucha menos infección de clavos que un fijador externo.",
                        "Antes de cerrar cualquier osteosíntesis con placa volar confirma tres vistas fluoroscópicas obligatorias: AP inclinada diez grados, lateral anatómica inclinada veintidós grados (siguiendo la inclinación radial real para confirmar que ningún tornillo penetra la articulación) y vista tangencial dorsal (skyline view) para descartar puntas de tornillos rozando el extensor largo del pulgar.",
                    ],
                    "figura": fig_png("sup-nb3-galeazzi", "Correlación de longitud radial y estabilidad de la articulación radiocubital distal tras fijación compleja del radio."),
                },
                {
                    "titulo": "Luxación perilunar y del semilunar: estadios de Mayfield y manejo urgente",
                    "rotulos": ["Arcos de Gilula y progresión de Mayfield I a IV", "Arco mayor (transescafo-perilunar) frente a arco menor", "Reducción urgente, túnel del carpo y reparación ligamentaria"],
                    "puntos": [
                        "Las lesiones perilunares de alta energía (caída de altura o accidente en moto) se pierden en casi un cuarto de los casos en urgencias si no revisas los tres arcos continuos de Gilula en la AP y el eje colineal radio-semilunar-hueso grande-tercer metacarpiano en la lateral. Mayfield describió su progresión secuencial en cuatro estadios alrededor del semilunar: estadio uno ruptura escafolunar, estadio dos luxación lunocapitada dorsal, estadio tres disrupción lunopiramidal (luxación perilunar completa) y estadio cuatro luxación palmar del semilunar hacia el túnel del carpo ('signo de la taza derramada' en lateral y semilunar triangular en 'pedazo de pastel' en AP).",
                        "Además, diferencia entre lesiones de arco menor (puramente ligamentarias alrededor del semilunar) y lesiones de arco mayor (atraviesan fracturas óseas vecinas, siendo la más común la fractura-luxación transescafoperilunar, presente en más de sesenta por ciento de los casos).",
                        "Todas requieren reducción cerrada urgente bajo sedación profunda en urgencias (maniobra de Tavernier: tracción axial sostenida y presión palmar firme sobre el semilunar mientras se flexiona suavemente la muñeca) para descomprimir el nervio mediano, seguida de cirugía temprana definitiva con fijación anatómica del escafoides, reparación del ligamento escafolunar, fijación temporal con agujas de Kirschner y liberación del túnel del carpo si existen síntomas medianos.",
                    ],
                    "figura": fig_svg("r2-sup-perilunar-mayfield", "Progresión secuencial de la inestabilidad perilunar en cuatro estadios de Mayfield y sus claves radiográficas diagnósticas."),
                    "ejercicio": {
                        "pregunta": "Un motociclista llega con parestesias en pulgar, índice y medio y radiografía lateral que muestra el semilunar volcado hacia palmar ('taza derramada') mientras el hueso grande sigue alineado con el radio. ¿Qué estadio de Mayfield es y cuál es la conducta?",
                        "respuesta": "Es una luxación palmar del semilunar (Mayfield estadio IV) con compresión aguda del nervio mediano. Requiere reducción cerrada urgente bajo sedación seguida de cirugía temprana con liberación del túnel del carpo, reparación ligamentaria y estabilización.",
                    },
                },
                {
                    "titulo": "Seudoartrosis de escafoides, deformidad en joroba y rescate de muñeca SNAC",
                    "rotulos": ["Por qué se colapsa en joroba (humpback) e inestabilidad DISI", "Injerto óseo estructural frente a injerto vascularizado", "Estadios de muñeca SNAC y procedimientos de salvamento"],
                    "puntos": [
                        "Cuando una fractura de cintura de escafoides no consolida, el polo distal se flexiona hacia palmar mientras el polo proximal sigue al semilunar en extensión dorsal, produciendo una deformidad angular volar conocida como 'joroba' (humpback deformity) acompañada de inestabilidad dorsal intercalada del segmento carpiano (DISI, ángulo escafolunar mayor de sesenta grados y radiolunar mayor de quince grados).",
                        "Antes de que aparezca artrosis radiocarpiana significativa, el objetivo es lograr la consolidación y corregir la longitud y el ángulo escafolunar: en cintura con polo proximal viable se realiza abordaje volar, curetaje de tejido fibroso, injerto óseo autólogo en cuña palmar (técnica de Fisk-Fernández o Matti-Russe) y tornillo canulado sin cabeza. Si la RM con contraste o el sangrado punteado intraoperatorio confirman necrosis avascular del polo proximal, se emplea un injerto óseo vascularizado (como el pediculado en la arteria suprarretinacular intercompartimental 1,2 de Zaidemberg o injerto libre del cóndilo femoral medial).",
                        "Una vez instalada la artrosis por muñeca SNAC (estadio uno estiloides radial, estadio dos fosa escafoidea completa, estadio tres articulación mediocarpiana respetando siempre la fosa semilunar), los procedimientos de salvamento preservadores de movimiento incluyen carpectomía de la primera fila (si el cartílago de la cabeza del hueso grande y la fosa semilunar están sanos) o escafoidectomía más artrodesis de cuatro esquinas (semilunar, piramidal, grande y ganchoso).",
                    ],
                    "figura": fig_png("sup-nb3-escafoides", "Anatomía del carpo e irrigación retrógrada del escafoides, base para decidir entre injerto no vascularizado, injerto vascularizado o salvamento en muñeca SNAC."),
                },
            ],
            "perlas": [
                "Busca siempre en cortes sagitales de TC el fragmento marginal lunar volar ('volar ulnar corner'): perderlo provoca subluxación palmar del carpo aunque la placa se vea bonita en la AP.",
                "En radio distal complejo, libera el braquiorradial en el abordaje de Henry y confirma siempre con vista lateral inclinada 22° y vista skyline dorsal.",
                "Signo de la 'taza derramada' en la lateral = luxación del semilunar (Mayfield IV): reducción cerrada urgente + cirugía temprana + descompresión del túnel del carpo.",
                "En seudoartrosis de escafoides con polo proximal necrótico indica injerto vascularizado; en muñeca SNAC avanzada respeta la fosa semilunar (carpectomía primera fila o artrodesis de 4 esquinas).",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuáles son las tres columnas biomecánicas del radio distal según Rikli?", "Columna radial (estiloides/fosa escafoidea), columna intermedia (fosa semilunar/sigmoidea) y columna cubital (cúbito/CFCT)."),
            card(2, "¿Por qué es tan peligroso omitir un fragmento marginal volar de la fosa semilunar?", "Porque ancla los ligamentos radiocarpianos volares; sin sostén específico todo el carpo se subluxa hacia palmar."),
            card(3, "¿Qué tendón se libera en el abordaje de Henry para eliminar la fuerza deformante de acortamiento del radio distal?", "El tendón del braquiorradial en la estiloides radial."),
            card(4, "¿Qué dos vistas fluoroscópicas especiales previenen tornillos intraarticulares y rotura del EPL en placa volar?", "Vista lateral inclinada 22° (articulación radiocarpiana) y vista tangencial dorsal o skyline (tornillos dorsales prominentes)."),
            card(5, "¿Cuándo resulta especialmente útil una placa puente dorsal (spanning plate) en radio distal?", "En fracturas AO 23C3 extremadamente conminutas o politraumatizados que necesitan apoyo temprano en muletas."),
            card(6, "¿Cuál es la progresión de los cuatro estadios de Mayfield en la inestabilidad perilunar?", "I: escafolunar → II: lunocapitada → III: lunopiramidal (perilunar) → IV: luxación palmar del semilunar."),
            card(7, "¿Qué signos radiográficos delatan una luxación palmar del semilunar (Mayfield IV)?", "Forma triangular ('pedazo de pastel') en AP rompiendo los arcos de Gilula y signo de la 'taza derramada' hacia palmar en la lateral."),
            card(8, "¿Cuál es la fractura-luxación perilunar de arco mayor más frecuente?", "La fractura-luxación transescafoperilunar (>60 % de las lesiones perilunares)."),
            card(9, "¿Qué es la deformidad en joroba (humpback) asociada a seudoartrosis de escafoides?", "Flexión palmar del polo distal con extensión dorsal del polo proximal y del semilunar (patrón DISI)."),
            card(10, "¿Cuándo se indica injerto óseo vascularizado (p. ej. 1,2-ICSRA de Zaidemberg) en seudoartrosis de escafoides?", "Cuando existe necrosis avascular del polo proximal o falla previa de un injerto no vascularizado."),
            card(11, "¿Qué articulación permanece respetada incluso en estadios avanzados de muñeca SNAC/SLAC?", "La articulación radiolunar (fosa semilunar), lo que permite realizar artrodesis de cuatro esquinas o carpectomía de primera fila."),
            card(12, "¿Qué requisito de cartílago es indispensable para elegir una carpectomía de primera fila en muñeca SNAC?", "Cartílago íntegro tanto en la fosa semilunar del radio como en la cabeza proximal del hueso grande."),
        ],
        "preguntas": [
            preg(1, "Una semana después de fijar una fractura compleja de radio distal con placa volar estándar, la radiografía lateral muestra que todo el carpo se ha subluxado hacia palmar junto con un pequeño fragmento del borde volar cubital. ¿Qué estructura faltó sostener?", [
                ("El fragmento marginal volar de la fosa semilunar (volar ulnar corner), anclaje de los ligamentos radiocarpianos volares", True, "Al ser muy distal, requiere fijación específica de fragmentos (placa con gancho o tornillos dedicados) y no basta una placa proximal a la watershed line."),
                ("La apófisis estiloides del cúbito únicamente", False, "La estiloides cubital no controla la traslación palmar del semilunar."),
                ("El tendón del extensor propio del índice", False, "No estabiliza el borde palmar."),
                ("El músculo pronador redondo", False, "Se inserta en la diáfisis radial media."),
            ]),
            preg(2, "Durante una osteosíntesis de radio distal con placa volar bloqueada, ¿qué vista fluoroscópica es la más sensible para detectar una punta de tornillo dorsal que podría romper el tendón extensor largo del pulgar?", [
                ("Vista tangencial dorsal (skyline view) con el antebrazo inclinado y muñeca en flexión", True, "Permite ver tangencialmente el piso de los compartimentos extensores y el tubérculo de Lister donde una lateral simple oculta tornillos largos."),
                ("Proyección AP estándar únicamente", False, "No muestra la longitud anteroposterior de las puntas dorsales."),
                ("Proyección de Zanca", False, "Es una vista del hombro."),
                ("Radiografía de codo lateral", False, "No evalúa los tornillos de muñeca."),
            ]),
            preg(3, "Un trabajador cae de cuatro metros sobre la muñeca extendida y llega con adormecimiento agudo en pulgar, índice y medio. La lateral muestra el semilunar volcado hacia palmar ('taza derramada') y el hueso grande desplazado dorsalmente. ¿Cuál es el manejo correcto?", [
                ("Reducción cerrada urgente bajo sedación seguida de cirugía temprana con liberación del túnel del carpo, reparación ligamentaria y fijación", True, "Es una luxación del semilunar Mayfield IV con síndrome del túnel del carpo agudo."),
                ("Colocar férula neutra y citar en consulta externa en tres semanas", False, "Retrasar la reducción produce daño irreversible del mediano y rigidez/artrosis carpiana."),
                ("Artrodesis total de muñeca de urgencia esa noche", False, "Es un procedimiento de salvamento tardío, no agudo."),
                ("Tratar como esguince grave con antiinflamatorios", False, "Error diagnóstico catastrófico."),
            ]),
            preg(4, "En la clasificación de Mayfield, ¿qué diferencia al estadio III del estadio IV?", [
                ("En el estadio III el semilunar sigue articulado con el radio mientras el resto del carpo está luxado dorsalmente (perilunar); en el estadio IV el semilunar se luxa hacia palmar fuera de la fosa semilunar", True, "Es el paso final de la lesión progresiva alrededor del semilunar."),
                ("En el estadio III solo se rompe el ligamento escafolunar", False, "Eso corresponde al estadio I."),
                ("El estadio IV afecta únicamente al quinto metacarpiano", False, "Incorrecto."),
                ("No existe diferencia radiográfica en la proyección lateral", False, "La lateral distingue claramente ambos estadios."),
            ]),
            preg(5, "Un varón de 26 años presenta seudoartrosis sintomática del polo proximal del escafoides de un año de evolución. La RM con gadolinio y el intraoperatorio sin sangrado punteado confirman necrosis avascular del polo proximal sin artrosis radiocarpiana. ¿Cuál es el tratamiento quirúrgico de elección?", [
                ("Injerto óseo vascularizado (p. ej. 1,2-ICSRA o cóndilo femoral medial) más fijación rígida con tornillo sin cabeza", True, "El aporte vascular propio eleva significativamente la tasa de consolidación en polos proximales necróticos frente a injertos convencionales."),
                ("Artrodesis total de muñeca inmediata", False, "Sin artrosis establecida se debe preservar la movilidad rescatando el escafoides."),
                ("Yeso antebraquipalmar por cuatro semanas más", False, "Una seudoartrosis crónica con necrosis no consolida con yeso."),
                ("Carpectomía de primera fila como primera opción sin artrosis", False, "Se reserva para muñeca SNAC artrósica."),
            ]),
            preg(6, "Un paciente de 55 años con muñeca SNAC estadio III presenta artrosis avanzada radioscafoidiana y mediocarpiana (cabeza del hueso grande dañada), pero la fosa semilunar del radio está completamente sana. ¿Qué cirugía preservadora de movilidad es la más adecuada?", [
                ("Escafoidectomía más artrodesis de cuatro esquinas (semilunar, piramidal, grande y ganchoso)", True, "Cuando la cabeza del hueso grande ya tiene daño condral (estadio III), la carpectomía de primera fila está contraindicada; la fusión de cuatro esquinas apoya sobre la fosa semilunar intacta."),
                ("Carpectomía de primera fila", False, "Requiere cartílago sano en la cabeza del hueso grande, dañado en SNAC III."),
                ("Fijación simple del escafoides con un tornillo", False, "No resuelve la artrosis avanzada establecida."),
                ("Liberación aislada del primer compartimento extensor", False, "Trata la tenosinovitis de De Quervain, no SNAC."),
            ]),
            preg(7, "¿Qué ángulo radiográfico confirma una deformidad en inestabilidad dorsal intercalada (DISI) acompañando una seudoartrosis de escafoides o rotura escafolunar?", [
                ("Ángulo escafolunar >60° (o ángulo radiolunar >15° con el semilunar extendido dorsalmente)", True, "El ángulo escafolunar normal oscila entre 30° y 60°; superarlo con extensión del semilunar define DISI."),
                ("Ángulo escafolunar de 45°", False, "Es completamente normal."),
                ("Ángulo de Böhler de 30°", False, "Pertenece al calcáneo."),
                ("Ángulo glenopolar de 35°", False, "Pertenece a la escápula."),
            ]),
            preg(8, "¿Qué ventaja principal ofrece liberar la inserción del tendón braquiorradial durante el abordaje palmar de Henry en una fractura compleja y acortada del radio distal?", [
                ("Elimina la principal fuerza deformante de acortamiento y desviación radial facilitando la reducción anatómica", True, "El braquiorradial se inserta en la estiloides radial y tracciona proximalmente el fragmento distal."),
                ("Evita tener que colocar tornillos en la placa", False, "Solo facilita la reducción; la fijación sigue siendo necesaria."),
                ("Descomprime el nervio cubital en el canal de Guyon", False, "No actúa sobre el canal de Guyon."),
                ("Sustituye la necesidad de vista skyline", False, "La comprobación fluoroscópica sigue siendo obligatoria."),
            ]),
        ],
        "caso": {
            "titulo": "Caída de altura con muñeca deformada y parestesias",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un electricista de 31 años cae de tres metros sobre la muñeca derecha. Presenta edema global, dolor intenso y parestesias en pulgar, índice y medio. En la lateral observas el semilunar volcado hacia palmar ('taza derramada') con fractura desplazada de escafoides asociada. ¿Cuál es la primera acción en urgencias?",
                    "opciones": [
                        {"t": "Realizar reducción cerrada urgente bajo sedación (maniobra de Tavernier) para descomprimir el nervio mediano y solicitar TC postreducción", "fb": "Reducir de inmediato alivia la compresión aguda del túnel del carpo y prepara la reconstrucción temprana.", "ir": "n1", "ok": True},
                        {"t": "Inmovilizar tal cual y esperar una semana a que baje la inflamación", "fb": "La compresión sostenida del mediano y la luxación irreducible tardía dejan secuelas graves.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "Logras reducir el semilunar, pero persiste inestabilidad transescafoperilunar y síntomas parciales del mediano. ¿Cuál es el plan quirúrgico definitivo?",
                    "opciones": [
                        {"t": "Reducción abierta temprana con fijación interna del escafoides, reparación ligamentaria perilunar, fijación temporal con agujas y liberación del túnel del carpo", "fb": "Restaura los arcos de Gilula, la estabilidad del arco mayor y descomprime definitivamente el nervio mediano.", "ir": "fin", "ok": True},
                        {"t": "Mantener yeso cerrado por ocho semanas porque ya se redujo", "fb": "Las lesiones transescafoperilunares pierden reducción casi siempre en yeso y evolucionan a colapso carpiano.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Reconocer a tiempo los estadios de Mayfield, reducir de urgencia y reconstruir anatómicamente el arco mayor preserva una muñeca joven.",
                },
            },
        },
        "guion": {
            "entrada": "Cuando la muñeca recibe alta energía, las reglas de R1 se quedan cortas. Hoy vamos a entrar al nivel quirúrgico de R2: las tres columnas del radio distal, el escurridizo fragmento lunar volar, las luxaciones perilunares de Mayfield y el rescate de la seudoartrosis de escafoides.",
            "puentes": [
                "Empecemos con las tres columnas del radio distal y el fragmento marginal lunar volar que nunca debes pasar por alto en la TC.",
                "Pasemos al quirófano para ver el abordaje de Henry extendido, la placa puente dorsal y las tres vistas fluoroscópicas obligatorias.",
                "Revisemos ahora la urgencia carpiana que más se pierde en guardias: la progresión de Mayfield y la luxación perilunar.",
                "Cerremos con la seudoartrosis de escafoides, la deformidad en joroba, los injertos vascularizados y las opciones en muñeca SNAC.",
            ],
            "cierre": "Llévate cuatro reglas de muñeca compleja: revisa siempre el fragmento lunar volar en TC, usa vista lateral a veintidós grados y skyline dorsal, reduce de inmediato toda taza derramada de Mayfield y elige injerto vascularizado ante necrosis del polo proximal del escafoides.",
        },
    }

    # =========================================================================
    # TEMA R2-1.4: Lesiones tendinosas y nerviosas de mano y antebrazo
    # =========================================================================
    t4 = {
        "esquema": 1,
        "slug": "r2-sup-tendones-nervios",
        "titulo": "Lesiones tendinosas y nerviosas de mano y antebrazo",
        "anio": "R2",
        "bloque": 1,
        "numero": 4,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Strickland JW. Development of flexor tendon surgery: twenty-five years of progress (JHS)", "anio": 2000, "url": "https://pubmed.ncbi.nlm.nih.gov/10722813/"},
            {"nombre": "Campbell WC / Peripheral Nerve Repair Principles (PMC review)", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7186192/"},
        ],
        "ilustracion": "La cirugía reconstructiva de mano exige reparaciones flexoras multihilo (4–6 cabos) con respeto absoluto a las poleas A2/A4, rehabilitación temprana controlada y neurorrafias microquirúrgicas sin tensión.",
        "preguntaInicial": "Un paciente se corta la palma en zona flexora II seccionando ambos flexores y el nervio digital colateral: ¿cuántos cabos centrales debe tener tu tenorrafia moderna para permitir movilidad activa temprana sin rotura?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Reparar un tendón flexor o un nervio periférico en mano y antebrazo no consiste simplemente en unir dos extremos: una sutura débil se rompe en la primera semana, una sutura abultada se atora en las poleas y una neurorrafia bajo tensión fracasa por fibrosis intraneural. Este tema te da las técnicas exactas de tenorrafia, rehabilitación y neurorrafia del nivel R2.",
            "secciones": [
                {
                    "titulo": "Zonas flexoras de Verdan, nutrición tendinosa y poleas críticas",
                    "rotulos": ["Cinco zonas flexoras de distal a proximal", "Nutrición sinovial y vínculos vasculares", "Preservación de poleas A2 y A4 y regla de deslizamiento"],
                    "puntos": [
                        "Verdan dividió el sistema flexor en cinco zonas anatómicas: zona uno distal a la inserción del flexor superficial (solo FDP, típica lesión de 'jersey finger' en anular); zona dos desde el pliegue palmar distal hasta la inserción del FDS ('tierra de nadie', donde ambos tendones comparten la estrecha vaina fibrosa y el FDP perfora el quiasma de Camper del FDS); zona tres en la palma (origen de lumbricales); zona cuatro dentro del túnel del carpo; y zona cinco proximal al túnel en muñeca y antebrazo distal ('muñeca en espagueti').",
                        "Los tendones flexores dentro de la vaina reciben nutrición por dos vías: difusión directa desde el líquido sinovial (favorecida por el deslizamiento temprano) y perfusión intrínseca por pequeños vasos dorsales llamados vínculos (vincula longa y brevia). Colocar las suturas en la mitad volar-lateral o central respeta el aporte vascular dorsal.",
                        "Las poleas anulares A2 (falange proximal) y A4 (falange media) evitan el efecto cuerda de arco (bowstringing). Aunque clásicamente se prohibía tocarlas, la cirugía moderna acepta una liberación parcial limitada (venting) de la polea A4 o de una pequeña porción de A2 si el nudo roza durante el deslizamiento intraoperatorio, siempre preservando suficiente arco para que no exista cuerda de arco.",
                    ],
                    "figura": fig_png("sup-nb3-flexores-mano", "Anatomía palmar en zona flexora II mostrando la perforación del flexor profundo a través del quiasma del superficial y el túnel osteofibroso de las poleas A2 y A4."),
                },
                {
                    "titulo": "Técnica moderna de tenorrafia (Kessler modificado, Strickland y 4–6 cabos)",
                    "rotulos": ["La resistencia depende del número de cabos centrales", "Sutura central de 4 o 6 cabos + sutura epitendinosa continua", "Lesiones parciales y lesión 'jersey finger' (Leddy-Packer)"],
                    "puntos": [
                        "La resistencia mecánica inicial de una tenorrafia es directamente proporcional al número de hebras centrales (core strands) que cruzan el sitio de reparación. Las viejas reparaciones de dos cabos (Kessler simple) ya no resisten protocolos modernos de movilización activa temprana: hoy el estándar en zona dos es una reparación de cuatro o seis cabos (como Kessler modificado doble, Strickland de cuatro cabos, Adelaide o técnica de Savage/Tsuge) con sutura trenzada no absorbible 3-0 o 4-0, tomando bocados de siete a diez milímetros en cada cabo.",
                        "Siempre se añade una sutura epitendinosa periférica continua con nylon o polipropileno 6-0: además de alisar el contorno del tendón para que deslice limpiamente bajo las poleas, aumenta hasta veinte a cincuenta por ciento la resistencia a la formación de brecha (gap). Recuerda que una brecha mayor de dos a tres milímetros predispone a adherencias y rotura.",
                        "En laceraciones parciales menores de cincuenta a sesenta por ciento del grosor tendinoso que no se atoran ('triggering') bajo la polea al mover el dedo, basta regularizar el colgajo y movilizar sin sutura central; si superan sesenta por ciento se repara formalmente. En zona uno, la avulsión cerrada del FDP ('jersey finger', clasificación de Leddy y Packer) requiere reinserción temprana (en siete a diez días si el tendón se retrajo hasta la palma en tipo uno, pues pierde sus vínculos vasculares).",
                    ],
                    "figura": fig_png("sup-nb3-flexores-mano", "Correlación entre la geometría de sutura multihilo y el deslizamiento libre de la reparación bajo las poleas anulares."),
                    "ejercicio": {
                        "pregunta": "Durante una tenorrafia del flexor profundo en zona II, ¿por qué se combina hoy una sutura central de 4 o 6 cabos con una sutura epitendinosa continua 6-0?",
                        "respuesta": "Porque 4 a 6 cabos centrales brindan la fuerza tensil necesaria para iniciar movilización activa temprana sin rotura, mientras la sutura epitendinosa previene el gap (>2–3 mm) y alisa el borde tendinoso para deslizar suavemente bajo las poleas.",
                    },
                },
                {
                    "titulo": "Zonas extensoras (I–VIII) y protocolos de rehabilitación flexora",
                    "rotulos": ["Ocho zonas extensoras (impares sobre articulaciones, pares sobre diáfisis)", "Dedo en ojal (zona III) y laceración sobre nudillo (zona V)", "Duran, Kleinert y movilización activa temprana protegida"],
                    "puntos": [
                        "Las zonas extensoras de Verdan siguen una regla mnemotécnica muy fácil: los números IMPARES corresponden a articulaciones (zona uno IFD = dedo en martillo; zona tres IFP = banda central / deformidad en ojal o boutonnière; zona cinco MF = mordida de pelea; zona siete muñeca bajo el retináculo extensor) y los números PARES corresponden a huesos largos (falange media, falange proximal, metacarpiano y antebrazo).",
                        "A diferencia de los flexores, los tendones extensores son planos y delgados en los dedos distales, por lo que no permiten suturas centrales voluminosas y se reparan con puntos colchoneros horizontales o en figura de ocho (4-0/5-0), mientras en zonas cinco a ocho sí admiten suturas multihilo robustas.",
                        "Tras una reparación flexora sólida de cuatro a seis cabos, se coloca una férula de bloqueo dorsal (muñeca en posición neutra o ligera flexión, MF en cincuenta a setenta grados de flexión e IF en extensión) y se inicia rehabilitación en los primeros tres a cinco días: protocolos pasivos (Duran o Kleinert) o movilización activa controlada temprana ('place-and-hold' o protocolo de Saint John/Manchester), que logra mejor excursión tendinosa y menos adherencias que la inmovilización rígida.",
                    ],
                },
                {
                    "titulo": "Lesiones nerviosas periféricas (Seddon/Sunderland) y técnica de neurorrafia",
                    "rotulos": ["Clasificación anatómica y tasa de regeneración (~1 mm/día)", "Neurorrafia epineural sin tensión y ventana óptima", "Injerto de nervio sural, conductos y transferencias nerviosas"],
                    "puntos": [
                        "Seddon clasificó las lesiones nerviosas en neuropraxia (bloqueo desmielinizante transitorio sin degeneración walleriana), axonotmesis (rotura axonal con envolturas de tejido conectivo parcial o totalmente preservadas) y neurotmesis (sección anatómica completa del nervio). Sunderland refinó la axonotmesis en grados dos (endoneuro íntegro, excelente recuperación), tres (endoneuro roto, fibrosis intrafascicular) y cuatro (solo epineuro intacto, neuroma en continuidad que requiere resección e injerto).",
                        "En laceraciones limpias y agudas con sección completa (cuchillo, vidrio), la reparación primaria temprana (dentro de los primeros siete días) mediante sutura epineural (o fascicular en nervios mixtos grandes como mediano o cubital en la muñeca) con nylon 8-0 a 10-0 bajo microscopio o lupas de aumento ofrece los mejores resultados. La regla técnica absoluta es CERO TENSIÓN en la línea de sutura, pues la tensión isquemia los vasos intraneurales y bloquea el paso de los axones.",
                        "Cuando existe pérdida segmentaria que impide afrontar sin tensión (o en reparaciones tardías tras resecar un neuroma hasta fascículos sanos en 'hongos'), los defectos cortos menores de dos a tres centímetros en nervios sensitivos digitales pueden puentearse con conducto nervioso o aloinjerto procesado, mientras los defectos mayores o en nervios mixtos principales requieren autoinjerto de nervio sural (o cutáneo antebraquial medial). Recuerda además que las placas motoras musculares se degeneran irreversiblemente después de doce a dieciocho meses de denervación: en lesiones altas lejanas del músculo blanco, las transferencias nerviosas distales (como Oberlin o transferencia del AIN al cubital motor) acortan la distancia de reinervación.",
                    ],
                    "figura": fig_svg("r2-sup-nervios-sunderland", "Correlación entre los grados de lesión nerviosa de Seddon y Sunderland, el pronóstico de regeneración y los principios de neurorrafia sin tensión."),
                },
            ],
            "perlas": [
                "En zona flexora II, el estándar moderno es reparación de 4 o 6 cabos centrales + sutura epitendinosa continua 6-0 para permitir movilización temprana sin gap.",
                "En zonas extensoras recuerda la regla impar-par: impares sobre articulaciones (I IFD, III IFP, V MF, VII muñeca) y pares sobre diáfisis.",
                "En neurorrafia microquirúrgica manda la regla de CERO TENSIÓN; ante defecto con tensión usa autoinjerto de nervio sural o conducto/aloinjerto según calibre y longitud.",
                "Los axones regeneran a ~1 mm/día y el músculo pierde sus placas motoras tras 12–18 meses de denervación: vigila el avance del signo de Tinel y refiere oportunamente.",
            ],
        },
        "tarjetas": [
            card(1, "¿Qué límites definen la zona flexora II ('tierra de nadie') de Verdan?", "Desde el pliegue palmar distal (entrada de la vaina flexora / polea A1) hasta la inserción del FDS en la falange media."),
            card(2, "¿Por qué el número de cabos centrales (4 o 6) es tan importante en una tenorrafia flexora moderna?", "La resistencia mecánica inicial es proporcional al número de cabos; 4–6 cabos permiten movilización activa temprana sin rotura."),
            card(3, "¿Qué doble función cumple la sutura epitendinosa continua 6-0?", "Alisa el contorno del tendón para deslizar bajo las poleas y aumenta 20–50 % la resistencia contra la formación de brecha (gap)."),
            card(4, "¿Qué porcentaje de laceración parcial de un tendón flexor suele requerir reparación formal con sutura central?", "Laceraciones mayores de 50–60 % del grosor del tendón o que presenten atrapamiento mecánico ('triggering')."),
            card(5, "¿Qué es la lesión 'jersey finger' y en qué dedo ocurre más frecuentemente?", "Avulsión cerrada del tendón flexor profundo (zona I) en la falange distal, más frecuente en el dedo anular; tipo I (retraído a la palma) requiere reparación en 7–10 días."),
            card(6, "¿Cuál es la regla mnemotécnica de las zonas extensoras I a VIII de Verdan?", "Números impares sobre articulaciones (I IFD, III IFP, V MF, VII muñeca) y pares sobre huesos largos."),
            card(7, "¿Qué deformidad clásica produce la sección no tratada de la banda central extensora en zona III?", "Deformidad en ojal (boutonnière): flexión de la IFP e hiperextensión de la IFD."),
            card(8, "¿En qué se diferencian neuropraxia, axonotmesis y neurotmesis de Seddon?", "Neuropraxia: desmielinización sin pérdida axonal; axonotmesis: lesión axonal con degeneración walleriana; neurotmesis: sección completa del nervio."),
            card(9, "¿A qué velocidad promedio regenera un axón tras una lesión o reparación nerviosa?", "Aproximadamente 1 milímetro al día (~2.5–3 cm al mes)."),
            card(10, "¿Cuál es el principio técnico más crítico para el éxito de una neurorrafia primaria?", "Sutura microquirúrgica libre de CERO TENSIÓN alineando los fascículos y los vasos epineurales."),
            card(11, "¿Cuál es el nervio donador autólogo más utilizado cuando existe una brecha nerviosa grande en un nervio mixto?", "El nervio sural (deja solo hipoestesia en el borde lateral del pie)."),
            card(12, "¿Cuánto tiempo sobreviven aproximadamente las placas motoras de un músculo denervado antes de volverse irrecuperables?", "Alrededor de 12 a 18 meses."),
        ],
        "preguntas": [
            preg(1, "Un cocinero se secciona limpiamente ambos tendones flexores del dedo índice en zona II. ¿Qué configuración de tenorrafia ofrece la resistencia necesaria para rehabilitación temprana controlada?", [
                ("Reparación central de 4 o 6 cabos (p. ej. Kessler modificado doble o Strickland) con sutura 3-0/4-0 más sutura epitendinosa continua 6-0", True, "Es el estándar biomecánico actual para soportar movilización activa protegida sin formar brecha >2 mm."),
                ("Sutura simple de 2 cabos con catgut absorbible e inmovilización rígida 6 semanas", False, "Dos cabos se rompen fácilmente y 6 semanas de rigidez generan adherencias severas."),
                ("Resecar la polea A2 completa para que no estorbe", False, "Resecar completamente A2 produce efecto cuerda de arco incapacitante."),
                ("Reparar solo la piel y esperar que el tendón cicatrice solo", False, "Los cabos retraídos jamás cicatrizan espontáneamente."),
            ]),
            preg(2, "Un jugador de rugby intenta sujetar la camiseta de un rival con el dedo anular y siente un chasquido; ya no logra flexionar la punta (IFD) y se palpa una masa dolorosa en la palma (Leddy-Packer tipo I). ¿Cuál es la urgencia quirúrgica?", [
                ("Reparación temprana dentro de los primeros 7 a 10 días porque el tendón retraído a la palma perdió sus vínculos vasculares y se contrae rápidamente", True, "En el tipo I de Leddy-Packer los vínculos se rompen por completo y el tendón se hincha e impide pasarlo de vuelta si se espera semanas."),
                ("Observación por dos meses antes de decidir cirugía", False, "A los dos meses ya no es posible la reinserción directa primaria."),
                ("Férula en extensión de la IFD por seis semanas", False, "Eso es para el dedo en martillo (extensor), no para avulsión flexora."),
                ("Infiltración con esteroide en la palma", False, "Contraindicado."),
            ]),
            preg(3, "Un paciente sufre una laceración dorsal limpia exactamente sobre la articulación interfalángica proximal (zona extensora III) con debilidad para extender la IFP contra resistencia. Si no se repara la banda central, ¿qué deformidad desarrollará?", [
                ("Deformidad en ojal (boutonnière): flexión de la IFP con hiperextensión compensatoria de la IFD", True, "Al romperse la banda central, las bandas laterales migran hacia volar del eje de la IFP y se vuelven flexoras de la IFP mientras hiperextienden la IFD."),
                ("Deformidad en cuello de cisne exclusivamente", False, "El cuello de cisne es hiperextensión de IFP y flexión de IFD."),
                ("Dedo en martillo aislado", False, "Ocurre en zona extensora I (IFD)."),
                ("Contractura de Dupuytren", False, "Es fibrosis de la fascia palmar."),
            ]),
            preg(4, "Al explorar una herida profunda en el antebrazo distal encuentras una sección completa del nervio mediano con pérdida segmentaria de 4 cm que impide aproximar los cabos sin flexionar forzadamente la muñeca a 80°. ¿Cuál es la conducta microquirúrgica correcta?", [
                ("Interponer cables de autoinjerto nervioso (como nervio sural) para lograr una reparación estrictamente libre de tensión", True, "Forzar una sutura a tensión o en flexión extrema produce isquemia intraneural y fracaso axonal."),
                ("Flexionar la muñeca a 80° y atar los cabos con sutura gruesa 0", False, "Al extender la muñeca el nervio se desgarra o fibrosa por tensión."),
                ("Dejar los cabos sueltos porque regeneran solos a través de 4 cm", False, "Una neurotmesis con brecha de 4 cm nunca regenera espontáneamente."),
                ("Usar un conducto hueco sintético de 4 cm en un nervio mixto mayor", False, "Los conductos huecos fracasan en brechas >2–3 cm y en troncos mixtos gruesos."),
            ]),
            preg(5, "¿En qué grado de la clasificación de Sunderland se forma un neuroma en continuidad con solo el epineuro intacto, sin posibilidad de recuperación funcional útil sin resección e injerto?", [
                ("Sunderland grado IV", True, "En el grado IV tanto axones como endoneuro y perineuro están destruidos por cicatriz intraneural bloqueando los axones."),
                ("Sunderland grado I (neuropraxia)", False, "Recupera completamente en semanas."),
                ("Sunderland grado II", False, "El endoneuro intacto guía los axones de vuelta a sus blancos con excelente recuperación."),
                ("No existe el grado IV", False, "Sunderland divide las lesiones nerviosas en grados I a V."),
            ]),
            preg(6, "Cuatro semanas después de una herida contusa cerrada del brazo con parálisis cubital completa sin mejoría clínica, ¿qué estudio neurofisiológico aporta ya información confiable sobre denervación (fibrilaciones y ondas agudas positivas)?", [
                ("Electromiografía (EMG) y velocidades de conducción nerviosa", True, "Los potenciales de fibrilación por denervación tardan aproximadamente 3 a 4 semanas en aparecer en el músculo."),
                ("Electromiografía a las 24 horas del accidente", False, "A las 24 horas aún no se completa la degeneración walleriana ni aparecen fibrilaciones."),
                ("Radiografía simple de mano", False, "No evalúa continuidad ni función nerviosa."),
                ("Gammagrafía ósea", False, "Sin utilidad en neuropatías."),
            ]),
            preg(7, "Al abrir un dedo en zona flexora II encuentras que el tendón flexor profundo tiene un corte parcial del 35 % de su diámetro y, al mover pasivamente el dedo, desliza libremente sin atorarse en ninguna polea. ¿Qué haces?", [
                ("Regularizar suavemente el borde deshilachado (sin sutura central) e iniciar movilización activa temprana protegida", True, "Las laceraciones parciales <50 % sin triggering evolucionan mejor sin sutura central que aumente volumen o debilite las fibras sanas."),
                ("Completar la sección al 100 % y hacer sutura de 6 cabos", False, "Destruye innecesariamente 65 % de fibras íntegras."),
                ("Inmovilizar el dedo rígidamente por seis semanas", False, "Provoca rigidez innecesaria."),
                ("Resecar el flexor superficial sano", False, "Improcedente."),
            ]),
            preg(8, "Un paciente sufre una lesión alta del plexo/nervio cubital en la axila y se repara a los dos meses. ¿Por qué el pronóstico de recuperación de los músculos intrínsecos de la mano es pobre aunque la sutura sea perfecta?", [
                ("Porque a 1 mm/día los axones tardan más de 18 meses en recorrer 60–70 cm hasta la mano, cuando las placas motoras intrínsecas ya se han degenerado irreversiblemente", True, "Explica por qué las transferencias nerviosas distales (como AIN al ramo motor cubital) mejoran la función intrínseca."),
                ("Porque el nervio cubital no tiene capacidad de regenerar nunca", False, "Sí regenera, pero la distancia excede la ventana de supervivencia de las placas motoras."),
                ("Porque los músculos intrínsecos no tienen placas motoras", False, "Falso."),
                ("Porque los axones crecen hacia proximal", False, "La regeneración progresa distalmente desde el cabo proximal."),
            ]),
        ],
        "caso": {
            "titulo": "Herida por vidrio en la cara palmar del índice",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un varón de 25 años llega a urgencias con corte limpio por vidrio sobre la falange proximal del dedo índice (zona II). El dedo queda extendido fuera de la cascada digital, no flexiona IFP ni IFD y pierde discriminación de dos puntos en el borde radial. ¿Cuál es la conducta en urgencias?",
                    "opciones": [
                        {"t": "Descartar vidrio con radiografía, lavar, actualizar tétanos, afrontar piel limpia, ferulizar en bloqueo dorsal y programar reparación microquirúrgica temprana en quirófano", "fb": "Las lesiones en zona II y nervios digitales se reparan bajo magnificación e isquemia controlada en quirófano, no a ciegas en un cubículo.", "ir": "n1", "ok": True},
                        {"t": "Intentar buscar los cabos flexores en la camilla de urgencias con anestesia local y 2 cabos simples", "fb": "Sin magnificación ni control de poleas se daña la vaina y una sutura de 2 cabos falla.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "Al día siguiente en quirófano reparas el FDP y FDS y el nervio digital radial. ¿Qué técnica garantiza movilización temprana y recuperación sensitiva óptima?",
                    "opciones": [
                        {"t": "Tenorrafia de 4–6 cabos + sutura epitendinosa 6-0 preservando A2/A4, neurorrafia epineural sin tensión 9-0 y rehabilitación en bloqueo dorsal a los 3–5 días", "fb": "Combina fuerza mecánica para movilidad precoz con microcirugía nerviosa sin tensión.", "ir": "fin", "ok": True},
                        {"t": "Reparación de 2 cabos e inmovilización estricta durante 6 semanas sin mover el dedo", "fb": "Conduce a adherencias densas y dedo rígido.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "El éxito en lesiones tendinosas y nerviosas de la mano une exploración basal rigurosa, sutura multihilo + epitendinosa, neurorrafia sin tensión y terapia de mano precoz.",
                },
            },
        },
        "guion": {
            "entrada": "Un corte limpio con vidrio en la palma o la muñeca pone a prueba toda la finura técnica del residente de segundo año. Hoy vamos a dominar la tenorrafia moderna de cuatro a seis cabos, las ocho zonas extensoras y las leyes microquirúrgicas de la reparación nerviosa sin tensión.",
            "puentes": [
                "Empecemos recorriendo las cinco zonas flexoras de Verdan, su nutrición sinovial y el papel insustituible de las poleas A2 y A4.",
                "Pasemos a la técnica quirúrgica actual: por qué cuatro o seis cabos más sutura epitendinosa derrotan la rotura y las adherencias.",
                "Revisemos ahora las ocho zonas extensoras y los protocolos de rehabilitación precoz que mantienen libre el deslizamiento.",
                "Cerremos con las lesiones nerviosas de Seddon y Sunderland, la regla de cero tensión y cuándo usar injerto sural o transferencias nerviosas.",
            ],
            "cierre": "Lleva al quirófano de mano estas tres leyes: cuatro a seis cabos centrales con epitendinosa respetando A2 y A4, rehabilitación controlada desde la primera semana y neurorrafia microquirúrgica con cero tensión vigilando siempre la ventana de dieciocho meses del músculo.",
        },
    }

    # =========================================================================
    # TEMA R2-1.5: Amputaciones traumáticas y cobertura básica de mano
    # =========================================================================
    t5 = {
        "esquema": 1,
        "slug": "r2-sup-amputaciones-cobertura",
        "titulo": "Amputaciones traumáticas y cobertura básica de mano",
        "anio": "R2",
        "bloque": 1,
        "numero": 5,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Maricevich M et al. Upper extremity and digital replantation (Hand / PMC)", "anio": 2011, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3213257/"},
            {"nombre": "AO Surgery Reference — Hand Soft Tissue Coverage & Fingertip Injuries", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/hand"},
        ],
        "ilustracion": "En amputaciones traumáticas la preservación correcta del segmento y el tiempo de isquemia definen la viabilidad del reimplante; en lesiones de punta digital elige cobertura según exposición ósea, longitud e inclinación del defecto.",
        "preguntaInicial": "Un obrero llega con el pulgar derecho completamente amputado por una sierra hace dos horas: ¿cómo conservas el dedo amputado mientras coordinas microcirugía y por qué jamás debe tocar hielo directo?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "En las guardias de traumatología las amputaciones digitales y las pérdidas de punta de dedo son emergencias cotidianas donde las primeras decisiones —cómo conservar el segmento, si indicar reimplante o remodelación de muñón, y qué colgajo local elegir— determinan si el paciente conserva su pinza y sensibilidad para toda la vida.",
            "secciones": [
                {
                    "titulo": "Conservación del segmento amputado y límites reales de isquemia",
                    "rotulos": ["Protocolo exacto de embalaje en frío indirecto", "Tiempos de isquemia caliente y fría: dedo frente a antebrazo", "Qué hacer con el muñón en urgencias"],
                    "puntos": [
                        "El error más frecuente en el traslado de una amputación es echar el dedo directamente en un vaso con hielo o sumergirlo en agua destilada o alcohol: el contacto directo con hielo congela los vasos y destruye el endotelio haciendo imposible la anastomosis microvascular. El protocolo correcto consiste en limpiar suavemente la suciedad gruesa con solución salina estéril, envolver el segmento en gasa ligeramente humedecida en solución salina, meterlo en una bolsa plástica hermética sellada y colocar ESA bolsa dentro de un recipiente con agua y hielo (frío indirecto alrededor de cuatro grados centígrados).",
                        "La tolerancia a la isquemia depende estrictamente de la cantidad de músculo contenido en el segmento: los dedos carecen de vientres musculares y toleran hasta doce horas de isquemia caliente y hasta veinticuatro horas de isquemia fría; en cambio, las amputaciones proximales a la muñeca (antebrazo, codo, brazo) contienen gran masa muscular que sufre necrosis e hiperpotasemia mortal tras apenas seis horas de isquemia caliente o doce horas de isquemia fría.",
                        "En el paciente, controla el sangrado del muñón mediante compresión directa estéril y elevación (jamás pinces a ciegas con hemostáticas los vasos del muñón porque destruyes el endotelio y el nervio digital pegado a la arteria), actualiza tétanos, inicia antibiótico IV y toma radiografías tanto del muñón como del segmento amputado.",
                    ],
                    "figura": fig_svg("r2-sup-reimplante-colgajos", "Criterios de reimplante, conservación en frío indirecto, ventanas de isquemia y selección de colgajos locales de punta digital."),
                    "ejercicio": {
                        "pregunta": "Te llaman de un hospital rural porque van a trasladar un pulgar amputado hace una hora. ¿Qué instrucciones exactas das para empaquetar el segmento?",
                        "respuesta": "Enjuague suave con solución salina, envolver en gasa húmeda con salina, sellar dentro de una bolsa plástica impermeable y sumergir esa bolsa en un recipiente con agua y hielo (nunca contacto directo con hielo ni agua libre).",
                    },
                },
                {
                    "titulo": "Indicaciones, contraindicaciones y secuencia quirúrgica del reimplante",
                    "rotulos": ["Indicaciones absolutas: pulgar, dedos múltiples, niños y muñeca", "Contraindicaciones relativas y absolutas", "Secuencia ordenada en el microscopio (de hueso a venas)"],
                    "puntos": [
                        "Las indicaciones fuertes de reimplante son: amputación del pulgar a cualquier nivel (aporta cuarenta a cincuenta por ciento de la función de la mano), amputación de múltiples dedos, cualquier amputación en niños (tienen extraordinaria regeneración nerviosa y adaptación), amputaciones limpias a través de la palma, muñeca o antebrazo distal, y amputaciones de un solo dedo distales a la inserción del flexor superficial (zona uno) porque conservan la movilidad de la interfalángica proximal.",
                        "Las contraindicaciones absolutas incluyen lesiones vitales asociadas inestables (ATLS primero), aplastamiento severo multinivel con vasos destruidos ('signo de la cinta' o red line sign por avulsión íntimal extensa) y tiempo de isquemia excedido en amputaciones musculares proximales. Una contraindicación relativa clásica es la amputación aislada de un solo dedo (que no sea el pulgar) en zona flexora dos en un adulto trabajador manual, ya que el dedo reimplantado suele quedar rígido y estorba la función del resto de la mano.",
                        "La secuencia quirúrgica clásica en reimplante digital ordena el trabajo de lo rígido a lo frágil: primero acortamiento óseo controlado (cinco a diez milímetros para permitir anastomosis vasculares y nerviosas sin tensión) y osteosíntesis con agujas de Kirschner o miniplaca; segundo reparación de tendones extensores y flexores; tercero anastomosis arteriales (idealmente dos arterias); cuarto neurorrafias digitales; quinto anastomosis venosas (idealmente dos venas por cada arteria para evitar congestión venosa); y sexto cierre cutáneo holgado sin compresión.",
                    ],
                    "figura": fig_png("sup-nb3-flexores-mano", "Estructuras anatómicas digitales (tendones, vaina y paquetes neurovasculares colaterales) que se reconstruyen en secuencia estricta durante el reimplante."),
                },
                {
                    "titulo": "Cobertura de lesiones de punta digital: cicatrización dirigida y colgajos locales",
                    "rotulos": ["Defectos menores de 1 cm sin hueso expuesto", "Geometría del corte: Atasoy, Kutler, cross-finger y tenar", "Colgajo de avance de Moberg exclusivo del pulgar"],
                    "puntos": [
                        "En amputaciones distales de la yema del dedo sin hueso ni tendón expuestos y defecto menor de uno a uno punto cinco centímetros cuadrados, la cicatrización por segunda intención mediante curaciones húmedas oclusivas (semioclusivas) ofrece excelente recuperación sensitiva, conserva la longitud y supera a muchos injertos de piel en resultados a largo plazo.",
                        "Cuando el hueso distal queda expuesto y se desea conservar longitud y acolchado sensible, la elección del colgajo depende de la orientación del bisel: en amputaciones transversas u oblicuas dorsales se emplea el colgajo triangular palmar en V-Y de Atasoy (avanza hasta un centímetro); en oblicuas laterales los colgajos bilaterales de Kutler; y en amputaciones oblicuas palmares con amplia pérdida de pulpejo el colgajo de dedo cruzado (cross-finger desde el dorso del dedo vecino, dividido en dos a tres semanas) o el colgajo tenar (reservado para jóvenes menores de treinta años para evitar rigidez en flexión de la IFP).",
                        "En el pulgar, gracias a la irrigación independiente dorsal de la articulación interfalángica, el colgajo de avance palmar neurovascular de Moberg (movilizando ambos haces vasculonerviosos palmares) cubre defectos palmares de hasta uno punto cinco a dos centímetros aportando piel sensible idéntica de pulpejo. Nunca hagas un colgajo de Moberg en los otros cuatro dedos porque necrosa el dorso digital.",
                    ],
                    "figura": fig_svg("r2-sup-reimplante-colgajos", "Guía rápida para elegir entre curación semioclusiva, colgajo V-Y de Atasoy, Moberg en pulgar o colgajo de dedo cruzado según la orientación del defecto."),
                },
                {
                    "titulo": "Remodelación de muñón, prevención de neuromas y cuidados post-reimplante",
                    "rotulos": ["Cómo construir un muñón indoloro sin efecto quadriga", "Vigilancia horaria del reimplante y congestión venosa"],
                    "puntos": [
                        "Cuando el reimplante no está indicado o el segmento no es viable, la remodelación primaria (revisión de amputación) busca un muñón indoloro, bien acolchado y con rápido retorno laboral: se acorta suavemente la punta ósea con gubia y lima para cerrar piel sin tensión, se retira cualquier resto de matriz germinal ungueal si queda menos de un tercio de uña (evitando espículas dolorosas), se traccionan suavemente los nervios digitales para seccionarlos cinco a diez milímetros proximales lejos de la cicatriz (previniendo neuromas dolorosos en la punta) y NUNCA se suturan entre sí el tendón flexor y el extensor sobre la punta del hueso porque eso crea el 'efecto quadriga' bloqueando la flexión de los dedos vecinos.",
                        "Tras un reimplante, la vigilancia horaria en las primeras cuarenta y ocho a setenta y dos horas es crítica: habitación cálida, hidratación generosa, cero cafeína y cero nicotina (vasoconstrictores potentes), anticoagulación/antiagregación según protocolo y monitoreo de color, temperatura (>30 °C), turgencia y llenado capilar. Un dedo pálido, frío y vacío indica trombosis arterial (urgencia de reexploración inmediata); un dedo violáceo, turgente con llenado capilar ultrarrápido (<1 segundo) indica congestión venosa (se retiran puntos apretados, se revisan venas o se aplica descongestión con sanguijuelas medicinales Hirudo medicinalis con profilaxis antibiótica contra Aeromonas hydrophila usando ciprofloxacino o TMP-SMX).",
                    ],
                    "figura": fig_png("sup-nb3-boxeador", "Conservación de la arquitectura metacarpiana y de la longitud funcional digital al planear revisiones de amputación o reconstrucciones de mano."),
                    "ejercicio": {
                        "pregunta": "En la revisión de una amputación a nivel de falange media del dedo medio, ¿por qué está prohibido suturar el cabo del tendón flexor profundo al tendón extensor sobre la punta del hueso?",
                        "respuesta": "Porque el flexor profundo comparte vientre muscular común entre los dedos medio, anular y meñique; anclar el FDP al extensor bloquea su excursión y debilita la flexión completa de los dedos vecinos (efecto quadriga).",
                    },
                },
            ],
            "perlas": [
                "Conserva todo segmento amputado envuelto en gasa húmeda con salina dentro de bolsa sellada sobre agua con hielo (NUNCA hielo directo); tolera 12 h caliente / 24 h fría si es dedo, 6 h / 12 h si contiene músculo.",
                "Indicaciones fuertes de reimplante: pulgar, dedos múltiples, niños, muñeca/palma y dedo único distal a FDS.",
                "El colgajo palmar de Moberg se realiza exclusivamente en el pulgar; en amputaciones transversas u oblicuas dorsales usa V-Y de Atasoy y en defectos <1 cm sin hueso usa curación húmeda dirigida.",
                "Al remodelar un muñón tracciona y secciona los nervios digitales proximalmente y JAMÁS sutures el flexor al extensor (efecto quadriga).",
            ],
        },
        "tarjetas": [
            card(1, "¿Cómo debe preservarse un dedo amputado durante el traslado al hospital?", "Envuelto en gasa ligeramente húmeda con salina, sellado en bolsa plástica impermeable y colocado sobre agua con hielo (frío indirecto ~4 °C)."),
            card(2, "¿Cuál es el límite aproximado de isquemia caliente y fría para un dedo amputado frente a una amputación de antebrazo?", "Dedo (sin músculo): 12 h caliente / 24 h fría; antebrazo (con músculo): 6 h caliente / 12 h fría."),
            card(3, "¿Cuáles son las principales indicaciones fuertes de reimplante en miembro superior?", "Pulgar, múltiples dedos, cualquier amputación en niños, palma/muñeca/antebrazo distal y dedo único distal a la inserción del FDS."),
            card(4, "¿Qué porcentaje de la función global de la mano representa el pulgar?", "Aproximadamente 40 % a 50 %."),
            card(5, "¿Cuál es la secuencia quirúrgica estándar al realizar un reimplante digital?", "Acortamiento y fijación ósea → extensores/flexores → arterias → nervios → venas (2 por arteria) → piel sin tensión."),
            card(6, "¿Por qué se realiza acortamiento óseo controlado (5–10 mm) antes de fijar un reimplante?", "Para permitir anastomosis arteriales, venosas y neurorrafias completamente libres de tensión."),
            card(7, "¿Cuál es el manejo de elección en una lesión de punta digital <1 cm² sin exposición ósea ni tendinosa?", "Cicatrización dirigida por segunda intención con curaciones húmedas semioclusivas."),
            card(8, "¿Qué colgajo local se indica clásicamente en amputaciones transversas u oblicuas dorsales de la punta digital con hueso expuesto?", "El colgajo triangular palmar en V-Y de Atasoy."),
            card(9, "¿Por qué el colgajo de avance palmar neurovascular de Moberg se realiza solo en el pulgar?", "Porque el pulgar posee irrigación dorsal independiente; hacerlo en los dedos largos provoca necrosis dorsal del dedo."),
            card(10, "¿Qué error quirúrgico en una revisión de amputación produce el 'efecto quadriga'?", "Suturar el tendón flexor profundo al tendón extensor sobre la punta del muñón (restringe la flexión de los dedos vecinos)."),
            card(11, "¿Cómo se diferencia clínicamente trombosis arterial de congestión venosa tras un reimplante?", "Arterial: dedo pálido, frío y vacío; Venosa: dedo violáceo, turgente, caliente con llenado capilar <1 s y sangrado oscuro rápido."),
            card(12, "¿Qué bacteria debes cubrir profilácticamente si utilizas sanguijuelas medicinales (Hirudo medicinalis) en congestión venosa?", "Aeromonas hydrophila (con ciprofloxacino o trimetoprima-sulfametoxazol)."),
        ],
        "preguntas": [
            preg(1, "Un trabajador sufre amputación limpia del pulgar derecho a nivel de la falange proximal. ¿Cuál es la forma correcta de conservar el dedo durante el traslado de dos horas?", [
                ("Envuelto en gasa húmeda con solución salina dentro de una bolsa plástica cerrada y esta colocada sobre agua con hielo", True, "Mantiene el tejido a ~4 °C sin congelar ni macerar el endotelio vascular."),
                ("Sumergido directamente en un vaso lleno de hielo picado", False, "El contacto directo con hielo congela los tejidos y destruye la viabilidad para reimplante."),
                ("Sumergido en alcohol al 70 % para esterilizarlo", False, "Desnaturaliza y necrosa los tejidos."),
                ("Seco a temperatura ambiente sin protección", False, "Acelera la desecación y reduce drásticamente el tiempo de isquemia útil."),
            ]),
            preg(2, "¿En cuál de las siguientes amputaciones traumáticas existe la indicación MÁS fuerte de intentar reimplante?", [
                ("Amputación limpia de dos dedos (índice y medio) o del pulgar en un niño de 8 años", True, "Los niños, el pulgar y las amputaciones múltiples tienen indicación absoluta de intento de reimplante."),
                ("Amputación aislada por aplastamiento severo del dedo meñique en zona II en un adulto de 60 años", False, "Dedo único en zona II por aplastamiento en adulto tiene mal pronóstico funcional y suele indicarse remodelación."),
                ("Amputación a nivel del brazo con 14 horas de isquemia caliente", False, "Supera ampliamente las 6 horas de isquemia caliente para segmentos con músculo; alto riesgo de síndrome de reperfusión fatal."),
                ("Paciente en choque hemorrágico refractario por trauma abdominal masivo", False, "La vida precede siempre a la extremidad."),
            ]),
            preg(3, "Una chef sufre corte transversal en la yema del dedo medio perdiendo 8 mm de pulpejo con piel y grasa, pero sin hueso ni tendón expuestos. ¿Cuál es el tratamiento con mejores resultados sensitivos y funcionales?", [
                ("Cicatrización dirigida por segunda intención con curación húmeda semioclusiva", True, "En defectos <1–1.5 cm² sin hueso expuesto recupera excelente sensibilidad, contorno y longitud sin morbilidad de zona donadora."),
                ("Colgajo de Moberg en el dedo medio", False, "El colgajo de Moberg es exclusivo del pulgar y necrosaría el dorso del dedo medio."),
                ("Amputación a nivel de la articulación interfalángica proximal", False, "Pérdida innecesaria de longitud digital."),
                ("Injerto libre microvascularizado del muslo", False, "Totalmente desproporcionado."),
            ]),
            preg(4, "Un carpintero sufre amputación oblicua palmar de 1.5 cm en el pulgar exponiendo la falange distal. ¿Qué colgajo local proporciona piel de pulpejo sensible conservando la longitud del pulgar?", [
                ("Colgajo de avance palmar neurovascular de Moberg", True, "Es el colgajo ideal para defectos palmares del pulgar de hasta 1.5–2 cm gracias a la irrigación dorsal independiente del pulgar."),
                ("Colgajo de Atasoy únicamente en bisel palmar extenso", False, "Atasoy funciona en biseles transversos u oblicuos dorsales, pero tiene piel palmar insuficiente en biseles palmares."),
                ("Cierre directo forzando la piel sobre el hueso", False, "Provoca necrosis de bordes y dolor crónico."),
                ("Ninguno, debe acortarse el pulgar hasta la metacarpofalángica", False, "Conservar longitud del pulgar es prioridad absoluta en cirugía de mano."),
            ]),
            preg(5, "Al revisar un reimplante de pulgar a las 8 horas de la cirugía notas el dedo azulado-violáceo, muy turgente, tibio, con llenado capilar menor de un segundo y sangre venosa oscura al pinchazo. ¿Qué complicación presenta?", [
                ("Congestión venosa por trombosis o compresión del drenaje venoso", True, "Exige retirar de inmediato cualquier punto o vendaje apretado, valorar reexploración venosa o terapia con sanguijuelas medicinales bajo cobertura contra Aeromonas."),
                ("Trombosis arterial completa", False, "La trombosis arterial produce un dedo pálido, frío, flácido y sin sangrado."),
                ("Evolución completamente normal", False, "Sin intervención rápida la congestión venosa necrosa el reimplante."),
                ("Efecto quadriga", False, "Es un problema tendinoso mecánico, no vascular."),
            ]),
            preg(6, "Cuando se emplean sanguijuelas medicinales (Hirudo medicinalis) para aliviar congestión venosa en un dedo reimplantado, ¿qué patógeno específico debe cubrir la profilaxis antibiótica?", [
                ("Aeromonas hydrophila (usando ciprofloxacino o trimetoprima-sulfametoxazol)", True, "Aeromonas es un simbionte intestinal de las sanguijuelas capaz de provocar infecciones graves del reimplante; cefazolina sola NO la cubre."),
                ("Cefazolina sola contra S. aureus únicamente", False, "Aeromonas es resistente a cefalosporinas de primera generación."),
                ("Antifúngico oral", False, "Es una infección bacteriana gramnegativa."),
                ("No requiere profilaxis antibiótica", False, "La profilaxis contra Aeromonas es obligatoria durante toda la terapia con sanguijuelas."),
            ]),
            preg(7, "Al realizar una remodelación de muñón en un dedo anular amputado no reimplantable, ¿qué dos gestos previenen el dolor crónico y la debilidad de los dedos vecinos?", [
                ("Traccionar y seccionar los nervios digitales 5–10 mm proximales (evitar neuroma) y dejar libres los tendones sin suturar flexor con extensor (evitar efecto quadriga)", True, "Son las dos reglas técnicas de oro de una revisión de amputación limpia."),
                ("Suturar el flexor profundo al extensor sobre la punta del hueso", False, "Produce el efecto quadriga bloqueando a los dedos vecinos."),
                ("Dejar los cabos nerviosos exactamente debajo de la cicatriz de la yema", False, "Causa neuromas hipersensibles incapacitantes."),
                ("Dejar espículas de matriz ungueal residual", False, "Produce uñas en cuerno dolorosas."),
            ]),
            preg(8, "En urgencias, un paciente llega con sangrado pulsátil en el muñón de un dedo amputado candidato a reimplante. ¿Cómo debes controlar la hemorragia?", [
                ("Presión directa suave con gasa estéril y elevación de la mano (sin pinzar a ciegas con hemostáticas)", True, "Pinzar a ciegas aplasta la íntima arterial y puede lesionar el nervio digital adyacente, arruinando la posibilidad de reimplante."),
                ("Colocar pinzas hemostáticas profundas a ciegas en los bordes del muñón", False, "Destruye los vasos donadores y nervios."),
                ("Aplicar electrocauterio monopolar extenso sobre todo el muñón", False, "Provoca necrosis térmica de los pedículos."),
                ("Dejar un torniquete de goma apretado en el dedo durante cuatro horas", False, "Agrava la isquemia del muñón."),
            ]),
        ],
        "caso": {
            "titulo": "Amputación limpia de pulgar en taller de carpintería",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un carpintero de 32 años llega 45 minutos después de sufrir amputación limpia del pulgar izquierdo a nivel de la falange proximal con sierra circular. Trae el pulgar envuelto en un pañuelo seco. ¿Qué haces de inmediato?",
                    "opciones": [
                        {"t": "Controlar sangrado con compresión estéril sin pinzar vasos, envolver el pulgar en gasa salina húmeda dentro de bolsa sellada sobre agua con hielo, tomar Rx y activar microcirugía", "fb": "El pulgar es indicación absoluta de reimplante y el frío indirecto protege los vasos sin congelarlos.", "ir": "n1", "ok": True},
                        {"t": "Meter el pulgar directo en hielo picado y pinzar la arteria del muñón con hemostática", "fb": "El hielo directo congela el tejido y las pinzas destruyen el endotelio para la anastomosis.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "El reimplante se completa con éxito, pero a las 12 horas el pulgar está violáceo, turgente y con llenado capilar menor de 1 segundo. ¿Cuál es la intervención inmediata?",
                    "opciones": [
                        {"t": "Evaluar congestión venosa: retirar puntos/vendajes tensos, notificar a microcirugía para revisión venosa o iniciar terapia con sanguijuelas más cobertura contra Aeromonas", "fb": "Actuar rápido ante congestión venosa salva la viabilidad del pulgar reimplantado.", "ir": "fin", "ok": True},
                        {"t": "Aplicar hielo local sobre el pulgar reimplantado para desinflamar", "fb": "El frío provoca vasoespasmo severo y trombosis del reimplante.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "El manejo preciso desde el embalaje en frío indirecto hasta la vigilancia microvascular postoperatoria marca la diferencia entre salvar o perder un pulgar.",
                },
            },
        },
        "guion": {
            "entrada": "Cerramos el primer bloque de R2 con una de las urgencias que más impacto tiene en la vida de un trabajador: las amputaciones traumáticas y las pérdidas de punta digital. Hoy aprenderás a conservar un segmento amputado sin arruinarlo, decidir un reimplante y elegir el colgajo local exacto.",
            "puentes": [
                "Empecemos por las primeras decisiones de urgencias: embalaje en frío indirecto y límites reales de isquemia.",
                "Revisemos ahora cuándo está indicado un reimplante, cuándo es preferible remodelar y cuál es la secuencia en el microscopio.",
                "Pasemos a las lesiones de punta digital para elegir entre curación dirigida, Atasoy, dedo cruzado y el colgajo de Moberg del pulgar.",
                "Cerremos con la técnica limpia de remodelación de muñón, cómo evitar el efecto quadriga y la vigilancia horaria post-reimplante.",
            ],
            "cierre": "Recuerda cuatro reflejos de oro: gasa salina húmeda en bolsa sobre agua con hielo y jamás hielo directo, reimplanta siempre pulgar y niños, usa Moberg solo en el pulgar y nunca sutures el flexor al extensor en un muñón.",
        },
    }

    lessons = [t1, t2, t3, t4, t5]
    save_r2_block(1, lessons)
    return lessons


if __name__ == "__main__":
    build_r2_b1()
