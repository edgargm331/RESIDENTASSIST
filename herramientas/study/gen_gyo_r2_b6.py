"""Generador de Ginecología y Obstetricia R2 Bloque 6: Uroginecología y Piso Pélvico (Nivel R2).
Produce apps/study/galeria/gyo-r2-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r2-b6-svg-piso-pelvico-delancey",
        "Anatomía funcional y niveles de DeLancey",
        "Suspensión apical · Unión lateral · Fusión distal · Elevador del ano y neurofisiología",
        [
            (
                "NIVEL I APICAL",
                "Complejo uterosacro-cardinal",
                "Suspende cérvix y cúpula vaginal hacia sacro y pared lateral. Su pérdida genera prolapso apical y predispone a falla de reparaciones distales aisladas.",
            ),
            (
                "NIVEL II MEDIO",
                "Fascia pubocervical y rectovaginal",
                "Ancla vagina lateralmente al arco tendinoso de la fascia pélvica y elevador del ano. Su defecto causa cistocele, rectocele o defecto paravaginal.",
            ),
            (
                "NIVEL III DISTAL",
                "Cuerpo perineal y membrana perineal",
                "Fija tercio distal vaginal, uretra y recto al cuerpo perineal. Su disrupción agranda el hiato genital y favorece incontinencia y rectocele bajo.",
            ),
            (
                "HAMACA Y TONO",
                "Elevador del ano e inervación dual",
                "Tono basal tipo I cierra el hiato; simpático (beta-3/alfa-1) almacena orina, parasimpático (M3) vacía y el pudendo sostiene el cierre voluntario.",
            ),
        ],
        nota="La continencia depende de soporte fascial íntegro (ligamentos), tono muscular (elevador) y coordinación autonómica-somática intacta.",
    )
    write_clinical_svg(
        "gyo-r2-b6-svg-incontinencia-urinaria",
        "Incontinencia urinaria: diagnóstico y manejo",
        "Esfuerzo frente a urgencia y mixta · Evaluación ACOG CO 603 · Primera línea y fármacos",
        [
            (
                "ESFUERZO (IUE)",
                "Fuga sincrónica con tos o Valsalva",
                "Falla soporte suburetral o esfínter intrínseco. Evaluar diario, EGO, fuga objetiva, movilidad uretral y residuo posmiccional <150 mL.",
            ),
            (
                "URGENCIA (IUU)",
                "Deseo súbito difícil de diferir",
                "Asociada a vejiga hiperactiva. Priorizar manejo conductual, entrenamiento vesical y reducción de irritantes antes de escalar farmacoterapia.",
            ),
            (
                "PRIMERA LÍNEA",
                "Kegel, peso, hábitos y pesarios",
                "Bajar 5–10 % de peso reduce episodios en obesidad; ejercicios de Kegel supervisados mínimo 12 semanas y pesario de continencia en IUE seleccionada.",
            ),
            (
                "FARMACOTERAPIA",
                "Antimuscarínicos vs agonistas beta-3",
                "Vigilar xerostomía, estreñimiento y carga anticolinérgica en mayores. Mirabegrón y vibegrón evitan efectos cognitivos; controlar TA en mirabegrón.",
            ),
        ],
        nota="En incontinencia mixta (IUM) trata inicialmente el síntoma más molesto, habitualmente la urgencia, antes de indicar cirugía antiincontinencia.",
    )
    write_clinical_svg(
        "gyo-r2-b6-svg-popq-prolapso",
        "Cuantificación POP-Q y toma de decisiones",
        "Nueve puntos en centímetros · Referencia himenal · Estadios 0 a IV · Conservador vs cirugía",
        [
            (
                "ANTERIOR / ÁPEX",
                "Puntos Aa, Ba y ápice C (o D)",
                "Aa/Ba miden pared anterior (−3 a +3/+tvl); C es cérvix o cúpula y D el fondo posterior. Omitir D si existe histerectomía total previa.",
            ),
            (
                "POSTERIOR Y TVL",
                "Puntos Ap, Bp, gh, pb y tvl",
                "Ap/Bp evalúan pared posterior. Medir gh, pb y puntos de prolapso en Valsalva máximo; tvl se registra en reposo tras reducir el prolapso.",
            ),
            (
                "ESTADIOS 0 A IV",
                "Distancia del punto más distal al himen",
                "I: <−1 cm; II: −1 a +1 cm; III: >+1 hasta <+(tvl−2); IV: >=+(tvl−2) cm. Solo se interviene el prolapso sintomático o con complicación orgánica.",
            ),
            (
                "TRATAMIENTO",
                "Pesario, reconstructiva u obliterativa",
                "Pesarios en toda edad; sacrocolpopexia o suspensión apical nativa en deseo coital. Colpocleisis solo sin coito futuro y tras descartar cáncer.",
            ),
        ],
        nota="Siempre repite la prueba de esfuerzo reduciendo el prolapso avanzado para desenmascarar incontinencia urinaria de esfuerzo oculta.",
    )
    write_clinical_svg(
        "gyo-r2-b6-svg-urodinamia-cistoscopia",
        "Urodinamia multicanal y cistoscopía",
        "Estudio VALUE · Flujometría · Cistometría (Pdet) · Lesiones vesicales y ureterales",
        [
            (
                "INDICACIONES",
                "IUE no complicada frente a complicada",
                "No rutinaria en IUE pura con movilidad uretral y RPM <150 mL. Reservar para recidiva, neuropatía, prolapso severo o duda de vaciado.",
            ),
            (
                "CISTOMETRÍA",
                "Cálculo dinámico Pdet = Pves − Pabd",
                "Exige cero atmosférico en sínfisis y prueba de tos simétrica. Evalúa capacidad, acomodación, hiperactividad del detrusor y presión VLPP.",
            ),
            (
                "PRESIÓN-FLUJO",
                "Obstrucción vs hipoactividad vesical",
                "Pdet elevada con Qmax bajo orienta a obstrucción infravesical; Pdet baja con Qmax bajo sugiere detrusor hipoactivo. Descartar IVU antes.",
            ),
            (
                "CISTOSCOPÍA",
                "Lentes 30°/70° y chorros ureterales",
                "Revisión horaria completa de vejiga, trígono y uretra. Vigilar salida bilateral de orina; ausencia tras sutura apical exige liberación inmediata.",
            ),
        ],
        nota="Un chorro ureteral normal en cistoscopía no excluye lesión térmica tardía; mantén vigilancia clínica ante dolor lumbar o fiebre posoperatoria.",
    )
    write_clinical_svg(
        "gyo-r2-b6-svg-oasis-fistulas",
        "OASIS III–IV y fístulas urogenitales básicas",
        "Prevención intraparto · Reparación especializada · Rehabilitación · Prueba 3 torundas",
        [
            (
                "PREVENCIÓN",
                "Protección perineal y episiotomía selectiva",
                "Compresa tibia y soporte manual en coronación. Reservar episiotomía mediolateral a 60° para indicación clara; evitar la media rutinaria.",
            ),
            (
                "REPARACIÓN OASIS",
                "Quirófano, profilaxis y planos separados",
                "Anestesia adecuada, dosis única de cefalosporina + metronidazol. Reparar mucosa 3-0, EAI aparte (colchonero) y EAE término-terminal o solapado.",
            ),
            (
                "POSOPERATORIO",
                "Laxantes, alerta y rehabilitación",
                "Ablandadores osmóticos 7–14 días, analgesia sin codeína/tramadol en lactancia, control a 6–12 semanas y fisioterapia dirigida del piso pélvico.",
            ),
            (
                "FÍSTULAS BÁSICAS",
                "Diagnóstico diferencial y drenaje OMS",
                "Prueba de 3 torundas distingue fístula vesicovaginal de ureterovaginal. Sonda 7–10 días tras reparación simple según OMS; derivar casos complejos.",
            ),
        ],
        nota="Toda lesión obstétrica del esfínter anal exige tacto rectal cuidadoso pre y posreparación para no omitir defectos en ojal ni suturas transfixiantes.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b6-anatomia-funcional-delancey",
            "numero": 1,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Anatomía funcional del piso pélvico (niveles de DeLancey)",
            "subtitulo": "Biomecánica integrada de los niveles I, II y III de DeLancey, interacción ligamento-elevador del ano, hipótesis de la hamaca suburetral, avulsión pubovisceral y neurofisiología de la continencia urinaria y fecal",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Biomecánica del piso pélvico por niveles de DeLancey, placa de los elevadores, hamaca suburetral, avulsión del elevador del ano y circuitos autonómicos y somáticos de la continencia urinaria y fecal",
            "preguntaInicial": "Atiendes en consulta de uroginecología a una mujer de 54 años con tres partos vaginales que refiere sensación de bulto vaginal, escape de orina al toser y urgencia ocasional para diferir gases; en la exploración observas descenso de la pared anterior con cúpula baja e hiato genital amplio: ¿cómo explican los niveles de DeLancey, el elevador del ano y la neurofisiología del piso pélvico la coexistencia de estos tres síntomas?",
            "resumen": {
                "intro": "En el primer año revisaste la anatomía descriptiva de la pelvis y sus límites vasculares. En segundo año el salto conceptual es comprender el piso pélvico como una unidad biomecánica y neurofisiológica dinámica donde el hueso pélvico, el tejido conectivo endopélvico, los fascículos del elevador del ano y los circuitos nerviosos trabajan en equilibrio constante. Esta integración permite deducir con precisión qué estructura falla en cada prolapso o incontinencia y por qué reparar un compartimento aislado sin restaurar la suspensión superior conduce a recidiva quirúrgica temprana.",
                "secciones": [
                    {
                        "titulo": "Integración biomecánica de los niveles I, II y III de DeLancey",
                        "rotulos": [
                            "Continuidad estructural sin barreras",
                            "Nivel I: eje de suspensión apical",
                            "Nivel II: inserción lateral media",
                            "Nivel III: fusión distal y estabilidad",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b6-svg-piso-pelvico-delancey",
                            "Esquema funcional de los niveles I, II y III de DeLancey, la hamaca suburetral y la inervación dual de la continencia.",
                        ),
                        "puntos": [
                            "Los niveles de DeLancey descritos en 1992 no representan compartimentos anatómicos separados sino una lámina continua de tejido fibromuscular que orienta la vagina casi horizontalmente sobre la placa muscular posterior. Esta disposición transforma los incrementos bruscos de presión intraabdominal en vectores que comprimen las paredes vaginales contra el elevador del ano en lugar de expulsar las vísceras por el hiato.",
                            "El nivel I comprende la suspensión apical ejercida por los ligamentos uterosacros y cardinales hacia el sacro y las paredes pélvicas laterales. A diferencia de una cuerda rígida, estas condensaciones fibrovasculares mantienen el cérvix y el tercio superior vaginal en el eje sacrococcígeo posterior; estudios biomecánicos muestran que más de la mitad de la variabilidad del descenso anterior deriva directamente de falla apical concomitante.",
                            "El nivel II corresponde al tercio medio vaginal donde la fascia pubocervical por delante y la fascia rectovaginal por detrás se fijan lateralmente al arco tendinoso de la fascia pélvica y al elevador del ano. Esta tensión lateral forma un puente elástico entre ambos lados de la pelvis ósea que evita el abombamiento vesical hacia la luz vaginal y frena el deslizamiento anterior del recto.",
                            "El nivel III involucra la fusión distal de las paredes vaginales con la uretra anterior, el cuerpo perineal por detrás y la membrana perineal lateralmente. La pérdida de esta ancla terminal abre el hiato urogenital, acorta la longitud funcional del canal vaginal distal y reduce la resistencia que el periné ofrece frente a la carga vertical crónica del abdomen.",
                        ],
                    },
                    {
                        "titulo": "Tejido conectivo endopélvico y falla estructural por compartimento",
                        "rotulos": [
                            "Composición colágeno-elastina y remodelación",
                            "Modelo funcional de bote en dique seco",
                            "Defectos centrales frente a paravaginales",
                            "Correlación entre defecto y abordaje",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico estructurado para vincular el compartimento descendido y la falla fascial específica antes de planear tratamiento.",
                        ),
                        "puntos": [
                            "La fascia endopélvica está integrada por colágeno tipo I de alta resistencia a la tracción, colágeno tipo III más distensible, elastina, músculo liso y vasos. El envejecimiento, la deficiencia estrogénica, el embarazo, las mutaciones del colágeno y el esfuerzo abdominal repetitivo alteran la proporción tipo I/III y activan metaloproteinasas que debilitan la capacidad viscoelástica de los soportes ligamentosos y fasciales.",
                            "Una analogía clásica para comprender la interacción músculo-ligamento es el bote flotando en un dique seco: el agua representa el músculo elevador del ano que sostiene el peso visceral basal y las cuerdas representan los ligamentos endopélvicos que solo estabilizan posición. Cuando el agua desciende por lesión neuromuscular, toda la carga recae sobre las cuerdas, que se elongan progresivamente hasta romperse o ceder.",
                            "En el compartimento anterior del nivel II se diferencian clínicamente los defectos centrales —adelgazamiento en la línea media con pérdida de rugosidad vaginal— y los defectos paravaginales —desprendimiento lateral de la fascia respecto al arco tendinoso de la fascia pélvica—. De modo paralelo, el compartimento posterior falla por desgarro apical de la fascia rectovaginal, defecto central o separación distal del cuerpo perineal.",
                            "Reconocer el sitio anatómico de la falla evita cirugías insuficientes: ante un cistocele acompañado de descenso cervical significativo, realizar solo colporrafia anterior corrige temporalmente la protrusión sin reponer el nivel I. Integrar evaluación apical en toda paciente con prolapso anterior o posterior constituye la base de la cirugía reconstructiva duradera en uroginecología.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente presenta abombamiento anterior marcado con conservación de las rugosidades transversales de la mucosa vaginal y descenso cervical evidente hasta +1 cm. ¿Qué combinación de niveles de DeLancey está comprometida?",
                            "respuesta": "Compromiso del nivel I (descenso apical del complejo uterosacro-cardinal) asociado probablemente a defecto paravaginal del nivel II, donde se preserva la rugosidad media pero se pierde la inserción lateral al arco tendinoso. Corregir solo el centro anterior eleva el riesgo de recidiva.",
                        },
                    },
                    {
                        "titulo": "Dinámica del músculo elevador del ano, placa muscular e hiato urogenital",
                        "rotulos": [
                            "Subdivisiones funcionales del elevador",
                            "Fibras tipo I tónicas y tipo II fásicas",
                            "Placa muscular y cierre del hiato",
                            "Efecto del reposo frente a Valsalva",
                        ],
                        "puntos": [
                            "Desde la perspectiva funcional el músculo elevador del ano incluye tres componentes sinérgicos: el fascículo pubovisceral (dividido en pubovaginal, puboperineal y puboanal), el fascículo puborrectal en asa posterior y el iliococcígeo laminar lateral. Cada uno aporta vectores complementarios que cierran el hiato en sentido anteroposterior, comprimen la uretra y sostienen el ángulo recto de la unión anorrectal.",
                            "Aproximadamente dos tercios de las fibras del elevador son tipo I de contracción lenta y metabolismo oxidativo, responsables del tono basal continuo que mantiene el piso pélvico elevado en reposo sin fatigarse durante horas. El tercio restante corresponde a fibras tipo II de contracción rápida, que se reclutan en milisegundos ante tos, estornudo o risa para anticipar el aumento de presión abdominal.",
                            "La fusión posterior de ambos iliococcígeos junto con el ligamento anococcígeo forma la placa de los elevadores, una plataforma casi horizontal situada detrás del recto. Cuando la mujer está de pie, el útero y el tercio superior vaginal reposan directamente sobre esta repisa muscular; si la placa se inclina verticalmente por denervación o debilidad, el eje vaginal se verticaliza y facilita la herniación visceral.",
                            "Durante la maniobra de Valsalva fisiológica, una leve relajación controlada permite la evacuación; en cambio, durante el esfuerzo súbito el reflejo de guarda contrae simultáneamente los fascículos puboviscerales antes del pico de presión vesical. La pérdida de este preajuste anticipatorio genera fuga urinaria incluso antes de que exista prolapso macroscópico visible.",
                        ],
                    },
                    {
                        "titulo": "Hipótesis de la hamaca suburetral y fisiopatología de la avulsión",
                        "rotulos": [
                            "Soporte dorsal en hamaca de DeLancey",
                            "Presión abdominal y cierre pasivo uretral",
                            "Avulsión obstétrica del pubovisceral",
                            "Consecuencias clínicas del hiato ampliado",
                        ],
                        "puntos": [
                            "La hipótesis de la hamaca formulada por DeLancey en 1994 explica que la uretra femenina no se mantiene cerrada únicamente por su ubicación intraabdominal, sino porque reposa sobre un lecho estable formado por la pared vaginal anterior y la fascia endopélvica fijadas lateralmente al arco tendinoso y al elevador del ano. Este lecho actúa como un respaldo firme frente al descenso.",
                            "Al toser o cargar peso, el incremento de presión abdominal empuja la pared uretral superior contra ese respaldo rígido, aplanando y sellando la luz uretral de forma pasiva y eficiente. Si la hamaca se vuelve hipermóvil o pierde anclaje lateral, la uretra se desplaza hacia abajo con la misma velocidad que el golpe de presión y la compresión oclusiva fracasa, desencadenando fuga de esfuerzo.",
                            "Durante la segunda etapa del parto vaginal, especialmente en partos instrumentados con fórceps, macrosomía, expulsivo prolongado o primiparidad tardía, el fascículo pubovisceral puede estirarse más de tres veces su longitud en reposo y sufrir desinserción o avulsión de la rama púbica inferior. Dicha avulsión altera de manera permanente la integridad del hiato y se detecta por palpación vaginal o ultrasonido transperineal.",
                            "El agrandamiento crónico del hiato urogenital —frecuentemente evaluado por área hiatal mayor de 25 centímetros cuadrados en Valsalva en estudios especializados— duplica o triplica el riesgo futuro de prolapso sintomático y recidiva tras reparación nativa. Además, la lesión simultánea del nervio pudendo por elongación empeora la pérdida de tono y la capacidad de reclutamiento voluntario.",
                        ],
                        "ejercicio": {
                            "pregunta": "¿Por qué una mujer con avulsión bilateral del elevador del ano puede desarrollar incontinencia de esfuerzo grave y prolapso recidivante pese a tener colágeno normal?",
                            "respuesta": "Porque la pérdida del soporte muscular activo abre el hiato urogenital, verticaliza la placa de los elevadores y transfiere de forma crónica toda la carga intraabdominal a los ligamentos endopélvicos y a la hamaca suburetral, sobrecargando el tejido conectivo hasta hacerlo ceder.",
                        },
                    },
                    {
                        "titulo": "Neurofisiología de la continencia urinaria: fases de llenado y vaciado",
                        "rotulos": [
                            "Acomodación vesical y control simpático",
                            "Reflejo de guarda somático pudendo",
                            "Centro pontino y parasimpático en vaciado",
                            "Balance neurofisiológico e integración clínica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-nefrona-lra-erc",
                            "Correlación entre producción renal continua de orina y el ciclo vesical regulado por vías simpáticas, parasimpáticas y somáticas para almacenar y vaciar con baja presión.",
                        ),
                        "puntos": [
                            "Durante la fase de llenado, la vejiga debe almacenar el flujo renal continuo manteniendo presiones intravesicales bajas para proteger la filtración glomerular superior. El sistema simpático originado en los segmentos toracolumbares emite señales por el nervio hipogástrico que activan receptores beta-3 adrenérgicos en el detrusor para relajarlo y receptores alfa-1 en el cuello vesical y uretra proximal para mantenerlos contraídos.",
                            "Al mismo tiempo, el núcleo de Onuf en los segmentos sacros S2 a S4 activa el nervio pudendo, estimulando receptores nicotínicos en el esfínter uretral estriado externo y en el elevador del ano. Este reflejo de guarda incrementa progresivamente la presión de cierre uretral conforme aumenta el volumen vesical y refuerza la oclusión ante cualquier tos o movimiento imprevisto.",
                            "Cuando el llenado alcanza capacidad socialmente conveniente y la corteza prefrontal autoriza la micción, se desinhibe el centro pontino de la micción o núcleo de Barrington. Primero cesan las señales simpáticas y somáticas para relajar la uretra y el piso pélvico; segundos después se activa la vía parasimpática sacra por los nervios pélvicos, liberando acetilcolina sobre receptores muscarínicos M3 para contraer el detrusor.",
                            "Esta secuencia coordinada evita la contracción simultánea del detrusor contra un esfínter cerrado. Una lesión neurológica supraespinal o inflamación urotelial puede desencadenar hiperactividad parasimpática del detrusor (urgencia); en contraste, el daño medular suprasacro rompe la coordinación pontina generando disinergia detrusor-esfínter con presiones peligrosas para ambos riñones. Asimismo, la hipermovilidad del cuello vesical reduce el tiempo de reacción del reflejo de guarda y amplifica la fuga durante esfuerzos repetitivos.",
                        ],
                    },
                    {
                        "titulo": "Fisiología de la continencia fecal y acoplamiento pelviperineal",
                        "rotulos": [
                            "Esfínter anal interno y tono basal",
                            "Esfínter externo, puborrectal y ángulo",
                            "Reflejo rectoanal inhibitorio y muestreo",
                            "Sensibilidad, acomodación y almohadillas",
                        ],
                        "puntos": [
                            "La continencia fecal depende de una compleja coordinación entre reservorio rectal, sensibilidad anorrectal y complejo esfinteriano. El esfínter anal interno, continuación engrosada de la capa muscular circular lisa del recto bajo control autonómico involuntario, genera aproximadamente el setenta a ochenta y cinco por ciento de la presión basal en reposo y sella de manera continua la salida de gases y líquido.",
                            "El esfínter anal externo, músculo estriado inervado por el nervio pudendo, aporta la presión de contracción voluntaria para diferir la defecación cuando aparece el deseo. En conjunto con el asa puborrectal que tracciona la unión anorrectal hacia adelante creando un ángulo cercano a noventa grados en reposo, conforma una barrera mecánica que se endereza voluntariamente al pujar.",
                            "Al distenderse la ampolla rectal por materia fecal, se desencadena el reflejo rectoanal inhibitorio: el esfínter interno se relaja fugazmente para permitir que el contenido contacte la mucosa sensitiva del canal anal superior. Este fenómeno de muestreo diferencia con extraordinaria precisión gas, líquido y sólido; de forma compensatoria, el esfínter externo se contrae para preservar la continencia social.",
                            "Por último, las almohadillas vasculares hemorroidales completan el sellado fino de la luz anal y la distensibilidad rectal absorbe bolos crecientes sin elevar súbitamente la presión. Dado que los órganos pélvicos comparten inervación pudenda y soporte en el cuerpo perineal, hasta un tercio de las pacientes con prolapso genital o incontinencia urinaria presenta síntomas anorrectales concomitantes que deben interrogarse de forma rutinaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la exploración de una paciente con escape pasivo de gases y heces líquidas sin deseo previo, el tono anal en reposo está marcadamente disminuido pero la contracción voluntaria sigue siendo firme. ¿Qué estructura funcional sospechas lesionada y cuál permanece íntegra?",
                            "respuesta": "Se sospecha lesión o adelgazamiento del esfínter anal interno (control autonómico que aporta 70–85 % del tono basal en reposo), mientras que el esfínter anal externo y el músculo puborrectal bajo inervación pudenda somática permanecen relativamente preservados, explicando la contracción voluntaria conservada.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Mapa funcional: niveles de DeLancey e inervación de la continencia",
                    "columnas": ["Nivel / Circuito", "Estructuras principales", "Función biomecánica o fisiológica", "Manifestación de falla"],
                    "filas": [
                        ["Nivel I (Apical)", "Ligamentos uterosacros y cardinales", "Suspensión posterior de cérvix y cúpula", "Prolapso apical / enterocele"],
                        ["Nivel II (Medio)", "Fascia pubocervical y rectovaginal al ATFP", "Soporte lateral medio vesical y rectal", "Cistocele / rectocele / paravaginal"],
                        ["Nivel III (Distal)", "Cuerpo y membrana perineal", "Fijación distal uretral y cierre hiatal", "Hiato amplio, IUE, rectocele bajo"],
                        ["Simpático (hipogástrico)", "Beta-3 (detrusor) / alfa-1 (cuello vesical)", "Llenado vesical a baja presión", "Pérdida de almacenamiento si lesión"],
                        ["Parasimpático (pélvico S2–S4)", "Receptores muscarínicos M3 del detrusor", "Contracción coordinada en el vaciado", "Hiperactividad o retención"],
                        ["Somático (pudendo S2–S4)", "Esfínter uretral ext., EAE y elevador", "Reflejo de guarda y cierre voluntario", "IUE / incontinencia fecal de urgencia"],
                    ],
                },
                "banderas_rojas": [
                    "Reparar quirúrgicamente un cistocele o rectocele voluminoso sin evaluar ni restaurar un defecto oculto del nivel I apical.",
                    "Atribuir cualquier incontinencia urinaria únicamente a debilidad muscular sin descartar disinergia neurogénica o retención con rebosamiento.",
                    "Omitir el interrogatorio sobre escape de gases o heces en pacientes que consultan por prolapso o incontinencia urinaria.",
                    "Ignorar que un parto instrumentado o expulsivo prolongado puede provocar avulsión oculta del elevador del ano con secuelas tardías.",
                    "Confundir la relajación fisiológica del reflejo rectoanal inhibitorio con incontinencia verdadera al valorar presión anal en reposo.",
                ],
                "perlas": [
                    "Más de la mitad del soporte de la pared anterior depende del nivel I apical; sin restaurar el ápice, las reparaciones medias fracasan antes.",
                    "En el modelo del bote en dique seco, el elevador del ano es el agua que carga peso y los ligamentos son las cuerdas que orientan posición.",
                    "Las fibras tipo I del elevador aseguran tono basal continuo; las fibras tipo II responden en milisegundos al pico abdominal de la tos.",
                    "Según la hipótesis de la hamaca de DeLancey, la continencia de esfuerzo exige comprimir la uretra contra una pared anterior firme y bien anclada.",
                    "Al almacenar orina dominan el simpático (beta-3 relaja detrusor, alfa-1 cierra cuello) y el pudendo; al vaciar manda el centro pontino y el parasimpático M3.",
                    "El esfínter anal interno aporta 70–85 % del tono en reposo; el externo y el puborrectal garantizan cierre voluntario y ángulo anorrectal.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al bloque seis de Ginecología y Obstetricia R2: uroginecología y piso pélvico. En este primer tema pasamos de memorizar músculos a entender la biomecánica viva de DeLancey y los circuitos nerviosos que explican por qué una paciente mantiene o pierde la continencia.",
                "puentes": [
                    "Comencemos integrando los niveles I, II y III de DeLancey como una sola lámina fibromuscular continua que amortigua la presión abdominal.",
                    "Veamos ahora el papel del tejido conectivo y el clásico modelo del bote en dique seco para anticipar por qué fallan las reparaciones aisladas.",
                    "Profundicemos en el elevador del ano, sus fibras tónicas y fásicas y la orientación horizontal de la placa muscular.",
                    "Analicemos la hipótesis de la hamaca suburetral y cómo la avulsión obstétrica del pubovisceral dispara prolapso e incontinencia.",
                    "Conectemos esa mecánica con el control neurofisiológico del llenado y vaciado vesical entre simpático, parasimpático y nervio pudendo.",
                    "Cerremos integrando la continencia fecal, el reflejo de muestreo y la relación directa con los síntomas pelviperineales conjuntos.",
                ],
                "cierre": "Dominar la biomecánica de DeLancey y la neurofisiología uroginecológica transforma cada exploración en un diagnóstico anatómico exacto que evita cirugías incompletas.",
            },
            "tarjetas": [
                card("Según estudios biomecánicos derivados de DeLancey, ¿qué porcentaje aproximado de la variabilidad del descenso anterior depende del soporte apical (nivel I)?", "Más de la mitad de la variabilidad del cistocele depende directamente de la pérdida de suspensión apical ejercida por los ligamentos uterosacros y cardinales."),
                card("En el modelo funcional del «bote en dique seco» para explicar el prolapso, ¿qué estructura representa el agua y cuál las cuerdas?", "El agua representa el tono basal del músculo elevador del ano que soporta la carga visceral; las cuerdas representan los ligamentos y fascias endopélvicas que solo estabilizan posición."),
                card("¿Qué diferencia clínica separa un defecto fascial anterior central de un defecto paravaginal en el nivel II de DeLancey?", "En el defecto central se adelgaza la línea media y se borran las rugosidades vaginales; en el paravaginal se preserva la rugosidad media pero se desprende la inserción lateral del arco tendinoso."),
                card("¿Qué proporción aproximada de fibras tipo I y tipo II integra el músculo elevador del ano y qué función cumple cada una?", "Aproximadamente dos tercios son fibras tipo I lentas (tono basal continuo sin fatiga) y un tercio son fibras tipo II rápidas (cierre fásico anticipatorio ante tos o estornudo)."),
                card("¿Cómo modifica el ángulo de la placa de los elevadores el riesgo de prolapso visceral al estar de pie?", "La placa horizontal sostiene directamente útero y vagina alta; al verticalizarse por denervación o lesión muscular, el eje vaginal se alinea con el hiato y favorece la herniación."),
                card("¿En qué consiste la hipótesis de la hamaca suburetral formulada por DeLancey en 1994?", "Durante el aumento de presión abdominal, la pared uretral superior se comprime contra un respaldo firme formado por la pared vaginal anterior y la fascia endopélvica fijadas lateralmente al arco tendinoso."),
                card("¿Qué es la avulsión del fascículo pubovisceral y qué factor obstétrico eleva de manera marcada su incidencia?", "Es la desinserción traumática del elevador del ano de la rama púbica inferior durante el expulsivo; su riesgo se dispara con fórceps, macrosomía, expulsivo prolongado y edad materna avanzada."),
                card("¿Qué receptores adrenérgicos median la relajación del detrusor y el cierre del cuello vesical durante la fase simpática de llenado?", "Receptores beta-3 en el cuerpo vesical (relajación del detrusor) y receptores alfa-1 en cuello vesical y uretra proximal (contracción tónica)."),
                card("¿Qué estructura del tronco encefálico coordina la relajación uretral previa a la contracción parasimpática M3 durante la micción normal?", "El centro pontino de la micción (núcleo de Barrington), que inhibe primero las vías simpáticas y pudendas antes de activar los nervios pélvicos parasimpáticos."),
                card("¿Qué complicación grave amenaza el tracto urinario superior cuando existe disinergia detrusor-esfínter por lesión medular suprasacro?", "La contracción simultánea del detrusor contra un esfínter cerrado eleva las presiones intravesicales, provocando reflujo vesicoureteral, hidronefrosis y daño renal crónico."),
                card("¿Qué es el reflejo rectoanal inhibitorio y qué función sensitiva permite en la continencia fecal?", "Es la relajación transitoria del esfínter anal interno ante la distensión rectal, permitiendo que la mucosa anal superior «muestree» y distinga gas, líquido y sólido."),
                card("¿Por qué el músculo puborrectal es clave para diferir la defecación en reposo y qué sucede al pujar fisiológicamente?", "Su asa posterior tracciona la unión anorrectal hacia adelante creando un ángulo cercano a 90 grados; al pujar de forma coordinada se relaja y endereza el ángulo para facilitar el vaciamiento."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 58 años presenta prolapso de pared anterior con pérdida del soporte del cérvix hasta +1 cm. ¿Qué principio biomecánico derivado del modelo de DeLancey guía mejor la estrategia quirúrgica?",
                    [
                        ("Realizar únicamente colporrafia anterior porque la pared posterior no está descendida", False, "Ignorar el defecto apical del nivel I conlleva tasas elevadas de recurrencia precoz del cistocele."),
                        ("Integrar la corrección del nivel I apical junto con la reparación anterior, pues más de la mitad del soporte anterior depende del ápice", True, "Exacto: el ápice sostiene la lámina continua fibromuscular; restaurar el nivel I estabiliza el compartimento anterior y reduce recidivas."),
                        ("Seccionar los ligamentos uterosacros para disminuir tensión en la vejiga", False, "Seccionar estos ligamentos destruye la suspensión apical principal y agrava el prolapso."),
                        ("Confiar exclusivamente en la membrana perineal distal porque absorbe el peso uterino", False, "El nivel III estabiliza la porción terminal, pero no sustituye la suspensión apical de los niveles I y II."),
                    ],
                ),
                preg(
                    2,
                    "Según el modelo del «bote en dique seco», ¿qué evento fisiopatológico explica que los ligamentos endopélvicos cedan progresivamente después de un parto traumático?",
                    [
                        ("La hipertrofia del elevador del ano empuja los ligamentos hacia afuera rompiéndolos", False, "Un elevador sano y tónico descarga tensión de los ligamentos en lugar de romperlos."),
                        ("El aumento del colágeno tipo I endurece los ligamentos hasta fracturar el hueso púbico", False, "La disfunción de piso pélvico se asocia a menor proporción tipo I/III y elongación ligamentosa, no a fracturas óseas por rigidez."),
                        ("Al disminuir el tono muscular del elevador del ano («baja el agua»), toda la carga abdominal recae de forma crónica sobre los ligamentos («cuerdas»)", True, "Correcto: los ligamentos sostienen la posición basal pero no toleran cargas sostenidas indefinidas cuando falla la plataforma muscular."),
                        ("La parálisis del esfínter anal interno invierte la polaridad de la fascia pubocervical", False, "El esfínter anal interno modula la continencia fecal basal y no sostiene el eje ligamentoso vaginal."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes mecanismos describe correctamente la hipótesis de la hamaca suburetral de DeLancey durante un acceso de tos?",
                    [
                        ("La uretra se comprime contra un respaldo firme formado por pared vaginal anterior y fascia endopélvica anclada lateralmente", True, "Exacto: la presión abdominal aplana la pared uretral superior contra ese lecho estable para cerrar la luz pasivamente."),
                        ("La vejiga se contrae de forma refleja para empujar hacia arriba el cuello vesical", False, "La contracción del detrusor durante la tos produciría fuga por urgencia, no continencia."),
                        ("El nervio parasimpático cierra la uretra proximal activando receptores muscarínicos M3", False, "La vía parasimpática M3 contrae el detrusor para vaciar la vejiga, no la cierra en esfuerzo."),
                        ("La membrana perineal asciende hasta bloquear mecánicamente el trígono vesical", False, "El cierre ocurre por compresión contra el soporte suburetral lateral y tono esfinteriano, no por ascenso de la membrana."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente con antecedente de parto instrumentado con fórceps presenta hiato urogenital muy amplio y prolapso recidivante. ¿Qué lesión muscular anatómica explica directamente este hallazgo?",
                    [
                        ("Desinserción aislada del músculo piriforme en el trocánter mayor", False, "El piriforme es rotador externo de cadera y no integra el hiato urogenital."),
                        ("Espasmo crónico del músculo obturador interno bilateral", False, "El obturador interno conforma pared lateral y no dilata el hiato por avulsión."),
                        ("Hipertrofia del ligamento redondo que tracciona el fondo uterino hacia abajo", False, "Los ligamentos redondos apenas influyen en el soporte prolapso-hiatal."),
                        ("Avulsión obstétrica del fascículo pubovisceral del elevador del ano en la rama púbica inferior", True, "Correcto: el desprendimiento pubovisceral ensancha permanentemente el hiato y multiplica el riesgo de prolapso y recidiva."),
                    ],
                ),
                preg(
                    5,
                    "Durante la fase de almacenamiento vesical en una mujer sana, ¿qué combinación autonómica y receptora permite mantener baja presión intravesical con uretra cerrada?",
                    [
                        ("Estimulación parasimpática M3 en detrusor e inhibición del nervio pudendo", False, "Esa respuesta corresponde exactamente a la fase de vaciado miccional."),
                        ("Estimulación simpática beta-3 en detrusor (relajación) y alfa-1 en cuello vesical/uretra proximal (contracción)", True, "Exacto: el sistema simpático por el nervio hipogástrico relaja el reservorio y mantiene cerrado el tracto de salida."),
                        ("Bloqueo simultáneo de receptores nicotínicos y activación de M2 en el esfínter externo", False, "Bloquear receptores nicotínicos relajaría el esfínter estriado y provocaría fuga."),
                        ("Descarga sostenida del centro pontino de la micción para sostener la continencia", False, "El centro pontino se activa de forma fásica para iniciar la micción, no para mantener el llenado."),
                    ],
                ),
                preg(
                    6,
                    "En la exploración neurológica uroginecológica, ¿qué tipo de fibras del elevador del ano permite reaccionar en milisegundos para prevenir fuga al estornudar?",
                    [
                        ("Fibras tipo II de contracción rápida reclutadas por el reflejo de guarda", True, "Correcto: aunque representan cerca de un tercio del músculo, su disparo rápido anticipa el pico de presión abdominal."),
                        ("Fibras lisas involuntarias de la fascia pubocervical", False, "El músculo liso carece de velocidad fásica de milisegundos ante un estornudo."),
                        ("Fibras tipo I exclusivamente porque se fatigan rápido con respuestas intensas", False, "Las fibras tipo I son lentas y resistentes a la fatiga; sostienen el tono basal en reposo."),
                        ("Fibras simpáticas posganglionares del ligamento cardinal", False, "Las fibras autonómicas no generan el cierre estriado rápido del reflejo de guarda."),
                    ],
                ),
                preg(
                    7,
                    "Una mujer sana experimenta distensión de la ampolla rectal por gas y logra identificarlo sin escapar heces. ¿Qué secuencia fisiológica ocurre?",
                    [
                        ("Contracción mantenida del esfínter interno con parálisis total del externo", False, "El esfínter interno se relaja brevemente para permitir el muestreo mucoso."),
                        ("Relajación definitiva del músculo puborrectal y desaparición del ángulo anorrectal", False, "El puborrectal se relaja durante la defecación voluntaria, no al retener gas socialmente."),
                        ("Reflejo rectoanal inhibitorio (relajación fugaz del esfínter interno para muestreo) junto con contracción compensatoria del esfínter externo", True, "Exacto: el muestreo sensitivo diferencia el contenido mientras el esfínter externo y puborrectal mantienen la continencia."),
                        ("Activación parasimpática aislada que expulsa el gas sin intervención voluntaria", False, "La expulsión sin control no corresponde a la continencia social normal."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente en estudio por mielopatía torácica presenta contracción involuntaria del detrusor al mismo tiempo que el esfínter uretral externo permanece cerrado. ¿Cómo se denomina esta alteración y cuál es su principal riesgo?",
                    [
                        ("Incontinencia urinaria de esfuerzo simple con riesgo de atrofia vulvar", False, "No es IUE simple sino una alteración neurogénica grave del vaciado."),
                        ("Vejiga hiperactiva idiopática benigna sin repercusión renal", False, "La coexistencia de cierre esfinteriano involuntario y contracción detrusora define disinergia peligrosa."),
                        ("Síndrome de relajación pélvica fisiológica del posparto inmediato", False, "No guarda relación con el posparto fisiológico."),
                        ("Disinergia detrusor-esfínter con elevación peligrosa de la presión intravesical y riesgo de hidronefrosis y daño renal", True, "Correcto: la interrupción entre el centro pontino y los segmentos sacros genera presiones altas que amenazan el tracto urinario superior."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Evaluación biomecánica y neurofisiológica del piso pélvico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 56 años con tres partos (uno con fórceps), sensación de bulto vaginal, escape de orina al toser y urgencia ocasional para retener gases. Al explorar observas descenso anterior marcado, cérvix en +1 cm e hiato genital ensanchado. ¿Cuál es la interpretación biomecánica prioritaria?",
                        "opciones": [
                            {"t": "Defecto aislado de la mucosa distal sin participación apical ni muscular", "ok": False, "ir": "n1", "fb": "El cérvix en +1 cm y el hiato amplio confirman compromiso apical y probablemente del elevador del ano."},
                            {"t": "Falla combinada del nivel I apical, hamaca suburetral (nivel II) y probable lesión obstétrica del pubovisceral por el antecedente de fórceps", "ok": True, "ir": "n2", "fb": "Correcto: integras niveles de DeLancey, soporte suburetral y riesgo real de avulsión del elevador del ano."},
                            {"t": "Alteración exclusivamente del sistema simpático hipogástrico sin defecto anatómico", "ok": False, "ir": "n1", "fb": "El bulto vaginal visible y la apertura hiatal prueban un defecto estructural claro además de la posible falla funcional."},
                        ],
                    },
                    "n2": {
                        "texto": "La paciente pregunta por qué el escape al toser comenzó antes de notar el bulto vaginal y qué mecanismo evita normalmente la fuga al estornudar. ¿Qué explicación neurofisiológica y mecánica es correcta?",
                        "opciones": [
                            {"t": "La tos normalmente comprime la uretra contra una hamaca suburetral firme mientras las fibras rápidas del elevador activan el reflejo de guarda y el simpático mantiene relajado el detrusor", "ok": True, "ir": "n3", "fb": "Excelente síntesis: unes la hipótesis de la hamaca con la coordinación somática y autonómica de llenado."},
                            {"t": "El esfínter uretral se cierra por contracción refleja de los receptores muscarínicos M3 del detrusor", "ok": False, "ir": "n2", "fb": "Los receptores M3 contraen el detrusor para vaciar la vejiga, no para contener la orina."},
                            {"t": "La vejiga se desconecta del cerebro durante los accesos de tos para evitar fuga", "ok": False, "ir": "n2", "fb": "Al contrario, la continencia exige integración neuronal intacta entre corteza, puente, médula y nervio pudendo."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de decidir un plan terapéutico, ¿qué aspecto adicional del piso pélvico debes evaluar obligatoriamente dado el síntoma de urgencia ocasional para diferir gases?",
                        "opciones": [
                            {"t": "Ignorar el síntoma fecal porque corresponde a otra especialidad y no comparte anatomía", "ok": False, "ir": "n3", "fb": "El piso pélvico comparte inervación pudenda y soporte en el cuerpo perineal; hasta un tercio presenta disfunción dual."},
                            {"t": "Indicar exclusivamente colporrafia anterior aislada para corregir de forma automática el control de gases", "ok": False, "ir": "n3", "fb": "Una colporrafia anterior aislada no corrige el defecto apical ni evalúa integridad del complejo esfinteriano anal."},
                            {"t": "Explorar cuerpo perineal, tono anal basal y contracción voluntaria, además de cuantificar el prolapso en los tres compartimentos y dirigir estudios según síntomas", "ok": True, "ir": "fin", "fb": "Abordaje ejemplar: reconoces la unidad funcional pelviperineal completa antes de definir manejo conservador o quirúrgico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la evaluación biomecánica del piso pélvico: niveles I–III de DeLancey, dinámica del elevador del ano, hamaca suburetral y neurofisiología urinaria y fecal.",
                    },
                },
            },
            "guias": [
                {"nombre": "DeLancey JOL — Anatomic aspects of vaginal eversion after hysterectomy (Am J Obstet Gynecol)", "anio": 1992, "url": "https://pubmed.ncbi.nlm.nih.gov/1615980/"},
                {"nombre": "DeLancey JOL — Structural support of the urethra: the hammock hypothesis (Am J Obstet Gynecol)", "anio": 1994, "url": "https://pubmed.ncbi.nlm.nih.gov/8203431/"},
                {"nombre": "Haylen BT et al. — IUGA/ICS Joint Report on Terminology for Female Pelvic Floor Dysfunction", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/19941254/"},
                {"nombre": "EAU Guidelines on Non-Neurogenic Female Lower Urinary Tract Symptoms", "anio": 2024, "url": "https://uroweb.org/guidelines/non-neurogenic-female-luts"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b6-incontinencia-urinaria",
            "numero": 2,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Incontinencia urinaria de esfuerzo, urgencia y mixta",
            "subtitulo": "Clasificación clínica IUGA/ICS, historia dirigida y diario miccional, prueba de esfuerzo con evaluación básica ACOG CO 603, manejo conservador con ejercicios de Kegel y pesarios, farmacoterapia de vejiga hiperactiva y estrategia escalonada",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo diagnóstico y terapéutico de la incontinencia urinaria femenina: esfuerzo, urgencia y mixta, diario miccional, prueba de tos, rehabilitación del piso pélvico, pesarios, antimuscarínicos y agonistas beta-3",
            "preguntaInicial": "Acude a consulta una mujer de 52 años con escapes de orina al reír y subir escaleras desde hace dos años, además de episodios semanales de urgencia antes de llegar al baño. Tiene índice de masa corporal de 31 kg/m² y toma antihipertensivo controlado: ¿qué datos mínimos debes obtener en consultorio antes de clasificarla y por qué inicias con manejo conservador estructurado antes de proponer fármacos o cirugía?",
            "resumen": {
                "intro": "La incontinencia urinaria afecta la calidad de vida, el descanso nocturno, la función sexual y la autonomía social de una gran proporción de mujeres adultas, aunque muchas tardan años en mencionarla por vergüenza. El residente de segundo año debe interrogarla de manera proactiva, diferenciar con claridad el componente de esfuerzo, de urgencia y mixto, completar la evaluación básica de consultorio y aplicar con rigor las intervenciones conservadoras y farmacológicas antes de considerar cualquier procedimiento quirúrgico.",
                "secciones": [
                    {
                        "titulo": "Clasificación clínica de la incontinencia urinaria y factores de riesgo",
                        "rotulos": [
                            "Incontinencia urinaria de esfuerzo",
                            "Incontinencia de urgencia y vejiga hiperactiva",
                            "Incontinencia urinaria mixta",
                            "Rebosamiento y causas transitorias",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b6-svg-incontinencia-urinaria",
                            "Resumen visual de los subtipos de incontinencia urinaria, la evaluación básica y el escalonamiento desde medidas conservadoras hasta farmacoterapia.",
                        ),
                        "puntos": [
                            "La incontinencia urinaria de esfuerzo (IUE) se define como la pérdida involuntaria de orina sincrónica con actividades que elevan la presión intraabdominal, como toser, estornudar, reír o levantar peso, en ausencia de deseo miccional previo. Refleja habitualmente hipermovilidad uretral por debilitamiento del soporte suburetral o, en menor proporción, deficiencia esfinteriana intrínseca por edad avanzada, cirugía previa o radioterapia pélvica.",
                            "La incontinencia urinaria de urgencia (IUU) consiste en la fuga involuntaria acompañada o precedida inmediatamente por un deseo súbito e imperioso difícil de diferir. Forma parte del espectro del síndrome de vejiga hiperactiva cuando se asocia a frecuencia urinaria aumentada y nicturia en ausencia de infección urinaria u otra patología evidente, y suele correlacionarse con hiperactividad del detrusor.",
                            "La incontinencia urinaria mixta (IUM) combina síntomas de esfuerzo y de urgencia en la misma paciente y constituye un motivo de consulta muy frecuente en mayores de cincuenta años. Determinar con precisión cuál de los dos componentes ocurre con mayor frecuencia, genera mayor volumen de fuga y deteriora más la calidad de vida orienta toda la secuencia terapéutica.",
                            "Antes de etiquetar cualquier cuadro como crónico, deben excluirse causas reversibles resumidas por factores transitorios como infección urinaria, atrofia genitourinaria severa, fármacos (diuréticos, alfabloqueantes, sedantes), hiperglucemia descontrolada, exceso hídrico, delirio o impactación fecal. Asimismo, la incontinencia por rebosamiento obliga a sospechar retención urinaria crónica, neuropatía diabética o prolapso obstructivo severo.",
                        ],
                    },
                    {
                        "titulo": "Historia clínica dirigida, diario miccional y exploración uroginecológica",
                        "rotulos": [
                            "Interrogatorio sintomático y de impacto",
                            "Diario miccional de tres días",
                            "Examen general de orina y cultivo",
                            "Exploración pélvica y neuroperineal",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Integración sistemática de síntomas, diario miccional, uroanálisis y exploración física para distinguir subtipos de incontinencia sin pruebas invasivas innecesarias.",
                        ),
                        "puntos": [
                            "La anamnesis debe cuantificar inicio, duración, desencadenantes, número y tipo de protectores diarios, ingesta de agua, café, té, alcohol o bebidas gasificadas, síntomas de vaciado incompleto, nicturia, hematuria, dolor suprapúbico y antecedente obstétrico o quirúrgico pélvico. Preguntar explícitamente por el síntoma que más limita sus actividades permite acordar metas realistas desde la primera consulta.",
                            "El diario miccional de tres días constituye la herramienta objetiva más rentable en uroginecología ambulatoria. Registra horario y volumen de cada micción, ingesta líquida, episodios de fuga con su contexto y episodios de urgencia; permite detectar poliuria global (>40 mililitros por kilogramo al día), poliuria nocturna (>33 por ciento del volumen en mayores de 65 años), capacidad vesical funcional reducida y excesos de irritantes.",
                            "El examen general de orina —con urocultivo si sugiere bacteriuria o síntomas agudos— es obligatorio en toda paciente antes de establecer diagnóstico o iniciar tratamiento. Permite descartar infección urinaria activa, glucosuria asociada a diabetes mal controlada, piuria estéril y hematuria microscópica que obligaría a descartar neoplasia o litiasis vesical mediante estudio dirigido.",
                            "La exploración física abarca índice de masa corporal, palpación abdominal, inspección vulvar para detectar síndrome genitourinario de la menopausia o dermatitis por humedad, valoración neurológica perineal básica (sensibilidad S2–S4 y reflejo bulbocavernoso cuando exista duda neurogénica), cuantificación de prolapso y evaluación digital de la fuerza y resistencia del elevador del ano.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 67 años consulta por «incontinencia nocturna». El diario miccional de 3 días revela volumen urinario total de 2,100 mL/24 h, pero 950 mL se excretan durante la noche. ¿Qué entidad sospechas antes de prescribir antimuscarínicos?",
                            "respuesta": "Poliuria nocturna (>33 % del volumen diario en mayores de 65 años), frecuentemente ligada a insuficiencia venosa, apnea del sueño, insuficiencia cardíaca o toma vespertina de diuréticos. Un antimuscarínico no corrige la sobrecarga de volumen nocturna.",
                        },
                    },
                    {
                        "titulo": "Prueba de esfuerzo, hipermovilidad uretral y residuo posmiccional",
                        "rotulos": [
                            "Evaluación básica ACOG CO 603",
                            "Ejecución de la prueba de tos",
                            "Evaluación de la movilidad uretral",
                            "Interpretación del residuo posmiccional",
                        ],
                        "puntos": [
                            "La Opinión de Comité 603 de ACOG y AUGS establece seis pasos mínimos para evaluar la incontinencia urinaria de esfuerzo no complicada antes de tratamiento primario: historia detallada, uroanálisis, exploración física pélvica, demostración objetiva de fuga con esfuerzo, valoración de movilidad uretral y medición del residuo posmiccional. Cumplir estos seis pasos evita estudios invasivos rutinarios innecesarios.",
                            "La prueba de esfuerzo o de la tos se realiza con vejiga confortablemente llena (alrededor de 200 a 300 mililitros) primero en litotomía dorsal. La fuga inmediata de chorros finos sincrónica con la tos confirma IUE; si la prueba resulta negativa en supino y la sospecha clínica persiste, debe repetirse en bipedestación con piernas ligeramente separadas antes de descartarla. Un chorro retrasado segundos después de toser obliga a sospechar hiperactividad del detrusor inducida por tos y no fuga mecánica pura.",
                            "La hipermovilidad uretral se identifica clínicamente observando rotación descendente clara del meato y la pared vaginal anterior durante Valsalva, o cuantificando un cambio angular mayor o igual a treinta grados desde la horizontal con la prueba del hisopo en el eje uretral. La ausencia de hipermovilidad (uretra fija) alerta hacia deficiencia esfinteriana intrínseca y peor respuesta a técnicas convencionales. En la práctica actual, la exploración clínica detallada y el descenso visible suelen bastar sin necesidad sistemática del hisopo.",
                            "El residuo posmiccional se mide de preferencia con ultrasonido vesical portátil o mediante cateterismo estéril inmediato tras una micción espontánea. Un volumen menor de 150 mililitros se considera normal en ausencia de síntomas obstructivos; valores persistentemente elevados orientan a hipoactividad del detrusor, obstrucción por prolapso avanzado o disinergia y contraindican iniciar antimuscarínicos sin estudio adicional. Cuando supera ese corte o existen dudas de medición, conviene repetirlo tras otra micción cómoda para descartar retención circunstancial.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la prueba de esfuerzo en litotomía dorsal con vejiga llena, la paciente tose fuerte y no fuga al instante, sino seis segundos después acompañada de deseo miccional intenso. ¿Qué diagnóstico sugieres y qué harías?",
                            "respuesta": "Fuga por hiperactividad del detrusor inducida por tos (urgencia) más que incontinencia de esfuerzo mecánica pura. Conviene revisar diario miccional, descartar infección con EGO y priorizar entrenamiento vesical antes de considerar cualquier procedimiento antiincontinencia.",
                        },
                    },
                    {
                        "titulo": "Manejo conservador de primera línea: Kegel, vejiga, estilo de vida y pesarios",
                        "rotulos": [
                            "Modificación de peso y factores diarios",
                            "Ejercicios supervisados del piso pélvico",
                            "Entrenamiento vesical y control de urgencia",
                            "Estrógenos locales y pesarios de continencia",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Intervenciones preventivas y de primera línea sobre peso, tabaquismo, estreñimiento y hábitos hídricos que reducen de forma sostenida los episodios de fuga.",
                        ),
                        "puntos": [
                            "Las modificaciones de estilo de vida son base obligatoria para todo subtipo de incontinencia. En mujeres con sobrepeso u obesidad, una reducción sostenida de cinco a diez por ciento del peso corporal disminuye aproximadamente cuarenta a setenta por ciento los episodios semanales de fuga. Se agrega suspensión de tabaco, tratamiento del estreñimiento, moderación de cafeína y distribución equilibrada de líquidos.",
                            "El entrenamiento muscular del piso pélvico o ejercicios de Kegel supervisados constituye la primera línea con mayor respaldo para IUE y IUM. Muchos fallos ocurren porque la paciente puja en lugar de elevar hacia adentro; por ello debe confirmarse contracción correcta por palpación. Un esquema efectivo incluye ocho a doce contracciones sostenidas de seis a diez segundos, tres series diarias durante al menos doce semanas.",
                            "En la urgencia y la vejiga hiperactiva predomina el entrenamiento vesical: se emplean intervalos miccionales programados que aumentan gradualmente cada semana, junto con técnicas de supresión de urgencia como detenerse, respirar despacio y ejecutar cuatro a cinco contracciones rápidas del piso pélvico para inhibir reflejamente al detrusor hasta que ceda la ola imperiosa.",
                            "En pacientes posmenopáusicas con atrofia urogenital, los estrógenos vaginales locales a dosis bajas mejoran síntomas de urgencia, frecuencia e infecciones recurrentes, mientras la terapia sistémica oral no se indica para tratar incontinencia. Para la IUE desencadenada por ejercicio o como alternativa no quirúrgica, los pesarios de continencia con botón suburetral ofrecen soporte mecánico inmediato sin cirugía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 44 años presenta IUE moderada que solo ocurre al correr cinco kilómetros diarios y no desea cirugía por ahora. ¿Qué medidas de primera línea le ofreces?",
                            "respuesta": "Entrenamiento supervisado de Kegel por mínimo 12 semanas (confirmando contracción correcta) más oferta de pesario de continencia con nódulo suburetral para uso intermitente durante el ejercicio, junto con optimización de ingesta líquida y manejo de estreñimiento si existe.",
                        },
                    },
                    {
                        "titulo": "Farmacoterapia de la vejiga hiperactiva: antimuscarínicos y agonistas beta-3",
                        "rotulos": [
                            "Mecanismo y selección de antimuscarínicos",
                            "Contraindicaciones y criterios geriátricos",
                            "Agonistas beta-3 adrenérgicos",
                            "Evaluación de respuesta y adherencia",
                        ],
                        "puntos": [
                            "Cuando el entrenamiento vesical y los cambios conductuales resultan insuficientes en la IUU o vejiga hiperactiva, se escala a farmacoterapia oral. Los antimuscarínicos (oxibutinina, tolterodina, solifenacina, darifenacina, fesoterodina y trospio) bloquean receptores M2 y M3 del detrusor reduciendo contracciones involuntarias; las formulaciones de liberación prolongada y los agentes más selectivos M3 mejoran tolerancia. El cloruro de trospio, amina cuaternaria, cruza mínimamente la barrera hematoencefálica y puede considerarse cuando no existe agonista beta-3 disponible.",
                            "Antes de prescribir antimuscarínicos es imprescindible verificar sus contraindicaciones absolutas: glaucoma de ángulo estrecho no controlado, retención urinaria o residuo elevado, miastenia gravis y obstrucción gastrointestinal grave. Sus efectos adversos más frecuentes son xerostomía, estreñimiento y visión borrosa; en adultas mayores, la carga anticolinérgica acumulada incrementa riesgo de delirio y deterioro cognitivo, por lo que se desaconsejan especialmente agentes como oxibutinina de liberación inmediata. Siempre revisa fármacos concomitantes como antihistamínicos sedantes o antidepresivos tricíclicos antes de añadir otro anticolinérgico.",
                            "Los agonistas selectivos beta-3 adrenérgicos —mirabegrón y vibegrón— promueven la relajación del detrusor durante la fase de llenado sin bloquear receptores muscarínicos. Presentan eficacia comparable con tasas mínimas de boca seca, estreñimiento y efectos cognitivos, convirtiéndose en excelente opción para adultas mayores; con mirabegrón debe vigilarse presión arterial antes y durante el tratamiento, evitándolo en hipertensión grave no controlada.",
                            "Toda terapia farmacológica exige consejería realista desde el inicio: el efecto clínico suele estabilizarse entre cuatro y doce semanas y los beneficios dependen del apego combinado con entrenamiento vesical. Si un fármaco falla o produce intolerancia, puede cambiarse de clase o emplear combinación supervisada; ante refractariedad se refiere a tercera línea (neuromodulación sacra, estimulación del tibial posterior o toxina botulínica intravesical).",
                        ],
                    },
                    {
                        "titulo": "Estrategia en incontinencia urinaria mixta y criterios de escalamiento quirúrgico",
                        "rotulos": [
                            "Priorización por síntoma predominante",
                            "Por qué evitar cirugía directa ante urgencia",
                            "Opciones quirúrgicas para IUE persistente",
                            "Banderas de referencia subespecializada",
                        ],
                        "puntos": [
                            "En la incontinencia urinaria mixta se aplica una estrategia escalonada que inicia con medidas conductuales, pérdida de peso y rehabilitación muscular efectivas para ambos componentes. Cuando persiste molestia significativa, suele tratarse primero la urgencia mediante entrenamiento vesical y farmacoterapia porque el componente de hiperactividad del detrusor puede empeorar o generar insatisfacción si se interviene el esfuerzo de manera prematura.",
                            "La cirugía antiincontinencia mejora de manera confiable el escape mecánico por tos, pero no cura de forma predecible la urgencia vesical e incluso puede desencadenar urgencia de novo en una proporción relevante de pacientes. Por esta razón, la consejería honesta sobre qué síntomas resolverá la intervención y cuáles requerirán tratamiento médico continuo es indispensable antes del consentimiento informado.",
                            "En mujeres con IUE persistente refractaria al manejo conservador que cumplen criterios de caso no complicado y han completado su paridad o comprenden riesgos obstétricos futuros, las guías AUA/SUFU reconocen los cabestrillos mediouretrales sintéticos (retropúbico o transobturador), los cabestrillos autólogos de fascia, la colposuspensión tipo Burch y los agentes de abultamiento uretral como alternativas eficaces según perfil. El cabestrillo retropúbico tiene leve ventaja en deficiencia intrínseca o uretra fija con mayor riesgo de perforación vesical, mientras el transobturador evita el espacio retropúbico pero puede causar dolor inguinal transitorio.",
                            "Finalmente, el residente debe referir oportunamente a uroginecología cuando identifique hematuria, dolor pélvico persistente, infecciones recurrentes, prolapso avanzado sintomático, antecedente de radioterapia o cirugía antiincontinencia fallida, sospecha neurológica, residuo posmiccional elevado persistente o fístula urogenital probable. En pacientes con comorbilidad quirúrgica elevada o preferencia por mínima invasividad, los agentes de abultamiento uretral permiten mejorar síntomas con menor morbilidad aunque requieren posibles reinyecciones periódicas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación clínica de subtipos y terapéutica inicial de la incontinencia",
                    "columnas": ["Subtipo", "Síntoma guía", "Hallazgo clave", "Primera línea", "Escalamiento"],
                    "filas": [
                        ["Esfuerzo (IUE)", "Fuga con tos, risa o carga", "Prueba de tos +, RPM <150 mL", "Kegel >=12 sem, peso, pesario", "Cabestrillo / Burch / abultamiento"],
                        ["Urgencia (IUU)", "Deseo súbito imperioso", "Diario con frecuencia/urgencia", "Entrenamiento vesical, irritantes", "Beta-3 o antimuscarínico -> 3.ª línea"],
                        ["Mixta (IUM)", "Combina esfuerzo + urgencia", "Definir síntoma más molesto", "Peso + Kegel + vejiga", "Tratar urgencia; luego valorar cirugía"],
                        ["Rebosamiento", "Goteo continuo, chorro débil", "RPM persistentemente elevado", "Desobstruir / cateterismo", "Estudio urodinámico y neurológico"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir antimuscarínicos sin descartar retención urinaria (RPM elevado), glaucoma de ángulo estrecho o carga anticolinérgica cognitiva en adultas mayores.",
                    "Iniciar tratamiento farmacológico o programar cirugía antiincontinencia sin examen general de orina previo que descarte infección o hematuria.",
                    "Indicar mirabegrón en una paciente con hipertensión arterial grave no controlada (>=180/110 mmHg) sin estabilización ni alternativa.",
                    "Ofrecer un cabestrillo mediouretral prometiendo resolución total de síntomas severos de urgencia y frecuencia nocturna.",
                    "Omitir la repetición de la prueba de esfuerzo en bipedestación cuando resulta negativa en supino pese a historia clásica de IUE.",
                ],
                "perlas": [
                    "Los seis pasos ACOG CO 603 bastan para evaluar la IUE no complicada sin exigir urodinamia multicanal de rutina.",
                    "Un diario miccional de tres días identifica poliuria nocturna, exceso de cafeína y capacidad funcional reducida con costo mínimo.",
                    "En obesidad, bajar apenas 5–10 % del peso corporal reduce entre 40 y 70 % los episodios de fuga urinaria.",
                    "Los ejercicios de Kegel requieren confirmar contracción correcta sin pujar y sostenerse al menos 12 semanas para valorar respuesta real.",
                    "Los agonistas beta-3 (mirabegrón, vibegrón) evitan xerostomía y riesgo cognitivo anticolinérgico en mujeres mayores.",
                    "En incontinencia mixta controla primero el componente más molesto, habitualmente la urgencia, y aconseja expectativas reales antes de operar.",
                ],
            },
            "guion": {
                "entrada": "En el segundo tema abordamos uno de los motivos más frecuentes y silenciosos de la ginecología ambulatoria: la incontinencia urinaria. Aprenderás a distinguir esfuerzo, urgencia y mixta con herramientas de consultorio, indicar primera línea con precisión y manejar fármacos con seguridad.",
                "puentes": [
                    "Partamos de las definiciones clínicas de esfuerzo, urgencia, mixta y rebosamiento sin olvidar las causas transitorias reversibles.",
                    "Revisemos la historia dirigida, el enorme valor del diario miccional de tres días, el uroanálisis y la exploración uroginecológica.",
                    "Apliquemos los seis pasos de ACOG CO 603: prueba de tos, movilidad uretral y residuo posmiccional.",
                    "Construyamos el manejo conservador de primera línea: peso, Kegel supervisado, entrenamiento vesical, estrógenos locales y pesarios.",
                    "Comparemos ahora antimuscarínicos frente a agonistas beta-3 cuidando contraindicaciones y riesgo cognitivo en mayores.",
                    "Cerremos integrando la estrategia escalonada para la incontinencia mixta y cuándo escalar a cirugía o subespecialidad.",
                ],
                "cierre": "Cuando interrogas con empatía, mides un diario de tres días y respetas el orden conservador antes de escalar, la mayoría de las mujeres recupera control y calidad de vida.",
            },
            "tarjetas": [
                card("¿Qué información mínima aporta un diario miccional de tres días que no captura una entrevista verbal?", "Cuantifica horarios, volúmenes miccionales, ingesta líquida, episodios de fuga con desencadenante y urgencia, detectando poliuria global (>40 mL/kg/día) o nocturna (>33 % en mayores de 65 años)."),
                card("Enumera los seis pasos de evaluación mínima que exige ACOG CO 603 en la IUE no complicada antes de cirugía primaria.", "Historia clínica detallada, examen general de orina, exploración física pélvica, demostración objetiva de fuga al esfuerzo, evaluación de movilidad uretral y medición del residuo posmiccional."),
                card("Si la prueba de la tos resulta negativa en litotomía dorsal pero la historia sugiere IUE clara, ¿qué ajuste clínico corresponde?", "Verificar que la vejiga tenga llenado confortable (200–300 mL) y repetir la prueba de esfuerzo en bipedestación con las piernas ligeramente separadas."),
                card("¿Qué punto de corte define un residuo posmiccional normal en la evaluación ambulatoria de la IUE no complicada?", "Un volumen menor de 150 mL medido por ultrasonido vesical portátil o cateterismo inmediato tras micción espontánea, en ausencia de síntomas obstructivos."),
                card("En mujeres con obesidad e incontinencia urinaria, ¿cuál es el impacto esperado de una pérdida sostenida del 5 al 10 % del peso corporal?", "Una reducción aproximada del 40 al 70 % en los episodios semanales de fuga urinaria, constituyendo intervención de primera línea en esfuerzo y urgencia."),
                card("¿Qué prescripción básica hace efectivos los ejercicios de Kegel y cuánto tiempo mínimo se requieren antes de juzgar falla?", "Confirmar contracción correcta sin pujar y realizar 8–12 contracciones sostenidas de 6–10 segundos, 3 series diarias, por un mínimo de 12 semanas supervisadas."),
                card("¿Qué técnica conductual de primera línea se emplea específicamente para suprimir una ola súbita de urgencia en la vejiga hiperactiva?", "Entrenamiento vesical con micciones programadas progresivas junto con detenerse, respirar lento y efectuar 4–5 contracciones rápidas del piso pélvico para inhibir el detrusor."),
                card("¿Por qué se recomiendan estrógenos vaginales locales pero no sistémicos en mujeres posmenopáusicas con síndrome genitourinario e incontinencia?", "Los estrógenos locales mejoran trofismo uretral/vaginal, síntomas de urgencia e infecciones recurrentes con mínima absorción; la terapia oral sistémica puede incluso empeorar la incontinencia."),
                card("¿Cuáles son las cuatro contraindicaciones clásicas absolutas de los fármacos antimuscarínicos en vejiga hiperactiva?", "Glaucoma de ángulo estrecho no controlado, retención urinaria o residuo posmiccional elevado, miastenia gravis y obstrucción o retención gastrointestinal grave."),
                card("¿Qué ventaja clínica ofrecen los agonistas beta-3 (mirabegrón, vibegrón) sobre los antimuscarínicos en mujeres mayores de 65 años?", "Logran eficacia similar con mínima xerostomía, estreñimiento y sin carga anticolinérgica ni deterioro cognitivo asociado; con mirabegrón solo debe vigilarse hipertensión arterial."),
                card("¿Qué precaución cardiovascular específica exige el uso de mirabegrón en el manejo de la vejiga hiperactiva?", "Medir la presión arterial al inicio y periódicamente durante el tratamiento; evitarlo en pacientes con hipertensión grave no controlada (>=180/110 mmHg)."),
                card("En una paciente con incontinencia urinaria mixta (esfuerzo y urgencia), ¿qué principio guía la secuencia terapéutica?", "Iniciar medidas conservadoras comunes y tratar primero el componente más molesto —habitualmente la urgencia con terapia conductual y fármacos— antes de considerar un cabestrillo quirúrgico."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 48 años refiere fuga de orina exclusivamente al toser y correr, sin urgencia ni nicturia, con dos partos vaginales previos. En consulta tiene EGO normal, prueba de tos positiva, hipermovilidad uretral y residuo posmiccional de 40 mL. ¿Qué paso sigue si desea cirugía tras fallar rehabilitación?",
                    [
                        ("Exigir obligatoriamente resonancia magnética pélvica y cistoscopía a toda paciente", False, "No están indicadas de rutina en IUE pura no complicada sin hematuria ni síntomas complejos."),
                        ("Puede proceder a valoración de cirugía antiincontinencia primaria sin requerir urodinamia multicanal de rutina", True, "Exacto: cumple los seis pasos de ACOG CO 603 como IUE no complicada, donde la urodinamia no mejora desenlaces quirúrgicos."),
                        ("Indicar mirabegrón de por vida porque las mujeres jóvenes no deben operarse", False, "Los agonistas beta-3 tratan urgencia/vejiga hiperactiva, no IUE mecánica pura."),
                        ("Repetir antibiótico profiláctico tres meses aunque el EGO sea completamente normal", False, "No hay indicación de antibióticos con uroanálisis normal y ausencia de infección."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de los siguientes hallazgos convierte una aparente incontinencia de esfuerzo en un caso «complicado» que amerita estudio adicional o referencia especializada?",
                    [
                        ("Edad de 45 años con paridad de dos partos eutócicos", False, "La edad reproductiva media y la multiparidad son factores habituales de IUE no complicada."),
                        ("Prueba de tos positiva inmediatamente al reír en bipedestación", False, "Demuestra objetivamente el síntoma típico de esfuerzo."),
                        ("Residuo posmiccional persistente de 230 mL acompañado de infecciones urinarias recurrentes", True, "Correcto: el vaciado incompleto elevado e infecciones recurrentes requieren excluir obstrucción, prolapso o disfunción neurogénica antes de operar."),
                        ("Índice de masa corporal de 29 kg/m² sin cirugías previas", False, "El sobrepeso es modificable y no convierte por sí mismo el cuadro en complicado."),
                    ],
                ),
                preg(
                    3,
                    "Una mujer de 74 años con vejiga hiperactiva y deterioro cognitivo leve requiere farmacoterapia porque el entrenamiento vesical fue insuficiente. ¿Cuál opción presenta el perfil de seguridad más favorable?",
                    [
                        ("Oxibutinina de liberación inmediata a dosis altas tres veces al día", False, "Posee altísima carga anticolinérgica y riesgo importante de confusión, delirio y empeoramiento cognitivo."),
                        ("Cloruro de tolterodina junto con difenhidramina nocturna para dormir mejor", False, "Suma peligrosa de agentes anticolinérgicos que eleva caídas y deterioro cognitivo."),
                        ("Mirabegrón (si su presión arterial está controlada) o vibegrón, por ausencia de carga anticolinérgica central", True, "Exacto: los agonistas beta-3 evitan efectos cognitivos y minimizan boca seca y estreñimiento en geriatría."),
                        ("Restricción hídrica extrema por debajo de 500 mL diarios", False, "Provoca deshidratación, orina concentrada más irritante, estreñimiento e infecciones urinarias."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente con obesidad grado II (IMC 36 kg/m²) consulta por IUE moderada de reciente inicio. ¿Qué intervención ofrece evidencia sólida de primera línea antes de cualquier fármaco o cirugía?",
                    [
                        ("Pérdida sostenida de peso (5–10 %) combinada con ejercicios supervisados de Kegel por al menos 12 semanas", True, "Exacto: ambos pilares disminuyen drásticamente la frecuencia de fuga y reducen complicaciones perioperatorias si luego requiere cirugía."),
                        ("Terapia hormonal sistémica oral con estrógenos conjugados para reforzar la uretra", False, "Los estrógenos sistémicos no mejoran la IUE e incluso pueden agravar los episodios de fuga."),
                        ("Colocación inmediata de toxina botulínica intravesical", False, "La toxina botulínica es tercera línea para vejiga hiperactiva refractaria, nunca primera línea para IUE."),
                        ("Oxibutinina transdérmica como monoterapia exclusiva", False, "Los antimuscarínicos no corrigen la falla mecánica de esfuerzo."),
                    ],
                ),
                preg(
                    5,
                    "Durante el diario miccional de tres días de una mujer de 55 años que bebe cinco tazas diarias de café y acude doce veces al baño con urgencia, ¿qué indicación conductual inicial es más apropiada?",
                    [
                        ("Duplicar la ingesta nocturna de agua para diluir la cafeína", False, "Sobrecargar líquidos en la noche empeorará drásticamente la nicturia y las fugas nocturnas."),
                        ("Indicar reducción gradual de cafeína y bebidas irritantes junto con entrenamiento vesical progresivo e inhibición de urgencia", True, "Correcto: el diario revela un disparador modificable claro que responde excelente a medidas conductuales."),
                        ("Solicitar inmediatamente urografía excretora y resonancia cerebral", False, "Estudios innecesarios ante un cuadro clínico típico sin hematuria ni déficit neurológico."),
                        ("Colocar sonda Foley permanente para permitir descanso del detrusor", False, "Genera infección, trauma uretral e inmovilidad; está totalmente contraindicada."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál de las siguientes situaciones constituye una contraindicación absoluta para iniciar solifenacina en una mujer con incontinencia de urgencia?",
                    [
                        ("Antecedente de hipertensión arterial bien controlada con losartán", False, "La hipertensión controlada no contraindica los antimuscarínicos."),
                        ("Menopausia natural hace cuatro años sin terapia hormonal", False, "Al contrario, es frecuente combinar estrógenos vaginales locales con manejo de urgencia."),
                        ("Uso simultáneo de vitamina D y calcio oral", False, "No existe interacción antimuscarínica de riesgo."),
                        ("Glaucoma de ángulo estrecho no controlado", True, "Correcto: el bloqueo muscarínico induce midriasis y puede precipitar cierre angular agudo y ceguera."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente con incontinencia mixta (3 escapes semanales al reír y 15 episodios semanales de urgencia intensa con nicturia) solicita «operarse de una vez». ¿Cuál es la conducta clínica prudente?",
                    [
                        ("Programar cabestrillo mediouretral inmediato prometiendo eliminar la urgencia y la nicturia", False, "Operar primero sin tratar la urgencia predominante conduce a insatisfacción y riesgo de urgencia de novo."),
                        ("Indicar medidas conservadoras y tratar prioritariamente la urgencia (entrenamiento vesical y farmacoterapia si precisa), reevaluando después la necesidad quirúrgica para el esfuerzo", True, "Exacto: en IUM se aborda primero el componente más molesto, especialmente cuando predomina urgencia."),
                        ("Negar para siempre cualquier tratamiento quirúrgico aunque persista IUE grave tras controlar urgencia", False, "Si controla la urgencia y persiste IUE molesta, sí puede beneficiarse de cirugía con consejería adecuada."),
                        ("Prescribir dos antimuscarínicos distintos combinados desde el primer día", False, "Aumenta toxicidad anticolinérgica sin respaldo como manejo inicial."),
                    ],
                ),
                preg(
                    8,
                    "Al realizar una revisión de primera consulta por incontinencia, ¿qué prueba de laboratorio es indispensable antes de establecer cualquier diagnóstico definitivo de vejiga hiperactiva?",
                    [
                        ("Examen general de orina (con urocultivo si sugiere infección) para descartar IVU, glucosuria y hematuria", True, "Correcto: la vejiga hiperactiva es un diagnóstico clínico que exige excluir infección, hematuria y otras patologías vesicales."),
                        ("Perfil hormonal completo con hormona antimülleriana y prolactina", False, "No tienen utilidad en el diagnóstico de vejiga hiperactiva."),
                        ("Estudio urodinámico multicanal en todas las pacientes desde la primera visita", False, "No es necesario para iniciar primera línea conservadora ni en IUE no complicada."),
                        ("Tomografía abdominopélvica contrastada de rutina", False, "Expone a radiación innecesaria sin indicación inicial en ausencia de banderas rojas."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Abordaje escalonado de la incontinencia urinaria mixta en consulta",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 53 años con escapes al estornudar desde hace dos años y episodios diarios recientes de urgencia difícil de contener. Consume cuatro cafés al día, tiene IMC de 31 kg/m² e hipertensión controlada (126/78 mmHg). ¿Qué paso diagnóstico realizas antes de iniciar fármacos?",
                        "opciones": [
                            {"t": "Prescribir oxibutinina inmediata y programar cabestrillo quirúrgico la próxima semana", "ok": False, "ir": "n1", "fb": "Nunca inicies fármacos ni cirugía sin descartar infección/hematuria y sin completar evaluación básica ni manejo conservador."},
                            {"t": "Solicitar diario miccional de tres días, examen general de orina, exploración pélvica con prueba de tos y residuo posmiccional", "ok": True, "ir": "n2", "fb": "Exacto: completas la evaluación básica objetiva para cuantificar ambos componentes y descartar causas reversibles."},
                            {"t": "Solicitar urodinamia multicanal de emergencia antes de interrogar hábitos", "ok": False, "ir": "n1", "fb": "La urodinamia no sustituye el diario ni el EGO y no se indica como primer paso ambulatorio."},
                        ],
                    },
                    "n2": {
                        "texto": "El EGO es normal, la prueba de tos es positiva con movilidad uretral y el residuo posmiccional es de 35 mL. El diario muestra 11 micciones/día, consumo alto de cafeína y predominio molesto de urgencia. ¿Cuál es la mejor primera línea?",
                        "opciones": [
                            {"t": "Pérdida de peso (5–10 %), reducción de cafeína, ejercicios de Kegel supervisados por 12 semanas y entrenamiento vesical con supresión de urgencia", "ok": True, "ir": "n3", "fb": "Manejo ejemplar basado en evidencia que aborda ambos componentes antes de escalar a fármacos o cirugía."},
                            {"t": "Suspender toda ingesta de agua después del mediodía y usar diurético vespertino", "ok": False, "ir": "n2", "fb": "Un diurético vespertino agravaría gravemente la urgencia y la nicturia."},
                            {"t": "Estrógenos orales sistémicos en monoterapia para cerrar el esfínter", "ok": False, "ir": "n2", "fb": "La terapia hormonal oral no trata la incontinencia urinaria y puede empeorarla."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras doce semanas, la paciente redujo 6 % de peso y mejoró notablemente la fuga al esfuerzo, pero persiste urgencia molesta que afecta su trabajo. Su presión arterial sigue controlada en 124/76 mmHg y refiere estreñimiento crónico. ¿Qué escalamiento farmacológico resulta más razonable?",
                        "opciones": [
                            {"t": "Indicar cirugía con cabestrillo mediouretral para resolver exclusivamente la urgencia residual", "ok": False, "ir": "n3", "fb": "El cabestrillo trata esfuerzo mecánico, no urgencia residual; incluso podría empeorarla."},
                            {"t": "Oxibutinina de liberación inmediata porque nunca produce estreñimiento", "ok": False, "ir": "n3", "fb": "La oxibutinina inmediata es uno de los antimuscarínicos con mayor tasa de xerostomía y estreñimiento."},
                            {"t": "Iniciar un agonista beta-3 como mirabegrón (vigilando TA) o vibegrón, manteniendo el entrenamiento vesical y el control del estreñimiento", "ok": True, "ir": "fin", "fb": "Decisión óptima: respetas comorbilidades (estreñimiento), aprovechas la TA controlada y evitas efectos anticolinérgicos."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje de la incontinencia urinaria: clasificación IUE/IUU/IUM, evaluación ACOG CO 603, manejo conservador, farmacoterapia segura y escalamiento oportuno.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 155 — Urinary Incontinence in Women", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/26488524/"},
                {"nombre": "ACOG Committee Opinion No. 603 — Evaluation of Uncomplicated Stress Urinary Incontinence", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24848922/"},
                {"nombre": "NICE Guideline NG123 — Urinary incontinence and pelvic organ prolapse in women", "anio": 2019, "url": "https://www.nice.org.uk/guidance/ng123"},
                {"nombre": "AUA/SUFU Guideline — Diagnosis and Treatment of Idiopathic Overactive Bladder", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38652431/"},
                {"nombre": "AUA/SUFU Guideline Update — Surgical Treatment of Female Stress Urinary Incontinence", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37096730/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b6-prolapso-organos-pelvicos-popq",
            "numero": 3,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Prolapso de órganos pélvicos (POP-Q)",
            "subtitulo": "Fisiopatología y presentación clínica, medición estandarizada de los nueve puntos POP-Q, estadios 0 a IV, selección de pesarios, cirugía reconstructiva nativa frente a sacrocolpopexia u obliterativa y detección de incontinencia oculta",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Cuadrícula 3×3 del sistema POP-Q con referencia himenal, estadios 0 a IV, tipos de pesarios, opciones quirúrgicas reconstructivas y obliterativas y prueba de esfuerzo con reducción",
            "preguntaInicial": "Evalúas a una mujer de 64 años con sensación de masa vaginal que protruye fuera del introito al caminar y dificultad para iniciar la micción que solo cede al empujar la pared anterior con el dedo. Al explorar encuentras el cérvix en +3 cm, el punto Ba en +4 cm y longitud vaginal total de 8 cm: ¿qué estadio POP-Q corresponde y qué factores deciden entre pesario, cirugía reconstructiva o procedimiento obliterativo?",
            "resumen": {
                "intro": "El prolapso de órganos pélvicos constituye una condición altamente prevalente cuya incidencia quirúrgica crece con el envejecimiento poblacional. Sin un sistema objetivo de medición, expresiones ambiguas como «cistocele moderado» impiden comparar exploraciones entre médicos, seguir la evolución con el tiempo o evaluar el éxito real de una cirugía. El sistema POP-Q estandariza la exploración en centímetros y sustenta la decisión clínica fundamental de tratar únicamente prolapsos sintomáticos mediante opciones alineadas a los objetivos funcionales de cada paciente.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología, sintomatología y evaluación clínica del prolapso",
                        "rotulos": [
                            "Factores etiológicos acumulativos",
                            "Síntomas vaginales, urinarios y defecatorios",
                            "Criterio maestro: prolapso sintomático",
                            "Exploración en Valsalva y bipedestación",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b6-svg-popq-prolapso",
                            "Esquema de los nueve puntos POP-Q en referencia al plano del himen, estadios 0 a IV y elección entre pesario o cirugía.",
                        ),
                        "puntos": [
                            "El prolapso resulta de la interacción entre predisposición genética, parto vaginal —particularmente macrosomía, partos instrumentados y multiparidad—, envejecimiento, hipoestrogenismo, obesidad, tos crónica, estreñimiento pertinaz y cirugías pélvicas previas. Todos estos factores deterioran de forma progresiva la placa muscular del elevador del ano y los ligamentos de suspensión apical.",
                            "El síntoma más específico y sensible es sentir o ver un bulto o protrusión en el introito vaginal que empeora al final del día o al cargar peso y mejora en decúbito. Pueden coexistir presión pélvica, erosión mucosal con sangrado leve, dificultad para vaciar vejiga o recto que obliga a maniobras manuales de reducción vaginal (ferulización) y dispareunia o evitación sexual.",
                            "Una regla central de ACOG/AUGS es que la mayoría de los prolapsos anatómicos leves o asintomáticos no requieren cirugía ni pesario, ya que muchos permanecen estables o incluso regresan ligeramente con el tiempo. El tratamiento se reserva para prolapso sintomático o complicaciones objetivas como ulceración refractaria, retención urinaria recurrente o hidronefrosis obstructiva por acodamiento ureteral.",
                            "La exploración se ejecuta con vejiga vacía, idealmente en litotomía dorsal usando un espéculo de Sims o la valva posterior desmontada para retraer de forma selectiva cada pared mientras la paciente puja con fuerza. Si la paciente refiere que la protrusión es mayor que la observada en camilla, debe confirmarse la extensión máxima en bipedestación o en cuclillas antes de estadificar.",
                        ],
                    },
                    {
                        "titulo": "Sistema POP-Q: los nueve puntos de referencia y la cuadrícula 3×3",
                        "rotulos": [
                            "Referencia cero en el plano himenal",
                            "Compartimento anterior y ápice (Aa, Ba, C, D)",
                            "Compartimento posterior (Ap, Bp)",
                            "Hiato, periné y longitud vaginal total",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Secuencia exploratoria sistemática para registrar los nueve puntos POP-Q sin omitir el compartimento apical ni confundir puntos fijos y variables.",
                        ),
                        "puntos": [
                            "El sistema POP-Q mide en centímetros la posición de seis puntos internos respecto al plano del himen definido como cero: los valores proximales (dentro de la vagina) llevan signo negativo, en el plano exacto se registran como cero y los que protruyen fuera del himen llevan signo positivo. Esta convención universal elimina la subjetividad entre observadores.",
                            "En la pared anterior se ubican Aa (punto fijo en la línea media a tres centímetros proximales al meato uretral, rango −3 a +3 cm) y Ba (el punto más distal de la porción superior entre Aa y el fórnix anterior; si no hay prolapso equivale a −3 cm). En el ápice se miden C (borde más distal del cérvix o de la cúpula poshisterectomía) y D (fondo de saco posterior, que se omite cuando no existe cérvix).",
                            "En la pared posterior se determinan de forma análoga Ap (punto fijo a tres centímetros proximales al himen en la línea media posterior, rango −3 a +3 cm) y Bp (punto más distal entre Ap y el fondo de saco posterior, −3 cm en ausencia de prolapso). Todas estas mediciones internas se toman durante esfuerzo máximo sostenido de Valsalva.",
                            "La fila media de la cuadrícula de tres por tres registra gh (hiato genital, del centro del meato uretral a la comisura posterior del himen), pb (cuerpo perineal, de la comisura posterior al centro del orificio anal) y tvl (longitud vaginal total, máxima profundidad con el prolapso completamente reducido). El único parámetro medido en reposo y no en Valsalva es la longitud vaginal total.",
                        ],
                        "ejercicio": {
                            "pregunta": "Evalúas a una paciente poshisterectomía total con una cuadrícula POP-Q incompleta donde alguien anotó «D = −6 cm» y midió tvl durante Valsalva. ¿Qué dos errores técnicos detectas?",
                            "respuesta": "Primero, tras histerectomía total no existe cérvix ni inserción uterosacra cervical separable, por lo que el punto D debe omitirse. Segundo, la longitud vaginal total (tvl) siempre se mide en reposo tras reducir el prolapso, nunca durante el esfuerzo de Valsalva.",
                        },
                    },
                    {
                        "titulo": "Estadios 0 a IV de POP-Q e interpretación de errores frecuentes",
                        "rotulos": [
                            "Criterios numéricos de estadios 0, I y II",
                            "Criterios de estadios III y IV",
                            "Regla de los dos centímetros de tvl",
                            "Subtipos por compartimento dominante",
                        ],
                        "puntos": [
                            "El estadio global se define siempre por el punto más distal de cualquiera de los compartimentos en esfuerzo máximo. Estadio 0 significa soporte perfecto sin prolapso (Aa, Ap, Ba y Bp iguales a −3 cm y C o D dentro de dos centímetros de −tvl). Estadio I implica que la porción más distal queda más de un centímetro por encima del himen (menor que −1 cm).",
                            "El estadio II abarca cuando el punto más distal se sitúa desde un centímetro proximal hasta un centímetro distal del plano himenal inclusive (rango −1 a +1 cm). Este estadio suele subdividirse en la práctica clínica porque muchos estadios II altos (−1 cm) son asintomáticos, mientras que los que alcanzan +1 cm generan con frecuencia sensación de cuerpo extraño.",
                            "El estadio III corresponde a un descenso mayor de un centímetro por fuera del himen (+1 cm), pero menor que la longitud vaginal total menos dos centímetros (+[tvl − 2] cm). El estadio IV representa eversión completa del tracto genital inferior, cuando el punto más distal alcanza o supera +(tvl − 2) centímetros; en histerectomía previa equivale a eversión total de la cúpula vaginal.",
                            "Para calcular el umbral entre III y IV resulta clave la regla de dos centímetros: en una paciente con tvl de 8 cm, +(tvl − 2) equivale a +6 cm; por ello un punto máximo en +4 cm es estadio III y no IV. Otros errores comunes incluyen usar valva demasiado rígida que oculta el compartimento opuesto, no pedir Valsalva real o registrar valores de Aa/Ap mayores de +3 cm.",
                        ],
                    },
                    {
                        "titulo": "Manejo conservador: observación, rehabilitación y selección de pesarios",
                        "rotulos": [
                            "Vigilancia y medidas sobre presión abdominal",
                            "Rehabilitación muscular en estadios leves",
                            "Pesarios de soporte frente a ocupación",
                            "Cuidado periódico y efectos adversos",
                        ],
                        "puntos": [
                            "Toda mujer con prolapso asintomático o sintomático leve debe recibir explicación tranquilizadora, control del estreñimiento, reducción de peso si existe obesidad, cese de tabaquismo para disminuir tos crónica y modificación de levantamiento de cargas pesadas. Estas estrategias reducen progresión sintomática y preparan mejor el terreno si en el futuro se requiere cirugía.",
                            "El entrenamiento supervisado del piso pélvico mejora los síntomas de presión y puede frenar la progresión en estadios I y II sintomáticos leves, aunque no revierte anatómicamente eversiones avanzadas estadios III o IV. Debe ofrecerse especialmente en posparto y mujeres que desean evitar o postergar dispositivos vaginales o cirugía.",
                            "Los pesarios de silicona representan una excelente opción no quirúrgica en cualquier edad y estadio. Se dividen en pesarios de soporte —como el anillo con o sin membrana, ideales para estadios II y III con periné funcional, compatibles con actividad sexual— y pesarios de ocupación de espacio —como Gellhorn, dona o cubo—, reservados para estadios III–IV o hiato genital muy amplio cuando el anillo se expulsa.",
                            "El seguimiento del pesario incluye revisión inicial a las dos a cuatro semanas y controles periódicos cada tres a seis meses (o autolimpieza si la paciente maneja cubo o anillo). En posmenopáusicas se añaden estrógenos vaginales locales para prevenir ulceración, erosión mucosa, flujo fétido o fístula por abandono prolongado; una úlcera activa exige retiro temporal y cicatrización antes de reinsertarlo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 78 años con prolapso estadio IV (tvl 8 cm, Ba +6 cm), hiato amplio (gh 5.5 cm) y mala función cardíaca. Se intentó un pesario de anillo pero lo expulsó al caminar. ¿Qué familia de pesario recomiendas ahora?",
                            "respuesta": "Un pesario de ocupación de espacio, como Gellhorn (primera opción en eversión avanzada con hiato amplio) o dona, junto con estrógenos vaginales locales y seguimiento estrecho para vigilar mucosa y tolerancia.",
                        },
                    },
                    {
                        "titulo": "Selección quirúrgica reconstructiva frente a obliterativa por compartimento",
                        "rotulos": [
                            "Objetivos y deseo de coito vaginal",
                            "Vía vaginal nativa con suspensión apical",
                            "Sacrocolpopexia y mallas transvaginales",
                            "Cirugía obliterativa: colpocleisis de LeFort",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Planeación preoperatoria individualizada del prolapso según estadio, edad, comorbilidades, deseo de fertilidad o coito vaginal y riesgo quirúrgico.",
                        ),
                        "puntos": [
                            "La elección quirúrgica exige integrar gravedad anatómica, compartimentos implicados, comorbilidades, antecedentes de cirugía previa, deseo de fertilidad futura y deseo de conservar coito vaginal. Existen dos grandes filosofías: cirugía reconstructiva, que restaura el eje y longitud vaginal normal, y cirugía obliterativa, que cierra la cavidad vaginal con mínima morbilidad en mujeres mayores que descartan definitivamente relaciones con penetración.",
                            "La reparación vaginal con tejido nativo es segura y evita complicaciones protésicas. Para el nivel I incluye suspensión alta a ligamentos uterosacros o fijación al ligamento sacroespinoso (habitualmente unilateral derecha), acompañadas de colporrafia anterior o posterior según necesidad. Dada la vecindad anatómica del uréter con los ligamentos uterosacros, la cistoscopía intraoperatoria es fundamental para confirmar permeabilidad ureteral bilateral.",
                            "La sacrocolpopexia abdominal, laparoscópica o asistida por robot une la cúpula vaginal o cérvix al ligamento longitudinal anterior del sacro mediante una malla sintética en Y, ofreciendo las mayores tasas de durabilidad anatómica en prolapso apical avanzado o recidivante. En contraste, las mallas transvaginales para prolapso fueron retiradas en numerosos países por tasas significativas de erosión, dolor pélvico crónico y dispareunia.",
                            "La colpocleisis parcial de LeFort (cuando se conserva el útero, dejando canales laterales de drenaje) o la colpocleisis total con colpectomía (poshisterectomía) alcanzan éxito superior al noventa por ciento con menor tiempo quirúrgico y sangrado mínimo. Antes de una LeFort es obligatorio descartar neoplasia endometrial y cervical mediante ultrasonido/biopsia y tamizaje, pues la cavidad uterina queda difícilmente accesible. Conviene acompañar casi siempre la colpocleisis con perineorrafia y elevación distal para cerrar el hiato genital amplio y sostener la pared posterior.",
                        ],
                    },
                    {
                        "titulo": "Incontinencia urinaria oculta, seguimiento y consejería perioperatoria",
                        "rotulos": [
                            "Fisiopatología del acodamiento uretral",
                            "Prueba de esfuerzo con prolapso reducido",
                            "Decisión de cirugía concomitante",
                            "Complicaciones y rehabilitación posquirúrgica",
                        ],
                        "puntos": [
                            "Los prolapsos avanzados de compartimento anterior o apical pueden acodar mecánicamente la uretra y enmascarar una insuficiencia suburetral subyacente. Al corregir quirúrgicamente el prolapso y enderezar el eje uretral, hasta la mitad de las pacientes previamente «continentes» puede desarrollar incontinencia urinaria de esfuerzo posoperatoria de novo o desenmascarada si no se investigó antes de entrar a quirófano.",
                            "Por ello toda paciente candidata a cirugía por prolapso estadio II–IV debe someterse a una prueba de esfuerzo reduciendo el prolapso con un pesario o una valva de espéculo sin comprimir directamente la uretra. Este hallazgo orienta con objetividad la consejería preoperatoria sobre el riesgo individual de fuga posquirúrgica.",
                            "Cuando la prueba con reducción resulta positiva existe opción de realizar un procedimiento antiincontinencia concomitante (por ejemplo, cabestrillo mediouretral durante reparación vaginal o evaluación individualizada en sacrocolpopexia), reduciendo sustancialmente el riesgo de fuga pero elevando discretamente el riesgo de retención urinaria transitoria o urgencia. Otra alternativa válida consensuada es la estrategia en dos tiempos si la paciente prefiere evitar malla adicional.",
                            "En el posoperatorio conviene medir residuo posmiccional antes del egreso para descartar retención aguda, manejar estreñimiento con ablandadores, restringir carga intensa de peso temporalmente y vigilar signos de sangrado, infección, erosión de malla o dolor glúteo (posible irritación pudenda tras fijación sacroespinosa). La consejería realista subraya que la cirugía busca aliviar síntomas y no garantiza prevención absoluta de recurrencia futura.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 69 años con prolapso anterior estadio III niega fugas urinarias, pero tras reducir el cistocele con una valva suave presenta fuga inmediata al toser. ¿Cómo debes orientarla antes de la cirugía?",
                            "respuesta": "Explicar que tiene incontinencia urinaria de esfuerzo oculta desenmascarada al enderezar la uretra. Se discuten las dos opciones basadas en evidencia: cirugía antiincontinencia concomitante (menor fuga posoperatoria, ligero aumento de retención transitoria) o manejo en dos tiempos según preferencias.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de estadios POP-Q y opciones de manejo",
                    "columnas": ["Estadio POP-Q", "Punto más distal en Valsalva", "Estrategia preferida si sintomático"],
                    "filas": [
                        ["Estadio 0", "Todos −3 cm; C/D entre −tvl y −(tvl−2)", "No requiere intervención"],
                        ["Estadio I", "< −1 cm (proximal al himen)", "Observación, hábitos y Kegel"],
                        ["Estadio II", "−1 cm a +1 cm inclusive", "Kegel, pesario de anillo o cirugía según molestia"],
                        ["Estadio III", "> +1 cm pero < +(tvl − 2) cm", "Pesario o cirugía apical + compartimento"],
                        ["Estadio IV", ">= +(tvl − 2) cm (eversión total)", "Pesario ocupación, sacrocolpopexia o colpocleisis"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar cirugía en un prolapso estadio I–II completamente asintomático descubierto como hallazgo incidental de rutina.",
                    "Ejecutar colpocleisis de LeFort sin descartar previamente patología endometrial ni cervical en paciente con útero conservado.",
                    "Omitir la prueba de esfuerzo con reducción del prolapso avanzado antes de una reparación quirúrgica apical o anterior.",
                    "Mantener un pesario colocado durante años sin revisión periódica por riesgo de ulceración severa, incrustación o fístula.",
                    "Medir la longitud vaginal total (tvl) durante Valsalva o anotar punto D en una paciente con histerectomía total previa.",
                ],
                "perlas": [
                    "En POP-Q todo valor proximal al himen es negativo, en el himen es 0 y distal es positivo; solo tvl se mide en reposo tras reducir.",
                    "Un prolapso estadio IV exige que el punto más distal sea >= +(tvl − 2) cm; con tvl 8 cm el corte de eversión completa es +6 cm.",
                    "Solo se trata el prolapso sintomático o con complicaciones como úlcera refractaria, retención urinaria o hidronefrosis.",
                    "Los pesarios de soporte (anillo) sirven en estadios II–III con buen periné; los de ocupación (Gellhorn, dona) en estadios III–IV o hiato amplio.",
                    "La sacrocolpopexia ofrece máxima durabilidad apical en reconstrucción; la colpocleisis supera 90 % de éxito si no se desea coito vaginal.",
                    "La prueba de tos con reducción desenmascara incontinencia oculta antes de operar y permite decidir entre cirugía concomitante o en dos tiempos.",
                ],
            },
            "guion": {
                "entrada": "Pasamos al prolapso de órganos pélvicos y su lenguaje internacional: el sistema POP-Q. Hoy vas a dominar los nueve puntos en centímetros, la regla exacta de estadios cero a cuatro y cómo elegir con criterio entre pesario, reconstrucción o colpocleisis.",
                "puentes": [
                    "Revisemos primero qué causa el prolapso, sus síntomas clave y la regla de oro de tratar únicamente prolapsos sintomáticos.",
                    "Apliquemos paso a paso la cuadrícula de tres por tres del POP-Q midiendo cada punto con exactitud respecto al himen.",
                    "Calculemos los estadios cero a cuatro incluyendo la regla de los dos centímetros de la longitud vaginal total.",
                    "Exploremos las opciones conservadoras: vigilancia, rehabilitación y cómo elegir entre pesarios de soporte y de ocupación de espacio.",
                    "Comparemos la cirugía reconstructiva nativa, la sacrocolpopexia abdominal y la colpocleisis obliterativa.",
                    "Cerremos evaluando la incontinencia urinaria oculta mediante prueba de reducción y la consejería posoperatoria.",
                ],
                "cierre": "Una medición POP-Q precisa, sumada a una prueba de reducción y una charla honesta sobre objetivos sexuales y síntomas, garantiza el tratamiento correcto para cada mujer.",
            },
            "tarjetas": [
                card("¿Qué punto anatómico define el cero en el sistema POP-Q y qué signo reciben los puntos proximales y distales?", "El plano del himen es el punto cero; las estructuras proximales (dentro de la vagina) son negativas y las distales (que protruyen fuera del himen) son positivas."),
                card("¿Cuál es el único parámetro de los nueve del sistema POP-Q que debe medirse en reposo y tras reducir completamente el prolapso?", "La longitud vaginal total (tvl). Los puntos internos Aa, Ba, C, D, Ap y Bp se determinan siempre en esfuerzo máximo de Valsalva."),
                card("En una paciente con histerectomía total previa, ¿qué punto de la cuadrícula POP-Q debe omitirse y qué representa el punto C?", "Se omite el punto D (fondo de saco posterior respecto al cérvix) y el punto C representa el borde más distal de la cúpula vaginal."),
                card("¿Qué rangos de medición definen a los puntos Aa y Ap dentro del sistema POP-Q?", "Son puntos fijos ubicados a 3 cm proximales al meato uretral (Aa) y al himen posterior (Ap), cuyo valor varía exclusivamente entre −3 cm y +3 cm."),
                card("Si una paciente tiene tvl de 9 cm y su punto más distal en Valsalva es Ba = +5 cm, ¿qué estadio POP-Q corresponde?", "Estadio III. El umbral para estadio IV es +(tvl − 2) cm, es decir +7 cm; como +5 cm es >+1 cm pero <+7 cm, se clasifica como estadio III."),
                card("¿Qué parámetro define al prolapso de órganos pélvicos en estadio II según POP-Q?", "Cuando el punto más distal de cualquier compartimento se sitúa entre −1 cm y +1 cm inclusive respecto al plano del himen durante Valsalva."),
                card("¿Qué complicación grave puede presentarse en un prolapso estadio III–IV no tratado que justifica intervenir incluso con síntomas vaginales moderados?", "Retención urinaria recurrente, ulceración mucosa refractaria o hidronefrosis bilateral por acodamiento de los uréteres distales."),
                card("¿Qué diferencia práctica separa un pesario de soporte (anillo) de un pesario de ocupación de espacio (Gellhorn, dona)?", "El anillo apoya sobre el periné en estadios II–III y puede permitir coito vaginal; el Gellhorn o la dona llenan la cavidad en estadios III–IV o hiato amplio cuando el anillo se expulsa."),
                card("¿Qué precaución indispensable debe cumplirse con un pesario colocado en una mujer posmenopáusica para evitar ulceración o fístula?", "Añadir estrógenos vaginales locales cuando corresponda y realizar revisiones periódicas cada 3–6 meses (o autolimpieza supervisada) para inspeccionar la mucosa."),
                card("¿Qué requisito preoperatorio es obligatorio antes de realizar una colpocleisis parcial de LeFort en una paciente con útero?", "Descartar neoplasia endometrial y cervical mediante evaluación endometrial y tamizaje cervical, además de confirmar ausencia absoluta de deseo de coito vaginal futuro."),
                card("¿Por qué la cistoscopía intraoperatoria es especialmente relevante tras una suspensión apical a ligamentos uterosacros?", "Por la estrecha vecindad del uréter pélvico con el ligamento uterosacro; permite verificar chorros ureterales bilaterales y liberar de inmediato una sutura obstructiva."),
                card("¿Cómo se detecta la incontinencia urinaria de esfuerzo oculta antes de reparar un prolapso avanzado y por qué ocurre?", "Realizando prueba de esfuerzo con el prolapso reducido (pesario o valva sin comprimir la uretra); ocurre porque el prolapso acoda mecánicamente la uretra y enmascara la falla suburetral."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 62 años asintomática acude a citología de rutina y en la exploración encuentras Aa = −1 cm, Ba = −1 cm, C = −5 cm, Ap = −3 cm, Bp = −3 cm y tvl = 8 cm. No refiere bulto, síntomas urinarios ni defecatorios. ¿Qué conducta corresponde?",
                    [
                        ("Programar sacrocolpopexia laparoscópica preventiva antes de que progrese", False, "No se recomienda cirugía profiláctica en prolapso asintomático leve o estadio II alto."),
                        ("Tranquilizar a la paciente, dar consejería sobre hábitos saludables y observación sin cirugía ni pesario", True, "Exacto: ACOG/AUGS recomienda no intervenir prolapsos asintomáticos sin complicaciones orgánicas."),
                        ("Colocar pesario Gellhorn de forma indefinida sin revisiones", False, "Un Gellhorn es para eversión avanzada sintomática y jamás debe dejarse sin seguimiento."),
                        ("Indicar colpocleisis total porque tiene más de 60 años", False, "Conducta totalmente injustificada ante ausencia de síntomas y sin conocer deseos sexuales."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente con útero presenta en POP-Q: Aa = +2, Ba = +4, C = +3, gh = 5, pb = 2, tvl = 8, Ap = −1, Bp = −1, D = −2. ¿Cuál es su estadio POP-Q exacto?",
                    [
                        ("Estadio II porque Ap y Bp están en −1 cm", False, "El estadio global se define por el punto más distal (+4 cm), no por el menos afectado."),
                        ("Estadio III porque el punto más distal (+4 cm) es mayor de +1 cm pero menor de +(tvl − 2) = +6 cm", True, "Correcto: con tvl de 8 cm, el corte de estadio IV es +6 cm; Ba en +4 cm corresponde a estadio III."),
                        ("Estadio IV porque el cérvix ya salió fuera del himen", False, "Que el cérvix salga fuera del himen no basta; debe alcanzarse al menos +(tvl − 2) cm."),
                        ("Estadio I porque D permanece negativo en −2 cm", False, "El punto guía es Ba (+4 cm), claramente distal al himen."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes valores registrados en una hoja POP-Q representa un error imposible de medición?",
                    [
                        ("tvl = 9 cm medido en reposo tras reducir el prolapso", False, "Es una medición normal y técnicamente correcta."),
                        ("C = −6 cm en una paciente sin prolapso apical", False, "Es un valor apical normal dentro de la longitud vaginal total."),
                        ("Aa = +5 cm en un cistocele estadio III", True, "Correcto: Aa es un punto fijo ubicado a 3 cm proximales al meato uretral, por lo que su rango máximo imposible de rebasar es −3 a +3 cm."),
                        ("gh = 4.5 cm medido en Valsalva", False, "Es un valor totalmente posible en un hiato genital ensanchado."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 81 años con cardiopatía grave y sin deseo futuro de relaciones vaginales solicita solución definitiva a un prolapso estadio IV sintomático tras rechazar pesarios. ¿Qué procedimiento ofrece mayor tasa de éxito con menor morbilidad?",
                    [
                        ("Colpocleisis (obliterativa) tras evaluación endometrial/cervical si conserva útero", True, "Exacto: supera el 90 % de éxito anatómico con menor tiempo anestésico, menos sangrado y recuperación rápida en pacientes no candidatas a reconstrucción."),
                        ("Sacrocolpopexia abierta abdominal prolongada con anestesia general", False, "Añade mayor morbilidad cardiopulmonar y tiempo quirúrgico frente a la alternativa obliterativa cuando no desea coito."),
                        ("Colporrafia anterior aislada con malla transvaginal de polipropileno", False, "Las mallas transvaginales acarrean riesgo elevado de erosión y dolor y no reparan adecuadamente el ápice."),
                        ("Únicamente ejercicios de Kegel esperando reversión anatómica completa", False, "Los ejercicios no revierten un prolapso estadio IV completo."),
                    ],
                ),
                preg(
                    5,
                    "¿Por qué se realiza la prueba de esfuerzo reduciendo el prolapso con pesario o valva antes de operar un cistocele estadio III?",
                    [
                        ("Para medir la longitud exacta del músculo obturador interno", False, "No tiene relación con la longitud del obturador."),
                        ("Para desenmascarar incontinencia urinaria de esfuerzo oculta antes de corregir el acodamiento uretral", True, "Correcto: al reducir el prolapso se endereza la uretra y se revela si requiere consejería o procedimiento antiincontinencia concomitante."),
                        ("Para confirmar que no existe embarazo en una mujer de 65 años", False, "La prueba de esfuerzo evalúa continencia, no embarazo."),
                        ("Para calcular la presión del detrusor máxima sin catéteres", False, "La presión del detrusor solo se mide mediante cistometría multicanal."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer de 57 años sexualmente activa con prolapso apical estadio III (tvl 9 cm) y cistocele busca la reparación reconstructiva con mayor durabilidad anatómica apical y está apta para laparoscopía. ¿Cuál es el estándar de referencia más reconocido?",
                    [
                        ("Sacrocolpopexia laparoscópica o robótica con malla sintética en Y", True, "Exacto: la sacrocolpopexia aporta las mayores tasas de durabilidad apical en prolapso avanzado o recidivante en mujeres candidatas a cirugía abdominal mínimamente invasiva."),
                        ("Colpocleisis parcial de LeFort manteniendo actividad coital penetrante", False, "La colpocleisis cierra el canal vaginal y es incompatible con coito vaginal futuro."),
                        ("Colporrafia posterior aislada sin suspensión de la cúpula", False, "No corrige ni el ápice ni el compartimento anterior."),
                        ("Histerectomía vaginal simple sin fijación adicional de ligamentos", False, "Retirar el útero sin suspender el ápice eleva fuertemente el riesgo de prolapso de cúpula futuro."),
                    ],
                ),
                preg(
                    7,
                    "¿Qué diferencia funcional caracteriza a un pesario de anillo frente a uno de Gellhorn en el manejo conservador del prolapso?",
                    [
                        ("El anillo está contraindicado en mujeres con vida sexual activa", False, "Al contrario, muchos anillos permiten actividad sexual o retiro fácil por la paciente."),
                        ("El anillo es de soporte (estadios II–III, periné funcional) y el Gellhorn es de ocupación de espacio (estadios III–IV o hiato amplio)", True, "Correcto: elegir la familia correcta evita expulsiones repetidas y mejora la adherencia."),
                        ("El Gellhorn se absorbe solo en seis meses sin requerir controles", False, "Es de silicona no absorbible y requiere seguimiento estrecho para evitar ulceraciones."),
                        ("El anillo cura definitivamente el prolapso en cuatro semanas", False, "El pesario contiene mecánicamente el prolapso mientras está colocado, pero no lo cura definitivamente."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente portadora de pesario desde hace tres años sin acudir a consulta refiere sangrado escaso y flujo fétido. Al retirar el pesario encuentras una úlcera superficial limpia de 1 cm sin datos de malignidad. ¿Qué conducta inicial corresponde?",
                    [
                        ("Reinsertar de inmediato un pesario más grande para tapar la úlcera", False, "Aumentaría la isquemia y el riesgo de infección o fístula."),
                        ("Dejar el pesario fuera temporalmente, indicar estrógeno vaginal local y reevaluar en 2–4 semanas hasta cicatrización completa (descartando neoplasia si persiste)", True, "Exacto: el reposo mucosal y el estrógeno local permiten epitelización segura antes de reanudar o cambiar tratamiento."),
                        ("Realizar histerectomía abdominal de urgencia", False, "Intervención excesiva ante una úlcera benigna por fricción del dispositivo."),
                        ("Aplicar cauterización profunda extensa sobre la uretra", False, "Totalmente contraindicado por riesgo de lesión uretral o fístula."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Estadificación POP-Q y decisión terapéutica integral",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 64 años con bulto vaginal sintomático al caminar y vaciado vesical incompleto que requiere empujar la pared anterior con el dedo. POP-Q en Valsalva: Aa +2, Ba +4, C +3, gh 5, pb 2.5, Ap −1, Bp −1, D −2; tvl en reposo 8 cm. ¿Qué estadio POP-Q asignas?",
                        "opciones": [
                            {"t": "Estadio II porque el punto posterior Ap es −1 cm", "ok": False, "ir": "n1", "fb": "El estadio global lo define siempre el compartimento más descendido (+4 cm), no el posterior."},
                            {"t": "Estadio IV porque Ba es positivo y sale del himen", "ok": False, "ir": "n1", "fb": "Con tvl de 8 cm, el umbral de estadio IV es +(8 − 2) = +6 cm; +4 cm aún no alcanza eversión completa."},
                            {"t": "Estadio III porque Ba = +4 cm supera +1 cm pero permanece por debajo de +6 cm (tvl − 2)", "ok": True, "ir": "n2", "fb": "Exacto: aplicaste correctamente la regla de los dos centímetros sobre tvl."},
                        ],
                    },
                    "n2": {
                        "texto": "Antes de decidir tratamiento, ¿qué maniobra clínica es indispensable en esta paciente que niega fuga de orina actualmente pero tiene cistocele estadio III?",
                        "opciones": [
                            {"t": "Realizar prueba de esfuerzo reduciendo el prolapso (pesario o valva) y medir residuo posmiccional", "ok": True, "ir": "n3", "fb": "Excelente: descartas retención significativa y desenmascaras incontinencia oculta por acodamiento uretral."},
                            {"t": "Solicitar resonancia magnética cerebral de rutina", "ok": False, "ir": "n2", "fb": "Sin datos neurológicos centrales no tiene indicación."},
                            {"t": "Omitir cualquier evaluación urinaria porque la paciente niega fugas", "ok": False, "ir": "n2", "fb": "Hasta la mitad de las pacientes con prolapso avanzado presenta incontinencia oculta al enderezar la uretra."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente es sexualmente activa, tiene buen estado funcional y desea opción definitiva tras probar un pesario que le resulta incómodo. La prueba con reducción fue positiva. ¿Qué plan de consejería es correcto?",
                        "opciones": [
                            {"t": "Ofrecer únicamente colpocleisis de LeFort garantizando que podrá mantener coito vaginal", "ok": False, "ir": "n3", "fb": "La colpocleisis cierra el canal vaginal e impide el coito vaginal."},
                            {"t": "Discutir cirugía reconstructiva con suspensión apical (sacrocolpopexia o nativa vaginal apical) y decidir de forma compartida procedimiento antiincontinencia concomitante o en dos tiempos", "ok": True, "ir": "fin", "fb": "Abordaje integral ejemplar: respetas deseo coital, restauras nivel I y asesoras honestamente la IUE oculta."},
                            {"t": "Realizar colporrafia anterior aislada sin mencionar ni corregir el ápice ni la prueba de reducción", "ok": False, "ir": "n3", "fb": "Omite el nivel I y deja a la paciente con alto riesgo de recidiva y fuga posoperatoria inesperada."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de POP-Q: registro de los 9 puntos, cálculo exacto de estadios 0–IV, selección de pesarios, cirugía reconstructiva vs obliterativa y manejo de incontinencia oculta.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG/AUGS Practice Bulletin No. 214 — Pelvic Organ Prolapse", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31651832/"},
                {"nombre": "Bump RC et al. — Standardization of terminology of female pelvic organ prolapse (POP-Q)", "anio": 1996, "url": "https://pubmed.ncbi.nlm.nih.gov/8694033/"},
                {"nombre": "NICE Guideline NG123 — Urinary incontinence and pelvic organ prolapse in women", "anio": 2019, "url": "https://www.nice.org.uk/guidance/ng123"},
                {"nombre": "Haylen BT et al. — IUGA/ICS Joint Report on Terminology for Female Pelvic Floor Dysfunction", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/19941254/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b6-urodinamia-cistoscopia",
            "numero": 4,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Principios de urodinamia y cistoscopía diagnóstica",
            "subtitulo": "Indicaciones basadas en evidencia de urodinamia multicanal, uroflujometría libre y residuo posmiccional, cistometría (Pdet = Pves − Pabd), estudio presión-flujo, cistoscopía sistemática con lentes 30°/70° y detección de lesiones vesicales y ureterales",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Uroflujometría libre, curva cistométrica con Pves, Pabd y Pdet, estudio presión-flujo y cistoscopía diagnóstica con valoración de meatos ureterales en cirugía uroginecológica",
            "preguntaInicial": "Una mujer de 59 años con antecedente de cabestrillo mediouretral hace cuatro años regresa por fuga persistente, chorro débil y sensación de vaciado incompleto; además, mañana asistirás a una suspensión apical a ligamentos uterosacros: ¿por qué esta paciente sí amerita urodinamia multicanal antes de reintervenir y cómo verificas mediante cistoscopía que ambos uréteres y la vejiga estén intactos al final de una cirugía pélvica?",
            "resumen": {
                "intro": "La urodinamia multicanal y la cistoscopía diagnóstica son los dos pilares instrumentales fundamentales en uroginecología. Sin embargo, ninguna de las dos se indica de forma indiscriminada: la urodinamia aporta máximo valor cuando cambia el diagnóstico fisiopatológico o la estrategia quirúrgica en casos complejos, mientras que la cistoscopía ofrece inspección directa irreemplazable ante hematuria, sospecha de lesión iatrogénica o verificación intraoperatoria de suturas cercanas a vejiga y uréteres. Comprender sus principios físicos evita errores de interpretación y lesiones inadvertidas.",
                "secciones": [
                    {
                        "titulo": "Indicaciones de urodinamia multicanal: IUE no complicada frente a complicada",
                        "rotulos": [
                            "Evidencia del estudio VALUE",
                            "Indicaciones reales de urodinamia",
                            "Requisito previo: excluir infección",
                            "Qué no estudia la urodinamia",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b6-svg-urodinamia-cistoscopia",
                            "Síntesis operativa de las indicaciones de urodinamia, cálculo de Pdet, estudio presión-flujo e inspección cistoscópica vesicoureteral.",
                        ),
                        "puntos": [
                            "El objetivo del estudio urodinámico es reproducir los síntomas urinarios referidos por la paciente bajo monitoreo controlado de presiones y flujo. No obstante, ensayos multicéntricos como el estudio VALUE —incorporado en ACOG CO 603— demostraron que en mujeres con incontinencia urinaria de esfuerzo no complicada la urodinamia preoperatoria no mejora las tasas de éxito quirúrgico frente a la evaluación completa de consultorio.",
                            "Las indicaciones válidas de urodinamia multicanal incluyen incontinencia complicada o recidivante tras cirugía antiincontinencia previa, incontinencia mixta severa con duda sobre el componente predominante, sospecha de vejiga neurogénica o disinergia detrusor-esfínter, prolapso avanzado con sospecha de obstrucción o vaciado incompleto crónico y síntomas refractarios de vejiga hiperactiva antes de procedimientos invasivos.",
                            "Antes de colocar cualquier catéter transuretral o rectal es obligatorio realizar examen general de orina o tira reactiva y urocultivo cuando corresponda para descartar infección urinaria activa. Instrumentar una vejiga infectada conlleva riesgo real de pielonefritis y bacteriemia, además de provocar falsas contracciones del detrusor que invalida todo el trazado fisiológico.",
                            "También conviene tener claros los límites del estudio: la urodinamia mide función hidrodinámica, pero nunca sustituye a la cistoscopía ni a la imagen cuando el motivo es hematuria micro o macroscópica, sospecha de tumor vesical, cuerpo extraño, erosión de malla o fístula urogenital. Tampoco reemplaza una historia clínica detallada ni el diario miccional.",
                        ],
                    },
                    {
                        "titulo": "Uroflujometría libre y medición de residuo posmiccional",
                        "rotulos": [
                            "Condiciones de validez técnica",
                            "Morfología de la curva normal",
                            "Patrones obstructivo, intermitente y esfuerzo",
                            "Integración con residuo posmiccional",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Correlación clínica entre el patrón gráfico de uroflujometría, el volumen vaciado y el residuo posmiccional para orientar sospecha de obstrucción o hipoactividad.",
                        ),
                        "puntos": [
                            "La uroflujometría libre es una prueba no invasiva de tamizaje donde la paciente orina en privado sobre un flujómetro calibrado. Conforme a las Buenas Prácticas Urodinámicas de la ICS, una curva confiable exige idealmente un volumen vaciado igual o superior a 150 mililitros; volúmenes menores subestiman artificialmente la velocidad de flujo e impiden interpretar la morfología.",
                            "El trazado normal en la mujer dibuja una curva continua y simétrica en forma de campana, con flujo máximo (Qmax) habitualmente mayor a 15 mililitros por segundo cuando el volumen es adecuado, tiempo de flujo breve y descenso limpio hasta la línea base. La ausencia de pausas sugiere relajación uretral coordinada y buena contractilidad vesical.",
                            "Una meseta prolongada y aplanada con flujo máximo bajo orienta hacia obstrucción infravesical anatómica (por ejemplo, cabestrillo demasiado tenso, estenosis uretral o acodamiento por prolapso). En cambio, una curva serrada, intermitente o fraccionada (en «staccato») sugiere vaciado con pujo abdominal intermitente o falta de relajación del piso pélvico y esfínter durante la micción.",
                            "La uroflujometría debe interpretarse siempre junto con la medición inmediata del residuo posmiccional (por ultrasonido o cateterismo). Un flujo normal con residuo mínimo excluye en general vaciado defectuoso significativo; en contraste, un flujo bajo con residuo elevado obliga a avanzar hacia estudio presión-flujo para distinguir obstrucción real de hipoactividad contráctil del detrusor.",
                        ],
                    },
                    {
                        "titulo": "Cistometría de llenado: Pves, Pabd, Pdet y parámetros críticos",
                        "rotulos": [
                            "Cálculo sustractivo Pdet = Pves − Pabd",
                            "Calibración cero y prueba de tos",
                            "Sensibilidad, capacidad y acomodación",
                            "Hiperactividad del detrusor y VLPP",
                        ],
                        "puntos": [
                            "La cistometría de llenado evalúa la fase de almacenamiento colocando un catéter vesical fino de doble luz (para infundir solución salina tibia y registrar la presión intravesical Pves) y un catéter rectal o vaginal (para estimar la presión abdominal Pabd). El equipo sustrae en tiempo real la presión abdominal para obtener la presión verdadera generada por el músculo vesical: Pdet es igual a Pves menos Pabd.",
                            "Siguiendo estándares ICS, los transductores deben ponerse en cero a presión atmosférica y nivelarse en el borde superior de la sínfisis del pubis. Al inicio y cada 50 a 100 mililitros se realiza una prueba de tos: la deflexión debe ser similar en Pves y Pabd, logrando un cambio mínimo en Pdet; una deflexión asimétrica indica burbujas, acodamiento o catéter desplazado y exige corrección inmediata.",
                            "Durante el llenado se registran hitos sensitivos (primer deseo miccional, deseo normal y deseo intenso), capacidad cistométrica máxima (habitualmente 350 a 550 mililitros) y acomodación vesical (cambio de volumen dividido entre cambio de Pdet). Una acomodación normal supera 20 a 30 mililitros por centímetro de agua; valores persistentemente bajos alertan hacia vejiga rígida o neuropática con riesgo de daño renal superior.",
                            "Para el examen se prefiere realizar el estudio en posición sentada si la paciente refiere síntomas en bipedestación o en decúbito si reproduce mejor su queja habitual. La velocidad de infusión suele mantenerse entre treinta y cincuenta mililitros por minuto en vejigas estables, disminuyéndola en sospecha de neuropatía severa o hipersensibilidad vesical para evitar provocación artificial del reflejo miccional. La aparición de contracciones involuntarias de Pdet durante el llenado, con o sin fuga, define hiperactividad del detrusor. Para caracterizar la IUE se mide la presión abdominal de fuga en Valsalva (VLPP): valores menores de 60 centímetros de agua sugieren deficiencia esfinteriana intrínseca, mayores de 90 favorecen hipermovilidad uretral y entre 60 y 90 constituyen una zona intermedia que requiere correlación clínica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una cistometría observas que al toser Pves sube +60 cmH2O, Pabd sube apenas +10 cmH2O y Pdet marca falsamente +50 cmH2O. ¿Qué debes corregir antes de diagnosticar hiperactividad del detrusor?",
                            "respuesta": "Se trata de un artefacto de transmisión por catéter abdominal desplazado, acodado o con aire. Verifica posición, purga la línea abdominal y repite la prueba de tos hasta lograr transmisión simétrica antes de interpretar cualquier elevación de Pdet.",
                        },
                    },
                    {
                        "titulo": "Estudio presión-flujo, perfil uretral y control de artefactos",
                        "rotulos": [
                            "Diferenciación obstrucción vs hipoactividad",
                            "Criterios orientadores en la mujer",
                            "Papel limitado del perfil uretral",
                            "Artefactos técnicos más frecuentes",
                        ],
                        "puntos": [
                            "Al autorizar la micción al final del llenado comienza el estudio presión-flujo, única fase capaz de relacionar simultáneamente la fuerza contráctil del detrusor (Pdet) con el rendimiento de salida (Qmax). A diferencia del varón prostático, la mujer suele vaciar con presiones del detrusor relativamente bajas porque la resistencia uretral femenina es menor.",
                            "La interpretación fisiológica separa dos grandes escenarios ante flujo disminuido: una Pdet elevada acompañada de Qmax bajo apunta a obstrucción infravesical (como cabestrillo obstructivo, fibrosis posquirúrgica o prolapso compresivo), mientras que una Pdet baja o casi nula con Qmax bajo sugiere detrusor hipoactivo o acontractil, en el que un procedimiento desobstructivo no restauraría el vaciado.",
                            "La perfilometría de presión uretral mide la presión máxima de cierre uretral (MUCP) al retirar lentamente un sensor por la uretra. Aunque valores inferiores a 20 centímetros de agua se han relacionado históricamente con deficiencia esfinteriana intrínseca, su variabilidad técnica y escaso poder predictivo independiente limitan su uso frente a VLPP y la clínica. En conjunto, ninguna cifra urodinámica aislada decide una operación sin correlacionar síntomas y exploración.",
                            "El intérprete experimentado siempre revisa si la paciente orinó con pujo abdominal puro, si existió relajación rectal súbita que simula una falsa subida de Pdet, si la presencia del catéter causó inhibición psicológica o si el trazado no reprodujo los síntomas reales en casa. Sin reproducir el síntoma guía, un hallazgo aislado debe interpretarse con máxima cautela. También se registra el volumen residual posmiccional inmediato tras retirar los sensores para confirmar la concordancia con la uroflujometría inicial.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente operada de cabestrillo hace seis meses vacía solo 90 mL con flujo muy lento; el estudio presión-flujo muestra Qmax de 6 mL/s y Pdet plana de 4 cmH2O con catéteres bien calibrados. ¿Qué conducta evita un error quirúrgico?",
                            "respuesta": "Reconocer un patrón sugestivo de hipoactividad o acontractilidad del detrusor y no de obstrucción mecánica clásica (la cual cursaría con Pdet alta). Liberar un cabestrillo sin comprobar obstrucción puede provocar fuga recurrente sin resolver necesariamente el vaciado; requiere correlación clínica y eventual cateterismo intermitente o valoración subespecializada.",
                        },
                    },
                    {
                        "titulo": "Principios de cistoscopía diagnóstica e inspección vesicoureteral",
                        "rotulos": [
                            "Indicaciones ginecológicas y uroginecológicas",
                            "Elección de lentes 30° frente a 70°",
                            "Barrido sistemático vesical y uretral",
                            "Limitaciones y cuidados posprocedimiento",
                        ],
                        "puntos": [
                            "En ginecología y uroginecología la cistoscopía se indica para investigar hematuria macroscópica o microscópica de riesgo, infecciones recurrentes atípicas, sospecha de fístula, cálculo, cuerpo extraño o erosión de malla/sutura, y de forma intraoperatoria en cirugías con riesgo vesicoureteral como suspensión a ligamentos uterosacros, cabestrillo retropúbico o histerectomía compleja.",
                            "El cistoscopio rígido emplea típicamente ópticas anguladas de 30 y 70 grados bajo distensión vesical suave con solución salina isotónica (aproximadamente 200 a 300 mililitros para aplanar pliegues sin sobredistender). La lente de 70 grados ofrece la mejor visión panorámica en ángulo casi perpendicular para inspeccionar el cuello vesical, el techo, el trígono y ambos orificios ureterales tras deformación quirúrgica pélvica.",
                            "El examen sigue siempre un recorrido horario reproducible: identificar la burbuja de aire en la cúpula (referencia de las doce en punto), revisar paredes laterales, anterior y posterior en busca de eritema, tumores, úlceras o suturas; ubicar la barra interureteral y observar el chorro de orina en ambos meatos ureterales; finalmente inspeccionar cuello vesical y mucosa uretral al retirar lentamente.",
                            "Es fundamental confirmar consentimiento, técnica estéril y ausencia de infección activa antes del procedimiento. Tras la cistoscopía se advierte sobre disuria o hematuria leve autolimitada durante 24 a 48 horas y se detallan alarmas obligatorias como fiebre, retención urinaria aguda, dolor lumbar intenso o coágulos. En pacientes de consultorio, el uso de gel anestésico intrauretral de lidocaína y distensión gradual minimizan la molestia y permiten completar la exploración en pocos minutos con excelente tolerancia. En los reportes quirúrgicos deben quedar documentados la lente utilizada, la integridad de las paredes vesicales y la salida de orina en ambos meatos ureterales.",
                        ],
                    },
                    {
                        "titulo": "Detección intraoperatoria de lesiones vesicales y ureterales en GyO",
                        "rotulos": [
                            "Sitios clásicos de lesión en pelvis femenina",
                            "Colorantes para valorar permeabilidad ureteral",
                            "Actuación inmediata ante sutura o ausencia de chorro",
                            "Límite crítico: lesión térmica tardía",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Vigilancia perioperatoria estructurada que enlaza la comprobación cistoscópica intraoperatoria con el seguimiento de signos tardíos de lesión ureteral o vesical.",
                        ),
                        "puntos": [
                            "La vejiga y los uréteres corren mayor riesgo en histerectomía difícil por endometriosis o adherencias de cesárea previa, ligadura de arterias uterinas, suspensión alta a ligamentos uterosacros y paso de agujas de cabestrillo retropúbico. Realizar cistoscopía universal en procedimientos uroginecológicos de alto riesgo eleva drásticamente la detección intraoperatoria respecto a la inspección visual sola.",
                            "Para facilitar la visualización rápida de los chorros ureterales puede utilizarse fenazopiridina oral previa (coloración anaranjada), fluoresceína sódica intravenosa en dosis baja o azul de metileno/dextrosa como medio de distensión (considerando menor disponibilidad histórica del índigo carmín). Observar salida simétrica y enérgica de ambos meatos respalda permeabilidad inmediata.",
                            "Si se identifica una sutura atravesando la vejiga o una aguja de cabestrillo perforando la pared lateral, se retira y reposiciona de inmediato dejando drenaje vesical adecuado según tamaño de lesión. Si falta chorro ureteral en un lado tras suspensión uterosacra, se suelta de inmediato la sutura ipsilateral y se repite cistoscopía; si persiste ausencia, se intenta cateterismo ureteral y se convoca a urología.",
                            "Una limitación crítica que todo residente debe recordar es que una cistoscopía intraoperatoria normal con chorro bilateral no descarta por completo una lesión térmica por energía bipolar/monopolar ni una obstrucción parcial tardía por edema. Cualquier fiebre, íleo prolongado, dolor costovertebral, fuga acuosa vaginal o elevación de creatinina en el posoperatorio exige estudio de imagen inmediato.",
                        ],
                        "ejercicio": {
                            "pregunta": "Al finalizar una suspensión vaginal a ligamentos uterosacros observas con lente de 70° un chorro ureteral vigoroso derecho pero ausencia total de salida en el lado izquierdo tras cinco minutos y fluoresceína IV. ¿Cuál es el paso inmediato?",
                            "respuesta": "Retirar o soltar de inmediato las suturas de suspensión uterosacra izquierdas y repetir la cistoscopía para confirmar recuperación del chorro. Si aún no aparece, no cerrar ni dar por terminada la cirugía: evaluar paso de guía ureteral y solicitar valoración urológica intraoperatoria.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Claves de interpretación en urodinamia y cistoscopía diagnóstica",
                    "columnas": ["Estudio / Hallazgo", "Valor o patrón típico", "Interpretación clínica"],
                    "filas": [
                        ["Uroflujometría normal (mujer)", "Campana, Qmax >15 mL/s (V >=150 mL)", "Vaciado coordinado probable"],
                        ["Pdet (cistometría)", "Pdet = Pves − Pabd", "Presión real del músculo detrusor"],
                        ["VLPP <60 cmH2O", "Fuga con esfuerzo abdominal bajo", "Sugiere deficiencia esfinteriana intrínseca"],
                        ["Presión-flujo obstructivo", "Pdet alta + Qmax bajo", "Obstrucción infravesical (p. ej. cabestrillo tenso)"],
                        ["Presión-flujo hipoactivo", "Pdet baja + Qmax bajo", "Hipoactividad o acontractilidad del detrusor"],
                        ["Cistoscopía lente 70°", "Visión angular perpendicular", "Ideal para trígono, techo y meatos en pelvis"],
                    ],
                },
                "banderas_rojas": [
                    "Ejecutar urodinamia multicanal sin descartar infección urinaria activa por riesgo de urosepsis y trazados falsamente hiperactivos.",
                    "Diagnosticar hiperactividad del detrusor cuando la prueba de tos muestra asimetría entre Pves y Pabd por catéter rectal desplazado.",
                    "Usar urodinamia para «estudiar» hematuria macroscópica o microscópica persistente omitiendo cistoscopía e imagen urológica.",
                    "Dar por terminada una cirugía con suspensión apical pese a ausencia unilateral persistente del chorro ureteral en cistoscopía.",
                    "Descartar lesión ureteral térmica tardía ante dolor lumbar o fuga acuosa posoperatoria solo porque la cistoscopía final fue normal.",
                ],
                "perlas": [
                    "Según el estudio VALUE y ACOG CO 603, la urodinamia rutinaria no mejora el resultado quirúrgico en la IUE pura no complicada.",
                    "Una uroflujometría confiable requiere volumen vaciado >=150 mL; siempre se interpreta junto con el residuo posmiccional.",
                    "Recuerda la fórmula maestra Pdet = Pves − Pabd y valida transmisión simétrica con prueba de tos cada 50–100 mL.",
                    "El estudio presión-flujo es el único que distingue obstrucción (Pdet alta, Qmax bajo) de hipoactividad (Pdet baja, Qmax bajo).",
                    "La óptica de 70° es el estándar práctico para inspeccionar meatos ureterales, trígono y cúpula tras cirugía de prolapso o cabestrillo.",
                    "Un chorro ureteral bilateral en quirófano tranquiliza en el acto, pero no excluye necrosis térmica que debute días después.",
                ],
            },
            "guion": {
                "entrada": "En el cuarto tema exploramos dos herramientas clave de segundo año: la urodinamia multicanal y la cistoscopía diagnóstica. Verás cuándo sí cambian la conducta, cómo leer las curvas sin caer en artefactos y cómo detectar a tiempo lesiones vesicales o ureterales.",
                "puentes": [
                    "Definamos primero quién sí necesita urodinamia y por qué el estudio VALUE la evitó en IUE no complicada.",
                    "Comencemos por la uroflujometría libre y su lectura obligatoria junto con el residuo posmiccional.",
                    "Entremos a la cistometría de llenado: la resta Pdet = Pves menos Pabd, prueba de tos, acomodación y VLPP.",
                    "Avancemos al estudio presión-flujo para separar obstrucción infravesical de hipoactividad del detrusor.",
                    "Pasemos ahora a la cistoscopía diagnóstica: cuándo pedirla, lentes de 30 y 70 grados y recorrido horario sistemático.",
                    "Cerremos con la cistoscopía intraoperatoria para rescatar suturas vesicales o acodamientos ureterales antes de salir de quirófano.",
                ],
                "cierre": "La tecnología diagnostica solo cuando se indica con criterio: descarta infección antes de cateterizar, valida cada línea con tos y recorre la vejiga completa en cada cistoscopía.",
            },
            "tarjetas": [
                card("¿Qué demostró el ensayo multicéntrico VALUE respecto a la urodinamia preoperatoria en la IUE femenina no complicada?", "Que la evaluación estructurada de consultorio sin urodinamia multicanal logra tasas de éxito quirúrgico no inferiores, evitando pruebas invasivas innecesarias."),
                card("¿Cuál es la condición indispensable que debe descartarse antes de efectuar cualquier estudio urodinámico con catéteres?", "Una infección urinaria activa mediante EGO o urocultivo, porque instrumentar la vejiga infectada eleva riesgo de urosepsis y altera falsamente la actividad del detrusor."),
                card("¿Qué volumen mínimo vaciado se recomienda en la uroflujometría libre (estándar ICS) para considerar confiable la curva y cuál es el Qmax femenino normal?", "Volumen ideal >=150 mL y Qmax habitual >15 mL/s con trazado simétrico en campana."),
                card("¿Qué sugiere una curva de uroflujometría aplanada en meseta frente a una curva intermitente en «staccato»?", "La meseta aplanada orienta a obstrucción infravesical fija; la curva en «staccato» sugiere pujo abdominal intermitente o disinergia durante el vaciado."),
                card("¿A qué nivel anatómico se colocan en cero atmosférico los transductores de presión durante la cistometría según ICS?", "A la altura del borde superior de la sínfisis del pubis en la posición elegida para el estudio."),
                card("¿Cómo se verifica técnicamente durante la cistometría que la resta Pdet = Pves − Pabd es confiable y libre de artefactos?", "Realizando pruebas de tos al inicio y cada 50–100 mL; Pves y Pabd deben registrar picos similares dejando una deflexión mínima en Pdet."),
                card("¿Qué implica una acomodación vesical baja (<20 mL/cmH2O) en la cistometría de llenado?", "Pérdida de distensibilidad vesical (vejiga rígida o neuropática) con presiones sostenidas peligrosas que aumentan riesgo de daño renal superior."),
                card("En el estudio presión-flujo, ¿qué patrón diferencia obstrucción infravesical de hipoactividad del detrusor ante un Qmax bajo?", "Obstrucción cursa con Pdet elevada y Qmax bajo; hipoactividad o acontractilidad cursa con Pdet baja y Qmax bajo."),
                card("¿Qué interpretación clínica orienta una presión abdominal de fuga en Valsalva (VLPP) inferior a 60 cmH2O?", "Sugiere deficiencia esfinteriana intrínseca significativa, en contraste con valores >90 cmH2O que suelen reflejar hipermovilidad uretral clásica."),
                card("¿Por qué la óptica de 70° es preferida frente a la de 30° durante cistoscopía intraoperatoria por suspensión apical o cabestrillo?", "Porque proporciona un ángulo de visión casi perpendicular que facilita examinar el trígono, cuello vesical, techo y ambos meatos ureterales pese a la distorsión pélvica."),
                card("¿Qué tres adyuvantes colorimétricos alternativos al índigo carmín ayudan a confirmar permeabilidad de los chorros ureterales?", "Fenazopiridina oral previa (orina anaranjada), fluoresceína sódica IV a dosis baja y azul de metileno (o dextrosa como distensión para diferenciar densidad del chorro)."),
                card("¿Por qué una cistoscopía intraoperatoria con chorros ureterales bilaterales normales no excluye todas las lesiones ureterales posquirúrgicas?", "Porque no detecta lesiones térmicas tardías por necrosis eléctrica ni acodamientos parciales evolutivos por edema; fiebre, dolor lumbar o fuga acuosa exigen imagen."),
            ],
            "preguntas": [
                preg(
                    1,
                    "¿En cuál de las siguientes pacientes SÍ está claramente indicado realizar un estudio urodinámico multicanal antes de decidir una cirugía?",
                    [
                        ("Mujer de 46 años con IUE pura, EGO normal, tos positiva, hipermovilidad uretral y RPM de 30 mL", False, "Caso clásico de IUE no complicada donde la urodinamia no aporta beneficio adicional."),
                        ("Mujer de 61 años con dos cabestrillos previos fallidos, chorro débil y sensación de vaciado incompleto persistente", True, "Exacto: cirugía antiincontinencia fallida y sospecha de obstrucción/vaciado alterado justifican evaluación urodinámica completa."),
                        ("Mujer de 38 años con hematuria macroscópica indolora y sin fuga al esfuerzo", False, "La hematuria macroscópica exige cistoscopía e imagen del tracto superior, no urodinamia."),
                        ("Mujer de 29 años con infección urinaria febril aguda en curso", False, "La infección aguda contraindica realizar urodinamia por riesgo séptico y artefactos."),
                    ],
                ),
                preg(
                    2,
                    "En una uroflujometría libre la paciente vacía solo 55 mL de orina y el equipo reporta Qmax de 8 mL/s. ¿Cómo interpretas este resultado?",
                    [
                        ("Diagnóstico confirmatorio definitivo de estenosis uretral severa", False, "Un volumen tan bajo (<150 mL) subestima falsamente el Qmax y no permite diagnosticar estenosis."),
                        ("Estudio de confiabilidad limitada que debe repetirse con llenado vesical adecuado (>=150 mL) y medición de residuo posmiccional", True, "Correcto: los estándares ICS requieren un volumen suficiente para validar velocidad y morfología."),
                        ("Indicación inmediata de dilatación uretral bajo anestesia general", False, "Intervención invasiva totalmente injustificada por una medición subóptima."),
                        ("Evidencia irrefutable de deficiencia esfinteriana intrínseca", False, "La uroflujometría evalúa vaciado, no competencia esfinteriana en Valsalva."),
                    ],
                ),
                preg(
                    3,
                    "Durante una cistometría de llenado, la presión vesical registrada es 65 cmH2O y la presión abdominal simultánea es 45 cmH2O. ¿Cuál es el valor real de la presión del detrusor (Pdet)?",
                    [
                        ("110 cmH2O", False, "No se suman ambas presiones; se resta la abdominal a la vesical."),
                        ("45 cmH2O", False, "Esa corresponde únicamente a la presión abdominal medida en el catéter rectal/vaginal."),
                        ("20 cmH2O", True, "Exacto: Pdet = Pves − Pabd = 65 − 45 = 20 cmH2O."),
                        ("−20 cmH2O", False, "Invertir el orden de la resta produce un error de signo."),
                    ],
                ),
                preg(
                    4,
                    "Un estudio presión-flujo muestra Qmax de 7 mL/s acompañado de Pdet sostenida de 52 cmH2O en una mujer operada hace tres meses de cabestrillo retropúbico. ¿Qué diagnóstico fisiopatológico orienta?",
                    [
                        ("Obstrucción infravesical (posible cabestrillo demasiado tenso)", True, "Correcto: Pdet alta con flujo máximo bajo es el patrón clásico de obstrucción del tracto de salida."),
                        ("Acontractilidad completa del detrusor sin obstrucción", False, "En un detrusor acontractil Pdet es mínima o nula, no elevada."),
                        ("Incontinencia de esfuerzo por hipermovilidad pura", False, "No corresponde al patrón obstructivo de vaciado."),
                        ("Poliuria nocturna aislada", False, "La poliuria nocturna se diagnostica por diario miccional, no por Pdet alta en vaciado."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente con mielomeningocele y vejiga neurogénica presenta acomodación vesical de 8 mL/cmH2O durante la cistometría. ¿Cuál es el significado clínico principal?",
                    [
                        ("Hallazgo fisiológico esperado sin consecuencias futuras", False, "Una acomodación normal es >20–30 mL/cmH2O; 8 mL/cmH2O es marcadamente anormal."),
                        ("Riesgo elevado de reflujo vesicoureteral, hidronefrosis y daño renal crónico por presiones sostenidas altas", True, "Exacto: la baja distensibilidad transmite presiones elevadas de forma crónica al tracto urinario superior."),
                        ("Indicación de ignorar el seguimiento urológico si no hay ardor al orinar", False, "Al contrario, exige vigilancia urológica estricta y reducción de presiones vesicales."),
                        ("Confirmación automática de pólipo endometrial concomitante", False, "No tiene relación alguna con patología endometrial."),
                    ],
                ),
                preg(
                    6,
                    "Durante una cistoscopía diagnóstica de control, ¿qué estructura anatómica sirve como referencia clásica de las 12 en punto para no perder la orientación dentro de la vejiga?",
                    [
                        ("El meato ureteral izquierdo", False, "Los meatos ureterales se sitúan en el trígono posterior alrededor de las 5 y 7 en punto."),
                        ("La burbuja de aire en la cúpula vesical", True, "Correcto: la burbuja aérea flota siempre en la porción más superior/anterior (12 en punto) con la paciente en litotomía."),
                        ("La barra interureteral lateral", False, "Está situada en el piso vesical posterior formando la base del trígono."),
                        ("El orificio uretral interno exclusivamente", False, "Marca el inicio del cuello vesical, pero no define por sí solo las 12 en punto del fondo."),
                    ],
                ),
                preg(
                    7,
                    "Al realizar cistoscopía con lente de 70° tras colocar una suspensión bilateral a ligamentos uterosacros, observas una sutura penetrando la mucosa lateral izquierda cerca del trígono y ausencia de chorro en ese lado. ¿Cuál es la conducta inmediata?",
                    [
                        ("Cerrar la cirugía e indicar antibiótico oral por siete días para que se disuelva la sutura", False, "Dejar una sutura intravesical u obstructiva ureteral genera fístula, litiasis o necrosis renal."),
                        ("Retirar de inmediato la sutura implicada, reubicarla y repetir cistoscopía hasta confirmar integridad vesical y chorro ureteral bilateral", True, "Exacto: la detección intraoperatoria solo protege si se corrige la causa antes de concluir la operación."),
                        ("Aumentar al doble la presión de distensión con agua destilada para forzar salida del chorro", False, "La sobredistensión o agua libre puede empeorar lesión mucosa y causar complicaciones."),
                        ("Solicitar únicamente un examen general de orina en seis semanas", False, "Retraso catastrófico ante obstrucción ureteral aguda."),
                    ],
                ),
                preg(
                    8,
                    "Siete días después de una histerectomía compleja con cistoscopía final reportada normal, la paciente acude con fiebre, dolor lumbar derecho y fuga acuosa vaginal continua. ¿Cuál es la sospecha prioritaria?",
                    [
                        ("Cistitis poscistoscopía benigna sin estudios", False, "La fuga acuosa continua y fiebre lumbar rebasan por completo una disuria posprocedimiento."),
                        ("Lesión térmica ureteral o vesical tardía con posible fístula ureterovaginal o vesicovaginal", True, "Correcto: la necrosis térmica puede debutar días después aunque los chorros intraoperatorios fueran normales; requiere imagen contrastada y valoración inmediata."),
                        ("Incontinencia urinaria de esfuerzo simple por tos posoperatoria", False, "No explica fiebre, dolor lumbar ni fuga continua."),
                        ("Reacción alérgica tardía a la fenazopiridina", False, "No provoca dolor lumbar ni escape continuo por vagina."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Urodinamia en falla previa y cistoscopía de seguridad intraoperatoria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 59 años con antecedente de cabestrillo mediouretral hace cuatro años por IUE; actualmente presenta chorro muy débil, sensación de vaciado incompleto, fuga persistente y una infección urinaria reciente tratada. ¿Qué verificación haces antes de realizar urodinamia multicanal?",
                        "opciones": [
                            {"t": "Realizarla el mismo día sin confirmar urocultivo negativo", "ok": False, "ir": "n1", "fb": "Instrumentar con infección residual arriesga urosepsis e invalida la cistometría."},
                            {"t": "Confirmar EGO/urocultivo negativo, revisar diario miccional y efectuar uroflujometría libre con residuo posmiccional", "ok": True, "ir": "n2", "fb": "Correcto: descartas infección primero y obtienes parámetros no invasivos basales."},
                            {"t": "Omitir urodinamia y colocar un segundo cabestrillo aún más tenso sin estudiar vaciado", "ok": False, "ir": "n1", "fb": "Si la causa es obstrucción previa, un segundo cabestrillo agravará la retención."},
                        ],
                    },
                    "n2": {
                        "texto": "Con urocultivo negativo se realiza estudio presión-flujo que muestra Qmax de 8 mL/s, Pdet de 48 cmH2O y residuo posmiccional de 190 mL tras validar con prueba de tos simétrica. ¿Cómo interpretas estos hallazgos?",
                        "opciones": [
                            {"t": "Patrón sugestivo de obstrucción infravesical (posible cabestrillo previo obstructivo), no de hipoactividad pura", "ok": True, "ir": "n3", "fb": "Interpretación precisa: Pdet elevada con flujo bajo apunta a alta resistencia de salida."},
                            {"t": "Artefacto de llenado que exige ignorar la Pdet y prescribir oxibutinina", "ok": False, "ir": "n2", "fb": "La prueba de tos confirmó buena calibración y los antimuscarínicos empeorarían el residuo elevado."},
                            {"t": "Detrusor completamente acontractil sin indicación de revisar el cabestrillo", "ok": False, "ir": "n2", "fb": "Un detrusor acontractil presentaría Pdet muy baja o ausente, no 48 cmH2O."},
                        ],
                    },
                    "n3": {
                        "texto": "Posteriormente participas en una suspensión apical a ligamentos uterosacros en otra paciente. Al terminar efectúas cistoscopía con lente de 70° y no visualizas chorro en el meato ureteral derecho tras fluoresceína IV. ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {"t": "Finalizar el procedimiento y pedir ultrasonido renal en tres meses", "ok": False, "ir": "n3", "fb": "Dejar un uréter acodado durante meses puede provocar pérdida funcional renal irreversible."},
                            {"t": "Solicitar resonancia magnética cerebral para descartar vejiga neurogénica", "ok": False, "ir": "n3", "fb": "No guarda relación alguna con un acodamiento ureteral intraoperatorio."},
                            {"t": "Retirar de inmediato las suturas uterosacras derechas y repetir cistoscopía; si no reaparece chorro, intentar cateterismo ureteral y llamar a urología", "ok": True, "ir": "fin", "fb": "Excelente seguridad quirúrgica: corriges el evento en el momento ideal dentro de quirófano."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de urodinamia y cistoscopía diagnóstica: indicaciones basadas en evidencia, calibración Pdet, interpretación presión-flujo y seguridad vesicoureteral intraoperatoria.",
                    },
                },
            },
            "guias": [
                {"nombre": "Rosier PFWM et al. — ICS Good Urodynamic Practices and Terms 2016", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27917521/"},
                {"nombre": "ACOG Committee Opinion No. 603 — Evaluation of Uncomplicated Stress Urinary Incontinence", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24848922/"},
                {"nombre": "AUA/SUFU Guideline — Urodynamic Studies in Adults (Archived Reference)", "anio": 2012, "url": "https://www.auanet.org/guidelines-and-quality/guidelines/archived-guidelines"},
                {"nombre": "EAU Guidelines on Non-Neurogenic Female Lower Urinary Tract Symptoms", "anio": 2024, "url": "https://uroweb.org/guidelines/non-neurogenic-female-luts"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b6-oasis-fistulas-basicas",
            "numero": 5,
            "anio": "R2",
            "bloque": 6,
            "titulo": "Lesiones obstétricas del esfínter anal (OASIS) y fístulas básicas",
            "subtitulo": "Prevención intraparto basada en evidencia, preparación quirúrgica especializada, reparación primaria de grados III y IV por planos, rehabilitación del piso pélvico y diagnóstico-manejo inicial de fístulas obstétricas y urogenitales básicas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Paquete preventivo intraparto, reparación primaria de OASIS grados III y IV en quirófano (mucosa anorrectal, EAI y EAE término-terminal o solapado), cuidados posoperatorios y evaluación de fístulas urogenitales básicas con prueba de tres torundas",
            "preguntaInicial": "Como residente de segundo año eres llamado a quirófano tras un parto con fórceps que sufrió un desgarro grado IIIc con compromiso total del esfínter anal externo y parcial del interno; además, una semana después valoras a una puérpera referida por pérdida acuosa vaginal continua tras cesárea difícil: ¿cómo planificas la reparación segura y rehabilitación del OASIS, y qué prueba clínica básica diferencia una fístula vesicovaginal de una ureterovaginal?",
            "resumen": {
                "intro": "En primer año aprendiste a reconocer y clasificar los desgarros perineales y activar de inmediato al equipo mayor ante sospecha de lesión esfinteriana. En segundo año debes dominar la prevención basada en evidencia, la reparación primaria especializada en quirófano de las lesiones obstétricas del esfínter anal (OASIS) grados III y IV, el seguimiento orientado a rehabilitación y los principios diagnósticos e iniciales de las fístulas urogenitales y rectovaginales básicas. Una reparación impecable desde el primer intento reduce de forma decisiva la incontinencia anal crónica.",
                "secciones": [
                    {
                        "titulo": "Factores de riesgo y prevención intraparto basada en evidencia",
                        "rotulos": [
                            "Riesgos obstétricos de mayor peso",
                            "Compresas tibias y protección perineal",
                            "Episiotomía mediolateral selectiva a 60°",
                            "Revisión anorrectal sistemática posparto",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b6-svg-oasis-fistulas",
                            "Resumen visual de prevención intraparto, reparación primaria por planos de OASIS III–IV, rehabilitación y evaluación básica de fístulas.",
                        ),
                        "puntos": [
                            "Las lesiones obstétricas del esfínter anal se concentran en nulíparas, partos instrumentados —especialmente fórceps sobre todo en rotación—, macrosomía fetal, variedad occipitoposterior persistente, distocia de hombros, segunda etapa prolongada y antecedente previo de OASIS. Reconocer la suma de riesgos antes de la coronación permite preparar protección activa y equipo experimentado con anticipación.",
                            "Las intervenciones intraparto respaldadas por guías RCOG y ACOG incluyen aplicación de compresas tibias sobre el periné durante el expulsivo (reduce significativamente desgarros de tercer y cuarto grado), control manual de la velocidad de deflexión cefálica con apoyo de la palma no dominante sobre el periné y comunicación guiada para evitar pujo explosivo durante el desprendimiento.",
                            "La episiotomía rutinaria no protege el esfínter y aumenta la morbilidad. La episiotomía mediana multiplica drásticamente el riesgo de extensión hacia el esfínter anal, por lo que debe evitarse; en cambio, cuando existe indicación clínica clara (como parto instrumentado en nulípara), la episiotomía mediolateral trazada a unos sesenta grados de la línea media durante la coronación desvía la tensión fuera del complejo esfinteriano.",
                            "La detección oportuna exige inspección sistemática con buena iluminación y tacto rectal delicado tras todo parto vaginal difícil o instrumentado. El dedo índice rectal evalúa la integridad de la mucosa anterior y el grosor del esfínter junto con el pulgar vaginal («pill-rolling»); omitir este paso deja sin diagnosticar lesiones ocultas y desgarros en ojal con secuelas devastadoras.",
                        ],
                    },
                    {
                        "titulo": "Preparación quirúrgica especializada, analgesia y profilaxis antibiótica",
                        "rotulos": [
                            "Traslado a quirófano e iluminación",
                            "Anestesia adecuada para relajación muscular",
                            "Asepsia, exposición e instrumental fino",
                            "Antibiótico profiláctico de dosis única",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Asepsia rigurosa, iluminación coaxial, campo estéril ampliado y preparación del equipo quirúrgico antes de reparar un OASIS grado III o IV.",
                        ),
                        "puntos": [
                            "Toda lesión OASIS grado III o IV debe repararse por personal capacitado o bajo supervisión directa de ginecoobstetra con experiencia en cirugía perineal, idealmente en quirófano y no en la cama de expulsión. La mesa quirúrgica permite altura ergonómica, succión, retracción adecuada y lámpara coaxial sin sombras que facilitan diferenciar tejido sano de hematoma o mucosa retraída.",
                            "Una anestesia regional (epidural o espinal) o general suficiente resulta indispensable no solo para evitar dolor, sino para lograr relajación completa de los extremos laterales retraídos del esfínter anal externo. Reparar bajo anestesia local insuficiente produce retracción lateral, tensión excesiva en los nudos y alto riesgo de falla anatómica y funcional precoz.",
                            "Se realiza asepsia y antisepsia estricta del campo vulvovaginoperineal, colocación de compresas estériles y cambio de guantes antes de pasar del plano rectal al vaginal o perineal. Se recomienda disponer de pinzas tipo Allis atraumáticas para traccionar los muñones musculares, portaagujas fino, buen separador vaginal y conteo formal de gasas y agujas.",
                            "ACOG y RCOG recomiendan una dosis única de antibiótico profiláctico intravenoso de amplio espectro al momento de la reparación para reducir infecciones de herida y dehiscencia perineal. Un esquema práctico emplea cefalosporina de segunda generación (por ejemplo, cefoxitina o cefotetán) o cefazolina más metronidazol; en alergia grave a betalactámicos puede emplearse clindamicina asociada a gentamicina.",
                        ],
                    },
                    {
                        "titulo": "Técnica de reparación primaria por planos de grados III y IV",
                        "rotulos": [
                            "Mucosa anorrectal en grado IV",
                            "Identificación y sutura del EAI",
                            "Reparación EAE: término-terminal o solapada",
                            "Cuerpo perineal, vagina y tacto final",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de aproximación sin tensión, manejo atraumático de bordes y seguridad de nudos aplicables a la reconstrucción secuencial de mucosa, esfínteres y cuerpo perineal.",
                        ),
                        "puntos": [
                            "En lesiones grado IV se comienza cerrando la mucosa anorrectal con sutura absorbible sintética 3-0 (por ejemplo, poliglactina o polidioxanona) mediante puntos separados o surgete continuo sin tensión, cuidando aproximar la submucosa desde el ápice más proximal. Tradicionalmente se sugiere evitar exceso de tensión e incluso enterrar nudos en la submucosa; al concluir se verifica hermeticidad y se cambian guantes.",
                            "El esfínter anal interno (EAI) debe buscarse intencionalmente en todo grado IIIc y IV porque rara vez se retrae lejos: se reconoce como una banda delgada, firme, de color blanco perlado situada inmediatamente dorsal a la submucosa anal. Su reparación independiente mediante puntos en colchonero sin estrangulación con polidioxanona 3-0 (absorción lenta) aporta mayor continencia basal en reposo a largo plazo.",
                            "Para el esfínter anal externo (EAE) —músculo rojo pálido encapsulado en fascia— existen dos técnicas válidas en rupturas completas (IIIb, IIIc y IV): término-terminal y solapada («overlapping»). La evidencia comparativa (incluyendo revisiones Cochrane) muestra continencia similar a mediano y largo plazo; en desgarros parciales (IIIa) se emplea siempre término-terminal. Se prefiere sutura monofilamento de absorción lenta como polidioxanona 2-0 o 3-0 (o poliglactina 2-0/3-0 trenzada según guía RCOG).",
                            "Tras reconstruir los esfínteres se aproxima el cuerpo perineal sin dejar espacios muertos para restaurar espesor y soporte del nivel III, seguido de la mucosa vaginal y piel perineal con técnica subdérmica absorbible. El procedimiento concluye obligatoriamente con tacto rectal cuidadoso para confirmar ausencia de suturas en la luz, comprobar volumen esfinteriano íntegro y realizar el conteo completo de gasas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la reparación de un desgarro grado IIIc encuentras una lámina delgada, firme y blanco perlada bajo la mucosa anal separada del músculo rojo más lateral. ¿Qué estructura es y cómo la reparas?",
                            "respuesta": "Es el esfínter anal interno (EAI). Debe repararse de manera independiente al externo mediante puntos de colchonero con sutura absorbible lenta (polidioxanona 3-0) sin estrangular el tejido, pues aporta 70–85 % del tono basal en reposo.",
                        },
                    },
                    {
                        "titulo": "Cuidados posoperatorios, rehabilitación y consejería para embarazo futuro",
                        "rotulos": [
                            "Ablandadores intestinales y analgesia segura",
                            "Vigilancia de dehiscencia e infección",
                            "Rehabilitación del piso pélvico y control",
                            "Vía de parto en gestación subsecuente",
                        ],
                        "puntos": [
                            "El manejo posoperatorio busca evitar el esfuerzo defecatorio duro que rompe la línea de sutura sin provocar diarrea líquida incontrolable. Se indican laxantes osmóticos suaves (polietilenglicol o lactulosa) por siete a catorce días más fibra e hidratación; no se recomiendan agentes astringentes. La analgesia multimodal incluye antiinflamatorios no esteroideos, paracetamol y crioterapia local, evitando codeína y tramadol en lactancia.",
                            "La paciente recibe instrucciones estrictas sobre signos de infección o dehiscencia: fiebre, dolor perineal progresivo, secreción purulenta, mal olor, salida de heces o gases por vagina y urgencia fecal incapacitante. Un drenaje vesical temporal con sonda Foley suele mantenerse doce a veinticuatro horas hasta recuperar movilidad, analgesia y micción espontánea con residuo bajo.",
                            "Todas las mujeres con OASIS requieren cita estructurada entre las seis y doce semanas posparto para revisar cicatrización, síntomas de incontinencia anal, dispareunia y calidad de vida, además de derivación temprana a fisioterapia del piso pélvico con entrenamiento progresivo. Si persisten escape fecal o síntomas relevantes, se refiere a uroginecología o coloproctología para ultrasonido endoanal y manometría.",
                            "Respecto a un embarazo ulterior, la paciente con OASIS previa y persistencia de síntomas fecales o defecto esfinteriano confirmado en ultrasonido endoanal suele beneficiarse de asesoramiento hacia cesárea electiva para evitar deterioro irreversible. En contraste, si está completamente asintomática y con función esfinteriana íntegra, puede considerarse parto vaginal informado tras discutir el riesgo de recurrencia. En todos los casos debe quedar consignada por escrito la clasificación exacta, el material de sutura utilizado y la consejería brindada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 32 años tuvo un OASIS grado IIIb hace dos años; refiere actualmente escape ocasional de heces líquidas con urgencia intensa y su ultrasonido endoanal muestra defecto residual de 60 grados en el esfínter externo. Está embarazada de 24 semanas. ¿Qué consejería de vía de nacimiento es adecuada?",
                            "respuesta": "Recomendar y discutir cesárea electiva para proteger la función esfinteriana residual y evitar progresión hacia incontinencia anal grave irreversible, pues combina síntomas persistentes y defecto estructural documentado.",
                        },
                    },
                    {
                        "titulo": "Fístulas obstétricas y urogenitales básicas: etiología y diagnóstico",
                        "rotulos": [
                            "Fístula obstétrica isquémica vs iatrogénica",
                            "Presentación clínica de FVV, FUV y FRV",
                            "Prueba diagnóstica de tres torundas",
                            "Estudios complementarios y referencia",
                        ],
                        "puntos": [
                            "Las fístulas urogenitales (principalmente vesicovaginal, uretrovaginal y ureterovaginal) y la fístula rectovaginal representan comunicaciones epitelizadas anormales de alto impacto social. En países de bajos recursos predomina la fístula obstétrica por necrosis isquémica tras trabajo de parto obstruido prolongado; en entornos hospitalarios con cesárea accesible predominan causas iatrogénicas tras histerectomía, lesión vesical no vista, radiación o dehiscencia de OASIS.",
                            "La pista cardinal de una fístula vesicovaginal (FVV) o ureterovaginal es la salida continua e indolora de orina por vagina día y noche, generalmente días a semanas después de la cirugía o el parto obstruido. En la ureterovaginal suele coexistir micción vesical normal parcial porque el riñón contralateral sigue llenando la vejiga; la rectovaginal se manifiesta por paso de gases, heces o secreción fétida por vagina.",
                            "Cuando el orificio no es evidente en la especuloscopía cuidadosa, la prueba de las tres torundas con colorante diferencia con rapidez el nivel anatómico: se colocan tres gasas en el fondo, tercio medio y tercio distal vaginal, se instila azul de metileno diluido en la vejiga por sonda y se administra fenazopiridina oral previa. Gasas teñidas de azul señalan FVV o uretrovaginal; la gasa apical húmeda de color anaranjado sugiere fístula ureterovaginal.",
                            "Para definir trayecto, relación con los meatos ureterales y fístulas múltiples se complementa con cistoscopía, urotomografía con fase excretora o pielografía según disponibilidad; en fístula rectovaginal se realiza exploración bajo luz óptima, tacto rectovaginal o resonancia magnética pélvica según complejidad. Toda sospecha exige consejería empática y apoyo psicosocial temprano. Es vital recordar que la prueba con azul de metileno puede resultar falsamente negativa cuando el orificio es mínimo y no se llena suficientemente la vejiga, por lo que una alta sospecha clínica obliga a repetir el estudio o realizar imagen contrastada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente poshisterectomía acude con pérdida continua de orina por vagina. Al realizar prueba de tres torundas tras instilar azul de metileno intravesical y dar fenazopiridina oral, solo la torunda superior amanece húmeda de color naranja intenso sin rastro azul. ¿Qué fístula sospechas?",
                            "respuesta": "Fístula ureterovaginal: la vejiga está intacta (no escapa azul), mientras que la orina teñida de naranja desde el uréter lesionado drena directamente hacia el fondo o cúpula vaginal.",
                        },
                    },
                    {
                        "titulo": "Principios de manejo inicial, drenaje vesical OMS y derivación",
                        "rotulos": [
                            "Drenaje inmediato en FVV aguda pequeña",
                            "Duración de sonda según OMS 2018",
                            "Optimización previa a cirugía diferida",
                            "Criterios de derivación especializada",
                        ],
                        "puntos": [
                            "Ante una fístula vesicovaginal obstétrica aguda y pequeña detectada en las primeras semanas del posparto, el tratamiento conservador inmediato mediante cateterismo vesical continuo sin obstrucción (sonda Foley de buen calibre) con buena hidratación puede lograr cierre espontáneo en una proporción relevante de casos seleccionados al mantener la vejiga descomprimida y sin tensión sobre el tejido isquémico.",
                            "Para las fístulas que requieren reparación quirúrgica formal, la Organización Mundial de la Salud actualizó en 2018 su recomendación respecto al posoperatorio de la fístula urinaria obstétrica simple: mantener drenaje vesical con sonda durante siete a diez días logra tasas de cierre comparables a periodos más prolongados de catorce días o más, disminuyendo infecciones nosocomiales y estancia hospitalaria.",
                            "Cuando existe inflamación aguda, necrosis, infección urinaria o mala nutrición tras cirugía pélvica complicada o radioterapia, se suele diferir la reparación definitiva hasta que los tejidos estén sanos, flexibles y sin infección (a menudo entre seis y doce semanas tras cirugía limpia, o más en radiación), optimizando albúmina, anemia, estrógenos vaginales locales y cuidado dermatológico vulvar con barreras protectoras.",
                            "Las fístulas vesicovaginales complejas, mayores de dos a tres centímetros, cercanas a los meatos ureterales, uretrovaginales, ureterovaginales, posradiación, múltiples o rectovaginales altas requieren referencia obligatoria a uroginecología, urología reconstructiva o coloproctología experta; intentar cierres improvisados sin experiencia disminuye de manera drástica el éxito de la reparación definitiva. La clave del primer intento exitoso consiste en excisión o desbridamiento mínimo de tejido necrótico, movilización amplia sin tensión, cierre impermeable en planos escalonados e interposición vascularizada como colgajo de Martius cuando existe tejido pobremente irrigado o radiación previa.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: OASIS III–IV y diagnóstico de fístulas básicas",
                    "columnas": ["Aspecto clínico", "Conducta clave / hallazgo", "Objetivo o referencia"],
                    "filas": [
                        ["Prevención intraparto", "Compresas tibias + apoyo perineal; episiotomía mediolateral 60° solo selectiva", "Reducir grados III–IV"],
                        ["Profilaxis antibiótica", "Dosis única IV (cefalosporina 2.ª gen o cefazolina + metronidazol)", "Prevenir infección y dehiscencia"],
                        ["Reparación EAI / EAE", "EAI aparte (colchonero, PDS 3-0); EAE término-terminal o solapada", "Tono basal y voluntario"],
                        ["Posoperatorio OASIS", "Laxantes osmóticos 7–14 d, sin codeína/tramadol, control 6–12 sem + fisio", "Rehabilitación integral"],
                        ["Prueba 3 torundas: azul", "Torunda teñida de azul intravesical", "Fístula vesicovaginal / uretrovaginal"],
                        ["Prueba 3 torundas: naranja", "Solo torunda apical húmeda anaranjada (fenazopiridina)", "Fístula ureterovaginal"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar reparar un desgarro grado IIIc o IV en la cama de expulsión con mala luz y anestesia local insuficiente.",
                    "Suturar únicamente el esfínter anal externo dejando sin identificar ni reparar el esfínter anal interno desgarrado en grado IIIc–IV.",
                    "Omitir el tacto rectal posreparación que confirma integridad esfinteriana y ausencia de puntos transfixiantes hacia la luz rectal.",
                    "Prescribir estreñimiento inducido por fármacos astringentes o analgésicos opioides con codeína/tramadol durante la lactancia.",
                    "Intentar reparar de forma improvisada una fístula urogenital compleja o posradiación sin referencia a equipo reconstructivo experto.",
                ],
                "perlas": [
                    "Evita la episiotomía media rutinaria; cuando esté indicada en expulsivo difícil, realiza mediolateral a 60° de la línea media.",
                    "Una dosis única de antibiótico IV de amplio espectro al reparar OASIS reduce significativamente infección y dehiscencia perineal.",
                    "Repara siempre el EAI por separado con puntos en colchonero (PDS 3-0) para preservar el tono basal anal de reposo.",
                    "Las técnicas término-terminal y solapada en el EAE muestran resultados comparables a largo plazo; elige la que ejecutes sin tensión.",
                    "En la prueba de tres torundas, azul equivale a comunicación vesical/uretral y orina naranja apical aislada sugiere fístula ureterovaginal.",
                    "Según la OMS (2018), el drenaje vesical posreparación de fístula obstétrica urinaria simple puede acortarse con seguridad a 7–10 días.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque seis integrando obstetricia de alto riesgo y cirugía reconstructiva básica: reparación especializada y rehabilitación de OASIS grados tres y cuatro, junto con el diagnóstico y manejo inicial de las fístulas obstétricas y urogenitales.",
                "puentes": [
                    "Empecemos por la prevención intraparto: qué sí reduce OASIS según evidencia y cómo trazar la episiotomía mediolateral selectiva.",
                    "Revisemos la preparación de quirófano, anestesia relajante y la profilaxis antibiótica de dosis única.",
                    "Entremos a la reparación paso a paso por planos: mucosa anorrectal, esfínter interno aislado, esfínter externo y cuerpo perineal.",
                    "Planifiquemos los cuidados posoperatorios, la rehabilitación del piso pélvico y la consejería del próximo embarazo.",
                    "Pasemos ahora a las fístulas urogenitales y rectovaginales: cómo distinguirlas clínicamente con la prueba de las tres torundas.",
                    "Cerremos con el drenaje vesical inicial, la recomendación OMS de siete a diez días y cuándo referir a cirugía reconstructiva.",
                ],
                "cierre": "La primera reparación de un OASIS y el diagnóstico temprano de una fístula definen la calidad de vida futura de una mujer: opera con luz, planos exactos y deriva oportunamente lo complejo.",
            },
            "tarjetas": [
                card("¿Qué dos intervenciones manuales/locales intraparto reducen de forma demostrada la incidencia de OASIS según guías RCOG/ACOG?", "La aplicación de compresas tibias sobre el periné durante el expulsivo y la protección perineal manual controlando la deflexión cefálica (junto con evitar episiotomía mediana)."),
                card("Cuando existe indicación clínica de episiotomía en un parto instrumentado, ¿qué tipo y ángulo exacto minimizan el riesgo de lesión esfinteriana?", "La episiotomía mediolateral trazada aproximadamente a 60 grados respecto a la línea media posterior en el momento de la coronación."),
                card("¿Por qué está contraindicado reparar un OASIS grado IIIc o IV bajo anestesia local insuficiente en la cama de expulsión?", "Porque sin relajación regional o general adecuada los muñones esfinterianos permanecen retraídos lateralmente, generando reparación bajo tensión con mayor riesgo de falla y dehiscencia."),
                card("¿Qué esquema antibiótico profiláctico de dosis única IV respaldan ACOG y RCOG al momento de reparar un OASIS?", "Cefalosporina de segunda generación (cefoxitina o cefotetán) o cefazolina más metronidazol; en alergia grave a betalactámicos, clindamicina más gentamicina."),
                card("¿Cómo se reconoce visualmente y cómo se repara el esfínter anal interno (EAI) en una lesión grado IIIc o IV?", "Como una lámina delgada, firme y blanco perlada justo dorsal a la submucosa anal; se repara por separado con puntos en colchonero de sutura absorbible lenta (polidioxanona 3-0)."),
                card("¿Qué demuestra la evidencia comparativa entre reparación término-terminal y solapada («overlapping») en rotura completa del EAE?", "Ambas ofrecen tasas similares de continencia anal a mediano y largo plazo; en desgarros parciales (IIIa) se emplea siempre técnica término-terminal sin tensión."),
                card("¿Por qué deben cambiarse guantes quirúrgicos y verificarse el cierre por capas tras suturar la mucosa anorrectal en un grado IV?", "Para reducir contaminación fecal directa hacia el plano muscular esfinteriano, el cuerpo perineal y la mucosa vaginal, disminuyendo infecciones y fístulas rectovaginales."),
                card("¿Qué manejo intestinal posoperatorio se recomienda durante 7–14 días tras reparar un OASIS y qué fármaco debe evitarse?", "Laxantes osmóticos suaves (polietilenglicol o lactulosa) más hidratación y fibra para evitar heces duras sin causar diarrea; se evitan astringentes y analgésicos opioides como codeína o tramadol en lactancia."),
                card("¿En qué situación obstétrica posterior a un OASIS se recomienda discutir cesárea electiva en lugar de parto vaginal?", "Cuando persisten síntomas de incontinencia anal, existe defecto esfinteriano documentado en ultrasonido endoanal o hay antecedente de reparación complicada o dolorosa."),
                card("¿Qué etiología diferencia habitualmente la fístula obstétrica en entornos de bajos recursos frente a la fístula en centros hospitalarios modernos?", "En bajos recursos predomina la necrosis isquémica por trabajo de parto obstruido prolongado; en hospitales con acceso quirúrgico predominan lesiones iatrogénicas por histerectomía o dehiscencia."),
                card("En la prueba de las tres torundas (azul de metileno intravesical más fenazopiridina oral), ¿qué sugiere una torunda apical húmeda anaranjada sin tinte azul?", "Una fístula ureterovaginal, porque el colorante vesical azul no escapa mientras que la orina filtrada por el riñón y teñida de naranja drena desde el uréter hacia la cúpula vaginal."),
                card("Según la recomendación OMS 2018, ¿cuál es la duración recomendada de drenaje vesical con sonda tras la reparación quirúrgica de una fístula obstétrica urinaria simple?", "De 7 a 10 días de cateterismo continuo efectivo, con resultados comparables a esquemas de >=14 días y menor riesgo de infección nosocomial y estancia prolongada."),
            ],
            "preguntas": [
                preg(
                    1,
                    "¿Cuál de las siguientes medidas intraparto reduce el riesgo de OASIS durante un parto vaginal asistido con fórceps en una nulípara?",
                    [
                        ("Realizar episiotomía mediana sistemática de extensión amplia", False, "La episiotomía mediana multiplica el riesgo de extensión hacia el esfínter anal y recto."),
                        ("Aplicar compresas tibias, protección perineal manual y considerar episiotomía mediolateral selectiva a 60° en la coronación", True, "Exacto: desvía el vector de tensión fuera del complejo esfinteriano y reduce lesiones III–IV."),
                        ("Pedir pujo explosivo continuo durante la salida rápida de la cabeza", False, "La expulsión descontrolada eleva la laceración abrupta del periné."),
                        ("Omitir cualquier revisión rectal tras la extracción si no hay sangrado activo", False, "Muchos OASIS y desgarros en ojal se omiten sin tacto rectal sistemático."),
                    ],
                ),
                preg(
                    2,
                    "Tras confirmar en quirófano un desgarro grado IIIc completo, ¿cuál es la indicación correcta de profilaxis antibiótica?",
                    [
                        ("No administrar antibióticos porque la mucosa rectal está intacta", False, "ACOG y RCOG recomiendan profilaxis en todo grado III–IV por contaminación bacteriana del campo perineal."),
                        ("Dosis única IV de cefalosporina de segunda generación o cefazolina más metronidazol al momento de la reparación", True, "Correcto: reduce significativamente infección de herida quirúrgica y dehiscencia perineal."),
                        ("Antibiótico oral profiláctico durante seis semanas posparto", False, "No existe respaldo para esquemas prolongados en ausencia de infección establecida."),
                        ("Aplicar únicamente crema tópica antibiótica sobre la piel sin dosis IV", False, "No alcanza niveles tisulares adecuados en el plano muscular esfinteriano."),
                    ],
                ),
                preg(
                    3,
                    "Al reparar un desgarro grado IV bajo anestesia regional en quirófano, ¿en qué orden anatómico correcto se reconstruyen los planos?",
                    [
                        ("Piel perineal primero, mucosa vaginal, esfínter externo y al final mucosa rectal", False, "Invertir el orden impide acceso anatómico y aumenta drásticamente fístula rectovaginal."),
                        ("Únicamente sutura en bloque de todo el periné sin separar planos", False, "La reparación en bloque causa dehiscencia, dolor e incontinencia anal grave."),
                        ("Mucosa anorrectal primero (cambio de guantes), luego esfínter anal interno, esfínter anal externo, cuerpo perineal y finalmente vagina/piel", True, "Exacto: reconstruir de profundo a superficial y por planos independientes restaura anatomía y continencia."),
                        ("Esfínter externo únicamente dejando mucosa rectal abierta para cicatrizar sola", False, "Dejar abierta la mucosa rectal conduce a infección grave y fístula rectovaginal."),
                    ],
                ),
                preg(
                    4,
                    "Un residente repara un desgarro grado IIIa parcial del esfínter anal externo. ¿Qué técnica muscular corresponde?",
                    [
                        ("Aproximación término-terminal sin tensión (preferentemente con polidioxanona 2-0 o 3-0)", True, "Correcto: en desgarros parciales IIIa las fibras íntegras impiden solapar; se repara término-terminal."),
                        ("Seccionar por completo el resto del esfínter para poder realizar técnica solapada", False, "Nunca debe completarse intencionalmente un desgarro parcial sano."),
                        ("No suturar el esfínter externo porque el cuerpo perineal lo sustituye", False, "Dejar el esfínter externo abierto compromete la continencia voluntaria."),
                        ("Utilizar exclusivamente sutura no absorbible de acero quirúrgico", False, "Causa dolor crónico, erosión y riesgo infeccioso; se emplea absorbible lenta o poliglactina según guía."),
                    ],
                ),
                preg(
                    5,
                    "¿Qué pauta posoperatoria integral se indica tras reparar un OASIS grado IIIb en una madre que amamanta a su recién nacido sano?",
                    [
                        ("Dieta astringente y loperamida por diez días para evitar evacuar", False, "El estreñimiento severo posterior provoca bolos duros que desgarran la reparación."),
                        ("Tramadol oral pautado cada seis horas junto con dieta sin fibra", False, "Tramadol está contraindicado en lactancia (alerta FDA) y el estreñimiento daña la sutura."),
                        ("Laxantes osmóticos suaves (7–14 días), hidratación, AINE/paracetamol, signos de alarma y cita a las 6–12 semanas con fisioterapia", True, "Exacto: protege la sutura, es segura durante la lactancia y favorece rehabilitación funcional."),
                        ("Dar alta sin seguimiento ni referencia a rehabilitación por ser joven", False, "El control estructurado detecta dehiscencia o síntomas precoces tratables."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente refiere salida continua e indolora de orina por vagina diez días después de una histerectomía abdominal difícil. En la prueba de las tres torundas con azul intravesical, las dos torundas superiores aparecen empapadas de azul. ¿Qué sospecha principal tienes?",
                    [
                        ("Fístula vesicovaginal", True, "Exacto: el escape de azul de metileno instilado directamente en vejiga confirma comunicación entre vejiga y vagina."),
                        ("Incontinencia urinaria de urgencia posquirúrgica simple", False, "La urgencia es episódica con deseo previo, no continua ni con fuga inmediata de azul."),
                        ("Fístula ureterovaginal aislada con vejiga intacta", False, "En la ureterovaginal la gasa se tiñe por orina renal (naranja con fenazopiridina), no azul vesical."),
                        ("Vaginosis bacteriana refractaria", False, "La vaginosis no genera escape continuo de orina teñida de azul."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente en entorno hospitalario presenta fístula obstétrica vesicovaginal pequeña y reciente detectada cinco días posparto obstruido. ¿Qué medida conservadora inicial puede intentarse de inmediato?",
                    [
                        ("Restringir totalmente la ingesta hídrica sin sonda para secar la vagina", False, "Genera deshidratación e insuficiencia renal sin cerrar la fístula."),
                        ("Drenaje vesical continuo inmediato y efectivo con sonda Foley, hidratación adecuada y manejo de infección/piel", True, "Correcto: descomprimir sin tensión una fístula aguda pequeña permite cierre espontáneo en casos seleccionados."),
                        ("Aplicar cauterio químico repetido con nitrato de plata en casa", False, "Agrava la necrosis tisular y ensancha el defecto."),
                        ("Indicar ejercicios de Kegel esperando cierre en una semana", False, "No cierran un defecto fistuloso activo."),
                    ],
                ),
                preg(
                    8,
                    "Según la recomendación OMS 2018 tras la reparación quirúrgica exitosa de una fístula obstétrica urinaria simple, ¿cuál es el periodo de cateterismo vesical posoperatorio respaldado?",
                    [
                        ("Retirar la sonda inmediatamente al despertar de la anestesia", False, "Sin descompresión temporal la presión vesical rompe la línea de sutura recién reparada."),
                        ("7 a 10 días de drenaje continuo efectivo", True, "Exacto: logra tasas de cierre equivalentes a 14 días o más, con menos infecciones nosocomiales y menor estancia."),
                        ("Seis meses continuos en todos los casos simples", False, "Innecesario y muy riesgoso por infección, incrustación e inmovilidad."),
                        ("Un día solamente en todas las fístulas sin importar localización", False, "Demasiado breve frente a la evidencia recomendada de 7–10 días."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Reparación de OASIS IIIc en quirófano y diagnóstico de fístula posparto",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Tras un parto difícil con fórceps en nulípara identificas en la exploración con tacto rectal un desgarro que compromete el 100 % del esfínter anal externo y parte del interno, con mucosa rectal íntegra (OASIS grado IIIc). ¿Cuál es el primer paso seguro?",
                        "opciones": [
                            {"t": "Reparar inmediatamente en la cama de expulsión con infiltración local para ahorrar tiempo", "ok": False, "ir": "n1", "fb": "Sin relajación regional ni iluminación adecuada, la reparación falla con alta frecuencia."},
                            {"t": "Trasladar a quirófano bajo supervisión experta, asegurar anestesia regional/general, iluminación coaxial y dosis única IV de antibiótico profiláctico", "ok": True, "ir": "n2", "fb": "Excelente preparación: garantizas exposición óptima, relajación esfinteriana y menor riesgo infeccioso."},
                            {"t": "Colocar puntos en piel únicamente y esperar a que el esfínter cicatrice solo", "ok": False, "ir": "n1", "fb": "Un esfínter no reparado provoca retracción lateral e incontinencia anal severa."},
                        ],
                    },
                    "n2": {
                        "texto": "Ya en quirófano identificas la banda blanco perlada del EAI y ambos muñones del EAE. ¿Qué técnica quirúrgica y comprobación final aseguras?",
                        "opciones": [
                            {"t": "Reparar el EAI por separado con puntos en colchonero (PDS 3-0), reconstruir el EAE término-terminal o solapado sin tensión, cerrar cuerpo perineal/vagina y finalizar con tacto rectal", "ok": True, "ir": "n3", "fb": "Técnica impecable: restauras tono basal, tono voluntario, soporte distal y excluyes puntos intrarrectales."},
                            {"t": "Unir EAI y EAE en un solo bloque rígido y omitir tacto rectal para no molestar la sutura", "ok": False, "ir": "n2", "fb": "Omitir el plano del EAI o el tacto rectal deja defectos o suturas transfixiantes inadvertidas."},
                            {"t": "Usar sutura de absorción muy rápida únicamente en el EAE sin tocar el EAI ni el cuerpo perineal", "ok": False, "ir": "n2", "fb": "Eleva riesgo de dehiscencia esfinteriana y pérdida del soporte perineal distal."},
                        ],
                    },
                    "n3": {
                        "texto": "Al egresarla indicas ablandador osmótico, analgesia segura en lactancia y cita a las seis semanas con fisioterapia. Una semana después acude a urgencias otra paciente (poscesárea difícil) por salida acuosa continua por vagina; en la prueba de tres torundas con azul intravesical y fenazopiridina oral, solo la torunda superior se humedece de naranja sin azul. ¿Qué sospechas y qué haces?",
                        "opciones": [
                            {"t": "Escape fisiológico de loquios serosos que no amerita estudio alguno", "ok": False, "ir": "n3", "fb": "La orina teñida de naranja en la torunda superior confirma fuga urinaria, no loquios."},
                            {"t": "Fístula vesicovaginal confirmada para sutura vaginal urgente hoy mismo sin estudios", "ok": False, "ir": "n3", "fb": "No salió azul vesical; además una fístula compleja/ureteral jamás se sutura sin caracterización ni especialista."},
                            {"t": "Sospecha de fístula ureterovaginal; solicitar estudio contrastado de imagen/urología y referir a equipo reconstructivo experto", "ok": True, "ir": "fin", "fb": "Razonamiento sobresaliente: interpretas con exactitud las tres torundas y activas referencia segura."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de OASIS III–IV y fístulas básicas: prevención intraparto, reparación especializada en planos, rehabilitación y evaluación diagnóstica oportuna.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 198 — Prevention and Management of Obstetric Lacerations at Vaginal Delivery", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/30134424/"},
                {"nombre": "RCOG Green-top Guideline No. 29 — Third- and Fourth-degree Perineal Tears, Management", "anio": 2015, "url": "https://www.rcog.org.uk/guidance/browse-all-guidance/green-top-guidelines/third-and-fourth-degree-perineal-tears-management-green-top-guideline-no-29/"},
                {"nombre": "WHO Recommendation — Duration of Bladder Catheterization After Surgical Repair of Simple Obstetric Urinary Fistula", "anio": 2018, "url": "https://www.who.int/publications/i/item/9789241550192"},
                {"nombre": "WHO — Obstetric Fistula: Guiding Principles for Clinical Management and Programme Development", "anio": 2006, "url": "https://www.afro.who.int/publications/obstetric-fistula-guiding-principles-clinical-management-and-programme-development"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(6, build_lessons(), anio="R2")
