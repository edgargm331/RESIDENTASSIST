"""Generador de Ginecología y Obstetricia R2 Bloque 7: Manejo de Complicaciones, Bioética e Investigación (Nivel R2).
Produce apps/study/galeria/gyo-r2-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r2-b7-svg-complicaciones-qx",
        "Complicaciones quirúrgicas ginecoobstétricas tempranas",
        "Lesión vesical y ureteral · Daño intestinal · Hemorragia pélvica · Sepsis posoperatoria",
        [
            (
                "VEJIGA",
                "Reconocimiento y cierre estanco en dos planos",
                "Orina clara o sonda visible delatan lesión. Reparación con poliglactina 3-0 en doble capa evitando trígono y sonda Foley continua 7–14 días.",
            ),
            (
                "URÉTER",
                "Sitios críticos y detección con cistoscopía",
                "Vulnerable en ligamento infundibulopélvico, cruce uterino y ángulo vaginal. Ante duda, confirmar chorro bilateral con fluoresceína o azul de índigo.",
            ),
            (
                "INTESTINO",
                "Diferencia daño seroso, enterotomía y térmico",
                "Lesión serosa se refuerza; enterotomía limpia se cierra transversal en dos planos. Daño térmico extenso o colon contaminado exige cirugía general.",
            ),
            (
                "SANGRADO/SEPSIS",
                "Control vascular escalonado y paquete séptico",
                "Presión directa, identificación anatómica antes de pinzar y hematología temprana. En sepsis: cultivos, bolo 1–2 L y antibiótico en menos de 1 hora.",
            ),
        ],
        nota="Toda lesión advertida y reparada en el acto quirúrgico tiene morbilidad muchísimo menor que una fístula o peritonitis tardía.",
    )
    write_clinical_svg(
        "gyo-r2-b7-svg-reanimacion-codigo-mater",
        "Reanimación obstétrica y trabajo en equipo en Código Mater",
        "Hemorragia OMS/FIGO/ICM 2025 · Eclampsia y MgSO4 · Embolia amniótica · Paro en embarazada",
        [
            (
                "HEMORRAGIA 2025",
                "Umbrales 300/500 mL, oxitocina y TXA <3 h",
                "Acción activa con pérdida >=300 mL e inestabilidad o >=500 mL en 24 h. Oxitocina 20–40 UI/1,000 mL IV lenta y ácido tranexámico 1 g IV antes de 3 h.",
            ),
            (
                "ECLAMPSIA/MGSO4",
                "Crisis hipertensiva y ajuste renal estricto",
                "Labetalol, hidralazina o nifedipino agudo. Sulfato de magnesio ajustado si Cr >1.1 mg/dL o uresis <30 mL/h; antídoto: gluconato de calcio 1 g IV.",
            ),
            (
                "EMBOLIA LÍQUIDO",
                "Sospecha clínica súbita sin espera de pruebas",
                "Colapso respiratorio, choque distributivo-cardiogénico y coagulopatía aguda intraparto o posparto. Soporte ventilatorio, vasopresores y transfusión 1:1:1.",
            ),
            (
                "PARO MATERNO",
                "Desplazamiento izquierdo y cesárea a 4 min",
                "Compresiones firmes, desplazamiento uterino izquierdo manual continuo, accesos supradiafragmáticos y parto reanimador si no hay retorno en 4 minutos.",
            ),
        ],
        nota="En Código Mater asigna roles visibles, comunicación en circuito cerrado y un registrador exclusivo de tiempos, fármacos y pérdidas cuantificadas.",
    )
    write_clinical_svg(
        "gyo-r2-b7-svg-cesarea-iterativa-desgarro",
        "Desgarro uterino y cesárea iterativa compleja",
        "Adherencias pélvicas · Protección vesical · Extensión de histerotomía · Espectro acreta",
        [
            (
                "ABDOMEN HOSTIL",
                "Incisión estratégica y lisis cortante segura",
                "Planea entrada alta si sospechas vejiga ascendida o asas fijas. Prefiere disección con tijera fría bajo visión directa evitando energía cerca de intestino.",
            ),
            (
                "PLICA VESICAL",
                "Identificación antes de trazar histerotomía",
                "Diseca el repliegue vesicouterino en sentido lateral a medial si el centro está fusionado; ante duda llena vejiga retrógradamente por sonda Foley.",
            ),
            (
                "DESGARRO",
                "Extensión lateral en T, J o hacia ligamento ancho",
                "Asegura primero el vértice distal sin pinzar a ciegas por riesgo ureteral. Descarta hematoma retroperitoneal, lesión arterial uterina o daño vesical.",
            ),
            (
                "HEMORRAGIA/PAS",
                "Escalamiento ordenado y alerta de acreción",
                "Evita despegar a la fuerza placenta adherida; cuantifica pérdida, aplica oxitocina 20–40 UI/1,000 mL lenta y activa transfusión temprana.",
            ),
        ],
        nota="Anticipa la cesárea iterativa desde el ultrasonido prenatal: localiza cicatriz previa, relación placentaria y prepara hemoderivados antes de incidir.",
    )
    write_clinical_svg(
        "gyo-r2-b7-svg-metodologia-tesis-r2",
        "Metodología de la investigación y protocolo de tesis",
        "Pregunta PICO · Diseño de estudios · Tamaño muestral y bioestadística · Comités de ética",
        [
            (
                "PICO Y DISEÑO",
                "Alineación entre pregunta y arquitectura",
                "Transversal mide prevalencia; casos y controles analiza eventos raros; cohorte estima incidencia y riesgo relativo; ensayo aleatorizado prueba eficacia.",
            ),
            (
                "SESGOS Y ERROR",
                "Control de confusión y validez interna",
                "Identifica sesgo de selección, medición y memoria. Distingue error alfa (falso positivo, p <0.05) de error beta (falso negativo) con poder >=80 %.",
            ),
            (
                "ESTADÍSTICA",
                "Elección correcta según variable y distribución",
                "Media y t de Student para datos normales; mediana y U de Mann-Whitney si son asimétricos; chi cuadrada o Fisher para proporciones y regresión logística.",
            ),
            (
                "ÉTICA Y REPORTE",
                "Comités, Helsinki 2024 y guías EQUATOR",
                "Dictamen obligatorio de Investigación, Ética y Bioseguridad antes de reclutar; consentimiento informado y listas STROBE, CONSORT o PRISMA según diseño.",
            ),
        ],
        nota="En población obstétrica verifica siempre protección de sujetos vulnerables, privacidad de datos (NOM-004) y autorización institucional antes del primer caso.",
    )
    write_clinical_svg(
        "gyo-r2-b7-svg-bioetica-reproduccion",
        "Bioética en reproducción y embarazo",
        "Autonomía · Marco jurídico mexicano ILE · NOM-046 · Límites de objeción de conciencia",
        [
            (
                "PRINCIPIOS",
                "Equilibrio entre autonomía y beneficencia",
                "Toda mujer o persona gestante capaz decide sobre su cuerpo tras información clara, sin coerción ni juicios morales, resguardando confidencialidad clínica.",
            ),
            (
                "MARCO SCJN",
                "Criterios vigentes sobre despenalización",
                "AI 148/2017 prohibió criminalizar absolutamente el aborto; AR 267/2023 impactó el ámbito federal. Verifica siempre el código estatal aplicable vigente.",
            ),
            (
                "NOM-046",
                "Interrupción por violación sin denuncia previa",
                "Procede mediante solicitud escrita bajo protesta de decir verdad y evaluación médica, sin exigir averiguación penal; menores de 12 años con tutor legal.",
            ),
            (
                "OBJECIÓN",
                "Individual, limitada y con derivación oportuna",
                "AI 54/2018 exige límites claros: nunca es institucional, jamás aplica en urgencia o riesgo vital y no exime de informar con verdad ni referir a tiempo.",
            ),
        ],
        nota="Documenta en expediente consentimiento informado, edad gestacional, atención respetuosa y canalización efectiva; el silencio o retraso vulnera derechos.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b7-complicaciones-quirurgicas-tempranas",
            "numero": 1,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Complicaciones quirúrgicas ginecoobstétricas tempranas",
            "subtitulo": "Reconocimiento y reparación intraoperatoria de lesión vesical, ureteral e intestinal, control escalonado de hemorragia pélvica y detección temprana de sepsis posquirúrgica bajo estándares internacionales vigentes",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Anatomía de riesgo en pelvis quirúrgica, reparación de vejiga en dos planos, sitios críticos del uréter y cistoscopía, lesiones intestinales mecánicas vs térmicas, hemostasia retroperitoneal y sepsis posoperatoria",
            "preguntaInicial": "Durante una histerectomía abdominal difícil por endometriosis profunda notas salida súbita de líquido claro amarillento sobre el piso pélvico y sangrado venoso persistente en la fosa obturatriz izquierda: ¿cómo confirmas de inmediato si existe lesión vesical o ureteral, qué conducta evita agravar el daño y cuál es el plan de vigilancia posoperatoria si la paciente desarrolla fiebre e hipotensión a las 36 horas?",
            "resumen": {
                "intro": "A medida que el residente de segundo año participa activamente en cesáreas complejas, miomectomías e histerectomías, prevenir y reconocer complicaciones intraoperatorias se vuelve esencial. Evitar fístulas urogenitales, peritonitis fecaloide o choque hemorrágico depende de advertir el daño durante la cirugía, respetar la anatomía retroperitoneal antes de pinzar y activar sin demora el protocolo de sepsis o transfusión ante cualquier desviación posoperatoria.",
                "secciones": [
                    {
                        "titulo": "Lesión vesical intraoperatoria: prevención, diagnóstico y reparación",
                        "rotulos": [
                            "Factores de riesgo y prevención anatómica",
                            "Signos directos y prueba retrógrada",
                            "Reparación estanca en dos planos",
                            "Vigilancia con sonda y criterios urológicos",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b7-svg-complicaciones-qx",
                            "Mapa rápido de complicaciones quirúrgicas tempranas: vejiga, uréter, intestino, hemorragia pélvica y sepsis posoperatoria.",
                        ),
                        "puntos": [
                            "La vejiga es el órgano vecino lesionado con mayor frecuencia en cirugía ginecoobstétrica por su cercanía al segmento uterino y la cúpula vaginal. El riesgo aumenta con cesáreas previas, adherencias, endometriosis, miomas cervicales y falta de vaciamiento previo. Sonda Foley continua, disección fría en plano avascular y tracción suave previenen el desgarro accidental.",
                            "El diagnóstico intraoperatorio se sospecha ante líquido claro en el campo, mucosa rugosa visible, exposición del globo de Foley o hematuria súbita. Cuando existe duda, instilar retrógradamente 200 a 300 mililitros de solución salina con azul de metileno o leche estéril revela fugas mínimas que pasarían inadvertidas.",
                            "Las punciones menores de 2 milímetros pueden manejarse con drenaje vesical continuo; los defectos totales en el domo exigen cierre inmediato en dos planos con sutura absorbible sintética (poliglactina o polidioxanona 3-0), evitando material no absorbible expuesto, con primer plano estanco y segundo seromuscular imbricante. Al terminar se comprueba hermeticidad.",
                            "Antes de suturar se inspeccionan trígono y meatos ureterales; toda lesión a menos de 1 a 2 centímetros del trígono, cuello vesical o extensa exige interconsulta urológica inmediata para descartar daño ureteral o colocar catéteres doble J. Tras reparar el domo se mantiene Foley 7 a 14 días, frecuentemente con cistografía previa al retiro.",
                        ],
                    },
                    {
                        "titulo": "Lesión ureteral ginecoobstétrica y cistoscopía diagnóstica",
                        "rotulos": [
                            "Tres sitios anatómicos de vulnerabilidad",
                            "Mecanismos mecánicos y térmicos ocultos",
                            "Diagnóstico intraoperatorio con cistoscopía",
                            "Manejo según altura y grado de lesión",
                        ],
                        "puntos": [
                            "Las lesiones ureterales predominan en tres estrechos clásicos: borde pélvico junto al ligamento infundibulopélvico, cruce inferior a la arteria uterina y ángulo anterolateral de la cúpula vaginal durante hemostasia cervical baja. Visualizar directamente el peristaltismo retroperitoneal sigue siendo la mejor profilaxis.",
                            "Abarcan acodamiento por sutura, ligadura, aplastamiento, laceración, transección y necrosis térmica por energía bipolar o ultrasónica a menos de cinco milímetros. Como el daño térmico tarda días en esfacelarse, muchas lesiones debutan entre los días cinco y catorce con dolor lumbar, fiebre, íleo o salida acuosa vaginal.",
                            "Ante cualquier sospecha tras cirugías complejas, la cistoscopía transoperatoria con fluoresceína sódica intravenosa o fenazopiridina preoperatoria confirma chorro urinario bilateral antes de cerrar. Un chorro ausente o débil obliga a explorar el trayecto ureteral y pasar guía retrógrada para diferenciar acodamiento de transección.",
                            "El manejo depende del mecanismo y segmento: retirar una sutura compresiva sin necrosis suele resolver el acodamiento; un aplastamiento leve requiere stent doble J por 4 a 6 semanas. Las transecciones distales se reparan con reimplante ureteroneocistostomía; las medias o altas requieren anastomosis término-terminal espatulada o colgajo de Boari por urología.",
                        ],
                        "ejercicio": {
                            "pregunta": "Al concluir una histerectomía por miomatosis cervical izquierda observas sangrado en el ángulo vaginal y colocas una sutura profunda; realizas cistoscopía de control y detectas chorro vigoroso derecho pero ausencia total de salida por el meato izquierdo. ¿Qué haces antes de cerrar la pared?",
                            "respuesta": "No cerrar ni adoptar conducta expectante: retirar primero la sutura del ángulo vaginal izquierdo y repetir la cistoscopía. Si el chorro retorna íntegro sin fuga, observar y valorar stent según sospecha de lesión por aplastamiento; si persiste obstrucción o se confirma transección, convocar a urología para exploración abierta y reparación inmediata.",
                        },
                    },
                    {
                        "titulo": "Lesión intestinal mecánica y térmica en el campo pélvico",
                        "rotulos": [
                            "Riesgo en entrada abdominal y adherenciolisis",
                            "Clasificación: serosa, enterotomía y desvascularización",
                            "Principios de reparación según segmento",
                            "Peligro de la lesión térmica diferida",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Enfoque perioperatorio integral de riesgo, vigilancia temprana de estabilidad hemodinámica y detección oportuna de eventos adversos tras cirugía mayor.",
                        ),
                        "puntos": [
                            "El intestino delgado y el rectosigmoide se lesionan principalmente durante el ingreso a la cavidad en pacientes con múltiples laparotomías previas, al colocar trócares laparoscópicos o al liberar adherencias densas del fondo de saco de Douglas. Una entrada prudente en sitio alejado de cicatrices antiguas, la exposición ordenada con iluminación óptima y la lisis cortante pegada al órgano ginecológico disminuyen drásticamente el riesgo de perforación desapercibida.",
                            "Ante toda manipulación intestinal compleja es imperativo inspeccionar meticulosamente el segmento comprometido en busca de laceraciones serosas superficiales, enterotomías de espesor total con salida de contenido entérico, zonas de desvascularización mesentérica o halos blanquecinos por contacto térmico. En sospecha de lesión rectal baja, la prueba neumática sumergiendo la pelvis en solución salina e insuflando aire por vía rectal confirma fugas mediante burbujeo visible.",
                            "Una laceración serosa pequeña sin exposición mucosa suele reforzarse con puntos seromusculares separados (Lembert) usando sutura absorbible o seda fina 3-0. Una enterotomía lineal limpia de intestino delgado que ocupe menos de la mitad de la circunferencia puede repararse en dirección transversal al eje intestinal —para evitar estenosis— en dos planos con apoyo de cirugía general. En lesiones colónicas extensas, contaminadas o con daño mesentérico se valora resección con anastomosis primaria o derivación según estabilidad.",
                            "La lesión térmica inadvertida constituye la complicación más traicionera del quirófano ginecológico: la quemadura puede lucir inicialmente intacta y perforarse de 48 horas a 10 días después, produciendo peritonitis fulminante con escasa fiebre en etapas iniciales. Ante blanqueamiento seroso dudoso mayor de cinco milímetros, la conducta segura es solicitar evaluación por cirugía general para resección segmentaria o sutura de refuerzo, y advertir claramente signos de alarma al egreso.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la disección de una adherencia entre el recto y la cara posterior uterina provocas una pequeña fuga de aire confirmada con prueba neumática, en una paciente con preparación intestinal incompleta y sin choque. ¿Cuál es la conducta apropiada?",
                            "respuesta": "Solicitar valoración inmediata por cirugía general o coloproctología en el mismo acto operatorio, irrigar abundantemente, iniciar antibiótico de amplio espectro con cobertura para anaerobios y realizar reparación primaria en dos planos o valorar derivación según tamaño, grado de contaminación y vascularidad del borde.",
                        },
                    },
                    {
                        "titulo": "Hemorragia pélvica intraoperatoria y posquirúrgica temprana",
                        "rotulos": [
                            "Control inmediato y prohibición de pinzado ciego",
                            "Identificación de lechos arteriales y venosos",
                            "Protocolo transfusional y vigilancia de hematoma",
                            "Reintervención frente a embolización selectiva",
                        ],
                        "puntos": [
                            "Frente a un sangrado pélvico agudo durante la intervención o en la recuperación posanestésica, el primer reflejo técnico no es pinzar frenéticamente tejido retroperitoneal: esa maniobra lesiona uréteres, vasos ilíacos y plexos nerviosos. La secuencia correcta consiste en aplicar compresión directa sostenida con compresa húmeda por tres a cinco minutos, avisar al anestesiólogo, solicitar hemoderivados, optimizar exposición y aspirar puntualmente para visualizar con exactitud el vaso responsable.",
                            "En hemorragia arterial retroperitoneal se diseca el espacio pararrectal o paravesical para identificar la arteria ilíaca interna y el uréter antes de ligar pedículos o colocar clips vasculares. Los sangrados venosos difusos del lecho presacro o plexo parametrial rara vez ceden con pinzas convencionales; responden mejor a compresión prolongada, hemostáticos tópicos (matriz de gelatina con trombina o celulosa oxidada), suturas en ocho superficiales cuidadosas y, si es refractario, empaquetamiento pélvico de control de daños.",
                            "En el posoperatorio temprano, una taquicardia progresiva, hipotensión ortostática, oliguria menor a 0.5 mililitros por kilogramo por hora, caída seriada de hemoglobina o dolor pélvico desproporcionado sugieren hemoperitoneo o hematoma retroperitoneal activo aun sin sangrado vaginal visible. El manejo debe alinear la vigilancia con principios de cuantificación de pérdidas y metas tempranas de reanimación balanceada (concentrados eritrocitarios, plasma fresco congelado, plaquetas y ácido tranexámico 1 gramo intravenoso si sangrado activo obstétrico en menos de 3 horas).",
                            "Cuando se confirma hematoma pélvico en expansión o inestabilidad hemodinámica pese a reposición de volumen, la reexploración quirúrgica urgente o la embolización arterial selectiva por radiología intervencionista (si el centro dispone del recurso y la paciente tolera el traslado vigilado) detienen la progresión. En contraste, los hematomas pequeños de cúpula o pared abdominal hemodinámicamente estables y sin signos de infección pueden vigilarse estrechamente con biometría seriada y ultrasonido.",
                        ],
                    },
                    {
                        "titulo": "Infección del sitio quirúrgico, endometritis y fascitis necrotizante",
                        "rotulos": [
                            "Regla mnemotécnica de fiebre posoperatoria",
                            "Endometritis poscesárea e infección de herida",
                            "Sospecha clínica de fascitis necrotizante",
                            "Prevención basada en profilaxis ACOG PB 199",
                        ],
                        "puntos": [
                            "La fiebre temprana dentro de las primeras 24 horas suele obedecer a respuesta inflamatoria quirúrgica o atelectasia pulmonar leve; a partir de las 48 a 72 horas predominan infecciones de vías urinarias, endometritis poscesárea e infección del sitio quirúrgico; y después del quinto día se consideran abscesos pélvicos, tromboflebitis séptica pélvica y tromboembolia venosa. Sin embargo, cualquier pico febril acompañado de taquicardia desproporcionada o confusión exige descartar sepsis de inmediato.",
                            "La endometritis posparto o poscesárea se diagnostica clínicamente con fiebre mayor o igual a 38 grados Celsius, hipersensibilidad uterina marcada, subinvolución y loquios fétidos. El tratamiento estándar consiste en clindamicina más gentamicina intravenosa (o esquemas equivalentes de amplio espectro frente a polimicrobianos anaerobios y bacilos gramnegativos) hasta completar 24 a 48 horas afebril con mejoría clínica; la falta de respuesta a las 48 horas obliga a buscar absceso, restos o tromboflebitis séptica mediante tomografía.",
                            "La fascitis necrotizante es una urgencia letal que puede aparecer tras cesárea, histerectomía o episiotomía. Sus datos de alarma incluyen dolor exquisito fuera de proporción respecto al aspecto cutáneo, edema indurado leñoso, eritema violáceo que avanza con rapidez (marcar los bordes con tinta cada hora), flictenas hemorrágicas, crepitación subcutánea y deterioro hemodinámico. Jamás se espera confirmación tomográfica para intervenir: requiere antibióticos inmediatos y desbridamiento quirúrgico radical urgente.",
                            "La mejor estrategia contra la morbilidad infecciosa es preventiva según ACOG Practice Bulletin 199: administrar cefazolina intravenosa ajustada al peso dentro de los 60 minutos previos a la incisión cutánea (añadiendo azitromicina en cesárea no electiva o tras trabajo de parto/ruptura de membranas), preparar piel con clorhexidina alcohólica, realizar antisepsia vaginal precesárea, evitar rasurado con navaja y mantener normotermia y control glucémico perioperatorios.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 29 años con obesidad y diabetes cursa su segundo día poscesárea urgente con dolor lacerante en la herida quirúrgica, induración extensa, borde violáceo que avanzó cuatro centímetros en dos horas y taquicardia de 128 latidos por minuto. ¿Cuál es la prioridad?",
                            "respuesta": "Sospechar fascitis necrotizante, activar reanimación hemodinámica, tomar hemocultivos sin retrasar antibióticos empíricos de amplio espectro (cobertura para cocos grampositivos, gramnegativos, anaerobios y antitoxina con clindamicina) y pasar de urgencia a quirófano para exploración y desbridamiento quirúrgico amplio inmediato.",
                        },
                    },
                    {
                        "titulo": "Sepsis posquirúrgica obstétrica y paquete de respuesta inmediata",
                        "rotulos": [
                            "Reconocimiento sin depender exclusivamente de fiebre",
                            "Cultivos, lactato y antibióticos en menos de 1 hora",
                            "Reanimación con bolo de 1–2 L y norepinefrina",
                            "Control oportuno del foco infeccioso",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Fisiopatología de la sepsis y lesión endotelial: fuga capilar, hipoperfusión tisular y fundamentos de la reanimación oportuna en la primera hora.",
                        ),
                        "puntos": [
                            "De acuerdo con SMFM Consult Series 47, la sepsis y el choque séptico durante el embarazo y el puerperio constituyen emergencias médicas que exigen intervención inmediata. La disfunción orgánica inexplicable ante un proceso infeccioso —taquipnea, hipotensión, alteración mental, oliguria, trombocitopenia, hiperbilirrubinemia o elevación de creatinina— debe disparar la sospecha de sepsis aun en ausencia de fiebre, pues los cambios fisiológicos obstétricos e incluso la hipotermia en infecciones graves enmascaran la presentación clásica.",
                            "La primera hora define la supervivencia materna: se obtienen hemocultivos periféricos y cultivos dirigidos (orina, exudado quirúrgico, endometrio o drenaje) junto con lactato sérico, biometría hemática, química sanguínea, pruebas hepáticas y coagulación, sin permitir jamás que la espera del laboratorio retrase el antibiótico empírico intravenoso de amplio espectro. Cada hora de demora antimicrobiana en choque séptico incrementa de forma sustancial la mortalidad.",
                            "En sepsis obstétrica complicada con hipotensión o sospecha de hipoperfusión tisular (por ejemplo, lactato mayor o igual a 2 mmol/L), se recomienda la administración temprana de un bolo de 1 a 2 litros de cristaloides balanceados intravenosos, reevaluando clínicamente la respuesta pulmonar y hemodinámica para prevenir edema agudo. Si la presión arterial media permanece por debajo de 65 milímetros de mercurio o persiste hipoperfusión tras líquidos, la norepinefrina constituye el vasopresor de primera elección.",
                            "La estabilización antimicrobiana fracasa si no se erradica el origen microbiológico: el control temprano del foco incluye drenaje percutáneo o quirúrgico de abscesos pélvicos, evacuación de restos retenidos infectados, desbridamiento de herida necrotizante o histerectomía en endometritis gangrenosa refractaria. Cuando la sepsis ocurre en una paciente aún embarazada, SMFM recalca que el parto no se realiza por la sola presencia de sepsis, sino siguiendo indicaciones obstétricas habituales.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz diagnóstica de complicaciones quirúrgicas tempranas en GyO",
                    "columnas": ["Complicación", "Clínica o señal clave", "Acción inmediata prioritaria"],
                    "filas": [
                        ["Lesión vesical", "Orina clara en campo, mucosa visible, hematuria", "Prueba retrógrada; cierre en 2 planos + Foley 7–14 d"],
                        ["Lesión ureteral", "Falta de chorro en cistoscopía o dolor lumbar/fístula", "Liberar sutura; stent doble J o reimplante por urología"],
                        ["Lesión intestinal", "Contenido entérico, burbujeo rectal o escara blanca", "Reparación 2 planos o resección con cirugía general"],
                        ["Hemorragia pélvica", "Taquicardia, oliguria, caída de Hb, masa expansiva", "Compresión directa, transfusión balanceada, reexplorar/embolizar"],
                        ["Sepsis / fascitis", "Disfunción orgánica ± fiebre o dolor desproporcionado", "Bolo 1–2 L, antibiótico <1 h, norepinefrina y control de foco"],
                    ],
                },
                "banderas_rojas": [
                    "Pinzar o electrocoagular a ciegas en un charco de sangre retroperitoneal sin aislar el uréter y los vasos ilíacos.",
                    "Dar por normal una histerectomía compleja con duda ureteral sin efectuar cistoscopía diagnóstica para confirmar chorro bilateral.",
                    "Minimizar una quemadura térmica blanquecina en intestino delgado o rectosigmoide sin reforzarla ni documentar vigilancia estrecha.",
                    "Atribuir a «ansiedad o dolor normal» la taquicardia persistente posoperatoria mayor a 110 latidos por minuto con oliguria o descenso tensional.",
                    "Retrasar antibióticos intravenosos o desbridamiento quirúrgico en sospecha de fascitis necrotizante esperando una tomografía confirmatoria.",
                ],
                "perlas": [
                    "Una lesión vesical advertida y cerrada en dos planos en el mismo acto operatorio suele curar sin fístula; la inadvertida condiciona reoperación y morbilidad mayor.",
                    "La prueba retrógrada de vejiga y la prueba neumática rectal son maniobras rápidas de bajo costo que confirman integridad antes de cerrar abdomen.",
                    "Ante lesión térmica intestinal sin perforación inmediata, el pico de peritonitis ocurre entre los días dos y diez: prevén siempre en el quirófano.",
                    "En hemorragia retroperitoneal primero comprime y expón anatomía; solo entonces aplica hemostasia dirigida evitando desastres ureterales.",
                    "Recuerda SMFM 47 en sepsis obstétrica: antibióticos de amplio espectro en menos de 1 hora, bolo inicial de 1–2 L de cristaloides y norepinefrina si persiste hipotensión.",
                    "La profilaxis con cefazolina ajustada al peso más azitromicina en cesárea no electiva reduce drásticamente endometritis e infección de herida quirúrgica.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el bloque siete de Ginecología y Obstetricia R2 revisando las complicaciones quirúrgicas tempranas. Reconocer una lesión visceral en el quirófano y frenar una sepsis o hemorragia posoperatoria a tiempo marca la diferencia entre una recuperación plena y un desenlace grave.",
                "puentes": [
                    "Empecemos con la lesión vesical: cómo prevenirla, comprobarla de manera retrógrada y cerrarla en dos planos respetando el trígono.",
                    "Revisemos ahora los tres sitios críticos donde se lesiona el uréter y el valor indispensable de la cistoscopía transoperatoria.",
                    "Pasemos a las lesiones intestinales mecánicas y a las quemaduras térmicas tardías, las más traicioneras de la cirugía pélvica.",
                    "Veamos el algoritmo seguro para controlar la hemorragia pélvica sin pinzar jamás a ciegas en el retroperitoneo.",
                    "Analicemos la fiebre posoperatoria, la endometritis poscesárea y las señales letales de la fascitis necrotizante.",
                    "Cerremos con el protocolo de sepsis obstétrica basado en SMFM 47: detección precoz, antibióticos en la primera hora, bolo de 1 a 2 litros y control del foco.",
                ],
                "cierre": "Mira siempre los planos antes de cortar, comprueba integridad antes de cerrar y reacciona con precisión ante cualquier taquicardia, oliguria o dolor fuera de proporción en el posoperatorio.",
            },
            "tarjetas": [
                card("En cirugía ginecoobstétrica temprana, ¿cuáles son los dos planos estándar de reparación de una lesión vesical de espesor total en el domo?", "Sutura continua o puntos con material absorbible sintético (poliglactina o polidioxanona 3-0) en primer plano estanco y segundo plano seromuscular imbricante, comprobando ausencia de fuga con solución retrógrada y Foley por 7–14 días."),
                card("¿Qué estructura vesical anatómica obliga a interconsulta urológica inmediata si una lesión iatrogénica queda a menos de 1–2 cm de distancia?", "El trígono vesical y los meatos ureterales, por alto riesgo de lesión u obstrucción ureteral concomitante que puede exigir colocación de catéteres doble J o reimplante."),
                card("¿Cuáles son los tres sitios anatómicos clásicos de mayor vulnerabilidad para lesión ureteral en cirugía ginecológica?", "El borde pélvico junto al ligamento infundibulopélvico, el cruce inferior a la arteria uterina (ligamento cardinal) y el ángulo anterolateral de la cúpula vaginal."),
                card("¿Por qué las lesiones ureterales o intestinales por energía térmica suelen debutar días después de la intervención quirúrgica ginecológica?", "Porque la coagulación térmica produce necrosis isquémica progresiva que se esfacela y perfora entre 48 horas y 10–14 días después, aunque la serosa luciera intacta al finalizar la cirugía."),
                card("Durante una cistoscopía transoperatoria de seguridad tras histerectomía difícil, ¿qué hallazgo confirma permeabilidad ureteral bilateral?", "Observación directa de chorro urinario vigoroso y simétrico saliendo por ambos meatos ureterales, habitualmente facilitado con fluoresceína intravenosa o fenazopiridina preoperatoria."),
                card("¿En qué dirección geométrica debe cerrarse una enterotomía lineal limpia de intestino delgado menor al 50 % de la circunferencia y por qué?", "En dirección transversal respecto al eje longitudinal del asa intestinal en dos planos, con el fin de evitar estenosis luminal posoperatoria."),
                card("¿Qué maniobra diagnóstica intraoperatoria confirma una lesión oculta en la pared anterior del rectosigmoide durante cirugía por endometriosis profunda?", "La prueba neumática rectal: llenar la pelvis con solución salina tibia e insuflar aire suave por el recto para detectar burbujeo en el sitio de perforación."),
                card("Ante una hemorragia pélvica retroperitoneal súbita en quirófano, ¿cuál es el primer paso seguro antes de usar pinzas o energía?", "Aplicar compresión directa sostenida con compresa húmeda por 3–5 minutos, alertar a anestesiología, aspirar selectivamente e identificar uréter y vasos ilíacos antes de cualquier ligadura."),
                card("¿Qué antibiótico adicional a cefazolina recomienda ACOG Practice Bulletin 199 en cesárea no electiva o tras ruptura de membranas para reducir endometritis?", "Azitromicina intravenosa profiláctica agregada a cefazolina ajustada al peso dentro de los 60 minutos previos a la incisión cutánea."),
                card("¿Cuál es el dato clínico más alarmante que distingue precozmente una fascitis necrotizante poscesárea de una celulitis superficial?", "Dolor desproporcionadamente intenso fuera de relación con el aspecto cutáneo inicial, acompañado de edema leñoso, avance rápido de eritema violáceo o crepitación y deterioro hemodinámico."),
                card("Según SMFM Consult Series 47, ¿qué volumen inicial de cristaloides intravenosos se recomienda ante sepsis obstétrica con hipotensión o hipoperfusión?", "Administración temprana de un bolo de 1 a 2 litros de solución cristaloide intravenosa, reevaluando estrechamente perfusión y tolerancia pulmonar."),
                card("En el choque séptico obstétrico posquirúrgico que no responde a cristaloides, ¿cuál es el vasopresor de primera línea y en qué plazo deben darse antibióticos?", "Norepinefrina como vasopresor de primera elección, habiendo iniciado antibióticos empíricos de amplio espectro intravenosos idealmente dentro de la primera hora del reconocimiento."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Durante una histerectomía abdominal por múltiples miomas cervicales notas líquido claro en el campo y visualizas una apertura limpia de 2 cm en el domo vesical alejada del trígono. ¿Cuál es la conducta quirúrgica correcta?",
                    [
                        ("Colocar únicamente una grapa metálica permanente sobre la mucosa y retirar la sonda Foley en el posoperatorio inmediato", False, "Las grapas metálicas no absorbibles dentro de la vejiga generan litiasis e infección crónica y retirar la sonda favorece dehiscencia."),
                        ("Cerrar de inmediato en dos planos con sutura absorbible sintética 3-0, comprobar estanqueidad con instilación retrógrada y mantener sonda Foley 7–14 días", True, "Exacto: el cierre estanco en dos planos con material absorbible y drenaje vesical continuo protege la cicatrización y minimiza fístulas."),
                        ("Dejar drenaje abdominal abierto sin suturar la vejiga para que cierre por segunda intención", False, "Un defecto de 2 cm no debe dejarse abierto por riesgo elevado de urinoma, peritonitis química y fístula vesicovaginal."),
                        ("Diferir la reparación tres semanas hasta programar una laparoscopía urológica electiva", False, "Retrasar la reparación de una lesión advertida en el mismo acto incrementa drásticamente morbilidad e infección."),
                    ],
                ),
                preg(
                    2,
                    "Al realizar cistoscopía de verificación al final de una histerectomía compleja detectas chorro urinario adecuado derecho y ausencia completa de salida por el meato ureteral izquierdo. ¿Cuál es el siguiente paso?",
                    [
                        ("Concluir la cirugía y pedir ultrasonido renal en seis meses si aparece dolor lumbar", False, "Egresar con sospecha de obstrucción ureteral condiciona pérdida funcional renal, urinoma y fístula ureterovaginal."),
                        ("Administrar únicamente un diurético de asa y cerrar la aponeurosis abdominal sin explorar", False, "El diurético no destapa una ligadura o acodamiento mecánico en el ángulo vaginal."),
                        ("Liberar primero suturas sospechosas del ángulo vaginal izquierdo y repetir cistoscopía; si persiste obstrucción, explorar el uréter con urología", True, "Correcto: muchas obstrucciones inmediatas ceden al retirar la sutura del ángulo, y si persiste el defecto se resuelve de inmediato con urología."),
                        ("Ligar también el uréter derecho para balancear la presión hidrostática bilateral", False, "Conducta totalmente errónea que provocaría anuria e insuficiencia renal aguda inmediata."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente de 38 años sometida a resección de foco endometriósico pélvico profundo hace seis días acude con dolor abdominal difuso, distensión, taquicardia de 124 latidos por minuto y leucocitosis con bandas. ¿Qué complicación tardía debes descartar prioritariamente?",
                    [
                        ("Fiebre por atelectasia pulmonar leve posoperatoria sin importancia", False, "La atelectasia ocurre en las primeras 24–48 horas y no produce dolor peritoneal difuso ni taquicardia progresiva al sexto día."),
                        ("Reacción fisiológica esperada por reabsorción de sutura subcutánea", False, "El dolor difuso y la respuesta inflamatoria sistémica indican patología intraabdominal grave, no cicatrización normal."),
                        ("Alergia tardía a la clorhexidina empleada para preparar la piel", False, "Las reacciones cutáneas tópicas no causan distensión abdominal ni leucocitosis con desviación a la izquierda."),
                        ("Perforación intestinal tardía por lesión térmica inadvertida durante la disección", True, "Exacto: el daño térmico intestinal suele debutar entre los días 2 y 10 con necrosis diferida y peritonitis química o fecaloide."),
                    ],
                ),
                preg(
                    4,
                    "Durante la lisis de adherencias tras tres cesáreas previas se produce una enterotomía lineal limpia de 1.5 cm en íleon sin contaminación extensa ni daño mesentérico. ¿Cuál es el principio técnico correcto de reparación?",
                    [
                        ("Cerrar en sentido transversal al eje del asa en dos planos para preservar la luz intestinal", True, "Correcto: la sutura transversal previene el estrechamiento luminal y debe realizarse en conjunto con cirugía general si excede experiencia propia."),
                        ("Cerrar longitudinalmente apretando al máximo la mucosa para acortar el asa", False, "Un cierre longitudinal sobre un defecto transversal o amplio favorece estenosis y obstrucción intestinal."),
                        ("Dejar sin sutura colocando únicamente un parche de celulosa oxidada hemostática", False, "Los agentes hemostáticos no sellan perforaciones de espesor total del tubo digestivo."),
                        ("Realizar ileostomía obligatoria en todas las enterotomías puntiformes limpias de intestino delgado", False, "Las lesiones limpias pequeñas y estables de intestino delgado suelen repararse primariamente sin requerir estoma."),
                    ],
                ),
                preg(
                    5,
                    "En una cesárea iterativa surge sangrado venoso y arterial profuso cerca de la pared lateral pélvica izquierda. ¿Qué acción inicial está estrictamente contraindicada?",
                    [
                        ("Aplicar compresión directa sostenida con compresas húmedas mientras se pide ayuda y sangre", False, "La compresión directa es precisamente la primera maniobra segura para estabilizar el campo."),
                        ("Colocar múltiples pinzas hemostáticas profundas a ciegas en el retroperitoneo sanguinolento", True, "Exacto: pinzar a ciegas en la pelvis lateral lesiona el uréter, los vasos ilíacos y los plexos nerviosos convirtiendo el sangrado en un desastre."),
                        ("Identificar el trayecto ureteral y los vasos ilíacos tras aspirar selectivamente", False, "Reconocer anatomía retroperitoneal antes de ligar protege órganos vecinos críticos."),
                        ("Avisar a anestesiología y preparar concentrados eritrocitarios, plasma y ácido tranexámico si procede", False, "La alerta temprana y coordinación hemostática son medidas esenciales de seguridad."),
                    ],
                ),
                preg(
                    6,
                    "A las 72 horas de una cesárea no electiva por trabajo de parto detenido, una paciente presenta temperatura de 38.6 °C, dolor intenso a la palpación uterina, subinvolución y loquios fétidos. ¿Cuál es el esquema antibiótico clásico de primera línea?",
                    [
                        ("Cefalexina oral ambulatoria durante cinco días con antipirético", False, "La endometritis poscesárea requiere antibióticos parenterales de amplio espectro intrahospitalarios con cobertura anaerobia."),
                        ("Azitromicina en dosis única oral para profilaxis tardía", False, "Una dosis única profiláctica es insuficiente ante una infección polimicrobiana establecida."),
                        ("Clindamicina más gentamicina intravenosas (cobertura polimicrobiana y anaerobia)", True, "Correcto: el régimen parenteral de clindamicina y gentamicina es el estándar clásico para endometritis posparto hasta lograr 24–48 horas afebril con mejoría clínica."),
                        ("Vancomicina en monoterapia intravenosa sin cubrir gramnegativos ni anaerobios", False, "La endometritis es polimicrobiana; la monoterapia dirigida solo a grampositivos deja descubierto el espectro principal."),
                    ],
                ),
                preg(
                    7,
                    "En el segundo día poscesárea, una paciente con diabetes presenta dolor extremo fuera de proporción en la herida, induración leñosa, áreas cutáneas violáceas progresivas y taquicardia de 130 latidos por minuto. ¿Qué conducta salva su vida?",
                    [
                        ("Observar 24 horas con analgésicos opioides y aplicar compresas tibias locales", False, "Esperar frente a una fascitis necrotizante avanza la necrosis fascial y dispara la mortalidad."),
                        ("Iniciar antibióticos de amplio espectro de inmediato y realizar exploración con desbridamiento quirúrgico radical urgente", True, "Exacto: en sospecha clínica de fascitis necrotizante nunca se retrasa el quirófano por estudios de imagen; el desbridamiento precoz es decisivo."),
                        ("Retirar solo dos puntos cutáneos y citar en consulta externa en 72 horas", False, "El proceso destruye fascia profunda y tejido subcutáneo rápidamente; un drenaje mínimo superficial resulta fatal."),
                        ("Posponer cirugía hasta tener resultado definitivo de tomografía y cultivos a las 48 horas", False, "La tomografía jamás debe demorar el control quirúrgico ante deterioro hemodinámico y hallazgos cutáneos típicos."),
                    ],
                ),
                preg(
                    8,
                    "Según SMFM Consult Series 47, ¿cuál combinación resume la primera hora de manejo en una puérpera posquirúrgica con sepsis, hipotensión y sospecha de hipoperfusión orgánica?",
                    [
                        ("Esperar resultado de cultivos antes de iniciar antibióticos y restringir líquidos a 200 mL", False, "Esperar cultivos retrasa antimicrobianos vitales y la restricción severa perpetúa la hipoperfusión tisular."),
                        ("Iniciar dopamina en dosis baja renal y administrar diurético de asa temprano", False, "Ni dopamina renal ni furosemida temprana sustituyen a los líquidos ni a la norepinefrina en choque séptico."),
                        ("Administrar únicamente antipiréticos y repetir biometría en doce horas si no hay fiebre", False, "La sepsis obstétrica puede cursar sin fiebre y requiere manejo inmediato ante disfunción orgánica."),
                        ("Tomar cultivos y lactato, iniciar antibiótico de amplio espectro en menos de 1 h, bolo de 1–2 L de cristaloides y norepinefrina si persiste hipotensión", True, "Correcto: cumple exactamente las recomendaciones centrales de SMFM 47 para reducir mortalidad en sepsis y choque séptico obstétrico."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Lesión vesical y sepsis temprana tras histerectomía compleja",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Apoyas en una histerectomía abdominal por útero con adherencias firmes tras dos cesáreas previas. Al disecar el espacio vesicouterino notas salida súbita de líquido claro amarillento y alcanzas a ver el globo de la sonda Foley. ¿Cuál es la primera decisión correcta?",
                        "opciones": [
                            {"t": "Seguir ligando arterias uterinas y revisar la vejiga al final si persiste sangrado", "ok": False, "ir": "n1", "fb": "Avanzar con la disección sin delimitar la lesión arriesga desgarrar el trígono vesical y el uréter."},
                            {"t": "Detener la disección, definir bordes y distancia al trígono, completar la histerectomía protegiendo ambos uréteres y reparar la vejiga en dos planos absorbibles verificando estanqueidad", "ok": True, "ir": "n2", "fb": "Excelente criterio quirúrgico: identificas límites anatómicos, proteges trígono y reparas de forma estanca en el mismo acto operatorio."},
                            {"t": "Colocar cera ósea o gelatina hemostática encima del defecto sin suturar", "ok": False, "ir": "n1", "fb": "Los hemostáticos tópicos no sustituyen el cierre estanco de una lesión vesical de espesor total."},
                        ],
                    },
                    "n2": {
                        "texto": "El defecto quedaba en el domo a 4 cm del trígono; cerraste en dos planos con poliglactina 3-0 y probaste hermeticidad. Sin embargo, al concluir el cierre de la cúpula vaginal tuviste sangrado en el ángulo izquierdo y pusiste una sutura profunda. ¿Qué verificación adicional haces antes de cerrar pared abdominal?",
                        "opciones": [
                            {"t": "Ninguna, ya probaste el domo y el paciente es joven", "ok": False, "ir": "n2", "fb": "La sutura profunda en el ángulo vaginal izquierdo es uno de los sitios clásicos de ligadura ureteral inadvertida."},
                            {"t": "Pedir urografía excretora ambulatoria dentro de un mes", "ok": False, "ir": "n2", "fb": "Una obstrucción ureteral aguda debe detectarse antes de salir del quirófano, no semanas después."},
                            {"t": "Efectuar cistoscopía diagnóstica para confirmar integridad del trígono y chorro urinario bilateral vigoroso", "ok": True, "ir": "n3", "fb": "Precisión máxima: descartas tanto fuga vesical remanente como acodamiento o ligadura ureteral antes de cerrar."},
                        ],
                    },
                    "n3": {
                        "texto": "La cistoscopía mostró chorro bilateral simétrico y la paciente egresa a piso con sonda Foley permeable. Sin embargo, a las 40 horas posoperatorias presenta presión arterial 86/50 mmHg, frecuencia cardíaca 122 lpm, temperatura 37.9 °C, uresis 18 mL/h y lactato de 3.4 mmol/L. ¿Cuál es tu plan inmediato?",
                        "opciones": [
                            {"t": "Observar una hora más porque la temperatura no rebasa 38.0 °C y administrar solo paracetamol", "ok": False, "ir": "n3", "fb": "Error crítico: SMFM 47 enfatiza que la sepsis obstétrica se sospecha por disfunción orgánica e hipoperfusión aunque no exista fiebre alta."},
                            {"t": "Activar protocolo de sepsis: hemocultivos y urocultivo, antibióticos empíricos IV en menos de 1 h, bolo de 1–2 L de cristaloides, valorar descartar hemorragia o foco intraabdominal y norepinefrina si persiste hipotensión", "ok": True, "ir": "fin", "fb": "Manejo impecable: integraste reconocimiento temprano sin fiebre, reanimación SMFM 47 y búsqueda activa del foco quirúrgico."},
                            {"t": "Indicar furosemida IV y mantener líquidos a 40 mL/h para proteger el cierre vesical", "ok": False, "ir": "n3", "fb": "El diurético en choque agrava la hipovolemia y la hipoperfusión renal sin tratar la causa."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el manejo de complicaciones quirúrgicas tempranas: reparación vesical en dos planos, verificación ureteral por cistoscopía, detección de lesiones intestinales y activación oportuna de sepsis posoperatoria según SMFM 47.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 199 — Use of Prophylactic Antibiotics in Labor and Delivery", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/30137055/"},
                {"nombre": "SMFM Consult Series #47 — Sepsis During Pregnancy and the Puerperium", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30684460/"},
                {"nombre": "ACOG Clinical Guidance — Gynecology and Obstetric Surgery Standards", "anio": 2024, "url": "https://www.acog.org/clinical/clinical-guidance"},
                {"nombre": "WHO/FIGO/ICM Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://iris.who.int/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b7-reanimacion-obstetrica-codigo-mater",
            "numero": 2,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Reanimación obstétrica y trabajo en equipo en Código Mater",
            "subtitulo": "Activación estructurada del equipo de respuesta inmediata, manejo de hemorragia masiva bajo OMS/FIGO/ICM 2025, eclampsia y ajuste renal del sulfato de magnesio, embolia de líquido amniótico y paro cardíaco en embarazada con cesárea perimortem a los cuatro minutos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Roles de equipo en Código Mater, paquete de hemorragia masiva OMS/FIGO/ICM 2025 (300/500 mL, oxitocina lenta y TXA <3 h), eclampsia y MgSO4 renal, embolia de líquido amniótico y paro materno con desplazamiento izquierdo y parto reanimador a los 4 min",
            "preguntaInicial": "Se activa Código Mater en sala de labor por una primigesta de 36 semanas que colapsa súbitamente con cianosis, hipotensión grave y ausencia de pulso carotídeo dos minutos después de iniciar sangrado uterino profuso: ¿qué modificaciones inmediatas del soporte vital avanzado aplicas por el embarazo, quién ejecuta cada función crítica y en qué minuto decides iniciar la cesárea perimortem?",
            "resumen": {
                "intro": "Las emergencias obstétricas evolucionan en minutos e involucran simultáneamente a dos pacientes cuya fisiología condiciona cada intervención. El Código Mater organiza un equipo multidisciplinario ante hemorragia masiva, eclampsia grave, embolia de líquido amniótico y paro cardiorrespiratorio materno. Dominar las guías OMS/FIGO/ICM 2025, la toxicidad renal del sulfato de magnesio y el parto reanimador transforma la crisis en una respuesta ordenada que salva vidas.",
                "secciones": [
                    {
                        "titulo": "Arquitectura de Código Mater y comunicación en circuito cerrado",
                        "rotulos": [
                            "Activación temprana mediante alertas fisiológicas",
                            "Asignación clara de roles sin duplicidad",
                            "Comunicación cerrada y cronometraje visible",
                            "Debriefing clínico tras cada evento",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b7-svg-reanimacion-codigo-mater",
                            "Resumen de reanimación obstétrica: hemorragia OMS/FIGO/ICM 2025, eclampsia y MgSO4, embolia de líquido amniótico y paro cardíaco materno.",
                        ),
                        "puntos": [
                            "El Código Mater integra obstetricia, anestesiología, medicina crítica, neonatología, enfermería, banco de sangre y laboratorio ante deterioro agudo materno. Se activa con presión sistólica menor de 90 o mayor o igual a 160 mmHg, frecuencia cardíaca mayor de 120 o menor de 50 lpm, saturación inferior a 92 por ciento, alteración neurológica, convulsión, oliguria severa o sangrado de alarma.",
                            "Desde el primer minuto se asigna un líder que coordina sin enfrascarse en procedimientos, un operador de vía aérea, responsables de accesos e infusiones, un obstetra encargado del sangrado o desplazamiento uterino, equipo neonatal y un registrador exclusivo que anuncia tiempos cada dos a cuatro minutos.",
                            "La comunicación en circuito cerrado evita omisiones: el líder indica persona, fármaco, dosis y vía; el receptor repite antes de administrar y confirma al concluir. Las listas cognitivas visibles previenen olvidos bajo estrés agudo.",
                            "Cada evento o simulación termina con un debriefing breve y no punitivo enfocado en fallas del sistema: tiempo al primer uterotónico, disponibilidad de sangre O negativo y reposición del carro rojo. La simulación mensual eleva el apego a guías y la supervivencia.",
                        ],
                    },
                    {
                        "titulo": "Hemorragia obstétrica masiva: paquete OMS/FIGO/ICM 2025",
                        "rotulos": [
                            "Umbrales 2025 y cuantificación objetiva",
                            "Oxitocina lenta y ácido tranexámico <3 h",
                            "Rescate mecánico, 4 T y transfusión masiva",
                            "Prevención de la tríada letal",
                        ],
                        "puntos": [
                            "La estimación visual subestima la pérdida real. Bajo OMS/FIGO/ICM 2025 se inicia acción activa desde 300 mililitros con inestabilidad hemodinámica o 500 mililitros en 24 horas (complementando el umbral ACOG de 1,000 mililitros acumulados o signos de hipovolemia).",
                            "En primera línea se infunde oxitocina lenta —20 a 40 unidades internacionales en 1,000 mililitros de cristaloide—, prohibiendo el bolo rápido por riesgo de hipotensión e isquemia miocárdica. Se añade ácido tranexámico 1 gramo intravenoso en 10 minutos dentro de las primeras 3 horas (repetible una vez si persiste o recurre antes de 24 horas).",
                            "Mientras se revisan las cuatro T (tono, trauma, tejido y trombina), se ejecutan compresión bimanual, uterotónicos de segunda línea según contraindicaciones, revisión del canal, balón hidrostático o traje antichoque. Si persiste hemorragia masiva, se activa transfusión balanceada temprana vigilando fibrinógeno.",
                            "Es vital frenar la tríada letal de hipotermia, acidosis y coagulopatía: calentar líquidos y sangre, controlar lactato, calcio ionizado y fibrinógeno (meta superior a 200 miligramos por decilitro). Si fallan fármacos y balón, escalar sin retraso a suturas compresivas, desvascularización o histerectomía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Treinta minutos después de un parto eutócico, la bolsa colectora calibrada marca 420 mL con frecuencia cardíaca materna de 122 latidos por minuto y presión arterial de 90/56 mmHg. ¿Se trata de una pérdida fisiológica o activa protocolo de hemorragia según OMS/FIGO/ICM 2025?",
                            "respuesta": "Activa protocolo inmediato de hemorragia posparto: supera 300 mL con inestabilidad hemodinámica manifiesta (taquicardia e hipotensión). Inicia masaje uterino, dos accesos gruesos, oxitocina 20–40 UI en 1,000 mL de cristaloide en infusión IV lenta, ácido tranexámico 1 g IV (<3 h), evaluación de las 4 T y preparación de sangre.",
                        },
                    },
                    {
                        "titulo": "Eclampsia, crisis hipertensiva y ajuste renal de sulfato de magnesio",
                        "rotulos": [
                            "Control inmediato de convulsión y vía aérea",
                            "Antihipertensivos agudos de primera línea",
                            "Ajuste renal del sulfato de magnesio",
                            "Toxicidad por magnesio y antídoto",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b7-acls-reanimacion",
                            "Principios de soporte vital avanzado, algoritmos estructurados y sincronización de roles aplicables durante emergencias críticas en Código Mater.",
                        ),
                        "puntos": [
                            "Ante una convulsión eclámptica el objetivo inicial no es detenerla a la fuerza ni abrir la boca con objetos, sino proteger la vía aérea contra aspiración colocando a la paciente en decúbito lateral izquierdo, aplicar oxígeno suplementario, asegurar dos accesos venosos permeables y monitorear saturación y signos vitales. Se administra sulfato de magnesio con dosis de impregnación habitual de 4 gramos intravenosos en 15 a 20 minutos para prevenir recurrencias, seguido de infusión de mantenimiento de 1 a 2 gramos por hora.",
                            "La hipertensión severa aguda sostenida (sistólica mayor o igual a 160 o diastólica mayor o igual a 110 milímetros de mercurio confirmada en 15 minutos) exige descenso rápido controlado en 30 a 60 minutos para prevenir evento vascular cerebral materno. Se utilizan labetalol intravenoso, hidralazina intravenosa o nifedipino oral de liberación inmediata según disponibilidad y perfil cardiovascular, con meta segura aproximada de 140–150/90–100 milímetros de mercurio evitando hipotensión brusca que comprometa perfusión placentaria.",
                            "Porque el sulfato de magnesio se depura exclusivamente por filtración glomerular, toda paciente con daño renal agudo o enfermedad renal crónica (creatinina sérica mayor a 1.1 miligramos por decilitro) u oliguria menor a 30 mililitros por hora requiere ajuste estricto: generalmente se conserva la impregnación de 4 gramos intravenosos pero se reduce el mantenimiento a 1 gramo por hora o se suspende por completo guiando dosis ulteriores con magnesemia sérica cada 4 a 6 horas (rango terapéutico aproximado de 4.8 a 8.4 miligramos por decilitro).",
                            "La vigilancia clínica del magnesio debe registrarse en cada turno de Código Mater: pérdida de reflejos osteotendinosos patelares (primer signo, habitualmente cerca de 9–12 mg/dL), frecuencia respiratoria menor de 12 respiraciones por minuto y riesgo de paro cardiorrespiratorio con niveles más elevados. Ante toxicidad manifiesta se suspende de inmediato la infusión de magnesio, se sostiene oxigenación o ventilación y se administra el antídoto específico: gluconato de calcio al 10 por ciento, 1 gramo intravenoso lento en 3 a 10 minutos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con preeclampsia con datos de severidad y eclampsia resuelta recibe sulfato de magnesio a 2 g/h; dos horas después notas creatinina de 1.7 mg/dL, diuresis de 18 mL/h, abolición de reflejos patelares y frecuencia respiratoria de 10 por minuto. ¿Cuál es la secuencia exacta de rescate?",
                            "respuesta": "Suspender de inmediato la infusión de sulfato de magnesio, asistir vía aérea y ventilación con oxígeno suplementario, administrar gluconato de calcio 1 g (10 mL al 10 %) IV lento en 3–10 minutos con monitoreo cardíaco y solicitar magnesemia urgente. Al estabilizar, mantener vigilancia renal estricta antes de reanudar a dosis ajustada.",
                        },
                    },
                    {
                        "titulo": "Embolia de líquido amniótico: reconocimiento y soporte agresivo",
                        "rotulos": [
                            "Fisiopatología bifásica abrupta",
                            "Tríada clínica sin demora diagnóstica",
                            "Soporte respiratorio, hemodinámico y coagulopatía",
                            "Diagnósticos diferenciales inmediatos",
                        ],
                        "puntos": [
                            "La embolia de líquido amniótico es una urgencia obstétrica rara pero devastadora provocada por la entrada de antígenos fetales y detritos amnióticos a la circulación materna, desencadenando una respuesta anafilactoide intensa. Su evolución suele ser bifásica: primero hipertensión pulmonar aguda con falla ventricular derecha e hipoxemia súbita, seguida rápidamente por falla ventricular izquierda, choque cardiogénico-distributivo y coagulación intravascular diseminada fulminante.",
                            "Se trata de un diagnóstico eminentemente clínico y de exclusión durante el trabajo de parto, la cesárea o la primera hora posparto: sospecharlo ante inicio súbito de disnea con desaturación profunda, hipotensión severa, agitación o convulsión, paro cardiorrespiratorio y hemorragia obstétrica incoercible por coagulopatía de consumo. Nunca se demora la reanimación esperando dímero D, radiografía o ecocardiograma.",
                            "El manejo prioritario es estrictamente de soporte multiorgánico: asegurar vía aérea e intubación con oxígeno al 100 por ciento, optimizar precarga evitando sobrecarga excesiva de volumen que dilate más el ventrículo derecho, iniciar vasopresores e inotrópicos (norepinefrina, epinefrina o dobutamina guiados por ecocardiografía a la cabecera) y activar de inmediato protocolo de transfusión masiva con fibrinógeno temprano y ácido tranexámico si existe sangrado activo.",
                            "En paralelo se descartan rápidamente otras causas reversibles de colapso materno súbito: tromboembolia pulmonar masiva, reacción anafiláctica farmacológica, toxicidad sistémica por anestésicos locales (que requiere emulsión lipídica intravenosa al 20 por ciento), sepsis fulminante, hemorragia oculta o ruptura uterina, toxicidad por sulfato de magnesio y síndrome coronario agudo o disección aórtica.",
                        ],
                    },
                    {
                        "titulo": "Paro cardiorrespiratorio en la paciente embarazada: modificaciones esenciales",
                        "rotulos": [
                            "Compresión aortocava y desplazamiento izquierdo",
                            "Vía aérea temprana y desfibrilación estándar",
                            "Accesos venosos por arriba del diafragma",
                            "Revisión de causas reversibles obstétricas",
                        ],
                        "puntos": [
                            "Cuando el fondo uterino alcanza o rebasa la cicatriz umbilical (aproximadamente desde las 20 semanas de gestación), el útero grávido comprime la vena cava inferior y la aorta abdominal en decúbito supino, reduciendo drásticamente el retorno venoso y anulando hasta dos tercios del gasto cardíaco de las compresiones torácicas. Por ello se realiza desplazamiento uterino izquierdo manual continuo durante todo el paro, preferible a inclinar toda la tabla porque conserva la calidad y profundidad de las compresiones.",
                            "Las compresiones torácicas se aplican en la mitad inferior del esternón a frecuencia de 100 a 120 por minuto y profundidad de 5 a 6 centímetros sobre superficie firme, manteniendo relación y energía de desfibrilación exactamente iguales que en adultos no embarazados. La gestante presenta mayor edema mucoso, menor reserva funcional residual y riesgo elevado de aspiración, por lo que la intubación o vía aérea avanzada por el operador más experto se prioriza con capnografía continua de onda.",
                            "Todos los accesos intravenosos o intraóseos durante un paro materno deben establecerse por arriba del diafragma —miembros superiores o yugular externa— para garantizar que adrenalina, cristaloides, calcio o sangre alcancen el corazón sin quedar atrapados detrás de la compresión de la vena cava inferior. También se retiran de inmediato los monitores fetales si interfieren con el desfibrilador, priorizando siempre la vida materna.",
                            "En cada ciclo se repasan las causas reversibles adaptadas a obstetricia mediante la regla de letras A a H: complicaciones anestésicas, sangrado oculto o manifiesto, eventos cardiovasculares, fármacos (magnesio, anestésicos locales), embolia pulmonar o amniótica, fiebre/sepsis, causas generales clásicas (hipoxia, hipopotasemia, acidosis, neumotórax) e hipertensión o eclampsia. Si recibía sulfato de magnesio, se suspende y se aplica calcio intravenoso empíricamente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Atiendes un paro cardíaco en una gestante de 32 semanas. Enfermería intenta canalizar una vena safena en el pie derecho y otro compañero inclina toda la camilla 30 grados hacia la izquierda. ¿Qué dos correcciones realizas en el acto?",
                            "respuesta": "1) Cambiar la vía vascular a un acceso supradiafragmático (extremidad superior o yugular externa) para asegurar retorno venoso al corazón sin obstrucción por la cava comprimida; 2) mantener a la paciente en decúbito supino plano sobre tabla rígida sustituyendo la inclinación lateral de camilla por desplazamiento uterino izquierdo manual continuo para maximizar la eficacia de las compresiones.",
                        },
                    },
                    {
                        "titulo": "Cesárea perimortem (parto reanimador): regla de los 4 minutos",
                        "rotulos": [
                            "Objetivo principal: rescatar la hemodinámica materna",
                            "Criterio temporal de 4 minutos para iniciar incisión",
                            "Ejecución en el mismo sitio del paro",
                            "Técnica rápida y cuidados posretorno",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Integración de perfusión orgánica, choque hemodinámico y monitoreo continuo durante la estabilización posterior al retorno de circulación espontánea.",
                        ),
                        "puntos": [
                            "La cesárea perimortem —actualmente denominada con precisión parto reanimador— tiene como propósito primordial salvar la vida de la madre al evacuar el útero, liberar de golpe la compresión aortocava, elevar el retorno venoso y mejorar la mecánica ventilatoria torácica. La supervivencia neonatal constituye un beneficio secundario muy valioso cuando el feto es viable, pero nunca es la razón que condiciona esperar o dudar ante un útero por encima del ombligo.",
                            "Si no se logra retorno de circulación espontánea tras cuatro minutos de reanimación cardiopulmonar de alta calidad en una embarazada con fondo uterino a nivel o por arriba del ombligo, se inicia la incisión de inmediato con la meta operativa de lograr la extracción fetal alrededor del quinto minuto. Por tanto, la preparación del bisturí y el equipo neonatal deben comenzar desde el momento mismo en que se reconoce el paro.",
                            "El procedimiento se realiza en el mismo lugar donde ocurrió el paro cardiorrespiratorio sin perder tiempo valioso trasladando a la paciente al quirófano, manteniendo simultáneamente las compresiones torácicas y el desplazamiento uterino hasta el nacimiento. Solo se requieren un bisturí, compresas y tijera o pinza estéril básica con antisepsia rápida; la prioridad absoluta es el tiempo, no la preparación quirúrgica prolongada.",
                            "Una incisión abdominal media infraumbilical vertical (o Pfannenstiel amplia solo si el operador la domina con igual velocidad) ofrece acceso directo al útero, seguida de histerotomía rápida y extracción fetal hacia el equipo neonatal. Inmediatamente después se extrae la placenta, se continúa la reanimación materna, se administran antibióticos profilácticos y uterotónicos prudentes una vez restablecida la circulación y se cierra o empaqueta según control hemostático.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Tarjetas cognitivas de emergencia obstétrica en Código Mater",
                    "columnas": ["Emergencia", "Umbral o dato gatillo", "Intervención crítica inmediata"],
                    "filas": [
                        ["Hemorragia 2025", ">=300 mL + inestabilidad o >=500 mL/24 h", "Oxitocina 20–40 UI/1,000 mL IV lenta + TXA 1 g IV <3 h"],
                        ["Eclampsia", "Convulsión tónico-clónica o crisis >=160/110", "MgSO4 4 g IV carga; ajuste renal si Cr >1.1 o <30 mL/h"],
                        ["Toxicidad MgSO4", "Arreflexia, FR <12/min, alteración conciencia", "Suspender MgSO4 + gluconato de calcio 1 g IV lento"],
                        ["Embolia amniótica", "Hipoxemia, colapso súbito y coagulopatía", "Intubar 100 %, vasopresores y transfusión masiva 1:1:1"],
                        ["Paro materno", "Sin pulso, fondo >= ombligo", "Desplazamiento izquierdo + parto reanimador a los 4 min"],
                    ],
                },
                "banderas_rojas": [
                    "Aplicar oxitocina en bolo intravenoso rápido durante hemorragia posparto desencadenando hipotensión grave e isquemia miocárdica.",
                    "Mantener sulfato de magnesio a 2 g/h en una paciente con creatinina mayor a 1.1 mg/dL o diuresis menor a 30 mL/h sin ajuste ni control de reflejos.",
                    "Perder minutos críticos intentando trasladar a una embarazada en paro cardiorrespiratorio al quirófano antes de iniciar el parto reanimador.",
                    "Retirar el desplazamiento uterino izquierdo manual o colocar vías venosas en miembros inferiores durante un paro obstétrico.",
                    "Esperar tomografía o laboratorio confirmatorio para iniciar reanimación y hemoderivados ante sospecha clínica de embolia de líquido amniótico.",
                ],
                "perlas": [
                    "En OMS/FIGO/ICM 2025 el reloj de hemorragia arranca desde 300 mL con inestabilidad hemodinámica o 500 mL en 24 horas: no confíes en el ojo clínico.",
                    "El ácido tranexámico 1 g IV funciona mejor cuanto antes dentro de las primeras 3 horas del sangrado; después de ese lapso pierde beneficio.",
                    "En toxicidad por sulfato de magnesio los reflejos desaparecen antes que la respiración: revisa patelares, FR y diuresis de forma horaria.",
                    "El objetivo primordial de la cesárea perimortem iniciada a los 4 minutos es rescatar el gasto cardíaco materno liberando la vena cava inferior.",
                    "Durante el paro materno conserva la misma energía de desfibrilación estándar y mantén siempre accesos vasculares por arriba del diafragma.",
                    "La comunicación en circuito cerrado con un registrador de tiempos convierte a un grupo disperso en un verdadero equipo de Código Mater.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema entrenamos la respuesta en Código Mater. Ante una emergencia obstétrica de alto riesgo no vence quien improvisa más rápido, sino el equipo que asigna roles claros y ejecuta intervenciones exactas en cada minuto.",
                "puentes": [
                    "Empecemos por la estructura del equipo de Código Mater, los umbrales de activación y el valor de la comunicación en circuito cerrado.",
                    "Revisemos las guías OMS/FIGO/ICM 2025 en hemorragia posparto: umbrales de 300 y 500 mililitros, oxitocina lenta y ácido tranexámico temprano.",
                    "Entremos en eclampsia y sulfato de magnesio, haciendo énfasis en el ajuste renal obligatorio y en el rescate con gluconato de calcio.",
                    "Pasemos a la embolia de líquido amniótico: cómo reconocer su inicio abrupto y sostener corazón, pulmón y coagulación sin esperar pruebas.",
                    "Analicemos ahora las adaptaciones indispensables del soporte vital avanzado ante un paro cardiorrespiratorio en la paciente embarazada.",
                    "Cerremos con la cesárea perimortem o parto reanimador: por qué se inicia a los cuatro minutos en el mismo lugar del evento.",
                ],
                "cierre": "Cuantifica pérdidas desde el primer momento, protege al riñón con sulfato de magnesio, desplaza siempre el útero hacia la izquierda y recuerda: cuatro minutos para decidir el parto reanimador salvan vidas.",
            },
            "tarjetas": [
                card("Según las guías consolidadas OMS/FIGO/ICM 2025, ¿qué umbrales de pérdida sanguínea deben detonar acción clínica activa en hemorragia posparto?", "Pérdida cuantificada mayor o igual a 300 mL acompañada de signos de inestabilidad hemodinámica o mayor o igual a 500 mL en 24 horas (alineado al criterio ACOG de 1,000 mL o hipovolemia)."),
                card("¿Cómo debe diluirse y administrarse la oxitocina de primera línea en hemorragia posparto y por qué se evita el bolo IV rápido?", "20 a 40 UI en 1,000 mL de cristaloide en infusión intravenosa lenta; el bolo rápido produce hipotensión grave, taquicardia refleja e isquemia miocárdica."),
                card("¿Cuál es la dosis y ventana temporal óptima del ácido tranexámico en hemorragia obstétrica activa?", "1 g intravenoso diluido (administrado en 10 minutos) dentro de las primeras 3 horas del inicio del sangrado; puede repetirse 1 g si persiste a los 30 minutos o recurre en 24 horas."),
                card("¿Qué parámetros obligan a ajustar o suspender la infusión de mantenimiento de sulfato de magnesio en preeclampsia o eclampsia?", "Creatinina sérica mayor a 1.1 mg/dL, diuresis menor a 30 mL/h, pérdida de reflejos osteotendinosos patelares o frecuencia respiratoria menor a 12 respiraciones por minuto."),
                card("¿Cuál es el antídoto específico y dosis de rescate ante toxicidad grave por sulfato de magnesio?", "Gluconato de calcio al 10 %, 1 gramo (10 mL) intravenoso lento en 3 a 10 minutos, tras suspender de inmediato el magnesio y asegurar la ventilación."),
                card("¿Qué tres manifestaciones súbitas intraparto o posparto inmediato caracterizan a la embolia de líquido amniótico?", "Hipoxemia y colapso respiratorio abrupto, choque cardiogénico-distributivo con hipotensión grave y coagulopatía intravascular diseminada con sangrado incoercible."),
                card("En una embarazada con fondo uterino a nivel o por arriba del ombligo en paro cardíaco, ¿qué maniobra sustituye a la inclinación lateral de la camilla?", "El desplazamiento uterino izquierdo manual continuo sobre superficie firme en decúbito supino, que libera la vena cava inferior sin deteriorar la calidad de las compresiones torácicas."),
                card("¿Por qué todos los accesos intravenosos o intraóseos durante un paro cardiorrespiratorio materno deben colocarse por arriba del diafragma?", "Para impedir que los fármacos de reanimación y líquidos queden atrapados caudalmente a la compresión de la vena cava inferior ejercida por el útero grávido."),
                card("¿A los cuántos minutos sin retorno de circulación espontánea debe iniciarse la incisión de cesárea perimortem (parto reanimador) y dónde se realiza?", "A los 4 minutos de reanimación cardiopulmonar sin retorno de pulso (meta de nacimiento alrededor del minuto 5), en el mismo sitio del paro sin trasladar al quirófano."),
                card("¿Cuál es el objetivo fisiológico primordial del parto reanimador en una embarazada en paro cardíaco?", "Mejorar la supervivencia materna descomprimiendo la aorta y vena cava inferior para restaurar retorno venoso, gasto cardíaco y mecánica ventilatoria; la sobrevida fetal es un beneficio adicional."),
                card("En preeclampsia con hipertensión severa aguda sostenida (>=160/110 mmHg), ¿qué tres antihipertensivos de primera línea se emplean?", "Labetalol intravenoso, hidralazina intravenosa o nifedipino oral de liberación inmediata, buscando descenso controlado a ~140–150/90–100 mmHg en 30–60 minutos."),
                card("¿Qué elementos componen la comunicación en circuito cerrado durante una activación real de Código Mater?", "Orden nominal precisa con dosis y vía emitida por el líder, repetición en voz alta por el receptor antes de actuar y confirmación explícita una vez administrada o ejecutada."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Según las guías OMS/FIGO/ICM 2025, atiendes un parto vaginal y la bolsa calibrada registra 360 mL de sangrado con presión arterial de 88/54 mmHg y frecuencia cardíaca de 124 lpm. ¿Qué afirmación es correcta?",
                    [
                        ("No es hemorragia hasta llegar estrictamente a 1,500 mL en cualquier escenario", False, "Esperar 1,500 mL con hipotensión y taquicardia retrasa el rescate y dispara la mortalidad materna."),
                        ("Ya amerita acción clínica inmediata de hemorragia posparto con paquete inicial incluyendo oxitocina lenta y ácido tranexámico", True, "Exacto: >=300 mL con inestabilidad hemodinámica (o >=500 mL en 24 h) detona el paquete activo de hemorragia OMS/FIGO/ICM 2025."),
                        ("Basta vigilar el pulso cada dos horas sin colocar segundo acceso venoso", False, "La inestabilidad manifiesta exige intervención inmediata en equipo, dos vías gruesas y búsqueda de las 4 T."),
                        ("Se administra oxitocina 20 UI en bolo intravenoso directo sin diluir en 5 segundos", False, "El bolo rápido de oxitocina causa hipotensión grave e isquemia coronaria; siempre se infunde diluida y lenta."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la prescripción correcta de oxitocina y ácido tranexámico en una hemorragia posparto diagnosticada 25 minutos después del nacimiento?",
                    [
                        ("Oxitocina 20–40 UI en 1,000 mL de cristaloide en infusión IV lenta más ácido tranexámico 1 g IV en 10 minutos", True, "Correcto: combina uterotónico de primera línea seguro con antifibrinolítico dentro de la ventana crítica menor a 3 horas."),
                        ("Oxitocina 10 UI en bolo rápido sin diluir y ácido tranexámico 4 g por vía oral", False, "La dosis y vía de ambos fármacos son incorrectas y potencialmente peligrosas."),
                        ("Esperar tres horas antes de iniciar ácido tranexámico para evaluar coagulación espontánea", False, "El beneficio del ácido tranexámico cae progresivamente y se pierde tras las primeras 3 horas del sangrado."),
                        ("Solo ergonovina intramuscular aunque la paciente tenga preeclampsia severa", False, "La ergonovina está contraindicada en hipertensión severa por riesgo de crisis hipertensiva y evento vascular cerebral."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente con eclampsia recibe sulfato de magnesio y su creatinina asciende a 1.6 mg/dL con diuresis de 20 mL/h. ¿Qué ajuste corresponde?",
                    [
                        ("Duplicar la velocidad de infusión a 4 g/h para compensar la retención de líquidos", False, "Duplicar el magnesio en falla renal provoca intoxicación letal y paro respiratorio."),
                        ("Mantener 2 g/h sin vigilar reflejos hasta completar exactamente 48 horas", False, "La excreción del magnesio es casi exclusivamente renal; sin ajuste se acumula rápidamente."),
                        ("Ajustar reduciendo el mantenimiento a 1 g/h o suspender según clínica y magnesemia seriada, vigilando reflejos y frecuencia respiratoria", True, "Exacto: con creatinina >1.1 mg/dL o diuresis <30 mL/h se ajusta o suspende el mantenimiento y se controla estrechamente por toxicidad."),
                        ("Cambiar sulfato de magnesio por bolo rápido de gluconato de calcio profiláctico continuo", False, "El gluconato de calcio revierte toxicidad; no sustituye la profilaxis anticonvulsiva ni se usa de rutina."),
                    ],
                ),
                preg(
                    4,
                    "Una puérpera bajo sulfato de magnesio pierde los reflejos patelares y baja su frecuencia respiratoria a 9 respiraciones por minuto. ¿Qué fármaco administras de inmediato tras suspender el magnesio?",
                    [
                        ("Flumazenil 0.5 mg intravenoso rápido", False, "El flumazenil revierte benzodiacepinas, no hipermagnesemia."),
                        ("Naloxona 0.4 mg intramuscular", False, "La naloxona revierte opioides, no toxicidad por sulfato de magnesio."),
                        ("Atropina 1 mg intravenoso en bolo único", False, "La atropina trata bradicardia colinérgica y no revierte el bloqueo neuromuscular del magnesio."),
                        ("Gluconato de calcio al 10 %, 1 g intravenoso lento en 3 a 10 minutos", True, "Correcto: el calcio antagoniza directamente la toxicidad neuromuscular y cardíaca del sulfato de magnesio."),
                    ],
                ),
                preg(
                    5,
                    "Durante el periodo expulsivo, una gestante presenta súbitamente disnea intensa, cianosis, presión arterial 60/30 mmHg y posteriormente sangrado incoercible en sábana por sitios de venopunción. ¿Cuál es la sospecha principal?",
                    [
                        ("Crisis de ansiedad leve con hiperventilación fisiológica del parto", False, "La hipotensión profunda y coagulopatía sistémica descartan por completo ansiedad benigna."),
                        ("Embolia de líquido amniótico con colapso cardiopulmonar y coagulopatía aguda", True, "Exacto: la tríada súbita de hipoxemia, choque y coagulopatía intravascular diseminada obliga a soporte multiorgánico y transfusión inmediata."),
                        ("Mastitis puerperal precoz bilateral", False, "La mastitis ocurre días o semanas después y no causa colapso cardiopulmonar súbito."),
                        ("Retención placentaria parcial benigna asintomática", False, "Una retención simple no induce cianosis súbita ni colapso vascular agudo antes del alumbramiento."),
                    ],
                ),
                preg(
                    6,
                    "En un paro cardiorrespiratorio materno de 31 semanas, ¿cuál combinación técnica es fiel a las recomendaciones actuales de reanimación obstétrica?",
                    [
                        ("Desplazamiento uterino izquierdo manual, accesos supradiafragmáticos, desfibrilación estándar y vía aérea temprana por experto", True, "Correcto: cada elemento corrige la compresión aortocava y los cambios anatómicos respiratorios del embarazo sin retrasar desfibrilación."),
                        ("Decúbito supino plano sin desplazar útero y vía venosa en tobillo derecho", False, "La compresión de la cava impide el retorno venoso y el fármaco inyectado debajo del diafragma no llega al corazón."),
                        ("Reducir la energía de desfibrilación a la mitad para no dañar al feto", False, "La energía de desfibrilación en la embarazada es idéntica a la del adulto no embarazado."),
                        ("Retrasar las compresiones torácicas hasta confirmar frecuencia cardíaca fetal por ultrasonido", False, "Nunca se retrasan compresiones torácicas por evaluar al feto; la vida materna sostiene a ambos."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuándo y con qué objetivo principal se ejecuta la cesárea perimortem (parto reanimador) durante un paro cardiorrespiratorio materno?",
                    [
                        ("A los 20 minutos solo tras haber trasladado a la paciente a quirófano estéril", False, "Un retraso de 20 minutos elimina casi toda probabilidad de recuperación materna y neurológica fetal."),
                        ("Únicamente si el feto es mayor de 36 semanas y tiene latido confirmado", False, "La indicación depende del tamaño uterino (>= ombligo) para salvar a la madre, no de la viabilidad fetal confirmada."),
                        ("A los 4 minutos sin retorno de circulación espontánea, en el mismo sitio del paro, para descomprimir la cava y rescatar la hemodinámica materna", True, "Exacto: iniciar incisión a los 4 minutos busca el parto hacia el minuto 5 para liberar la compresión aortocava y restaurar perfusión materna."),
                        ("Solo después de obtener consentimiento firmado por escrito de tres familiares", False, "En paro cardiorrespiratorio rige estado de urgencia vital inmediata bajo consentimiento presunto para salvar la vida."),
                    ],
                ),
                preg(
                    8,
                    "En una simulación de Código Mater, el líder pide «que alguien pase algo para el sangrado» y dos enfermeras preparan fármacos distintos sin confirmar. ¿Qué principio de trabajo en equipo falló?",
                    [
                        ("El uso de bolsa colectora calibrada en quirófano", False, "El problema observado es de comunicación y liderazgo, no de medición de sangre."),
                        ("La comunicación en circuito cerrado con asignación nominal de roles y dosis exactas", True, "Correcto: toda orden en crisis debe ir dirigida a una persona identificada, especificar dosis/vía, repetirse y confirmarse al ejecutarse."),
                        ("La profilaxis antibiótica preoperatoria con cefazolina", False, "La cefazolina no resuelve la coordinación del equipo durante una emergencia aguda."),
                        ("La suspensión de la simulación antes de iniciar el debriefing", False, "El debriefing posterior mejora el desempeño, pero la falla intraevento fue la ausencia de circuito cerrado."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Código Mater en sala de labor: de eclampsia a parto reanimador",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Se activa Código Mater por una gestante de 33 semanas con preeclampsia severa, creatinina 1.5 mg/dL y diuresis 20 mL/h que recibe sulfato de magnesio a 2 g/h. Presenta somnolencia, abolición de reflejos patelares y frecuencia respiratoria de 8/min. ¿Qué haces primero?",
                        "opciones": [
                            {"t": "Subir el sulfato de magnesio a 3 g/h porque la somnolencia sugiere eclampsia inminente", "ok": False, "ir": "n1", "fb": "Error mortal: arreflexia y bradipnea en falla renal indican toxicidad por magnesio, no convulsión."},
                            {"t": "Suspender de inmediato el magnesio, asegurar oxigenación/ventilación y administrar gluconato de calcio 1 g IV lento en 3–10 minutos", "ok": True, "ir": "n2", "fb": "Excelente detección: ajustas por función renal alterada y reviertes el bloqueo neuromuscular con el antídoto específico."},
                            {"t": "Colocar bolo rápido de nifedipino sublingual y esperar resultados de magnesemia", "ok": False, "ir": "n1", "fb": "El nifedipino sublingual causa hipotensión severa y no revierte toxicidad respiratoria por magnesio."},
                        ],
                    },
                    "n2": {
                        "texto": "Pese al rescate inicial, la paciente pierde respuesta, cesa su respiración y se constata ausencia de pulso carotídeo. Se anuncia paro cardiorrespiratorio y se inicia RCP. ¿Cómo organizas el soporte simultáneo en el minuto 1?",
                        "opciones": [
                            {"t": "Inclinar toda la camilla 30°, canalizar una vía en el pie derecho y esperar a que llegue un cardiocirujano", "ok": False, "ir": "n2", "fb": "La inclinación de camilla reduce efectividad de compresiones y la vía infradiafragmática es bloqueada por el útero grávido."},
                            {"t": "Líder asigna roles en circuito cerrado: compresiones continuas sobre tabla rígida, desplazamiento uterino izquierdo manual, accesos IV supradiafragmáticos, vía aérea avanzada temprana y aviso al registrador de tiempos", "ok": True, "ir": "n3", "fb": "Coreografía ejemplar de Código Mater: maximizas perfusión cerebral y coronaria mientras preparas el siguiente paso crítico."},
                            {"t": "Retirar las manos del tórax para realizar ultrasonido obstétrico detallado de 5 minutos", "ok": False, "ir": "n2", "fb": "Interrumpir compresiones por ultrasonido fetal reduce dramáticamente la supervivencia materna."},
                        ],
                    },
                    "n3": {
                        "texto": "El registrador anuncia «4 minutos de reanimación sin retorno de circulación espontánea» y el fondo uterino se encuentra claramente por arriba de la cicatriz umbilical. ¿Cuál es la decisión obligatoria?",
                        "opciones": [
                            {"t": "Iniciar de inmediato cesárea perimortem (parto reanimador) en el mismo sitio del paro manteniendo compresiones y preparando al equipo neonatal", "ok": True, "ir": "fin", "fb": "Decisión que salva vidas: descomprimes la aorta y vena cava en tiempo óptimo para rescatar la circulación materna y dar oportunidad al neonato."},
                            {"t": "Suspender RCP para trasladar en elevador al quirófano del tercer piso", "ok": False, "ir": "n3", "fb": "Trasladar interrumpe compresiones y consume minutos fatales para madre y feto."},
                            {"t": "Continuar RCP convencional sin evacuación uterina durante 30 minutos", "ok": False, "ir": "n3", "fb": "Sin liberar la compresión aortocava el gasto cardíaco de las compresiones es insuficiente."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la secuencia crítica de Código Mater: rescate por toxicidad renal de sulfato de magnesio, modificaciones de paro cardíaco en embarazada y decisión de parto reanimador a los 4 minutos.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO/FIGO/ICM Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://iris.who.int/"},
                {"nombre": "ACOG Practice Bulletin No. 183 — Postpartum Hemorrhage", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28937571/"},
                {"nombre": "AHA — Cardiac Arrest in Pregnancy & Maternal Resuscitation Scientific Guidance", "anio": 2025, "url": "https://www.heart.org/"},
                {"nombre": "International Confederation of Midwives — PPH Consolidated Guideline Partner Resources", "anio": 2025, "url": "https://internationalmidwives.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b7-desgarro-uterino-cesarea-iterativa",
            "numero": 3,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Desgarro uterino y cesárea iterativa compleja",
            "subtitulo": "Planeación quirúrgica en cesáreas repetidas, manejo seguro de adherencias pélvicas severas y vejiga ascendida, reparación anatómica de desgarros e histerorrafias difíciles y reconocimiento intraoperatorio del espectro de acreción placentaria",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Incisión estratégica en abdomen pélvico hostil, lisis cortante segura de adherencias, identificación de plica vesical ascendida, reparación de desgarro uterino en T o J y alerta de espectro acreta",
            "preguntaInicial": "Ingresas a una cesárea iterativa por tercera ocasión en una mujer de 34 años con placenta anterior baja y antecedentes de adherencias severas en el parto previo; al abrir la aponeurosis el músculo recto y la vejiga se encuentran fuertemente adheridos a la cara anterior del segmento uterino: ¿cómo proteges vejiga e intestino al entrar, qué maniobras evitan un desgarro lateral hacia la arteria uterina y cuándo te detienes por sospecha de espectro de acreción placentaria?",
            "resumen": {
                "intro": "Cada cesárea adicional transforma de forma predecible la anatomía pélvica: el riesgo de adherencias densas, ascenso vesical sobre el segmento uterino, desgarro de histerotomía y espectro de acreción placentaria crece exponencialmente a partir de la segunda y tercera intervención. Para el residente de segundo año, la clave de una cesárea iterativa segura consiste en anticipar el campo hostil antes de tomar el bisturí, entrar con disección cortante disciplinada, dominar la reparación anatómica de desgarros complejos y abstenerse de despegar a la fuerza una placenta sospechosamente invasora.",
                "secciones": [
                    {
                        "titulo": "Planeación preoperatoria y acceso en abdomen pélvico hostil",
                        "rotulos": [
                            "Mapeo ultrasonográfico y reserva sanguínea",
                            "Elección de incisión abdominal segura",
                            "Entrada peritoneal alta controlada",
                            "Asepsia, antibióticos y lista de seguridad",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b7-svg-cesarea-iterativa-desgarro",
                            "Guía visual para cesárea iterativa compleja: adherencias severas, protección de plica vesical, extensión de histerotomía y espectro acreta.",
                        ),
                        "puntos": [
                            "La cesárea iterativa compleja inicia desde la consulta prenatal: revisa notas previas buscando vejiga alta, sangrado masivo o incisión corporal. El ultrasonido con Doppler determina si la placenta cubre la cicatriz anterior, principal predictor de acreción que exige reservar hemoderivados y equipo multidisciplinario.",
                            "Aunque la incisión de Pfannenstiel puede reutilizarse cuando no existe sospecha de acreción ni adherencias extremas previas, en pacientes con múltiples cicatrices medias, obesidad severa, urgencia hemodinámica o sospecha de invasión placentaria resulta más prudente optar por incisión media infraumbilical (o extenderla por arriba del ombligo si hace falta). La vía vertical brinda exposición superior de ligamentos anchos, vasos ilíacos y cúpula vesical sin sacrificar tiempo crítico.",
                            "Al llegar al plano muscular y peritoneal en un abdomen previamente operado, es frecuente hallar peritoneo engrosado y asas intestinales o vejiga traccionadas hacia la línea media. En lugar de forzar la apertura digital en el tercio inferior, extiende la disección hacia el extremo superior de la incisión donde suelen existir planos libres, eleva el peritoneo con dos pinzas sin dientes, palpa transparencia y corta con tijera fría bajo visión directa.",
                            "Antes de incidir se verifica la lista quirúrgica de seguridad incluyendo sonda Foley visible con bolsa colectora transparente para detectar hematuria de inmediato, profilaxis con cefazolina intravenosa ajustada al peso (y azitromicina si existe trabajo de parto o ruptura de membranas), preparación cutánea con clorhexidina alcohólica y disponibilidad inmediata de oxitocina, ácido tranexámico y equipo para hemostasia avanzada.",
                        ],
                    },
                    {
                        "titulo": "Lisis de adherencias pélvicas severas y prevención de lesión vesical",
                        "rotulos": [
                            "Principio de disección cortante en plano avascular",
                            "Identificación de la plica vesical ascendida",
                            "Disección lateral a medial en cicatriz fija",
                            "Prueba de llenado vesical retrógrado",
                        ],
                        "puntos": [
                            "La tracción roma vigorosa o la apertura con dedos para despegar el epiplón y la vejiga en una cesárea iterativa ocasiona desgarros impredecibles de la serosa intestinal o de la pared muscular vesical. El principio rector es la disección cortante con tijera de Metzenbaum dirigiendo las puntas contra la superficie uterina o aponeurótica y manteniendo contratracción firme y simétrica, evitando energía térmica cerca de asas intestinales o vejiga.",
                            "En mujeres con dos o más cesáreas la vejiga suele ascender varios centímetros por encima de su límite anatómico habitual e incluso fusionarse directamente al borde superior del segmento inferior. Antes de trazar la histerotomía, detente a identificar la transición de tejido uterino firme con vasos subserosos hacia tejido muscular vesical blando, laxo y vascularizado. Nunca incidas el útero sin saber con certeza dónde termina la vejiga.",
                            "Cuando el centro del espacio vesicouterino está obliterado por fibrosis densa, la maniobra más segura consiste en abordar lateralmente la plica vesicouterina donde el tejido laxo suele estar intacto, crear un túnel romo o cortante muy cuidadoso de lateral a medial bajo visión directa y descender gradualmente la vejiga con torunda firme solo en planos ya liberados. Si la adherencia es infranqueable y no compromete la extracción, puede plantearse una histerotomía transversal ligeramente más alta.",
                            "Ante cualquier duda sobre el borde superior vesical en una paciente con cicatriz previa adherente, solicita a enfermería instilar retrógradamente 200 a 300 mililitros de solución salina estéril por la sonda Foley (pinzando brevemente el drenaje). La distensión delineará de inmediato los contornos del domo vesical, reduciendo de manera sustancial el riesgo de cistotomía involuntaria durante la entrada al segmento uterino.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una tercera cesárea, el centro de la cara anterior uterina está fusionado con la vejiga y no logras distinguir el límite superior del domo vesical. ¿Qué dos maniobras aplicas antes de realizar la histerotomía?",
                            "respuesta": "Instilar retrógradamente 200–300 mL de solución salina estéril por la sonda Foley para delimitar el contorno vesical y abordar la disección de la plica vesicouterina desde los bordes laterales menos fibrosos hacia el centro bajo visión directa con tijera fría.",
                        },
                    },
                    {
                        "titulo": "Técnica de histerotomía segura y manejo de cabeza fetal impactada",
                        "rotulos": [
                            "Altura adecuada de la incisión uterina",
                            "Prevención de desgarros durante extracción",
                            "Extracción atraumática en cabeza encajada",
                            "Extensión controlada en J o T invertida",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Disciplina de campo estéril, barrera antiséptica y manejo seguro de instrumental durante intervenciones obstétricas complejas.",
                        ),
                        "puntos": [
                            "Una incisión segmentaria demasiado baja —cerca del cérvix o vagina en dilatación avanzada— dispara la probabilidad de desgarro inferior hacia vejiga y trígono, así como extensión lateral a las arterias uterinas. Por el contrario, una incisión curvilínea ligeramente alta sobre el segmento bien expuesto y orientada hacia arriba en sus extremos ofrece mayor longitud sin comprometer los paquetes vasculares laterales. La apertura digital lateral controlada (estiramiento cefalocaudal suave) reduce la tasa de extensiones no deseadas.",
                            "Si la cabeza fetal se encuentra profundamente impactada en el canal pélvico tras un expulsivo prolongado, intentar apalancarla con fuerza hacia arriba con los dedos usando el segmento como fulcro provoca desgarros catastróficos en la base uterina. En cambio, mantén la muñeca rígida y profunda en el eje pélvico mientras un asistente entrenado realiza empuje vaginal suave con la palma extendida (evitando puntas digitales en el cráneo fetal), o considera la extracción en presentación pélvica reversa si el dorso y los pies están accesibles.",
                            "Cuando el espacio resulta insuficiente para extraer al recién nacido sin traumatismo —por ejemplo, en presentación transversa sin segmento formado, prematurez extrema o cabeza impactada—, resulta mucho más seguro convertir deliberadamente la incisión mediante una extensión unilateral en forma de J (o en T invertida como último recurso) hacia la parte muscular superior, evitando un desgarro irregular hacia las arterias uterinas o el cérvix.",
                            "Toda incisión en J, T invertida o corporal clásica conlleva mayor riesgo de ruptura uterina en gestaciones futuras (hasta varios puntos porcentuales superior a la transversa baja). Por obligación ética y médico-legal, describe con absoluta claridad el trazo exacto de la histerotomía en la nota quirúrgica, informa a la paciente y entrega constancia escrita recomendando cesárea programada en futuros embarazos y prohibición de trabajo de parto.",
                        ],
                    },
                    {
                        "titulo": "Desgarro uterino intraoperatorio e histerorrafia difícil",
                        "rotulos": [
                            "Anatomía de los ángulos laterales y ligamento ancho",
                            "Localización del vértice antes de pinzar",
                            "Cierre anatómico por planos y hemostasia",
                            "Identificación de hematoma retroperitoneal",
                        ],
                        "puntos": [
                            "El desgarro lateral o inferior de la histerotomía suele extenderse hacia las ramas ascendentes y descendentes de la arteria uterina, el ligamento ancho o el fórnix vaginal. Antes de aplicar cualquier sutura hemostática, exterioriza con delicadeza el útero si es posible, aspira y seca con compresa el campo y utiliza pinzas de Allis o Duval suaves para aproximar los bordes e identificar con precisión el verdadero ángulo distal (ápice) del desgarro.",
                            "Nunca inicies la sutura a ciegas dejando el vértice sin incluir, pues los vasos retraídos seguirán sangrando silenciosamente hacia el ligamento ancho o retroperitoneo. El primer punto se coloca aproximadamente un centímetro lateral o distal al vértice visible usando sutura absorbible sintética trenzada o monofilamento de calibre 0 o 1-0, tomando espesor completo evitando abrazar tejido lateral profundo donde transcurre el uréter a menos de dos centímetros del margen cervical.",
                            "En desgarros con segmento muy adelgazado o edematoso tras trabajo de parto prolongado, la primera línea hemostática aproxima músculo a músculo evitando desgarros por tensión excesiva; una segunda capa invaginante continua puede reforzar la zona si persiste sangrado en sábana sin estenosar el canal cervical. Al terminar, siempre comprueba permeabilidad del orificio cervical interno, ausencia de sangrado vaginal residual y estabilidad del volumen uterino.",
                            "Si tras reparar el ángulo observas abombamiento violáceo creciente en el ligamento ancho o hacia la pared pélvica lateral, detente a descartar hematoma retroperitoneal o lesión arterial uterina oculta. Un hematoma estable y pequeño se marca y observa estrechamente; en cambio, un hematoma en expansión requiere abrir el peritoneo posterior, evacuar coágulos, visualizar el uréter y ligar selectivamente el vaso sangrante o las arterias uterinas/ilíacas internas con cirujano experimentado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras extraer un feto macrosómico por cesárea observas extensión izquierda del ángulo de la histerotomía de 4 cm con sangrado arterial vivo que se hunde dentro del ligamento ancho. ¿Cuál es la prioridad técnica antes de colocar puntos continuos?",
                            "respuesta": "Comprimir temporalmente con compresa, aspirar con precisión para visualizar el vértice real distal del desgarro e identificar el trayecto del uréter abriendo cuidadosamente la hoja anterior del ligamento ancho si es necesario; colocar el primer punto 1 cm distal al ápice antes de cerrar el resto sin pinzar a ciegas.",
                        },
                    },
                    {
                        "titulo": "Ruptura uterina completa en cicatriz previa frente a dehiscencia",
                        "rotulos": [
                            "Diferencia entre dehiscencia y ruptura completa",
                            "Signos de alarma intraparto en prueba de parto",
                            "Rescate quirúrgico urgente y control vascular",
                            "Decisión de reparación frente a histerectomía",
                        ],
                        "puntos": [
                            "La dehiscencia uterina corresponde a la separación oculta de la cicatriz miometrial previa manteniendo intacta la serosa visceral peritoneal, frecuentemente asintomática y hallada incidentalmente durante una cesárea iterativa. En contraste, la ruptura uterina completa atraviesa todas las capas incluyendo la serosa, comunicando la cavidad uterina con el peritoneo, con expulsión parcial o total del feto o placenta, hemorragia materna severa y riesgo extremo de asfixia perinatal.",
                            "En toda paciente con cicatriz uterina previa en trabajo de parto debe mantenerse vigilancia fetal continua. La aparición súbita de bradicardia fetal o desaceleraciones repetitivas graves constituye el signo más frecuente de ruptura uterina; puede acompañarse de dolor abdominal agudo persistente entre contracciones, pérdida de la estación fetal, sangrado vaginal o cese abrupto de la dinámica uterina con deterioro hemodinámico materno.",
                            "La sospecha obliga a laparotomía de emergencia inmediata (tiempo decisión-incisión mínimo) activando Código Mater, dos accesos gruesos, hemoderivados disponibles y equipo neonatal listo. Al abrir el abdomen se extrae rápidamente al feto y la placenta, se exterioriza el útero y se evalúa la extensión exacta del desgarro, poniendo especial atención a compromiso vesical, parametrios, cérvix y vasos uterinos.",
                            "Si la paciente desea fertilidad futura, la ruptura es lineal, relativamente limpia y controlable con hemostasia segura, puede optarse por desbridamiento mínimo de bordes y reparación uterina en capas. Por el contrario, si existe destrucción extensa, extensión irregular hacia el segmento inferior o trígono, hemorragia incontrolable o choque refractario, se procede sin demora a histerectomía obstétrica de salvamento aplicando paquete de hemorragia masiva (oxitocina lenta 20–40 UI/1,000 mL si conserva útero y ácido tranexámico 1 g IV en menos de 3 horas).",
                        ],
                    },
                    {
                        "titulo": "Alerta intraoperatoria de espectro de acreción placentaria y transfusión",
                        "rotulos": [
                            "Signos visuales macroscópicos en la superficie uterina",
                            "Regla de oro: no intentar despegamiento forzado",
                            "Coordinación hemostática y transfusión segura",
                            "Seguimiento posoperatorio y vigilancia de fístulas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Principios de medicina transfusional segura, prevención de complicaciones como TRALI/TACO y vigilancia estrecha durante reanimación por sangrado masivo.",
                        ),
                        "puntos": [
                            "Incluso cuando el estudio prenatal no lo sospechó, una cesárea iterativa puede revelar de forma inesperada un espectro de acreción placentaria (acreta, increta o percreta): vasos tortuosos e ingurgitados cruzando la serosa del segmento inferior, aspecto azulado abombado en la interfase vesicouterina o invasión directa hacia la vejiga. Reconocer estas señales antes de incidir evita desatar una hemorragia fulminante e incontrolable.",
                            "La regla de oro ante sospecha macroscópica de acreción placentaria es detener la manipulación placentaria: nunca raspes, tracciones ni intentes desprender manualmente la placenta adherida. Si el feto no ha nacido, efectúa histerotomía fúndica alta alejada del borde placentario, extrae al recién nacido, liga el cordón cerca de su inserción dejando la placenta in situ y solicita apoyo inmediato de ginecoobstetras con experiencia en cesárea-histerectomía, cirugía general o urología y banco de sangre.",
                            "Si se presenta sangrado masivo (>500 mL o >=300 mL con inestabilidad según OMS/FIGO/ICM 2025), se cuantifica cada mililitro, se administra ácido tranexámico 1 gramo intravenoso dentro de las primeras 3 horas y se activa transfusión balanceada vigilando activamente complicaciones como sobrecarga circulatoria asociada a transfusión (TACO) o lesión pulmonar aguda relacionada con transfusión (TRALI), especialmente ante disnea o hipoxemia súbita poshemoderivados.",
                            "El cierre abdominal finaliza solo tras verificar recuento íntegro de gasas y compresas, hemostasia en cúpula y ligamentos anchos, integridad vesical y diuresis clara. En el posoperatorio temprano de cesárea iterativa compleja se vigila evolución del hematocrito, curva de diuresis, fiebre, signos de lesión intestinal diferida e integridad urinaria, además de brindar asesoría anticonceptiva clara si la cicatriz quedó comprometida.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Decisiones críticas durante cesárea iterativa y desgarro uterino",
                    "columnas": ["Escenario", "Error frecuente", "Conducta segura recomendada"],
                    "filas": [
                        ["Vejiga ascendida", "Tracción roma central agresiva", "Disección lateral a medial con tijera fría + llenado retrógrado"],
                        ["Cabeza impactada", "Apalancar dedos contra segmento", "Empuje vaginal plano por asistente o extracción pélvica reversa"],
                        ["Desgarro en ángulo", "Pinzar o suturar a ciegas", "Visualizar vértice distal y aislar uréter antes de primer punto"],
                        ["Ruptura completa", "Esperar prueba de laboratorio", "Laparotomía inmediata, Código Mater y reparación o histerectomía"],
                        ["Acreción placentaria", "Despegar placenta a la fuerza", "Dejar in situ, histerotomía alta y apoyo multidisciplinario"],
                    ],
                },
                "banderas_rojas": [
                    "Incisionar el segmento uterino en una tercera cesárea sin haber identificado claramente el borde superior de la vejiga ascendida.",
                    "Intentar desprender manualmente a la fuerza una placenta adherida en cara anterior sobre cicatriz previa desencadenando hemorragia catastrófica.",
                    "Suturar un ángulo de desgarro uterino a ciegas dentro del ligamento ancho sin localizar el vértice distal ni considerar el recorrido ureteral.",
                    "Omitir en la nota quirúrgica y en la información escrita a la paciente la realización de una extensión en J, T invertida o incisión corporal clásica.",
                    "Ignorar una bradicardia fetal súbita intraparto en mujer con cicatriz uterina previa asumiendo compresión funicular simple sin descartar ruptura.",
                ],
                "perlas": [
                    "En abdomen pélvico hostil entra por el extremo superior de la incisión con disección cortante y visión directa, nunca desgarrando con dedos sobre cicatriz.",
                    "Si dudas dónde termina la vejiga, llena 200–300 mL de solución salina retrógrada por sonda Foley: ahorra cistotomías y fístulas.",
                    "En un desgarro lateral busca el ápice antes del primer punto; el uréter corre muy cerca del margen cervical lateral.",
                    "Una incisión controlada en J supera a un desgarro irregular hacia las arterias uterinas, pero obliga a prohibir trabajo de parto en gestaciones futuras.",
                    "Ante sospecha inesperada de espectro acreta deja la placenta in situ y coordina equipo multidisciplinario con banco de sangre antes de continuar.",
                    "Durante transfusiones masivas obstétricas vigila tanto la coagulopatía y el calcio ionizado como disnea súbita por TACO o TRALI.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema abordamos la cesárea iterativa compleja y el manejo de desgarros uterinos. Anticipar adherencias densas, proteger la vejiga y actuar con calma frente a una placenta invasora te convertirá en un cirujano obstetra mucho más seguro.",
                "puentes": [
                    "Empecemos por la planeación prenatal, la elección de incisión y cómo entrar con seguridad en un abdomen pélvico hostil.",
                    "Revisemos la técnica de disección cortante y el llenado vesical retrógrado para evitar lesiones cuando la vejiga asciende sobre el segmento.",
                    "Analicemos la altura ideal de histerotomía, cómo sacar una cabeza impactada sin desgarrar y cuándo extender en J o T invertida.",
                    "Entremos en la reparación anatómica de desgarros laterales y cómo reconocer un hematoma retroperitoneal en expansión.",
                    "Comparemos ahora la dehiscencia asintomática frente a la ruptura uterina completa y su manejo quirúrgico de emergencia.",
                    "Cerremos con las señales macroscópicas del espectro acreta, la regla de no despegar la placenta a la fuerza y la vigilancia transfusional.",
                ],
                "cierre": "Cada cesárea repetida exige respeto anatómico: disección cortante, vejiga delimitada, vértices asegurados y prudencia absoluta frente a la placenta adherida sobre cicatriz previa.",
            },
            "tarjetas": [
                card("En una cesárea iterativa con sospecha de adherencias densas o placenta previa sobre cicatriz, ¿qué tipo de incisión abdominal favorece mejor exposición y seguridad?", "La incisión media infraumbilical (extensible si es preciso), porque permite acceso alto lejos de adherencias pélvicas previas y exposición amplia de ligamentos anchos y retroperitoneo."),
                card("¿Cómo se aborda con mayor seguridad la plica vesicouterina cuando su porción central está fusionada a la cicatriz de cesáreas previas?", "Mediante disección cortante cuidadosa desde los bordes laterales menos fibrosos hacia la línea media bajo visión directa, evitando tracción roma central agresiva."),
                card("¿Qué maniobra rápida en quirófano delimita el contorno superior de una vejiga ascendida antes de trazar la histerotomía?", "La instilación retrógrada de 200 a 300 mL de solución salina estéril por la sonda Foley pinzando momentáneamente el drenaje."),
                card("¿Qué maniobra evita desgarros inferiores graves al extraer una cabeza fetal profundamente impactada durante una cesárea?", "Mantener la muñeca firme y eje neutro mientras un asistente aplica empuje vaginal suave con palma plana (o considerar extracción pélvica reversa), evitando apalancar el segmento."),
                card("¿Qué obligación clínica y médico-legal surge tras realizar una extensión controlada en J, T invertida o incisión corporal clásica en una cesárea?", "Documentar el trazo exacto en la nota quirúrgica, informar verbalmente y por escrito a la paciente y contraindicar trabajo de parto en embarazos futuros por alto riesgo de ruptura."),
                card("Al reparar un desgarro lateral de histerotomía dentro del ligamento ancho, ¿dónde debe colocarse el primer punto de sutura?", "Aproximadamente 1 cm lateral o distal al vértice (ápice) claramente visualizado, tras aislar o proteger el trayecto ureteral y sin suturar a ciegas."),
                card("¿Qué diferencia estructural distingue una dehiscencia de cicatriz uterina de una ruptura uterina completa?", "En la dehiscencia la serosa visceral peritoneal permanece íntegra y suele ser asintomática; en la ruptura completa se rompen todas las capas incluyendo serosa con comunicación a cavidad peritoneal."),
                card("¿Cuál es el signo clínico más frecuente de sospecha de ruptura uterina durante una prueba de trabajo de parto con cicatriz previa?", "La aparición súbita de alteraciones graves en la frecuencia cardíaca fetal (bradicardia prolongada o desaceleraciones repetitivas), habitualmente antes del choque materno."),
                card("Al detectar inesperadamente vasos tortuosos e invasión placentaria en la cara anterior durante una cesárea iterativa, ¿qué acción está estrictamente prohibida?", "Traccionar, raspar o intentar despegar manualmente la placenta adherida por riesgo inmediato de hemorragia masiva incontrolable; debe dejarse in situ y activar apoyo multidisciplinario."),
                card("¿Qué hallazgo intraoperatorio obliga a abrir el peritoneo del ligamento ancho y explorar en lugar de observar tras reparar una histerorrafia difícil?", "Un hematoma retroperitoneal o parametrial en expansión activa, o inestabilidad hemodinámica progresiva pese a sutura externa aparentemente seca."),
                card("¿Qué dos complicaciones pulmonares graves relacionadas con transfusión masiva deben diferenciarse cuando surge disnea aguda poshemoderivados?", "Sobrecarga circulatoria asociada a transfusión (TACO, edema hidrostático con hipertensión) y lesión pulmonar aguda relacionada con transfusión (TRALI, edema no cardiogénico en las primeras 6 horas)."),
                card("¿Qué efecto obstétrico tiene una incisión uterina realizada demasiado baja cerca del cérvix durante cesárea en dilatación avanzada?", "Aumenta significativamente el riesgo de extensión inferior hacia la vagina, la vejiga y el trígono, así como desgarros laterales hacia los vasos uterinos."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En una mujer con tres cesáreas previas y placenta anterior cubriendo el segmento inferior, ¿qué plan quirúrgico inicial reduce mayor morbilidad materna?",
                    [
                        ("Programar cesárea rutinaria con Pfannenstiel estrecha y sin tipificación ni reserva sanguínea", False, "Subestimar una cesárea iterativa de alto riesgo con placenta anterior sobre cicatriz pone en grave peligro la vida por espectro acreta."),
                        ("Revisar ultrasonido con Doppler para descartar espectro acreta, reservar hemoderivados, considerar incisión media infraumbilical y equipo multidisciplinario", True, "Exacto: la planeación prenatal, disponibilidad de sangre y exposición amplia son determinantes en pacientes de alto riesgo de acreción y adherencias."),
                        ("Inducir trabajo de parto con oxitocina para intentar evitar una cuarta cicatriz abdominal", False, "Una placenta previa sobre tres cicatrices contraindica absolutamente el parto vaginal por ruptura y hemorragia masiva."),
                        ("Colocar únicamente un catéter venoso calibre 22 en dorso de mano y evitar sonda Foley", False, "Se requieren accesos venosos gruesos y sonda vesical continua para vigilancia de diuresis y hematuria."),
                    ],
                ),
                preg(
                    2,
                    "Durante una cesárea iterativa compleja la vejiga está firmemente adherida en el centro del segmento uterino. ¿Qué técnica previene mejor una cistotomía involuntaria?",
                    [
                        ("Despegar bruscamente el centro con los dedos enguantados hacia el pubis", False, "La tracción roma central sobre fibrosis densa desgarra la capa muscular vesical con facilidad."),
                        ("Cortar directamente con electrocauterio a alta potencia atravesando el plano fusionado", False, "El cauterio ciego produce lesión térmica vesical y perforación tardía difícil de reparar."),
                        ("Abordar la plica lateralmente hacia el centro con tijera fría bajo visión directa y usar llenado vesical retrógrado si persiste duda", True, "Correcto: los flancos suelen conservar planos laxos y la distensión retrógrada delimita con precisión el domo vesical."),
                        ("No disecar nada y hacer la histerotomía transversal a través de la zona central fusionada", False, "Incidir sobre tejido no identificado garantiza abrir la vejiga."),
                    ],
                ),
                preg(
                    3,
                    "Al extraer un feto en presentación cefálica profundamente encajada tras segundo periodo prolongado, la histerotomía presenta dificultad para el desprendimiento. ¿Cuál es la maniobra más segura?",
                    [
                        ("Usar la muñeca como palanca fuerte apoyada en el labio inferior del segmento", False, "Apalancar sobre un segmento adelgazado causa desgarros extensos hacia el cérvix, vejiga y vasos uterinos."),
                        ("Solicitar empuje vaginal suave con palma plana por un asistente entrenado (o valorar extracción pélvica reversa) manteniendo muñeca alineada", True, "Exacto: el empuje vaginal correcto o la extracción de pies disminuyen la tracción focal y reducen desgarros uterinos."),
                        ("Desgarro lateral intencional hacia ambos ligamentos anchos para ampliar espacio", False, "Las extensiones laterales descontroladas laceran ambas arterias uterinas y amenazan a los uréteres."),
                        ("Administrar un bolo rápido intravenoso de oxitocina antes de sacar la cabeza fetal", False, "La contracción súbita atrapa aún más al feto e incrementa el riesgo de hipoxia y desgarro."),
                    ],
                ),
                preg(
                    4,
                    "Una cesárea de urgencia por presentación transversa dorso inferior requirió una extensión en T invertida. ¿Cuál es el seguimiento indispensable para la paciente?",
                    [
                        ("Asegurarle que podrá intentar parto vaginal espontáneo en cualquier embarazo futuro", False, "Una incisión en T invertida tiene riesgo muy alto de ruptura uterina intraparto y contraindica trabajo de parto ulterior."),
                        ("No registrar el tipo de incisión uterina para evitar preocupación innecesaria en el expediente", False, "Omitir la morfología de la histerotomía constituye una falta grave de seguridad y responsabilidad médico-legal."),
                        ("Indicar cesárea profiláctica sin volver a valorar ultrasonido ni anticoncepción", False, "Se requiere consejería reproductiva completa, documentación exacta y vigilancia prenatal estrecha."),
                        ("Describir el trazo exacto en nota quirúrgica, entregar información escrita a la paciente y recomendar cesárea programada en futuros embarazos", True, "Correcto: el registro claro protege futuras decisiones obstétricas y cumple el deber de información y autonomía."),
                    ],
                ),
                preg(
                    5,
                    "En una histerorrafia complicada notas sangrado continuo dentro del ángulo izquierdo del ligamento ancho con un hematoma que crece rápidamente. ¿Cuál es la conducta correcta?",
                    [
                        ("Cerrar la pared abdominal aplicando un vendaje compresivo externo", False, "Un vendaje abdominal externo no detiene un hematoma retroperitoneal arterial activo."),
                        ("Aplicar múltiples puntos ciegos profundos abarcando todo el ligamento ancho sin explorar", False, "Suturar a ciegas en el parametrio conlleva alto riesgo de atrapar el uréter."),
                        ("Abrir con cuidado el peritoneo del ligamento ancho, evacuar coágulos, visualizar el uréter y efectuar hemostasia selectiva del vaso responsable", True, "Exacto: ante un hematoma en expansión se expone anatomía, se protege el uréter y se liga de forma dirigida el pedículo sangrante."),
                        ("Dar de alta en 24 horas con hierro oral si la hemoglobina inicial aún es normal", False, "La hemoglobina inicial puede lucir normal antes de la hemodilución durante hemorragia aguda en curso."),
                    ],
                ),
                preg(
                    6,
                    "Durante una prueba de trabajo de parto en mujer con una cesárea previa se observa bradicardia fetal súbita persistente y dolor suprapúbico agudo entre contracciones. ¿Cuál es la sospecha prioritaria y acción inmediata?",
                    [
                        ("Ruptura uterina probable: activar Código Mater y realizar laparotomía de emergencia inmediata", True, "Correcto: la bradicardia fetal súbita es la manifestación más frecuente de ruptura uterina y exige nacimiento inmediato para salvar madre y feto."),
                        ("Dehiscencia benigna asintomática: continuar oxitocina y observar tres horas más", False, "Mantener oxitocina ante sospecha de ruptura agrava catastróficamente el desgarro y la hipoxia fetal."),
                        ("Estreñimiento agudo del embarazo: indicar enema evacuante antes de revisar", False, "Un enema retrasa la cirugía y confunde una urgencia vital obstétrica."),
                        ("Solicitar tomografía abdominal urgente antes de decidir pasar a quirófano", False, "La tomografía demora tiempo crítico con feto en bradicardia y madre en riesgo de choque."),
                    ],
                ),
                preg(
                    7,
                    "Al abrir la cavidad abdominal en una tercera cesárea te encuentras por sorpresa con grandes vasos serosos tortuosos cruzando el segmento anterior y tejido placentario abombado hacia la vejiga. ¿Qué haces?",
                    [
                        ("Incidir directamente a través de la masa placentaria y raspar vigorosamente para extraerla completa", False, "Atravesar y despegar una placenta acreta/percreta desata hemorragia torrencial potencialmente letal."),
                        ("Detener manipulación placentaria, considerar histerotomía fúndica alta evitando placenta, dejarla in situ y convocar apoyo multidisciplinario con banco de sangre", True, "Exacto: la regla de oro en espectro de acreción placentaria es evitar despegamiento forzado y preparar cesárea-histerectomía o manejo experto."),
                        ("Aplicar masaje uterino externo fuerte hasta expulsar toda la placenta con vejiga", False, "Traccionar o exprimir una placenta invasora arranca la pared vesical y arteriales."),
                        ("Administrar cuatro dosis consecutivas de misoprostol antes de abrir el útero", False, "Los uterotónicos no resuelven una invasión placentaria miometrial antes del nacimiento."),
                    ],
                ),
                preg(
                    8,
                    "Tras recibir cuatro concentrados eritrocitarios y plasma por una ruptura uterina reparada, la paciente presenta hipoxemia súbita con infiltrados bilaterales difusos sin datos de hipertensión ni sobrecarga venosa. ¿Qué entidad sospechas?",
                    [
                        ("Reacción alérgica cutánea leve sin compromiso pulmonar", False, "Los infiltrados bilaterales e hipoxemia aguda indican lesión pulmonar grave, no urticaria superficial."),
                        ("Endometritis posoperatoria fulminante a los veinte minutos de la transfusión", False, "La endometritis no ocurre instantáneamente durante la transfusión ni explica por sí sola edema agudo postransfusional."),
                        ("Dehiscencia limpia de sutura cutánea intradérmica", False, "No guarda relación fisiopatológica con infiltrados pulmonares e hipoxemia aguda."),
                        ("Lesión pulmonar aguda relacionada con transfusión (TRALI)", True, "Correcto: el edema pulmonar no cardiogénico agudo dentro de las primeras 6 horas tras transfusión sin sobrecarga hidrostática orienta a TRALI y exige suspender hemoderivado implicado y soporte respiratorio."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Tercera cesárea con vejiga adherida y desgarro lateral",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Apoyas en una cesárea iterativa (tercera cesárea) tras inicio espontáneo de trabajo de parto. Al abrir por incisión media alta notas adherencias firmes que ascienden la vejiga sobre casi todo el segmento uterino y no distingues el borde superior vesical. ¿Cuál es la acción más segura?",
                        "opciones": [
                            {"t": "Despegar el centro con fuerza usando dos dedos para ahorrar minutos", "ok": False, "ir": "n1", "fb": "La tracción roma en el centro fibroso suele desgarrar la vejiga."},
                            {"t": "Instilar 200–300 mL de solución salina por sonda Foley para delinear el domo y disecar la plica de lateral a medial con tijera fría bajo visión directa", "ok": True, "ir": "n2", "fb": "Técnica impecable: defines límites anatómicos reales y proteges el plano vesicouterino."},
                            {"t": "Abrir directamente a través de la zona central sospechosa con electrocauterio", "ok": False, "ir": "n1", "fb": "Riesgo altísimo de lesión vesical térmica o mecánica."},
                        ],
                    },
                    "n2": {
                        "texto": "Logras proteger la vejiga y extraer al recién nacido, pero la histerotomía se desgarra 3.5 cm hacia el ángulo izquierdo con sangrado activo hacia la hoja anterior del ligamento ancho. ¿Cómo aseguras la reparación?",
                        "opciones": [
                            {"t": "Suturar a ciegas con puntos grandes profundos sin aspirar el campo", "ok": False, "ir": "n2", "fb": "Riesgo elevado de atrapar el uréter o dejar el vértice sangrando hacia retroperitoneo."},
                            {"t": "Comprimir, aspirar con precisión, localizar el vértice real distal (protegiendo trayecto ureteral) y colocar el primer punto 1 cm distal al ápice antes de cerrar", "ok": True, "ir": "n3", "fb": "Correcto: control vascular anatómico evitando hematoma en expansión y daño ureteral."},
                            {"t": "Aplicar únicamente gasas secas sin sutura y cerrar la pared abdominal", "ok": False, "ir": "n2", "fb": "Un sangrado arterial angular no cede sin hemostasia definitiva."},
                        ],
                    },
                    "n3": {
                        "texto": "La pérdida cuantificada alcanza 950 mL con frecuencia cardíaca de 116 lpm. El útero queda reparado e íntegro con leve atonía residual y el equipo apenas lleva 35 minutos desde el inicio del sangrado. ¿Qué esquema farmacológico inicial aplicas?",
                        "opciones": [
                            {"t": "Oxitocina 20–40 UI en 1,000 mL de cristaloide IV lenta, ácido tranexámico 1 g IV en 10 min (<3 h), compresión uterina y vigilancia de coagulación y uresis", "ok": True, "ir": "fin", "fb": "Cumples plenamente OMS/FIGO/ICM 2025: infusión lenta segura de oxitocina, antifibrinolítico temprano y vigilancia hemodinámica."},
                            {"t": "Oxitocina 30 UI en bolo IV rápido sin diluir y esperar seis horas para ácido tranexámico", "ok": False, "ir": "n3", "fb": "El bolo rápido causa hipotensión coronaria grave y retrasar el TXA elimina su eficacia."},
                            {"t": "Ningún uterotónico porque ya se cerró la histerorrafia", "ok": False, "ir": "n3", "fb": "La atonía residual con 950 mL y taquicardia exige tratamiento inmediato de primera línea."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Resolviste exitosamente una cesárea iterativa compleja: delimitación retrógrada vesical, reparación anatómica de desgarro angular y paquete farmacológico de hemorragia obstétrica OMS/FIGO/ICM 2025.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO/FIGO/ICM Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://iris.who.int/"},
                {"nombre": "ACOG Practice Bulletin No. 183 — Postpartum Hemorrhage", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28937571/"},
                {"nombre": "ACOG Clinical Guidance — Cesarean Delivery & Placenta Accreta Spectrum", "anio": 2024, "url": "https://www.acog.org/clinical/clinical-guidance"},
                {"nombre": "FIGO — Resources & Obstetric Surgical Safety Guidance", "anio": 2024, "url": "https://www.figo.org/resources"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b7-metodologia-investigacion-tesis",
            "numero": 4,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Metodología de la investigación y protocolo de tesis",
            "subtitulo": "Construcción de pregunta PICO y objetivos medibles, selección del diseño epidemiológico en ginecoobstetricia, cálculo de tamaño muestral, bioestadística aplicada, control de sesgos, comités de ética y guías de reporte EQUATOR",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Arquitectura del protocolo de tesis: pregunta PICO, elección entre diseños transversales/casos y controles/cohorte/ECA, pruebas estadísticas según tipo y distribución de variable, sesgos, comités de ética y guías STROBE/CONSORT",
            "preguntaInicial": "Deseas elaborar tu protocolo de tesis de Ginecología y Obstetricia R2 para evaluar si el pinzamiento tardío del cordón reduce la anemia neonatal a los tres meses en nacimientos por cesárea de un hospital público sin aleatorización posible: ¿qué diseño epidemiológico eliges, cómo defines la variable dependiente y los confusores, qué prueba estadística comparará grupos y qué dictámenes éticos obligatorios requieres antes de recolectar el primer expediente?",
            "resumen": {
                "intro": "En el segundo año de la especialidad el residente consolida la transición de lector pasivo de guías a investigador clínico capaz de diseñar un protocolo de tesis riguroso, factible y éticamente impecable. Los errores metodológicos más costosos no ocurren al correr el programa estadístico final, sino al principio: una pregunta mal formulada, un diseño incompatible con la hipótesis, un tamaño muestral insuficiente o la ausencia de aprobación previa por los comités de ética e investigación. Dominar estas bases asegura una tesis publicable y mejora tu lectura crítica de toda la literatura médica.",
                "secciones": [
                    {
                        "titulo": "De la duda clínica en guardia a la pregunta PICO y objetivos",
                        "rotulos": [
                            "Estructura PICO y factibilidad FINER",
                            "Hipótesis nula y alterna claras",
                            "Operacionalización exacta de variables",
                            "Objetivos general y específicos medibles",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b7-svg-metodologia-tesis-r2",
                            "Síntesis visual del protocolo de tesis: pregunta PICO, elección de diseño, estadística aplicada, ética y guías EQUATOR.",
                        ),
                        "puntos": [
                            "Todo protocolo nace de una duda clínica traducida a formato PICO: Población, Intervención o exposición, Comparador y Desenlace medible. Conviene evaluarla además con criterios FINER (factible, interesante, novedosa, ética y relevante) para confirmar disponibilidad real de pacientes en el periodo de tesis.",
                            "Se formulan hipótesis nula (sin diferencia) y alterna (con diferencia clínicamente relevante) únicamente en estudios analíticos; los diseños descriptivos de prevalencia pueden prescindir de contraste formal sin perder validez.",
                            "La operacionalización de variables define para cada dato su concepto, criterio operativo exacto, escala (nominal, ordinal, discreta o continua), unidad y valores posibles. Evita definiciones vagas como «sangrado severo» sin precisar mililitros ni fuente.",
                            "Los objetivos emplean verbos medibles en infinitivo (estimar, comparar, asociar) alineados con título, pregunta y estadística. Nunca prometas causalidad cuando tu diseño transversal solo permite describir asociaciones.",
                        ],
                    },
                    {
                        "titulo": "Diseño de estudios en ginecoobstetricia y medidas de asociación",
                        "rotulos": [
                            "Estudios transversales y prevalencia",
                            "Casos y controles para eventos raros",
                            "Cohortes prospectivas y retrospectivas",
                            "Ensayos clínicos aleatorizados y validez",
                        ],
                        "puntos": [
                            "El estudio transversal mide exposición y desenlace en un mismo corte temporal: resulta rápido, económico e ideal para calcular prevalencia (por ejemplo, prevalencia de anemia ferropriva al inicio del control prenatal) o evaluar pruebas diagnósticas (sensibilidad, especificidad, valores predictivos y curvas ROC). Su limitación cardinal es la ambigüedad temporal, por lo que no permite asegurar qué ocurrió primero entre exposición y enfermedad.",
                            "Los estudios de casos y controles parten del desenlace (pacientes con eclampsia o espectro acreta frente a controles sin la patología) y reconstruyen hacia atrás la exposición previa. Son extraordinariamente útiles en enfermedades raras o con larga latencia en ginecología oncológica, miden la razón de momios (odds ratio) y no pueden calcular incidencia real ni riesgo relativo directo. Elegir controles representativos de la misma población base evita sesgos graves.",
                            "Los estudios de cohorte seleccionan participantes libres del desenlace clasificados según exposición y los siguen en el tiempo (prospectiva o retrospectivamente mediante expedientes completos) para comparar incidencia. Permiten calcular riesgo relativo e intervalo de confianza del 95 por ciento, respetan la secuencia temporal causa-efecto y son apropiados cuando aleatorizar sería antiético (por ejemplo, evaluar desenlaces perinatales tras tabaquismo o preeclampsia).",
                            "El ensayo clínico aleatorizado (ECA) ofrece el nivel más alto de evidencia para eficacia terapéutica o intervenciones quirúrgicas porque la asignación al azar equilibra tanto confusores conocidos como desconocidos, y el enmascaramiento (ciego simple o doble) minimiza sesgos de evaluación. También existen diseños de no inferioridad cuando un tratamiento nuevo busca demostrar eficacia similar al estándar ofreciendo menor toxicidad, costo o invasividad.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un hospital obstétrico ocurren apenas 12 casos de embolia de líquido amniótico en cinco años. Deseas identificar factores de riesgo asociados en tu tesis con recursos limitados. ¿Qué diseño eliges y qué medida de asociación reportas?",
                            "respuesta": "Un estudio de casos y controles (comparando los casos con controles pareados o aleatorios de la misma población obstétrica que no presentaron embolia) y reportar la razón de momios (odds ratio) con su intervalo de confianza al 95 %, dado que el desenlace es sumamente raro para una cohorte prospectiva de un solo centro.",
                        },
                    },
                    {
                        "titulo": "Sesgos, confusión, error aleatorio y tamaño de muestra",
                        "rotulos": [
                            "Sesgos de selección, información y memoria",
                            "Variables confusoras y cómo controlarlas",
                            "Error alfa, error beta y poder estadístico",
                            "Cálculo a priori de tamaño muestral",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-diseno-eca-no-inferioridad",
                            "Principios de diseño comparativo, márgenes de decisión clínica, aleatorización y control de sesgos en investigación biomédica.",
                        ),
                        "puntos": [
                            "El error sistemático o sesgo distorsiona el resultado real en una dirección específica y no se corrige aumentando el tamaño de la muestra. Entre los más frecuentes en tesis ginecoobstétricas destacan el sesgo de selección (incluir solo expedientes completos o pacientes más graves de tercer nivel), el sesgo de medición (distintos calibradores de presión arterial o estimación visual de sangrado) y el sesgo de memoria en encuestas posparto sobre exposiciones previas.",
                            "Una variable confusora se asocia tanto con la exposición como con el desenlace sin formar parte de la vía causal intermedia; por ejemplo, al comparar lactancia y menor obesidad materna, el nivel socioeconómico puede confundir la asociación. La confusión se controla en la fase de diseño mediante restricción, pareamiento o aleatorización, y en la fase de análisis mediante estratificación o modelos de regresión multivariada.",
                            "El error aleatorio surge del azar muestral y define dos umbrales clásicos: el error tipo I o alfa (rechazar la hipótesis nula cuando en realidad era cierta, es decir, un falso positivo; habitualmente fijado en 0.05) y el error tipo II o beta (no detectar una diferencia real existente, un falso negativo; habitualmente <=0.20, equivalente a un poder estadístico de 80 por ciento o superior). Un valor p menor de 0.05 no equivale automáticamente a relevancia clínica.",
                            "El tamaño de muestra se calcula antes de iniciar la recolección según el objetivo principal: nivel de confianza, poder estadístico, magnitud mínima clínicamente relevante esperada, variabilidad o prevalencia basal y un porcentaje adicional de posibles pérdidas (10 a 20 por ciento). Un estudio sin poder suficiente desperdicia tiempo y recursos, mientras que una muestra gigantesca puede hallar diferencias estadísticamente significativas pero clínicamente irrelevantes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tu protocolo compara dos esquemas analgésicos poscesárea y obtiene p = 0.03 con diferencia media de 0.2 puntos en una escala visual de dolor de 0 a 10 en 900 pacientes. ¿Cómo interpretas significancia estadística frente a relevancia clínica?",
                            "respuesta": "Existe significancia estadística (p <0.05, baja probabilidad de error tipo I), pero una reducción de 0.2 puntos en escala 0–10 carece de relevancia clínica real para la paciente; además debes reportar siempre el tamaño del efecto e intervalo de confianza al 95 %.",
                        },
                    },
                    {
                        "titulo": "Bioestadística aplicada: elección correcta de pruebas e interpretación",
                        "rotulos": [
                            "Normalidad y estadística descriptiva",
                            "Comparación de variables cuantitativas",
                            "Comparación de variables cualitativas",
                            "Modelos multivariados y supervivencia",
                        ],
                        "puntos": [
                            "El primer paso antes de comparar grupos consiste en evaluar la distribución de cada variable cuantitativa mediante inspección gráfica (histograma, gráfico Q-Q) y pruebas formales como Shapiro-Wilk o Kolmogorov-Smirnov. Si la distribución es normal o simétrica, se resume con media y desviación estándar; si es asimétrica o existen valores extremos —muy común en pérdida sanguínea o estancia hospitalaria—, se utiliza mediana y rango intercuartílico.",
                            "Para comparar dos grupos independientes con variable cuantitativa normal se emplea t de Student (y ANOVA de una vía para tres o más grupos); si la variable es no paramétrica o asimétrica se aplica U de Mann-Whitney (o Kruskal-Wallis para tres o más grupos). Cuando las mediciones son pareadas en la misma paciente antes y después de una intervención (por ejemplo, hemoglobina pre y posparto), corresponden t pareada o prueba de rangos con signo de Wilcoxon.",
                            "Las variables categóricas se presentan como frecuencias absolutas y porcentajes. Para contrastar proporciones entre grupos independientes se usa chi cuadrada de Pearson siempre que todas las frecuencias esperadas sean al menos 5; cuando existen casillas pequeñas esperadas menores de 5 resulta obligatoria la prueba exacta de Fisher. En datos categóricos pareados (antes-después dicotómicos) se utiliza la prueba de McNemar.",
                            "Cuando el objetivo exige ajustar simultáneamente por varios confusores, se emplea regresión lineal múltiple (desenlace continuo), regresión logística (desenlace binario, reportando razones de momios ajustadas) o regresión de Cox (tiempo hasta evento como supervivencia libre de enfermedad en oncología ginecológica con datos censurados, reportando cocientes de riesgo instantáneo o hazard ratios). Siempre acompaña las pruebas con intervalos de confianza al 95 por ciento.",
                        ],
                    },
                    {
                        "titulo": "Comités de ética, investigación y protección de población obstétrica",
                        "rotulos": [
                            "Tres pilares: Helsinki 2024, Belmont y LGA",
                            "Aprobación previa obligatoria por comités",
                            "Consentimiento informado en investigación",
                            "Confidencialidad y población vulnerable",
                        ],
                        "puntos": [
                            "Toda investigación en seres humanos en México se rige por el Reglamento de la Ley General de Salud en Materia de Investigación para la Salud, la Declaración de Helsinki (revisión 2024 de la Asociación Médica Mundial) y los principios éticos del Informe Belmont: respeto por las personas (autonomía), beneficencia (maximizar beneficios y minimizar daños) y justicia (selección equitativa de participantes). La protección de la dignidad y derechos del participante prevalece siempre sobre el interés científico.",
                            "Ningún residente puede recopilar datos prospectivos, aplicar encuestas ni extraer expedientes clínicos antes de contar con el dictamen aprobatorio por escrito del Comité de Investigación y del Comité de Ética en Investigación (y Comité de Bioseguridad si intervienen agentes biológicos, radiación o tejidos), con registro institucional vigente. Recolectar primero y pedir permiso después invalida éticamente el protocolo y vulnera la normativa mexicana.",
                            "El consentimiento informado en investigación debe redactarse en lenguaje claro, accesible y sin tecnicismos, explicando propósito, procedimientos, duración, riesgos previsibles, posibles beneficios, alternativas, gratuidad, ausencia de represalias si declina o se retira y datos de contacto del investigador y comité de ética. En estudios retrospectivos de expedientes sin riesgo, el comité puede evaluar dispensa justificada garantizando disociación de datos personales.",
                            "En Ginecología y Obstetricia se trabaja frecuentemente con mujeres embarazadas, adolescentes menores de edad (que requieren asentimiento informado más consentimiento de tutor conforme a ley) y pacientes en trabajo de parto o duelo perinatal. Estas poblaciones ameritan salvaguardas especiales: jamás se solicita firma de investigación bajo dolor activo no controlado o urgencia aguda sin capacidad plena, y toda base de datos debe anonimizarse mediante códigos separados resguardando confidencialidad estricta.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tu asesor te sugiere ir adelantando la captura de 80 expedientes de cesárea en una hoja de cálculo personal con nombres completos y teléfonos mientras el Comité de Ética revisa tu protocolo el próximo mes. ¿Qué dos fallas éticas ocurren?",
                            "respuesta": "1) Iniciar recolección de datos sin dictamen aprobatorio previo ni dispensa formal de consentimiento del Comité de Ética e Investigación; 2) almacenar identificadores personales directos (nombre y teléfono) en un equipo personal sin anonimización ni cifrado, violando confidencialidad y normativa de protección de datos.",
                        },
                    },
                    {
                        "titulo": "Integridad científica, cronograma y guías de reporte EQUATOR",
                        "rotulos": [
                            "Guías STROBE, CONSORT, PRISMA y CARE",
                            "Cuidado contra plagio y manipulación de datos",
                            "Registro de ensayos y ciencia abierta",
                            "Cronograma realista y cierre del protocolo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-bioestadistica-cox-metaanalisis",
                            "Lectura estructurada de análisis de supervivencia, intervalos de confianza, metaanálisis y heterogeneidad para discusión crítica de tesis.",
                        ),
                        "puntos": [
                            "Para garantizar transparencia y facilitar la futura publicación en revistas indexadas, redacta tu protocolo y manuscrito apoyándote en las listas de verificación de la red EQUATOR: STROBE para estudios observacionales (cohorte, casos y controles y transversales), CONSORT 2025 para ensayos clínicos aleatorizados (en conjunto con SPIRIT para protocolos), PRISMA para revisiones sistemáticas y metaanálisis, STARD para exactitud diagnóstica y CARE para reportes de caso.",
                            "La integridad científica exige tolerancia cero frente al plagio (incluido el autoplagio sin cita), la fabricación o falsificación de datos, la manipulación selectiva de valores p (p-hacking) y la exclusión oculta de resultados negativos. Mantén un cuaderno o bitácora reproducible de código y decisiones estadísticas; declarar financiamiento y conflictos de interés protege la credibilidad del autor y de la institución.",
                            "Si tu protocolo corresponde a un ensayo clínico prospectivo, el registro previo en una plataforma pública internacional (como ClinicalTrials.gov o registros reconocidos por la OMS) antes de reclutar a la primera participante es requisito ético de Helsinki y condición editorial obligatoria. Así se evita el sesgo de publicación y el cambio oportunista de desenlaces primarios después de ver los datos.",
                            "Un buen protocolo culmina con un cronograma de Gantt realista que contemple revisión bibliográfica, aprobación por comités, prueba piloto del instrumento, recolección, depuración de base de datos, análisis estadístico, redacción de tesis y preparación de manuscrito, acompañado de una estimación clara de recursos humanos y materiales. Una prueba piloto con 5 a 10 casos detecta errores de captura antes de invertir meses en todo el universo muestral.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección rápida de prueba estadística según variables y distribución",
                    "columnas": ["Desenlace / comparación", "Paramétrica (normal)", "No paramétrica / categórica"],
                    "filas": [
                        ["2 grupos independientes", "t de Student independiente", "U de Mann-Whitney"],
                        ["3 o más grupos independientes", "ANOVA de una vía", "Kruskal-Wallis"],
                        ["2 mediciones pareadas", "t de Student pareada", "Wilcoxon (rangos con signo)"],
                        ["Proporciones independientes", "Chi cuadrada (esperados >=5)", "Exacta de Fisher (esperados <5)"],
                        ["Ajuste multivariable / tiempo", "Regresión lineal múltiple", "Logística (OR) o Cox (HR)"],
                    ],
                },
                "banderas_rojas": [
                    "Recolectar encuestas, muestras o expedientes clínicos antes de obtener aprobación escrita de los Comités de Investigación y Ética en Investigación.",
                    "Aplicar prueba t de Student y reportar media con desviación estándar en variables muy asimétricas (como mililitros de sangrado) sin verificar normalidad.",
                    "Almacenar nombres, CURP o teléfonos de pacientes en hojas de cálculo personales sin cifrar ni disociar mediante códigos anónimos.",
                    "Afirmar causalidad definitiva a partir de una asociación hallada en un estudio transversal retrospectivo o confundir p <0.05 con relevancia clínica.",
                    "Solicitar consentimiento de investigación en plena fase activa de parto doloroso o emergencia obstétrica sin condiciones de autonomía plena.",
                ],
                "perlas": [
                    "Alinea siempre título, pregunta PICO, objetivo general, diseño y plan estadístico: si uno no encaja con los demás, los revisores lo detectan en segundos.",
                    "Casos y controles miden razón de momios (odds ratio) y son óptimos para eventos obstétricos raros; solo las cohortes estiman incidencia y riesgo relativo directo.",
                    "El error tipo I (alfa) es el falso positivo; el error tipo II (beta) es el falso negativo que se controla calculando tamaño muestral para poder >=80 %.",
                    "Cuando las frecuencias esperadas en una tabla 2×2 son menores a 5, cambia chi cuadrada por la prueba exacta de Fisher.",
                    "Evalúa normalidad antes de describir o contrastar: media ± DE y t de Student si es simétrica; mediana con rango intercuartílico y Mann-Whitney si es sesgada.",
                    "Usa las listas EQUATOR (STROBE, CONSORT 2025, PRISMA, STARD) desde el protocolo para escribir directamente con estándar de publicación.",
                ],
            },
            "guion": {
                "entrada": "En este cuarto tema construimos paso a paso el protocolo de tesis de Ginecología y Obstetricia R2. Un buen diseño no solo agiliza tu titulación, sino que afila tu criterio para leer críticamente cualquier estudio o guía internacional.",
                "puentes": [
                    "Empecemos transformando una duda de guardia en una pregunta PICO clara, factible y con variables operacionalizadas.",
                    "Revisemos cómo elegir entre estudio transversal, casos y controles, cohorte o ensayo clínico aleatorizado según la hipótesis.",
                    "Analicemos los sesgos más frecuentes, el control de confusión y la importancia del tamaño muestral para evitar falsos negativos.",
                    "Pasemos a la bioestadística aplicada: qué prueba elegir según normalidad, pareamiento y número de grupos.",
                    "Revisemos el marco ético obligatorio en México: comités de investigación y ética, Declaración de Helsinki 2024 y protección obstétrica.",
                    "Cerremos con integridad científica, ciencia abierta y el uso práctico de las guías EQUATOR como STROBE, CONSORT 2025 y PRISMA.",
                ],
                "cierre": "Invierte la mayor energía al inicio del protocolo: una buena pregunta, un diseño honesto, estadística pertinente y ética intachable hacen que tu tesis fluya sola.",
            },
            "tarjetas": [
                card("¿Qué representan las siglas PICO y FINER al redactar un protocolo de tesis en ginecoobstetricia?", "PICO define Población, Intervención/exposición, Comparador y Desenlace (Outcome); FINER evalúa si la pregunta es Factible, Interesante, Novedosa, Ética y Relevante."),
                card("¿Cuál es la principal limitación metodológica de un estudio transversal al estudiar factores de riesgo obstétricos?", "La ambigüedad temporal: al medir exposición y desenlace simultáneamente no permite demostrar causalidad ni qué ocurrió primero, solo prevalencia y asociación."),
                card("¿Qué diseño observacional resulta ideal para investigar factores de riesgo de un evento obstétrico muy raro y qué medida de asociación reporta?", "Estudio de casos y controles, cuya medida principal es la razón de momios (odds ratio) con intervalo de confianza al 95 %, sin poder estimar incidencia poblacional directa."),
                card("¿En qué se diferencia una variable confusora de una variable intermediaria en la vía causal?", "El confusor se asocia independientemente tanto con la exposición como con el desenlace sin estar en la cadena causal; puede distorsionar la asociación si no se controla en diseño o análisis multivariado."),
                card("En contraste de hipótesis, ¿qué significan el error tipo I (alfa), el error tipo II (beta) y el poder estadístico?", "Alfa es falso positivo (rechazar una hipótesis nula verdadera, usualmente <=0.05); beta es falso negativo (no detectar un efecto real, usualmente <=0.20) y poder es 1 − beta (>=80 %)."),
                card("En una tesis ginecoobstétrica, ¿qué diferencia operativa existe entre significancia estadística y relevancia clínica?", "La significancia estadística (p <0.05) solo indica baja probabilidad de que el hallazgo se deba al azar; la relevancia clínica valora si el tamaño del efecto e intervalo de confianza realmente benefician a la paciente."),
                card("¿Qué prueba estadística no paramétrica sustituye a la t de Student independiente cuando una variable cuantitativa como sangrado tiene distribución asimétrica?", "La prueba U de Mann-Whitney, resumiendo los datos con mediana y rango intercuartílico en lugar de media y desviación estándar."),
                card("¿Cuándo debe utilizarse la prueba exacta de Fisher en lugar de la chi cuadrada de Pearson al comparar proporciones independientes?", "Cuando alguna casilla de la tabla de contingencia presenta una frecuencia esperada menor a 5 observaciones."),
                card("¿Qué modelo de regresión multivariable se emplea para tiempo hasta un evento con datos censurados en oncología ginecológica y qué medida reporta?", "Regresión de riesgos proporcionales de Cox, que estima cocientes de riesgo instantáneo (hazard ratios) ajustados con intervalos de confianza al 95 %."),
                card("¿Qué dictámenes institucionales deben obtenerse antes de reclutar pacientes o recolectar expedientes para un protocolo de tesis en México?", "Aprobación escrita previa del Comité de Investigación y del Comité de Ética en Investigación (y Bioseguridad cuando proceda), además de garantizar anonimización de datos."),
                card("¿Qué tres principios éticos fundamentales del Informe Belmont sustentan la investigación clínica en mujeres embarazadas?", "Respeto por las personas (autonomía y protección de vulnerables), beneficencia (maximizar beneficios y minimizar daños) y justicia (selección equitativa sin explotación)."),
                card("En la red EQUATOR, ¿qué guía de reporte corresponde respectivamente a estudios observacionales, ensayos aleatorizados y revisiones sistemáticas?", "STROBE para estudios observacionales (cohorte, casos y controles, transversal), CONSORT 2025 para ensayos clínicos aleatorizados y PRISMA para revisiones sistemáticas y metaanálisis."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Deseas determinar si la anemia en el primer mes poscesárea se asocia a infección de herida revisando retrospectivamente 12 casos raros de fascitis necrotizante y 48 pacientes sin infección del mismo periodo. ¿Qué diseño y medida corresponden?",
                    [
                        ("Ensayo clínico aleatorizado doble ciego y número necesario a tratar", False, "No es ético ni factible aleatorizar exposición a anemia o infección necrotizante."),
                        ("Estudio de casos y controles y razón de momios (odds ratio) con IC 95 %", True, "Exacto: ante un desenlace sumamente raro, casos y controles es el diseño eficiente y estima odds ratio ajustado."),
                        ("Estudio transversal descriptivo y tasa de incidencia acumulada anual", False, "Un corte transversal sin seguimiento ni muestreo base no produce incidencia ni compara eficientemente eventos raros."),
                        ("Metaanálisis de ensayos clínicos con hazard ratio de Cox", False, "Se trata de datos primarios de un hospital, no de síntesis cuantitativa de estudios previos."),
                    ],
                ),
                preg(
                    2,
                    "Al comparar mililitros de sangrado posparto entre dos técnicas quirúrgicas observas una distribución marcadamente sesgada hacia la derecha con varios valores extremos altos. ¿Qué resumen y prueba estadística eliges?",
                    [
                        ("Mediana con rango intercuartílico y prueba U de Mann-Whitney", True, "Correcto: los datos cuantitativos no normales con valores extremos se resumen de forma robusta con mediana/RIC y se comparan con Mann-Whitney."),
                        ("Media con desviación estándar y prueba t de Student pareada", False, "La media se distorsiona por extremos y además los grupos quirúrgicos descritos son independientes, no pareados."),
                        ("Chi cuadrada de Pearson sobre los valores continuos sin agrupar", False, "Chi cuadrada evalúa variables categóricas, no mediciones continuas."),
                        ("Prueba exacta de Fisher porque el sangrado supera 500 mL", False, "Fisher aplica a proporciones con casillas esperadas <5, no a variables cuantitativas continuas."),
                    ],
                ),
                preg(
                    3,
                    "En una tabla de 2×2 que evalúa una complicación infrecuente (únicamente 3 casos esperados en una de las casillas), ¿qué prueba de hipótesis debes reportar?",
                    [
                        ("Prueba t de Student para muestras independientes", False, "La prueba t requiere variable dependiente cuantitativa continua."),
                        ("Regresión lineal múltiple con transformación logarítmica", False, "No corresponde a una tabla de contingencia 2×2 simple con frecuencias pequeñas."),
                        ("Prueba exacta de Fisher", True, "Exacto: cuando cualquier frecuencia esperada es menor de 5 se invalida el supuesto asintótico de chi cuadrada y corresponde Fisher."),
                        ("ANOVA de un factor con corrección de Bonferroni", False, "ANOVA compara medias continuas entre tres o más grupos independientes."),
                    ],
                ),
                preg(
                    4,
                    "Un estudio concluye que un suplemento reduce el dolor posquirúrgico «de forma significativa» (p = 0.04), pero el intervalo de confianza al 95 % para la diferencia media en escala de 0 a 10 abarca de 0.01 a 0.25 puntos. ¿Qué interpretación es correcta?",
                    [
                        ("El suplemento ofrece una reducción gigantesca y obligatoria en todas las pacientes", False, "Una diferencia de hasta 0.25 puntos sobre 10 es prácticamente imperceptible para la paciente."),
                        ("Existe un error tipo II porque p es menor a 0.05", False, "El error tipo II ocurre cuando no se detecta una diferencia real (no significativo), no con p <0.05."),
                        ("El estudio no tiene sesgos porque la muestra seguramente fue pequeña", False, "La muestra pequeña rara vez detecta diferencias de 0.1 puntos; un IC tan estrecho sugiere muestra muy grande."),
                        ("Existe significancia estadística marginal, pero el tamaño del efecto carece de relevancia clínica real", True, "Correcto: p <0.05 no equivale a utilidad clínica; siempre evalúa el tamaño del efecto y su intervalo de confianza."),
                    ],
                ),
                preg(
                    5,
                    "En un protocolo sobre la asociación entre preeclampsia severa y cesárea, ¿qué estrategia corrige un error sistemático de confusión causado por la edad materna y el índice de masa corporal?",
                    [
                        ("Simplemente duplicar el tamaño de la muestra sin ajustar variables", False, "Aumentar la muestra reduce el error aleatorio, nunca el sesgo ni la confusión."),
                        ("Aplicar restricción/pareamiento en el diseño o regresión logística multivariable en el análisis", True, "Exacto: tanto el control en diseño como los modelos ajustados neutralizan el efecto confusor de covariables."),
                        ("Excluir aleatoriamente a las pacientes cuyos datos confirmen la hipótesis nula", False, "Eliminar datos de forma selectiva constituye manipulación indebida y falsificación científica."),
                        ("Cambiar la prueba estadística a Wilcoxon para eliminar confusores automáticamente", False, "Una prueba bivariada no paramétrica no ajusta por terceras variables confusoras."),
                    ],
                ),
                preg(
                    6,
                    "Un residente desea publicar un estudio observacional de cohorte sobre factores predictores de dehiscencia de histerorrafia. ¿Qué lista de verificación de la red EQUATOR debe guiar la redacción de su manuscrito?",
                    [
                        ("CARE", False, "CARE aplica exclusivamente a reportes de caso clínico."),
                        ("PRISMA", False, "PRISMA corresponde a revisiones sistemáticas y metaanálisis."),
                        ("STROBE", True, "Correcto: STROBE es el estándar internacional para reportar estudios observacionales (cohorte, casos y controles y transversales)."),
                        ("CONSORT 2025", False, "CONSORT 2025 aplica a ensayos clínicos aleatorizados."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es el error más grave si un residente comienza a entrevistar puérperas y capturar variables identificables en su computadora personal antes de recibir dictamen del Comité de Ética en Investigación?",
                    [
                        ("Falta de índice de impacto garantizado en el primer año de residencia", False, "El factor de impacto es secundario frente a las violaciones éticas y legales."),
                        ("Violar la normativa ética nacional e internacional al reclutar sin aprobación previa y exponer datos confidenciales sin anonimización", True, "Exacto: toda investigación en humanos requiere aprobación previa por comités y resguardo estricto de confidencialidad de datos personales."),
                        ("Solo tener que añadir dos referencias más en la introducción de la tesis", False, "Las fallas éticas no se subsanan añadiendo bibliografía; pueden invalidar por completo el proyecto."),
                        ("No haber usado fuente Times New Roman en el consentimiento informado", False, "El formato tipográfico es irrelevante frente a la protección de sujetos humanos."),
                    ],
                ),
                preg(
                    8,
                    "En una investigación que planea evaluar la supervivencia libre de recurrencia a cinco años tras cirugía de cáncer cervicouterino con pacientes que abandonaron el seguimiento (datos censurados), ¿qué análisis multivariado es el adecuado?",
                    [
                        ("Regresión de riesgos proporcionales de Cox (reportando hazard ratios ajustados)", True, "Correcto: los modelos de Cox manejan tiempo hasta el evento y observaciones censuradas ajustando simultáneamente covariables."),
                        ("Prueba de McNemar para muestras dependientes", False, "McNemar compara proporciones binarias pareadas sin considerar tiempo ni censura."),
                        ("Prueba t pareada antes y después del alta", False, "No modela tiempo de seguimiento ni datos censurados."),
                        ("Cálculo aislado de prevalencia puntual al inicio", False, "La prevalencia puntual ignora la temporalidad y las recurrencias longitudinales."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Construcción y aprobación de protocolo de tesis en preeclampsia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Quieres investigar en tu hospital si la obesidad pregestacional aumenta el riesgo de endometritis poscesárea siguiendo a 300 gestantes desde el ingreso a quirófano hasta los 30 días posparto, sin asignar ninguna intervención experimental. ¿Qué diseño seleccionas y qué medida reportarás?",
                        "opciones": [
                            {"t": "Ensayo clínico aleatorizado doble ciego asignando obesidad al azar", "ok": False, "ir": "n1", "fb": "No es posible ni ético aleatorizar un factor de riesgo como la obesidad."},
                            {"t": "Cohorte prospectiva calculando incidencia acumulada y riesgo relativo con intervalo de confianza al 95 %", "ok": True, "ir": "n2", "fb": "Alineación metodológica perfecta: respetas temporalidad causa-efecto y estimas riesgo relativo directo."},
                            {"t": "Reporte de caso clínico único siguiendo la guía CONSORT", "ok": False, "ir": "n1", "fb": "Un caso no estima riesgo y CONSORT aplica solo a ensayos aleatorizados."},
                        ],
                    },
                    "n2": {
                        "texto": "El cálculo de tamaño muestral te arroja 260 pacientes para poder del 80 % y alfa 0.05 (más 15 % por posibles pérdidas = 300). En tu plan estadístico debes ajustar por diabetes gestacional y ruptura prematura de membranas sobre el desenlace binario «endometritis sí/no». ¿Qué modelo eliges?",
                        "opciones": [
                            {"t": "Regresión logística multivariable reportando razones de momios ajustadas e IC 95 %", "ok": True, "ir": "n3", "fb": "Excelente elección: permite ajustar múltiples confusores simultáneos sobre un desenlace dicotómico."},
                            {"t": "Solo prueba t de Student simple sin considerar covariables", "ok": False, "ir": "n2", "fb": "La prueba t requiere desenlace continuo y no controla confusores."},
                            {"t": "Prueba exacta de Fisher sin ajustar diabetes ni ruptura de membranas", "ok": False, "ir": "n2", "fb": "Fisher es bivariada y no corrige confusión multivariable."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de iniciar el reclutamiento en tococirugía, ¿qué requisito ético y de reporte debes cumplir primero?",
                        "opciones": [
                            {"t": "Capturar primero a las primeras 50 pacientes en un grupo de mensajería instantánea y luego pedir permiso", "ok": False, "ir": "n3", "fb": "Incumple la aprobación previa obligatoria y expone datos sensibles de pacientes en redes no seguras."},
                            {"t": "Obtener dictamen aprobatorio escrito de los Comités de Investigación y Ética, consentimiento informado claro (fuera de urgencia aguda), anonimizar base de datos y seguir lista STROBE", "ok": True, "ir": "fin", "fb": "Rigor completo: cumples normativa mexicana, Declaración de Helsinki 2024 y estándar editorial STROBE."},
                            {"t": "Prescindir de consentimiento y comités porque solo usarás datos clínicos cotidianos", "ok": False, "ir": "n3", "fb": "Todo protocolo prospectivo con seguimiento telefónico o contacto requiere evaluación por comités y consentimiento."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Estructuraste correctamente tu protocolo de tesis R2: cohorte prospectiva, regresión logística ajustada, aprobación previa de comités de ética, anonimización y lista STROBE.",
                    },
                },
            },
            "guias": [
                {"nombre": "WMA Declaration of Helsinki — Ethical Principles for Medical Research Involving Human Participants", "anio": 2024, "url": "https://www.wma.net/policies-post/wma-declaration-of-helsinki-ethical-principles-for-medical-research-involving-human-participants/"},
                {"nombre": "EQUATOR Network — CONSORT 2025, STROBE and PRISMA Reporting Guidelines", "anio": 2025, "url": "https://www.equator-network.org/"},
                {"nombre": "STROBE Statement — Strengthening the Reporting of Observational Studies in Epidemiology", "anio": 2024, "url": "https://www.strobe-statement.org/"},
                {"nombre": "Diario Oficial de la Federación — Normativa y Reglamento de Investigación en Salud en México", "anio": 2024, "url": "https://www.dof.gob.mx/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b7-bioetica-reproduccion-ile",
            "numero": 5,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Bioética en reproducción y embarazo",
            "subtitulo": "Autonomía reproductiva y consentimiento informado, marco jurídico mexicano vigente de la interrupción legal del embarazo (SCJN y NOM-046-SSA2-2005), límites constitucionales de la objeción de conciencia y confidencialidad clínica libre de estigma",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Principios bioéticos en salud reproductiva, autonomía y consentimiento informado, sentencias SCJN (AI 148/2017, AI 54/2018 y AR 267/2023), ruta NOM-046 por violación y límites de objeción de conciencia",
            "preguntaInicial": "Acude al servicio de urgencias una adolescente de 15 años embarazada de 9 semanas que refiere violación sexual reciente y solicita interrupción del embarazo; un colega de guardia declara ser objetor de conciencia y pretende negarle el ingreso y exigirle primero denuncia ante el Ministerio Público: ¿qué establece el marco jurídico mexicano vigente (NOM-046-SSA2-2005 y criterios SCJN), qué deber ético ineludible tiene el médico objetor y cómo proteges la confidencialidad y seguridad de la paciente?",
            "resumen": {
                "intro": "En Ginecología y Obstetricia cada decisión clínica se vincula con derechos humanos: autonomía corporal, confidencialidad y acceso libre de violencia y discriminación. En México, la NOM-046-SSA2-2005 y las resoluciones de la Suprema Corte de Justicia de la Nación transformaron este marco. Dominar sus principios bioéticos y jurídicos asegura una atención empática, segura y conforme a la ley para toda mujer o persona gestante.",
                "secciones": [
                    {
                        "titulo": "Principios bioéticos en reproducción y autonomía de la paciente",
                        "rotulos": [
                            "Cuatro principios bioéticos aplicados a GyO",
                            "Autonomía reproductiva y capacidad de decisión",
                            "Beneficencia frente a paternalismo médico",
                            "No discriminación y trato libre de estigma",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b7-svg-bioetica-reproduccion",
                            "Síntesis visual de bioética reproductiva: autonomía, criterios SCJN, atención bajo NOM-046-SSA2-2005 y límites de objeción de conciencia.",
                        ),
                        "puntos": [
                            "La bioética clínica clásica se apoya en cuatro pilares inseparables: autonomía (respeto a la decisión libre e informada de la paciente sobre su cuerpo y proyecto de vida), beneficencia (actuar en favor de su bienestar integral físico y emocional), no maleficencia (evitar daños físicos, morales o retrasos evitables) y justicia (asegurar acceso equitativo a atención de calidad sin barreras socioeconómicas, culturales ni geográficas). En obstetricia estos principios no son abstractos, sino guías de conducta en cada consulta.",
                            "La autonomía reproductiva parte de reconocer que toda mujer o persona gestante con capacidad de discernimiento es sujeto pleno de derechos y no un simple medio biológico. El profesional de salud aporta evidencia científica comprensible, alternativas terapéuticas reales y riesgos comparativos en lenguaje sencillo; corresponde exclusivamente a la paciente ponderar sus valores, situación familiar, proyecto vital y creencias para otorgar o rechazar un procedimiento.",
                            "El paternalismo médico tradicional —asumir que el médico decide «lo mejor» sin escuchar o imponiendo preferencias personales— lesiona la dignidad y deteriora la confianza clínica. Incluso cuando una decisión no coincide con la opinión personal del residente, la respuesta ética exige acompañar sin sermones, presiones emocionales, juicios morales ni lenguaje estigmatizante. La deliberación respetuosa favorece decisiones más seguras y apego al seguimiento posatención.",
                            "El principio de justicia prohíbe cualquier forma de discriminación basada en edad, estado civil, identidad, origen étnico, nivel socioeconómico, antecedentes obstétricos o motivo de consulta. La atención humanizada abarca tanto a quien decide continuar un embarazo de alto riesgo como a quien solicita anticoncepción definitiva, tratamiento de infertilidad o interrupción legal del embarazo, manteniendo exactamente el mismo estándar técnico de seguridad y calidez.",
                        ],
                    },
                    {
                        "titulo": "Consentimiento informado, confidencialidad y secreto profesional",
                        "rotulos": [
                            "Elementos esenciales del consentimiento válido",
                            "Rechazo informado de intervenciones obstétricas",
                            "Confidencialidad y protección del expediente",
                            "Límites excepcionales y violencia obstétrica",
                        ],
                        "puntos": [
                            "Conforme a la Norma Oficial Mexicana NOM-004-SSA3-2012 del expediente clínico, el consentimiento informado es un proceso continuo de diálogo y nunca un simple formato firmado con prisa en la camilla. Para ser válido requiere cuatro elementos: capacidad de decisión, información veraz y suficiente (diagnóstico, beneficios, riesgos, alternativas y opción de no intervenir), comprensión verificada sin coerción y voluntariedad revocable en cualquier momento previo al procedimiento.",
                            "En obstetricia es frecuente enfrentar el desacuerdo entre la recomendación médica y la elección de la paciente, por ejemplo, ante una cesárea electiva propuesta o un parto vaginal tras cesárea. Mientras la paciente esté consciente y competente, tiene derecho al rechazo informado tras explicársele con transparencia los riesgos maternos y fetales; se documenta cuidadosamente la deliberación y la firma en el expediente sin recurrir a amenazas ni abandono asistencial.",
                            "La confidencialidad y el secreto profesional obligan a todo el personal —incluidos residentes en formación, enfermería y trabajo social— a resguardar estrictamente diagnósticos, motivo de consulta, resultados de laboratorio y decisiones reproductivas. Está prohibido revelar información sensible a pareja, suegros, familiares no autorizados o empleadores sin consentimiento explícito de la paciente, así como fotografiar expedientes o comentar casos identificables en pasillos o aplicaciones de mensajería.",
                            "La única restricción al deber de reserva ocurre ante supuestos legales específicos (como mandato judicial fundado o notificación obligatoria de riesgos epidemiológicos o sospecha de violencia en menores conforme a la ley). Por otro lado, realizar procedimientos invasivos sin consentimiento, negar analgesia, emitir burlas, condicionar el alta o esterilizar sin autorización constituyen graves violaciones de derechos humanos calificadas como violencia obstétrica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante tu guardia, la pareja de una mujer de 26 años atendida por aborto espontáneo incompleto se acerca a la central de enfermería exigiendo ver el expediente y saber si se trató de un embarazo interrumpido voluntariamente. ¿Cómo respondes?",
                            "respuesta": "Proteges la confidencialidad explicando con respeto pero firmeza que la información del expediente clínico es estrictamente confidencial y solo puede compartirse con terceros mediante autorización expresa de la propia paciente. Jamás entregas datos clínicos ni conjeturas sobre la causa del aborto sin su consentimiento.",
                        },
                    },
                    {
                        "titulo": "Marco jurídico mexicano vigente de la ILE: criterios de la SCJN",
                        "rotulos": [
                            "AI 148/2017: fin de la criminalización absoluta",
                            "Amparo en Revisión 267/2023 en ámbito federal",
                            "Armonización entre normativa federal y estatal",
                            "Deber de información clínica actualizada",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-bioetica-futilidad-dilemas",
                            "Metodología de deliberación bioética ante dilemas clínicos complejos: ponderación entre autonomía, beneficencia, proporcionalidad terapéutica y no abandono.",
                        ),
                        "puntos": [
                            "En septiembre de 2021, el Pleno de la Suprema Corte de Justicia de la Nación (SCJN) resolvió por unanimidad la Acción de Inconstitucionalidad 148/2017, estableciendo un criterio histórico vinculante: es inconstitucional criminalizar de manera absoluta el aborto voluntario en los códigos penales, pues ello viola la dignidad humana, la autonomía reproductiva, el libre desarrollo de la personalidad y el derecho a la salud de las mujeres y personas con capacidad de gestar.",
                            "Posteriormente, mediante el Amparo en Revisión 267/2023, la Primera Sala de la SCJN extendió este estándar hacia el Código Penal Federal, determinando la inconstitucionalidad de los tipos penales que sancionan la interrupción voluntaria del embarazo a nivel federal y precisando que el personal de salud e instituciones federales deben garantizar el acceso oportuno a este servicio sin ser criminalizados ni impedir su prestación por temor punitivo.",
                            "En la práctica cotidiana en México, la regulación penal y sanitaria combina criterios constitucionales federales con reformas progresivas en códigos estatales y protocolos institucionales. Por ello, todo residente debe conocer tanto los criterios federales de la SCJN como la legislación local vigente de su entidad federativa (plazos para interrupción voluntaria y causales vigentes como riesgo para la salud o la vida, violación, malformación grave o inseminación no consentida) evitando aplicar restricciones obsoletas.",
                            "Desde la perspectiva clínica y preventiva de la Organización Mundial de la Salud, garantizar acceso oportuno a servicios seguros de aborto (con medicamentos basados en evidencia como mifepristona y misoprostol o aspiración manual endouterina según edad gestacional) reduce drásticamente la mortalidad materna por aborto inseguro. Retrasar trámites, solicitar comités innecesarios cuando no aplican o dar información errónea sobre plazos constituye una barrera injustificada.",
                        ],
                    },
                    {
                        "titulo": "Atención por violencia sexual y NOM-046-SSA2-2005",
                        "rotulos": [
                            "Criterio central: no exigir denuncia penal previa",
                            "Requisitos documentales y buena fe médica",
                            "Atención en adolescentes y menores de 12 años",
                            "Paquete clínico integral y protección",
                        ],
                        "puntos": [
                            "La Norma Oficial Mexicana NOM-046-SSA2-2005 (y su modificación vigente publicada en el Diario Oficial de la Federación) regula los criterios para prevención y atención de la violencia familiar, sexual y contra las mujeres. En el supuesto específico de embarazo derivado de violación sexual, es de observancia obligatoria en todo el Sistema Nacional de Salud y establece que el personal médico no debe exigir denuncia penal previa, averiguación ni autorización del Ministerio Público para brindar el servicio.",
                            "Para acceder a la interrupción del embarazo bajo NOM-046 en personas mayores de 12 años basta una solicitud por escrito bajo protesta de decir verdad en la que se manifieste que el embarazo es producto de violación; el personal de salud debe actuar bajo el principio de buena fe, sin interrogar con escepticismo ni fungir como autoridad ministerial encargada de verificar la veracidad penal del relato. En menores de 12 años la solicitud se realiza por conducto de madre, padre o tutor conforme a norma.",
                            "La atención de la víctima de violencia sexual integra siempre estabilización emocional, exploración médica respetuosa sin revictimización, anticoncepción de emergencia si acude dentro de las primeras 120 horas, profilaxis postexposición para infección por VIH y otras infecciones de transmisión sexual según tiempo transcurrido, actualización de vacunas, manejo de lesiones y ofrecimiento de interrupción segura del embarazo con seguimiento psicológico y anticonceptivo posterior.",
                            "Las instituciones de salud están obligadas a contar con personal no objetor capacitado para garantizar que toda solicitud procedente bajo NOM-046 sea atendida con carácter de urgencia y sin dilaciones administrativas que eleven la edad gestacional o los riesgos. En casos de sospecha de abuso o maltrato infantil se siguen simultáneamente las rutas de notificación y protección ante las procuradurías correspondientes priorizando siempre el interés superior de la menor.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 19 años con embarazo de 8 semanas acude por violación y presenta solicitud escrita bajo protesta de decir verdad. Un jefe de turno solicita que «regrese con el acta firmada del Ministerio Público la próxima semana». ¿Es correcto?",
                            "respuesta": "No. Contraviene directamente la NOM-046-SSA2-2005: no se requiere denuncia penal ni autorización ministerial previa para brindar la interrupción del embarazo por violación. Debe brindarse atención oportuna, respetuosa y segura bajo el principio de buena fe, registrando la solicitud escrita en el expediente clínico.",
                        },
                    },
                    {
                        "titulo": "Objeción de conciencia: límites éticos, legales y deber de derivación",
                        "rotulos": [
                            "AI 54/2018: libertad individual con límites",
                            "Prohibición absoluta de objeción institucional",
                            "Exclusión estricta en urgencias y riesgo vital",
                            "Obligación de información veraz y derivación",
                        ],
                        "puntos": [
                            "La objeción de conciencia protege la integridad moral, ética o religiosa individual del profesional de la salud ante un procedimiento lícito específico; sin embargo, no es un derecho absoluto. Al resolver la Acción de Inconstitucionalidad 54/2018, la SCJN invalidó la redacción ambigua del artículo 10 Bis de la Ley General de Salud y dejó firmes límites claros: la objeción jamás puede menoscabar los derechos humanos ni bloquear el acceso efectivo de las pacientes a los servicios de salud.",
                            "Conforme a la SCJN y al posicionamiento ético de ACOG (Committee Opinion 385), la objeción de conciencia es estrictamente individual y nunca institucional: ningún hospital, clínica pública ni jefatura de servicio puede declararse «objetor» para cancelar la prestación de servicios legales. La autoridad administrativa tiene la obligación de organizar plantillas y turnos con personal no objetor suficiente para garantizar continuidad de la atención.",
                            "Está absoluta y tajantemente prohibido invocar objeción de conciencia en situaciones de urgencia médica, riesgo inmediato para la vida o peligro grave e irreversible para la salud de la paciente (por ejemplo, hemorragia aguda por aborto incompleto séptico, embarazo ectópico roto o preeclampsia grave que requiere interrupción). En toda urgencia prevalece sin excepción el deber de salvar la vida y evitar daño.",
                            "Aun en casos electivos no urgentes, el profesional objetor debe cumplir cuatro deberes ineludibles: informar previamente a la institución su condición para facilitar relevos, abstenerse de juzgar, regañar o imponer sus creencias personales, proporcionar información científica veraz y completa sobre las opciones disponibles y garantizar la derivación efectiva y oportuna hacia un colega o unidad no objetora, evitando cualquier abandono o demora lesiva.",
                        ],
                    },
                    {
                        "titulo": "Dilemas al límite de viabilidad, pérdida gestacional y marco médico-legal",
                        "rotulos": [
                            "Toma de decisiones compartida ante anomalías graves",
                            "Duelo perinatal y acompañamiento compasivo",
                            "Documentación defensiva en expediente NOM-004",
                            "Prevención de quejas CONAMED mediante comunicación",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Marco médico-legal en México: prevención de conflictos, integración correcta del expediente clínico, consentimiento informado y criterios de responsabilidad profesional.",
                        ),
                        "puntos": [
                            "En medicina reproductiva y obstetricia avanzada surgen dilemas complejos como anomalías congénitas incompatibles con la vida, ruptura prematura de membranas previable o patologías maternas graves concurrentes (cáncer, cardiopatía mWHO IV). El abordaje bioético moderno se basa en la toma de decisiones compartida multidisciplinaria: exponer pronóstico real materno y perinatal, opciones de cuidados paliativos perinatales o interrupción terapéutica y respetar la escala de valores de la paciente.",
                            "Cuando ocurre pérdida gestacional espontánea, muerte fetal o interrupción por anomalía letal, la calidad bioética se refleja en el cuidado del duelo perinatal: evitar frases minimizadoras («eres joven, pronto tendrás otro»), usar el nombre elegido si la familia lo desea, permitir despedida respetuosa, ofrecer apoyo psicológico y brindar información clara sobre signos de alarma y anticoncepción posaborto solo en el momento oportuno.",
                            "Una documentación clara, objetiva y cronológica en el expediente clínico conforme a la NOM-004-SSA3-2012 protege tanto a la paciente como al equipo médico. Deben registrarse con letra legible o registro electrónico: edad gestacional fundamentada, consentimiento informado específico firmado, causal o contexto clínico sin juicios de valor, datos de vigilancia de signos vitales, fármacos con dosis y vía, así como constancia de referencia oportuna en caso de objeción de conciencia.",
                            "La gran mayoría de las quejas ante comisiones de arbitraje médico como CONAMED no se originan en errores técnicos aislados, sino en fallas de comunicación, omisión de consentimiento informado, trato despectivo o retrasos injustificados en la atención. Practicar escucha activa, transparencia honesta ante complicaciones y respeto irrestricto a los derechos reproductivos constituye la mejor medicina ética y la protección profesional más sólida.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen jurídico y bioético operativo en México (GyO R2)",
                    "columnas": ["Situación clínica", "Normativa o criterio clave", "Obligación práctica inmediata"],
                    "filas": [
                        ["Interrupción voluntaria", "SCJN AI 148/2017 y AR 267/2023", "Sin criminalización absoluta; verificar marco estatal y atender sin estigma"],
                        ["Embarazo por violación", "NOM-046-SSA2-2005", "No exigir denuncia penal; solicitud escrita bajo protesta (>12 años)"],
                        ["Objeción de conciencia", "SCJN AI 54/2018 y ACOG CO 385", "Estrictamente individual, prohibida en urgencia y con derivación efectiva"],
                        ["Rechazo informado", "NOM-004 y autonomía", "Explicar riesgos con transparencia y documentar sin coerción ni abandono"],
                        ["Confidencialidad", "Secreto profesional y NOM-004", "No revelar diagnóstico a terceros sin consentimiento expreso"],
                    ],
                },
                "banderas_rojas": [
                    "Exigir denuncia penal previa o autorización del Ministerio Público para atender una interrupción por violación conforme a la NOM-046-SSA2-2005.",
                    "Invocar objeción de conciencia institucional o individual ante una urgencia médica obstétrica, aborto séptico, hemorragia o riesgo vital materno.",
                    "Abandonar a la paciente solicitante de un servicio legal sin brindarle información veraz ni derivación oportuna hacia un profesional no objetor.",
                    "Divulgar información del embarazo, aborto o decisión reproductiva a pareja o familiares no autorizados violando el secreto profesional.",
                    "Utilizar juicios morales, presiones emocionales, sermones religiosos o demoras administrativas deliberadas como barreras para obstaculizar el acceso.",
                ],
                "perlas": [
                    "Bajo la NOM-046-SSA2-2005, en violación sexual basta solicitud escrita bajo protesta de decir verdad en mayores de 12 años; jamás exijas denuncia penal previa.",
                    "La objeción de conciencia es un derecho estrictamente individual, nunca institucional, y desaparece por completo ante urgencias o riesgo para la vida o salud grave.",
                    "El profesional objetor conserva dos deberes innegociables: informar con veracidad científica sin juzgar y asegurar la derivación oportuna a personal no objetor.",
                    "Las sentencias AI 148/2017, AI 54/2018 y AR 267/2023 de la SCJN consolidaron la autonomía reproductiva y prohibieron que la objeción bloquee derechos de terceros.",
                    "El consentimiento informado válido (NOM-004) exige capacidad, información suficiente, comprensión verificada y voluntariedad sin coerción.",
                    "La mayoría de las quejas en CONAMED nacen de mala comunicación, trato indigno u omisión en el expediente, no únicamente de eventos adversos técnicos.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque siete con bioética en reproducción y embarazo. Como residente de Ginecología y Obstetricia debes dominar tanto la técnica quirúrgica como el marco de derechos humanos y la legislación mexicana vigente que resguarda a cada paciente.",
                "puentes": [
                    "Empecemos revisando los cuatro principios bioéticos aplicados a la salud reproductiva y por qué debemos superar el paternalismo médico.",
                    "Pasemos al consentimiento informado bajo la NOM-004, el derecho al rechazo informado y la protección estricta de la confidencialidad clínica.",
                    "Analicemos los criterios históricos de la Suprema Corte de Justicia de la Nación sobre despenalización y armonización normativa en México.",
                    "Revisemos la ruta operativa de la NOM-046-SSA2-2005 en casos de embarazo por violación, donde jamás se exige denuncia penal previa.",
                    "Aclararemos los límites exactos de la objeción de conciencia: individual, nunca institucional, prohibida en urgencias y siempre con derivación oportuna.",
                    "Cerremos con dilemas ante anomalías graves, acompañamiento respetuoso en duelo perinatal y documentación sólida para prevenir conflictos médico-legales.",
                ],
                "cierre": "La excelencia en Ginecología y Obstetricia une ciencia, destreza y profundo respeto por la autonomía y la dignidad de cada mujer y persona gestante que confía en tu guardia.",
            },
            "tarjetas": [
                card("¿Qué cuatro principios bioéticos fundamentales orientan la deliberación clínica en reproducción y embarazo?", "Autonomía (decisión informada sobre el propio cuerpo), beneficencia (bienestar integral), no maleficencia (evitar daño o retraso evitable) y justicia (equidad sin discriminación)."),
                card("Conforme a la NOM-004-SSA3-2012, ¿qué cuatro elementos convierten a un consentimiento informado obstétrico en éticamente válido?", "Capacidad de decisión, información veraz y suficiente (riesgos, beneficios y alternativas), comprensión verificada sin coerción y voluntariedad revocable."),
                card("¿Qué principio estableció por unanimidad el Pleno de la SCJN al resolver la Acción de Inconstitucionalidad 148/2017?", "Que es inconstitucional criminalizar de manera absoluta la interrupción voluntaria del embarazo, por vulnerar dignidad humana, autonomía reproductiva, libre desarrollo de la personalidad y derecho a la salud."),
                card("¿Cuál fue el efecto principal del Amparo en Revisión 267/2023 de la SCJN respecto al marco penal federal del aborto en México?", "Determinó la inconstitucionalidad de los tipos penales federales que sancionan el aborto voluntario, ordenando garantizar acceso en instituciones federales sin criminalizar a pacientes ni personal médico."),
                card("Según la NOM-046-SSA2-2005, ¿se requiere denuncia penal previa ante el Ministerio Público para acceder a interrupción del embarazo por violación?", "No. Basta una solicitud escrita bajo protesta de decir verdad en personas mayores de 12 años (actuando bajo buena fe); en menores de 12 años la realiza madre, padre o tutor conforme a norma."),
                card("¿Qué determinó la SCJN en la Acción de Inconstitucionalidad 54/2018 respecto al artículo 10 Bis sobre objeción de conciencia?", "Invalidó su redacción vaga y exigió límites claros para que la libertad de conciencia del personal médico nunca se convierta en una barrera que vulnere el derecho a la salud de las pacientes."),
                card("¿Puede un hospital público o privado declararse «objetor de conciencia institucional» para negar servicios legales de interrupción del embarazo?", "No. Tanto la SCJN como los estándares bioéticos internacionales (ACOG CO 385) establecen que la objeción de conciencia es estrictamente individual, nunca institucional."),
                card("¿En qué escenarios clínicos queda estrictamente prohibido invocar objeción de conciencia?", "En toda urgencia médica, riesgo inmediato para la vida o peligro grave para la salud de la paciente (por ejemplo, hemorragia por aborto séptico, ectópico roto o preeclampsia grave)."),
                card("¿Qué obligaciones ineludibles conserva un médico objetor de conciencia ante una solicitud no urgente de interrupción legal?", "Informar con veracidad científica sin juzgar ni imponer creencias, abstenerse de obstaculizar o abandonar a la paciente y garantizar su derivación oportuna hacia personal o unidad no objetora."),
                card("En caso de violencia sexual aguda reciente, ¿qué intervenciones integrales acompañan la atención además de evaluar el acceso bajo NOM-046?", "Contención emocional sin revictimización, anticoncepción de emergencia (hasta 120 h), profilaxis postexposición para VIH e ITS, vacunación, manejo de lesiones y seguimiento psicológico."),
                card("¿Cuál es la regla ética sobre confidencialidad cuando una pareja o familiar exige conocer sin permiso los detalles de una atención por aborto?", "El secreto profesional prohíbe estrictamente revelar diagnósticos, causa o contenido del expediente clínico a terceros sin autorización expresa de la paciente."),
                card("¿Cuál es la causa raíz más frecuente de inconformidades y quejas médicas en ginecoobstetricia ante instituciones como CONAMED?", "Fallas en la comunicación clínica, omisión o deficiencia en el consentimiento informado, trato irrespetuoso o documentación incompleta en el expediente, más que errores técnicos aislados."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Acude a urgencias una adolescente de 15 años con embarazo de 9 semanas producto de violación sexual y entrega solicitud escrita bajo protesta de decir verdad. ¿Qué requisito adicional exige la NOM-046-SSA2-2005?",
                    [
                        ("Acta certificada de denuncia penal y autorización firmada por un juez familiar", False, "La NOM-046-SSA2-2005 prohíbe exigir denuncia penal o autorización ministerial previa."),
                        ("Dictamen colegiado de tres psiquiatras verificando veracidad del relato", False, "El personal de salud actúa de buena fe y no funge como autoridad penal ni exige peritajes dilatorios."),
                        ("Ninguno adicional para acreditar la violación: se atiende bajo buena fe de forma oportuna, integral y confidencial", True, "Exacto: en mayores de 12 años basta la solicitud escrita bajo protesta de decir verdad acompañada de valoración médica y apoyo integral."),
                        ("Esperar obligatoriamente seis semanas más para confirmar persistencia de la solicitud", False, "Retrasar deliberadamente la atención aumenta la edad gestacional, el riesgo clínico y vulnera sus derechos."),
                    ],
                ),
                preg(
                    2,
                    "El director de un hospital público emite un oficio declarando a toda la institución «objetora de conciencia» para suspender los servicios de interrupción legal del embarazo. ¿Qué postura refleja el marco jurídico mexicano vigente?",
                    [
                        ("Es válido porque los hospitales tienen conciencia moral colectiva equivalente a un individuo", False, "La objeción de conciencia es estrictamente individual y nunca institucional."),
                        ("Es improcedente: la objeción de conciencia es individual y las instituciones deben garantizar personal no objetor suficiente para prestar el servicio", True, "Correcto: acorde con AI 54/2018 de la SCJN y ACOG CO 385, el hospital debe organizar sus recursos para garantizar acceso efectivo."),
                        ("Solo es válido si lo ratifican verbalmente dos médicos del turno vespertino", False, "Ninguna votación interna autoriza a una institución a negar servicios sanitarios legales."),
                        ("Permite también rechazar abortos incompletos hemorrágicos en choque", False, "Las urgencias vitales nunca admiten objeción ni institucional ni individual."),
                    ],
                ),
                preg(
                    3,
                    "Una mujer llega en choque séptico con hemorragia abundante secundaria a aborto incompleto infectado. Un médico de guardia pretende retirarse invocando objeción de conciencia. ¿Qué corresponde?",
                    [
                        ("Respetar su retiro aunque no exista otro médico disponible y la paciente fallezca", False, "Abandonar una urgencia vital constituye grave falta ética, penal y de derechos humanos."),
                        ("Iniciar antibióticos pero negar la evacuación uterina hasta el cambio de turno al día siguiente", False, "Posponer el control del foco séptico en choque séptico obstétrico pone en peligro inminente la vida."),
                        ("Darle de alta con analgésico oral y hoja de referencia abierta", False, "Negar atención de urgencia vital está absolutamente prohibido."),
                        ("Negar la procedencia de la objeción en urgencia vital y estabilizar e intervenir de inmediato para salvar la vida materna", True, "Exacto: cuando la vida o la salud grave están en peligro inmediato jamás aplica la objeción de conciencia."),
                    ],
                ),
                preg(
                    4,
                    "Un ginecoobstetra objetor de conciencia atiende en consulta no urgente a una paciente que solicita orientación sobre interrupción legal del embarazo dentro del marco vigente. ¿Cuál es su conducta ética obligatoria?",
                    [
                        ("Emitir un juicio moral sobre su decisión para persuadirla de continuar el embarazo y despedirla sin alternativas", False, "Imponer creencias personales y obstaculizar el acceso viola autonomía y límites bioéticos (ACOG CO 385)."),
                        ("Retener su expediente y programar una cita hasta tres meses después", False, "Demorar deliberadamente impide el ejercicio seguro y oportuno de derechos."),
                        ("Brindar información científica veraz sin juzgar y realizar derivación oportuna y efectiva hacia un profesional o servicio no objetor", True, "Correcto: protege tanto la integridad moral individual del médico como la salud y autonomía de la paciente sin abandono."),
                        ("Llamar a la pareja y a los padres de la paciente adulta para informarles la solicitud", False, "Revelar información sin consentimiento viola gravemente el secreto profesional."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál fue el criterio central establecido por la SCJN en la Acción de Inconstitucionalidad 148/2017?",
                    [
                        ("Declarar inconstitucional la criminalización absoluta del aborto voluntario por vulnerar dignidad, autonomía reproductiva y derecho a la salud", True, "Exacto: este fallo unánime marcó el estándar constitucional de protección de los derechos reproductivos en México."),
                        ("Prohibir el uso de misoprostol en todo el territorio nacional para hemorragia posparto", False, "La resolución trató derechos constitucionales frente a la criminalización del aborto, no prohibió uterotónicos."),
                        ("Establecer que toda paciente requiere permiso notarial de su cónyuge para anticoncepción", False, "Contradice por completo la autonomía corporal y reproductiva reconocida por la Corte."),
                        ("Derogar la NOM-046-SSA2-2005 en casos de violencia sexual", False, "La NOM-046 permanece vigente y plenamente vinculante."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente consciente y plenamente competente, tras recibir explicación transparente de riesgos maternos y fetales, firma el rechazo informado de una cesárea electiva sugerida. ¿Cómo procede éticamente el equipo?",
                    [
                        ("Sedarla sin su permiso para operar cuanto antes bajo criterio paternalista", False, "Intervenir quirúrgicamente contra la voluntad de una paciente capaz es violencia obstétrica y delito."),
                        ("Expulsarla del hospital inmediatamente negándole cualquier vigilancia ulterior", False, "El rechazo de una intervención no autoriza el abandono médico."),
                        ("Respetar su autonomía, documentar con detalle la deliberación y la firma en el expediente conforme a NOM-004 y continuar ofreciendo atención segura", True, "Correcto: el respeto a la autonomía incluye aceptar decisiones informadas distintas a la recomendación médica sin coerción ni abandono."),
                        ("Solicitar que el personal de limpieza firme en lugar de la paciente para obligar la cirugía", False, "Es ilegal y contrario a toda norma ética."),
                    ],
                ),
                preg(
                    7,
                    "En una mujer de 24 años atendida por pérdida gestacional, su pareja y su madre exigen en la sala de espera leer el expediente clínico y conocer si utilizó medicamentos previos. ¿Cuál es la obligación de la residente?",
                    [
                        ("Leer en voz alta la nota de evolución frente a la sala de espera para transparentar el manejo", False, "Vulneración flagrante de confidencialidad y privacidad."),
                        ("Fotografiar el expediente y enviárselo por mensajería instantánea a la madre", False, "Difundir datos sensibles por medios no autorizados infringe confidencialidad y protección de datos."),
                        ("Solo revelar la causa si la pareja promete no enojarse con la paciente", False, "El secreto profesional no depende de promesas verbales de terceros."),
                        ("Resguardar el secreto profesional informando con respeto que solo puede divulgarse información clínica con autorización expresa de la paciente", True, "Exacto: el expediente clínico pertenece en confidencialidad estricta a la paciente adulta capaz."),
                    ],
                ),
                preg(
                    8,
                    "En el acompañamiento bioético de una pareja tras muerte fetal inesperada a las 28 semanas, ¿qué conducta promueve un duelo perinatal respetuoso y reduce conflictividad?",
                    [
                        ("Minimizar el dolor diciéndoles que «son jóvenes y pronto tendrán otro hijo» y prohibirles despedirse", False, "Estas frases invalidan el duelo y agravan el sufrimiento psicológico."),
                        ("Escucha empática, explicación honesta y clara, respeto a sus deseos de despedida, apoyo psicológico y documentación precisa en el expediente", True, "Correcto: el cuidado humanizado, compasivo y transparente honra la dignidad familiar y previene quejas derivadas de mala comunicación."),
                        ("Evitar hablar con la familia y entregar únicamente un formato administrativo sin explicación", False, "El silencio frío deteriora profundamente la experiencia clínica y multiplica desconfianza."),
                        ("Ocultar información clínica relevante de la causa probable de muerte sin seguimiento", False, "La transparencia honesta y el acompañamiento forman parte esencial de la buena práctica médica."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Adolescente víctima de violencia sexual y objeción en urgencias",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude a urgencias una adolescente de 15 años con embarazo de 9 semanas producto de violación sexual reciente. Entrega solicitud escrita bajo protesta de decir verdad y manifiesta miedo de que se le niegue atención. Tu compañero dice que no la ingresará sin denuncia del Ministerio Público. ¿Qué haces primero?",
                        "opciones": [
                            {"t": "Apoyar la negativa exigiendo primero el acta penal para evitar problemas legales", "ok": False, "ir": "n1", "fb": "Error jurídico: la NOM-046-SSA2-2005 prohíbe exigir denuncia penal previa."},
                            {"t": "Asegurar ingreso confidencial, validar la solicitud escrita bajo protesta de decir verdad bajo buena fe (NOM-046) y activar atención integral sin revictimizar", "ok": True, "ir": "n2", "fb": "Excelente actuación basada en derechos humanos, normativa mexicana vigente y respeto clínico."},
                            {"t": "Llamar a la prensa local y a toda la familia sin permiso de la adolescente", "ok": False, "ir": "n1", "fb": "Violación grave al secreto profesional y al interés superior de la paciente."},
                        ],
                    },
                    "n2": {
                        "texto": "El médico adscrito de turno refiere ser objetor de conciencia individual y se niega a realizar el procedimiento (la paciente está hemodinámicamente estable, sin urgencia vital inmediata). ¿Cuál es el proceder correcto conforme a AI 54/2018 y ética profesional?",
                        "opciones": [
                            {"t": "Declarar a todo el hospital objetor y enviarla a su casa sin información ni cita", "ok": False, "ir": "n2", "fb": "Prohibido: no existe objeción institucional y abandonar a la paciente viola derechos y ética."},
                            {"t": "Permitir que el adscrito objetor la sermonee durante una hora sobre sus creencias personales", "ok": False, "ir": "n2", "fb": "Ningún profesional puede imponer convicciones morales o emitir juicios sobre la paciente."},
                            {"t": "Respetar la objeción estrictamente individual del adscrito, garantizar que la paciente reciba información científica veraz sin juicios y derivarla de inmediato a personal o unidad no objetora", "ok": True, "ir": "n3", "fb": "Equilibrio exacto: proteges tanto la objeción individual permitida como el acceso efectivo e ininterrumpido al servicio."},
                        ],
                    },
                    "n3": {
                        "texto": "Mientras se coordina la derivación al equipo no objetor, un hombre que dice ser familiar exige revisar el expediente clínico y la paciente comienza además con fiebre de 38.8 °C y sangrado abundante con taquicardia de 126 lpm (aborto séptico en urgencia). ¿Cómo respondes?",
                        "opciones": [
                            {"t": "Proteger confidencialidad sin revelar datos al familiar y, al transformarse en urgencia vital, iniciar reanimación, antibióticos y evacuación uterina inmediata sin que proceda objeción de conciencia", "ok": True, "ir": "fin", "fb": "Actuación sobresaliente: mantienes secreto profesional y recuerdas que en urgencia vital desaparece toda objeción."},
                            {"t": "Entregar copia del expediente al familiar y esperar dos días a que llegue el médico no objetor", "ok": False, "ir": "n3", "fb": "Cometes doble falta grave: violar confidencialidad y retrasar el control de foco en urgencia séptica."},
                            {"t": "Egresar a la paciente con receta oral para evitar responsabilidad en el turno", "ok": False, "ir": "n3", "fb": "El aborto séptico hemorrágico es una urgencia vital que jamás debe egresarse."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la deliberación bioética y jurídica en reproducción: NOM-046-SSA2-2005 sin denuncia previa, criterios SCJN vigentes, límites de objeción de conciencia y atención inmediata en urgencia vital.",
                    },
                },
            },
            "guias": [
                {"nombre": "Suprema Corte de Justicia de la Nación (SCJN) — AI 148/2017, AI 54/2018 y AR 267/2023", "anio": 2023, "url": "https://www.scjn.gob.mx/"},
                {"nombre": "Diario Oficial de la Federación — NOM-046-SSA2-2005 (Violencia familiar, sexual y contra las mujeres)", "anio": 2024, "url": "https://www.dof.gob.mx/"},
                {"nombre": "WHO — Abortion Care Guideline (Evidence-based Quality & Human Rights Standards)", "anio": 2022, "url": "https://iris.who.int/"},
                {"nombre": "ACOG Clinical Guidance — Ethics & Limits of Conscientious Refusal (CO 385)", "anio": 2024, "url": "https://www.acog.org/clinical/clinical-guidance"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(7, build_lessons(), anio="R2")
