"""Generador de Cirugía General R4 Bloque 3: Trasplante de Órganos Abdominales (Fundamentos Quirúrgicos).
Produce apps/study/galeria/cx-r4-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r4-b3-svg-procuracion-organos",
        "Procuración multiorgánica y preservación",
        "Muerte encefálica · Mantenimiento UCI · Extracción · UW/HTK · Isquemia y máquina",
        [
            (
                "MUERTE ENCEFÁLICA",
                "Diagnóstico clínico y confirmatorio (LGS 343–344)",
                "Descartar hipotermia, fármacos y trastornos metabólicos. Sin reflejos de tallo, prueba de apnea y EEG o flujo cerebral nulo.",
            ),
            (
                "MANTENIMIENTO",
                "Estabilidad hemodinámica y control endocrino",
                "Tratar diabetes insípida con desmopresina o vasopresina, evitar hipotermia <35 °C y sostener perfusión orgánica con metas UCI.",
            ),
            (
                "EXTRACCIÓN",
                "Esternolaparotomía, canulación y enfriamiento",
                "Canular aorta y mesentérica inferior, enfriar con hielo tópico y proteger arteria hepática derecha aberrante de la mesentérica.",
            ),
            (
                "PRESERVACIÓN",
                "Soluciones UW, HTK y perfusión en máquina",
                "UW y HTK preservan en isquemia fría (hígado <=8–12 h, riñón <=18–24 h). HOPE/HMP y NMP evalúan y recuperan injertos ampliados.",
            ),
        ],
        nota="Palpar siempre el ligamento hepatoduodenal por arteria hepática derecha aberrante antes de seccionar.",
    )
    write_clinical_svg(
        "cx-r4-b3-svg-trasplante-renal",
        "Principios quirúrgicos del trasplante renal",
        "Banco · Acceso extraperitoneal · Anastomosis ilíacas · Lich-Gregoir · Complicaciones",
        [
            (
                "BANCO (BACK-TABLE)",
                "Reconstrucción arterial y triángulo dorado",
                "Preservar grasa hiliar y triángulo dorado ureteral. Reconstruir arterias polares con parche de Carrel, pantalón o término-lateral.",
            ),
            (
                "VASCULAR ILÍACO",
                "Acceso Gibson y anastomosis venosa-arterial",
                "Incisión extraperitoneal en fosa ilíaca. Vena renal término-lateral a ilíaca externa; arteria a ilíaca externa o interna.",
            ),
            (
                "REIMPLANTE URETERAL",
                "Lich-Gregoir antirreflujo con catéter doble J",
                "Túnel extravesical submucoso de 2–3 cm con sutura absorbible fina; el catéter doble J reduce fugas y estenosis tempranas.",
            ),
            (
                "COMPLICACIONES",
                "Trombosis, fuga urinaria, estenosis y linfocele",
                "Anuria súbita exige Doppler inmediato. Fuga o necrosis ureteral: derivación o reimplante. Linfocele compresivo: fenestrar.",
            ),
        ],
        nota="La preservación de la grasa hiliar inferior protege la irrigación distal del uréter trasplantado.",
    )
    write_clinical_svg(
        "cx-r4-b3-svg-trasplante-hepatico",
        "Principios quirúrgicos del trasplante hepático",
        "MELD 3.0 y Milán · 3 fases · Piggyback · Reperfusión · Reconstrucción · Trombosis",
        [
            (
                "SELECCIÓN",
                "MELD 3.0, Milán/UCSF y contraindicaciones",
                "MELD 3.0 suma sexo y albúmina. Milán: 1 tumor <=5 cm o hasta 3 <=3 cm sin invasión vascular. Descartar sepsis o cáncer activo.",
            ),
            (
                "TRES FASES",
                "Hepatectomía, fase anhepática y reperfusión",
                "Piggyback preserva la cava retrohepática y estabiliza el retorno venoso. Vigilar síndrome posreperfusión con hiperkalemia e hipotensión.",
            ),
            (
                "ANASTOMOSIS",
                "Porta, arteria hepática y vía biliar",
                "Porta término-terminal con factor de crecimiento; arteria sin tensión ni torsión; biliar término-terminal o Y de Roux en cepa biliar.",
            ),
            (
                "ALERTAS TEMPRANAS",
                "No función primaria y trombosis arterial",
                "No función primaria y trombosis arterial temprana exigen acción urgente: Doppler/angio-TC, rescate o enlistado para retrasplante.",
            ),
        ],
        nota="La trombosis temprana de arteria hepática amenaza el árbol biliar y suele requerir retrasplante urgente.",
    )
    write_clinical_svg(
        "cx-r4-b3-svg-urgencias-trasplantado",
        "Inmunosupresión y urgencias del trasplantado",
        "Inducción · CNI y mTOR · CYP3A4 · Abdomen enmascarado · Oportunistas · Equipo",
        [
            (
                "ESQUEMAS",
                "Inducción, calcineurina e inhibidores mTOR",
                "Basiliximab o timoglobulina; mantenimiento con tacrolimus, micofenolato y esteroides. mTOR elevan dehiscencia y trombosis inicial.",
            ),
            (
                "CYP3A4",
                "Interacciones farmacológicas peligrosas",
                "Macrólidos y azoles disparan niveles de tacrolimus (nefrotoxicidad). Rifampicina y anticonvulsivos los abaten (riesgo de rechazo).",
            ),
            (
                "ABDOMEN ATÍPICO",
                "Peritonismo atenuado y bajo umbral de TC",
                "Los esteroides enmascaran fiebre, rebote y leucocitosis. Descartar perforación, diverticulitis, CMV, hernia interna, PTLD y colecistitis.",
            ),
            (
                "REGLA CARDINAL",
                "Nunca suspender inmunosupresión a solas",
                "Coordinar siempre con el equipo de trasplante el ajuste o vía IV. Controlar sepsis oportunista con profilaxis y terapia temprana.",
            ),
        ],
        nota="En el paciente trasplantado, ausencia de fiebre o rebote no descarta perforación visceral grave.",
    )
    write_clinical_svg(
        "cx-r4-b3-svg-marco-legal-cenatra",
        "Marco legal y bioético en México (CENATRA)",
        "LGS Título 14 · CENATRA/SIRNT · Consentimiento · Asignación · Delitos · Datos",
        [
            (
                "RECTORÍA LEGAL",
                "Ley General de Salud, Reglamento y CENATRA",
                "El Título Decimocuarto de la LGS y su Reglamento norman donación y trasplantes. CENATRA y SIRNT aseguran rectoría y trazabilidad.",
            ),
            (
                "CONSENTIMIENTO",
                "Expreso, tácito y orden de prelación familiar",
                "En vida solo procede consentimiento expreso escrito. Tras la muerte, el tácito exige anuencia familiar según prelación legal.",
            ),
            (
                "EQUIDAD",
                "Asignación ABO, HLA, urgencia y MELD",
                "Distribución transparente por compatibilidad, gravedad y urgencia nacional bajo principios de justicia, utilidad y no maleficencia.",
            ),
            (
                "PENAL Y PRIVACIDAD",
                "Tráfico de órganos y protección de datos",
                "Artículos 461–462 LGS sancionan con 4–17 años el traslado ilícito, comercio y turismo ilegal. LFPDPPP resguarda datos sensibles.",
            ),
        ],
        nota="Separar estrictamente la certificación de muerte encefálica de los equipos de procuración y trasplante.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b3-procuracion-preservacion-organos",
            "numero": 1,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Procuración multiorgánica y preservación de órganos",
            "subtitulo": "Diagnóstico legal y clínico de muerte encefálica, mantenimiento del donante, extracción multiorgánica, variantes arteriales, soluciones UW/HTK y perfusión en máquina",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Muerte encefálica (LGS 343–344), mantenimiento UCI del donante, extracción hepato-pancreato-renal, arteria hepática derecha aberrante, UW/HTK y perfusión HOPE/NMP",
            "preguntaInicial": "Un hombre de 29 años con traumatismo craneoencefálico severo cumple criterios clínicos de muerte encefálica, pero cursa con sodio de 164 mEq/L, diuresis de 650 mL/h y temperatura de 34.1 °C: ¿puedes firmar el certificado antes de corregirlo, qué manejo hemodinámico requiere y qué variante arterial debes proteger en la extracción hepática?",
            "resumen": {
                "intro": "La procuración multiorgánica es el punto de partida técnico, clínico y ético de todo programa de trasplante abdominal. Un error al diagnosticar la muerte encefálica invalida el acto jurídico; un mantenimiento fisiológico deficiente arruina injertos viables antes de entrar a quirófano; y una disección apresurada puede seccionar variantes arteriales decisivas o prolongar la isquemia caliente. El residente de Cirugía General R4 debe integrar la normativa mexicana vigente, el soporte crítico del donante cadavérico, la extracción sistemática y los principios de preservación estática y dinámica.",
                "secciones": [
                    {
                        "titulo": "Diagnóstico clínico y legal de muerte encefálica",
                        "rotulos": [
                            "Prerrequisitos clínicos obligatorios",
                            "Reflejos del tallo cerebral",
                            "Prueba de apnea segura",
                            "Estudios confirmatorios LGS",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b3-svg-procuracion-organos",
                            "Flujo integrado de muerte encefálica, mantenimiento del donante, extracción multiorgánica, soluciones UW/HTK y perfusión en máquina.",
                        ),
                        "puntos": [
                            "Antes de evaluar muerte encefálica debe existir una lesión estructural encefálica catastrófica e irreversible demostrada por imagen, y descartarse factores confundidores reversibles: hipotermia central (<36 °C según consenso internacional de 2023), choque o hipotensión grave, intoxicación por sedantes, opioides, barbitúricos o bloqueadores neuromusculares, y trastornos metabólicos o electrolíticos extremos.",
                            "En México, el artículo 343 de la Ley General de Salud exige comprobar ausencia completa y permanente de conciencia (coma profundo sin respuesta motora de origen cerebral), ausencia permanente de respiración espontánea y abolición de todos los reflejos del tallo cerebral: fotomotor bilateral, corneal, oculocefálico, oculovestibular con agua fría, tusígeno y nauseoso.",
                            "La prueba de apnea confirma la ausencia de impulso respiratorio central solo cuando el paciente está normotérmico, normotenso y preoxigenado con oxígeno al 100 %. Se desconecta del ventilador manteniendo insuflación traqueal con oxígeno y se vigila ausencia de movimientos respiratorios; una presión arterial de dióxido de carbono ≥60 mmHg o incremento ≥20 mmHg sobre la basal confirma el resultado positivo.",
                            "El artículo 344 de la Ley General de Salud obliga a corroborar la muerte encefálica mediante un electroencefalograma con ausencia total de actividad eléctrica cerebral interpretado por especialista, o un estudio documental de ausencia permanente de flujo arterial encefálico como angiografía cerebral de cuatro vasos, angiotomografía validada, gammagrafía isotópica o Doppler transcraneal en manos certificadas. El equipo médico que realiza y firma esta determinación debe ser completamente independiente de los equipos de procuración y trasplante para evitar cualquier conflicto de interés.",
                        ],
                    },
                    {
                        "titulo": "Mantenimiento hemodinámico y endocrino del donante cadavérico",
                        "rotulos": [
                            "Tormenta simpática y vasoplejía",
                            "Diabetes insípida e hipernatremia",
                            "Hipotermia y anemia",
                            "Metas ventilatorias y hormonales",
                        ],
                        "puntos": [
                            "La herniación encefálica desencadena inicialmente una descarga catecolamínica masiva con hipertensión y taquicardia que puede provocar edema pulmonar neurogénico e isquemia miocárdica. Minutos u horas después se instala vasoplejía por pérdida del tono simpático, exigiendo reposición cuidadosa de volumen con cristaloides balanceados y soporte vasopresor con norepinefrina o vasopresina para sostener presión arterial media ≥65 mmHg.",
                            "La necrosis del eje hipotálamo-hipofisario causa diabetes insípida central hasta en 80 % de los donantes, manifestada por poliuria (>4 mL/kg/h), densidad urinaria <1.005 e hipernatremia progresiva. El sodio sérico >155–160 mEq/L empeora la función primaria del injerto hepático; se corrige con agua libre enteral o dextrosa al 5 % y desmopresina o infusión de vasopresina.",
                            "La pérdida de termorregulación hipotalámica produce hipotermia (<35 °C), arritmias, coagulopatía por disfunción plaquetaria y desplazamiento izquierdo de la curva de hemoglobina. El calentamiento activo con mantas térmicas y fluidos tibios preserva la perfusión tisular. Además, se sugiere mantener hemoglobina ≥7 g/dL (o mayor ante inestabilidad), uresis de 0.5–1.5 mL/kg/h y lactato descendente.",
                            "La ventilación protectora (volumen corriente 6–8 mL/kg de peso predicho, presión positiva al final de la espiración de 8–10 cmH2O y maniobras de reclutamiento) protege tanto pulmones como la oxigenación visceral. La terapia hormonal combinada con metilprednisolona, vasopresina y reemplazo selectivo de levotiroxina se reserva principalmente para donantes inestables o con fracción de eyección ventricular disminuida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el mantenimiento de un donante cadavérico de 70 kg registras diuresis de 520 mL/h, densidad urinaria de 1.003, sodio de 158 mEq/L y presión arterial media de 56 mmHg pese a cristaloides. ¿Cuál es la combinación terapéutica inicial más eficaz?",
                            "respuesta": "Iniciar infusión de vasopresina (corrige vasoplejía y reduce poliuria al actuar en receptores V1 y V2), ajustar norepinefrina para presión arterial media ≥65 mmHg y reponer déficit de agua libre con solución glucosada al 5 % vigilando sodio seriado.",
                        },
                    },
                    {
                        "titulo": "Técnica de extracción multiorgánica estándar y rápida",
                        "rotulos": [
                            "Incisión y exposición retroperitoneal",
                            "Control y canulación aórtica",
                            "Enfriamiento y descompresión venosa",
                            "Extracción secuencial y superrápida",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Disciplina de campo estéril, control instrumental y coordinación simultánea de equipos en la extracción multiorgánica por esternolaparotomía.",
                        ),
                        "puntos": [
                            "La vía de elección es la esternolaparotomía media desde la horquilla esternal hasta la sínfisis del pubis, logrando exposición simultánea torácica y abdominal. Se inspeccionan sistemáticamente hígado, páncreas, riñones y asas intestinales para descartar neoplasias ocultas, cirrosis, esteatosis macrovesicular severa, traumatismo vascular o malformaciones anatómicas que modifiquen la asignación y la viabilidad funcional de los injertos antes del pinzamiento cruzado.",
                            "La maniobra de Cattell-Braasch (rotación medial del colon derecho y raíz del mesenterio) expone de inmediato la aorta abdominal infrarrenal y la vena cava inferior. Se colocan lazos vasculares en aorta infrarrenal y supracelíaca (debajo del diafragma tras seccionar el ligamento triangular izquierdo), y se identifica la vena mesentérica inferior para infusión portal adicional.",
                            "Tras administrar heparina no fraccionada sistémica (habitualmente 300 U/kg), se canula la aorta infrarrenal y, según preferencia, la vena mesentérica inferior. En el instante del pinzamiento aórtico supracelíaco se inicia la infusión fría presurizada, se descomprime el sistema venoso en la aurícula derecha o cava supradiafragmática (o infrarrenal si se extrae tórax) y se aplica hielo picado estéril tópico.",
                            "Una vez completos el lavado exangüe y el enfriamiento visceral, la extracción sigue un orden anatómico riguroso: corazón y pulmones primero, luego hígado (en bloque con páncreas o separado in situ según experiencia), páncreas y finalmente ambos riñones con parche aórtico común. En donante inestable o parada circulatoria se emplea la técnica superrápida con canulación directa inmediata y disección en frío.",
                        ],
                    },
                    {
                        "titulo": "Variantes arteriales críticas y protección anatómica en banco inicial",
                        "rotulos": [
                            "Arteria hepática derecha aberrante",
                            "Arteria hepática izquierda accesoria",
                            "Arterias renales polares y uréter",
                            "Páncreas y vasos mesentéricos",
                        ],
                        "puntos": [
                            "Hasta 15 a 20 % de los donantes presentan una arteria hepática derecha reemplazada o accesoria originada en la arteria mesentérica superior, que asciende por detrás de la cabeza pancreática y del borde posterolateral derecho del ligamento hepatoduodenal. Omitir su palpación antes de seccionar el tronco mesentérico condena al hígado a isquemia biliar o obliga a reconstrucciones complejas.",
                            "En el epiplón menor debe buscarse sistemáticamente una arteria hepática izquierda reemplazada o accesoria proveniente de la arteria gástrica izquierda (10–15 %). Se preserva manteniendo intacta la gástrica izquierda hasta su origen en el tronco celíaco. El tronco celíaco suele extraerse con parche aórtico completo (parche de Carrel) para facilitar el implante.",
                            "Cuando se procuran hígado y páncreas de un mismo donante, el reparto arterial exige acuerdo previo entre equipos: la arteria mesentérica superior distal al origen de una hepática derecha aberrante y la esplénica distal se destinan al páncreas (que requiere reconstrucción con injerto en Y ilíaco en banco), mientras el tronco celíaco y la hepática común permanecen con el hígado.",
                            "En los riñones se extraen en bloque o separados con parche aórtico de Carrel y porción larga de vena cava inferior para extender la vena renal derecha, que suele ser corta. Nunca debe esqueletizarse el hilio renal inferior ni el uréter proximal: se conserva el tejido adiposo periureteral lateral y se secciona el uréter lo más distal posible sobre el cruce ilíaco o vejiga.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la disección del ligamento hepatoduodenal en una procuración hepática multiorgánica palpas un pulso arterial firme en el aspecto posterolateral derecho detrás de la vía biliar principal. ¿Qué variante sospechas y cómo modificas la extracción?",
                            "respuesta": "Una arteria hepática derecha aberrante o accesoria procedente de la arteria mesentérica superior. Se debe preservar el origen de la mesentérica superior en continuidad con un parche aórtico común o dejar un segmento adecuado de mesentérica superior para reconstrucción en banco con la arteria esplénica o gastroduodenal.",
                        },
                    },
                    {
                        "titulo": "Soluciones de preservación: composición, ventajas y selección",
                        "rotulos": [
                            "UW (Belzer) intracelular",
                            "HTK (Custodiol) baja en potasio",
                            "Celsior e IGL-1 alternativas",
                            "Volúmenes y lavado previo",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-dialisis-trasplante",
                            "Contexto integral de trasplante abdominal y renal: selección del injerto, preservación orgánica adecuada y transición hacia el receptor.",
                        ),
                        "puntos": [
                            "La solución de la Universidad de Wisconsin (UW o Belzer) es el referente histórico para hígado, páncreas y riñón. Tiene perfil intracelular (potasio alto ~125 mEq/L y sodio bajo), tampón fosfato, lactobionato y rafinosa como impermeabilizantes para evitar edema celular, hidroxietilalmidón como coloide oncótico, glutatión y alopurinol antioxidantes. Su mayor viscosidad exige lavado eficaz del injerto antes de reperfundir.",
                            "La solución HTK (histidina, triptófano y cetoglutarato, comercialmente Custodiol) es de tipo extracelular con potasio bajo (~10 mEq/L) y viscosidad reducida similar al agua, lo que favorece un enfriamiento microvascular rápido en hígado, riñón y corazón. Por su menor capacidad oncótica requiere volúmenes mayores de perfusión (8 a 12 litros en extracción abdominal completa frente a 4 a 6 litros de UW).",
                            "Celsior (extracelular, potasio moderado-bajo, lactobionato y manitol, sin coloide) se emplea sobre todo en órganos torácicos y con buenos resultados en hígado y riñón; IGL-1 sustituye hidroxietilalmidón por polietilenglicol y presenta perfil extracelular bajo en potasio, disminuyendo el riesgo de hiperkalemia al reperfundir y ofreciendo buena protección endotelial microcirculatoria.",
                            "Independientemente de la solución utilizada, la elección debe ser homogénea con los centros receptores cuando se comparten órganos. En especial con UW, antes de abrir la circulación del receptor hepático se debe enjuagar meticulosamente el injerto con solución fría de lactato de Ringer o albúmina para depurar potasio elevado y desechos metabólicos, previniendo arritmias graves durante la reperfusión.",
                        ],
                    },
                    {
                        "titulo": "Tiempos de isquemia fría y caliente y perfusión en máquina",
                        "rotulos": [
                            "Isquemia caliente del donante",
                            "Límites de isquemia fría",
                            "Perfusión hipotérmica (HMP/HOPE)",
                            "Perfusión normotérmica (NMP)",
                        ],
                        "puntos": [
                            "La isquemia caliente comprende el intervalo desde el cese de la circulación efectiva hasta el enfriamiento (en donación tras muerte circulatoria) y el tiempo de sutura vascular antes de la reperfusión en el receptor (isquemia caliente secundaria). La isquemia caliente prolongada agota el trifosfato de adenosina, acelera la lesión endotelial y multiplica el riesgo de colangiopatía isquémica y retardo funcional del injerto.",
                            "La isquemia fría transcurre desde el enfriamiento arterial in situ hasta el retiro de la nevera para iniciar el implante. Los límites operativos ideales son ≤8 horas en hígado (aceptable hasta 10–12 horas en donantes jóvenes sin esteatosis), ≤12–16 horas en páncreas y ≤18–24 horas en riñón (pudiendo extenderse hasta 30–36 horas con perfusión mecánica en criterios seleccionados).",
                            "La perfusión hipotérmica mecánica en riñón (HMP) e hipotérmica oxigenada en hígado (HOPE, 4–10 °C) mantiene flujo pulsátil o continuo con solución fría oxigenada. Reduce significativamente la incidencia de retardo funcional del injerto renal, disminuye complicaciones biliares no anastomóticas en hígados de donantes con criterios extendidos y atenúa el daño por isquemia-reperfusión al reponer energía mitocondrial.",
                            "La perfusión normotérmica en máquina (NMP, 37 °C con sangre oxigenada y nutrientes) reproduce la fisiología activa ex vivo antes de trasplantar. Permite evaluar viabilidad funcional en tiempo real en hígados marginales o de donación tras muerte circulatoria midiendo aclaramiento de lactato, producción y pH de bilis, consumo de oxígeno y flujo vascular, además de ampliar con seguridad las ventanas logísticas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Se ofrece un hígado con esteatosis macrovesicular de 30 % y tiempo estimado de traslado de 10 horas. ¿Qué estrategia de preservación dinámica mejora su seguridad frente al almacenamiento frío simple?",
                            "respuesta": "La perfusión en máquina hipotérmica oxigenada (HOPE) para recargar reservas energéticas mitocondriales y disminuir colangiopatía isquémica, o la perfusión normotérmica (NMP) para confirmar viabilidad metabólica mediante depuración de lactato y producción alcalina de bilis antes de trasplantar.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa de soluciones de preservación e isquemia fría",
                    "columnas": ["Solución / modalidad", "Perfil iónico y viscosidad", "Volumen habitual abdominal", "Tiempos orientativos"],
                    "filas": [
                        ["UW (Belzer)", "Intracelular (K+ alto), alta viscosidad", "4–6 L (enjuagar previo a reperfusión)", "Hígado <=8–12 h; páncreas <=12–16 h"],
                        ["HTK (Custodiol)", "Extracelular (K+ bajo), baja viscosidad", "8–12 L para enfriamiento homogéneo", "Similar a UW; menor carga de K+"],
                        ["Celsior / IGL-1", "Extracelular (K+ bajo/moderado), sin HES", "4–6 L según órgano y protocolo", "Buena protección endotelial y renal"],
                        ["HOPE / NMP en máquina", "Perfusión continua fría o a 37 °C", "Circuito cerrado dedicado", "Rescata injertos extendidos y evalúa viabilidad"],
                    ],
                },
                "banderas_rojas": [
                    "Certificar muerte encefálica con hipotermia (<36 °C), sedación residual o choque refractario sin haber corregido antes los factores reversibles.",
                    "Permitir hipernatremia >155–160 mEq/L o hipotensión sostenida durante el mantenimiento del donante, arruinando el hígado antes de la extracción.",
                    "Seccionar el ligamento hepatoduodenal o la arteria mesentérica superior sin palpar el borde posterolateral derecho en busca de una arteria hepática derecha aberrante.",
                    "Esqueletizar la grasa del hilio inferior renal y del uréter proximal durante la procuración, provocando necrosis ureteral distal en el receptor.",
                    "Reperfundir un hígado preservado en solución UW sin lavado previo, precipitando hiperkalemia súbita, arritmias malignas o paro cardíaco en el receptor.",
                ],
                "perlas": [
                    "En México, los artículos 343 y 344 de la Ley General de Salud exigen signos clínicos completos de muerte encefálica más corroboración documental con electroencefalograma o estudio de flujo cerebral.",
                    "La diabetes insípida central afecta a la mayoría de los donantes cadavéricos y se trata precozmente con vasopresina o desmopresina más agua libre para proteger el injerto hepático.",
                    "Entre 15 y 20 % de los donantes presentan una arteria hepática derecha aberrante o accesoria procedente de la mesentérica superior: siempre debe buscarse antes de dividir vasos.",
                    "HTK tiene bajo potasio y baja viscosidad, pero requiere aproximadamente el doble de volumen que la solución UW para enfriar uniformemente hígado y páncreas.",
                    "La isquemia fría ideal no debe superar 8 horas en hígado ni 12 a 16 horas en páncreas; el riñón tolera tiempos mayores, mejor aún con bomba hipotérmica.",
                    "La perfusión normotérmica (NMP) permite valorar objetivamente la viabilidad de un hígado marginal midiendo depuración de lactato, producción biliar y pH antes de implantar.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al Bloque 3 de Cirugía General R4: trasplante de órganos abdominales. Empezamos desde el origen indispensable de toda la cadena: el diagnóstico legal de muerte encefálica, el mantenimiento fisiológico del donante cadavérico, la técnica de extracción multiorgánica y la preservación moderna de los injertos.",
                "puentes": [
                    "Revisemos primero qué prerrequisitos y estudios confirmatorios exige la ley mexicana para declarar muerte encefálica con certeza absoluta.",
                    "Veamos ahora cómo sostener hemodinámica y hormonalmente al donante en terapia intensiva para entregar órganos de excelente calidad.",
                    "Pasemos al quirófano de procuración: esternolaparotomía, canulación aórtica, enfriamiento tópico y secuencia exacta de extracción.",
                    "Detengámonos en la trampa anatómica más clásica: proteger la arteria hepática derecha aberrante, el páncreas compartido y el uréter renal.",
                    "Comparemos las soluciones UW, HTK, Celsior e IGL-1 para elegir el volumen adecuado y evitar hiperkalemia al reperfundir.",
                    "Cerremos con los tiempos seguros de isquemia fría y caliente y cómo la perfusión mecánica HOPE y NMP está transformando los injertos marginales.",
                ],
                "cierre": "La procuración no es una cirugía menor: cada minuto de normotensión sostenida, cada arteria aberrante preservada y cada hora ganada de isquemia fría multiplican la supervivencia real del receptor.",
            },
            "tarjetas": [
                card("¿Qué prerrequisitos deben excluirse antes de declarar muerte encefálica conforme al consenso clínico y al artículo 343 de la Ley General de Salud?", "Hipotermia central (<36 °C), choque grave, intoxicación por narcóticos, sedantes, barbitúricos o bloqueadores neuromusculares, y alteraciones metabólicas o electrolíticas reversibles."),
                card("¿Qué valor de PaCO2 confirma una prueba de apnea positiva durante la evaluación de muerte encefálica?", "Una PaCO2 >=60 mmHg o un incremento >=20 mmHg respecto al valor basal, en ausencia total de movimientos respiratorios durante la desconexión con oxigenación apneica."),
                card("¿Qué estudios confirmatorios admite el artículo 344 de la Ley General de Salud para corroborar la muerte encefálica?", "Electroencefalograma con ausencia total de actividad eléctrica cerebral interpretado por especialista, o estudio documental de ausencia de flujo arterial encefálico (angiografía, angiotomografía validada, gammagrafía o Doppler transcraneal)."),
                card("¿Por qué es crítico corregir la diabetes insípida central con hipernatremia >155 mEq/L en el donante cadavérico?", "Porque la hipernatremia severa del donante se asocia a disfunción primaria y falla temprana del injerto hepático; se trata con vasopresina o desmopresina y reposición de agua libre."),
                card("¿En qué consiste la maniobra de Cattell-Braasch al iniciar la procuración multiorgánica abdominal?", "En rotar medialmente el colon derecho y la raíz mesentérica para exponer ampliamente la aorta abdominal infrarrenal, la vena cava inferior y ambos ejes vasculares renales."),
                card("¿Qué orden anatómico sigue habitualmente la extracción multiorgánica después del pinzamiento cruzado y enfriamiento?", "Primero corazón y pulmones, después hígado (separado o en bloque), luego páncreas y finalmente ambos riñones con parche aórtico y uréteres largos."),
                card("¿Dónde debe palparse y protegerse una arteria hepática derecha reemplazada o accesoria durante la procuración?", "En el borde posterolateral derecho del ligamento hepatoduodenal, ascendiendo por detrás de la cabeza pancreática desde la arteria mesentérica superior (presente en 15–20 % de los donantes)."),
                card("¿De qué vaso suele originarse la arteria hepática izquierda accesoria o reemplazada que debe preservarse en el epiplón menor?", "De la arteria gástrica izquierda (10–15 % de los casos), protegiendo el trayecto desde el tronco celíaco a través del ligamento gastrohepático."),
                card("¿En qué se diferencian principalmente las soluciones UW (Belzer) y HTK (Custodiol) respecto al potasio, viscosidad y volumen?", "UW es intracelular (K+ alto, alta viscosidad con hidroxietilalmidón, 4–6 L y lavado previo); HTK es extracelular (K+ bajo, baja viscosidad, requiere 8–12 L para perfusión uniforme)."),
                card("¿Qué función cumplen el lactobionato y la rafinosa dentro de la solución de preservación UW?", "Actúan como agentes impermeabilizantes osmóticos que impiden el edema celular e intersticial durante la hipotermia prolongada."),
                card("¿Cuáles son los tiempos orientativos ideales de isquemia fría para hígado, páncreas y riñón almacenados en frío estático?", "Hígado idealmente <=8 horas (aceptable hasta 10–12 h), páncreas <=12–16 horas y riñón <=18–24 horas (ampliable hasta ~30–36 h con máquina hipotérmica)."),
                card("¿Qué parámetros evalúan la viabilidad funcional hepática durante la perfusión normotérmica en máquina (NMP)?", "Aclaramiento sostenido de lactato, producción y pH alcalino de bilis, consumo de oxígeno y estabilidad de los flujos arterial y portal a 37 °C."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un paciente de 31 años con hemorragia intracerebral masiva no presenta reflejos de tallo cerebral ni respuesta motora, pero su temperatura es de 33.4 °C y recibió midazolam en infusión hace dos horas. ¿Cuál es la conducta correcta?",
                    [
                        ("Posponer la determinación formal hasta lograr normotermia >=36 °C y depuración del sedante, y solo entonces explorar reflejos, prueba de apnea y estudio confirmatorio", True, "Correcto: los prerrequisitos clínicos y el artículo 343 exigen excluir hipotermia y sedación residual antes de diagnosticar muerte encefálica."),
                        ("Realizar de inmediato la prueba de apnea y omitir la temperatura porque la tomografía ya es concluyente", False, "La hipotermia deprime reflejos y centro respiratorio, invalidando la prueba clínica y la apnea."),
                        ("Certificar muerte encefálica de inmediato solo con un electroencefalograma plano", False, "Ningún estudio auxiliar sustituye la exclusión de hipotermia ni la depuración farmacológica."),
                        ("Administrar un bloqueador neuromuscular para asegurar que no haya movimientos reflejos medulares", False, "El bloqueo neuromuscular invalida completamente la exploración neurológica y de apnea."),
                    ],
                ),
                preg(
                    2,
                    "Durante el mantenimiento en UCI de un donante cadavérico de 65 kg se registra poliuria de 450 mL/h, orina hiposmolar (densidad 1.002), sodio de 161 mEq/L e hipotensión con PAM de 58 mmHg. ¿Qué fisiopatología explica este cuadro y cuál es la medida prioritaria?",
                    [
                        ("Falla renal aguda posrenal; colocar nefrostomía bilateral urgente", False, "La poliuria masiva hiposmolar con hipernatremia corresponde a diabetes insípida central, no a obstrucción urinaria."),
                        ("Diabetes insípida central más vasoplejía por muerte encefálica; iniciar vasopresina/desmopresina, sostener PAM >=65 mmHg y reponer agua libre", True, "Exacto: la pérdida del eje hipotálamo-hipofisario y del tono simpático requiere hormona antidiurética/vasopresina y agua libre para proteger los injertos."),
                        ("Síndrome de secreción inapropiada de hormona antidiurética; restringir líquidos estrictamente", False, "El SIADH cursa con hiponatremia y orina concentrada, exactamente lo opuesto."),
                        ("Sobrecarga de volumen; iniciar furosemida en infusión continua para elevar el sodio", False, "Los diuréticos de asa empeorarían la hipovolemia y la hipernatremia letal para el hígado."),
                    ],
                ),
                preg(
                    3,
                    "En una procuración hepato-pancreática de un mismo donante, el cirujano palpa un vaso pulsátil detrás de la cabeza pancreática en el borde lateral derecho del ligamento hepatoduodenal. ¿Qué arteria es y qué precaución exige?",
                    [
                        ("Arteria gastroduodenal; se liga siempre en el borde pancreático sin consecuencias", False, "La gastroduodenal se sitúa anterior/medial en relación con el cuello pancreático y no detrás del borde lateral derecho."),
                        ("Vena porta accesoria; se puede ligar si el flujo arterial es adecuado", False, "No es una vena sino un vaso arterial pulsátil que irriga el lóbulo hepático derecho."),
                        ("Arteria hepática derecha reemplazada o accesoria de la mesentérica superior; debe preservarse su origen para reconstrucción hepática", True, "Correcto: presente en 15–20 % de los casos, seccionarla compromete el drenaje biliar y la perfusión del hígado derecho."),
                        ("Arteria esplénica aberrante; se transfiere exclusivamente al riñón izquierdo", False, "La esplénica no recorre el borde posterolateral derecho del ligamento hepatoduodenal."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál es la ventaja y exigencia operativa clave de la solución HTK (Custodiol) comparada con la solución UW (Belzer) en la extracción abdominal?",
                    [
                        ("Posee mayor viscosidad y potasio de 125 mEq/L, por lo que basta con 2 litros", False, "Eso describe de forma distorsionada a UW, no a HTK."),
                        ("Elimina por completo la necesidad de enfriamiento tópico con hielo picado", False, "Todas las soluciones frías se acompañan de enfriamiento tópico para abatir rápido el metabolismo celular."),
                        ("Solo puede utilizarse en preservación normotérmica a 37 °C", False, "HTK es una solución para preservación hipotérmica, no normotérmica sanguínea."),
                        ("Tiene baja viscosidad y bajo contenido de potasio, pero requiere mayor volumen de perfusión (8–12 L) para enfriar homogéneamente", True, "Exacto: su fluidez favorece la microcirculación y atenúa la hiperkalemia posreperfusión, pero exige mayor volumen por carecer de coloide oncótico."),
                    ],
                ),
                preg(
                    5,
                    "¿Qué riesgo específico conlleva reperfundir un hígado preservado en solución UW sin realizar enjuague previo del injerto con solución fría libre de potasio?",
                    [
                        ("Hiperkalemia súbita con arritmias ventriculares o paro cardíaco al abrir el retorno venoso cava", True, "Correcto: UW contiene ~125 mEq/L de potasio y su paso agudo a la aurícula derecha precipita síndrome posreperfusión severo y asistolia."),
                        ("Hipokalemia severa con torsión de puntas inmediata", False, "UW es rica en potasio, por lo que eleva bruscamente el potasio sérico."),
                        ("Coagulopatía trombótica arterial por exceso de sodio", False, "UW tiene sodio bajo y no causa trombosis por sodio; el riesgo agudo es la carga de potasio y metabolitos."),
                        ("Alcalosis respiratoria persistente por exceso de lactobionato", False, "La reperfusión libera ácidos orgánicos y lactato generando acidosis metabólica, no alcalosis respiratoria."),
                    ],
                ),
                preg(
                    6,
                    "Durante la extracción renal de un donante cadavérico, ¿qué detalle anatómico protege directamente la vascularización del uréter distal en el receptor?",
                    [
                        ("Esqueletizar por completo la grasa del uréter proximal hasta dejar visible la adventicia", False, "Despojar la grasa periureteral destruye la microirrigación arterial procedente de la arteria renal."),
                        ("Cortar el uréter muy corto justo al salir de la pelvis renal para facilitar el reimplante", False, "Un uréter demasiado corto obliga a anastomosis a tensión o pieloureterostomía innecesaria."),
                        ("Preservar el tejido adiposo del hilio inferior renal y la envoltura grasa lateral periureteral cortando el uréter distalmente", True, "Correcto: el uréter trasplantado depende exclusivamente de ramas procedentes de los vasos renales alojadas en esa grasa protectora."),
                        ("Ligar rutinariamente toda arteria polar inferior porque siempre irriga tejido no funcional", False, "Las arterias polares inferiores suelen irrigar el uréter proximal; ligarlas causa necrosis ureteral."),
                    ],
                ),
                preg(
                    7,
                    "¿Qué diferencia fundamental aporta la perfusión normotérmica en máquina (NMP) frente a la perfusión hipotérmica oxigenada (HOPE) en trasplante hepático?",
                    [
                        ("HOPE requiere sangre entera heparinizada a 37 °C y NMP opera a 4 °C", False, "Los conceptos están invertidos: HOPE es hipotérmica (4–10 °C) y NMP es normotérmica (37 °C)."),
                        ("NMP permite evaluar viabilidad funcional en tiempo real (aclaramiento de lactato y producción de bilis) al mantener metabolismo fisiológico activo", True, "Exacto: mientras HOPE protege y repara energía mitocondrial en frío, NMP reactiva el metabolismo hepático para probar objetivamente el órgano antes del implante."),
                        ("NMP elimina cualquier límite temporal y conserva hígados indefinidamente por semanas", False, "Amplía ventanas logísticas por horas o algo más de un día, pero no permite conservación indefinida."),
                        ("HOPE solo sirve para riñón y carece de indicación en hígado", False, "HOPE tiene evidencia sólida en hígado para reducir colangiopatía isquémica y disfunción temprana."),
                    ],
                ),
                preg(
                    8,
                    "Según la práctica habitual de extracción multiorgánica con donante estable, ¿en qué orden se retiran los órganos una vez pinzada la aorta y completado el enfriamiento?",
                    [
                        ("Riñones, páncreas, hígado y al final corazón y pulmones", False, "Retirar riñones primero obstaculiza la exposición torácica y prolonga inaceptablemente la isquemia torácica."),
                        ("Páncreas primero siempre antes de enfriar, seguido de riñones e hígado", False, "Primero se enfría y descomprime tras el pinzamiento aórtico; además corazón y pulmones salen primero."),
                        ("Solo depende del orden en que lleguen las ambulancias al quirófano", False, "La secuencia sigue criterios anatómicos y de tolerancia a la isquemia fría."),
                        ("Corazón y pulmones primero, seguidos de hígado, páncreas y finalmente ambos riñones", True, "Correcto: los órganos torácicos toleran menos isquemia fría y se extraen primero, seguidos de los abdominales en orden anatómico."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Procuración multiorgánica con donante hipernatrémico y arteria aberrante",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Eres el residente R4 en guardia en un hospital procurador. Un donante de 34 años con lesión encefálica traumática irreversible tiene ausencia de reflejos de tallo, pero temperatura de 34.0 °C, PAM de 57 mmHg, diuresis de 500 mL/h y sodio de 159 mEq/L. La coordinación pide pasar de inmediato a firmar muerte encefálica y abrir quirófano. ¿Qué decides?",
                        "opciones": [
                            {"t": "Estabilizar primero: calentar a >=36 °C, iniciar vasopresina/norepinefrina para PAM >=65 mmHg, reponer agua libre para bajar sodio y luego completar el diagnóstico legal con apnea y estudio confirmatorio (LGS 343–344)", "ok": True, "ir": "n2", "fb": "Criterio impecable: proteges la validez legal del diagnóstico y salvas la viabilidad hepática y renal antes de entrar a quirófano."},
                            {"t": "Pasar de inmediato a quirófano porque la tomografía craneal ya muestra herniación", "ok": False, "ir": "n1", "fb": "Inaceptable: omitir los prerrequisitos clínicos invalida el certificado y la hipernatremia con hipotensión deteriora los injertos."},
                            {"t": "Administrar furosemida para concentrar la orina y realizar la apnea con 34 °C", "ok": False, "ir": "n1", "fb": "Agrava hipovolemia e hipernatremia y no corrige la hipotermia exigida antes de la prueba de apnea."},
                        ],
                    },
                    "n2": {
                        "texto": "Ya en quirófano, con esternolaparotomía y maniobra de Cattell-Braasch hechas, detectas una arteria hepática derecha reemplazada que nace de la mesentérica superior justo antes de acordar el corte con el equipo pancreático. ¿Cómo procedes?",
                        "opciones": [
                            {"t": "Ligar la arteria aberrante para agilizar la extracción del páncreas", "ok": False, "ir": "n2", "fb": "Error crítico: deja isquémico el lóbulo derecho y dispara colangiopatía o pérdida del injerto hepático."},
                            {"t": "Conservar la arteria hepática derecha en continuidad con la mesentérica superior proximal para reconstrucción en banco y coordinar la sección distal con el equipo pancreático antes del pinzamiento", "ok": True, "ir": "n3", "fb": "Exacto: la comunicación temprana y la preservación del tronco aberrante permiten salvar ambos injertos con reconstrucción segura en banco."},
                            {"t": "Descartar de inmediato ambos órganos sin notificar al coordinador", "ok": False, "ir": "n2", "fb": "Innecesario: esta variante está presente en hasta 20 % de los donantes y es totalmente reconstruible."},
                        ],
                    },
                    "n3": {
                        "texto": "El hígado se extrajo en solución UW y presenta esteatosis moderada; el vuelo al centro receptor estima 9.5 horas de traslado. ¿Qué recomendación técnica optimiza el desenlace del receptor?",
                        "opciones": [
                            {"t": "Enviar en UW sin enjuague previo y pedir que abran la porta directo sin lavar", "ok": False, "ir": "n3", "fb": "Riesgo grave de hiperkalemia súbita y síndrome posreperfusión letal."},
                            {"t": "Reperfundir con sangre venosa fría sin oxígeno para ahorrar tiempo", "ok": False, "ir": "n3", "fb": "No aporta beneficio metabólico ni evalúa viabilidad."},
                            {"t": "Minimizar isquemia fría, considerar perfusión mecánica (HOPE o NMP para evaluar aclaramiento de lactato y bilis) y recordar el enjuague estricto de UW antes de reperfundir", "ok": True, "ir": "fin", "fb": "Decisión de nivel R4: integras logística, preservación dinámica y prevención de hiperkalemia posreperfusión."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Resolviste con rigor legal, fisiológico y técnico una procuración multiorgánica compleja protegiendo cada injerto desde la UCI hasta la sala de trasplante.",
                    },
                },
            },
            "guias": [
                {"nombre": "Greer DM et al. — Pediatric and Adult Brain Death/Death by Neurologic Criteria Consensus Guideline (AAN/AAP/CNS/SCCM)", "anio": 2023, "url": "https://doi.org/10.1212/WNL.0000000000207740"},
                {"nombre": "Kotloff RM et al. — Management of the Potential Organ Donor in the ICU: SCCM/ACCP/AOPO Consensus Statement", "anio": 2015, "url": "https://doi.org/10.1097/CCM.0000000000000958"},
                {"nombre": "Cámara de Diputados (México) — Ley General de Salud (Título Decimocuarto, arts. 343 y 344)", "anio": 2024, "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LGS.pdf"},
                {"nombre": "EASL Clinical Practice Guidelines on Liver Transplantation (Machine Perfusion & DCD)", "anio": 2024, "url": "https://doi.org/10.1016/j.jhep.2024.07.032"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b3-trasplante-renal-principios",
            "numero": 2,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Principios quirúrgicos del trasplante renal",
            "subtitulo": "Preparación de banco, triángulo dorado ureteral, acceso extraperitoneal de Gibson, anastomosis ilíacas, reimplante Lich-Gregoir con doble J y rescate de complicaciones",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Back-table arterial y triángulo dorado, incisión extraperitoneal en fosa ilíaca, anastomosis venosa y arterial ilíaca, Lich-Gregoir vs Leadbetter-Politano y trombosis/fuga/linfocele",
            "preguntaInicial": "Un receptor de 44 años en hemodiálisis recibe un riñón derecho cadavérico con dos arterias renales y vena corta: ¿cómo lo preparas en banco sin comprometer la irrigación ureteral, qué secuencia vascular y técnica de reimplante ureteral prefieres y cómo actúas si presenta anuria súbita seis horas después de cerrar?",
            "resumen": {
                "intro": "El trasplante renal es el tratamiento de elección para la enfermedad renal crónica avanzada, pues ofrece mejor supervivencia y calidad de vida que cualquier modalidad de diálisis. Desde la óptica quirúrgica de Cirugía General R4, el éxito depende de una preparación meticulosa en banco que respete la vascularización ureteral, un acceso extraperitoneal limpio en fosa ilíaca, anastomosis vasculares libres de torsión y estenosis, un reimplante antirreflujo seguro y la detección inmediata de complicaciones vasculares, urológicas y linfáticas que amenazan el injerto.",
                "secciones": [
                    {
                        "titulo": "Evaluación preoperatoria y preparación de banco (back-table)",
                        "rotulos": [
                            "Compatibilidad ABO y prueba cruzada",
                            "Triángulo dorado y grasa hiliar",
                            "Arterias múltiples o polares",
                            "Extensión venosa del riñón derecho",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b3-svg-trasplante-renal",
                            "Resumen operativo de preparación en banco, acceso extraperitoneal, anastomosis vasculares, reimplante ureterovesical y manejo de complicaciones.",
                        ),
                        "puntos": [
                            "Antes del implante se confirman compatibilidad de grupo sanguíneo ABO, tipificación de antígenos leucocitarios humanos, ausencia de anticuerpos donante-específicos de alto título y prueba cruzada negativa (citometría de flujo o virtual según protocolo). También se revisa el índice de perfil del donante y, en criterios extendidos, la biopsia preimplante para descartar glomeruloesclerosis o fibrosis intersticial severas.",
                            "La cirugía de banco se efectúa en frío constante (4 °C) manteniendo el injerto sumergido en solución de preservación mientras se inspeccionan cápsula, parénquima, arteria, vena y uréter. La regla anatómica cardinal es preservar intacta la grasa del hilio renal inferior y el llamado triángulo dorado (delimitado por el polo inferior renal, la vena renal izquierda o gonadal y el uréter proximal), ya que por ahí transcurren las ramas nutricias que irrigan el uréter trasplantado.",
                            "Las arterias renales múltiples (15–30 % de los injertos) exigen reconstrucción previa: en donante cadavérico se preserva un parche aórtico de Carrel único si la distancia es corta; si hay dos arterias próximas separadas pueden unirse en pantalón (término-terminal latero-lateral) o anastomosar una arteria polar menor término-lateral al tronco principal. Una arteria polar inferior jamás se liga por riesgo de necrosis ureteral.",
                            "El riñón derecho posee una vena renal más corta y delgada que dificulta una anastomosis profunda sin tensión. En el injerto cadavérico se utiliza un manguito de la vena cava inferior remanente suturando su extremo distal y proximal para confeccionar un tubo de extensión venosa seguro. Se ligan cuidadosamente todas las tributarias pequeñas para evitar hemorragia oculta al reperfundir.",
                        ],
                    },
                    {
                        "titulo": "Acceso extraperitoneal en fosa ilíaca y preparación del lecho receptor",
                        "rotulos": [
                            "Elección del lado quirúrgico",
                            "Incisión de Gibson o hockey-stick",
                            "Disección venosa y linfostasia",
                            "Preparación vesical previa",
                        ],
                        "puntos": [
                            "Tradicionalmente se prefiere la fosa ilíaca derecha porque la vena ilíaca externa derecha es más superficial y horizontal, facilitando la anastomosis venosa y reduciendo el riesgo de acodamiento; sin embargo, el trasplante previo, fístula o catéter de diálisis peritoneal ipsilateral, ateromatosis severa o anatomía renal del donante pueden indicar la fosa ilíaca izquierda.",
                            "Se realiza una incisión oblicua o en palo de hockey (Gibson modificada) en el cuadrante inferior, dividiendo músculos oblicuo externo, interno y transverso o siguiendo el borde lateral del recto. Se diseca en el plano extraperitoneal rechazando el saco peritoneal en sentido medial, procurando preservar el cordón espermático o ligando el ligamento redondo según el sexo, y evitando abrir innecesariamente el peritoneo.",
                            "Los vasos ilíacos externos se exponen desde la arcada crural hasta la bifurcación ilíaca común. Una maniobra crucial para prevenir linfoceles sintomáticos es ligar o clipar meticulosamente todos los conductos linfáticos que cruzan por delante de la arteria y vena ilíacas externas, evitando depender únicamente de electrocauterio monopolar en esta región.",
                            "La vejiga del receptor se identifica extraperitonealmente y suele distenderse de manera controlada con solución salina estéril con antibiótico mediante una sonda vesical de tres vías o clampeada antes del implante. Esta maniobra facilita reconocer la pared muscular vesical cuando el receptor tiene oligoanuria prolongada y una vejiga pequeña y retraída.",
                        ],
                    },
                    {
                        "titulo": "Anastomosis vasculares ilíacas y reperfusión del injerto",
                        "rotulos": [
                            "Secuencia venosa y arterial",
                            "Externa vs ilíaca interna",
                            "Prevención de estenosis y torsión",
                            "Despinzado y evaluación inicial",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-nefrona-lra-erc",
                            "Estructura de la nefrona y vulnerabilidad a la lesión isquémica aguda durante el tiempo de isquemia caliente secundaria en la anastomosis vascular.",
                        ),
                        "puntos": [
                            "La secuencia clásica ejecuta primero la anastomosis venosa y después la arterial, manteniendo frío el riñón envuelto en gasas con hielo durante los 25 a 45 minutos de sutura (isquemia caliente secundaria). La vena renal suele unirse de forma término-lateral a la vena ilíaca externa con sutura continua de polipropileno 5-0 o 6-0, evitando atrapar la pared posterior o acodar el pedículo.",
                            "La arteria renal se anastomosa habitualmente de manera término-lateral a la arteria ilíaca externa con polipropileno 6-0 (o 7-0 en vasos pediátricos/polares), usando el parche de Carrel si procede de donante cadavérico. En donante vivo o arteria única, la anastomosis término-terminal a la arteria ilíaca interna (hipogástrica) sigue siendo válida si carece de aterosclerosis severa y no existe insuficiencia vascular previa.",
                            "En ambas suturas vasculares se colocan puntos cardinales opuestos cuidando no producir efecto cuerda (fruncido) ni invertir adventicia hacia la luz. Antes de anudar la línea anterior se purga aire y coágulos con solución heparinizada. Al situar finalmente el riñón en la fosa ilíaca se comprueba que los vasos describan una curva suave sin torsión axial ni compresión al cerrar la pared.",
                            "El despinzado sigue orden inverso de presión: se retira primero la pinza venosa distal y proximal para confirmar ausencia de fuga mayor y luego se liberan las pinzas arteriales. Un injerto sano adopta rápidamente color rosado uniforme, turgencia firme y pulso arterial palpable; se optimiza presión arterial media (80–90 mmHg) y volemia evitando vasopresores excesivos que induzcan vasoespasmo cortical.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la colocación final de un trasplante renal en fosa ilíaca derecha notas que, tras despinzar, el riñón adquiere color violáceo oscuro, aumento súbito de turgencia y ausencia de flujo venoso en la sutura. ¿Qué sospechas y cuál es el paso inmediato?",
                            "respuesta": "Obstrucción aguda al drenaje venoso por torsión del pedículo o trombosis venosa técnica. Reposiciona de inmediato el riñón verificando la alineación; si persiste congestión y ausencia de pulso venoso palpable, repinza, abre la venotomía, inspecciona estenosis o atrapamiento de la pared posterior y rehace la anastomosis sin demora.",
                        },
                    },
                    {
                        "titulo": "Reimplante ureterovesical: Lich-Gregoir frente a Leadbetter-Politano",
                        "rotulos": [
                            "Técnica extravesical Lich-Gregoir",
                            "Túnel antirreflujo y longitud",
                            "Catéter doble J selectivo/rutinario",
                            "Leadbetter-Politano y rescates",
                        ],
                        "puntos": [
                            "La técnica de elección mundial en el trasplante renal es el reimplante ureterovesical extravesical antirreflujo de Lich-Gregoir. Consiste en abrir la capa seromuscular (detrusor) en la cúpula anterolateral vesical por 2 a 3 cm hasta exponer la mucosa intacta, abrir un pequeño orificio distal en la mucosa y espatular el uréter recortando el exceso innecesario para evitar acodamientos y mejorar la perfusión.",
                            "La anastomosis muco-mucosa se realiza con sutura absorbible monofilamento fina (polidioxanona o poliglecaprona 5-0 o 6-0) en puntos continuos o separados sin tensión; luego se cierra la capa muscular del detrusor sobre el uréter creando un túnel submucoso antirreflujo de 2 a 3 cm sin estrangular el orificio de entrada.",
                            "El uso sistemático o selectivo de un catéter ureteral doble J durante 4 a 6 semanas reduce de manera estadísticamente significativa la incidencia de fugas urinarias y estenosis ureterales tempranas (alrededor del 1–2 % frente a >5 % sin él), con un ligero incremento en infecciones urinarias bajas que se mitiga con profilaxis antibiótica y retiro oportuno.",
                            "La técnica intravesical de Leadbetter-Politano exige cistotomía anterior amplia, conlleva mayor tiempo operatorio, espasmo vesical y hematuria, por lo que hoy se reserva para casos excepcionales. Si el uréter trasplantado es inviable, necrótico o demasiado corto, se recurre al rescate con ureteroureterostomía término-terminal o pieloureterostomía utilizando el uréter nativo del receptor.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones vasculares tempranas y tardías del injerto",
                        "rotulos": [
                            "Trombosis arterial temprana",
                            "Trombosis venosa del injerto",
                            "Estenosis de arteria renal",
                            "Fístulas y pseudoaneurismas",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-dialisis-trasplante",
                            "Vigilancia clínica y hemodinámica posoperatoria del injerto renal para distinguir retardo funcional, rechazo y complicaciones quirúrgicas.",
                        ),
                        "puntos": [
                            "La trombosis arterial renal ocurre en 0.5 a 3.5 % de los trasplantes, usualmente en las primeras 48 horas por error técnico, ateromatosis grave, disección intimal o estado protrombótico. Se presenta como cese brusco de la diuresis (anuria súbita) en un paciente que ya orinaba, sin dolor marcado al inicio. El Doppler urgente muestra ausencia absoluta de flujo arterial y venoso intrarrenal; exige reexploración quirúrgica inmediata, aunque la tasa de pérdida del injerto es elevada.",
                            "La trombosis venosa (0.5–4 %) suele manifestarse en la primera semana con anuria aguda, dolor intenso e hinchazón en la fosa ilíaca, trombocitopenia aguda y hematuria macroscópica. En el Doppler el hallazgo clásico es flujo diastólico arterial invertido (en vaivén) con vena renal ocluida. Requiere exploración inmediata para trombectomía o trasplantectomía si existe rotura o infarto hemorrágico.",
                            "La estenosis de la arteria renal del trasplante es la complicación vascular más frecuente (1–10 %, típicamente entre 3 meses y 2 años). Se sospecha ante hipertensión arterial de nueva aparición o refractaria, soplo sobre el injerto o deterioro de creatinina tras iniciar inhibidores de la enzima convertidora de angiotensina. El Doppler detecta velocidad pico sistólica >200 cm/s; el tratamiento inicial suele ser angioplastia transluminal percutánea con stent.",
                            "Las fístulas arteriovenosas y los pseudoaneurismas intrarrenales suelen ser iatrogénicos tras biopsia del injerto, presentándose con hematuria macroscópica o caída de hemoglobina. La embolización arterial superselectiva por radiología intervencionista resuelve la mayoría preservando el parénquima renal funcional.",
                        ],
                        "ejercicio": {
                            "pregunta": "En el día tres posoperatorio de un trasplante renal que producía 150 mL/h de orina, el paciente presenta dolor agudo en fosa ilíaca derecha, hematuria macroscópica y anuria súbita. El Doppler reporta ausencia de flujo venoso y flujo arterial diastólico reverso. ¿Cuál es el diagnóstico y conducta inmediata?",
                            "respuesta": "Trombosis venosa aguda del injerto renal. Requiere reexploración quirúrgica inmediata en quirófano (sin esperar angiotomografía ni estudios demorados) para intentar trombectomía de rescate o efectuar trasplantectomía si el riñón está infartado o roto.",
                        },
                    },
                    {
                        "titulo": "Complicaciones urológicas y colecciones perirrenales",
                        "rotulos": [
                            "Fuga urinaria y necrosis ureteral",
                            "Estenosis ureteral distal",
                            "Linfocele y fenestración",
                            "Hematoma y urinoma vs NTA",
                        ],
                        "puntos": [
                            "La fuga urinaria (2–5 %) ocurre en las primeras dos a cuatro semanas y se debe casi siempre a isquemia y necrosis del uréter distal por lesión del triángulo dorado o de una arteria polar inferior, o bien a dehiscencia técnica del Lich-Gregoir. Provoca disminución de diuresis, elevación de creatinina, dolor suprapúbico y salida de líquido abundante por el drenaje cuya relación creatinina líquido/sérica supera ampliamente la unidad.",
                            "Las fugas pequeñas o tempranas pueden resolverse con descompresión vesical mediante sonda Foley, nefrostomía percutánea y catéter doble J retrógrado o anterógrado. Si existe necrosis extensa del uréter distal, fuga grande o sepsis, se indica reoperación temprana con resección del segmento necrótico y reimplante proximal o ureteroureterostomía al uréter nativo.",
                            "La estenosis ureteral tardía (2–7 %) suele ubicarse en la unión ureterovesical y se manifiesta con hidronefrosis progresiva y deterioro silencioso de creatinina. La dilatación endourológica con balón y colocación de catéter doble J es útil en estenosis cortas tempranas; las crónicas o largas suelen requerir reimplante quirúrgico definitivo.",
                            "El linfocele (1–15 %) se desarrolla entre semanas y meses posoperatorios por sección de linfáticos ilíacos; cuando comprime el uréter (hidronefrosis) o la vena ilíaca (edema ipsilateral) se trata mediante aspiración diagnóstica seguida de fenestración (marsupialización) laparoscópica hacia la cavidad peritoneal. El hematoma agudo comprime el parénquima y exige drenaje si genera choque o falla renal; siempre se diferencian del retardo funcional del injerto por necrosis tubular aguda.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las seis semanas de un trasplante renal, un receptor desarrolla edema progresivo del muslo derecho, creatinina de 1.9 mg/dL (basal 1.2) e hidronefrosis leve en ultrasonido, con colección anecoica de 8 cm medial al injerto. El aspirado muestra creatinina igual a la sérica y cultivo negativo. ¿Cuál es el diagnóstico y tratamiento definitivo?",
                            "respuesta": "Linfocele perirrenal compresivo secundario a sección de conductos linfáticos ilíacos externos. Dado que la aspiración simple tiene recurrencia muy elevada, el tratamiento definitivo estándar es la fenestración (marsupialización) laparoscópica amplia hacia la cavidad peritoneal para drenaje continuo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diagnóstico diferencial y manejo de complicaciones quirúrgicas del trasplante renal",
                    "columnas": ["Complicación", "Momento y clínica clave", "Hallazgo Doppler / laboratorio", "Conducta de elección"],
                    "filas": [
                        ["Trombosis arterial", "Primeras 48 h; anuria súbita", "Ausencia total de flujo arterial y venoso", "Reexploración inmediata de salvamento o trasplantectomía"],
                        ["Trombosis venosa", "Primera semana; dolor, hematuria, anuria", "Flujo arterial diastólico reverso; vena ocluida", "Reexploración quirúrgica urgente"],
                        ["Fuga urinaria", "2–4 semanas; débito alto, eleva Cr", "Creatinina en líquido >> creatinina sérica", "Nefrostomía/doble J o reimplante/ureteroureterostomía"],
                        ["Linfocele sintomático", "Semanas–meses; edema o hidronefrosis", "Colección líquida anecoica; Cr igual al suero", "Fenestración laparoscópica intraperitoneal"],
                        ["Estenosis arteria renal", "Meses; HTA refractaria o soplo", "Velocidad pico sistólica >200 cm/s", "Angioplastia transluminal con stent"],
                    ],
                },
                "banderas_rojas": [
                    "Ligar una arteria polar inferior o despojar la grasa del hilio inferior renal en banco, provocando necrosis isquémica del uréter distal.",
                    "Retrasar la reexploración quirúrgica esperando angiotomografía cuando un Doppler muestra ausencia de flujo o flujo diastólico reverso con anuria súbita.",
                    "Confundir un urinoma con un linfocele omitiendo medir la creatinina del líquido drenado respecto a la creatinina sérica.",
                    "Abandonar un hematoma perirrenal expansivo en fosa ilíaca que produce efecto de compartimento renal e isquemia progresiva del injerto.",
                    "Realizar electrocauterio monopolar descuidado sobre los linfáticos ilíacos externos sin clipado ni ligadura, multiplicando la tasa de linfocele.",
                ],
                "perlas": [
                    "Preservar el triángulo dorado en banco protege la microcirculación del uréter trasplantado, que depende por completo de ramas provenientes de los vasos renales.",
                    "La fosa ilíaca derecha es el sitio anatómico preferido porque su vena ilíaca externa es más superficial y horizontal, disminuyendo el riesgo de acodamiento venoso.",
                    "En el reimplante Lich-Gregoir, un túnel submucoso de 2 a 3 cm asociado a catéter doble J reduce significativamente fugas y estenosis ureterales tempranas.",
                    "El hallazgo Doppler de flujo arterial diastólico invertido en la primera semana con dolor y hematuria macroscópica es clásico de trombosis venosa aguda.",
                    "La creatinina del líquido drenado idéntica a la sérica orienta a linfocele; una concentración marcadamente superior confirma fuga urinaria (urinoma).",
                    "Un linfocele sintomático recurrente se resuelve definitivamente con fenestración (marsupialización) laparoscópica intraperitoneal, no con aspiraciones repetidas.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al segundo tema de este bloque: los principios quirúrgicos del trasplante renal. Recorreremos la cirugía de banco paso a paso, el acceso extraperitoneal, la secuencia vascular en fosa ilíaca, el reimplante ureterovesical de Lich-Gregoir y el reconocimiento urgente de cada complicación posoperatoria.",
                "puentes": [
                    "Empecemos en la mesa de banco: reconstruir arterias múltiples y blindar el triángulo dorado antes de llevar el riñón al paciente.",
                    "Pasemos a la disección extraperitoneal de Gibson y por qué ligar los linfáticos ilíacos ahorra problemas semanas después.",
                    "Revisemos la técnica fina de las anastomosis venosa y arterial ilíacas para minimizar la isquemia caliente secundaria y evitar torsión.",
                    "Exploremos ahora el reimplante antirreflujo Lich-Gregoir con catéter doble J y cuándo requerimos rescatar con el uréter nativo.",
                    "Analicemos las emergencias vasculares que destruyen un injerto en horas: trombosis arterial, trombosis venosa y estenosis tardía.",
                    "Finalicemos con fugas urinarias, estenosis distales y linfoceles, y cómo distinguirlos rápido midiendo creatinina en el líquido.",
                ],
                "cierre": "En trasplante renal la perfección vive en los detalles: respeta la grasa hiliar, liga cada linfático, alinea la vena antes de soltar las pinzas y actúa de inmediato frente a cualquier cambio brusco de diuresis.",
            },
            "tarjetas": [
                card("¿Qué límites definen al «triángulo dorado» durante la preparación en banco de un injerto renal y por qué es intangible?", "Está delimitado por el polo inferior renal, la vena renal y el uréter proximal; contiene la grasa y los vasos nutricios que aseguran la perfusión de todo el uréter trasplantado."),
                card("¿Qué técnica de banco permite reconstruir dos arterias renales cercanas cuando no existe parche aórtico de Carrel común?", "La anastomosis en pantalón (término-terminal latero-lateral) para crear un tronco común o el implante término-lateral de la arteria polar menor al tronco principal."),
                card("¿Por qué el riñón derecho de donante cadavérico suele requerir extensión venosa en la cirugía de banco?", "Porque la vena renal derecha es más corta y delgada; suturar el manguito de vena cava inferior adyacente permite alargarla y evitar tensión en la anastomosis ilíaca."),
                card("¿Por qué la fosa ilíaca derecha es la localización estándar para implantar el primer trasplante renal?", "Porque la vena ilíaca externa derecha tiene un trayecto más superficial y horizontal que la izquierda, lo que facilita la sutura venosa y disminuye el acodamiento."),
                card("¿Qué maniobra intraoperatoria durante la disección ilíaca externa reduce la aparición de linfocele posoperatorio?", "Ligar o clipar meticulosamente todos los conductos linfáticos que cruzan sobre la arteria y vena ilíacas externas en lugar de seccionarlos solo con cauterio monopolar."),
                card("¿Cuál es la secuencia habitual y el tipo de sutura para las anastomosis vasculares del trasplante renal?", "Primero vena renal término-lateral a vena ilíaca externa (polipropileno 5-0/6-0), después arteria renal a ilíaca externa término-lateral o interna término-terminal (6-0), despinzando primero la vena."),
                card("¿Qué longitud debe tener el túnel submucoso antirreflujo en el reimplante ureterovesical extravesical de Lich-Gregoir?", "Entre 2 y 3 cm en la pared anterolateral de la vejiga, cerrando la capa del detrusor sobre la anastomosis muco-mucosa sin estrangular el uréter."),
                card("¿Qué beneficio principal demuestra el uso de catéter ureteral doble J en el trasplante renal?", "Disminuye significativamente la incidencia de fugas urinarias y estenosis ureterales tempranas; suele retirarse endoscópicamente entre las semanas 4 y 6."),
                card("¿Qué tríada clínica y hallazgo Doppler identifican clásicamente una trombosis venosa aguda del injerto renal?", "Anuria súbita, dolor intenso en fosa ilíaca y hematuria macroscópica (con trombocitopenia), junto a flujo arterial diastólico invertido y vena renal sin flujo en Doppler."),
                card("¿Qué velocidad pico sistólica en ecografía Doppler sugiere estenosis significativa de la arteria renal del trasplante?", "Velocidad pico sistólica >200 cm/s (con índice de resistencia bajo distal o onda tardus-parvus), confirmada para tratamiento con angioplastia y stent."),
                card("¿Cómo diferencia el laboratorio de manera rápida un urinoma (fuga urinaria) de un linfocele perirrenal?", "Midiendo creatinina en el líquido drenado: en el urinoma es marcadamente superior a la sérica, mientras en el linfocele tiene concentración prácticamente igual a la del suero."),
                card("¿Cuál es el tratamiento definitivo estándar de un linfocele sintomático que comprime la vena ilíaca o el uréter?", "La fenestración o marsupialización laparoscópica hacia la cavidad peritoneal, permitiendo la reabsorción continua del líquido linfático."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Durante la preparación en banco de un riñón cadavérico izquierdo identificas una arteria polar inferior de 2.5 mm que ingresa al polo inferior. ¿Cuál es la conducta quirúrgica correcta?",
                    [
                        ("Preservarla y reconstruirla (en parche común, pantalón o término-lateral al tronco principal) porque irriga el uréter proximal", True, "Correcto: sacrificar una arteria polar inferior provoca isquemia ureteral distal con fuga o necrosis."),
                        ("Ligarla en el hilio si representa menos del 20 % del diámetro arterial principal", False, "Aunque irrigue una fracción pequeña del parénquima, suele dar irrigación crítica al uréter."),
                        ("Seccionarla cerca de la cápsula y coagular con electrobisturí bipolar", False, "Causa infarto polar e isquemia ureteral grave."),
                        ("Anastomosarla al uréter nativo del receptor", False, "Técnicamente inviable y carece de fundamento."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la ventaja anatómica principal de colocar el trasplante renal en la fosa ilíaca derecha mediante acceso extraperitoneal de Gibson?",
                    [
                        ("Evita completamente cualquier riesgo de lesión del uréter", False, "La técnica de disección y el reimplante siguen exigiendo precaución ureteral en ambos lados."),
                        ("La vena ilíaca externa derecha es más superficial y horizontal, facilitando la anastomosis venosa sin tensión", True, "Exacto: en la derecha la vena ilíaca externa no cruza bajo la arteria ilíaca común como ocurre parcialmente a la izquierda."),
                        ("Permite realizar simultáneamente colecistectomía laparoscópica por la misma herida", False, "El acceso extraperitoneal pélvico no aborda el cuadrante superior derecho."),
                        ("Elimina la necesidad de utilizar inmunosupresores de inducción", False, "El lado quirúrgico no modifica la respuesta inmunológica."),
                    ],
                ),
                preg(
                    3,
                    "Tras concluir las anastomosis venosa y arterial ilíacas en un trasplante renal, ¿qué orden de despinzado se recomienda?",
                    [
                        ("Soltar primero la pinza arterial proximal y esperar 5 minutos antes de abrir la vena", False, "Congestiona gravemente el injerto a alta presión y aumenta sangrado por la venotomía."),
                        ("Retirar simultáneamente el catéter doble J antes de abrir los vasos", False, "El reimplante ureteral y doble J se realizan habitualmente después de reperfundir el riñón."),
                        ("Retirar primero las pinzas venosas (confirmando hemostasia) y luego las pinzas arteriales", True, "Correcto: asegura una vía de salida abierta antes de permitir el influjo arterial, evitando congestión brusca del parénquima."),
                        ("Dejar pinzada la vena ilíaca distal permanentemente para elevar la presión de filtración", False, "Ocluir el retorno venoso genera trombosis y pérdida inmediata del injerto."),
                    ],
                ),
                preg(
                    4,
                    "¿Qué característica distingue al reimplante ureterovesical de Lich-Gregoir frente a la técnica de Leadbetter-Politano?",
                    [
                        ("Lich-Gregoir obliga a realizar dos cistotomías amplias y sutura al trígono posterior", False, "Eso corresponde a Leadbetter-Politano, que es intravesical."),
                        ("Leadbetter-Politano es siempre extravesical y no necesita túnel submucoso", False, "Es al revés: Leadbetter-Politano es intravesical."),
                        ("Lich-Gregoir carece de mecanismo antirreflujo y ya no se utiliza", False, "El cierre del detrusor sobre un túnel de 2–3 cm brinda protección antirreflujo y es el estándar actual."),
                        ("Lich-Gregoir es extravesical, más rápido, con menor hematuria y espasmo vesical, creando un túnel submucoso antirreflujo de 2–3 cm", True, "Exacto: por su menor morbilidad y excelente desempeño es la técnica preferida mundialmente."),
                    ],
                ),
                preg(
                    5,
                    "En el día dos tras un trasplante renal exitoso con uresis inicial de 180 mL/h, un paciente deja súbitamente de orinar (anuria total de 0 mL en 2 horas) sin dolor intenso. ¿Qué estudio y acción son prioritarios?",
                    [
                        ("Administrar un bolo de 200 mg de furosemida IV y reevaluar en 12 horas", False, "Retrasar el diagnóstico ante anuria súbita destruye cualquier posibilidad de rescatar una trombosis vascular."),
                        ("Ecografía Doppler urgente para descartar trombosis arterial o venosa, con reexploración inmediata si se confirma ausencia de flujo", True, "Correcto: antes de atribuirlo a necrosis tubular o rechazo debe excluirse de inmediato una catástrofe vascular o sonda obstruida."),
                        ("Iniciar pulsos de metilprednisolona por sospecha automática de rechazo hiperagudo", False, "No se inicia inmunosupresión de choque sin descartar oclusión vascular o problema mecánico de sonda."),
                        ("Solicitar urografía excretora oral y esperar a mañana", False, "Inútil e inseguro en un riñón anúrico agudo."),
                    ],
                ),
                preg(
                    6,
                    "A las tres semanas del trasplante, un paciente presenta dolor suprapúbico, deterioro de creatinina y salida abundante de líquido claro por el drenaje. La creatinina del líquido es 18 mg/dL (sérica 2.4 mg/dL). ¿Cuál es el diagnóstico?",
                    [
                        ("Fuga urinaria (urinoma) secundaria a dehiscencia o isquemia ureteral distal", True, "Correcto: una relación de creatinina líquido/sérica muy superior a 1 confirma fuga de orina."),
                        ("Linfocele retroperitoneal simple", False, "En un linfocele la creatinina del líquido equivale a la del suero."),
                        ("Hematoma organizado benigno sin riesgo para el injerto", False, "Un hematoma no eleva la creatinina del líquido a valores urinarios."),
                        ("Rechazo celular agudo Banff IA exclusivamente", False, "El rechazo no produce salida de orina al espacio perirrenal."),
                    ],
                ),
                preg(
                    7,
                    "Un receptor de trasplante renal acude seis meses después con hipertensión arterial refractaria a tres fármacos y elevación progresiva de creatinina tras iniciar losartán. El Doppler muestra velocidad pico sistólica de 285 cm/s en la arteria del injerto. ¿Qué tratamiento inicial suele preferirse?",
                    [
                        ("Trasplantectomía inmediata", False, "Completamente desproporcionado ante un injerto viable con estenosis tratable."),
                        ("Retirar tacrolimus e iniciar ciclofosfamida", False, "El problema es hemodinámico/estenótico, no un rechazo inmune refractario."),
                        ("Angioplastia transluminal percutánea con colocación de stent guiada por angiografía", True, "Exacto: es el tratamiento de primera línea en la estenosis de arteria renal del trasplante con alta tasa de preservación funcional."),
                        ("Aumentar dosis de losartán y añadir enalapril", False, "El bloqueo dual del eje renina-angiotensina precipita insuficiencia renal aguda en la estenosis arterial."),
                    ],
                ),
                preg(
                    8,
                    "Un receptor presenta edema unilateral del miembro pélvico derecho e hidronefrosis leve dos meses después del implante. La ecografía muestra colección anecoica de 9 cm medial al injerto y el líquido aspirado tiene creatinina de 1.3 mg/dL (igual al suero). ¿Qué manejo evita la recurrencia?",
                    [
                        ("Reconstrucción ureteral con Leadbetter-Politano", False, "La causa es compresión extrínseca por un linfocele, no estenosis intrínseca del uréter."),
                        ("Aspiraciones simples repetidas cada mes indefinidamente", False, "La aspiración simple presenta recurrencia >80 %."),
                        ("Esquema antibiótico por 6 semanas sin drenaje", False, "Un linfocele no infectado no se resuelve con antibióticos."),
                        ("Fenestración (marsupialización) laparoscópica hacia la cavidad peritoneal", True, "Correcto: abrir una ventana peritoneal amplia permite drenaje y reabsorción continuos con muy baja recurrencia."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Riñón derecho con arterias dobles y deterioro súbito posoperatorio",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Preparas en banco un riñón derecho cadavérico con vena corta y dos arterias renales (principal de 5 mm y polar inferior de 2.5 mm) sin parche común amplio. ¿Qué plan de banco ejecuta mayor seguridad?",
                        "opciones": [
                            {"t": "Ligar la arteria polar inferior porque dificulta el implante y retirar toda la grasa del polo inferior", "ok": False, "ir": "n1", "fb": "Error grave: ocasiona necrosis del uréter distal y fuga urinaria."},
                            {"t": "Preservar la grasa del triángulo dorado, reconstruir la polar inferior término-lateral al tronco principal (o en pantalón) y extender la vena renal con el manguito de vena cava", "ok": True, "ir": "n2", "fb": "Técnica ejemplar: garantizas perfusión ureteral, alineación sin tensión y una sola anastomosis arterial en el receptor."},
                            {"t": "Cortar la vena cava sin cerrar los extremos e implantar el uréter a 2 cm del hilio", "ok": False, "ir": "n1", "fb": "Un uréter muy corto y una vena sin extensión impiden un implante seguro."},
                        ],
                    },
                    "n2": {
                        "texto": "El implante concluye en fosa ilíaca derecha con Lich-Gregoir y catéter doble J. En las primeras 48 horas el paciente presenta anuria brusca (previamente orinaba 160 mL/h), dolor en fosa ilíaca y hematuria macroscópica. El Doppler muestra ausencia de flujo venoso y flujo arterial diastólico invertido. ¿Qué haces?",
                        "opciones": [
                            {"t": "Confirmar permeabilidad de sonda Foley e ingresar inmediatamente a quirófano para reexploración vascular urgente por sospecha de trombosis venosa aguda", "ok": True, "ir": "n3", "fb": "Correcto: cada minuto cuenta ante trombosis venosa aguda con flujo diastólico reverso."},
                            {"t": "Administrar furosemida y reevaluar con nuevo Doppler en 8 horas", "ok": False, "ir": "n2", "fb": "Retraso inaceptable que condena al injerto a infarto hemorrágico irreversible."},
                            {"t": "Realizar fenestración laparoscópica por sospecha de linfocele agudo", "ok": False, "ir": "n2", "fb": "El linfocele no se presenta con hematuria macroscópica ni flujo diastólico arterial invertido."},
                        ],
                    },
                    "n3": {
                        "texto": "Se logra rescatar un injerto en otro caso similar; sin embargo, al día 24 posoperatorio el drenaje de fosa ilíaca eleva súbitamente su gasto a 400 mL/día. La creatinina del líquido es 22 mg/dL (sérica 2.0 mg/dL). ¿Cuál es el manejo correcto?",
                        "opciones": [
                            {"t": "Retirar el drenaje y observar de forma ambulatoria", "ok": False, "ir": "n3", "fb": "Dejar una fuga urinaria activa genera urinoma infectado, sepsis y pérdida del injerto."},
                            {"t": "Indicar diurético osmótico para reducir el volumen urinario", "ok": False, "ir": "n3", "fb": "No sella la fuga urinaria ni corrige la necrosis ureteral."},
                            {"t": "Confirmar urinoma, descomprimir con sonda vesical/nefrostomía percutánea y catéter doble J; si hay necrosis extensa del uréter distal, reoperar para reimplante proximal o ureteroureterostomía", "ok": True, "ir": "fin", "fb": "Excelente resolución R4: aplicas control secuencial del urinoma distinguiendo fugas manejables por derivación de necrosis que exigen cirugía."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Dominaste la cirugía de banco renal, el implante extraperitoneal y las decisiones urgentes frente a trombosis venosa y fuga urinaria.",
                    },
                },
            },
            "guias": [
                {"nombre": "KDIGO Clinical Practice Guideline on the Evaluation and Management of Candidates for Kidney Transplantation", "anio": 2020, "url": "https://kdigo.org/guidelines/transplant-candidate/"},
                {"nombre": "EAU Guidelines on Renal Transplantation", "anio": 2024, "url": "https://uroweb.org/guideline/renal-transplantation/"},
                {"nombre": "KDIGO Clinical Practice Guideline for the Care of Kidney Transplant Recipients", "anio": 2009, "url": "https://kdigo.org/guidelines/transplant-recipient/"},
                {"nombre": "Kotloff RM et al. — Management of the Potential Organ Donor in the ICU (SCCM/ACCP/AOPO)", "anio": 2015, "url": "https://doi.org/10.1097/CCM.0000000000000958"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b3-trasplante-hepatico",
            "numero": 3,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Principios quirúrgicos del trasplante hepático",
            "subtitulo": "Evaluación MELD 3.0 y criterios de Milán/UCSF, hepatectomía, fase anhepática con piggyback, síndrome posreperfusión, reconstrucción vascular y biliar, y trombosis arterial",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "MELD 3.0 y Milán/UCSF, 3 fases quirúrgicas, piggyback vs clásico, síndrome posreperfusión, anastomosis portal/arterial/biliar y trombosis de arteria hepática",
            "preguntaInicial": "Un hombre de 57 años con cirrosis por virus C, ascitis refractaria, MELD 3.0 de 24 y una lesión de 4.2 cm compatible con carcinoma hepatocelular es llevado a trasplante hepático: ¿cumple criterios de Milán, qué ventajas hemodinámicas ofrece la técnica piggyback y cómo reconoces y manejas una trombosis arterial hepática al cuarto día posoperatorio?",
            "resumen": {
                "intro": "El trasplante hepático ortotópico representa una de las intervenciones quirúrgicas y fisiológicas más complejas de la medicina moderna. Requiere dominar la selección precisa de candidatos mediante escalas pronósticas actualizadas como MELD 3.0 y criterios oncológicos validados, ejecutar las tres fases operatorias con control estricto de la coagulopatía portal, anticipar el síndrome posreperfusión, confeccionar anastomosis vasculares y biliares impecables, y rescatar en horas complicaciones catastróficas como la no función primaria y la trombosis temprana de la arteria hepática.",
                "secciones": [
                    {
                        "titulo": "Evaluación de candidatos: MELD 3.0, criterios de Milán/UCSF y contraindicaciones",
                        "rotulos": [
                            "MELD-Na y MELD 3.0",
                            "Criterios de Milán y UCSF",
                            "Falla hepática aguda",
                            "Contraindicaciones absolutas",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b3-svg-trasplante-hepatico",
                            "Esquema de selección MELD 3.0/Milán, tres fases quirúrgicas con piggyback, síndrome posreperfusión, reconstrucción vascular/biliar y trombosis arterial.",
                        ),
                        "puntos": [
                            "El puntaje MELD (Model for End-Stage Liver Disease) prioriza al paciente más grave estimando mortalidad a 90 días; habitualmente se valora enlistar desde MELD ≥15 o ante descompensaciones severas (ascitis refractaria, encefalopatía persistente, síndrome hepatorrenal o sangrado variceal). Tras MELD-Na, MELD 3.0 incorporó sexo femenino, albúmina sérica, límite superior de creatinina en 3.0 mg/dL e interacciones matemáticas, corrigiendo la desventaja histórica hacia mujeres y mejorando la predicción mortal.",
                            "En carcinoma hepatocelular (CHC), los criterios de Milán definen el estándar universal de excelencia: una lesión única ≤5 cm o hasta tres lesiones ≤3 cm cada una, sin invasión vascular macroscópica ni diseminación extrahepática, logrando supervivencias >70 % a cinco años. Los criterios de la Universidad de California en San Francisco (UCSF: única ≤6.5 cm o hasta 3 lesiones ≤4.5 cm con suma total ≤8 cm) amplían casos seleccionados, frecuentemente tras terapia puente o reducción tumoral (downstaging).",
                            "También se trasplanta de manera superurgente la falla hepática aguda grave (fulminante) según criterios de King's College o Clichy, cuando la necrosis masiva conlleva alta letalidad sin injerto en días. En estas situaciones, la prioridad supera la puntuación MELD convencional por el riesgo inminente de edema cerebral e hipertensión intracraneal irreversible.",
                            "Las contraindicaciones absolutas comprenden infección sistémica o sepsis activa no controlada, neoplasia extrahepática no curada, enfermedad cardiopulmonar irreversible (como hipertensión portopulmonar severa no respondedora), colangiocarcinoma intrahepático o metastásico no protocolizado y consumo activo de alcohol o sustancias sin periodo ni red psicosocial de adherencia según el programa institucional.",
                        ],
                    },
                    {
                        "titulo": "Las tres fases quirúrgicas y hepatectomía del receptor",
                        "rotulos": [
                            "Incisión y exposición subcostal",
                            "Fase 1: hepatectomía del receptor",
                            "Control de coagulopatía cirrótica",
                            "Disección hiliar alta segura",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-cirrosis-hipertension-portal",
                            "Hipertensión portal, circulación colateral y descompensación cirrótica que condicionan el sangrado y la estrategia anestésico-quirúrgica durante la hepatectomía.",
                        ),
                        "puntos": [
                            "La incisión clásica en Mercedes o subcostal bilateral con extensión superior en J permite exposición amplia del hilio, los ligamentos triangulares, la vena cava suprahepática e infrahepática y el retroperitoneo. El cirujano progresa a través de tres fases fisiológicas bien diferenciadas: hepatectomía del receptor, fase anhepática e implante con reperfusión.",
                            "Durante la hepatectomía del receptor se controlan las colaterales hipertensivas de la pared y los ligamentos falciforme y triangulares con sutura o dispositivos de energía bipolar avanzada. La disección del hilio hepático se ejecuta muy próxima al parénquima para conservar la mayor longitud posible de arteria hepática, vena porta y vía biliar principal del receptor, facilitando la reconstrucción posterior.",
                            "La cirrosis implica una hemostasia rebalanceada y no una simple deficiencia de factores; la transfusión profiláctica excesiva eleva la presión venosa central e incrementa el sangrado parenquimatoso. Por ello se emplea anestesia con presión venosa central baja, recuperador celular autólogo (salvo neoplasia fuera de criterios) y reposición guiada por tromboelastografía en vez de valores aislados de razón internacional normalizada.",
                            "La sección de la vía biliar preserva su irrigación axial (arcadas en las horas tres y nueve) evitando disección extensa periductal. Si se planea hepatectomía clásica se circunda la cava infrahepática y suprahepática; si se opta por técnica piggyback se diseca y liga meticulosamente cada vena hepática corta del lóbulo caudado directamente contra la cara anterior de la cava retrohepática.",
                        ],
                    },
                    {
                        "titulo": "Fase anhepática: técnica piggyback frente a reemplazo clásico de cava",
                        "rotulos": [
                            "Preservación de cava (piggyback)",
                            "Reemplazo clásico con/sin bypass",
                            "Congestión portal y renal",
                            "Excepciones anatómicas",
                        ],
                        "puntos": [
                            "La fase anhepática inicia cuando se interrumpen el flujo portal y la salida venosa hepática y termina al reperfundir el injerto; idealmente no debe exceder 45 a 60 minutos. Durante ella cesa el metabolismo hepático, aparecen acidosis láctica, hipocalcemia por citrato transfusional, hipotermia y congestión venosa esplácnica que exige soporte anestésico coordinado.",
                            "La técnica piggyback preserva intacta la vena cava inferior retrohepática del receptor. El injerto se implanta mediante anastomosis cavocava latero-lateral o término-lateral (uniendo el muñón suprahepático del donante a la confluencia de las venas hepáticas del receptor). Al evitar el pinzamiento total de la cava mantiene retorno venoso renal y cardíaco parcial, reduciendo hipotensión, transfusiones y lesión renal posoperatoria.",
                            "La técnica clásica reseca la cava retrohepática junto con el hígado nativo e interpone el segmento de cava del donante mediante dos anastomosis término-terminales (suprahepática e infrahepática). Cuando no se tolera el pinzamiento total de cava puede requerirse derivación (bypass) venovenosa femoroportoxilar para descomprimir los lechos esplácnico y renal durante la anhepatia.",
                            "Aunque el piggyback predomina en la mayoría de los programas actuales, el reemplazo clásico de cava continúa siendo preferible en síndrome de Budd-Chiari con cava trombosada o estenótica, tumores muy adheridos a la cara anterior de la cava retrohepática o poliquistosis masiva donde no es seguro disecar las venas cortas del caudado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la planeación de un trasplante hepático en una mujer de 39 años con síndrome de Budd-Chiari crónico y estenosis severa de la vena cava inferior retrohepática demostrada en angiotomografía, ¿conviene forzar una técnica piggyback o elegir reemplazo clásico de cava?",
                            "respuesta": "Conviene el reemplazo clásico de la vena cava inferior retrohepática (con o sin derivación venovenosa según tolerancia hemodinámica al pinzamiento), ya que una cava nativa enferma o estenótica comprometería el drenaje venoso del injerto y precipitaría congestión hepática grave.",
                        },
                    },
                    {
                        "titulo": "Reperfusión del injerto y síndrome posreperfusión",
                        "rotulos": [
                            "Enjuague previo del injerto",
                            "Definición de síndrome posreperfusión",
                            "Fisiopatología e hiperkalemia",
                            "Prevención y rescate anestésico",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-shr-chc-celiaca",
                            "Contexto de carcinoma hepatocelular y compromiso hepatorrenal en el paciente cirrótico que impacta la selección, estabilidad hemodinámica y reperfusión.",
                        ),
                        "puntos": [
                            "Antes de abrir la circulación del receptor se efectúa un lavado exhaustivo de la solución de preservación (sobre todo UW rica en potasio) mediante infusión portal de solución salina fría o albúmina y descompresión breve de los primeros mililitros de sangre venosa por el cabo inferior de la cava antes de cerrar la sutura, reduciendo la carga ácida y potásica que alcanza el corazón.",
                            "El síndrome posreperfusión se define clásicamente como una caída de la presión arterial media >30 % durante al menos un minuto en los primeros cinco minutos posteriores a la reperfusión portal del injerto. Acompaña hasta 20 a 30 % de los trasplantes, sobre todo con donantes marginales, esteatosis marcada o isquemia fría prolongada.",
                            "Su mecanismo combina el vaciado súbito al corazón derecho de sangre fría, potasio elevado, iones hidrógeno, citocinas inflamatorias y radicales libres acumulados en el hígado y el lecho esplácnico. Clínicamente puede manifestarse con bradicardia intensa, arritmias malignas, hipertensión pulmonar transitoria, vasodilatación periférica abrupta y rara vez paro cardíaco en el instante de soltar la pinza.",
                            "El manejo es preventivo y coordinado: corregir previamente hiperkalemia e hipocalcemia, preparar bolos bajos de epinefrina (10–20 mcg), cloruro de calcio, bicarbonato selectivo y vasopresores. En casi todos los centros se reperfunde primero por la vena porta para restablecer flujo rápidamente, y acto seguido se ejecuta la anastomosis arterial (salvo protocolos específicos de reperfusión dual).",
                        ],
                        "ejercicio": {
                            "pregunta": "Tres minutos después de despinzar la vena porta en un trasplante hepático con solución UW, la presión arterial media cae de 78 a 48 mmHg, el potasio arterial sube a 6.4 mEq/L y aparece bradicardia de 44 lpm. ¿Qué síndrome ocurre y qué medidas inmediatas ejecutas?",
                            "respuesta": "Síndrome posreperfusión con hiperkalemia aguda. Solicitar de inmediato cloruro de calcio IV (estabiliza miocardio), bolos pequeños de epinefrina y norepinefrina para recuperar presión y frecuencia, insulina con dextrosa o bicarbonato según gasometría, y revisar hemostasia de la cava sin perder el flujo portal.",
                        },
                    },
                    {
                        "titulo": "Anastomosis portal, reconstrucción arterial y anastomosis biliar",
                        "rotulos": [
                            "Porta con factor de crecimiento",
                            "Arteria y conductos ilíacos",
                            "Coledococoledocostomía habitual",
                            "Hepaticoyeyunoanastomosis obligada",
                        ],
                        "puntos": [
                            "La anastomosis portal término-terminal se confecciona con polipropileno 5-0 o 6-0 continuo dejando un lazo amplio («factor de crecimiento») al anudar para impedir que la sutura estrangule la vena al distenderse con el flujo portal posreperfusión. En presencia de trombosis portal previa se practica tromboendovenectomía, uso de colateral amplia o conducto venoso hacia la mesentérica superior.",
                            "La reconstrucción arterial utiliza idealmente el parche de Carrel o bifurcación de arteria hepática común/esplénica o gastroduodenal del donante anastomosada a la bifurcación gastroduodenal-hepática propia del receptor con polipropileno 7-0 o 8-0 bajo lupas o microscopio, evitando tensión, redundancia o disección intimal. Si la arteria receptora es ateromatosa o existe disección, se construye un conducto arterial con injerto ilíaco del donante desde la aorta infrarrenal.",
                            "La anastomosis biliar preferida es la coledococoledocostomía término-terminal con sutura absorbible fina 5-0 o 6-0 (continua o interrumpida), hoy generalmente sin sonda en T porque esta última aumenta fugas biliares y colangitis al retirarla. Se debe comprobar que ambos extremos biliares sangren activamente antes de suturar y no dejar redundancia ni tensión.",
                            "La hepaticoyeyunoanastomosis en Y de Roux es obligatoria cuando la vía biliar nativa está enferma o ausente: colangitis esclerosante primaria (alto riesgo de colangiocarcinoma y estenosis recurrente), atresia biliar, enfermedad de Caroli, retratamiento por colangiopatía isquémica o marcada disparidad de calibres entre ambos conductos biliares.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones tempranas críticas y conducta de rescate",
                        "rotulos": [
                            "No función primaria del injerto",
                            "Trombosis de arteria hepática",
                            "Fuga y estenosis biliar",
                            "Hemorragia y trombosis portal",
                        ],
                        "puntos": [
                            "La no función primaria ocurre en 1 a 5 % de los injertos y es una urgencia vital en las primeras 48–72 horas. Se reconoce por acidosis láctica persistente o ascendente, coagulopatía refractaria, hipoglucemia grave, transaminasas masivas, encefalopatía profunda y ausencia de producción biliar. Tras excluir trombosis vascular mediante Doppler, el único tratamiento salvador es enlistar para retrasplante superurgente.",
                            "La trombosis de arteria hepática temprana (<30 días, incidencia 2–5 %) es la complicación vascular más temida, pues el árbol biliar trasplantado depende exclusivamente de la irrigación arterial (al perder colaterales hiliares). Provoca elevación súbita de transaminasas, sepsis biliar, fugas o necrosis hepática focal. Se confirma con Doppler urgente y angiotomografía; exige revascularización quirúrgica/trombectomía de rescate o retrasplante urgente.",
                            "Las complicaciones biliares ocurren en 10 a 25 % de los casos: las fugas tempranas suelen deberse a defecto técnico o isquemia y se tratan con colangiografía endoscópica y stent (o drenaje percutáneo/reoperación si existe peritonitis). Las estenosis anastomóticas responden bien a dilatación endoscópica; en cambio, las estenosis no anastomóticas múltiples (colangiopatía isquémica) suelen asociarse a trombosis arterial o donante marginal y pueden conducir a retrasplante.",
                            "La hemorragia posoperatoria precoz (5–10 %) con caída de hemoglobina, débito hemático abundante o coagulopatía se maneja corrigiendo hipotermia/acidosis/factores con bajo umbral de reexploración para evacuar coágulos y controlar sangrado quirúrgico. La trombosis portal aguda es menos frecuente (<2–3 %) pero precipita ascitis aguda, insuficiencia hepática y sangrado variceal, exigiendo trombectomía o fibrinólisis urgente.",
                        ],
                        "ejercicio": {
                            "pregunta": "En el cuarto día posoperatorio de un trasplante hepático, un paciente presenta fiebre de 38.4 °C, elevación brusca de AST/ALT de 180 a 1,900 U/L y débito biliar turbio. El Doppler reporta ausencia de señal arterial hepática en el hilio. ¿Cuál es el diagnóstico y prioridad absoluta?",
                            "respuesta": "Trombosis temprana de la arteria hepática. Confirmar de inmediato con angiotomografía (si el estado lo permite sin demora), iniciar antibióticos y preparar reexploración urgente para trombectomía/revascularización o activación de lista de retrasplante superurgente antes de que aparezca necrosis biliar y sepsis irreversible.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Decisiones técnicas y urgencias tempranas en trasplante hepático",
                    "columnas": ["Escenario", "Criterio / dato clave", "Estrategia técnica / rescate", "Complicación principal si falla"],
                    "filas": [
                        ["Selección CHC", "Milán: 1 <=5 cm o 3 <=3 cm sin invasión", "Trasplante ortotópico directo o terapia puente", "Recurrencia neoplásica precoz"],
                        ["Piggyback vs clásico", "Preservación vs resección de cava", "Piggyback en mayoría; clásico en Budd-Chiari/tumor cava", "Inestabilidad venosa o edema renal"],
                        ["Reconstrucción biliar", "Vía nativa sana vs enferma", "Coledococoledocostomía vs Y de Roux (CEP/atresia)", "Fuga, estenosis o colangiocarcinoma"],
                        ["No función primaria", "Acidosis láctica, coagulopatía, sin bilis", "Excluir trombosis y retrasplante superurgente", "Falla multiorgánica fatal"],
                        ["Trombosis arterial temprana", "AST/ALT súbitas, fiebre, sin flujo Doppler", "Trombectomía/revascularización o retrasplante urgente", "Necrosis biliar y abscesos hepáticos"],
                    ],
                },
                "banderas_rojas": [
                    "Ignorar una elevación abrupta de transaminasas o una fuga biliar temprana sin solicitar de inmediato ecografía Doppler de la arteria hepática.",
                    "Confeccionar una coledococoledocostomía término-terminal en un paciente con colangitis esclerosante primaria en vez de hepaticoyeyunoanastomosis en Y de Roux.",
                    "Omitir el «factor de crecimiento» al anudar la vena porta, produciendo estenosis iatrogénica y trombosis portal aguda posreperfusión.",
                    "Transfundir plasma y plaquetas profilácticos en exceso durante la hepatectomía elevando la presión venosa central y multiplicando la hemorragia cirrótica.",
                    "Atribuir acidosis láctica ascendente, hipoglucemia y ausencia de bilis en las primeras 48 horas a «recuperación lenta» retrasando el enlistado de retrasplante por no función primaria.",
                ],
                "perlas": [
                    "MELD 3.0 incorpora sexo femenino, albúmina sérica y tope de creatinina en 3.0 mg/dL, reduciendo la inequidad de acceso hacia las mujeres en lista de espera.",
                    "Los criterios de Milán (lesión única <=5 cm o hasta 3 lesiones <=3 cm sin invasión vascular) continúan siendo la piedra angular oncológica del trasplante por CHC.",
                    "La técnica piggyback preserva la cava retrohepática y mantiene retorno venoso renal y cardíaco durante la fase anhepática, atenuando la inestabilidad hemodinámica.",
                    "El síndrome posreperfusión combina caída de PAM >30 % durante al menos un minuto en los primeros cinco minutos con hiperkalemia aguda y bradicardia.",
                    "A diferencia del hígado nativo, el árbol biliar del injerto trasplantado depende exclusivamente de la arteria hepática: su trombosis temprana es una urgencia de retrasplante.",
                    "En colangitis esclerosante primaria la reconstrucción biliar obligada es hepaticoyeyunoanastomosis en Y de Roux por el riesgo de estenosis difusas y neoplasia biliar.",
                ],
            },
            "guion": {
                "entrada": "Entramos al núcleo de la cirugía hepatobiliar de alta complejidad: los principios quirúrgicos del trasplante hepático. Revisaremos cómo seleccionar candidatos con MELD 3.0 y Milán, ejecutar la fase anhepática con técnica piggyback, manejar el síndrome posreperfusión y resolver la trombosis arterial temprana.",
                "puentes": [
                    "Iniciemos con la evaluación del candidato: qué cambió con MELD 3.0, cuándo aplicar Milán frente a UCSF y qué contraindicaciones son absolutas.",
                    "Repasemos la hepatectomía del receptor y por qué operar con presión venosa central baja y tromboelastografía evita hemorragias masivas.",
                    "Entremos a la fase anhepática comparando la preservación de cava con técnica piggyback frente al reemplazo clásico con bypass.",
                    "Veamos los cinco minutos críticos de la reperfusión: cómo prevenir y tratar de inmediato el síndrome posreperfusión e hiperkalemia.",
                    "Detengámonos en la ingeniería fina de las tres anastomosis: porta con factor de crecimiento, arteria hepática y vía biliar.",
                    "Cerremos con las dos grandes alarmas de las primeras semanas: no función primaria y trombosis temprana de la arteria hepática.",
                ],
                "cierre": "Un trasplante hepático exitoso exige anticipar cada minuto fisiológico: selecciona bien, preserva la cava cuando sea seguro, lava el injerto antes de abrir la porta y vigila obsesivamente la arteria hepática con Doppler.",
            },
            "tarjetas": [
                card("¿Qué variables nuevas incorporó MELD 3.0 respecto a MELD-Na para mejorar la equidad y precisión pronóstica?", "Agregó sexo femenino y albúmina sérica, limitó la creatinina a un tope de 3.0 mg/dL e incluyó términos de interacción bilirrubina-sodio y albúmina-creatinina."),
                card("¿Cuáles son los criterios de Milán clásicos para indicar trasplante hepático en carcinoma hepatocelular?", "Un tumor único <=5 cm o hasta tres tumores <=3 cm cada uno, sin invasión vascular macroscópica ni enfermedad extrahepática."),
                card("¿Qué parámetros definen los criterios ampliados UCSF para carcinoma hepatocelular seleccionado?", "Lesión única <=6.5 cm o hasta tres lesiones <=4.5 cm cada una con diámetro tumoral acumulado total <=8 cm, sin invasión macrovascular ni metástasis."),
                card("¿Cuál es la ventaja hemodinámica cardinal de la técnica piggyback frente al reemplazo clásico de cava en la fase anhepática?", "Preserva la vena cava inferior retrohepática manteniendo retorno venoso parcial desde riñones y extremidades inferiores, con menor hipotensión, transfusión y daño renal."),
                card("¿En qué escenarios quirúrgicos sigue prefiriéndose el reemplazo clásico de cava sobre la técnica piggyback?", "En síndrome de Budd-Chiari con cava estenótica o trombosada, tumores que invaden la cava retrohepática o dificultad técnica extrema para disecar el lóbulo caudado."),
                card("¿Cómo se define clásicamente el síndrome posreperfusión tras abrir la vena porta en el trasplante hepático?", "Caída de la presión arterial media >30 % durante al menos un minuto dentro de los primeros cinco minutos posteriores a la reperfusión del injerto."),
                card("¿Qué es el «factor de crecimiento» al confeccionar la anastomosis portal término-terminal en trasplante hepático?", "Dejar un lazo deliberadamente holgado en la sutura continua (sin fruncir al anudar) para permitir que la vena porta se expanda sin estenosis al restablecerse el flujo."),
                card("¿Qué recurso técnico resuelve una arteria hepática nativa inutilizable por ateromatosis severa o disección durante el implante?", "La colocación de un conducto arterial interpuesto (injerto ilíaco del donante) anastomosado directamente desde la aorta infrarrenal hasta la arteria del injerto."),
                card("¿Qué tipo de reconstrucción biliar es obligatoria en pacientes trasplantados por colangitis esclerosante primaria?", "Hepaticoyeyunoanastomosis en Y de Roux, porque el colédoco nativo enfermo conlleva alto riesgo de estenosis recurrentes y colangiocarcinoma."),
                card("¿Qué signos bioquímicos y clínicos definen la no función primaria del injerto hepático en las primeras 48–72 horas?", "Acidosis láctica ascendente, coagulopatía grave refractaria, hipoglucemia, elevación masiva de transaminasas, encefalopatía severa y falta de producción biliar con vasos permeables."),
                card("¿Por qué la trombosis temprana de la arteria hepática amenaza catastróficamente al árbol biliar del injerto trasplantado?", "Porque al perderse las colaterales hiliares en la procuración, los conductos biliares del injerto dependen de manera exclusiva del flujo arterial hepático."),
                card("¿En qué se diferencia una estenosis biliar anastomótica de una no anastomótica (colangiopatía isquémica) postrasplante?", "La anastomótica es única en la sutura y suele responder a dilatación/stent endoscópico; la no anastomótica produce estenosis intrahepáticas múltiples por isquemia o trombosis arterial y suele requerir retrasplante."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 54 años con cirrosis biliar primaria, ascitis refractaria, bilirrubina de 4.2 mg/dL, INR de 1.9, sodio de 130 mEq/L, creatinina de 1.4 mg/dL y albúmina de 2.3 g/dL es evaluada para trasplante. ¿Por qué MELD 3.0 mejora su priorización respecto al modelo previo?",
                    [
                        ("Porque incorpora el sexo femenino y la albúmina sérica además de interacciones, corrigiendo la subestimación de mortalidad previa", True, "Exacto: MELD 3.0 redujo la brecha histórica de mortalidad en lista de espera que afectaba especialmente a las mujeres."),
                        ("Porque elimina la creatinina y la bilirrubina de la ecuación", False, "MELD 3.0 conserva ambas variables, limitando la creatinina máxima a 3.0 mg/dL."),
                        ("Porque asigna automáticamente prioridad cero a toda enfermedad autoinmune", False, "No otorga código de urgencia nacional automático por etiología autoinmune."),
                        ("Porque utiliza únicamente el puntaje Child-Pugh y la presencia de várices", False, "Child-Pugh es una escala clínica distinta, no sustituye el cálculo matemático de MELD 3.0."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de los siguientes pacientes con carcinoma hepatocelular sobre cirrosis cumple estrictamente los criterios de Milán para trasplante hepático?",
                    [
                        ("Lesión única de 6.2 cm sin invasión vascular", False, "Excede los 5 cm de Milán; podría entrar en UCSF seleccionado."),
                        ("Cuatro lesiones de 2.0 cm cada una sin metástasis", False, "Milán admite máximo tres nódulos."),
                        ("Dos lesiones de 2.5 cm y 2.8 cm sin invasión vascular macroscópica ni enfermedad extrahepática", True, "Correcto: hasta tres lesiones <=3 cm sin invasión vascular ni diseminación extrahepática cumplen Milán."),
                        ("Lesión única de 3.5 cm con trombo tumoral en la vena porta principal", False, "La invasión vascular macroscópica excluye de los criterios de Milán."),
                    ],
                ),
                preg(
                    3,
                    "Durante la fase anhepática de un trasplante hepático con técnica piggyback, ¿qué estructura anatómica del receptor se preserva intacta?",
                    [
                        ("La vesícula biliar nativa para drenaje accesorio", False, "La vesícula nativa siempre se reseca junto con el hígado cirrótico."),
                        ("La vena cava inferior retrohepática", True, "Exacto: al conservarla con cavocavostomía se mantiene el retorno venoso parcial y mejora la estabilidad hemodinámica y renal."),
                        ("El lóbulo caudado completo con su arteria", False, "El hígado nativo incluido el caudado se extrae por completo ligando sus venas cortas."),
                        ("La vena porta intrahepática bifurcada", False, "La vena porta se secciona en el hilio para realizar la anastomosis término-terminal."),
                    ],
                ),
                preg(
                    4,
                    "En el instante de reperfundir un hígado trasplantado se presenta hipotensión de 60/35 mmHg por 2 minutos, bradicardia sinusal y elevación de potasio a 6.5 mEq/L. ¿Cuál es la primera intervención farmacológica cardioprotectora inmediata?",
                    [
                        ("Infusión rápida de potasio y restricción de calcio", False, "Agrava directamente la hiperkalemia con riesgo de paro cardíaco."),
                        ("Administrar un diurético tiazídico oral", False, "No tiene efecto en la emergencia hemodinámica aguda."),
                        ("Aplicar heparina no fraccionada en bolo alto", False, "Aumenta el riesgo de hemorragia sin revertir la arritmia por hiperkalemia ni la vasoplejía."),
                        ("Administrar cloruro de calcio IV junto con bolos bajos de epinefrina/vasopresor y manejo rápido del potasio", True, "Correcto: el calcio estabiliza la membrana miocárdica frente al potasio agudo mientras la epinefrina revierte la bradicardia e hipotensión."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál es la reconstrucción biliar de elección en un varón de 38 años trasplantado por colangitis esclerosante primaria?",
                    [
                        ("Coledococoledocostomía término-terminal dejando sonda en T a permanencia", False, "El colédoco nativo está enfermo y predispone a estenosis recurrentes y colangiocarcinoma."),
                        ("Hepaticoyeyunoanastomosis en Y de Roux", True, "Exacto: resecar el conducto biliar enfermo y reconstruir con Y de Roux es el estándar obligatorio en CEP."),
                        ("Drenaje biliar externo definitivo con sonda nasobiliar", False, "No constituye una reconstrucción definitiva aceptable."),
                        ("Anastomosis colédoco-duodenal lateral simple", False, "No elimina el riesgo de reflujo enterobiliar severo ni resuelve la enfermedad distal del colédoco."),
                    ],
                ),
                preg(
                    6,
                    "¿Qué detalle técnico en la sutura portal evita la estenosis posreperfusión al distenderse la vena porta con flujo completo?",
                    [
                        ("Dejar un lazo amplio («factor de crecimiento») al anudar la sutura continua término-terminal", True, "Correcto: previene el efecto en bolsa de tabaco cuando la porta recupera su calibre real tras el despinzado."),
                        ("Utilizar puntos muy apretados en bolsa de tabaco con sutura no reabsorbible gruesa", False, "Provoca estenosis fija y trombosis portal temprana."),
                        ("Resecar 4 cm de vena porta aunque quede tensión longitudinal", False, "La tensión favorece dehiscencia y trombosis."),
                        ("Colocar siempre un clip metálico en la cara posterior de la anastomosis", False, "Distorciona la luz venosa y obstruye el flujo portal."),
                    ],
                ),
                preg(
                    7,
                    "En el día 5 posoperatorio de un trasplante hepático, un paciente desarrolla fiebre, fuga biliar por el drenaje y transaminasas de 2,400 U/L. El Doppler demuestra ausencia de flujo arterial hepático. ¿Cuál es la implicación clínica?",
                    [
                        ("Hallazgo benigno esperable en la primera semana posoperatoria", False, "Nunca es normal perder el flujo arterial hepático."),
                        ("Se trata con esteroides en bolos por sospecha de rechazo celular", False, "Los esteroides no desobstruyen una trombosis arterial y agravan la sepsis biliar."),
                        ("Trombosis temprana de la arteria hepática: urgencia de revascularización/trombectomía o retrasplante antes de sepsis y necrosis biliar irreversible", True, "Correcto: sin arteria hepática, el árbol biliar trasplantado se necrosa rápidamente con alta mortalidad."),
                        ("Requiere exclusivamente colocar una prótesis biliar endoscópica y alta a domicilio", False, "Ignora la causa isquémica arterial potencialmente mortal."),
                    ],
                ),
                preg(
                    8,
                    "¿Qué cuadro define en las primeras 48 horas la no función primaria del injerto hepático una vez confirmada la permeabilidad vascular en Doppler?",
                    [
                        ("Elevación transitoria de AST a 350 U/L con INR de 1.3 y abundante bilis dorada", False, "Representa evolución esperada o disfunción leve reversible."),
                        ("Ascitis clara leve con buena glucemia y lactato normal", False, "No cumple criterios de falla catastrófica del injerto."),
                        ("Estenosis biliar aislada a los seis meses sin falla hepática", False, "Es una complicación biliar tardía, no no función primaria."),
                        ("Acidosis láctica ascendente, coagulopatía grave, hipoglucemia, encefalopatía progresiva y ausencia de producción biliar que exigen retrasplante superurgente", True, "Exacto: es la falla inmediata irreversible del injerto cuyo único rescate es el retrasplante urgente."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Trasplante hepático por CHC: anhepatia, reperfusión y trombosis arterial",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Presentan en comité a un paciente de 59 años con cirrosis, MELD 3.0 de 23 y dos nódulos de CHC de 2.4 y 2.7 cm sin invasión vascular ni metástasis. No tiene sepsis ni abuso activo de alcohol. ¿Cuál es la conducta en comité?",
                        "opciones": [
                            {"t": "Aprobar evaluación/enlistamiento para trasplante hepático ortotópico porque cumple criterios de Milán y MELD 3.0 >=15", "ok": True, "ir": "n2", "fb": "Correcto: reúne indicación funcional y oncológica óptima con excelente pronóstico postrasplante."},
                            {"t": "Rechazar definitivamente porque dos lesiones excluyen el trasplante", "ok": False, "ir": "n1", "fb": "Error: los criterios de Milán admiten hasta tres lesiones <=3 cm."},
                            {"t": "Operar únicamente con resección en cuña aunque tenga cirrosis descompensada", "ok": False, "ir": "n1", "fb": "Elevadísimo riesgo de falla hepática poshepatectomía y recurrencia en el hígado cirrótico."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante el implante se ejecuta técnica piggyback. Dos minutos después de reperfundir el injerto (lavado previo en UW), la PAM cae de 82 a 50 mmHg, aparece bradicardia y potasio arterial de 6.3 mEq/L. ¿Cuál es el manejo correcto?",
                        "opciones": [
                            {"t": "Suspender vasopresores y esperar que el hígado estabilice el potasio solo en 15 minutos", "ok": False, "ir": "n2", "fb": "Riesgo inminente de asistolia por hiperkalemia aguda y bajo gasto."},
                            {"t": "Reconocer síndrome posreperfusión: administrar cloruro de calcio IV, bolos pequeños de epinefrina/vasopresores y corregir hiperkalemia en coordinación con anestesia", "ok": True, "ir": "n3", "fb": "Excelente reacción: estabilizas membrana miocárdica y hemodinamia preservando la perfusión recién lograda."},
                            {"t": "Repinzar inmediatamente la vena porta por una hora sin soporte farmacológico", "ok": False, "ir": "n2", "fb": "Prolonga la congestión portal e isquemia caliente destruyendo el injerto."},
                        ],
                    },
                    "n3": {
                        "texto": "El día cuatro posoperatorio las transaminasas se disparan súbitamente de 210 a 2,150 U/L con fiebre y débito biliar por el drenaje. El Doppler reporta ausencia de flujo arterial hepático. ¿Cuál es tu decisión prioritaria?",
                        "opciones": [
                            {"t": "Iniciar pulsos de esteroides por presunto rechazo agudo celular", "ok": False, "ir": "n3", "fb": "Error grave que no rescata una arteria ocluida y dispara sepsis biliar."},
                            {"t": "Colocar drenaje percutáneo aislado y programar revisión ambulatoria en 3 semanas", "ok": False, "ir": "n3", "fb": "Inaceptable ante una trombosis arterial temprana potencialmente letal."},
                            {"t": "Confirmar trombosis temprana de arteria hepática (angio-TC si no demora), iniciar cobertura antibiótica y activar revascularización/trombectomía de rescate o lista superurgente para retrasplante", "ok": True, "ir": "fin", "fb": "Manejo sobresaliente R4: proteges la vida del paciente actuando antes de la necrosis biliar fulminante."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Integraste criterios MELD 3.0 y Milán, piggyback, manejo del síndrome posreperfusión y rescate urgente de la trombosis arterial hepática.",
                    },
                },
            },
            "guias": [
                {"nombre": "EASL Clinical Practice Guidelines on Liver Transplantation", "anio": 2024, "url": "https://doi.org/10.1016/j.jhep.2024.07.032"},
                {"nombre": "Kim WR et al. — MELD 3.0: The Model for End-Stage Liver Disease Updated for the Modern Era (Gastroenterology)", "anio": 2021, "url": "https://doi.org/10.1053/j.gastro.2021.08.050"},
                {"nombre": "EASL Clinical Practice Guidelines: Liver Transplantation (Baseline Reference)", "anio": 2016, "url": "https://doi.org/10.1016/j.jhep.2015.10.006"},
                {"nombre": "AASLD — Practice Guidance Updates & OPTN Transition to MELD 3.0", "anio": 2023, "url": "https://doi.org/10.1097/HEP.0000000000000004"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b3-inmunosupresion-urgencias-trasplantado",
            "numero": 4,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Inmunosupresión y complicaciones quirúrgicas en el paciente trasplantado",
            "subtitulo": "Inducción y mantenimiento, inhibidores de calcineurina y mTOR, interacciones CYP3A4, abdomen agudo enmascarado, CMV, obstrucción, PTLD y regla de coordinación",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Esquemas de inducción/mantenimiento, dehiscencia por mTOR, interacciones CYP3A4, abdomen agudo sin peritonismo, perforación/CMV/PTLD/colecistitis alitiásica y sepsis oportunista",
            "preguntaInicial": "Un hombre de 52 años trasplantado renal hace cuatro meses recibe tacrolimus, micofenolato y prednisona; consulta por dolor abdominal difuso leve sin fiebre ni rebote, con diarrea y elevación de creatinina tras recibir claritromicina por bronquitis: ¿qué dos riesgos inmediatos coexisten, qué estudio solicitas y puedes suspenderle el tacrolimus por tu cuenta?",
            "resumen": {
                "intro": "Cada vez con mayor frecuencia el cirujano general de guardia recibe pacientes con trasplante previo de órgano sólido por cuadros abdominales agudos, trauma o cirugía electiva intercurrente. Comprender los fármacos inmunosupresores, sus efectos directos sobre la cicatrización y el metabolismo hepático, y la manera en que atenúan la respuesta inflamatoria evita retrasos mortales en el diagnóstico. Tan importante como operar a tiempo una perforación enmascarada es respetar la regla de nunca suspender la inmunosupresión sin coordinar estrechamente con el equipo de trasplante.",
                "secciones": [
                    {
                        "titulo": "Esquemas de inducción y mantenimiento inmunosupresor",
                        "rotulos": [
                            "Inducción depletante vs no depletante",
                            "Inhibidores de calcineurina (CNI)",
                            "Antimetabolitos y esteroides",
                            "Perfil de toxicidad quirúrgica",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b3-svg-urgencias-trasplantado",
                            "Mapa integrado de inmunosupresión, riesgo de inhibidores mTOR, interacciones CYP3A4, abdomen agudo enmascarado y sepsis oportunista.",
                        ),
                        "puntos": [
                            "La fase de inducción utiliza anticuerpos potentes alrededor del implante para bloquear el rechazo agudo temprano: basiliximab (anticuerpo monoclonal anti-CD25, no depletante) se emplea en pacientes de riesgo inmunológico estándar con bajo riesgo infeccioso; la timoglobulina (inmunoglobulina antitimocítica de conejo, depletante de linfocitos T) se reserva para alto riesgo inmunológico, retrasplante o retraso en el inicio de inhibidores de calcineurina.",
                            "La piedra angular del mantenimiento crónico son los inhibidores de calcineurina: tacrolimus (preferido en la mayoría de los esquemas actuales) y ciclosporina. Inhiben la activación de la interleucina 2 en linfocitos T. Exigen monitoreo estricto de niveles valle en sangre total por su estrecho margen terapéutico y producen nefrotoxicidad, neurotoxicidad (temblor, síndrome de encefalopatía posterior reversible), hiperkalemia, hipertensión y diabetes postrasplante.",
                            "El esquema triple estándar añade un antimetabolito —micofenolato de mofetilo o ácido micofenólico con cubierta entérica (rara vez azatioprina)— cuyos efectos secundarios gastrointestinales más frecuentes incluyen diarrea, gastritis y úlceras mucosas, además de leucopenia y trombocitopenia que pueden dificultar la defensa frente a sepsis quirúrgica y mimetizar infección por citomegalovirus.",
                            "Los corticosteroides (metilprednisolona inicial y prednisona en descenso progresivo) suprimen citocinas proinflamatorias y migración leucocitaria. Desde el punto de vista quirúrgico retrasan la cicatrización, adelgazan la pared visceral aumentando perforación colónica y dehiscencia anastomótica, predisponen a sangrado digestivo, favorecen hiperglucemia posoperatoria y exigen considerar dosis de estrés perioperatoria en pacientes crónicos por supresión del eje hipotálamo-hipófisis-suprarrenal.",
                        ],
                    },
                    {
                        "titulo": "Inhibidores mTOR e interacciones farmacológicas críticas CYP3A4",
                        "rotulos": [
                            "Sirolimus/everolimus y heridas",
                            "Inhibidores potentes de CYP3A4",
                            "Inductores que precipitan rechazo",
                            "Nefrotoxicidad aditiva en guardia",
                        ],
                        "puntos": [
                            "Los inhibidores de la diana de rapamicina en mamíferos (mTOR), sirolimus y everolimus, ofrecen ventaja antineoplásica (menor incidencia de tumores cutáneos y recurrencia de hepatocarcinoma) y menor nefrotoxicidad crónica, pero bloquean directamente la proliferación de fibroblastos, la angiogénesis y la epitelización. Su inicio inmediato tras cirugía se asocia a tasas elevadas de dehiscencia fascial, infección de herida, linfocele, hernia incisional y trombosis arterial hepática temprana; por ello suelen evitarse o diferirse en las primeras semanas posoperatorias hasta confirmar cicatrización firme.",
                            "Tanto tacrolimus como ciclosporina y los inhibidores mTOR se metabolizan principalmente por el citocromo hepático CYP3A4 y la glicoproteína P intestinal. Los inhibidores potentes de CYP3A4 —macrólidos (claritromicina, eritromicina), antifúngicos azólicos (fluconazol, voriconazol, posaconazol), bloqueadores de calcio no dihidropiridínicos (diltiazem, verapamilo) y jugo de toronja— disparan bruscamente sus niveles séricos causando toxicidad renal, neurológica o sobreinmunosupresión.",
                            "Por el contrario, los inductores potentes de CYP3A4 —rifampicina, fenitoína, carbamazepina, fenobarbital e hierba de San Juan— aceleran la depuración del inmunosupresor, derrumban sus niveles valle en días y pueden desencadenar un episodio grave de rechazo agudo del injerto si no se anticipa el ajuste dosis-guiado por niveles.",
                            "En el paciente trasplantado ingresado por urgencia quirúrgica deben evitarse antiinflamatorios no esteroideos, aminoglucósidos y medios de contraste innecesarios por nefrotoxicidad sinérgica con inhibidores de calcineurina. Cuando se requiere un antibiótico seguro con perfil similar a macrólidos se prefiere azitromicina (menor inhibición CYP3A4) o esquemas ajustados con niveles diarios de tacrolimus.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente trasplantada hepática requiere inicio de voriconazol por aspergilosis pulmonar invasiva mientras toma tacrolimus 3 mg cada 12 horas. ¿Qué impacto farmacocinético prevés y qué ajuste exige?",
                            "respuesta": "El voriconazol es un inhibidor muy potente de CYP3A4 que puede triplicar o quintuplicar los niveles valle de tacrolimus provocando nefrotoxicidad aguda y neurotoxicidad. Requiere reducción empírica sustancial de la dosis (habitualmente a un tercio o más según protocolo de trasplante) y monitoreo diario estrecho de niveles valle.",
                        },
                    },
                    {
                        "titulo": "Presentación enmascarada del abdomen agudo y regla de coordinación",
                        "rotulos": [
                            "Signos peritoneales atenuados",
                            "Bajo umbral para TC temprana",
                            "Nunca suspender inmunosupresión",
                            "Conversión perioperatoria segura",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-inmunocomprometido-trasplante",
                            "Evaluación integral del huésped trasplantado inmunocomprometido: riesgo infeccioso escalonado, atenuación clínica y soporte multidisciplinario.",
                        ),
                        "puntos": [
                            "En el paciente trasplantado que recibe esteroides e inhibidores de calcineurina, el abdomen agudo rara vez se presenta con el clásico vientre en tabla, fiebre alta o leucocitosis marcada. La inmunosupresión apaga la respuesta pirógena, bloquea la migración de neutrófilos y atenúa el dolor parietal; por ello una molestia abdominal vaga, taquicardia inexplicable o acidosis láctica leve pueden ocultar una perforación fecal libre.",
                            "La conducta segura exige un umbral muy bajo para solicitar estudios de imagen axial tempranos: tomografía computarizada de abdomen y pelvis con contraste oral e intravenoso (o sin contraste si hay lesión renal severa, evaluando neumoperitoneo, líquido libre, neumatosis, espesor intestinal, abscesos o hernias internas). Un examen físico «blando» jamás debe tranquilizar ni diferir la imagen.",
                            "Regla inviolable de manejo quirúrgico: nunca suspender ni modificar arbitrariamente la inmunosupresión basal sin comunicación directa con el equipo de trasplante. Retirar los inhibidores de calcineurina o esteroides de forma unilateral puede detonar rechazo agudo fulminante y pérdida del injerto; en sepsis grave solo se reduce escalonadamente (por ejemplo, suspendiendo temporalmente micofenolato) bajo consenso multidisciplinario.",
                            "Durante el ayuno perioperatorio o íleo se asegura continuidad farmacológica evitando omisiones: los esteroides se convierten a dosis equivalentes de hidrocortisona o metilprednisolona intravenosa (valorando dosis de estrés ante choque o cirugía mayor en quienes reciben prednisona crónica ≥5–10 mg/día), y el tacrolimus puede administrarse por sonda nasogástrica, vía sublingual ajustada a menor dosis (evitando metabolismo de primer paso) o infusión intravenosa continua en unidades especializadas, manteniendo siempre el registro diario de niveles valle.",
                        ],
                    },
                    {
                        "titulo": "Perforación visceral, diverticulitis y enteritis por citomegalovirus",
                        "rotulos": [
                            "Diverticulitis y perforación colónica",
                            "Citomegalovirus digestivo",
                            "Reacción en cadena de la polimerasa",
                            "Ulceración y colitis asociada",
                        ],
                        "puntos": [
                            "La perforación gastrointestinal es la urgencia quirúrgica abdominal con mayor mortalidad en el trasplantado (15–30 %). La diverticulitis aguda complicada y la perforación colónica temprana ocurren con mayor frecuencia y presentan progresión más rápida a perforación libre por efecto de corticosteroides y estreñimiento posoperatorio. En perforación fecaloide o inestabilidad suele preferirse resección con colostomía de Hartmann evitando anastomosis de alto riesgo.",
                            "El citomegalovirus (CMV) representa la infección viral oportunista más trascendente entre el primer y sexto mes postrasplante (especialmente en pareja donante positivo/receptor negativo). En el tracto gastrointestinal causa esofagitis, gastritis erosiva, diarrea acuosa o sanguinolenta, úlceras colónicas profundas, sangrado masivo o perforación intestinal simulando enfermedad inflamatoria o colitis isquémica.",
                            "El diagnóstico integra carga viral cuantitativa en sangre mediante reacción en cadena de la polimerasa —que puede ser ocasionalmente negativa en enfermedad tisular localizada— más endoscopía con biopsias profundas buscando inclusiones intranucleares citomegálicas en «ojo de búho» e inmunohistoquímica positiva. El tratamiento de elección es ganciclovir intravenoso (o valganciclovir oral en cuadros leves) más ajuste gradual de inmunosupresión con el equipo de trasplante.",
                            "Siempre deben descartarse también colitis por Clostridioides difficile (más severa y recurrente en trasplantados), úlceras pépticas perforadas favorecidas por esteroides y enterocolitis neutropénica cuando el antimetabolito o el ganciclovir inducen mielosupresión profunda.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un receptor renal de 51 años con serología donante positivo/receptor negativo para citomegalovirus suspendió valganciclovir profiláctico al segundo mes y acude en el cuarto mes con diarrea sanguinolenta, dolor abdominal bajo y fiebre de 38.0 °C. ¿Cuál es la secuencia diagnóstica y terapéutica correcta?",
                            "respuesta": "Solicitar simultáneamente toxina para Clostridioides difficile, carga viral de citomegalovirus por reacción en cadena de la polimerasa y colonoscopía con biopsias profundas buscando inclusiones en «ojo de búho» e inmunohistoquímica positiva; iniciar ganciclovir intravenoso y ajustar escalonadamente el antimetabolito en consenso con el equipo de trasplante.",
                        },
                    },
                    {
                        "titulo": "Obstrucción intestinal, colecistitis alitiásica y trastorno linfoproliferativo",
                        "rotulos": [
                            "Hernia interna en Y de Roux",
                            "PTLD asociado a Epstein-Barr",
                            "Colecistitis alitiásica aguda",
                            "Pancreatitis medicamentosa",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Disfunción endotelial, vasodilatación y falla microcirculatoria en sepsis grave del receptor trasplantado que obligan a control quirúrgico precoz del foco.",
                        ),
                        "puntos": [
                            "En la obstrucción intestinal del trasplantado deben considerarse adherencias, bridas poslaparotomía y, de manera particular en receptores de trasplante hepático con hepaticoyeyunoanastomosis en Y de Roux o trasplante pancreático, la hernia interna a través del defecto mesentérico. El signo de remolino en tomografía y el dolor desproporcionado obligan a exploración temprana antes de que sobrevenga necrosis intestinal.",
                            "La enfermedad linfoproliferativa postrasplante (PTLD) suele vincularse a infección o reactivación del virus de Epstein-Barr bajo inmunosupresión crónica intensa. Con frecuencia compromete intestino delgado o colon generando masas transmurales ulceradas que debutan en urgencias como obstrucción intestinal, invaginación en el adulto, hemorragia masiva o perforación tumoral. Su manejo exige biopsia diagnóstica, reducción escalonada de la inmunosupresión con el equipo de trasplante, rituximab en lesiones CD20 positivas o quimioterapia sistémica, reservando la resección quirúrgica para las complicaciones agudas.",
                            "La colecistitis aguda litiásica y alitiásica muestra mayor riesgo de gangrena, enfisema y perforación precoz en receptores renales, hepáticos y cardíacos, en especial con esquemas basados en ciclosporina o esteroides, por lo que no conviene prolongar el tratamiento antibiótico aislado sin resolver la vesícula. Cuando existe inestabilidad séptica o alto riesgo quirúrgico en un trasplantado muy enfermo, la colecistostomía percutánea guiada por imagen constituye un excelente puente de salvamento hasta estabilizar el entorno metabólico e inmunológico.",
                            "La pancreatitis aguda en este grupo requiere buscar etiologías farmacológicas (tacrolimus, azatioprina, esteroides, ácido micofenólico o sulfonamidas), infecciones virales oportunistas (CMV, varicela) e hipertrigliceridemia inducida por inhibidores mTOR o esteroides, además de la litiasis biliar convencional.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un receptor de trasplante hepático con Y de Roux biliar consulta tres años después por dolor abdominal difuso progresivo, vómito y lactato de 3.2 mmol/L; la TC muestra remolino mesentérico y edema de asas sin neumoperitoneo. ¿Qué urgencia sospechas y cuál es la conducta?",
                            "respuesta": "Hernia interna estrangulada a través de la brecha mesentérica de la Y de Roux. Exige exploración quirúrgica urgente (laparoscopía o laparotomía según distensión), reducción del asa, valoración estricta de viabilidad intestinal y cierre definitivo de la brecha mesentérica sin suspender inmunosupresión basal.",
                        },
                    },
                    {
                        "titulo": "Cronología de infecciones oportunistas, fúngicas y sepsis quirúrgica",
                        "rotulos": [
                            "Primer mes: nosocomial y donante",
                            "Meses 1–6: pico oportunista",
                            "Más de 6 meses: comunitarias",
                            "Control de foco y profilaxis",
                        ],
                        "puntos": [
                            "La evaluación infecciosa del trasplantado sigue la clásica línea temporal de riesgo: en el primer mes predominan infecciones asociadas a la cirugía, catéteres, herida, colecciones biliares o urinarias, neumonía nosocomial, Clostridioides difficile y patógenos bacterianos o fúngicos transmitidos inadvertidamente desde el donante. Entre el mes uno y el sexto se alcanza el pico máximo de inmunosupresión acumulada con riesgo de infecciones oportunistas graves.",
                            "En esa ventana intermedia destacan CMV, virus BK (nefropatía en riñón), Pneumocystis jirovecii, Nocardia, reactivación de Mycobacterium tuberculosis y hongos invasores como Candida (abscesos intraabdominales, peritonitis terciaria) y Aspergillus (pulmonar y diseminado). Después del sexto mes, si la función del injerto es estable con dosis bajas de mantenimiento, predominan infecciones comunitarias junto a complicaciones virales tardías, abscesos crónicos o PTLD.",
                            "La profilaxis habitual durante los primeros meses reduce dramáticamente estos cuadros: trimetoprim-sulfametoxazol contra Pneumocystis y Nocardia, valganciclovir o estrategia anticipada guiada por reacción en cadena de la polimerasa contra CMV, y profilaxis antifúngica dirigida en trasplante hepático de alto riesgo, sangrado masivo o retrasplante. Revisar si el paciente interrumpió la profilaxis o presentó rechazo reciente orienta inmediatamente la cobertura empírica.",
                            "Ante sepsis abdominal grave se aplican reanimación hemodinámica temprana con cristaloides balanceados, cultivos múltiples antes de antibióticos (hemocultivos, líquido peritoneal, orina), cobertura empírica de amplio espectro incluyendo antifúngico cuando hay perforación alta, peritonitis fecaloide recurrente o terapia previa prolongada, y control quirúrgico agresivo y precoz del foco (resección sin anastomosis de alto riesgo o abdomen abierto si la estabilidad no lo permite), vigilando siempre interacciones CYP3A4.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Farmacología quirúrgica clave e interacciones del paciente trasplantado",
                    "columnas": ["Clase / fármaco", "Riesgo quirúrgico directo", "Interacción crítica CYP3A4", "Conducta perioperatoria"],
                    "filas": [
                        ["Tacrolimus / ciclosporina", "Nefrotoxicidad, HTA, neurotoxicidad, DM", "Aumentan con macrólidos/azoles; bajan con rifampicina", "Niveles valle diarios; evitar AINE; no suspender sin equipo"],
                        ["Sirolimus / everolimus (mTOR)", "Dehiscencia fascial, linfocele, trombosis inicial", "Mismo metabolismo CYP3A4 que los CNI", "Evitar en posoperatorio inmediato de heridas o cirugía vascular"],
                        ["Micofenolato", "Diarrea, úlceras GI, leucopenia, trombocitopenia", "Menor absorción con antiácidos o colestiramina", "En sepsis severa reducir/pausar solo bajo consenso"],
                        ["Esteroides (prednisona)", "Enmascaran peritonismo, perforación, hiperglucemia", "Riesgo de insuficiencia suprarrenal al suspender", "Convertir a equivalente IV; considerar dosis de estrés"],
                    ],
                },
                "banderas_rojas": [
                    "Descartar perforación gastrointestinal o peritonitis grave solo porque el paciente trasplantado no presenta fiebre, leucocitosis ni signo de rebote.",
                    "Suspender unilateralmente el tacrolimus o la prednisona en la guardia sin coordinar con el equipo de trasplante, precipitando rechazo agudo o crisis suprarrenal.",
                    "Iniciar claritromicina, eritromicina o antifúngicos azólicos en un receptor con tacrolimus sin reducir dosis ni vigilar niveles valle diarios.",
                    "Utilizar inhibidores mTOR (sirolimus o everolimus) desde el primer día posoperatorio tras un trasplante hepático o laparotomía compleja con malla.",
                    "Atribuir diarrea persistente o sangrado colónico únicamente al micofenolato sin descartar colitis por CMV (biopsia más carga viral) y Clostridioides difficile.",
                ],
                "perlas": [
                    "Los esteroides atenúan fiebre y peritonismo: en el paciente trasplantado con dolor abdominal vago debe mantenerse un umbral muy bajo para solicitar TC temprana.",
                    "Nunca se suspende ni ajusta de manera unilateral la inmunosupresión basal en urgencias; toda modificación se coordina con el equipo de trasplante.",
                    "Macrólidos clásicos y azoles inhiben CYP3A4 disparando los niveles de tacrolimus; rifampicina, fenitoína y carbamazepina los derrumban causando rechazo.",
                    "Los inhibidores mTOR (sirolimus y everolimus) frenan la cicatrización y elevan dehiscencia fascial, linfocele y trombosis arterial temprana si se inician precozmente.",
                    "Una masa intestinal que obstruye o se perfora en un trasplantado crónico obliga a considerar enfermedad linfoproliferativa postrasplante (PTLD) asociada a virus de Epstein-Barr.",
                    "En perforación digestiva grave por diverticulitis o isquemia en un paciente inmunocomprometido suele preferirse resección con estoma derivativo sobre anastomosis primaria riesgosa.",
                ],
            },
            "guion": {
                "entrada": "En el cuarto tema nos ponemos el uniforme de guardia general: cómo manejar la inmunosupresión y las urgencias abdominales en el paciente que ya recibió un trasplante. Revisaremos qué fármacos toma, cómo el CYP3A4 puede intoxicarlo en días y por qué un abdomen blando no descarta una perforación fecal.",
                "puentes": [
                    "Comencemos por los esquemas de inducción y mantenimiento para entender qué defensa está apagada en cada paciente.",
                    "Repasemos dos trampas farmacológicas quirúrgicas: la dehiscencia por inhibidores mTOR y las interacciones explosivas de CYP3A4.",
                    "Exploremos la semiología enmascarada del abdomen agudo y la regla cardinal de nunca suspender inmunosupresión sin el equipo de trasplante.",
                    "Veamos la urgencia más letal: perforación colónica por diverticulitis y úlceras intestinales por citomegalovirus.",
                    "Analicemos obstrucción por hernia interna en Y de Roux, masas intestinales por PTLD y colecistitis alitiásica.",
                    "Concluyamos integrando el calendario temporal de infecciones oportunistas y la estrategia de control precoz del foco séptico.",
                ],
                "cierre": "Cuando operes o evalúes a un receptor de trasplante recuerda tres mandamientos: desconfía de un abdomen aparentemente tranquilo, revisa cada interacción CYP3A4 antes de recetar y trabaja siempre hombro a hombro con su equipo de trasplante.",
            },
            "tarjetas": [
                card("¿Qué diferencia farmacológica existe entre basiliximab y timoglobulina en la inducción del trasplante abdominal?", "Basiliximab es un anticuerpo monoclonal anti-CD25 no depletante usado en riesgo estándar; timoglobulina es una inmunoglobulina policlonal antitimocítica depletante de linfocitos T usada en alto riesgo inmunológico."),
                card("¿Por qué suelen evitarse sirolimus y everolimus (inhibidores mTOR) en las primeras semanas después de un trasplante o laparotomía compleja?", "Porque inhiben la proliferación de fibroblastos y la angiogénesis, aumentando dehiscencia fascial, infección de herida, linfocele, hernia incisional y trombosis arterial temprana."),
                card("¿Qué efecto producen claritromicina y los antifúngicos azólicos sobre los niveles sanguíneos de tacrolimus y por qué mecanismo?", "Elevan bruscamente los niveles valle de tacrolimus (nefrotoxicidad y neurotoxicidad grave) por inhibición potente del citocromo hepático CYP3A4 y la glicoproteína P."),
                card("¿Qué grupo de medicamentos puede derrumbar los niveles de tacrolimus y desencadenar rechazo agudo del injerto por inducción de CYP3A4?", "Rifampicina, anticonvulsivos inductores (fenitoína, carbamazepina, fenobarbital) y hierba de San Juan."),
                card("¿Por qué la exploración física abdominal resulta frecuentemente engañosa en el paciente trasplantado con perforación visceral?", "Porque los esteroides y la inmunosupresión inhiben la respuesta pirógena, la migración neutrofílica y el dolor parietal, ocultando fiebre, leucocitosis y signo de rebote."),
                card("¿Cuál es la regla de oro respecto al manejo de la inmunosupresión basal cuando un paciente trasplantado ingresa por urgencia quirúrgica?", "Nunca suspender ni alterar arbitrariamente los inmunosupresores sin coordinar directamente con el equipo de trasplante, evitando rechazo agudo fulminante o insuficiencia suprarrenal."),
                card("¿Cómo se diagnostica con máxima certeza la enfermedad gastrointestinal invasiva por citomegalovirus (CMV) en el receptor trasplantado?", "Mediante carga viral cuantitativa en sangre por reacción en cadena de la polimerasa combinada con biopsia endoscópica profunda que muestre inclusiones en «ojo de búho» o inmunohistoquímica positiva."),
                card("¿Qué ventana temporal postrasplante concentra el pico máximo de infecciones oportunistas como CMV, Pneumocystis jirovecii, Aspergillus y Nocardia?", "Entre el primer y el sexto mes postrasplante, periodo en que la intensidad acumulada de la inmunosupresión es mayor."),
                card("¿Qué virus se asocia clásicamente al desarrollo de enfermedad linfoproliferativa postrasplante (PTLD) que puede debutar como obstrucción o perforación intestinal?", "El virus de Epstein-Barr, que induce proliferación linfoide descontrolada bajo supresión prolongada de linfocitos T."),
                card("¿Qué causa anatómica especial de obstrucción intestinal debes buscar en un receptor de trasplante hepático con reconstrucción biliar en Y de Roux?", "Una hernia interna a través de la brecha mesentérica de la Y de Roux, sugerida por el signo del remolino en tomografía computarizada."),
                card("¿Qué opción terapéutica de rescate es ideal ante colecistitis aguda alitiásica en un paciente trasplantado séptico de altísimo riesgo quirúrgico?", "Colecistostomía percutánea guiada por ultrasonido o tomografía más cobertura antimicrobiana amplia como puente de estabilización."),
                card("¿Qué profilaxis farmacológica rutinaria reduce el riesgo de Pneumocystis jirovecii y Nocardia durante los primeros meses tras un trasplante de órgano sólido?", "Trimetoprim-sulfametoxazol en dosis profiláctica (junto a vigilancia o profilaxis con valganciclovir para citomegalovirus)."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un paciente trasplantado renal de 49 años recibe tacrolimus, micofenolato y prednisona. Cinco días después de iniciar claritromicina en otro consultorio acude por temblor fino, cefalea y creatinina que subió de 1.1 a 2.9 mg/dL. ¿Cuál es la causa más probable?",
                    [
                        ("Toxicidad aguda por tacrolimus secundaria a inhibición de CYP3A4 por claritromicina", True, "Exacto: los macrólidos potentes elevan bruscamente los niveles valle de tacrolimus provocando nefro y neurotoxicidad."),
                        ("Rechazo agudo hiperagudo inducido por inducción enzimática", False, "La claritromicina es inhibidor, no inductor, de CYP3A4."),
                        ("Deficiencia súbita de vitamina B12 por micofenolato", False, "No produce esta elevación aguda de creatinina y temblor en cinco días."),
                        ("Síndrome de lisis tumoral aguda por PTLD", False, "Sin masas ni hiperfosfatemia/hiperuricemia, la secuencia temporal apunta claramente a interacción medicamentosa."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 61 años con trasplante hepático hace ocho meses (toma prednisona y tacrolimus) ingresa con dolor abdominal difuso moderado, náusea y taquicardia de 112 lpm. Está afebril, sin rebote franco y con leucocitos de 9,800/µL. ¿Cuál es el paso diagnóstico más seguro?",
                    [
                        ("Darla de alta con antiespasmódicos porque no tiene fiebre ni peritonismo", False, "Los esteroides apagan los signos clásicos; el alta sin imagen es un error potencialmente mortal."),
                        ("Realizar tomografía computarizada abdominal temprana con contraste (según función renal) por sospecha de urgencia visceral enmascarada", True, "Correcto: el umbral de imagen axial debe ser muy bajo en pacientes trasplantados con dolor y taquicardia."),
                        ("Suspender de inmediato tacrolimus y prednisona y observar 48 horas", False, "Nunca se suspende la inmunosupresión a solas ni se observa a ciegas."),
                        ("Indicar dieta rica en fibra y colonoscopía en un mes", False, "Podría retrasar o perforar una diverticulitis aguda complicada."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes agentes inmunosupresores conlleva mayor riesgo directo de dehiscencia fascial, linfocele y trombosis arterial temprana cuando se inicia inmediatamente tras la cirugía?",
                    [
                        ("Basiliximab", False, "No bloquea la proliferación fibroblástica ni eleva dehiscencia fascial."),
                        ("Hidrocortisona en dosis única de inducción", False, "Una dosis única no conlleva el riesgo específico de los mTOR sobre angiogénesis y fascia."),
                        ("Inhibidores mTOR (sirolimus o everolimus)", True, "Exacto: interfieren directamente en vías celulares de cicatrización, epitelización y remodelación vascular."),
                        ("Valganciclovir profiláctico", False, "Es un antiviral cuyo principal riesgo es neutropenia, no dehiscencia fascial."),
                    ],
                ),
                preg(
                    4,
                    "¿En qué momento de la línea temporal postrasplante alcanzan su pico máximo infecciones oportunistas como citomegalovirus, Pneumocystis jirovecii y Aspergillus?",
                    [
                        ("Durante las primeras 24 horas en quirófano", False, "En esa fase predominan eventos técnicos o patógenos nosocomiales/del donante."),
                        ("Entre los años 5 y 10 con monoterapia en dosis mínima", False, "En esa etapa tardía predominan infecciones comunitarias y neoplasias."),
                        ("Exclusivamente en donantes vivos relacionados antes del implante", False, "El riesgo depende de la inmunosupresión acumulada del receptor."),
                        ("Entre el primer y el sexto mes postrasplante", True, "Correcto: es la ventana de máxima supresión inmunológica acumulada antes del descenso a dosis de mantenimiento crónico."),
                    ],
                ),
                preg(
                    5,
                    "Un receptor renal de 56 años presenta diarrea sanguinolenta refractaria al tercer mes postrasplante. La colonoscopía muestra úlceras colónicas en sacabocados. ¿Qué prueba confirma mejor la colitis invasiva por citomegalovirus?",
                    [
                        ("Biopsia endoscópica profunda con hallazgo de inclusiones en «ojo de búho» / inmunohistoquímica más carga viral por reacción en cadena de la polimerasa", True, "Correcto: en enfermedad tisular digestiva la carga sérica puede ser ocasionalmente negativa, por lo que la biopsia dirigida es esencial."),
                        ("Coproparasitoscópico seriado aislado", False, "No identifica inclusiones virales intracelulares por citomegalovirus."),
                        ("Radiografía simple de abdomen en decúbito", False, "Solo valora dilatación o gas libre, no etiología viral."),
                        ("Antígeno prostático específico y alfa-fetoproteína", False, "Son marcadores tumorales sin relación con CMV."),
                    ],
                ),
                preg(
                    6,
                    "Al evaluar a un paciente con trasplante renal que cursa con abdomen agudo y requiere ayuno de varios días por íleo, ¿cuál es la conducta correcta respecto a sus inmunosupresores?",
                    [
                        ("Suspender absolutamente todos durante una semana hasta que tolere dieta blanda", False, "Desencadena alto riesgo de rechazo agudo e insuficiencia suprarrenal."),
                        ("Mantener la inmunosupresión coordinando con el equipo de trasplante: convertir esteroides a vía IV y asegurar vía enteral/sublingual o IV para tacrolimus con niveles valle", True, "Exacto: evita períodos descubiertos y asegura protección frente al rechazo e insuficiencia suprarrenal."),
                        ("Duplicar la dosis de micofenolato oral pese al vómito", False, "Agrava intolerancia gástrica y riesgo infeccioso sin garantizar absorción."),
                        ("Sustituir tacrolimus por ibuprofeno intravenoso", False, "El ibuprofeno es nefrotóxico y no sustituye la inmunosupresión."),
                    ],
                ),
                preg(
                    7,
                    "Un hombre de 47 años con trasplante hepático hace cuatro años acude con obstrucción intestinal mecánica e invaginación ileocólica. La TC revela una masa transmural única y adenopatías mesentéricas. ¿Qué entidad específica del trasplantado debe descartarse prioritariamente?",
                    [
                        ("Colecistitis alitiásica simple", False, "No causa masas ileocólicas con invaginación."),
                        ("Apendicitis catarral no complicada", False, "No explica una masa ileocólica transmural y adenopatías."),
                        ("Enfermedad linfoproliferativa postrasplante (PTLD) asociada a virus de Epstein-Barr", True, "Exacto: el tracto gastrointestinal es uno de los sitios extraganglionares más frecuentes del PTLD en trasplantados."),
                        ("Hiperplasia nodular focal benigna de colon", False, "La hiperplasia nodular focal es una lesión hepática, no una masa obstructiva de colon."),
                    ],
                ),
                preg(
                    8,
                    "Un receptor de trasplante renal de 64 años con sepsis grave y neumoperitoneo libre en la TC tiene perforación fecaloide de colon sigmoides por diverticulitis en quirófano. ¿Qué estrategia quirúrgica ofrece mayor seguridad?",
                    [
                        ("Sutura primaria simple sin drenaje ni resección", False, "Altísima tasa de dehiscencia y mortalidad en colon perforado fecaloide bajo inmunosupresión."),
                        ("Dejar el colon intacto e iniciar solo antifúngico oral", False, "El control quirúrgico inmediato del foco es obligatorio."),
                        ("Anastomosis colorrectal primaria sin protección bajo sirolimus", False, "Combina tres factores máximos de fuga catastrófica: peritonitis fecaloide, esteroides e inhibidor mTOR."),
                        ("Resección de sigmoides con colostomía terminal de Hartmann y lavado peritoneal amplio", True, "Correcto: en paciente inmunocomprometido inestable con peritonitis fecaloide se prioriza control definitivo del foco evitando anastomosis de altísimo riesgo."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Abdomen agudo enmascarado y sepsis oportunista en receptor renal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un receptor renal de 58 años (3 meses postrasplante con tacrolimus, micofenolato y prednisona) acude por molestia difusa en fosa ilíaca izquierda de 24 h y taquicardia de 116 lpm. Está afebril, sin rebote franco y leucocitos de 9,200/µL. Recibió claritromicina hace 4 días. ¿Qué decides primero?",
                        "opciones": [
                            {"t": "Alta con dieta blanda y analgésico antiinflamatorio no esteroideo", "ok": False, "ir": "n1", "fb": "Triple error: omite la imagen, agrava el riñón con AINE e ignora la interacción con claritromicina."},
                            {"t": "Solicitar TC abdominal temprana, niveles valle de tacrolimus (interacción CYP3A4 con claritromicina), lactato, cultivos y avisar al equipo de trasplante", "ok": True, "ir": "n2", "fb": "Abordaje integral sobresaliente: reconoces tanto el abdomen agudo enmascarado como el riesgo farmacológico agudo."},
                            {"t": "Suspender de inmediato tacrolimus y prednisona sin avisar al servicio de trasplante", "ok": False, "ir": "n1", "fb": "Prohibido: precipita rechazo agudo e insuficiencia suprarrenal."},
                        ],
                    },
                    "n2": {
                        "texto": "El nivel de tacrolimus resulta tóxico (21 ng/mL) y la TC revela diverticulitis de sigmoides con aire libre y líquido fecaloide en pelvis. ¿Qué táctica quirúrgica eliges?",
                        "opciones": [
                            {"t": "Resección de sigmoides con colostomía terminal de Hartmann, lavado amplio, antibióticos IV (y antifúngico si hay alto riesgo) más ajuste consensuado de inmunosupresión", "ok": True, "ir": "n3", "fb": "Decisión de oro R4: controlas de raíz la sepsis sin arriesgar una anastomosis en peritonitis fecaloide inmunosuprimida."},
                            {"t": "Tratamiento conservador ambulatorio con metronidazol oral", "ok": False, "ir": "n2", "fb": "Fatal ante perforación fecaloide libre."},
                            {"t": "Resección con anastomosis primaria sin estoma e iniciar sirolimus inmediato", "ok": False, "ir": "n2", "fb": "Fórmula casi segura de dehiscencia catastrófica."},
                        ],
                    },
                    "n3": {
                        "texto": "En el día siete de terapia intensiva, ahora con íleo posoperatorio resuelto parcialmente, el paciente inicia diarrea acuosa con sangre oculta positiva. ¿Qué par de estudios priorizas antes de culpar solo al micofenolato?",
                        "opciones": [
                            {"t": "Solo suspender el tacrolimus por una semana", "ok": False, "ir": "n3", "fb": "No diagnostica la causa y pone en riesgo agudo el riñón."},
                            {"t": "Endoscopía de control en dos meses si persiste el sangrado", "ok": False, "ir": "n3", "fb": "Demora peligrosa ante colitis potencialmente perforante en el pico oportunista (mes 3)."},
                            {"t": "Toxina/reacción en cadena de la polimerasa para Clostridioides difficile y estudio para CMV (carga viral más biopsia endoscópica si persiste)", "ok": True, "ir": "fin", "fb": "Excelente criterio: en el tercer mes postrasplante con diarrea hemática siempre se descartan C. difficile y CMV antes de atribuirlo al antimetabolito."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Demostraste dominio completo sobre inmunosupresión, interacciones CYP3A4, perforación enmascarada y control infeccioso del receptor trasplantado.",
                    },
                },
            },
            "guias": [
                {"nombre": "Kotton CN et al. — Fourth International Consensus Guidelines on the Management of Cytomegalovirus in Solid-organ Transplantation", "anio": 2025, "url": "https://doi.org/10.1097/TP.0000000000005374"},
                {"nombre": "KDIGO Clinical Practice Guideline for the Care of Kidney Transplant Recipients", "anio": 2009, "url": "https://kdigo.org/guidelines/transplant-recipient/"},
                {"nombre": "EASL Clinical Practice Guidelines on Liver Transplantation", "anio": 2024, "url": "https://doi.org/10.1016/j.jhep.2024.07.032"},
                {"nombre": "Kotton CN et al. — Third International Consensus Guidelines on CMV in Solid-organ Transplantation", "anio": 2018, "url": "https://doi.org/10.1097/TP.0000000000002191"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b3-marco-legal-bioetico-cenatra",
            "numero": 5,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Marco legal y bioético de la donación y trasplante en México",
            "subtitulo": "Ley General de Salud Título Decimocuarto, CENATRA y SIRNT, consentimiento tácito frente a expreso, asignación equitativa, tráfico de órganos y confidencialidad",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "LGS Título Decimocuarto y Reglamento, CENATRA y SIRNT, consentimiento tácito/expreso y prelación familiar, equidad ABO/HLA/MELD, delitos arts. 461–462 y LFPDPPP",
            "preguntaInicial": "Un familiar ofrece una fuerte suma económica para que su hermano con cirrosis salte la lista de espera o recibir el riñón de un extranjero no emparentado sin comité: ¿qué delitos específicos de la Ley General de Salud se configuran, qué penas conllevan y cómo opera la rectoría del CENATRA para proteger la transparencia y la equidad?",
            "resumen": {
                "intro": "Todo cirujano que participe en procuración o trasplante de órganos en México es custodio no solo de una técnica quirúrgica, sino de la confianza pública en un sistema basado en altruismo, justicia distributiva y estricta legalidad. Desconocer los alcances del Título Decimocuarto de la Ley General de Salud, el funcionamiento del Centro Nacional de Trasplantes, las reglas de consentimiento o la tipificación penal del comercio de órganos expone al médico y al hospital a responsabilidad penal severa y lesiona irremediablemente la equidad social.",
                "secciones": [
                    {
                        "titulo": "Marco jurídico mexicano: Ley General de Salud y Reglamento de Trasplantes",
                        "rotulos": [
                            "Título Decimocuarto de la LGS",
                            "Reglamento en Materia de Trasplantes",
                            "Licencias y comités internos",
                            "Separación estricta de equipos",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b3-svg-marco-legal-cenatra",
                            "Estructura jurídica y bioética de la donación y trasplante en México: LGS, CENATRA, consentimiento, equidad, delitos y protección de datos.",
                        ),
                        "puntos": [
                            "El marco legal rector de los trasplantes en México emana del Título Decimocuarto de la Ley General de Salud («Donación, trasplantes y pérdida de la vida», artículos 313 al 350) y del Reglamento de la Ley General de Salud en Materia de Trasplantes. Estos ordenamientos regulan de forma exclusiva la disposición de órganos, tejidos y células con fines terapéuticos, garantizando gratuidad, trazabilidad y prohibición de lucro.",
                            "Solo los establecimientos de salud que cuentan con licencia sanitaria vigente otorgada por la Comisión Federal para la Protección contra Riesgos Sanitarios pueden realizar extracción, preservación o trasplante de órganos. Cada institución debe operar un Comité Interno de Trasplantes y un Comité de Bioética encargados de verificar la elegibilidad clínica, los dictámenes de compatibilidad y el estricto apego normativo de cada procedimiento.",
                            "El cuerpo legal exige un coordinador hospitalario de donación debidamente capacitado y prohíbe conflictos de interés: el médico que diagnostica y certifica la muerte encefálica debe ser completamente independiente de los cirujanos que procurarán o implantarán los órganos. Esta separación salvaguarda la objetividad clínica y evita cualquier percepción de presión indebida hacia el paciente crítico.",
                            "La legislación prevé asimismo normas específicas para la disposición de órganos provenientes de donantes extranjeros o receptores extranjeros en territorio nacional, exigiendo residir legalmente o agotar las prioridades locales según lineamientos oficiales y autorización del Registro Nacional de Trasplantes. Ignorar estos requisitos deriva en responsabilidad administrativa, suspensión profesional y tipificación penal.",
                        ],
                    },
                    {
                        "titulo": "Rectoría del Centro Nacional de Trasplantes (CENATRA) y SIRNT",
                        "rotulos": [
                            "Atribuciones del CENATRA",
                            "Sistema Informático SIRNT",
                            "Trazabilidad y auditoría nacional",
                            "Registro de donador voluntario",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Articulación institucional del marco legal sanitario en México, responsabilidad profesional y vigilancia de comités hospitalarios y autoridades regulatorias.",
                        ),
                        "puntos": [
                            "El Centro Nacional de Trasplantes (CENATRA) es el órgano desconcentrado de la Secretaría de Salud encargado de ejercer la rectoría nacional en materia de donación y trasplantes. Coordina políticas públicas, emite guías y lineamientos técnicos, capacita a coordinadores hospitalarios, supervisa centros estatales y promueve la cultura altruista de donación en toda la República.",
                            "La herramienta operativa medular es el Registro Nacional de Trasplantes, operado electrónicamente mediante el Sistema Informático del Registro Nacional de Trasplantes (SIRNT), al cual únicamente accede personal médico autorizado con credenciales institucionales. Todo receptor en espera, cada evento de procuración, la asignación de órganos y los resultados postrasplante deben registrarse de forma oportuna e íntegra.",
                            "Este sistema garantiza transparencia y trazabilidad de extremo a extremo: permite auditar en tiempo real por qué un órgano específico se asignó a determinado receptor, qué centros rechazaron previamente la oferta y cuál fue su desenlace. Alterar el orden electrónico, ocultar ofertas o implantar un órgano fuera del SIRNT constituye una falta gravísima sancionada penalmente.",
                            "En el ámbito ciudadano, CENATRA administra el trámite digital del consentimiento expreso de donación voluntaria post mortem (actualmente integrado mediante Llave MX), donde cualquier persona mayor de edad puede manifestar su voluntad y descargar su tarjeta de donador voluntario, lo cual facilita el diálogo respetuoso con la familia en caso de fallecimiento.",
                        ],
                    },
                    {
                        "titulo": "Tipos de consentimiento: expreso, tácito y prelación familiar",
                        "rotulos": [
                            "Definición de donación (art. 321)",
                            "Consentimiento expreso (arts. 322–323)",
                            "Consentimiento tácito (art. 324)",
                            "Orden estricto de prelación",
                        ],
                        "puntos": [
                            "El artículo 321 de la Ley General de Salud establece que la donación consiste en el consentimiento tácito o expreso de la persona para que, en vida o después de la muerte, su cuerpo o cualquiera de sus componentes sean utilizados para trasplantes. En ningún caso puede existir contraprestación económica, ya que el consentimiento siempre debe ser libre, altruista y revocable en todo momento.",
                            "Según los artículos 322 y 323, el consentimiento expreso debe constar por escrito, pudiendo ser amplio (todo el cuerpo) o limitado (órganos o tejidos específicos). La ley exige obligatoriamente consentimiento expreso en donación de órganos y tejidos en vida (por ejemplo, riñón o segmento hepático), así como en sangre y células progenitoras hematopoyéticas, además de la evaluación estricta de aptitud física y ausencia de coerción.",
                            "El consentimiento tácito (artículo 324) aplica únicamente después de la muerte cuando la persona no manifestó en vida su negativa escrita (en documento público, privado o registro oficial) para ser donante. Sin embargo, a diferencia de modelos duros de exclusión automática, la ley mexicana requiere indispensablemente obtener la anuencia de los familiares presentes para materializar la procuración.",
                            "El orden legal de prelación familiar para otorgar el consentimiento tras la muerte es estricto y sucesivo: primero el o la cónyuge, concubinario o concubina; en segundo lugar los descendientes (hijos); tercero los ascendientes (padres); cuarto los hermanos; y quinto el adoptado o adoptante. En donantes menores de edad se requiere siempre la autorización de quienes ejerzan patria potestad o representación legal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 42 años fallece por muerte encefálica sin haber dejado documento expreso de donación ni negativa previa. Están presentes su esposa (legalmente casada) y un hermano mayor que se opone tajantemente. ¿Qué dicta el orden de prelación del artículo 324?",
                            "respuesta": "El cónyuge ocupa el primer lugar en el orden legal de prelación, por encima de descendientes, ascendientes y hermanos; no obstante, desde la práctica bioética y hospitalaria se procura consenso familiar respetuoso evitando conflicto agudo o daño psicológico irreversible.",
                        },
                    },
                    {
                        "titulo": "Criterios éticos y técnicos de asignación equitativa de órganos",
                        "rotulos": [
                            "Justicia, utilidad y autonomía",
                            "Compatibilidad ABO y HLA",
                            "Urgencia nacional y gravedad",
                            "Transparencia sin favoritismos",
                        ],
                        "puntos": [
                            "La escasez crónica de órganos convierte la asignación en un dilema clásico de justicia distributiva. La bioética de los trasplantes armoniza cuatro ejes: justicia equitativa (no discriminar por nivel económico, sexo, etnia ni estatus social), utilidad clínica (asignar el injerto a quien obtendrá beneficio sustancial y supervivencia razonable), beneficencia/no maleficencia (proteger al donante vivo y receptor) y transparencia auditable.",
                            "Los criterios técnicos primarios son objetivos y verificables: en riñón predominan compatibilidad de grupo ABO, compatibilidad de antígenos leucocitarios humanos (HLA), grado de sensibilización inmunológica (anticuerpos reactivos en panel), prueba cruzada negativa, edad pediátrica y tiempo acumulado en lista de espera. En hígado dominan compatibilidad ABO, tamaño corporal donante-receptor y gravedad cuantificada por MELD o MELD 3.0.",
                            "El sistema contempla prioridades extraordinarias justificadas clínicamente, como la urgencia nacional (código cero) para pacientes con falla hepática fulminante aguda, no función primaria en las primeras horas postrasplante o estado anhepático, así como prioridad para receptores pediátricos cuyo desarrollo físico y neurológico depende del acceso oportuno a órganos compatibles.",
                            "Cualquier alteración de estas reglas —como adelantar un lugar por influencia política, pago adicional o vínculo personal— quebranta simultáneamente el principio de justicia distributiva y la ley federal. Ante dudas de asignación en un hospital, el Comité Interno de Trasplantes debe documentar por escrito los criterios objetivos utilizados y reportar íntegramente al SIRNT.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega una oferta de hígado cadavérico ABO compatible en un estado con dos pacientes compatibles: uno con cirrosis crónica compensada (MELD 3.0 de 19) con tres años en lista y otro con falla hepática aguda fulminante por intoxicación grave clasificado en urgencia nacional. ¿A quién se asigna y bajo qué principio ético?",
                            "respuesta": "Al paciente en urgencia nacional (código cero) por riesgo inminente de muerte en días sin trasplante. Los criterios clínicos de gravedad y urgencia prevalecen sobre el tiempo acumulado en lista hepática bajo los principios de utilidad, rescate vital y justicia distributiva documentados en el SIRNT.",
                        },
                    },
                    {
                        "titulo": "Prohibición absoluta y tipificación penal del tráfico y turismo de trasplantes",
                        "rotulos": [
                            "Artículo 461: traslado ilícito",
                            "Artículo 462: comercio de órganos",
                            "Receptor cómplice y extranjeros",
                            "Estambul 2018 y principios OMS",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-bioetica-futilidad-dilemas",
                            "Deliberación bioética estructurada ante dilemas complejos, coerción económica, autonomía y prevención del turismo y comercio de órganos.",
                        ),
                        "puntos": [
                            "La Ley General de Salud tipifica con severidad el traslado ilegal y el tráfico de órganos. El artículo 461 sanciona con 4 a 15 años de prisión y multa de 300 a 700 días (calculados actualmente en valor de Unidad de Medida y Actualización) a quien traslade o intente trasladar fuera del territorio nacional órganos, tejidos o componentes sin permiso de la Secretaría de Salud, añadiendo suspensión profesional hasta por 7 años.",
                            "El artículo 462 impone de 6 a 17 años de prisión y multa de 8,000 a 17,000 días (UMA) al que ilícitamente obtenga, conserve, utilice, prepare o suministre órganos, tejidos o cadáveres; al que comercie o simule actos jurídicos para su intermediación onerosa; y al que promueva, facilite o publicite la procuración ilegal de órganos o trasplantes fuera de la ley.",
                            "El mismo artículo 462 penaliza explícitamente al profesional que trasplante un órgano violando las preferencias y el orden de las bases de datos hospitalarias, estatales o nacionales; al receptor que consienta el implante conociendo su origen ilícito; y a quien realice un trasplante con donador o receptor extranjeros omitiendo los procedimientos legales establecidos (turismo de trasplantes irregular).",
                            "En el plano internacional, México alinea su marco con los Principios Rectores de la Organización Mundial de la Salud (resolución WHA63.22) y la Declaración de Estambul sobre Tráfico de Órganos y Turismo de Trasplantes (edición 2018). Ambos instrumentos instan a los países a alcanzar autosuficiencia nacional mediante donación altruista, prohibir el comercialismo del cuerpo humano y proteger a poblaciones vulnerables de la explotación económica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una pareja acude ofreciendo 200,000 pesos a un supuesto amigo no emparentado para donar un riñón en vida disfrazándolo como donación altruista ante el Comité Interno de Trasplantes. ¿Qué figura legal ocurre y qué pena prevé la ley mexicana?",
                            "respuesta": "Comercio mediante simulación jurídica para intermediación onerosa de órganos, tipificado en el artículo 462 de la Ley General de Salud. Conlleva pena de 6 a 17 años de prisión y multa de 8,000 a 17,000 días (UMA), alcanzando a intermediarios, donante pagado, receptor cómplice y personal sanitario implicado.",
                        },
                    },
                    {
                        "titulo": "Confidencialidad, protección de datos personales y cultura de integridad",
                        "rotulos": [
                            "Datos sensibles y LFPDPPP",
                            "Anonimato bilateral donante-receptor",
                            "Prevención de coerción y abuso",
                            "Dilemas éticos y denuncia",
                        ],
                        "puntos": [
                            "Toda información médica de un donante cadavérico, un donante vivo o un receptor constituye dato personal sensible sujeto al más alto nivel de secreto profesional y a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) en el sector privado, así como a la normativa equivalente de sujetos obligados en hospitales públicos. Su divulgación no autorizada viola derechos fundamentales.",
                            "Por regla ética y regulatoria se mantiene el anonimato bilateral entre la familia del donante cadavérico y el receptor del órgano. Revelar identidades en vida o en redes sociales expone a ambas partes a presiones emocionales, sentimientos de culpa, deudas morales desproporcionadas o intentos ulteriores de compensación económica encubierta que corrompen el carácter altruista.",
                            "En el caso de donación en vida no relacionada emocionalmente, los comités hospitalarios de bioética y trasplantes deben realizar entrevistas psicológicas independientes para descartar coerción familiar, subordinación laboral o transacción económica oculta, documentando un consentimiento informado verdaderamente libre que puede revocarse en privado hasta el último instante antes de la anestesia.",
                            "Cuando el residente o cirujano detecta ofrecimientos económicos, presión institucional para saltar listas o irregularidades en el diagnóstico de muerte encefálica, está obligado éticamente y legalmente a abstenerse de participar, notificar al Comité Interno de Trasplantes y escalar la denuncia ante la dirección médica, CENATRA o la autoridad ministerial competente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Mapa legal rápido de donación y trasplantes en México",
                    "columnas": ["Disposición / instrumento", "Ámbito regulado", "Requisito o principio esencial", "Sanción / efecto clave"],
                    "filas": [
                        ["LGS arts. 321–324", "Consentimiento de donación", "Expreso escrito en vida; tácito post mortem + familia", "Revocable; orden estricto de prelación"],
                        ["LGS arts. 343–344", "Muerte encefálica", "Clínica completa + EEG o estudio de flujo cerebral", "Equipo independiente del procurador"],
                        ["CENATRA / SIRNT", "Rectoría y lista de espera", "Inscripción obligatoria, trazabilidad y asignación", "Prohibido alterar turno u ocultar oferta"],
                        ["LGS art. 461", "Traslado ilícito al extranjero", "Sin permiso de la Secretaría de Salud", "4–15 años prisión + 300–700 días/UMA"],
                        ["LGS art. 462", "Comercio, simulación y turismo ilegal", "Incluye receptor cómplice y salto de lista", "6–17 años prisión + 8,000–17,000 días/UMA"],
                    ],
                },
                "banderas_rojas": [
                    "Permitir que el cirujano encargado de procurar o implantar el órgano sea el mismo médico que diagnostica y firma la muerte encefálica.",
                    "Aceptar una donación en vida basada en «consentimiento tácito» sin documento escrito expreso ni evaluación psicológica y de comité.",
                    "Omitir el registro de un paciente o de una oferta orgánica en el SIRNT o alterar el orden de prelación de la lista de espera por presión externa.",
                    "Facilitar la intermediación económica encubierta («compensación de gastos» excesiva o regalo patrimonial) entre donante vivo y receptor.",
                    "Divulgar en redes sociales, notas abiertas o prensa la identidad del donante cadavérico o del receptor violando confidencialidad y LFPDPPP.",
                ],
                "perlas": [
                    "En México el consentimiento tácito post mortem (artículo 324 LGS) no prescinde de la familia: exige siempre obtener la anuencia conforme al orden legal de prelación.",
                    "La donación de órganos o tejidos en vida requiere obligatoriamente consentimiento expreso por escrito (artículo 323 LGS) y evaluación libre de coerción.",
                    "El Centro Nacional de Trasplantes ejerce la rectoría nacional y asegura transparencia operativa mediante el Sistema Informático del Registro Nacional de Trasplantes (SIRNT).",
                    "El artículo 462 de la Ley General de Salud castiga con 6 a 17 años de prisión el comercio, la simulación jurídica, el salto en lista de espera y el turismo ilegal.",
                    "La Declaración de Estambul (2018) y la resolución WHA63.22 de la OMS prohíben el lucro con órganos y promueven la autosuficiencia nacional ética.",
                    "El anonimato bilateral entre familia del donante cadavérico y receptor protege la libertad del acto altruista y resguarda datos sensibles bajo la LFPDPPP.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 3 con el pilar que sostiene la legitimidad de todo trasplante en México: su marco legal y bioético. Revisaremos el Título Decimocuarto de la Ley General de Salud, el rol del CENATRA y el SIRNT, los tipos de consentimiento, la equidad en la asignación y la tipificación penal del tráfico de órganos.",
                "puentes": [
                    "Partamos del fundamento normativo: qué regulan la Ley General de Salud, el Reglamento de Trasplantes y por qué los equipos deben estar separados.",
                    "Conozcamos cómo el CENATRA y el Sistema Informático del Registro Nacional de Trasplantes garantizan trazabilidad en cada oferta.",
                    "Distingamos con precisión el consentimiento expreso en vida frente al consentimiento tácito post mortem y su orden familiar de prelación.",
                    "Analicemos los criterios bioéticos y técnicos que hacen justa la asignación sin favoritismos ni discrecionalidad.",
                    "Revisemos las penas severas de los artículos 461 y 462 para frenar el comercio, la simulación y el turismo de trasplantes.",
                    "Terminemos con el resguardo estricto de datos sensibles, el anonimato bilateral y el deber ético de denunciar irregularidades.",
                ],
                "cierre": "La excelencia técnica en trasplantes carece de valor sin integridad moral y legal: respeta la voluntad, asigna con transparencia en el SIRNT, protege los datos personales y rechaza de plano cualquier sombra de comercio de órganos.",
            },
            "tarjetas": [
                card("¿Qué título de la Ley General de Salud regula en México la donación, los trasplantes y la pérdida de la vida?", "El Título Decimocuarto («Donación, trasplantes y pérdida de la vida», artículos 313 al 350), complementado por su Reglamento en Materia de Trasplantes."),
                card("¿Qué regla de independencia ética y legal rige entre el equipo que certifica la muerte encefálica y el equipo procurador o trasplantador?", "Deben ser equipos médicos completamente independientes y sin conflicto de interés para garantizar objetividad absoluta en el diagnóstico de muerte."),
                card("¿Qué institución ejerce la rectoría nacional en donación y trasplantes en México y qué sistema electrónico usa para las listas de espera?", "El Centro Nacional de Trasplantes (CENATRA), que opera el Registro Nacional de Trasplantes mediante el sistema informático oficial SIRNT."),
                card("¿Cuál es la diferencia fundamental entre consentimiento expreso y consentimiento tácito según los artículos 322 a 324 de la LGS?", "El expreso consta por escrito y es obligatorio para donar en vida (amplio o limitado); el tácito aplica tras la muerte sin negativa previa, pero exige siempre autorización familiar."),
                card("¿Cuál es el orden estricto de prelación familiar del artículo 324 de la LGS para consentir la donación cadavérica tácita?", "1) Cónyuge o concubinario/a; 2) descendientes (hijos); 3) ascendientes (padres); 4) hermanos; 5) adoptado o adoptante."),
                card("¿Qué requisitos bioéticos obligan a entrevistar en privado y sin presión al donante vivo no relacionado antes del trasplante?", "Verificar gratuidad, ausencia de coerción familiar, laboral o económica, comprensión real de riesgos quirúrgicos y derecho absoluto a revocar su decisión en cualquier momento."),
                card("¿Qué criterios técnicos objetivos guían la asignación equitativa de un riñón y de un hígado en lista de espera?", "En riñón: ABO, compatibilidad HLA, sensibilización, prueba cruzada, edad pediátrica y antigüedad en lista. En hígado: ABO, tamaño corporal, urgencia nacional y puntaje MELD/MELD 3.0."),
                card("¿Qué sanción establece el artículo 461 de la Ley General de Salud para el traslado ilegal de órganos fuera del territorio nacional?", "De 4 a 15 años de prisión, multa de 300 a 700 días (valor UMA) y suspensión profesional hasta por 7 años si participa personal de salud."),
                card("¿Qué sanción fija el artículo 462 de la LGS para el comercio, la simulación jurídica, el salto en lista de espera y el turismo ilegal de trasplantes?", "De 6 a 17 años de prisión y multa de 8,000 a 17,000 días (valor UMA), penalizando incluso al receptor que consienta conociendo el origen ilícito."),
                card("¿Qué documentos internacionales prohíben universalmente el tráfico de órganos, el comercialismo y el turismo de trasplantes?", "La Declaración de Estambul (edición 2018) y los Principios Rectores de la Organización Mundial de la Salud aprobados en la resolución WHA63.22."),
                card("¿Por qué se preserva el anonimato bilateral entre la familia del donante cadavérico y el receptor en la práctica mexicana?", "Para proteger la privacidad de datos sensibles, prevenir sentimientos de culpa o dependencia emocional y evitar compensaciones económicas encubiertas que vulneren el altruismo."),
                card("¿Qué ordenamiento federal protege los datos personales sensibles de donantes y receptores en hospitales del sector privado en México?", "La Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP), además del deber ético y legal de secreto profesional médico."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En un hospital privado con licencia para trasplantes, el cirujano jefe del programa hepático se ofrece a firmar personalmente el certificado de muerte encefálica de un paciente en UCI para «ahorrar tiempo». ¿Qué dicta la normatividad mexicana y bioética?",
                    [
                        ("Es inaceptable: el diagnóstico de muerte encefálica debe realizarlo un equipo médico independiente del equipo de procuración y trasplante", True, "Exacto: separar ambos equipos elimina conflictos de interés y protege la confianza pública y legal."),
                        ("Está permitido siempre que el cirujano firme en presencia del anestesiólogo", False, "No subsana el conflicto de interés prohibido por la normativa."),
                        ("Solo está prohibido en menores de edad, pero permitido en adultos", False, "Aplica rigurosamente para todos los grupos de edad."),
                        ("Basta con que el hospital avise por teléfono a un familiar después de extraer", False, "Viola además las reglas de consentimiento informado y de certificación legal."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la situación jurídica de un ciudadano mexicano adulto que desea donar un riñón en vida a su hermano?",
                    [
                        ("Aplica el consentimiento tácito porque existe parentesco directo", False, "El consentimiento tácito jamás aplica para donación en vida."),
                        ("Solo requiere un mensaje verbal ante dos enfermeros el día de la cirugía", False, "La donación en vida exige documento formal por escrito y evaluación de comité."),
                        ("Se requiere obligatoriamente consentimiento expreso por escrito (artículo 323 LGS), evaluación médica/psicológica independiente y aprobación del Comité Interno", True, "Correcto: el artículo 323 establece que toda donación en vida requiere consentimiento expreso escrito, libre y gratuito."),
                        ("Debe pagar una cuota administrativa de cesión al hermano registrada ante notario", False, "Cualquier contraprestación onerosa invalida el altruismo y constituye delito."),
                    ],
                ),
                preg(
                    3,
                    "Un paciente fallece por muerte encefálica sin negativa previa registrada. Conforme al orden de prelación del artículo 324 de la Ley General de Salud, ¿quién ocupa el primer lugar para otorgar o negar el consentimiento familiar?",
                    [
                        ("El director médico del hospital", False, "La autoridad hospitalaria no sustituye a la familia en la prelación legal."),
                        ("El o la cónyuge, o el concubinario/concubina", True, "Exacto: el orden sucesivo es cónyuge/concubino, descendientes, ascendientes, hermanos y adoptado/adoptante."),
                        ("Los hermanos mayores sobre cualquier otro familiar", False, "Los hermanos ocupan el cuarto lugar en el orden de prelación."),
                        ("El amigo más cercano designado verbalmente", False, "No figura en el orden de prelación del artículo 324."),
                    ],
                ),
                preg(
                    4,
                    "¿Qué herramienta electrónica administrada bajo rectoría del CENATRA registra oficialmente las listas de espera, la asignación de órganos y la trazabilidad nacional en México?",
                    [
                        ("Un grupo privado de mensajería instantánea entre cirujanos", False, "Carece de seguridad, confidencialidad, legalidad y trazabilidad."),
                        ("El registro civil estatal municipal", False, "No gestiona listas de espera ni compatibilidad médica."),
                        ("Una libreta manuscrita exclusiva de cada hospital sin reporte federal", False, "Impide auditoría, equidad nacional y trazabilidad."),
                        ("El Sistema Informático del Registro Nacional de Trasplantes (SIRNT)", True, "Correcto: el SIRNT concentra listas de espera, asignaciones auditables y seguimiento oficial para personal autorizado."),
                    ],
                ),
                preg(
                    5,
                    "Un empresario ofrece un donativo cuantioso al hospital a cambio de que su familiar cirrótico pase del lugar 40 al primero en la lista de espera hepática. De consumarse el acto, ¿qué delito y sanción principal prevé la Ley General de Salud?",
                    [
                        ("Violación al orden de listas de espera e intermediación onerosa (artículo 462 LGS): 6 a 17 años de prisión y multa de 8,000 a 17,000 días/UMA", True, "Correcto: el artículo 462 penaliza expresamente tanto el comercio como trasplantar alterando las listas oficiales y al receptor cómplice."),
                        ("Solo una amonestación verbal del comité de bioética", False, "Es un delito penal grave federal, no una mera falta menor."),
                        ("Falta administrativa exclusiva sin consecuencias penales ni multa", False, "Conlleva prisión severa y multas muy elevadas."),
                        ("Infracción fiscal simple subsanable pagando impuestos por el donativo", False, "La compra o venta de prioridad orgánica está estrictamente prohibida y tipificada penalmente."),
                    ],
                ),
                preg(
                    6,
                    "¿Qué sanción contempla el artículo 461 de la Ley General de Salud para quien traslade o intente trasladar órganos humanos fuera de México sin permiso de la Secretaría de Salud?",
                    [
                        ("Suspensión de 30 días de la consulta privada únicamente", False, "La pena penal y profesional es mucho más severa."),
                        ("De 4 a 15 años de prisión, multa de 300 a 700 días/UMA y suspensión profesional hasta por 7 años si es personal de salud", True, "Exacto: el artículo 461 protege la soberanía sanitaria y frena la exportación ilícita de órganos y tejidos."),
                        ("De 1 a 3 meses de servicio comunitario sin antecedentes", False, "Totalmente falso respecto a las penas vigentes en la LGS."),
                        ("No existe sanción cuando el transporte ocurre por vía aérea privada", False, "El delito se configura independientemente del medio de traslado si falta autorización."),
                    ],
                ),
                preg(
                    7,
                    "¿Qué criterio internacional emitido en 2018 y respaldado por organizaciones médicas globales define y condena el turismo de trasplantes y el comercialismo de órganos?",
                    [
                        ("La Convención de Ginebra sobre navegación marítima", False, "No guarda relación con bioética de trasplantes."),
                        ("El Protocolo de Kioto sobre emisiones industriales", False, "Es un acuerdo ambiental ajeno al ámbito médico."),
                        ("La Declaración de Estambul sobre Tráfico de Órganos y Turismo de Trasplantes (edición 2018)", True, "Correcto: junto con la resolución WHA63.22 de la OMS, constituye el estándar ético global contra el tráfico y la explotación de donantes."),
                        ("La clasificación de Atlanta para pancreatitis aguda", False, "Es una clasificación clínica pancreática, no un tratado bioético."),
                    ],
                ),
                preg(
                    8,
                    "Una residente toma una fotografía del expediente y del rostro del receptor trasplantado y la publica en redes sociales comentando que el órgano provino de un donante específico famoso. ¿Qué principios y normas vulnera?",
                    [
                        ("Ninguno siempre que la foto no muestre la herida abierta", False, "Identificar a paciente y donante constituye una violación gravísima."),
                        ("Solo una regla de etiqueta hospitalaria interna sin respaldo legal", False, "Transgrede legislación federal de protección de datos y secreto profesional."),
                        ("Únicamente derechos de autor fotográfico", False, "El bien lesionado es la confidencialidad clínica y los datos personales sensibles."),
                        ("El secreto profesional, el anonimato bilateral donante-receptor y la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP)", True, "Exacto: divulgar identidades y datos de salud sensibles vulnera directamente la privacidad legal y ética de ambas familias."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Dilema legal en trasplante: simulación económica y presión en lista",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un receptor extranjero acude a tu hospital privado con un «amigo» local dispuesto a donarle un riñón en vida esta misma semana. Durante la entrevista en privado notas que el supuesto donante desconoce el nombre completo del receptor y admite en voz baja que le prometieron pagarle su hipoteca. ¿Qué haces?",
                        "opciones": [
                            {"t": "Detener de inmediato el protocolo, documentar hallazgos, informar al Comité Interno de Trasplantes y bioética y rechazar la cirugía por sospecha de comercio/simulación (art. 462 LGS)", "ok": True, "ir": "n2", "fb": "Integridad profesional ejemplar: frenas un delito tipificado en el artículo 462 de la LGS y una violación a la Declaración de Estambul."},
                            {"t": "Ignorar el comentario privado y proceder porque el donante ya firmó un papel ante notario", "ok": False, "ir": "n1", "fb": "Complicidad directa en simulación jurídica y comercio de órganos: 6 a 17 años de prisión."},
                            {"t": "Sugerirles que firmen un contrato de préstamo y operar fuera del SIRNT", "ok": False, "ir": "n1", "fb": "Agrava gravemente el ilícito al añadir evasión del registro nacional."},
                        ],
                    },
                    "n2": {
                        "texto": "Semanas después aparece un hígado cadavérico ABO O compatible. El director administrativo sugiere asignarlo a un conocido de alto perfil que ocupa el quinto lugar en MELD dentro del SIRNT, saltando al primero que tiene falla hepática aguda en urgencia nacional. ¿Cuál es tu respuesta?",
                        "opciones": [
                            {"t": "Aceptar para no generar conflicto laboral en el hospital privado", "ok": False, "ir": "n2", "fb": "Violación directa de la justicia distributiva y delito federal bajo el artículo 462 LGS."},
                            {"t": "Exigir respeto absoluto al orden oficial del SIRNT (urgencia nacional/MELD), negarte a participar en cualquier desvío y escalar al Comité Interno y CENATRA si persiste la presión", "ok": True, "ir": "n3", "fb": "Correcto: defiendes la legalidad, la transparencia auditable y la vida del paciente más grave."},
                            {"t": "Pedir que ambos pacientes compartan el órgano sin informar al SIRNT", "ok": False, "ir": "n2", "fb": "Un split hepático también requiere indicación técnica y registro oficial transparente en el SIRNT."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras completarse legítimamente el trasplante en el receptor más grave, un medio local solicita el nombre de la familia donante y del receptor para hacer un reportaje público. ¿Cuál es la postura legal y ética correcta?",
                        "opciones": [
                            {"t": "Entregar los nombres completos si prometen dar crédito al equipo quirúrgico", "ok": False, "ir": "n3", "fb": "Violación grave del secreto profesional y de la LFPDPPP."},
                            {"t": "Publicar solo el acta de defunción del donante tachando la dirección", "ok": False, "ir": "n3", "fb": "Sigue vulnerando datos sensibles e identidad del donante."},
                            {"t": "Rehusar divulgar identidades, resguardando el anonimato bilateral y los datos personales sensibles conforme al secreto médico y la LFPDPPP (pudiendo compartir solo cifras educativas anónimas)", "ok": True, "ir": "fin", "fb": "Actuación impecable: promueves la cultura de donación respetando plenamente la dignidad, la privacidad y la ley."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 3 de Cirugía General R4 completado con excelencia. Dominaste la procuración y preservación orgánica, el trasplante renal y hepático, el manejo quirúrgico del paciente inmunocomprometido y el marco legal y bioético mexicano.",
                    },
                },
            },
            "guias": [
                {"nombre": "Cámara de Diputados (México) — Ley General de Salud (Título Decimocuarto y arts. 461–462)", "anio": 2024, "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LGS.pdf"},
                {"nombre": "Cámara de Diputados (México) — Reglamento de la Ley General de Salud en Materia de Trasplantes", "anio": 2024, "url": "https://www.diputados.gob.mx/LeyesBiblio/regley/Reg_LGS_MT.pdf"},
                {"nombre": "CENATRA — Secretaría de Salud (México): Rectoría y Registro Nacional de Trasplantes", "anio": 2025, "url": "https://www.gob.mx/cenatra"},
                {"nombre": "Declaration of Istanbul Custodian Group — Declaration of Istanbul on Organ Trafficking and Transplant Tourism", "anio": 2018, "url": "https://www.declarationofistanbul.org/images/documents/doi_2018_English.pdf"},
                {"nombre": "Cámara de Diputados (México) — Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP)", "anio": 2025, "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(3, build_lessons(), anio="R4")
