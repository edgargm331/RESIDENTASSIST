"""Generador de TyO R3 Bloque 1: Trauma de Pelvis y Acetábulo.
Produce apps/study/galeria/tyo-r3-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r3_helpers import card, fig_png, fig_svg, preg, save_r3_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r3-pel-anillo-algoritmo",
        "Fracturas del anillo pélvico: Young-Burgess, Tile y control hemorrágico",
        "85 % sangrado venoso presacro/óseo · Cinturón en trocánteres mayores · Empaquetamiento vs angio",
        [
            ("Young-Burgess", "LC (compresión lateral, #1) · APC (libro abierto, mayor sangrado) · VS (cizallamiento)", "APC II rompe sacroespinoso/sacrotuberoso y SI anterior (diástasis >2.5 cm); APC III rompe todo el complejo SI posterior (inestabilidad rotacional y vertical)."),
            ("Tile (AO/OTA 61)", "Tipo A: estable · Tipo B: rotacionalmente inestable (vertical estable) · Tipo C: ambos", "El complejo ligamentario sacroilíaco posterior (ligamentos SI interóseos y posteriores) actúa como el puente colgante que da 60 % de la estabilidad del anillo."),
            ("Reanimación ATLS", "Cinturón pélvico sobre TROCÁNTERES MAYORES + rotación interna de pies + transfusión 1:1:1", "NUNCA comprimas y repitas maniobra de libro abierto (rompe el coágulo retroperitoneal). Ácido tranexámico 1 g IV en <3 h y activar protocolo de transfusión masiva."),
            ("Paciente Inestable", "eFAST negativo + choque persistente: empaquetamiento preperitoneal (PPP) + fijador/C-clamp", "El 85 % del sangrado es venoso/esponjoso (responde a estabilización + PPP en 20 min); el 10-15 % arterial (glútea superior/pudenda) requiere angioembolización."),
        ],
        nota="Un paciente con APC III o VS que llega hipotenso tiene mortalidad de 25-40 % si se retrasa el cierre de volumen y el empaquetamiento.",
    )
    write_clinical_svg(
        "r3-pel-fijacion-corredores",
        "Fijación definitiva del anillo pélvico: abordajes y corredores óseos",
        "Pfannenstiel · Stoppa modificado · Tornillos iliosacros S1/S2 · Proyecciones fluoroscópicas",
        [
            ("Anillo Anterior", "Pfannenstiel (sínfisis >2.5 cm, placa 6 orificios superior) · Stoppa modificado (rama/cuadrilátera)", "En Pfannenstiel protege vejiga/espacio de Retzius y cordón espermático; en Stoppa identifica y liga la corona mortis (anastomosis ilíaca externa-obturatriz en 30-40 %)."),
            ("Corredor Iliosacro", "Tornillos canulados 6.5-7.3 mm en S1 y S2 · Verificar dismorfismo sacro en TC preoperatoria", "El sacro dismórfico (~40 %) tiene corredor S1 oblicuo y estrecho (riesgo de dañar raíz L5 anterior al ala sacra), pero suele ofrecer un corredor S2 amplio y horizontal."),
            ("Fluoroscopía Clave", "Inlet (AP/posterior: canal espinal y cortical anterior S1) · Outlet (forámenes S1/S2 y techo)", "Lateral verdadera del sacro (líneas densas ilíacas superpuestas): garantiza quedar por debajo y posterior a la pendiente alar ilíaca para no lesionar L5."),
            ("Indicaciones", "Fijación anterior aislada en APC II si SI posterior íntegro; anterior + posterior en APC III/VS/LC III", "En fracturas sacras transforaminales (Denis zona II) conminutas usa tornillo de posición completamente roscado (NO compresión) para evitar atrapar la raíz S1."),
        ],
        nota="La raíz L5 corre pegada a la cortical anterior del ala sacra; perforar hacia anterior en el inlet produce pie caído iatrogénico.",
    )
    write_clinical_svg(
        "r3-pel-acetabulo-letournel",
        "Acetábulo: columnas, líneas radiográficas y clasificación de Judet-Letournel",
        "AP pelvis + Alar (obturatriz del lado opuesto) + Obturatriz · 5 elementales y 5 asociadas",
        [
            ("6 Líneas en AP", "Iliopectínea (col. anterior) · Ilioisquiática (col. posterior) · Techo · Lágrima · Paredes A/P", "La lágrima radiográfica (teardrop) refleja la pared medial/lámina cuadrilátera. El signo de la gaviota (gull sign) indica impactación marginal superomedial en ancianos."),
            ("Proyecciones Judet", "Oblicua OBTURATRIZ (45° elevando cadera enferma): columna anterior + pared posterior", "Oblicua ILÍACA (45° elevando cadera sana): columna posterior + pared anterior + ala ilíaca. El signo de la espuela (spur sign) en obturatriz es patognomónico de ambas columnas."),
            ("5 Elementales", "Pared posterior (#1, ~25-30 %) · Columna posterior · Pared anterior · Columna anterior · Transversa", "La pared posterior suele asociarse a luxación posterior de cadera: reducir en urgencias (<6 h) y buscar fragmentos intraarticulares o impactación marginal en TC."),
            ("5 Asociadas", "T-type · Columna+pared posterior · Transversa+pared posterior · Col. anterior+hemitransversa P · Ambas columnas", "En fractura de ambas columnas ningún segmento articular queda unido al esqueleto axial ('acetábulo flotante'), pero la congruencia secundaria a veces sorprende."),
        ],
        nota="Regla del techo de Matta: un arco de techo >45° en las tres proyecciones (o fractura subcondral fuera de la zona de carga) define estabilidad.",
    )
    write_clinical_svg(
        "r3-pel-abordajes-acetabulo",
        "Abordajes quirúrgicos de acetábulo: selección, ventanas y estructuras en riesgo",
        "Kocher-Langenbeck (posterior) · Ilioinguinal (3 ventanas) · Stoppa modificado + ventana lateral",
        [
            ("Kocher-Langenbeck", "Pared posterior, columna posterior, transversa y T con desplazamiento posterior", "Posición prona o lateral con CADERA EXTENDIDA y RODILLA FLEXIONADA 90° para relajar el nervio ciático. Proteger arteria circunfleja femoral medial conservando el cuadrado femoral."),
            ("Ilioinguinal", "Columna anterior, pared anterior, ambas columnas y anterior + hemitransversa posterior", "3 ventanas: Lateral (ilíaco-psoas, LFCN), Media (psoas-vasos ilíacos externos, nervio femoral) y Medial (vasos-espacio de Retzius, cordón espermático/ligamento redondo)."),
            ("Stoppa Modificado", "Acceso intrapélvico directo a la lámina cuadrilátera, columna anterior y rama superior", "Permite colocar placas de sostén infrapectíneas contra la protrusión medial. Vigilar corona mortis, nervio obturador (en el foramen) y vasos ilíacos externos."),
            ("Meta de Matta", "Reducción anatómica (<1 mm) o imperfecta (1-3 mm) · Pobre (>3 mm) eleva artrosis >50 %", "Evitar tornillos intraarticulares verificando siempre con proyecciones tangenciales y palpación; profilaxis de osificación heterotópica en abordajes posteriores extensos."),
        ],
        nota="La calidad de la reducción articular (<2 mm de escalón) es el predictor más fuerte de supervivencia articular a largo plazo.",
    )
    write_clinical_svg(
        "r3-pel-complicaciones-mapa",
        "Complicaciones en trauma pélvico-acetabular y artroplastia aguda (Fix and Replace)",
        "Urológicas · TVP/TEP · Lesión ciática · Osificación heterotópica · Artrosis postraumática",
        [
            ("Lesión Urológica", "Sangre en meato, hematoma perineal/escrotal o próstata alta -> URETROGRAFÍA RETRÓGRADA", "JAMÁS instalar sonda Foley a ciegas ante sospecha de ruptura uretral. La ruptura vesical extraperitoneal suele tratarse con sonda 14 días; la intraperitoneal requiere reparación quirúrgica."),
            ("TVP y Sangrado", "Incidencia de TVP pélvica hasta 30-60 % sin profilaxis · Riesgo elevado de TEP fatal", "Combinar compresión neumática mecánica desde el ingreso con HBPM en cuanto la hemostasia sea estable. El filtro de vena cava se reserva a contraindicación absoluta de anticoagulación."),
            ("Nervios y OH", "Lesión ciática (rama peronea más vulnerable, 10-20 %) · Osificación heterotópica (Brooker I-IV)", "En lesión ciática postoperatoria inmediata descartar tornillo o atrapamiento en TC urgente. Profilaxis de OH en Kocher-Langenbeck de alto riesgo: indometacina o radioterapia 700 cGy."),
            ("ATC Aguda (Anciano)", "Criterios 'Fix and Replace': >65 años, impactación del techo (gull sign), daño cabeza femoral", "Fijación de columnas para dar soporte + copa de revisión multiorificio cementada o porosa permite carga temprana y evita reoperación por artrosis rápida."),
        ],
        nota="En pelvis y acetábulo el éxito se mide tanto por evitar una sonda mal puesta o un TEP como por una reducción milimétrica.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Fracturas del anillo pélvico
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-pel-anillo-urgencia",
            "titulo": "Fracturas del anillo pélvico",
            "anio": "R3",
            "bloque": 1,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Young-Burgess, Tile, estabilización hemorrágica y empaquetamiento extraperitoneal",
            "minutos": 18,
            "preguntaInicial": "Un motociclista de 34 años llega a sala de choque con TA 74/46 mmHg, FC 132 lpm, eFAST abdominal negativo y radiografía AP de pelvis con diástasis sinfisaria de 4.5 cm y apertura sacroilíaca derecha: ¿cuál es la fuente principal de su hemorragia y qué secuencia de acciones salva su vida en los primeros 30 minutos?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las fracturas inestables del anillo pélvico representan una de las urgencias más letales en traumatología. El residente de tercer año debe dominar no solo las clasificaciones mecánicas de Young-Burgess y Tile, sino la fisiopatología del choque hemorrágico pélvico y la toma de decisiones cronometrada junto a cirugía general y radiología intervencionista: cierre del volumen pélvico, protocolo de transfusión masiva, empaquetamiento preperitoneal extraperitoneal, C-clamp posterior y angioembolización selectiva.",
                "secciones": [
                    {
                        "titulo": "Anatomía biomecánica del anillo pélvico y fuentes de hemorragia",
                        "rotulos": [
                            "El concepto de anillo cerrado: complejo posterior vs estabilizadores anteriores",
                            "Ligamentos del piso pélvico: sacroespinoso (rotación) y sacrotuberoso (vertical)",
                            "Origen de la hemorragia pélvica: 85 % venosa/ósea y 15 % arterial",
                        ],
                        "puntos": [
                            "La pelvis funciona biomecánicamente como un anillo óseo-ligamentario rígido sin estabilidad intrínseca propia en el hueso sacroilíaco: su resistencia depende por completo de los ligamentos. El complejo ligamentario posterior (ligamentos sacroilíacos anteriores, interóseos —los más fuertes del cuerpo humano— y posteriores, junto con el iliolumbar) aporta aproximadamente el 60 % de la estabilidad mecánica del anillo, mientras que la sínfisis del pubis y las ramas ilio/isquiopubianas aportan el 40 % restante. Como en un pretzel rígido, cuando existe desplazamiento significativo en el arco anterior debes buscar obligatoriamente una segunda lesión en el arco posterior.",
                            "Dos ligamentos del piso pélvico dictan la progresión de la inestabilidad en los traumas en libro abierto: el ligamento sacroespinoso (corre horizontalmente de la espina ciática al borde lateral del sacro-cóccix) resiste la rotación externa de la hemipelvis, mientras que el ligamento sacrotuberoso (corre verticalmente de la tuberosidad isquiática al sacro) resiste el cizallamiento vertical y la flexión en plano sagital. Cuando la diástasis sinfisaria supera 2.5 cm se asume la ruptura del ligamento sacroespinoso y de los ligamentos sacroilíacos anteriores.",
                            "La mortalidad en fracturas pélvicas con inestabilidad hemodinámica oscila entre 20 % y 40 %, y su causa inmediata es el sangrado retroperitoneal masivo capaz de alojar más de 3 a 4 litros de sangre sin distensión abdominal evidente. Alrededor del 85 % de esta hemorragia proviene del plexo venoso presacro/perivesical y de las superficies óseas esponjosas fracturadas, mientras que el 10–15 % restante es arterial (ramas de la arteria ilíaca interna, principalmente arteria glútea superior en la escotadura ciática mayor, arteria pudenda interna y arteria obturatriz). Por eso la estabilización mecánica y el taponamiento son prioridad inmediata.",
                        ],
                        "figura": fig_png("r3-pel-nb3-anillo", "Anillo pélvico inestable en libro abierto con plexo venoso presacro hemorrágico y estabilización temporal de control de daños."),
                    },
                    {
                        "titulo": "Clasificación mecanística de Young-Burgess",
                        "rotulos": [
                            "Compresión lateral (LC I, II y III): patrón más frecuente y relación con TCE",
                            "Compresión anteroposterior (APC I, II y III): el libro abierto y mayor requerimiento transfusional",
                            "Cizallamiento vertical (VS) y mecanismo combinado (CM): inestabilidad global",
                        ],
                        "puntos": [
                            "La clasificación de Young-Burgess se basa en el vector de energía del trauma y predice de manera directa tanto el patrón de lesiones asociadas como el riesgo de sangrado masivo. La COMPRESIÓN LATERAL (LC) es el mecanismo más frecuente (~50–65 %) y suele ocurrir por impacto vehicular lateral o atropellamiento: LC I presenta fractura por impactación sacra del lado del impacto con fractura de ramas pubianas (frecuente en ancianos, generalmente estable); LC II añade una fractura en semiluna del ala ilíaca ('crescent fracture') o disrupción SI posterior con rotación interna de la hemipelvis; y LC III ('pelvis barrida por el viento' o windswept pelvis) combina una compresión lateral de un lado con apertura en libro abierto contralateral, reflejando energía extrema.",
                            "La COMPRESIÓN ANTEROPOSTERIOR (APC, ~15–20 %) es la clasificación más temida en urgencias porque genera el mayor volumen de transfusión sanguínea y shock hipovolémico. En APC I la diástasis sinfisaria es <2.5 cm con ligamentos posteriores intactos (estable); en APC II la diástasis supera 2.5 cm, se rompen el ligamento sacroespinoso, sacrotuberoso y los ligamentos sacroilíacos anteriores, pero los ligamentos SI posteriores permanecen intactos como bisagra (inestabilidad rotacional, libro abierto clásico); y en APC III existe disrupción completa de todos los ligamentos SI anteriores y posteriores, con inestabilidad rotacional y vertical total y altísima incidencia de lesión vascular, neurológica y urológica.",
                            "El CIZALLAMIENTO VERTICAL (VS, ~5–10 %, típico de caídas de gran altura sobre una extremidad extendida) produce desplazamiento cefálico de toda la hemipelvis con ruptura completa anterior y posterior (avulsión frecuente de la apófisis transversa de L5 por el ligamento iliolumbar). El mecanismo combinado (CM) suma vectores (frecuentemente LC + VS). Conocer el mecanismo evita errores críticos: por ejemplo, apretar agresivamente un cinturón en una LC con desplazamiento interno severo puede cerrar aún más la hemipelvis sobre las vísceras.",
                        ],
                        "figura": fig_svg("r3-pel-anillo-algoritmo", "Síntesis comparativa de Young-Burgess, Tile y el algoritmo de control de daños en pelvis hemodinámicamente inestable."),
                    },
                    {
                        "titulo": "Clasificación de estabilidad de Tile (AO/OTA 61)",
                        "rotulos": [
                            "Tipo A (61-A): anillo íntegro o avulsiones mecánicamente estables",
                            "Tipo B (61-B): inestabilidad rotacional con estabilidad vertical conservada",
                            "Tipo C (61-C): inestabilidad rotacional y vertical completa del anillo posterior",
                        ],
                        "puntos": [
                            "La clasificación de Tile —adoptada como esqueleto de la clasificación AO/OTA 61— responde a la pregunta quirúrgica clave: ¿en qué planos es inestable el anillo posterior? El Tipo A (61-A) incluye fracturas que no comprometen la integridad del arco posterior ni la transmisión de carga del esqueleto axial hacia las caderas: A1 son avulsiones apofisarias (espina ilíaca anterosuperior, tuberosidad isquiática), A2 fracturas aisladas del ala ilíaca (fractura de Duverney) o ramas sin desplazamiento posterior, y A3 fracturas transversas del sacro por debajo de S2 o cóccix. Su manejo es conservador salvo excepciones.",
                            "El Tipo B (61-B) se define por lesión incompleta del complejo posterior: es ROTACIONALMENTE INESTABLE pero VERTICALMENTE ESTABLE porque el complejo sacroilíaco posterior o el suelo pélvico conservan continuidad parcial. Incluye B1 (libro abierto o APC II unilateral), B2 (compresión lateral con rotación interna ipsilateral o contralateral en asa de balde) y B3 (inestabilidad rotacional bilateral). En estos pacientes el objetivo definitivo es cerrar y estabilizar el arco anterior (y complementar atrás si la apertura o fractura sacra lo exige).",
                            "El Tipo C (61-C) representa la disrupción completa del arco posterior con pérdida total de la estabilidad tanto rotacional como vertical: C1 es unilateral (a través del ilion, articulación SI o sacro), C2 combina una lesión C completa de un lado con una lesión B incompleta contralateral, y C3 implica disrupción completa bilateral (disociación espinopélvica en H o U cuando el sacro se desvincula de ambos ilíacos). Toda lesión Tile C requiere estabilización sólida tanto del complejo posterior como del arco anterior.",
                        ],
                        "figura": fig_svg("r3-pel-anillo-algoritmo", "Relación entre la estabilidad posterior de Tile (A, B y C) y la estrategia de estabilización quirúrgica."),
                    },
                    {
                        "titulo": "Evaluación inicial en sala de choque y cinturón pélvico",
                        "rotulos": [
                            "Exploración dirigida segura: prohibido repetir el bamboleo pélvico",
                            "Colocación exacta del cinturón pélvico o sábana sobre los trocánteres mayores",
                            "Descartar fractura pélvica expuesta y lesiones perineales, rectales o vaginales",
                        ],
                        "puntos": [
                            "La valoración del traumatizado pélvico sigue estrictamente ATLS (ABCDE). Durante la inspección busca equimosis en flancos (signo de Grey-Turner), hematomas escrotales/labiales (signo de Destot), acortamiento o rotación externa asimétrica de extremidades, sangre en el meato uretral y heridas perineales. Una regla de oro absoluta en urgencias es NO realizar maniobras repetidas ni vigorosas de compresión-distracción ('bamboleo pélvico'): solo se realiza una palpación suave única si no hay imagen, pues movilizar el anillo destruye el frágil coágulo venoso retroperitoneal y dispara un resangrado letal.",
                            "Si sospechas inestabilidad pélvica en un paciente hipotenso, aplica de inmediato una sábana o cinturón pélvico comercial centrado EXACTAMENTE sobre los TROCÁNTERES MAYORES (nunca sobre las crestas ilíacas, error muy común que abre aún más la sínfisis y empeora la hemorragia), acompañado de rotación interna de ambos pies atados a nivel de tobillos o rodillas. El cinturón reduce el volumen pélvico, aproxima las superficies óseas sangrantes, estabiliza el coágulo y se retira o cambia por fijación quirúrgica en <24–48 horas para evitar necrosis cutánea sobre los trocánteres.",
                            "Realiza SIEMPRE inspección perineal completa, tacto rectal (tono, sangre, fragmentos óseos palpables) y examen vaginal con espéculo en mujeres con fracturas desplazadas de ramas: una laceración rectal o vaginal comunicada con el foco convierte la lesión en una FRACTURA PÉLVICA EXPUESTA, cuya mortalidad histórica supera 30–50 % y obliga a lavado agresivo, antibióticos de amplio espectro y colostomía derivativa temprana para prevenir sepsis pélvica catastrófica.",
                        ],
                        "figura": fig_png("r3-pel-nb3-anillo", "Estabilización mecánica inmediata del volumen pélvico para favorecer el taponamiento del plexo venoso presacro."),
                        "ejercicio": {
                            "pregunta": "Durante la entrega de guardia observas que al paciente con fractura APC II le colocaron el cinturón pélvico apretado sobre las crestas ilíacas y sigue taquicárdico con TA 82/50 mmHg. ¿Qué error mecánico ocurrió y cómo lo corriges?",
                            "respuesta": "Un cinturón alto sobre las crestas ilíacas ejerce palanca superior que puede abrir la sínfisis e impedir la reducción del anillo; debe reubicarse de inmediato centrado sobre ambos trocánteres mayores, rotar internamente las piernas y repetir control hemodinámico y radiográfico.",
                        },
                    },
                    {
                        "titulo": "Control de daños ortopédico: empaquetamiento extraperitoneal, C-clamp y angioembolización",
                        "rotulos": [
                            "Empaquetamiento pélvico preperitoneal (PPP): control venoso rápido en <20 minutos",
                            "Fijador externo supraacetabular y C-clamp pélvico posterior",
                            "Angioembolización arterial y protocolo híbrido de reanimación (WSES / EAST)",
                        ],
                        "puntos": [
                            "Cuando un paciente con fractura pélvica inestable permanece hemodinámicamente inestable pese a cinturón pélvico y transfusión equilibrada (1:1:1 de concentrados eritrocitarios, plasma y plaquetas más ácido tranexámico 1 g IV), el eFAST abdominal define la ruta: si el eFAST es positivo para hemoperitoneo masivo va directo a laparotomía de control de daños; si el eFAST es negativo, la fuente es retroperitoneal pélvica. En muchos centros de trauma de alto volumen, el EMPAQUETAMIENTO PÉLVICO PREPERITONEAL (PPP) combinado con fijación mecánica rápida es la primera medida salvadora porque tarda menos de 20 minutos en quirófano y controla de inmediato el 85 % del sangrado venoso/óseo mediante una incisión Pfannenstiel o media infraumbilical extraperitoneal colocando tres compresas apretadas a cada lado de la vejiga hacia el espacio presacro sin abrir el peritoneo.",
                            "Para que el empaquetamiento funcione como caja cerrada de taponamiento, el anillo debe quedar mecánicamente rígido mediante un fijador externo anterior (preferentemente con clavos SUPRAACETABULARES —desde la EIAI hacia la escotadura ciática mayor— por su superior densidad ósea y palanca frente a los clavos en cresta ilíaca) o un C-CLAMP PÉLVICO posterior cuando existe disrupción sacroilíaca masiva tipo APC III o VS. Precaución crítica del C-clamp: está CONTRAINDICADO en fracturas conminutas del sacro (riesgo de aplastar raíces sacras) y en fracturas del ala ilíaca (el clavo penetra a la pelvis); las compresas del PPP se retiran y revisan a las 24–48 horas.",
                            "Si tras estabilizar mecánicamente y realizar empaquetamiento preperitoneal persiste inestabilidad hemodinámica, acidosis o requerimiento transfusional continuo (o si la angioTC en el paciente parcialmente respondedor muestra extravasación arterial activa o 'blush'), el paciente pasa a ANGIOEMBOLIZACIÓN selectiva de la arteria ilíaca interna. En casos in extremis (choque refractario con TA <70 mmHg), algunos protocolos consideran el balón de oclusión aórtica endovascular (REBOA en zona III) como puente ultracorto hacia quirófano o angiografía.",
                        ],
                        "figura": fig_svg("r3-pel-anillo-algoritmo", "Flujo de decisiones de control de daños en el choque hemorrágico pélvico: cinturón, eFAST, PPP, fijador/C-clamp y angiografía."),
                    },
                    {
                        "titulo": "Signos de alarma, clasificación de fracturas sacras (Denis) y ventana definitiva",
                        "rotulos": [
                            "Zonas de Denis en fracturas del sacro y riesgo de déficit neurológico",
                            "Disociación espinopélvica (fractura en U o H) y síndrome de Morel-Lavallée",
                            "Momento óptimo para la cirugía definitiva: ventana inmunológica de oportunidad",
                        ],
                        "puntos": [
                            "Las fracturas del sacro acompañan frecuentemente a los patrones inestables y se clasifican por Denis en tres zonas: Zona I (lateral a los forámenes, ala sacra; ~6 % déficit neurológico, principalmente raíz L5), Zona II (transforaminal; ~28 % déficit neurológico, raíces L5–S1, riesgo de ciatalgia si se sobrecomprime) y Zona III (medial a los forámenes, compromete el canal sacro central; >50–60 % riesgo de disfunción vesical, rectal y sexual tipo cauda equina).",
                            "Identifica dos trampas graves que el R3 debe cazar en la TC inicial: primero, la DISOCIACIÓN ESPINOPÉLVICA (fractura sacra bilateral vertical más un trazo transverso en S1–S2 formando una H o U, típica de saltos desde altura o 'suicidal jumper fracture'), que desconecta la columna lumbar del anillo pélvico y requiere fijación lumbopélvica triangular; y segundo, la lesión de MOREL-LAVALLÉE (desenguantamiento cerrado subcutáneo sobre el trocánter mayor o región glútea por cizallamiento, lleno de linfa y sangre), que presenta una tasa altísima de colonización bacteriana y exige desbridamiento/drenaje antes o durante cualquier abordaje quirúrgico sobre esa zona.",
                            "Una vez superada la fase de choque (lactato <2.0 mmol/L, déficit de base normalizado, coagulopatía corregida y sin vasopresores), se programa la fijación definitiva entre los días 3 y 10 post-trauma, antes de que el callo fibroso dificulte la reducción cerrada o abierta a partir de las 2 a 3 semanas.",
                        ],
                        "figura": fig_png("r3-pel-nb3-fijacion", "Transición del control de daños a la reconstrucción definitiva del anillo anterior y posterior."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de clasificación y manejo del anillo pélvico",
                    "columnas": ["Patrón (Young-Burgess / Tile)", "Lesión ligamentaria clave", "Estabilidad", "Manejo inicial y definitivo"],
                    "filas": [
                        ["LC I / Tile A2–B2", "Impactación sacra anterior; complejo SI posterior íntegro", "Generalmente estable (verificar examen bajo anestesia si duda)", "Analgesia y movilización precoz si desplazamiento mínimo; fijación si inestable bajo estrés"],
                        ["APC II / Tile B1 (Libro abierto)", "Sínfisis >2.5 cm + sacroespinoso/sacrotuberoso + SI anterior rotos; SI posterior íntegro", "Inestabilidad rotacional; vertical estable", "Cinturón pélvico trocantérico; placa anterior de sínfisis ± tornillo iliosacro"],
                        ["APC III / Tile C1–C3", "Disrupción completa de todos los ligamentos anteriores y posteriores", "Inestabilidad rotacional y vertical total (sangrado masivo)", "Control de daños (cinturón, PPP, fijador/C-clamp, angio); fijación definitiva anterior + posterior"],
                        ["VS / Tile C (Cizallamiento)", "Avulsión L5 frecuente + desplazamiento cefálico de hemipelvis", "Inestabilidad global + alto riesgo neurológico", "Tracción esquelética distal + control de daños; reducción vertical + tornillos iliosacros/lumbopélvica + placa anterior"],
                    ],
                },
                "banderas_rojas": [
                    "Cinturón pélvico mal colocado sobre las crestas ilíacas en lugar de los trocánteres mayores: agrava la apertura y el sangrado.",
                    "Maniobras repetidas de compresión-distracción ('bamboleo') en paciente inestable: desprenden el coágulo presacro y desencadenan paro hipovolémico.",
                    "Sangre en meato uretral, laceración rectal o vaginal sin detectar: riesgo de ruptura uretral iatrogénica por Foley o sepsis fulminante por pelvis expuesta.",
                    "Colocación de C-clamp posterior en fractura sacra conminuta o de ala ilíaca: riesgo de lesión iatrogénica de raíces sacras o perforación intrapélvica.",
                ],
                "perlas": [
                    "El 85 % del sangrado pélvico es venoso (plexo presacro) u óseo esponjoso; el 10–15 % arterial.",
                    "Una diástasis sinfisaria >2.5 cm indica lesión del piso pélvico y ligamentos sacroilíacos anteriores (APC II).",
                    "La avulsión de la apófisis transversa de L5 es una huella radiográfica de inestabilidad vertical del anillo posterior.",
                    "En fractura pélvica hemodinámicamente inestable con eFAST negativo, prioriza cierre de volumen + empaquetamiento preperitoneal y considera angioembolización si persiste el choque.",
                ],
            },
            "guion": {
                "entrada": "Son las tres de la mañana y entra un motociclista en choque profundo con el eFAST abdominal limpio, pero la radiografía de pelvis muestra un libro abierto de más de cuatro centímetros. Hoy vamos a dominar cómo clasificar el anillo pélvico y exactamente qué hacer minuto a minuto para frenar la hemorragia antes de pensar en placas definitivas.",
                "puentes": [
                    "Empecemos por la mecánica del anillo y por qué la mayoría de estos pacientes sangran del plexo venoso presacro.",
                    "Ahora conectemos el vector del impacto con la clasificación de Young-Burgess para anticipar quién va a requerir transfusión masiva.",
                    "Veamos cómo la clasificación de Tile traduce esas lesiones en estabilidad rotacional y vertical para el quirófano.",
                    "Pasemos a la sala de choque: qué jamás debes hacer al explorar y dónde exactamente va el cinturón pélvico.",
                    "Cuando el cinturón y la transfusión no bastan, toca activar control de daños: empaquetamiento preperitoneal, fijador supraacetabular, C-clamp y angiografía.",
                    "Para cerrar, identifiquemos las zonas de Denis en el sacro, la lesión de Morel-Lavallée y la ventana segura para operar.",
                ],
                "cierre": "Graba tres reglas de oro para la guardia: centra el cinturón en los trocánteres mayores y nunca repitas el bamboleo; recuerda que el 85 por ciento del sangrado es venoso y responde a cerrar volumen más empaquetamiento preperitoneal; y jamás pases por alto una lesión rectal, vaginal o de Morel-Lavallée antes de planear la cirugía definitiva.",
            },
            "guias": [
                {"nombre": "WSES Guidelines: Management of Pelvic Trauma", "anio": 2017, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5241998/"},
                {"nombre": "AO Surgery Reference · Pelvic Ring", "anio": 2024, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/pelvic-ring"},
                {"nombre": "EAST Practice Management Guidelines for Hemorrhage in Pelvic Fracture", "anio": 2011, "url": "https://pubmed.ncbi.nlm.nih.gov/22182896/"},
            ],
            "tarjetas": [
                card(1, "¿Qué porcentaje de la hemorragia en fracturas pélvicas proviene del plexo venoso presacro y superficies óseas?", "Aproximadamente el 85 % (solo 10–15 % es de origen arterial, principalmente ramas de la arteria ilíaca interna)."),
                card(2, "¿Qué umbral de diástasis de la sínfisis del pubis marca la transición de APC I a APC II (libro abierto)?", "Diástasis >2.5 cm, que indica ruptura del ligamento sacroespinoso y de los ligamentos sacroilíacos anteriores."),
                card(3, "¿Qué estructura anatómica constituye el punto de referencia exacto para colocar el cinturón pélvico?", "Centrado sobre ambos trocánteres mayores (nunca sobre las crestas ilíacas), con rotación interna de los pies."),
                card(4, "¿Qué diferencia a Tile tipo B de Tile tipo C?", "Tile B es rotacionalmente inestable pero verticalmente estable (complejo posterior incompleto); Tile C es inestable en rotación y verticalmente (disrupción posterior completa)."),
                card(5, "¿Qué ligamento del piso pélvico resiste principalmente la rotación externa frente al cizallamiento vertical?", "El sacroespinoso resiste la rotación externa; el sacrotuberoso resiste el cizallamiento vertical."),
                card(6, "¿Cuál es el patrón de Young-Burgess más frecuente y cuál se asocia a mayor sangrado masivo?", "El más frecuente es la compresión lateral (LC); el de mayor sangrado y requerimiento transfusional es la compresión anteroposterior (APC II/III)."),
                card(7, "¿Qué indica la avulsión de la apófisis transversa de L5 en una radiografía de pelvis?", "Tracción violenta del ligamento iliolumbar: signo de alarma de inestabilidad vertical del anillo posterior (Tile C / VS)."),
                card(8, "¿Cuál es la ventaja de los clavos supraacetabulares sobre los de cresta ilíaca en el fijador externo pélvico?", "Hueso cortical más denso y mayor brazo de palanca para controlar el anillo posterior sin interferir con una laparotomía."),
                card(9, "¿Cuándo está contraindicado aplicar un C-clamp pélvico posterior?", "En fracturas conminutas del sacro (riesgo de compresión radicular) y en fracturas del ala ilíaca (riesgo de perforación intrapélvica)."),
                card(10, "¿Qué son las tres zonas de Denis en fracturas del sacro y cuál tiene mayor déficit neurológico?", "Zona I lateral a forámenes (~6 %), Zona II transforaminal (~28 %) y Zona III central/canal sacro (>50–60 % riesgo de cauda equina)."),
                card(11, "¿Qué es la lesión de Morel-Lavallée y por qué importa en trauma pélvico?", "Desenguantamiento cerrado subcutáneo sobre la fascia (frecuente sobre trocánter/glúteo) con alta tasa de contaminación bacteriana e infección si se incide sin drenarlo antes."),
                card(12, "¿Qué conducta inmediata exige una fractura pélvica con laceración rectal o vaginal?", "Se trata como fractura pélvica expuesta de altísima mortalidad: antibióticos IV de amplio espectro, lavado quirúrgico y colostomía derivativa precoz."),
            ],
            "preguntas": [
                preg(1, "Un paciente politraumatizado sufre choque frontal en moto y presenta diástasis sinfisaria de 3.8 cm con apertura de la articulación sacroilíaca anterior derecha, pero los ligamentos sacroilíacos posteriores permanecen íntegros. ¿Cómo se clasifica en Young-Burgess y Tile?", [
                    ("APC II y Tile B1", True, "Diástasis >2.5 cm con lesión de sacroespinoso/SI anterior y preservación del complejo SI posterior corresponde a APC II (rotacionalmente inestable, verticalmente estable = Tile B1)."),
                    ("APC I y Tile A2", False, "APC I implica diástasis <2.5 cm con ligamentos íntegros y estabilidad completa."),
                    ("APC III y Tile C1", False, "APC III / Tile C1 exige ruptura completa de los ligamentos sacroilíacos posteriores con inestabilidad vertical."),
                    ("LC II y Tile B2", False, "LC II ocurre por compresión lateral con fractura en semiluna ilíaca y rotación interna."),
                ]),
                preg(2, "En un traumatizado pélvico con TA 70/40 mmHg, FC 136 lpm, cinturón pélvico bien colocado, transfusión 1:1:1 en curso y eFAST abdominal persistentemente negativo, ¿qué intervención ortopédica-quirúrgica ofrece el control más rápido del sangrado venoso presacro?", [
                    ("Empaquetamiento pélvico preperitoneal (PPP) combinado con fijación mecánica rápida", True, "El PPP tarda <20 min, evita abrir el peritoneo y controla el 85 % del sangrado de origen venoso presacro y esponjoso al apoyarse contra un anillo estabilizado."),
                    ("Reducción abierta y osteosíntesis definitiva con doble abordaje en la primera hora", False, "La cirugía definitiva prolongada desencadena el 'segundo golpe' inflamatorio y agrava la tríada letal."),
                    ("Laparotomía exploradora transperitoneal sistemática pese a eFAST negativo", False, "Abrir el peritoneo libera el efecto de taponamiento retroperitoneal y puede precipitar exanguinación."),
                    ("Observación en UCI 24 horas antes de realizar maniobras mecánicas", False, "Retrasar el control mecánico y el taponamiento en choque persistente dispara la mortalidad."),
                ]),
                preg(3, "¿Qué estructura anatómica suele originar la hemorragia arterial más frecuente cuando falla el empaquetamiento pélvico y se requiere angioembolización?", [
                    ("Ramas de la arteria ilíaca interna (glútea superior y pudenda interna)", True, "Las ramas de la ilíaca interna —especialmente la glútea superior en la escotadura ciática mayor y la pudenda interna— son la causa principal del 10–15 % de sangrado arterial."),
                    ("Arteria femoral superficial distal", False, "No se lesiona típicamente por el desplazamiento del anillo pélvico posterior."),
                    ("Arteria mesentérica superior", False, "Es una lesión visceral abdominal, no el sangrado clásico del anillo pélvico posterior."),
                    ("Arteria epigástrica superficial", False, "Es una rama subcutánea superficial de bajo débito."),
                ]),
                preg(4, "Un hombre cae desde 6 metros sobre su pie izquierdo; la TC muestra fractura transforaminal sacra izquierda (Denis zona II) con ascenso cefálico de 2.5 cm de la hemipelvis y avulsión de la apófisis transversa de L5. ¿Qué patrón es y qué riesgo neurológico conlleva?", [
                    ("Cizallamiento vertical (VS / Tile C1) con ~28 % de riesgo de lesión radicular (L5–S1)", True, "El desplazamiento cefálico y la avulsión de L5 confirman cizallamiento vertical (Tile C1); la zona II de Denis conlleva ~28 % de déficit radicular."),
                    ("Compresión lateral I (LC I) con riesgo neurológico <1 %", False, "LC I es una impactación sacra estable sin ascenso vertical."),
                    ("APC II con riesgo exclusivo de nervio femoral", False, "APC II no presenta migración vertical ni fractura sacra transforaminal desplazada."),
                    ("Fractura aislada de Duverney (Tile A2)", False, "La fractura de Duverney afecta solo el ala ilíaca sin romper la continuidad del anillo."),
                ]),
                preg(5, "¿En cuál de los siguientes escenarios está CONTRAINDICADO colocar un C-clamp pélvico posterior?", [
                    ("Fractura conminuta del sacro o fractura desplazada del ala ilíaca", True, "En el sacro conminuto el C-clamp aplasta las raíces sacras y en el ala ilíaca fracturada puede penetrar la cavidad pélvica."),
                    ("Disrupción pura de la articulación sacroilíaca en APC III", False, "Es precisamente la indicación clásica del C-clamp posterior."),
                    ("Inestabilidad hemodinámica refractaria con diastasis SI pura", False, "El C-clamp está diseñado para cerrar rápidamente disrupciones SI posteriores puras."),
                    ("Combinación con empaquetamiento preperitoneal en disrupción SI pura", False, "La combinación de C-clamp y PPP es estándar en disrupción SI inestable."),
                ]),
                preg(6, "¿Cuál es la explicación biomecánica por la que los clavos supraacetabulares superan a los clavos en cresta ilíaca en un fijador externo pélvico?", [
                    ("Se anclan en el corredor óseo denso desde la EIAI hacia la escotadura ciática con mejor control del anillo posterior", True, "El corredor supraacetabular ofrece hueso tubular grueso y mayor brazo de palanca que la delgada cresta ilíaca, sin estorbar al cirujano general."),
                    ("No requieren fluoroscopía para su colocación", False, "Los clavos supraacetabulares requieren guía fluoroscópica (obturatriz-outlet, ilíaca-oblicua) para evitar la articulación de la cadera y la escotadura."),
                    ("Eliminan la necesidad de cirugía definitiva en fracturas Tile C", False, "El fijador anterior por sí solo nunca brinda estabilidad definitiva suficiente al anillo posterior en Tile C."),
                    ("Están libres de riesgo de lesionar el nervio femorocutáneo lateral", False, "El LFCN cruza cerca de la EIAS/EIAI y debe protegerse con disección roma cuidadosa."),
                ]),
                preg(7, "Una paciente politraumatizada con fractura LC III presenta una zona fluctuante indolora de 15 × 10 cm sobre el trocánter mayor derecho sin herida abierta, cinco días después del accidente. ¿Cuál es el diagnóstico y la implicación quirúrgica?", [
                    ("Lesión de Morel-Lavallée; requiere desbridamiento/drenaje por alto riesgo de infección si se opera a través de ella", True, "El desenguantamiento subcutáneo cerrado alberga cultivos positivos hasta en 30–46 % de los casos y aumenta drásticamente la infección profunda si se incide sin tratarlo."),
                    ("Bursitis trocantérica reactiva benigna; puede ignorarse durante el abordaje", False, "Ignorar un Morel-Lavallée bajo un abordaje quirúrgico condiciona sepsis profunda y fracaso del implante."),
                    ("Hematoma muscular del glúteo medio que contraindica cualquier fijación pélvica", False, "No es un hematoma intramuscular sino un plano subcutáneo-fascial que se trata para permitir cirugía segura."),
                    ("Trombosis venosa superficial sin relevancia quirúrgica", False, "La clínica fluctuante extensa sobre la fascia lateral corresponde a desenguantamiento cerrado."),
                ]),
                preg(8, "Una mujer de 28 años con fractura desplazada de ramas pubianas bilaterales presenta sangrado vaginal activo al examen con espéculo y se palpa un borde óseo en la pared vaginal anterior. ¿Cuál es la clasificación y conducta esencial?", [
                    ("Fractura pélvica expuesta; requiere antibióticos IV inmediatos, lavado quirúrgico y manejo multidisciplinario temprano", True, "Toda comunicación con vagina, recto o periné convierte la pelvis en fractura expuesta de alto riesgo séptico y mortal."),
                    ("Fractura cerrada estable; el sangrado vaginal siempre es menstrual en mujeres jóvenes", False, "Omitir el examen vaginal con espéculo en fracturas desplazadas de ramas es un error crítico clásico."),
                    ("Solo requiere taponamiento vaginal con gasa sin antibióticos", False, "El taponamiento aislado sin desbridamiento ni antibióticos conduce a sepsis pélvica."),
                    ("Indicada fijación definitiva con placa sinfisaria hoy mismo antes de controlar la herida", False, "Primero se controla la contaminación y estabilidad hemodinámica antes de colocar implantes definitivos."),
                ]),
            ],
            "caso": {
                "titulo": "Libro abierto en choque refractario",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Hombre de 36 años atropellado ingresa con TA 72/44 mmHg, FC 138 lpm, GCS 14. La Rx AP de pelvis portátil muestra diástasis sinfisaria de 5 cm con apertura sacroilíaca izquierda (APC III). No hay sangre en meato y el eFAST abdominal es negativo. ¿Cuál es tu acción mecánica inmediata?",
                        "opciones": [
                            {"t": "Colocar cinturón pélvico centrado en trocánteres mayores, rotar internamente los pies y activar transfusión masiva 1:1:1 + ácido tranexámico", "ok": True, "ir": "n2", "fb": "Correcto: cierra el volumen pélvico en segundos, estabiliza el coágulo venoso presacro y combate la coagulopatía aguda."},
                            {"t": "Repetir maniobra de bamboleo pélvico para confirmar inestabilidad vertical y luego pedir TC completa", "ok": False, "ir": "n1", "fb": "Error crítico: el bamboleo destruye el coágulo presacro y enviar a TC a un paciente en choque refractario es inseguro."},
                        ],
                    },
                    "n2": {
                        "texto": "Veinte minutos después, con cinturón en trocánteres y 4 paquetes globulares + plasma, persiste TA 78/50 mmHg, lactato 6.4 mmol/L y eFAST repetido sigue negativo. ¿Cuál es el paso salvador siguiente?",
                        "opciones": [
                            {"t": "Llevar a quirófano para fijador externo supraacetabular/C-clamp + empaquetamiento pélvico preperitoneal (PPP) y tener lista angioembolización", "ok": True, "ir": "fin_ok", "fb": "Excelente: el PPP + estabilización mecánica frena en minutos el 85 % del sangrado venoso/óseo; si persiste choque tras ello se complementa con angioembolización arterial."},
                            {"t": "Realizar reducción abierta y placa definitiva de sínfisis más tornillos sacros durante 4 horas", "ok": False, "ir": "fin_mal", "fb": "Una cirugía definitiva prolongada en un paciente acidótico y coagulopático precipita hipotermia y fallecimiento."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Tras el empaquetamiento preperitoneal y fijación supraacetabular la TA sube a 108/66 mmHg. A las 36 horas se retiran compresas sin resangrado y al día 5 se realiza la fijación definitiva con evolución favorable."},
                    "fin_mal": {"fin": True, "texto": "El retraso en el control mecánico y el taponamiento retroperitoneal perpetuó la tríada letal. En trauma pélvico inestable, el orden estricto del control de daños salva vidas."},
                },
            },
        },
        # =====================================================================
        # TEMA 2: Fijación definitiva del anillo pélvico
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-pel-fijacion-definitiva",
            "titulo": "Fijación definitiva del anillo pélvico",
            "anio": "R3",
            "bloque": 1,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Pfannenstiel, Stoppa modificado, corredores iliosacros S1/S2 y fluoroscopía inlet/outlet",
            "minutos": 18,
            "preguntaInicial": "Al planear la fijación percutánea sacroilíaca de una fractura Tile C1, la TC muestra una pendiente alar muy vertical y discos S1-S2 residuales ('sacro dismórfico'): ¿por qué es peligroso colocar un tornillo transsacro horizontal en S1 y cuál es la alternativa más segura?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "Una vez estabilizado hemodinámicamente el paciente, la fijación definitiva del anillo pélvico busca restaurar la anatomía y rigidez del arco anterior y posterior para prevenir dolor sacroilíaco crónico, discrepancia de longitud de miembros e inestabilidad al caminar. El R3 debe dominar los abordajes anteriores clásicos (Pfannenstiel y Stoppa modificado), la anatomía de los corredores óseos pélvicos (iliosacro, transsacro, columna anterior y LC-II) y la interpretación milimétrica de las proyecciones fluoroscópicas inlet, outlet y lateral verdadera del sacro.",
                "secciones": [
                    {
                        "titulo": "Principios biomecánicos de reconstrucción anterior y posterior",
                        "rotulos": [
                            "Criterios de indicación quirúrgica: diástasis >2.5 cm y desplazamiento posterior >1 cm",
                            "Secuencia de reducción: reducir y estabilizar primero el arco más desplazado",
                            "Evaluación del anillo en conjunto: cuándo fijar solo adelante vs adelante y atrás",
                        ],
                        "puntos": [
                            "El objetivo mecánico de la fijación definitiva es lograr una reducción del complejo posterior con menos de 1 cm de desplazamiento residual y menos de 15 grados de deformidad rotacional, ya que desplazamientos posteriores mayores se correlacionan directamente con lumbalgia crónica, marcha claudicante y dismetría funcional. En el arco anterior, toda diástasis sinfisaria mayor de 2.5 cm, fractura de ramas desplazada con acortamiento >1.5–2 cm, fractura 'en espejo' (tilt fracture) que comprime la vagina o vejiga, o inestabilidad sintomática en examen bajo anestesia (EUA) justifica fijación quirúrgica.",
                            "La elección entre fijación anterior aislada y fijación combinada (anterior + posterior) depende del patrón Tile/Young-Burgess: en una APC II (Tile B1) clásica donde la articulación sacroilíaca posterior actúa como bisagra estable, una placa superior en la sínfisis del pubis puede ser suficiente en muchos casos, aunque añadir un tornillo iliosacro posterior reduce significativamente la tasa de fatiga y rotura de la placa sinfisaria. En cambio, en toda lesión Tile C (APC III, VS, LC III) la fijación anterior sola FRACASA invariablemente; es obligatorio estabilizar firmemente el complejo posterior.",
                            "La planificación preoperatoria exige siempre TC de pelvis con cortes finos (<=2 mm) y reconstrucciones multiplanares (axial, coronal, sagital y 3D) para medir la longitud y amplitud exacta de los corredores óseos, identificar dismorfismo sacro y detectar fragmentos intraarticulares o fracturas ocultas de la raíz del sacro.",
                        ],
                        "figura": fig_png("r3-pel-nb3-fijacion", "Fijación definitiva del anillo pélvico combinando placa anterior en la sínfisis del pubis y tornillos percutáneos en el corredor S1."),
                    },
                    {
                        "titulo": "Abordajes anteriores: Pfannenstiel y Stoppa modificado",
                        "rotulos": [
                            "Abordaje de Pfannenstiel: plano entre los rectos y protección del espacio de Retzius",
                            "Abordaje de Stoppa modificado (intrapélvico anterior): acceso a ramas y lámina cuadrilátera",
                            "Corona mortis y nervio obturador: las dos estructuras que obligan a disección vigilada",
                        ],
                        "puntos": [
                            "El abordaje de PFANNENSTIEL (incisión transversa 2 cm por encima de la sínfisis del pubis) es el caballo de batalla para disrupciones sinfisarias y fracturas parasinfisarias. Tras incidir la piel y la vaina anterior de los rectos se divide la línea alba longitudinalmente (respetando la inserción de los músculos rectos en el pubis salvo desinserción traumática previa) y se diseca de forma roma el espacio retropúbico de Retzius, protegiendo la vejiga (descomprimida con sonda Foley) y lateralmente el cordón espermático en el varón o ligamento redondo en la mujer. Se reduce la sínfisis con pinza de Jungbluth o puntas sobre tornillos temporales y se fija con una placa de reconstrucción 3.5 mm de 6 orificios moldeada sobre el borde superior (con al menos 2–3 tornillos bicorticales largos por lado; en inestabilidad extrema puede añadirse segunda placa anterior).",
                            "El abordaje de STOPPA MODIFICADO (abordaje intrapélvico anterior, AIP) utiliza la misma incisión Pfannenstiel o media infraumbilical, pero se coloca el cirujano del LADO CONTRALATERAL a la lesión para mirar directamente hacia la pared pélvica interna, la rama iliopubiana, la línea iliopectínea y la lámina cuadrilátera. Permite reducir fracturas desplazadas de rama superior, colocar placas infrapectíneas de sostén y evitar la disección alrededor de los vasos ilíacos externos que exige la ventana media del ilioinguinal.",
                            "Al avanzar subperiósticamente a lo largo de la rama superior del pubis en Stoppa modificado, busca de manera sistemática la CORONA MORTIS (anastomosis vascular entre la arteria/vena ilíaca externa o epigástrica inferior y los vasos obturadores, presente en 30–40 % de la población a ~5–6 cm lateral a la sínfisis): identifícala y lígala con clips vasculares antes de que se retraiga. Más profundo, al exponer la lámina cuadrilátera, identifica y protege el nervio y vasos obturadores entrando al foramen obturador.",
                        ],
                        "figura": fig_svg("r3-pel-fijacion-corredores", "Comparación de abordajes anteriores (Pfannenstiel y Stoppa modificado) y puntos críticos de seguridad en la fijación posterior."),
                    },
                    {
                        "titulo": "Fijación percutánea sacroilíaca y anatomía del sacro dismórfico",
                        "rotulos": [
                            "Indicaciones de tornillos iliosacros vs transsacros (S1 y S2)",
                            "Los seis signos del sacro dismórfico y por qué cambia el corredor de S1",
                            "Tornillo de compresión (rosca parcial) vs tornillo de posición (rosca completa)",
                        ],
                        "puntos": [
                            "La fijación percutánea con tornillos canulados de 6.5 a 7.3 mm es el estándar mundial para disrupciones sacroilíacas y fracturas sacras reducibles, pues minimiza la pérdida sanguínea y evita la alta tasa de dehiscencia e infección (~15–25 %) de los abordajes posteriores abiertos sobre tejidos contusos. Un tornillo ILIOSACRO cruza la articulación SI y termina en el cuerpo vertebral de S1 (ideal para luxaciones SI o fracturas laterales), mientras que un tornillo TRANSSACRO-TRANSILÍACO atraviesa ambas articulaciones SI de ilion a ilion logrando anclaje cuadricortical superior, especialmente valioso en ancianos osteoporóticos, fracturas sacras bilaterales o cargas elevadas.",
                            "Hasta el 40 % de los adultos presentan un SACRO DISMÓRFICO (rasgos clave en Rx outlet y TC: sacro 'alto' colineal con las crestas ilíacas, presencia de procesos mamilares, ausencia de la muesca alar anterior, forámenes S1 grandes y no circulares, disco residual entre S1 y S2, y una pendiente alar muy empinada). En el sacro dismórfico el corredor óseo de S1 es estrecho y fuertemente oblicuo de posterior-inferior hacia anterior-superior, lo que IMPIDE pasar un tornillo transsacro horizontal en S1 sin perforar la cortical anterior y lesionar la raíz L5; en cambio, el segmento S2 suele ofrecer un corredor transsacro sorprendentemente amplio y seguro.",
                            "Una decisión biomecánica esencial es elegir la rosca del tornillo: en una disrupción sacroilíaca pura o fractura sacra simple sin conminución foraminal, un tornillo de rosca parcial genera compresión interfragmentaria útil; en cambio, en una fractura TRANSFORAMINAL CONMINUTA (Denis zona II), comprimir el foco colapsa el foramen y atrapa la raíz S1, por lo que debes usar obligatoriamente un TORNILLO DE POSICIÓN COMPLETAMENTE ROSCADO (sin compresión).",
                        ],
                        "figura": fig_png("r3-pel-nb3-fijacion", "Geometría de los corredores iliosacros y transsacros S1–S2 bajo control fluoroscópico multiplanar."),
                        "ejercicio": {
                            "pregunta": "Durante la fijación percutánea de una fractura sacra transforaminal conminuta (Denis zona II), ¿por qué se indica un tornillo canulado completamente roscado en lugar de uno de rosca parcial con arandela?",
                            "respuesta": "El tornillo de rosca parcial comprimiría la zona conminuta colapsando el foramen sacro y atrapando la raíz S1; un tornillo completamente roscado actúa como tornillo de posición manteniendo la longitud y protegiendo la raíz.",
                        },
                    },
                    {
                        "titulo": "Fluoroscopía intraoperatoria: inlet, outlet y lateral verdadera del sacro",
                        "rotulos": [
                            "Proyección inlet (entrada): vigila cortical anterior del ala sacra y canal espinal",
                            "Proyección outlet (salida): vigila forámenes S1–S2 y borde superior del sacro",
                            "Proyección lateral verdadera del sacro: evita salir por la pendiente alar ilíaca",
                        ],
                        "puntos": [
                            "La seguridad de la cirugía percutánea pélvica descansa en obtener tres proyecciones fluoroscópicas exactas antes de introducir la aguja guía. La proyección INLET (haz inclinado ~25–40° caudal, ajustado a la TC sagital del paciente) superpone las corticales anteriores de S1 y S2 y muestra con nitidez el borde anterior del cuerpo/ala sacra y el borde anterior del canal espinal posterior: te indica si tu aguja se desvía hacia ANTERIOR (riesgo de raíz L5 y vasos ilíacos) o hacia POSTERIOR (riesgo de canal espinal/cauda equina).",
                            "La proyección OUTLET (haz inclinado ~30–45° cefálico hasta proyectar la sínfisis del pubis sobre el cuerpo de S2) muestra el sacro de frente en toda su altura, delimitando el techo superior del ala sacra y los arcos superiores de los forámenes S1 y S2: te indica si la aguja va demasiado CEFÁLICA (saldría por el disco L5–S1 o sobre el ala) o demasiado CAUDAL (invadiría el foramen S1 lesionando la raíz S1).",
                            "La proyección LATERAL VERDADERA DEL SACRO se confirma cuando las dos líneas de densidad cortical ilíaca (iliac cortical density o ICD, que corresponden a la pendiente anterior del ala sacra) y las escotaduras ciáticas mayores se superponen exactamente. La aguja guía DEBE comenzar y permanecer siempre por DEBAJO y POSTERIOR a la línea ICD en la vista lateral antes de cruzar la articulación sacroilíaca: esta única comprobación reduce drásticamente el riesgo de lesión de la raíz L5.",
                        ],
                        "figura": fig_svg("r3-pel-fijacion-corredores", "Guía rápida de interpretación de las tres vistas fluoroscópicas obligatorias: inlet, outlet y lateral verdadera."),
                    },
                    {
                        "titulo": "Corredor de rama superior (columna anterior), LC-II y fijación lumbopélvica",
                        "rotulos": [
                            "Tornillo retrógrado o anterógrado de rama superior del pubis",
                            "Tornillo LC-II (EIAI a EIPS) para fracturas en semiluna del ala ilíaca",
                            "Osteosíntesis lumbopélvica triangular en disociación espinopélvica (H/U)",
                        ],
                        "puntos": [
                            "Para fracturas de la rama iliopubiana (especialmente en ramas desplazadas asociadas a fractura posterior o en pacientes en quienes se busca evitar un abordaje abierto), el tornillo intramedular retrógrado (desde el tubérculo púbico hacia el ala ilíaca por encima del acetábulo) o anterógrado (desde el ala ilíaca hacia el pubis) ofrece fijación estable percutánea controlada mediante vistas obturatriz-outlet e ilíaca-inlet que confirman mantenerse extraarticular sobre el techo acetabular.",
                            "En las fracturas LC II ('crescent fracture' del ala ilíaca), el corredor LC-II va desde la espina ilíaca anteroinferior (EIAI) hacia la espina ilíaca posterosuperior (EIPS) pasando justo por encima de la escotadura ciática mayor (verificado con la vista 'teardrop' o de lágrima obturatriz-outlet y la vista ilíaca oblicua). Permite fijar de forma mínimamente invasiva el fragmento posterior en semiluna.",
                            "En fracturas verticales sacras altamente inestables, disociaciones espinopélvicas en U o H y pacientes con osteoporosis severa donde los tornillos iliosacros solos no soportan el cizallamiento vertical, la FIJACIÓN LUMBOPÉLVICA TRIANGULAR (tornillos pediculares en L4–L5 conectados mediante barras a tornillos ilíacos S2AI o en EIPS, combinados con un tornillo iliosacro transverso) desvía la carga axial directamente de la columna lumbar al ilion y permite carga precoz.",
                        ],
                        "figura": fig_png("r3-pel-nb3-fijacion", "Integración de corredores óseos pélvicos definitivos para restaurar la estabilidad axial y rotacional."),
                    },
                    {
                        "titulo": "Cuidados posoperatorios, fallos de fijación y rehabilitación",
                        "rotulos": [
                            "Control de reducción en TC posoperatoria y vigilancia neurológica inmediata",
                            "Progresión de apoyo según patrón Tile B vs Tile C",
                            "Fallo de placa sinfisaria asintomático vs pérdida real de reducción",
                        ],
                        "puntos": [
                            "Al despertar de la anestesia, el primer acto del residente en recuperación es documentar la dorsiflexión del tobillo y extensión del hallux (L5), la flexión plantar (S1) y la sensibilidad distal; cualquier déficit motor nuevo de L5 o S1 obliga a solicitar una TC inmediata para verificar si algún tornillo iliosacro perforó la cortical anterior o el foramen y retirarlo/reubicarlo de urgencia.",
                            "Los protocolos de carga protegen el lado inestable posterior: en patrones Tile B estables verticalmente suele autorizarse apoyo parcial progresivo precoz, mientras que en patrones Tile C con disrupción posterior completa se mantiene apoyo protegido (toque de punta o sin carga del lado lesionado) durante 6 a 12 semanas hasta demostrar consolidación radiográfica (salvo construcciones lumbopélvicas diseñadas para apoyo temprano en ancianos).",
                            "Un hallazgo frecuente en el seguimiento de placas sinfisarias (hasta 20–30 %) es la rotura tardía de tornillos o aflojamiento leve después de los 3 a 6 meses debido al micromovimiento fisiológico de la sínfisis del pubis; si el paciente está asintomático y no existe pérdida de reducción ni inestabilidad, NO requiere retiro rutinario del implante.",
                        ],
                        "figura": fig_svg("r3-pel-fijacion-corredores", "Protocolo posoperatorio de control neurovascular, carga protegida y seguimiento radiográfico del anillo pélvico."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Corredores óseos y proyecciones fluoroscópicas en fijación pélvica",
                    "columnas": ["Técnica / Corredor", "Proyecciones clave", "Estructura crítica en peligro", "Perla técnica"],
                    "filas": [
                        ["Placa sinfisaria (Pfannenstiel)", "AP + Inlet + Outlet", "Vejiga, cordón espermático", "Sonda Foley previa; placa superior 3.5 mm de 6 orificios"],
                        ["Stoppa modificado", "AP + Obturatriz", "Corona mortis, nervio obturador, vasos ilíacos externos", "Cirujano contralateral; ligar corona mortis con clips antes de disecar"],
                        ["Tornillo iliosacro S1/S2", "Inlet + Outlet + Lateral verdadera", "Raíz L5 (anterior), raíz S1 (foramen), cauda equina (posterior)", "Permanecer debajo/posterior a la línea ICD en lateral; evaluar dismorfismo"],
                        ["Tornillo rama superior / LC-II", "Obturatriz-outlet + Ilíaca-inlet", "Articulación de cadera, escotadura ciática, vasos femorales", "Confirmar siempre que la aguja no penetre el techo acetabular"],
                    ],
                },
                "banderas_rojas": [
                    "Introducir un tornillo transsacro horizontal en S1 en un sacro dismórfico sin detectar la pendiente alar vertical: lesión grave de la raíz L5 o vasos ilíacos.",
                    "Usar tornillo de rosca parcial con compresión en una fractura sacra transforaminal conminuta (Denis II): atrapamiento iatrogénico de la raíz S1.",
                    "Déficit motor nuevo de extensión del hallux (L5) al despertar tras fijación sacroilíaca: exige TC urgente y revisión del trayecto del tornillo.",
                    "Avanzar subperiósticamente sobre la rama superior en Stoppa sin buscar y controlar la corona mortis: hemorragia arterial/venosa de difícil control por retracción.",
                ],
                "perlas": [
                    "En el sacro dismórfico (~40 % de la población), S1 suele aceptar solo un tornillo iliosacro oblicuo, pero S2 casi siempre ofrece un excelente corredor transsacro horizontal.",
                    "Inlet controla adelante-atrás (L5 vs canal espinal); Outlet controla arriba-abajo (techo vs forámenes S1–S2); Lateral verdadera valida la línea ICD.",
                    "En Stoppa modificado el cirujano opera desde el lado opuesto a la lesión para visualizar directamente la lámina cuadrilátera.",
                    "El aflojamiento tardío o rotura asintomática de un tornillo en la sínfisis del pubis suele reflejar retorno de la movilidad fisiológica y no exige reoperar sin síntomas.",
                    "Antes de iniciar el fresado retrógrado o anterógrado de la rama superior del pubis, verifica siempre las vistas obturatriz-outlet e ilíaca-inlet para confirmar que la guía no penetra la articulación coxofemoral ni viola la cortical intrapélvica cerca de los vasos ilíacos externos.",
                    "La fijación triangular (osteosíntesis lumbopélvica L4/L5–ilíaco combinada con tornillo iliosacro o transsacro) neutraliza simultáneamente la cizalla vertical y la rotación en fracturas sacras en U o H con disociación espinopélvica, permitiendo sedestación y descarga temprana.",
                    "En fracturas por fragilidad pélvica (FFP) del adulto mayor que no logran deambular tras 5–7 días de analgesia multimodal, la fijación percutánea con tornillo transsacro S1–S2 con o sin refuerzo de cemento disminuye la mortalidad asociada al encamamiento prolongado.",
                    "Revisa sistemáticamente la posición del catéter vesical y la ausencia de asas intestinales interpuestas antes de reducir una diástasis sinfisaria crónica o mayor de 4 cm, para evitar atrapamiento vesical o necrosis por pinzamiento al cerrar la pinza de Jungbluth.",
                    "Durante el posoperatorio de fijación pélvica definitiva, una TC de control solo es imprescindible ante déficit neurológico de nueva aparición, duda intraoperatoria de corredor estrecho o discrepancia clínica; cuando la fluoroscopía en tres planos es inequívoca, evita radiación innecesaria.",
                ],
            },
            "guion": {
                "entrada": "Superada la urgencia hemodinámica, llega el momento de reconstruir la arquitectura del anillo pélvico con precisión milimétrica. Hoy aprenderás cómo elegir entre Pfannenstiel y Stoppa modificado, cómo leer las tres vistas fluoroscópicas que protegen la raíz L5 y cómo reconocer un sacro dismórfico antes de pasar un solo tornillo.",
                "puentes": [
                    "Comencemos por los criterios biomecánicos que deciden cuándo fijar solo adelante y cuándo es obligatorio fijar también el complejo posterior.",
                    "Revisemos la anatomía quirúrgica de Pfannenstiel y Stoppa modificado, poniendo especial atención en la corona mortis.",
                    "Pasemos a la fijación percutánea sacroilíaca y al detalle anatómico que más lesiones evita: el sacro dismórfico.",
                    "Ahora dominemos la lectura de las tres proyecciones fluoroscópicas: inlet, outlet y lateral verdadera del sacro.",
                    "Exploremos los corredores complementarios: rama superior, tornillo LC-II y fijación lumbopélvica triangular.",
                    "Por último, revisemos el despertar neurológico, la progresión de carga y cómo interpretar el seguimiento de la placa sinfisaria.",
                ],
                "cierre": "Antes de colocar un tornillo sacroilíaco recuerda siempre esta tríada: revisa el dismorfismo sacro en la TC, respeta la línea densa ilíaca en la vista lateral verdadera y usa rosca completa sin compresión si el foramen está conminuto. Así proteges la raíz L5 y logras una fijación definitiva segura.",
            },
            "guias": [
                {"nombre": "AO Surgery Reference · Pelvic Ring Definitive Fixation", "anio": 2024, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/pelvic-ring"},
                {"nombre": "Sacroiliac Screw Fixation and Sacral Dysmorphism Review (PMC)", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7156585/"},
                {"nombre": "Modified Stoppa Approach in Pelvic and Acetabular Surgery (PubMed)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24561998/"},
            ],
            "tarjetas": [
                card(1, "¿Qué anastomosis vascular se busca y liga sistemáticamente en el abordaje de Stoppa modificado?", "La corona mortis (comunicación entre vasos ilíacos externos/epigástricos inferiores y vasos obturadores, presente en 30–40 % de los pacientes)."),
                card(2, "¿De qué lado de la mesa se coloca el cirujano principal en el abordaje de Stoppa modificado?", "Del lado contralateral a la fractura, para obtener una línea de visión directa sobre la rama superior y la lámina cuadrilátera."),
                card(3, "¿Qué estructura nerviosa corre pegada a la cortical anterior del ala sacra en riesgo durante el atornillado S1?", "La raíz nerviosa L5 (su lesión causa debilidad del extensor largo del hallux y pie caído)."),
                card(4, "¿Qué controla la proyección fluoroscópica inlet del sacro?", "La posición anteroposterior del tornillo respecto a la cortical anterior del ala sacra (raíz L5/vasos) y el canal espinal posterior."),
                card(5, "¿Qué controla la proyección fluoroscópica outlet del sacro?", "La posición superoinferior del tornillo respecto al borde superior del ala sacra y los forámenes sacros S1 y S2."),
                card(6, "¿Dónde debe quedar la aguja guía respecto a la línea de densidad cortical ilíaca (ICD) en la vista lateral verdadera del sacro?", "Siempre por debajo y posterior a la línea ICD antes de atravesar la articulación sacroilíaca."),
                card(7, "¿Qué rasgos en la TC identifican un sacro dismórfico?", "Sacro alto colineal con crestas ilíacas, disco residual S1–S2, procesos mamilares, forámenes S1 grandes no circulares y pendiente alar empinada."),
                card(8, "¿Cuál es la alternativa segura cuando un sacro dismórfico impide un tornillo transsacro horizontal en S1?", "Colocar un tornillo iliosacro oblicuo limitado al cuerpo de S1 y/o aprovechar el corredor transsacro horizontal de S2 (generalmente más amplio)."),
                card(9, "¿Por qué se evita un tornillo de compresión (rosca parcial) en una fractura sacra Denis zona II conminuta?", "Porque al comprimir colapsa el foramen sacro y comprime iatrogénicamente la raíz S1; debe usarse un tornillo de posición completamente roscado."),
                card(10, "¿Cuál es el trayecto anatómico del tornillo LC-II?", "Desde la espina ilíaca anteroinferior (EIAI) hacia la espina ilíaca posterosuperior (EIPS) justo por encima de la escotadura ciática mayor."),
                card(11, "¿Cuándo está indicada la fijación lumbopélvica triangular (L4–L5 al ilion)?", "En disociación espinopélvica (fracturas sacras en U o H), fracturas verticales sacras muy conminutas o falla de fijación iliosacra."),
                card(12, "¿Requiere retiro inmediato una placa sinfisaria con un tornillo roto asintomático a los 8 meses con anillo estable?", "No; el micromovimiento fisiológico de la sínfisis causa fatiga tardía frecuente y sin síntomas ni pérdida de reducción solo se observa."),
            ],
            "preguntas": [
                preg(1, "Durante la colocación percutánea de un tornillo iliosacro en S1, la aguja guía aparece anterior a la cortical del ala sacra en la proyección inlet y por encima de la línea ICD en la lateral verdadera. ¿Qué estructura está en peligro inminente?", [
                    ("La raíz nerviosa L5 y los vasos ilíacos internos", True, "La raíz L5 desciende directamente sobre la cara anterior del ala sacra; perforar hacia anterior-superior sobre la línea ICD la lesiona."),
                    ("La cauda equina dentro del canal sacro posterior", False, "El canal sacro está en riesgo cuando la aguja se desvía hacia posterior en la vista inlet."),
                    ("La raíz S2 en el segundo foramen sacro", False, "La raíz S2 se encuentra inferior en el segundo segmento sacro."),
                    ("El nervio femorocutáneo lateral", False, "El LFCN es anterior cerca de la EIAS, no en el ala sacra posterior."),
                ]),
                preg(2, "¿Cuál es la proyección fluoroscópica ideal para comprobar que un tornillo en S1 NO está invadiendo el primer foramen sacro (raíz S1)?", [
                    ("Proyección outlet (inclinación cefálica del haz)", True, "La vista outlet despliega los forámenes S1 y S2 de frente y delimita claramente el techo del foramen S1."),
                    ("Proyección inlet (inclinación caudal del haz)", False, "El inlet evalúa límites anteroposteriores (cortical anterior y canal), pero acorta los forámenes."),
                    ("Proyección alar de Judet exclusivamente", False, "La vista alar sirve para el acetábulo y ala ilíaca, no para el túnel foraminal de S1."),
                    ("Proyección AP simple sin angulación", False, "La inclinación pélvica en AP superpone los forámenes sacros e impide ver con precisión el túnel."),
                ]),
                preg(3, "Al operar una fractura de columna anterior y rama superior mediante abordaje de Stoppa modificado, el ayudante diseca lateralmente sobre el borde superior de la rama pubiana a 5.5 cm de la sínfisis y aparece sangrado vivo. ¿Qué vaso se lesionó más probablemente?", [
                    ("La corona mortis (anastomosis ilíaca externa-obturatriz)", True, "La corona mortis cruza la cara posterior-superior de la rama iliopubiana a ~5–6 cm de la sínfisis y debe ligarse preventivamente."),
                    ("La arteria glútea superior", False, "La glútea superior sale por la escotadura ciática mayor en la región posterior."),
                    ("La arteria circunfleja femoral medial", False, "Irriga el cuello femoral en la cara posterior de la cadera."),
                    ("La arteria mesentérica inferior", False, "Es una arteria visceral retroperitoneal alta, alejada de la rama pubiana."),
                ]),
                preg(4, "En la TC preoperatoria de un paciente con fractura Tile C1 identificas sacro alto colineal con las crestas ilíacas, disco residual S1–S2 y corredor S1 muy oblicuo. ¿Qué estrategia de fijación percutánea es más segura?", [
                    ("Tornillo iliosacro oblicuo corto en S1 y/o tornillo transsacro horizontal en S2 tras medir ambos corredores en TC", True, "En el sacro dismórfico S1 no tolera trayectoria horizontal transsacra, mientras S2 suele ofrecer un corredor horizontal amplio."),
                    ("Forzar un tornillo transsacro horizontal de 160 mm a través de S1", False, "Saldría por la pendiente alar anterior lesionando la raíz L5 y los vasos ilíacos."),
                    ("Colocar solo una placa de 4 orificios en la sínfisis y omitir la fijación posterior", False, "La fijación anterior aislada falla mecánicamente en una lesión Tile C1."),
                    ("Abandonar toda fijación y dejar tracción esquelética por 16 semanas", False, "La tracción prolongada se asocia a tromboembolismo, úlceras y mala reducción."),
                ]),
                preg(5, "Un paciente sufre caída desde un tercer piso con fractura sacra en H (trazos verticales transforaminales bilaterales + trazo transverso en S1–S2) con cifosis lumbosacra. ¿Qué técnica quirúrgica restaura la continuidad entre la columna y la pelvis?", [
                    ("Fijación lumbopélvica triangular (pediculares L4–L5 conectados a ilion + tornillo iliosacro/transsacro)", True, "La disociación espinopélvica requiere desviar las cargas axiales desde la columna lumbar hacia ambos ilíacos."),
                    ("Placa única de reconstrucción en la sínfisis del pubis", False, "No estabiliza la desconexión entre la columna lumbar y la pelvis."),
                    ("Fijador externo anterior en cresta ilíaca por 6 semanas", False, "No controla el colapso vertical ni la cifosis lumbosacra."),
                    ("Un solo tornillo iliosacro unilateral de 6.5 mm", False, "Es biomecánicamente insuficiente ante una disociación bilateral completa."),
                ]),
                preg(6, "¿Cuál es la principal ventaja del abordaje de Stoppa modificado frente al abordaje ilioinguinal clásico para fijar la lámina cuadrilátera?", [
                    ("Acceso intrapélvico directo a la lámina cuadrilátera sin disecar la ventana media alrededor de los vasos ilíacos externos", True, "Stoppa evita movilizar el paquete vascular ilíaco externo en la ventana media y ofrece vista directa desde el lado contralateral."),
                    ("No requiere descompresión vesical con sonda Foley", False, "La sonda Foley es estrictamente obligatoria en ambos abordajes para proteger la vejiga."),
                    ("Elimina por completo el riesgo de lesión de la corona mortis", False, "La corona mortis cruza exactamente el campo de Stoppa y debe identificarse y ligarse."),
                    ("Permite reducir y fijar fracturas aisladas de la pared posterior del acetábulo", False, "La pared posterior requiere abordaje posterior (Kocher-Langenbeck)."),
                ]),
                preg(7, "A las 2 horas de una fijación percutánea con dos tornillos iliosacros, el paciente despierta con incapacidad nueva para extender el hallux y dorsiflexionar el tobillo ipsilateral (fuerza 1/5). ¿Cuál es la conducta inmediata?", [
                    ("Solicitar TC de pelvis urgente para evaluar malposición del tornillo y reintervenir de inmediato si comprime L5", True, "Un déficit motor nuevo posoperatorio inmediato obliga a descartar violación cortical anterior sobre L5 y retirar/reubicar el implante sin demora."),
                    ("Observar durante 6 semanas porque toda neuropraxia posoperatoria se resuelve sola", False, "Dejar un tornillo comprimiendo directamente la raíz L5 produce daño axonal irreversible."),
                    ("Retirar la placa sinfisaria pensando en compresión del nervio femoral", False, "La extensión del hallux y dorsiflexión del tobillo dependen de L5, no del nervio femoral."),
                    ("Iniciar únicamente gabapentina y fisioterapia sin estudio de imagen", False, "Nunca se trata sintomáticamente un déficit motor agudo posoperatorio sin confirmar la posición de los implantes."),
                ]),
                preg(8, "En un varón con diástasis sinfisaria de 4 cm (APC II) se realiza abordaje de Pfannenstiel. ¿Qué implante y disposición es el estándar actual de fijación?", [
                    ("Placa de reconstrucción de 3.5 mm de 6 orificios sobre el borde superior de la sínfisis con 2–3 tornillos largos por lado", True, "Una placa superior de 6 orificios (con tornillos largos dirigidos hacia las ramas y cuerpos del pubis) supera biomecánicamente a placas cortas de 2 o 4 orificios."),
                    ("Placa corta de 2 orificios con un tornillo unicortical por lado", False, "Presenta altísima tasa de falla mecánica y reapertura de la sínfisis."),
                    ("Cerclaje simple con alambre de 1.0 mm", False, "No controla la rotación ni el cizallamiento de la sínfisis."),
                    ("Clavos de Kirschner lisos percutáneos", False, "Tienen riesgo de migración intrapélvica y cero rigidez."),
                ]),
            ],
            "caso": {
                "titulo": "Sacro dismórfico en el quirófano",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Planeas la fijación definitiva al día 5 de una mujer de 41 años con fractura Tile C1 (diástasis sinfisaria + fractura transforaminal sacra izquierda conminuta). Al revisar la TC notas un sacro alto con disco S1–S2 residual y pendiente alar muy empinada. ¿Qué decides para el corredor posterior?",
                        "opciones": [
                            {"t": "Reconocer sacro dismórfico: usar tornillo iliosacro oblicuo en S1 y tornillo transsacro horizontal en S2, ambos completamente roscados", "ok": True, "ir": "n2", "fb": "Excelente: respetas la oblicuidad del corredor S1 dismórfico, aprovechas S2 y evitas colapsar el foramen conminuto usando rosca completa."},
                            {"t": "Colocar dos tornillos transsacros horizontales de rosca parcial en S1 para máxima compresión", "ok": False, "ir": "n1", "fb": "Doble error: la trayectoria horizontal en S1 dismórfico perfora la cortical anterior (lesión L5) y la rosca parcial comprime el foramen conminuto (lesión S1)."},
                        ],
                    },
                    "n2": {
                        "texto": "Ya en quirófano, al avanzar la aguja guía en S1 la vista outlet se ve centrada, pero en la vista lateral verdadera la punta está por ENCIMA de la línea de densidad cortical ilíaca (ICD). ¿Qué haces?",
                        "opciones": [
                            {"t": "Detenerte, retirar la aguja y redirigir el punto de entrada más posterior e inferior hasta quedar debajo de la línea ICD", "ok": True, "ir": "fin_ok", "fb": "Exacto: estar por encima de la línea ICD significa salir fuera del ala sacra directo hacia la raíz L5."},
                            {"t": "Continuar fresando porque la proyección outlet se ve bien", "ok": False, "ir": "fin_mal", "fb": "Confiar en una sola proyección fluoroscópica es la causa principal de lesión neurológica iatrogénica."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Los tornillos quedan 100 % intraóseos en inlet, outlet y lateral verdadera, y la placa sinfisaria cierra el arco anterior. La paciente despierta con L5 y S1 5/5."},
                    "fin_mal": {"fin": True, "texto": "Ignorar el dismorfismo o las tres vistas fluoroscópicas condujo a complicación evitable. La planificación en TC y la disciplina fluoroscópica son innegociables."},
                },
            },
        },
        # =====================================================================
        # TEMA 3: Fracturas de acetábulo
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-pel-acetabulo-clasificacion",
            "titulo": "Fracturas de acetábulo",
            "anio": "R3",
            "bloque": 1,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Columnas anterior y posterior, 6 líneas de Letournel, proyecciones de Judet y TC 3D",
            "minutos": 18,
            "preguntaInicial": "En la proyección oblicua obturatriz de una fractura compleja de acetábulo observas un pico triangular de hueso ilíaco intacto sobresaliendo lateralmente por encima de la articulación desplazada ('signo de la espuela' o spur sign): ¿qué tipo exacto de Judet-Letournel confirma de inmediato?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El acetábulo es una cavidad articular profunda sostenida por una arquitectura en 'Y invertida' formada por dos columnas óseas. Clasificar con exactitud una fractura acetabular mediante la radiografía AP de pelvis, las dos proyecciones oblicuas de Judet y la tomografía 3D no es un ejercicio académico: determina directamente qué abordaje quirúrgico necesitarás, si el paciente requiere una o dos incisiones y si la articulación es reconstruible o candidata a artroplastia aguda.",
                "secciones": [
                    {
                        "titulo": "Anatomía arquitectónica en Y invertida: columnas, paredes y lámina cuadrilátera",
                        "rotulos": [
                            "Columna anterior (iliopubiana): de la cresta ilíaca a la sínfisis del pubis",
                            "Columna posterior (ilioisquiática): de la escotadura ciática mayor a la tuberosidad isquiática",
                            "Techo acetabular (domo de carga) y lámina cuadrilátera medial",
                        ],
                        "puntos": [
                            "Judet y Letournel simplificaron la compleja geometría pélvica describiendo el acetábulo como una cavidad suspendida entre dos grandes pilares óseos que forman una 'Y invertida'. La COLUMNA ANTERIOR (o iliopubiana) es más larga y delgada: se extiende desde la parte anterior de la cresta ilíaca y el ala ilíaca, desciende por el borde pélvico (línea iliopectínea), incluye la pared anterior y la mitad anterior del techo acetabular, y termina en la rama superior y sínfisis del pubis.",
                            "La COLUMNA POSTERIOR (o ilioisquiática) es más corta, gruesa y densa —un verdadero bloque de anclaje para placas y tornillos—: comienza en el ángulo superior de la escotadura ciática mayor, forma la pared posterior y la escotadura ciática menor (con la espina ciática), y desciende hasta la tuberosidad isquiática. Las PAREDES (anterior y posterior) son los rebordes periféricos que contienen la cabeza femoral; la pared posterior es mucho más gruesa y soporta una carga crítica cuando la cadera se flexiona (como al chocar la rodilla contra el tablero del automóvil).",
                            "En la cara intrapélvica del acetábulo se encuentra la LÁMINA CUADRILÁTERA (pared medial), una placa ósea delgada situada directamente detrás del trasfondo acetabular que impide la protrusión medial de la cabeza femoral hacia la pelvis menor. En el adulto mayor osteoporótico, una caída lateral sobre el trocánter empuja la cabeza femoral medialmente rompiendo la columna anterior y desplazando la lámina cuadrilátera junto con impactación del techo superomedial.",
                        ],
                        "figura": fig_png("r3-pel-nb3-columnas", "Arquitectura en Y invertida del acetábulo: columna anterior (oro), columna posterior (turquesa) y lámina cuadrilátera."),
                    },
                    {
                        "titulo": "Lectura sistemática de las seis líneas radiográficas en AP y proyecciones de Judet",
                        "rotulos": [
                            "Las seis líneas fundamentales de la radiografía AP de pelvis",
                            "Proyección oblicua obturatriz (45° elevando la cadera lesionada): columna anterior + pared posterior",
                            "Proyección oblicua ilíaca (45° elevando la cadera sana): columna posterior + pared anterior",
                        ],
                        "puntos": [
                            "Antes de abrir la TC 3D, el R3 debe leer de memoria las SEIS LÍNEAS de Letournel en la radiografía AP estándar de pelvis: 1) línea iliopectínea (borde de la columna anterior); 2) línea ilioisquiática (borde de la columna posterior); 3) lágrima radiográfica o teardrop (formada por la pared medial/lámina cuadrilátera y el trasfondo acetabular); 4) techo o domo acetabular (zona subcondral superior de carga); 5) borde de la pared anterior (más medial y vertical); y 6) borde de la pared posterior (más lateral y prominente). Un truco diagnóstico clave: si la línea ilioisquiática está intacta pero la cabeza femoral se luxó atrás con un fragmento lateral, es una pared posterior aislada.",
                            "Las dos proyecciones oblicuas a 45° de Judet despliegan cada columna en perfil puro. En la OBLICUA OBTURATRIZ (el paciente gira 45° elevando la cadera LESIONADA; el agujero obturador se ve abierto en anillo completo) se visualizan con máxima nitidez la COLUMNA ANTERIOR (línea iliopectínea en perfil), la PARED POSTERIOR y el anillo obturador. En esta proyección se busca el famoso SIGNO DE LA ESPUELA ('spur sign'): un pico de hueso ilíaco todavía unido al sacro que sobresale lateralmente sobre el acetábulo desplazado medialmente, hallazgo PATOGNOMÓNICO de fractura asociada de ambas columnas.",
                            "En la OBLICUA ILÍACA (el paciente gira 45° elevando la cadera SANA; el ala ilíaca se ve desplegada en toda su anchura y el agujero obturador desaparece de perfil) se evalúan la COLUMNA POSTERIOR (borde de la escotadura ciática mayor y línea ilioisquiática), la PARED ANTERIOR y la extensión del trazo hacia la cresta ilíaca.",
                        ],
                        "figura": fig_svg("r3-pel-acetabulo-letournel", "Guía visual de las seis líneas AP, proyecciones oblicuas de Judet y los diez patrones de Judet-Letournel."),
                    },
                    {
                        "titulo": "Las cinco fracturas elementales de Judet-Letournel",
                        "rotulos": [
                            "Pared posterior (#1 en frecuencia) y columna posterior",
                            "Pared anterior y columna anterior",
                            "Fractura transversa: un solo trazo que divide el acetábulo en superior e inferior",
                        ],
                        "puntos": [
                            "Judet y Letournel dividieron todas las fracturas acetabulares en cinco patrones ELEMENTALES (trazo único o aislamiento de pared/columna) y cinco patrones ASOCIADOS (combinaciones más complejas). La fractura de PARED POSTERIOR es la más frecuente de todas (~25–30 %): afecta el reborde posterior sin romper la columna posterior (línea ilioisquiática intacta), ocurre por impacto axial con cadera flexionada ('dashboard injury') y se asocia con luxación posterior de cadera, impactación marginal osteocondral y fragmentos libres intraarticulares.",
                            "La fractura de COLUMNA POSTERIOR (3–5 %) separa todo el pilar ilioisquiático en bloque desde la escotadura ciática mayor hasta la rama isquiopubiana rompiendo la línea ilioisquiática y desplazando la cabeza medialmente junto a la columna. La fractura de PARED ANTERIOR (1–2 %) y la de COLUMNA ANTERIOR (3–5 %) rompen la línea iliopectínea y son especialmente prevalentes en adultos mayores por caída lateral sobre el trocánter.",
                            "La fractura TRANSVERSA (~5–10 %) es conceptualmente única: un solo plano de fractura cruza horizontal u oblicuamente ambas columnas (rompe TANTO la línea iliopectínea COMO la ilioisquiática) dividiendo el hueso innominado en un segmento superior (ilíaco) y uno inferior (isquiopubiano), SIN romper el anillo del agujero obturador. Según su altura respecto al domo, se subdivide en transtectal (cruza el techo de carga, la más inestable), yuxtatectal (borde del techo) e infratectal (por debajo del techo).",
                        ],
                        "figura": fig_png("r3-pel-nb3-columnas", "Diferenciación anatómica de pared posterior, columna aislada y trazo transverso sobre la Y invertida."),
                    },
                    {
                        "titulo": "Las cinco fracturas asociadas y el uso indispensable de la TC 3D",
                        "rotulos": [
                            "Transversa + pared posterior y fractura en T (trazo vertical al obturador)",
                            "Columna posterior + pared posterior y columna anterior + hemitransversa posterior",
                            "Fractura asociada de ambas columnas ('acetábulo flotante') y signo de la espuela",
                        ],
                        "puntos": [
                            "Los cinco patrones ASOCIADOS explican más de la mitad de las fracturas complejas que llegan a un centro de referencia. La combinación TRANSVERSA + PARED POSTERIOR (~20 %) es una de las más frecuentes y exige valorar la posición de la cabeza (a menudo luxada posteriormente) y la reducción tanto del componente transverso como de la pared posterior. La fractura EN T (~7 %) añade al trazo transverso una rama vertical que desciende hacia el agujero obturador, separando el segmento isquiopubiano en dos mitades independientes y dificultando mucho la reducción desde un solo abordaje.",
                            "La COLUMNA POSTERIOR + PARED POSTERIOR (3–4 %) presenta alto riesgo de lesión del nervio ciático y requiere reducción secuencial desde posterior. La COLUMNA ANTERIOR + HEMITRANSVERSA POSTERIOR (~7 %, patrón estrella del paciente geriátrico) combina un trazo en la columna anterior/pared anterior con un trazo transverso que sale hacia la columna posterior; suele acompañarse de protrusión medial de la lámina cuadrilátera y el 'signo de la gaviota' (gull sign) por impactación del techo superomedial.",
                            "La fractura de AMBAS COLUMNAS (~20 %) es la única lesión en la que NINGÚN segmento de la superficie articular acetabular permanece unido al esqueleto axial (sacro/ala ilíaca proximal): se describe como un 'acetábulo flotante'. En la TC axial los trazos en plano coronal (en vez de sagital como en la transversa) y el spur sign en la vista obturatriz sellan el diagnóstico. La TC con cortes finos y sustracción de la cabeza femoral en 3D es imprescindible para detectar impactación marginal, conminución de pared, cuerpos libres intraarticulares y el tamaño exacto de cada fragmento.",
                        ],
                        "figura": fig_svg("r3-pel-acetabulo-letournel", "Diferenciación clave en TC axial y 3D entre transversa, T, columna anterior + hemitransversa posterior y ambas columnas."),
                        "ejercicio": {
                            "pregunta": "En la TC axial a nivel del techo acetabular de una fractura de acetábulo ves el trazo principal orientado en plano anteroposterior (sagital), mientras que en otro paciente el trazo corre de medial a lateral (coronal) con signo de la espuela en la obturatriz. ¿A qué patrón corresponde cada uno?",
                            "respuesta": "El trazo axial en dirección anteroposterior (sagital) corresponde a una fractura transversa (o en T); el trazo en dirección mediolateral (coronal) junto con el spur sign es característico de una fractura asociada de ambas columnas.",
                        },
                    },
                    {
                        "titulo": "Criterios de estabilidad articular, arco de techo de Matta y manejo conservador",
                        "rotulos": [
                            "Reducción de urgencia de la cadera luxada y cuándo aplicar tracción esquelética",
                            "Medición del ángulo de arco de techo de Matta (>45° en las tres vistas)",
                            "Prueba de estrés bajo anestesia (EUA) en fracturas pequeñas de pared posterior",
                        ],
                        "puntos": [
                            "Toda luxación o subluxación traumática de cadera asociada a fractura acetabular es una URGENCIA ORTOPÉDICA: reducir de forma cerrada bajo sedación profunda idealmente en menos de 6 horas disminuye el riesgo de necrosis avascular de la cabeza femoral y la compresión prolongada del nervio ciático. Si la cadera queda inestable tras reducirla (típico en fracturas grandes de pared posterior o techo), coloca tracción esquelética femoral distal (10–15 % del peso corporal) para mantener la cabeza alejada del borde fracturado y evitar erosión condral mientras se planea la cirugía.",
                            "El manejo CONSERVADOR se reserva únicamente para fracturas congruentes y estables fuera de la zona principal de carga. Matta definió el ÁNGULO DE ARCO DE TECHO (roof-arc angle): trazando una vertical desde el centro de la cabeza femoral y otra línea hacia el punto donde el trazo entra al techo en las tres proyecciones (AP, obturatriz e ilíaca), un ángulo >45° en LAS TRES vistas (equivalente en TC a que los 10 mm superiores del domo estén intactos) junto con congruencia articular sin tracción indica estabilidad suficiente. Ojo: el arco de techo NO aplica a fracturas de pared posterior ni a fracturas de ambas columnas.",
                            "En fracturas aisladas de pared posterior pequeñas (<20–25 % de la pared) que parecen estables en reposo, la prueba dinámica de ESTRÉS BAJO ANESTESIA (EUA) bajo fluoroscopía (flexión 90°, aducción ligera y carga axial suave) identifica con precisión qué caderas se subluxan y necesitan fijación quirúrgica frente a las verdaderamente estables (que evolucionan muy bien de forma conservadora). En cambio, fragmentos >40–50 % de la pared posterior son casi siempre inestables y quirúrgicos.",
                        ],
                        "figura": fig_svg("r3-pel-acetabulo-letournel", "Criterios de estabilidad de Matta (arco de techo >45°), indicación de EUA en pared posterior y selección terapéutica."),
                    },
                    {
                        "titulo": "Factores pronósticos específicos: impactación marginal y paciente geriátrico",
                        "rotulos": [
                            "Impactación marginal osteocondral: por qué debes elevarla e injertarla",
                            "Signo de la gaviota (gull sign) en el adulto mayor: predictor de fracaso de ORIF",
                            "Criterios de congruencia secundaria en fracturas de ambas columnas",
                        ],
                        "puntos": [
                            "Uno de los grandes determinantes del fracaso tardío tras osteosíntesis de pared posterior es pasar por alto la IMPACTACIÓN MARGINAL: un segmento osteocondral del reborde acetabular queda hundido dentro del hueso esponjoso subyacente. Si reduces solo la pared externa sin desimpactar ese fragmento articular usando la cabeza femoral como molde y rellenando el defecto con injerto óseo autólogo o sustituto, queda una incongruencia articular que conduce a artrosis acelerada.",
                            "En adultos mayores (>65 años), el patrón clásico es columna anterior + hemitransversa posterior con protrusión de la lámina cuadrilátera y el SIGNO DE LA GAVIOTA ('gull sign': impactación del techo superomedial visible en la AP como el ala de una gaviota sobre la cabeza femoral). Anglen demostró que el gull sign en mayores de 60 años predice una altísima tasa de falla mecánica de la reducción abierta aislada, orientando a considerar osteosíntesis combinada con artroplastia total aguda ('fix and replace').",
                            "Como excepción muy puntual en ancianos frágiles con fractura de ambas columnas sin subluxación de la cabeza respecto a los fragmentos desplazados, los segmentos pueden moldearse alrededor de la cabeza femoral creando una 'congruencia secundaria' aceptable que permite tratamiento no quirúrgico selectivo cuando el riesgo anestésico es prohibitivo.",
                        ],
                        "figura": fig_png("r3-pel-nb3-kocher", "Correlación de los factores pronósticos acetabulares con la reconstrucción articular y preservación del techo."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Lectura de proyecciones de Judet y patrones clave de Letournel",
                    "columnas": ["Proyección / Patrón", "Estructuras visualizadas o lesionadas", "Signo radiográfico estrella", "Implicación clínica"],
                    "filas": [
                        ["Oblicua Obturatriz (45° cadera enferma arriba)", "Columna anterior + pared posterior + anillo obturador", "Spur sign (signo de la espuela)", "Patognomónico de fractura de ambas columnas"],
                        ["Oblicua Ilíaca (45° cadera sana arriba)", "Columna posterior + pared anterior + ala ilíaca", "Escotadura ciática y perfil de columna posterior", "Define extensión alta al ala ilíaca y calidad ósea posterior"],
                        ["Pared posterior (Elemental #1)", "Reborde posterior; línea ilioisquiática intacta", "Fragmento lateral + luxación posterior frecuente", "Reducir <6 h; EUA si <25 %; elevar impactación marginal"],
                        ["Col. anterior + hemitransversa posterior", "Patrón clásico geriátrico + lámina cuadrilátera", "Gull sign (signo de la gaviota en techo)", "Alto riesgo de fallo con ORIF aislada en >65 a -> valorar ATC aguda"],
                    ],
                },
                "banderas_rojas": [
                    "Dejar una luxación de cadera asociada a fractura acetabular sin reducir >6 horas: dispara la necrosis avascular de la cabeza femoral y la lesión del ciático.",
                    "Confiar solo en el porcentaje de pared posterior en la TC sin realizar estrés bajo anestesia (EUA) en defectos limítrofes (20–40 %): riesgo de inestabilidad crónica.",
                    "Omitir la desimpactación de una impactación marginal osteocondral o dejar un fragmento óseo atrapado dentro de la articulación.",
                    "Aplicar erróneamente la regla del ángulo de arco de techo de Matta a una fractura de pared posterior o de ambas columnas.",
                ],
                "perlas": [
                    "Obturatriz = columna Anterior + pared Posterior; Ilíaca = columna Posterior + pared Anterior.",
                    "El spur sign (signo de la espuela) en la oblicua obturatriz confirma fractura asociada de ambas columnas ('acetábulo flotante').",
                    "La línea iliopectínea representa la columna anterior y la línea ilioisquiática representa la columna posterior.",
                    "En la TC axial del domo, un trazo anteroposterior (sagital) sugiere transversa/T, mientras un trazo mediolateral (coronal) sugiere ambas columnas.",
                ],
            },
            "guion": {
                "entrada": "Frente a una radiografía de acetábulo llena de trazos cruzados es fácil sentirse perdido, hasta que aprendes a leer las seis líneas de Letournel y las dos vistas oblicuas de Judet. Hoy vamos a convertir esa geometría en un mapa claro para clasificar cualquiera de los diez patrones sin dudar.",
                "puentes": [
                    "Primero visualicemos el acetábulo como una Y invertida: qué forma cada columna, qué hacen las paredes y por qué importa la lámina cuadrilátera.",
                    "Ahora repasemos las seis líneas en la AP y el truco infalible para no confundir nunca la vista obturatriz con la ilíaca.",
                    "Recorramos los cinco patrones elementales, empezando por la fractura más frecuente: la pared posterior.",
                    "Pasemos a las cinco fracturas asociadas y a cómo la TC axial y 3D aclara el patrón en segundos.",
                    "Veamos cuándo una fractura es realmente estable con el arco de techo de Matta y la prueba de estrés bajo anestesia.",
                    "Cerremos con dos detalles pronósticos que marcan la diferencia en quirófano: la impactación marginal y el signo de la gaviota en el adulto mayor.",
                ],
                "cierre": "Llévate esta brújula mental: obturatriz ve columna anterior y pared posterior (más el signo de la espuela); ilíaca ve columna posterior y pared anterior; reduce toda luxación en menos de seis horas y nunca cierres una pared posterior sin buscar y elevar la impactación marginal.",
            },
            "guias": [
                {"nombre": "AO Surgery Reference · Acetabulum Diagnosis & Classification", "anio": 2024, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/acetabulum"},
                {"nombre": "Letournel Classification and Radiographic Evaluation of Acetabular Fractures (PMC)", "anio": 2018, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6153081/"},
                {"nombre": "Geriatric Acetabular Fractures and the Gull Sign (PubMed)", "anio": 2003, "url": "https://pubmed.ncbi.nlm.nih.gov/12954822/"},
            ],
            "tarjetas": [
                card(1, "¿Qué dos líneas de la radiografía AP de pelvis representan las columnas anterior y posterior del acetábulo?", "Línea iliopectínea = columna anterior; línea ilioisquiática = columna posterior."),
                card(2, "¿Qué estructuras se visualizan mejor en la proyección oblicua obturatriz de Judet?", "La columna anterior (línea iliopectínea), la pared posterior y el anillo del agujero obturador."),
                card(3, "¿Qué estructuras se visualizan mejor en la proyección oblicua ilíaca de Judet?", "La columna posterior (escotadura ciática/ilioisquiática), la pared anterior y el ala ilíaca."),
                card(4, "¿De qué patrón acetabular es patognomónico el 'signo de la espuela' (spur sign) en la vista obturatriz?", "De la fractura asociada de ambas columnas ('acetábulo flotante', donde ningún segmento articular queda unido al sacro)."),
                card(5, "¿Cuál es la fractura elemental más frecuente del acetábulo?", "La fractura de pared posterior (~25–30 % del total), frecuentemente asociada a luxación posterior de cadera."),
                card(6, "¿Cuál es la diferencia radiográfica clave entre una fractura transversa y una fractura en T?", "La transversa tiene un solo trazo que respeta el agujero obturador; la fractura en T añade una rama vertical que divide el agujero obturador."),
                card(7, "¿Qué indica en la TC axial del domo acetabular un trazo orientado en plano anteroposterior (sagital) frente a mediolateral (coronal)?", "Trazo anteroposterior = transversa o T; trazo mediolateral (coronal) = columna aislada o ambas columnas."),
                card(8, "¿Qué define el ángulo de arco de techo de Matta para estabilidad en manejo conservador?", "Un ángulo >45° en las tres proyecciones (AP, obturatriz e ilíaca) —equivalente a los 10 mm superiores del techo intactos en TC— con cadera congruente."),
                card(9, "¿A qué dos fracturas acetabulares NO se les puede aplicar la regla del ángulo de arco de techo de Matta?", "A las fracturas de pared posterior y a las fracturas asociadas de ambas columnas."),
                card(10, "¿Qué prueba define la estabilidad en una fractura de pared posterior de tamaño limítrofe (20–40 %)?", "El examen dinámico de estrés bajo anestesia (EUA) con fluoroscopía en flexión de 90° y carga axial."),
                card(11, "¿Qué es el 'signo de la gaviota' (gull sign) y qué pronóstico conlleva?", "Impactación del techo acetabular superomedial en ancianos (típico en columna anterior + hemitransversa posterior); predice alta tasa de fallo con ORIF aislada."),
                card(12, "¿Cómo debe manejarse quirúrgicamente la impactación marginal en una fractura de pared posterior?", "Desimpactar el fragmento osteocondral usando la cabeza femoral como plantilla, rellenar el hueco esponjoso con injerto óseo y sostenerlo al reducir la pared."),
            ],
            "preguntas": [
                preg(1, "En la proyección oblicua obturatriz de un paciente con trauma de alta energía observas un fragmento triangular de hueso ilíaco proximal proyectado lateralmente sobre el techo acetabular desplazado medialmente ('spur sign'). ¿Cuál es el diagnóstico?", [
                    ("Fractura asociada de ambas columnas", True, "El signo de la espuela demuestra que toda la superficie articular se separó del ilion unido al esqueleto axial ('acetábulo flotante')."),
                    ("Fractura elemental de pared posterior", False, "La pared posterior mantiene intactas ambas columnas y nunca produce spur sign."),
                    ("Fractura transversa infratectal", False, "En la transversa el segmento superior del techo sigue unido al hueso ilíaco proximal."),
                    ("Fractura aislada de pared anterior", False, "Compromete únicamente el reborde anterior sin desconectar ambas columnas."),
                ]),
                preg(2, "¿Cuál es la posición correcta del paciente para tomar una proyección oblicua OBTURATRIZ de la cadera izquierda?", [
                    ("Elevar la cadera izquierda (lesionada) 45° respecto a la mesa radiográfica", True, "Al elevar 45° el lado lesionado, el agujero obturador se abre en plano frontal y se perfilan la columna anterior y la pared posterior."),
                    ("Elevar la cadera derecha (sana) 45° respecto a la mesa", False, "Elevar la cadera sana produce la proyección oblicua ilíaca de la cadera lesionada."),
                    ("Decúbito prono con rotación de 20°", False, "Las vistas de Judet se obtienen en decúbito supino inclinando 45° la pelvis."),
                    ("Inclinación caudal del rayo a 40° en supino neutro", False, "Eso corresponde a una proyección inlet del anillo pélvico, no a Judet."),
                ]),
                preg(3, "Un paciente de 32 años sufre choque automovilístico con rodilla contra el tablero. En la Rx AP la línea iliopectínea y la línea ilioisquiática están íntegras, pero hay luxación posterior de cadera y un gran fragmento lateral superoposterior. ¿Cuál es el patrón de Letournel?", [
                    ("Fractura elemental de pared posterior", True, "Líneas iliopectínea e ilioisquiática intactas descartan fractura de columnas; el fragmento lateral con luxación posterior es clásico de pared posterior."),
                    ("Fractura de columna posterior", False, "La columna posterior siempre interrumpe la línea ilioisquiática."),
                    ("Fractura transversa + pared posterior", False, "Un componente transverso interrumpe tanto la línea iliopectínea como la ilioisquiática."),
                    ("Fractura en T", False, "La fractura en T compromete ambas columnas y además divide el anillo obturador."),
                ]),
                preg(4, "Un varón de 74 años cae sobre su cadera derecha; la TC muestra fractura de columna anterior + hemitransversa posterior con protrusión de la lámina cuadrilátera y un 'signo de la gaviota' (gull sign) marcado en el techo superomedial. ¿Qué implica este signo?", [
                    ("Impactación severa del techo superomedial con alto riesgo de fracaso si se intenta solo reducción abierta y fijación interna", True, "En mayores de 65 años el gull sign se asocia a pérdida de reducción y artrosis rápida, favoreciendo planear fijación más artroplastia aguda."),
                    ("Signo benigno de congruencia secundaria que garantiza éxito con reposo en cama", False, "El gull sign indica colapso subcondral de la zona de carga, no congruencia estable."),
                    ("Indicación absoluta de abordaje Kocher-Langenbeck aislado", False, "La lesión principal es de columna anterior y lámina cuadrilátera, no posterior pura."),
                    ("Artefacto normal del cartílago trirradiado en el anciano", False, "El cartílago trirradiado está fusionado desde la adolescencia."),
                ]),
                preg(5, "Un paciente tiene una fractura transversa infratectal no desplazada con ángulos de arco de techo de Matta de 55° en AP, 52° en obturatriz y 50° en ilíaca, y cabeza femoral concéntrica sin tracción. ¿Cuál es el manejo más apropiado?", [
                    ("Tratamiento conservador con apoyo protegido y seguimiento radiográfico seriado", True, "Arcos de techo >45° en las tres vistas con articulación congruente fuera de tracción cumplen los criterios de Matta para manejo no quirúrgico."),
                    ("Fijación urgente mediante doble abordaje anterior y posterior", False, "Operar una fractura congruente fuera de la zona de carga expone innecesariamente a riesgos quirúrgicos mayores."),
                    ("Artroplastia total de cadera inmediata", False, "No hay indicación de prótesis en un acetábulo congruente y estable."),
                    ("Tracción esquelética continua durante 12 semanas", False, "La tracción prolongada es obsoleta y morbosa cuando la cadera es estable."),
                ]),
                preg(6, "Un paciente joven con fractura de pared posterior de 25 % tras reducción cerrada de luxación de cadera se ve congruente en la TC estática. ¿Qué paso define con seguridad si requiere cirugía o manejo conservador?", [
                    ("Realizar examen dinámico de estrés bajo anestesia (EUA) con fluoroscopía en flexión y carga axial", True, "El EUA demuestra de forma objetiva si existe subluxación posterior oculta en fracturas limítrofes del 20–40 % de la pared."),
                    ("Medir el ángulo de arco de techo de Matta en la AP", False, "El arco de techo de Matta no evalúa la estabilidad de la pared posterior."),
                    ("Permitir carrera libre inmediata para probar la cadera", False, "Someter la cadera sin probar estabilidad puede provocar reluxación y daño condral."),
                    ("Repetir una resonancia magnética a las 6 semanas", False, "La decisión de estabilidad debe tomarse en los primeros días antes de la consolidación fibrosa."),
                ]),
                preg(7, "Al analizar una fractura transversa de acetábulo, ¿qué característica la diferencia de una fractura de ambas columnas en los cortes axiales de la TC a nivel del techo?", [
                    ("La fractura transversa corre en orientación anteroposterior (sagital), mientras ambas columnas corre en orientación mediolateral (coronal)", True, "Esta regla en los cortes axiales del domo es uno de los criterios más confiables para separar ambos patrones."),
                    ("La fractura transversa siempre rompe el anillo del agujero obturador", False, "Es al revés: la transversa pura respeta el agujero obturador."),
                    ("En la fractura transversa ningún segmento articular queda unido al ilion", False, "En la transversa el segmento superior del techo sí queda unido al ilion; el acetábulo flotante es de ambas columnas."),
                    ("La fractura de ambas columnas nunca desplaza la línea ilioisquiática", False, "Ambas columnas interrumpe tanto la línea iliopectínea como la ilioisquiática."),
                ]),
                preg(8, "En una fractura de pared posterior con impactación marginal osteocondral visible en la TC, ¿cuál es la consecuencia de fijar solo la cortical externa de la pared sin elevar el fragmento impactado?", [
                    ("Incongruencia articular persistente, inestabilidad sutil y artrosis postraumática acelerada", True, "Sin desimpactar y rellenar con injerto óseo el defecto subcondral, el escalón articular destruye rápidamente el cartílago de la cabeza femoral."),
                    ("El fragmento impactado se desimpacta espontáneamente al iniciar la marcha", False, "El hueso subcondral impactado consolida en mala posición si no se eleva quirúrgicamente."),
                    ("Se previene la osificación heterotópica", False, "No tiene relación protectora sobre la osificación heterotópica."),
                    ("Mejora la vascularización de la cabeza femoral", False, "Al contrario, la incongruencia aumenta las presiones focales y el daño articular."),
                ]),
            ],
            "caso": {
                "titulo": "Lectura de Judet y decisión quirúrgica en pared posterior",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 39 años sufre choque frontal con rodilla contra el tablero. Llega con la cadera derecha en flexión, aducción y rotación interna, nervio ciático intacto. La Rx muestra luxación posterior de cadera con fractura de pared posterior. ¿Cuál es la primera acción prioritaria?",
                        "opciones": [
                            {"t": "Reducción cerrada urgente bajo sedación profunda (<6 h), verificar estabilidad y solicitar TC post-reducción con cortes finos", "ok": True, "ir": "n2", "fb": "Correcto: reducir la cadera lo antes posible protege la circulación de la cabeza femoral y alivia al nervio ciático; la TC siempre va después de reducir."},
                            {"t": "Mantener la cadera luxada hasta mañana para tomar la TC 3D primero y operar de una vez", "ok": False, "ir": "n1", "fb": "Error crítico: retrasar la reducción dispara la necrosis avascular y la lesión isquémica del nervio ciático."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras reducir la cadera, la TC muestra una fractura de pared posterior que compromete 45 % de la pared, con un fragmento de impactación marginal hundido 5 mm y un pequeño fragmento osteocondral libre en el trasfondo. ¿Qué conducta corresponde?",
                        "opciones": [
                            {"t": "Fijación quirúrgica (Kocher-Langenbeck): extraer el cuerpo libre, desimpactar el margen articular con injerto óseo y fijar la pared posterior con placa de reconstrucción", "ok": True, "ir": "fin_ok", "fb": "Perfecto: un defecto >40 % con cuerpo libre intraarticular e impactación marginal tiene indicación quirúrgica absoluta para restaurar congruencia y estabilidad."},
                            {"t": "Manejo conservador en descarga 6 semanas porque la cabeza ya quedó dentro del acetábulo", "ok": False, "ir": "fin_mal", "fb": "Dejar un cuerpo libre intraarticular y una pared >40 % inestable garantiza reluxación y artrosis rápida."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Se realiza la reducción anatómica (<1 mm), desimpactación con injerto de trocánter mayor y extracción del fragmento libre. A un año el paciente camina sin dolor y sin signos de artrosis."},
                    "fin_mal": {"fin": True, "texto": "Omitir la urgencia de reducción o la indicación quirúrgica ante inestabilidad e impactación marginal condena la cadera a artrosis temprana."},
                },
            },
        },
        # =====================================================================
        # TEMA 4: Abordajes quirúrgicos de acetábulo
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-pel-acetabulo-abordajes",
            "titulo": "Abordajes quirúrgicos de acetábulo",
            "anio": "R3",
            "bloque": 1,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Kocher-Langenbeck, ilioinguinal, Stoppa modificado, reducción anatómica y protección ciática",
            "minutos": 18,
            "preguntaInicial": "Vas a abordar una fractura de pared y columna posterior mediante Kocher-Langenbeck: ¿qué posición exacta deben mantener la cadera y la rodilla durante todo el procedimiento para minimizar la tracción iatrogénica sobre el nervio ciático y qué músculo corto debes preservar para no necrosar la cabeza femoral?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Elegir y ejecutar correctamente el abordaje quirúrgico del acetábulo es el paso decisivo para lograr la meta de Matta: una reducción articular anatómica con menos de 1 a 2 milímetros de escalón. El R3 debe dominar los tres pilares quirúrgicos modernos —Kocher-Langenbeck para la columna/pared posterior, Ilioinguinal y Stoppa modificado (intrapélvico anterior) con ventana lateral para la columna anterior y la lámina cuadrilátera—, conociendo cada plano anatómico, cada ventana vascular y las maniobras clave para proteger el nervio ciático y la arteria circunfleja femoral medial.",
                "secciones": [
                    {
                        "titulo": "Selección estratégica del abordaje según el patrón de Letournel",
                        "rotulos": [
                            "Regla básica: exponer la columna con mayor desplazamiento y escalón articular",
                            "Cuándo basta un solo abordaje frente a abordajes secuenciales o combinados",
                            "Papel de la osteotomía digástrica trocantérica ('surgical hip dislocation')",
                        ],
                        "puntos": [
                            "Ningún abordaje único expone con igual facilidad toda la circunferencia del acetábulo sin morbilidad excesiva (el viejo iliofemoral extendido se usa hoy solo en casos excepcionales tardíos por su enorme tasa de osificación heterotópica y debilidad abductora). La regla estratégica es elegir el abordaje que da acceso directo a la columna dominante y a la pared con mayor desplazamiento articular: KOCHER-LANGENBECK para pared posterior, columna posterior, columna + pared posterior y la mayoría de transversas o T con predominio posterior; e ILIOINGUINAL o STOPPA MODIFICADO + VENTANA LATERAL para pared anterior, columna anterior, columna anterior + hemitransversa posterior y la inmensa mayoría de fracturas de ambas columnas.",
                            "En fracturas en T o transversas transtectales con desplazamiento severo de ambas columnas que no logra reducirse indirectamente desde un solo lado, puede requerirse un abordaje secuencial o combinado (anterior + posterior) planificado desde el inicio, o una extensión trocantérica desde posterior.",
                            "La OSTEOTOMÍA TROCANTÉRICA DIGÁSTRICA (técnica de Ganz de luxación quirúrgica controlada de cadera) preserva el glúteo medio y el vasto lateral en continuidad sobre la pastilla trocantérica y respeta intacta la arteria circunfleja femoral medial profunda al obturador externo: amplía enormemente la visualización del techo anterosuperior y de la cabeza femoral (lesiones de Pipkin o fracturas del domo) sin el riesgo de necrosis avascular de los abordajes antiguos.",
                        ],
                        "figura": fig_svg("r3-pel-abordajes-acetabulo", "Mapa de decisión de los abordajes acetabulares: Kocher-Langenbeck, ilioinguinal, Stoppa modificado y metas de Matta."),
                    },
                    {
                        "titulo": "Abordaje de Kocher-Langenbeck: técnica y protección del ciático y vasos",
                        "rotulos": [
                            "Posición prono o lateral: cadera EXTENDIDA y rodilla FLEXIONADA a 90°",
                            "Protección de la arteria circunfleja femoral medial: preservar el cuadrado femoral",
                            "Relación del nervio ciático con el piriforme y retractores en escotaduras ciáticas",
                        ],
                        "puntos": [
                            "El abordaje de KOCHER-LANGENBECK expone toda la columna posterior (desde la escotadura ciática mayor hasta la tuberosidad isquiática) y la pared posterior. Se divide la fascia lata distalmente y se abren las fibras del glúteo mayor proximalmente (evitando exceder hacia proximal las ramas del nervio glúteo inferior). La maniobra más importante de todo el procedimiento para proteger al NERVIO CIÁTICO es mantener en todo momento la CADERA EN EXTENSIÓN y la RODILLA FLEXIONADA A 90°: esta postura relaja la tensión longitudinal del ciático (sobre todo su división peronea común, más lateral y superficial).",
                            "Tras identificar el nervio ciático descansando sobre la cara posterior del músculo cuadrado femoral, se localizan los rotadores externos cortos (piriforme, gémino superior, obturador interno y gémino inferior). Se desinsertan sus tendones a 1–1.5 cm de su inserción femoral (marcándolos con suturas) para abatirlos medialmente como un 'colchón protector' entre el retractor y el nervio ciático. REGLA VASCULAR ABSOLUTA: JAMÁS desinsertes el músculo CUADRADO FEMORAL ni te acerques a la fosa trocantérica, pues la rama profunda de la arteria circunfleja femoral medial (irrigación principal de la cabeza femoral) emerge justo a lo largo del borde superior del cuadrado femoral y obturador externo.",
                            "Los retractores de Hohmann especiales de punta roma colocados en la escotadura ciática mayor y menor deben apoyarse sobre hueso bajo el obturador interno sin comprimir el tronco ciático ni el paquete glúteo superior en el vértice de la escotadura ciática mayor (su lesión provoca sangrado intrapélvico masivo de muy difícil control). En fracturas transversas o de columna posterior, el dedo índice introducido por la escotadura ciática mayor permite palpar directamente la reducción de la lámina cuadrilátera y la columna anterior.",
                        ],
                        "figura": fig_png("r3-pel-nb3-kocher", "Exposición posterior de Kocher-Langenbeck: fijación de pared y columna posterior con protección directa del nervio ciático."),
                        "ejercicio": {
                            "pregunta": "Durante un abordaje de Kocher-Langenbeck, el asistente sugiere estirar la rodilla del paciente para facilitar la fluoroscopía mientras mantiene la cadera flexionada a 50°. ¿Por qué debes rechazarlo de inmediato?",
                            "respuesta": "Flexionar la cadera y extender la rodilla estira al máximo el nervio ciático (como una maniobra de Lasègue sostenida) y multiplica el riesgo de lesión ciática iatrogénica; la posición protectora obligatoria es cadera extendida y rodilla flexionada a 90°.",
                        },
                    },
                    {
                        "titulo": "Abordaje ilioinguinal de Letournel y sus tres ventanas anatómicas",
                        "rotulos": [
                            "Incisión y disección del conducto inguinal: nervio femorocutáneo lateral e ilioinguinal",
                            "Las tres ventanas clásicas delimitadas por el psoas y los vasos ilíacos externos",
                            "Reducción indirecta de columna anterior, pared anterior y columna posterior",
                        ],
                        "puntos": [
                            "El abordaje ILIOINGUINAL es un abordaje extraperitoneal puramente anterior que expone desde la articulación sacroilíaca y toda la fosa ilíaca interna hasta la sínfisis del pubis sin desinsertar nunca los músculos abductores de la cadera (recuperación rápida y tasa muy baja de osificación heterotópica). Su incisión sigue los dos tercios anteriores de la cresta ilíaca hasta la EIAS y luego corre 2 cm por encima del ligamento inguinal hasta la línea media sobre el pubis. Al abrir el oblicuo externo se identifica y protege el nervio ilioinguinal, el cordón espermático/ligamento redondo y, justo medial a la EIAS, el nervio femorocutáneo lateral (LFCN).",
                            "Se libera la fascia iliopectínea que separa la laguna muscular (iliopsoas + nervio femoral) de la laguna vascular (arteria y vena ilíacas externas + linfáticos), pasando lazos elásticos alrededor del psoas/femoral, de los vasos ilíacos externos y del cordón espermático. Esto crea las TRES VENTANAS CLÁSICAS de trabajo: 1) VENTANA LATERAL (lateral al iliopsoas: expone fosa ilíaca interna, articulación SI y porción proximal de columna anterior); 2) VENTANA MEDIA (entre iliopsoas/femoral y vasos ilíacos externos: da acceso a la eminencia iliopectínea, borde pélvico y lámina cuadrilátera); y 3) VENTANA MEDIAL (medial a los vasos ilíacos externos: expone rama superior, sínfisis y espacio de Retzius).",
                            "Las complicaciones específicas que vigila el R3 en el ilioinguinal son la tracción excesiva sobre la vena ilíaca externa (riesgo de trombosis venosa profunda o desgarro), la lesión del nervio femoral (parálisis del cuádriceps), la lesión de la corona mortis al trabajar entre ventanas media y medial, y la hernia inguinal si no se repara cuidadosamente el piso posterior y la aponeurosis del oblicuo externo al cerrar.",
                        ],
                        "figura": fig_svg("r3-pel-abordajes-acetabulo", "Las tres ventanas del abordaje ilioinguinal y su comparación con la exposición intrapélvica de Stoppa modificado."),
                    },
                    {
                        "titulo": "Abordaje de Stoppa modificado (AIP) combinado con ventana lateral",
                        "rotulos": [
                            "Por qué ha sustituido en muchos casos a la ventana media del ilioinguinal",
                            "Exposición directa de la lámina cuadrilátera y placas infrapectíneas de sostén",
                            "Adición de la ventana lateral sobre cresta ilíaca para reducir el ala y colocar tornillos",
                        ],
                        "puntos": [
                            "El abordaje de STOPPA MODIFICADO (intrapélvico anterior) combinado con la VENTANA LATERAL del ilioinguinal se ha convertido en el abordaje anterior predilecto en gran parte del mundo para fracturas de columna anterior, columna anterior + hemitransversa posterior y ambas columnas. Su enorme ventaja es que evita disecar la peligrosa ventana media alrededor de los vasos ilíacos externos y del conducto inguinal, al tiempo que ofrece una visualización directa (de frente, desde el lado contralateral) de toda la lámina cuadrilátera y la cara medial de la columna posterior.",
                            "Permite reducir la protrusión medial de la cabeza femoral con empujadores esféricos ('ball-spike pushers') apoyados en discos, colocar placas de sostén infrapectíneas o placas específicas para la lámina cuadrilátera que actúan como pared medial, e introducir tornillos largos de columna posterior de dirección anterógrada desde la ventana lateral para fijar el componente hemitransverso posterior sin necesidad de voltear al paciente.",
                            "La adición de la VENTANA LATERAL (incisión corta a lo largo de la cresta ilíaca anterior elevando subperiósticamente el músculo ilíaco) se combina en ~70–80 % de los casos para reducir la extensión alta al ala ilíaca, aplicar pinzas de reducción de la columna posterior y dirigir los tornillos de columna posterior desde proximal.",
                        ],
                        "figura": fig_svg("r3-pel-abordajes-acetabulo", "Sinergia de Stoppa modificado más ventana lateral para controlar ambas columnas y la lámina cuadrilátera."),
                    },
                    {
                        "titulo": "Técnicas de reducción articular y fijación libre de tornillos intraarticulares",
                        "rotulos": [
                            "Secuencia 'de periférico a central' en fracturas de ambas columnas",
                            "Placas de reconstrucción 3.5 mm, tornillos de columna y 'spring plates'",
                            "Seguridad articular: cómo evitar tornillos dentro de la articulación de la cadera",
                        ],
                        "puntos": [
                            "En fracturas complejas de ambas columnas se sigue la regla de oro 'DE PERIFÉRICO A CENTRAL': primero se reduce anatómicamente el fragmento alto del ala ilíaca contra el segmento ilíaco intacto unido al sacro (creando un 'techo de referencia' estable); después se reduce la columna anterior y la lámina cuadrilátera contra ese techo reconstruido; y finalmente se reduce la columna posterior (con pinzas asimétricas o tornillos de tracción largos) antes de fijar definitivamente.",
                            "Para la pared posterior, la fijación clásica combina tornillos interfragmentarios de compresión (cuando el fragmento es grande) o placas en resorte ('spring plates' de un tercio de tubo moldeadas con ganchos que abrazan fragmentos marginales pequeños sin perforarlos) cubiertas por una placa de reconstrucción de 3.5 mm moldeada en contrafuerte desde la tuberosidad isquiática hasta el ala ilíaca retroacetabular.",
                            "Evitar un TORNILLO INTRAARTICULAR es obligación absoluta en quirófano: 1) nunca coloques tornillos perpendiculares justo sobre la zona de peligro central de la placa retroacetabular (angúlalos hacia afuera alejándote de la articulación o déjalos vacíos sobre el centro del domo); 2) escucha y siente la broca (si cae al vacío articular detente); 3) mueve la cadera en arco completo comprobando ausencia de crepitación; y 4) confirma con fluoroscopía en múltiples ángulos tangenciales al acetábulo (AP, obturatriz e ilíaca) que cada tornillo quede claramente fuera del círculo subcondral de la cabeza femoral.",
                        ],
                        "figura": fig_png("r3-pel-nb3-kocher", "Moldeado de placa de reconstrucción posterior y zonas de seguridad para evitar penetración intraarticular."),
                    },
                    {
                        "titulo": "Criterios radiográficos de Matta y pronóstico a largo plazo",
                        "rotulos": [
                            "Escala de reducción de Matta: anatómica (0–1 mm), imperfecta (2–3 mm), pobre (>3 mm)",
                            "Correlación directa entre calidad de reducción y supervivencia articular a 10–20 años",
                            "Factores independientes de mal pronóstico pese a buena reducción",
                        ],
                        "puntos": [
                            "Matta estableció los criterios estándar para calificar el desplazamiento residual máximo en las tres radiografías posoperatorias: REDUCCIÓN ANATÓMICA (0 a 1 mm de desplazamiento), IMPERFECTA (2 a 3 mm) y POBRE (>3 mm). En sus series históricas, el 80–85 % de las caderas con reducción anatómica alcanzaron resultados clínicos buenos o excelentes a 10–20 años, mientras que las reducciones pobres (>3 mm) desarrollaron artrosis postraumática severa y conversión a prótesis en más de la mitad de los pacientes.",
                            "Sin embargo, incluso con reducción anatómica perfecta, existen factores intrínsecos del trauma que ensombrecen el pronóstico y deben explicarse al paciente en el consentimiento informado: lesión condral directa severa de la cabeza femoral, impactación marginal extensa del techo (gull sign), conminución severa de pared posterior, edad >50–60 años, luxación reducida tardíamente (>12 h) y retraso quirúrgico mayor de 2 a 3 semanas.",
                            "La preparación meticulosa del instrumental (pinzas de reducción pélvica Jungbluth, Matta, King-Tong, pinza de puntas asimétrica, empujadores esféricos y mesa radiolúcida) es la mitad del éxito de una cirugía acetabular.",
                        ],
                        "figura": fig_svg("r3-pel-abordajes-acetabulo", "Escala de reducción de Matta y predictores clínicos de supervivencia articular en cirugía acetabular."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección y estructuras en riesgo de los abordajes de acetábulo",
                    "columnas": ["Abordaje", "Patrones ideales", "Estructuras críticas en riesgo", "Maniobra protectora clave"],
                    "filas": [
                        ["Kocher-Langenbeck", "Pared P, Columna P, Col+Pared P, Transversa/T posterior", "Nervio ciático, arteria circunfleja femoral medial, paquete glúteo superior", "Cadera extendida + rodilla 90°; NO cortar cuadrado femoral"],
                        ["Ilioinguinal", "Columna A, Pared A, Ambas columnas, Col A + HTP", "Vasos ilíacos externos, nervio femoral, LFCN, corona mortis", "Lazos vasculares suaves; limitar tracción sobre vena ilíaca"],
                        ["Stoppa modificado + ventana lateral", "Lámina cuadrilátera, Columna A, Col A + HTP, Ambas columnas", "Corona mortis, nervio obturador, vejiga, vasos ilíacos externos", "Cirujano contralateral; ligar corona mortis; Foley previo"],
                        ["Osteotomía digástrica trocantérica (Ganz)", "Techo anterosuperior, Pipkin, transversa transtectal", "Rama profunda de arteria circunfleja femoral medial", "Conservar continuidad glúteo medio-vasto lateral y obturador externo"],
                    ],
                },
                "banderas_rojas": [
                    "Mantener la cadera flexionada y la rodilla extendida durante Kocher-Langenbeck: tracción directa del nervio ciático y pie caído posoperatorio.",
                    "Desinsertar el músculo cuadrado femoral en Kocher-Langenbeck: lesiona la arteria circunfleja femoral medial y provoca necrosis avascular de la cabeza femoral.",
                    "Colocar tornillos perpendiculares en la 'zona de peligro' media de la placa retroacetabular sin vistas tangenciales: tornillo intraarticular que destruye la cabeza femoral en semanas.",
                    "Tracción agresiva con retractores metálicos sobre el borde de la escotadura ciática mayor: riesgo de desgarro de la arteria glútea superior con sangrado retroperitoneal masivo.",
                ],
                "perlas": [
                    "Posición protectora universal del ciático en Kocher-Langenbeck: cadera en extensión y rodilla flexionada a 90 grados.",
                    "Preserva siempre el músculo cuadrado femoral para blindar la rama profunda de la arteria circunfleja femoral medial.",
                    "En fractura de ambas columnas reduce 'de periférico a central': primero une el ala ilíaca al segmento sacroilíaco intacto para crear tu plantilla de techo.",
                    "Una reducción anatómica de Matta (<=1 mm) es el factor modificable por el cirujano con mayor impacto en evitar la artrosis postraumática.",
                    "En el abordaje de Stoppa modificado, la ligadura controlada de la corona mortis (anastomosis entre la arteria obturatriz y la epigástrica inferior o ilíaca externa, presente hasta en 30–40 % de los pacientes) debe realizarse de forma electiva bajo visión directa antes de disecar la lámina cuadrilátera.",
                    "Al colocar tornillos cercanos al techo acetabular en cualquier abordaje, aplica la regla de 'dirigir el tornillo lejos de la articulación' y confirma en las tres vistas (AP, obturatriz e ilíaca) más una prueba de arco de movilidad suave libre de crepitación antes del cierre definitivo.",
                    "La osteotomía trocantérea en flip (técnica de Ganz) añadida a Kocher-Langenbeck preserva la rama profunda de la circunfleja femoral medial porque mantiene intacto el obturador externo, y permite luxar quirúrgicamente la cadera para desimpactar fragmentos marginales del techo superior.",
                    "En pacientes ancianos con impactación severa de la cúpula ('signo de la gaviota'), conminución de la lámina cuadrilátera y lesión condral de la cabeza femoral, planificar una fijación estable de columnas + artroplastia total de cadera en el mismo tiempo ('fix and replace') evita una segunda cirugía mayor.",
                    "La preparación preoperatoria con placas de reconstrucción precontorneadas sobre modelos 3D o plantillas contralaterales reduce significativamente el tiempo de sangrado intrapélvico y mejora la congruencia del reborde pélvico en fracturas complejas de ambas columnas.",
                ],
            },
            "guion": {
                "entrada": "En cirugía de acetábulo la calidad de la reducción articular se decide antes de hacer la primera incisión: al elegir el abordaje correcto y proteger las estructuras nobles. Hoy recorreremos paso a paso Kocher-Langenbeck, el ilioinguinal clásico y el abordaje intrapélvico de Stoppa modificado.",
                "puentes": [
                    "Empecemos definiendo cómo seleccionar el abordaje según el patrón de Letournel y cuándo la osteotomía digástrica amplía nuestra vista.",
                    "Entremos al abordaje posterior de Kocher-Langenbeck: la postura que protege al nervio ciático y el músculo que jamás debes cortar.",
                    "Ahora veamos las tres ventanas clásicas del abordaje ilioinguinal y qué vasos o nervios vigilar en cada una.",
                    "Analicemos por qué Stoppa modificado combinado con la ventana lateral se volvió el favorito para controlar la lámina cuadrilátera.",
                    "Pasemos a las maniobras de reducción de periférico a central y a los controles para garantizar cero tornillos intraarticulares.",
                    "Cerremos con la escala de Matta y el peso real de lograr una reducción anatómica de menos de un milímetro.",
                ],
                "cierre": "Para entrar seguro a un acetábulo recuerda cuatro reglas de oro: en Kocher-Langenbeck cadera extendida, rodilla a noventa grados y cuadrado femoral intacto; en Stoppa busca y liga la corona mortis; en ambas columnas reduce de periférico a central; y verifica siempre en varias vistas que ningún tornillo toque la articulación.",
            },
            "guias": [
                {"nombre": "AO Surgery Reference · Acetabulum Surgical Approaches", "anio": 2024, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/acetabulum"},
                {"nombre": "Matta JM · Fractures of the Acetabulum: Accuracy of Reduction and Clinical Results (PubMed)", "anio": 1996, "url": "https://pubmed.ncbi.nlm.nih.gov/8934477/"},
                {"nombre": "Ganz R · Surgical Dislocation of the Adult Hip (PubMed)", "anio": 2001, "url": "https://pubmed.ncbi.nlm.nih.gov/11763515/"},
            ],
            "tarjetas": [
                card(1, "¿Qué posición de cadera y rodilla relaja el nervio ciático durante el abordaje de Kocher-Langenbeck?", "Cadera en extensión y rodilla flexionada a 90 grados."),
                card(2, "¿Qué músculo rotador externo corto debe preservarse intacto en Kocher-Langenbeck para proteger la irrigación de la cabeza femoral?", "El cuadrado femoral (protege la rama profunda de la arteria circunfleja femoral medial)."),
                card(3, "¿Qué estructura arterial corre riesgo grave en el vértice superior de la escotadura ciática mayor al colocar retractores?", "La arteria y paquete neurovascular glúteo superior (puede retraerse a la pelvis causando hemorragia severa)."),
                card(4, "¿Qué dos estructuras separan las tres ventanas del abordaje ilioinguinal?", "El músculo iliopsoas (con el nervio femoral) y el paquete de los vasos ilíacos externos."),
                card(5, "¿Qué expone la ventana media del abordaje ilioinguinal?", "El espacio entre el iliopsoas/nervio femoral y los vasos ilíacos externos: eminencia iliopectínea, borde pélvico y parte de la lámina cuadrilátera."),
                card(6, "¿Qué estructura sensitiva cruza justo medial a la EIAS y se lesiona con frecuencia en el abordaje ilioinguinal?", "El nervio femorocutáneo lateral (LFCN), causando meralgia parestésica en la cara anterolateral del muslo."),
                card(7, "¿Qué gran ventaja ofrece el abordaje de Stoppa modificado + ventana lateral sobre el ilioinguinal clásico?", "Expone de frente la lámina cuadrilátera y evita la disección de la ventana media alrededor de los vasos ilíacos externos."),
                card(8, "¿Qué significa la secuencia de reducción 'de periférico a central' en fracturas de ambas columnas?", "Reducir primero el ala ilíaca proximal contra el segmento ilíaco unido al sacro para reconstruir la referencia antes de reducir las columnas y la articulación."),
                card(9, "¿Para qué sirven las placas en resorte ('spring plates') en fracturas de pared posterior?", "Para sostener fragmentos marginales pequeños o conminutos cerca del borde articular sin perforarlos con un tornillo directo, cubiertas por la placa de reconstrucción."),
                card(10, "¿Cuál es la 'zona de peligro' al colocar tornillos en una placa posterior de reconstrucción acetabular?", "Los orificios centrales directamente sobre el domo/pared media del acetábulo: los tornillos perpendiculares ahí penetran fácilmente la articulación."),
                card(11, "¿Cómo define Matta una reducción anatómica, imperfecta y pobre del acetábulo?", "Anatómica: 0–1 mm; Imperfecta: 2–3 mm; Pobre: >3 mm de desplazamiento residual."),
                card(12, "¿Por qué el abordaje iliofemoral extendido se utiliza muy poco actualmente?", "Por su elevada morbilidad: alta incidencia de osificación heterotópica severa, necrosis del colgajo abductor y debilidad prolongada del glúteo medio."),
            ],
            "preguntas": [
                preg(1, "Durante la exposición de Kocher-Langenbeck, ¿cuál es el propósito de desinsertar el piriforme y el obturador interno a 1.5 cm del fémur y abatirlos hacia medial?", [
                    ("Proteger la rama profunda de la circunfleja femoral medial y usar los tendones como colchón protector entre los retractores y el nervio ciático", True, "Alejarse 1.5 cm de la fosa trocantérica protege los vasos retinaculares y los tendones abatidos blindan al nervio ciático."),
                    ("Exponer la arteria femoral común en el triángulo de Scarpa", False, "La arteria femoral común es anterior, fuera del alcance posterior."),
                    ("Aumentar la rotación externa de la cadera en el posoperatorio", False, "Al final del procedimiento los rotadores cortos se reinsertan."),
                    ("Descomprimir la raíz nerviosa L4", False, "L4 no pasa por los rotadores cortos de la cadera."),
                ]),
                preg(2, "¿Qué vaso queda protegido al respetar intacto el músculo cuadrado femoral durante un abordaje posterior de acetábulo?", [
                    ("La rama profunda de la arteria circunfleja femoral medial", True, "Esta rama asciende entre el cuadrado femoral y el obturador externo y es el principal aporte sanguíneo de la cabeza femoral."),
                    ("La arteria obturatriz intrapélvica", False, "La arteria obturatriz transcurre dentro de la pelvis menor hacia el foramen obturador."),
                    ("La arteria pudenda externa superficial", False, "Es una rama subcutánea anterior de la arteria femoral."),
                    ("La arteria ilíaca común", False, "Se ubica en el retroperitoneo superior junto al promontorio sacro."),
                ]),
                preg(3, "En el abordaje ilioinguinal, el acceso a la fosa ilíaca interna y la articulación sacroilíaca se realiza a través de:", [
                    ("La ventana lateral (lateral al músculo iliopsoas)", True, "La ventana lateral eleva el músculo ilíaco de la fosa interna exponiendo la cresta, el ala y la articulación sacroilíaca anterior."),
                    ("La ventana medial (medial a los vasos ilíacos externos)", False, "La ventana medial expone la rama superior del pubis, la sínfisis y el espacio de Retzius."),
                    ("La escotadura ciática menor", False, "La escotadura ciática menor es posterior, no parte del ilioinguinal."),
                    ("El canal de Hunter", False, "El canal de Hunter está en el muslo distal."),
                ]),
                preg(4, "¿Qué estructura nerviosa está más expuesta a lesión cuando se tracciona medialmente el músculo iliopsoas en el abordaje ilioinguinal?", [
                    ("El nervio femoral (junto con el iliopsoas en la laguna muscular)", True, "El nervio femoral desciende en el surco del iliopsoas y la tracción excesiva provoca parálisis transitoria o permanente del cuádriceps."),
                    ("El nervio ciático", False, "El ciático sale por la escotadura ciática mayor en plano posterior."),
                    ("El nervio tibial posterior", False, "Se ubica en la fosa poplítea y pierna posterior."),
                    ("El nervio glúteo superior", False, "Sale por la escotadura ciática mayor por encima del piriforme."),
                ]),
                preg(5, "Un cirujano planea operar una fractura de columna anterior + hemitransversa posterior con protrusión marcada de la lámina cuadrilátera en un paciente de 58 años. ¿Cuál es el abordaje más eficiente hoy en día?", [
                    ("Abordaje de Stoppa modificado (intrapélvico anterior) asociado a ventana lateral", True, "Permite visión directa de la lámina cuadrilátera para colocar placas infrapectíneas de sostén y pasar tornillos anterógrados de columna posterior desde la ventana lateral."),
                    ("Kocher-Langenbeck aislado", False, "No ofrece acceso directo a la columna anterior ni permite sostener eficazmente una lámina cuadrilátera conminuta."),
                    ("Abordaje lateral directo de Hardinge", False, "Es un abordaje para artroplastia de cadera, inadecuado para reconstruir columnas acetabulares."),
                    ("Abordaje de Smith-Petersen sin extensión intrapélvica", False, "No alcanza la lámina cuadrilátera ni la columna posterior."),
                ]),
                preg(6, "Tras fijar una fractura de pared posterior con una placa de reconstrucción de 3.5 mm, ¿cuál es el método más confiable para descartar un tornillo intraarticular antes de cerrar?", [
                    ("Fluoroscopía en múltiples proyecciones tangenciales (AP, obturatriz e ilíaca) confirmando cada tornillo fuera de la esfera articular + movilidad suave sin crepitación", True, "Ninguna vista aislada basta; solo las proyecciones tangenciales múltiples y la comprobación dinámica aseguran posición extraarticular."),
                    ("Confiar únicamente en que la broca midió menos de 30 mm", False, "En la zona media de la pared posterior incluso un tornillo de 20–24 mm perpendicular puede perforar el cartílago."),
                    ("Tomar una sola radiografía AP portátil al día siguiente", False, "Descubrir un tornillo intraarticular al día siguiente obliga a reintervenir cuando pudo corregirse en minutos en quirófano."),
                    ("Usar exclusivamente tornillos unicorticales en toda la placa", False, "La fijación unicortical en los extremos isquiático e ilíaco compromete la estabilidad mecánica."),
                ]),
                preg(7, "Según la clasificación radiográfica posoperatoria de Matta, ¿qué desplazamiento residual máximo define una reducción anatómica?", [
                    ("0 a 1 mm", True, "Matta define 0–1 mm como anatómica, 2–3 mm como imperfecta y >3 mm como pobre."),
                    ("Hasta 4 mm", False, ">3 mm se clasifica ya como reducción pobre con alto índice de artrosis."),
                    ("Hasta 5 mm si no hay subluxación", False, "5 mm de escalón articular produce contacto puntual severo y degeneración rápida."),
                    ("Hasta 2.5 cm", False, "2.5 cm corresponde al umbral de diástasis sinfisaria del anillo pélvico, no a la superficie articular del acetábulo."),
                ]),
                preg(8, "¿Qué ventaja distintiva aporta la osteotomía trocantérica digástrica de Ganz en fracturas acetabulares complejas con compromiso del domo o fractura de cabeza femoral (Pipkin)?", [
                    ("Permite luxación quirúrgica controlada y visión 360° del acetábulo y la cabeza femoral preservando la arteria circunfleja femoral medial", True, "Al conservar el obturador externo y la continuidad glúteo medio-vasto lateral, protege los vasos retinaculares y brinda exposición incomparable del techo."),
                    ("Evita por completo la necesidad de fijar el trocánter mayor al final", False, "La pastilla trocantérica debe fijarse firmemente con 2–3 tornillos corticales de 3.5 o 4.5 mm."),
                    ("Elimina todo riesgo de seudoartrosis trocantérica", False, "Aunque baja (~1–3 %), la seudoartrosis trocantérica es una complicación conocida a vigilar."),
                    ("Sustituye al abordaje de Stoppa para fracturas de la rama púbica anterior", False, "No sustituye el acceso intrapélvico a la rama pubiana medial."),
                ]),
            ],
            "caso": {
                "titulo": "Peligro en Kocher-Langenbeck",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Inicias un Kocher-Langenbeck en posición prona para fijar una fractura de columna posterior + pared posterior. Al acomodar al paciente en la mesa radiolúcida, ¿cómo posicionas la extremidad inferior operada?",
                        "opciones": [
                            {"t": "Cadera en extensión neutra y rodilla flexionada a 90° descansando sobre un soporte acolchado", "ok": True, "ir": "n2", "fb": "Correcto: relaja al máximo el nervio ciático durante toda la exposición y colocación de retractores."},
                            {"t": "Cadera flexionada a 45° con rodilla completamente extendida", "ok": False, "ir": "n1", "fb": "Error: tensa el nervio ciático y eleva drásticamente el riesgo de lesión peronea posoperatoria."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras reducir la pared posterior y moldear la placa de reconstrucción de 3.5 mm, colocas un tornillo en el orificio central sobre la pared media. Al mover la cadera sientes un leve roce y en la oblicua obturatriz la punta parece rozar la línea subcondral. ¿Qué haces?",
                        "opciones": [
                            {"t": "Retirar ese tornillo central de inmediato, confirmar en vistas tangenciales y dejar ese orificio libre (o usar un tornillo corto tangencial seguro)", "ok": True, "ir": "fin_ok", "fb": "Excelente: nunca se acepta la menor duda sobre un tornillo en la zona de peligro retroacetabular."},
                            {"t": "Dejar el tornillo porque el paciente tiene buena densidad ósea y ya está bien fijo", "ok": False, "ir": "fin_mal", "fb": "Un tornillo intraarticular erosiona la cabeza femoral en semanas causando dolor intratable y necesidad de prótesis."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Al retirar el tornillo central y verificar las vistas tangenciales, la cadera gira libre sin crepitación. La TC posoperatoria confirma reducción anatómica de 0.8 mm y nervio ciático íntegro."},
                    "fin_mal": {"fin": True, "texto": "Un fallo técnico en la protección vascular o articular anuló el beneficio de la cirugía. La disciplina paso a paso evita complicaciones irreversibles."},
                },
            },
        },
        # =====================================================================
        # TEMA 5: Complicaciones en trauma pélvico-acetabular
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-pel-complicaciones",
            "titulo": "Complicaciones en trauma pélvico-acetabular",
            "anio": "R3",
            "bloque": 1,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Lesiones urológicas, tromboembolismo, nervio ciático, OH, artrosis y ATC aguda",
            "minutos": 18,
            "preguntaInicial": "Un varón de 72 años con fractura desplazada de columna anterior y hemitransversa posterior presenta impactación severa del techo (gull sign) y daño condral de la cabeza femoral: ¿por qué muchos centros eligen reconstrucción combinada con artroplastia total aguda ('fix and replace') en lugar de osteosíntesis aislada?",
            "repasoClase": [1, 3, 5, 6, 8],
            "resumen": {
                "intro": "El manejo exitoso del trauma pélvico y acetabular no termina al cerrar la herida: las complicaciones urológicas, tromboembólicas, neurológicas, infecciosas y degenerativas representan una enorme carga de morbilidad y mortalidad. El R3 debe reconocer y prevenir cada una con protocolos basados en evidencia, y dominar los criterios contemporáneos para indicar una artroplastia total de cadera aguda ('fix and replace') en el adulto mayor con acetábulo irreconstruible.",
                "secciones": [
                    {
                        "titulo": "Lesiones urológicas, gastrointestinales y disfunción sexual",
                        "rotulos": [
                            "Sospecha de ruptura uretral: signos cardinales y uretrografía retrógrada obligatoria",
                            "Ruptura vesical extraperitoneal frente a intraperitoneal: manejo opuesto",
                            "Secuelas tardías: estenosis uretral, disfunción eréctil y dispareunia",
                        ],
                        "puntos": [
                            "Las lesiones urológicas acompañan al 10–20 % de las fracturas inestables del anillo pélvico, especialmente ante fracturas bilaterales de ramas pubianas ('straddle fracture') o diástasis sinfisaria marcada (APC II/III). En el varón, la uretra posterior (membranosa) está anclada al diafragma urogenital y se desgarra por cizallamiento; sospecha lesión uretral ante SANGRE EN EL MEATO URETRAL, hematoma perineal en 'mariposa' o escrotal, incapacidad para orinar o próstata desplazada/no palpable al tacto. Ante cualquiera de estos signos está ESTRICTAMENTE PROHIBIDO intentar pasar una sonda Foley a ciegas (puede convertir un desgarro parcial en sección completa); solicita URETROGRAFÍA RETRÓGRADA inmediata y, si hay extravasación, urología realiza cistostomía suprapúbica o realineamiento endoscópico.",
                            "La ruptura vesical (5–10 %) se evalúa mediante cistografía por TC o retrógrada (llenado >=300–350 mL). Su tratamiento depende por completo de su localización: la ruptura EXTRAPERITONEAL (80 % de los casos, 'signo de la llama' en el espacio de Retzius) suele resolverse de forma conservadora con drenaje por sonda Foley durante 14 días, SALVO que exista un fragmento óseo clavado en la pared vesical, lesión del cuello vesical o que el cirujano vaya a exponer la sínfisis para colocar una placa anterior (donde reparar la vejiga previene fístula urinaria e infección del implante). En cambio, toda ruptura INTRAPERITONEAL requiere reparación quirúrgica abierta o laparoscópica inmediata por riesgo de peritonitis química y sepsis.",
                            "Las secuelas urogenitales a largo plazo son frecuentes y a menudo subestimadas: hasta 30–50 % de los varones con disrupción sinfisaria severa o ruptura uretral desarrollan disfunción eréctil (por lesión de nervios cavernosos y arterias pudendas internas) y muchas mujeres presentan dispareunia o alteraciones del parto vaginal tras malunión del canal pélvico.",
                        ],
                        "figura": fig_svg("r3-pel-complicaciones-mapa", "Mapa integral de complicaciones en trauma pélvico-acetabular: urología, TVP/TEP, ciático, OH y criterios de ATC aguda."),
                    },
                    {
                        "titulo": "Tromboembolismo venoso (TVP/TEP) e infección del sitio quirúrgico",
                        "rotulos": [
                            "Epidemiología del TVP pélvico y profilaxis combinada mecánica + farmacológica",
                            "Controversia del filtro de vena cava inferior profiláctico",
                            "Prevención y manejo de infección profunda (especialmente ante Morel-Lavallée y cistostomía)",
                        ],
                        "puntos": [
                            "El trauma pélvico y acetabular conlleva uno de los riesgos más altos de TROMBOEMBOLISMO VENOSO de toda la medicina: sin profilaxis, la TVP proximal y pélvica alcanza 35–60 % y la embolia pulmonar fatal explica hasta 2–10 % de las muertes tardías. Inicia compresión neumática intermitente mecánica desde el minuto uno del ingreso y agrega profilaxis farmacológica (enoxaparina 30 mg SC cada 12 h o 40 mg/día ajustada a peso y función renal) en cuanto el sangrado activo esté controlado (habitualmente dentro de las primeras 24 horas), manteniéndola por 4 a 6 semanas posoperatorias.",
                            "Las guías modernas (EAST / CHEST) desaconsejan la colocación rutinaria de FILTROS DE VENA CAVA INFERIOR profilácticos en pacientes que pueden recibir anticoagulación; el filtro recuperable se reserva estrictamente para pacientes con TVP proximal o TEP confirmados que tienen contraindicación absoluta para anticoagularse (hemorragia intracraneal activa o sangrado pélvico no controlado), retirándolo en cuanto se restablezca la anticoagulación segura.",
                            "La infección profunda del sitio quirúrgico ocurre en 4–8 % de los abordajes acetabulares y se dispara en presencia de obesidad mórbida, cirugía prolongada, empaquetamiento previo, lesión de Morel-Lavallée no drenada o cercanía de una sonda de cistostomía suprapúbica al abordaje de Pfannenstiel/Stoppa (coordina con urología colocar la cistostomía lo más cefálica posible o tunelizada fuera del campo ortopédico). Ante infección aguda con implantes estables se aplica desbridamiento radical, 5 cultivos profundos y antibióticos dirigidos conservando la fijación hasta consolidar.",
                        ],
                        "figura": fig_svg("r3-pel-complicaciones-mapa", "Protocolo de profilaxis antitrombótica y control de riesgos infecciosos en cirugía pélvico-acetabular."),
                    },
                    {
                        "titulo": "Lesión neurológica (ciático y plexo lumbosacro) y osificación heterotópica",
                        "rotulos": [
                            "Vulnerabilidad selectiva de la división peronea común del nervio ciático",
                            "Clasificación de Brooker (I–IV) de osificación heterotópica",
                            "Profilaxis de OH: indometacina frente a radioterapia de dosis única",
                        ],
                        "puntos": [
                            "La lesión del nervio ciático o del plexo lumbosacro (tronco L4–L5 sobre el ala sacra) ocurre en 10–20 % de las fracturas pélvico-acetabulares —ya sea por el trauma inicial (luxación posterior) o de forma iatrogénica (2–6 % en Kocher-Langenbeck). La DIVISIÓN PERONEA COMÚN es mucho más vulnerable que la tibial por su posición más lateral y superficial, su menor tejido conectivo protector y su fijación proximal y distal en el cuello del peroné, manifestándose como pie caído. Si la parálisis es traumática inicial y la cadera está reducida sin compresión mecánica en la TC, el manejo es expectante con férula antiequino (AFO) y rehabilitación (50–70 % muestran recuperación parcial o completa en 12–18 meses); si aparece de novo tras cirugía, exige TC urgente para descartar tornillo o atrapamiento en el foco.",
                            "La OSIFICACIÓN HETEROTÓPICA (OH, formación de hueso laminar maduro en el plano de los abductores) es particularmente frecuente en abordajes posteriores extensos (Kocher-Langenbeck con trauma muscular, osteotomía trocantérica, TCE asociado, ventilación mecánica prolongada o varones jóvenes). Se clasifica en la radiografía AP mediante la escala de BROOKER: Grado I (islotes óseos en partes blandas), Grado II (espolones con espacio >1 cm entre pelvis y fémur), Grado III (espacio <1 cm) y Grado IV (anquilosis ósea completa).",
                            "No se recomienda profilaxis rutinaria para todos los pacientes, pero sí en los de alto riesgo en abordajes posteriores: las dos opciones con eficacia demostrada son INDOMETACINA (25 mg VO cada 8 h durante 4–6 semanas, con gastroprotección; cuidado: puede incrementar ligeramente el riesgo de seudoartrosis de huesos largos concomitantes) o RADIOTERAPIA DE DOSIS ÚNICA (700 cGy dentro de las 72 horas posoperatorias, ideal si hay contraindicación a AINEs o fracturas diafisarias asociadas).",
                        ],
                        "figura": fig_png("r3-pel-nb3-kocher", "Prevención intraoperatoria de la lesión ciática y del daño muscular abductor que desencadena osificación heterotópica."),
                        "ejercicio": {
                            "pregunta": "Un varón de 30 años con TCE moderado y fractura asociada de fémur diafisario (enclavado) + pared posterior de acetábulo (Kocher-Langenbeck) tiene alto riesgo de osificación heterotópica. ¿Qué profilaxis de OH prefieres sobre la indometacina y por qué?",
                            "respuesta": "Radioterapia de dosis única (700 cGy en <72 horas posoperatorias sobre la cadera), ya que ofrece eficacia equivalente a la indometacina sin aumentar el riesgo de seudoartrosis en su fractura diafisaria de fémur concomitante ni sangrado gástrico.",
                        },
                    },
                    {
                        "titulo": "Artrosis postraumática, necrosis avascular y mala unión pélvica",
                        "rotulos": [
                            "Artrosis postraumática (~20–30 %) y necrosis avascular de cabeza femoral (~5–10 %)",
                            "Cuándo aparece la mala unión o seudoartrosis del anillo pélvico",
                            "Retos técnicos de la artroplastia total tardía tras fractura acetabular",
                        ],
                        "puntos": [
                            "La ARTROSIS POSTRAUMÁTICA es la complicación tardía más frecuente de las fracturas acetabulares (20–30 % global, subiendo a >50 % cuando la reducción fue >2–3 mm o existió impactación condral severa). La NECROSIS AVASCULAR (NAV) de la cabeza femoral ocurre en ~5–10 % (hasta 20–30 % si la luxación posterior permaneció sin reducir más de 6 a 12 horas) y suele manifestarse clínicamente dentro de los primeros 18 a 24 meses.",
                            "En el anillo pélvico, una reducción posterior inadecuada (>1 cm de migración vertical o rotación severa) genera MALA UNIÓN PÉLVICA con dolor sacroilíaco crónico, discrepancia de longitud de piernas, asimetría al sentarse (prominencia isquiática) y alteración de la marcha; su corrección reconstructiva tardía mediante osteotomías en 3 tiempos es de altísima complejidad y morbilidad, subrayando por qué es tan vital reducir bien en la fase aguda.",
                            "Cuando un paciente desarrolla artrosis postraumática tardía y requiere artroplastia total de cadera (ATC) secundaria, los resultados son buenos pero técnicamente más exigentes que una ATC primaria: existe tejido cicatricial denso cerca del ciático, implantes previos (que solo se retiran si estorban al fresado acetabular), defectos óseos cavitarios o segmentarios que requieren injerto o aumentos de metal trabecular, y mayor riesgo de infección (por lo que SIEMPRE se descarta infección oculta con PCR/VSG y aspiración previa).",
                        ],
                        "figura": fig_png("r3-pel-nb3-columnas", "Zonas de colapso articular, defectos de pared y desafíos reconstructivos de la artrosis postraumática."),
                    },
                    {
                        "titulo": "Criterios contemporáneos de artroplastia total aguda ('Fix and Replace')",
                        "rotulos": [
                            "Perfil del candidato geriátrico para ATC aguda en fractura de acetábulo",
                            "Principio técnico 'Fix and Replace': estabilizar columnas primero, implantar copa después",
                            "Ventajas funcionales: carga temprana y prevención de complicaciones de encamamiento",
                        ],
                        "puntos": [
                            "En el adulto mayor (>65–70 años) con hueso osteoporótico, una fractura acetabular desplazada tratada con osteosíntesis aislada presenta tasas de conversión a prótesis de 25–40 % en los primeros 2 años y somete a un paciente frágil a dos cirugías mayores más meses de descarga. Por ello ha ganado gran aceptación la estrategia de ARTROPLASTIA TOTAL DE CADERA AGUDA COMBINADA CON FIJACIÓN ('FIX AND REPLACE').",
                            "Las indicaciones principales para 'fix and replace' en agudo son: edad avanzada (>65 años) con impactación severa del techo superomedial (gull sign), conminución severa de pared posterior o lámina cuadrilátera irreconstruible, lesión condral extensa o fractura simultánea de la cabeza/cuello femoral, artrosis avanzada preexistente en esa cadera y necesidad imperiosa de carga temprana para evitar morbilidad por encamamiento.",
                            "La regla técnica absoluta del 'fix and replace' es que NUNCA se coloca una copa acetabular sobre columnas flotantes sin estabilidad: primero se fijan las columnas (placa posterior en columna posterior y/o tornillos de columna anterior/placa infrapectínea) para restaurar un marco óseo estable; luego se utiliza la propia cabeza femoral resecada como autoinjerto de impactación para rellenar el defecto medial/lámina cuadrilátera, y se implanta una copa acetabular multiorificio de metal altamente poroso (fijada con múltiples tornillos al ilion e isquion) o una caja/anillo antiprotrusión cementado, con cabeza grande o doble movilidad para minimizar el riesgo de luxación.",
                        ],
                        "figura": fig_svg("r3-pel-complicaciones-mapa", "Algoritmo de decisión y pasos técnicos del protocolo 'Fix and Replace' en acetábulo geriátrico."),
                    },
                    {
                        "titulo": "Seguimiento multidisciplinario y retorno funcional del paciente",
                        "rotulos": [
                            "Calendario radiográfico y evaluación funcional estandarizada (Merle d'Aubigné / Majeed)",
                            "Manejo de la discapacidad residual y apoyo urológico/psicológico",
                            "Cuándo sospechar infección latente o falla mecánica en consulta externa",
                        ],
                        "puntos": [
                            "El seguimiento clínico y radiográfico (AP y Judet) se realiza a las 2 semanas (herida), 6 semanas, 12 semanas (progresión a carga total si hay consolidación), 6 meses, 1 año y anualmente hasta los 2 años para vigilar NAV y artrosis temprana. Escalas como Majeed (pelvis) y Merle d'Aubigné-Postel (acetábulo) cuantifican dolor, marcha y retorno laboral.",
                            "La recuperación completa tras trauma pélvico-acetabular mayor tarda frecuentemente de 9 a 18 meses; anticipar esto al paciente y coordinar rehabilitación, urología y apoyo emocional mejora significativamente la adherencia y calidad de vida.",
                            "Todo dolor inguinal progresivo con aumento de PCR/VSG o pérdida progresiva de espacio articular obliga a reevaluar tempranamente para descartar infección de bajo grado, tornillo prominente, NAV o artrosis postraumática.",
                        ],
                        "figura": fig_svg("r3-pel-complicaciones-mapa", "Plan de vigilancia a 24 meses para detección precoz de NAV, OH, artrosis y secuelas funcionales."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía de respuesta rápida ante complicaciones pélvico-acetabulares",
                    "columnas": ["Complicación", "Dato diagnóstico clave", "Conducta inmediata / Profilaxis", "Meta clínica"],
                    "filas": [
                        ["Lesión uretral", "Sangre en meato, hematoma perineal, próstata alta", "NO pasar Foley; uretrografía retrógrada + urología", "Evitar sección uretral completa y estenosis"],
                        ["Ruptura vesical", "Cistografía TC (>=300 mL): extra vs intraperitoneal", "Extra: Foley 14 d (reparar si placa anterior); Intra: cirugía", "Prevenir peritonitis y fístula sobre implante"],
                        ["TVP / TEP", "Riesgo 35–60 % sin profilaxis", "Compresión mecánica inmediata + HBPM al estabilizar x 4–6 sem", "Evitar TEP fatal; filtro VCI solo si anticoagulación prohibida"],
                        ["Osificación heterotópica", "Brooker I–IV en Kocher-Langenbeck alto riesgo / TCE", "Indometacina 4–6 sem o RT 700 cGy (<72 h si fémur asociado)", "Preservar arco de movilidad de la cadera"],
                        ["Acetábulo geriátrico irreconstruible", ">65 a + gull sign + daño cabeza/artrosis previa", "'Fix and Replace': fijar columnas + autoinjerto + copa multiorificio", "Carga temprana y evitar doble cirugía mayor"],
                    ],
                },
                "banderas_rojas": [
                    "Insertar una sonda Foley a ciegas ante sangre en el meato uretral o hematoma perineal: puede completar una ruptura uretral parcial.",
                    "Tratar de forma conservadora con sonda una ruptura vesical intraperitoneal: riesgo de peritonitis y sepsis.",
                    "Implantar una copa acetabular aguda ('fix and replace') sin estabilizar previamente las columnas óseas: migración precoz y fracaso catastrófico de la prótesis.",
                    "Omitir la descartación de infección oculta (PCR/VSG/aspiración) antes de una artroplastia tardía en un acetábulo previamente operado.",
                ],
                "perlas": [
                    "Sangre en meato = uretrografía retrógrada ANTES de tocar con una sonda Foley.",
                    "Ruptura vesical extraperitoneal -> sonda 14 días (salvo placa sinfisaria vecina); intraperitoneal -> reparación quirúrgica siempre.",
                    "La división peronea común del nervio ciático es la más vulnerable en el trauma y la cirugía posterior de acetábulo.",
                    "En 'fix and replace' la regla es: primero estabilidad de columnas, luego autoinjerto con la cabeza femoral y copa porosa multiorificio (con doble movilidad si hay alto riesgo de luxación).",
                    "El algoritmo de profilaxis contra osificación heterotópica tras Kocher-Langenbeck (indometacina 25 mg cada 8 h durante 3–6 semanas con gastroprotección o radioterapia de dosis única 700 cGy dentro de las primeras 72 horas) debe reservarse para pacientes de alto riesgo: traumatismo craneoencefálico asociado, abordaje extensil, retraso quirúrgico mayor de 2 semanas o despegamiento extenso del glúteo menor.",
                    "En pacientes con fractura pélvica abierta (zona perineal, vaginal o rectal), la coordinación temprana con cirugía general para colostomía derivativa selectiva en lesiones de zona I–II con contaminación fecal, lavado quirúrgico seriado cada 48 h y cobertura antibiótica de amplio espectro (cefalosporina + metronidazol o piperacilina-tazobactam) es determinante para reducir la mortalidad séptica.",
                    "La evaluación de disfunción sexual y secuelas urológicas (estenosis uretral, disfunción eréctil neurogénica o vascular y dispareunia por deformidad residual de ramas púbicas) forma parte obligatoria del seguimiento a 3, 6 y 12 meses del paciente con lesión grave del anillo pélvico.",
                    "Ante trombosis venosa profunda proximal documentada en un paciente con hemorragia pélvica reciente que contraindica anticoagulación terapéutica plena, un filtro recuperable de vena cava inferior es una medida puente temporal que debe programarse para retiro en cuanto sea segura la anticoagulación.",
                    "En lesiones del plexo lumbosacro o del nervio ciático con predominio de la división peronea común, la rehabilitación temprana con férula antiequino (AFO), movilidad pasiva del tobillo para evitar contractura en equino y electromiografía basal a las 3–4 semanas permiten objetivar recuperación y planificar transferencias tendinosas si no hay reinervación a los 12–18 meses.",
                ],
            },
            "guion": {
                "entrada": "Incluso tras una reducción impecable en quirófano, una lesión uretral mal sondada, una embolia pulmonar o un acetábulo geriátrico colapsado pueden arruinar el resultado. Hoy integraremos el manejo de todas las complicaciones mayores del trauma pélvico-acetabular y los criterios exactos para una artroplastia aguda.",
                "puentes": [
                    "Comencemos por la urología de urgencia: cuándo prohibir la sonda Foley y cómo separar una ruptura vesical extraperitoneal de una intraperitoneal.",
                    "Revisemos la prevención de la complicación médica más letal: el tromboembolismo venoso y las infecciones profundas.",
                    "Pasemos al nervio ciático y a la osificación heterotópica: cómo graduar Brooker y cuándo elegir indometacina frente a radioterapia.",
                    "Analicemos las complicaciones tardías: artrosis postraumática, necrosis avascular y la complejidad de una prótesis secundaria.",
                    "Entremos a la solución moderna para el adulto mayor con signo de la gaviota: los principios técnicos de 'fix and replace'.",
                    "Cerremos con el calendario de seguimiento a dos años para cazar precozmente cualquier secuela.",
                ],
                "cierre": "Cierra este bloque de pelvis y acetábulo con cuatro hábitos inquebrantables: uretrografía antes de Foley ante sangre en meato, HBPM más compresión mecánica precoz, radioterapia de 700 centigrays en alto riesgo de osificación con fracturas largas asociadas, y en el anciano con techo colapsado fija primero las columnas antes de implantar la copa.",
            },
            "guias": [
                {"nombre": "AUA Urotrauma Guideline: Pelvic Fracture Urethral & Bladder Injury", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32314933/"},
                {"nombre": "Acute Total Hip Arthroplasty ('Fix and Replace') in Elderly Acetabular Fractures (PMC)", "anio": 2021, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8170210/"},
                {"nombre": "Heterotopic Ossification Prophylaxis After Acetabular Surgery (PubMed)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23824383/"},
            ],
            "tarjetas": [
                card(1, "¿Qué estudio es obligatorio antes de colocar sonda Foley en un trauma pélvico con sangre en el meato uretral?", "Uretrografía retrógrada (jamás sondear a ciegas por riesgo de completar un desgarro uretral parcial)."),
                card(2, "¿En qué se diferencia el manejo de la ruptura vesical extraperitoneal frente a la intraperitoneal?", "Extraperitoneal: drenaje con sonda Foley 14 días (salvo espícula ósea o placa sinfisaria); intraperitoneal: reparación quirúrgica obligatoria."),
                card(3, "¿Por qué conviene reparar una ruptura vesical extraperitoneal si se va a fijar la sínfisis del pubis con placa?", "Para evitar extravasación urinaria directa sobre el implante, fístula vesicocutánea e infección profunda del material."),
                card(4, "¿Cuál es la indicación estricta actual de un filtro de vena cava inferior en trauma pélvico?", "Solo cuando existe TVP proximal o TEP confirmado con contraindicación absoluta para anticoagulación (no de forma profiláctica rutinaria)."),
                card(5, "¿Qué división del nervio ciático se lesiona con mayor frecuencia y con qué déficit se manifiesta?", "La división peronea común (más lateral y superficial), manifestándose como pie caído (debilidad de dorsiflexión y eversión)."),
                card(6, "¿Qué define el Grado III y el Grado IV de la clasificación de Brooker para osificación heterotópica?", "Grado III: espolones óseos con espacio <1 cm entre pelvis y fémur; Grado IV: anquilosis ósea completa de la cadera."),
                card(7, "¿Cuándo se prefiere radioterapia de dosis única (700 cGy) sobre indometacina para profilaxis de OH?", "En pacientes con fracturas asociadas de huesos largos (la indometacina eleva el riesgo de seudoartrosis) o contraindicación a AINEs."),
                card(8, "¿Qué ventana temporal tiene la radioterapia profiláctica de osificación heterotópica tras la cirugía?", "Dentro de las primeras 72 horas posoperatorias en dosis única de 700 cGy."),
                card(9, "¿Por qué el pronóstico de la necrosis avascular empeora drásticamente si la luxación de cadera tarda >6–12 horas en reducirse?", "Por la isquemia prolongada de los vasos retinaculares de la arteria circunfleja femoral medial."),
                card(10, "¿Qué significa el principio técnico 'Fix and Replace' en acetábulo geriátrico?", "Primero estabilizar las columnas fracturadas (fijación) y en el mismo tiempo implantar una artroplastia total de cadera estable."),
                card(11, "¿Cómo se aprovecha la cabeza femoral resecada durante un 'Fix and Replace'?", "Como autoinjerto óseo estructural o molido de impactación para reconstruir el defecto de la lámina cuadrilátera y el techo."),
                card(12, "¿Qué paso es obligatorio antes de realizar una ATC tardía por artrosis postraumática en un acetábulo previamente operado?", "Descartar infección periprotésica/ósea oculta mediante PCR, VSG y aspiración articular si los marcadores están elevados."),
            ],
            "preguntas": [
                preg(1, "Un paciente con fractura APC III presenta sangre fresca en el meato uretral y hematoma perineal. ¿Cuál es la conducta inmediata correcta respecto al control urinario?", [
                    ("Prohibir el paso de sonda Foley a ciegas y solicitar uretrografía retrógrada urgente", True, "La sangre en meato es signo cardinal de lesión uretral; pasar una sonda a ciegas puede completar una ruptura parcial."),
                    ("Intentar suavemente una sonda Foley de silicón 14 Fr antes de pedir estudios", False, "Incluso un intento suave a ciegas está contraindicado ante sospecha de lesión uretral."),
                    ("Colocar inmediatamente un catéter ureteral bilateral", False, "La lesión típica del trauma pélvico anterior es de uretra membranosa, no de uréteres."),
                    ("Esperar 24 horas a ver si orina espontáneamente", False, "Se requiere diagnóstico inmediato y derivación urinaria segura (cistostomía si hay ruptura)."),
                ]),
                preg(2, "La cistografía por TC en un paciente con fractura pélvica muestra extravasación de medio de contraste delineando las asas intestinales en la cavidad peritoneal. ¿Cuál es el manejo indicado?", [
                    ("Reparación quirúrgica de la vejiga (ruptura intraperitoneal)", True, "Toda ruptura vesical intraperitoneal exige cierre quirúrgico inmediato por riesgo de peritonitis y urosepsis."),
                    ("Manejo conservador con sonda Foley por 14 días y antibióticos", False, "El manejo conservador con sonda aplica únicamente a rupturas extraperitoneales no complicadas."),
                    ("Observación clínica sin sonda vesical", False, "Nunca se deja una ruptura intraperitoneal sin drenaje ni reparación."),
                    ("Embolización arterial selectiva de la arteria vesical superior", False, "La ruptura vesical es una lesión mecánica de pared, no una hemorragia arterial embolizable."),
                ]),
                preg(3, "Un paciente de 34 años con fractura de pared posterior y fractura diafisaria de fémur ipsilateral es operado mediante Kocher-Langenbeck y enclavado femoral. Tiene alto riesgo de osificación heterotópica por TCE leve y contusión abductora. ¿Cuál es la mejor profilaxis de OH?", [
                    ("Radioterapia de dosis única de 700 cGy sobre la cadera en menos de 72 horas", True, "Evita el efecto inhibitorio de la indometacina sobre la consolidación ósea de la fractura diafisaria de fémur."),
                    ("Indometacina 75 mg cada 8 horas por 6 meses", False, "Dosis excesiva y los AINEs prolongados aumentan la tasa de seudoartrosis en fracturas de huesos largos."),
                    ("Bifosfonatos IV por 1 año", False, "Los bifosfonatos solo retrasan la mineralización sin impedir la formación final de OH."),
                    ("Inmovilización con yeso pelvipédico por 8 semanas", False, "La inmovilización prolongada empeora la rigidez y aumenta el riesgo de TVP."),
                ]),
                preg(4, "¿Qué caracteriza al Grado IV de Brooker en la radiografía AP de cadera tras cirugía acetabular?", [
                    ("Puente óseo completo con anquilosis de la cadera", True, "Brooker IV corresponde a fusión ósea completa entre pelvis y fémur; Grado III deja un espacio <1 cm."),
                    ("Pequeños islotes óseos aislados sin repercusión clínica", False, "Eso corresponde al Grado I de Brooker."),
                    ("Espolones óseos separados por más de 1 cm", False, "Eso corresponde al Grado II de Brooker."),
                    ("Osteólisis progresiva alrededor del vástago femoral", False, "Brooker clasifica osificación heterotópica, no osteólisis periprotésica."),
                ]),
                preg(5, "Un varón de 76 años activo sufre fractura de columna anterior + hemitransversa posterior con protrusión severa de la lámina cuadrilátera, signo de la gaviota marcado y daño condral de la cabeza femoral. ¿Cuál es la estrategia quirúrgica con mejor tasa de recuperación funcional y carga precoz?", [
                    ("Reconstrucción combinada 'Fix and Replace': estabilización de columnas + autoinjerto con cabeza femoral + ATC con copa porosa multiorificio", True, "En el anciano con gull sign y daño de cabeza femoral, el 'fix and replace' permite carga temprana y evita una reoperación casi segura."),
                    ("Reducción abierta y osteosíntesis aislada manteniendo descarga total 16 semanas", False, "Tiene tasa muy alta de falla mecánica y complicaciones médicas por inmovilidad prolongada."),
                    ("Resección de Girdlestone como primera elección en un paciente activo", False, "Girdlestone deja acortamiento severo y marcha deficiente; se reserva a infecciones irreconstruibles."),
                    ("Colocar una copa cementada directamente sobre las columnas inestables sin placas ni tornillos", False, "Sin estabilizar primero las columnas, la copa migra medialmente en el posoperatorio inmediato."),
                ]),
                preg(6, "¿Cuál es la conducta recomendada respecto a tromboprofilaxis en un paciente con fractura acetabular operada sin contraindicación hemorrágica?", [
                    ("Compresión neumática mecánica desde el ingreso + HBPM (enoxaparina) al estabilizar hemostasia durante 4–6 semanas", True, "La combinación de profilaxis mecánica inmediata y farmacológica prolongada reduce drásticamente el riesgo de TEP fatal."),
                    ("Colocar filtro de vena cava inferior profiláctico a todos los pacientes con fractura de acetábulo", False, "El filtro profiláctico rutinario no reduce mortalidad y conlleva complicaciones propias del dispositivo."),
                    ("Dar profilaxis solo durante los 3 días de hospitalización", False, "El estado protrombótico persiste varias semanas durante la fase de movilidad reducida."),
                    ("No dar anticoagulación hasta retirar las suturas a las 3 semanas", False, "El pico máximo de TVP ocurre en las primeras dos semanas tras el trauma."),
                ]),
                preg(7, "Un paciente operado hace 3 años de una fractura de pared posterior consulta por dolor inguinal progresivo y artrosis postraumática severa en la radiografía. Antes de programar su artroplastia total de cadera secundaria, ¿qué estudio es indispensable?", [
                    ("Marcadores inflamatorios (PCR/VSG) y aspiración articular si están elevados para descartar infección oculta", True, "Todo acetábulo con cirugía previa conlleva riesgo de infección latente que causaría fracaso inmediato de la prótesis si no se descarta."),
                    ("Retirar obligatoriamente todas las placas y tornillos en una cirugía separada aunque no estorben", False, "Los implantes posteriores asintomáticos que no interfieren con el fresado acetabular pueden dejarse en su sitio."),
                    ("Administrar radioterapia preoperatoria de 3000 cGy", False, "Dosis oncológica inapropiada; la profilaxis de OH si aplica es de 700 cGy."),
                    ("Realizar gammagrafía pulmonar antes de cualquier laboratorio", False, "No es un estudio de rutina sin clínica respiratoria."),
                ]),
                preg(8, "Tras una luxación posterior traumática de cadera reducida a las 4 horas, el paciente presenta debilidad de dorsiflexión del tobillo (pie caído) con TC post-reducción sin fragmentos ni compresión mecánica. ¿Cuál es el manejo correcto?", [
                    ("Manejo expectante con férula antiequino (AFO), rehabilitación y seguimiento clínico/EMG; 50–70 % recuperan función", True, "La neuropraxia traumática de la división peronea sin compresión en TC se maneja conservadoramente protegiendo contra el equino."),
                    ("Exploración y resección inmediata del nervio ciático con injerto sural el día 1", False, "La mayoría son lesiones en continuidad (neuropraxia/axonotmesis) que recuperan espontáneamente."),
                    ("Artrodesis inmediata de tobillo", False, "Completamente desproporcionado en fase aguda."),
                    ("Tracción esquelética continua por 8 semanas", False, "No acelera la recuperación nerviosa y agrava las complicaciones."),
                ]),
            ],
            "caso": {
                "titulo": "Dos emergencias ocultas en la misma pelvis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 45 años con fractura APC II llega estable tras colocación de cinturón pélvico. Enfermería reporta una gota de sangre en el meato uretral y pregunta si puede instalar la sonda Foley para medir diuresis. ¿Qué respondes?",
                        "opciones": [
                            {"t": "Detener la instalación de la Foley y solicitar uretrografía retrógrada urgente con valoración por urología", "ok": True, "ir": "n2", "fb": "Correcto: evitas convertir un desgarro uretral parcial en una ruptura completa."},
                            {"t": "Autorizar la sonda Foley con abundante lubricante porque el paciente está estable", "ok": False, "ir": "n1", "fb": "Error crítico: la estabilidad hemodinámica no descarta lesión uretral y el sondaje a ciegas está contraindicado."},
                        ],
                    },
                    "n2": {
                        "texto": "La uretrografía descarta lesión uretral pero la cistografía por TC demuestra una ruptura vesical extraperitoneal justo detrás de la sínfisis del pubis desplazada 4 cm, que planeas fijar con placa anterior en 48 horas. ¿Qué coordinas con urología?",
                        "opciones": [
                            {"t": "Reparación quirúrgica de la vejiga en el mismo tiempo de la placa sinfisaria (y si se requiriera cistostomía, situarla alta lejos del campo)", "ok": True, "ir": "fin_ok", "fb": "Excelente: aunque la ruptura extraperitoneal suele tratarse con sonda, reparar el desgarro al exponer la sínfisis protege la placa de fístula e infección profunda."},
                            {"t": "Dejar la ruptura abierta sobre la placa sinfisaria sin comentarlo con urología", "ok": False, "ir": "fin_mal", "fb": "La orina extravasada bañando una placa metálica reciente condiciona infección profunda grave."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Urología cierra la cara anterior vesical en el mismo abordaje de Pfannenstiel y tú fijas la sínfisis sin contaminación. Evolución sin infección ni secuelas urinarias."},
                    "fin_mal": {"fin": True, "texto": "La falta de coordinación urológica y ortopédica generó morbilidad evitable. El manejo en equipo protege tanto el tracto urinario como los implantes."},
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_r3_block(1, build_lessons())
