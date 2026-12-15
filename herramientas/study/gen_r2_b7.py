"""Generador de TyO R2 Bloque 7: Columna Básica, Metabolismo Óseo y Gestión del R2.
Produce apps/study/galeria/tyo-r2-b7.json, 6 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema en un solo paso).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r2_helpers import card, fig_png, fig_svg, preg, save_r2_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r2-col-exploracion",
        "Evaluación neurológica e imagenológica de la columna vertebral",
        "Miotomas clave · Motoneurona superior vs inferior · Cauda equina · Balance espinopélvico",
        [
            ("Miotomas Clave", "C5 Deltoides · C6 Ext. muñeca · C7 Tríceps · C8 Flex. dedos · T1 Interóseos", "L2 Iliopsoas · L3 Cuádriceps · L4 Tibial anterior (rotuliano) · L5 EHL · S1 Gastrocnemio (aquíleo). La hernia discal posterolateral L4-L5 comprime la raíz L5 que desciende."),
            ("MNS vs MNI", "Mielopatía (MNS): Hoffmann, Babinski, clonus, marcha atáxica, mJOA", "Radiculopatía (MNI): debilidad focal, hiporreflexia, Spurling (cervical) o Lasègue/cruzado (lumbar). Más del 30-60% de adultos sanos tienen protrusiones en RM: correlacionar siempre con clínica."),
            ("Cauda Equina", "Anestesia en silla de montar + retención urinaria + ciática bilateral", "EMERGENCIA QUIRÚRGICA (<24-48 h): resonancia magnética urgente y descompresión inmediata antes de que la retención progrese a incontinencia por rebosamiento irreversible."),
            ("Balance e Imagen", "Incidencia pélvica (PI) = PT + SS · PI-LL ideal <10° · SVA <5 cm", "Espondilolistesis de Meyerding (I-V, 25% por grado). Cambios de Modic en RM: I edema/inflamación, II graso, III esclerosis. Banderas rojas: cáncer, fiebre/discitis, trauma, déficit progresivo."),
        ],
        nota="Nunca operes una resonancia magnética: opera únicamente el cuadro clínico que coincide exactamente con el nivel anatómico.",
    )
    write_clinical_svg(
        "r2-col-trauma-asia",
        "Trauma raquimedular inicial: ASIA, shocks, PAM >=85 y TLICS",
        "Shock neurogénico vs medular · Síndromes incompletos · Descompresión temprana (<24 h)",
        [
            ("Dos Shocks Distintos", "Neurogénico: hipotensión + BRADICARDIA + piel tibia (lesión >=T6)", "Medular ('spinal shock'): arreflexia transitoria distal. Termina al regresar el reflejo bulbocavernoso (24-72 h). NO se puede declarar ASIA A completa hasta que vuelva el bulbocavernoso."),
            ("Escala ASIA (A-E)", "A: Completa (sin preservación sacra S4-S5) · B: Sensitiva · C/D: Motora · E: Normal", "Síndromes incompletos: Cordón Central (#1, hiperextensión en ancianos, MMSS > MMII); Anterior (peor pronóstico, columnas posteriores intactas); Brown-Séquard (mejor pronóstico)."),
            ("Manejo Médico UCI", "PAM >=85-90 mmHg x 5-7 días (norepinefrina) · NO esteroides de rutina", "La metilprednisolona a altas dosis (NASCIS) ya NO es estándar por alto riesgo de sepsis, neumonía y sangrado digestivo. Descompresión quirúrgica precoz (<24 h, estudio STASCIS) mejora pronóstico."),
            ("Clasificación TLICS", "Morfología (1-4) + Complejo ligamentario posterior (0-3) + Neurología (0-3)", "<=3 pts: manejo conservador. 4 pts: zona gris. >=5 pts: cirugía. Descartar lesiones vertebrales no contiguas (10-20%) realizando TC de toda la columna ante una fractura mayor."),
        ],
        nota="Preservación sacra (sensibilidad perianal o contracción anal voluntaria S4-S5) distingue una lesión incompleta de una completa.",
    )
    write_clinical_svg(
        "r2-col-metabolismo",
        "Enfermedad ósea metabólica: osteoporosis, osteomalacia y Paget",
        "Remodelado RANKL/OPG · DEXA y FRAX · Antirresortivos vs Anabólicos · Diagnóstico diferencial",
        [
            ("Osteoporosis y DEXA", "T-score <=-2.5 O fractura por fragilidad de cadera/vértebra (independiente de T-score)", "Osteopenia: -1.0 a -2.5. Z-score <=-2.0 en <50 años/premenopáusicas. FRAX >=20% fractura mayor o >=3% cadera a 10 años indica iniciar fármaco. Descartar causas secundarias (vit D, PTH, mieloma)."),
            ("Antirresortivos", "Bifosfonatos (alendronato/zoledronato) y Denosumab (anti-RANKL)", "Vacaciones terapéuticas en bifosfonatos (3-5 años) por riesgo de fractura femoral atípica y ONJ. JAMÁS suspender denosumab abruptamente sin puente con bifosfonato (rebote de fracturas vertebrales)."),
            ("Anabólicos", "Teriparatida/Abaloparatida (PTH) y Romosozumab (anti-esclerostina)", "Indicados en riesgo muy alto (fracturas vertebrales múltiples, T <-3.0). Duración máxima 12-24 meses y SIEMPRE consolidar después con un antirresortivo para no perder la masa ósea ganada."),
            ("Diferenciales Clásicos", "Osteomalacia (mineralización, Looser) · HiperPTH (tumor pardo) · Paget (FA muy alta)", "Osteomalacia: Ca/P bajos, FA/PTH altas, vit D muy baja. HiperPTH primario: Ca y PTH altos. Paget: Ca y P NORMALES con fosfatasa alcalina altísima, hueso en mosaico y ~1% riesgo de osteosarcoma."),
        ],
        nota="Toda fractura de cadera por caída de su altura es osteoporosis severa: iniciar prevención secundaria reduce 40-50% nuevas fracturas.",
    )
    write_clinical_svg(
        "r2-col-abordajes",
        "Abordajes quirúrgicos clásicos y sus planos internerviosos seguros",
        "Principio del plano internervioso · Referencias anatómicas · Estructuras críticas en peligro",
        [
            ("Miembro Superior", "Deltopectoral (Deltoides/axilar vs Pectoral mayor/pectorales; vena cefálica lateral)", "Henry volar de antebrazo (Braquiorradial/radial vs Pronador redondo-FCR/mediano; supinar al disecar proximal para alejar el nervio interóseo posterior PIN). Kocher codo (Ancóneo/radial vs ECU/PIN)."),
            ("Cadera Anterior/Lateral", "Smith-Petersen/Hueter (Sartorio-RF/femoral vs TFL-G.Medio/glúteo superior)", "Cuidar nervio femorocutáneo lateral (LFCN) y rama ascendente circunfleja lateral. Hardinge lateral: NUNCA dividir el glúteo medio >5 cm proximal al trocánter mayor (nervio glúteo superior -> Trendelenburg)."),
            ("Cadera Posterior", "Kocher-Langenbeck / Moore (división del glúteo mayor -> SIN plano internervioso)", "Proteger nervio ciático (mantener cadera extendida y rodilla flexionada a 90° para relajarlo) y arteria circunfleja femoral medial (al desinsertar rotadores externos cortos conservar el cuadrado femoral)."),
            ("Rodilla y Tobillo", "Parapatelar medial rodilla · Lateral fémur (vasto lateral) · Posterolateral tobillo", "En parapatelar medial cuidar rama infrarrotuliana del safeno; en posterolateral de tobillo (entre Aquiles y peroneos) proteger nervio sural y elevar el FHL para blindar el paquete tibial posterior."),
        ],
        nota="Un plano internervioso verdadero separa músculos con distinta inervación motora y puede extenderse sin denervar.",
    )
    write_clinical_svg(
        "r2-col-metodologia",
        "Metodología de la investigación, bioestadística y protocolo de tesis",
        "PICO/FINER · Pirámide de evidencia · Pruebas diagnósticas · Estadística y Ética",
        [
            ("Pregunta y Diseño", "PICO (Paciente, Intervención, Comparador, Outcome) + criterios FINER", "Niveles de evidencia: Nivel I (ECA alta calidad / Metaanálisis ECA) -> Nivel II (Cohorte prospectiva) -> Nivel III (Casos y controles) -> Nivel IV (Series de casos) -> Nivel V (Opinión de expertos)."),
            ("Sesgos y Validez", "Selección · Información/Recuerdo · Detección · Desgaste · Confusión", "La aleatorización elimina el sesgo de selección y balancea confusores; el cegamiento frena sesgos de detección; el análisis por intención de tratar (ITT) preserva el equilibrio de la aleatorización."),
            ("Pruebas y Estadística", "Sensibilidad ('SnNout') · Especificidad ('SpPin') · VPP/VPN dependen de prevalencia", "Cuantitativas normales: t de Student / ANOVA. No normales: U de Mann-Whitney / Kruskal-Wallis. Categóricas: Chi-cuadrada / Exacta de Fisher. Error tipo I (alfa 0.05) vs tipo II (beta 0.20 -> poder 80%)."),
            ("Clínica y Ética", "Significancia estadística (p <0.05) NO equivale a relevancia clínica (MCID)", "Reportar con CONSORT (ECA), STROBE (observacional) y PRISMA (revisión sistemática). Ética obligatoria: Declaración de Helsinki, Informe Belmont, aprobación de Comité de Ética y NOM-012-SSA3."),
        ],
        nota="Un estudio mal diseñado no se arregla con estadística avanzada: invierte el 70% de tu tiempo en la pregunta y el diseño.",
    )
    write_clinical_svg(
        "r2-col-cierre-r2",
        "Mapa maestro de integración TyO R2: del trauma complejo a la gestión",
        "Los 7 bloques de R2 integrados para el pase de visita, el quirófano y el examen de grado",
        [
            ("Trauma Complejo (B1-B2)", "Miembro superior (Neer 3-4, tríada, carpo) e inferior (subtrocantérica, meseta, pilón, retropié)", "Principios clave: TC 3D preoperatoria, respeto de partes blandas ('span-scan-plan'), reconstrucción por columnas y prevención de NAV."),
            ("Ortopedia Pediátrica (B3-B4)", "Fisis, codo infantil, TNA, DDC, Perthes/SCFE, PEVAC, Blount, coaliciones, PCI y displasias", "Principios clave: CRITOE, Pavlik/Ponseti, criterios de Kocher, seguridad C1-C2 en displasias y clavos telescópicos en OI."),
            ("Complicaciones y Deporte (B5-B6)", "Cierny-Mader, FRI/DAIR, Weber-Cech, Paley/CORA, SDRC/OH, artroscopía, LCA, LPFM, hombro", "Principios clave: 5 cultivos profundos, salvar el menisco, Glenoid Track, carga progresiva tendinosa y criterios objetivos de retorno."),
            ("Columna, Hueso y Tesis (B7)", "ASIA/TLICS, osteoporosis/anabólicos, planos internerviosos y protocolo metodológico", "Principios clave: PAM >=85 en TRM, no suspender denosumab sin puente, conocer cada nervio en riesgo y rigor científico en tu tesis."),
        ],
        nota="Con el Bloque 7 concluyes el temario completo de TyO R2 (35 temas ampliados) listo para dar el salto a R3.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Evaluación clínica e imagenológica de la columna vertebral
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-col-evaluacion-columna",
            "titulo": "Evaluación clínica e imagenológica de la columna vertebral",
            "anio": "R2",
            "bloque": 7,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Miotomas, mielopatía vs radiculopatía, cauda equina y balance sagital",
            "minutos": 18,
            "preguntaInicial": "Un hombre de 42 años llega a urgencias con ciática bilateral súbita de 12 horas, adormecimiento en la región perineal e incapacidad para orinar (globo vesical de 900 mL): ¿cuál es el diagnóstico de emergencia y qué ventana temporal define la recuperación de esfínteres?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "La evaluación de la columna vertebral exige precisión neuroanatómica y disciplina diagnóstica: debes localizar exactamente el nivel radicular o medular antes de mirar una sola imagen, identificar al instante las emergencias neurológicas como el síndrome de cauda equina y evitar el error más costoso de la cirugía espinal moderna: operar hallazgos incidentales de una resonancia magnética que no coinciden con la clínica del paciente.",
                "secciones": [
                    {
                        "titulo": "Mapa neuroanatómico de miotomas, dermatomas y reflejos clave",
                        "rotulos": [
                            "Raíces cervicales (C5 a T1): salidas anatómicas y músculos centinela",
                            "Raíces lumbosacras (L2 a S1): cómo predecir qué raíz comprime una hernia",
                            "Reflejos osteotendinosos clave y exploración sensitiva de dermatomas",
                        ],
                        "puntos": [
                            "Antes de solicitar cualquier estudio de imagen, la exploración neurológica organizada por niveles localiza el segmento afectado con altísima exactitud. En la columna CERVICAL existen 8 raíces para 7 vértebras, por lo que las raíces C1 a C7 salen POR ENCIMA de su pedículo correspondiente (así, una hernia discal C5–C6 comprime la raíz C6) mientras que C8 sale entre C7 y T1. Memoriza los cinco miotomas centinela: C5 deltoides y bíceps (reflejo bicipital, sensibilidad cara lateral del hombro), C6 extensores de muñeca (reflejo braquiorradial, sensibilidad pulgar e índice), C7 tríceps y flexores de muñeca (reflejo tricipital, sensibilidad dedo medio), C8 flexores profundos de los dedos (sensibilidad meñique y borde cubital) y T1 intrínsecos de la mano/abductor del meñique (sensibilidad cara medial del codo).",
                            "En la columna LUMBOSACRA todas las raíces salen POR DEBAJO de su pedículo homónimo. Aquí aplica una regla anatómica fundamental de quirófano: una hernia discal POSTEROLATERAL clásica (90% de los casos, por ejemplo en el disco L4–L5) comprime la raíz DESCENDENTE del nivel inferior (raíz L5), mientras que una hernia FORAMINAL o EXTREMA LATERAL (5–10% de los casos) en ese mismo disco L4–L5 comprime la raíz SALIENTE del mismo nivel (raíz L4).",
                            "Domina los cinco miotomas y reflejos lumbosacros clave: L2 flexores de cadera (iliopsoas), L3 extensores de rodilla (cuádriceps), L4 dorsiflexión del tobillo (tibial anterior, reflejo rotuliano, sensibilidad maléolo medial), L5 extensión del hallux (extensor largo del hallux —EHL— y glúteo medio, sin reflejo clásico salvo tibial posterior, sensibilidad dorso del pie y primer espacio interdigital) y S1 flexión plantar del tobillo (gastrocnemio-sóleo, reflejo aquíleo, sensibilidad planta y borde lateral del pie).",
                        ],
                        "figura": fig_svg("r2-col-exploracion", "Mapa integrado de miotomas clave, diferenciación MNS/MNI, síndrome de cauda equina y balance espinopélvico."),
                    },
                    {
                        "titulo": "Motoneurona superior (mielopatía) frente a motoneurona inferior (radiculopatía)",
                        "rotulos": [
                            "Mielopatía cervical degenerativa: signos de vía larga y escala mJOA",
                            "Radiculopatía cervical y lumbar: maniobras provocadoras (Spurling y Lasègue)",
                            "Diferenciación de claudicación neurogénica frente a claudicación vascular",
                        ],
                        "puntos": [
                            "Separar compresión MEDULAR (motoneurona superior —MNS—) de compresión RADICULAR (motoneurona inferior —MNI—) cambia por completo la urgencia y el tipo de cirugía. La mielopatía cervical degenerativa (causa más común de disfunción medular en >55 años) suele evolucionar de manera escalonada e indolora con pérdida de destreza fina de manos ('no puedo abotonarme la camisa ni escribir bien'), marcha inestable de base amplia y signos de vía larga: hiperreflexia, signo de Hoffmann (flexión refleja del pulgar al percutir la falange distal del dedo medio), reflejo radial invertido, clonus aquíleo, signo de Babinski y signo de escape del dedo meñique ('finger escape sign'). Su severidad funcional se gradúa con la escala mJOA (leve >=15, moderada 12–14, severa <=11; moderada y severa son indicación quirúrgica para frenar deterioro irreversible).",
                            "La radiculopatía (MNI) cursa en cambio con dolor irradiado siguiendo un dermatoma específico, hiporreflexia y debilidad focal del miotoma correspondiente. Las pruebas provocadoras útiles son: en cuello el signo de Spurling (extensión + inclinación lateral ipsilateral con suave compresión axial que reproduce dolor radicular distal, muy específico) y el signo de alivio con abducción del hombro (poner la mano sobre la cabeza alivia una radiculopatía C5–C6); en región lumbar la elevación de la pierna recta o Lasègue (reproduce dolor radicular por debajo de la rodilla entre 30° y 70° en L5/S1; el Lasègue CRUZADO —dolor en la pierna enferma al elevar la sana— tiene >90% de especificidad para hernia discal) y la prueba de estiramiento femoral en prono para raíces altas L2–L4.",
                            "En el adulto mayor que consulta por dolor y pesadez de piernas al caminar, distingue la claudicación NEUROGÉNICA (estenosis lumbar: mejora inmediatamente al inclinarse hacia adelante apoyándose en el carrito del supermercado —'signo del carrito'— o al sentarse, tolera bien la bicicleta fija y conserva pulsos pedios normales) de la claudicación VASCULAR (insuficiencia arterial periférica: mejora simplemente al detenerse de pie sin flexionar el tronco, empeora al pedalear y presenta pulsos disminuidos con ITB <0.9).",
                        ],
                        "figura": fig_svg("r2-col-exploracion", "Signos clínicos cardinales para diferenciar mielopatía (MNS), radiculopatía (MNI) y claudicación neurogénica."),
                    },
                    {
                        "titulo": "Síndrome de cauda equina, cono medular y banderas rojas de lumbalgia",
                        "rotulos": [
                            "Síndrome de cauda equina: tríada clásica y emergencia quirúrgica (<24–48 h)",
                            "Diferencia clínica entre síndrome del cono medular y cauda equina",
                            "Las banderas rojas de la lumbalgia que exigen resonancia inmediata",
                        ],
                        "puntos": [
                            "El SÍNDROME DE CAUDA EQUINA (compresión masiva de las raíces lumbosacras distales a L1–L2 por hernia central gigante, tumor, hematoma epidural o trauma) es una verdadera EMERGENCIA QUIRÚRGICA de ortopedia y neurocirugía. Sus signos cardinales son: anestesia o hipoestesia en 'silla de montar' (región perineal y perianal S2–S5), disfunción urinaria aguda (primero retención urinaria indolora con residuo posmiccional >100–200 mL —fácil de medir con ultrasonido vesical en urgencias— que luego rebosa en incontinencia por rebosamiento), incontinencia fecal o pérdida del tono anal, disfunción sexual aguda y ciática bilateral progresiva con debilidad distal. La resonancia magnética urgente y la descompresión quirúrgica (idealmente en menos de 24 a 48 horas, y antes de que la retención completa se vuelva crónica) maximizan la recuperación vesical.",
                            "Conoce la diferencia clásica de examen frente al síndrome del CONO MEDULAR (lesión a nivel de T12–L1): el cono medular produce disfunción vesical/anal muy temprana y simétrica, dolor lumbar menos radicular y mezcla de signos de MNS (hiperreflexia/Babinski) y MNI, mientras que la cauda equina es asimétrica, con dolor radicular severo y signos puros de MNI (arreflexia).",
                            "En el 90% de las lumbalgias mecánicas agudas inespecíficas NO se requieren radiografías ni RM durante las primeras 4 a 6 semanas; solicita imagen temprana ÚNICAMENTE ante BANDERAS ROJAS: déficit neurológico progresivo o cauda equina, fiebre/escalofríos/uso de drogas IV o inmunosupresión (espondilodiscitis o absceso epidural), antecedente de cáncer o pérdida de peso inexplicable con dolor nocturno en reposo (metástasis espinal), trauma significativo o edad avanzada con osteoporosis/corticoides (fractura por compresión).",
                        ],
                        "figura": fig_svg("r2-col-exploracion", "Reconocimiento inmediato del síndrome de cauda equina y filtro de banderas rojas en lumbalgia aguda."),
                        "ejercicio": {
                            "pregunta": "Un varón de 38 años acude por dolor lumbar irradiado a ambas piernas desde ayer, sensación de adormecimiento al limpiarse en el baño y dificultad para iniciar la micción; la ecografía vesical muestra 650 mL de orina retenida pese a no sentir deseos urgentes de orinar. ¿Cuál es la acción inmediata?",
                            "respuesta": "Sospecha máxima de síndrome de cauda equina: colocar sonda urinaria descompresiva, solicitar RM lumbar de URGENCIA hoy mismo y activar quirófano para descompresión inmediata (<24 h).",
                        },
                    },
                    {
                        "titulo": "Imagenología de columna: radiografías dinámicas, TC, RM, Modic y Meyerding",
                        "rotulos": [
                            "Cuándo pedir Rx estáticas/dinámicas frente a TC y resonancia magnética",
                            "Clasificación de Meyerding de espondilolistesis y clasificación de Wiltse",
                            "Cambios de Modic (I–III), Pfirrmann y la trampa de los hallazgos incidentales",
                        ],
                        "puntos": [
                            "Cada estudio de imagen responde a una pregunta distinta: las radiografías simples en bipedestación (AP, lateral y dinámicas en flexión-extensión) evalúan la alineación global bajo gravedad y la INESTABILIDAD traslacional (>3–4 mm de deslizamiento o >10–15° de angulación en flexo-extensión); la tomografía computarizada (TC) es superior para anatomía ósea fina, fracturas, espondilólisis (defecto de la pars interarticularis, clásico 'cuello roto del perrito escocés' en oblicua), osificación del ligamento longitudinal posterior (OPLL) y valoración de fusión ósea; y la RESONANCIA MAGNÉTICA (RM) es el estándar de oro para médula espinal, raíces nerviosas, discos, infecciones (espondilodiscitis con realce tras gadolinio) y tumores.",
                            "La espondilolistesis (deslizamiento anterior de una vértebra sobre la inferior) se gradúa por Meyerding en cinco grados según el porcentaje del platillo vertebral inferior deslizado: Grado I (0–25%), Grado II (25–50%), Grado III (50–75%), Grado IV (75–100%) y Grado V (>100% o espondiloptosis). Etiológicamente (Wiltse), los dos tipos más frecuentes en tu práctica son el tipo II ístmico (defecto de la pars en L5–S1, típico de jóvenes gimnastas/linieros) y el tipo III degenerativo (artrosis facetaria en L4–L5 con pars intacta, típico de mujeres >50 años).",
                            "En la RM lumbar identifica los cambios reactivos de los platillos vertebrales de MODIC: Tipo I (hipointenso en T1, hiperintenso en T2 = edema/inflamación fibrovascular activa, el más asociado a dolor lumbar discogénico y que debe diferenciarse de espondilodiscitis); Tipo II (hiperintenso en T1 y T2 = degeneración grasa amarilla estable); y Tipo III (hipointenso en T1 y T2 = esclerosis ósea). Y graba a fuego el hallazgo de Boden y Brinjikji: más del 30% de adultos asintomáticos de 30 años y >60–80% de mayores de 60 años presentan protrusiones o degeneración discal en RM; JAMÁS indiques una cirugía basada únicamente en una RM 'fea' sin correlación clínica exacta.",
                        ],
                        "figura": fig_svg("r2-col-exploracion", "Correlación de escalas radiológicas de columna (Meyerding, Modic y balance espinopélvico) con el cuadro clínico."),
                    },
                    {
                        "titulo": "Balance sagital espinopélvico: PI, PT, SS y SVA explicados con claridad",
                        "rotulos": [
                            "La ecuación fundamental del balance espinopélvico: PI = PT + SS",
                            "Parámetros de Schwab para cirugía de deformidad (PI-LL <10°, SVA <5 cm, PT <20°)",
                            "Por qué el balance sagital correlaciona más con la calidad de vida que el coronal",
                        ],
                        "puntos": [
                            "Una gran revolución en cirugía de columna adulta fue demostrar (Glassman y Schwab) que la pérdida del BALANCE SAGITAL (inclinación del tronco hacia adelante o 'espalda plana') predice el dolor y la discapacidad mucho más fuertemente que las curvas coronales escolióticas. En una radiografía panorámica lateral en bipedestación (espinograma incluyendo cabezas femorales y C7) se miden cuatro ángulos esenciales.",
                            "La ecuación geométrica madre es PI = PT + SS: la Incidencia Pélvica (PI, valor morfológico ANATÓMICO FIJO propio de cada adulto, normal ~50–55°, ángulo entre la perpendicular al platillo S1 y la línea del centro de S1 al centro de las cabezas femorales) equivale siempre a la suma de la Inclinación Pélvica (PT, parámetro posicional que aumenta cuando el paciente retrovierte la pelvis para compensar una espalda caída; ideal <20°) más la Pendiente Sacra (SS, ángulo del platillo S1 respecto a la horizontal). Además, el Eje Vertical Sagital (SVA: distancia horizontal desde la plomada de C7 hasta el borde posterosuperior de S1) mide el equilibrio global (normal <5 cm).",
                            "La meta reconstructiva de Schwab en toda fusión lumbar o deformidad adulta exige respetar la armonía entre la incidencia pélvica y la lordosis lumbar (LL): idealmente la diferencia PI - LL debe ser menor de 10 grados (PI - LL <10°), PT <20° y SVA <5 cm. Fusionar una columna lumbar sin restaurar la lordosis correspondiente a la PI del paciente produce síndrome de espalda plana iatrogénica y fracaso del segmento adyacente.",
                        ],
                        "figura": fig_svg("r2-col-exploracion", "Ecuación espinopélvica PI = PT + SS y metas reconstructivas de Schwab en la columna adulta."),
                    },
                    {
                        "titulo": "Espondilodiscitis, absceso epidural espinal y metástasis vertebrales",
                        "rotulos": [
                            "Tríada y diagnóstico de espondilodiscitis / absceso epidural (S. aureus y TB)",
                            "Signos radiográficos que diferencian infección discal de metástasis vertebral",
                            "Criterios de urgencia en compresión medular metastásica (NOMS / SINS)",
                        ],
                        "puntos": [
                            "Dos diagnósticos graves de columna que el R2 debe cazar sin demora en pacientes con banderas rojas son las infecciones espinales y las metástasis. La espondilodiscitis piógena (principalmente S. aureus por vía hematógena; recuerda también la tuberculosis vertebral o mal de Pott que afecta clásicamente la columna torácica saltando discos con abscesos fríos del psoas) presenta dolor lumbar constante que NO cede en reposo, PCR/VSG casi siempre elevadas (>90%) y en la RM destruye el DISCO INTERVERTEBRAL y los dos platillos adyacentes. En pacientes sin déficit neurológico ni sepsis inestable, la biopsia guiada por TC (antes de dar antibióticos) guía 6 semanas de terapia dirigida; el absceso epidural con déficit neurológico es urgencia quirúrgica inmediata.",
                            "Una perla radiológica clásica diferencia infección de tumor metastásico: las infecciones bacterianas destruyen el DISCO y cruzan el espacio intervertebral hacia dos vértebras vecinas, mientras que las METÁSTASIS respetan típicamente el disco avascular y destruyen primero el pedículo ('signo del búho tuerto' en la AP) y el cuerpo vertebral (origen más frecuente: mama, pulmón, próstata, riñón, tiroides y mieloma múltiple).",
                            "Ante compresión medular metastásica aguda inicia dexametasona IV inmediata, evalúa estabilidad mecánica con el puntaje SINS (Spinal Instability Neoplastic Score) y el marco multidisciplinario NOMS (Neurológico, Oncológico, Mecánico y Sistémico) junto con oncología y radioterapia.",
                        ],
                        "figura": fig_png("infec-nb3-osteomielitis", "Diferenciación en resonancia magnética entre infección discal hematógena (espondilodiscitis) y compromiso tumoral vertebral."),
                    },
                    {
                        "titulo": "Resumen integrado de exploración de columna en 3 minutos",
                        "rotulos": [
                            "Secuencia fija en consultorio: marcha, fuerza, sensibilidad, reflejos y vía larga",
                            "Checklist de urgencias espinales en guardia nocturna",
                            "Correlación clínico-radiológica obligatoria antes de indicar cirugía",
                        ],
                        "puntos": [
                            "Sistematiza tu exploración espinal en 3 minutos: 1) observa la marcha normal, en puntillas (S1) y en talones (L4–L5); 2) evalúa fuerza de los cinco miotomas centinela cervicales o lumbares; 3) revisa reflejos osteotendinosos más Hoffmann/Babinski/clonus (vía larga); 4) aplica Spurling o Lasègue; y 5) si existe sospecha de cauda equina o déficit severo, documenta sensibilidad perianal, tono esfinteriano y residuo vesical por ultrasonido.",
                            "En guardia nocturna solo cuatro escenarios exigen activar RM y quirófano inmediato: síndrome de cauda equina, déficit motor progresivo agudo, absceso epidural/hematoma con compresión medular y trauma raquimedular inestable con déficit.",
                            "Para todo lo demás (lumbalgia mecánica, hernia discal sin déficit severo), recuerda que >80–90% de las hernias discales lumbares mejoran significativamente con manejo conservador en 6 a 12 semanas.",
                        ],
                        "figura": fig_svg("r2-col-exploracion", "Flujo clínico de tres minutos para localizar niveles radiculares y filtrar emergencias espinales."),
                    },
                ],
                "guias": [
                    {"nombre": "NICE Guideline NG59 — Low Back Pain and Sciatica in Over 16s: Assessment and Management", "anio": 2020, "url": "https://www.nice.org.uk/guidance/ng59"},
                    {"nombre": "PubMed — Cauda Equina Syndrome: Timing of Decompression and Outcomes (Systematic Review)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32349123/"},
                    {"nombre": "Schwab F et al. — Scoliosis Research Society-Schwab Adult Spinal Deformity Classification & Spinopelvic Targets (Spine)", "anio": 2012, "url": "https://pubmed.ncbi.nlm.nih.gov/22045006/"},
                ],
            },
            "tarjetas": [
                card(1, "En una hernia discal posterolateral clásica L4–L5 frente a una hernia foraminal (extrema lateral) L4–L5, ¿qué raíz nerviosa comprime cada una?", "La hernia posterolateral L4–L5 comprime la raíz descendente L5; la hernia foraminal/extrema lateral L4–L5 comprime la raíz saliente L4."),
                card(2, "Enumera los cinco miotomas centinela cervicales (C5 a T1) y sus reflejos.", "C5 deltoides/bíceps (bicipital), C6 extensores muñeca (braquiorradial), C7 tríceps (tricipital), C8 flexores profundos dedos, T1 intrínsecos/interóseos mano."),
                card(3, "Enumera los miotomas y reflejos clave de L4, L5 y S1.", "L4: tibial anterior / reflejo rotuliano. L5: extensor largo del hallux (EHL) / sin reflejo rotuliano ni aquíleo. S1: gastrocnemio-sóleo / reflejo aquíleo."),
                card(4, "¿Qué signos exploratorios de motoneurona superior caracterizan a la mielopatía cervical degenerativa?", "Hiperreflexia, signo de Hoffmann, reflejo radial invertido, clonus, signo de Babinski, marcha atáxica de base amplia y torpeza fina de manos (escala mJOA)."),
                card(5, "¿Cómo se diferencia la claudicación neurogénica (estenosis lumbar) de la claudicación vascular?", "Neurogénica: alivia al flexionar el tronco ('signo del carrito') o sentarse, tolera bicicleta fija, pulsos normales. Vascular: alivia al parar de pie, empeora en bicicleta, pulsos bajos e ITB <0.9."),
                card(6, "¿Cuál es la presentación cardinal del síndrome de cauda equina y su ventana quirúrgica?", "Anestesia en silla de montar, retención urinaria aguda/rebosamiento, pérdida de tono anal y ciática bilateral; es emergencia quirúrgica (<24–48 h)."),
                card(7, "¿Cómo se diferencian en la RM una espondilodiscitis bacteriana y una metástasis vertebral?", "La espondilodiscitis destruye el DISCO y los dos platillos adyacentes; la metástasis respeta típicamente el disco avascular y destruye primero el pedículo ('búho tuerto') y cuerpo vertebral."),
                card(8, "¿Qué representan los cambios de Modic tipo I, II y III en la RM lumbar?", "Tipo I: edema/inflamación fibrovascular (bajo T1, alto T2); Tipo II: infiltración grasa (alto T1 y T2); Tipo III: esclerosis ósea (bajo T1 y T2)."),
                card(9, "¿Cómo gradúa Meyerding la espondilolistesis?", "Por cuartos del platillo inferior: I (0–25%), II (25–50%), III (50–75%), IV (75–100%) y V (>100%, espondiloptosis)."),
                card(10, "¿Cuál es la ecuación espinopélvica fundamental y cuál de los tres parámetros es anatómico fijo en el adulto?", "PI = PT + SS. La Incidencia Pélvica (PI) es fija para cada adulto; PT y SS varían con la posición/compensación pélvica."),
                card(11, "¿Cuáles son las tres metas de alineación sagital de Schwab en cirugía de columna adulta?", "PI - LL <10°, Inclinación Pélvica (PT) <20° y Eje Vertical Sagital (SVA) <5 cm."),
                card(12, "¿Por qué el Lasègue cruzado (dolor en la pierna sintomática al elevar la pierna sana) tiene gran valor clínico?", "Porque posee una especificidad superior al 90% para hernia discal lumbar con compresión radicular verdadera."),
            ],
            "preguntas": [
                preg(1, "Un hombre de 41 años acude con dolor agudo irradiado por la cara posterolateral del muslo y pierna hacia el dorso del pie y primer dedo, debilidad 3/5 para extender el dedo gordo (EHL) y reflejos rotuliano y aquíleo normales. ¿Qué raíz está comprimida y cuál es el nivel más probable de una hernia discal posterolateral?", [
                    ("Raíz L5 comprimida por una hernia discal posterolateral L4–L5.", True, "Correcto: EHL y sensibilidad del dorso del pie corresponden a L5 (sin pérdida rotuliana ni aquílea), comprimida clásicamente por el disco L4–L5 posterolateral."),
                    ("Raíz L4 comprimida por una hernia posterolateral L4–L5.", False, "Una hernia posterolateral L4–L5 comprime L5; L4 afectaría tibial anterior y reflejo rotuliano."),
                    ("Raíz S1 comprimida por una hernia L5–S1.", False, "S1 causa debilidad de flexión plantar, pérdida del reflejo aquíleo y parestesias en el borde lateral del pie."),
                    ("Compresión medular cervical C7.", False, "No produce radiculopatía aislada de EHL con reflejos normales."),
                ]),
                preg(2, "Un paciente de 64 años refiere dificultad progresiva desde hace 8 meses para abotonarse la camisa, tropiezos frecuentes al caminar en la oscuridad y sensaciones eléctricas por la espalda al flexionar el cuello (signo de Lhermitte). En la exploración encuentras hiperreflexia en las cuatro extremidades, signo de Hoffmann bilateral positivo y clonus aquíleo. ¿Cuál es el diagnóstico y prioridad?", [
                    ("Mielopatía cervical degenerativa (motoneurona superior); solicitar RM cervical urgente y valorar descompresión quirúrgica para frenar daño medular irreversible.", True, "Correcto: torpeza fina de manos, marcha atáxica y signos de vía larga definen mielopatía cervical, donde la cirugía busca detener la progresión."),
                    ("Radiculopatía lumbar L5 bilateral; fisioterapia 6 meses.", False, "Hoffmann, hiperreflexia y torpeza de manos localizan la compresión en la médula cervical."),
                    ("Síndrome del túnel carpiano bilateral aislado.", False, "El túnel carpiano no causa clonus aquíleo, marcha atáxica ni signo de Hoffmann."),
                    ("Lumbalgia mecánica inespecífica sin indicación de estudios.", False, "Es un síndrome medular cervical claro que exige RM."),
                ]),
                preg(3, "Una mujer de 46 años llega a urgencias con ciática bilateral intensa de 18 horas, anestesia en región perineal y globo vesical indoloro con 800 mL en ultrasonido. ¿Cuál es la conducta inmediata?", [
                    ("Diagnóstico de síndrome de cauda equina: descompresión vesical con sonda, RM lumbar urgente hoy mismo y cirugía descompresiva de emergencia (<24–48 h).", True, "Correcto: es una emergencia quirúrgica absoluta; cada hora de retraso tras instaurarse retención urinaria completa empeora la recuperación esfinteriana."),
                    ("Indicar pregabalina y cita programada para RM ambulatoria en 3 semanas.", False, "Error médico-legal y clínico gravísimo que condena a vejiga neurogénica permanente."),
                    ("Realizar infiltración epidural de corticoides en urgencias y dar de alta.", False, "Contraindicado ante síndrome de cauda equina."),
                    ("Esperar 6 semanas de reposo porque el 90% de las hernias mejoran solas.", False, "La conducta expectante solo aplica a radiculopatías simples SIN cauda equina ni déficit progresivo."),
                ]),
                preg(4, "Un varón de 70 años consulta por dolor y pesadez en ambas pantorrillas tras caminar 2 cuadras, que desaparece completamente al apoyarse inclinado sobre el carrito del supermercado o sentarse; además puede andar 30 minutos en bicicleta fija sin dolor y sus pulsos pedios son fuertes. ¿Cuál es el diagnóstico más probable?", [
                    ("Claudicación neurogénica por estenosis del canal lumbar.", True, "Correcto: el alivio con la flexión lumbar ('signo del carrito'), tolerancia a la bicicleta y pulsos normales distinguen clásicamente la estenosis lumbar de la insuficiencia arterial."),
                    ("Claudicación vascular arterial periférica.", False, "La claudicación vascular empeora al pedalear y cursa con pulsos disminuidos."),
                    ("Espondilodiscitis aguda tuberculosa.", False, "No hay fiebre, dolor en reposo ni destrucción vertebral aguda."),
                    ("Síndrome de Brown-Séquard.", False, "Es una hemisección medular aguda."),
                ]),
                preg(5, "Un paciente de 62 años con fiebre intermitente y antecedente de infección urinaria reciente presenta dolor lumbar nocturno constante. En la RM lumbar observas destrucción del DISCO L3–L4 con edema intenso y realce con contraste de los dos cuerpos vertebrales vecinos y un pequeño absceso del psoas, sin déficit neurológico. ¿Qué diagnóstico estableces y qué paso precede a los antibióticos si el paciente está hemodinámicamente estable?", [
                    ("Espondilodiscitis piógena L3–L4; obtener hemocultivos y biopsia guiada por TC del disco/platillo ANTES de iniciar antibióticos empíricos (si está estable y sin sepsis/déficit).", True, "Correcto: el compromiso del disco + platillos adyacentes define espondilodiscitis, y aislar el patógeno antes de antibióticos en un paciente estable evita 6 semanas de terapia a ciegas."),
                    ("Metástasis prostática clásica; radioterapia paliativa inmediata.", False, "Las metástasis respetan el disco intervertebral."),
                    ("Cambios degenerativos Modic tipo II; fisioterapia.", False, "Modic II es degeneración grasa crónica sin destrucción discal, absceso del psoas ni fiebre."),
                    ("Espondilolistesis ístmica grado I.", False, "No explica fiebre, realce discal ni absceso del psoas."),
                ]),
                preg(6, "Una mujer de 58 años sin déficit motor ni banderas rojas presenta dolor cervical y una RM solicitada por su cuenta muestra 'protrusión discal leve C5–C6 sin compresión medular ni radicular clara'. ¿Cómo interpretas este resultado?", [
                    ("Hallazgo degenerativo incidental sumamente frecuente en adultos asintomáticos; NO indica cirugía y se maneja conservadoramente correlacionando siempre con la clínica.", True, "Correcto: >50–60% de adultos mayores de 50 años tienen protrusiones asintomáticas; nunca se opera una RM sin correlación clínica."),
                    ("Indicación absoluta de discectomía cervical anterior y fusión la próxima semana.", False, "Sobretratamiento clásico sin sustento clínico."),
                    ("Confirmación de mielopatía cervical severa.", False, "No existe compresión medular ni signos de vía larga."),
                    ("Confirmación de espondilodiscitis infecciosa.", False, "Una protrusión degenerativa no es infección."),
                ]),
                preg(7, "En la planificación de una fusión lumbar en un adulto de 65 años mides una Incidencia Pélvica (PI) de 60°, una Pendiente Sacra (SS) de 32° y una Lordosis Lumbar (LL) actual de 25°. ¿Cuánto mide su Inclinación Pélvica (PT) compensatoria y cuál es la meta ideal de lordosis lumbar según Schwab?", [
                    ("PT = 28° (PI - SS = 60° - 32°, retroversión compensatoria elevada >20°) y la lordosis lumbar ideal debe restaurarse a ~50–60° (PI - LL <10°).", True, "Correcto: aplica exactamente PI = PT + SS y la regla PI - LL <10° de Schwab."),
                    ("PT = 92° y lordosis ideal de 10°.", False, "Incorrecto aritmética y biomecánicamente."),
                    ("PT = 0° y la incidencia pélvica debe operarse para bajarla a 30°.", False, "La incidencia pélvica (PI) es una constante anatómica fija que no cambia con la cirugía lumbar."),
                    ("La lordosis lumbar no influye en el dolor ni en la calidad de vida.", False, "El desajuste PI - LL >10° es uno de los mayores predictores de discapacidad y fallo de la cirugía espinal."),
                ]),
                preg(8, "Un paciente sufre una hernia discal FORAMINAL (extrema lateral) pura en el nivel L4–L5. ¿Qué raíz nerviosa, qué músculo y qué reflejo se verán afectados?", [
                    ("Raíz saliente L4, músculo tibial anterior (dorsiflexión del tobillo) y disminución del reflejo rotuliano.", True, "Correcto: mientras la hernia posterolateral L4–L5 afecta la raíz descendente L5, la hernia foraminal/extrema lateral L4–L5 comprime la raíz saliente L4."),
                    ("Raíz L5, músculo extensor largo del hallux y reflejo aquíleo.", False, "Eso corresponde a la hernia posterolateral (y L5 no abole el reflejo aquíleo)."),
                    ("Raíz S1, músculo gastrocnemio y reflejo aquíleo.", False, "S1 sale mucho más abajo en L5–S1."),
                    ("Raíz C6 y reflejo braquiorradial.", False, "Corresponde a la columna cervical."),
                ]),
            ],
            "caso": {
                "titulo": "Paciente de 66 años con torpeza progresiva de manos e inestabilidad al caminar",
                "intro": "Acude a consulta externa un hombre de 66 años referido por 'artrosis de manos y mareos'. Comenta que en los últimos 6 meses se le caen las tazas, tarda mucho en abotonarse la camisa y camina pegado a la pared en la noche. Apenas tiene dolor leve en el cuello.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Al explorarlo observas marcha de base ancha, reflejos rotulianos y bicipitales muy exaltados (+++/++++), clonus aquíleo agotable y signo de Hoffmann francamente positivo bilateral. ¿Cuál es tu diagnóstico clínico y estudio prioritario?",
                        "opciones": [
                            {"t": "Mielopatía cervical degenerativa (síndrome de motoneurona superior); solicitar RM de columna cervical (y Rx dinámicas) para evaluar grado de compresión medular y mielomalacia.", "ok": True, "next": "n2", "fb": "Exacto: la ausencia de dolor cervical intenso NO descarta mielopatía; los signos de vía larga y torpeza manual exigen RM cervical."},
                            {"t": "Diagnosticar síndrome del túnel carpiano y programar liberación del retináculo flexor.", "ok": False, "next": "n1", "fb": "El túnel carpiano nunca produce clonus aquíleo, hiperreflexia ni marcha atáxica."},
                            {"t": "Solicitar solo resonancia lumbar porque camina inestable.", "ok": False, "next": "n1", "fb": "Hoffmann positivo y torpeza de manos localizan la lesión medular por encima de C8–T1 (columna cervical)."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "La RM cervical muestra estenosis severa multinivel C4–C7 con señal hiperintensa intramedular en T2 (mielomalacia) y su puntuación mJOA es de 11/18 (mielopatía moderada-severa). ¿Qué recomiendas al paciente?",
                        "opciones": [
                            {"t": "Descompresión quirúrgica cervical (y estabilización según lordosis/niveles: laminoplastia/laminectomía+fusión o ACDF) explicando que el objetivo principal es DETENER la progresión hacia cuadriplejía y lograr recuperación funcional variable.", "ok": True, "next": "n3", "fb": "Correcto: en mielopatía moderada-severa (mJOA <=14), las guías internacionales (AO Spine) recomiendan fuertemente cirugía descompresiva."},
                            {"t": "Manipulación quiropráctica cervical enérgica de alta velocidad.", "ok": False, "next": "n2", "fb": "Absolutamente contraindicada: una manipulación en un canal cervical críticamente estenótico puede causar cuadriplejía aguda."},
                            {"t": "Observación sin cirugía durante 5 años hasta que ya no pueda caminar.", "ok": False, "next": "n2", "fb": "El daño medular avanzado con mielomalacia es irreversible si se espera a perder la marcha."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Mientras espera la fecha quirúrgica próxima, ¿qué precaución de seguridad diaria es crítica explicarle al paciente y su familia?",
                        "opciones": [
                            {"t": "Evitar caídas y cualquier traumatismo en hiperextensión cervical (pues un canal estrecho predispone a síndrome de cordón central agudo ante una caída trivial) y acudir de urgencia ante empeoramiento súbito.", "ok": True, "next": "fin", "fb": "Excelente: los adultos mayores con estenosis cervical severa son precisamente quienes desarrollan síndrome de cordón central tras un tropiezo menor en casa."},
                            {"t": "Hacer ejercicios de hiperextensión cervical forzada con pesas cada mañana.", "ok": False, "next": "n3", "fb": "La hiperextensión estrecha aún más el canal por abombamiento del ligamento amarillo."},
                            {"t": "No requiere ninguna precaución especial.", "ok": False, "next": "n3", "fb": "Prevenir caídas es vital ante compresión medular crítica."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: identificaste una mielopatía cervical detrás de una aparente 'torpeza de manos', graduaste con mJOA, indicaste descompresión oportuna y educaste contra el riesgo de hiperextensión.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Arrancamos el séptimo y último bloque de TyO R2: Columna Básica, Metabolismo Óseo, Abordajes Clásicos y Metodología de Tesis. Empezamos hoy con el fundamento de toda cirugía espinal: cómo explorar en tres minutos cualquier columna, distinguir mielopatía de radiculopatía, cazar una cauda equina a tiempo y leer el balance espinopélvico.",
                "puentes": [
                    "Empecemos fijando los miotomas, dermatomas y reflejos clave cervicales y lumbares, además de la diferencia entre hernia posterolateral y foraminal.",
                    "Ahora separemos los signos de motoneurona superior en la mielopatía cervical de la radiculopatía y la claudicación neurogénica.",
                    "Entremos a la emergencia absoluta: síndrome de cauda equina frente a cono medular y las banderas rojas reales de la lumbalgia.",
                    "Pasemos a las imágenes: Meyerding, cambios de Modic y por qué jamás debes operar una resonancia magnética sin correlato clínico.",
                    "Descifremos de manera sencilla la ecuación del balance sagital PI igual a PT más SS y las metas de Schwab.",
                    "Revisemos cómo diferenciar en resonancia una espondilodiscitis de una metástasis vertebral.",
                    "Cerremos con tu secuencia práctica de exploración espinal en tres minutos para consulta y guardia.",
                ],
                "cierre": "Excelente base espinal. Recuerda siempre: una hernia posterolateral L4-L5 comprime L5 pero una foraminal comprime L4, la cauda equina exige RM y cirugía urgente, y nunca operes una resonancia sin clínica. En la siguiente clase entraremos al manejo inicial del trauma raquimedular.",
            },
        },

        # =====================================================================
        # TEMA 2: Trauma raquimedular inicial
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-col-trauma-raquimedular",
            "titulo": "Trauma raquimedular inicial",
            "anio": "R2",
            "bloque": 7,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "ASIA, shock neurogénico vs medular, PAM >=85, SLIC y TLICS",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 31 años llega tras volcadura con paraplejía flácida, presión arterial de 76/48 mmHg, frecuencia cardiaca de 48 lpm y piel tibia y seca: ¿qué tipo de shock tiene, cómo lo reanimas y por qué todavía NO puedes declararlo ASIA A completa?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "El trauma raquimedular (TRM) combina dos fases lesivas: el daño mecánico primario irreversible del impacto y la cascada de lesión SECUNDARIA (isquemia, hipoperfusión, edema e inflamación) sobre la cual tu manejo exacto en las primeras 24 horas determina si el paciente recuperará función motora o quedará dependiente de por vida.",
                "secciones": [
                    {
                        "titulo": "Atención inicial ATLS, shock neurogénico frente a shock medular y reflejo bulbocavernoso",
                        "rotulos": [
                            "Restricción del movimiento espinal y búsqueda de lesiones no contiguas (10–20%)",
                            "Shock neurogénico (hipotensión + bradicardia) frente a shock hipovolémico",
                            "Shock medular ('spinal shock') y papel decisivo del reflejo bulbocavernoso",
                        ],
                        "puntos": [
                            "En el manejo prehospitalario y de urgencias rige siempre ATLS (vía aérea con control cervical en línea —especialmente si la lesión es C3–C5 por afectación del nervio frénico y falla ventilatoria—, restricción del movimiento espinal con collarín rígido y movilización en bloque 'log-roll'). Una regla obligatoria de trauma espinal: entre el 10% y el 20% de los pacientes con una fractura vertebral mayor presentan una SEGUNDA fractura vertebral NO CONTIGUA en otro segmento; por ello, encontrar una fractura grave en cuello o región toracolumbar obliga a obtener TC de TODA la columna vertebral.",
                            "Jamás confundas los dos 'shocks' del trauma raquimedular porque son entidades completamente distintas. El SHOCK NEUROGÉNICO es un shock distributivo hemodinámico causado por interrupción de las vías simpáticas descendentes en lesiones medulares en o por encima de T6: se manifiesta por HIPOTENSIÓN acompañada de BRADICARDIA paradójica (predominio vagal sin oposición) y piel tibia/rosada por vasodilatación periférica —a diferencia del shock hipovolémico (taquicardia y piel fría/pálida), que siempre debe descartarse primero en todo politraumatizado—. Se trata con reposición cuidadosa de cristaloides (sin encharcar los pulmones) y vasopresores con efecto alfa y beta como NOREPINEFRINA (y atropina si hay bradicardia sintomática).",
                            "El SHOCK MEDULAR ('spinal shock') NO es un trastorno de presión arterial, sino un fenómeno neurofisiológico de parálisis flácida y ARREFLEXIA transitoria completa por debajo del nivel de lesión que dura habitualmente de 24 a 72 horas. El primer reflejo medular que regresa al terminar el shock medular es el REFLEJO BULBOCAVERNOSO (contracción del esfínter anal al apretar el glande/clítoris o traccionar suavemente la sonda Foley). Regla de oro absoluta: NO puedes clasificar ni pronosticar definitivamente una lesión como completa (ASIA A) mientras el reflejo bulbocavernoso esté ausente.",
                        ],
                        "figura": fig_svg("r2-col-trauma-raquimedular", "Diferenciación entre shock neurogénico y shock medular, escala ASIA A–E, metas de PAM y puntuación TLICS."),
                    },
                    {
                        "titulo": "Escala ASIA / ISNCSCI y los cuatro síndromes medulares incompletos",
                        "rotulos": [
                            "Definición de Nivel Neurológico de Lesión (NLI) y preservación sacra S4–S5",
                            "Grados de deterioro ASIA A a E y pronóstico funcional",
                            "Cordón central, cordón anterior, Brown-Séquard y cordón posterior",
                        ],
                        "puntos": [
                            "La hoja estandarizada de la Asociación Americana de Lesión Medular (ASIA / ISNCSCI) evalúa sistemáticamente 10 miotomas clave (5 en MMSS, 5 en MMII) y 28 dermatomas por lado (tacto fino y pinchazo), más el examen anorrectal obligatorio (sensibilidad perianal S4–S5, presión anal profunda y contracción anal voluntaria). El Nivel Neurológico de Lesión (NLI) es el segmento MÁS CAUDAL con función sensitiva Y motora completamente normales (5/5) en ambos lados. La presencia de cualquier preservación sensitiva o motora en S4–S5 ('preservación sacra') separa inmediatamente una lesión INCOMPLETA (mucho mejor potencial de recuperación) de una lesión COMPLETA.",
                            "La escala de deterioro ASIA clasifica cinco grados: ASIA A (completa: sin función sensitiva ni motora en S4–S5 una vez finalizado el shock medular); ASIA B (sensitiva incompleta: preserva sensibilidad incluida S4–S5 sin función motora distal); ASIA C (motora incompleta: preserva función motora distal pero MENOS de la mitad de los músculos clave debajo del NLI tienen fuerza >=3/5); ASIA D (motora incompleta: AL MENOS la mitad de los músculos clave debajo del NLI tienen fuerza >=3/5); y ASIA E (función sensitiva y motora normal).",
                            "Reconoce los cuatro síndromes medulares incompletos clásicos: 1) SÍNDROME DE CORDÓN CENTRAL (el más frecuente de todos: adulto mayor con espondilosis cervical que sufre caída en hiperextensión; presenta debilidad desproporcionadamente MAYOR en miembros superiores/manos que en miembros inferiores por la organización somatotópica medial de las fibras cervicales, con retención urinaria; recuperación frecuente aunque la destreza fina de manos suele quedar limitada); 2) SÍNDROME DE CORDÓN ANTERIOR (peor pronóstico de los incompletos: lesión de arteria espinal anterior con pérdida motora y termoalgésica bilateral, conservando intactas propiocepción y vibración de cordones posteriores); 3) SÍNDROME DE BROWN-SÉQUARD (hemisección medular por herida penetrante; el MEJOR pronóstico de los incompletos: parálisis y pérdida de propiocepción IPSILATERALES + pérdida de dolor y temperatura CONTRALATERALES); y 4) síndrome de cordón posterior (raro, pérdida exclusiva de vibración y propiocepción).",
                        ],
                        "figura": fig_svg("r2-col-trauma-raquimedular", "Escala ASIA A–E y mapa clínico-pronóstico de los síndromes medulares incompletos."),
                        "ejercicio": {
                            "pregunta": "Un adulto de 72 años cae de frente golpeándose la barbilla en hiperextensión. Llega con fuerza 1/5 en manos y 2/5 en brazos, pero logra mover ambas piernas con fuerza 4/5 y conserva sensibilidad perianal. ¿Qué síndrome medular incompleto presenta y qué hallazgo basal suele tener en su cuello?",
                            "respuesta": "Síndrome de cordón central agudo (el más frecuente de los síndromes incompletos), típicamente sobre un canal cervical previamente estenótico por espondilosis degenerativa (pinzamiento de la médula por el ligamento amarillo abombado en hiperextensión).",
                        },
                    },
                    {
                        "titulo": "Manejo médico de neuroprotección: PAM >=85 mmHg, esteroides y descompresión temprana",
                        "rotulos": [
                            "Soporte hemodinámico en UCI: PAM 85–90 mmHg durante 5 a 7 días",
                            "Por qué la metilprednisolona a altas dosis (NASCIS) ya NO es recomendación estándar",
                            "Descompresión quirúrgica precoz (<24 horas) respaldada por el estudio STASCIS",
                        ],
                        "puntos": [
                            "El pilar número uno de neuroprotección médica contra la isquemia medular secundaria en las guías AANS/CNS y AO Spine es evitar en absoluto la hipoxia (SatO2 >92%) y la hipotensión (PAS <90 mmHg), manteniendo activamente una PRESIÓN ARTERIAL MEDIA (PAM) DE 85 A 90 mmHg durante los primeros 5 a 7 días en Unidad de Cuidados Intensivos mediante monitorización arterial invasiva y vasopresores (norepinefrina de elección en lesiones torácicas altas/cervicales porque aporta soporte alfa y beta sin empeorar bradicardia).",
                            "Sobre la vieja controversia de la METILPREDNISOLONA a altas dosis (protocolos NASCIS II y III): las guías actuales de la AANS/CNS recomiendan en contra de su uso rutinario (y AO Spine solo la menciona como opción débil de 24 h en <8 h sin recomendación fuerte), porque sus análisis originales no demostraron beneficio clínico robusto en el desenlace primario y sí elevaron significativamente las tasas de sepsis, neumonía grave, hiperglucemia y hemorragia gastrointestinal. En la práctica actual de trauma raquimedular NO se administran megadosis de esteroides de rutina.",
                            "En el plano quirúrgico, el emblemático estudio prospectivo multicéntrico STASCIS (Fehlings y cols.) y las guías AO Spine 2024 demostraron que la DESCOMPRESIÓN QUIRÚRGICA TEMPRANA dentro de las primeras 24 HORAS (idealmente 'time is spine' lo antes posible tras estabilizar al paciente) se asocia a una probabilidad más de dos veces mayor de mejorar >=2 grados en la escala ASIA comparada con la cirugía diferida, sin incrementar complicaciones. Además, en luxaciones facetarias cervicales bilaterales en un paciente despierto y cooperador, la reducción cerrada temprana con tracción craneal con halo/tenazas de Gardner-Wells (bajo control clínico y fluoroscópico seriado) descomprime rápidamente la médula antes de la estabilización definitiva.",
                        ],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Evidencia clínica contemporánea en trauma raquimedular: metas de PAM >=85 mmHg, estudio STASCIS y abandono de megadosis de esteroides."),
                    },
                    {
                        "titulo": "Despeje cervical (NEXUS / Canadian C-Spine) y trauma cervical superior e inferior",
                        "rotulos": [
                            "Criterios NEXUS, Regla Canadiense y papel de la TC de alta resolución",
                            "Lesiones cervicales altas: Jefferson (C1), odontoides (Anderson-D'Alonzo I–III) y Hangman (C2)",
                            "Columna cervical subaxial (C3–C7): clasificación SLIC y luxaciones facetarias",
                        ],
                        "puntos": [
                            "Para retirar el collarín cervical clínicamente sin imágenes en un adulto alerta, aplica los criterios NEXUS (sin dolor cervical posterior en línea media, sin intoxicación, alerta normal, sin déficit neurológico focal y sin lesión distractora dolorosa) o la Regla Canadiense de Columna Cervical (más sensible y específica). Si el paciente NO cumple despeje clínico, el estudio de elección en trauma contuso es la TOMOGRAFÍA COMPUTARIZADA (TC) helicoidal de alta resolución (las radiografías simples pierden hasta el 30–40% de las fracturas cervicales); en pacientes obnubilados o con dolor cervical persistente pese a TC normal, la RM descarta lesión ligamentaria pura.",
                            "En la columna cervical ALTA (occipucio–C2) domina tres fracturas clásicas: 1) fractura por estallido del atlas o JEFFERSON (C1 por carga axial): la regla de Spence indica rotura del ligamento transverso (inestable -> cirugía C1–C2) si la suma del desplazamiento lateral de las masas laterales en la vista transoral/TC supera 6.9–8.1 mm; 2) fractura de ODONTOIDES (Anderson y D'Alonzo): tipo I punta (estable, collarín), tipo II base del cuello (la más frecuente y de mayor riesgo de pseudoartrosis —>40–50% en ancianos o desplazamiento >5 mm; requiere tornillo anterior de odontoides o artrodesis posterior C1–C2) y tipo III cuerpo de C2 (esponjosa bien vascularizada, suele pegar con collarín/halo); y 3) fractura del AHORCADO ('Hangman', espondilolistesis traumática de la pars de C2, clasificación de Levine-Edwards I–III: tipos I y II casi siempre con collarín rígido; IIA por flexión-distracción prohibida tracción; tipo III con luxación facetaria C2–C3 es quirúrgica).",
                            "En la columna cervical SUBAXIAL (C3–C7) utiliza la clasificación SLIC (Subaxial Injury Classification: morfología + complejo discoligamentario + estado neurológico: <=3 conservador, 4 zona gris, >=5 quirúrgico). Las luxaciones facetarias unilaterales (signo de la pajarita, desplazamiento ~25%) y bilaterales (desplazamiento >=50%, altísimo riesgo de cuadriplejía) requieren reducción urgente (cerrada en despierto o abierta tras RM si está obnubilado para descartar hernia discal herniada) seguida de estabilización quirúrgica.",
                        ],
                        "figura": fig_svg("r2-col-trauma-raquimedular", "Reglas de estabilidad en columna cervical alta (Spence, Anderson-D'Alonzo) y subaxial (SLIC)."),
                    },
                    {
                        "titulo": "Trauma toracolumbar: clasificaciones AO Spine y TLICS",
                        "rotulos": [
                            "Clasificación TLICS (morfología, integridad del CLP y neurología)",
                            "Clasificación AO Spine toracolumbar: tipos A (compresión), B (banda de tensión) y C (traslación)",
                            "Fractura de Chance y manejo conservador vs quirúrgico en fracturas por estallido",
                        ],
                        "puntos": [
                            "La unión toracolumbar (T10–L2) concentra más del 50% de las fracturas de la columna por la transición biomecánica entre la caja torácica rígida y la columna lumbar móvil. Dos sistemas complementarios ordenan universalmente su tratamiento: TLICS (Thoracolumbar Injury Classification and Severity Score) suma tres dominios —Morfología (compresión 1 pt, estallido 2 pts, traslación/rotación 3 pts, distracción 4 pts) + Integridad del Complejo Ligamentario Posterior CLP (intacto 0, indeterminado 2, roto 3 pts) + Estado Neurológico (intacto 0, raíz 2, medular incompleto o cauda equina 3 pts —máxima prioridad—, medular completo 2 pts)—. Un puntaje <=3 indica manejo conservador, 4 puntos es zona gris y >=5 puntos indica cirugía.",
                            "La clasificación moderna AO SPINE divide las fracturas en tres grandes tipos mecánicos: Tipo A (compresión del cuerpo vertebral con banda de tensión posterior intacta: A1 cuña simple, A2 split/diábolo, A3 estallido incompleto de un platillo, A4 estallido completo de ambos platillos); Tipo B (lesión de la banda de tensión anterior o posterior SIN traslación: B1 fractura ósea pura de Chance por cinturón de seguridad de dos puntos —asocia lesiones de víscera hueca abdominal hasta en 40–50%—, B2 flexión-distracción osteoligamentaria posterior y B3 hiperextensión clásica en columna rígida de espondilitis anquilosante o DISH); y Tipo C (desplazamiento/traslación en cualquier plano = inestabilidad máxima siempre quirúrgica).",
                            "Dos perlas prácticas de R2: primera, una fractura por estallido toracolumbar (A3/A4) en un paciente NEUROLÓGICAMENTE INTACTO con complejo ligamentario posterior intacto en RM (TLICS = 2) tiene resultados excelentes con manejo conservador (movilización temprana con o sin corsé TLSO) incluso con cierto compromiso del canal en TC; segunda, ante una fractura en un paciente con ESPONDILITIS ANQUILOSANTE o DISH ('columna en caña de bambú'), sospecha fractura inestable tipo B3/C aunque la radiografía parezca normal tras una caída trivial —pide siempre TC + RM y estabiliza quirúrgicamente en segmentos largos porque tienen altísimo riesgo de desplazamiento tardío y hematoma epidural letal—.",
                        ],
                        "figura": fig_svg("r2-col-trauma-raquimedular", "Aplicación práctica de TLICS y AO Spine (A, B, C) en la unión toracolumbar."),
                        "ejercicio": {
                            "pregunta": "Un varón de 27 años sufre caída de 3 metros y presenta fractura por estallido L1 (AO A3) con compromiso del 40% del canal en TC, pero su exploración neurológica es completamente normal (ASIA E) y la RM demuestra el complejo ligamentario posterior (CLP) totalmente intacto. ¿Cuál es su puntaje TLICS y el manejo inicial?",
                            "respuesta": "TLICS = 2 puntos (estallido 2 + CLP intacto 0 + neurología intacta 0). Con <=3 puntos el tratamiento basado en evidencia es conservador con movilización precoz controlada (con o sin corsé TLSO) y vigilancia radiográfica en carga.",
                        },
                    },
                    {
                        "titulo": "Prevención de complicaciones agudas y crónicas en el lesionado medular",
                        "rotulos": [
                            "Tromboprofilaxis (riesgo extremo de TVP/TEP), úlceras por presión y vía aérea",
                            "Disreflexia autonómica en lesiones >=T6 (emergencia hipertensiva)",
                            "Manejo vesical, intestinal y prevención de osificación heterotópica",
                        ],
                        "puntos": [
                            "La supervivencia y calidad de vida del paciente con TRM dependen de evitar complicaciones sistémicas desde el primer día en UCI: 1) TROMBOPROFILAXIS mecánica inmediata más heparina de bajo peso molecular tan pronto el riesgo hemorrágico lo permita (en <72 h) mantenida por al menos 3 meses (la incidencia de TVP sin profilaxis supera el 50%); 2) cambios posturales cada 2 horas en colchón antiescaras para prevenir úlceras sacras y talares; 3) fisioterapia respiratoria y traqueostomía oportuna en lesiones cervicales altas; y 4) cateterismo vesical intermitente limpio en cuanto se estabilice el volumen urinario.",
                            "Una urgencia médica vital que todo R2 debe reconocer al instante en lesionados medulares crónicos o subagudos en o por encima de T6 es la DISREFLEXIA AUTONÓMICA: un estímulo nociceptivo por debajo del nivel de lesión (causa #1: globo vesical por sonda Foley tapada; causa #2: impactación fecal) desencadena una descarga simpática masiva sin control cerebral que provoca HIPERTENSIÓN ARTERIAL SEVERA (riesgo de hemorragia cerebral mortal), cefalea pulsátil intensa, sudoración y rubor facial por arriba de la lesión y bradicardia refleja. Tratamiento inmediato: SENTAR al paciente a 90° (baja la PA por ortostatismo), aflojar ropa apretada, DESTAPAR o cambiar de inmediato la sonda vesical, descartar fecaloma y administrar antihipertensivo de acción corta (nifedipino/nitratos) si persiste PAS >150 mmHg.",
                            "Coordina desde la primera semana la referencia a un centro especializado en rehabilitación de lesión medular y apoyo psicológico integral.",
                        ],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Manejo integral y prevención de complicaciones vitales como la disreflexia autonómica en el paciente con lesión medular."),
                    },
                    {
                        "titulo": "Checklist de guardia del R2 ante trauma raquimedular",
                        "rotulos": [
                            "Cinco acciones exactas en la primera hora de urgencias",
                            "Documentación obligatoria de la hoja ASIA completa",
                            "Coordinación quirúrgica temprana bajo principio 'Time is Spine'",
                        ],
                        "puntos": [
                            "Ejecuta estas cinco acciones en los primeros 60 minutos ante cualquier sospecha de TRM: 1) mantener control cervical e inmovilización en bloque durante ATLS; 2) corregir hipoxia y sostener PAM >=85–90 mmHg distinguiendo shock hipovolémico de shock neurogénico; 3) completar y firmar la hoja ASIA completa con tacto rectal y reflejo bulbocavernoso; 4) obtener TC de columna completa (descartando fracturas no contiguas) más RM si existe déficit neurológico o sospecha de CLP/hernia discal; y 5) activar descompresión/estabilización temprana en <24 horas (STASCIS).",
                            "Recuerda el riesgo mortal de las caídas triviales en pacientes con espondilitis anquilosante o DISH ('caña de bambú'): jamás des de alta con una placa simple a un paciente con anquilosis espinal que consulta por dolor nuevo de cuello o espalda tras un golpe menor.",
                            "Cada punto motor salvado en una lesión cervical (por ejemplo pasar de C5 a C6 ganando extensión de muñeca y tenodesis de pinza) cambia radicalmente la independencia de por vida del paciente.",
                        ],
                        "figura": fig_svg("r2-col-trauma-raquimedular", "Resumen operativo de la primera hora del trauma raquimedular y descompresión precoz <24 horas."),
                    },
                ],
                "guias": [
                    {"nombre": "AO Spine / Praxis — Clinical Practice Guideline for Acute Spinal Cord Injury (Timing of Decompression <24h & Hemodynamics)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38526925/"},
                    {"nombre": "Fehlings MG et al. — Early versus Delayed Decompression for Traumatic Cervical Spinal Cord Injury (STASCIS Study, PLoS One)", "anio": 2012, "url": "https://pubmed.ncbi.nlm.nih.gov/22384132/"},
                    {"nombre": "Vaccaro AR et al. — A New Classification of Thoracolumbar Injuries: TLICS (Spine)", "anio": 2005, "url": "https://pubmed.ncbi.nlm.nih.gov/16227897/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuál es la diferencia clínica clave entre shock NEUROGÉNICO y shock hipovolémico en trauma espinal?", "Shock neurogénico (lesión >=T6): hipotensión + BRADICARDIA + piel tibia por vasodilatación simpática. Shock hipovolémico: hipotensión + taquicardia + piel fría/pálida."),
                card(2, "¿Qué es el shock medular ('spinal shock') y qué reflejo marca su finalización?", "Parálisis flácida y arreflexia transitoria distal (24–72 h). Termina cuando regresa el reflejo bulbocavernoso; solo entonces puede declararse definitivamente una lesión completa (ASIA A)."),
                card(3, "¿Qué dato exploratorio distingue una lesión medular completa (ASIA A) de una incompleta (ASIA B–D)?", "La preservación sacra en los segmentos S4–S5 (sensibilidad perianal, presión anal profunda o contracción anal voluntaria)."),
                card(4, "¿Cuál es el síndrome medular incompleto más frecuente y cuál tiene mejor y peor pronóstico?", "Más frecuente: cordón central (hiperextensión en ancianos, MMSS > MMII). Mejor pronóstico: Brown-Séquard. Peor pronóstico: cordón anterior."),
                card(5, "¿Cuál es la meta de presión arterial media (PAM) y su duración en el manejo agudo del trauma raquimedular?", "Mantener PAM entre 85 y 90 mmHg durante los primeros 5 a 7 días (preferentemente con norepinefrina en lesiones altas) para prevenir isquemia medular secundaria."),
                card(6, "¿Cuál es el estatus actual de las megadosis de metilprednisolona (protocolo NASCIS) en el TRM agudo?", "Ya NO es estándar de cuidado (desaconsejada por guías AANS/CNS) por ausencia de beneficio primario sólido y aumento de sepsis, neumonía y sangrado gastrointestinal."),
                card(7, "¿Qué demostró el estudio STASCIS respecto al momento de la descompresión quirúrgica en TRM?", "La descompresión precoz en menos de 24 horas ('Time is Spine') duplica la probabilidad de mejorar >=2 grados ASIA frente a la cirugía tardía."),
                card(8, "¿Qué porcentaje de fracturas vertebrales mayores asocian una segunda fractura NO CONTIGUA y qué estudio obliga?", "Entre 10% y 20%; obliga a obtener TC de TODA la columna vertebral ante cualquier fractura espinal mayor."),
                card(9, "¿Qué tipo de fractura de odontoides (Anderson-D'Alonzo) es la más frecuente y tiene la mayor tasa de pseudoartrosis?", "Tipo II (a través de la base/cuello de la odontoides), con alto riesgo de pseudoartrosis por pobre vascularidad."),
                card(10, "Resume los puntajes de decisión de la clasificación toracolumbar TLICS.", "<=3 puntos: manejo conservador; 4 puntos: zona gris (conservador o quirúrgico); >=5 puntos: tratamiento quirúrgico."),
                card(11, "¿Por qué una caída menor en un paciente con espondilitis anquilosante o DISH ('caña de bambú') es de altísimo riesgo?", "Porque la columna rígida actúa como un hueso largo fracturándose en hiperextensión (AO B3/C) muy inestable con alto riesgo de hematoma epidural y parálisis tardía; exige TC + RM."),
                card(12, "¿Cuál es la causa número uno de disreflexia autonómica (crisis hipertensiva en lesión >=T6) y su tratamiento inmediato?", "Globo vesical por sonda tapada (#2 fecaloma); tratamiento inmediato: sentar al paciente a 90°, revisar/destapar sonda vesical, aflojar ropa y antihipertensivo rápido si persiste."),
            ],
            "preguntas": [
                preg(1, "Un motociclista de 29 años ingresa tras choque frontal con lesión cervical C6, parálisis flácida de piernas, presión arterial de 74/46 mmHg, frecuencia cardiaca de 46 lpm y extremidades tibias; FAST abdominal y tórax son normales sin sangrado oculto. ¿Qué tipo de shock presenta y cuál es el vasopresor de elección?", [
                    ("Shock neurogénico; soporte cuidadoso de volumen + norepinefrina para llevar la PAM a 85–90 mmHg (valorando atropina si bradicardia sintomática).", True, "Correcto: hipotensión + bradicardia + piel tibia en lesión >=T6 sin sangrado es shock neurogénico y la norepinefrina aporta efecto alfa y beta."),
                    ("Shock hipovolémico puro; administrar 8 litros de solución salina rápida.", False, "No hay taquicardia ni hemorragia, y sobrecargar con 8 L en shock neurogénico provoca edema pulmonar grave."),
                    ("Shock medular que requiere transfusión masiva inmediata.", False, "El shock medular es arreflexia neurológica, no hipotensión."),
                    ("Disreflexia autonómica; administrar nitroprusiato IV.", False, "La disreflexia cursa con hipertensión extrema, no con hipotensión."),
                ]),
                preg(2, "A las 6 horas de una fractura-luxación T8, un paciente tiene ausencia total de fuerza y sensibilidad debajo de T8, incluyendo ausencia de sensibilidad y tono en S4–S5, y el reflejo bulbocavernoso está AUSENTE. Su familia pregunta si ya es definitivo que nunca volverá a mover las piernas. ¿Qué les respondes?", [
                    ("El paciente sigue en shock medular (reflejo bulbocavernoso ausente); NO se puede declarar definitivamente lesión completa (ASIA A) hasta que regrese el reflejo bulbocavernoso en 24–72 horas.", True, "Correcto: durante el shock medular la arreflexia puede enmascarar una lesión incompleta."),
                    ("Sí, es definitivamente ASIA A irreversible desde la hora 6.", False, "Imposible confirmarlo mientras el reflejo bulbocavernoso permanezca ausente."),
                    ("La ausencia de bulbocavernoso indica que ya se recuperó por completo.", False, "Al contrario, indica que continúa en shock medular."),
                    ("Indica síndrome de Brown-Séquard puro.", False, "No hay hallazgos asimétricos de hemisección."),
                ]),
                preg(3, "Un hombre de 34 años sufre herida punzocortante en la región dorsal torácica derecha. En la exploración presenta parálisis y pérdida de propiocepción/vibración en la pierna DERECHA, junto con pérdida de sensibilidad al dolor y temperatura en la pierna IZQUIERDA. ¿Qué síndrome medular presenta y cuál es su pronóstico relativo?", [
                    ("Síndrome de Brown-Séquard (hemisección medular derecha); tiene el MEJOR pronóstico de recuperación funcional entre los síndromes incompletos.", True, "Correcto: parálisis/propiocepción ipsilaterales + termoalgesia contralateral definen Brown-Séquard (>75–90% recuperan marcha funcional)."),
                    ("Síndrome de cordón anterior; peor pronóstico.", False, "El cordón anterior es bilateral y respeta la propiocepción."),
                    ("Síndrome de cordón central; afecta brazos más que piernas.", False, "Es típico de hiperextensión cervical en ancianos."),
                    ("Síndrome de cauda equina completo.", False, "Afectación torácica asimétrica con disociación sensitiva es hemisección medular."),
                ]),
                preg(4, "Un paciente de 35 años llega a urgencias con fractura-luxación toracolumbar T12–L1 (AO tipo C) y lesión medular incompleta ASIA C. En la UCI logras estabilidad hemodinámica con PAM de 88 mmHg. Según el estudio STASCIS y las guías AO Spine, ¿cuál es el manejo farmacológico y el tiempo quirúrgico óptimo?", [
                    ("NO administrar megadosis rutinarias de metilprednisolona, mantener PAM 85–90 mmHg por 5–7 días y realizar descompresión + estabilización quirúrgica temprana en <24 horas.", True, "Correcto: resume el estándar contemporáneo basado en evidencia para el TRM agudo."),
                    ("Administrar metilprednisolona a altas dosis durante 48 h y posponer la cirugía 10 días hasta que baje el edema.", False, "Retrasar la cirugía empeora la recuperación ASIA y las megadosis de esteroides aumentan sepsis y neumonía."),
                    ("Mantener hipotensión permisiva (PAM 60 mmHg) para que no sangre la médula.", False, "La hipotensión destruye la zona de penumbra isquémica medular."),
                    ("Manejo con corsé TLSO sin cirugía porque es una lesión incompleta.", False, "Una fractura-luxación AO tipo C con déficit incompleto (TLICS = 9) es indicación quirúrgica urgente absoluta."),
                ]),
                preg(5, "Un adulto de 68 años con espondilitis anquilosante severa ('columna en caña de bambú') resbala en el baño y consulta por dolor agudo en el cuello; su radiografía lateral simple 'se ve difícil de valorar pero sin desplazamiento evidente'. ¿Cuál es tu conducta obligatoria?", [
                    ("Mantener inmovilización cervical estricta en su posición cifótica habitual y solicitar TC de toda la columna + RM cervical antes de retirar el collarín.", True, "Correcto: las fracturas en hiperextensión (AO B3) en espondilitis anquilosante suelen pasar inadvertidas en Rx simples y tienen altísimo riesgo de desplazamiento catastrófico y hematoma epidural."),
                    ("Quitar el collarín y dar de alta con analgésicos porque la placa lateral no mostró nada obvio.", False, "Causa clásica de cuadriplejía tardía prevenible y demanda médico-legal."),
                    ("Extender forzadamente su cuello sobre una tabla plana rígida para que quede recto.", False, "Forzar a plano una columna anquilosada cifótica abre la fractura en bisagra y secciona la médula; debe acolcharse respetando su cifosis basal."),
                    ("Solicitar solo radiografía oblicua en 2 semanas.", False, "Peligrosísimo retrasar el diagnóstico."),
                ]),
                preg(6, "Un paciente de 26 años sufrió accidente vehicular usando solo cinturón de seguridad abdominal (de dos puntos) y presenta una fractura transversal horizontal a través de los pedículos, láminas y cuerpo de L2 (fractura ósea de Chance, AO B1). Además de valorar la columna, ¿qué lesión visceral asociada en 40–50% de los casos debes descartar activamente?", [
                    ("Lesiones intraabdominales de víscera hueca (duodeno, yeyuno, colon), mesenterio o páncreas.", True, "Correcto: el síndrome del cinturón abdominal ('seatbelt sign') asocia fractura de Chance con perforación intestinal o lesión mesentérica hasta en la mitad de los pacientes."),
                    ("Rotura aislada del manguito rotador.", False, "No tiene relación con el síndrome del cinturón abdominal."),
                    ("Aneurisma cerebral roto.", False, "La asociación clásica obligada es trauma visceral abdominal."),
                    ("Fractura de escafoides carpiano.", False, "No es la lesión visceral amenazante para la vida."),
                ]),
                preg(7, "En la planta de hospitalización, un paciente con lesión medular C7 de hace 3 semanas comienza súbitamente con cefalea pulsátil explosiva, sudoración profusa facial, frecuencia cardiaca de 48 lpm y presión arterial de 210/115 mmHg. ¿Qué emergencia presenta y cuál es tu primera maniobra física inmediata?", [
                    ("Disreflexia autonómica; sentarlo inmediatamente a 90°, aflojar ropa y revisar/destapar su sonda vesical (causa #1: globo vesical), buscando luego fecaloma si la sonda está permeable.", True, "Correcto: sentar al paciente reduce inmediatamente la PA y resolver el estímulo desencadenante vesical o rectal corta la descarga simpática antes de que ocurra una hemorragia cerebral."),
                    ("Acostarlo completamente plano con las piernas en alto (Trendelenburg) y dar líquidos IV.", False, "Acostarlo y subirle las piernas dispara aún más la presión arterial intracraneal."),
                    ("Shock neurogénico; iniciar infusión de norepinefrina.", False, "Tiene 210/115 mmHg (crisis hipertensiva), exactamente lo opuesto al shock neurogénico."),
                    ("Crisis de ansiedad benigna; dar paracetamol y reevaluar mañana.", False, "La disreflexia autonómica puede causar EVC hemorrágico fatal en minutos si no se trata."),
                ]),
                preg(8, "Un paciente de 40 años sufre un traumatismo axial al zambullirse en una piscina poco profunda y presenta fractura en cuatro partes del arco de C1 (fractura de Jefferson). En la TC coronal la suma del desplazamiento lateral de ambas masas laterales de C1 sobre C2 es de 9.5 mm (regla de Spence positiva). ¿Qué implica ese hallazgo?", [
                    ("Rotura del ligamento transverso del atlas (lesión inestable C1–C2 que requiere estabilización quirúrgica o halo-chaleco según patrón, no un simple collarín blando).", True, "Correcto: un desplazamiento combinado >6.9–8.1 mm indica rotura del ligamento transverso del atlas (confirmable por RM)."),
                    ("Fractura completamente estable que solo necesita analgésico sin collarín.", False, "Con el ligamento transverso roto existe riesgo grave de subluxación atlantoaxial y muerte."),
                    ("Fractura tipo I de la punta de la odontoides.", False, "La fractura del anillo de C1 es Jefferson, no odontoides."),
                    ("Fractura de Chance lumbar.", False, "Ocurre en la unión toracolumbar."),
                ]),
            ],
            "caso": {
                "titulo": "Lesión medular incompleta toracolumbar tras caída de altura",
                "intro": "Un albañil de 33 años cae de un andamio de 4 metros. Ingresa a urgencias despierto, con dolor severo en la espalda baja y dificultad para mover ambas piernas.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "ATLS descarta sangrado toracoabdominal; su PA es 115/70 mmHg y FC 88 lpm. En el examen ASIA tiene fuerza 5/5 hasta L1, 2/5 en cuádriceps y tibial anterior bilaterales, sensibilidad conservada parcialmente y contracción anal voluntaria S4–S5 presente con reflejo bulbocavernoso positivo. ¿Cómo clasificas su lesión en la escala ASIA?",
                        "opciones": [
                            {"t": "Lesión medular INCOMPLETA ASIA C (preservación sacra S4–S5 presente, pero la mayoría de los músculos clave por debajo de L1 tienen fuerza <3/5).", "ok": True, "next": "n2", "fb": "Exacto: preserva función motora/sensitiva sacra y motora distal <3/5, lo cual define ASIA C con enorme potencial de rescate si actúas rápido."},
                            {"t": "Lesión completa ASIA A.", "ok": False, "next": "n1", "fb": "La preservación de S4–S5 (contracción anal voluntaria) descarta por completo una ASIA A."},
                            {"t": "Lesión ASIA E normal.", "ok": False, "next": "n1", "fb": "Tiene debilidad 2/5 en ambos miembros inferiores."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "La TC de columna completa (descartando fracturas no contiguas) muestra una fractura por estallido L1 con retropulsión ósea del 60% del canal y ensanchamiento interespinoso; la RM confirma rotura del complejo ligamentario posterior y compresión del cono/cauda. ¿Cuál es el puntaje TLICS y la estrategia médico-quirúrgica?",
                        "opciones": [
                            {"t": "TLICS = 8 puntos (estallido 2 + CLP roto 3 + lesión incompleta/cauda 3); mantener PAM >=85–90 mmHg (sin megadosis rutinarias de esteroides) y realizar descompresión + estabilización quirúrgica temprana en <24 horas.", "ok": True, "next": "n3", "fb": "Correcto: TLICS >=5 con déficit incompleto es indicación clara de descompresión y estabilización precoz (<24 h, estudio STASCIS)."},
                            {"t": "TLICS = 2 puntos; colocar corsé TLSO y esperar 3 semanas.", "ok": False, "next": "n2", "fb": "Ignoraste la rotura del CLP (+3) y el déficit neurológico incompleto (+3)."},
                            {"t": "Administrar megadosis de metilprednisolona por 5 días y diferir la cirugía 2 semanas.", "ok": False, "next": "n2", "fb": "Aumenta infecciones y pierde la ventana crítica de descompresión temprana <24 h."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Operas a las 10 horas del ingreso descomprimiendo ampliamente el canal y estabilizando con instrumentación pedicular. ¿Qué dos medidas de cuidado postoperatorio en UCI protegen la recuperación neurológica y la vida del paciente en la primera semana?",
                        "opciones": [
                            {"t": "Sostener PAM >=85–90 mmHg por 5–7 días, iniciar tromboprofilaxis mecánica inmediata y heparina de bajo peso molecular precoz (<72 h), cuidados antiescaras y manejo vesical.", "ok": True, "next": "fin", "fb": "Excelente: la neuroprotección hemodinámica y la prevención de TEP y úlceras consolidan el éxito quirúrgico."},
                            {"t": "Dejar al paciente sin tromboprofilaxis 3 semanas por temor a sangrado.", "ok": False, "next": "n3", "fb": "El riesgo de TEP fatal en TRM sin tromboprofilaxis es altísimo; debe iniciarse HBPM en cuanto la hemostasia quirúrgica lo permita (<72 h)."},
                            {"t": "Mantener hipotensión a PAM 60 mmHg en UCI.", "ok": False, "next": "n3", "fb": "La hipotensión agrava la isquemia medular secundaria."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: clasificaste correctamente ASIA C con preservación sacra, descartaste lesiones no contiguas, calculaste TLICS = 8, descomprimiste en <24 h y aplicaste neuroprotección en UCI.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos de uno de los escenarios de mayor adrenalina y responsabilidad en la residencia de traumatología: el trauma raquimedular inicial. En las primeras veinticuatro horas tu manejo hemodinámico, neurológico y quirúrgico bajo el principio 'Time is Spine' puede definir si un paciente volverá a caminar.",
                "puentes": [
                    "Empecemos aclarando la confusión clásica de urgencias: shock neurogénico frente a shock medular y la importancia del reflejo bulbocavernoso.",
                    "Dominemos la hoja ASIA, el concepto de preservación sacra y los cuatro síndromes medulares incompletos con su pronóstico.",
                    "Pasemos a la neuroprotección moderna en UCI: PAM mayor o igual a 85, abandono de megadosis de esteroides y descompresión en menos de 24 horas.",
                    "Revisemos el despeje cervical con NEXUS, las fracturas cervicales altas como Jefferson y odontoides, y el sistema subaxial SLIC.",
                    "Entremos a la unión toracolumbar con TLICS, AO Spine y la alerta vital de la columna en caña de bambú en espondilitis anquilosante.",
                    "Conozcamos las complicaciones sistémicas del lesionado medular, destacando la emergencia hipertensiva de la disreflexia autonómica.",
                    "Cerremos con las cinco acciones obligatorias de tu primera hora de guardia ante cualquier trauma raquimedular.",
                ],
                "cierre": "Excelente manejo del trauma raquimedular. Graba cuatro reglas de oro: no declares ASIA A sin bulbocavernoso, sostén PAM de 85 a 90 milímetros de mercurio, descomprime en menos de 24 horas y ante disreflexia autonómica sienta al paciente y destapa la sonda vesical. En la próxima clase estudiaremos enfermedad ósea metabólica.",
            },
        },

        # =====================================================================
        # TEMA 3: Enfermedad ósea metabólica
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-col-metabolismo-oseo",
            "titulo": "Enfermedad ósea metabólica",
            "anio": "R2",
            "bloque": 7,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Osteoporosis (DEXA/FRAX), fármacos, osteomalacia, hiperPTH y Paget",
            "minutos": 18,
            "preguntaInicial": "Una mujer de 74 años que llevaba 4 años recibiendo denosumab por osteoporosis suspende la inyección por 10 meses sin avisar y acude con cuatro fracturas vertebrales agudas espontáneas: ¿por qué ocurre este 'efecto rebote' y cómo debe suspenderse el denosumab con seguridad?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "El ortopedista moderno no puede limitarse a operar la fractura de cadera o de muñeca y dar de alta al paciente sin tratar la enfermedad ósea que la provocó ('captura la fractura'). Conocer a fondo la biología del remodelado (vía RANKL/OPG y Wnt/esclerostina), el uso racional de antirresortivos frente a anabólicos y el diagnóstico diferencial de osteomalacia, hiperparatiroidismo y Paget reduce casi a la mitad las segundas fracturas en tus pacientes.",
                "secciones": [
                    {
                        "titulo": "Biología molecular del remodelado óseo: RANKL/OPG, Wnt y hormonas",
                        "rotulos": [
                            "Acoplamiento osteoblasto-osteoclasto: eje RANK / RANKL / Osteoprotegerina (OPG)",
                            "Osteocitos, esclerostina y la vía anabólica Wnt/beta-catenina",
                            "Regulación hormonal: PTH, vitamina D (calcitriol) y calcitonina",
                        ],
                        "puntos": [
                            "El esqueleto adulto se renueva constantemente (~10% anual) mediante unidades multicelulares básicas donde los osteoclastos resorben hueso viejo y los osteoblastos depositan matriz nueva (osteoide) que luego se mineraliza con cristales de hidroxiapatita. El interruptor maestro de la resorción es la vía RANK/RANKL/OPG: los osteoblastos y osteocitos expresan RANKL, que al unirse al receptor RANK de los precursores osteoclásticos activa su maduración y actividad resortiva; la osteoprotegerina (OPG) actúa como un receptor señuelo soluble que bloquea a RANKL frenando la pérdida ósea (exactamente el mecanismo imitado por el fármaco denosumab).",
                            "El interruptor maestro de la FORMACIÓN ósea es la vía Wnt/beta-catenina: cuando el hueso recibe carga mecánica, los osteocitos reducen su secreción de ESCLEROSTINA (un inhibidor natural de Wnt), lo que estimula a los osteoblastos a formar hueso nuevo. Bloquear la esclerostina con un anticuerpo monoclonal (romosozumab) produce un potente efecto dual: dispara la formación ósea y frena simultáneamente la resorción.",
                            "Tres hormonas regulan el balance calcio-fósforo: la hormona paratiroidea (PTH, secretada ante hipocalcemia: aumenta la reabsorción renal de calcio, excreta fósforo, activa la 1-alfa-hidroxilasa renal para formar vitamina D activa y —cuando está continuamente elevada— estimula resorción ósea vía RANKL; paradójicamente, en pulsos intermitentes diarios como la teriparatida ejerce efecto ANABÓLICO); la vitamina D (colecalciferol -> 25-OH hepática -> 1,25-(OH)2 calcitriol renal, indispensable para absorber calcio y fósforo en el intestino); y la calcitonina (inhibe directamente los osteoclastos).",
                        ],
                        "figura": fig_svg("r2-col-metabolismo", "Diagnóstico de osteoporosis (DEXA/FRAX), selección farmacológica y perfiles bioquímicos de osteomalacia, hiperPTH y Paget."),
                    },
                    {
                        "titulo": "Osteoporosis: diagnóstico (DEXA, fractura por fragilidad, FRAX) y estudio secundario",
                        "rotulos": [
                            "Criterios OMS de densitometría (T-score vs Z-score) y fractura por fragilidad",
                            "Herramienta FRAX y cuándo iniciar tratamiento en osteopenia",
                            "Descarte de osteoporosis secundaria antes de prescribir fármacos",
                        ],
                        "puntos": [
                            "La osteoporosis es una enfermedad esquelética sistémica caracterizada por pérdida de masa ósea y deterioro microarquitectónico (en la que la relación mineral/matriz sigue siendo NORMAL, a diferencia de la osteomalacia donde falla la mineralización). Según la OMS, la densitometría dual de rayos X (DEXA en columna lumbar, cuello femoral y cadera total) establece el diagnóstico en mujeres posmenopáusicas y varones >=50 años usando el T-score (desviaciones estándar respecto a un adulto joven sano): normal >=-1.0, osteopenia entre -1.0 y -2.5, y OSTEOPOROSIS <=-2.5. En mujeres premenopáusicas y varones <50 años se usa el Z-score (comparado con su misma edad y sexo; <=-2.0 indica 'baja masa ósea para la edad').",
                            "Regla clínica fundamental para el traumatólogo: una FRACTURA POR FRAGILIDAD (caída desde su propia altura) de CADERA O VÉRTEBRA establece automáticamente el diagnóstico clínico de osteoporosis severa e indica tratamiento farmacológico INDEPENDIENTEMENTE del resultado del T-score en DEXA. En pacientes con osteopenia (-1.0 a -2.5), la calculadora de riesgo a 10 años FRAX indica iniciar tratamiento si el riesgo de fractura osteoporótica mayor es >=20% o el riesgo de fractura de cadera es >=3%.",
                            "Antes de iniciar cualquier medicamento (especialmente en hombres, menores de 60 años o T-scores muy bajos), solicita un perfil básico de osteoporosis secundaria: biometría hemática, creatinina/TFG, calcio corregido por albúmina, fósforo, fosfatasa alcalina, 25-OH vitamina D (meta >=30 ng/mL), PTH, TSH y electroforesis de proteínas séricas (para descartar mieloma múltiple oculto en fracturas vertebrales).",
                        ],
                        "figura": fig_png("inf-nb3-cadera-fracturas", "La fractura por fragilidad de cadera o columna diagnóstica osteoporosis severa y exige prevención secundaria obligatoria."),
                    },
                    {
                        "titulo": "Farmacoterapia moderna de la osteoporosis: antirresortivos frente a anabólicos",
                        "rotulos": [
                            "Bifosfonatos: mecanismo, vacaciones terapéuticas, fracturas atípicas y ONJ",
                            "Denosumab (anti-RANKL): eficacia renal y la alerta crítica del rebote al suspenderlo",
                            "Anabólicos (teriparatida, abaloparatida, romosozumab) y terapia secuencial obligatoria",
                        ],
                        "puntos": [
                            "Los fármacos para osteoporosis se dividen en dos familias complementarias: ANTIRRESORTIVOS y ANABÓLICOS. Los BIFOSFONATOS (alendronato, risedronato orales; ácido zoledrónico IV anual) son la primera línea más coste-efectiva: se adhieren a la hidroxiapatita e inducen apoptosis osteoclástica reduciendo ~40–50% las fracturas de cadera y ~50–70% las vertebrales. Para evitar sus dos complicaciones raras por supresión excesiva del remodelado —fractura femoral subtrocantérica atípica y osteonecrosis de mandíbula (ONJ)—, se reevalúan 'vacaciones terapéuticas' tras 5 años de uso oral o 3 años de ácido zoledrónico IV en pacientes de riesgo bajo-moderado (contraindicados si TFG <30–35 mL/min).",
                            "El DENOSUMAB (anticuerpo monoclonal anti-RANKL subcutáneo cada 6 meses) es un antirresortivo potentísimo que SÍ puede usarse en insuficiencia renal (vigilando hipocalcemia severa si hay déficit de vitamina D). PERO posee una regla de seguridad vital: a diferencia de los bifosfonatos que quedan años en el hueso, el efecto del denosumab es totalmente reversible; suspenderlo abruptamente o atrasarse meses dispara una oleada brutal de osteoclastos ('efecto rebote') con pérdida rápida de masa ósea y fracturas vertebrales múltiples en cascada. Por ello, si alguna vez se suspende denosumab, es OBLIGATORIO hacer transición inmediata a un bifosfonato (como ácido zoledrónico) para sellar el hueso.",
                            "Los agentes ANABÓLICOS están indicados de primera línea en pacientes de RIESGO MUY ALTO (T-score <-3.0, múltiples fracturas vertebrales o fractura reciente grave): teriparatida y abaloparatida (análogos de PTH diarios subcutáneos, máximo 24 meses, evitando uso en antecedente de radioterapia ósea o Paget) y romosozumab (anti-esclerostina mensual por 12 meses, el más potente, contraindicado si hubo infarto o EVC en el último año). Todo ciclo anabólico DEBE ser seguido inmediatamente por un antirresortivo (terapia secuencial) para consolidar el hueso nuevo formado. Y recuerda: todos requieren suplementación adecuada de calcio (1,000–1,200 mg/día totales) y vitamina D (800–2,000 UI/día).",
                        ],
                        "figura": fig_svg("r2-col-metabolismo", "Terapia secuencial moderna: cuándo iniciar anabólicos primero, vacaciones de bifosfonatos y puente obligatorio tras denosumab."),
                        "ejercicio": {
                            "pregunta": "Una mujer de 76 años con fractura de cadera previa y tres fracturas vertebrales por compresión tiene un T-score de -3.4 y sin antecedentes de infarto ni cáncer. ¿Qué estrategia farmacológica moderna logra la mayor ganancia rápida de masa ósea y reducción de nuevas fracturas?",
                            "respuesta": "Iniciar primero con un agente ANABÓLICO (romosozumab por 12 meses o teriparatida/abaloparatida por 18–24 meses) seguido obligatoriamente de un antirresortivo (bifosfonato o denosumab) para mantener el hueso ganado (terapia secuencial).",
                        },
                    },
                    {
                        "titulo": "Osteomalacia y raquitismo: defectos de mineralización del osteoide",
                        "rotulos": [
                            "Diferencia fundamental entre osteoporosis (cantidad) y osteomalacia (mineralización)",
                            "Zonas de Looser (pseudofracturas) y perfil bioquímico típico",
                            "Raquitismo carencial frente a hipofosfatémico ligado al X (XLH / FGF23)",
                        ],
                        "puntos": [
                            "Mientras la osteoporosis es un déficit de CANTIDAD de hueso normalmente mineralizado, la OSTEOMALACIA (en adultos) y el RAQUITISMO (en niños con fisis abiertas) son trastornos de la CALIDAD por fallo en la MINERALIZACIÓN del osteoide (matriz ósea blanda sin hidroxiapatita), habitualmente por deficiencia severa de vitamina D, malabsorción intestinal (celiaquía, cirugía bariátrica) o pérdida renal de fosfato.",
                            "Clínicamente la osteomalacia provoca dolor óseo difuso profundo, debilidad muscular proximal ('marcha de pato' al levantarse de una silla) y un hallazgo radiográfico patognomónico: las ZONAS DE LOOSER o pseudofracturas de Milkman (bandas radiolúcidas transversales perpendiculares a la cortical con bordes ligeramente escleróticos situadas típicamente en el borde medial del cuello femoral, ramas púbicas y borde lateral de la escápula). Bioquímicamente muestra el patrón clásico: calcio normal-bajo, fósforo BAJO, 25-OH vitamina D muy baja, fosfatasa alcalina ELEVADA e hiperparatiroidismo secundario (PTH alta).",
                            "En pediatría, además del raquitismo nutricional, recuerda el raquitismo hipofosfatémico ligado al X (XLH, mutación PHEX con exceso de FGF23 que provoca pérdida renal de fosfato y genu varo severo con calcio y vitamina D normales pero fósforo muy bajo); su tratamiento médico revolucionario actual es burosumab (anticuerpo anti-FGF23), que debe instaurarse antes de corregir deformidades óseas.",
                        ],
                        "figura": fig_svg("r2-col-metabolismo", "Perfiles bioquímicos comparados para diferenciar de golpe osteoporosis, osteomalacia, hiperparatiroidismo y enfermedad de Paget."),
                    },
                    {
                        "titulo": "Hiperparatiroidismo, osteodistrofia renal y enfermedad ósea de Paget",
                        "rotulos": [
                            "Hiperparatiroidismo primario: resorción subperióstica y tumores pardos",
                            "Osteodistrofia renal: columna en camiseta de rugby y hueso adinámico",
                            "Enfermedad de Paget: hueso en mosaico, FA altísima con Ca/P normales y sarcoma",
                        ],
                        "puntos": [
                            "El hiperparatiroidismo primario (adenoma paratiroideo en 85%: calcio ALTO + PTH ALTA + fósforo bajo) induce resorción osteoclástica desmedida conocida como osteítis fibrosa quística. Su signo radiográfico patognomónico más temprano es la resorción subperióstica en el borde RADIAL de las falanges medias del índice y dedo medio; en fases avanzadas forma lesiones líticas expansivas rellenas de tejido fibroso vascularizado y células gigantes llamadas TUMORES PARDOS (imitadores de tumor de células gigantes o metástasis que regresan solos al resecar el adenoma paratiroideo).",
                            "En la enfermedad renal crónica avanzada, la incapacidad de excretar fósforo y activar calcitriol provoca OSTEODISTROFIA RENAL (hiperparatiroidismo secundario/terciario con la clásica 'columna en camiseta de rugby' —bandas escleróticas en los platillos vertebrales superior e inferior—, calcificaciones vasculares, fracturas por fragilidad y alto riesgo de rotura espontánea bilateral de tendón cuadricipital o rotuliano). En pacientes dializados con sobretratamiento cálcico puede aparecer también 'enfermedad ósea adinámica' con remodelado casi nulo.",
                            "La ENFERMEDAD ÓSEA DE PAGET (osteítis deformante en adultos >55 años) es un trastorno focal del remodelado caracterizado por osteoclastos gigantes hiperactivos seguidos de formación acelerada de hueso desorganizado en patrón 'en mosaico' (grueso, hipervascular pero mecánicamente débil). Recorre tres fases (lítica en 'hoja de hierba' o 'osteoporosis circunscrita' craneal -> mixta -> esclerótica con 'vértebra en marco de cuadro', tibia en sable y cráneo en copos de algodón). Su firma bioquímica es inconfundible: CALCIO Y FÓSFORO COMPLETAMENTE NORMALES con FOSFATASA ALCALINA (y propéptido PINP) MARCADAMENTE ELEVADA. Se trata con ácido zoledrónico IV único (especialmente ANTES de cualquier cirugía protésica o fractura en hueso pagético para reducir el sangrado masivo intraoperatorio). Vigila siempre la temida complicación maligna (~0.5–1%): degeneración a OSTEOSARCOMA secundario (dolor nuevo intenso y destrucción cortical en hueso pagético).",
                        ],
                        "figura": fig_png("bases-nb3-remodelacion", "Alteraciones estructurales del remodelado óseo en hiperparatiroidismo, osteodistrofia renal y enfermedad de Paget."),
                    },
                    {
                        "titulo": "Fracturas vertebrales por compresión y el papel real de la vertebroplastia",
                        "rotulos": [
                            "Manejo inicial conservador de las fracturas vertebrales osteoporóticas",
                            "Vertebroplastia frente a cifoplastia con balón: evidencia de ensayos aleatorizados",
                            "Cuándo indicar aumento vertebral y prevención secundaria obligatoria",
                        ],
                        "puntos": [
                            "Las fracturas vertebrales por compresión (FVC) son las fracturas osteoporóticas más comunes del mundo y la mayoría consolidan con manejo conservador en 6 a 12 semanas (analgesia racional evitando opioides crónicos/caídas, movilización precoz, corsé breve solo por confort y tratamiento farmacológico de la osteoporosis —recuerda que una sola FVC multiplica por 5 el riesgo de otra FVC en el siguiente año—).",
                            "Respecto al aumento vertebral con cemento PMMA (vertebroplastia percutánea y cifoplastia con balón): múltiples ensayos aleatorizados doble ciego controlados con procedimiento simulado (Buchbinder y Kallmes en NEJM, VERTOS IV) demostraron que la vertebroplastia NO ofrece beneficio superior significativo sobre el placebo en fracturas crónicas o subagudas no seleccionadas y conlleva riesgos de fuga de cemento al canal/venas pulmonares y fractura de vértebras adyacentes.",
                            "Por ello, las guías contemporáneas reservan la cifoplastia/vertebroplastia exclusivamente para un grupo muy seleccionado: pacientes con fractura vertebral AGUDA (<6 semanas con edema vivo confirmado en secuencia STIR de RM) que sufren dolor severo refractario incapacitante que les impide movilizarse o los mantiene hospitalizados pese a analgesia óptima.",
                        ],
                        "figura": fig_svg("r2-col-metabolismo", "Integración de prevención secundaria y manejo basado en evidencia de las fracturas por fragilidad."),
                    },
                    {
                        "titulo": "Unidades de Enlace de Fracturas (FLS): el rol de liderazgo del traumatólogo",
                        "rotulos": [
                            "La brecha terapéutica del 80% tras una fractura por fragilidad",
                            "El modelo 'Capture the Fracture' (FLS) y su impacto en mortalidad",
                            "Checklist al egreso de cualquier fractura de cadera, vértebra o muñeca en >50 años",
                        ],
                        "puntos": [
                            "A nivel mundial existe una brecha alarmante: menos del 20% de los pacientes que sufren una fractura de cadera o radio distal por fragilidad salen del hospital con diagnóstico y tratamiento de su osteoporosis, lo que dispara el riesgo de una segunda fractura catastrófica en los primeros 12 a 24 meses ('riesgo inminente de fractura').",
                            "Las Unidades de Enlace de Fracturas (Fracture Liaison Services —FLS—) lideradas en conjunto por traumatología, geriatría y endocrinología han demostrado reducir hasta un 35–40% las refracturas y disminuir significativamente la mortalidad al identificar sistemáticamente a todo paciente >50 años con fractura de baja energía.",
                            "Antes de firmar el alta de tu próximo paciente con fractura de cadera o muñeca por fragilidad ejecuta tu checklist de 4 pasos: 1) solicitar perfil metabólico básico (Ca, albúmina, creatinina, 25-OH vit D, PTH); 2) asegurar suplementación de vitamina D + calcio + ingesta proteica adecuada; 3) coordinar inicio de terapia antirresortiva o anabólica (los bifosfonatos NO impiden la consolidación de la fractura de cadera, tal como confirmó el ensayo HORIZON con ácido zoledrónico IV); y 4) evaluar prevención de caídas (vista, calzado, polifarmacia y fisioterapia de equilibrio).",
                        ],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Prevención secundaria de fracturas por fragilidad basada en el ensayo HORIZON y el modelo FLS."),
                    },
                ],
                "guias": [
                    {"nombre": "Endocrine Society / AACE — Pharmacological Management of Osteoporosis in Postmenopausal Women & Sequential Therapy", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32068863/"},
                    {"nombre": "Lyles KW et al. — Zoledronic Acid and Clinical Fractures and Mortality After Hip Fracture (HORIZON Recurrent Fracture Trial, NEJM)", "anio": 2007, "url": "https://pubmed.ncbi.nlm.nih.gov/17878149/"},
                    {"nombre": "AAOS / ASBMR — Secondary Fracture Prevention Consensus & Fracture Liaison Services", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31538679/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuál es la diferencia fundamental entre osteoporosis y osteomalacia?", "En la osteoporosis hay menor CANTIDAD de hueso pero normalmente mineralizado; en la osteomalacia hay fallo en la MINERALIZACIÓN del osteoide (hueso blando con zonas de Looser)."),
                card(2, "¿Qué dos hallazgos establecen el diagnóstico de osteoporosis según la OMS y la práctica clínica?", "T-score <=-2.5 en DEXA (en posmenopáusicas y hombres >=50 años), O una fractura por fragilidad de cadera o vértebra independientemente del T-score."),
                card(3, "¿Qué umbrales del calculador FRAX a 10 años indican iniciar tratamiento en un paciente con osteopenia?", "Riesgo >=20% de fractura osteoporótica mayor o >=3% de fractura de cadera a 10 años."),
                card(4, "¿Cómo actúa el denosumab y qué peligro mortal ocurre si se suspende abruptamente sin puente farmacológico?", "Anticuerpo monoclonal anti-RANKL. Suspenderlo bruscamente causa un efecto rebote de resorción masiva con fracturas vertebrales múltiples en cascada; requiere transición obligada a un bifosfonato."),
                card(5, "¿Cuándo se consideran 'vacaciones terapéuticas' con bifosfonatos y qué dos complicaciones raras buscan prevenir?", "Tras 5 años de uso oral o 3 años de ácido zoledrónico IV en riesgo moderado, para prevenir fracturas femorales subtrocantéricas atípicas y osteonecrosis de mandíbula (ONJ)."),
                card(6, "¿Cuál es el mecanismo de romosozumab y qué regla de terapia secuencial aplica a todos los anabólicos?", "Anticuerpo anti-esclerostina (efecto dual: estimula vía Wnt anabólica y frena resorción). Todo anabólico (teriparatida, abaloparatida, romosozumab) DEBE seguirse inmediatamente de un antirresortivo."),
                card(7, "¿Qué son las zonas de Looser (pseudofracturas) y qué perfil bioquímico acompaña a la osteomalacia carencial?", "Bandas radiolúcidas transversales corticales (cuello femoral medial, ramas púbicas). Perfil: Ca normal-bajo, fósforo BAJO, vit D muy baja, FA y PTH ELEVADAS."),
                card(8, "¿Qué signo radiográfico en los dedos es patognomónico de hiperparatiroidismo primario y qué son los tumores pardos?", "Resorción subperióstica en el borde RADIAL de las falanges medias (2.º y 3.º dedos); los tumores pardos son lesiones líticas por resorción extrema que regresan tras resecar el adenoma."),
                card(9, "¿Qué hallazgo bioquímico distingue inmediatamente la enfermedad ósea de Paget del hiperparatiroidismo y la osteomalacia?", "Calcio y fósforo COMPLETAMENTE NORMALES con fosfatasa alcalina (FA) muy elevada (y patrón histológico de hueso en mosaico)."),
                card(10, "¿Por qué se administra ácido zoledrónico IV ANTES de operar una fractura o prótesis en hueso con enfermedad de Paget activa?", "Para apagar el recambio hipervascular del hueso pagético y reducir drásticamente el sangrado intraoperatorio masivo."),
                card(11, "¿Qué complicación maligna rara (~0.5–1%) debe sospecharse ante dolor nuevo destructivo en un paciente con enfermedad de Paget?", "Degeneración maligna a osteosarcoma secundario (de mal pronóstico)."),
                card(12, "¿Qué demostró el ensayo aleatorizado HORIZON (NEJM) respecto al ácido zoledrónico tras fractura de cadera?", "Administrarlo tras la fractura de cadera redujo un 35% las nuevas fracturas clínicas y un 28% la mortalidad global sin perjudicar la consolidación de la fractura."),
            ],
            "preguntas": [
                preg(1, "Una mujer de 78 años ingresa por fractura intertrocantérica de cadera tras resbalar en su cocina. Su DEXA previa hace 6 meses reportó un T-score de -2.1 (rango de osteopenia). ¿Cómo clasificas su diagnóstico óseo y cuál es tu conducta tras operar la cadera?", [
                    ("Diagnóstico clínico de OSTEOPOROSIS SEVERA (por fractura por fragilidad de cadera, independientemente del T-score); iniciar suplementación de vitamina D/calcio y tratamiento farmacológico antiosteoporótico.", True, "Correcto: una fractura de cadera o vértebra por caída de su altura establece osteoporosis severa y exige prevención secundaria."),
                    ("Solo osteopenia leve sin indicación de fármacos porque el T-score no llegó a -2.5.", False, "Error clásico que deja sin tratar al grupo con mayor riesgo inminente de segunda fractura y muerte."),
                    ("Esperar 2 años tras la fractura antes de iniciar cualquier bifosfonato porque impiden que pegue el fémur.", False, "El ensayo HORIZON demostró que el ácido zoledrónico tras fractura de cadera es seguro, no impide consolidar y reduce mortalidad."),
                    ("Diagnosticar enfermedad de Paget por ser mayor de 75 años.", False, "Una fractura intertrocantérica por caída trivial en una mujer de 78 años es osteoporosis hasta demostrar lo contrario."),
                ]),
                preg(2, "Una paciente de 71 años que ha recibido denosumab cada 6 meses durante 5 años desea suspender el tratamiento tras mejorar su densitometría. ¿Cuál es la regla de seguridad OBLIGATORIA al interrumpir denosumab?", [
                    ("Realizar una transición inmediata hacia un bifosfonato (por ejemplo ácido zoledrónico IV o alendronato oral) al cumplir los 6 meses de la última dosis para prevenir el efecto rebote de fracturas vertebrales múltiples.", True, "Correcto: suspender denosumab sin cobertura antirresortiva dispara el remodelado causando cascadas de fracturas vertebrales en meses."),
                    ("Suspenderlo bruscamente sin ningún otro medicamento porque permanece 10 años adherido al hueso.", False, "Solo los bifosfonatos permanecen años en el hueso; el denosumab es un anticuerpo circulante totalmente reversible."),
                    ("Cambiar directamente a teriparatida para frenar el rebote.", False, "Cambiar de denosumab a teriparatida empeora transitoriamente la pérdida de hueso cortical."),
                    ("Triplicar la dosis de vitamina D y suspender todo fármaco.", False, "La vitamina D sola no frena la oleada osteoclástica post-denosumab."),
                ]),
                preg(3, "Una mujer de 64 años con antecedente de cirugía bariátrica (bypass gástrico) consulta por dolor óseo difuso y debilidad proximal de muslos. Laboratorio: calcio 8.1 mg/dL, fósforo 1.9 mg/dL, fosfatasa alcalina 340 U/L (muy alta), PTH 145 pg/mL y 25-OH vitamina D de 6 ng/mL. La radiografía de pelvis muestra una línea radiolúcida transversal en el borde medial del cuello femoral. ¿Qué diagnóstico y signo radiográfico identificas?", [
                    ("Osteomalacia por deficiencia severa de vitamina D con zona de Looser (pseudofractura).", True, "Correcto: malabsorción + calcio/fósforo bajos + FA y PTH elevadas + vit D muy baja + zona de Looser es el cuadro clásico de osteomalacia."),
                    ("Enfermedad de Paget monostótica.", False, "En Paget el calcio, el fósforo y la vitamina D son normales."),
                    ("Hiperparatiroidismo primario por adenoma paratiroideo.", False, "En el hiperparatiroidismo primario el calcio sérico está ELEVADO, no bajo."),
                    ("Osteoporosis senil simple.", False, "En osteoporosis simple el calcio, fósforo, FA y PTH son completamente normales."),
                ]),
                preg(4, "Un hombre de 69 años consulta por aumento progresivo del tamaño del sombrero, ligero arqueamiento tibial anterior y dolor sordo en pelvis. Sus laboratorios muestran calcio normal (9.4 mg/dL), fósforo normal (3.6 mg/dL) y fosfatasa alcalina marcadamente elevada (620 U/L). La radiografía pélvica muestra engrosamiento cortical y trabéculas toscas. ¿Cuál es el diagnóstico y tratamiento de primera línea?", [
                    ("Enfermedad ósea de Paget; ácido zoledrónico IV (dosis única) acompañado de calcio y vitamina D.", True, "Correcto: calcio y fósforo normales con FA muy alta + engrosamiento cortical en un adulto mayor confirman enfermedad de Paget, con remisión prolongada tras zoledronato IV."),
                    ("Osteomalacia; paratiroidectomía urgente.", False, "No hay hipocalcemia ni déficit mineralizante."),
                    ("Hiperparatiroidismo primario; teriparatida diaria.", False, "El calcio es normal y la teriparatida está CONTRAINDICADA en enfermedad de Paget."),
                    ("Mieloma múltiple; enclavado profiláctico de cráneo.", False, "El mieloma produce lesiones líticas en sacabocados con fosfatasa alcalina normalmente baja o normal (sin reacción osteoblástica)."),
                ]),
                preg(5, "Un paciente de 55 años con dolor óseo y litiasis renal recurrente presenta calcio sérico de 11.8 mg/dL, fósforo de 2.1 mg/dL y PTH elevada de 180 pg/mL. En la radiografía de mano observas resorción subperióstica en el borde radial de las falanges medias y una lesión lítica en la tibia. ¿Qué diagnóstico y lesión tibial corresponden?", [
                    ("Hiperparatiroidismo primario con osteítis fibrosa quística y tumor pardo tibial.", True, "Correcto: hipercalcemia + PTH alta + resorción subperióstica radial definen hiperparatiroidismo primario; el tumor pardo suele curar tras resecar el adenoma paratiroideo."),
                    ("Osteodistrofia renal adinámica.", False, "Cursa con PTH suprimida e insuficiencia renal terminal."),
                    ("Enfermedad de Paget con osteosarcoma.", False, "Paget cursa con calcio normal y PTH normal."),
                    ("Raquitismo hipofosfatémico ligado al X.", False, "XLH cursa con calcio normal y debut infantil."),
                ]),
                preg(6, "¿Cuál es la contraindicación cardiovascular específica más importante que debes verificar antes de prescribir romosozumab (anticuerpo anti-esclerostina) a un paciente con osteoporosis severa?", [
                    ("Antecedente de infarto agudo de miocardio o evento vascular cerebral (EVC) en el último año.", True, "Correcto: romosozumab lleva advertencia formal por ligero incremento de eventos cardiovasculares mayores frente a alendronato en el ensayo ARCH."),
                    ("Antecedente de esguince de tobillo.", False, "Sin ninguna relación."),
                    ("Tener T-score menor de -3.0.", False, "Al contrario, T <-3.0 es precisamente su indicación principal."),
                    ("Déficit leve de hierro.", False, "No es la contraindicación cardiovascular clave."),
                ]),
                preg(7, "Un paciente de 72 años que lleva 9 años continuos tomando alendronato oral consulta por dolor sordo en la cara lateral del muslo derecho al caminar desde hace 2 meses. La radiografía muestra engrosamiento fusiforme de la cortical lateral subtrocantérica con una fina línea transversa radiolúcida ('pico cortical'). ¿Qué complicación presenta y cuál es la conducta?", [
                    ("Fractura femoral atípica incompleta inducida por uso prolongado de bifosfonatos; suspender el bifosfonato, prohibir carga completa, valorar fijación profiláctica con clavo cefalomedular y radiografiar el fémur contralateral.", True, "Correcto: dolor prodrómico de muslo + engrosamiento cortical lateral subtrocantérico tras >5 años de bifosfonatos anuncia fractura atípica inminente (frecuentemente bilateral)."),
                    ("Aumentar al doble la dosis de alendronato para reforzar esa cortical.", False, "Agravaría la supresión del remodelado precipitando la fractura completa."),
                    ("Sarcoma de Ewing subtrocantérico.", False, "Edad de 72 años + 9 años de alendronato + pico cortical lateral es patognomónico de fractura atípica por bifosfonatos."),
                    ("Tumor pardo por hiperparatiroidismo.", False, "No es una lesión lítica expansiva."),
                ]),
                preg(8, "¿En cuál de los siguientes pacientes con fractura vertebral osteoporótica por compresión (FVC) estaría razonablemente considerada una cifoplastia/vertebroplastia según la evidencia actual?", [
                    ("Paciente con FVC aguda (<6 semanas, edema intenso en RM STIR) y dolor incapacitante refractario que impide la bipedestación o mantiene hospitalizado al paciente pese a analgesia óptima.", True, "Correcto: es el único subgrupo seleccionado en el que el aumento vertebral puede ofrecer alivio rápido cuando el manejo conservador falla en fase aguda."),
                    ("Cualquier adulto mayor con acuñamiento vertebral antiguo asintomático descubierto en una placa de tórax.", False, "Jamás se cementan fracturas crónicas consolidadas ni asintomáticas."),
                    ("Primera línea rutinaria el día 1 en toda FVC leve que camina con paracetamol.", False, "Los ensayos controlados contra placebo no respaldan su uso rutinario frente al manejo conservador."),
                    ("FVC asociada a compresión medular aguda con paraplejía progresiva.", False, "La compresión medular con déficit neurológico exige descompresión quirúrgica abierta y estabilización, no cemento solo."),
                ]),
            ],
            "caso": {
                "titulo": "Prevención secundaria tras fractura de cadera por fragilidad",
                "intro": "Una mujer de 75 años sin antecedente de infarto ni EVC acaba de ser operada exitosamente por ti con un clavo cefalomedular por una fractura intertrocantérica de cadera tras tropezar en su sala. Hace 2 años tuvo una fractura de radio distal y una vertebral L1 que nadie estudió.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Al preparar su nota de egreso hospitalario, ¿qué evaluación diagnóstica ósea debes realizar antes de mandarla a casa?",
                        "opciones": [
                            {"t": "Establecer diagnóstico clínico de osteoporosis severa de muy alto riesgo (fractura de cadera + muñeca + vértebra previas) y solicitar perfil secundario básico (Ca, albúmina, creatinina/TFG, fósforo, FA, 25-OH vit D, PTH, TSH y electroforesis si aplica).", "ok": True, "next": "n2", "fb": "Exacto: aplicar el principio de las Unidades de Enlace de Fracturas (FLS) rompe la brecha del 80% de pacientes sin tratamiento."},
                            {"t": "Dar de alta solo con analgésicos porque nuestra única función como traumatólogos es fijar el hueso.", "ok": False, "next": "n1", "fb": "Dejar sin tratamiento a una paciente con tres fracturas por fragilidad conlleva un riesgo altísimo de fractura contralateral de cadera y muerte en el siguiente año."},
                            {"t": "Esperar a tener una DEXA en 6 meses antes de pensar en vitamina D o estudio metabólico.", "ok": False, "next": "n1", "fb": "El riesgo de refractura es máximo en los primeros 12 meses ('riesgo inminente') y la fractura de cadera ya confirma el diagnóstico."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Sus laboratorios muestran función renal normal (TFG 72), calcio normal, PTH normal y 25-OH vitamina D de 14 ng/mL (deficiencia). Inicias reposición de vitamina D y calcio dietético/suplementado. Por su riesgo MUY ALTO (tres fracturas mayores incluida cadera y vértebra), ¿qué esquema farmacológico ofrece la máxima protección?",
                        "opciones": [
                            {"t": "Terapia secuencial moderna: iniciar con un agente ANABÓLICO (como romosozumab 12 meses o teriparatida/abaloparatida 18–24 meses, coordinado con endocrinología/FLS) seguido obligatoriamente de un antirresortivo (bifosfonato o denosumab); o si no hay acceso a anabólicos, ácido zoledrónico IV (ensayo HORIZON).", "ok": True, "next": "n3", "fb": "Correcto: en riesgo muy alto los anabólicos seguidos de antirresortivos superan a los bifosfonatos solos, y el ácido zoledrónico IV tras fractura de cadera es la alternativa antirresortiva con reducción probada de mortalidad."},
                            {"t": "Prescribir únicamente calcio 500 mg sin fármacos específicos.", "ok": False, "next": "n2", "fb": "El calcio solo es completamente insuficiente para prevenir refracturas en osteoporosis severa."},
                            {"t": "Iniciar denosumab por 1 año y luego suspenderlo sin ningún medicamento de reemplazo.", "ok": False, "next": "n2", "fb": "Suspender denosumab sin puente de bifosfonato provoca fracturas vertebrales en rebote."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "La familia pregunta preocupada si empezar el tratamiento para la osteoporosis a las pocas semanas de la cirugía impedirá que pegue la fractura de cadera. ¿Qué les respondes basado en evidencia?",
                        "opciones": [
                            {"t": "Que los ensayos clínicos aleatorizados (como HORIZON) confirman que los fármacos antiosteoporóticos (incluidos bifosfonatos y anabólicos) NO retrasan la consolidación de la fractura de cadera y sí salvan vidas al evitar la segunda fractura.", "ok": True, "next": "fin", "fb": "Excelente: desterrar el mito del 'retraso de consolidación por bifosfonatos' evita retrasos innecesarios en la prevención secundaria."},
                            {"t": "Que tienen razón y debe esperar 18 meses sin medicamento hasta que se borre el trazo.", "ok": False, "next": "n3", "fb": "Retrasar 18 meses deja desprotegida a la paciente justo durante la ventana de máximo riesgo inminente de refractura."},
                            {"t": "Que solo la vertebroplastia profiláctica protege la otra cadera.", "ok": False, "next": "n3", "fb": "Totalmente falso."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: aplicaste el modelo FLS tras fractura de cadera, corregiste deficiencia de vitamina D, elegiste terapia secuencial de alto impacto y derribaste el mito del retraso de consolidación.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos de enfermedad ósea metabólica con enfoque 100% práctico para el traumatólogo de segundo año. Operar impecablemente una fractura de cadera y mandar al paciente a casa sin tratar su osteoporosis es hacer solo la mitad del trabajo. Hoy dominaremos la biología RANKL y Wnt, la terapia secuencial anabólica, y las diferencias rápidas entre osteoporosis, osteomalacia, hiperparatiroidismo y Paget.",
                "puentes": [
                    "Empecemos por los interruptores moleculares que explican cada fármaco: la vía RANKL-OPG y la esclerostina sobre Wnt.",
                    "Pasemos al diagnóstico de osteoporosis con DEXA, fracturas por fragilidad, FRAX y el perfil secundario obligado.",
                    "Revisemos la farmacología moderna: vacaciones de bifosfonatos, la regla crítica de no suspender nunca denosumab sin puente y la terapia secuencial con anabólicos.",
                    "Diferenciemos la osteomalacia y sus zonas de Looser de la osteoporosis común.",
                    "Repasemos tres clásicos de examen y quirófano: hiperparatiroidismo con tumores pardos, osteodistrofia renal y enfermedad de Paget con fosfatasa alcalina altísima.",
                    "Analicemos la evidencia actual sobre vertebroplastia y cifoplastia en fracturas vertebrales por compresión.",
                    "Cerremos con el liderazgo del traumatólogo en las Unidades de Enlace de Fracturas y tu checklist de alta tras toda fractura por fragilidad.",
                ],
                "cierre": "Excelente clase de metabolismo óseo. Recuerda cuatro perlas: fractura de cadera por caída trivial es osteoporosis severa sin importar el T-score, jamás suspendas denosumab sin puente de bifosfonato, en Paget el calcio y fósforo son normales con fosfatasa alcalina altísima, y los bifosfonatos no impiden que pegue la fractura. Pasemos ahora a los abordajes quirúrgicos clásicos.",
            },
        },

        # =====================================================================
        # TEMA 4: Abordajes quirúrgicos clásicos en ortopedia
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-col-abordajes-clasicos",
            "titulo": "Abordajes quirúrgicos clásicos en ortopedia",
            "anio": "R2",
            "bloque": 7,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Planos internerviosos y nervios en riesgo en extremidad superior e inferior",
            "minutos": 18,
            "preguntaInicial": "Al realizar un abordaje lateral directo de cadera (Hardinge) dividiendo las fibras del glúteo medio, ¿cuántos centímetros por encima de la punta del trocánter mayor debes detenerte OBLIGATORIAMENTE y qué secuela permanente provocas si te pasas?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "Todo cirujano ortopedista aprende que una osteosíntesis o una prótesis solo es tan buena como la exposición que la precede. Dominar de memoria los planos internerviosos verdaderos de Hoppenfeld —qué músculo está a cada lado, qué nervio inerva a cada uno y qué estructura neurovascular debes identificar y proteger— te permite entrar y salir del hueso sin denervar músculos ni provocar lesiones iatrogénicas.",
                "secciones": [
                    {
                        "titulo": "Principio del plano internervioso y abordajes del miembro superior (hombro y brazo)",
                        "rotulos": [
                            "Definición de plano internervioso verdadero frente a plano intermuscular",
                            "Abordaje deltopectoral (hombro) y abordaje anterolateral transdeltoideo",
                            "Abordajes del húmero diafisario (anterolateral y posterior) y trayecto del nervio radial",
                        ],
                        "puntos": [
                            "Un PLANO INTERNERVIOSO VERDADERO discurre entre dos músculos inervados por nervios motores DIFERENTES: su gran virtud quirúrgica es que puede extenderse proximal y distalmente a lo largo de la extremidad con mínimo sangrado y SIN riesgo de denervar ninguno de los dos músculos (porque cada nervio entra desde su lado respectivo). En contraste, un plano que divide un solo músculo (o separa dos músculos con el mismo nervio) tiene extensión estrictamente limitada por el riesgo de cortar las ramas motoras que cruzan.",
                            "El caballo de batalla del hombro es el abordaje DELTOPECTORAL: plano internervioso verdadero entre el deltoides (nervio axilar) lateralmente y el pectoral mayor (nervios pectorales medial y lateral) medialmente. La vena cefálica marca el surco y se retrae habitualmente hacia LATERAL con el deltoides (recibe menos tributarias mediales que al llevarla medial, preservando drenaje). En profundidad se identifica la apófisis coracoides y el tendón conjunto protegiendo el nervio musculocutáneo (entra al coracobraquial 5–8 cm distal a la coracoides —nunca tracciones brutalmente hacia medial—) y el nervio axilar (inferior al subescapular). En fracturas con gran desplazamiento de troquíter también se usa el abordaje anterolateral transdeltoideo (Mackenzie/split deltoideo), recordando que el nervio axilar cruza horizontalmente a ~5 cm del borde lateral del acromion.",
                            "En la diáfisis del húmero dominas dos accesos: el abordaje ANTEROLATERAL de Henry (extensión distal del deltopectoral: proximalmente entre deltoides/axilar y pectoral mayor; distalmente divide longitudinalmente el músculo BRAQUIAL, que tiene DOBLE inervación —mitad lateral nervio radial, mitad medial nervio musculocutáneo—, protegiendo el nervio radial que perfora el tabique intermuscular lateral en el tercio distal); y el abordaje POSTERIOR (división del tríceps o paratricipital de Alonso-Llames, SIN plano internervioso porque todo el tríceps es nervio radial), donde debes identificar siempre el nervio radial cruzando el surco espiral posterior aproximadamente a 20 cm proximal al epicóndilo medial y 14 cm proximal al epicóndilo lateral.",
                        ],
                        "figura": fig_png("bases-nb3-deltopectoral", "Abordaje deltopectoral clásico: plano internervioso verdadero entre deltoides y pectoral mayor con protección de la vena cefálica."),
                    },
                    {
                        "titulo": "Abordajes clásicos del codo y el antebrazo (Kocher, Kaplan, Henry y Thompson)",
                        "rotulos": [
                            "Codo lateral: intervalo de Kocher frente a Kaplan y protección del PIN",
                            "Antebrazo volar de Henry: plano internervioso y truco de supinación",
                            "Antebrazo dorsal de Thompson y abordaje directo subcutáneo del cúbito",
                        ],
                        "puntos": [
                            "En la cara lateral del codo (cabeza radial y ligamento colateral lateral) el abordaje clásico es el intervalo de KOCHER: plano internervioso verdadero entre el músculo ancóneo (nervio radial) y el extensor cubital del carpo o ECU (nervio interóseo posterior —PIN—). Mantén SIEMPRE el antebrazo en PRONACIÓN durante la disección distal a la cabeza radial, porque pronar desplaza el nervio interóseo posterior hacia medial y anterior alejándolo de tu bisturí; además protege el ligamento colateral cubital lateral (LUCL) permaneciendo anterior al ecuador de la cabeza radial. Una alternativa más anterior para el cuello radial es el intervalo de Kaplan (entre extensor radial corto del carpo y extensor común de los dedos, más cercano al PIN).",
                            "El abordaje VOLAR DE HENRY expone toda la longitud del radio desde la cabeza hasta la muñeca a través de un plano internervioso verdadero impecable: lateralmente el braquiorradial (nervio radial) y medialmente el pronador redondo en proximal y el flexor radial del carpo (FCR) en distal (ambos nervio mediano). En el plano superficial protege la rama sensitiva superficial del nervio radial (bajo el braquiorradial) y la arteria radial (ligando las ramas recurrentes radiales si subes proximalmente). Regla de oro en el tercio proximal del radio: SUPINA completamente el antebrazo para llevar el músculo supinador —y el NERVIO INTERÓSEO POSTERIOR (PIN) que corre dentro de él— hacia posterior y lateral, protegiéndolo mientras desinsertas el supinador subperiósticamente desde el borde radial.",
                            "El abordaje DORSAL DE THOMPSON expone el radio medio-proximal entre el extensor radial corto del carpo (ECRB, nervio radial) y el extensor común de los dedos (EDC, PIN), identificando cuidadosamente el PIN al salir del supinador. Para el cúbito existe el plano internervioso más directo y seguro de todo el cuerpo humano: el abordaje SUBCUTÁNEO MEDIAL directamente sobre la cresta palpable del cúbito entre el flexor cubital del carpo (FCU, nervio cubital) y el extensor cubital del carpo (ECU, PIN).",
                        ],
                        "figura": fig_svg("r2-col-abordajes", "Mapa resumen de los planos internerviosos clásicos y los nervios críticos en riesgo en miembro superior e inferior."),
                        "ejercicio": {
                            "pregunta": "¿Por qué debes mantener el antebrazo en SUPINACIÓN al exponer el tercio proximal del radio por vía volar de Henry, y en PRONACIÓN al exponer la cabeza radial por vía lateral de Kocher?",
                            "respuesta": "En ambos casos el objetivo es alejar el nervio interóseo posterior (PIN) del campo quirúrgico: al supinar en Henry el PIN gira hacia dorsal/lateral alejándose de la cara volar del radio; al pronar en Kocher el PIN gira hacia medial/anterior alejándose del abordaje lateral.",
                        },
                    },
                    {
                        "titulo": "Abordajes de la cadera: anterior directo, anterolateral, lateral directo y posterior",
                        "rotulos": [
                            "Abordaje anterior (Smith-Petersen / Hueter): doble plano internervioso",
                            "Abordaje lateral directo (Hardinge): regla estricta de los 5 cm del glúteo superior",
                            "Abordaje posterior (Kocher-Langenbeck / Moore): nervio ciático y arteria circunfleja medial",
                        ],
                        "puntos": [
                            "La cadera posee los cuatro abordajes más evaluados de toda la residencia. Primero, el abordaje ANTERIOR DIRECTO (Smith-Petersen clásico o su porción distal de Hueter para artroplastia total de cadera y DDC): es el ÚNICO abordaje de cadera con DOBLE PLANO INTERNERVIOSO VERDADERO —en el plano superficial entre sartorio (nervio femoral) y tensor de la fascia lata (nervio glúteo superior), y en el plano profundo entre recto femoral (nervio femoral) y glúteo medio (nervio glúteo superior)—. Sus dos estructuras en riesgo son el nervio femorocutáneo lateral (LFCN, que cruza cerca de la EIAS causando meralgia parestésica si se lesiona; mantente dentro de la vaina muscular del TFL) y la rama ascendente de la arteria circunfleja femoral lateral (que cruza el campo profundo y debe ligarse/cauterizarse sistemáticamente).",
                            "Segundo, el abordaje ANTEROLATERAL DE WATSON-JONES (entre glúteo medio y tensor de la fascia lata —NO es internervioso porque ambos los inerva el glúteo superior—). Tercero, el abordaje LATERAL DIRECTO DE HARDINGE (transglúteo, muy popular en hemiartroplastia por fractura de cadera porque tiene la menor tasa de luxación): divide longitudinalmente el tercio anterior del glúteo medio y vasto lateral en continuidad. Regla anatómica absoluta de Hardinge: JAMÁS extiendas la división del glúteo medio más de 5 cm proximal a la punta del trocánter mayor, porque ahí cruza el NERVIO GLÚTEO SUPERIOR cuya lesión provoca una cojera de Trendelenburg permanente irreversible.",
                            "Cuarto, el abordaje POSTERIOR DE MOORE / SOUTHERN (y su versión traumatológica extendida de KOCHER-LANGENBECK para acetábulo): divide en línea las fibras del glúteo mayor (NO es plano internervioso) y desinserta los rotadores externos cortos (piriforme, géminos y obturador interno) reparándolos luego cuidadosamente para reducir la tasa de luxación posterior. Reglas de oro posteriores: 1) mantén SIEMPRE la CADERA EXTENDIDA y la RODILLA FLEXIONADA A 90° para relajar el NERVIO CIÁTICO; y 2) conserva intacto el músculo cuadrado femoral distalmente porque justo profundo a él corre la ARTERIA CIRCUNFLEJA FEMORAL MEDIAL (irrigación vital de la cabeza femoral en osteosíntesis de acetábulo o cadera joven).",
                        ],
                        "figura": fig_png("bases-nb3-irrigacion-cadera", "Protección de la arteria circunfleja femoral medial y nervios glúteo superior y ciático en los distintos abordajes de la cadera."),
                    },
                    {
                        "titulo": "Abordajes de fémur, rodilla y pierna (meseta tibial y compartimentos)",
                        "rotulos": [
                            "Abordaje lateral del fémur y parapatelar medial de rodilla",
                            "Abordajes de meseta tibial: anterolateral y posteromedial de Lobenhoffer",
                            "Abordaje posterolateral de Frosch y protección del nervio peroneo común",
                        ],
                        "puntos": [
                            "La diáfisis del fémur se expone clásicamente por el abordaje LATERAL directo: se incide la fascia lata y se eleva el músculo vasto lateral desde el tabique intermuscular lateral hacia anterior (manteniendo intacta su inervación del nervio femoral que entra por medial/anterior), ligando cuidadosamente las ramas perforantes de la arteria femoral profunda que atraviesan el tabique lateral pegadas a la línea áspera.",
                            "En la rodilla, el abordaje estándar de artroplastia y trauma distal es la ARTROTOMÍA PARAPATELAR MEDIAL (dejando un manguito tendinoso de 5 mm en el borde medial del cuádriceps/rótula para un cierre hermético; advierte siempre al paciente de la frecuente hipoestesia en la piel lateral de la incisión por sección de la rama infrarrotuliana del nervio safeno). Para la tibia proximal (meseta tibial) dominas dos ventanas principales: el abordaje ANTEROLATERAL en 'palo de hockey' elevando el tibial anterior (nervio peroneo profundo) del tubérculo de Gerdy con artrotomía submeniscal para ver el platillo lateral; y el abordaje POSTEROMEDIAL (entre la pata de ganso adelante y el gastrocnemio medial atrás, protegiendo el nervio y vena safenos) para colocar placas antiglide sobre fragmentos posteromediales.",
                            "Cuando necesitas fijar un fragmento del cuadrante posterolateral de la meseta tibial (abordaje de Frosch o posterolateral), el NERVIO PERONEO COMÚN (pegado al borde posterior del tendón del bíceps femoral rodeando el cuello del peroné) debe aislarse con cinta vascular desde el inicio, y la disección hacia distal sobre la membrana interósea debe detenerse a 4–5 cm bajo la interlínea articular donde la ARTERIA TIBIAL ANTERIOR cruza hacia el compartimento anterior.",
                        ],
                        "figura": fig_png("bases-nb3-compartimentos-pierna", "Relaciones neurovasculares críticas de la pierna: nervio peroneo común, paquete tibial anterior y compartimentos."),
                    },
                    {
                        "titulo": "Abordajes clásicos del tobillo y retropié (peroné, pilón y calcáneo)",
                        "rotulos": [
                            "Abordaje lateral directo al peroné y protección del nervio peroneo superficial",
                            "Abordaje posterolateral del tobillo (Volkmann + peroné) protegiendo sural y tibial posterior",
                            "Abordaje del seno del tarso frente a lateral extendido en L para calcáneo",
                        ],
                        "puntos": [
                            "El tobillo y el retropié tienen la piel más fina y menos tolerante a errores de disección de todo el organismo. En el abordaje LATERAL DIRECTO del maléolo peroneo (plano internervioso verdadero entre el peroneo corto —nervio peroneo superficial— y el tercer peroneo/extensores —nervio peroneo profundo—), identifica y protege el NERVIO PERONEO SUPERFICIAL que perfora la fascia crural unos 7 a 10 cm proximal al maléolo lateral cruzando hacia anterior sobre la cara anterolateral del tobillo.",
                            "El abordaje POSTEROLATERAL del tobillo (paciente en decúbito prono, incisión equidistante entre el borde posterior del peroné y el borde lateral del tendón de Aquiles) es una herramienta indispensable de R2 para fracturas trimaleolares con fragmento posterior de Volkmann y pilones posteriores: en el plano superficial protege el NERVIO SURAL y la vena safena menor; en profundidad discurre entre el flexor largo del hallux (FHL, nervio tibial) medialmente y los tendones peroneos (peroneo superficial) lateralmente —al retraer el vientre muscular del FHL hacia medial, el propio músculo actúa como un escudo anatómico protegiendo el paquete neurovascular tibial posterior—.",
                            "En el calcáneo, el abordaje mínimamente invasivo del SENO DEL TARSO (incisión recta de 4–5 cm desde la punta del maléolo lateral hacia la base del 4.º metatarsiano, protegiendo las ramas del sural y peroneos) ha desplazado en gran medida al antiguo abordaje lateral extendido en L por reducir las complicaciones cutáneas de ~15–20% a <3–5%; cuando sí utilizas el abordaje lateral extendido en L, levanta SIEMPRE un colgajo de espesor total directo al periostio con técnica 'sin tocar' (clavos K doblados en el astrágalo y cuboides como retractores) y cierra sin tensión con puntos de Allgöwer-Donati.",
                        ],
                        "figura": fig_png("bases-nb3-abordaje-tobillo", "Anatomía quirúrgica del tobillo: nervio peroneo superficial, nervio sural y plano internervioso posterolateral."),
                    },
                    {
                        "titulo": "Abordajes de pelvis y columna básica: Ilioinguinal, Stoppa y Smith-Robinson",
                        "rotulos": [
                            "Ventanas del abordaje ilioinguinal y corona mortis en Stoppa modificado",
                            "Abordaje cervical anterior de Smith-Robinson (plano entre ECM y tráquea/esófago)",
                            "Abordaje lumbar posterior en línea media (subperióstico avascular)",
                        ],
                        "puntos": [
                            "Para completar tu panorama de segundo año conoce los dos abordajes pélvicos anteriores y los dos espinales básicos. En pelvis anterior/acetábulo anterior, el abordaje de STOPPA MODIFICADO (incisión Pfannenstiel intrapélvica por línea media del recto abdominal) ofrece visión directa de toda la lámina cuadrilátera y columna anterior; su peligro vascular obligado es la CORONA MORTIS (anastomosis vascular entre vasos epigástricos inferiores/ilíacos externos y vasos obturadores cruzando sobre la rama púbica superior a ~5–6 cm de la sínfisis), que debe buscarse y ligarse antes de retraer.",
                            "En la columna cervical anterior, el abordaje de SMITH-ROBINSON (estándar para discectomía cervical anterior y fusión —ACDF—) utiliza un plano casi avascular entre el músculo esternocleidomastoideo y la vaina carotídea lateralmente frente a los músculos infrahioideos, tráquea y esófago medialmente. En niveles bajos (C6–C7) muchos cirujanos prefieren entrar por el lado IZQUIERDO porque el nervio laríngeo recurrente izquierdo tiene un trayecto más largo, predecible y protegido dentro del surco traqueoesofágico (a diferencia del derecho, más variable y oblicuo), vigilando además el esófago y la cadena simpática cervical (síndrome de Horner si se diseca muy lateral sobre el músculo largo del cuello).",
                            "En la columna toracolumbar posterior, el abordaje en LÍNEA MEDIA es un plano internervioso perfecto (separa los músculos paraespinales izquierdos de los derechos a través del rafe fibroso del ligamento supraespinoso), recordando no despegar ni dañar las cápsulas facetarias de los niveles vecinos que NO se van a fusionar (prevención de enfermedad del segmento adyacente).",
                        ],
                        "figura": fig_svg("r2-col-abordajes", "Principios universales de respeto tisular y planos internerviosos seguros desde el hombro hasta el retropié."),
                    },
                    {
                        "titulo": "Disciplina de partes blandas: puentes cutáneos, retracción y cierre atraumático",
                        "rotulos": [
                            "Regla del puente cutáneo >=6–7 cm al combinar dos incisiones",
                            "Retracción atraumática y respeto de la circulación perióstica",
                            "Cierre por planos y sutura de Allgöwer-Donati en zonas críticas",
                        ],
                        "puntos": [
                            "Dominar el plano profundo sirve de poco si destruyes la piel al entrar o cerrar. Cuando una fractura compleja (como meseta tibial bicondílea o pilón tibial) exige dos incisiones separadas, respeta estrictamente un PUENTE CUTÁNEO sano de al menos 6 a 7 centímetros entre ambas incisiones y evita realizar ángulos agudos (<60°) o socavar colgajos subcutáneos delgados que cortan las arterias perforantes verticales.",
                            "Suelta periódicamente los retractores autoestáticos profundos (especialmente cerca del nervio radial, ciático o plexo braquial), mantén la hemostasia meticulosa antes de cerrar para evitar hematomas compresivos y respeta el periostio en las zonas de conminución diafisaria.",
                            "En piel delgada de alto riesgo (pilón tibial, calcáneo, maléolo medial, olécranon), la sutura vertical modificada de Allgöwer-Donati (entrar/salir percutáneo en un solo lado e intradérmico en el borde más frágil) ha demostrado experimentalmente preservar mucho mejor el flujo microvascular del borde cutáneo que los puntos simples tensos.",
                        ],
                        "figura": fig_png("proc-nb3-suturas-donati", "Sutura atraumática de Allgöwer-Donati preservando el flujo sanguíneo dérmico en zonas ortopédicas críticas."),
                    },
                ],
                "guias": [
                    {"nombre": "Hoppenfeld S, deBoer P, Buckley R — Surgical Exposures in Orthopaedics: The Anatomic Approach", "anio": 2021, "url": "https://surgeryreference.aofoundation.org/"},
                    {"nombre": "AO Surgery Reference — Surgical Approaches to Upper and Lower Extremities", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma"},
                    {"nombre": "PubMed — Microvascular Perfusion of Suture Techniques: Allgöwer-Donati versus Vertical Mattress", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26978133/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuál es el plano internervioso verdadero del abordaje deltopectoral y hacia dónde se suele retraer la vena cefálica?", "Entre deltoides (nervio axilar) y pectoral mayor (nervios pectorales medial/lateral); la vena cefálica suele retraerse hacia LATERAL con el deltoides."),
                card(2, "¿Qué músculo con doble inervación se divide longitudinalmente en el abordaje anterolateral del húmero distal?", "El músculo braquial (mitad lateral inervada por nervio radial, mitad medial por nervio musculocutáneo)."),
                card(3, "¿Cuál es el plano internervioso del abordaje volar de Henry del antebrazo?", "Lateralmente: braquiorradial (nervio radial). Medialmente: pronador redondo (proximal) y FCR (distal), ambos inervados por el nervio mediano."),
                card(4, "¿En qué posición del antebrazo se protege el nervio interóseo posterior (PIN) en el abordaje volar de Henry proximal vs el lateral de Kocher del codo?", "En Henry proximal: SUPINACIÓN completa (gira el PIN hacia posterior/lateral). En Kocher lateral de codo: PRONACIÓN (gira el PIN hacia medial/anterior)."),
                card(5, "¿Cuál es el plano internervioso del abordaje de Kocher del codo?", "Entre el músculo ancóneo (nervio radial) y el extensor cubital del carpo —ECU— (nervio interóseo posterior)."),
                card(6, "¿Cuál es el plano internervioso superficial y profundo del abordaje anterior directo de cadera (Smith-Petersen / Hueter)?", "Superficial: sartorio (femoral) vs TFL (glúteo superior). Profundo: recto femoral (femoral) vs glúteo medio (glúteo superior). Vigilar LFCN y circunfleja lateral ascendente."),
                card(7, "¿Cuál es la distancia máxima segura de división proximal del glúteo medio sobre el trocánter mayor en el abordaje lateral directo (Hardinge)?", "Máximo 5 cm proximal a la punta del trocánter mayor; pasar de 5 cm lesiona el nervio glúteo superior provocando cojera de Trendelenburg permanente."),
                card(8, "¿En qué posición de cadera y rodilla se relaja el nervio ciático durante un abordaje posterior de cadera (Kocher-Langenbeck / Moore)?", "Cadera en EXTENSIÓN y rodilla en FLEXIÓN de 90°; además preservar el cuadrado femoral protege la arteria circunfleja femoral medial."),
                card(9, "¿Por qué el abordaje anterolateral de cadera (Watson-Jones) y el posterior (Moore) NO tienen plano internervioso verdadero?", "Watson-Jones va entre glúteo medio y TFL (ambos glúteo superior); Moore divide el glúteo mayor (solo nervio glúteo inferior)."),
                card(10, "¿Cuál es el plano internervioso del abordaje posterolateral del tobillo y qué músculo protege al paquete tibial posterior?", "Entre el flexor largo del hallux —FHL— (nervio tibial) y los tendones peroneos (peroneo superficial); retraer el FHL medialmente blinda el paquete tibial posterior (cuidar nervio sural en superficie)."),
                card(11, "¿Qué es la 'corona mortis' en el abordaje pélvico anterior de Stoppa modificado?", "Anastomosis vascular entre vasos epigástricos inferiores/ilíacos externos y obturadores cruzando sobre la rama púbica superior (~5–6 cm de la sínfisis) con riesgo de hemorragia severa."),
                card(12, "¿Qué anchura mínima de puente cutáneo se debe conservar al combinar dos incisiones en meseta o pilón tibial?", "Al menos 6 a 7 centímetros de puente cutáneo sano sin despegar colgajos subcutáneos."),
            ],
            "preguntas": [
                preg(1, "Durante un abordaje lateral directo de cadera (Hardinge) para una hemiartroplastia en fractura de cuello femoral, el cirujano extiende la división longitudinal del glúteo medio 8 cm proximal a la punta del trocánter mayor. ¿Qué nervio corre peligro directo y qué secuela clínica provoca?", [
                    ("Nervio glúteo superior; provoca debilidad severa de los abductores de cadera y cojera de Trendelenburg permanente.", True, "Correcto: el nervio glúteo superior cruza horizontalmente unos 5 cm proximal al trocánter mayor."),
                    ("Nervio ciático; provoca pie caído inmediato.", False, "El nervio ciático corre por la región posterior profunda de la cadera."),
                    ("Nervio obturador; provoca parálisis del cuádriceps.", False, "El obturador es medial e inerva los aductores, no el cuádriceps."),
                    ("Nervio femorocutáneo lateral; provoca parálisis del glúteo mayor.", False, "Es un nervio puramente sensitivo en el abordaje anterior."),
                ]),
                preg(2, "Durante un abordaje volar de Henry en el tercio proximal del radio necesitas desinsertar el músculo supinador para colocar una placa proximal. ¿Qué posición del antebrazo y qué maniobra protegen el nervio interóseo posterior (PIN)?", [
                    ("Colocar el antebrazo en SUPINACIÓN completa y elevar el supinador subperiósticamente desde el borde radial/medial hacia lateral sin colocar retractores Hohmann agresivos en el borde posterolateral.", True, "Correcto: la supinación gira el PIN hacia posterior y lateral alejándolo de la cara anterior del radio."),
                    ("Colocar el antebrazo en hiperpronación forzada.", False, "En el abordaje volar de Henry, la pronación acerca directamente el PIN a la cara anterior del radio."),
                    ("Seccionar transversalmente el vientre del supinador a ciegas.", False, "Secciona directamente el tronco del PIN causando parálisis de extensión de dedos ('mano caída parcial')."),
                    ("Flexionar la muñeca a 90° sin importar la rotación del antebrazo.", False, "No desplaza el PIN del radio proximal."),
                ]),
                preg(3, "¿Cuál de los siguientes abordajes de cadera utiliza un DOBLE PLANO INTERNERVIOSO VERDADERO (tanto en el plano superficial como en el profundo)?", [
                    ("Abordaje anterior directo de Smith-Petersen / Hueter (sartorio/TFL en superficie; recto femoral/glúteo medio en profundidad).", True, "Correcto: separa músculos inervados por el nervio femoral de músculos inervados por el nervio glúteo superior en ambos planos."),
                    ("Abordaje posterior de Moore / Kocher-Langenbeck.", False, "Divide las fibras del glúteo mayor sin plano internervioso."),
                    ("Abordaje anterolateral de Watson-Jones.", False, "Separa glúteo medio y TFL, ambos inervados por el mismo nervio glúteo superior."),
                    ("Abordaje lateral directo transglúteo de Hardinge.", False, "Divide longitudinalmente las fibras del glúteo medio."),
                ]),
                preg(4, "En un abordaje posterior de Kocher-Langenbeck para fijar una fractura de pared posterior de acetábulo, ¿qué posición de la extremidad inferior protege al nervio ciático y qué músculo distal debe preservarse para cuidar la irrigación de la cabeza femoral?", [
                    ("Cadera extendida + rodilla flexionada a 90° para relajar el nervio ciático; preservar el músculo cuadrado femoral para proteger la arteria circunfleja femoral medial.", True, "Correcto: flexionar la rodilla con la cadera extendida quita toda tensión al nervio ciático, y la rama profunda de la circunfleja medial corre justo bajo el cuadrado femoral."),
                    ("Cadera flexionada a 90° + rodilla completamente extendida (como un Lasègue máximo).", False, "Esa posición estira al máximo el nervio ciático multiplicando el riesgo de parálisis por retracción."),
                    ("Desinsertar por completo el cuadrado femoral hasta el fémur para ver mejor.", False, "Riesgo altísimo de seccionar la arteria circunfleja femoral medial causando necrosis avascular."),
                    ("Mantener la pierna en abducción extrema con rodilla extendida.", False, "No relaja el nervio ciático."),
                ]),
                preg(5, "Durante una osteosíntesis de fractura trimaleolar por abordaje posterolateral del tobillo (entre tendón de Aquiles y peroneos), ¿qué nervio superficial debes identificar primero y qué músculo profundo retraes medialmente para proteger el paquete tibial posterior?", [
                    ("Nervio sural en el plano superficial y músculo flexor largo del hallux (FHL) retraído medialmente como escudo del paquete tibial posterior.", True, "Correcto: el abordaje posterolateral usa el plano internervioso FHL (tibial) / peroneos (peroneo superficial) cuidando el sural superficialmente."),
                    ("Nervio safeno en superficie y músculo tibial anterior en profundidad.", False, "Ambos son estructuras de la cara anteromedial del tobillo."),
                    ("Nervio femoral y músculo sartorio.", False, "Corresponden al muslo anterior."),
                    ("Nervio peroneo profundo superficialmente y extensor corto del hallux.", False, "Están en la cara anterior del tobillo."),
                ]),
                preg(6, "Al realizar un abordaje anterior intrapélvico de Stoppa modificado para una fractura de columna anterior acetabular, observas un vaso grueso cruzando verticalmente sobre la cara superior de la rama púbica superior a 5.5 cm de la sínfisis. ¿Qué estructura es y qué haces?", [
                    ("La 'corona mortis' (anastomosis entre vasos epigástricos inferiores/ilíacos externos y obturadores); identificarla y ligarla o cliparla proactivamente antes de retraer.", True, "Correcto: desgarrar inadvertidamente la corona mortis provoca una hemorragia pélvica profunda muy difícil de controlar si el vaso se retrae."),
                    ("El nervio ciático intrapélvico; jamás tocarlo.", False, "El ciático sale por la escotadura ciática mayor atrás, no cruza sobre la rama púbica superior."),
                    ("El uréter distal; resecarlo.", False, "El vaso característico sobre la rama púbica superior en Stoppa es la corona mortis."),
                    ("La vena safena magna; dejarla pasar por debajo de la placa.", False, "Es un vaso superficial del muslo medial."),
                ]),
                preg(7, "En el abordaje deltopectoral del hombro, al retraer excesiva y bruscamente hacia medial el tendón conjunto (coracobraquial y porción corta del bíceps) con un retractor autoestático profundo, ¿qué nervio sufre neuropraxia clásica?", [
                    ("El nervio musculocutáneo (que penetra el coracobraquial a ~5–8 cm distal a la coracoides).", True, "Correcto: la tracción medial vigorosa sobre el tendón conjunto es la causa clásica de lesión del nervio musculocutáneo en cirugía anterior de hombro."),
                    ("El nervio radial en el surco espiral.", False, "Está en la cara posterior del húmero medio."),
                    ("El nervio supraescapular.", False, "Discurre por las fosas posteriores de la escápula."),
                    ("El nervio interóseo anterior.", False, "Nace en el antebrazo proximal."),
                ]),
                preg(8, "En un abordaje cervical anterior de Smith-Robinson para hernia discal C6–C7, ¿por qué muchos cirujanos prefieren entrar por el lado IZQUIERDO y qué estructura visceral medial deben proteger cuidadosamente?", [
                    ("Porque el nervio laríngeo recurrente izquierdo tiene un trayecto más largo y predecible dentro del surco traqueoesofágico; medialmente se protegen el esófago y la tráquea.", True, "Correcto: reduce el riesgo de disfonía por lesión del laríngeo recurrente y evita perforación esofágica catastrófica."),
                    ("Porque la arteria carótida solo existe del lado derecho.", False, "Existen vainas carotídeas bilaterales."),
                    ("Porque el esófago está pegado al músculo trapecio posterior.", False, "El esófago está medial en el compartimento visceral anterior."),
                    ("Porque evita tener que abrir el platisma.", False, "El platisma se abre en ambos lados."),
                ]),
            ],
            "caso": {
                "titulo": "Planificación de abordajes en fractura compleja de antebrazo y codo",
                "intro": "Entras a quirófano como ayudante principal en un varón de 31 años con una fractura de Monteggia compleja (fractura diafisaria proximal de cúbito + fractura desplazada de cabeza radial que requiere osteosíntesis abierta).",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Decides fijar primero el cúbito para restaurar la longitud anatómica. ¿Qué abordaje eliges para el cúbito y cuál es su plano internervioso?",
                        "opciones": [
                            {"t": "Abordaje subcutáneo medial directo sobre la cresta palpable del cúbito, aprovechando el plano internervioso verdadero entre el FCU (nervio cubital) y el ECU (nervio interóseo posterior).", "ok": True, "next": "n2", "fb": "Exacto: es el plano internervioso más directo, seguro y extensible de toda la traumatología."},
                            {"t": "Abordaje volar de Henry cruzando sobre la arteria radial hasta llegar al cúbito.", "ok": False, "next": "n1", "fb": "Henry expone el radio, no el cúbito; cruzar la membrana interósea por volar provoca sinostosis radiocubital."},
                            {"t": "Abordaje trans-olecraniano resecando la punta del olécranon.", "ok": False, "next": "n1", "fb": "Innecesario para una fractura diafisaria de cúbito."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Con el cúbito reducido anatómicamente, pasas a fijar la fractura desplazada de la cabeza radial por una segunda incisión lateral usando el intervalo de Kocher (ancóneo / ECU). ¿En qué posición exacta colocas el antebrazo para proteger el nervio interóseo posterior (PIN)?",
                        "opciones": [
                            {"t": "En PRONACIÓN completa del antebrazo (desplaza el PIN hacia medial/anterior alejándolo del campo lateral) y manteniéndote anterior al ecuador de la cabeza radial para preservar el ligamento colateral cubital lateral (LUCL).", "ok": True, "next": "n3", "fb": "Correcto: pronación + respeto del LUCL son las dos reglas sagradas del abordaje de Kocher."},
                            {"t": "En supinación máxima forzada todo el tiempo.", "ok": False, "next": "n2", "fb": "En el abordaje LATERAL de Kocher, la supinación acerca el PIN directamente al borde lateral del cuello radial."},
                            {"t": "Seccionar el LUCL posterior para abrir el codo como bisagra.", "ok": False, "next": "n2", "fb": "Seccionar el LUCL sin repararlo produce inestabilidad rotatoria posterolateral crónica del codo."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Si en lugar de la cabeza radial hubieras necesitado fijar una fractura del tercio proximal-medio de la diáfisis del radio por vía volar de Henry, ¿qué rotación del antebrazo y qué precaución cambian respecto a Kocher?",
                        "opciones": [
                            {"t": "Por vía volar de Henry se coloca el antebrazo en SUPINACIÓN completa (para llevar el supinador y el PIN hacia dorsal/lateral) y se protege la arteria radial y la rama superficial del radial.", "ok": True, "next": "fin", "fb": "Excelente: recordar la regla opuesta (Pronación en Kocher lateral vs Supinación en Henry volar) protege al PIN en cualquier cirugía de codo y antebrazo."},
                            {"t": "Igual en pronación forzada para acercar el PIN a la placa volar.", "ok": False, "next": "n3", "fb": "Acercar el PIN a la placa volar arriesga atraparlo bajo el implante."},
                            {"t": "El PIN no pasa cerca del radio proximal.", "ok": False, "next": "n3", "fb": "El PIN rodea exactamente el cuello y tercio proximal del radio dentro del supinador."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: elegiste el plano subcutáneo ideal para el cúbito, aplicaste la regla de pronación y respeto del LUCL en Kocher y contrastaste con la supinación obligada en Henry volar.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos del orgullo de todo cirujano ortopedista: los abordajes quirúrgicos clásicos y sus planos internerviosos. Si conoces qué dos músculos separas, qué nervio inerva a cada uno y qué vaso o nervio acecha a cinco centímetros de tu bisturí, vas a operar con calma, limpieza y seguridad en cualquier anatomía.",
                "puentes": [
                    "Empecemos definiendo el plano internervioso verdadero y recorriendo el hombro y húmero desde el deltopectoral hasta el nervio radial.",
                    "Pasemos al codo y antebrazo con la dupla esencial: Kocher lateral en pronación y Henry volar en supinación para blindar siempre el PIN.",
                    "Entremos a los cuatro abordajes clásicos de la cadera: el doble plano de Smith-Petersen, los cinco centímetros sagrados de Hardinge y el ciático en Kocher-Langenbeck.",
                    "Recorramos el fémur, la rodilla parapatelar medial y la meseta tibial protegiendo el nervio peroneo común y la arteria tibial anterior.",
                    "Bajemos al tobillo y calcáneo: peroneo superficial, el abordaje posterolateral con escudo del FHL y el seno del tarso.",
                    "Completemos el panorama con la corona mortis en Stoppa de pelvis y los planos seguros de Smith-Robinson y columna posterior.",
                    "Cerremos con la disciplina de partes blandas: puentes cutáneos de seis a siete centímetros y sutura atraumática de Allgöwer-Donati.",
                ],
                "cierre": "Excelente repaso anatómico-quirúrgico. Antes de cada cirugía haz siempre el hábito de repasar en voz alta tu plano internervioso y el nervio en peligro de ese día. Cerramos ahora todo el año de R2 con nuestra última clase: Metodología de la Investigación y Protocolo de Tesis.",
            },
        },

        # =====================================================================
        # TEMA 5: Metodología de la investigación y protocolo de tesis
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-col-metodologia-tesis",
            "titulo": "Metodología de la investigación y protocolo de tesis",
            "anio": "R2",
            "bloque": 7,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "PICO/FINER, niveles de evidencia, sesgos, bioestadística y ética",
            "minutos": 18,
            "preguntaInicial": "Un ensayo clínico aleatorizado en ortopedia reporta que la técnica A mejoró el puntaje de dolor EVA en 0.4 puntos más que la técnica B con una p = 0.01 (estadísticamente significativa): ¿debes cambiar tu práctica quirúrgica o qué concepto clínico (MCID) debes revisar primero?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "En segundo año de residencia no solo operas y haces guardias: construyes tu protocolo de tesis de especialidad y lees críticamente la literatura científica que guiará tus decisiones durante treinta años de práctica. Dominar la formulación PICO/FINER, la jerarquía de evidencia, la detección de sesgos, la selección correcta de pruebas estadísticas y la ética en investigación te convierte en un ortopedista científico capaz de distinguir ciencia real de ruido comercial.",
                "secciones": [
                    {
                        "titulo": "De la idea al protocolo de tesis: pregunta PICO, criterios FINER e hipótesis",
                        "rotulos": [
                            "Estructura PICO de una pregunta clínica investigable",
                            "Criterios FINER para evaluar si tu tesis realmente se puede terminar en R4",
                            "Hipótesis nula (H0) frente a alterna (H1) y definición de variables",
                        ],
                        "puntos": [
                            "El 80% de las tesis de residencia que se atascan o nunca se publican fracasan en el primer paso: tener una pregunta vaga ('resultados del clavo en tibia'). Transforma siempre tu idea clínica en una pregunta estructurada con el formato PICO: P (Población exacta: criterios de inclusión y exclusión claros, p. ej. adultos >18 años con fractura diafisaria cerrada de tibia AO 42A–C), I (Intervención o exposición: abordaje suprapatelar), C (Comparador: abordaje infrapatelar estándar) y O (Outcome o desenlace primario medible con una escala validada y tiempo definido: dolor anterior de rodilla medido por escala visual analógica EVA a los 12 meses).",
                            "Antes de redactar una sola página, pasa tu pregunta por el filtro FINER: Factible (¿tengo suficientes pacientes reales en mi hospital durante 12–18 meses, tiempo, tutor y recursos para completar la muestra?), Interesante, Novedosa (confirmada tras búsqueda sistemática en PubMed/Cochrane), Ética y Relevante para los pacientes. Una tesis de R2–R4 modesta, factible y metodológicamente impecable vale cien veces más que un protocolo gigantesco imposible de reclutar.",
                            "Traduce tu pregunta en una hipótesis nula (H0: no existe diferencia real entre la intervención y el comparador) y una hipótesis alterna (H1: sí existe diferencia), definiendo operativamente cada variable según su escala de medición: cualitativa nominal (sexo, tipo de fractura), cualitativa ordinal (escala de Kellgren-Lawrence, ASIA), cuantitativa discreta (número de tornillos) o cuantitativa continua (edad, grados de flexión, puntaje KOOS/DASH).",
                        ],
                        "figura": fig_svg("r2-col-metodologia", "Estructura PICO/FINER, jerarquía de diseños, sesgos, elección de pruebas estadísticas y ética de investigación."),
                    },
                    {
                        "titulo": "Diseños de estudio y pirámide de niveles de evidencia en ortopedia",
                        "rotulos": [
                            "Estudios experimentales (ECA) frente a observacionales (cohorte, casos y controles, transversal)",
                            "Niveles de evidencia I a V de JBJS / Oxford CEBM",
                            "Guías internacionales de reporte: CONSORT, STROBE y PRISMA",
                        ],
                        "puntos": [
                            "El diseño del estudio dicta directamente qué tipo de conclusiones causales puedes afirmar: en el nivel más alto de evidencia clínica (Nivel I) se sitúan los Ensayos Clínicos Aleatorizados (ECA) de alta calidad y las Revisiones Sistemáticas con Metaanálisis de ECA, donde el investigador asigna al azar la intervención controlando factores confusores conocidos y desconocidos. En el Nivel II se ubican los estudios de COHORTE PROSPECTIVA (siguen en el tiempo a pacientes expuestos y no expuestos midiendo incidencia y Riesgo Relativo —RR—) y ECA de menor calidad (<80% seguimiento). En el Nivel III están los estudios de cohorte retrospectiva y los estudios de CASOS Y CONTROLES (parten del desenlace —p. ej. pacientes con infección FRI frente a controles sin FRI— mirando hacia atrás para calcular la razón de momios u Odds Ratio —OR—, ideales para eventos raros o lentos).",
                            "En el Nivel IV se sitúan los estudios transversales (foto instantánea de prevalencia) y las series de casos sin grupo control (muy frecuentes en ortopedia histórica, pero incapaces de probar superioridad de una técnica frente a otra), y en el Nivel V la opinión de expertos y reportes de caso aislados.",
                            "Al redactar tu protocolo o artículo científico, sigue obligatoriamente la lista de verificación internacional correspondiente (red EQUATOR): CONSORT para ensayos aleatorizados, STROBE para estudios observacionales (cohorte, casos y controles, transversales), PRISMA para revisiones sistemáticas y metaanálisis, y STARD para estudios de exactitud de pruebas diagnósticas.",
                        ],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Pirámide de niveles de evidencia I a V y aplicación crítica de la medicina basada en evidencia en cirugía ortopédica."),
                    },
                    {
                        "titulo": "Sesgos, factores de confusión y cómo blindar la validez interna",
                        "rotulos": [
                            "Sesgo de selección, sesgo de información/recuerdo, detección y desgaste",
                            "Factor de confusión frente a sesgo y estrategias para controlarlos",
                            "Análisis por intención de tratar (ITT) frente a análisis por protocolo",
                        ],
                        "puntos": [
                            "Un error aleatorio se reduce aumentando el tamaño de la muestra, pero un SESGO (error sistemático en el diseño o medición) arruina el estudio sin importar si incluyes diez mil pacientes. Los cuatro sesgos más frecuentes en literatura ortopédica son: 1) sesgo de SELECCIÓN (los grupos no eran comparables desde el inicio, p. ej. operar con placa a los jóvenes y con yeso a los ancianos); 2) sesgo de INFORMACIÓN o RECUERDO (los pacientes con dolor recuerdan distinto sus exposiciones previas); 3) sesgo de DETECCIÓN/OBSERVADOR (el cirujano que operó evalúa subjetivamente su propia radiografía o puntaje clínico sin cegamiento); y 4) sesgo de DESGASTE o pérdida de seguimiento ('attrition bias': si pierdes >20% de los pacientes al año, quienes no regresaron suelen ser los que tuvieron complicaciones o mal resultado).",
                            "Un FACTOR DE CONFUSIÓN es una tercera variable asociada tanto a la exposición como al desenlace que distorsiona falsamente la relación (ejemplo clásico: comparar clavo vs yeso sin ajustar por tabaquismo o edad). Se controla en el diseño mediante aleatorización, restricción o emparejamiento, y en el análisis estadístico mediante estratificación o regresión multivariable.",
                            "En un ensayo clínico aleatorizado, exige siempre que el análisis principal sea por INTENCIÓN DE TRATAR (ITT: cada paciente se analiza en el grupo al que fue asignado originalmente al azar aunque haya cruzado de grupo o abandonado), porque preserva el balance de la aleatorización y refleja la eficacia real práctica; analizar solo 'por protocolo' infla artificialmente los resultados.",
                        ],
                        "figura": fig_svg("r2-col-metodologia", "Identificación de sesgos mayores y estrategias metodológicas para proteger la validez interna y externa."),
                    },
                    {
                        "titulo": "Exactitud de pruebas diagnósticas: sensibilidad, especificidad, VPP y curvas ROC",
                        "rotulos": [
                            "Sensibilidad ('SnNout') y Especificidad ('SpPin') como propiedades intrínsecas",
                            "Valor Predictivo Positivo (VPP) y Negativo (VPN): dependencia de la prevalencia",
                            "Razones de verosimilitud (LR+ / LR-) y área bajo la curva ROC (AUC)",
                        ],
                        "puntos": [
                            "Todo residente debe construir en segundos una tabla de contingencia 2×2 (Verdaderos Positivos VP, Falsos Positivos FP, Falsos Negativos FN, Verdaderos Negativos VN) para evaluar maniobras como Lachman, Spurling o marcadores como PCR. La SENSIBILIDAD = VP / (VP + FN) mide la capacidad de detectar a los realmente enfermos: una prueba con altísima sensibilidad sirve para DESCARTAR cuando sale negativa ('SnNout': Sensitive test Negative rules OUT, como las reglas de Ottawa o Lachman). La ESPECIFICIDAD = VN / (VN + FP) mide la capacidad de identificar a los sanos: una prueba con altísima especificidad sirve para CONFIRMAR cuando sale positiva ('SpPin': Specific test Positive rules IN, como el pivot-shift o Lasègue cruzado).",
                            "Mientras la sensibilidad y la especificidad son propiedades intrínsecas de la prueba, el VALOR PREDICTIVO POSITIVO —VPP = VP / (VP + FP)— y el VALOR PREDICTIVO NEGATIVO —VPN = VN / (VN + FN)— dependen fuertemente de la PREVALENCIA de la enfermedad en la población evaluada: a mayor prevalencia aumenta el VPP y baja el VPN; en una población de bajísima prevalencia incluso una prueba con 95% de especificidad generará muchos falsos positivos.",
                            "Las razones de verosimilitud (Likelihood Ratios: LR+ = Sensibilidad / [1 - Especificidad]; LR- = [1 - Sensibilidad] / Especificidad) son independientes de la prevalencia y permiten calcular la probabilidad posprueba (un LR+ >10 confirma poderosamente y un LR- <0.1 descarta poderosamente). Para pruebas cuantitativas continuas (como PCR o ángulo MDA), la curva ROC grafica sensibilidad frente a (1 - especificidad): un área bajo la curva (AUC) de 0.5 equivale a lanzar una moneda, >0.8 es buena y >0.9 excelente.",
                        ],
                        "figura": fig_svg("r2-col-metodologia", "Interpretación clínica de tablas 2×2, valores predictivos dependientes de prevalencia y pruebas estadísticas."),
                        "ejercicio": {
                            "pregunta": "La maniobra de pivot-shift tiene sensibilidad moderada en consulta (~40–50%) pero especificidad de ~98% para rotura del LCA. Si un paciente tiene un pivot-shift claramente NEGATIVO en consulta despierto, ¿descartas rotura del LCA?",
                            "respuesta": "NO: por su especificidad altísima sirve para CONFIRMAR cuando es positivo ('SpPin'), pero su sensibilidad baja en el paciente despierto implica muchos falsos negativos; para descartar usas Lachman ('SnNout') y RM.",
                        },
                    },
                    {
                        "titulo": "Bioestadística práctica: elección de pruebas, poder, error alfa/beta y MCID",
                        "rotulos": [
                            "Distribución normal (paramétrica) frente a no normal (no paramétrica) y categóricas",
                            "Error tipo I (alfa), error tipo II (beta), poder estadístico (80%) y tamaño de muestra",
                            "Significancia estadística (p <0.05) frente a relevancia clínica (MCID y NNT)",
                        ],
                        "puntos": [
                            "Elegir la prueba estadística correcta en tu tesis depende de DOS preguntas simples: tipo de variable y normalidad de la distribución (evaluada con Shapiro-Wilk o Kolmogorov-Smirnov). Para variables CUANTITATIVAS con distribución NORMAL (resumidas con Media ± Desviación Estándar): usa t de Student (2 grupos independientes; t pareada para antes/después) o ANOVA (>=3 grupos). Para variables CUANTITATIVAS NO NORMALES u ORDINALES (resumidas con Mediana y Rango Intercuartílico RIC): usa pruebas no paramétricas —U de Mann-Whitney (2 grupos independientes), Wilcoxon (pareados) o Kruskal-Wallis (>=3 grupos)—. Para variables CATEGÓRICAS (porcentajes/frecuencias): usa Chi-cuadrada de Pearson (o prueba exacta de Fisher si hay frecuencias esperadas <5) y McNemar para categóricas pareadas.",
                            "Comprende el cálculo del tamaño de muestra para no hacer una tesis 'subpotenciada': el ERROR TIPO I (alfa, fijado habitualmente en 0.05) es la probabilidad de encontrar una diferencia falsa cuando realmente no existe (falso positivo); el ERROR TIPO II (beta, fijado habitualmente en 0.20) es la probabilidad de NO detectar una diferencia real por tener muy pocos pacientes (falso negativo). El PODER ESTADÍSTICO equivale a 1 - beta (mínimo estándar 80% o 0.80): para aumentar el poder debes aumentar el tamaño muestral (n), usar mediciones más precisas con menor desviación estándar o buscar diferencias clínicas mayores.",
                            "Por último, jamás confundas significancia estadística (p <0.05) con importancia clínica: con una muestra enorme (n = 5,000), una diferencia diminuta de 0.4 puntos en una escala de dolor de 10 puntos puede arrojar p = 0.001 sin que ningún paciente note la diferencia en su vida diaria. En investigación ortopédica moderna se evalúan siempre el Intervalo de Confianza del 95% (IC 95%), la Diferencia Mínima Clínicamente Importante (MCID, p. ej. ~1.5–2 puntos en EVA o ~10 puntos en DASH/KOOS/ODI), el Estado de Síntomas Aceptable para el Paciente (PASS) y el Número Necesario a Tratar (NNT = 1 / Reducción Absoluta de Riesgo).",
                        ],
                        "figura": fig_svg("r2-col-metodologia", "Guía rápida de selección de pruebas paramétricas, no paramétricas, categóricas, poder estadístico y MCID."),
                    },
                    {
                        "titulo": "Escalas funcionales ortopédicas (PROMs) y ética en la investigación clínica",
                        "rotulos": [
                            "PROMs validados esenciales en ortopedia (DASH, Constant, KOOS, IKDC, ODI, EQ-5D)",
                            "Principios éticos (Belmont, Helsinki) y marco normativo mexicano (NOM-012-SSA3)",
                            "Consentimiento informado, privacidad de datos y conflictos de interés",
                        ],
                        "puntos": [
                            "La ortopedia basada en evidencia evalúa hoy los resultados a través de los ojos del paciente mediante Desenlaces Reportados por el Paciente (PROMs) validados al español: DASH o QuickDASH (miembro superior global), Constant-Murley y ASES/WOSI (hombro), KOOS, IKDC y Lysholm (rodilla deportiva/artrosis), Harris Hip Score y HOOS (cadera), AOFAS/FAAM (tobillo y pie), Oswestry Disability Index —ODI— y NDI (columna lumbar y cervical) y EQ-5D o SF-36 (calidad de vida general). Elegir un PROM validado como desenlace primario eleva inmediatamente la publicabilidad de tu tesis.",
                            "Toda investigación en seres humanos se rige por tres principios éticos universales del Informe Belmont y la Declaración de Helsinki: Respeto por las personas (autonomía y consentimiento informado libre), Beneficencia (maximizar beneficios y minimizar riesgos) y Justicia (selección equitativa de sujetos). En México, el marco legal obligatorio incluye el Reglamento de la Ley General de Salud en Materia de Investigación para la Salud y la NOM-012-SSA3-2012, clasificando los proyectos en investigación sin riesgo (estudios retrospectivos de expedientes anonimizados), riesgo mínimo y riesgo mayor que el mínimo.",
                            "NINGÚN protocolo de tesis puede recolectar un solo dato ni publicar una radiografía clínica sin contar primero con la aprobación escrita del Comité Local de Investigación y del Comité de Ética en Investigación de tu sede, anonimización estricta de datos personales (LFPDPPP) y declaración transparente de cualquier conflicto de interés con la industria de implantes.",
                        ],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Principios éticos de Helsinki, Belmont y NOM-012-SSA3 aplicados a protocolos de investigación ortopédica."),
                    },
                    {
                        "titulo": "Ruta práctica para escribir y publicar tu tesis desde R2 hasta R4",
                        "rotulos": [
                            "Cronograma realista R2–R3–R4 y estructura IMRyD del manuscrito",
                            "Gestores bibliográficos y búsqueda estructurada en PubMed (términos MeSH)",
                            "Cierre del currículum completo de Traumatología y Ortopedia R2",
                        ],
                        "puntos": [
                            "Planifica tu tesis como un proyecto de ingeniería con hitos concretos: en R2 defines la pregunta PICO/FINER, realizas búsqueda sistemática con términos MeSH en PubMed y sometes el protocolo al Comité de Ética; en R3 recolectas ordenadamente tu base de datos anonimizada (usando REDCap o hojas con validación estricta evitando texto libre); y al inicio de R4 ejecutas el análisis estadístico, redactas en formato IMRyD (Introducción, Métodos, Resultados y Discusión) y envías el manuscrito a una revista indexada.",
                            "Utiliza desde el primer día un gestor bibliográfico gratuito como Zotero o Mendeley para no perder jamás una cita y evitar errores de formato Vancouver.",
                            "Con esta clase culminas los 35 temas completos de Traumatología y Ortopedia R2: desde trauma complejo articular y ortopedia pediátrica hasta infecciones, deporte, columna, metabolismo óseo, abordajes clásicos y método científico.",
                        ],
                        "figura": fig_svg("r2-col-cierre-r2", "Integración completa de los siete bloques de TyO R2 rumbo a la autonomía quirúrgica de R3."),
                    },
                ],
                "guias": [
                    {"nombre": "EQUATOR Network / PubMed — CONSORT, STROBE and PRISMA Reporting Guidelines", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33782057/"},
                    {"nombre": "DOF México — Norma Oficial Mexicana NOM-012-SSA3-2012 (Criterios para la ejecución de proyectos de investigación para la salud en seres humanos)", "anio": 2013, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5284148&fecha=04/01/2013"},
                    {"nombre": "PubMed — Minimal Clinically Important Difference (MCID) and Patient-Reported Outcomes in Orthopaedic Surgery", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32324614/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Qué significan los acrónimos PICO y FINER al formular el protocolo de tesis?", "PICO: Paciente, Intervención, Comparador, Outcome (desenlace). FINER: Factible, Interesante, Novedoso, Ético, Relevante."),
                card(2, "¿Qué medida de asociación se calcula en un estudio de cohorte frente a un estudio de casos y controles?", "En cohorte: Riesgo Relativo (RR) e incidencia. En casos y controles: Razón de Momios u Odds Ratio (OR)."),
                card(3, "¿Qué significan las guías CONSORT, STROBE y PRISMA?", "CONSORT: ensayos clínicos aleatorizados; STROBE: estudios observacionales (cohorte, casos y controles, transversales); PRISMA: revisiones sistemáticas y metaanálisis."),
                card(4, "¿Cuál es el objetivo del análisis por intención de tratar (ITT) en un ensayo aleatorizado?", "Analizar a cada paciente en su grupo asignado originalmente al azar (aunque cambie de tratamiento) para preservar el balance de la aleatorización y evitar sesgo de desgaste."),
                card(5, "Explica las mnemotecnias 'SnNout' y 'SpPin' para pruebas diagnósticas.", "SnNout: prueba muy SENSIBLE, si sale NEGATIVA descarta enfermedad (OUT). SpPin: prueba muy ESPECÍFICA, si sale POSITIVA confirma enfermedad (IN)."),
                card(6, "¿De qué factor epidemiológico dependen el Valor Predictivo Positivo (VPP) y Negativo (VPN)?", "De la PREVALENCIA de la enfermedad en la población evaluada (a diferencia de sensibilidad, especificidad y LR, que son intrínsecos)."),
                card(7, "¿Qué pruebas estadísticas comparan 2 grupos independientes con variable cuantitativa NORMAL frente a NO NORMAL?", "Normal (media ± DE): t de Student independiente. No normal u ordinal (mediana y RIC): U de Mann-Whitney."),
                card(8, "¿Qué pruebas estadísticas comparan >=3 grupos independientes con variable cuantitativa NORMAL vs NO NORMAL?", "Normal: ANOVA de una vía. No normal: Kruskal-Wallis."),
                card(9, "¿Qué prueba compara variables cualitativas/categóricas en una tabla de contingencia y cuándo se usa Fisher?", "Chi-cuadrada de Pearson; se usa la prueba exacta de Fisher cuando existen frecuencias esperadas menores de 5 en alguna celda."),
                card(10, "Define Error tipo I (alfa), Error tipo II (beta) y Poder estadístico.", "Error tipo I (alfa, 0.05): falso positivo (rechazar H0 verdadera). Error tipo II (beta, 0.20): falso negativo. Poder = 1 - beta (mínimo estándar 80%)."),
                card(11, "¿Qué es el MCID y por qué un valor p <0.05 no garantiza utilidad clínica?", "Diferencia Mínima Clínicamente Importante: el cambio mínimo que el paciente percibe como beneficioso; con muestras gigantes una diferencia trivial puede dar p <0.05 sin superar el MCID."),
                card(12, "¿Cuáles son los tres principios éticos del Informe Belmont y la norma mexicana de investigación en salud?", "Principios: Respeto por las personas, Beneficencia y Justicia. Norma mexicana obligatoria: NOM-012-SSA3-2012 (+ aprobación de Comité de Ética)."),
            ],
            "preguntas": [
                preg(1, "Un ensayo clínico aleatorizado con 2,400 pacientes compara dos diseños de placa de radio distal y encuentra que la placa A logró un puntaje DASH de 14.2 frente a 16.0 con la placa B (diferencia de 1.8 puntos, p = 0.008). Sabiendo que el MCID validado del DASH es de ~10 puntos, ¿cómo interpretas este resultado?", [
                    ("Es estadísticamente significativo (p <0.05) debido al gran tamaño muestral, pero NO es clínicamente relevante porque la diferencia de 1.8 puntos está muy por debajo del MCID (10 puntos).", True, "Correcto: distinguir significancia estadística de relevancia clínica (MCID) evita cambiar de implante por diferencias imperceptibles para el paciente."),
                    ("Demuestra una superioridad clínica abrumadora que obliga a retirar del mercado la placa B.", False, "1.8 puntos en una escala de 0 a 100 son clínicamente imperceptibles."),
                    ("Significa que el estudio tuvo un error tipo II por falta de muestra.", False, "Con 2,400 pacientes encontró p = 0.008; no hubo falta de poder."),
                    ("Demuestra que el puntaje DASH es una variable nominal.", False, "DASH es una escala cuantitativa continua de 0 a 100."),
                ]),
                preg(2, "Quieres estudiar en tu tesis los factores de riesgo para una complicación muy infrecuente: la artritis séptica postartroscopía de rodilla (incidencia <0.2%). ¿Qué diseño de estudio es el más eficiente y factible durante tu residencia, y qué medida de asociación calcularás?", [
                    ("Estudio de casos y controles (comparando casos confirmados de artritis séptica frente a controles operados sin infección) calculando Odds Ratio (OR).", True, "Correcto: los estudios de casos y controles son el diseño ideal para enfermedades raras y utilizan Odds Ratio."),
                    ("Ensayo clínico aleatorizado induciendo artritis séptica al azar.", False, "Absolutamente antiético e imposible."),
                    ("Estudio de cohorte prospectiva de 6 meses en un solo hospital esperando juntar 100 infecciones.", False, "Con 0.2% de incidencia necesitarías operar 50,000 pacientes para reunir 100 casos; totalmente infactible (falla FINER)."),
                    ("Reporte de un solo caso clínico calculando Riesgo Relativo.", False, "Un reporte de caso no tiene grupo control ni permite calcular RR."),
                ]),
                preg(3, "En tu tesis comparas el puntaje de dolor EVA (escala 0–10 que NO sigue distribución normal según la prueba de Shapiro-Wilk) entre dos grupos independientes de pacientes (abordaje A vs abordaje B). ¿Cómo debes resumir los datos y qué prueba estadística debes aplicar?", [
                    ("Resumir con Mediana y Rango Intercuartílico (RIC) y comparar con la prueba no paramétrica U de Mann-Whitney.", True, "Correcto: las variables cuantitativas/ordinales sin distribución normal se describen con mediana/RIC y se comparan con Mann-Whitney para 2 grupos independientes."),
                    ("Resumir con Media ± Desviación Estándar y comparar con prueba t de Student.", False, "Aplica solo para variables cuantitativas con distribución normal."),
                    ("Comparar con prueba de Chi-cuadrada.", False, "Chi-cuadrada es para variables categóricas (frecuencias/porcentajes)."),
                    ("Comparar con ANOVA paramétrico de tres vías.", False, "ANOVA exige distribución normal y se usa para >=3 grupos."),
                ]),
                preg(4, "Un investigador compara la tasa de consolidación (Sí / No) entre dos grupos pequeños de 12 pacientes cada uno; al construir la tabla 2×2 una de las celdas tiene una frecuencia esperada de 3. ¿Qué prueba estadística es la más apropiada?", [
                    ("Prueba exacta de Fisher.", True, "Correcto: cuando se comparan variables categóricas en muestras pequeñas con frecuencias esperadas <5, la prueba exacta de Fisher sustituye a la Chi-cuadrada."),
                    ("Prueba t de Student pareada.", False, "Es para variables cuantitativas continuas normales."),
                    ("Regresión de Cox.", False, "Se utiliza para análisis de supervivencia (tiempo al evento)."),
                    ("Prueba de Kruskal-Wallis.", False, "Es para variables cuantitativas no normales en >=3 grupos."),
                ]),
                preg(5, "Un ensayo clínico aleatorizado sobre reparación de manguito rotador incluyó 80 pacientes, pero el 35% de los pacientes del grupo conservador abandonaron el seguimiento y nunca regresaron a la cita final; los autores solo analizaron a quienes terminaron el protocolo. ¿Qué sesgo amenaza gravemente las conclusiones?", [
                    ("Sesgo de desgaste ('attrition bias') agravado por no realizar análisis por intención de tratar (ITT).", True, "Correcto: pérdidas >20% (especialmente asimétricas entre grupos) destruyen el balance de la aleatorización y sesgan fuertemente los resultados."),
                    ("Sesgo de recuerdo retrospectivo exclusivamente.", False, "Es un ensayo prospectivo con pérdida de seguimiento."),
                    ("Error de precisión de los rayos X.", False, "El problema central es la pérdida asimétrica de seguimiento >20%."),
                    ("Ningún sesgo porque todavía quedaron 52 pacientes.", False, "Una pérdida del 35% invalida el Nivel I del estudio."),
                ]),
                preg(6, "Una nueva prueba serológica para infección articular tiene 95% de sensibilidad y 95% de especificidad. Si la aplicas masivamente como cribado en una población sana con prevalencia real de infección de apenas 0.5%, ¿qué ocurrirá con su Valor Predictivo Positivo (VPP)?", [
                    ("El VPP será muy BAJO (la gran mayoría de los resultados positivos serán falsos positivos porque el VPP cae drásticamente cuando la prevalencia es muy baja).", True, "Correcto: a muy baja prevalencia (0.5%), un 5% de falsos positivos en 99.5% de sanos supera ampliamente a los verdaderos positivos."),
                    ("El VPP será exactamente del 95% en cualquier población.", False, "Sensibilidad y especificidad son fijas, pero VPP y VPN dependen directamente de la prevalencia."),
                    ("El VPP subirá al 99.9%.", False, "Al contrario, es el VPN el que se acerca al 99.9% en baja prevalencia."),
                    ("La sensibilidad caerá al 5%.", False, "La sensibilidad es una propiedad intrínseca independiente de la prevalencia."),
                ]),
                preg(7, "En un estudio con solo 15 pacientes por grupo no se encuentra diferencia estadística (p = 0.24) entre dos técnicas quirúrgicas, aunque la diferencia clínica observada era del 25%. ¿Qué tipo de error estadístico probablemente ocurrió por falta de tamaño muestral?", [
                    ("Error tipo II (beta: falso negativo por bajo poder estadístico al tener una muestra demasiado pequeña).", True, "Correcto: 'la ausencia de evidencia no es evidencia de ausencia'; un estudio subpotenciado falla en detectar diferencias reales (error beta)."),
                    ("Error tipo I (alfa: falso positivo).", False, "El error tipo I ocurre cuando encuentras p <0.05 por puro azar sin existir diferencia real."),
                    ("Sesgo de publicación.", False, "Es un fenómeno de revistas científicas, no de poder estadístico interno."),
                    ("Correlación perfecta de Pearson.", False, "No guarda relación."),
                ]),
                preg(8, "Antes de revisar los expedientes clínicos de los últimos 5 años de tu hospital para tu tesis retrospectiva sobre fracturas de pilón tibial, ¿qué requisito ético-normativo es indispensable cumplir según la NOM-012-SSA3-2012?", [
                    ("Someter el protocolo y obtener aprobación escrita del Comité de Investigación y del Comité de Ética en Investigación de la institución, garantizando anonimización estricta de los datos.", True, "Correcto: incluso los estudios retrospectivos 'sin riesgo' requieren registro, aprobación institucional del Comité de Ética y protección de confidencialidad."),
                    ("Ninguno, porque los estudios retrospectivos de expedientes no requieren aprobación de comités.", False, "Error común: todo proyecto de investigación en salud requiere dictamen del Comité de Ética/Investigación."),
                    ("Publicar los nombres completos y teléfonos de los pacientes en la tabla 1 para transparencia.", False, "Viola gravemente la confidencialidad y la ley de protección de datos personales."),
                    ("Pedir permiso solo de palabra al residente de mayor jerarquía.", False, "Carece de validez legal y ética."),
                ]),
            ],
            "caso": {
                "titulo": "Diseño de tu protocolo de tesis de especialidad en R2",
                "intro": "Tu profesor titular te pide entregar al final del semestre el protocolo de tesis de especialidad. Te apasiona el trauma tibial y te gustaría comparar el dolor anterior de rodilla tras clavo tibial suprapatelar frente a infrapatelar en tu hospital.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "En tu sede se operan aproximadamente 60 fracturas cerradas de tibia al año con ambos abordajes (30 suprapatelares y 30 infrapatelares) y ya existe registro de seguimiento en consulta externa. ¿Cómo formulas tu pregunta PICO y tu desenlace primario?",
                        "opciones": [
                            {"t": "P: adultos >18 años con fractura diafisaria de tibia enclavada; I: abordaje suprapatelar; C: abordaje infrapatelar; O: dolor anterior de rodilla (escala EVA y puntaje funcional KOOS/Lysholm) a los 12 meses postoperatorios.", "ok": True, "next": "n2", "fb": "Exacto: pregunta específica, medible con PROM validado, con temporalidad exacta y completamente factible (FINER) en tu sede."},
                            {"t": "¿Es mejor el clavo suprapatelar para todo en la tibia?", "ok": False, "next": "n1", "fb": "Demasiado vaga: carece de población delimitada, comparador explícito y desenlace objetivo medible."},
                            {"t": "Comparar la supervivencia a 20 años de prótesis de rodilla tras clavo suprapatelar.", "ok": False, "next": "n1", "fb": "Infactible para una tesis de 2 años de residencia (viola el criterio 'F' de FINER)."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Diseñas una cohorte prospectiva (o ECA piloto) y antes de recolectar el primer dato debes calcular cuántos pacientes necesitas y qué trámite normativo sigue. ¿Qué haces?",
                        "opciones": [
                            {"t": "Calcular el tamaño muestral formal (alfa 0.05, poder 80% buscando detectar al menos el MCID en dolor/KOOS + 15–20% por pérdidas), redactar el consentimiento informado y obtener aprobación escrita de los Comités de Investigación y Ética (NOM-012-SSA3).", "ok": True, "next": "n3", "fb": "Correcto: el cálculo muestral basado en el MCID evita un estudio subpotenciado y la aprobación ética previa es obligatoria por ley."},
                            {"t": "Empezar a recolectar pacientes hoy mismo y pedir aprobación al Comité de Ética cuando ya tengas los resultados listos.", "ok": False, "next": "n2", "fb": "Las aprobaciones éticas jamás son retroactivas y ninguna revista científica seria aceptará un estudio prospectivo sin dictamen previo."},
                            {"t": "Incluir arbitrariamente solo 8 pacientes por grupo sin cálculo muestral.", "ok": False, "next": "n2", "fb": "Altísimo riesgo de error tipo II (falso negativo por bajo poder estadístico)."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Al terminar el seguimiento de 12 meses tienes 32 pacientes por grupo (pérdida <10%). La prueba de Shapiro-Wilk muestra que el puntaje EVA de dolor NO tiene distribución normal, mientras que el puntaje KOOS SÍ sigue distribución normal. ¿Qué pruebas estadísticas aplicas?",
                        "opciones": [
                            {"t": "Para EVA (no normal): Mediana/RIC y prueba U de Mann-Whitney; para KOOS (normal): Media ± DE y prueba t de Student independiente (reportando IC 95% y verificando si la diferencia supera el MCID).", "ok": True, "next": "fin", "fb": "Excelente: emparejas exactamente cada variable con su prueba paramétrica o no paramétrica e interpretas relevancia clínica real."},
                            {"t": "Aplicar prueba t de Student y Chi-cuadrada a todas las variables sin importar normalidad ni escala.", "ok": False, "next": "n3", "fb": "Viola los supuestos estadísticos y mezcla pruebas categóricas con continuas."},
                            {"t": "Ocultar los resultados si el valor p sale mayor de 0.05.", "ok": False, "next": "n3", "fb": "Un resultado negativo bien diseñado tiene enorme valor científico y evita el sesgo de publicación."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: construiste una pregunta PICO/FINER sólida, cumpliste cálculo muestral y ética NOM-012-SSA3, y seleccionaste las pruebas estadísticas y criterios MCID exactos para tu tesis.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Llegamos a la última clase de todo el temario de Traumatología y Ortopedia R2: Metodología de la Investigación y Protocolo de Tesis. Hoy vas a aprender a convertir una buena duda clínica de quirófano en un protocolo sólido con PICO y FINER, a detectar sesgos en cualquier artículo y a elegir sin dudas tu prueba estadística.",
                "puentes": [
                    "Empecemos transformando una idea clínica en una pregunta PICO precisa y filtrándola con los criterios FINER.",
                    "Repasemos los niveles de evidencia del uno al cinco y las guías internacionales de reporte CONSORT, STROBE y PRISMA.",
                    "Aprendamos a cazar sesgos, factores de confusión y a entender por qué manda el análisis por intención de tratar.",
                    "Dominemos las tablas dos por dos: SnNout, SpPin, valores predictivos dependientes de prevalencia y curvas ROC.",
                    "Pasemos a la bioestadística práctica: elegir entre t de Student, Mann-Whitney y Fisher, calcular el poder y exigir siempre el MCID.",
                    "Revisemos las escalas funcionales PROMs ortopédicas y el marco ético obligatorio de Helsinki, Belmont y la NOM-012-SSA3.",
                    "Cerremos trazando tu ruta realista de R2 a R4 para terminar, presentar y publicar tu tesis de especialidad.",
                ],
                "cierre": "¡Felicidades! Has completado los 35 temas y los siete bloques completos de Traumatología y Ortopedia R2. Tienes ahora un arsenal clínico, quirúrgico, pediátrico, deportivo, espinal y científico sólido para avanzar hacia R3 con criterio y seguridad.",
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r2_block(7, lessons)


if __name__ == "__main__":
    main()
