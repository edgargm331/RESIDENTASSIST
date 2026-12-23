"""Generador de Cirugía General R3 Bloque 6: Trauma Mayor, Cirugía Vascular y Torácica de Urgencia (Nivel R3).
Produce apps/study/galeria/cx-r3-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,850–2,100 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r3-b6-svg-trauma-vascular",
        "Trauma vascular abdominal y torácico mayor",
        "Zonas retroperitoneales I–III · Cattell-Braasch y Mattox · VCI, porta y aorta torácica",
        [
            (
                "Zonas I–III",
                "Reglas estrictas de exploración de hematomas retroperitoneales",
                "Zona I (central): explorar siempre. Zona II (lateral): explorar si penetrante, expansivo o pulsátil; selectivo en contuso. Zona III (pélvica): no explorar en contuso.",
            ),
            (
                "Exposición",
                "Cattell-Braasch (derecha) vs. Mattox (izquierda)",
                "Cattell-Braasch expone cava inferior, vena renal y aorta infrarrenal. Mattox expone aorta suprarrenal, tronco celíaco, arteria mesentérica superior y riñón izquierdo.",
            ),
            (
                "Cava y Porta",
                "Rafia lateral frente a ligadura de rescate en control de daños",
                "En cava infrarrenal in extremis es aceptable ligar; en suprarrenal evitar ligadura. En vena porta: Pringle, rafia lateral o ligadura de rescate si la arteria hepática está intacta.",
            ),
            (
                "Tórax Mayor",
                "Control proximal, TEVAR y shunts temporales",
                "En lesión contusa de istmo aórtico controlar impulso y valorar reparación endovascular. En subclavio o hilio inestable: control proximal/distal y shunt temporal.",
            ),
        ],
        nota="Nunca abras un hematoma pélvico zona III por trauma contuso sin control previo: perder el efecto de taponamiento desencadena hemorragia venosa incontrolable.",
    )
    write_clinical_svg(
        "cx-r3-b6-svg-trauma-cardiopulmonar",
        "Trauma cardiaco penetrante y pulmonar complejo",
        "Caja cardiaca · Taponamiento · Toracotomía vs. esternotomía · Cardiorrafia y tractotomía",
        [
            (
                "Caja Cardiaca",
                "Sospecha clínica y diagnóstico con POCUS sin esperar tríada de Beck",
                "Entre clavículas, líneas medioclaviculares y rebordes costales. POCUS subxifoideo detecta hemopericardio; la tríada de Beck completa aparece en menos de un tercio.",
            ),
            (
                "Vía de Abordaje",
                "Toracotomía anterolateral, clamshell y esternotomía media",
                "Toracotomía de reanimación en penetrante torácico con signos de vida; extensión clamshell ante lesión derecha. Esternotomía media en estable para corazón y grandes vasos.",
            ),
            (
                "Cardiorrafia",
                "Oclusión digital/Foley y puntos en U con parches sin ligar coronarias",
                "Pericardiotomía anterior al nervio frénico izquierdo. Colchonero horizontal con parches de teflón o pericardio, pasando bajo el lecho coronario si la herida lo bordea.",
            ),
            (
                "Pulmón Complejo",
                "Pinzamiento hiliar, tractotomía pulmonar y embolia aérea",
                "Torsión o pinza hiliar frenan sangrado masivo y embolia aérea. La tractotomía con engrapadora lineal expone y liga vasos/bronquios profundos preservando parénquima.",
            ),
        ],
        nota="El control inmediato del hilio pulmonar ante laceración broncovenosa grave evita hemorragia exanguinante y embolia aérea coronaria fatal bajo presión positiva.",
    )
    write_clinical_svg(
        "cx-r3-b6-svg-vascular-periferica",
        "Cirugía vascular periférica para el cirujano general",
        "Rutherford I–III · Fogarty y fasciotomía · Signos duros/ITB · Amputaciones y fístula AV",
        [
            (
                "Isquemia Aguda",
                "Las 6 P, Rutherford y heparina no fraccionada inmediata",
                "I viable, IIa marginalmente amenazada, IIb revascularización inmediata, III irreversible (amputación primaria). Iniciar heparina no fraccionada IV desde la sospecha.",
            ),
            (
                "Fogarty",
                "Embolectomía gentil, reflujo retrógrado y fasciotomía profiláctica",
                "Pasar balón desinflado distal al trombo e inflar sin lesionar la íntima. Indicar fasciotomía de 4 compartimentos ante isquemia prolongada, IIb o edema tenso.",
            ),
            (
                "Trauma Vascular",
                "Signos duros, índice tobillo-brazo <0.9 y shunt temporal",
                "Signos duros exigen exploración directa; blandos requieren índice tobillo-brazo y angiotomografía si <0.9. Shunt temporal en control de daños o fractura inestable.",
            ),
            (
                "Amputación y FAV",
                "Nivel por perfusión y regla de los 6 en accesos de hemodiálisis",
                "Cierre libre de tensión y conservar rodilla si viable. Fístula madura a 6 semanas: flujo >=600 mL/min, diámetro >=6 mm, profundidad <=6 mm; vigilar síndrome de robo.",
            ),
        ],
        nota="En isquemia irreversible Rutherford III revascularizar provoca rabdomiólisis e hiperkalemia letales; prioriza amputación primaria y protección renal.",
    )
    write_clinical_svg(
        "cx-r3-b6-svg-cirrotico-fragil",
        "Cirugía de emergencia en el cirrótico y anciano frágil",
        "Child-Pugh, MELD-Na y VOCAL-Penn · Hemostasia reequilibrada · CFS y proporcionalidad",
        [
            (
                "Riesgo en Cirrosis",
                "Estratificación con Child-Pugh, MELD-Na y VOCAL-Penn",
                "Child C y MELD >15 multiplican mortalidad. VOCAL-Penn integra tipo de cirugía, albúmina, plaquetas, bilirrubina, edad y carácter urgente con mejor calibración.",
            ),
            (
                "Portal y Ascitis",
                "Evitar exceso de NaCl, usar albúmina y cerrar hermético",
                "Várices umbilicales sangran con violencia. Drenar ascitis con albúmina (6–8 g/L si >5 L), evitar drenajes abdominales abiertos y vigilar fuga y peritonitis bacteriana.",
            ),
            (
                "Coagulación",
                "No guiarse solo por INR ni transfundir plasma profiláctico",
                "La hemostasia cirrótica está reequilibrada: el plasma sobrecarga presión portal. Corregir fibrinógeno (>=120–150 mg/dL) y plaquetas (>=50,000/µL) según TEG/ROTEM.",
            ),
            (
                "Anciano Frágil",
                "Escala clínica de fragilidad (CFS), delirium y proporcionalidad",
                "CFS >=5 define fragilidad y predice mortalidad mejor que la edad. Prevenir delirium, revertir anticoagulantes rápido y pactar objetivos acordes con valores del paciente.",
            ),
        ],
        nota="En colecistitis aguda Child C inestable la colecistostomía percutánea es puente seguro; en anciano frágil extremo evita laparotomías fútiles y prioriza confort.",
    )
    write_clinical_svg(
        "cx-r3-b6-svg-abdomen-hostil",
        "Reintervenciones abdominales y abdomen hostil",
        "Björck 1–4 · Ventana prohibida · Ingreso virgen · Enterólisis y peritonitis terciaria",
        [
            (
                "Björck 1–4",
                "Clasificación del abdomen abierto y concepto de abdomen congelado",
                "Grado 1 limpio/contaminado sin fijación; grado 2 adherencias en desarrollo; grado 3 abdomen congelado; grado 4 fístula enteroatmosférica de altísima morbimortalidad.",
            ),
            (
                "Momento Seguro",
                "Ventana temprana vs. tardía evitando la fase inflamatoria",
                "Seguro antes de 7–10 días o después de 6–12 semanas (6–12 meses si hostil grave). Solo violar la ventana prohibida por sepsis incontrolable, isquemia o fuga libre.",
            ),
            (
                "Ingreso y Enterólisis",
                "Acceso en zona virgen y reparación inmediata de enterotomías",
                "Entrar lejos de cicatriz previa bajo visión directa. Disección cortante sin energía térmica vecina; revisar todo el intestino y reparar al instante toda lesión serosa/transmural.",
            ),
            (
                "Peritonitis Terciaria",
                "Flora resistente, Candida y control dirigido sin lavados fútiles",
                "Persistencia >48 h tras control adecuado: evitar relaparotomías ciegas seriadas. Drenaje dirigido por TC, cobertura antimicrobiana/antifúngica y cierre fascial dinámico.",
            ),
        ],
        nota="Una enterotomía inadvertida no reparada durante la enterólisis es la causa principal de fístula enterocutánea, sepsis refractaria y muerte en el abdomen hostil.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b6-trauma-vascular-retroperitoneal",
            "numero": 1,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Trauma vascular abdominal y torácico mayor",
            "subtitulo": "Hematomas retroperitoneales zonas I–III, maniobras de Cattell-Braasch y Mattox, lesión de cava inferior, vena porta y grandes vasos torácicos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mapa quirúrgico retroperitoneal con zonas I, II y III, rotaciones viscerales mediales derecha e izquierda, control de cava, porta y aorta torácica",
            "preguntaInicial": "En una laparotomía por choque hemorrágico traumático descubres simultáneamente un hematoma central zona I expansivo y un hematoma pélvico zona III secundario a trauma contuso: ¿qué hematoma exploras primero, qué maniobra de rotación visceral empleas según el nivel y por qué abrir la zona III en trauma cerrado puede precipitar la muerte?",
            "resumen": {
                "intro": "El trauma vascular abdominal y torácico mayor concentra la mortalidad prevenible por exanguinación en trauma grave. Siguiendo ATLS 11.ª edición (xABCDE) y los algoritmos de la Western Trauma Association, el cirujano R3 debe decidir en segundos qué hematoma retroperitoneal explorar, ejecutar rotaciones viscerales mediales limpias y aplicar control de daños sobre cava inferior, vena porta y grandes vasos torácicos.",
                "secciones": [
                    {
                        "titulo": "Clasificación y exploración de hematomas retroperitoneales (zonas I–III)",
                        "rotulos": [
                            "Zona I central",
                            "Zona II lateral",
                            "Zona III pélvica",
                            "Excepción penetrante pélvica",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b6-svg-trauma-vascular",
                            "Algoritmo operatorio de trauma vascular mayor: zonas retroperitoneales, rotaciones viscerales mediales, cava, porta y aorta torácica.",
                        ),
                        "puntos": [
                            "La zona I ocupa la línea media desde el hiato aórtico hasta la bifurcación ilíaca, dividida en supramesocólica (aorta celíaca, tronco celíaco, mesentérica superior y cava retrohepática) e inframesocólica (aorta infrarrenal y cava inferior). Todo hematoma zona I, sea por trauma penetrante o contuso, debe explorarse siempre por el altísimo riesgo de lesión arterial mayor oculta, idealmente tras haber preparado el tórax y ambos muslos en el campo estéril para posible pinzamiento aórtico o toma de vena safena.",
                            "La zona II abarca ambos flancos retroperitoneales con riñones, hilios renales, uréteres y colon ascendente o descendente. En heridas penetrantes se explora de rutina salvo lesión renal periférica estudiada y estable; en trauma contuso el manejo es selectivo: solo se abre si el hematoma es expansivo, pulsátil o no contenido, pues la angioembolización preserva mejor el parénquima. Antes de abordar una zona II por vía lateral, conviene obtener control vascular temprano del pedículo renal medial si existe riesgo real de nefrectomía.",
                            "La zona III comprende el retroperitoneo pélvico y los vasos ilíacos. En trauma contuso jamás debe explorarse un hematoma pélvico no expansivo, porque romper el peritoneo elimina el efecto de taponamiento óseo-fascial y libera hemorragia venosa del plexo presacro con exanguinación masiva. Las fracturas de anillo pélvico en libro abierto multiplican el volumen pélvico disponible para albergar litros de sangre oculta sin que exista líquido libre abdominal.",
                            "Ante inestabilidad por fractura pélvica contusa se aplican estabilizador pélvico externo, protocolo de transfusión 1:1:1, empaquetamiento preperitoneal extraperitoneal, angioembolización arterial y, en choque refractario, balón endovascular de resucitación en zona aórtica III. En contraste, los hematomas zona III por trauma penetrante sí exigen exploración directa para descartar lesión ilíaca.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras una caída de seis metros un paciente presenta fractura pélvica en libro abierto, PA 68/40 mmHg, eFAST abdominal negativo y hematoma pélvico retroperitoneal en tomografía de control previa al deterioro. ¿Cuál es la secuencia salvadora correcta?",
                            "respuesta": "Aplicar fijación pélvica externa en el nivel de los trocánteres mayores, iniciar transfusión hemostática 1:1:1 con ácido tranexámico temprano, realizar empaquetamiento preperitoneal extraperitoneal sin abrir el retroperitoneo y coordinar angioembolización arterial o REBOA zona III si persiste el choque.",
                        },
                    },
                    {
                        "titulo": "Maniobra de Cattell-Braasch: rotación visceral medial derecha",
                        "rotulos": [
                            "Línea blanca de Toldt derecha",
                            "Kocher extendido",
                            "Estructuras expuestas",
                            "Precaución mesentérica",
                        ],
                        "puntos": [
                            "La maniobra de Cattell-Braasch consiste en incidir el peritoneo parietal sobre la línea blanca de Toldt derecha, desde el ciego hasta el ángulo hepático, liberando luego la raíz del mesenterio oblicuamente hacia el ángulo de Treitz. Todo el colon derecho e intestino delgado se repliegan con suavidad hacia el cuadrante superior izquierdo.",
                            "Asociar una maniobra de Kocher extendida libera la segunda y tercera porciones duodenales junto con la cabeza pancreática hacia la izquierda, descubriendo sin tensión el retroperitoneo inframesocólico completo y evitando desgarros venosos por tracción ciega.",
                            "Esta rotación proporciona exposición incomparable de la vena cava inferior infrahepática e infrarrenal, las venas gonadales, ambas venas renales, la aorta abdominal infrarrenal, la bifurcación ilíaca derecha y la porción distal de la vena mesentérica superior.",
                            "Protege el uréter derecho manteniéndolo pegado al retroperitoneo posterior, envuelve el intestino delgado en compresas tibias para impedir hipotermia y congestión venosa mesentérica, y evita maniobras bruscas sobre el tronco venoso gastrocólico de Henle que se desgarra fácilmente. Combinar Cattell-Braasch con la disección cuidadosa del plano de la arteria mesentérica superior permite identificar lesiones simultáneas de vasos ilíacos comunes derechos o de la vena mesentérica inferior; antes del cierre verifica que el colon derecho no quede rotado ni comprimido contra la línea de sutura.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparotomía por herida de proyectil en mesogastrio observas un gran hematoma zona I inframesocólico que levanta el mesenterio. ¿Qué rotación visceral ejecutas primero y por qué?",
                            "respuesta": "Ejecutas la maniobra de Cattell-Braasch con Kocher extendido, porque desplaza hacia la izquierda el colon derecho, intestino delgado y duodeno, exponiendo directamente la vena cava inferior infrarrenal, venas renales y aorta infrarrenal con control proximal seguro.",
                        },
                    },
                    {
                        "titulo": "Maniobra de Mattox: rotación visceral medial izquierda",
                        "rotulos": [
                            "Plano de disección izquierdo",
                            "Inclusión del riñón",
                            "Estructuras supramesocólicas",
                            "Riesgos técnicos críticos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Reanimación hemostática, perfusión tisular y control fisiológico del choque hemorrágico durante la exposición retroperitoneal mayor.",
                        ),
                        "puntos": [
                            "Para hematomas zona I supramesocólicos se realiza la maniobra de Mattox o rotación visceral medial izquierda. Se incide la línea blanca de Toldt izquierda y el ligamento esplenorenal, elevando colon descendente, bazo, cola pancreática y estómago hacia la línea media derecha.",
                            "En el Mattox clásico el plano corre detrás del riñón izquierdo (posterior a la fascia de Gerota), girando también el riñón para exponer toda la cara posterolateral de la aorta; en el Mattox modificado el riñón permanece en su fosa para disminuir sangrado cuando la lesión es más anterior. Verificar visualmente el uréter izquierdo durante la reposición visceral impide acodamientos tardíos o desvascularización por ligadura accidental.",
                            "Esta exposición alcanza el hiato aórtico diafragmático (donde se puede pinzar la aorta supracelíaca sin toracotomía), el tronco celíaco, los primeros centímetros de la arteria mesentérica superior, la arteria renal izquierda y la aorta hasta la bifurcación.",
                            "Sus lesiones iatrogénicas más frecuentes son el desgarro esplénico capsular (que puede obligar a esplenectomía de urgencia), la lesión de la cola pancreática y la tracción sobre el origen de la arteria renal izquierda. La disección debe realizarse bajo control manual con compresas amplias y buena iluminación. Antes de traccionar la aorta supracelíaca recuerda incidir parcialmente el pilar diafragmático izquierdo y separar con suavidad el esófago hacia la derecha para evitar una perforación esofágica inadvertida con la pinza vascular.",
                        ],
                    },
                    {
                        "titulo": "Trauma de vena cava inferior (VCI): rafia frente a ligadura",
                        "rotulos": [
                            "Control temporal compresivo",
                            "Cava infrarrenal in extremis",
                            "Cava suprarrenal",
                            "Cava retrohepática",
                        ],
                        "puntos": [
                            "El sangrado de vena cava inferior suele ser oscuro y masivo, aunque de baja presión; la maniobra inicial salvadora es compresión proximal y distal con torundas montadas (sponge sticks) o los dedos directamente sobre el defecto mientras anestesiología transfunde sangre caliente 1:1:1 y revierte la tríada letal. Cuando existe orificio posterior oculto en una herida transfixiante, es preferible ampliar la venotomía anterior y reparar la pared posterior desde adentro en vez de rotar bruscamente una cava desgarrada.",
                            "En heridas anteriores pequeñas de paciente estable se practica venorrafia lateral continua o con puntos separados de polipropileno 4-0 o 5-0, cuidando de no estenosar más del 50 % de la luz. Si hay acidosis, coagulopatía o hipotermia severas con lesión infrarrenal compleja, la ligadura de la vena cava inferior infrarrenal salva la vida. Evitar desbridar en exceso los bordes venosos permite conservar suficiente pared para un cierre lateral sin tensión ni necesidad de injertos sintéticos.",
                            "Tras ligar la VCI infrarrenal se indica elevación de miembros pélvicos, vendaje elástico graduado y vigilancia estrecha de síndrome compartimental en pantorrillas. En cambio, la ligadura suprarrenal debe evitarse salvo situación desesperada porque induce congestión renal bilateral aguda, necrosis tubular y altísima mortalidad. En lesiones yuxtarrenales o con pérdida parcial de pared venosa en paciente compensado, un parche venoso autólogo evita estenosis progresiva.",
                            "La VCI retrohepática y las venas suprahepáticas representan la lesión venosa abdominal más letal. Si el hematoma está contenido, no se diseca: se realiza empaquetamiento perihepático firme y maniobra de Pringle. Si el sangrado es libre se requiere exclusión vascular hepática total o derivación atriocava en manos muy experimentadas. El balón endovascular oclusor en cava inferior puede funcionar como puente temporal para detener la hemorragia mientras se logra control proximal y distal definitivo.",
                        ],
                    },
                    {
                        "titulo": "Lesión de vena porta y control de flujo en el hilio hepático",
                        "rotulos": [
                            "Maniobra de Pringle",
                            "Reparación primaria",
                            "Ligadura de rescate",
                            "Manejo posoperatorio crítico",
                        ],
                        "puntos": [
                            "El acceso al ligamento hepatoduodenal ante un hematoma o sangrado masivo del cuadrante superior derecho inicia con la maniobra de Pringle: pinzamiento atraumático de la arteria hepática propia y la vena porta a través del hiato de Winslow para identificar el origen arterial o venoso. Se documenta con rigor la hora de inicio buscando no superar 15–20 minutos continuos de isquemia caliente en hígado traumatizado, liberando periódicamente si la hemodinamia lo permite.",
                            "Cuando el paciente está fisiológicamente compensado y existe laceración lateral limpia, la prioridad absoluta es la venorrafia lateral con polipropileno 5-0 o 6-0 sin estenosis. En defectos amplios por arma de fuego se puede interponer injerto venoso autólogo si el paciente tolera una reparación definitiva. Si coexiste lesión asociada de la vía biliar extrahepática, primero asegura la hemostasia vascular y controla la bilis con drenaje externo para reparación definitiva diferida.",
                            "Ante paciente in extremis en choque refractario o sección porta compleja, la ligadura de la vena porta constituye una maniobra de rescate legítima en cirugía de control de daños, siempre que la arteria hepática propia permanezca permeable para perfundir al parénquima hepático y evitar necrosis masiva.",
                            "Después de ligar la porta sobreviene congestión esplácnica intensa con edema intestinal severo e hipertensión portal aguda; se impone reanimación restrictiva en cristaloides, dejar el abdomen abierto con cierre temporal y programar una segunda mirada en 24 a 48 horas para descartar isquemia mesentérica venosa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 29 años con herida por arma de fuego en hipocondrio derecho persiste con pH 7.08, temperatura 33.8 °C y lactato de 11 mmol/L tras transfusión masiva. Al liberar el ligamento hepatoduodenal encuentras sección casi total de la vena porta con arteria hepática intacta. ¿Cuál es la conducta correcta?",
                            "respuesta": "Ejecutar ligadura de la vena porta en control de daños, verificar hemostasia y perfusión arterial hepática, colocar cierre temporal abdominal y pasar a unidad de cuidados intensivos para corregir acidosis, hipotermia y coagulopatía antes de una segunda mirada en 24–48 horas.",
                        },
                    },
                    {
                        "titulo": "Lesión de grandes vasos torácicos y uso de shunts temporales",
                        "rotulos": [
                            "Lesión aórtica contusa",
                            "Clasificación y antiimpulso",
                            "Abordaje de vasos subclavios",
                            "Shunts intraluminales temporales",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b1-diseccion-aortica",
                            "Mecanismo de lesión aórtica torácica, estratificación anatómica del istmo y principios de terapia antiimpulso y reparación endovascular.",
                        ),
                        "puntos": [
                            "La lesión contusa de aorta torácica se produce por desaceleración brusca a nivel del istmo aórtico distal al origen de la subclavia izquierda. Según la Society for Vascular Surgery se divide en grado I (desgarro intimal: manejo médico), II (hematoma intramural), III (pseudoaneurisma) y IV (rotura libre). En pacientes politraumatizados con traumatismo craneoencefálico grave concomitante, se ajusta cuidadosamente la presión de perfusión evitando tanto hipotensión cerebral como picos hipertensivos.",
                            "En grados I–III estables se instaura de inmediato terapia antiimpulso con betabloqueadores IV (meta frecuencia cardiaca <100 lpm y presión sistólica 100–120 mmHg) para frenar la propagación hasta realizar reparación endovascular torácica (TEVAR), que en grados II y III suele completarse de forma urgente o diferida temprana.",
                            "Las lesiones penetrantes de troncos supraaórticos (innominado, carótida proximal, subclavia) exigen control proximal y distal rápido: esternotomía media con extensión cervical para innominado y subclavia derecha, o combinación supraclavicular/toracotomía y stents endovasculares híbridos para subclavia izquierda intratorácica. Durante la disección del opérculo torácico debe preservarse el nervio frénico, el vago y el plexo braquial evitando pinzamientos a ciegas en un campo inundado de sangre.",
                            "En cualquier lesión arterial mayor de tronco o extremidad proximal durante cirugía de control de daños, los shunts intraluminales temporales (Argyle o Sundt) restablecen el flujo mientras se reanima al paciente y se corrigen coagulopatía e hipotermia, postergando la reconstrucción definitiva hasta 12–24 horas después.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz de decisión para hematomas retroperitoneales traumáticos",
                    "columnas": ["Zona", "Límites / vasos clave", "Trauma penetrante", "Trauma contuso"],
                    "filas": [
                        ["Zona I supramesocólica", "Hiato aórtico, tronco celíaco, SMA proximal", "Explorar siempre (Mattox)", "Explorar siempre (Mattox)"],
                        ["Zona I inframesocólica", "Aorta infrarrenal y VCI infrarrenal", "Explorar siempre (Cattell-Braasch)", "Explorar siempre (Cattell-Braasch)"],
                        ["Zona II lateral", "Vasos renales, riñón y uréteres", "Explorar (salvo renal periférico estable)", "Selectivo: solo si expansivo o pulsátil"],
                        ["Zona III pélvica", "Vasos ilíacos y plexo venoso presacro", "Explorar para descartar lesión ilíaca", "No explorar: empaquetar y angioembolizar"],
                    ],
                },
                "banderas_rojas": [
                    "Abrir un hematoma pélvico zona III en trauma cerrado rompe el taponamiento retroperitoneal y desencadena exanguinación venosa presacra incontrolable.",
                    "Ligar la vena cava inferior suprarrenal fuera de un escenario extremo provoca hipertensión venosa renal bilateral, necrosis tubular y muerte.",
                    "Intentar disección prolongada para reconstruir una vena porta con pH <7.10 e hipotermia grave en vez de ligarla como rescate.",
                    "Explorar sin control proximal previo un hematoma retrohepático contenido, arriesgando hemorragia masiva de venas suprahepáticas.",
                    "Omitir terapia antiimpulso estricta en lesiones contusas aórticas grados II–III mientras se prepara la reparación endovascular torácica.",
                ],
                "perlas": [
                    "En ATLS 11.ª edición la secuencia xABCDE prioriza frenar la hemorragia exanguinante antes de la vía aérea.",
                    "Cattell-Braasch derecha expone cava inferior y aorta infrarrenal; Mattox izquierda expone aorta suprarrenal, celíaca y mesentérica superior.",
                    "En la vena cava infrarrenal, la ligadura es una maniobra aceptada de control de daños; obliga a vigilar síndrome compartimental en piernas.",
                    "La ligadura de vena porta es compatible con supervivencia si la arteria hepática está íntegra y se programa segunda mirada por edema esplácnico.",
                    "Un hematoma zona II contuso estable y no expansivo no se abre: la angiotomografía y angioembolización superan a la exploración ciega.",
                    "Los shunts intraluminales temporales convierten una catástrofe hemodinámica en una reconstrucción arterial reglada dentro de las 24 horas siguientes.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al primer tema del bloque seis de Cirugía General R3. Hoy nos enfocamos en trauma vascular abdominal y torácico mayor: las decisiones rápidas que separan la sobrevida de la exanguinación cuando abres un retroperitoneo a presión.",
                "puentes": [
                    "Empecemos delimitando con rigor las tres zonas retroperitoneales y cuándo la regla cambia radicalmente entre trauma penetrante y contuso.",
                    "Veamos paso a paso la maniobra de Cattell-Braasch para exponer la cava inferior y la aorta infrarrenal sin desgarrar el mesenterio.",
                    "Pasemos ahora al lado izquierdo con la maniobra de Mattox y su variante modificada para controlar la aorta suprarrenal y el tronco celíaco.",
                    "Revisemos cómo reparar o ligar la vena cava inferior según el nivel anatómico y la reserva fisiológica del paciente.",
                    "Abordemos ahora la vena porta, el papel inmediato de la maniobra de Pringle y las consecuencias esplácnicas de la ligadura de rescate.",
                    "Cerraremos subiendo al tórax para repasar la lesión contusa de aorta, el control de vasos subclavios y el uso de shunts temporales.",
                ],
                "cierre": "En trauma vascular mayor el enemigo no es solo la anatomía, sino la acidosis, la hipotermia y la coagulopatía. Elige bien qué hematoma abrir, expón con rotación visceral amplia y usa control de daños sin titubeo.",
            },
            "tarjetas": [
                card("¿Qué vasos principales definen la zona I supramesocólica y cuál es la regla obligatoria ante un hematoma a ese nivel?", "Aorta supracelíaca y suprarrenal, tronco celíaco, arteria mesentérica superior proximal y cava retrohepática; se explora siempre tanto en trauma penetrante como contuso."),
                card("¿Cuál es la conducta quirúrgica correcta frente a un hematoma retroperitoneal zona III estable por trauma contuso?", "No explorar; preservar el taponamiento retroperitoneal, aplicar fijación pélvica, empaquetamiento preperitoneal y angioembolización selectiva."),
                card("¿En qué escenarios se indica explorar un hematoma retroperitoneal zona II por trauma contuso?", "Únicamente cuando es expansivo, pulsátil o no contenido; si permanece estable, el manejo es selectivo con angiotomografía y angioembolización."),
                card("¿Qué estructuras expone primariamente la maniobra de Cattell-Braasch con Kocher extendido?", "Vena cava inferior infrahepática e infrarrenal, venas renales, aorta abdominal infrarrenal y vasos ilíacos derechos."),
                card("¿Qué diferencia anatómicamente el Mattox clásico del Mattox modificado?", "El Mattox clásico rota también el riñón izquierdo detrás de la fascia de Gerota para ver la cara posterior de la aorta; el modificado deja el riñón en su fosa."),
                card("¿En qué segmento de la vena cava inferior es aceptable la ligadura durante cirugía de control de daños?", "En la vena cava inferior infrarrenal; exige vigilancia posoperatoria de edema severo y síndrome compartimental en miembros pélvicos."),
                card("¿Qué condición arterial hepática es indispensable para tolerar una ligadura de rescate de la vena porta?", "La permeabilidad intacta de la arteria hepática propia para sostener la perfusión del parénquima hepático."),
                card("¿Cuál es la primera maniobra de control rápido ante hemorragia activa del ligamento hepatoduodenal?", "La maniobra de Pringle: pinzamiento atraumático de arteria hepática y vena porta a través del hiato de Winslow."),
                card("¿Cuál es la localización más frecuente de la lesión contusa de aorta torácica y sus metas de terapia antiimpulso?", "El istmo aórtico distal a la arteria subclavia izquierda; metas de frecuencia cardiaca <100 lpm y presión sistólica de 100–120 mmHg."),
                card("¿Qué grado de la Society for Vascular Surgery en lesión aórtica contusa suele manejarse de forma conservadora con betabloqueo?", "El grado I (desgarro intimal aislado sin hematoma intramural, pseudoaneurisma ni rotura)."),
                card("¿Qué complicaciones esplácnicas obligan a segunda mirada tras ligar la vena porta en un paciente in extremis?", "Hipertensión portal aguda, edema intestinal masivo, riesgo de isquemia mesentérica venosa y síndrome compartimental abdominal."),
                card("¿Cuál es la utilidad estratégica de un shunt vascular intraluminal temporal en trauma vascular mayor?", "Restablecer la perfusión distal durante control de daños mientras se corrige la tríada letal, posponiendo el injerto definitivo 12–24 horas."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 38 años sufre accidente vehicular frontal con fractura pélvica en libro abierto y presión arterial de 74/42 mmHg. Durante laparotomía de urgencia encuentras un hematoma pélvico zona III extenso sin expansión rápida ni sangrado arterial libre hacia cavidad peritoneal, con lavado abdominal negativo en hígado y bazo. ¿Cuál es la conducta correcta?",
                    [
                        "Incidir el peritoneo pélvico para disecar y ligar las venas presacras bilaterales bajo visión directa",
                        "Mantener cerrado el retroperitoneo pélvico, realizar empaquetamiento preperitoneal extraperitoneal, colocar fijación pélvica y trasladar a angioembolización",
                        "Pinzar la aorta infrarrenal durante 90 minutos y retirar el fijador pélvico",
                        "Cerrar la pared abdominal y observar con cristaloides hasta normalizar hemoglobina",
                    ],
                    1,
                    "En trauma contuso jamás debe abrirse un hematoma zona III: se pierde el efecto de taponamiento y la hemorragia venosa presacra resulta incontrolable. El empaquetamiento preperitoneal y la angioembolización son el estándar.",
                ),
                preg(
                    "Durante la exploración de una herida por arma de fuego en epigastrio identificas un hematoma pulsátil en zona I supramesocólica que desplaza el páncreas hacia adelante. ¿Qué maniobra ofrece la mejor exposición de la aorta supracelíaca, el tronco celíaco y la arteria mesentérica superior proximal?",
                    [
                        "Maniobra de Mattox (rotación visceral medial izquierda desde línea de Toldt izquierda y ligamento esplenorenal)",
                        "Incisión de McBurney ampliada con movilización cecal exclusiva",
                        "Maniobra de Kocher aislada sin movilizar el colon",
                        "Apertura del ligamento gastrohepático únicamente sin control aórtico proximal",
                    ],
                    0,
                    "La maniobra de Mattox eleva bazo, cola de páncreas, estómago y colon izquierdo hacia la derecha, exponiendo ampliamente el hiato aórtico, tronco celíaco y arteria mesentérica superior proximal.",
                ),
                preg(
                    "Una paciente de 26 años recibe herida por proyectil en fosa iliaca derecha y mesogastrio. En laparotomía se observa lesión lacerante extensa de la vena cava inferior infrarrenal. Tiene temperatura de 34.1 °C, pH de 7.09, INR de 2.4 y requiere norepinefrina en aumento. ¿Cuál es la opción más apropiada?",
                    [
                        "Interponer un injerto protésico de Dacron con anastomosis término-terminal",
                        "Realizar venorrafia compleja con parche de pericardio bovino durante 90 minutos",
                        "Ligar la vena cava inferior infrarrenal, completar control de daños y vigilar síndrome compartimental en extremidades inferiores",
                        "Colocar un filtro de cava definitivo por vía yugular antes de controlar la hemorragia",
                    ],
                    2,
                    "En un paciente in extremis la ligadura de la vena cava inferior infrarrenal es una decisión salvadora de control de daños; posteriormente se elevan piernas y se vigila edema o síndrome compartimental.",
                ),
                preg(
                    "Durante una laparotomía por arma blanca en hipocondrio derecho encuentras sangrado venoso oscuro intenso desde el ligamento hepatoduodenal. ¿Qué secuencia inicial asegura control hemostático e identificación anatómica segura?",
                    [
                        "Electrocoagulación masiva a ciegas sobre el borde libre del epiplón menor",
                        "Hepatectomía derecha anatómica inmediata antes de explorar el hilio",
                        "Empaquetamiento exclusivo del saco de Douglas y cierre fascial definitivo",
                        "Maniobra de Pringle (pinzamiento atraumático del ligamento hepatoduodenal) para definir si sangra la porta, arteria hepática o colédoco",
                    ],
                    3,
                    "La maniobra de Pringle detiene temporalmente el flujo hepático aferente y permite inspeccionar con claridad la vena porta y la arteria hepática sin lesionar el colédoco.",
                ),
                preg(
                    "Un varón de 31 años ingresa in extremis con herida por bala transfixiante de vena porta con arteria hepática propia íntegra. Tras ligadura de rescate de la porta en control de daños, ¿qué evolución esplácnica obligas a anticipar?",
                    [
                        "Isquemia esplácnica venosa y edema intestinal masivo que exigen abdomen abierto y segunda mirada en 24–48 horas",
                        "Cierre fascial primario definitivo a tensión sin vigilancia de presión intraabdominal",
                        "Infusión liberal de 8 litros de solución salina 0.9 % para mantener presión venosa central alta",
                        "Alta temprana de UCI a las 12 horas si el gasto urinario supera 0.5 mL/kg/h",
                    ],
                    0,
                    "La ligadura portal causa hipertensión portal aguda y congestión venosa intestinal severa; dejar el abdomen abierto y reexplorar en 24–48 horas previene necrosis no detectada y síndrome compartimental.",
                ),
                preg(
                    "Un motociclista de 45 años estable hemodinámicamente tras desaceleración súbita muestra en angiotomografía un pseudoaneurisma de 2.5 cm en el istmo aórtico torácico sin hemotórax expansivo (grado III SVS). ¿Cuál es el manejo inmediato más adecuado?",
                    [
                        "Alta con analgésicos y repetición de radiografía en seis meses",
                        "Terapia antiimpulso con betabloqueador IV (FC <100 lpm, PAS 100–120 mmHg) y reparación endovascular torácica (TEVAR)",
                        "Toracotomía izquierda emergente para clamp aórtico sin control de presión",
                        "Reanimación con bolos repetidos de cristaloides buscando PAS >150 mmHg",
                    ],
                    1,
                    "Las lesiones aórticas contusas grado III requieren control estricto de impulso y reparación endovascular torácica (TEVAR), que ofrece menor morbimortalidad que la reparación abierta.",
                ),
                preg(
                    "En una herida por proyectil que lesiona la arteria subclavia derecha proximal en un paciente con acidosis metabólica severa y coagulopatía, ¿cuál es la estrategia de control de daños más eficaz?",
                    [
                        "Ligadura obligatoria inmediata de la carótida común derecha para disminuir presión",
                        "Reconstrucción definitiva inmediata con doble puente de vena safena de 4 horas",
                        "Colocación de shunt vascular intraluminal temporal para preservar perfusión y cierre abreviado para reanimación en UCI",
                        "Colocar un torniquete torácico sobre ambas clavículas y esperar 24 horas",
                    ],
                    2,
                    "Los shunts intraluminales temporales restablecen rápidamente la perfusión en control de daños, evitando isquemia distal y permitiendo estabilizar al paciente antes de la reparación definitiva.",
                ),
                preg(
                    "¿En qué situación debe evitarse la maniobra de Mattox clásica completa y preferir un plano modificado que preserve el riñón izquierdo en su fosa?",
                    [
                        "Siempre que exista fractura aislada de clavícula derecha",
                        "Cuando se necesita exponer únicamente la arteria ilíaca externa derecha",
                        "En todo hematoma pélvico zona III por trauma contuso sin lesión abdominal",
                        "Cuando la lesión se limita a la cara anterior de la aorta abdominal y se desea reducir el riesgo de desgarro renal o de la vena renal izquierda",
                    ],
                    3,
                    "El Mattox modificado deja el riñón izquierdo atrás en su lecho cuando no es indispensable exponer la cara posterolateral de la aorta, reduciendo riesgo de lesión renal iatrogénica.",
                ),
            ],
            "caso": {
                "titulo": "Laparotomía de control de daños en trauma penetrante retroperitoneal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes un paciente de 27 años con herida por proyectil en región periumbilical izquierda, PA 76/40 mmHg, FC 136 lpm. Abres laparotomía media xifopúbica, empaquetas los cuatro cuadrantes y encuentras un gran hematoma zona I inframesocólico expansivo. ¿Cuál es tu siguiente decisión?",
                        "opciones": [
                            {"t": "Ejecutar maniobra de Cattell-Braasch con Kocher extendido para exponer cava inferior y aorta infrarrenal", "ok": True, "ir": "n2", "fb": "Excelente: la zona I se explora siempre, y Cattell-Braasch brinda la mejor exposición inframesocólica controlada."},
                            {"t": "Cerrar el abdomen sin explorar el hematoma para solicitar tomografía contrastada", "ok": False, "ir": "n1", "fb": "Error crítico: un hematoma zona I expansivo con inestabilidad exige exploración inmediata, no traslado a tomografía."},
                            {"t": "Realizar nefrectomía derecha profiláctica antes de visualizar el hematoma central", "ok": False, "ir": "n1", "fb": "Conducta injustificada que consume tiempo y sacrifica un riñón sano."},
                        ],
                    },
                    "n2": {
                        "texto": "Con compresión proximal y distal expones una laceración irregular de 2.5 cm en la cara posterolateral de la vena cava inferior infrarrenal. Anestesia reporta temperatura 34.0 °C, pH 7.06, lactato 10.8 mmol/L y coagulopatía difusa. ¿Qué conducta priorizas?",
                        "opciones": [
                            {"t": "Construir un parche venoso complejo con vena safena contralateral bajo pinzamiento prolongado", "ok": False, "ir": "n2", "fb": "Inadecuado en plena tríada letal: prolongar la cirugía incrementa exponencialmente la mortalidad."},
                            {"t": "Practicar ligadura de la vena cava inferior infrarrenal, verificar hemostasia y dejar cierre temporal abdominal", "ok": True, "ir": "n3", "fb": "Decisión madura R3: la ligadura infrarrenal en control de daños detiene la hemorragia y preserva la vida."},
                            {"t": "Administrar grandes volúmenes de solución salina fría para diluir el lactato", "ok": False, "ir": "n2", "fb": "La solución salina fría agrava la hipotermia, la acidosis hiperclorémica y la coagulopatía dilucional."},
                        ],
                    },
                    "n3": {
                        "texto": "El sangrado se controla y trasladas al paciente a UCI para reanimación térmica y hemostática 1:1:1. Al día siguiente las piernas presentan edema tenso moderado. ¿Qué complicación específica debes vigilar activamente tras ligar la VCI infrarrenal?",
                        "opciones": [
                            {"t": "Síndrome compartimental de extremidades inferiores (manteniendo elevación, compresión graduada y revisión clínica seriada)", "ok": True, "ir": "fin", "fb": "Correcto: el retorno venoso agudamente bloqueado predispone a edema tenso y síndrome compartimental; la vigilancia evita necrosis muscular."},
                            {"t": "Fístula broncopleural espontánea contralateral", "ok": False, "ir": "n3", "fb": "No guarda relación fisiopatológica con la ligadura de vena cava inferior infrarrenal."},
                            {"t": "Vólvulo gástrico por deslizamiento hiatal agudo", "ok": False, "ir": "n3", "fb": "Sin relación con la ligadura cava infrarrenal; el foco vascular crítico es el compartimento de las piernas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Integraste la exploración obligatoria de la zona I mediante Cattell-Braasch, la ligadura infrarrenal salvadora de la vena cava inferior y la vigilancia posoperatoria del síndrome compartimental.",
                    },
                },
            },
            "guias": [
                {"nombre": "WTA — Critical Decisions in Trauma: Management of Abdominal Vascular Trauma", "anio": 2015, "url": "https://doi.org/10.1097/TA.0000000000000869"},
                {"nombre": "WSES — Pelvic Trauma: Classification and Guidelines", "anio": 2017, "url": "https://doi.org/10.1186/s13017-017-0117-6"},
                {"nombre": "WSES — Liver Trauma: 2020 Guidelines", "anio": 2020, "url": "https://doi.org/10.1186/s13017-020-00302-7"},
                {"nombre": "WSES–AAST — Thoracic Trauma Guidelines", "anio": 2025, "url": "https://doi.org/10.1186/s13017-025-00651-1"},
                {"nombre": "ACS — Advanced Trauma Life Support (ATLS), 11th Edition", "anio": 2025, "url": "https://www.facs.org"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b6-trauma-cardiaco-pulmonar",
            "numero": 2,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Trauma cardiaco penetrante y pulmonar complejo",
            "subtitulo": "Caja cardiaca, taponamiento, toracotomía de reanimación vs. esternotomía media, cardiorrafia, tractotomía pulmonar y prevención de embolia aérea",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Esquema de caja cardiaca, toracotomía anterolateral izquierda versus esternotomía media, cardiorrafia con parches y tractotomía pulmonar con engrapadora lineal",
            "preguntaInicial": "Un joven llega con herida por arma blanca en cuarto espacio intercostal izquierdo sobre la línea medioclavicular, presión de 72/48 mmHg y pulso filiforme sin ingurgitación yugular visible: ¿por qué no debes descartar taponamiento por faltar la tríada de Beck y cómo decides entre toracotomía de reanimación, clamshell o esternotomía media?",
            "resumen": {
                "intro": "Menos de una cuarta parte de las víctimas de trauma cardiaco penetrante llegan vivas al hospital, pero entre quienes conservan signos de vida el diagnóstico inmediato y una reparación limpia permiten supervivencias sobresalientes. Este tema integra la anatomía de la caja cardiaca, la selección precisa de la incisión torácica, la técnica segura de cardiorrafia, la tractotomía pulmonar y la profilaxis de embolia aérea.",
                "secciones": [
                    {
                        "titulo": "Anatomía de la caja cardiaca y diagnóstico de taponamiento",
                        "rotulos": [
                            "Límites anatómicos",
                            "Fisiopatología del taponamiento",
                            "Limitaciones de la tríada de Beck",
                            "POCUS y ventana pericárdica",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b6-svg-trauma-cardiopulmonar",
                            "Guía visual de trauma cardiaco y pulmonar complejo: caja cardiaca, abordajes quirúrgicos, cardiorrafia, tractotomía y control hiliar.",
                        ),
                        "puntos": [
                            "La caja cardiaca o zona de peligro de Sauer se extiende desde las clavículas arriba hasta el reborde costal inferior y xifoides abajo, delimitada lateralmente por ambas líneas medioclaviculares. Toda herida penetrante en ese rectángulo —y cualquier trayectoria transmediastinal, dorsal paravertebral o epigástrica alta— obliga a descartar lesión cardiaca. Conviene desnudar por completo al paciente y girar en bloque para explorar axilas, surco submamario y dorso buscando orificios ocultos pequeños causados por armas punzocortantes delgadas.",
                            "El pericardio fibroso es inextensible: bastan 100 a 200 mL de hemopericardio agudo para elevar la presión intrapericárdica por encima de la presión diastólica ventricular derecha, impidiendo el llenado y precipitando choque obstructivo grave seguido de paro cardiaco en actividad eléctrica sin pulso. Inicialmente la taquicardia compensadora sostiene el gasto cardiaco, pero una vez superado el punto de descompensación el colapso hemodinámico sobreviene en segundos sin aviso previo.",
                            "No dependas de la tríada clásica de Beck (hipotensión, ingurgitación yugular y ruidos cardiacos velados), pues solo coincide completa en menos de 10–30 % de los traumatizados. La hipovolemia concomitante borra la ingurgitación yugular y el ruido ambiente impide auscultar tonos apagados. Otros signos clásicos como el pulso paradójico o el signo de Kussmaul exigen tiempo y tranquilidad rara vez disponibles en una sala de choque saturada.",
                            "El ultrasonido en el punto de atención (POCUS/eFAST) subxifoideo o paraesternal diagnostica hemopericardio en segundos con precisión superior al 95 %. Un hemotórax izquierdo masivo puede descomprimir el pericardio y dar falso negativo; si el paciente permanece estable con duda clínica se realiza ventana pericárdica subxifoidea en quirófano.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa una víctima de herida por arma blanca en tercer espacio intercostal izquierdo sobre línea medioclavicular con PA 96/62 mmHg, FC 118 lpm y gran hemotórax izquierdo ipsilateral. El POCUS subxifoideo inicial muestra escaso líquido pericárdico. ¿Descartas lesión cardiaca?",
                            "respuesta": "No. Un hemotórax izquierdo masivo puede descomprimir la sangre pericárdica hacia la cavidad pleural y generar un falso negativo en el POCUS. Debes vigilar el gasto de la sonda pleural, repetir ultrasonido tras drenar el hemotórax y mantener listo el acceso quirúrgico (esternotomía o ventana pericárdica) si persiste sospecha o inestabilidad.",
                        },
                    },
                    {
                        "titulo": "Toracotomía de reanimación vs. esternotomía media y clamshell",
                        "rotulos": [
                            "Indicaciones de EDT (WTA/EAST)",
                            "Toracotomía anterolateral izquierda",
                            "Extensión clamshell",
                            "Esternotomía media en estable",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b1-miocardiopatia-taponamiento",
                            "Fisiopatología del llenado diastólico restringido y hallazgos ecocardiográficos clave del taponamiento cardiaco agudo.",
                        ),
                        "puntos": [
                            "De acuerdo con la Western Trauma Association (2024) y EAST (2015), la toracotomía de reanimación en sala de urgencias se indica principalmente en trauma penetrante torácico con signos de vida (actividad eléctrica organizada, pupilas reactivas, esfuerzo respiratorio o movimiento) o paro presenciado menor de 15 minutos. En trauma contuso solo se justifica ante signos de vida recientes (<10 minutos de RCP).",
                            "El abordaje de urgencia clásico es la toracotomía anterolateral izquierda en el cuarto o quinto espacio intercostal (borde inferior del pectoral mayor), empleando separador de Finochietto con cremallera hacia el dorso. Permite abrir el pericardio, masajear el corazón y pinzar la aorta torácica descendente. Al aplicar la pinza aórtica supradiafragmática conviene deslizar el pulmón izquierdo hacia adelante e identificar el esófago con la sonda nasogástrica palpada para evitar incluirlo dentro del clamp.",
                            "Cuando se requiere exponer la aurícula derecha, los grandes vasos mediastinales o un hilio pulmonar derecho sangrante, la incisión se extiende transversalmente a través del esternón con sierra de Gigli o cizalla hacia el lado derecho (toracotomía bilateral tipo clamshell), ligando siempre ambas arterias mamarias internas una vez recuperada la presión. Aunque ofrece exposición panorámica incomparable en segundos, exige cierre esternal meticuloso con alambre o placas una vez superado el choque.",
                            "En el paciente estable o respondedor que llega directamente al quirófano con sospecha de lesión cardiaca o mediastinal anterior, la esternotomía media ofrece la exposición más anatómica y ergonómica de las cuatro cavidades, la aorta ascendente y la vena cava superior; solo limita el acceso posterior izquierdo. Por esta razón resulta prudente mantener preparada también la región lateral izquierda por si aparece sangrado pulmonar posterior inesperado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega un paciente con herida por arma blanca en quinto espacio intercostal derecho paraesternal, pulso débil (PA 85/55 mmHg tras 500 mL de sangre tibia) y POCUS positivo para derrame pericárdico moderado. ¿Qué incisión planeas en quirófano?",
                            "respuesta": "Esternotomía media en quirófano, porque el paciente está lo bastante compensado para traslado inmediato y la esternotomía brinda exposición directa y superior del ventrículo y aurícula derechos, aorta ascendente y grandes vasos mediastinales.",
                        },
                    },
                    {
                        "titulo": "Técnica de cardiorrafia y protección de arterias coronarias",
                        "rotulos": [
                            "Pericardiotomía segura",
                            "Oclusión digital y Foley",
                            "Sutura con parches",
                            "Cuidado coronario y pared posterior",
                        ],
                        "puntos": [
                            "Al exponer el pericardio se identifica el nervio frénico izquierdo y se abre el saco longitudinalmente por delante y paralelo al nervio, evacuando los coágulos con la mano para restablecer de inmediato el retorno venoso ventricular. Cuando existe fibrilación ventricular o asistolia tras descomprimir el pericardio, se inicia masaje cardiaco bimanual interno a dos manos evitando perforar la pared ventricular derecha con la punta de los dedos.",
                            "El control temporal de una laceración ventricular se realiza con presión digital suave (nunca introducir el dedo con fuerza hacia la cavidad) o mediante sonda Foley de 16–18 Fr inflada delicadamente y ocluida. Para el cierre definitivo rápido se emplean suturas en colchonero horizontal (en U) con polipropileno 2-0 o 3-0. Recuerda mantener una tracción mínima sobre la Foley para no desgarrar ni ampliar una herida atrial o ventricular delgada.",
                            "Utilizar parches (pledgets) de teflón o pericardio autólogo distribuye la tensión y evita que la sutura desgarre el miocardio friable edematoso, sobre todo en ventrículo derecho y aurículas. En una urgencia extrema de sala de urgencias, grapas cutáneas anchas sirven como puente temporal hasta el quirófano. En heridas de aurícula derecha o vena cava superior suele bastar el control con pinza vascular curva atraumática tipo Satinsky seguido de sutura continua fina.",
                            "Si la herida bordea una arteria coronaria mayor —en especial la descendente anterior—, la aguja debe pasar profunda por debajo del lecho vascular coronario sin rodear ni ligar el vaso, evitando infarto masivo y fibrilación ventricular. Antes de cerrar revisa la cara posterior del corazón elevándolo gradualmente para descartar orificio de salida. Si tras la cardiorrafia el corazón no se deja cerrar dentro del pericardio edematoso, se deja parcialmente abierto o se cubre con malla holgada para evitar taponamiento posoperatorio.",
                        ],
                    },
                    {
                        "titulo": "Control de hemorragia pulmonar masiva: pinzamiento y torsión hiliar",
                        "rotulos": [
                            "Criterio de toracotomía pulmonar",
                            "Liberación del ligamento inferior",
                            "Pinzamiento hiliar en bloque",
                            "Torsión pulmonar de 180°",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-derrame-toracocentesis",
                            "Anatomía pleural y criterios iniciales de descompresión torácica antes de escalar al control quirúrgico de hemorragia intratorácica masiva.",
                        ),
                        "puntos": [
                            "Solo 10–15 % de los traumatismos torácicos requieren intervención abierta, habitualmente por gasto inicial de sonda pleural >1,500 mL o sangrado continuo >200–250 mL/h durante 2–4 horas con inestabilidad hemodinámica o fuga aérea masiva. Antes de abrir el tórax recuerda confirmar la posición adecuada de la sonda pleural y corregir una posible lesión intercostal sangrante o un hemotórax retenido por coágulos.",
                            "Ante sangrado pulmonar catastrófico el primer gesto es seccionar el ligamento pulmonar inferior hasta alcanzar el borde inferior de la vena pulmonar inferior, permitiendo movilizar todo el pulmón y ganar control proximal inmediato sobre los elementos del hilio.",
                            "El pinzamiento temporal del hilio pulmonar en bloque con una pinza vascular curva larga (tipo Satinsky o DeBakey) o entre los dedos del asistente detiene al instante el sangrado y corta la entrada de aire hacia la circulación venosa pulmonar; recuerda reevaluar la estabilidad cardiaca porque eleva la poscarga del ventrículo derecho.",
                            "Una alternativa rapidísima en trauma extremo es la torsión pulmonar de 180 grados alrededor del eje hiliar tras seccionar el ligamento pulmonar inferior, logrando oclusión transitoria de arteria, vena y bronquio mientras se prepara el equipo para reparación o tractotomía definitiva. Esta maniobra reduce pérdidas hemáticas drásticamente cuando no hay pinzas vasculares largas disponibles de inmediato en la sala de urgencias.",
                        ],
                    },
                    {
                        "titulo": "Tractotomía pulmonar y resecciones pulmonares de rescate",
                        "rotulos": [
                            "Principio preservador de parénquima",
                            "Técnica de tractotomía lineal",
                            "Hemostasia y aerostasia selectiva",
                            "Neumonectomía de rescate",
                        ],
                        "puntos": [
                            "Las resecciones anatómicas mayores multiplican la mortalidad en trauma; por ello, la tractotomía pulmonar (técnica de Asensio) se convirtió en la herramienta de elección para lesiones penetrantes profundas del parénquima sin daño hiliar central. Frente a la antigua neumonorrafia superficial que cerraba el orificio externo dejando un hematoma profundo a tensión, la tractotomía evita falsos aneurismas intraparenquimatosos y abscesos pulmonares tardíos.",
                            "Se pasa suavemente una rama de engrapadora lineal cortante (GIA 60–80 mm) a través del trayecto entre los orificios de entrada y salida, cerrando y disparando la herramienta para 'destapar' el techo del túnel parenquimatoso con mínima pérdida sanguínea.",
                            "Una vez expuesto el interior del trayecto, se ligan individualmente con polipropileno o material absorbible trenzado cada vaso pulmonar sangrante y cada fuga bronquial visible, dejando el túnel abierto o cerrando solo parcialmente si el riesgo de hematoma o absceso es bajo.",
                            "Cuando existe lesión hiliar central irrecuperable, destrucción lobar o hemorragia incoercible se recurre a resección en cuña rápida, lobectomía o —último recurso— neumonectomía traumática. Esta última alcanza mortalidades de 50–80 % por falla aguda del ventrículo derecho, hipertensión pulmonar y síndrome de dificultad respiratoria aguda. Cuando se realiza de rescate, limitar la administración excesiva de cristaloides y ventilar con estrategia protectora disminuyen parcialmente el edema pulmonar contralateral.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una toracotomía por herida por arma de fuego transfixiante del lóbulo inferior izquierdo con sangrado activo profundo pero hilio intacto, ¿por qué prefieres tractotomía pulmonar antes que lobectomía o neumonectomía?",
                            "respuesta": "Porque la tractotomía abre rápidamente el trayecto con engrapadora lineal permitiendo ligadura directa de vasos y bronquios profundos, preservando parénquima sano y evitando la elevadísima mortalidad por falla ventricular derecha de una resección mayor.",
                        },
                    },
                    {
                        "titulo": "Prevención y manejo intraoperatorio de la embolia aérea sistémica",
                        "rotulos": [
                            "Fístula broncovenosa",
                            "Colapso súbito y sospecha",
                            "Medidas preventivas inmediatas",
                            "Desaireación ventricular y coronaria",
                        ],
                        "puntos": [
                            "La embolia aérea sistémica es una complicación catastrófica y subdiagnosticada de las lesiones pulmonares penetrantes y contusas graves. La ventilación con presión positiva fuerza aire alveolar desde bronquiolos rotos directamente hacia venas pulmonares laceradas de baja presión. Este gradiente inverso aumenta bruscamente durante inspiraciones forzadas y reclutamientos alveolares, por lo que una presión pico excesiva puede detonar paro cardiaco inmediato.",
                            "Se manifiesta con colapso hemodinámico brusco justo al intubar o iniciar ventilación mecánica, hemoptisis súbita, arritmias ventriculares, signos neurológicos focales o visualización directa de burbujas dentro de las arterias coronarias durante la toracotomía.",
                            "La prevención se basa en el pinzamiento inmediato del hilio pulmonar lesionado, la disminución de presiones inspiratorias pico y la ventilación pulmonar selectiva del pulmón sano mediante tubo de doble luz o avanzando el tubo endotraqueal hacia el bronquio contralateral.",
                            "Si se confirma embolia aérea aguda durante la cirugía, se coloca al paciente en posición de Trendelenburg (para dirigir burbujas lejos de los vasos cerebrales), se masajea el corazón y se aspira aire con aguja gruesa desde el ápice del ventrículo izquierdo y la raíz aórtica antes de retirar el pinzamiento hiliar. Al finalizar cualquier toracotomía traumática se colocan sondas pleurales amplias conectadas a succión continua, se controla rigurosamente la hipotermia con calentamiento activo y se inicia analgesia multimodal regional para prevenir atelectasia y falla respiratoria.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de abordajes quirúrgicos en trauma cardiaco y pulmonar",
                    "columnas": ["Abordaje", "Escenario ideal", "Exposición principal", "Limitación relevante"],
                    "filas": [
                        ["Toracotomía anterolateral izquierda", "EDT en sala de urgencias o in extremis", "Ventrículo izquierdo, pericardio y aorta descendente", "Acceso limitado a aurícula derecha e hilio derecho"],
                        ["Clamshell (bilateral)", "Lesión transmediastinal o bilateral aguda", "Todo el corazón, ambos hilios y cava superior", "Mayor dolor y necesidad de ligar ambas mamarias internas"],
                        ["Esternotomía media", "Paciente estable con POCUS positivo", "Cuatro cavidades cardiacas, aorta ascendente y subclavia derecha", "Acceso difícil a hilio pulmonar posterior izquierdo"],
                        ["Toracotomía posterolateral", "Hemotórax masivo unilateral estable/selectivo", "Hilio pulmonar homolateral, esófago y aorta descendente", "Mala exposición del corazón y cavidad contralateral"],
                    ],
                },
                "banderas_rojas": [
                    "Descartar taponamiento cardiaco en trauma penetrante porque falta ingurgitación yugular o tonos velados en presencia de choque hipovolémico.",
                    "Ejecutar toracotomía de reanimación fútil en trauma contuso con paro prolongado sin signos de vida desde el sitio del incidente.",
                    "Ligar una arteria coronaria durante la cardiorrafia al pasar suturas por encima del vaso en lugar de profundas bajo su lecho.",
                    "Intentar neumonectomía traumática rápida ante una lesión periférica que podía resolverse con tractotomía pulmonar preservadora.",
                    "Ignorar el colapso hemodinámico inmediato tras intubación con presión positiva en una herida pulmonar, omitiendo el pinzamiento hiliar por embolia aérea.",
                ],
                "perlas": [
                    "Un hemotórax izquierdo masivo puede descomprimir una herida cardiaca hacia la pleura y producir un POCUS pericárdico falsamente negativo.",
                    "La pericardiotomía siempre se traza longitudinal y anterior al nervio frénico izquierdo para evitar parálisis diafragmática ipsilateral.",
                    "Los parches (pledgets) de teflón o pericardio autólogo impiden que la sutura en colchonero horizontal desgarre un miocardio edematoso.",
                    "La sección del ligamento pulmonar inferior es la llave anatómica para poder pinzar o torcer 180 grados el hilio pulmonar en segundos.",
                    "La tractotomía pulmonar de Asensio convierte heridas profundas transfixiantes en un campo abierto donde se ligan vasos y bronquios selectivamente.",
                    "En embolia aérea confirmada, Trendelenburg + pinzamiento hiliar + aspiración con aguja del ventrículo izquierdo y raíz aórtica salvan la perfusión coronaria.",
                ],
            },
            "guion": {
                "entrada": "Continuamos con el segundo tema del bloque seis de R3: trauma cardiaco penetrante y pulmonar complejo. Veremos cómo actuar con frialdad en los primeros diez minutos para descomprimir el pericardio, suturar el corazón y frenar el sangrado o la embolia aérea pulmonar.",
                "puentes": [
                    "Iniciemos recordando los límites exactos de la caja cardiaca y por qué el ultrasonido supera ampliamente a la tríada clásica de Beck.",
                    "Revisemos ahora cuándo ejecutar una toracotomía de reanimación, cuándo extender a clamshell y cuándo elegir esternotomía media.",
                    "Entremos en quirófano para repasar paso a paso la cardiorrafia con parches y cómo respetar el trayecto de las arterias coronarias.",
                    "Pasemos al pulmón lesionado: cuándo operar y cómo dominar el sangrado catastrófico mediante pinzamiento y torsión del hilio.",
                    "Veamos la técnica de tractotomía pulmonar con engrapadora lineal frente a la altísima mortalidad de una neumonectomía de rescate.",
                    "Finalicemos con una urgencia silenciosa y letal: cómo prevenir y tratar la embolia aérea sistémica tras fístula broncovenosa.",
                ],
                "cierre": "La cirugía cardiotorácica de trauma premia la decisión veloz pero meticulosa: abre anterior al frénico, sutura profundo a las coronarias, pinza el hilio antes de que entre aire y reserva las neumonectomías para lo verdaderamente irreparable.",
            },
            "tarjetas": [
                card("¿Cuáles son los cuatro límites anatómicos clásicos de la 'caja cardiaca' o zona de Sauer?", "Superior: clavículas; inferior: reborde costal/xifoides; laterales: ambas líneas medioclaviculares."),
                card("¿Por qué la tríada clásica de Beck resulta poco sensible para descartar taponamiento cardiaco en trauma?", "Solo está completa en menos de 10–30 % de los casos; la hipovolemia concurrente impide la ingurgitación yugular y el ruido dificulta auscultar tonos velados."),
                card("¿Qué situación anatómica puede causar un falso negativo en el POCUS subxifoideo en una herida cardiaca penetrante?", "Un hemotórax izquierdo asociado que descomprime continuamente la sangre pericárdica hacia la cavidad pleural."),
                card("Según WTA 2024 y EAST 2015, ¿en qué grupo de pacientes ofrece mejor supervivencia la toracotomía de reanimación en sala de urgencias?", "Trauma penetrante torácico (especialmente arma blanca cardiaca) que llega con signos de vida o paro presenciado menor de 15 minutos."),
                card("¿Qué vía quirúrgica es de elección para un paciente estable con POCUS positivo por herida cardiaca en cara anterior?", "Esternotomía media en quirófano, por su excelente exposición de las cuatro cavidades, aorta ascendente y grandes vasos."),
                card("¿Dónde debe realizarse la pericardiotomía para evitar lesión iatrogénica del nervio frénico izquierdo?", "Longitudinal y anterior al trayecto visible del nervio frénico izquierdo."),
                card("¿Qué técnica de sutura evita infarto coronario cuando una herida ventricular bordea la arteria descendente anterior?", "Colocar puntos en colchonero horizontal (en U) con parches (pledgets) pasando la sutura profunda por debajo del lecho vascular coronario."),
                card("¿Qué estructura se secciona primero para liberar el pulmón y facilitar el pinzamiento o la torsión hiliar de urgencia?", "El ligamento pulmonar inferior hasta el borde inferior de la vena pulmonar inferior."),
                card("¿En qué consiste técnicamente la tractotomía pulmonar de Asensio?", "Pasar una engrapadora lineal cortante por el trayecto de la herida penetrante para destapar el túnel parenquimatoso y ligar directamente vasos y bronquios sangrantes."),
                card("¿Por qué la neumonectomía traumática de rescate presenta mortalidades de 50 a 80 %?", "Porque precipita sobrecarga aguda del ventrículo derecho, hipertensión pulmonar súbita, edema pulmonar contralateral y SDRA grave."),
                card("¿Cuál es la fisiopatología de la embolia aérea sistémica en una herida pulmonar penetrante?", "La ventilación con presión positiva fuerza aire desde bronquiolos rotos hacia venas pulmonares laceradas, enviando burbujas a corazón izquierdo, coronarias y cerebro."),
                card("¿Qué maniobras ejecutas ante sospecha de embolia aérea aguda durante una toracotomía?", "Pinzar inmediatamente el hilio pulmonar afectado, bajar presión ventilatoria, colocar en Trendelenburg y aspirar aire del ápice ventricular izquierdo y raíz aórtica."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 24 años ingresa 6 minutos después de recibir herida por arma blanca en cuarto espacio intercostal izquierdo paraesternal. Llega con PA 68/40 mmHg, FC 138 lpm, venas del cuello planas y ruidos cardiacos poco audibles por el monitor. ¿Cuál es el diagnóstico prioritario y el estudio inmediato?",
                    [
                        "Taponamiento cardiaco probable pese a faltar ingurgitación yugular por hipovolemia; POCUS subxifoideo inmediato en sala de choque",
                        "Descartar lesión cardiaca porque la tríada de Beck no está completa y solicitar radiografía portátil",
                        "Colocar sonda pleural derecha y esperar tomografía contrastada en 45 minutos",
                        "Indicar pericardiocentesis a ciegas repetida como tratamiento definitivo",
                    ],
                    0,
                    "La ausencia de ingurgitación yugular no descarta taponamiento cuando existe hipovolemia aguda. El POCUS subxifoideo inmediato confirma hemopericardio en segundos.",
                ),
                preg(
                    "Una víctima de colisión vehicular a alta velocidad llega en asistolia tras 22 minutos de RCP prehospitalaria sin signos de vida desde el sitio del impacto ni actividad eléctrica en el monitor. Según las guías WTA 2024 y EAST 2015, ¿cuál es la indicación de toracotomía de reanimación en sala de urgencias?",
                    [
                        "Ejecutar clamshell bilateral inmediata de rutina porque toda asistolia traumática requiere toracotomía",
                        "No está indicada por futilidad clínica extrema (trauma contuso con RCP prolongada sin signos de vida)",
                        "Realizar esternotomía media en la sala de urgencias para masaje cardiaco abierto",
                        "Practicar pericardiocentesis de gran calibre con fibrinolítico local",
                    ],
                    1,
                    "En trauma contuso con asistolia prolongada (>10–15 min) y sin signos de vida la supervivencia es prácticamente nula; la toracotomía de reanimación está contraindicada.",
                ),
                preg(
                    "Durante una toracotomía anterolateral izquierda por herida por arma blanca identificas una lesión de 2 cm en el ventrículo derecho que sangra en chorro pero también sospechas lesión de la aurícula derecha por trayectoria transmediastinal. ¿Qué extensión del abordaje ofrece exposición inmediata?",
                    [
                        "Ampliar la incisión hacia el abdomen superior mediante incisión de Kocher",
                        "Cerrar el pericardio y trasladar a resonancia magnética cardiaca",
                        "Extender la incisión transversalmente a través del esternón hacia el tórax derecho (clamshell) y ligar las arterias mamarias internas",
                        "Rotar al paciente en decúbito prono para abordaje subescapular derecho",
                    ],
                    2,
                    "La extensión tipo clamshell expone de inmediato ambas cavidades pleurales, la aurícula derecha y el mediastino anterior durante la reanimación.",
                ),
                preg(
                    "Mientras reparas con parches de teflón una laceración en la cara anterior del ventrículo izquierdo observas que el borde medial dista 4 mm de la arteria descendente anterior. ¿Cómo colocas las suturas?",
                    [
                        "Ligar deliberadamente la arteria descendente anterior para reducir el sangrado local",
                        "Aplicar electrocauterio monopolar directo sobre el borde miocárdico",
                        "Cerrar el pericardio sin suturar el miocardio confiando en el coágulo",
                        "Pasar puntos en colchonero horizontal (en U) con pledgets pasando profundos por debajo del lecho de la arteria coronaria sin rodearla ni ligarla",
                    ],
                    3,
                    "Pasar la sutura profunda por debajo del vaso coronario logra hemostasia miocárdica sin obstruir la arteria descendente anterior ni provocar infarto masivo o arritmia letal.",
                ),
                preg(
                    "En un paciente con herida por proyectil en lóbulo superior izquierdo se evacuan 1,900 mL de sangre al colocar la sonda pleural y continúa drenando 350 mL en los siguientes 20 minutos con hipotensión persistente. En la toracotomía encuentras sangrado activo profundo dentro del túnel parenquimatoso con el hilio respetado. ¿Cuál es la técnica quirúrgica óptima?",
                    [
                        "Tractotomía pulmonar con engrapadora lineal cortante para abrir el trayecto y ligar directamente vasos y bronquios sangrantes",
                        "Neumonectomía izquierda inmediata en bloque como primera opción",
                        "Colocar únicamente compresas sobre el tórax y cerrar definitivamente",
                        "Realizar segmentectomía anatómica guiada por toracoscopía en posición de sentado",
                    ],
                    0,
                    "La tractotomía pulmonar (Asensio) preserva parénquima sano, acelera la hemostasia directa de vasos/bronquios profundos y evita la enorme mortalidad de la neumonectomía.",
                ),
                preg(
                    "Poco después de intubar e iniciar ventilación con presión positiva a un paciente con herida penetrante pulmonar profunda, desarrolla bradicardia, hipotensión refractaria y fibrilación ventricular; al abrir la toracotomía ves burbujas en las arterias coronarias. ¿Qué fisiopatología explica el cuadro?",
                    [
                        "Reacción anafiláctica tardía a la heparina profiláctica",
                        "Embolia aérea sistémica secundaria a fístula broncovenosa agravada por la presión positiva ventilatoria",
                        "Trombosis aguda idiopática del seno venoso sagital",
                        "Hipertermia maligna desencadenada por antibiótico profiláctico",
                    ],
                    1,
                    "La presión positiva impulsa aire alveolar desde bronquios rotos hacia venas pulmonares abiertas, generando embolia aérea coronaria y cerebral catastrófica.",
                ),
                preg(
                    "Para frenar rápidamente una hemorragia hiliar pulmonar izquierda y detener la entrada de aire antes de identificar la estructura exacta lesionada, ¿qué paso anatómico inicial permite rodear el hilio o efectuar torsión pulmonar?",
                    [
                        "Seccionar el tronco arterial pulmonar principal dentro del pericardio",
                        "Resecar las dos primeras costillas por vía supraclavicular",
                        "Liberar el ligamento pulmonar inferior hasta el borde inferior de la vena pulmonar inferior",
                        "Abrir el diafragma izquierdo hasta el retroperitoneo lumbar",
                    ],
                    2,
                    "Seccionar el ligamento pulmonar inferior moviliza el pulmón inmediatamente para colocar una pinza hiliar en bloque o realizar torsión pulmonar de 180 grados.",
                ),
                preg(
                    "¿Cuál es la conducta inmediata más adecuada frente a un paciente estable hemodinámicamente que recibió herida por arma blanca en epigastrio alto dirigida al tórax y cuyo POCUS pericárdico resulta equívoco por enfisema subcutáneo y obesidad?",
                    [
                        "Egreso hospitalario inmediato con analgésicos orales",
                        "Repetir radiografía de tórax en 12 horas sin vigilancia",
                        "Toracotomía bilateral clamshell preventiva en la cama de urgencias",
                        "Realizar ventana pericárdica subxifoidea bajo monitorización en quirófano (preparado para esternotomía media si resulta positiva)",
                    ],
                    3,
                    "Cuando el POCUS no es concluyente en un paciente estable con alta sospecha de lesión en caja cardiaca, la ventana pericárdica subxifoidea confirma o descarta hemopericardio con seguridad.",
                ),
            ],
            "caso": {
                "titulo": "Herida penetrante en caja cardiaca y control pulmonar de urgencia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 02:30 h ingresa un hombre de 22 años con herida por arma blanca en cuarto espacio intercostal izquierdo medioclavicular. Presenta agitación, PA 70/46 mmHg, FC 140 lpm y POCUS con abundante líquido pericárdico. Mientras lo suben a quirófano pierde el pulso con actividad eléctrica organizada de 50 lpm. ¿Qué acción ejecutas de inmediato?",
                        "opciones": [
                            {"t": "Toracotomía anterolateral izquierda inmediata en cuarto/quinto espacio intercostal, pericardiotomía anterior al nervio frénico y evacuación de coágulos", "ok": True, "ir": "n2", "fb": "Acción decisiva: trauma penetrante con pérdida reciente de signos de vida tiene la mayor sobrevida con EDT inmediata."},
                            {"t": "Continuar únicamente compresiones torácicas cerradas por 20 minutos antes de evaluar el tórax", "ok": False, "ir": "n1", "fb": "Inútil en taponamiento cardiaco: el masaje cerrado no descomprime el hemopericardio ni permite reparar la herida."},
                            {"t": "Solicitar angiotomografía coronaria urgente antes de intervenir", "ok": False, "ir": "n1", "fb": "Mortal: el paciente está en paro obstructivo presenciado y necesita descompresión pericárdica inmediata."},
                        ],
                    },
                    "n2": {
                        "texto": "Al evacuar el coágulo y ocluir digitalmente una herida de 1.5 cm en el ventrículo izquierdo (a 5 mm de la descendente anterior) regresa el pulso espontáneo con PA 92/60 mmHg. ¿Cómo realizas la cardiorrafia definitiva?",
                        "opciones": [
                            {"t": "Aplicar cauterio bipolar profundo sobre la pared ventricular y sobre la coronaria", "ok": False, "ir": "n2", "fb": "Grave error técnico: el cauterio no sella una cámara de alta presión y lesiona irreversiblemente la coronaria."},
                            {"t": "Puntos en colchonero horizontal (en U) con polipropileno 2-0 y parches (pledgets) profundos por debajo del lecho coronario", "ok": True, "ir": "n3", "fb": "Excelente técnica: distribuyes la tensión en miocardio friable y proteges por completo el flujo de la descendente anterior."},
                            {"t": "Sutura continua envolviendo alrededor de la arteria descendente anterior para reforzar el cierre", "ok": False, "ir": "n2", "fb": "Ligar la descendente anterior produce infarto extenso de cara anterior y fibrilación ventricular refractaria."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras reparar el corazón notas sangrado profundo proveniente de una laceración en el lóbulo superior izquierdo que atravesó el pulmón, con hilio intacto y burbujas de aire al ventilar. ¿Cuál es la secuencia correcta?",
                        "opciones": [
                            {"t": "Seccionar ligamento pulmonar inferior, pinzar hilio temporalmente (frenando sangrado y embolia aérea) y realizar tractotomía pulmonar con engrapadora lineal", "ok": True, "ir": "fin", "fb": "Manejo magistral R3: previenes embolia aérea sistémica y salvas el pulmón con hemostasia y aerostasia directas."},
                            {"t": "Aumentar la presión positiva inspiratoria al máximo y dejar el túnel pulmonar sin pinzar el hilio", "ok": False, "ir": "n3", "fb": "Catastrófico: dispara embolia aérea hacia las venas pulmonares y las coronarias recién reparadas."},
                            {"t": "Practicar neumonectomía izquierda total de entrada pese al hilio sano", "ok": False, "ir": "n3", "fb": "Excesivo y peligroso: eleva innecesariamente la mortalidad aguda por falla del ventrículo derecho."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste toracotomía de reanimación oportuna, cardiorrafia preservando coronarias, pinzamiento hiliar antiembolia y tractotomía pulmonar.",
                    },
                },
            },
            "guias": [
                {"nombre": "WTA — Adult Emergency Resuscitative Thoracotomy: Clinical Decisions Algorithm", "anio": 2024, "url": "https://doi.org/10.1097/TA.0000000000004462"},
                {"nombre": "EAST — Emergency Department Thoracotomy Practice Management Guideline", "anio": 2015, "url": "https://doi.org/10.1097/TA.0000000000000648"},
                {"nombre": "WSES–AAST — Thoracic Trauma Guidelines", "anio": 2025, "url": "https://doi.org/10.1186/s13017-025-00651-1"},
                {"nombre": "WTA — Critical Decisions in Trauma: Resuscitative Thoracotomy", "anio": 2012, "url": "https://doi.org/10.1097/TA.0b013e318270d2df"},
                {"nombre": "ACS — Advanced Trauma Life Support (ATLS), 11th Edition", "anio": 2025, "url": "https://www.facs.org"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b6-vascular-periferica-fogarty-fav",
            "numero": 3,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Cirugía vascular periférica para el cirujano general",
            "subtitulo": "Isquemia arterial aguda (Rutherford I–III), embolectomía de Fogarty, trauma vascular periférico, amputaciones mayores/menores y fístulas arteriovenosas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo Rutherford I–III con las 6 P, técnica de embolectomía con balón de Fogarty, fasciotomía de 4 compartimentos, niveles de amputación y regla de los 6 en fístula arteriovenosa",
            "preguntaInicial": "Un paciente de 71 años con fibrilación auricular acude con dolor súbito en pierna derecha de 5 horas, ausencia de pulsos, parestesias por encima del tobillo y debilidad para dorsiflexión del pie: ¿en qué categoría de Rutherford se clasifica, qué fármaco indicas al minuto cero y por qué debes planear fasciotomía profiláctica al terminar la embolectomía?",
            "resumen": {
                "intro": "Aunque no siempre hay un cirujano vascular de guardia, todo cirujano general R3 debe rescatar una extremidad agudamente isquémica, controlar un trauma arterial periférico, ejecutar amputaciones funcionales libres de tensión y construir o rescatar fístulas arteriovenosas de hemodiálisis. Las guías ESVS, KDOQI y EAST marcan tiempos y criterios precisos para evitar pérdidas de extremidad y muerte por reperfusión.",
                "secciones": [
                    {
                        "titulo": "Isquemia arterial aguda: las 6 P y clasificación de Rutherford",
                        "rotulos": [
                            "Presentación clínica (6 P)",
                            "Rutherford I y IIa",
                            "Rutherford IIb y III",
                            "Anticoagulación inmediata",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b6-svg-vascular-periferica",
                            "Síntesis clínica de cirugía vascular periférica: Rutherford I–III, Fogarty, fasciotomía, trauma vascular, amputación y fístula AV.",
                        ),
                        "puntos": [
                            "La isquemia arterial aguda (IAA) se caracteriza por la aparición o empeoramiento súbito de hipoperfusión de una extremidad menor de 14 días. El reconocimiento se apoya en las 6 P clásicas: dolor intenso, palidez, ausencia de pulsos, poiquilotermia, parestesias y parálisis motora progresiva. Diferenciar desde el interrogatorio un origen embólico agudo (inicio súbito en paciente con fibrilación auricular y extremidad contralateral con pulsos normales) de una trombosis sobre placa ateroesclerótica permite anticipar la estrategia de rescate.",
                            "La clasificación de Rutherford define urgencia y pronóstico mediante déficit sensitivomotor y Doppler portátil: categoría I (viable, sin déficit y señal arterial/venosa audible) y categoría IIa (marginalmente amenazada, pérdida sensitiva limitada a dedos sin debilidad, señal venosa audible) permiten imagen rápida y revascularización urgente. La exploración siempre se compara lado contra lado documentando exactamente la altura cutánea de frialdad, sensibilidad y fuerza muscular.",
                            "La categoría IIb (inmediatamente amenazada: pérdida sensitiva más allá de los dedos, debilidad muscular leve o moderada y dolor en reposo) obliga a revascularización emergente sin retrasarse por angiotomografía. La categoría III (irreversible: anestesia profunda, parálisis rígida, piel moteada fija y ausencia de Doppler venoso) indica amputación primaria. Recordar la ventana de seis horas antes de necrosis irreversible subraya por qué el cirujano debe coordinar quirófano y anestesia en paralelo al diagnóstico.",
                            "Salvo contraindicación hemorrágica mayor, todo paciente con IAA recibe de inmediato heparina no fraccionada IV (bolo habitual de 80 U/kg o 5,000 U seguido de infusión ajustada por TTPa 1.5–2.5 veces) para frenar la propagación del trombo hacia los lechos distales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega una mujer de 68 años con dolor súbito en pie izquierdo de 3 horas, temperatura cutánea disminuida, parestesias limitadas al primer y segundo dedo, fuerza conservada en flexión/extensión de tobillo, Doppler arterial ausente y señal venosa audible. ¿Qué categoría de Rutherford asignas y cuál es el paso siguiente?",
                            "respuesta": "Rutherford IIa (marginalmente amenazada). Inicias heparina no fraccionada IV de inmediato, solicitas angiotomografía urgente para definir la anatomía (émbolo frente a trombosis sobre placa) y planeas revascularización pronta quirúrgica o endovascular antes de que progrese a pérdida motora.",
                        },
                    },
                    {
                        "titulo": "Embolectomía arterial con catéter balón de Fogarty",
                        "rotulos": [
                            "Abordaje y arteriotomía",
                            "Paso gentil sin sobreinflado",
                            "Validación de flujo y trombosis",
                            "Riesgo de lesión intimal",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b7-acceso-venoso-usg",
                            "Localización ecográfica de ejes vasculares periféricos para evaluación de permeabilidad, punción segura y planeación quirúrgica.",
                        ),
                        "puntos": [
                            "En oclusión cardioembólica aguda el abordaje estándar se realiza sobre la arteria femoral común (triángulo de Scarpa, controlando femoral superficial y profunda) o la arteria braquial distal. Se practica arteriotomía transversal si la pared está sana, o longitudinal con cierre con parche si hay enfermedad ateroesclerótica. Mantener disponible la extremidad contralateral preparada permite obtener un injerto de vena safena mayor sin retraso si se descubre lesión arterial compleja.",
                            "El catéter balón de Fogarty (3–4 Fr para vasos tibiales o antebrazo; 4–5 Fr para eje femoropoplíteo e ilíaco) se avanza desinflado suavemente más allá del trombo, se infla apenas hasta percibir contacto suave con la íntima y se retira en forma lenta adaptando la presión con la yema del pulgar. Conviene heparinizar localmente los lechos distales y proximal tras recuperar el trombo y purgar aire antes de reestablecer el flujo definitivo.",
                            "Se confirma éxito al recuperar material embólico fresco seguido de buen flujo pulsátil proximal (inflow) y reflujo retrógrado distal (backbleeding); no obstante, el reflujo retrógrado no garantiza permeabilidad tibial completa, por lo que una angiografía de control o Doppler intraoperatorio es muy recomendable. Un trombo residual en la bifurcación poplítea suele reocluir en pocas horas si se omite esta verificación objetiva.",
                            "Sobreinflar el balón o traccionar contra placas calcificadas provoca disección, rotura arterial, fístula arteriovenosa o daño endotelial severo con hiperplasia intimal posterior. En trombosis aguda sobre arteria ateroesclerótica el Fogarty suele fallar y exige bypass o terapia endovascular.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una embolectomía femoral de un paciente de 76 años sientes gran resistencia al retirar el Fogarty 5 Fr a nivel del canal de Hunter y notas pared calcificada dura. ¿Qué haces?",
                            "respuesta": "Desinflas ligeramente el balón y detienes la tracción forzada para evitar rotura arterial o disección; confirmas la causa con angiografía intraoperatoria o consideras abordaje poplíteo/derivación si existe estenosis ateroesclerótica crónica subyacente.",
                        },
                    },
                    {
                        "titulo": "Síndrome de reperfusión y fasciotomía profiláctica de 4 compartimentos",
                        "rotulos": [
                            "Fisiopatología de reperfusión",
                            "Indicaciones de fasciotomía",
                            "Técnica de dos incisiones",
                            "Soporte renal y metabólico",
                        ],
                        "puntos": [
                            "Al reestablecer la circulación en músculo isquémico se desencadena edema celular intenso dentro de compartimentos osteofasciales rígidos, elevando la presión intracompartimental por encima de la perfusión capilar (>30 mmHg) y necrosando músculos y nervios aunque el pulso arterial esté presente. Los síntomas clásicos de dolor desproporcionado al estiramiento pasivo suelen enmascararse cuando el paciente está sedado o intubado en cuidados intensivos.",
                            "La fasciotomía profiláctica está indicada ante isquemia aguda mayor de 4–6 horas, categoría Rutherford IIb, lesión venosa poplítea o femoral concomitante, edema muscular firme en quirófano o cualquier duda clínica de hipertensión compartimental; nunca esperes a perder el pulso pedio para abrir.",
                            "En la pierna se realiza mediante técnica clásica de dos incisiones amplias (anterolateral para compartimentos anterior y lateral protegiendo el nervio peroneo superficial; posteromedial para compartimentos posterior superficial y profundo a 2 cm detrás del borde tibial), verificando descompresión cutánea y fascial completa. El error técnico más común es realizar incisiones cutáneas cortas que dejan bandas constrictivas proximales o distales capaces de mantener la necrosis muscular.",
                            "Simultáneamente se previene la falla renal por mioglobinuria y rabdomiólisis mediante hidratación isotónica generosa (meta urinaria 100–200 mL/h), vigilancia seriada de potasio, creatinfosfocinasa y bicarbonato, y manejo rápido de hiperkalemia que podría desencadenar arritmias mortales. Las heridas abiertas se cubren con apósitos húmedos o terapia de presión negativa leve hasta que remite el edema y permite cierre diferido o injerto cutáneo.",
                        ],
                    },
                    {
                        "titulo": "Lesión vascular periférica traumática y shunts temporales",
                        "rotulos": [
                            "Signos duros obligatorios",
                            "Signos blandos e ITB <0.9",
                            "Reparación con safena",
                            "Shunt temporal en control de daños",
                        ],
                        "puntos": [
                            "Los signos duros de lesión arterial periférica son hemorragia pulsátil activa, hematoma expansivo o pulsátil, frémito palpable o soplo audible, signos de isquemia distal (6 P) y déficit franco de pulso. Exigen exploración quirúrgica directa sin perder tiempo en estudios prolongados. Si existe hemorragia externa activa en extremidad se aplica torniquete proximal registrando la hora exacta antes del traslado a quirófano.",
                            "Los signos blandos comprenden historia de sangrado importante en el sitio, hematoma pequeño no expansivo, lesión de nervio periférico vecino o trayectoria próxima a un eje vascular mayor. En estos casos se mide el índice tobillo-brazo (o índice arterial de extremidad lesionada): si es <0.9 se indica angiotomografía; si es >=0.9 basta observación seriada. Siempre compara la presión sistólica del tobillo afectado contra el brazo no lesionado utilizando Doppler continuo para evitar falsos resultados por hipotensión sistémica.",
                            "En reparación definitiva los defectos cortos se cierran mediante sutura primaria sin tensión tras desbridar 1–2 mm de íntima dañada; si existe brecha mayor se utiliza injerto autólogo invertido de vena safena mayor de la extremidad contralateral sana (evitando material protésico en heridas contaminadas). Una vez concluida la anastomosis se confirma señal Doppler bifásica distal y relleno capilar simétrico, marcando el sitio en piel para vigilancia seriada durante 48 horas.",
                            "Cuando coexiste fractura ósea inestable que requiere fijación externa o el paciente se encuentra in extremis en control de daños, se inserta un shunt vascular temporal (Argyle, Sundt o Javid) que mantiene perfusión distal mientras ortopedia estabiliza o UCI revierte la acidosis. El shunt se fija con ligaduras suaves sin dañar la íntima sana y se evita anticoagulación sistémica si existe coagulopatía traumática mayor.",
                        ],
                    },
                    {
                        "titulo": "Principios quirúrgicos de amputaciones mayores y menores",
                        "rotulos": [
                            "Selección de nivel viable",
                            "Transtibial vs. transfemoral",
                            "Técnica libre de tensión",
                            "Sepsis húmeda: dos tiempos",
                        ],
                        "puntos": [
                            "El nivel ideal de amputación equilibra la máxima probabilidad de cicatrización primaria con la preservación de longitud funcional para prótesis. Se determina integrando exploración clínica (temperatura, sangrado dérmico activo, necrosis, pulsos), Doppler y presión transcutánea de oxígeno (ideal >=30–40 mmHg). En pacientes vasculares muy deteriorados sin opción de revascularización distal, intentar amputaciones demasiado económicas sobre tejido mal perfundido multiplica las reoperaciones y la estancia hospitalaria.",
                            "Conservar la articulación de la rodilla mediante amputación transtibial reduce sustancialmente el gasto energético al caminar con prótesis frente a la transfemoral. En el pie, las amputaciones menores (dedos, rayo o transmetatarsiana) exigen eliminar focos osteomielíticos y respetar el balance tendinoso; en pacientes postrados crónicos sin posibilidad de marcha, una amputación transfemoral evita contracturas en flexión dolorosas y úlceras del muñón.",
                            "La técnica exige colgajos musculocutáneos bien vascularizados sin tensión excesiva en la línea de sutura, ligadura individual de vasos, biselado suave de bordes óseos y sección proximal gentil de troncos nerviosos para que se retraigan lejos de la zona de carga evitando neuromas dolorosos. La prevención de infección se refuerza mediante profilaxis antibiótica perioperatoria, hemostasia seca sin electrocoagulación masiva y cobertura estéril acolchada protectora.",
                            "En gangrena húmeda con sepsis severa o fascitis necrosante se realiza primero una amputación en guillotina abierta en el nivel más distal viable para controlar la infección y la toxicidad sistémica; una vez estable y con granulación limpia se programa el cierre definitivo en un segundo tiempo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente diabético séptico llega con gangrena húmeda ascendente del antepié, fiebre de 39.2 °C y lactato de 5.4 mmol/L con perfusión poplítea adecuada. ¿Cómo planificas su amputación?",
                            "respuesta": "Ejecutas desbridamiento y amputación abierta en guillotina de urgencia para drenar y controlar la sepsis sin cerrar bajo infección; una vez estabilizado con antibióticos y reevaluada la viabilidad tisular, realizas cierre definitivo (transtibial o menor) en un segundo tiempo.",
                        },
                    },
                    {
                        "titulo": "Fístulas arteriovenosas para hemodiálisis y síndrome de robo",
                        "rotulos": [
                            "Mapeo y plan de vida renal",
                            "Anatomía y orden de creación",
                            "Regla de los 6 de maduración",
                            "Complicaciones y robo isquémico",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-dialisis-trasplante",
                            "Priorización anatómica de accesos vasculares para hemodiálisis, maduración funcional y prevención de complicaciones isquémicas distales.",
                        ),
                        "puntos": [
                            "Siguiendo las guías KDOQI 2019 (ESKD Life-Plan) y ESVS 2018, la selección de acceso vascular debe individualizarse según esperanza de vida, comorbilidades y mapeo ecográfico previo. Para una fístula arteriovenosa (FAV) autóloga suelen requerirse arteria >=2.0 mm y vena superficial continua >=2.5 mm sin estenosis ni trombosis.",
                            "Siempre que la anatomía lo permita se prefiere el miembro superior no dominante procediendo de distal a proximal para preservar futuros sitios: fístula radiocefálica (Brescia-Cimino), luego braquiocefálica y posteriormente braquiobasílica (que requiere superficialización o transposición por su trayecto profundo).",
                            "La maduración clínica práctica se resume en la regla de los 6 a las 6 semanas: flujo >=600 mL/min, diámetro venoso >=6 mm, profundidad <=6 mm desde la piel (y un segmento recto punzionable adecuado de 6–10 cm). Si no madura debe estudiarse con ultrasonido para detectar estenosis yuxtaanastomótica. En el brazo obeso con vena cefálica o basílica muy profunda suele requerirse superficialización quirúrgica en un segundo tiempo para permitir canulación segura sin hematomas.",
                            "Las complicaciones mayores son trombosis, estenosis, pseudoaneurisma, infección y síndrome de robo isquémico (hipoperfusión distal de la mano por desvío del flujo hacia la vena de baja resistencia). El robo leve se observa; si hay dolor en reposo, déficit motor o necrosis digital requiere intervención (DRIL, PAI, banding o ligadura). En toda extremidad destinada a fístula se prohíben venopunciones innecesarias y catéteres subclavios ipsilaterales por riesgo de estenosis venosa central; al detectar caída del flujo <400–500 mL/min o estenosis yuxtaanastomótica, la angioplastia o revisión temprana rescatan el acceso.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación de Rutherford para isquemia arterial aguda de extremidades",
                    "columnas": ["Categoría", "Déficit sensitivo / motor", "Doppler arterial / venoso", "Conducta quirúrgica"],
                    "filas": [
                        ["I — Viable", "Ninguno / Ninguno", "Audible / Audible", "Heparina IV + estudio y revascularización no emergente"],
                        ["IIa — Marginalmente amenazada", "Mínimo en dedos / Ninguno", "Inaudible frecuente / Audible", "Heparina IV + angio-TC rápida y revascularización urgente"],
                        ["IIb — Inmediatamente amenazada", "Más allá de dedos / Debilidad leve-moderada", "Inaudible / Audible", "Heparina IV + revascularización emergente inmediata (valorar fasciotomía)"],
                        ["III — Irreversible", "Anestesia profunda / Parálisis rígida", "Inaudible / Inaudible", "Amputación primaria (no revascularizar por toxicidad mortal)"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar revascularizar una extremidad en Rutherford III rígida y moteada desencadena rabdomiólisis fulminante, hiperkalemia y paro cardiaco.",
                    "Retrasar una revascularización Rutherford IIb para obtener estudios de imagen no disponibles de forma inmediata.",
                    "Sobreinflar el balón de Fogarty contra arterias ateroescleróticas duras, provocando rotura arterial o disección extensa.",
                    "Omitir la fasciotomía de 4 compartimentos tras isquemia >4–6 horas o IIb confiando únicamente en un pulso pedio palpable.",
                    "Cerrar en un solo tiempo una amputación sobre gangrena húmeda con celulitis ascendente y sepsis sistémica activa.",
                ],
                "perlas": [
                    "La heparina no fraccionada IV se administra al momento mismo de sospechar isquemia arterial aguda para impedir trombosis distal secundaria.",
                    "El reflujo retrógrado (backbleeding) al retirar el Fogarty no excluye un émbolo alojado en las arterias tibiales distales.",
                    "Un índice tobillo-brazo o arterial de extremidad lesionada <0.9 tras trauma penetrante próximo obliga a angiotomografía arterial.",
                    "La vena safena mayor contralateral sana es el conducto preferido para reparar arterias periféricas en heridas contaminadas.",
                    "En amputaciones, preservar la rodilla (transtibial) reduce drásticamente el consumo energético durante la rehabilitación protésica.",
                    "Regla de los 6 de la FAV madura a las 6 semanas: flujo >=600 mL/min, diámetro >=6 mm y profundidad <=6 mm desde la piel.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tercer tema de Cirugía General R3: cirugía vascular periférica para el cirujano general. Nos concentraremos en decisiones prácticas de guardia: rescatar una pierna isquémica, reparar un trauma arterial periférico, amputar con técnica limpia y cuidar fístulas de hemodiálisis.",
                "puentes": [
                    "Comencemos por reconocer las 6 P y ubicar al paciente en la clasificación de Rutherford para saber cuándo correr al quirófano.",
                    "Entremos a la técnica fina de la embolectomía con catéter balón de Fogarty y cómo evitar lesionar la íntima arterial.",
                    "Revisemos ahora la amenaza silenciosa tras reperfusión exitosa: cuándo indicar fasciotomía profiláctica de cuatro compartimentos.",
                    "Pasemos al trauma arterial periférico, diferenciando signos duros de blandos e integrando el shunt vascular temporal.",
                    "Estudiemos luego los principios de amputaciones mayores y menores desde la selección del nivel hasta el cierre en dos tiempos.",
                    "Concluyamos con la creación y maduración de fístulas arteriovenosas mediante la regla de los 6 y el manejo del síndrome de robo.",
                ],
                "cierre": "La cirugía vascular periférica exige respeto milimétrico por el endotelio y sentido estricto del reloj. Anticoagula temprano, abre las fascias a tiempo, nunca revascularices músculo muerto y cuida el capital venoso de todo paciente renal.",
            },
            "tarjetas": [
                card("¿Qué hallazgos clínicos y Doppler diferencian Rutherford IIb de Rutherford III en isquemia arterial aguda?", "IIb presenta pérdida sensitiva más allá de dedos, debilidad muscular parcial y Doppler venoso audible (rescatable de inmediato); III muestra anestesia, parálisis rígida y Doppler venoso ausente (irreversible)."),
                card("¿Qué fármaco se indica de forma inmediata al sospechar isquemia arterial aguda salvo contraindicación hemorrágica?", "Heparina no fraccionada IV (bolo habitual de 80 U/kg o 5,000 U seguido de infusión ajustada) para frenar la propagación distal del trombo."),
                card("¿Qué calibre aproximado de catéter balón de Fogarty se utiliza en arterias tibiales frente al eje femoropoplíteo?", "De 3–4 Fr para arterias tibiales o de antebrazo y de 4–5 Fr para los ejes femoropoplíteo e ilíaco."),
                card("¿Cuál es la causa técnica más frecuente de fracaso o lesión arterial grave durante una embolectomía con Fogarty?", "Sobreinflar el balón o traccionarlo con fuerza contra placas ateroescleróticas duras, provocando disección, rotura arterial o daño intimal."),
                card("¿Qué cuatro compartimentos se descomprimen en la fasciotomía de pierna mediante técnica de dos incisiones?", "Anterior y lateral (por incisión anterolateral), y posterior superficial y profundo (por incisión posteromedial)."),
                card("¿Cuáles son los cinco signos duros de lesión vascular periférica traumática que exigen exploración quirúrgica directa?", "Hemorragia pulsátil activa, hematoma expansivo/pulsátil, soplo o frémito palpable, ausencia franca de pulso y signos de isquemia distal (6 P)."),
                card("¿Qué umbral de índice tobillo-brazo o arterial de extremidad lesionada en trauma indica angiotomografía?", "Un índice menor de 0.9; si es >=0.9 con exploración sin signos duros ni lesión focal basta vigilancia seriada."),
                card("¿Qué conducto se prefiere para injerto arterial traumático en una herida contaminada y de qué lado se toma?", "Vena safena mayor autóloga invertida obtenida de la extremidad contralateral sana."),
                card("¿Por qué resulta funcionalmente superior una amputación transtibial frente a una transfemoral cuando la perfusión lo permite?", "Conservar la articulación de la rodilla reduce drásticamente el gasto energético de la marcha y mejora la rehabilitación con prótesis."),
                card("¿En qué consiste el manejo quirúrgico en dos tiempos de una gangrena húmeda con sepsis grave?", "Primero amputación abierta en guillotina para controlar el foco séptico; después, con paciente estable y herida limpia, cierre definitivo en un segundo tiempo."),
                card("¿Qué criterios comprende la 'regla de los 6' para considerar madura una fístula arteriovenosa de hemodiálisis?", "A las 6 semanas: flujo >=600 mL/min, diámetro >=6 mm y profundidad <=6 mm desde la piel (con segmento recto punzionable adecuado)."),
                card("¿Qué es el síndrome de robo isquémico en una fístula arteriovenosa y cuál es su tratamiento si aparece necrosis o déficit motor?", "Hipoperfusión distal de la mano por desvío del flujo arterial hacia la vena de baja resistencia; casos graves exigen revascularización (DRIL, PAI, banding) o ligadura de la fístula."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 69 años con fibrilación auricular acude por dolor intenso, palidez y frialdad de pierna izquierda de 4 horas. Muestra pérdida sensitiva en dorso del pie, debilidad leve para dorsiflexión, señal Doppler arterial inaudible y señal venosa audible en tobillo. ¿Cuál es la clasificación y conducta inmediata?",
                    [
                        "Rutherford I; solicitar angiotomografía ambulatoria y citar en 48 horas",
                        "Rutherford IIb; iniciar heparina no fraccionada IV de inmediato y trasladar de emergencia a revascularización sin retrasos por imagen prolongada",
                        "Rutherford III; programar amputación supracondílea primaria",
                        "Trombosis venosa superficial; alta con compresión elástica e ibuprofeno",
                    ],
                    1,
                    "La debilidad motora con pérdida sensitiva más allá de los dedos y Doppler venoso audible definen Rutherford IIb: requiere heparina IV y revascularización emergente inmediata.",
                ),
                preg(
                    "Una mujer de 78 años consulta 30 horas después de dolor súbito en pierna derecha. Tiene parálisis rígida de tobillo y dedos, anestesia total por debajo de rodilla, piel moteada fija que no blanquea y ausencia de señales Doppler arterial y venosa. ¿Qué acción evita una catástrofe metabólica?",
                    [
                        "Realizar amputación primaria en lugar de revascularizar para evitar rabdomiólisis fulminante, hiperkalemia y paro cardiaco por reperfusión",
                        "Efectuar embolectomía de Fogarty rápida y cierre de herida sin fasciotomía",
                        "Infundir trombólisis dirigida por catéter durante 72 horas",
                        "Esperar 5 días a que se delimite la gangrena seca antes de iniciar anticoagulación",
                    ],
                    0,
                    "En Rutherford III (isquemia irreversible) el músculo ya está necrótico; revascularizar libera potasio, ácido y mioglobina generando choque y arritmias letales.",
                ),
                preg(
                    "Concluyes una embolectomía poplítea exitosa en un paciente con 7 horas de isquemia aguda Rutherford IIb y ahora percibes la pantorrilla tensa pese a pulso pedio palpable. ¿Cuál es el paso obligatorio antes de salir de quirófano?",
                    [
                        "Cerrar exclusivamente la arteriotomía porque el pulso pedio descarta síndrome compartimental",
                        "Colocar vendaje compresivo apretado sobre toda la pierna durante 48 horas",
                        "Realizar fasciotomía descompresiva amplia de los cuatro compartimentos mediante dos incisiones e hidratar para prevenir mioglobinuria",
                        "Administrar furosemida en bolo único sin vigilar potasio ni creatinfosfocinasa",
                    ],
                    2,
                    "Un pulso distal palpable no excluye síndrome compartimental: tras 7 horas de isquemia IIb la fasciotomía de 4 compartimentos salva músculo y nervios.",
                ),
                preg(
                    "Un paciente de 30 años sufre herida por arma blanca en la cara medial del muslo sin hemorragia activa actual ni hematoma expansivo. Tiene pulsos distales presentes, pero el índice tobillo-brazo de la extremidad lesionada es de 0.72. ¿Cuál es el paso diagnóstico siguiente?",
                    [
                        "Egreso inmediato porque existen pulsos distales palpables",
                        "Exploración abierta ciega de todo el trayecto muscular del muslo sin estudios",
                        "Ligadura profiláctica de la arteria femoral superficial",
                        "Solicitar angiotomografía arterial de la extremidad por índice tobillo-brazo <0.9",
                    ],
                    3,
                    "Incluso con signos blandos y pulsos palpables, un índice arterial <0.9 indica lesión vascular oculta probable y exige angiotomografía.",
                ),
                preg(
                    "Un motociclista presenta fractura abierta conminuta de fémur y sección completa de la arteria femoral superficial con paciente hipotérmico y acidótico. ¿Cuál es el orden táctico óptimo en control de daños?",
                    [
                        "Insertar shunt vascular intraluminal temporal para perfundir la pierna mientras ortopedia coloca fijación externa, y reconstruir definitivamente después con safena contralateral",
                        "Realizar sutura ósea definitiva de 4 horas dejando la arteria pinzada durante todo el procedimiento",
                        "Amputar sobre el fémur inmediatamente sin intentar reperfusión",
                        "Colocar prótesis vascular de PTFE directamente sobre la fractura abierta contaminada",
                    ],
                    0,
                    "El shunt temporal restaura el flujo de inmediato, permite la fijación ortopédica estable y pospone la reconstrucción definitiva con injerto autólogo hasta estabilizar al paciente.",
                ),
                preg(
                    "En una amputación transtibial electiva por isquemia crónica, ¿cuál detalle técnico reduce el riesgo de dehiscencia del muñón y de neuroma doloroso?",
                    [
                        "Suturar los colgajos cutáneos con máxima tensión y seccionar los nervios al ras de la piel",
                        "Crear colgajos bien vascularizados libres de tensión, biselar bordes óseos y seccionar los nervios con tracción suave para que se retraigan proximalmente",
                        "Dejar el peroné sobresaliendo 3 cm más allá de la tibia para soporte directo",
                        "Mantener los troncos nerviosos suturados al borde cutáneo de la cicatriz",
                    ],
                    1,
                    "El cierre libre de tensión preserva perfusión dérmica y la sección proximal alta de nervios evita neuromas atrapados en la zona de carga protésica.",
                ),
                preg(
                    "Un paciente de 55 años con enfermedad renal crónica estadio 5, diestro y con mapeo venoso ecográfico óptimo bilateral (arteria radial 2.4 mm, vena cefálica 3.0 mm), acude para planeación de su primera fístula arteriovenosa. ¿Qué localización recomiendas primero?",
                    [
                        "Injerto protésico femorofemoral bilateral de primera intención",
                        "Fístula braquiobasílica derecha en el brazo dominante",
                        "Fístula arteriovenosa radiocefálica en el brazo izquierdo no dominante",
                        "Catéter venoso central tunelizado permanente femoral derecho",
                    ],
                    2,
                    "Priorizar el miembro no dominante de distal a proximal (radiocefálica antes que braquiocefálica) maximiza el capital venoso futuro del paciente renal.",
                ),
                preg(
                    "Siete semanas después de construir una fístula braquiocefálica izquierda, el paciente refiere mano izquierda fría, dolor intenso en dedos durante la diálisis y una pequeña úlcera necrótica en el pulpejo índice que mejora al comprimir brevemente la fístula. ¿Cuál es el diagnóstico?",
                    [
                        "Maduración normal según la regla de los 6",
                        "Trombosis aguda completa de la vena cava superior",
                        "Celulitis erisipeloide aislada sin trastorno hemodinámico",
                        "Síndrome de robo isquémico grave que requiere intervención vascular (revascularización DRIL/PAI/banding o ligadura)",
                    ],
                    3,
                    "La mejoría al comprimir la fístula con dolor y necrosis digital confirma síndrome de robo isquémico grado avanzado; requiere corrección quirúrgica pronta para evitar pérdida digital.",
                ),
            ],
            "caso": {
                "titulo": "Rescate de extremidad en isquemia aguda por embolia femoral",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a urgencias un hombre de 73 años con antecedente de fibrilación auricular no anticoagulada por dolor súbito e intenso en pierna derecha desde hace 5 horas. Tiene pie pálido y frío, ausencia de pulsos desde la femoral común, parestesias por encima del tobillo, debilidad leve de dorsiflexión y Doppler venoso aún audible. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {"t": "Clasificar como Rutherford IIb, administrar bolo de heparina no fraccionada IV y activar quirófano de emergencia para embolectomía", "ok": True, "ir": "n2", "fb": "Excelente: anticoagulas al instante y no retrasas el rescate en una extremidad inmediatamente amenazada."},
                            {"t": "Indicar amputación primaria inmediata porque existe debilidad leve", "ok": False, "ir": "n1", "fb": "Error grave: el déficit parcial con Doppler venoso audible es Rutherford IIb, salvable mediante revascularización emergente."},
                            {"t": "Administrar solo analgésicos y programar consulta externa con angiología la próxima semana", "ok": False, "ir": "n1", "fb": "Condena al paciente a necrosis irreversible y pérdida de la extremidad."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano realizas abordaje femoral común derecho, controlas las ramas y practicas arteriotomía transversal en arteria blanda. ¿Cómo ejecutas la extracción del émbolo con catéter balón de Fogarty?",
                        "opciones": [
                            {"t": "Inflar el balón al volumen máximo antes de avanzarlo distalmente para empujar el coágulo hacia el pie", "ok": False, "ir": "n2", "fb": "Riesgo severo de rotura y disección arterial; el catéter siempre se avanza desinflado más allá del émbolo."},
                            {"t": "Avanzar el catéter desinflado distalmente, inflar suavemente sin sobreinflar y retirar lento hasta obtener buen flujo proximal y reflujo distal", "ok": True, "ir": "n3", "fb": "Técnica limpia y segura: extraes el émbolo protegiendo el endotelio y evitas hiperplasia intimal posterior."},
                            {"t": "Utilizar un balón de 8 Fr para arterias tibiales distales", "ok": False, "ir": "n2", "fb": "Calibre desproporcionado que perfora inmediatamente la arteria tibial."},
                        ],
                    },
                    "n3": {
                        "texto": "Recuperas abundante material embólico, reaparece pulso poplíteo y señal pedía, pero al palpar la pierna notas compartimentos duros y tensos tras 6 horas totales de isquemia. ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {"t": "Fasciotomía profiláctica de los 4 compartimentos por dos incisiones y vigilancia estricta de mioglobinuria y potasio", "ok": True, "ir": "fin", "fb": "Decisión R3 ejemplar: salvas la función neuromuscular de la pierna y previenes falla renal por reperfusión."},
                            {"t": "Aplicar hielo intenso y vendaje elástico compresivo sobre la pantorrilla", "ok": False, "ir": "n3", "fb": "Aumenta todavía más la presión intracompartimental y acelera la necrosis muscular."},
                            {"t": "Cerrar la incisión femoral y egresar a piso sin vigilancia renal ni compartimental", "ok": False, "ir": "n3", "fb": "Peligroso: el síndrome compartimental y la hiperkalemia por rabdomiólisis suelen desarrollarse en las primeras horas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste estadificación Rutherford IIb, anticoagulación precoz, embolectomía gentil con Fogarty y fasciotomía oportuna.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESVS — Clinical Practice Guidelines on the Management of Acute Limb Ischaemia", "anio": 2020, "url": "https://doi.org/10.1016/j.ejvs.2019.09.006"},
                {"nombre": "ESVS — Vascular Access: Clinical Practice Guidelines", "anio": 2018, "url": "https://doi.org/10.1016/j.ejvs.2018.02.001"},
                {"nombre": "KDOQI — Clinical Practice Guideline for Vascular Access: 2019 Update", "anio": 2020, "url": "https://doi.org/10.1053/j.ajkd.2019.12.001"},
                {"nombre": "EAST — Evaluation and Management of Penetrating Lower Extremity Arterial Trauma", "anio": 2012, "url": "https://doi.org/10.1097/TA.0b013e31827018e4"},
                {"nombre": "WTA — Evaluation and Management of Peripheral Vascular Injury (Part II)", "anio": 2013, "url": "https://doi.org/10.1097/TA.0b013e3182994b48"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b6-emergencia-cirrotico-fragil",
            "numero": 4,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Cirugía de emergencia en el paciente cirrótico y anciano frágil",
            "subtitulo": "Child-Pugh, MELD-Na y VOCAL-Penn, hipertensión portal intraoperatoria, coagulopatía reequilibrada, hernia umbilical/colecistitis en Child C, escala CFS y proporcionalidad",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tablero de riesgo con Child-Pugh, MELD-Na y VOCAL-Penn, hemostasia reequilibrada sin transfundir plasma ciego, manejo de ascitis y escala clínica de fragilidad geriátrica",
            "preguntaInicial": "A las tres de la mañana te solicitan operar de urgencia a un cirrótico Child C (MELD-Na 24, INR 2.3, plaquetas 62,000/µL) con colecistitis aguda litiásica y a una mujer de 86 años con CFS 7 y perforación diverticular: ¿por qué transfundir plasma para corregir el INR puede empeorar al cirrótico y qué alternativa proporcional protege mejor a ambos pacientes?",
            "resumen": {
                "intro": "Operar de emergencia a un paciente con cirrosis descompensada o a un adulto mayor frágil multiplica la mortalidad frente al paciente estándar. En el nivel R3 la excelencia quirúrgica no solo consiste en dominar la técnica frente a hipertensión portal y ascitis a tensión, sino también en estimar el riesgo con VOCAL-Penn y escala clínica de fragilidad para ofrecer intervenciones proporcionales.",
                "secciones": [
                    {
                        "titulo": "Estratificación de riesgo quirúrgico en cirrosis: Child-Pugh, MELD-Na y VOCAL-Penn",
                        "rotulos": [
                            "Clasificación Child-Pugh",
                            "MELD y MELD-Na",
                            "Limitaciones del modelo Mayo",
                            "Ventajas de VOCAL-Penn",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b6-svg-cirrotico-fragil",
                            "Marco decisional de alto riesgo: estratificación VOCAL-Penn, ascitis, hemostasia cirrótica reequilibrada, fragilidad CFS y proporcionalidad.",
                        ),
                        "puntos": [
                            "La clasificación de Child-Turcotte-Pugh integra bilirrubina, albúmina, INR, ascitis y encefalopatía. En cirugía abdominal mayor de urgencia la mortalidad perioperatoria histórica ronda 10 % en Child A, 30 % en Child B y 75–82 % en Child C, obligando a replantear cualquier procedimiento no salvador. Aunque útil al pie de cama por su rapidez, incluye variables subjetivas como el grado clínico de ascitis o encefalopatía que varían entre evaluadores.",
                            "El puntaje MELD y su versión MELD-Na (bilirrubina, INR, creatinina y sodio sérico) ofrecen una escala continua más objetiva; valores >15 indican riesgo quirúrgico alto y >20 mortalidad prohibitiva que suele demandar alternativas no quirúrgicas o estabilización hepatológica previa. Cada punto adicional por encima de 10 incrementa de forma no lineal las complicaciones sépticas, hemorrágicas y renales posoperatorias.",
                            "El puntaje de la Clínica Mayo estima mortalidad a 7, 30 y 90 días incluyendo edad y clase ASA, pero tiende a sobreestimar el riesgo en cohortes modernas al no diferenciar el tipo anatómico de intervención ni el estado nutricional reciente. Aun así, sigue siendo útil como referencia rápida cuando faltan variables de laboratorio específicas necesarias para calcular modelos más completos.",
                            "El modelo VOCAL-Penn (2021) representa el estándar contemporáneo porque combina edad, albúmina, bilirrubina, plaquetas, IMC, etiología hepática, ASA, urgencia y categoría quirúrgica específica, logrando mejor calibración para informar decisiones compartidas con la familia. Antes de cualquier decisión invasiva conviene descartar peritonitis bacteriana espontánea mediante paracentesis diagnóstica cuando exista fiebre, dolor difuso, deterioro renal o encefalopatía inexplicada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 60 años con cirrosis metabólica Child-Pugh B (MELD-Na 16, plaquetas 68,000/µL, albúmina 2.8 g/dL) acude por dolor abdominal y fiebre con ascitis. ¿Qué estudio diagnóstico inmediato evita una laparotomía catastrófica innecesaria?",
                            "respuesta": "Una paracentesis diagnóstica con conteo celular y cultivos. Si los polimorfonucleares en ascitis son >=250/µL sin perforación ni colección focal en tomografía, se trata de peritonitis bacteriana espontánea cuyo manejo es médico con antibióticos IV y albúmina (no cirugía exploradora).",
                        },
                    },
                    {
                        "titulo": "Hipertensión portal intraoperatoria y manejo de la ascitis a tensión",
                        "rotulos": [
                            "Circulación hiperdinámica",
                            "Várices umbilicales y de pared",
                            "Evitar exceso de NaCl",
                            "Cierre hermético sin drenajes",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-cirrosis-hipertension-portal",
                            "Fisiopatología de la hipertensión portal, circulación esplácnica hiperdinámica y colaterales portosistémicas de alto riesgo hemorrágico.",
                        ),
                        "puntos": [
                            "La cirrosis avanzada genera vasodilatación esplácnica mediada por óxido nítrico con volumen circulante efectivo bajo y activación crónica del eje renina-angiotensina-aldosterona. El anestesiólogo y el cirujano deben evitar bolos liberales de solución salina 0.9 %, que agravan la acidosis, el edema visceral y la ascitis refractaria. Cuando se requiere soporte vasopresor para mantener perfusión renal, la norepinefrina o la terlipresina protegen mejor la hemodinamia esplácnica que la sobrecarga hídrica.",
                            "Durante la entrada abdominal se atraviesan colaterales portosistémicas dilatadas en la pared y una vena umbilical recanalizada. Las incisiones deben trazar hemostasia meticulosa mediante suturas transfixiantes y energía bipolar, evitando cortar desprevenidamente el ligamento redondo sin doble ligadura. Si existe ascitis abundante, se prefiere realizar una pequeña abertura controlada para aspirarla paulatinamente antes de ampliar la incisión evitando hipotensión súbita.",
                            "Al evacuar ascitis a tensión en quirófano —o por paracentesis previa—, si se extraen más de 5 litros debe reponerse albúmina intravenosa (6 a 8 g por litro evacuado) para prevenir disfunción circulatoria posparacentesis, lesión renal aguda y síndrome hepatorrenal.",
                            "El cierre fascial debe realizarse hermético en planos con sutura continua firme para impedir fuga ascítica e infección retrógrada. Se evitan drenajes abdominales abiertos rutinarios; en el posoperatorio se ajustan restricción moderada de sodio, diuréticos (espironolactona más furosemida) y profilaxis de encefalopatía con lactulosa. Si sobreviene fuga ascítica por la herida pese al cierre hermético, debe descartarse infección, optimizar albúmina/diuréticos y reforzar con puntos de colchonero profundos bajo asepsia estricta.",
                        ],
                    },
                    {
                        "titulo": "Hemostasia reequilibrada: por qué no guiarse solo por el INR",
                        "rotulos": [
                            "Equilibrio hemostático alterado",
                            "Peligro del plasma profiláctico",
                            "Metas de fibrinógeno y plaquetas",
                            "Pruebas viscoelásticas y anemia",
                        ],
                        "puntos": [
                            "La cirrosis reduce simultáneamente factores procoagulantes y anticoagulantes naturales (proteínas C, S y antitrombina), manteniendo un equilibrio frágil. Por ello el INR prolongado no refleja con precisión el riesgo hemorrágico quirúrgico ni protege al paciente contra trombosis venosa portal o sistémica. De hecho, los pacientes cirróticos hospitalizados requieren evaluación cuidadosa para tromboprofilaxis farmacológica o mecánica cuando no existe hemorragia activa grave.",
                            "Transfundir plasma fresco congelado (PFC) de manera rutinaria solo para 'normalizar un INR' aporta mínimo beneficio hemostático, sobrecarga el volumen intravascular, eleva bruscamente la presión portal y paradójicamente incrementa el sangrado variceal y del lecho operatorio. También dificulta la valoración posoperatoria al aumentar el riesgo de lesión pulmonar aguda asociada a transfusión y sobrecarga circulatoria.",
                            "En cirugía mayor se prefiere mantener plaquetas >=50,000/µL (más altas en sangrado activo crítico o neurocirugía) y fibrinógeno >=120–150 mg/dL utilizando crioprecipitado de bajo volumen o concentrado de fibrinógeno si se demuestra hipofibrinogenemia. Los agonistas del receptor de trombopoyetina solo tienen papel en procedimientos electivos diferidos porque requieren días para elevar el recuento plaquetario y no sirven en una urgencia nocturna.",
                            "Las pruebas viscoelásticas (TEG o ROTEM) guían una reposición dirigida al defecto real durante hemorragia activa. Se emplea umbral restrictivo de transfusión eritrocitaria (hemoglobina 7–8 g/dL) para no elevar la presión esplácnica y recordar que la sepsis o la insuficiencia renal precipitan coagulopatía súbita.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un cirrótico Child B requiere laparotomía de urgencia por hernia umbilical estrangulada. Sus laboratorios muestran INR 2.1, plaquetas 72,000/µL y fibrinógeno 190 mg/dL sin sangrado activo. ¿Indicas transfusión profiláctica de 4 unidades de plasma fresco congelado antes de incidir?",
                            "respuesta": "No. En cirrosis la hemostasia está reequilibrada y el INR aislado no predice sangrado; 4 unidades de plasma sobrecargan el volumen, elevan la presión portal y aumentan el riesgo de sangrado y edema pulmonar. Mantén vigilancia clínica y guía cualquier reposición futura con TEG/ROTEM o pérdida activa.",
                        },
                    },
                    {
                        "titulo": "Hernia umbilical estrangulada y colecistitis aguda en cirrosis avanzada",
                        "rotulos": [
                            "Síndrome de Flood y estrangulación",
                            "Cierre y manejo ascítico",
                            "Colecistitis en Child A y B",
                            "Colecistostomía puente en Child C",
                        ],
                        "puntos": [
                            "En el paciente con ascitis tensa la hernia umbilical sufre adelgazamiento cutáneo progresivo hasta ulcerarse y romperse (síndrome de Flood), exponiendo la cavidad peritoneal a peritonitis bacteriana espontánea, choque y necrosis cutánea. La estrangulación o rotura exigen cirugía urgente con antibióticos de amplio espectro y reposición de albúmina. Nunca intentes una reducción forzada a ciegas si la piel luce violácea, ulcerada o existen signos de sufrimiento visceral.",
                            "Durante la reparación herniaria urgente se reseca tejido necrótico y se cierra el defecto de forma primaria y hermética con sutura no absorbible, evitando mallas sintéticas si existe contaminación, necrosis intestinal o fuga ascítica activa. Controlar la ascitis con albúmina y diuréticos (o derivación TIPS selectiva) evita la recidiva precoz.",
                            "En pacientes con cirrosis Child A y Child B compensados sin hipertensión portal severa, la guía WSES 2020 respalda la colecistectomía laparoscópica temprana para colecistitis aguda litiásica; si el lecho vesicular muestra várices densas o fibrosis hostil, una colecistectomía subtotal fenestrada previene hemorragia grave. Conviene emplear energía bipolar fina, evitar tracción brusca sobre el hilio y controlar el sangrado de fosa vesicular con agentes hemostáticos tópicos y sutura cuando sea necesario.",
                            "En cirrosis Child C descompensada o choque séptico con alto riesgo operatorio, la colecistostomía percutánea guiada por ultrasonido (o drenaje endoscópico si hay ascitis masiva) funciona como puente descompresivo mucho más seguro que una colecistectomía abierta de altísima mortalidad. Si existe interposición intestinal o ascitis voluminosa que impida el acceso transhepático seguro, se discute de forma interdisciplinaria drenaje endoscópico transmural o transpapilar de la vesícula.",
                        ],
                    },
                    {
                        "titulo": "Evaluación del anciano frágil: escala clínica de fragilidad (CFS)",
                        "rotulos": [
                            "Fragilidad vs. edad cronológica",
                            "Escala CFS (1 a 9)",
                            "Evaluación geriátrica rápida",
                            "Detección de choque oculto",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-geriatria-investigacion",
                            "Evaluación integral de reserva fisiológica, fragilidad geriátrica y toma de decisiones basada en evidencia clínica proporcional.",
                        ),
                        "puntos": [
                            "En cirugía de emergencia la fragilidad biológica —entendida como pérdida de reserva fisiológica multisistémica— predice mortalidad, complicaciones, delirio y pérdida de independencia mucho mejor que la edad cronológica aislada.",
                            "La Escala Clínica de Fragilidad (CFS, 1 muy en forma a 9 enfermo terminal) se aplica en minutos en urgencias con el familiar o cuidador para estimar el estado basal dos semanas antes del evento agudo: un puntaje >=5 define fragilidad leve, >=6 moderada y >=7 severa. Distinguir el estado basal real de la debilidad aguda provocada por la sepsis evita subestimar la recuperabilidad de un paciente habitualmente independiente.",
                            "La valoración geriátrica rápida revisa cognición basal, sarcopenia, estado nutricional, polifarmacia (en especial anticoagulantes, betabloqueadores y benzodiacepinas) y dependencia previa. Los anticoagulantes orales se revierten sin demora ante emergencia quirúrgica (concentrado de complejo protrombínico y vitamina K o antídotos específicos). El manejo conjunto con geriatría, rehabilitación temprana y nutrición hiperproteica acorta la estancia y mejora el retorno al hogar.",
                            "Recuerda que el anciano hipertenso bajo betabloqueo puede cursar choque hemorrágico o séptico oculto con presión sistólica de 110 mmHg y frecuencia de 82 lpm; la medición temprana de lactato arterial y déficit de base descubre hipoperfusión antes del colapso.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa una paciente de 82 años con CFS 3 (activa y autónoma) frente a un paciente de 74 años con CFS 7 (dependiente total para actividades básicas por demencia avanzada), ambos con obstrucción colónica tumoral. ¿Cómo cambia la estrategia?",
                            "respuesta": "La mujer de 82 años (CFS 3) tiene buena reserva y se beneficia de cirugía curativa o resección estándar; el paciente de 74 años (CFS 7) presenta altísima mortalidad perioperatoria y fragilidad severa, por lo que debe evaluarse stent colónico paliativo, colostomía derivativa breve o confort proporcional.",
                        },
                    },
                    {
                        "titulo": "Prevención de delirium y proporcionalidad terapéutica en urgencias",
                        "rotulos": [
                            "Prevención activa de delirium",
                            "Analgesia y polifarmacia segura",
                            "Comunicación de metas de cuidado",
                            "Intervenciones proporcionales y paliativas",
                        ],
                        "puntos": [
                            "El delirium posoperatorio ocurre hasta en 30–50 % de los ancianos sometidos a cirugía de urgencia y se asocia con mayor estancia, deterioro cognitivo permanente y mortalidad. Su prevención exige protocolo multicomponente desde el ingreso: hidratación, reorientación, lentes y audífonos, sueño respetado y movilización temprana. La aparición súbita de delirium en el día tres o cuatro puede ser el único signo temprano de fuga anastomótica, infección urinaria o neumonía oculta.",
                            "En el manejo del dolor se privilegia analgesia multimodal (paracetamol reglado y bloqueos regionales) reduciendo al mínimo los opioides, evitando benzodiacepinas, anticolinérgicos y difenhidramina, y retirando sondas urinarias y sujeciones tan pronto sea clínicamente seguro. En el cirrótico además deben evitarse antiinflamatorios no esteroideos por riesgo de lesión renal aguda, sangrado digestivo y empeoramiento inmediato de la ascitis y retención de sodio.",
                            "Antes de una laparotomía mayor en paciente cirrótico terminal o anciano con CFS 7–8, el cirujano R3 debe sostener una conversación clara y compasiva sobre objetivos de cuidado: mortalidad esperada, riesgo de ventilación prolongada, dependencia permanente y directivas anticipadas reales del paciente. Hablar en lenguaje directo y libre de tecnicismos evita falsas expectativas y ayuda a que la familia tome decisiones alineadas con la historia y los valores de vida del enfermo.",
                            "Cuando la laparotomía completa resulta fútil, ofrecer proporcionalidad terapéutica —como drenaje percutáneo, colostomía o yeyunostomía derivativa bajo anestesia local o sedación, stent endoscópico o manejo médico de confort— constituye buena práctica quirúrgica, jamás abandono clínico. Documentar con claridad en el expediente las preferencias del paciente, los participantes de la reunión familiar y las metas acordadas alinea al equipo de urgencias, anestesia y terapia intensiva evitando intervenciones contradictorias en turnos subsecuentes.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas de estratificación rápida en cirrosis avanzada y anciano frágil",
                    "columnas": ["Escala / Perfil", "Variables clave", "Interpretación operativa", "Decisión quirúrgica sugerida"],
                    "filas": [
                        ["Child-Pugh C", "Bilirrubina, albúmina, INR, ascitis, encefalopatía", "Mortalidad abdominal mayor ~75–82 %", "Evitar cirugía electiva; usar puente (colecistostomía, drenaje)"],
                        ["MELD-Na >15–20", "Bilirrubina, INR, creatinina, sodio", "Riesgo perioperatorio alto (>15) o muy alto (>20)", "Optimizar ascitis/electrolitos y valorar alternativa menos invasiva"],
                        ["VOCAL-Penn", "Edad, laboratorio, etiología, ASA, urgencia y tipo de cirugía", "Predicción calibrada a 30/90/180 días", "Informar riesgo real específico para decisión compartida"],
                        ["CFS >=5 / >=7", "Estado funcional basal 2 semanas antes", "Fragilidad leve-moderada (>=5) o severa (>=7)", "Bundle antidelirium y proporcionalidad/paliación si CFS 7–8"],
                    ],
                },
                "banderas_rojas": [
                    "Transfundir plasma fresco congelado rutinariamente en un cirrótico para 'normalizar' el INR sin sangrado activo ni guía viscoelástica.",
                    "Infundir exceso de solución salina 0.9 % en ascitis a tensión o evacuar >5 litros sin reposición de albúmina (6–8 g/L).",
                    "Colocar drenajes abdominales abiertos de rutina tras reparar una hernia umbilical cirrótica, favoreciendo fuga ascítica y peritonitis bacteriana.",
                    "Confiar en una presión sistólica de 110 mmHg para descartar choque en un anciano hipertenso bajo betabloqueo sin medir lactato.",
                    "Forzar una laparotomía mayor fútil en un anciano con CFS 7–8 sin conversar previamente sobre metas de cuidado y alternativas paliativas.",
                ],
                "perlas": [
                    "En cirrosis, la hemostasia está reequilibrada: el INR aislado sobreestima el riesgo de sangrado y no protege contra trombosis venosa portal.",
                    "VOCAL-Penn supera a Child-Pugh y MELD aislados porque incorpora el tipo exacto de cirugía y el carácter emergente.",
                    "Al drenar más de 5 litros de ascitis repón 6–8 g de albúmina IV por litro para evitar disfunción circulatoria y síndrome hepatorrenal.",
                    "En colecistitis aguda Child C inestable la colecistostomía percutánea actúa como puente; en Child A/B la laparoscopía temprana es segura.",
                    "La Escala Clínica de Fragilidad (CFS >=5) predice mortalidad y pérdida de independencia mejor que la edad cronológica.",
                    "Evitar benzodiacepinas y anticolinérgicos, retirar sondas pronto y usar analgesia multimodal reduce drásticamente el delirium geriátrico.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al cuarto tema del bloque seis de R3: cirugía de emergencia en el cirrótico y el anciano frágil. Aquí el reto técnico va de la mano del criterio médico: calcular riesgo real, respetar la hemostasia reequilibrada y saber cuándo menos cirugía salva más dignidad y vida.",
                "puentes": [
                    "Iniciemos comparando Child-Pugh, MELD-Na, Mayo y la superior calibración del puntaje VOCAL-Penn en cirugía de urgencia.",
                    "Revisemos cómo entrar al abdomen con hipertensión portal, lidiar con várices de pared y cerrar herméticamente sin drenajes abiertos.",
                    "Desmontemos ahora el mito del INR en cirrosis y precisemos cuándo usar crioprecipitado, plaquetas o pruebas viscoelásticas.",
                    "Abordemos dos urgencias cotidianas en el cirrótico: el síndrome de Flood en hernia umbilical y la colecistitis aguda en Child C.",
                    "Cambiemos de escenario hacia el anciano frágil, aplicando la escala CFS y detectando choque oculto bajo betabloqueo.",
                    "Cerraremos con prevención práctica de delirium y conversación estructurada de proporcionalidad terapéutica y cirugía paliativa.",
                ],
                "cierre": "Un cirujano maduro no se mide solo por lo grande que opera, sino por la precisión con la que adapta el tratamiento al paciente real. Respeta el volumen portal, desconfía del INR aislado, mide la fragilidad y decide junto con la familia.",
            },
            "tarjetas": [
                card("¿Qué mortalidad aproximada histórica conlleva la cirugía abdominal mayor de urgencia en pacientes Child-Pugh A, B y C?", "Aproximadamente 10 % en Child A, 30 % en Child B y 75–82 % en Child C."),
                card("¿Qué ventaja clínica ofrece el modelo VOCAL-Penn (2021) sobre MELD-Na y Child-Pugh para estimar riesgo quirúrgico?", "Integra el tipo específico de cirugía y el carácter urgente junto con albúmina, plaquetas, bilirrubina, edad y ASA, logrando mejor calibración de mortalidad."),
                card("¿Qué dosis de albúmina intravenosa se repone tras evacuar más de 5 litros de ascitis a tensión?", "De 6 a 8 gramos de albúmina por cada litro de ascitis evacuado para prevenir disfunción circulatoria posparacentesis y síndrome hepatorrenal."),
                card("¿Por qué está contraindicado dejar drenajes abdominales abiertos de rutina al cerrar una laparotomía en un cirrótico con ascitis?", "Favorecen fuga ascítica persistente, depleción proteica e infección retrógrada con peritonitis bacteriana secundaria."),
                card("¿Por qué el INR prolongado del paciente cirrótico no predice con fiabilidad el sangrado intraoperatorio?", "Porque la cirrosis reduce paralelamente factores procoagulantes y anticoagulantes naturales (proteínas C y S, antitrombina), creando una hemostasia reequilibrada."),
                card("¿Qué riesgos produce transfundir plasma fresco congelado solo para corregir un INR prolongado en cirrosis?", "Sobrecarga de volumen, aumento agudo de la presión portal, mayor sangrado variceal/operatorio y edema pulmonar sin mejora hemostática real."),
                card("¿Cuáles son las metas habituales de fibrinógeno y plaquetas antes de una cirugía abdominal mayor en un cirrótico?", "Fibrinógeno >=120–150 mg/dL (con crioprecipitado si es bajo) y plaquetas >=50,000/µL."),
                card("¿Qué define al síndrome de Flood en el paciente con cirrosis y ascitis tensa?", "La rotura espontánea de una hernia umbilical ulcerada con salida masiva de líquido ascítico y alto riesgo de peritonitis bacteriana, estrangulación y choque."),
                card("¿Cuál es la alternativa de puente más segura en un paciente Child-Pugh C inestable con colecistitis aguda litiásica?", "La colecistostomía percutánea guiada por ultrasonido (o drenaje endoscópico en ascitis masiva) combinada con antibióticos."),
                card("¿A partir de qué puntaje de la Escala Clínica de Fragilidad (CFS) se define fragilidad leve y fragilidad severa?", "CFS >=5 define fragilidad leve, >=6 moderada y >=7 severa (dependencia completa para actividades personales)."),
                card("¿Por qué un anciano hipertenso bajo betabloqueo puede ocultar un choque séptico o hemorrágico con signos vitales aparentemente normales?", "Porque una presión sistólica de 110 mmHg representa hipotensión relativa y el betabloqueo frena la taquicardia; el lactato y el déficit de base revelan hipoperfusión oculta."),
                card("¿Qué medidas farmacológicas y ambientales claves previenen el delirium posoperatorio en el anciano frágil?", "Evitar benzodiacepinas y anticolinérgicos, usar analgesia multimodal mínima en opioides, retirar sondas pronto, garantizar sueño, lentes/audífonos y movilización temprana."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 58 años con cirrosis por alcohol Child-Pugh C (MELD-Na 22, ascitis moderada) requiere cirugía por hernia umbilical no estrangulada asintomática. ¿Cuál es la mejor conducta?",
                    [
                        "Programar reparación abierta con malla sintética inmediata sin optimizar ascitis",
                        "Evitar cirugía electiva de alto riesgo por mortalidad prohibitiva y optimizar primero ascitis, nutrición y valoración de trasplante o VOCAL-Penn",
                        "Colocar un drenaje intraperitoneal abierto en urgencias durante cuatro semanas",
                        "Transfundir 6 unidades de plasma fresco congelado semanales hasta normalizar el INR",
                    ],
                    1,
                    "En cirrosis Child C la cirugía abdominal mayor conlleva altísima mortalidad; salvo estrangulación o rotura (Flood), debe priorizarse control médico de ascitis y estratificación individualizada.",
                ),
                preg(
                    "Durante una laparotomía urgente por hernia estrangulada en un cirrótico con ascitis masiva se drenan 7 litros de líquido ascítico. ¿Qué reposición debes indicar para prevenir disfunción circulatoria posparacentesis?",
                    [
                        "Infundir únicamente 7 litros de solución salina 0.9 % rápida",
                        "No reponer nada y suspender cualquier diurético por seis meses",
                        "Administrar albúmina IV a razón de 6 a 8 g por litro evacuado y cerrar herméticamente sin drenajes abiertos",
                        "Dejar drenaje de Penrose abierto para salida continua de ascitis",
                    ],
                    2,
                    "Evacuar >5 litros de ascitis exige albúmina IV (6–8 g/L) para proteger el volumen circulante efectivo y la función renal, junto con cierre hermético libre de drenajes abiertos.",
                ),
                preg(
                    "Un paciente cirrótico Child B con sangrado digestivo ya controlado y anemia de 8.4 g/dL va a someterse a laparotomía de urgencia. Su INR es de 2.2, plaquetas de 58,000/µL y fibrinógeno de 145 mg/dL. ¿Qué estrategia de hemoderivados aplicas?",
                    [
                        "No transfundir plasma profiláctico para 'bajar el INR'; reservar hemoderivados guiados por sangrado activo y pruebas viscoelásticas (TEG/ROTEM)",
                        "Administrar 6 unidades de plasma fresco congelado hasta lograr INR 1.0",
                        "Transfundir concentrados eritrocitarios hasta hemoglobina >14 g/dL para mejorar oxigenación",
                        "Administrar plaquetas masivas hasta superar 250,000/µL antes de incidir",
                    ],
                    0,
                    "El INR aislado no predice sangrado en la hemostasia reequilibrada del cirrótico; el plasma profiláctico eleva la presión portal y daña más que ayuda.",
                ),
                preg(
                    "Una mujer de 61 años con cirrosis Child-Pugh C, ictericia intensa, ascitis refractaria y choque séptico leve acude por colecistitis aguda litiásica confirmada. No responde adecuadamente a 24 horas de antibióticos IV. ¿Cuál es la intervención puente más segura?",
                    [
                        "Colecistectomía abierta inmediata con exploración rutinaria de vía biliar",
                        "Hepatectomía segmentaria profiláctica del lecho vesicular",
                        "Suspender antibióticos y egresar con antiespasmódico oral",
                        "Colecistostomía percutánea guiada por ultrasonido (o drenaje endoscópico si ascitis masiva) como puente descompresivo",
                    ],
                    3,
                    "En Child C inestable la colecistectomía conlleva enorme riesgo hemorrágico y séptico; la colecistostomía percutánea descomprime la vesícula con mucha menor mortalidad.",
                ),
                preg(
                    "En un paciente de 84 años con antecedente de hipertensión tratada con metoprolol que llega por trauma abdominal cerrado, la presión arterial es de 112/68 mmHg y la frecuencia cardiaca de 78 lpm. ¿Qué prueba temprana ayuda a descubrir choque oculto?",
                    [
                        "Solicitar únicamente hemoglobina capilar cada 24 horas",
                        "Medir lactato arterial y déficit de base seriados desde la llegada a urgencias",
                        "Confiar en que la frecuencia cardiaca normal excluye sangrado activo",
                        "Administrar antihipertensivo oral para bajar la presión sistólica a 90 mmHg",
                    ],
                    1,
                    "El anciano hipertenso betabloqueado mantiene cifras aparentemente normales pese a hipoperfusión significativa; lactato y déficit de base revelan choque oculto de forma precoz.",
                ),
                preg(
                    "¿Qué herramienta permite cuantificar en minutos la reserva fisiológica basal de un adulto mayor antes de decidir la agresividad de una cirugía de urgencia?",
                    [
                        "Índice de masa corporal aislado",
                        "Número total de años cronológicos multiplicado por diez",
                        "Escala Clínica de Fragilidad (CFS 1–9) basada en el estado funcional dos semanas antes del evento",
                        "Escala visual análoga del dolor únicamente",
                    ],
                    2,
                    "La CFS (1–9) resume el desempeño funcional previo y predice mortalidad, complicaciones y pérdida de independencia mejor que la edad sola.",
                ),
                preg(
                    "Un paciente de 81 años posoperado de urgencia por úlcera perforada desarrolla agitación nocturna. ¿Cuál de las siguientes órdenes médicas resulta más adecuada para prevenir y manejar el delirium posoperatorio?",
                    [
                        "Indicar diazepam IV horario y difenhidramina nocturna de rutina",
                        "Analgesia multimodal ahorradora de opioides, retiro precoz de sondas, lentes/audífonos disponibles y movilización temprana",
                        "Mantener sujeción física continua en las cuatro extremidades durante toda la estancia",
                        "Dejar sonda vesical permanente aunque exista diuresis espontánea normal",
                    ],
                    1,
                    "Las benzodiacepinas, anticolinérgicos, sujeciones y sondas innecesarias precipitan y prolongan el delirium geriátrico; los paquetes no farmacológicos son la base.",
                ),
                preg(
                    "Una paciente de 89 años con demencia severa, postrada en cama (CFS 8) y múltiples comorbilidades llega con perforación colónica extensa, choque séptico avanzado y lactato de 9 mmol/L. Su hija aclara que su madre expresó reiteradamente no desear ventilación prolongada ni terapia intensiva invasiva. ¿Cuál es la conducta quirúrgica más ética y proporcional?",
                    [
                        "Imponer una laparotomía mayor con resección y colectomía total sin considerar los valores previos de la paciente",
                        "Realizar únicamente un lavado peritoneal ciego sin hablar con la familia",
                        "Dar de alta a la paciente al domicilio sin analgesia ni acompañamiento médico",
                        "Establecer conversación estructurada de objetivos de cuidado y alinear un plan proporcional de confort y control de síntomas (evitando cirugía fútil)",
                    ],
                    3,
                    "Cuando la cirugía mayor no restaura vida digna y contradice las metas previas del paciente con CFS 8, la proporcionalidad terapéutica y los cuidados paliativos son el estándar ético.",
                ),
            ],
            "caso": {
                "titulo": "Dos guardias complejas: cirrosis Child C y fragilidad geriátrica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te consultan por un hombre de 54 años con cirrosis Child C (bilirrubina 5.1 mg/dL, albúmina 2.4 g/dL, INR 2.4, plaquetas 56,000/µL, ascitis moderada) que ingresa con dolor periumbilical agudo y hernia umbilical rota con salida continua de ascitis y piel eritematosa necrótica (síndrome de Flood). ¿Cuál es tu conducta inicial?",
                        "opciones": [
                            {"t": "Reanimación con albúmina, antibióticos IV contra PBE/flora cutánea, evitar PFC ciego y preparar reparación urgente hermética sin malla sintética ni drenajes abiertos", "ok": True, "ir": "n2", "fb": "Conducta ejemplar: proteges el volumen portal, previenes peritonitis y preparas cierre seguro."},
                            {"t": "Administrar 6 unidades de plasma fresco congelado primero y retrasar la cirugía hasta INR 1.1", "ok": False, "ir": "n1", "fb": "Peligroso: el plasma sobrecarga la presión portal y el retraso ante rotura herniaria precipita sepsis fatal."},
                            {"t": "Egresar con vendaje estéril simple y cita en consulta externa en 3 semanas", "ok": False, "ir": "n1", "fb": "Inaceptable: el síndrome de Flood expone la cavidad ascítica y causa mortalidad altísima sin intervención."},
                        ],
                    },
                    "n2": {
                        "texto": "Resuelves la hernia umbilical cerrando herméticamente sin tensión ni drenajes y ajustando albúmina y diuréticos. Horas después valoras a una mujer de 85 años (CFS 7, dependiente severa) con obstrucción de colon izquierdo por tumor con perforación contenida y estabilidad relativa. ¿Qué estrategia dialogas con la familia?",
                        "opciones": [
                            {"t": "Laparotomía mayor resectiva con anastomosis primaria obligatoria sin conversar sobre calidad de vida", "ok": False, "ir": "n2", "fb": "Desproporcionado en CFS 7: alto riesgo de fuga, estancia prolongada en UCI y pérdida definitiva de supervivencia funcional."},
                            {"t": "Evaluar VOCAL/riesgo quirúrgico, explicar pronóstico realista y ofrecer alternativa proporcional (derivación breve/stent o cuidado paliativo según valores)", "ok": True, "ir": "n3", "fb": "Excelente juicio clínico R3: alineas evidencia pronóstica, fragilidad y valores de la paciente."},
                            {"t": "Indicar laxantes orales vigorosos para vencer la obstrucción tumoral", "ok": False, "ir": "n2", "fb": "Contraindicado: precipita perforación libre y peritonitis fecal."},
                        ],
                    },
                    "n3": {
                        "texto": "La familia y la paciente optan por una intervención mínima proporcional (derivación descompresiva breve) para controlar el dolor y evitar obstrucción total. ¿Qué orden posoperatoria inmediata protege más su función cognitiva?",
                        "opciones": [
                            {"t": "Protocolo antidelirium: analgesia multimodal con mínimos opioides, sin benzodiacepinas, retiro precoz de sondas y orientación con familia", "ok": True, "ir": "fin", "fb": "Cierre perfecto: evitas delirium posoperatorio y respetas integralmente la proporcionalidad terapéutica."},
                            {"t": "Sedación profunda nocturna con lorazepam horario durante una semana", "ok": False, "ir": "n3", "fb": "Las benzodiacepinas son uno de los principales detonantes de delirium y caídas en el anciano."},
                            {"t": "Sujeción preventiva en cama sin permitir visita familiar ni lentes", "ok": False, "ir": "n3", "fb": "Incrementa gravemente agitación, desorientación y deterioro funcional."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste manejo quirúrgico racional del síndrome de Flood en cirrosis Child C, rechazo al plasma guiado solo por INR, escala CFS y prevención de delirium geriátrico.",
                    },
                },
            },
            "guias": [
                {"nombre": "AASLD — Practice Guidance: Ascites, Spontaneous Bacterial Peritonitis, and Hepatorenal Syndrome", "anio": 2021, "url": "https://doi.org/10.1002/hep.31884"},
                {"nombre": "AAST — Management of Decompensated Cirrhosis in the Surgical ICU", "anio": 2022, "url": "https://doi.org/10.1136/tsaco-2022-000936"},
                {"nombre": "VOCAL-Penn — Risk Prediction Models for Post-Operative Mortality in Cirrhosis (Hepatology)", "anio": 2021, "url": "https://doi.org/10.1002/hep.31460"},
                {"nombre": "WSES — Updated Guidelines for Acute Calculous Cholecystitis", "anio": 2020, "url": "https://doi.org/10.1186/s13017-020-00336-x"},
                {"nombre": "WSES — Guidelines on the Management of Trauma in Elderly and Frail Patients", "anio": 2024, "url": "https://doi.org/10.1186/s13017-024-00537-8"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b6-reintervenciones-abdomen-hostil",
            "numero": 5,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Reintervenciones abdominales y abdomen hostil",
            "subtitulo": "Clasificación de Björck 1–4, ventana segura vs. prohibida, ingreso en zona virgen, enterólisis meticulosa, reparación de enterotomías y manejo de peritonitis terciaria",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estratificación de Björck 1–4 en abdomen abierto, línea temporal de ventanas quirúrgicas, entrada segura en zona virgen, enterólisis cortante y manejo dirigido de peritonitis terciaria",
            "preguntaInicial": "Un paciente de 52 años sometido hace 24 días a laparotomía por sepsis abdominal presenta obstrucción intestinal parcial sin peritonitis ni estrangulación, sobre una cicatriz media previa aún indurada: ¿por qué operar en esta 'ventana prohibida' multiplica el riesgo de fístula enterocutánea y cómo ejecutas el ingreso seguro cuando una urgencia real te obliga a reintervenir?",
            "resumen": {
                "intro": "Entrar a un abdomen reoperado o congelado es una de las pruebas técnicas más exigentes para el cirujano general R3. Un gesto precipitado en la fase inflamatoria o una enterotomía térmica inadvertida transforman una reintervención en una fístula enterocutánea devastadora. Este tema resume la clasificación de Björck, las ventanas temporales, la técnica de enterólisis segura y la estrategia moderna contra la peritonitis terciaria.",
                "secciones": [
                    {
                        "titulo": "Definición y clasificación del abdomen hostil (Björck 1–4 y adherencias)",
                        "rotulos": [
                            "Concepto de abdomen hostil",
                            "Björck grados 1 y 2",
                            "Björck grados 3 y 4",
                            "Escala de adherencias Zühlke",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b6-svg-abdomen-hostil",
                            "Síntesis clínica de abdomen hostil: Björck 1–4, ventanas temporales, ingreso virgen, enterólisis segura y peritonitis terciaria.",
                        ),
                        "puntos": [
                            "El abdomen hostil se define por la pérdida de planos de disección seguros secundaria a adherencias densas vascularizadas, fibrosis cicatricial, peritonitis recurrente o asas fijas en un bloque inflamatorio. Es habitual tras múltiples laparotomías, fugas anastomóticas o abdomen abierto prolongado. Reconocer preoperatoriamente este escenario permite reservar tiempo quirúrgico suficiente, sangre cruzada y apoyo de un segundo cirujano experimentado para reducir la fatiga y los errores técnicos.",
                            "La clasificación modificada de Björck (2016) ordena la gravedad del abdomen abierto: el grado 1 carece de fijación intestinal (1A limpio, 1B contaminado, 1C con fuga entérica); el grado 2 ya desarrolla adherencias progresivas hacia la pared o entre asas (2A limpio, 2B contaminado, 2C con fuga entérica). Identificar correctamente la transición de grado 1 a grado 2 obliga a intensificar la protección visceral antes de perder la oportunidad de cierre fascial directo.",
                            "El grado 3 corresponde al temido 'abdomen congelado' donde el bloque visceral se adhiere firmemente e impide el cierre fascial directo (3A limpio, 3B contaminado). El grado 4 define una fístula enteroatmosférica establecida sobre abdomen congelado, cuya mortalidad e impacto nutricional exigen unidades especializadas. En estas etapas avanzadas la cirugía solo busca controlar sepsis o aislar efluente evitando intentos prematuros de reconstrucción parietal definitiva.",
                            "Para graduar adherencias intraoperatorias se emplea la escala de Zühlke (1: finas fáciles de separar con disección roma; 2: requieren tijera y leve sangrado; 3: firmes vascularizadas con disección cortante cuidadosa; 4: fusión visceral densa con altísimo riesgo de desgarro seromuscular al intentar despegar). Documentar este grado y el mapa anatómico en la nota operatoria facilita enormemente cualquier intervención futura.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el seguimiento de un paciente con abdomen abierto secundario a pancreatitis necrosante infectada encuentras asas intestinales firmemente adheridas en bloque único con una fístula yeyunal superficial descargando bilis directamente sobre la herida granulada. ¿Qué grado Björck es y cuál es la prioridad inmediata?",
                            "respuesta": "Björck grado 4 (fístula enteroatmosférica establecida sobre abdomen congelado). La prioridad es aislar el efluente protegiendo la piel periférica, controlar sepsis, mantener nutrición especializada y evitar cualquier intento precoz de enterólisis total durante 6 a 12 meses.",
                        },
                    },
                    {
                        "titulo": "Momento seguro para reintervenir: evitando la ventana prohibida",
                        "rotulos": [
                            "Ventana temprana (<7–10 días)",
                            "Ventana prohibida inflamatoria",
                            "Ventana tardía segura",
                            "Excepciones vitales obligatorias",
                        ],
                        "puntos": [
                            "En el posoperatorio inmediato (primeros 5 a 7 días, ocasionalmente hasta 10) las adherencias todavía son fibrinosas y avasculares, lo que permite reintervenir separando suavemente asas con los dedos ante una fuga temprana o hemorragia antes de que madure el colágeno. Aun dentro de esta ventana temprana, conviene manipular las anastomosis recién construidas con extrema suavidad para no provocar dehiscencias mecánicas por tracción.",
                            "Entre los días 10–14 y las 6–12 semanas se extiende la 'ventana prohibida': el tejido sufre intensa neovascularización, edema friable y depósito denso de fibroblastos. En abdómenes congelados o con fístula enterocutánea la fase hostil dura incluso 6 a 12 meses hasta que la piel sobre el injerto se vuelve pellizcable (signo del pellizco positivo). Durante esta espera prolongada resulta indispensable optimizar albúmina, oligoelementos y soporte metabólico con nutrición enteral o parenteral individualizada.",
                            "Operar electivamente durante la ventana prohibida multiplica de cinco a diez veces el riesgo de enterotomías inadvertidas, sangrado difuso en capa y fístulas enterocutáneas posoperatorias. Cuando la condición es estable o suboclusiva sin sepsis, conviene diferir con soporte nutricional y descompresión.",
                            "Las únicas excepciones absolutas para entrar en plena ventana prohibida son urgencias vitales no resolubles por drenaje percutáneo: peritonitis difusa por fuga o perforación libre, isquemia intestinal estrangulada, sepsis abdominal no drenable, hemorragia incontrolable o síndrome compartimental abdominal. Cuando sea necesario entrar bajo esas circunstancias, la meta operatoria es estrictamente salvar la vida y controlar el foco, no ejecutar reconstrucciones electivas ni enterólisis exhaustivas innecesarias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente dado de alta hace 5 semanas tras resección por peritonitis fecal acude por suboclusión intestinal por adherencias sin fiebre, leucocitosis ni signos de peritonitis. ¿Indicas laparotomía inmediata o manejo conservador?",
                            "respuesta": "Manejo conservador (ayuno, SNG, fluidos, seguimiento clínico y prueba con contraste hidrosoluble si procede), porque se encuentra en plena ventana prohibida inflamatoria; entrar sin signos de estrangulación ni sepsis multiplica el riesgo de enterotomías y fístula.",
                        },
                    },
                    {
                        "titulo": "Ingreso abdominal seguro lejos de la cicatriz previa",
                        "rotulos": [
                            "Planeación con imagen previa",
                            "Acceso en zona virgen",
                            "Entrada abierta controlada",
                            "Islote peritoneal protector",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación estricta del campo estéril, planificación de acceso en zona virgen y prevención de contaminación cruzada en reintervenciones.",
                        ),
                        "puntos": [
                            "Antes de incidir debe revisarse meticulosamente la tomografía computarizada previa (y notas operatorias previas) para mapear asas pegadas a la pared, mallas sintéticas antiguas, vasos epigástricos y estomas, eligiendo el punto de acceso más seguro con colchón graso o libre de intestino adherido. Una nota operatoria previa que detalle si se colocó malla intraperitoneal orienta hacia planos altamente adherentes y previene perforaciones inmediatas.",
                            "Nunca se entra a través del centro de la cicatriz antigua ni se inserta aguja de Veress o trocar óptico a ciegas sobre línea media reoperada. El acceso debe realizarse en zona virgen: 3–5 cm craneal o caudal a los extremos de la cicatriz previa, o mediante incisión transversal en hipocondrio/flanco si existen múltiples laparotomías.",
                            "Tanto en laparotomía abierta como en laparoscopía se privilegia entrada bajo visión directa (técnica abierta de Hasson en zona virgen, verificando el signo del deslizamiento visceral por ultrasonido antes del puerto inicial). Al abrir fascia se traccionan los bordes hacia arriba con pinzas de Kocher antes de tocar el peritoneo, protegiendo las asas subyacentes con el dedo índice al prolongar la incisión.",
                            "Cuando un asa intestinal queda fusionada a la fascia cicatricial sin plano identificable, nunca debe tirarse ni pelar la pared intestinal: es mucho más seguro dejar un pequeño islote de peritoneo o fascia posterior pegado a la serosa del intestino y liberar alrededor en tejido sano.",
                        ],
                    },
                    {
                        "titulo": "Enterólisis meticulosa y reparación inmediata de enterotomías",
                        "rotulos": [
                            "Disección cortante sin energía térmica",
                            "Inspección sistemática total",
                            "Reparación inmediata en un plano",
                            "Prevención de fístula enterocutánea",
                        ],
                        "puntos": [
                            "La enterólisis se ejecuta con paciencia mediante tracción y contratracción delicadas, usando disección cortante precisa con tijera Metzenbaum o bisturí frío dirigido hacia la pared o la grasa, alejando la punta del borde seroso. Debe evitarse electrocauterio monopolar directo cerca del intestino porque produce quemadura térmica tardía que se perfora a los 4–7 días. Humedecer periódicamente los planos fibrosos con solución salina tibia facilita distinguir la cápsula adherencial de la verdadera serosa intestinal.",
                            "No basta con liberar 'lo que estorba': al terminar la disección se realiza una inspección meticulosa bidireccional desde el ligamento de Treitz hasta la válvula ileocecal (y el colon expuesto), revisando la cara mesentérica y antimesentérica para descubrir cualquier desgarro seromuscular o perforación pequeña. En caso de sospechar una lesión puntiforme oculta en un segmento crítico, comprimir suavemente con gasa limpia descubre microfugas biliares o entéricas.",
                            "Toda lesión seromuscular profunda o enterotomía completa se repara de inmediato con sutura absorbible monofilamento o trenzada 3-0 o 4-0 (en un plano seromuscular extramucoso transversal si es amplia para evitar estenosis). Si un segmento corto quedó multiperforado o desvitalizado conviene resecar y anastomosar (o derivar si hay choque).",
                            "Las enterotomías inadvertidas no detectadas ni reparadas representan la causa número uno de fístula enterocutánea, sepsis abdominal tardía y muerte (20–30 %) tras una reintervención difícil. Dedicar veinte minutos extra a revisar cada centímetro expuesto ahorra meses de hospitalización.",
                        ],
                        "ejercicio": {
                            "pregunta": "Al liberar un asa yeyunal adherida a una cicatriz previa se produce un desgarro seromuscular de 1.5 cm con pequeña perforación puntiforme y se observa contaminación mínima local en paciente estable. ¿Qué haces?",
                            "respuesta": "Reparas de inmediato en ese mismo instante (o marcas con hilo largo si aún faltan segundos para despegar alrededor, nunca al final sin repararla) mediante cierre transversal con sutura extramucosa/seromuscular 3-0 o 4-0, previniendo fuga oculta y fístula enterocutánea.",
                        },
                    },
                    {
                        "titulo": "Irrigación peritoneal racional y manejo de peritonitis terciaria",
                        "rotulos": [
                            "Lavado con salina tibia",
                            "Evitar antisépticos citotóxicos",
                            "Perfil de peritonitis terciaria",
                            "Control de foco dirigido",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Reanimación integral de la sepsis abdominal persistente, control dirigido de foco y optimización antimicrobiana en UCI.",
                        ),
                        "puntos": [
                            "Durante la reintervención se irriga la cavidad con solución salina isotónica al 0.9 % tibia (37–39 °C) para retirar pus espeso, coágulos y residuos entéricos visibles sin provocar hipotermia ni coagulopatía. No deben emplearse volúmenes desproporcionados a presión que diseminen bacterias hacia espacios sanos ni antisépticos peritoneales citotóxicos. Al concluir cada cuadrante se aspira por completo el exceso de líquido residual para no diluir macrófagos peritoneales ni favorecer abscesos interasas.",
                            "La peritonitis terciaria se define como la persistencia o recurrencia de infección intraabdominal más de 48 horas después de un control de foco aparentemente exitoso de peritonitis secundaria, frecuente en pacientes sépticos prolongados o inmunosuprimidos en cuidados intensivos.",
                            "Su microbiología vira hacia patógenos oportunistas y multidrogorresistentes: Enterococcus resistente, Pseudomonas aeruginosa, Acinetobacter, enterobacterias BLEE o productoras de carbapenemasas, estafilococos coagulasa negativos y especies de Candida (sobre todo tras perforación gastrointestinal alta o exposición previa a antibióticos de amplio espectro).",
                            "El tratamiento se apoya en cultivos dirigidos, cobertura antimicrobiana y antifúngica racional (desescalada apenas lleguen antibiogramas) y drenaje percutáneo guiado por tomografía de colecciones residuales. Las relaparotomías ciegas programadas repetidas no mejoran supervivencia y agravan las fístulas. Para diferenciar colonización incidental de verdadera infección invasora por Candida se integran estado hemodinámico, factor de perforación alta, ausencia de respuesta antibacteriana y muestras tomadas por punción estéril o intraoperatoria (nunca de drenajes crónicos expuestos al ambiente).",
                        ],
                    },
                    {
                        "titulo": "Estrategias de cierre temporal y prevención del abdomen congelado",
                        "rotulos": [
                            "Relaparotomía a demanda vs. planificada",
                            "Terapia de presión negativa segura",
                            "Tracción fascial dinámica",
                            "Meta: cierre fascial precoz",
                        ],
                        "puntos": [
                            "Salvo en cirugía de control de daños estricta o síndrome compartimental abdominal establecido, la evidencia global WSES respalda la estrategia de relaparotomía a demanda guiada por evolución clínica y tomografía frente a lavados programados cada 48 horas, que destruyen planos e incrementan enterotomías y pérdida de dominio. El monitoreo seriado de procalcitonina, lactato, gasto urinario y disfunción orgánica ayuda a detectar tempranamente al paciente que sí requiere reexploración.",
                            "Cuando resulta indispensable mantener el abdomen abierto se aplica cierre temporal con terapia de presión negativa (tipo ABThera o Bogotá modificada con aspiración), colocando siempre una lámina fenestrada no adherente protectora cubriendo todas las vísceras hasta las gotieras parietocólicas para evitar esponja en contacto directo con asas.",
                            "Asociar tracción fascial dinámica mediada por malla temporal o suturas elásticas de aproximación progresiva impide la retracción lateral de los músculos rectos y eleva sustancialmente la tasa de cierre fascial primario diferido antes de que evolucione a Björck 3 o 4. En cada cambio de curación se revisa integridad visceral, se mide balance hídrico estricto y se ajusta la presión de aspiración a niveles seguros (75–125 mmHg según edema).",
                            "Cada día adicional de abdomen abierto aumenta el riesgo de fístula enteroatmosférica y pérdida proteica; el objetivo prioritario de la UCI y del cirujano R3 es corregir balance hídrico, resolver el foco séptico y cerrar la fascia tan pronto lo permita la presión intraabdominal. Cuando el edema impide el cierre fascial directo, la nutrición enteral temprana —aun con abdomen abierto si no existe isquemia— reduce complicaciones infecciosas y mejora el anabolismo necesario para la cicatrización definitiva.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación modificada de Björck (2016) para abdomen abierto y conducta",
                    "columnas": ["Grado Björck", "Estado de cavidad y asas", "Subtipos", "Prioridad terapéutica"],
                    "filas": [
                        ["Grado 1", "Sin fijación ni adherencias entre asas y pared", "1A limpio, 1B contaminado, 1C fuga entérica", "Cierre fascial primario temprano / TAC con tracción"],
                        ["Grado 2", "Adherencias en desarrollo entre vísceras y pared", "2A limpio, 2B contaminado, 2C fuga entérica", "Protección visceral estricta + tracción fascial dinámica"],
                        ["Grado 3", "Abdomen congelado (bloque visceral adherido)", "3A limpio, 3B contaminado", "Evitar enterólisis forzada; injerto/cierre diferido tardío"],
                        ["Grado 4", "Fístula enteroatmosférica sobre abdomen congelado", "Fístula establecida (alto o bajo gasto)", "Aislamiento de efluente, nutrición y espera 6–12 meses"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una reintervención electiva entre las semanas 2 y 12 posoperatorias (ventana prohibida inflamatoria) sin urgencia vital.",
                    "Ingresar a través de la cicatriz previa o insertar aguja de Veress o trocar óptico a ciegas sobre múltiples laparotomías previas.",
                    "Emplear electrocauterio monopolar directo sobre la serosa intestinal durante enterólisis, causando perforación térmica tardía al día 4–7.",
                    "Colocar esponja de presión negativa directamente sobre las asas intestinales sin lámina fenestrada protectora, induciendo fístula enteroatmosférica.",
                    "Insistir en relaparotomías ciegas y lavados repetidos fútiles en peritonitis terciaria en lugar de control de foco dirigido por imagen y cultivos.",
                ],
                "perlas": [
                    "La ventana segura para reintervenir es <7–10 días o después de 6–12 semanas (6–12 meses tras abdomen abierto o fístula enterocutánea).",
                    "El signo de la piel pellizcable positivo sobre un injerto abdominal sugiere que las adherencias internas ya maduraron lo suficiente para operar.",
                    "Si un asa está fusionada a la pared anterior, dejar un pequeño islote peritoneal adherido a la serosa es más seguro que pelar el intestino.",
                    "Las enterotomías inadvertidas no reparadas son la principal causa de fístula enterocutánea y sepsis grave tras una reintervención abdominal.",
                    "La irrigación peritoneal siempre usa solución salina isotónica tibia (37–39 °C) sin antisépticos citotóxicos ni exceso dañino a presión.",
                    "En peritonitis terciaria sospecha flora resistente y especies de Candida; prioriza drenaje dirigido por TC sobre lavados seriados ciegos.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque seis de Cirugía General R3 con un escenario que todos enfrentaremos en la residencia avanzada: reintervenciones abdominales y abdomen hostil. La diferencia entre salir airoso o crear una fístula enteroatmosférica reside en la paciencia, el calendario y el bisturí frío.",
                "puentes": [
                    "Empecemos definiendo el abdomen hostil con la clasificación de Björck 1 a 4 y la escala de adherencias de Zühlke.",
                    "Revisemos la regla temporal de oro: por qué operar en la ventana temprana o tardía y evitar la ventana prohibida salvo urgencia vital.",
                    "Entremos en técnica operatoria planeando un ingreso seguro en zona virgen, lejos de la cicatriz previa y sin trocares ciegos.",
                    "Veamos cómo ejecutar enterólisis cortante sin quemadura térmica y la inspección sistemática para reparar al instante cualquier enterotomía.",
                    "Analicemos luego el papel racional de la irrigación tibia y el abordaje microbiológico y percutáneo de la peritonitis terciaria.",
                    "Finalicemos con estrategias modernas de abdomen abierto, presión negativa segura y tracción fascial dinámica hacia el cierre precoz.",
                ],
                "cierre": "En abdomen hostil el mejor cirujano es quien sabe cuándo no entrar y, si debe hacerlo, entra en terreno virgen, corta con frío, revisa dos veces cada centímetro y protege la fascia antes de que se congele el abdomen.",
            },
            "tarjetas": [
                card("¿Qué caracteriza a los grados 3 y 4 en la clasificación modificada de Björck (2016) del abdomen abierto?", "Grado 3: abdomen congelado (bloque visceral firmemente adherido); grado 4: fístula enteroatmosférica establecida sobre abdomen congelado."),
                card("¿Cuáles son las ventanas temporales seguras para reintervenir un abdomen y cuál se conoce como 'ventana prohibida'?", "Seguras: temprana (<7–10 días) o tardía (>6–12 semanas; 6–12 meses si abdomen hostil/fístula). Prohibida: inflamatoria densa entre las semanas 2 y 12."),
                card("¿Qué cuatro urgencias vitales obligan a intervenir incluso dentro de la ventana prohibida inflamatoria?", "Sepsis abdominal no drenable percutáneamente, isquemia intestinal, perforación libre con peritonitis difusa y hemorragia incontrolable (o síndrome compartimental)."),
                card("¿Qué signo clínico cutáneo orienta a que un abdomen abierto injertado ya permite reconstrucción segura tardía?", "El signo de la piel pellizcable positivo (el injerto sobre las vísceras ya se separa con suavidad del contenido abdominal subyacente)."),
                card("¿Por qué no debe introducirse aguja de Veress ni trocar óptico ciego sobre una cicatriz media previa?", "Por el altísimo riesgo de perforar asas intestinales adheridas directamente a la cara posterior de la cicatriz; debe accederse en zona virgen bajo visión directa."),
                card("¿Qué gesto técnico evita desgarrar la serosa cuando un asa está íntimamente fusionada a la fascia cicatricial?", "Dejar adherido a la serosa un pequeño islote de peritoneo o fascia posterior en lugar de intentar pelar el plano inexistente."),
                card("¿Por qué debe evitarse el electrocauterio monopolar directo cerca del intestino durante la enterólisis?", "Porque ocasiona lesión térmica oculta de la pared intestinal con necrosis y perforación tardía entre los días 4 y 7 posoperatorios."),
                card("¿Cuál es la causa quirúrgica principal de fístula enterocutánea y sepsis grave tras una reintervención compleja?", "La enterotomía inadvertida o desgarro seromuscular profundo no detectado ni reparado durante la enterólisis."),
                card("¿Qué requisitos debe cumplir la irrigación peritoneal en una reintervención por sepsis abdominal?", "Emplear solución salina isotónica al 0.9 % tibia (37–39 °C), en volumen racional sin exceso a presión ni antisépticos citotóxicos."),
                card("¿Cómo se define la peritonitis terciaria y qué microorganismos son típicos?", "Persistencia/recurrencia de infección intraabdominal >48 h tras control adecuado de peritonitis secundaria; predominan flora resistente (Pseudomonas, Enterococcus, Acinetobacter, BLEE) y Candida."),
                card("¿Por qué la estrategia 'a demanda' guiada por TC supera a las relaparotomías planificadas seriadas en peritonitis grave?", "Evita reoperaciones ciegas fútiles que aumentan daño intestinal, enterotomías, pérdida de dominio y evolución a abdomen congelado."),
                card("¿Qué barrera indispensable debe colocarse entre las asas intestinales y la esponja en la terapia de presión negativa abdominal?", "Una lámina fenestrada no adherente protectora extendida hasta las gotieras parietocólicas para evitar contacto directo y fístula enteroatmosférica."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 59 años se sometió hace 4 meses a abdomen abierto que cicatrizó por segunda intención con injerto cutáneo sobre vísceras; hoy acude con abdomen plano pero todavía se adhiere firmemente el injerto a las asas sin poderse pellizcar. Solicita reconstrucción electiva inmediata de la pared. ¿Qué recomiendas?",
                    [
                        "Programar enterólisis completa inmediata la próxima semana",
                        "Diferir la reconstrucción electiva hasta completar maduración de adherencias (6–12 meses, con signo del pellizco positivo) manteniendo soporte nutricional",
                        "Colocar malla sintética por vía ciega debajo del injerto adherido",
                        "Ejecutar laparoscopía con aguja de Veress a través del centro del injerto",
                    ],
                    1,
                    "Hasta que el injerto sea pellizcable (habitualmente 6–12 meses en abdomen congelado) el riesgo de enterotomías y recurrencia fistulosa en cirugía electiva es prohibitivo.",
                ),
                preg(
                    "Un paciente de 46 años operado hace 3 semanas por peritonitis secundaria presenta distensión, vómito y drenaje purulento localizado de 6 cm en fosa iliaca derecha en la TC, sin peritonitis difusa ni choque. ¿Cuál es la mejor conducta?",
                    [
                        "Drenaje percutáneo guiado por TC más ajuste antibiótico guiado por cultivos, evitando violar la ventana prohibida con laparotomía innecesaria",
                        "Laparotomía media urgente con enterólisis total de Treitz a recto",
                        "Lavados abdominales programados diarios en quirófano durante dos semanas",
                        "Suspender antibióticos y egresar sin drenaje",
                    ],
                    0,
                    "En ausencia de peritonitis difusa o isquemia, el drenaje percutáneo dirigido controla el foco con mínima morbilidad y respeta la ventana prohibida inflamatoria.",
                ),
                preg(
                    "Debes reintervenir de urgencia por perforación libre a un hombre de 64 años con tres laparotomías medias previas. ¿Cuál es la estrategia más segura para entrar a la cavidad peritoneal?",
                    [
                        "Inserción rápida de trocar óptico ciego en el ombligo cicatricial",
                        "Incisión directa agresiva atravesando exactamente la mitad de la cicatriz antigua",
                        "Revisar la TC previa y entrar en zona virgen (craneal o caudal a los extremos cicatriciales o flanco) bajo visión directa, dejando un islote peritoneal si un asa está pegada",
                        "Punción a ciegas con aguja de Veress en la zona más abultada del abdomen",
                    ],
                    2,
                    "Planear con imagen y acceder en zona virgen bajo visión directa evita perforaciones inmediatas en asas adheridas a la cicatriz previa.",
                ),
                preg(
                    "Durante una enterólisis difícil de adherencias grado 3 de Zühlke empleas bisturí frío y tijera Metzenbaum en lugar de electrocauterio monopolar directo junto a la serosa. ¿Qué complicación previenes fundamentalmente?",
                    [
                        "Síndrome de robo isquémico del miembro inferior",
                        "Hemorragia por ruptura de várices esofágicas",
                        "Trombosis aguda del seno cavernoso",
                        "Necrosis térmica tardía de la pared intestinal con perforación y fístula entre los días 4 y 7 posoperatorios",
                    ],
                    3,
                    "La dispersión térmica del electrocauterio monopolar cerca de la pared intestinal provoca perforaciones diferidas días después de la cirugía.",
                ),
                preg(
                    "Al finalizar la liberación de múltiples asas adheridas en una obstrucción mecánica compleja observas dos pequeños desgarros seromusculares profundos y una perforación de 4 mm en íleon medio. ¿Cuál es la acción obligatoria?",
                    [
                        "Repararlos inmediatamente con sutura extramucosa/seromuscular 3-0 o 4-0 y completar inspección sistemática de todo el intestino expuesto",
                        "Dejarlos abiertos porque el peritoneo los sellará espontáneamente",
                        "Aplicar únicamente gel de fibrina sin sutura y cerrar la fascia",
                        "Ignorarlos si el paciente no presenta fiebre durante la cirugía",
                    ],
                    0,
                    "Las enterotomías inadvertidas o no reparadas son la principal causa de fístula enterocutánea y mortalidad elevada tras reintervenciones abdominales.",
                ),
                preg(
                    "Un paciente en UCI con 14 días de estancia por peritonitis fecal posperforación gástrica, tratado previamente con múltiples antibióticos de amplio espectro, desarrolla nuevamente fiebre, leucocitosis y líquido turbio perigástrico persistente tras un drenaje adecuado hace 72 horas. ¿Qué patógeno adicional debes sospechar en esta peritonitis terciaria?",
                    [
                        "Únicamente Streptococcus pyogenes sensible a penicilina oral",
                        "Especies de Candida además de flora bacteriana oportunista multidrogorresistente (Pseudomonas, Enterococcus, BLEE)",
                        "Virus de la influenza tipo B como causa exclusiva",
                        "Parvovirus B19 intraabdominal",
                    ],
                    1,
                    "La peritonitis terciaria cursa con flora seleccionada resistente y Candida spp., especialmente tras perforación digestiva alta y exposición previa a antibióticos.",
                ),
                preg(
                    "En un paciente con abdomen abierto contaminado (Björck 2B) se coloca sistema de presión negativa abdominal. ¿Qué error técnico conduce casi invariablemente a una fístula enteroatmosférica (Björck 4)?",
                    [
                        "Mantener nutrición enteral temprana trófica si el intestino es viable",
                        "Usar tracción fascial dinámica suave para aproximar los bordes",
                        "Aplicar la esponja de presión negativa directamente sobre las asas intestinales sin lámina fenestrada no adherente protectora",
                        "Proteger los bordes cutáneos periostomales con apósitos hidrocoloides",
                    ],
                    2,
                    "El contacto directo de la esponja con succión sobre la serosa intestinal erosiona la pared y provoca fístulas enteroatmosféricas devastadoras.",
                ),
                preg(
                    "Respecto al lavado peritoneal intraoperatorio durante una reintervención por peritonitis secundaria complicada, ¿cuál afirmación es correcta?",
                    [
                        "Debe utilizarse solución salina muy fría para reducir la inflamación local",
                        "Añadir agua oxigenada y yodopovidona concentrada de rutina reduce las adherencias a cero",
                        "El lavado masivo a alta presión hacia cuadrantes limpios garantiza ausencia de abscesos",
                        "Se emplea solución salina isotónica al 0.9 % tibia (37–39 °C) en volumen racional para evacuar detritus visibles sin inducir hipotermia ni daño citotóxico",
                    ],
                    3,
                    "La solución salina tibia evita hipotermia y coagulopatía sin lesionar el mesotelio ni diseminar contaminación hacia zonas vírgenes.",
                ),
            ],
            "caso": {
                "titulo": "Reintervención de alto riesgo en abdomen hostil con sepsis persistente",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un hombre de 55 años operado hace 22 días por diverticulitis perforada presenta fiebre de 38.9 °C, FC 124 lpm y dolor difuso. La TC muestra aire libre nuevo y colección interasas extensa no alcanzable por punción percutánea. ¿Decides reintervenir aunque está dentro de la ventana prohibida?",
                        "opciones": [
                            {"t": "Sí: la perforación libre con peritonitis difusa es excepción vital absoluta; planeas entrada segura en zona virgen lejos de la cicatriz previa", "ok": True, "ir": "n2", "fb": "Criterio R3 correcto: ante fuga libre no drenable debes entrar sin demora, pero planeando la vía más segura."},
                            {"t": "No: bajo ninguna circunstancia puede operarse antes de 12 semanas aunque haya aire libre y choque", "ok": False, "ir": "n1", "fb": "Error mortal: la ventana prohibida nunca detiene una cirugía de salvamento por perforación libre o sepsis incontrolable."},
                            {"t": "Introducir aguja de Veress en el centro de la cicatriz media reciente para explorar por laparoscopía rápida", "ok": False, "ir": "n1", "fb": "Alto riesgo de perforación intestinal inmediata en asas pegadas a la cicatriz."},
                        ],
                    },
                    "n2": {
                        "texto": "Ingresas en zona virgen craneal y descubres adherencias Zühlke grado 3 con un segmento ileal muy adherido y una fuga pequeña de la anastomosis colorrectal. Realizas enterólisis cortante con tijera fría. Antes de cerrar el abdomen, ¿qué pasos obligatorios ejecutas?",
                        "opciones": [
                            {"t": "Colocar agua oxigenada en el peritoneo y omitir revisar el resto del intestino delgado", "ok": False, "ir": "n2", "fb": "Dañino e incompleto: el agua oxigenada lesiona la serosa y omitir la revisión pasa por alto enterotomías ocultas."},
                            {"t": "Inspeccionar sistemáticamente todo el intestino expuesto reparando de inmediato cualquier lesión seromuscular/enterotomía, controlar foco séptico y lavar con salina tibia", "ok": True, "ir": "n3", "fb": "Excelente disciplina operatoria: previenes fístula enterocutánea y controlas la hipotermia intraoperatoria."},
                            {"t": "Cauterizar con monopolar cada punto seroso desnudo", "ok": False, "ir": "n2", "fb": "Produce quemadura térmica tardía con riesgo de perforación al día 4–7."},
                        ],
                    },
                    "n3": {
                        "texto": "Debido al edema intestinal severo decides dejar el abdomen abierto (Björck 2B) con terapia de presión negativa para evitar síndrome compartimental. ¿Cuál es la regla innegociable al colocar el sistema?",
                        "opciones": [
                            {"t": "Interponer lámina fenestrada no adherente protectora cubriendo todas las vísceras hasta las gotieras y planear tracción fascial dinámica para cierre precoz", "ok": True, "ir": "fin", "fb": "Perfecto: evitas fístula enteroatmosférica (Björck 4) y maximizas la probabilidad de cierre fascial primario diferido."},
                            {"t": "Colocar la esponja negra directamente sobre el intestino delgado para 'secar' mejor la cavidad", "ok": False, "ir": "n3", "fb": "Error catastrófico que provoca erosión serosa y fístula enteroatmosférica en pocos días."},
                            {"t": "Programar relaparotomía ciega cada 12 horas por tres semanas aunque el paciente mejore", "ok": False, "ir": "n3", "fb": "Contraindicado: multiplica adherencias, pérdida de dominio y fístulas; reintervén de forma dirigida según evolución."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 6 de Cirugía General R3 completado. Dominaste la lógica de ventanas en abdomen hostil, ingreso seguro en zona virgen, enterólisis cortante, peritonitis terciaria y cierre temporal protector.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES — The Open Abdomen in Trauma and Non-Trauma Patients Guidelines", "anio": 2018, "url": "https://doi.org/10.1186/s13017-018-0167-4"},
                {"nombre": "WSES — Bologna Guidelines for Adhesive Small Bowel Obstruction (ASBO)", "anio": 2018, "url": "https://doi.org/10.1186/s13017-018-0185-2"},
                {"nombre": "WSES/GAIS/SIS-E/WSIS/AAST — Global Clinical Pathways for Intra-Abdominal Infections", "anio": 2021, "url": "https://doi.org/10.1186/s13017-021-00387-8"},
                {"nombre": "GAIS — Intra-Abdominal Infections Survival Guide", "anio": 2024, "url": "https://doi.org/10.1186/s13017-024-00552-9"},
                {"nombre": "WSES — Consensus Paper on the Role of the Open Abdomen in Non-Trauma Patients", "anio": 2017, "url": "https://doi.org/10.1186/s13017-017-0146-1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(6, build_lessons(), anio="R3")
