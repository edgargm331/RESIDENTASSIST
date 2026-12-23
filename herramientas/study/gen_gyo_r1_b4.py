"""Generador de Ginecología y Obstetricia R1 Bloque 4: Ginecología Ambulatoria y Planificación Familiar.
Produce apps/study/galeria/gyo-r1-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r1-b4-svg-historia-exploracion",
        "Historia clínica ginecológica y exploración pélvica",
        "Consentimiento y acompañante · Especuloscopía · Tacto bimanual · NOM-014 y NOM-041",
        [
            (
                "CONSENTIMIENTO",
                "Comunicación respetuosa y acompañante",
                "Explicar cada paso, pedir permiso verbal explícito, ofrecer acompañante clínico y cuidar la privacidad en posición de litotomía.",
            ),
            (
                "ESPECULOSCOPÍA",
                "Visualización cervical y zona de transformación",
                "Elegir espéculo adecuado con lubricante acuoso mínimo; valorar vagina, cérvix, secreciones y sangrado antes del tacto digital.",
            ),
            (
                "TAMIZAJE CERVICAL",
                "NOM-014, citología y prueba de VPH",
                "México: Papanicolaou 25–64 años y VPH de alto riesgo 35–64 años. USPSTF 2018: 21–29 citología c/3 años; 30–65 VPH c/5 años.",
            ),
            (
                "MAMA Y BIMANUAL",
                "NOM-041 y exploración dirigida (CO 754)",
                "Autoexploración desde los 20, examen clínico anual desde los 25 y mastografía bienal 40–69 años; bimanual guiado por síntomas.",
            ),
        ],
        nota="La exploración pélvica respetuosa y el tamizaje oportuno previenen diagnósticos tardíos de cáncer.",
    )
    write_clinical_svg(
        "gyo-r1-b4-svg-planificacion-nom005",
        "Planificación familiar y anticoncepción (NOM-005)",
        "Consejería sin coerción · OMS MEC 1–4 · USMEC 2024 · LARC y emergencia",
        [
            (
                "MARCO NOM-005",
                "Elección libre, informada y confidencial",
                "Derecho humano en todas las edades reproductivas; incluir orientación sobre eficacia, efectos adversos y prevención de ITS.",
            ),
            (
                "OMS MEC 2024",
                "Categorías 1–4 y actualizaciones CDC 2024",
                "Cat. 1–2 seguras; Cat. 3–4 restringen. En 2024 se añadió ERC (nefrótico/diálisis) y CHC pasó a Cat. 4 en drepanocitosis.",
            ),
            (
                "LARC Y HORMONALES",
                "Alta eficacia >99 % y contraindicaciones",
                "Implante etonogestrel, SIU-LNG y DIU cobre lideran eficacia. Evitar estrógenos en migraña con aura, TEV o >=35 años fumadora.",
            ),
            (
                "EMERGENCIA",
                "DIU de cobre, ulipristal y levonorgestrel",
                "DIU de cobre <=5 días (>99 % eficacia); ulipristal 30 mg hasta 120 h; levonorgestrel 1.5 mg ideal <=72 h. Testosterona no es método.",
            ),
        ],
        nota="Descartar embarazo con criterios clínicos y ofrecer analgesia en la inserción del DIU (US SPR 2024).",
    )
    write_clinical_svg(
        "gyo-r1-b4-svg-infecciones-its",
        "Infecciones del tracto genital inferior e ITS",
        "Vaginitis · Cervicitis por NAAT · Sífilis · Herpes genital · EPI (CDC 2021)",
        [
            (
                "TRES VAGINITIS",
                "Candidiasis, vaginosis y tricomoniasis",
                "Cándida: pH <=4.5 e hifas. Vaginosis: Amsel >=3/4 o Nugent 7–10. Tricomonas: flagelados o NAAT; tratar también a la pareja.",
            ),
            (
                "CERVICITIS Y NAAT",
                "Clamidia y gonorrea (esquemas CDC 2021)",
                "Clamidia: doxiciclina 100 mg c/12 h × 7 d (azitromicina en embarazo). Gonorrea: ceftriaxona 500 mg IM dosis única (<150 kg).",
            ),
            (
                "ÚLCERAS GENITALES",
                "Sífilis serológica y herpes simple",
                "Sífilis: VDRL/RPR más prueba treponémica; penicilina G benzatínica 2.4 MUI IM. Herpes: aciclovir o valaciclovir y NAAT de lesión.",
            ),
            (
                "ENFERMEDAD PÉLVICA",
                "Criterios mínimos y alerta de hospitalización",
                "Dolor cervical, uterino o anexial basta para tratar. Ambulatorio: ceftriaxona + doxiciclina + metronidazol 14 d; ingresar si ATO.",
            ),
        ],
        nota="Toda ITS diagnosticada obliga a tamizar VIH y sífilis, notificar parejas y aconsejar re-tamizaje.",
    )
    write_clinical_svg(
        "gyo-r1-b4-svg-palm-coein",
        "Sangrado uterino anormal (sistema PALM-COEIN)",
        "FIGO 2018 · Causas estructurales y no estructurales · Biopsia endometrial · Manejo médico",
        [
            (
                "FIGO 2018",
                "Parámetros normales del ciclo menstrual",
                "Frecuencia 24–38 d, duración <=8 d, variación <=7–9 d y volumen normal. Sustituye términos antiguos por sangrado menstrual abundante.",
            ),
            (
                "CAUSAS PALM",
                "Pólipo, adenomiosis, leiomioma, malignidad",
                "Miomas subclasificados tipos 0–8 (tipo 3 ya es submucoso). Evaluar primero con ultrasonido transvaginal y sonohisterografía.",
            ),
            (
                "CAUSAS COEIN",
                "Coagulopatía, ovulatoria, endometrial, yatro",
                "Siempre descartar embarazo con beta-hCG. Evaluar von Willebrand en adolescentes e istmocele poscesárea como causa no clasificada.",
            ),
            (
                "BIOPSIA Y TERAPIA",
                "Cribado >=45 años y fármacos de primera línea",
                "Biopsia >=45 años o factores de riesgo. Usar SIU-LNG, ácido tranexámico, AOC o AINEs fuera de embarazo (FDA >=20 semanas).",
            ),
        ],
        nota="En sangrado uterino agudo, priorizar estabilidad hemodinámica y hemostasia rápida antes de afinar causa.",
    )
    write_clinical_svg(
        "gyo-r1-b4-svg-benigna-mama-vulva",
        "Patología benigna de mama y vulva/vagina",
        "Mastalgia y nódulos · BI-RADS · Glándula de Bartholin · Dermatosis vulvares",
        [
            (
                "MAMA BENIGNA",
                "Mastalgia, cambios fibroquísticos y nódulos",
                "Diferenciar mastalgia cíclica de focal. Fibroadenoma móvil en <30 años; descartar phyllodes si crece rápido o supera 3–4 cm.",
            ),
            (
                "BI-RADS",
                "Conducta estandarizada según riesgo",
                "Cat. 0 adicional; 1–2 rutina; 3 vigilancia 6 meses (<2 %); 4–5 biopsia obligatoria; 6 confirmado. Clínica + imagen + histología.",
            ),
            (
                "BARTHOLIN",
                "Catéter de Word, marsupialización y alerta",
                "Quiste asintomático: vigilar. Absceso: drenaje con catéter de Word 4–6 sem o marsupialización. Biopsiar la pared en >40 años.",
            ),
            (
                "VULVA Y PIEL",
                "Liquen escleroso y dermatitis de contacto",
                "Liquen escleroso: placas marfil, prurito nocturno, clobetasol 0.05 % ungüento y vigilancia de CEC. Evitar irritantes y perfumes.",
            ),
        ],
        nota="Toda lesión vulvar atípica, indurada o refractaria al tratamiento exige biopsia dirigida oportuna.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b4-historia-clinica-exploracion",
            "numero": 1,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Historia clínica ginecológica y exploración pélvica",
            "subtitulo": "Anamnesis enfocada con respeto y perspectiva de trauma, consentimiento y acompañante clínico, técnica de especuloscopía y tacto bimanual, tamizaje cervical (NOM-014) y mamario (NOM-041)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Consentimiento y acompañante, especuloscopía y zona de transformación, tacto bimanual dirigido, citología/VPH (NOM-014 y USPSTF) y exploración mamaria (NOM-041)",
            "preguntaInicial": "Acude por primera vez a consulta externa una mujer de 32 años asintomática que solicita su revisión anual y nunca se ha realizado Papanicolaou ni prueba de VPH; refiere ansiedad intensa por experiencias previas desagradables en otros consultorios: ¿cómo conduces la entrevista y el consentimiento, qué pruebas de tamizaje cervical y mamario le corresponden y cuándo está realmente indicado un tacto bimanual?",
            "resumen": {
                "intro": "La consulta ginecológica ambulatoria es la puerta de entrada del sistema de salud para millones de mujeres a lo largo de su vida reproductiva y posreproductiva. Para el residente de primer año, dominar la historia clínica ginecológica no consiste únicamente en recopilar fechas menstruales o realizar maniobras mecánicas: exige construir confianza mediante consentimiento explícito, ejecutar una especuloscopía y un tacto bimanual técnicamente impecables y aplicar con rigor los algoritmos mexicanos e internacionales de tamizaje cervical y mamario.",
                "secciones": [
                    {
                        "titulo": "Entrevista ginecológica integral, consentimiento y acompañante",
                        "rotulos": [
                            "Historia menstrual y obstétrica",
                            "Antecedentes sexuales sin juicios",
                            "Consentimiento y enfoque al trauma",
                            "Presencia de acompañante clínico",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b4-svg-historia-exploracion",
                            "Mapa integrador de consentimiento respetuoso, técnica de especuloscopía y bimanual, y marcos NOM-014 y NOM-041 para tamizaje cervical y mamario.",
                        ),
                        "puntos": [
                            "La anamnesis ginecológica sistemática inicia con la fecha de última menstruación (FUM), edad de menarca, periodicidad, duración, volumen subjetivo del sangrado, dismenorrea y presencia de sangrado intermenstrual o poscoital. En antecedentes obstétricos se registra la fórmula gesta, para, abortos, cesáreas y ectópicos, además de complicaciones hipertensivas, hemorragia posparto, diabetes gestacional o lactancia, pues estos datos definen riesgos cardiovasculares y ginecológicos futuros.",
                            "La historia sexual y anticonceptiva debe realizarse con lenguaje neutral, inclusivo y confidencial, explorando inicio de vida sexual, número de parejas recientes, prácticas sexuales (vaginal, oral o anal), uso de preservativo, método anticonceptivo actual, deseo de embarazo, dispareunia e historial de infecciones de transmisión sexual. Preguntar de forma abierta sobre violencia de pareja o agresión sexual permite activar oportunamente las rutas de protección contempladas en la normativa nacional.",
                            "Antes de solicitar que la paciente se vista con bata, se explica qué partes de la exploración se proponen, su propósito clínico exacto y qué alternativa existe si decide posponer algún paso. El enfoque informado en trauma reconoce que la exploración pélvica puede detonar ansiedad o recuerdos difíciles; otorgar control verbal para detener el procedimiento en cualquier instante y cubrir abdomen y muslos con sábana reduce significativamente el malestar.",
                            "En toda exploración mamaria o pélvica debe ofrecerse y documentarse en el expediente la presencia de una persona acompañante clínica (personal de enfermería o asistente capacitado), independientemente del sexo del médico explorador. Si la paciente rechaza al acompañante o solicita que ingrese una persona de confianza, se respeta su autonomía y se deja constancia escrita junto con el nombre de quien estuvo presente durante el examen físico.",
                        ],
                    },
                    {
                        "titulo": "Inspección genital externa y técnica correcta de especuloscopía",
                        "rotulos": [
                            "Preparación física y posición",
                            "Inspección vulvoperineal",
                            "Selección e inserción del espéculo",
                            "Evaluación cervical sistemática",
                        ],
                        "puntos": [
                            "Se invita a la paciente a vaciar la vejiga antes de subir a la mesa de exploración, pues una vejiga llena dificulta palpar el útero y provoca dolor suprapúbico. Tras colocarla en litotomía dorsal con los glúteos apenas al borde de la mesa y las rodillas cómodamente separadas, el médico se sienta frente al periné con iluminación focal dirigida y realiza higiene de manos con colocación de guantes limpios antes de iniciar.",
                            "La inspección sistemática observa distribución del vello púbico, monte de Venus, labios mayores y menores, clítoris, meato uretral, vestíbulo, orificios de las glándulas de Bartholin (a las cuatro y ocho horas) y de Skene, cuerpo perineal y región perianal. Se buscan asimetrías, úlceras, vesículas, condilomas, fisuras, cambios de coloración blanquecina o atrofia, y se evalúa la presencia de prolapso pélvico al pedir un esfuerzo de Valsalva suave.",
                            "Para la especuloscopía se escoge el tamaño de espéculo más estrecho que permita visualizar adecuadamente el cérvix (Graves para multíparas o Pederson para nulíparas o vagina estrecha). Se aplica agua tibia o una película muy delgada de lubricante hidrosoluble únicamente en la superficie externa de las valvas para evitar contaminar las muestras citológicas, avisando el contacto en el muslo, separando los labios y entrando de manera oblicua hacia abajo y atrás sin pellizcar mucosa ni vello.",
                            "Una vez introducido el espéculo, se gira suavemente a posición horizontal y se abren las valvas para exponer por completo el ectocérvix, observando tamaño, forma del orificio cervical externo, ectopia, pólipos, friabilidad, úlceras, quistes de Naboth o lesiones exofíticas. Se inspeccionan también las características del flujo vaginal y la integridad de las paredes vaginales al retirar lentamente el instrumento bajo visión directa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una exploración de tamizaje en una mujer de 26 años nulípara con introito estrecho, ¿qué tipo de espéculo eliges y qué precaución tomas con el lubricante antes de tomar la citología cervical?",
                            "respuesta": "Se prefiere un espéculo Pederson de valvas estrechas y planas para minimizar dolor; se emplea agua tibia o lubricante hidrosoluble en cantidad mínima solo sobre la cara externa de las valvas, evitando la punta y el orificio cervical para no interferir con la fijación ni la lectura citológica.",
                        },
                    },
                    {
                        "titulo": "Tacto bimanual e indicaciones basadas en evidencia (ACOG CO 754)",
                        "rotulos": [
                            "Secuencia de palpación pélvica",
                            "Valoración uterina y anexial",
                            "Cuándo indicar exploración bimanual",
                            "Tacto rectovaginal selectivo",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Integración de historia clínica, exploración física dirigida y estudios de tamizaje para evitar sobreuso diagnóstico y detectar patología relevante.",
                        ),
                        "puntos": [
                            "El tacto bimanual siempre se realiza después de la especuloscopía y de la toma de muestras cervicales para no arrastrar sangre, lubricante o células. Se introducen los dedos índice y medio lubricados con la mano dominante siguiendo el eje vaginal hacia el fondo de saco posterior, mientras la mano abdominal ejerce presión suave y firme sobre la sínfisis del pubis para aproximar los órganos pélvicos entre ambas manos.",
                            "Primero se evalúa el cérvix: consistencia (firme en no gestante, reblandecida en embarazo), longitud, posición y dolor a la movilización lateral. A continuación se delimita el útero determinando tamaño, orientación (anteversión, posición intermedia o retroversión), contorno regular o nodular, movilidad y sensibilidad. Finalmente se palpan ambos anexos entre los dedos laterales vaginales y la mano abdominal buscando masas, engrosamiento tubario o dolor focal.",
                            "De acuerdo con el Comité de Opinión número 754 del Colegio Americano de Obstetras y Ginecólogos (ACOG), la evidencia es insuficiente para recomendar o descartar el tacto bimanual rutinario en mujeres adultas asintomáticas no embarazadas de bajo riesgo; la decisión debe compartirse explicando beneficios y posibles molestias. En cambio, está plenamente indicado ante sangrado anormal, dolor pélvico, dispareunia, flujo sospechoso, masa palpable, incontinencia o seguimiento oncológico.",
                            "El tacto rectovaginal se reserva para situaciones selectivas y no debe practicarse por rutina en mujeres jóvenes asintomáticas. Resulta valioso para evaluar el tabique rectovaginal, los ligamentos uterosacros ante sospecha de endometriosis profunda, el fondo de saco de Douglas, la extensión parametrial en neoplasias cervicales, masas posteriores en útero retroverso o el tono del esfínter anal externo cuando existe incontinencia fecal o antecedente de desgarro obstétrico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer sana de 29 años sin síntomas pélvicos acude únicamente para su citología cervical de rutina y expresa incomodidad hacia el tacto bimanual. ¿Cuál es la conducta clínica más adecuada?",
                            "respuesta": "Respetar su autonomía tras una decisión compartida informada según ACOG CO 754: realizar solo la especuloscopía necesaria para la toma de citología y omitir el tacto bimanual, ya que no hay síntomas, riesgo basal elevado ni indicación obligatoria que supere el malestar referido.",
                        },
                    },
                    {
                        "titulo": "Tamizaje de cáncer cervicouterino: NOM-014-SSA2-1994 y guías internacionales",
                        "rotulos": [
                            "Esquema mexicano NOM-014",
                            "Toma adecuada de citología",
                            "Comparación con USPSTF 2018",
                            "Manejo por riesgo ASCCP 2019",
                        ],
                        "puntos": [
                            "En México, la norma NOM-014-SSA2-1994 (con su actualización operativa y lineamientos nacionales vigentes) dirige el tamizaje del cáncer cervicouterino a mujeres de 25 a 64 años con énfasis prioritario en poblaciones vulnerables. Operativamente se realiza citología cervical convencional (Papanicolaou) de los 25 a los 34 años —con periodicidad trienal tras dos resultados anuales consecutivos negativos— y prueba de detección de virus del papiloma humano (VPH) de alto riesgo entre los 35 y 64 años.",
                            "Para obtener una muestra citológica satisfactoria, se debe visualizar la unión escamocolumnar o zona de transformación, idealmente fuera del periodo menstrual abundante y sin duchas, óvulos ni coito en las 48 horas previas. Se toma primero la muestra del ectocérvix con espátula de Ayre rotando 360 grados y después del endocérvix con cepillo endocervical (citobrush), extendiendo y fijando de inmediato en alcohol o etanol para evitar desecación celular en laminilla convencional.",
                            "Para contrastar con literatura internacional revisada en exámenes, la guía USPSTF 2018 recomienda en mujeres de riesgo promedio: de los 21 a 29 años únicamente citología cada tres años; de los 30 a 65 años prueba primaria de VPH de alto riesgo cada cinco años, cotamizaje (citología más VPH) cada cinco años o citología aislada cada tres años. Antes de los 21 años y tras histerectomía total benigna sin antecedentes de lesión de alto grado se evita el tamizaje.",
                            "Ante cualquier resultado anormal en citología o positividad de VPH de alto riesgo (especialmente genotipos 16 o 18), las guías de consenso ASCCP 2019 abandonan la conducta aislada por un solo reporte y calculan el riesgo inmediato y a cinco años de lesión intraepitelial de alto grado (NIC 3 o superior). Así determinan si corresponde vigilancia, colposcopía con biopsia dirigida o tratamiento inmediato sin retrasos ni sobretratamientos innecesarios.",
                        ],
                    },
                    {
                        "titulo": "Exploración clínica de mama y tamizaje según NOM-041-SSA2-2011",
                        "rotulos": [
                            "Pilares de la NOM-041 mexicana",
                            "Inspección estática y dinámica",
                            "Palpación mamaria y axilar",
                            "Contraste con USPSTF 2024",
                        ],
                        "puntos": [
                            "La norma mexicana NOM-041-SSA2-2011 establece tres pilares complementarios para la detección temprana del cáncer de mama: orientación para la autoexploración mamaria mensual a partir de los 20 años (idealmente entre el quinto y séptimo día tras iniciar la menstruación), exploración clínica mamaria anual por personal de salud capacitado desde los 25 años y mastografía de tamizaje bienal para mujeres asintomáticas de 40 a 69 años.",
                            "La exploración física inicia con la paciente sentada y el torso descubierto hasta la cintura, preservando la intimidad con una sábana antes de empezar. Se realiza inspección estática comparando simetría, volumen, contorno, retracciones cutáneas, piel de naranja, eritema, inversión reciente del pezón o descamación areolar; después se efectúa inspección dinámica pidiendo elevar los brazos y apoyar las manos en la cadera para tensar los pectorales y evidenciar retracciones ocultas.",
                            "La palpación se practica con la paciente en decúbito dorsal, colocando la mano ipsilateral detrás de la cabeza para aplanar el tejido mamario sobre la parrilla costal. Se usan las yemas de los tres dedos centrales ejerciendo tres niveles de presión (superficial, media y profunda) con un patrón radial, circular o en franjas verticales que abarque la cola de Spence hasta la clavícula y el esternón, concluyendo con la exploración de huecos axilares y fosas supraclaviculares.",
                            "En el ámbito internacional, la actualización USPSTF 2024 bajó la edad de inicio recomendada para mastografía de tamizaje bienal a los 40 años y la extiende hasta los 74 años en mujeres de riesgo promedio, armonizando así la edad de arranque con la NOM-041 mexicana. Las pacientes con alto riesgo hereditario (mutaciones BRCA, antecedente familiar de primer grado temprano o radiación torácica previa) requieren protocolos individualizados con resonancia magnética desde edades más jóvenes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 42 años acude asintomática a consulta externa en un hospital público en México para chequeo preventivo. Según NOM-041-SSA2-2011 y NOM-014-SSA2-1994, ¿qué estudios preventivos debes ofrecerle?",
                            "respuesta": "Mastografía bilateral de tamizaje bienal junto con exploración clínica mamaria anual y orientación de autoexploración (NOM-041); además, tamizaje cervical mediante prueba de VPH de alto riesgo o citología cervical según disponibilidad institucional (NOM-014), verificando la fecha del último estudio previo.",
                        },
                    },
                    {
                        "titulo": "Documentación clínica, comunicación de hallazgos y prevención integral",
                        "rotulos": [
                            "Registro objetivo en el expediente",
                            "Hallazgos que requieren referencia",
                            "Prevención primaria complementaria",
                            "Consejería de retorno y seguimiento",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Integración del tamizaje cervical y mamario con vacunación contra VPH, prevención cardiovascular y determinantes sociales en la consulta ginecológica.",
                        ),
                        "puntos": [
                            "La nota médica debe describir de manera objetiva, clara y reproducible cada hallazgo sin juicios de valor ni abreviaturas ambiguas: nombre del acompañante clínico, posición y tipo de espéculo, aspecto de vulva, vagina y cérvix, características del flujo, tamaño/movilidad uterina y anexial con la técnica del reloj horario para cualquier lesión focal mamaria o cervical, y confirmación escrita de las muestras tomadas con etiqueta correcta.",
                            "Todo signo de alarma detectado en la exploración —como una masa cervical exofítica o friable que sangra fácilmente al contacto, sangrado posmenopáusico, masa mamaria dura irregular adherida a planos, adenopatía axilar fija, secreción hemática espontánea unilateral del pezón o lesión vulvar indurada persistente— requiere referencia prioritaria a segundo o tercer nivel sin esperar un tamizaje rutinario, pues la mastografía o citología negativa no descartan malignidad ante lesión visible.",
                            "La consulta preventiva ambulatoria es una oportunidad estratégica para revisar vacunación contra VPH (esquemas escolares y puesta al día en adolescentes y adultos jóvenes conforme a recomendación vigente), prevención de infecciones de transmisión sexual, consejería anticonceptiva, suplementación con ácido fólico en mujeres con deseo reproductivo, cribado de hipertensión, diabetes, dislipidemia, salud mental y evaluación de riesgo de osteoporosis en la transición menopáusica.",
                            "Antes de despedir a la paciente se le entregan por escrito la fecha estimada para recoger sus resultados, el mecanismo institucional para localizarla si aparece una anomalía, los datos de alarma que motivan regresar antes y el intervalo correcto para su siguiente tamizaje. Cerrar el ciclo de seguimiento es tan determinante como tomar la muestra: un programa de tamizaje fracasa cuando los resultados alterados no llegan oportunamente a colposcopía o imagen diagnóstica.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Esquemas clave de tamizaje cervical y mamario en atención ambulatoria",
                    "columnas": ["Tamizaje / Norma", "Edad objetivo", "Prueba e intervalo", "Punto operativo esencial"],
                    "filas": [
                        ["Cervical México (NOM-014)", "25–34 años", "Citología cervical c/3 años*", "Tras 2 citologías anuales previas negativas"],
                        ["Cervical México (NOM-014)", "35–64 años", "Prueba VPH alto riesgo (o citología)", "Referir a colposcopía según algoritmo/triaje"],
                        ["Cervical USPSTF 2018", "21–29 años / 30–65", "Citología c/3 a / VPH o cotest c/5 a", "No tamizar <21 ni pos-histerectomía benigna"],
                        ["Mama México (NOM-041)", "20+ / 25+ / 40–69 años", "Autoexpl. mensual / clínica anual / masto c/2 a", "Masa palpable exige estudio diagnóstico inmediato"],
                        ["Mama USPSTF 2024", "40–74 años (riesgo prom.)", "Mastografía bienal", "Alto riesgo hereditario requiere seguimiento especial"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una exploración mamaria o pélvica sin consentimiento verbal explícito ni ofrecer la presencia documentada de una persona acompañante clínica.",
                    "Tranquilizar a una paciente con masa cervical visible friable o nódulo mamario duro únicamente porque su citología o mastografía previa resultó normal.",
                    "Aplicar lubricante abundante en la punta del espéculo o sobre el cérvix antes de tomar la muestra de Papanicolaou, generando extendidos insatisfactorios.",
                    "Practicar tacto bimanual antes de la especuloscopía cuando se planean tomas microbiológicas o citológicas de secreción endocervical.",
                    "Omitir el mecanismo de entrega y seguimiento de resultados alterados en mujeres que acuden a tamizaje de primera vez.",
                ],
                "perlas": [
                    "Vaciar la vejiga antes del examen mejora drásticamente la comodidad de la paciente y la precisión de la palpación uterina.",
                    "En la especuloscopía, la zona de transformación es el blanco anatómico indispensable para que la citología cervical sea válida.",
                    "El tacto bimanual en adultas asintomáticas no embarazadas se decide de manera compartida según ACOG CO 754; los síntomas sí lo indican siempre.",
                    "La NOM-041 fija mastografía bienal de los 40 a 69 años; la actualización USPSTF 2024 coincide en iniciar a los 40 y extiende hasta los 74.",
                    "Una lesión exofítica cervical o un sangrado posmenopáusico ameritan biopsia o colposcopía directa aunque el tamizaje previo haya sido negativo.",
                    "En México, la historia clínica ginecológica confidencial y respetuosa abre la puerta a detectar violencia según la NOM-046 y prevenir cáncer.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al bloque cuatro de Ginecología y Obstetricia R1: ginecología ambulatoria y planificación familiar. En este primer tema repasaremos cómo conducir una historia clínica ginecológica respetuosa, la técnica exacta de la especuloscopía y el tacto bimanual, y los esquemas NOM-014 y NOM-041 de tamizaje.",
                "puentes": [
                    "Empecemos por lo que determina si una paciente regresa a cuidarse: el consentimiento informado, el enfoque en trauma y la presencia del acompañante clínico.",
                    "Pasemos ahora a la camilla para revisar paso a paso la inspección vulvar y la técnica limpia de especuloscopía.",
                    "Analicemos cómo ejecutar el tacto bimanual y qué nos enseña la opinión 754 del ACOG sobre no hacerlo de forma automática en asintomáticas.",
                    "Comparemos ahora los criterios de la NOM-014 mexicana para Papanicolaou y VPH frente a las recomendaciones de la USPSTF y el manejo ASCCP.",
                    "Revisemos los tres pilares de la NOM-041 para salud mamaria, la palpación sistemática y la actualización de la USPSTF 2024.",
                    "Cerremos con la documentación clínica objetiva, las señales que exigen referencia inmediata y cómo asegurar el cierre de resultados.",
                ],
                "cierre": "Una exploración pélvica brillante une técnica suave, respeto absoluto y criterio preventivo: explica antes de tocar, documenta con precisión y garantiza que cada resultado anormal reciba seguimiento oportuno.",
            },
            "tarjetas": [
                card("En una paciente adulta sin síntomas pélvicos ni factores de riesgo basal, ¿qué postura adopta el Comité de Opinión 754 de ACOG sobre el tacto bimanual de rutina?", "La evidencia es insuficiente para recomendarlo o rechazarlo universalmente; debe realizarse solo tras decisión compartida informada o cuando existan síntomas o indicaciones clínicas específicas."),
                card("¿Qué diferencia geométrica orienta la elección entre un espéculo de Graves y uno de Pederson en la consulta ginecológica?", "El espéculo de Graves tiene valvas más anchas y curvas, útil en pacientes multíparas o paredes laxas; el de Pederson tiene valvas más estrechas y planas, ideal en nulíparas o vaginas estrechas."),
                card("¿Qué grupos de edad y pruebas establece operativamente la NOM-014-SSA2-1994 en México para el tamizaje de cáncer cervicouterino?", "En mujeres de 25 a 34 años citología cervical (Papanicolaou) cada tres años tras dos anuales consecutivas negativas, y en mujeres de 35 a 64 años prueba de detección de VPH de alto riesgo según programa nacional."),
                card("Según la USPSTF 2018 para mujeres de riesgo promedio, ¿qué opciones y frecuencias de tamizaje cervical aplican entre los 30 y 65 años?", "Prueba primaria de VPH de alto riesgo cada 5 años, cotamizaje (citología más VPH) cada 5 años o citología cervical aislada cada 3 años."),
                card("¿Cuáles son los tres pilares preventivos por edad que establece la NOM-041-SSA2-2011 para la detección temprana del cáncer de mama en México?", "Autoexploración mamaria mensual desde los 20 años, exploración clínica mamaria anual por personal de salud desde los 25 años y mastografía de tamizaje bienal de los 40 a los 69 años."),
                card("¿Qué modificación principal introdujo la recomendación USPSTF 2024 respecto al inicio de la mastografía de tamizaje en mujeres de riesgo promedio?", "Estableció iniciar la mastografía bienal a los 40 años (en vez de los 50) y continuarla hasta los 74 años."),
                card("¿Por qué el tacto bimanual debe practicarse estrictamente después de la especuloscopía y nunca antes al evaluar a una paciente de tamizaje?", "Para evitar contaminar el cérvix con lubricante abundante, sangre o arrastre celular que deterioren la calidad de la citología cervical o las pruebas microbiológicas."),
                card("¿Qué precaución específica debe seguirse al utilizar lubricante durante la especuloscopía cuando se tomará citología cervical convencional?", "Aplicar únicamente agua tibia o una película muy fina de lubricante hidrosoluble en la cara externa de las valvas, evitando la punta y el orificio cervical externo."),
                card("¿Qué papel cumple la zona de transformación cervical al tomar una muestra de Papanicolaou y con qué instrumentos se muestrea?", "Es el sitio donde ocurre la mayoría de las lesiones intraepiteliales; se muestrea el ectocérvix con espátula de Ayre (rotación 360°) y el endocérvix con cepillo endocervical."),
                card("¿Qué principio fundamental rige la presencia de un acompañante clínico durante la exploración mamaria o pélvica en consulta ambulatoria?", "Debe ofrecerse y documentarse siempre en el expediente con independencia del sexo del médico; si la paciente declina o elige a alguien de confianza, se respeta y registra por escrito."),
                card("¿Qué enfoque promueven las guías de consenso ASCCP 2019 ante una citología cervical o prueba de VPH de alto riesgo con resultado anormal?", "Manejo basado en el riesgo inmediato y a cinco años de lesión NIC 3 o superior, integrando resultados actuales y antecedentes para decidir vigilancia, colposcopía o tratamiento."),
                card("¿Qué conducta corresponde ante una paciente con lesión exofítica cervical visible que sangra al contacto pero tiene un Papanicolaou previo reportado como negativo?", "No confiarse en la citología negativa previa: referir prioritariamente a colposcopía y toma de biopsia dirigida, pues la necrosis y la sangre causan falsos negativos en el tamizaje."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 32 años, asintomática, sin antecedentes familiares de cáncer y con dos Papanicolaou previos normales en los últimos dos años acude a su unidad de salud en México para seguimiento preventivo. Conforme a la NOM-014-SSA2-1994, ¿cuándo le corresponde su siguiente citología cervical?",
                    [
                        ("Dentro de 3 años, porque ya acumuló dos citologías anuales consecutivas negativas", True, "Correcto: el esquema nacional con citología en mujeres de 25 a 34 años pasa a intervalo trienal tras dos resultados anuales consecutivos negativos."),
                        ("Cada 6 meses de manera indefinida", False, "El tamizaje semestral solo se indica en vigilancia de lesiones específicas o condiciones de muy alto riesgo, no en mujeres sanas."),
                        ("Nunca más si se siente bien y no tiene flujo", False, "El cáncer cervicouterino inicial es asintomático; el tamizaje continúa hasta los 64 años."),
                        ("Hasta que cumpla 50 años y acuda a su mastografía", False, "Retrasar 18 años deja sin protección durante el pico de incidencia de lesiones precursoras."),
                    ],
                ),
                preg(
                    2,
                    "En una paciente de 24 años nulípara que acude a consulta por primera vez para revisión de tamizaje según guías internacionales (USPSTF 2018), ¿qué combinación de prueba y espéculo resulta más apropiada?",
                    [
                        ("Cotamizaje con citología y VPH usando espéculo Graves grande", False, "El cotamizaje no se recomienda antes de los 30 años por la alta prevalencia transitoria de VPH, y el espéculo Graves grande produce dolor innecesario."),
                        ("Únicamente citología cervical cada 3 años usando espéculo Pederson estrecho con lubricación mínima externa", True, "Exacto: entre 21 y 29 años USPSTF recomienda citología cada 3 años, y el Pederson estrecho optimiza comodidad y acceso en nulíparas."),
                        ("Únicamente prueba de VPH cada año iniciando con tacto rectovaginal", False, "Ni el VPH primario antes de los 30 años ni el tacto rectovaginal de rutina tienen indicación."),
                        ("Posponer toda evaluación hasta después del primer parto", False, "El tamizaje cervical depende de la edad y el riesgo, no de haber tenido partos previos."),
                    ],
                ),
                preg(
                    3,
                    "Durante la exploración mamaria clínica de una paciente de 45 años asintomática, ¿qué maniobra permite evidenciar retracciones cutáneas o fijaciones sutiles de los ligamentos de Cooper?",
                    [
                        ("Realizar únicamente palpación superficial rápida con la paciente vestida", False, "Es insuficiente para detectar retracciones o masas profundas y omite la inspección completa."),
                        ("Comprimir de forma vigorosa el pezón buscando extraer líquido en ambos lados", False, "La expresión forzada suele ser dolorosa y no sustituye la inspección ni la palpación sistemática."),
                        ("Efectuar inspección dinámica pidiendo elevar los brazos sobre la cabeza y presionar las manos contra las caderas", True, "Correcto: contraer el músculo pectoral mayor acentúa asimetrías, hoyuelos o retracciones que pasan inadvertidas en reposo."),
                        ("Omitir la inspección de axilas y fosas supraclaviculares si el cuadrante superior externo está libre", False, "Los ganglios axilares y supraclaviculares siempre se exploran por posible enfermedad ganglionar aislada o primaria oculta."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 54 años con antecedente de histerectomía total abdominal hace cinco años por miomatosis uterina benigna y todas sus citologías previas normales pregunta si necesita continuar con Papanicolaou. ¿Qué respondes?",
                    [
                        ("Sí, debe continuar con citología vaginal anual de por vida aunque sea benigna", False, "No existe evidencia que respalde el tamizaje vaginal de rutina tras histerectomía total benigna."),
                        ("Debe realizarse únicamente prueba de VPH cada año en fondo de saco", False, "El tamizaje de VPH en cúpula vaginal tampoco está indicado sin antecedente de NIC 2/3 o cáncer."),
                        ("No requiere más tamizaje cervical si se confirmó ausencia de cérvix y no hubo antecedente de lesión de alto grado en los últimos 20 años", True, "Exacto: tanto USPSTF como guías clínicas suspenden el tamizaje tras histerectomía total por patología benigna sin antecedentes de riesgo."),
                        ("Debe someterse a colposcopía preventiva cada 5 años", False, "Generaría costos, ansiedad y procedimientos innecesarios en una paciente sin riesgo."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de las siguientes prácticas durante la especuloscopía mejora la calidad diagnóstica de la citología cervical y respeta el enfoque informado en trauma?",
                    [
                        ("Explicar cada paso previo, usar espéculo tibio de tamaño adecuado, entrar de forma oblicua evitando pellizcar mucosa y muestrear la zona de transformación", True, "Exacto: combina técnica atraumática respetuosa con el objetivo anatómico correcto para la validez citológica."),
                        ("Ingresar rápidamente sin avisar para terminar antes y aplicar gel abundante dentro del orificio cervical", False, "Genera ansiedad severa, dolor y extendidos cubiertos por gel insatisfactorios para lectura."),
                        ("Realizar primero tacto bimanual enérgico y después colocar el espéculo frío", False, "Invierte la secuencia recomendada y puede provocar sangrado y contaminación celular."),
                        ("Indicar a la paciente que no se permiten interrupciones una vez abierto el espéculo", False, "Contradice el consentimiento continuo y el enfoque informado en trauma."),
                    ],
                ),
                preg(
                    6,
                    "Acude a consulta una mujer de 28 años con antecedente de menarca a los 12 años y sin factores de riesgo hereditarios para cáncer de mama. Según la NOM-041-SSA2-2011, ¿qué acciones preventivas mamarias corresponden a su edad?",
                    [
                        ("Mastografía bilateral anual inmediata", False, "La mastografía de tamizaje de riesgo promedio inicia a los 40 años; antes de esa edad la alta densidad mamaria limita su utilidad."),
                        ("Autoexploración mamaria mensual orientada y exploración clínica mamaria anual por personal capacitado", True, "Correcto: la NOM-041 indica autoexploración desde los 20 años y exploración clínica anual desde los 25 años."),
                        ("Resonancia magnética mamaria con gadolinio cada dos años", False, "Se reserva para alto riesgo hereditario o indicaciones diagnósticas específicas, no para tamizaje general a los 28 años."),
                        ("Ninguna recomendación ni orientación hasta cumplir 50 años", False, "Contraviene directamente los tres pilares escalonados de la NOM-041."),
                    ],
                ),
                preg(
                    7,
                    "Durante el tacto bimanual de una paciente de 36 años con dolor pélvico crónico y dispareunia profunda, ¿qué hallazgo específico orienta hacia necesidad de complementar con tacto rectovaginal selectivo?",
                    [
                        ("Cérvix liso y pequeño sin dolor a la movilización en mujer asintomática", False, "No justifica un tacto rectovaginal adicional."),
                        ("Quiste de Naboth asintomático observado en especuloscopía", False, "Es un hallazgo benigno cervical que no guarda relación con el tabique rectovaginal."),
                        ("Secreción blanquecina grumosa con prurito vulvar típico de candidiasis", False, "Se evalúa con exploración externa y estudio de flujo, no con tacto rectovaginal."),
                        ("Sospecha de nódulos indurados en los ligamentos uterosacros o el tabique rectovaginal sugestivos de endometriosis profunda", True, "Exacto: el tacto rectovaginal es una maniobra selectiva valiosa para palpar tabique rectovaginal, uterosacros y fondo de saco posterior."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la razón por la que una consulta ginecológica de una mujer de 35 años con resultado positivo para VPH de alto riesgo requiere utilizar criterios de manejo basados en riesgo (ASCCP 2019) en lugar de repetir siempre el mismo paso mecánico?",
                    [
                        ("Porque toda positividad de VPH equivale automáticamente a cáncer invasor y requiere histerectomía", False, "La mayoría de las infecciones por VPH son transitorias y no representan cáncer invasor."),
                        ("Porque el genotipo del VPH no influye jamás en el pronóstico cervical", False, "Los genotipos 16 y 18 conllevan un riesgo sustancialmente mayor de NIC 3 o cáncer que otros genotipos de alto riesgo."),
                        ("Porque integrar el genotipo, la citología de triaje y los resultados previos estima el riesgo real de NIC 3+ y evita tanto retrasos en colposcopía como sobretratamientos", True, "Correcto: el paradigma ASCCP 2019 personaliza la acción clínica según el riesgo inmediato y a cinco años de precáncer cervical."),
                        ("Porque permite suspender cualquier seguimiento durante diez años si no hay dolor", False, "Suspender el seguimiento tras VPH de alto riesgo positivo expone al desarrollo evitable de cáncer."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Primera consulta preventiva con ansiedad previa y hallazgo cervical",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 36 años que nunca se ha realizado tamizaje cervical. Refiere temor intenso porque en otra clínica le hicieron un tacto brusco sin explicarle. Está asintomática, niega sangrado poscoital y acude sola. ¿Cómo inicias la consulta?",
                        "opciones": [
                            {"t": "Minimizar su temor y pedirle que se coloque en litotomía de inmediato para ganar tiempo", "ok": False, "ir": "n1", "fb": "Reproduce una experiencia traumática y vulnera el consentimiento informado."},
                            {"t": "Escuchar su experiencia, explicar paso a paso qué se propone, asegurar que puede detener el examen cuando quiera, ofrecer acompañante clínica documentada y respetar su decisión sobre el tacto bimanual", "ok": True, "ir": "n2", "fb": "Excelente enfoque informado en trauma: genera confianza real y se alinea con ACOG CO 754 y los derechos de la paciente."},
                            {"t": "Negarle la toma de tamizaje cervical por no traer acompañante familiar", "ok": False, "ir": "n1", "fb": "No se requiere familiar; el establecimiento ofrece acompañante clínica del equipo de salud."},
                        ],
                    },
                    "n2": {
                        "texto": "La paciente se siente tranquila, acepta acompañante de enfermería y solicita solo la especuloscopía. Al abrir un espéculo Pederson con mínima lubricación externa observas una lesión ectocervical irregular, acetoblanca de aspecto macroscópico friable que sangra fácilmente al roce del hisopo. ¿Qué decisión tomas?",
                        "opciones": [
                            {"t": "Tomar únicamente el Papanicolaou y decirle que regrese en tres meses por el resultado", "ok": False, "ir": "n2", "fb": "Una lesión cervical visible y friable no puede depender solo de citología por riesgo alto de falso negativo debido a sangre y necrosis."},
                            {"t": "Cauterizar la lesión en ese momento en el consultorio con nitrato de plata sin biopsia", "ok": False, "ir": "n2", "fb": "Destruir una lesión sospechosa sin diagnóstico histológico enmascara un posible cáncer invasor."},
                            {"t": "Documentar detalladamente la lesión, tomar las muestras indicadas si es posible y referir prioritariamente a colposcopía con biopsia dirigida, explicando sin alarmismo y asegurando seguimiento escrito", "ok": True, "ir": "n3", "fb": "Conducta impecable: priorizas el diagnóstico histológico ante lesión visible sospechosa y cierras el circuito de seguimiento."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de terminar la consulta, la paciente recuerda que una tía abuela tuvo cáncer de mama a los 68 años y pregunta si debe hacerse ya una mastografía anual a sus 36 años. ¿Qué le orientas conforme a NOM-041-SSA2-2011?",
                        "opciones": [
                            {"t": "Que la autoexploración mensual y la exploración clínica mamaria anual corresponden ahora, que su antecedente de segundo/tercer grado aislado no la coloca en alto riesgo hereditario y que la mastografía bienal de tamizaje inicia a los 40 años salvo nuevos síntomas", "ok": True, "ir": "fin", "fb": "Excelente asesoramiento basado en NOM-041 y evaluación de riesgo; evitas sobreestudios sin dejar de vigilar señales de alarma."},
                            {"t": "Que debe hacerse mastografía y resonancia magnética cada seis meses desde hoy", "ok": False, "ir": "n3", "fb": "Desproporcionado en ausencia de antecedente de primer grado temprano o mutación conocida."},
                            {"t": "Que nunca necesitará mastografía porque no tiene dolor mamario", "ok": False, "ir": "n3", "fb": "El tamizaje con mastografía busca lesiones no palpables y asintomáticas a partir de los 40 años."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tema 1 completado. Integraste historia clínica con enfoque en trauma, consentimiento y acompañante clínico, especuloscopía limpia, tacto bimanual dirigido y tamizaje NOM-014/NOM-041.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG — Committee Opinion No. 754: The Utility of and Indications for Routine Pelvic Examination (Obstet Gynecol)", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002895"},
                {"nombre": "USPSTF — Screening for Cervical Cancer: Recommendation Statement (JAMA)", "anio": 2018, "url": "https://doi.org/10.1001/jama.2018.10897"},
                {"nombre": "ASCCP — 2019 Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening Tests (J Low Genit Tract Dis)", "anio": 2020, "url": "https://doi.org/10.1097/LGT.0000000000000525"},
                {"nombre": "ACOG — Practice Bulletin No. 179: Breast Cancer Risk Assessment and Screening in Average-Risk Women (Obstet Gynecol)", "anio": 2017, "url": "https://doi.org/10.1097/AOG.0000000000002158"},
                {"nombre": "USPSTF — Screening for Breast Cancer: Recommendation Statement (JAMA)", "anio": 2024, "url": "https://doi.org/10.1001/jama.2024.5534"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b4-planificacion-familiar-nom005",
            "numero": 2,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Planificación familiar y anticoncepción (NOM-005)",
            "subtitulo": "Principios de la NOM-005-SSA2-1993, criterios médicos de elegibilidad de la OMS y actualizaciones CDC USMEC/US SPR 2024, métodos LARC, hormonales combinados/progestágenos y anticoncepción de emergencia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Consejería NOM-005 sin coerción, categorías OMS MEC 1–4 y cambios CDC 2024, LARC (DIU cobre, SIU-LNG, implante), contraindicaciones de estrógenos y emergencia",
            "preguntaInicial": "Una mujer de 37 años que fuma 20 cigarrillos diarios, padece migraña con aura visual ocasional y tuvo una trombosis venosa profunda hace tres años acude a tu consulta pidiendo reiniciar sus pastillas anticonceptivas combinadas porque le ayudaban con el dolor menstrual: ¿qué categoría médica de elegibilidad asignas, qué alternativas LARC son seguras y cómo manejas la analgesia si elige un DIU?",
            "resumen": {
                "intro": "La planificación familiar salva vidas maternas, reduce embarazos no planeados y empodera la autonomía reproductiva. En México, la NOM-005-SSA2-1993 garantiza servicios gratuitos, voluntarios, confidenciales e informados para toda persona en edad reproductiva, incluyendo adolescentes. Como residente R1, debes combinar esa ética de respeto con el dominio preciso de los criterios médicos de elegibilidad de la OMS, las actualizaciones CDC 2024, la eficacia real de los métodos reversibles de acción prolongada (LARC) y la anticoncepción de emergencia.",
                "secciones": [
                    {
                        "titulo": "Marco normativo mexicano (NOM-005-SSA2-1993) y consejería libre de coerción",
                        "rotulos": [
                            "Derechos reproductivos y voluntariedad",
                            "Acceso confidencial en adolescentes",
                            "Criterios para descartar embarazo",
                            "Enfoque de eficacia escalonada",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b4-svg-planificacion-nom005",
                            "Esquema de consejería NOM-005, categorías de elegibilidad OMS/CDC USMEC 2024, selección de métodos LARC frente a combinados y anticoncepción de emergencia.",
                        ),
                        "puntos": [
                            "La NOM-005-SSA2-1993 establece que toda persona tiene derecho a decidir de manera libre, responsable e informada el número y espaciamiento de sus hijos, sin presiones ni discriminación. La consejería incluye mecanismos de acción, eficacia real en uso típico frente a perfecto, beneficios no anticonceptivos, efectos adversos esperables (como cambios en el patrón de sangrado), criterios de retorno, protección nula de los hormonales contra ITS y retorno rápido de la fertilidad.",
                            "En México, los adolescentes tienen derecho a recibir orientación, consejería y métodos anticonceptivos temporales de forma confidencial y respetuosa de su autonomía progresiva; la nuliparidad y la edad joven no contraindican el uso de implante subdérmico ni de dispositivos intrauterinos. Para métodos permanentes (oclusión tubaria bilateral o vasectomía), la norma exige consejería exhaustiva, consentimiento informado firmado y certeza de que se comprendió el carácter definitivo del procedimiento.",
                            "No es obligatorio esperar a la siguiente menstruación para iniciar un método (inicio rápido o quick start) ni exigir un tacto pélvico o citología previos cuando no hay síntomas. Basta aplicar la lista de verificación clínica para estar razonablemente seguros de que no existe embarazo: ausencia de coito desde la última menstruación normal, menos de siete días posmenstruación, lactancia exclusiva con amenorrea menor de seis meses, menos de cuatro semanas posparto o uso correcto de otro método.",
                            "Al presentar opciones conviene ordenarlas desde los métodos más eficaces hasta los menos eficaces, respetando siempre las preferencias de la usuaria sobre sangrado, discreción, deseo futuro de embarazo y vías de administración. Recordar el principio de doble protección: solo el condón externo o interno ofrece barrera comprobada contra VIH y la mayoría de las infecciones de transmisión sexual, por lo que debe promoverse junto con cualquier método de alta eficacia.",
                        ],
                    },
                    {
                        "titulo": "Criterios médicos de elegibilidad (OMS MEC 1–4) y actualizaciones CDC 2024",
                        "rotulos": [
                            "Definición de categorías 1 a 4",
                            "Enfermedad renal crónica (2024)",
                            "Drepanocitosis y lupus en 2024",
                            "Testosterona no es anticoncepción",
                        ],
                        "puntos": [
                            "Los Criterios Médicos de Elegibilidad de la OMS clasifican la seguridad de cada método ante condiciones médicas concretas en cuatro categorías: categoría 1 indica uso sin ninguna restricción; categoría 2 significa que los beneficios superan en general a los riesgos teóricos o probados; categoría 3 señala que los riesgos suelen superar a los beneficios y se evita salvo ausencia de alternativas aceptables; categoría 4 representa un riesgo inaceptable para la salud y constituye contraindicación absoluta.",
                            "La actualización CDC USMEC 2024 incorporó por primera vez la enfermedad renal crónica como categoría independiente, diferenciando síndrome nefrótico activo, hemodiálisis y diálisis peritoneal por el riesgo cardiovascular, trombótico y metabólico elevado. En estos escenarios, los anticonceptivos hormonales combinados presentan restricciones mayores (categoría 3 o 4 según comorbilidad y evento trombótico asociado), por lo que los métodos sin estrógeno y los dispositivos intrauterinos cobran especial valor tras evaluación individual.",
                            "En enfermedad de células falciformes (drepanocitosis), la edición CDC USMEC 2024 elevó los anticonceptivos hormonales combinados a categoría 4 por el riesgo tromboembólico documentado, mientras que el acetato de medroxiprogesterona de depósito (AMPD) se matiza según severidad en categoría 2 o 3. En lupus eritematoso sistémico, la positividad o desconocimiento de anticuerpos antifosfolípidos mantiene a los combinados en categoría 4 y obliga a revisar con cuidado trombocitopenia severa e inmunosupresión antes de indicar DIU o inyectables.",
                            "En el documento compañero CDC US SPR 2024 se añadió un mensaje práctico clave para atención inclusiva: la terapia hormonal de afirmación de género con testosterona NO constituye un método anticonceptivo eficaz. Las personas transgénero, no binarias o de género diverso con útero que reciben testosterona pueden ovular de forma impredecible y lograr un embarazo expuesto a un fármaco teratógeno, por lo que debe ofrecerse consejería anticonceptiva respetuosa y opciones compatibles como DIU, implante o progestágenos.",
                        ],
                    },
                    {
                        "titulo": "Métodos reversibles de acción prolongada (LARC): DIU e implante",
                        "rotulos": [
                            "Implante subdérmico de etonogestrel",
                            "SIU liberador de levonorgestrel",
                            "DIU de cobre T380A",
                            "Analgesia en inserción (US SPR 2024)",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Los métodos LARC eliminan el error de adherencia diaria y son pilares de salud pública preventiva para reducir embarazos no planeados.",
                        ),
                        "puntos": [
                            "Los métodos LARC —implante subdérmico, sistema intrauterino liberador de levonorgestrel (SIU-LNG) y DIU de cobre— muestran tasas de falla menores a uno por cada cien usuarias al año porque no dependen del recuerdo diario. El implante de una varilla con etonogestrel 68 mg dura hasta tres años aprobados (con eficacia clínica reportada incluso mayor en estudios recientes), inhibe la ovulación y espesa el moco cervical; su efecto adverso principal es el sangrado impredecible.",
                            "El SIU-LNG de 52 mg actúa espesando el moco cervical, atrofiando el endometrio y reduciendo drásticamente el volumen menstrual y la dismenorrea, por lo que constituye además un tratamiento de primera línea para sangrado menstrual abundante. Cuenta con aprobación extendida hasta ocho años para anticoncepción. Es seguro en nulíparas, adolescentes y lactancia, y su colocación exige descartar cervicitis purulenta aguda o enfermedad pélvica inflamatoria activa antes de instrumentar el útero.",
                            "El DIU de cobre T380A ofrece diez a doce años de eficacia sin hormonas, generando una reacción inflamatoria local estéril espermicida que impide la fecundación; puede aumentar la cantidad y duración del sangrado menstrual y los cólicos durante los primeros meses. Sus contraindicaciones principales incluyen embarazo, sepsis puerperal o posaborto séptico, sangrado uterino inexplicable sin estudio, cáncer cervical o endometrial activo, infección pélvica activa y distorsión severa de la cavidad uterina.",
                            "La actualización CDC US SPR 2024 reforzó el manejo del dolor durante la colocación del DIU: debe ofrecerse consejería previa y analgesia farmacológica personalizada que puede incluir lidocaína tópica en el cérvix (gel o aerosol) o bloqueo paracervical, además de considerar antiinflamatorios no esteroideos según perfil clínico. Nunca debe realizarse una inserción dolorosa sin validar el malestar de la paciente; ante sangrado irregular con implante se dispone de ciclos cortos de AINEs, anticonceptivos combinados temporales o consejería tranquilizadora.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una adolescente nulípara de 17 años con dismenorrea severa y sangrado menstrual abundante desea un método altamente eficaz y discreto por varios años. ¿Qué opción LARC reúne mejor eficacia y beneficio no anticonceptivo?",
                            "respuesta": "El sistema intrauterino liberador de levonorgestrel (SIU-LNG), ya que la edad joven y la nuliparidad no contraindican su uso, ofrece eficacia superior al 99 % sin depender de adherencia diaria y reduce notablemente el sangrado y el dolor menstrual; siempre conviene ofrecer analgesia en la inserción y recomendar condón para doble protección.",
                        },
                    },
                    {
                        "titulo": "Hormonales combinados y progestágenos: selección y contraindicaciones absolutas",
                        "rotulos": [
                            "Mecanismo y vías combinadas",
                            "Contraindicaciones MEC 4 de estrógenos",
                            "Progestágenos puros y lactancia",
                            "Interacciones farmacológicas críticas",
                        ],
                        "puntos": [
                            "Los anticonceptivos hormonales combinados (orales, parche transdérmico y anillo vaginal) contienen estrógeno (habitualmente etinilestradiol) más una progestina; inhiben el pico de hormona luteinizante y la ovulación, espesan el moco y estabilizan el endometrio. Su eficacia en uso perfecto supera 99 %, pero en uso típico cae cerca de 93 % por olvidos. Mejoran acné, dismenorrea y regularidad del ciclo, y reducen a largo plazo el riesgo de cáncer de ovario y endometrio.",
                            "Antes de prescribir estrógenos deben descartarse contraindicaciones absolutas (MEC categoría 4): migraña con aura a cualquier edad, edad mayor o igual a 35 años con tabaquismo de 15 o más cigarrillos al día, antecedente personal o cuadro actual de tromboembolia venosa o arterial, cardiopatía isquémica o enfermedad vascular cerebral, hipertensión mayor o igual a 160/100 mmHg o con daño vascular, cáncer de mama actual, cirrosis descompensada, hepatoma, lupus con antifosfolípidos y drepanocitosis (USMEC 2024).",
                            "También se contraindican los estrógenos en los primeros 21 días posparto sin lactancia (o primeros 42 días en mujeres con factores de riesgo trombótico) y antes de las seis semanas posparto durante lactancia materna porque incrementan el riesgo venoso y pueden disminuir la producción de leche. Las opciones de solo progestágeno —píldora de desogestrel, drospirenona o noretindrona, inyectable AMPD trimestral, implante y SIU-LNG— evitan el riesgo estrogénico y son seguras durante la lactancia.",
                            "Es indispensable revisar interacciones enzimáticas: fármacos inductores potentes del citocromo hepático como rifampicina, rifabutina, fenitoína, carbamazepina, fenobarbital, topiramato a dosis altas y hierba de San Juan reducen la eficacia de píldoras combinadas, parche, anillo, píldoras de progestágeno e implante. En contraste, el DIU de cobre, el SIU-LNG y el inyectable AMPD mantienen plena eficacia frente a estos inductores; respecto a lamotrigina, los estrógenos disminuyen sus niveles plasmáticos y favorecen crisis.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 39 años en tratamiento con carbamazepina por epilepsia fuma 18 cigarrillos diarios y solicita un anticonceptivo seguro a largo plazo. ¿Qué métodos son categoría 4 y cuáles resultan óptimos?",
                            "respuesta": "Los hormonales combinados (oral, parche y anillo) son categoría 4 por edad >=35 años y tabaquismo >=15 cig/día, y además fallarían por inducción enzimática de carbamazepina (que también reduce eficacia del implante). El DIU de cobre y el SIU-LNG (o AMPD trimestral) son opciones altamente eficaces y libres de esa interacción.",
                        },
                    },
                    {
                        "titulo": "Anticoncepción de emergencia y manejo de olvidos o situaciones especiales",
                        "rotulos": [
                            "DIU de cobre como opción líder",
                            "Acetato de ulipristal 30 mg",
                            "Levonorgestrel 1.5 mg y peso corporal",
                            "Regla de inicio posterior y seguimiento",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Integración neuroendocrina del eje hipotálamo-hipófisis-ovario en la supresión ovulatoria, el retraso de la ovulación y la anticoncepción de emergencia.",
                        ),
                        "puntos": [
                            "La anticoncepción de emergencia previene el embarazo tras una relación sexual sin protección, falla de barrera, olvido anticonceptivo o violencia sexual (NOM-046). Ninguna de sus opciones interrumpe un embarazo ya implantado. El método más eficaz es la colocación del DIU de cobre dentro de los cinco días posteriores al coito de riesgo (o hasta cinco días después de la ovulación estimada), con efectividad superior a 99 % y protección anticonceptiva continua a largo plazo.",
                            "Entre las opciones orales, el acetato de ulipristal en dosis única de 30 mg es un modulador selectivo del receptor de progesterona eficaz hasta las 120 horas (cinco días) posteriores al coito, superando ligeramente al levonorgestrel especialmente entre el tercer y quinto día y en mujeres con mayor índice de masa corporal. Debe recordarse que tras tomar ulipristal se requiere esperar cinco días completos antes de iniciar o reiniciar un anticonceptivo hormonal, usando condón mientras tanto.",
                            "El levonorgestrel en dosis única de 1.5 mg por vía oral (o dos tabletas de 0.75 mg juntas) actúa retrasando o inhibiendo el pico ovulatorio de hormona luteinizante; su máxima eficacia se alcanza en las primeras 72 horas, aunque conserva utilidad parcial hasta las 120 horas. Su efectividad puede disminuir en mujeres con índice de masa corporal elevado (particularmente sobre 26 a 30 kg/m²), por lo que en esos casos se prioriza el DIU de cobre o el ulipristal.",
                            "Si ocurre vómito en las primeras dos horas tras levonorgestrel (o tres horas tras ulipristal), debe repetirse la dosis y considerarse antiemético previo. No debe negarse la anticoncepción de emergencia por edad, paridad ni frecuencia previa; después del episodio se aconseja realizar prueba de embarazo si la menstruación se retrasa más de siete días y aprovechar la consulta para iniciar un método regular seguro, especialmente un LARC si la paciente lo desea.",
                        ],
                    },
                    {
                        "titulo": "Métodos definitivos, seguimiento y manejo de efectos secundarios frecuentes",
                        "rotulos": [
                            "Oclusión tubaria y vasectomía",
                            "Beneficio del cambio de sangrado",
                            "Signos de alarma vasculares",
                            "Consejería de adherencia y citas",
                        ],
                        "puntos": [
                            "La oclusión tubaria bilateral (OTB) y la vasectomía sin bisturí son métodos permanentes altamente eficaces con tasas de falla menores a 0.5 por cada cien usuarios. La vasectomía es un procedimiento ambulatorio más sencillo, económico y seguro que la OTB, pero requiere respaldo anticonceptivo adicional durante aproximadamente tres meses y veinte eyaculaciones hasta confirmar azoospermia en espermatobioscopía. En ambos casos la NOM-005 exige consejería exhaustiva sin presión institucional.",
                            "La causa más frecuente de abandono de los métodos hormonales es el sangrado irregular no esperado, en particular con implante, inyectable AMPD y SIU-LNG durante los primeros tres a seis meses. Anticipar este cambio antes de colocar el método reduce drásticamente la ansiedad y las solicitudes de retiro temprano. La amenorrea inducida por el SIU-LNG o por anticonceptivos continuos es médicamente segura y no implica acumulación de sangre ni daño endometrial.",
                            "Aunque el riesgo absoluto de trombosis en mujeres sanas usuarias de hormonales combinados es bajo, toda usuaria debe conocer las señales de alarma vasculares que requieren atención urgente: dolor torácico súbito o disnea inexplicable, dolor o edema unilateral en pantorrilla, cefalea intensa de inicio brusco o aparición de aura neurológica nueva, déficit motor, alteración visual o ictericia marcada. Ante cualquiera de estos signos se suspende el estrógeno y se evalúa en urgencias.",
                            "El seguimiento ambulatorio no requiere visitas mensuales rígidas ni estudios de laboratorio rutinarios en pacientes sanas: tras iniciar anticoncepción hormonal basta medir la presión arterial basal y ofrecer una visita o contacto de control a los tres meses (o antes si existen dudas o efectos adversos). Para usuarias de métodos LARC se aconseja orientar cómo vigilar ocasionalmente los hilos del DIU y recordar siempre que la paciente puede cambiar o retirar su método en cuanto sus metas reproductivas cambien.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen práctico de elegibilidad y eficacia anticonceptiva (OMS / CDC 2024)",
                    "columnas": ["Método", "Falla uso típico/año", "Duración / Uso", "Contraindicación o alerta clave"],
                    "filas": [
                        ["Implante etonogestrel", "<0.1 %", "3 años (LARC)", "Cáncer de mama actual; sangrado irregular; inductores CYP"],
                        ["SIU-LNG 52 mg", "<0.2 %", "Hasta 8 años (LARC)", "EPI o cervicitis activa; cáncer mama; distorsión uterina"],
                        ["DIU de cobre T380A", "<0.8 %", "10–12 años (LARC)", "Mejor emergencia <=5 d; evita hormonas; aumenta cólico/sangrado"],
                        ["Hormonal combinado (CHC)", "~7 %", "Diario/semanal/mensual", "Cat. 4: migraña c/aura, >=35 a fumadora >=15, TEV, drepanocitosis"],
                        ["Emergencia oral (UAP / LNG)", "Variable según día/IMC", "Dosis única <=120 h", "Tras ulipristal esperar 5 d antes de iniciar hormonas"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir estrógenos combinados a una paciente con migraña con aura, antecedente de tromboembolia venosa, drepanocitosis o >=35 años que fuma >=15 cigarrillos diarios.",
                    "Condicionar el acceso a anticoncepción o a un método LARC a que la paciente esté menstruando, sea multípara, tenga pareja o traiga permiso familiar.",
                    "Colocar un DIU sin descartar cervicitis purulenta aguda o enfermedad pélvica inflamatoria activa ni ofrecer opciones de analgesia durante el procedimiento.",
                    "Asumir que la testosterona en terapia de afirmación de género evita el embarazo y omitir la consejería anticonceptiva en personas con útero.",
                    "Reiniciar anticonceptivos hormonales el mismo día en que se administró acetato de ulipristal, reduciendo mutuamente la eficacia de ambos fármacos.",
                ],
                "perlas": [
                    "En la NOM-005-SSA2-1993 la elección libre, voluntaria, informada y confidencial es un derecho que incluye a adolescentes sin coerción.",
                    "El DIU de cobre colocado hasta 5 días poscoito es el método de anticoncepción de emergencia más eficaz (>99 %) y sigue protegiendo por años.",
                    "CDC USMEC 2024 incorporó la enfermedad renal crónica y pasó los anticonceptivos combinados a categoría 4 en drepanocitosis.",
                    "La nuliparidad y la adolescencia jamás contraindican implante subdérmico ni DIU; los LARC son la opción más eficaz frente al olvido diario.",
                    "Los inductores hepáticos como carbamazepina, rifampicina o fenitoína no reducen la eficacia del DIU de cobre, del SIU-LNG ni del AMPD.",
                    "Tras acetato de ulipristal deben esperarse cinco días completos con preservativo antes de iniciar cualquier anticonceptivo hormonal regular.",
                ],
            },
            "guion": {
                "entrada": "Continuamos el bloque cuatro con planificación familiar y anticoncepción bajo la NOM-005. Revisaremos cómo dar consejería libre de coerción, aplicar las categorías de elegibilidad de la OMS y las novedades CDC 2024, elegir métodos LARC y resolver situaciones de emergencia.",
                "puentes": [
                    "Empecemos por el marco normativo de la NOM-005 y la lista clínica sencilla para iniciar un método hoy mismo sin barreras innecesarias.",
                    "Revisemos las cuatro categorías de elegibilidad de la OMS y las actualizaciones clave del CDC USMEC 2024 en enfermedad renal, drepanocitosis y testosterona.",
                    "Entremos a los campeones de la eficacia: el implante subdérmico, el SIU de levonorgestrel, el DIU de cobre y la analgesia recomendada en la inserción.",
                    "Analicemos ahora los hormonales combinados, sus contraindicaciones absolutas categoría cuatro y las interacciones hepáticas que provocan fallas.",
                    "Repasemos la anticoncepción de emergencia: por qué el DIU de cobre es superior y la regla de los cinco días con acetato de ulipristal.",
                    "Cerremos con los métodos definitivos, el manejo empático del sangrado irregular y las señales vasculares que obligan a suspender estrógenos.",
                ],
                "cierre": "Anticoncepción de excelencia significa respetar las metas de cada paciente, dominar las contraindicaciones reales y quitar barreras innecesarias para ofrecer métodos seguros y altamente eficaces.",
            },
            "tarjetas": [
                card("¿Qué significan las categorías 1, 2, 3 y 4 de los Criterios Médicos de Elegibilidad (MEC) de la OMS para anticonceptivos?", "1: sin restricción; 2: ventajas superan riesgos teóricos/probados; 3: riesgos suelen superar ventajas salvo falta de alternativas; 4: riesgo inaceptable (contraindicación absoluta)."),
                card("¿Qué nueva condición médica mayor añadió el CDC en su actualización USMEC 2024 con implicaciones sobre hormonales combinados?", "La enfermedad renal crónica (incluyendo síndrome nefrótico actual, hemodiálisis y diálisis peritoneal) por su riesgo vascular, metabólico y trombótico elevado."),
                card("¿Cómo reclasificó el CDC USMEC 2024 los anticonceptivos hormonales combinados en pacientes con enfermedad de células falciformes (drepanocitosis)?", "Los elevó a categoría 4 (contraindicados) debido al riesgo incrementado de eventos tromboembólicos; se prefieren opciones sin estrógeno."),
                card("¿Qué recomendación clave incluye el CDC US SPR 2024 respecto a las personas con útero que utilizan testosterona como terapia de afirmación de género?", "Que la testosterona no es anticoncepción y resulta teratógena; puede haber ovulación y embarazo, por lo que debe ofrecerse consejería y métodos compatibles."),
                card("¿Qué medidas analgésicas recomendó explícitamente el CDC US SPR 2024 ofrecer durante la colocación de un dispositivo intrauterino?", "Anestésicos locales como lidocaína tópica en el cérvix (gel o aerosol) o bloqueo paracervical, dentro de una consejería centrada en la paciente."),
                card("¿Por qué no es necesario esperar a la siguiente menstruación para iniciar un método anticonceptivo en una consulta ambulatoria?", "Porque con una lista clínica que descarte embarazo razonablemente se aplica inicio rápido (quick start), evitando embarazos no planeados mientras se espera el sangrado."),
                card("Enumera cinco contraindicaciones absolutas (MEC 4) para prescribir anticonceptivos hormonales combinados con estrógeno.", "Migraña con aura a cualquier edad, >=35 años fumando >=15 cig/día, TEV/TEP previa o actual, hipertensión >=160/100 mmHg, cáncer de mama actual (también drepanocitosis y <21 días posparto)."),
                card("¿Cuál es la duración anticonceptiva aprobada actual del SIU de levonorgestrel de 52 mg, del implante de etonogestrel y del DIU de cobre T380A?", "SIU-LNG 52 mg hasta 8 años, implante subdérmico de etonogestrel 3 años aprobados (con datos de mayor duración) y DIU de cobre T380A de 10 a 12 años."),
                card("¿Qué métodos anticonceptivos conservan plena eficacia en usuarias de rifampicina, carbamazepina, fenitoína o fenobarbital?", "El DIU de cobre, el SIU liberador de levonorgestrel y el inyectable de acetato de medroxiprogesterona de depósito (AMPD), pues no dependen de niveles sistémicos vulnerables a inducción CYP."),
                card("¿Cuál es el método de anticoncepción de emergencia más eficaz y dentro de qué ventana temporal se coloca?", "El DIU de cobre T380A colocado dentro de los 5 días posteriores al coito de riesgo (o hasta 5 días tras la ovulación estimada), con eficacia superior al 99 %."),
                card("¿Qué precaución temporal debe observarse al iniciar un anticonceptivo hormonal después de administrar acetato de ulipristal 30 mg como emergencia?", "Esperar 5 días completos usando preservativo de respaldo antes de iniciar o reiniciar el hormonal, para evitar antagonismo farmacológico mutuo en el receptor de progesterona."),
                card("¿Qué requisito práctico debe cumplirse tras una vasectomía sin bisturí antes de suspender el método anticonceptivo de respaldo?", "Mantener protección adicional durante aproximadamente 3 meses y unas 20 eyaculaciones hasta obtener una espermatobioscopía de control que confirme azoospermia."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 37 años que fuma 20 cigarrillos diarios, tiene migraña con aura visual y antecedente de trombosis venosa profunda hace tres años desea reiniciar píldoras combinadas. ¿Qué categoría MEC corresponde a los combinados y qué opción LARC resulta más segura?",
                    [
                        ("Categoría 4 para combinados; ofrecer DIU de cobre, SIU-LNG o implante según preferencias de sangrado", True, "Exacto: reúne tres contraindicaciones categoría 4 independientes para estrógenos; el DIU de cobre y los LARC de solo progestágeno evitan el riesgo estrogénico (valorando SIU-LNG/implante según el antecedente trombótico activo o previo)."),
                        ("Categoría 2 para combinados; bastaría cambiar a anillo vaginal", False, "El anillo y el parche contienen estrógeno y comparten el mismo riesgo tromboembólico categoría 4."),
                        ("Categoría 1 para combinados porque la trombosis fue hace tres años", False, "El antecedente personal de TEV mantiene a los hormonales combinados en categoría 4 de forma permanente."),
                        ("Categoría 4 para todos los métodos incluyendo el DIU de cobre y el preservativo", False, "El DIU de cobre y los métodos de barrera son categoría 1 en ese escenario."),
                    ],
                ),
                preg(
                    2,
                    "En una paciente de 26 años con síndrome nefrótico activo por enfermedad renal crónica, conforme a la actualización CDC USMEC 2024, ¿cuál es la consideración más acertada al elegir anticoncepción?",
                    [
                        ("Los anticonceptivos combinados son categoría 1 en cualquier etapa de enfermedad renal crónica", False, "La edición 2024 incorporó la ERC específicamente por el mayor riesgo cardiovascular y trombótico con estrógenos."),
                        ("Debe evaluarse el alto riesgo trombótico y cardiovascular restringiendo estrógenos combinados y privilegiando opciones no estrogénicas como DIU de cobre o SIU-LNG", True, "Correcto: USMEC 2024 añadió síndrome nefrótico, hemodiálisis y diálisis peritoneal como condiciones específicas con mayor cautela hacia CHC."),
                        ("Debe recomendarse únicamente el método del ritmo porque los dispositivos intrauterinos dañan los glomérulos", False, "El DIU no afecta la filtración glomerular y evita embarazos de muy alto riesgo renal."),
                        ("Ninguna mujer con enfermedad renal crónica puede usar anticoncepción", False, "Al contrario: evitar embarazos no planeados en ERC descompensada es prioritario para su seguridad."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de las siguientes parejas de método de anticoncepción de emergencia y ventana de acción es correcta tras una relación sexual sin protección ocurrida hace 96 horas (día 4) en una mujer con IMC de 32 kg/m²?",
                    [
                        ("Levonorgestrel 0.75 mg dosis única porque supera al DIU de cobre a las 96 horas", False, "La dosis correcta es 1.5 mg, su eficacia disminuye tras 72 horas y también con IMC elevado."),
                        ("Ducha vaginal inmediata con agua bicarbonatada y anticonceptivo combinado al día siguiente", False, "Las duchas vaginales son completamente ineficaces e irritantes."),
                        ("DIU de cobre como opción más eficaz (o acetato de ulipristal 30 mg si declina el DIU), evitando depender solo de levonorgestrel", True, "Exacto: en el día 4 e IMC de 32 kg/m², el DIU de cobre mantiene eficacia >99 % y el ulipristal supera claramente al levonorgestrel."),
                        ("Ninguna opción sirve después de 48 horas del coito", False, "Tanto el DIU de cobre como el ulipristal conservan eficacia hasta 120 horas (5 días)."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente de 22 años solicita anticoncepción de emergencia hoy lunes por un preservativo roto el sábado por la noche y desea además iniciar píldoras anticonceptivas combinadas. Si elige acetato de ulipristal 30 mg VO, ¿cuándo debe iniciar las píldoras combinadas?",
                    [
                        ("Mañana martes por la mañana sin método de respaldo", False, "El etinilestradiol y la progestina interfieren con el mecanismo del ulipristal y elevan el riesgo de ovulación."),
                        ("Tomar las píldoras hoy mismo junto con el ulipristal para doble efecto", False, "El antagonismo receptorial reduce la eficacia de la emergencia oral."),
                        ("Hasta dentro de tres meses tras una prueba de embarazo", False, "Retrasar tres meses deja un largo periodo vulnerable a embarazo no planeado."),
                        ("Cinco días después de tomar el ulipristal, usando preservativo de respaldo hasta alcanzar protección hormonal", True, "Correcto: la regla CDC US SPR exige aguardar 5 días completos tras ulipristal antes de iniciar hormonales."),
                    ],
                ),
                preg(
                    5,
                    "Una persona transgénero de 24 años con útero utiliza testosterona semanal desde hace un año y mantiene relaciones vaginales con riesgo de embarazo. ¿Qué información clínica debes darle según CDC US SPR 2024?",
                    [
                        ("Que la testosterona garantiza esterilidad absoluta mientras haya amenorrea", False, "Puede ocurrir ovulación intercurrente y embarazo incluso sin menstruación."),
                        ("Que la testosterona no es anticonceptivo y es teratógena, por lo que conviene elegir un método seguro compatible como DIU o progestágenos", True, "Exacto: recomendación explícita y centrada en la persona del US SPR 2024."),
                        ("Que los DIU están prohibidos en personas que reciben andrógenos", False, "El DIU de cobre y el SIU-LNG son excelentes opciones seguras y discretas."),
                        ("Que solo debe usar estrógenos combinados a dosis alta todos los días", False, "Los estrógenos suelen contradecir los objetivos de afirmación de género de la persona."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer en puerperio de cuatro semanas que practica lactancia materna exclusiva desea iniciar un método anticonceptivo altamente eficaz sin afectar su producción de leche ni elevar su riesgo trombótico. ¿Qué opción debes evitar en este momento?",
                    [
                        ("Anticonceptivos hormonales combinados con etinilestradiol", True, "Exacto: antes de las 6 semanas posparto en lactancia, los estrógenos están contraindicados por riesgo tromboembólico y posible descenso de la producción láctea."),
                        ("Implante subdérmico de etonogestrel", False, "Las opciones de solo progestágeno no interfieren con la lactancia y son seguras."),
                        ("Preservativo externo o interno", False, "No tiene efecto hormonal ni riesgo trombótico alguno."),
                        ("Dispositivo intrauterino tras descartar infección puerperal", False, "La colocación fuera de la ventana de riesgo séptico o tras las 4 semanas es segura y eficaz."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál de las siguientes pacientes con enfermedad médica puede recibir un implante subdérmico o un DIU de cobre pero presenta contraindicación categoría 4 para píldoras combinadas según CDC USMEC 2024?",
                    [
                        ("Una mujer de 25 años con acné leve y presión arterial de 112/70 mmHg", False, "Es categoría 1 para hormonales combinados."),
                        ("Una mujer de 21 años con dismenorrea primaria sin antecedentes personales", False, "No presenta ninguna contraindicación para estrógenos."),
                        ("Una mujer de 27 años con enfermedad de células falciformes (drepanocitosis)", True, "Exacto: en USMEC 2024 los hormonales combinados se reclasificaron a categoría 4 en drepanocitosis por riesgo trombótico."),
                        ("Una mujer de 30 años con fibroadenoma mamario benigno confirmado", False, "La patología mamaria benigna es categoría 1 para anticonceptivos hormonales."),
                    ],
                ),
                preg(
                    8,
                    "Al preparar la inserción de un SIU-LNG en una mujer de 23 años nulípara en consulta externa, ¿qué medida de seguridad previa y qué apoyo de confort son prioritarios?",
                    [
                        ("Exigir permiso de su pareja y colocar sin analgesia porque es rápido", False, "Viola la autonomía reproductiva y desatiende las recomendaciones de analgesia US SPR 2024."),
                        ("Descartar embarazo y cervicitis/EPI activa, explicar el cambio esperable de sangrado y ofrecer lidocaína tópica cervical o bloqueo paracervical", True, "Correcto: combina seguridad microbiológica y descartar gestación con el manejo moderno del dolor y consejería anticipatoria."),
                        ("Solicitar tomografía pélvica obligatoria antes de colocar cualquier dispositivo", False, "No existe indicación rutinaria de imagen previa para colocar un DIU en paciente sana."),
                        ("Administrar antibiótico intravenoso de amplio espectro por siete días", False, "No se recomienda profilaxis antibiótica rutinaria para inserción de DIU."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Consejería posparto, lactancia y cambio posterior por epilepsia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude a revisión posparto de 4 semanas una mujer de 29 años que lacta exclusivamente a su bebé, niega fiebre o secreción fétida y desea evitar embarazo al menos cuatro años. Pregunta por las pastillas combinadas que tomaba antes del embarazo. ¿Qué le recomiendas?",
                        "opciones": [
                            {"t": "Reiniciar hoy mismo píldoras con etinilestradiol por ser las que ya conoce", "ok": False, "ir": "n1", "fb": "Contraindicado a las 4 semanas posparto durante lactancia por riesgo de TEV y reducción láctea."},
                            {"t": "Explicar por qué evitar estrógenos antes de las 6 semanas posparto y ofrecer LARC compatible con lactancia (SIU-LNG, DIU de cobre o implante) o progestágeno solo, promoviendo condón para ITS", "ok": True, "ir": "n2", "fb": "Consejería exacta según OMS MEC y NOM-005: prioriza seguridad trombótica, lactancia y metas de espaciamiento."},
                            {"t": "Decirle que debe esperar seis meses sin método porque la lactancia siempre protege", "ok": False, "ir": "n1", "fb": "La lactancia solo protege bajo criterios estrictos de amenorrea y lactancia exclusiva; esperar deja riesgo real."},
                        ],
                    },
                    "n2": {
                        "texto": "La paciente elige colocarse un SIU-LNG de 52 mg hoy mismo, pero teme mucho el dolor de la inserción porque escuchó relatos en redes sociales. ¿Qué haces antes de colocarlo?",
                        "opciones": [
                            {"t": "Descartar embarazo con lista clínica y signos de infección cervical/pélvica, validar su temor y ofrecer lidocaína tópica cervical o bloqueo paracervical (CDC US SPR 2024)", "ok": True, "ir": "n3", "fb": "Excelente manejo centrado en la persona: reduces dolor y ansiedad siguiendo la evidencia más reciente."},
                            {"t": "Asegurarle que no duele nunca y no ofrecer ninguna analgesia", "ok": False, "ir": "n2", "fb": "Minimiza una experiencia real y omite recomendaciones oficiales de control del dolor."},
                            {"t": "Posponer la colocación hasta el regreso de la menstruación dentro de un año", "ok": False, "ir": "n2", "fb": "No es necesario esperar a menstruar si se descarta embarazo y patología infecciosa."},
                        ],
                    },
                    "n3": {
                        "texto": "Un año después la paciente inicia carbamazepina por epilepsia focal y acude preocupada preguntando si el medicamento bloqueará su SIU-LNG y si debe retirárselo. ¿Qué le respondes?",
                        "opciones": [
                            {"t": "Que lo retire de inmediato porque carbamazepina destruye el dispositivo", "ok": False, "ir": "n3", "fb": "Error: los inductores enzimáticos no afectan el mecanismo intrauterino local del SIU-LNG."},
                            {"t": "Que cambie el SIU-LNG por píldoras combinadas de baja dosis", "ok": False, "ir": "n3", "fb": "Las píldoras combinadas sí pierden eficacia drásticamente por inducción CYP de la carbamazepina."},
                            {"t": "Tranquilizarla explicando que el SIU-LNG actúa localmente y conserva plena eficacia frente a inductores hepáticos como carbamazepina, a diferencia de las píldoras o el implante", "ok": True, "ir": "fin", "fb": "Cierre perfecto: evitas un retiro innecesario y proteges a la paciente de un embarazo expuesto a un fármaco antiepiléptico teratogénico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tema 2 completado. Dominas la consejería NOM-005, los criterios OMS y CDC USMEC/US SPR 2024, los métodos LARC, sus interacciones y la anticoncepción de emergencia.",
                    },
                },
            },
            "guias": [
                {"nombre": "CDC — U.S. Medical Eligibility Criteria for Contraceptive Use (USMEC), 2024 (MMWR)", "anio": 2024, "url": "https://doi.org/10.15585/mmwr.rr7304a1"},
                {"nombre": "CDC — U.S. Selected Practice Recommendations for Contraceptive Use (US SPR), 2024 (MMWR)", "anio": 2024, "url": "https://doi.org/10.15585/mmwr.rr7303a1"},
                {"nombre": "OMS — Medical Eligibility Criteria for Contraceptive Use, 5.ª edición", "anio": 2015, "url": "https://www.who.int/publications/i/item/9789241549158"},
                {"nombre": "ACOG — Practice Bulletin No. 186: Long-Acting Reversible Contraception (Obstet Gynecol)", "anio": 2017, "url": "https://doi.org/10.1097/AOG.0000000000002350"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b4-infecciones-tracto-genital-its",
            "numero": 3,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Infecciones del tracto genital inferior e ITS",
            "subtitulo": "Vaginitis (candidiasis, vaginosis bacteriana y tricomoniasis), cervicitis por Chlamydia y Neisseria (CDC STI 2021), sífilis, herpes genital y enfermedad pélvica inflamatoria",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Diferenciación de vaginitis (pH, Amsel/Nugent, fresco/KOH), esquemas CDC 2021 para cervicitis (NAAT), algoritmos de sífilis y herpes, y criterios de EPI",
            "preguntaInicial": "Una mujer de 24 años con nueva pareja sexual refiere flujo fétido, dolor hipogástrico de tres días, dispareunia profunda y temperatura de 38.4 °C; en la exploración observas secreción endocervical mucopurulenta y dolor intenso a la movilización del cérvix: ¿cómo confirmas el diagnóstico sindrómico y etiológico, qué esquema antimicrobiano de CDC STI 2021 inicias hoy y qué criterios definen si requiere hospitalización?",
            "resumen": {
                "intro": "El flujo vaginal anormal, las úlceras genitales y el dolor pélvico agudo figuran entre los motivos de consulta más frecuentes en ginecología ambulatoria y urgencias. Distinguir con precisión una vaginitis benigna de una cervicitis por patógenos de transmisión sexual o de una enfermedad pélvica inflamatoria incipiente evita complicaciones graves como infertilidad tubaria, embarazo ectópico, dolor pélvico crónico y transmisión perinatal. Este tema sintetiza los esquemas terapéuticos vigentes de las guías CDC 2021 y OMS.",
                "secciones": [
                    {
                        "titulo": "Vaginitis frecuentes: candidiasis, vaginosis bacteriana y tricomoniasis",
                        "rotulos": [
                            "Candidiasis vulvovaginal",
                            "Vaginosis bacteriana (Amsel y Nugent)",
                            "Tricomoniasis y manejo de pareja",
                            "Diagnóstico en el punto de atención",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b4-svg-infecciones-its",
                            "Algoritmo comparativo de las tres vaginitis principales, cervicitis por NAAT, algoritmos de sífilis y herpes genital, y enfermedad pélvica inflamatoria.",
                        ),
                        "puntos": [
                            "La candidiasis vulvovaginal (causada mayoritariamente por Candida albicans) cursa con prurito vulvar intenso, ardor, dispareunia superficial y secreción blanquecina grumosa adherente sin mal olor. El pH vaginal permanece normal (menor o igual a 4.5) y la microscopía con hidróxido de potasio al 10 % revela pseudohifas, hifas o esporas en gemación. En casos no complicados se trata con fluconazol 150 mg vía oral en dosis única o azoles tópicos de tres a siete días; en embarazo se prefieren únicamente azoles tópicos.",
                            "La vaginosis bacteriana refleja una disbiosis con pérdida de lactobacilos protectores y sobrecrecimiento de Gardnerella vaginalis y anaerobios. Clínicamente se diagnostica con tres de cuatro criterios de Amsel: secreción homogénea blanco-grisácea, pH mayor de 4.5, prueba de aminas positiva (olor a pescado con hidróxido de potasio) y presencia de más de 20 % de células clave (clue cells). En laboratorio, la tinción de Gram con puntaje de Nugent de 7 a 10 confirma el diagnóstico; se trata con metronidazol 500 mg vía oral cada 12 horas por siete días o gel intravaginal.",
                            "La tricomoniasis es una infección de transmisión sexual producida por el protozoo flagelado Trichomonas vaginalis. Produce descarga espumosa amarillo-verdosa fétida, irritación vulvar, puntilleo petequial en el cérvix (cérvix en fresa) y pH mayor de 4.5. Aunque el examen en fresco detecta protozoos móviles, las pruebas de amplificación de ácidos nucleicos (NAAT) son el estándar de mayor sensibilidad. El régimen preferido en mujeres según CDC 2021 es metronidazol 500 mg vía oral cada 12 horas por siete días —más eficaz que la dosis única— junto con tratamiento simultáneo de la pareja sexual.",
                            "La medición del pH en las paredes laterales vaginales (evitando el moco cervical y la sangre) y la microscopía directa permiten resolver la mayoría de las vaginitis durante la misma visita. No debe tratarse rutinariamente a la pareja asintomática en candidiasis ni en vaginosis bacteriana, mientras que en tricomoniasis es obligatorio notificar, tratar a todas las parejas recientes, recomendar abstinencia hasta completar el esquema y resolver síntomas, y repetir la prueba en tres meses por la alta tasa de reinfección.",
                        ],
                    },
                    {
                        "titulo": "Cervicitis mucopurulenta: Chlamydia trachomatis y Neisseria gonorrhoeae",
                        "rotulos": [
                            "Cuadro clínico y sospecha",
                            "Diagnóstico mediante NAAT",
                            "Esquemas CDC STI 2021",
                            "Notificación y re-tamizaje",
                        ],
                        "puntos": [
                            "La cervicitis se sospecha ante secreción endocervical mucopurulenta visible en el orificio cervical externo o friabilidad sostenida con sangrado fácil al roce suave del hisopo. No obstante, una proporción sustancial de infecciones por Chlamydia trachomatis y Neisseria gonorrhoeae en mujeres es completamente asintomática, lo que justifica el tamizaje anual en mujeres sexualmente activas menores de 25 años y en mayores con factores de riesgo como nueva o múltiples parejas.",
                            "Las pruebas de amplificación de ácidos nucleicos (NAAT) en hisopado vaginal (incluso autotoma), endocervical o primera orina constituyen el estándar diagnóstico por su excelente sensibilidad y especificidad; además, ante sospecha de infección extragenital deben solicitarse tomas faríngeas o rectales según las prácticas sexuales referidas. Si se identifica gonorrea, se recomienda cultivar muestras ante falla terapéutica para evaluar susceptibilidad antimicrobiana frente a resistencias crecientes.",
                            "Según las guías CDC STI 2021, el tratamiento de primera línea para clamidia en no embarazadas cambió a doxiciclina 100 mg vía oral cada 12 horas por siete días (superando a azitromicina en infecciones rectales coexistentes); en el embarazo se prefiere azitromicina 1 g vía oral en dosis única. Para gonorrea no complicada urogenital, rectal o faríngea se indica ceftriaxona 500 mg intramuscular en dosis única (o 1 g si el peso corporal es igual o mayor a 150 kg), añadiendo doxiciclina si no se ha descartado coinfección por clamidia.",
                            "Toda paciente tratada por cervicitis o gonorrea/clamidia debe abstenerse de relaciones sexuales sin protección durante siete días tras la dosis única o hasta concluir el esquema de siete días y resolver síntomas. Se debe notificar y tratar a todas las parejas sexuales de los últimos 60 días, ofrecer tamizaje simultáneo de VIH y sífilis, y programar re-tamizaje a los tres meses para detectar reinfecciones (no como prueba de curación temprana, salvo en embarazo o gonorrea faríngea).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 22 años no embarazada de 68 kg obtiene un resultado positivo en NAAT para Neisseria gonorrhoeae y negativo para Chlamydia trachomatis. ¿Qué esquema específico indica la guía CDC STI 2021?",
                            "respuesta": "Ceftriaxona 500 mg intramuscular en dosis única (sin añadir azitromicina ni doxiciclina porque ya se descartó clamidia mediante NAAT). Además, tamizaje de VIH/sífilis, tratamiento de parejas y re-tamizaje a los tres meses.",
                        },
                    },
                    {
                        "titulo": "Sífilis y diagnóstico diferencial de úlceras genitales",
                        "rotulos": [
                            "Presentaciones clínicas de sífilis",
                            "Algoritmo serológico dual",
                            "Penicilina G benzatínica por etapa",
                            "Herpes genital (VHS-1 y VHS-2)",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Correlación entre foco mucocutáneo, diseminación linfática y selección dirigida de antimicrobianos frente a patógenos bacterianos y virales.",
                        ),
                        "puntos": [
                            "La sífilis primaria causada por Treponema pallidum se caracteriza por un chancro único, indoloro, limpio e indurado acompañado de linfadenopatía inguinal bilateral no dolorosa, que desaparece espontáneamente en semanas aunque la infección persiste. La sífilis secundaria aparece meses después con exantema maculopapular que afecta palmas y plantas, condilomas planos altamente contagiosos en zona anogenital y síntomas constitucionales. Cualquier úlcera genital en consulta exige descartar sífilis sin guiarse solo por el dolor.",
                            "El diagnóstico serológico exige combinar una prueba no treponémica (VDRL o RPR, cuyos títulos cuantitativos permiten vigilar respuesta al tratamiento y detectar reinfección) con una prueba treponémica específica (FTA-ABS o TP-PA, que suele permanecer positiva de por vida). En el algoritmo tradicional se tamiza con VDRL/RPR y se confirma con treponémica; en el inverso se tamiza primero con inmunoensayo treponémico y se cuantifica después con RPR/VDRL.",
                            "La penicilina G benzatínica es el tratamiento insustituible por etapa: en sífilis primaria, secundaria o latente temprana (menor de un año) se administra una dosis única de 2.4 millones de unidades internacionales por vía intramuscular; en sífilis latente tardía o de duración desconocida se aplican 2.4 millones cada semana durante tres semanas consecutivas. Debe advertirse sobre la reacción de Jarisch-Herxheimer (fiebre y mialgias en 24 horas). En gestantes alérgicas a penicilina la desensibilización es obligatoria porque no existe alternativa eficaz para el feto.",
                            "El herpes genital (VHS-1 o VHS-2) es la causa más común de úlceras genitales dolorosas: inicia con vesículas agrupadas sobre base eritematosa que evolucionan a úlceras poco profundas con ardor y adenopatías dolorosas. El diagnóstico preferido sobre lesión activa es NAAT específica de tipo (la serología rutinaria no se recomienda para tamizaje general). El primer episodio se trata con aciclovir 400 mg vía oral cada 8 horas o valaciclovir 1 g cada 12 horas durante siete a diez días; en recurrencias frecuentes puede ofrecerse terapia supresora diaria.",
                        ],
                    },
                    {
                        "titulo": "Enfermedad pélvica inflamatoria (EPI): criterios diagnósticos y manejo",
                        "rotulos": [
                            "Criterios mínimos CDC 2021",
                            "Criterios adicionales y específicos",
                            "Criterios de hospitalización",
                            "Esquemas ambulatorio y parenteral",
                        ],
                        "puntos": [
                            "La enfermedad pélvica inflamatoria representa una infección polimicrobiana ascendente (clamidia, gonorrea, anaerobios y flora vaginal alterada) hacia endometrio, trompas y peritoneo pélvico. Dado el riesgo de secuelas irreversibles (infertilidad tubaria, embarazo ectópico y dolor crónico), las guías CDC 2021 mantienen un umbral bajo para tratar empíricamente en mujeres jóvenes sexualmente activas con dolor pélvico o hipogástrico que presenten al menos un criterio mínimo: dolor a la movilización cervical, sensibilidad uterina o sensibilidad anexial.",
                            "Los criterios adicionales refuerzan el diagnóstico sin ser indispensables para iniciar antibióticos: temperatura oral mayor de 38.3 °C, secreción cervical o vaginal mucopurulenta anormal, abundantes leucocitos en microscopía en fresco, velocidad de sedimentación globular o proteína C reactiva elevadas y documentación de gonorrea o clamidia. Los criterios definitivos incluyen endometritis por biopsia, ultrasonido o resonancia mostrando trompas engrosadas con líquido o absceso tubo-ovárico, o hallazgos laparoscópicos típicos.",
                            "Se debe hospitalizar e iniciar terapia parenteral cuando no pueden excluirse emergencias quirúrgicas como apendicitis o torsión ovárica, en presencia de embarazo, absceso tubo-ovárico, enfermedad clínica grave (fiebre alta, náusea, vómito o incapacidad de tolerar la vía oral) o falta de mejoría tras 72 horas de tratamiento ambulatorio. Antes de iniciar antibióticos en toda mujer en edad reproductiva es obligatorio realizar una prueba de embarazo para descartar ectópico.",
                            "El esquema ambulatorio estándar CDC 2021 consiste en ceftriaxona 500 mg intramuscular en dosis única (1 g si pesa >=150 kg), más doxiciclina 100 mg vía oral cada 12 horas durante 14 días, más metronidazol 500 mg vía oral cada 12 horas durante 14 días —este último ya añadido rutinariamente por la alta frecuencia de anaerobios y vaginosis asociada—. Para pacientes hospitalizadas se emplea ceftriaxona intravenosa más doxiciclina más metronidazol (o cefoxitina/cefotetán más doxiciclina), pasando a vía oral tras 24 a 48 horas de mejoría clínica sostenida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 25 años con prueba de embarazo negativa presenta dolor hipogástrico, temperatura de 37.9 °C, tolera bien la vía oral, no muestra masa anexial en ultrasonido y tiene dolor claro a la movilización cervical. ¿Por qué el esquema ambulatorio CDC 2021 incluye ahora metronidazol además de ceftriaxona y doxiciclina?",
                            "respuesta": "Porque el ensayo ACE demostró que añadir metronidazol 500 mg c/12 h por 14 días mejora la erradicación de anaerobios endometriales, reduce la vaginosis bacteriana coexistente y disminuye la sensibilidad pélvica residual respecto a ceftriaxona más doxiciclina aisladas.",
                        },
                    },
                    {
                        "titulo": "Complicaciones agudas, embarazo y vigilancia de sepsis pélvica",
                        "rotulos": [
                            "Absceso tubo-ovárico y drenaje",
                            "Síndrome de Fitz-Hugh-Curtis",
                            "Particularidades en embarazo",
                            "Vigilancia de sepsis y choque",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Reconocimiento temprano de disfunción orgánica y progresión endotelial ante enfermedad pélvica inflamatoria grave o absceso tubo-ovárico roto.",
                        ),
                        "puntos": [
                            "El absceso tubo-ovárico (ATO) complica alrededor de 15 a 30 % de las pacientes hospitalizadas por EPI. Si la paciente está hemodinámicamente estable y el absceso mide menos de 7 a 9 centímetros sin sospecha de ruptura, suele responder a antibióticos parenterales de amplio espectro bajo observación estrecha por 48 a 72 horas. Si persiste fiebre, crece la masa o fracasa el manejo médico, se indica drenaje guiado por imagen o laparoscopía; la sospecha de ruptura exige cirugía urgente.",
                            "Alrededor de 5 a 10 % de los casos de EPI desarrollan perihepatitis gonocócica o por clamidia (síndrome de Fitz-Hugh-Curtis), caracterizada por dolor intenso en cuadrante superior derecho agravado con la inspiración y adherencias en «cuerda de violín» entre la cápsula hepática y la pared anterior. Puede imitar colecistitis aguda o pielonefritis derecha, por lo que explorar el contexto ginecológico y el tacto bimanual evita colecistectomías innecesarias.",
                            "En el embarazo están contraindicadas las tetraciclinas (doxiciclina) y fluoroquinolonas por toxicidad ósea o fetal; por ello, la clamidia se trata con azitromicina 1 g dosis única y el metronidazol puede emplearse cuando está indicado en vaginosis sintomática o tricomoniasis. El diagnóstico oportuno de sífilis materna y el tratamiento con penicilina G benzatínica al menos 30 días antes del parto previenen de manera drástica la sífilis congénita y el óbito fetal.",
                            "Aunque la mayoría de las EPI ambulatorias evolucionan favorablemente, el residente debe detectar precozmente señales de sepsis pélvica: hipotensión, taquicardia persistente, taquipnea, alteración del estado mental, oliguria, lactato elevado o abdomen rígido con rebote. Estas pacientes requieren reanimación hemodinámica, antibióticos intravenosos en la primera hora, hemocultivos, imagen pélvica inmediata y control quirúrgico o intervencionista del foco sin demora para reducir mortalidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con EPI hospitalizada bajo ceftriaxona, doxiciclina y metronidazol mantiene fiebre de 39 °C, presión de 84/52 mmHg, dolor abdominal difuso con rebote y un absceso tubo-ovárico previo de 8 cm en el ultrasonido. ¿Cuál es la sospecha y prioridad inmediata?",
                            "respuesta": "Ruptura de absceso tubo-ovárico con choque séptico. La prioridad inmediata es reanimación con cristaloides balanceados, escalamiento de antibióticos de amplio espectro si corresponde, vasopresores si persiste hipotensión e intervención quirúrgica urgente para lavado y control del foco.",
                        },
                    },
                    {
                        "titulo": "Prevención de reinfecciones, VIH y comunicación centrada en la paciente",
                        "rotulos": [
                            "Tamizaje simultáneo obligatorio",
                            "Manejo de parejas y EPT",
                            "Revisión a 72 horas y 3 meses",
                            "Comunicación sin estigma",
                        ],
                        "puntos": [
                            "La presencia de cualquier ITS inflamatoria o ulcerativa multiplica la probabilidad de adquisición o transmisión de VIH al alterar la barrera epitelial y reclutar células inmunitarias blanco. Por esta razón, ante todo diagnóstico de sífilis, gonorrea, clamidia, tricomoniasis, herpes o EPI debe ofrecerse sistemáticamente prueba de VIH (y hepatitis B o C según riesgo), además de asesorar sobre profilaxis preexposición (PrEP) cuando existan exposiciones repetidas de riesgo.",
                            "Romper la cadena de transmisión requiere notificar de forma confidencial y respetuosa a las parejas sexuales recientes (60 días previos en clamidia, gonorrea o tricomoniasis; más tiempo en sífilis según etapa). El tratamiento acelerado de parejas (cuando la regulación local lo permite) es particularmente eficaz en clamidia y gonorrea para evitar reinfecciones en cascada, siempre aconsejando abstinencia sexual hasta que todos los involucrados completen su tratamiento.",
                            "Toda paciente con EPI tratada de forma ambulatoria debe revalorarse clínicamente en un plazo máximo de 72 horas para confirmar defervescencia, mejoría del dolor y adherencia a la doxiciclina y al metronidazol; si no mejora, se hospitaliza para reevaluar imagen y cambiar a vía parenteral. Además, en clamidia, gonorrea y tricomoniasis se programa un nuevo tamizaje con NAAT a los tres meses del tratamiento para detectar reinfecciones tempranas.",
                            "Hablar de infecciones de transmisión sexual con empatía y sin juicios morales determina que la paciente confíe sus síntomas, nombre posibles contactos y regrese a seguimiento. Evitar términos culpabilizantes, respetar la confidencialidad y entregar instrucciones escritas claras sobre la dosis exacta, intolerancia gástrica al metronidazol (advertir además evitar alcohol durante el tratamiento y hasta 24 a 72 horas después) y señales de alarma fortalecen la adherencia clínica.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Esquemas de primera línea en tracto genital inferior e ITS (CDC STI 2021)",
                    "columnas": ["Entidad", "Diagnóstico clave", "Primera línea (no embarazada)", "Nota clínica esencial"],
                    "filas": [
                        ["Candidiasis", "pH <=4.5; hifas en KOH 10 %", "Fluconazol 150 mg VO DU o azol tópico", "En embarazo usar solo azoles tópicos"],
                        ["Vaginosis bacteriana", "Amsel >=3/4 o Nugent 7–10", "Metronidazol 500 mg VO c/12 h × 7 d", "No tratar pareja asintomática rutinaria"],
                        ["Tricomoniasis", "pH >4.5; móvil en fresco / NAAT", "Metronidazol 500 mg VO c/12 h × 7 d", "Obligatorio tratar pareja; re-tamizaje 3 m"],
                        ["Clamidia / Gonorrea", "NAAT vaginal, cervical u orina", "Doxi 100 c/12 h × 7 d / Ceftriax 500 IM", "Embarazo clamidia: azitro 1 g VO DU"],
                        ["EPI ambulatoria", "Dolor cervical/uterino/anexial", "Ceftriax 500 IM + Doxi + Metro × 14 d", "Revalorar 72 h; ingresar si ATO o gestación"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar doxiciclina o fluoroquinolonas a una paciente embarazada con infección por clamidia o sospecha de enfermedad pélvica inflamatoria.",
                    "Omitir el metronidazol en el esquema ambulatorio de EPI o tratar la tricomoniasis femenina sin tratar simultáneamente a la pareja sexual.",
                    "Utilizar un sustituto distinto a la penicilina en una embarazada con sífilis sin realizar protocolo de desensibilización hospitalaria.",
                    "Confiar en la ausencia de dolor para descartar sífilis en una úlcera genital o retrasar la prueba de embarazo ante una sospecha de EPI.",
                    "Demorar la cirugía urgente ante una paciente con absceso tubo-ovárico, hipotensión, taquicardia refractaria y signos de abdomen agudo peritoneal.",
                ],
                "perlas": [
                    "El pH vaginal separa rápido: <=4.5 orienta a candidiasis; >4.5 orienta a vaginosis bacteriana o tricomoniasis.",
                    "En vaginosis bacteriana, la tríada práctica en consultorio (pH >4.5, olor a aminas y células clave) supera a basarse solo en el aspecto del flujo.",
                    "CDC STI 2021 prefiere doxiciclina 7 días sobre azitromicina para clamidia y ceftriaxona 500 mg IM dosis única para gonorrea (<150 kg).",
                    "Las pruebas de amplificación de ácidos nucleicos (NAAT) son el estándar más sensible para clamidia, gonorrea y tricomoniasis.",
                    "Toda EPI ambulatoria lleva triple cobertura (ceftriaxona, doxiciclina y metronidazol) y cita obligatoria de revaloración en 72 horas.",
                    "La reacción de Jarisch-Herxheimer tras penicilina no es alergia: se maneja con soporte y jamás obliga a suspender el tratamiento.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tema tres del bloque cuatro: infecciones del tracto genital inferior e infecciones de transmisión sexual. Repasaremos el diagnóstico de las tres vaginitis, los esquemas vigentes CDC 2021 para cervicitis y EPI, sífilis, herpes genital y cuándo hospitalizar.",
                "puentes": [
                    "Empecemos en el consultorio diferenciando candidiasis, vaginosis bacteriana y tricomoniasis usando el pH, los criterios de Amsel y la microscopía.",
                    "Revisemos la cervicitis por clamidia y gonorrea, por qué mandan las pruebas de amplificación de ácidos nucleicos y los cambios de CDC 2021.",
                    "Pasemos a las úlceras genitales: el algoritmo serológico dual de la sífilis, la penicilina benzatínica por etapa y el manejo del herpes genital.",
                    "Entremos a la enfermedad pélvica inflamatoria: sus criterios mínimos, cuándo ingresar y la nueva triple cobertura ambulatoria con metronidazol.",
                    "Revisemos las complicaciones agudas como el absceso tubo-ovárico, Fitz-Hugh-Curtis, los cuidados en embarazo y la alarma de sepsis pélvica.",
                    "Cerremos con la prevención de reinfecciones, el tamizaje simultáneo de VIH y la comunicación empática sin estigma.",
                ],
                "cierre": "Un buen diagnóstico de ITS evita cicatrices tubarias, transmisión perinatal y reinfecciones: mide el pH, confía en las NAAT, aplica CDC 2021 con triple esquema en EPI y nunca olvides tratar a las parejas.",
            },
            "tarjetas": [
                card("¿Cómo ayudan el pH vaginal y la prueba de hidróxido de potasio al 10 % a diferenciar candidiasis de vaginosis bacteriana?", "Candidiasis conserva pH <=4.5 y muestra pseudohifas/esporas sin olor; vaginosis bacteriana eleva pH >4.5 y libera olor a aminas (pescado) con células clave."),
                card("¿Cuáles son los cuatro criterios de Amsel para diagnosticar vaginosis bacteriana y cuántos se requieren?", "Se requieren al menos 3 de 4: descarga homogénea blanco-grisácea, pH vaginal >4.5, prueba de aminas positiva y >20 % de células clave en microscopía."),
                card("¿Qué puntaje de Nugent en tinción de Gram confirma el diagnóstico de laboratorio de vaginosis bacteriana?", "Un puntaje de 7 a 10 indica vaginosis bacteriana (0–3 es flora normal dominada por lactobacilos y 4–6 flora intermedia)."),
                card("Según las guías CDC STI 2021, ¿qué régimen de primera línea se prefiere actualmente para tricomoniasis en mujeres frente a la dosis única antigua?", "Metronidazol 500 mg vía oral cada 12 horas durante 7 días, que logró tasas de curación superiores a la dosis única de 2 g; además se trata a la pareja."),
                card("¿Cuál es el esquema CDC STI 2021 de primera línea para infección por Chlamydia trachomatis en no embarazadas y cuál en embarazo?", "En no embarazadas: doxiciclina 100 mg VO c/12 h por 7 días. En embarazo: azitromicina 1 g VO en dosis única (doxiciclina contraindicada)."),
                card("¿Cuál es la dosis de ceftriaxona recomendada por CDC STI 2021 para gonorrea no complicada urogenital, rectal o faríngea?", "Ceftriaxona 500 mg intramuscular en dosis única en personas <150 kg de peso (1 g intramuscular en personas >=150 kg)."),
                card("¿Por qué el algoritmo diagnóstico de sífilis requiere tanto una prueba no treponémica (VDRL/RPR) como una prueba treponémica?", "Las no treponémicas evalúan actividad y respuesta terapéutica por títulos pero tienen falsos positivos; las treponémicas confirman especificidad aunque permanecen positivas de por vida."),
                card("¿Qué pauta de penicilina G benzatínica corresponde a sífilis temprana frente a sífilis latente tardía o de duración desconocida?", "Primaria, secundaria o latente temprana (<1 año): 2.4 millones UI IM dosis única. Latente tardía (>1 año) o duración desconocida: 2.4 millones UI IM semanal por 3 dosis."),
                card("¿Qué conducta es obligatoria en una mujer embarazada con sífilis que presenta antecedente real de alergia grave a la penicilina?", "Realizar desensibilización a penicilina en medio hospitalario y completar el esquema correspondiente, pues no existe antibiótico alternativo probado para prevenir sífilis congénita."),
                card("¿Cuáles son los tres criterios mínimos de CDC 2021 que justifican iniciar tratamiento empírico para enfermedad pélvica inflamatoria?", "Dolor a la movilización cervical, sensibilidad uterina o sensibilidad anexial en una mujer sexualmente activa con dolor pélvico/hipogástrico y sin otra causa evidente."),
                card("¿Qué tres antibióticos componen el régimen ambulatorio estándar actual de CDC STI 2021 para enfermedad pélvica inflamatoria?", "Ceftriaxona 500 mg IM dosis única + doxiciclina 100 mg VO c/12 h por 14 días + metronidazol 500 mg VO c/12 h por 14 días."),
                card("¿Cuándo debe programarse el re-tamizaje tras tratar una infección por clamidia, gonorrea o tricomoniasis y cuál es su finalidad?", "A los 3 meses del tratamiento mediante NAAT, para detectar reinfecciones frecuentes (más que para verificar falla terapéutica inicial)."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 26 años refiere flujo grisáceo homogéneo con olor desagradable que empeora tras el coito. En la exploración el pH vaginal es de 5.1, la prueba de aminas resulta positiva y en fresco se observan células epiteliales recubiertas de cocobacilos. ¿Cuál es el diagnóstico y tratamiento de primera línea?",
                    [
                        ("Vaginosis bacteriana; metronidazol 500 mg VO cada 12 horas por 7 días", True, "Exacto: cumple criterios de Amsel (descarga homogénea, pH >4.5, aminas positivas y células clave); el metronidazol por 7 días es primera línea."),
                        ("Candidiasis vulvovaginal; fluconazol 150 mg dosis única", False, "La candidiasis cursa con pH <=4.5, prurito intenso y pseudohifas, no olor a pescado ni pH 5.1."),
                        ("Tricomoniasis confirmada; ceftriaxona 500 mg IM", False, "La ceftriaxona no tiene actividad antiprotozoaria ni se observaron flagelados móviles."),
                        ("Cervicitis gonocócica; azitromicina 1 g para la pareja únicamente", False, "No corresponde ni al síndrome ni al tratamiento actual CDC 2021."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente de 20 años embarazada de 14 semanas resulta positiva en NAAT endocervical para Chlamydia trachomatis y negativa para gonorrea. ¿Qué prescripción es segura y correcta?",
                    [
                        ("Doxiciclina 100 mg VO cada 12 horas por 7 días", False, "La doxiciclina está contraindicada en el embarazo por riesgo fetal."),
                        ("Ciprofloxacino 500 mg VO cada 12 horas por 7 días", False, "Las fluoroquinolonas se evitan durante la gestación."),
                        ("Azitromicina 1 g VO en dosis única con prueba de curación a las 4 semanas", True, "Correcto: en el embarazo azitromicina es la elección segura según CDC 2021, acompañada de prueba de curación y re-tamizaje posterior."),
                        ("Metronidazol 2 g VO dosis única y diferir hasta el parto", False, "Metronidazol no trata clamidia y diferir eleva riesgo de RPM y conjuntivitis neonatal."),
                    ],
                ),
                preg(
                    3,
                    "Acude a consulta un hombre de 28 años cuya pareja de hace 40 días (mujer de 25 años) tuvo úlcera vulvar indolora hace un mes; hoy ambos tienen VDRL positivo 1:64 y TP-PA reactivo, sin síntomas neurológicos. ¿Qué pauta de tratamiento requiere la mujer?",
                    [
                        ("Penicilina G benzatínica 2.4 millones UI IM dosis única", True, "Exacto: corresponde a sífilis temprana (<1 año de evolución documentada), tratable con dosis única de 2.4 MUI IM."),
                        ("Doxiciclina 100 mg VO dosis única", False, "Una dosis única no erradica Treponema pallidum."),
                        ("Ceftriaxona 500 mg IM dosis única", False, "Es esquema para gonorrea, no para sífilis."),
                        ("Aciclovir 400 mg VO cada 8 horas por 10 días", False, "El aciclovir actúa sobre virus herpes, no sobre espiroquetas."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 23 años acude con vesículas y úlceras vulvares múltiples sumamente dolorosas y disuria desde hace tres días; es su primer episodio. ¿Cuál es la mejor prueba confirmatoria y el esquema oral adecuado?",
                    [
                        ("Prueba NAAT específica para VHS tomada de la lesión y valaciclovir 1 g VO cada 12 horas (o aciclovir 400 mg c/8 h) por 7–10 días", True, "Exacto: NAAT sobre lesión activa es el estándar más sensible y los antivirales orales acortan síntomas y excreción viral."),
                        ("VDRL únicamente y penicilina benzatínica sin estudiar herpes", False, "Aunque también se descarta sífilis, el cuadro vesicular doloroso múltiple apunta primero a herpes y requiere antiviral."),
                        ("Tinción de Gram y fluconazol 150 mg dosis única", False, "Fluconazol trata hongos y no tiene acción antiviral."),
                        ("Serología aislada de VHS y esperar un mes sin tratamiento", False, "La serología puede tardar semanas en positivizar y no debe retrasar el manejo del primer episodio."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 24 años con dolor pélvico y diagnóstico ambulatorio de EPI (embarazo negativo, tolera vía oral, sin absceso) recibe ceftriaxona 500 mg IM y doxiciclina. ¿Qué tercer fármaco completa el esquema CDC STI 2021 y qué cita de control debes programar?",
                    [
                        ("Clindamicina tópica y cita en seis meses", False, "No cumple cobertura anaeróbica sistémica ni vigilancia temprana."),
                        ("Azitromicina 500 mg diario por 14 días y cita en dos semanas", False, "Duplica innecesariamente cobertura contra clamidia sin cubrir anaerobios."),
                        ("Fluconazol 150 mg semanal y no requiere control", False, "No actúa sobre bacterias anaerobias ni vaginosis asociada."),
                        ("Metronidazol 500 mg VO cada 12 horas por 14 días y revaloración clínica en 72 horas", True, "Correcto: el metronidazol cubre anaerobios endometriales y la revisión a las 72 h detecta fallas que exigen hospitalización."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál de los siguientes casos de enfermedad pélvica inflamatoria tiene indicación clara de hospitalización para antibióticos parenterales?",
                    [
                        ("Mujer de 27 años no embarazada, afebril, dolor leve y sin vómitos", False, "Es candidata ideal a manejo ambulatorio con cita a las 72 horas."),
                        ("Mujer de 29 años embarazada de 10 semanas con fiebre de 38.6 °C y sospecha de absceso tubo-ovárico", True, "Exacto: tanto el embarazo como la sospecha de ATO y la fiebre alta son criterios formales de ingreso hospitalario."),
                        ("Mujer de 21 años con cervicitis asintomática positiva a clamidia en tamizaje", False, "No es EPI; se trata de forma ambulatoria con doxiciclina oral."),
                        ("Mujer de 33 años con vaginosis bacteriana recurrente sin dolor pélvico", False, "Se maneja en consulta externa con metronidazol."),
                    ],
                ),
                preg(
                    7,
                    "Seis horas después de recibir su primera dosis de penicilina G benzatínica por sífilis secundaria, un paciente refiere fiebre de 38.2 °C, escalofríos y mialgias sin exantema urticariforme ni dificultad respiratoria. ¿Qué fenómeno ocurrió y qué conducta procede?",
                    [
                        ("Anafilaxia tardía mortal; suspender penicilina de por vida", False, "No hay urticaria, broncoespasmo ni hipotensión propios de anafilaxia."),
                        ("Falla inmediata del antibiótico; doblar la dosis ahora", False, "La reacción traduce precisamente la lisis rápida de espiroquetas."),
                        ("Reacción de Jarisch-Herxheimer; explicar que es autolimitada (resuelve en ~24 h) y dar soporte con antipiréticos/analgésicos", True, "Correcto: es una respuesta inflamatoria aguda a la destrucción treponémica que cede con manejo sintomático y no es alergia."),
                        ("Resistencia cruzada a betalactámicos; cambiar a azitromicina", False, "No existe resistencia clínica de T. pallidum a penicilina ni indicación de cambiar de fármaco."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 30 años recibió diagnóstico y tratamiento completo para tricomoniasis sintomática con metronidazol hace una semana. ¿Qué indicación resulta indispensable para evitar la reinfección?",
                    [
                        ("Indicar tratamiento simultáneo a su pareja sexual, abstinencia hasta concluir ambos y re-tamizaje a los 3 meses", True, "Exacto: las parejas suelen portar T. vaginalis de forma asintomática y generan altas tasas de reinfección si no se tratan."),
                        ("Tranquilizarla diciendo que los varones nunca transmiten tricomoniasis", False, "Falso: los varones pueden ser portadores asintomáticos y reinfectar a la pareja."),
                        ("Prescribir duchas vaginales diarias con vinagre durante un mes", False, "Dañan la flora vaginal y no previenen transmisión sexual."),
                        ("Repetir tratamiento solo si aparece fiebre mayor de 39 °C", False, "Muchas reinfecciones son poco sintomáticas y requieren re-tamizaje dirigido a los 3 meses."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Cervicitis, enfermedad pélvica inflamatoria y evolución a síndrome de Fitz-Hugh-Curtis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 24 años con nueva pareja hace un mes, dolor hipogástrico de 3 días, secreción amarillenta, temperatura de 38.4 °C y tolerancia oral conservada. En especuloscopía ves secreción mucopurulenta endocervical y en tacto bimanual hay claro dolor a la movilización cervical sin masa palpable. ¿Cuál es tu primer paso diagnóstico y terapéutico?",
                        "opciones": [
                            {"t": "Diferir todo antibiótico una semana hasta recibir resultados de cultivos y NAAT", "ok": False, "ir": "n1", "fb": "Retrasar el tratamiento de EPI aumenta el riesgo de daño tubario irreversible e infertilidad."},
                            {"t": "Hacer prueba de embarazo (negativa), tomar NAAT para clamidia/gonorrea y tamizaje de VIH/sífilis, e iniciar esquema ambulatorio CDC 2021 (ceftriaxona 500 mg IM + doxiciclina + metronidazol 14 días)", "ok": True, "ir": "n2", "fb": "Impecable: descartas ectópico, documentas etiología e inicias triple cobertura inmediata bajo umbral bajo CDC."},
                            {"t": "Recetar únicamente fluconazol 150 mg dosis única porque hay secreción vaginal", "ok": False, "ir": "n1", "fb": "Omite por completo la cobertura antibiótica de una infección pélvica ascendente."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 48 horas regresa por empeoramiento del dolor, ahora con vómitos persistentes, fiebre de 38.9 °C y dolor pleurítico en el cuadrante superior derecho. El ultrasonido pélvico muestra líquido libre y una trompa engrosada de 4 cm. ¿Qué conducta priorizas?",
                        "opciones": [
                            {"t": "Hospitalizarla para antibióticos parenterales (ceftriaxona + doxiciclina + metronidazol IV), hidratación y descartar colecistitis o absceso tubo-ovárico; sospechar síndrome de Fitz-Hugh-Curtis", "ok": True, "ir": "n3", "fb": "Excelente juicio clínico: los vómitos y el fracaso oral exigen ingreso hospitalario y sabes reconocer la perihepatitis asociada a EPI."},
                            {"t": "Enviar a casa duplicando la dosis oral de metronidazol", "ok": False, "ir": "n2", "fb": "Intolerancia oral y progresión clínica son criterios absolutos de hospitalización."},
                            {"t": "Programar colecistectomía laparoscópica de urgencia sin revalorar pelvis", "ok": False, "ir": "n2", "fb": "El síndrome de Fitz-Hugh-Curtis imita colecistitis aguda pero se resuelve con manejo antibiótico dirigido."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras 48 horas de terapia intravenosa está afebril, sin vómitos y con mínimo dolor abdominal, con NAAT positiva para Chlamydia trachomatis y gonorrea negativa. ¿Cuál es el plan seguro de egreso y seguimiento?",
                        "opciones": [
                            {"t": "Suspender los antibióticos al desaparecer la fiebre porque ya se curó", "ok": False, "ir": "n3", "fb": "Completar los 14 días es indispensable para erradicar la infección pélvica y evitar secuelas."},
                            {"t": "Egresar completando 14 días totales de doxiciclina y metronidazol oral, abstinencia sexual, notificación/tratamiento de la pareja de los últimos 60 días y re-tamizaje NAAT a los 3 meses", "ok": True, "ir": "fin", "fb": "Manejo integral perfecto: previenes recaídas, proteges la fertilidad futura y rompes la cadena de transmisión."},
                            {"t": "Evitar mencionar la ITS a la paciente para no incomodarla y no citar a seguimiento", "ok": False, "ir": "n3", "fb": "Impide el tratamiento de la pareja y perpetúa el riesgo de reinfección y daño tubario."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tema 3 completado. Manejas con soltura las vaginitis, los esquemas CDC STI 2021 basados en NAAT, sífilis, herpes genital y la enfermedad pélvica inflamatoria.",
                    },
                },
            },
            "guias": [
                {"nombre": "CDC — Sexually Transmitted Infections Treatment Guidelines (MMWR)", "anio": 2021, "url": "https://doi.org/10.15585/mmwr.rr7004a1"},
                {"nombre": "OMS — Guidelines for the Management of Symptomatic Sexually Transmitted Infections", "anio": 2021, "url": "https://www.who.int/publications/i/item/9789240024168"},
                {"nombre": "OMS — Guidelines for the Treatment of Neisseria gonorrhoeae", "anio": 2016, "url": "https://www.who.int/publications/i/item/9789241549691"},
                {"nombre": "OMS — Guidelines for the Treatment of Treponema pallidum (Syphilis)", "anio": 2016, "url": "https://www.who.int/publications/i/item/9789241549622"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b4-sangrado-uterino-palm-coein",
            "numero": 4,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Sangrado uterino anormal (sistema PALM-COEIN)",
            "subtitulo": "Sistemas 1 y 2 de FIGO (revisión 2018), abordaje del sangrado uterino agudo frente al crónico, indicación de biopsia endometrial (>=45 años o factores de riesgo), ultrasonido y terapia médica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Parámetros normales FIGO 2018, clasificación estructural PALM (miomas 0–8) y no estructural COEIN, biopsia endometrial >=45 años y fármacos de primera línea",
            "preguntaInicial": "Una mujer de 47 años con índice de masa corporal de 34 kg/m² consulta por menstruaciones abundantes y cada vez más prolongadas de ocho meses de evolución, hemoglobina de 9.2 g/dL y prueba de embarazo negativa: ¿cómo clasificas el sangrado según FIGO 2018, por qué está obligada una biopsia endometrial antes de cualquier tratamiento hormonal y qué opciones médicas resultan más eficaces una vez descartada hiperplasia?",
            "resumen": {
                "intro": "El sangrado uterino anormal (SUA) afecta hasta a un tercio de las mujeres en edad reproductiva, altera profundamente su calidad de vida y constituye la primera causa de anemia ferropénica ginecológica. Adoptar los dos sistemas de la Federación Internacional de Ginecología y Obstetricia (FIGO) actualizados en 2018 erradica términos confusos del pasado, ordena el diagnóstico etiológico entre causas estructurales y no estructurales, evita pasar por alto hiperplasia endometrial y guía un tratamiento médico seguro y eficaz.",
                "secciones": [
                    {
                        "titulo": "Nomenclatura y parámetros normales: Sistema 1 de FIGO (2018)",
                        "rotulos": [
                            "Frecuencia y duración normales",
                            "Regularidad y volumen subjetivo",
                            "Sustitución de términos antiguos",
                            "SUA agudo frente a crónico",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b4-svg-palm-coein",
                            "Visión integrada de los Sistemas 1 y 2 de FIGO 2018, evaluación estructural e histológica y alternativas de manejo médico de primera línea.",
                        ),
                        "puntos": [
                            "El Sistema 1 revisado en 2018 por FIGO define los límites fisiológicos del ciclo menstrual: frecuencia normal entre 24 y 38 días (menor de 24 es frecuente y mayor de 38 es infrecuente); duración normal de hasta ocho días (mayor de ocho es prolongada); y ausencia de sangrado intermenstrual no programado. Estos parámetros objetivos reemplazan definiciones variables de cada consultorio y facilitan la comunicación uniforme entre niveles de atención.",
                            "En cuanto a la regularidad, FIGO 2018 considera normal una variación entre el ciclo más corto y el más largo de hasta siete a nueve días (hasta nueve días de 18 a 25 años y de 42 a 45 años, y hasta siete días de 26 a 41 años). El volumen ya no exige medir mililitros en consulta: se define sangrado menstrual abundante (SMA) como una pérdida excesiva que interfiere con la calidad de vida física, social, emocional o material de la mujer.",
                            "La revisión FIGO abandonó definitivamente vocablos imprecisos o heterogéneos como menorragia, metrorragia, menometrorragia, oligomenorrea o hemorragia uterina disfuncional. Hoy el médico describe el patrón concreto (frecuencia, duración, regularidad, volumen y presencia de sangrado intermenstrual o poscoital) y añade si existe o no sangrado relacionado con hormonas exógenas, logrando un expediente claro y reproducible.",
                            "Resulta indispensable diferenciar el SUA crónico (alteración en volumen, regularidad o frecuencia presente durante la mayoría de los últimos seis meses, que no requiere intervención urgente) del SUA agudo: episodio de sangrado abundante de suficiente magnitud clínica para requerir intervención inmediata orientada a evitar mayor pérdida sanguínea. Un episodio agudo puede presentarse de forma aislada o superpuesto a un SUA crónico ya conocido.",
                        ],
                    },
                    {
                        "titulo": "Causas estructurales: acrónimo PALM (Sistema 2 FIGO 2018)",
                        "rotulos": [
                            "Pólipos endometriales y cervicales",
                            "Adenomiosis (criterios MUSA)",
                            "Leiomiomas (subclasificación 0–8)",
                            "Malignidad e hiperplasia",
                        ],
                        "puntos": [
                            "El grupo PALM reúne las entidades visibles por imagen o confirmables por histopatología. Los pólipos (SUA-P) son proliferaciones focales de estroma y glándulas endometriales que frecuentemente provocan sangrado intermenstrual o posmenopáusico; aunque la mayoría son benignos, su riesgo de atipia o malignidad se eleva en mayores de 45 a 50 años, posmenopausia, obesidad o uso de tamoxifeno, por lo que requieren extirpación histeroscópica con estudio histopatológico.",
                            "La adenomiosis (SUA-A) corresponde a la presencia de glándulas y estroma endometrial ectópico dentro del miometrio, causando sangrado menstrual abundante, dismenorrea progresiva y útero globoso doloroso. En la revisión 2018 se vinculó a criterios ecográficos estandarizados (engrosamiento asimétrico de las paredes, estrías hiperecogénicas, quistes miometriales y zona de unión irregular); en mujeres sin deseo de paridad futura suele responder muy bien al SIU de levonorgestrel.",
                            "Los leiomiomas o miomas (SUA-L) se clasifican en primarios (submucosos frente a otros) y secundarios del 0 al 8: los tipos 0, 1 y 2 son submucosos (pediculado intracavitario, <50 % y >=50 % intramural); el tipo 3 contacta el endometrio pero es 100 % intramural —incorporado al grupo submucoso en FIGO 2018 por su impacto en sangrado e infertilidad—; el 4 es intramural; 5, 6 y 7 son subserosos y el 8 agrupa localizaciones no miometriales como cervicales.",
                            "La malignidad y la hiperplasia endometrial con o sin atipia (SUA-M) representan la categoría que jamás debe omitirse antes de iniciar tratamientos empíricos. Su riesgo crece con la exposición crónica a estrógenos sin oposición de progesterona (obesidad, anovulación crónica, síndrome de ovario poliquístico, terapia estrogénica aislada o tamoxifeno), edad avanzada, nuliparidad, diabetes mellitus y síndromes hereditarios como el síndrome de Lynch.",
                        ],
                    },
                    {
                        "titulo": "Causas no estructurales: acrónimo COEIN y paso cero obligatorio",
                        "rotulos": [
                            "Coagulopatía y von Willebrand",
                            "Disfunción ovulatoria (SUA-O)",
                            "Endometrial e iatrogénica (E/I)",
                            "No clasificada e istmocele (N)",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Detección clínica de trastornos de la hemostasia primaria y secundaria como causa oculta de sangrado menstrual abundante desde la adolescencia.",
                        ),
                        "puntos": [
                            "El paso cero ante toda mujer en edad reproductiva con sangrado anormal es descartar embarazo mediante prueba de gonadotropina coriónica humana (beta-hCG) urinaria o sérica, ya que el aborto, el embarazo ectópico y la enfermedad trofoblástica imitan cualquier patrón menstrual. Una vez descartada la gestación, el bloque COEIN organiza las causas no estructurales comenzando por la coagulopatía (SUA-C), sospechada con tamizaje clínico positivo en adolescentes con sangrado abundante desde la menarca o historia de equimosis, epistaxis o hemorragia posparto, siendo la enfermedad de von Willebrand la más frecuente.",
                            "La disfunción ovulatoria (SUA-O) genera ciclos impredecibles, infrecuentes o prolongados con episodios de sangrado copioso debidos a estimulación estrogénica continua sin fase lútea ni estabilización por progesterona. Sus causas abarcan extremos fisiológicos (inmadurez del eje en adolescencia y perimenopausia), síndrome de ovario poliquístico, hipotiroidismo o hipertiroidismo, hiperprolactinemia, obesidad, estrés severo, trastornos de la conducta alimentaria y pérdida de peso extrema.",
                            "La categoría endometrial (SUA-E) suele presentarse en ciclos ovulatorios regulares con volumen excesivo debido a alteraciones locales de la hemostasia endometrial (aumento de prostaglandinas vasodilatadoras y fibrinólisis local) o endometritis crónica subclínica. La causa iatrogénica (SUA-I) abarca sangrados por dispositivos intrauterinos de cobre, hormonales exógenos, anticoagulantes orales o warfarina, antipsicóticos que elevan prolactina y algunos fármacos antiinflamatorios o suplementos herbales.",
                            "Finalmente, el grupo no clasificado (SUA-N) comprende anomalías raras o aún poco definidas, como malformaciones arteriovenosas uterinas (que pueden causar hemorragia catastrófica si se someten a legrado a ciegas), hipertrofia miometrial y el defecto del nicho de cicatriz de cesárea o istmocele, cuya frecuencia ha aumentado con las tasas de cesárea y suele originar manchado posmenstrual marrón persistente. Con frecuencia coexisten dos categorías, como un mioma subseroso incidental más disfunción ovulatoria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una adolescente de 14 años acude con hemoglobina de 8.1 g/dL por sangrados menstruales de diez días cada ciclo desde su menarca, además de epistaxis frecuentes y sangrado prolongado tras extracción dental. ¿Qué categoría PALM-COEIN sospechas primero y qué estudios solicitas?",
                            "respuesta": "SUA-C (coagulopatía), muy probablemente enfermedad de von Willebrand, además de descartar embarazo con beta-hCG. Se solicitan biometría hemática con plaquetas, tiempos de coagulación (TP/TPTa), ferritina y panel específico de von Willebrand (antígeno, actividad cofactor de ristocetina y factor VIII) antes de iniciar estrógenos que podrían enmascarar los resultados.",
                        },
                    },
                    {
                        "titulo": "Evaluación diagnóstica escalonada e indicación de biopsia endometrial",
                        "rotulos": [
                            "Laboratorios iniciales básicos",
                            "Ultrasonido transvaginal y SHG",
                            "Cuándo indicar biopsia endometrial",
                            "Histeroscopía diagnóstica dirigida",
                        ],
                        "puntos": [
                            "Toda evaluación inicia con historia clínica estructurada, signos vitales, especuloscopía (para descartar sangrado cervical, vaginal o vulvar no uterino) y tacto bimanual. En laboratorio se solicita obligatoriamente beta-hCG en edad reproductiva, biometría hemática completa, ferritina sérica para detectar ferropenia oculta, TSH ante sospecha tiroidea, prolactina si hay galactorrea o amenorrea previa y pruebas de coagulación únicamente si el interrogatorio sugiere diátesis hemorrágica.",
                            "El ultrasonido pélvico transvaginal es el estudio de imagen de primera línea para medir dimensiones uterinas, descartar masas anexiales, caracterizar miomas, sospechar adenomiosis y valorar el grosor endometrial. Si se sospecha lesión focal intracavitaria como pólipo o mioma submucoso (tipos 0–2), la sonohisterografía con infusión salina delimita la cavidad con altísima sensibilidad antes de programar una intervención endoscópica.",
                            "La biopsia endometrial de consultorio (p. ej., cánula de Pipelle) es obligatoria en toda mujer de 45 años o más con sangrado uterino anormal, así como en mujeres menores de 45 años con antecedentes de exposición estrogénica sin oposición (obesidad, síndrome de ovario poliquístico o anovulación crónica), sangrado intermenstrual persistente, falla al tratamiento médico, uso de tamoxifeno o riesgo hereditario de cáncer endometrial. En sangrado posmenopáusico siempre se descarta malignidad.",
                            "Dado que la biopsia a ciegas puede pasar por alto pólipos o neoplasias focales que ocupan menos de la mitad de la cavidad, la histeroscopía con biopsia dirigida constituye el estándar de oro cuando el sangrado persiste pese a una muestra endometrial negativa o cuando el ultrasonido y la sonohisterografía muestran una lesión focal intracavitaria. La biopsia jamás debe reemplazarse por tratamiento hormonal empírico en pacientes con riesgo de hiperplasia.",
                        ],
                    },
                    {
                        "titulo": "Manejo médico del SUA agudo y crónico (y advertencia de AINEs en embarazo)",
                        "rotulos": [
                            "Estabilización en SUA agudo",
                            "SIU-LNG y ácido tranexámico",
                            "AINEs fuera de embarazo (FDA 2020)",
                            "Hormonales y hierro suplementario",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Ultrasonido a la cabecera para evaluar inestabilidad pélvica, descartar gestación intrauterina y estimar grosor endometrial o miomas focales.",
                        ),
                        "puntos": [
                            "En el SUA agudo con inestabilidad hemodinámica se aplican medidas de reanimación con dos vías venosas, cristaloides balanceados, tipificación y hemoderivados según clínica; simultáneamente se consigue hemostasia médica con estrógenos conjugados equinos intravenosos (25 mg cada cuatro a seis horas por 24 horas si no hay contraindicación), anticonceptivos orales combinados en pauta decreciente, medroxiprogesterona oral o ácido tranexámico intravenoso/oral. Si la hemorragia no cede, puede emplearse taponamiento temporal intrauterino con sonda Foley antes de considerar procedimientos quirúrgicos.",
                            "Para el tratamiento crónico del sangrado menstrual abundante sin causa estructural quirúrgica (y en mujeres que desean preservar fertilidad o evitar cirugía), el SIU liberador de levonorgestrel de 52 mg es la terapia médica más eficaz a largo plazo, logrando reducciones superiores a 80 % en la pérdida sanguínea. El ácido tranexámico oral (1.3 g cada ocho horas hasta cinco días únicamente durante los días de sangrado) reduce alrededor de 40 a 50 % el volumen y es útil en quienes buscan embarazo; está contraindicado en antecedente de tromboembolia venosa.",
                            "Los antiinflamatorios no esteroideos (ibuprofeno, naproxeno o ácido mefenámico) reducen la síntesis endometrial de prostaglandinas disminuyendo entre 25 y 40 % el flujo y aliviando la dismenorrea, siendo valiosos exclusivamente fuera del embarazo. Debe recordarse siempre como contraste de seguridad farmacológica la alerta de la FDA 2020: los AINEs deben evitarse en mujeres embarazadas a partir de la semana 20 de gestación por riesgo de disfunción renal fetal y oligohidramnios (además del cierre prematuro del conducto arterioso cerca del término).",
                            "Los anticonceptivos hormonales combinados y las progestinas orales continuas o cíclicas estabilizan eficazmente el endometrio especialmente en disfunción ovulatoria (SUA-O), respetando siempre los criterios de elegibilidad OMS/USMEC 2024. Paralelamente, ningún plan terapéutico es completo sin reponer el hierro (vía oral en días alternos o intravenoso en ferropenia severa o intolerancia) para recuperar la hemoglobina, la reserva de ferritina y la tolerancia al esfuerzo de la paciente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 años con sangrado menstrual abundante regular, sin lesiones en ultrasonido, antecedente de trombosis venosa profunda hace cuatro años y deseo de embarazo en los próximos seis meses busca tratamiento. ¿Qué opción farmacológica eliges y cuál contraindicas?",
                            "respuesta": "Se contraindican tanto los anticonceptivos hormonales combinados como el ácido tranexámico por su antecedente de tromboembolia venosa, y el SIU-LNG no coincide con su deseo de embarazo inmediato. La opción segura mientras busca gestación son AINEs (p. ej., ibuprofeno o naproxeno) durante los días de sangrado, suspendiéndolos inmediatamente ante prueba positiva de embarazo (y jamás desde la semana 20 por la alerta FDA 2020).",
                        },
                    },
                    {
                        "titulo": "Indicaciones quirúrgicas, seguimiento y prevención de anemia crónica",
                        "rotulos": [
                            "Resección focal histeroscópica",
                            "Ablación endometrial y requisitos",
                            "Embolización y miomectomía",
                            "Cuándo indicar histerectomía",
                        ],
                        "puntos": [
                            "La elección de un procedimiento invasivo se reserva para lesiones estructurales sintomáticas, fracaso o intolerancia al manejo médico o contraindicaciones a fármacos. La polipectomía y la miomectomía histeroscópica son intervenciones ambulatorias mínimamente invasivas de elección para pólipos y miomas submucosos tipos 0, 1 y selectos tipo 2, logrando alto control del sangrado con preservación total del útero y la fertilidad.",
                            "La ablación endometrial puede considerarse en sangrado menstrual abundante benigno refractario exclusivamente en mujeres que tengan paridad satisfecha definitiva, cavidad uterina normal sin sospecha de hiperplasia ni cáncer y tras confirmar biopsia endometrial negativa. La paciente debe seguir utilizando un método anticonceptivo altamente eficaz porque la ablación no garantiza esterilidad y un embarazo posterior conlleva grave riesgo de acretismo y ruptura.",
                            "En miomatosis uterina sintomática de mayor volumen, la miomectomía laparoscópica o abdominal preserva fertilidad en quienes aún desean embarazo, mientras que la embolización de arterias uterinas ofrece una alternativa sin cicatriz abdominal en candidatas seleccionadas con paridad cumplida. En hiperplasia endometrial sin atipia el manejo conservador con progestinas o SIU-LNG con biopsias de control resulta eficaz; la atipia endometrial exige valoración ginecooncológica por alto riesgo de cáncer concurrente.",
                            "La histerectomía definitiva proporciona la resolución más completa del sangrado y mayor satisfacción a largo plazo en pacientes con paridad satisfecha y falla al manejo conservador o patología estructural severa, priorizando abordajes mínimamente invasivos (vaginal o laparoscópico) sobre la laparotomía abierta cuando la anatomía lo permite. El seguimiento ambulatorio evalúa reducción subjetiva del sangrado, recuperación de la hemoglobina y ferritina, y aparición de efectos secundarios.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación FIGO PALM-COEIN (2018) y enfoque inicial",
                    "columnas": ["Categoría", "Tipo", "Estudio clave", "Manejo inicial representativo"],
                    "filas": [
                        ["P — Pólipo", "Estructural", "USG TV / Sonohisterografía", "Polipectomía histeroscópica + patología"],
                        ["A — Adenomiosis", "Estructural", "USG TV (MUSA) / RM", "SIU-LNG 52 mg, progestinas o AINEs"],
                        ["L — Leiomioma (0–8)", "Estructural", "USG TV / SHG (tipo 3 = submucoso)", "Histeroscopía (0–2), médico, miomectomía"],
                        ["M — Malignidad / Hiperp.", "Estructural", "Biopsia endometrial / histeroscopía", "Progestina si sin atipia; oncología si atipia/Ca"],
                        ["C/O/E/I/N", "No estructural", "b-hCG, BH, TSH, coag., historia", "Tranexámico, AINEs, AOC, SIU-LNG, corregir causa"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar tratamiento hormonal empírico por sangrado uterino anormal en una mujer >=45 años o con factores de riesgo endometrial sin biopsia previa.",
                    "Omitir la prueba de embarazo (beta-hCG) como paso cero en toda mujer en edad reproductiva que consulta por sangrado anormal agudo o irregular.",
                    "Prescribir ácido tranexámico o anticonceptivos combinados en una paciente con antecedente personal de tromboembolia venosa profunda o embolia pulmonar.",
                    "Realizar un legrado uterino a ciegas en un sangrado persistente sin descartar previamente una malformación arteriovenosa uterina.",
                    "Indicar AINEs para dolor o cólico en una paciente embarazada a partir de la semana 20 de gestación (alerta FDA 2020 por oligohidramnios).",
                ],
                "perlas": [
                    "FIGO 2018 fija lo normal en frecuencia 24–38 días, duración <=8 días y variación <=7–9 días; el término correcto hoy es sangrado menstrual abundante.",
                    "El mioma tipo 3 (intramural que contacta el endometrio) pasó a considerarse submucoso en la actualización FIGO 2018.",
                    "El SIU-LNG de 52 mg es el tratamiento médico más eficaz a largo plazo para el sangrado menstrual abundante crónico sin indicación quirúrgica.",
                    "La biopsia endometrial a ciegas puede omitir pólipos focales: si el sangrado persiste con biopsia negativa, escala a histeroscopía.",
                    "En adolescentes con sangrado abundante desde la menarca y equimosis o epistaxis, descarta siempre enfermedad de von Willebrand (SUA-C).",
                    "El ácido tranexámico oral solo se toma durante los días de sangrado (máximo 5 días) y respeta la fertilidad inmediata.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al tema cuatro: sangrado uterino anormal y el sistema PALM-COEIN actualizado por FIGO en 2018. Revisaremos los límites normales del ciclo, la diferencia entre causas estructurales y no estructurales, cuándo biopsiar el endometrio y cómo elegir el tratamiento médico correcto.",
                "puentes": [
                    "Comencemos con el Sistema 1 de FIGO 2018 para jubilar términos antiguos y distinguir un sangrado agudo de uno crónico.",
                    "Repasemos ahora las cuatro letras estructurales del acrónimo PALM, incluyendo el nuevo lugar del mioma tipo tres.",
                    "Entremos a COEIN sin olvidar nunca el paso cero obligatorio: una prueba de embarazo antes de cualquier etiqueta.",
                    "Revisemos la escalera diagnóstica: ultrasonido transvaginal, sonohisterografía y cuándo es innegociable tomar biopsia endometrial.",
                    "Comparemos las terapias médicas en agudo y crónico, recordando la advertencia de la FDA 2020 sobre AINEs desde la semana 20 de gestación.",
                    "Cerremos con las indicaciones de histeroscopía, ablación e histerectomía, junto con la reposición sistemática de hierro.",
                ],
                "cierre": "Ante un sangrado uterino anormal sigue siempre el orden seguro: descarta embarazo, estabiliza si es agudo, clasifica con PALM-COEIN, biopsia si hay edad o riesgo y corrige tanto el sangrado como la ferropenia.",
            },
            "tarjetas": [
                card("¿Cuáles son los valores normales de frecuencia, duración y regularidad menstrual según el Sistema 1 de FIGO (2018)?", "Frecuencia de 24 a 38 días, duración <=8 días y variación entre el ciclo más corto y más largo de <=7 a 9 días según la edad (<=9 días de 18–25 y 42–45 años; <=7 días de 26–41 años)."),
                card("¿Qué cambio introdujo la revisión FIGO 2018 respecto a los miomas tipo 3 en la subclasificación PALM?", "El leiomioma tipo 3 (100 % intramural pero en contacto con el endometrio) se integró dentro del grupo de miomas submucosos por su efecto relevante sobre el sangrado y la fertilidad."),
                card("¿Qué término clínico moderno reemplaza a la antigua «menorragia» y cómo se define en consulta según FIGO?", "Sangrado menstrual abundante (SMA): pérdida menstrual excesiva que interfiere con la calidad de vida física, social, emocional o material de la paciente."),
                card("¿Qué distingue clínicamente al sangrado uterino anormal agudo del crónico según ACOG y FIGO?", "El crónico persiste la mayoría de los últimos 6 meses; el agudo es un episodio copioso de magnitud suficiente para exigir intervención inmediata para prevenir mayor pérdida sanguínea."),
                card("¿En qué pacientes con sangrado uterino anormal está indicada obligatoriamente una biopsia endometrial?", "En toda mujer >=45 años y en menores de 45 años con exposición estrogénica sin oposición (obesidad, SOP, anovulación crónica), tamoxifeno, falla terapéutica o riesgo hereditario (p. ej., Lynch)."),
                card("¿Por qué el istmocele o defecto de la cicatriz de cesárea suele ubicarse en SUA-N y qué síntoma produce típicamente?", "Se ubica en causas no clasificadas (N) porque su mecanismo apenas se ha estandarizado; ocasiona típicamente manchado posmenstrual marrón persistente e infertilidad secundaria."),
                card("¿Qué coagulopatía hereditaria es la causa más frecuente detrás de SUA-C en adolescentes con sangrado abundante desde la menarca?", "La enfermedad de von Willebrand, que debe sospecharse ante historia de epistaxis frecuentes, equimosis fáciles o sangrado prolongado tras procedimientos dentales o quirúrgicos."),
                card("¿Qué estudio resulta más sensible para detectar pólipos endometriales o miomas submucosos focales antes de operar cuando el ultrasonido transvaginal es dudoso?", "La sonohisterografía con infusión salina o directamente la histeroscopía diagnóstica (que además permite biopsia dirigida de lesiones focales)."),
                card("¿Cuál es la terapia médica de primera línea más eficaz a largo plazo para el sangrado menstrual abundante crónico sin causa quirúrgica?", "El sistema intrauterino liberador de levonorgestrel (SIU-LNG) de 52 mg, capaz de reducir la pérdida sanguínea menstrual en más del 80 %."),
                card("¿Qué dosis y duración tiene el ácido tranexámico oral en sangrado menstrual abundante y cuál es su principal contraindicación?", "1.3 g vía oral cada 8 horas hasta 5 días únicamente durante los días de sangrado; contraindicado en antecedente personal de tromboembolia venosa o trombofilia activa."),
                card("¿Qué advertencia emitió la FDA en 2020 respecto a los AINEs en mujeres embarazadas que debemos contrastar con su uso ginecológico?", "Evitar AINEs desde la semana 20 de gestación en adelante por riesgo de disfunción renal fetal y oligohidramnios (además del cierre prematuro del conducto arterioso cerca del término)."),
                card("¿Qué requisito absoluto debe cumplirse antes de realizar una ablación endometrial por sangrado uterino anormal benigno?", "Paridad satisfecha definitiva, cavidad uterina normal sin hiperplasia ni malignidad (biopsia endometrial negativa) y anticoncepción eficaz posterior."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 34 años refiere ciclos cada 28 días de 6 días de duración, con variación máxima de 4 días, pero cambia seis toallas nocturnas por día y faltó dos veces al trabajo por temor a mancharse. Conforme al Sistema 1 de FIGO 2018, ¿cómo clasificas el cuadro?",
                    [
                        ("Frecuencia y duración normales, pero sangrado menstrual abundante (SMA) por impacto en calidad de vida", True, "Exacto: FIGO 2018 define volumen excesivo de forma subjetiva según afectación en la calidad de vida, aunque frecuencia (24–38 d) y duración (<=8 d) sean normales."),
                        ("Oligomenorrea con metrorragia disfuncional", False, "Son términos antiguos abandonados por FIGO y además el ciclo es regular cada 28 días."),
                        ("Ciclo completamente normal que no requiere estudio", False, "El impacto laboral y el recambio frecuente sugieren pérdida patológica con riesgo alto de anemia ferropénica."),
                        ("Sangrado uterino infrecuente por durar menos de ocho días", False, "Infrecuente significa intervalos >38 días, no duración <=8 días."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente de 47 años con IMC de 34 kg/m² presenta sangrado uterino abundante e irregular desde hace ocho meses, hemoglobina de 9.2 g/dL y beta-hCG negativa. ¿Cuál es el estudio indispensable antes de indicar terapia hormonal?",
                    [
                        ("Prueba de esfuerzo en banda sin fin", False, "No evalúa la patología endometrial."),
                        ("Biopsia endometrial (junto con ultrasonido transvaginal) para descartar hiperplasia o malignidad", True, "Correcto: toda mujer >=45 años (y aquí además con obesidad) exige estudio histológico endometrial antes de tratamiento empírico."),
                        ("Histerectomía inmediata sin imagen ni histología previa", False, "Desproporcionado y carente de estadificación previa si hubiera carcinoma."),
                        ("Iniciar píldoras combinadas tres meses y revalorar sin estudios", False, "Retrasar la biopsia enmascara y pospone el diagnóstico de hiperplasia atípica o cáncer endometrial."),
                    ],
                ),
                preg(
                    3,
                    "En la subclasificación de leiomiomas FIGO 2018, ¿cómo se define un mioma tipo 3?",
                    [
                        ("Mioma subseroso pediculado unido por tallo externo", False, "Eso corresponde al tipo 7."),
                        ("Mioma cervical o de ligamento ancho", False, "Eso corresponde al tipo 8."),
                        ("Mioma 100 % intramural pero en contacto directo con el endometrio, ahora incluido en los submucosos", True, "Exacto: en la revisión 2018 el tipo 3 se reconoció junto a los tipos 0–2 por afectar el sangrado y la receptividad endometrial."),
                        ("Mioma completamente intracavitario pediculado", False, "Eso corresponde al tipo 0."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 32 años con ciclos regulares abundantes (SUA-E) desea embarazarse en cuatro meses y pregunta qué tratamiento médico reduce el sangrado sin bloquear su ovulación. Tiene antecedente de trombosis venosa hace dos años. ¿Qué eliges?",
                    [
                        ("Anticonceptivos orales combinados continuos", False, "Bloquean la ovulación y además están contraindicados (cat. 4) por antecedente de TEV."),
                        ("Ácido tranexámico 1.3 g cada 8 horas durante los días de sangrado", False, "Aunque preserva fertilidad, está contraindicado ante antecedente de tromboembolia venosa."),
                        ("SIU-LNG de 52 mg colocado por tres años", False, "Contradice su deseo reproductivo a corto plazo (4 meses)."),
                        ("AINE (p. ej., ibuprofeno o naproxeno) durante los días de sangrado, suspendiéndolo al lograr embarazo", True, "Correcto: reduce 25–40 % el sangrado fuera del embarazo, no evita ovulación ni eleva el riesgo trombótico venoso de los otros dos."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 29 años acude a urgencias con sangrado uterino agudo profuso, presión arterial de 90/58 mmHg, frecuencia cardiaca de 122 lpm y beta-hCG negativa. Tras iniciar vías venosas y cristaloides, ¿qué opción médica aguda ayuda a detener rápidamente el sangrado?",
                    [
                        ("Estrógenos conjugados equinos IV (25 mg c/4–6 h por 24 h) o taponamiento intrauterino con sonda Foley si persiste hemorragia refractaria", True, "Exacto: en SUA agudo inestable la prioridad es reanimar y frenar la hemorragia con hemostasia rápida (estrógenos IV si no hay contraindicación, tranexámico IV o taponamiento)."),
                        ("Indicar dieta rica en espinacas y revalorar en consulta en un mes", False, "Inaceptable ante inestabilidad hemodinámica aguda."),
                        ("Iniciar únicamente progestina en dosis bajas de mantenimiento una vez al día", False, "Es demasiado lenta para detener un sangrado agudo grave."),
                        ("Practicar ablación endometrial inmediata en urgencias sin biopsia", False, "La ablación no es un procedimiento de urgencia ni se realiza sin descartar patología maligna."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente de 41 años con tres partos previos presenta manchado intermenstrual marrón persistente posterior a cada menstruación desde que tuvo una segunda cesárea hace cuatro años. ¿Qué entidad del sistema PALM-COEIN sospechas?",
                    [
                        ("SUA-C por hemofilia A clásica", False, "Es rarísima y produce hemorragias graves, no manchado marrón poscesárea aislado."),
                        ("SUA-N por defecto del nicho de cicatriz de cesárea (istmocele)", True, "Correcto: el istmocele retiene sangre menstrual en la cicatriz anterior y produce goteo marrón posmenstrual típico."),
                        ("SUA-M por cáncer de ovario mucinoso", False, "No es el cuadro característico ni pertenece al origen endometrial directo."),
                        ("SUA-O por síndrome de ovario poliquístico", False, "Cursa con oligomenorrea o ciclos irregulares impredecibles."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es la conducta indicada si una mujer de 50 años con sangrado uterino anormal persistente tiene una biopsia endometrial por aspiración (Pipelle) negativa pero el ultrasonido muestra un endometrio heterogéneo con sospecha de pólipo focal?",
                    [
                        ("Dar de alta definitiva porque una biopsia negativa descarta siempre cáncer focal", False, "La biopsia a ciegas puede no muestrear lesiones que ocupan menos de la mitad de la cavidad."),
                        ("Realizar histeroscopía diagnóstica/operatoria con biopsia dirigida o extirpación focal", True, "Exacto: ante persistencia del sangrado o sospecha focal ecográfica, la histeroscopía es el estándar de oro."),
                        ("Colocar un DIU de cobre para detener el sangrado", False, "El DIU de cobre incrementa el sangrado menstrual y no descarta la lesión."),
                        ("Administrar únicamente ibuprofeno crónico", False, "No resuelve ni diagnostica una lesión focal en mujer de 50 años."),
                    ],
                ),
                preg(
                    8,
                    "Si una paciente ginecológica que empleaba naproxeno para su sangrado menstrual abundante logra un embarazo, ¿a partir de qué semana la FDA (2020) advierte explícitamente evitar los AINEs por riesgo renal fetal?",
                    [
                        ("A partir de la semana 20 de gestación", True, "Correcto: en 2020 la FDA adelantó la advertencia a la semana 20 por riesgo de disfunción renal fetal y oligohidramnios."),
                        ("Solo durante las primeras 4 semanas", False, "El riesgo específico renal y de oligohidramnios descrito por la FDA en 2020 inicia desde la semana 20."),
                        ("Únicamente después de la semana 38", False, "La recomendación previa era 30 semanas y la FDA la adelantó a la semana 20."),
                        ("Los AINEs son seguros en todo el embarazo sin restricción", False, "Falso: existen riesgos de oligohidramnios desde la semana 20 y cierre del conducto arterioso en el tercer trimestre."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Sangrado menstrual abundante en mujer de 47 años con obesidad y anemia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude una mujer de 47 años con IMC de 34 kg/m² por menstruaciones de 10 días con coágulos desde hace ocho meses, dismenorrea moderada y fatiga. Signos vitales estables, hemoglobina de 9.2 g/dL y beta-hCG negativa. ¿Cuál es tu paso diagnóstico prioritario?",
                        "opciones": [
                            {"t": "Prescribir ácido tranexámico y pastillas combinadas hoy sin estudios adicionales", "ok": False, "ir": "n1", "fb": "Omite la biopsia obligatoria en >=45 años y retrasa diagnosticar posible hiperplasia."},
                            {"t": "Realizar ultrasonido transvaginal y biopsia endometrial de consultorio junto con ferritina sérica y TSH, iniciando hierro oral mientras llegan resultados", "ok": True, "ir": "n2", "fb": "Exacto: en >=45 años con obesidad, imagen e histología son indispensables antes de elegir terapia hormonal definitiva."},
                            {"t": "Programar histerectomía abdominal abierta la próxima semana sin biopsia", "ok": False, "ir": "n1", "fb": "Nunca debe decidirse el tipo de cirugía sin descartar antes neoplasia endometrial."},
                        ],
                    },
                    "n2": {
                        "texto": "El ultrasonido reporta útero globoso con paredes asimétricas y quistes miometriales sugestivos de adenomiosis (sin pólipos ni miomas submucosos), ferritina de 6 ng/mL y biopsia endometrial negativa para hiperplasia o malignidad. ¿Qué opción médica ofrece la mayor eficacia a largo plazo?",
                        "opciones": [
                            {"t": "Sistema intrauterino liberador de levonorgestrel (SIU-LNG 52 mg) más reposición estructurada de hierro", "ok": True, "ir": "n3", "fb": "Excelente elección: es la terapia médica más eficaz en sangrado abundante y adenomiosis, reduciendo pérdida >80 % y aliviando dismenorrea."},
                            {"t": "Colocar un DIU de cobre T380A", "ok": False, "ir": "n2", "fb": "Empeoraría la cantidad de sangrado y la dismenorrea."},
                            {"t": "Suspender el hierro y dar únicamente multivitamínico general", "ok": False, "ir": "n2", "fb": "Una ferritina de 6 ng/mL requiere dosis terapéutica real de hierro."},
                        ],
                    },
                    "n3": {
                        "texto": "A los cuatro meses la paciente mejoró notablemente su anemia (Hb 12.1 g/dL), pero pregunta qué ocurrirá si persiste algún episodio aislado de sangrado irregular tras el sexto mes con biopsia previa normal. ¿Qué plan de seguimiento pactas?",
                        "opciones": [
                            {"t": "Ignorar cualquier sangrado futuro porque ya tiene una biopsia previa normal", "ok": False, "ir": "n3", "fb": "El sangrado persistente refractario amerita reevaluación para descartar patología focal oculta."},
                            {"t": "Revalorar en consulta para verificar posición del SIU-LNG y, si persiste sangrado anormal significativo, escalar a histeroscopía diagnóstica con biopsia dirigida o valorar alternativas quirúrgicas", "ok": True, "ir": "fin", "fb": "Seguimiento seguro y proporcional: vigilas eficacia, posición del dispositivo y nunca ignoras fallas persistentes."},
                            {"t": "Indicar ciclos continuos de estrógenos sin progestina para frenar el manchado", "ok": False, "ir": "n3", "fb": "La exposición estrogénica sin oposición incrementa el riesgo de hiperplasia endometrial."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tema 4 completado. Integraste la clasificación FIGO PALM-COEIN 2018, el umbral de biopsia endometrial y el manejo médico escalonado del sangrado uterino anormal.",
                    },
                },
            },
            "guias": [
                {"nombre": "FIGO — Systems 1 and 2 for Normal and Abnormal Uterine Bleeding in the Reproductive Years: 2018 Revisions (IJGO)", "anio": 2018, "url": "https://doi.org/10.1002/ijgo.12666"},
                {"nombre": "ACOG — Practice Bulletin No. 128: Diagnosis of Abnormal Uterine Bleeding in Reproductive-Aged Women (Obstet Gynecol)", "anio": 2012, "url": "https://doi.org/10.1097/AOG.0b013e318262e320"},
                {"nombre": "ACOG — Practice Bulletin No. 136: Management of Abnormal Uterine Bleeding Associated With Ovulatory Dysfunction (Obstet Gynecol)", "anio": 2013, "url": "https://doi.org/10.1097/01.AOG.0000431815.52679.bb"},
                {"nombre": "ACOG — Committee Opinion No. 557: Management of Acute Abnormal Uterine Bleeding in Nonpregnant Women (Obstet Gynecol)", "anio": 2013, "url": "https://doi.org/10.1097/01.AOG.0000428646.67925.9a"},
                {"nombre": "FDA — Drug Safety Communication: Avoid Use of NSAIDs in Pregnancy at 20 Weeks or Later", "anio": 2020, "url": "https://www.fda.gov/safety/medical-product-safety-information/nonsteroidal-anti-inflammatory-drugs-nsaids-drug-safety-communication-avoid-use-nsaids-pregnancy-20"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b4-patologia-benigna-mama-vulva",
            "numero": 5,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Patología benigna de mama y vulva/vagina",
            "subtitulo": "Mastalgia y condición fibroquística, fibroadenoma frente a tumor phyllodes, categorías ACR BI-RADS, quiste y absceso de glándula de Bartholin y dermatosis vulvares benignas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Evaluación de mastalgia y nódulos mamarios, BI-RADS 0–6 y triple prueba, manejo con catéter de Word/marsupialización en Bartholin y liquen escleroso frente a dermatitis",
            "preguntaInicial": "En la misma tarde valoras a dos pacientes: una mujer de 26 años con nódulo mamario móvil de 2.5 cm de seis meses de evolución y dolor cíclico bilateral, y una mujer de 46 años con placas vulvares blanquecinas atróficas, prurito nocturno intenso y un absceso de Bartholin de 4 cm previamente recurrido: ¿cómo diferencias y estudias el nódulo mamario según BI-RADS y qué manejo definitivo requiere cada lesión vulvar?",
            "resumen": {
                "intro": "La mayoría de los síntomas mamarios y vulvares que llegan a la consulta externa ginecológica corresponden a procesos benignos, pero comparten rasgos con neoplasias cuyo diagnóstico tardío cambia el pronóstico. El residente R1 debe ofrecer alivio basado en evidencia, tranquilizar con fundamento tras descartar malignidad mediante la triple evaluación mamaria (clínica, imagen e histología) y resolver con destreza entidades cotidianas como los abscesos de Bartholin y las dermatosis vulvares crónicas.",
                "secciones": [
                    {
                        "titulo": "Mastalgia y condición fibroquística: evaluación ordenada",
                        "rotulos": [
                            "Mastalgia cíclica frente a no cíclica",
                            "Dolor extramamario simulador",
                            "Manejo escalonado conservador",
                            "Cambios fibroquísticos y quistes",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b4-svg-benigna-mama-vulva",
                            "Panorama integrador de patología mamaria benigna, categorías ACR BI-RADS, drenaje de glándula de Bartholin y dermatosis vulvares más frecuentes.",
                        ),
                        "puntos": [
                            "La mastalgia cíclica representa cerca de dos tercios de los casos: suele ser bilateral, difusa, más intensa en los cuadrantes superoexternos durante la fase lútea previa a la menstruación y cede al iniciar el sangrado. En contraste, la mastalgia no cíclica suele ser unilateral, focal, independiente del ciclo y más frecuente en la cuarta o quinta década; por ello requiere mayor atención para descartar quistes tensos, mastitis o lesión focal.",
                            "Una proporción relevante de supuestos dolores mamarios corresponde en realidad a dolor extramamario de la pared torácica (costocondritis o síndrome de Tietze), neuralgia intercostal, radiculopatía cervical, reflujo gastroesofágico o cardiopatía isquémica. Una palpación cuidadosa de las uniones costocondrales con el brazo desplazado permite diferenciar con facilidad el dolor musculoesquelético del parénquima mamario verdadero, evitando estudios innecesarios.",
                            "Si la exploración física y la imagen apropiada por edad son normales, más de 85 % de las mujeres mejoran con tranquilización informada. El primer escalón incluye uso de sostén firme bien ajustado (incluso deportivo durante ejercicio), compresas tibias o frías, revisión de fármacos hormonales y antiinflamatorios no esteroideos tópicos u orales fuera del embarazo. La evidencia para restringir cafeína o usar vitamina E o aceite de onagra es débil y ya no se recomiendan como pilares terapéuticos.",
                            "Los cambios fibroquísticos reflejan una respuesta hormonal fisiológica exagerada del tejido fibroglandular y suelen manifestarse como nodularidad granular bilateral premenstrual. Los quistes mamarios simples diagnosticados por ultrasonido (anecoicos, paredes lisas y refuerzo acústico posterior) son benignos: no se aspiran de rutina, salvo que causen dolor intenso. Si el líquido aspirado es francamente hemático, persiste masa residual o el quiste es complejo, se impone estudio citológico o biopsia dirigida.",
                        ],
                    },
                    {
                        "titulo": "Fibroadenoma frente a tumor phyllodes y descarga por el pezón",
                        "rotulos": [
                            "Perfil del fibroadenoma clásico",
                            "Señales de alarma de phyllodes",
                            "Descarga benigna vs. sospechosa",
                            "Seguridad de métodos hormonales",
                        ],
                        "puntos": [
                            "El fibroadenoma es el tumor benigno sólido más común en mujeres jóvenes (15 a 35 años): típicamente se palpa como un nódulo firme, elástico, bien circunscrito, liso y muy móvil («ratón mamario»). En menores de 30 años el estudio de elección es el ultrasonido mamario. Un fibroadenoma típico pequeño y estable (BI-RADS 3) puede vigilarse de forma conservadora con imagen cada seis meses durante dos años; si crece rápido, genera dolor o inquieta a la paciente se realiza biopsia con aguja gruesa o escisión.",
                            "El tumor phyllodes es una neoplasia fibroepitelial rara que puede imitar inicialmente a un fibroadenoma, pero suele aparecer en mujeres mayores (35 a 55 años), alcanzar diámetros mayores de 3 a 4 centímetros y mostrar crecimiento acelerado en semanas o meses. Presenta variantes benigna, limítrofe y maligna, con tendencia a la recurrencia local; exige biopsia con aguja gruesa previa y escisión quirúrgica completa con margen libre amplio (habitualmente >=1 cm), sin requerir disección axilar rutinaria.",
                            "La descarga por el pezón se divide en benigna (fisiológica) cuando es bilateral, proviene de múltiples ductos, solo sale al exprimir y es lechosa, serosa o verdosa (ectasia ductal o galactorrea por hiperprolactinemia), frente a descarga patológica sospechosa cuando es unilateral, espontánea, persistente, originada en un solo ducto y de aspecto hemático o serosanguinolento (papiloma intraductal o carcinoma). La descarga patológica siempre amerita imagen diagnóstica y valoración especializada.",
                            "Al aconsejar sobre planificación familiar, tanto los criterios de la OMS como el CDC USMEC 2024 clasifican los cambios fibroquísticos y la enfermedad mamaria benigna confirmada como categoría 1 para todos los métodos anticonceptivos hormonales. Una masa mamaria no diagnosticada se clasifica como categoría 2 con la indicación explícita de estudiarla de inmediato sin retraso; en contraste, el cáncer de mama actual constituye categoría 4 absoluta para cualquier anticonceptivo hormonal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 42 años nota que un nódulo mamario descrito hace un año como probable fibroadenoma duplicó su tamaño en cuatro meses hasta alcanzar 5.5 cm. ¿Cuál es la principal sospecha diferencial y qué manejo quirúrgico exige?",
                            "respuesta": "Se sospecha tumor phyllodes (que exige descartar variantes limítrofe o maligna). Debe realizarse biopsia con aguja gruesa previa y, si se confirma, escisión quirúrgica amplia con márgenes negativos (>=1 cm) para prevenir recurrencia local; no está indicada la enucleación simple ni la disección axilar rutinaria.",
                        },
                    },
                    {
                        "titulo": "Categorías ACR BI-RADS y regla de la triple evaluación mamaria",
                        "rotulos": [
                            "Ultrasonido frente a mastografía",
                            "BI-RADS 0, 1, 2 y 3",
                            "BI-RADS 4, 5 y 6",
                            "Principio de la triple prueba",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Aplicación de la triple evaluación mamaria (clínica, imagen estandarizada BI-RADS y biopsia) para optimizar exactitud diagnóstica.",
                        ),
                        "puntos": [
                            "En la evaluación de una masa palpable, la edad guía el estudio inicial: en mujeres menores de 30 años el ultrasonido dirigido es la primera línea debido a la alta densidad fibroglandular; entre 30 y 39 años se usa ultrasonido complementado con mastografía según hallazgos y riesgo; y desde los 40 años se indican ambos estudios (mastografía diagnóstica bilateral más ultrasonido dirigido) para caracterizar morfología, márgenes y microcalcificaciones sospechosas.",
                            "El sistema estandarizado ACR BI-RADS uniforma la lectura y dicta la conducta: categoría 0 indica estudio incompleto que requiere proyecciones adicionales o ultrasonido; categoría 1 corresponde a mama negativa sin hallazgos; categoría 2 describe hallazgos definitivamente benignos (quiste simple, fibroadenoma calcificado o ganglio intramamario) con tamizaje rutinario; y categoría 3 indica hallazgo probablemente benigno con riesgo de malignidad menor de 2 %, manejado con vigilancia ecográfica o mastográfica a los seis meses.",
                            "Las categorías de sospecha imponen confirmación histológica: BI-RADS 4 señala anomalía sospechosa (>2 % hasta <95 % de malignidad) dividida en 4A (baja), 4B (intermedia) y 4C (moderada), todas candidatas a biopsia guiada por imagen con aguja gruesa; BI-RADS 5 es altamente sugestivo de malignidad (>=95 %) con biopsia obligatoria; y BI-RADS 6 corresponde a malignidad ya confirmada por biopsia previa en evaluación preterapéutica o respuesta a neoadyuvancia.",
                            "La regla de la triple evaluación integra exploración clínica, estudio de imagen y diagnóstico patológico (habitualmente biopsia con aguja gruesa, superior a la aspiración con aguja fina para masas sólidas). Cuando los tres componentes concuerdan en benignidad la sensibilidad supera 99 %. En sentido inverso, una masa clínicamente dura, irregular o fija con reporte de imagen «negativo» (BI-RADS 1 o 2) jamás descarta cáncer y exige biopsia o valoración quirúrgica inmediata por concordancia discordante.",
                        ],
                    },
                    {
                        "titulo": "Quiste y absceso de glándula de Bartholin: manejo paso a paso",
                        "rotulos": [
                            "Anatomía y cuadro clínico",
                            "Quiste asintomático vs. absceso",
                            "Catéter de Word y marsupialización",
                            "Antibióticos y biopsia en >40 años",
                        ],
                        "puntos": [
                            "Las glándulas vestibulares mayores de Bartholin se localizan bilateralmente en el tercio posterolateral del vestíbulo vaginal (posiciones de las cuatro y ocho horas del reloj), encargadas de lubricación durante la excitación. La obstrucción del conducto excretor origina un quiste lleno de moco estéril; cuando se sobreinfecta —generalmente flora polimicrobiana, Escherichia coli, anaerobios o, en menor medida, gonococo o clamidia— forma un absceso doloroso, tenso, eritematoso y fluctuante que impide caminar o sentarse.",
                            "Un quiste de Bartholin pequeño y completamente asintomático en una mujer joven en edad reproductiva no requiere cirugía ni antibióticos: bastan observación, higiene suave y tranquilización. En cambio, un quiste sintomático o un absceso requieren drenaje que restablezca un nuevo tracto epitelizado; la incisión y drenaje simple aislada se evita como técnica definitiva porque el orificio se cierra pronto y presenta tasas elevadas de recurrencia.",
                            "El tratamiento ambulatorio de elección ante absceso o quiste sintomático no complicado es la incisión mucosa longitudinal dentro del introito (nunca en piel externa) seguida de colocación de un catéter de Word con globo inflado con 2 a 3 mL de solución salina, manteniéndolo durante cuatro a seis semanas para epitelizar la fístula. En casos recurrentes, fracaso del catéter o quistes grandes se prefiere la marsupialización en quirófano (suturando la pared quística evertida a la mucosa vaginal).",
                            "No se prescriben antibióticos de rutina tras un drenaje adecuado en una paciente inmunocompetente sin signos sistémicos. Se reservan para fiebre, celulitis perineal extensa, inmunosupresión, embarazo, sospecha de Staphylococcus aureus resistente o cultivo/NAAT positiva para gonorrea o clamidia. Una regla oncológica fundamental: en mujeres mayores de 40 años con masa de Bartholin de nueva aparición, sólida o persistente se recomienda biopsia de la pared para descartar el raro adenocarcinoma de glándula de Bartholin.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 45 años acude con aumento de volumen persistente y moderadamente indurado de 3 cm en el sitio de la glándula de Bartholin izquierda, sin fiebre ni eritema agudo. ¿Qué paso diagnóstico adicional no debes omitir?",
                            "respuesta": "Tomar una biopsia de la pared o considerar escisión para estudio histopatológico con el fin de descartar carcinoma de glándula de Bartholin, ya que la edad mayor de 40 años con masa nueva o persistente eleva la necesidad de excluir neoplasia maligna.",
                        },
                    },
                    {
                        "titulo": "Dermatosis vulvares benignas: liquen escleroso y dermatitis de contacto",
                        "rotulos": [
                            "Liquen escleroso: signos clásicos",
                            "Manejo de primera línea con clobetasol",
                            "Dermatitis de contacto y cuidado vulvar",
                            "Vigilancia y cuándo biopsiar vulva",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Reconocimiento temprano de lesiones proliferativas o refractarias para diferenciar dermatosis benignas de neoplasia intraepitelial o carcinoma vulvar.",
                        ),
                        "puntos": [
                            "El liquen escleroso vulvar es una dermatosis inflamatoria crónica de probable origen autoinmune con distribución bimodal (niñas prepúberes y, con mayor frecuencia, mujeres posmenopáusicas). Causa prurito nocturno intenso, ardor, dispareunia y fisuras dolorosas. Al explorar se aprecian placas blanquecinas atróficas en aspecto de «papel de cigarrillo» distribuidas en figura de «ocho» alrededor de vulva y ano, con eventual fusión o reabsorción de labios menores y enterramiento del clítoris.",
                            "La confirmación histológica mediante biopsia por sacabocados (punch) de 4 mm se recomienda ante duda diagnóstica, áreas hiperqueratósicas, úlceras o falta de respuesta al tratamiento (ACOG PB 224). El tratamiento de primera línea es un corticosteroide tópico ultrapotente: propionato de clobetasol al 0.05 % en ungüento (mejor tolerado que la crema), habitualmente aplicado diario por cuatro semanas, luego días alternos y después mantenimiento semanal indefinido que controla síntomas y reduce cicatrización.",
                            "La dermatitis de contacto (irritativa o alérgica) constituye una de las causas más comunes de prurito y eritema vulvar agudo o subagudo. Suele desencadenarse por jabones perfumados, duchas vaginales, protectores diarios, toallitas húmedas, espermicidas, suavizantes de ropa o exceso de humedad. El pilar terapéutico es suspender todos los irritantes, lavar únicamente con agua tibia y la mano, usar ropa interior de algodón y aplicar emoliente protector; en brotes inflamatorios agudos se añade esteroide tópico leve o moderado por tiempo corto.",
                            "El liquen escleroso conlleva un riesgo acumulado de alrededor de 4 a 5 % de progresar a neoplasia intraepitelial vulvar diferenciada y carcinoma epidermoide vulvar, por lo que requiere seguimiento periódico al menos cada seis a doce meses de por vida. La aparición de cualquier lesión nueva hiperqueratósica, nodular, indurada, pigmentada asimétrica o una úlcera que no cicatriza obliga a biopsia inmediata sin repetir otro ciclo empírico de crema.",
                        ],
                    },
                    {
                        "titulo": "Lesiones quísticas menores, hipertrofia fisiológica y educación de autocuidado",
                        "rotulos": [
                            "Quistes de Skene y Gartner",
                            "Vellosidades vestibulares y carúncula",
                            "Higiene vulvar basada en evidencia",
                            "Criterios claros de referencia",
                        ],
                        "puntos": [
                            "Los quistes de la glándula de Skene se ubican parauretrales en el vestíbulo anterior y pueden causar disuria o desviación del chorro; los quistes del conducto de Gartner son restos embrionarios mesonefríticos benignos en la pared anterolateral de la vagina. Ambos se vigilan si son pequeños y asintomáticos, reservando la marsupialización o escisión para síntomas urinarios, dolor o tamaño molesto. Nunca deben confundirse con un uretrocele o divertículo uretral.",
                            "Muchas pacientes acuden alarmadas por variantes anatómicas normales creyendo que son verrugas genitales: la papilomatosis vestibular (proyecciones rosadas simétricas y suaves en la cara interna de labios menores), los gránulos de Fordyce (pequeñas glándulas sebáceas amarillentas) y la carúncula uretral en mujeres posmenopáusicas. Reconocer estas entidades benignas evita tratamientos cáusticos dolorosos y cicatrices innecesarias; en contraste, los condilomas acuminados suelen ser queratósicos, confluentes e irregulares.",
                            "La educación en higiene vulvar previene gran parte de las consultas recurrentes: recomendar evitar duchas vaginales, desodorantes íntimos, talcos y ropa sintética ajustada; usar detergentes suaves sin perfume en ropa interior; secar con toques suaves en lugar de frotar; y elegir lubricantes hipoalergénicos sin glicerina ni fragancias durante las relaciones. Además, explicar los cambios normales del síndrome genitourinario de la menopausia permite ofrecer hidratantes o estrógenos locales cuando corresponde.",
                            "Para un R1, la clave en patología benigna de mama y vulva consiste en saber exactamente qué vigilar y qué escalar sin demora: referencia prioritaria a clínica de mama ante BI-RADS 4 o 5, sospecha de phyllodes, descarga hemática espontánea unilateral o discordancia clínica-imagen; y referencia o biopsia en vulva ante cualquier lesión persistente, indurada, pigmentada o masa de Bartholin en mayores de 40 años. La empatía y la claridad reducen ansiedad innecesaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 25 años acude aterrada porque vio múltiples proyecciones pequeñas, rosadas, blandas y simétricas alineadas en la cara interna de ambos labios menores. ¿Qué entidad benigna descartas antes de aplicar ácido tricloroacético?",
                            "respuesta": "La papilomatosis vestibular fisiológica, que es una variante anatómica normal (cada papila tiene su base individual, es blanda, rosada y simétrica), a diferencia de los condilomas acuminados que suelen ser asimétricos, blanquecinos, irregulares y con base compartida. Solo requiere tranquilización sin tratamiento destructivo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de categorías ACR BI-RADS y conducta ambulatoria",
                    "columnas": ["Categoría BI-RADS", "Interpretación", "Riesgo de malignidad", "Conducta recomendada"],
                    "filas": [
                        ["BI-RADS 0", "Estudio incompleto", "Indeterminado", "Proyecciones adicionales o ultrasonido"],
                        ["BI-RADS 1 / 2", "Negativo / Benigno", "0 % (tamizaje habitual)", "Continuar tamizaje por edad (si clínica normal)"],
                        ["BI-RADS 3", "Probablemente benigno", "<2 %", "Vigilancia por imagen a los 6 meses"],
                        ["BI-RADS 4 (A/B/C)", "Sospechoso de malignidad", ">2 % a <95 %", "Biopsia con aguja gruesa guiada por imagen"],
                        ["BI-RADS 5 / 6", "Altamente sugestivo / Confirmado", ">=95 % / 100 %", "Biopsia obligatoria (5) / manejo oncológico (6)"],
                    ],
                },
                "banderas_rojas": [
                    "Tranquilizar a una paciente con masa mamaria clínicamente dura o sospechosa solo porque la mastografía fue reportada como BI-RADS 1 o 2 (discordancia).",
                    "Manejar un nódulo mamario de crecimiento rápido >4 cm como simple fibroadenoma en observación sin descartar tumor phyllodes mediante biopsia.",
                    "Practicar incisión y drenaje simple de un absceso de Bartholin esperando curación definitiva, o no biopsiar una masa persistente en mayores de 40 años.",
                    "Tratar un liquen escleroso vulvar de forma intermitente solo con cremas antimicóticas o corticoides débiles sin vigilancia periódica del riesgo de carcinoma.",
                    "Aplicar tratamientos cáusticos sobre papilomatosis vestibular fisiológica o gránulos de Fordyce confundiéndolos con verrugas por VPH.",
                ],
                "perlas": [
                    "En menores de 30 años con masa mamaria palpable, el estudio inicial de elección es el ultrasonido; en >=40 años se combinan mastografía y ultrasonido.",
                    "El fibroadenoma típico pequeño BI-RADS 3 puede vigilarse; el tumor phyllodes crece rápido y exige escisión con margen >=1 cm sin axila rutinaria.",
                    "La descarga mamaria patológica es unilateral, espontánea, persistente, de un solo ducto y hemática o serosanguinolenta.",
                    "En absceso de Bartholin, el catéter de Word (4–6 semanas) se coloca dentro del introito; en recurrencias se prefiere marsupialización.",
                    "El ungüento de propionato de clobetasol al 0.05 % es la primera línea en liquen escleroso vulvar, asociado a riesgo de 4–5 % de carcinoma vulvar.",
                    "La enfermedad mamaria benigna confirmada es categoría 1 OMS/USMEC 2024 para todos los anticonceptivos hormonales.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque cuatro con patología benigna de mama, vulva y vagina. Veremos cómo abordar la mastalgia y los nódulos mamarios bajo BI-RADS, distinguir fibroadenoma de phyllodes, drenar correctamente la glándula de Bartholin y manejar las dermatosis vulvares benignas.",
                "puentes": [
                    "Comencemos diferenciando la mastalgia cíclica de la focal y el dolor extramamario antes de revisar los cambios fibroquísticos.",
                    "Analicemos el fibroadenoma frente al tumor phyllodes, las señales de descarga sospechosa y su compatibilidad con métodos anticonceptivos.",
                    "Revisemos las categorías ACR BI-RADS de cero a seis y por qué la regla de la triple prueba evita falsos seguros peligrosos.",
                    "Pasemos a la vulva con la glándula de Bartholin: cuándo vigilar, cómo usar el catéter de Word y cuándo biopsiar en mayores de cuarenta años.",
                    "Revisemos el liquen escleroso, su tratamiento con clobetasol al 0.05 por ciento y cómo diferenciarlo de la dermatitis de contacto.",
                    "Cerremos con quistes menores, variantes anatómicas normales que no deben cauterizarse y los principios de higiene vulvar.",
                ],
                "cierre": "En patología benigna de mama y vulva, el verdadero éxito consiste en tranquilizar con evidencia, aliviar sin sobretratar y jamás ignorar una masa discordante o una dermatosis refractaria.",
            },
            "tarjetas": [
                card("¿Cómo se distingue la mastalgia cíclica de la no cíclica y cuál es el pilar inicial del manejo cuando la exploración y la imagen son normales?", "La cíclica es bilateral, difusa y premenstrual; la no cíclica es unilateral y focal. Tras descartar patología, el pilar es tranquilización, sostén firme y AINEs tópicos/orales (fuera de embarazo)."),
                card("¿Qué rasgos clínicos diferencian un fibroadenoma típico de un tumor phyllodes mamario?", "El fibroadenoma aparece en <30–35 años, es pequeño, móvil y estable; el phyllodes suele aparecer en 35–55 años, crece rápido y supera 3–4 cm, con riesgo de recurrencia local."),
                card("¿Cuál es la diferencia en el tratamiento quirúrgico entre un fibroadenoma sintomático y un tumor phyllodes confirmado?", "El fibroadenoma se enuclea o extirpa sin margen amplio; el tumor phyllodes requiere escisión con márgenes negativos amplios (>=1 cm) sin disección axilar rutinaria."),
                card("¿Qué características distinguen una descarga por el pezón patológica (que exige estudio) de una fisiológica benigna?", "La patológica es unilateral, espontánea, persistente, uniductal y hemática o serosanguinolenta; la fisiológica suele ser bilateral, multiductal y solo provocada al exprimir."),
                card("¿Qué estudio de imagen mamaria es primera línea ante una masa palpable en una mujer menor de 30 años frente a una de 40 años o más?", "En <30 años: ultrasonido mamario dirigido por alta densidad glandular. En >=40 años: mastografía diagnóstica bilateral más ultrasonido dirigido."),
                card("¿Qué probabilidad de malignidad y qué conducta clínica corresponden a las categorías BI-RADS 3 y BI-RADS 4?", "BI-RADS 3: probablemente benigno (<2 % riesgo), vigilancia por imagen a 6 meses. BI-RADS 4 (A/B/C): sospechoso (>2 % a <95 %), biopsia con aguja gruesa obligatoria."),
                card("¿En qué consiste la regla de la triple evaluación mamaria y qué se hace ante discordancia?", "Combina exploración clínica, imagen (ultrasonido/mastografía) e histología (aguja gruesa). Si hay discordancia (ej. masa dura sospechosa con imagen BI-RADS 1–2), se indica biopsia sin demora."),
                card("¿Dónde se ubican anatómicamente las glándulas de Bartholin y qué manejo ambulatorio evita recurrencia frente a la incisión simple?", "En posición posterolateral del vestíbulo (4 y 8 horas). El catéter de Word colocado dentro del introito por 4–6 semanas (o marsupialización en recurrencias) evita el cierre precoz."),
                card("¿Qué indicaciones justifican antibióticos tras drenar un absceso de Bartholin y qué regla oncológica aplica en mayores de 40 años?", "Antibióticos solo si hay fiebre, celulitis extensa, inmunosupresión o ITS/SARM. En >40 años con masa nueva o persistente se biopsia la pared para descartar adenocarcinoma."),
                card("¿Cuál es la presentación clínica clásica del liquen escleroso vulvar y qué riesgo oncológico conlleva?", "Prurito nocturno intenso y placas blanquecinas atróficas en «ocho» con pérdida de arquitectura de labios menores; conlleva 4–5 % de riesgo acumulado de carcinoma epidermoide vulvar."),
                card("¿Cuál es el tratamiento tópico de primera línea del liquen escleroso vulvar según ACOG Practice Bulletin 224?", "Ungüento de propionato de clobetasol al 0.05 % (esteroide ultrapotente) con esquema inicial diario decreciente hasta mantenimiento semanal crónico y revisiones cada 6–12 meses."),
                card("¿Cómo se distingue la papilomatosis vestibular fisiológica de los condilomas acuminados para evitar sobretratamiento?", "La papilomatosis vestibular es blanda, rosada, simétrica y cada papila tiene base individual; los condilomas son irregulares, asimétricos, blanquecinos y suelen compartir base confluente."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 24 años consulta por un nódulo mamario indoloro en cuadrante superior externo de 2 cm, liso, elástico, móvil, presente desde hace ocho meses sin cambios. ¿Cuál es el primer estudio de imagen indicado?",
                    [
                        ("Ultrasonido mamario dirigido bilateral o unilateral según hallazgos clínicos", True, "Exacto: en menores de 30 años el ultrasonido es la primera línea por mayor densidad mamaria y distingue quistes simples de lesiones sólidas tipo fibroadenoma."),
                        ("Mastografía bilateral con contraste como único estudio", False, "No es el estudio inicial de elección antes de los 30 años en mujer de riesgo promedio."),
                        ("Resonancia magnética urgente y biopsia excisional sin imagen previa", False, "Excesivo para un nódulo clínicamente benigno típico en una joven de 24 años."),
                        ("Tomografía computarizada de tórax con contraste", False, "No evalúa adecuadamente el parénquima mamario."),
                    ],
                ),
                preg(
                    2,
                    "El reporte de imagen de una mujer de 51 años con microcalcificaciones agrupadas pleomórficas indica BI-RADS 4B. ¿Qué conducta corresponde?",
                    [
                        ("Vigilancia tranquila con nueva mastografía en dos años", False, "BI-RADS 4B implica sospecha intermedia de malignidad y nunca se difiere a tamizaje rutinario."),
                        ("Biopsia guiada por imagen (aguja gruesa/estereotaxia) para diagnóstico histológico", True, "Correcto: todas las subcategorías BI-RADS 4 (A, B y C) y 5 requieren confirmación histológica mediante biopsia."),
                        ("Aplicar compresas calientes y repetir ultrasonido en seis meses", False, "Conducta propia de seguimiento BI-RADS 3 no aplica a microcalcificaciones 4B."),
                        ("Prescribir analgésicos y suspender toda vigilancia", False, "Retrasa peligrosamente un posible diagnóstico de carcinoma ductal in situ o invasor."),
                    ],
                ),
                preg(
                    3,
                    "En una mujer de 46 años palpas una masa mamaria firme, irregular y poco móvil de 2.5 cm, pero la mastografía reporta únicamente mamas densas BI-RADS 1. Según la regla de la triple evaluación, ¿qué haces?",
                    [
                        ("Dar de alta porque la mastografía negativa descarta cáncer con 100 % de certeza", False, "En mamas densas la sensibilidad mastográfica cae de forma importante y jamás anula una masa clínica sospechosa."),
                        ("Esperar doce meses para ver si crece la masa", False, "Retrasar un año ante discordancia clínica-imagen deteriora el estadio y pronóstico."),
                        ("Solicitar ultrasonido complementario y realizar biopsia con aguja gruesa de la masa palpable por discordancia clínica-imagen", True, "Exacto: ante cualquier masa clínica sospechosa, el reporte negativo de mastografía no descarta malignidad y exige continuar el protocolo diagnóstico."),
                        ("Administrar vitamina E y aceite de onagra por tres meses", False, "Carece de eficacia y retrasa el diagnóstico de una lesión potencialmente maligna."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 40 años acude con crecimiento rápido en tres meses de un nódulo mamario que ahora mide 5 cm y tuvo biopsia con aguja gruesa compatible con tumor phyllodes. ¿Qué tratamiento quirúrgico es estándar?",
                    [
                        ("Enucleación simple dejando la cápsula íntegra", False, "Presenta tasas inaceptablemente altas de recurrencia local en tumor phyllodes."),
                        ("Mastectomía radical con disección axilar completa en todos los casos", False, "El tumor phyllodes rara vez disemina por vía linfática; la disección axilar no es rutinaria."),
                        ("Observación semestral con ultrasonido porque es fibroepitelial", False, "Su potencial de crecimiento y malignidad exige resección quirúrgica completa."),
                        ("Escisión quirúrgica completa con márgenes libres amplios (>=1 cm) sin disección axilar rutinaria", True, "Correcto: los márgenes amplios negativos previenen la recurrencia local y evitan morbilidad axilar innecesaria."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 28 años sin fiebre ni celulitis extensa presenta un primer episodio de absceso de glándula de Bartholin izquierda muy doloroso y fluctuante de 4 cm. ¿Cuál es el manejo ambulatorio de elección?",
                    [
                        ("Prescribir solo antibióticos orales sin drenar la colección", False, "Un absceso no drena eficazmente solo con antibióticos y mantiene dolor intenso."),
                        ("Incisión y drenaje simple cerrando con sutura continua apretada", False, "Encierra la colección nuevamente y genera recurrencia inmediata."),
                        ("Incisión en mucosa dentro del introito y colocación de catéter de Word durante 4 a 6 semanas (sin antibióticos rutinarios)", True, "Exacto: permite drenaje continuo y epitelización de un nuevo conducto disminuyendo la tasa de recurrencia."),
                        ("Escisión radical de la vulva bajo anestesia general", False, "Excesivamente mutilante para un absceso benigno."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer posmenopáusica de 64 años consulta por prurito vulvar nocturno intenso de dos años. Al explorar notas placas blanquecinas atróficas en aspecto de «papel de cigarrillo» distribuidas en figura de ocho y reabsorción parcial de labios menores. ¿Cuál es la primera línea terapéutica?",
                    [
                        ("Crema de propionato de clobetasol al 0.05 % —preferiblemente en ungüento— con esquema de inducción y mantenimiento crónico", True, "Exacto: el liquen escleroso responde de manera excelente a corticoides tópicos ultrapotentes en ungüento, junto con biopsia ante duda y seguimiento periódico."),
                        ("Fluconazol oral cada mes de forma indefinida", False, "No es una candidiasis; el tratamiento antimicótico no frena el liquen ni la cicatrización."),
                        ("Duchas vaginales con bicarbonato y jabón perfumado", False, "Agravan severamente la irritación y las fisuras."),
                        ("Hidrocortisona al 0.5 % por tres días y alta definitiva", False, "Es insuficiente para controlar la inflamación profunda y omite la vigilancia del riesgo de carcinoma vulvar."),
                    ],
                ),
                preg(
                    7,
                    "En una mujer de 34 años con historia de descarga por el pezón, ¿cuál de los siguientes patrones obliga a sospechar patología intraductal (papiloma o carcinoma) y realizar estudio dirigido?",
                    [
                        ("Bilateral, lechosa y solo al presionar ambos pezones", False, "Orienta a galactorrea fisiológica o hiperprolactinemia."),
                        ("Bilateral, verdosa escasa por múltiples conductos", False, "Suele reflejar ectasia ductal benigna."),
                        ("Unilateral, espontánea, persistente, proveniente de un solo ducto y de aspecto hemático", True, "Correcto: cumple todos los rasgos clásicos de descarga patológica que requiere imagen y valoración especializada."),
                        ("Bilateral leve durante los últimos meses de lactancia", False, "Es completamente fisiológica."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 31 años con enfermedad fibroquística benigna confirmada y mastalgia cíclica leve solicita iniciar píldoras anticonceptivas combinadas. Conforme a los Criterios Médicos de Elegibilidad (OMS / CDC USMEC 2024), ¿qué categoría corresponde?",
                    [
                        ("Categoría 4: contraindicación absoluta por riesgo de cáncer", False, "La enfermedad mamaria benigna no contraindica anticonceptivos hormonales."),
                        ("Categoría 3: evitar siempre salvo imposibilidad de otro método", False, "Incorrecto; no existe restricción clínica."),
                        ("Categoría 2 con biopsia mensual obligatoria", False, "Categoría 2 aplica a una masa aún no diagnosticada; confirmada benigna es categoría 1."),
                        ("Categoría 1: uso sin restricción para hormonales combinados y de solo progestágeno", True, "Exacto: tanto OMS MEC como USMEC 2024 clasifican la patología mamaria benigna confirmada en categoría 1."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Evaluación integral de masa mamaria joven y dermatosis vulvar posmenopáusica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 26 años con nódulo mamario móvil de 2.5 cm, firme y bien delimitado en el cuadrante superoexterno derecho, de seis meses sin crecimiento. Además refiere mastalgia bilateral los cuatro días previos a su regla. ¿Cuál es tu paso inicial?",
                        "opciones": [
                            {"t": "Indicar biopsia excisional en quirófano de inmediato sin imagen", "ok": False, "ir": "n1", "fb": "Antes de operar una masa en joven de 26 años siempre se caracteriza con imagen."},
                            {"t": "Solicitar ultrasonido mamario dirigido, tranquilizar sobre la mastalgia cíclica y recomendar sostén de buen soporte", "ok": True, "ir": "n2", "fb": "Excelente: el ultrasonido es la primera línea en <30 años y defines la naturaleza benigna de la mastalgia cíclica."},
                            {"t": "Dar únicamente vitamina E y citar en tres años sin estudiar el nódulo", "ok": False, "ir": "n1", "fb": "Toda masa palpable nueva requiere evaluación por imagen para descartar patología sólida sospechosa."},
                        ],
                    },
                    "n2": {
                        "texto": "El ultrasonido describe un nódulo sólido ovalado, circunscrito, paralelo a la piel sin flujo central anormal, clasificado como BI-RADS 3 (probable fibroadenoma). La paciente desea saber qué sigue y si puede continuar con sus pastillas anticonceptivas combinadas.",
                        "opciones": [
                            {"t": "Ofrecer vigilancia ecográfica a los 6 meses durante dos años (o biopsia si desea certeza inmediata o hay crecimiento) y tranquilizarla indicando que puede continuar su método hormonal", "ok": True, "ir": "n3", "fb": "Conducta exacta basada en ACR BI-RADS y criterios de elegibilidad OMS/CDC."},
                            {"t": "Suspender de inmediato las pastillas anticonceptivas porque todo BI-RADS 3 es cáncer", "ok": False, "ir": "n2", "fb": "BI-RADS 3 tiene riesgo <2 % y los cambios benignos no contraindican anticoncepción."},
                            {"t": "Indicar mastografía y quimioterapia preventiva", "ok": False, "ir": "n2", "fb": "Absolutamente desproporcionado ante un probable fibroadenoma."},
                        ],
                    },
                    "n3": {
                        "texto": "Más tarde valoras a la madre de la paciente, de 58 años, con prurito vulvar intenso de un año y placas blanquecinas atróficas en figura de ocho; hoy además presenta un área firme hiperqueratósica de 8 mm en labio mayor izquierdo. ¿Cuál es el manejo correcto?",
                        "opciones": [
                            {"t": "Indicar antimicótico tópico tres meses sin revisar de nuevo", "ok": False, "ir": "n3", "fb": "Retrasa el diagnóstico de liquen escleroso y pasa por alto una lesión sospechosa."},
                            {"t": "Tratar solo con clobetasol sin biopsiar el área firme hiperqueratósica", "ok": False, "ir": "n3", "fb": "Un área focal hiperqueratósica o indurada sobre liquen exige descartar carcinoma epidermoide o neoplasia intraepitelial vulvar."},
                            {"t": "Realizar biopsia por sacabocados (punch) de la zona hiperqueratósica para descartar neoplasia vulvar e iniciar ungüento de clobetasol al 0.05 % con vigilancia periódica cada 6–12 meses", "ok": True, "ir": "fin", "fb": "Cierre perfecto de todo el bloque: unes agudeza diagnóstica, prevención oncológica vulvar y manejo basado en evidencia ACOG PB 224."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 4 de Ginecología y Obstetricia R1 completado. Integraste exploración respetuosa y tamizaje, planificación familiar NOM-005/USMEC 2024, ITS CDC 2021, PALM-COEIN y patología benigna de mama y vulva.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG — Practice Bulletin No. 164: Diagnosis and Management of Benign Breast Disorders (Obstet Gynecol)", "anio": 2016, "url": "https://doi.org/10.1097/AOG.0000000000001482"},
                {"nombre": "ACOG — Practice Bulletin No. 224: Diagnosis and Management of Vulvar Skin Disorders (Obstet Gynecol)", "anio": 2020, "url": "https://doi.org/10.1097/AOG.0000000000003944"},
                {"nombre": "ACR — Breast Imaging Reporting and Data System (BI-RADS) Atlas", "anio": 2013, "url": "https://www.acr.org/Clinical-Resources/Reporting-and-Data-Systems/Bi-Rads"},
                {"nombre": "USPSTF — Screening for Breast Cancer: Recommendation Statement (JAMA)", "anio": 2024, "url": "https://doi.org/10.1001/jama.2024.5534"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(4, build_lessons(), anio="R1")
