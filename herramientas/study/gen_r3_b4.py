"""Generador de TyO R3 Bloque 4: Oncología Ortopédica (Tumores Óseos y de Partes Blandas).
Produce apps/study/galeria/tyo-r3-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r3_helpers import card, fig_png, fig_svg, preg, save_r3_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r3-onc-evaluacion-biopsia",
        "Evaluación de tumores musculoesqueléticos: Enneking y reglas estrictas de biopsia",
        "Edad + localización + zona de transición · Estadificar ANTES de biopsiar · Biopsia por el cirujano definitivo",
        [
            ("Tríada Diagnóstica", "Edad del paciente + hueso/segmento (epífisis, metáfisis, diáfisis) + matriz y reacción perióstica", "Zona de transición estrecha (borde esclerótico) = crecimiento lento/benigno; zona ancha permeativa + triángulo de Codman = agresivo."),
            ("Estadio Enneking", "Benignos: 1 latente · 2 activo · 3 agresivo (TCG) | Malignos: I bajo grado · II alto grado · III metástasis", "Sufijo A = intracompartimental; B = extracompartimental (el 90 % de los sarcomas óseos de alto grado debutan como IIB)."),
            ("Reglas de Biopsia", "1) SIEMPRE después de RM local completa · 2) Trayecto longitudinal en la línea de la incisión definitiva", "3) No violar compartimentos ni haces neurovasculares · 4) Hemostasia estricta y drenaje (si se usa) en línea con la herida."),
            ("Márgenes Quirúrgicos", "Intralesional (dentro del tumor) · Marginal (por la pseudocápsula/zona reactiva) · Amplio (tejido sano) · Radical", "La pseudocápsula de un sarcoma contiene células tumorales microscópicas: una resección marginal deja recurrencia local inaceptable."),
        ],
        nota="Una biopsia mal ubicada por un cirujano no oncólogo multiplica hasta 3–5 veces el riesgo de amputación innecesaria (estudios de Mankin).",
    )
    write_clinical_svg(
        "r3-onc-benignos-mapa",
        "Tumores óseos benignos y pseudotumorales: matriz, localización y conducta",
        "Osteocondroma · Encondroma · Quiste simple/aneurismático · Osteoma osteoide · Tumor de células gigantes",
        [
            ("Cartilaginosos", "Osteocondroma (#1, continuidad cortical y medular; cap >1.5-2 cm en adulto = riesgo condrosarcoma)", "Encondroma (manos/pies o fémur; matriz en palomitas/arcos y anillos; dolor nocturno o festoneado >2/3 = sospechar condrosarcoma)."),
            ("Quistes Óseos", "Quiste simple (UBC, húmero/fémur proximal niño, signo del fragmento caído, suele resolver al madurar)", "Quiste óseo aneurismático (ABC, niveles líquido-líquido en RM, expansivo excéntrico): biopsiar siempre para descartar osteosarcoma telangiectásico."),
            ("Osteoma Osteoide", "Dolor nocturno intenso que cede dramáticamente con AINE · Nido radiolúcido <1.5-2 cm + esclerosis reactiva", "Estudio confirmatorio: TC de cortes finos. Tratamiento estándar actual: ablación percutánea por radiofrecuencia (RFA) guiada por TC."),
            ("TCG (Enneking 3)", "Adulto joven 20-40 a (fisis cerrada) · Lesión lítica EPIFISARIA excéntrica (rodilla/radio distal) que llega al cartílago", "Curetaje extendido con fresado de alta velocidad + adyuvante local (fenol/argón/crio) + cemento PMMA; denosumab en irresecables."),
        ],
        nota="Las lesiones 'no tocar' (fibroma no osificante, encondroma asintomático de falange, isla ósea) no requieren biopsia ni cirugía.",
    )
    write_clinical_svg(
        "r3-onc-malignos-primarios",
        "Tumores óseos malignos primarios: osteosarcoma, Ewing y condrosarcoma",
        "Quimioterapia neoadyuvante (OS/Ewing) · Condrosarcoma es quimio/radiorresistente · Salvamento",
        [
            ("Osteosarcoma", "#1 en niños/adolescentes (metáfisis fémur distal/tibia proximal) · Matriz osteoide + rayos de sol + Codman", "Esquema MAP (metotrexato, doxorrubicina, cisplatino) neoadyuvante -> resección amplia -> evaluar necrosis (>90 % = buen pronóstico) -> adyuvante."),
            ("Sarcoma de Ewing", "Niños/jóvenes 5-20 a · Diáfisis de huesos largos o pelvis · Capas de cebolla · Translocación t(11;22) EWSR1-FLI1", "Células pequeñas redondas azules (CD99+). Diagnóstico diferencial obligado con osteomielitis (fiebre, leucocitosis, VSG alta). Muy quimio y radiosensible."),
            ("Condrosarcoma", "Adultos >40-50 a · Pelvis, fémur/húmero proximal · Calcificaciones en anillos/arcos + festoneado endostal", "QUIMIORRESISTENTE y RADIORRESISTENTE: el tratamiento es exclusivamente quirúrgico con márgenes amplios (salvo grado I atípico en extremidad)."),
            ("Estadificación", "RM de TODO el hueso afectado (buscar 'skip metastases') + TC de tórax + gammagrama óseo o PET-TC", "El pulmón es el principal sitio de metástasis hematógenas; el 85-90 % de los sarcomas actuales permiten cirugía de salvamento con igual sobrevida que amputación."),
        ],
        nota="Pedir RM de todo el compartimento óseo de articulación a articulación evita pasar por alto metástasis saltatorias ('skip lesions').",
    )
    write_clinical_svg(
        "r3-onc-partes-blandas-mirels",
        "Sarcomas de partes blandas y enfermedad ósea metastásica (Criterios de Mirels)",
        "Masa profunda o >5 cm = RM + referencia · Regla de Mirels (>=9 fijación profiláctica)",
        [
            ("Sarcoma Blando", "Liposarcoma (#1 adulto), sarcoma pleomórfico indiferenciado, sarcoma sinovial (t(X;18), jóvenes, cerca de rodilla)", "Toda masa >5 cm, profunda a la fascia o en crecimiento exige RM con contraste y referencia a centro oncológico ANTES de excisión ('whoops surgery')."),
            ("Manejo SPB", "Resección con margen amplio + radioterapia preoperatoria (menor fibrosis tardía, más dehiscencia) o posoperatoria", "Metástasis pulmonares por vía hematógena (TC de tórax obligatoria). La resección no planeada ('whoops') obliga a re-escisión amplia del lecho."),
            ("Metástasis Óseas", "En adultos >40 años, una lesión ósea destructiva es metástasis o mieloma hasta demostrar lo contrario", "Estudio de primario desconocido ('workup'): historia, Rx/TC tórax-abdomen-pelvis, electroforesis de proteínas/cadenas ligeras, PSA, mamografía, biopsia."),
            ("Escala Mirels (4-12)", "4 rubros (1-3 pts): Sitio (MS=1, MI=2, pertrocantéreo=3) · Dolor (leve=1, mod=2, funcional=3) · Tipo (blástica=1, mixta=2, lítica=3)", "Tamaño (<1/3=1, 1/3-2/3=2, >2/3=3). <=7 manejo médico/RT; 8 valorar; >=9 fijación profiláctica (clavo largo o prótesis) ANTES de fractura."),
        ],
        nota="JAMÁS enclaves una fractura patológica de hueso largo sin diagnóstico histológico previo: si era un sarcoma primario contaminas todo el canal medular.",
    )
    write_clinical_svg(
        "r3-onc-reconstruccion-salvamento",
        "Reconstrucción oncológica y criterios actuales de salvamento vs amputación",
        "Endoprótesis modulares · Aloinjertos masivos · Artrodesis · Plastia de rotación · Amputación",
        [
            ("Endoprótesis", "Estándar en resecciones metafiso-epifisarias (fémur distal, tibia proximal, húmero proximal): carga y función inmediatas", "Modos de falla (Henderson 1-5): 1 partes blandas, 2 aflojamiento aséptico, 3 estructural, 4 infección (#1 en tibia proximal), 5 recurrencia tumoral."),
            ("Aloinjertos / APC", "Aloinjerto intercalar en resecciones diafisarias preservando articulaciones; APC (aloinjerto + prótesis) para reinserción tendinosa", "Ventaja: preserva stock óseo e inserciones (ej. tendón rotuliano o glúteo medio). Riesgos: pseudoartrosis de la unión, fractura del aloinjerto e infección."),
            ("Reconstrucción Niño", "Endoprótesis expandibles (magnéticas no invasivas) · Plastia de rotación de Van Ness (tobillo funciona como rodilla)", "La plastia de rotación ofrece excelente función deportiva sin dolor fantasma ni recambios protésicos repetidos en niños muy pequeños."),
            ("Amputación", "Indicada cuando NO pueden lograrse márgenes libres sin destruir el paquete neurovascular principal o cobertura inviable", "También ante sepsis incontrolable o recurrencia local irresecable. La sobrevida global del salvamento es equivalente si los márgenes son negativos."),
        ],
        nota="La regla suprema de la oncología ortopédica: la supervivencia oncológica (márgenes limpios) SIEMPRE prevalece sobre la preservación de la extremidad.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Principios de evaluación y biopsia en tumores musculoesqueléticos
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-onc-evaluacion-biopsia",
            "titulo": "Principios de evaluación y biopsia en tumores musculoesqueléticos",
            "anio": "R3",
            "bloque": 4,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Estadificación de Enneking, reglas estrictas de biopsia y equipo multidisciplinario",
            "minutos": 19,
            "preguntaInicial": "Un joven de 19 años acude por dolor progresivo y masa firme en la cara medial del fémur distal de 3 meses. La radiografía simple muestra una lesión metafisaria agresiva con triángulo de Codman. Antes de programar la biopsia en tu hospital general: ¿qué estudios de estadificación deben completarse obligatoriamente, quién debe realizar la biopsia y qué consecuencias tiene un trayecto transversal mal colocado?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "En oncología ortopédica, las decisiones tomadas durante la primera semana de evaluación —antes de llegar siquiera a la cirugía definitiva— determinan si un paciente conservará su extremidad e incluso su vida. El error más frecuente y costoso fuera de centros especializados no es fallar una técnica reconstructiva compleja, sino realizar una biopsia apresurada sin resonancia previa, abrir un compartimento sano o resecar una masa sin diagnóstico histológico ('cirugía oops'). En esta clase aprenderás a leer radiografías tumorales con método sistemático, estadificar con el sistema de Enneking y aplicar sin excepciones las reglas de oro de la biopsia musculoesquelética dentro de un comité multidisciplinario.",
                "secciones": [
                    {
                        "h": "1. Lectura sistemática de lesiones óseas: edad, localización, bordes y reacción perióstica",
                        "rotulos": ["Edad como filtro", "Zona de transición", "Reacción perióstica"],
                        "puntos": [
                            "El diagnóstico diferencial de una lesión ósea comienza siempre con dos datos sencillos pero poderosos: la EDAD del paciente y la LOCALIZACIÓN anatómica exacta. En menores de 20 años predominan lesiones benignas (fibroma no osificante, quiste simple, osteocondroma) y sarcomas primarios (osteosarcoma, Ewing); entre 20 y 40 años destaca el tumor de células gigantes; y en mayores de 40 años cualquier lesión ósea destructiva es metástasis, mieloma múltiple o condrosarcoma hasta demostrar lo contrario.",
                            "La ubicación longitudinal orienta la histología: epifisarias (condroblastoma en fisis abierta; tumor de células gigantes y condrosarcoma de células claras en fisis cerrada), metafisarias (osteosarcoma, osteocondroma, quiste simple, fibroma no osificante) y diafisarias (sarcoma de Ewing, displasia fibrosa, adamantinoma, histiocitosis y linfoma).",
                            "La radiografía simple en dos proyecciones ortogonales sigue siendo la mejor herramienta para estimar la tasa de crecimiento biológica (clasificación de Lodwick): una lesión geográfica con borde esclerótico nítido (zona de transición estrecha) indica crecimiento lento casi siempre benigno, mientras que un patrón apolillado o permeativo con zona de transición ancha y borrosa delata un proceso agresivo (maligno o infección aguda).",
                            "La matriz mineralizada interna sugiere el linaje celular: la matriz osteoide (osteosarcoma) tiene aspecto denso, algodonoso o en nubes; la matriz condroide (encondroma, condrosarcoma) forma calcificaciones punteadas en 'arcos y anillos' o 'palomitas de maíz'; y la matriz fibrosa (displasia fibrosa) adquiere un aspecto homogéneo en 'vidrio despulido'.",
                            "La reacción perióstica refleja velocidad de agresión: una reacción sólida y gruesa indica proceso lento benigno (como en osteoma osteoide); en cambio, las reacciones interrumpidas —laminada en 'capas de cebolla' (Ewing, osteomielitis), espiculada en 'rayos de sol' o 'cepillo' (osteosarcoma) y el triángulo de Codman (elevación perióstica cortada por el tumor)— exigen estudio oncológico inmediato.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-biopsia.png",
                            "Principios anatómicos de evaluación tumoral y planificación del trayecto longitudinal de biopsia en línea con la incisión quirúrgica definitiva.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Estudios de extensión y principio absoluto de estadificar ANTES de biopsiar",
                        "rotulos": ["RM de todo el hueso", "TC de tórax", "Evitar artefactos posbiopsia"],
                        "puntos": [
                            "Regla innegociable de la oncología ortopédica: TODA la estadificación local por imagen (en especial la resonancia magnética con contraste) debe completarse ANTES de realizar cualquier biopsia, ya que el hematoma y el edema posbiopsia distorsionan los planos fasciales, simulan invasión neurovascular y alteran los márgenes reales del tumor.",
                            "La resonancia magnética de un tumor óseo debe abarcar obligatoriamente la totalidad del hueso afectado desde la articulación proximal hasta la distal (T1 y STIR/T2) para detectar metástasis saltatorias intramedulares ('skip metastases', presentes en 2–5 % de los osteosarcomas) y definir con precisión la relación del tumor con la fisis, la cápsula articular y el paquete neurovascular.",
                            "La tomografía computarizada local resulta superior a la RM para caracterizar destrucción cortical sutil, calcificaciones de matriz condroide, nidos de osteoma osteoide y fracturas patológicas ocultas en zonas complejas como pelvis, sacro o escápula.",
                            "La estadificación sistémica básica ante sospecha de sarcoma óseo o de partes blandas incluye TC de tórax de alta resolución (el pulmón es el principal órgano blanco de metástasis hematógenas) y gammagrama óseo corporal total o PET-TC con FDG para buscar lesiones óseas sincrónicas o ganglionares.",
                            "Los laboratorios complementarios orientan diagnósticos clave sin sustituir a la biopsia: biometría hemática, VSG y PCR (para diferenciar sarcoma de Ewing de osteomielitis), fosfatasa alcalina y LDH (valor pronóstico en osteosarcoma y Ewing), calcio y electroforesis de proteínas séricas/urinarias con cadenas ligeras libres (imprescindibles en >40 años para descartar mieloma múltiple).",
                        ],
                        "figura": fig_svg(
                            "r3-onc-evaluacion-biopsia.svg",
                            "Sistema de estadificación de Enneking, márgenes quirúrgicos y decálogo de la biopsia musculoesquelética.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Sistema de estadificación de Enneking (MSTS) y definición de márgenes quirúrgicos",
                        "rotulos": ["Enneking benignos 1–3", "Enneking malignos I–III", "Intral. vs Amplio vs Radical"],
                        "puntos": [
                            "El sistema quirúrgico de Enneking (Musculoskeletal Tumor Society) clasifica los tumores óseos benignos en tres estadios clínicos-radiográficos: Estadio 1 (Latente: asintomático, autolimitado, borde bien definido, p. ej. fibroma no osificante), Estadio 2 (Activo: crecimiento progresivo contenido dentro del hueso, p. ej. quiste simple o condroblastoma) y Estadio 3 (Agresivo: rompe la cortical e invade tejidos blandos con alta tasa de recurrencia local, p. ej. tumor de células gigantes).",
                            "Para tumores malignos musculoesqueléticos, Enneking integra tres variables: Grado histológico (I = bajo grado, II = alto grado), Sitio anatómico respecto a barreras fasciales o corticales (A = intracompartimental, B = extracompartimental) y presencia de Metástasis (III = cualquier grado con metástasis ganglionares o a distancia). La inmensa mayoría (~85–90 %) de los osteosarcomas convencionales debutan en estadio IIB (alto grado extracompartimental).",
                            "El sistema AJCC/TNM (8.ª edición) complementa a Enneking incorporando el tamaño tumoral (>8 cm en sarcomas óseos; categorías T1 <=5 cm, T2 5–10 cm, T3 10–15 cm y T4 >15 cm en sarcomas de partes blandas) y la gradación histológica FNCLCC (grados 1 a 3), útil para reportes oncológicos y ensayos clínicos.",
                            "Los cuatro márgenes quirúrgicos oncológicos definidos por Enneking tienen una correlación anatómica exacta: 1) Intralesional (curetaje a través del tumor, dejando enfermedad macro/microscópica; aceptable solo en benignos), 2) Marginal (disección por la pseudocápsula o zona reactiva; deja nidos satélites microscópicos en sarcomas), 3) Amplio (resección en bloque con manguito continuo de tejido sano alrededor de la zona reactiva; estándar de oro en salvamento de sarcomas) y 4) Radical (resección de todo el compartimento anatómico de origen a inserción).",
                            "Recordatorio biológico esencial: la 'cápsula' aparente de un sarcoma es en realidad una pseudocápsula de tejido comprimido y zona reactiva rica en células neoplásicas viables; 'enuclear' un sarcoma como si fuera un lipoma ('shelling out') garantiza recurrencia local.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-biopsia.png",
                            "Relación entre zona reactiva, compartimentos fasciales y planificación del margen amplio libre de tumor.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Reglas estrictas de la biopsia musculoesquelética y estudios de Mankin",
                        "rotulos": ["Biopsia con aguja gruesa", "Trayecto longitudinal", "Errores clásicos"],
                        "puntos": [
                            "Los estudios multicéntricos históricos de Mankin demostraron que cuando la biopsia se realiza en el hospital referidor en lugar del centro oncológico definitivo, las tasas de error diagnóstico, complicaciones de herida, cambio adverso del plan quirúrgico y amputaciones evitables aumentan entre 3 y 5 veces; por ello, la primera regla es: la biopsia debe realizarla el cirujano oncólogo ortopedista que ejecutará la resección definitiva (o un radiólogo intervencionista en coordinación directa con él).",
                            "La biopsia percutánea con aguja gruesa (Tru-Cut o trefina ósea tipo Jamshidi guiada por TC o ultrasonido) es el método de elección actual (>90 % de certeza diagnóstica, menor contaminación de tejidos blandos, mínima morbilidad y posibilidad de iniciar neoadyuvancia sin esperar cicatrización de una herida amplia); la punción por aspiración con aguja fina (PAAF) no aporta arquitectura tisular y es insuficiente para diagnosticar la mayoría de sarcomas primarios.",
                            "Reglas anatómicas innegociables del trayecto de biopsia: 1) Ubicado estrictamente sobre la línea longitudinal del abordaje quirúrgico definitivo para poder resecar TODO el trayecto en bloque junto con la pieza tumoral; 2) JAMÁS usar incisiones transversales; 3) Atravesar el compartimento más directo (un solo vientre muscular, nunca planos intermusculares ni compartimentos vecinos); y 4) Alejarse siempre de paquetes neurovasculares principales y de la cavidad articular.",
                            "En biopsias incisionales abiertas (cuando la aguja gruesa no fue diagnóstica), se toma muestra representativa de la periferia viable del tumor (el centro suele ser necrótico), se envía SIEMPRE una fracción a cultivo microbiológico (regla recíproca: 'cultiva lo que biopsias y biopsia lo que cultivas'), se practica hemostasia meticulosa (el hematoma siembra células tumorales a distancia) y, si se deja drenaje, este debe salir en línea recta inmediatamente distal a la incisión.",
                            "La biopsia escisional primaria (resecar toda la lesión sin diagnóstico previo) solo es admisible en lesiones superficiales <3 cm con apariencia claramente benigna o en tumores óseos patognomónicos; en masas profundas o >5 cm está estrictamente contraindicada.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-evaluacion-biopsia.svg",
                            "Lista de verificación prebiopsia: trayecto, hemostasia, cultivo simultáneo y preservación de compartimentos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. El equipo multidisciplinario (Tumor Board) y la patología molecular contemporánea",
                        "rotulos": ["Comité de tumores", "Inmunohistoquímica y FISH", "Tejido en fresco"],
                        "puntos": [
                            "El estándar internacional de atención (NCCN, ESMO y guías británicas BOAST) exige que todo paciente con sospecha de sarcoma óseo o de partes blandas sea discutido en un Comité Multidisciplinario de Tumores Musculoesqueléticos integrado por ortopedia oncológica, oncología médica, radiooncología, radiología musculoesquelética, anatomía patológica especializada y rehabilitación.",
                            "La patología moderna ha superado la morfología aislada mediante inmunohistoquímica dirigida y genética molecular (FISH, RT-PCR y secuenciación de nueva generación): ejemplos clave incluyen amplificación de MDM2/CDK4 en liposarcoma bien diferenciado/desdiferenciado, translocación t(11;22) EWSR1-FLI1 en sarcoma de Ewing, translocación t(X;18) SS18-SSX en sarcoma sinovial y mutación H3F3A (G34W) en tumor de células gigantes.",
                            "Para permitir estudios citogenéticos, moleculares o cultivo microbiológico, el equipo quirúrgico debe coordinar previamente con patología el envío de fragmentos en fresco o en medios específicos, evitando sumergir todo el tejido en formol o descalcificantes ácidos agresivos que degradan el ADN y el ARN.",
                            "Las fracturas patológicas a través de un tumor óseo no diagnosticado constituyen una trampa frecuente en urgencias: el residente debe inmovilizar la extremidad con férula o tracción, completar estadificación y biopsia, y NUNCA colocar un clavo intramedular sin confirmación histológica, pues enclavar un osteosarcoma o condrosarcoma disemina el tumor a todo el hueso y obliga casi siempre a amputación.",
                            "En el caso de osteosarcoma con fractura patológica confirmada, la inmovilización temporal y el inicio de quimioterapia neoadyuvante suelen lograr consolidación parcial del hematoma tumoral, permitiendo frecuentemente una cirugía de salvamento con márgenes amplios sin empeorar necesariamente la sobrevida frente a la amputación.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-biopsia.png",
                            "Integración entre imagenología, biopsia guiada y cirugía definitiva en un centro multidisciplinario.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Lesiones 'no tocar' y cómo evitar la iatrogenia en consulta general",
                        "rotulos": ["Lesiones 'no tocar'", "Fractura patológica", "Comunicación ética"],
                        "puntos": [
                            "Reconocer las lesiones óseas benignas 'no tocar' ('leave me alone lesions') evita biopsias innecesarias, ansiedad familiar y fracturas iatrogénicas: incluyen el fibroma no osificante (defecto cortical fibroso), la isla ósea (enostosis), el desmoide cortical del cóndilo femoral posteromedial, la miositis osificante madura (calcificación periférica zonal, a diferencia del osteosarcoma que calcifica desde el centro) y los quistes subcondrales degenerativos.",
                            "La miositis osificante temprana es un gran imitador histológico del osteosarcoma parostal o extraesquelético: biopsiarla en fase inmadura conduce a falsos diagnósticos de sarcoma y resecciones mutilantes; el seguimiento radiográfico/TC a las 4–6 semanas demuestra el fenómeno de zonación clásica (maduración ósea de la periferia hacia el centro).",
                            "Otra regla clínica fundamental es la reciprocidad infección-tumor ('cultiva siempre lo que biopsias y biopsia siempre lo que drenas como infección'): una osteomielitis subaguda (absceso de Brodie) puede imitar un tumor óseo, y un sarcoma de Ewing o linfoma puede presentarse con fiebre, eritema y reactantes elevados simulando una infección.",
                            "Ante una duda diagnóstica en un hospital sin oncología ortopédica, la mejor intervención del residente es tomar radiografías ortogonales de calidad, inmovilizar si existe riesgo inminente de fractura, evitar procedimientos invasivos innecesarios y referir de manera temprana y expedita a un centro de referencia.",
                            "La comunicación con el paciente y la familia desde la primera sospecha debe ser empática, honesta y estructurada, explicando la necesidad de completar la resonancia y la biopsia antes de emitir un diagnóstico definitivo o prometer una técnica quirúrgica concreta.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-evaluacion-biopsia.svg",
                            "Resumen de decisiones seguras ante sospecha de tumor musculoesquelético desde urgencias hasta el comité oncológico.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Regla clave", "Conducta correcta", "Error grave a evitar", "Consecuencia del error"],
                    "filas": [
                        ["Orden de estudios", "Rx -> RM todo el hueso -> Biopsia", "Biopsia antes de la RM", "Hematoma distorsiona márgenes y planos"],
                        ["Trayecto de biopsia", "Longitudinal en línea de cirugía final", "Incisión transversa / cruzar vasos", "Imposibilita resecar trayecto -> amputación"],
                        ["Fractura patológica", "Férula + estadificación + biopsia", "Enclavar sin diagnóstico histológico", "Siembra todo el canal medular si es sarcoma"],
                        ["Infección vs tumor", "Biopsia + cultivo simultáneos", "Drenar sin enviar tejido a patología", "Retraso diagnóstico en Ewing o linfoma"],
                    ],
                },
                "banderas_rojas": [
                    "Fractura patológica en hueso largo sin antecedente oncológico conocido: JAMÁS coloques un clavo intramedular antes de tener diagnóstico histológico definitivo.",
                    "Masa de tejidos blandos >5 cm, profunda a la fascia o de crecimiento progresivo: prohibida la escisión no planeada ('whoops surgery'); solicita RM y refiere a oncología ortopédica.",
                    "Dolor óseo nocturno que despierta al paciente, no relacionado con actividad física, en un adolescente o adulto: exige radiografía ortogonal inmediata.",
                    "Biopsia realizada por vía transversa o atravesando un compartimento sano o paquete neurovascular: puede convertir un caso de salvamento en amputación.",
                ],
                "perlas": [
                    "Dos datos resuelven medio diagnóstico en tumores óseos: la EDAD del paciente y la LOCALIZACIÓN (epífisis, metáfisis, diáfisis).",
                    "Estadifica SIEMPRE (RM de todo el hueso + TC de tórax) ANTES de meter una aguja o un bisturí.",
                    "Regla de oro de Mankin: el trayecto de biopsia debe ir en la línea longitudinal de la incisión definitiva para resecarlo en bloque.",
                    "Reciprocidad absoluta en quirófano: 'biopsia todo lo que cultivas y cultiva todo lo que biopsias'.",
                    "Miositis osificante calcifica de la periferia hacia el centro (fenómeno de zonación); el osteosarcoma calcifica del centro hacia afuera.",
                ],
            },
            "guion": {
                "entrada": "En oncología ortopédica, una buena intención sin protocolo puede costarle la pierna a un paciente. Hoy vamos a establecer los cimientos que todo R3 debe respetar sin excepciones: cómo leer una lesión ósea por edad y localización, cómo estadificar con Enneking y por qué las reglas estrictas de la biopsia salvan extremidades y vidas.",
                "puentes": [
                    "Comenzamos por el lenguaje de la radiografía simple: edad, localización, zona de transición y reacciones periósticas.",
                    "Antes de tocar al paciente con una aguja, revisemos la secuencia obligatoria de resonancia de todo el hueso y estadificación sistémica.",
                    "Entremos al sistema de estadificación de Enneking y a la diferencia biológica crucial entre un margen marginal y un margen amplio.",
                    "Ahora repasemos el decálogo de la biopsia musculoesquelética y los hallazgos históricos de Mankin que todo ortopedista debe conocer.",
                    "Veamos cómo trabaja el comité multidisciplinario moderno, qué papel juegan las translocaciones moleculares y el peligro mortal de enclavar una fractura patológica sin biopsia.",
                    "Cerramos identificando las lesiones benignas 'no tocar' como la miositis osificante y el fibroma no osificante para evitar intervenciones iatrogénicas.",
                ],
                "cierre": "Si solo pudieras recordar cuatro mandamientos de oncología ortopédica, que sean estos: RM de todo el hueso antes de biopsiar, trayecto longitudinal planeado con el cirujano definitivo, jamás enclaves una fractura patológica sin histología, y biopsia todo lo que cultivas. Ponlos a prueba ahora en el caso clínico.",
            },
            "guias": [
                {"t": "Mankin et al. — The Hazards of the Biopsy, Revisited (JBJS Am 1996)", "u": "https://pubmed.ncbi.nlm.nih.gov/8642021/"},
                {"t": "Enneking et al. — A System for the Surgical Staging of Musculoskeletal Sarcoma (CORR 1980)", "u": "https://pubmed.ncbi.nlm.nih.gov/7449206/"},
                {"t": "NICE NG12 / QS78 — Suspected Cancer & Sarcoma Quality Standard", "u": "https://www.nice.org.uk/guidance/qs78"},
                {"t": "AAOS / OrthoInfo — Bone Tumor Overview and Biopsy Principles", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/bone-tumor/"},
            ],
            "tarjetas": [
                card("¿Qué dos datos clínicos iniciales acotan más el diagnóstico diferencial de un tumor óseo?", "La edad del paciente y la localización anatómica exacta (hueso y segmento: epífisis, metáfisis o diáfisis)."),
                card("¿Qué indica una zona de transición estrecha con borde esclerótico vs una zona ancha permeativa en la radiografía?", "Estrecha = crecimiento lento (generalmente benigno); ancha/permeativa = proceso agresivo rápido (maligno o infección)."),
                card("¿Por qué la RM debe completarse SIEMPRE antes de realizar la biopsia de un tumor?", "Porque el hematoma y edema posbiopsia alteran los planos fasciales y simulan invasión de estructuras sanas."),
                card("¿Por qué la RM de un sarcoma óseo debe abarcar de articulación a articulación todo el hueso afectado?", "Para detectar metástasis saltatorias intramedulares ('skip metastases') y planificar niveles exactos de osteotomía."),
                card("¿Qué significa el estadio IIB de Enneking en un sarcoma óseo?", "Tumor maligno de alto grado histológico (II), extracompartimental (B) y sin metástasis detectables al diagnóstico."),
                card("¿Por qué un margen 'marginal' a través de la pseudocápsula es insuficiente en un sarcoma de alto grado?", "Porque la pseudocápsula y zona reactiva contienen células tumorales satélites microscópicas que provocan recurrencia local."),
                card("¿Qué tipo de biopsia es el estándar inicial de elección en tumores musculoesqueléticos?", "Biopsia percutánea con aguja gruesa (Tru-Cut o trefina ósea guiada por imagen), planeada junto con el cirujano definitivo."),
                card("¿Cómo debe orientarse el trayecto o incisión de una biopsia en una extremidad?", "Estrictamente longitudinal sobre la línea del abordaje quirúrgico definitivo para poder resecar todo el trayecto en bloque."),
                card("¿Cuál es la regla de reciprocidad entre infección y tumor en quirófano?", "Biopsia todo lo que cultivas y cultiva todo lo que biopsias (Ewing imita osteomielitis y el absceso de Brodie imita un tumor)."),
                card("¿Qué grave error ocurre si se enclava una fractura patológica de fémur sin biopsia previa y resulta ser un osteosarcoma?", "El fresado y el clavo contaminan todo el canal medular de extremo a extremo, destruyendo la posibilidad de salvamento."),
                card("¿Cómo se distingue radiográficamente la miositis osificante madura de un osteosarcoma?", "La miositis osificante muestra fenómeno de zonación (calcificación madura en la periferia con centro radiolúcido); el osteosarcoma calcifica del centro a la periferia."),
                card("¿Cuál es el estudio de estadificación sistémica indispensable en todo sarcoma óseo o de partes blandas?", "TC de tórax de alta resolución (principal órgano blanco de metástasis hematógenas), más gammagrama óseo o PET-TC."),
            ],
            "preguntas": [
                preg("Un paciente de 17 años presenta dolor nocturno en fémur distal con lesión metafisaria permeativa y triángulo de Codman en la radiografía. ¿Cuál es el siguiente paso obligatorio antes de realizar la biopsia?", ["RM con contraste de todo el fémur (cadera a rodilla) más estadificación con TC de tórax y referencia a oncología ortopédica", "Biopsia excisional transversal en quirófano de urgencias", "Colocación profiláctica de un clavo intramedular", "Punción por aspiración con aguja fina sin imagen avanzada"], 0, "Toda lesión sospechosa de sarcoma requiere RM de todo el hueso ANTES de la biopsia y manejo en centro oncológico."),
                preg("Según los estudios de Mankin, ¿cuál es el principal riesgo de realizar la biopsia en un centro sin equipo oncológico antes de referir al paciente?", ["Aumento de 3 a 5 veces en errores diagnósticos, contaminación compartimental y amputaciones evitables", "Mayor costo de los cultivos microbiológicos", "Pérdida de la capacidad de hacer TC de tórax", "Menor sensibilidad de la fosfatasa alcalina"], 0, "Mankin demostró que las biopsias mal planeadas en centros referidores empeoran drásticamente el salvamento de extremidad."),
                preg("¿Qué margen quirúrgico de Enneking se requiere como objetivo estándar para la cirugía de salvamento de un osteosarcoma estadio IIB?", ["Margen amplio (resección en bloque con manguito continuo de tejido sano fuera de la zona reactiva)", "Margen intralesional (curetaje + cemento)", "Margen marginal (enucleación por la pseudocápsula)", "Observación sin resección"], 0, "La resección con margen amplio logra control local equivalente a la amputación sin necesidad de resección radical compartimental en la mayoría de los casos."),
                preg("Un paciente de 58 años sin antecedentes de cáncer acude a urgencias con fractura diafisaria de fémur tras un giro trivial al caminar; la radiografía revela una lesión lítica destructiva en el foco de fractura. ¿Cuál es la conducta correcta?", ["Inmovilizar la extremidad, realizar estadificación completa (TC tórax-abdomen-pelvis, electroforesis, PSA) y biopsia diagnóstica antes de cualquier fijación", "Colocar un clavo femoral retrógrado de inmediato esa misma noche", "Poner una placa puente sin tomar muestra histológica", "Amputar por encima de la rodilla de urgencia"], 0, "Enclavar sin histología puede diseminar un sarcoma primario por todo el fémur; primero se inmoviliza, estadifica y biopsia."),
                preg("¿Cuál de las siguientes lesiones se considera una lesión 'no tocar' que NO debe biopsiarse cuando presenta hallazgos radiográficos típicos?", ["Fibroma no osificante asintomático en la metáfisis tibial distal de un adolescente", "Lesión lítica epifisaria dolorosa en un adulto de 28 años", "Masa de partes blandas de 8 cm profunda al cuádriceps", "Lesión permeativa diafisaria con capas de cebolla en un niño de 12 años"], 0, "El fibroma no osificante típico es una lesión Enneking 1 latente de diagnóstico exclusivamente radiográfico que osifica espontáneamente."),
                preg("¿Qué patrón de calcificación caracteriza a la miositis osificante madura y la diferencia del osteosarcoma extraesquelético?", ["Fenómeno de zonación: hueso maduro bien definido en la periferia con centro menos denso", "Calcificación densa central en rayos de sol que se difumina a la periferia", "Ausencia total de calcificación en TC", "Afectación exclusiva de la epífisis"], 0, "La maduración ósea centrípeta (periferia más madura que el centro) es el sello de la miositis osificante."),
                preg("En el sistema de Enneking, ¿a qué estadio corresponde un tumor de células gigantes del fémur distal que rompe la cortical posterior y forma una masa de tejidos blandos sin metástasis?", ["Benigno estadio 3 (agresivo)", "Benigno estadio 1 (latente)", "Maligno estadio III", "Maligno estadio IA"], 0, "El tumor de células gigantes es el prototipo del tumor óseo benigno estadio 3 (localmente agresivo)."),
                preg("¿Por qué el sarcoma de Ewing y el linfoma óseo deben biopsiarse y cultivarse simultáneamente ante la sospecha de osteomielitis subaguda?", ["Porque pueden presentar fiebre, leucocitosis, VSG/PCR elevadas y reacción perióstica laminada idénticas a una infección ósea", "Porque los antibióticos curan el sarcoma de Ewing", "Porque la osteomielitis siempre da metástasis pulmonares", "Porque el cultivo sustituye la inmunohistoquímica"], 0, "La regla recíproca ('biopsia lo que cultivas y cultiva lo que biopsias') evita diagnósticos perdidos entre osteomielitis y tumores de células redondas."),
            ],
            "caso": {
                "titulo": "Masa metafisaria agresiva en fémur distal de un joven de 19 años",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en consulta de ortopedia general a un estudiante de 19 años con 3 meses de dolor nocturno progresivo en rodilla izquierda y aumento de volumen firme en el tercio distal del fémur. La radiografía AP y lateral muestra lesión metafisaria mixta con zona de transición ancha, matriz algodonosa, reacción perióstica en rayos de sol y triángulo de Codman. ¿Cuál es tu conducta inmediata?",
                        "opciones": [
                            {"t": "Indicar apoyo protegido con muletas, solicitar RM de todo el fémur y TC de tórax, y referir de inmediato al equipo de oncología ortopédica para que planifique y ejecute la biopsia", "ok": True, "ir": "n2", "fb": "Conducta de libro: estadificar antes de biopsiar y dejar el trayecto en manos del equipo que hará la resección definitiva protege el salvamento de la extremidad."},
                            {"t": "Programar mañana una biopsia abierta mediante incisión transversa lateral para aprovechar el pliegue cutáneo", "ok": False, "ir": "n1", "fb": "Triple error crítico: biopsia antes de RM, incisión transversa (imposible de resecar con el abordaje definitivo) y fuera del equipo oncológico."},
                            {"t": "Realizar curetaje intralesional y relleno con injerto óseo para evitar una fractura", "ok": False, "ir": "n1", "fb": "Catastrófico: curetear un osteosarcoma sin diagnóstico ni quimioterapia neoadyuvante disemina masivamente el tumor y casi siempre condena a amputación."},
                        ],
                    },
                    "n2": {
                        "texto": "Ya en el centro de oncología ortopédica, la RM completa del fémur descarta 'skip metastases' y confirma un tumor metafisario extracompartimental con vasos poplíteos libres (estadificación pulmonar negativa). El radiólogo intervencionista y el cirujano coordinan la biopsia. ¿Qué técnica y trayecto son correctos?",
                        "opciones": [
                            {"t": "Biopsia percutánea con aguja gruesa (Tru-Cut/trefina) guiada por imagen, entrando por un trayecto único en la línea longitudinal del futuro abordaje medial, sin violar la articulación ni los vasos, enviando muestra a patología y cultivo", "ok": True, "ir": "fin", "fb": "Ejecución impecable: alta certeza histológica, mínima contaminación y trayecto resecable en bloque durante la cirugía de salvamento."},
                            {"t": "Punción por aspiración con aguja fina entrando a través de la bolsa suprarrotuliana", "ok": False, "ir": "n2", "fb": "Doble error: la PAAF es insuficiente en sarcomas óseos y atravesar la cavidad articular contamina toda la rodilla."},
                            {"t": "Biopsia abierta por vía posterior entre los vasos poplíteos para llegar más rápido al componente blando", "ok": False, "ir": "n2", "fb": "Peligro mayor: contaminar el paquete neurovascular poplíteo convierte un tumor salvable en una amputación transfemoral."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La biopsia confirma osteosarcoma convencional de alto grado (Enneking IIB). El paciente inicia quimioterapia neoadyuvante MAP sin retrasos y 10 semanas después recibe cirugía de salvamento exitosa con endoprótesis modular y márgenes amplios negativos (95 % de necrosis tumoral).",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Tumores óseos benignos y pseudotumorales
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-onc-benignos",
            "titulo": "Tumores óseos benignos y pseudotumorales",
            "anio": "R3",
            "bloque": 4,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Osteocondroma, encondroma, quiste simple/aneurismático, osteoma osteoide y TCG",
            "minutos": 19,
            "preguntaInicial": "Un hombre de 29 años consulta por dolor progresivo en la rodilla derecha y limitación de la flexión. La radiografía muestra una lesión puramente lítica, excéntrica, en la epífisis distal del fémur que llega hasta el hueso subcondral sin matriz calcificada ni borde esclerótico: ¿cuál es el diagnóstico más probable, qué estudio y adyuvante local reducen su alta recurrencia tras el curetaje y cuándo se emplea denosumab?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Aunque los tumores óseos benignos y las lesiones pseudotumorales superan ampliamente en frecuencia a los sarcomas malignos, representan retos diagnósticos y quirúrgicos decisivos para el residente de tercer año. Saber cuándo NO operar un encondroma o un osteocondroma asintomático, cómo identificar signos sutiles de transformación maligna, cómo tratar con mínima invasión un osteoma osteoide y cómo ejecutar un curetaje extendido con adyuvantes locales en un tumor de células gigantes evita tanto el sobretratamiento innecesario como recurrencias devastadoras.",
                "secciones": [
                    {
                        "h": "1. Tumores cartilaginosos benignos: osteocondroma y encondroma",
                        "rotulos": ["Continuidad cortical-medular", "Capuchón >1.5-2 cm", "Ollier y Maffucci"],
                        "puntos": [
                            "El osteocondroma (exostosis osteocartilaginosa) es el tumor óseo benigno más frecuente (~30–35 %); aparece en las metáfisis de huesos largos (rodilla, húmero proximal) apuntando lejos de la articulación y se define por un signo patognomónico: continuidad directa de la cortical y de la cavidad medular del hueso huésped con la base de la lesión, recubierta por un capuchón de cartílago hialino.",
                            "La mayoría de los osteocondromas solitarios son asintomáticos y solo requieren observación; la resección en su base (incluyendo siempre todo el capuchón cartilaginoso y el pericondrio para evitar recurrencia, idealmente tras el cierre fisario si es posible) se indica por dolor mecánico, bursitis, compresión neurovascular o deformidad. Señal de alerta de transformación a condrosarcoma secundario (~1 % en solitarios; ~5–10 % en exostosis múltiple hereditaria por mutaciones EXT1/EXT2): crecimiento después de la madurez esquelética, dolor de nueva aparición o capuchón cartilaginoso >1.5–2 cm medido en RM T2.",
                            "El encondroma es una neoplasia benigna intramedular de cartílago hialino muy frecuente en las falanges y metacarpianos (tumor óseo #1 de la mano, donde puede debutar con fractura patológica) y en la metáfisis de fémur, húmero y tibia, mostrando matriz calcificada en 'arcos y anillos' o 'palomitas de maíz'.",
                            "El dilema clínico diario en huesos largos del adulto es distinguir un encondroma benigno de un tumor cartilaginoso atípico / condrosarcoma grado I: los encondromas asintomáticos sin festoneado endostal ni expansión se vigilan con radiografías seriadas; en cambio, dolor en reposo/nocturno, festoneado endostal profundo (>2/3 del espesor cortical), remodelación cortical, destrucción cortical o masa blanda obligan a estudio oncológico y manejo quirúrgico.",
                            "Los síndromes de encondromatosis múltiple —enfermedad de Ollier (encondromas múltiples no hereditarios, riesgo de transformación maligna 20–30 %) y síndrome de Maffucci (encondromas + hemangiomas de partes blandas con flebolitos, riesgo de transformación maligna hasta 50 % además de neoplasias viscerales)— exigen vigilancia oncológica de por vida.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-benignos.png",
                            "Morfología comparativa de lesiones óseas benignas y localmente agresivas: osteocondroma, quiste óseo aneurismático y tumor de células gigantes epifisario.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Lesiones pseudotumorales quísticas: quiste óseo simple (UBC) y aneurismático (ABC)",
                        "rotulos": ["Signo fragmento caído", "Niveles líquido-líquido", "Descartar OS telangiectásico"],
                        "puntos": [
                            "El quiste óseo simple o unicameral (UBC) es una cavidad llena de líquido seroso localizada en posición central en la metáfisis del húmero proximal (~50 %) o fémur proximal (~25 %) de niños de 5 a 15 años; suele ser asintomático hasta debutar con una fractura patológica, donde es clásico el 'signo del fragmento caído' (un fragmento cortical que cae al fondo del quiste).",
                            "En el húmero proximal, muchas fracturas a través de un UBC se tratan conservadoramente (inmovilización) y ~15 % consolidan con obliteración espontánea del quiste; si el quiste permanece activo o genera riesgo elevado de refractura (especialmente en el fémur proximal donde una fractura amenaza la cabeza femoral), se emplean inyecciones de aspirado de médula ósea/esteroides, descompresión percutánea con clavos flexibles o curetaje + injerto/fijación estable.",
                            "El quiste óseo aneurismático (ABC) es una lesión lítica, expansiva, excéntrica y multiloculada ('pompas de jabón') compuesta por espacios cavernosos llenos de sangre (mutación característica del gen USP6 en el 70 % de los ABC primarios), con pico en menores de 20 años en metáfisis de huesos largos y elementos posteriores de la columna vertebral.",
                            "Hallazgo característico del ABC en RM T2: niveles líquido-líquido por sedimentación de elementos hemáticos. ¡Regla de seguridad absoluta!: los niveles líquido-líquido NO son patognomónicos del ABC (también aparecen en tumor de células gigantes, condroblastoma y en el temido osteosarcoma telangiectásico); por ello, todo ABC requiere biopsia histológica antes del tratamiento definitivo.",
                            "El tratamiento estándar del ABC primario confirmado es curetaje extendido con fresado de alta velocidad, adyuvante local (electrofulguración, argón, fenol o escleroterapia con polidocanol/doxiciclina en lesiones seleccionadas) e injerto óseo; la tasa de recurrencia es de 10–20 %, mayor en niños pequeños y lesiones cercanas a fisis abiertas.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-benignos-mapa.svg",
                            "Mapa comparativo de tumores óseos benignos y pseudotumorales: hallazgos patognomónicos y conductas recomendadas.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Tumores osteoblásticos benignos: osteoma osteoide y osteoblastoma",
                        "rotulos": ["Dolor nocturno + AINE", "Nido <1.5–2 cm en TC", "Ablación por radiofrecuencia"],
                        "puntos": [
                            "El osteoma osteoide afecta principalmente a niños mayores y adultos jóvenes (5–25 años, predominio masculino 2–3:1) en la cortical de fémur proximal, tibia y elementos posteriores vertebrales (causa clásica de escoliosis dolorosa en el adolescente, donde la lesión se ubica en la concavidad de la curva).",
                            "Su cuadro clínico clásico es dolor profundo de predominio nocturno que cede espectacularmente con AINE o salicilatos (debido a la sobreproducción masiva de prostaglandina E2 e I2 dentro del nido vascularizado).",
                            "Radiográficamente se caracteriza por un nido radiolúcido pequeño (<1.5–2 cm) rodeado de intensa esclerosis cortical reactiva; la TC de cortes finos (1–2 mm) es el estudio diagnóstico de elección porque la RM suele exagerar el edema medular perilesional y puede confundir al médico con una osteomielitis o un sarcoma.",
                            "El tratamiento inicial puede ser conservador con AINE si el dolor es tolerable (algunos involucionan espontáneamente en 2–5 años), pero cuando el dolor limita la vida diaria o el paciente no tolera AINE prolongados, el estándar de oro actual es la ablación percutánea por radiofrecuencia (RFA) guiada por TC (90–95 % de curación ambulatoria, contraindicada únicamente si el nido está a <1–1.5 cm de estructuras neurovasculares mayores o de la médula espinal).",
                            "El osteoblastoma comparte histología idéntica al osteoma osteoide pero mide >2 cm, muestra menor esclerosis periférica, responde peor a AINE, afecta frecuentemente los elementos posteriores de la columna vertebral y tiene comportamiento localmente más agresivo (Enneking 2–3), requiriendo resección o curetaje extendido.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-benignos.png",
                            "Arquitectura radiográfica de tumores benignos representativos y su relación con la cortical y la epífisis.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Tumor de células gigantes óseo (TCG): conducta agresiva, curetaje extendido y denosumab",
                        "rotulos": ["Epífisis en fisis cerrada", "Curetaje + fresado + PMMA", "Papel de denosumab"],
                        "puntos": [
                            "El tumor de células gigantes óseo (TCG) es el prototipo del tumor benigno localmente agresivo (Enneking estadio 3), típico de adultos jóvenes de 20 a 40 años con fisis ya cerradas (fémur distal, tibia proximal y radio distal concentran ~65–70 % de los casos).",
                            "Su apariencia radiográfica es sumamente característica: lesión puramente lítica, excéntrica, metafiso-epifisaria que se extiende hasta tocar directamente el hueso subcondral articular, sin matriz calcificada ni borde esclerótico, con adelgazamiento o rotura cortical (clasificación de Campanacci grados I latente, II activo y III agresivo con extensión a tejidos blandos).",
                            "Biología molecular clave: las células estromales neoplásicas del TCG (portadoras de la mutación H3F3A G34W) sobreexpresan RANKL, el cual recluta y activa masivamente células gigantes multinucleadas tipo osteoclasto que reabsorben el hueso. Aunque es histológicamente benigno, hasta 2–4 % de los pacientes desarrollan 'implantes pulmonares benignos' (por lo que se solicita siempre TC de tórax basal).",
                            "El tratamiento quirúrgico de elección para preservar la articulación es el curetaje intralesional EXTENDIDO: ventana cortical amplia, curetaje meticuloso, fresado mecánico con fresa de alta velocidad (burr), adyuvante local (fenol, coagulación con gas argón, nitrógeno líquido o lavado pulsátil), relleno de la cavidad con polimetilmetacrilato (PMMA, cuyo efecto exotérmico aporta margen térmico, estabilidad inmediata para carga y detección precoz de recurrencias como halo radiolúcido en la interfaz hueso-cemento) y osteosíntesis con placa si existe fragilidad estructural; esta estrategia reduce la recurrencia local de ~40–50 % (curetaje simple) a ~10–15 %.",
                            "Denosumab (anticuerpo monoclonal anti-RANKL) produce una dramática osificación periférica y reducción tumoral, estando formalmente indicado en TCG irresecables (sacro, columna, pelvis) o con metástasis pulmonares. ¡Precaución fundamental en TCG resecables de extremidades!: su uso neoadyuvante antes de un curetaje puede AUMENTAR la tasa de recurrencia local porque las células neoplásicas quedan atrapadas en el hueso nuevo engrosado impidiendo su curetaje completo; por ello, solo se emplea preoperatoriamente cuando facilita una resección en bloque (Campanacci III complejo).",
                        ],
                        "figura": fig_svg(
                            "r3-onc-benignos-mapa.svg",
                            "Protocolo de curetaje extendido con fresado de alta velocidad, adyuvante y cemento PMMA en el tumor de células gigantes.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Otras lesiones benignas fundamentales: displasia fibrosa, condroblastoma y fibroma no osificante",
                        "rotulos": ["Vidrio despulido", "Condroblastoma epifisario", "Síndrome McCune-Albright"],
                        "puntos": [
                            "La displasia fibrosa (mutación somática poscigótica del gen GNAS) sustituye la médula ósea normal por tejido fibroso y trabéculas óseas inmaduras ('letras chinas'), generando el aspecto radiográfico clásico en 'vidrio despulido' y deformidad en 'cayado de pastor' en el fémur proximal; puede ser monostótica (~75 %) o poliostótica, asociándose en el síndrome de McCune-Albright con manchas café con leche de bordes irregulares ('costa de Maine') y pubertad precoz/endocrinopatías.",
                            "En displasia fibrosa del cuello femoral con fractura inminente o deformidad progresiva, el curetaje + autoinjerto esponjoso fracasa frecuentemente por reabsorción rápida del injerto; se prefieren aloinjertos corticales estructurales (peroné) y fijación intramedular estable (clavo cefalomedular), además de descartar hipofosfatemia por FGF-23 y valorar bifosfonatos para control del dolor óseo.",
                            "El condroblastoma (tumor de Codman) es el equivalente epifisario del adolescente con fisis ABIERTA (10–20 años, húmero proximal, fémur distal y tibia proximal): aparece como lesión lítica bien definida con borde esclerótico delgado, calcificaciones sutiles y marcado edema medular en RM; requiere curetaje cuidadoso + injerto evitando dañar la fisis de crecimiento y la superficie articular.",
                            "El fibroma no osificante (defecto fibroso cortical) afecta hasta al 30–40 % de los niños y adolescentes como lesión excéntrica intracortical de bordes escleróticos festoneados en la metáfisis distal de fémur o tibia; es asintomático y regresa espontáneamente con el crecimiento, requiriendo curetaje + injerto únicamente si supera el 50 % del diámetro transverso con riesgo real de fractura patológica.",
                            "El tumor pardo del hiperparatiroidismo es un gran simulador histológico y radiográfico del tumor de células gigantes: ante múltiples lesiones líticas o cualquier lesión con células gigantes en un paciente con insuficiencia renal crónica, solicita siempre calcio sérico, fósforo y hormona paratiroidea (PTH) para evitar operar una endocrinopatía tratable.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-benignos.png",
                            "Correlación entre edad, estado fisario y diagnóstico diferencial de lesiones epifisarias y metafisarias benignas.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Vigilancia posoperatoria y manejo de recurrencias en tumores benignos agresivos",
                        "rotulos": ["Detección en cemento PMMA", "Recurrencia de TCG", "Preservación articular"],
                        "puntos": [
                            "El seguimiento tras curetaje extendido con cemento PMMA en TCG y ABC se realiza cada 3–4 meses durante los primeros 2 años (periodo donde ocurre el 80 % de las recurrencias) y luego cada 6 meses hasta completar 5 años, mediante radiografías comparativas del sitio operado y control pulmonar anual en TCG.",
                            "Una ventaja diagnóstica valiosa de rellenar el defecto del TCG con cemento PMMA en lugar de injerto óseo esponjoso es que cualquier lisis progresiva de nueva aparición en la interfaz cemento-hueso delata inmediatamente una recurrencia local, mientras que la remodelación del injerto puede ocultar una recaída temprana.",
                            "Para proteger el cartílago articular del calor exotérmico del PMMA cuando el tumor dejó menos de 5–10 mm de hueso subcondral, se aplica la técnica 'sándwich': se interpone una capa de 5–10 mm de injerto óseo esponjoso y esponja de gelatina justo debajo del cartílago subcondral antes de empaquetar el cemento.",
                            "Ante una recurrencia local de TCG todavía contenida, suele ser posible repetir un segundo curetaje extendido con adyuvante; en cambio, ante destrucción masiva articular, radio distal Campanacci III irreconstructible o recurrencias múltiples, se indica resección en bloque y reconstrucción (por ejemplo, autoinjerto vascularizado o no vascularizado de cabeza de peroné en radio distal, o endoprótesis tumoral en rodilla).",
                            "En el quiste óseo simple recurrente del niño, la paciencia clínica bien fundamentada evita cirugías repetidas innecesarias: conforme el quiste migra hacia la diáfisis alejándose de la fisis de crecimiento (quiste latente), su actividad biológica disminuye y suele consolidar tras la madurez esquelética.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-benignos-mapa.svg",
                            "Criterios de seguimiento y protección subcondral en la cirugía preservadora de tumores benignos agresivos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Tumor benigno", "Edad / ubicación típica", "Signo clave", "Tratamiento estándar"],
                    "filas": [
                        ["Osteocondroma", "Adolesc. / metáfisis larga", "Continuidad cortical + medular", "Obs; resecar en base si síntomas/cap >2 cm"],
                        ["Osteoma osteoide", "5–25 a / cortical fémur-tibia", "Dolor nocturno cede con AINE; nido TC", "Ablación por radiofrecuencia (RFA) por TC"],
                        ["Quiste aneurismático", "<20 a / metáfisis, columna post.", "Expansivo + niveles líquido-líquido", "Biopsia previa + curetaje extendido + adyuv."],
                        ["TCG óseo", "20–40 a / epífisis fisis cerrada", "Lítico excéntrico hasta subcondral", "Curetaje extendido + fresado + PMMA"],
                    ],
                },
                "banderas_rojas": [
                    "Osteocondroma en un adulto que crece de nuevo, duele sin trauma o muestra capuchón cartilaginoso >1.5–2 cm en RM: sospecha transformación a condrosarcoma secundario.",
                    "Lesión quística expansiva con niveles líquido-líquido en RM: biopsia obligatoria antes de operar para descartar osteosarcoma telangiectásico.",
                    "Encondroma de hueso largo en adulto con dolor nocturno y festoneado endostal >2/3 de la cortical: alto riesgo de condrosarcoma grado I–II.",
                    "Lesión con células gigantes en un paciente con enfermedad renal crónica o múltiples lesiones líticas: solicita calcio y PTH antes de operar para descartar tumor pardo.",
                ],
                "perlas": [
                    "Lesión lítica epifisaria con fisis abierta = condroblastoma; con fisis cerrada (20–40 años) = tumor de células gigantes.",
                    "La TC de cortes finos (no la RM) es el estudio diagnóstico de elección para visualizar el nido del osteoma osteoide.",
                    "El cemento PMMA en el TCG aporta estabilidad inmediata, margen térmico y detección precoz de recurrencias; protege el cartílago subcondral con técnica sándwich.",
                    "En el TCG resecable por curetaje, evita el denosumab neoadyuvante de rutina porque endurece la matriz atrapando células tumorales y puede elevar la recurrencia.",
                    "En displasia fibrosa de cuello femoral, el autoinjerto esponjoso se reabsorbe; usa injerto cortical estructural y fijación intramedular estable.",
                ],
            },
            "guion": {
                "entrada": "Más de tres cuartas partes de las lesiones óseas que verás en consulta son benignas o pseudotumorales, pero eso no las hace triviales: un osteoma osteoide no diagnosticado hace sufrir meses a un adolescente, y un tumor de células gigantes mal cureteado regresa en la mitad de los casos. Hoy vamos a dominar los signos patognomónicos y el tratamiento exacto de los grandes tumores óseos benignos.",
                "puentes": [
                    "Empezamos con los dos grandes tumores cartilaginosos benignos —osteocondroma y encondroma— y cómo detectar a tiempo su transformación maligna.",
                    "Pasemos ahora a los quistes óseos simple y aneurismático, incluyendo la trampa mortal de los niveles líquido-líquido en la resonancia.",
                    "Revisemos el osteoma osteoide y el osteoblastoma: por qué la TC supera a la RM para ver el nido y cómo la radiofrecuencia transformó su manejo.",
                    "Entremos al protagonista localmente agresivo del adulto joven: el tumor de células gigantes, el curetaje extendido con PMMA y las reglas reales del denosumab.",
                    "Completamos el mapa con displasia fibrosa, condroblastoma, fibroma no osificante y el tumor pardo del hiperparatiroidismo.",
                    "Cerramos con el seguimiento posoperatorio y trucos quirúrgicos como la técnica sándwich para proteger el cartílago articular.",
                ],
                "cierre": "Si recuerdas la continuidad cortical del osteocondroma, el nido en TC del osteoma osteoide, la biopsia obligada del quiste aneurismático y el curetaje extendido con fresado y PMMA en el tumor de células gigantes, resolverás con precisión casi toda la patología benigna. Practícalo ahora en el caso clínico.",
            },
            "guias": [
                {"t": "van der Heijden et al. — Giant Cell Tumor of Bone: Current Concepts (JAAOS / Bone Joint J 2017)", "u": "https://pubmed.ncbi.nlm.nih.gov/28064331/"},
                {"t": "Chawla et al. — Denosumab in Patients with Giant-Cell Tumour of Bone (Lancet Oncol 2019)", "u": "https://pubmed.ncbi.nlm.nih.gov/31704134/"},
                {"t": "Rosenthal et al. — Radiofrequency Ablation of Osteoid Osteoma (JBJS Am 2003)", "u": "https://pubmed.ncbi.nlm.nih.gov/12637428/"},
                {"t": "AAOS / OrthoInfo — Benign Bone Tumors (Osteochondroma, Enchondroma, GCT)", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/osteochondroma/"},
            ],
            "tarjetas": [
                card("¿Cuál es el signo radiográfico patognomónico del osteocondroma?", "Continuidad directa de la cortical y de la cavidad medular del hueso huésped con la base del tumor."),
                card("¿Qué grosor del capuchón cartilaginoso en RM en un adulto sugiere transformación maligna de un osteocondroma?", "Capuchón cartilaginoso >1.5–2 cm (acompañado de crecimiento posmadurez o dolor nuevo)."),
                card("¿Qué diferencia a la enfermedad de Ollier del síndrome de Maffucci?", "Ollier: encondromatosis múltiple; Maffucci: encondromatosis múltiple + hemangiomas de partes blandas con flebolitos (riesgo maligno hasta 50 %)."),
                card("¿Cuál es el 'signo del fragmento caído' y en qué lesión aparece?", "Fragmento cortical caído al fondo de la cavidad tras una fractura patológica en un quiste óseo simple (unicameral)."),
                card("¿Qué lesión maligna debe descartarse obligatoriamente ante un quiste con niveles líquido-líquido en RM?", "Osteosarcoma telangiectásico (exige biopsia histológica antes de asumir quiste óseo aneurismático)."),
                card("¿Cuál es el estudio de imagen de elección para confirmar el nido de un osteoma osteoide y su tratamiento estándar?", "TC de cortes finos (nido <1.5–2 cm con esclerosis); tratamiento estándar: ablación percutánea por radiofrecuencia (RFA) guiada por TC."),
                card("¿Qué diferencia al osteoblastoma del osteoma osteoide?", "Mide >2 cm, afecta frecuentemente elementos posteriores vertebrales, responde peor a AINE y tiene comportamiento localmente agresivo."),
                card("¿Qué diferencia la presentación clásica del condroblastoma frente al tumor de células gigantes (TCG)?", "Ambos son epifisarios, pero el condroblastoma ocurre en adolescentes con fisis ABIERTA y el TCG en adultos jóvenes (20–40 a) con fisis CERRADA."),
                card("¿Qué vía molecular inhibe el denosumab en el tumor de células gigantes y cuál es su principal indicación?", "Inhibe RANKL; indicado en TCG irresecables (pelvis, sacro, columna) o con metástasis pulmonares (no de rutina antes de curetaje)."),
                card("¿Por qué el curetaje extendido del TCG incluye fresa de alta velocidad, adyuvante y cemento PMMA?", "Para erradicar nidos microscópicos (baja recurrencia de ~45 % a ~10–15 %), dar soporte inmediato y facilitar la detección de recaídas en la interfaz hueso-cemento."),
                card("¿Qué es el síndrome de McCune-Albright?", "Tríada de displasia fibrosa poliostótica, manchas café con leche de bordes irregulares y endocrinopatías (pubertad precoz)."),
                card("¿Qué pruebas de laboratorio descartan un tumor pardo ante una lesión con células gigantes?", "Calcio sérico, fósforo y hormona paratiroidea (PTH) para descartar hiperparatiroidismo."),
            ],
            "preguntas": [
                preg("Un hombre de 38 años con antecedente de osteocondroma en fémur distal desde la adolescencia nota dolor progresivo y aumento de volumen en los últimos 6 meses. La RM T2 mide un capuchón cartilaginoso de 3.2 cm. ¿Cuál es el diagnóstico más probable?", ["Transformación maligna a condrosarcoma secundario", "Osteocondroma latente en involución", "Fibroma no osificante", "Quiste óseo simple"], 0, "El crecimiento tras la madurez esquelética y un capuchón >1.5–2 cm en RM indican fuertemente transformación a condrosarcoma secundario."),
                preg("Un adolescente de 15 años refiere dolor intenso en la cara anterior del muslo que lo despierta cada madrugada y desaparece por completo a los 30 minutos de tomar ibuprofeno. La radiografía muestra engrosamiento cortical focal en la diáfisis femoral. ¿Qué estudio confirma el diagnóstico y cuál es el tratamiento de primera línea?", ["TC de cortes finos y ablación percutánea por radiofrecuencia (RFA)", "Gammagrama y quimioterapia MAP", "Resección en bloque y endoprótesis femoral", "Biopsia abierta y antibióticos IV 6 semanas"], 0, "Es un osteoma osteoide clásico; la TC visualiza el nido <1.5 cm y la RFA logra >90 % de curación ambulatoria."),
                preg("Una adolescente de 14 años presenta una lesión expansiva excéntrica en la metáfisis tibial proximal con múltiples niveles líquido-líquido en RM T2. ¿Cuál es el paso obligatorio antes del tratamiento quirúrgico definitivo?", ["Biopsia histológica para confirmar ABC y descartar osteosarcoma telangiectásico", "Curetaje inmediato sin biopsia porque los niveles son patognomónicos de ABC", "Radioterapia externa inmediata", "Inmovilización con yeso durante 1 año"], 0, "Los niveles líquido-líquido ocurren tanto en ABC como en el osteosarcoma telangiectásico, por lo que la confirmación histológica previa es obligatoria."),
                preg("¿Cuál es la localización y perfil radiográfico característico del tumor de células gigantes óseo?", ["Lesión lítica excéntrica metafiso-epifisaria en adulto joven (fisis cerrada) que se extiende hasta el hueso subcondral sin borde esclerótico", "Lesión diafisaria con reacción en capas de cebolla en un niño de 10 años", "Lesión cortical diafisaria con nido <1 cm y gran esclerosis", "Lesión en vidrio despulido en la diáfisis tibial"], 0, "El TCG afecta epífisis tras el cierre fisario llegando directamente al cartílago subcondral."),
                preg("En un tumor de células gigantes Campanacci grado II de cóndilo femoral medial completamente resecable por curetaje extendido, ¿por qué NO se recomienda administrar denosumab neoadyuvante de rutina?", ["Porque el hueso reactivo neoformado atrapa células tumorales residuales, dificulta el curetaje completo y puede elevar la recurrencia local", "Porque el denosumab no tiene efecto alguno sobre el TCG", "Porque produce metástasis cerebrales inmediatas", "Porque destruye el cemento PMMA"], 0, "Estudios clínicos recientes muestran mayores tasas de recurrencia tras denosumab previo a curetaje en lesiones resecables; se reserva para casos irresecables o resección en bloque compleja."),
                preg("Un niño de 9 años cae jugando y presenta fractura de húmero proximal a través de una lesión lítica central metafisaria con un pequeño fragmento cortical caído en el fondo de la cavidad. ¿Cuál es el diagnóstico?", ["Quiste óseo simple (unicameral) con signo del fragmento caído", "Osteosarcoma convencional", "Condroblastoma", "Osteoma osteoide"], 0, "El signo del fragmento caído en húmero proximal infantil es característico del quiste óseo unicameral."),
                preg("¿Por qué el autoinjerto esponjoso suele fallar cuando se usa para rellenar una lesión de displasia fibrosa en el cuello femoral?", ["Porque el tejido displásico reabsorbe rápidamente el injerto esponjoso; se prefieren injertos corticales estructurales y fijación intramedular", "Porque la displasia fibrosa siempre es maligna", "Porque el autoinjerto provoca síndrome de McCune-Albright", "Porque está contraindicado en el fémur"], 0, "El remodelado aberrante en la displasia fibrosa reabsorbe el hueso esponjoso; el injerto cortical de peroné resiste mucho mejor la reabsorción."),
                preg("¿Qué examen bioquímico debe solicitarse siempre ante múltiples lesiones líticas con células gigantes multinucleadas en la biopsia?", ["Calcio sérico, fósforo y hormona paratiroidea (PTH) para descartar tumor pardo del hiperparatiroidismo", "Antígeno prostático específico", "Factor reumatoide", "Triptasa sérica"], 0, "El tumor pardo es histológicamente indistinguible del TCG; el perfil fosfocálcico y PTH evitan cirugías innecesarias."),
            ],
            "caso": {
                "titulo": "Tumor de células gigantes epifisario de cóndilo femoral lateral",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un arquitecto de 29 años consulta por 4 meses de dolor mecánico y derrame leve en rodilla derecha. La radiografía muestra lesión puramente lítica, excéntrica, en el cóndilo femoral lateral que llega a 3 mm del cartílago subcondral, sin calcificaciones ni borde esclerótico. La RM confirma lesión contenida con adelgazamiento cortical (Campanacci II) y la biopsia con aguja gruesa diagnostica tumor de células gigantes (H3F3A+). ¿Qué estudio de extensión falta y cuál es el tratamiento quirúrgico óptimo?",
                        "opciones": [
                            {"t": "Completar TC de tórax basal y realizar curetaje extendido con fresado de alta velocidad, adyuvante local, injerto subcondral ('sándwich') y relleno con cemento PMMA más placa de soporte", "ok": True, "ir": "n2", "fb": "Manejo estándar de oro: la TC de tórax descarta implantes pulmonares (2–4 %) y el curetaje extendido + PMMA preserva la rodilla con baja tasa de recurrencia."},
                            {"t": "Administrar 6 meses de denosumab neoadyuvante y luego hacer curetaje simple sin fresado", "ok": False, "ir": "n1", "fb": "Error actual reconocido: denosumab antes de un curetaje en una lesión contenida puede elevar la recurrencia al atrapar tumor dentro del hueso neoformado, y el curetaje simple recurre en ~45 %."},
                            {"t": "Resección en bloque de todo el fémur distal y endoprótesis tumoral de primera línea", "ok": False, "ir": "n1", "fb": "Sobretratamiento: en un Campanacci II con articulación preservable, el curetaje extendido evita la morbilidad y recambios de una megaprótesis en un paciente de 29 años."},
                        ],
                    },
                    "n2": {
                        "texto": "A los 14 meses posoperatorios, en una radiografía de control ves una zona radiolúcida nueva y progresiva de 12 mm en el borde superior de la interfaz cemento-hueso. ¿Qué representa este hallazgo y por qué fue útil haber usado PMMA?",
                        "opciones": [
                            {"t": "Sospecha firme de recurrencia local temprana detectada gracias al contraste neto del cemento; confirmar con TC/RM y planear nuevo curetaje extendido", "ok": True, "ir": "fin", "fb": "Exacto: el 80 % de las recurrencias ocurren en los primeros 2 años y el PMMA permite detectarlas precozmente cuando aún son tratables preservando la articulación."},
                            {"t": "Remodelación fisiológica normal del cemento PMMA; citar en 3 años", "ok": False, "ir": "n2", "fb": "El cemento no se remodela ni reabsorbe hueso progresivamente; una lisis nueva en la interfaz es recurrencia o infección hasta demostrar lo contrario."},
                            {"t": "Transformación obligatoria a sarcoma de Ewing; iniciar radioterapia inmediata", "ok": False, "ir": "n2", "fb": "El TCG no se transforma en sarcoma de Ewing y la radioterapia en TCG se evita por riesgo de sarcoma radioinducido."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La TC confirma una recurrencia focal contenida de 14 mm que se resuelve con un segundo curetaje extendido y recementación localizada. El paciente conserva arco completo de movilidad en su rodilla nativa y permanece libre de enfermedad a los 5 años.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Tumores óseos malignos primarios
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-onc-malignos-primarios",
            "titulo": "Tumores óseos malignos primarios",
            "anio": "R3",
            "bloque": 4,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Osteosarcoma, condrosarcoma y sarcoma de Ewing; márgenes, neoadyuvancia y salvamento",
            "minutos": 19,
            "preguntaInicial": "Comparas en junta oncológica tres casos sin metástasis: un adolescente de 16 años con osteosarcoma de fémur distal, un niño de 11 años con sarcoma de Ewing diafisario femoral y un hombre de 54 años con condrosarcoma grado II de pelvis: ¿cuál es el único en el que la quimioterapia neoadyuvante NO tiene beneficio terapéutico y por qué el porcentaje de necrosis histológica define el pronóstico en el primero?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El manejo moderno de los tres grandes tumores óseos malignos primarios —osteosarcoma, sarcoma de Ewing y condrosarcoma— ilustra uno de los mayores triunfos de la medicina multidisciplinaria: la supervivencia a 5 años del osteosarcoma localizado pasó de menos del 20 % con amputación aislada a cerca del 65–70 % gracias a la quimioterapia sistémica neoadyuvante combinada con cirugía de salvamento con márgenes amplios. Sin embargo, cada uno de estos tres sarcomas tiene biología, edad de presentación, sensibilidad a tratamientos adyuvantes y tácticas quirúrgicas radicalmente distintas que el residente R3 debe dominar con absoluta precisión.",
                "secciones": [
                    {
                        "h": "1. Osteosarcoma: epidemiología, variantes y protocolo multimodal (MAP)",
                        "rotulos": ["Metáfisis rodilla #1", "Esquema MAP", "Necrosis >90 %"],
                        "puntos": [
                            "El osteosarcoma es el tumor óseo maligno primario no hematológico más frecuente (distribución bimodal: pico principal en adolescentes de 10–20 años durante el brote de crecimiento y segundo pico en mayores de 60 años secundario a enfermedad de Paget o radioterapia previa). Se localiza clásicamente en las metáfisis de mayor crecimiento: fémur distal (~40 %), tibia proximal (~20 %) y húmero proximal (~10 %).",
                            "Su rasgo histológico definitorio es la producción directa de matriz osteoide maligna por células mesenquimales neoplásicas; en la radiografía combina destrucción lítica, esclerosis algodonosa, masa de tejidos blandos, reacción en 'rayos de sol' y triángulo de Codman.",
                            "Protocolo terapéutico estándar de oro en osteosarcoma convencional de alto grado localizado: 1) Quimioterapia neoadyuvante (preoperatoria) durante ~8–10 semanas con esquema MAP (Metotrexato a altas dosis con rescate de leucovorina, Doxorrubicina/Adriamicina y Cisplatino); 2) Resección quirúrgica con márgenes amplios (salvamento en 85–90 %); y 3) Quimioterapia adyuvante posoperatoria tras cicatrización de la herida.",
                            "La quimioterapia neoadyuvante cumple cuatro funciones vitales: erradica micrometástasis pulmonares desde el día 1 (presentes en ~80 % al diagnóstico aunque la TC sea negativa), reduce y calcifica la masa de tejidos blandos facilitando márgenes seguros, permite tiempo para fabricar implantes a medida y proporciona una prueba in vivo de quimiosensibilidad.",
                            "Factor pronóstico más fuerte tras la cirugía (criterios de Huvos): los pacientes con >=90 % de necrosis tumoral en la pieza resecada ('buenos respondedores') alcanzan supervivencias libres de evento >70–80 %, frente a ~45–55 % en malos respondedores (<90 %). Variantes de superficie clave: el osteosarcoma PAROSTAL (posterior al fémur distal en adultos jóvenes) es de BAJO grado y se trata solo con resección amplia SIN quimioterapia; el PERIOSTAL es grado intermedio; y el TELANGIECTÁSICO es de alto grado (tratar igual que el convencional).",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-osteosarcoma.png",
                            "Osteosarcoma metafisario de fémur distal con reacción perióstica agresiva y concepto de resección amplia con margen libre de tumor.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Sarcoma de Ewing: biología molecular t(11;22), diagnóstico diferencial y radiosensibilidad",
                        "rotulos": ["t(11;22) EWSR1-FLI1", "Células redondas CD99+", "Quimio y radiosensible"],
                        "puntos": [
                            "El sarcoma de Ewing es el segundo sarcoma óseo maligno en niños y adolescentes (pico 5–20 años, raro en mayores de 30 años y mucho menos frecuente en población afrodescendiente). A diferencia del osteosarcoma, afecta típicamente la DIÁFISIS de huesos largos (fémur, tibia, peroné, húmero) y los huesos planos (pelvis, costillas, escápula).",
                            "Clínicamente es el gran imitador de la osteomielitis aguda o subaguda: hasta un 20–30 % de los pacientes presentan fiebre, malestar general, eritema local, leucocitosis y elevación de VSG/PCR y LDH (una LDH elevada indica alta carga tumoral y peor pronóstico).",
                            "En la radiografía muestra lesión lítica permeativa diafisaria con reacción perióstica laminada en 'capas de cebolla' y gran componente de tejidos blandos visible en RM. Histológicamente se compone de sábanas uniformes de células pequeñas redondas azules con positividad membranosa difusa para CD99 y se confirma genéticamente por la translocación cromosómica t(11;22)(q24;q12) que genera el gen de fusión EWSR1-FLI1 en ~85 % de los casos.",
                            "Además de RM de todo el hueso y TC de tórax, la estadificación del sarcoma de Ewing incluye tradicionalmente PET-TC y valoración de médula ósea (antes aspirado/biopsia bilateral de cresta ilíaca, actualmente cada vez más guiada por PET-TC en enfermedad localizada).",
                            "El sarcoma de Ewing es exquisitamente QUIMIOSENSIBLE y RADIOSENSIBLE: todos los pacientes reciben quimioterapia sistémica intensiva (esquema VDC/IE comprimido cada 2 semanas: vincristina, doxorrubicina, ciclofosfamida alternando con ifosfamida y etopósido). Para el control local, la resección quirúrgica con márgenes amplios ofrece mejor control local que la radioterapia sola y evita sarcomas radioinducidos, reservándose la radioterapia para lesiones irresecables (pelvis compleja, columna, sacro) o como adyuvante cuando los márgenes quirúrgicos son estrechos o la necrosis es pobre.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-malignos-primarios.svg",
                            "Comparación clínica, molecular y terapéutica de osteosarcoma, sarcoma de Ewing y condrosarcoma.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Condrosarcoma: gradación, resistencia a quimio/radioterapia y táctica quirúrgica",
                        "rotulos": ["Adultos >40–50 años", "Quimio/radiorresistente", "Cirugía amplia única"],
                        "puntos": [
                            "El condrosarcoma es el sarcoma óseo primario más frecuente en adultos mayores de 40–50 años (segundo en frecuencia global tras el osteosarcoma) y afecta preferentemente el esqueleto axial y proximal: pelvis, fémur proximal, húmero proximal y costillas.",
                            "Puede surgir de novo (condrosarcoma central primario, mutaciones frecuentes en IDH1/IDH2) o de forma secundaria sobre un osteocondroma previo o encondromatosis (Ollier/Maffucci). Radiográficamente exhibe matriz condroide en arcos y anillos con festoneado endostal profundo (>2/3 cortical), engrosamiento o rotura cortical y masa de tejidos blandos.",
                            "Principio terapéutico fundamental: el condrosarcoma convencional es intrínsecamente QUIMIORRESISTENTE y RADIORRESISTENTE (baja tasa mitótica, escasa vascularización y abundante matriz extracelular); por lo tanto, la cirugía con márgenes adecuados es la ÚNICA modalidad potencialmente curativa.",
                            "La táctica quirúrgica depende del grado histológico y la localización: el tumor cartilaginoso atípico (ACT / condrosarcoma grado I) estrictamente intramedular en huesos largos de extremidades puede tratarse con curetaje extendido + adyuvantes locales y seguimiento estrecho; en cambio, TODO condrosarcoma de pelvis/esqueleto axial y TODOS los condrosarcomas grado II y III exigen resección en bloque con márgenes amplios.",
                            "Variantes especiales críticas: el condrosarcoma DESDIFERENCIADO (~10 %, bimórfico: cartílago de bajo grado junto a un sarcoma pleomórfico/osteosarcoma de altísimo grado) tiene pronóstico muy sombrío (<20 % supervivencia a 5 años); el condrosarcoma MESENQUIMAL afecta jóvenes y responde parcialmente a protocolos tipo Ewing; y el condrosarcoma de CÉLULAS CLARAS es epifisario de bajo grado.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-osteosarcoma.png",
                            "Planificación de osteotomías con márgenes óseos y de tejidos blandos libres de enfermedad en sarcomas óseos primarios.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Cirugía de salvamento de extremidad: criterios, márgenes y equivalencia oncológica",
                        "rotulos": ["85–90 % salvamento", "Márgenes óseos 2–3 cm", "Nervios y vasos"],
                        "puntos": [
                            "Hoy entre el 85 % y el 90 % de los pacientes con sarcomas óseos de extremidades son candidatos a cirugía de salvamento (preservación de la extremidad), con tasas de supervivencia global idénticas a la amputación siempre que se cumplan dos requisitos: lograr márgenes quirúrgicos amplios negativos y reconstruir una extremidad funcional superior a una prótesis de amputación.",
                            "La planificación del nivel de osteotomía ósea se basa en las imágenes T1 de la RM PRE-quimioterapia (para no subestimar la extensión intramedular original que parece haber regresado tras la neoadyuvancia), añadiendo habitualmente un margen óseo de seguridad de 2 a 3 cm y comprobando la médula del borde remanente mediante corte congelado intraoperatorio.",
                            "La invasión arterial aislada (arteria femoral superficial o poplítea) ya NO es una contraindicación absoluta para salvamento si se puede realizar resección en bloque con puente vascular (injerto de safena o PTFE) en conjunto con cirugía vascular; en cambio, el envolvimiento circunferencial de nervios mayores irremplazables (ciático con destrucción extensa en pierna, plexo braquial completo) o la contaminación masiva por biopsia/fractura incontrolable favorecen amputación.",
                            "Un punto quirúrgico obligatorio durante toda resección de salvamento es la exéresis en bloque de la piel, tejido subcutáneo y todo el trayecto de la biopsia previa en continuidad con el tumor.",
                            "Si la pieza quirúrgica muestra invasión articular (derrame tumoral o compromiso a través de ligamentos cruzados o tendón de la cápsula), no basta una resección intraarticular: se requiere resección EXTRAARTICULAR en bloque sin abrir la cápsula sinovial.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-malignos-primarios.svg",
                            "Criterios oncológicos de salvamento de extremidad y principios de márgenes óseos y extracompartimentales.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Manejo de metástasis pulmonares, seguimiento y pronóstico",
                        "rotulos": ["Metastasectomía pulmonar", "Vigilancia 5–10 años", "Supervivencia actual"],
                        "puntos": [
                            "Alrededor del 15–20 % de los pacientes con osteosarcoma y 20–25 % de los casos de Ewing presentan metástasis detectables al diagnóstico (principalmente pulmonares, seguidas de óseas), lo que desciende la supervivencia a 5 años de ~65–70 % (enfermedad localizada) a ~20–30 %.",
                            "En el osteosarcoma con metástasis pulmonares oligometastásicas resecables (al diagnóstico o en recaída tardía), la metastasectomía quirúrgica completa (toracotomía/toracoscopía) combinada con quimioterapia logra curaciones a largo plazo en 25–40 % de los casos, siendo uno de los pocos tumores sólidos donde resecar nódulos pulmonares cambia radicalmente la supervivencia.",
                            "El seguimiento oncológico estructurado tras completar el tratamiento (guías NCCN/ESMO) incluye radiografía local del sitio reconstruido y TC de tórax cada 3 meses durante los primeros 2 años (pico máximo de recurrencia local y metástasis pulmonares), cada 4–6 meses en los años 3 a 5 y anualmente hasta los 10 años.",
                            "La evaluación de toxicidades tardías de la quimioterapia forma parte integral del cuidado del sobreviviente: cardiotoxicidad por doxorrubicina (ecocardiografía seriada), nefrotoxicidad y ototoxicidad por cisplatino, infertilidad por alquilantes (ofrecer preservación de fertilidad ANTES de iniciar quimioterapia) y riesgo de segundas neoplasias.",
                            "Los tumores primarios de localización axial (pelvis, sacro y columna) tienen pronóstico significativamente peor que los de extremidades debido al diagnóstico tardío con mayor volumen tumoral y la gran dificultad anatómica para obtener márgenes amplios libres.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-osteosarcoma.png",
                            "Integración del control local y vigilancia sistémica en tumores óseos malignos primarios.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Otros tumores malignos primarios óseos relevantes: mieloma, linfoma y adamantinoma",
                        "rotulos": ["Mieloma múltiple", "Linfoma óseo primario", "Adamantinoma tibial"],
                        "puntos": [
                            "El mieloma múltiple es en realidad la neoplasia maligna primaria más frecuente originada en el hueso en adultos mayores de 50 años (células plasmáticas monoclonales); produce lesiones en 'sacabocados' puramente líticas sin esclerosis reactiva, con gammagrama óseo frecuentemente FALSO NEGATIVO (al no haber actividad osteoblástica) por lo que la estadificación ósea actual usa TC de cuerpo entero de baja dosis o PET-TC.",
                            "El plasmocitoma solitario óseo se diagnostica cuando existe una única lesión de células plasmáticas sin criterios CRAB ni infiltración de médula ósea, y se trata primariamente con radioterapia definitiva (y estabilización quirúrgica solo ante inestabilidad o fractura inminente), aunque >50 % progresa a mieloma múltiple en 10 años.",
                            "El linfoma óseo primario (generalmente linfoma difuso de células B grandes) afecta adultos de mediana edad y mayores con grandes lesiones permeativas y masa de tejidos blandos que responden espectacularmente a inmunoquimioterapia (R-CHOP) +/- radioterapia; la cirugía se limita a biopsia y fijación de fracturas patológicas o inminentes.",
                            "El adamantinoma es un tumor maligno de bajo grado casi exclusivo de la cortical anterior de la diáfisis tibial (85–90 % de los casos) con aspecto multiloculado en 'burbujas de jabón' (relacionado con la displasia osteofibrosa); es quimio y radiorresistente y exige resección amplia en bloque con reconstrucción intercalar para evitar recurrencias y metástasis pulmonares tardías.",
                            "En todo tumor maligno primario óseo, la coordinación estrecha con el banco de tumores, la preservación de fertilidad pre-quimioterapia y la rehabilitación temprana maximizan tanto la supervivencia como la reintegración escolar y laboral del paciente.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-malignos-primarios.svg",
                            "Resumen diferencial de sarcomas óseos primarios y neoplasias hematológicas óseas en adultos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Tumor primario", "Edad / ubicación", "Clave diagnóstica", "Tratamiento multimodal"],
                    "filas": [
                        ["Osteosarcoma conv.", "10–20 a / metáfisis rodilla", "Matriz osteoide, rayos de sol, Codman", "QT MAP neoady. + resección amplia + QT"],
                        ["Osteosarcoma parostal", "20–40 a / post. fémur distal", "Masa exofítica superficie, bajo grado", "Resección amplia sola (SIN quimioterapia)"],
                        ["Sarcoma de Ewing", "5–20 a / diáfisis, pelvis", "Capas de cebolla, CD99+, t(11;22)", "QT VDC/IE + cirugía amplia (+/- RT)"],
                        ["Condrosarcoma G2–3", ">40–50 a / pelvis, fémur prox.", "Arcos y anillos, festoneado endostal", "Resección amplia sola (quimio/RT resistente)"],
                    ],
                },
                "banderas_rojas": [
                    "Gammagrama óseo normal NO descarta mieloma múltiple (frecuentes falsos negativos por ausencia de actividad osteoblástica); usa TC corporal total o RM/PET-TC.",
                    "Planear la osteotomía de un osteosarcoma usando solo la RM posquimioterapia en lugar de la RM prequimioterapia arriesga dejar células tumorales residuales en el canal.",
                    "Administrar quimioterapia o radioterapia esperando 'encoger' un condrosarcoma convencional de alto grado: retrasa la cirugía curativa porque es quimio y radiorresistente.",
                    "Asumir osteomielitis en un niño con dolor diafisario, fiebre y capas de cebolla sin enviar biopsia histológica: puede tratarse de un sarcoma de Ewing.",
                ],
                "perlas": [
                    "Osteosarcoma = metáfisis (rodilla) + MAP neoadyuvante; necrosis histológica >=90 % es el mejor predictor de sobrevida.",
                    "Sarcoma de Ewing = diáfisis/pelvis + capas de cebolla + CD99+ + translocación t(11;22) EWSR1-FLI1; muy quimio y radiosensible.",
                    "Condrosarcoma convencional = adulto >40 años + quimio/radiorresistente; su única curación es la resección quirúrgica con márgenes amplios.",
                    "El osteosarcoma parostal (superficie posterior del fémur distal) es de bajo grado y NO lleva quimioterapia, a diferencia del convencional y telangiectásico.",
                    "La cirugía de salvamento de extremidad alcanza la misma sobrevida global que la amputación siempre que se logren márgenes amplios libres de tumor.",
                ],
            },
            "guion": {
                "entrada": "Hablar de osteosarcoma, sarcoma de Ewing y condrosarcoma es hablar del núcleo duro de la oncología ortopédica. Aunque los tres son sarcomas óseos primarios, cometerías un error gravísimo si los trataras igual: uno exige quimioterapia antes de operar, otro responde además a radioterapia y el tercero solo se cura con el bisturí. Hoy los dominarás a fondo.",
                "puentes": [
                    "Arrancamos con el osteosarcoma: su presentación metafisaria, el esquema MAP neoadyuvante y por qué la necrosis mayor al 90 % lo cambia todo.",
                    "Pasemos al sarcoma de Ewing: el gran imitador de la osteomielitis, su firma molecular t(11;22) y su sensibilidad a quimio y radioterapia.",
                    "Ahora comparemos con el condrosarcoma del adulto: por qué resiste a la quimio y la radiación y cuándo basta curetaje extendido frente a resección amplia.",
                    "Entremos a la estrategia quirúrgica de salvamento de extremidad: cómo usar la resonancia prequimioterapia para marcar las osteotomías y proteger los márgenes.",
                    "Revisemos el manejo de metástasis pulmonares resecables y el calendario de vigilancia oncológica y control de toxicidades.",
                    "Cerramos repasando el mieloma múltiple, el linfoma óseo primario y el adamantinoma tibial para no caer en trampas diagnósticas clásicas.",
                ],
                "cierre": "Llévate esta síntesis clara: MAP y necrosis en osteosarcoma, t(11;22) y quimio/radio en Ewing, cirugía pura con margen amplio en condrosarcoma, y jamás confíes en un gammagrama normal para descartar mieloma. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "NCCN / ESMO-PaedCan-EURACAN Clinical Practice Guidelines — Bone Sarcomas (Ann Oncol 2021)", "u": "https://pubmed.ncbi.nlm.nih.gov/34500044/"},
                {"t": "Marina et al. — EURAMOS-1 Trial in Osteosarcoma (Lancet Oncol 2016)", "u": "https://pubmed.ncbi.nlm.nih.gov/27569442/"},
                {"t": "Womer et al. — Interval-Compressed Chemotherapy in Ewing Sarcoma (JCO 2012)", "u": "https://pubmed.ncbi.nlm.nih.gov/23091096/"},
                {"t": "AAOS / OrthoInfo — Osteosarcoma & Chondrosarcoma", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/osteosarcoma/"},
            ],
            "tarjetas": [
                card("¿Cuáles son los tres medicamentos del esquema neoadyuvante MAP en osteosarcoma convencional?", "Metotrexato a altas dosis (con rescate de leucovorina), Doxorrubicina (Adriamicina) y Cisplatino."),
                card("¿Qué porcentaje de necrosis tumoral tras neoadyuvancia define a un 'buen respondedor' en osteosarcoma?", ">=90 % de necrosis histológica en la pieza resecada (mejor predictor pronóstico independiente)."),
                card("¿En qué se diferencia el manejo del osteosarcoma parostal frente al osteosarcoma convencional?", "El parostal (superficie posterior del fémur distal) es de bajo grado y se trata solo con resección amplia SIN quimioterapia."),
                card("¿Qué translocación cromosómica y marcador inmunohistoquímico caracterizan al sarcoma de Ewing?", "Translocación t(11;22)(q24;q12) generando gen de fusión EWSR1-FLI1 (~85 %) y tinción membranosa difusa CD99+."),
                card("¿Qué infección ósea imita clínicamente y radiográficamente al sarcoma de Ewing?", "La osteomielitis aguda o subaguda (fiebre, leucocitosis, VSG/PCR altas y reacción en capas de cebolla en diáfisis)."),
                card("¿Por qué el condrosarcoma convencional grado II–III se trata exclusivamente con resección quirúrgica amplia?", "Porque es biológicamente quimiorresistente y radiorresistente."),
                card("¿Cuándo puede tratarse un tumor cartilaginoso atípico (condrosarcoma grado I) con curetaje extendido en vez de resección amplia?", "Cuando es estrictamente intramedular de bajo grado en huesos largos de extremidades (NUNCA en pelvis ni esqueleto axial)."),
                card("¿Qué RM debe usarse para medir el nivel seguro de osteotomía en un osteosarcoma tras quimioterapia neoadyuvante?", "La RM PRE-quimioterapia (secuencia T1), sumando 2–3 cm de margen óseo seguro y corte congelado medular."),
                card("¿Por qué el gammagrama óseo suele dar falso negativo en el mieloma múltiple?", "Porque las lesiones son puramente osteolíticas sin actividad osteoblástica reactiva; se estadifica con TC corporal total o PET-TC."),
                card("¿Cuál es la localización casi exclusiva del adamantinoma y su tratamiento?", "Cortical anterior de la diáfisis tibial (aspecto en burbujas de jabón); resección amplia en bloque con reconstrucción intercalar."),
                card("¿Cuál es el papel de la metastasectomía pulmonar en el osteosarcoma con nódulos pulmonares resecables?", "Resecar completamente las metástasis pulmonares junto con quimioterapia logra curación a largo plazo en 25–40 % de los pacientes."),
                card("¿Qué estudio debe ofrecerse a adolescentes y adultos jóvenes ANTES de iniciar quimioterapia con alquilantes/platino?", "Consejería y preservación de fertilidad (banco de esperma u ovocitos) más ecocardiografía basal por doxorrubicina."),
            ],
            "preguntas": [
                preg("Un adolescente de 15 años con osteosarcoma convencional de fémur distal completa 10 semanas de quimioterapia MAP y se realiza resección amplia con endoprótesis modular. Patología reporta márgenes negativos y 96 % de necrosis tumoral. ¿Qué significa este resultado?", ["Excelente respuesta a la quimioterapia (buen respondedor >=90 % necrosis), principal factor pronóstico favorable de supervivencia", "Fracaso del tratamiento que obliga a amputar de inmediato", "Diagnóstico erróneo de condrosarcoma", "Indicación de suspender la quimioterapia adyuvante por completo"], 0, "Una necrosis histológica >=90 % tras MAP es el factor pronóstico favorable más potente en osteosarcoma localizado."),
                preg("Un niño de 11 años llega con dolor diafisario femoral de 6 semanas, fiebre de 38.2 °C, VSG elevada y radiografía con lesión permeativa y reacción perióstica en 'capas de cebolla'. La biopsia muestra células pequeñas redondas azules CD99+ con translocación t(11;22). ¿Cuál es el diagnóstico y modalidad terapéutica?", ["Sarcoma de Ewing; quimioterapia sistémica intensiva (VDC/IE) más control local con resección amplia (y radioterapia si es irresecable o márgenes estrechos)", "Osteomielitis crónica; antibióticos IV 6 semanas solamente", "Condrosarcoma grado II; cirugía amplia sin quimioterapia", "Osteoma osteoide; ablación por radiofrecuencia"], 0, "El sarcoma de Ewing (CD99+, EWSR1-FLI1) imita osteomielitis y responde a quimioterapia sistémica + control local."),
                preg("Un hombre de 56 años presenta masa dolorosa en la cresta ilíaca izquierda con matriz calcificada en 'arcos y anillos', destrucción cortical y extensión a glúteos; la biopsia confirma condrosarcoma grado II sin metástasis pulmonares. ¿Cuál es el tratamiento curativo?", ["Resección quirúrgica en bloque con márgenes amplios libres de tumor", "Quimioterapia neoadyuvante MAP seguida de curetaje simple", "Radioterapia externa convencional definitiva sin cirugía", "Observación con radiografías cada 6 meses"], 0, "El condrosarcoma grado II (especialmente pélvico) es quimio y radiorresistente; solo la resección amplia ofrece curación."),
                preg("¿Qué variante de osteosarcoma crece adosada a la superficie posterior del fémur distal en adultos jóvenes, es de bajo grado y se trata solo con resección amplia SIN quimioterapia?", ["Osteosarcoma parostal", "Osteosarcoma telangiectásico", "Osteosarcoma convencional de alto grado", "Osteosarcoma de células pequeñas"], 0, "El osteosarcoma parostal es una lesión de superficie de bajo grado cuya curación depende de la resección amplia sola."),
                preg("¿Por qué el nivel de osteotomía femoral en un osteosarcoma tras neoadyuvancia debe medirse sobre la RM PRE-quimioterapia y no solo en la RM posquimioterapia?", ["Para evitar dejar células tumorales viables en zonas del canal medular que redujeron su edema pero aún contienen enfermedad residual", "Porque la RM posquimioterapia no muestra la articulación", "Porque la quimioterapia siempre hace crecer el tumor", "Para ahorrar tiempo de quirófano"], 0, "El edema medular disminuye tras la quimioterapia, pero la extensión ósea original en T1 pre-QT define el límite oncológico seguro."),
                preg("En un adulto de 64 años con múltiples lesiones líticas en sacabocados en cráneo y fémur sospechosas de mieloma múltiple, ¿por qué NO se recomienda el gammagrama óseo con Tc-99m para estadificar el esqueleto?", ["Porque suele dar falsos negativos al ser lesiones puramente líticas sin formación ósea osteoblástica reactiva", "Porque está contraindicado en mayores de 60 años", "Porque detecta solo metástasis pulmonares", "Porque provoca fractura patológica inmediata"], 0, "El mieloma inhibe a los osteoblastos; por ello la estadificación esquelética actual emplea TC de cuerpo entero de baja dosis o PET-TC."),
                preg("Un paciente de 26 años presenta una lesión multiloculada en 'burbujas de jabón' en la cortical anterior de la diáfisis tibial; la biopsia confirma adamantinoma. ¿Cuál es la conducta correcta?", ["Resección amplia en bloque con reconstrucción intercalar, sin quimioterapia ni radioterapia", "Curetaje simple y observación", "Quimioterapia MAP + radioterapia exclusiva", "Antibióticos orales 4 semanas"], 0, "El adamantinoma tibial es quimio/radiorresistente y recurre si se curetea; exige resección amplia en bloque."),
                preg("Al comparar cirugía de salvamento de extremidad con márgenes amplios negativos frente a amputación en osteosarcoma localizado estadio IIB, ¿cómo es la supervivencia global a 5 años?", ["Equivalente entre ambas opciones cuando los márgenes quirúrgicos son negativos", "La amputación duplica siempre la supervivencia global", "El salvamento reduce a la mitad la supervivencia", "La amputación evita la necesidad de quimioterapia"], 0, "Con quimioterapia sistémica y márgenes amplios libres de tumor, la supervivencia global del salvamento iguala a la amputación."),
            ],
            "caso": {
                "titulo": "Condrosarcoma pélvico grado II frente a sarcoma quimiosensible",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Presentas en el comité multidisciplinario a un hombre de 52 años con dolor glúteo profundo de 8 meses. La TC y RM muestran una lesión expansiva de 9 cm en el ala ilíaca derecha (zona I pélvica de Enneking) con calcificaciones en 'arcos y anillos', ruptura cortical y masa en tejidos blandos sin afección del acetábulo ni vasos ilíacos. La biopsia con aguja gruesa confirma condrosarcoma convencional grado II y la TC de tórax es negativa. Un colega sugiere iniciar 3 ciclos de quimioterapia MAP antes de operar para encoger el tumor. ¿Cuál es tu postura fundamentada?",
                        "opciones": [
                            {"t": "Descartar quimioterapia y radioterapia preoperatorias porque el condrosarcoma grado II es quimio y radiorresistente, y programar resección quirúrgica amplia en bloque (hemipelvectomía interna tipo I)", "ok": True, "ir": "n2", "fb": "Criterio oncológico preciso: retrasar la cirugía con quimioterapia ineficaz solo permite progresión local y toxicidad innecesaria."},
                            {"t": "Aceptar 10 semanas de quimioterapia MAP y luego realizar curetaje intralesional con cemento PMMA", "ok": False, "ir": "n1", "fb": "Doble error grave: el condrosarcoma grado II no responde a MAP y el curetaje en pelvis provoca recurrencia local casi segura e irresecable."},
                            {"t": "Indicar radioterapia externa definitiva de 50 Gy sin cirugía para evitar morbilidad pélvica", "ok": False, "ir": "n1", "fb": "El condrosarcoma convencional es radiorresistente; la radioterapia convencional no es curativa en lesiones resecables."},
                        ],
                    },
                    "n2": {
                        "texto": "Al planificar la hemipelvectomía interna tipo I (resección del ala ilíaca preservando la extremidad y el acetábulo), ¿qué detalle técnico sobre el sitio de la biopsia previa es indispensable para no arruinar el control local?",
                        "opciones": [
                            {"t": "Incluir en bloque una elipse de piel, tejido subcutáneo y todo el trayecto de la biopsia con aguja en continuidad con la pieza tumoral para lograr margen amplio real", "ok": True, "ir": "fin", "fb": "Regla de oro cumplida: resecar en bloque el trayecto de biopsia elimina las células sembradas durante el diagnóstico."},
                            {"t": "Dejar intacto el sitio de entrada de la biopsia porque fue percutáneo con aguja gruesa", "ok": False, "ir": "n2", "fb": "Incluso los trayectos con aguja gruesa pueden albergar siembras tumorales de condrosarcoma, altamente propenso a implantes locales."},
                            {"t": "Abrir la pseudocápsula del tumor en quirófano para vaciar su contenido cartilaginoso y facilitar la extracción", "ok": False, "ir": "n2", "fb": "Catastrófico: romper la pseudocápsula siembra cartílago maligno en toda la pelvis con recurrencia prácticamente segura."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La hemipelvectomía interna tipo I reseca el tumor y el trayecto de biopsia en bloque con márgenes amplios negativos (>1 cm). El paciente conserva la articulación coxofemoral intacta, deambula con mínima cojera tras rehabilitación y sigue libre de recurrencia y metástasis a los 4 años.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Sarcomas de partes blandas y enfermedad ósea metastásica
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-onc-partes-blandas-metastasis",
            "titulo": "Sarcomas de partes blandas y enfermedad ósea metastásica",
            "anio": "R3",
            "bloque": 4,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Liposarcoma, sarcoma sinovial, cirugía 'whoops' y criterios de Mirels en hueso largo",
            "minutos": 19,
            "preguntaInicial": "Una mujer de 64 años con antecedente de cáncer de mama refiere dolor intenso al caminar en el muslo derecho. La radiografía muestra una lesión puramente lítica que ocupa más de dos tercios del diámetro en la región pertrocantérea del fémur proximal: ¿cuál es su puntuación exacta de Mirels, qué riesgo de fractura inminente tiene y por qué la fijación profiláctica supera a esperar la fractura consumada?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "En la práctica cotidiana de un ortopedista general y de un residente de tercer año, los dos escenarios oncológicos que más frecuentemente cruzan la puerta de consulta y urgencias son las masas de tejidos blandos sospechosas de sarcoma y las metástasis óseas de huesos largos con fractura patológica o inminente. Un solo error ante una masa profunda ('extirpar un supuesto lipoma sin resonancia') genera contaminación compartimental severa; y pasar por alto una lesión pertrocantérea con puntaje de Mirels alto expone al paciente a una fractura catastrófica que dispara mortalidad y morbilidad. En esta clase dominarás el abordaje de los sarcomas de partes blandas y la estrategia integral de la enfermedad ósea metastásica.",
                "secciones": [
                    {
                        "h": "1. Sarcomas de partes blandas (SPB): criterios de alarma, subtipos y trampa 'whoops'",
                        "rotulos": ["Regla >5 cm / profunda", "Liposarcoma y sinovial", "Cirugía 'whoops'"],
                        "puntos": [
                            "Aunque los tumores benignos de partes blandas (lipomas, gangliones, schwannomas) superan a los sarcomas en proporción de ~100:1, los sarcomas de partes blandas (SPB) suelen presentarse como masas INDOLORAS de crecimiento lento, lo que induce falsa tranquilidad y retrasos diagnósticos graves.",
                            "Criterios de alarma (guías NICE / ESMO) que exigen RM con gadolinio y referencia a centro de sarcomas ANTES de cualquier biopsia o cirugía: masa mayor de 5 cm (tamaño de una pelota de golf), masa PROFUNDA a la fascia muscular (sin importar su tamaño), masa en crecimiento progresivo o recurrencia tras una extirpación previa.",
                            "Los subtipos histológicos más frecuentes en extremidades del adulto son el sarcoma pleomórfico indiferenciado (UPS, antes histiocitoma fibroso maligno, típico del muslo en adultos mayores), el liposarcoma (subtipos bien diferenciado/tumor lipomatoso atípico con amplificación MDM2, mixoide con predilección por metástasis extrapulmonares en retroperitoneo/columna, y pleomórfico/desdiferenciado de alto grado) y el sarcoma sinovial (típico de adultos jóvenes de 15–40 años cerca de la rodilla/pie, a menudo doloroso, con calcificaciones en ~30 % y translocación diagnóstica t(X;18) SS18-SSX).",
                            "Otros subtipos relevantes por su patrón peculiar de diseminación: mientras la mayoría de los SPB metastatizan casi exclusivamente por vía hematógena al pulmón, existen excepciones que dan metástasis GANGLIONARES regionales ('SCARE': sarcoma sinovial, sarcoma de células claras, angiosarcoma, rabdomiosarcoma y sarcoma epitelioide), exigiendo exploración ganglionar clínica/imagenológica.",
                            "La 'escisión no planeada' o cirugía 'whoops' (resecar marginalmente un sarcoma creyendo que era un lipoma o hematoma sin RM ni biopsia previa) deja enfermedad residual micro o macroscópica en 35–60 % de los casos y obliga a una re-escisión amplia del lecho quirúrgico entero, frecuentemente requiriendo colgajos reconstructivos y radioterapia adicional.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-partes-blandas-mirels.svg",
                            "Criterios de alarma en sarcomas de partes blandas, manejo multimodal y tabla operativa de Mirels para metástasis óseas.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Tratamiento multimodal de los sarcomas de partes blandas: cirugía y radioterapia",
                        "rotulos": ["Resección R0 amplia", "RT preop vs postop", "Papel de quimioterapia"],
                        "puntos": [
                            "El pilar curativo de todo sarcoma de partes blandas localizado es la resección quirúrgica en bloque con margen amplio negativo (resección R0), preservando las estructuras neurovasculares mayores siempre que la fascia, el periostio o el epineuro constituyan una barrera anatómica intacta no infiltrada.",
                            "La radioterapia adyuvante combinada con cirugía conservadora de extremidad en SPB profundos, de alto grado o >5 cm eleva el control local a 85–95 %, igualando a la amputación en supervivencia global (ensayo clásico de Rosenberg del NCI).",
                            "Comparación clave de examen entre radioterapia PREOPERATORIA vs POSOPERATORIA (ensayo aleatorizado canadiense NCIC SR2 de O'Sullivan): la radioterapia PREOPERATORIA usa menor dosis (50 Gy) y campo más pequeño, produciendo mucha menor fibrosis crónica, edema y rigidez articular tardía, a cambio de duplicar las complicaciones agudas de cicatrización de la herida (~35 % vs ~17 %, especialmente en extremidad inferior); la radioterapia POSOPERATORIA usa mayor dosis (60–66 Gy) y campo más amplio, con menos dehiscencia inmediata pero mayor fibrosis permanente.",
                            "Para mitigar la dehiscencia de heridas tras radioterapia preoperatoria, los equipos de oncología ortopédica operan entre 3 y 6 semanas tras finalizar la radiación y utilizan tempranamente colgajos musculares o fasciocutáneos vascularizados no irradiados en defectos de muslo medial o pierna.",
                            "El papel de la quimioterapia sistémica en SPB localizados del adulto sigue siendo selectivo (tumores de alto grado >5–8 cm, subtipos quimiosensibles como sarcoma sinovial, liposarcoma mixoide de células redondas o pacientes de alto riesgo según nomograma Sarculator, con regímenes basados en antraciclinas + ifosfamida), a diferencia del rabdomiosarcoma pediátrico donde es obligatoria.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-biopsia.png",
                            "Respeto de planos fasciales y planificación del margen amplio en sarcomas de tejidos blandos de las extremidades.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "3. Enfermedad ósea metastásica: protocolo de estudio del primario desconocido ('workup')",
                        "rotulos": ["Los 5 grandes primarios", "Workup sistemático", "Regla de biopsia"],
                        "puntos": [
                            "Las metástasis óseas son al menos 25 a 40 veces más frecuentes que los tumores óseos malignos primarios en adultos mayores de 40 años. Los cinco carcinomas primarios responsables de >80 % de las metástasis esqueléticas son mama, próstata, pulmón, riñón y tiroides (además del mieloma múltiple).",
                            "Comportamiento radiográfico orientativo: las metástasis de próstata son clásicamente blásticas (osteoscleróticas); las de riñón y tiroides son puramente líticas, expansivas e intensamente hipervasculares; las de pulmón son predominantemente líticas (y las más frecuentes en acrometástasis de manos/pies); y las de mama suelen ser mixtas o líticas.",
                            "Ante un adulto >40 años con lesión ósea destructiva sin diagnóstico oncológico conocido ('primario desconocido'), el algoritmo diagnóstico estructurado de Rougraff identifica el origen en >85 % de los casos: 1) Historia clínica y exploración completa (mamas, tiroides, próstata, piel); 2) Laboratorios (BH, química, calcio, FA, VSG/PCR, PSA en hombres, electroforesis sérica/urinaria e inmunofijación/cadenas ligeras para mieloma); 3) TC contrastada de tórax, abdomen y pelvis (encuentra la gran mayoría de primarios pulmonares y renales); 4) Gammagrama óseo o PET-TC; y 5) Biopsia dirigida del sitio más accesible y seguro.",
                            "Incluso en un paciente con antecedente oncológico previo conocido que presenta una lesión ósea SOLITARIA después de un intervalo libre largo (>3–5 años), es obligatorio realizar biopsia antes de la fijación definitiva: hasta un 10–15 % resultan ser un segundo primario distinto o un sarcoma óseo primario.",
                            "El tratamiento sistémico modificador óseo (ácido zoledrónico IV o denosumab subcutáneo) reduce significativamente los eventos relacionados con el esqueleto (fracturas patológicas, compresión medular e hipercalcemia), vigilando siempre la salud dental previa para prevenir osteonecrosis mandibular y el calcio sérico para evitar hipocalcemia.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-partes-blandas-mirels.svg",
                            "Algoritmo diagnóstico del primario desconocido y cálculo clínico de los 4 dominios de Mirels.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "4. Predicción de fractura patológica inminente: criterios de Mirels y fijación profiláctica",
                        "rotulos": ["Escala de Mirels (4–12)", "Umbral >=9 puntos", "Ventaja profiláctica"],
                        "puntos": [
                            "La escala de Mirels (1989) cuantifica el riesgo de fractura patológica inminente en huesos largos mediante 4 variables, cada una puntuada de 1 a 3 (rango total 4 a 12 puntos): 1) Sitio anatómico: extremidad superior (1), extremidad inferior (2), región pertrocantérea/subtrocantérea femoral (3); 2) Dolor: leve (1), moderado (2), funcional con carga (3); 3) Apariencia radiográfica: blástica (1), mixta (2), lítica (3); y 4) Tamaño respecto al diámetro cortical: <1/3 (1), 1/3 a 2/3 (2), >2/3 (3).",
                            "Interpretación clínica de Mirels: <=7 puntos = riesgo bajo de fractura (<5 %), manejo no quirúrgico con radioterapia externa, bifosfonatos/denosumab y seguimiento; 8 puntos = zona limítrofe (~15 % riesgo), individualizar según dolor, actividad y respuesta esperada a radioterapia; >=9 puntos = riesgo elevado (>=33 % de fractura inminente), indicación formal de fijación quirúrgica profiláctica.",
                            "La fijación profiláctica ANTES de que ocurra la fractura consumada ofrece beneficios abrumadores: menor sangrado intraoperatorio, cirugía más corta y sencilla, menor tasa de complicaciones médicas, rehabilitación inmediata con carga completa y mejor supervivencia temprana frente a operar una fractura patológica ya desplazada.",
                            "Limitación conocida de Mirels: posee altísima sensibilidad (>90 %) pero baja especificidad (~35 %), tendiendo a sobreestimar el riesgo especialmente en extremidad superior; por ello se complementa modernamente con criterios de TC (destrucción cortical axial >30 mm o compromiso circunferencial >50 % del espesor cortical).",
                            "Metástasis de carcinoma de células renales y carcinoma de tiroides: aunque se encuentren en huesos largos (fémur proximal o húmero), recuerda SIEMPRE considerar embolización arterial selectiva 24–48 horas antes de curetear o resecar la lesión, ya que el sangrado intralesional puede superar varios litros en minutos.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-endoprotesis.png",
                            "Concepto de estabilización protésica o intramedular duradera en metástasis destructivas del fémur proximal.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "5. Principios quirúrgicos en metástasis de huesos largos: proteger todo el hueso y sobrevivir al paciente",
                        "rotulos": ["Sobrevivir al paciente", "Cuello/trocánter -> prótesis", "Radioterapia posoperatoria"],
                        "puntos": [
                            "Principio rector de la cirugía en enfermedad ósea metastásica: la reconstrucción debe permitir carga total INMEDIATA (el paciente oncológico no puede esperar 6 meses sin apoyar a que consolide un hueso irradiado) y debe ser mecánicamente duradera para 'sobrevivir al paciente' evitando reoperaciones.",
                            "Por región anatómica en el fémur: 1) Cabeza y cuello femoral (lesiones intracapsulares): la osteosíntesis con tornillos falla en >30–40 % por falta de consolidación biológica; el estándar es hemiartroplastia bipolar o artroplastia total cementada de vástago largo; 2) Región intertrocantérea/subtrocantérea masiva con pérdida ósea extensa: endoprótesis de fémur proximal (o clavo cefalomedular largo bloqueado si existe capital óseo suficiente en cuello/trocánter); 3) Diáfisis femoral: clavo intramedular cefalomedular largo que proteja TODO el fémur incluyendo el cuello femoral (evitando nuevas metástasis proximales).",
                            "En lesiones metafisarias extensas alrededor de rodilla, húmero proximal o pelvis (acetábulo con clasificación de Harrington), el curetaje + relleno con cemento PMMA + osteosíntesis con placa bloqueada (o copa cementada reforzada con tornillos hacia el ilíaco en técnica modificada de Harrington para el acetábulo) restituye soporte estructural inmediato.",
                            "Regla clave de seguridad con clavos largos fresados y cemento en pacientes con metástasis múltiples: alto riesgo de síndrome de embolia grasa y colapso hemodinámico (síndrome de implantación de cemento óseo); ventilar el canal medular, usar fresado lento con irrigación, hidratación adecuada y comunicación estrecha con anestesiología.",
                            "Casi toda fijación intramedular o curetaje + cemento en metástasis de huesos largos debe ir seguida de radioterapia externa posoperatoria (a las 2–3 semanas una vez cicatrizada la herida) abarcando todo el implante/compartimento para frenar la progresión tumoral local y evitar el aflojamiento mecánico.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-partes-blandas-mirels.svg",
                            "Selección de implante por segmento anatómico en fracturas patológicas e inminentes de huesos largos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Metástasis solitaria resecable (renal/tiroides) y criterios de no cirugía (cuidados paliativos)",
                        "rotulos": ["Metástasis solitaria renal", "Expectativa de vida", "Manejo paliativo ético"],
                        "puntos": [
                            "Excepción oncológica crucial en enfermedad metastásica: un paciente con una metástasis ósea SOLITARIA de carcinoma de células renales o tiroides (sin otras metástasis viscerales y con intervalo prolongado desde el tumor primario) debe tratarse como si fuera un sarcoma primario mediante RESECCIÓN AMPLIA EN BLOQUE y reconstrucción protésica, ya que esta conducta mejora la supervivencia global a 5 años hasta 30–40 % y evita recurrencias hemorrágicas locales.",
                            "La evaluación preoperatoria de la expectativa de vida es esencial (herramientas como PATHFx o puntuación de Katagiri): generalmente se requiere una expectativa mínima de 4–6 semanas para justificar fijación en extremidad inferior (para recuperar marcha o aliviar dolor severo en enfermería) y de 3–6 meses para reconstrucciones complejas pélvicas o protésicas mayores.",
                            "En pacientes terminales con expectativa de días o muy pocas semanas y fractura patológica de húmero o miembro inferior sin posibilidad de ambulación, el manejo paliativo no quirúrgico (órtesis funcional confortable, radioterapia paliativa de dosis única de 8 Gy para analgesia rápida y optimización opioide/cuidados paliativos) es más humano y ético que someterlos a una cirugía mayor con alta mortalidad perioperatoria.",
                            "En fracturas patológicas de húmero diafisario por metástasis, el clavo intramedular bloqueado o la placa con refuerzo de cemento permiten el uso inmediato de muletas o andadera si el paciente tiene lesiones simultáneas en miembros inferiores.",
                            "Nunca olvides la profilaxis tromboembólica extendida en el paciente oncológico ortopédico (alto riesgo basal de TVP/TEP por cáncer activo más cirugía de fémur/pelvis), generalmente con HBPM o anticoagulantes orales directos seleccionados por al menos 28–35 días.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-endoprotesis.png",
                            "Criterios de reconstrucción definitiva en metástasis solitarias resecables y lesiones periacetabulares o femorales proximales.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario", "Criterio / puntaje clave", "Estudio previo obligatorio", "Conducta de elección"],
                    "filas": [
                        ["Masa blanda >5 cm o profunda", "Criterios alarma NICE/ESMO", "RM con contraste + TC tórax", "Biopsia aguja gruesa + resección R0 + RT"],
                        ["Lesión femoral Mirels >=9", "Pertrocantérea + lítica + >2/3 + dolor", "Histología + estadificación", "Fijación profiláctica (clavo largo / prótesis)"],
                        ["Fractura cuello femoral metast.", "Falla alta de osteosíntesis", "Descartar sarcoma / embolizar renal", "Artroplastia cementada (hemi/ATC) + RT"],
                        ["Metástasis solitaria renal", "Única lesión, buen pronóstico", "Embolización 24–48 h previa", "Resección amplia en bloque + endoprótesis"],
                    ],
                },
                "banderas_rojas": [
                    "Masa de tejidos blandos >5 cm, profunda a la fascia o en crecimiento: PROHIBIDO extirparla como 'lipoma' sin RM y biopsia previa (cirugía 'whoops').",
                    "Lesión lítica pertrocantérea con dolor funcional al caminar (Mirels >=9): alto riesgo de fractura inminente catastrófica; programa fijación profiláctica.",
                    "Metástasis solitaria en un paciente con cáncer antiguo (>3–5 años) o primario desconocido: biopsia obligatoria antes de enclavar para no diseminar un sarcoma primario.",
                    "Lesión lítica expansiva en paciente con cáncer renal o tiroideo llevada a curetaje sin embolización previa: riesgo de sangrado masivo incoercible.",
                ],
                "perlas": [
                    "Toda masa >5 cm o profunda a la fascia es sarcoma hasta demostrar lo contrario con RM con contraste y biopsia con aguja gruesa.",
                    "RT preoperatoria en SPB = menos fibrosis tardía pero mayor dehiscencia de herida (~35 %); RT posoperatoria = menos dehiscencia pero mayor fibrosis permanente.",
                    "Mirels >=9 indica fijación profiláctica; recuerda los 4 dominios: sitio, dolor, tipo (blástica/mixta/lítica) y tamaño (<1/3, 1/3–2/3, >2/3).",
                    "En fractura patológica del cuello femoral, la osteosíntesis fracasa; realiza hemiartroplastia o ATC cementada para carga inmediata.",
                    "En metástasis solitaria resecable de carcinoma renal o tiroides, emboliza 24–48 h antes y reseca EN BLOQUE con márgenes amplios.",
                ],
            },
            "guion": {
                "entrada": "Si hay una clase de oncología ortopédica que vas a aplicar decenas de veces en tu carrera, aunque no te dediques a tumores, es esta. Cada semana llegan a consulta masas indoloras de partes blandas y pacientes oncológicos con dolor de muslo por metástasis óseas. Hoy vas a blindarte contra la cirugía 'whoops' y a calcular en segundos los criterios de Mirels para decidir cuándo fijar profilácticamente.",
                "puentes": [
                    "Arrancamos con los sarcomas de partes blandas: las reglas de alarma de cinco centímetros y profundidad fascial, los subtipos clave y cómo evitar el desastre de la extirpación no planeada.",
                    "Ahora comparamos el tratamiento multimodal de los sarcomas blandos, incluyendo el famoso dilema de radioterapia preoperatoria frente a posoperatoria.",
                    "Pasemos a la enfermedad ósea metastásica: cómo estudiar ordenadamente a un paciente mayor de 40 años con primario desconocido sin caer en errores.",
                    "Domina ahora la escala de Mirels punto por punto para identificar las fracturas inminentes antes de que el hueso se rompa.",
                    "Veremos cómo elegir el implante correcto por región anatómica bajo la regla de oro de carga inmediata y reconstrucción que sobreviva al paciente.",
                    "Cerramos con dos excepciones que marcan criterio superior: la resección en bloque de la metástasis renal solitaria y el manejo paliativo ético al final de la vida.",
                ],
                "cierre": "Recuerda estas tres llaves clínicas: nunca extirpes una masa profunda o mayor de 5 cm sin RM y biopsia, fija profilácticamente toda metástasis con Mirels mayor o igual a 9, y usa prótesis cementada en cuello femoral metastásico para permitir carga inmediata. Ponlo a prueba en el caso clínico.",
            },
            "guias": [
                {"t": "Mirels H. — Metastatic Disease in Long Bones: A Proposed Scoring System (CORR 1989)", "u": "https://pubmed.ncbi.nlm.nih.gov/2684463/"},
                {"t": "O'Sullivan et al. — Preoperative vs Postoperative Radiotherapy in Soft-Tissue Sarcoma (NCIC SR2, Lancet 2002)", "u": "https://pubmed.ncbi.nlm.nih.gov/12103287/"},
                {"t": "Rougraff et al. — Evaluation of Skeletal Metastases of Unknown Origin (JBJS Am 1993)", "u": "https://pubmed.ncbi.nlm.nih.gov/8408146/"},
                {"t": "ESMO-EURACAN-GENTURIS Clinical Practice Guidelines — Soft Tissue and Visceral Sarcomas (Ann Oncol 2021)", "u": "https://pubmed.ncbi.nlm.nih.gov/34303806/"},
            ],
            "tarjetas": [
                card("¿Qué características clínicas de una masa de tejidos blandos obligan a RM y referencia por sospecha de sarcoma?", "Tamaño >5 cm, localización PROFUNDA a la fascia muscular, crecimiento progresivo o recurrencia tras resección previa."),
                card("¿Qué translocación caracteriza al sarcoma sinovial y qué amplificación al liposarcoma bien diferenciado?", "Sarcoma sinovial: t(X;18) SS18-SSX; Liposarcoma bien diferenciado/atípico: amplificación de MDM2/CDK4."),
                card("¿Qué es una cirugía 'whoops' en sarcomas de partes blandas y cómo se corrige?", "Extirpación marginal no planeada de un sarcoma creyendo que era lesión benigna; obliga a re-escisión amplia del lecho completo +/- colgajo y RT."),
                card("¿Cuál es la diferencia principal entre radioterapia preoperatoria y posoperatoria en SPB (ensayo NCIC SR2)?", "Preop (50 Gy): mayor complicación aguda de herida (~35 %) pero menor fibrosis crónica; Postop (60–66 Gy): menos dehiscencia pero mayor fibrosis y rigidez tardía."),
                card("¿Qué sarcomas de partes blandas tienen riesgo significativo de metástasis ganglionares regionales ('SCARE')?", "Sarcoma Sinovial, Células claras, Angiosarcoma, Rabdomiosarcoma y sarcoma Epitelioide."),
                card("¿Cuáles son los 5 tumores primarios que causan >80 % de las metástasis óseas?", "Mama, próstata, pulmón, riñón y tiroides (además del mieloma múltiple)."),
                card("¿Qué incluye el estudio sistemático ('workup' de Rougraff) de una lesión ósea destructiva de primario desconocido en >40 años?", "Historia/exploración, BH/química/calcio/PSA/electroforesis con cadenas ligeras, TC tórax-abdomen-pelvis, gammagrama/PET y biopsia dirigida."),
                card("¿Cuáles son los 4 parámetros de la puntuación de Mirels (rango 4–12)?", "Sitio anatómico (1–3), dolor (1–3), apariencia radiográfica blástica/mixta/lítica (1–3) y tamaño cortical <1/3, 1/3–2/3, >2/3 (1–3)."),
                card("¿Qué puntuación de Mirels indica fijación profiláctica de un hueso largo?", ">=9 puntos (riesgo >=33 % de fractura inminente); <=7 puntos manejo no quirúrgico con radioterapia; 8 puntos valoración individual."),
                card("¿Cuál es el tratamiento quirúrgico de elección para una fractura patológica del cuello femoral por metástasis?", "Hemiartroplastia bipolar o artroplastia total de cadera cementada (la osteosíntesis con tornillos tiene altísima tasa de falla)."),
                card("¿Cómo debe tratarse una metástasis ósea SOLITARIA resecable de carcinoma renal o tiroides?", "Embolización arterial 24–48 h previas seguida de resección amplia en bloque (como sarcoma primario) y reconstrucción protésica."),
                card("¿Qué terapia adyuvante local debe seguir casi siempre a la fijación intramedular de una metástasis en hueso largo?", "Radioterapia externa posoperatoria una vez cicatrizada la herida (2–3 sem) abarcando todo el implante para frenar progresión tumoral."),
            ],
            "preguntas": [
                preg("Un hombre de 48 años acude por una masa indolora de 7 cm en la cara posterior del muslo que se endurece al contraer los isquiotibiales (profunda a la fascia). ¿Cuál es el siguiente paso correcto?", ["Solicitar RM con gadolinio de todo el muslo y referir a oncología ortopédica para biopsia planeada con aguja gruesa", "Resecar la masa en quirófano ambulatorio como supuesto lipoma profundo", "Drenar con aguja gruesa pensando en hematoma antiguo", "Observar 1 año porque no duele"], 0, "Una masa >5 cm y profunda a la fascia cumple dos criterios mayores de alarma de sarcoma; la cirugía no planeada ('whoops') está contraindicada."),
                preg("Según el ensayo aleatorizado NCIC SR2 (O'Sullivan), ¿cuál es la principal ventaja a largo plazo de la radioterapia PREOPERATORIA frente a la posoperatoria en sarcomas de partes blandas?", ["Menor fibrosis crónica, linfedema y rigidez articular tardía (aunque con mayor tasa de dehiscencia aguda de herida)", "Cero riesgo de infección de herida", "Elimina la necesidad de márgenes quirúrgicos negativos", "Sustituye completamente a la cirugía"], 0, "La RT preoperatoria usa 50 Gy en un volumen menor, logrando mejor función crónica a costa de mayor vigilancia de la herida."),
                preg("Calcula el puntaje de Mirels de una mujer con cáncer de mama y una lesión puramente lítica que ocupa >2/3 del diámetro de la región pertrocantérea del fémur, causando dolor intenso cada vez que apoya el pie:", ["12 puntos (fijación profiláctica claramente indicada)", "6 puntos (radioterapia solamente)", "8 puntos (zona limítrofe)", "10 puntos"], 0, "Pertrocantérea (3) + dolor funcional (3) + lítica (3) + tamaño >2/3 (3) = 12/12 puntos."),
                preg("Un paciente con cáncer de pulmón metastásico presenta fractura patológica desplazada del cuello femoral izquierdo (expectativa de vida estimada >6 meses). ¿Cuál es la reconstrucción más confiable?", ["Hemiartroplastia bipolar cementada o artroplastia total de cadera de vástago largo cementado", "Tornillos canulados percutáneos", "Placa deslizante de cadera (DHS) sola", "Tracción esquelética 8 semanas"], 0, "El hueso metastásico irradiado en cuello femoral no consolida con tornillos; la artroplastia cementada permite carga total inmediata y duradera."),
                preg("¿En qué paciente con enfermedad ósea metastásica está indicada una resección AMPLIA EN BLOQUE (igual que un sarcoma primario) con embolización arterial previa?", ["Metástasis ósea solitaria en fémur proximal de carcinoma de células renales sin metástasis viscerales y buen pronóstico", "Múltiples metástasis blásticas diseminadas de cáncer de próstata", "Paciente terminal con expectativa de 2 semanas y fractura humeral", "Mieloma múltiple difuso con lesión estable Mirels 6"], 0, "La resección en bloque de una metástasis renal solitaria mejora la supervivencia global y evita sangrado y recurrencia local."),
                preg("Un paciente de 62 años sin diagnóstico previo de cáncer consulta por dolor de cadera y radiografía con lesión lítica en el fémur proximal. Además de historia clínica, laboratorios con PSA y electroforesis de proteínas, ¿qué estudio tiene el mayor rendimiento para localizar el tumor primario oculto?", ["TC contrastada de tórax, abdomen y pelvis", "Ultrasonido de rodilla", "Electromiografía de miembros inferiores", "Radiografía de cráneo solamente"], 0, "Según el protocolo de Rougraff, la TC de tórax-abdomen-pelvis identifica la mayoría de los primarios ocultos (pulmón y riñón)."),
                preg("Un joven de 27 años presenta una masa dolorosa de 6 cm cerca de la rodilla con calcificaciones finas en la radiografía y translocación t(X;18) en la biopsia. ¿Cuál es el diagnóstico?", ["Sarcoma sinovial", "Liposarcoma bien diferenciado", "Fibroma no osificante", "Osteocondroma"], 0, "El sarcoma sinovial afecta adultos jóvenes en región yuxtaarticular, puede presentar calcificaciones en 30 % y porta la translocación diagnóstica t(X;18) SS18-SSX."),
                preg("Tras fijar una fractura patológica diafisaria de fémur por cáncer de mama con un clavo cefalomedular largo, ¿qué tratamiento adyuvante local se recomienda una vez cicatrizada la herida quirúrgica?", ["Radioterapia externa posoperatoria abarcando el compartimento/implante", "Retiro del clavo a las 6 semanas", "Ningún adyuvante porque el clavo erradica el tumor", "Amputación transfemoral preventiva"], 0, "La radioterapia posoperatoria controla el tumor residual dentro del canal fresado y previene progresión lítica y falla del implante."),
            ],
            "caso": {
                "titulo": "Lesión pertrocantérea lítica con fractura inminente en cáncer de mama",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Una mujer de 64 años con cáncer de mama metastásico estable (expectativa >2 años) acude por dolor severo en ingle derecha cada vez que apoya el peso al caminar. La radiografía AP muestra una lesión puramente lítica de 4.5 cm que compromete >2/3 del diámetro en la región pertrocantérea femoral sin fractura desplazada aún. La gammagrafía muestra otra lesión pequeña en la diáfisis media del mismo fémur. ¿Cuál es su puntuación de Mirels y qué conducta eliges?",
                        "opciones": [
                            {"t": "Mirels = 12/12 puntos; indicar fijación profiláctica temprana con clavo cefalomedular largo (protegiendo cuello y toda la diáfisis) o endoprótesis si el hueso proximal es insuficiente, seguida de radioterapia posoperatoria", "ok": True, "ir": "n2", "fb": "Decisión óptima: Mirels 12 indica fractura inminente; fijar profilácticamente protege todo el fémur con carga inmediata y evita la alta morbilidad de una fractura desplazada."},
                            {"t": "Mirels = 7/12; enviar a casa con radioterapia sola y apoyo libre sin cirugía", "ok": False, "ir": "n1", "fb": "Error de cálculo y alto riesgo: pertrocantérea (3) + dolor funcional (3) + lítica (3) + >2/3 (3) = 12 puntos; el hueso se fracturará antes de que la radioterapia recalcifique."},
                            {"t": "Colocar un clavo femoral corto que termine justo en medio de la diáfisis femoral", "ok": False, "ir": "n1", "fb": "Error biomecánico: un clavo corto crea un concentrador de estrés justo sobre la segunda lesión diafisaria; en metástasis siempre se protege TODO el hueso."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante el fresado del canal femoral para el clavo cefalomedular largo con cemento de refuerzo proximal, el anestesiólogo reporta caída brusca del CO2 espirado, desaturación y baja de TA. ¿Qué complicación está ocurriendo y qué medidas técnicas ayudan a prevenirla y manejarla?",
                        "opciones": [
                            {"t": "Síndrome de embolia grasa / implantación de cemento; suspender inmediatamente la presurización, aumentar FiO2 al 100 %, soporte vasopresor y en la prevención usar ventilación distal, lavado del canal y fresado lento", "ok": True, "ir": "fin", "fb": "Excelente reconocimiento y manejo en equipo: la descompresión del canal medular y el soporte hemodinámico inmediato salvan al paciente."},
                            {"t": "Choque séptico por osteomielitis; suspender la cirugía y dar antibióticos orales", "ok": False, "ir": "n2", "fb": "El cuadro agudo durante el fresado/cementación corresponde a embolización medular y síndrome de implantación de cemento, no a sepsis tardía."},
                            {"t": "Aumentar la presión de inyección del cemento para taponar los vasos rápidamente", "ok": False, "ir": "n2", "fb": "Fatal: aumentar la presión intramedular empuja aún más grasa, médula y monómero hacia la circulación pulmonar."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con soporte inmediato de anestesiología la paciente se estabiliza en minutos y completas el bloqueo distal del clavo cefalomedular largo. Deambula con carga asistida al día siguiente, recibe radioterapia de todo el fémur a las 3 semanas y mantiene independencia sin fractura.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Reconstrucción oncológica
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-onc-reconstruccion",
            "titulo": "Reconstrucción oncológica",
            "anio": "R3",
            "bloque": 4,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Endoprótesis tumorales modulares, aloinjertos masivos, artrodesis y criterios de amputación",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 18 años con osteosarcoma de tibia proximal requiere resección amplia de 14 cm incluyendo la inserción del tendón rotuliano. Al planear la reconstrucción con endoprótesis tumoral modular: ¿cuál es la complicación más frecuente que amenaza este sitio anatómico específico (clasificación de Henderson) y qué gesto reconstructivo obligatorio protege la prótesis y el mecanismo extensor?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Una vez garantizado el objetivo supremo de la cirugía oncológica —resecar el tumor con márgenes amplios negativos—, el cirujano enfrenta el desafío de reconstruir grandes defectos segmentarios óseos y articulares para devolver una extremidad estable, indolora y duradera. No existe una técnica universal perfecta: cada método (endoprótesis modulares, aloinjertos masivos, compuestos aloinjerto-prótesis, artrodesis, plastia de rotación y amputación funcional) tiene indicaciones precisas, fortalezas biomecánicas y modos característicos de falla que el residente de tercer año debe sopesar con rigor.",
                "secciones": [
                    {
                        "h": "1. Endoprótesis tumorales modulares y clasificación de fallas de Henderson",
                        "rotulos": ["Estándar periarticular", "Bisagra rotatoria", "Fallas Henderson 1–5"],
                        "puntos": [
                            "Las endoprótesis tumorales modulares (megaprótesis) constituyen el método reconstructivo más utilizado tras resecciones metafiso-epifisarias de fémur distal, tibia proximal, fémur proximal y húmero proximal, gracias a su disponibilidad inmediata en quirófano, ensamblaje adaptable al defecto exacto y capacidad de permitir carga precoz y movilidad articular temprana.",
                            "En la rodilla oncológica (fémur distal y tibia proximal), las endoprótesis emplean diseños de bisagra rotatoria (rotating hinge) que combinan estabilidad absoluta en varo-valgo y anteroposterior con rotación axial fisiológica que reduce drásticamente el estrés torsional sobre el vástago intramedular frente a las antiguas bisagras fijas.",
                            "La fijación al hueso remanente puede ser cementada (carga inmediata, ideal en ancianos, hueso irradiado o quimioterapia intensa) o no cementada con collar poroso de hidroxiapatita/metal trabecular para integración biológica extracortical ('osteointegración del collar') que sella el canal contra partículas de desgaste y reduce aflojamiento a largo plazo en jóvenes.",
                            "La clasificación de Henderson (ISOLS) estandariza los 5 modos de falla de las endoprótesis tumorales: Tipo 1 = falla de partes blandas (inestabilidad, dehiscencia, ruptura del mecanismo extensor); Tipo 2 = aflojamiento aséptico (común a largo plazo en jóvenes muy activos); Tipo 3 = falla estructural (rotura de vástago o fractura periprotésica); Tipo 4 = infección periprotésica (la complicación más devastadora, ~8–15 % global y hasta 15–25 % en tibia proximal o pelvis); y Tipo 5 = progresión o recurrencia tumoral local.",
                            "Para disminuir la alta tasa de infección en megaprótesis, se emplean de forma creciente recubrimientos antimicrobianos de plata iónica o yodo, profilaxis antibiótica cuidadosa y, de manera imprescindible en tibia proximal, cobertura sistemática con colgajo muscular rotacional del gastrocnemio medial.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-endoprotesis.png",
                            "Endoprótesis tumoral modular de fémur distal y reconstrucción biológica intercalar con injerto óseo masivo.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Reconstrucciones biológicas: aloinjertos masivos, APC y peroné vascularizado",
                        "rotulos": ["Aloinjerto intercalar", "Técnica de Capanna", "Compuesto APC"],
                        "puntos": [
                            "Cuando el tumor afecta la diáfisis respetando las articulaciones y las fisis (por ejemplo, sarcoma de Ewing diafisario o adamantinoma tibial), la reconstrucción biológica intercalar preserva las articulaciones nativas del paciente y ofrece durabilidad de por vida una vez consolidada.",
                            "Las tres opciones biológicas intercalares principales son: 1) Aloinjerto óseo estructural masivo fijado con placas bloqueadas de gran longitud (excelente ajuste anatómico, pero tasa combinada de 30–50 % de pseudoartrosis en las uniones, fractura tardía del aloinjerto o infección); 2) Autoinjerto de peroné vascularizado libre (excelente potencial de consolidación e hipertrofia biológica bajo carga, pero frágil inicialmente); y 3) Técnica combinada de Capanna (aloinjerto masivo acanalado que da resistencia mecánica inmediata con un peroné vascularizado intramedular que aporta biología y consolidación rápida, considerada el estándar en defectos tibiales/femorales grandes de jóvenes).",
                            "En casos seleccionados donde se cuenta con equipo específico (frecuente en Japón y Latinoamérica en bancos con recursos limitados), el autoinjerto extracorpóreo reciclado (hueso tumoral del propio paciente esterilizado fuera del cuerpo mediante irradiación extracorpórea, nitrógeno líquido o pasteurización y reimplantado) ofrece ajuste anatómico perfecto, siempre que el hueso no presente destrucción lítica severa ni impida evaluar la necrosis histológica.",
                            "El compuesto aloinjerto-prótesis (APC: allograft-prosthesis composite) combina un aloinjerto estructural osteoarticular o metafisario con una prótesis articular cementada dentro del aloinjerto y fijada al hueso huésped; su mayor ventaja frente a la endoprótesis metálica pura es restaurar capital óseo y permitir una reinserción biológica sólida de tendones críticos (glúteo medio en fémur proximal, tendón rotuliano en tibia proximal y manguito rotador/deltoides en húmero proximal).",
                            "Regla de consolidación de aloinjertos: las uniones metafisarias (hueso esponjoso) consolidan mucho mejor que las diafisarias (hueso cortical); se deben evitar perforaciones innecesarias del aloinjerto, lograr compresión absoluta con osteotomía en escalón ('step-cut') y proteger la carga progresiva hasta ver puente óseo en TC.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-reconstruccion-salvamento.svg",
                            "Comparativa biomecánica y clínica de endoprótesis modulares, aloinjertos, APC, plastia de rotación y amputación.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Desafíos anatómicos específicos: tibia proximal, húmero proximal y pelvis",
                        "rotulos": ["Gastrocnemio en tibia", "Hombro: reversa vs espaciador", "Hemipelvectomía interna"],
                        "puntos": [
                            "La tibia proximal es clásicamente el sitio periarticular con mayor tasa de complicaciones reconstructivas debido a dos factores: escasa cobertura subcutánea anterior y necesidad de resecar la tuberosidad tibial (inserción del tendón rotuliano). Solución estándar obligatoria: reconstrucción del aparato extensor suturando el tendón rotuliano a la prótesis/malla sintética (o aloinjerto APC) Y rotación sistemática del colgajo muscular del GASTROCNEMIO MEDIAL por delante de la prótesis para dar cobertura vascularizada, reducir infección y reforzar el mecanismo extensor.",
                            "En el húmero proximal, la resección suele sacrificar el manguito rotador y a veces el nervio axilar/deltoides. Si el nervio axilar y el deltoides están intactos, un compuesto APC con prótesis reversa de hombro logra elevación activa funcional (>90°–110°); si se sacrificó el nervio axilar, la endoprótesis modular o un espaciador actúan principalmente como estabilizadores pasivos para preservar función excelente de codo y mano (alternativa: artrodesis escapulohumeral en trabajadores manuales jóvenes o técnica de clavícula pro-húmero en niños).",
                            "Las resecciones pélvicas (clasificación de Enneking-Dunham: Tipo I ala ilíaca, Tipo II región periacetabular, Tipo III anillo anterior isquiopúbico, Tipo IV sacro) representan el reto técnico supremo de la especialidad, con tasas de infección y complicaciones de 30–50 %.",
                            "En resecciones pélvicas tipo I (ala ilíaca) o tipo III (ramas púbicas) sin afección acetabular, a menudo NO se requiere reconstrucción protésica compleja (excelente función conservando la cadera nativa). En cambio, en resecciones tipo II (periacetabulares), las opciones actuales incluyen prótesis en 'cono de helado' (ice-cream cone) ancladas al ilíaco remanente, implantes impresos en 3D a medida de titanio poroso, artrodesis iliofemoral o cadera colgante ('flail hip' / transposición de cadera) cuando se busca evitar material protésico masivo.",
                            "La artrodesis de rodilla (con clavo intramedular largo modular o injerto vascularizado) sigue siendo una excelente reconstrucción duradera sin aflojamiento mecánico para pacientes jóvenes con trabajo físico pesado o tras infección refractaria de endoprótesis tumoral.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-endoprotesis.png",
                            "Principios de fijación intramedular, protección de cobertura de partes blandas y reconstrucción del mecanismo extensor.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Reconstrucción oncológica en el niño en crecimiento: prótesis expandibles y plastia de rotación",
                        "rotulos": ["Discrepancia de longitud", "Prótesis magnética", "Plastia de Van Ness"],
                        "puntos": [
                            "El fémur distal aporta ~70 % del crecimiento longitudinal del fémur (~9–10 mm/año) y la tibia proximal ~55 % del crecimiento tibial (~6 mm/año); por ello, resecar una fisis alrededor de la rodilla en un niño menor de 10–12 años genera una discrepancia proyectada severa de 5 a 12 cm al llegar a la madurez.",
                            "Si la discrepancia proyectada es <2–3 cm, se maneja con plantilla/alza o epifisiodesis contralateral oportuna; entre 3 y 6–8 cm en niños con hueso suficiente para alojar vástagos, las endoprótesis EXPANDIBLES no invasivas (accionadas externamente mediante campo electromagnético en consulta sin anestesia) permiten alargar la extremidad 3–5 mm por sesión acompañando el crecimiento, aunque conllevan altas tasas de revisión a largo plazo al llegar a la adultez.",
                            "La plastia de rotación de Van Ness (Borggreve-Van Ness) es una reconstrucción biológica magistral para niños muy pequeños (<8–10 años) con sarcomas de fémur distal o tibia proximal (y también excelente salvamento tras falla séptica de endoprótesis): se reseca en bloque el tumor alrededor de la rodilla preservando el nervio ciático, se rota la pierna distal 180° y se fija la tibia al fémur proximal, de modo que el tobillo y el pie (ahora mirando hacia atrás a la altura de la rodilla contralateral) funcionan activamente como una nueva articulación de rodilla dentro de una prótesis externa debajo de la rodilla.",
                            "Aunque su aspecto estético exige preparación psicológica cuidadosa previa con el niño y sus padres (incluyendo mostrar videos de otros niños practicando deportes), la plastia de rotación ofrece la función deportiva más alta, menor gasto energético al caminar, ausencia de dolor fantasma y cero recambios de implantes internos de por vida.",
                            "En pacientes pediátricos muy pequeños con resecciones transepifisarias (salvando la epífisis cuando el tumor no cruza la fisis en la RM), el salvamento fisario con técnica de Capanna o aloinjerto intercalar permite conservar la rodilla nativa.",
                        ],
                        "figura": fig_svg(
                            "r3-onc-reconstruccion-salvamento.svg",
                            "Opciones reconstructivas en el esqueleto inmaduro: endoprótesis expandibles no invasivas y plastia de rotación de Van Ness.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Criterios actuales de amputación oncológica y principios del muñón funcional",
                        "rotulos": ["Indicaciones actuales", "Sobrevida prioritaria", "Manejo del nervio (TMR)"],
                        "puntos": [
                            "La amputación primaria (actualmente ~10–15 % de los sarcomas de extremidades) NO debe considerarse un 'fracaso' del cirujano, sino una operación curativa y funcionalmente excelente cuando el salvamento comprometería los márgenes oncológicos o dejaría una extremidad insensible, rígida o dolorosa.",
                            "Las indicaciones actuales de amputación oncológica incluyen: 1) Imposibilidad de obtener márgenes amplios negativos sin sacrificar paquetes neurovasculares mayores irremplazables (invasión extensa de nervio ciático o plexo braquial); 2) Infección grave o falla reconstructiva múltiple irreconstructible; 3) Contaminación compartimental masiva tras biopsia/fractura patológica mal manejada sin respuesta a neoadyuvancia; 4) Cobertura cutánea inviable incluso con colgajos libres; y 5) Preferencia informada del paciente por máxima durabilidad física con prótesis moderna.",
                            "Principios técnicos para construir un muñón funcional de alta calidad: conservar la máxima longitud ósea oncológicamente segura, realizar miodesis muscular estable (por ejemplo, miodesis del aductor mayor en amputación transfemoral para impedir abducción y flexión del muñón por el iliopsoas), biselar bordes óseos y colocar cicatrices fuera de zonas de apoyo.",
                            "El manejo moderno de los troncos nerviosos seccionados ha evolucionado más allá de la simple tracción y corte: la reinervación muscular dirigida (TMR, Targeted Muscle Reinnervation) y la interfaz regenerativa de nervio periférico (RPNI) reducen drásticamente la incidencia de neuromas dolorosos y dolor de miembro fantasma, además de mejorar el control mioeléctrico en prótesis de extremidad superior.",
                            "Los estudios de calidad de vida (escala MSTS y TESS) muestran que, en resecciones complejas de pie/tobillo o tibia distal con pérdida de sensibilidad plantar, una amputación transtibial bien ejecutada ofrece a menudo mejor función deportiva y menos reoperaciones que un salvamento forzado.",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-endoprotesis.png",
                            "Comparación de criterios entre preservación de extremidad y amputación oncológica con control de márgenes.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Manejo de infecciones en megaprótesis y rehabilitación oncológica",
                        "rotulos": ["Infección Henderson 4", "Recambio en 2 tiempos", "Escala funcional MSTS"],
                        "puntos": [
                            "La infección periprotésica de una endoprótesis tumoral (Henderson tipo 4) es una complicación temible porque estos pacientes presentan inmunosupresión por quimioterapia, grandes espacios muertos, tiempos quirúrgicos prolongados y tejidos frecuentemente irradiados.",
                            "El estándar terapéutico en infección crónica establecida de megaprótesis es el recambio en dos tiempos: retiro completo de todos los componentes metálicos y cemento, desbridamiento radical, colocación de un espaciador artesanal de cemento cargado con antibióticos termoestables (vancomicina + tobramicina) montado sobre un clavo o varilla de soporte, terapia antimicrobiana IV dirigida durante 6 semanas y reimplante solo tras normalización clínica y de PCR/VSG.",
                            "Un procedimiento DAIR (lavado + recambio de componentes modulares de polietileno/bujes reteniendo los vástagos) solo tiene éxito razonable en infecciones agudas (<3–4 semanas) por gérmenes sensibles, sin fístula y con cobertura muscular sana.",
                            "Los resultados funcionales tras cirugía oncológica reconstructiva se miden sistemáticamente con la escala MSTS (Musculoskeletal Tumor Society, 0–30 puntos o porcentaje: dolor, función, aceptación emocional más tres ítems específicos de extremidad inferior o superior) y la escala TESS (Toronto Extremity Salvage Score).",
                            "La rehabilitación comienza desde el preoperatorio ('prehabilitación') e incluye movilización temprana controlada (recordando inmovilizar en extensión 4–6 semanas tras reconstrucción del tendón rotuliano en tibia proximal para proteger su cicatrización antes de iniciar flexión progresiva).",
                        ],
                        "figura": fig_svg(
                            "r3-onc-reconstruccion-salvamento.svg",
                            "Algoritmo de manejo de complicaciones de endoprótesis tumorales y evaluación funcional MSTS.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Reconstrucción", "Indicación óptima", "Ventaja principal", "Complicación dominante"],
                    "filas": [
                        ["Endoprótesis modular", "Resecciones periarticulares adulto", "Carga y función inmediatas", "Infección (Henderson 4) y aflojamiento"],
                        ["Aloinjerto + Capanna", "Resección diafisaria intercalar", "Preserva articulaciones nativas", "Pseudoartrosis de unión / fractura injerto"],
                        ["Compuesto APC", "Tibia/húmero/fémur prox. joven", "Reinserción biológica tendinosa", "Infección / reabsorción de aloinjerto"],
                        ["Plastia de Van Ness", "Niño <8–10 a (rodilla) o salvamento", "Máxima función deportiva, sin recambios", "Aceptación cosmética / rotación vascular"],
                    ],
                },
                "banderas_rojas": [
                    "Comprometer los márgenes oncológicos (resección marginal o intralesional) para 'salvar' una articulación o un nervio: eleva la recurrencia local y pone en peligro la vida del paciente.",
                    "Colocar una endoprótesis de tibia proximal sin colgajo muscular de gastrocnemio medial: riesgo altísimo de necrosis cutánea, exposición protésica e infección refractaria.",
                    "Movilizar activamente en flexión precoz una reconstrucción del mecanismo extensor en tibia proximal durante las primeras 4–6 semanas: provoca ruptura y retraso extensor severo.",
                    "Fiebre, eritema o fístula sobre una megaprótesis: derivar a protocolo de infección periprotésica oncológica sin iniciar antibióticos orales empíricos ciegos.",
                ],
                "perlas": [
                    "Clasificación de fallas de endoprótesis de Henderson: 1 partes blandas, 2 aflojamiento aséptico, 3 estructural, 4 infección, 5 recurrencia tumoral.",
                    "En tibia proximal el colgajo de gastrocnemio medial es prácticamente obligatorio: cubre la prótesis y refuerza la inserción del tendón rotuliano.",
                    "Técnica de Capanna = aloinjerto estructural masivo + peroné vascularizado intramedular (resistencia inmediata + biología de consolidación).",
                    "Plastia de rotación de Van Ness: rota 180° la pierna preservando el ciático para que el tobillo actúe como rodilla funcional de por vida en niños pequeños.",
                    "En amputación transfemoral, la miodesis del aductor mayor evita la deformidad en abducción-flexión del muñón y mejora la marcha protésica.",
                ],
            },
            "guion": {
                "entrada": "Una vez que logras resecar un sarcoma con márgenes amplios negativos, empieza la segunda mitad de la cirugía: devolver al paciente una extremidad que le permita caminar, trabajar y vivir con dignidad. Hoy vamos a recorrer el arsenal completo de la reconstrucción oncológica, desde las endoprótesis modulares y la técnica de Capanna hasta la plastia de rotación de Van Ness y los criterios modernos de amputación.",
                "puentes": [
                    "Comenzamos con el caballo de batalla de las resecciones periarticulares: las endoprótesis tumorales modulares y los cinco modos de falla de Henderson.",
                    "Pasemos ahora a las reconstrucciones biológicas intercalares y los compuestos aloinjerto-prótesis cuando queremos conservar articulaciones o reinsertar tendones clave.",
                    "Analicemos los tres territorios anatómicos más exigentes: la tibia proximal con el colgajo de gastrocnemio, el húmero proximal y las hemipelvectomías internas.",
                    "Veamos cómo resolvemos el crecimiento pendiente en el niño mediante prótesis expandibles magnéticas y la ingeniosa plastia de rotación de Van Ness.",
                    "Revisemos cuándo la amputación es la mejor decisión oncológica y funcional, junto con técnicas modernas como la reinervación muscular dirigida.",
                    "Cerramos con el manejo de la complicación más temida —la infección de una megaprótesis— y los principios de rehabilitación y evaluación funcional MSTS.",
                ],
                "cierre": "Lleva siempre esta jerarquía en tu mente: primero la supervivencia oncológica con márgenes limpios, segundo la función real del paciente y tercero la durabilidad del método reconstructivo. Ponlo a prueba ahora con el caso clínico y las preguntas.",
            },
            "guias": [
                {"t": "Henderson et al. — Classification of Failure of Limb Salvage After Reconstructive Surgery (JBJS Am 2011 / Bone Joint J 2014)", "u": "https://pubmed.ncbi.nlm.nih.gov/25362075/"},
                {"t": "Capanna et al. — Biological Reconstruction After Intercalary Resection of Long Bones (CORR 2007)", "u": "https://pubmed.ncbi.nlm.nih.gov/17415014/"},
                {"t": "Enneking et al. — A System for the Functional Evaluation of Reconstructive Procedures (MSTS, CORR 1993)", "u": "https://pubmed.ncbi.nlm.nih.gov/8425352/"},
                {"t": "AAOS / OrthoInfo — Limb Salvage Surgery and Rotationplasty", "u": "https://orthoinfo.aaos.org/en/treatment/limb-salvage-surgery/"},
            ],
            "tarjetas": [
                card("¿Cuáles son los 5 modos de falla de endoprótesis tumorales según la clasificación de Henderson?", "Tipo 1: partes blandas; Tipo 2: aflojamiento aséptico; Tipo 3: falla estructural; Tipo 4: infección; Tipo 5: progresión/recurrencia tumoral."),
                card("¿Qué colgajo muscular es prácticamente obligatorio en reconstrucciones oncológicas de tibia proximal y por qué?", "Colgajo rotacional del gastrocnemio medial: proporciona cobertura vascularizada a la prótesis, reduce la infección y refuerza el aparato extensor."),
                card("¿Qué diseño de rodilla protésica se usa en endoprótesis tumorales de fémur distal y tibia proximal?", "Bisagra rotatoria ('rotating hinge'), que da estabilidad absoluta mientras permite rotación axial para reducir estrés de aflojamiento."),
                card("¿En qué consiste la técnica reconstructiva de Capanna para defectos diafisarios intercalares?", "Combinación de un aloinjerto óseo estructural masivo (soporte mecánico inmediato) con un autoinjerto de peroné vascularizado intramedular (consolidación biológica)."),
                card("¿Qué ventaja ofrece un compuesto aloinjerto-prótesis (APC) frente a una endoprótesis metálica pura?", "Restaura capital óseo y permite reinserción biológica sólida de tendones críticos (glúteo medio, tendón rotuliano, manguito rotador)."),
                card("¿Cuáles son los cuatro tipos de resección pélvica en la clasificación de Enneking-Dunham?", "Tipo I: ala ilíaca; Tipo II: periacetabular; Tipo III: ramas isquiopúbicas (anillo anterior); Tipo IV: sacro."),
                card("¿En qué consiste la plastia de rotación de Van Ness y para quién es ideal?", "Resección en bloque de rodilla preservando el nervio ciático, rotación de 180° de la pierna y fijación tibia-fémur para que el tobillo funcione como rodilla; ideal en niños <8–10 años."),
                card("¿Por qué el fémur distal produce tanta discrepancia de longitud al resecarse en niños pequeños?", "Porque la fisis femoral distal aporta ~70 % del crecimiento del fémur (~9–10 mm/año)."),
                card("¿Cuál es la indicación principal de las endoprótesis expandibles electromagnéticas?", "Niños en crecimiento con discrepancia proyectada de 3–8 cm para alargar de forma no invasiva en consulta sin cirugías repetidas."),
                card("¿Qué músculo debe reinsertarse mediante miodesis en una amputación transfemoral y por qué?", "El aductor mayor, para contrarrestar la acción abductora/flexora del iliopsoas y los glúteos y preservar un muñón alineado para caminar."),
                card("¿Qué son las técnicas TMR y RPNI durante una amputación oncológica?", "Reinervación muscular dirigida (TMR) e interfaz regenerativa de nervio periférico (RPNI), que previenen neuromas dolorosos y dolor fantasma."),
                card("¿Cuál es el protocolo estándar para una infección crónica establecida (Henderson tipo 4) de una megaprótesis?", "Recambio en dos tiempos: retiro completo, desbridamiento radical, espaciador con antibióticos, 6 semanas de ATB IV dirigido y reimplante al normalizar reactantes."),
            ],
            "preguntas": [
                preg("Según la clasificación de Henderson de fallas en cirugía de salvamento de extremidades, ¿a qué tipo corresponde la infección periprotésica de una endoprótesis tumoral?", ["Tipo 4", "Tipo 1", "Tipo 2", "Tipo 5"], 0, "Henderson: 1 partes blandas, 2 aflojamiento aséptico, 3 falla estructural, 4 infección, 5 progresión tumoral."),
                preg("Un paciente de 18 años recibe resección amplia de tibia proximal por osteosarcoma y reconstrucción con endoprótesis tumoral. ¿Qué gesto quirúrgico adicional reduce significativamente la infección y mejora la función extensora?", ["Rotación de un colgajo muscular del gastrocnemio medial cubriendo la prótesis y reforzando la sutura del tendón rotuliano", "Cierre directo de piel bajo tensión sin colgajo", "Resección completa del músculo cuádriceps", "Movilización en flexión de 120° desde el día 1"], 0, "El colgajo de gastrocnemio medial aporta cobertura vascularizada vital en la tibia proximal subcutánea y fortalece el aparato extensor."),
                preg("Un adolescente de 15 años con sarcoma de Ewing estrictamente diafisario del fémur (articulaciones de cadera y rodilla intactas) requiere resección intercalar de 16 cm. ¿Qué reconstrucción biológica combina resistencia mecánica inmediata con alto potencial de consolidación?", ["Técnica de Capanna (aloinjerto masivo estructural + autoinjerto de peroné vascularizado intramedular)", "Endoprótesis total de fémur sacrificando cadera y rodilla", "Artrodesis de rodilla", "Clavo elástico de titanio sin injerto"], 0, "La técnica de Capanna preserva ambas articulaciones nativas uniendo soporte mecánico del aloinjerto con osteogénesis del peroné vascularizado."),
                preg("¿Qué reconstrucción ofrece la mayor capacidad deportiva, ausencia de dolor fantasma y cero necesidad de recambios protésicos internos en un niño de 6 años con osteosarcoma de fémur distal?", ["Plastia de rotación de Van Ness preservando el nervio ciático", "Endoprótesis fija de adulto", "Aloinjerto osteoarticular sin fijación", "Curetaje simple + cemento"], 0, "En niños <8–10 años la plastia de rotación evita discrepancias extremas y múltiples revisiones de prótesis expandibles, con excelente función."),
                preg("¿Cuál de las siguientes situaciones constituye una indicación formal de amputación oncológica primaria en lugar de salvamento?", ["Invasión circunferencial extensa del paquete neurovascular principal (nervio ciático + vasos poplíteos) donde no pueden lograrse márgenes libres sin dejar una pierna inviable", "Tumor metafisario de fémur distal estadio IIB con vasos libres", "Necesidad de resecar 12 cm de diáfisis humeral con nervio radial preservable", "Edad del paciente de 16 años"], 0, "La incapacidad de lograr márgenes negativos o de preservar función/viabilidad neurovascular sigue siendo la indicación primaria de amputación."),
                preg("En la clasificación de Enneking-Dunham de resecciones pélvicas, ¿qué tipo involucra la región periacetabular y representa el mayor desafío reconstructivo?", ["Tipo II", "Tipo I", "Tipo III", "Tipo IV"], 0, "Tipo I = ala ilíaca; Tipo II = región periacetabular; Tipo III = anillo anterior (ramas púbicas); Tipo IV = sacro."),
                preg("En un paciente de 42 años con osteosarcoma de húmero proximal donde el nervio axilar y el músculo deltoides se conservan intactos tras resección amplia, ¿qué reconstrucción logra la mejor elevación activa del brazo?", ["Compuesto aloinjerto-prótesis (APC) con prótesis reversa de hombro", "Artroplastia de resección sin implante", "Resección del nervio axilar profiláctica", "Amputación interescapulotorácica"], 0, "Con deltoides y nervio axilar intactos, una prótesis reversa (idealmente APC) permite elevación activa funcional de 90°–110°."),
                preg("Durante una amputación transfemoral oncológica, ¿por qué se realiza la miodesis del músculo aductor mayor al extremo distal del fémur?", ["Para equilibrar la fuerza abductora y evitar que el muñón quede en abducción y flexión fijas, mejorando la eficiencia de la marcha con prótesis", "Para acortar intencionalmente el muñón", "Para facilitar la extracción de la arteria femoral", "Para evitar la necesidad de prótesis externa"], 0, "La pérdida de la inserción distal del aductor mayor sin miodesis deja sin oposición a los abductores y flexores de cadera."),
            ],
            "caso": {
                "titulo": "Reconstrucción de tibia proximal tras osteosarcoma en un joven de 18 años",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un joven de 18 años con osteosarcoma de tibia proximal derecha completó quimioterapia MAP con buena respuesta clínica. La RM confirma tumor metafiso-epifisario de 13 cm con vasos poplíteos y nervio tibial posteriores libres de invasión, pero será necesario resecar la tuberosidad tibial y la inserción del tendón rotuliano. ¿Cuál es el plan reconstructivo de salvamento más seguro y estándar?",
                        "opciones": [
                            {"t": "Resección amplia + endoprótesis tumoral modular de bisagra rotatoria (o APC) + reinserción del tendón rotuliano + colgajo muscular rotacional del gastrocnemio medial cubriendo todo el frente protésico", "ok": True, "ir": "n2", "fb": "Estándar de oro en tibia proximal: la bisagra rotatoria da estabilidad y el colgajo de gastrocnemio medial protege la herida contra necrosis/infección y refuerza el aparato extensor."},
                            {"t": "Resección amplia + endoprótesis modular y cierre directo de la piel sobre el metal sin movilizar músculos para acortar el tiempo quirúrgico", "ok": False, "ir": "n1", "fb": "Error clásico de tibia proximal: sin colgajo de gastrocnemio medial la necrosis cutánea y la infección periprotésica (Henderson tipo 4) superan el 25–35 %."},
                            {"t": "Curetaje intralesional preservando la tuberosidad tibial para evitar reconstruir el tendón rotuliano", "ok": False, "ir": "n1", "fb": "Inaceptable oncológicamente: nunca se sacrifican los márgenes amplios en un osteosarcoma para facilitar la reconstrucción."},
                        ],
                    },
                    "n2": {
                        "texto": "La cirugía transcurre con márgenes amplios negativos y excelente vitalidad del colgajo de gastrocnemio. ¿Cuál es el protocolo correcto de rehabilitación del aparato extensor durante las primeras 6 semanas?",
                        "opciones": [
                            {"t": "Mantener la rodilla inmovilizada en extensión completa con rodillera articulada bloqueada durante 4–6 semanas (permitiendo marcha con apoyo protegido) antes de iniciar flexión progresiva gradual", "ok": True, "ir": "fin", "fb": "Exacto: proteger la cicatrización biológica del tendón rotuliano y el colgajo en extensión durante 4–6 semanas evita el desgarro precoz y el retraso extensor severo."},
                            {"t": "Iniciar flexión activa y pasiva forzada hasta 110° desde el segundo día posoperatorio igual que en una ATR primaria", "ok": False, "ir": "n2", "fb": "Error grave: la flexión precoz arranca la reinserción del tendón rotuliano del metal/malla antes de su cicatrización fibrosa."},
                            {"t": "Prohibir cualquier apoyo y dejar yeso pelvipédico durante 6 meses", "ok": False, "ir": "n2", "fb": "Excesivo e innecesario: la endoprótesis cementada/modular permite carga protegida temprana en extensión."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras 6 semanas de protección en extensión y fisioterapia progresiva, el paciente logra 0°–110° de arco de movilidad con retraso extensor <5°, cicatrización sin complicaciones (MSTS 87 %) y completa su quimioterapia adyuvante libre de enfermedad.",
                    },
                },
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r3_block(4, lessons)
    print("OK: tyo-r3-b4.json guardado (5 temas + pósteres SVG + lote en tyo.json).")


if __name__ == "__main__":
    main()
