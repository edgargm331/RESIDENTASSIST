"""Generador de Cirugía General R1 Bloque 1: Principios Biológicos y Perioperatorios en Cirugía.
Produce apps/study/galeria/cx-r1-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r1-b1-svg-respuesta-metabolica",
        "Respuesta metabólica e inflamatoria al trauma quirúrgico",
        "Fases ebb/flow · Eje HHA y citocinas · Hipercatabolismo · Modulación ERAS",
        [
            ("Fase Ebb (0–48 h)", "Hipometabolismo e hipoperfusión compensadora", "Descenso de gasto energético, gasto cardiaco y temperatura; vasoconstricción por catecolaminas y activación inmediata del eje renina-angiotensina-aldosterona."),
            ("Fase Flow (>48 h)", "Hipermetabolismo e hipercatabolismo sostenido", "Aumento de VO2, gasto cardiaco, fiebre, glucogenólisis, lipólisis y proteólisis muscular (alanina/glutamina) para sostener inmunidad y cicatrización."),
            ("Mediadores Clave", "Equilibrio SIRS (IL-1, IL-6, TNF-alfa) y CARS (IL-10)", "La IL-6 correlaciona con magnitud del daño tisular y PCR. El desequilibrio entre SIRS y CARS precipita disfunción orgánica o inmunoparálisis tardía."),
            ("Modulación ERAS", "Atenuar estrés, resistencia insulínica y pérdida magra", "Cirugía mínimamente invasiva, carga oral de carbohidratos 2 h antes, normotermia, analgesia multimodal libre de opioides y nutrición/movilización temprana."),
        ],
        nota="La respuesta al trauma evoluciona de conservar perfusión a movilizar sustratos; las medidas ERAS reducen hasta 50 % la resistencia insulínica posoperatoria.",
    )
    write_clinical_svg(
        "cx-r1-b1-svg-cicatrizacion",
        "Cicatrización de heridas y cuidado avanzado",
        "Hemostasia · Inflamación · Proliferación · Remodelación · Cierre y heridas crónicas",
        [
            ("Fases Biológicas", "Cascada ordenada con superposición temporal", "Hemostasia (min-h), inflamación (d 1–4, neutrófilos/macrófagos), proliferación (d 4–21, colágena III y angiogénesis) y remodelación (hasta 1 año, colágena I)."),
            ("Tipos de Cierre", "Primario, secundario y terciario (primario diferido)", "Primario en heridas limpias sin tensión; secundario por granulación y contracción; terciario tras 4–5 días de limpieza en heridas muy contaminadas."),
            ("Dehiscencia", "Falla mecánica aguda y factores de riesgo", "Pico día 5–10 con exudado asalmonado patognomónico. Riesgo por infección, malnutrición, esteroides, tensión, técnica defectuosa (usar relación sutura:herida 4:1)."),
            ("Heridas Crónicas", "Marco TIME y terapia de presión negativa (TPN)", "Tejido (desbridamiento), Infección/biopelícula, Humedad equilibrada (apósitos según exudado) y bordes (Edge). TPN contraindicada en tumor activo o vaso expuesto."),
        ],
        nota="La resistencia máxima de una cicatriz fascial alcanza solo ~80 % de la piel y fascia intactas; el cierre sin tensión e irrigado evita la dehiscencia.",
    )
    write_clinical_svg(
        "cx-r1-b1-svg-liquidos-nutricion",
        "Líquidos, electrolitos y nutrición quirúrgica",
        "Holliday-Segar · Pérdidas GI · Cristaloides balanceados · Enteral temprana · NPT",
        [
            ("Mantenimiento Basal", "Regla Holliday-Segar y balance neutro", "4-2-1 mL/kg/h (100/50/20 mL/kg/día) en adultos de referencia; preferir Ringer lactato o Plasma-Lyte sobre NaCl 0.9 % para evitar acidosis hiperclorémica."),
            ("Pérdidas GI", "Composición iónica y reposición dirigida", "Gástrico (H+, K+, Cl-: NaCl 0.9 % + KCl), biliar/pancreático (alto HCO3-: balanceada), diarrea/ileostomía alta (HCO3-, K+, Mg2+). Medir gasto c/24 h."),
            ("Enteral Temprana", "Vía de elección dentro de las 24–48 h", "Preserva barrera mucosa, inmunidad IgA y reduce infecciones frente a NPT. Metas ESPEN: 25–30 kcal/kg/día y 1.2–1.5 g/kg/día proteína (hasta 2.0 en estrés grave)."),
            ("NPT y Realimentación", "Indicaciones precisas y prevención de hipofosfatemia", "NPT si intestino no funcional >5–7 días o desnutrición severa previa. Prevenir síndrome de realimentación con tiamina, restricción calórica inicial y reposición de PO4, K+ y Mg2+."),
        ],
        nota="Si el intestino funciona, úsalo: la sobrecarga hidrosalina (>2–3 L positivos/día) prolonga el íleo posoperatorio y compromete las anastomosis digestivas.",
    )
    write_clinical_svg(
        "cx-r1-b1-svg-hemostasia-ptm",
        "Hemostasia, coagulación y transfusión quirúrgica",
        "Evaluación de sangrado · PTM 1:1:1 · Reversión anticoagulantes · Hemostáticos tópicos",
        [
            ("Riesgo Preoperatorio", "Historia dirigida supera pruebas rutinarias", "Evaluar sangrados previos, cirugías, AINE, antiagregantes y anticoagulantes. TP/TTPa/plaquetas solo si historia positiva, hepatopatía, sepsis o cirugía mayor."),
            ("Transfusión Masiva", "Protocolo 1:1:1, TXA y prevención tríada letal", "Relación CE:PFC:plaquetas 1:1:1, calcio ionizado >1.0 mmol/L, ácido tranexámico temprano (1 g IV en 10 min + 1 g en 8 h), evitar hipotermia, acidosis y cristaloides excesivos."),
            ("Reversión Urgente", "Antídotos específicos según anticoagulante", "Warfarina: CCP 4 factores + vitamina K IV. Dabigatrán: idarucizumab. Xa (apixabán/rivaroxabán): andexanet alfa o CCP 4F. Heparina no fraccionada: protamina."),
            ("Hemostáticos Tópicos", "Mecánicos, biológicos activos y sellantes", "Mecánicos (celulosa oxidada, gelatina, colágeno) para rezumado; activos (trombina, matriz gelatina-trombina) y sellantes de fibrina en lechos friables o coagulopatía."),
        ],
        nota="En paciente estable sin isquemia miocárdica ni sangrado activo, la estrategia restrictiva AABB 2023 indica transfundir CE con Hb <7 g/dL (una unidad a la vez).",
    )
    write_clinical_svg(
        "cx-r1-b1-svg-isq-profilaxis",
        "Infecciones quirúrgicas y profilaxis antibiótica",
        "Clasificación de heridas · Profilaxis <=60 min · ISQ CDC · Control de foco oportuno",
        [
            ("Clase de Herida", "Limpia, limpia-contaminada, contaminada y sucia", "Riesgo basal ISQ: I <2 %, II 2–10 %, III 10–20 %, IV >30–40 %. Define la necesidad de profilaxis, tipo de cierre y si se requiere antibioticoterapia terapéutica."),
            ("Profilaxis Óptima", "Dosis única, momento exacto y redosificación", "Cefazolina 2 g IV (3 g si >=120 kg) dentro de 60 min previos a incisión (120 min vancomicina/fluoroquinolonas). Redosificar cada 2 semividas o sangrado >1,500 mL; suspender al cierre."),
            ("ISQ (CDC)", "Superficial, profunda y de órgano/espacio", "Vigilancia hasta 30 días (90 días con prótesis/malla). Paquete preventivo: clorhexidina alcohólica, no rasurar con navaja, normotermia y glucemia <200 mg/dL."),
            ("Control de Foco", "Drenaje, desbridamiento y desescalada temprana", "En abscesos, peritonitis o fascitis necrotizante el antibiótico no sustituye al cirujano: drenar, retirar tejido necrótico/implantes infectados y ajustar por cultivos."),
        ],
        nota="La profilaxis antibiótica prolongada >24 h tras el cierre no reduce la ISQ y sí aumenta infección por Clostridioides difficile y resistencia antimicrobiana.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b1-respuesta-metabolica-trauma",
            "numero": 1,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Respuesta metabólica e inflamatoria al trauma quirúrgico",
            "subtitulo": "Fases ebb y flow, eje neuroendocrino, citocinas SIRS/CARS, hipercatabolismo proteico y modulación perioperatoria ERAS",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Fases ebb y flow, cascada neuroendocrina e IL-1/IL-6/TNF-alfa, hipercatabolismo y modulación perioperatoria ERAS",
            "preguntaInicial": "Un paciente de 66 años sometido a colectomía abierta por cáncer desarrolla al día 2 fiebre de 38.1 °C, leucocitosis de 14,500/µL, glucemia de 218 mg/dL y balance nitrogenado negativo pese a herida limpia: ¿cómo distingues la respuesta inflamatoria quirúrgica esperada de una complicación infecciosa y qué intervenciones perioperatorias atenúan este hipercatabolismo?",
            "resumen": {
                "intro": "Toda incisión quirúrgica desencadena una respuesta neuroendocrina, metabólica e inmunológica proporcional a la magnitud del trauma tisular, la pérdida hemática, el dolor, la hipotermia y la duración operatoria. En evolución no complicada, esta cascada protege la perfusión de órganos vitales, moviliza sustratos energéticos y coordina la reparación de los tejidos. Sin embargo, cuando se amplifica por ayuno prolongado, sepsis o manejo perioperatorio inadecuado, deriva en hipercatabolismo grave, resistencia insulínica, inmunoparálisis y falla orgánica. Dominar las fases de Cuthbertson, los mediadores inflamatorios y la modulación ERAS permite al cirujano R1 interpretar los cambios fisiológicos tempranos e intervenir oportunamente.",
                "secciones": [
                    {
                        "titulo": "Arquitectura fisiológica de las fases ebb, flow y recuperación anabólica",
                        "rotulos": [
                            "Fase ebb inicial",
                            "Fase flow catabólica",
                            "Transición anabólica",
                            "Correlación clínica",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-respuesta-metabolica",
                            "Evolución integrada de las fases ebb y flow, mediadores inflamatorios y modulación ERAS en cirugía.",
                        ),
                        "puntos": [
                            "La fase ebb descrita por Cuthbertson abarca las primeras 24 a 48 horas tras una agresión quirúrgica o traumática importante. Se caracteriza por hipometabolismo protector, descenso del gasto energético en reposo, vasoconstricción periférica, menor gasto cardiaco, hipotermia leve y reducción del consumo tisular de oxígeno, preservando así la volemia efectiva y la perfusión cerebral y miocárdica mientras se controla el insulto agudo.",
                            "Restaurada la volemia, el organismo entra en la fase flow o hipermetabólica entre las 48 y 72 horas, pudiendo persistir semanas en quemaduras extensas o sepsis abdominal. Predominan taquicardia, elevación del gasto cardiaco y del consumo de oxígeno, hiperglucemia persistente, fiebre de bajo grado mediada por citocinas y aceleración marcada de la proteólisis, lipólisis y gluconeogénesis hepática.",
                            "La fase anabólica o de recuperación surge cuando cede la inflamación, disminuye el nitrógeno urinario excretado y se normalizan las hormonas contrarreguladoras. Predominan la síntesis proteica hepática y muscular, la reposición gradual de glucógeno y tejido adiposo, y el fortalecimiento de la cicatriz, exigiendo aporte calórico y proteico sostenido para evitar sarcopenia prolongada.",
                            "Reconocer esta cronología evita dos errores clásicos en el pase de visita: atribuir fiebre alta, taquicardia sostenida o acidosis láctica del tercer día a una 'respuesta normal' ocultando una fuga anastomótica, o sobrecargar con líquidos y calorías excesivas durante la fase ebb cuando la capacidad metabólica aún está suprimida.",
                        ],
                    },
                    {
                        "titulo": "Eje neuroendocrino y hormonas contrarreguladoras del estrés quirúrgico",
                        "rotulos": [
                            "Aferencias al SNC",
                            "Cortisol y catecolaminas",
                            "Glucagón y resistencia insulínica",
                            "Eje ADH y SRAA",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Interacción entre agresión tisular, activación neuroendocrina, endotelio y cascada inflamatoria sistémica.",
                        ),
                        "puntos": [
                            "Las fibras nociceptivas aferentes del sitio quirúrgico viajan hasta el hipotálamo, tronco encefálico e hipófisis, disparando el sistema simpático y el eje hipotálamo-hipófisis-suprarrenal (HHA). Por ello una incisión abdominal amplia con retracción visceral y mala analgesia genera una respuesta hormonal mucho mayor que un procedimiento laparoscópico con bloqueo regional.",
                            "Adrenalina y noradrenalina estimulan glucogenólisis, lipólisis y secreción pancreática de glucagón, suprimiendo la insulina basal. El cortisol se eleva en minutos y persiste alto durante días, bloqueando la captación periférica de glucosa mediada por GLUT-4, potenciando la gluconeogénesis y acelerando el catabolismo proteico esquelético.",
                            "Hiperglucagonemia, hipercortisolemia, catecolaminas y citocinas inducen resistencia periférica a la insulina similar a diabetes tipo 2 aguda, incluso sin antecedente metabólico. La hiperglucemia sostenida >180–200 mg/dL deteriora la quimiotaxis neutrofílica, incrementa el estrés oxidativo endotelial y eleva las tasas de ISQ, falla renal y mortalidad.",
                            "En paralelo, la activación de ADH y del eje renina-angiotensina-aldosterona (SRAA) retiene agua libre y sodio con pérdida urinaria de potasio. Esto explica la oliguria transitoria del primer día posoperatorio; intentar forzar diuresis con bolos indiscriminados de cristaloides solo genera edema intersticial, íleo y congestión pulmonar.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón no diabético de 55 años, posoperado de resección intestinal mayor hace 18 horas, presenta diuresis de 0.35 mL/kg/h, glucemia de 204 mg/dL, Na+ 133 mEq/L y signos vitales estables sin signos de hipovolemia. ¿Cuál es la fisiopatología principal y qué conducta inmediata debes evitar?",
                            "respuesta": "La oliguria transitoria con leve hiponatremia refleja liberación fisiológica de ADH y aldosterona por estrés quirúrgico, mientras que la hiperglucemia expresa resistencia insulínica mediada por cortisol y catecolaminas. Debes evitar bolos masivos de solución salina 0.9 % para 'forzar' orina y controlar la glucemia con meta 140–180 mg/dL.",
                        },
                    },
                    {
                        "titulo": "Mediadores inflamatorios locales, SIRS, CARS e inmunoparálisis",
                        "rotulos": [
                            "DAMPs y citocinas",
                            "Cinética de IL-6 y PCR",
                            "Balance SIRS y CARS",
                            "Endotelio y coagulación",
                        ],
                        "puntos": [
                            "El daño celular mecánico y térmico libera patrones moleculares asociados al daño (DAMPs), como HMGB1, ADN mitocondrial y proteínas de choque térmico, que activan receptores tipo Toll en macrófagos y células dendríticas. Estas células secretan la tríada proinflamatoria temprana: factor de necrosis tumoral alfa (TNF-alfa), interleucina 1 beta (IL-1 beta) e interleucina 6 (IL-6), responsables de la fiebre, la vasodilatación capilar, la marginación leucocitaria y la síntesis hepática de reactantes de fase aguda.",
                            "Entre todas las citocinas, la IL-6 es el biomarcador que mejor se correlaciona cuantitativamente con la extensión del trauma quirúrgico, el grado de pérdida sanguínea y la duración de la intervención; sus niveles son sustancialmente menores en laparoscopía que en cirugía abierta. Esta señal estimula la producción hepática de proteína C reactiva (PCR) y fibrinógeno, mientras disminuye proteínas negativas de fase aguda como albúmina, prealbúmina y transferrina, invalidándolas como índices aislados de nutrición aguda.",
                            "De forma simultánea a la respuesta inflamatoria sistémica (SIRS) emerge la respuesta antiinflamatoria compensadora (CARS), liderada por IL-10, IL-4, antagonista del receptor de IL-1 y factor de crecimiento transformante beta. En condiciones ideales ambas fuerzas mantienen homeostasis y delimitan la inflamación al lecho operatorio; cuando predomina el SIRS surge disfunción orgánica múltiple temprana, y si predomina excesivamente el CARS se produce inmunoparálisis tardía con mayor riesgo de infecciones nosocomiales y sepsis secundaria.",
                            "A nivel microvascular, las citocinas y el complemento degradan el glucocálix endotelial, incrementan la permeabilidad capilar con fuga de albúmina al tercer espacio y exponen factor tisular sobre la superficie vascular. Esta tríada vincula inseparablemente la inflamación con la coagulación, generando estados protrombóticos venosos en el posoperatorio electivo o coagulopatía por consumo en el choque séptico y politrauma grave, lo cual justifica la tromboprofilaxis sistemática temprana.",
                        ],
                    },
                    {
                        "titulo": "Hipercatabolismo, dinámica de sustratos y balance nitrogenado",
                        "rotulos": [
                            "Glucógeno y lípidos",
                            "Proteólisis y glutamina",
                            "Balance nitrogenado",
                            "Pérdida magra clínica",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-respuesta-metabolica",
                            "Movilización de carbohidratos, lípidos y aminoácidos musculares durante la fase flow catabólica.",
                        ),
                        "puntos": [
                            "Durante las primeras 18 a 24 horas de ayuno quirúrgico se agotan por completo las reservas hepáticas de glucógeno, obligando al organismo a depender de la gluconeogénesis y la oxidación lipídica. La lipólisis acelerada moviliza ácidos grasos libres y glicerol hacia el hígado, cubriendo gran parte del gasto energético de tejidos periféricos; sin embargo, la hiperinsulinemia relativa del estrés quirúrgico frena parcialmente la cetogénesis adaptativa observada en el ayuno simple.",
                            "A diferencia del ayuno prolongado no estresado, el trauma quirúrgico mantiene una proteólisis esquelética intensa para suministrar alanina (sustrato principal de la gluconeogénesis hepática) y glutamina (combustible esencial de enterocitos, linfocitos y fibroblastos en la herida). Esta movilización acelerada de aminoácidos explica por qué un paciente quirúrgico pierde masa muscular con mucha mayor rapidez que un individuo sano en ayuno equivalente, incluso sin fiebre elevada ni sepsis evidente.",
                            "La magnitud del catabolismo proteico se estima clínicamente mediante el balance nitrogenado (ingesta de proteínas en gramos dividida entre 6.25, menos el nitrógeno ureico urinario de 24 horas más 4 gramos por pérdidas no urinarias). En cirugía electiva no complicada las pérdidas rondan 5 a 10 g de nitrógeno diarios, mientras que en sepsis abdominal, quemaduras mayores o politrauma pueden superar 20 a 30 g/día, equivalentes a destruir varios cientos de gramos de músculo esquelético cada jornada.",
                            "Una pérdida aguda de masa magra superior al 10 % compromete la inmunidad celular, la fuerza de la tos y la síntesis de colágena; pérdidas mayores al 20 % elevan drásticamente la tasa de neumonía, dehiscencia y fallo ventilatorio. Es fundamental recordar que durante la fase flow aguda no es posible revertir totalmente el catabolismo solo con calorías excesivas: la hiperalimentación provoca esteatosis hepática, hipercapnia e hiperglucemia, de modo que la meta es atenuar pérdidas mientras se corrige el foco agresor.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 70 kg en día 4 posoperatorio de laparotomía por peritonitis recibe 75 g/día de proteína y excreta 14 g/día de nitrógeno ureico urinario (UUN). Calcula su balance nitrogenado e interprétalo.",
                            "respuesta": "Nitrógeno ingerido = 75 / 6.25 = 12 g/día. Nitrógeno excretado total = UUN (14) + pérdidas fijas (4) = 18 g/día. Balance = 12 − 18 = −6 g/día (estado catabólico moderado que requiere optimizar aporte proteico hacia 1.5–2.0 g/kg/día y verificar control de foco).",
                        },
                    },
                    {
                        "titulo": "Evaluación clínica del estrés quirúrgico y detección de complicaciones tempranas",
                        "rotulos": [
                            "Trayectoria de PCR",
                            "Gasto energético real",
                            "Síntomas de alarma",
                            "Hipotermia y dolor",
                        ],
                        "puntos": [
                            "En el posoperatorio habitual la proteína C reactiva asciende rápidamente, alcanza un pico hacia las 48–72 horas y desciende de forma sostenida desde el cuarto día. Cuando la PCR permanece estancada en meseta o vuelve a elevarse por encima de 150 mg/L entre los días 3 y 5 —especialmente tras cirugía colorrectal o gastrointestinal—, posee un alto valor predictivo para detectar complicaciones infecciosas o fuga anastomótica incluso antes de manifestaciones sépticas floridas.",
                            "Las fórmulas predictivas clásicas como Harris-Benedict suelen sobreestimar el gasto energético en el paciente moderno operado bajo protocolos menos invasivos si se multiplican por factores de estrés exagerados. En la mayoría de cirugías electivas el gasto calórico real aumenta solo entre 10 y 20 %, reservándose incrementos mayores al 40–60 % para sepsis grave, politrauma severo o grandes quemados; siempre que exista disponibilidad en terapia intensiva, la calorimetría indirecta constituye el estándar de oro.",
                            "Los signos clínicos que rompen la curva esperada de recuperación deben evaluarse sistemáticamente antes de atribuirlos al trauma quirúrgico: taquicardia persistente mayor de 100 lpm sin dolor ni hipovolemia, taquipnea inexplicable, fiebre >38.3 °C después del día 2, disminución del volumen urinario refractaria a optimización, hiperglucemia de difícil control súbito o deterioro del estado mental. Esta combinación obliga a buscar sangrado oculto, neumonía, tromboembolia o sepsis intraabdominal.",
                            "La hipotermia inadvertida intraoperatoria (<36.0 °C) actúa como un potente amplificador silencioso del estrés: duplica la liberación de noradrenalina, genera escalofríos con aumentos de hasta 300 % en el consumo de oxígeno miocárdico, altera la función plaquetaria y multiplica el riesgo de infección de sitio quirúrgico. Prevenirla activamente mediante mantas de aire caliente forzado y fluidos entibiados forma parte esencial del control fisiológico desde la entrada al quirófano.",
                        ],
                    },
                    {
                        "titulo": "Modulación perioperatoria basada en evidencia y protocolos ERAS",
                        "rotulos": [
                            "Carbohidratos y ayuno",
                            "Mínima invasión",
                            "Analgesia multimodal",
                            "Nutrición y movilidad",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Blancos fisiológicos de los paquetes ERAS para atenuar inflamación, daño endotelial e hipercatabolismo.",
                        ),
                        "puntos": [
                            "Abandonar el ayuno tradicional desde medianoche constituye una de las medidas más sencillas y eficaces para modular el estrés: los líquidos claros se permiten hasta 2 horas antes y los sólidos ligeros hasta 6 horas en pacientes sin retraso del vaciamiento gástrico. La carga preoperatoria oral con carbohidratos complejos (bebida con maltodextrina 2–3 horas previas en no diabéticos) activa la vía anabólica insulínica, reduce sed, ansiedad y catabolismo muscular, y disminuye hasta 50 % la resistencia insulínica posoperatoria.",
                            "La elección del abordaje quirúrgico determina directamente la tormenta inflamatoria: la cirugía laparoscópica y mínimamente invasiva reduce el daño parietal, la desecación serosa, la liberación de IL-6 y PCR, el dolor posoperatorio y el tiempo de íleo paralítico. Paralelamente, evitar drenajes intracavitarios innecesarios, sondas nasogástricas profilácticas y manipulación visceral prolongada mantiene intactos los mecanismos locales de homeostasis abdominal y facilita la recuperación temprana del tránsito digestivo.",
                            "El bloqueo eficaz de la señal aferente nociceptiva mediante analgesia multimodal ahorradora de opioides —combinando paracetamol, AINE selectivos o no selectivos cuando no hay contraindicación renal/anastomótica, bloqueo regional (TAP, bloqueo de vaina de rectos o epidural torácica en incisiones mayores) y lidocaína intravenosa en escenarios protocolizados— atenúa drásticamente la liberación de cortisol y catecolaminas. Además reduce náusea, depresión respiratoria, íleo y tiempos de estancia hospitalaria.",
                            "Cerrar el ciclo ERAS exige reiniciar la vía oral y la deambulación asistida de forma temprana (idealmente en las primeras 24 horas), mantener normotermia y evitar el exceso de líquidos intravenosos. En conjunto, estas intervenciones actúan sinérgicamente para acortar la fase flow catabólica, preservar la función inmune celular, acelerar el regreso a la autonomía física y disminuir entre un 30 y 50 % las complicaciones globales en cirugía general mayor.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen comparativo: Fases de la respuesta metabólica al trauma",
                    "columnas": ["Fase", "Ventana temporal", "Perfil hormonal y metabólico", "Prioridad clínica del R1"],
                    "filas": [
                        ["Ebb (choque/descenso)", "0–48 h", "Gasto energético bajo, catecolaminas altas, vasoconstricción", "Reanimación dirigida, normotermia, evitar sobrealimentación"],
                        ["Flow (catabólica)", "48 h – semanas", "Gasto energético alto, cortisol/glucagón, proteólisis e hiperglucemia", "Control glucémico 140–180 mg/dL, proteína adecuada, descartar foco"],
                        ["Anabólica (recuperación)", "Resolución del estrés", "Insulina/IGF-1 recuperadas, balance nitrogenado positivo", "Aporte calórico-proteico sostenido y rehabilitación física"],
                    ],
                },
                "banderas_rojas": [
                    "Atribuir taquicardia sostenida >100 lpm, hipotensión, taquipnea o acidosis láctica del día 2–5 a la 'respuesta normal al trauma' sin descartar sangrado o sepsis.",
                    "Sobrecargar con bolos repetidos de NaCl 0.9 % ante oliguria leve fisiológica del día 1 mediada por ADH y aldosterona.",
                    "Usar albúmina o prealbúmina aisladas para diagnosticar desnutrición en pleno pico de fase aguda inflamatoria.",
                    "Mantener ayuno prolongado innecesario >48–72 h o glucemias sostenidas >200 mg/dL que multiplican el riesgo infeccioso.",
                ],
                "perlas": [
                    "La IL-6 es el mejor marcador cuantitativo de la magnitud del trauma quirúrgico y es sustancialmente menor en laparoscopía que en cirugía abierta.",
                    "Durante la fase flow, la albúmina cae como reactante negativo de fase aguda por redistribución y fuga capilar, no solo por falta de proteína dietética.",
                    "El balance nitrogenado negativo no se corrige con sobrealimentación calórica: la meta inicial es aportar proteína suficiente y eliminar el estímulo inflamatorio.",
                    "Una carga oral preoperatoria de carbohidratos 2 h antes de la inducción reduce hasta a la mitad la resistencia insulínica posoperatoria.",
                    "La analgesia regional y multimodal no solo alivia dolor: bloquea la vía aferente nociceptiva que enciende el eje HHA y la hiperglucemia.",
                    "Si la PCR no desciende o vuelve a subir después del día 3–4 posoperatorio, busca activamente una complicación séptica o fuga anastomótica.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos Cirugía General R1 explorando el motor biológico de cada paciente operado: cómo el organismo reacciona a la incisión quirúrgica mediante las fases ebb y flow, hormonas contrarreguladoras, citocinas y cómo los protocolos ERAS te permiten domar esa respuesta.",
                "puentes": [
                    "Primero tracemos el mapa temporal entre las fases ebb, flow y anabólica para no confundir fisiología esperada con complicación temprana.",
                    "Ahora descendamos al eje neuroendocrino: por qué el cortisol, las catecolaminas y la ADH generan hiperglucemia y oliguria transitoria.",
                    "Revisemos la cascada inflamatoria local y sistémica: citocinas IL-1, IL-6, TNF-alfa, reactantes de fase aguda y el delicado equilibrio SIRS/CARS.",
                    "En cuarto lugar cuantificaremos el hipercatabolismo muscular, la pérdida de glutamina y el cálculo práctico del balance nitrogenado.",
                    "Después veremos cómo vigilar la curva real de recuperación mediante signos de alarma, PCR seriada y prevención de hipotermia.",
                    "Cerraremos integrando cada intervención perioperatoria ERAS capaz de reducir la resistencia insulínica y acelerar la recuperación quirúrgica.",
                ],
                "cierre": "Cuando entiendes la respuesta metabólica al trauma dejas de tratar números sueltos en la hoja de enfermería y comienzas a modular la biología de tu paciente desde antes de la primera incisión.",
            },
            "tarjetas": [
                card("En la respuesta metabólica al trauma, ¿qué caracteriza fisiológicamente a la fase ebb (0–48 h)?", "Hipometabolismo protector con descenso del gasto energético, gasto cardiaco y temperatura, vasoconstricción periférica y activación de catecolaminas/SRAA para preservar perfusión vital."),
                card("¿Qué caracteriza a la fase flow o hipermetabólica tras el trauma quirúrgico?", "Aumento del gasto energético, consumo de oxígeno, gasto cardiaco, fiebre mediada por citocinas, hiperglucemia por resistencia insulínica y proteólisis acelerada."),
                card("¿Cuál es el principal mecanismo que produce hiperglucemia perioperatoria en pacientes no diabéticos?", "Resistencia periférica a la insulina (menor translocación de GLUT-4) sumada a gluconeogénesis y glucogenólisis estimuladas por cortisol, adrenalina, glucagón y citocinas."),
                card("¿Por qué un paciente operado suele presentar oliguria relativa e hiponatremia leve durante las primeras 24 horas?", "Por liberación fisiológica de ADH y activación del eje SRAA inducidas por dolor y estrés quirúrgico, que retienen agua libre y sodio."),
                card("¿Qué citocina proinflamatoria se correlaciona mejor con la magnitud del daño tisular quirúrgico?", "La interleucina 6 (IL-6), cuyos niveles estimulan la síntesis hepática de PCR y resultan significativamente menores en abordajes laparoscópicos."),
                card("¿Cuál es la función de la respuesta CARS (IL-10, IL-4, TGF-beta) durante el estrés quirúrgico?", "Contrarrestar la inflamación sistémica excesiva (SIRS); sin embargo, un predominio desbalanceado del CARS induce inmunoparálisis y mayor riesgo de sepsis tardía."),
                card("¿Por qué no deben usarse la albúmina ni la prealbúmina aisladas para diagnosticar desnutrición aguda en el posoperatorio temprano?", "Porque son reactantes negativos de fase aguda cuya concentración sérica cae por redistribución endotelial, fuga capilar e inhibición hepática mediada por citocinas."),
                card("¿Qué papel cumplen los aminoácidos alanina y glutamina liberados del músculo esquelético en la fase flow?", "La alanina sirve como sustrato principal para la gluconeogénesis hepática y la glutamina nutre enterocitos, linfocitos y fibroblastos en reparación."),
                card("¿Cómo se calcula el balance nitrogenado práctico de 24 horas en un paciente quirúrgico?", "(Gramos de proteína ingerida / 6.25) − (Nitrógeno ureico urinario de 24 h + 4 g de pérdidas no urinarias)."),
                card("¿Qué patrón evolutivo de la proteína C reactiva (PCR) alerta sobre una posible complicación infecciosa o fuga anastomótica?", "Una PCR que permanece en meseta o vuelve a elevarse (>150 mg/L) entre los días 3 y 5 posoperatorios en vez de descender tras el pico de las 48–72 h."),
                card("¿Qué efecto metabólico clave produce la carga oral preoperatoria de carbohidratos complejos 2 horas antes de la cirugía electiva?", "Activa la señalización insulínica antes de la incisión, atenúa el catabolismo proteico y reduce hasta en ~50 % la resistencia insulínica posoperatoria."),
                card("¿Cuál es la meta glucémica perioperatoria recomendada para equilibrar prevención de infecciones e hipoglucemia en cirugía general?", "Habitualmente 140–180 mg/dL (siempre evitando elevaciones sostenidas >200 mg/dL y también metas estrictas <110 mg/dL)."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 61 años sometido a hemicolectomía abierta presenta a las 12 horas del evento disminución leve del gasto energético, vasoconstricción periférica, oliguria de 0.4 mL/kg/h y glucemia de 178 mg/dL con presión arterial estable. ¿En qué fase de la respuesta metabólica se encuentra?",
                    [
                        "Fase ebb (descenso/hipometabolismo protector temprano)",
                        "Fase anabólica tardía de consolidación tisular",
                        "Fase flow crónica con hipermetabolismo máximo",
                        "Síndrome de realimentación hiperosmolar",
                    ],
                    0,
                    "Las primeras 24–48 horas corresponden a la fase ebb, dominada por hipometabolismo protector, activación simpática/ADH y conservación de perfusión vital.",
                ),
                preg(
                    "¿Cuál de las siguientes hormonas contrarreguladoras actúa de forma más sostenida durante días para inducir resistencia periférica a la insulina y proteólisis muscular esquelética tras una cirugía mayor?",
                    [
                        "Insulina pancreática exógena",
                        "Cortisol plasmático liberado por el eje HHA",
                        "Calcitonina tiroidea",
                        "Eritropoyetina renal",
                    ],
                    1,
                    "El cortisol bloquea la captación de glucosa dependiente de GLUT-4, potencia la gluconeogénesis y sostiene la proteólisis muscular durante la fase flow.",
                ),
                preg(
                    "Comparando una colecistectomía laparoscópica frente a una colecistectomía abierta electiva, ¿qué biomarcador inflamatorio reflejará con mayor fidelidad la menor magnitud del trauma tisular en el abordaje mínimamente invasivo?",
                    [
                        "Concentración sérica de bilirrubina indirecta",
                        "Nivel basal de hemoglobina glucosilada",
                        "Concentración plasmática de interleucina 6 (IL-6)",
                        "Actividad sérica de colinesterasa plasmática",
                    ],
                    2,
                    "La IL-6 es la citocina cuya elevación cuantitativa se correlaciona de forma más estrecha con la magnitud del trauma quirúrgico y la síntesis posterior de PCR.",
                ),
                preg(
                    "Un paciente de 70 kg en su día 3 posoperatorio de laparotomía por sepsis abdominal recibe 87.5 g de proteína al día y su nitrógeno ureico urinario (UUN) de 24 h es de 16 g. ¿Cuál es su balance nitrogenado estimado?",
                    [
                        "+6 g/día (anabolismo franco)",
                        "0 g/día (equilibrio nitrogenado exacto)",
                        "+2 g/día (recuperación proteica)",
                        "−6 g/día (estado catabólico moderado)",
                    ],
                    3,
                    "N ingerido = 87.5 / 6.25 = 14 g. N excretado = 16 + 4 = 20 g. Balance = 14 − 20 = −6 g/día, indicando catabolismo proteico.",
                ),
                preg(
                    "En el día 2 posoperatorio de cirugía abdominal mayor, una albúmina sérica de 2.4 g/dL (previa de 3.9 g/dL) en un paciente hemodinámicamente estable indica principalmente:",
                    [
                        "Reactante negativo de fase aguda con redistribución por aumento de permeabilidad capilar e inflamación",
                        "Desnutrición proteico-calórica crónica irreversible de al menos seis meses",
                        "Indicación absoluta de transfundir albúmina humana al 25 % para mejorar cicatrización",
                        "Hepatitis fulminante aguda por anestésicos inhalados",
                    ],
                    0,
                    "Durante el estrés agudo la albúmina cae rápido por fuga capilar y repriorización hepática hacia reactantes positivos (PCR, fibrinógeno), no por pérdida nutricional súbita.",
                ),
                preg(
                    "¿Cuál de las siguientes intervenciones preoperatorias en un paciente no diabético sometido a colectomía electiva ha demostrado reducir significativamente la resistencia insulínica posoperatoria?",
                    [
                        "Ayuno estricto absoluto de sólidos y líquidos durante 14 horas previas",
                        "Carga oral de carbohidratos complejos (maltodextrina) 2 horas antes de la inducción anestésica",
                        "Administración profiláctica de dexametasona a dosis inmunosupresoras altas durante 7 días",
                        "Infusión continua de dopamina en dosis renal desde el ingreso",
                    ],
                    1,
                    "La carga preoperatoria de carbohidratos activa vías anabólicas insulínicas y puede reducir hasta en ~50 % la resistencia insulínica posoperatoria dentro de ERAS.",
                ),
                preg(
                    "Un paciente operado de resección colorrectal electiva mostró PCR de 110 mg/L en el día 2, pero en el día 4 presenta PCR de 215 mg/L, FC 108 lpm y discreto íleo. ¿Cuál es la conducta clínica más apropiada?",
                    [
                        "Tranquilizar al equipo porque la PCR normalmente alcanza su pico máximo en el día 7",
                        "Administrar un bolo de esteroide para suprimir la respuesta inflamatoria quirúrgica",
                        "Sospechar activamente complicación infecciosa o fuga anastomótica e iniciar reevaluación clínica e imagen dirigida (TC con contraste)",
                        "Suspender la vigilancia y programar alta temprana con analgésicos orales",
                    ],
                    2,
                    "Una PCR ascendente o persistentemente >150 mg/L entre los días 3 y 5 obliga a descartar fuga anastomótica o infección intraabdominal antes de un deterioro séptico grave.",
                ),
                preg(
                    "¿Qué efecto fisiopatológico adverso provoca directamente la hipotermia intraoperatoria inadvertida (<36.0 °C) sobre la respuesta al trauma?",
                    [
                        "Suprime la liberación de catecolaminas y protege al miocardio de isquemia",
                        "Reduce el consumo tisular de oxígeno al despertar y mejora la agregación plaquetaria",
                        "Elimina por completo el riesgo de infección del sitio quirúrgico",
                        "Eleva catecolaminas, genera escalofríos con alto consumo de O2, deteriora coagulación y aumenta ISQ",
                    ],
                    3,
                    "La hipotermia dispara una descarga adrenérgica intensa, duplica el consumo de oxígeno con escalofríos, induce coagulopatía funcional e incrementa la tasa de ISQ.",
                ),
            ],
            "caso": {
                "titulo": "Pase de visita R1: respuesta al trauma frente a complicación temprana",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 64 años en su día 1 posoperatorio de hemicolectomía derecha laparoscópica. Está sin dolor intenso, PA 122/74 mmHg, FC 84 lpm, temperatura 37.3 °C, diuresis de 0.42 mL/kg/h en las últimas 4 horas y glucemia capilar de 194 mg/dL (sin antecedente de diabetes). ¿Cuál es tu interpretación inicial?",
                        "opciones": [
                            {"t": "Diagnóstico inmediato de choque séptico por fuga anastomótica y solicitud de reexploración urgente", "ok": False, "ir": "n1", "fb": "Prematuro: PA normal, FC 84 lpm y ausencia de fiebre o signos peritoneales descartan de momento choque séptico; es un perfil compatible con fase ebb/estrés temprano."},
                            {"t": "Respuesta fisiológica temprana esperada (ADH/SRAA y resistencia insulínica leve); evitar sobrecarga hídrica y mantener vigilancia con meta glucémica 140–180 mg/dL", "ok": True, "ir": "n2", "fb": "Correcto: distingues la oliguria y la hiperglucemia transitorias del estrés quirúrgico de una complicación inminente."},
                            {"t": "Indicar 3 litros de solución salina 0.9 % en bolo rápido para alcanzar diuresis >2 mL/kg/h", "ok": False, "ir": "n1", "fb": "Contraproducente: la sobrehidratación con NaCl 0.9 % induce acidosis hiperclorémica, edema intestinal e íleo posoperatorio."},
                        ],
                    },
                    "n2": {
                        "texto": "Para modular la respuesta catabólica y cumplir con el protocolo ERAS, la paciente despierta bien, sin náuseas ni distensión abdominal. ¿Qué conjunto de medidas indicas durante las primeras 24 horas?",
                        "opciones": [
                            {"t": "Ayuno absoluto por 5 días con sonda nasogástrica profiláctica y analgesia exclusivamente con morfina IV", "ok": False, "ir": "n2", "fb": "Estas prácticas tradicionales agravan la resistencia insulínica, perpetúan el íleo y retrasan la recuperación."},
                            {"t": "Analgesia multimodal ahorradora de opioides, dieta líquida/blanda temprana según tolerancia, movilización asistida y normotermia", "ok": True, "ir": "n3", "fb": "Excelente aplicación ERAS: atenúas el eje HHA, proteges la masa muscular y favoreces el retorno rápido del tránsito intestinal."},
                            {"t": "Inicio inmediato de nutrición parenteral total hipercalórica (40 kcal/kg/día) para revertir el balance nitrogenado", "ok": False, "ir": "n2", "fb": "Peligroso: la sobrealimentación parenteral en fase aguda provoca hiperglucemia, esteatosis e infecciones cuando el intestino funciona."},
                        ],
                    },
                    "n3": {
                        "texto": "En el día 4 posoperatorio la evolución cambia: aparece FC 112 lpm, fiebre de 38.4 °C, ausencia de tolerancia oral y una PCR que subió de 98 mg/L (día 2) a 218 mg/L (día 4). ¿Cuál es tu decisión prioritaria?",
                        "opciones": [
                            {"t": "Descartar la elevación de PCR porque es una reacción fisiológica normal hasta la segunda semana", "ok": False, "ir": "n3", "fb": "Error crítico: la PCR debe descender tras las 48–72 h; un repunte >150–200 mg/L con taquicardia alerta sobre complicación intraabdominal."},
                            {"t": "Prescribir únicamente paracetamol programado y revalorar en 72 horas sin estudios adicionales", "ok": False, "ir": "n3", "fb": "Retrasar el diagnóstico de una posible fuga anastomótica o absceso aumenta dramáticamente la mortalidad."},
                            {"t": "Reconocer desviación de la curva fisiológica, sospechar complicación séptica/fuga anastomótica y escalar de inmediato con TC abdominopélvica contrastada y evaluación del equipo quirúrgico", "ok": True, "ir": "fin", "fb": "Decisión segura y oportuna: diferenciaste con precisión la respuesta metabólica esperada de una alerta real de sepsis abdominal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste fisiología ebb/flow, modulación ERAS y vigilancia objetiva por PCR para manejar de manera segura el posoperatorio temprano.",
                    },
                },
            },
            "guias": [
                {"nombre": "ERAS Society — Guidelines for Perioperative Care in Elective Colorectal Surgery (Gustafsson UO et al., World J Surg)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30727067/"},
                {"nombre": "ESPEN Practical Guideline: Clinical Nutrition in Surgery (Weimann A et al., Clin Nutr)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34242915/"},
                {"nombre": "ADA — Standards of Care in Diabetes: Perioperative & Hospital Glycemic Management", "anio": 2024, "url": "https://diabetesjournals.org/care/article/47/Supplement_1/S295/153946/16-Diabetes-Care-in-the-Hospital-Standards-of-Care"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b1-cicatrizacion-heridas-avanzado",
            "numero": 2,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Cicatrización de heridas y cuidado avanzado de heridas",
            "subtitulo": "Fases de cicatrización, cierre primario/secundario/terciario, factores de dehiscencia y manejo moderno de heridas crónicas (TIME y TPN)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Hemostasia-inflamación-proliferación-remodelación, tipos de cierre, dehiscencia y marco TIME con terapia de presión negativa",
            "preguntaInicial": "Un paciente diabético descompensado, posoperado de laparotomía media hace 7 días, presenta salida súbita de líquido asalmonado abundante por la herida quirúrgica al toser: ¿cómo reconoces la dehiscencia fascial aguda, qué factores biológicos la propiciaron y cómo decides entre cierre primario, terciario o terapia de presión negativa?",
            "resumen": {
                "intro": "Toda operación quirúrgica culmina en la creación y reparación controlada de una herida cuya evolución determina directamente el éxito clínico, la estética y la incidencia de complicaciones mayores como infección, evisceración o hernia incisional. Comprender la biología celular de la cicatrización —desde la agregación plaquetaria hasta la remodelación del colágeno— permite al cirujano seleccionar el momento y el tipo de cierre ideales, corregir factores sistémicos de riesgo antes de operar y aplicar terapias avanzadas como el marco TIME y la terapia de presión negativa cuando una herida se estanca o se torna crónica.",
                "secciones": [
                    {
                        "titulo": "Fases biológicas superpuestas de la cicatrización cutánea y fascial",
                        "rotulos": [
                            "Hemostasia (min–h)",
                            "Inflamación (d 1–4)",
                            "Proliferación (d 4–21)",
                            "Remodelación (meses)",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-cicatrizacion",
                            "Cronología biológica de las cuatro fases de cicatrización, tipos de cierre y cuidado avanzado TIME.",
                        ),
                        "puntos": [
                            "La hemostasia ocurre en minutos y horas tras la incisión: la vasoconstricción arteriolar, la activación plaquetaria con tapón de fibrina y la liberación de PDGF, TGF-beta y FGF detienen el sangrado y crean un andamiaje provisional para la migración de células inflamatorias y reparadoras.",
                            "La fase inflamatoria (días 1–4) está dominada inicialmente por neutrófilos que fagocitan bacterias y detritos celulares. Hacia las 48–72 horas los monocitos maduran a macrófagos activados, células indispensables para pasar a la reparación porque coordinan angiogénesis, eliminan detritos y reclutan fibroblastos locales.",
                            "La fase proliferativa (días 4–21) integra cuatro procesos: fibroplasia con síntesis de colágena tipo III, angiogénesis dependiente de VEGF, reepitelización centrípeta de queratinocitos desde los bordes y anexos, y contracción de la herida mediada por miofibroblastos en heridas abiertas.",
                            "La remodelación inicia hacia la tercera semana y dura meses o hasta un año: metaloproteinasas sustituyen colágena tipo III por colágena tipo I paralela a las líneas de tensión. Una cicatriz madura alcanza solo ~80 % de la fuerza tensil normal (~20 % a 3 semanas y ~50 % a 6 semanas).",
                        ],
                    },
                    {
                        "titulo": "Tipos de cierre quirúrgico: primario, secundario y terciario",
                        "rotulos": [
                            "Cierre primario",
                            "Cierre secundario",
                            "Primario diferido",
                            "Selección práctica",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Técnica de sutura sin tensión y eversión de bordes en el cierre quirúrgico primario y de heridas complejas.",
                        ),
                        "puntos": [
                            "El cierre primario aproxima de inmediato los bordes con suturas, grapas o adhesivos en heridas limpias o limpias-contaminadas sin tensión ni espacio muerto. Minimiza granulación, acelera la reepitelización en 48 horas y produce la cicatriz más estrecha y funcional.",
                            "El cierre secundario deja la herida abierta para granular, contraerse y reepitelizarse desde la profundidad. Es el estándar seguro en abscesos drenados, heridas sucias o pérdidas extensas de tejido donde cerrar atraparía bacterias y provocaría sepsis local, aunque tarda más tiempo.",
                            "El cierre terciario (primario diferido) mantiene abierta inicialmente una herida contaminada tras desbridamiento e irrigación, usando curaciones húmedas o presión negativa durante 4 a 5 días hasta que remiten edema y carga bacteriana, para luego aproximarla quirúrgicamente con seguridad.",
                            "En laparotomías muy contaminadas suele cerrarse herméticamente la fascia con técnica reforzada y dejar la piel abierta para cierre terciario o bajo presión negativa incisional. Respetar los principios de Halsted —manejo atraumático, hemostasia y cero espacio muerto— es tan decisivo como el hilo elegido.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 48 años posoperado de laparotomía por peritonitis fecal debida a perforación colónica. Cerraste la fascia de forma segura; ¿qué modalidad de cierre cutáneo eliges para reducir al máximo la infección y absceso de pared?",
                            "respuesta": "Evita el cierre primario hermético convencional de la piel (riesgo de ISQ >30–40 %). Elige cierre terciario (primario diferido) tras 4–5 días de curaciones o terapia de presión negativa, o bien cierre por segunda intención con vigilancia estrecha de la granulación.",
                        },
                    },
                    {
                        "titulo": "Factores locales y sistémicos que alteran la cicatrización",
                        "rotulos": [
                            "Hipoxia e infección",
                            "Nutrición y glucemia",
                            "Fármacos críticos",
                            "Radioterapia y tabaco",
                        ],
                        "puntos": [
                            "La causa local más frecuente de retraso en la cicatrización es la infección bacteriana, ya que los microorganismos prolongan la fase inflamatoria, compiten por oxígeno y glucosa, liberan toxinas y elevan las metaloproteinasas que destruyen la matriz extracelular y el colágeno recién formado. Junto a ella, la hipoxia tisular local —por tensión excesiva de las suturas, hematomas, seromas o enfermedad arterial periférica— bloquea la hidroxilación de prolina y lisina, indispensable para ensamblar colágena estable.",
                            "A nivel sistémico, la desnutrición proteico-calórica, la hipoalbuminemia crónica, el déficit de vitamina C (escorbuto subclínico que impide la hidroxilación del colágeno), la deficiencia de zinc y la deficiencia de hierro comprometen severamente la fibroplasia y la fuerza de la herida. Del mismo modo, la hiperglucemia persistente mayor de 180–200 mg/dL deteriora la función leucocitaria, induce microangiopatía y genera productos finales de glicación avanzada que endurecen y fragilizan los tejidos reparadores.",
                            "El uso crónico de corticosteroides sistémicos inhibe la quimiotaxis de macrófagos, la proliferación de fibroblastos y la epitelización; en pacientes con tratamiento prolongado, la administración de vitamina A (25,000 UI/día por tiempo limitado bajo supervisión médica) puede contrarrestar parcialmente este efecto adverso. Otros fármacos relevantes son los quimioterapéuticos antiproliferativos, los inhibidores de mTOR (sirolimus, everolimus) y los antiangiogénicos como bevacizumab, que obligan a planificar ventanas seguras antes de cirugías electivas.",
                            "El tabaquismo actúa como enemigo silencioso de cada fase mediante vasoconstricción mediada por nicotina, monóxido de carbono que reduce el transporte de oxígeno y alteración plaquetaria e inmunológica; suspenderlo idealmente 4 a 8 semanas antes reduce drásticamente las complicaciones de herida. Asimismo, los tejidos previamente irradiados presentan endarteritis obliterante, hipocelularidad y fibrosis progresiva que elevan el riesgo de necrosis de bordes y exigen colgajos vascularizados cuando requieren reconstrucción mayor.",
                        ],
                    },
                    {
                        "titulo": "Dehiscencia fascial aguda, evisceración y cicatrización patológica",
                        "rotulos": [
                            "Riesgo y técnica 4:1",
                            "Signo asalmonado",
                            "Manejo de evisceración",
                            "Queloides e hipertrófica",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-cicatrizacion",
                            "Factores preventivos de dehiscencia fascial, reconocimiento de evisceración y diferencias cicatrizales.",
                        ),
                        "puntos": [
                            "La dehiscencia fascial aguda es la separación de los planos aponeuróticos profundos en el posoperatorio temprano, habitualmente entre los días 5 y 10 cuando la sutura pierde fuerza o el tejido cede ante una presión intraabdominal elevada (tos, distensión, vómito o íleo). Sus principales determinantes prevenibles son la infección profunda, la hipoproteinemia y los errores técnicos: usar una relación longitud de sutura a longitud de herida menor de 4:1 o dar puntos demasiado apretados que estrangulan el borde fascial.",
                            "El signo clínico patognomónico de alerta es la salida repentina de abundante líquido serosanguinolento claro o 'asalmonado' (con apariencia de agua de lavado de carne) a través de la incisión, con frecuencia precedida por sensación de desgarro tras un esfuerzo respiratorio. Ante este hallazgo nunca se debe minimizar ni colocar solo un apósito compresivo: debe explorarse la integridad fascial con técnica estéril para distinguir una simple abertura cutánea de una dehiscencia aponeurótica completa.",
                            "Si se confirma evisceración (protrusión de asas o epiplón fuera de la cavidad abdominal), constituye una emergencia quirúrgica: cubre inmediatamente el contenido con compresas tibias estériles empapadas en solución salina, no fuerces la reducción a ciegas en la cama, inicia antibióticos de amplio espectro, descomprime el estómago con sonda nasogástrica y traslada al paciente a quirófano para lavado, reevaluación intestinal y reparación fascial reforzada o cierre temporal con terapia de presión negativa.",
                            "En el extremo opuesto de la reparación se encuentran la cicatriz hipertrófica y el queloide. La cicatriz hipertrófica permanece estrictamente confinada a los límites originales de la incisión, aparece pronto y suele aplanarse parcialmente con el tiempo, láminas de silicona o compresión; el queloide desborda los márgenes anatómicos originales como un tumor fibroso benigno denso, predomina en fototipos oscuros, hombros, esternón y lóbulo auricular, y suele requerir corticoides intralesionales antes o junto con terapias combinadas para evitar recurrencia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la guardia avisan que un paciente en día 6 posoperatorio de laparotomía media tiene el apósito empapado de líquido asalmonado abundante tras un acceso de tos. Al retirar la gasa observas separación de 4 cm de la piel pero aún no hay asas expuestas. ¿Cuál es tu paso inmediato?",
                            "respuesta": "Sospecha dehiscencia fascial aguda. Con guantes estériles palpa suavemente el fondo para verificar integridad de la fascia, aplica curación húmeda tibia estéril y faja abdominal suave, deja en ayuno con reanimación y notifica al cirujano titular para reexploración/reparación fascial oportuna.",
                        },
                    },
                    {
                        "titulo": "Heridas crónicas, biopelículas y preparación del lecho con marco TIME",
                        "rotulos": [
                            "Definición y biopelícula",
                            "T: Tejido y desbridar",
                            "I y M: Infección/humedad",
                            "E: Bordes de la herida",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Integración entre desbridamiento quirúrgico del lecho, control de humedad y preparación de bordes.",
                        ),
                        "puntos": [
                            "Una herida se considera crónica cuando no logra progresar a través de las fases ordenadas de cicatrización en un plazo aproximado de 4 a 12 semanas, quedando atrapada en una inflamación perpetua con exceso de proteasas y citocinas destructivas. Hasta en un 60 a 80 % de las úlceras crónicas existen biopelículas (biofilms): comunidades bacterianas encapsuladas en matriz extracelular protectora altamente resistentes tanto a los antibióticos sistémicos como a la respuesta inmune del huésped.",
                            "El marco estructurado TIME sistematiza la preparación del lecho de la herida antes de considerar cualquier cobertura definitiva. La letra T (Tissue/Tejido) exige eliminar tejido necrótico, esfacelos y biopelícula mediante desbridamiento cortante/quirúrgico (el método más rápido y eficaz cuando no existe isquemia seca sin revascularizar), autolítico con hidrogeles, enzimático o mecánico selectivo; la única excepción clásica para no desbridar agresivamente es una escara seca estable de talón en isquemia crítica arterial no revascularizada.",
                            "La letra I (Inflammation/Infection) diferencia colonización normal de infección clínica (eritema en expansión, dolor creciente, exudado purulento, edema y mal olor); la colonización crítica o biopelícula se combate con desbridamiento repetido y antimicrobianos tópicos (plata, yodo cadexómero o polihexanida), reservando antibióticos sistémicos para celulitis circundante o sepsis. La letra M (Moisture/Humedad) busca el equilibrio: un lecho excesivamente húmedo macera los bordes y uno demasiado seco mata las células migratorias.",
                            "La letra E (Edge/Bordes) evalúa si el epitelio avanza de manera centrípeta desde márgenes planos y viables; bordes enrollados (epíbole), hiperqueratósicos o socavados impiden la reepitelización y requieren reavivado quirúrgico, descarga mecánica (como en el pie diabético) o terapias biológicas avanzadas. Además, toda úlcera crónica exige tratar su causa primaria —compresión elástica en insuficiencia venosa, revascularización en arteriopatía o descarga de presión en úlceras por decúbito— porque ningún apósito cura una causa mecánica o vascular sin resolver.",
                        ],
                    },
                    {
                        "titulo": "Selección racional de apósitos y terapia de presión negativa (TPN)",
                        "rotulos": [
                            "Familia de apósitos",
                            "Mecanismo de la TPN",
                            "Indicaciones ideales",
                            "Contraindicaciones clave",
                        ],
                        "puntos": [
                            "La elección del apósito debe guiarse por el volumen de exudado, la presencia de infección y la fase del lecho: las películas transparentes y los hidrocoloides son útiles en heridas limpias con exudado escaso; los hidrogeles aportan humedad a escaras secas; los alginatos y las hidrofibras gelifican y absorben grandes volúmenes en heridas profundas muy exudativas; y las espumas de poliuretano amortiguan y retienen exudado moderado a abundante protegiendo la piel perilesional.",
                            "La terapia de presión negativa (TPN o VAC) aplica succión continua o intermitente (habitualmente entre −75 y −125 mmHg) a través de una esponja porosa sellada herméticamente. Sus cuatro mecanismos sinérgicos incluyen macrodeformación (aproxima los bordes y reduce el área de la herida), microdeformación celular (estimula proliferación de fibroblastos y angiogénesis), evacuación continua de exudado proinflamatorio con bacterias y estabilización mecánica del edema intersticial periférico.",
                            "Las indicaciones quirúrgicas mejor respaldadas abarcan heridas complejas postraumáticas o dehiscencias abiertas limpias, abdomen abierto en control de daños, pie diabético posdesbridamiento bien perfundido, preparación de lechos antes de injertos de piel e incisiones quirúrgicas cerradas de muy alto riesgo para reducir infección y seroma (TPN incisional cerrada). En heridas cavitarias se recomienda reevaluar y recambiar el sistema cada 48 a 72 horas para vigilar el progreso de la granulación.",
                            "Las contraindicaciones absolutas de la TPN son críticas para la seguridad del paciente: nunca se aplica directamente sobre tejido necrótico sin desbridar, osteomielitis no tratada, neoplasia maligna activa en el lecho (estimula angiogénesis tumoral), fístulas no exploradas ni vasos sanguíneos, nervios, órganos o anastomosis expuestas sin una capa intermedia de protección no adherente. Ante sangrado activo abundante o coagulopatía no corregida debe suspenderse hasta lograr hemostasia segura.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida: selección de apósito según características del lecho",
                    "columnas": ["Tipo de apósito", "Característica del lecho", "Precaución o contraindicación"],
                    "filas": [
                        ["Hidrogel", "Seco, esfacelo/necrosis leve sin exudado", "No usar en heridas muy exudativas (macera)"],
                        ["Hidrocoloide / Película", "Limpio, exudado escaso, superficial", "Evitar en infección activa o cavidades profundas"],
                        ["Alginato / Hidrofibra", "Exudado abundante, cavitado o sangrante leve", "Requiere apósito secundario; no usar en lecho seco"],
                        ["Espuma de poliuretano", "Exudado moderado a abundante, granulación", "Vigilar sellado y saturación perilesional"],
                        ["TPN (−75 a −125 mmHg)", "Heridas extensas, dehiscencia limpia, abdomen abierto", "Contraindicada en tumor activo, necrosis o vaso expuesto"],
                    ],
                },
                "banderas_rojas": [
                    "Ignorar salida súbita de líquido asalmonado abundante por una incisión de laparotomía entre los días 5 y 10 (dehiscencia fascial hasta demostrar lo contrario).",
                    "Intentar cerrar de forma primaria una herida sucia, absceso drenado o peritonitis fecal atrapando carga bacteriana profunda.",
                    "Colocar terapia de presión negativa directamente sobre vasos mayores expuestos, anastomosis intestinal o tumor residual maligno.",
                    "Desbridar agresivamente una escara seca intacta del talón en un paciente con isquemia arterial crítica sin revascularización previa.",
                ],
                "perlas": [
                    "Los macrófagos son la célula irremplazable de la cicatrización: dirigen la transición de inflamación hacia angiogénesis y fibroplasia.",
                    "Una cicatriz quirúrgica madura alcanza alrededor del 80 % de la fuerza tensil original; por ello la técnica fascial sin tensión (relación 4:1) es crucial.",
                    "El drenaje asalmonado abundante por una herida abdominal no es 'seroma benigno': exige descartar dehiscencia fascial aguda.",
                    "La vitamina A puede revertir parcialmente el efecto inhibidor de los corticosteroides crónicos sobre la cicatrización.",
                    "En heridas crónicas con biopelícula, ningún antibiótico sistémico sustituye al desbridamiento cortante repetido del lecho.",
                    "La diferencia cardinal del queloide frente a la cicatriz hipertrófica es que el queloide invade y rebasa los bordes originales de la herida.",
                ],
            },
            "guion": {
                "entrada": "Una cirugía impecable también se mide en cómo cierra y sana su herida. En este tema dominarás la biología celular de las cuatro fases de cicatrización, elegirás el tipo de cierre correcto, prevendrás la dehiscencia fascial y aplicarás manejo avanzado TIME y presión negativa.",
                "puentes": [
                    "Empecemos por recorrer el calendario biológico de hemostasia, inflamación, proliferación y remodelación hasta la colágena tipo I.",
                    "Con esa base, comparemos cierre primario, secundario y terciario para no cerrar jamás una herida contaminada.",
                    "Luego identificaremos qué factores locales y sistémicos bloquean la reparación: infección, hipoxia, esteroides, tabaco y desnutrición.",
                    "En el cuarto tramo abordaremos la emergencia de la dehiscencia fascial, el signo asalmonado y las cicatrices patológicas.",
                    "Después sistematizaremos el cuidado moderno de heridas crónicas y biopelículas con la herramienta clínica TIME.",
                    "Terminaremos seleccionando apósitos por nivel de exudado y dominando las indicaciones y contraindicaciones de la terapia de presión negativa.",
                ],
                "cierre": "Cuando respetas el oxígeno tisular, eliminas la tensión, controlas la biopelícula y adaptas la cobertura al lecho, tus heridas dejan de ser un problema y se convierten en el reflejo de una gran técnica quirúrgica.",
            },
            "tarjetas": [
                card("¿Cuál es la célula rectora indispensable para pasar de la fase inflamatoria a la fase proliferativa en la cicatrización?", "El macrófago activado, pues coordina la eliminación de detritos, estimula angiogénesis y recluta fibroblastos mediante factores de crecimiento."),
                card("¿Qué tipo de colágena predomina inicialmente en la fase proliferativa y por cuál es reemplazada durante la remodelación?", "Inicialmente predomina colágena tipo III (menor fuerza tensil); durante la remodelación se reemplaza progresivamente por colágena tipo I."),
                card("¿Qué porcentaje aproximado de la fuerza tensil original alcanza finalmente una cicatriz madura?", "Alrededor del 80 % de la resistencia de la piel o fascia intacta (aprox. 20 % a las 3 semanas y 50 % a las 6 semanas)."),
                card("¿En qué consiste el cierre por tercera intención o primario diferido?", "Dejar inicialmente abierta una herida muy contaminada con desbridamiento y curaciones/TPN durante 4–5 días, y cerrarla quirúrgicamente cuando está limpia y granulando."),
                card("¿Qué relación geométrica entre longitud de sutura y longitud de herida se recomienda para prevenir dehiscencia e hernia incisional en laparotomía?", "Una relación mínima de 4:1 (técnica de puntos cortos y cercanos, small bites, sin estrangular el borde aponeurótico)."),
                card("¿Cuál es el signo clínico clásico de alerta de dehiscencia fascial aguda tras laparotomía?", "Salida repentina de abundante líquido serosanguinolento claro o asalmonado entre los días 5 y 10 posoperatorios, con frecuencia tras tos o esfuerzo."),
                card("¿Qué micronutrientes son indispensables para la hidroxilación del colágeno y la proliferación epitelial en la herida quirúrgica?", "Vitamina C (cofactor indispensable de la hidroxilación de prolina/lisina), hierro y zinc."),
                card("¿Qué vitamina puede contrarrestar parcialmente el deterioro de la cicatrización inducido por corticosteroides crónicos?", "La vitamina A, pues promueve la respuesta inflamatoria inicial, la activación macrofágica y la epitelización."),
                card("¿Cómo se diferencia clínicamente un queloide de una cicatriz hipertrófica?", "El queloide rebasa los márgenes originales de la herida y rara vez involuciona espontáneamente; la cicatriz hipertrófica permanece confinada al límite original y suele mejorar parcialmente con el tiempo."),
                card("¿Qué significan las siglas del marco TIME en la preparación del lecho de una herida crónica?", "T: Tejido no viable (desbridamiento), I: Infección/inflamación/biopelícula, M: Moisture (equilibrio de humedad) y E: Edge (bordes epiteliales)."),
                card("¿Qué única escara necrótica NO debe desbridarse agresivamente de forma inmediata?", "La escara seca, intacta y estable en el talón de un paciente con isquemia arterial crítica no revascularizada."),
                card("Menciona tres contraindicaciones absolutas de la terapia de presión negativa (TPN/VAC).", "Neoplasia maligna activa en el lecho, tejido necrótico sin desbridar, osteomielitis no tratada y colocación directa sobre vasos mayores, órganos o anastomosis expuestas."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 32 años sufre una incisión limpia y sana sin complicaciones. ¿En qué fase de la cicatrización ocurre la sustitución progresiva de colágena tipo III por colágena tipo I hasta alcanzar cerca del 80 % de la fuerza tensil normal?",
                    [
                        "Remodelación o maduración",
                        "Hemostasia inmediata",
                        "Inflamación neutrofílica temprana",
                        "Reepitelización inicial de 24 horas",
                    ],
                    0,
                    "La remodelación inicia hacia la tercera semana y dura meses; las metaloproteinasas reemplazan colágena tipo III por tipo I, alcanzando como máximo ~80 % de la resistencia original.",
                ),
                preg(
                    "¿Qué tipo de cierre quirúrgico ofrece mayor seguridad en una incisión de piel tras laparotomía por peritonitis fecal generalizada para evitar abscesos graves de pared?",
                    [
                        "Cierre primario intradérmico continuo con pegamento tisular",
                        "Cierre por tercera intención (primario diferido) tras 4–5 días de curaciones o TPN, o bien segunda intención",
                        "Cierre primario bajo tensión con puntos separados profundos sin lavado",
                        "Sellar la herida con vendaje oclusivo seco sin revisar la fascia",
                    ],
                    1,
                    "Las heridas sucias (clase IV) tienen riesgo >30–40 % de ISQ; dejar piel abierta para cierre terciario o secundario evita abscesos cerrados de pared.",
                ),
                preg(
                    "Un paciente en su día 7 posoperatorio de laparotomía media por cáncer gástrico presenta salida súbita de gran cantidad de líquido asalmonado claro tras vomitar, con exposición parcial de asas de intestino delgado. ¿Cuál es la primera medida en piso mientras se prepara el quirófano?",
                    [
                        "Empujar manualmente las asas hacia adentro en la cama y suturar la piel con anestesia local",
                        "Aplicar polvo antibiótico seco y observar 24 horas",
                        "Cubrir las asas suavemente con compresas tibias estériles empapadas en solución salina, colocar SNG, iniciar antibiótico IV y activar quirófano de urgencia",
                        "Colocar terapia de presión negativa de −125 mmHg directamente sobre las asas desprotegidas",
                    ],
                    2,
                    "La evisceración es una urgencia quirúrgica: se protege el intestino con gasas húmedas tibias estériles sin reducción forzada a ciegas y se reopera en quirófano.",
                ),
                preg(
                    "¿Cuál de los siguientes factores sistémicos deteriora la síntesis estable de colágena por impedir la hidroxilación enzimática de los residuos de prolina y lisina?",
                    [
                        "Suplementación moderada de calcio oral",
                        "Exceso de vitamina B12 sérica",
                        "Administración de paracetamol en dosis terapéuticas",
                        "Hipoxia tisular local y deficiencia de vitamina C",
                    ],
                    3,
                    "La prolil y lisil hidroxilasa requieren oxígeno molecular, vitamina C (ácido ascórbico) y hierro como cofactores indispensables para entrecruzar colágena estable.",
                ),
                preg(
                    "¿Cuál es la causa más probable de que una úlcera venosa crónica no reduzca de tamaño tras 8 semanas de antibióticos orales pese a verse limpia en la superficie?",
                    [
                        "Presencia de biopelícula bacteriana adherente e hipertensión venosa no tratada con compresión elástica",
                        "Exceso de oxigenación tisular que bloquea a los fibroblastos",
                        "Hipersensibilidad al colágeno tipo I propio",
                        "Exceso de vitamina A tópica en los bordes",
                    ],
                    0,
                    "Las biopelículas son altamente resistentes a antibióticos sistémicos; requieren desbridamiento mecánico/cortante repetido y tratar la causa hemodinámica primaria (compresión).",
                ),
                preg(
                    "Según el marco TIME de preparación del lecho, ¿qué intervención representa el manejo correcto de una úlcera por presión con abundante exudado seropurulento pero sin celulitis sistémica?",
                    [
                        "Aplicar una película transparente impermeable para secar el lecho",
                        "Desbridamiento del tejido desvitalizado y uso de apósito absorbente tipo alginato o hidrofibra (con antimicrobiano tópico si hay carga crítica)",
                        "Usar hidrogel abundante para incrementar aún más la humedad",
                        "Dejarla completamente descubierta al aire hasta que forme costra dura",
                    ],
                    1,
                    "El exceso de exudado macera bordes y perpetúa proteasas; los alginatos e hidrofibras absorben líquido manteniendo un ambiente húmedo equilibrado.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones constituye una contraindicación ABSOLUTA para instalar terapia de presión negativa (TPN) sobre una herida quirúrgica abierta?",
                    [
                        "Herida abdominal limpia en granulación con exudado moderado",
                        "Pie diabético posdesbridamiento quirúrgico con buena perfusión distal",
                        "Lecho quirúrgico con remanente tumoral maligno activo o vaso arterial principal expuesto sin protección",
                        "Incisión cerrada de alto riesgo en paciente obeso sometido a laparotomía",
                    ],
                    2,
                    "La TPN sobre neoplasia activa puede estimular crecimiento tumoral y sobre vasos expuestos conlleva riesgo de erosión y hemorragia catastrófica.",
                ),
                preg(
                    "Un paciente desarrolla una lesión cicatrizal firme, pruriginosa y elevada en la región esternal seis meses después de una cirugía cardiaca; la masa sobrepasa ampliamente los bordes originales de la incisión. ¿Qué entidad presenta?",
                    [
                        "Dehiscencia fascial subaguda",
                        "Úlcera de Marjolin temprana",
                        "Cicatriz atrófica posinflamatoria",
                        "Cicatriz queloide",
                    ],
                    3,
                    "El queloide desborda los límites anatómicos originales de la herida, tiene predilección esternal/hombro/auricular y alta recurrencia tras escisión simple.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R1: del exudado asalmonado al cuidado avanzado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Es tu día 7 posoperatorio cuidando a un varón de 67 años operado de laparotomía media por perforación gástrica, con antecedente de tabaquismo intenso y desnutrición. Te llaman porque al toser el apósito se empapó súbitamente de líquido asalmonado claro y en el extremo medio se separó la piel 3 cm. ¿Qué haces primero?",
                        "opciones": [
                            {"t": "Cambiar el apósito por uno más grueso y esperar hasta el pase de visita de mañana sin revisar la fascia", "ok": False, "ir": "n1", "fb": "Alto riesgo: el drenaje asalmonado en días 5–10 sugiere dehiscencia fascial aguda y puede progresar a evisceración franca."},
                            {"t": "Evaluar con técnica estéril la integridad de la fascia, cubrir con gasas húmedas tibias estériles, colocar faja suave, indicar ayuno y avisar de inmediato al cirujano adscrito", "ok": True, "ir": "n2", "fb": "Excelente reacción: identificaste el signo clásico de dehiscencia y protegiste el lecho preparando eventual reintervención."},
                            {"t": "Reaproximar inmediatamente la piel en la cama con puntos de seda gruesa", "ok": False, "ir": "n1", "fb": "Peligroso: cerrar piel sin reparar la fascia subyacente oculta una evisceración contenida y favorece necrosis intestinal o sepsis."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano se confirma dehiscencia fascial de 6 cm con algo de esfacelo en los bordes, sin lesión intestinal ni necrosis tumoral. Se lava y repara la fascia dejando tejido celular subcutáneo y piel abiertos. ¿Qué estrategia de manejo moderno eliges para la herida abierta?",
                        "opciones": [
                            {"t": "Aplicar terapia de presión negativa (TPN) tras desbridamiento limpio o curaciones húmedas para posterior cierre terciario en 4–5 días", "ok": True, "ir": "n3", "fb": "Manejo basado en evidencia: la TPN controla exudado, reduce edema, acelera granulación y prepara un cierre seguro sin abscesos."},
                            {"t": "Cerrar la piel con sutura intradérmica hermética sobre el tejido contaminado", "ok": False, "ir": "n2", "fb": "Alto riesgo de absceso de pared y nueva dehiscencia."},
                            {"t": "Dejar la herida expuesta al aire con lámpara de calor para formar costra seca", "ok": False, "ir": "n2", "fb": "La desecación mata fibroblastos y queratinocitos, retrasando drásticamente la cicatrización."},
                        ],
                    },
                    "n3": {
                        "texto": "Cuatro semanas después del egreso regresa con otra úlcera superficial crónica en región sacra con esfacelo blando y escasa biopelícula, sin necrosis seca de talón ni infección sistémica. Aplicando el marco TIME, ¿qué conducta es la adecuada?",
                        "opciones": [
                            {"t": "Dar únicamente antibióticos intravenosos por 14 días sin tocar el lecho de la herida", "ok": False, "ir": "n3", "fb": "Las biopelículas resisten antibióticos sistémicos; sin desbridamiento ni descarga mecánica la úlcera no cicatrizará."},
                            {"t": "Realizar desbridamiento del esfacelo, mantener humedad equilibrada con apósito adecuado según exudado, vigilar bordes y garantizar descarga postural y nutrición proteica", "ok": True, "ir": "fin", "fb": "Integración ejemplar del marco TIME y manejo de factores sistémicos de la cicatrización."},
                            {"t": "Instalar TPN sobre el esfacelo necrótico sin desbridamiento previo", "ok": False, "ir": "n3", "fb": "Contraindicado: la TPN nunca se coloca sobre tejido necrótico sin desbridar."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con maestría. Identificaste a tiempo una dehiscencia fascial, elegiste manejo moderno con TPN/cierre diferido y aplicaste correctamente el marco TIME.",
                    },
                },
            },
            "guias": [
                {"nombre": "Wound Healing Society (WHS) — Evidence-Based Guidelines for Chronic Wounds", "anio": 2023, "url": "https://woundheal.org/Guidelines"},
                {"nombre": "American College of Surgeons / SIS — Surgical Site Infection Guidelines (Ban KA et al., JACS)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27914502/"},
                {"nombre": "PubMed — Wound bed preparation: a systematic approach to wound management (Schultz GS et al.)", "anio": 2003, "url": "https://pubmed.ncbi.nlm.nih.gov/12657397/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b1-liquidos-electrolitos-nutricion",
            "numero": 3,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Líquidos, electrolitos y nutrición en el paciente quirúrgico",
            "subtitulo": "Requerimientos basales, reposición de pérdidas gastrointestinales, cristaloides balanceados, nutrición enteral temprana y parenteral",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Regla Holliday-Segar, composición de pérdidas GI, cristaloides balanceados, enteral temprana, NPT y síndrome de realimentación",
            "preguntaInicial": "Una paciente de 60 kg lleva 4 días con obstrucción intestinal alta, gasto de 2,200 mL/día por sonda nasogástrica, Na+ 132, K+ 2.9, Cl− 86, HCO3− 33 mEq/L y albúmina de 2.8 g/dL: ¿cómo diseñas su reposición hidroelectrolítica exacta y decides cuándo y por qué vía iniciar soporte nutricional sin provocar síndrome de realimentación?",
            "resumen": {
                "intro": "El equilibrio hidroelectrolítico y nutricional determina la perfusión orgánica, la integridad anastomótica, la motilidad intestinal y la defensa inmune de todo paciente operado. Tanto la hipovolemia como la sobrecarga hidrosalina posoperatoria elevan significativamente las complicaciones cardiovasculares, pulmonares y digestivas. Paralelamente, comprender la composición exacta de las secreciones gastrointestinales y elegir oportunamente entre dieta oral temprana, nutrición enteral por sonda o nutrición parenteral total permite preservar el trofismo mucoso, evitar trastornos ácido-base prevenibles y esquivar catástrofes metabólicas como el síndrome de realimentación.",
                "secciones": [
                    {
                        "titulo": "Distribución compartimental y requerimientos basales de líquidos",
                        "rotulos": [
                            "Compartimentos hídricos",
                            "Fórmula Holliday-Segar",
                            "Cristaloides balanceados",
                            "Peligros de sobrecarga",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-liquidos-nutricion",
                            "Requerimientos basales, composición de pérdidas GI, nutrición enteral temprana y prevención del síndrome de realimentación.",
                        ),
                        "puntos": [
                            "El agua corporal total equivale al 60 % del peso en el varón adulto y 50 % en la mujer (menor en ancianos y obesidad). Dos tercios son intracelulares (potasio, magnesio, fosfato) y un tercio extracelular (sodio, cloro, bicarbonato), repartido en intersticio (75 %) y plasma intravascular (25 %), compartimento clave para sostener la perfusión orgánica y la oxigenación tisular perioperatoria.",
                            "El mantenimiento diario cubre pérdidas insensibles (~600–800 mL/día, +10–13 % por °C de fiebre), heces (~100–200 mL) y diuresis. La regla Holliday-Segar (4-2-1 mL/kg/h o 100/50/20 mL/kg/día) estima ~2,500 mL/día en un adulto de 70 kg, con 1–1.5 mEq/kg/día de Na+ y 0.7–1 mEq/kg/día de K+, ajustando siempre según peso real, edad, función renal y balances diarios.",
                            "Salvo en vómitos/succión gástrica hipoclorémica o TCE grave, los cristaloides balanceados (Ringer lactato, Plasma-Lyte) superan al NaCl 0.9 %. El exceso de cloro del NaCl 0.9 % (154 mEq/L) causa acidosis hiperclorémica, vasoconstricción aferente renal y mayor lesión renal aguda y necesidad de terapia sustitutiva en pacientes quirúrgicos graves.",
                            "Déficit y exceso hídrico describen una curva en U con complicaciones quirúrgicas. Un balance positivo >2–3 L/día en cirugía abdominal induce edema intestinal, íleo prolongado, menor perfusión perianastomótica y mayor riesgo de fuga y edema pulmonar; la meta es euvolemia dirigida por objetivos.",
                        ],
                    },
                    {
                        "titulo": "Composición de pérdidas gastrointestinales y reposición dirigida",
                        "rotulos": [
                            "Succión gástrica",
                            "Biliorpancreáticas",
                            "Intestino delgado/colon",
                            "Trastornos iónicos clave",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Evaluación y corrección segura de desequilibrios de sodio, potasio, calcio, magnesio y estado ácido-base.",
                        ),
                        "puntos": [
                            "Cada segmento GI secreta un perfil iónico específico. El jugo gástrico es rico en H+, Cl− (100–140 mEq/L) y K+ (10–15 mEq/L), por lo que vómitos o SNG prolongada causan alcalosis metabólica hipoclorémica e hipokalémica, que se repone con NaCl 0.9 % más KCl.",
                            "Debajo del píloro predominan sodio y bicarbonato. Bilis y jugo pancreático contienen Na+ (~140 mEq/L) y HCO3− (40–110 mEq/L); una fístula pancreática o drenaje biliar elevado provoca acidosis metabólica hiperclorémica con brecha normal, requiriendo cristaloides balanceados volumen por volumen.",
                            "El intestino delgado e ileostomía de alto gasto pierden Na+ (100–140 mEq/L), K+, Cl−, HCO3− y Mg2+; la diarrea colónica elimina aún más K+ (30–60 mEq/L) y bicarbonato. Repón diariamente volumen por volumen con solución balanceada más K+ y Mg2+ dirigidos.",
                            "Respeta velocidades seguras: la hipokalemia refractaria exige descartar hipomagnesemia (canales ROMK). La infusión periférica de K+ no supera 10 mEq/h (<=40 mEq/L) y la hiponatremia crónica no debe corregirse más de 6–8 mEq/L en 24 horas para evitar desmielinización osmótica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 60 kg con obstrucción duodenal y gasto por SNG de 1,800 mL en 24 h; laboratorios: Na+ 136, K+ 3.0, Cl− 85, HCO3− 34 mEq/L. Calcula su volumen total aproximado para 24 h (basal + pérdidas) y qué solución de reposición eliges.",
                            "respuesta": "Basal Holliday-Segar (60 kg) = 1,000 + 500 + (40 × 20) = 2,300 mL/día. Sumando 1,800 mL de pérdida gástrica = ~4,100 mL/día (ajustar según diuresis/volemia). Para reponer la pérdida gástrica se prefiere NaCl 0.9 % (aporta cloro indispensable para corregir la alcalosis hipoclorémica) + KCl dirigido.",
                        },
                    },
                    {
                        "titulo": "Tamizaje nutricional perioperatorio y optimización preoperatoria",
                        "rotulos": [
                            "Riesgo nutricional",
                            "Criterios ESPEN severos",
                            "Prehabilitación",
                            "Cálculo de metas",
                        ],
                        "puntos": [
                            "Aproximadamente entre el 30 y 50 % de los pacientes hospitalizados por patología quirúrgica mayor ingresan con algún grado de desnutrición o riesgo nutricional significativo. Evaluar el riesgo desde la primera consulta mediante herramientas validadas como NRS-2002 (puntuación >=3 indica riesgo nutricional), MUST o criterios GLIM identifica de manera objetiva a quienes se beneficiarán de soporte preoperatorio dirigido, evitando esperar a que aparezca una dehiscencia o sepsis posoperatoria.",
                            "Según las guías ESPEN de cirugía, se define riesgo nutricional grave cuando concurre al menos uno de los siguientes: pérdida involuntaria de peso >10–15 % en 6 meses, índice de masa corporal <18.5 kg/m², albúmina sérica <3.0 g/dL sin insuficiencia hepática o renal (marcador pronóstico de riesgo), o puntuación NRS-2002 >=5. En estos pacientes electivos conviene diferir la cirugía entre 7 y 14 días para administrar soporte nutricional intensivo (idealmente oral o enteral), lo cual reduce complicaciones infecciosas y dehiscencias.",
                            "Los suplementos nutricionales orales enriquecidos e incluso la inmunonutrición perioperatoria (con arginina, ácidos grasos omega-3 y nucleótidos) se recomiendan durante 5 a 7 días antes de cirugías oncológicas mayores del tracto digestivo superior o colorrectal cuando existe riesgo nutricional. El objetivo es modular la inflamación, optimizar la respuesta inmunitaria celular y preparar reservas proteicas antes del impacto metabólico del quirófano, siempre combinados con ejercicio físico progresivo dentro de programas de prehabilitación.",
                            "Para establecer metas calóricas y proteicas prácticas en el adulto quirúrgico estable se emplea la regla por peso: 25 a 30 kcal/kg/día (utilizando peso ajustado en obesidad severa) y 1.2 a 1.5 g/kg/día de proteína, incrementando hasta 1.5–2.0 g/kg/día en sepsis grave, quemaduras o trauma extenso. Al inicio de una enfermedad crítica grave se prefiere progresión escalonada en 3 a 5 días hacia el 70–80 % del objetivo para evitar hiperglucemia y estrés metabólico innecesario.",
                        ],
                    },
                    {
                        "titulo": "Nutrición enteral temprana: fisiología, vías y monitoreo",
                        "rotulos": [
                            "Ventaja biológica",
                            "Inicio 24–48 horas",
                            "Accesos enterales",
                            "Tolerancia y límites",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-liquidos-nutricion",
                            "Criterios ESPEN para priorizar la vía oral y enteral temprana sobre la nutrición parenteral.",
                        ),
                        "puntos": [
                            "El principio rector de la nutrición quirúrgica es indiscutible: 'si el intestino funciona, úsalo'. La nutrición enteral (NE) temprana estimula el flujo sanguíneo esplácnico, mantiene la altura y función de las vellosidades intestinales, preserva las uniones estrechas que impiden la translocación bacteriana, sustenta la producción de inmunoglobulina A secretora (GALT) y reduce de forma consistente las complicaciones infecciosas y la estancia hospitalaria en comparación con la nutrición parenteral total.",
                            "Salvo contraindicaciones formales, la dieta oral o la nutrición enteral debe iniciarse dentro de las primeras 24 a 48 horas tras la mayoría de las cirugías abdominales, incluso cuando existen anastomosis intestinales distales y aunque todavía no hayan reaparecido ruidos hidroaéreos ni canalización de gases. Esperar tradicionalmente la resolución completa del íleo antes de ofrecer líquidos claros o alimento retrasa la recuperación, aumenta la resistencia insulínica y prolonga innecesariamente el uso de catéteres intravenosos.",
                            "La vía de administración depende del estado de deglución y la duración estimada del soporte: para menos de 4 a 6 semanas se utilizan sondas nasogástricas o pospilóricas (nasoyeyunal ante pancreatitis aguda grave con intolerancia gástrica, gastroparesia o alto riesgo de broncoaspiración); si se prevé necesidad superior a 4–6 semanas están indicadas las gastrostomías o yeyunostomías percutáneas/quirúrgicas (como la yeyunostomía de alimentación colocada durante esofagectomía o pancreatoduodenectomía).",
                            "Las contraindicaciones absolutas de nutrición enteral comprenden obstrucción mecánica intestinal distal sin descompresión, íleo paralítico grave, perforación o peritonitis no controlada, isquemia intestinal activa, fístula de alto gasto que no puede sortearse distalmente y choque hemodinámico inestable con requerimiento creciente de vasopresores (riesgo de necrosis intestinal no oclusiva). Durante el avance no es necesario medir sistemáticamente residuos gástricos bajos: vigilar dolor, distensión progresiva, vómito y tolerancia clínica resulta más seguro y evita interrupciones inútiles.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 58 años en día 1 posoperatorio de anastomosis colorrectal electiva sin complicaciones: niega náusea, abdomen blando, pero aún no canaliza gases ni hay ruidos peristálticos abundantes. ¿Indicas dieta oral o esperas a los ruidos intestinales?",
                            "respuesta": "Inicias dieta oral/líquida temprana según tolerancia sin esperar ruidos ni canalización de gases (recomendación ERAS/ESPEN): es segura con anastomosis intacta, no aumenta fugas y acelera la recuperación del tránsito.",
                        },
                    },
                    {
                        "titulo": "Nutrición parenteral total (NPT): indicaciones, accesos y complicaciones",
                        "rotulos": [
                            "Indicaciones precisas",
                            "Acceso venoso central",
                            "Complicaciones agudas",
                            "Complicaciones tardías",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Vigilancia metabólica, electrolítica y ácido-base indispensable durante la administración de NPT.",
                        ),
                        "puntos": [
                            "La nutrición parenteral total (NPT) es una terapia vital de rescate, pero no sustituye fisiológicamente al tubo digestivo y acarrea mayores tasas de infección y disfunción metabólica. Está indicada cuando el intestino no es funcional o resulta inaccesible por más de 5 a 7 días en pacientes bien nutridos, o antes (incluso desde el inicio o como suplemento) en aquellos con desnutrición grave, síndrome de intestino corto, fístula enterocutánea de alto gasto o íleo refractario prolongado.",
                            "Debido a que la osmolaridad típica de la NPT supera los 850–900 mOsm/L (frecuentemente 1,200–1,800 mOsm/L), requiere obligatoriamente un catéter venoso central con punta verificada en la unión cavoatrial para evitar tromboflebitis severa y necrosis por extravasación. Una nutrición parenteral periférica (NPP) solo admite soluciones diluidas (<850–900 mOsm/L), cubre parcialmente calorías y se reserva para puentes cortos inferiores a 7–10 días.",
                            "Entre las complicaciones tempranas más relevantes destacan los eventos mecánicos de la inserción venosa central (neumotórax, punción arterial, malposición), la hiperglucemia (exige monitoreo capilar y meta 140–180 mg/dL), los desequilibrios hidroelectrolíticos agudos y la infección sanguínea asociada a catéter venoso central (CLABSI). Reservar un lumen exclusivo para NPT, mantener técnica aséptica estricta y retirar la vía en cuanto se alcance >60 % de tolerancia enteral reduce drásticamente las bacteriemias.",
                            "Las complicaciones metabólicas tardías comprenden la enfermedad hepática asociada a nutrición parenteral (esteatosis, colestasis intrahepática y litiasis biliar por falta de estimulación colecistocinina-vesicular), enfermedad metabólica ósea (osteopenia/osteomalacia), atrofia vellositaria de la mucosa digestiva y déficit de micronutrientes u oligoelementos (zinc, selenio, cobre). La estrategia preventiva más eficaz es administrar aunque sea nutrición enteral mínima ('trófica') simultáneamente y ciclar la NPT en cuanto sea clínicamente estable.",
                        ],
                    },
                    {
                        "titulo": "Síndrome de realimentación: fisiopatología, prevención y rescate",
                        "rotulos": [
                            "Pacientes en riesgo",
                            "Tríada bioquímica",
                            "Profilaxis con tiamina",
                            "Monitoreo estricto",
                        ],
                        "puntos": [
                            "El síndrome de realimentación ocurre al reintroducir de forma abrupta calorías (especialmente carbohidratos) en un paciente severamente desnutrido, alcohólico crónico, oncológico, con pérdida ponderal >10–15 % en meses o ayuno casi completo superior a 5–10 días. Durante la inanición se agotan silenciosamente las reservas intracelulares de fósforo, potasio, magnesio y tiamina, aunque los niveles séricos iniciales puedan parecer falsamente normales antes de comenzar a nutrir.",
                            "El súbito pico de insulina desencadenado por la carga de carbohidratos impulsa bruscamente glucosa, fósforo, potasio y magnesio desde la sangre hacia el interior celular para reactivar glucólisis y síntesis de ATP. El sello bioquímico es la hipofosfatemia aguda grave acompañada de hipokalemia, hipomagnesemia, retención hídrica de sodio con edema periférico y deficiencia aguda de tiamina (vitamina B1), capaz de precipitar encefalopatía de Wernicke y acidosis láctica fulminante.",
                            "Clínicamente este colapso metabólico se manifiesta entre las 24 y 72 horas posteriores al inicio del soporte con arritmias malignas (QT largo, fibrilación ventricular), insuficiencia cardiaca congestiva, debilidad diafragmática con incapacidad para destetar el ventilador, convulsiones, rabdomiólisis y muerte súbita si no se detecta a tiempo. La clave en Cirugía General es anticipar el riesgo antes de escribir la primera orden de dieta, sonda o nutrición parenteral.",
                            "La prevención es rigurosa y sencilla: antes de aportar calorías administra obligatoriamente tiamina (100–300 mg IV/VO diarios durante los primeros 3–5 días), repón agresivamente fósforo, potasio y magnesio basales aunque se encuentren en el límite inferior normal, y arranca con restricción calórica progresiva (~10 kcal/kg/día en alto riesgo, o 5 kcal/kg/día en riesgo extremo), escalando despacio durante 4 a 7 días con determinaciones diarias o cada 12 horas de electrolitos séricos completos.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Composición electrolítica aproximada de pérdidas GI y reposición preferente",
                    "columnas": ["Origen de pérdida", "Trastorno ácido-base típico", "Electrolitos críticos perdidos", "Solución de reposición"],
                    "filas": [
                        ["Gástrico (vómito / SNG)", "Alcalosis metabólica hipoclorémica", "H+, Cl− (100–140), K+ (10–15)", "NaCl 0.9 % + KCl"],
                        ["Biliar / Pancreático", "Acidosis metabólica hiperclorémica", "Na+ (~140), HCO3− (40–110)", "Ringer lactato / Plasma-Lyte (+HCO3− si grave)"],
                        ["Intestino delgado / Ileostomía", "Acidosis metabólica leve-moderada", "Na+ (100–140), HCO3−, K+, Mg2+", "Balanceada + reposición de K+ y Mg2+"],
                        ["Diarrea colónica", "Acidosis metabólica", "K+ (30–60), HCO3−, Na+", "Balanceada + reposición vigorosa de K+"],
                    ],
                },
                "banderas_rojas": [
                    "Reponer pérdidas gástricas prolongadas únicamente con dextrosa al 5 % sin cloro ni potasio, agravando alcalosis e hipokalemia.",
                    "Corregir hiponatremia crónica a una velocidad superior a 6–8 mEq/L en 24 horas (riesgo de síndrome de desmielinización osmótica).",
                    "Iniciar nutrición enteral en un paciente con choque inestable y vasopresores en ascenso (riesgo de isquemia intestinal no oclusiva).",
                    "Iniciar NPT a dosis plena de 30 kcal/kg/día sin tiamina ni control de fósforo en un paciente con >10 días de ayuno o desnutrición severa.",
                ],
                "perlas": [
                    "Usa cristaloides balanceados (Ringer lactato/Plasma-Lyte) para reanimación general y reserva NaCl 0.9 % para alcalosis hipoclorémica gástrica.",
                    "Una hipokalemia que no responde a reposición de potasio suele ocultar hipomagnesemia concomitante que debe corregirse primero.",
                    "Si el intestino funciona, úsalo: la nutrición enteral temprana reduce infecciones y preserva el trofismo mucoso frente a la NPT.",
                    "No esperes a auscultar ruidos intestinales ni a que el paciente canalice gases para iniciar líquidos orales tras una cirugía colorrectal electiva.",
                    "La osmolaridad de la NPT (>850–900 mOsm/L) obliga a utilizar un acceso venoso central con lumen exclusivo y punta en unión cavoatrial.",
                    "En el síndrome de realimentación, el sello cardinal es la hipofosfatemia aguda; siempre administra tiamina ANTES de iniciar carbohidratos.",
                ],
            },
            "guion": {
                "entrada": "El agua, los iones y los nutrientes son los fármacos más administrados en cualquier piso de Cirugía General. Hoy aprenderás a calcular líquidos con exactitud fisiológica, reponer cada pérdida gastrointestinal con su fluido ideal y elegir sin errores entre vía enteral, parenteral y prevención del síndrome de realimentación.",
                "puentes": [
                    "Comencemos por la distribución compartimental, la regla Holliday-Segar y por qué los cristaloides balanceados superan al NaCl 0.9 %.",
                    "Ahora analicemos el perfil iónico de las secreciones gástrica, biliar, pancreática e intestinal para acertar en cada reposición.",
                    "En tercer lugar aplicaremos tamizaje nutricional NRS-2002/ESPEN para detectar al paciente que necesita prehabilitación antes de operar.",
                    "Revisemos la evidencia irrebatible de la nutrición enteral temprana, sus vías de acceso y sus contraindicaciones formales.",
                    "Después delimitaremos cuándo está indicada la nutrición parenteral total, el cuidado del acceso central y sus complicaciones metabólicas.",
                    "Cerraremos con el síndrome de realimentación: cómo anticiparlo con tiamina, fósforo y arranque calórico gradual.",
                ],
                "cierre": "Cuando dosificas tus fluidos para mantener euvolemia, nutres temprano por la vía correcta y previenes la hipofosfatemia aguda, las complicaciones posoperatorias caen drásticamente.",
            },
            "tarjetas": [
                card("¿Qué porcentajes aproximados del peso corporal corresponden al agua corporal total en varón y mujer adultos?", "Aproximadamente 60 % en el varón adulto y 50 % en la mujer (disminuye en ancianos y obesidad)."),
                card("¿Cómo se aplica la regla de Holliday-Segar (4-2-1) para líquidos basales de mantenimiento?", "4 mL/kg/h los primeros 10 kg, 2 mL/kg/h los siguientes 10 kg y 1 mL/kg/h por cada kg adicional (ej. ~110 mL/h para 70 kg)."),
                card("¿Por qué el uso excesivo de solución salina 0.9 % favorece lesión renal aguda en cirugía?", "Su alta concentración de cloro (154 mEq/L) causa acidosis metabólica hiperclorémica y vasoconstricción de la arteriola aferente renal."),
                card("¿Qué trastorno ácido-base produce la pérdida prolongada por vómitos o sonda nasogástrica y con qué solución se repone?", "Alcalosis metabólica hipoclorémica e hipokalémica; se repone preferentemente con NaCl 0.9 % más KCl dirigido."),
                card("¿Qué trastorno ácido-base ocasiona una fístula pancreática de alto gasto y por qué?", "Acidosis metabólica hiperclorémica (brecha aniónica normal) por pérdida abundante de bicarbonato (40–110 mEq/L) y sodio."),
                card("Ante una hipokalemia refractaria al tratamiento estándar, ¿qué electrólito debes medir y corregir obligatoriamente?", "El magnesio sérico (Mg2+): su déficit permite pérdida renal continua de potasio por canales ROMK."),
                card("¿Cuál es la velocidad máxima segura de infusión periférica de potasio y cuál es el límite diario de corrección en hiponatremia crónica?", "Potasio periférico <=10 mEq/h (concentración <=40 mEq/L). Hiponatremia crónica <=6–8 mEq/L cada 24 h para evitar desmielinización osmótica."),
                card("Según ESPEN, ¿qué hallazgos definen riesgo nutricional severo preoperatorio (para diferir cirugía electiva 7–14 días)?", "Pérdida de peso >10–15 % en 6 meses, IMC <18.5 kg/m², NRS-2002 >=5 o albúmina sérica <3.0 g/dL sin insuficiencia hepática ni renal."),
                card("¿Cuáles son las metas estándar diarias de calorías y proteínas en el adulto quirúrgico según ESPEN?", "25–30 kcal/kg/día y 1.2–1.5 g/kg/día de proteína (hasta 1.5–2.0 g/kg/día en sepsis grave, quemaduras o estrés severo)."),
                card("¿Por qué la nutrición parenteral total (NPT) exige obligatoriamente un acceso venoso central en la unión cavoatrial?", "Porque su osmolaridad elevada (>850–900 mOsm/L, típicamente >1,200 mOsm/L) produce flebitis química severa y trombosis en venas periféricas."),
                card("¿Cuál es el hallazgo bioquímico más característico del síndrome de realimentación?", "Hipofosfatemia aguda grave (acompañada de hipokalemia, hipomagnesemia, retención hídrica y déficit agudo de tiamina)."),
                card("¿Qué vitamina debe administrarse OBLIGATORIAMENTE antes de iniciar calorías en un paciente en riesgo de síndrome de realimentación?", "Tiamina (vitamina B1, 100–300 mg/día IV/VO durante 3–5 días) para prevenir encefalopatía de Wernicke y acidosis láctica."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 70 kg sin pérdidas anormales se mantiene en ayuno por 24 horas antes de una intervención electiva. Según la regla Holliday-Segar (4-2-1), ¿cuál es su requerimiento basal aproximado por hora?",
                    [
                        "110 mL/h (~2,500 mL/día)",
                        "40 mL/h (~960 mL/día)",
                        "220 mL/h (~5,280 mL/día)",
                        "70 mL/h (~1,680 mL/día)",
                    ],
                    0,
                    "Primeros 10 kg = 40 mL/h, siguientes 10 kg = 20 mL/h, restantes 50 kg = 50 mL/h -> total 110 mL/h (equivalente a 1000+500+1000 = 2,500 mL/día).",
                ),
                preg(
                    "Un varón con obstrucción pilórica presenta 3 días de vómitos abundantes y sonda nasogástrica con gasto de 2,000 mL/día. ¿Qué perfil gasométrico y electrolítico esperas encontrar?",
                    [
                        "Acidosis metabólica con brecha aniónica alta e hiperkalemia",
                        "Alcalosis metabólica hipoclorémica e hipokalémica",
                        "Alcalosis respiratoria crónica con hipernatremia extrema",
                        "Acidosis láctica pura con hipercloremia",
                    ],
                    1,
                    "El jugo gástrico es rico en H+, Cl− y K+; su pérdida genera alcalosis metabólica hipoclorémica e hipokalémica que responde a NaCl 0.9 % + KCl.",
                ),
                preg(
                    "Una paciente con fístula pancreática posoperatoria de alto gasto (1,200 mL/día) desarrolla pH 7.29, HCO3− 16 mEq/L y brecha aniónica normal. ¿Qué cristaloides y razonamiento aplican para reponer esa pérdida?",
                    [
                        "Dextrosa al 5 % pura porque aporta calorías y amortigua el bicarbonato",
                        "Solución salina 0.9 % masiva como único fluido para subir el cloro",
                        "Cristaloides balanceados (Ringer lactato/Plasma-Lyte) volumen por volumen, valorando aporte adicional de bicarbonato",
                        "Agua inyectable estéril por sonda nasogástrica",
                    ],
                    2,
                    "El jugo pancreático contiene hasta 110 mEq/L de HCO3−; la solución salina 0.9 % empeoraría la acidosis hiperclorémica, por lo que se prefieren cristaloides balanceados.",
                ),
                preg(
                    "¿Cuál de las siguientes circunstancias representa una contraindicación FORMAL para iniciar nutrición enteral temprana en un paciente quirúrgico crítico?",
                    [
                        "Anastomosis colorrectal electiva en día 1 sin gases todavía",
                        "Gastrostomía previa funcional en paciente despierto",
                        "Ausencia de ruidos hidroaéreos aislados en laparotomía no complicada",
                        "Choque séptico inestable con requerimiento creciente de dosis altas de vasopresores",
                    ],
                    3,
                    "La nutrición enteral en choque inestable incrementa la demanda de oxígeno esplácnico y puede desencadenar necrosis intestinal no oclusiva.",
                ),
                preg(
                    "En un paciente oncológico electivo con pérdida involuntaria de peso del 14 % en los últimos 4 meses, IMC de 17.8 kg/m² y albúmina de 2.7 g/dL, ¿qué recomienda la guía ESPEN antes de una gastrectomía mayor?",
                    [
                        "Diferir la cirugía electiva 7–14 días para optimizar mediante soporte nutricional intensivo (idealmente enteral/oral)",
                        "Operar inmediatamente en ayuno absoluto para evitar que pierda más peso",
                        "Administrar albúmina IV 48 horas y operar sin soporte nutricional",
                        "Mantenerlo exclusivamente con soluciones glucosadas al 5 % durante una semana",
                    ],
                    0,
                    "Cumple criterios de desnutrición severa ESPEN; 7–14 días de soporte nutricional preoperatorio reducen significativamente complicaciones infecciosas y dehiscencias.",
                ),
                preg(
                    "¿Cuál es la ventaja principal de la nutrición enteral temprana sobre la nutrición parenteral total (NPT) en pacientes cuyo tubo digestivo funciona?",
                    [
                        "Permite ignorar por completo el riesgo de broncoaspiración en todos los pacientes",
                        "Preserva la integridad de vellosidades, barrera mucosa e inmunidad IgA y reduce infecciones hospitalarias",
                        "Aporta osmolaridad superior a 1,500 mOsm/L directamente en la vena porta",
                        "Elimina por completo el riesgo de síndrome de realimentación",
                    ],
                    1,
                    "La NE estimula flujo esplácnico, mantiene las uniones celulares y reduce translocación bacteriana e infecciones nosocomiales comparada con NPT.",
                ),
                preg(
                    "Un paciente alcohólico severamente desnutrido (12 días sin comer adecuadamente) recibe inicio súbito de NPT a 35 kcal/kg/día. A las 36 horas presenta debilidad muscular, arritmia ventricular y disnea aguda. ¿Cuál es el diagnóstico y hallazgo de laboratorio cardinal?",
                    [
                        "Hipercalcemia maligna por liberación tumoral",
                        "Sobredosis de tiamina con hipermagnesemia",
                        "Síndrome de realimentación con hipofosfatemia aguda grave",
                        "Acidosis tubular renal tipo 4 con hiperkalemia",
                    ],
                    2,
                    "La carga súbita de carbohidratos dispara insulina y mete fósforo, potasio y magnesio a la célula; la hipofosfatemia aguda grave es el marcador cardinal.",
                ),
                preg(
                    "¿Cuál es la estrategia correcta para reponer una hipokalemia de 2.7 mEq/L que NO mejora tras administrar 60 mEq de KCl intravenoso en un paciente con ileostomía de alto gasto?",
                    [
                        "Aumentar la infusión periférica de potasio a 40 mEq/h sin monitoreo",
                        "Suspender todo el potasio y cambiar a furosemida IV",
                        "Administrar insulina regular con dextrosa para meter el potasio",
                        "Verificar y corregir simultáneamente hipomagnesemia coexistente y vigilar función renal y ECG",
                    ],
                    3,
                    "La hipomagnesemia es causa clásica de hipokalemia refractaria por pérdida renal obligada de K+ a través de los canales ROMK.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R1: alcalosis, reposición exacta y riesgo de realimentación",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa una mujer de 60 kg con vómitos biliosos y gástricos por estenosis pilórica de 10 días de evolución. Tiene mucosas secas, pérdida ponderal de 12 % en 4 meses, PA 98/64 mmHg, FC 108 lpm, gasto por SNG de 1,800 mL/día, Na+ 133, K+ 2.8, Cl− 84, HCO3− 34 mEq/L y Mg2+ 1.3 mg/dL. ¿Qué solución y electrolitos priorizas para su reanimación inicial?",
                        "opciones": [
                            {"t": "Dextrosa al 5 % pura sin cloro ni potasio para nutrirla rápido", "ok": False, "ir": "n1", "fb": "Peligroso: empeora la hipokalemia por estímulo insulínico, no aporta cloro y no corrige la hipovolemia."},
                            {"t": "NaCl 0.9 % para reanimación y reposición gástrica, más reposición segura de KCl Y magnesio IV bajo vigilancia", "ok": True, "ir": "n2", "fb": "Excelente elección: aportas el cloro necesario para corregir la alcalosis hipoclorémica y corriges el magnesio para que el potasio sí suba."},
                            {"t": "Restricción hídrica estricta con diurético de asa por la leve hiponatremia", "ok": False, "ir": "n1", "fb": "Error grave: la paciente está francamente hipovolémica y la furosemida agravaría aún más la alcalosis y la hipokalemia."},
                        ],
                    },
                    "n2": {
                        "texto": "La estenosis impide tolerar vía oral y prevés al menos 10 días sin tránsito gástrico funcional mientras se completa estudio y descompresión. Además cumple alto riesgo de desnutrición severa. ¿Qué soporte nutricional eliges?",
                        "opciones": [
                            {"t": "Nutrición parenteral periférica a 1,600 mOsm/L por catéter #20 en mano", "ok": False, "ir": "n2", "fb": "Contraindicado: soluciones >850–900 mOsm/L producen tromboflebitis severa y necrosis venosa si se pasan por vía periférica."},
                            {"t": "Diferir todo tipo de nutrición durante 3 semanas esperando que recupere el apetito", "ok": False, "ir": "n2", "fb": "Inaceptable en desnutrición severa: aumenta drásticamente morbimortalidad quirúrgica y dehiscencia."},
                            {"t": "Colocar acceso venoso central en unión cavoatrial (o valorar sonda nasoyeyunal endoscópica pospilórica si es factible) antes de iniciar soporte nutricional estructurado", "ok": True, "ir": "n3", "fb": "Exacto: priorizas vía enteral distal si se logra franquear o acceso central seguro para NPT si el intestino resulta inaccesible."},
                        ],
                    },
                    "n3": {
                        "texto": "Optaste por NPT central por estenosis infranqueable. Dado que llevó 10 días sin comer y bajó 12 % de peso, ¿cómo inicias el primer día de infusión para prevenir síndrome de realimentación?",
                        "opciones": [
                            {"t": "Administrar primero tiamina 100–300 mg IV, corregir fósforo/K+/Mg2+ basales y arrancar con ~10 kcal/kg/día escalando gradualmente en 4–7 días con monitoreo diario de electrolitos", "ok": True, "ir": "fin", "fb": "Prevención impecable del síndrome de realimentación: tiamina previa, electrolitos vigilados y avance calórico seguro."},
                            {"t": "Iniciar inmediatamente a 35 kcal/kg/día con alta carga de glucosa sin tiamina para recuperar peso cuanto antes", "ok": False, "ir": "n3", "fb": "Altísimo riesgo de hipofosfatemia aguda grave, encefalopatía de Wernicke, arritmia ventricular y muerte súbita."},
                            {"t": "No medir fósforo ni magnesio porque su concentración sérica inicial estaba en el límite inferior normal", "ok": False, "ir": "n3", "fb": "Error clásico: los niveles basales pueden verse normales pese a depleción intracelular severa y desplomarse tras la insulina."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia. Corregiste la alcalosis hipoclorémica con NaCl 0.9 %, K+ y Mg2+, elegiste el acceso nutricional seguro y blindaste a la paciente contra el síndrome de realimentación.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESPEN Practical Guideline: Clinical Nutrition in Surgery (Weimann A et al., Clin Nutr)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34242915/"},
                {"nombre": "NICE Clinical Guideline CG32 — Nutrition Support for Adults: Oral, Enteral and Parenteral Nutrition", "anio": 2017, "url": "https://www.nice.org.uk/guidance/cg32"},
                {"nombre": "ERAS Society — Guidelines for Perioperative Care in Elective Colorectal Surgery (Gustafsson UO et al.)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30727067/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b1-hemostasia-transfusion-quirurgica",
            "numero": 4,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Hemostasia, coagulación y medicina transfusional quirúrgica",
            "subtitulo": "Evaluación preoperatoria de sangrado, transfusión masiva (1:1:1), reversión de anticoagulantes y hemostáticos tópicos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tamizaje preoperatorio, umbrales AABB 2023, PTM 1:1:1 con ácido tranexámico, reversión de anticoagulantes y hemostáticos tópicos",
            "preguntaInicial": "Un paciente de 72 años anticoagulado con apixabán requiere laparotomía de urgencia por perforación visceral con hemorragia activa y signos de choque hemorrágico: ¿cómo activas la transfusión masiva equilibrada, previenes la tríada letal, reviertes el anticoagulante y eliges hemostáticos tópicos seguros?",
            "resumen": {
                "intro": "El control de la hemorragia es la habilidad fundacional del cirujano y une fisiología hematológica, criterio clínico y técnica operatoria. La inmensa mayoría de los sangrados perioperatorios prevenibles se anticipan con una buena historia clínica dirigida, evitando pruebas rutinarias inútiles en pacientes sanos. Cuando ocurre hemorragia mayor o trauma grave, el cirujano R1 debe dominar simultáneamente la estrategia transfusional restrictiva del paciente estable, la reanimación balanceada 1:1:1 del protocolo de transfusión masiva, los antídotos específicos de anticoagulantes modernos y el uso racional de agentes hemostáticos tópicos.",
                "secciones": [
                    {
                        "titulo": "Fisiología de la hemostasia quirúrgica y evaluación preoperatoria de sangrado",
                        "rotulos": [
                            "Hemostasia primaria/secundaria",
                            "Historia dirigida",
                            "Pruebas selectivas",
                            "Tromboelastografía",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-hemostasia-ptm",
                            "Integración de tamizaje de sangrado, transfusión masiva 1:1:1, antídotos y hemostáticos tópicos.",
                        ),
                        "puntos": [
                            "La hemostasia fisiológica integra tres etapas interdependientes: la vasoconstricción arteriolar inicial y adhesión/agregación plaquetaria sobre el subendotelio (hemostasia primaria, mediada por factor de von Willebrand y receptor GP IIb/IIIa); la cascada de coagulación centrada en el modelo celular para generar trombina y una malla estable de fibrina (hemostasia secundaria); y la fibrinólisis fisiológica mediada por plasmina que remodela el coágulo para restablecer permeabilidad vascular.",
                            "La herramienta más sensible para predecir riesgo hemorrágico perioperatorio no son los laboratorios, sino una historia clínica estructurada: preguntar específicamente por sangrados tras extracciones dentales, cirugías previas o parto, epistaxis o equimosis espontáneas, menorragia, antecedentes familiares de coagulopatía, hepatopatía, insuficiencia renal y consumo reciente de AINE, antiagregantes, anticoagulantes o suplementos herbales (ajo, ginkgo, ginseng).",
                            "Solicitar tiempos de coagulación (TP/INR, TTPa) de forma indiscriminada en pacientes jóvenes sanos sin factores de riesgo sometidos a cirugía menor tiene bajo rendimiento predictivo y genera retrasos injustificados por falsos positivos. Estas pruebas se indican selectivamente ante historia positiva de sangrado, cirugía mayor con alto riesgo hemorrágico, uso de anticoagulantes, sepsis, desnutrición severa, hepatopatía o nefropatía avanzada; las plaquetas preoperatorias >=50,000/µL suelen bastar para la mayoría de cirugías generales (y >=100,000/µL en SNC/oftalmología).",
                            "En el sangrado activo grave o politrauma, las pruebas convencionales (TP/TTPa) son lentas y evalúan solo el inicio del coágulo plasmático sin reflejar función plaquetaria ni fibrinólisis. Las pruebas viscoelásticas en el punto de atención (TEG o ROTEM) miden en tiempo real iniciación, cinética, fuerza máxima del coágulo (plaquetas y fibrinógeno) e hiperfibrinólisis, permitiendo una reposición guiada por metas que reduce transfusiones innecesarias.",
                        ],
                    },
                    {
                        "titulo": "Indicaciones transfusionales restrictivas y reacciones adversas agudas",
                        "rotulos": [
                            "Umbral AABB 2023",
                            "Una unidad a la vez",
                            "Plaquetas y plasma",
                            "TRALI frente a TACO",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Ejes celulares y plasmáticos de la hemostasia y reposición dirigida de hemoderivados en cirugía.",
                        ),
                        "puntos": [
                            "Las guías internacionales AABB 2023 respaldan firmemente una estrategia restrictiva de transfusión de concentrados eritrocitarios (CE) en adultos hospitalizados hemodinámicamente estables: transfundir solo con hemoglobina <7 g/dL, elevando el umbral a <7.5 g/dL en cirugía cardiaca o <8 g/dL en cirugía ortopédica y enfermedad cardiovascular preexistente (individualizando en síndrome coronario agudo activo). Una unidad de CE suele incrementar la Hb en ~1 g/dL y el hematocrito en ~3 %.",
                            "Fuera de la hemorragia aguda masiva, el principio operativo seguro es transfundir 'una unidad a la vez' y reevaluar clínica y analíticamente antes de ordenar la siguiente. Evitar transfusiones liberales innecesarias reduce la inmunomodulación relacionada con transfusión (asociada a mayor infección posoperatoria y recurrencia oncológica), la sobrecarga circulatoria y el agotamiento del banco de sangre.",
                            "En cuanto a otros componentes, el plasma fresco congelado (PFC, 10–15 mL/kg) nunca debe usarse únicamente para 'expandir volumen' ni para corregir elevaciones mínimas de INR (<=1.5) sin sangrado activo. El crioprecipitado (rico en fibrinógeno, factor VIII, vWF y XIII) se indica cuando el fibrinógeno cae <150 mg/dL (<200 mg/dL en hemorragia obstétrica o trauma mayor), mientras que las plaquetas se transfunden profilácticamente si <10,000/µL (o <50,000/µL antes de cirugía general mayor con riesgo).",
                            "Entre las reacciones transfusionales agudas mortales destacan la reacción hemolítica aguda por incompatibilidad ABO (fiebre, dolor lumbar, hipotensión, hemoglobinuria: suspender inmediatamente y mantener diuresis), la sobrecarga circulatoria asociada a transfusión (TACO: hipertensión, edema pulmonar cardiogénico, BNP alto que responde a diuréticos) y la lesión pulmonar aguda relacionada con transfusión (TRALI: edema pulmonar no cardiogénico en <=6 h con infiltrados bilaterales e hipotensión sin sobrecarga, manejado con soporte ventilatorio).",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 52 años hemodinámicamente estable en día 3 posoperatorio de colecistectomía laparoscópica, sin sangrado ni cardiopatía isquémica, con Hb de 7.4 g/dL (asintomática). ¿Transfundes concentrado eritrocitario?",
                            "respuesta": "No. Conforme a la estrategia restrictiva AABB 2023 en paciente estable sin sangrado activo ni cardiopatía grave, el umbral es Hb <7 g/dL. Monitoriza evolución, descarta pérdidas ocultas y considera hierro si hay ferropenia.",
                        },
                    },
                    {
                        "titulo": "Protocolo de transfusión masiva (PTM), tríada letal y ácido tranexámico",
                        "rotulos": [
                            "Definición y relación 1:1:1",
                            "Tríada/diamante letal",
                            "Ácido tranexámico",
                            "Hipocalcemia por citrato",
                        ],
                        "puntos": [
                            "La transfusión masiva se define clásicamente como >=10 unidades de CE en 24 horas o >=4 unidades en 1 hora con sangrado persistente, y se anticipa mediante criterios clínicos (choque hemorrágico, lactato elevado, índice de choque >=1 o escala ABC >=2 en trauma). En estos escenarios los umbrales de hemoglobina dejan de aplicar: la reanimación hemostática inicia de inmediato con relación balanceada 1:1:1 (CE : plasma : plaquetas, evidencia PROPPR) limitando cristaloides.",
                            "El objetivo paralelo del cirujano y del anestesiólogo es prevenir el 'diamante letal' de la coagulopatía: hipotermia (<35 °C, que frena las enzimas de la coagulación y las plaquetas), acidosis metabólica (pH <7.2, que deteriora drásticamente la generación de trombina), coagulopatía dilucional/por consumo e hipocalcemia aguda. La hipotermia se combate con líquidos tibios y mantas térmicas; la acidosis se revierte restaurando perfusión y controlando rápidamente el vaso sangrante.",
                            "El ácido tranexámico (TXA) es un antifibrinolítico análogo de la lisina que bloquea la unión del plasminógeno a la fibrina y reduce significativamente la mortalidad por hemorragia en trauma mayor (estudio CRASH-2) y hemorragia posparto. Se administra en bolo de 1 g IV durante 10 minutos seguido de 1 g en infusión por 8 horas; el beneficio máximo exige aplicarlo idealmente dentro de las primeras 3 horas tras el inicio de la lesión o sangrado.",
                            "Cada bolsa de sangre contiene citrato como conservador que quela el calcio ionizado plasmático; durante una transfusión masiva rápida la hipocalcemia ionizada (<0.9–1.0 mmol/L) reduce la contractilidad miocárdica, induce hipotensión refractaria y agrava la coagulopatía. Por ello debe medirse gasométricamente de forma seriada y reponer cloruro o gluconato de calcio IV de manera temprana (por ejemplo, 1 g de cloruro de calcio o 3 g de gluconato por cada 4 unidades de sangre).",
                        ],
                    },
                    {
                        "titulo": "Reversión urgente de anticoagulantes y manejo de antiagregantes",
                        "rotulos": [
                            "Warfarina (CCP 4F)",
                            "Dabigatrán e inhibidores Xa",
                            "Heparinas (protamina)",
                            "Antiagregantes plaquetarios",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-hemostasia-ptm",
                            "Antídotos específicos de urgencia según mecanismo anticoagulante antes de cirugía de emergencia.",
                        ),
                        "puntos": [
                            "Ante hemorragia potencialmente mortal o cirugía de emergencia en un paciente bajo warfarina (INR elevado), el tratamiento de primera línea es el concentrado de complejo protrombínico de 4 factores (CCP 4F: factores II, VII, IX y X), que normaliza el INR en minutos con mínimo volumen frente al PFC. Siempre debe acompañarse de vitamina K intravenosa (5–10 mg en infusión lenta) porque la semivida de los factores del CCP es corta y el INR volvería a elevarse.",
                            "Para los anticoagulantes orales directos (ACODs), el antídoto específico del inhibidor directo de trombina dabigatrán es el fragmento de anticuerpo monoclonal idarucizumab (5 g IV en dos bolos). Para los inhibidores directos del factor Xa (apixabán, rivaroxabán, edoxabán), el antídoto dirigido es andexanet alfa; cuando no está disponible en el hospital, el CCP 4F (25–50 UI/kg) constituye la alternativa de rescate más utilizada en emergencias quirúrgicas.",
                            "La heparina no fraccionada (HNF) se revierte completamente mediante sulfato de protamina a razón de 1 mg por cada 100 UI de HNF administradas en las últimas horas (máximo 50 mg en infusión lenta para evitar hipotensión y broncoespasmo). Las heparinas de bajo peso molecular (enoxaparina) solo son revertidas parcialmente (~60 %) por la protamina; además, en hemorragias no vitales por ACODs suele bastar suspender el fármaco dado su vida media corta (8–14 horas).",
                            "Respecto a los antiagregantes plaquetarios (aspirina, clopidogrel, ticagrelor), en pacientes con stent coronario reciente debe ponderarse cuidadosamente el altísimo riesgo de trombosis de stent junto con cardiología antes de suspenderlos en cirugía electiva. En hemorragia quirúrgica mayor refractaria por aspirina o tienopiridinas irreversibles puede considerarse transfusión plaquetaria (aunque es ineficaz para ticagrelor por su unión reversible circulante); nunca transfundas plaquetas profilácticamente sin sangrado ni evidencia de beneficio.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 74 años que toma warfarina por fibrilación auricular ingresa con perforación colónica y sangrado activo; INR 4.6, PA 88/54 mmHg. ¿Cuál es el esquema óptimo de reversión antes de entrar a quirófano?",
                            "respuesta": "Administración inmediata de concentrado de complejo protrombínico de 4 factores (CCP 4F) guiado por peso/INR (reversión en minutos con mínimo volumen) MÁS vitamina K 10 mg IV lenta para sostener el efecto y evitar rebote del INR.",
                        },
                    },
                    {
                        "titulo": "Hemostasia quirúrgica técnica y agentes hemostáticos tópicos",
                        "rotulos": [
                            "Hemostasia mecánica",
                            "Agentes pasivos",
                            "Trombina y matrices",
                            "Sellantes de fibrina",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Mecanismos de acción de los agentes hemostáticos mecánicos, biológicos activos y sellantes sobre la cascada.",
                        ),
                        "puntos": [
                            "Ningún producto tópico sustituye a la hemostasia quirúrgica clásica: compresión digital directa paciente, ligadura o sutura por transfixión en vasos identificables, clips metálicos/poliméricos y energía térmica controlada (electrocirugía monopolar, bipolar o ultrasónica). Utilizar agentes hemostáticos para compensar un vaso arterial mal ligado conduce a resangrado posoperatorio catastrófico y formación de hematomas infectados.",
                            "Los hemostáticos mecánicos o pasivos —celulosa oxidada regenerada, esponjas de gelatina absorbible y colágeno microfibrilar— actúan proporcionando un andamiaje físico que concentra plaquetas y activa la fase de contacto. Son ideales para sangrado en capa o rezumado leve en pacientes con coagulación íntegra; deben retirarse o usarse en la mínima cantidad posible en espacios confinados (conducto espinal, agujeros óseos o cerca de nervios) porque se expanden y generan compresión o granulomas.",
                            "Los agentes biológicos activos contienen trombina tópica (sola o combinada en matriz fluida de gelatina-trombina) y funcionan directamente sobre el fibrinógeno del propio paciente formando un coágulo incluso en presencia de coagulopatía leve o antiagregación. Las matrices fluidas se adaptan con gran eficacia a sangrados venosos profundos, lechos hepáticos o espacios retroperitoneales estrechos donde resulta difícil aplicar compresión plana.",
                            "Los sellantes de fibrina combinan fibrinógeno y trombina humanos exógenos para formar instantáneamente una capa elástica sellante sin depender de los factores circulantes del enfermo; resultan especialmente valiosos en superficies friables como bazo, parénquima hepático o anastomosis vasculares. Recuerda que los adhesivos sintéticos (cianoacrilato) se reservan para cierre cutáneo superficial sin tensión y jamás deben entrar en contacto con el interior de cavidades o tejidos infectados.",
                        ],
                    },
                    {
                        "titulo": "Seguridad transfusional, sangre O negativo y consentimiento NOM-004",
                        "rotulos": [
                            "Tipificación y O Rh(−)",
                            "Doble verificación",
                            "Consumo y registro",
                            "Alternativas PBM",
                        ],
                        "puntos": [
                            "En una hemorragia catastrófica que no admite espera de pruebas cruzadas (20–45 minutos), se administra sangre sin cruzar tipo O: preferentemente O Rh negativo en mujeres en edad fértil (para prevenir aloinmunización anti-D y enfermedad hemolítica del recién nacido) y O Rh positivo aceptable en varones adultos o mujeres fuera de edad fértil para preservar inventarios escasos de O negativo. En cuanto el banco de sangre tipifique al paciente se migra a sangre grupo-específica.",
                            "La causa más frecuente de reacción hemolítica aguda letal continúa siendo el error humano de identificación de la muestra o de la bolsa junto a la cama. Cumplir estrictamente la doble verificación independiente (dos profesionales cotejando nombre completo, fecha de nacimiento, expediente, grupo ABO/Rh, número de unidad y caducidad) antes de iniciar cada paquete constituye una barrera insustituible de seguridad hospitalaria.",
                            "Conforme a la NOM-004-SSA3-2012 y normatividad de medicina transfusional, toda transfusión electiva requiere carta de consentimiento informado firmada por el paciente (o representante) y dos testigos tras explicar riesgos y beneficios. En urgencias vitales donde el paciente está inconsciente o el retraso compromete la vida, se actúa documentando la justificación médica por escrito con firma de dos médicos y registrando lotes, hora de inicio/término y signos vitales seriados.",
                            "Finalmente, el manejo moderno de la sangre del paciente (Patient Blood Management) reduce transfusiones desde antes del quirófano: detectar y tratar anemia ferropénica preoperatoria con hierro oral o intravenoso, suspender anticoagulantes en el intervalo correcto sin puenteos innecesarios, minimizar pérdidas iatrogénicas por flebotomías excesivas, recuperar sangre intraoperatoria (cell saver) en cirugías seleccionadas limpias y mantener normotermia durante todo el acto operatorio.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Reversión urgente de anticoagulantes en cirugía de emergencia",
                    "columnas": ["Anticoagulante", "Reversión de elección", "Alternativa / Nota práctica"],
                    "filas": [
                        ["Warfarina (AVK)", "CCP 4 factores + Vitamina K 5–10 mg IV", "PFC solo si no hay disponibilidad de CCP 4F"],
                        ["Dabigatrán (anti-IIa)", "Idarucizumab 5 g IV", "Hemodiálisis en caso extremo refractario"],
                        ["Apixabán / Rivaroxabán (anti-Xa)", "Andexanet alfa", "CCP 4 factores (25–50 UI/kg) si no hay andexanet"],
                        ["Heparina no fraccionada", "Protamina 1 mg por 100 UI HNF", "Máximo 50 mg en infusión lenta"],
                        ["HBPM (enoxaparina)", "Protamina (reversión parcial ~60 %)", "Depende del tiempo transcurrido desde la dosis"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar transfusión de concentrado eritrocitario a un paciente estable sin sangrado ni cardiopatía grave con Hb >=7 g/dL.",
                    "Administrar cristaloides en grandes volúmenes durante choque hemorrágico en lugar de activar prontamente PTM 1:1:1 y TXA.",
                    "Olvidar la vitamina K IV al revertir warfarina con CCP 4 factores (rebote inevitable del INR horas después).",
                    "Ignorar la hipocalcemia ionizada inducida por citrato durante una transfusión masiva (causa hipotensión refractaria y coagulopatía).",
                ],
                "perlas": [
                    "La historia clínica dirigida de sangrado supera ampliamente a los tiempos de coagulación rutinarios en pacientes sanos.",
                    "Estrategia restrictiva AABB 2023: transfunde CE con Hb <7 g/dL en adultos estables, una unidad a la vez, reevaluando después.",
                    "En trauma grave con sangrado activo, el TXA (1 g + 1 g) ofrece máximo beneficio cuando se inicia dentro de las primeras 3 horas.",
                    "El CCP 4 factores revierte warfarina en minutos con mínimo volumen, pero siempre requiere vitamina K IV concomitante.",
                    "Una transfusión masiva rápida sin reposición de calcio termina perpetuando hipotensión y coagulopatía por quelación de citrato.",
                    "Los hemostáticos tópicos son coadyuvantes para sangrado en capa; nunca sustituyen la ligadura ni el control quirúrgico de un vaso mayor.",
                ],
            },
            "guion": {
                "entrada": "Pocas situaciones ponen tanto a prueba la sangre fría de un cirujano como el sangrado grave. En este tema dominarás desde el tamizaje preoperatorio racional hasta la transfusión masiva 1:1:1, la reversión de anticoagulantes modernos y el uso preciso de hemostáticos tópicos.",
                "puentes": [
                    "Iniciemos por las fases de la hemostasia y por qué una buena historia de sangrado supera a los laboratorios rutinarios.",
                    "Ahora repasemos los umbrales restrictivos AABB 2023, cuándo transfundir plasma o plaquetas y cómo diferenciar TRALI de TACO.",
                    "En tercer lugar desplegaremos el protocolo de transfusión masiva 1:1:1, el diamante letal, el calcio y el ácido tranexámico.",
                    "Después aprenderemos el antídoto exacto para cada anticoagulante: warfarina, dabigatrán, inhibidores Xa y heparinas.",
                    "Pasemos luego al quirófano para comparar hemostáticos mecánicos, matrices de trombina y sellantes de fibrina.",
                    "Cerraremos con seguridad transfusional, sangre O negativa sin cruzar, consentimiento NOM-004 y manejo del capital sanguíneo.",
                ],
                "cierre": "Controlar el sangrado no solo ocurre con una pinza en el quirófano: empieza antes de incidir, continúa con hemoderivados exactos y se sella con criterio fisiológico impecable.",
            },
            "tarjetas": [
                card("¿Cuál es la herramienta diagnóstica más sensible para detectar riesgo de sangrado preoperatorio en un paciente aparentemente sano?", "Una historia clínica dirigida de sangrado (cirugías/extracciones previas, equimosis, historia familiar y fármacos/herbolaria) sobre pruebas rutinarias."),
                card("¿Qué ventaja clínica aportan las pruebas viscoelásticas (TEG/ROTEM) frente a TP y TTPa en hemorragia masiva?", "Evalúan en tiempo real iniciación, fuerza del coágulo (plaquetas y fibrinógeno) y fibrinólisis, permitiendo reposición dirigida."),
                card("Según las guías AABB 2023, ¿cuál es el umbral restrictivo de Hb para transfundir concentrado eritrocitario en adultos estables sin cardiopatía grave?", "Hemoglobina <7 g/dL, transfundiendo una unidad a la vez y reevaluando antes de indicar otra (aumenta ~1 g/dL por unidad)."),
                card("¿Qué diferencia clínicamente a TRALI de TACO tras una transfusión de hemoderivados?", "TACO es sobrecarga cardiogénica (hipertensión, BNP alto, responde a diurético); TRALI es lesión pulmonar no cardiogénica en <=6 h con hipotensión e infiltrados bilaterales."),
                card("¿Cuál es la proporción estándar recomendada de componentes en un protocolo de transfusión masiva (PTM)?", "Relación balanceada 1:1:1 (concentrado eritrocitario : plasma fresco congelado : plaquetas), restringiendo cristaloides."),
                card("¿Qué componentes integran el llamado 'diamante letal' en el choque hemorrágico grave?", "Hipotermia, acidosis metabólica, coagulopatía e hipocalcemia aguda (por quelación de citrato en hemoderivados)."),
                card("¿Cuál es la dosis y ventana temporal óptima del ácido tranexámico (TXA) en hemorragia mayor por trauma?", "1 g IV en 10 minutos seguido de 1 g IV en 8 horas; máximo beneficio dentro de las primeras 3 horas del inicio del sangrado."),
                card("¿Por qué al revertir warfarina con concentrado de complejo protrombínico (CCP 4F) siempre debe añadirse vitamina K IV?", "Porque los factores del CCP tienen vida media corta; sin vitamina K (5–10 mg IV) el INR vuelve a elevarse horas después."),
                card("¿Cuáles son los antídotos específicos aprobados para dabigatrán y para inhibidores del factor Xa (apixabán/rivaroxabán)?", "Idarucizumab para dabigatrán; andexanet alfa para inhibidores Xa (o CCP 4 factores como alternativa si no está disponible)."),
                card("¿Cómo actúa el sulfato de protamina sobre la heparina no fraccionada y cuál es su límite de dosis?", "Revierte completamente a razón de 1 mg por cada 100 UI de HNF reciente (máximo 50 mg en infusión lenta)."),
                card("¿En qué situación debe preferirse sangre O Rh negativo sin cruzar durante una emergencia vital?", "Preferentemente en mujeres en edad fértil con hemorragia catastrófica para prevenir aloinmunización anti-D."),
                card("¿En qué se diferencia un sellante de fibrina de un hemostático mecánico (ej. celulosa oxidada)?", "El sellante aporta fibrinógeno y trombina exógenos formando un coágulo incluso con coagulopatía; el mecánico solo provee andamiaje y requiere coagulación funcional."),
            ],
            "preguntas": [
                preg(
                    "Un varón sano de 28 años sin antecedentes de sangrado ni toma de fármacos será operado de hernioplastia inguinal electiva. ¿Qué actitud sobre pruebas de coagulación preoperatorias respalda la evidencia?",
                    [
                        "No solicitar TP ni TTPa rutinarios si la historia clínica y exploración de sangrado son completamente negativas",
                        "Solicitar obligatoriamente TP, TTPa, fibrinógeno y TEG en todo adulto",
                        "Diferir la cirugía hasta realizar dos tiempos de sangrado repetidos",
                        "Transfundir una unidad profiláctica de plasma antes de inducir anestesia",
                    ],
                    0,
                    "En cirugía menor sin historia ni factores de riesgo de sangrado, las pruebas de coagulación rutinarias no predicen hemorragia y generan falsos positivos.",
                ),
                preg(
                    "Un paciente de 55 años hospitalizado y hemodinámicamente estable, sin síndrome coronario ni hemorragia activa, presenta Hb de 7.3 g/dL. De acuerdo con AABB 2023, ¿cuál es la conducta apropiada?",
                    [
                        "Transfundir 2 unidades de concentrado eritrocitario para llevar Hb >10 g/dL",
                        "No transfundir (mantener umbral restrictivo <7 g/dL) y vigilar clínicamente",
                        "Administrar una unidad de plasma fresco congelado",
                        "Transfundir inmediatamente plaquetas profilácticas",
                    ],
                    1,
                    "Las guías AABB 2023 recomiendan estrategia restrictiva (<7 g/dL) en adultos estables sin cardiopatía isquémica ni hemorragia activa.",
                ),
                preg(
                    "Dos horas después de recibir tres unidades de plasma y dos de eritrocitos, una paciente de 78 años desarrolla disnea aguda, hipertensión arterial de 178/98 mmHg, crepitantes bibasales, ingurgitación yugular y elevación marcada de BNP. ¿Cuál es el diagnóstico más probable?",
                    [
                        "Lesión pulmonar aguda por transfusión (TRALI)",
                        "Reacción febril no hemolítica benigna",
                        "Sobrecarga circulatoria asociada a transfusión (TACO)",
                        "Anafilaxia por déficit de IgA",
                    ],
                    2,
                    "La hipertensión arterial, distensión yugular y BNP elevado distinguen TACO (cardiogénica, responde a diuréticos y oxigenoterapia) de TRALI.",
                ),
                preg(
                    "¿Cuál es la causa fisiopatológica más importante de hipotensión refractaria y empeoramiento de la coagulopatía tras transfundir rápidamente 8 unidades de sangre en trauma mayor?",
                    [
                        "Hipercalcemia ionizada por destrucción eritrocitaria",
                        "Exceso de ácido tranexámico en sangre almacenada",
                        "Alcalosis metabólica extrema inducida por lactato",
                        "Hipocalcemia aguda ionizada secundaria a quelación por el citrato de las bolsas",
                    ],
                    3,
                    "El citrato anticoagulante quela calcio ionizado; cuando el hígado hipoperfundido no lo metaboliza, cae el Ca2+ afectando miocardio y cascada de coagulación.",
                ),
                preg(
                    "Un paciente que toma dabigatrán por fibrilación auricular presenta choque hemorrágico por ruptura esplénica y requiere laparotomía urgente. ¿Qué antídoto revierte de forma específica su anticoagulación?",
                    [
                        "Idarucizumab intravenoso",
                        "Sulfato de protamina en bolo rápido",
                        "Vitamina K oral durante tres días",
                        "Desmopresina intranasal aislada",
                    ],
                    0,
                    "Idarucizumab es el anticuerpo monoclonal fragmentado específico que revierte de inmediato al inhibidor directo de trombina dabigatrán.",
                ),
                preg(
                    "Una paciente de 69 años en tratamiento con warfarina requiere laparotomía de urgencia por vólvulo isquémico con INR de 5.2. ¿Cuál es la combinación de reversión correcta?",
                    [
                        "Suspender warfarina y esperar 48 horas sin administrar antídotos",
                        "Concentrado de complejo protrombínico de 4 factores (CCP 4F) MÁS vitamina K IV lenta",
                        "Sulfato de protamina a dosis máxima de 50 mg",
                        "Únicamente ácido tranexámico en infusión de 8 horas",
                    ],
                    1,
                    "El CCP 4F corrige el INR en minutos con escaso volumen; la vitamina K IV sostiene la síntesis hepática para impedir el rebote tardío.",
                ),
                preg(
                    "Durante una hepatectomía parcial en un paciente con coagulopatía leve persiste sangrado en capa difuso sobre el parénquima cruento pese a ligadura de vasos visibles. ¿Qué agente tópico actúa eficazmente sin depender totalmente de los factores circulantes del enfermo?",
                    [
                        "Cianoacrilato líquido sobre todo el hígado",
                        "Polvo de talco quirúrgico estéril",
                        "Sellante de fibrina (aporta fibrinógeno y trombina exógenos)",
                        "Gasa seca empapada en agua oxigenada pura",
                    ],
                    2,
                    "El sellante de fibrina provee fibrinógeno y trombina listos para formar malla de fibrina directamente sobre parénquimas friables.",
                ),
                preg(
                    "Un paciente de 34 años ingresa inconsciente con choque hemorrágico grado IV y se requieren paquetes eritrocitarios inmediatos antes de completar pruebas cruzadas. ¿Cuál es la conducta segura respecto al consentimiento y grupo sanguíneo?",
                    [
                        "Esperar 45 minutos hasta obtener pruebas cruzadas y firma de un familiar",
                        "Administrar cualquier sangre disponible independientemente del sistema ABO",
                        "No documentar nada en el expediente porque es una emergencia",
                        "Administrar sangre O sin cruzar (O Rh− si mujer en edad fértil) dejando constancia escrita de la urgencia vital firmada por dos médicos",
                    ],
                    3,
                    "En urgencia vital inmediata se emplea sangre O sin cruzar y se documenta la excepción de consentimiento firmada por dos médicos conforme a la NOM-004.",
                ),
            ],
            "caso": {
                "titulo": "Quirófano nocturno: anticoagulado en choque hemorrágico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a urgencias un varón de 73 años con traumatismo abdominal cerrado, PA 76/48 mmHg, FC 128 lpm, eFAST con líquido libre abundante en Morrison y antecedente de tomar apixabán 5 mg c/12 h (última toma hace 5 horas). ¿Cuál es tu prioridad inicial de reanimación?",
                        "opciones": [
                            {"t": "Infundir 4 litros rápidos de NaCl 0.9 % hasta normalizar la presión y esperar 1 hora la Hb basal", "ok": False, "ir": "n1", "fb": "Peligroso: los cristaloides masivos diluyen factores, empeoran acidosis e hipotermia y retrasan la reanimación hemostática."},
                            {"t": "Activar protocolo de transfusión masiva (1:1:1), administrar ácido tranexámico 1 g IV temprano y solicitar reversión urgente de apixabán rumbo a quirófano", "ok": True, "ir": "n2", "fb": "Respuesta de alto nivel: reanimación hemostática temprana, control del tiempo de TXA y planeación quirúrgica sin demoras."},
                            {"t": "Suspender únicamente la siguiente dosis de apixabán y observar en cama durante 24 horas", "ok": False, "ir": "n1", "fb": "Mortal: el paciente está en choque hemorrágico franco con sangrado activo intraabdominal."},
                        ],
                    },
                    "n2": {
                        "texto": "Tu hospital NO cuenta con andexanet alfa esta noche, pero sí tiene concentrado de complejo protrombínico de 4 factores (CCP 4F) y sulfato de protamina. ¿Cuál indicas para revertir el apixabán en esta emergencia?",
                        "opciones": [
                            {"t": "Administrar sulfato de protamina 50 mg IV porque sirve para todos los anticoagulantes", "ok": False, "ir": "n2", "fb": "Incorrecto: la protamina solo revierte heparinas (completa HNF y parcial HBPM), no los inhibidores del factor Xa."},
                            {"t": "Administrar vitamina K oral y esperar hasta mañana", "ok": False, "ir": "n2", "fb": "Inútil: la vitamina K no revierte a los inhibidores directos del factor Xa."},
                            {"t": "Administrar CCP de 4 factores (25–50 UI/kg IV) como alternativa de rescate avalada ante indisponibilidad de andexanet alfa", "ok": True, "ir": "n3", "fb": "Excelente decisión: ante la falta de andexanet alfa, el CCP 4F es la estrategia de rescate para hemorragia vital por apixabán."},
                        ],
                    },
                    "n3": {
                        "texto": "En quirófano ya recibiste 6 unidades de CE, 6 de PFC y 1 aféresis plaquetaria; persiste hipotensión de 84/50 mmHg a pesar de empaquetamiento hepático, pH 7.21, temperatura 34.8 °C y calcio ionizado de 0.78 mmol/L. ¿Qué acción fisiológica inmediata falta para rescatar al paciente?",
                        "opciones": [
                            {"t": "Corregir el diamante letal: administrar calcio IV de inmediato, calentar activamente al paciente (>36 °C) y continuar control quirúrgico de daños", "ok": True, "ir": "fin", "fb": "Precisión crítica: trataste la hipocalcemia por citrato y la hipotermia que bloqueaban la contractilidad miocárdica y la coagulación."},
                            {"t": "Colocar exclusivamente celulosa oxidada en el abdomen cerrado y detener la transfusión", "ok": False, "ir": "n3", "fb": "Insuficiente: la celulosa oxidada no corrige hipocalcemia, acidosis ni hipotermia en choque grado IV."},
                            {"t": "Aplicar furosemida IV para descartar TACO", "ok": False, "ir": "n3", "fb": "Peligroso: empeoraría el colapso circulatorio en pleno choque hemorrágico no controlado."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con brillantez. Activaste PTM 1:1:1 y TXA temprano, elegiste reversión de rescate adecuada para apixabán y rompiste el diamante letal corrigiendo calcio y temperatura.",
                    },
                },
            },
            "guias": [
                {"nombre": "AABB — Red Blood Cell Transfusion: 2023 International Guidelines (Carson JL et al., JAMA)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37824153/"},
                {"nombre": "ACS TQIP — Best Practices Guidelines in Imaging and Massive Transfusion in Trauma", "anio": 2024, "url": "https://www.facs.org/quality-programs/trauma/quality/best-practices-guidelines/"},
                {"nombre": "CHEST Clinical Practice Guideline — Perioperative Management of Antithrombotic Therapy (Douketis JD et al.)", "anio": 2022, "url": "https://journal.chestnet.org/article/S0012-3692(22)01359-9/fulltext"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b1-infecciones-profilaxis-quirurgica",
            "numero": 5,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Infecciones quirúrgicas y antibioticoterapia profiláctica",
            "subtitulo": "Clasificación de heridas (limpia a sucia), profilaxis antibiótica ASHP/IDSA/SIS, prevención e identificación de ISQ (CDC) y control de foco",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación I–IV, profilaxis <=60 min con cefazolina, redosificación, paquete CDC de ISQ y principios de control de foco",
            "preguntaInicial": "Un paciente de 128 kg con alergia no grave a penicilina ingresa a colectomía electiva; al día 6 posoperatorio presenta fiebre de 38.6 °C, eritema perilesional y secreción turbia: ¿qué dosis y momento de profilaxis antibiótica correspondían, cómo clasificas su herida y qué diferencia una ISQ superficial de un absceso de órgano/espacio?",
            "resumen": {
                "intro": "La infección de sitio quirúrgico (ISQ) representa una de las infecciones asociadas a la atención de la salud más frecuentes, costosas y prevenibles en Cirugía General: prolonga la hospitalización entre 7 y 11 días y multiplica por dos a once el riesgo de mortalidad posoperatoria. Evitarla no depende de recetar antibióticos de amplio espectro durante una semana después de operar, sino de clasificar correctamente el riesgo de la herida, administrar la profilaxis exacta en el momento oportuno, cumplir el paquete preventivo perioperatorio CDC y ejecutar control quirúrgico temprano del foco cuando la infección ya se ha establecido.",
                "secciones": [
                    {
                        "titulo": "Clasificación tradicional de heridas quirúrgicas (clases I a IV)",
                        "rotulos": [
                            "Clase I (limpia)",
                            "Clase II (limpia-cont.)",
                            "Clase III (contaminada)",
                            "Clase IV (sucia)",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-isq-profilaxis",
                            "Clasificación de heridas I–IV, reglas de profilaxis antibiótica, categorías CDC de ISQ y control de foco.",
                        ),
                        "puntos": [
                            "La clasificación de heridas de los CDC/ACS agrupa cada procedimiento en cuatro categorías según el grado estimado de contaminación bacteriana intraoperatoria y predice de manera robusta la incidencia basal de infección de sitio quirúrgico. La herida Clase I (limpia) corresponde a cirugías electivas sin inflamación aguda, sin falla de técnica estéril y sin apertura de tracto respiratorio, digestivo, genital ni urinario (por ejemplo hernioplastia sin malla, tiroidectomía o cirugía de mama), con riesgo basal de ISQ inferior al 2 %.",
                            "La herida Clase II (limpia-contaminada) abarca intervenciones donde se abre bajo condiciones controladas y sin derrame significativo alguno de los tractos respiratorio, gastrointestinal, genitourinario o hepatobiliar (por ejemplo colecistectomía electiva sin bilis infectada, gastrectomía o colectomía preparada), asociando un riesgo basal de ISQ del 2 al 10 %. En esta categoría la profilaxis antibiótica preoperatoria dirigida está prácticamente siempre indicada.",
                            "La herida Clase III (contaminada) incluye heridas traumáticas abiertas recientes (<4 horas), violaciones mayores de la técnica estéril, derrame franco o macroscópico del contenido gastrointestinal o incisiones sobre inflamación aguda no purulenta (como colecistitis aguda sin pus ni apendicitis flemonosa no perforada), elevando el riesgo de ISQ hasta el 10–20 %. Exige lavado riguroso, profilaxis o terapia empírica corta según hallazgos y vigilancia estrecha.",
                            "La herida Clase IV (sucia o infectada) comprende heridas traumáticas antiguas con tejido desvitalizado retenido, cuerpos extraños o contaminación fecal, vísceras perforadas y presencia de inflamación clínica con pus franca (peritonitis fecal, absceso intraabdominal, apendicitis perforada). Su tasa de ISQ supera el 30 a 40 % si se cierra primariamente la piel; por ello aquí ya no se habla de 'profilaxis', sino de antibioticoterapia terapéutica junto con control quirúrgico completo del foco.",
                        ],
                    },
                    {
                        "titulo": "Principios farmacológicos de la profilaxis antibiótica quirúrgica",
                        "rotulos": [
                            "Ventana <=60 minutos",
                            "Elección y dosis peso",
                            "Redosificación intraop.",
                            "Suspensión al cierre",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Relación entre inóculo bacteriano, barrera endotelial/tisular y ventana bactericida antes de la incisión.",
                        ),
                        "puntos": [
                            "El principio básico de la profilaxis antimicrobiana (ASHP/IDSA/SIS) es alcanzar concentraciones bactericidas en suero y tejidos ANTES de realizar la primera incisión y mantenerlas hasta el cierre. El fármaco debe iniciar dentro de los 60 minutos previos al corte (idealmente 15–30 minutos para cefalosporinas); las únicas excepciones que exigen iniciar dentro de los 120 minutos previos por infusión lenta obligada son la vancomicina y las fluoroquinolonas (para evitar síndrome del hombre rojo o arritmias).",
                            "La cefazolina constituye el pilar universal en la mayoría de cirugías limpias con prótesis/alto riesgo y limpias-contaminadas no colónicas por su excelente cobertura frente a Staphylococcus aureus sensible a meticilina, estreptococos y bacilos gramnegativos comunes. La dosis se ajusta obligatoriamente por peso: 2 g IV en adultos <120 kg y 3 g IV en pacientes >=120 kg; en cirugía colorrectal se añade cobertura anaerobia (cefazolina + metronidazol 500 mg IV o cefoxitina/ertapenem).",
                            "Ante procedimientos prolongados o sangrado importante, una sola dosis inicial resulta insuficiente. Se debe redosificar en quirófano cada dos semividas del antibiótico a partir de la hora de la primera infusión (para cefazolina cada 4 horas; para cefoxitina cada 2 horas; para metronidazol cada 12 horas) y también siempre que ocurra una pérdida hemática intraoperatoria mayor de 1,500 mL en adultos, garantizando niveles tisulares eficaces hasta colocar el último punto.",
                            "En procedimientos limpios y limpios-contaminados no complicados, la guía CDC 2017 establece firmemente NO administrar dosis profilácticas adicionales una vez cerrada la incisión quirúrgica, incluso si existen drenajes colocados. Prolongar antibióticos profilácticos durante días no reduce un solo caso adicional de ISQ, pero dispara la colitis por Clostridioides difficile, la nefrotoxicidad, el gasto hospitalario y la selección de bacterias multirresistentes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 128 kg con cirugía abdominal abierta que ya lleva 4 h 15 min de duración y ha sangrado 1,700 mL recibió cefazolina 2 g IV 30 minutos antes de la incisión. Identifica dos errores o necesidades de ajuste en su profilaxis.",
                            "respuesta": "1) Por pesar >=120 kg debió recibir cefazolina 3 g IV (no 2 g). 2) Tanto por superar 4 horas (dos semividas de cefazolina) como por sangrado >1,500 mL, requiere redosificación intraoperatoria inmediata con 3 g IV.",
                        },
                    },
                    {
                        "titulo": "Paquete preventivo perioperatorio CDC/ACS para reducir ISQ",
                        "rotulos": [
                            "Antisepsia y vello",
                            "Glucemia y normotermia",
                            "Descolonización nasal",
                            "Preparación intestinal",
                        ],
                        "puntos": [
                            "El cuidado cutáneo previo al corte suma reducciones aditivas de riesgo: indicar baño corporal con jabón o antiséptico al menos la noche anterior; en quirófano, NO rasurar el vello con navaja (produce microabrasiones que multiplican la colonización bacteriana) sino recortarlo con rasuradora eléctrica (clipper) inmediatamente antes de la cirugía solo cuando estorbe; y preparar la piel preferentemente con solución alcohólica de clorhexidina al 2 % (respetando tiempo de secado para evitar incendios quirúrgicos).",
                            "Dos pilares fisiológicos controlables durante la operación son la glucemia y la temperatura. La guía CDC 2017 exige mantener glucemia perioperatoria menor de 200 mg/dL en TODOS los pacientes quirúrgicos (con o sin diagnóstico previo de diabetes) y preservar normotermia estricta (>36.0 °C) mediante mantas de aire caliente forzado y líquidos entibiados. Incluso una hipotermia leve de 1.5 °C triplica la tasa de infección al causar vasoconstricción cutánea e hipoxia local.",
                            "En cirugías limpias de muy alto impacto —artroplastias protésicas, cirugía cardiaca o colocación selectiva de implantes mayores—, el cribado preoperatorio de portadores nasales de Staphylococcus aureus seguido de descolonización con mupirocina nasal al 2 % y baños de clorhexidina reduce significativamente la ISQ estafilocócica. Por el contrario, las guías CDC desaconsejan aplicar de rutina ungüentos, polvos o soluciones antimicrobianas tópicas sobre la incisión cerrada.",
                            "En cirugía colorrectal electiva, la evidencia moderna respalda combinar preparación mecánica intestinal con antibióticos orales no absorbibles (por ejemplo neomicina + metronidazol) junto con la profilaxis intravenosa habitual, logrando la mayor reducción descrita de ISQ y fuga anastomótica. Además, evitar sangre alogénica innecesaria, optimizar FiO2 en pacientes con función pulmonar normal durante el acto anestésico y respetar el tráfico mínimo dentro de quirófano completan el blindaje preventivo.",
                        ],
                    },
                    {
                        "titulo": "Clasificación clínica CDC de la infección de sitio quirúrgico (ISQ)",
                        "rotulos": [
                            "ISQ superficial",
                            "ISQ profunda",
                            "ISQ órgano/espacio",
                            "Ventana 30/90 días",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b1-svg-isq-profilaxis",
                            "Diferenciación anatómica y terapéutica entre ISQ incisional superficial, profunda y de órgano/espacio.",
                        ),
                        "puntos": [
                            "Los CDC definen la vigilancia epidemiológica de ISQ hasta 30 días después del procedimiento en la mayoría de operaciones generales y hasta 90 días cuando se implanta material protésico o malla permanente (hernioplastia protésica, prótesis ortopédica o vascular). Reconocer oportunamente el plano anatómico comprometido determina tanto la urgencia diagnóstica como si el paciente se resuelve en la cama o requiere intervención invasiva.",
                            "La ISQ incisional superficial compromete exclusivamente piel y tejido celular subcutáneo y se diagnostica por drenaje purulento, cultivo positivo de tejido superficial, signos inflamatorios locales (dolor, tumefacción, eritema, calor) o reapertura deliberada por el cirujano. Su manejo estándar consiste en abrir los puntos afectados, drenar, lavar y desbridar localmente; en pacientes inmunocompetentes sin celulitis extensa ni datos sistémicos NO suele requerir antibióticos sistémicos.",
                            "La ISQ incisional profunda afecta planos profundos de tejidos blandos como fascia y músculo. Cursa con drenaje purulento desde el plano profundo, dehiscencia espontánea febril o absceso subfascial detectado por exploración o imagen; exige cultivo dirigido, drenaje y desbridamiento quirúrgico amplio (siempre evaluando integridad de mallas si existen) y cobertura antibiótica sistémica empírica ajustada luego por antibiograma.",
                            "La ISQ de órgano o espacio involucra cualquier estructura anatómica más profunda que la pared abierta o manipulada durante la cirugía (por ejemplo absceso intraabdominal, empiema, fuga anastomótica encapsulada o infección periprotésica). Suele presentarse entre los días 5 y 14 con fiebre persistente, leucocitosis, íleo, taquicardia o PCR ascendente; se confirma con TC contrastada y exige drenaje percutáneo guiado o reintervención quirúrgica sumado a antibióticos sistémicos.",
                        ],
                    },
                    {
                        "titulo": "Principios del control de foco y selección antimicrobiana terapéutica",
                        "rotulos": [
                            "Pilares de control de foco",
                            "Cultivos y ajuste",
                            "Duración corta STOP-IT",
                            "Sepsis abdominal grave",
                        ],
                        "puntos": [
                            "En toda infección quirúrgica establecida —absceso, colecistitis gangrenosa, colangitis supurada, peritonitis o fascitis necrotizante— rige la máxima 'ningún antibiótico cura una colección purulenta cerrada'. El control de foco integra cuatro acciones rápidas: drenaje completo de abscesos (percutáneo o quirúrgico), desbridamiento de todo tejido necrótico o desvitalizado, remoción de cuerpos extraños/dispositivos infectados y corrección anatómica definitiva de la fuga o perforación.",
                            "Antes o al momento de drenar debe obtenerse muestra representativa para tinción de Gram y cultivo aeróbico/anaeróbico (evitando simples hisopados superficiales de bordes contaminados que confunden el diagnóstico). El tratamiento empírico inicial se selecciona según el foco anatómico y si la infección es comunitaria o nosocomial; en infecciones intrahospitalarias o pacientes sépticos recientes debe ampliarse cobertura frente a Pseudomonas y enterobacterias productoras de betalactamasas de espectro extendido (BLEE) o MRSA según flora local.",
                            "Una vez que se ha logrado un control quirúrgico o percutáneo ADECUADO del foco infeccioso intraabdominal, el landmark ensayo STOP-IT demostró que un esquema antibiótico corto fijo de 4 días completos ofrece exactamente las mismas tasas de curación y mortalidad que cursos prolongados de 8 a 10 días, disminuyendo efectos adversos y resistencia bacteriana. La excepción son infecciones sin control completo, abscesos residuales, bacteriemia estafilocócica o inmunosupresión grave.",
                            "Recuerda la regla del reloj en infecciones necrotizantes de tejidos blandos (fascitis necrotizante o gangrena de Fournier): el dolor desproporcionado respecto al aspecto cutáneo, la rápida progresión, la crepitación, el edema leñoso o el choque séptico obligan a llevar al paciente al quirófano de inmediato para desbridamiento radical hasta tejido sangrante viable. Cada hora de retraso incrementa drásticamente la mortalidad, independientemente de la potencia de los antibióticos administrados.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 50 años posoperada de apendicectomía por apendicitis perforada con absceso pélvico drenado por radiología intervencionista exitosamente. Hoy cumple día 4 de antibióticos IV, está afebril, tolerando dieta y con leucocitos normales. ¿Cuál es la duración óptima?",
                            "respuesta": "Suspender los antibióticos al completar 4 días efectivos posteriores al control adecuado del foco (evidencia STOP-IT). Prolongarlos sin foco residual aumenta resistencia y riesgo de C. difficile sin reducir recaídas.",
                        },
                    },
                    {
                        "titulo": "Alergia a penicilina, uso racional y prevención de multirresistencia",
                        "rotulos": [
                            "Reacción cruzada real",
                            "Alternativas seguras",
                            "Clostridioides difficile",
                            "Stewardship quirúrgico",
                        ],
                        "puntos": [
                            "Cerca del 10 % de los pacientes quirúrgicos reporta 'alergia a penicilina', pero menos del 1 % presenta alergia verdadera mediada por IgE. Evitar injustificadamente cefazolina eleva hasta un 50 % el riesgo de ISQ al recurrir a alternativas menos eficaces como clindamicina o vancomicina. Dado que la cefazolina NO comparte cadena lateral R1 con las penicilinas, puede emplearse con seguridad en la mayoría de alergias no graves o antiguas, reservando alternativas para anafilaxia severa comprobada o reacciones cutáneas graves (SCAR).",
                            "Cuando existe verdadera alergia mediada por IgE grave a betalactámicos (anafilaxia, broncoespasmo, angioedema), las alternativas de profilaxis para grampositivos son vancomicina (15 mg/kg IV, iniciando dentro de los 120 min previos) o clindamicina (900 mg IV en 60 min previos), añadiendo aztreonam, aminoglucósido o fluoroquinolona según corresponda si se requiere cobertura frente a bacilos gramnegativos. Para pacientes colonizados conocidos por MRSA siempre debe añadirse vancomicina a la profilaxis estándar.",
                            "La diarrea nosocomial posoperatoria con fiebre y leucocitosis tras recibir antibióticos profilácticos prolongados, cefalosporinas de tercera generación o clindamicina debe hacer sospechar de inmediato infección por Clostridioides difficile. El diagnóstico combina cuadro clínico con PCR de toxina o algoritmo GDH/toxinas en heces; el tratamiento de elección inicial se basa en fidaxomicina o vancomicina oral (nunca metronidazol IV solo en enfermedad grave ni loperamida).",
                            "El programa de optimización de antimicrobianos (PROA / stewardship) en Cirugía General exige cuatro hábitos diarios: elegir el espectro más estrecho efectivo, suspender profilaxis exactamente al cierre, desescalar el esquema empírico a las 48–72 horas en cuanto reporten cultivos y auditar periódicamente las tasas de cumplimiento del paquete ISQ. Un residente R1 disciplinado salva más vidas evitando antibióticos innecesarios que escalando indiscriminadamente a carbapenémicos.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de clasificación de heridas y riesgo basal de ISQ",
                    "columnas": ["Clase", "Descripción quirúrgica", "Riesgo ISQ", "Conducta antimicrobiana / cierre"],
                    "filas": [
                        ["I — Limpia", "Electiva, sin apertura de tractos ni inflamación", "<2 %", "Profilaxis solo si prótesis/alto riesgo; cierre primario"],
                        ["II — Limpia-contaminada", "Apertura controlada tracto GI/biliar/GU/resp.", "2–10 %", "Profilaxis <=60 min; suspender al cierre"],
                        ["III — Contaminada", "Derrame GI franco, inflamación no purulenta, trauma <4 h", "10–20 %", "Profilaxis/terapia corta; valorar piel según riesgo"],
                        ["IV — Sucia / Infectada", "Pus franca, perforación víscera, tejido necrótico", ">30–40 %", "Control de foco + antibiótico terapéutico; cierre terciario/secundario"],
                    ],
                },
                "banderas_rojas": [
                    "Prolongar la profilaxis antibiótica más allá del cierre cutáneo en cirugías limpias o limpias-contaminadas no complicadas.",
                    "Usar navaja de afeitar para rasurar el sitio quirúrgico en lugar de recortadora eléctrica (clipper).",
                    "Tratar una ISQ superficial sin celulitis sistémica únicamente con antibióticos orales sin abrir y drenar el tejido purulento.",
                    "Demorar el desbridamiento quirúrgico en sospecha de fascitis necrotizante esperando respuesta antibiótica o estudios de imagen.",
                ],
                "perlas": [
                    "Administra cefazolina dentro de los 60 minutos previos al corte (2 g estándar, 3 g si >=120 kg); vancomicina y quinolonas hasta 120 min antes.",
                    "Redosifica la profilaxis intraoperatoria cada dos semividas (cefazolina c/4 h) o ante pérdida hemática >1,500 mL.",
                    "La cefazolina no comparte cadena lateral R1 con las penicilinas y puede usarse con seguridad en la mayoría de alergias no graves.",
                    "La vigilancia CDC de ISQ abarca 30 días en cirugía general y se extiende a 90 días cuando se implanta una prótesis o malla.",
                    "En sepsis intraabdominal con control de foco adecuado, 4 días de antibióticos efectivos bastan (evidencia STOP-IT).",
                    "La tríada preventiva de quirófano CDC exige clorhexidina alcohólica, normotermia >36 °C y glucemia <200 mg/dL en todo paciente.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque de principios biológicos con una de las complicaciones más vigiladas en cualquier hospital del mundo: las infecciones quirúrgicas. Hoy aprenderás a clasificar cada herida, clavar la profilaxis antibiótica exacta, cumplir el paquete CDC y ejecutar control oportuno del foco.",
                "puentes": [
                    "Comencemos por la clasificación clásica de heridas I a IV para predecir el riesgo real antes de tomar el bisturí.",
                    "Ahora repasemos las reglas farmacológicas exactas de la profilaxis: momento, dosis por peso, redosificación y suspensión al cierre.",
                    "En tercer lugar integraremos el paquete preventivo CDC/ACS: clorhexidina, no rasurar, normotermia y control glucémico.",
                    "Después aprenderemos a distinguir con precisión clínica entre ISQ superficial, profunda y de órgano o espacio.",
                    "Revisaremos luego los pilares del control quirúrgico de foco, la evidencia STOP-IT de 4 días y las infecciones necrotizantes.",
                    "Terminaremos aclarando mitos sobre alergia a penicilina, prevención de C. difficile y liderazgo del residente en optimización antimicrobiana.",
                ],
                "cierre": "Recuerda siempre: la mejor prevención de infección quirúrgica no es dejar antibióticos una semana después, sino operar limpio, a temperatura normal, con dosis exacta antes del corte y drenar sin demora cuando existe un foco.",
            },
            "tarjetas": [
                card("¿Cómo se clasifican las cuatro clases de heridas quirúrgicas y cuál es su riesgo aproximado de ISQ?", "Clase I limpia (<2 %), Clase II limpia-contaminada (2–10 %), Clase III contaminada (10–20 %) y Clase IV sucia/infectada (>30–40 %)."),
                card("¿En qué ventana temporal previa a la incisión deben administrarse las cefalosporinas frente a vancomicina y fluoroquinolonas?", "Cefalosporinas (ej. cefazolina) dentro de 60 minutos previos; vancomicina y fluoroquinolonas dentro de 120 minutos previos por infusión lenta."),
                card("¿Cuál es la dosis estándar de profilaxis con cefazolina y cuándo se incrementa por peso corporal?", "2 g IV en adultos <120 kg y 3 g IV en pacientes con peso >=120 kg."),
                card("¿Cuándo debe redosificarse intraoperatoriamente el antibiótico profiláctico?", "Cada dos semividas del fármaco desde la dosis inicial (cefazolina cada 4 h) o cuando ocurre sangrado >1,500 mL."),
                card("Según CDC 2017, ¿cuándo debe suspenderse la profilaxis antibiótica en cirugías limpias y limpias-contaminadas no complicadas?", "Al momento de cerrar la incisión quirúrgica; NO deben darse dosis adicionales posoperatorias aunque haya drenajes."),
                card("¿Cuál es la meta glucémica obligatoria de la guía CDC 2017 para prevenir ISQ en todos los pacientes quirúrgicos?", "Glucemia menor de 200 mg/dL durante el periodo perioperatorio (con o sin antecedente de diabetes)."),
                card("¿Qué método de remoción de vello debe evitarse y cuál se recomienda si el vello interfiere con la incisión?", "Evitar navaja de afeitar (microlesiones); usar recortadora eléctrica (clipper) inmediatamente antes de operar solo si es necesario."),
                card("¿Cuánto tiempo abarca la vigilancia epidemiológica CDC para definir una infección de sitio quirúrgico (ISQ)?", "30 días tras la mayoría de cirugías generales y 90 días cuando se colocan implantes o prótesis/mallas permanentes."),
                card("¿Cuál es el manejo de elección de una ISQ incisional superficial aislada sin celulitis extensa ni datos sistémicos?", "Apertura de los puntos, drenaje, lavado y curaciones locales (sin necesidad rutinaria de antibióticos sistémicos en inmunocompetentes)."),
                card("Según el ensayo STOP-IT, ¿cuál es la duración óptima de antibióticos tras lograr un control quirúrgico/percutáneo adecuado de foco intraabdominal?", "Un esquema corto fijo de 4 días completos tras el control efectivo del foco."),
                card("¿Por qué la cefazolina puede administrarse en la mayoría de pacientes con antecedente de alergia no grave a penicilina?", "Porque no comparte la cadena lateral R1 responsable de la reacción cruzada alérgica con las penicilinas."),
                card("¿Cuál es el factor más determinante para reducir mortalidad en una infección necrotizante de tejidos blandos (ej. fascitis necrotizante)?", "El desbridamiento quirúrgico radical e inmediato hasta tejido sano sangrante (los antibióticos solos no salvan al paciente)."),
            ],
            "preguntas": [
                preg(
                    "Una colecistectomía laparoscópica electiva en la que se abre el conducto cístico sin derrame significativo de bilis infectada ni inflamación purulenta se clasifica como herida:",
                    [
                        "Clase II — Limpia-contaminada",
                        "Clase I — Limpia",
                        "Clase III — Contaminada",
                        "Clase IV — Sucia/Infectada",
                    ],
                    0,
                    "Abrir de manera controlada el tracto biliar, digestivo, urinario o respiratorio sin derrame macroscópico ni pus define la Clase II (limpia-contaminada).",
                ),
                preg(
                    "Un paciente de 130 kg ingresará a cirugía electiva de hernia ventral con malla. ¿Qué dosis y ventana temporal de cefazolina profiláctica indica la guía ASHP/IDSA/SIS?",
                    [
                        "1 g IV cuatro horas antes de la incisión",
                        "3 g IV iniciados dentro de los 60 minutos previos a la incisión",
                        "2 g IV justo al terminar de suturar la piel",
                        "2 g IV cada 8 horas durante los 5 días posteriores al cierre",
                    ],
                    1,
                    "En adultos >=120 kg la dosis correcta de cefazolina es 3 g IV dentro de los 60 minutos previos al corte, sin dosis posteriores al cierre.",
                ),
                preg(
                    "Durante una gastrectomía electiva que lleva 4 horas y 20 minutos de tiempo operatorio, con sangrado estimado de 1,800 mL, ¿qué medida profiláctica intraoperatoria es obligatoria?",
                    [
                        "No hacer nada porque una dosis inicial dura 24 horas en sangre",
                        "Suspender el procedimiento para tomar hemocultivos",
                        "Redosificar cefazolina en quirófano (se superaron 2 semividas y sangrado >1,500 mL)",
                        "Cambiar a antifúngico empírico de amplio espectro",
                    ],
                    2,
                    "Superar dos vidas medias (~4 h en cefazolina) o un sangrado >1,500 mL desploma las concentraciones tisulares y obliga a redosificar.",
                ),
                preg(
                    "¿Cuál de las siguientes prácticas NO está respaldada por la guía CDC 2017 para prevenir infección de sitio quirúrgico?",
                    [
                        "Preparación cutánea con solución alcohólica de clorhexidina",
                        "Mantener normotermia intraoperatoria (>36.0 °C)",
                        "Controlar glucemia perioperatoria por debajo de 200 mg/dL",
                        "Aplicar de rutina polvo o ungüento antibiótico tópico sobre la incisión cerrada",
                    ],
                    3,
                    "Las guías CDC 2017 desaconsejan expresamente aplicar antimicrobianos tópicos rutinarios sobre incisiones cerradas.",
                ),
                preg(
                    "Siete días después de una apendicectomía, un paciente sano y afebril presenta eritema de 1 cm y salida de pus escasa limitada estrictamente a piel y tejido celular subcutáneo, con fascia íntegra y sin síntomas sistémicos. ¿Cuál es el manejo de elección?",
                    [
                        "Abrir los puntos locales afectados, drenar el pus, lavar y realizar curaciones húmedas sin necesidad rutinaria de antibiótico sistémico",
                        "Iniciar meropenem + vancomicina IV durante 14 días sin abrir la herida",
                        "Aplicar cemento óseo impregnado con gentamicina sobre la piel intacta",
                        "Dejar la herida sellada y programar laparotomía exploradora",
                    ],
                    0,
                    "En una ISQ incisional superficial aislada sin celulitis extensa ni datos sistémicos, el drenaje local y cuidado abierto son curativos por sí solos.",
                ),
                preg(
                    "¿Cuál es la ventana temporal de vigilancia CDC para clasificar una infección profunda alrededor de una malla colocada en una hernioplastia incisional como ISQ?",
                    [
                        "Únicamente las primeras 48 horas",
                        "Hasta 90 días después del procedimiento (por tratarse de un implante permanente)",
                        "Solo los primeros 7 días posoperatorios",
                        "Exclusivamente durante la hospitalización inicial",
                    ],
                    1,
                    "La vigilancia CDC se extiende de 30 días (cirugía sin prótesis) a 90 días cuando se deja implantado material protésico o malla permanente.",
                ),
                preg(
                    "Según el ensayo clínico STOP-IT, un paciente con peritonitis secundaria cuyo foco fue controlado quirúrgica o percutáneamente de manera completa debe recibir antibiótico terapéutico durante:",
                    [
                        "14 días obligatorios aunque esté afebril y con leucocitos normales",
                        "21 días de carbapenémico intravenoso más antifúngico",
                        "Aproximadamente 4 días completos tras el control efectivo del foco",
                        "Al menos 10 días posteriores a normalizar la albúmina sérica",
                    ],
                    2,
                    "STOP-IT demostró equivalencia en curación y mortalidad con un curso corto fijo de ~4 días tras lograr control adecuado del foco intraabdominal.",
                ),
                preg(
                    "Un paciente reporta haber tenido una erupción leve por amoxicilina hace 15 años sin anafilaxia ni edema laríngeo. Ingresa a colecistectomía electiva y no tiene antecedente de MRSA. ¿Cuál es la conducta profiláctica óptima?",
                    [
                        "Omitir totalmente cualquier profilaxis antibiótica",
                        "Administrar obligatoriamente linezolid y aztreonam",
                        "Rechazar la cirugía durante tres meses",
                        "Administrar cefazolina IV estándar, pues no comparte cadena lateral R1 con las penicilinas",
                    ],
                    3,
                    "Evitar innecesariamente cefazolina eleva el riesgo de ISQ; al no compartir cadena lateral R1 con penicilinas, es segura salvo reacciones graves/anafilácticas comprobadas.",
                ),
            ],
            "caso": {
                "titulo": "De la profilaxis en quirófano al control oportuno de foco",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Preparas a un varón de 124 kg para colectomía derecha electiva por cáncer. Tiene antecedente de urticaria leve hace 20 años con penicilina (sin anafilaxia). El cirujano solicita profilaxis antibiótica preoperatoria. ¿Qué indicas?",
                        "opciones": [
                            {"t": "Cefazolina 3 g IV + metronidazol 500 mg IV iniciados dentro de los 60 minutos previos al corte (sin dosis después del cierre)", "ok": True, "ir": "n2", "fb": "Profilaxis impecable: ajustaste cefazolina por peso >=120 kg, añadiste cobertura anaerobia colorrectal y descartaste alergia cruzada grave."},
                            {"t": "Clindamicina sola al salir de quirófano durante 7 días continuos", "ok": False, "ir": "n1", "fb": "Triple error: cobertura gramnegativa inadecuada, inicio tardío tras el corte y prolongación innecesaria."},
                            {"t": "Cefazolina 1 g IV 3 horas antes de incidir sin cobertura anaerobia", "ok": False, "ir": "n1", "fb": "Subdosificación severa para 124 kg, momento demasiado temprano y falta de cobertura anaerobia colónica."},
                        ],
                    },
                    "n2": {
                        "texto": "La cirugía se alarga a 4 horas 30 minutos y existe sangrado acumulado de 1,650 mL. Además el anestesiólogo reporta glucemia de 225 mg/dL y temperatura esofágica de 35.1 °C. ¿Cuál es tu intervención inmediata?",
                        "opciones": [
                            {"t": "Esperar hasta el cierre para dar una sola dosis oral de amoxicilina y no intervenir la temperatura", "ok": False, "ir": "n2", "fb": "Aumenta gravemente el riesgo de ISQ al permitir niveles infraterapéuticos, hiperglucemia e hipotermia."},
                            {"t": "Redosificar cefazolina 3 g IV en quirófano, iniciar insulina para glucemia <200 mg/dL y activar calentamiento activo hasta >36 °C", "ok": True, "ir": "n3", "fb": "Excelente adherencia simultánea a las guías ASHP/IDSA/SIS y al paquete preventivo CDC 2017."},
                            {"t": "Indicar solamente un aumento de soluciones salinas frías IV", "ok": False, "ir": "n2", "fb": "Agravaría todavía más la hipotermia intraoperatoria y la acidosis hiperclorémica."},
                        ],
                    },
                    "n3": {
                        "texto": "En el día 7 posoperatorio presenta fiebre de 38.5 °C, leucocitos de 15,800/µL y la TC revela una colección intraabdominal encapsulada de 6 cm compatible con ISQ de órgano/espacio, sin peritonitis generalizada. ¿Cómo manejas este foco y cuánto durarán los antibióticos?",
                        "opciones": [
                            {"t": "Solo administrar antibióticos orales por 21 días sin drenar la colección", "ok": False, "ir": "n3", "fb": "Los antibióticos no penetran adecuadamente ni esterilizan un absceso cerrado de 6 cm."},
                            {"t": "Abrir dos puntos cutáneos en la cama pensando que es una ISQ superficial", "ok": False, "ir": "n3", "fb": "Incorrecto: el absceso es profundo de órgano/espacio y no se resuelve abriendo piel."},
                            {"t": "Controlar el foco mediante drenaje percutáneo guiado (o quirúrgico si falla), enviar cultivo dirigido y completar ~4 días de antibióticos efectivos tras el drenaje adecuado", "ok": True, "ir": "fin", "fb": "Manejo magistral: drenaje oportuno de la ISQ de órgano/espacio con cultivo y duración basada en STOP-IT."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 1 completado con excelencia. Dominaste la profilaxis exacta ajustada por peso, el paquete CDC intraoperatorio y el control de foco basado en evidencia.",
                    },
                },
            },
            "guias": [
                {"nombre": "CDC — Guideline for the Prevention of Surgical Site Infection, 2017 (Berríos-Torres SI et al., JAMA Surg)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28467526/"},
                {"nombre": "ASHP/IDSA/SIS/SHEA — Clinical Practice Guidelines for Antimicrobial Prophylaxis in Surgery (Bratzler DW et al.)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23327981/"},
                {"nombre": "ACS / SIS — Surgical Site Infection Guidelines, 2016 Update (Ban KA et al., JACS)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27914502/"},
                {"nombre": "PubMed — Trial of Short-Course Antimicrobial Therapy for Intraabdominal Infection (STOP-IT, Sawyer RG et al., NEJM)", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/25992746/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(1, build_lessons(), anio="R1")
