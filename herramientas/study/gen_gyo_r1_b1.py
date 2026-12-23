"""Generador de Ginecología y Obstetricia R1 Bloque 1: Anatomía, Embriología y Fisiología Reproductiva.
Produce apps/study/galeria/gyo-r1-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r1-b1-svg-anatomia-pelvis",
        "Anatomía quirúrgica de la pelvis y periné",
        "Niveles de DeLancey · Irrigación ilíaca interna · Uréter pélvico · Espacios avasculares · Periné",
        [
            (
                "PISO PÉLVICO",
                "Elevador del ano y niveles I–III de DeLancey",
                "Nivel I: ligamentos uterosacros y cardinales (ápice). Nivel II: fascia pubocervical y rectovaginal. Nivel III: cuerpo perineal y membrana perineal.",
            ),
            (
                "RIEGO VASCULAR",
                "Ilíaca interna, arteria uterina y ovárica",
                "Tronco anterior origina uterina, vesicales, vaginal y pudenda interna. Ovárica nace de la aorta (L2) y entra por el ligamento infundibulopélvico.",
            ),
            (
                "URÉTER PÉLVICO",
                "Tres sitios críticos de lesión quirúrgica",
                "Cruza sobre la bifurcación ilíaca bajo vasos ováricos, pasa posterior a la arteria uterina (agua bajo el puente) y roza el fórnix vaginal lateral.",
            ),
            (
                "ESPACIOS Y PERINÉ",
                "Corredores avasculares y triángulos perineales",
                "Retzius, paravesical, pararectal (Latzko y Okabayashi), vesicovaginal, rectovaginal y presacro. Cuerpo perineal ancla esfínter anal y bulbocavernoso.",
            ),
        ],
        nota="Identificar y lateralizar el uréter antes de pinzar vasos ováricos o uterinos previene la mayoría de las lesiones.",
    )
    write_clinical_svg(
        "gyo-r1-b1-svg-eje-hho",
        "Fisiología del eje hipotálamo-hipófisis-ovario",
        "Pulsos de GnRH · Modelo bicelular · Retroalimentación E2 · Pico de LH · Ciclo endometrial",
        [
            (
                "HIPOTÁLAMO",
                "Generador de pulsos de GnRH (neuronas KNDy)",
                "Pulsos rápidos (60–90 min) en fase folicular favorecen LH; pulsos lentos (cada 3–4 h) en fase lútea favorecen FSH. Kisspeptina modula el ritmo.",
            ),
            (
                "BICELULAR",
                "Teoría de dos células y dos gonadotropinas",
                "Teca (receptor LH): colesterol a androstenediona y testosterona (CYP17A1). Granulosa (receptor FSH): aromatasa CYP19A1 convierte a estradiol.",
            ),
            (
                "OVULACIÓN",
                "Cambio a retroalimentación positiva de E2",
                "Estradiol sostenido >=200 pg/mL por ~50 h dispara pico de LH. La ruptura folicular ocurre 34–36 h tras el inicio del pico (10–12 h tras el máximo).",
            ),
            (
                "ENDOMETRIO",
                "Fases proliferativa, secretora y parámetros FIGO",
                "Progesterona lútea decidualiza glándulas y abre ventana de implantación (días 20–24). Ciclo normal: 24–38 días, flujo <=8 días y <80 mL.",
            ),
        ],
        nota="La insuficiencia lútea o la anovulación alteran la exposición progestágena y favorecen hiperplasia endometrial.",
    )
    write_clinical_svg(
        "gyo-r1-b1-svg-embriologia-placenta",
        "Embriología genitourinaria y placentación",
        "SRY y AMH · Conductos de Müller y Wolff · ASRM 2021 · Invasión trofoblástica · Fisiología placentaria",
        [
            (
                "DIFERENCIACIÓN",
                "Gónada bipotencial, SRY, AMH y andrógenos",
                "Ausencia de SRY permite vía WNT4/RSPO1 y desarrollo ovárico. Sin AMH ni testosterona, persiste Müller y degenera el conducto mesonéfrico de Wolff.",
            ),
            (
                "MÜLLER Y ASRM",
                "Fusión paramesonéfrica y clasificación 2021",
                "Origina trompas, útero, cérvix y tercio superior vaginal; seno urogenital forma dos tercios inferiores. Malformaciones asocian anomalías renales (25–30 %).",
            ),
            (
                "IMPLANTACIÓN",
                "Trofoblasto, vellosidades y remodelación arterial",
                "Blastocisto implanta días 6–7. Trofoblasto extravelloso invade decidua y miometrio en dos oleadas y vuelve las arterias espirales vasos de baja resistencia.",
            ),
            (
                "PLACENTA",
                "Intercambio materno-fetal y función endocrina",
                "Difusión simple (O2, CO2), facilitada (glucosa GLUT-1), transporte activo (aminoácidos, hierro) y endocitosis (IgG). Sintetiza hCG, hPL, E3 y P4.",
            ),
        ],
        nota="La falla en la remodelación profunda de arterias espirales origina preeclampsia y restricción del crecimiento fetal.",
    )
    write_clinical_svg(
        "gyo-r1-b1-svg-fisiologia-embarazo",
        "Cambios fisiológicos maternos en el embarazo",
        "Hemodinámica · Hemodilución · Alcalosis respiratoria · Hiperfiltración renal · Resistencia a insulina",
        [
            (
                "CARDIOVASCULAR",
                "Gasto cardiaco elevado y síndrome supino",
                "Gasto cardiaco sube 30–50 % y frecuencia 10–20 lpm; resistencia vascular cae y baja la PA hasta semanas 20–24. Compresión aortocava reduce retorno venoso.",
            ),
            (
                "HEMATOLOGÍA",
                "Anemia fisiológica e hipercoagulabilidad",
                "Plasma sube 40–50 % frente a 20–30 % de masa eritrocitaria (Hb >=11 g/dL en 1T/3T y >=10.5 en 2T). Suben fibrinógeno y factores VII–X; baja proteína S.",
            ),
            (
                "PULMÓN Y RIÑÓN",
                "Alcalosis respiratoria y creatinina baja",
                "Progesterona eleva ventilación minuto 30–50 % (pCO2 28–32 mmHg, HCO3 18–21 mEq/L). TFG sube 40–50 %: creatinina normal 0.4–0.6 mg/dL (>0.8–1.0 anormal).",
            ),
            (
                "ENDOCRINO Y GI",
                "Resistencia insulínica y reflujo gastroesofágico",
                "Lactógeno placentario induce resistencia a insulina desde 2T. Están elevados TBG y fosfatasa alcalina placentaria; progesterona retrasa vaciamiento gástrico.",
            ),
        ],
        nota="Interpretar laboratorios gestacionales con rangos de no embarazada retrasa el diagnóstico de lesión renal o acidosis.",
    )
    write_clinical_svg(
        "gyo-r1-b1-svg-farmacologia-embarazo",
        "Farmacología en embarazo y lactancia",
        "Transferencia placentaria · Regla PLLR (FDA 2015) · Alertas AINE/tramadol · Uterotónicos y antihipertensivos",
        [
            (
                "PLACENTA Y PLLR",
                "Difusión transplacentaria y fin de letras A–X",
                "Cruzan fácil fármacos lipofílicos, no ionizados y <500–600 Da (insulina y heparinas no cruzan). PLLR 2015 sustituyó letras por narrativa clínica de riesgo.",
            ),
            (
                "ALERTAS FDA",
                "AINE desde semana 20 y tramadol en lactancia",
                "AINE: aviso FDA 2020 desde semana 20 (oligohidramnios) y contraindicados tras semana 30 (conducto arterioso). Tramadol: evitar en lactancia (FDA 2017).",
            ),
            (
                "HTA Y PROFILAXIS",
                "Labetalol, nifedipino LP y AAS 150 mg nocturno",
                "Primera línea HTA: labetalol; alternativa: nifedipino LP (evitar amlodipino como base, IECA y ARA-II). AAS 150 mg/noche semanas 12–36 en alto riesgo.",
            ),
            (
                "UTEROTÓNICOS",
                "Oxitocina segura y antibióticos de elección",
                "Tercer periodo: oxitocina 10 UI IM (o IV lenta). HPP: 20–40 UI en 1,000 mL de cristaloide IV, nunca en bolo rápido. Betalactámicos son base segura.",
            ),
        ],
        nota="Consultar LactMed y e-lactancia antes de suspender lactancia materna; la gran mayoría de fármacos habituales son compatibles.",
    )


def build_lessons() -> list[dict]:
    return [
        # =========================================================================
        # TEMA 1: Anatomía quirúrgica de la pelvis femenina y periné
        # =========================================================================
        {
            "esquema": 1,
            "slug": "gyo-r1-b1-anatomia-pelvis-perine",
            "numero": 1,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Anatomía quirúrgica de la pelvis femenina y periné",
            "subtitulo": "Piso pélvico y niveles de DeLancey, irrigación uterina y ovárica, recorrido ureteral, espacios retroperitoneales avasculares y anatomía quirúrgica del periné",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Elevador del ano y niveles I–III de DeLancey, ramas de la arteria ilíaca interna, tres cruces críticos del uréter pélvico, espacios avasculares y cuerpo perineal",
            "preguntaInicial": "Durante una histerectomía abdominal por miomatosis uterina de gran volumen, al intentar pinzar el pedículo del ligamento infundibulopélvico derecho y posteriormente los vasos uterinos, ¿qué trayecto exacto del uréter pélvico verificas, qué espacio retroperitoneal abres para trabajar con seguridad y cómo distingues una arteria uterina de una rama vesical?",
            "resumen": {
                "intro": "El dominio tridimensional de la pelvis femenina y el periné separa la cirugía segura de la yatrogenia prevenible. Como residente de primer año de Ginecología y Obstetricia, cada cesárea, reparación de desgarro perineal o histerectomía exige reconocer de memoria el soporte del piso pélvico, el árbol vascular de la arteria ilíaca interna, los tres cruces críticos del uréter y los planos avasculares retroperitoneales que permiten exponer sin sangrado.",
                "secciones": [
                    {
                        "titulo": "Piso pélvico, diafragma pélvico y niveles de DeLancey",
                        "rotulos": [
                            "Músculo elevador del ano",
                            "Fascia endopélvica y ligamentos",
                            "Niveles I y II de DeLancey",
                            "Nivel III y cuerpo perineal",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b1-svg-anatomia-pelvis",
                            "Síntesis anatómica quirúrgica del piso pélvico, irrigación uterina y ovárica, cruces críticos del uréter y espacios retroperitoneales avasculares.",
                        ),
                        "puntos": [
                            "El diafragma pélvico está formado por los músculos elevadores del ano —integrados por los haces puborrectal, pubococcígeo e iliococcígeo— junto con el músculo coccígeo posteriormente. Esta hamaca muscular dinámica recibe inervación somática principalmente de las raíces sacras S3 y S4 mediante el nervio del elevador del ano y ramas perineales del pudendo, manteniendo el tono basal que cierra el hiato urogenital.",
                            "Sobre el músculo yace la fascia endopélvica, condensación fibromuscular que envuelve vísceras y forma ligamentos funcionales. Anteriormente destaca la fascia pubocervical extendida entre la vejiga y la vagina; posteriormente se sitúa el tabique rectovaginal entre vagina y recto. Hacia las paredes laterales, estas fascias se fijan al arco tendinoso de la fascia pélvica, evitando el descenso lateral de las paredes vaginales.",
                            "La clasificación de DeLancey sistematiza el soporte vaginal en tres niveles complementarios esenciales para evaluar prolapso de órganos pélvicos. El nivel I proporciona suspensión apical mediante el complejo de ligamentos uterosacros y cardinales (parametrios de Mackenrodt), que anclan el cérvix y el tercio superior vaginal al sacro y la pared pélvica. El nivel II ofrece unión lateral tangencial de la vagina media a los arcos tendinosos.",
                            "El nivel III de DeLancey corresponde al tercio inferior de la vagina y la uretra distal, donde la fascia se fusiona sin interposición mesentérica con la membrana perineal, los músculos del cuerpo perineal y los haces pubococcígeos adyacentes. Su desinserción durante el parto vaginal provoca hiato amplio y rectocele distal, por lo que reconstruir el cuerpo perineal restaura tanto función esfinteriana como soporte anatómico.",
                        ],
                    },
                    {
                        "titulo": "Irrigación uterina, ovárica y ramas de la ilíaca interna",
                        "rotulos": [
                            "Arteria ilíaca interna anterior",
                            "Arteria uterina y sus ramas",
                            "Arteria ovárica y anastomosis",
                            "Plexos venosos y corona mortis",
                        ],
                        "puntos": [
                            "La arteria ilíaca interna (hipogástrica) nace a nivel del disco intervertebral L5-S1 y se divide en un tronco posterior parietal —glútea superior, iliolumbar y sacras laterales— y un tronco anterior visceral. Del tronco anterior surgen las arterias umbilical (permeable proximalmente como vesical superior), obturatriz, vesical inferior, uterina, vaginal, rectal media, pudenda interna y glútea inferior, con amplias variaciones anatómicas individuales.",
                            "La arteria uterina recorre el borde superior del ligamento cardinal desde la pared lateral hacia el istmo uterino, donde describe un arco ascendente tortuoso pegado al borde lateral del miometrio. En su porción cervical emite ramas descendentes cervicovaginales que irrigan el cérvix y el fórnix superior; hacia arriba se anastomosa con la rama tubárica y ovárica para formar arcadas subserosas que alimentan las arterias arcuatas y espirales.",
                            "Las arterias ováricas emergen directamente de la aorta abdominal justo por debajo de las arterias renales, alrededor de L2, y descienden de manera retroperitoneal cruzando por delante de los uréteres hacia la pelvis. Ingresan en el espesor del ligamento infundibulopélvico (suspensorio del ovario) para irrigar ovario y trompa, y continúan medialmente por el mesosálpinx hasta anastomosarse ampliamente con el territorio terminal uterino.",
                            "El drenaje venoso sigue trayectos paralelos formando plexos pampiniformes ováricos y plexos uterovaginales sin válvulas; la vena ovárica derecha drena en la cava inferior y la izquierda en la vena renal izquierda en ángulo recto. En el espacio retropúbico sobre el ligamento de Cooper debe buscarse la corona mortis, anastomosis vascular aberrante entre vasos obturatrices e ilíacos externos o epigástricos inferiores capaz de producir hemorragia severa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una histerectomía obstétrica por hemorragia masiva refractaria se decide realizar ligadura bilateral de la arteria ilíaca interna. ¿A qué distancia aproximada distal a su bifurcación se recomienda ligarla y qué ramas posteriores se buscan preservar?",
                            "respuesta": "Se liga aproximadamente a 3 a 5 centímetros distal a la bifurcación de la ilíaca común, ya en el tronco anterior después del origen de la rama posterior. Así se preservan las arterias glútea superior, iliolumbar y sacras laterales, evitando isquemia glútea mientras se reduce la presión de pulso arterial pélvico.",
                        },
                    },
                    {
                        "titulo": "Espacios retroperitoneales avasculares y abordaje quirúrgico",
                        "rotulos": [
                            "Espacio de Retzius y paravesical",
                            "Espacios pararectales Latzko y Okabayashi",
                            "Espacios vesicovaginal y rectovaginal",
                            "Espacio presacro y seguridad",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación del campo quirúrgico, exposición anatómica metódica y respeto a los planos retroperitoneales avasculares para minimizar sangrado y lesiones viscerales.",
                        ),
                        "puntos": [
                            "Los espacios retroperitoneales avasculares son compartimentos de tejido areolar laxo delimitados por láminas fasciales independientes que actúan como carreteras seguras para la disección. Anteriormente, el espacio prevesical o de Retzius se ubica entre la sínfisis púbica y la vejiga; lateralmente a ambos lados se encuentran los espacios paravesicales, separados medialmente por la arteria umbilical obliterada y lateralmente por la pared pélvica y el músculo obturador interno.",
                            "En el compartimento posterior, el espacio pararectal se abre lateral al recto y medial a la arteria ilíaca interna siguiendo el borde peritoneal sacro. El uréter y el nervio hipogástrico lo dividen en dos corredores clásicos: el espacio lateral de Latzko (entre la arteria ilíaca interna y el uréter) y el espacio medial de Okabayashi (entre el uréter y el recto), esenciales en cirugía radical y endometriosis profunda.",
                            "En la línea media, el espacio vesicovaginal separa la cara posterior de la vejiga y los pilares vesicales de la fascia pubocervical sobre la pared vaginal anterior; descenderlo adecuadamente durante la histerectomía aleja la vejiga y los uréteres terminales del colpotomo. Posteriormente, el espacio rectovaginal discurre caudal al fondo de saco de Douglas entre la pared vaginal posterior y la cara anterior rectal.",
                            "El espacio presacro o retrorrectal yace entre la fascia mesorrectal anteriormente y la fascia presacra que cubre el sacro y el cóccix posteriormente, teniendo el promontorio como límite superior y el plexo hipogástrico superior cruzando en su interior. Durante disecciones en este plano, como una colposacropexia, rasgar la fascia presacra lesiona el plexo venoso presacro adherido al periostio, provocando sangrado de difícil control.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una disección laparoscópica en la pared pélvica lateral necesitas localizar el origen de la arteria uterina antes de controlarla por un mioma intraligamentario. ¿Qué dos espacios avasculares abres y qué estructura transversal los separa?",
                            "respuesta": "Se abren los espacios paravesical (anteriormente, medial al músculo obturador interno y lateral a la umbilical obliterada) y pararectal lateral de Latzko (posteriormente, entre uréter e ilíaca interna). Entre ambos queda delimitado como puente el ligamento cardinal, cuyo techo contiene la arteria uterina originándose del tronco anterior hipogástrico.",
                        },
                    },
                    {
                        "titulo": "Recorrido anatómico del uréter pélvico y prevención de lesiones",
                        "rotulos": [
                            "Cruce del estrecho superior",
                            "Pared lateral y ligamento ancho",
                            "Agua bajo el puente uterino",
                            "Trígono vesical e identificación",
                        ],
                        "puntos": [
                            "El uréter abdominal desciende sobre la cara anterior del músculo psoas mayor y cruza hacia la pelvis menor aproximadamente a nivel de la bifurcación de la arteria ilíaca común (a la izquierda suele hacerlo ligeramente más proximal sobre la ilíaca común; a la derecha sobre la ilíaca externa inicial). En ese instante queda inmediatamente por debajo y medial al ligamento infundibulopélvico que contiene los vasos ováricos.",
                            "Una vez dentro de la pelvis, el uréter permanece estrictamente retroperitoneal y adherido a la hoja medial del peritoneo pélvico lateral —la llamada lámina medial del ligamento ancho— descendiendo por delante y medial respecto a la arteria ilíaca interna. Esta fijación peritoneal permite separarlo con seguridad abriendo el retroperitoneo y traccionando suavemente la hoja peritoneal medial lejos del sitio donde se colocará energía o pinzas.",
                            "El segundo punto clásico de vulnerabilidad ocurre a la altura del istmo uterino, aproximadamente 1.5 a 2 centímetros lateral al cérvix, donde la arteria uterina cruza perpendicularmente por delante y encima del uréter dentro del túnel ureteral del ligamento cardinal («agua bajo el puente»). En úteros agrandados por miomas, embarazos o cicatrices previas, el uréter se desplaza impredeciblemente y requiere visualización directa.",
                            "Tras cruzar bajo la arteria uterina, el uréter gira medialmente y anterior pasando junto al fórnix vaginal lateral en estrecha vecindad con la pared anterior de la vagina antes de perforar oblicuamente la musculatura del trígono vesical. Su irrigación pélvica entra por su cara lateral desde la arteria ilíaca interna, vesical superior y uterina; por ello, disecarlo en exceso o desnudar su adventicia genera necrosis isquémica tardía.",
                        ],
                    },
                    {
                        "titulo": "Anatomía linfática, inervación autónoma y somática pélvica",
                        "rotulos": [
                            "Nervios de la pared abdominal y plexo lumbar",
                            "Nervio pudendo y canal de Alcock",
                            "Inervación autónoma visceral",
                            "Drenaje linfático ginecológico",
                        ],
                        "puntos": [
                            "En incisiones transversas tipo Pfannenstiel, extender la aponeurosis demasiado lateral expone a lesión o atrapamiento por sutura a los nervios iliohipogástrico e ilioinguinal, originando dolor neuropático inguinal posoperatorio. Dentro de la pelvis, sobre el músculo psoas discurre el nervio genitofemoral (que guía la linfadenectomía externa), mientras en la fosa obturatriz atraviesa el nervio obturador cuya lesión produce debilidad para la aducción del muslo.",
                            "La inervación sensitiva y motora principal del periné y del esfínter anal externo procede del nervio pudendo (raíces S2, S3 y S4). Este nervio sale de la pelvis por el agujero ciático mayor, rodea la espina ciática —referencia palpable fundamental para el bloqueo pudendo obstétrico—, reingresa por el agujero ciático menor y recorre el conducto de Alcock en la pared lateral de la fosa isquioanal.",
                            "La regulación visceral urogenital y rectal combina fibras simpáticas del plexo hipogástrico superior (que cruza el promontorio y se divide en dos nervios hipogástricos bilaterales) con fibras parasimpáticas de los nervios esplácnicos pélvicos (S2-S4). Ambas confluyen en el plexo hipogástrico inferior (de Lee-Frankenhauser), situado en la profundidad del parametrio lateral al recto y útero; preservarlo evita vejiga neurógena y disfunción sexual posquirúrgica.",
                            "El drenaje linfático pélvico refleja el origen embriológico de cada órgano: los ovarios drenan directamente a los ganglios paraaórticos siguiendo los vasos ováricos; el fondo uterino combina vías hacia ganglios ilíacos externos y paraaórticos (con una vía accesoria por el ligamento redondo hacia los inguinales superficiales); el cérvix y vagina superior drenan hacia ganglios parametriales, obturatrices e ilíacos internos y externos; la vulva y vagina distal drenan a ganglios inguinofemorales.",
                        ],
                    },
                    {
                        "titulo": "Anatomía quirúrgica del periné, cuerpo perineal y esfínter anal",
                        "rotulos": [
                            "Triángulo urogenital y espacios perineales",
                            "Cuerpo perineal y convergencia muscular",
                            "Complejo del esfínter anal",
                            "Fosa isquioanal y glándula de Bartholin",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de aproximación anatómica por planos sin tensión en tejidos perineales y cutáneos para restaurar función muscular y evitar dehiscencia.",
                        ),
                        "puntos": [
                            "El periné tiene forma de rombo delimitado por la sínfisis púbica adelante, las tuberosidades isquiáticas a los lados y el cóccix atrás; una línea interisquiática lo divide en triángulo urogenital anterior y triángulo anal posterior. En el triángulo anterior, la membrana perineal separa el espacio perineal profundo (músculos compresor de la uretra y esfínter uretrovaginal) del espacio superficial (bulboesponjoso, isquiocavernoso y transverso superficial del periné).",
                            "En el centro anatómico se ubica el cuerpo perineal (centro tendinoso del periné), una cuña fibromuscular donde convergen el músculo bulboesponjoso, los transversos superficial y profundo del periné, las fibras mediales del puborrectal y el esfínter anal externo. Reconstruir de forma ordenada esta estructura durante una episiorrafia o reparación de desgarro obstétrico preserva el soporte del nivel III de DeLancey y previene dispareunia o prolapso posterior.",
                            "El complejo esfinteriano anal consta de dos cilindros concéntricos con propiedades distintas: el esfínter anal interno es la continuación engrosada del músculo liso circular rectal, pálido y responsable de la mayoría del tono en reposo; el esfínter anal externo es músculo estriado rojizo inervado por el nervio pudendo, encargado de la contracción voluntaria. Identificar por separado la rotura del interno exige inspección rectal sistemática tras el parto.",
                            "Lateralmente al conducto anal se extiende la fosa isquioanal, rellena de tejido adiposo ricamente vascularizado por ramas rectales inferiores; su escaso soporte fascial permite que los hematomas vulvovaginales infralevadores o las colecciones sépticas se expandan silenciosamente. En el vestíbulo posterolateral, a las 4 y 8 horas, se localizan las glándulas vestibulares mayores de Bartholin cuyos conductos desembocan en el introito vaginal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente primípara presenta tras parto instrumentado un desgarro perineal en el que observas integridad de la mucosa anal, lesión completa del esfínter anal externo y una banda fibrosa blanquecina retraída en profundidad. ¿A qué estructura corresponde y qué importancia tiene repararla?",
                            "respuesta": "Corresponde al esfínter anal interno (músculo liso circular pálido). Su afectación clasifica el desgarro como grado 3c; repararlo por separado con sutura absorbible fina monofilamento o trenzada de reabsorción lenta antes de suturar el externo es indispensable para reducir incontinencia fecal pasiva a largo plazo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Tres cruces críticos del uréter pélvico y referencia quirúrgica",
                    "columnas": ["Sitio de cruce", "Relación anatómica", "Procedimiento de riesgo", "Medida preventiva clave"],
                    "filas": [
                        ["Estrecho superior / ilíaca", "Posterior a vasos ováricos (ligamento infundibulopélvico)", "Salpingooforectomía / anexectomía", "Abrir retroperitoneo e identificar uréter medial antes de pinzar"],
                        ["Istmo / ligamento cardinal", "1.5–2 cm lateral al cérvix, bajo la arteria uterina", "Histerectomía, ligadura uterina, miomectomía", "Esqueletizar vasos uterinos, descender vejiga y mantener pinzas pegadas al cérvix"],
                        ["Fórnix vaginal lateral", "Anterior y lateral a la vagina rumbo al trígono", "Colpotomía, prolapso, reparación vaginal", "Despegar fascia vesicovaginal caudalmente y vigilar chorro ureteral si hay duda"],
                        ["Pared lateral pélvica", "Adherido a la hoja medial del ligamento ancho", "Endometriosis profunda, linfadenectomía", "Disección roma paralela preservando vaina adventicia y evitando energía térmica cercana"],
                    ],
                },
                "banderas_rojas": [
                    "Pinzar o aplicar energía térmica a ciegas en el ligamento infundibulopélvico o en sangrado lateral del ligamento ancho sin identificar antes el trayecto y peristaltismo del uréter.",
                    "Suturar de forma profunda y lateral en la fascia endopélvica durante una cesárea con desgarro del segmento hacia la arteria uterina sin rechazar previamente la vejiga hacia abajo.",
                    "Omitir el tacto rectal tras un parto con desgarro perineal aparentemente grado II, pasando por alto una lesión oculta del esfínter anal interno o externo.",
                    "Lesionar la fascia presacra sobre el sacro anterior durante una disección retrorrectal, desencadenando hemorragia masiva del plexo venoso presacro adherido al periostio.",
                    "Confiar en la ligadura de la arteria ilíaca interna sin diferenciar el tronco anterior del posterior, arriesgando necrosis glútea e ineficacia hemostática.",
                ],
                "perlas": [
                    "La regla «agua bajo el puente» recuerda que el uréter transita por debajo y detrás de la arteria uterina a unos dos centímetros del cérvix.",
                    "El uréter pélvico permanece adherido a la hoja peritoneal medial del ligamento ancho; abrir el retroperitoneo permite apartarlo sin desvascularizar su cara lateral.",
                    "En DeLancey, el nivel I sostiene el ápice (uterosacros y cardinales), el II la pared media lateral y el III el tercio distal vaginal y cuerpo perineal.",
                    "Los ovarios drenan linfa directamente a ganglios paraaórticos por el ligamento infundibulopélvico, mientras la vulva drena inicialmente a inguinofemorales.",
                    "La espina ciática es la referencia palpable clave para bloquear el nervio pudendo (S2-S4) justo antes de su ingreso al conducto de Alcock.",
                    "Distinguir el esfínter anal interno pálido del externo estriado rojizo resulta obligatorio para clasificar y reparar adecuadamente un desgarro grado 3c.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos Ginecología y Obstetricia R1 con los cimientos anatómicos que nos protegen en cada parto y cada quirófano. Vamos a recorrer el piso pélvico, los vasos ilíacos internos, los espacios avasculares, los cruces del uréter y el cuerpo perineal.",
                "puentes": [
                    "Empecemos con el sostén visceral: los músculos del elevador del ano y los tres niveles de soporte vaginal de DeLancey.",
                    "Revisemos ahora la irrigación uterina y ovárica desde la ilíaca interna y la aorta, junto con los sitios de sangrado oculto como la corona mortis.",
                    "Entremos al retroperitoneo para mapear los espacios avasculares que nos permiten operar viendo cada estructura sin hemorragia.",
                    "Sigamos el recorrido exacto del uréter pélvico y sus tres puntos de máximo peligro durante la cirugía ginecológica.",
                    "Conectemos el mapa nervioso y linfático: desde los nervios de la pared abdominal y el pudendo hasta los relevos ganglionares de cada órgano.",
                    "Cerremos en el periné identificando el cuerpo perineal y la diferencia entre ambos esfínteres anales antes de reparar cualquier desgarro.",
                ],
                "cierre": "La seguridad quirúrgica en ginecoobstetricia nace de ver lo que no quieres cortar: memoriza los niveles de DeLancey, abre espacios avasculares y localiza siempre el uréter antes de aplicar pinzas o energía.",
            },
            "tarjetas": [
                card("¿Qué estructuras musculares integran el diafragma pélvico femenino y qué raíces nerviosas lo inervan principalmente?", "Los músculos elevadores del ano (haces puborrectal, pubococcígeo e iliococcígeo) y el coccígeo posteriormente, inervados por ramas directas de S3–S4 (nervio del elevador) y ramas perineales del pudendo."),
                card("¿Cómo resume la clasificación de DeLancey los niveles I, II y III de soporte vaginal?", "Nivel I: suspensión apical por ligamentos uterosacros y cardinales; Nivel II: fijación lateral de vagina media a los arcos tendinosos; Nivel III: fusión del tercio distal con membrana perineal y cuerpo perineal."),
                card("¿De qué vaso principal se origina la arteria ovárica y por qué ligamento ingresa a la pelvis menor?", "Nace directamente de la aorta abdominal a nivel de L2 (justo bajo las renales) y entra a la pelvis dentro del ligamento infundibulopélvico o suspensorio del ovario, por delante del uréter."),
                card("¿Qué vena ovárica drena en la vena renal izquierda formando un ángulo recto y cuál entra directo a la cava inferior?", "La vena ovárica izquierda desemboca en ángulo recto en la vena renal izquierda; la vena ovárica derecha drena oblicuamente directo en la vena cava inferior."),
                card("¿Qué es la corona mortis y por qué representa peligro quirúrgico en el espacio de Retzius?", "Es una variante anatómica anastomótica entre los vasos obturatrices y los ilíacos externos o epigástricos inferiores sobre el ligamento de Cooper, capaz de causar hemorragia venosa o arterial intensa y difícil de contener."),
                card("¿Qué diferencia quirúrgica separa el espacio pararectal de Latzko del espacio pararectal de Okabayashi?", "El uréter y el nervio hipogástrico dividen el pararectal: Latzko queda lateral al uréter (entre uréter e ilíaca interna) y Okabayashi queda medial al uréter (entre uréter y pared rectal)."),
                card("¿Cuál es la relación exacta entre el uréter pélvico y la arteria uterina a nivel del istmo («agua bajo el puente»)?", "El uréter discurre posterior e inferior a la arteria uterina aproximadamente 1.5 a 2 cm lateral al cérvix dentro del túnel ureteral del ligamento cardinal."),
                card("¿Por qué cara penetra la irrigación arterial propia del uréter pélvico y qué error provoca necrosis isquémica tardía?", "Las ramas nutricias entran mayoritariamente por la cara lateral del uréter pélvico; esqueletizarlo en exceso o desnudar su adventicia con disección roma o energía térmica ocasiona estenosis o fístula tardía."),
                card("¿A qué nivel y qué distancia de la bifurcación ilíaca común se liga el tronco anterior de la arteria ilíaca interna en hemorragia obstétrica?", "Aproximadamente 3 a 5 cm distal a la bifurcación de la ilíaca común, ya distal al origen del tronco posterior, para preservar glútea superior, iliolumbar y sacras laterales."),
                card("¿Qué nervios de la pared abdominal lateral corren riesgo de atrapamiento cuando una incisión Pfannenstiel se extiende demasiado?", "Los nervios iliohipogástrico e ilioinguinal, provocando dolor neuropático o parestesias en región inguinal, suprapúbica o labio mayor ipsilateral."),
                card("¿Qué estructura ósea pélvica sirve como reparo palpable para realizar el bloqueo del nervio pudendo (S2–S4)?", "La espina ciática (isquiática), que el nervio pudendo rodea posteriormente justo antes de reingresar a la pelvis menor hacia el conducto de Alcock."),
                card("¿Qué diferencia macroscópica y funcional separa al esfínter anal interno del esfínter anal externo en un desgarro obstétrico?", "El interno es músculo liso circular pálido (responsable del tono basal en reposo); el externo es músculo estriado rojizo bajo control voluntario del pudendo. La lesión del interno define grado 3c."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Durante una salpingooforectomía por masa anexial fija en la pelvis derecha, ¿dónde esperas encontrar inmediatamente al uréter respecto al ligamento infundibulopélvico?",
                    [
                        ("Anterior y lateral a los vasos ováricos cruzando por encima de la fascia del psoas", False, "El uréter no pasa por delante de los vasos ováricos; esa posición invertiría el riesgo anatómico."),
                        ("Posterior y medial respecto al ligamento infundibulopélvico al cruzar la bifurcación ilíaca", True, "Exacto: en el estrecho superior el uréter discurre retroperitoneal por detrás y medial a los vasos ováricos, siendo el primer sitio clásico de lesión en anexectomía."),
                        ("Intraovárico en el espesor del mesovario junto a la fimbria tubárica", False, "El uréter es siempre retroperitoneal y nunca entra en el mesovario."),
                        ("Inmerso dentro del ligamento redondo cerca del anillo inguinal interno", False, "El ligamento redondo se ubica mucho más anterior y no guarda relación estrecha con el uréter en el estrecho superior."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente de 62 años acude con sensación de cuerpo extraño vaginal y prolapso marcado del ápice (cúpula vaginal) pos-histerectomía. Según DeLancey, ¿qué nivel de soporte falló principalmente?",
                    [
                        ("Nivel III (fusión distal con la membrana y cuerpo perineal)", False, "El fallo del nivel III origina rectocele bajo o hiato genital amplio, no eversión apical pura."),
                        ("Nivel II (unión lateral a los arcos tendinosos)", False, "El nivel II explica cistocele o rectocele lateral/paravaginal en la vagina media."),
                        ("Nivel I (complejo de ligamentos uterosacros y cardinales)", True, "Correcto: el nivel I suspende el cérvix y el tercio superior vaginal hacia el sacro y pared pélvica; su lesión genera prolapso uterino o de cúpula vaginal."),
                        ("Diafragma urogenital exclusivamente sin implicar fascia endopélvica", False, "El soporte apical depende primariamente de condensaciones fasciales y ligamentos uterosacros/cardinales."),
                    ],
                ),
                preg(
                    3,
                    "En una cirugía por endometriosis infiltrativa profunda de la pared pélvica, el cirujano desarrolla un corredor avascular delimitado medialmente por el recto y lateralmente por el uréter y el nervio hipogástrico. ¿Cómo se denomina ese espacio?",
                    [
                        ("Espacio prevesical de Retzius", False, "El espacio de Retzius es anterior, situado entre la sínfisis púbica y la cara anterior de la vejiga."),
                        ("Espacio pararectal lateral de Latzko", False, "Espera: revisa bien la relación. El corredor entre recto (medial) y uréter/hipogástrico (lateral) se denomina Okabayashi, no Latzko."),
                        ("Espacio vesicovaginal", False, "Ese espacio central se localiza anteriormente entre vejiga y vagina."),
                        ("Espacio pararectal medial de Okabayashi", True, "Correcto: Okabayashi queda entre el recto y el uréter/nervio hipogástrico; Latzko se sitúa lateral al uréter."),
                    ],
                ),
                preg(
                    4,
                    "Al realizar una histerectomía abdominal con hemorragia persistente del plexo retropúbico sobre la rama púbica superior (ligamento de Cooper), ¿qué variante vascular debes sospechar de inmediato?",
                    [
                        ("Corona mortis (anastomosis obturatriz–ilíaca externa o epigástrica inferior)", True, "Exacto: la corona mortis cruza verticalmente sobre el ligamento de Cooper y puede lesionarse al disecar el espacio de Retzius o colocar fijaciones retropúbicas."),
                        ("Arteria sacra media sobre el promontorio lumbar", False, "La sacra media transita en la cara anterior del sacro en el espacio presacro, lejos del pubis."),
                        ("Vena ovárica izquierda en su entrada renal", False, "Se encuentra en el abdomen superior izquierdo cerca de L2."),
                        ("Arteria rectal inferior dentro de la fosa isquioanal", False, "Pertenece al periné posterior por debajo del elevador del ano."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente sometida a linfadenectomía pélvica por neoplasia ginecológica evoluciona al día siguiente con incapacidad para aducir el muslo izquierdo y disestesia en la cara medial del muslo. ¿Qué nervio se lesionó?",
                    [
                        ("Nervio genitofemoral", False, "Su lesión produce parestesias en región femoral anterior/labio mayor sin debilidad motora de aductores."),
                        ("Nervio ilioinguinal", False, "Rama cutánea sensitiva de pared abdominal/ingle, sin función motora en el muslo."),
                        ("Nervio pudendo", False, "Inerva periné, clítoris y esfínter anal externo, no los aductores del muslo."),
                        ("Nervio obturador", True, "Correcto: cruza la fosa obturatriz debajo de los vasos ilíacos externos y suministra función motora a los aductores del muslo y sensibilidad a su cara medial."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es el drenaje linfático primario típico de una lesión tumoral localizada en el ovario derecho?",
                    [
                        ("Ganglios inguinales superficiales exclusivamente", False, "Es el relevo primario de vulva, periné y tercio inferior vaginal, no del ovario."),
                        ("Ganglios parametriales inferiores y pudendos internos", False, "Corresponden principalmente al drenaje del cérvix y vagina superior."),
                        ("Ganglios paraaórticos siguiendo el trayecto de los vasos ováricos", True, "Exacto: por el origen embriológico lumbar de las gónadas, los linfáticos ováricos ascienden junto al infundibulopélvico hacia los ganglios paraaórticos."),
                        ("Ganglios sacros laterales únicamente", False, "Constituyen una vía menor del recto y cuerpo uterino posterior."),
                    ],
                ),
                preg(
                    7,
                    "Tras un parto vaginal eutócico realizas exploración con tacto rectal y constatas mucosa rectal íntegra, desgarro total del esfínter anal externo y rotura del cilindro liso blanquecino interno. ¿Cómo clasificas el desgarro?",
                    [
                        ("Grado 2", False, "El grado 2 involucra músculos perineales pero respeta completamente el complejo del esfínter anal."),
                        ("Grado 3a", False, "Corresponde a lesión de menos del 50 % del espesor del esfínter anal externo únicamente."),
                        ("Grado 3c", True, "Correcto: la afección del esfínter anal interno —además del externo— clasifica el desgarro obstétrico como grado 3c."),
                        ("Grado 4", False, "El grado 4 requiere necesariamente rotura del epitelio/mucosa rectal o anal."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer con sangrado posparto incoercible recibe ligadura bilateral de arterias uterinas sin cese del sangrado, por lo que se plantea ligar la arteria ilíaca interna. ¿Por qué es crucial colocar la ligadura en el tronco anterior distal a la rama posterior?",
                    [
                        ("Para evitar ligar inadvertidamente la arteria renal izquierda", False, "La arteria renal nace mucho más alto en la aorta lumbar."),
                        ("Para reducir la presión de pulso visceral sin causar necrosis glútea ni isquemia lumbar", True, "Exacto: ligar distal al tronco posterior (a 3–5 cm de la bifurcación ilíaca) conserva glútea superior, iliolumbar y sacras laterales mientras amortigua el flujo uterino."),
                        ("Para bloquear también la circulación arterial ovárica contralateral", False, "La arteria ovárica nace directo de la aorta y no se ocluye al ligar la hipogástrica."),
                        ("Porque el tronco posterior carece de irrigación hacia los músculos glúteos", False, "Al contrario: la glútea superior nace precisamente del tronco posterior."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Histerectomía por mioma lateral y sangrado en ligamento ancho",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Asistes como R1 en una histerectomía abdominal por mioma cervical e intraligamentario derecho de 8 cm que distorsiona el borde uterino. Al liberar el peritoneo vesicouterino, se presenta sangrado venoso activo en el borde lateral derecho cercano al istmo. ¿Qué acción prioritaria ejecutas?",
                        "opciones": [
                            {"t": "Aplicar múltiples puntos ciegos profundos con sutura gruesa y electrocauterio monopolar alto dentro del ligamento ancho", "ok": False, "ir": "n1", "fb": "Error crítico: esa maniobra concentra el mayor riesgo de ligadura o quemadura térmica del uréter pélvico."},
                            {"t": "Controlar temporalmente con compresión directa suave, abrir el retroperitoneo y visualizar el trayecto completo del uréter adherido a la hoja medial antes de pinzar", "ok": True, "ir": "n2", "fb": "Criterio quirúrgico ejemplar: primero compresión y exposición retroperitoneal del uréter, después hemostasia selectiva bajo visión directa."},
                            {"t": "Cerrar la pared abdominal sin resolver la hemostasia para observar hemoglobina en recuperación", "ok": False, "ir": "n1", "fb": "Inaceptable ante sangrado activo venoso o arterial intraoperatorio."},
                        ],
                    },
                    "n2": {
                        "texto": "Al abrir el retroperitoneo e identificar el uréter derecho, necesitas esqueletizar y ligar la arteria uterina derecha desplazada por el mioma. ¿Dónde localizas el uréter en relación con ella?",
                        "opciones": [
                            {"t": "Pasando por encima y anterior a la arteria uterina en dirección al pubis", "ok": False, "ir": "n2", "fb": "Relación invertida: la arteria es el «puente» superior y el uréter es el «agua» inferior."},
                            {"t": "Pasando por debajo y posterior a la arteria uterina, aproximadamente a 1.5–2 cm del borde cervical lateral", "ok": True, "ir": "n3", "fb": "Exacto: visualizas el cruce, desciendes la vejiga medialmente y colocas las pinzas pegadas al miometrio lateralizando el uréter."},
                            {"t": "Ascendiendo dentro del ligamento redondo junto al ovario", "ok": False, "ir": "n2", "fb": "El ligamento redondo es anterior y no aloja al uréter."},
                        ],
                    },
                    "n3": {
                        "texto": "Logras hemostasia impecable manteniendo intacto el uréter, pero al revisar la fascia lateral notas que se realizó disección mínima y ahora vas a completar la colpotomía anterior. ¿Qué cuidado final evita lesión ureteral terminal y vesical?",
                        "opciones": [
                            {"t": "Rechazar caudalmente la vejiga por el plano vesicovaginal y verificar la dirección del uréter distal antes de pinzar ángulos vaginales, evitando energía térmica cercana", "ok": True, "ir": "fin", "fb": "Excelente técnica: proteges tanto la base vesical como la porción yuxtavesical del uréter y conservas su irrigación adventicial lateral."},
                            {"t": "Desnudar por completo la adventicia ureteral en 8 cm circunferenciales para asegurar que no quede tejido cercano", "ok": False, "ir": "n3", "fb": "Desvascularizar la cara lateral adventicial induce necrosis isquémica y fístula ureterovaginal días después."},
                            {"t": "Omitir el descenso vesical y cortar directamente sobre la línea del cuello sin palpar el catéter vesical", "ok": False, "ir": "n3", "fb": "Expone directamente a cistotomía incidental o atrapamiento del trígono vesical."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste la anatomía quirúrgica esencial de la pelvis femenina y el periné: niveles de DeLancey, espacios avasculares, cruces críticos del uréter y control vascular seguro.",
                    },
                },
            },
            "guias": [
                {"nombre": "DeLancey JOL — Anatomic aspects of vaginal eversion after hysterectomy (AJOG)", "anio": 1992, "url": "https://doi.org/10.1016/0002-9378(92)91562-O"},
                {"nombre": "Kostov S et al. — Avascular Spaces of the Female Pelvis: Clinical Applications in Obstetrics and Gynecology (JCM)", "anio": 2020, "url": "https://doi.org/10.3390/jcm9051460"},
                {"nombre": "ACOG/AUGS Practice Bulletin No. 214 — Pelvic Organ Prolapse (Obstet Gynecol)", "anio": 2019, "url": "https://doi.org/10.1097/AOG.0000000000003519"},
                {"nombre": "StatPearls — Ureteral Injury (NCBI Bookshelf)", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK507817/"},
                {"nombre": "FIGO — Recommendations on the Management of Postpartum Hemorrhage (IJGO)", "anio": 2022, "url": "https://doi.org/10.1002/ijgo.14116"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =========================================================================
        # TEMA 2: Fisiología del eje hipotálamo-hipófisis-ovario
        # =========================================================================
        {
            "esquema": 1,
            "slug": "gyo-r1-b1-fisiologia-eje-hho",
            "numero": 2,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Fisiología del eje hipotálamo-hipófisis-ovario",
            "subtitulo": "Pulsatilidad de GnRH, modelo bicelular-bigonadotrópico, foliculogénesis, ovulación, cuerpo lúteo, ciclo endometrial y clasificación OMS de anovulación",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Neuronas KNDy y pulsos de GnRH, cooperación teca-granulosa (CYP17A1 y CYP19A1), cambio a retroalimentación positiva, pico de LH, ventana de implantación y parámetros FIGO",
            "preguntaInicial": "Una paciente de 24 años consulta por ciclos menstruales cada 48 a 65 días, acné leve y deseo de embarazo; sus laboratorios muestran FSH normal, LH ligeramente elevada y prolactina y TSH normales. ¿Cómo explicas desde la pulsatilidad de GnRH y el modelo bicelular la anovulación resultante, y qué papel cumple la falta de progesterona sobre el endometrio?",
            "resumen": {
                "intro": "El ciclo menstrual normal representa la sinfonía neuroendocrina más precisa de la fisiología humana. Comprender cómo las neuronas hipotalámicas modulan la secreción pulsátil de GnRH, cómo cooperan las células de la teca y la granulosa para producir estradiol y cómo la progesterona transforma el endometrio permite interpretar sin memorización rígida la amenorrea, el sangrado uterino anormal, el síndrome de ovario poliquístico, la anticoncepción hormonal y el estudio inicial de infertilidad.",
                "secciones": [
                    {
                        "titulo": "Hipotálamo, neuronas KNDy y pulsatilidad de GnRH",
                        "rotulos": [
                            "Origen embriológico y sistema porta",
                            "Frecuencia pulsátil y secreción diferencial",
                            "Neuronas KNDy y kisspeptina",
                            "Secreción pulsátil frente a continua",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b1-svg-eje-hho",
                            "Esquema integrador del eje hipotálamo-hipófisis-ovario: pulsatilidad de GnRH, esteroidogénesis bicelular, pico de LH y fases endometriales.",
                        ),
                        "puntos": [
                            "Las neuronas secretoras de hormona liberadora de gonadotropinas (GnRH) se originan embrionariamente en la placoda olfatoria y migran hacia el núcleo arcuato del hipotálamo mediobasal; su falla migratoria explica el síndrome de Kallmann (anosmia e hipogonadismo hipogonadotrópico). La GnRH es un decapéptido de vida media muy breve (dos a cuatro minutos) que viaja exclusivamente por el sistema porta hipofisario hacia los gonadotropos de la adenohipófisis.",
                            "La frecuencia y amplitud de los pulsos de GnRH dictan qué gonadotropina predomina en sangre. Durante la fase folicular temprana y media, los pulsos rápidos cada 60 a 90 minutos promueven la transcripción selectiva de la subunidad beta de LH; en contraste, durante la fase lútea, la progesterona desacelera la frecuencia a un pulso cada tres a cuatro horas, favoreciendo la síntesis y liberación relativa de FSH para el siguiente reclutamiento.",
                            "Este marcapasos hipotalámico está controlado por las neuronas KNDy del núcleo arcuato, denominadas así porque coexpresan kisspeptina (potente estimulador directo de GnRH), neuroquinina B (impulsa el inicio del pulso) y dinorfina (péptido opioide que frena el pulso). Como las neuronas GnRH carecen de receptores alfa de estrógeno, las neuronas KNDy actúan como el verdadero puente sensible a la retroalimentación negativa y positiva de los esteroides ováricos.",
                            "El receptor hipofisario de GnRH requiere estimulación intermitente para conservar su expresión en membrana. Cuando se administra GnRH o un agonista sintético de forma continua y sostenida —superando el estímulo fisiológico inicial o «efecto flare»—, se produce desensibilización e internalización de receptores con supresión reversible de FSH, LH y esteroides ováricos, principio terapéutico central en endometriosis, miomatosis y pubertad precoz central.",
                        ],
                    },
                    {
                        "titulo": "Gonadotropinas hipofisarias y hormonas peptídicas ováricas",
                        "rotulos": [
                            "Estructura de subunidades alfa y beta",
                            "Inhibina B e inhibina A",
                            "Activina y folistatina locales",
                            "Hormona antimülleriana (AMH)",
                        ],
                        "puntos": [
                            "FSH y LH son glucoproteínas heterodiméricas que comparten una subunidad alfa idéntica a la de TSH y la gonadotropina coriónica humana (hCG), mientras que sus respectivas subunidades beta confieren especificidad biológica y afinidad por receptor. Debido a su similitud estructural con la subunidad alfa de TSH, concentraciones extremas de hCG (como en embarazo molar o gemelar) pueden provocar tirotoxicosis gestacional transitoria por reacción cruzada.",
                            "Las inhibinas son péptidos producidos en las células de la granulosa que ejercen retroalimentación negativa selectiva sobre la secreción hipofisaria de FSH. La inhibina B se secreta principalmente durante la fase folicular por folículos antrales pequeños y disminuye conforme cae la reserva ovárica; la inhibina A alcanza su pico en la fase lútea secretada por el cuerpo lúteo y frena FSH en paralelo con el estradiol y la progesterona.",
                            "De forma antagónica, las activinas estimulan localmente la síntesis de FSH y promueven la proliferación de la granulosa y la aromatización, mientras que la folistatina actúa como proteína fijadora que neutraliza la biodisponibilidad de la activina. Este fino equilibrio intrafolicular y endocrino permite seleccionar con precisión un único folículo dominante durante cada ciclo ovulatorio en condiciones fisiológicas.",
                            "La hormona antimülleriana (AMH) es producida por las células de la granulosa de los folículos preantrales y antrales pequeños (2 a 9 milímetros). A diferencia de FSH y estradiol del día tres, sus niveles séricos permanecen relativamente estables a lo largo del ciclo menstrual, reflejando con fiabilidad la reserva ovárica cuantitativa y prediciendo la respuesta a estimulación folicular controlada, aunque no mide directamente la calidad ovocitaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 39 años acude para evaluar reserva ovárica; trae una FSH de 18 UI/L con estradiol de 85 pg/mL en día tres, pero su AMH aún no llega. ¿Cómo interpretas el papel del estradiol y la inhibina B en esta valoración?",
                            "respuesta": "Una FSH elevada mayor de 10–15 UI/L ya sugiere reserva ovárica disminuida, incluso a pesar de que el estradiol alto (85 pg/mL) ejerce retroalimentación negativa que tiende a enmascarar y bajar artificialmente la FSH. Al agotarse los folículos antrales pequeños, caen tanto la inhibina B como la futura AMH, liberando a la hipófisis de freno.",
                        },
                    },
                    {
                        "titulo": "Esteroidogénesis ovárica y modelo de dos células-dos gonadotropinas",
                        "rotulos": [
                            "Vía enzimática en la célula de la teca",
                            "Aromatización en la célula de la granulosa",
                            "Cooperación paracrina bidireccional",
                            "Esteroides principales y circulación",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Integración de los ejes hipotálamo-hipófisis y esteroidogénesis adrenal/gonadal, clave para diferenciar hiperandrogenismo ovárico y suprarrenal.",
                        ),
                        "puntos": [
                            "La biosíntesis de estrógenos en el folículo ovárico requiere la cooperación estricta entre dos tipos celulares y dos gonadotropinas, descrita en el modelo clásico de Hillier. Las células de la teca interna expresan receptores de LH; bajo su estímulo, el colesterol transportado por la proteína StAR hacia la mitocondria se convierte en pregnenolona y luego, mediante la enzima exclusiva CYP17A1 (17-hidroxilasa y 17,20-liasa), en androstenediona y testosterona.",
                            "Las células de la granulosa carecen de CYP17A1, por lo que no pueden sintetizar andrógenos de novo a partir de colesterol y dependen de la difusión de andrógenos tecales a través de la membrana basal. En la granulosa, la FSH activa AMP cíclico e induce la enzima aromatasa (CYP19A1), que convierte la androstenediona en estrona y la testosterona en estradiol, el estrógeno biológicamente más potente en edad reproductiva.",
                            "Conforme el folículo dominante madura bajo la acción sostenida de FSH, las células de la granulosa adquieren receptores propios para LH e incrementan su secreción de inhibina. Esta inhibina actúa también de manera paracrina potenciando la síntesis tecal de andrógenos estimulada por LH, creando un circuito de amplificación local que dispara el pico preovulatorio de estradiol indispensable para inducir la ovulación.",
                            "En circulación periférica, la mayor parte del estradiol y la testosterona viaja unida a la globulina fijadora de hormonas sexuales (SHBG) y a la albúmina, quedando solo 1 a 2 % libre y biológicamente activo. Durante la menopausia predomina la estrona derivada de aromatización periférica adiposa de androstenediona suprarrenal, mientras que en el embarazo domina el estriol producido por la unidad fetoplacentaria.",
                        ],
                    },
                    {
                        "titulo": "Foliculogénesis, selección del folículo dominante y ovulación",
                        "rotulos": [
                            "Reclutamiento independiente de gonadotropinas",
                            "Selección y teoría del umbral de FSH",
                            "Retroalimentación positiva y pico de LH",
                            "Mecanismo de ruptura folicular",
                        ],
                        "puntos": [
                            "La mujer nace con aproximadamente uno a dos millones de ovocitos detenidos en profase I (estadio de diploteno) de la meiosis I, cifra que desciende a cerca de 300 a 400 mil al iniciar la menarca; más del 99 % se perderá por atresia. El crecimiento inicial desde folículo primordial hasta preantral y antral temprano dura varios meses y es independiente de gonadotropinas, regulado por factores intraováricos locales.",
                            "Solo la fase final de unos 14 días depende estrechamente de FSH. Durante la transición lúteo-folicular, la caída de estrógenos, progesterona e inhibina A eleva la FSH superando su umbral para rescatar una cohorte de folículos antrales. El folículo con mayor densidad de receptores de FSH, mejor vascularización y mayor actividad aromatasa sobrevive; conforme sube el estradiol y baja FSH, los folículos subordinados caen en atresia.",
                            "Durante la mayor parte del ciclo el estradiol ejerce retroalimentación negativa sobre el eje. Sin embargo, cuando el folículo preovulatorio sostiene concentraciones séricas de estradiol iguales o mayores a 200 pg/mL durante aproximadamente 50 horas continuas, el efecto se invierte a retroalimentación positiva en el hipotálamo anteroventral (área preóptica) y la hipófisis, disparando una liberación masiva de LH acompañada de un pico menor de FSH.",
                            "El pico de LH reanuda la meiosis I del ovocito hasta detenerla en metafase II (expulsando el primer cuerpo polar), luteiniza precozmente la granulosa para iniciar secreción de progesterona y activa enzimas proteolíticas —colagenasas, plasmina y prostaglandinas— que debilitan la pared folicular. La ruptura y liberación ovocitaria ocurren habitualmente entre 34 y 36 horas tras el inicio del pico de LH (10 a 12 horas después de su cenit).",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante un monitoreo folicular por infertilidad detectas un folículo de 20 mm y un pico urinario positivo de LH a las 08:00 horas del martes. ¿Cuándo esperas la ovulación y en qué ventana conviene programar relaciones o inseminación intrauterina?",
                            "respuesta": "El pico urinario de LH suele seguir en varias horas al inicio sérico; la ovulación ocurre aproximadamente 24 a 36 horas después del inicio del pico urinario (miércoles). Dado que el ovocito es viable ~12–24 horas y los espermatozoides 48–72 horas en moco fértil, la ventana óptima es ese mismo martes y el miércoles.",
                        },
                    },
                    {
                        "titulo": "Fase lútea, cuerpo lúteo y sincronización endometrial",
                        "rotulos": [
                            "Transformación y rescate del cuerpo lúteo",
                            "Fase proliferativa estrogénica",
                            "Fase secretora y ventana de implantación",
                            "Luteólisis y menstruación",
                        ],
                        "puntos": [
                            "Tras la ovulación, la granulosa y la teca del folículo colapsado se vascularizan profusamente por neovascularización dependiente de VEGF y forman el cuerpo lúteo, fuente principal de progesterona (además de estradiol e inhibina A). Su supervivencia depende de pulsos lentos de LH y se limita de forma intrínseca a unos 14 días, salvo que un embrión implantado secrete hCG para rescatarlo hasta la transición luteoplacentaria.",
                            "En el útero, el estradiol folicular induce la fase proliferativa sobre el estrato funcional endometrial: regeneración epitelial tras la descamación, mitosis glandular, crecimiento de arterias espirales y expresión de receptores tanto de estrógeno como de progesterona. El endometrio adopta en ultrasonido transvaginal un aspecto trilaminar característico antes de la ovulación, con grosor habitual superior a 7 a 8 milímetros.",
                            "La progesterona lútea detiene la mitosis estrogénica y transforma el endometrio en secretor: aparecen vacuolas subnucleares ricas en glucógeno, edema estromal y secreción glandular tortuosa acompañada de remodelación decidual de las arterias espirales. Alrededor de los días 20 a 24 del ciclo ideal (6 a 10 días posovulación) se abre la ventana de implantación, caracterizada por pinópodos apicales, integrinas y tolerancia inmunológica mediada por células NK uterinas.",
                            "Si no existe fecundación, la hCG no aparece, el cuerpo lúteo degenera en cuerpo albicans y se desploman abruptamente la progesterona y el estradiol. Esta deprivación hormonal libera metaloproteinasas matriciales, prostaglandina F2 alfa e infiltrado leucocitario que provocan vasoconstricción intensa de las arterias espirales, isquemia necrosis focal y descamación ordenada del estrato funcional preservando el estrato basal para la regeneración del próximo ciclo.",
                        ],
                    },
                    {
                        "titulo": "Parámetros FIGO del ciclo normal y alteraciones clínicas del eje",
                        "rotulos": [
                            "Criterios FIGO Sistema 1 (2018)",
                            "Clasificación OMS de anovulación",
                            "Eje tiroideo y prolactina",
                            "Riesgo endometrial de anovulación",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-tiroides-eje",
                            "Evaluación obligada de ejes paralelos —tiroideo (TRH-TSH) y lactótropo— ante cualquier alteración menstrual o sospecha de anovulación.",
                        ),
                        "puntos": [
                            "El Sistema 1 de la FIGO (revisión 2018) define objetivamente la menstruación normal en edad reproductiva: frecuencia o duración del ciclo entre 24 y 38 días; regularidad con variación ciclo a ciclo <=7 días entre los 26 y 41 años (y <=9 días entre 18–25 y 42–45 años); duración del sangrado <=8 días; y volumen subjetivamente normal (<80 mL). Cualquier desviación dirige al diagnóstico etiológico mediante PALM-COEIN.",
                            "La Organización Mundial de la Salud agrupa la disfunción ovulatoria en cuatro categorías prácticas según gonadotropinas, estrógenos y prolactina: Grupo 1 (hipogonadismo hipogonadotrópico, por ejemplo amenorrea hipotalámica funcional o síndrome de Kallmann); Grupo 2 (normogonadotrópica normoestrogénica, encabezada por el síndrome de ovario poliquístico); Grupo 3 (hipogonadismo hipergonadotrópico o insuficiencia ovárica prematura); y Grupo 4 (hiperprolactinemia).",
                            "Evaluar un trastorno del ciclo exige siempre explorar TSH y prolactina sérica. El hipotiroidismo primario eleva TRH hipotalámica, que no solo estimula TSH sino también a los lactotropos aumentando la prolactina; a su vez, la hiperprolactinemia activa el tono dopaminérgico e inhibe la pulsatilidad de GnRH mediante neuronas KNDy, generando desde insuficiencia lútea hasta oligomenorrea y amenorrea secundaria.",
                            "En estados de anovulación crónica normoestrogénica —típicos del síndrome de ovario poliquístico o la obesidad por aromatización periférica—, el endometrio queda expuesto a estrógenos sin oposición progestágena. La ausencia de diferenciación secretora y descamación ordenada favorece proliferación glandular sostenida, hiperplasia endometrial con o sin atipia y mayor riesgo acumulado de adenocarcinoma endometrial tipo I, por lo que inducir descamación periódica protege el útero.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una corredora de maratón de 22 años presenta amenorrea secundaria de 7 meses con prueba de embarazo negativa, IMC de 17.5 kg/m², FSH 2.1 UI/L, LH 1.4 UI/L, estradiol 18 pg/mL, prolactina y TSH normales. ¿A qué grupo OMS pertenece y cuál es su riesgo óseo?",
                            "respuesta": "Pertenece al Grupo 1 de la OMS (hipogonadismo hipogonadotrópico por amenorrea hipotalámica funcional ligada a déficit energético). El hipoestrogenismo sostenido acelera la resorción ósea y compromete el pico de masa ósea, elevando el riesgo de fracturas por estrés y osteoporosis temprana.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación práctica OMS de la disfunción ovulatoria",
                    "columnas": ["Grupo OMS", "Perfil hormonal basal", "Ejemplos clínicos", "Conducta / Riesgo clave"],
                    "filas": [
                        ["Grupo 1", "FSH/LH bajas o inapropiadamente normales, E2 bajo", "Amenorrea hipotalámica, Kallmann, Sheehan", "Corregir déficit energético; proteger densidad mineral ósea"],
                        ["Grupo 2", "FSH/LH y E2 normales (LH puede subir), anovulación", "Síndrome de ovario poliquístico (SOP)", "Protección endometrial con progestágeno; letrozol si busca embarazo"],
                        ["Grupo 3", "FSH/LH muy elevadas (>25–40 UI/L), E2 bajo", "Insuficiencia ovárica prematura, Turner", "Terapia hormonal sustitutiva hasta edad natural de menopausia"],
                        ["Grupo 4", "Prolactina elevada (frenando pulsos de GnRH)", "Prolactinoma, hipotiroidismo primario, fármacos", "Descartar fármacos/TSH y resonancia hipofisaria según cifras"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir una prueba de embarazo (subunidad beta de hCG) como primer paso diagnóstico obligatorio ante toda amenorrea secundaria en edad reproductiva.",
                    "Iniciar anticonceptivos combinados para «regularizar el sangrado» en una adolescente o mujer con amenorrea secundaria sin descartar previamente prolactinoma, enfermedad tiroidea o falla ovárica prematura.",
                    "Confiar en la FSH aislada del día tres para estimar reserva ovárica cuando el estradiol supera 60–80 pg/mL, ya que suprime falsamente la gonadotropina.",
                    "Dejar sin oposición progestágena durante meses a una paciente con anovulación crónica e IMC elevado, incrementando el riesgo de hiperplasia endometrial atípica o cáncer.",
                    "Atribuir automáticamente a «estrés» una amenorrea con cefalea persistente, alteraciones campimétricas o galactorrea bilateral sin solicitar prolactina e imagen hipofisaria.",
                ],
                "perlas": [
                    "Los pulsos rápidos de GnRH (60–90 min) favorecen LH y los lentos (cada 3–4 h) favorecen FSH; la administración continua desensibiliza el receptor.",
                    "La teca (LH + CYP17A1) fabrica andrógenos que la granulosa (FSH + aromatasa CYP19A1) convierte en estradiol.",
                    "El cambio de retroalimentación negativa a positiva exige estradiol >=200 pg/mL sostenido por unas 50 horas continuas.",
                    "La ovulación acontece 34–36 horas tras el inicio del pico de LH; la ventana de implantación se abre entre los días 20 y 24.",
                    "La AMH refleja la cohorte de folículos antrales pequeños y permanece estable durante todo el ciclo menstrual, a diferencia de FSH.",
                    "Según FIGO 2018, el ciclo normal dura entre 24 y 38 días, con sangrado <=8 días y volumen menor de 80 mL.",
                ],
            },
            "guion": {
                "entrada": "Hoy revisamos el eje hipotálamo-hipófisis-ovario, el reloj endocrino que gobierna cada ciclo menstrual. Entender la pulsatilidad de GnRH, el modelo bicelular y las fases endometriales convierte la endocrinología ginecológica en pura lógica clínica.",
                "puentes": [
                    "Comencemos en el hipotálamo con las neuronas KNDy y por qué la frecuencia de pulsos de GnRH define si predomina FSH o LH.",
                    "Veamos ahora las glucoproteínas hipofisarias y los péptidos ováricos: inhibina A y B, activina y la estabilidad clínica de la AMH.",
                    "Entremos al folículo para seguir el relevo entre teca y granulosa bajo la teoría de dos células y dos gonadotropinas.",
                    "Sigamos el reclutamiento folicular, el cambio de retroalimentación del estradiol y la cascada proteolítica que rompe el folículo.",
                    "Pasemos al cuerpo lúteo y al útero para conectar la progesterona con la ventana de implantación y el mecanismo exacto de la menstruación.",
                    "Cerremos aterrizando los números de FIGO 2018, los cuatro grupos OMS de anovulación y el papel de tiroides y prolactina.",
                ],
                "cierre": "Cuando entiendes el eje hipotálamo-hipófisis-ovario, dejas de memorizar perfiles hormonales aislados y empiezas a leer la fisiología completa detrás de cada amenorrea, sangrado o consulta por fertilidad.",
            },
            "tarjetas": [
                card("¿Qué expresan las neuronas KNDy del núcleo arcuato y qué papel desempeñan en el eje HHO?", "Coexpresan kisspeptina (estimula GnRH), neuroquinina B (inicia el pulso) y dinorfina (frena el pulso). Actúan como el generador de pulsos sensible a esteroides ováricos porque las neuronas GnRH carecen de receptor alfa de estrógeno."),
                card("¿Cómo modifica la frecuencia de los pulsos de GnRH la liberación preferencial de LH frente a FSH?", "Pulsos rápidos (cada 60–90 min, fase folicular) favorecen la síntesis y secreción de LH; pulsos lentos (cada 3–4 h, mediados por progesterona en fase lútea) favorecen la secreción de FSH."),
                card("¿Por qué la administración continua de un agonista de GnRH suprime el eje ovárico tras un estímulo inicial?", "Porque el receptor hipofisario de GnRH requiere pulsatilidad; la exposición continua provoca desensibilización e internalización del receptor, suprimiendo gonadotropinas y estradiol después del efecto «flare» inicial."),
                card("¿Qué subunidad comparten FSH, LH, TSH y hCG y qué consecuencia clínica tiene en el embarazo?", "Comparten la subunidad alfa; la subunidad beta da especificidad. Por esa similitud, cifras muy elevadas de hCG (embarazo molar o múltiple) pueden estimular el receptor tiroideo y causar hipertiroidismo gestacional transitorio."),
                card("¿Qué enzima exclusiva poseen las células de la teca y qué enzima clave induce la FSH en la granulosa?", "La teca posee CYP17A1 (sintetiza andrógenos bajo LH); la granulosa carece de CYP17A1 e induce aromatasa CYP19A1 (convierte andrógenos tecales en estradiol bajo FSH)."),
                card("¿Qué diferencia temporal y funcional distingue a la inhibina B de la inhibina A durante el ciclo menstrual?", "La inhibina B predomina en fase folicular (folículos antrales pequeños, marcador de reserva ovárica) y la inhibina A predomina en fase lútea (secretada por el cuerpo lúteo). Ambas frenan selectivamente a la FSH."),
                card("¿Por qué la hormona antimülleriana (AMH) resulta más estable que la FSH basal para evaluar reserva ovárica cuantitativa?", "Se secreta por la granulosa de folículos preantrales y antrales pequeños de forma independiente de gonadotropinas, variando mínimamente a lo largo del ciclo y sin alterarse por estradiol elevado."),
                card("¿Qué umbral de estradiol y duración aproximada desencadenan el cambio a retroalimentación positiva antes de ovular?", "Concentraciones séricas sostenidas de estradiol >=200 pg/mL durante aproximadamente 50 horas continuas, disparando el pico masivo de LH."),
                card("¿Cuántas horas transcurren entre el inicio del pico de LH, su cenit y la ruptura ovocitaria?", "La ovulación ocurre aproximadamente 34 a 36 horas después del inicio del pico sérico de LH y entre 10 y 12 horas después de alcanzar su concentración máxima."),
                card("¿Entre qué días de un ciclo ideal de 28 días se abre la ventana de implantación endometrial y qué hormona la prepara?", "Aproximadamente entre los días 20 y 24 (6 a 10 días posovulación), inducida por la progesterona secretada por el cuerpo lúteo que transforma glándulas, edema estromal y pinópodos."),
                card("¿Qué parámetros de frecuencia, regularidad, duración y volumen definen un ciclo normal según FIGO Sistema 1 (2018)?", "Frecuencia de 24 a 38 días, variación regular <=7 días (26–41 años) o <=9 días (18–25 y 42–45 años), duración de flujo <=8 días y volumen menor de 80 mL."),
                card("¿Por qué el hipotiroidismo primario no tratado puede provocar oligomenorrea y galactorrea?", "El aumento de TRH hipotalámica estimula tanto TSH como la liberación de prolactina; la hiperprolactinemia resultante inhibe la pulsatilidad de GnRH y suprime la ovulación."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente con síndrome de ovario poliquístico presenta pulsos muy frecuentes de GnRH durante todo el mes. ¿Qué alteración hipofisaria característica se espera como consecuencia directa?",
                    [
                        ("Elevación predominante de LH sobre FSH, favoreciendo mayor estímulo androgénico en la teca", True, "Exacto: los pulsos rápidos de GnRH promueven selectivamente la subunidad beta de LH sobre FSH, estimulando producción tecal de andrógenos."),
                        ("Supresión completa y definitiva de LH con aumento marcado de FSH", False, "Eso ocurriría con pulsos muy lentos o insuficiencia ovárica, no con pulsatilidad acelerada."),
                        ("Ausencia de respuesta de las células de la teca por desensibilización de CYP17A1", False, "Los pulsos frecuentes mantienen elevada la actividad androgénica tecal."),
                        ("Disminución extrema de la relación LH/FSH menor de 0.2", False, "El patrón típico en SOP suele invertir o elevar la relación LH/FSH, nunca desplomarla."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la razón bioquímica por la cual las células de la granulosa no pueden fabricar estradiol por sí solas a partir del colesterol?",
                    [
                        ("Carecen completamente de receptores de FSH en la membrana", False, "Las células de la granulosa sí expresan abundantemente receptores de FSH."),
                        ("No disponen de enzima aromatasa CYP19A1", False, "Al contrario: la aromatasa CYP19A1 reside en la granulosa y convierte andrógenos en estrógenos."),
                        ("Carecen de la enzima CYP17A1 necesaria para transformar progestágenos en andrógenos", True, "Correcto: por carecer de CYP17A1, dependen de los andrógenos difundidos desde la teca vecina para aromatizarlos a estradiol."),
                        ("No logran transportar AMP cíclico hacia el núcleo celular", False, "La señalización principal de FSH en granulosa utiliza precisamente AMP cíclico."),
                    ],
                ),
                preg(
                    3,
                    "Una mujer de 34 años con ciclos cada 28 días acude a control de fertilidad; su progesterona sérica en día 21 resulta en 14 ng/mL (valor compatible con fase lútea). ¿Qué proceso fisiológico endometrial predomina en ese día?",
                    [
                        ("Proliferación mitótica pura estimulada solo por estradiol", False, "Corresponde a la fase folicular previa a la ovulación."),
                        ("Descamación isquémica por caída aguda de prostaglandinas y metaloproteinasas", False, "Ocurre al final del ciclo tras la luteólisis, no con progesterona elevada."),
                        ("Hiperplasia glandular atípica por falta de oposición progestágena", False, "Hay abundante progesterona ovulatoria oponiéndose al estradiol."),
                        ("Fase secretora y apertura de la ventana de implantación con vacuolas glucogénicas y pinópodos", True, "Exacto: progesterona lútea en día 21 confirma ovulación previa y transforma el endometrio hacia máxima receptividad implantatoria."),
                    ],
                ),
                preg(
                    4,
                    "Al iniciar un agonista de GnRH de liberación sostenida en una paciente con endometriosis grave, ¿qué fenómeno endocrino se observa en las primeras dos semanas antes de lograrse la supresión?",
                    [
                        ("Un bloqueo inmediato en horas sin elevación previa de hormonas ováricas", False, "Esa respuesta inmediata sin pico ocurre con los antagonistas competitivos de GnRH, no con los agonistas."),
                        ("Un efecto de estimulación inicial («flare») con alza transitoria de FSH, LH y estradiol antes de la desensibilización hipofisaria", True, "Correcto: la estimulación sostenida dispara primero liberación almacenada de gonadotropinas y luego internaliza y desensibiliza receptores."),
                        ("Un aumento permanente de la pulsatilidad de kisspeptina sin freno", False, "La supresión se ejerce directamente sobre los receptores de la adenohipófisis."),
                        ("Elevación exclusiva de prolactina y hormona antimülleriana", False, "El agonista actúa sobre gonadotropos, no estimulando secreción láctea."),
                    ],
                ),
                preg(
                    5,
                    "Según los criterios FIGO Sistema 1 (2018) para mujeres entre 26 y 41 años, ¿cuál de los siguientes patrones menstruales se considera fisiológicamente normal?",
                    [
                        ("Ciclos cada 20 a 22 días con duración de 4 días", False, "Es sangrado frecuente por ser menor de 24 días."),
                        ("Ciclos cada 42 días con sangrado de 5 días", False, "Se clasifica como infrecuente al rebasar los 38 días."),
                        ("Ciclos regulares entre 27 y 32 días con duración de 5 días y volumen habitual <80 mL", True, "Exacto: frecuencia 24–38 días, variación de 5 días (<=7 días), duración <=8 días y volumen <80 mL cumplen todos los criterios normales."),
                        ("Ciclos de 28 días pero con variación entre 22 y 37 días y flujo de 10 días", False, "Rebasa tanto la variación máxima de 7 días como la duración máxima de 8 días."),
                    ],
                ),
                preg(
                    6,
                    "En una mujer de 29 años con amenorrea secundaria, galactorrea y prolactina de 120 ng/mL, ¿qué mecanismo principal explica la ausencia de ovulación?",
                    [
                        ("Estimulación directa de las células de la teca por prolactina elevando estradiol", False, "No es el mecanismo fisiopatológico central."),
                        ("Inhibición central de la pulsatilidad de GnRH mediada por tono dopaminérgico y neuronas KNDy", True, "Correcto: la hiperprolactinemia suprime la liberación pulsátil de GnRH, provocando hipogonadismo hipogonadotrópico funcional (Grupo 4 OMS)."),
                        ("Destrucción autoinmune acelerada de todos los folículos primordiales", False, "Corresponde al Grupo 3 (insuficiencia ovárica prematura), donde FSH y LH estarían muy elevadas."),
                        ("Falla enzimática congénita de aromatasa en el hígado", False, "No se explica por hiperprolactinemia adquirida."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es el papel primordial de la hormona antimülleriana (AMH) en la fisiología ovárica posnatal y en la práctica clínica?",
                    [
                        ("Inhibir el reclutamiento inicial desmedido de folículos primordiales y servir como marcador estable de reserva ovárica cuantitativa", True, "Exacto: producida por folículos preantrales y antrales pequeños, modera el reclutamiento y estima cuántos folículos responden a estimulación."),
                        ("Desencadenar la ruptura mecánica del folículo dominante en lugar de la LH", False, "La ruptura depende directamente del pico de LH."),
                        ("Inducir la decidualización del endometrio en fase lútea tardía", False, "Esa función corresponde a la progesterona."),
                        ("Predecir con 100 % de exactitud la euploidía cromosómica del ovocito", False, "La AMH refleja cantidad folicular, no calidad ni genética ovocitaria; la edad manda en aneuploidía."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente con anovulación crónica normoestrogénica presenta amenorrea de 6 meses y engrosamiento endometrial. ¿Qué cambio patológico endometrial busca prevenir el médico al indicar ciclos periódicos con progestágeno?",
                    [
                        ("Atrofia endometrial irreversible por falta de estrógenos", False, "Al contrario: existe exceso relativo de estrógeno sin oposición."),
                        ("Síndrome de Asherman por adherencias intrauterinas espontáneas", False, "Asherman deriva típicamente de trauma endometrial o infección."),
                        ("Endometritis granulomatosa tuberculosa", False, "Es una patología infecciosa ajena a la exposición estrogénica crónica."),
                        ("Hiperplasia endometrial con o sin atipia y progresión a adenocarcinoma por estímulo estrogénico sin oposición progestágena", True, "Correcto: la progesterona frena la mitosis endometrial, induce diferenciación secretora y permite descamación protectora periódica."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Amenorrea secundaria y estudio ordenado del eje HHO",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Llega a consulta una mujer de 26 años con 4 meses sin menstruación (previamente ciclos regulares de 29 días) y acné ocasional, sin galactorrea ni pérdida brusca de peso. ¿Cuál es el primer paso diagnóstico indispensable antes de solicitar perfil hormonal o dar progestágenos?",
                        "opciones": [
                            {"t": "Administrar medroxiprogesterona oral de inmediato para inducir sangrado por deprivación", "ok": False, "ir": "n1", "fb": "Nunca des fármacos para provocar sangrado sin descartar primero un embarazo."},
                            {"t": "Solicitar prueba de embarazo (subunidad beta de hCG) para descartar gestación", "ok": True, "ir": "n2", "fb": "Regla de oro en Ginecología: toda amenorrea secundaria en edad reproductiva es embarazo hasta demostrar lo contrario."},
                            {"t": "Solicitar resonancia magnética de silla turca de urgencia", "ok": False, "ir": "n1", "fb": "Prematuro e injustificado sin descartar embarazo ni medir primero prolactina y TSH."},
                        ],
                    },
                    "n2": {
                        "texto": "La prueba de embarazo es negativa. Se obtienen TSH de 11.8 mUI/L (T4 libre baja), prolactina de 48 ng/mL, FSH 5.2 UI/L y LH 4.8 UI/L. ¿Cuál es tu interpretación fisiopatológica más precisa?",
                        "opciones": [
                            {"t": "Insuficiencia ovárica prematura (Grupo 3 OMS)", "ok": False, "ir": "n2", "fb": "En falla ovárica prematura esperarías FSH muy elevada (>25–40 UI/L) y no explicaría la TSH de 11.8."},
                            {"t": "Hipotiroidismo primario con elevación secundaria de TRH que estimula prolactina y frena pulsos de GnRH", "ok": True, "ir": "n3", "fb": "Integración brillante: tratar el hipotiroidismo corrige la hiperprolactinemia secundaria y restaura la ovulación sin requerir dopaminérgicos ni resonancia inicial innecesaria."},
                            {"t": "Prolactinoma invasivo seguro; iniciar cirugía transesfenoidal", "ok": False, "ir": "n2", "fb": "Prolactina moderada (<100 ng/mL) explicable totalmente por hipotiroidismo primario evidente."},
                        ],
                    },
                    "n3": {
                        "texto": "Tres meses después de normalizar TSH y prolactina, la paciente reanuda ciclos espontáneos cada 30 días de 4 días de duración. Si más adelante desea comprobar si realmente ovula, ¿qué estudio sencillo confirma fase lútea ovulatoria?",
                        "opciones": [
                            {"t": "Estradiol sérico al primer día del sangrado", "ok": False, "ir": "n3", "fb": "En día uno el estradiol está basal y no demuestra ovulación previa."},
                            {"t": "FSH aislada a mitad del sangrado menstrual", "ok": False, "ir": "n3", "fb": "Evalúa reserva ovárica basal, no la existencia de cuerpo lúteo."},
                            {"t": "Progesterona sérica en fase lútea media (día 21 o siete días antes de la regla esperada)", "ok": True, "ir": "fin", "fb": "Exacto: un valor sérico >=3 ng/mL (ideal >10 ng/mL en ciclo típico) evidencia cuerpo lúteo funcional y ovulación previa."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Excelente integración del eje hipotálamo-hipófisis-ovario: descartaste embarazo primero, conectaste TRH-prolactina-GnRH y confirmaste ovulación en fase lútea media.",
                    },
                },
            },
            "guias": [
                {"nombre": "StatPearls — Physiology, Menstrual Cycle (NCBI Bookshelf)", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK500022/"},
                {"nombre": "StatPearls — Physiology, Ovulation (NCBI Bookshelf)", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK441996/"},
                {"nombre": "Hillier SG, Whitelaw PF, Smyth CD — Two-cell, two-gonadotrophin model revisited (Mol Cell Endocrinol)", "anio": 1994, "url": "https://doi.org/10.1016/0303-7207(94)90278-X"},
                {"nombre": "FIGO — Two systems for normal and abnormal uterine bleeding: System 1 and PALM-COEIN (IJGO)", "anio": 2018, "url": "https://doi.org/10.1002/ijgo.12666"},
                {"nombre": "ASRM Practice Committee — Testing and interpreting measures of ovarian reserve (Fertil Steril)", "anio": 2020, "url": "https://doi.org/10.1016/j.fertnstert.2020.09.134"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =========================================================================
        # TEMA 3: Embriología del aparato genitourinario femenino y placentación
        # =========================================================================
        {
            "esquema": 1,
            "slug": "gyo-r1-b1-embriologia-muller-placentacion",
            "numero": 3,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Embriología del aparato genitourinario femenino y placentación",
            "subtitulo": "Diferenciación sexual, conductos de Müller y Wolff, clasificación ASRM 2021, implantación, remodelación de arterias espirales y fisiología placentaria",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Vía ovárica sin SRY, fusión paramesonéfrica y asociación renal, implantación días 6–7, invasión trofoblástica en dos oleadas y transporte materno-fetal",
            "preguntaInicial": "Una adolescente de 16 años consulta por amenorrea primaria con mamas Tanner 4, vello púbico normal y dolor pélvico cíclico mensual; en el ultrasonido sospechas agenesia vaginal o tabique vaginal transverso. ¿Qué estructuras derivan del conducto de Müller frente al seno urogenital, qué órgano abdominal debes rastrear obligatoriamente y cómo se distingue embriológicamente de una insensibilidad completa a andrógenos?",
            "resumen": {
                "intro": "Entender el desarrollo embriológico del aparato genitourinario y la arquitectura de la placentación ofrece las llaves etiológicas de las dos grandes ramas de nuestra especialidad: las malformaciones reproductivas y los grandes síndromes obstétricos. Desde la diferenciación gonadal y la fusión de los conductos de Müller hasta las dos oleadas de invasión trofoblástica sobre las arterias espirales, cada defecto temprano deja huellas clínicas predecibles que el residente de primer año aprende a diagnosticar precozmente.",
                "secciones": [
                    {
                        "titulo": "Determinación y diferenciación sexual: gónadas y vías genitales",
                        "rotulos": [
                            "Cresta gonadal bipotencial",
                            "Papel de SRY, SOX9 y vía WNT4",
                            "Conductos de Wolff y Müller",
                            "Ausencia de AMH y andrógenos",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b1-svg-embriologia-placenta",
                            "Mapa integrador de diferenciación sexual, conductos de Müller y clasificación ASRM 2021, invasión trofoblástica y fisiología de la placenta.",
                        ),
                        "puntos": [
                            "Hasta la sexta semana de gestación el embrión es fenotípicamente indistinguible y posee crestas gonadales bipotenciales derivadas del mesodermo intermedio, junto con dos pares de conductos genitales internos: los conductos mesonéfricos de Wolff y los paramesonéfricos de Müller. Las células germinales primordiales migran desde la pared del saco vitelino hacia las crestas gonadales, donde inducen la maduración ovárica o testicular futura.",
                            "En el sexo cromosómico masculino (46,XY), el gen SRY en el brazo corto del cromosoma Y activa SOX9 y dirige la diferenciación testicular: las células de Sertoli producen hormona antimülleriana (AMH) que induce la regresión de los conductos de Müller, y las células de Leydig secretan testosterona para sostener a Wolff (epidídimo, deferente y vesículas seminales) y dihidrotestosterona para masculinizar genitales externos.",
                            "Lejos de ser un proceso puramente pasivo, la diferenciación ovárica en el embrión 46,XX depende de vías genéticas activas como WNT4, RSPO1 y FOXL2 que inhiben SOX9 y promueven la formación de cordones corticales y folículos primordiales. Para mantener la viabilidad ovocitaria fetal durante el segundo trimestre se requieren dos cromosomas X funcionales; de ahí la disgenesia gonadal acelerada en el síndrome de Turner (45,X).",
                            "Al no existir células de Sertoli ni de Leydig, la ausencia fisiológica de AMH permite la persistencia y diferenciación de los conductos de Müller, mientras la falta de testosterona provoca la involución de los conductos de Wolff (dejando únicamente remanentes vestigiales como los quistes del epoóforo o del conducto de Gartner en la pared vaginal anterolateral). Sin dihidrotestosterona, el tubérculo genital y pliegues originan clítoris, labios y vestíbulo.",
                        ],
                    },
                    {
                        "titulo": "Desarrollo de conductos de Müller, vagina y aparato urinario",
                        "rotulos": [
                            "Fusión lateral y reabsorción del tabique",
                            "Doble origen embriológico de la vagina",
                            "Desarrollo renal estrechamente ligado",
                            "Remanentes embrionarios en clínica",
                        ],
                        "puntos": [
                            "Entre la séptima y la duodécima semana, los conductos paramesonéfricos de Müller descienden lateralmente y luego giran en dirección medial para fusionarse en la línea media formando el canal uterovaginal. Los extremos craneales no fusionados originan ambas trompas de Falopio con sus fimbrias; los segmentos medios e inferiores fusionados dan lugar al fondo, cuerpo uterino, cérvix y extremo superior vaginal, seguido por la reabsorción del tabique medio hacia las semanas 18 a 20.",
                            "La vagina posee un origen embriológico dual fundamental para entender las malformaciones obstructivas: el tercio superior (o parte proximal) deriva de los conductos de Müller fusionados, mientras que los dos tercios inferiores provienen del seno urogenital (de origen endodérmico), que forma la lámina vaginal y se canaliza caudalmente. La falla de canalización entre ambos origina tabiques vaginales transversos, y en el extremo himeneal el himen imperforado.",
                            "Dado que los conductos de Müller dependen inductivamente de los conductos mesonéfricos de Wolff para su elongación caudal y estos a su vez emiten la yema ureteral que origina el riñón definitivo, el desarrollo ginecológico y urinario está íntimamente entrelazado. Por ello, entre 25 y 30 % de las mujeres con anomalías müllerianas presentan malformaciones renales ipsilaterales o bilaterales, principalmente agenesia renal unilateral, riñón ectópico pélvico o duplicación colectora.",
                            "El reconocimiento de remanentes embriológicos evita diagnósticos erróneos en consulta ginecológica: los quistes de Gartner localizados en la pared anterolateral vaginal derivan de restos de Wolff y suelen ser benignos y asintomáticos; en cambio, los quistes de la glándula de Bartholin derivan del seno urogenital y los quistes paraováricos o hidátides de Morgagni derivan habitualmente de restos mesonéfricos o paramesonéfricos en el mesosálpinx.",
                        ],
                    },
                    {
                        "titulo": "Anomalías müllerianas (ASRM 2021) y diagnósticos diferenciales",
                        "rotulos": [
                            "Clasificación ASRM 2021",
                            "Útero septado frente a bicorne",
                            "Síndrome de MRKH frente a Morris",
                            "Estudio obligatorio de imagen y riñones",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-genetica-farmacogenomica",
                            "Diferenciación genética (46,XX frente a 46,XY, SRY y receptor de andrógenos) y correlación clínica en anomalías müllerianas y diferencias del desarrollo sexual.",
                        ),
                        "puntos": [
                            "La clasificación de anomalías müllerianas de la ASRM 2021 (MAC2021) reorganizó las categorías descriptivas e incluyó anomalías cervicales, vaginales y complejas (como el síndrome OHVIRA: hemivagina obstruida con agenesia renal ipsilateral y útero didelfo). Las alteraciones surgen por tres mecanismos embriológicos: falla de desarrollo/agenesia (Mayer-Rokitansky-Küster-Hauser), falla de fusión lateral (útero didelfo o bicorne) o falla de reabsorción del tabique medio (útero septado, el más frecuente y más ligado a aborto recurrente).",
                            "Diferenciar entre útero septado y útero bicorne resulta crucial porque sus tratamientos son opuestos. En el útero septado el contorno fúndico externo es plano o ligeramente convexo (hendidura <1 cm) y se resuelve mediante resección histeroscópica ambulatoria del tabique; en el útero bicorne existe una hendidura fúndica externa profunda (>1 cm) que contraindica la resección histeroscópica agresiva por alto riesgo de perforación uterina.",
                            "La comparación entre el síndrome de Mayer-Rokitansky-Küster-Hauser (MRKH) y la insensibilidad completa a los andrógenos (síndrome de Morris) es un clásico de examen. En MRKH (46,XX) hay agenesia uterovaginal superior con ovarios normales, por lo que hay desarrollo mamario y vello púbico y axilar normal; en Morris (46,XY) los testículos fabrican AMH (sin útero ni trompas) y testosterona que aromatiza a estrógeno (mamas normales), pero el receptor androgénico defectuoso produce vello púbico/axilar escaso o ausente.",
                            "Ante cualquier sospecha de anomalía mülleriana o criptomenorrea (amenorrea primaria con dolor pélvico cíclico por hematocolpos), la resonancia magnética pélvica o el ultrasonido transvaginal tridimensional representan los estándares para definir con precisión el contorno externo uterino y la morfología cervical/vaginal. Además, siempre debe completarse un rastreo renal abdominal para detectar agenesia, ectopia pélvica o uropatía obstructiva asociada antes de planear cirugía reconstructiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una joven de 15 años acude con dolor pélvico cíclico progresivo, masa suprapúbica y ausencia de menarca con caracteres sexuales secundarios completos. Al explorar los genitales externos observas un introito abombado de coloración violácea. ¿Cuál es el diagnóstico y cuál sería tu estudio adicional obligado si en lugar de himen imperforado hallaras síndrome OHVIRA?",
                            "respuesta": "El cuadro clásico corresponde a himen imperforado con hematocolpos (se trata con himenotomía en cruz conservadora, evitando aspiraciones repetidas por riesgo de infección). Si se tratara de útero didelfo con hemivagina obstruida (OHVIRA), debes solicitar obligatoriamente ultrasonido o resonancia renal para documentar agenesia renal ipsilateral.",
                        },
                    },
                    {
                        "titulo": "Fecundación, implantación y diferenciación trofoblástica",
                        "rotulos": [
                            "Segmentación y blastocisto",
                            "Implantación y aposición días 6–7",
                            "Sincitiotrofoblasto y citotrofoblasto",
                            "Capas deciduales maternas",
                        ],
                        "puntos": [
                            "La fecundación ocurre habitualmente en la ampolla de la trompa de Falopio y desencadena divisiones mitóticas rápidas sin aumento del volumen total (segmentación), formando una mórula de 16 células hacia el día tres. Al ingresar líquido al interior se conforma el blastocisto, compuesto por el embrioblasto interno (dará origen al embrión) y una capa epitelial externa denominada trofoblasto, precursora exclusiva del componente fetal placentario.",
                            "Tras la eclosión desde la zona pelúcida, el blastocisto implanta en el endometrio secretor (habitualmente en pared posterior superior uterina) aproximadamente entre los días 6 y 7 posfecundación. La implantación avanza en tres etapas secuenciales: aposición débil inicial, adhesión estable mediada por integrinas, selectinas y mucinas endometriales, e invasión activa del estroma donde el trofoblasto libera proteasas para penetrar la decidua.",
                            "Al contactar el endometrio, el trofoblasto se diferencia en dos estirpes: el citotrofoblasto interno (células mononucleadas con gran actividad mitótica que reponen la capa externa) y el sincitiotrofoblasto externo (masa multinucleada sin límites celulares que erosiona glándulas y capilares maternos, forma lagunas hemáticas y comienza a secretar hCG para rescatar el cuerpo lúteo desde los días 8 a 10 posovulación).",
                            "Simultáneamente, la progesterona y el contacto embrionario inducen la reacción decidual en el estroma endometrial, dividiendo la decidua en tres regiones: decidua basalis (bajo el sitio de implantación, que origina el componente materno placentario), decidua capsularis (cubre al embrión protruyendo hacia la cavidad) y decidua parietalis (reviste el resto del útero). La ausencia patológica de decidua basalis permite invasión anormal del miometrio (espectro de acretismo placentario).",
                        ],
                    },
                    {
                        "titulo": "Vellosidades coriónicas y fisiología del intercambio placentario",
                        "rotulos": [
                            "Maduración de vellosidades coriónicas",
                            "Barrera hemocorial y flujo",
                            "Mecanismos de transporte placentario",
                            "Funciones endocrinas placentarias",
                        ],
                        "puntos": [
                            "Entre la segunda y la tercera semana, el trofoblasto desarrolla vellosidades coriónicas progresivas: las primarias tienen un núcleo de citotrofoblasto rodeado de sincitiotrofoblasto; las secundarias incorporan mesodermo extraembrionario; y las terciarias forman capilares fetales en su núcleo, estableciendo la circulación fetoplacentaria funcional alrededor del inicio de la cuarta semana. El corion frondoso junto a la decidua basalis conforman el disco placentario definitivo hacia el final del primer trimestre.",
                            "La placenta humana es hemocorial: la sangre materna inunda libremente el espacio intervelloso bañando directamente al sincitiotrofoblasto sin interposición de endotelio materno. Las dos arterias umbilicales transportan sangre poco oxigenada desde el feto hacia los capilares vellosos, mientras una única vena umbilical regresa sangre oxigenada y rica en nutrientes. A término, la superficie total de intercambio velloso supera los diez metros cuadrados.",
                            "El transporte transplacentario utiliza cuatro mecanismos clave: la difusión simple (gases O2 y CO2, agua, lípidos y muchos fármacos) gobernada por gradiente y área; la difusión facilitada (glucosa mediante transportadores GLUT-1 y lactato); el transporte activo consumidor de energía (aminoácidos, hierro, calcio y vitaminas hidrosolubles); y la endocitosis mediada por receptores (inmunoglobulina G materna mediante receptor FcRn, transfiriendo inmunidad pasiva en el tercer trimestre).",
                            "Como órgano endocrino gigante, la placenta sintetiza hCG (mantiene el cuerpo lúteo hasta la transición luteoplacentaria hacia semanas 8 a 10), lactógeno placentario humano o hPL (induce lipólisis materna y resistencia a la insulina para priorizar glucosa fetal), progesterona desde colesterol materno y estriol. Este último requiere una auténtica colaboración fetoplacentaria (DHEA-S de la suprarrenal fetal, 16-hidroxilación hepática fetal y aromatización placentaria).",
                        ],
                        "ejercicio": {
                            "pregunta": "A una mujer de 26 semanas con sospecha de diabetes gestacional se le explica por qué la insulina materna no cruza la placenta, mientras la glucosa sí pasa abundantemente. ¿Qué mecanismos de transporte explican esa diferencia y qué efecto genera en el feto?",
                            "respuesta": "La glucosa cruza por difusión facilitada mediante transportadores GLUT-1 siguiendo el gradiente materno-fetal; la insulina es una proteína grande (>5,800 Da) que no atraviesa la membrana placentaria. Por ello, la hiperglucemia materna provoca hiperglucemia fetal e hiperinsulinemia reactiva propia del feto, estimulando crecimiento somático excesivo (macrosomía).",
                        },
                    },
                    {
                        "titulo": "Remodelación de arterias espirales y grandes síndromes obstétricos",
                        "rotulos": [
                            "Dos oleadas de invasión trofoblástica",
                            "Vasos de baja resistencia",
                            "Falla placentaria y preeclampsia",
                            "Espectro de placenta accreta",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Consecuencias clínicas de una placentación defectuosa: preeclampsia, síndrome HELLP, insuficiencia uteroplacentaria y restricción del crecimiento fetal.",
                        ),
                        "puntos": [
                            "El éxito de una gestación depende de la remodelación fisiológica de las arterias espirales maternas por el trofoblasto extravelloso en dos oleadas históricas. Durante la primera oleada (semanas 8 a 12), el trofoblasto invade los segmentos deciduales formando tapones temporales que mantienen al embrión temprano en un ambiente de baja tensión de oxígeno protector contra estrés oxidativo; la segunda oleada (semanas 16 a 18–20) invade el tercio interno del miometrio.",
                            "En ambas fases, el trofoblasto reemplaza al endotelio materno y destruye la capa muscular lisa y elástica de la túnica media, sustituyéndola por material fibrinoide. Este proceso convierte arteriolas estrechas y sensibles a estímulos adrenérgicos en conductos embudiformes dilatados cinco a diez veces, de alta capacitancia y muy baja resistencia vascular, capaces de entregar un flujo uteroplacentario continuo cercano a 600 a 700 mL/min a término.",
                            "Cuando la segunda oleada es superficial o incompleta, las porciones miometriales de las arterias espirales conservan musculatura lisa reactiva y aterosis aguda. La hipoperfusión e isquemia-reperfusión placentaria liberan radicales libres y factores antiangiogénicos como sFlt-1 (que bloquea VEGF y PlGF), desencadenando disfunción endotelial sistémica materna característica de la preeclampsia temprana y restricción del crecimiento fetal.",
                            "En el extremo opuesto del espectro de invasión, cuando la decidua basalis se encuentra ausente o cicatricial —frecuentemente por cesáreas previas más placenta previa anterior—, las vellosidades coriónicas pierden el freno fisiológico de la capa fibrinoide de Nitabuch e invaden directamente el miometrio (accreta), su espesor completo (increta) o la serosa y órganos vecinos como la vejiga (percreta), multiplicando el riesgo de hemorragia obstétrica catastrófica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con dos cesáreas previas y placenta previa anterior en segundo trimestre muestra pérdida de la zona hipoecoica retroplacentaria y lagunas vasculares con flujo turbulento en el ultrasonido Doppler. ¿Qué alteración embriológica de la decidua explica este hallazgo?",
                            "respuesta": "Se trata de sospecha alta de espectro de acretismo placentario. La cicatriz uterina previa impide la formación normal de decidua basalis y de la capa fibrinoide de Nitabuch, permitiendo que las vellosidades coriónicas se adhieran o invadan directamente el miometrio en lugar de implantar solo sobre decidua.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Origen embriológico y correlación clínica esencial",
                    "columnas": ["Estructura embrionaria", "Derivados adultos", "Falla clásica / Remanente", "Estudio o clave clínica"],
                    "filas": [
                        ["Conductos de Müller (paramesonéfricos)", "Trompas, útero, cérvix, tercio superior vaginal", "MRKH, septado, bicorne, didelfo (OHVIRA)", "RM o USG 3D + rastreo renal (25–30 % asociado)"],
                        ["Seno urogenital (endodermo)", "Dos tercios inferiores de vagina, vestíbulo, uretra", "Tabique vaginal transverso, himen imperforado", "Criptomenorrea + hematocolpos en adolescencia"],
                        ["Conductos de Wolff (mesonéfricos)", "Involucionan en mujer (epidídimo/deferente en varón)", "Quistes de Gartner (pared vaginal anterolateral)", "Generalmente benignos y asintomáticos"],
                        ["Trofoblasto extravelloso (2 oleadas)", "Remodelación arterial espiral decidual y miometrial", "Preeclampsia temprana / RCIU (falla) o accreta (exceso)", "Doppler de arterias uterinas y PlGF en riesgo"],
                    ],
                },
                "banderas_rojas": [
                    "Diagnosticar una anomalía mülleriana sin realizar estudio de imagen renal (ultrasonido o resonancia), omitiendo agenesia renal unilateral o riñón pélvico en 25–30 % de los casos.",
                    "Intentar resecar por histeroscopía una cavidad doble sin haber confirmado antes en resonancia o ultrasonido 3D que el contorno fúndico externo es plano (útero septado y no bicorne).",
                    "Realizar punciones aspirativas repetidas sobre un hematocolpos por himen imperforado en vez de efectuar himenotomía definitiva, favoreciendo pionefros y sepsis pélvica.",
                    "Confundir síndrome de MRKH (46,XX con vello púbico normal) con síndrome de insensibilidad completa a andrógenos (46,XY con vello escaso y gónadas intraabdominales que requieren vigilancia).",
                    "Subestimar una placenta previa anterior implantada sobre cicatriz de cesárea previa sin descartar espectro de acretismo placentario antes del parto.",
                ],
                "perlas": [
                    "Sin SRY y con vías activas WNT4/RSPO1 se desarrolla el ovario; sin AMH persiste Müller y sin testosterona involuciona Wolff.",
                    "La vagina tiene origen dual: tercio superior mülleriano y dos tercios inferiores del seno urogenital.",
                    "El útero septado es la anomalía mülleriana más frecuente y más asociada a aborto; su fondo externo es plano (<1 cm de hendidura).",
                    "Los quistes de Gartner en la pared anterolateral de la vagina son remanentes benignos del conducto mesonéfrico de Wolff.",
                    "La placenta humana es hemocorial: sangre materna baña directamente el sincitiotrofoblasto sin endotelio materno interpuesto.",
                    "La segunda oleada trofoblástica (semanas 16–20) convierte las arterias espirales miometriales en vasos anchos de baja resistencia; su falla origina preeclampsia.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema unimos el origen del aparato genitourinario con la arquitectura de la placenta. Verás cómo unas cuantas vías embriológicas explican desde malformaciones de Müller hasta la preeclampsia y el acretismo placentario.",
                "puentes": [
                    "Empecemos en la sexta semana: qué genes definen ovario frente a testículo y cómo AMH y andrógenos moldean Müller y Wolff.",
                    "Revisemos la fusión paramesonéfrica, el doble origen de la vagina y por qué toda malformación uterina obliga a revisar los riñones.",
                    "Comparemos en la clínica las categorías ASRM 2021, el útero septado frente al bicorne y el clásico diferencial entre MRKH y Morris.",
                    "Pasemos al día seis posfecundación para seguir la implantación del blastocisto, el sincitiotrofoblasto y la decidualización materna.",
                    "Recorramos las vellosidades coriónicas, los cuatro mecanismos de transporte y la maquinaria hormonal de la unidad fetoplacentaria.",
                    "Cerremos con las dos oleadas de invasión trofoblástica sobre las arterias espirales y cómo su falla o exceso causan preeclampsia o acretismo.",
                ],
                "cierre": "Cuando comprendes embriología y placentación, ves con claridad el porqué de las anomalías uterinas y la raíz anatómica de los grandes síndromes obstétricos.",
            },
            "tarjetas": [
                card("¿Qué vías moleculares impulsan activamente la diferenciación ovárica en el embrión 46,XX ante la ausencia de SRY?", "Las vías WNT4, RSPO1 y FOXL2, que suprimen SOX9 y promueven la formación de cordones corticales y folículos primordiales."),
                card("¿Por qué el feto femenino 46,XX conserva los conductos de Müller y pierde los conductos de Wolff?", "Porque carece de células de Sertoli (sin AMH, por lo que Müller no regresa) y de células de Leydig (sin testosterona, por lo que Wolff involuciona)."),
                card("¿De qué dos estructuras embriológicas distintas deriva la vagina femenina?", "El tercio superior (proximal) proviene de la fusión caudal de los conductos paramesonéfricos de Müller; los dos tercios inferiores derivan del seno urogenital (endodermo)."),
                card("¿Cuál es la prevalencia aproximada de malformaciones renales en pacientes con anomalías müllerianas y cuál es la más común?", "Entre 25 y 30 % de los casos, siendo la agenesia renal unilateral la asociación más frecuente por la estrecha interdependencia con el conducto de Wolff y la yema ureteral."),
                card("¿Qué hallazgo anatómico en resonancia o ultrasonido 3D separa al útero septado del útero bicorne (ASRM 2021)?", "El contorno fúndico externo: en el útero septado es plano o con hendidura <1 cm (apta para resección histeroscópica); en el bicorne existe hendidura externa >1 cm."),
                card("¿Qué dato de la exploración física permite sospechar síndrome de Morris (46,XY) frente a MRKH (46,XX) ante amenorrea primaria sin útero?", "El vello púbico y axilar: es normal en MRKH (ovarios funcionales) y escaso o ausente en insensibilidad completa a andrógenos (defecto del receptor androgénico)."),
                card("¿De qué remanente embriológico derivan los quistes de Gartner ubicados en la pared anterolateral de la vagina?", "Son remanentes vestigiales benignos del conducto mesonéfrico de Wolff."),
                card("¿En qué días posfecundación ocurre la implantación del blastocisto y qué capas trofoblásticas se forman?", "Entre los días 6 y 7 posfecundación, diferenciándose el citotrofoblasto interno mitótico y el sincitiotrofoblasto externo multinucleado secretor de hCG."),
                card("¿Qué distingue estructuralmente una vellosidad coriónica primaria, secundaria y terciaria?", "Primaria: núcleo de citotrofoblasto; Secundaria: invasión de mesodermo extraembrionario; Terciaria: aparición de capilares fetales funcionales en su núcleo."),
                card("¿Por qué mecanismo principal cruzan la placenta la glucosa, los aminoácidos, el oxígeno y la inmunoglobulina G?", "Oxígeno: difusión simple; glucosa: difusión facilitada (GLUT-1); aminoácidos: transporte activo; inmunoglobulina G: endocitosis mediada por receptor FcRn."),
                card("¿Qué tres órganos colaboran en la unidad fetoplacentaria para sintetizar estriol durante el embarazo?", "Suprarrenal fetal (aporta DHEA-S), hígado fetal (16-alfa-hidroxilación) y placenta (aromatización final hacia estriol)."),
                card("¿En qué semanas acontece la segunda oleada de invasión trofoblástica y qué capa ausente explica el acretismo placentario?", "Entre las semanas 16 y 20 invade el tercio interno del miometrio; el acretismo ocurre por ausencia o deficiencia de la decidua basalis y la capa fibrinoide de Nitabuch."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 17 años con amenorrea primaria presenta mamas Tanner 4, ausencia de vello púbico y axilar, fondo de saco vaginal corto y ausencia de útero por ultrasonido. ¿Cuál es el diagnóstico embriológico más probable?",
                    [
                        ("Síndrome de Mayer-Rokitansky-Küster-Hauser (46,XX)", False, "En MRKH los ovarios son normales y el vello púbico/axilar dependiente de andrógenos suprarrenales y ováricos está conservado."),
                        ("Síndrome de Turner (45,X)", False, "Presenta disgenesia gonadal con mamas infantiles y útero hipoplásico pero presente."),
                        ("Síndrome de insensibilidad completa a andrógenos / Morris (46,XY)", True, "Exacto: los testículos secretan AMH (regresión de Müller, sin útero) y testosterona aromatizada a estrógeno (mamas normales), pero el receptor androgénico defectuoso impide el vello sexual."),
                        ("Hiperplasia suprarrenal congénita clásica", False, "Produce virilización por exceso androgénico con útero presente."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la anomalía mülleriana más frecuente y qué característica de su contorno externo permite tratarla por vía histeroscópica sin riesgo elevado de perforación?",
                    [
                        ("Útero didelfo con dos cuellos separados y hendidura completa", False, "La resección septal histeroscópica no resuelve un útero didelfo por dos cuerpos independientes."),
                        ("Útero bicorne con hendidura fúndica externa de 2.5 cm", False, "Resecar un bicorne por histeroscopía perfora el fondo uterino; solo se reserva para casos muy selectos."),
                        ("Agenesia uterina segmentaria tipo MRKH", False, "No existe cavidad susceptible de metroplastia histeroscópica."),
                        ("Útero septado con contorno fúndico externo plano o hendidura <1 cm", True, "Correcto: el defecto ocurre por falla de reabsorción del tabique medio, manteniendo un fondo externo liso ideal para metroplastia histeroscópica."),
                    ],
                ),
                preg(
                    3,
                    "Al descubrir un útero didelfo con hemivagina obstruida derecha (síndrome OHVIRA) en una adolescente, ¿qué estudio complementario resulta estrictamente obligatorio?",
                    [
                        ("Ultrasonido o resonancia magnética renal para detectar agenesia renal ipsilateral", True, "Exacto: entre 25 y 30 % de anomalías müllerianas —y virtualmente todos los síndromes OHVIRA— se acompañan de agenesia renal ipsilateral."),
                        ("Biopsia endometrial en consultorio para descartar carcinoma", False, "No está indicada en una adolescente con malformación congénita obstructiva."),
                        ("Medición seriada de calcitonina y catecolaminas urinarias", False, "No existe asociación con neoplasia endocrina múltiple."),
                        ("Gammagrafía pulmonar de ventilación-perfusión", False, "Carece de relación con el desarrollo paramesonéfrico."),
                    ],
                ),
                preg(
                    4,
                    "¿Qué capa celular trofoblástica invade activamente el endometrio al implantarse el blastocisto y sintetiza tempranamente la gonadotropina coriónica humana (hCG)?",
                    [
                        ("Mesodermo extraembrionario somático", False, "Forma parte posterior de vellosidades secundarias, no secreta hCG."),
                        ("Sincitiotrofoblasto multinucleado externo", True, "Correcto: erosiona capilares deciduales formando lagunas hemáticas y produce hCG para rescatar al cuerpo lúteo desde los días 8–10 posovulación."),
                        ("Endodermo primitivo del saco vitelino", False, "Origina estructuras embrionarias y germinales tempranas, no invade la decidua."),
                        ("Decidua parietalis materna", False, "Es tejido endometrial materno que recubre el resto de la cavidad fuera del sitio implantatorio."),
                    ],
                ),
                preg(
                    5,
                    "La placenta humana permite la transferencia selectiva de inmunoglobulina G (IgG) materna hacia el feto durante el tercer trimestre, mientras excluye a la IgM. ¿Qué mecanismo explica este paso?",
                    [
                        ("Difusión simple pasiva por liposolubilidad extrema", False, "Las inmunoglobulinas son macromoléculas hidrofílicas incapaces de difundir libremente."),
                        ("Filtración por poros mecánicos rotos durante el parto", False, "La transferencia ocurre intacta a lo largo del tercer trimestre antes del parto."),
                        ("Endocitosis mediada por el receptor FcRn en el sincitiotrofoblasto", True, "Exacto: el receptor neonatal FcRn reconoce específicamente la fracción Fc de IgG, protegiéndola de degradación lisosomal y liberándola a la circulación fetal."),
                        ("Difusión facilitada acoplada al transportador GLUT-1", False, "GLUT-1 transporta glucosa, no inmunoglobulinas."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente acude a control prenatal de 28 semanas y requiere valoración por hipertensión de inicio reciente y sospecha de preeclampsia temprana. ¿Qué alteración fisiopatológica placentaria origina principalmente este síndrome?",
                    [
                        ("Remodelación excesiva con destrucción de la serosa uterina", False, "Eso describe placenta percreta, no preeclampsia."),
                        ("Ausencia total de vellosidades terciarias desde la semana 4", False, "Sería incompatible con supervivencia embrionaria temprana."),
                        ("Cierre precoz de los conductos de Wolff en el feto", False, "Sin ninguna relación con la perfusión intervellosa."),
                        ("Invasión trofoblástica superficial con falla de remodelación de la porción miometrial de las arterias espirales y liberación de sFlt-1", True, "Correcto: los vasos espirales conservan músculo liso de alta resistencia, generan hipoperfusión e isquemia placentaria y liberan mediadores antiangiogénicos."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es la causa embriológica directa de un quiste de Gartner localizado en la pared anterolateral de la vagina?",
                    [
                        ("Obstrucción de una glándula de Bartholin del seno urogenital", False, "Bartholin se sitúa posterolateral en el introito a las 4 y 8 horas."),
                        ("Persistencia de un remanente vestigial del conducto mesonéfrico de Wolff", True, "Exacto: los quistes de Gartner son restos tubulares de Wolff en el espesor anterolateral de la vagina y suelen tratarse solo si causan síntomas."),
                        ("Invasión ectópica de citotrofoblasto durante el embarazo", False, "No guarda relación con tejido trofoblástico."),
                        ("Falla de fusión del tubérculo genital externo", False, "Afectaría labios o clítoris, no la pared vaginal lateral."),
                    ],
                ),
                preg(
                    8,
                    "¿Hasta qué semanas aproximadas mantiene el cuerpo lúteo la producción principal de progesterona antes de completarse la transición luteoplacentaria?",
                    [
                        ("Semanas 2 a 3 de gestación únicamente", False, "A esa edad la placenta aún no madura la capacidad esteroidogénica suficiente."),
                        ("Semanas 28 a 30 del tercer trimestre", False, "El cuerpo lúteo regresa mucho antes en el primer trimestre."),
                        ("Semanas 8 a 10 de gestación", True, "Correcto: alrededor de las semanas 8 a 10 la placenta asume la síntesis autónoma de progesterona; remover el cuerpo lúteo antes de la semana 7 sin soporte provoca aborto."),
                        ("Durante todo el embarazo hasta el puerperio inmediato", False, "La función lútea se extingue al consolidarse la esteroidogénesis placentaria en primer trimestre."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Adolescente con amenorrea primaria y dolor pélvico cíclico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una adolescente de 15 años con desarrollo mamario y vello púbico Tanner 4, nunca ha menstruado y refiere cólicos pélvicos cíclicos crecientes cada 30 días desde hace 8 meses. En abdomen palpas masa suprapúbica blanda. ¿Qué sospechas inicialmente?",
                        "opciones": [
                            {"t": "Insuficiencia ovárica prematura con útero atrófico", "ok": False, "ir": "n1", "fb": "No explicaría el dolor cíclico creciente ni la masa suprapúbica por acumulación menstrual."},
                            {"t": "Anomalía obstructiva del tracto de salida genital (himen imperforado, tabique vaginal transverso o hemivagina obstruida con hematocolpos)", "ok": True, "ir": "n2", "fb": "Razonamiento clínico exacto: caracteres sexuales secundarios conservados con dolor cíclico apuntan a eje funcional y obstrucción de salida."},
                            {"t": "Síndrome de insensibilidad completa a andrógenos", "ok": False, "ir": "n1", "fb": "En Morris no hay útero ni vello púbico normal, por lo que no existe criptomenorrea ni hematocolpos."},
                        ],
                    },
                    "n2": {
                        "texto": "La exploración descarta himen imperforado; la resonancia pélvica revela útero didelfo con hemivagina derecha obstruida llena de sangre (síndrome OHVIRA). ¿Qué hallazgo urológico esperas encontrar y qué estudio confirmatorio pides?",
                        "opciones": [
                            {"t": "Agenesia renal ipsilateral derecha; confirmar con evaluación renal completa por ultrasonido o resonancia abdominal", "ok": True, "ir": "n3", "fb": "Correcto: el síndrome OHVIRA asocia prácticamente siempre agenesia renal ipsilateral debido al vínculo embriológico entre Wolff y Müller."},
                            {"t": "Duplicación hepática sin ninguna alteración urinaria esperada", "ok": False, "ir": "n2", "fb": "La asociación clásica es genitourinaria (riñón ipsilateral), no hepática."},
                            {"t": "Estenosis pilórica congénita de aparición tardía", "ok": False, "ir": "n2", "fb": "No guarda relación embriológica con los conductos paramesonéfricos."},
                        ],
                    },
                    "n3": {
                        "texto": "Confirmas agenesia renal derecha y riñón único izquierdo sano. Para aliviar el hematocolpos derecho y prevenir endometriosis retrógrada futura, ¿cuál es la conducta quirúrgica correcta?",
                        "opciones": [
                            {"t": "Histerectomía abdominal total inmediata para evitar futuros dolores", "ok": False, "ir": "n3", "fb": "Error devastador en una adolescente con dos hemiúteros potencialmente fértiles."},
                            {"t": "Realizar únicamente aspiración con aguja cada 3 meses sin resecar el tabique", "ok": False, "ir": "n3", "fb": "Eleva enormemente el riesgo de piometra, infección ascendente y recurrencia del hematocolpos."},
                            {"t": "Resección quirúrgica/marsupialización del tabique vaginal obstructivo en un tiempo conservando ambos hemiúteros y preservando el riñón único", "ok": True, "ir": "fin", "fb": "Abordaje preservador ejemplar: libera la obstrucción definitivamente, protege la fertilidad y cuida las medidas de nefroprotección de por vida."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste embriología genitourinaria y placentación: diferenciaste vías sexuales, aplicaste ASRM 2021, asociaste el estudio renal y conectaste las dos oleadas trofoblásticas con preeclampsia y acretismo.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASRM Müllerian Anomalies Classification 2021 (MAC2021) (Fertil Steril)", "anio": 2021, "url": "https://doi.org/10.1016/j.fertnstert.2021.09.025"},
                {"nombre": "StatPearls — Embryology, Placenta (NCBI Bookshelf)", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK551634/"},
                {"nombre": "Brosens I et al. — The placental bed: from spiral arteries remodeling to great obstetrical syndromes (AJOG)", "anio": 2019, "url": "https://doi.org/10.1016/j.ajog.2019.05.044"},
                {"nombre": "Staff AC et al. — Failure of physiological transformation and spiral artery atherosis in preeclampsia (AJOG)", "anio": 2022, "url": "https://doi.org/10.1016/j.ajog.2020.09.026"},
                {"nombre": "FIGO — First-trimester screening and prevention of pre-eclampsia (IJGO)", "anio": 2019, "url": "https://doi.org/10.1002/ijgo.12802"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =========================================================================
        # TEMA 4: Cambios fisiológicos maternos en el embarazo
        # =========================================================================
        {
            "esquema": 1,
            "slug": "gyo-r1-b1-cambios-fisiologicos-embarazo",
            "numero": 4,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Cambios fisiológicos maternos en el embarazo",
            "subtitulo": "Adaptaciones cardiovasculares, hematológicas, respiratorias, renales, endocrinas y gastrointestinales, y rangos de laboratorio gestacionales normales",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Expansión plasmática 40–50 %, gasto cardiaco y síndrome supino, anemia fisiológica e hipercoagulabilidad, alcalosis respiratoria compensada, creatinina 0.4–0.6 mg/dL y resistencia insulínica",
            "preguntaInicial": "Una gestante de 30 semanas acude por disnea leve al caminar y trazos con pCO2 de 30 mmHg, bicarbonato de 19 mEq/L, hemoglobina de 10.7 g/dL, leucocitos de 13,500/µL, fosfatasa alcalina elevada y creatinina sérica de 1.0 mg/dL. ¿Cuál de estos valores es claramente anormal y exige estudio inmediato, y por qué los demás pueden ser fisiológicos?",
            "resumen": {
                "intro": "El embarazo normal reprograma prácticamente todos los aparatos y sistemas maternos para oxigenar, nutrir y proteger al feto y preparar el organismo para la hemorragia del parto. El reto cotidiano del residente de primer año consiste en distinguir entre una adaptación gestacional esperada y el debut silencioso de una patología grave: una creatinina «normal» de no embarazada, una normocapnia engañosa en una crisis asmática o una taquicardia con fiebre jamás deben descartarse sin conocer la fisiología materna de referencia.",
                "secciones": [
                    {
                        "titulo": "Adaptaciones cardiovasculares y hemodinámicas maternas",
                        "rotulos": [
                            "Gasto cardiaco y frecuencia",
                            "Resistencia vascular y presión arterial",
                            "Síndrome de hipotensión supina",
                            "Cambios en exploración y ECG",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b1-svg-fisiologia-embarazo",
                            "Panorama integrador de las adaptaciones hemodinámicas, hematológicas, respiratorias, renales, endocrinas y gastrointestinales del embarazo.",
                        ),
                        "puntos": [
                            "Desde la quinta semana el gasto cardiaco comienza a elevarse gracias al descenso hormonal de la poscarga y aumenta entre 30 y 50 % hacia las semanas 24 a 32 (en gestación gemelar todavía más). Inicialmente predomina el incremento del volumen sistólico y posteriormente el aumento fisiológico de la frecuencia cardiaca materna en 10 a 20 latidos por minuto. Durante el trabajo de parto el gasto cardiaco sube adicionalmente hasta 30–50 % por cada contracción.",
                            "La vasodilatación mediada por óxido nítrico, prostaciclina, relaxina y progesterona reduce la resistencia vascular sistémica en 20 a 30 %. Como consecuencia, la presión arterial —particularmente la diastólica— desciende entre 5 y 15 mmHg alcanzando su nadir hacia las semanas 20 a 24, para regresar gradualmente a valores pregestacionales cerca del término. Detectar cifras de 135/85 mmHg en segundo trimestre ya amerita vigilancia estrecha de riesgo hipertensivo.",
                            "A partir de las 20 semanas, cuando la gestante yace en decúbito dorsal, el útero grávido comprime la vena cava inferior y parcialmente la aorta abdominal (síndrome de hipotensión supina o compresión aortocava). Esta maniobra reduce dramáticamente el retorno venoso y el gasto cardiaco hasta en 25–30 %, causando mareo, diaforesis, hipotensión y bradicardia fetal; se corrige de inmediato colocando a la paciente en decúbito lateral izquierdo o inclinando el útero 15 grados.",
                            "En la exploración física normal aparecen desplazamiento del choque de la punta hacia arriba y a la izquierda por elevación diafragmática, tercer ruido suave (S3) y soplo sistólico eyectivo grado I–II/VI en borde esternal izquierdo por hiperaflujo. En el electrocardiograma puede observarse desviación fisiológica del eje a la izquierda y onda Q o T invertida aislada en DIII. En cambio, un soplo diastólico, S4 o disnea ortopneica nunca son fisiológicos.",
                        ],
                    },
                    {
                        "titulo": "Cambios respiratorios y equilibrio ácido-base gestacional",
                        "rotulos": [
                            "Mecánica torácica y capacidad residual",
                            "Hiperventilación por progesterona",
                            "Alcalosis respiratoria compensada",
                            "Peligro en falla respiratoria",
                        ],
                        "puntos": [
                            "El crecimiento uterino eleva el diafragma hasta unos cuatro centímetros hacia el término, pero la caja torácica aumenta su diámetro transverso y el ángulo subcostal gracias a la relajación ligamentaria por relaxina. El volumen corriente se eleva entre 30 y 40 % sin incrementar significativamente la frecuencia respiratoria, mientras disminuyen en ~20 % el volumen de reserva espiratorio y la capacidad residual funcional (CRF), reduciendo la reserva materna de oxígeno ante apnea.",
                            "La progesterona actúa directamente sobre el centro respiratorio bulbar aumentando su sensibilidad al dióxido de carbono. Como resultado, la ventilación minuto asciende entre 30 y 50 % desde el primer trimestre, generando la clásica «disnea fisiológica del embarazo» (sensación de falta de aire en reposo o leve esfuerzo sin desaturación, sibilancias ni dolor torácico). El consumo basal de oxígeno aumenta paralelamente cerca de 20 % para sostener feto, placenta y corazón materno.",
                            "Esta hiperventilación crónica reduce la presión arterial de CO2 (pCO2) materna a 28–32 mmHg (frente a 35–45 mmHg fuera del embarazo), facilitando el gradiente para eliminar CO2 fetal a través de la placenta. Para compensar la tendencia alcalótica, el riñón excreta bicarbonato manteniendo el HCO3 sérico entre 18 y 21 mEq/L, con pH arterial ligeramente alcalino (7.40–7.45) en una alcalosis respiratoria leve compensada.",
                            "En urgencias obstétricas, desconocer este equilibrio resulta mortal. Una paciente gestante con crisis asmática grave, neumonía o embolia pulmonar que presenta una pCO2 «normal» de 38 a 40 mmHg no está bien ventilada: en realidad está reteniendo peligrosamente CO2 por fatiga muscular respiratoria inminente. De igual modo, la disminución de la capacidad residual funcional explica la rapidez con la que la madre desatura durante una inducción anestésica.",
                        ],
                    },
                    {
                        "titulo": "Adaptación hematológica, anemia fisiológica y hemostasia",
                        "rotulos": [
                            "Hemodilución y anemia fisiológica",
                            "Leucocitosis y plaquetas gestacionales",
                            "Estado protrombótico fisiológico",
                            "Implicaciones en parto y trombosis",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Expansión plasmática desproporcionada, anemia dilucional y viraje protrombótico que preparan al cuerpo para la hemostasia del parto pero elevan el riesgo tromboembólico.",
                        ),
                        "puntos": [
                            "El volumen plasmático materno se expande entre 40 y 50 % (alrededor de 1,200 a 1,500 mL en embarazo único), mientras la masa eritrocitaria aumenta únicamente entre 20 y 30 % pese a mayor eritropoyetina y absorción de hierro. Esta hemodilución explica la anemia fisiológica del embarazo y el incremento en los requerimientos de hierro. Los umbrales inferiores normales de hemoglobina son >=11.0 g/dL en primer y tercer trimestre y >=10.5 g/dL en segundo trimestre (ACOG/OMS).",
                            "El embarazo cursa con leucocitosis neutrofílica fisiológica habitual de 9,000 a 15,000/µL (e incluso hasta 20,000–25,000/µL durante el trabajo de parto y puerperio inmediato) sin desviación marcada a bandas ni fiebre. Las plaquetas pueden disminuir ligeramente por dilución y mayor consumo placentario (trombocitopenia gestacional benigna, habitualmente >100,000/µL en tercer trimestre). Cifras inferiores a 100,000/µL obligan siempre a descartar preeclampsia, HELLP o trombocitopenia inmune.",
                            "Desde el punto de vista de la coagulación, la gestación constituye un estado francamente hipercoagulable destinado a limitar el sangrado durante el alumbramiento. Se elevan notablemente el fibrinógeno (hasta 400–650 mg/dL, por lo que un valor de 200 mg/dL en hemorragia obstétrica ya es alarmantemente bajo), los factores VII, VIII, IX, X y von Willebrand, y los inhibidores de fibrinólisis (PAI-1 y PAI-2). Simultáneamente desciende la proteína S libre.",
                            "La tríada de Virchow se completa con la estasis venosa pélvica y de miembros inferiores causada por el útero grávido (con predilección clásica por trombosis venosa profunda del lado izquierdo por compresión de la vena ilíaca común izquierda bajo la arteria ilíaca derecha, efecto May-Thurner) y el daño endotelial durante el parto o cesárea. Esto multiplica de cuatro a cinco veces el riesgo de tromboembolia venosa, máximo en el puerperio.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 semanas con desprendimiento prematuro de placenta presenta sangrado moderado y un fibrinógeno sérico de 190 mg/dL en su laboratorio urgente. Un interno comenta que «está dentro del rango normal del laboratorio (180–400)». ¿Por qué esa interpretación es peligrosa?",
                            "respuesta": "En el tercer trimestre el fibrinógeno fisiológico asciende a 400–650 mg/dL. Un descenso por debajo de 200 mg/dL en contexto de hemorragia obstétrica posee un valor predictivo positivo muy elevado para evolución a hemorragia grave y coagulopatía por consumo, exigiendo reposición precoz con crioprecipitados o concentrado de fibrinógeno.",
                        },
                    },
                    {
                        "titulo": "Cambios renales, electrolíticos y del tracto urinario",
                        "rotulos": [
                            "Hiperfiltración y descenso de creatinina",
                            "Glucosuria y proteinuria fisiológica",
                            "Hidronefrosis fisiológica derecha",
                            "Infecciones urinarias asintomáticas",
                        ],
                        "puntos": [
                            "El flujo plasmático renal aumenta entre 60 y 80 % y la tasa de filtrado glomerular (TFG) se incrementa entre 40 y 50 % desde el primer trimestre, impulsando mayor depuración de solutos nitrogenados. Como consecuencia obligada, la creatinina sérica normal del embarazo desciende a aproximadamente 0.4 a 0.6 mg/dL (con nitrógeno ureico bajo). Por tanto, una creatinina de 0.9 a 1.0 mg/dL o mayor —normal fuera del embarazo— traduce deterioro renal significativo y amerita investigación.",
                            "La enorme carga filtrada puede superar ocasionalmente la capacidad de reabsorción tubular proximal de glucosa, causando glucosuria leve con glucemia normal (siempre hay que descartar diabetes gestacional primero). La excreción urinaria de proteínas también asciende ligeramente; el límite superior normal de proteinuria en 24 horas en embarazo es hasta 300 mg/día (relación proteína/creatinina <0.3 mg/mg), umbral por encima del cual debe evaluarse preeclampsia.",
                            "Anatómicamente, los riñones aumentan alrededor de un centímetro de longitud y se observa dilatación fisiológica de la pelvis renal y uréteres (hidronefrosis fisiológica) en la mayoría de las gestantes hacia el tercer trimestre. Esta dilatación predomina marcadamente del lado derecho debido a la dextrorrotación fisiológica del útero grávido sobre el estrecho superior y el cruce de la vena ovárica derecha dilatada, además de la hipotonía ureteral mediada por progesterona.",
                            "La combinación de estasis urinaria, dilatación calicial y mayor reflujo vesicoureteral convierte la bacteriuria asintomática en un riesgo clínico mayor: hasta 20 a 40 % de las gestantes con bacteriuria no tratada progresan a pielonefritis aguda (riesgo de sepsis y parto pretérmino), por lo que el tamizaje sistemático con urocultivo en el primer trimestre y el tratamiento dirigido son pilares del control prenatal.",
                        ],
                        "ejercicio": {
                            "pregunta": "A una primigesta de 28 semanas con presión arterial de 148/96 mmHg y cefalea le reportan creatinina sérica de 1.15 mg/dL. ¿Cómo clasificas este hallazgo y por qué NO equivale a una función renal normal?",
                            "respuesta": "Constituye criterio de daño de órgano blanco y preeclampsia con datos de severidad (>1.1 mg/dL según ACOG PB 222). En embarazo normal la creatinina ronda 0.4–0.6 mg/dL por hiperfiltración; superar 0.8–1.0 mg/dL ya es anormal y 1.15 mg/dL representa pérdida sustancial de filtración glomerular.",
                        },
                    },
                    {
                        "titulo": "Cambios endocrinos, metabólicos y tiroideos",
                        "rotulos": [
                            "Resistencia a insulina por hPL",
                            "Eje tiroideo y rangos de TSH",
                            "Calcio, paratiroides y prolactina",
                            "Cortisol, SRAA y metabolismo lipídico",
                        ],
                        "puntos": [
                            "La primera mitad del embarazo es predominantemente anabólica: mayor sensibilidad insulínica temprana favorece depósito lipídico y reservas energéticas maternas. Desde la segunda mitad (alrededor de semanas 24–28), el lactógeno placentario humano (hPL), la progesterona, el cortisol y el factor de necrosis tumoral alfa inducen resistencia periférica progresiva a la insulina y lipólisis materna, dirigiendo glucosa y aminoácidos hacia el feto. Si el páncreas no compensa con hiperinsulinemia, surge diabetes gestacional.",
                            "El aumento estrogénico multiplica la producción hepática de globulina fijadora de tiroxina (TBG), elevando la T3 y T4 totales aunque las fracciones libres permanecen estables. Simultáneamente, el pico de hCG en primer trimestre (subunidad alfa compartida con TSH) estimula levemente la tiroides y reduce fisiológicamente la TSH basal en primer trimestre. Por ello siempre se evalúan T4 libre y TSH con valores específicos por trimestre y laboratorio.",
                            "La hipófisis materna crece notablemente (hasta ~135 % de volumen) por hiperplasia de las células lactótropas impulsada por estrógenos, elevando la prolactina progresivamente hasta diez veces al término; su mayor vascularización predispone a necrosis isquémica (síndrome de Sheehan) ante hemorragia posparto masiva con hipotensión sostenida. El calcio total baja por hipoalbuminemia dilucional, pero el calcio ionizado permanece normal mientras la placenta aporta PTHrP.",
                            "El embarazo activa el sistema renina-angiotensina-aldosterona (elevando aldosterona y retención fisiológica de sodio y agua, causante de edema maleolar benigno si no hay hipertensión), pero con refractariedad vascular normal a la angiotensina II; en la preeclampsia se pierde dicha refractariedad. Los lípidos séricos aumentan fisiológicamente (colesterol hasta +50 % y triglicéridos hasta 2–3 veces), motivo por el cual no se solicita perfil lipídico de rutina durante la gestación.",
                        ],
                    },
                    {
                        "titulo": "Cambios gastrointestinales, hepáticos y vigilancia de patología",
                        "rotulos": [
                            "Vaciamiento gástrico y reflujo",
                            "Vesícula biliar y litiasis",
                            "Pruebas hepáticas y fosfatasa alcalina",
                            "Frontera entre adaptación y patología",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Diferenciar los cambios hepáticos, renales y plaquetarios fisiológicos del embarazo frente al inicio de preeclampsia con severidad o síndrome HELLP.",
                        ),
                        "puntos": [
                            "La progesterona relaja el músculo liso en todo el tubo digestivo: disminuye la presión del esfínter esofágico inferior (favoreciendo pirosis y reflujo gastroesofágico junto al empuje mecánico del útero), retrasa el vaciamiento gástrico y prolonga el tránsito colónico (generando estreñimiento y agravando hemorroides). En el contexto anestésico de urgencia o cesárea, toda embarazada en segundo o tercer trimestre se considera con «estómago lleno» y alto riesgo de broncoaspiración ácida.",
                            "En la vía biliar, la progesterona inhibe la contracción vesicular mientras los estrógenos aumentan la saturación biliar de colesterol, predisponiendo a lodo biliar y colelitiasis sintomática. Asimismo, el desplazamiento cefálico y lateral del apéndice cecal conforme crece el útero (llegando por encima de la cresta ilíaca hacia el tercer trimestre) altera la localización clásica del dolor en apendicitis aguda gestacional, retrasando diagnósticos si solo se busca en fosa ilíaca derecha.",
                            "En la bioquímica hepática del embarazo normal pueden elevarse fisiológicamente la fosfatasa alcalina —hasta dos a cuatro veces por isoenzima placentaria—, y descender ligeramente la albúmina sérica por hemodilución (con presencia ocasional de telangiectasias y eritema palmar por estrógenos). En contraste, las transaminasas (AST y ALT), las bilirrubinas, la GGT y los ácidos biliares séricos NO se elevan normalmente en el embarazo.",
                            "Esta distinción resulta salvadora: cualquier elevación de AST o ALT >2 veces el límite superior normal obliga a descartar preeclampsia con datos de severidad, síndrome HELLP, hígado graso agudo del embarazo o hepatitis viral, mientras que el prurito palmoplantar nocturno con ácidos biliares >=10 µmol/L define colestasis intrahepática del embarazo. Integrar cada signo y laboratorio con rangos gestacionales evita subestimar emergencias obstétricas ocultas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Valores clave en embarazo normal frente a signo de alarma",
                    "columnas": ["Parámetro", "Valor gestacional esperado", "Falso normal peligroso / Alarma", "Relevancia clínica"],
                    "filas": [
                        ["Creatinina sérica", "0.4–0.6 mg/dL (TFG +40–50 %)", ">0.8–1.0 mg/dL (>=1.1 severidad)", "Descartar preeclampsia o lesión renal aguda"],
                        ["pCO2 / HCO3 arterial", "pCO2 28–32 mmHg / HCO3 18–21", "pCO2 38–42 mmHg en crisis asmática", "Indica fatiga ventilatoria e hipercapnia relativa"],
                        ["Hemoglobina", ">=11.0 (1T/3T), >=10.5 (2T) g/dL", "<10.5 o caída brusca", "Estudiar ferropenia u otra anemia no dilucional"],
                        ["Fibrinógeno (3T)", "400–650 mg/dL", "<200 mg/dL en sangrado", "Alto riesgo de hemorragia masiva y CID"],
                        ["AST / ALT / Bilirrubinas", "Sin elevación (FA sí sube 2–4×)", "AST/ALT elevadas o ácidos biliares >=10", "Descartar HELLP, preeclampsia, hígado graso o colestasis"],
                    ],
                },
                "banderas_rojas": [
                    "Interpretar una creatinina sérica de 1.0 mg/dL como «normal» en una gestante, retrasando la detección de preeclampsia con daño renal o nefropatía aguda.",
                    "Tranquilizarse ante una pCO2 arterial de 40 mmHg en una embarazada con disnea o asma grave: equivale a retención grave de CO2 y fatiga respiratoria inminente.",
                    "Mantener en decúbito supino plano prolongado a una gestante >20 semanas hipotensa o durante reanimación sin desplazamiento uterino izquierdo.",
                    "Considerar normales cifras de fibrinógeno de 180–200 mg/dL durante una hemorragia obstétrica cuando el embarazo eleva el rango basal a 400–650 mg/dL.",
                    "Atribuir la elevación de transaminasas (AST/ALT) o bilirrubinas, o la aparición de soplo diastólico y trombocitopenia <100,000/µL, a «cambios propios del embarazo».",
                ],
                "perlas": [
                    "La TFG aumenta 40–50 % y baja la creatinina normal a 0.4–0.6 mg/dL; >0.8–1.0 mg/dL ya alerta disfunción renal.",
                    "La progesterona induce alcalosis respiratoria leve compensada (pCO2 28–32 mmHg, HCO3 18–21 mEq/L).",
                    "El plasma sube 40–50 % frente a 20–30 % de masa eritrocitaria: anemia fisiológica con Hb >=11 g/dL (1T/3T) y >=10.5 (2T).",
                    "La compresión aortocava desde la semana 20 se corrige de inmediato con decúbito lateral izquierdo o inclinación uterina de 15°.",
                    "La fosfatasa alcalina sube hasta 2–4 veces por origen placentario, pero AST, ALT, GGT y bilirrubinas no deben elevarse normalmente.",
                    "La hidronefrosis fisiológica predomina en el lado derecho por dextrorrotación uterina, progesterona y vena ovárica derecha.",
                ],
            },
            "guion": {
                "entrada": "En el cuarto tema recorremos cómo el embarazo transforma el cuerpo materno de pies a cabeza. Dominar estos rangos fisiológicos te salvará en urgencias de confundir una enfermedad grave con un cambio esperado —o al revés.",
                "puentes": [
                    "Comencemos por el corazón y los vasos: el gasto cardiaco, el nadir de presión arterial y el síndrome de hipotensión supina.",
                    "Pasemos a pulmón y gasometría para entender por qué la progesterona baja la pCO2 y por qué una normocapnia en crisis asmática es una alerta roja.",
                    "Revisemos la sangre: anemia fisiológica por hemodilución, leucocitosis benigna y el estado hipercoagulable que protege en el parto pero eleva trombosis.",
                    "Entremos al riñón y vías urinarias: el descenso esperado de la creatinina, la hidronefrosis derecha y el peligro real de la bacteriuria asintomática.",
                    "Analicemos la revolución endocrina y metabólica: resistencia insulínica placentaria, TBG, hCG sobre tiroides y crecimiento hipofisario.",
                    "Cerremos en el aparato digestivo e hígado distinguiendo la fosfatasa alcalina placentaria de cualquier elevación anormal de transaminasas.",
                ],
                "cierre": "La fisiología materna es tu regla de referencia diaria: recuerda siempre el decúbito lateral izquierdo, la creatinina baja, la pCO2 baja, el fibrinógeno alto y las transaminasas estrictamente normales.",
            },
            "tarjetas": [
                card("¿Cuánto aumenta el gasto cardiaco en el embarazo único y qué componente sube primero?", "Aumenta 30 a 50 % (máximo hacia semanas 24–32); primero se incrementa el volumen sistólico por caída de la resistencia vascular y luego la frecuencia cardiaca en 10–20 lpm."),
                card("¿Qué causa el síndrome de hipotensión supina a partir de la semana 20 y cómo se resuelve al instante?", "La compresión de la vena cava inferior y parte de la aorta por el útero grávido reduce retorno venoso hasta 25–30 %; se corrige de inmediato colocando decúbito lateral izquierdo o inclinando el útero 15°."),
                card("¿Qué valores arteriales de pCO2 y HCO3 definen la alcalosis respiratoria leve compensada del embarazo normal?", "pCO2 de 28 a 32 mmHg y bicarbonato sérico de 18 a 21 mEq/L, inducidos por el estímulo ventilatorio de la progesterona sobre el centro bulbar."),
                card("¿Por qué resulta alarmante una pCO2 arterial de 40 mmHg en una embarazada con crisis asmática grave?", "Porque supera su basal fisiológico (28–32 mmHg) y traduce hipoventilación aguda con retención de CO2 y fatiga respiratoria inminente."),
                card("¿Por qué se produce la anemia fisiológica del embarazo y cuáles son los cortes mínimos de Hb por trimestre?", "El volumen plasmático sube 40–50 % mientras la masa eritrocitaria sube solo 20–30 %; cortes normales mínimos: Hb >=11.0 g/dL (1T y 3T) y >=10.5 g/dL (2T)."),
                card("¿Qué cifras de fibrinógeno y proteína S caracterizan el estado hipercoagulable del embarazo normal?", "El fibrinógeno sube hasta 400–650 mg/dL (y suben factores VII–X y von Willebrand) mientras cae la proteína S libre; fibrinógeno <200 mg/dL en sangrado ya predice coagulopatía grave."),
                card("¿Por qué la trombosis venosa profunda del embarazo afecta con mucha mayor frecuencia al miembro inferior izquierdo?", "Por la compresión de la vena ilíaca común izquierda entre la arteria ilíaca común derecha y la columna lumbar, agravada por el útero grávido (efecto tipo May-Thurner)."),
                card("¿Cuánto sube la tasa de filtrado glomerular y cuál es el rango normal esperado de creatinina sérica materna?", "La TFG sube 40–50 % y la creatinina normal cae a aproximadamente 0.4–0.6 mg/dL; un valor >0.8–1.0 mg/dL ya es anormal (>=1.1 mg/dL sugiere severidad en preeclampsia)."),
                card("¿Por qué la hidronefrosis fisiológica del embarazo predomina marcadamente del lado derecho?", "Por la dextrorrotación fisiológica del útero grávido que comprime el uréter derecho sobre el estrecho superior, el cruce de la vena ovárica derecha dilatada y la hipotonía por progesterona."),
                card("¿Qué efecto ejercen el lactógeno placentario (hPL) y los estrógenos sobre la glucemia y la función tiroidea?", "El hPL induce resistencia periférica progresiva a insulina desde el 2T; los estrógenos elevan TBG subiendo T3/T4 totales (libres normales) y la hCG de 1T reduce levemente la TSH."),
                card("¿Qué prueba hepática se eleva normalmente hasta 2–4 veces durante el embarazo y cuáles jamás deben elevarse?", "Solo la fosfatasa alcalina aumenta fisiológicamente (isoenzima placentaria). Transaminasas (AST/ALT), GGT, bilirrubinas y ácidos biliares permanecen normales; si suben, requieren estudio."),
                card("¿Por qué una gestante en tercer trimestre sometida a cirugía urgente tiene riesgo aumentado de broncoaspiración ácida?", "Por relajación del esfínter esofágico inferior y retraso del vaciamiento gástrico mediados por progesterona, sumados a mayor presión intragástrica mecánica del útero."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 30 semanas con preeclampsia en observación presenta creatinina sérica de 1.0 mg/dL, plaquetas de 145,000/µL y fosfatasa alcalina al doble del límite no gestacional. ¿Cuál hallazgo indica realmente una alteración patológica que requiere vigilancia renal estrecha?",
                    [
                        ("Creatinina sérica de 1.0 mg/dL", True, "Exacto: por hiperfiltración glomerular (+40–50 %) la creatinina normal baja a 0.4–0.6 mg/dL; >0.8–1.0 mg/dL ya evidencia disfunción renal."),
                        ("Fosfatasa alcalina al doble del límite no gestacional", False, "Puede subir fisiológicamente de 2 a 4 veces por la isoenzima de origen placentario."),
                        ("Plaquetas de 145,000/µL aisladas", False, "Pueden corresponder a dilución o trombocitopenia gestacional leve; el umbral alarmante es <100,000/µL o caída rápida."),
                        ("Todos los parámetros corresponden por completo al embarazo normal", False, "Una creatinina de 1.0 mg/dL jamás debe asumirse como normal en gestación."),
                    ],
                ),
                preg(
                    2,
                    "Llega a urgencias una embarazada de 32 semanas con crisis asmática severa, uso de músculos accesorios y gasometría arterial que muestra pH 7.36, pCO2 40 mmHg y HCO3 20 mEq/L. ¿Cuál es la interpretación correcta?",
                    [
                        ("Ventilación excelente y estable porque la pCO2 está en rango normal de adulto", False, "Falsa tranquilidad muy peligrosa en obstetricia."),
                        ("Alcalosis respiratoria exagerada por ansiedad", False, "Su pCO2 fisiológica sería 28–32 mmHg; 40 mmHg refleja elevación hacia acidosis."),
                        ("Retención relativa aguda de CO2 por agotamiento ventilatorio inminente que exige manejo intensivo inmediato", True, "Correcto: pasar de 28–32 a 40 mmHg significa incapacidad para mantener la hiperventilación fisiológica e inminencia de paro respiratorio."),
                        ("Acidosis tubular renal compensada secundaria al embarazo", False, "El HCO3 de 20 mEq/L es el nivel compensador basal esperado en gestación."),
                    ],
                ),
                preg(
                    3,
                    "Durante la evaluación en cama de una paciente de 31 semanas colocada boca arriba para un ultrasonido, refiere mareo brusco, sudoración fría y cae su presión a 80/48 mmHg con bradicardia fetal transitoria. ¿Cuál es la maniobra inmediata número uno?",
                    [
                        ("Administrar bolo de labetalol intravenoso", False, "Agravaría letalmente la hipotensión."),
                        ("Colocarla de inmediato en decúbito lateral izquierdo (o desplazar manualmente el útero a la izquierda)", True, "Exacto: libera la compresión aortocava ejercida por el útero grávido, restaurando en segundos el retorno venoso y el gasto cardiaco."),
                        ("Indicar maniobra de Valsalva forzada", False, "Reduce aún más el retorno venoso hacia la aurícula derecha."),
                        ("Mantenerla supina completamente plana y elevar solo los tobillos sin mover el útero", False, "Mientras el útero comprima la cava inferior no se normalizará la precarga cardiaca."),
                    ],
                ),
                preg(
                    4,
                    "En una gestante sana de 22 semanas sin hemorragia ni deficiencias nutricionales, ¿qué valor de hemoglobina cumple el umbral inferior mínimo aceptado para segundo trimestre?",
                    [
                        ("8.5 g/dL", False, "Traduce anemia moderada que amerita diagnóstico y reposición inmediata."),
                        ("9.3 g/dL", False, "Indica anemia franca; no corresponde a hemodilución fisiológica."),
                        ("10.5 g/dL", True, "Correcto: debido al pico de expansión plasmática del segundo trimestre, el límite inferior normal es 10.5 g/dL (11.0 g/dL en 1T y 3T)."),
                        ("13.8 g/dL como mínimo indispensable", False, "Cifra demasiado alta como corte mínimo; incluso >13.5–14 g/dL en 2T puede sugerir hemoconcentración."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 35 semanas con desprendimiento placentario y sangrado activo presenta un fibrinógeno de 175 mg/dL. ¿Cómo interpretas este resultado?",
                    [
                        ("Hipofibrinogenemia grave predictiva de coagulopatía por consumo y hemorragia masiva", True, "Exacto: el embarazo normal eleva fibrinógeno a 400–650 mg/dL; caer bajo 200 mg/dL en sangrado obstétrico requiere reposición inmediata."),
                        ("Nivel basal esperado para tercer trimestre normal", False, "En embarazo normal el fibrinógeno duplica casi el basal no gestacional."),
                        ("Efecto benigno de la suplementación con ácido fólico", False, "El ácido fólico no reduce el fibrinógeno plasmático."),
                        ("Indicación de anticoagulación terapéutica con heparina de inmediato", False, "Aumentaría de forma catastrófica el sangrado obstétrico."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál de los siguientes hallazgos en la exploración cardiovascular o electrocardiográfica materna NO es fisiológico y amerita evaluación cardiológica formal?",
                    [
                        ("Tercer ruido suave (S3) y soplo sistólico eyectivo grado II/VI", False, "Pueden hallarse normalmente por el estado hiperdinámico e incremento del volumen sistólico."),
                        ("Aumento de la frecuencia cardiaca materna en 12 lpm respecto al basal", False, "Es la elevación fisiológica habitual de 10–20 lpm durante la gestación."),
                        ("Leve desviación del eje eléctrico a la izquierda por elevación diafragmática", False, "Corresponde a la rotación anatómica del corazón sobre el diafragma elevado."),
                        ("Soplo diastólico audible en ápex acompañado de ortopnea y crepitantes", True, "Correcto: todo soplo diastólico, cuarto ruido o signo franco de insuficiencia cardiaca es patológico y obliga a descartar cardiopatía materna."),
                    ],
                ),
                preg(
                    7,
                    "¿Por qué una gestante con diabetes gestacional o pregestacional presenta con tanta frecuencia descontrol hiperglucémico progresivo entre las semanas 24 y 28?",
                    [
                        ("Por destrucción autoinmune aguda de la placenta en segundo trimestre", False, "La placenta crece y aumenta su actividad endocrina en esta etapa."),
                        ("Por desaparición fisiológica del cortisol materno", False, "Al contrario: el cortisol libre aumenta progresivamente."),
                        ("Por resistencia periférica a la insulina inducida principalmente por lactógeno placentario humano (hPL), progesterona y cortisol", True, "Exacto: estas hormonas contrarreguladoras dirigen sustratos hacia el feto y desenmascaran reserva pancreática insuficiente."),
                        ("Por disminución total de la absorción intestinal de glucosa", False, "No es el mecanismo fisiopatológico de la diabetes gestacional."),
                    ],
                ),
                preg(
                    8,
                    "En una embarazada de 34 semanas con prurito intenso palmoplantar de predominio nocturno y sin lesiones cutáneas primarias, observas ALT al triple del límite superior. ¿Cuál enunciado es verdadero?",
                    [
                        ("La ALT se eleva fisiológicamente hasta 4 veces igual que la fosfatasa alcalina", False, "Falso: únicamente la fosfatasa alcalina placentaria sube fisiológicamente; las transaminasas deben mantenerse normales."),
                        ("Se trata de cambios cutáneos estrogénicos sin necesidad de laboratorios", False, "Omitir estudios puede ocultar colestasis o HELLP con riesgo de muerte fetal."),
                        ("Es necesario esperar hasta después del parto para medir ácidos biliares", False, "La colestasis intrahepática del embarazo exige diagnóstico y vigilancia fetal antes del parto."),
                        ("Es anormal: obliga a solicitar ácidos biliares séricos y descartar colestasis intrahepática del embarazo, preeclampsia o síndrome HELLP", True, "Correcto: AST/ALT elevadas nunca son fisiológicas en gestación y requieren estudio urgente para descartar hepatopatía obstétrica grave."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Guardia de urgencias: fisiología materna frente a emergencia oculta",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en triage obstétrico a una gestante de 29 semanas con asma conocida, tos y disnea creciente de 6 horas. Se ve fatigada, PA 122/76 mmHg, FC 118 lpm y gasometría arterial con pCO2 39 mmHg y HCO3 19 mEq/L. La enfermera comenta que «la pCO2 está en rango normal». ¿Qué decides?",
                        "opciones": [
                            {"t": "Dar de alta con antihistamínico oral porque su gasometría está normal", "ok": False, "ir": "n1", "fb": "Error potencialmente letal: pCO2 de 39 mmHg en una embarazada disneica representa hipercapnia relativa aguda."},
                            {"t": "Reconocer fatiga respiratoria inminente (su basal debería ser 28–32 mmHg), colocar decúbito lateral izquierdo/inclinación, oxígeno, broncodilatador y escalar a cuidado crítico", "ok": True, "ir": "n2", "fb": "Criterio clínico salvador: comprendiste la alcalosis respiratoria fisiológica del embarazo y actuaste sin retraso."},
                            {"t": "Acostarla plana en decúbito supino y esperar nueva gasometría en 4 horas sin tratamiento", "ok": False, "ir": "n1", "fb": "El decúbito supino empeora precarga y mecánica diafragmática y esperar 4 horas expone a paro respiratorio."},
                        ],
                    },
                    "n2": {
                        "texto": "La paciente mejora francamente tras broncodilatadores y esteroide sistémico, pero sus laboratorios de ingreso reportan Hb 10.6 g/dL, leucocitos 13,200/µL sin fiebre ni bandas, fosfatasa alcalina 2.5× el límite y creatinina 1.0 mg/dL. ¿Cuál resultado merece estudio diagnóstico adicional dirigido?",
                        "opciones": [
                            {"t": "La fosfatasa alcalina elevada aislada con transaminasas normales", "ok": False, "ir": "n2", "fb": "En tercer trimestre la fosfatasa alcalina sube 2–4 veces por origen placentario."},
                            {"t": "La creatinina sérica de 1.0 mg/dL (normal esperada 0.4–0.6 mg/dL), descartando deshidratación, nefropatía o preeclampsia incipiente", "ok": True, "ir": "n3", "fb": "Excelente ojo clínico: en gestación nunca aceptes 1.0 mg/dL sin revisar gasto urinario, presión arterial y proteinuria."},
                            {"t": "La hemoglobina de 10.6 g/dL sin anemia severa como causa única de disnea aguda", "ok": False, "ir": "n2", "fb": "Está justo en el límite de transición 2T/3T y merece estudio de hierro ambulatorio, pero no es el dato más urgente frente a la creatinina de 1.0."},
                        ],
                    },
                    "n3": {
                        "texto": "También solicitas urocultivo porque refirió ardor leve dos semanas atrás; la ecografía muestra dilatación pielocalicial derecha leve sin litiasis. ¿Qué concluyes?",
                        "opciones": [
                            {"t": "Indicar nefrostomía percutánea derecha urgente por hidronefrosis fisiológica", "ok": False, "ir": "n3", "fb": "Intervención invasiva innecesaria ante dilatación anatómica esperada en lado derecho."},
                            {"t": "Omitir urocultivo porque las infecciones urinarias en el embarazo no progresan a pielonefritis", "ok": False, "ir": "n3", "fb": "Al contrario: la estasis ureteral hace que 20–40 % de bacteriurias no tratadas progresen a pielonefritis aguda."},
                            {"t": "Interpretar la dilatación derecha leve como probable hidronefrosis fisiológica, pero tratar activamente cualquier bacteriuria urocultivo-positiva para prevenir pielonefritis y sepsis", "ok": True, "ir": "fin", "fb": "Perfecto: diferencias anatomía fisiológica esperada del riesgo infeccioso real que sí requiere antibiótico seguro."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste los cambios fisiológicos maternos del embarazo y evitaste las trampas clásicas de gasometría, creatinina, fibrinógeno y posición supina.",
                    },
                },
            },
            "guias": [
                {"nombre": "StatPearls — Physiology, Maternal Changes (NCBI Bookshelf)", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK539766/"},
                {"nombre": "ACOG Practice Bulletin No. 233 — Anemia in Pregnancy (Obstet Gynecol)", "anio": 2021, "url": "https://doi.org/10.1097/AOG.0000000000004477"},
                {"nombre": "ACOG Practice Bulletin No. 222 — Gestational Hypertension and Preeclampsia (Obstet Gynecol)", "anio": 2020, "url": "https://doi.org/10.1097/AOG.0000000000003891"},
                {"nombre": "ACOG Practice Bulletin No. 203 — Chronic Hypertension in Pregnancy (Obstet Gynecol)", "anio": 2019, "url": "https://doi.org/10.1097/AOG.0000000000003020"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =========================================================================
        # TEMA 5: Farmacología en embarazo y lactancia
        # =========================================================================
        {
            "esquema": 1,
            "slug": "gyo-r1-b1-farmacologia-embarazo-lactancia",
            "numero": 5,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Farmacología en embarazo y lactancia",
            "subtitulo": "Farmacocinética gestacional, transferencia placentaria, sistema PLLR (FDA 2015), advertencias FDA de AINE y tramadol, antihipertensivos, profilaxis de preeclampsia y uterotónicos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Regla de difusión transplacentaria (<500–600 Da), sustitución de letras A–X por PLLR, alerta FDA 2020 de AINE (>=20 y >30 semanas), prohibición de tramadol en lactancia, labetalol/nifedipino LP, AAS 150 mg y oxitocina",
            "preguntaInicial": "Una paciente de 26 semanas con lumbalgia y migraña solicita ibuprofeno; días después acude otra mujer en lactancia exclusiva pidiendo tramadol tras una cesárea, y una tercera en semana 13 con preeclampsia previa pregunta por aspirina preventiva. ¿Qué decisiones farmacológicas precisas tomas en cada caso según la evidencia y las advertencias regulatorias vigentes?",
            "resumen": {
                "intro": "Prescribir en embarazo y lactancia exige equilibrar siempre dos pacientes simultáneos sin caer ni en la temeridad teratogénica ni en el infratratamiento injustificado de la madre. Para el residente de primer año resulta indispensable comprender cómo los cambios fisiológicos modifican la farmacocinética materna, por qué la regla PLLR sustituyó a las obsoletas letras A–X de la FDA y qué advertencias críticas rigen el uso cotidiano de AINE, opioides como el tramadol, antibióticos, antihipertensivos, ácido acetilsalicílico y uterotónicos.",
                "secciones": [
                    {
                        "titulo": "Farmacocinética materna y transferencia placentaria de fármacos",
                        "rotulos": [
                            "Cambios ADME en el embarazo",
                            "Propiedades de cruce placentario",
                            "Fármacos que NO cruzan la placenta",
                            "Ventanas de susceptibilidad embrionaria",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b1-svg-farmacologia-embarazo",
                            "Esquema terapéutico seguro en embarazo y lactancia: transferencia placentaria, PLLR, alertas AINE/tramadol, HTA, AAS 150 mg y oxitocina.",
                        ),
                        "puntos": [
                            "Los cambios fisiológicos del embarazo alteran las cuatro fases farmacocinéticas: la absorción oral se modifica por retraso del vaciamiento gástrico y emesis; el volumen de distribución crece drásticamente al expandirse plasma y grasa corporal; la albúmina cae elevando la fracción libre de fármacos de alta unión proteica; y el metabolismo hepático junto con el aclaramiento renal (TFG +40–50 %) aceleran la eliminación de muchos antibióticos y anticonvulsivantes, requiriendo ajuste de dosis o intervalos.",
                            "La mayoría de los medicamentos atraviesan la placenta por difusión simple siguiendo las leyes fisicoquímicas de membrana. Cruzan con facilidad las moléculas de bajo peso molecular (menores de 500 a 600 daltons), liposolubles, en forma no ionizada al pH materno y con escasa unión a proteínas plasmáticas. Dado que el pH sanguíneo fetal es ligeramente más ácido que el materno, las bases débiles como opioides o anestésicos locales pueden sufrir «atrapamiento iónico» fetal.",
                            "Por el contrario, las macromoléculas y los compuestos fuertemente cargados o altamente unidos a proteínas apenas cruzan la barrera placentaria. Ejemplos clínicos cotidianos incluyen la heparina no fraccionada, las heparinas de bajo peso molecular como enoxaparina y la insulina humana o análogos aprobados: son seguros desde la perspectiva teratogénica directa porque permanecen confinados al compartimento materno, constituyendo piedras angulares frente a warfarina o antidiabéticos orales menos preferidos.",
                            "El impacto teratogénico depende críticamente del momento de exposición gestacional. Durante las primeras dos semanas posfecundación (preimplantación y antes de la organogénesis) predomina clásicamente la ley del «todo o nada» (pérdida embrionaria o recuperación íntegra). Entre las semanas 3 y 8 posfecundación (5 a 10 de edad gestacional) acontece la organogénesis, ventana máxima de malformaciones estructurales mayores; posteriormente predomina toxicidad funcional, restricción de crecimiento o alteraciones renales y ductales.",
                        ],
                    },
                    {
                        "titulo": "Regla PLLR (FDA 2015) y teratogenia de fármacos de alto riesgo",
                        "rotulos": [
                            "Fin de las categorías A, B, C, D y X",
                            "Estructura narrativa de PLLR",
                            "Teratógenos clásicos evitables",
                            "Principio de enfermedad materna no controlada",
                        ],
                        "puntos": [
                            "En junio de 2015 entró en vigor la Pregnancy and Lactation Labeling Rule (PLLR) de la FDA, eliminando definitivamente el sistema simplista de letras A, B, C, D y X en medicamentos de prescripción nuevos y actualizados. Esas letras resultaban engañosas porque no diferenciaban si el riesgo provenía de estudios animales o humanos, ni graduaban la magnitud clínica real, el trimestre de exposición ni la gravedad de dejar sin tratamiento a la madre.",
                            "El formato PLLR sustituye la letra única por tres secciones narrativas estructuradas basadas en evidencia: Embarazo (resumen de riesgos humanos y animales, consideraciones clínicas y registros de exposición), Lactancia (paso a leche materna, efectos en el lactante y alternativas), y Potencial reproductivo femenino y masculino (pruebas de embarazo, anticoncepción e infertilidad). Este enfoque obliga al médico a razonar caso por caso en lugar de buscar una letra mecánica.",
                            "Existen teratógenos humanos comprobados que exigen suspensión o sustitución idealmente desde la consulta preconcepcional: isotretinoína y retinoides sistémicos (alteraciones craneofaciales, cardiacas y del sistema nervioso central), ácido valproico (defectos del tubo neural y neurodesarrollo), metotrexato y micofenolato, talidomida, warfarina (embriopatía nasal y epifisaria en primer trimestre), inhibidores de la ECA y ARA-II (disgenesia renal fetal, oligohidramnios y anuria) y litio (riesgo relativo aumentado de anomalía de Ebstein).",
                            "En el polo opuesto, la regla ética fundamental recuerda que no tratar una enfermedad materna grave —como asma mal controlada, epilepsia convulsiva, depresión severa, sepsis, lupus activo o hipertensión grave— suele generar mucho más daño fetal que la mayoría de los fármacos bien elegidos. Toda decisión clínica requiere usar la mínima dosis eficaz durante el menor tiempo posible, documentando la consejería compartida en el expediente.",
                        ],
                    },
                    {
                        "titulo": "Antibióticos seguros y prohibidos durante el embarazo",
                        "rotulos": [
                            "Betalactámicos y azitromicina seguros",
                            "Nitrofurantoína y trimetoprim por trimestre",
                            "Antibióticos que deben evitarse",
                            "Ajuste renal de aminoglucósidos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Criterios de selección de profilaxis antibiótica y analgesia perioperatoria segura en cesárea, procedimientos obstétricos y cirugía ginecológica.",
                        ),
                        "puntos": [
                            "Los betalactámicos constituyen el pilar antibiótico más seguro en todos los trimestres del embarazo y en la lactancia: penicilinas (amoxicilina, ampicilina), cefalosporinas (cefalexina, cefazolina para profilaxis quirúrgica de cesárea, ceftriaxona) y carbapenémicos cuando la gravedad microbiológica lo exige. En pacientes con alergia grave a penicilina, los macrólidos como azitromicina y la clindamicina representan alternativas eficaces y ampliamente estudiadas.",
                            "La nitrofurantoína es una excelente opción de primera línea para bacteriuria asintomática y cistitis no complicada durante el embarazo, pero se evita en el primer trimestre si existen alternativas igualmente seguras y está contraindicada al final del término (semanas 38–42 o parto) y en déficit de glucosa-6-fosfato deshidrogenasa por riesgo de anemia hemolítica neonatal. Tampoco sirve para pielonefritis porque no alcanza concentraciones adecuadas en parénquima renal. El trimetoprim-sulfametoxazol se evita en primer trimestre (antagonismo de folatos) y al término (hiperbilirrubinemia).",
                            "Deben evitarse durante la gestación las tetraciclinas y doxiciclina (alteraciones de mineralización ósea y pigmentación dental fetal tras las semanas 15–16, aunque en infecciones vitales por rickettsias puede valorarse beneficio), las fluoroquinolonas (riesgo teórico de daño condroarticular y tendinoso; evitar salvo infección resistente sin alternativa) y la estreptomicina o uso prolongado sin monitorización de aminoglucósidos por ototoxicidad fetal.",
                            "Cuando una infección obstétrica grave como corioamnionitis o endometritis posparto requiere gentamicina (esquema habitual junto a ampicilina o clindamicina), es obligatorio ajustar el intervalo posológico según la tasa de filtrado glomerular estimada y vigilar función renal y niveles séricos cuando estén disponibles. En insuficiencia renal importante (TFG <30 mL/min) debe evitarse la gentamicina salvo indicación vital sin otra opción segura.",
                        ],
                    },
                    {
                        "titulo": "Analgesia segura, alerta FDA 2020 de AINE y opioides",
                        "rotulos": [
                            "Paracetamol como base analgésica",
                            "Alerta FDA 2020 de AINE (>=20 semanas)",
                            "Contraindicación tras semana 30",
                            "Tramadol y regulación mexicana",
                        ],
                        "puntos": [
                            "El paracetamol continúa siendo el analgésico y antipirético de primera línea en cualquier trimestre del embarazo y durante la lactancia cuando se usa a dosis terapéuticas habituales por periodos breves (cuidando no exceder el tope diario total en combinación con otros productos). La fiebre materna no tratada en el primer trimestre eleva el riesgo de defectos del tubo neural, por lo que controlar oportunamente la hipertermia resulta protector.",
                            "Respecto a los antiinflamatorios no esteroideos (AINE como ibuprofeno, naproxeno, ketorolaco o diclofenaco), en octubre de 2020 la FDA emitió una advertencia formal de seguridad para evitar su uso sistémico a partir de la semana 20 de gestación. El mecanismo consiste en la inhibición de prostaglandinas renales fetales, provocando disfunción renal y oligohidramnios en tan solo 48 horas de exposición; si se consideran estrictamente imprescindibles entre semanas 20 y 29, se restringen a <=48 horas y vigilancia ecográfica de líquido amniótico.",
                            "Después de las 30 semanas de gestación, los AINE sistémicos quedan estrictamente contraindicados. En esta etapa avanzada del embarazo, bloquear la síntesis de prostaglandinas induce el cierre prematuro del conducto arterioso fetal, hipertensión pulmonar persistente del recién nacido, oligohidramnios grave e inhibición reversible de las contracciones uterinas o disfunción plaquetaria perinatal. La única excepción universalmente establecida es el ácido acetilsalicílico a dosis baja preventiva.",
                            "Para dolor moderado a grave agudo refractario, los opioides puros de vida media corta como morfina u oxicodona pueden utilizarse brevemente en hospital bajo vigilancia neonatal, recordando el riesgo de depresión respiratoria neonatal o síndrome de abstinencia si el consumo es prolongado. En México, además, conforme a la reforma de la Ley General de Salud vigente desde enero de 2026, el tramadol pasó al Grupo II (receta retenida), exigiendo control estricto también por su restricción crítica en lactancia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 24 semanas con cólico renal leve recibe en farmacia recomendación de ibuprofeno 600 mg cada 8 horas durante 7 días. ¿Qué riesgo fetal concreto establece la advertencia FDA 2020 y qué alternativa analgésica segura eliges?",
                            "respuesta": "La advertencia FDA 2020 señala que los AINE sistémicos desde la semana 20 causan disfunción renal fetal y oligohidramnios (frecuentemente reversible al suspender, detectable desde las 48 horas). Se suspende el ibuprofeno y se indica paracetamol como base analgésica segura junto con hidratación y estudio etiológico urológico.",
                        },
                    },
                    {
                        "titulo": "Antihipertensivos, profilaxis de preeclampsia y uterotónicos",
                        "rotulos": [
                            "Labetalol y nifedipino LP (no amlodipino)",
                            "AAS 150 mg nocturno (semanas 12–36)",
                            "Oxitocina: 10 UI IM frente a 20–40 UI IV",
                            "Sulfato de magnesio y ajuste renal",
                        ],
                        "puntos": [
                            "En el manejo crónico o subagudo de la hipertensión en el embarazo, el antihipertensivo de primera línea es labetalol (100–200 mg VO cada 12 horas, máximo 2,400 mg/día), con nifedipino de liberación prolongada como alternativa preferida (30–60 mg VO cada 24 horas, máximo 120 mg/día); metildopa conserva un papel secundario. No se recomienda amlodipino como primera línea por menor respaldo obstétrico comparativo. Los IECA y ARA-II están contraindicados en todo el embarazo.",
                            "Para prevenir preeclampsia en gestantes con >=1 factor de alto riesgo o >=2 factores moderados, el estándar alineado en México (GPC-IMSS-028-22, FIGO e ISSHP) prescribe ácido acetilsalicílico 150 mg por vía oral cada noche iniciando entre las semanas 12 y antes de la 16 hasta la semana 36. Conviene recordar que guías previas mexicanas indicaban 100 mg y las estadounidenses (ACOG/USPSTF) recomiendan 81 mg/día; la aspirina a dosis baja no conlleva la alerta de AINE desde semana 20.",
                            "Entre los uterotónicos, la oxitocina requiere rigor absoluto en su vía y dilución. Para prevención de hemorragia en el alumbramiento activo (tercer periodo del parto) se administra 10 UI intramuscular (o intravenosa lenta si existe acceso venoso según OMS). Para tratamiento de hemorragia posparto se indican 20 a 40 UI diluidas en 1,000 mL de solución cristaloide en infusión intravenosa continua: jamás debe administrarse en bolo intravenoso rápido por riesgo de hipotensión severa y colapso cardiovascular.",
                            "El sulfato de magnesio —piedra angular en prevención de eclampsia y neuroprotección fetal— posee eliminación exclusivamente renal. En pacientes con lesión renal u oliguria (creatinina >1.1 mg/dL o diuresis <30 mL/h), la dosis de impregnación se mantiene sin cambios, pero el mantenimiento se reduce a 1 g/h o se suspende vigilando reflejos osteotendinosos, frecuencia respiratoria >=12 por minuto y magnesio sérico para evitar intoxicación cardiopulmonar reversible con gluconato de calcio.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras un parto vaginal ocurre atonía uterina con pérdida de 650 mL e hipotensión materna leve. Un colega sugiere aplicar «una ampolleta de 20 UI de oxitocina directa en bolo por la vena». ¿Por qué detienes esa orden y cuál es la pauta correcta?",
                            "respuesta": "El bolo intravenoso rápido de oxitocina induce vasodilatación periférica abrupta, hipotensión refractaria, taquicardia refleja e isquemia miocárdica. La pauta correcta para tratamiento de hemorragia posparto es diluir 20 a 40 UI de oxitocina en 1,000 mL de solución cristaloide en infusión IV controlada (con la dosis de 10 UI IM reservada para manejo activo preventivo).",
                        },
                    },
                    {
                        "titulo": "Farmacoterapia compatible y segura durante la lactancia materna",
                        "rotulos": [
                            "Dosis relativa infantil y paso lácteo",
                            "Tramadol y codeína evitados (FDA 2017)",
                            "Antibióticos y analgésicos compatibles",
                            "Consulta en LactMed y e-lactancia",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Manejo antihipertensivo seguro, vigilancia renal del sulfato de magnesio y compatibilidad de medicamentos cardiovasculares y analgésicos durante la lactancia.",
                        ),
                        "puntos": [
                            "El paso de fármacos hacia la leche materna ocurre principalmente por difusión pasiva y suele ser muy pequeño: cuando la dosis relativa infantil (RID) es inferior al 10 % de la dosis terapéutica pediátrica ajustada al peso, la gran mayoría de los medicamentos se consideran compatibles. Un pH lácteo ligeramente más ácido atrapa débilmente bases, pero en general solo un grupo reducido de fármacos —citotóxicos, yodo radiactivo, litio sin vigilancia o amiodarona— obliga a suspender la lactancia.",
                            "Una excepción crítica que ningún médico debe olvidar es el uso de tramadol y codeína. En abril de 2017 la FDA recomendó evitar ambos en mujeres en periodo de lactancia debido al polimorfismo genético CYP2D6: las madres «metabolizadoras ultrarrápidas» transforman rápidamente estos profármacos en concentraciones altísimas de morfina o metabolito activo M1, pasando a la leche materna y provocando somnolencia extrema, dificultad respiratoria o muerte del lactante.",
                            "Después de una cesárea o parto doloroso, la analgesia multimodal segura durante la lactancia se apoya en paracetamol y AINE compatibles de vida media corta como ibuprofeno o diclofenaco (ya sin riesgo ductal ni de oligohidramnios tras el nacimiento). De igual modo, amoxicilina, cefalexina, cefazolina, azitromicina, metronidazol (evaluando dosis), labetalol, nifedipino, enoxaparina, heparina y warfarina son compatibles con lactancia materna sin requerir «sacar y desechar» leche.",
                            "Suspender innecesariamente el pecho por miedo infundado destruye los beneficios inmunológicos y nutricionales del binomio madre-hijo. Antes de indicar o vetar cualquier medicamento durante la lactancia, el residente debe verificar siempre fuentes actualizadas basadas en evidencia como LactMed (NCBI/NIH) y e-lactancia (APILAM), explicando a la madre los signos inespecíficos de vigilancia en el bebé como sedación, irritabilidad o rechazo alimentario.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una puérpera de 4 días poscesárea lactando exclusivamente acude con dolor incisional moderado y solicita repetir la receta de tramadol que le dieron anteriormente. ¿Cuál es tu respuesta clínica segura y qué esquema multimodal propones?",
                            "respuesta": "Se evita por completo el tramadol en lactancia (advertencia FDA 2017 por riesgo en metabolizadoras ultrarrápidas CYP2D6 de sedación grave y depresión respiratoria neonatal). Se propone analgesia multimodal segura combinando paracetamol e ibuprofeno en horario fijo, verificando compatibilidad en LactMed o e-lactancia y signos de alarma quirúrgicos.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de seguridad farmacológica en embarazo y lactancia",
                    "columnas": ["Grupo / Fármaco", "Embarazo", "Lactancia", "Regla crítica / Cita"],
                    "filas": [
                        ["AINE sistémicos (ibuprofeno)", "Evitar desde sem 20; prohibidos >sem 30", "Compatible (preferir ibuprofeno)", "FDA 2020: oligohidramnios y cierre ductal"],
                        ["AAS preventiva (baja dosis)", "150 mg/noche sem 12–36 (alto riesgo)", "Evitar dosis analgésicas altas", "GPC-IMSS-028-22 / FIGO (81 mg ACOG)"],
                        ["Tramadol / Codeína", "Evitar uso prolongado (abstinencia)", "EVITAR (prohibido/no recomendado)", "FDA 2017 (CYP2D6 ultrarrápido); Grupo II MX"],
                        ["Labetalol / Nifedipino LP", "Primera línea y alternativa segura", "Compatibles", "No amlodipino 1.ª línea; no IECA/ARA-II"],
                        ["Oxitocina", "10 UI IM (3.er periodo) / 20–40 UI IV infusión", "Compatible", "Nunca bolo IV rápido en HPP (OMS/FIGO)"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar o continuar AINE sistémicos a partir de la semana 20 sin considerar oligohidramnios, o prescribirlos después de la semana 30 arriesgando cierre prematuro del conducto arterioso fetal.",
                    "Prescribir tramadol o codeína a una mujer en lactancia materna, ignorando el riesgo fatal de depresión respiratoria neonatal en metabolizadoras ultrarrápidas CYP2D6.",
                    "Administrar oxitocina en bolo intravenoso rápido (10–20 UI directas) ante hemorragia posparto, provocando hipotensión severa y colapso cardiovascular materno.",
                    "Continuar IECA, ARA-II, ácido valproico o isotretinoína en el embarazo por desconocer sus efectos teratogénicos o fetotóxicos graves.",
                    "Ordenar «suspender la lactancia» de forma automática ante fármacos seguros como amoxicilina, ibuprofeno, paracetamol, labetalol o enoxaparina sin consultar LactMed o e-lactancia.",
                ],
                "perlas": [
                    "La regla PLLR de la FDA (2015) sustituyó las obsoletas letras A–X por narrativa estructurada sobre embarazo, lactancia y potencial reproductivo.",
                    "La insulina y las heparinas (HNF y HBPM) no cruzan la placenta y son pilares terapéuticos seguros frente a alternativas de alto riesgo.",
                    "AINE: advertencia FDA 2020 desde semana 20 (oligohidramnios) y contraindicación absoluta tras semana 30 (cierre ductal).",
                    "Tramadol está contraindicado/evitado en lactancia (FDA 2017) y en México requiere receta retenida de Grupo II (reforma LGS 2026).",
                    "En HTA gestacional usa labetalol o nifedipino LP (no amlodipino 1.ª línea); profilaxis de preeclampsia: AAS 150 mg/noche semanas 12–36.",
                    "Oxitocina en alumbramiento activo: 10 UI IM; en HPP: 20–40 UI en 1,000 mL de cristaloide IV, nunca en bolo IV rápido.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 1 con un tema que vas a usar en todas tus recetas: farmacología en embarazo y lactancia. Veremos cómo cruza un fármaco la placenta, la regla PLLR, los avisos de la FDA y las dosis seguras que protegen al binomio.",
                "puentes": [
                    "Empecemos por la farmacocinética materna y por qué insulina y heparinas no cruzan la placenta mientras otras moléculas sí sufren atrapamiento iónico.",
                    "Revisemos la muerte de las antiguas letras A–X con la regla PLLR de la FDA y los teratógenos que nunca deben continuar en embarazo.",
                    "Repasemos los antibióticos seguros en obstetricia y qué precauciones aplican a nitrofurantoína, trimetoprim y gentamicina en falla renal.",
                    "Abordemos analgesia: por qué el paracetamol es la base y qué exige la alerta FDA 2020 para los AINE desde semana 20 y tras la 30.",
                    "Fijemos las decisiones obstétricas esenciales: labetalol y nifedipino LP, aspirina 150 mg nocturna, oxitocina sin bolo rápido y sulfato de magnesio.",
                    "Cerremos en lactancia destacando el peligro del tramadol según FDA 2017 y el valor de consultar LactMed y e-lactancia antes de destetar.",
                ],
                "cierre": "Terminaste el Bloque 1 de GyO R1. Prescribir con seguridad en embarazo y lactancia significa no dañar al feto ni dejar sin tratamiento a la madre: conoce PLLR, evita AINE tardíos y tramadol lácteo, y diluye siempre la oxitocina.",
            },
            "tarjetas": [
                card("¿Qué características fisicoquímicas facilitan el paso de un fármaco por difusión simple a través de la placenta?", "Bajo peso molecular (<500–600 Da), alta liposolubilidad, baja unión a proteínas plasmáticas y forma no ionizada al pH materno."),
                card("¿Por qué la insulina y las heparinas (HNF y enoxaparina) no producen teratogenia placentaria directa?", "Son moléculas grandes o altamente cargadas que no atraviesan la barrera placentaria, permaneciendo confinadas al compartimento vascular materno."),
                card("¿Qué cambió la regla PLLR de la FDA en 2015 respecto al etiquetado de medicamentos en embarazo?", "Eliminó definitivamente las letras A, B, C, D y X, sustituyéndolas por tres secciones narrativas basadas en evidencia: Embarazo, Lactancia y Potencial reproductivo."),
                card("¿Qué establece la advertencia de seguridad de la FDA 2020 sobre los AINE sistémicos en el embarazo?", "Recomienda evitarlos desde la semana 20 por riesgo de disfunción renal fetal y oligohidramnios (frecuentemente a las 48 h), y permanecen contraindicados después de la semana 30 por cierre prematuro del conducto arterioso."),
                card("¿Por qué debe evitarse por completo el tramadol y la codeína en mujeres que lactan (FDA 2017)?", "Por riesgo en madres metabolizadoras ultrarrápidas CYP2D6 de generar niveles tóxicos de metabolito opioide activo en leche materna, provocando sedación grave, depresión respiratoria o muerte del lactante."),
                card("¿Qué grupo de controlados ocupa el tramadol en México tras la reforma a la Ley General de Salud de enero de 2026?", "Grupo II (artículo 226 fracción II), por lo que requiere receta médica retenida con vigencia de 30 días."),
                card("¿Cuál es la conducta segura ante nitrofurantoína en embarazo si se sospecha pielonefritis o si se está en término?", "Nunca usarla en pielonefritis porque no alcanza niveles en parénquima renal; además debe evitarse al final del embarazo (semanas 38–42/parto) y en déficit de G6PD por riesgo de anemia hemolítica neonatal."),
                card("¿Qué antihipertensivos se eligen de primera línea y alternativa en hipertensión del embarazo y cuáles están contraindicados?", "Primera línea: labetalol; alternativa: nifedipino de liberación prolongada (no amlodipino como base). Están contraindicados IECA y ARA-II en todos los trimestres por fetotoxicidad renal."),
                card("¿Qué dosis y horario de ácido acetilsalicílico recomienda México (GPC-IMSS-028-22 / FIGO) para prevenir preeclampsia?", "150 mg vía oral cada noche iniciando desde la semana 12 (antes de la 16) hasta la semana 36 en alto riesgo (ACOG/USPSTF indican 81 mg/día; IMSS-020-08 previa usaba 100 mg)."),
                card("¿Qué dosis y vía distinguen a la oxitocina preventiva del tercer periodo frente al tratamiento de hemorragia posparto?", "Prevención (alumbramiento activo): 10 UI IM (o IV lenta según OMS). Tratamiento de HPP: 20–40 UI diluidas en 1,000 mL de cristaloide en infusión IV; nunca en bolo IV rápido."),
                card("¿Cómo se ajusta el mantenimiento del sulfato de magnesio si la paciente presenta creatinina >1.1 mg/dL u oliguria <30 mL/h?", "La impregnación no cambia, pero el mantenimiento se reduce a 1 g/h o se suspende, vigilando estrictamente reflejo patelar, FR >=12/min y magnesio sérico."),
                card("¿Qué parámetro clínico sencillo orienta sobre la seguridad de un medicamento durante la lactancia materna y qué bases consultar?", "Una dosis relativa infantil (RID) <10 % suele ser compatible; siempre confirmar en LactMed (NCBI/NIH) o e-lactancia (APILAM) antes de suspender la lactancia."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 22 semanas con cefalea tensional y fiebre leve pregunta si puede tomar ibuprofeno 400 mg cada 8 horas por varios días. De acuerdo con la advertencia FDA 2020, ¿cuál es la recomendación correcta?",
                    [
                        ("Es totalmente seguro hasta la semana 36 sin ninguna restricción", False, "Desde 2020 la FDA alerta riesgo renal fetal a partir de la semana 20."),
                        ("Evitar el ibuprofeno desde la semana 20 por riesgo de oligohidramnios fetal y usar paracetamol como primera línea", True, "Exacto: la inhibición de prostaglandinas renales fetales puede causar oligohidramnios desde las 48 h; después de la semana 30 queda contraindicado por cierre ductal."),
                        ("Sustituir por ketorolaco intramuscular por ser más selectivo en el riñón fetal", False, "Todos los AINE sistémicos comparten la misma advertencia fetal desde la semana 20."),
                        ("Cambiar a ácido acetilsalicílico 500 mg cada 6 horas", False, "Dosis analgésicas altas de aspirina sí comparten riesgo de AINE; solo la dosis baja preventiva (81–150 mg) es excepción."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál fue el motivo principal por el que la FDA implementó la regla PLLR en 2015 sustituyendo las categorías en letras A, B, C, D y X?",
                    [
                        ("Simplificar aún más la decisión usando colores de semáforo universales", False, "PLLR reemplazó etiquetas simplistas por narrativa clínica detallada, no por semáforo."),
                        ("Eliminar todo medicamento en el embarazo sin excepción", False, "Al contrario: busca equilibrar riesgos y beneficios sin privar a la madre de terapias necesarias."),
                        ("Ofrecer narrativa detallada sobre evidencia humana/animal, trimestre y consecuencias de no tratar la enfermedad materna, evitando la falsa simplicidad de una letra", True, "Correcto: PLLR incluye secciones específicas de Embarazo, Lactancia y Potencial reproductivo para decisiones clínicas individualizadas."),
                        ("Aprobar automáticamente el uso de isotretinoína en segundo trimestre", False, "Los teratógenos comprobados siguen estrictamente prohibidos."),
                    ],
                ),
                preg(
                    3,
                    "Una mujer en lactancia exclusiva de un recién nacido de 10 días consulta por dolor lumbar agudo tras parto vaginal. ¿Qué analgésico debes evitar expresamente por la alerta FDA 2017?",
                    [
                        ("Paracetamol 500–1,000 mg VO", False, "Es de primera línea y plenamente compatible con lactancia."),
                        ("Ibuprofeno 400 mg VO", False, "Los AINE de vida media corta como ibuprofeno tienen paso lácteo mínimo y son muy seguros en el posparto."),
                        ("Diclofenaco tópico en gel localizado", False, "Su absorción sistémica es despreciable y es compatible con la lactancia."),
                        ("Tramadol (o codeína) por vía oral", True, "Exacto: en metabolizadoras ultrarrápidas CYP2D6 puede generar niveles letales de metabolitos opioides activos en la leche materna causando depresión respiratoria del lactante."),
                    ],
                ),
                preg(
                    4,
                    "En una paciente de 16 semanas con antecedente de pielonefritis aguda en embarazo previo y diagnóstico actual de pielonefritis con fiebre de 38.8 °C, ¿cuál antibiótico está contraindicado como tratamiento de pielonefritis?",
                    [
                        ("Nitrofurantoína oral", True, "Correcto: no alcanza concentraciones terapéuticas en el parénquima renal y nunca debe usarse en pielonefritis o infección complicada."),
                        ("Ceftriaxona intravenosa", False, "Los betalactámicos como ceftriaxona son base segura y eficaz para pielonefritis en el embarazo."),
                        ("Cefotaxima intravenosa", False, "Cefalosporina de tercera generación segura en todos los trimestres."),
                        ("Ampicilina más gentamicina ajustada a función renal", False, "Es un esquema alternativo aceptado en obstetricia ajustando siempre la gentamicina por TFG."),
                    ],
                ),
                preg(
                    5,
                    "En el manejo activo del tercer periodo del parto frente al tratamiento de una hemorragia posparto por atonía uterina, ¿cuál esquema de oxitocina es correcto y seguro?",
                    [
                        ("20 UI en bolo IV directo en 5 segundos para lograr contracción inmediata", False, "Peligro letal: el bolo IV rápido desencadena hipotensión abrupta y colapso cardiovascular."),
                        ("10 UI IM en manejo activo preventivo; 20–40 UI diluidas en 1,000 mL de cristaloide en infusión IV para tratar HPP", True, "Exacto: sigue las guías OMS/FIGO y evita la vasodilatación aguda del bolo rápido."),
                        ("Usar exclusivamente en soluciones glucosadas al 50 % subcutáneas", False, "Vía y concentración incorrectas sin evidencia obstétrica."),
                        ("Evitar la oxitocina porque siempre cruza la placenta y cierra el conducto arterioso", False, "A esa etapa ya nació el feto y el efecto ductal pertenece a los AINE, no a la oxitocina."),
                    ],
                ),
                preg(
                    6,
                    "Una gestante de 13 semanas con hipertensión crónica estable requiere antihipertensivo seguro para todo el embarazo y profilaxis contra preeclampsia. ¿Cuál combinación se apega a las guías mexicanas vigentes?",
                    [
                        ("Enalapril 10 mg/día más ibuprofeno 400 mg/día", False, "Ambos causan toxicidad renal fetal grave (IECA contraindicados en todo el embarazo e ibuprofeno desde semana 20)."),
                        ("Amlodipino como primera línea sin aspirina", False, "Las decisiones vigentes indican labetalol primero (o nifedipino LP) sin amlodipino como base, además de AAS profiláctico."),
                        ("Labetalol (o nifedipino de liberación prolongada como alternativa) más ácido acetilsalicílico 150 mg por la noche hasta la semana 36", True, "Correcto: cumple tanto la pauta de HTA gestacional como la profilaxis de preeclampsia de GPC-IMSS-028-22 y FIGO."),
                        ("Losartán 50 mg/día más warfarina profiláctica", False, "Tanto los ARA-II como la warfarina están contraindicados en esta etapa."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál de los siguientes medicamentos anticoagulantes o antidiabéticos permanece confinado al compartimento materno sin cruzar de forma significativa la placenta?",
                    [
                        ("Warfarina sódica", False, "Cruza fácilmente la placenta y provoca embriopatía warfarínica en primer trimestre y hemorragia fetal."),
                        ("Enoxaparina (heparina de bajo peso molecular)", True, "Exacto: por su tamaño molecular y carga negativa no atraviesa la placenta, siendo el anticoagulante preferido en embarazo."),
                        ("Metotrexato", False, "Cruza con facilidad y es un teratógeno severo (abortivo)."),
                        ("Ácido valproico", False, "Atraviesa fácilmente y eleva mucho el riesgo de defectos del tubo neural y neurodesarrollo."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente con preeclampsia grave bajo infusión de sulfato de magnesio (2 g/h) desarrolla oliguria con diuresis de 18 mL/h y creatinina sérica de 1.5 mg/dL. ¿Cuál es la conducta inmediata más segura?",
                    [
                        ("Duplicar la infusión a 4 g/h para evitar convulsiones", False, "Provocaría paro respiratorio y asistolia por intoxicación severa de magnesio."),
                        ("Continuar igual porque el sulfato de magnesio se elimina exclusivamente por el hígado", False, "Falso: su depuración es casi exclusivamente renal."),
                        ("Cambiar de inmediato a tramadol intravenoso continuo", False, "El tramadol carece de efecto anticonvulsivo eclámptico."),
                        ("Reducir el mantenimiento a 1 g/h o suspenderlo, evaluando reflejo patelar, FR >=12/min y magnesio sérico (con gluconato de calcio disponible)", True, "Correcto: ante creatinina >1.1 mg/dL o diuresis <30 mL/h el ajuste previene toxicidad cardiopulmonar manteniendo vigilancia estricta."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Tres prescripciones obstétricas críticas en el mismo turno",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Inicias guardia y atiendes simultáneamente tres casos. Primero, una gestante de 25 semanas con hipertensión crónica estable tomando losartán desde antes del embarazo y dolor articular para el que compró naproxeno. ¿Qué ajuste realizas?",
                        "opciones": [
                            {"t": "Mantener losartán y naproxeno porque ya pasó el primer trimestre", "ok": False, "ir": "n1", "fb": "Doble riesgo fetotóxico grave: ARA-II induce falla renal fetal todo el embarazo y los AINE desde semana 20 causan oligohidramnios."},
                            {"t": "Suspender losartán y naproxeno de inmediato; cambiar antihipertensivo a labetalol (o nifedipino LP) y ofrecer paracetamol para el dolor", "ok": True, "ir": "n2", "fb": "Decisión impecable: proteges el riñón fetal y el volumen de líquido amniótico respetando la advertencia FDA 2020."},
                            {"t": "Cambiar únicamente a enalapril y duplicar la dosis de naproxeno", "ok": False, "ir": "n1", "fb": "Misma contraindicación renal de los IECA y mayor toxicidad ductal/renal del AINE."},
                        ],
                    },
                    "n2": {
                        "texto": "En la sala de expulsión ocurre atonía uterina tras un parto eutócico con pérdida de 550 mL. Ya se había aplicado 10 UI IM en el alumbramiento. La enfermera tiene lista una jeringa con 20 UI de oxitocina para pasar en bolo IV rápido. ¿Qué indicas?",
                        "opciones": [
                            {"t": "Diluir 20–40 UI de oxitocina en 1,000 mL de cristaloide en infusión IV controlada (nunca bolo IV rápido) y activar protocolo de hemorragia posparto", "ok": True, "ir": "n3", "fb": "Exacto: previenes colapso hemodinámico por vasodilatación aguda del bolo directo y tratas oportunamente la atonía."},
                            {"t": "Permitir el bolo rápido de 20 UI porque es la vía más veloz", "ok": False, "ir": "n2", "fb": "Riesgo alto de hipotensión súbita severa e isquemia miocárdica materna."},
                            {"t": "No usar oxitocina porque ya recibió 10 UI y esperar dos horas a que ceda solo", "ok": False, "ir": "n2", "fb": "Retrasar uterotónicos en hemorragia posparto dispara la mortalidad materna."},
                        ],
                    },
                    "n3": {
                        "texto": "Finalmente, una puérpera lactando exclusivamente a su bebé sano solicita tramadol porque «antes le quitaba el dolor de la cesárea». ¿Qué decides?",
                        "opciones": [
                            {"t": "Recetar tramadol cada 6 horas sin restricciones y pedir que suspenda la lactancia dos semanas", "ok": False, "ir": "n3", "fb": "Evitas tramadol innecesariamente pero destruyes la lactancia cuando existen analgésicos seguros."},
                            {"t": "Prescribir codeína en su lugar por ser «más suave»", "ok": False, "ir": "n3", "fb": "Codeína comparte exactamente la misma alerta FDA 2017 por metabolizadoras ultrarrápidas CYP2D6."},
                            {"t": "Evitar tramadol y codeína (FDA 2017), mantener lactancia materna y prescribir paracetamol + ibuprofeno en horario verificando compatibilidad en LactMed/e-lactancia", "ok": True, "ir": "fin", "fb": "Cierre perfecto del Bloque 1: prescripción racional, segura y basada en evidencia para la madre y su hijo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste con excelencia Ginecología y Obstetricia R1 Bloque 1: integraste anatomía quirúrgica, eje HHO, embriología y placentación, fisiología materna y farmacología segura en embarazo y lactancia.",
                    },
                },
            },
            "guias": [
                {"nombre": "FDA — Pregnancy and Lactation Labeling Final Rule (PLLR)", "anio": 2015, "url": "https://www.fda.gov/drugs/laws-acts-and-rules/pregnancy-and-lactation-labeling-final-rule"},
                {"nombre": "FDA — Avoiding NSAIDs in Pregnancy at 20 Weeks or Later (Drug Safety Communication)", "anio": 2020, "url": "https://www.fda.gov/drugs/drug-safety-and-availability/fda-recommendations-avoiding-use-nsaids-pregnancy-20-weeks-or-later-because-they-can-result-low"},
                {"nombre": "FDA — Codeine and Tramadol Restriction in Breastfeeding (Drug Safety Communication)", "anio": 2017, "url": "https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-restricts-use-prescription-codeine-pain-and-cough-medicines-and"},
                {"nombre": "NCBI — LactMed: Drugs and Lactation Database", "anio": 2025, "url": "https://www.ncbi.nlm.nih.gov/books/NBK501922/"},
                {"nombre": "WHO — Assessment of postpartum blood loss and treatment bundle for PPH", "anio": 2023, "url": "https://www.who.int/publications/i/item/9789240085398"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(1, build_lessons(), anio="R1")
