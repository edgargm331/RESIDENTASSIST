"""Generador de TyO R3 Bloque 3: Cirugía de Columna Vertebral (Nivel R3).
Produce apps/study/galeria/tyo-r3-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r3_helpers import card, fig_png, fig_svg, preg, save_r3_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r3-col-lumbar-algoritmo",
        "Patología degenerativa lumbar: microdiscectomía, estenosis y fusión TLIF/PLIF",
        "Hernia discal (85 % mejoría conservadora) · Estenosis (claudicación neurogénica) · Espondilolistesis",
        [
            ("Hernia Discal", "Paracentral L4-L5 comprime raíz L5 (descendente) · Foraminal L4-L5 comprime L4 (saliente)", "Indicación urgente: cauda equina (<24-48 h) o déficit motor progresivo. Electiva: radiculopatía concordante refractaria >6-8 semanas."),
            ("Estenosis Lumbar", "Claudicación neurogénica: empeora al extender/caminar, mejora al flexionar ('signo del carrito')", "Descompresión pura (laminectomía/ULBD preservando >50 % de facetas) si NO hay inestabilidad ni listesis móvil."),
            ("Espondilolistesis", "Degenerativa (L4-L5, arco intacto, mujeres >50 a) vs Ístmica (L5-S1, defecto pars interarticularis)", "Criterios de fusión: traslación >3-4 mm o angulación >10° en dinámicas, listesis grado >=II o facetectomía >50 %."),
            ("TLIF vs PLIF", "TLIF: abordaje unilateral transforaminal por triángulo de Kambin (menor retracción del saco tecal)", "PLIF: bilateral (mayor retracción radicular). Mantener lordosis segmentaria (caja anterior) evita desbalance sagital iatrogénico."),
        ],
        nota="La descompresión sin correlación clínico-radiológica es la principal causa de síndrome de espalda fallida; trata al paciente, no a la RM.",
    )
    write_clinical_svg(
        "r3-col-cervical-mielopatia",
        "Columna cervical degenerativa: radiculopatía, mielopatía y selección de abordaje",
        "Escala mJOA · ACDF anterior vs Laminoplastia/Laminectomía + fusión posterior",
        [
            ("Mielopatía (DCM)", "Torpeza fina de manos, marcha atáxica, hiperreflexia, Hoffmann, Babinski y clonus", "Escala mJOA: leve (15-17), moderada (12-14), grave (<=11). Moderada/grave tiene indicación quirúrgica para frenar deterioro."),
            ("Abordaje Anterior", "ACDF (1-3 niveles) o corpectomía: ideal en cifosis cervical, compresión anterior o radiculopatía", "Abordaje Smith-Robinson (plano entre ECM/carótida lateral y tráquea/esófago medial). Vigilar nervio laríngeo recurrente y disfagia."),
            ("Abordaje Posterior", "Laminoplastia (puerta abierta) o laminectomía + masas laterales: >=3 niveles CON lordosis", "La laminoplastia exige lordosis cervical conservada (>=0° a 10°) para que la médula migre posteriormente (efecto cuerda de arco)."),
            ("Complicaciones", "Parálisis de C5 (5-10 %, debilidad deltoides/bíceps a los 2-5 días) · Hematoma retrofaríngeo", "Hematoma cervical pos-ACDF con estridor o disnea: abrir la herida en la cama de inmediato antes de intentar reintubar."),
        ],
        nota="NUNCA hagas laminoplastia en columna cervical cifótica fija: la médula queda tensada sobre los cuerpos anteriores y empeora la mielopatía.",
    )
    write_clinical_svg(
        "r3-col-deformidades-lenke",
        "Deformidades espinales: Lenke en adolescencia, Scheuermann y balance sagital adulto",
        "Ángulo de Cobb · Madurez de Risser · Parámetros espinopélvicos PI, PT, SS, SVA",
        [
            ("Escoliosis (EIA)", "Curva estructural >10° + rotación vertebral · Progresión ligada a Cobb y potencial (Risser 0-2)", "Observación <25°; corsé TLSO en 25°-40° si esqueleto inmaduro; cirugía (fusión instrumentada) si Cobb >45°-50° torácico."),
            ("Sistema de Lenke", "6 tipos de curva (1-6) + modificador lumbar (A, B, C por CSVL) + modificador sagital (-, N, +)", "Curva estructural: no corrige a <25° en radiografías bending laterales o tiene cifosis regional >=20°."),
            ("Scheuermann", "Cifosis torácica rígida >45° con >=3 vértebras consecutivas acuñadas >=5° + nódulos de Schmorl", "Diferenciar de cifosis postural (flexible en hiperextensión). Cirugía solo en cifosis >70°-75° refractaria o déficit neurológico."),
            ("Balance Sagital", "Incidencia pélvica (PI) = PT + SS · Metas Schwab-SRS: PI-LL <10°, PT <20°-25°, SVA <5 cm", "El desbalance sagital positivo (SVA >5 cm) y el mismatch PI-LL son los mejores predictores de discapacidad y falla de unión proximal (PJK)."),
        ],
        nota="La incidencia pélvica (PI) es una constante anatómica tras la madurez; toda cirugía de deformidad del adulto se diseña alrededor de ella.",
    )
    write_clinical_svg(
        "r3-col-infeccion-tumor",
        "Infecciones vertebrales (piógena vs Pott) y metástasis espinales (SINS y NOMS)",
        "Biopsia antes de antibiótico en estables · Escala SINS (0-18) · Marco decisorio NOMS",
        [
            ("Espondilodiscitis", "Piógena (S. aureus #1): afecta disco precozmente, fiebre, PCR/VSG altas, extensión lumbar", "Mal de Pott (TB): respeta disco al inicio, diseminación subligamentaria multinivel, absceso frío del psoas, cifosis angular dorsal."),
            ("Manejo Infección", "Paciente estable sin sepsis: suspender antibiótico y tomar biopsia guiada por TC + hemocultivos", "Cirugía urgente si déficit neurológico progresivo, absceso epidural compresivo, sepsis refractaria o inestabilidad/cifosis severa."),
            ("Escala SINS (0-18)", "6 rubros: localización, dolor mecánico, lesión lítica/blástica, alineación, colapso, elementos post.", "0-6 estable · 7-12 potencialmente inestable (valoración quirúrgica) · 13-18 inestable (estabilización indicada)."),
            ("Marco NOMS", "Neurológico (Bilsky ESCC) · Oncológico (radiosensibilidad) · Mecánico (SINS) · Sistémico (pronóstico)", "Compresión epidural alta (ESCC 2-3) en tumor radiorresistente -> cirugía de separación + radiocirugía estereotáctica (SBRT)."),
        ],
        nota="En compresión medular metastásica aguda inicia dexametasona IV de inmediato y define estabilidad mecánica (SINS) antes de irradiar.",
    )
    write_clinical_svg(
        "r3-col-trauma-quirurgico",
        "Trauma vertebral quirúrgico: tornillos pediculares, fijación cervical y cifoplastia",
        "TLICS / AOSpine · Trayectoria pedicular segura · SLIC cervical · Aumentación vertebral",
        [
            ("AOSpine / TLICS", "Tipo A (compresión), Tipo B (banda de tensión), Tipo C (traslación/luxación) + estado neurológico", "TLICS >=5 o lesiones B/C requieren fijación quirúrgica; en estallido A3/A4 intacto valorar cifosis local y compromiso de canal."),
            ("Tornillo Pedicular", "Punto de entrada lumbar: intersección línea media transversa y borde lateral faceta superior", "Verificar paredes medial e inferior con palpador de bola: perforación medial daña saco tecal/raíz; inferior daña raíz saliente."),
            ("Columna Cervical", "Luxación facetaria con hernia discal extruida -> ACDF anterior primero para no empeorar la médula", "Fijación posterior con tornillos de masa lateral (técnica Magerl/Roy-Camille: 20°-30° lateral y cefálico para proteger arteria vertebral)."),
            ("Osteoporóticas", "Fractura por fragilidad con dolor incapacitante refractario >2-6 sem y edema en RM STIR", "Cifoplastia con balón crea cavidad y reduce fuga de cemento (PMMA) frente a vertebroplastia; siempre iniciar tratamiento antiosteoporótico."),
        ],
        nota="En trauma cervical bajo con luxación bilateral, descarta lesión de arteria vertebral (angio-TC) y evalúa el disco antes de reducir en quirófano.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Patología degenerativa lumbar
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-col-degenerativa-lumbar",
            "titulo": "Patología degenerativa lumbar",
            "anio": "R3",
            "bloque": 3,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Hernia discal lumbar, estenosis de canal, espondilolistesis y fusión PLIF/TLIF",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 58 años presenta dolor radicular en cara anterolateral de la pierna y dorso del pie con debilidad de dorsiflexión (3/5) tras 10 semanas de fisioterapia, además de claudicación al caminar 80 metros. En la RM se observa hernia paracentral L4-L5 asociada a estenosis central y espondilolistesis L4-L5 grado I que se desplaza 5 mm en radiografías dinámicas: ¿basta una microdiscectomía aislada o requiere descompresión más fusión TLIF?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La patología degenerativa lumbar representa la causa más frecuente de consulta quirúrgica en cirugía de columna y exige del residente de tercer año una integración rigurosa entre la anatomía neuroforaminal, la biomecánica segmentaria y la correlación clínico-radiológica. Hasta el 30–40 % de los adultos asintomáticos mayores de 40 años presentan protrusiones discales o cambios degenerativos en la resonancia magnética; por ello, operar una imagen sin correspondencia dermatómica o funcional conduce directamente al fracaso quirúrgico. En esta clase profundizarás en los criterios diagnósticos y quirúrgicos de la hernia discal lumbar (microdiscectomía), la estenosis del canal lumbar, la espondilolistesis degenerativa e ístmica y las indicaciones modernas de fusión intersomática posterior (PLIF) y transforaminal (TLIF).",
                "secciones": [
                    {
                        "h": "1. Cascada degenerativa de Kirkaldy-Willis y anatomía neuroforaminal aplicada",
                        "rotulos": ["Cascada degenerativa", "Raíz saliente vs descendente", "Correlación clínica"],
                        "puntos": [
                            "La degeneración lumbar evoluciona clásicamente en tres fases descritas por Kirkaldy-Willis: disfunción (desgarros anulares circunferenciales y sinovitis facetaria), inestabilidad (pérdida de altura discal, laxitud ligamentaria e hipertrofia del ligamento amarillo con traslación anormal) y reestabilización (osteofitosis marginal, esclerosis subcondral y estenosis rígida del canal).",
                            "Regla anatómica obligatoria de raíces lumbares: en un nivel lumbar típico (por ejemplo, L4-L5), la raíz de L4 sale debajo del pedículo de L4 (raíz saliente o foraminal), mientras que la raíz de L5 cruza el disco L4-L5 en el receso lateral antes de salir bajo el pedículo de L5 (raíz descendente o transeúnte).",
                            "En consecuencia, una hernia discal posterolateral o paracentral en L4-L5 (90 % de los casos) comprime la raíz descendente L5 (dolor en cara lateral de la pierna y dorso del pie, debilidad del extensor propio del hallux y del tibial anterior), mientras que una hernia foraminal o extremo-lateral ('far lateral') en L4-L5 comprime la raíz saliente L4 (debilidad del cuádriceps y abolición del reflejo rotuliano).",
                            "Los hallazgos en RM deben clasificarse con la nomenclatura estandarizada (abombamiento difuso, protrusión de base ancha, extrusión con cuello más estrecho que el domo y secuestro o fragmento libre migrado), dado que los fragmentos extruidos y secuestrados tienen paradójicamente mayor tasa de reabsorción inmunomediada por macrófagos que las protrusiones contenidas.",
                            "La exploración física sistematizada incluye maniobra de Lasègue (elevación de pierna recta positiva entre 30° y 70° para raíces L5-S1), Lasègue cruzado (especificidad >85 % para hernia compresiva), estiramiento femoral en prono para raíces L2-L4, valoración de fuerza MRC por miotoma y verificación obligatoria de sensibilidad perineal en silla de montar y tono esfinteriano ante cualquier alarma.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-lumbar.png",
                            "Anatomía quirúrgica de la columna lumbar: hernia discal posterolateral comprimiendo la raíz descendente y concepto de descompresión y fusión intersomática transforaminal (TLIF).",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Hernia discal lumbar: manejo conservador y técnica de microdiscectomía",
                        "rotulos": ["Historia natural", "Indicaciones quirúrgicas", "Microdiscectomía"],
                        "puntos": [
                            "Entre el 80 % y el 90 % de las hernias discales lumbares agudas sin déficit motor grave mejoran sustancialmente en 6 a 12 semanas con tratamiento conservador estructurado (AINE por ciclos cortos, neuromoduladores si predomina dolor neuropático, educación postural, movilización precoz evitando el reposo absoluto en cama y fisioterapia guiada).",
                            "Las infiltraciones epidurales transforaminales de esteroides bajo guía fluoroscópica ofrecen alivio transitorio del dolor radicular en la fase subaguda y pueden funcionar como herramienta diagnóstica cuando existen dos niveles degenerados en la RM y se requiere confirmar cuál raíz es la generadora del síntoma.",
                            "Las indicaciones quirúrgicas absolutas o urgentes son el síndrome de cauda equina (retención urinaria con residuo posmiccional elevado, incontinencia por rebosamiento, anestesia en silla de montar y debilidad bilateral progresiva, que exige descompresión idealmente antes de 24–48 horas) y el déficit motor progresivo o grave (MRC <=3/5 de instauración aguda).",
                            "La indicación electiva de microdiscectomía lumbar es dolor radicular incapacitante concordante con la RM que no responde tras 6–8 semanas de manejo conservador; los ensayos SPORT demostraron recuperación funcional significativamente más rápida con cirugía frente a manejo conservador, aunque los resultados tienden a converger a mediano plazo.",
                            "En la microdiscectomía estándar (técnica de Caspar o abordaje tubular mínimamente invasivo) se confirma el nivel con fluoroscopía lateral antes de incidir, se realiza hemilaminotomía limitada preservando al menos 50 % de la articulación facetaria y la totalidad de la pars interarticularis, se reseca el ligamento amarillo y se retrae suavemente la raíz hacia medial para extraer el fragmento extruido y los fragmentos libres intradiscales (sequestrectomía limitada vs discectomía agresiva: la limitada preserva mejor altura discal sin elevar significativamente la reherniación, que ronda 5–10 %).",
                        ],
                        "figura": fig_svg(
                            "r3-col-lumbar-algoritmo.svg",
                            "Algoritmo clínico-quirúrgico en patología degenerativa lumbar: diferenciación entre microdiscectomía, descompresión pura y fusión instrumentada.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Estenosis del canal lumbar: claudicación neurogénica y descompresión selectiva",
                        "rotulos": ["Claudicación neurogénica", "Zonas de estenosis", "Descompresión vs fusión"],
                        "puntos": [
                            "La estenosis lumbar degenerativa resulta de la tríada de abombamiento discal anterior, hipertrofia y plegamiento del ligamento amarillo posterior e hipertrofia facetaria osteofítica; puede localizarse en el canal central, el receso lateral o el foramen intervertebral (a menudo coexistiendo).",
                            "El cuadro clínico clásico es la claudicación neurogénica: dolor, pesadez o parestesias en glúteos y piernas al caminar o permanecer de pie en extensión lumbar que cede al sentarse o flexionar el tronco ('signo del carrito de supermercado'). Debe diferenciarse siempre de la claudicación vascular (pulsos disminuidos, índice tobillo-brazo <0.9, dolor que cede solo al detenerse sin flexionar el tronco y empeora cuesta arriba o en bicicleta fija).",
                            "El manejo inicial incluye terapia física orientada a flexión y fortalecimiento del core, control de peso y analgésicos; si el paciente presenta limitación severa de la marcha refractaria al tratamiento conservador, la descompresión quirúrgica ofrece mejoría superior y sostenida del dolor y la capacidad ambulatoria.",
                            "La técnica de descompresión depende de la estabilidad segmentaria: en estenosis central y de recesos laterales sin espondilolistesis inestable, la laminectomía descompresiva o la descompresión bilateral por abordaje unilateral ('over-the-top' / ULBD) logra liberar el saco tecal y las raíces preservando las cápsulas facetarias y el complejo ligamentario posterior, evitando la fusión innecesaria.",
                            "Un error técnico frecuente es subestimar la estenosis foraminal o del receso lateral: antes de cerrar, el cirujano debe comprobar con un gancho o palpador de Woodson que la raíz transcurre libre alrededor del pedículo y hacia la salida foraminal sin tensión.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-lumbar.png",
                            "Relación entre ligamento amarillo hipertrófico, faceta degenerada y raíz descendente en la estenosis del receso lateral.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Espondilolistesis degenerativa e ístmica: clasificación y criterios de inestabilidad",
                        "rotulos": ["Wiltse y Meyerding", "Radiografías dinámicas", "Indicaciones de fusión"],
                        "puntos": [
                            "La clasificación etiológica de Wiltse distingue seis tipos: displásica (I), ístmica por lisis o elongación de la pars interarticularis (II, típica en L5-S1 de adultos jóvenes y atletas de hiperextensión), degenerativa por artrosis facetaria con arco neural intacto (III, típica en L4-L5 de mujeres mayores de 50 años), traumática (IV), patológica (V) e iatrogénica (VI).",
                            "El grado de deslizamiento en la radiografía lateral en bipedestación se cuantifica mediante la escala de Meyerding: grado I (<25 %), grado II (25–50 %), grado III (50–75 %), grado IV (75–100 %) y grado V o espondiloptosis (>100 %).",
                            "Las radiografías dinámicas en flexión y extensión lateral en bipedestación son indispensables antes de operar una estenosis o listesis: una traslación sagital mayor de 3–4 mm o una angulación intervertebral >10°–12° entre flexión y extensión confirma inestabilidad segmentaria franca.",
                            "La evidencia contemporánea (estudios SLIP y ensayos escandinavos NORDSTEN) demuestra que en espondilolistesis degenerativa estable grado I sin movilidad dinámica ni predominio de dolor lumbar mecánico, la descompresión aislada preservadora de facetas puede ser no inferior a la fusión en pacientes seleccionados; sin embargo, cuando existe inestabilidad dinámica, listesis grado >=II, facetas en orientación sagital con derrame facetario prominente en RM T2, estenosis foraminal severa que exige facetectomía >50 % o espondilolistesis ístmica sintomática, la fusión instrumentada proporciona mayor estabilidad y menor tasa de reoperación.",
                            "En la espondilolistesis ístmica de alto grado (III–IV), además del deslizamiento debe medirse el balance espinopélvico (incidencia pélvica alta) y valorar la reducción parcial de la cifosis lumbosacra, recordando que una reducción excesiva brusca somete a la raíz L5 a un alto riesgo de elongación y pie caído posoperatorio.",
                        ],
                        "figura": fig_svg(
                            "r3-col-lumbar-algoritmo.svg",
                            "Criterios de inestabilidad segmentaria en espondilolistesis degenerativa e ístmica para decidir descompresión aislada frente a fusión.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Técnicas de fusión lumbar intersomática: PLIF, TLIF y preservación del balance sagital",
                        "rotulos": ["PLIF vs TLIF", "Triángulo de Kambin", "Lordosis segmentaria"],
                        "puntos": [
                            "La fusión intersomática (colocar una caja de titanio poroso o PEEK con injerto óseo local en el espacio discal más fijación pedicular posterior) ofrece superior superficie de contacto en compresión, restauración de altura discal con descompresión foraminal indirecta y corrección de lordosis segmentaria frente a la fusión posterolateral aislada.",
                            "En la fusión intersomática lumbar posterior (PLIF), se accede al disco por ambos lados del saco tecal mediante laminectomía y facetectomía parcial bilateral; aunque permite colocar dos cajas simétricas, requiere mayor retracción medial del saco dural y las raíces descendentes, aumentando el riesgo de desgarro dural y radiculitis posoperatoria.",
                            "En la fusión intersomática lumbar transforaminal (TLIF), se realiza una facetectomía completa unilateral (resecando la faceta inferior y superior del lado sintomático) para ingresar al espacio discal a través de una ventana lateral amplia delimitada por el triángulo de seguridad de Kambin (raíz saliente arriba-lateral, platillo superior abajo, saco tecal y raíz descendente medial), lo cual minimiza la retracción neurológica y permite abordar incluso niveles L1-L3 con seguridad.",
                            "La preparación meticulosa de los platillos vertebrales (remoción completa del núcleo pulposo y del cartílago hialino sin violar el hueso subcondral cortical) es el paso que define el éxito de la artrodesis: un platillo raspado superficialmente produce pseudoartrosis, mientras que un platillo perforado causa hundimiento ('subsidence') de la caja.",
                            "Un principio fundamental del residente R3 es restaurar la lordosis segmentaria colocando la caja lordótica lo más anterior posible sobre el anillo apofisario y comprimiendo los tornillos pediculares posteriormente; fusionar un segmento L4-L5 o L5-S1 en cifosis ('flatback') sobrecarga el disco superior y acelera la enfermedad del segmento adyacente.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-lumbar.png",
                            "Concepto anatómico de la fusión transforaminal (TLIF) con caja intersomática anterior y fijación pedicular posterior.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Complicaciones intraoperatorias y seguimiento posoperatorio estructurado",
                        "rotulos": ["Duorotomía incidental", "Hematoma epidural", "Segmento adyacente"],
                        "puntos": [
                            "La durotomía incidental (desgarro dural, incidencia 2–9 % en cirugía primaria y hasta 15 % en revisión) exige reparación primaria hermética con sutura fina no absorbible (6-0 o 7-0) si es accesible, parche de colágeno o sellante de fibrina cuando es ventral o lateral, maniobra de Valsalva a 30–40 cmH2O para comprobar estanqueidad, cierre hermético de fascia sin drenaje a succión negativa y reposo plano 24–48 horas.",
                            "La cirugía en nivel equivocado es un evento centinela 100 % prevenible: exige revisar radiografías de columna completa para identificar vértebras transicionales (lumbarización de S1 o sacralización de L5), contar desde el sacro en fluoroscopía lateral con aguja sobre la apófisis espinosa o pedículo antes de la laminotomía y verificar nuevamente al exponer el espacio discal.",
                            "Un dolor lumbar explosivo acompañado de déficit neurológico progresivo o retención urinaria en las primeras 24–72 horas posoperatorias obliga a descartar hematoma epidural sintomático mediante RM urgente y reexploración inmediata para evacuar el coágulo antes de 6–12 horas.",
                            "La infección profunda del sitio quirúrgico tras instrumentación lumbar se manifiesta habitualmente entre las 2 y 4 semanas con secreción persistente y elevación sostenida de PCR; en infecciones agudas (<3 meses) con implantes estables se recomienda desbridamiento quirúrgico exhaustivo, lavado abundante, retención de la instrumentación (para evitar colapso y pseudoartrosis) y antibiótico dirigido según cultivos profundos.",
                            "El seguimiento clínico evalúa mejoría en escalas validadas (Oswestry Disability Index y EVA lumbar/radicular), retorno progresivo a la marcha desde el día 0–1 (protocolos ERAS) y control radiográfico o por TC a los 6–12 meses para confirmar puente óseo trabecular y descartar aflojamiento de tornillos o degeneración del segmento adyacente.",
                        ],
                        "figura": fig_svg(
                            "r3-col-lumbar-algoritmo.svg",
                            "Resumen de puntos críticos de seguridad, prevención de complicaciones y criterios de éxito en cirugía lumbar degenerativa.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario lumbar", "Síntoma / signo guía", "Criterio quirúrgico clave", "Técnica de elección"],
                    "filas": [
                        ["Hernia paracentral L4-L5", "Radiculopatía L5, EHL débil, Lasègue +", "Refractaria >6-8 sem o déficit motor", "Microdiscectomía preservando faceta"],
                        ["Hernia foraminal L4-L5", "Radiculopatía L4, reflejo rotuliano ↓", "Compresión raíz saliente en foramen", "Abordaje lateral Wiltse / microdiscectomía"],
                        ["Estenosis central estable", "Claudicación neurogénica, signo carrito", "Sin listesis móvil en dinámicas", "Laminectomía o descompresión ULBD"],
                        ["Listesis móvil o ístmica", "Traslación >4 mm o facetectomía >50 %", "Inestabilidad segmentaria probada", "Descompresión + fusión TLIF + pediculares"],
                    ],
                },
                "banderas_rojas": [
                    "Retención urinaria aguda, incontinencia por rebosamiento o hipoestesia en silla de montar: síndrome de cauda equina; solicita RM urgente y descomprime idealmente en <24–48 horas.",
                    "Déficit motor agudo progresivo (pie caído MRC <=3/5) o pérdida rápida de fuerza bilateral: prioridad quirúrgica sobre cualquier ciclo conservador.",
                    "Deterioro motor o pérdida de control esfinteriano en las primeras 48 horas tras cirugía lumbar: sospecha hematoma epidural compresivo y actúa de urgencia.",
                    "Dolor nocturno progresivo, fiebre, pérdida ponderal o antecedente de cáncer/inmunosupresión: descarta infección vertebral o metástasis antes de asumir origen degenerativo.",
                ],
                "perlas": [
                    "En L4-L5: hernia paracentral atrapa L5 (descendente); hernia foraminal o extremo-lateral atrapa L4 (saliente).",
                    "Signo del carrito de supermercado (mejora en flexión) = estenosis lumbar; mejora solo al detenerse sin flexionar = claudicación vascular.",
                    "La descompresión pura sin fusión es excelente cuando las facetas se preservan >50 % y no hay traslación dinámica >3–4 mm.",
                    "En TLIF, prepara el platillo sin perforar el hueso subcondral y coloca la caja lo más anterior posible para ganar lordosis segmentaria.",
                    "Nunca operes un nivel lumbar sin fluoroscopía intraoperatoria y verificación explícita de anomalías transicionales lumbosacras.",
                ],
            },
            "guion": {
                "entrada": "La patología degenerativa lumbar es el pan diario de cualquier servicio de cirugía de columna, pero también el terreno donde más fácil se cometen errores si se opera la resonancia en lugar del paciente. Hoy vamos a dominar la anatomía exacta de las raíces saliente y descendente, cuándo basta una microdiscectomía o una descompresión pura y cuándo la inestabilidad exige una fusión TLIF bien alineada.",
                "puentes": [
                    "Arrancamos con la base que te evita equivocarte de raíz o de nivel: la cascada de Kirkaldy-Willis y la geometría exacta del foramen lumbar.",
                    "Con la raíz bien localizada, revisemos cómo manejar una hernia discal aguda y qué hace técnicamente limpia a una microdiscectomía.",
                    "Pasemos ahora a la estenosis del canal lumbar: cómo distinguir la claudicación neurogénica de la vascular y cuándo basta descomprimir sin fusionar.",
                    "Pero ¿qué cambia cuando la vértebra se desliza? Veamos la espondilolistesis degenerativa e ístmica y los umbrales objetivos de inestabilidad.",
                    "Cuando la fusión está realmente indicada, toca elegir entre PLIF y TLIF y respetar un principio que muchos olvidan: la lordosis segmentaria.",
                    "Cerramos la clase blindando tu práctica frente a las complicaciones que marcan guardia: durotomía incidental, error de nivel y hematoma epidural.",
                ],
                "cierre": "Recuerda tres reglas de oro en columna lumbar: correlaciona siempre clínica con imagen, respeta las facetas cuando descomprimes sin fusionar y restaura la lordosis cada vez que coloques una caja intersomática. Con eso listo, pon a prueba tu criterio en el caso clínico y las tarjetas de repaso.",
            },
            "guias": [
                {"t": "NASS Clinical Guidelines — Lumbar Disc Herniation with Radiculopathy (2014/2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/24239490/"},
                {"t": "NASS Evidence-Based Guideline — Degenerative Lumbar Spondylolisthesis (2016)", "u": "https://pubmed.ncbi.nlm.nih.gov/27494503/"},
                {"t": "NICE NG59 — Low back pain and sciatica in over 16s (2020)", "u": "https://www.nice.org.uk/guidance/ng59"},
                {"t": "Austevoll et al. — Decompression Alone vs Decompression with Fusion (NORDSTEN, NEJM 2021)", "u": "https://pubmed.ncbi.nlm.nih.gov/34347953/"},
            ],
            "tarjetas": [
                card("¿Qué raíz comprime una hernia paracentral L4-L5 vs una hernia foraminal L4-L5?", "Paracentral L4-L5 comprime la raíz descendente L5; foraminal/extremo-lateral L4-L5 comprime la raíz saliente L4."),
                card("¿Cuál es la tasa aproximada de mejoría con manejo conservador de la hernia discal lumbar aguda?", "80–90 % en 6 a 12 semanas sin cirugía."),
                card("¿Cuáles son las indicaciones quirúrgicas urgentes en hernia discal lumbar?", "Síndrome de cauda equina (<24–48 h) y déficit motor agudo grave o progresivo."),
                card("¿Qué diferencia la claudicación neurogénica de la claudicación vascular?", "La neurogénica mejora al flexionar el tronco ('signo del carrito') y permite andar en bicicleta fija; la vascular cede al detenerse en bipedestación y presenta pulsos disminuidos."),
                card("¿Cuáles son los niveles más frecuentes de espondilolistesis degenerativa e ístmica?", "Degenerativa (Wiltse III): L4-L5; Ístmica (Wiltse II, defecto de pars): L5-S1."),
                card("¿Qué hallazgos en radiografías dinámicas definen inestabilidad segmentaria lumbar?", "Traslación sagital >3–4 mm o angulación intervertebral >10°–12° entre flexión y extensión."),
                card("¿Qué ventaja anatómica tiene el TLIF frente al PLIF?", "Acceso unilateral transforaminal por el triángulo de Kambin que exige mucha menor retracción del saco tecal y las raíces."),
                card("¿Cuáles son los límites del triángulo de seguridad de Kambin?", "Raíz saliente (hipotenusa superior-lateral), platillo superior de la vértebra inferior (base) y saco tecal/raíz descendente (borde medial)."),
                card("¿Cómo se clasifica la espondilolistesis según Meyerding?", "I: <25 %, II: 25–50 %, III: 50–75 %, IV: 75–100 %, V (espondiloptosis): >100 %."),
                card("¿Dónde debe colocarse idealmente la caja intersomática en un TLIF para ganar lordosis?", "Lo más anterior posible apoyada sobre el anillo apofisario, seguida de compresión posterior de los tornillos pediculares."),
                card("¿Cuál es la conducta ante una durotomía incidental intraoperatoria?", "Reparación primaria hermética si es accesible (sutura 6-0/7-0), sellante/parche, prueba de Valsalva, cierre fascial hermético sin drenaje aspirativo y reposo plano 24–48 h."),
                card("¿Qué debes descartar de inmediato ante déficit motor nuevo y dolor lumbar severo a las 24 h de cirugía lumbar?", "Hematoma epidural posoperatorio compresivo (RM urgente y evacuación inmediata)."),
            ],
            "preguntas": [
                preg("Un paciente presenta dolor en cara anterior del muslo, debilidad del cuádriceps (4/5) y abolición del reflejo rotuliano. En la RM tiene una hernia extremo-lateral izquierda en L4-L5. ¿Qué raíz está comprimida?", ["Raíz saliente L4", "Raíz descendente L5", "Raíz S1", "Raíz L3"], 0, "En una hernia foraminal o extremo-lateral en L4-L5 se comprime la raíz saliente L4, responsable de la extensión de rodilla y el reflejo rotuliano."),
                preg("¿Cuál es la ventana temporal recomendada para descomprimir un síndrome de cauda equina establecido con retención urinaria?", ["De forma urgente, idealmente dentro de las primeras 24 a 48 horas", "Tras 6 semanas de fisioterapia y esteroides orales", "Solo después de 2 infiltraciones epidurales fallidas", "A las 4 semanas una vez que baje el edema"], 0, "La descompresión precoz (<24–48 h) maximiza la probabilidad de recuperación vesical, sexual y neurológica."),
                preg("¿Qué maniobra o hallazgo clínico tiene mayor especificidad para confirmar compresión radicular por hernia discal lumbar?", ["Signo de Lasègue cruzado (dolor en pierna enferma al elevar la sana)", "Dolor lumbar axial a la palpación paravertebral", "Contractura de isquiotibiales bilateral", "Dolor al caminar cuesta arriba que cede al detenerse de pie"], 0, "El signo de Lasègue cruzado posee una especificidad superior al 85 % para compresión radicular por hernia discal."),
                preg("Un hombre de 68 años consulta por pesadez en ambas piernas al caminar 100 metros que alivia inmediatamente al inclinarse sobre el carrito del súper. Pulsos pedios 2+/2+. RM: estenosis central L3-L4 y L4-L5 sin listesis ni movilidad en dinámicas. ¿Cuál es la conducta quirúrgica más adecuada tras falla conservadora?", ["Descompresión quirúrgica (laminectomía o ULBD preservando facetas) sin fusión", "Fusión circunferencial de 4 niveles L2-S1 de rutina", "Microdiscectomía anterior retroperitoneal", "Vertebroplastia profiláctica L3-L5"], 0, "En estenosis lumbar estable sin listesis dinámica ni deformidad, la descompresión preservando >50 % de las facetas es el estándar de oro."),
                preg("¿Cuál de las siguientes situaciones constituye una indicación clara para añadir fusión instrumentada a la descompresión lumbar?", ["Espondilolistesis L4-L5 con traslación de 5 mm en radiografías dinámicas y necesidad de facetectomía >50 %", "Hernia discal paracentral L5-S1 en un paciente de 29 años", "Estenosis central L4-L5 estable sin espondilolistesis", "Hallazgo incidental de abombamiento discal en RM sin síntomas"], 0, "La inestabilidad dinámica confirmada (>3–4 mm) y la resección facetaria amplia (>50 %) exigen estabilización con fusión para evitar colapso y dolor recurrente."),
                preg("¿Por qué el abordaje TLIF conlleva menor riesgo de lesión radicular y desgarro dural que el PLIF en niveles lumbares altos?", ["Porque accede lateralmente al disco tras facetectomía unilateral, requiriendo mínima retracción del saco tecal", "Porque no requiere retirar nada del disco intervertebral", "Porque se realiza por vía anterior transperitoneal", "Porque evita la necesidad de tornillos pediculares"], 0, "El acceso transforaminal unilateral por el triángulo de Kambin minimiza la tracción sobre el saco dural y el cono medular."),
                preg("Durante la preparación del espacio discal para un TLIF, ¿cuál es el objetivo técnico sobre los platillos vertebrales?", ["Retirar completamente el cartílago hialino preservando íntegro el hueso cortical subcondral", "Dejar el cartílago para acolchar la caja de PEEK", "Fresar profundamente el hueso subcondral hasta exponer médula esponjosa en todo el cuerpo", "Aplicar cemento de PMMA dentro del disco"], 0, "Preservar la placa cortical subcondral evita el hundimiento ('subsidence') de la caja mientras expone hueso sangrante para la artrodesis."),
                preg("A las 18 horas de una descompresión + TLIF L4-L5, el paciente desarrolla dolor lumbar insoportable, paresia bilateral súbita (2/5) y retención urinaria. ¿Cuál es la primera acción prioritaria?", ["Sospechar hematoma epidural compresivo, realizar RM urgente y evacuar quirúrgicamente de inmediato", "Aumentar opioides IV y revalorar en la mañana", "Retirar los tornillos pediculares en consulta", "Iniciar esteroides orales por 7 días"], 0, "El deterioro neurológico agudo posoperatorio con dolor severo es hematoma epidural hasta demostrar lo contrario y requiere evacuación urgente."),
            ],
            "caso": {
                "titulo": "Radiculopatía L5 y espondilolistesis móvil L4-L5 refractaria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 59 años con 5 meses de dolor glúteo irradiado a cara lateral de pierna derecha y dorso del pie, debilidad 4/5 del extensor propio del hallux y claudicación a los 60 metros. En la RM hay estenosis severa central y de receso lateral L4-L5 con derrame facetario bilateral. En radiografías dinámicas de pie observas espondilolistesis L4 sobre L5 que pasa de 4 mm en extensión a 9 mm en flexión (5 mm de traslación). ¿Cuál es el plan quirúrgico óptimo?",
                        "opciones": [
                            {"t": "Descompresión lumbar L4-L5 más fusión intersomática transforaminal (TLIF) con tornillos pediculares restaurando la lordosis segmentaria", "ok": True, "ir": "n2", "fb": "Correcto: existe inestabilidad segmentaria probada (>4 mm de traslación dinámica) con estenosis severa y radiculopatía L5; la descompresión + TLIF resuelve la compresión y estabiliza el segmento."},
                            {"t": "Microdiscectomía aislada sin tocar las facetas ni fusionar", "ok": False, "ir": "n1", "fb": "Insuficiente: una microdiscectomía no resuelve la estenosis circunferencial ni la inestabilidad dinámica de 5 mm, con alto riesgo de progresión y dolor refractario."},
                            {"t": "Fusión posterolateral in situ sin descomprimir el canal ni el receso lateral", "ok": False, "ir": "n1", "fb": "Error: ante estenosis severa sintomática y déficit motor L5 se requiere descompresión directa del saco y la raíz."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la facetectomía derecha para el TLIF identificas un desgarro dural lineal de 5 mm en el borde posterolateral del saco tecal con salida de LCR claro. ¿Cuál es tu conducta intraoperatoria inmediata?",
                        "opciones": [
                            {"t": "Proteger las raicillas, cerrar primariamente con sutura fina 6-0/7-0, reforzar con parche/sellante, verificar estanqueidad con Valsalva y cerrar la fascia herméticamente sin drenaje aspirativo", "ok": True, "ir": "fin", "fb": "Excelente manejo: el cierre primario hermético comprobado con Valsalva y el cierre fascial estanco previenen fístula de LCR y pseudomeningocele."},
                            {"t": "Dejar el defecto abierto y colocar un drenaje de succión a máxima presión negativa para sacar el LCR", "ok": False, "ir": "n2", "fb": "Peligroso: la succión negativa sobre una durotomía abierta perpetúa una fístula de LCR y puede causar herniación cerebral o cefalea severa."},
                            {"t": "Abortar el procedimiento sin terminar la fijación y cerrar solo la piel", "ok": False, "ir": "n2", "fb": "No es necesario abortar si la reparación dural es segura; abandonar la estabilización tras una facetectomía completa dejaría una columna gravemente inestable."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La reparación dural resulta hermética en la prueba de Valsalva, colocas una caja TLIF lordótica en posición anterior con injerto local y completas la fijación pedicular L4-L5. Tras 24 horas de reposo plano, la paciente deambula sin cefalea ni dolor radicular y recupera 5/5 de fuerza del EHL a las 6 semanas.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Patología degenerativa cervical
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-col-degenerativa-cervical",
            "titulo": "Patología degenerativa cervical",
            "anio": "R3",
            "bloque": 3,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Mielopatía cervical espondilótica, radiculopatía, ACDF y laminoplastia",
            "minutos": 19,
            "preguntaInicial": "Un hombre de 64 años acude por torpeza progresiva para abotonarse la camisa y marcha inestable en la oscuridad, con signo de Hoffmann bilateral, hiperreflexia y mJOA de 11. Su RM muestra compresión medular multinivel C3-C6 con mielomalacia en T2 y radiografía lateral con 12° de cifosis cervical rígida: ¿por qué estaría contraindicada una laminoplastia posterior aislada y qué abordaje debes elegir?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La patología degenerativa cervical abarca dos síndromes con historia natural radicalmente distinta: la radiculopatía cervical (compresión de una raíz nerviosa, generalmente autolimitada y benigna) y la mielopatía cervical degenerativa o espondilótica (compresión de la médula espinal, principal causa de disfunción medular no traumática en el adulto mayor de 55 años, con curso progresivo escalonado e irreversible si no se descomprime a tiempo). El residente de tercer año debe dominar el diagnóstico neurológico fino, la cuantificación con la escala mJOA, la biomecánica del alineamiento sagital cervical y la selección precisa entre discectomía cervical anterior con fusión (ACDF), artroplastia discal, laminoplastia y laminectomía con fusión posterior.",
                "secciones": [
                    {
                        "h": "1. Anatomía radicular cervical y diagnóstico diferencial de radiculopatía vs mielopatía",
                        "rotulos": ["Regla de raíces C1-C8", "Signo de Spurling", "Signos de vía larga"],
                        "puntos": [
                            "Regla anatómica clave de la columna cervical: existen 7 vértebras cervicales y 8 nervios cervicales; las raíces C1 a C7 salen POR ENCIMA de su pedículo homónimo (es decir, en el disco C5-C6 la raíz que sale es C6, y en C6-C7 sale C7), mientras que C8 sale por debajo del pedículo de C7 (nivel C7-T1).",
                            "Miotomas y reflejos imprescindibles en consulta: C5 (deltoides y bíceps, reflejo bicipital, cara lateral del hombro), C6 (extensores de muñeca y bíceps, reflejo braquiorradial, pulgar e índice), C7 (tríceps y flexores de muñeca, reflejo tricipital, dedo medio — es la radiculopatía cervical más frecuente), C8 (flexores de los dedos, meñique) y T1 (intrínsecos de la mano, cara medial del antebrazo).",
                            "En la radiculopatía cervical pura predominan dolor irradiado al brazo, parestesias dermatómicas y maniobra de Spurling positiva (extensión + rotación e inclinación ipsilateral que reproduce la irradiación radicular) con alivio al elevar el brazo sobre la cabeza (signo de abducción del hombro de Bakody). Alrededor del 75–85 % mejora con tratamiento conservador en 6–12 semanas.",
                            "La mielopatía cervical degenerativa (DCM) puede cursar con poco o nulo dolor cervical; sus manifestaciones cardinales son torpeza fina de manos ('mano mielopática': dificultad para abotonarse, escribir o sostener objetos, signo de escape del meñique y prueba de abrir-cerrar puño <20 veces en 10 segundos) y marcha atáxica de base ancha.",
                            "En la exploración de mielopatía se buscan signos de motoneurona superior: hiperreflexia rotuliana y aquílea, clonus sostenido, signo de Babinski, signo de Hoffmann (flexión refleja del pulgar e índice al percutir la falange distal del dedo medio), reflejo radial invertido y signo de Lhermitte (descarga eléctrica por la espalda al flexionar el cuello).",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-cervical.png",
                            "Anatomía quirúrgica de la columna cervical: compresión medular anterior/posterior y conceptos de discectomía cervical anterior con fusión (ACDF) y laminoplastia posterior.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Evaluación radiológica, escala mJOA e historia natural de la mielopatía",
                        "rotulos": ["Escala mJOA", "Mielomalacia en RM", "Línea K y lordosis"],
                        "puntos": [
                            "La gravedad funcional de la mielopatía se cuantifica obligatoriamente con la escala japonesa modificada (mJOA, 0 a 18 puntos, sumando función motora superior, motora inferior, sensibilidad y control esfinteriano): leve (15–17), moderada (12–14) y grave (<=11). Las guías internacionales AOSpine recomiendan cirugía en toda mielopatía moderada o grave, y cirugía o seguimiento estrecho en la leve (cirugía inmediata si progresa).",
                            "En la RM cervical, la presencia de hiperintensidad intramedular en T2 (edema o gliosis) combinada con hipointensidad focal en T1 (mielomalacia/cavitación crónica) indica daño axonal establecido y predice menor recuperación neurológica completa tras la descompresión, por lo que no se debe esperar a que aparezca para operar.",
                            "Las radiografías laterales neutras y dinámicas (flexión-extensión) son esenciales para medir la lordosis cervical C2-C7, el eje sagital vertical cervical (cSVA, normal <40 mm) y descartar inestabilidad segmentaria o espondilolistesis cervical degenerativa.",
                            "Cuando existe osificación del ligamento longitudinal posterior (OPLL), se debe complementar con TC cervical y trazar la línea K (recta que une los puntos medios del canal espinal en C2 y C7 en la radiografía lateral): si la masa osificada no cruza la línea K ('K-line positivo'), el abordaje posterior logra descompresión indirecta adecuada; si la cruza ('K-line negativo'), el abordaje posterior fracasa y se requiere descompresión anterior o combinada.",
                            "Es fundamental informar al paciente y su familia antes de la cirugía que el objetivo primario en mielopatía cervical es DETENER la progresión del daño medular; la recuperación funcional adicional ocurre en aproximadamente 50–70 % de los casos durante los primeros 6 a 12 meses, pero no puede garantizarse al 100 %.",
                        ],
                        "figura": fig_svg(
                            "r3-col-cervical-mielopatia.svg",
                            "Algoritmo decisorio en columna cervical degenerativa según mJOA, número de niveles y alineamiento sagital (lordosis vs cifosis).",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Discectomía cervical anterior con fusión (ACDF) y alternativas anteriores",
                        "rotulos": ["Abordaje Smith-Robinson", "Descompresión unco-discal", "Corpectomía y CDA"],
                        "puntos": [
                            "La ACDF es el procedimiento de elección para radiculopatía cervical refractaria y para mielopatía por compresión predominantemente anterior de 1 a 3 niveles, o en cualquier paciente con cifosis cervical que requiera corrección del alineamiento sagital.",
                            "Se ejecuta a través del abordaje anterolateral de Smith-Robinson: incisión transversa en un pliegue cutáneo (referencias anatómicas: hueso hioides = C3, cartílago tiroides = C4-C5, cartílago cricoides = C6), apertura del platisma y disección roma por el plano avascular entre el esternocleidomastoideo y la vaina carotídea (lateral) y la tráquea y el esófago (medial).",
                            "Tras confirmar el nivel con fluoroscopía lateral y elevar los músculos largos del cuello hasta las articulaciones uncovertebrales (cuidado con la cadena simpática lateral al largo del cuello para evitar síndrome de Horner), se realiza discectomía completa, resección de osteofitos posteriores y del ligamento longitudinal posterior hasta visualizar la duramadre pulsátil, y foraminotomía bilateral.",
                            "Se inserta una caja intersomática (PEEK o titanio poroso con autoinjerto o aloinjerto) de altura calibrada —evitando sobredistracción excesiva que sobrecargue las facetas— y se estabiliza con placa anterior bloqueada o sistema de perfil cero ('stand-alone') cuando procede, logrando tasas de fusión >90–95 % en 1 nivel.",
                            "La corpectomía cervical anterior se reserva para compresión retrocorporal continua (osteofitos detrás del cuerpo vertebral o OPLL focal), pero en >=3 niveles conlleva tasas mayores de fallo de placa y desplazamiento del injerto frente a ACDF multinivel o construcciones híbridas. La artroplastia discal cervical (CDA) es alternativa válida en radiculopatía de 1–2 niveles en pacientes jóvenes con disco móvil, sin artrosis facetaria severa, sin cifosis y sin inestabilidad.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-cervical.png",
                            "Principio de descompresión directa anterior (ACDF) y estabilización con caja intersomática y placa cervical.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Abordajes posteriores: laminoplastia expansiva vs laminectomía con fusión",
                        "rotulos": ["Efecto cuerda de arco", "Laminoplastia puerta abierta", "Laminectomía + masas laterales"],
                        "puntos": [
                            "Los abordajes posteriores están indicados en compresión medular multinivel (>=3 niveles), estenosis congénita de canal estrecho o compresión posterior por ligamento amarillo, siempre bajo una regla biomecánica innegociable: la descompresión indirecta posterior funciona gracias a la migración dorsal de la médula ('efecto cuerda de arco'), que exige una columna cervical LORDÓTICA o al menos neutra.",
                            "La laminoplastia expansiva (técnica de puerta abierta de Hirabayashi con miniplacas de titanio en el lado abierto y bisagra en tallo verde contralateral, o puerta francesa de Kurokawa) amplía el diámetro del canal espinal preservando la movilidad cervical y evitando la pseudoartrosis y enfermedad del segmento adyacente.",
                            "Indicaciones ideales de laminoplastia: mielopatía multinivel (>=3 niveles) con lordosis cervical conservada (>=10°), ausencia de inestabilidad segmentaria en dinámicas y dolor axial cervical mínimo o ausente (el dolor axial severo preoperatorio suele empeorar tras laminoplastia).",
                            "La laminectomía descompresiva acompañada de instrumentación con tornillos de masa lateral (técnica de Magerl o Roy-Camille, dirigidos 20°–30° lateral y cefálico para alejarse de la arteria vertebral y la raíz saliente) y fusión posterolateral está indicada cuando hay compresión multinivel asociada a inestabilidad dinámica, cifosis leve flexible o dolor cervical axial significativo.",
                            "Nunca debe realizarse una laminectomía cervical multinivel AISLADA (sin fusión) en adultos jóvenes o con pérdida de lordosis, debido al riesgo de hasta 20–30 % de cifosis pos-laminectomía progresiva ('cuello de cisne') con recurrencia tardía de la mielopatía.",
                        ],
                        "figura": fig_svg(
                            "r3-col-cervical-mielopatia.svg",
                            "Criterios anatómicos y biomecánicos para seleccionar entre laminoplastia preservadora de movimiento y laminectomía con fusión.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Selección del abordaje en escenarios complejos y estrategia combinada 360°",
                        "rotulos": ["Cifosis cervical fija", "OPLL K-line negativo", "Cirugía combinada"],
                        "puntos": [
                            "Ante una mielopatía multinivel con cifosis cervical rígida (>10°–15° que no corrige en extensión), la laminoplastia está contraindicada: la médula permanecerá drapeada sobre los cuerpos vertebrales anteriores cifóticos; la solución es descompresión anterior multinivel (ACDF de 3–4 niveles o híbrido corpectomía + ACDF) para restaurar la lordosis, complementada con fijación posterior si abarca >=3 niveles o existe osteoporosis severa.",
                            "En radiculopatía cervical unilateral por hernia foraminal blanda pura sin compresión central ni pérdida severa de altura discal, la foraminotomía posterior mínimamente invasiva (keyhole) ofrece una alternativa preservadora de movimiento sin riesgo de disfagia ni parálisis del laríngeo recurrente, siempre que se respete >50 % de la articulación facetaria.",
                            "En pacientes con mielopatía severa + inestabilidad en C1-C2 (por ejemplo, artritis reumatoide con subluxación atlantoaxoidea e impresión basilar), se requiere valoración preoperatoria del trayecto de la arteria vertebral mediante angio-TC para planificar fusión C1-C2 (técnica de Harms con tornillos de masa lateral C1 y pediculares/pars C2) o occipitocervical.",
                            "La neuromonitorización intraoperatoria multimodal (potenciales evocados motores transcraneales MEP y somatosensoriales SSEP) es altamente recomendable en mielopatía severa, cifosis cervical u OPLL; ante caída >50 % de amplitud de MEP, el protocolo inmediato incluye elevar la presión arterial media (>85–90 mmHg), comprobar posición del cuello y temperatura, revertir maniobras de distracción y verificar hemoglobina.",
                            "Mantener una presión arterial media adecuada (PAM >=80–85 mmHg) durante toda la inducción anestésica y el posicionamiento en prono o supino —evitando hiperextensión brusca durante la intubación mediante videolaringoscopía o fibroscopía— previene lesiones medulares isquémicas devastadoras.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-cervical.png",
                            "Relación crítica entre alineamiento sagital, migración medular dorsal y selección del abordaje quirúrgico cervical.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Complicaciones específicas y urgencias posoperatorias en cirugía cervical",
                        "rotulos": ["Hematoma retrofaríngeo", "Parálisis de C5", "Disfagia y lesión esofágica"],
                        "puntos": [
                            "El hematoma retrofaríngeo pos-ACDF (incidencia 0.5–2 %, pico en las primeras 6–24 horas) es una emergencia vital por obstrucción aguda de la vía aérea: ante estridor, disnea, agitación o abombamiento cervical tenso, NO esperes radiografías ni traslados prolongados; abre inmediatamente las suturas de piel y platisma en la cabecera del paciente para descomprimir la tráquea y traslada a quirófano para hemostasia definitiva.",
                            "La disfagia transitoria es la complicación más frecuente tras ACDF (hasta 20–50 % las primeras semanas, <5 % persistente al año); se reduce desinflando y re-inflando el manguito del tubo endotraqueal tras colocar los separadores, limitando la retracción esofágica prolongada, usando placas de bajo perfil y administrando esteroide IV de dosis corta en cirugías multinivel.",
                            "La lesión del nervio laríngeo recurrente produce disfonía posoperatoria (1–4 %, mayor en revisiones o lado derecho donde el nervio tiene trayecto menos constante, aunque estudios recientes muestran tasas similares si se controla la presión del manguito endotraqueal); si el paciente tiene una ACDF previa, debe realizarse laringoscopía preoperatoria y entrar por el mismo lado para no arriesgar parálisis bilateral de cuerdas vocales.",
                            "La parálisis radicular de C5 (debilidad del deltoides y bíceps con abducción de hombro <90° sin dolor severo, que suele aparecer de forma diferida entre el día 2 y el día 7 posoperatorio) ocurre en 5–10 % de las descompresiones cervicales, más frecuente en abordaje posterior por tracción de la raíz C5 (la más corta y horizontal) tras migración dorsal de la médula; en >80 % recupera con rehabilitación en 3–6 meses, pero exige TC/RM para descartar tornillo mal posicionado o compresión residual.",
                            "La perforación esofágica es rara (<0.3 %) pero potencialmente fatal por mediastinitis: se sospecha por enfisema subcutáneo cervical, fiebre, odinofagia severa o drenaje salival/purulento, requiriendo suspensión de vía oral, antibióticos de amplio espectro, consulta urgente de cirugía de cabeza y cuello/tórax y reparación con colgajo muscular (esternocleidomastoideo).",
                        ],
                        "figura": fig_svg(
                            "r3-col-cervical-mielopatia.svg",
                            "Mapa de vigilancia posoperatoria: identificación rápida de hematoma retrofaríngeo, parálisis de C5 y prevención de lesiones neurovasculares.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario cervical", "Hallazgo clave", "Abordaje de elección", "Alerta principal"],
                    "filas": [
                        ["Radiculopatía C7 refractaria", "Tríceps débil, hernia C6-C7", "ACDF (o CDA en joven sin artrosis)", "Disfagia / laríngeo recurrente"],
                        ["Mielopatía 1-2 niveles o cifosis", "mJOA <=14, cifosis >10°", "ACDF multinivel (o híbrido)", "Hematoma retrofaríngeo agudo"],
                        ["Mielopatía >=3 niveles lordótica", "Lordosis >=10°, sin dolor axial", "Laminoplastia puerta abierta", "Parálisis diferida de raíz C5"],
                        ["Mielopatía >=3 niv. + inestabilidad", "Listesis dinámica o dolor axial", "Laminectomía + fusión masas lat.", "Trayecto arteria vertebral"],
                    ],
                },
                "banderas_rojas": [
                    "Estridor, disnea, dificultad para deglutir saliva o cuello tenso en las primeras 24 horas tras ACDF: hematoma retrofaríngeo; abrir herida en la cama de inmediato para salvar la vía aérea.",
                    "Mielopatía cervical con mJOA <=14 o progresión reciente de torpeza manual/marcha atáxica: indicación quirúrgica formal; la fisioterapia o manipulación cervical enérgica puede agravar el daño medular.",
                    "Aparición de enfisema subcutáneo cervical, fiebre o secreción turbia tras cirugía anterior: sospecha perforación esofágica con riesgo de mediastinitis.",
                    "Caída súbita de fuerza del deltoides posoperatoria (parálisis C5): solicita imagen para descartar compresión residual o malposición de implante antes de asumir etiología por tracción.",
                ],
                "perlas": [
                    "En columna cervical, las raíces C1–C7 salen POR ENCIMA de su vértebra homónima (disco C5-C6 = raíz C6; disco C6-C7 = raíz C7); C8 sale en C7-T1.",
                    "La ausencia de dolor de cuello NO descarta mielopatía cervical: explora siempre Hoffmann, hiperreflexia, clonus y marcha en tándem.",
                    "Regla innegociable de la laminoplastia: necesita columna cervical LORDÓTICA; en cifosis cervical rígida la médula no migra hacia atrás.",
                    "Ante cirugía cervical anterior previa, solicita valoración de cuerdas vocales y aborda por el MISMO lado para evitar parálisis laríngea bilateral.",
                    "En pacientes con mielopatía severa, intuba sin hiperextensión cervical y mantén PAM >=80–85 mmHg durante toda la cirugía.",
                ],
            },
            "guion": {
                "entrada": "La mielopatía cervical degenerativa es uno de los diagnósticos que más se retrasan en medicina porque muchos pacientes casi no tienen dolor de cuello y llegan etiquetados de túnel carpiano o de mareos por la edad. Hoy vas a dominar cómo reconocerla a tiempo con la escala mJOA, cómo aplicar la regla de la lordosis para elegir entre ACDF y laminoplastia y cómo responder en segundos ante un hematoma retrofaríngeo.",
                "puentes": [
                    "Comencemos por la anatomía exacta de las raíces C1 a C8 y las diferencias clínicas decisivas entre radiculopatía y mielopatía.",
                    "Una vez identificada la mielopatía, veamos cómo cuantificarla con mJOA y cómo leer la resonancia, la lordosis y la línea K.",
                    "Ahora entremos a quirófano por la vía anterior: técnica paso a paso de la ACDF y cuándo considerar corpectomía o prótesis discal.",
                    "Cuando la compresión abarca tres o más niveles con buena lordosis, el abordaje posterior brilla: comparemos laminoplastia frente a laminectomía con fusión.",
                    "Revisemos escenarios complejos como la cifosis rígida, la OPLL K-line negativa y el papel de la neuromonitorización intraoperatoria.",
                    "Terminamos con las urgencias y complicaciones posoperatorias que todo R3 debe manejar sin dudar: hematoma retrofaríngeo, parálisis de C5 y lesión esofágica.",
                ],
                "cierre": "Llévate esta brújula para tu próxima guardia y consulta: en columna cervical la clínica de vía larga manda, la lordosis decide el abordaje y el control de la vía aérea salva vidas tras una ACDF. Ponlo en práctica ahora con el caso clínico y las preguntas.",
            },
            "guias": [
                {"t": "AOSpine Clinical Practice Guideline — Degenerative Cervical Myelopathy (Fehlings et al., Global Spine J 2017)", "u": "https://pubmed.ncbi.nlm.nih.gov/29164035/"},
                {"t": "AOSpine / WFNS Recommendations — Mild, Moderate and Severe DCM (2017/2023)", "u": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5684840/"},
                {"t": "NASS Clinical Guideline — Cervical Radiculopathy from Degenerative Disorders (2011)", "u": "https://pubmed.ncbi.nlm.nih.gov/21227745/"},
                {"t": "AAOS / OrthoInfo — Cervical Spondylotic Myelopathy", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/cervical-spondylotic-myelopathy-spinal-cord-compression/"},
            ],
            "tarjetas": [
                card("¿Qué raíz nerviosa sale por el foramen C6-C7 y qué clínica da su compresión?", "Raíz C7 (la radiculopatía cervical más frecuente): debilidad del tríceps, disminución del reflejo tricipital y parestesias en dedo medio."),
                card("¿Qué puntuación de mJOA clasifica la mielopatía cervical como leve, moderada y grave?", "Leve: 15–17; Moderada: 12–14; Grave: <=11 (moderada y grave tienen indicación quirúrgica formal)."),
                card("¿Qué es el signo de Hoffmann y qué indica?", "Flexión refleja de la falange distal del pulgar e índice al percutir el dedo medio; indica lesión de motoneurona superior (vía corticoespinal)."),
                card("¿Cuál es el plano anatómico del abordaje anterior cervical de Smith-Robinson?", "Entre el músculo esternocleidomastoideo y vaina carotídea (lateral) y la tráquea y esófago (medial)."),
                card("¿Por qué está contraindicada la laminoplastia en una columna cervical cifótica fija?", "Porque la médula no puede migrar posteriormente ('efecto cuerda de arco') y permanece comprimida contra los cuerpos vertebrales anteriores."),
                card("¿Qué define una OPLL 'K-line negativa' y qué implicación quirúrgica tiene?", "La masa osificada cruza la línea entre los puntos medios del canal en C2 y C7; predice fracaso de descompresión posterior aislada y favorece abordaje anterior o combinado."),
                card("¿Cuál es el riesgo de hacer una laminectomía cervical multinivel sin fusión?", "Desarrollo de cifosis pos-laminectomía progresiva hasta en 20–30 % de los casos con deterioro neurológico tardío."),
                card("¿Cómo se presenta y cuál es la causa probable de la parálisis radicular de C5 posoperatoria?", "Debilidad diferida (días 2–7) de deltoides y bíceps sin dolor severo, atribuida a tracción de la raíz C5 corta tras la migración posterior de la médula."),
                card("¿Cuál es la conducta inmediata ante un hematoma retrofaríngeo con estridor tras ACDF?", "Abrir de inmediato la herida quirúrgica en la cabecera del paciente para descomprimir la tráquea antes o mientras se asegura la vía aérea y pasar a quirófano."),
                card("¿Cómo se reduce el riesgo de lesión del nervio laríngeo recurrente al reintervenir una ACDF previa?", "Realizar laringoscopía preoperatoria de cuerdas vocales y reentrar por el MISMO lado de la cirugía original."),
                card("¿Qué es la prueba de Bakody (signo de abducción del hombro)?", "Alivio del dolor radicular cervical al colocar la mano del lado afectado sobre la cabeza (disminuye tensión sobre raíces C5–C6)."),
                card("¿Cuál es el objetivo primario que debe explicarse al paciente antes de operar una mielopatía cervical?", "Detener la progresión del daño medular; la mejoría neurológica adicional es probable pero variable y depende de la cronicidad y mielomalacia."),
            ],
            "preguntas": [
                preg("Un paciente de 46 años tiene dolor irradiado al borde radial del antebrazo y pulgar, debilidad de extensión de muñeca y reflejo braquiorradial ausente. ¿Qué disco intervertebral es el más probablemente herniado?", ["C5-C6 (raíz C6)", "C6-C7 (raíz C7)", "C4-C5 (raíz C5)", "C7-T1 (raíz C8)"], 0, "En la columna cervical las raíces C1–C7 salen por encima del pedículo homónimo; la raíz C6 sale en el nivel C5-C6."),
                preg("Según las guías AOSpine, ¿cuál es la recomendación principal para un paciente con mielopatía cervical degenerativa con mJOA de 12?", ["Descompresión quirúrgica formal para detener progresión y favorecer recuperación", "Fisioterapia y tracciones cervicales por 6 meses", "Collarín rígido permanente sin cirugía", "Infiltración facetaria bilateral"], 0, "Un puntaje mJOA de 12–14 corresponde a mielopatía moderada, en la cual la cirugía supera claramente al manejo conservador."),
                preg("¿Qué paciente es el candidato ideal para una laminoplastia cervical expansiva de puerta abierta?", ["Mielopatía C3-C6 con lordosis cervical de 16°, sin inestabilidad dinámica y mínimo dolor axial", "Mielopatía C3-C6 con cifosis rígida de 15°", "Radiculopatía pura C6-C7 unilateral", "Subluxación atlantoaxoidea C1-C2 por artritis reumatoide"], 0, "La laminoplastia requiere compresión multinivel (>=3 niveles) con lordosis conservada, estabilidad y bajo dolor axial."),
                preg("¿Cuál es la trayectoria correcta de un tornillo de masa lateral cervical (técnica de Magerl) para evitar lesionar la arteria vertebral y la raíz nerviosa?", ["Dirigido 20°–30° hacia lateral y paralelo a la articulación facetaria (cefálico)", "Dirigido 20° hacia medial y caudal", "Estrictamente perpendicular en dirección medial", "Hacia anterior penetrando el foramen transverso"], 0, "La angulación lateral y cefálica aleja el tornillo de la arteria vertebral (anterior-medial) y de la raíz saliente (anterior-caudal)."),
                preg("A las 5 horas de una ACDF C4-C6, la enfermera avisa que el paciente está ansioso, con estridor inspiratorio y edema tenso en el cuello. ¿Cuál es la primera medida salvadora?", ["Abrir de inmediato los puntos de piel y platisma junto a la cama para descomprimir la vía aérea y pasar a quirófano", "Solicitar una TC cervical urgente con contraste", "Administrar antihistamínicos y nebulizaciones con adrenalina y esperar 1 hora", "Dar de alta con esteroides orales"], 0, "Un hematoma retrofaríngeo con compromiso respiratorio puede causar paro hipóxico en minutos; descomprimir la herida de inmediato salva la vida."),
                preg("Al cuarto día tras una laminoplastia C3-C6, un paciente mejora su marcha pero nota incapacidad repentina para abducir el hombro derecho más de 40° (deltoides 2/5), sin dolor cervical severo. ¿Cuál es el diagnóstico más probable?", ["Parálisis posoperatoria de la raíz C5", "Lesión del nervio laríngeo recurrente", "Hematoma retrofaríngeo tardío", "Síndrome de Horner"], 0, "La parálisis de C5 se presenta típicamente entre los días 2 y 7 tras descompresión cervical, especialmente posterior, por tracción de la raíz C5."),
                preg("¿Qué hallazgo en la RM cervical se asocia a peor pronóstico de recuperación neurológica completa tras la descompresión en mielopatía?", ["Hipointensidad focal en T1 combinada con hiperintensidad en T2 (mielomalacia)", "Abombamiento discal leve sin contacto medular", "Lordosis cervical de 18°", "Ausencia de señal intramedular"], 0, "La hipointensidad en T1 refleja necrosis/cavitación axonal crónica y menor potencial de recuperación neurológica completa."),
                preg("¿Cuál es la referencia anatómica superficial clásica para localizar el nivel discal C6 al planear la incisión transversa de Smith-Robinson?", ["Cartílago cricoides", "Hueso hioides (C3)", "Escotadura esternal (T2)", "Ángulo mandibular (C2)"], 0, "El hueso hioides corresponde a C3, el cartílago tiroides a C4-C5 y el cartílago cricoides a C6 (tubérculo de Chassaignac)."),
            ],
            "caso": {
                "titulo": "Mielopatía cervical multinivel con cifosis rígida",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un profesor de 64 años consulta por caídas frecuentes, incapacidad para abotonarse la camisa y hormigueo en ambas manos. Reflejos hiperactivos generalizados, Hoffmann bilateral, mJOA de 11. La RM muestra compresión medular severa C4-C5, C5-C6 y C6-C7 por discos/osteofitos anteriores con hiperintensidad T2; la radiografía lateral muestra 12° de cifosis fija en extensión. ¿Qué estrategia quirúrgica eliges?",
                        "opciones": [
                            {"t": "Descompresión anterior (ACDF de 3 niveles C4-C7 o construcción híbrida) para resecar la compresión anterior y restaurar la lordosis cervical", "ok": True, "ir": "n2", "fb": "Correcto: con cifosis cervical rígida de 12° y compresión anterior de 3 niveles, la vía anterior permite descompresión directa y corrección sagital."},
                            {"t": "Laminoplastia posterior aislada C3-C7 para preservar movilidad", "ok": False, "ir": "n1", "fb": "Contraindicada: en cifosis fija de 12° la médula queda tensada sobre los cuerpos anteriores y la laminoplastia fracasa."},
                            {"t": "Tratamiento conservador con collarín blando y tracción cervical domiciliaria", "ok": False, "ir": "n1", "fb": "Peligroso: mJOA de 11 es mielopatía grave; retrasar la cirugía o aplicar tracciones arriesga cuadriparesia irreversible."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 4 horas en recuperación tras la ACDF C4-C7, el paciente refiere sensación de ahogo, voz apagada, estridor incipiente y abombamiento firme en el cuello. Saturación bajando a 89 %. ¿Qué haces en este instante?",
                        "opciones": [
                            {"t": "Abrir inmediatamente las suturas de piel y platisma en la cama para evacuar el hematoma a tensión, pedir equipo de vía aérea difícil y trasladar a quirófano", "ok": True, "ir": "fin", "fb": "Decisión que salva la vida: descomprimir el compartimento retrofaríngeo al instante libera la tráquea y facilita la intubación segura en quirófano."},
                            {"t": "Pedir una radiografía portátil de cuello y esperar el reporte antes de tocar la herida", "ok": False, "ir": "n2", "fb": "Error fatal: el tiempo perdido en estudios de imagen durante un estridor progresivo puede culminar en obstrucción total y paro respiratorio."},
                            {"t": "Administrar una dosis de hidrocortisona IV y observar durante 2 horas", "ok": False, "ir": "n2", "fb": "Inaceptable: los esteroides no evacuan un hematoma compresivo agudo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Al abrir la herida en recuperación se descomprime un coágulo retrofaríngeo de 60 mL y la saturación sube a 98 % de inmediato; en quirófano se cauteriza una vena tiroidea inferior sangrante y se cierra con drenaje. El paciente evoluciona favorablemente y mejora a mJOA 15 a los 6 meses.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Deformidades de la columna
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-col-deformidades",
            "titulo": "Deformidades de la columna",
            "anio": "R3",
            "bloque": 3,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Escoliosis idiopática del adolescente (Lenke), Scheuermann y balance sagital adulto",
            "minutos": 19,
            "preguntaInicial": "Una adolescente de 13 años premenárquica (Risser 1) presenta giba costal derecha en la prueba de Adams y una curva torácica principal derecha de 32° con curva lumbar compensatoria de 16° que corrige a 8° en bending: ¿qué tipo de Lenke tiene, qué riesgo de progresión enfrenta y cuál es el tratamiento de elección?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El manejo moderno de las deformidades espinales abarca desde el tamizaje oportuno y el tratamiento ortopédico de la escoliosis idiopática del adolescente (EIA) hasta la compleja reconstrucción tridimensional del balance sagital en el adulto mayor. Para el residente de tercer año, dominar el lenguaje técnico —ángulo de Cobb, signo de Risser, sistema de clasificación de Lenke, criterios radiográficos de la enfermedad de Scheuermann y los parámetros espinopélvicos (PI, PT, SS, PI-LL y SVA)— es indispensable para decidir cuándo observar, cuándo prescribir un corsé y cuándo planificar una corrección quirúrgica segura.",
                "secciones": [
                    {
                        "h": "1. Escoliosis idiopática del adolescente (EIA): diagnóstico, historia natural y tamizaje de alarmas",
                        "rotulos": ["Cobb >10° + rotación", "Prueba de Adams", "Potencial de crecimiento"],
                        "puntos": [
                            "La escoliosis verdadera es una deformidad tridimensional (coronal, sagital y rotacional) definida por un ángulo de Cobb >=10° en radiografía panorámica en bipedestación acompañado de rotación vertebral axial; las curvas <10° son asimetrías espinales sin significado evolutivo.",
                            "La exploración clínica utiliza la prueba de flexión anterior de Adams con escoliómetro (una rotación troncal >=5°–7° indica radiografía panorámica PA y lateral de columna completa para minimizar radiación mamaria), además de evaluar asimetría de hombros, triángulos del talle, discrepancia de extremidades y examen neurológico completo (incluidos reflejos abdominales superficiales).",
                            "Regla de banderas rojas que obliga a solicitar RM de neuroeje completo (cráneo a sacro) para descartar siringomielia, malformación de Chiari, médula anclada o tumor: curva torácica IZQUIERDA (la EIA típica es torácica derecha), dolor dorsal intenso o nocturno, progresión rápida (>1°/mes), inicio juvenil (<10 años), cifosis torácica exagerada o asimetría de reflejos abdominales.",
                            "El riesgo de progresión depende de dos variables críticas: la magnitud de la curva y el crecimiento remanente (valorado con la escala de Risser 0–5 de osificación de la apófisis ilíaca, el cartílago trirradiado abierto, la escala de Sanders en radiografía de mano izquierda —la más precisa para el pico de crecimiento— y el tiempo desde la menarca en mujeres).",
                            "Historia natural tras la madurez esquelética (estudios de Iowa): las curvas torácicas <30° rara vez progresan en la adultez; las curvas >50° torácicas (o >40°–45° lumbares) tienden a progresar ~0.5° a 1° por año durante toda la vida adulta, justificando el umbral quirúrgico en la adolescencia.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-escoliosis.png",
                            "Deformidad tridimensional de la columna: escoliosis toracolumbar con rotación axial y restauración del balance sagital espinopélvico.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Clasificación de Lenke y criterios terapéuticos (observación, corsé y cirugía)",
                        "rotulos": ["Sistema de Lenke", "Ensayo BRAIST (corsé)", "Niveles de fusión"],
                        "puntos": [
                            "El sistema de clasificación de Lenke organiza la EIA mediante tres componentes: 1) Tipo de curva (1 a 6) según cuáles de las tres regiones (torácica proximal, torácica principal, toracolumbar/lumbar) son estructurales (no corrigen a <25° en radiografías en inclinación lateral o presentan cifosis regional >=20°); 2) Modificador lumbar (A, B o C) según la relación de la línea sacra vertical central (CSVL) con los pedículos de la vértebra apical lumbar; y 3) Modificador sagital torácico T5-T12 (- hipocifosis <10°, N normal 10°–40°, + hipercifosis >40°).",
                            "Los tipos más frecuentes son Lenke 1 (torácica principal única, ~50 %), Lenke 2 (doble torácica), Lenke 3 (doble mayor), Lenke 4 (triple mayor), Lenke 5 (toracolumbar/lumbar única) y Lenke 6 (toracolumbar/lumbar mayor + torácica estructural).",
                            "Umbrales terapéuticos en el adolescente en crecimiento: <25° observación radiográfica cada 6 meses; 25°–40° (o 20°–25° con progresión documentada >5°) en esqueleto inmaduro (Risser 0–2) = corsé toracolumbosacro (TLSO tipo Boston o nocturno en curvas lumbares) durante >=18 horas/día (el ensayo aleatorizado BRAIST demostró 72 % de éxito evitando cirugía con buena adherencia frente a 48 % en observación).",
                            "La indicación quirúrgica se establece cuando la curva torácica supera 45°–50° (o 40°–45° en curvas toracolumbares/lumbares) con riesgo de progresión en la vida adulta o desbalance troncal significativo.",
                            "En cirugía de EIA (fusión posterior con tornillos pediculares segmentarios y derotación vertebral directa), el objetivo es equilibrar los hombros y la cabeza sobre la pelvis preservando tantos segmentos móviles lumbares como sea posible (fusión torácica selectiva en Lenke 1C seleccionados) bajo neuromonitorización continua (MEP/SSEP).",
                        ],
                        "figura": fig_svg(
                            "r3-col-deformidades-lenke.svg",
                            "Guía integrada de clasificación de Lenke, criterios de Scheuermann y parámetros espinopélvicos de Schwab-SRS.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Enfermedad de Scheuermann y diagnóstico diferencial de la hipercifosis juvenil",
                        "rotulos": ["Criterios de Sorensen", "Cifosis postural vs rígida", "Indicaciones quirúrgicas"],
                        "puntos": [
                            "La enfermedad de Scheuermann es una osteocondrosis de los platillos vertebrales de crecimiento que produce hipercifosis torácica o toracolumbar rígida en adolescentes (prevalencia 1–8 %), con ligero predominio masculino.",
                            "Criterios radiográficos clásicos de Sorensen: cifosis torácica mayor de 45° acompañada de acuñamiento anterior >=5° en al menos tres vértebras adyacentes en el ápex de la deformidad, irregularidad de platillos vertebrales, estrechamiento discal y nódulos de Schmorl (herniaciones intraesponjosas del núcleo pulposo).",
                            "La distinción crítica en consulta es frente a la cifosis postural (dorso curvo flexible): en la prueba de Adams vista de perfil, la cifosis postural muestra un arco suave que corrige completamente en hiperextensión prona o sobre un rodillo (sin acuñamiento vertebral), mientras que Scheuermann presenta una angulación aguda rígida que no corrige.",
                            "El tratamiento conservador (fisioterapia de extensores dorsales e isquiotibiales y observación) basta en curvas <50°–60°; entre 55° y 75° en adolescentes con crecimiento remanente se indica corsé de extensión (Milwaukee para ápex alto >T8 o TLSO modificado para ápex bajo) para modular el crecimiento de los platillos anteriores.",
                            "La cirugía (instrumentación posterior con osteotomías de Ponte multinivel para acortar la columna posterior y restaurar el perfil sagital) se reserva a curvas >70°–75° con dolor refractario, progresión documentada, deformidad cosmética grave o compromiso neurológico. Regla clave de seguridad: NO corregir más del 50 % de la cifosis ni olvidar incluir la primera vértebra lordótica distal para prevenir la cifosis de la unión proximal o distal (PJK/DJK).",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-escoliosis.png",
                            "Evaluación del plano sagital en deformidades toracolumbares y objetivos de corrección armónica.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Deformidad espinal del adulto (ASD) y biomecánica espinopélvica (PI = PT + SS)",
                        "rotulos": ["Cono de economía", "PI = PT + SS", "Parámetros Schwab-SRS"],
                        "puntos": [
                            "La deformidad espinal del adulto incluye tanto escoliosis idiopática no tratada que degenera como escoliosis degenerativa 'de novo' (iniciada tras los 50 años por colapso discal asimétrico y artrosis facetaria lumbar), caracterizándose a diferencia del adolescente por dolor mecánico, radiculopatía, estenosis y pérdida progresiva del balance sagital.",
                            "El concepto del 'cono de economía' de Dubousset explica que el ser humano mantiene la bipedestación con mínimo gasto muscular cuando la cabeza cae centrada sobre el sacro; al perderse la lordosis lumbar, el paciente recluta mecanismos compensatorios fatigantes: retroversión pélvica, extensión de cadera y flexión de rodillas.",
                            "Ecuación espinopélvica fundamental que todo R3 debe memorizar: Incidencia Pélvica (PI) = Inclinación Pélvica (PT, pelvic tilt) + Pendiente Sacra (SS, sacral slope). La PI es un parámetro morfológico fijo tras el crecimiento (promedio ~50°–55°), mientras que PT y SS son parámetros posicionales que cambian cuando la pelvis retrovierte para compensar una columna cifótica.",
                            "Objetivos de alineación de la clasificación SRS-Schwab correlacionados directamente con la calidad de vida (ODI y SF-36): desajuste entre incidencia pélvica y lordosis lumbar (PI − LL) <10°, inclinación pélvica (PT) <20°–25° y eje sagital vertical (SVA, plomada de C7 al borde posterosuperior de S1) <4–5 cm (ajustando metas ligeramente más permisivas en ancianos frágiles para reducir PJK).",
                            "La clasificación SRS-Schwab categoriza las curvas del adulto en cuatro tipos (T torácica, L lumbar/toracolumbar, D doble, N solo sagital sin curva coronal >30°) más los tres modificadores sagitales (PI-LL, SVA y PT), porque la discapacidad del adulto depende mucho más del desbalance sagital que del ángulo de Cobb coronal.",
                        ],
                        "figura": fig_svg(
                            "r3-col-deformidades-lenke.svg",
                            "Relación matemática PI = PT + SS y metas de alineación sagital SRS-Schwab en la deformidad del adulto.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Principios quirúrgicos en deformidad del adulto: osteotomías y fijación espinopélvica",
                        "rotulos": ["Clasificación Schwab osteotomías", "Osteotomía de Ponte vs PSO", "Tornillos S2AI"],
                        "puntos": [
                            "La cirugía de deformidad del adulto tiene una tasa de complicaciones significativas (20–40 %), por lo que siempre se agota el manejo multidisciplinario (rehabilitación, infiltraciones selectivas, optimización de densidad mineral ósea con teriparatida/romosozumab antes de operar si hay osteoporosis) y se definen metas funcionales claras con el paciente.",
                            "La clasificación de Schwab divide las osteotomías espinales en 6 grados crecientes de resección y corrección: Grado 1 (facetectomía parcial), Grado 2 (osteotomía de Ponte / Smith-Petersen: resección de ligamento amarillo y facetas bilaterales, aporta ~5°–10° de lordosis por nivel si el disco anterior es móvil), Grado 3 (osteotomía de sustracción pedicular o PSO: cuña posterior de cierre a través de pedículos y cuerpo vertebral, aporta ~25°–35° en deformidades rígidas fijas), Grado 4 (PSO extendida con disco superior), Grado 5 (resección de columna vertebral o VCR) y Grado 6 (VCR multinivel).",
                            "En construcciones largas que llegan hasta S1 (fusiones desde columna torácica hasta el sacro), los tornillos aislados en S1 sufren altísimas fuerzas en voladizo y tasas elevadas de pseudoartrosis en L5-S1; por ello se requiere soporte intersomático anterior (ALIF o TLIF L5-S1) más fijación pélvica distal (tornillos ilíacos o tornillos S2 alar-ilíacos —S2AI— que quedan alineados en línea con los tornillos de S1 y son menos prominentes bajo la piel).",
                            "Las fusiones intersomáticas laterales (LLIF/XLIF) y anteriores (ALIF) han reducido la necesidad de PSO de alta morbilidad al permitir restaurar gran lordosis en L4-L5 y L5-S1 (donde reside ~65 % de la lordosis lumbar fisiológica) con menor sangrado intraoperatorio.",
                            "La elección de la vértebra instrumentada superior (UIV) evita detenerse en el ápex de la cifosis torácica o en la charnela toracolumbar móvil (T12-L1) cuando hay cifosis, prefiriendo T10 o T3-T4 según el balance global para proteger contra el colapso proximal.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-escoliosis.png",
                            "Integración de fijación segmentaria larga, balance sagital y anclaje espinopélvico en cirugía de deformidad.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Prevención de complicaciones mayores: PJK/PJF, pseudoartrosis y seguridad neurológica",
                        "rotulos": ["PJK y PJF", "Optimización ósea", "Control de sangrado y MEP"],
                        "puntos": [
                            "La cifosis de la unión proximal (PJK: aumento >=10° del ángulo entre la UIV y dos niveles arriba) ocurre en 20–40 % de las fusiones largas del adulto; cuando cursa con fractura del cuerpo vertebral, arrancamiento de tornillos o déficit neurológico se denomina falla de la unión proximal (PJF) y requiere revisión quirúrgica.",
                            "Las medidas más efectivas para prevenir PJK/PJF incluyen evitar la sobrecorrección agresiva en ancianos (ajustando PI-LL a metas acordes a la edad), preservar los ligamentos interespinoso y supraespinoso por encima de la UIV, usar ganchos transversos o bandas sublaminares de transición proximal y tratar agresivamente la osteoporosis preoperatoria (DEXA o unidades Hounsfield en TC <110–120 UH).",
                            "La pseudoartrosis y la rotura de barras en fusiones largas se combaten mediante cajas intersomáticas en L4-S1, aporte suficiente de injerto óseo autólogo y aloinjerto, decorticación meticulosa y configuraciones multibarra (3 o 4 barras satelitales) a través de zonas de osteotomía (PSO).",
                            "En correcciones mayores de deformidad (especialmente PSO o VCR), la pérdida sanguínea puede ser masiva: es obligatorio emplear ácido tranexámico en bolo + infusión continua, recuperador celular ('cell saver'), control de normotermia y reposición guiada de fibrinógeno y hemoderivados.",
                            "Todo cambio significativo en los potenciales evocados motores (MEP) durante las maniobras de derotación o cierre de una osteotomía exige activar la lista de verificación intraoperatoria de consenso: detener la maniobra, subir PAM >85–90 mmHg, revisar hematocrito/temperatura/anestésicos y, si no recupera, aflojar la corrección y retirar los tornillos sospechosos.",
                        ],
                        "figura": fig_svg(
                            "r3-col-deformidades-lenke.svg",
                            "Resumen de metas de alineación y prevención de cifosis de la unión proximal y déficit neurológico.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Deformidad", "Criterio diagnóstico", "Umbral conservador", "Umbral / táctica quirúrgica"],
                    "filas": [
                        ["EIA (Adolescente)", "Cobb >=10° + rotación axial", "<25° obs · 25°-40° Risser 0-2 corsé", ">45°-50° torácica: fusión posterior"],
                        ["Scheuermann", "Cifosis >45° + >=3 vért. acuñadas >=5°", "<60° fisio · 55°-75° inmaduro corsé", ">70°-75° refractaria: Ponte + fusión"],
                        ["Adulto (SRS-Schwab)", "PI-LL >10°, SVA >5 cm, PT >25°", "Rehab + infiltraciones + antiosteopor.", "Alineación sagital + TLIF/ALIF/PSO + S2AI"],
                        ["Alarmas EIA (RM)", "Torácica izq., dolor nocturno, <10 años", "RM cráneo-sacro obligatoria", "Tratar patología neuroeje antes de corregir"],
                    ],
                },
                "banderas_rojas": [
                    "Escoliosis torácica IZQUIERDA, inicio antes de los 10 años, dolor nocturno persistente o reflejos abdominales asimétricos: solicita RM de neuroeje completo antes de diagnosticar EIA.",
                    "Progresión rápida de una curva en un adolescente inmaduro sin adherencia al corsé: reevaluación estrecha para no perder ventana de corrección segura.",
                    "Cifosis de la unión proximal con dolor agudo o debilidad de piernas tras fusión larga del adulto (PJF): imagen urgente para descartar compresión medular.",
                    "Caída súbita de potenciales evocados motores (MEP) tras cerrar una osteotomía o derotar la columna: detén la cirugía, sube PAM >85 mmHg y libera la corrección si persiste.",
                ],
                "perlas": [
                    "La fórmula de oro del balance sagital es PI = PT + SS; la incidencia pélvica (PI) no cambia con la postura ni con la cirugía.",
                    "En el ensayo BRAIST, usar el corsé TLSO al menos 13–18 horas diarias redujo drásticamente la necesidad de cirugía en EIA de 25°–40°.",
                    "Para diagnosticar Scheuermann busca criterios de Sorensen: cifosis rígida >45° con al menos 3 vértebras consecutivas acuñadas >=5°.",
                    "Las metas clásicas de Schwab-SRS en el adulto son PI − LL <10°, PT <20°–25° y SVA <5 cm, ajustadas a la edad para evitar PJK.",
                    "En fusiones largas hasta el sacro, protege los tornillos de S1 combinando soporte intersomático L5-S1 y anclaje pélvico (S2AI o ilíacos).",
                ],
            },
            "guion": {
                "entrada": "Entender las deformidades de la columna marca un salto de nivel en el R3: dejas de mirar un solo disco y empiezas a leer la arquitectura completa de la cabeza a la pelvis. Hoy vamos a conectar la escoliosis idiopática del adolescente y la clasificación de Lenke con la enfermedad de Scheuermann y la ecuación espinopélvica que gobierna la cirugía del adulto.",
                "puentes": [
                    "Empezamos con la escoliosis idiopática del adolescente: cómo explorarla, cómo predecir su progresión y qué banderas rojas te exigen una resonancia de neuroeje.",
                    "Con el diagnóstico claro, revisemos cómo usar el sistema de Lenke y los umbrales exactos para observar, poner corsé o indicar cirugía.",
                    "Ahora pasemos al plano sagital juvenil: cómo distinguir la enfermedad de Scheuermann de una simple cifosis postural.",
                    "Demos el salto a la deformidad espinal del adulto y a la ecuación maestra que debes saber de memoria: PI igual a PT más SS.",
                    "Veremos cómo se corrigen estas deformidades en quirófano, desde las osteotomías de Ponte y PSO hasta los tornillos S2 alar-ilíacos.",
                    "Cerramos abordando las complicaciones que definen la cirugía de deformidad: prevención de PJK, optimización ósea y respuesta ante caídas de MEP.",
                ],
                "cierre": "Si recuerdas las banderas rojas de la escoliosis atípica, los tres componentes de Lenke y la ecuación PI = PT + SS, ya dominas el idioma de cualquier junta de cirugía de deformidad. Comprueba tu dominio ahora en el caso clínico y el cuestionario.",
            },
            "guias": [
                {"t": "Weinstein et al. — Effects of Bracing in Adolescents with Idiopathic Scoliosis (BRAIST, NEJM 2013)", "u": "https://pubmed.ncbi.nlm.nih.gov/24050141/"},
                {"t": "Lenke et al. — Adolescent Idiopathic Scoliosis: A New Classification (JBJS Am 2001)", "u": "https://pubmed.ncbi.nlm.nih.gov/11507125/"},
                {"t": "Schwab et al. — Scoliosis Research Society-Schwab Adult Spinal Deformity Classification (Spine 2012)", "u": "https://pubmed.ncbi.nlm.nih.gov/22045006/"},
                {"t": "AAOS / OrthoInfo — Idiopathic Scoliosis in Children and Adolescents", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/idiopathic-scoliosis-in-children-and-adolescents/"},
            ],
            "tarjetas": [
                card("¿Cómo se define radiográficamente una escoliosis verdadera?", "Ángulo de Cobb >=10° en radiografía PA en bipedestación acompañado de rotación vertebral axial."),
                card("¿Qué hallazgos en una escoliosis adolescente obligan a solicitar RM de neuroeje completo?", "Curva torácica izquierda, inicio <10 años, dolor nocturno intenso, progresión rápida o déficit/asimetría de reflejos abdominales."),
                card("¿Cuáles son los tres componentes del sistema de clasificación de Lenke?", "Tipo de curva (1–6), modificador lumbar (A, B, C según CSVL) y modificador sagital torácico T5-T12 (-, N, +)."),
                card("¿Cuándo se considera 'estructural' una curva menor en la clasificación de Lenke?", "Cuando no corrige a <25° en radiografías en inclinación lateral (bending) o presenta cifosis regional >=20°."),
                card("¿Qué umbrales guían observación, corsé y cirugía en EIA en crecimiento?", "<25° observación; 25°–40° (Risser 0–2) corsé TLSO >=18 h/día; >45°–50° torácica cirugía."),
                card("¿Cuáles son los criterios radiográficos de Sorensen para la enfermedad de Scheuermann?", "Cifosis torácica rígida >45° con acuñamiento anterior >=5° en al menos tres vértebras adyacentes (y nódulos de Schmorl)."),
                card("¿Cuál es la ecuación espinopélvica fundamental en el balance sagital?", "Incidencia Pélvica (PI) = Inclinación Pélvica (PT) + Pendiente Sacra (SS)."),
                card("¿Cuáles son las metas clásicas de alineación sagital SRS-Schwab en adultos?", "PI − LL <10°, PT <20°–25° y SVA <4–5 cm."),
                card("¿Qué diferencia una osteotomía de Ponte (Schwab 2) de una PSO (Schwab 3)?", "Ponte reseca elementos posteriores (5°–10°/nivel, requiere disco móvil); PSO reseca una cuña de tres columnas a través de los pedículos (25°–35° en deformidades rígidas)."),
                card("¿Por qué se añaden tornillos pélvicos (S2AI o ilíacos) en fusiones largas hasta S1?", "Para descargar el altísimo momento de palanca en L5-S1 y reducir el riesgo de aflojamiento de S1 y pseudoartrosis lumbosacra."),
                card("¿Qué define la cifosis de la unión proximal (PJK) y cuándo se convierte en PJF?", "PJK: aumento >=10° en la unión proximal; PJF: cuando asocia fractura vertebral, fallo de implantes o déficit neurológico que exige revisión."),
                card("¿Cuál es la diferencia clave entre la cifosis postural y Scheuermann en el examen físico?", "La cifosis postural es un arco suave que corrige completamente en hiperextensión; Scheuermann muestra angulación aguda rígida que no corrige."),
            ],
            "preguntas": [
                preg("Una niña de 11 años llega a consulta con una curva escoliótica torácica IZQUIERDA de 28° y reflejos abdominales abolidos del lado izquierdo. ¿Cuál es el paso diagnóstico obligatorio?", ["Solicitar RM de neuroeje completo (cráneo a sacro) para descartar patología intraespinal", "Prescribir corsé de Boston inmediatamente sin más estudios", "Observar en 1 año porque es <30°", "Programar fusión posterior de urgencia"], 0, "Una curva torácica izquierda y reflejos abdominales asimétricos son banderas rojas clásicas de siringomielia, Chiari o tumor medular."),
                preg("En una adolescente de 13 años con Risser 1 (premenárquica) y escoliosis idiopática torácica derecha de 32° sin signos neurológicos, ¿cuál es el tratamiento basado en el ensayo BRAIST?", ["Corsé toracolumbosacro (TLSO) >=18 horas al día y seguimiento clínico-radiográfico", "Observación exclusiva hasta alcanzar 50°", "Fusión instrumentada posterior inmediata", "Fisioterapia aislada sin órtesis"], 0, "Las curvas de 25°–40° en esqueleto inmaduro (Risser 0–2) son la indicación clásica de corsé TLSO con eficacia demostrada por BRAIST."),
                preg("¿Qué define a una curva como Lenke tipo 1?", ["Solo la curva torácica principal es estructural; ni la torácica proximal ni la lumbar son estructurales", "Las tres curvas son estructurales", "Solo la curva toracolumbar/lumbar es estructural", "Curva doble torácica estructural"], 0, "Lenke 1 es la curva torácica principal única estructural (~50 % de las EIA)."),
                preg("Un adolescente de 15 años presenta hipercifosis dorsal rígida de 62° que no corrige en hiperextensión, con 4 vértebras torácicas consecutivas acuñadas 7° y nódulos de Schmorl. ¿Cuál es el diagnóstico?", ["Enfermedad de Scheuermann", "Cifosis postural benigna", "Espondilitis anquilosante", "Escoliosis congénita por hemivértebra"], 0, "Cumple los criterios clásicos de Sorensen (>45°, >=3 vértebras adyacentes acuñadas >=5° y rigidez en hiperextensión)."),
                preg("Un paciente adulto tiene una incidencia pélvica (PI) de 60° y una inclinación pélvica (PT) de 32°. ¿Cuánto mide su pendiente sacra (SS) y qué indica ese PT elevado?", ["SS = 28°; el PT de 32° indica retroversión pélvica compensatoria por desbalance sagital", "SS = 92°; alineación completamente normal", "SS = 28°; anteversión pélvica excesiva", "No se puede calcular sin conocer el ángulo de Cobb"], 0, "Como PI = PT + SS, entonces SS = 60° − 32° = 28°. Un PT >25° revela retroversión pélvica compensatoria fatigante."),
                preg("En la clasificación SRS-Schwab de deformidad del adulto, ¿qué parámetro se correlaciona más fuertemente con discapacidad severa y dolor?", ["Desbalance sagital (SVA >5 cm y desajuste PI − LL >10°)", "Ángulo de Cobb coronal torácico de 35° aislado", "Presencia de nódulos de Schmorl", "Rotación vertebral grado I"], 0, "En adultos, la pérdida de alineación sagital (SVA y PI-LL) determina mucho más la discapacidad que la magnitud de la curva coronal."),
                preg("Para corregir una cifosis lumbar rígida fija de 30° en un segmento previamente fusionado en 'espalda plana' ('flatback'), ¿qué osteotomía proporciona la corrección necesaria en un solo nivel?", ["Osteotomía de sustracción pedicular (PSO, Schwab grado 3)", "Laminectomía simple descompresiva", "Osteotomía de Ponte aislada en un nivel fusionado", "Microdiscectomía unilateral"], 0, "La PSO (grado 3) reseca una cuña posterior de tres columnas y logra ~25°–35° de corrección lordótica en segmentos rígidos fusionados."),
                preg("¿Qué ventaja biomecánica y clínica ofrecen los tornillos S2 alar-ilíacos (S2AI) sobre los tornillos ilíacos tradicionales en fusiones largas del adulto?", ["Quedan alineados en línea con los tornillos S1 (sin conectores laterales) y tienen menor prominencia subcutánea", "Evitan completamente la necesidad de injerto óseo", "No requieren cruzar la articulación sacroilíaca", "Solo sirven en adolescentes"], 0, "Los tornillos S2AI se insertan más profundos y en línea con la barra lumbar, disminuyendo dolor por implante prominente y disección muscular."),
            ],
            "caso": {
                "titulo": "Deformidad sagital del adulto con espalda plana posquirúrgica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 67 años con antecedente de fusión lumbar L3-L5 hace 8 años que ahora camina encorvada hacia adelante, requiere bastón a los 30 metros y refiere fatiga extrema en muslos al estar de pie. En tele-radiografía lateral completa mides: PI 58°, LL 18° (PI-LL = 40°), PT 34° y SVA +11 cm. Densitometría DEXA muestra T-score femoral de -2.9. ¿Cuál es el paso inicial más prudente antes de programar una reconstrucción mayor?",
                        "opciones": [
                            {"t": "Optimizar su salud ósea (tratamiento anabólico antiosteoporótico 3–6 meses), evaluar balance global y descartar estenosis focal antes de planear la reconstrucción sagital", "ok": True, "ir": "n2", "fb": "Excelente criterio de R3: operar una deformidad mayor con T-score de -2.9 sin optimización ósea dispara la falla de tornillos y la PJF."},
                            {"t": "Realizar una laminectomía L2-L3 aislada esta semana sin corregir el balance sagital", "ok": False, "ir": "n1", "fb": "Error: descomprimir arriba de una fusión con SVA +11 cm y PI-LL de 40° agrava la inestabilidad y la cifosis proximal."},
                            {"t": "Indicar una osteotomía de sustracción pedicular mañana mismo sin estudio óseo ni preparación", "ok": False, "ir": "n1", "fb": "Riesgo altísimo: la osteoporosis severa no tratada es el predictor principal de arrancamiento de tornillos y cifosis de la unión proximal."},
                        ],
                    },
                    "n2": {
                        "texto": "Seis meses después, tras terapia anabólica ósea y optimización nutricional, planeas la corrección sagital con extensión a T10 y anclaje inferior a pelvis. ¿Cuál es la combinación biomecánica correcta para proteger L5-S1 y reducir el riesgo de PJK?",
                        "opciones": [
                            {"t": "Soporte intersomático anterior/TLIF en L5-S1 + fijación pélvica S2AI, restaurar lordosis ajustada a la edad y preservar los ligamentos posteriores sobre T10", "ok": True, "ir": "fin", "fb": "Plan quirúrgico impecable: el anclaje S2AI + caja L5-S1 protege contra pseudoartrosis distal y evitar la sobrecorrección + respetar los ligamentos proximales minimiza la PJK."},
                            {"t": "Detener los tornillos exclusivamente en S1 sin caja intersomática y resecar el ligamento supraespinoso T9-T10", "ok": False, "ir": "n2", "fb": "Alto riesgo de doble fracaso: pseudoartrosis/arrancamiento en S1 y falla mecánica de la unión proximal T9-T10."},
                            {"t": "Sobrecorregir la lordosis a 75° (PI-LL negativo extremo) para dejarla completamente recta", "ok": False, "ir": "n2", "fb": "Error reconocido: la sobrecorrección sagital en adultos mayores eleva drásticamente la incidencia de PJK/PJF."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La paciente completa su reconstrucción T10-pelvis con corrección del SVA a +3.5 cm y PI-LL de 8°, manteniendo íntegros los MEP durante todo el procedimiento. Al año camina 40 minutos erguida sin bastón y con puente óseo sólido.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Infecciones y tumores de columna
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-col-infecciones-tumores",
            "titulo": "Infecciones y tumores de columna",
            "anio": "R3",
            "bloque": 3,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Espondilodiscitis piógena y tuberculosa (Pott), metástasis vertebrales (SINS y NOMS)",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 62 años con antecedente de carcinoma renal tratado hace 2 años llega a urgencias con dolor torácico mecánico al sentarse y debilidad progresiva en piernas (3/5) de 36 horas. La RM muestra metástasis lítica en T7 con colapso >50 %, involucro pedicular bilateral y compresión epidural severa (Bilsky grado 3): ¿qué puntaje SINS tiene, por qué no basta la radioterapia convencional sola y cuál es la conducta según el marco NOMS?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las infecciones vertebrales y los tumores espinales constituyen escenarios de alta trascendencia donde el ortopedista debe integrar el razonamiento microbiológico, oncológico y biomecánico bajo presión de tiempo para evitar paraplejía irreversible. Un error común en urgencias es iniciar antibióticos empíricos antes de aislar el germen en una espondilodiscitis estable, o enviar directamente a radioterapia convencional una metástasis radiorresistente con inestabilidad mecánica y compresión epidural de alto grado. En esta clase dominarás el diagnóstico diferencial entre espondilodiscitis piógena y mal de Pott, la escala SINS de inestabilidad neoplásica y el marco multidisciplinario NOMS.",
                "secciones": [
                    {
                        "h": "1. Espondilodiscitis piógena: fisiopatología, microbiología y diagnóstico de certeza",
                        "rotulos": ["Diseminación hematógena", "S. aureus #1", "Biopsia preantibiótico"],
                        "puntos": [
                            "La espondilodiscitis piógena del adulto se produce principalmente por diseminación hematógena arterial hacia las metáfisis anteriores subcondrales (donde las arterias terminales forman asas de flujo lento), invadiendo rápidamente el disco intervertebral adyacente y el platillo vertebral vecino; afecta con mayor frecuencia la columna lumbar (~55–60 %), seguida de la torácica (~30 %) y la cervical (~10 %).",
                            "El agente etiológico más frecuente es Staphylococcus aureus (40–60 %, incluyendo SARM en pacientes hospitalizados o con catéteres), seguido de bacilos gramnegativos (Escherichia coli en pacientes con infección urinaria, Pseudomonas aeruginosa en usuarios de drogas intravenosas), estreptococos y Brucella en zonas endémicas de México (consumo de lácteos no pasteurizados).",
                            "La presentación clásica es dolor axial progresivo de reposo y nocturno que no cede con analgésicos habituales; la fiebre puede estar ausente en 30–50 % de los casos, pero la proteína C reactiva (PCR) y la velocidad de sedimentación globular (VSG) están elevadas en >90–95 % de los pacientes (siendo la PCR el mejor marcador para vigilar respuesta terapéutica).",
                            "La resonancia magnética con gadolinio es el estudio de elección (sensibilidad y especificidad >90 %): muestra hipointensidad en T1 e hiperintensidad en T2/STIR en ambos cuerpos vertebrales y el disco intervertebral interpuesto, con realce periférico de abscesos epidurales o paravertebrales.",
                            "Regla de oro diagnóstica (guías IDSA): en todo paciente hemodinámicamente estable y SIN déficit neurológico agudo, se debe SUSPENDER o diferir el inicio de antibióticos empíricos hasta obtener al menos dos juegos de hemocultivos y una biopsia vertebral percutánea guiada por TC (para cultivo aerobio, anaerobio, micobacterias, hongos e histopatología); solo la sepsis grave o el deterioro neurológico agudo justifican antibiótico empírico inmediato.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-tumor-cifo.png",
                            "Lesiones destructivas vertebrales con invasión del canal epidural y principios de estabilización espinal.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Tuberculosis vertebral (Mal de Pott): claves diagnósticas y diferencias con la infección piógena",
                        "rotulos": ["Respeto discal inicial", "Diseminación subligamentaria", "Cifosis angular (giba)"],
                        "puntos": [
                            "La tuberculosis vertebral (mal de Pott) representa ~50 % de los casos de tuberculosis osteoarticular y conserva alta relevancia epidemiológica en México y Latinoamérica; afecta clásicamente la región torácica baja y la unión toracolumbar (T8-L1).",
                            "A diferencia de los gérmenes piógenos, Mycobacterium tuberculosis carece de enzimas proteolíticas que destruyan el disco rápidamente: por ello el disco intervertebral se respeta en las etapas iniciales, mientras la infección se extiende por debajo del ligamento longitudinal anterior afectando múltiples cuerpos vertebrales contiguos o no contiguos ('lesiones en salto', por lo que la RM debe incluir toda la columna).",
                            "Produce grandes abscesos paravertebrales fríos de pared fina y lisa (clásico absceso del músculo psoas que puede calcificarse o drenar a la ingle) con escasa respuesta inflamatoria sistémica y colapso vertebral anterior progresivo que genera una cifosis angular severa ('giba de Pott').",
                            "El diagnóstico microbiológico requiere baciloscopia, cultivo en medios específicos (Löwenstein-Jensen o MGIT), prueba molecular Xpert MTB/RIF (que detecta ADN micobacteriano y resistencia a rifampicina en horas) e histopatología con granulomas caseificantes y células gigantes de Langhans.",
                            "La piedra angular del tratamiento es la poliquimioterapia antituberculosa supervisada (esquema estándar 2 meses de isoniazida, rifampicina, pirazinamida y etambutol seguidos de 7–10 meses de isoniazida y rifampicina, completando 9–12 meses en afección osteoarticular), reservando la cirugía para déficit neurológico que no mejora o empeora, absceso compresivo, cifosis >30°–40° (o signos de 'columna en riesgo' en niños) e inestabilidad franca.",
                        ],
                        "figura": fig_svg(
                            "r3-col-infeccion-tumor.svg",
                            "Cuadro comparativo entre espondilodiscitis piógena y mal de Pott, más algoritmos SINS y NOMS en metástasis vertebrales.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Indicaciones quirúrgicas y reconstrucción en infecciones vertebrales",
                        "rotulos": ["Absceso epidural", "Desbridamiento anterior", "Instrumentación en infección"],
                        "puntos": [
                            "El manejo médico de la espondilodiscitis piógena sin complicaciones consiste en antibiótico dirigido IV/oral de alta biodisponibilidad durante 6 semanas (el ensayo aleatorizado de Bernard demostró que 6 semanas son no inferiores a 12 semanas en espondilodiscitis piógena no complicada) junto con órtesis externa y vigilancia semanal de PCR.",
                            "Las cinco indicaciones quirúrgicas formales en infección espinal son: 1) déficit neurológico agudo o progresivo; 2) absceso epidural sintomático; 3) fracaso del manejo antibiótico o sepsis persistente; 4) inestabilidad segmentaria o deformidad cifótica progresiva por destrucción de columna anterior; y 5) falla de biopsia percutánea con necesidad de muestra abierta.",
                            "Un error grave en el absceso epidural anterior con destrucción del cuerpo vertebral es hacer una laminectomía posterior aislada sin estabilización: al retirar la banda de tensión posterior cuando la columna anterior ya está destruida, la columna colapsa en cifosis catastrófica empeorando la compresión medular.",
                            "Cuando se requiere reconstruir la columna anterior tras desbridamiento radical del tejido necrótico, la colocación de cajas de titanio o malla rellenas de autoinjerto (costilla o cresta ilíaca) más instrumentación pedicular posterior de titanio es segura en presencia de infección activa, siempre que se logre desbridamiento exhaustivo y terapia antimicrobiana dirigida (el titanio forma menos biopelícula que el acero inoxidable).",
                            "El absceso epidural espinal puro (tríada clásica de dolor dorsal, fiebre y déficit neurológico, aunque presente completa solo en ~10–15 %) requiere descompresión quirúrgica de emergencia en pacientes con déficit neurológico instaurado, pues el tiempo de compresión e isquemia venosa dicta el pronóstico de recuperación.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-tumor-cifo.png",
                            "Principio de descompresión circunferencial y soporte de columna anterior en lesiones destructivas toracolumbares.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Metástasis vertebrales: epidemiología y escala de inestabilidad neoplásica (SINS)",
                        "rotulos": ["Tumores primarios frecuentes", "Escala SINS (0–18)", "Dolor mecánico vs biológico"],
                        "puntos": [
                            "La columna vertebral es el sitio más frecuente de metástasis esqueléticas (hasta 30–70 % de los pacientes con cáncer avanzado); los cinco tumores primarios más frecuentes son mama, próstata, pulmón, riñón y tiroides (además de mieloma múltiple y linfoma). Cerca del 70 % de las metástasis espinales sintomáticas se localizan en la columna torácica.",
                            "A diferencia de la infección, las metástasis vertebrales casi siempre respetan el disco intervertebral y destruyen precozmente el pedículo ('signo del búho tuerto' o pedículo ausente en la radiografía AP) y la cortical posterior del cuerpo vertebral.",
                            "Es crucial distinguir el dolor biológico tumoral (dolor nocturno y de reposo que responde bien a esteroides y radioterapia) del dolor mecánico por inestabilidad (dolor agudo al cargar peso, sentarse o girar en la cama que calma al acostarse y NO mejora con radioterapia sino con estabilización).",
                            "La escala SINS (Spinal Instability Neoplastic Score, 0 a 18 puntos) evalúa 6 parámetros objetivos: 1) Localización (uniones O-C2, C7-T2, T11-L1, L5-S1 = 3 pts; móvil C3-C6/L2-L4 = 2; semirrígida T3-T10 = 1; rígida S2-S5 = 0); 2) Dolor mecánico (3 pts), ocasional no mecánico (1), indoloro (0); 3) Lesión ósea lítica (2), mixta (1), blástica (0); 4) Alineación radiográfica con subluxación/traslación (4), deformidad de novo (2), normal (0); 5) Colapso vertebral >50 % (3), <50 % (2), sin colapso pero >50 % cuerpo afectado (1), ninguno (0); y 6) Involucro posterolateral bilateral (3), unilateral (1), ninguno (0).",
                            "Interpretación clínica de SINS: 0–6 puntos = columna estable; 7–12 puntos = inestabilidad indeterminada o potencial (requiere valoración por cirujano de columna); 13–18 puntos = inestabilidad franca (indicación de estabilización quirúrgica si el estado sistémico del paciente lo permite).",
                        ],
                        "figura": fig_svg(
                            "r3-col-infeccion-tumor.svg",
                            "Cálculo práctico de los 6 parámetros de la escala SINS y su integración dentro del algoritmo NOMS.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Marco decisorio NOMS, cirugía de separación y tumores primarios espinales",
                        "rotulos": ["Marco NOMS", "Cirugía de separación + SBRT", "Tumores primarios (WBB)"],
                        "puntos": [
                            "El marco multidisciplinario NOMS (Memorial Sloan Kettering) guía el tratamiento de toda metástasis espinal a través de cuatro pilares: Neurológico (grado de compresión epidural ESCC de Bilsky 0–3 y presencia de mielopatía), Oncológico (radiosensibilidad del tumor a radioterapia convencional cEBRT vs radiorresistencia), Mecánico (estabilidad mediante SINS) y Sistémico (expectativa de vida >3 meses y capacidad para tolerar cirugía).",
                            "Tumores altamente radiosensibles (mieloma, linfoma, seminoma) e intermedios (mama, próstata) sin inestabilidad mecánica suelen responder bien a radioterapia convencional incluso con compresión epidural moderada; en cambio, los tumores radiorresistentes (carcinoma de células renales, tiroides, melanoma, sarcoma, colon y pulmón de células no pequeñas) con compresión epidural de alto grado (Bilsky 2–3) NO se controlan con radioterapia externa convencional.",
                            "La revolución actual en metástasis radiorresistentes con compresión epidural severa es la 'cirugía de separación': descompresión circunferencial epidural suficiente para crear un margen de 2–3 mm entre el tumor y la médula espinal más estabilización con tornillos pediculares (sin necesidad de resecar todo el cuerpo tumoral con alta morbilidad), seguida en 2–4 semanas de radiocirugía estereotáctica corporal (SBRT) de alta dosis ablativa que logra control local >85–90 %.",
                            "En el ensayo seminal de Patchell (Lancet 2005), la descompresión quirúrgica directa más radioterapia en compresión medular metastásica aguda permitió conservar o recuperar la marcha en 84 % de los pacientes frente a 57 % con radioterapia sola. Recordatorio vital: en carcinoma renal o tiroideo metastásico, realiza SIEMPRE embolización arterial preoperatoria 24–48 h antes de operar para evitar hemorragia catastrófica.",
                            "Por contraste absoluto con las metástasis, los tumores óseos primarios malignos de columna (cordoma sacro/cervical, condrosarcoma, osteosarcoma) se estadifican con el sistema de Weinstein-Boriani-Biagini (WBB) y requieren resección EN BLOQUE con márgenes amplios libres de tumor (espondilectomía en bloque); una biopsia mal planeada o un curetaje intralesional arruinan definitivamente la posibilidad de curación.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-tumor-cifo.png",
                            "Concepto de descompresión de separación alrededor del saco tecal y estabilización pedicular para radiocirugía adyuvante.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Manejo agudo en urgencias y cuidados perioperatorios oncológicos",
                        "rotulos": ["Dexametasona aguda", "Embolización preoperatoria", "Cierre y radioterapia"],
                        "puntos": [
                            "Ante toda sospecha clínica y radiológica de compresión medular metastásica aguda (déficit motor o sensitivo reciente), administra dexametasona IV inmediatamente (bolo de 10 mg IV seguido de 4 mg cada 6 horas, dosis moderada que ofrece igual eficacia con menos efectos adversos que las dosis históricas de 100 mg) mientras se coordina la junta multidisciplinaria de columna y radiooncología.",
                            "Excepción crítica a los esteroides antes de biopsia: si el paciente NO tiene diagnóstico histológico previo y existe sospecha de linfoma primario o mieloma con estado neurológico estable, evita dexametasona hasta tomar la biopsia porque la lisis linfocitaria inducida por esteroides puede arrojar un falso negativo histopatológico.",
                            "Antes de operar una metástasis espinal, revisa siempre el pronóstico sistémico y las comorbilidades (escalas modificadas de Tokuhashi/Tomita o modelos modernos como SORG) y el riesgo de cicatrización: los pacientes previamente irradiados o en tratamiento con inhibidores de VEGF (bevacizumab, sunitinib) tienen altísimo riesgo de dehiscencia de herida e infección, exigiendo suspensión previa y cierre meticuloso por planos o asistido por cirugía plástica.",
                            "Las barras y tornillos de fibra de carbono reforzada con PEEK se emplean cada vez más en oncología espinal porque eliminan los artefactos metálicos en la RM y TC de planeación, mejorando la precisión dosimétrica de la SBRT y la vigilancia de recurrencia local.",
                            "La profilaxis tromboembólica mecánica y farmacológica oportuna es obligatoria en pacientes con tumores espinales (estado protrombótico más inmovilidad), balanceando el riesgo de hematoma epidural en las primeras 48 horas posoperatorias.",
                        ],
                        "figura": fig_svg(
                            "r3-col-infeccion-tumor.svg",
                            "Checklist de urgencia en infecciones y metástasis espinales: biopsia, esteroides, embolización y tiempos de radioterapia.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Entidad", "Signo radiológico clave", "Acción diagnóstica / médica", "Indicación quirúrgica principal"],
                    "filas": [
                        ["Espondilodiscitis piógena", "Destrucción discal precoz + platillos", "Biopsia TC + hemocultivo ANTES de ATB", "Déficit neurológico, absceso epidural, sepsis"],
                        ["Mal de Pott (TB)", "Disco respetado al inicio, absceso frío", "Xpert MTB/RIF + cultivo + 9–12 m antifím.", "Déficit progresivo, cifosis >30–40°, inestab."],
                        ["Metástasis SINS >=13", "Destrucción pedicular, colapso, dolor mec.", "Embolizar si renal/tiroides + oncología", "Estabilización +/- descompresión"],
                        ["Compresión Bilsky 2-3", "Oblitera LCR / deforma médula", "Dexametasona 10 mg IV (si cáncer conocido)", "Cirugía de separación + SBRT si radiorresist."],
                    ],
                },
                "banderas_rojas": [
                    "Compresión medular metastásica con déficit motor de menos de 48 horas de evolución: urgencia neuroquirúrgica/ortopédica + dexametasona IV inmediata para salvar la marcha.",
                    "Metástasis hipervascular de carcinoma renal o tiroides llevada a quirófano sin embolización preoperatoria: riesgo de hemorragia masiva incoercible.",
                    "Iniciar antibiótico empírico en un paciente con espondilodiscitis estable sin sepsis ni déficit antes de tomar hemocultivos y biopsia: reduce drásticamente el rendimiento microbiológico.",
                    "Realizar laminectomía posterior aislada en una infección o metástasis que destruye la columna anterior: provoca colapso cifótico y paraplejía posoperatoria.",
                ],
                "perlas": [
                    "Espondilodiscitis piógena destruye el disco temprano; tuberculosis (Pott) y metástasis respetan el disco al inicio.",
                    "Si el paciente con espondilodiscitis está estable y neurológicamente intacto: biopsia por TC y hemocultivos ANTES del antibiótico.",
                    "SINS 0–6 estable · 7–12 potencialmente inestable · 13–18 inestable (la radioterapia sola NO corrige el dolor mecánico por inestabilidad).",
                    "Metástasis radiorresistente (renal, tiroides, melanoma, sarcoma, colon) con Bilsky 2–3 -> cirugía de separación + SBRT.",
                    "Tumor primario maligno de columna (cordoma, condrosarcoma): jamás hagas curetaje intralesional; requiere resección en bloque (WBB).",
                ],
            },
            "guion": {
                "entrada": "Cuando te interconsultan por un paciente con dolor dorsal nocturno y debilidad en las piernas, las dos grandes causas que no puedes confundir ni retrasar son la infección vertebral y las metástasis espinales. Hoy aprenderás a diferenciar la espondilodiscitis piógena del mal de Pott, a calcular con soltura la escala SINS y a aplicar el marco NOMS como en un centro oncológico de referencia.",
                "puentes": [
                    "Empecemos con la espondilodiscitis piógena: por qué empieza en el platillo anterior y por qué la regla de biopsiar antes del antibiótico cambia el pronóstico.",
                    "Ahora comparémosla con el mal de Pott, tan relevante en nuestra práctica en México: respeto inicial del disco, absceso frío y lesiones en salto.",
                    "Revisemos cuándo una infección vertebral necesita quirófano y por qué una laminectomía aislada puede ser un error catastrófico.",
                    "Pasemos a las metástasis vertebrales: cómo distinguir el dolor mecánico del biológico y cómo puntuar los seis rubros de la escala SINS.",
                    "Integraremos todo dentro del marco NOMS y la cirugía de separación combinada con radiocirugía estereotáctica, diferenciándola de los tumores primarios en bloque.",
                    "Cerramos con el protocolo agudo de urgencias: dexametasona, excepción del linfoma, embolización preoperatoria e implantes compatibles con radioterapia.",
                ],
                "cierre": "Grábate estas tres ideas: biopsia antes de antibiótico en infección estable, la radioterapia no estabiliza una columna con SINS alto, y en metástasis radiorresistentes con compresión epidural severa la cirugía de separación más SBRT es el estándar actual. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "IDSA Clinical Practice Guidelines — Native Vertebral Osteomyelitis in Adults (Berbari et al., CID 2015)", "u": "https://pubmed.ncbi.nlm.nih.gov/26229122/"},
                {"t": "Fisher et al. — Spinal Instability Neoplastic Score (SINS, Spine 2010)", "u": "https://pubmed.ncbi.nlm.nih.gov/20938388/"},
                {"t": "Laufer et al. — The NOMS Framework for Metastatic Spine Tumors (Oncologist 2013)", "u": "https://pubmed.ncbi.nlm.nih.gov/23709750/"},
                {"t": "Patchell et al. — Direct Decompressive Surgical Resection in Metastatic Spinal Cord Compression (Lancet 2005)", "u": "https://pubmed.ncbi.nlm.nih.gov/16112300/"},
            ],
            "tarjetas": [
                card("¿Cuál es el microorganismo más frecuente en la espondilodiscitis piógena del adulto?", "Staphylococcus aureus (40–60 %), seguido de bacilos gramnegativos (E. coli) y estreptococos."),
                card("¿Cuándo está indicado diferir los antibióticos empíricos en una sospecha de espondilodiscitis?", "En todo paciente hemodinámicamente estable y sin déficit neurológico agudo, hasta tomar hemocultivos y biopsia guiada por TC."),
                card("¿Qué diferencias radiológicas distinguen el mal de Pott de la espondilodiscitis piógena?", "Pott respeta el disco al inicio, se extiende subligamentariamente en varios niveles (lesiones en salto), produce abscesos fríos de pared lisa y cifosis angular torácica."),
                card("¿Cuál es la duración estándar de antibiótico en espondilodiscitis piógena no complicada (ensayo Bernard)?", "6 semanas (no inferior a 12 semanas), vigilando descenso sostenido de PCR."),
                card("¿Cuánto dura el esquema antituberculoso estándar para mal de Pott?", "9 a 12 meses (2 meses de fase intensiva con HRZE seguidos de 7–10 meses de HR)."),
                card("¿Cuáles son los 6 parámetros de la escala SINS (0–18 puntos)?", "Localización, dolor mecánico, calidad ósea (lítica/blástica), alineación radiográfica, colapso del cuerpo vertebral e involucro posterolateral."),
                card("¿Cómo se interpretan las tres categorías de la escala SINS?", "0–6: estable; 7–12: potencialmente inestable (valoración quirúrgica); 13–18: inestable (requiere estabilización)."),
                card("¿Qué significan las siglas del marco oncológico NOMS?", "Neurológico (Bilsky ESCC), Oncológico (radiosensibilidad), Mecánico (SINS) y Sistémico (pronóstico/tolerancia quirúrgica)."),
                card("¿En qué consiste la cirugía de separación para metástasis espinales?", "Descompresión circunferencial de 2–3 mm alrededor de la médula + estabilización pedicular para permitir radiocirugía estereotáctica (SBRT) segura en tumores radiorresistentes."),
                card("¿Qué tumores primarios metastásicos obligan a embolización arterial preoperatoria 24–48 h antes de operar la columna?", "Carcinoma de células renales y carcinoma tiroideo (metástasis altamente hipervasculares)."),
                card("¿Cuál es la dosis inicial recomendada de dexametasona IV en compresión medular metastásica aguda?", "Bolo de 10 mg IV seguido de 4 mg IV cada 6 horas (evitando darla antes de biopsia si se sospecha linfoma sin diagnóstico y paciente estable)."),
                card("¿Cómo difiere la resección de un tumor primario maligno espinal (ej. cordoma) frente a una metástasis?", "El tumor primario maligno exige resección EN BLOQUE con márgenes amplios libres de tumor (estadio WBB), nunca curetaje intralesional."),
            ],
            "preguntas": [
                preg("Un hombre de 55 años diabético consulta por lumbalgia nocturna de 4 semanas, febrícula de 37.8 °C, PCR 110 mg/L y RM con espondilodiscitis L3-L4 sin absceso epidural. Está hemodinámicamente estable y neurológicamente intacto. ¿Cuál es la siguiente acción más apropiada?", ["Tomar dos juegos de hemocultivos y biopsia guiada por TC ANTES de iniciar antibióticos", "Iniciar vancomicina + meropenem de inmediato sin biopsia", "Programar laminectomía descompresiva urgente", "Administrar dexametasona IV por 7 días"], 0, "En pacientes estables sin déficit neurológico ni sepsis, obtener diagnóstico microbiológico antes del antibiótico es la recomendación de oro de IDSA."),
                preg("¿Qué hallazgo en la resonancia magnética orienta fuertemente hacia tuberculosis vertebral (mal de Pott) en lugar de espondilodiscitis piógena?", ["Diseminación subligamentaria en 3 cuerpos torácicos con respeto relativo inicial del disco y gran absceso frío paravertebral de pared fina", "Destrucción aislada rápida del disco L4-L5 con absceso de pared gruesa irregular", "Afectación exclusiva del pedículo derecho respetando el cuerpo vertebral", "Osteofito marginal anterior sin edema en STIR"], 0, "M. tuberculosis carece de enzimas proteolíticas discales precoces y se propaga bajo el ligamento longitudinal anterior."),
                preg("Calcula la puntuación SINS de una metástasis lítica en T12 (unión toracolumbar), dolor mecánico severo al sentarse, sin subluxación ni deformidad, colapso del 60 % del cuerpo vertebral e involucro pedicular bilateral:", ["14 puntos (inestable)", "6 puntos (estable)", "9 puntos (indeterminado)", "18 puntos (máximo)"], 0, "Unión T11-L1 (3) + dolor mecánico (3) + lítica (2) + alineación normal (0) + colapso >50 % (3) + posterolateral bilateral (3) = 14 puntos (inestable)."),
                preg("Según el marco NOMS, ¿cuál es el tratamiento de elección para una metástasis de carcinoma renal en T7 con compresión epidural Bilsky grado 3, déficit motor 3/5 y buen estado sistémico?", ["Dexametasona IV, embolización arterial preoperatoria, cirugía de separación con estabilización pedicular y SBRT posoperatoria", "Radioterapia externa convencional sola porque el tumor renal es altamente radiosensible", "Vertebroplastia percutánea aislada", "Quimioterapia oral y reposo en cama"], 0, "El carcinoma renal es radiorresistente e hipervascular: requiere embolización, cirugía de separación + fijación y SBRT ablativa."),
                preg("¿Por qué está contraindicada una laminectomía posterior aislada (sin fijación) en una espondilodiscitis con destrucción severa del cuerpo vertebral y absceso epidural anterior?", ["Porque elimina la banda de tensión posterior sobre una columna anterior colapsada, desencadenando cifosis aguda y empeoramiento neurológico", "Porque impide que los antibióticos lleguen al disco", "Porque aumenta la sensibilidad del cultivo", "Porque siempre lesiona la arteria de Adamkiewicz"], 0, "Sin soporte anterior ni fijación posterior, la laminectomía desestabiliza por completo el segmento."),
                preg("Un paciente de 68 años sin antecedentes oncológicos conocidos presenta una masa lítica única en L2 con sospecha de linfoma espinal, dolor moderado y exploración neurológica normal. ¿Qué precaución debes tener antes de la biopsia?", ["Evitar administrar dexametasona antes de obtener la muestra histológica", "Dar bolo de 100 mg de dexametasona para desinflamar", "Resecar el tumor intralesionalmente sin biopsia previa", "Iniciar radioterapia empírica inmediata"], 0, "Los esteroides inducen lisis rápida de células linfoides y pueden imposibilitar el diagnóstico patológico de linfoma."),
                preg("¿Cuál es la conducta quirúrgica correcta ante un cordoma primario localizado en S3 sin metástasis a distancia?", ["Resección en bloque con márgenes amplios libres de tumor planificada en comité oncológico", "Curetaje intralesional y relleno con cemento PMMA", "Radioterapia convencional sin cirugía", "Fijación pedicular percutánea sola"], 0, "El cordoma es un tumor primario maligno radiorresistente cuya curación depende de una resección en bloque sin violar la cápsula tumoral."),
                preg("¿Cuál es el hallazgo radiográfico clásico de la metástasis vertebral en una proyección anteroposterior simple?", ["Ausencia unilateral del pedículo ('signo del búho tuerto') con conservación de la altura discal", "Desaparición precoz del espacio discal con fusión de platillos", "Caña de bambú con sindesmofitos marginales", "Acuñamiento de tres vértebras adyacentes con nódulos de Schmorl"], 0, "Las metástasis destruyen el pedículo (visible al perder >30–50 % del hueso trabecular) respetando el disco intervertebral."),
            ],
            "caso": {
                "titulo": "Compresión medular metastásica por carcinoma renal en T7",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un hombre de 62 años con antecedente de nefrectomía por carcinoma de células renales hace 2 años ingresa a urgencias por dolor dorsal mecánico severo y debilidad progresiva en ambas piernas (3/5) iniciada hace 24 horas. La RM muestra lesión lítica en T7 con colapso del 60 %, invasión pedicular bilateral y compresión epidural severa Bilsky grado 3 (SINS = 12). Su estado general es bueno (ECOG 1, expectativa >1 año). ¿Cuál es la conducta inmediata y la planeación preoperatoria clave?",
                        "opciones": [
                            {"t": "Iniciar dexametasona 10 mg IV en bolo (seguida de 4 mg c/6 h), programar embolización arterial preoperatoria urgente y planificar cirugía de separación + estabilización pedicular", "ok": True, "ir": "n2", "fb": "Manejo de excelencia: dexametasona protege la médula del edema, la embolización evita hemorragia masiva por tumor renal y el cuadro exige cirugía de separación + SBRT."},
                            {"t": "Enviar directamente a radioterapia convencional externa sin cirugía porque T7 está en columna torácica semirrígida", "ok": False, "ir": "n1", "fb": "Error oncológico y neurológico: el carcinoma renal es radiorresistente y tiene compresión Bilsky 3 con déficit motor agudo; la radioterapia convencional sola no evitará la paraplejía."},
                            {"t": "Pasar de inmediato a quirófano sin embolización para realizar un curetaje agresivo sin fijación", "ok": False, "ir": "n1", "fb": "Doble peligro: operar un carcinoma renal espinal sin embolizar produce sangrado catastrófico y descomprimir sin estabilizar provoca colapso cifótico."},
                        ],
                    },
                    "n2": {
                        "texto": "Al día siguiente, tras embolización exitosa de las arterias segmentarias T7 bilaterales, ejecutas la descompresión posterior circunferencial y fijación pedicular T5–T9. ¿Cuál es el objetivo geométrico exacto de la 'cirugía de separación' y el tratamiento adyuvante indispensable a las 2–3 semanas?",
                        "opciones": [
                            {"t": "Crear un espacio libre de 2–3 mm alrededor de todo el saco tecal para administrar radiocirugía estereotáctica corporal (SBRT) de alta dosis sin irradiar la médula", "ok": True, "ir": "fin", "fb": "Exacto: separar el tumor 2–3 mm de la médula permite entregar dosis ablativas de SBRT con control local >85–90 % en tumores radiorresistentes."},
                            {"t": "Dejar el tumor pegado a la duramadre y no administrar radioterapia posoperatoria", "ok": False, "ir": "n2", "fb": "Sin margen de separación ni radioterapia adyuvante, la recurrencia epidural y la paraplejía son prácticamente seguras."},
                            {"t": "Iniciar quimioterapia intratecal semanal sin radioterapia", "ok": False, "ir": "n2", "fb": "La quimioterapia intratecal no es el tratamiento de control local para metástasis óseas sólidas de carcinoma renal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La cirugía transcurre con sangrado controlado de 350 mL gracias a la embolización. El paciente recupera fuerza 5/5 en piernas a las 2 semanas, recibe SBRT sobre T7 a las 3 semanas tras confirmar cicatrización completa y mantiene deambulación independiente y control local al año.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Trauma vertebral quirúrgico
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-col-trauma-quirurgico",
            "titulo": "Trauma vertebral quirúrgico",
            "anio": "R3",
            "bloque": 3,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Instrumentación pedicular toracolumbar, fijación cervical anterior/posterior y cifoplastia",
            "minutos": 19,
            "preguntaInicial": "Un hombre de 38 años sufre caída de 5 metros y llega con lesión ASIA C (fuerza 2/5 en piernas) y fractura tipo estallido de L1 con disrupción del complejo ligamentario posterior en RM STIR (AOSpine B2/A4, TLICS 8): ¿cuál es la secuencia quirúrgica de urgencia, qué referencias anatómicas guían tus tornillos pediculares y cuándo está indicada la descompresión directa frente a la ligamentotaxis?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El trauma vertebral quirúrgico exige decisiones rápidas, ordenadas y anatómicas donde cada milímetro de un tornillo y cada hora de compresión medular impactan la independencia del paciente para toda la vida. Al nivel R3 ya no basta con clasificar una fractura en la radiografía: debes integrar los sistemas AOSpine y TLICS/SLIC, dominar la técnica segura de instrumentación pedicular toracolumbar y de masas laterales cervicales, manejar las luxaciones facetarias sin agravar lesiones discales ocultas y aplicar criterios basados en evidencia para la aumentación vertebral (cifoplastia/vertebroplastia) en fracturas osteoporóticas por fragilidad.",
                "secciones": [
                    {
                        "h": "1. Clasificación quirúrgica del trauma toracolumbar (AOSpine y TLICS) y momento de la cirugía",
                        "rotulos": ["AOSpine A, B y C", "Puntaje TLICS", "Descompresión <24 h"],
                        "puntos": [
                            "El sistema AOSpine toracolumbar clasifica las lesiones en tres grandes tipos de gravedad creciente: Tipo A (compresión del cuerpo vertebral con banda de tensión posterior íntegra: A0 sin daño estructural, A1 cuña de un platillo, A2 split coronal, A3 estallido incompleto de un platillo y A4 estallido completo de ambos platillos), Tipo B (disrupción de la banda de tensión: B1 transósea de Chance, B2 disrupción osteoligamentaria posterior y B3 hiperextensión anterior típica de espondilitis anquilosante o DISH) y Tipo C (desplazamiento o traslación en cualquier plano).",
                            "La escala TLICS suma tres dominios para orientar la conducta: morfología (compresión = 1, estallido = 2, traslación/rotación = 3, distracción = 4), integridad del complejo ligamentario posterior PLC (intacto = 0, indeterminado = 2, roto = 3) y estado neurológico (intacto = 0, lesión radicular = 2, lesión medular completa = 2, lesión medular incompleta o cauda equina = 3). <=3 puntos: manejo conservador; 4 puntos: zona gris; >=5 puntos: indicación quirúrgica.",
                            "La RM con secuencia STIR es el estudio más sensible para detectar ruptura oculta del complejo ligamentario posterior (ligamento supraespinoso, interespinoso, cápsulas facetarias y ligamento amarillo) en fracturas aparentemente A3/A4, cambiando el manejo de conservador a quirúrgico.",
                            "Momento quirúrgico ('Time is Spine'): las guías internacionales AOSpine y el estudio STASCIS/metaanálisis posteriores demuestran que en lesiones medulares agudas traumáticas (especialmente incompletas), la descompresión y estabilización temprana dentro de las primeras 24 horas se asocia con mayor probabilidad de mejorar >=2 grados en la escala ASIA.",
                            "En el manejo hemodinámico de la lesión medular aguda (ATLS/AOSpine), mantener una presión arterial media (PAM) entre 75–85 mmHg durante los primeros 3 a 7 días previene la isquemia medular secundaria; en contraste, las megadosis de metilprednisolona han dejado de ser recomendación obligatoria (opción restringida solo en <8 h sin contraindicaciones y desaconsejada por riesgo infeccioso/hemorrágico en la mayoría de centros).",
                        ],
                        "figura": fig_svg(
                            "r3-col-trauma-quirurgico.svg",
                            "Algoritmo quirúrgico en trauma vertebral toracolumbar, cervical y fracturas osteoporóticas.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Técnica de instrumentación pedicular toracolumbar y reconstrucción anterior",
                        "rotulos": ["Punto de entrada pedicular", "Palpación de 5 paredes", "Construcción corta vs larga"],
                        "puntos": [
                            "El tornillo pedicular es el anclaje de tres columnas más resistente de la cirugía vertebral. En la columna lumbar, el punto de entrada clásico (técnica manos libres de Kim/Roy-Camille) se sitúa en la intersección de la línea media horizontal de la apófisis transversa con el borde lateral de la faceta articular superior (o la cresta mamilar/pars), convergiendo progresivamente de ~5°–10° en L1 hasta ~20°–30° en L5-S1.",
                            "En la columna torácica, los pedículos son más estrechos (especialmente T4-T8, donde el istmo puede medir <4–5 mm) y el punto de entrada migra hacia craneal y medial en la región torácica media (borde inferior de la faceta superior y unión del tercio lateral con medio de la transversa); siempre deben revisarse las dimensiones pediculares en la TC preoperatoria.",
                            "Regla de seguridad innegociable tras labrar el trayecto con el buscador pedicular (lenke probe): palpar con palpador de punta esférica las CINCO paredes óseas (medial, lateral, superior, inferior y fondo anterior). Una brecha MEDIAL arriesga perforar el saco tecal o la médula; una brecha INFERIOR lesiona la raíz nerviosa saliente en el foramen; una perforación ANTERIOR profunda arriesga la aorta torácica/abdominal o la vena cava.",
                            "La selección entre fijación de segmento corto (1 nivel arriba y 1 abajo, añadiendo tornillos intermedios en el cuerpo fracturado si los pedículos están íntegros para aumentar rigidez y evitar colapso) frente a segmento largo (2 niveles arriba y 2 abajo) depende del grado de conminución anterior (escala de carga compartida de McCormack-Gaines >=7 puntos), la presencia de lesión tipo C, la unión toracolumbar y la calidad ósea (en espondilitis anquilosante o DISH con fractura B3 SIEMPRE se fijan >=3 niveles arriba y 3 abajo por brazos de palanca extremos).",
                            "La reducción por ligamentotaxis (distracción controlada sobre las barras apoyándose en el ligamento longitudinal posterior intacto) corrige parcialmente el fragmento retropulsado en fracturas A3/A4 recientes (<72 h); si persiste compresión medular/cauda equina con déficit neurológico incompleto, se realiza descompresión directa posterolateral (laminectomía + impactación transpedicular del fragmento o corpectomía lateral/anterior).",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-tumor-cifo.png",
                            "Concepto de instrumentación pedicular posterior y soporte vertebral en lesiones inestables toracolumbares.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "3. Trauma cervical subaxial quirúrgico: clasificación SLIC/AOSpine y luxaciones facetarias",
                        "rotulos": ["SLIC cervical", "Luxación facetaria", "Hernia discal oculta"],
                        "puntos": [
                            "El trauma cervical subaxial (C3-C7) se evalúa mediante la clasificación AOSpine cervical y la escala SLIC (morfología, complejo discoligamentario DLC y estado neurológico: >=5 puntos = indicación quirúrgica, <=3 conservador).",
                            "En luxaciones facetarias unilaterales (desplazamiento ~25 % del cuerpo vertebral) o bilaterales (desplazamiento >=50 %, altísimo riesgo de lesión medular completa), la reducción cerrada con tracción cefálica progresiva (halo o tenazas de Gardner-Wells) es segura en un paciente DESPIERTO, cooperador y con exploración neurológica seriada; si el paciente está obnubilado, intubado o desarrolla cualquier síntoma nuevo durante la tracción, se detiene y se solicita RM urgente.",
                            "Regla crítica antes de reducir una luxación facetaria en un paciente anestesiado (quirófano): descartar mediante RM una hernia discal traumática extruida detrás del cuerpo vertebral (presente en 15–40 % de las luxaciones). Si existe disco extruido significativo, se debe entrar primero por vía ANTERIOR (discectomía + reducción abierta + ACDF) para no arrastrar el disco hacia la médula durante la reducción posterior.",
                            "La elección del abordaje en trauma subaxial sigue principios claros: vía anterior (ACDF o corpectomía + placa) en estallidos con compresión anterior y luxaciones con hernia discal; vía posterior (tornillos de masa lateral o pediculares en C7-T1) en luxaciones irreductibles sin disco anterior o disrupción pura de banda de tensión posterior; y abordaje combinado 360° en luxaciones bilaterales altamente inestables, estallido + ruptura PLC o fracturas en espondilitis anquilosante.",
                            "Hasta 15–25 % de las fracturas que atraviesan el foramen transverso o luxaciones facetarias cervicales se asocian a lesión traumática de la arteria vertebral (BCVI): solicita SIEMPRE angio-TC de vasos de cuello (criterios de Denver modificados) antes de planear la cirugía.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-cervical.png",
                            "Fijación cervical anterior con placa y conceptos de estabilización posterior en el trauma subaxial.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Trauma cervical alto (C1-C2): fractura de odontoides, Jefferson y ahorcado",
                        "rotulos": ["Anderson-D'Alonzo II", "Regla de Spence (TAL)", "Fractura de Hangman"],
                        "puntos": [
                            "Las fracturas del atlas (C1, Jefferson por carga axial) se valoran según la integridad del ligamento transverso del atlas (TAL): en la proyección transoral una suma de desplazamiento lateral de las masas de C1 >6.9–8.1 mm (regla de Spence) o un intervalo atlantodental anterior (ADI) >3 mm en adultos sugiere ruptura del TAL (confirmable en RM). Con TAL íntegro se tratan con collarín rígido; con ruptura intrasustancia del TAL (Dickman tipo I) requieren fusión C1-C2 (técnica de Harms) u osteosíntesis directa de C1 en casos seleccionados.",
                            "Las fracturas de la apófisis odontoides (C2) se clasifican según Anderson y D'Alonzo: tipo I (avulsión de la punta, descartar disociación occipitocervical), tipo II (base del cuello de la odontoides — la más frecuente y de mayor riesgo de pseudoartrosis por irrigación limítrofe) y tipo III (extensión al cuerpo esponjoso de C2, alta consolidación con collarín).",
                            "En odontoides tipo II, los factores de alto riesgo de no unión con manejo conservador son edad >50 años, desplazamiento >4–6 mm, angulación >10° y desplazamiento posterior; las opciones quirúrgicas son osteosíntesis anterior con tornillo canulado de compresión (requiere trazo favorable transverso u oblicuo anterosuperior-posteroinferior, hueso de buena calidad y TAL intacto) o artrodesis posterior C1-C2 de Harms (elección en ancianos osteoporóticos, trazos oblicuos desfavorables o no unión).",
                            "La espondilolistesis traumática del axis ('fractura del ahorcado' o Hangman, clasificación de Levine-Edwards) afecta los pedículos/pars de C2: tipo I (<3 mm sin angulación) y tipo II leve suelen consolidar con collarín rígido; tipo IIa (gran angulación sin traslación, por flexión-distracción — ¡CONTRAINDICADA la tracción axial porque agrava la distracción!) y tipo III (luxación facetaria C2-C3 bilateral) requieren reducción y estabilización quirúrgica (ACDF C2-C3 o fijación posterior C2-C3).",
                            "Antes de colocar cualquier tornillo en C2 (pars, pedículo o transarticular), revisa los cortes axiales y sagitales de angio-TC para identificar una arteria vertebral de trayectoria alta ('high-riding vertebral artery', presente hasta en 20 % de la población), en cuyo caso se sustituye el tornillo pedicular por tornillo translaminar de C2.",
                        ],
                        "figura": fig_svg(
                            "r3-col-trauma-quirurgico.svg",
                            "Resumen de criterios quirúrgicos en trauma cervical alto (C1-C2), subaxial y toracolumbar.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Fracturas vertebrales osteoporóticas por fragilidad: evaluación y cifoplastia",
                        "rotulos": ["Clasificación OF", "Edema en RM STIR", "Cifoplastia con balón"],
                        "puntos": [
                            "Las fracturas vertebrales por compresión osteoporóticas (OVCF) son las fracturas por fragilidad más frecuentes y conllevan aumento significativo de mortalidad por dolor incapacitante, restricción ventilatoria por cifosis y encamamiento; la clasificación alemana OF (Osteoporotic Fracture 1–5) ayuda a distinguir fracturas estables (OF1–OF2) de fracturas con colapso de pared posterior, inestabilidad o necrosis intravertebral de Kümmell (OF3–OF5).",
                            "El tratamiento de primera línea en la gran mayoría de las OVCF estables sin compromiso neurológico es conservador: analgesia multimodal (evitando opioides prolongados en ancianos), movilización precoz, órtesis hiperextensora confortable y, de manera obligatoria, inicio inmediato de tratamiento farmacológico antiosteoporótico (vitamina D, calcio y bifosfonato, denosumab o anabólico como teriparatida/romosozumab) para prevenir la cascada de fracturas adyacentes.",
                            "La aumentación vertebral percutánea (vertebroplastia o cifoplastia con balón) está reservada para pacientes con dolor mecánico incapacitante refractario tras 2–6 semanas de manejo médico (o pacientes hospitalizados incapaces de movilizarse por dolor severo) en quienes la RM en secuencia STIR demuestra edema óseo agudo/subagudo concordante con el nivel doloroso.",
                            "En la cifoplastia percutánea con balón, se accede por vía transpedicular (o extrapedicular en niveles torácicos altos) bajo control fluoroscópico biplanar estricto, se infla un balón de alta presión para compactar el hueso esponjoso, restaurar parcialmente la altura y crear una cavidad de baja presión que se rellena con polimetilmetacrilato (PMMA) viscoso, reduciendo significativamente las tasas de fuga extravertebral de cemento frente a la vertebroplastia de alta presión.",
                            "En fracturas osteoporóticas inestables con retropulsión severa o déficit neurológico (OF4–OF5 o enfermedad de Kümmell con pseudoartrosis móvil), la cifoplastia aislada está contraindicada por riesgo de extrusión posterior del cemento hacia el canal; requieren estabilización posterior con tornillos pediculares aumentados con cemento (fenestrados) y descompresión si hay compromiso neurológico.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-tumor-cifo.png",
                            "Principio de aumentación vertebral transpedicular (cifoplastia) en fracturas por fragilidad y prevención de fuga de cemento.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Complicaciones quirúrgicas, vigilancia neurovascular y rehabilitación postraumática",
                        "rotulos": ["Fuga de cemento", "Falla de implantes", "Profilaxis TVP y rehabilitación"],
                        "puntos": [
                            "Las complicaciones graves de la cifoplastia/vertebroplastia son la fuga de cemento hacia el canal espinal (riesgo de compresión térmica/mecánica medular o radicular que exige descompresión urgente si da déficit) y la embolia pulmonar por cemento a través del plexo venoso paravertebral (se previene inyectando PMMA solo en consistencia pastosa 'de pasta dental', bajo fluoroscopía continua lateral y deteniendo de inmediato ante cualquier escape venoso o cortical posterior).",
                            "Una fractura vertebral en un paciente con espondilitis anquilosante o hiperostosis esquelética difusa idiopática (DISH) tras una caída trivial desde su propia altura ('fractura en barra de gis' o AOSpine B3) es extremadamente inestable: exige TC y RM de columna completa (frecuentes fracturas no contiguas y hematomas epidurales), collarín ajustado a su cifosis basal (nunca forzar extensión plana sobre la tabla rígida porque produce cuadriplejía iatrogénica) y fijación larga de >=3 niveles por encima y por debajo.",
                            "Los pacientes con lesión medular traumática presentan alto riesgo de tromboembolismo venoso (TVP/TEP), úlceras por presión, disreflexia autonómica (en lesiones por encima de T6: crisis hipertensiva severa con bradicardia desencadenada por globo vesical o fecaloma) e infecciones respiratorias y urinarias.",
                            "La profilaxis tromboembólica mecánica (compresión neumática intermitente) se inicia al ingreso y la profilaxis farmacológica (HBPM) se introduce habitualmente dentro de las primeras 48–72 horas tras confirmar estabilidad hemodinámica y hemostasia posoperatoria.",
                            "El retiro de implantes en trauma toracolumbar fijado sin fusión (fijación percutánea temporal de fracturas A3/A4) puede considerarse entre los 9 y 12 meses una vez confirmada la consolidación vertebral en TC, sobre todo en segmentos móviles lumbares en pacientes jóvenes.",
                        ],
                        "figura": fig_svg(
                            "r3-col-trauma-quirurgico.svg",
                            "Puntos de control perioperatorio: seguridad del cemento, espondilitis anquilosante y prevención de complicaciones sistémicas.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario traumático", "Estudio clave previo", "Indicaciones quirúrgicas", "Técnica estándar"],
                    "filas": [
                        ["Toracolumbar B/C o TLICS >=5", "TC + RM STIR (ver PLC)", "Inestabilidad PLC o déficit <24 h", "Tornillos pediculares +/- descompresión"],
                        ["Luxación facetaria cervical", "Angio-TC + RM (ver disco)", "Irreductible, inestable o déficit", "ACDF si disco extruido; post. o 360°"],
                        ["Odontoides tipo II anciano", "TC + angio-TC (arteria vert.)", "Desplaz. >5 mm, >50 a, no unión", "Artrodesis posterior C1-C2 (Harms)"],
                        ["Fractura osteoporótica (OVCF)", "RM STIR (edema agudo)", "Dolor refractario >2–6 sem sin déf.", "Cifoplastia con balón + antiosteopor."],
                    ],
                },
                "banderas_rojas": [
                    "Paciente con espondilitis anquilosante o DISH con dolor dorsal nuevo tras caída leve: descarta fractura en barra de gis con TC/RM y JAMÁS lo acuestes plano forzando extensión cervical.",
                    "Fractura de Hangman tipo IIa (gran angulación por flexión-distracción): la tracción cefálica axial está CONTRAINDICADA porque distrae la médula.",
                    "Lesión medular aguda traumática incompleta: prioriza descompresión y estabilización en <24 horas manteniendo PAM de 75–85 mmHg.",
                    "Fuga de cemento posterior hacia el canal o plexo venoso durante una cifoplastia: detén inmediatamente la inyección y evalúa estado neurológico al despertar.",
                ],
                "perlas": [
                    "En trauma toracolumbar, una RM STIR positiva para ruptura del PLC eleva el TLICS en +3 puntos y convierte una aparente A3 en una lesión quirúrgica B2.",
                    "Antes de insertar cada tornillo pedicular palpa las 5 paredes óseas: medial protege la médula, inferior protege la raíz saliente y anterior protege los grandes vasos.",
                    "Si una luxación facetaria cervical tiene hernia discal extruida en RM, descomprime por vía ANTERIOR antes de reducir para no impactar el disco contra la médula.",
                    "Solicita angio-TC cervical en toda fractura de foramen transverso o luxación facetaria para descartar lesión de arteria vertebral.",
                    "Ninguna cifoplastia está completa si el paciente egresa sin diagnóstico y tratamiento médico formal de su osteoporosis.",
                ],
            },
            "guion": {
                "entrada": "En la guardia de trauma ortopédico, pocas situaciones ponen tan a prueba tu criterio como una fractura inestable de columna. Hoy vas a integrar el paso del diagnóstico al quirófano: cómo aplicar AOSpine y TLICS en menos de dos minutos, cómo colocar tornillos pediculares protegiendo médula y raíces, cómo manejar luxaciones cervicales sin trampas ocultas y cuándo está realmente indicada una cifoplastia.",
                "puentes": [
                    "Comencemos por la columna toracolumbar: cómo clasificar en tipos A, B y C, cómo sumar TLICS y por qué las primeras 24 horas marcan el pronóstico neurológico.",
                    "Entremos al detalle técnico que todo R3 debe dominar en quirófano: el punto de entrada pedicular, la palpación de las cinco paredes y la diferencia entre fijación corta y larga.",
                    "Subamos ahora a la columna cervical subaxial: cuándo es segura la tracción en paciente despierto y por qué una hernia discal oculta cambia el abordaje.",
                    "Revisemos las tres grandes lesiones de la columna cervical alta C1-C2: Jefferson, odontoides tipo II y fractura del ahorcado.",
                    "Pasemos a un escenario cada vez más frecuente en nuestros hospitales: las fracturas vertebrales osteoporóticas y las indicaciones precisas de cifoplastia con balón.",
                    "Cerramos repasando las complicaciones críticas que debes anticipar: fuga de cemento, columna rígida en espondilitis anquilosante y disreflexia autonómica.",
                ],
                "cierre": "Mantén siempre estas cuatro prioridades en trauma vertebral: protege la perfusión medular con PAM adecuada, busca la ruptura del PLC y del disco en RM, palpa las cinco paredes en cada tornillo pedicular y nunca olvides tratar la osteoporosis tras una cifoplastia. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "AOSpine Thoracolumbar Spine Injury Classification & Surgery Guidelines (Vaccaro et al., Spine 2013)", "u": "https://pubmed.ncbi.nlm.nih.gov/24026152/"},
                {"t": "Fehlings et al. — AOSpine Clinical Practice Guideline: Timing of Decompression in Acute SCI (Global Spine J 2017/2024)", "u": "https://pubmed.ncbi.nlm.nih.gov/38526921/"},
                {"t": "AO Surgery Reference — Spine Trauma (Cervical & Thoracolumbar)", "u": "https://surgeryreference.aofoundation.org/spine/trauma"},
                {"t": "AAOS Clinical Practice Guideline — Treatment of Osteoporotic Spinal Compression Fractures", "u": "https://www.aaos.org/quality/quality-programs/spine-conditions/osteoporotic-spinal-compression-fractures/"},
            ],
            "tarjetas": [
                card("¿Qué diferencia a los tipos A, B y C en la clasificación AOSpine toracolumbar?", "Tipo A: compresión del cuerpo con banda posterior íntegra; Tipo B: disrupción de banda de tensión; Tipo C: traslación o desplazamiento en cualquier plano."),
                card("¿Qué puntaje TLICS indica manejo conservador vs quirúrgico?", "<=3 puntos: manejo conservador; 4 puntos: zona gris; >=5 puntos: indicación quirúrgica."),
                card("¿Cuál es la ventana temporal recomendada para descomprimir una lesión medular aguda traumática?", "Temprana, idealmente dentro de las primeras 24 horas ('Time is Spine'), manteniendo PAM de 75–85 mmHg."),
                card("¿Qué estructuras corren peligro ante perforación medial, inferior o anterior de un tornillo pedicular?", "Medial: saco tecal/médula; Inferior: raíz nerviosa saliente; Anterior: grandes vasos (aorta/cava)."),
                card("¿Cuál es la conducta ante una luxación facetaria cervical con hernia discal extruida en RM antes de cirugía?", "Abordaje ANTERIOR primero (discectomía + reducción + ACDF) para evitar empujar el disco contra la médula durante la reducción posterior."),
                card("¿Qué estudio vascular debe solicitarse ante fractura cervical que atraviesa el foramen transverso o luxación facetaria?", "Angio-TC de vasos de cuello para descartar lesión traumática de la arteria vertebral (BCVI)."),
                card("¿Por qué está contraindicada la tracción axial en la fractura de Hangman tipo IIa?", "Porque su mecanismo es flexión-distracción con gran angulación; la tracción distrae el foco y puede causar lesión medular grave."),
                card("¿Qué hallazgo en radiografía transoral sugiere ruptura del ligamento transverso del atlas (regla de Spence)?", "Suma del desplazamiento lateral de las masas de C1 >6.9–8.1 mm (o ADI >3 mm en lateral), confirmable en RM."),
                card("¿Cuál es el riesgo principal de la fractura de odontoides tipo II y qué opción quirúrgica se prefiere en ancianos?", "Alto riesgo de pseudoartrosis; en ancianos osteoporóticos o trazos desfavorables se prefiere artrodesis posterior C1-C2 (Harms)."),
                card("¿Cuántos niveles deben fijarse en una fractura en barra de gis (B3) de un paciente con espondilitis anquilosante o DISH?", "Fijación larga de al menos 3 niveles por encima y 3 niveles por debajo debido al enorme brazo de palanca de la columna anquilosada."),
                card("¿Qué requisito radiológico es indispensable antes de indicar una cifoplastia en una fractura osteoporótica?", "Edema óseo agudo/subagudo concordante en RM secuencia STIR (más dolor incapacitante refractario sin compromiso neurológico)."),
                card("¿Qué ventaja tiene la cifoplastia con balón sobre la vertebroplastia convencional?", "Crea una cavidad de baja presión que permite inyectar cemento más viscoso con menor riesgo de fuga extravertebral y cierta restauración de altura."),
            ],
            "preguntas": [
                preg("Un paciente de 32 años sufre caída de 4 metros y llega con fuerza 3/5 en miembros inferiores (ASIA D). La TC muestra fractura por estallido L1 (A4) y la RM STIR demuestra ruptura completa del ligamento supraespinoso e interespinoso (PLC). ¿Cuál es su puntaje TLICS y conducta?", ["TLICS 8 puntos (estallido 2 + PLC roto 3 + lesión medular incompleta 3) -> cirugía temprana <24 h", "TLICS 3 puntos -> corsé TLSO y alta", "TLICS 4 puntos -> observación 2 semanas", "TLICS 2 puntos -> cifoplastia percutánea"], 0, "Estallido (2) + PLC roto (3) + déficit incompleto (3) = 8 puntos, indicación quirúrgica temprana (<24 h)."),
                preg("Al labrar el trayecto de un tornillo pedicular en L3, el palpador de bola detecta ausencia de resistencia en la pared INFERIOR del pedículo. ¿Qué estructura anatómica está en riesgo directo si insertas el tornillo ahí?", ["La raíz nerviosa saliente L3 en el foramen intervertebral", "La arteria vertebral", "El nervio laríngeo recurrente", "La raíz S2"], 0, "La raíz saliente de L3 abraza inmediatamente la pared inferior del pedículo de L3."),
                preg("Un hombre de 74 años con espondilitis anquilosante de larga evolución resbala en casa y acude por dolor dorsal agudo tras caída leve. ¿Qué precaución inmediata es vital durante su traslado y manejo?", ["Mantener su alineación cifótica basal con almohadillas (nunca forzar cuello plano en tabla rígida) y solicitar TC/RM de columna completa", "Colocarlo completamente plano con collarín rígido en extensión forzada", "Dar de alta con analgésicos si la radiografía simple parece normal", "Aplicar tracción cefálica de 10 kg en urgencias"], 0, "Forzar la extensión plana en una columna anquilosada fracturada provoca fractura desplazada en extensión y cuadriplejía iatrogénica."),
                preg("Un paciente de 28 años presenta luxación facetaria bilateral C5-C6 con cuadriparesia incompleta y la RM preoperatoria revela un fragmento discal extruido detrás de C5 que comprime la médula. ¿Cuál es la secuencia quirúrgica más segura?", ["Abordaje anterior primero (discectomía C5-C6 + reducción y ACDF), complementado con fijación posterior si persiste inestabilidad", "Reducción forzada por vía posterior sin tocar el disco", "Tracción con 20 kg bajo anestesia general sin neuromonitorización", "Inmovilización con collarín blando 6 semanas"], 0, "Extraer primero el disco extruido por vía anterior impide que la reducción empuje el fragmento hacia el cordón medular."),
                preg("¿En cuál fractura cervical alta está estrictamente CONTRAINDICADA la tracción cefálica axial?", ["Fractura de Hangman tipo IIa (Levine-Edwards)", "Fractura de Jefferson estable sin lesión del TAL", "Fractura de odontoides tipo III mínimamente desplazada", "Fractura aislada de apófisis espinosa de C7 (paleador)"], 0, "La fractura de Hangman tipo IIa es una lesión por flexión-distracción con disrupción del disco C2-C3; la tracción empeora la distracción."),
                preg("Una mujer de 78 años con osteoporosis sufre fractura por compresión estable de T12 (OF2) sin déficit neurológico. Tras 4 semanas de analgesia óptima sigue postrada con dolor EVA 9/10 al sentarse y la RM STIR muestra intenso edema en T12. ¿Cuál es la intervención adecuada?", ["Cifoplastia percutánea con balón en T12 más inicio de tratamiento farmacológico antiosteoporótico", "Corpectomía anterior toracoscópica y fijación T9-L3", "Laminectomía descompresiva T11-L1", "Reposo absoluto en cama 6 meses más"], 0, "El dolor incapacitante refractario con edema agudo confirmado en STIR sin déficit es la indicación precisa de cifoplastia con balón, siempre acompañada de manejo de la osteoporosis."),
                preg("Durante el manejo en UCI de un paciente operado hace 12 horas por lesión medular traumática incompleta C6, ¿cuál es la meta recomendada de presión arterial media (PAM) para prevenir isquemia medular secundaria?", ["75–85 mmHg durante los primeros 3 a 7 días", "50–55 mmHg para reducir sangrado quirúrgico", "No importa la PAM una vez descomprimida la médula", "Mantener PAM >130 mmHg con vasopresores máximos"], 0, "Las guías de lesión medular aguda recomiendan evitar la hipotensión y mantener PAM entre 75–85 mmHg en los primeros días."),
                preg("Un paciente con lesión medular completa T4 presenta súbitamente cefalea pulsátil intensa, sudoración facial profusa, TA 210/115 mmHg y bradicardia de 48 lpm. ¿Qué complicación está sufriendo y cuál es la primera medida?", ["Disreflexia autonómica; sentar al paciente, aflojar ropa y revisar/desobstruir la sonda vesical o descartar fecaloma de inmediato", "Choque neurogénico; pasar 3 L de cristaloides IV", "Embolia grasa cerebral; anticoagulación plena inmediata", "Síndrome de Horner; observación"], 0, "La disreflexia autonómica en lesiones >=T6 cursa con hipertensión paroxística severa y bradicardia; la causa #1 es distensión vesical por sonda obstruida."),
            ],
            "caso": {
                "titulo": "Fractura-luxación toracolumbar L1 con déficit incompleto",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un trabajador de 38 años cae de 5 metros y llega con fuerza 2/5 en ambos miembros inferiores y sensibilidad parcialmente conservada en S4-S5 (ASIA C). La TC muestra fractura por estallido completo de L1 (A4) con retropulsión del 55 % del canal y cifosis de 24°, y la RM STIR confirma disrupción del ligamento supraespinoso e interespinoso (AOSpine B2/A4, TLICS 8). Está hemodinámicamente estable. ¿Cuál es tu prioridad en las primeras 24 horas?",
                        "opciones": [
                            {"t": "Mantener PAM 75–85 mmHg y programar descompresión y estabilización pedicular toracolumbar temprana dentro de las primeras 24 horas", "ok": True, "ir": "n2", "fb": "Exacto: TLICS 8 con lesión medular incompleta tiene indicación de descompresión y fijación <24 h ('Time is Spine') con soporte de PAM."},
                            {"t": "Colocar un corsé de Jewett y observar evolución neurológica 72 horas", "ok": False, "ir": "n1", "fb": "Error crítico: la lesión B2/A4 con déficit neurológico incompleto es altamente inestable y el retraso empeora el pronóstico medular."},
                            {"t": "Realizar una cifoplastia percutánea de L1 mañana para levantar la altura vertebral", "ok": False, "ir": "n1", "fb": "Contraindicación absoluta: inyectar PMMA en un estallido traumático con muro posterior roto y compresión neural causa extrusión masiva de cemento al canal."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano estás labrando el pedículo izquierdo de T12 y al introducir el palpador de bola sientes que se hunde sin tope óseo en la pared MEDIAL a 15 mm de profundidad. ¿Qué debes hacer antes de avanzar?",
                        "opciones": [
                            {"t": "Detenerte, reorientar el trayecto ligeramente más lateral y superficial comprobando integridad de las 5 paredes con el palpador y confirmar con fluoroscopía AP/lateral (o omitir ese pedículo si es inseguro)", "ok": True, "ir": "fin", "fb": "Conducta segura de cirujano de columna: jamás se coloca un tornillo sobre una brecha medial donde corre el cono medular."},
                            {"t": "Insertar el tornillo de todas formas en el mismo trayecto porque el hueso cortical es muy fuerte", "ok": False, "ir": "n2", "fb": "Peligro extremo: un tornillo medial en T12 perfora el saco tecal y lesiona directamente el cono medular."},
                            {"t": "Profundizar 20 mm más hacia adelante hasta atravesar la cortical anterior", "ok": False, "ir": "n2", "fb": "Perforar la cortical anterior en T12 arriesga una lesión mortal de la aorta torácica descendente."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Reorientas el trayecto pedicular de T12 comprobando las cinco paredes intactas, completas la estabilización T11–L2 con descompresión directa del cono medular y restauración de la alineación sagital. A los 6 meses el paciente progresa a ASIA E y deambula sin apoyos.",
                    },
                },
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r3_block(3, lessons)
    print("OK: tyo-r3-b3.json guardado (5 temas + pósteres SVG + lote en tyo.json).")


if __name__ == "__main__":
    main()
