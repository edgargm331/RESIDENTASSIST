"""Generador de Ginecología y Obstetricia R3 Bloque 2: Oncología Ginecológica (Nivel R3).
Produce apps/study/galeria/gyo-r3-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r3-b2-svg-cancer-cervix",
        "Cáncer cervicouterino: FIGO 2018 y manejo",
        "Estadios I–IV · Querleu-Morrow · LACC y SHAPE · Quimiorradioterapia definitiva",
        [
            (
                "FIGO 2018",
                "Imagen y ganglios en estadificación",
                "IA1 <=3 mm, IA2 >3–5 mm; IB1 <2 cm, IB2 2–<4 cm, IB3 >=4 cm. IIIC1 ganglio pélvico y IIIC2 paraaórtico con sufijo r o p.",
            ),
            (
                "QUERLEU-MORROW",
                "Resección lateral del parametrio",
                "Tipo A extrafascial; B1/B2 a nivel ureteral; C1 preservación nerviosa hasta iliaca interna; C2 sin preservar nervios; D exenterativo.",
            ),
            (
                "LACC Y SHAPE",
                "Abordaje quirúrgico y bajo riesgo",
                "LACC demostró mayor recaída y muerte con cirugía mínimamente invasiva en IB1–IB2; SHAPE avaló histerectomía simple en lesión <=2 cm seleccionada.",
            ),
            (
                "QRT DEFINITIVA",
                "Estadios IB3 a IVA con braquiterapia",
                "Radioterapia externa más cisplatino semanal 40 mg/m² y braquiterapia guiada por imagen en <=56 días. Evitar sumar cirugía radical más QRT.",
            ),
        ],
        nota="No combines histerectomía radical con quimiorradioterapia adyuvante por morbilidad acumulada; estadifica ganglios paraaórticos si hay sospecha.",
    )
    write_clinical_svg(
        "gyo-r3-b2-svg-endometrio-molecular",
        "Cáncer de endometrio FIGO 2023 y sarcomas",
        "POLEmut · MMRd · p53abn · NSMP · Ganglio centinela y morcelación prohibida",
        [
            (
                "FIGO 2023",
                "Histología, LVSI y biología integrada",
                "Separa tipos no agresivos (endometrioide G1–G2) de agresivos (seroso, células claras, carcinosarcoma) y LVSI sustancial (IIB); incluye IA3.",
            ),
            (
                "PERFIL MOLEC.",
                "Cuatro subgrupos con peso en estadio",
                "POLEmut tiene pronóstico excelente (IAmPOLEmut); p53abn asciende a IICmp53abn; MMRd indica síndrome de Lynch e inmunoterapia; NSMP usa receptores.",
            ),
            (
                "CENTINELA ICG",
                "Algoritmo quirúrgico laparoscópico",
                "Inyección cervical superficial y profunda de indocianina. Mapeo bilateral, ultraestadificación patológica y linfadenectomía lateral si falla.",
            ),
            (
                "SARCOMAS UTER.",
                "Sospecha previa y bloqueo en bloque",
                "Leiomiosarcoma, estroma endometrial y adenosarcoma. Prohibida morcelación no contenida; resección en bloque sin ooforectomía ni ganglios rutinarios.",
            ),
        ],
        nota="Si hay tumores múltiples o discordancia clínica, clasifica según algoritmo secuencial: POLEmut, luego MMRd, luego p53abn y finalmente NSMP.",
    )
    write_clinical_svg(
        "gyo-r3-b2-svg-cancer-ovario-iota",
        "Cáncer de ovario, trompa y peritoneo",
        "IOTA ADNEX y O-RADS · Estadificación · Citorreducción R0 vs neoadyuvancia · BRCA",
        [
            (
                "IOTA Y O-RADS",
                "Riesgo preoperatorio de masa anexial",
                "O-RADS US v2022 estratifica de 1 a 5 (4: 10–<50 %, 5: >=50 % malignidad). ADNEX estima riesgo de lesión limítrofe, I, II–IV y metastásica.",
            ),
            (
                "ESTADIO TEMPR.",
                "Estadificación completa sin ruptura",
                "Lavado peritoneal, histerectomía, salpingooforectomía bilateral, omentectomía infracólica, biopsias y linfadenectomía pélvica y paraaórtica.",
            ),
            (
                "R0 VS QNA",
                "Citorreducción primaria frente a intervalo",
                "Meta: enfermedad residual cero (R0). Si tumor irresecable o alto riesgo perioperatorio, quimioterapia neoadyuvante (3–4 ciclos) y cirugía de intervalo.",
            ),
            (
                "GENÉTICA Y PARP",
                "BRCA, HRD y terapia de mantenimiento",
                "Todo carcinoma epitelial de alto grado requiere estudio BRCA germinal/somático y HRD para guiar mantenimiento con inhibidores PARP tras platino.",
            ),
        ],
        nota="Evita la ruptura capsular intraoperatoria y la morcelación de masas sospechosas; refiere todo O-RADS 4–5 o CA-125 elevado a ginecología oncológica.",
    )
    write_clinical_svg(
        "gyo-r3-b2-svg-cancer-vulva-vagina",
        "Cáncer de vulva y vagina: FIGO 2021 y manejo",
        "FIGO 2021 vulva · Centinela <4 cm · GROINSS-V II · Vagina primaria y QRT",
        [
            (
                "FIGO 2021 VULVA",
                "Invasión estromal y corte de 5 mm",
                "IA <=2 cm e invasión <=1 mm; IB >2 cm o >1 mm. IIIA: ganglio <=5 mm o mucosa superior; IIIB >5 mm; IIIC extracapsular; IVB ganglio pélvico.",
            ),
            (
                "VULVECTOMÍA",
                "Márgenes y reconstrucción perineal",
                "Resección radical modificada buscando margen patológico libre >=8 mm (macroscópico 1–2 cm). Colgajos locales V-Y o Lotus si cierre a tensión.",
            ),
            (
                "CENT. Y GROIN.",
                "Unifocal <4 cm sin ingle palpable",
                "Doble trazador (tecnecio y colorante/ICG); bilateral si toca línea media. Con micrometástasis <=2 mm, radioterapia reemplaza disección (GROINSS-V II).",
            ),
            (
                "CÁNCER VAGINA",
                "Exclusión de primario cervical o vulvar",
                "Exige ausencia de cáncer cervical o vulvar en los últimos cinco años. Estadios tempranos seleccionados admiten cirugía; mayoría recibe QRT definitiva.",
            ),
        ],
        nota="Mide la invasión estromal vulvar desde la membrana basal de la cresta epitelial displásica adyacente más profunda (FIGO 2021).",
    )
    write_clinical_svg(
        "gyo-r3-b2-svg-ntg-figo-emaco",
        "Neoplasia trofoblástica gestacional (NTG)",
        "Criterios FIGO · Puntaje OMS · Monoquimioterapia · EMA-CO e inducción EP",
        [
            (
                "CRITERIOS NTG",
                "Diagnóstico postmolar por hCG",
                "Meseta en 4 mediciones en 3 sem, ascenso >=10 % en 3 en 2 sem, histología de coriocarcinoma/PSTT/ETT o persistencia sin embarazo.",
            ),
            (
                "PUNTAJE OMS",
                "Bajo riesgo <=6 vs alto riesgo >=7",
                "Evalúa edad, embarazo previo, intervalo, hCG, tamaño, sitio y número de metástasis y quimio previa. Estadio IV se trata siempre como alto riesgo.",
            ),
            (
                "BAJO RIESGO",
                "Monoquimioterapia curativa >95 %",
                "Puntaje <=6: metotrexato con rescate de folinato o actinomicina D IV. Consolidar con 2–3 ciclos adicionales tras normalizar hCG; evitar legrado repetido.",
            ),
            (
                "ALTO RIESGO",
                "EMA-CO y carga tumoral extrema",
                "Puntaje >=7: poliquimioterapia EMA-CO (etopósido, metotrexato, actinomicina D / ciclofosfamida, vincristina). Si carga masiva, inducción EP de baja dosis.",
            ),
        ],
        nota="Nunca biopsies metástasis vaginales de NTG por hemorragia masiva; ante hCG persistente o tumor de sitio placentario solicita referencia especializada.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b2-cancer-cervicouterino",
            "numero": 1,
            "anio": "R3",
            "bloque": 2,
            "estado": "educativo",
            "aprobado": None,
            "titulo": "Cáncer cervicouterino",
            "subtitulo": "Estadificación FIGO 2018 con imagen y ganglios, manejo conservador de fertilidad (conización y traquelectomía), histerectomía radical de Querleu-Morrow, impacto de LACC y SHAPE, quimiorradioterapia definitiva con braquiterapia y terapias blanco en enfermedad avanzada",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Esquema integral del cáncer cervicouterino R3: estadificación FIGO 2018 (estadios IA–IVB con IIIC1/IIIC2), clasificación quirúrgica de Querleu-Morrow (tipos A a D), algoritmos de preservación de fertilidad, lecciones de LACC y SHAPE y quimiorradioterapia definitiva con braquiterapia",
            "preguntaInicial": "Ingresa a consulta de oncología ginecológica una paciente de 31 años, nuligesta con deseo genésico, con biopsia de carcinoma epidermoide infiltrante de cérvix y pieza de conización que reporta invasión estromal de 6 mm, extensión horizontal de 14 mm, márgenes libres y ausencia de invasión linfovascular; en resonancia magnética pélvica no hay parametrios afectados ni adenopatías sospechosas. ¿Qué estadio FIGO 2018 asignas, qué opciones quirúrgicas permiten preservar fertilidad y por qué el abordaje laparoscópico de la histerectomía radical cambió tras el ensayo LACC?",
            "resumen": {
                "intro": "El cáncer cervicouterino continúa entre las principales causas de mortalidad oncológica femenina en México y representa una patología trazadora fundamental para el residente de tercer año de Ginecología y Obstetricia. La transición hacia la estadificación FIGO 2018, la precisión anatómica de la clasificación de Querleu-Morrow y la evidencia de ensayos aleatorizados determinantes como LACC y SHAPE exigen integrar imagen pélvica de alta resolución, biología ganglionar y selección quirúrgica rigurosa para maximizar la supervivencia global sin añadir morbilidad urinaria, linfática o gastrointestinal innecesaria.",
                "secciones": [
                    {
                        "titulo": "Epidemiología, histopatología y estadificación FIGO 2018 con imagen y ganglios",
                        "rotulos": [
                            "Subtipos histológicos y tamizaje",
                            "Estadio I: cortes microscópicos y de tamaño",
                            "Estadios II, III y IV con ganglios IIIC",
                            "Imagen estandarizada y sufijos r y p",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b2-svg-cancer-cervix",
                            "Mapa sintético de la estadificación FIGO 2018, los niveles laterales de Querleu-Morrow, los resultados de LACC y SHAPE y la quimiorradioterapia definitiva.",
                        ),
                        "puntos": [
                            "El carcinoma epidermoide constituye alrededor de 70 a 75 % de los casos, seguido del adenocarcinoma (20 a 25 %), relacionado predominantemente con genotipos de alto riesgo del virus del papiloma humano 16 y 18 y cofactores como tabaquismo o inmunosupresión. El diagnóstico definitivo exige biopsia dirigida con confirmación histológica; la invasión linfovascular se documenta siempre aparte por su valor pronóstico independiente.",
                            "La revisión FIGO 2018 eliminó el diámetro horizontal para estadio IA, conservando únicamente la profundidad de invasión estromal: IA1 <=3 mm y IA2 >3 a 5 mm. El estadio IB se subdivide en tres categorías según el diámetro tumoral mayor: IB1 (>=5 mm de invasión y <2 cm), IB2 (2 a <4 cm) e IB3 (>=4 cm limitado al cuello uterino).",
                            "El estadio II abarca extensión fuera del útero sin alcanzar la pared pélvica ni el tercio inferior vaginal (IIA1 <4 cm, IIA2 >=4 cm, IIB con invasión parametrial). Estadio III integra tercio inferior vaginal (IIIA), pared pélvica o hidronefrosis (IIIB) y ganglios pélvicos (IIIC1) o paraaórticos (IIIC2). Estadio IV incluye mucosa vesical o rectal confirmada por biopsia (IVA) y metástasis a distancia (IVB).",
                            "FIGO 2018 permite incorporar imagen (sufijo r) o patología (sufijo p) en cualquier estadio, documentando explícitamente el método empleado. La resonancia magnética pélvica evalúa tamaño tumoral, invasión estromal profunda y parametrios con máxima resolución; la tomografía por emisión de positrones con fluorodesoxiglucosa detecta compromiso ganglionar pélvico, paraaórtico y metástasis en enfermedad >=IB2 o localmente avanzada.",
                        ],
                    },
                    {
                        "titulo": "Estadios microinvasivos, preservación de fertilidad y lecciones del ensayo SHAPE",
                        "rotulos": [
                            "Manejo de estadios IA1 y IA2",
                            "Traquelectomía radical y criterios de selección",
                            "Resultados del ensayo SHAPE (2024)",
                            "Indicación de ganglio centinela pélvico",
                        ],
                        "puntos": [
                            "En estadio IA1 sin invasión linfovascular, la conización con márgenes endocervicales y ectocervicales negativos es suficiente si existe deseo de fertilidad; sin deseo genésico basta histerectomía extrafascial. Con invasión linfovascular en IA1 o en estadio IA2, la guía ESGO/ESTRO/ESP 2023 indica añadir evaluación ganglionar pélvica bilateral por mayor riesgo de metástasis ocultas.",
                            "La preservación de fertilidad mediante conización ampliada o traquelectomía radical (vaginal, abdominal o robótica según tamaño tumoral y experiencia del centro) se restringe a tumores <=2 cm, histología epidermoide, adenocarcinoma usual o adenoescamoso (excluyendo siempre neuroendocrino o tipo gástrico), distancia >=5 a 10 mm al orificio cervical interno y ausencia confirmada de enfermedad ganglionar.",
                            "El ensayo aleatorizado SHAPE (Plante, 2024) demostró que en cáncer cervicouterino de bajo riesgo (lesiones <=2 cm, invasión estromal <10 mm o <50 % por resonancia magnética, márgenes libres y ganglios pélvicos negativos) la histerectomía simple más evaluación ganglionar no fue inferior en recaída pélvica a la radical y redujo significativamente incontinencia y retención urinaria.",
                            "El mapeo de ganglio centinela con verde de indocianina y ultraestadificación patológica reemplaza de forma creciente a la linfadenectomía sistemática en estadios IA2 y IB1 seleccionados con mapeo bilateral exitoso. Si el mapeo falla en alguna hemipelvis, se realiza obligatoriamente linfadenectomía pélvica completa de ese lado, evitando morbilidad linfática innecesaria sin perder sensibilidad diagnóstica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 años con carcinoma epidermoide IB1 de 1.6 cm, invasión estromal de 7 mm, sin invasión linfovascular y resonancia sin ganglios ni parametrios, con paridad satisfecha, pregunta si requiere histerectomía radical tipo C2. ¿Qué evidencia guía tu respuesta?",
                            "respuesta": "No requiere resección tipo C2: el ensayo SHAPE (2024) respalda histerectomía extrafascial simple con evaluación ganglionar pélvica en lesiones <=2 cm de bajo riesgo seleccionadas, manteniendo control pélvico equivalente y disminuyendo sustancialmente disfunción vesical e incontinencia posoperatoria.",
                        },
                    },
                    {
                        "titulo": "Clasificación de Querleu-Morrow y controversia quirúrgica tras el ensayo LACC",
                        "rotulos": [
                            "Tipos A y B: medial y nivel ureteral",
                            "Tipos C1, C2 y D: preservación y radicalidad",
                            "Evidencia del ensayo LACC (2018)",
                            "Factores adyuvantes de Sedlis y Peters",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación quirúrgica y control estricto del campo operatorio en histerectomía radical abierta abdominal para prevenir contaminación tumoral y complicaciones infecciosas.",
                        ),
                        "puntos": [
                            "La actualización 2017 de Querleu-Morrow clasifica la histerectomía radical según el límite lateral tridimensional de resección parametrial: tipo A reseca medialmente al uréter con mínimo rodete vaginal; tipo B1 alcanza el nivel del uréter unroofeándolo y movilizándolo lateralmente con disección parcial vesicouterina y uterosacra y 10 mm de vagina; tipo B2 agrega linfadenectomía paracervical.",
                            "El tipo C1 es la histerectomía radical con preservación nerviosa autonómica: reseca el parametrio hasta la arteria iliaca interna separando cuidadosamente las ramas vesicales del plexo hipogástrico inferior para conservar micción espontánea. El tipo C2 sacrifica las fibras autonómicas en invasión extensa; el tipo D alcanza la pared pélvica lateral, incluyendo vasos iliacos internos o exenteración.",
                            "El ensayo LACC (Ramirez, 2018) demostró menor supervivencia libre de enfermedad (86 % frente a 96.5 % a 4.5 años) y menor supervivencia global con cirugía mínimamente invasiva frente a laparotomía abdominal en estadios IA1 con invasión linfovascular a IB1 e IB2. Por ello, ESGO/ESTRO/ESP y NCCN recomiendan vía abierta evitando manipulador intrauterino y diseminación en colpotomía.",
                            "Tras histerectomía radical se aplican los criterios de Sedlis (riesgo intermedio: combinación específica de invasión estromal profunda, invasión linfovascular y tamaño tumoral mayor) para indicar radioterapia pélvica externa adyuvante. Los criterios de Peters (alto riesgo: ganglios positivos, parametrio comprometido o márgenes vaginales positivos) exigen quimiorradioterapia adyuvante con cisplatino semanal.",
                        ],
                    },
                    {
                        "titulo": "Quimiorradioterapia definitiva y braquiterapia en enfermedad localmente avanzada",
                        "rotulos": [
                            "Indicaciones de IB3 a IVA",
                            "Cisplatino semanal y tiempo total",
                            "Braquiterapia adaptativa guiada por imagen",
                            "Rechazo de doble modalidad radical",
                        ],
                        "puntos": [
                            "Desde estadio IB3 (>=4 cm), IIA2, IIB hasta IVA, el tratamiento estándar curativo es quimiorradioterapia definitiva y nunca histerectomía radical de inicio. Antes de iniciar radioterapia debe descartarse compromiso ganglionar paraaórtico mediante tomografía por emisión de positrones o estadificación quirúrgica extraperitoneal cuando exista alta sospecha o adenopatía pélvica positiva que obligue a ampliar el campo.",
                            "La quimiorradioterapia combina radioterapia externa pélvica conformada (45 a 50.4 Gy, con refuerzo integrado simultáneo a ganglios macroscópicos positivos) y cisplatino intravenoso semanal a dosis de 40 mg/m² como agente radiosensibilizador (hasta cinco o seis ciclos según tolerancia renal y hematológica). El tiempo total desde la primera fracción externa hasta completar la braquiterapia nunca debe exceder ocho semanas (<=56 días).",
                            "La braquiterapia endocavitaria o intersticial adaptativa guiada por imagen de resonancia magnética constituye un componente insustituible para alcanzar dosis biológicamente equivalentes de 85 a 90 Gy al volumen tumoral de alto riesgo, respetando estrictamente las restricciones de dosis en vejiga, recto y sigmoides. Omitirla o sustituirla únicamente con refuerzo externo reduce drásticamente la supervivencia.",
                            "La planeación multidisciplinaria debe evitar activamente la suma de histerectomía radical seguida de quimiorradioterapia adyuvante, pues duplica la tasa de fístulas urinarias, estenosis ureteral, linfedema severo y morbilidad gastrointestinal crónica sin mejorar supervivencia. Si en congelación transoperatoria se halla un ganglio metastásico confirmado, se suspende la histerectomía radical y se remite a quimiorradioterapia definitiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una histerectomía radical abierta programada por estadio IB2 se obtiene un ganglio pélvico aumentado y la biopsia transoperatoria reporta metástasis de carcinoma epidermoide. ¿Cuál es la conducta correcta?",
                            "respuesta": "Abortar la histerectomía radical, completar estadificación ganglionar paraaórtica si procede para diseñar el campo de irradiación y referir a quimiorradioterapia definitiva con braquiterapia. Evitar cirugía radical más quimiorradioterapia minimiza morbilidad severa sin comprometer control oncológico.",
                        },
                    },
                    {
                        "titulo": "Enfermedad persistente, recurrente, metastásica e inmunoterapia blanco",
                        "rotulos": [
                            "Recaída central frente a pared pélvica",
                            "Primera línea sistémica con bevacizumab y pembrolizumab",
                            "Segunda línea y conjugados anticuerpo-fármaco",
                            "Cáncer cervicouterino durante el embarazo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Evolución de la terapia sistémica en cáncer cervicouterino metastásico o recurrente: quimioterapia con platino combinada con antiangiogénico e inhibición de punto de control inmunitario.",
                        ),
                        "ejercicio": {
                            "pregunta": "Una mujer de 48 años con recaída pélvica central de 3 cm aislada tras quimiorradioterapia definitiva hace 18 meses presenta fístula vesicovaginal pero sin metástasis ganglionares ni fijación a pared pélvica en resonancia ni tomografía por emisión de positrones. ¿Qué procedimiento ofrece intención curativa?",
                            "respuesta": "Exenteración pélvica anterior (o total si involucra recto) con derivación urinaria continente o conducto ileal en centro de alta especialidad, previa confirmación histológica de la recaída y exclusión estricta de enfermedad extrapélvica o pared pélvica fijada.",
                        },
                        "puntos": [
                            "En recaída pélvica central aislada tras quimiorradioterapia definitiva sin metástasis a distancia ni fijación a pared pélvica, la exenteración pélvica anterior, posterior o total con derivación urinaria o colostomía en centro especializado representa la única alternativa potencialmente curativa. Ante enfermedad adherida a pared pélvica, hidronefrosis bilateral o fístula extensa, suele preferirse tratamiento sistémico paliativo.",
                            "En enfermedad persistente, recurrente no rescatable o estadio IVB, el doblete platino-paclitaxel más bevacizumab (inhibidor del factor de crecimiento endotelial vascular) mejora la supervivencia global. Con base en el ensayo KEYNOTE-826, agregar pembrolizumab en tumores con expresión positiva del ligando de muerte programada-1 (puntaje combinado >=1) incrementa aún más la supervivencia libre de progresión y global.",
                            "En segunda línea tras progresión a platino, cemiplimab ha demostrado beneficio de supervivencia en pacientes no expuestas previamente a inmunoterapia, y los conjugados anticuerpo-fármaco como tisotumab vedotina amplían las opciones terapéuticas disponibles. La vigilancia estrecha de fístulas rectovaginales o vesicovaginales, hipertensión y eventos trombóticos es obligatoria bajo terapia antiangiogénica.",
                            "Cuando el diagnóstico ocurre durante la gestación, el manejo depende estrictamente de la edad gestacional, estadio FIGO y deseo materno tras sesión multidisciplinaria. Antes de la semana 20 en enfermedad avanzada se discute interrupción para iniciar quimiorradioterapia inmediata; en embarazo avanzado viable o con deseo de continuación, la quimioterapia neoadyuvante basada en platino permite diferir el parto.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones perioperatorias, vigilancia oncológica y calidad de vida",
                        "rotulos": [
                            "Morbilidad urinaria y linfática posquirúrgica",
                            "Complicaciones tardías de radioterapia",
                            "Esquema de seguimiento clínico sin sobreestudio",
                            "Cuidados de supervivencia y vacunación",
                        ],
                        "puntos": [
                            "Entre las complicaciones inmediatas y subagudas de la histerectomía radical destacan lesión ureteral inadvertida, disfunción vesical neurogénica por denervación autonómica con residuos posmiccionales altos, linfocele sintomático y linfedema crónico de miembros inferiores. La preservación nerviosa tipo C1, la profilaxis antitrombótica farmacológica extendida por cuatro semanas y la rehabilitación temprana de piso pélvico reducen secuelas funcionales.",
                            "Posterior a quimiorradioterapia pélvica pueden presentarse estenosis y acortamiento vaginal, dispareunia, cistitis y proctitis actínica hemorrágica, menopausia precoz e insuficiencia por fractura ósea pélvica. El uso temprano y constante de dilatadores vaginales, hidratantes locales, estrógenos vaginales cuando sea seguro y reemplazo hormonal sistémico en pacientes jóvenes con carcinoma epidermoide protege la calidad de vida.",
                            "La vigilancia clínica recomendada consiste en anamnesis dirigida a síntomas de alarma y exploración física con examen pélvico y rectovaginal cada tres a seis meses los primeros dos años, cada seis meses hasta el quinto año y posteriormente anual. La citología vaginal rutinaria posee muy bajo rendimiento tras radiación y las pruebas de imagen se solicitan ante síntomas o hallazgos clínicos.",
                            "En pacientes sin antecedente de vacunación previa y sometidas a manejo conservador, la vacuna contra el virus del papiloma humano puede considerarse para reducir reinfecciones por otros genotipos oncogénicos. Abordar salud sexual, prevención de osteoporosis, abandono definitivo del tabaco y soporte psicooncológico consolida la atención integral y a largo plazo de la sobreviviente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una sobreviviente de cáncer cervicouterino epidermoide estadio IIB tratada hace ocho meses con quimiorradioterapia definitiva consulta por sofocos intensos y sequedad vaginal severa. ¿Qué intervención terapéutica es segura y recomendada?",
                            "respuesta": "Ofrecer terapia hormonal menopáusica sistémica individualizada (estrógenos más progestágeno si útero intacto, pues el carcinoma epidermoide cervical no es hormonodependiente) junto con hidratantes, dilatadores vaginales y lubricación tópica para prevenir estenosis y mejorar calidad de vida.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen terapéutico del cáncer cervicouterino según estadio FIGO 2018",
                    "columnas": ["Estadio FIGO 2018", "Criterio principal", "Tratamiento estándar", "Consideración clave"],
                    "filas": [
                        ["IA1 sin invasión LV", "Invasión <=3 mm", "Conización o histerectomía A", "Márgenes libres; preserva fertilidad"],
                        ["IA1 LV+ / IA2 / IB1 bajo", "Invasión <=5 mm o <2 cm", "Conización/traquelectomía o simple (SHAPE) + ganglios", "Centinela bilateral; vía abierta si radical"],
                        ["IB1 alto / IB2 / IIA1", "<4 cm sin parametrio", "Histerectomía radical B2–C1 abierta + ganglios", "No usar vía laparoscópica (LACC)"],
                        ["IB3 – IVA (incl. IIIC)", ">=4 cm, parametrio o ganglios+", "QRT externa + cisplatino semanal + braquiterapia", "Completar <=56 días; evitar cirugía radical"],
                        ["Recaída / IVB", "Fístula central aislada o metástasis", "Exenteración (si central) o platino+taxano+bevacizumab+pembrolizumab", "Verificar PD-L1 >=1 y descartar fístula activa"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar histerectomía radical laparoscópica o robótica fuera de protocolo en estadios IB1–IB2 ignorando el incremento de recaída y muerte del ensayo LACC.",
                    "Realizar histerectomía radical en una paciente con tumor >=4 cm (IB3), invasión parametrial (IIB) o metástasis ganglionar confirmada transoperatoriamente (IIIC).",
                    "Prolongar la quimiorradioterapia definitiva más allá de 56 días u omitir la braquiterapia guiada por imagen, desplomando la tasa de curación pélvica.",
                    "Desestimar criterios de Peters (ganglios, parametrios o márgenes positivos) y omitir quimiorradioterapia adyuvante posquirúrgica cuando están presentes.",
                    "Administrar bevacizumab en pacientes con fístula vesicovaginal o rectovaginal activa sin valoración previa del riesgo hemorrágico y de perforación.",
                    "Indicar traquelectomía radical sin verificar distancia al orificio cervical interno ni excluir histologías neuroendocrinas de alto riesgo.",
                    "Omitir evaluación de ganglios paraaórticos por imagen o cirugía en enfermedad localmente avanzada con ganglios pélvicos positivos antes de definir campos de radiación.",
                ],
                "perlas": [
                    "En FIGO 2018 el estadio IA depende exclusivamente de la profundidad de invasión (<=3 mm y >3–5 mm); la extensión horizontal ya no cambia el estadio.",
                    "La presencia de ganglios pélvicos metastásicos asigna estadio IIIC1 y los paraaórticos IIIC2, añadiendo sufijo r (imagen) o p (patología).",
                    "La clasificación de Querleu-Morrow tipo C1 separa y preserva las ramas nerviosas vesicales del plexo hipogástrico inferior, disminuyendo vejiga neurogénica.",
                    "SHAPE (2024) respalda histerectomía simple más evaluación ganglionar en lesiones <=2 cm de bajo riesgo seleccionadas, con menor morbilidad urinaria.",
                    "El carcinoma epidermoide cervical no depende de hormonas: en mujeres jóvenes posradioterapia, la terapia hormonal menopáusica es segura y beneficiosa.",
                    "En recaída metastásica o persistente con puntaje combinado PD-L1 >=1, platino-paclitaxel más pembrolizumab con o sin bevacizumab mejora la supervivencia.",
                    "La citología rutinaria posradiación tiene bajo rendimiento diagnóstico; la vigilancia clínica pélvica y la exploración dirigida detectan la mayoría de recaídas.",
                ],
            },
            "guion": {
                "entrada": "Comenzamos Ginecología Oncológica R3 con cáncer cervicouterino. En este tema integrarás estadificación FIGO 2018, preservación de fertilidad, histerectomía radical de Querleu-Morrow bajo las lecciones de LACC y SHAPE, quimiorradioterapia definitiva y terapias sistémicas actuales.",
                "puentes": [
                    "Iniciemos revisando la histopatología y los criterios actualizados de estadificación FIGO 2018 apoyados en imagen y ganglios.",
                    "Ahora definamos cuándo es seguro preservar fertilidad y en qué pacientes el ensayo SHAPE permite simplificar la cirugía.",
                    "Revisemos la anatomía de la clasificación de Querleu-Morrow, por qué volvió la vía abierta tras LACC y qué criterios dictan adyuvancia.",
                    "Pasemos a la quimiorradioterapia definitiva con cisplatino semanal y braquiterapia guiada por imagen para enfermedad localmente avanzada.",
                    "Abordemos la enfermedad recurrente o metastásica, la exenteración de rescate y las combinaciones con bevacizumab e inmunoterapia.",
                    "Cerremos con complicaciones quirúrgicas y actínicas, seguimiento clínico racional y calidad de vida en la sobreviviente.",
                ],
                "cierre": "Cada decisión en cáncer cervicouterino busca una sola modalidad curativa óptima: cirugía abierta bien seleccionada o quimiorradioterapia completada en ocho semanas con braquiterapia.",
            },
            "tarjetas": [
                card("¿Qué cambio crítico introdujo la estadificación FIGO 2018 en los estadios microinvasivos IA1 y IA2 de cérvix?", "Eliminó la extensión horizontal; ahora IA1 es invasión <=3 mm e IA2 >3 a 5 mm, independientemente del ancho superficial de la lesión."),
                card("¿Qué cortes de tamaño distinguen los subestadios IB1, IB2 e IB3 en el cáncer cervicouterino según FIGO 2018?", "IB1: invasión >=5 mm y tumor <2 cm; IB2: 2 a <4 cm; IB3: tumor >=4 cm limitado al cuello uterino."),
                card("¿Cómo clasifica FIGO 2018 la afectación ganglionar pélvica y paraaórtica, y qué significan los sufijos r y p?", "IIIC1 indica ganglios pélvicos metastásicos y IIIC2 paraaórticos; el sufijo r denota hallazgo por imagen y p confirmación patológica."),
                card("En la clasificación de Querleu-Morrow 2017, ¿qué diferencia anatómica separa a las histerectomías radicales tipo C1 y C2?", "C1 preserva las ramas autonómicas vesicales del plexo hipogástrico inferior al resecar parametrio hasta iliaca interna; C2 sacrifica dichos nervios."),
                card("¿Cuál fue el hallazgo determinante del ensayo aleatorizado LACC (Ramirez, 2018) en cáncer cervicouterino temprano?", "La cirugía mínimamente invasiva presentó menor supervivencia libre de enfermedad y global comparada con laparotomía abierta en IA1 LV+ a IB1/IB2."),
                card("¿Qué pacientes con cáncer cervicouterino califican para histerectomía simple según el ensayo SHAPE (2024)?", "Lesiones <=2 cm, invasión estromal <10 mm (<50 % en resonancia), márgenes libres y ganglios negativos, manteniendo control pélvico con menos morbilidad urinaria."),
                card("¿Qué criterios definen el grupo de alto riesgo de Peters que obliga a quimiorradioterapia adyuvante posquirúrgica?", "Ganglios linfáticos pélvicos positivos, invasión parametrial o márgenes quirúrgicos positivos en la pieza de histerectomía radical."),
                card("¿Qué tríada integra el esquema curativo estándar de enfermedad localmente avanzada (IB3–IVA) y cuál es su límite temporal?", "Radioterapia externa pélvica, cisplatino semanal (40 mg/m²) y braquiterapia adaptativa guiada por imagen, completando todo en <=56 días (ocho semanas)."),
                card("¿Qué debe hacerse si en una histerectomía radical programada se confirma metástasis ganglionar pélvica en corte congelado?", "Suspender la histerectomía radical, evaluar ganglios paraaórticos y remitir a quimiorradioterapia definitiva, evitando sumar dos modalidades radicales."),
                card("¿Qué agentes biológicos transformaron la primera línea del cáncer cervicouterino persistente, recurrente o IVB (KEYNOTE-826)?", "Bevacizumab sumado a platino-paclitaxel y pembrolizumab en tumores con expresión PD-L1 (puntaje combinado >=1), prolongando supervivencia global."),
                card("¿Qué contraindicaciones histológicas excluyen la traquelectomía radical en una paciente joven con lesión cervical <=2 cm?", "Tumores neuroendocrinos o de células pequeñas, adenocarcinoma de tipo gástrico, ganglios positivos o proximidad insuficiente (<5–10 mm) al orificio interno."),
                card("¿Es segura la terapia hormonal menopáusica en una mujer de 38 años tras quimiorradioterapia por carcinoma epidermoide cervical?", "Sí; el carcinoma epidermoide cervical no es hormonodependiente, por lo que la terapia hormonal alivia síntomas vasomotores y protege hueso y vagina."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 39 años presenta carcinoma epidermoide cervical de 3.2 cm confinado al cérvix en resonancia magnética pélvica, pero la tomografía por emisión de positrones muestra dos ganglios iliacos externos hipermetabólicos sospechosos y biopsia guiada confirma metástasis. ¿Cuál es su estadio FIGO 2018?",
                    [
                        ("IB2r", False, "Aunque el tumor cervical mide entre 2 y <4 cm, la confirmación de metástasis ganglionar pélvica asciende el estadio a IIIC1."),
                        ("IIIC1p", True, "Exacto: la metástasis ganglionar pélvica confirmada por patología asigna estadio IIIC1 con sufijo p según FIGO 2018."),
                        ("IIIC2r", False, "IIIC2 corresponde exclusivamente a ganglios paraaórticos metastásicos, no iliacos externos pélvicos."),
                        ("IVB", False, "Los ganglios pélvicos y paraaórticos no se estadifican como metástasis a distancia IVB en cáncer cervicouterino."),
                    ],
                ),
                preg(
                    2,
                    "Según la actualización 2017 de la clasificación de Querleu-Morrow, ¿cuál es el rasgo distintivo del tipo B1 frente al tipo C1?",
                    [
                        ("El tipo B1 reseca el parametrio medial al uréter sin rodete vaginal", False, "Esa descripción corresponde al tipo A (extrafascial), no al B1."),
                        ("El tipo B1 moviliza y reseca a nivel del uréter sin llegar a la arteria iliaca interna, mientras C1 alcanza el origen iliaca interna preservando nervios", True, "Correcto: B1 es radical modificada a nivel ureteral y C1 llega al origen vascular interno conservando fibras autonómicas vesicales."),
                        ("El tipo B1 sacrifica siempre las fibras nerviosas vesicales del plexo hipogástrico", False, "El sacrificio autonómico caracteriza al tipo C2, no al B1 ni al C1."),
                        ("El tipo B1 incluye resección de la pared pélvica lateral y vasos iliacos internos", False, "La extensión a pared pélvica corresponde al tipo D."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente de 36 años con carcinoma epidermoide cervical IB1 de 1.5 cm, invasión estromal de 6 mm, ausencia de invasión linfovascular y ganglios negativos en resonancia desea evitar sobretratamiento; no desea fertilidad futura. ¿Qué hallazgo del ensayo SHAPE (2024) apoya tu decisión?",
                    [
                        ("La histerectomía simple con evaluación ganglionar no fue inferior en recaída pélvica y causó menor incontinencia y retención urinaria", True, "Exacto: SHAPE respaldó la desescalada quirúrgica segura en lesiones <=2 cm de bajo riesgo estrictamente seleccionadas."),
                        ("La quimiorradioterapia definitiva superó a la cirugía en supervivencia libre de enfermedad para tumores de 1.5 cm", False, "En lesiones de bajo riesgo <=2 cm la cirugía sigue siendo estándar; SHAPE comparó simple frente a radical."),
                        ("La vía laparoscópica radical demostró superioridad en supervivencia global frente a la abierta", False, "Al contrario, LACC mostró peores resultados oncológicos con cirugía mínimamente invasiva radical."),
                        ("No es necesario evaluar ganglios pélvicos cuando el tumor mide menos de 2 cm", False, "SHAPE sí incluyó evaluación ganglionar pélvica sistemática o centinela para excluir IIIC1."),
                    ],
                ),
                preg(
                    4,
                    "¿Por qué se prefiere el abordaje abdominal abierto sobre la laparoscopía para la histerectomía radical en estadios IB1 de alto riesgo e IB2?",
                    [
                        ("Porque el ensayo LACC reportó mayor riesgo de recaída y menor supervivencia global con cirugía mínimamente invasiva", True, "Correcto: LACC (2018) demostró peor supervivencia libre de enfermedad y global en la rama laparoscópica o robótica."),
                        ("Porque la laparoscopía impide identificar ambos uréteres pélvicos", False, "Técnicamente es factible, pero el problema demostrado por LACC es de desenlace oncológico."),
                        ("Porque la histerectomía radical abierta no requiere sondaje vesical posoperatorio", False, "La disfunción vesical depende de la preservación nerviosa (C1), no del acceso abdominal."),
                        ("Porque la laparotomía elimina la necesidad de estudiar ganglios pélvicos", False, "La evaluación ganglionar es obligatoria en ambos abordajes."),
                    ],
                ),
                preg(
                    5,
                    "Una mujer de 46 años con cáncer cervicouterino estadio IIB (invasión parametrial bilateral sin hidronefrosis) inicia radioterapia externa pélvica con cisplatino semanal 40 mg/m². ¿Qué elemento adicional es indispensable y en qué plazo total debe concluir?",
                    [
                        ("Añadir braquiterapia guiada por imagen y finalizar todo el tratamiento en <=56 días (ocho semanas)", True, "Exacto: la braquiterapia alcanza dosis curativas al tumor de alto riesgo y respetar <=56 días evita repoblación tumoral."),
                        ("Realizar histerectomía radical cuatro semanas después de la radioterapia externa en todos los casos", False, "La cirugía radical adyuvante rutinaria tras QRT no mejora supervivencia y eleva fístulas y morbilidad severa."),
                        ("Sustituir braquiterapia por quimioterapia oral de mantenimiento por seis meses", False, "La braquiterapia endocavitaria o intersticial es irremplazable en enfermedad localmente avanzada."),
                        ("Fraccionar el tratamiento durante 14 semanas para minimizar toxicidad mucosa", False, "Superar ocho semanas reduce significativamente el control local pélvico y la supervivencia."),
                    ],
                ),
                preg(
                    6,
                    "En una pieza de histerectomía radical por carcinoma epidermoide IB2 se reporta tumor de 3.0 cm, invasión estromal de 75 %, ganglios pélvicos negativos, parametrios libres y márgenes vaginales negativos con 12 mm de distancia, además de invasión linfovascular presente. ¿Cómo se estratifica el riesgo adyuvante?",
                    [
                        ("Alto riesgo (Peters): requiere quimiorradioterapia con cisplatino semanal", False, "Peters exige ganglios positivos, parametrio invadido o márgenes positivos, ninguno presente en este caso."),
                        ("Riesgo intermedio (Sedlis): indicada radioterapia pélvica externa adyuvante", True, "Correcto: combinación de invasión estromal profunda, invasión linfovascular y tamaño tumoral cumple criterios de Sedlis."),
                        ("Riesgo nulo: solo vigilancia anual con citología de cúpula", False, "Cumple criterios de Sedlis para recaída pélvica; omitir radioterapia adyuvante incrementa recurrencias locales."),
                        ("Requiere exenteración pélvica complementaria inmediata", False, "La exenteración se reserva para recaídas centrales tras radioterapia previa o enfermedad IV seleccionada."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 52 años con adenocarcinoma cervical metastásico pulmonar (IVB) y puntaje combinado de PD-L1 de 10 inicia primera línea sistémica. Según el ensayo KEYNOTE-826, ¿qué esquema maximiza la supervivencia global?",
                    [
                        ("Monoterapia con cisplatino oral cada 21 días", False, "No existe cisplatino oral estándar ni la monoterapia alcanza los resultados de la terapia combinada."),
                        ("Platino más paclitaxel con pembrolizumab, considerando agregar bevacizumab si no hay contraindicación", True, "Exacto: KEYNOTE-826 demostró mejora significativa en supervivencia libre de progresión y global al añadir pembrolizumab en PD-L1 >=1."),
                        ("Histerectomía radical abierta seguida de tamoxifeno", False, "En enfermedad IVB la cirugía radical no cura y el cáncer cervical no responde a tamoxifeno."),
                        ("Radioterapia de pelvis completa como única terapia", False, "La enfermedad metastásica exige terapia sistémica; la radioterapia se reserva para paliación local."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 29 años, nuligesta, con carcinoma epidermoide cervical estadio IB1 de 1.3 cm, márgenes negativos en cono, invasión linfovascular ausente y resonancia sin compromiso ganglionar ni parametrial desea embarazo futuro. ¿Cuál de las siguientes situaciones CONTRAINDICARÍA una traquelectomía radical?",
                    [
                        ("Tumor epidermoide bien diferenciado de 1.3 cm", False, "Es un candidato ideal si los ganglios son negativos y el margen craneal es suficiente."),
                        ("Histología de carcinoma neuroendocrino de células pequeñas", True, "Correcto: los tumores neuroendocrinos son sumamente agresivos y excluyen cirugía preservadora de fertilidad."),
                        ("Deseo reproductivo confirmado y apego a vigilancia estrecha", False, "Precisamente son requisitos indispensables para ofrecer traquelectomía radical."),
                        ("Ausencia de invasión linfovascular en la pieza de conización", False, "La ausencia de invasión linfovascular favorece el pronóstico conservador."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Estadio IB2 frente a IIIC1 en paciente joven con sangrado poscoital",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 38 años con sangrado poscoital de cuatro meses. Especuloscopía: tumor exofítico cervical de 3.3 cm limitado al cérvix, parametrios aparentemente libres al tacto rectovaginal. La biopsia confirma carcinoma epidermoide invasor. ¿Qué estudio define mejor la extensión local y ganglionar antes de elegir tratamiento?",
                        "opciones": [
                            {
                                "t": "Resonancia magnética pélvica de alta resolución y tomografía por emisión de positrones o estadificación ganglionar",
                                "ok": True,
                                "fb": "Correcto. La resonancia define tamaño exacto y parametrios, mientras la evaluación ganglionar detecta enfermedad IIIC1/IIIC2 que cambia radicalmente la modalidad terapéutica.",
                                "ir": "n2",
                            },
                            {
                                "t": "Colposcopía repetida y citología de control en seis meses",
                                "ok": False,
                                "fb": "Ya existe diagnóstico histológico de carcinoma invasor macroscópico; retrasar estadificación permite progresión.",
                                "ir": "n2",
                            },
                            {
                                "t": "Histerectomía radical laparoscópica inmediata sin estudios de extensión",
                                "ok": False,
                                "fb": "Incorrecto: omite descartar metástasis ganglionares y emplea vía laparoscópica desaconsejada por LACC.",
                                "ir": "n2",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La resonancia reporta tumor de 3.5 cm sin parametrios afectados ni hidronefrosis, con un ganglio iliaco interno derecho de 1.4 cm sospechoso; ganglios paraaórticos negativos. La punción guiada confirma metástasis ganglionar. ¿Qué estadio FIGO 2018 corresponde y cuál es el tratamiento de elección?",
                        "opciones": [
                            {
                                "t": "Estadio IIIC1p; quimiorradioterapia definitiva con cisplatino semanal y braquiterapia guiada por imagen",
                                "ok": True,
                                "fb": "Excelente. Con ganglio pélvico positivo confirmado se evita cirugía radical y se indica quimiorradioterapia definitiva completada en <=56 días.",
                                "ir": "n3",
                            },
                            {
                                "t": "Estadio IB2; histerectomía radical tipo C1 abierta seguida de quimiorradioterapia",
                                "ok": False,
                                "fb": "La metástasis ganglionar reclasifica a IIIC1p; combinar cirugía radical y quimiorradioterapia duplica fístulas y morbilidad sin beneficio.",
                                "ir": "n3",
                            },
                            {
                                "t": "Estadio IB3; hormonoterapia neoadyuvante por tres meses",
                                "ok": False,
                                "fb": "Ni corresponde al tamaño ni el carcinoma epidermoide responde a hormonoterapia.",
                                "ir": "n3",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "La paciente completa radioterapia externa pélvica con cisplatino semanal y braquiterapia en 49 días, logrando respuesta radiológica completa a los tres meses. Presenta sofocos moderados y preocupación por dispareunia. ¿Qué plan de seguimiento y calidad de vida indicas?",
                        "opciones": [
                            {
                                "t": "Revisión clínica cada 3–6 meses los primeros dos años, dilatadores vaginales y valoración de terapia hormonal menopáusica",
                                "ok": True,
                                "fb": "Adecuado. Se ajusta a ESGO/ESTRO/ESP 2023 y atiende secuelas actínicas de manera segura en carcinoma epidermoide.",
                                "ir": "fin",
                            },
                            {
                                "t": "Tomografía corporal total y citología vaginal trimestral de por vida",
                                "ok": False,
                                "fb": "La imagen de rutina sin síntomas no mejora supervivencia y la citología postradiación tiene bajo rendimiento.",
                                "ir": "fin",
                            },
                            {
                                "t": "Prohibir cualquier estrógeno sistémico o local de por vida",
                                "ok": False,
                                "fb": "El carcinoma epidermoide cervical no es dependiente de hormonas; prohibir estrógenos deteriora innecesariamente su calidad de vida.",
                                "ir": "fin",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la toma de decisiones en cáncer cervicouterino: estadificación FIGO 2018 precisa, abandono de la doble modalidad radical, quimiorradioterapia completada en <=56 días con braquiterapia y cuidado integral de la sobreviviente.",
                    },
                },
            },
            "guias": [
                {"nombre": "FIGO 2018 Cervical Cancer Staging — Bhatla et al. (IJGO)", "anio": 2019, "url": "https://doi.org/10.1002/ijgo.12749"},
                {"nombre": "ESGO/ESTRO/ESP Guidelines for Cervical Cancer — Update 2023", "anio": 2023, "url": "https://doi.org/10.1136/ijgc-2023-004429"},
                {"nombre": "Querleu-Morrow Classification Update 2017 (Ann Surg Oncol)", "anio": 2017, "url": "https://doi.org/10.1245/s10434-017-6031-z"},
                {"nombre": "SHAPE Trial — Simple vs Radical Hysterectomy (Plante et al., NEJM)", "anio": 2024, "url": "https://doi.org/10.1056/NEJMoa2308900"},
                {"nombre": "LACC Trial — Minimally Invasive vs Open Radical Hysterectomy (NEJM)", "anio": 2018, "url": "https://doi.org/10.1056/NEJMoa1806395"},
            ],
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b2-cancer-endometrio-sarcomas",
            "numero": 2,
            "anio": "R3",
            "bloque": 2,
            "estado": "educativo",
            "aprobado": None,
            "titulo": "Cáncer de endometrio y sarcomas uterinos",
            "subtitulo": "Estadificación molecular FIGO 2023 (POLEmut, MMRd, p53abn y NSMP), cirugía mínimamente invasiva y mapeo de ganglio centinela con indocianina, estratificación ESGO/ESTRO/ESP 2025, preservación de fertilidad y manejo seguro de sarcomas uterinos sin morcelación",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo R3 de cáncer de endometrio y sarcomas uterinos: clasificación molecular integrada FIGO 2023, mapeo laparoscópico bilateral de ganglio centinela con indocianina, algoritmo ante fallo de mapeo, criterios de adyuvancia ESGO 2025 y prevención de morcelación en sarcomas",
            "preguntaInicial": "Se evalúa a una paciente de 62 años con sangrado posmenopáusico y biopsia por aspiración que reporta carcinoma endometrioide grado 2. Tras histerectomía laparoscópica con ganglio centinela bilateral negativo, el informe definitivo muestra invasión miometrial de 40 %, invasión linfovascular sustancial y perfil molecular con mutación patogénica del dominio exonucleasa de POLE, además de expresión alterada de p53. ¿Cómo se clasifica en FIGO 2023, qué perfil molecular prevalece y por qué difiere radicalmente de una mujer con tumor p53abn puro?",
            "resumen": {
                "intro": "El cáncer de endometrio es la neoplasia ginecológica más frecuente en países de ingreso alto y muestra incidencia creciente en México asociada con obesidad, síndrome metabólico, anovulación crónica y exposición estrogénica sin oposición. La estadificación FIGO 2023 y las guías ESGO/ESTRO/ESP 2025 abandonaron la visión puramente anatómica al integrar histología, invasión linfovascular y los cuatro grupos moleculares del Atlas del Genoma del Cáncer. Por su parte, los sarcomas uterinos exigen sospecha preoperatoria cuidadosa para evitar morcelación inadvertida y siembra peritoneal.",
                "secciones": [
                    {
                        "titulo": "Evaluación diagnóstica inicial y estadificación integrada FIGO 2023",
                        "rotulos": [
                            "Sangrado posmenopáusico y biopsia",
                            "Estadio I: no agresivos, agresivos e IA3",
                            "Estadio II: invasión cervical, LVSI e IIC",
                            "Estadios III y IV con micrometástasis",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b2-svg-endometrio-molecular",
                            "Esquema comparativo de FIGO 2023, la jerarquía molecular POLEmut/MMRd/p53abn/NSMP, el mapeo de ganglio centinela con indocianina y los principios en sarcomas uterinos.",
                        ),
                        "puntos": [
                            "En sangrado posmenopáusico, un grosor endometrial transvaginal <=4 mm conlleva muy bajo riesgo de carcinoma y permite vigilancia salvo recurrencia del sangrado; si es >4 mm, mal definido o persiste clínica sospechosa, se practica biopsia ambulatoria endometrial o histeroscopía con biopsia dirigida, especialmente ante sospecha de pólipo endometrial o lesión focal.",
                            "FIGO 2023 distingue tipos histológicos no agresivos (endometrioide grados 1 y 2) de agresivos (endometrioide grado 3, seroso, células claras, indiferenciado, mixto y carcinosarcoma). IA1 limita la lesión al pólipo o endometrio; IA2 invade <50 % del miometrio; IB >=50 %; IC es agresivo sin invasión miometrial; IA3 define sincronía endometrioide de bajo grado útero-ovárica favorable sin ruptura capsular.",
                            "El estadio II incorpora factores no anatómicos determinantes: IIA corresponde a invasión del estroma cervical en histología no agresiva; IIB indica invasión linfovascular sustancial (>=5 vasos afectados en al menos una laminilla o áreas extensas) en tipo no agresivo; IIC agrupa cualquier tipo histológico agresivo que presente invasión miometrial, independientemente de su profundidad.",
                            "En estadio III, IIIA1 abarca ovario o trompa, IIIA2 serosa uterina, IIIB1 vagina o parametrio y IIIB2 peritoneo pélvico (descendido desde IVB antiguo). IIIC1 divide metástasis ganglionar pélvica en micrometástasis (IIIC1i, 0.2 a 2 mm) y macrometástasis (IIIC1ii, >2 mm); IIIC2 hace lo propio en ganglios paraaórticos. IVA invade mucosa vesical o rectal y IVB metástasis abdominales o distantes.",
                        ],
                    },
                    {
                        "titulo": "Clasificación molecular TCGA, algoritmo secuencial y síndrome de Lynch",
                        "rotulos": [
                            "POLEmut: pronóstico excelente y desescalada",
                            "MMRd e investigación de síndrome de Lynch",
                            "p53abn: biología agresiva y ascenso a IICm",
                            "NSMP y clasificadores múltiples",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-genetica-farmacogenomica",
                            "Integración de perfiles moleculares germinales y somáticos en cáncer de endometrio: secuenciación POLE, inmunohistoquímica de proteínas reparadoras y estudio de síndrome de Lynch.",
                        ),
                        "puntos": [
                            "Los tumores con mutación patogénica del dominio exonucleasa de POLE (ultramutados, aproximadamente 5 a 10 % de los casos) tienen un pronóstico excepcionalmente favorable aun con alto grado histológico o invasión linfovascular. En FIGO 2023 se designan IAmPOLEmut si están confinados al útero o cérvix, permitiendo desescalar quimioterapia y radioterapia adyuvante según guías vigentes.",
                            "Los carcinomas con deficiencia en reparación de errores de emparejamiento (MMRd, alrededor de 25 a 30 %, pérdida nuclear de MLH1, MSH2, MSH6 o PMS2) obligan a descartar hipermetilación somática del promotor de MLH1 cuando falta MLH1/PMS2; sin metilación o ante pérdida de MSH2/MSH6/PMS2 se solicita consejo genético por síndrome de Lynch y se predice alta respuesta a inmunoterapia.",
                            "El subgrupo con p53 anormal (p53abn, 15 a 20 %, sobreexpresión difusa >=80 % o patrón nulo completo en inmunohistoquímica) muestra el peor pronóstico e incluye la mayoría de carcinomas serosos y carcinosarcomas. Un tumor confinado al útero con cualquier invasión miometrial y p53abn se reclasifica a estadio IICmp53abn, exigiendo terapia adyuvante intensificada.",
                            "El perfil sin alteración molecular específica (NSMP, 40 a 50 % restante) exhibe pronóstico intermedio modulado por receptores de estrógeno, grado, invasión miometrial y linfovascular. Ante clasificadores múltiples simultáneos (como POLEmut coexistiendo con p53abn o MMRd), la jerarquía diagnóstica prioriza primero POLEmut, seguido de MMRd, después p53abn y finalmente NSMP.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 48 años con carcinoma endometrioide grado 1 presenta pérdida aislada de MSH6 en inmunohistoquímica tumoral y antecedente paterno de cáncer de colon a los 49 años. ¿Qué estudio sigue y qué importancia terapéutica futura tiene MMRd?",
                            "respuesta": "Referir a genética para estudio germinal de síndrome de Lynch (no se realiza prueba de metilación de MLH1 ante pérdida aislada de MSH6). Además, en enfermedad avanzada o recurrente, MMRd predice alta eficacia de inmunoterapia con pembrolizumab o dostarlimab junto con quimioterapia.",
                        },
                    },
                    {
                        "titulo": "Estadificación quirúrgica laparoscópica y algoritmo de ganglio centinela",
                        "rotulos": [
                            "Superioridad de la vía mínimamente invasiva",
                            "Técnica de inyección cervical con indocianina",
                            "Algoritmo ante fallo de mapeo hemipélvico",
                            "Ultraestadificación patológica",
                        ],
                        "puntos": [
                            "A diferencia del cáncer cervicouterino, en cáncer de endometrio la cirugía mínimamente invasiva (laparoscopía convencional o asistida por robot) es el estándar preferido tras los ensayos LAP2 y LACE, pues ofrece resultados oncológicos equivalentes con menor sangrado, infección de herida, trombosis y estancia hospitalaria respecto a laparotomía, evitando siempre cualquier fragmentación o morcelación uterina.",
                            "La intervención incluye lavado peritoneal citológico (informativo, fuera del estadio FIGO), histerectomía extrafascial total y salpingooforectomía bilateral; en carcinoma seroso, células claras o carcinosarcoma se añade omentectomía infracólica y biopsias peritoneales. La técnica de ganglio centinela emplea verde de indocianina inyectado en el cérvix a las 3 y 9 horas (superficial a 1–3 mm y profundo a 1–2 cm).",
                            "Siguiendo el algoritmo estandarizado del Memorial Sloan Kettering, cualquier ganglio aumentado o macroscópicamente sospechoso debe resecarse sin importar si capta colorante. Si no se logra mapear un ganglio centinela en alguna hemipelvis, es obligatorio completar la linfadenectomía pélvica sistemática de ese lado específico; en alto riesgo se individualiza evaluación paraaórtica.",
                            "El procesamiento patológico mediante ultraestadificación (cortes seriados finos teñidos con hematoxilina-eosina e inmunohistoquímica para citoqueratinas) incrementa sustancialmente la detección de micrometástasis (0.2 a 2 mm, estadio IIIC1i) y células tumorales aisladas (<0.2 mm, que no cambian el estadio a IIIC pero se documentan cuidadosamente en el informe anatomopatológico).",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una estadificación laparoscópica por carcinoma endometrioide grado 2 con verde de indocianina identificas un ganglio centinela derecho de aspecto sano, pero no hay captación izquierda y palpas un ganglio iliaco externo izquierdo duro de 1.8 cm. ¿Qué conducta quirúrgica exige el algoritmo?",
                            "respuesta": "Resecar de inmediato el ganglio sospechoso izquierdo para estudio patológico, enviar el ganglio centinela derecho a ultraestadificación y completar obligatoriamente la linfadenectomía pélvica sistemática izquierda por fallo de mapeo en esa hemipelvis.",
                        },
                    },
                    {
                        "titulo": "Adyuvancia según riesgo ESGO/ESTRO/ESP 2025 y terapias blanco en enfermedad avanzada",
                        "rotulos": [
                            "Grupos de bajo y riesgo intermedio",
                            "Riesgo alto-intermedio y alto riesgo",
                            "Inmunoterapia en primera línea avanzada",
                            "Preservación de fertilidad en endometrioide G1",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Terapias blanco en carcinoma endometrial avanzado o recurrente: combinación de quimioterapia con inhibidores de punto de control inmunitario en MMRd y antiangiogénicos con inmunoterapia en enfermedad competente.",
                        ),
                        "ejercicio": {
                            "pregunta": "Una mujer de 32 años con deseo genésico presenta adenocarcinoma endometrioide grado 1 en biopsia histeroscópica. La resonancia magnética pélvica no muestra invasión miometrial ni enfermedad anexial o ganglionar. ¿Qué seguimiento requiere si elige manejo preservador con dispositivo intrauterino de levonorgestrel?",
                            "respuesta": "Muestreo endometrial cada tres a seis meses para documentar regresión completa; si no responde entre nueve y doce meses o progresa, debe procederse a estadificación quirúrgica definitiva. Una vez cumplida la paridad deseada se recomienda histerectomía total.",
                        },
                        "puntos": [
                            "Las guías ESGO/ESTRO/ESP 2025 integran el perfil molecular con la extensión anatómica: el grupo de bajo riesgo (IA1/IA2 endometrioide G1–G2 sin invasión linfovascular ni p53abn, o IAm–IIAm POLEmut) no requiere tratamiento adyuvante posquirúrgico. En riesgo intermedio (como IB no agresivo sin factores adversos), suele bastar braquiterapia vaginal de cúpula o vigilancia según edad y factores clínicos.",
                            "El riesgo alto-intermedio (invasión linfovascular sustancial o grado 3 con invasión miometrial profunda, o estadio II no p53abn) utiliza braquiterapia vaginal o radioterapia externa pélvica según estado ganglionar. En alto riesgo (p53abn con invasión miometrial, histología agresiva o estadios III–IVA) se combina quimioterapia (carboplatino-paclitaxel) con radioterapia secuencial o concomitante siguiendo PORTEC-3.",
                            "En carcinoma avanzado primario (III–IV) o recurrente, los ensayos RUBY y NRG-GY018 consolidaron agregar inmunoterapia (dostarlimab o pembrolizumab) a carboplatino-paclitaxel, logrando beneficios históricos especialmente en MMRd. En segunda línea tras progresión a platino en tumores competentes (no MMRd), pembrolizumab más lenvatinib supera claramente a la quimioterapia convencional, vigilando hipertensión y toxicidad tiroidea.",
                            "En mujeres jóvenes con deseo reproductivo, hiperplasia atípica o adenocarcinoma endometrioide grado 1 estrictamente limitado al endometrio (descartando invasión miometrial y anexial mediante resonancia magnética pélvica) puede considerarse manejo conservador con progestágenos orales o dispositivo intrauterino de levonorgestrel, realizando muestreo endometrial cada tres a seis meses y cirugía definitiva tras paridad.",
                        ],
                    },
                    {
                        "titulo": "Sarcomas uterinos: clasificación histológica, diagnóstico y principios quirúrgicos",
                        "rotulos": [
                            "Subgrupos mesenquimales principales",
                            "Sospecha preoperatoria y límites diagnósticos",
                            "Tratamiento quirúrgico y prohibición de morcelación",
                            "Estudio de receptores y adyuvancia selectiva",
                        ],
                        "puntos": [
                            "Los sarcomas uterinos representan menos de 5 % de los tumores malignos del cuerpo uterino e incluyen leiomiosarcoma (aproximadamente 60 %), sarcoma del estroma endometrial de bajo y alto grado, y sarcoma uterino indiferenciado. El carcinosarcoma ya no se clasifica como sarcoma puro sino como carcinoma endometrial epitelial desdiferenciado de alto riesgo según OMS 2020.",
                            "Ningún marcador ni estudio descarta con certeza absoluta un leiomiosarcoma antes de patología, pero deben alertar el crecimiento uterino rápido en posmenopausia, hemorragia anómala, masa única grande con necrosis o hemorragia interna en resonancia, deshidrogenasa láctica elevada y patrón de difusión restringida. La biopsia endometrial tiene sensibilidad limitada en lesiones miometriales puras.",
                            "El tratamiento estándar de enfermedad localizada es laparotomía mediana o extracción íntegra en bolsa sellada para histerectomía total en bloque sin morcelación no contenida, pues la fragmentación intraperitoneal siembra tumor y empeora drásticamente la supervivencia. La ooforectomía bilateral y la linfadenectomía sistemática no se realizan de rutina en leiomiosarcoma sin sospecha clínica o ganglionar.",
                            "En sarcoma del estroma endometrial de bajo grado se recomienda ooforectomía bilateral por su fuerte expresión de receptores de estrógeno y progesterona, evitando estrógenos exógenos; suelen responder a progestágenos o inhibidores de aromatasa. En leiomiosarcoma avanzado o irresecable se emplea doxorrubicina (sola o con trabectedina o dacarbazina) o gemcitabina más docetaxel.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la consulta por miomatosis uterina sintomática, una mujer de 57 años posmenopáusica presenta crecimiento de un mioma único de 6 a 11 cm en un año con áreas centrales necróticas en resonancia. Se sugiere miomectomía laparoscópica con morcelador eléctrico. ¿Qué conducta procede?",
                            "respuesta": "Contraindicar categóricamente la morcelación no contenida. Debe sospecharse leiomiosarcoma uterino y planear histerectomía total en bloque (habitualmente abierta o extracción vaginal/íntegra sin fragmentación), informando a la paciente del riesgo de diseminación tumoral si se rompe la cápsula.",
                        },
                    },
                    {
                        "titulo": "Seguimiento, tamizaje de neoplasias asociadas y calidad de vida",
                        "rotulos": [
                            "Esquema de vigilancia en carcinoma endometrial",
                            "Vigilancia en sarcomas y riesgo de recaída pulmonar",
                            "Modificación de factores metabólicos y prevención",
                            "Consejería genética para familiares de primer grado",
                        ],
                        "puntos": [
                            "Las recaídas de cáncer de endometrio ocurren mayoritariamente en los primeros tres años, siendo la cúpula vaginal el sitio más frecuente en bajo riesgo. Se recomienda consulta y exploración pélvica dirigida cada tres a seis meses por dos años, luego semestral hasta el quinto año; estudios de imagen se reservan a síntomas o enfermedad de alto riesgo.",
                            "Los sarcomas uterinos, especialmente el leiomiosarcoma, muestran marcada tendencia a diseminación hematógena pulmonar y hepática en lugar de ganglionar. Su vigilancia suele incluir exploración clínica periódica e imagen toracoabdominal seriada cada tres a seis meses durante los primeros dos a tres años en enfermedad de alto grado, seguida de controles semestrales.",
                            "Debido a que la obesidad, hipertensión y diabetes constituyen causas mayores de muerte cardiovascular en sobrevivientes de cáncer de endometrio tipo endometrioide, la intervención estructurada sobre peso, ejercicio aeróbico, control metabólico y abandono definitivo del tabaco aporta tanto impacto en supervivencia global como la propia vigilancia oncológica rutinaria.",
                            "Toda familia en la que se confirme síndrome de Lynch requiere asesoría genética en cascada para parientes de primer grado, iniciando vigilancia colorrectal temprana mediante colonoscopía periódica y discusión compartida sobre histerectomía y salpingooforectomía reductora de riesgo una vez completados los deseos reproductivos de cada portadora.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una sobreviviente de carcinoma endometrioide estadio IA2 con obesidad grado II y diabetes tipo 2 pregunta si la tomografía anual sustituye el control metabólico. ¿Cómo orientas su seguimiento?",
                            "respuesta": "Aclarar que en bajo riesgo la vigilancia es clínica y pélvica cada tres a seis meses los primeros dos años (sin imagen rutinaria asintomática), y que el control cardiovascular y metabólico impacta directamente su supervivencia global tanto como el control oncológico.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación molecular del cáncer de endometrio e impacto en FIGO 2023",
                    "columnas": ["Subgrupo molecular", "Método diagnóstico", "Pronóstico y FIGO 2023", "Implicación terapéutica"],
                    "filas": [
                        ["POLEmut", "Secuenciación dominio exonucleasa", "Excelente; IAmPOLEmut (útero/cérvix)", "Candidato a desescalada adyuvante"],
                        ["MMRd", "IHQ MLH1/MSH2/MSH6/PMS2", "Intermedio; tamizar Lynch", "Alta respuesta a inmunoterapia (PD-1)"],
                        ["p53abn", "IHQ p53 (sobreexpresión o nulo)", "Desfavorable; IICmp53abn si invade miometrio", "Quimioterapia + radioterapia adyuvante"],
                        ["NSMP", "Exclusión de los tres previos", "Intermedio (depende RE, grado, LVSI)", "Riesgo anatómico; lenvatinib+pembrolizumab si recaída"],
                        ["Sarcoma / LMS", "Histología mesenquimal (OMS 2020)", "Alto riesgo de recaída pulmonar", "Bloque sin morcelación; doxorrubicina si avanzado"],
                    ],
                },
                "banderas_rojas": [
                    "Clasificar como p53abn un tumor con clasificador múltiple POLEmut y p53abn, sobretratando innecesariamente una neoplasia de pronóstico excelente.",
                    "Omitir la linfadenectomía pélvica unilateral cuando el mapeo de ganglio centinela con verde de indocianina falla en una hemipelvis.",
                    "Utilizar morcelación eléctrica no contenida en una mujer posmenopáusica con masa uterina única grande o de crecimiento rápido por riesgo de diseminar un leiomiosarcoma.",
                    "No evaluar hipermetilación del promotor de MLH1 antes de diagnosticar síndrome de Lynch ante pérdida de MLH1/PMS2, o no referir a genética ante pérdida de MSH2/MSH6.",
                    "Tratar el carcinosarcoma uterino como sarcoma puro omitiendo la omentectomía y el esquema de quimioterapia con platino-paclitaxel.",
                    "Catalogar erróneamente como estadio IIIC una neoplasia que únicamente presenta células tumorales aisladas (<0.2 mm) en el ganglio centinela.",
                    "Iniciar preservación de fertilidad con progestágenos sin resonancia magnética pélvica previa que excluya invasión miometrial profunda o compromiso anexial.",
                ],
                "perlas": [
                    "En FIGO 2023, las histologías agresivas con cualquier invasión miometrial pasan a IIC y los tumores con invasión linfovascular sustancial sin agresividad pasan a IIB.",
                    "Ante clasificadores moleculares múltiples, prevalece siempre el orden jerárquico: primero POLEmut, luego MMRd, después p53abn y al final NSMP.",
                    "En carcinoma endometrial, las células tumorales aisladas (<0.2 mm) no elevan el estadio; las micrometástasis (0.2–2 mm) asignan estadio IIIC1i.",
                    "El mapeo de ganglio centinela exige resecar además cualquier ganglio macroscópicamente sospechoso, capte o no verde de indocianina.",
                    "La inmunoterapia agregada a carboplatino-paclitaxel (RUBY, NRG-GY018) transformó la primera línea del cáncer de endometrio avanzado, especialmente MMRd.",
                    "En sarcoma del estroma endometrial de bajo grado, la ooforectomía bilateral y el bloqueo hormonal mejoran el control tumoral; evita siempre estrógenos exógenos.",
                    "El carcinosarcoma uterino es un carcinoma epitelial agresivo desdiferenciado y se estadifica y trata bajo los principios del cáncer endometrial de alto riesgo.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al segundo tema de Oncología Ginecológica R3: cáncer de endometrio y sarcomas uterinos. Hoy revisarás cómo la biología molecular transformó la estadificación FIGO 2023 y por qué la técnica de ganglio centinela y evitar la morcelación son determinantes.",
                "puentes": [
                    "Iniciemos con el estudio del sangrado posmenopáusico y la nueva arquitectura anatómica e histológica de FIGO 2023.",
                    "Ahora analicemos los cuatro perfiles moleculares, su jerarquía ante mutaciones simultáneas y su vínculo con el síndrome de Lynch.",
                    "Revisemos la cirugía mínimamente invasiva laparoscópica y el algoritmo preciso del ganglio centinela con verde de indocianina.",
                    "Pasemos a la adyuvancia guiada por ESGO/ESTRO/ESP 2025, la inmunoterapia en enfermedad avanzada y el manejo conservador de fertilidad.",
                    "Distingamos ahora los sarcomas uterinos, su sospecha preoperatoria y la prohibición estricta de morcelación no contenida.",
                    "Cerremos con vigilancia oncológica diferenciada, prevención cardiovascular y consejo genético familiar.",
                ],
                "cierre": "Estadifica con biología, opera mapeando con rigor cada hemipelvis y nunca fragmentes una masa uterina sospechosa sin descartar sarcoma.",
            },
            "tarjetas": [
                card("En FIGO 2023 de cáncer de endometrio, ¿qué define al estadio IA3 y cómo se distingue de IIIA1?", "IA3 agrupa carcinomas endometrioides de bajo grado sincrónicos de útero y ovario con invasión <50 %, sin LVSI sustancial y ovario unilateral intacto; lo contrario es IIIA1."),
                card("¿Qué asigna el estadio IIB y qué asigna el estadio IIC en la revisión FIGO 2023 de cáncer de endometrio?", "IIB: histología no agresiva con invasión linfovascular sustancial (>=5 vasos). IIC: histología agresiva (seroso, células claras, G3, carcinosarcoma) con cualquier invasión miometrial."),
                card("¿Cuál es el orden jerárquico obligatorio cuando un carcinoma endometrial presenta clasificadores moleculares múltiples?", "Primero POLEmut, seguido de MMRd, después p53abn y por último NSMP. Un tumor POLEmut con p53 alterado se clasifica como POLEmut."),
                card("¿Cómo modifica el perfil p53abn a un carcinoma endometrial confinado al útero con invasión miometrial superficial en FIGO 2023?", "Lo reclasifica a estadio IICmp53abn, reflejando su comportamiento agresivo y justificando habitualmente terapia adyuvante intensificada."),
                card("¿Qué prueba adicional se solicita antes de sospechar síndrome de Lynch cuando la inmunohistoquímica muestra pérdida de MLH1 y PMS2?", "Hipermetilación del promotor de MLH1; si está metilado suele ser esporádico. Sin metilación o ante pérdida de MSH2/MSH6/PMS2 se refiere a genética."),
                card("En el algoritmo de ganglio centinela endometrial con indocianina, ¿qué procede si no hay mapeo en la hemipelvis izquierda?", "Completar linfadenectomía pélvica sistemática del lado izquierdo no mapeado y resecar siempre cualquier ganglio sospechoso, además de enviar el centinela derecho."),
                card("¿Diferencia en FIGO 2023 entre células tumorales aisladas (<0.2 mm) y micrometástasis (0.2–2 mm) en ganglios pélvicos?", "Las células tumorales aisladas no elevan el estadio a IIIC; las micrometástasis asignan estadio IIIC1i y las macrometástasis (>2 mm) IIIC1ii."),
                card("¿Qué terapias demostraron gran beneficio al sumarse a carboplatino-paclitaxel en cáncer de endometrio avanzado o recurrente?", "Inhibidores de punto de control inmunitario (dostarlimab en RUBY, pembrolizumab en NRG-GY018), con mayor impacto en tumores MMRd; en segunda línea no MMRd destaca lenvatinib más pembrolizumab."),
                card("¿Cuáles son los requisitos para ofrecer preservación de fertilidad con progestágenos en cáncer de endometrio?", "Adenocarcinoma endometrioide grado 1 confinado al endometrio sin invasión miometrial ni anexial en resonancia, con muestreo endometrial cada 3–6 meses."),
                card("¿Cómo clasifica actualmente la OMS 2020 y FIGO 2023 al carcinosarcoma uterino?", "Como un carcinoma endometrial epitelial de histología agresiva desdiferenciada (no como sarcoma puro), tratado con estadificación completa y platino-paclitaxel."),
                card("¿Por qué está proscrita la morcelación eléctrica no contenida en una masa uterina grande de rápido crecimiento en posmenopausia?", "Por el riesgo de fragmentar y diseminar un leiomiosarcoma uterino oculto en la cavidad peritoneal, deteriorando gravemente la supervivencia."),
                card("¿Qué diferencia existe respecto a la ooforectomía bilateral entre el leiomiosarcoma y el sarcoma del estroma endometrial de bajo grado?", "En leiomiosarcoma localizado no es rutinaria si los ovarios lucen sanos; en sarcoma del estroma endometrial de bajo grado se recomienda ooforectomía por alta dependencia hormonal."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 61 años es sometida a histerectomía laparoscópica con ganglio centinela bilateral negativo por adenocarcinoma endometrioide grado 2. La patología reporta invasión miometrial de 35 %, ausencia de LVSI sustancial, pero inmunohistoquímica con sobreexpresión difusa aberrante de p53 (p53abn) y POLE nativo. ¿Qué estadio FIGO 2023 corresponde?",
                    [
                        ("IA2m-NSMP", False, "No es NSMP porque presenta alteración aberrante confirmada de p53."),
                        ("IICmp53abn", True, "Exacto: en FIGO 2023 un tumor confinado al cuerpo uterino con cualquier invasión miometrial y perfil p53abn se reclasifica a IICmp53abn."),
                        ("IAmPOLEmut", False, "El gen POLE es nativo (no mutado), por lo que no corresponde a POLEmut."),
                        ("IIIC1i", False, "Los ganglios centinela bilaterales resultaron negativos; no existe micrometástasis ganglionar."),
                    ],
                ),
                preg(
                    2,
                    "Un informe de patología molecular muestra en un carcinoma endometrial grado 3 coexistencia de mutación patogénica del dominio exonucleasa de POLE e inmunohistoquímica anormal de p53. ¿Cómo se clasifica según el algoritmo secuencial?",
                    [
                        ("p53abn por ser el marcador más agresivo", False, "Falso: en clasificadores múltiples la evidencia muestra que el pronóstico lo domina POLEmut, no p53abn."),
                        ("POLEmut (prevalece en el primer escalón jerárquico)", True, "Correcto: el orden jerárquico secuencial prioriza POLEmut > MMRd > p53abn > NSMP."),
                        ("NSMP por resultados contradictorios", False, "Nunca se reclasifica a NSMP cuando existen mutaciones patogénicas definidas."),
                        ("MMRd automático por inestabilidad genómica", False, "POLE ultramutado es una entidad distinta de la deficiencia en proteínas reparadoras MMRd."),
                    ],
                ),
                preg(
                    3,
                    "Durante una estadificación laparoscópica con inyección cervical de verde de indocianina por cáncer de endometrio se identifica correctamente un ganglio centinela derecho, pero no hay captación en la hemipelvis izquierda. ¿Cuál es la conducta quirúrgica correcta?",
                    [
                        ("Concluir solo con el ganglio derecho pues refleja el drenaje global", False, "El drenaje uterino es bilateral; omitir la hemipelvis izquierda falla en detectar metástasis ipsilaterales."),
                        ("Realizar linfadenectomía pélvica sistemática izquierda y resecar cualquier ganglio sospechoso bilateral", True, "Exacto: el algoritmo del ganglio centinela exige disección pélvica unilateral ante fallo de mapeo en ese lado."),
                        ("Convertir a laparotomía para hacer omentectomía total de rutina", False, "La omentectomía no reemplaza la evaluación ganglionar y solo se indica en histologías específicas como seroso."),
                        ("Aplicar nueva dosis de azul patente en el fondo uterino y detener el estudio", False, "Ante fallo persistente en una hemipelvis se resuelve con linfadenectomía pélvica de ese lado."),
                    ],
                ),
                preg(
                    4,
                    "En una paciente de 54 años con carcinoma endometrioide se detecta pérdida de expresión nuclear de MSH2 y MSH6 en inmunohistoquímica tumoral. ¿Cuál es el paso siguiente indicado?",
                    [
                        ("Solicitar hipermetilación del promotor de MLH1 antes de derivar", False, "La metilación de MLH1 solo se emplea cuando falta MLH1/PMS2; no explica pérdida de MSH2/MSH6."),
                        ("Referir a asesoría genética para estudio germinal de síndrome de Lynch", True, "Correcto: la pérdida de MSH2/MSH6 (o MSH6/PMS2 aisladas) tiene muy alta probabilidad de síndrome de Lynch hereditario."),
                        ("Omitir cualquier estudio genético por ser mayor de 50 años", False, "Las guías recomiendan tamizaje universal con inmunohistoquímica sin límite de edad."),
                        ("Repetir la biopsia endometrial en un mes antes de informar", False, "No se requiere repetir biopsia; el hallazgo tumoral ya justifica derivación genética."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de los siguientes hallazgos en una paciente con tumor endometrioide no agresivo la ubica en estadio FIGO 2023 IIB?",
                    [
                        ("Invasión miometrial del 65 % sin invasión linfovascular", False, "Corresponde a estadio IB, no IIB."),
                        ("Invasión linfovascular sustancial (>=5 vasos afectados) independientemente de la profundidad miometrial", True, "Exacto: en FIGO 2023 la invasión linfovascular sustancial en tipos no agresivos reclasifica al estadio IIB."),
                        ("Tumor confinado estrictamente a un pólipo endometrial", False, "Corresponde a estadio IA1."),
                        ("Metástasis a peritoneo pélvico sin ascitis", False, "La extensión a peritoneo pélvico corresponde a estadio IIIB2."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer de 66 años con carcinoma endometrial recurrente tras carboplatino-paclitaxel tiene perfil competente en reparación de errores (no MMRd). ¿Qué combinación dirigida demostró mayor supervivencia global frente a quimioterapia simple en segunda línea?",
                    [
                        ("Tamoxifeno más progestágeno de baja dosis", False, "La hormonoterapia es alternativa paliativa en grado bajo con receptores positivos, no la pauta superior demostrada en no MMRd."),
                        ("Pembrolizumab más lenvatinib", True, "Correcto: en el estudio 309/KEYNOTE-775 la combinación pembrolizumab-lenvatinib superó en supervivencia a la quimioterapia en enfermedad competente."),
                        ("Cisplatino semanal con braquiterapia endocavitaria", False, "No es el tratamiento de elección para recurrencia sistémica tras platino."),
                        ("Análogo de GnRH en monoterapia", False, "No tiene beneficio de supervivencia en recurrencia avanzada no MMRd."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 58 años acude con masa uterina única intramural de 12 cm que duplicó tamaño tras la menopausia, deshidrogenasa láctica elevada y zonas de necrosis en resonancia. ¿Cuál es el error más grave en su manejo quirúrgico?",
                    [
                        ("Histerectomía total en bloque por laparotomía mediana", False, "Es precisamente la vía más segura para evitar ruptura y diseminación de un probable sarcoma."),
                        ("Miomectomía o histerectomía laparoscópica con morcelación eléctrica no contenida", True, "Exacto: fragmentar un leiomiosarcoma oculto siembra enfermedad intraperitoneal y empeora radicalmente el pronóstico."),
                        ("Informar preoperatoriamente el riesgo de malignidad mesenquimal", False, "Es obligatorio dentro del consentimiento informado."),
                        ("Solicitar tomografía de tórax si se sospecha sarcoma", False, "La tomografía torácica busca metástasis pulmonares hematógenas propias del sarcoma."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál de los siguientes enunciados distingue correctamente al carcinoma seroso uterino (carcinosarcoma incluido) del leiomiosarcoma uterino?",
                    [
                        ("Ambos requieren linfadenectomía pélvica y paraaórtica sistemática incluso con ganglios sanos", False, "En leiomiosarcoma uterino localizado no se recomienda linfadenectomía sistemática de rutina."),
                        ("El carcinosarcoma se clasifica y estadifica como carcinoma endometrial epitelial de histología agresiva, no como sarcoma puro", True, "Correcto: OMS 2020 y FIGO 2023 ubican al carcinosarcoma dentro de carcinomas endometriales agresivos, incluyendo omentectomía y platino-paclitaxel."),
                        ("El leiomiosarcoma suele presentar alta sensibilidad a progestágenos y radioterapia exclusiva", False, "La alta dependencia hormonal es propia del sarcoma del estroma endometrial de bajo grado, no del leiomiosarcoma."),
                        ("En ambos tumores está indicada la biopsia de piel vulvar", False, "No tiene relación con ninguno de estos tumores del cuerpo uterino."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Decisión molecular y mapeo ganglionar en carcinoma endometrial",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 59 años con obesidad y sangrado posmenopáusico. Ecografía transvaginal: endometrio heterogéneo de 11 mm. La biopsia endometrial por aspiración reporta carcinoma endometrioide grado 2. ¿Cuál es el abordaje quirúrgico de elección en ausencia de contraindicación?",
                        "opciones": [
                            {
                                "t": "Histerectomía total y salpingooforectomía bilateral laparoscópica con mapeo de ganglio centinela mediante verde de indocianina",
                                "ok": True,
                                "fb": "Correcto. La vía mínimamente invasiva con ganglio centinela bilateral es el estándar actual en cáncer de endometrio aparente confinado al útero.",
                                "ir": "n2",
                            },
                            {
                                "t": "Histerectomía radical abierta tipo C2 de rutina con exenteración parcial",
                                "ok": False,
                                "fb": "La histerectomía radical no es estándar en carcinoma endometrial sin sospecha de invasión cervical macroscópica ni parametrial.",
                                "ir": "n2",
                            },
                            {
                                "t": "Tratamiento exclusivo con dispositivo intrauterino de levonorgestrel",
                                "ok": False,
                                "fb": "La preservación hormonal se restringe a mujeres jóvenes con deseo genésico y grado 1 sin invasión miometrial.",
                                "ir": "n2",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Durante la cirugía mapean ganglios centinela bilaterales y resultan negativos con ultraestadificación. La pieza definitiva reporta invasión miometrial de 48 %, invasión linfovascular sustancial y se encuentra pérdida aislada de MSH6 más mutación patogénica del dominio exonucleasa de POLE. ¿Cómo se interpreta la clasificación molecular?",
                        "opciones": [
                            {
                                "t": "Prevalece POLEmut sobre el resto de marcadores (IAmPOLEmut), lo que orienta a excelente pronóstico y posible desescalada adyuvante",
                                "ok": True,
                                "fb": "Acertado. Según la jerarquía molecular FIGO 2023 y ESGO 2025, POLEmut domina el pronóstico incluso coexistiendo con otros marcadores; además conviene comentar consejería genética por MSH6.",
                                "ir": "n3",
                            },
                            {
                                "t": "Prevalece la invasión linfovascular sustancial anulando totalmente el resultado de POLE",
                                "ok": False,
                                "fb": "Incorrecto: el perfil POLEmut modifica el estadio a IAmPOLEmut a pesar de la invasión linfovascular.",
                                "ir": "n3",
                            },
                            {
                                "t": "Se asigna automáticamente estadio IIIC1p por la mutación de POLE",
                                "ok": False,
                                "fb": "IIIC1 exige metástasis ganglionar pélvica; los ganglios centinela resultaron negativos.",
                                "ir": "n3",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Tres años después, una prima materna de 55 años consulta por mioma uterino único que creció de 5 a 10 cm en un año tras la menopausia, solicitando miomectomía laparoscópica con morcelación. ¿Qué recomendación fundamentas?",
                        "opciones": [
                            {
                                "t": "Evitar morcelación no contenida y planear evaluación por imagen y resección en bloque ante riesgo de sarcoma uterino",
                                "ok": True,
                                "fb": "Correcto. El crecimiento rápido posmenopáusico alerta sobre leiomiosarcoma; fragmentar el útero empeora severamente el pronóstico.",
                                "ir": "fin",
                            },
                            {
                                "t": "Autorizar morcelación eléctrica abierta pues los sarcomas nunca ocurren tras la menopausia",
                                "ok": False,
                                "fb": "Falso: la incidencia de leiomiosarcoma es precisamente mayor en pacientes perimenopáusicas y posmenopáusicas.",
                                "ir": "fin",
                            },
                            {
                                "t": "Administrar estrógenos transdérmicos para reducir el mioma",
                                "ok": False,
                                "fb": "Los estrógenos no reducen sarcomas ni miomas y están contraindicados en sospecha de malignidad.",
                                "ir": "fin",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste los dos ejes clave del cuerpo uterino: estadificación molecular integrada FIGO 2023 con mapeo de ganglio centinela en cáncer de endometrio y cirugía segura sin morcelación ante sospecha de sarcoma.",
                    },
                },
            },
            "guias": [
                {"nombre": "FIGO Staging of Endometrial Cancer: 2023 — Berek et al. (IJGO)", "anio": 2023, "url": "https://doi.org/10.1002/ijgo.14923"},
                {"nombre": "ESGO/ESTRO/ESP Endometrial Carcinoma Guidelines — Update 2025", "anio": 2025, "url": "https://doi.org/10.1016/S1470-2045(25)00167-6"},
                {"nombre": "ESGO/EURACAN/GCIG Uterine Sarcomas Guidelines 2024", "anio": 2024, "url": "https://doi.org/10.1136/ijgc-2024-005823"},
                {"nombre": "WHO Classification of Female Genital Tumors 2020 (PubMed Review)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34629493/"},
            ],
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b2-cancer-ovario-trompa-peritoneo",
            "numero": 3,
            "anio": "R3",
            "bloque": 2,
            "estado": "educativo",
            "aprobado": None,
            "titulo": "Cáncer de ovario, trompa y peritoneo",
            "subtitulo": "Evaluación de masa anexial con modelos IOTA ADNEX y ACR O-RADS US v2022, biomarcadores CA-125 y HE4, estadificación quirúrgica integral en estadios tempranos, citorreducción primaria R0 frente a quimioterapia neoadyuvante con cirugía de intervalo, genética BRCA/HRD y mantenimiento con inhibidores PARP",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ruta diagnóstica y terapéutica de cáncer de ovario, trompa y peritoneo nivel R3: estratificación ecográfica IOTA ADNEX y ACR O-RADS v2022, estadificación completa sin ruptura capsular, puntaje de resecabilidad laparoscópica, citorreducción R0 frente a quimioterapia neoadyuvante y terapias dirigidas BRCA/HRD",
            "preguntaInicial": "Se remite a consulta una mujer posmenopáusica de 61 años con distensión abdominal progresiva, saciedad temprana, masa anexial bilateral multilocular-sólida de 9 cm con cuatro proyecciones papilares vascularizadas en ultrasonido, ascitis moderada y CA-125 de 640 U/mL. ¿Qué categoría O-RADS US v2022 asignas, cómo ayuda el modelo IOTA ADNEX y qué criterios determinan si es candidata a citorreducción primaria R0 o quimioterapia neoadyuvante?",
            "resumen": {
                "intro": "El carcinoma epitelial de ovario, trompa de Falopio y peritoneo primario representa la neoplasia ginecológica más letal en México y el mundo, debido a que más de 70 % se diagnostica en estadios avanzados III–IV con diseminación peritoneal silenciosa. La mayoría de los carcinomas serosos de alto grado se origina en la fimbria tubárica. Para el residente de tercer año, dominar la estratificación ecográfica IOTA/O-RADS, la estadificación quirúrgica completa sin ruptura, el balance entre citorreducción primaria R0 y neoadyuvancia y la medicina de precisión BRCA/HRD define el pronóstico.",
                "secciones": [
                    {
                        "titulo": "Patogénesis dual, evaluación clínica y estratificación ecográfica IOTA/O-RADS",
                        "rotulos": [
                            "Vías histológicas tipo I y tipo II",
                            "ACR O-RADS US v2022 (categorías 1 a 5)",
                            "Modelo multiparámetro IOTA ADNEX",
                            "Biomarcadores séricos y sospecha de metástasis",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b2-svg-cancer-ovario-iota",
                            "Síntesis clínica de O-RADS US v2022 e IOTA ADNEX, estadificación quirúrgica completa, citorreducción R0 frente a neoadyuvancia y mantenimiento guiado por BRCA/HRD.",
                        ),
                        "puntos": [
                            "El modelo dual distingue tumores tipo I (seroso de bajo grado, endometrioide de bajo grado, células claras, mucinoso; crecimiento indolente, mutaciones en KRAS/BRAF/ARID1A e inestabilidad genética limitada) y tipo II (seroso de alto grado, carcinosarcoma, indiferenciado; crecimiento rápido, mutación universal de TP53 y origen frecuente en lesiones intraepiteliales tubáricas serosas).",
                            "El sistema ACR O-RADS US v2022 estandariza masas anexiales según el léxico ecográfico IOTA: 1 ovario normal; 2 casi seguramente benigna (<1 %); 3 riesgo bajo (1 a <10 %); 4 riesgo intermedio (10 a <50 %, considerar resonancia magnética o ginecólogo oncólogo); 5 riesgo alto (>=50 %, referencia obligatoria a ginecología oncológica).",
                            "El modelo IOTA ADNEX emplea tres variables clínicas (edad, CA-125 opcional y tipo de centro oncológico o general) y seis ecográficas (diámetro máximo, tamaño del componente sólido, >10 lóculos, número de proyecciones papilares, sombra acústica y ascitis). Estima no solo riesgo maligno global sino probabilidad específica de tumor limítrofe, estadio I, II–IV o metastásico.",
                            "En posmenopausia se combina CA-125 con evaluación ecográfica; en premenopausia CA-125 tiene múltiples falsos positivos (endometriosis, miomas, embarazo, infección pélvica), donde HE4 o el algoritmo ROMA aportan especificidad adicional. En mujeres <40 años con masa sólida compleja o sospecha de tumor germinal se añaden alfa-fetoproteína, gonadotropina coriónica y deshidrogenasa láctica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 34 años con endometriosis conocida presenta quiste anexial unilocular de 5 cm con ecos internos homogéneos en vidrio esmerilado sin papilas ni vascularización interna y CA-125 de 68 U/mL. ¿Cómo interpretas estos hallazgos con O-RADS v2022?",
                            "respuesta": "Se trata de un endometrioma típico (O-RADS 2, riesgo <1 %); en premenopausia la endometriosis eleva falsamente el CA-125, por lo que no debe sobrediagnosticarse como malignidad ni referirse a citorreducción. Procede vigilancia o manejo ginecológico benigno.",
                        },
                    },
                    {
                        "titulo": "Estadificación quirúrgica en estadios aparentemente tempranos y tumores limítrofes",
                        "rotulos": [
                            "Incisión, lavado y prevención de ruptura",
                            "Componentes de estadificación FIGO completa",
                            "Preservación de fertilidad y tumores limítrofes",
                            "Carcinoma mucinoso y apendicectomía selectiva",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Valoración ecográfica estructurada en busca de ascitis, implantes peritoneales, hidronefrosis y derrame pleural para planeación preoperatoria de masa anexial O-RADS 4–5.",
                        ),
                        "puntos": [
                            "En estadios aparentemente limitados al ovario (FIGO I), la laparotomía media vertical permite inspección sistemática de toda la cavidad abdominal y pélvica superior sin romper la cápsula tumoral. La ruptura iatrogénica intraoperatoria eleva el estadio de IA a IC1, deteriorando la supervivencia libre de enfermedad y obligando con frecuencia a quimioterapia adyuvante.",
                            "La estadificación quirúrgica completa incluye lavado peritoneal citológico, histerectomía total, salpingooforectomía bilateral, omentectomía infracólica, biopsias peritoneales múltiples (gotieras paracólicas, fondo de saco, peritoneo vesical, cúpulas diafragmáticas) y linfadenectomía pélvica y paraaórtica hasta la vena renal izquierda. Cerca de 20 a 30 % de casos aparentemente estadio I se reestadifican a II–III.",
                            "En pacientes jóvenes con deseo genésico y carcinoma invasivo estadio IA–IC1 grado bajo o tumores germinales (cuya enorme quimiosensibilidad permite cirugía conservadora incluso en estadios avanzados), puede realizarse salpingooforectomía unilateral con estadificación peritoneal completa. En tumores limítrofes serosos o mucinosos suele bastar cirugía conservadora sin linfadenectomía rutinaria ni quimioterapia.",
                            "Ante un tumor mucinoso aparente primario ovárico es indispensable revisar minuciosamente estómago, páncreas, vía biliar, colon y apéndice para descartar metástasis gastrointestinal (tumor de Krukenberg), apoyándose en estudios endoscópicos cuando se requiera. La relación CA-125/antígeno carcinoembrionario <25 alerta hacia primario digestivo; la apendicectomía se realiza si el apéndice luce macroscópicamente anormal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparotomía exploradora por tumor anexial bilateral mucinoso de 12 cm en una mujer de 56 años encuentras un apéndice engrosado con nodularidad y relación preoperatoria CA-125/ACE de 12. ¿Cuál es la sospecha diagnóstica y el paso obligatorio?",
                            "respuesta": "Alta sospecha de tumor mucinoso metastásico de origen gastrointestinal (tumor de Krukenberg o neoplasia apendicular). Debe realizarse exploración minuciosa de todo el tubo digestivo, apendicectomía y evaluación endoscópica y patológica dirigida con inmunohistoquímica antes de asumir origen ovárico primario.",
                        },
                    },
                    {
                        "titulo": "Citorreducción primaria R0 frente a quimioterapia neoadyuvante y cirugía de intervalo",
                        "rotulos": [
                            "Meta quirúrgica: enfermedad residual cero",
                            "Evaluación laparoscópica de resecabilidad",
                            "Evidencia de EORTC 55971, CHORUS y TRUST",
                            "Linfadenectomía en estadio avanzado (ensayo LION)",
                        ],
                        "puntos": [
                            "El factor pronóstico modificable más poderoso en cáncer epitelial avanzado (FIGO III–IV) es lograr resección macroscópica completa sin enfermedad residual visible (R0). Para alcanzarla, la citorreducción primaria suele requerir procedimientos abdominales superiores como peritonectomía diafragmática, esplenectomía, resección hepática superficial o resección rectosigmoidea en bloque en equipo multidisciplinario experimentado.",
                            "Cuando se duda si podrá lograrse R0 (carcinomatosis miliar mesentérica extensa, afectación masiva del hilio hepático o raíz del mesenterio, infiltración gástrica o intestinal difusa), o existen comorbilidades graves, hipoalbuminemia severa (<3.0 g/dL) o fragilidad clínica, la laparoscopía diagnóstica (puntaje de Fagotti) apoya predecir resecabilidad con mínima morbilidad.",
                            "Los ensayos EORTC 55971 y CHORUS demostraron supervivencia global similar entre quimioterapia neoadyuvante (tres a cuatro ciclos de carboplatino-paclitaxel) seguida de cirugía de intervalo frente a citorreducción primaria en enfermedad voluminosa, con menor morbilidad perioperatoria y mortalidad en el grupo neoadyuvante. Es imprescindible confirmar histología por biopsia antes de iniciar neoadyuvancia.",
                            "El ensayo aleatorizado LION (2019) demostró que en cáncer de ovario avanzado sometido a citorreducción R0 sin ganglios pélvicos ni paraaórticos aumentados en imagen preoperatoria ni a la palpación intraoperatoria, la linfadenectomía sistemática no mejora supervivencia y sí incrementa reintervenciones, fístulas y mortalidad temprana; por tanto, solo se resecan adenopatías sospechosas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la citorreducción primaria por carcinoma seroso de alto grado estadio IIIC se consigue resección R0 peritoneal tras resección rectosigmoidea y omentectomía total. Los ganglios pélvicos y paraaórticos son completamente normales a la palpación y en tomografía previa. ¿Debe realizarse linfadenectomía sistemática?",
                            "respuesta": "No. Con base en el ensayo LION (2019), la linfadenectomía sistemática en ganglios clínicamente negativos tras lograr R0 no incrementa la supervivencia y eleva significativamente fístulas, linfocele y mortalidad posoperatoria.",
                        },
                    },
                    {
                        "titulo": "Quimioterapia de primera línea, bevacizumab e inhibidores PARP según BRCA y HRD",
                        "rotulos": [
                            "Esquema de primera línea con platino y taxano",
                            "Papel del antiangiogénico bevacizumab",
                            "Estudio universal de BRCA y deficiencia HRD",
                            "Mantenimiento con olaparib, niraparib o combinación",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Medicina de precisión en cáncer epitelial de ovario: mantenimiento dirigido con inhibidores de poli-ADP-ribosa polimerasa (PARP) y antiangiogénicos tras respuesta a quimioterapia basada en platino.",
                        ),
                        "puntos": [
                            "El estándar sistémico de primera línea consiste en seis ciclos de carboplatino (área bajo la curva 5 a 6) más paclitaxel (175 mg/m²) intravenosos cada 21 días. En estadio IA–IB grado 1 completamente estadificado puede omitirse quimioterapia; en IC, grados altos, histología de células claras o estadios II–IV siempre se recomienda tratamiento adyuvante.",
                            "La adición de bevacizumab al doblete platino-paclitaxel y como mantenimiento posterior (15 mg/kg cada tres semanas hasta completar 15 meses) prolonga la supervivencia libre de progresión en enfermedad de alto riesgo (estadio III con residual >1 cm, enfermedad inoperable o estadio IV). Debe vigilarse estrechamente hipertensión arterial, proteinuria, cicatrización y riesgo de perforación intestinal.",
                            "Las guías ESMO y ESGO exigen realizar estudio genético germinal y somático de BRCA1/2 y prueba de deficiencia de recombinación homóloga (HRD) en todo carcinoma epitelial no mucinoso de alto grado desde el diagnóstico, independientemente de edad o historia familiar, pues cerca de 20 a 25 % alberga mutación BRCA y aproximadamente 50 % es HRD positivo.",
                            "Tras respuesta completa o parcial al platino en estadios III–IV, el mantenimiento con inhibidores PARP transformó la supervivencia: olaparib (SOLO-1) en mutación BRCA1/2, olaparib más bevacizumab (PAOLA-1) en HRD positivo y niraparib (PRIMA) en población HRD o global seleccionada. Conviene vigilar anemia, trombocitopenia, náusea, fatiga y riesgo infrecuente de mielodisplasia secundaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 62 años con carcinoma seroso de alto grado estadio IVB logra respuesta parcial tras seis ciclos de carboplatino-paclitaxel más bevacizumab. El estudio tumoral muestra BRCA nativo pero prueba de deficiencia de recombinación homóloga (HRD) positiva. ¿Qué terapia de mantenimiento ofrece mayor evidencia?",
                            "respuesta": "Mantener bevacizumab y agregar olaparib de mantenimiento conforme al ensayo PAOLA-1, dado que demostró un incremento muy significativo en supervivencia libre de progresión y supervivencia global en pacientes HRD positivas respecto a bevacizumab solo.",
                        },
                    },
                    {
                        "titulo": "Tumores no epiteliales, quimioterapia intraperitoneal y cáncer de trompa o peritoneo",
                        "rotulos": [
                            "Tumores de células germinales y estroma",
                            "HIPEC tras cirugía de intervalo",
                            "Manejo de recurrencia según intervalo platino",
                            "Cáncer primario de trompa y peritoneo",
                        ],
                        "puntos": [
                            "Los tumores de células germinales (disgerminoma, tumor del seno endodérmico, teratoma inmaduro) predominan en jóvenes, suelen ser unilaterales y responden notablemente a quimioterapia BEP (bleomicina, etopósido y cisplatino), permitiendo preservar fertilidad sin retirar el útero ni ovario sano. Los tumores de cordones sexuales (granulosa) secretan inhibina y estrógenos, asociándose con hiperplasia o carcinoma endometrial simultáneo.",
                            "La quimioterapia intraperitoneal hipertérmica (HIPEC) con cisplatino durante la cirugía de intervalo tras tres ciclos de quimioterapia neoadyuvante (ensayo OVHIPEC-1) mostró beneficio significativo en supervivencia global en pacientes seleccionadas estadio III con enfermedad residual <=10 mm en centros terciarios con protocolo estricto y vigilancia renal con tiosulfato de sodio.",
                            "En recurrencia se abandona la regla rígida de seis meses para evaluar elegibilidad a platino considerando histología, tolerancia previa, estado BRCA y respuesta anterior. En pacientes seleccionadas con recurrencia sensible y puntaje AGO positivo (estado funcional óptimo, R0 previo y ascitis <=500 mL), la citorreducción secundaria (DESKTOP III) añade supervivencia global.",
                            "El carcinoma primario de trompa de Falopio y el carcinoma peritoneal primario seroso de alto grado comparten origen embrionario, perfil molecular TP53/BRCA, estadificación FIGO y estrategia terapéutica integral con el cáncer de ovario epitelial, unificando los protocolos quirúrgicos de citorreducción R0, quimioterapia y mantenimiento con inhibidores PARP.",
                        ],
                    },
                    {
                        "titulo": "Prevención en portadoras BRCA, vigilancia y cuidados paliativos tempranos",
                        "rotulos": [
                            "Salpingooforectomía reductora de riesgo",
                            "Salpingectomía oportunista en población general",
                            "Limitaciones del cribaje poblacional",
                            "Manejo de obstrucción intestinal y ascitis maligna",
                        ],
                        "puntos": [
                            "En portadoras de mutación patogénica germinal, la salpingooforectomía bilateral reductora de riesgo (entre 35 y 40 años en BRCA1 y entre 40 y 45 años en BRCA2, una vez concluida paridad) reduce más de 80 % la incidencia de cáncer ovárico-tubárico y disminuye mortalidad por todas las causas. Requiere protocolo patológico SEE-FIM exhaustivo en la fimbria tubárica.",
                            "En mujeres de riesgo promedio sometidas a cirugía pélvica benigna (histerectomía o ligadura tubárica definitiva), la salpingectomía bilateral oportunista se promueve como estrategia de prevención primaria segura y costo-efectiva para disminuir el riesgo futuro de carcinoma seroso de alto grado sin alterar significativamente la edad de menopausia ni la reserva ovárica.",
                            "No existe cribaje poblacional eficaz para cáncer de ovario: los ensayos grandes con CA-125 seriado y ultrasonido transvaginal en mujeres asintomáticas de riesgo promedio no redujeron la mortalidad y elevaron intervenciones quirúrgicas innecesarias por falsos positivos. El énfasis recae en reconocer tempranamente síntomas persistentes (distensión, saciedad, dolor pélvico) y captar portadoras genéticas.",
                            "En enfermedad avanzada refractaria a platino o con carcinomatosis terminal, la obstrucción intestinal maligna y la ascitis sintomática se manejan con descompresión selectiva, corticoides, octreótido, antieméticos sin procinéticos cuando existe bloqueo completo, paracentesis evacuadora o catéter peritoneal tunelizado, integrando cuidados paliativos tempranos desde el diagnóstico inicial.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer sana de 39 años acude tras confirmarse mutación patogénica germinal en BRCA1; ya tuvo dos hijos y no desea más embarazos. Pregunta si puede diferir la cirugía hasta los 55 años realizando CA-125 semestral. ¿Qué recomiendas?",
                            "respuesta": "Desaconsejar diferirla hasta los 55 años porque el cribaje con CA-125 no reduce mortalidad en BRCA1. Recomendar salpingooforectomía bilateral reductora de riesgo (35–40 años en BRCA1) con protocolo patológico SEE-FIM para las trompas.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Categorías ACR O-RADS US v2022 y conducta recomendada en masa anexial",
                    "columnas": ["Categoría O-RADS", "Riesgo de malignidad", "Rasgos ecográficos típicos", "Acción clínica"],
                    "filas": [
                        ["O-RADS 2", "<1 % (casi benigno)", "Quiste simple, dermoide/endometrioma clásico", "Vigilancia o manejo ginecológico"],
                        ["O-RADS 3", "1 a <10 % (bajo)", "Unilocular >=10 cm o multilocular liso <10 cm", "Ultrasonido control o ginecología"],
                        ["O-RADS 4", "10 a <50 % (intermedio)", "Multilocular con componente sólido o papilas", "Resonancia o ginecólogo oncólogo"],
                        ["O-RADS 5", ">=50 % (alto)", "Sólida irregular vascular, papilas >=4, ascitis", "Referencia directa a gineco-oncología"],
                        ["O-RADS 1 / 0", "Normal / incompleto", "Folículo fisiológico o estudio no concluyente", "Sin manejo / completar estudio de imagen"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar morcelar o drenar intraperitonealmente con ruptura capsular una masa anexial O-RADS 4–5 sospechosa de malignidad, elevando el estadio a IC1.",
                    "Iniciar quimioterapia neoadyuvante en masa anexial y ascitis sin biopsia histológica previa que excluya metástasis digestiva (Krukenberg) o linfoma.",
                    "Realizar linfadenectomía pélvica y paraaórtica sistemática tras lograr citorreducción R0 en estadio avanzado cuando los ganglios son clínicamente negativos (ensayo LION).",
                    "Omitir el estudio germinal/somático de BRCA y HRD en una paciente con carcinoma seroso de alto grado por carecer de antecedentes familiares.",
                    "Indicar cribaje rutinario con CA-125 y ultrasonido anual en mujeres asintomáticas de riesgo promedio sin mutación hereditaria conocida.",
                    "Descartar un cáncer primario gastrointestinal ante un tumor ovárico mucinoso bilateral sin relación CA-125/ACE ni estudio endoscópico o de imagen.",
                    "Administrar agentes procinéticos en una obstrucción intestinal maligna completa secundaria a carcinomatosis peritoneal refractaria, empeorando el cólico y riesgo de perforación.",
                ],
                "perlas": [
                    "El carcinoma seroso de alto grado se origina principalmente en el epitelio fimbrial de la trompa de Falopio y presenta mutación casi universal en TP53.",
                    "El modelo IOTA ADNEX predice no solo benignidad frente a malignidad, sino la probabilidad específica de tumor limítrofe, estadio I, II–IV o metastásico.",
                    "La meta quirúrgica de la citorreducción primaria o de intervalo es enfermedad residual macroscópica cero (R0), principal factor pronóstico modificable.",
                    "Según LION (2019), en cáncer avanzado R0 con ganglios sanos en imagen y palpación, omitir la linfadenectomía sistemática reduce morbilidad sin mermar supervivencia.",
                    "Los inhibidores PARP (olaparib, niraparib) tras respuesta al platino cambiaron el pronóstico en pacientes con mutación BRCA1/2 y perfil HRD positivo.",
                    "La salpingooforectomía reductora de riesgo (35–40 años BRCA1; 40–45 BRCA2) requiere procesamiento patológico SEE-FIM de toda la fimbria.",
                    "La elevación aislada de CA-125 durante vigilancia asintomática sin evidencia clínica ni radiológica no justifica iniciar quimioterapia anticipada.",
                ],
            },
            "guion": {
                "entrada": "Entramos al tercer tema de Oncología Ginecológica R3: cáncer de ovario, trompa y peritoneo. Aquí revisarás IOTA ADNEX, ACR O-RADS v2022, cirugía de estadificación, citorreducción R0 frente a neoadyuvancia y medicina de precisión con inhibidores PARP.",
                "puentes": [
                    "Primero distingamos la patogénesis dual y cómo estratificar una masa anexial con O-RADS US v2022 e IOTA ADNEX.",
                    "Revisemos la estadificación quirúrgica completa en enfermedad aparentemente temprana y los cuidados ante tumores mucinosos o limítrofes.",
                    "Pasemos al dilema central en estadios avanzados: citorreducción primaria R0 frente a quimioterapia neoadyuvante y lecciones del ensayo LION.",
                    "Analicemos la quimioterapia con carboplatino-paclitaxel, bevacizumab y el mantenimiento guiado por BRCA y deficiencia HRD.",
                    "Mencionemos brevemente tumores no epiteliales, quimioterapia intraperitoneal hipertérmica y criterios de recaída.",
                    "Cerremos con prevención quirúrgica en portadoras BRCA, salpingectomía oportunista y soporte paliativo oportuno.",
                ],
                "cierre": "Evalúa antes de cortar, opera buscando residuo cero sin morbilidad fútil y estudia BRCA/HRD en todo carcinoma epitelial de alto grado.",
            },
            "tarjetas": [
                card("¿Qué porcentajes de riesgo de malignidad separan las categorías O-RADS US v2022 3, 4 y 5?", "O-RADS 3: 1 a <10 % (riesgo bajo); O-RADS 4: 10 a <50 % (intermedio); O-RADS 5: >=50 % (alto riesgo, requiere gineco-oncología)."),
                card("¿Qué cinco subtipos predice el modelo multiparámetro IOTA ADNEX además de benignidad?", "Benigno, limítrofe (borderline), cáncer invasivo estadio I, cáncer invasivo estadios II–IV y metástasis secundaria en el ovario."),
                card("¿Qué impacto pronóstico tiene la ruptura capsular iatrogénica intraoperatoria en un carcinoma epitelial confinado al ovario?", "Reclasifica el estadio de IA a IC1, empeora la supervivencia libre de enfermedad y suele obligar a quimioterapia adyuvante."),
                card("¿Qué hallazgo analítico alerta que un tumor ovárico mucinoso bilateral podría corresponder a un primario digestivo metastásico?", "Una relación sérica CA-125 dividido entre antígeno carcinoembrionario (ACE) menor de 25, justificando evaluación gastrointestinal dirigida."),
                card("¿Qué demostró el ensayo LION (2019) respecto a la linfadenectomía sistemática en cáncer de ovario avanzado?", "Que tras lograr citorreducción R0 con ganglios pélvicos y paraaórticos clínicamente normales, la linfadenectomía sistemática no mejora supervivencia y eleva morbilidad."),
                card("¿Qué requisito diagnóstico es indispensable antes de iniciar quimioterapia neoadyuvante por sospecha de cáncer de ovario avanzado?", "Confirmación histológica mediante biopsia (guiada por imagen o laparoscopía) para excluir linfoma o metástasis gastrointestinal, nunca solo citología de ascitis."),
                card("¿Qué porcentaje aproximado de carcinomas serosos de alto grado alberga mutación BRCA1/2 y cuál deficiencia de recombinación homóloga (HRD)?", "Cerca de 20–25 % presenta mutación BRCA1/2 germinal o somática y aproximadamente 50 % muestra deficiencia de recombinación homóloga (HRD)."),
                card("¿Qué tres ensayos pivote consolidaron el mantenimiento con inhibidores PARP en primera línea tras respuesta a platino?", "SOLO-1 (olaparib en mutación BRCA), PAOLA-1 (olaparib más bevacizumab en HRD positivo) y PRIMA (niraparib en población seleccionada/HRD)."),
                card("¿Cuál es la edad recomendada de salpingooforectomía reductora de riesgo en portadoras BRCA1 frente a BRCA2?", "Entre 35 y 40 años en mutación BRCA1 y entre 40 y 45 años en BRCA2 una vez concluida la paridad deseada, con protocolo SEE-FIM."),
                card("¿En qué situación puede considerarse HIPEC con cisplatino según el ensayo OVHIPEC-1 en cáncer de ovario estadio III?", "Durante la cirugía de intervalo tras tres ciclos de quimioterapia neoadyuvante en pacientes seleccionadas con residual <=10 mm en centro especializado."),
                card("¿Qué biomarcadores se añaden en una mujer menor de 40 años con masa anexial sólida compleja?", "Alfa-fetoproteína, fracción beta de gonadotropina coriónica humana y deshidrogenasa láctica para descartar tumores de células germinales."),
                card("¿Qué tres criterios clínicos componen el puntaje AGO positivo para considerar citorreducción secundaria (DESKTOP III) en recaída?", "Buen estado funcional (ECOG 0), resección completa R0 en la cirugía primaria y ausencia de ascitis mayor a 500 mL."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 63 años presenta una masa anexial multilocular-sólida de 10 cm con seis proyecciones papilares vascularizadas y ascitis moderada en ultrasonido transvaginal. Según ACR O-RADS US v2022, ¿qué categoría y conducta corresponden?",
                    [
                        ("O-RADS 2: repetir ultrasonido en un año", False, "O-RADS 2 corresponde a lesiones clásicamente benignas (<1 % riesgo)."),
                        ("O-RADS 3: control con anticonceptivos orales", False, "O-RADS 3 (1–<10 %) no incluye papilas múltiples vascularizadas ni ascitis."),
                        ("O-RADS 4: biopsia ambulatoria percutánea de la pared quística", False, "El riesgo aquí supera claramente el 50 % y jamás debe puncionarse un quiste ovárico sospechoso confinado."),
                        ("O-RADS 5: referencia directa a ginecología oncológica para planeación quirúrgica", True, "Exacto: múltiples papilas vascularizadas y ascitis elevan el riesgo de malignidad a >=50 % (O-RADS 5)."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 49 años se somete a cirugía por tumor ovárico derecho de 8 cm aparentemente confinado (estadio IA). Durante la extracción laparoscópica se rompe la cápsula tumoral derramando líquido neoplásico en pelvis. ¿Cómo cambia su estadificación FIGO?",
                    [
                        ("Permanece estadio IA si se lava con solución salina tibia", False, "El lavado peritoneal no revierte la ruptura capsular intraoperatoria."),
                        ("Se eleva a estadio IC1 por derrame quirúrgico", True, "Correcto: IC1 denota ruptura iatrogénica intraoperatoria y puede modificar la indicación de quimioterapia adyuvante."),
                        ("Se reclasifica directamente a estadio IIIB", False, "El estadio IIIB requiere implantes peritoneales macroscópicos extrapélvicos <=2 cm."),
                        ("Asciende a estadio IVB", False, "IVB corresponde a metástasis parenquimatosas o extraabdominales."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente de 67 años con carcinomatosis peritoneal extensa, implantes masivos en la raíz del mesenterio y en el hilio hepático en laparoscopía diagnóstica (biopsia positiva para carcinoma seroso de alto grado) tiene albúmina de 2.4 g/dL. ¿Cuál es la estrategia más adecuada?",
                    [
                        ("Forzar citorreducción primaria dejando enfermedad residual de 4 cm", False, "La citorreducción subóptima con alta morbilidad no ofrece beneficio frente a quimioterapia neoadyuvante."),
                        ("Iniciar tres a cuatro ciclos de quimioterapia neoadyuvante (carboplatino-paclitaxel) y valorar cirugía de intervalo", True, "Exacto: en baja probabilidad de R0 o fragilidad nutricional/comorbilidad, la neoadyuvancia logra supervivencia equivalente con menor morbilidad."),
                        ("Realizar exclusivamente salpingooforectomía bilateral sin quimioterapia", False, "Es insuficiente ante enfermedad peritoneal avanzada."),
                        ("Administrar únicamente radioterapia abdominal total", False, "No es el tratamiento estándar del carcinoma epitelial de ovario avanzado."),
                    ],
                ),
                preg(
                    4,
                    "Según el ensayo LION (2019), ¿en cuál de las siguientes pacientes con carcinoma epitelial de ovario avanzado está indicada la linfadenectomía pélvica y paraaórtica sistemática?",
                    [
                        ("En ninguna paciente con ganglios clínicamente negativos en imagen y palpación tras citorreducción R0", True, "Correcto: LION demostró mayor morbilidad y mortalidad temprana sin beneficio de supervivencia si los ganglios lucen sanos."),
                        ("En todas las pacientes estadio IIIC aunque los ganglios no estén aumentados", False, "Contradice directamente los resultados del ensayo LION."),
                        ("Únicamente cuando la ascitis inicial es menor de 100 mL", False, "El volumen de ascitis no dicta la necesidad de linfadenectomía sistemática."),
                        ("Solo si se utiliza quimioterapia neoadyuvante previa", False, "La resección ganglionar se restringe a ganglios aumentados o sospechosos."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 58 años con carcinoma seroso de alto grado estadio IIIB alcanza respuesta completa tras seis ciclos de carboplatino-paclitaxel; su estudio somático reporta mutación patogénica BRCA1. ¿Qué tratamiento de mantenimiento demostró mayor beneficio en el ensayo SOLO-1?",
                    [
                        ("Olaparib en mantenimiento", True, "Exacto: SOLO-1 demostró una prolongación sin precedentes de supervivencia libre de progresión y global con olaparib en portadoras de mutación BRCA."),
                        ("Tamoxifeno continuo durante cinco años", False, "No es comparable al beneficio de los inhibidores PARP en BRCA mutado."),
                        ("Bleomicina con etopósido de consolidación", False, "Esquema propio de tumores de células germinales, no epiteliales de alto grado."),
                        ("Vigilancia expectante omitiendo cualquier mantenimiento", False, "Priva a la paciente de un estándar de cuidado con impacto sustancial en supervivencia."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer de 21 años presenta masa anexial sólida izquierda de 11 cm con elevación marcada de alfa-fetoproteína (AFP 4,200 ng/mL) y deshidrogenasa láctica, mientras el CA-125 es normal. ¿Cuál es el diagnóstico más probable y la estrategia quirúrgica?",
                    [
                        ("Carcinoma seroso de alto grado; histerectomía total con ooforectomía bilateral", False, "Raro a los 21 años y no eleva masivamente la alfa-fetoproteína."),
                        ("Tumor germinal (seno endodérmico); salpingooforectomía unilateral preservadora de fertilidad y quimioterapia BEP", True, "Correcto: los tumores germinales responden extraordinariamente a BEP, permitiendo cirugía conservadora incluso si están avanzados."),
                        ("Tumor mucinoso intestinal; colectomía derecha inmediata", False, "Los tumores mucinosos gastrointestinales elevan ACE, no AFP."),
                        ("Fibroma benigno; observación sin cirugía", False, "AFP >4,000 indica neoplasia maligna germinal agresiva."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es el protocolo patológico recomendado para analizar las trompas de Falopio tras una salpingooforectomía reductora de riesgo en una portadora de mutación BRCA1?",
                    [
                        ("Corte único representativo del istmo tubárico", False, "Omitiría lesiones ocultas en la fimbria distal donde nacen los carcinomas serosos intraepiteliales."),
                        ("Protocolo SEE-FIM (sección y examen exhaustivo de la fimbria tubárica)", True, "Exacto: SEE-FIM maximiza la detección de lesiones precursoras o carcinoma oculto fimbrial en portadoras BRCA."),
                        ("Estudio citológico líquido exclusivo sin inclusión histológica", False, "No detecta adecuadamente la invasión estromal ni las lesiones intraepiteliales."),
                        ("Descartar las trompas si lucen macroscópicamente normales", False, "Es un error crítico; hasta 5 % de las piezas aparentemente sanas contienen carcinoma oculto."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente con carcinoma epitelial de ovario recurre 16 meses después del platino con lesión peritoneal única resecable. ¿Qué conjunto de criterios corresponde al puntaje AGO positivo (DESKTOP III) que respalda citorreducción secundaria?",
                    [
                        ("Ascitis >2 litros, estado funcional ECOG 3 y residual previo >2 cm", False, "Todos son factores desfavorables que excluyen citorreducción secundaria."),
                        ("Buen estado funcional (ECOG 0), resección R0 en cirugía primaria y ascitis <=500 mL", True, "Correcto: estos tres criterios definen el puntaje AGO positivo asociado con beneficio en supervivencia al lograr nueva resección R0."),
                        ("Tumor mucinoso con progresión durante el primer mes de platino", False, "Corresponde a enfermedad refractaria al platino sin indicación quirúrgica de rutina."),
                        ("Elevación aislada de CA-125 sin lesión visible en imagen", False, "No se indica cirugía ni quimioterapia temprana solo por CA-125 sin correlación clínica o de imagen."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Masa anexial O-RADS 5 y decisión entre citorreducción primaria y neoadyuvancia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 60 años con distensión abdominal, pérdida de 5 kg y saciedad temprana de dos meses. Ultrasonido transvaginal: lesión anexial bilateral multilocular-sólida de 9 cm con cuatro papilas vascularizadas y ascitis moderada. CA-125 en 720 U/mL y ACE normal. ¿Qué categoría O-RADS y acción inicial corresponden?",
                        "opciones": [
                            {
                                "t": "O-RADS 5; referencia a ginecología oncológica, tomografía toracoabdominopélvica y planeación sin drenar quiste",
                                "ok": True,
                                "fb": "Correcto. Riesgo de malignidad >=50 %, se requiere estadificación tomográfica y manejo por equipo oncológico especializado.",
                                "ir": "n2",
                            },
                            {
                                "t": "O-RADS 3; vigilancia ecográfica semestral y anticonceptivos combinados",
                                "ok": False,
                                "fb": "Subestima gravemente una neoplasia maligna muy probable en paciente posmenopáusica con ascitis.",
                                "ir": "n2",
                            },
                            {
                                "t": "Punción transvaginal para aspirar el líquido de los quistes y evitar cirugía",
                                "ok": False,
                                "fb": "Contraindicada: provoca siembra peritoneal y no sustituye la estadificación quirúrgica.",
                                "ir": "n2",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La tomografía muestra engrosamiento omental y líquido libre sin metástasis hepáticas parenquimatosas ni derrame pleural masivo. En la laparoscopía de evaluación se observa infiltración mesentérica confluente que impide resección completa inicial y se toma biopsia que confirma carcinoma seroso de alto grado. ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {
                                "t": "Iniciar tres a cuatro ciclos de quimioterapia neoadyuvante (carboplatino-paclitaxel) para intentar cirugía de intervalo R0",
                                "ok": True,
                                "fb": "Excelente. Confirmada la histología y la baja probabilidad de R0 inicial, la neoadyuvancia iguala supervivencia con menor morbilidad.",
                                "ir": "n3",
                            },
                            {
                                "t": "Continuar inmediatamente con resección parcial dejando nódulos >3 cm en mesenterio",
                                "ok": False,
                                "fb": "La citorreducción subóptima suma complicaciones graves sin igualar el pronóstico de la resección R0.",
                                "ir": "n3",
                            },
                            {
                                "t": "Administrar radioterapia pélvica radical y suspender toda quimioterapia",
                                "ok": False,
                                "fb": "No es tratamiento efectivo ni estándar para carcinomatosis serosa de alto grado.",
                                "ir": "n3",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Tras tres ciclos logra excelente respuesta, cirugía de intervalo R0 (ganglios clínicamente negativos sin linfadenectomía sistemática) y completa seis ciclos totales. ¿Qué estudio molecular y terapia de mantenimiento corresponden?",
                        "opciones": [
                            {
                                "t": "Estudio germinal/somático de BRCA1/2 y HRD para iniciar mantenimiento con inhibidor PARP (olaparib/niraparib)",
                                "ok": True,
                                "fb": "Adecuado. Todo carcinoma seroso de alto grado requiere BRCA/HRD al diagnóstico para optimizar supervivencia con inhibidores PARP y asesorar a la familia.",
                                "ir": "fin",
                            },
                            {
                                "t": "Omitir estudio BRCA porque no tiene antecedentes familiares de cáncer de mama",
                                "ok": False,
                                "fb": "Hasta la mitad de las mutaciones BRCA en ovario ocurren sin historia familiar evidente.",
                                "ir": "fin",
                            },
                            {
                                "t": "Indicar linfadenectomía de segunda mirada a los dos meses de terminar quimioterapia",
                                "ok": False,
                                "fb": "Las cirugías de segunda mirada no mejoran supervivencia y fueron abandonadas.",
                                "ir": "fin",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje moderno del cáncer de ovario, trompa y peritoneo: clasificación O-RADS 5, selección racional hacia neoadyuvancia basada en biopsia y resecabilidad, respeto a LION y mantenimiento guiado por BRCA/HRD.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACR O-RADS US v2022 Risk Stratification Update (Radiology)", "anio": 2023, "url": "https://doi.org/10.1148/radiol.230685"},
                {"nombre": "IOTA ADNEX Multicentre Diagnostic Study — Van Calster (BMJ)", "anio": 2014, "url": "https://doi.org/10.1136/bmj.g5920"},
                {"nombre": "ESGO–ESMO–ESP Consensus Ovarian Cancer Recommendations (Ann Oncol)", "anio": 2024, "url": "https://doi.org/10.1016/j.annonc.2023.11.015"},
                {"nombre": "ESMO Clinical Practice Guideline Epithelial Ovarian Cancer (Ann Oncol)", "anio": 2023, "url": "https://doi.org/10.1016/j.annonc.2023.07.011"},
            ],
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b2-cancer-vulva-vagina",
            "numero": 4,
            "anio": "R3",
            "bloque": 2,
            "estado": "educativo",
            "aprobado": None,
            "titulo": "Cáncer de vulva y vagina",
            "subtitulo": "Estadificación FIGO 2021 de vulva y vagina, vías etiopatogénicas VPH frente a liquen escleroso, vulvectomía radical modificada con márgenes y reconstrucción perineal básica, ganglio centinela inguinofemoral y estudio GROINSS-V II, y quimiorradioterapia definitiva en cáncer vaginal primario",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo integral de cáncer de vulva y vagina R3: nueva medición estromal y cortes ganglionares de 5 mm en FIGO 2021 vulvar, criterios de ganglio centinela inguinofemoral (<4 cm) y radioterapia en micrometástasis (GROINSS-V II), reconstrucción perineal básica y quimiorradioterapia en cáncer primario de vagina",
            "preguntaInicial": "Ingresa una paciente de 68 años con antecedente de liquen escleroso vulvar y úlcera indurada de 2.8 cm en el labio mayor derecho, ubicada a 2 cm de la línea media, con biopsia de carcinoma epidermoide queratinizante (invasión estromal de 3 mm) y ultrasonido inguinal bilateral sin adenopatías sospechosas. ¿Qué estadio clínico-patológico inicial corresponde en FIGO 2021, qué cirugía vulvar e inguinal es el estándar y qué decisión aplicarías si el ganglio centinela mostrara una micrometástasis de 1.4 mm?",
            "resumen": {
                "intro": "Los carcinomas de vulva y vagina representan neoplasias ginecológicas poco frecuentes (alrededor de 4 a 5 % y 1 a 2 % del tracto genital femenino respectivamente), pero exigen un manejo oncológico de alta precisión porque pequeñas variaciones quirúrgicas o radioterápicas impactan profundamente la supervivencia, la imagen corporal, la función sexual y la morbilidad linfática. En tercer año de residencia resulta imprescindible dominar la actualización FIGO 2021, el paradigma conservador inguinal derivado de GROINSS-V II y las reglas estrictas para definir cáncer vaginal primario.",
                "secciones": [
                    {
                        "titulo": "Etiopatogenia dual, diagnóstico y estadificación FIGO 2021 del cáncer de vulva",
                        "rotulos": [
                            "Vía VPH frente a liquen escleroso",
                            "Estadios I y II con nueva medición estromal",
                            "Estadios IIIA, IIIB y IIIC (corte de 5 mm)",
                            "Estadios IVA, IVB y sufijo r de imagen",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b2-svg-cancer-vulva-vagina",
                            "Esquema operativo de FIGO 2021 vulvar (invasión estromal y umbral ganglionar de 5 mm), vulvectomía y reconstrucción perineal, ganglio centinela con GROINSS-V II y manejo vaginal.",
                        ),
                        "puntos": [
                            "El carcinoma epidermoide vulvar (~90 %) sigue dos vías biológicas bien definidas: una asociada con virus del papiloma humano (mujeres jóvenes, neoplasia intraepitelial vulvar usual, sobreexpresión intensa de p16 y mejor respuesta a radiación) y otra independiente (mujeres mayores, liquen escleroso o neoplasia intraepitelial diferenciada, p53 mutado y mayor tendencia a recaída y agresividad local).",
                            "Ante toda lesión vulvar sospechosa, úlcera persistente, tumoración exofítica o prurito refractario se realiza biopsia en sacabocados incluyendo estroma subyacente. En FIGO 2021 la invasión estromal se mide desde la membrana basal de la cresta epitelial displásica adyacente más profunda hasta el punto tumoral más profundo. IA: <=2 cm e invasión <=1 mm; IB: >2 cm o >1 mm; II: tercio inferior de uretra, vagina o ano.",
                            "El estadio III FIGO 2021 incorporó cortes métricos alineados directamente con el pronóstico: IIIA abarca extensión a dos tercios superiores de uretra o vagina, mucosa vesical o rectal, o bien ganglios inguinofemorales <=5 mm (cualquier número). IIIB comprende ganglios >5 mm (cualquier número). IIIC corresponde a metástasis ganglionar regional con extensión extracapsular confirmada.",
                            "El estadio IVA se reserva para tumor fijo al hueso pélvico o ganglios inguinofemorales fijos o ulcerados; IVB representa metástasis a distancia, incluyendo ganglios pélvicos (iliacos externos o superiores). La revisión 2021 permite incorporar imagen moderna (ultrasonido inguinal de alta frecuencia, resonancia magnética o tomografía) añadiendo el sufijo r cuando corresponda.",
                        ],
                    },
                    {
                        "titulo": "Vulvectomía radical modificada, márgenes quirúrgicos y reconstrucción perineal",
                        "rotulos": [
                            "Abandono de la cirugía en bloque en mariposa",
                            "Márgenes macroscópicos y patológicos",
                            "Técnica de incisiones separadas y drenajes",
                            "Principios de reconstrucción perineal básica",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Sutura sin tensión con técnica cuidadosa de eversión cutánea en reconstrucción perineal y colgajos locales para prevenir dehiscencia, estenosis introital e infección posoperatoria.",
                        ),
                        "puntos": [
                            "La antigua vulvectomía radical en bloque con incisión en mariposa quedó obsoleta por su altísima tasa de dehiscencia de heridas, necrosis cutánea, infección y linfedema severo crónico. El estándar actual en estadios tempranos es la escisión local radical amplia o vulvectomía radical modificada mediante incisiones separadas (triple incisión), conservando tejido vulvar sano y función anatómica.",
                            "Se planifican márgenes quirúrgicos macroscópicos de 1 a 2 cm hasta el plano profundo de la fascia perineal (diafragma urogenital), con meta de margen histológico libre idealmente >=8 mm en tejido fijado con formol (sin embargo, en proximidad de uretra, clítoris o ano, las guías ESGO 2023 aceptan márgenes algo menores priorizando preservación funcional o radioterapia individualizada).",
                            "En el cáncer microinvasivo estadio IA (<=2 cm e invasión <=1 mm) basta escisión local amplia sin evaluación ganglionar, dado el riesgo metastásico <1 %. En estadio IB o II siempre se añade estadificación inguinofemoral. Cuando el cierre primario directo amenaza con estrechar el introito vaginal o generar tensión excesiva, se planea cobertura con colgajo.",
                            "La reconstrucción perineal básica emplea colgajos fasciocutáneos locales (avance V-Y glúteo o de muslo posterior, colgajo en pétalo de loto o romboidal de Limberg) que aportan tejido bien vascularizado fuera de zonas previamente irradiadas. Una hemostasia minuciosa, sutura sin tensión con puntos de aproximación profunda y drenajes cerrados al vacío reducen sustancialmente dehiscencia e infección.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 71 años presenta lesión unifocal de 1.5 cm en labio mayor con biopsia de carcinoma epidermoide y profundidad de invasión estromal de 0.7 mm (medida según FIGO 2021). ¿Requiere ganglio centinela inguinofemoral?",
                            "respuesta": "No. Cumple criterios de estadio IA (<=2 cm e invasión <=1 mm), cuyo riesgo de metástasis ganglionar es menor al 1 %; el tratamiento adecuado es escisión local amplia sin disección ni mapeo inguinal.",
                        },
                    },
                    {
                        "titulo": "Ganglio centinela inguinofemoral, GROINSS-V II y linfadenectomía",
                        "rotulos": [
                            "Candidatas a ganglio centinela inguinal",
                            "Lateralidad: lesión lateral frente a línea media",
                            "Impacto de GROINSS-V II en micrometástasis",
                            "Linfadenectomía completa y adyuvancia",
                        ],
                        "puntos": [
                            "Según ESGO 2023, la biopsia de ganglio centinela inguinofemoral es estándar en carcinoma epidermoide unifocal <4 cm, sin ganglios palpables ni sospechosos por imagen (ecografía inguinal de alta frecuencia con punción dirigida ante duda). Exige doble trazador (radiocoloide de tecnecio más colorante azul vital o verde de indocianina) y ultraestadificación patológica sistemática.",
                            "El drenaje linfático vulvar dicta rigurosamente la lateralidad: tumores laterales bien separados (>1 cm de la línea media) sin compromiso clitoriano ni perineal solo requieren evaluación inguinal ipsilateral. Las lesiones que se encuentran a <=1 cm de la línea media, la tocan o la cruzan exigen obligatoriamente estadificación inguinofemoral bilateral desde el inicio.",
                            "El ensayo GROINSS-V II (Oonk, 2021) cambió la práctica mundial: ante micrometástasis (<=2 mm) en el ganglio centinela, la radioterapia inguinofemoral dirigida (50 Gy) logra bajo riesgo de recaída con mucho menor linfedema que la linfadenectomía completa. En cambio, ante macrometástasis (>2 mm) la radioterapia sola resulta insuficiente y se requiere disección completa más adyuvancia.",
                            "Cuando existe tumor >=4 cm, lesión multifocal o ganglios sospechosos confirmados, se indica linfadenectomía inguinofemoral completa (ganglios superficiales y profundos mediales a la vena femoral respetando fascia lata cuando procede). La radioterapia adyuvante pélvico-inguinal con cisplatino sensibilizador se indica ante >1 ganglio positivo, metástasis >5 mm o extensión extracapsular (IIIC).",
                        ],
                        "ejercicio": {
                            "pregunta": "En un carcinoma vulvar unifocal de 3.2 cm lateral, la ultraestadificación del ganglio centinela ipsilateral revela una macrometástasis de 3.8 mm sin extensión extracapsular. ¿Puede sustituirse la disección inguinal completa por radioterapia exclusiva según GROINSS-V II?",
                            "respuesta": "No. GROINSS-V II solo avaló radioterapia exclusiva en micrometástasis <=2 mm; ante macrometástasis >2 mm la tasa de recaída con radioterapia sola resulta inaceptable, por lo que debe realizarse linfadenectomía inguinofemoral completa seguida de adyuvancia según criterios patológicos.",
                        },
                    },
                    {
                        "titulo": "Enfermedad vulvar localmente avanzada, recidiva y tumores raros",
                        "rotulos": [
                            "Quimiorradioterapia definitiva preservadora",
                            "Recurrencia local y manejo inguinal",
                            "Melanoma vulvar y enfermedad de Paget",
                            "Prevención y vacunación contra VPH",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Integración de quimiorradioterapia sensibilizada con cisplatino, estrategias preservadoras de esfínteres y terapias sistémicas en carcinomas vulvares y vaginales avanzados o recurrentes.",
                        ),
                        "ejercicio": {
                            "pregunta": "Una mujer de 67 años consulta por placa eritematosa descamativa vulvar refractaria a antimicóticos por ocho meses; la biopsia reporta enfermedad de Paget extramamaria. ¿Qué evaluación adicional obligatoria debes ordenar antes de resecar?",
                            "respuesta": "Descartar adenocarcinoma invasor subyacente y malignidades viscerales sincrónicas mediante exploración dermatológica completa, colonoscopía, evaluación urotelial (cistoscopía o citología urinaria según síntoma) y mastografía vigente, dada la asociación conocida con cánceres digestivos, urinarios y mamarios.",
                        },
                        "puntos": [
                            "En tumores localmente avanzados donde la cirugía de inicio exigiría exenteración pélvica o sacrificar uretra proximal, clítoris o esfínter anal (estadios II–IVA), la quimiorradioterapia definitiva (cisplatino semanal con radioterapia externa e impulso conformado al tumor) ofrece preservación de órganos y elevadas tasas de respuesta clínica completa y control locorregional.",
                            "En recaída vulvar local aislada sin compromiso inguinal previo ni radioterapia previa, la reescisión amplia suele ser curativa. En cambio, la recaída ganglionar inguinofemoral conlleva muy mal pronóstico y exige abordaje multimodal intensivo (resección si resulta factible, radioterapia y quimioterapia), siendo prioritario evitar cualquier fallo en el manejo inicial de la ingle.",
                            "La enfermedad de Paget extramamaria vulvar se manifiesta como placa eritematosa descamativa crónica refractaria; se asocia con adenocarcinoma invasor subyacente o visceral sincrónico (colorrectal, urotelial, mamario), requiriendo exclusión sistémica dirigida y excisión o imiquimod seleccionado. El melanoma vulvar representa el segundo tipo maligno y se estadifica según criterios cutáneos (espesor de Breslow y sistema AJCC).",
                            "La vacunación contra el virus del papiloma humano y el control riguroso del liquen escleroso con corticosteroides ultrapotentes tópicos (propionato de clobetasol) disminuyen significativamente el riesgo de progresión a carcinoma invasor vulvar. El tratamiento dermatológico crónico debe vigilarse de por vida debido al riesgo acumulado de neoplasia intraepitelial diferenciada.",
                        ],
                    },
                    {
                        "titulo": "Cáncer primario de vagina: diagnóstico, exclusión y estadificación FIGO",
                        "rotulos": [
                            "Criterios estrictos de primario vaginal",
                            "Histologías y factores de riesgo",
                            "Estadificación FIGO 2021 de vagina",
                            "Imagen y compromiso ganglionar diferenciado",
                        ],
                        "puntos": [
                            "El cáncer primario de vagina representa apenas 1 a 2 % de las neoplasias ginecológicas porque la mayoría de lesiones vaginales malignas corresponden a extensiones directas o metástasis de cérvix, endometrio, vulva o recto. Para clasificarlo como primario se exige ausencia comprobada de antecedente de cáncer cervical o vulvar en los últimos cinco años.",
                            "El carcinoma epidermoide (80 a 90 %) se vincula estrechamente con infección persistente por virus del papiloma humano de alto riesgo, tabaquismo e inmunosupresión, predominando en la pared posterior del tercio superior. El adenocarcinoma de células claras se relaciona clásicamente con exposición intrauterina a dietilestilbestrol; en niñas debe descartarse rabdomiosarcoma embrionario tipo botrioide.",
                            "La estadificación FIGO de vagina (reporte 2021) asigna estadio I al tumor limitado estrictamente a la pared vaginal; II cuando invade tejido paravaginal sin alcanzar pared pélvica; III cuando llega a pared pélvica, tercio inferior vaginal, produce hidronefrosis o afecta ganglios pélvicos o inguinales; IVA mucosa vesical o rectal o extrapélvico; IVB metástasis a distancia.",
                            "La resonancia magnética pélvica de alta resolución define profundidad tumoral y relación con tabique rectovaginal, vejiga y uretra, mientras la tomografía por emisión de positrones detecta ganglios. El drenaje linfático es dual: el tercio superior drena hacia ganglios pélvicos (similar a cérvix) y el tercio inferior hacia ganglios inguinofemorales (similar a vulva).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 59 años tratada por carcinoma epidermoide cervical hace 22 meses acude con lesión ulcerada de 2 cm en la cúpula vaginal. ¿Cómo clasificas este hallazgo y por qué?",
                            "respuesta": "No es un cáncer primario de vagina sino una recaída o persistencia de su carcinoma cervicouterino previo; para diagnosticar primario vaginal se exige intervalo libre sin neoplasia cervical ni vulvar de al menos cinco años.",
                        },
                    },
                    {
                        "titulo": "Tratamiento del cáncer de vagina, complicaciones y seguimiento",
                        "rotulos": [
                            "Cirugía en estadios tempranos seleccionados",
                            "Quimiorradioterapia y braquiterapia intersticial",
                            "Reconstrucción, estenosis y salud sexual",
                            "Vigilancia clínica integral",
                        ],
                        "puntos": [
                            "Siguiendo las guías ESTRO/ESGO/SIOPe 2023, la cirugía (vaginectomía parcial o radical con histerectomía o linfadenectomía según nivel anatómico) se reserva para tumores pequeños estadio I (<2 cm) en el tercio superior o cúpula vaginal donde es factible obtener márgenes amplios sin dañar vejiga ni recto ni anticipar necesidad de radioterapia adyuvante posterior.",
                            "En la mayoría de los casos (tumores mayores, tercio medio o inferior, estadios II–IVA), el estándar curativo es quimiorradioterapia definitiva con cisplatino semanal seguida de braquiterapia endocavitaria o intersticial guiada por imagen, cubriendo ganglios pélvicos y añadiendo obligatoriamente campos inguinales bilaterales cuando se compromete el tercio inferior vaginal.",
                            "La radioterapia pélvica e inguinal acarrea riesgo relevante de estenosis vaginal, fístulas rectovaginales o vesicovaginales, cistitis actínica, disfunción sexual y linfedema de miembros inferiores. El asesoramiento temprano sobre dilatadores vaginales, lubricantes, hidratantes, fisioterapia de suelo pélvico y estrógenos tópicos (en carcinoma epidermoide) preserva funcionalidad y calidad de vida.",
                            "El seguimiento para carcinomas de vulva y vagina consiste en exploración física y anogenital dirigida cada tres a seis meses los primeros dos años, semestral hasta el quinto año y posteriormente anual, vigilando de forma permanente la aparición de segundas neoplasias anogenitales vinculadas con virus del papiloma humano o recaídas del liquen escleroso.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 64 años sin antecedentes oncológicos consulta por sangrado vaginal y se confirma carcinoma epidermoide de 3.5 cm en la pared anterior del tercio inferior de la vagina invadiendo el tejido paravaginal sin alcanzar pared pélvica. ¿Qué campos ganglionares debe incluir la quimiorradioterapia?",
                            "respuesta": "Debe irradiar tanto ganglios pélvicos como ganglios inguinofemorales bilaterales, dado el drenaje linfático dual del tercio inferior vaginal hacia la ingle, complementando la radioterapia externa y cisplatino semanal con braquiterapia guiada por imagen.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de estadificación FIGO 2021 y manejo del cáncer de vulva",
                    "columnas": ["Estadio FIGO 2021", "Criterio definitorio", "Manejo vulvar", "Manejo inguinal"],
                    "filas": [
                        ["IA", "<=2 cm e invasión <=1 mm", "Escisión local radical amplia", "Omitir (riesgo <1 %)"],
                        ["IB (<4 cm unifocal)", ">2 cm o invasión >1 mm", "Vulvectomía radical modificada", "Centinela (bilateral si <=1 cm línea media)"],
                        ["IIIA", "Ganglio <=5 mm o mucosa superior", "Según resección o QRT", "Micrometástasis <=2 mm: RT (GROINSS-V II)"],
                        ["IIIB / IIIC", "Ganglio >5 mm / extracapsular", "Resección o QRT preservadora", "Disección completa + QRT pélvico-inguinal"],
                        ["IVA / IVB", "Fijo a hueso / ganglio pélvico", "QRT definitiva o paliativa", "Ganglio pélvico = metástasis distante IVB"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir la evaluación inguinal bilateral en un tumor vulvar que toca o se encuentra a <=1 cm de la línea media, del clítoris o del periné.",
                    "Realizar biopsia de ganglio centinela en un carcinoma vulvar multifocal, >=4 cm o con adenopatías inguinales palpables o sospechosas por imagen.",
                    "Indicar radioterapia inguinal sin linfadenectomía completa en una macrometástasis >2 mm en el ganglio centinela (fuera del beneficio de GROINSS-V II).",
                    "Practicar la antigua resección en bloque en mariposa en lugar de incisiones separadas (triple incisión), multiplicando dehiscencia y linfedema.",
                    "Etiquetar como cáncer primario de vagina a una lesión maligna vaginal en una paciente con antecedente reciente (<5 años) de cáncer cervical o vulvar.",
                    "Omitir la irradiación de los ganglios inguinales en un carcinoma del tercio inferior vaginal tratado con quimiorradioterapia definitiva.",
                    "Dejar sin biopsia una lesión vulvar ulcerada, indurada o una placa de prurito refractario en mujer mayor con liquen escleroso atribuida solo a micosis.",
                ],
                "perlas": [
                    "En FIGO 2021 vulvar, la invasión estromal se mide desde la membrana basal de la cresta epitelial displásica adyacente más profunda.",
                    "El umbral de 5 mm separa en FIGO 2021 vulvar el estadio IIIA (ganglios <=5 mm) del IIIB (>5 mm), mientras la extensión extracapsular es IIIC.",
                    "GROINSS-V II demostró que ante micrometástasis <=2 mm en el ganglio centinela vulvar, la radioterapia inguinal reemplaza con seguridad a la disección completa.",
                    "Los colgajos fasciocutáneos locales (V-Y, pétalo de loto, Limberg) permiten cerrar defectos amplios vulvares sin tensión ni estenosis introital.",
                    "El carcinoma primario de vagina es un diagnóstico de exclusión: descarta siempre compromiso cervical, endometrial, vulvar o rectal.",
                    "El drenaje linfático vaginal es dual: el tercio superior drena a pelvis y el tercio inferior hacia ganglios inguinofemorales.",
                    "En enfermedad vulvar avanzada donde la cirugía sacrificaría uretra o esfínter anal, la quimiorradioterapia definitiva logra alta preservación orgánica.",
                ],
            },
            "guion": {
                "entrada": "En el cuarto tema abordaremos cáncer de vulva y vagina con estándares R3: estadificación FIGO 2021, vulvectomía radical modificada con reconstrucción perineal, ganglio centinela bajo GROINSS-V II y manejo de los carcinomas vaginales primarios.",
                "puentes": [
                    "Comencemos por la biología dual del cáncer de vulva y los cambios exactos introducidos por FIGO 2021.",
                    "Revisemos la técnica de vulvectomía radical modificada, los márgenes quirúrgicos y los principios básicos de reconstrucción perineal.",
                    "Analicemos la selección para ganglio centinela inguinal y el cambio de paradigma aportado por GROINSS-V II.",
                    "Pasemos a la quimiorradioterapia preservadora en tumores avanzados, la enfermedad de Paget y el melanoma vulvar.",
                    "Entremos al cáncer primario de vagina, sus reglas estrictas de exclusión y el drenaje linfático diferenciado.",
                    "Cerremos comparando cirugía selectiva frente a quimiorradioterapia definitiva con braquiterapia y rehabilitación sexual.",
                ],
                "cierre": "Cuida el margen vulvar sin mutilar, decide con precisión si la ingle merece centinela, radiación o disección y recuerda el drenaje dual de la vagina.",
            },
            "tarjetas": [
                card("En FIGO 2021 de cáncer de vulva, ¿desde qué referencia exacta se mide la profundidad de invasión estromal?", "Desde la membrana basal de la cresta epitelial displásica adyacente más profunda hasta el punto más profundo de invasión tumoral."),
                card("¿Qué diferencia a los estadios IIIA, IIIB y IIIC del cáncer de vulva según FIGO 2021?", "IIIA: ganglio inguinal <=5 mm o extensión a uretra/vagina superior o mucosa vesical/rectal; IIIB: ganglio >5 mm; IIIC: extensión extracapsular."),
                card("¿Qué estadio FIGO 2021 corresponde a un tumor vulvar con ganglios pélvicos metastásicos (iliacos)?", "Estadio IVB (los ganglios pélvicos en cáncer vulvar equivalen a metástasis a distancia)."),
                card("¿Cuáles son las dos vías etiopatogénicas del carcinoma epidermoide vulvar y sus marcadores característicos?", "Vía VPH (jóvenes, VIN usual, p16 positivo) y vía independiente (mayores, liquen escleroso, VIN diferenciado, p53 mutado)."),
                card("¿Qué criterios permiten omitir la linfadenectomía y realizar ganglio centinela inguinofemoral según ESGO 2023?", "Tumor unifocal <4 cm sin adenopatías inguinales palpables ni sospechosas por imagen, utilizando doble trazador (tecnecio + azul/ICG)."),
                card("¿Cuándo es obligatoria la evaluación inguinofemoral bilateral frente a unilateral en cáncer vulvar?", "Es bilateral si la lesión toca, cruza o se sitúa a <=1 cm de la línea media (o compromete clítoris/periné); unilateral si es estrictamente lateral."),
                card("¿Qué práctica cambió el ensayo GROINSS-V II (2021) respecto al manejo del ganglio centinela vulvar positivo?", "Con micrometástasis <=2 mm, la radioterapia inguinal reemplaza con seguridad a la disección completa; con macrometástasis >2 mm sí se requiere linfadenectomía más adyuvancia."),
                card("¿Cuál es la meta de margen histológico en vulvectomía radical modificada y qué tipo de colgajos facilitan cierre sin tensión?", "Margen histológico ideal >=8 mm (macroscópico 1–2 cm); colgajos fasciocutáneos locales como V-Y, pétalo de loto o Limberg evitan tensión y estenosis."),
                card("¿Qué neoplasia visceral debe descartarse ante el diagnóstico de enfermedad de Paget extramamaria vulvar?", "Adenocarcinoma invasor subyacente o visceral sincrónico, particularmente de origen colorrectal, urotelial o mamario."),
                card("¿Qué regla temporal excluye el diagnóstico de carcinoma primario de vagina?", "El antecedente de cáncer cervical o vulvar dentro de los últimos cinco años; la mayoría de tumores vaginales malignos son secundarios."),
                card("¿Cómo difiere el drenaje linfático del tercio superior frente al tercio inferior de la vagina?", "El tercio superior drena hacia ganglios pélvicos (similar a cérvix) y el tercio inferior hacia ganglios inguinofemorales (similar a vulva)."),
                card("¿En qué casos específicos se acepta cirugía primaria en cáncer de vagina según ESTRO/ESGO/SIOPe 2023?", "En lesiones estadio I pequeñas (<2 cm) del tercio superior o cúpula vaginal resecables con márgenes libres sin morbilidad urinaria/rectal ni necesidad de radioterapia posterior."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En una pieza de vulvectomía por carcinoma epidermoide se halla una lesión de 2.4 cm con invasión estromal de 3 mm y dos ganglios inguinales derechos con focos metastásicos de 3.2 mm y 4.1 mm sin extensión extracapsular. ¿Cuál es el estadio FIGO 2021?",
                    [
                        ("IB", False, "IB se limita a la vulva sin compromiso ganglionar regional."),
                        ("IIIA", True, "Exacto: en FIGO 2021 cualquier número de ganglios inguinofemorales <=5 mm sin ruptura capsular asigna estadio IIIA."),
                        ("IIIB", False, "IIIB requiere al menos una metástasis ganglionar >5 mm."),
                        ("IIIC", False, "IIIC implica extensión extracapsular, ausente en este informe."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 69 años con carcinoma epidermoide vulvar unifocal de 2.6 cm situado a 5 mm de la línea media y con ingles clínicamente y ecográficamente negativas es candidata a ganglio centinela. ¿Cuál es la lateralidad obligatoria del mapeo?",
                    [
                        ("Solo ingle del lado con mayor grosor tumoral", False, "Por estar a <=1 cm de la línea media el drenaje linfático es bilateral cruzado."),
                        ("Evaluación de ganglio centinela inguinofemoral bilateral", True, "Correcto: toda lesión a <=1 cm de la línea media exige obligatoriamente estadificación inguinal bilateral."),
                        ("No requiere estadificación inguinal por ser menor de 3 cm", False, "Solo el estadio IA (<=2 cm e invasión <=1 mm) exime de estudio inguinal."),
                        ("Linfadenectomía pélvica exclusiva omitiendo las ingles", False, "El primer relevo vulvar es siempre inguinofemoral, no pélvico."),
                    ],
                ),
                preg(
                    3,
                    "Tras un procedimiento de ganglio centinela en un carcinoma vulvar IB, la ultraestadificación reporta una micrometástasis de 1.5 mm en un ganglio derecho sin extensión extracapsular. De acuerdo con GROINSS-V II, ¿qué conducta es equivalente en control con menor linfedema?",
                    [
                        ("Radioterapia dirigida a la región inguinofemoral en lugar de disección completa", True, "Exacto: GROINSS-V II validó que en micrometástasis <=2 mm la radioterapia inguinal reemplaza con seguridad a la linfadenectomía."),
                        ("Observación sin tratamiento adicional", False, "Una metástasis de 1.5 mm sin tratamiento eleva gravemente el riesgo de recaída inguinal letal."),
                        ("Quimioterapia oral en monoterapia sin radiación ni cirugía", False, "No es alternativa estándar para ganglio centinela positivo."),
                        ("Exenteración pélvica inmediata", False, "Desproporcionado y carente de indicación."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál de las siguientes pacientes con carcinoma epidermoide vulvar NO es candidata a biopsia de ganglio centinela según ESGO 2023?",
                    [
                        ("Lesión unifocal de 2.5 cm, ingles negativas por palpación y ecografía", False, "Sí cumple todos los requisitos para ganglio centinela."),
                        ("Tumor de 4.8 cm multifocal en ambos labios mayores", True, "Correcto: el tamaño >=4 cm y la multifocalidad contraindican el centinela por tasa inaceptable de falsos negativos."),
                        ("Lesión lateral unifocal de 3.0 cm con invasión de 4 mm e ingle sana", False, "Sí es candidata a centinela ipsilateral."),
                        ("Tumor de 1.8 cm en línea media con invasión de 2.5 mm e ingles sanas", False, "Sí es candidata a centinela bilateral."),
                    ],
                ),
                preg(
                    5,
                    "¿Qué ventaja aporta la técnica de triple incisión (incisiones separadas) y colgajos locales V-Y frente a la clásica vulvectomía en bloque en mariposa?",
                    [
                        ("Elimina totalmente el riesgo de recurrencia pélvica en estadio IVB", False, "No aplica a enfermedad metastásica IVB."),
                        ("Reduce drásticamente dehiscencia de heridas, necrosis cutánea, estenosis introital y linfedema severo", True, "Exacto: preservar puentes cutáneos saludables y cerrar sin tensión mejora recuperación sin perder radicalidad oncológica."),
                        ("Sustituye la necesidad de evaluar los ganglios inguinofemorales", False, "La estadificación ganglionar sigue siendo igual de obligatoria."),
                        ("Permite omitir márgenes quirúrgicos libres", False, "Los márgenes siguen buscándose >=8 mm histológicos."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente de 62 años con liquen escleroso vulvar presenta placa eritematosa persistente cuya biopsia confirma carcinoma epidermoide de 1.4 cm con invasión de 0.6 mm desde la cresta epitelial displásica adyacente más profunda (FIGO 2021). ¿Cuál es el manejo quirúrgico correcto?",
                    [
                        ("Escisión local amplia sin evaluación ganglionar inguinofemoral", True, "Correcto: es estadio IA (<=2 cm e invasión <=1 mm), con riesgo metastásico inguinal <1 %."),
                        ("Vulvectomía radical total más linfadenectomía bilateral", False, "Representa un sobretratamiento severo en estadio IA."),
                        ("Quimiorradioterapia definitiva con braquiterapia intersticial", False, "Se reserva para enfermedad avanzada, no para estadio IA."),
                        ("Observación con esteroides tópicos únicamente", False, "Ya existe carcinoma invasor que exige excisión con margen adecuado."),
                    ],
                ),
                preg(
                    7,
                    "Una mujer de 55 años tratada hace tres años por carcinoma epidermoide cervicouterino acude ahora con lesión maligna de 2.5 cm en el tercio superior de la vagina. ¿Cómo debe clasificarse?",
                    [
                        ("Cáncer primario de vagina estadio I", False, "Para definir primario vaginal se requiere ausencia de cáncer cervical o vulvar en los últimos cinco años."),
                        ("Recaída o enfermedad secundaria de su cáncer cervicouterino previo", True, "Exacto: debido al antecedente cervical menor a cinco años, no cumple criterio de cáncer primario vaginal."),
                        ("Cáncer de vulva estadio II", False, "Ni afecta vulva ni corresponde a ese primario."),
                        ("Neoplasia trofoblástica metastásica", False, "No guarda relación clínica ni histológica."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la modalidad curativa estándar para una paciente con carcinoma epidermoide primario del tercio medio e inferior de la vagina (estadio II FIGO, invasión paravaginal)?",
                    [
                        ("Histerectomía radical vaginal exclusiva", False, "No cubre tejido paravaginal ni ganglios inguinales/pélvicos."),
                        ("Quimiorradioterapia definitiva (cisplatino semanal) con braquiterapia guiada por imagen cubriendo pelvis e ingles", True, "Exacto: en estadios II–IVA o tercio inferior vaginal, la QRT definitiva preservadora con braquiterapia es el tratamiento de elección."),
                        ("Escisión superficial con láser CO2", False, "Solo aplica a lesiones intraepiteliales (VAIN), nunca a invasor estadio II."),
                        ("Hormonoterapia oral combinada por 24 meses", False, "El carcinoma epidermoide vaginal no es dependiente de hormonas."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Estadificación inguinal guiada por GROINSS-V II en cáncer vulvar",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 70 años con prurito crónico y antecedente de liquen escleroso. Exploración: lesión indurada unifocal de 2.8 cm en labio mayor derecho, separada 2.5 cm de la línea media. Biopsia: carcinoma epidermoide con invasión de 3.5 mm. Ingles negativas por palpación y ultrasonido de alta frecuencia. ¿Qué tratamiento planificas?",
                        "opciones": [
                            {
                                "t": "Vulvectomía radical modificada (margen amplio) con biopsia de ganglio centinela inguinal derecho usando doble trazador",
                                "ok": True,
                                "fb": "Correcto. Tumor unifocal <4 cm lateral (>1 cm de línea media) con ingle negativa cumple criterios de ESGO 2023 para centinela ipsilateral.",
                                "ir": "n2",
                            },
                            {
                                "t": "Vulvectomía radical en mariposa con linfadenectomía pélvica e inguinal bilateral",
                                "ok": False,
                                "fb": "Excesivo y obsoleto: eleva enormemente la morbilidad sin mejorar control oncológico.",
                                "ir": "n2",
                            },
                            {
                                "t": "Escisión local simple sin evaluación inguinal",
                                "ok": False,
                                "fb": "Invasión >1 mm (>2 cm) define estadio IB; omitir estadificación inguinal arriesga recaída regional fatal.",
                                "ir": "n2",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La patología reporta márgenes libres de 10 mm y un ganglio centinela derecho con micrometástasis de 1.6 mm sin extensión extracapsular (FIGO 2021 IIIA). ¿Cuál es el siguiente paso respaldado por GROINSS-V II?",
                        "opciones": [
                            {
                                "t": "Radioterapia inguinofemoral derecha dirigida (50 Gy) evitando disección completa",
                                "ok": True,
                                "fb": "Excelente. Con micrometástasis <=2 mm, GROINSS-V II demostró control seguro y menor linfedema frente a la linfadenectomía completa.",
                                "ir": "n3",
                            },
                            {
                                "t": "Vigilancia sin ningún tratamiento adyuvante",
                                "ok": False,
                                "fb": "No tratar un ganglio positivo produce tasas elevadas de recaída inguinal con alta mortalidad.",
                                "ir": "n3",
                            },
                            {
                                "t": "Quimioterapia neoadyuvante con EMA-CO",
                                "ok": False,
                                "fb": "EMA-CO corresponde a neoplasia trofoblástica gestacional de alto riesgo, no a cáncer de vulva.",
                                "ir": "n3",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "A los dos años, la paciente acude sin recaída pero con prurito leve y placas blanquecinas del liquen escleroso residual en el labio izquierdo. ¿Cuál es la conducta preventiva?",
                        "opciones": [
                            {
                                "t": "Mantener corticosteroides tópicos ultrapotentes (clobetasol) en esquema de mantenimiento y vigilancia dermatológica semestral",
                                "ok": True,
                                "fb": "Correcto. El control crónico del liquen escleroso reduce riesgo de segunda neoplasia diferenciada y permite detección temprana.",
                                "ir": "fin",
                            },
                            {
                                "t": "Alta definitiva porque nunca habrá segundo tumor tras cinco meses sin recaída",
                                "ok": False,
                                "fb": "Las pacientes con liquen escleroso y neoplasia vulvar previa mantienen alto riesgo local de por vida.",
                                "ir": "fin",
                            },
                            {
                                "t": "Solicitar tomografía cerebral semestral de rutina",
                                "ok": False,
                                "fb": "No existe indicación de imagen cerebral asintomática en cáncer vulvar temprano.",
                                "ir": "fin",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Concluiste el caso de cáncer de vulva y vagina: aplicación precisa de FIGO 2021, mapeo selectivo con doble trazador, adopción de radioterapia en micrometástasis (GROINSS-V II) y vigilancia crónica del liquen escleroso.",
                    },
                },
            },
            "guias": [
                {"nombre": "FIGO Staging for Carcinoma of the Vulva: 2021 — Olawaiye (IJGO)", "anio": 2021, "url": "https://doi.org/10.1002/ijgo.13880"},
                {"nombre": "ESGO Guidelines for Vulvar Cancer — Update 2023 (Oonk et al.)", "anio": 2023, "url": "https://doi.org/10.1136/ijgc-2023-004486"},
                {"nombre": "FIGO Cancer of the Vagina: 2021 Update — Adams et al. (IJGO)", "anio": 2021, "url": "https://doi.org/10.1002/ijgo.13867"},
                {"nombre": "ESTRO/ESGO/SIOPe Guidelines for Vaginal Cancer 2023 (Nout et al.)", "anio": 2023, "url": "https://doi.org/10.1136/ijgc-2023-004695"},
            ],
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b2-neoplasia-trofoblastica-gestacional",
            "numero": 5,
            "anio": "R3",
            "bloque": 2,
            "estado": "educativo",
            "aprobado": None,
            "titulo": "Neoplasia trofoblástica gestacional (NTG)",
            "subtitulo": "Espectro clínico e histopatológico, criterios diagnósticos FIGO postmolar, estadificación anatómica y puntaje pronóstico FIGO/OMS (<=6 frente a >=7), monoquimioterapia (metotrexato y actinomicina D), poliquimioterapia EMA-CO e inducción EP en ultra-alto riesgo, variantes raras PSTT/ETT y vigilancia con hCG",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo integral de neoplasia trofoblástica gestacional (NTG) R3: vigilancia postmolar de hCG y criterios FIGO, cálculo exacto del puntaje pronóstico FIGO/OMS (bajo riesgo <=6 vs alto riesgo >=7), elección de metotrexato o actinomicina D frente a EMA-CO con inducción suave EP, y manejo de tumores PSTT/ETT",
            "preguntaInicial": "A las cinco semanas de una evacuación uterina por mola hidatiforme completa, una paciente de 32 años registra tres valores semanales de gonadotropina coriónica humana (hCG) en ascenso consecutivo: 4,800, 6,100 y 7,900 mUI/mL, con útero aumentado que contiene una lesión miometrial vascularizada de 3.8 cm y dos nódulos pulmonares de 1.5 cm en radiografía de tórax. ¿Cumple criterios FIGO de NTG, qué puntaje pronóstico FIGO/OMS alcanza y por qué nunca debe biopsiarse una lesión vaginal asociada?",
            "resumen": {
                "intro": "La neoplasia trofoblástica gestacional (NTG) abarca las formas malignas de la enfermedad trofoblástica gestacional: mola invasora, coriocarcinoma, tumor trofoblástico del sitio placentario (PSTT) y tumor trofoblástico epitelioide (ETT). Su carácter extraordinariamente quimiosensible permite tasas de curación cercanas a 100 % en bajo riesgo y superiores a 85–90 % en alto riesgo. Para el residente R3, dominar los criterios diagnósticos FIGO, el puntaje OMS y la escalada segura hacia EMA-CO salva vidas jóvenes preservando fertilidad.",
                "secciones": [
                    {
                        "titulo": "Espectro clínico, diferenciación molar y criterios diagnósticos FIGO de NTG",
                        "rotulos": [
                            "Mola completa frente a parcial y evacuación",
                            "Criterios FIGO 2021 para diagnosticar NTG",
                            "Variantes histológicas malignas",
                            "Estudios de extensión y prohibición de biopsia",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b2-svg-ntg-figo-emaco",
                            "Resumen de criterios FIGO de NTG, corte del puntaje pronóstico OMS (<=6 frente a >=7), monoquimioterapia de bajo riesgo y esquema EMA-CO con inducción EP en alto riesgo.",
                        ),
                        "puntos": [
                            "La mola completa (46XX usualmente diploide androgenética, sin embrión, riesgo 15 a 20 % de NTG) y la parcial (69XXX/XXY triploide, riesgo 1 a 5 %) se evacúan por aspiración endouterina con oxitocina posaspiración e inmunoglobulina anti-D si Rh negativa. La vigilancia emplea hCG sérica cuantitativa semanal hasta negativizar y luego mensual (1 a 3 meses en parcial, 6 meses en completa según guía).",
                            "Según FIGO 2021, se diagnostica NTG postmolar sin necesidad de biopsia ante: 1) meseta de hCG (+/-10 %) en cuatro mediciones durante >=3 semanas (días 1, 7, 14 y 21); 2) aumento >=10 % en tres mediciones durante >=2 semanas (días 1, 7 y 14); 3) diagnóstico histológico de coriocarcinoma; o 4) hCG persistente tras exclusión comprobada de nuevo embarazo.",
                            "La mola invasora ocurre casi exclusivamente tras embarazo molar; el coriocarcinoma carece de vellosidades coriónicas y puede aparecer tras mola, aborto, ectópico o parto a término (incluso años después). El tumor trofoblástico del sitio placentario (PSTT) y el epitelioide (ETT) secretan poca hCG, crecen lentamente y son mucho menos sensibles a la quimioterapia convencional.",
                            "El estudio de extensión incluye ultrasonido Doppler pélvico y radiografía de tórax (añadiendo tomografía de tórax si hay lesiones o sospecha clínica). Ante metástasis pulmonares, hCG muy elevada o síntomas neurológicos se solicita resonancia cerebral y tomografía abdominopélvica. Está estrictamente prohibido biopsiar metástasis vaginales o pulmonares por riesgo de hemorragia fulminante incoercible.",
                        ],
                    },
                    {
                        "titulo": "Estadificación anatómica FIGO y puntaje pronóstico modificado de la OMS",
                        "rotulos": [
                            "Estadios anatómicos I a IV",
                            "Ocho variables del puntaje pronóstico",
                            "Corte <=6 frente a >=7 y ultra-alto riesgo",
                            "Exclusión de PSTT y ETT del puntaje",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico estructurado en NTG: correlación de la curva seriada de gonadotropina coriónica humana, antecedente obstétrico y estudios de imagen para asignar puntaje FIGO/OMS sin biopsias innecesarias.",
                        ),
                        "puntos": [
                            "La estadificación anatómica FIGO se compone de cuatro categorías: estadio I confinado estrictamente al útero; estadio II extendido fuera del útero pero limitado a estructuras genitales (anexos, vagina, ligamento ancho); estadio III con metástasis pulmonares (con o sin afección genital); estadio IV con todas las demás metástasis a distancia (cerebro, hígado, bazo, riñón o tubo digestivo).",
                            "El puntaje modificado OMS suma ocho factores (valores 0, 1, 2 o 4): edad (<40 = 0; >=40 = 1), embarazo previo (mola = 0; aborto = 1; término = 2), intervalo en meses (<4 = 0; 4–<7 = 1; 7–<13 = 2; >=13 = 4), hCG basal (<10³, 10³–<10⁴, 10⁴–<10⁵, >=10⁵), tamaño tumoral (<3, 3–<5, >=5 cm), sitio metastásico (pulmón = 0; bazo/riñón = 1; gastrointestinal = 2; hígado/cerebro = 4), número de metástasis y quimioterapia previa fallida.",
                            "La puntuación total define el grupo de riesgo: 0 a 6 puntos corresponde a NTG de bajo riesgo (estadios I–III); >=7 puntos o cualquier estadio IV siempre se clasifican como NTG de alto riesgo. Una subcategoría de ultra-alto riesgo (>=12–13 puntos, metástasis hepáticas o cerebrales extensas o carga masiva) conlleva alta mortalidad precoz si inicia dosis plenas.",
                            "Un aspecto esencial de nivel R3 es que el puntaje pronóstico FIGO/OMS no aplica a PSTT ni a ETT: en esas entidades raras derivadas del trofoblasto intermedio el principal predictor pronóstico es el intervalo desde el último embarazo (>=48 meses indica alto riesgo) y el estadio anatómico, nunca la cifra absoluta de hCG sérica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 42 años (1 pt) con antecedente de mola completa (0 pt), intervalo de 5 meses (1 pt), hCG de 28,000 mUI/mL (2 pt), masa uterina de 4 cm (1 pt) y un nódulo pulmonar de 1.2 cm (0 pt) sin quimio previa (0 pt), ¿qué estadio y riesgo FIGO/OMS tiene?",
                            "respuesta": "Estadio III con puntaje total de 5 (1+0+1+2+1+0+0+0), clasificado como NTG de bajo riesgo (<=6). Inicia monoquimioterapia (metotrexato o actinomicina D) con tasa de curación esperada superior al 95 %.",
                        },
                    },
                    {
                        "titulo": "Tratamiento de la NTG de bajo riesgo: monoquimioterapia y segundo legrado",
                        "rotulos": [
                            "Esquemas con metotrexato y rescate folinato",
                            "Actinomicina D en dosis quincenal",
                            "Cuándo considerar cambio por resistencia",
                            "Papel limitado de segundo legrado o histerectomía",
                        ],
                        "puntos": [
                            "En bajo riesgo (0 a 6 puntos), el estándar internacional es monoquimioterapia curativa. El metotrexato con rescate de ácido folínico (por ejemplo 50 mg IM los días 1, 3, 5 y 7 con ácido folínico los días 2, 4, 6 y 8, cada 14 días) o el esquema de cinco días ofrece alta eficacia y excelente tolerabilidad con escasa alopecia.",
                            "La actinomicina D (pulso de 1.25 mg/m² IV cada dos semanas, o pauta de cinco días) presenta mayor tasa de remisión primaria en ensayos comparativos (especialmente con puntajes 5 a 6 o hCG >100,000 mUI/mL), aunque con más náuseas y riesgo de extravasación vesicante. La elección considera perfil de toxicidad, función hepática y renal y experiencia local.",
                            "Se monitoriza hCG cuantitativa antes de cada ciclo. Si ocurre resistencia o toxicidad limitante (meseta o ascenso de hCG con puntaje aún bajo), se cambia a la otra monoquimioterapia (actinomicina D tras metotrexato); en cambio, si falla con hCG elevada o aparece enfermedad metastásica extensa, se escala directamente a EMA-CO. Tras normalizar hCG se administran 2 a 3 ciclos de consolidación.",
                            "El segundo legrado uterino puede considerarse con cautela únicamente en enfermedad intrauterina localizada sin metástasis y hCG baja (<5,000 mUI/mL) para intentar evitar quimioterapia (ensayo GOG-0242), asumiendo riesgo de perforación y síndrome de Asherman. La histerectomía reduce ciclos requeridos en mujeres mayores con paridad satisfecha y enfermedad estrictamente confinada al útero.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 26 años en monoquimioterapia con metotrexato por NTG de bajo riesgo (estadio I, puntaje 2) presenta meseta de hCG tras cuatro ciclos sin nuevas metástasis ni elevación masiva. ¿Cuál es el ajuste adecuado?",
                            "respuesta": "Cambiar a la segunda línea de monoquimioterapia (actinomicina D pulso quincenal o esquema de cinco días), pues con puntaje aún bajo y enfermedad confinada mantiene tasa muy alta de remisión sin exponerla prematuramente a la toxicidad de EMA-CO.",
                        },
                    },
                    {
                        "titulo": "NTG de alto riesgo, esquema EMA-CO, inducción EP e inmunoterapia",
                        "rotulos": [
                            "Composición y ciclo del esquema EMA-CO",
                            "Inducción EP de baja dosis en ultra-alto riesgo",
                            "Manejo de metástasis cerebrales y hepáticas",
                            "Enfermedad refractaria e inmunoterapia anti-PD-1",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Estrategia sistémica escalonada en NTG de alto riesgo y refractaria: poliquimioterapia EMA-CO, inducción protectora con etopósido-cisplatino e inmunoterapia en casos multirresistentes.",
                        ),
                        "puntos": [
                            "En puntaje >=7 o estadio IV, el estándar de primera línea es la poliquimioterapia EMA-CO (etopósido, metotrexato con rescate folínico y actinomicina D en semana 1, alternando con ciclofosfamida y vincristina en semana 2), logrando curación de 85 a 90 %. Tras normalizar hCG se consolidan al menos tres ciclos adicionales.",
                            "En pacientes de ultra-alto riesgo (>=12–13 puntos, enfermedad hepática/cerebral voluminosa o insuficiencia respiratoria por carga pulmonar masiva), iniciar EMA-CO pleno puede detonar hemorragia tumoral letal o lisis tumoral aguda. Por ello se inicia inducción suave de baja dosis con etopósido (100 mg/m²) y cisplatino (20 mg/m²) semanal por 1–3 ciclos antes de escalar.",
                            "En metástasis cerebrales se eleva la dosis de metotrexato a 1 g/m² dentro de EMA-CO para atravesar la barrera hematoencefálica (valorando metotrexato intratecal, radioterapia estereotáxica o neurocirugía urgente en hemorragia/hipertensión intracraneana). En hemorragia vaginal o uterina incoercible, la embolización arterial uterina selectiva salva vidas preservando fertilidad.",
                            "Ante recaída o resistencia a EMA-CO se recurre a esquemas con platino como EP-EMA (etopósido-cisplatino alternando con EMA) o TP/TE (paclitaxel-cisplatino alternando con paclitaxel-etopósido). En enfermedad refractaria múltiple, los tumores trofoblásticos expresan intensamente PD-L1 y muestran tasas notables de remisión con inmunoterapia (pembrolizumab o avelumab).",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa una paciente de 36 años post-parto a término (intervalo 14 meses), hCG 380,000 mUI/mL, múltiples metástasis hepáticas y pulmonares, disnea y puntaje FIGO/OMS de 15. ¿Por qué no debes comenzar EMA-CO en dosis plenas el día 1?",
                            "respuesta": "Por alto riesgo de muerte temprana secundaria a hemorragia catastrófica, lisis tumoral y falla multiorgánica ante carga tumoral masiva (ultra-alto riesgo). Debe iniciarse inducción suave con etopósido y cisplatino a bajas dosis por 1–3 semanas antes de pasar a EMA-CO.",
                        },
                    },
                    {
                        "titulo": "PSTT, ETT, hCG fantasma y embarazo ectópico o gemelar con mola",
                        "rotulos": [
                            "Tumor de sitio placentario y epitelioide",
                            "HCG fantasma (falsos positivos) y quiescente",
                            "Mola coexistente con feto vivo",
                            "Manejo de coriocarcinoma intraplacentario",
                        ],
                        "puntos": [
                            "El PSTT y el ETT representan menos de 1 a 2 % de las NTG, derivan de trofoblasto intermedio y expresan lactógeno placentario humano (PSTT) o p63 (ETT), generando cifras modestas de hCG. Por ser relativamente quimiorresistentes, el tratamiento primario es histerectomía total sin ooforectomía rutinaria si es estadio I e intervalo <48 meses; en alto riesgo o metastásico se añade quimioterapia tipo EP-EMA.",
                            "La hCG fantasma resulta de anticuerpos heterófilos que falsifican el inmunoensayo sérico provocando tratamientos tóxicos innecesarios. Se confirma cuando la hCG en orina es negativa, la curva sérica no responde linealmente a diluciones seriadas o cambia radicalmente al emplear un ensayo comercial diferente. La NTG quiescente (hCG hiperglucosilada baja estable sin lesión) se vigila sin quimioterapia.",
                            "El embarazo gemelar raro con mola completa y feto diploide coexistente presenta alto riesgo de hemorragia obstétrica, preeclampsia temprana, hipertiroidismo y NTG posterior. No requiere interrupción automática si la madre está estable y comprende riesgos, manteniendo estrecho monitoreo obstétrico en tercer nivel y curva posparto obligatoria de hCG.",
                            "Toda mola curada o NTG puede acompañarse inicialmente de hipertiroidismo paraneoplásico por analogía estructural entre hCG y tirotropina, quistes tecaluteínicos bilaterales (no resecar ni drenar salvo torsión o ruptura) y anemia grave por sangrado crónico. Controlar función tiroidea preoperatoria previene tormenta tiroidea aguda durante la evacuación uterina o la inducción anestésica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 31 años sin masa pélvica ni nódulos pulmonares mantiene hCG sérica estable entre 85 y 105 mUI/mL durante cuatro meses tras dos ciclos de metotrexato. ¿Qué evaluación analítica evita escalar innecesariamente a poliquimioterapia EMA-CO?",
                            "respuesta": "Solicitar hCG en orina (que resulta negativa en hCG fantasma porque los anticuerpos heterófilos no se filtran), diluciones seriadas séricas y repetición en otra plataforma de inmunoensayo para descartar falsos positivos analíticos antes de indicar quimioterapia adicional.",
                        },
                    },
                    {
                        "titulo": "Seguimiento, anticoncepción segura, fertilidad y toxicidades tardías",
                        "rotulos": [
                            "Anticoncepción obligatoria durante seguimiento",
                            "Riesgo de recurrencia y curvas mensuales",
                            "Fertilidad futura y riesgo de nueva mola",
                            "Segundas neoplasias tras etopósido",
                        ],
                        "puntos": [
                            "Durante todo el tratamiento y al menos 12 meses posteriores tras concluir quimioterapia por NTG (o seis meses post-evacuación de mola completa), la anticoncepción altamente efectiva resulta indispensable porque un nuevo embarazo ocultaría una recaída en la curva de hCG. Los anticonceptivos hormonales combinados son seguros tras normalizar hCG; evita dispositivo intrauterino mientras exista hCG alta o masa uterina.",
                            "Una vez que la hCG alcanza niveles normales (<5 mUI/mL), se realizan mediciones cuantitativas mensuales durante 12 meses (hasta 18 a 24 meses en alto riesgo o PSTT/ETT según EOTTD/ESGO 2025). La mayoría de las recaídas ocurre en el primer año y suelen detectarse únicamente mediante elevación asintomática de hCG sérica.",
                            "Tras concluir el periodo de seguimiento con hCG negativa sostenida, las mujeres que recibieron metotrexato, actinomicina D o EMA-CO conservan excelente fertilidad con tasas de anomalías fetales equivalentes a la población general. En todo embarazo futuro debe realizarse ultrasonido obstétrico temprano (semanas 6 a 8) para confirmar gestación normal y enviar placenta o medir hCG seis semanas posparto.",
                            "Aunque rara en monoquimioterapia, la exposición acumulada a etopósido dentro de EMA-CO incrementa ligeramente el riesgo de leucemia mieloide aguda secundaria o tumores sólidos tardíos, y puede adelantar la menopausia unos pocos años. Informar claramente sobre estos desenlaces y mantener vigilancia clínica preventiva anual completa la atención integral de la sobreviviente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estratificación de riesgo y esquema terapéutico inicial en NTG (FIGO/OMS)",
                    "columnas": ["Categoría", "Puntaje / estadio", "Tratamiento de primera línea", "Consolidación y pronóstico"],
                    "filas": [
                        ["Bajo riesgo", "Puntaje 0–6 (estadios I–III)", "Metotrexato + folinato o actinomicina D", "2–3 ciclos extra; curación >95–99 %"],
                        ["Alto riesgo", "Puntaje >=7 o estadio IV", "EMA-CO (MTX 1 g/m² si cerebro)", ">=3 ciclos extra; curación 85–90 %"],
                        ["Ultra-alto riesgo", "Puntaje >=12–13 / carga masiva", "Inducción suave EP x1–3, luego EMA-CO", "Reduce mortalidad temprana por hemorragia"],
                        ["PSTT / ETT", "Excluidos de puntaje OMS", "Histerectomía (+/- EP-EMA si >=48 m o III–IV)", "Riesgo definido por intervalo >=48 meses"],
                        ["Quimiorresistente", "Falla a EMA-CO / platino", "EP-EMA, TP/TE o anti-PD-1 (pembrolizumab/avelumab)", "Expresión intensa de PD-L1 en trofoblasto"],
                    ],
                },
                "banderas_rojas": [
                    "Biopsiar una metástasis vaginal violácea o pulmonar sospechosa de NTG, provocando hemorragia catastrófica potencialmente fatal.",
                    "Iniciar EMA-CO en dosis plenas desde el día uno en una paciente con puntaje >=12–13, metástasis hepáticas o disnea por carga tumoral masiva sin inducción EP.",
                    "Prescribir quimioterapia sin descartar primero hCG fantasma (falsos positivos por anticuerpos heterófilos) ante meseta inexplicable sin lesión anatómica.",
                    "Aplicar el puntaje pronóstico FIGO/OMS al tumor trofoblástico del sitio placentario (PSTT) o epitelioide (ETT) en lugar de evaluar el intervalo desde el embarazo.",
                    "Omitir anticoncepción segura durante los 12 meses de vigilancia post-NTG o colocar un dispositivo intrauterino mientras exista masa uterina o hCG elevada.",
                    "Resecar quirúrgicamente quistes tecaluteínicos bilaterales no complicados inducidos por hCG elevada, pues involucionan espontáneamente al bajar la hormona.",
                    "Suspender la quimioterapia en el instante en que la hCG se normaliza por primera vez omitiendo los 2 a 3 ciclos obligatorios de consolidación.",
                ],
                "perlas": [
                    "Los criterios FIGO diagnostican NTG sin biopsia cuando la hCG hace meseta (+/-10 % en cuatro tomas/3 sem) o sube >=10 % en tres tomas/2 sem.",
                    "En bajo riesgo (puntaje <=6), metotrexato o actinomicina D logran casi 100 % de curación; consolida siempre con 2 a 3 ciclos tras normalizar hCG.",
                    "El estadio IV de NTG se trata invariablemente como alto riesgo (EMA-CO), con independencia del puntaje numérico.",
                    "En ultra-alto riesgo (>=12–13 pts), 1–3 semanas de inducción con etopósido-cisplatino a baja dosis previenen mortalidad temprana por sangrado o lisis.",
                    "PSTT y ETT secretan poca hCG, son poco quimiosensibles y se definen por el intervalo >=48 meses desde el embarazo antecedente.",
                    "Confirma todo embarazo posterior a NTG con ultrasonido temprano y hCG seis semanas después del parto o aborto.",
                    "La función tiroidea debe revisarse antes de evacuar una mola grande o iniciar inducción por riesgo de tormenta tiroidea mediada por hCG elevada.",
                ],
            },
            "guion": {
                "entrada": "Cerramos Ginecología Oncológica R3 con neoplasia trofoblástica gestacional, la neoplasia ginecológica más curable cuando se estratifica bien. Integrarás criterios FIGO, puntaje OMS, monoquimioterapia, EMA-CO, inducción EP y las variantes PSTT y ETT.",
                "puentes": [
                    "Empecemos por las diferencias molares y los criterios FIGO que permiten diagnosticar NTG sin biopsia.",
                    "Revisemos la estadificación anatómica y el cálculo exacto del puntaje pronóstico modificado de la OMS.",
                    "Pasemos al tratamiento de bajo riesgo con metotrexato o actinomicina D y el papel muy limitado del segundo legrado.",
                    "Abordemos alto riesgo y ultra-alto riesgo: esquema EMA-CO, inducción protectora con etopósido-cisplatino y rescate con inmunoterapia.",
                    "Distingamos las variantes raras PSTT y ETT, así como la hCG fantasma y los quistes tecaluteínicos.",
                    "Cerremos con anticoncepción obligatoria, seguimiento seriado de hCG, fertilidad futura y vigilancia posparto.",
                ],
                "cierre": "Nunca biopsies una lesión vaginal sangrante de NTG, calcula siempre el puntaje OMS y protege a la paciente de ultra-alto riesgo con inducción EP antes de EMA-CO.",
            },
            "tarjetas": [
                card("¿Qué curvas seriadas de hCG definen NTG postmolar según los criterios diagnósticos FIGO 2021?", "Meseta (+/-10 %) en cuatro determinaciones durante >=3 semanas (días 1, 7, 14, 21) o ascenso >=10 % en tres mediciones durante >=2 semanas (días 1, 7, 14)."),
                card("¿Por qué está estrictamente prohibido tomar biopsia de una metástasis vaginal sospechosa de NTG?", "Son lesiones hipervascularizadas frágiles derivadas del trofoblasto invasor; biopsiarlas puede desencadenar hemorragia masiva mortal."),
                card("¿Qué puntaje pronóstico FIGO/OMS separa la NTG de bajo riesgo de la de alto riesgo?", "Bajo riesgo: 0 a 6 puntos (estadios I–III). Alto riesgo: >=7 puntos o cualquier estadio IV (metástasis hepáticas, cerebrales u otras extrapulmonares)."),
                card("¿Qué dos factores pronósticos principales sustituyen al puntaje FIGO/OMS en los tumores PSTT y ETT?", "El estadio anatómico y el intervalo desde el último embarazo antecedente (>=48 meses confiere alto riesgo), ya que producen poca hCG."),
                card("¿Qué dos agentes conforman la monoquimioterapia estándar en NTG de bajo riesgo y cuántos ciclos de consolidación se indican?", "Metotrexato con rescate de folinato o actinomicina D IV; se consolidan con 2 a 3 ciclos adicionales después de normalizar la hCG."),
                card("¿Qué fármacos integran el esquema poliquimioterápico EMA-CO de primera línea en NTG de alto riesgo?", "Semana 1: etopósido, metotrexato (con rescate folínico) y actinomicina D. Semana 2: ciclofosfamida y vincristina."),
                card("¿Qué conducta salva vidas al iniciar tratamiento en NTG de ultra-alto riesgo (puntaje >=12–13 o carga visceral masiva)?", "Administrar inducción suave de baja dosis con etopósido y cisplatino (EP) por 1–3 semanas antes de iniciar EMA-CO pleno para evitar hemorragia o lisis fatal."),
                card("¿Cómo se confirma la sospecha de hCG fantasma (falso positivo por anticuerpos heterófilos) evitando quimioterapia innecesaria?", "HCG en orina negativa pese a hCG sérica positiva, falta de linealidad en diluciones seriadas o discrepancia con un ensayo comercial distinto."),
                card("¿Qué conducta se indica ante quistes tecaluteínicos ováricos bilaterales de 8 cm en una paciente con mola o NTG sin dolor agudo?", "Manejo expectante; son secundarios a hiperestimulación por hCG elevada e involucionan espontáneamente al normalizar la hormona. Solo se operan si hay torsión o ruptura."),
                card("¿Cuál es la conducta en el embarazo siguiente de una paciente curada de NTG tras 12 meses de anticoncepción segura?", "Ultrasonido obstétrico temprano (6–8 semanas) para confirmar gestación intrauterina normal, estudio placentario si procede y hCG sérica seis semanas posparto."),
                card("¿Qué inmunoterapia muestra eficacia en NTG multirresistente tras fracaso de EMA-CO y esquemas basados en platino?", "Inhibidores de punto de control inmunitario (pembrolizumab o avelumab), dado que los tumores trofoblásticos expresan intensamente PD-L1."),
                card("¿Cuándo se prefiere realizar histerectomía sin quimioterapia o como adyuvancia en NTG?", "Principalmente en mujeres sin deseo reproductivo con enfermedad intrauterina localizada (reduce ciclos de quimioterapia) y como pilar terapéutico primario en PSTT y ETT estadio I."),
            ],
            "preguntas": [
                preg(
                    1,
                    "A las cuatro semanas de la aspiración por mola completa, una paciente de 28 años registra hCG de 2,100, 2,050, 2,150 y 2,090 mUI/mL en los días 1, 7, 14 y 21. El ultrasonido descarta nuevo embarazo y muestra lesión miometrial de 2 cm. ¿Cumple criterio FIGO de NTG?",
                    [
                        ("No, requiere esperar seis meses completos antes de tratar", False, "Esperar innecesariamente permite progresión y metástasis."),
                        ("Sí, cumple criterio de meseta (+/-10 %) en cuatro determinaciones durante tres semanas", True, "Exacto: meseta de cuatro tomas en >=21 días confirma NTG postmolar sin necesidad de biopsia."),
                        ("No, se necesita primero biopsia histeroscópica obligatoria", False, "La biopsia no es necesaria e implica riesgo hemorrágico y perforación."),
                        ("Solo si las metástasis pulmonares superan los 5 cm", False, "La mayoría de NTG postmolar estadio I carece de metástasis pulmonares."),
                    ],
                ),
                preg(
                    2,
                    "Calcula el riesgo FIGO/OMS para una paciente de 34 años (0 pt) tras parto a término hace 14 meses (intervalo: 4 pt; término: 2 pt), hCG sérica de 150,000 mUI/mL (4 pt), lesión uterina de 6 cm (2 pt) y dos nódulos hepáticos (4 pt + 1 pt por número). ¿Cuál es el esquema inicial?",
                    [
                        ("Metotrexato intramuscular en monoterapia", False, "El puntaje supera ampliamente 6 y es estadio IV (hígado); la monoterapia fracasa con altísimo riesgo vital."),
                        ("Actinomicina D pulso quincenal", False, "También resulta insuficiente para estadio IV / ultra-alto riesgo."),
                        ("Inducción suave de baja dosis con etopósido y cisplatino (EP) seguida de EMA-CO (puntaje 17, ultra-alto riesgo)", True, "Exacto: estadio IV y puntaje >=12–13 exigen inducción EP protectora para reducir mortalidad temprana antes de EMA-CO."),
                        ("Segundo legrado uterino por aspiración", False, "Contraindicado en enfermedad metastásica hepática y hCG masiva."),
                    ],
                ),
                preg(
                    3,
                    "Durante la exploración de una paciente con sospecha de NTG tras un aborto reciente observas un nódulo violáceo de 2 cm en la pared anterior de la vagina que sangra escasamente. ¿Qué acción está PROHIBIDA?",
                    [
                        ("Solicitar hCG sérica cuantitativa urgente y radiografía de tórax", False, "Son precisamente estudios diagnósticos básicos obligatorios."),
                        ("Realizar biopsia en sacabocados del nódulo vaginal", True, "Correcto: biopsiar una metástasis vaginal trofoblástica puede desencadenar hemorragia fulminante incoercible."),
                        ("Referir de inmediato a un centro oncológico especializado", False, "La referencia temprana mejora significativamente la supervivencia."),
                        ("Iniciar estudios de imagen cerebral y hepática si hay alto riesgo", False, "Es esencial para estadificar enfermedad metastásica."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente de 30 años con NTG de bajo riesgo (estadio I, puntaje 3) recibe metotrexato con rescate de folinato y logra su primera hCG normal (<5 mUI/mL) en el quinto ciclo. ¿Cuál es la conducta correcta?",
                    [
                        ("Suspender inmediatamente sin ciclos adicionales", False, "Suspender al primer valor normal eleva de forma importante la tasa de recaída."),
                        ("Administrar 2 a 3 ciclos de consolidación tras normalizar hCG y mantener anticoncepción por 12 meses", True, "Exacto: la consolidación erradica enfermedad residual microscópica y la anticoncepción protege la vigilancia."),
                        ("Escalar obligatoriamente a EMA-CO durante seis ciclos", False, "No existe resistencia ni alto riesgo; sería sobretratamiento severo."),
                        ("Indicar histerectomía total obligatoria", False, "Preserva fertilidad y ya respondió óptimamente a monoquimioterapia."),
                    ],
                ),
                preg(
                    5,
                    "Una mujer de 39 años consulta tres años después de un parto normal con sangrado irregular, hCG persistentemente baja (180 mUI/mL), masa uterina única y biopsia de tumor trofoblástico del sitio placentario (PSTT) confinado al útero. ¿Cuál es la intervención terapéutica primaria?",
                    [
                        ("Histerectomía total sin aplicar el puntaje FIGO/OMS", True, "Exacto: el PSTT es poco quimiosensible y se evalúa por estadio e intervalo (>=48 meses), no por puntaje OMS; en estadio I la histerectomía es el pilar."),
                        ("Monoquimioterapia exclusiva con metotrexato", False, "El PSTT responde pobremente a monoquimioterapia."),
                        ("Legrado uterino repetido cada mes", False, "No cura un PSTT invasor del miometrio."),
                        ("Omitir todo tratamiento porque la hCG es menor de 500 mUI/mL", False, "A diferencia del coriocarcinoma, el PSTT produce poca hCG incluso en enfermedad localmente extensa."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer sin masa en ecografía pélvica ni hallazgos pulmonares mantiene valores de hCG sérica entre 90 y 110 mUI/mL durante cinco meses sin responder a metotrexato. ¿Qué prueba sencilla debes solicitar antes de escalar a EMA-CO?",
                    [
                        ("Determinación de hCG en orina y repetición sérica con un inmunoensayo distinto o dilución seriada", True, "Correcto: descarta hCG fantasma por anticuerpos heterófilos, que no se filtran en orina y evitan poliquimioterapia tóxica innecesaria."),
                        ("Biopsia pulmonar guiada por tomografía", False, "No existen nódulos pulmonares y conlleva riesgo innecesario."),
                        ("Histerectomía de urgencia", False, "No debe operarse ni escalar quimioterapia sin confirmar enfermedad verdadera."),
                        ("Aumentar metotrexato a dosis de 1 g/m² intratecal", False, "Toxicidad grave e injustificada si se trata de un falso positivo analítico."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es el manejo indicado para una paciente con mola completa y quistes tecaluteínicos ováricos bilaterales de 9 cm asintomáticos antes y después de la evacuación uterina?",
                    [
                        ("Ooforectomía bilateral profiláctica durante el legrado", False, "Es un error irreversible en una mujer joven; los quistes son funcionales."),
                        ("Manejo expectante con vigilancia clínica; involucionan al descender la hCG", True, "Exacto: solo se interviene quirúrgicamente si ocurre torsión anexial, ruptura hemorrágica o infarto."),
                        ("Punción aspirativa ecoguiada de ambos ovarios en el consultorio", False, "Innecesaria y conlleva riesgo de sangrado o infección."),
                        ("Radioterapia ovárica bilateral", False, "Absolutamente contraindicada."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 27 años concluyó hace un año su seguimiento mensual con hCG negativa tras curación de NTG de bajo riesgo y ahora tiene retraso menstrual de dos semanas con prueba positiva. ¿Qué controles son esenciales en esta nueva gestación?",
                    [
                        ("Confirmar embarazo intrauterino normal con ultrasonido temprano (6–8 sem) y medir hCG seis semanas posparto", True, "Exacto: descarta nueva enfermedad molar y asegura que la hCG descienda a cero tras el embarazo actual."),
                        ("Interrumpir el embarazo porque todo embarazo pos-NTG se transforma en coriocarcinoma", False, "Falso: la mayoría de gestaciones posteriores son completamente normales."),
                        ("Reiniciar metotrexato profiláctico en el primer trimestre", False, "El metotrexato es teratogénico y carece de indicación profiláctica."),
                        ("Programar cesárea electiva a las 34 semanas", False, "El antecedente de NTG curada no cambia la vía ni la edad gestacional del parto."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "De mola completa persistente a estadificación FIGO/OMS y selección terapéutica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 32 años, cinco semanas post-aspiración por mola hidatiforme completa. Sus hCG semanales fueron 4,800, 6,100 y 7,900 mUI/mL en dos semanas. Niega relaciones sexuales y presenta escaso sangrado transvaginal. ¿Qué concluyes y qué estudios solicitas?",
                        "opciones": [
                            {
                                "t": "Diagnostica NTG postmolar por ascenso >=10 % en tres tomas; solicita ultrasonido Doppler pélvico y radiografía de tórax",
                                "ok": True,
                                "fb": "Correcto. Cumple criterio FIGO sin biopsia y los estudios iniciales definen estadio anatómico y puntaje pronóstico.",
                                "ir": "n2",
                            },
                            {
                                "t": "Programa biopsia endometrial y de cualquier lesión vaginal para confirmar coriocarcinoma antes de estadificar",
                                "ok": False,
                                "fb": "Peligroso e innecesario: nunca debe biopsiarse una metástasis vaginal por riesgo de hemorragia catastrófica.",
                                "ir": "n2",
                            },
                            {
                                "t": "Indica esperar cuatro semanas más para comprobar si la curva desciende sola",
                                "ok": False,
                                "fb": "Un ascenso sostenido de 4,800 a 7,900 mUI/mL exige diagnóstico y tratamiento inmediato.",
                                "ir": "n2",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El ultrasonido muestra lesión miometrial vascularizada de 3.8 cm (sin quistes complicados) y la radiografía de tórax detecta dos nódulos pulmonares de 1.5 cm. Resonancia cerebral y tomografía abdominopélvica negativas. Edad 32 (0), mola (0), intervalo <4 meses (0), hCG 7,900 (1), tamaño 3.8 cm (1), pulmón (0), 2 metástasis (1), sin quimio previa (0). ¿Qué categoría y esquema corresponden?",
                        "opciones": [
                            {
                                "t": "Estadio III, puntaje 3 (bajo riesgo <=6); monoquimioterapia con metotrexato + folinato o actinomicina D",
                                "ok": True,
                                "fb": "Acertado. Pese a tener nódulos pulmonares (estadio III), su puntaje es 3 (bajo riesgo), logrando >95 % de curación con monoquimioterapia.",
                                "ir": "n3",
                            },
                            {
                                "t": "Estadio IV, puntaje 12; inducción EP seguida de EMA-CO",
                                "ok": False,
                                "fb": "Incorrecto: los nódulos pulmonares definen estadio III (no IV) y el puntaje es apenas 3.",
                                "ir": "n3",
                            },
                            {
                                "t": "Histerectomía urgente por presencia de lesión de 3.8 cm",
                                "ok": False,
                                "fb": "No preserva fertilidad ni trata las metástasis pulmonares; la monoquimioterapia es el estándar curativo.",
                                "ir": "n3",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "La paciente responde excelentemente y normaliza hCG (<5 mUI/mL) en el cuarto ciclo de metotrexato. ¿Qué paso garantiza evitar recaída y asegurar un embarazo futuro seguro?",
                        "opciones": [
                            {
                                "t": "Completar 2–3 ciclos de consolidación, mantener anticoncepción segura con hCG mensual por 12 meses y en futuro embarazo realizar ecografía temprana y hCG a las 6 sem posparto",
                                "ok": True,
                                "fb": "Exacto. Sigue fielmente las guías FIGO 2021 y EOTTD/ESGO/GCIG/ISSTD 2025 protegiendo curación y fertilidad.",
                                "ir": "fin",
                            },
                            {
                                "t": "Suspender de inmediato al primer valor normal y autorizar embarazo el próximo mes",
                                "ok": False,
                                "fb": "Aumenta el riesgo de recaída y un embarazo inmediato impediría detectar una elevación tumoral de hCG.",
                                "ir": "fin",
                            },
                            {
                                "t": "Administrar etopósido profiláctico durante seis meses adicionales",
                                "ok": False,
                                "fb": "Innecesario y añade toxicidad y riesgo de neoplasias secundarias.",
                                "ir": "fin",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la secuencia clínica de NTG: criterios FIGO postmolares, cálculo exacto del puntaje OMS, monoquimioterapia con consolidación en bajo riesgo, respeto a la prohibición de biopsiar metástasis vaginales y vigilancia segura de fertilidad.",
                    },
                },
            },
            "guias": [
                {"nombre": "FIGO 2021 Gestational Trophoblastic Disease Update — Ngan (IJGO)", "anio": 2021, "url": "https://doi.org/10.1002/ijgo.13877"},
                {"nombre": "EOTTD–ESGO–GCIG–ISSTD Practical Guidelines for GTD (JCO 2025)", "anio": 2025, "url": "https://doi.org/10.1200/JCO-24-02326"},
                {"nombre": "EOTTD Practical Clinical Guidelines for GTD — Lok (Eur J Cancer)", "anio": 2020, "url": "https://doi.org/10.1016/j.ejca.2020.02.011"},
                {"nombre": "ACOG Practice Bulletin No. 53: Gestational Trophoblastic Disease", "anio": 2004, "url": "https://pubmed.ncbi.nlm.nih.gov/15196847/"},
            ],
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(2, build_lessons(), anio="R3")
