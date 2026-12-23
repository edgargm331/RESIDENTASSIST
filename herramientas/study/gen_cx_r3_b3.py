"""Generador de Cirugía General R3 Bloque 3: Coloproctología Oncológica y Cirugía Pélvica (Nivel R3).
Produce apps/study/galeria/cx-r3-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,850–2,100 palabras/tema en resumen).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r3-b3-svg-cancer-colon",
        "Cáncer de colon: estadificación, CME/CVL y adyuvancia",
        "TC TAP · CEA · MSI/MMR universal · Tronco de Henle · ≥12 ganglios · IDEA (CAPOX/FOLFOX)",
        [
            (
                "Estadificación",
                "Mapa anatómico y perfil molecular obligatorio",
                "TC tórax-abdomen-pelvis, CEA basal, colonoscopía completa (si estenosis, completar en 3–6 meses) e inmunohistoquímica universal MSI/MMR en todo tumor recién diagnosticado.",
            ),
            (
                "CME y CVL",
                "Plano embriológico intacto y ligadura vascular central",
                "Disección mesocólica aguda sin rasgar fascia visceral. Derecha: cuidar tronco de Henle sobre VMS. Izquierda: AMI alta o baja respetando plexo hipogástrico y flexura esplénica.",
            ),
            (
                "Calidad y Riesgo",
                "Mínimo 12 ganglios y selección de quimioterapia",
                "Estadio II alto riesgo (T4, obstrucción/perforación, <12 ganglios, ILV/IPN, MSI estable) y estadio III reciben adyuvancia. IDEA: CAPOX 3 meses basta en estadio III T1–T3 N1.",
            ),
            (
                "Urgencia Aguda",
                "Obstrucción y perforación: stent puente vs. cirugía",
                "Obstrucción izquierda estable: stent metálico autoexpandible puente a cirugía electiva. Peritonitis o choque: Hartmann. Perforación cecal diastásica obliga a colectomía subtotal.",
            ),
        ],
        nota="La preservación del plano mesocólico íntegro y la cosecha de al menos 12 ganglios definen la calidad oncoquirúrgica del colon.",
    )
    write_clinical_svg(
        "cx-r3-b3-svg-cancer-recto",
        "Cáncer de recto: RM pélvica, TNT, Watch-and-Wait y TME",
        "MRF/CRM · EMVI · Ganglios laterales · RAPIDO / PRODIGE 23 / OPRA · Plano santo de Heald",
        [
            (
                "RM de Alta Resolución",
                "Cinco datos críticos antes de decidir neoadyuvancia",
                "Define cT/cN, distancia al margen anal y esfínter, fascia mesorrectal (CRM ≤1 mm amenazado), invasión vascular extramural (EMVI) y ganglios pélvicos laterales.",
            ),
            (
                "TNT y Ensayos",
                "Inducción frente a consolidación para control sistémico",
                "PRODIGE 23 (mFOLFIRINOX inducción) mejora sobrevida. RAPIDO (5×5 Gy + consolidación) eleva respuesta completa. OPRA favorece consolidación para mayor preservación orgánica.",
            ),
            (
                "Watch-and-Wait",
                "Tres pilares para confirmar respuesta clínica completa",
                "Exige tacto rectal sin induración, endoscopía con cicatriz plana blanca sin úlcera y RM pélvica sin difusión restringida ni ganglios residuales bajo vigilancia muy estrecha.",
            ),
            (
                "TME, LAR y RAP",
                "Plano santo de Heald, nervios pélvicos y perfusión",
                "Preservar nervios hipogástricos y erectores. LAR con ileostomía derivativa selectiva y prueba neumática/ICG; RAP extralevadora si invade elevadores o aparato esfinteriano.",
            ),
        ],
        nota="En cáncer de recto localmente avanzado con deficiencia de reparación de desajustes (dMMR/MSI-H), considera inmunoterapia neoadyuvante en comité multidisciplinario.",
    )
    write_clinical_svg(
        "cx-r3-b3-svg-complicaciones-colorrectal",
        "Complicaciones en cirugía colorrectal: rescate estructurado",
        "Proteína C reactiva días 3–4 · ISREC A/B/C · EndoVAC · Lesión ureteral · Escala LARS",
        [
            (
                "Fuga Anastomótica",
                "Detección temprana y clasificación ISREC grados A–C",
                "Proteína C reactiva baja día 3–4 excluye sepsis con alto VPN. TC con contraste rectal confirma. Grado A: observar; B: antibiótico + drenaje/EndoVAC; C: cirugía/estoma/Hartmann.",
            ),
            (
                "Lesión Ureteral",
                "Prevención y reparación anatómica según el tercio",
                "Identificar uréter medial a vasos gonadales sobre el psoas. Proximal/medio: anastomosis espatulada con doble J. Distal: reimplante vesical, fijación psoas hitch o colgajo de Boari.",
            ),
            (
                "Estenosis y Sangrado",
                "Manejo endoluminal graduado tras descartar recaída",
                "Estenosis: biopsia primero para excluir recurrencia, luego dilatación con balón/Hegar. Sangrado temprano: manejo conservador o clipaje endoscópico suave con dióxido de carbono.",
            ),
            (
                "Síndrome LARS",
                "Disfunción tras resección anterior baja y rehabilitación",
                "Urgencia, fragmentación e incontinencia evaluados con escala LARS (≥30 = mayor). Fibra, loperamida, biofeedback, irrigación transanal y neuromodulación sacra selectiva.",
            ),
        ],
        nota="Ante inestabilidad hemodinámica o peritonitis difusa por fuga anastomótica, desmonta y realiza Hartmann: nunca reanastomoses en un abdomen séptico.",
    )
    write_clinical_svg(
        "cx-r3-b3-svg-poliposis-lynch",
        "Poliposis hereditarias y cáncer colorrectal hereditario",
        "Lynch (MMR/EPCAM) · BRAF/metilación · PAF (APC) · Spigelman · Desmoides · MUTYH · STK11",
        [
            (
                "Síndrome de Lynch",
                "Genes MMR, tamizaje universal y exclusión esporádica",
                "MLH1, MSH2, MSH6, PMS2 y EPCAM. Si se pierde MLH1, evaluar BRAF V600E o metilación del promotor para descartar origen esporádico. Vigilar colon, endometrio, ovario y estómago.",
            ),
            (
                "PAF Clásica/Atenuada",
                "Gen APC, duodeno (Spigelman) y tumores desmoides",
                "Clásica: >100 adenomas y riesgo ~100 %. Atenuada: 10–99 proximales. Riesgo extracolónico mayor: adenomas duodenales (Spigelman IV) y desmoides mesentéricos posoperatorios.",
            ),
            (
                "Decisión Quirúrgica",
                "Ileorrectoanastomosis (IRA) frente a reservorio en J (IPAA)",
                "IRA si recto preservado (<15–20 pólipos) y buena adherencia a rectoscopía. IPAA si alta carga rectal, displasia grave o cáncer sincrónico. En Lynch joven preferir colectomía extendida.",
            ),
            (
                "Otros Síndromes",
                "MUTYH recesivo y síndromes hamartomatosos clave",
                "MAP (MUTYH bialélico) simula PAF atenuada. Peutz-Jeghers (STK11): máculas + hamartomas entéricos. Poliposis juvenil (SMAD4/BMPR1A): riesgo de sangrado y telangiectasia hereditaria.",
            ),
        ],
        nota="Los tumores desmoides intraabdominales constituyen una de las principales causas de mortalidad tras colectomía en PAF; evita resecar los asintomáticos.",
    )
    write_clinical_svg(
        "cx-r3-b3-svg-cancer-ano-pelvis",
        "Cáncer de ano y patología compleja del piso pélvico",
        "Protocolo de Nigro (semana 26) · RAP salvamento · Incontinencia fecal · Prolapso y rectocele",
        [
            (
                "Carcinoma Escamoso",
                "Estadificación moderna y protocolo de Nigro curativo",
                "Asociado a VPH 16/18 y VIH. RM pélvica y PET-TC definen ganglios inguinales/pélvicos. Mitomicina C + 5-FU/capecitabina + IMRT preservan esfínter; evaluar respuesta hasta semana 26.",
            ),
            (
                "Cirugía Anal",
                "Excisión local selectiva y RAP de salvamento",
                "Excisión local amplia solo en margen anal T1N0 bien diferenciado. RAP de salvamento con reconstrucción por colgajo ante enfermedad persistente pos-semana 26 o recurrencia.",
            ),
            (
                "Incontinencia Fecal",
                "Diagnóstico estructural/funcional y neuromodulación",
                "Ultrasonido endoanal mapea defectos y manometría mide presiones. Tras falla de fibra/biofeedback, la neuromodulación sacra S3 supera a la esfinteroplastia en durabilidad global.",
            ),
            (
                "Prolapso y Rectocele",
                "Abordaje abdominal vs. perineal y defecación obstruida",
                "Prolapso completo: rectopexia ventral con malla laparoscópica en aptos; Altemeier/Delorme en frágiles. En defecación obstruida descartar anismo por RM dinámica antes de operar.",
            ),
        ],
        nota="En carcinoma escamoso anal nunca hagas biopsia precipitada ni RAP antes de la semana 26 si el tumor continúa en regresión tras quimiorradioterapia.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b3-cancer-colon-cme",
            "numero": 1,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Cáncer de colon",
            "subtitulo": "Estadificación integral, escisión completa del mesocolon (CME) con ligadura vascular central (CVL), tronco de Henle, adyuvancia IDEA y manejo de la urgencia obstructiva",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Escisión completa del mesocolon con ligadura vascular central, tronco gastrocólico de Henle, criterios de adyuvancia CAPOX/FOLFOX y algoritmo en obstrucción colónica",
            "preguntaInicial": "Un paciente de 62 años ingresa con adenocarcinoma de colon ascendente cT3N1M0 e inmunohistoquímica pendiente, mientras en urgencias otro paciente de 71 años presenta obstrucción colónica izquierda completa por tumor sigmoideo sin peritonitis: ¿qué principios anatómicos guían la resección CME/CVL, cuándo indicas stent puente frente a Hartmann y cómo decides entre 3 o 6 meses de adyuvancia?",
            "resumen": {
                "intro": "El manejo contemporáneo del cáncer de colon exige integrar estadificación anatómica y molecular exacta, cirugía guiada por planos embriológicos con escisión completa del mesocolon (CME) y ligadura vascular central (CVL), estratificación rigurosa para adyuvancia basada en el estudio IDEA y toma de decisiones segura frente a obstrucción o perforación. Este tema consolida los estándares oncoquirúrgicos exigibles al residente de tercer año.",
                "secciones": [
                    {
                        "titulo": "Estadificación preoperatoria y perfil molecular universal",
                        "rotulos": [
                            "TC y antígeno CEA",
                            "Colonoscopía completa",
                            "MSI/MMR universal",
                            "AJCC 8.ª edición",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b3-svg-cancer-colon",
                            "Esquema maestro de cáncer de colon: estadificación, técnica CME/CVL, adyuvancia y cirugía de urgencia.",
                        ),
                        "puntos": [
                            "La estadificación clínica basal incluye tomografía contrastada de tórax, abdomen y pelvis para identificar metástasis hepáticas, pulmonares o implantes peritoneales, junto con biometría hemática, pruebas de función hepática y antígeno carcinoembrionario (CEA) preoperatorio. El CEA carece de sensibilidad para tamizaje, pero aporta valor pronóstico, detecta recurrencia bioquímica temprana y sirve de referencia longitudinal para vigilancia posoperatoria durante los primeros cinco años.",
                            "Todo paciente requiere colonoscopía completa preoperatoria con tatuaje endoscópico con tinta china estéril (usualmente distal al tumor y documentando el número de cuadrantes) en lesiones pequeñas, planas o no palpables para facilitar su localización laparoscópica y descartar neoplasias sincrónicas (3–5 %) y pólipos simultáneos. Si una lesión estenosante impide franquear el segmento proximal, la colonoscopía debe completarse dentro de los primeros tres a seis meses tras la cirugía curativa.",
                            "Las guías NCCN y ESMO exigen evaluación universal de deficiencia de reparación de desajustes (dMMR) o inestabilidad microsatelital alta (MSI-H) en todo adenocarcinoma colorrectal recién diagnosticado, mediante inmunohistoquímica de MLH1, MSH2, MSH6 y PMS2 o prueba molecular. Esto tamiza síndrome de Lynch, orienta adyuvancia en estadio II e identifica candidatos a inmunoterapia en enfermedad avanzada.",
                            "La clasificación TNM (AJCC 8.ª edición) distingue T4a (penetración serosa visceral) de T4b (invasión directa de órganos vecinos) y separa N1a (1 ganglio), N1b (2–3), N1c (depósitos tumorales sin ganglio residual), N2a (4–6) y N2b (≥7), refinando la estratificación de riesgo posoperatorio y la duración de quimioterapia adyuvante.",
                        ],
                    },
                    {
                        "titulo": "Escisión completa del mesocolon (CME) y ligadura vascular central (CVL)",
                        "rotulos": [
                            "Plano mesocólico intacto",
                            "Ligadura vascular central",
                            "Márgenes longitudinales",
                            "Cosecha ≥12 ganglios",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Organización de campo quirúrgico y rigor técnico laparoscópico para preservar íntegra la fascia visceral mesocólica.",
                        ),
                        "puntos": [
                            "Descrita por Hohenberger, la escisión completa del mesocolon (CME) aplica al colon el principio embriológico del mesorrecto: disección cortante a lo largo de la fascia de Toldt preservando intactas ambas hojas de la fascia visceral mesocólica para contener vasos, linfáticos y eventuales depósitos tumorales sin rasgar el mesocolon.",
                            "La ligadura vascular central (CVL) consiste en seccionar los vasos nutricios principales exactamente en su origen de la arteria o vena mesentérica superior o de la aorta/arteria mesentérica inferior. Ello maximiza la longitud pedicular, erradica ganglios apicales (nivel D3) y aumenta el número de ganglios resecados y la supervivencia libre de enfermedad.",
                            "Oncológicamente se exige un margen longitudinal mínimo de 5 cm proximal y distal al tumor (con frecuencia mayor al seguir la arcada vascular correspondiente). En lesiones T4b adheridas a estructuras vecinas se impone resección en bloque sin separar adherencias sospechosas, pues hasta 40–60 % contienen infiltración maligna microscópica real.",
                            "El estándar mínimo de calidad anatomopatológica exige examinar al menos 12 ganglios linfáticos regionales. Cosechas inferiores a 12 subestadifican ganglios positivos, empeoran el pronóstico reportado y constituyen criterio de alto riesgo en tumores estadio II. La laparoscopía logra resultados oncológicos equivalentes a la cirugía abierta con menor íleo, dolor posoperatorio, infección de herida y estancia hospitalaria cuando se realiza en centros entrenados; en colectomía derecha, la anastomosis ileocólica intracorpórea isoperistáltica con extracción por incisión de Pfannenstiel reduce además hernias incisionales y facilita la recuperación intestinal temprana. En el reporte patológico estructurado deben documentarse además el brote tumoral (tumor budding), los depósitos tumorales, la invasión extramural y el grado de regresión si hubo quimioterapia neoadyuvante en tumores cT4b localmente avanzados seleccionados.",
                        ],
                    },
                    {
                        "titulo": "Colectomía derecha: anatomía vascular y tronco gastrocólico de Henle",
                        "rotulos": [
                            "Abordaje medial-a-lateral",
                            "Arteria ileocólica y cólica derecha",
                            "Tronco de Henle",
                            "Derecha extendida",
                        ],
                        "puntos": [
                            "En la hemicolectomía derecha laparoscópica el abordaje medial-a-lateral ofrece ventajas de seguridad: permite exponer de inicio la vena y arteria mesentéricas superiores (VMS/AMS), separar tempranamente el mesocolon de la segunda y tercera porciones duodenales y cabeza pancreática, y proteger el uréter derecho antes de dividir las fijaciones laterales.",
                            "La arteria ileocólica es constante (presente en >99 %) y suele cruzar anterior o posteriormente a la VMS antes de ligarse a la derecha del eje mesentérico; la arteria cólica derecha verdadera es inconstante (10–30 %). Evita esqueletizar agresivamente el borde izquierdo de la AMS para prevenir diarrea neuropática intratable por denervación autonómica.",
                            "El tronco gastrocólico de Henle drena en la cara anterolateral derecha de la VMS frente a la cabeza pancreática y suele recibir la vena gastroepiploica derecha, la vena cólica superior derecha y la vena pancreatoduodenal anterosuperior (presentando variantes anatómicas bipediculadas o tripediculadas en hasta 60–80 % de los pacientes). Debe disecarse con suavidad evitando tracción cefálica excesiva; su avulsión provoca hemorragia venosa severa de difícil control y riesgo de lesión pancreática o duodenal al intentar ligaduras apresuradas.",
                            "En neoplasias del ciego o colon ascendente proximal basta ligar la rama derecha de los vasos cólicos medios conservando la izquierda. En tumores de la flexura hepática o colon transverso proximal se indica colectomía derecha extendida con ligadura central de la arteria y vena cólicas medias en su origen.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una hemicolectomía derecha CME laparoscópica por tumor de ángulo hepático, al traccionar el epiplón y el mesocolon transverso hacia arriba aparece un sangrado venoso oscuro abundante sobre la cara anterior de la cabeza pancreática. ¿Qué estructura se desgarró y cuál es la maniobra inicial correcta?",
                            "respuesta": "Se lesionó el tronco gastrocólico de Henle (o su afluente vena cólica superior derecha/pancreatoduodenal). La maniobra inicial es compresión directa suave con gasa hemostática, disminuir tracción, exponer la confluencia sobre la VMS y controlar selectivamente con clip o sutura vascular fina 5-0, evitando clips ciegos que estenosen la VMS.",
                        },
                    },
                    {
                        "titulo": "Colectomía izquierda y sigmoidectomía: arteria mesentérica inferior y flexura",
                        "rotulos": [
                            "Ligadura alta vs. baja AMI",
                            "Arco de Riolano y Drummond",
                            "Flexura esplénica segura",
                            "Protección de estructuras",
                        ],
                        "puntos": [
                            "En tumores del colon descendente y sigmoides la disección se orienta sobre la arteria mesentérica inferior (AMI). La ligadura alta (1–2 cm distal a su origen aórtico, respetando fibras simpáticas del plexo hipogástrico superior) maximiza longitud y ganglios centrales; la ligadura baja preserva la arteria cólica izquierda para optimizar perfusión anastomótica en ancianos o arteriopatas.",
                            "Antes de realizar una ligadura alta en pacientes con ateroesclerosis avanzada o cirugía previa, confirma integridad de la arteria marginal de Drummond y del arco de Riolano, vías colaterales esenciales que nutren el colon izquierdo desde la arteria mesentérica superior hacia la anastomosis colorrectal.",
                            "La movilización sistemática de la flexura esplénica permite una anastomosis libre de tensión en resecciones sigmoides bajas o izquierdas. Implica dividir el ligamento esplenocólico sin traccionar la cápsula del bazo, entrar en la transcavidad de los epiplones sobre el borde pancreático inferior y ligar la vena mesentérica inferior inmediatamente junto al borde inferior del páncreas. La transección distal del sigmoides debe alcanzar siempre el recto superior sano donde confluyen las tenias para evitar dejar colon sigmoide residual mal irrigado o propenso a enfermedad diverticular.",
                            "Durante toda disección medial izquierda es obligatorio identificar y preservar el uréter izquierdo y los vasos gonadales corriendo medial a lateral sobre el músculo psoas, cubiertos por la fascia de Gerota intacta. El control de calidad vascular se complementa hoy con fluorescencia mediante verde de indocianina (ICG) antes de anastomosar.",
                        ],
                    },
                    {
                        "titulo": "Quimioterapia adyuvante: estadio II alto riesgo, estadio III y estudio IDEA",
                        "rotulos": [
                            "Estadio II y factor dMMR",
                            "Criterios de alto riesgo",
                            "Estadio III CAPOX/FOLFOX",
                            "Resultados de IDEA",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Integración de biología molecular (MSI/dMMR) y esquemas basados en oxaliplatino dentro de la adyuvancia del cáncer de colon.",
                        ),
                        "puntos": [
                            "En estadio I la resección quirúrgica es curativa y no requiere adyuvancia. En estadio II de bajo riesgo tampoco se recomienda quimioterapia rutinaria. Destaca que los tumores estadio II con dMMR/MSI-H poseen excelente pronóstico y no se benefician de fluoropirimidina en monoterapia (incluso podría resultar perjudicial), salvo casos seleccionados pT4.",
                            "Los criterios de alto riesgo en estadio II (NCCN/ESMO) incluyen tumor pT4, presentación con obstrucción o perforación, <12 ganglios analizados, invasión linfovascular o perineural, pobre diferenciación (en tumores competentes en MMR), márgenes cercanos/positivos, brote tumoral alto (Bd3) y CEA posoperatorio elevado. En ellos se valora fluoropirimidina o combinación con oxaliplatino.",
                            "Todo paciente con cáncer de colon estadio III (ganglios positivos) en condiciones funcionales adecuadas debe iniciar quimioterapia adyuvante idealmente dentro de las primeras 6 a 8 semanas posoperatorias mediante esquemas basados en oxaliplatino: CAPOX (capecitabina más oxaliplatino) o FOLFOX (5-fluorouracilo, leucovorín y oxaliplatino).",
                            "La colaboración internacional IDEA redefinió la duración adyuvante para reducir neuropatía periférica sensorial acumulativa por oxaliplatino: en estadio III de bajo riesgo (T1–T3 y N1), tres meses de CAPOX demostraron no inferioridad frente a seis meses con toxicidad marcadamente menor; en alto riesgo (T4 y/o N2) se recomiendan seis meses, especialmente al usar FOLFOX, individualizando siempre tolerancia clínica y preferencia del paciente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 61 años con cáncer de colon ascendente operado tiene reporte pT4aN2aM0 (5 de 26 ganglios positivos), MMR competente y excelente estado funcional. ¿Qué duración de adyuvancia basada en oxaliplatino recomiendas y qué factor determinaría reducir a tres meses si surgiera toxicidad?",
                            "respuesta": "Al tratarse de estadio III de alto riesgo (T4 y N2), se recomiendan seis meses de quimioterapia adyuvante con FOLFOX o CAPOX según los datos del análisis IDEA. Si desarrolla neuropatía sensitiva progresiva grado 2 o mayor, debe ajustarse o suspenderse tempranamente el oxaliplatino completando fluoropirimidina para preservar calidad de vida sin perder el beneficio principal.",
                        },
                    },
                    {
                        "titulo": "Obstrucción y perforación colónica: stent puente frente a cirugía de urgencia",
                        "rotulos": [
                            "Obstrucción derecha",
                            "Stent metálico puente",
                            "Hartmann vs. anastomosis",
                            "Perforación cecal diastásica",
                        ],
                        "puntos": [
                            "Aproximadamente 10–20 % de los cánceres de colon debutan con obstrucción aguda o perforación, asociándose a mayor morbimortalidad y peor sobrevida oncológica. En obstrucción derecha aguda con paciente estable y colon viable, la hemicolectomía derecha con anastomosis ileocólica primaria es el estándar; la ileostomía terminal se reserva para choque séptico.",
                            "En obstrucción izquierda sin peritonitis, isquemia ni sospecha de perforación, el stent metálico autoexpandible (SEMS) como puente a cirugía permite descompresión endoscópica, reanimación hidroelectrolítica y nutricional, colonoscopía y estadificación completas y colectomía laparoscópica electiva posterior en un solo tiempo con menor tasa de estomas y morbilidad temprana. Debe vigilarse el riesgo de migración, reobstrucción o perforación endoluminal (5–10 %) y evitarse en tumores rectales bajos cercanos al esfínter anal o cuando se prevé terapia antiangiogénica inmediata como bevacizumab.",
                            "Cuando no se dispone de stent, falla su colocación o existe peritonitis, perforación o inestabilidad, se requiere cirugía urgente. El procedimiento de Hartmann (resección con colostomía terminal) es la opción más segura ante choque, peritonitis fecal, desnutrición grave o alto riesgo anastomótico. La resección con anastomosis primaria (eventualmente con lavado e ileostomía derivativa) es factible en pacientes estables seleccionados.",
                            "Una válvula ileocecal competente provoca obstrucción en asa cerrada con dilatación progresiva del ciego (ley de Laplace: máxima tensión parietal en el segmento de mayor diámetro). Ante perforación diastásica o necrosis cecal concomitante a un tumor sigmoideo, resecar solo el sigmoides es insuficiente: se indica colectomía subtotal o total con ileorrectoanastomosis o ileostomía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 74 años con adenocarcinoma sigmoideo estenosante presenta abdomen distendido y dolor en fosa iliaca derecha; la TC muestra colon muy dilatado, ciego de 11.5 cm con neumatosis parietal y neumoperitoneo libre. ¿Qué operación realizas?",
                            "respuesta": "Laparotomía urgente por perforación/necrosis diastásica proximal del ciego en asa cerrada: se requiere colectomía subtotal/total resecando tanto el tumor sigmoideo como el ciego comprometido, habitualmente dejando ileostomía terminal (con cierre del muñón rectal) si hay peritonitis o inestabilidad hemodinámica.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estratificación adyuvante y conducta quirúrgica en cáncer de colon",
                    "columnas": ["Escenario", "Criterio clave", "Conducta recomendada"],
                    "filas": [
                        ["Estadio I / II bajo riesgo", "T1–T3N0 sin factores adversos", "Vigilancia sin quimioterapia adyuvante"],
                        ["Estadio II MSI-H / dMMR", "Deficiencia MMR confirmada", "No usar fluoropirimidina sola (salvo casos pT4 debatidos)"],
                        ["Estadio III bajo riesgo", "T1–T3 y N1 (1–3 ganglios)", "CAPOX por 3 meses (IDEA) o FOLFOX 3–6 meses"],
                        ["Estadio III alto riesgo", "T4 y/o N2 (≥4 ganglios)", "CAPOX o FOLFOX preferentemente por 6 meses"],
                        ["Obstrucción izq. estable", "Sin peritonitis ni isquemia", "Stent puente a cirugía electiva o resección seleccionada"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar quimioterapia con fluoropirimidina en monoterapia en un cáncer de colon estadio II con dMMR/MSI-H de bajo riesgo.",
                    "Traccionar bruscamente el mesocolon transverso durante una colectomía derecha sin visualizar el tronco gastrocólico de Henle.",
                    "Colocar un stent metálico autoexpandible en un paciente con signos de peritonitis, isquemia cecal o perforación colónica.",
                    "Resecar únicamente el tumor sigmoideo dejando un ciego necrótico o perforado por dilatación en asa cerrada.",
                    "Aceptar una muestra con menos de 12 ganglios evaluados sin considerarlo criterio de alto riesgo para estadificación y adyuvancia.",
                ],
                "perlas": [
                    "Todo adenocarcinoma de colon recién diagnosticado exige prueba universal MSI/MMR para tamizar síndrome de Lynch y guiar adyuvancia.",
                    "La escisión completa del mesocolon preserva íntegra la fascia visceral mesocólica y realiza ligadura vascular central en el origen arterial.",
                    "El tronco gastrocólico de Henle drena en la cara anterolateral derecha de la vena mesentérica superior sobre la cabeza pancreática.",
                    "En la colaboración IDEA, tres meses de CAPOX son no inferiores a seis meses en cáncer de colon estadio III T1–T3 N1.",
                    "La colonoscopía debe completarse antes de la cirugía o dentro de 3–6 meses tras resecar un tumor estenosante por riesgo sincrónico de 3–5 %.",
                    "Un ciego mayor de 9–12 cm con válvula ileocecal competente tiene alto riesgo de perforación diastásica según la ley de Laplace.",
                ],
            },
            "guion": {
                "entrada": "Comenzamos el bloque de coloproctología oncológica y cirugía pélvica de tercer año con cáncer de colon. Hoy conectaremos la estadificación anatómica y molecular, la disección embriológica con escisión completa del mesocolon, los matices vasculares del tronco de Henle y la arteria mesentérica inferior, las reglas actuales de adyuvancia y el rescate en obstrucción aguda.",
                "puentes": [
                    "Revisemos primero qué estudios basales y moleculares son obligatorios antes de llevar al paciente a quirófano.",
                    "Pasemos a la técnica de escisión completa del mesocolon y ligadura vascular central como estándar de calidad oncológica.",
                    "Acerquémonos a la anatomía crítica de la colectomía derecha y al manejo respetuoso del tronco gastrocólico de Henle.",
                    "Recorramos ahora el lado izquierdo: niveles de ligadura de la arteria mesentérica inferior y movilización segura de la flexura esplénica.",
                    "Entremos a la toma de decisiones de quimioterapia adyuvante según riesgo en estadio dos, estadio tres y el estudio IDEA.",
                    "Cerraremos con el escenario urgente de colon obstruido o perforado: cuándo elegir stent puente, Hartmann o colectomía subtotal.",
                ],
                "cierre": "Cuando operes un colon piensa en planos embriológicos limpios, en el tronco de Henle del lado derecho, en el uréter del lado izquierdo y en los doce ganglios mínimos que definen una estadificación honesta. Así ofreces la mayor probabilidad real de curación.",
            },
            "tarjetas": [
                card(1, "¿Qué estudios moleculares universales exige todo adenocarcinoma de colon recién diagnosticado según NCCN y ESMO?", "Inestabilidad microsatelital (MSI) o inmunohistoquímica de proteínas reparadoras MMR (MLH1, MSH2, MSH6, PMS2) para tamizar Lynch y orientar adyuvancia e inmunoterapia."),
                card(2, "En el TNM de colon (AJCC 8.ª edición), ¿qué representa la categoría ganglionar N1c?", "Depósitos tumorales subserosos, mesentéricos o en tejidos pericólicos no peritoneizados en ausencia de metástasis ganglionares regionales identificables."),
                card(3, "¿Cuál es la diferencia conceptual entre CME (escisión completa del mesocolon) y CVL (ligadura vascular central)?", "CME mantiene íntegra la fascia visceral mesocólica mediante disección embriológica aguda; CVL liga los vasos nutricios exactamente en su origen central para erradicar ganglios apicales."),
                card(4, "¿Qué venas confluyen clásicamente en el tronco gastrocólico de Henle y dónde drena?", "Vena gastroepiploica derecha, vena cólica superior derecha y vena pancreatoduodenal anterosuperior; drena en la cara anterolateral derecha de la vena mesentérica superior."),
                card(5, "¿Qué peligro técnico conlleva esqueletizar agresivamente el borde izquierdo de la arteria mesentérica superior en una colectomía derecha?", "Denervación del plexo autonómico mesentérico superior, causando diarrea acuosa posoperatoria crónica e intratable."),
                card(6, "¿Cuál es el beneficio principal y el principal cuidado al realizar ligadura alta de la arteria mesentérica inferior (AMI)?", "Aumenta longitud del colon para anastomosis baja y cosecha ganglionar central; debe realizarse 1–2 cm distal a la aorta para no lesionar el plexo hipogástrico superior."),
                card(7, "¿Qué arcos vasculares colaterales mantienen la perfusión del colon izquierdo tras la ligadura de la arteria mesentérica inferior?", "La arteria marginal de Drummond y, cuando está presente, la arcada de Riolano comunicando la arteria mesentérica superior con la izquierda."),
                card(8, "¿Cuántos ganglios linfáticos mínimos requiere una estadificación oncológica adecuada en cáncer de colon y qué ocurre si hay menos?", "Al menos 12 ganglios; una cosecha inferior se considera criterio de alto riesgo en estadio II por riesgo de subestadificación ganglionar."),
                card(9, "¿Por qué no se recomienda fluoropirimidina adyuvante en monoterapia en un cáncer de colon estadio II dMMR/MSI-H de bajo riesgo?", "Porque estos tumores tienen pronóstico intrínsecamente favorable y no obtienen beneficio de la monoterapia con fluoropirimidina, pudiendo incluso presentar daño."),
                card(10, "Según el análisis colaborativo IDEA, ¿en qué subgrupo de estadio III es no inferior dar 3 meses de CAPOX frente a 6 meses?", "En estadio III de bajo riesgo (T1–T3 y N1, con 1 a 3 ganglios positivos), reduciendo drásticamente la neuropatía periférica acumulativa por oxaliplatino."),
                card(11, "¿Cuándo está contraindicado colocar un stent metálico autoexpandible (SEMS) como puente a cirugía en obstrucción izquierda?", "Ante signos de peritonitis, perforación, inestabilidad hemodinámica, isquemia colónica o tumores muy bajos cercanos al aparato esfinteriano."),
                card(12, "Si un tumor sigmoideo obstructivo provoca perforación diastásica del ciego, ¿qué extensión de resección se requiere?", "Colectomía subtotal o total para extirpar simultáneamente el tumor distal y el ciego comprometido, habitualmente con ileostomía terminal si existe peritonitis."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 58 años es diagnosticada con adenocarcinoma de colon ascendente cT3N0M0. ¿Cuál de las siguientes evaluaciones preoperatorias es obligatoria antes de considerar su plan quirúrgico y oncológico completo?",
                    [
                        ("Tomografía de tórax, abdomen y pelvis, CEA basal, colonoscopía completa y estudio universal MSI/MMR", True, "Constituye el estándar completo para estadificación a distancia, vigilancia futura, descarte de lesiones sincrónicas y tamizaje molecular."),
                        ("Únicamente radiografía de tórax y ultrasonido abdominal sin antígeno carcinoembrionario", False, "La radiografía y el ultrasonido tienen baja sensibilidad para metástasis pequeñas y no sustituyen la tomografía contrastada."),
                        ("PET-TC rutinario con 18F-FDG en lugar de colonoscopía completa", False, "El PET-TC no es estándar en cáncer de colon localizado y jamás sustituye la colonoscopía completa para descartar tumores sincrónicos."),
                        ("Diferir cualquier estudio de inestabilidad microsatelital hasta que ocurra recurrencia metastásica", False, "Las guías actuales exigen evaluación universal MSI/MMR desde el diagnóstico inicial en todos los casos."),
                    ],
                ),
                preg(
                    2,
                    "Durante una hemicolectomía derecha laparoscópica con técnica CME/CVL se origina una hemorragia venosa profusa en la cara anterior de la cabeza pancreática justo al ligar las ramas cólicas superiores. ¿Cuál es la estructura más probablemente lesionada?",
                    [
                        ("Vena mesentérica inferior junto al ligamento de Treitz", False, "La vena mesentérica inferior discurre en el lado izquierdo bajo la cola pancreática, lejos de la colectomía derecha."),
                        ("Tronco gastrocólico de Henle que confluye hacia la vena mesentérica superior", True, "La tracción excesiva desgarra con frecuencia el tronco de Henle o la vena cólica superior derecha sobre la cara anterolateral derecha de la VMS."),
                        ("Vena iliaca común derecha bajo la fascia de Gerota", False, "Se ubica en el retroperitoneo pélvico profundo, no frente a la cabeza pancreática."),
                        ("Vena esplénica distal en el hilio del bazo", False, "Está situada en el cuadrante superior izquierdo y no interviene en la disección del ángulo hepático."),
                    ],
                ),
                preg(
                    3,
                    "Un hombre de 66 años tiene un adenocarcinoma de colon transverso medio-proximal. ¿Cuál es la estrategia de resección vascular oncológica más apropiada?",
                    [
                        ("Resección segmentaria en cuña conservando toda la arcada cólica media", False, "No cumple los principios de CME/CVL ni logra adecuada linfadenectomía central."),
                        ("Colectomía izquierda estándar con ligadura de la arteria mesentérica inferior", False, "No abarca el territorio linfático drenado por los vasos cólicos medios del transverso proximal."),
                        ("Hemicolectomía derecha extendida con ligadura central de la arteria y vena cólicas medias en su origen", True, "Asegura márgenes longitudinales amplios y cosecha ganglionar central de las ramas derecha e izquierda de la cólica media."),
                        ("Resección endoscópica mucosa en fragmentos sin linfadenectomía", False, "Solo aplica a lesiones mucosas seleccionadas sin sospecha de invasión submucosa profunda ni riesgo ganglionar."),
                    ],
                ),
                preg(
                    4,
                    "En una sigmoidectomía laparoscópica por cáncer decides realizar ligadura alta de la arteria mesentérica inferior. ¿A qué distancia del origen aórtico debes colocar la ligadura para proteger los nervios autonómicos?",
                    [
                        ("Al ras de la adventicia aórtica anterior para incluir tejido preaórtico", False, "La disección al ras de la aorta lesiona el plexo hipogástrico superior causando disfunción eyaculatoria y autonómica."),
                        ("Dentro del canal inguinal izquierdo siguiendo el ligamento redondo", False, "Carece de relación anatómica con el origen de la arteria mesentérica inferior."),
                        ("Distal a la segunda arteria sigmoidea conservando únicamente la rectal superior", False, "Eso corresponde a una ligadura muy periférica insuficiente para cáncer de sigmoides con enfoque central."),
                        ("Aproximadamente 1 a 2 cm distal a su origen en la aorta preservando el plexo hipogástrico superior", True, "Garantiza erradicación de ganglios centrales respetando las fibras simpáticas que cruzan por delante de la aorta."),
                    ],
                ),
                preg(
                    5,
                    "Patología reporta adenocarcinoma de colon sigmoide pT3N0M0 (estadio II), bien diferenciado, 19 ganglios negativos, sin invasión linfovascular ni perineural, bordes libres y pérdida de MLH1/PMS2 (MSI-H/dMMR). ¿Cuál es la recomendación adyuvante?",
                    [
                        ("Vigilancia oncológica sin fluoropirimidina en monoterapia", True, "El estadio II de bajo riesgo con dMMR/MSI-H tiene pronóstico excelente y no obtiene beneficio de fluoropirimidina adyuvante."),
                        ("FOLFOX por 6 meses de manera obligatoria", False, "No hay indicación de oxaliplatino en estadio II sin factores adversos de alto riesgo y con fenotipo dMMR."),
                        ("Quimiorradioterapia pélvica concurrente con mitomicina C", False, "La radioterapia con mitomicina C es estándar en carcinoma escamoso anal, no en colon sigmoide."),
                        ("Capecitabina oral en monoterapia por 6 meses para compensar la MSI-H", False, "La monoterapia con fluoropirimidina resulta ineficaz e incluso potencialmente perjudicial en tumores dMMR estadio II."),
                    ],
                ),
                preg(
                    6,
                    "Un paciente de 59 años presenta cáncer de colon ascendente pT3N1bM0 (2 de 24 ganglios positivos, estadio III de bajo riesgo) con excelente estado funcional. Según el estudio IDEA, ¿qué esquema adyuvante ofrece eficacia comparable con menor neuropatía?",
                    [
                        ("Cirugía sola sin ningún esquema sistémico", False, "Todo estadio III en paciente apto requiere quimioterapia adyuvante basada en oxaliplatino para mejorar supervivencia."),
                        ("CAPOX durante 3 meses", True, "En el subgrupo estadio III T1–T3 N1, 3 meses de CAPOX fueron no inferiores a 6 meses con significativamente menor neuropatía periférica."),
                        ("Radioterapia externa abdominal total por 5 semanas", False, "No es parte del estándar adyuvante del cáncer de colon estadio III."),
                        ("Imatinib oral diario durante 3 años", False, "Imatinib se utiliza en tumores GIST, no en adenocarcinoma de colon."),
                    ],
                ),
                preg(
                    7,
                    "Un varón de 68 años sin peritonitis ni perforación en la TC consulta por obstrucción colónica izquierda completa secundaria a adenocarcinoma sigmoideo estenosante; se encuentra hemodinámicamente estable. ¿Cuál es una estrategia validada que reduce estomas?",
                    [
                        ("Antibióticos orales y dieta líquida indefinida en domicilio", False, "Conlleva altísimo riesgo de perforación cecal y muerte por obstrucción mecánica completa."),
                        ("Operar de inmediato cerrando el cabo proximal sin resecar el tumor", False, "Un simple cierre no descomprime la obstrucción ni trata la neoplasia."),
                        ("Stent metálico autoexpandible (SEMS) endoscópico como puente a colectomía electiva", True, "Permite descompresión segura, optimización preoperatoria, estadificación completa y mayor tasa de anastomosis primaria laparoscópica."),
                        ("Iniciar bevacizumab de inmediato para reducir la masa obstructiva", False, "Bevacizumab conlleva alto riesgo de perforación colónica en tumores obstructivos y no descomprime la urgencia."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál de los siguientes hallazgos en la pieza operatoria de un cáncer de colon estadio II (pT3N0M0, MMR competente) clasifica al tumor como de alto riesgo para valorar quimioterapia adyuvante?",
                    [
                        ("Resección de 22 ganglios linfáticos negativos", False, "Una cosecha ≥12 ganglios refleja cirugía de alta calidad y es un factor favorable, no adverso."),
                        ("Ausencia de invasión linfovascular y perineural", False, "La ausencia de invasión vascular y neural constituye un dato de bajo riesgo."),
                        ("Tumor bien diferenciado con margen longitudinal de 8 cm", False, "Son características favorables de bajo riesgo."),
                        ("Presentación clínica con obstrucción aguda o menos de 12 ganglios examinados", True, "Junto con pT4, perforación, ILV/IPN, alto grado y márgenes cercanos, definen el estadio II de alto riesgo."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "De la obstrucción sigmoidea a la decisión adyuvante IDEA",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 67 años con dolor abdominal cólico, falta de evacuación de gases por 48 horas y distensión marcada. Signos vitales estables (PA 126/78 mmHg, FC 86 lpm, afebril). La TC muestra tumor estenosante en sigmoides con dilatación proximal, ciego de 7.5 cm sin neumatosis ni líquido libre y sin metástasis. ¿Qué estrategia eliges?",
                        "opciones": [
                            {"t": "Indicar preparación intestinal oral intensa con polietilenglicol y repetir colonoscopía", "ok": False, "ir": "n1", "fb": "Peligroso: la preparación oral en obstrucción completa aumenta presión intraluminal y riesgo de perforación cecal."},
                            {"t": "Colocar stent metálico autoexpandible como puente a cirugía electiva tras reanimación (si el centro cuenta con endoscopía avanzada)", "ok": True, "ir": "n2", "fb": "Excelente decisión: al estar estable, sin peritonitis ni dilatación cecal crítica, el puente con stent permite descompresión y cirugía laparoscópica electiva."},
                            {"t": "Realizar colostomía lateral derecha y egresar sin planificar resección oncológica", "ok": False, "ir": "n1", "fb": "Insuficiente como estrategia definitiva en un paciente buen candidato quirúrgico con enfermedad resecable."},
                        ],
                    },
                    "n2": {
                        "texto": "El stent descomprime eficazmente el colon. Completas estadificación (CEA normal, sin metástasis) y 14 días después realizas sigmoidectomía laparoscópica. ¿Qué principio técnico asegura calidad oncológica y perfusión?",
                        "opciones": [
                            {"t": "Disección mesocólica íntegra, ligadura central de AMI respetando plexo hipogástrico, uréter izquierdo identificado y verificación de perfusión con ICG/prueba neumática", "ok": True, "ir": "n3", "fb": "Técnica R3 impecable: combinas radicalidad CME/CVL, protección autonómica/ureteral y comprobación de seguridad anastomótica."},
                            {"t": "Seccionar únicamente el segmento tumoral dejando el mesocolon adyacente y sin identificar el uréter", "ok": False, "ir": "n2", "fb": "Compromete radicalidad ganglionar y eleva el riesgo de lesión ureteral intraoperatoria."},
                            {"t": "Forzar anastomosis bajo tensión sin movilizar flexura esplénica ni verificar perfusión", "ok": False, "ir": "n2", "fb": "La tensión y la hipoperfusión son causas directas de fuga anastomótica catastrófica."},
                        ],
                    },
                    "n3": {
                        "texto": "Patología reporta adenocarcinoma pT3N1bM0 (2 de 21 ganglios positivos), márgenes libres, MMR competente. El paciente tiene buen estado funcional y desea minimizar neuropatía. ¿Qué adyuvancia indicas?",
                        "opciones": [
                            {"t": "Ninguna quimioterapia porque los márgenes están libres", "ok": False, "ir": "n3", "fb": "Incorrecto: es estadio III (N1b) con claro beneficio de supervivencia al recibir quimioterapia basada en oxaliplatino."},
                            {"t": "CAPOX adyuvante por 3 meses según los resultados de la colaboración IDEA para estadio III de bajo riesgo (T1–T3 N1)", "ok": True, "ir": "fin", "fb": "Decisión exacta: logras eficacia equivalente a 6 meses con significativamente menor neuropatía periférica acumulativa."},
                            {"t": "Quimiorradioterapia pélvica con mitomicina C", "ok": False, "ir": "n3", "fb": "Corresponde al carcinoma escamoso anal, no al adenocarcinoma de colon sigmoide."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Integraste descompresión puente con stent, sigmoidectomía oncológica segura y adyuvancia IDEA de 3 meses en estadio III de bajo riesgo.",
                    },
                },
            },
            "guias": [
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Colon Cancer", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
                {"nombre": "ESMO — Localised Colon Cancer: Clinical Practice Guidelines", "anio": 2020, "url": "https://www.esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-gastrointestinal-cancers"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Management of Colon Cancer", "anio": 2022, "url": "https://fascrs.org/"},
                {"nombre": "WSES — Guidelines on Colon and Rectal Cancer Emergencies", "anio": 2018, "url": "https://www.wses.org.uk/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b3-cancer-recto-tnt-tme",
            "numero": 2,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Cáncer de recto",
            "subtitulo": "RM pélvica de alta resolución, terapia neoadyuvante total (RAPIDO, PRODIGE 23, OPRA), Watch-and-Wait, escisión total del mesorrecto (TME), LAR vs. RAP e ICG",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Resonancia magnética pélvica (MRF/CRM y EMVI), terapia neoadyuvante total, estrategia Watch-and-Wait, plano santo de Heald con preservación autonómica y LAR vs. RAP",
            "preguntaInicial": "Un varón de 56 años presenta adenocarcinoma de recto bajo a 4 cm del margen anal, cT3cN1 con fascia mesorrectal amenazada e invasión vascular extramural positiva en la RM pélvica: ¿qué protocolo de terapia neoadyuvante total priorizas, cómo verificas una respuesta clínica completa para Watch-and-Wait y qué principios rigen la TME en el plano santo de Heald?",
            "resumen": {
                "intro": "El cáncer de recto dejó de abordarse con cirugía de primera línea para convertirse en un paradigma de oncología multidisciplinaria de precisión. La resonancia magnética pélvica de alta resolución guía el riesgo individual, la terapia neoadyuvante total (TNT) consolida control local y sistémico abriendo la puerta a preservación orgánica (Watch-and-Wait), y la escisión total del mesorrecto (TME) en el plano santo de Heald sigue siendo la piedra angular curativa.",
                "secciones": [
                    {
                        "titulo": "Estadificación por resonancia magnética pélvica de alta resolución",
                        "rotulos": [
                            "Altura y estadio cT/cN",
                            "Fascia mesorrectal (CRM)",
                            "Invasión vascular EMVI",
                            "Ganglios laterales y dMMR",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b3-svg-cancer-recto",
                            "Mapa estratégico del cáncer de recto: RM pélvica, TNT, Watch-and-Wait, plano santo de Heald y elección LAR frente a RAP.",
                        ),
                        "puntos": [
                            "La RM pélvica en cortes T2 finos perpendiculares al eje tumoral es el estudio obligatorio para estadificar el recto medio y bajo. Mide la distancia exacta al margen anal y al anillo anorrectal, y clasifica cT3 en subgrupos (T3a <1 mm, T3b 1–5 mm, T3c 5–15 mm, T3d >15 mm más allá de la muscular propia) frente a T4a (peritoneo) y T4b (órganos vecinos o elevadores).",
                            "La fascia mesorrectal define el margen de resección circunferencial (CRM) previsto. Un CRM se considera amenazado o afectado cuando el borde tumoral invasivo, un ganglio maligno o un depósito tumoral se encuentran a ≤1 mm de la fascia mesorrectal; en recto bajo evalúa además la invasión del plano interesfintérico y el músculo elevador del ano.",
                            "La invasión vascular extramural (EMVI) visible en RM como vasos perirrectales expandidos con señal tumoral intermedia constituye uno de los predictores más potentes de metástasis hepáticas o pulmonares y recaída local. Los ganglios regionales se califican combinando morfología (borde irregular, señal heterogénea, redondez) y no únicamente su tamaño.",
                            "Los ganglios pélvicos laterales (ilíacos internos y obturadores) merecen reporte específico: un eje corto ≥7 mm basal o persistencia ≥4–6 mm tras neoadyuvancia amerita considerar refuerzo de radioterapia y disección ganglionar lateral selectiva. Además, igual que en colon, el perfil MSI/dMMR universal permite ofrecer inmunoterapia neoadyuvante anti-PD-1 en casos localmente avanzados seleccionados con tasas históricas extraordinarias de respuesta clínica completa y potencial preservación orgánica sin radioterapia ni cirugía.",
                        ],
                    },
                    {
                        "titulo": "Terapia neoadyuvante total (TNT): RAPIDO, PRODIGE 23 y OPRA",
                        "rotulos": [
                            "Fundamento de la TNT",
                            "Ensayo RAPIDO",
                            "Ensayo PRODIGE 23",
                            "Ensayo OPRA",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Integración de terapia neoadyuvante total e inmunoterapia en subgrupos moleculares para optimizar control sistémico y preservación orgánica.",
                        ),
                        "puntos": [
                            "La terapia neoadyuvante total (TNT) administra tanto la radioterapia como la quimioterapia sistémica completa antes de la cirugía en cáncer de recto localmente avanzado (cT3–T4, cN+, EMVI+ o MRF amenazada). Frente al esquema clásico posoperatorio, mejora adherencia sistémica, erradica micrometástasis tempranas y aumenta significativamente la respuesta patológica completa (ypT0N0).",
                            "El ensayo RAPIDO comparó radioterapia de curso corto (5×5 Gy) seguida de quimioterapia de consolidación (CAPOX o FOLFOX) frente a quimiorradioterapia larga convencional. Demostró menor falla relacionada con la enfermedad y casi duplicó la respuesta patológica completa (~28 % vs. 14 %); sin embargo, el seguimiento a cinco años detectó una tasa discretamente mayor de recaída locorregional en el brazo experimental.",
                            "El ensayo PRODIGE 23 empleó inducción intensiva con seis ciclos de mFOLFIRINOX seguida de quimiorradioterapia larga, TME y adyuvancia breve. Consiguió duplicar la respuesta patológica completa (~28 % vs. 12 %) y mostró ventajas consistentes en supervivencia libre de enfermedad, supervivencia libre de metástasis y supervivencia global a largo plazo, siendo preferido en pacientes jóvenes con carga sistémica alta; requiere seleccionar adecuadamente reserva cardiopulmonar y estado funcional para tolerar irinotecán y oxaliplatino sin retrasar la radioterapia.",
                            "El ensayo OPRA comparó TNT de inducción frente a TNT de consolidación (quimiorradioterapia primero y después FOLFOX/CAPOX) permitiendo preservación orgánica ante respuesta completa. La consolidación alcanzó mayor supervivencia libre de TME (~53–54 % vs. ~39–41 % a cinco años) sin comprometer la supervivencia libre de enfermedad ni global, favoreciendo consolidación cuando se busca preservar el recto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 49 años con buen estado funcional tiene un adenocarcinoma de recto medio cT3cN2 con EMVI positiva, y un paciente distinto de 62 años con recto bajo a 3 cm prioriza preservar el esfínter evitando una colostomía definitiva. ¿Qué estrategias TNT representan mejor cada prioridad?",
                            "respuesta": "En el paciente joven con alta carga ganglionar y EMVI positiva, un esquema de inducción intensivo tipo PRODIGE 23 (mFOLFIRINOX + quimiorradioterapia) prioriza el control sistémico y supervivencia. En el paciente con tumor bajo enfocado en preservación orgánica, una TNT de consolidación tipo OPRA ofrece la mayor probabilidad de respuesta clínica completa sostenida y evitar TME.",
                        },
                    },
                    {
                        "titulo": "Estrategia Watch-and-Wait en respuesta clínica completa",
                        "rotulos": [
                            "Trípode diagnóstico cCR",
                            "Casi completa (nCR)",
                            "Protocolo de vigilancia",
                            "Rescate en regrowth",
                        ],
                        "puntos": [
                            "La estrategia Watch-and-Wait (manejo no operatorio) constituye una alternativa aceptada en centros especializados para pacientes con respuesta clínica completa (cCR) sostenida tras TNT. Evita la morbilidad quirúrgica, el estoma permanente y el síndrome de resección anterior baja, pero exige consentimiento informado estricto y compromiso absoluto con el seguimiento.",
                            "La cCR se define de forma concordante mediante tres herramientas complementarias: tacto rectal (mucosa lisa sin masa, rigidez ni ulceración), endoscopía de alta definición (cicatriz blanca plana, telangiectasias finas, sin nódulos ni úlceras residuales) y RM pélvica (fibrosis oscura homogénea en T2, ausencia de restricción en difusión y desaparición de ganglios sospechosos).",
                            "Cuando se identifica una respuesta casi completa (pequeña úlcera superficial o discreta fibrosis irregular sin masa franca en paciente con regresión rápida), puede reevaluarse en 6–12 semanas tras el final de la TNT antes de indicar cirugía definitiva, evitando resecciones apresuradas si el tumor sigue reduciéndose.",
                            "La vigilancia es intensiva: tacto rectal, rectosigmoidoscopía y CEA cada 3 meses los primeros dos años (con RM pélvica cada 3–6 meses), espaciándose semestralmente del tercer al quinto año. Aproximadamente 25–30 % presentan recrecimiento local (sobre todo dentro de 24 meses), pero la mayoría son rescatables con TME de salvamento sin pérdida significativa de supervivencia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años con adenocarcinoma de recto medio completa TNT de consolidación; ocho semanas después el tacto no palpa induración pero la endoscopía muestra una pequeña erosión plana superficial de 4 mm en regresión clara y la RM reporta marcada disminución tumoral sin ganglios sospechosos. ¿Qué decides?",
                            "respuesta": "Se trata de una respuesta clínica casi completa (nCR). Dado que continúa en regresión y no hay masa palpable ni adenopatías, es apropiado reevaluar mediante tacto, endoscopía y RM en 6 a 12 semanas para definir si alcanza respuesta clínica completa apta para Watch-and-Wait o si requiere TME sin perder seguridad oncológica.",
                        },
                    },
                    {
                        "titulo": "Escisión total del mesorrecto (TME) y preservación autonómica pélvica",
                        "rotulos": [
                            "Plano santo de Heald",
                            "Calidad Quirke",
                            "Nervios autonómicos",
                            "Fascia de Denonvilliers",
                        ],
                        "puntos": [
                            "La escisión total del mesorrecto (TME) introducida por Bill Heald consiste en disecar bajo visión directa y de forma cortante el plano areolar avascular («plano santo») situado entre la fascia propia visceral del mesorrecto y la fascia parietal presacra/endopélvica, resecando intacto el paquete ganglionar y los depósitos tumorales hasta el nivel de los elevadores.",
                            "En el recto alto (>10–12 cm) es suficiente la escisión mesorrectal específica del tumor (TSME) descendiendo al menos 5 cm distal a la lesión. El patólogo evalúa la integridad de la pieza mediante la escala de Quirke (completa/mesorrectal, casi completa o incompleta); un plano completo minimiza drásticamente las recurrencias locorregionales.",
                            "La preservación nerviosa pélvica protege calidad de vida urinaria y sexual: identificar el plexo hipogástrico superior delante de la aorta/promontorio y ambos nervios hipogástricos bilaterales (su lesión simpática provoca eyaculación retrógrada), y mantener la disección medial a los nervios esplácnicos pélvicos o erectores (raíces parasimpáticas S2–S4; su lesión causa disfunción eréctil y retención urinaria). En el plano posterior debes respetar la fascia de Waldeyer que recubre el plexo venoso presacro para prevenir hemorragia presacra masiva de muy difícil control, especialmente al operar pelvis irradiadas o reintervenidas.",
                            "En la cara anterior masculina la disección suele situarse por delante de la fascia de Denonvilliers únicamente si el tumor es anterior o amenaza ese plano; en tumores posteriores o laterales es preferible conservarla intacta para reducir lesión de los haces neurovasculares cavernosos adyacentes a las vesículas seminales y próstata.",
                        ],
                    },
                    {
                        "titulo": "Resección anterior baja (LAR) frente a resección abdominoperineal (RAP)",
                        "rotulos": [
                            "Indicación de LAR",
                            "Ileostomía derivativa",
                            "RAP y ELAPE",
                            "Cierre perineal complejo",
                        ],
                        "puntos": [
                            "La resección anterior baja (LAR) con preservación esfinteriana se indica cuando el tumor respeta el complejo esfinteriano externo y el elevador del ano, permite obtener margen distal negativo y el paciente posee continencia basal adecuada para tolerar una anastomosis colorrectal baja o coloanal (manual o mecánica).",
                            "La ileostomía en asa derivativa temporal se construye de forma selectiva —pero habitual— en anastomosis ultrabajas (<5 cm del margen anal), varones con pelvis estrecha, antecedente de radioterapia/TNT, mal estado nutricional o uso de esteroides. Aunque no elimina completamente la fuga anastomótica, mitiga de manera sustancial sus consecuencias sépticas y la necesidad de relaparotomía urgente.",
                            "La resección abdominoperineal (RAP) se reserva para tumores que invaden el esfínter externo o músculo elevador del ano, o cuando la resección R0 impediría una reconstrucción funcional segura. En casos invasivos bajos se prefiere la técnica extralevadora cilíndrica (ELAPE), frecuentemente completando la fase perineal en decúbito prono (técnica de Holm) para exposición directa del plano anterior y evitando el estrechamiento en «cintura» sobre los elevadores, lo que reduce perforación tumoral y CRM positivo.",
                            "Tras una RAP extralevadora en pelvis irradiada el defecto perineal suele ser amplio y propenso a dehiscencia e infección crónica. Cuando el cierre primario conlleva tensión excesiva, se recomienda reconstrucción mediante colgajo miocutáneo (recto abdominal vertical o gracilis) o malla biológica para rellenar espacio muerto, mejorar cicatrización y prevenir hernia perineal sintomática.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una disección anterior de recto medio por tumor posterior T3b en un varón de 53 años, ¿cómo manejas la fascia de Denonvilliers y por qué decides agregar una ileostomía en asa derivativa al finalizar la anastomosis a 4.5 cm del margen anal?",
                            "respuesta": "Al ser un tumor posterior sin amenaza anterior, se diseca por detrás de la fascia de Denonvilliers para proteger las ramas neurovasculares erectiles y la uretra/vesículas seminales. Se agrega ileostomía derivativa temporal por tratarse de una anastomosis ultrabaja (<5 cm) en varón con pelvis estrecha tras neoadyuvancia, con fin de atenuar la morbilidad séptica ante una eventual fuga.",
                        },
                    },
                    {
                        "titulo": "Márgenes patológicos, prueba neumática e indocianina (ICG)",
                        "rotulos": [
                            "Margen distal y CRM",
                            "Donas completas",
                            "Prueba neumática",
                            "Fluorescencia con ICG",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Seguridad mecánica, integridad anastomótica y control vascular para prevenir fugas en resección anterior baja.",
                        ),
                        "puntos": [
                            "En recto medio y bajo tras neoadyuvancia se acepta habitualmente un margen distal mural negativo de 1 a 2 cm (o ≥1 cm en tumores bien diferenciados sin diseminación distal extensa) gracias a la menor propagación intramural frente a la mesorrectal. El margen circunferencial patológico (CRM) se considera positivo cuando existe tumor ≤1 mm de la fascia mesorrectal.",
                            "Tras realizar la anastomosis colorrectal circular con doble engrapado es indispensable inspeccionar ambas donas tisulares confirmando que sean anillos completos e intactos de espesor total. Un defecto incompleto obliga a revisar minuciosamente la anastomosis o reforzarla mediante sutura transanal/abdominal y considerar derivación protectora.",
                            "La prueba neumática (hidroneumática) consiste en irrigar la pelvis con solución salina tibia, ocluir suavemente el colon proximal a la anastomosis e insuflar aire por rectoscopía/sonda rectal observando ausencia total de burbujas. Si hay fuga aérea inmediata se identifica el defecto para reparación dirigida (o reconstrucción anastomótica) con ileostomía derivativa.",
                            "La angiografía por fluorescencia con verde de indocianina (ICG) evalúa objetivamente la microperfusión arterial de los cabos colónico y rectal antes de disparar la engrapadora circular, administrando un bolo intravenoso estándar (aproximadamente 0.1–0.2 mg/kg o 5–10 mg) y valorando captación homogénea en menos de 45–60 segundos mediante cámara de infrarrojo cercano. Diversos estudios y metaanálisis muestran que modificar el nivel de transección según ICG reduce el riesgo de isquemia marginal y fuga anastomótica en resecciones rectales bajas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación de los ensayos pivote de terapia neoadyuvante total (TNT) en recto",
                    "columnas": ["Ensayo", "Esquema experimental", "Aporte clínico principal"],
                    "filas": [
                        ["RAPIDO", "5×5 Gy corto + consolidación CAPOX/FOLFOX", "Mayor respuesta patológica completa (~28 %) y menor falla a distancia; vigilar ligera alza de recaída local"],
                        ["PRODIGE 23", "Inducción mFOLFIRINOX + QRT larga + adyuvancia", "Mejora sobrevida libre de enfermedad, libre de metástasis y global"],
                        ["OPRA", "QRT larga antes o después de FOLFOX/CAPOX", "Consolidación logra mayor preservación orgánica (libre de TME ~53–54 %)"],
                        ["Watch-and-Wait", "Sin cirugía tras cCR (tacto + endoscopía + RM)", "Evita estoma/LARS; exige vigilancia trimestral estrecha (años 1–2)"],
                    ],
                },
                "banderas_rojas": [
                    "Llevar a cirugía electiva un cáncer de recto medio o bajo sin estadificación previa por RM pélvica de alta resolución.",
                    "Ofrecer estrategia Watch-and-Wait a un paciente sin concordancia en los tres pilares (tacto, endoscopía y RM) o sin adherencia al seguimiento.",
                    "Confundir el plano santo de Heald y rasgar la fascia propia mesorrectal, aumentando drásticamente la recaída pélvica.",
                    "Indicar LAR en un tumor que invade el elevador del ano o el esfínter anal externo comprometiéndolo para un margen negativo.",
                    "Omitir la prueba neumática o la inspección de donas en una anastomosis colorrectal baja antes de cerrar la cavidad.",
                ],
                "perlas": [
                    "En RM pélvica un CRM se considera amenazado o positivo cuando tumor, ganglio maligno o depósito están a ≤1 mm de la fascia mesorrectal.",
                    "La invasión vascular extramural (EMVI) es uno de los predictores más potentes de diseminación metastásica hepática y pulmonar.",
                    "Según el ensayo OPRA, la TNT de consolidación logra mayor preservación orgánica que la de inducción sin sacrificar supervivencia.",
                    "La lesión simpática del plexo hipogástrico provoca eyaculación retrógrada; la parasimpática de nervios erectores causa disfunción eréctil y atonía vesical.",
                    "La ileostomía derivativa no evita todas las fugas rectales, pero reduce gravemente la sepsis pélvica y la necesidad de reintervención urgente.",
                    "La técnica RAP extralevadora evita el estrechamiento en cintura sobre los elevadores y reduce perforación tumoral intraoperatoria.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al segundo tema del bloque: cáncer de recto. Veremos cómo la resonancia magnética pélvica de alta resolución dicta el riesgo, qué aportaron los ensayos RAPIDO, PRODIGE veintitrés y OPRA a la terapia neoadyuvante total, cuándo es seguro ofrecer observación vigilada Watch and Wait y los detalles finos del plano santo de Heald.",
                "puentes": [
                    "Iniciemos con los cinco datos que debes leer siempre en una resonancia magnética pélvica de alta resolución.",
                    "Comparemos ahora la lógica y resultados de los tres grandes ensayos de terapia neoadyuvante total.",
                    "Revisemos los criterios estrictos de respuesta clínica completa que hacen segura la estrategia Watch and Wait.",
                    "Entremos al quirófano pélvico para recorrer el plano santo de Heald y la preservación de los nervios hipogástricos y erectores.",
                    "Analicemos cuándo conservar el esfínter mediante resección anterior baja y cuándo elegir amputación abdominoperineal extralevadora.",
                    "Cerraremos con las comprobaciones obligatorias de márgenes, donas, prueba neumática e indocianina antes de concluir la operación.",
                ],
                "cierre": "En cáncer de recto la curación nace en el comité multidisciplinario y se confirma milímetro a milímetro en el plano avascular de Heald: respeta la fascia mesorrectal, cuida los nervios pélvicos y nunca omitas probar la anastomosis antes de salir de quirófano.",
            },
            "tarjetas": [
                card(1, "En RM pélvica de alta resolución, ¿a partir de qué distancia a la fascia mesorrectal se considera amenazado el CRM?", "Cuando el borde tumoral invasivo, un ganglio maligno o un depósito tumoral se sitúan a ≤1 mm de la fascia mesorrectal."),
                card(2, "¿Qué significa EMVI positiva en la RM pélvica de cáncer de recto y cuál es su impacto pronóstico?", "Invasión vascular extramural (tumor dentro de venas perirrectales); predice un riesgo marcadamente elevado de metástasis a distancia y recaída local."),
                card(3, "¿Qué diferencia secuencial existe entre el ensayo RAPIDO y el ensayo PRODIGE 23 en TNT?", "RAPIDO usa radioterapia corta (5×5 Gy) seguida de quimioterapia de consolidación; PRODIGE 23 usa mFOLFIRINOX de inducción seguido de quimiorradioterapia larga."),
                card(4, "Según el seguimiento a 5 años del ensayo OPRA, ¿qué secuencia TNT ofrece mayor tasa de preservación orgánica sin TME?", "La TNT de consolidación (quimiorradioterapia larga primero, seguida de FOLFOX/CAPOX), logrando ~53–54 % libre de TME frente a ~39–41 % con inducción."),
                card(5, "¿Cuáles son los tres pilares obligatorios para declarar una respuesta clínica completa (cCR) apta para Watch-and-Wait?", "Tacto rectal normal/liso, endoscopía con cicatriz blanca plana sin úlcera ni nódulos y RM pélvica sin restricción en difusión ni ganglios sospechosos."),
                card(6, "¿En qué ventana de tiempo ocurre la mayoría de los recrecimientos locales en Watch-and-Wait y cómo suelen tratarse?", "Durante los primeros 2 años de seguimiento; la mayoría son rescatables mediante TME de salvamento cuando la vigilancia trimestral es estricta."),
                card(7, "¿Qué separa exactamente el plano santo de Heald durante la escisión total del mesorrecto (TME)?", "La fascia propia visceral del mesorrecto respecto de la fascia parietal presacra/endopélvica, preservando íntegro el drenaje linfático mesorrectal."),
                card(8, "¿Qué secuela funcional produce lesionar el plexo hipogástrico superior frente a los nervios esplácnicos pélvicos (erectores S2–S4)?", "La lesión simpática hipogástrica genera eyaculación retrógrada; la parasimpática de nervios erectores causa disfunción eréctil y disfunción vesical/retención."),
                card(9, "¿Qué objetivo busca la ileostomía en asa derivativa temporal en una resección anterior baja (<5 cm)?", "No previene totalmente la aparición de fuga anastomótica, pero reduce significativamente la gravedad séptica pélvica y la necesidad de relaparotomía urgente."),
                card(10, "¿Qué ventaja oncológica aporta la resección abdominoperineal extralevadora (ELAPE) sobre la RAP clásica?", "Evita el estrechamiento en «cintura» a nivel de los elevadores del ano, disminuyendo perforación intraoperatoria del tumor y margen circunferencial positivo."),
                card(11, "¿Cuál es el margen distal mural habitualmente aceptado en recto medio/bajo tras neoadyuvancia?", "Un margen distal negativo de 1 a 2 cm (incluso ≥1 cm en tumores seleccionados bien diferenciados), junto con CRM negativo >1 mm."),
                card(12, "¿Qué evalúan respectivamente la prueba neumática y la angiografía con verde de indocianina (ICG) al final de una LAR?", "La prueba neumática verifica estanqueidad mecánica sin fuga aérea; la ICG valora microperfusión arterial real de ambos cabos antes o durante la anastomosis."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una RM pélvica basal de un varón de 60 años reporta adenocarcinoma de recto medio a 7 cm del margen anal, cT3c, un depósito tumoral a 0.6 mm de la fascia mesorrectal y EMVI positiva. ¿Cómo interpretas el riesgo locorregional y sistémico?",
                    [
                        ("Riesgo bajo apto para excisión transanal local sin neoadyuvancia", False, "Totalmente contraindicado en un tumor cT3c con CRM amenazado y EMVI positiva."),
                        ("CRM amenazado (≤1 mm) y alto riesgo metastásico por EMVI, candidato prioritario a TNT", True, "Cumple criterios claros de alto riesgo tanto local (CRM ≤1 mm) como sistémico (EMVI+) que indican terapia neoadyuvante total."),
                        ("Solo amerita colectomía derecha por probable drenaje mesentérico superior", False, "El recto medio drena hacia vasos mesentéricos inferiores/rectales superiores y pélvicos laterales."),
                        ("El reporte de 0.6 mm es normal porque el límite amenazado es de 0.1 mm", False, "El umbral universal aceptado para CRM amenazado/positivo es ≤1 mm de la fascia mesorrectal."),
                    ],
                ),
                preg(
                    2,
                    "En el ensayo aleatorizado PRODIGE 23 para cáncer de recto localmente avanzado, ¿qué intervención neoadyuvante demostró duplicar la respuesta patológica completa y mejorar la supervivencia global a largo plazo?",
                    [
                        ("Radioterapia sola de 10 Gy sin quimioterapia", False, "Es insuficiente para control locorregional y sistémico en recto localmente avanzado."),
                        ("Resección anterior baja inmediata seguida de inmunoterapia con imatinib", False, "Imatinib es específico para GIST, no para adenocarcinoma rectal."),
                        ("Seis ciclos de mFOLFIRINOX de inducción seguidos de quimiorradioterapia larga antes de la TME", True, "Fue exactamente el brazo experimental de PRODIGE 23 que mejoró supervivencia libre de enfermedad, metástasis y global."),
                        ("Únicamente tres semanas de capecitabina oral sin radioterapia pélvica", False, "No representa el protocolo validado de PRODIGE 23."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente de 55 años con cáncer de recto bajo concluye TNT de consolidación. En la reevaluación se encuentra: tacto rectal sin induración, cicatriz blanca lisa en rectoscopía sin úlcera y RM pélvica con fibrosis oscura homogénea T2 sin difusión restringida ni ganglios sospechosos. ¿Qué opción es válida si acepta seguimiento estricto?",
                    [
                        ("Ingresar a protocolo estructurado de Watch-and-Wait con vigilancia trimestral los primeros dos años", True, "Cumple concordancia total en los tres pilares diagnósticos para respuesta clínica completa (cCR)."),
                        ("Alta definitiva del hospital con colonoscopía hasta dentro de 10 años", False, "Omite el seguimiento intensivo indispensable para detectar oportunamente recrecimiento local rescatable."),
                        ("Realizar obligatoriamente resección abdominoperineal extralevadora al día siguiente", False, "No es obligatoria ante cCR confirmada si la paciente elige preservación orgánica informada."),
                        ("Aplicar ablación con radiofrecuencia transanal semanal a la cicatriz sana", False, "No tiene indicación sobre una cicatriz fibrosa sin evidencia tumoral."),
                    ],
                ),
                preg(
                    4,
                    "Un paciente varón de 51 años refiere imposibilidad de lograr eyaculación anterógrada seis meses después de una resección anterior baja con ligadura alta de la AMI, manteniendo erecciones conservadas y micción normal. ¿Qué estructura nerviosa se lesionó con mayor probabilidad?",
                    [
                        ("Nervios esplácnicos pélvicos parasimpáticos S2–S4", False, "Su daño suele provocar disfunción eréctil y retención o atonía vesical."),
                        ("Nervio pudendo dentro del canal de Alcock", False, "Se relaciona con sensibilidad perineal y función del esfínter anal externo."),
                        ("Tronco simpático cervical superior", False, "No tiene ninguna relación anatómica con la cirugía pélvica colorrectal."),
                        ("Plexo hipogástrico superior o nervios hipogástricos (fibras simpáticas)", True, "Las fibras simpáticas preganglionares controlan la emisión y cierre del cuello vesical; su lesión causa eyaculación retrógrada."),
                    ],
                ),
                preg(
                    5,
                    "¿En qué situación anatómica es preferible indicar una resección abdominoperineal extralevadora (ELAPE) en lugar de una resección anterior baja?",
                    [
                        ("Adenocarcinoma de recto alto a 14 cm del margen anal cT2N0", False, "Se trata mediante resección anterior con escisión mesorrectal específica de 5 cm distal."),
                        ("Tumor de recto bajo que invade directamente el músculo elevador del ano o el esfínter anal externo", True, "Cuando no es posible preservar el aparato esfinteriano logrando R0, ELAPE evita la cintura quirúrgica y reduce CRM positivo."),
                        ("Respuesta clínica completa sostenida tras TNT en paciente adherente", False, "Es candidata a Watch-and-Wait bajo vigilancia estrecha, no a amputación esfinteriana."),
                        ("Pólipo adenomatoso benigno de 1 cm en recto medio", False, "Debe extirparse endoscópicamente o por vía transanal, jamás con RAP."),
                    ],
                ),
                preg(
                    6,
                    "Al evaluar los resultados tardíos a 5 años del ensayo RAPIDO frente a quimiorradioterapia larga convencional, ¿qué hallazgo relevante matizó sus excelentes resultados sistémicos y de respuesta completa?",
                    [
                        ("Una tasa discretamente mayor de recaída locorregional en el brazo de radioterapia de curso corto + consolidación", True, "Este hallazgo subraya seleccionar cuidadosamente qué tumores de muy alto riesgo local reciben curso corto frente a larga duración."),
                        ("Desaparición total del riesgo de neuropatía por oxaliplatino", False, "La quimioterapia de consolidación con oxaliplatino mantiene riesgo de neuropatía periférica."),
                        ("Imposibilidad de realizar laparoscopía tras radioterapia corta", False, "La cirugía mínimamente invasiva sigue siendo factible en manos entrenadas."),
                        ("Ausencia absoluta de diferencia en la respuesta patológica completa", False, "RAPIDO prácticamente duplicó la tasa de respuesta patológica completa (~28 % vs. ~14 %)."),
                    ],
                ),
                preg(
                    7,
                    "Al construir una anastomosis colorrectal circular a 4 cm del margen anal en un varón irradiado, la prueba neumática demuestra salida franca de burbujas en la cara lateral izquierda de la anastomosis. ¿Cuál es la conducta intraoperatoria adecuada?",
                    [
                        ("Cerrar la pared abdominal sin modificar nada y retirar la sonda nasogástrica", False, "Dejar una fuga mecánica comprobada intraoperatoriamente garantiza sepsis pélvica grave."),
                        ("Administrar únicamente una dosis extra de cefazolina y confiar en la cicatrización", False, "El antibiótico jamás sella un defecto mecánico abierto de la anastomosis."),
                        ("Reparar con sutura el defecto (o rehacer la anastomosis si es amplio), repetir la prueba confirmando ausencia de fuga y construir ileostomía derivativa", True, "Resuelve el fallo técnico antes de abandonar quirófano y protege al paciente frente a sepsis posoperatoria."),
                        ("Solicitar una resonancia magnética tres semanas después antes de decidir", False, "La fuga intraoperatoria se corrige en el mismo acto quirúrgico."),
                    ],
                ),
                preg(
                    8,
                    "Un paciente de 44 años con adenocarcinoma de recto medio localmente avanzado presenta pérdida nuclear de MSH2/MSH6 (MSI-H/dMMR) en la biopsia diagnóstica inicial. ¿Qué consideración terapéutica moderna debe discutirse en comité multidisciplinario?",
                    [
                        ("Omitir cualquier tratamiento sistémico y realizar excisión local transanal inmediata", False, "Un tumor localmente avanzado requiere manejo sistémico dirigido antes de evaluar cirugía."),
                        ("Valorar inmunoterapia neoadyuvante anti-PD-1 dentro de protocolos/guías actuales por las altísimas tasas de respuesta completa", True, "Los tumores rectales dMMR/MSI-H exhiben sensibilidad extraordinaria al bloqueo anti-PD-1, logrando respuestas clínicas completas muy elevadas."),
                        ("Indicar dosis doble de mitomicina C por vía intraperitoneal", False, "La mitomicina C corresponde al carcinoma escamoso anal."),
                        ("Realizar obligatoriamente quimioterapia con irinotecán en dosis baja semanal de por vida", False, "No es el estándar molecular en tumores rectales dMMR."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Recto bajo localmente avanzado: RM, TNT y decisión en quirófano",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 58 años con adenocarcinoma de recto bajo a 4.5 cm del margen anal (biopsia MMR competente), sin metástasis en TC. La RM pélvica muestra cT3cN1, borde tumoral a 0.8 mm de la fascia mesorrectal, sin invasión del esfínter externo ni de elevadores, y EMVI positiva. ¿Cuál es el primer paso correcto?",
                        "opciones": [
                            {"t": "Programar resección anterior baja inmediata sin neoadyuvancia", "ok": False, "ir": "n1", "fb": "Error oncológico: con CRM amenazado (0.8 mm) y EMVI+, operar de inicio dispara el riesgo de margen positivo y recaída."},
                            {"t": "Presentar en comité multidisciplinario e iniciar terapia neoadyuvante total (TNT) antes de reevaluar respuesta", "ok": True, "ir": "n2", "fb": "Excelente: la TNT atiende el alto riesgo local y sistémico y abre la opción de respuesta completa."},
                            {"t": "Realizar protocolo de Nigro con mitomicina C porque está cerca del ano", "ok": False, "ir": "n1", "fb": "El protocolo de Nigro es exclusivo del carcinoma escamoso anal, no del adenocarcinoma rectal."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras concluir TNT de consolidación, la RM pélvica, endoscopía y tacto muestran regresión parcial notable pero persiste una úlcera indurada de 1.2 cm con restricción en difusión (respuesta incompleta), sin invadir esfínteres ni elevadores. ¿Qué conducta corresponde?",
                        "opciones": [
                            {"t": "Indicar Watch-and-Wait pese a la úlcera residual con difusión positiva", "ok": False, "ir": "n2", "fb": "Contraindicado: no cumple criterios de cCR y dejar enfermedad residual viable compromete la curación."},
                            {"t": "Programar resección anterior baja con TME en el plano santo de Heald preservando nervios pélvicos", "ok": True, "ir": "n3", "fb": "Conducta exacta: la enfermedad residual respetando el complejo esfinteriano se cura mediante TME anatómica."},
                            {"t": "Aplicar quimioterapia oral paliativa definitiva sin opción quirúrgica", "ok": False, "ir": "n2", "fb": "Injustificado en un paciente curable sin metástasis a distancia."},
                        ],
                    },
                    "n3": {
                        "texto": "Durante la cirugía obtienes un plano mesorrectal íntegro, realizas angiografía ICG ajustando el cabo colónico con excelente perfusión y anastomosis circular a 4 cm del margen anal. Las donas están completas y la prueba neumática es negativa. ¿Qué cierre recomiendas?",
                        "opciones": [
                            {"t": "Considerar ileostomía en asa derivativa temporal dada la anastomosis ultrabaja en varón posradioterapia", "ok": True, "ir": "fin", "fb": "Decisión prudente y estándar: mitiga consecuencias sépticas graves ante una eventual fuga rectal baja."},
                            {"t": "Realizar necesariamente colostomía terminal permanente desmontando la anastomosis sana", "ok": False, "ir": "n3", "fb": "Innecesario cuando la anastomosis está sana, bien perfundida y con prueba negativa."},
                            {"t": "Dejar una sonda de Foley transanastomótica a permanencia durante 30 días", "ok": False, "ir": "n3", "fb": "No sustituye la protección fecal derivativa y puede causar decúbito sobre la línea de grapas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste RM de alta resolución, TNT, descarte riguroso de Watch-and-Wait ante enfermedad residual y TME segura con derivación protectora.",
                    },
                },
            },
            "guias": [
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Rectal Cancer", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Management of Rectal Cancer: 2023 Supplement", "anio": 2024, "url": "https://fascrs.org/"},
                {"nombre": "ESMO — Rectal Cancer: Clinical Practice Guidelines for Diagnosis, Treatment and Follow-up", "anio": 2017, "url": "https://www.esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-gastrointestinal-cancers"},
                {"nombre": "ESCP — Consensus Guidance on Rectal Cancer & Watch-and-Wait", "anio": 2022, "url": "https://www.escp.eu.com/guidelines"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b3-complicaciones-colorrectal",
            "numero": 3,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Manejo de complicaciones en cirugía colorrectal",
            "subtitulo": "Fuga anastomótica (proteína C reactiva, ISREC A/B/C, EndoVAC), lesión ureteral por tercio, estenosis, sangrado anastomótico y síndrome LARS",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo diagnóstico y terapéutico de fuga anastomótica (ISREC A/B/C), reparación de lesión ureteral por tercio anatómico y manejo escalonado del síndrome LARS",
            "preguntaInicial": "Un paciente de 63 años en día 4 posoperatorio de resección anterior baja presenta taquicardia de 112 lpm, febrícula y proteína C reactiva de 218 mg/L: ¿cómo confirmas y clasificas la fuga anastomótica según ISREC, cuándo eliges drenaje percutáneo/EndoVAC frente a Hartmann y cómo reparas una lesión ureteral distal inadvertida?",
            "resumen": {
                "intro": "El nivel de un cirujano colorrectal de tercer año se demuestra tanto en la prevención intraoperatoria como en el reconocimiento temprano y rescate escalonado de las complicaciones mayores. La fuga anastomótica, la lesión ureteral, la estenosis, el sangrado precoz y el síndrome de resección anterior baja exigen algoritmos estructurados basados en estabilidad clínica, anatomía precisa y preservación funcional.",
                "secciones": [
                    {
                        "titulo": "Fuga anastomótica: factores de riesgo y vigilancia con proteína C reactiva",
                        "rotulos": [
                            "Factores modificables",
                            "Signos de alarma sutiles",
                            "Proteína C reactiva día 3–4",
                            "TC con contraste rectal",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b3-svg-complicaciones-colorrectal",
                            "Algoritmo clínico-quirúrgico ante fuga anastomótica, lesión ureteral, estenosis, sangrado y síndrome LARS.",
                        ),
                        "puntos": [
                            "La incidencia de fuga anastomótica oscila entre 1–3 % en resecciones ileocólicas y hasta 5–15 % en anastomosis colorrectales bajas. Sus factores de riesgo principales incluyen sexo masculino, pelvis estrecha, altura anastomótica (<5 cm), radioterapia pélvica previa, uso de esteroides o inmunosupresores, desnutrición con hipoalbuminemia (<3.5 g/dL), tabaquismo activo, obesidad, clasificación ASA ≥3, transfusión intraoperatoria, tensión mecánica y perfusión inadecuada del cabo colónico. La prehabilitación nutricional, el cese tabáquico previo, la profilaxis antibiótica oral y sistémica combinada con preparación mecánica selectiva y evitar antiinflamatorios no esteroideos reducen su incidencia.",
                            "Las manifestaciones iniciales suelen ser sutiles mucho antes de aparecer peritonitis franca: taquicardia sostenida >100–110 lpm, febrícula persistente, íleo prolongado, incapacidad para progresar dieta, oliguria, deterioro del estado general o cambio turbio/fecaloide del gasto de drenajes pélvicos. Minimizar estos signos retrasa el rescate e incrementa la mortalidad.",
                            "La determinación seriada de proteína C reactiva (en particular los días posoperatorios 3 y 4) constituye la herramienta de cribado mejor validada: valores bajos (<100–120 mg/L) poseen un valor predictivo negativo superior al 95–97 % para descartar complicaciones sépticas mayores y respaldar un egreso seguro dentro de protocolos de recuperación acelerada; una trayectoria ascendente, ausencia de descenso fisiológico o cifra sostenida >150 mg/L obligan a investigar activamente incluso con exploración abdominal discreta.",
                            "En el paciente hemodinámicamente estable, el estudio diagnóstico de elección es la tomografía abdominopélvica con contraste intravenoso y contraste hidrosoluble rectal administrado suavemente. Permite identificar extravasación extraluminal, colecciones hidroaéreas perianastomóticas, gas libre tardío fuera del esperado en el posoperatorio inmediato y trayectos fistulosos, además de planificar drenaje percutáneo guiado con precisión anatómica. Un paciente en choque séptico jamás se demora en radiología: pasa directo a quirófano tras estabilización inicial.",
                        ],
                    },
                    {
                        "titulo": "Clasificación ISREC y tratamiento según estabilidad hemodinámica",
                        "rotulos": [
                            "ISREC grados A, B y C",
                            "Drenaje y EndoVAC",
                            "Rescate con estoma",
                            "Desmontaje y Hartmann",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Control temprano de foco y reanimación dirigida en la sepsis pélvica secundaria a fuga anastomótica colorrectal.",
                        ),
                        "puntos": [
                            "El grupo internacional ISREC clasifica la fuga anastomótica rectal por su impacto terapéutico: Grado A (hallazgo radiológico asintomático sin cambios en el manejo), Grado B (requiere intervención terapéutica activa pero sin relaparotomía: antibióticos, drenaje percutáneo o endoluminal) y Grado C (requiere intervención quirúrgica formal mediante relaparotomía o laparoscopía).",
                            "En pacientes estables con fuga contenida sin peritonitis difusa (grado B), se inicia ayuno con soporte nutricional dirigido, antibióticos intravenosos de amplio espectro con cobertura para bacilos gramnegativos entéricos y anaerobios (como piperacilina-tazobactam o cefalosporina de tercera generación más metronidazol) y drenaje percutáneo guiado por tomografía. En anastomosis bajas seleccionadas con cavidad presacra accesible, la terapia endoluminal de presión negativa (EndoVAC), recambiada cada 3 a 4 días hasta lograr granulación limpia y colapso de la cavidad, acelera la cicatrización y logra tasas elevadas de salvamento anastomótico evitando un estoma definitivo.",
                            "En pacientes con peritonitis localizada o progresión sin necrosis del cabo ni dehiscencia masiva (grado C seleccionado), la laparoscopía o laparotomía temprana para lavado exhaustivo, drenajes dirigidos e ileostomía en asa derivativa permite controlar la sepsis conservando la continuidad en casos seleccionados de menor severidad.",
                            "Ante choque séptico, peritonitis fecal difusa, isquemia del cabo colónico o dehiscencia amplia (>1/3–1/2 de la circunferencia), la regla de oro es desmontar la anastomosis y realizar un procedimiento de Hartmann (colostomía terminal con cierre del muñón rectal). Nunca intentes resuturar o reanastomosar en un abdomen séptico e inflamado.",
                        ],
                        "ejercicio": {
                            "pregunta": "En el día 5 posoperatorio de una LAR sin estoma, un varón de 64 años presenta FC 128 lpm, PA 82/50 mmHg, lactato 5.2 mmol/L y abdomen en tabla con defensa difusa. ¿Qué grado ISREC corresponde y cuál es tu conducta inmediata?",
                            "respuesta": "Corresponde a fuga anastomótica ISREC grado C con choque séptico y peritonitis difusa. Se inicia reanimación con cristaloides, vasopresor si precisa, antibióticos IV inmediatos y traslado directo a quirófano sin perder tiempo en tomografía para desmontaje anastomótico, lavado peritoneal y procedimiento de Hartmann.",
                        },
                    },
                    {
                        "titulo": "Lesión ureteral intraoperatoria: prevención y reparación por tercio",
                        "rotulos": [
                            "Sitios de mayor riesgo",
                            "Prevención y detección",
                            "Tercio superior y medio",
                            "Tercio distal: Boari/psoas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Reconocimiento estructurado de deterioro multiorgánico ante sepsis abdominal grave o urinoma infectado posoperatorio.",
                        ),
                        "puntos": [
                            "La lesión ureteral ocurre en 0.3–1.5 % de las cirugías colorrectales, especialmente en disección izquierda sobre el promontorio/origen de la AMI, enfermedad diverticular complicada, tumores T4, pelvis irradiada y reoperaciones. Los sitios vulnerables clásicos son el cruce sobre los vasos ilíacos comunes y la entrada medial a la vejiga en el plano lateral rectal.",
                            "La prevención clave es la visualización directa identificando el uréter peristáltico medial a los vasos gonadales sobre el psoas. Los catéteres ureterales profilácticos (o iluminados) no eliminan por completo la lesión, pero aumentan notablemente su reconocimiento intraoperatorio inmediato en pelvis hostiles. Ante sospecha, confirma con azul de metileno o índigo carmín intravenoso; en lesiones advertidas tardíamente en el posoperatorio con urinoma o hidronefrosis séptica, prioriza derivación con nefrostomía percutánea o catéter ureteral y pospón la reconstrucción definitiva hasta resolver la inflamación aguda.",
                            "Toda lesión reconocida en quirófano debe repararse primariamente respetando principios urológicos estrictos: desbridamiento de tejido desvitalizado (sobre todo tras daño térmico por energía), movilización sin comprometer vascularización adventicial, espatulación de cabos, sutura absorbible fina monofilamento (4-0 o 5-0) sin tensión sobre catéter doble J y drenaje cerrado retroperitoneal.",
                            "La técnica depende del tercio afectado y la longitud del defecto tras el desbridamiento: en el tercio superior o medio con defecto corto (<2–3 cm) se realiza ureteroureterostomía término-terminal espatulada sin tensión; cuando el defecto es demasiado largo en el tercio medio puede requerirse transureteroureterostomía o interposición ileal por urología. En el tercio distal cercano a la vejiga se indica reimplante ureteroneocistostomía; si existe tensión moderada (5–10 cm) se añade fijación vesical al tendón del psoas (psoas hitch) y en defectos extensos (10–15 cm) se construye un colgajo tubularizado de Boari. En pacientes in extremis se aplica control de daños con ligadura o drenaje y nefrostomía percutánea diferida.",
                        ],
                    },
                    {
                        "titulo": "Estenosis anastomótica: exclusión oncológica y dilatación graduada",
                        "rotulos": [
                            "Etiología multifactorial",
                            "Descartar recurrencia",
                            "Dilatación escalonada",
                            "Resección refractaria",
                        ],
                        "puntos": [
                            "La estenosis anastomótica aparece en 3–20 % de las resecciones colorrectales, predominando en anastomosis bajas con engrapadora circular de pequeño diámetro, antecedente de fuga subclínica, radioterapia pélvica previa o isquemia relativa del cabo. Se manifiesta con pujo, heces acintadas, distensión progresiva o cuadros suboclusivos.",
                            "Una regla oncológica invariable es biopsiar siempre cualquier estenosis anastomótica antes de iniciar manipulaciones mecánicas o declarar origen benigno fibrótico, incluso cuando el aspecto parezca liso, para descartar oportunamente una recurrencia tumoral local.",
                            "Las estenosis benignas cortas o membranosas se tratan inicialmente de forma conservadora: dilatación digital suave o bujías de Hegar en ubicaciones rectales muy bajas accesibles, o dilatación endoscópica con balón neumático graduado (frecuentemente en dos a tres sesiones progresivas vigilando siempre signos de perforación). Las membranas muy fibrosas o excéntricas menores de 1 cm responden también a estricturoplastia radial endoscópica cuidadosa o incisión dirigida en múltiples cuadrantes; en cambio, las estenosis tubulares largas (>2 cm) con fibrosis actínica severa rara vez responden de manera definitiva a dilatación aislada.",
                            "La cirugía de rehacer la anastomosis se reserva exclusivamente para estenosis largas, refractarias a múltiples sesiones endoscópicas o acompañadas de fístula crónica compleja, evaluando siempre antes continencia anal, comorbilidad y riesgo de requerir derivación definitiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Diez meses después de una resección anterior baja por cáncer de recto, un paciente acude por heces acintadas y el tacto detecta un anillo anastomótico estenótico de 7 mm. ¿Qué paso diagnóstico es innegociable antes de iniciar dilatación con bujías o balón?",
                            "respuesta": "Tomar biopsia dirigida del anillo estenótico para descartar recurrencia tumoral local. Ninguna estenosis anastomótica posoncológica debe asumirse como meramente fibrótica ni dilatarse de forma forzada antes de confirmar ausencia histológica de malignidad.",
                        },
                    },
                    {
                        "titulo": "Sangrado anastomótico temprano: manejo conservador frente a rescate",
                        "rotulos": [
                            "Presentación clínica",
                            "Enfoque conservador inicial",
                            "Endoscopía cuidadosa",
                            "Embolización o cirugía",
                        ],
                        "puntos": [
                            "La hemorragia digestiva baja proveniente de la línea de grapas anastomótica ocurre habitualmente en las primeras 24 a 72 horas posoperatorias (1–5 %). Suele expresarse con rectorragia rutilante o coágulos frescos y rara vez amenaza la vida, aunque exige vigilancia hemodinámica seriada.",
                            "La mayoría de los sangrados leves o moderados ceden espontáneamente: la primera línea incluye ayuno, monitorización horaria de signos vitales y hemoglobina, reversión dirigida de anticoagulantes (vitamina K, complejo protrombínico o antídotos específicos según el fármaco) y corrección de trombocitopenia o coagulopatía, junto con transfusión restrictiva (Hb <7 g/dL en pacientes estables sin isquemia miocárdica ni hemorragia activa incontrolable).",
                            "Si la hemorragia persiste o genera caída hematimétrica significativa en un paciente estabilizable, se indica endoscopía o rectoscopía terapéutica cautelosa utilizando dióxido de carbono con mínima insuflación para no distender ni romper la anastomosis recién creada. Los clips hemostáticos son preferibles a la coagulación térmica profunda sobre la línea de grapas. La inyección de adrenalina diluida puede servir de coadyuvante temporal para visualizar el vaso sangrante antes de colocar el clip definitivo.",
                            "La angioembolización arterial superselectiva (considerando su riesgo bajo pero real de isquemia marginal y estenosis tardía) o la reintervención quirúrgica con revisión o refuerzo de la anastomosis se reservan exclusivamente para sangrado arterial refractario, choque hemodinámico o sospecha concomitante de perforación o dehiscencia anastomótica.",
                        ],
                    },
                    {
                        "titulo": "Síndrome de resección anterior baja (LARS): escala y rehabilitación",
                        "rotulos": [
                            "Fisiopatología y riesgo",
                            "Escala validada LARS",
                            "Escalonamiento médico",
                            "Irrigación y SNM",
                        ],
                        "puntos": [
                            "Hasta 50–80 % de los pacientes sometidos a LAR experimentan algún grado de síndrome de resección anterior baja (LARS mayor en 30–40 %). Surge por pérdida de reservorio y compliancia rectal, lesión neural parcial e hiperactividad motora colónica, agravándose con anastomosis ultrabajas, radioterapia/TNT previa y antecedente de fuga anastomótica. Las anastomosis rectales bajas en pelvis irradiada muestran mucho mayor riesgo de fuga (5–15 %) que las resecciones derechas (1–3 %) por menor irrigación colateral y fibrosis actínica.",
                            "Sus síntomas cardinales incluyen urgencia defecatoria, fragmentación o «clustering» (múltiples evacuaciones en pocos minutos), incontinencia para gases o heces líquidas y sensación de evacuación incompleta. La escala LARS (0–42 puntos) estratifica el impacto: sin LARS (0–20), LARS menor (21–29) y LARS mayor (30–42).",
                            "El manejo es escalonado y multimodal: educación dietética (fibra soluble como psyllium para dar consistencia al bolo fecal y reducción de cafeína, lactosa e irritantes), fármacos reguladores (loperamida titulada desde dosis bajas antes de las comidas, quelantes de ácidos biliares y ocasionalmente antagonistas 5-HT3 para urgencia refractaria), además de rehabilitación estructurada de piso pélvico y biofeedback. Antes de atribuir todo deterioro tardío únicamente a LARS funcional, descarta siempre estenosis anastomótica, fístula o recurrencia tumoral local.",
                            "En pacientes con LARS mayor refractario al tratamiento conservador, la irrigación transanal diaria (TAI) demuestra alta eficacia mejorando calidad de vida, vaciamiento programado y control social. Como pasos avanzados seleccionados se considera neuromodulación sacra (SNM) y, en fracaso incapacitante extremo, colostomía terminal definitiva consensuada que suele devolver autonomía cotidiana y reducir aislamiento social severo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una resección sigmoidea por tumor T4 irradiado seccionas accidentalmente el uréter izquierdo a 3.5 cm de la unión ureterovesical. ¿Qué reparación eliges y qué elementos técnicos son obligatorios?",
                            "respuesta": "Al tratarse de un defecto distal cercano a la vejiga, se realiza reimplante ureteroneocistostomía (asociado a fijación vesical al psoas —psoas hitch— si existe tensión). Debe espatularse el uréter sano desbridado, suturar sin tensión con monofilamento absorbible 4-0/5-0 sobre catéter doble J y dejar drenaje retroperitoneal cerrado.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación ISREC de fuga anastomótica rectal y decisión terapéutica",
                    "columnas": ["Grado / Situación", "Criterio diagnóstico", "Manejo de elección"],
                    "filas": [
                        ["ISREC Grado A", "Fuga radiológica asintomática", "Observación clínica; no modifica tratamiento"],
                        ["ISREC Grado B", "Estable, requiere acción sin cirugía", "Antibióticos IV, drenaje percutáneo o EndoVAC"],
                        ["ISREC Grado C estable", "Requiere cirugía, sin necrosis extensa", "Laparoscopía/lavado, drenaje e ileostomía derivativa"],
                        ["ISREC Grado C choque", "Peritonitis fecal o isquemia del cabo", "Desmontaje anastomótico y procedimiento de Hartmann"],
                    ],
                },
                "banderas_rojas": [
                    "Egresar a un paciente con proteína C reactiva ascendente o >150 mg/L en el día 3–4 posoperatorio sin descartar fuga anastomótica.",
                    "Retrasar una laparotomía urgente por pedir tomografía en un paciente con fuga anastomótica en choque séptico.",
                    "Intentar reanastomosar o cerrar primariamente una dehiscencia amplia en presencia de peritonitis fecal o isquemia del cabo.",
                    "Dilatar una estenosis anastomótica posquirúrgica sin haber tomado previamente biopsia para descartar recurrencia tumoral.",
                    "Insuflar agresivamente con aire ambiente durante una endoscopía temprana por sangrado de línea de grapas.",
                ],
                "perlas": [
                    "Una proteína C reactiva <100–120 mg/L en días posoperatorios 3–4 posee valor predictivo negativo >95 % para fuga mayor.",
                    "En fuga rectal baja contenida, la terapia EndoVAC endoluminal favorece la granulación presacra y aumenta el salvamento del esfínter.",
                    "La reparación ureteral siempre exige desbridar daño térmico, espatulación, anastomosis sin tensión sobre doble J y drenaje cerrado.",
                    "El psoas hitch cubre defectos ureterales distales de 5–10 cm; el colgajo vesical de Boari alcanza hasta 10–15 cm.",
                    "La escala LARS clasifica disfunción grave desde 30 puntos (sobre 42); la irrigación transanal es una herramienta clave en casos refractarios.",
                    "En sangrado anastomótico temprano refractario, los clips endoscópicos con insuflación mínima de dióxido de carbono evitan daño térmico transmural.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema abordamos el rescate de complicaciones mayores en cirugía colorrectal. Revisaremos cómo sospechar pronto una fuga anastomótica con proteína ce reactiva, su clasificación ISREC y uso de EndoVAC, cómo reparar lesiones ureterales por tercio, y el manejo de estenosis, sangrado y síndrome de resección anterior baja.",
                "puentes": [
                    "Empecemos con la vigilancia posoperatoria temprana y el papel exacto de la proteína ce reactiva en los días tres y cuatro.",
                    "Pasemos a la clasificación ISREC grados A, B y C para decidir entre antibiótico con drenaje, EndoVAC o procedimiento de Hartmann.",
                    "Revisemos la prevención de lesiones ureterales en pelvis compleja y la técnica reparadora precisa según el tercio afectado.",
                    "Abordemos ahora la estenosis anastomótica y la regla obligatoria de biopsiar antes de dilatar.",
                    "Veamos el enfoque prudente del sangrado temprano de la línea de grapas evitando romper la anastomosis reciente.",
                    "Cerraremos con el síndrome de resección anterior baja, su escala LARS y el papel de la irrigación transanal.",
                ],
                "cierre": "Reconocer a tiempo una taquicardia sutil o una proteína ce reactiva elevada cambia radicalmente el pronóstico de tu paciente. Ante la duda, estudia rápido; ante la sepsis franca, controla el foco sin demora y con criterio seguro.",
            },
            "tarjetas": [
                card(1, "¿Qué valor tiene una proteína C reactiva baja (<100–120 mg/L) en los días posoperatorios 3 y 4 tras cirugía colorrectal?", "Altísimo valor predictivo negativo (>95–97 %) para descartar fuga anastomótica o complicación séptica mayor, respaldando egreso temprano seguro."),
                card(2, "¿Cuál es el estudio de imagen más sensible y específico para diagnosticar fuga anastomótica en un paciente hemodinámicamente estable?", "La tomografía abdominopélvica con contraste intravenoso y contraste hidrosoluble rectal administrado suavemente."),
                card(3, "Según la clasificación ISREC, ¿cómo se diferencian las fugas anastomóticas rectales grados A, B y C?", "Grado A: radiológica sin cambio terapéutico. Grado B: requiere manejo activo sin relaparotomía (antibiótico, drenaje, EndoVAC). Grado C: requiere intervención quirúrgica."),
                card(4, "¿Qué terapia endoluminal resulta especialmente útil en fugas rectales bajas contenidas sin peritonitis difusa (ISREC B)?", "La terapia de presión negativa endoluminal (EndoVAC / Endo-SPONGE), que evacua la cavidad presacra y promueve granulación preservando la anastomosis."),
                card(5, "¿Cuándo debe desmontarse una anastomosis colorrectal realizando un procedimiento de Hartmann en lugar de intentar repararla?", "Ante choque séptico, peritonitis fecal difusa, isquemia o necrosis del cabo colónico o dehiscencia amplia (>1/3–1/2 de la circunferencia)."),
                card(6, "¿Dónde se localiza anatómicamente el uréter al iniciar la disección medial en una colectomía izquierda o sigmoidectomía?", "Retroperitonealmente sobre el músculo psoas, medial a los vasos gonadales, cruzando por delante de los vasos ilíacos comunes bajo la fascia de Gerota."),
                card(7, "¿Qué técnica de reparación corresponde a una lesión ureteral limpia de 2 cm en el tercio medio comparada con un defecto distal de 8 cm?", "Tercio medio corto: ureteroureterostomía término-terminal espatulada sobre doble J. Defecto distal de 8 cm: reimplante vesical con fijación al psoas (psoas hitch)."),
                card(8, "¿En qué consiste el colgajo de Boari y cuándo se emplea en cirugía reconstructiva ureteral?", "Un colgajo tubularizado de la pared vesical que permite salvar defectos extensos del uréter distal/medio (hasta 10–15 cm) sin tensión."),
                card(9, "¿Qué estudio es obligatorio antes de dilatar una estenosis anastomótica posquirúrgica en cirugía colorrectal oncológica?", "Biopsia de la estenosis para descartar recurrencia tumoral local antes de considerarla benigna fibrótica."),
                card(10, "¿Qué gas y método hemostático se prefieren al realizar una endoscopía por sangrado temprano refractario de línea de grapas?", "Mínima insuflación con dióxido de carbono (absorción rápida) y clips hemostáticos selectivos, evitando electrocoagulación térmica profunda."),
                card(11, "¿Qué rangos numéricos define la escala validada LARS (0–42 puntos) tras una resección anterior baja?", "Sin LARS: 0–20 puntos; LARS menor: 21–29 puntos; LARS mayor (disfunción grave): 30–42 puntos."),
                card(12, "¿Qué tratamiento de segunda línea resulta muy eficaz en pacientes con LARS mayor refractario a fibra, loperamida y biofeedback?", "La irrigación transanal diaria (TAI), seguida de neuromodulación sacra (SNM) en casos seleccionados antes de considerar colostomía definitiva."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En el día 4 posoperatorio de una sigmoidectomía laparoscópica, un paciente luce clínicamente bien, afebril, FC 74 lpm, tolera dieta blanda y presenta proteína C reactiva de 68 mg/L. ¿Qué conclusión respalda la evidencia?",
                    [
                        ("Exige obligatoriamente relaparotomía exploradora preventiva", False, "No existe ninguna indicación clínica ni bioquímica para reintervenir."),
                        ("Posee un valor predictivo negativo muy elevado (>95 %) para fuga anastomótica mayor, apoyando el alta", True, "Una proteína C reactiva baja en el día 3–4 combinado con clínica favorable descarta con gran seguridad sepsis anastomótica."),
                        ("Confirma una fuga grado C subclínica inminente", False, "Los valores bajos descartan, no confirman, fuga séptica."),
                        ("Obliga a iniciar antibióticos carbapenémicos profilácticos por 14 días", False, "No tiene indicación antibiótica."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 61 años en día 6 pos-LAR presenta febrícula, pujo y leucocitosis de 14,500/μL con signos vitales estables (PA 122/76 mmHg, FC 94 lpm). La TC con contraste rectal evidencia colección presacra contenida de 4 cm con extravasación focal sin aire ni líquido libre difuso. ¿Qué clasificación y manejo corresponden?",
                    [
                        ("ISREC grado C; desmontaje urgente con Hartmann y lavado amplio", False, "Sobrettratamiento innecesario en una paciente estable con fuga contenida manejable sin relaparotomía."),
                        ("ISREC grado A; alta hospitalaria sin antibióticos ni drenaje", False, "Al ser sintomática con colección de 4 cm requiere intervención activa."),
                        ("ISREC grado B; antibióticos IV, soporte nutricional y drenaje percutáneo o terapia EndoVAC", True, "Es el manejo óptimo escalonado para fuga rectal contenida en paciente hemodinámicamente estable."),
                        ("Irrigación vigorosa diaria con enemas de bario a presión", False, "El bario extravasado causa peritonitis química grave y está contraindicado."),
                    ],
                ),
                preg(
                    3,
                    "Durante una sigmoidectomía difícil por adherencias posradioterapia, notas que el uréter izquierdo fue seccionado completamente con tijera fría a 9 cm proximal a la vejiga (tercio distal amplio con tensión si se intenta reimplante directo). ¿Cuál es la mejor opción reconstructiva?",
                    [
                        ("Reimplante ureterovesical con fijación vesical al tendón del psoas (psoas hitch) sobre catéter doble J", True, "El psoas hitch permite salvar defectos distales de 5–10 cm logrando anastomosis urotelial libre de tensión."),
                        ("Ligar definitivamente el cabo proximal sin avisar a urología", False, "Propicia obstrucción renal aguda, sepsis urinaria e invalidez renal permanente."),
                        ("Cerrar únicamente el peritoneo encima esperando recanalización espontánea", False, "Produce urinoma retroperitoneal grave y sepsis."),
                        ("Anastomosar el uréter directamente a la luz del colon sigmoide sano", False, "No es técnica estándar de primera elección por reflujo fecal, sepsis e hipercloremia."),
                    ],
                ),
                preg(
                    4,
                    "Se identifica una quemadura térmica lateral completa de 1.5 cm en el uréter medio durante una colectomía izquierda con energía bipolar avanzada. ¿Qué principio técnico es indispensable antes de suturar los cabos?",
                    [
                        ("Suturar directamente los bordes carbonizados con seda no absorbible sin colocar tutor", False, "La seda es litogénica y los bordes quemados sufren necrosis tardía y estenosis/fuga."),
                        ("Desbridar el tejido desvitalizado térmicamente, espatular cabos y reparar sin tensión con absorbible monofilamento 4-0/5-0 sobre doble J", True, "Evita dehiscencia y estenosis isquémica posterior cumpliendo principios urológicos clásicos."),
                        ("Aplicar pegamento de cianoacrilato encima de la perforación sin sutura", False, "Totalmente inadecuado para el sistema colector urinario."),
                        ("Apretar dos clips metálicos en cada extremo y mantener solo sonda vesical", False, "Genera obstrucción urinaria aguda completa."),
                    ],
                ),
                preg(
                    5,
                    "Un hombre de 69 años operado hace 10 meses de resección anterior por adenocarcinoma rectal acude con heces acintadas y dificultad evacuatoria. El tacto rectal palpa un anillo anastomótico estrecho de 8 mm. ¿Cuál es el primer paso obligatorio?",
                    [
                        ("Resecar inmediatamente todo el recto con procedimiento de Hartmann sin estudios previos", False, "Injustificado sin confirmar primero etiología ni intentar manejo endoscópico si es benigna."),
                        ("Realizar dilatación forzada con balón de 25 mm en un solo intento sin biopsiar", False, "Riesgo alto de perforación rectal y de omitir una recurrencia maligna."),
                        ("Indicar fibra psyllium indefinidamente sin examinar ni biopsiar el anillo", False, "No evalúa causa mecánica ni posible recaída oncológica."),
                        ("Tomar biopsia del anillo estenótico para descartar recurrencia tumoral local antes de dilatar gradualmente", True, "Siempre debe excluirse malignidad en toda estenosis anastomótica posoncológica."),
                    ],
                ),
                preg(
                    6,
                    "A las 30 horas de una hemicolectomía derecha laparoscópica el paciente expulsa tres evacuaciones con sangre rutilante y coágulos; baja la hemoglobina de 12.6 a 10.1 g/dL pero permanece normotenso (PA 118/74, FC 84). ¿Cuál es el manejo inicial?",
                    [
                        ("Reintervención inmediata para rehacer toda la anastomosis ileocólica", False, "Excesivo en un paciente estable en quien la mayoría de sangrados ceden espontáneamente."),
                        ("Ayuno, vigilancia hemodinámica estrecha, verificación de coagulación y soporte conservador (sin transfusión innecesaria con Hb >7)", True, "La conducta escalonada controla la mayoría de hemorragias anastomóticas precoces sin morbilidad quirúrgica."),
                        ("Administrar dosis alta de enoxaparina para evitar trombosis mesentérica", False, "Agravaría el sangrado intraluminal activo."),
                        ("Realizar colostomía derivativa urgente del ciego residual", False, "En una hemicolectomía derecha el ciego ya fue resecado y no resuelve sangrado anastomótico."),
                    ],
                ),
                preg(
                    7,
                    "Un paciente de 62 años a quien se cerró una ileostomía derivativa hace 6 meses tras LAR y TNT presenta urgencia defecatoria intensa, hasta 8 evacuaciones fragmentadas en una hora y escapes ocasionales de heces líquidas. Su puntaje LARS es de 36. ¿Cómo clasificas y escalas su tratamiento?",
                    [
                        ("LARS mayor (30–42); iniciar fibra soluble, loperamida, biofeedback y valorar irrigación transanal si refractario", True, "Abordaje escalonado basado en guías internacionales para disfunción severa pos-LAR."),
                        ("Función normal (sin LARS); únicamente tranquilizar sin medidas sintomáticas", False, "Un puntaje de 36 refleja deterioro grave de calidad de vida."),
                        ("Incompetencia esfinteriana pura que exige esfinteroplastia inmediata", False, "En LARS el problema es multifactorial (pérdida de reservorio/compliancia y daño actínico), no un defecto esfinteriano focal."),
                        ("Recaída tumoral comprobada que requiere quimioterapia sin evaluación", False, "Debe mantenerse vigilancia oncológica habitual, pero el cuadro descrito corresponde al síndrome LARS."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál de los siguientes enunciados sobre los catéteres ureterales profilácticos en cirugía colorrectal compleja es correcto?",
                    [
                        ("Eliminan al 100 % el riesgo de lesión ureteral térmica o mecánica", False, "Ningún estudio demuestra que eliminen la lesión por completo."),
                        ("Están contraindicados en pacientes con antecedente de radioterapia pélvica", False, "Al contrario, es justamente uno de los escenarios de pelvis hostil donde más se consideran."),
                        ("No previenen completamente la lesión, pero facilitan la identificación anatómica y el reconocimiento inmediato intraoperatorio", True, "Reconocer la lesión en quirófano evita urinomas tardíos, fístulas y pérdida renal."),
                        ("Deben colocarse obligatoriamente en toda apendicectomía no complicada", False, "Innecesario y asociado a morbilidad uretral/hematuria sin beneficio."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Deterioro en día 4 pos-LAR y lesión ureteral en rescate",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en piso a un hombre de 65 años en su día 4 posoperatorio de resección anterior baja por cáncer. Tiene FC 108 lpm, T 38.0 °C, íleo persistente, PA 120/74 mmHg y abdomen distendido pero sin rigidez en tabla. Su proteína C reactiva subió de 125 mg/L (día 3) a 232 mg/L (día 4). ¿Qué decides?",
                        "opciones": [
                            {"t": "Atribuir la elevación a respuesta inflamatoria normal y egresar con analgesia oral", "ok": False, "ir": "n1", "fb": "Error crítico: proteína C reactiva >150–200 mg/L en ascenso en el día 4 obliga a descartar fuga anastomótica."},
                            {"t": "Iniciar ayuno, antibióticos IV y solicitar TC abdominopélvica con contraste IV y contraste hidrosoluble rectal urgente", "ok": True, "ir": "n2", "fb": "Acertado: está estable, lo que permite obtener el estudio estándar de oro para confirmar y planificar tratamiento dirigido."},
                            {"t": "Realizar colonoscopía completa con insuflación máxima de aire ambiente", "ok": False, "ir": "n1", "fb": "Peligroso ante sospecha de fuga reciente por riesgo de ampliar la dehiscencia."},
                        ],
                    },
                    "n2": {
                        "texto": "La TC muestra una fuga anastomótica rectal baja contenida con una colección presacra de 5 cm sin líquido ni aire difuso libre. El paciente sigue estable y no tiene peritonitis difusa. ¿Qué abordaje priorizas?",
                        "opciones": [
                            {"t": "Terapia escalonada ISREC grado B: antibióticos IV, soporte nutricional y drenaje percutáneo o terapia endoluminal EndoVAC", "ok": True, "ir": "n3", "fb": "Excelente elección basada en evidencia: controla el foco pélvico y ofrece alta tasa de preservación anastomótica."},
                            {"t": "Reanastomosar directamente a mano en una cavidad infectada sin derivación", "ok": False, "ir": "n2", "fb": "Altísima tasa de fracaso catastrófico y sepsis recurrente."},
                            {"t": "Suspender los antibióticos y administrar enemas evacuantes con fosfatos", "ok": False, "ir": "n2", "fb": "Peligroso y contrario al control de foco séptico."},
                        ],
                    },
                    "n3": {
                        "texto": "En otra cirugía compleja de tu guardia, al liberar un colon sigmoide adherido por radioterapia se produce una sección limpia del uréter izquierdo a 3 cm de su entrada a la vejiga. ¿Cómo procedes?",
                        "opciones": [
                            {"t": "Cerrar la lesión únicamente con puntos de seda sin colocar catéter", "ok": False, "ir": "n3", "fb": "La seda causa cálculos y ausencia de doble J eleva fuga y estenosis."},
                            {"t": "Ligar el uréter proximal para evitar urinoma y dejar al paciente con un riñón", "ok": False, "ir": "n3", "fb": "Inaceptable como primera elección en un paciente estable con uréter reparable."},
                            {"t": "Desbridar bordes, realizar reimplante ureteroneocistostomía (asociado a psoas hitch si hay tensión) con absorbible monofilamento 4-0/5-0 sobre doble J y drenaje cerrado", "ok": True, "ir": "fin", "fb": "Reparación anatómica ejemplar para una lesión distal reconocida intraoperatoriamente."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Dominaste la detección temprana con proteína C reactiva, el manejo ISREC grado B con EndoVAC y la reparación segura del uréter distal.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES — Guidelines on Diagnosis and Management of Anastomotic Leak", "anio": 2020, "url": "https://www.wses.org.uk/"},
                {"nombre": "ESCP — European Society of Coloproctology Consensus on Anastomotic Leakage", "anio": 2021, "url": "https://www.escp.eu.com/guidelines"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Management of Rectal Cancer / Complications", "anio": 2024, "url": "https://fascrs.org/"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Rectal & Colon Cancer Survivorship / LARS", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b3-poliposis-hereditaria-lynch",
            "numero": 4,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Poliposis hereditarias y cáncer colorrectal hereditario",
            "subtitulo": "Síndrome de Lynch (MMR/EPCAM, BRAF V600E), PAF clásica y atenuada (APC, Spigelman, desmoides), IRA frente a IPAA, MUTYH y síndromes hamartomatosos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo molecular de síndrome de Lynch (IHQ, BRAF V600E y metilación MLH1), clasificación duodenal de Spigelman en PAF y decisión IRA vs. reservorio ileal en J",
            "preguntaInicial": "Una mujer de 34 años con adenocarcinoma de colon ascendente muestra pérdida de MLH1 y PMS2 en inmunohistoquímica, mientras un joven de 21 años presenta >500 adenomas colónicos y 30 pólipos rectales: ¿cómo descartas un tumor esporádico en la primera, cuándo eliges colectomía extendida vs. segmentaria y por qué decides entre IRA e IPAA en la PAF?",
            "resumen": {
                "intro": "Aproximadamente 5–10 % de los adenocarcinomas colorrectales obedecen a síndromes hereditarios de alta penetrancia. Reconocerlos transforma no solo la extensión de la colectomía en el caso índice, sino la supervivencia de toda la familia mediante vigilancia dirigida. Este tema integra la genética clínica y las decisiones quirúrgicas en síndrome de Lynch, poliposis adenomatosa familiar (PAF), MUTYH y síndromes hamartomatosos.",
                "secciones": [
                    {
                        "titulo": "Síndrome de Lynch: bases genéticas, Amsterdam II y Bethesda",
                        "rotulos": [
                            "Genes MMR y EPCAM",
                            "Criterios Amsterdam II",
                            "Criterios de Bethesda",
                            "Tamizaje universal",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b3-svg-poliposis-lynch",
                            "Mapa diagnóstico y quirúrgico de los síndromes hereditarios: Lynch, PAF/Spigelman/desmoides, MUTYH y hamartomas.",
                        ),
                        "puntos": [
                            "El síndrome de Lynch es la causa más frecuente de cáncer colorrectal hereditario (~3 % del total), con herencia autosómica dominante debida a variantes patogénicas germinales en los genes reparadores de desajustes (MMR): MLH1, MSH2, MSH6 y PMS2, o deleciones del extremo 3' de EPCAM que silencian epigenéticamente a MSH2. MLH1 y MSH2 conllevan el mayor riesgo acumulado y debut más temprano (hasta 40–60 % de cáncer colorrectal a lo largo de la vida), mientras MSH6 y PMS2 exhiben penetrancia más moderada y edad media mayor.",
                            "Los criterios clínicos de Amsterdam II siguen la regla 3-2-1: al menos tres familiares con cáncer asociado a Lynch (colorrectal, endometrio, intestino delgado, pelvis renal o uréter), uno familiar de primer grado de los otros dos, afectados en al menos dos generaciones sucesivas y al menos uno diagnosticado antes de los 50 años, habiéndose descartado PAF.",
                            "Los criterios revisados de Bethesda son más sensibles para identificar tumores que requieren estudio molecular (por ejemplo CCR <50 años, tumores sincrónicos/metacrónicos del espectro Lynch o histología sugerente como linfocitos infiltrantes o patrón mucinoso/medular <60 años). Aun así, ambos criterios omiten una proporción relevante de portadores reales.",
                            "Por esta razón, las guías NCCN, ACG y ESMO recomiendan tamizaje universal de todo adenocarcinoma colorrectal y de endometrio recién diagnosticado mediante inmunohistoquímica de proteínas MMR o pruebas de inestabilidad microsatelital (por reacción en cadena de la polimerasa o secuenciación de nueva generación), independientemente de la edad o antecedentes familiares.",
                        ],
                    },
                    {
                        "titulo": "Algoritmo molecular en Lynch: BRAF V600E y metilación de MLH1",
                        "rotulos": [
                            "Pérdida de MSH2/MSH6/PMS2",
                            "Pérdida de MLH1/PMS2",
                            "BRAF V600E y metilación",
                            "Consejo genético",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-genetica-farmacogenomica",
                            "Interpretación de estudios moleculares y pruebas germinales para diferenciar defectos esporádicos de síndromes hereditarios.",
                        ),
                        "puntos": [
                            "Las proteínas reparadoras funcionan en heterodímeros (MLH1 con PMS2; MSH2 con MSH6). La pérdida aislada en inmunohistoquímica de MSH2, MSH6 o PMS2 sugiere fuertemente un defecto germinal (Lynch) y amerita derivación directa a consejo genético y prueba germinal multigénica sin estudios intermedios adicionales.",
                            "En cambio, la pérdida combinada de MLH1 y PMS2 es mucho más frecuente en tumores esporádicos (~15 % de los cánceres colónicos, especialmente derechos en mujeres mayores) que en síndrome de Lynch. Por ello, ante pérdida de MLH1 es indispensable realizar un paso discriminatorio previo antes de asumir origen hereditario.",
                            "Dicho paso consiste en analizar la mutación somática BRAF V600E o la hipermetilación del promotor de MLH1 (esta última mediante ensayos específicos como metilación por reacción en cadena de la polimerasa). Un BRAF V600E mutado o hipermetilación presente orienta fuertemente hacia cáncer esporádico, mientras que si ambos son negativos debe confirmarse Lynch con prueba germinal.",
                            "Un resultado molecular con inestabilidad microsatelital alta pero sin mutación germinal ni hipermetilación del promotor se denomina «síndrome similar a Lynch» (con frecuencia explicado por mutaciones somáticas bialélicas adquiridas) y requiere individualizar vigilancia familiar con genetista. Ante discrepancias entre inmunohistoquímica normal y fuerte historia familiar de cáncer temprano, resulta indispensable solicitar panel germinal multigénico amplio en sangre o saliva y ofrecer pruebas en cascada a todos los familiares adultos de primer grado cuando se identifica una variante patogénica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 42 años con cáncer de colon ascendente muestra pérdida de MLH1 y PMS2 en inmunohistoquímica; el estudio adicional resulta BRAF V600E negativo y sin hipermetilación del promotor de MLH1. ¿Qué interpretación y acción corresponden?",
                            "respuesta": "Alta sospecha de síndrome de Lynch germinal en MLH1 (pues se descartaron los marcadores clásicos de silenciamiento esporádico). Debe referirse a consejo genético para prueba germinal confirmatoria y planear asesoría sobre cirugía extendida y vigilancia extracolónica/familiar.",
                        },
                    },
                    {
                        "titulo": "Cirugía y vigilancia en síndrome de Lynch",
                        "rotulos": [
                            "Colectomía extendida",
                            "Cuándo segmentaria",
                            "Vigilancia colonoscópica",
                            "Ginecología y gástrica",
                        ],
                        "puntos": [
                            "Debido al altísimo riesgo de cáncer colorrectal metacrónico (hasta 16–40 % a 10 años según el gen implicado), en pacientes jóvenes con Lynch (especialmente MLH1 y MSH2) y cáncer de colon se prefiere la colectomía total o subtotal con ileorrectoanastomosis (IRA), seguida de vigilancia endoscópica del recto remanente cada 1–2 años.",
                            "La resección segmentaria con vigilancia colonoscópica estricta cada 1–2 años es una alternativa razonable en pacientes mayores (>60–65 años), portadores de genes de menor penetrancia (MSH6 o PMS2), comorbilidad elevada, disfunción esfinteriana previa o cuando el paciente prioriza calidad de vida intestinal tras asesoramiento informado.",
                            "En individuos portadores sanos identificados en cascada familiar, la colonoscopía de alta definición debe efectuarse cada 1 a 2 años iniciando entre los 20 y 25 años para MLH1/MSH2 (o 30–35 años para MSH6/PMS2), junto con consideración de aspirina profiláctica (el ensayo aleatorizado CAPP2 demostró reducción sostenida de cáncer colorrectal con 600 mg diarios por al menos dos años; actualmente se investigan dosis menores para equilibrar sangrado digestivo) tras individualizar riesgo cardiovascular y gastrointestinal.",
                            "La vigilancia extracolónica es vital: en mujeres portadoras, consejería ginecológica sobre histerectomía y salpingooforectomía profiláctica una vez completada la paridad (riesgo endometrial de hasta 40–60 %). Se añade endoscopía digestiva alta periódica cada 2–4 años con erradicación de Helicobacter pylori y vigilancia selectiva urinaria, cutánea (tumores sebáceos en síndrome de Muir-Torre) y pancreática en familias con casos previos o variantes específicas.",
                        ],
                    },
                    {
                        "titulo": "Poliposis adenomatosa familiar (PAF): gen APC y riesgo extracolónico",
                        "rotulos": [
                            "PAF clásica vs. atenuada",
                            "Adenomas duodenales Spigelman",
                            "Tumores desmoides",
                            "Otros rasgos (Gardner/Turcot)",
                        ],
                        "puntos": [
                            "La poliposis adenomatosa familiar (PAF) es una enfermedad autosómica dominante causada por mutaciones en el gen supresor tumoral APC (cromosoma 5q21). La PAF clásica desarrolla más de 100 (hasta miles) adenomas desde la adolescencia con riesgo cercano al 100 % de cáncer colorrectal antes de los 40–45 años, observándose poliposis profusa (>1,000 pólipos) cuando la mutación recae en la región de conglomerado mutacional central (codones 1250–1464). La PAF atenuada (10–99 adenomas, predominio proximal derecho) se vincula a variantes en extremos 5' o 3' o exón 9 y debuta más tarde.",
                            "Tras la colectomía profiláctica, los adenomas duodenales y periampulares representan la primera causa de mortalidad por cáncer extracolónico. Se gradúan endoscópicamente mediante la clasificación de Spigelman (estadios 0 a IV combinando número, tamaño, histología vellosa y displasia): estadio IV exige vigilancia intensiva o duodenectomía profiláctica con preservación de páncreas o Whipple.",
                            "Los tumores desmoides intraabdominales o de pared abdominal (10–20 %, más frecuentes tras trauma quirúrgico y en mutaciones 3' de APC) son fibromatosis histológicamente benignas pero localmente infiltrativas y potencial causa principal de mortalidad poscolectomía. En asintomáticos se observan; si progresan, se prefieren fármacos (inhibidores de tirosina cinasa, sulindaco, nirogacestat o quimioterapia), evitando cirugía electiva por su altísima recurrencia.",
                            "Otras manifestaciones extracolónicas incluyen pólipos de glándulas fúndicas gástricas, osteomas, quistes epidermoides y dientes supernumerarios (variante Gardner), meduloblastoma (síndrome de Turcot asociado a APC), hipertrofia congénita del epitelio pigmentario retiniano, carcinoma papilar de tiroides variante cribiforme-morular (requiere ultrasonido tiroideo anual) y hepatoblastoma en la infancia temprana, por lo que los niños en riesgo ameritan alfafetoproteína y ultrasonido hepático periódicos hasta los cinco años.",
                        ],
                    },
                    {
                        "titulo": "PAF: colectomía total con IRA frente a proctocolectomía con reservorio en J (IPAA)",
                        "rotulos": [
                            "Criterios para IRA",
                            "Criterios para IPAA",
                            "Mucosectomía vs. engrapado",
                            "Vigilancia vitalicia del muñón",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-eii-crohn-cuci",
                            "Principios reconstructivos pélvicos compartidos en proctocolectomía restauradora con reservorio ileal en J (IPAA) y seguimiento del reservorio.",
                        ),
                        "puntos": [
                            "La colectomía total con ileorrectoanastomosis (IRA) conserva el recto y se indica principalmente en PAF atenuada o en PAF clásica seleccionada con recto relativamente preservado (<15–20 pólipos rectales benignos manejables endoscópicamente), ausencia de cáncer rectal y alta adherencia a rectoscopías cada 6–12 meses. Ofrece menor morbilidad, mejor continencia y preservación de fertilidad.",
                            "La proctocolectomía restauradora con reservorio ileal en J (IPAA) elimina casi la totalidad de la mucosa colorrectal en riesgo. Está indicada en PAF clásica con alta carga rectal (>20 pólipos), adenomas vellosos o con displasia de alto grado, cáncer rectal sincrónico, mutaciones de genotipo grave o pacientes con pobre adherencia esperada a vigilancia endoscópica.",
                            "En el IPAA puede efectuarse anastomosis ileoanal con doble engrapado dejando 1–2 cm de zona de transición anal (mejor continencia nocturna) o mucosectomía manual (preferida si hay displasia/pólipos en el recto más distal o línea dentada). Ninguna técnica erradica el 100 % del riesgo neoplásico residual en el manguito anal.",
                            "Tanto pacientes con IRA como aquellos con IPAA requieren vigilancia endoscópica de por vida: rectoscopía cada 6–12 meses en IRA, y pouchoscopía cada 1–3 años en IPAA (evaluando adenomas del reservorio y manguito rectal). La cirugía profiláctica suele programarse al final de la adolescencia o inicio de los 20 años según carga polipósica y síntomas. Asimismo, el abordaje laparoscópico del IPAA ofrece ventajas concretas al disminuir adherencias pélvicas, mejorar recuperación y preservar significativamente la fecundidad en mujeres jóvenes que desean embarazo frente a la cirugía abierta clásica; conviene además asesorar previamente sobre riesgo de reservoritis o inflamación del manguito residual.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 20 años con mutación confirmada en APC presenta >800 adenomas colónicos y 65 pólipos rectales incluyendo dos de 1.8 cm con displasia de alto grado. ¿Qué operación profiláctica indicas y qué vigilancia extracolónica no puedes omitir?",
                            "respuesta": "Se indica proctocolectomía total restauradora con reservorio ileal en J (IPAA) por la elevada carga rectal (>20 pólipos) y displasia de alto grado. Es imprescindible iniciar vigilancia duodenal periódica (escala Spigelman con endoscopía de visión lateral) y ultrasonido tiroideo anual.",
                        },
                    },
                    {
                        "titulo": "Poliposis asociada a MUTYH (MAP) y síndromes hamartomatosos",
                        "rotulos": [
                            "Poliposis MUTYH (MAP)",
                            "Peutz-Jeghers (STK11)",
                            "Poliposis juvenil (SMAD4)",
                            "Solapamiento vascular HHT",
                        ],
                        "puntos": [
                            "La poliposis asociada a MUTYH (MAP) es el principal síndrome adenomatoso de herencia autosómica recesiva (mutaciones bialélicas en reparación por escisión de bases, con transversiones características G:C hacia T:A). Simula clínicamente a la PAF atenuada (10–100 adenomas colorrectales en edad adulta), conlleva riesgo elevado de cáncer colorrectal y duodenal, y exige colectomía o IPAA según carga rectal además de endoscopía duodenal periódica y asesoría genética al cónyuge en parejas con riesgo.",
                            "El síndrome de Peutz-Jeghers (autosómico dominante, gen STK11/LKB1) combina máculas mucocutáneas hiperpigmentadas características en labios, mucosa bucal y dedos con pólipos hamartomatosos arborizantes predominantemente en intestino delgado. Provoca intususcepción y sangrado desde edades tempranas y confiere riesgo muy elevado de cánceres de mama, páncreas, ovario, colon y pulmón.",
                            "En Peutz-Jeghers se indica resecar endoscópicamente (o mediante enteroscopía asistida por balón o laparoscopía con enteroscopía intraoperatoria) los pólipos de intestino delgado >1–1.5 cm para evitar intususcepción aguda, hemorragia recurrente y resecciones urgentes seriadas que precipitan síndrome de intestino corto. En paralelo, el programa de vigilancia incluye colonoscopía, resonancia magnética pancreática, mamografía o resonancia mamaria y exploración testicular o ginecológica periódica desde edades tempranas.",
                            "El síndrome de poliposis juvenil (autosómico dominante, genes SMAD4 o BMPR1A) se define por ≥5 pólipos hamartomatosos colorrectales o pólipos gastrointestinales múltiples con historia familiar. Los portadores de SMAD4 presentan mayor carga gástrica y riesgo de telangiectasia hemorrágica hereditaria (HHT), exigiendo cribado de malformaciones arteriovenosas pulmonares, hepáticas y cerebrales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 46 años presenta 40 adenomas colónicos y cáncer de colon derecho sin mutación en APC, pero el panel germinal reporta variantes bialélicas patogénicas en MUTYH. ¿Qué vigilancia extracolónica indicas y qué riesgo directo tienen sus hijos si su pareja es negativa?",
                            "respuesta": "Se indica vigilancia endoscópica duodenal periódica por el riesgo aumentado de adenomas y cáncer periampular, similar a la PAF atenuada. Al ser una condición autosómica recesiva, sus hijos heredarán un alelo (portadores heterocigotos) con un riesgo bajo cercano al poblacional si el otro progenitor no es portador.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación de síndromes hereditarios colorrectales clave",
                    "columnas": ["Síndrome", "Gen y herencia", "Rasgos cardinales y decisión quirúrgica"],
                    "filas": [
                        ["Lynch", "MLH1, MSH2, MSH6, PMS2, EPCAM (AD)", "Sin poliposis; riesgo endometrial; colectomía extendida en jóvenes"],
                        ["PAF clásica", "APC (AD)", ">100 adenomas, Spigelman, desmoides; IPAA si carga rectal alta"],
                        ["PAF atenuada", "APC extremos/exón 9 (AD)", "10–99 adenomas proximales; frecuente manejo con IRA"],
                        ["MAP", "MUTYH bialélico (AR)", "Fenotipo similar a PAF atenuada; vigilar duodeno y colon"],
                        ["Peutz-Jeghers", "STK11/LKB1 (AD)", "Máculas mucocutáneas + hamartomas; extraer pólipos >1–1.5 cm"],
                    ],
                },
                "banderas_rojas": [
                    "Asumir síndrome de Lynch sin descartar BRAF V600E o hipermetilación del promotor cuando la inmunohistoquímica pierde MLH1.",
                    "Realizar una colectomía total profiláctica en PAF sin planificar vigilancia duodenal endoscópica con clasificación de Spigelman.",
                    "Resecar agresivamente un tumor desmoide intraabdominal asintomático en un paciente con PAF, precipitando recurrencia infiltrativa mayor.",
                    "Elegir colectomía con IRA en un paciente con PAF clásica y decenas de pólipos rectales con displasia de alto grado.",
                    "Omitir el cribado de malformaciones arteriovenosas (HHT) en un portador confirmado de variante patogénica en SMAD4.",
                ],
                "perlas": [
                    "El tamizaje universal MSI/MMR se aplica a todo cáncer colorrectal y de endometrio recién diagnosticado sin importar la edad.",
                    "La pérdida aislada de MSH2, MSH6 o PMS2 sugiere fuertemente origen germinal (Lynch); solo MLH1 requiere descarte con BRAF/metilación.",
                    "La clasificación de Spigelman evalúa adenomas duodenales en PAF según número, tamaño, histología vellosa y displasia.",
                    "La poliposis asociada a MUTYH es autosómica recesiva (mutaciones bialélicas) y simula una PAF atenuada.",
                    "En Peutz-Jeghers, la enteroscopía para resecar hamartomas >1–1.5 cm previene intususcepción y resecciones mutilantes del intestino delgado.",
                    "En mujeres con síndrome de Lynch se debe discutir histerectomía y salpingooforectomía profiláctica tras completar la paridad.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al cuarto tema: poliposis hereditarias y cáncer colorrectal hereditario. Aquí la cirugía se une con la genética molecular: veremos el síndrome de Lynch y cómo descartar tumores esporádicos con BRAF, la poliposis adenomatosa familiar con Spigelman y desmoides, la elección entre ileorrectoanastomosis o reservorio en jota, y los síndromes MUTYH y hamartomatosos.",
                "puentes": [
                    "Empecemos por los genes reparadores del síndrome de Lynch y la transición desde Amsterdam dos hacia el tamizaje universal.",
                    "Entremos al algoritmo práctico para interpretar inmunohistoquímica, mutación BRAF y metilación de MLH1.",
                    "Veamos ahora por qué un joven con Lynch se beneficia de colectomía extendida y qué vigilancia ginecológica y gástrica necesita.",
                    "Revisemos la poliposis adenomatosa familiar, sus formas clásica y atenuada y las amenazas extracolónicas del duodeno y los desmoides.",
                    "Comparemos con precisión quirúrgica la ileorrectoanastomosis frente a la proctocolectomía con reservorio ileal en jota.",
                    "Cerraremos con la herencia recesiva de MUTYH y las claves clínicas de Peutz Jeghers y la poliposis juvenil.",
                ],
                "cierre": "Cuando operas un cáncer hereditario no tratas un solo tumor: proteges el futuro del paciente y el de toda su familia. Integra la genética al quirófano, vigila el duodeno en poliposis y nunca menosprecies la carga rectal antes de elegir la reconstrucción.",
            },
            "tarjetas": [
                card(1, "¿Qué genes se asocian al síndrome de Lynch y cómo produce Lynch una deleción en EPCAM?", "MLH1, MSH2, MSH6 y PMS2 (herencia autosómica dominante); las deleciones 3' de EPCAM silencian epigenéticamente al gen vecino MSH2."),
                card(2, "Resume la regla 3-2-1 de los criterios de Amsterdam II para síndrome de Lynch.", "3 familiares con cáncer del espectro Lynch (1 de primer grado), en 2 generaciones sucesivas y al menos 1 diagnóstico <50 años, habiendo excluido PAF."),
                card(3, "Si la inmunohistoquímica muestra pérdida de MLH1 y PMS2, ¿qué pruebas diferencian origen esporádico de síndrome de Lynch?", "Análisis de mutación BRAF V600E o hipermetilación del promotor de MLH1; si alguno es positivo apoya origen esporádico, si ambos son negativos indica prueba germinal."),
                card(4, "¿Qué diferencia quirúrgica se plantea en cáncer de colon entre un paciente joven con Lynch (MLH1/MSH2) y uno >65 años o con MSH6?", "En jóvenes con MLH1/MSH2 se prefiere colectomía subtotal/total con IRA por alto riesgo metacrónico; en mayores o MSH6/PMS2 puede individualizarse segmentaria más vigilancia anual/bianual."),
                card(5, "¿Qué profilaxis ginecológica debe discutirse con mujeres portadoras de síndrome de Lynch tras completar su paridad?", "Histerectomía total con salpingooforectomía bilateral profiláctica por riesgo acumulado de cáncer endometrial (hasta 40–60 %) y ovárico."),
                card(6, "¿Cuál es la diferencia fenotípica entre PAF clásica y PAF atenuada (ambas ligadas al gen APC)?", "Clásica: >100 (hasta miles) adenomas difusos desde adolescencia, penetrancia ~100 %. Atenuada: 10–99 adenomas de predominio proximal e inicio más tardío."),
                card(7, "¿Qué evalúa la clasificación de Spigelman en PAF y por qué es vital?", "Gradúa gravedad de adenomas duodenales/periampulares (0–IV) según número, tamaño, histología vellosa y displasia; es la principal causa de muerte por cáncer extracolónico."),
                card(8, "¿Cuál es la conducta recomendada ante un tumor desmoide mesentérico asintomático tras colectomía en PAF?", "Vigilancia estrecha sin cirugía; si progresa se prefieren terapias médicas (inhibidores tirosina cinasa, nirogacestat, sulindaco), pues resecar electivamente provoca recurrencia alta."),
                card(9, "¿Cuándo prefieres proctocolectomía con reservorio ileal en J (IPAA) sobre ileorrectoanastomosis (IRA) en PAF?", "Ante >20 pólipos rectales, adenomas avanzados/displasia de alto grado, cáncer rectal sincrónico, genotipo grave o pobre adherencia a vigilancia rectoscópica."),
                card(10, "¿En qué se diferencia genéticamente la poliposis asociada a MUTYH (MAP) de la PAF?", "MAP tiene herencia autosómica recesiva (mutaciones bialélicas en reparación por escisión de bases), simulando clínicamente una PAF atenuada con riesgo duodenal y colónico."),
                card(11, "¿Qué tríada clínica caracteriza al síndrome de Peutz-Jeghers (gen STK11) y cuándo resecar pólipos del intestino delgado?", "Máculas mucocutáneas hiperpigmentadas, pólipos hamartomatosos entéricos y alto riesgo neoplásico extraintestinal; resecar los >1–1.5 cm para evitar intususcepción."),
                card(12, "¿Qué síndrome vascular concomitante obliga a cribado en pacientes con poliposis juvenil causada por mutación en SMAD4?", "Telangiectasia hemorrágica hereditaria (HHT), buscando malformaciones arteriovenosas pulmonares, hepáticas y cerebrales además de mayor carga de pólipos gástricos."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 69 años con cáncer de colon derecho presenta pérdida de MLH1 y PMS2 en inmunohistoquímica. El análisis somático adicional reporta mutación BRAF V600E positiva. ¿Cuál es la interpretación más probable?",
                    [
                        ("Síndrome de Lynch hereditario confirmado en el gen MSH2", False, "BRAF V600E positivo apunta contra Lynch y la pérdida detectada fue MLH1/PMS2, no MSH2."),
                        ("Adenocarcinoma colorrectal esporádico por silenciamiento epigenético de MLH1", True, "La mutación BRAF V600E es altamente característica de hipermetilación esporádica del promotor de MLH1."),
                        ("Poliposis adenomatosa familiar atenuada ligada a APC", False, "No guarda relación con pérdida de MLH1 ni BRAF V600E."),
                        ("Síndrome de Peutz-Jeghers de inicio tardío", False, "Peutz-Jeghers depende de STK11 y cursa con hamartomas y pigmentación mucocutánea."),
                    ],
                ),
                preg(
                    2,
                    "Un paciente de 36 años con variante patogénica germinal en MSH2 es diagnosticado con adenocarcinoma de colon descendente resecable, sin pólipos rectales y con excelente función esfinteriana. ¿Qué operación reduce más el riesgo de cáncer metacrónico?",
                    [
                        ("Colectomía total o subtotal con ileorrectoanastomosis (IRA) y vigilancia rectal periódica", True, "Por el riesgo elevado de cáncer metacrónico en jóvenes con MSH2, la colectomía extendida ofrece la mayor protección."),
                        ("Excisión local endoscópica del segmento afectado únicamente", False, "Inadecuado para un adenocarcinoma invasivo y deja todo el colon en riesgo."),
                        ("Sigmoidectomía segmentaria seguida de colonoscopía cada 10 años", False, "Intervalo inaceptablemente largo en Lynch (requiere cada 1–2 años) y alto riesgo metacrónico."),
                        ("Proctocolectomía total sin reconstrucción obligatoria en todo portador de Lynch", False, "Mutilación innecesaria si el recto está libre de enfermedad y es vigilable."),
                    ],
                ),
                preg(
                    3,
                    "Un hombre de 24 años con PAF clásica operado hace 3 años de colectomía total con IRA se somete a endoscopía digestiva alta de seguimiento. ¿Qué hallazgo determina la necesidad de vigilancia intensiva o cirugía duodenal profiláctica según la clasificación de Spigelman?",
                    [
                        ("Únicamente presencia de gastritis crónica leve por reflujo biliar", False, "No forma parte de la puntuación de Spigelman."),
                        ("Combinación de número, tamaño, arquitectura vellosa y grado de displasia de los adenomas duodenales", True, "Son exactamente los cuatro parámetros que integran el estadio Spigelman 0–IV."),
                        ("Tamaño hepático y grosor de la vesícula biliar", False, "Ajenos a la estadificación duodenal de Spigelman."),
                        ("Conteo total de osteomas mandibulares en radiografía", False, "Caracterizan la variante Gardner pero no miden riesgo de cáncer duodenal."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 27 años con antecedente de PAF operada hace 2 años presenta incidentalmente en TC una masa mesentérica firme de 6 cm compatible con tumor desmoide. Está completamente asintomática, sin obstrucción intestinal ni compromiso ureteral. ¿Cuál es la conducta recomendada?",
                    [
                        ("Vigilancia clínica y radiológica estrecha evitando resección electiva agresiva", True, "La cirugía de desmoides asintomáticos desencadena altísimas tasas de recurrencia local infiltrativa y pérdida intestinal."),
                        ("Resección intestinal masiva inmediata con márgenes de 10 cm", False, "Morbidad innecesaria y alto riesgo de intestino corto y recidiva."),
                        ("Radioterapia intraabdominal en dosis alta de emergencia", False, "Riesgo severo de enteritis actínica y sin indicación en masa asintomática."),
                        ("Suspender toda vigilancia duodenal y tiroidea indefinidamente", False, "La vigilancia extracolónica sigue siendo obligatoria."),
                    ],
                ),
                preg(
                    5,
                    "Un joven de 19 años con PAF clásica tiene cientos de adenomas en colon y solo 8 pequeños adenomas rectales benignos (<4 mm) resecables endoscópicamente, y es altamente disciplinado para controles. ¿Qué ventaja ofrece la colectomía total con IRA frente al IPAA?",
                    [
                        ("Elimina absolutamente al 100 % el riesgo futuro de cáncer rectal", False, "Deja el recto remanente en riesgo, por lo que requiere rectoscopía cada 6–12 meses."),
                        ("Menor morbilidad quirúrgica, mejor función intestinal/continencia y preservación de fertilidad, aceptando vigilancia rectal continua", True, "Es una elección excelente cuando la carga rectal es baja y se garantiza adherencia al seguimiento."),
                        ("No necesita ningún seguimiento endoscópico después del alta", False, "Requiere vigilancia rectal endoscópica estricta de por vida."),
                        ("Corrige definitivamente la mutación del gen APC en el duodeno", False, "La cirugía no modifica la predisposición genética extracolónica."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer de 48 años con 35 adenomas colónicos y un adenocarcinoma de ciego carece de variantes en APC, pero las pruebas germinales demuestran mutaciones bialélicas en MUTYH. ¿Cuál es el patrón de herencia y riesgo para sus hijos si su pareja no es portadora?",
                    [
                        ("Autosómico dominante; 50 % de los hijos desarrollará poliposis segura", False, "Eso corresponde a APC o Lynch, no a MUTYH bialélico."),
                        ("Ligado al cromosoma X afectando solo a varones", False, "MUTYH está en el cromosoma 1 y es autosómico."),
                        ("Autosómico recesivo; los hijos serán portadores heterocigotos con riesgo muy bajo si la pareja no porta variante", True, "MAP es clásicamente recesiva; se recomienda valorar estudio del cónyuge si existe consanguinidad o riesgo."),
                        ("Mitocondrial transmitido exclusivamente por la madre a todos los hijos", False, "Incorrecto para MUTYH."),
                    ],
                ),
                preg(
                    7,
                    "Un adolescente de 15 años acude por dolor abdominal cólico intermitente e invaginación ileoileal resuelta espontáneamente. En la exploración destacas máculas hiperpigmentadas oscuras en labios y mucosa oral. ¿Qué síndrome sospechas y qué gen está mutado?",
                    [
                        ("Síndrome de Peutz-Jeghers por mutación en STK11/LKB1", True, "La tríada clínica típica une pigmentación mucocutánea, hamartomas del intestino delgado propensos a intususcepción y mayor riesgo tumoral."),
                        ("Poliposis adenomatosa familiar por mutación en APC", False, "Cursa con adenomas colónicos y no con pigmentación labial típica ni hamartomas."),
                        ("Síndrome de Lynch por deleción en EPCAM", False, "No produce máculas labiales ni hamartomas juveniles."),
                        ("Enfermedad de Crohn estenosante pura", False, "No explica la hiperpigmentación mucocutánea característica."),
                    ],
                ),
                preg(
                    8,
                    "En un paciente con síndrome de poliposis juvenil causado por variante patogénica germinal en SMAD4, ¿qué estudio adicional extraintestinal resulta indispensable por el riesgo de síndrome de solapamiento?",
                    [
                        ("Electrocardiograma anual como único estudio requerido", False, "No detecta malformaciones arteriovenosas de HHT."),
                        ("Gammagrafía tiroidea mensual con yodo radiactivo", False, "No corresponde al espectro de SMAD4."),
                        ("Endoscopía de oído medio bilateral", False, "Ajena al síndrome."),
                        ("Cribado de telangiectasia hemorrágica hereditaria (HHT) buscando malformaciones arteriovenosas pulmonares y cerebrales", True, "Las mutaciones en SMAD4 combinan poliposis juvenil (con frecuente compromiso gástrico) y fenotipo vascular HHT."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Dos familias en consulta de alto riesgo colorrectal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras a una mujer de 37 años recién operada de cáncer de endometrio cuyo hermano tuvo cáncer de colon a los 41. Su inmunohistoquímica muestra pérdida aislada de MSH2 y MSH6. ¿Cuál es el siguiente paso diagnóstico?",
                        "opciones": [
                            {"t": "Solicitar BRAF V600E para descartar origen esporádico antes de ver al genetista", "ok": False, "ir": "n1", "fb": "BRAF V600E solo se utiliza ante pérdida de MLH1; la pérdida aislada de MSH2/MSH6 apunta directamente a defecto germinal."},
                            {"t": "Referir directamente a consejo genético para prueba germinal (MSH2/EPCAM) e iniciar vigilancia colonoscópica cada 1–2 años", "ok": True, "ir": "n2", "fb": "Exacto: reconociste el significado directo de la pérdida de MSH2/MSH6 y la urgencia de vigilancia en cascada familiar."},
                            {"t": "Indicar colonoscopía dentro de 10 años por carecer de síntomas digestivos", "ok": False, "ir": "n1", "fb": "Altísimo riesgo de cáncer de intervalo en una probable portadora de MSH2."},
                        ],
                    },
                    "n2": {
                        "texto": "En la misma clínica atiendes a un varón de 22 años hijo de un paciente con PAF clásica. Su colonoscopía detecta >400 adenomas colónicos y 50 pólipos rectales, incluidos varios >1 cm con displasia de alto grado. ¿Qué reconstrucción quirúrgica indicas?",
                        "opciones": [
                            {"t": "Vigilancia endoscópica anual sin cirugía hasta que aparezca un cáncer", "ok": False, "ir": "n2", "fb": "Inaceptable: la penetrancia de CCR es casi 100 % y ya hay displasia de alto grado en el recto."},
                            {"t": "Colectomía total con ileorrectoanastomosis conservando los 50 pólipos rectales", "ok": False, "ir": "n2", "fb": "Inseguro: alta carga rectal con displasia de alto grado exige resecar también el recto."},
                            {"t": "Proctocolectomía total restauradora con reservorio ileal en J (IPAA) y seguimiento endoscópico del reservorio/duodeno", "ok": True, "ir": "n3", "fb": "Decisión estándar: erradicas casi toda la mucosa en riesgo manteniendo función intestinal sin estoma definitivo."},
                        ],
                    },
                    "n3": {
                        "texto": "Dos años después el joven operado de IPAA acude por un hallazgo incidental en TC: tumor desmoide mesentérico de 4.5 cm sin obstrucción, sin dolor ni hidronefrosis. ¿Qué conducta adoptas?",
                        "opciones": [
                            {"t": "Vigilancia estrecha sin resección electiva y mantener vigilancia duodenal (escala Spigelman)", "ok": True, "ir": "fin", "fb": "Manejo prudente y basado en evidencia: evitas desencadenar recurrencia infiltrativa agresiva por cirugía innecesaria."},
                            {"t": "Resección en bloque inmediata de todo el reservorio en J", "ok": False, "ir": "n3", "fb": "Extremadamente mórbido e injustificado ante un desmoide estable y asintomático."},
                            {"t": "Suspender de por vida las endoscopías digestivas altas", "ok": False, "ir": "n3", "fb": "El riesgo de cáncer duodenal (Spigelman) persiste toda la vida."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Integraste la lectura de inmunohistoquímica en Lynch, la indicación de IPAA en PAF con alta carga rectal y el manejo conservador de desmoides asintomáticos.",
                    },
                },
            },
            "guias": [
                {"nombre": "NCCN — Genetic/Familial High-Risk Assessment: Colorectal, Endometrial, and Gastric", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_2"},
                {"nombre": "ACG — Clinical Guideline: Genetic Testing and Management of Hereditary Gastrointestinal Cancer Syndromes", "anio": 2015, "url": "https://gi.org/guidelines/"},
                {"nombre": "ESMO — Hereditary Gastrointestinal Cancers: Clinical Practice Guidelines", "anio": 2019, "url": "https://www.esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-gastrointestinal-cancers"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for Inherited Colorectal Cancer Syndromes", "anio": 2022, "url": "https://fascrs.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b3-cancer-ano-piso-pelvico",
            "numero": 5,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Cáncer de ano y patología compleja del piso pélvico",
            "subtitulo": "Carcinoma escamoso anal, protocolo de Nigro (semana 26), RAP de salvamento, excisión local T1N0, incontinencia fecal (SNM), prolapso rectal (Altemeier/Delorme vs. rectopexia ventral) y rectocele/SDO",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Protocolo de Nigro con evaluación hasta la semana 26, cirugía anal selectiva, neuromodulación sacra en incontinencia fecal y algoritmos en prolapso rectal y defecación obstruida",
            "preguntaInicial": "Una mujer de 54 años con carcinoma escamoso de conducto anal T2N1 responde parcialmente a las 10 semanas tras protocolo de Nigro con mitomicina C y 5-FU, mientras en consulta ves a una paciente de 72 años con prolapso rectal completo sintomático: ¿cuándo decides realmente una RAP de salvamento en ano, qué paciente amerita excisión local y cómo eliges entre Altemeier, Delorme y rectopexia ventral laparoscópica?",
            "resumen": {
                "intro": "La cirugía anorrectal y del piso pélvico integra dos mundos inseparables: la oncología curativa con preservación esfinteriana del carcinoma escamoso anal (protocolo de Nigro) y la reconstrucción anatómica y funcional de trastornos complejos como incontinencia fecal, prolapso rectal completo y síndrome de defecación obstruida. Ambas áreas exigen diagnóstico preciso para evitar intervenciones mutilantes o prematuras.",
                "secciones": [
                    {
                        "titulo": "Carcinoma escamoso de conducto anal: epidemiología y estadificación",
                        "rotulos": [
                            "Factores VPH y VIH",
                            "Conducto vs. margen anal",
                            "RM pélvica y PET-TC",
                            "Evaluación integral",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b3-svg-cancer-ano-pelvis",
                            "Algoritmo curativo del carcinoma escamoso anal y reparación funcional en incontinencia, prolapso rectal y defecación obstruida.",
                        ),
                        "puntos": [
                            "El carcinoma escamoso (CEC) representa 85–90 % de los cánceres anales. Se vincula estrechamente con infección persistente por virus del papiloma humano de alto riesgo (genotipos 16 y 18), tabaquismo, inmunosupresión (VIH o trasplante de órgano sólido), múltiples parejas sexuales, sexo anal receptivo y antecedentes de neoplasia intraepitelial anal escamosa de alto grado (HSIL), por lo que la anoscopía de alta resolución orienta el tamizaje en poblaciones de alto riesgo.",
                            "Distinguir la localización resulta crucial: el conducto anal se extiende desde el anillo anorrectal hasta el margen anal (drenaje proximal hacia ganglios mesorrectales e ilíacos internos y distal hacia ganglios inguinales superficiales, profundos y femorales), mientras el margen anal o piel perianal abarca hasta 5 cm externos al borde anal, comportándose de forma similar al carcinoma escamoso cutáneo con mejor pronóstico en lesiones superficiales iniciales sin afectación ganglionar.",
                            "La estadificación incluye exploración física con tacto rectal, anoscopía, palpación inguinal bilateral, biopsia confirmatoria, RM pélvica de alta resolución (extensión local, relación esfinteriana y ganglios pélvicos) y PET-TC con 18F-FDG, que supera a la tomografía simple para detectar enfermedad ganglionar inguinal o pélvica oculta y metástasis a distancia. El sistema TNM clasifica el tumor primario por tamaño (T1 ≤2 cm, T2 >2–5 cm, T3 >5 cm) o invasión orgánica vecina (T4).",
                            "En todo diagnóstico se solicita prueba de VIH (con conteo de CD4 y carga viral si es positivo) y exploración ginecológica en mujeres para descartar neoplasia sincrónica cervical/vulvar asociada a VPH. Los pacientes con VIH bajo terapia antirretroviral efectiva deben recibir tratamiento curativo estándar sin reducciones arbitrarias. La vacunación profiláctica contra el virus del papiloma humano constituye la estrategia primaria más eficaz para prevenir neoplasia intraepitelial de alto grado y cáncer anal futuro en ambos sexos.",
                        ],
                    },
                    {
                        "titulo": "Protocolo de Nigro: quimiorradioterapia definitiva y semana 26",
                        "rotulos": [
                            "Esquema de Nigro",
                            "Mitomicina C frente a cisplatino",
                            "Regresión lenta",
                            "Hito de semana 26",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Preservación esfinteriana mediante quimiorradioterapia concurrente de precisión (IMRT) y seguimiento estructurado.",
                        ),
                        "puntos": [
                            "El estándar curativo del carcinoma escamoso del conducto anal es la quimiorradioterapia concurrente definitiva descrita por Nigro: radioterapia externa de intensidad modulada (IMRT) dirigida al tumor y cadenas ganglionares pélvicas e inguinales (reduciendo dosis sobre intestino delgado, vejiga, médula ósea y piel perineal frente a campos convencionales) combinada con mitomicina C (días 1 y 29) y 5-fluorouracilo en infusión continua o capecitabina oral equivalente. Las toxicidades agudas más relevantes incluyen radiodermitis severa, diarrea, mucositis y mielosupresión, por lo que se exige seguimiento clínico y hematológico semanal durante el ciclo.",
                            "Este enfoque multimodal logra curación con preservación esfinteriana en 70–85 % de los tumores localizados. El ensayo RTOG 98-11 demostró que sustituir mitomicina C por cisplatino no mejoró supervivencia y se asoció a mayor tasa de colostomía definitiva; por ello mitomicina C continúa siendo el fármaco preferido. Asimismo, prevenir interrupciones prolongadas de la radioterapia mediante cuidado dermatológico intensivo, analgesia y soporte nutricional resulta crítico, pues las pausas largas reducen el control locorregional.",
                            "A diferencia del adenocarcinoma, el carcinoma escamoso anal regresa de forma sorprendentemente lenta tras concluir la radioterapia. Iniciar evaluaciones con tacto y anoscopía a las 8–12 semanas detecta respuestas parciales en curso; realizar biopsias agresivas tempranas conlleva riesgo alto de ulceración crónica, necrosis actínica y sobretratamiento innecesario.",
                            "Con base en el ensayo ACT II, la respuesta clínica máxima puede tardar hasta la semana 26 desde el inicio del protocolo. Solo la progresión inequívoca o la persistencia comprobada histológicamente más allá de la semana 26 autorizan declarar falla del tratamiento y activar el plan de rescate quirúrgico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con carcinoma escamoso anal T2N0 concluye protocolo de Nigro. En la semana 12 presenta una placa plana residual de 1 cm que redujo desde 3.5 cm y sigue disminuyendo sin progresión nodal. ¿Cuál es tu conducta?",
                            "respuesta": "Observación estrecha sin biopsia agresiva ni cirugía de salvamento. El carcinoma escamoso anal continúa regresando hasta la semana 26 (ACT II); si persiste o progresa en controles seriados tras ese plazo, recién entonces se biopsia para valorar RAP de salvamento.",
                        },
                    },
                    {
                        "titulo": "Cirugía de salvamento (RAP) y excisión local selectiva",
                        "rotulos": [
                            "RAP de salvamento",
                            "Colgajo perineal",
                            "Excisión local T1N0",
                            "Estoma derivativo previo",
                        ],
                        "puntos": [
                            "La resección abdominoperineal (RAP) de salvamento se indica exclusivamente ante enfermedad persistente confirmada por biopsia tras la semana 26, progresión inequívoca durante seguimiento o recurrencia locorregional posterior a una respuesta completa. Aporta tasas de supervivencia a cinco años cercanas al 40–60 % cuando se consigue resección R0.",
                            "Dado que la piel perineal y los tejidos pélvicos se encuentran intensamente irradiados, el cierre primario de una RAP de salvamento exhibe tasas de dehiscencia e infección de hasta 40–60 %. Por ello se recomienda habitualmente reconstrucción con colgajo miocutáneo vascularizado (recto abdominal vertical VRAM o gracilis) para llenar el espacio muerto pélvico.",
                            "La excisión local amplia con márgenes negativos (≥1 cm) se reserva estrictamente para lesiones muy seleccionadas del margen anal o piel perianal cT1N0 (<2 cm), bien diferenciadas y sin invasión al aparato esfinteriano. Jamás debe indicarse como sustituto de quimiorradioterapia en tumores invasivos del conducto anal.",
                            "En pacientes seleccionados que debutan con fístula rectovaginal compleja, incontinencia destructiva grave, dolor intratable o estenosis obstructiva por el tumor anal, puede construirse una colostomía derivativa temporal antes de iniciar el protocolo de Nigro para mejorar tolerancia, higiene perineal y continuidad de la radioterapia. Antes de indicar cualquier RAP de salvamento es indispensable repetir PET-TC y RM pélvica para descartar metástasis a distancia (en enfermedad metastásica irresecable la primera línea sistémica recomendada es carboplatino más paclitaxel, añadiendo inmunoterapia selectiva en recaídas).",
                        ],
                    },
                    {
                        "titulo": "Incontinencia fecal: estudio diagnóstico y neuromodulación sacra",
                        "rotulos": [
                            "Etiología y escalas",
                            "USG endoanal y manometría",
                            "Neuromodulación sacra",
                            "Esfinteroplastia selectiva",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Valoración clínica integral, escalas de severidad y selección escalonada antes de procedimientos reconstructivos pélvicos.",
                        ),
                        "puntos": [
                            "La incontinencia fecal (pérdida involuntaria recurrente de heces o gases) obedece frecuentemente a lesiones obstétricas posparto (desgarros grado 3 o 4), secuela iatrogénica (fistulotomía/esfinterotomía), neuropatía pudenda, prolapso rectal o síndrome LARS. Su impacto y severidad basal se cuantifican con escalas validadas como Wexner/Cleveland Clinic (0–20).",
                            "Dos estudios complementarios resultan fundamentales antes de intervenir: el ultrasonido endoanal de 360 grados (estándar para mapear defectos anatómicos del esfínter interno y externo) y la manometría anorrectal de alta resolución (mide presión de reposo —esfínter interno—, contracción voluntaria —externo—, sensibilidad rectal y reflejo inhibitorio rectoanal).",
                            "La primera línea es conservadora (fibra soluble, loperamida, rehabilitación y biofeedback). Si fracasa, la neuromodulación sacra (estimulación crónica de la raíz S3 mediante fase de prueba percutánea de dos semanas previa al implante definitivo, confirmando reducción ≥50 % en un diario evacuatorio prospectivo) constituye la terapia quirúrgica de elección con mejoría sostenida en 70–85 % de los casos, tanto con esfínter intacto como con defectos moderados.",
                            "La esfinteroplastia anal anterior por solapamiento (overlapping, preferida frente a la sutura término-terminal simple) se reserva actualmente para pacientes jóvenes seleccionadas con defecto esfinteriano externo focal reciente o posobstétrico (<120–180°), pues su durabilidad decae notablemente más allá de 5–10 años. En incontinencia terminal refractaria grave, la colostomía terminal consensuada ofrece excelente alivio higiénico y social.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 57 años con incontinencia fecal posobstétrica crónica refractaria a fibra, loperamida y biofeedback (Wexner 16) tiene un defecto esfinteriano moderado estable en ultrasonido endoanal y presiones disminuidas en manometría. ¿Qué opción quirúrgica ofreces en primera línea?",
                            "respuesta": "Neuromodulación sacra (estimulación crónica de la raíz S3 con fase previa de prueba percutánea). Supera en eficacia duradera a la esfinteroplastia anterior en lesiones crónicas no recientes y logra ≥50 % de reducción de episodios en 70–85 % de los pacientes.",
                        },
                    },
                    {
                        "titulo": "Prolapso rectal completo: vía abdominal frente a abordaje perineal",
                        "rotulos": [
                            "Diagnóstico diferencial",
                            "Rectopexia ventral (D'Hoore)",
                            "Altemeier y Delorme",
                            "Selección del paciente",
                        ],
                        "puntos": [
                            "El prolapso rectal completo (procidencia) implica protrusión circunferencial de todas las capas de la pared rectal a través del ano, exhibiendo pliegues mucosos concéntricos (a diferencia de hemorroides prolapsadas o prolapso mucoso, de pliegues radiales). Suele acompañarse de incontinencia, hemorragia, moco o sensación de cuerpo extraño.",
                            "En pacientes con riesgo quirúrgico bajo o moderado se prefiere el abordaje abdominal por ofrecer las menores tasas de recurrencia (3–10 %). La rectopexia ventral con malla laparoscópica (D'Hoore) es el estándar moderno: limita la disección a la cara anterior del recto evitando denervación posterolateral y estreñimiento de novo, fijando la malla (sintética de polipropileno ligera o biológica en pacientes con riesgo de infección, embarazo futuro o preocupación por erosión protésica) al promontorio sacro con sutura no absorbible o tachuelas absorbibles.",
                            "En ancianos frágiles, alto riesgo anestésico o prolapso incarcerado/estrangulado con isquemia se prefieren técnicas perineales de menor impacto fisiológico (recurrencia 15–30 %): el procedimiento de Altemeier (proctosigmoidectomía perineal con plastia de elevadores) destaca en prolapsos largos (>4–5 cm) o necróticos.",
                            "La operación de Delorme (mucosectomía circunferencial y plicatura longitudinal en acordeón de la muscular propia) se reserva para prolapsos cortos (<3–4 cm) en pacientes muy comórbidos, evitando anastomosis colorrectal y logrando menor morbilidad inmediata a costa de mayor recurrencia (15–30 %). Cuando existe estreñimiento grave coexistente con dolicosigmoides en pacientes aptos, puede añadirse rectopexia con resección sigmoidea (procedimiento de Frykman-Goldberg) tras descartar inercia colónica global.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 81 años con insuficiencia cardiaca severa (ASA IV) acude con prolapso rectal completo de 7 cm edematoso con signos incipientes de isquemia mucosa que no reduce manualmente. ¿Qué operación seleccionas?",
                            "respuesta": "Abordaje perineal urgente tipo Altemeier (proctosigmoidectomía perineal resecando el segmento isquémico con anastomosis coloanal manual), ideal en pacientes de altísimo riesgo quirúrgico y prolapso largo o estrangulado.",
                        },
                    },
                    {
                        "titulo": "Rectocele y síndrome de defecación obstruida (SDO)",
                        "rotulos": [
                            "Causa funcional vs. anatómica",
                            "Defecografía por RM",
                            "Biofeedback de inicio",
                            "Indicaciones quirúrgicas",
                        ],
                        "puntos": [
                            "El síndrome de defecación obstruida (SDO) abarca pujo excesivo, sensación de evacuación incompleta y necesidad de digitación vaginal o perineal. Puede derivarse de causas funcionales —especialmente disinergia defecatoria o anismo (contracción paradójica del músculo puborrectal durante el pujo)— o estructurales: rectocele >3 cm con atrapamiento significativo de contraste, intususcepción interna de espesor total, enterocele, sigmoidocele y síndrome de úlcera rectal solitaria (lesión isquémica-traumática de la pared anterior rectal asociada con frecuencia a prolapso oculto).",
                            "La evaluación obliga a combinar manometría anorrectal (descartando disinergia y enfermedad de Hirschsprung del adulto) con defecografía por RM o fluoroscópica dinámica, que documenta en tiempo real el tamaño del rectocele, grado de retención de contraste, intususcepción rectoanal oculta, síndrome de úlcera rectal solitaria y descenso tricompartimental del piso pélvico en conjunto con uroginecología cuando existe prolapso uterino o cistocele asociado.",
                            "El tratamiento inicial es invariablemente conservador: fibra soluble, hidratación adecuada, corrección postural en el inodoro (elevando rodillas para relajar el ángulo anorrectal), laxantes osmóticos suaves y rehabilitación mediante biofeedback guiado con manometría. El biofeedback constituye la terapia de elección en la disinergia defecatoria con mejoría sostenida en la mayoría de los pacientes; operar a un paciente con anismo no tratado conduce al fracaso sintomático sistemático y a reintervenciones evitables.",
                            "La cirugía se reserva exclusivamente a síntomas incapacitantes refractarios con defecto estructural claramente correlacionado en la imagen: reparación transvaginal, transanal o transperineal en rectocele aislado significativo, o rectopexia ventral laparoscópica cuando coexisten intususcepción interna o enterocele y rectocele. La resección rectal transanal con engrapadora (STARR) se restringe a centros especializados muy seleccionados por riesgo de urgencia fecal y dolor crónico. Jamás se reparan rectoceles pequeños o asintomáticos.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección quirúrgica en prolapso rectal completo y patología anal",
                    "columnas": ["Escenario clínico", "Perfil del paciente", "Operación / manejo de elección"],
                    "filas": [
                        ["CEC conducto anal T1–T4", "Cualquier estadio localizado", "Protocolo de Nigro (mitomicina C + 5-FU/capecitabina + IMRT)"],
                        ["CEC margen anal T1N0", "<2 cm, bien diferenciado", "Excisión local amplia (márgenes ≥1 cm)"],
                        ["Incontinencia refractaria", "Esfínter intacto o defecto moderado", "Neuromodulación sacra (raíz S3 con fase prueba)"],
                        ["Prolapso rectal apto", "Bajo/moderado riesgo quirúrgico", "Rectopexia ventral laparoscópica con malla (D'Hoore)"],
                        ["Prolapso frágil/estrangulado", "Alto riesgo o prolapso >4–5 cm", "Altemeier (largo) o Delorme (corto <3–4 cm)"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una resección abdominoperineal precipitada o biopsia agresiva antes de la semana 26 en un carcinoma anal que continúa regresando.",
                    "Tratar un carcinoma escamoso invasivo del conducto anal únicamente con excisión local en lugar de quimiorradioterapia definitiva.",
                    "Cerrar primariamente bajo tensión el defecto perineal irradiado tras una RAP de salvamento sin valorar colgajo miocutáneo.",
                    "Indicar reparación quirúrgica de un rectocele sin descartar antes disinergia defecatoria (anismo) mediante manometría y defecografía.",
                    "Ejecutar una rectopexia posterior extensa en un paciente con estreñimiento grave, agravando denervación y disfunción evacuatoria.",
                ],
                "perlas": [
                    "Mitomicina C más 5-FU/capecitabina con IMRT sigue siendo el estándar curativo anal; el cisplatino no demostró superioridad en RTOG 98-11.",
                    "Según el ensayo ACT II, la regresión del carcinoma escamoso anal debe vigilarse hasta la semana 26 antes de diagnosticar enfermedad persistente.",
                    "Los pliegues concéntricos distinguen el prolapso rectal completo (todas las capas) de los pliegues radiales hemorroidales/mucosos.",
                    "La rectopexia ventral laparoscópica evita disección posterolateral y reduce el estreñimiento posoperatorio de novo frente a técnicas clásicas.",
                    "La neuromodulación sacra (S3) ofrece 70–85 % de éxito sostenido incluso en pacientes con defectos esfinterianos moderados.",
                    "En defecación obstruida, el biofeedback es primera línea absoluta para la disinergia defecatoria antes de plantear cualquier cirugía.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque de coloproctología y cirugía pélvica con cáncer de ano y trastornos complejos del piso pélvico. Revisaremos la estadificación y el protocolo curativo de Nigro con su regla de la semana veintiséis, cuándo resecar de salvamento, la neuromodulación sacra en incontinencia, las vías abdominal y perineal del prolapso y el estudio funcional del rectocele.",
                "puentes": [
                    "Empecemos por la relación del carcinoma escamoso anal con el virus del papiloma humano, el VIH y la estadificación por resonancia y PET.",
                    "Detengámonos en el protocolo de Nigro y por qué la paciencia clínica hasta la semana veintiséis evita cirugías innecesarias.",
                    "Revisemos las indicaciones estrictas de excisión local y de resección abdominoperineal de salvamento con colgajo.",
                    "Pasemos ahora a la incontinencia fecal: ultrasonido endoanal, manometría y el protagonismo de la neuromodulación sacra.",
                    "Comparemos las opciones en prolapso rectal completo: rectopexia ventral laparoscópica frente a Altemeier y Delorme.",
                    "Finalicemos con el síndrome de defecación obstruida, la defecografía por resonancia y la regla de rehabilitar antes de operar.",
                ],
                "cierre": "En la pelvis y el canal anal cada decisión técnica define continencia, sexualidad y curación. Respeta la biología lenta del carcinoma escamoso, estudia la función antes de reconstruir y adapta el abordaje al riesgo real de cada paciente.",
            },
            "tarjetas": [
                card(1, "¿Qué diferencia anatómica y de drenaje linfático distingue al conducto anal del margen anal?", "El conducto va del anillo anorrectal al margen (drena a mesorrectales/ilíacos internos e inguinales); el margen/piel perianal abarca hasta 5 cm externos."),
                card(2, "¿Qué dos estudios de imagen avanzados complementan la estadificación moderna del carcinoma escamoso anal?", "RM pélvica de alta resolución (extensión local y ganglios pélvicos) y PET-TC con 18F-FDG (estadificación ganglionar inguinal/pélvica y metástasis)."),
                card(3, "¿Qué fármacos integran el protocolo estándar actual de Nigro para carcinoma escamoso del conducto anal?", "Radioterapia de intensidad modulada (IMRT) concurrente con mitomicina C (días 1 y 29) más 5-fluorouracilo en infusión o capecitabina oral."),
                card(4, "¿Hasta qué semana se puede esperar la regresión máxima del CEC anal antes de declarar enfermedad persistente (ensayo ACT II)?", "Hasta la semana 26 desde el inicio de la quimiorradioterapia; evitar biopsias agresivas o RAP prematura si continúa regresando."),
                card(5, "¿En qué única situación tumoral anal es adecuada la excisión local amplia sin quimiorradioterapia?", "Carcinoma escamoso de margen anal o piel perianal cT1N0 (<2 cm), bien diferenciado y sin compromiso esfinteriano (márgenes ≥1 cm)."),
                card(6, "¿Por qué suele recomendarse un colgajo miocutáneo (VRAM o gracilis) tras una RAP de salvamento por cáncer anal?", "El campo perineal está intensamente irradiado y el cierre primario falla en 40–60 %; el colgajo vascularizado reduce dehiscencia, infección y hernia perineal."),
                card(7, "¿Qué dos estudios definen el mapa anatómico y fisiológico en incontinencia fecal antes de indicar cirugía?", "Ultrasonido endoanal 360° (defectos del esfínter interno/externo) y manometría anorrectal de alta resolución (presiones de reposo y contracción, sensación)."),
                card(8, "¿Qué terapia quirúrgica constituye la primera línea tras falla conservadora en incontinencia fecal refractaria?", "Neuromodulación sacra (SNM sobre raíz S3 con fase de prueba percutánea previa), con mejoría ≥50 % en 70–85 % de los pacientes."),
                card(9, "¿Cómo distingues clínicamente en exploración un prolapso rectal completo de hemorroides prolapsadas?", "El prolapso completo evierte todas las capas y muestra pliegues concéntricos; las hemorroides/prolapso mucoso presentan pliegues radiales."),
                card(10, "¿Qué ventaja funcional distingue a la rectopexia ventral con malla laparoscópica (D'Hoore) de la rectopexia posterior clásica?", "Evita disección posterolateral y preservando los nervios autonómicos reduce el estreñimiento posoperatorio de novo manteniendo baja recurrencia (3–10 %)."),
                card(11, "¿Cuándo eliges Altemeier frente a Delorme en pacientes frágiles con prolapso rectal completo?", "Altemeier (proctosigmoidectomía perineal) en prolapsos largos (>4–5 cm) o estrangulados; Delorme (mucosectomía + plicatura) en prolapsos cortos (<3–4 cm)."),
                card(12, "¿Qué causa funcional frecuente de defecación obstruida debe descartarse y tratarse con biofeedback antes de operar un rectocele?", "La disinergia defecatoria (anismo o contracción paradójica del puborrectal), confirmada mediante manometría y defecografía por RM."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un hombre de 47 años con VIH bien controlado (CD4 580/μL, carga viral indetectable en terapia antirretroviral) es diagnosticado con carcinoma escamoso de conducto anal T2N1M0. ¿Cuál es la estrategia curativa adecuada?",
                    [
                        ("Protocolo estándar de Nigro curativo (mitomicina C + 5-FU/capecitabina + IMRT) sin reducciones arbitrarias", True, "Con VIH controlado bajo terapia antirretroviral, la eficacia y tolerancia equivalen a la población seronegativa."),
                        ("Resección abdominoperineal inmediata por su antecedente de VIH", False, "Sobrettratamiento mutilante sin indicación en primera línea."),
                        ("Excisión local transanal exclusiva del nódulo inguinal", False, "No trata el tumor primario ni las cadenas ganglionares pélvicas."),
                        ("Omitir mitomicina C e indicar únicamente crema tópica de imiquimod", False, "Imiquimod no es tratamiento de un carcinoma escamoso invasivo del conducto anal."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 59 años terminó protocolo de Nigro hace 10 semanas por CEC anal T3N1. El tacto muestra una lesión que se redujo de 5 cm a 1.5 cm y la RM evidencia regresión clara. ¿Qué decisión es más segura?",
                    [
                        ("Ejecutar de inmediato resección abdominoperineal extralevadora", False, "Demasiado prematuro: el CEC anal tarda hasta 26 semanas en alcanzar su regresión completa."),
                        ("Realizar biopsias profundas repetidas cada 7 días hasta obtener negatividad", False, "Eleva el riesgo de necrosis actínica y ulceración intratable sin cambiar el curso temprano."),
                        ("Observación y reevaluación clínica seriadas hasta la semana 26 (ensayo ACT II) antes de declarar persistencia", True, "Evita estomas innecesarios respetando la cinética lenta de respuesta tumoral."),
                        ("Repetir un curso completo nuevo de radioterapia externa a dosis curativa", False, "Toxicidad severa e inaceptable en tejido recién irradiado."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de las siguientes lesiones anales es candidata apropiada para excisión local amplia con márgenes ≥1 cm como tratamiento definitivo único?",
                    [
                        ("Carcinoma escamoso del conducto anal proximal T3N0", False, "Requiere quimiorradioterapia definitiva tipo Nigro."),
                        ("Lesión superficial del margen anal cT1N0 de 1.4 cm, bien diferenciada, sin compromiso del esfínter", True, "Único subgrupo donde la excisión local amplia ofrece control oncológico comparable preservando función."),
                        ("Carcinoma escamoso de conducto anal T2N1 con ganglios inguinales positivos", False, "Tiene enfermedad ganglionar y ubicación canalicular: exige Nigro."),
                        ("Enfermedad persistente posquimiorradioterapia a la semana 30", False, "Exige resección abdominoperineal de salvamento, no excisión local."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 62 años padece incontinencia fecal diaria refractaria a dieta, fibra, loperamida y biofeedback (escala Wexner 15). El ultrasonido endoanal muestra adelgazamiento difuso del esfínter interno sin defecto focal agudo grande del externo. ¿Qué procedimiento ofrece mejor evidencia de éxito sostenido?",
                    [
                        ("Esfinterotomía lateral interna bilateral", False, "Agravaría dramáticamente la incontinencia fecal."),
                        ("Operación de Delorme por vía perineal", False, "Se utiliza para prolapso rectal corto, no para incontinencia sin prolapso."),
                        ("Hemorroidectomía excisional tipo Milligan-Morgan", False, "No trata la incontinencia y puede empeorar la sensibilidad del canal anal."),
                        ("Neuromodulación sacra (estimulación de raíz S3 con fase de prueba percutánea)", True, "Estándar quirúrgico de primera línea tras fracaso conservador con eficacia sostenida de 70–85 %."),
                    ],
                ),
                preg(
                    5,
                    "Un paciente de 52 años sin comorbilidades mayores (ASA II) consulta por prolapso rectal completo de 6 cm con incontinencia ocasional. ¿Qué intervención presenta menor tasa de recurrencia y menor riesgo de estreñimiento de novo?",
                    [
                        ("Rectopexia ventral con malla laparoscópica (técnica de D'Hoore)", True, "Combina baja recurrencia abdominal (3–10 %) con preservación autonómica al limitar la disección al plano anterior."),
                        ("Operación de Delorme perineal ambulatoria", False, "Mayor tasa de recurrencia (15–30 %), reservada para pacientes frágiles con prolapso corto."),
                        ("Ligadura con bandas elásticas de los pliegues concéntricos", False, "Solo aplica a hemorroides internas grado I–III, nunca a prolapso total de pared."),
                        ("Esfinteroplastia anterior aislada", False, "No corrige la procidencia rectal."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál fue la conclusión principal del ensayo RTOG 98-11 al comparar cisplatino frente a mitomicina C junto con 5-FU y radioterapia en carcinoma escamoso anal?",
                    [
                        ("Cisplatino logró el doble de curación sin colostomías", False, "Ocurrió lo contrario respecto a la preservación libre de colostomía."),
                        ("Mitomicina C se mantuvo como estándar por menor tasa de colostomía y ausencia de superioridad de cisplatino", True, "Por ello mitomicina C + 5-FU/capecitabina sigue siendo la referencia internacional."),
                        ("Ambos brazos fueron inferiores a la resección abdominoperineal primaria", False, "La quimiorradioterapia supera ampliamente a la cirugía primaria en preservación y control."),
                        ("Se recomendó omitir totalmente la radioterapia en estadios T3–T4", False, "La radioterapia es el eje insustituible del protocolo de Nigro."),
                    ],
                ),
                preg(
                    7,
                    "Una mujer de 49 años refiere pujo intenso, sensación de bloqueo y digitación ocasional. La defecografía por RM evidencia un rectocele de 3.2 cm sin enterocele y contracción paradójica persistente del músculo puborrectal durante el esfuerzo evacuatorio. ¿Cuál es la primera indicación?",
                    [
                        ("Reparación quirúrgica inmediata del rectocele con malla transvaginal", False, "Operar sin resolver el anismo conduce al fracaso sintomático y riesgo de dolor."),
                        ("Resección anterior baja con ileostomía derivativa", False, "Totalmente injustificado en patología funcional benigna."),
                        ("Manejo conservador con fibra, hidratación, corrección postural y biofeedback para tratar la disinergia defecatoria", True, "La disinergia funcional siempre debe rehabilitarse antes de plantear cirugía estructural."),
                        ("Proctosigmoidectomía perineal de Altemeier", False, "Indicada en prolapso completo largo en frágiles, no en anismo."),
                    ],
                ),
                preg(
                    8,
                    "Un hombre de 78 años con EPOC oxígeno-dependiente y cardiopatía isquémica grave (ASA IV) presenta prolapso rectal completo irreductible de 8 cm con mucosa violácea friable. ¿Qué operación priorizas?",
                    [
                        ("Rectopexia abdominal abierta con resección sigmoidea", False, "Excesiva morbilidad cardiopulmonar y riesgo de dehiscencia en un paciente ASA IV."),
                        ("Resección de Altemeier (proctosigmoidectomía perineal) bajo bloqueo regional/raquídeo", True, "Permite resecar con seguridad el segmento isquémico largo minimizando agresión fisiológica y anestesia general."),
                        ("Observación simple con analgésicos hasta que ocurra perforación", False, "El prolapso estrangulado con isquemia es una urgencia quirúrgica."),
                        ("Operación de Delorme dejando intacta la pared muscular necrótica", False, "Insuficiente cuando existe prolapso largo con sospecha de isquemia transmural."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Carcinoma anal pos-Nigro y decisión en prolapso rectal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 56 años con carcinoma escamoso de conducto anal T3N1M0 verificado por biopsia, RM pélvica y PET-TC. Se encuentra VIH negativa y tiene buena función renal. ¿Qué tratamiento curativo de primera línea indicas?",
                        "opciones": [
                            {"t": "Excisión local amplia ambulatoria de la lesión canalicular", "ok": False, "ir": "n1", "fb": "Contraindicada en lesiones invasivas del conducto anal con ganglios positivos."},
                            {"t": "Protocolo de Nigro definitivo: IMRT + mitomicina C + 5-FU o capecitabina", "ok": True, "ir": "n2", "fb": "Estándar curativo que maximiza preservación esfinteriana y supervivencia."},
                            {"t": "Resección abdominoperineal primaria seguida de observación", "ok": False, "ir": "n1", "fb": "La cirugía se reserva exclusivamente para rescate de falla o recurrencia tras quimiorradioterapia."},
                        ],
                    },
                    "n2": {
                        "texto": "En la semana 12 hay regresión notable, pero en la semana 28 tras concluir el protocolo reaparece una lesión firme de 2 cm en el conducto anal; la biopsia confirma carcinoma escamoso persistente sin metástasis a distancia. ¿Cuál es la conducta?",
                        "opciones": [
                            {"t": "Programar resección abdominoperineal de salvamento valorando reconstrucción perineal con colgajo miocutáneo (VRAM/gracilis)", "ok": True, "ir": "n3", "fb": "Decisión exacta: pasada la semana 26 con persistencia confirmada por biopsia, la RAP de salvamento con colgajo reduce complicaciones del lecho irradiado."},
                            {"t": "Observar otros dos años sin intervenir pese a biopsia positiva", "ok": False, "ir": "n2", "fb": "Pérdida de la ventana curativa con riesgo de progresión pélvica irresecable."},
                            {"t": "Repetir excisión local superficial en consultorio", "ok": False, "ir": "n2", "fb": "Insuficiente y de altísimo riesgo de cicatrización fallida y recaída en campo irradiado."},
                        ],
                    },
                    "n3": {
                        "texto": "Más tarde en consulta valoras a una mujer sana de 54 años (ASA I) con prolapso rectal completo sintomático de 6 cm e incontinencia ocasional. ¿Qué abordaje ofrece el mejor equilibrio entre baja recurrencia y función?",
                        "opciones": [
                            {"t": "Ligadura con bandas elásticas en tres cuadrantes", "ok": False, "ir": "n3", "fb": "No trata el prolapso completo de espesor total."},
                            {"t": "Operación de Delorme por vía perineal como primera elección universal", "ok": False, "ir": "n3", "fb": "Mayor recurrencia en paciente sana con prolapso de 6 cm."},
                            {"t": "Rectopexia ventral con malla laparoscópica (D'Hoore)", "ok": True, "ir": "fin", "fb": "Excelente selección: baja recurrencia (3–10 %) y menor estreñimiento posoperatorio al evitar disección posterior."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 3 de Cirugía General R3 completado. Integraste protocolo de Nigro, salvamento con colgajo tras semana 26 y reparación anatómica del prolapso rectal.",
                    },
                },
            },
            "guias": [
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Anal Carcinoma", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
                {"nombre": "ESMO — Anal Cancer: Clinical Practice Guidelines for Diagnosis, Treatment and Follow-up", "anio": 2021, "url": "https://www.esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-gastrointestinal-cancers"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for Anal Squamous Cell Cancers", "anio": 2018, "url": "https://fascrs.org/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for Treatment of Rectal Prolapse & Fecal Incontinence", "anio": 2023, "url": "https://fascrs.org/"},
                {"nombre": "ESCP — European Consensus Guidelines on Fecal Incontinence & Obstructed Defecation", "anio": 2022, "url": "https://www.escp.eu.com/guidelines"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(3, build_lessons(), anio="R3")
