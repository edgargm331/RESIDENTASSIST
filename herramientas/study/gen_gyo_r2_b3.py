"""Generador de Ginecología y Obstetricia R2 Bloque 3: Cirugía Ginecológica Benigna (Nivel R2).
Produce apps/study/galeria/gyo-r2-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r2-b3-svg-miomatosis-figo",
        "Miomatosis uterina y clasificación FIGO",
        "Mapeo 0–8 · Híbridos 2–5 · Estrategia médica · Miomectomía e histerectomía",
        [
            (
                "FIGO 0–2",
                "Submucosos con distorsión cavitaria",
                "Tipo 0 pediculado, tipo 1 menor a 50 % intramural y tipo 2 desde 50 %. Producen sangrado abundante e infertilidad; candidatos a histeroscopía.",
            ),
            (
                "FIGO 3–4",
                "Intramurales y contacto endometrial",
                "Tipo 3 contacta endometrio siendo 100 % intramural; tipo 4 es intramural puro. Exigen individualizar manejo médico o quirúrgico.",
            ),
            (
                "FIGO 5–8",
                "Subserosos, híbridos y ectópicos",
                "Tipos 5–7 subserosos y tipo 8 cervical o de ligamento ancho. Lesiones transmurales se clasifican como híbridas con doble dígito (por ejemplo 2–5).",
            ),
            (
                "MANEJO R2",
                "Tratamiento escalonado según paridad",
                "DIU-LNG y tranexámico reducen sangrado; agonistas GnRH con add-back optimizan anemia previa. Miomectomía preserva útero; histerectomía es definitiva.",
            ),
        ],
        nota="Descarta embarazo y neoplasia endometrial antes de intervenir; evalúa tamaño, número, ubicación FIGO y deseos reproductivos.",
    )
    write_clinical_svg(
        "gyo-r2-b3-svg-histerectomia-benigna",
        "Histerectomía abdominal y vaginal benigna",
        "Selección de vía ACOG CO 701 · Pedículos secuenciales · Uréter y cúpula vaginal",
        [
            (
                "ELECCIÓN DE VÍA",
                "ACOG CO 701: vía vaginal prioritaria",
                "Menor dolor, sangrado, infección y costo frente a laparotomía cuando la anatomía permite acceso. Laparoscopía si la ruta vaginal no es factible.",
            ),
            (
                "PEDÍCULOS HTV",
                "Secuencia vaginal de abajo hacia arriba",
                "Colpotomía circular, disección vesical, abertura de Douglas, uterosacros, cardinales, arterias uterinas, pedículos fúndicos y cierre apical.",
            ),
            (
                "PEDÍCULOS HTA",
                "Secuencia abdominal de arriba hacia abajo",
                "Ligamentos redondos, infundibulopélvicos o uteroováricos, descenso vesical, uterinas esqueletizadas, cardinales, uterosacros y colpotomía.",
            ),
            (
                "URÉTER Y CÚPULA",
                "Zonas de riesgo y suspensión apical",
                "El uréter cruza bajo la arteria uterina a 1.5–2 cm lateral al cérvix. Fijar uterosacros a la cúpula vaginal previene prolapso posoperatorio.",
            ),
        ],
        nota="Aplica profilaxis antibiótica antes de la incisión, tromboprofilaxis según riesgo y salpingectomía oportunista informada.",
    )
    write_clinical_svg(
        "gyo-r2-b3-svg-endometriosis-adenomiosis",
        "Endometriosis y adenomiosis (enfoque R2)",
        "Fisiopatología · Imagen sin laparoscopía obligada · rASRM y EFI · Manejo escalonado",
        [
            (
                "FISIOPATOLOGÍA",
                "Inflamación pélvica estrógeno-dependiente",
                "Implantes ectópicos fuera del útero inducen fibrosis y dolor; en adenomiosis, glándulas y estroma invaden el miometrio alterando la zona de unión.",
            ),
            (
                "DIAGNÓSTICO",
                "ESHRE 2022 avala imagen dirigida",
                "Ultrasonido transvaginal experto y resonancia magnética detectan endometriomas y enfermedad profunda sin exigir laparoscopía previa obligatoria.",
            ),
            (
                "CLASIFICACIÓN",
                "Estadios rASRM, ENZIAN y puntaje EFI",
                "rASRM gradúa extensión (I–IV) pero no predice intensidad del dolor. El índice EFI orienta pronóstico reproductivo; adenomiosis puede ser focal o difusa.",
            ),
            (
                "TRATAMIENTO",
                "Control hormonal frente a resección selectiva",
                "Primera línea: analgésicos, anticonceptivos combinados, progestágenos o DIU-LNG. Segunda línea: análogos GnRH con add-back. Cirugía si refractariedad.",
            ),
        ],
        nota="Preserva la reserva ovárica evitando fulguración agresiva del hilio; no uses supresión hormonal si la paciente busca embarazo actual.",
    )
    write_clinical_svg(
        "gyo-r2-b3-svg-anexial-torsion-ato",
        "Patología anexial y abdomen agudo ginecológico",
        "Masas benignas · O-RADS · Torsión (detorsión primero) · Absceso tubo-ovárico",
        [
            (
                "MASAS BENIGNAS",
                "Funcionales, teratoma y endometrioma",
                "Quistes simples funcionales suelen remitir solos. Teratoma maduro combina grasa y calcificación (riesgo de torsión); endometrioma es homogéneo.",
            ),
            (
                "O-RADS / IOTA",
                "Estratificación ultrasonográfica de riesgo",
                "O-RADS 2 (<1 % riesgo) agrupa quistes simples típicos. Componente sólido vascular, papilas, tabiques gruesos o ascitis exigen referencia oncológica.",
            ),
            (
                "TORSIÓN ANEXIAL",
                "Emergencia con preservación ovárica",
                "Dolor súbito con náusea y vómito. Flujo Doppler normal no descarta torsión; realiza detorsión laparoscópica conservadora aun si luce oscuro.",
            ),
            (
                "ABSCESO TO",
                "Antibioticoterapia IV y drenaje selectivo",
                "Esquema CDC 2021: ceftriaxona, doxiciclina y metronidazol. Gentamicina con cautela renal. Drenaje guiado si falla en 48–72 h o mide 8 cm o más.",
            ),
        ],
        nota="Descarta embarazo ectópico en toda mujer en edad fértil con dolor pélvico agudo; un absceso roto exige control quirúrgico urgente.",
    )
    write_clinical_svg(
        "gyo-r2-b3-svg-endoscopia-gyo",
        "Cirugía endoscópica ginecológica (R2)",
        "Ergonomía y puertos · Neumoperitoneo CO2 · Laparoscopía básica · Histeroscopía",
        [
            (
                "PUERTOS Y EJE",
                "Ergonomía y entrada peritoneal segura",
                "Monitores al eje visual y triangulación cómoda. Acceso con Veress, técnica abierta de Hasson u óptica; punto de Palmer ante cicatrices medias.",
            ),
            (
                "NEUMOPERITONEO",
                "Presión CO2 y fisiología cardiorrespiratoria",
                "Insuflación transitoria hasta 20–25 mmHg solo al colocar el primer trócar; trabajo habitual 12–15 mmHg. Vigila capnografía, precarga y ventilación.",
            ),
            (
                "TÉCNICA BÁSICA",
                "Salpingectomía y quistectomía ovárica",
                "Usa energía bipolar lejos del uréter y extrae piezas en bolsa contenida. En quistectomía preserva corteza ovárica con tracción gentil.",
            ),
            (
                "HISTEROSCOPÍA",
                "Vaginoscopía y control de déficit hídrico",
                "Ideal en fase folicular temprana (ACOG CO 800). Prefiere solución salina isotónica: pausa si déficit alcanza 2,500 mL o 1,000 mL en hipotónicos.",
            ),
        ],
        nota="Comprueba posición de litotomía neutra y acolchado para evitar neuropatías; sospecha lesión térmica intestinal ante dolor tardío.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b3-miomatosis-uterina-figo",
            "numero": 1,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Miomatosis uterina (clasificación FIGO)",
            "subtitulo": "Clasificación anatómica FIGO 0–8 e híbridos, evaluación clínica e imagenológica, manejo médico (AINEs, tranexámico, DIU-LNG, agonistas y antagonistas GnRH con add-back), miomectomía histeroscópica/abdominal e histerectomía",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mapeo anatómico FIGO 0–8 y lesiones híbridas, abordaje médico escalonado, criterios de miomectomía histeroscópica y abdominal con cierre multicapa e indicación de histerectomía",
            "preguntaInicial": "Atiendes a una paciente de 34 años nuligesta con sangrado menstrual abundante, anemia ferropénica (hemoglobina de 8.7 g/dL) y deseo de embarazo a corto plazo. El ultrasonido reporta un mioma de 3.2 cm que ocupa menos del 50 % del miometrio proyectándose hacia la cavidad y otro subseroso pediculado de 5 cm: ¿cómo clasificas ambos con FIGO, cómo optimizas su anemia antes de quirófano y qué abordaje quirúrgico protege mejor su fertilidad?",
            "resumen": {
                "intro": "Los leiomiomas o miomas uterinos son los tumores sólidos pélvicos benignos más frecuentes en mujeres en edad reproductiva, con prevalencia acumulada cercana al 70 % antes de la menopausia, aunque solo una cuarta parte genera síntomas clínicos relevantes. Para el residente de segundo año de Ginecología y Obstetricia, catalogar cada lesión con la clasificación FIGO no es un trámite descriptivo: determina si el sangrado proviene de distorsión endometrial, define la elegibilidad para miomectomía histeroscópica o abdominal y orienta la consejería reproductiva y hemostática.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología y clasificación anatómica FIGO 0–8",
                        "rotulos": [
                            "Biología monoclonal y respuesta hormonal",
                            "Miomas submucosos: tipos 0, 1 y 2",
                            "Miomas intramurales y subserosos: 3 a 7",
                            "Tipo 8, lesiones híbridas y degeneraciones",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b3-svg-miomatosis-figo",
                            "Esquema de clasificación FIGO 0–8 e híbridos con correspondencia terapéutica entre manejo médico, miomectomía e histerectomía.",
                        ),
                        "puntos": [
                            "Los leiomiomas son neoplasias monoclonales dependientes de estrógenos y progesterona, con abundante matriz extracelular y seudocápsula fibrovascular que permite su enucleación quirúrgica. La edad reproductiva tardía, menarca temprana, nuliparidad, obesidad, hipertensión y antecedentes familiares incrementan su incidencia; durante la menopausia tienden a involucionar al caer la exposición hormonal. Su transformación maligna en leiomiosarcoma ocurre en menos del 0.5 % de los casos operados, pero aumenta progresivamente en la posmenopausia.",
                            "Dentro del sistema PALM-COEIN, FIGO clasifica los miomas submucosos según invasión miometrial: tipo 0 es pediculado completamente intracavitario; tipo 1 es sésil con menos del 50 % intramural; y tipo 2 presenta 50 % o más de extensión intramural. Estos tres grupos explican con mayor frecuencia sangrado uterino anormal, anemia ferropénica, dismenorrea y falla de implantación, además de distorsión del contorno endometrial observada en histeroscopía.",
                            "El tipo 3 contacta directamente el endometrio pero permanece totalmente intramural; el tipo 4 es intramural puro sin tocar mucosa ni serosa. Entre los subserosos, el tipo 5 abarca 50 % o más intramural, el tipo 6 menos del 50 % intramural y el tipo 7 corresponde al subseroso pediculado unido por tallo. Esta diferenciación predice con exactitud si una intervención por vía endometrial logrará alivio o dejará tumor residual significativo.",
                            "El tipo 8 reúne localizaciones extramiometriales como cervical, de ligamento ancho o parásito. Cuando una masa atraviesa desde el endometrio hasta la serosa se denomina híbrida y se nombra con dos dígitos separados por guión (ejemplo: 2–5). Durante el crecimiento rápido o gestación pueden sufrir degeneración hialina, quística, calcificada o roja necrotizante dolorosa, fenómenos benignos que exigen manejo sintomático cuidadoso sin equivaler a malignidad.",
                        ],
                    },
                    {
                        "titulo": "Evaluación clínica, imagen y estudio endometrial preoperatorio",
                        "rotulos": [
                            "Manifestaciones según localización FIGO",
                            "Ultrasonido transvaginal y sonohisterografía",
                            "Resonancia magnética y mapeo quirúrgico",
                            "Biopsia endometrial y tamizaje obligatorio",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Exploración ultrasonográfica dirigida para mapear útero, grosor endometrial y relación anatómica de cada mioma respecto a mucosa y serosa.",
                        ),
                        "puntos": [
                            "La tríada clínica abarca sangrado uterino abundante (más típico en tipos 0–3), síntomas compresivos por volumen (polaquiuria, estreñimiento, hidronefrosis o plenitud pélvica en tipos 4–8) y disfunción reproductiva. Es indispensable cuantificar repercusión hemodinámica, índice de fertilidad deseada, historia obstétrica previa y comorbilidades trombóticas o renales antes de plantear tratamiento.",
                            "El ultrasonido transvaginal es el estudio inicial de elección por su accesibilidad y precisión, complementado con vía abdominal cuando el útero rebasa la pelvis verdadera o el índice de masa corporal limita la ventana. La sonohisterografía con solución salina distingue con nitidez miomas submucosos FIGO 0–2 de pólipos endometriales focales antes de indicar resección histeroscópica.",
                            "La resonancia magnética pélvica se reserva para úteros multimiómatosos gigantes, planeación de miomectomía compleja o sospecha de adenomiosis coexistente y sarcoma. Mediante secuencias anatómicas y funcionales define el margen de miometrio libre hacia la serosa, la vascularidad y la presencia de necrosis atípica que contraindicaría morcelación no contenida.",
                            "Antes de cualquier intervención quirúrgica o terapia hormonal prolongada se debe realizar prueba de embarazo, biometría hemática con ferritina, citología cervical vigente y biopsia endometrial en toda mujer de 45 años o más, o menor de 45 años con sangrado persistente, obesidad, anovulación crónica u otros factores de riesgo de hiperplasia endometrial.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 47 años con sangrado intermitente y útero con dos miomas FIGO 4 de 4 cm acude solicitando programar histerectomía o dispositivo hormonal de inmediato. ¿Qué estudio diagnóstico no puedes omitir antes de definir cirugía o manejo médico?",
                            "respuesta": "Biopsia endometrial (además de citología cervical vigente y prueba de embarazo según clínica). Toda paciente de 45 años o más con sangrado uterino anormal requiere exclusión histológica de hiperplasia o carcinoma endometrial antes de atribuir el cuadro solo a miomas.",
                        },
                    },
                    {
                        "titulo": "Tratamiento médico dirigido y seguridad farmacológica",
                        "rotulos": [
                            "Analgésicos AINEs y ácido tranexámico",
                            "Anticonceptivos hormonales y DIU-LNG 52 mg",
                            "Agonistas y antagonistas GnRH con add-back",
                            "Precauciones en embarazo y lactancia",
                        ],
                        "puntos": [
                            "En mujeres sin deseo inmediato de embarazo y con útero no gravemente distorsionado, la terapia médica controla sangrado y dismenorrea evitando morbilidad quirúrgica. Los antiinflamatorios no esteroideos (naproxeno o ibuprofeno) reducen el flujo menstrual entre 20 y 35 % y el dolor; el ácido tranexámico oral (1.3 g cada 8 horas durante los días de sangrado) disminuye hasta 40–50 % la pérdida hemática sin alterar la ovulación.",
                            "Los anticonceptivos hormonales combinados y los progestágenos orales continuos estabilizan el endometrio y reducen sangrado, aunque su efecto sobre el volumen tumoral es modesto. El dispositivo intrauterino liberador de levonorgestrel de 52 mg (DIU-LNG) ofrece una reducción sobresaliente del sangrado menstrual en miomas FIGO 3–6 sin distorsión cavitaria grave; su tasa de expulsión aumenta cuando existen lesiones submucosas grandes tipos 0–2.",
                            "Los agonistas de GnRH (leuprolida o goserelina) reducen entre 35 y 60 % el volumen uterino y corrigen la anemia ferropénica en un plazo de 3 a 6 meses antes de la cirugía. Los antagonistas orales de GnRH combinados con terapia hormonal de respaldo (add-back con estrógeno y progestina en dosis bajas) controlan el sangrado a largo plazo previniendo bochornos y pérdida de densidad mineral ósea.",
                            "En mujeres con potencial reproductivo, recuerda que los AINEs deben evitarse a partir de las 20 semanas de gestación por riesgo de disfunción renal fetal y oligohidramnios, y están estrictamente contraindicados después de las 30 semanas por cierre prematuro del conducto arterioso. Para analgesia posoperatoria o aguda en puérperas lactando, recuerda que tramadol pertenece al Grupo II controlado en México y debe evitarse en la lactancia por riesgo de depresión respiratoria neonatal grave.",
                        ],
                    },
                    {
                        "titulo": "Miomectomía histeroscópica y evaluación prequirúrgica STEP-W",
                        "rotulos": [
                            "Indicaciones ideales en tipos 0, 1 y 2",
                            "Clasificación STEP-W de Lasmar",
                            "Seguridad con energía bipolar y líquidos",
                            "Límites de déficit hídrico y sinequias",
                        ],
                        "puntos": [
                            "La miomectomía histeroscópica constituye el estándar de oro para miomas submucosos sintomáticos FIGO 0, 1 y casos seleccionados de tipo 2 con diámetro generalmente menor a 4–5 cm y margen libre miometrial suficiente hacia la serosa (idealmente mayor a 5 mm). Restaura la anatomía cavitaria con mínima estancia hospitalaria, rápida recuperación y excelente perfil para fertilidad futura.",
                            "El puntaje STEP-W de Lasmar estima la complejidad operatoria evaluando cinco parámetros: tamaño tumoral, topografía respecto a los tercios uterinos, extensión de la base de implantación, penetración miometrial y localización en pared lateral. Puntajes de 0 a 4 indican baja complejidad; 5 a 6 sugieren alta complejidad con posible procedimiento en dos tiempos o preparación con análogo de GnRH; y 7 a 9 suelen requerir abordaje abdominal o laparoscópico.",
                            "El resectoscopio bipolar operando con solución salina isotónica al 0.9 % o el morcelador histeroscópico mecánico han reemplazado progresivamente a la energía monopolar con glicina, pues minimizan el riesgo de hiponatremia dilucional y quemadura térmica endometrial lateral. Además, los sistemas automatizados de balance hídrico permiten controlar presión intrauterina mínima efectiva (70–100 mmHg).",
                            "Siguiendo guías internacionales AAGL, el déficit de medio isotónico no debe superar 2,500 mL en pacientes sanas (1,000 mL si se utiliza medio hipotónico como glicina), reduciendo el umbral a 1,500 mL isotónico o 750 mL hipotónico en mujeres mayores o con cardiopatía o nefropatía. Evitar electrocoagulación difusa ayuda a prevenir sinequias intrauterinas posoperatorias (síndrome de Asherman).",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una resección histeroscópica de un mioma FIGO 1 con solución salina isotónica, la enfermera reporta un déficit acumulado de 2,550 mL en una paciente sana. ¿Qué conducta inmediata corresponde?",
                            "respuesta": "Suspender el procedimiento de forma inmediata, verificar signos vitales, saturación de oxígeno, diuresis y electrólitos séricos, y evaluar datos de sobrecarga hídrica o edema pulmonar antes de decidir una segunda etapa quirúrgica.",
                        },
                    },
                    {
                        "titulo": "Miomectomía abdominal y laparoscópica y cierre hemostático",
                        "rotulos": [
                            "Optimización hematológica preoperatoria",
                            "Estrategias de reducción de sangrado",
                            "Enucleación subcapsular y cierre multicapa",
                            "Riesgo obstétrico y morcelación contenida",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Evaluación preoperatoria sistemática de riesgo anestésico, reserva hematológica y profilaxis antes de miomectomía abdominal o histerectomía.",
                        ),
                        "puntos": [
                            "La optimización preoperatoria reduce transfusiones de forma drástica: indica hierro oral o intravenoso ante ferritina baja y anemia ferropénica, considera agonistas GnRH de 2 a 4 meses en miomas voluminosos o anemia refractaria y reserva sangre cruzada según volumen uterino esperado. En laparotomía se prefiere incisión transversal baja tipo Pfannenstiel o media infraumbilical ante úteros mayores a 18–20 semanas o sospecha de sarcoma.",
                            "Las medidas hemostáticas basadas en evidencia incluyen ácido tranexámico intravenoso profiláctico (1 g previo a incisión), infiltración intramiometrial de vasopresina diluida (precaución en hipertensión no controlada, cardiopatía y evitar inyección intravascular), oclusión temporal con torniquete pericervical tipo Foley o pinzamiento vascular transitorio de arterias uterinas y ováricas.",
                            "La incisión uterina única, longitudinal o anterior siempre que sea posible, disminuye adherencias posteriores y lesiones de trompas. Al abrir el plano de la seudocápsula se enuclea el mioma preservando vascularidad periférica; el defecto debe cerrarse en dos a tres planos con sutura absorbible retardada para obliterar espacios muertos, prevenir hematomas intramurales y garantizar cicatriz resistente.",
                            "Informa a la paciente sobre un riesgo de recurrencia del 15 al 30 % a cinco años y sobre el riesgo de ruptura uterina en gestaciones futuras: recomienda anticoncepción temporal (habitualmente 3 a 6 meses) y cesárea electiva si se ingresó a cavidad endometrial o se reparó un defecto intramural profundo. Evita morcelación eléctrica abierta no contenida ante riesgo de sarcoma oculto, utilizando extracción en bolsa estanca.",
                        ],
                    },
                    {
                        "titulo": "Histerectomía definitiva y terapias no escisionales",
                        "rotulos": [
                            "Indicaciones de histerectomía definitiva",
                            "Embolización de arterias uterinas",
                            "Ablación por radiofrecuencia y ultrasonido",
                            "Vigilancia expectante y signos de sarcoma",
                        ],
                        "puntos": [
                            "La histerectomía constituye el único tratamiento curativo definitivo de la miomatosis sintomática con eliminación del sangrado y cero recurrencia tumoral, reservándose para mujeres con paridad satisfecha o falla a tratamientos conservadores. Conforme a ACOG, siempre debe priorizarse la ruta mínimamente invasiva (vaginal o laparoscópica) cuando la anatomía y experiencia quirúrgica lo permitan, asociando salpingectomía oportunista cuando sea pertinente y acordado con la paciente.",
                            "La embolización de arterias uterinas (EAU) es una opción radiológica eficaz que reduce el volumen tumoral 40–50 % y mejora el sangrado en más de 80 % de pacientes seleccionadas que desean conservar el útero sin cirugía mayor. Debe advertirse sobre síndrome posembolización doloroso, posible necrosis submucosa con expulsión transcervical, necesidad de reintervención cercana al 20–25 % y menor tasa de nacidos vivos frente a miomectomía en pacientes con deseo genésico estricto.",
                            "La ablación por radiofrecuencia (laparoscópica o transcervical) y el ultrasonido focalizado guiado por resonancia magnética son alternativas mínimamente invasivas emergentes aprobadas para miomas seleccionados, aunque los datos reproductivos a largo plazo siguen siendo limitados y su acceso depende del centro hospitalario. La ablación endometrial aislada no trata síntomas de masa y exige cavidad casi regular sin sospecha hiperplásica ni miomas intracavitarios profundos.",
                            "Las pacientes asintomáticas con diagnóstico incidental y sin signos de malignidad requieren únicamente vigilancia expectante clínica, sin necesidad de intervención profiláctica por el solo tamaño salvo compresión ureteral o sospecha oncológica. Sin embargo, el crecimiento rápido en la posmenopausia, la aparición de sangrado posmenopáusico nuevo o una lesión única irregular con necrosis central son banderas rojas que obligan a descartar leiomiosarcoma y desaconsejan tratamientos conservadores o morcelación libre.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 59 años, menopáusica desde hace siete años sin terapia hormonal, presenta crecimiento uterino progresivo y sangrado escaso en los últimos dos meses. ¿Por qué no debes proponer vigilancia expectante ni embolización?",
                            "respuesta": "Porque el crecimiento tumoral y sangrado nuevos en posmenopausia constituyen banderas rojas de leiomiosarcoma o neoplasia endometrial. Requiere estudio histológico endometrial urgente e imagen avanzada, seguido habitualmente de cirugía en bloque sin morcelación.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen terapéutico según clasificación FIGO",
                    "columnas": ["Categoría FIGO", "Síntoma predominante", "Abordaje conservador / electivo", "Detalle técnico clave"],
                    "filas": [
                        ["0 y 1 (submucosos)", "Sangrado abundante e infertilidad", "Miomectomía histeroscópica", "Solución isotónica, déficit máximo 2,500 mL"],
                        ["2 (submucoso ≥50 %)", "Sangrado y dismenorrea", "Histeroscopía (STEP-W ≤6) o laparoscopía", "Considerar GnRH previo y resección en 2 tiempos"],
                        ["3 y 4 (intramurales)", "Sangrado y volumen", "DIU-LNG, GnRH, miomectomía o EAU", "Cierre miometrial en 2–3 planos si cirugía"],
                        ["5, 6 y 7 (subserosos)", "Síntomas compresivos", "Vigilancia o miomectomía laparoscópica/abierta", "Poco beneficio con DIU-LNG para efecto de masa"],
                        ["8 e híbridos (2–5)", "Dolor, compresión, distopía", "Individualizado (miomectomía o histerectomía)", "Mapear uréter y descartar origen extrauterino"],
                    ],
                },
                "banderas_rojas": [
                    "Crecimiento uterino rápido o sangrado nuevo en una mujer posmenopáusica sin terapia hormonal (sospecha de leiomiosarcoma o carcinoma endometrial).",
                    "Anemia ferropénica grave sintomática o inestabilidad hemodinámica por sangrado uterino agudo que requiere estabilización antes de cirugía electiva.",
                    "Déficit de medio de distensión histeroscópico mayor a 1,000 mL con líquido hipotónico o mayor a 2,500 mL con solución salina isotónica (menor en comórbidas).",
                    "Uso de morcelación eléctrica no contenida en pacientes mayores, con resonancia sospechosa o sin exclusión previa de patología endometrial.",
                    "Hidronefrosis unilateral o bilateral por compresión ureteral extrínseca debida a mioma cervical, de ligamento ancho o útero voluminoso.",
                ],
                "perlas": [
                    "Los miomas híbridos transmurales se nombran con dos dígitos (por ejemplo, FIGO 2–5) indicando el componente submucoso seguido del subseroso.",
                    "El DIU-LNG es altamente efectivo para controlar el sangrado en miomas sin distorsión cavitaria grave, pero aumenta riesgo de expulsión en tipos 0–2.",
                    "Los agonistas de GnRH durante 3–6 meses reducen volumen uterino y mejoran hemoglobina preoperatoria; la terapia add-back protege la densidad ósea.",
                    "En mujeres con posibilidad de embarazo recuerda evitar AINEs a partir de las 20 semanas y proscribirlos después de las 30 semanas de gestación.",
                    "La enucleación dentro de la seudocápsula fibrovascular disminuye sangrado intraoperatorio y facilita un cierre anatómico en dos o tres capas.",
                    "Cualquier miomectomía que abra cavidad endometrial o implique incisión intramural extensa exige asesoría sobre cesárea electiva en embarazos futuros.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al bloque tres de Ginecología y Obstetricia R2: Cirugía Ginecológica Benigna. Iniciamos con miomatosis uterina y clasificación FIGO, el mapa indispensable para decidir entre terapia médica, miomectomía histeroscópica, abordaje abdominal o histerectomía.",
                "puentes": [
                    "Comencemos por la biología tumoral y cómo ubicar cada lesión del cero al ocho, incluyendo los miomas híbridos.",
                    "Ahora integremos ultrasonido, sonohisterografía, resonancia magnética y el estudio endometrial obligado antes de operar.",
                    "Pasemos al arsenal médico escalonado, desde ácido tranexámico y DIU-LNG hasta análogos de GnRH con add-back y seguridad farmacológica.",
                    "Revisemos cuándo indicar miomectomía histeroscópica con puntaje STEP-W y cuáles son los límites estrictos de déficit hídrico.",
                    "Avancemos hacia la miomectomía abdominal y laparoscópica, la hemostasia basada en evidencia y el cierre multicapa para proteger futuros embarazos.",
                    "Cerremos con las indicaciones de histerectomía definitiva, alternativas no escisionales y las señales de alarma de leiomiosarcoma.",
                ],
                "cierre": "Clasificar con FIGO antes de empuñar el bisturí transforma decisiones difíciles en planes seguros: optimiza la anemia, protege el endometrio y alinea cada técnica con los objetivos reproductivos de la paciente.",
            },
            "tarjetas": [
                card("En la clasificación FIGO de leiomiomas, ¿qué diferencia anatómica distingue un mioma tipo 2 de un mioma tipo 3?", "El tipo 2 es submucoso con 50 % o más de extensión intramural y distorsiona la cavidad; el tipo 3 es 100 % intramural pero hace contacto directo con el endometrio."),
                card("¿Cómo se codifica en el sistema FIGO un mioma transmural que se extiende desde la cavidad endometrial hasta la serosa uterina?", "Como lesión híbrida usando dos dígitos separados por guión (ejemplo: 2–5), donde el primero refleja el componente submucoso y el segundo el subseroso."),
                card("¿Qué cinco variables evalúa la clasificación STEP-W de Lasmar para predecir complejidad en miomectomía histeroscópica?", "Tamaño (Size), topografía en tercios uterinos (Topography), extensión de la base (Extension), penetración miometrial (Penetration) y pared lateral (Wall)."),
                card("Según guías AAGL, ¿cuál es el déficit máximo de medio de distensión permitido en paciente sana con solución salina isotónica frente a glicina hipotónica?", "2,500 mL con solución isotónica (salina 0.9 %) y 1,000 mL con solución hipotónica (glicina/sorbitol); se reducen a 1,500 y 750 mL en comórbidas."),
                card("¿Qué indicación clínica justifica el uso de terapia add-back junto con agonistas o antagonistas de GnRH en miomatosis?", "Mitigar síntomas vasomotores hipoestrogénicos y prevenir pérdida acelerada de densidad mineral ósea durante tratamientos prolongados o mayores a pocos meses."),
                card("¿Por qué el DIU liberador de levonorgestrel de 52 mg pierde eficacia práctica en pacientes con miomas FIGO 0, 1 o 2 voluminosos?", "Porque la distorsión de la cavidad endometrial eleva sustancialmente las tasas de malposición y expulsión espontánea del dispositivo."),
                card("En una mujer de 46 años con sangrado uterino abundante y miomas FIGO 4, ¿qué estudio es obligatorio antes de operar o iniciar terapia hormonal?", "Biopsia endometrial para excluir hiperplasia o adenocarcinoma endometrial, junto con citología cervical vigente y descarte de embarazo según clínica."),
                card("Menciona tres medidas intraoperatorias con respaldo para disminuir el sangrado durante una miomectomía abdominal.", "Ácido tranexámico intravenoso profiláctico, vasopresina intramiometrial diluida (evitando vía intravascular) y torniquete pericervical u oclusión vascular temporal."),
                card("¿Cuál es la razón quirúrgica de cerrar el lecho de miomectomía en dos a tres planos de sutura absorbible retardada?", "Obliterar espacios muertos para evitar hematomas intramurales y lograr una cicatriz miometrial resistente ante futuros embarazos y trabajo de parto."),
                card("¿Qué combinación clínica en posmenopausia obliga a sospechar leiomiosarcoma y contraindica morcelación eléctrica no contenida?", "Crecimiento uterino rápido o nuevo sangrado uterino en mujer posmenopáusica sin terapia hormonal, especialmente con lesión única necrótica en resonancia."),
                card("¿Qué ventaja clínica tiene la embolización de arterias uterinas y qué limitación reproductiva debe explicarse?", "Reduce volumen 40–50 % y controla sangrado en >80 % evitando incisión mayor; sin embargo, tiene mayor reintervención y menor tasa de nacidos vivos que miomectomía."),
                card("¿Cuál es el porcentaje aproximado de recurrencia sintomática de miomas a cinco años tras una miomectomía?", "Aproximadamente entre 15 y 30 %, con riesgo mayor en pacientes jóvenes con miomatosis múltiple."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 32 años con infertilidad primaria presenta en sonohisterografía un mioma de 2.8 cm que protruye en un 70 % hacia la cavidad uterina y penetra menos del 50 % del miometrio. ¿Cuál es su clasificación FIGO exacta?",
                    [
                        ("FIGO 0 porque entra parcialmente en la cavidad", False, "El tipo 0 es exclusivamente pediculado intracavitario sin componente intramural."),
                        ("FIGO 1 (submucoso con menos del 50 % intramural)", True, "Exacto: si protruye 70 % dentro de la cavidad endometrial, su componente intramural es de 30 %, es decir menos del 50 %, lo cual define al mioma FIGO 1."),
                        ("FIGO 3 (intramural en contacto con endometrio)", False, "El tipo 3 es 100 % intramural y no protruye hacia la luz cavitaria."),
                        ("FIGO 5 (subseroso con 50 % o más intramural)", False, "El tipo 5 afecta la superficie serosa externa, no la cavidad endometrial."),
                    ],
                ),
                preg(
                    2,
                    "En una mujer de 48 años con sangrado menstrual abundante por dos miomas FIGO 4 de 3 cm sin deseo reproductivo ni distorsión cavitaria, ¿qué opción médica ofrece la mayor reducción sostenida del sangrado menstrual con perfil conservador?",
                    [
                        ("Estrógenos orales solos de forma continua", False, "Los estrógenos sin oposición estimulan hiperplasia endometrial y pueden empeorar el sangrado."),
                        ("DIU liberador de levonorgestrel de 52 mg una vez excluida neoplasia endometrial", True, "Exacto: en miomas FIGO 3–6 sin distorsión cavitaria significativa, el DIU-LNG ofrece altísima reducción del sangrado y anticoncepción simultánea."),
                        ("Agonista de GnRH aislado por cinco años sin terapia de respaldo", False, "El uso prolongado sin add-back provoca pérdida mineral ósea grave y síntomas vasomotores intolerables."),
                        ("Tramadol programado diario como regulador menstrual", False, "Los opioides no reducen el sangrado menstrual y el tramadol conlleva riesgo de dependencia y restricciones del Grupo II."),
                    ],
                ),
                preg(
                    3,
                    "Durante la planeación de una miomectomía histeroscópica, el puntaje STEP-W de Lasmar arroja 8 puntos debido a diámetro de 5.5 cm, penetración mayor al 50 % en pared lateral y base amplia. ¿Cuál es la interpretación correcta?",
                    [
                        ("Baja complejidad, apta para consultorio sin anestesia", False, "Los puntajes 0–4 corresponden a baja complejidad; 8 puntos conlleva alto riesgo quirúrgico."),
                        ("Complejidad intermedia resuelta obligatoriamente con glicina monopolar", False, "La glicina monopolar aumenta riesgo de hiponatremia dilucional y no resuelve la dificultad anatómica."),
                        ("Alta complejidad donde conviene considerar alternativa laparoscópica o abdominal", True, "Correcto: puntajes de 7 a 9 en STEP-W indican alta dificultad histeroscópica con elevado riesgo de perforación, déficit hídrico e incompletitud."),
                        ("Contraindicación absoluta de cualquier cirugía uterina", False, "El tumor benigno sintomático sí puede extirparse con seguridad eligiendo la vía quirúrgica apropiada."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál es el mecanismo principal por el cual un agonista de GnRH administrado tres meses antes de una miomectomía mejora los desenlaces quirúrgicos?",
                    [
                        ("Induce necrosis tumoral total evitando la necesidad de sutura uterina", False, "No elimina el tumor ni la necesidad de cierre multicapa; incluso puede volver menos nítido el plano capsular."),
                        ("Provoca supresión hipoestrogénica que reduce el volumen uterino y corrige la anemia ferropénica", True, "Exacto: genera amenorrea y disminuye 35–60 % el volumen, elevando hemoglobina preoperatoria y reduciendo necesidad de transfusión."),
                        ("Aumenta la contractilidad miometrial permanentemente bloqueando receptores de oxitocina", False, "El efecto es hormonal por desensibilización hipofisaria, no bloqueo directo de oxitocina."),
                        ("Erradica permanentemente la probabilidad de leiomiomas futuros sin cirugía", False, "Al suspender el fármaco los miomas tienden a recuperar tamaño en pocos meses."),
                    ],
                ),
                preg(
                    5,
                    "Al realizar una miomectomía abdominal se abre incidentalmente la cavidad endometrial para enuclear un mioma híbrido 2–5. ¿Cuál es la recomendación posoperatoria esencial respecto a embarazos futuros?",
                    [
                        ("Indicar parto vaginal sin restricciones a las seis semanas de la cirugía", False, "Se requiere cicatrización miometrial adecuada (anticoncepción 3–6 meses) y valoración de vía abdominal."),
                        ("Recomendar anticoncepción temporal y programar cesárea electiva en gestación futura por riesgo de ruptura uterina", True, "Correcto: la apertura cavitaria y reparación intramural extensa aumentan riesgo de dehiscencia o ruptura uterina durante el trabajo de parto."),
                        ("Prohibir definitivamente cualquier embarazo por riesgo letal inevitable", False, "La miomectomía preserva fertilidad; la mayoría logra gestaciones seguras con vigilancia obstétrica adecuada."),
                        ("Mantener sonda vesical intrauterina durante seis meses continuos", False, "Solo se emplean medidas selectivas antiadherentes breves si se indican, nunca una sonda por meses."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente de 39 años con útero equivalente a 14 semanas y sangrado abundante solicita evitar histerectomía pero también descarta cirugía abdominal abierta. Presenta múltiples miomas intramurales FIGO 4 y deseo incierto de fertilidad. ¿Qué aspecto debes enfatizar al ofrecer embolización de arterias uterinas?",
                    [
                        ("Que garantiza mayor tasa de embarazo y recién nacido vivo que la miomectomía", False, "La evidencia muestra menor tasa de nacidos vivos y mayor riesgo de complicaciones placentarias frente a miomectomía."),
                        ("Que erradica el 100 % del tejido tumoral mediante necrosis aséptica en una semana", False, "Reduce el volumen aproximadamente 40–50 % en meses; el mioma no desaparece por completo."),
                        ("Que controla eficazmente el sangrado evitando laparotomía, pero conlleva riesgo de reintervención y datos limitados en deseo genésico", True, "Exacto: permite decisión compartida equilibrando recuperación rápida frente a metas reproductivas y posible retratamiento."),
                        ("Que solo sirve para miomas pediculados subserosos FIGO 7", False, "Los pediculados subserosos de tallo delgado suelen tener mayor precaución por riesgo de torsión o necrosis pedicular."),
                    ],
                ),
                preg(
                    7,
                    "En el manejo intraoperatorio del sangrado durante una miomectomía abdominal se decide infiltrar vasopresina diluida en el miometrio. ¿Qué precaución crítica debe coordinarse con anestesiología?",
                    [
                        ("Aplicarla directamente dentro de la arteria uterina bilateral para mayor efecto", False, "La inyección intravascular desencadena vasoconstricción coronaria grave, hipertensión aguda e incluso paro cardiaco."),
                        ("Avisar antes de infiltrar, aspirar previo a inyectar para descartar vía intravascular y vigilar presión arterial y ritmo cardiaco", True, "Correcto: la comunicación activa y la técnica extravascular diluida previenen crisis hipertensivas, bradicardia y edema pulmonar."),
                        ("Infiltrarla solo si la paciente tiene hipertensión arterial descontrolada y cardiopatía isquémica", False, "Esas comorbilidades representan contraindicaciones o precauciones mayores para el uso de vasopresina."),
                        ("Administrar un bolo simultáneo de adrenalina intravenosa para potenciar la hemostasia", False, "Multiplicaría el riesgo de arritmias graves y crisis hipertensiva sin beneficio hemostático."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 61 años, sin terapia hormonal y con diez años de menopausia, acude por aumento rápido del diámetro abdominal y sangrado vaginal escaso. El ultrasonido evidencia una masa uterina única de 11 cm con áreas heterogéneas y necrosis central. ¿Cuál es la conducta correcta?",
                    [
                        ("Aplicar inyección trimestral de agonista GnRH y reevaluar en seis meses", False, "Demora el diagnóstico de un probable leiomiosarcoma o carcinoma uterino de alto grado."),
                        ("Programar miomectomía laparoscópica con morcelación eléctrica libre ambulatoria", False, "La morcelación no contenida en sospecha de malignidad disemina células tumorales y empeora gravemente la sobrevida."),
                        ("Completar biopsia endometrial, estadificación por imagen avanzada y planear histerectomía en bloque sin morcelación", True, "Exacto: ante banderas rojas de sarcoma en posmenopausia se impone estudio rápido y resección íntegra en bloque."),
                        ("Colocar DIU liberador de levonorgestrel como prueba diagnóstica terapéutica", False, "Inaceptable en masa posmenopáusica sospechosa con sangrado y signos de necrosis."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Anemia ferropénica y mioma submucoso en paciente con deseo genésico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 33 años nuligesta con deseo de embarazo a corto plazo acude por sangrado menstrual abundante de ocho meses y mareo. Hemoglobina 8.4 g/dL, ferritina 6 ng/mL, prueba de embarazo negativa. El ultrasonido transvaginal sugiere una lesión intracavitaria de 3.2 cm con contacto miometrial menor al 50 %. ¿Cuál es tu primer paso diagnóstico y de estabilización?",
                        "opciones": [
                            {"t": "Indicar histerectomía vaginal programada de urgencia por anemia severa", "ok": False, "ir": "n1", "fb": "Contraindicado: la paciente desea fertilidad y tiene lesión submucosa manejable con cirugía conservadora."},
                            {"t": "Precisar mapeo con sonohisterografía (FIGO 1, STEP-W bajo), iniciar hierro intravenoso u oral y tranexámico o supresión temporal para optimizar hemoglobina", "ok": True, "ir": "n2", "fb": "Excelente inicio: confirmas anatomía exacta antes de quirófano, corriges anemia ferropénica y proteges su futuro reproductivo."},
                            {"t": "Prescribir embolización de arterias uterinas como primera línea inmediata", "ok": False, "ir": "n1", "fb": "No es primera línea en mioma submucoso pequeño con deseo estricto de embarazo; la resección histeroscópica es superior."},
                        ],
                    },
                    "n2": {
                        "texto": "La sonohisterografía confirma un mioma FIGO 1 de 3 cm, base moderada en pared anterior y puntaje STEP-W de 3. Tras recuperar hemoglobina a 11.3 g/dL ingresa a quirófano para miomectomía histeroscópica. ¿Qué medio de distensión y energía brindan mayor seguridad?",
                        "opciones": [
                            {"t": "Glicina hipotónica al 1.5 % con resectoscopio monopolar sin medir balance hídrico", "ok": False, "ir": "n2", "fb": "Riesgo alto de hiponatremia dilucional severa y edema cerebral al usar medio hipotónico sin vigilancia."},
                            {"t": "Solución salina isotónica al 0.9 % con energía bipolar o morcelador mecánico y control automatizado de déficit hídrico", "ok": True, "ir": "n3", "fb": "Decisión segura: reduces riesgo de hiponatremia, minimizas lesión térmica endometrial lateral y vigilas en tiempo real el límite de 2,500 mL."},
                            {"t": "Dextrosa al 50 % a presión de 180 mmHg para ampliar mejor la cavidad", "ok": False, "ir": "n2", "fb": "Presiones excesivas favorecen absorción intravascular masiva y complicaciones cardiopulmonares graves."},
                        ],
                    },
                    "n3": {
                        "texto": "La resección se completa sin perforación con déficit de 650 mL y excelente hemostasia. En sala de recuperación la paciente pregunta cuándo puede intentar embarazo y qué control requiere. ¿Cuál es la orientación adecuada?",
                        "opciones": [
                            {"t": "Prohibir cualquier intento de embarazo por dos años y prescribir tamoxifeno diario", "ok": False, "ir": "n3", "fb": "Innecesario y contraproducente; el tamoxifeno estimula patología endometrial."},
                            {"t": "Indicar que debe realizarse obligatoriamente cesárea aunque no hubo incisión miometrial transmural", "ok": False, "ir": "n3", "fb": "La resección histeroscópica FIGO 0–1 no perforada no impone cesárea obligatoria; solo se recomienda si hubo perforación o resección transmural extensa."},
                            {"t": "Dar seguimiento clínico y ecográfico en 4–6 semanas para confirmar cavidad regular, ácido fólico preconcepcional y luz verde para embarazo tras cicatrización endometrial", "ok": True, "ir": "fin", "fb": "Excelente cierre clínico: completaste el ciclo desde estabilización y mapeo FIGO hasta recuperación reproductiva basada en evidencia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el manejo integral de la miomatosis uterina: clasificación FIGO 0–8, optimización hematológica, puntaje STEP-W, seguridad en líquidos histeroscópicos y consejería reproductiva posquirúrgica.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 228 — Management of Symptomatic Uterine Leiomyomas", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2021/06/management-of-symptomatic-uterine-leiomyomas"},
                {"nombre": "FIGO — Staging and Classifications (PALM-COEIN Leiomyoma Subclassification)", "anio": 2022, "url": "https://www.figo.org/resources/figo-staging-and-classifications"},
                {"nombre": "NICE NG88 — Heavy Menstrual Bleeding: Assessment and Management", "anio": 2021, "url": "https://www.nice.org.uk/guidance/ng88"},
                {"nombre": "ACOG Committee Opinion No. 800 — The Use of Hysteroscopy for Diagnosis and Treatment", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2020/03/the-use-of-hysteroscopy-for-the-diagnosis-and-treatment-of-intrauterine-pathology"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b3-histerectomia-abdominal-vaginal",
            "numero": 2,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Histerectomía abdominal y vaginal en patología benigna",
            "subtitulo": "Selección de la vía quirúrgica (ACOG CO 701), profilaxis antimicrobiana y tromboembólica, secuencia anatómica de pedículos en HTA y HTV, protección ureteral, cierre y suspensión de cúpula vaginal y complicaciones tempranas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo ACOG CO 701 de ruta quirúrgica, secuencia de pedículos en histerectomía abdominal y vaginal, relación uréter-arteria uterina y suspensión apical de cúpula vaginal",
            "preguntaInicial": "Te asignan en quirófano a una mujer de 46 años, gesta 3 partos 3, con útero miomatoso equivalente a 10 semanas, móvil, descenso cervical adecuado y sin cirugías abdominales ni sospecha de endometriosis profunda: ¿por qué ACOG recomienda la histerectomía vaginal por encima de la abdominal y laparoscópica, qué pedículos garantizan seguridad hemostática y cómo proteges el uréter?",
            "resumen": {
                "intro": "La histerectomía es el procedimiento quirúrgico ginecológico mayor más frecuente para patología benigna refractaria como miomatosis, sangrado uterino anormal, adenomiosis y prolapso sintomático. Como residente de segundo año, ejecutarla con seguridad implica mucho más que memorizar pasos: requiere justificar la vía óptima según ACOG, dominar la anatomía vascular y ureteral retroperitoneal, respetar la asepsia y profilaxis perioperatoria y reconstruir un soporte apical confiable que evite el prolapso de cúpula vaginal.",
                "secciones": [
                    {
                        "titulo": "Indicaciones benignas y elección basada en evidencia de la vía quirúrgica",
                        "rotulos": [
                            "Jerarquía ACOG Committee Opinion 701",
                            "Factibilidad anatómica de la ruta vaginal",
                            "Indicaciones reales de laparotomía",
                            "Salpingectomía oportunista y exclusión maligna",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b3-svg-histerectomia-benigna",
                            "Comparación anatómica y secuencial entre histerectomía vaginal prioritaria (ACOG CO 701) y abdominal, resaltando uréter y cúpula.",
                        ),
                        "puntos": [
                            "La Committee Opinion 701 de ACOG establece una jerarquía clara en enfermedad benigna: la histerectomía vaginal es la ruta de primera elección siempre que sea factible, pues ofrece menor tiempo quirúrgico, menor estancia hospitalaria, menos infecciones, retorno más rápido a actividades y menor costo. Si la vía vaginal no es viable, la alternativa preferida es la laparoscopía antes que la cirugía abierta.",
                            "La factibilidad vaginal se valora mediante movilidad uterina, tamaño estimado (generalmente hasta 12–14 semanas o más con técnicas de reducción), amplitud del ángulo subpúbico y acceso vaginal adecuado. La nuliparidad o cesárea previa aislada no contraindican automáticamente la vía vaginal en manos entrenadas, aunque exigen disección cuidadosa del plano vesicouterino.",
                            "La histerectomía total abdominal (HTA) conserva indicaciones legítimas ante úteros masivos que impiden visualización segura, adherencias pélvicas severas, endometriosis infiltrante profunda extensa, sospecha de neoplasia oculta que obliga a inspección abdominal o imposibilidad técnica de abordar por vía mínimamente invasiva. La ruta elegida siempre debe individualizarse mediante decisión compartida.",
                            "Antes de operar por causa benigna se exige descartar embarazo, confirmar citología cervical vigente y obtener biopsia endometrial cuando corresponda por edad o factores de riesgo. Además, en mujeres de riesgo promedio con paridad satisfecha se recomienda discutir la salpingectomía bilateral oportunista durante la histerectomía para disminuir la incidencia futura de carcinoma seroso de alto grado de ovario.",
                        ],
                    },
                    {
                        "titulo": "Preparación perioperatoria, profilaxis antimicrobiana y analgesia segura",
                        "rotulos": [
                            "Profilaxis antibiótica según ACOG PB 195",
                            "Antisepsia cutánea y vaginal estandarizada",
                            "Tromboprofilaxis basada en escala Caprini",
                            "Analgesia multimodal y seguridad de opioides",
                        ],
                        "puntos": [
                            "Conforme al Practice Bulletin 195 de ACOG, la histerectomía vaginal y abdominal requieren profilaxis con dosis única de cefazolina intravenosa (2 g si peso menor a 120 kg, o 3 g desde 120 kg) dentro de los 60 minutos previos a la incisión. Ante alergia grave a betalactámicos se emplea clindamicina o metronidazol combinado con gentamicina o fluoroquinolona; recuerda extremar cautela renal con aminoglucósidos si la función renal está comprometida.",
                            "Debe redosificarse el antibiótico si la cirugía supera dos vidas medias del fármaco (cuatro horas para cefazolina) o si ocurre pérdida sanguínea mayor a 1,500 mL. La preparación de piel se realiza con clorhexidina alcohólica dejando secar por completo para prevenir quemaduras eléctricas; en vagina se utiliza solución acuosa de povidona yodada o gluconato de clorhexidina al 4 % con bajo contenido alcohólico.",
                            "La prevención de enfermedad tromboembólica venosa sigue el puntaje de Caprini (ACOG Practice Bulletin 232): compresión neumática intermitente desde antes de la inducción anestésica y heparina profiláctica de bajo peso molecular o no fraccionada en pacientes de riesgo moderado a alto, junto con deambulación temprana. También se corrige anemia y se controla glucemia perioperatoria (meta menor a 180 mg/dL).",
                            "El control del dolor posoperatorio combina analgesia multimodal con paracetamol, infiltración local de incisión y antiinflamatorios no esteroideos cuando no exista contraindicación renal ni sangrado activo. Recuerda en mujeres que continúan lactando que tramadol pertenece al Grupo II controlado en México y debe evitarse durante la lactancia materna por la alerta de seguridad de la FDA de 2017 por riesgo de sedación y depresión respiratoria neonatal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 126 kg ingresa a histerectomía abdominal por miomatosis; lleva tres horas y media en quirófano y el sangrado estimado asciende a 1,700 mL. ¿Qué dosis inicial de cefazolina debió recibir y qué conducta corresponde ahora?",
                            "respuesta": "Dosis inicial de 3 g intravenosos dentro de los 60 minutos previos a incisión por peso igual o mayor a 120 kg. Al superar 1,500 mL de pérdida hemática debe administrarse una redosis intraoperatoria de cefazolina (sin olvidar reevaluar cuando alcance las cuatro horas).",
                        },
                    },
                    {
                        "titulo": "Histerectomía total abdominal paso a paso y manejo de pedículos",
                        "rotulos": [
                            "Incisión, campo estéril y exposición pélvica",
                            "Ligamentos redondos y pedículos anexiales",
                            "Colgajo vesicouterino y arterias uterinas",
                            "Cardinales, uterosacros y colpotomía",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Integridad de campo estéril, antisepsia cutánea adecuada y orden instrumental indispensable al iniciar una histerectomía abdominal.",
                        ),
                        "puntos": [
                            "Tras confirmar campo estéril, profilaxis, sonda vesical Foley y posición supina, se elige incisión tipo Pfannenstiel para mejor estética, menor dolor y menor tasa de dehiscencia, o incisión media infraumbilical ante úteros muy grandes, cirugía previa compleja o necesidad de explorar abdomen superior. Se coloca separador autoestático protegiendo intestino con compresas húmedas tibias y se inspeccionan sistemáticamente hígado, apéndice, peritoneo, uréteres y anexos antes de iniciar la disección.",
                            "La técnica extrafascial de Richardson (la más empleada en patología benigna) avanza de craneal a caudal asegurando resección completa del cérvix. Primero se pinzan, cortan y ligan los ligamentos redondos para abrir las hojas anterior y posterior del ligamento ancho; posteriormente se aborda el ligamento infundibulopélvico (si se decide ooforectomía) identificando siempre el uréter en el retroperitoneo, o el ligamento uteroovárico y la trompa cuando se conservan los ovarios.",
                            "Se incide el peritoneo vesicouterino para disecar suavemente la vejiga hacia abajo en el plano avascular de la fascia pubocervical, exponiendo el cuello uterino anterior y desplazando lateralmente los uréteres. Después se esqueletizan los vasos uterinos bilaterales en el istmo; se pinza perpendicularmente a ras del borde uterino con pinzas curvas tipo Heaney o Zeppelin, cortando y aplicando doble ligadura segura con transfixión para evitar deslizamientos.",
                            "Los ligamentos cardinales (Mackenrodt) se toman mediales a la ligadura previa deslizando la pinza justo sobre el borde cervical para alejar el uréter lateralmente. Tras ligar ambos uterosacros, se efectúa colpotomía anterior o circunferencial con tijera o bisturí extrayendo útero y cérvix completos; la hemostasia de los ángulos vaginales se asegura mediante puntos de fijación antes del cierre definitivo y la revisión cuidadosa de cada pedículo.",
                        ],
                    },
                    {
                        "titulo": "Histerectomía vaginal paso a paso y estrategias en úteros grandes",
                        "rotulos": [
                            "Infiltración, colpotomía y acceso anterior/posterior",
                            "Uterosacros, cardinales y arterias uterinas",
                            "Reducción de volumen en útero miomatoso",
                            "Pedículos fúndicos y salpingectomía oportunista",
                        ],
                        "puntos": [
                            "Con la paciente en litotomía dorsal acolchada y tracción cervical con pinza de Pozzi o Lahey, se infiltra la submucosa cervicovaginal con lidocaína diluida con epinefrina (o solución salina isotónica si existe contraindicación cardiovascular) para facilitar hidrodisecación y reducir sangrado capilar. Se ejecuta una colpotomía circunferencial en la unión cervicovaginal y se ingresa primero al fondo de saco posterior (Douglas) confirmando salida clara de líquido peritoneal y ausencia de asas adheridas.",
                            "Anteriormente se diseca el tabique vesicovaginal identificando los pilares vesicales hasta abrir el pliegue vesicouterino bajo visión directa, colocando una valva anterior para proteger la vejiga durante todo el resto de la disección. La secuencia avanza de caudal a craneal: primero ligamentos uterosacros (dejando un cabo largo de referencia para suspensión apical posterior), luego ligamentos cardinales y finalmente arterias uterinas pinzadas siempre a ras del cuello uterino con tracción constante hacia abajo.",
                            "Si el útero no desciende por tamaño miomatoso pero permanece móvil y sin fijación anexial, se emplean técnicas seguras de reducción de volumen únicamente tras haber controlado las arterias uterinas: hemisección sagital media en libro, resección en cuña o enucleación secuencial de miomas submucosos e intramurales dentro de los límites vaginales, manteniendo siempre visión directa sobre vejiga, recto y paredes vaginales para evitar laceraciones.",
                            "Una vez extraído el fondo uterino se pinzan de forma controlada y en doble toma los ligamentos redondos, trompas y ligamentos uteroováricos (con sutura por transfixión segura para evitar retracción retroperitoneal y hematoma oculto). Finalmente, tras revisar hemostasia estricta, puede realizarse salpingectomía bilateral oportunista traccionando cada trompa cuidadosamente con pinza atraumática y confirmando indemnidad ovárica, integridad del mesovario y ausencia de sangrado residual.",
                        ],
                    },
                    {
                        "titulo": "Protección ureteral, reconstrucción anatómica y cierre de cúpula",
                        "rotulos": [
                            "Tres sitios clásicos de lesión ureteral",
                            "Maniobra «agua bajo el puente» y retracción",
                            "Cierre de cúpula vaginal y prevención de prolapso",
                            "Cierre por planos y afrontamiento tisular",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de tensión controlada, eversión ordenada y afrontamiento sin isquemia tisular aplicables al cierre abdominal y de planos cutáneos.",
                        ),
                        "puntos": [
                            "Más de la mitad de las lesiones ureterales ginecológicas suceden durante histerectomías benignas, afectando clásicamente tres puntos anatómicos: el borde pélvico donde el uréter cruza los vasos ilíacos justo bajo el ligamento infundibulopélvico; el cruce parametrial a 1.5–2 cm lateral al cuello uterino donde pasa bajo la arteria uterina; y el ángulo anterolateral de la vagina al suturar la cúpula.",
                            "La mejor protección ureteral es el conocimiento anatómico directo: visualizar peristaltismo retroperitoneal antes de ligar el infundibulopélvico, disecar adecuadamente la vejiga desplazando los uréteres hacia afuera y abajo, mantener toda pinza de cardinales y uterinas exactamente perpendicular al eje cervical y abstenerse de colocar suturas masivas a ciegas ante sangrado en el plexo venoso profundo.",
                            "Para prevenir el prolapso posterior de cúpula vaginal se recomienda incorporar los ligamentos uterosacros y cardinales en los ángulos laterales de la cúpula (suspensión tipo McCall modificada en vía vaginal o fijación apical en abdominal). El borde vaginal se cierra en un plano continuo o puntos separados con sutura sintética absorbible retardada (poliglactina 910 o polidioxanona 0 o 2-0), incluyendo mucosa y fascia pubocervical/rectovaginal.",
                            "En vía abdominal, el cierre aponeurótico se realiza mediante sutura continua de absorción lenta con mordidas de 1 cm y avance proporcional (regla de relación 4:1 longitud de sutura respecto a incisión) sin estrangular tejido, evitando cerrar sistemáticamente el peritoneo parietal o visceral salvo indicación específica. En la piel, un afrontamiento uniforme subdérmico o con puntos sin tensión minimiza seroma, necrosis marginal e infección.",
                        ],
                        "ejercicio": {
                            "pregunta": "Al terminar de ligar la arteria uterina derecha durante una histerectomía abdominal observas sangrado venoso activo junto al ángulo lateral cervical. ¿Qué maniobra reduce de inmediato el riesgo de lesionar el uréter?",
                            "respuesta": "Aplicar compresión directa con gasa y aspiración suave para visualizar el punto exacto de sangrado, abrir el retroperitoneo si es necesario para identificar visualmente el uréter derecho y evitar por completo colocar pinzas o puntos masivos a ciegas.",
                        },
                    },
                    {
                        "titulo": "Complicaciones tempranas, cistoscopía y vigilancia posoperatoria",
                        "rotulos": [
                            "Cistoscopía selectiva frente a universal",
                            "Lesión vesical, ureteral e intestinal",
                            "Hematoma, infección y dehiscencia de cúpula",
                            "Signos de alarma y alta segura",
                        ],
                        "puntos": [
                            "La cistoscopía transoperatoria con apoyo de colorante urinario (como fluoresceína sódica intravenosa) o solución de dextrosa permite documentar indemnidad mucosa vesical y salida bilateral de chorros ureterales. Es obligatoria ante cualquier sospecha de lesión urinaria, cirugía compleja por endometriosis, sangrado lateral excesivo o procedimiento de suspensión apical difícil; reconocer la lesión en quirófano evita reintervenciones y fístulas tardías.",
                            "Si se detecta cistotomía incidental en domo vesical se repara de inmediato en dos planos con sutura absorbible fina evitando incluir mucosa no reabsorbible y dejando drenaje Foley 7 a 14 días según extensión. La ligadura o sección ureteral requiere reparación urológica inmediata con colocación de catéter doble J, anastomosis o reimplante ureterovesical según segmento comprometido.",
                            "En los primeros días posoperatorios vigila fiebre mayor a 38 °C sostenida, taquicardia, descenso de hemoglobina, oliguria o dolor pélvico progresivo, sospechando hematoma de cúpula, absceso, lesión urinaria oculta o celulitis. Ante salida acuosa vaginal continua descarta fístula vesicovaginal o ureterovaginal mediante prueba de colorante y estudio tomográfico excretor.",
                            "La dehiscencia o evisceración de cúpula vaginal es rara pero grave, especialmente si ocurre tras esfuerzo o coito prematuro: requiere cobertura estéril húmeda inmediata, antibióticos y reparación quirúrgica urgente. El manejo posoperatorio mejorado incluye dieta temprana según tolerancia, retiro precoz de sonda vesical, deambulación desde el primer día y control del dolor multimodal. Instruye abstinencia vaginal mínima de 6 a 8 semanas, signos de alarma de trombosis, fiebre o infección y revisión clínica programada para validar cicatrización apical completa.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa: Histerectomía vaginal frente a abdominal",
                    "columnas": ["Variable clínica", "Histerectomía vaginal (HTV)", "Histerectomía abdominal (HTA)"],
                    "filas": [
                        ["Prioridad ACOG CO 701", "Primera elección si es factible", "Reservada para casos complejos no MIS"],
                        ["Orden de pedículos", "Caudal a craneal (uterosacros -> redondos)", "Craneal a caudal (redondos -> colpotomía)"],
                        ["Dolor y recuperación", "Menor dolor; retorno rápido (2–4 sem)", "Mayor dolor parietal; recuperación 4–6 sem"],
                        ["Profilaxis antibiótica", "Cefazolina 2 g (3 g si ≥120 kg) dosis única", "Cefazolina 2 g (3 g si ≥120 kg) dosis única"],
                        ["Riesgo urinario mayor", "Vejiga y uréter al disecar pilares", "Uréter en infundibulopélvico, uterina y ángulo"],
                    ],
                },
                "banderas_rojas": [
                    "Aplicar pinzas o suturas masivas a ciegas en la base del ligamento ancho ante sangrado venoso profundo por altísimo riesgo de lesión ureteral.",
                    "Omitir profilaxis antibiótica preincisional o no redosificar cefazolina ante pérdidas mayores a 1,500 mL o cirugías de más de cuatro horas.",
                    "Anuria, oliguria persistente, dolor lumbar unilateral o salida de líquido acuoso claro por vagina en el posoperatorio temprano (lesión urinaria o fístula).",
                    "Sensación aguda de masa vaginal o salida de asas intestinales tras esfuerzo o coito precoz (evisceración de cúpula vaginal: urgencia quirúrgica).",
                    "No suspender o fijar los ligamentos uterosacros a los ángulos de la cúpula vaginal dejando mayor riesgo de prolapso apical sintomático futuro.",
                ],
                "perlas": [
                    "Según ACOG CO 701, elige primero la vía vaginal; si no es posible, prefiere laparoscopía antes de recurrir a la laparotomía abierta.",
                    "El uréter cruza por debajo de la arteria uterina a 1.5–2 cm lateral al cuello uterino: mantener las pinzas a ras del cérvix es tu mejor salvaguarda.",
                    "Recuerda la regla del peso para cefazolina profiláctica: 2 g intravenosos en menos de 120 kg y 3 g intravenosos desde 120 kg.",
                    "La salpingectomía bilateral oportunista reduce el riesgo poblacional de carcinoma seroso de ovario sin adelantar la menopausia si se respeta irrigación ovárica.",
                    "Fijar los ligamentos uterosacros a la cúpula vaginal reconstruye el nivel I de DeLancey y previene recurrencias tardías de prolapso apical.",
                    "Identificar y reparar una lesión vesical o ureteral dentro del mismo tiempo quirúrgico evita fístulas complejas, sepsis y pérdida de función renal.",
                ],
            },
            "guion": {
                "entrada": "Continuamos en Ginecología y Obstetricia R2 Bloque tres con la histerectomía abdominal y vaginal en patología benigna. Dominaremos por qué la ruta vaginal encabeza la evidencia, la secuencia de cada pedículo y las maniobras reales que protegen el uréter.",
                "puentes": [
                    "Empecemos por las indicaciones benignas y la jerarquía quirúrgica que establece la Committee Opinion 701 de ACOG.",
                    "Antes del bisturí revisemos profilaxis antibiótica por peso, antisepsia vaginal y cutánea, tromboprofilaxis y analgesia segura.",
                    "Recorramos la histerectomía abdominal paso a paso, avanzando de los ligamentos redondos hasta la colpotomía.",
                    "Ahora invirtamos la dirección anatómica para estudiar la histerectomía vaginal y cómo reducir volumen uterino con seguridad.",
                    "Detengámonos en el punto crítico de la cirugía: los tres sitios clásicos de lesión ureteral y la suspensión correcta de cúpula vaginal.",
                    "Cerremos con cistoscopía selectiva, reparación inmediata de lesiones y vigilancia oportuna de complicaciones tempranas.",
                ],
                "cierre": "Una gran histerectomía se decide antes de entrar a sala: elige la vía menos invasiva que sea segura, opera pegado al útero con visión clara del uréter y cierra reconstruyendo el soporte apical.",
            },
            "tarjetas": [
                card("De acuerdo con ACOG Committee Opinion 701, ¿cuál es el orden de preferencia de rutas para histerectomía por patología benigna?", "Primera elección: vía vaginal siempre que sea factible; segunda: laparoscópica (o robótica); última opción: abdominal abierta para casos complejos no factibles por mínima invasión."),
                card("¿Qué dosis profiláctica de cefazolina indica ACOG PB 195 en una histerectomía y cuándo corresponde redosificar intraoperatoriamente?", "2 g intravenosos si peso <120 kg o 3 g si ≥120 kg dentro de 60 minutos preincisión; redosificar a las 4 horas o ante pérdida hemática >1,500 mL."),
                card("¿Cuáles son los tres sitios anatómicos clásicos de lesión ureteral durante una histerectomía benigna?", "1) Borde pélvico al ligar el infundibulopélvico, 2) cruce parametrial a 1.5–2 cm lateral al cérvix bajo la arteria uterina y 3) ángulo anterolateral de la cúpula vaginal."),
                card("En una histerectomía vaginal, ¿en qué orden caudal-craneal se pinzan y ligan los pedículos principales?", "Colpotomía circular y apertura de Douglas/pliegue anterior -> uterosacros -> cardinales -> arterias uterinas -> pedículos fúndicos (redondos, trompa, uteroováricos)."),
                card("¿Qué ventaja oncológica preventiva aporta realizar salpingectomía bilateral oportunista durante una histerectomía benigna con conservación ovárica?", "Reduce sustancialmente el riesgo futuro de carcinoma seroso epitelial de alto grado de ovario/trompa sin afectar de forma clínicamente relevante la reserva hormonal."),
                card("¿Qué maniobra reconstructiva en el cierre de la cúpula vaginal disminuye el riesgo futuro de prolapso apical?", "Incorporar y suspender los ligamentos uterosacros (y cardinales) hacia los ángulos y línea media de la cúpula vaginal (por ejemplo, suspensión tipo McCall modificada)."),
                card("¿Qué preparación antiséptica vaginal se recomienda previo a una histerectomía vaginal o abdominal?", "Povidona yodada acuosa o gluconato de clorhexidina al 4 % con bajo contenido alcohólico aprobada para mucosa vaginal, minimizando irritación e infección del sitio quirúrgico."),
                card("¿Qué hallazgo posoperatorio indica sospecha urgente de dehiscencia o evisceración de cúpula vaginal?", "Sensación súbita de bulto, dolor agudo o salida de contenido serosanguinolento o asas intestinales por vagina tras esfuerzo o coito precoz; requiere reparación quirúrgica inmediata."),
                card("Si durante una histerectomía ocurre cistotomía incidental de 2 cm en el domo vesical, ¿cuál es la reparación estándar?", "Cierre inmediato en dos planos con sutura sintética absorbible fina evitando incluir mucosa con material no absorbible y permanencia de sonda Foley 7–14 días."),
                card("¿Qué técnicas permiten completar por vía vaginal un útero miomatoso que no desciende después de ligar las arterias uterinas?", "Hemisección sagital uterina, resección en cuña o miomectomía intracavitaria/intramural secuencial bajo visión directa y protección vesicorrectal."),
                card("¿Cuál es la conducta inmediata si una paciente presenta fiebre, dolor lumbar unilateral e hidronefrosis en la primera semana pos-histerectomía?", "Descartar ligadura o lesión ureteral mediante tomografía urológica contrastada o ultrasonido renal e interconsultar urgentemente a urología para derivación o reparación."),
                card("¿Por qué está contraindicado usar tramadol de manera rutinaria en el posoperatorio de una mujer que continúa amamantando?", "Es un opioide controlado (Grupo II en México) con alerta FDA 2017 para evitar en lactancia por riesgo de sedación excesiva y depresión respiratoria neonatal grave."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 45 años, gesta 2 partos 2, con útero móvil equivalente a 10 semanas por miomatosis benigna y sin antecedente de endometriosis severa, solicita histerectomía. Según ACOG Committee Opinion 701, ¿cuál es la ruta de primera elección?",
                    [
                        ("Histerectomía abdominal abierta por incisión media infraumbilical", False, "Aumenta estancia, sangrado, infección y tiempo de incapacidad frente a rutas mínimamente invasivas."),
                        ("Histerectomía vaginal total", True, "Exacto: cuando es anatómicamente factible, la ruta vaginal es la preferida por mejores desenlaces clínicos, menor morbilidad y menor costo."),
                        ("Histerectomía supracervical abierta obligatoria para reducir prolapso", False, "La supracervical no reduce el prolapso futuro y mantiene riesgo de sangrado cíclico o patología cervical."),
                        ("Exenteración pélvica preventiva", False, "Solo corresponde a malignidad pélvica recurrente o localmente avanzada seleccionada."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 128 kg será sometida a histerectomía abdominal total por adenomiosis refractaria y niega alergias medicamentosas. ¿Qué esquema antibiótico profiláctico recomienda ACOG Practice Bulletin 195?",
                    [
                        ("Ninguno porque se trata de una cirugía limpia sin contacto mucoso", False, "La histerectomía es cirugía limpia-contaminada al abrir la cavidad vaginal y exige profilaxis siempre."),
                        ("Cefazolina 1 g vía oral dos horas antes del procedimiento", False, "Dosis insuficiente y vía inadecuada; debe administrarse intravenosa antes de incisión."),
                        ("Cefazolina 3 g intravenosa dentro de los 60 minutos previos a la incisión", True, "Correcto: para pacientes con peso igual o mayor a 120 kg, la dosis indicada de cefazolina es 3 g IV (2 g si pesan menos de 120 kg)."),
                        ("Meropenem más vancomicina durante siete días posoperatorios", False, "Espectro excesivo y duración innecesaria que promueve resistencia bacteriana e infección por Clostridioides."),
                    ],
                ),
                preg(
                    3,
                    "Durante la ligadura del pedículo de los vasos uterinos en una histerectomía abdominal, ¿a qué distancia aproximada lateral al cuello uterino cruza el uréter por debajo de la arteria uterina?",
                    [
                        ("A menos de 2 milímetros dentro del estroma endometrial", False, "No atraviesa el estroma endometrial ni el canal endocervical."),
                        ("Aproximadamente a 1.5 a 2 centímetros lateral al cérvix", True, "Exacto: esta proximidad explica por qué pinzar perpendicularmente y a ras del borde cervical resulta esencial para proteger el uréter."),
                        ("A más de 6 centímetros cerca de la pared ósea ilíaca", False, "Ese nivel corresponde a su trayecto proximal alto, no al cruce parametrial con la arteria uterina."),
                        ("En posición anterior sobre la cara vesical superior sin relación con los vasos uterinos", False, "El uréter corre posterior e inferior a la arteria uterina («agua bajo el puente»)."),
                    ],
                ),
                preg(
                    4,
                    "En una histerectomía vaginal, ya incidiste mucosa cervicovaginal y abriste el fondo de saco de Douglas. ¿Qué ligamentos debes pinzar y cortar primero para iniciar la liberación ascendente del útero?",
                    [
                        ("Ligamentos redondos y trompas de Falopio", False, "Esos son los pedículos fúndicos más altos y se abordan al final tras descender todo el útero."),
                        ("Ligamentos infundibulopélvicos desde la vagina", False, "No se alcanzan como primer pedículo por vía vaginal y exponen el uréter innecesariamente."),
                        ("Ligamentos uterosacros, conservando suturas largas como referencia apical", True, "Correcto: en la técnica vaginal se progresa de caudal a craneal empezando por uterosacros, luego cardinales y después arterias uterinas."),
                        ("Únicamente el tejido subcutáneo del monte de Venus", False, "No forma parte del abordaje vaginal ni del soporte uterino."),
                    ],
                ),
                preg(
                    5,
                    "Al finalizar una histerectomía benigna por vía vaginal, ¿qué maniobra durante el cierre de la cúpula reduce con mayor eficacia el riesgo tardío de prolapso apical?",
                    [
                        ("Dejar ambos ligamentos uterosacros libres dentro de la cavidad abdominal sin anclarlos", False, "Omite la reconstrucción del nivel I de soporte de DeLancey y predispone a prolapso de cúpula."),
                        ("Fijar y suspender los ligamentos uterosacros hacia la cúpula vaginal con sutura absorbible retardada", True, "Exacto: la suspensión tipo McCall modificada o fijación apical a uterosacros restaura el soporte superior de la vagina."),
                        ("Realizar cierre con grapadora cutánea metálica superficial", False, "Inapropiado para mucosa vaginal interna y genera riesgo de fístula y dolor."),
                        ("Rellenar la vagina con cemento quirúrgico hemostático", False, "Carece totalmente de indicación y causaría necrosis y sepsis."),
                    ],
                ),
                preg(
                    6,
                    "Durante una histerectomía difícil con adherencias anteriores, sospechas lesión vesical pero no hay orina visible claramente en campo. ¿Qué acción intraoperatoria ofrece la confirmación más precisa?",
                    [
                        ("Cerrar la cavidad inmediatamente y esperar dos semanas a ver si sale líquido vaginal", False, "Retrasa el diagnóstico, expone a fístula vesicovaginal y obliga a reintervención mayor."),
                        ("Instilar solución salina con azul de metileno en la vejiga y/o realizar cistoscopía diagnóstica buscando fuga y chorros ureterales", True, "Correcto: la distensión retrógrada detecta cistotomías pequeñas y la cistoscopía evalúa tanto mucosa vesical como permeabilidad ureteral bilateral."),
                        ("Retirar definitivamente la sonda Foley en quirófano para estimular micción espontánea", False, "Impide cuantificar diuresis y oculta hematuria o fuga vesical."),
                        ("Administrar un diurético de asa sin explorar el defecto sospechado", False, "Aumenta presión intravesical y extravasación sin ubicar ni reparar la lesión."),
                    ],
                ),
                preg(
                    7,
                    "A las tres semanas de una histerectomía total vaginal, la paciente acude tras esfuerzo intenso con sensación de masa saliendo por vagina y dolor pélvico agudo. En la inspección notas asas intestinales asomando por el vértice vaginal. ¿Cuál es la conducta inmediata?",
                    [
                        ("Indicar baños de asiento tibios y antibiótico oral con revisión en un mes", False, "Constituye una emergencia quirúrgica con riesgo de estrangulación intestinal, peritonitis y sepsis."),
                        ("Colocar compresas estériles húmedas, iniciar antibióticos intravenosos y programar reparación quirúrgica urgente", True, "Exacto: la evisceración de cúpula vaginal exige cobertura estéril, estabilización, evaluación de viabilidad intestinal y cierre quirúrgico inmediato."),
                        ("Empujar suavemente las asas y dar de alta con analgésico oral", False, "Riesgo grave de perforación o sepsis intraabdominal oculta."),
                        ("Insertar un pesario de anillo para sostener la evisceración en domicilio", False, "Un pesario nunca trata una dehiscencia aguda abierta ni contiene asas expuestas."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la razón principal para proponer salpingectomía bilateral oportunista durante una histerectomía benigna en una mujer de 44 años de riesgo poblacional promedio?",
                    [
                        ("Tratar síntomas vasomotores reemplazando estrógenos ováricos", False, "La extirpación tubárica no trata síntomas vasomotores ni produce estrógenos."),
                        ("Reducir el riesgo futuro de carcinoma seroso de alto grado de ovario preservando la función ovárica", True, "Correcto: gran proporción de estos cánceres se origina en el epitelio fimbrial tubárico, por lo que retirar las trompas disminuye riesgo sin inducir menopausia quirúrgica."),
                        ("Prevenir permanentemente el prolapso de cúpula vaginal", False, "Las trompas no aportan soporte anatómico apical a la vagina."),
                        ("Evitar la necesidad de profilaxis antibiótica antes de la incisión", False, "La profilaxis con cefazolina sigue siendo obligatoria en toda histerectomía."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Elección de vía y protección ureteral en histerectomía benigna",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 46 años, gesta 3 partos 3, peso 78 kg, con sangrado uterino anormal refractario a DIU-LNG y ácido tranexámico. Biopsia endometrial negativa a malignidad, útero móvil de 10 semanas sin sospecha de endometriosis profunda y descenso adecuado. ¿Cuál es la vía de elección y la profilaxis correcta?",
                        "opciones": [
                            {"t": "Histerectomía abdominal abierta con incisión media y vancomicina por 5 días", "ok": False, "ir": "n1", "fb": "Vía innecesariamente invasiva y profilaxis antibiótica excesiva sin indicación."},
                            {"t": "Histerectomía vaginal total con cefazolina 2 g IV preincisión, antisepsia vaginal y compresión neumática intermitente", "ok": True, "ir": "n2", "fb": "Excelente decisión basada en ACOG CO 701 y PB 195: ruta vaginal prioritaria y prevención infecciosa y tromboembólica exacta."},
                            {"t": "Histerectomía abdominal sin profilaxis antibiótica por tratarse de causa benigna", "ok": False, "ir": "n1", "fb": "La histerectomía siempre es cirugía limpia-contaminada que requiere cefazolina profiláctica."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la cirugía vaginal ya realizaste colpotomía, entraste al fondo de saco de Douglas y ligaste ambos uterosacros con suturas de referencia. Al traccionar el útero para tomar la arteria uterina derecha ocurre un sangrado lateral moderado. ¿Cómo actúas para proteger el uréter?",
                        "opciones": [
                            {"t": "Aplicar tres pinzas grandes a ciegas hacia la pared pélvica lateral y dar puntos en X profundos", "ok": False, "ir": "n2", "fb": "Error crítico: las pinzas laterales a ciegas lesionan fácilmente el uréter a 1.5–2 cm del cérvix."},
                            {"t": "Secar con aspiración y compresión suave, identificar el borde cervical con valva vesical lateral protegiendo el uréter y pinzar perpendicular a ras del útero", "ok": True, "ir": "n3", "fb": "Técnica segura y reproducible: visión directa, retracción vesicoureteral adecuada y control pegado al istmo."},
                            {"t": "Administrar óxido nitroso y concluir la cirugía dejando taponamiento vaginal sin hemostasia", "ok": False, "ir": "n2", "fb": "El sangrado arterial o de pedículo exige hemostasia quirúrgica definitiva antes de cerrar."},
                        ],
                    },
                    "n3": {
                        "texto": "El útero sale íntegro con hemostasia completa. Vas a realizar el cierre de la cúpula vaginal. ¿Qué detalle técnico y de seguimiento evita secuelas importantes?",
                        "opciones": [
                            {"t": "Cerrar solo mucosa superficial dejando sueltos los uterosacros y autorizar coito en siete días", "ok": False, "ir": "n3", "fb": "Predispone tanto a prolapso de cúpula tardío como a evisceración vaginal aguda."},
                            {"t": "No cerrar la cúpula ni revisar hemostasia para ahorrar cinco minutos", "ok": False, "ir": "n3", "fb": "Deja riesgo elevado de sangrado, infección y evisceración."},
                            {"t": "Incorporar los ligamentos uterosacros para suspensión apical con sutura absorbible retardada, confirmar hemostasia e indicar abstinencia vaginal de 6–8 semanas con datos de alarma", "ok": True, "ir": "fin", "fb": "Completaste la cirugía con excelencia técnica: soporte nivel I restaurado y egreso seguro."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste los pilares de la histerectomía abdominal y vaginal benigna: elección de ruta (ACOG CO 701), profilaxis por peso (PB 195), secuencia de pedículos, protección ureteral y suspensión apical.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Committee Opinion No. 701 — Choosing the Route of Hysterectomy for Benign Disease", "anio": 2017, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/06/choosing-the-route-of-hysterectomy-for-benign-disease"},
                {"nombre": "ACOG Practice Bulletin No. 195 — Prevention of Infection After Gynecologic Procedures", "anio": 2018, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2018/06/prevention-of-infection-after-gynecologic-procedures"},
                {"nombre": "ACOG Practice Bulletin No. 232 — Prevention of Venous Thromboembolism in Gynecologic Surgery", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2021/08/prevention-of-venous-thromboembolism-in-gynecologic-surgery"},
                {"nombre": "NICE NG88 — Heavy Menstrual Bleeding: Assessment and Management", "anio": 2021, "url": "https://www.nice.org.uk/guidance/ng88"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b3-endometriosis-adenomiosis",
            "numero": 3,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Endometriosis y adenomiosis",
            "subtitulo": "Fisiopatología inflamatoria estrógeno-dependiente, diagnóstico clínico-imagenológico (ESHRE 2022), criterios MUSA e imagen avanzada, clasificación rASRM/ENZIAN/EFI, terapia hormonal de primera y segunda línea e indicaciones quirúrgicas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mecanismos compartidos de endometriosis y adenomiosis, mapeo transvaginal e imagen por resonancia, estadios rASRM e índice EFI y algoritmo médico frente a cirugía preservadora",
            "preguntaInicial": "Atiendes a una paciente de 27 años con dismenorrea secundaria incapacitante, dispareunia profunda y dolor al evacuar durante la menstruación. El ultrasonido transvaginal experto reporta un endometrioma ovárico izquierdo de 4 cm y ausencia del signo de deslizamiento uterino posterior: ¿necesitas confirmar histológicamente por laparoscopía antes de iniciar tratamiento hormonal o qué avalan las guías ESHRE 2022?",
            "resumen": {
                "intro": "La endometriosis y la adenomiosis son enfermedades ginecológicas inflamatorias crónicas dependientes de estrógenos que comparten vías fisiopatológicas y suelen coexistir hasta en el 30 al 70 % de las pacientes. Su retraso diagnóstico promedio supera los seis años cuando se minimiza el dolor menstrual. Para el residente de segundo año, aplicar la guía ESHRE 2022 representa un cambio de paradigma: priorizar el diagnóstico clínico-imagenológico temprano, iniciar supresión hormonal escalonada sin demora y reservar la cirugía para indicaciones concretas que protejan la reserva ovárica.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología compartida y fenotipos anatómicos",
                        "rotulos": [
                            "Teorías de implantación y metaplasia",
                            "Hiperestrogenismo local y resistencia a progesterona",
                            "Tres fenotipos de endometriosis pélvica",
                            "Adenomiosis y zona de unión miometrial",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b3-svg-endometriosis-adenomiosis",
                            "Síntesis de fisiopatología, cambio diagnóstico ESHRE 2022, sistemas rASRM/EFI y escalones de tratamiento médico y quirúrgico.",
                        ),
                        "puntos": [
                            "La endometriosis se define por la presencia de glándulas y estroma endometrial fuera de la cavidad uterina. Ninguna teoría única explica todos los casos: la menstruación retrógrada de Sampson da cuenta de lesiones pélvicas habituales, mientras la metaplasia celómica, la activación de células madre y la diseminación linfovascular explican focos extrapélvicos como pleura, ombligo o diafragma. Además, la disfunción inmunitaria peritoneal impide depurar eficazmente el tejido endometrial refluido durante la menstruación.",
                            "Una vez implantado el tejido ectópico, la sobreexpresión local de aromatasa eleva la síntesis de estradiol y prostaglandinas, mientras la alteración en receptores reduce la sensibilidad a la progesterona. Esto perpetúa inflamación neurogénica, neoangiogénesis, infiltración de fibras nerviosas nociceptivas, fibrosis cicatricial y sensibilización central del dolor, explicando por qué las molestias persisten incluso con lesiones anatómicas pequeñas o tras resecciones quirúrgicas incompletas.",
                            "Clínicamente se distinguen tres fenotipos que suelen coexistir: endometriosis peritoneal superficial (lesiones rojas activas, negras en quemadura de pólvora o blancas fibróticas), endometrioma ovárico (quiste con contenido achocolatado de sangre vieja) y endometriosis infiltrante profunda, definida como invasión mayor a 5 mm bajo la superficie peritoneal afectando ligamentos uterosacros, tabique rectovaginal, intestino, vejiga o uréter.",
                            "En la adenomiosis, las glándulas y el estroma endometrial invaden el espesor del miometrio con hipertrofia reactiva circundante, habitualmente por microtraumas e hiperperistalsis en la zona de unión endometrial-miometrial (favorecidos por multiparidad o procedimientos uterinos previos). Puede ser focal (incluyendo adenomioma bien delimitado) o difusa, provocando útero globular hipersensible, sangrado menstrual abundante prolongado y dismenorrea progresiva.",
                        ],
                    },
                    {
                        "titulo": "Evaluación clínica dirigida y paradigma diagnóstico ESHRE 2022",
                        "rotulos": [
                            "Interrogatorio de las cinco «D» clásicas",
                            "Exploración pélvica y rectovaginal focalizada",
                            "Fin de la laparoscopía obligatoria previa",
                            "Diagnóstico diferencial y papel del CA-125",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico estructurado que integra síntomas cíclicos, exploración dirigida e imagen avanzada para evitar retrasos de años.",
                        ),
                        "puntos": [
                            "Sospecha endometriosis ante dismenorrea secundaria progresiva que interfiere con actividades, dispareunia profunda, dolor pélvico crónico no cíclico, disquecia (dolor al evacuar cíclico), disuria o hematuria menstrual e infertilidad. En adenomiosis predominan el sangrado menstrual abundante prolongado y la dismenorrea que suele empeorar con la edad reproductiva tardía.",
                            "La exploración con espéculo puede revelar lesiones azuladas o nodulares en fórnix vaginal posterior. El tacto bimanual y rectovaginal evalúa movilidad uterina reducida o retroversión fija, dolor exquisito o engrosamiento nodular en ligamentos uterosacros y masas anexiales sensibles. En adenomiosis el útero suele percibirse aumentado de tamaño, simétrico o globular y doloroso.",
                            "La guía ESHRE 2022 abandonó el antiguo dogma de que la laparoscopía con biopsia era indispensable como primer paso diagnóstico. Hoy se recomienda integrar clínica e imagen dirigida para establecer un diagnóstico clínico de trabajo e iniciar tratamiento empírico de primera línea sin exponer innecesariamente a la paciente a cirugía invasiva ni retrasar el alivio sintomático.",
                            "El marcador CA-125 puede elevarse moderadamente en endometriosis avanzada y adenomiosis, pero carece de sensibilidad y especificidad suficientes; por ello no se recomienda como prueba diagnóstica ni de tamizaje. Descarta siempre embarazo, enfermedad pélvica inflamatoria, síndrome de intestino irritable, cistitis intersticial y miomatosis coexistente antes de fijar el plan definitivo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una joven de 21 años presenta dismenorrea incapacitante de dos años y dispareunia profunda. Su ultrasonido transvaginal inicial es normal y solicita tratamiento. ¿Debes esperar una laparoscopía diagnóstica antes de prescribir terapia hormonal?",
                            "respuesta": "No. Conforme a ESHRE 2022, un ultrasonido normal no descarta endometriosis peritoneal superficial; está indicado iniciar tratamiento empírico de primera línea con analgésicos y supresión hormonal, reservando cirugía para falla terapéutica, sospecha profunda compleja o metas específicas.",
                        },
                    },
                    {
                        "titulo": "Ultrasonido transvaginal experto y resonancia magnética",
                        "rotulos": [
                            "Endometrioma y signo de deslizamiento IDEA",
                            "Criterios MUSA de adenomiosis en ecografía",
                            "Aportes de la resonancia magnética pélvica",
                            "Evaluación renal en enfermedad profunda",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Rastreo ecográfico dinámico transvaginal buscando endometriomas, movilidad de fondo de saco y signos miometriales MUSA.",
                        ),
                        "puntos": [
                            "El ultrasonido transvaginal realizado con protocolo sistemático IDEA ofrece altísima precisión para endometriomas y enfermedad infiltrante profunda. El endometrioma clásico se observa como quiste unilocular o multilocular con ecos internos homogéneos de baja amplitud en «vidrio esmerilado» sin vascularidad interna. La ausencia de signo de deslizamiento al presionar entre útero y recto sugiere obliteración del fondo de saco de Douglas.",
                            "Para diagnosticar adenomiosis, los criterios internacionales MUSA distinguen signos directos e indirectos. Son directos los quistes anecoicos intramiometriales, islas hiperecogénicas y brotes o líneas subendometriales; son indirectos el útero globular, el engrosamiento asimétrico de una pared (habitualmente posterior), la sombra en abanico o persiana veneciana, la vascularidad translesional y la zona de unión irregular.",
                            "La resonancia magnética pélvica multiparamétrica resulta especialmente valiosa para mapear enfermedad infiltrante profunda extrapélvica o multifocal (intestino, vejiga, raíces sacras) y confirmar adenomiosis cuando la ecografía es equívoca. Su alta resolución de contraste distingue implantes hemorrágicos de lesiones fibróticas y mide el engrosamiento de la zona de unión (clásicamente mayor o igual a 12 mm).",
                            "En toda paciente con endometriosis profunda conocida, nódulo parametrial grande o disuria cíclica, incluye rastreo ecográfico renal y ureteral para descartar hidronefrosis silenciosa. La obstrucción ureteral indolora por fibrosis extrínseca puede provocar pérdida progresiva e irreversible del parénquima renal si no se detecta y descomprime oportunamente.",
                        ],
                    },
                    {
                        "titulo": "Sistemas de clasificación: rASRM, ENZIAN y puntaje EFI",
                        "rotulos": [
                            "Estadificación anatómica rASRM (I–IV)",
                            "Por qué rASRM no refleja la severidad del dolor",
                            "Clasificación #Enzian para enfermedad profunda",
                            "Índice EFI y pronóstico de fertilidad",
                        ],
                        "puntos": [
                            "El sistema revisado de la Sociedad Americana de Medicina Reproductiva (rASRM) asigna puntos según tamaño y profundidad de implantes peritoneales u ováricos y extensión de adherencias anexiales u obliteración del fondo de saco: estadio I mínima (1–5), II leve (6–15), III moderada (16–40) y IV severa (más de 40 puntos). Facilita comunicación quirúrgica estandarizada, seguimiento comparativo y registro preciso en el expediente clínico.",
                            "Una limitación crucial de rASRM es su pobre correlación con la intensidad del dolor y la calidad de vida: una paciente con pocos implantes peritoneales superficiales estadio I puede sufrir dolor neuropático severo, mientras otra con endometrioma grande estadio IV puede consultar solo por infertilidad sin dismenorrea intensa. Por ello las decisiones terapéuticas se basan en síntomas, órganos comprometidos y metas reproductivas, nunca solo en el estadio.",
                            "El sistema complementario #Enzian supera el vacío de rASRM en endometriosis profunda e incluye evaluación por imagen preoperatoria: clasifica compartimento rectovaginal (A), ligamentos uterosacros y pared pélvica (B), recto-sigmoides (C) y localizaciones extragenitales o adenomiosis (F), además de peritoneo (P), ovario (O) y trompa (T), permitiendo planear equipos multidisciplinarios con coloproctología o urología antes de entrar a quirófano.",
                            "El Endometriosis Fertility Index (EFI) califica de 0 a 10 puntos al concluir una laparoscopía combinando factores históricos (edad, años de infertilidad, embarazo previo) con puntajes anatómicos funcionales de trompas, fimbrias y ovarios. Predice la probabilidad de concepción espontánea posquirúrgica y orienta cuándo referir temprano a fertilización in vitro sin desgastar tiempo valioso en pacientes con baja reserva ovárica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 años con antecedente de laparoscopía hace dos meses acude con informe que reporta endometriosis estadio IV por rASRM e índice EFI de 3/10. Desea saber qué significa el estadio IV respecto a su dolor futuro y si debe esperar dos años intentando embarazo espontáneo.",
                            "respuesta": "Aclara que rASRM IV refleja mayor extensión anatómica pero no determina necesariamente la intensidad futura del dolor. En cambio, un puntaje EFI bajo de 3/10 indica probabilidad muy reducida de embarazo espontáneo posquirúrgico, por lo que conviene referir oportunamente a biología de la reproducción para valorar fertilización in vitro.",
                        },
                    },
                    {
                        "titulo": "Manejo hormonal escalonado y seguridad farmacológica",
                        "rotulos": [
                            "Primera línea: analgésicos y hormonales combinados",
                            "Progestágenos orales y DIU-LNG en adenomiosis",
                            "Segunda línea: análogos GnRH y terapia add-back",
                            "Infertilidad actual y alertas farmacológicas",
                        ],
                        "puntos": [
                            "En mujeres que no buscan embarazo inmediato, el tratamiento médico suprime ovulación o estabiliza el endometrio ectópico reduciendo inflamación y dolor. La primera línea combina AINEs de acción rápida (idealmente iniciados poco antes del sangrado) con anticonceptivos hormonales combinados en esquema cíclico o continuo, recordando excluir contraindicaciones trombóticas según criterios de elegibilidad de la OMS.",
                            "Los progestágenos solos ofrecen alternativa excelente cuando existen contraindicaciones para estrógenos o intolerancia: dienogest (2 mg diarios), acetato de noretindrona o acetato de medroxiprogesterona de depósito inducen atrofia endometrial sostenida con eficacia comparable a agonistas de GnRH. En adenomiosis con sangrado menstrual abundante, el DIU liberador de levonorgestrel de 52 mg constituye una de las herramientas más efectivas.",
                            "La segunda línea agrupa agonistas (leuprolida, goserelina) y antagonistas orales de GnRH (elagolix, relugolix), indicados ante dolor refractario a primera línea o contraindicación previa. Para prevenir pérdida de densidad mineral ósea y síntomas climatéricos severos, deben asociarse desde el inicio o precozmente con terapia hormonal add-back de dosis bajas y limitar duración conforme a evidencia.",
                            "Si la paciente desea embarazo actual, ninguna supresión hormonal debe prescribirse porque inhibe la ovulación y no mejora fertilidad espontánea. Cuida además la seguridad analgésica: evita AINEs a partir de las 20 semanas si hay gestación confirmada o sospechada y proscríbelos después de las 30 semanas; evita opioides crónicos y tramadol (Grupo II en México; evitar en lactancia por alerta FDA 2017).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 32 años con endometriosis conocida desea embarazarse en los próximos meses y solicita iniciar dienogest o leuprolida para mejorar su tasa de concepción espontánea antes de intentar. ¿Qué le explicas?",
                            "respuesta": "Que el tratamiento hormonal supresor alivia el dolor pero no mejora la fertilidad y además impide concebir mientras se usa. Si desea embarazo actual, conviene suspender supresión hormonal y realizar estudio dirigido de infertilidad o referir a biología de la reproducción según edad y reserva ovárica.",
                        },
                    },
                    {
                        "titulo": "Indicaciones quirúrgicas, reserva ovárica y seguimiento crónico",
                        "rotulos": [
                            "Cuándo indicar cirugía laparoscópica",
                            "Escisión de endometrioma y protección de AMH",
                            "Cirugía en adenomiosis refractaria",
                            "Supresión posoperatoria y riesgo oncológico",
                        ],
                        "puntos": [
                            "Las indicaciones quirúrgicas incluyen dolor pélvico incapacitante refractario a tratamiento médico óptimo, endometrioma sintomático grande o con características atípicas sospechosas de malignidad, obstrucción ureteral o intestinal significativa por nódulos profundos e infertilidad seleccionada en mujeres jóvenes con buena reserva ovárica. La cirugía idealmente la ejecuta un equipo experto capaz de resolver enfermedad profunda en un solo tiempo.",
                            "En el endometrioma ovárico, la cistectomía (escisión de la cápsula) logra menor recurrencia y mayor alivio del dolor que el simple drenaje con coagulación, pero disminuye la hormona antimülleriana (AMH) si se abusa de la electrocoagulación en el hilio. Antes de operar endometriomas bilaterales o recurrentes, mide AMH, explica riesgos con franqueza y valora consejería sobre preservación de fertilidad mediante vitrificación de ovocitos en centros acreditados.",
                            "En adenomiosis refractaria al DIU-LNG y supresión hormonal, la histerectomía constituye la solución definitiva cuando existe paridad satisfecha, ofreciendo alivio completo del sangrado y mejoría sustancial del dolor. En mujeres jóvenes con adenomioma focal y fuerte deseo genésico, la adenomiomectomía citoreductora puede aliviar síntomas y sangrado en centros especializados, pero exige advertir riesgo elevado de ruptura uterina futura y posible menor capacidad gestacional.",
                            "Tras una cirugía conservadora de endometriosis, la terapia hormonal posoperatoria continua (anticonceptivo combinado, dienogest o DIU-LNG) reduce drásticamente las tasas de recurrencia de dolor y endometrioma si no se busca embarazo inmediato. Finalmente, aunque el riesgo absoluto sigue siendo bajo (<1–2 %), informa la ligera asociación de endometriomas crónicos con carcinoma de ovario de células claras o endometrioide y evalúa cualquier cambio rápido, papilas o vascularidad sólida nueva en perimenopausia o posmenopausia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación rápida: endometriosis frente a adenomiosis",
                    "columnas": ["Aspecto", "Endometriosis", "Adenomiosis"],
                    "filas": [
                        ["Localización histológica", "Glándulas/estroma fuera de la cavidad uterina", "Glándulas/estroma dentro del miometrio"],
                        ["Cuadro clínico típico", "Dismenorrea, dispareunia profunda, disquecia, infertilidad", "Sangrado abundante, dismenorrea, útero globular"],
                        ["Signos ecográficos clave", "Vidrio esmerilado, deslizamiento negativo", "Asimetría, quistes miometriales, sombra en abanico (MUSA)"],
                        ["Primera línea médica", "AINEs, ACO continuos, progestágenos, DIU-LNG", "DIU-LNG 52 mg, progestágenos, tranexámico, ACO"],
                        ["Cirugía definitiva / focal", "Escisión laparoscópica preservadora o histerectomía", "Histerectomía definitiva (adenomiomectomía selectiva)"],
                    ],
                },
                "banderas_rojas": [
                    "Retrasar el inicio de tratamiento empírico seguro exigiendo laparoscopía diagnóstica obligatoria cuando la clínica e imagen ya orientan a endometriosis.",
                    "Endometriosis infiltrante profunda con disuria cíclica o nódulos parametriales sin descartar hidronefrosis silenciosa por ultrasonido renal.",
                    "Omitir consejería sobre pérdida de reserva ovárica (AMH) y criopreservación antes de operar endometriomas bilaterales o recurrentes.",
                    "Prescribir supresión hormonal ovulatoria (ACO, dienogest o GnRH) en pacientes cuyo objetivo inmediato es lograr embarazo espontáneo.",
                    "Crecimiento rápido o aparición de proyecciones sólidas vasculares dentro de un endometrioma, especialmente en perimenopausia o posmenopausia.",
                ],
                "perlas": [
                    "El puntaje rASRM ordena la anatomía quirúrgica pero no predice intensidad del dolor; guía las decisiones por síntomas, órganos en riesgo y metas reproductivas.",
                    "La guía ESHRE 2022 respalda el diagnóstico clínico-imagenológico mediante ultrasonido transvaginal experto y resonancia magnética sin laparoscopía obligada.",
                    "El signo ecográfico de vidrio esmerilado y la pérdida de deslizamiento uterino posterior sugieren endometrioma y obliteración del fondo de saco de Douglas.",
                    "En adenomiosis con sangrado menstrual abundante y deseo de conservar útero, el DIU liberador de levonorgestrel de 52 mg ofrece altísima eficacia.",
                    "Indica siempre terapia add-back junto a análogos de GnRH prolongados para proteger la densidad mineral ósea y controlar bochornos.",
                    "La supresión hormonal posoperatoria prolongada reduce significativamente la recurrencia de endometriomas y dolor cuando no se busca embarazo inmediato.",
                ],
            },
            "guion": {
                "entrada": "En el tercer tema de Cirugía Ginecológica Benigna R2 abordamos endometriosis y adenomiosis. Ambas enfermedades inflamatorias comparten vías hormonales y hoy exigen diagnóstico precoz por imagen y tratamiento personalizado sin demora.",
                "puentes": [
                    "Primero comprendamos la fisiopatología dependiente de estrógenos, los tres fenotipos de endometriosis y cómo invade el miometrio la adenomiosis.",
                    "Después revisemos el interrogatorio clave y por qué ESHRE 2022 eliminó la exigencia de laparoscopía antes de iniciar tratamiento médico.",
                    "Pasemos al ultrasonido transvaginal experto con criterios IDEA y MUSA, y cuándo pedir resonancia magnética o rastreo renal.",
                    "Aclaremos qué mide realmente cada clasificación: rASRM para anatomía, #Enzian para enfermedad profunda y EFI para pronóstico reproductivo.",
                    "Revisemos el escalón terapéutico desde primera hasta segunda línea con add-back, cuidando el escenario de deseo de embarazo.",
                    "Cerremos con indicaciones quirúrgicas, protección de la reserva ovárica frente al bisturí y prevención hormonal de recurrencias.",
                ],
                "cierre": "Reconocer pronto el dolor pélvico crónico, usar imagen experta sin exigir cirugías innecesarias y proteger tanto riñón como reserva ovárica cambia radicalmente el pronóstico de estas pacientes.",
            },
            "tarjetas": [
                card("¿Qué cambio diagnóstico fundamental estableció la guía ESHRE 2022 respecto a la laparoscopía en endometriosis?", "La laparoscopía ya no es requisito obligatorio para iniciar tratamiento; se avala diagnóstico clínico respaldado por ultrasonido transvaginal experto o resonancia magnética y manejo empírico temprano."),
                card("¿Cuáles son los tres fenotipos clásicos de endometriosis pélvica y qué umbral define enfermedad infiltrante profunda?", "Peritoneal superficial, endometrioma ovárico e infiltrante profunda; esta última se define como invasión mayor a 5 mm bajo la superficie peritoneal."),
                card("¿Qué hallazgos ultrasonográficos directos e indirectos integran los criterios MUSA para adenomiosis?", "Directos: quistes intramiometriales, islas hiperecogénicas y líneas subendometriales; indirectos: útero globular, asimetría parietal, sombra en abanico, vascularidad translesional y zona de unión irregular."),
                card("¿Por qué no debe usarse el estadio rASRM como único criterio para decidir la agresividad terapéutica del dolor en endometriosis?", "Porque la extensión anatómica rASRM (I–IV) tiene escasa correlación con la intensidad del dolor, la calidad de vida y la respuesta analgésica de la paciente."),
                card("¿Qué utilidad clínica práctica aporta el puntaje Endometriosis Fertility Index (EFI) al concluir una laparoscopía?", "Califica de 0 a 10 combinando historia y función tuboovárica posquirúrgica para predecir embarazo espontáneo y decidir cuándo referir a fertilización in vitro."),
                card("¿Cuál es la conducta de primera línea farmacológica en endometriosis y adenomiosis sin deseo inmediato de embarazo?", "Analgésicos (AINEs) asociados a anticonceptivos hormonales combinados, progestágenos orales (por ejemplo dienogest 2 mg) o DIU liberador de levonorgestrel de 52 mg."),
                card("¿Qué complicación orgánica silenciosa debe descartarse mediante ultrasonido renal en toda endometriosis infiltrante profunda?", "Hidronefrosis u obstrucción ureteral indolora por fibrosis extrínseca, capaz de causar pérdida progresiva e irreversible de la función renal."),
                card("¿Qué signo ecográfico clásico define al endometrioma ovárico y qué hallazgo sugiere obliteración del fondo de saco de Douglas?", "Quiste con ecos internos homogéneos en vidrio esmerilado sin flujo interno; la ausencia del signo de deslizamiento entre útero y recto sugiere obliteración de Douglas."),
                card("¿Por qué no se recomienda el antígeno CA-125 como prueba diagnóstica rutinaria de endometriosis en atención clínica?", "Porque carece de sensibilidad y especificidad suficientes: un resultado normal no descarta la enfermedad y valores elevados también aparecen en otras causas inflamatorias o neoplásicas."),
                card("En una paciente con endometriomas bilaterales que será llevada a laparoscopía, ¿qué evaluación y precaución protegen su fertilidad futura?", "Medir hormona antimülleriana (AMH), aconsejar criopreservación de ovocitos si corresponde y aplicar técnica escisional evitando electrocoagulación agresiva cerca del hilio ovárico."),
                card("¿Qué medida posoperatoria disminuye significativamente la recurrencia del dolor y de los endometriomas tras cirugía conservadora?", "Mantener supresión hormonal posoperatoria continua (anticonceptivos combinados, progestágenos o DIU-LNG) mientras la paciente no busque embarazo."),
                card("¿Qué espesor de la zona de unión en resonancia magnética pélvica apoya fuertemente el diagnóstico de adenomiosis?", "Un grosor de la zona de unión miometrial igual o superior a 12 mm (además de asimetría, quistes y estriaciones focales)."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 26 años acude por dismenorrea secundaria severa, dispareunia profunda y disquecia cíclica. Según la guía ESHRE 2022, ¿cuál es la afirmación correcta respecto al diagnóstico inicial?",
                    [
                        ("Debe suspenderse todo analgésico hasta obtener biopsia peritoneal por laparoscopía", False, "ESHRE 2022 elimina ese requisito y respalda terapia empírica oportuna para evitar retraso diagnóstico."),
                        ("El diagnóstico clínico apoyado en ultrasonido transvaginal experto o resonancia magnética permite iniciar tratamiento hormonal sin laparoscopía obligatoria", True, "Exacto: el paradigma actual prioriza imagen de alta calidad y alivio sintomático temprano, reservando cirugía para indicaciones específicas."),
                        ("Una determinación normal de CA-125 descarta completamente endometriosis profunda", False, "El CA-125 tiene baja sensibilidad y nunca debe emplearse para descartar la enfermedad."),
                        ("Solo puede diagnosticarse endometriosis después de la menopausia", False, "Es una enfermedad fundamentalmente de mujeres en edad reproductiva, incluyendo adolescentes."),
                    ],
                ),
                preg(
                    2,
                    "Al realizar un ultrasonido transvaginal en una paciente con dismenorrea y sangrado abundante observas un útero globular, pared posterior notablemente más gruesa que la anterior, quistes anecoicos intramiometriales y sombras lineales en abanico. ¿Cuál es el diagnóstico más probable?",
                    [
                        ("Pólipo endometrial pediculado simple", False, "Un pólipo se localiza dentro de la cavidad endometrial y suele tener vaso nutricio único, no quistes intramiometriales."),
                        ("Adenomiosis uterina según criterios MUSA", True, "Correcto: los signos directos (quistes miometriales) e indirectos (globular, asimétrico, sombra en abanico) confirman adenomiosis con alta probabilidad."),
                        ("Embarazo ectópico cornual roto", False, "No hay saco gestacional excéntrico ni hemoperitoneo descrito."),
                        ("Quiste folicular funcional de ovario derecho", False, "Los hallazgos descritos son estrictamente uterinos y miometriales."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál es la relación clínica correcta entre el estadio rASRM (I a IV) y la intensidad del dolor pélvico percibido por la paciente con endometriosis?",
                    [
                        ("Existe correlación lineal perfecta entre puntaje y escala visual análoga de dolor", False, "Falso clásico de examen: el estadio anatómico no predice el dolor."),
                        ("Las pacientes en estadio I nunca presentan dolor severo ni requieren tratamiento", False, "Lesiones superficiales pequeñas con alta inflamación neurogénica pueden causar dolor incapacitante."),
                        ("La correlación es pobre; la decisión terapéutica debe guiarse por síntomas, afectación orgánica y deseos reproductivos", True, "Exacto: rASRM describe extensión quirúrgica y adherencias, no severidad sintomática."),
                        ("rASRM solo aplica para estadificar carcinoma de endometrio", False, "El cáncer endometrial se estadifica con el sistema FIGO clínico-molecular, no rASRM."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 35 años con adenomiosis sintomática y sangrado menstrual abundante desea conservar el útero y no busca embarazo actualmente. ¿Cuál intervención médica ofrece el mejor balance de eficacia y control local?",
                    [
                        ("DIU liberador de levonorgestrel de 52 mg", True, "Exacto: el DIU-LNG es primera línea altamente eficaz para reducir tanto sangrado menstrual abundante como dismenorrea en adenomiosis."),
                        ("Suplementación con estrógenos equinos conjugados sin progestágeno", False, "Agrava tanto adenomiosis como hiperplasia endometrial y sangrado."),
                        ("Tramadol oral continuo como terapia de mantenimiento a largo plazo", False, "Los opioides no controlan la patología subyacente y presentan alto riesgo de dependencia y restricciones del Grupo II."),
                        ("Histeroscopía diagnóstica trimestral sin medicación", False, "La visualización sola no trata el miometrio ni el sangrado."),
                    ],
                ),
                preg(
                    5,
                    "Durante la valoración de una paciente con endometriosis infiltrante profunda del tabique rectovaginal y ligamentos uterosacros, refiere disuria intermitente. ¿Qué estudio complementario no debe omitirse por riesgo de daño orgánico silencioso?",
                    [
                        ("Radiografía simple de muñeca izquierda", False, "Sin relación clínica con afectación pélvica profunda."),
                        ("Ultrasonido renal y ureteral para descartar hidronefrosis por atrapamiento extrínseco", True, "Correcto: la fibrosis ureteral suele ser asintomática en fases iniciales y puede conducir a pérdida renal irreversible."),
                        ("Determinación seriada mensual de CA-19-9 únicamente", False, "No sustituye la evaluación anatómica de la vía urinaria superior."),
                        ("Espirometría basal como único estudio obligatorio", False, "Solo se orienta si se sospecha endometriosis torácica o diafragmática específica."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer de 30 años presenta dolor pélvico refractario a anticonceptivos combinados y dienogest, por lo que se indica un agonista de GnRH durante seis meses. ¿Qué estrategia resulta obligatoria o altamente recomendada para proteger su salud ósea?",
                    [
                        ("Indicar reposo absoluto en cama durante todo el tratamiento", False, "El sedentarismo acelera la pérdida mineral ósea y aumenta riesgo trombótico."),
                        ("Asociar terapia hormonal add-back en dosis bajas (estrógeno/progestina) para mitigar hipoestrogenismo", True, "Exacto: la terapia add-back mantiene la eficacia analgésica mientras previene osteoporosis acelerada y síntomas vasomotores severos."),
                        ("Aumentar al doble la dosis del agonista de GnRH cada mes", False, "Empeora efectos hipoestrogénicos sin aumentar eficacia clínica."),
                        ("Suspender calcio y vitamina D durante todo el ciclo", False, "Por el contrario, se recomienda asegurar aporte adecuado de calcio y vitamina D."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 29 años con endometriomas bilaterales de 5 cm y deseo de fertilidad futura será programada para laparoscopía. ¿Qué conducta quirúrgica y consejería previa protege mejor su potencial reproductivo?",
                    [
                        ("Ooforectomía bilateral inmediata en todos los casos para evitar recurrencia", False, "Causa menopausia quirúrgica prematura irreversible en una mujer joven que desea hijos."),
                        ("Drenar los quistes dejando la cápsula y coagular toda la corteza ovárica con monopolar", False, "El drenaje aislado tiene altísima recurrencia y la electrocoagulación difusa destruye folículos primarios."),
                        ("Evaluar hormona antimülleriana (AMH), discutir criopreservación de ovocitos si aplica y realizar cistectomía cuidadosa evitando daño térmico al hilio", True, "Correcto: equilibra menor recurrencia dolorosa con preservación máxima de la reserva ovárica."),
                        ("Administrar agonista GnRH por dos años después de la cirugía antes de intentar embarazo incluso con baja reserva", False, "Demoraría innecesariamente el embarazo y no mejora fertilidad espontánea."),
                    ],
                ),
                preg(
                    8,
                    "Tras concluir una escisión laparoscópica conservadora de endometriosis pélvica en una mujer de 25 años que NO desea embarazarse en los próximos tres años, ¿qué indicación reduce con mayor solidez el riesgo de recurrencia?",
                    [
                        ("Suspender toda medicación y esperar a que reaparezca dolor severo", False, "Sin supresión hormonal, la recurrencia de dolor y endometriomas supera 40–50 % en pocos años."),
                        ("Mantener supresión hormonal posoperatoria continua (ACO, progestágeno oral o DIU-LNG)", True, "Exacto: las guías ESHRE respaldan terapia hormonal adyuvante prolongada para frenar reactivación de implantes."),
                        ("Indicar ciclos repetidos mensuales de antibióticos de amplio espectro", False, "La endometriosis no es una infección bacteriana."),
                        ("Repetición obligatoria de laparoscopía exploradora cada seis meses", False, "Aumentaría adherencias y pérdida de reserva ovárica sin beneficio clínico."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Endometrioma sintomático y preservación de reserva ovárica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 27 años nuligesta con dismenorrea progresiva de cuatro años, dispareunia profunda y disquecia menstrual. No busca embarazo durante al menos tres años. El ultrasonido transvaginal experto reporta endometrioma izquierdo de 4 cm en vidrio esmerilado, ausencia de deslizamiento posterior y riñones normales. ¿Cuál es el manejo inicial según ESHRE 2022?",
                        "opciones": [
                            {"t": "Ooforectomía izquierda inmediata por vía abierta para descartar cáncer", "ok": False, "ir": "n1", "fb": "Excesivamente agresivo para un endometrioma típico sin datos malignos en una paciente joven."},
                            {"t": "Iniciar tratamiento médico empírico de primera línea (AINEs + progestágeno o anticonceptivo continuo) sin exigir laparoscopía previa", "ok": True, "ir": "n2", "fb": "Alineado con ESHRE 2022: priorizas alivio sintomático, evitas cirugía prematura y conservas reserva ovárica."},
                            {"t": "Indicar observación sin fármacos hasta que el CA-125 supere 200 U/mL", "ok": False, "ir": "n1", "fb": "El CA-125 no guía decisiones terapéuticas en endometriosis benigna y demoras alivio necesario."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras ocho meses de tratamiento hormonal bien adherido y ajuste a segunda línea, el dolor profundo persiste incapacitante y el endometrioma creció a 6 cm. Decides programar laparoscopía de escisión. ¿Qué paso preoperatorio no debes omitir?",
                        "opciones": [
                            {"t": "Omitir estudio de reserva ovárica porque solo se operará un anexo", "ok": False, "ir": "n2", "fb": "Incluso la cistectomía unilateral puede disminuir la AMH; la consejería reproductiva previa es esencial."},
                            {"t": "Determinar hormona antimülleriana (AMH), mapear profundidad pélvica con resonancia si es multifocal y aconsejar sobre preservación de fertilidad", "ok": True, "ir": "n3", "fb": "Abordaje R2 ejemplar: previenes cirugías incompletas no planeadas y proteges el proyecto reproductivo."},
                            {"t": "Prescribir antibióticos IV por dos semanas antes de la cirugía programada", "ok": False, "ir": "n2", "fb": "La endometriosis no requiere antibioticoterapia prolongada previa a laparoscopía."},
                        ],
                    },
                    "n3": {
                        "texto": "Realizas cistectomía laparoscópica preservando hilio ovárico y confirmas patología benigna con puntaje EFI de 8/10. Como la paciente sigue sin desear embarazo inmediato, ¿cuál es el plan posoperatorio óptimo?",
                        "opciones": [
                            {"t": "Dejarla sin tratamiento hormonal indicando solo analgésicos si regresa el dolor", "ok": False, "ir": "n3", "fb": "Aumenta sustancialmente el riesgo de recurrencia del endometrioma y dismenorrea."},
                            {"t": "Mantener supresión hormonal posoperatoria continua (por ejemplo dienogest, ACO continuo o DIU-LNG) y seguimiento clínico anual", "ok": True, "ir": "fin", "fb": "Cierre perfecto: minimizas recurrencia, evitas reoperaciones futuras y proteges la función ovárica hasta que decida buscar embarazo."},
                            {"t": "Indicar histerectomía total preventiva en tres meses aunque cedió el dolor", "ok": False, "ir": "n3", "fb": "Completamente injustificado en mujer joven sin paridad satisfecha ni adenomiosis refractaria."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje de endometriosis y adenomiosis: diagnóstico no invasivo (ESHRE 2022), criterios MUSA/IDEA, clasificación rASRM y EFI, manejo hormonal escalonado y prevención de recurrencias.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESHRE Guideline on Endometriosis (Full Update)", "anio": 2022, "url": "https://www.eshre.eu/Guidelines-and-Legal/Guidelines/Endometriosis-guideline"},
                {"nombre": "NICE NG73 — Endometriosis: Diagnosis and Management", "anio": 2024, "url": "https://www.nice.org.uk/guidance/ng73"},
                {"nombre": "ISUOG Clinical Resources — Gynecologic Ultrasound Consensus (IDEA / MUSA)", "anio": 2024, "url": "https://www.isuog.org/clinical-resources/isuog-guidelines.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b3-patologia-anexial-abdomen-agudo",
            "numero": 4,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Patología anexial benigna y abdomen agudo ginecológico",
            "subtitulo": "Quistes funcionales, teratoma maduro, endometrioma y estratificación O-RADS, diagnóstico y detorsión conservadora en torsión anexial (ACOG CO 783) y manejo médico-quirúrgico del absceso tubo-ovárico (CDC 2021)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Espectro de masas anexiales benignas con riesgo O-RADS, manejo de quiste hemorrágico roto, detorsión laparoscópica conservadora y esquema escalonado de absceso tubo-ovárico",
            "preguntaInicial": "Ingresa a urgencias una joven de 19 años con dolor súbito e intenso en fosa ilíaca derecha acompañado de náuseas y vómito de cuatro horas de evolución; prueba de embarazo negativa y ultrasonido que revela ovario derecho aumentado de volumen (6 cm) con folículos periféricos, pero presencia de flujo arterial en el Doppler color: ¿puedes descartar torsión anexial o qué dicta ACOG CO 783 sobre la laparoscopía y la conservación ovárica?",
            "resumen": {
                "intro": "La patología anexial abarca desde quistes funcionales inocuos hasta emergencias quirúrgicas amenazantes para la fertilidad y la vida como la torsión anexial, el hemoperitoneo por quiste hemorrágico roto y el absceso tubo-ovárico séptico. En Ginecología y Obstetricia R2, el reto diagnóstico consiste en evitar dos errores opuestos: operar innecesariamente quistes simples O-RADS 2 que desaparecerían solos o retrasar la laparoscopía ante una torsión ovárica guiándose falsamente por un Doppler conservado.",
                "secciones": [
                    {
                        "titulo": "Espectro de masas anexiales benignas frecuentes",
                        "rotulos": [
                            "Quistes funcionales foliculares y cuerpo lúteo",
                            "Teratoma quístico maduro (quiste dermoide)",
                            "Endometrioma y cistoadenomas epiteliales",
                            "Fibroma, tecoma y quistes paratubáricos",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b3-svg-anexial-torsion-ato",
                            "Panorama clínico de masas benignas, estratificación O-RADS, detorsión anexial conservadora y escalonamiento en absceso tubo-ovárico.",
                        ),
                        "puntos": [
                            "Los quistes foliculares y del cuerpo lúteo son las masas anexiales más frecuentes en edad reproductiva, habitualmente menores a 5–6 cm, unilaterales y transitorios. La mayoría remite espontáneamente en 6 a 12 semanas sin requerir cirugía ni anticonceptivos combinados para acelerar su resolución, aunque los anticonceptivos hormonales sí previenen la formación futura de nuevos quistes funcionales al suprimir la ovulación.",
                            "El teratoma quístico maduro o dermoide es la neoplasia benigna de células germinales más común en mujeres jóvenes y presenta elementos de las tres capas embrionarias (grasa, cabello, sebo y calcificaciones con sombra acústica). Conlleva un riesgo aproximado de torsión del 10–15 %, degeneración maligna rara (<1–2 %, más frecuente en mujeres mayores) y peritonitis química granulomatosa intensa si se rompe durante la manipulación quirúrgica.",
                            "El endometrioma contiene sangre degradada homogénea («vidrio esmerilado») y suele asociarse con dismenorrea progresiva y adherencias pélvicas densas. Los cistoadenomas serosos suelen ser uniloculares grandes de líquido claro, mientras los mucinosos tienden a ser multiloculares voluminosos con tabiques finos; ante sospecha de malignidad limítrofe o invasiva se evita punción, descompresión ciega o derrame peritoneal que altere la estadificación.",
                            "Los fibromas ováricos son tumores sólidos benignos derivados del estroma sexual que ocasionalmente se acompañan de ascitis y derrame pleural derecho conformando el síndrome de Meigs, el cual resuelve por completo tras extirpar la lesión. Los quistes paratubáricos o paraováricos nacen separados del ovario dentro del ligamento ancho, rara vez malignizan y ocasionalmente se tuercen por contar con un pedículo largo y móvil.",
                        ],
                    },
                    {
                        "titulo": "Estratificación de riesgo O-RADS y marcadores tumorales",
                        "rotulos": [
                            "Categorías ACR O-RADS 1 a 5",
                            "Conducta por tamaño en quiste simple",
                            "Marcadores en premenopáusica vs posmenopáusica",
                            "Criterios de referencia a ginecooncología",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Rastreo ultrasonográfico dirigido con escala de grises y Doppler color para categorizar riesgo O-RADS y descartar líquido libre.",
                        ),
                        "puntos": [
                            "El sistema ACR O-RADS 2022 estandariza el riesgo ultrasonográfico de malignidad anexial: O-RADS 1 corresponde a ovario fisiológico normal; O-RADS 2 implica lesión casi seguramente benigna (<1 % riesgo); O-RADS 3 riesgo bajo (1–<10 %); O-RADS 4 riesgo intermedio (10–<50 %); y O-RADS 5 riesgo alto (50 % o más, por ejemplo sólido vascular irregular o ascitis con nódulos).",
                            "En quistes simples anecoicos uniloculares O-RADS 2, las pacientes premenopáusicas con lesiones <=3 cm no requieren seguimiento, de 3 a 5 cm tampoco suelen precisarlo si son típicos, de 5 a 10 cm ameritan control en 8–12 semanas y mayores de 10 cm requieren evaluación quirúrgica. En posmenopáusicas, todo quiste simple mayor a 3 cm merece vigilancia periódica según tamaño y perfil.",
                            "Toda mujer en edad fértil con masa anexial o dolor requiere prueba de embarazo inmediata para excluir embarazo ectópico. En menores de 40 años con masa compleja, sólida o de crecimiento rápido, además de CA-125 se solicitan marcadores de células germinales (AFP, beta-hCG y deshidrogenasa láctica). En posmenopáusicas, el CA-125 elevado unido a masa sospechosa respalda referencia oncológica inmediata.",
                            "Según ACOG Practice Bulletin 174, deben referirse a ginecología oncológica las pacientes con masa anexial y ascitis, evidencia de metástasis, puntuación O-RADS 4–5 o CA-125 significativamente elevado (>35 U/mL en posmenopausia o muy alto en premenopausia con hallazgos sospechosos), pues la estadificación quirúrgica inicial por especialista mejora la supervivencia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 28 años asintomática acude con ultrasonido de rutina que muestra un quiste simple anecoico de 4.2 cm, pared fina y sin tabiques ni vascularidad interna (O-RADS 2). ¿Cuál es la conducta basada en evidencia?",
                            "respuesta": "Tranquilizar y adoptar conducta expectante conservadora sin solicitar CA-125 ni programar cirugía. Los quistes simples típicos menores a 5 cm en premenopáusicas tienen riesgo maligno prácticamente nulo y casi siempre involucionan espontáneamente.",
                        },
                    },
                    {
                        "titulo": "Quiste hemorrágico roto y diagnóstico diferencial agudo",
                        "rotulos": [
                            "Imagen reticular en encaje de quiste hemorrágico",
                            "Criterios de manejo expectante vs quirúrgico",
                            "Diagnóstico diferencial gineco-digestivo-urológico",
                            "Analgesia segura en edad fértil y lactancia",
                        ],
                        "puntos": [
                            "La ruptura o sangrado interno de un quiste del cuerpo lúteo produce dolor pélvico agudo tras ejercicio o coito. En ultrasonido suele mostrar una red fina de fibrina en encaje (aspecto reticular) con reforzamiento posterior y ausencia de flujo vascular interno, ocasionalmente acompañada de líquido libre ecogénico en el fondo de saco de Douglas.",
                            "La paciente hemodinámicamente estable, con dolor controlable, hemoglobina seriada estable y prueba de embarazo negativa puede manejarse de forma conservadora con vigilancia hospitalaria breve, analgesia y control clínico. En cambio, taquicardia progresiva, hipotensión, caída significativa de hemoglobina o hemoperitoneo moderado a masivo obligan a laparoscopía de urgencia para hemostasia preservando el ovario.",
                            "El diagnóstico diferencial indispensable del dolor pélvico agudo en mujeres incluye embarazo ectópico roto (siempre descartarlo primero con beta-hCG), apendicitis aguda, absceso tubo-ovárico, torsión anexial, nefrolitiasis obstructiva, diverticulitis y perforación visceral. Integrar signos vitales, leucocitosis, proteína C reactiva, análisis urinario y exploración bimanual evita diagnósticos erróneos costosos.",
                            "El control analgésico agudo debe respetar la seguridad reproductiva: si existe sospecha o confirmación de embarazo, evita AINEs a partir de las 20 semanas por riesgo de oligohidramnios fetal y proscríbelos después de las 30 semanas por cierre prematuro del conducto arterioso. En mujeres lactando evita tramadol (Grupo II controlado en México; alerta FDA 2017 por depresión respiratoria en lactantes).",
                        ],
                    },
                    {
                        "titulo": "Torsión anexial: urgencia diagnóstica y detorsión conservadora",
                        "rotulos": [
                            "Fisiopatología y presentación clínica clásica",
                            "Limitación crucial del Doppler color",
                            "Detorsión laparoscópica conservadora (ACOG CO 783)",
                            "Cuándo realizar quistectomía u ooforectomía",
                        ],
                        "puntos": [
                            "La torsión anexial ocurre cuando el ovario, la trompa o ambos giran sobre su pedículo vascular comprometiendo primero el drenaje venoso y linfático (edema masivo e infarto hemorrágico) y finalmente la perfusión arterial. Es la quinta emergencia ginecológica más común y se presenta con dolor súbito unilateral severo, a menudo intermitente por torsión-detorsión, acompañado de náuseas y vómito en más del 70 % de los casos.",
                            "El hallazgo ecográfico más frecuente es un ovario aumentado de tamaño (>4–5 cm) con estroma edematoso central, folículos desplazados a la periferia y ocasional signo del remolino en el pedículo. Sin embargo, el concepto más evaluado de ACOG CO 783 es categórico: la presencia de flujo arterial Doppler normal NO descarta torsión anexial, debido a la doble irrigación ovárica y a torsiones intermitentes o parciales.",
                            "La torsión anexial es un diagnóstico quirúrgico y la sospecha clínica firme indica laparoscopía urgente. Se debe realizar detorsión conservadora (desenrollar cuidadosamente el anexo con pinzas atraumáticas) y preservar el ovario independientemente de su aspecto azulado, violáceo o congestivo: múltiples series confirman recuperación funcional folicular superior al 90 % tras detorsión oportuna.",
                            "La ooforectomía se reserva exclusivamente para pacientes posmenopáusicas, sospecha franca de malignidad o tejido completamente fragmentable y necrótico sin recuperación viable. Si existe un quiste benigno responsable (como teratoma) y el ovario no está excesivamente friable, puede realizarse quistectomía cuidadosa; ante edema extremo conviene solo destorcer y diferir resección tras 6–8 semanas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparoscopía por sospecha de torsión en una joven de 20 años confirmas tres vueltas en el anexo derecho; el ovario luce oscuro y aumentado de volumen. ¿Cuál es la conducta correcta?",
                            "respuesta": "Destorcer cuidadosamente el anexo y conservar el ovario (aunque parezca oscuro o cianótico), pues el color macroscópico no predice necrosis irreversible y la mayoría recupera función ovárica y foliculogénesis.",
                        },
                    },
                    {
                        "titulo": "Absceso tubo-ovárico (ATO) y sepsis pélvica: esquemas CDC 2021",
                        "rotulos": [
                            "Criterios mínimos y de hospitalización CDC",
                            "Esquemas antibióticos parenterales recomendados",
                            "Cautela renal obligatoria con gentamicina",
                            "Respuesta endotelial y escalonamiento en sepsis",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Reconocimiento temprano de disfunción endotelial, hipoperfusión y sepsis pélvica para iniciar reanimación y antibióticos inmediatos en ATO.",
                        ),
                        "puntos": [
                            "La enfermedad pélvica inflamatoria (EPI) abarca endometritis, salpingitis, peritonitis y absceso tubo-ovárico (ATO), usualmente polimicrobiana con Neisseria gonorrhoeae, Chlamydia trachomatis y anaerobios vaginales. Los criterios mínimos CDC 2021 son dolor pélvico o abdominal bajo más sensibilidad cervical, uterina o anexial. La presencia de ATO, fiebre alta, embarazo, vómito incoercible o sospecha quirúrgica obliga a hospitalización inmediata.",
                            "Los esquemas parenterales CDC 2021 de elección son: régimen A con ceftriaxona 1 g IV cada 24 h + doxiciclina 100 mg IV/VO cada 12 h + metronidazol 500 mg IV/VO cada 12 h (el metronidazol cubre anaerobios de forma sistemática desde 2021); régimen B con cefotetán o cefoxitina IV + doxiciclina; o régimen C con ampicilina-sulbactam 3 g IV cada 6 h + doxiciclina. Evita doxiciclina durante el embarazo.",
                            "El esquema alternativo clásico con clindamicina (900 mg IV cada 8 h) más gentamicina mantiene eficacia histórica, pero exige cautela renal rigurosa: evita gentamicina si la tasa de filtrado glomerular es menor a 30 mL/min/1.73 m² salvo indicación vital sin alternativa viable, y si se emplea con menor daño renal ajusta intervalo y vigila creatinina y niveles séricos por riesgo de nefrotoxicidad y ototoxicidad.",
                            "Si la paciente cursa con hipotensión, taquipnea, alteración mental o lactato elevado, activa el protocolo de sepsis con hemocultivos, cristaloides balanceados guiados por respuesta hemodinámica, seguimiento de proteína C reactiva y leucocitos, vasopresor temprano (norepinefrina) ante choque y control urgente del foco infeccioso. La demora antibiótica y de drenaje incrementa bruscamente la mortalidad y el daño tubárico irreversible.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa una paciente con absceso tubo-ovárico de 6 cm, fiebre de 39 °C, leucocitosis y tasa de filtrado glomerular de 22 mL/min/1.73 m² por nefropatía crónica. Un interno propone clindamicina más gentamicina porque fue el esquema que leyó en un manual antiguo. ¿Qué indicación das?",
                            "respuesta": "Suspender la idea de gentamicina por riesgo elevado de nefrotoxicidad y ototoxicidad con TFG menor a 30 mL/min/1.73 m². Indicar el régimen A de CDC 2021 (ceftriaxona 1 g IV c/24 h + doxiciclina 100 mg IV/VO c/12 h + metronidazol 500 mg IV/VO c/12 h), vigilando evolución clínica y función renal cada 24 horas.",
                        },
                    },
                    {
                        "titulo": "Drenaje guiado frente a cirugía de urgencia en absceso tubo-ovárico",
                        "rotulos": [
                            "Factores que predicen falla antibiótica",
                            "Drenaje percutáneo o transvaginal guiado",
                            "Manejo del absceso tubo-ovárico roto",
                            "Parejas sexuales y secuelas reproductivas",
                        ],
                        "puntos": [
                            "Alrededor del 70 % de los abscesos tubo-ováricos no rotos responden únicamente a antibioticoterapia intravenosa adecuada, especialmente cuando miden menos de 6–7 cm y la paciente es joven sin sepsis grave. El diámetro mayor o igual a 8 cm, mayor edad, comorbilidades metabólicas, fiebre persistente y leucocitosis creciente tras 48–72 horas predicen fracaso del tratamiento médico aislado.",
                            "Cuando no hay mejoría clínica en 48–72 horas pero la paciente continúa estable sin signos de ruptura, el drenaje guiado por ultrasonido o tomografía (vía transvaginal, transabdominal o transglútea) combinado con antibióticos alcanza tasas de éxito superiores al 85–90 % preservando fertilidad y evitando adherencias y morbilidad de una laparotomía extensa.",
                            "La sospecha de absceso tubo-ovárico roto (peritonitis generalizada, choque séptico refractario, abdomen en tabla o líquido purulento libre masivo) constituye una emergencia quirúrgica absoluta. Requiere exploración inmediata por laparoscopía o laparotomía según estabilidad hemodinámica y experiencia disponible, aspiración y cultivo de pus, lavado peritoneal exhaustivo, desbridamiento conservador y rara vez anexectomía o histerectomía en sepsis incontrolable o posmenopausia.",
                            "El tratamiento se completa pasando a esquema oral por un total de 14 días tras 24–48 horas afebril con mejoría clínica y tolerancia oral. Antes del alta revisa que haya quedado resuelta la causa desencadenante, incluyendo retiro cuidadoso de un dispositivo intrauterino únicamente si no existe mejoría clínica a las 48–72 horas. Todo episodio infeccioso asociado a ITS exige tamizaje de VIH y sífilis, tratamiento empírico de parejas sexuales de los últimos 60 días, abstinencia hasta completar terapia y consejería sobre secuelas como embarazo ectópico, dolor pélvico crónico e infertilidad por factor tubárico.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Conducta urgente ante abdomen agudo ginecológico (prueba de embarazo negativa)",
                    "columnas": ["Entidad", "Dato clave / imagen", "Trampa clínica frecuente", "Manejo prioritario"],
                    "filas": [
                        ["Torsión anexial", "Dolor súbito + vómito; ovario >4–5 cm", "Confiar en Doppler normal para descartarla", "Laparoscopía y detorsión conservadora"],
                        ["Quiste hemorrágico", "Red fibrina reticular + líquido Douglas", "Operar estables o ignorar taquicardia", "Expectante si estable; lap si hemoperitoneo"],
                        ["ATO no roto <8 cm", "Masa compleja anexial + fiebre/EPI", "Usar gentamicina si TFG <30 sin cautela", "CDC 2021: ceftriaxona + doxi + metro IV"],
                        ["ATO ≥8 cm / falla 72 h", "Persiste fiebre o masa sin descenso", "Prolongar solo antibióticos sin drenar", "Drenaje guiado US/TC + antibióticos"],
                        ["ATO roto / sepsis", "Peritonitis difusa, lactato alto, choque", "Retrasar control quirúrgico del foco", "Reanimación + cirugía urgente + cultivo"],
                    ],
                },
                "banderas_rojas": [
                    "Descartar torsión anexial únicamente porque el ultrasonido Doppler color reporta flujo arterial preservado.",
                    "Realizar ooforectomía de rutina en una mujer joven con torsión ovárica solo porque el ovario luce azulado u oscuro antes de destorcerlo.",
                    "Administrar gentamicina en un absceso tubo-ovárico con tasa de filtrado glomerular menor a 30 mL/min/1.73 m² cuando existen esquemas seguros sin aminoglucósido.",
                    "Omitir prueba de embarazo en toda mujer en edad fértil con dolor pélvico agudo o masa anexial (riesgo de pasar por alto embarazo ectópico roto).",
                    "Retrasar el control quirúrgico urgente ante un absceso tubo-ovárico roto con peritonitis o choque séptico.",
                ],
                "perlas": [
                    "Ante sospecha clínica firme de torsión anexial, la presencia de flujo Doppler normal jamás excluye la emergencia ni sustituye la laparoscopía.",
                    "Destorcer primero y conservar el ovario salva la reserva folicular en más del 90 % de los casos, incluso si macroscópicamente luce congestivo y violáceo.",
                    "Los quistes simples anecoicos O-RADS 2 menores a 5 cm en premenopáusicas tienen riesgo maligno <1 % y no requieren cirugía ni marcador CA-125.",
                    "Los esquemas CDC 2021 para EPI y ATO incorporan sistemáticamente metronidazol para cubrir anaerobios; prefiere ceftriaxona + doxiciclina + metronidazol.",
                    "Evita gentamicina si la TFG es menor a 30 mL/min/1.73 m² salvo indicación vital sin alternativa; si se usa con menor daño renal, vigila creatinina.",
                    "El drenaje guiado por ultrasonido o tomografía resuelve la mayoría de los abscesos tubo-ováricos refractarios a las 48–72 h sin sacrificar el anexo.",
                ],
            },
            "guion": {
                "entrada": "En el cuarto tema de Ginecología y Obstetricia R2 revisamos patología anexial benigna y abdomen agudo ginecológico. Aprenderemos a observar lo benigno sin sobreoperar y a intervenir en minutos ante torsión anexial o absceso tubo-ovárico.",
                "puentes": [
                    "Comencemos diferenciando quistes funcionales, teratoma maduro, endometrioma y fibroma con síndrome de Meigs.",
                    "Apliquemos el sistema ACR O-RADS y el uso racional de marcadores tumorales para saber exactamente cuándo vigilar y cuándo referir.",
                    "Pasemos al quiste hemorrágico roto y cómo distinguir cuadros estables del hemoperitoneo que exige quirófano.",
                    "Entremos a la gran trampa de guardia: torsión anexial, por qué el Doppler normal engaña y la regla de detorsión conservadora.",
                    "Revisemos la fisiopatología séptica del absceso tubo-ovárico, los esquemas CDC 2021 y la cautela renal con gentamicina.",
                    "Cerremos identificando cuándo drenar por imagen, cuándo operar un absceso roto y cómo prevenir secuelas tubáricas.",
                ],
                "cierre": "Prueba de embarazo siempre primero, Doppler con criterio clínico, detorsión conservadora antes de pensar en quitar un ovario y antibióticos con control oportuno del foco ante cualquier absceso tubo-ovárico.",
            },
            "tarjetas": [
                card("¿Qué significa la categoría ACR O-RADS 2 en un quiste ovárico simple unilocular de 4 cm en mujer premenopáusica?", "Lesión casi seguramente benigna (<1 % riesgo de malignidad); requiere conducta conservadora sin cirugía ni CA-125."),
                card("¿Qué combinación clásica de hallazgos define al síndrome de Meigs asociado a un fibroma ovárico?", "Tumor ovárico sólido benigno (fibroma o tecoma) acompañado de ascitis y derrame pleural (generalmente derecho) que resuelven al extirpar la masa."),
                card("¿Por qué un flujo arterial normal en Doppler color no descarta una torsión anexial?", "Porque el ovario posee doble irrigación vascular (arteria ovárica y rama uteroovárica) y la torsión puede ser intermitente o comprometer primero solo el retorno venoso."),
                card("Según ACOG CO 783, ¿cuál es el tratamiento laparoscópico de elección en una adolescente con torsión anexial aunque el ovario parezca oscuro?", "Detorsión cuidadosa conservadora con preservación del ovario, ya que el aspecto congestivo no indica necrosis irreversible y >90 % recupera función."),
                card("¿Qué riesgo intraoperatorio específico implica la ruptura accidental de un teratoma quístico maduro (dermoide)?", "Derrame de contenido sebáceo y queratina capaz de desencadenar peritonitis química granulomatosa grave; debe extraerse siempre en bolsa contenida y lavar abundantemente."),
                card("¿Cuál es el esquema parenteral A recomendado por los CDC 2021 para enfermedad pélvica inflamatoria severa y absceso tubo-ovárico?", "Ceftriaxona 1 g IV cada 24 horas más doxiciclina 100 mg IV/VO cada 12 horas más metronidazol 500 mg IV/VO cada 12 horas."),
                card("¿Qué cautela renal debe aplicarse si se considera gentamicina como alternativa en el tratamiento de un absceso tubo-ovárico?", "Evitar gentamicina cuando la tasa de filtrado glomerular es menor a 30 mL/min/1.73 m² salvo indicación vital; si se usa con función reducida, ajustar dosis/intervalo y vigilar creatinina."),
                card("¿Qué diámetro aproximado de un absceso tubo-ovárico y qué plazo sin mejoría clínica orientan a drenaje guiado?", "Diámetro igual o mayor a 8 cm o persistencia de fiebre/leucocitosis tras 48–72 horas de antibioticoterapia intravenosa adecuada."),
                card("¿Qué estudio básico de laboratorio jamás debe omitirse al ingresar una mujer en edad reproductiva por dolor anexial agudo?", "Prueba de embarazo (beta-hCG) inmediata para descartar embarazo ectópico roto u otra complicación gestacional."),
                card("En una mujer joven con masa anexial compleja o sólida sospechosa de neoplasia, ¿qué marcadores germinales complementan al CA-125?", "Alfafetoproteína (AFP), subunidad beta de gonadotropina coriónica humana (beta-hCG) y deshidrogenasa láctica (LDH)."),
                card("¿Qué apariencia ecográfica es característica de un quiste hemorrágico del cuerpo lúteo reciente?", "Lesión intraovárica con red fina de fibrina en encaje (patrón reticular), reforzamiento acústico posterior y ausencia de vascularidad interna en Doppler color."),
                card("En el seguimiento de EPI o absceso tubo-ovárico, ¿a qué parejas sexuales debe ofrecerse evaluación y tratamiento empírico?", "A todas las parejas sexuales con contacto en los 60 días previos al inicio de síntomas (además de recomendar abstinencia hasta completar el esquema)."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una adolescente de 17 años acude por dolor pélvico súbito derecho de tres horas acompañado de náuseas y vómito. Prueba de embarazo negativa. El ultrasonido muestra ovario derecho de 6.5 cm con folículos periféricos pero flujo arterial presente en Doppler. ¿Cuál es la conducta correcta?",
                    [
                        ("Dar de alta con analgésicos porque el Doppler normal excluye torsión ovárica", False, "Error crítico: la doble irrigación y la torsión intermitente mantienen flujo arterial en muchos casos confirmados."),
                        ("Indicar laparoscopía diagnóstica urgente con intención de detorsión conservadora", True, "Exacto: ante alta sospecha clínica (ACOG CO 783), la torsión es un diagnóstico quirúrgico y la preservación ovárica es prioritaria."),
                        ("Realizar ooforectomía derecha inmediata por el simple tamaño de 6.5 cm", False, "El ovario aumentado refleja edema venoso reversible, no indicación automática de resección."),
                        ("Iniciar antibioticoterapia de 14 días para absceso tubo-ovárico antes de reevaluar", False, "El cuadro súbito con vómito y ausencia de fiebre sugiere torsión, no proceso infeccioso crónico."),
                    ],
                ),
                preg(
                    2,
                    "En una mujer de 29 años asintomática se halla accidentalmente un quiste ovárico simple anecoico de 3.8 cm, de pared lisa y sin tabiques ni flujo interno (O-RADS 2). ¿Cuál es el manejo recomendado?",
                    [
                        ("Laparoscopía programada en dos semanas con ooforectomía unilateral", False, "Cirugía completamente innecesaria en un quiste simple casi seguramente benigno (<1 %)."),
                        ("Solicitar CA-125, AFP, beta-hCG, LDH y tomografía con contraste inmediato", False, "Genera ansiedad y sobreestudio injustificados en una lesión funcional típica O-RADS 2."),
                        ("Tranquilizar y adoptar manejo conservador expectante sin necesidad de cirugía ni marcadores", True, "Correcto: los quistes simples típicos menores a 5 cm en edad reproductiva raramente son malignos y suelen resolverse solos."),
                        ("Puncionar el quiste a través de la pared abdominal en el consultorio", False, "No aporta beneficio terapéutico y añade riesgo de infección y sangrado."),
                    ],
                ),
                preg(
                    3,
                    "Ingresa una mujer de 34 años con fiebre de 39 °C, dolor intenso hipogástrico, sensibilidad cervical marcada y absceso tubo-ovárico derecho de 5.5 cm sin peritonitis difusa. Tasa de filtrado glomerular estimada en 24 mL/min/1.73 m² por enfermedad renal crónica previa. ¿Qué esquema antimicrobiano intravenoso es más seguro?",
                    [
                        ("Clindamicina más gentamicina a dosis plena cada 8 horas por siete días", False, "Contraindicado: debe evitarse gentamicina con TFG menor a 30 mL/min/1.73 m² cuando existen alternativas eficaces sin nefrotoxicidad."),
                        ("Ceftriaxona 1 g IV c/24 h + doxiciclina 100 mg IV/VO c/12 h + metronidazol 500 mg IV/VO c/12 h", True, "Exacto: corresponde al régimen A recomendado por CDC 2021, cubre gonococo, clamidia y anaerobios y evita aminoglucósidos en falla renal grave."),
                        ("Amoxicilina simple oral ambulatoria durante cinco días", False, "Inaceptable en ATO hospitalario por cobertura incompleta de anaerobios y riesgo de sepsis."),
                        ("Azitromicina dosis única oral sin vigilancia intrahospitalaria", False, "Insuficiente para un absceso tubo-ovárico agudo que exige ingreso y terapia parenteral."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál es la complicación peritoneal específica si un teratoma quístico maduro (quiste dermoide) se rompe inadvertidamente durante su extracción laparoscópica y no se realiza lavado adecuado?",
                    [
                        ("Peritonitis química granulomatosa intensa por derrame de sebo y queratina", True, "Correcto: por ello siempre debe manipularse con cuidado y extraerse dentro de bolsa estanca impermeable."),
                        ("Embolia amniótica aguda fulminante", False, "Corresponde exclusivamente al embarazo y trabajo de parto, no a un teratoma."),
                        ("Hipertiroidismo inmediato en todos los casos", False, "Solo el raro struma ovarii contiene tejido tiroideo funcionante."),
                        ("Coagulación intravascular inevitable por ácido hialurónico", False, "No es el mecanismo fisiopatológico de la ruptura dermoide."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 26 años con prueba de embarazo negativa acude por dolor pélvico agudo poscoito. El ultrasonido evidencia quiste ovárico de 4 cm con red fina en encaje sin flujo interno y escaso líquido libre en Douglas. Presión arterial 116/72 mmHg, pulso 76 lpm y hemoglobina 12.6 g/dL. ¿Cuál es la conducta inicial?",
                    [
                        ("Laparotomía exploradora inmediata con transfusión de dos concentrados eritrocitarios", False, "Exceso terapéutico en una paciente completamente estable con hemoglobina normal."),
                        ("Observación clínica breve, analgesia segura y vigilancia de signos vitales y hemoglobina", True, "Exacto: el quiste hemorrágico roto en paciente hemodinámicamente estable suele autolimitarse con manejo conservador."),
                        ("Iniciar esquema intravenoso completo para absceso tubo-ovárico por dos semanas", False, "No hay fiebre, sensibilidad cervical ni signos de infección descritos."),
                        ("Prescribir anticoagulación plena con enoxaparina terapéutica", False, "Agravaría el sangrado intraperitoneal."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente hospitalizada con absceso tubo-ovárico izquierdo de 9 cm completa 72 horas de ceftriaxona, doxiciclina y metronidazol intravenosos, pero continúa con fiebre de 38.8 °C y leucocitosis en ascenso, sin signos de peritonitis generalizada ni choque. ¿Cuál es el siguiente paso óptimo?",
                    [
                        ("Suspender antibióticos por considerar origen viral autolimitado", False, "Pondría en peligro la vida de la paciente por sepsis no controlada."),
                        ("Egresar con antibiótico oral por una semana adicional", False, "La falla clínica a 72 h con masa grande contraindica el egreso."),
                        ("Realizar drenaje guiado por ultrasonido o tomografía manteniendo antibioticoterapia intravenosa", True, "Correcto: el drenaje percutáneo o transvaginal logra altas tasas de curación en ATO ≥8 cm refractario evitando morbilidad de laparotomía."),
                        ("Añadir gentamicina al doble de dosis ignorando evolución", False, "No sustituye el drenaje de una colección purulenta grande refractaria."),
                    ],
                ),
                preg(
                    7,
                    "Durante una laparoscopía por torsión anexial en una mujer de 24 años con deseo genésico, observas dos vueltas y ovario de aspecto azulado-violáceo. Después de destorcerlo suavemente sigue oscuro tras cinco minutos. ¿Qué decisión es correcta según ACOG?",
                    [
                        ("Conservar el ovario porque la coloración macroscópica no confirma necrosis irreversible", True, "Exacto: múltiples estudios muestran excelente recuperación folicular y hormonal aun cuando el aspecto inicial no normaliza de inmediato."),
                        ("Resecar ambos ovarios y el útero para evitar recurrencias futuras", False, "Totalmente injustificado y catastrófico para una mujer joven."),
                        ("Realizar obligatoriamente ooforectomía unilateral en todos los ovarios azulados", False, "El color oscuro solo traduce congestión venosa; resecar sistemáticamente pierde reserva ovárica sana."),
                        ("Cauterizar toda la superficie cortical para secar el edema", False, "La electrocoagulación difusa destruye folículos primarios."),
                    ],
                ),
                preg(
                    8,
                    "En una mujer de 54 años posmenopáusica se detecta una masa anexial multilocular con componente sólido vascularizado irregular, ascitis moderada y CA-125 de 190 U/mL (O-RADS 5). ¿Cuál es la conducta apropiada según ACOG PB 174?",
                    [
                        ("Vigilar con ultrasonido anual sin estudios adicionales", False, "Riesgo altísimo de malignidad (≥50 %) que exige atención inmediata."),
                        ("Realizar aspiración guiada con aguja fina ambulatoria en consultorio", False, "Puede diseminar enfermedad y no ofrece diagnóstico definitivo ni estadificación."),
                        ("Referir prioritariamente a ginecología oncológica para estadificación quirúrgica apropiada", True, "Correcto: la atención quirúrgica inicial por especialista oncológico mejora significativamente el pronóstico."),
                        ("Iniciar anticonceptivos orales combinados durante tres meses", False, "Sin utilidad ni indicación en masa sospechosa posmenopáusica."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Absceso tubo-ovárico séptico con limitación renal y decisión de drenaje",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 31 años acude con fiebre de 39.2 °C, dolor hipogástrico intenso, leucocitos 19,500/mm³, proteína C reactiva de 180 mg/L y sensibilidad cervical y anexial bilateral. Prueba de embarazo negativa. El ultrasonido muestra masa anexial izquierda multilocular de 8.5 cm compatible con absceso tubo-ovárico. Su TFG estimada hoy es de 26 mL/min/1.73 m² por lesión renal aguda séptica. ¿Qué manejo inicial instauras?",
                        "opciones": [
                            {"t": "Alta con cefalexina oral y cita en una semana", "ok": False, "ir": "n1", "fb": "Riesgo vital inmediato: un ATO febril de 8.5 cm requiere hospitalización y cobertura parenteral amplia."},
                            {"t": "Hospitalización, reanimación con cristaloides balanceados, hemocultivos y ceftriaxona + doxiciclina + metronidazol IV evitando gentamicina", "ok": True, "ir": "n2", "fb": "Excelente manejo: cubres gonococo, clamidia y anaerobios (CDC 2021) protegiendo la función renal con TFG <30."},
                            {"t": "Clindamicina + gentamicina en bolo estándar sin ajustar función renal", "ok": False, "ir": "n1", "fb": "Debes evitar aminoglucósidos cuando TFG <30 mL/min/1.73 m² habiendo alternativas seguras igualmente efectivas."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 72 horas persiste fiebre de 38.6 °C y dolor localizado, aunque está hemodinámicamente estable sin abdomen en tabla ni choque. ¿Cuál es tu siguiente intervención?",
                        "opciones": [
                            {"t": "Mantener el mismo antibiótico sin cambios durante diez días más esperando absorción espontánea", "ok": False, "ir": "n2", "fb": "Un absceso ≥8 cm refractario a las 72 horas exige control del foco."},
                            {"t": "Coordinar drenaje guiado por ultrasonido o tomografía con cultivo del líquido, manteniendo antibióticos IV", "ok": True, "ir": "n3", "fb": "Decisión precisa: el drenaje guiado en paciente estable logra >85 % de éxito preservando útero y ovario."},
                            {"t": "Indicar histerectomía total abdominal con ooforectomía bilateral inmediata", "ok": False, "ir": "n2", "fb": "Innecesariamente mutilante en mujer joven estable candidata a drenaje conservador."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras drenar 140 mL de material purulento, la paciente queda afebril por 48 horas, normaliza leucocitos y tolera vía oral. ¿Cuál es el plan de egreso integral?",
                        "opciones": [
                            {"t": "Suspender antibióticos hoy mismo y no citar a parejas", "ok": False, "ir": "n3", "fb": "Recaída casi segura y reinfección por falta de tratamiento de pareja."},
                            {"t": "Completar 14 días de antibióticos vía oral, tamizar VIH/sífilis, tratar parejas de últimos 60 días y aconsejar riesgo futuro de ectópico e infertilidad", "ok": True, "ir": "fin", "fb": "Atención integral ejemplar: control de infección, prevención comunitaria y consejería reproductiva clara."},
                            {"t": "Colocar dispositivo intrauterino inmediatamente en el consultorio antes de terminar antibióticos", "ok": False, "ir": "n3", "fb": "Conviene esperar resolución clínica completa de la infección activa antes de insertar un DIU."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste patología anexial benigna y abdomen agudo ginecológico: O-RADS, detorsión conservadora (ACOG CO 783), esquemas CDC 2021 sin nefrotoxicidad innecesaria y drenaje oportuno de ATO.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Committee Opinion No. 783 — Adnexal Torsion in Adolescents", "anio": 2019, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2019/08/adnexal-torsion-in-adolescents"},
                {"nombre": "ACOG Practice Bulletin No. 174 — Evaluation and Management of Adnexal Masses", "anio": 2016, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2016/11/evaluation-and-management-of-adnexal-masses"},
                {"nombre": "CDC Sexually Transmitted Infections Treatment Guidelines — Pelvic Inflammatory Disease (PID)", "anio": 2021, "url": "https://www.cdc.gov/std/treatment-guidelines/pid.htm"},
                {"nombre": "ACR O-RADS Ultrasound Risk Stratification and Management System", "anio": 2022, "url": "https://www.acr.org/Clinical-Resources/Reporting-and-Data-Systems/O-Rads"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b3-cirugia-endoscopica-lap-histero",
            "numero": 5,
            "anio": "R2",
            "bloque": 3,
            "titulo": "Principios de cirugía endoscópica ginecológica (laparoscopía e histeroscopía)",
            "subtitulo": "Ergonomía y prevención neuropática, técnicas de entrada peritoneal y puertos seguros, fisiología del neumoperitoneo CO2, salpingectomía y quistectomía laparoscópica, histeroscopía diagnóstica (ACOG CO 800) y complicaciones críticas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ergonomía de monitores y litotomía neutra, acceso peritoneal (Veress/Hasson/Palmer), neumoperitoneo CO2, salpingectomía y quistectomía preservadora e histeroscopía con control hídrico",
            "preguntaInicial": "Vas a realizar tu primera laparoscopía ginecológica en una paciente con dos laparotomías medias previas por apendicitis complicada y cesárea: ¿por qué no debes ingresar a ciegas en la cicatriz umbilical, qué alternativa de entrada ofrece mayor seguridad (como el punto de Palmer) y qué precauciones gástricas y de presión aplicas?",
            "resumen": {
                "intro": "La cirugía endoscópica ginecológica permite menor dolor, menor infección de herida, recuperación rápida y mejor visualización anatómica magnificada que la laparotomía abierta. Sin embargo, el mayor porcentaje de complicaciones graves en laparoscopía ocurre durante la entrada inicial a la cavidad abdominal o por desconocer la física de la electrocirugía y de los medios de distensión histeroscópicos. Dominar ergonomía, seguridad del neumoperitoneo, técnicas básicas e histeroscopía diagnóstica sienta las bases técnicas seguras del residente de segundo año.",
                "secciones": [
                    {
                        "titulo": "Ergonomía quirúrgica, posicionamiento y prevención de neuropatías",
                        "rotulos": [
                            "Altura de mesa, monitores y triangulación",
                            "Litotomía dorsal baja y protección nerviosa",
                            "Trendelenburg seguro sin lesión braquial",
                            "Sonda vesical y manipulador uterino",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b3-svg-endoscopia-gyo",
                            "Resumen visual de ergonomía y entrada segura, neumoperitoneo CO2, laparoscopía básica y control de líquidos en histeroscopía.",
                        ),
                        "puntos": [
                            "Una ergonomía correcta previene fatiga cervical, dolor lumbar y temblor instrumental. Ajusta la mesa para que los codos flexionen cerca de 90 grados con hombros relajados y muñecas neutras; sitúa los monitores frente a cada operador, idealmente 15 a 20 grados debajo del horizonte visual. Los puertos accesorios deben triangular hacia la pelvis con ángulo de trabajo de 45 a 60 grados entre instrumentos y separación adecuada para evitar colisiones externas.",
                            "La litotomía dorsal baja con estribos acolchados tipo bota (Allan) permite acceso simultáneo a manipulador uterino y vagina. Mantén las caderas en flexión moderada evitando hiperflexión o abducción excesiva y elimina presión lateral sobre la cabeza del peroné para prevenir neuropatías del nervio peroneo común, femoral u obturador; revisa cada 2 horas en cirugías prolongadas.",
                            "Durante posición de Trendelenburg pronunciada evita utilizar topes rígidos en el cuello o acromion que compriman el plexo braquial. Prefiere colchonetas antideslizantes viscoelásticas de contacto amplio y asegura ambos brazos acolchados pegados al tronco con palmas neutras para proteger el nervio cubital y el acceso intravenoso.",
                            "Antes de colocar trócares confirma vaciamiento vesical mediante sonda Foley (reduce riesgo de perforación vesical y mejora exposición pélvica) e inserta el manipulador uterino bajo visión directa. Comunica siempre al equipo cuándo se inclina la mesa para reevaluar presiones ventilatorias y posición del tubo endotraqueal.",
                        ],
                    },
                    {
                        "titulo": "Asepsia, técnicas de entrada peritoneal y puertos seguros",
                        "rotulos": [
                            "Técnica cerrada con aguja de Veress",
                            "Entrada abierta de Hasson y trócar óptico",
                            "Punto de Palmer en adherencias previas",
                            "Trócares accesorios y vasos epigástricos",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Asepsia rigurosa, lavado quirúrgico y vestido estéril del equipo antes de iniciar entrada peritoneal o colocación de puertos.",
                        ),
                        "puntos": [
                            "Cerca de la mitad de las lesiones vasculares mayores y buena parte de las intestinales suceden durante la entrada inicial. La entrada cerrada umbilical con aguja de Veress elevando la pared abdominal anterior exige comprobar seguridad mediante doble clic, aspiración negativa de sangre o contenido entérico, prueba de gota colgante e indicador de presión intraabdominal inicial baja (menor a 10 mmHg).",
                            "La técnica abierta de Hasson incide aponeurosis y peritoneo bajo visión directa colocando un trócar romo fijado con suturas, reduciendo lesiones vasculares mayores aunque sin eliminar totalmente la lesión intestinal si hay adherencias firmes. La entrada óptica directa con cámara de 0 grados permite visualizar capa por capa la pared abdominal antes de ingresar a cavidad.",
                            "Ante antecedentes de laparotomías medias previas, peritonitis, malla umbilical o sospecha de adherencias densas, evita el ombligo a ciegas y utiliza el punto de Palmer en el cuadrante superior izquierdo (3 cm por debajo del reborde costal en la línea medioclavicular). Requiere colocar previamente sonda orogástrica o nasogástrica para descomprimir el estómago y descartar esplenomegalia o cirugía gástrica previa.",
                            "Todos los puertos accesorios (habitualmente dos de 5 mm en fosas ilíacas laterales y ocasionalmente uno suprapúbico) deben introducirse bajo visión laparoscópica directa perpendicularmente a la pared. Visualiza siempre los vasos epigástricos inferiores laterales al pliegue umbilical medial para evitar hematomas graves de pared abdominal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Vas a ingresar por el punto de Palmer en una paciente con cicatriz media infra y supraumbilical previa. ¿Qué dispositivo debes verificar que haya colocado anestesiología justo antes de introducir la aguja de Veress?",
                            "respuesta": "Una sonda orogástrica o nasogástrica para descomprimir completamente el estómago, evitando perforación gástrica en el cuadrante superior izquierdo; también verifica ausencia de esplenomegalia.",
                        },
                    },
                    {
                        "titulo": "Fisiología del neumoperitoneo CO2 y seguridad electroquirúrgica",
                        "rotulos": [
                            "Propiedades del CO2 y presiones seguras",
                            "Efectos cardiovasculares y respiratorios",
                            "Energía monopolar, bipolar y ultrasónica",
                            "Mecanismos ocultos de quemadura térmica",
                        ],
                        "puntos": [
                            "El dióxido de carbono (CO2) es el gas estándar en laparoscopía porque no es inflamable, resulta económico y posee alta solubilidad sanguínea que reduce el riesgo de embolia gaseosa grave comparado con el aire. Al introducir el primer trócar se puede emplear temporalmente una presión de entrada de 20–25 mmHg para tensar la pared lejos de grandes vasos, descendiendo de inmediato a 12–15 mmHg para trabajar con seguridad fisiológica.",
                            "El aumento de presión intraabdominal comprime la vena cava inferior reduciendo el retorno venoso y eleva la resistencia vascular sistémica; simultáneamente desplaza el diafragma hacia arriba disminuyendo capacidad residual funcional y distensibilidad pulmonar. La absorción peritoneal de CO2 eleva la presión espiratoria final (EtCO2) y exige ajustar ventilación minuto con anestesiología para prevenir acidosis respiratoria e hipercapnia progresiva.",
                            "La energía monopolar corta y coagula rápido pero hace circular corriente a través del cuerpo hacia la placa de retorno aumentando riesgo de dispersión térmica lateral. La energía bipolar avanzada (selladores térmicos) confina el flujo entre ambas mandíbulas y es más segura cerca de intestino y uréter; los bisturíes ultrasónicos convierten energía eléctrica en vibración mecánica generando menor humo y propagación térmica controlada.",
                            "Las lesiones electroquirúrgicas ocultas más temidas ocurren por falla del aislamiento instrumental, acoplamiento directo (tocar metal con otro instrumento activo) o acoplamiento capacitivo a través de cánulas híbridas de metal y plástico. Revisa siempre integridad del recubrimiento aislante, utiliza la mínima potencia efectiva, evita activar fuera del campo visual y mantén un margen prudente del uréter e intestino.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparoscopía prolongada con presión de CO2 en 15 mmHg y Trendelenburg pronunciado, anestesiología reporta ascenso progresivo de EtCO2 de 35 a 52 mmHg y presión arterial en ligero descenso. ¿Qué intervención técnica inmediata ayuda desde el campo quirúrgico?",
                            "respuesta": "Reducir la presión del neumoperitoneo al mínimo eficaz (10–12 mmHg), disminuir ligeramente el ángulo de Trendelenburg si la exposición lo permite y verificar que no exista enfisema subcutáneo por extravasación de trócar, mientras anestesiología optimiza la ventilación minuto.",
                        },
                    },
                    {
                        "titulo": "Laparoscopía básica: salpingectomía y quistectomía ovárica",
                        "rotulos": [
                            "Inspección sistemática inicial pélvica y superior",
                            "Salpingectomía preservando irrigación ovárica",
                            "Quistectomía ovárica por plano de clivaje",
                            "Extracción contenida y hemostasia selectiva",
                        ],
                        "puntos": [
                            "Al ingresar con la óptica realiza un barrido panorámico de 360 grados: primero verifica el sitio de entrada descartando sangrado o lesión visceral inmediata; luego inspecciona hígado, diafragma, apéndice, peritoneo pélvico, útero, trompas, ovarios y fondo de saco de Douglas. Documenta fotográficamente hallazgos y lava coágulos o líquido para tomar citología cuando esté indicado.",
                            "En la salpingectomía laparoscópica (por embarazo ectópico, hidrosálpinx o profilaxis oportunista) se eleva suavemente el extremo fimbrial y se coagula-corta el mesosalpinx pegado estrictamente a la trompa. Este trayecto evita comprometer la arcada vascular uteroovárica en el mesovario, preservando así la perfusión y reserva hormonal del ovario ipsilateral.",
                            "Para la quistectomía ovárica benigna se incide superficialmente la corteza lejos del hilio sin romper inicialmente la cápsula quística. Mediante tracción y contratracción delicada con pinzas atraumáticas se busca el plano blanco nacarado de clivaje despegando íntegra la pared del quiste; si existe sangrado focal del lecho, aplica coagulación bipolar puntual breve o sutura absorbible fina preservando los folículos vecinos.",
                            "Introduce las piezas resecadas (especialmente teratomas, quistes grandes o sospechosos) dentro de una bolsa de extracción impermeable antes de ampliar mínimamente el puerto umbilical o evacuar contenido líquido bajo control. Evita derrame peritoneal y cierra todo defecto fascial de 10 mm o mayor (e incluso 5 mm muy manipulado o dilatado) para prevenir hernia de puerto (Richter) con posible estrangulación intestinal tardía.",
                        ],
                    },
                    {
                        "titulo": "Principios de histeroscopía diagnóstica y seguridad hídrica",
                        "rotulos": [
                            "Momento ideal y técnica vaginoscópica (ACOG CO 800)",
                            "Ópticas rígidas, ángulos y canales de trabajo",
                            "Medios de distensión y déficit máximo AAGL",
                            "Síndrome de sobrecarga e hiponatremia",
                        ],
                        "puntos": [
                            "Conforme a ACOG Committee Opinion 800, la histeroscopía diagnóstica en premenopáusicas debe programarse idealmente en la fase folicular temprana recién concluida la menstruación, cuando el endometrio es delgado y sin sangrado activo. La técnica vaginoscópica sin espéculo ni pinza de cuello reduce de manera significativa el dolor y permite realizar numerosos procedimientos en consultorio con excelente satisfacción.",
                            "Se utilizan ópticas delgadas de 2.9 a 4 mm con ángulo de visión de 0 grados (navegación recta intuitiva) o 30 grados (ideal para inspeccionar ostium tubáricos y paredes laterales rotando la fibra de luz). Descarta embarazo previamente y avanza siempre bajo visión continua siguiendo el canal endocervical; no hay evidencia que justifique maduración cervical rutinaria salvo alto riesgo de estenosis en posmenopáusicas, nulíparas o cirugía cervical previa.",
                            "La solución salina isotónica al 0.9 % es el medio preferido para diagnóstico y cirugía bipolar o mecánica porque evita hiponatremia dilucional; los medios hipotónicos no electrolíticos (glicina o sorbitol) solo se requieren con energía monopolar. Mantén la presión intrauterina mínima suficiente (70–100 mmHg, siempre por debajo de la presión arterial media).",
                            "Registra estrictamente entradas y salidas de líquido en tiempo real: según guías AAGL, detén el procedimiento en pacientes sanas si el déficit alcanza 2,500 mL con solución salina isotónica o 1,000 mL con líquido hipotónico (750 mL hipotónico / 1,500 mL isotónico en pacientes mayores o con cardiopatía o nefropatía). Ante hiponatremia aguda severa (<125 mEq/L con síntomas neurológicos) coordina terapia crítica inmediata.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una histeroscopía diagnóstica en consultorio con solución salina isotónica, la paciente refiere dolor cólico al intentar pasar el orificio cervical interno con espéculo y pinza de Pozzi. ¿Qué modificación técnica mejora el confort y la visualización?",
                            "respuesta": "Aplicar técnica vaginoscópica («no touch») retirando espéculo y pinza cervical, empleando óptica delgada de 2.9 mm con avance suave guiado por presión hídrica mínima efectiva (70–100 mmHg) y preferiblemente en fase folicular temprana.",
                        },
                    },
                    {
                        "titulo": "Complicaciones críticas endoscópicas y recuperación posoperatoria",
                        "rotulos": [
                            "Lesión vascular mayor y embolia gaseosa",
                            "Lesión intestinal térmica de presentación tardía",
                            "Perforación uterina en histeroscopía",
                            "Recuperación mejorada (ERAS) y analgesia",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Vigilancia perioperatoria cardiopulmonar, prevención de complicaciones trombóticas y detección temprana de deterioro hemodinámico.",
                        ),
                        "puntos": [
                            "Ante sospecha de lesión vascular retroperitoneal mayor durante la entrada (salida de sangre abundante por aguja de Veress o hematoma retroperitoneal expansivo), deja el instrumento en su sitio para marcar el defecto, avisa de inmediato a anestesia para activar hemoderivados y convierte a laparotomía media de urgencia convocando cirugía vascular. Ante caída súbita del EtCO2 con hipotensión y soplo en rueda de molino, sospecha embolia gaseosa venosa: detén insuflación, coloca decúbito lateral izquierdo y Trendelenburg.",
                            "Las lesiones intestinales mecánicas pueden repararse al momento con cirugía general; en cambio, las quemaduras térmicas suelen debutar entre tres y siete días después con dolor abdominal creciente, taquicardia, fiebre baja, leucocitosis o leucopenia y peritonitis. Nunca subestimes a una paciente poslaparoscopía que no mejora día con día: reevalúa de inmediato con tomografía contrastada y laparoscopía o laparotomía exploradora sin esperar deterioro séptico irreversible.",
                            "Si ocurre perforación uterina histeroscópica simple con un instrumento romo sin energía ni sangrado activo, detén el procedimiento y vigila signos vitales, dolor abdominal y hemoglobina seriada. En cambio, toda perforación producida por energía eléctrica activa, morcelador o succión mecánica obliga a laparoscopía diagnóstica inmediata para descartar lesión intestinal, vesical o vascular oculta, pues las lesiones vecinas pasan inadvertidas desde la luz uterina.",
                            "La recuperación mejorada (ERAS) incluye profilaxis antiemética combinada, alimentación temprana según tolerancia, retiro precoz de sonda vesical, deambulación desde el primer día, tromboprofilaxis mecánica o farmacológica según escala de Caprini y analgesia multimodal con infiltración local de puertos. Al egreso entrega signos de alarma claros por escrito (fiebre, taquicardia, dolor creciente o distensión abdominal) y recuerda evitar tramadol en pacientes lactando (Grupo II controlado en México; alerta FDA 2017 por depresión respiratoria en lactantes) y evitar AINEs a partir de las 20 semanas si hubiera embarazo coincidente (contraindicados >30 semanas).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Parámetros críticos de seguridad en laparoscopía e histeroscopía",
                    "columnas": ["Modalidad", "Parámetro clave", "Umbral / referencia segura", "Riesgo si se excede o ignora"],
                    "filas": [
                        ["Entrada Veress", "Presión inicial intraabdominal", "<10 mmHg tras ingreso", "Insuflación preperitoneal o lesión visceral"],
                        ["Neumoperitoneo", "Presión de trabajo habitual", "12–15 mmHg (entrada breve ≤25)", "Hipotensión, hipercapnia, menor precarga"],
                        ["Histeroscopía isotónica", "Déficit máximo salina 0.9 % (AAGL)", "2,500 mL sana / 1,500 mL comórbida", "Edema pulmonar e hipervolemia aguda"],
                        ["Histeroscopía hipotónica", "Déficit máximo glicina (AAGL)", "1,000 mL sana / 750 mL comórbida", "Hiponatremia dilucional y edema cerebral"],
                        ["Cierre de puertos", "Defecto fascial abdominal", "Cerrar todo puerto ≥10 mm", "Hernia incisional / estrangulación Richter"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar entrada umbilical a ciegas con aguja de Veress en pacientes con cicatriz abdominal media previa o sospecha de adherencias densas.",
                    "Ignorar una paciente que presenta dolor abdominal progresivo, taquicardia o ausencia de mejoría 3–7 días tras laparoscopía (sospecha de lesión térmica intestinal).",
                    "Continuar una histeroscopía con déficit de líquido hipotónico superior a 1,000 mL o isotónico superior a 2,500 mL sin detenerse y evaluar electrólitos.",
                    "Manejar de forma expectante una perforación uterina histeroscópica ocasionada con energía eléctrica activa o morcelador mecánico sin revisar la cavidad abdominal.",
                    "Colocar trócares accesorios laterales sin visualizar directamente el trayecto de los vasos epigástricos inferiores desde el interior.",
                ],
                "perlas": [
                    "La mayoría de las lesiones vasculares mayores laparoscópicas ocurren durante el primer acceso: usa siempre protocolo estricto y considera el punto de Palmer ante cicatrices.",
                    "Descomprime siempre el estómago con sonda orogástrica o nasogástrica antes de intentar una entrada en el punto de Palmer.",
                    "Eleva transitoriamente la presión de CO2 a 20–25 mmHg solo al colocar el primer trócar; una vez dentro, baja a 12–15 mmHg para proteger retorno venoso y ventilación.",
                    "En salpingectomía, mantente pegado al borde tubárico para preservar la arcada vascular uteroovárica que nutre al ovario ipsilateral.",
                    "En histeroscopía diagnóstica, la técnica vaginoscópica en fase folicular temprana con solución salina isotónica minimiza el dolor y evita hiponatremia.",
                    "Toda paciente poslaparoscopía debe mejorar cada día; la persistencia o empeoramiento al día 3–5 obliga a descartar lesión intestinal térmica o urinaria.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque tres de Ginecología y Obstetricia R2 con los principios de cirugía endoscópica ginecológica: laparoscopía e histeroscopía. Esta base técnica te permitirá operar con precisión, seguridad energética y control estricto de complicaciones.",
                "puentes": [
                    "Empecemos por tu postura, el monitor y la protección nerviosa en litotomía baja para evitar lesiones desde antes de incidir.",
                    "Revisemos el momento de mayor riesgo en laparoscopía: entrada con Veress, técnica abierta de Hasson, punto de Palmer y vasos epigástricos.",
                    "Pasemos a la física del neumoperitoneo con CO2 y a las fallas ocultas de la energía monopolar y bipolar.",
                    "Ahora ejecutemos las dos cirugías básicas del R2: salpingectomía protectora del mesovario y quistectomía ovárica en bolsa.",
                    "Cambiemos de vía hacia la histeroscopía diagnóstica (ACOG CO 800), la técnica vaginoscópica y los límites de déficit hídrico AAGL.",
                    "Cerremos identificando complicaciones críticas como embolia gaseosa, lesión térmica tardía y perforación uterina activa.",
                ],
                "cierre": "La seguridad endoscópica nace de la disciplina: entrada cuidada, presión mínima eficaz, energía respetando anatomía, balance hídrico exacto y vigilancia clínica cercana hasta la recuperación total.",
            },
            "tarjetas": [
                card("¿Dónde se localiza anatómicamente el punto de Palmer y qué preparación gástrica obligada requiere antes de usarlo?", "En el cuadrante superior izquierdo, 3 cm debajo del borde costal en la línea medioclavicular; exige descompresión gástrica previa con sonda orogástrica o nasogástrica."),
                card("¿Qué nervios periféricos se lesionan con mayor frecuencia por mala posición en litotomía dorsal baja o Trendelenburg pronunciado?", "Nervio peroneo común (compresión lateral en cabeza del peroné), femoral/obturador (hiperflexión o abducción de cadera) y plexo braquial (soportes rígidos en hombros)."),
                card("¿Qué presión inicial confirma colocación intraperitoneal adecuada con aguja de Veress antes de seguir insuflando?", "Presión intraabdominal inicial baja, menor a 10 mmHg, acompañada de doble clic, aspiración negativa y descenso en la prueba de la gota colgante."),
                card("¿Por qué el CO2 es el gas estándar para el neumoperitoneo laparoscópico frente al aire ambiente?", "Porque no es inflamable (compatible con electrocirugía) y presenta alta solubilidad en sangre, disminuyendo el riesgo de embolia gaseosa letal."),
                card("¿Qué presión de trabajo habitual de CO2 se recomienda una vez colocado el primer trócar para equilibrar visión y fisiología?", "De 12 a 15 mmHg (manteniendo 20–25 mmHg únicamente de forma breve durante la inserción segura del trócar primario)."),
                card("Al colocar trócares accesorios laterales en fosas ilíacas, ¿qué vasos se deben visualizar siempre para evitar hematomas graves de pared?", "Los vasos epigástricos inferiores, ubicados por fuera del pliegue umbilical medial bajo visión directa laparoscópica."),
                card("¿Qué precaución anatómica durante una salpingectomía laparoscópica protege la irrigación y reserva del ovario ipsilateral?", "Coagular y cortar el mesosalpinx pegado estrictamente a la pared tubárica, respetando la arcada vascular uteroovárica en el mesovario."),
                card("Según ACOG CO 800, ¿en qué momento del ciclo menstrual es ideal realizar una histeroscopía diagnóstica en premenopáusicas?", "En la fase folicular temprana recién concluida la menstruación, cuando el endometrio es delgado y existe menor interferencia hemática."),
                card("¿En qué consiste la técnica vaginoscópica («no touch») en histeroscopía y qué beneficio clínico ofrece?", "Avanzar el histeroscopio directamente por vagina y canal cervical sin colocar espéculo ni pinza de cuello (Pozzi), reduciendo de forma notable el dolor en consultorio."),
                card("¿Qué defecto fascial tras laparoscopía requiere cierre sistemático para prevenir hernia incisional o estrangulación de Richter?", "Todos los defectos de puertos de 10 mm o mayores (y valorar puertos de 5 mm sometidos a dilatación o manipulación prolongada)."),
                card("¿Cuándo obliga una perforación uterina histeroscópica a realizar laparoscopía diagnóstica inmediata?", "Cuando la perforación se produjo con energía eléctrica activa, láser o morcelador mecánico, o ante sangrado persistente/inestabilidad hemodinámica, para descartar lesión visceral."),
                card("¿En qué ventana temporal suele debutar una lesión intestinal térmica oculta tras laparoscopía y qué datos la alertan?", "Típicamente entre los 3 y 7 días posoperatorios, con dolor abdominal creciente, taquicardia, fiebre baja, leucocitosis o falta de mejoría diaria esperada."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 36 años con dos cesáreas previas y antecedente de laparotomía media por peritonitis requiere laparoscopía diagnóstica. ¿Cuál es la estrategia de acceso peritoneal más segura?",
                    [
                        ("Insistir en punción ciega transumbilical con aguja de Veress angulada al azar", False, "Riesgo muy elevado de lesión intestinal adherida a la cicatriz media umbilical."),
                        ("Utilizar el punto de Palmer en hipocondrio izquierdo tras descomprimir el estómago con sonda orogástrica", True, "Exacto: el cuadrante superior izquierdo ofrece la menor frecuencia de adherencias tras cirugías pélvicas previas si se vacía el estómago previamente."),
                        ("Entrar a ciegas en el punto de McBurney con trócar de 12 mm cortante", False, "No es sitio seguro de entrada primaria ni excluye adherencias previas de apendicitis o peritonitis."),
                        ("Aumentar presión inicial a 35 mmHg antes de confirmar cavidad", False, "Presiones excesivas comprometen gravemente retorno venoso y ventilación sin mejorar seguridad."),
                    ],
                ),
                preg(
                    2,
                    "Durante una laparoscopía con neumoperitoneo en Trendelenburg notas caída progresiva del retorno venoso y elevación rápida del CO2 espirado (EtCO2). ¿Qué ajuste fisiológico inicial resulta correcto?",
                    [
                        ("Incrementar el neumoperitoneo de 14 a 24 mmHg durante toda la cirugía", False, "Empeoraría compresión de cava inferior, acidosis respiratoria y restricción diafragmática."),
                        ("Reducir la presión intraabdominal a la mínima eficaz (por ejemplo 10–12 mmHg) y coordinar aumento de ventilación minuto con anestesiología", True, "Correcto: mejora de inmediato precarga cardíaca, distensibilidad pulmonar y eliminación alveolar de CO2."),
                        ("Cambiar de CO2 a aire comprimido de pared en el quirófano", False, "Aumenta riesgo de explosión con electrocirugía y de embolia gaseosa mortal."),
                        ("Desconectar la capnografía para evitar distracciones del equipo", False, "Nunca se suspende el monitoreo esencial anestésico."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál es la causa más frecuente de hematoma extenso de la pared abdominal lateral durante la colocación de un trócar accesorio de 5 mm?",
                    [
                        ("Lesión directa de los vasos epigástricos inferiores al no visualizarlos internamente", True, "Exacto: los epigástricos inferiores corren por la cara posterior del recto lateral al pliegue umbilical medial y deben identificarse bajo cámara."),
                        ("Infiltración subcutánea con lidocaína antes de incidir piel", False, "La anestesia local bien aplicada no ocasiona hematomas mayores arteriales."),
                        ("Colocación de sonda Foley vesical previo al acceso", False, "La sonda vacía la vejiga y reduce lesiones urinarias."),
                        ("Ajustar el ángulo del monitor frente a los ojos del cirujano", False, "Es una medida puramente ergonómica."),
                    ],
                ),
                preg(
                    4,
                    "Durante una salpingectomía laparoscópica se busca preservar al máximo la función ovárica ipsilateral. ¿Por qué trayecto debes aplicar la energía bipolar y corte?",
                    [
                        ("Profundamente dentro del mesovario cerca del ligamento infundibulopélvico", False, "Interrumpe la irrigación arterial ovárica principal provocando pérdida de reserva folicular."),
                        ("Pegado estrictamente al borde inferior de la trompa dentro del mesosalpinx", True, "Correcto: esta línea preserva intacta la arcada vascular uteroovárica hacia el ovario."),
                        ("A través de la corteza ovárica contralateral con energía monopolar alta", False, "No tiene indicación y destruye folículos del ovario sano."),
                        ("Ligando en bloque la arteria ilíaca interna del mismo lado", False, "Absolutamente innecesario y lesivo."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente premenopáusica requiere histeroscopía diagnóstica por sospecha de pólipo endometrial. ¿Qué combinación maximiza la visualización y disminuye el dolor en consultorio según ACOG CO 800?",
                    [
                        ("Fase lútea tardía con espéculo rígido, dilatación forzada a 10 mm y glicina", False, "El endometrio secretor es grueso y la dilatación con pinza genera dolor intenso innecesario."),
                        ("Fase folicular temprana, técnica vaginoscópica («no touch») con óptica delgada y solución salina isotónica", True, "Exacto: endometrio delgado, mínima instrumentación dolorosa y medio fisiológico seguro."),
                        ("Durante sangrado menstrual abundante con presión hídrica de 190 mmHg", False, "Reduce nitidez y eleva innecesariamente absorción intravascular."),
                        ("Maduración cervical intravenosa rutinaria en toda mujer sana con histeroscopio de 2.9 mm", False, "ACOG CO 800 señala que no hay evidencia para maduración cervical rutinaria."),
                    ],
                ),
                preg(
                    6,
                    "Al cuarto día después de una quistectomía laparoscópica con energía monopolar, una paciente de 31 años acude con dolor abdominal difuso progresivo, febrícula de 37.9 °C, frecuencia cardíaca de 116 lpm y leucopenia relativa. ¿Cuál es tu sospecha prioritaria?",
                    [
                        ("Evolución normal por absorción de gas residual del hombro", False, "El dolor por gas cede en 24–48 h y no produce taquicardia persistente ni deterioro clínico."),
                        ("Lesión intestinal térmica tardía con peritonitis incipiente", True, "Correcto: la necrosis térmica suele debutar entre 3 y 7 días después y exige tomografía contrastada urgente y valoración quirúrgica."),
                        ("Reacción alérgica tardía al material de sutura intradérmico", False, "Una alergia cutánea no explica taquicardia sistémica ni dolor peritoneal difuso."),
                        ("Neuropatía tardía benigna del nervio peroneo común", False, "Causa debilidad en dorsiflexión del pie, no cuadro abdominal séptico."),
                    ],
                ),
                preg(
                    7,
                    "En una histeroscopía operatoria con resectoscopio bipolar usando solución salina isotónica en una paciente sana de 40 años, ¿cuál es el umbral de déficit hídrico según AAGL en el que debes detener la cirugía?",
                    [
                        ("300 mL", False, "Umbral excesivamente bajo; corresponde a pérdidas menores habituales."),
                        ("1,000 mL (igual que hipotónicos)", False, "1,000 mL es el límite para soluciones hipotónicas como glicina, no para salina isotónica."),
                        ("2,500 mL", True, "Exacto: en pacientes sanas el máximo con medio isotónico es 2,500 mL (y 1,500 mL si existe cardiopatía, nefropatía o edad avanzada)."),
                        ("6,000 mL siempre que la paciente no tenga tos", False, "Exceder 2,500 mL genera riesgo altísimo de edema pulmonar e insuficiencia cardíaca."),
                    ],
                ),
                preg(
                    8,
                    "Durante una dilatación e histeroscopía operatoria con asa bipolar activada ocurre pérdida súbita de distensión y visualización de grasa amarilla compatible con perforación uterina activa. ¿Cuál es la conducta inmediata?",
                    [
                        ("Subir la presión de bomba a 180 mmHg para seguir viendo y terminar la resección", False, "Extravasa líquido masivamente hacia cavidad abdominal y agrava lesiones."),
                        ("Dar de alta con paracetamol oral porque casi todas las perforaciones son benignas", False, "Solo perforaciones romas inactivas estables pueden observarse; con energía activa existe riesgo intestinal grave."),
                        ("Suspender inmediatamente el procedimiento y realizar laparoscopía diagnóstica para descartar lesión visceral o vascular", True, "Correcto: la energía eléctrica activa fuera del útero exige inspección abdominal directa inmediata."),
                        ("Administrar dosis única de oxitocina y repetir la histeroscopía al día siguiente", False, "Pasa por alto una potencial perforación intestinal o sangrado activo retroperitoneal."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Acceso laparoscópico en abdomen con cirugías previas y seguridad energética",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 34 años con quiste anexial persistente sintomático de 6 cm (sospecha de teratoma maduro benigno, O-RADS 2–3) y antecedente de laparotomía media por peritonitis hace cinco años. Anestesia reporta signos vitales estables. ¿Cómo planeas el ingreso laparoscópico?",
                        "opciones": [
                            {"t": "Entrada cerrada umbilical a ciegas con aguja de Veress a presión de 25 mmHg desde el inicio", "ok": False, "ir": "n1", "fb": "Alto riesgo de perforación intestinal por adherencias en la cicatriz media umbilical."},
                            {"t": "Colocar sonda orogástrica para descomprimir el estómago e ingresar por el punto de Palmer en hipocondrio izquierdo", "ok": True, "ir": "n2", "fb": "Decisión de libro: reduces al mínimo el riesgo de lesión adherencial y gástrica en la entrada primaria."},
                            {"t": "Omitir sonda Foley y trabajar en Trendelenburg con estribos altos apoyando los hombros contra topes metálicos", "ok": False, "ir": "n1", "fb": "Aumenta riesgo de lesión vesical, neuropatía peronea y lesión del plexo braquial."},
                        ],
                    },
                    "n2": {
                        "texto": "Ingresas sin incidentes, confirmas presión inicial de 6 mmHg, colocas cámara y observas adherencias omentales bajo el ombligo. Vas a insertar dos puertos accesorios de 5 mm en ambas fosas ilíacas. ¿Qué verificación es indispensable antes de empujar cada trócar?",
                        "opciones": [
                            {"t": "Apagar la luz de la cámara e introducir los trócares perpendicularmente lo más rápido posible", "ok": False, "ir": "n2", "fb": "La inserción ciega causa lesiones vasculares o intestinales graves."},
                            {"t": "Identificar bajo visión directa los vasos epigástricos inferiores, insertar lateralmente a ellos con la punta vigilada y trabajar luego a 12–15 mmHg", "ok": True, "ir": "n3", "fb": "Técnica irreprochable: evitas hematoma de pared abdominal y proteges el retorno venoso."},
                            {"t": "Colocar los puertos directamente sobre la espina ilíaca anterosuperior sin monitorizar presión de CO2", "ok": False, "ir": "n2", "fb": "Mala triangulación ergonómica y falta de vigilancia cardiorrespiratoria."},
                        ],
                    },
                    "n3": {
                        "texto": "Completas la quistectomía ovárica sin romper la cápsula del teratoma preservando el hilio ovárico. ¿Cómo extraes la pieza y qué vigilancia posoperatoria instruyes?",
                        "opciones": [
                            {"t": "Abrir la cápsula dentro de la pelvis y aspirarla libremente para sacarla por un puerto de 5 mm sin bolsa", "ok": False, "ir": "n3", "fb": "Riesgo severo de peritonitis química granulomatosa por derrame sebáceo."},
                            {"t": "Dejar la fascia de 10 mm abierta para ahorrar tiempo y no mencionar signos de alarma tardíos", "ok": False, "ir": "n3", "fb": "Predispone a hernia de Richter y retraso diagnóstico de lesión térmica oculta."},
                            {"t": "Extraer íntegro el teratoma en bolsa impermeable, cerrar defecto fascial ≥10 mm e indicar regresar ante fiebre, taquicardia o falta de mejoría entre los días 3 y 7", "ok": True, "ir": "fin", "fb": "Excelente cierre de todo el bloque: operaste con rigor ergonómico, seguridad de acceso y educación oportuna de alarma."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste los principios de cirugía endoscópica ginecológica: ergonomía, punto de Palmer, neumoperitoneo CO2, salpingectomía/quistectomía seguras, histeroscopía (ACOG CO 800) y detección de complicaciones.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Committee Opinion No. 800 — The Use of Hysteroscopy for Diagnosis and Treatment", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2020/03/the-use-of-hysteroscopy-for-the-diagnosis-and-treatment-of-intrauterine-pathology"},
                {"nombre": "ACOG Committee Opinion No. 701 — Choosing the Route of Hysterectomy for Benign Disease", "anio": 2017, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/06/choosing-the-route-of-hysterectomy-for-benign-disease"},
                {"nombre": "AAGL Practice Guidelines — Minimally Invasive Gynecology & Distending Media", "anio": 2022, "url": "https://www.aagl.org/"},
                {"nombre": "ACOG Practice Bulletin No. 232 — Prevention of Venous Thromboembolism in Gynecologic Surgery", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2021/08/prevention-of-venous-thromboembolism-in-gynecologic-surgery"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(3, build_lessons(), anio="R2")
