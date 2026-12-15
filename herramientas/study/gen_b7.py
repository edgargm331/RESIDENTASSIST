"""Genera el Bloque 7 completo de TyO R1 (Infecciones Básicas, Procedimientos de R1 y Normativa):
5 temas amplios, 12 tarjetas, 8 preguntas, casos clínicos, 12 láminas Nano Banana 3 (PNG),
pósteres SVG y guiones didácticos v4.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
GALERIA = ROOT / "apps" / "study" / "galeria"
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from poster_svg import write_poster


def fig(archivo: str, descripcion: str) -> dict:
    return {"archivo": archivo, "formato": "png", "descripcion": descripcion}


def card(i: int, f: str, r: str) -> dict:
    return {"id": f"t{i}", "f": f, "r": r}


def preg(i: int, pregunta: str, opciones: list[tuple[str, bool, str]]) -> dict:
    return {
        "id": f"p{i}",
        "pregunta": pregunta,
        "opciones": [{"t": t, "ok": ok, "e": e} for t, ok, e in opciones],
    }


def build_b7() -> list[dict]:
    # =========================================================================
    # TEMA 7.1: Artritis séptica y osteomielitis aguda
    # =========================================================================
    t1 = {
        "esquema": 1,
        "slug": "infecciones-artritis-osteomielitis",
        "titulo": "Artritis séptica y osteomielitis aguda",
        "anio": "R1",
        "bloque": 7,
        "numero": 1,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Kocher MS et al. Differentiating between septic arthritis and transient synovitis of the hip (JBJS)", "anio": 1999, "url": "https://pubmed.ncbi.nlm.nih.gov/10608376/"},
            {"nombre": "IDSA Clinical Practice Guideline for Acute Hematogenous Osteomyelitis in Pediatrics", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34351423/"},
        ],
        "ilustracion": "La artritis séptica destruye cartílago hialino en horas mediante enzimas proteolíticas: punciona SIEMPRE antes de dar antibióticos, aplica criterios de Kocher en cadera pediátrica y drena de urgencia.",
        "preguntaInicial": "Un niño de 5 años llega febril, se rehúsa a apoyar la pierna y mantiene la cadera flexionada y en rotación externa: ¿qué cuatro criterios de Kocher calculas y por qué debes aspirar la articulación antes de la primera dosis de antibiótico?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Pocas urgencias en ortopedia castigan tanto un retraso de doce horas como una artritis séptica o una osteomielitis aguda complicada. El pus intraarticular libera enzimas bacterianas y leucocitarias que degradan los proteoglicanos del cartílago hialino desde las primeras horas y comprometen la irrigación epifisaria. Tu rol en urgencias es sospechar rápido, puncionar antes del antibiótico, drenar sin demora y elegir cobertura empírica dirigida.",
            "secciones": [
                {
                    "titulo": "Fisiopatología de la osteomielitis hematógena y la artritis séptica",
                    "rotulos": ["Asas capilares metafisarias en niños", "Por qué la cadera y el hombro se infectan desde la metáfisis", "Condrólisis enzimática en horas"],
                    "puntos": [
                        "En los niños, las arterias nutricias de la metáfisis forman asas capilares en horquilla de flujo lento sin células fagocíticas reticuloendoteliales justo debajo de la placa de crecimiento. Esa turbulencia permite que bacterias circulantes tras una bacteriemia transitoria —encabezadas por Staphylococcus aureus— se depositen, proliferen y formen un absceso subperióstico que despega el periostio y produce dolor óseo focal intenso.",
                        "En cuatro articulaciones —cadera, hombro, codo y tobillo—, la metáfisis es parcialmente intracapsular. Por eso una osteomielitis metafisaria del cuello femoral puede romperse directamente hacia la cavidad articular y provocar una artritis séptica secundaria, especialmente peligrosa en lactantes y niños pequeños donde además el aumento de presión intracapsular trombosa los vasos de la cabeza femoral.",
                        "Dentro de la articulación, las metaloproteinasas liberadas por neutrófilos, condrocitos activados y toxinas bacterianas destruyen la matriz de proteoglicanos y colágeno del cartílago articular en cuestión de veinticuatro a cuarenta y ocho horas. Por esa razón, la artritis séptica constituye una verdadera urgencia quirúrgica de descompresión y lavado articular.",
                    ],
                    "figura": fig("infec-nb3-osteomielitis", "Corte sagital de una metáfisis pediátrica con osteomielitis hematógena aguda: colonización bacteriana en asas capilares lentas, formación de absceso subperióstico y propagación contigua hacia el espacio articular."),
                },
                {
                    "titulo": "Criterios de Kocher e interpretación del líquido sinovial",
                    "rotulos": ["Los cuatro criterios clásicos de Kocher y la PCR", "Regla de oro: aspirar ANTES del antibiótico", "Umbrales celulares en el líquido articular"],
                    "puntos": [
                        "Para diferenciar artritis séptica de cadera de sinovitis transitoria benigna en niños, Kocher estableció cuatro variables independientes: fiebre mayor de treinta y ocho punto cinco grados, incapacidad absoluta para cargar peso, leucocitos séricos mayores de doce mil por microlitro y velocidad de sedimentación globular mayor de cuarenta milímetros por hora. Con tres criterios la probabilidad de artritis séptica supera noventa y tres por ciento y con cuatro se acerca al noventa y nueve por ciento; Caird añadió posteriormente una proteína C reactiva mayor de veinte miligramos por litro como quinto predictor de altísimo valor.",
                        "A menos que el paciente esté en choque séptico inminente, obtén siempre muestra de líquido sinovial y hemocultivos ANTES de iniciar antibióticos intravenosos para no esterilizar los cultivos y perder la sensibilidad antimicrobiana. En la cadera, el ultrasonido confirma rápidamente derrame articular y guía la punción; recuerda que un ultrasonido sin derrame no excluye osteomielitis pélvica o piomiositis.",
                        "En una articulación nativa, un recuento de líquido sinovial mayor de cincuenta mil leucocitos por microlitro con más de setenta y cinco a ochenta por ciento de polimorfonucleares es altamente sugestivo de artritis séptica, aunque recuentos menores (veinticinco a cincuenta mil) NO la descartan si el paciente ya recibió antibióticos, está inmunocomprometido o presenta clínica florida. Solicita siempre conteo celular con diferencial, tinción de Gram, cultivo aerobio/anaerobio y búsqueda de cristales para descartar gota o seudogota.",
                    ],
                    "figura": fig("infec-nb3-artritis-septica", "Corte anatómico de rodilla con artritis séptica aguda: sinovitis hiperémica, derrame purulento causando condrólisis y aguja de artrocentesis diagnóstica accediendo al receso suprapatelar superolateral."),
                    "ejercicio": {
                        "pregunta": "Un adulto llega con rodilla caliente, eritematosa y dolor severo a la mínima movilidad; la artrocentesis arroja 68,000 leucocitos/µL con 90 % de neutrófilos, sin cristales, y tinción de Gram aún negativa. ¿Descartas artritis séptica por el Gram negativo?",
                        "respuesta": "Jamás. La tinción de Gram tiene baja sensibilidad (30–50 %); con 68,000 leucocitos y 90 % PMN en clínica compatible, el diagnóstico operativo es artritis séptica y requiere lavado quirúrgico urgente y antibiótico IV.",
                    },
                },
                {
                    "titulo": "Lavado articular urgente y antibioticoterapia empírica por edad",
                    "rotulos": ["Drenaje quirúrgico abierto o artroscópico", "Microbiología clave por grupo de edad", "Esquema empírico inicial y ajuste dirigido"],
                    "puntos": [
                        "El tratamiento definitivo de la artritis séptica combina descompresión y lavado articular abundante (artrotomía abierta en cadera y hombro o lavado artroscópico/abierto en rodilla) con antibióticos intravenosos dirigidos. El drenaje por punciones repetidas NO sustituye al lavado quirúrgico en cadera, hombro, articulaciones con loculación o prótesis.",
                        "El microorganismo más frecuente en todos los grupos de edad es Staphylococcus aureus (incluyendo cepas resistentes a meticilina o SARM). Sin embargo, debes recordar excepciones obligatorias de examen y guardia: en neonatos añade estreptococo del grupo B y bacilos gramnegativos; en niños menores de cuatro años considera Kingella kingae (frecuentemente con fiebre baja y cultivos estándar negativos si no se siembra en frasco de hemocultivo); en adultos jóvenes sexualmente activos piensa en Neisseria gonorrhoeae; en pacientes con anemia de células falciformes piensa en Salmonella junto con S. aureus; y en heridas punzantes a través de tenis piensa en Pseudomonas aeruginosa.",
                        "Mientras llegan cultivos, un esquema empírico robusto cubre SARM (vancomicina o clindamicina según resistencia local) más cobertura gramnegativa en ancianos, neonatos o inmunocomprometidos (ceftriaxona o cefepima). Una vez identificado el germen, se desescala al antibiótico de menor espectro y se completa el curso (usualmente dos a cuatro semanas en artritis séptica y cuatro a seis semanas en osteomielitis, pudiendo pasar a vía oral cuando la PCR y la clínica mejoran claramente).",
                    ],
                },
                {
                    "titulo": "Imagenología en osteomielitis aguda y diferencia con infección periprotésica",
                    "rotulos": ["Por qué la radiografía inicial es normal", "Resonancia magnética como estándar de oro", "Señal de alerta en prótesis articular"],
                    "puntos": [
                        "En la osteomielitis aguda hematógena, las radiografías simples son normales durante los primeros diez a catorce días porque se requiere treinta a cincuenta por ciento de pérdida mineral ósea para que aparezca osteólisis o reacción perióstica visible. Las radiografías se piden de entrada para descartar fractura, tumor o cuerpo extraño, nunca para excluir osteomielitis aguda.",
                        "La resonancia magnética con gadolinio es el estudio de imagen de elección: detecta edema medular desde las primeras veinticuatro a cuarenta y ocho horas, delimita abscesos subperiósticos o intraóseos que requieren drenaje quirúrgico y revela derrame articular contiguo.",
                        "En un paciente con prótesis de rodilla o cadera y dolor o derrame agudo, los umbrales celulares son mucho más estrictos que en una articulación nativa (incluso >3,000 leucocitos/µL en infección crónica o >10,000 en aguda son altamente sospechosos), y NUNCA debes dar antibióticos empíricos orales antes de que traumatología tome cultivos profundos estériles.",
                    ],
                },
            ],
            "perlas": [
                "Aspira la articulación y toma hemocultivos ANTES de administrar antibióticos (salvo choque séptico inminente).",
                "Un Gram negativo NO descarta artritis séptica; >50,000 leucocitos con >75–80 % PMN exige lavado quirúrgico urgente.",
                "Recuerda los 4 criterios de Kocher (fiebre >38.5 °C, no apoya, leucocitos >12,000, VSG >40) más PCR >20 mg/L en cadera pediátrica.",
                "En osteomielitis aguda la radiografía inicial es normal los primeros 10–14 días; la RM es el estudio diagnóstico de elección.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuál es el agente etiológico más frecuente de artritis séptica y osteomielitis aguda en todas las edades?", "Staphylococcus aureus (incluyendo SARM)."),
            card(2, "¿Por qué la osteomielitis hematógena infantil suele iniciar en la metáfisis?", "Por las asas capilares en horquilla de flujo lento y escasa actividad fagocítica justo debajo de la fisis."),
            card(3, "¿Qué cuatro articulaciones tienen metáfisis intracapsular con riesgo de artritis séptica secundaria?", "Cadera, hombro, codo y tobillo."),
            card(4, "¿Cuáles son los cuatro criterios clásicos de Kocher para artritis séptica de cadera pediátrica?", "Fiebre >38.5 °C, incapacidad de cargar peso, leucocitos >12,000/µL y VSG >40 mm/h (Caird añade PCR >20 mg/L)."),
            card(5, "¿Cuál es el umbral clásico de líquido sinovial sugestivo de artritis séptica en articulación nativa?", ">50,000 leucocitos/µL con >75–80 % polimorfonucleares."),
            card(6, "¿Por qué debe realizarse la artrocentesis ANTES de la primera dosis de antibiótico?", "Para evitar esterilizar el líquido sinovial y conservar la identificación microbiológica y sensibilidad."),
            card(7, "¿Un resultado de tinción de Gram negativo descarta artritis séptica?", "No; la sensibilidad del Gram es solo de 30–50 %."),
            card(8, "¿Qué microorganismo debes sospechar en osteomielitis de un paciente con anemia de células falciformes?", "Salmonella spp. (además de S. aureus, que sigue siendo muy frecuente)."),
            card(9, "¿Qué bacteria clásica causa artritis séptica en niños menores de 4 años con presentación subaguda y cultivos difíciles?", "Kingella kingae (mejora su aislamiento inoculando líquido sinovial en frascos de hemocultivo)."),
            card(10, "¿Qué agente causa osteomielitis del pie tras herida punzante a través de un calzado deportivo (tenis)?", "Pseudomonas aeruginosa."),
            card(11, "¿Por qué la radiografía simple inicial es normal en la osteomielitis aguda?", "Tarda 10–14 días (y 30–50 % de pérdida mineral) en mostrar cambios óseos; la RM es el estándar de oro precoz."),
            card(12, "¿Qué caracteriza a la artritis séptica por Neisseria gonorrhoeae en adultos jóvenes?", "Tenosinovitis, poliartralgias migratorias o monoartritis con lesiones cutáneas pustulosas; suele responder rápidamente a ceftriaxona."),
        ],
        "preguntas": [
            preg(1, "Un niño de 4 años llega con temperatura de 39.1 °C, negativa absoluta a apoyar la pierna derecha, cadera en flexión-abducción-rotación externa, leucocitos de 15,800/µL, VSG de 56 mm/h y PCR de 48 mg/L. ¿Cuál es el diagnóstico más probable y la conducta inmediata?", [
                ("Artritis séptica de cadera (4/4 criterios de Kocher + PCR elevada); realizar ultrasonido/punción diagnóstica y lavado quirúrgico urgente + antibiótico IV", True, "Cumple todos los criterios de Kocher y Caird (>99 % de probabilidad); requiere drenaje urgente para proteger la cabeza femoral."),
                ("Sinovitis transitoria de cadera; dar ibuprofeno oral y alta", False, "La sinovitis transitoria cursa afebril o con febrícula y reactantes normales/bajos."),
                ("Enfermedad de Legg-Calvé-Perthes; observación ambulatoria", False, "Es un cuadro crónico afebril sin elevación marcada de leucocitos ni PCR."),
                ("Iniciar amoxicilina oral y valorar en 72 horas sin aspirar", False, "Retrasa el drenaje y destruye el cartílago articular."),
            ]),
            preg(2, "Un varón de 58 años presenta rodilla muy dolorosa, caliente y edematosa con fiebre de 38.6 °C. ¿Cuál es el orden correcto de acciones en urgencias estando hemodinámicamente estable?", [
                ("Artrocentesis estéril + hemocultivos primero, luego iniciar antibiótico IV empírico y activar lavado quirúrgico", True, "Obtener muestras microbiológicas antes del antibiótico maximiza el rendimiento diagnóstico sin retrasar el manejo."),
                ("Administrar dos dosis de vancomicina IV y aspirar la rodilla al día siguiente", False, "Los antibióticos previos reducen drásticamente la positividad del cultivo."),
                ("Hacer resonancia magnética y esperar 48 horas antes de puncionar", False, "La punción directa de rodilla es inmediata y diagnóstica."),
                ("Dar AINE y vendaje compresivo por cinco días", False, "Permite destrucción irreversible del cartílago."),
            ]),
            preg(3, "El líquido sinovial de una rodilla nativa reporta 74,000 leucocitos/µL, 92 % neutrófilos, ausencia de cristales y Gram sin bacterias visibles. ¿Cuál es tu interpretación?", [
                ("Artritis séptica muy probable pese al Gram negativo; mantener antibiótico IV y realizar lavado articular urgente", True, "El Gram es negativo hasta en la mitad de los casos confirmados; el recuento >50,000 con >80 % PMN manda."),
                ("Descarta infección por completo gracias al Gram negativo", False, "Error peligroso por baja sensibilidad del Gram."),
                ("Confirma artrosis mecánica simple", False, "La artrosis presenta <2,000 leucocitos/µL."),
                ("Indica únicamente hemartrosis traumática", False, "No explica 92 % de neutrófilos con 74,000 células."),
            ]),
            preg(4, "Un niño de 7 años tiene dolor metafisario intenso en tibia proximal con fiebre de 48 horas y PCR muy elevada. La radiografía de tibia es completamente normal. ¿Qué estudio de imagen sigue?", [
                ("Resonancia magnética con contraste para detectar osteomielitis aguda y descartar absceso subperióstico", True, "Las placas simples son normales los primeros 10–14 días; la RM diagnostica desde las primeras 24–48 h."),
                ("Descartar osteomielitis porque la placa es normal", False, "La radiografía normal jamás excluye osteomielitis aguda temprana."),
                ("Repetir la misma radiografía cada 6 horas", False, "No mostrará cambios óseos en horas."),
                ("No hacer nada hasta que aparezca una fístula", False, "Retraso inaceptable que genera secuestros y cronicidad."),
            ]),
            preg(5, "Un niño de 9 años con anemia de células falciformes desarrolla osteomielitis aguda diafisaria. Además de Staphylococcus aureus, ¿qué patógeno específico debe cubrir el esquema empírico?", [
                ("Salmonella spp.", True, "Los microinfartos intestinales y óseos predisponen de forma clásica a osteomielitis por Salmonella en drepanocitosis."),
                ("Pseudomonas aeruginosa exclusivamente", False, "Pseudomonas se asocia clásicamente a herida punzante a través de calzado deportivo."),
                ("Neisseria gonorrhoeae", False, "Propia de adultos jóvenes sexualmente activos."),
                ("Borrelia burgdorferi", False, "Produce artritis de Lyme subaguda, no osteomielitis falciforme."),
            ]),
            preg(6, "Un paciente pisa un clavo oxidado atravesando la suela de goma de su tenis y desarrolla osteomielitis plantar una semana después. ¿Qué microorganismo debes cubrir empíricamente?", [
                ("Pseudomonas aeruginosa (además de flora cutánea como S. aureus)", True, "Pseudomonas coloniza la espuma húmeda de las suelas de calzado deportivo."),
                ("Kingella kingae", False, "Típica de niños menores de 4 años."),
                ("Brucella melitensis", False, "Asociada a lácteos no pasteurizados."),
                ("Streptococcus agalactiae", False, "Característico de neonatos."),
            ]),
            preg(7, "¿Por qué una osteomielitis metafisaria proximal de fémur en un niño pequeño evoluciona con tanta facilidad a artritis séptica de cadera?", [
                ("Porque la metáfisis proximal del fémur es intracapsular y el absceso subperióstico se rompe directamente al espacio articular", True, "Ocurre en las cuatro articulaciones con metáfisis intracapsular: cadera, hombro, codo y tobillo."),
                ("Porque la cadera no tiene cápsula articular", False, "Al contrario, tiene una cápsula gruesa y hermética que además atrapa la presión."),
                ("Porque la fisis bloquea la salida de pus hacia afuera del hueso", False, "El pus atraviesa la cortical metafisaria lateral dentro de la cápsula."),
                ("Porque los niños no producen neutrófilos", False, "Falso."),
            ]),
            preg(8, "Un paciente con prótesis total de rodilla de tres años de evolución consulta por dolor progresivo y derrame moderado sin sepsis sistémica. ¿Qué error debes evitar en urgencias?", [
                ("Iniciar antibióticos orales empíricos antes de que ortopedia realice artrocentesis estéril y cultivos", True, "Dar antibióticos antes de cultivar arruina el aislamiento del germen y dificulta la elección entre recambio en uno o dos tiempos."),
                ("Solicitar PCR y VSG séricas", False, "Son pruebas de tamizaje iniciales muy útiles."),
                ("Tomar radiografías para evaluar aflojamiento u osteólisis", False, "Siempre deben solicitarse."),
                ("Referir de inmediato a valoración por ortopedia", False, "Es la conducta correcta."),
            ]),
        ],
        "caso": {
            "titulo": "Niño febril que rehúsa apoyar la pierna",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Recibes a un niño de 5 años con 24 horas de fiebre de 38.9 °C, llanto al mover la cadera izquierda y negativa total a caminar. Leucocitos 14,500/µL, VSG 52 mm/h y PCR 44 mg/L. ¿Cuál es el paso diagnóstico prioritario?",
                    "opciones": [
                        {"t": "Ultrasonido de cadera y punción articular diagnóstica antes de iniciar antibióticos IV", "fb": "Cumple 4/4 criterios de Kocher + PCR elevada; confirmar derrame y aspirar antes del antibiótico guía el drenaje urgente.", "ir": "n1", "ok": True},
                        {"t": "Dar paracetamol, amoxicilina oral y revalorar en cinco días", "fb": "Tratar una artritis séptica de cadera como sinovitis transitoria provoca condrólisis y necrosis avascular de la cabeza femoral.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "La aspiración guiada obtiene líquido turbio con 82,000 leucocitos/µL y 88 % PMN. ¿Cuál es el tratamiento definitivo inmediato?",
                    "opciones": [
                        {"t": "Artrotomía y lavado quirúrgico urgente de cadera más antibiótico IV empírico con cobertura para S. aureus (incluyendo SARM)", "fb": "La cadera requiere descompresión quirúrgica urgente junto con antibioticoterapia IV.", "ir": "fin", "ok": True},
                        {"t": "Solo antibiótico oral sin cirugía porque ya se aspiró una jeringa", "fb": "La aspiración diagnóstica no descomprime ni limpia adecuadamente una cadera séptica.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Aplicar Kocher + PCR, puncionar antes del antibiótico y descomprimir quirúrgicamente de inmediato preserva la cadera del paciente.",
                },
            },
        },
        "guion": {
            "entrada": "En infecciones musculoesqueléticas, el reloj corre en contra del cartílago y del hueso desde el primer minuto. Hoy vamos a aprender a reconocer sin dudas una artritis séptica y una osteomielitis aguda, interpretar el líquido sinovial y activar el lavado quirúrgico a tiempo.",
            "puentes": [
                "Empecemos por la biología que explica por qué el pus invade la metáfisis infantil y destruye el cartílago en horas.",
                "Pasemos a la cabecera del paciente: los criterios de Kocher y las cifras exactas del líquido sinovial.",
                "Ordenemos ahora el lavado quirúrgico y la antibioticoterapia empírica según la edad y los factores de riesgo.",
                "Cerremos con la imagenología en osteomielitis aguda y la precaución obligatoria frente a una prótesis dolorosa.",
            ],
            "cierre": "Recuerda tres reglas vitales: punciona siempre antes del antibiótico, un Gram negativo jamás descarta artritis séptica y en osteomielitis aguda confía en la resonancia magnética, no en una radiografía inicial normal.",
        },
    }

    # =========================================================================
    # TEMA 7.2: Infecciones de tejidos blandos y mano (Kanavel y fascitis)
    # =========================================================================
    t2 = {
        "esquema": 1,
        "slug": "infecciones-tejidos-blandos-mano",
        "titulo": "Infecciones de tejidos blandos y mano",
        "anio": "R1",
        "bloque": 7,
        "numero": 2,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "IDSA Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24973422/"},
            {"nombre": "Kanavel AB. Infections of the Hand (signos de tenosinovitis flexora purulenta)", "anio": 1912, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5845920/"},
        ],
        "ilustracion": "Distingue con precisión clínica entre infecciones superficiales tratables en consulta, la tenosinovitis flexora purulenta (cuatro signos de Kanavel) y la fascitis necrotizante, donde el dolor desproporcionado obliga a operar de inmediato.",
        "preguntaInicial": "Un paciente diabético llega con edema leve en la pierna pero refiere dolor insoportable 10/10 que se extiende más allá del eritema, fiebre y taquicardia: ¿esperas una resonancia magnética o activas quirófano?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "En urgencias ortopédicas llegan a diario extremidades rojas y calientes. El reto del residente de primer año es separar rápidamente tres mundos: las infecciones superficiales (celulitis, paroniquia y abscesos localizados), la tenosinovitis flexora purulenta que necrosa el tendón en días, y la fascitis necrotizante que mata al paciente en horas si te demoras pidiendo estudios innecesarios.",
            "secciones": [
                {
                    "titulo": "Celulitis, abscesos, paroniquia y panadizo (felón)",
                    "rotulos": ["Delimitación con marcador en celulitis", "Paroniquia aguda frente a panadizo del pulpejo", "Absceso fluctuante: drenar primero"],
                    "puntos": [
                        "La celulitis es una infección difusa de dermis y tejido subcutáneo sin colección drenable, generalmente por estreptococos betahemolíticos o S. aureus. Al valorarla en urgencias, traza siempre el borde del eritema con un marcador indeleble anotando la hora: esto permite medir objetivamente si progresa o retrocede con el antibiótico y evita confundir una fascitis rápida con celulitis simple.",
                        "En la punta del dedo debes distinguir dos cuadros distintos: la paroniquia es una infección del pliegue ungueal lateral (frecuentemente tras padrastro o manicura) que, si ya tiene pus, se drena levantando suavemente el eponiquio o con pequeña incisión paralela al borde; el panadizo o felón es una infección cerrada de los septos fibrosos del pulpejo con dolor pulsátil extremo que requiere incisión lateral longitudinal (evitando incisiones en boca de pez que dejan cicatriz insensible en la yema) para prevenir osteomielitis de la falange distal.",
                        "Ante cualquier absceso cutáneo fluctuante, el pilar terapéutico es la incisión y drenaje quirúrgico con desbridamiento de lóculos; los antibióticos solos rara vez penetran una colección purulenta madura y se reservan como complemento si hay celulitis extensa, signos sistémicos, inmunosupresión o localización en mano/cara.",
                    ],
                },
                {
                    "titulo": "Tenosinovitis flexora purulenta y los cuatro signos de Kanavel",
                    "rotulos": ["Los cuatro signos cardinales de Kanavel", "Cuál es el signo más temprano y sensible", "Vainas del pulgar y meñique: absceso en herradura"],
                    "puntos": [
                        "La tenosinovitis flexora purulenta es una infección bacteriana dentro de la vaina cerrada de los tendones flexores de un dedo, usualmente tras una punción mínima en el pliegue palmar. La presión dentro de la vaina oblitera los vínculos vasculares del tendón y produce necrosis tendinosa y rigidez permanente si no se drena urgentemente.",
                        "Recuerda de memoria los cuatro signos cardinales de Kanavel: primero, edema fusiforme simétrico de todo el dedo ('dedo en salchicha'); segundo, postura en ligera flexión en reposo para maximizar el volumen de la vaina; tercero, dolor exquisito a la palpación a lo largo de todo el trayecto de la vaina flexora; y cuarto, dolor intenso al extender pasivamente la punta del dedo, que suele ser el signo más temprano y sensible.",
                        "La vaina flexora del pulgar (bolsa radial) y la del meñique (bolsa cubital) suelen comunicarse en el espacio de Parona en la muñeca; una infección en cualquiera de estos dos dedos puede diseminarse al otro formando un 'absceso en herradura'. El manejo estándar consiste en antibióticos IV empíricos con cobertura para SARM y flora mixta y lavado quirúrgico urgente de la vaina (técnica cerrada con catéter entre dos pequeñas incisiones o abierta si hay necrosis), seguido de rehabilitación precoz.",
                    ],
                    "figura": fig("infec-nb3-kanavel", "Anatomía palmar de un dedo con tenosinovitis flexora purulenta ilustrando los hallazgos de Kanavel: edema fusiforme global, postura en flexión y distensión purulenta de la vaina flexora."),
                    "ejercicio": {
                        "pregunta": "Una jardinera se pincha la cara palmar del índice con una espina de rosa. A las 36 horas tiene el dedo engrosado en salchicha, semiflexionado y grita de dolor al intentar extender pasivamente la falange distal. ¿Qué diagnóstico haces y cuál es el tratamiento?",
                        "respuesta": "Tenosinovitis flexora purulenta (cumple los signos de Kanavel). Requiere antibióticos intravenosos empíricos y drenaje con lavado quirúrgico urgente de la vaina flexora.",
                    },
                },
                {
                    "titulo": "Fascitis necrotizante: diagnóstico clínico y urgencia vital",
                    "rotulos": ["Dolor desproporcionado más allá del eritema", "Tipo uno polimicrobiana frente a tipo dos monomicrobiana", "Escala LRINEC como apoyo, nunca para retrasar quirófano"],
                    "puntos": [
                        "La fascitis necrotizante es una infección fulminante que avanza a gran velocidad a lo largo de los planos fasciales profundos trombosando los vasos perforantes cutáneos, con mortalidad de veinte a cuarenta por ciento que se duplica si el desbridamiento se retrasa más de veinticuatro horas. Al inicio la piel puede parecer casi normal o solo con celulitis leve: la bandera roja cardinal es el dolor desproporcionado al aspecto cutáneo que rebasa los bordes del eritema, seguido luego por flictenas hemorrágicas, anestesia cutánea, crepitación y choque séptico.",
                        "Se reconocen dos tipos principales: el tipo uno es polimicrobiano (aerobios y anaerobios, típico de diabéticos, inmunocomprometidos o postquirúrgicos, a veces con gas subcutáneo en radiografía); el tipo dos es monomicrobiano, clásicamente causado por Streptococcus pyogenes del grupo A o SARM, capaz de afectar a adultos jóvenes sanos tras una abrasión menor.",
                        "La escala de laboratorio LRINEC (que pondera PCR, leucocitos, hemoglobina, sodio, creatinina y glucosa; puntaje ≥6 sospechoso y ≥8 alto riesgo) sirve como herramienta auxiliar, pero tiene baja sensibilidad temprana: un puntaje LRINEC bajo NUNCA descarta fascitis necrotizante y jamás debes retrasar la cirugía esperando una resonancia magnética.",
                    ],
                    "figura": fig("infec-nb3-fascitis", "Corte anatómico de extremidad con fascitis necrotizante avanzando por la fascia profunda con trombosis microvascular, edema tisular y necrosis fascial bajo piel inicialmente poco alterada."),
                },
                {
                    "titulo": "Desbridamiento quirúrgico radical y triple terapia antibiótica",
                    "rotulos": ["Prueba del dedo y exudado en agua de lavar platos", "Desbridamiento amplio y reexploración a 24 horas", "Vancomicina + piperacilina-tazobactam + clindamicina"],
                    "puntos": [
                        "El diagnóstico definitivo de fascitis necrotizante es quirúrgico: al incidir la fascia se observa tejido grisáceo necrótico que no sangra, exudado turbio característico en 'agua de lavar platos' (dishwater fluid) y separación fácil de la fascia con un dedo sin resistencia ('prueba del dedo' positiva).",
                        "La cirugía consiste en desbridamiento agresivo e inmediato de TODO el tejido necrótico hasta alcanzar tejido sano sangrante, dejando la herida abierta con curación húmeda o terapia de presión negativa, y programando de forma obligatoria una segunda revisión quirúrgica ('second look') a las veinticuatro horas para resecar cualquier borde que haya progresado.",
                        "Simultáneamente con la reanimación en terapia intensiva se inicia triple terapia antibiótica empírica IV de amplio espectro: vancomicina (o linezolid) para SARM, piperacilina-tazobactam o meropenem para gramnegativos y anaerobios, y clindamicina (o linezolid) específicamente por su efecto inhibidor de la síntesis ribosómica de exotoxinas bacterianas en estreptococos y estafilococos.",
                    ],
                    "ejercicio": {
                        "pregunta": "¿Por qué se añade clindamicina al esquema empírico de la fascitis necrotizante aunque el paciente ya reciba vancomicina y meropenem?",
                        "respuesta": "Porque la clindamicina inhibe la subunidad ribosómica 50S y bloquea directamente la producción de exotoxinas superantigénicas responsables del choque tóxico y la destrucción tisular rápida.",
                    },
                },
            ],
            "perlas": [
                "Marca siempre el borde de toda celulitis con tinta y hora para medir objetivamente su velocidad de avance.",
                "Los 4 signos de Kanavel (edema fusiforme, dedo flexionado, dolor en trayecto flexor y dolor al estiramiento pasivo) definen la tenosinovitis flexora purulenta: drenaje urgente.",
                "Dolor desproporcionado más allá del eritema + toxicidad sistémica = fascitis necrotizante hasta probar lo contrario; NUNCA retrases quirófano por una RM ni por un LRINEC bajo.",
                "En fascitis necrotizante combina reanimación, desbridamiento radical con second-look a 24 h y triple terapia IV con clindamicina antitoxina.",
            ],
        },
        "tarjetas": [
            card(1, "¿Qué medida física simple en urgencias permite vigilar objetivamente la evolución de una celulitis?", "Marcar el perímetro del eritema con tinta indeleble anotando la hora exacta."),
            card(2, "¿En qué se diferencian paroniquia y panadizo (felón)?", "Paroniquia afecta el pliegue ungueal; el panadizo (felón) infecta los compartimentos fibrosos cerrados del pulpejo."),
            card(3, "¿Cuál es la incisión correcta para drenar un panadizo del pulpejo y cuál se evita?", "Incisión longitudinal lateral (en el lado no dominante de pinza); se evita la incisión en boca de pez en la punta por dejar cicatriz dolorosa."),
            card(4, "¿Cuáles son los cuatro signos cardinales de Kanavel?", "Edema fusiforme del dedo, postura en flexión, dolor a la palpación del trayecto flexor y dolor intenso a la extensión pasiva."),
            card(5, "¿Cuál suele ser el signo de Kanavel más temprano y sensible?", "El dolor intenso a la extensión pasiva del dedo."),
            card(6, "¿Por qué una infección flexora del pulgar o del meñique puede formar un 'absceso en herradura'?", "Porque la bolsa radial (pulgar) y la bolsa cubital (meñique) suelen comunicarse en el espacio de Parona en la muñeca."),
            card(7, "¿Cuál es la señal clínica más temprana y alarmante de fascitis necrotizante?", "Dolor desproporcionado al aspecto externo de la piel que se extiende más allá del eritema, acompañado de deterioro sistémico."),
            card(8, "¿Un puntaje LRINEC menor de 6 descarta una fascitis necrotizante?", "No; LRINEC es solo apoyo diagnóstico y jamás debe retrasar el desbridamiento ante sospecha clínica."),
            card(9, "¿Qué es la 'prueba del dedo' positiva durante la exploración quirúrgica de fascitis necrotizante?", "Disección fácil sin resistencia de la fascia superficial grisácea con salida de líquido en 'agua de lavar platos' y ausencia de sangrado."),
            card(10, "¿Cuál es el esquema antibiótico empírico clásico de triple cobertura en fascitis necrotizante?", "Vancomicina (SARM) + piperacilina-tazobactam o carbapenémico (gramnegativos/anaerobios) + clindamicina (antitoxina)."),
            card(11, "¿Por qué se incluye clindamicina en el tratamiento de la fascitis necrotizante?", "Inhibe la síntesis proteica ribosómica y frena la liberación de exotoxinas bacterianas."),
            card(12, "¿Cuándo debe programarse la revisión quirúrgica ('second look') tras el primer desbridamiento de fascitis necrotizante?", "De forma rutinaria a las 24 horas para resecar cualquier tejido necrótico adicional."),
        ],
        "preguntas": [
            preg(1, "Un carpintero se pincha la cara palmar del dedo anular con una astilla. Dos días después presenta el dedo completamente hinchado en salchicha, ligeramente flexionado, muy doloroso al palpar la cara palmar y con dolor intolerable al intentar estirarlo pasivamente. ¿Cuál es el diagnóstico?", [
                ("Tenosinovitis flexora purulenta (4/4 signos de Kanavel)", True, "Cumple los cuatro signos cardinales de Kanavel y exige drenaje quirúrgico urgente y antibióticos IV."),
                ("Paroniquia simple", False, "La paroniquia se limita al borde ungueal y no causa dolor a lo largo de toda la vaina ni al estiramiento pasivo."),
                ("Dedo en gatillo mecánico benigno", False, "Cursa crónico sin edema fusiforme agudo ni infección."),
                ("Fractura de Bennett", False, "Afecta la base del primer metacarpiano."),
            ]),
            preg(2, "Un paciente diabético de 54 años acude con celulitis aparentemente leve en la pantorrilla izquierda, pero refiere dolor insoportable 10/10 que sube hasta el muslo, fiebre de 39 °C, taquicardia de 124/min y flictenas violáceas nacientes. Su puntaje LRINEC es 5. ¿Cuál es la conducta correcta?", [
                ("Activar desbridamiento quirúrgico inmediato y triple terapia antibiótica IV (vancomicina + piperacilina-tazobactam + clindamicina) con reanimación", True, "La sospecha clínica de fascitis necrotizante manda por encima de un LRINEC <6; esperar imagen o laboratorio aumenta drásticamente la mortalidad."),
                ("Descartar fascitis porque el LRINEC es menor de 6 y dar cefalexina oral", False, "Un LRINEC bajo no excluye fascitis necrotizante."),
                ("Solicitar resonancia magnética para mañana por la mañana", False, "Jamás se retrasa quirófano por una RM ante sospecha clínica de fascitis."),
                ("Aplicar crema antibiótica tópica y observar 24 horas", False, "Potencialmente fatal."),
            ]),
            preg(3, "En la triple terapia antibiótica empírica para fascitis necrotizante, ¿cuál es el propósito farmacológico principal de agregar clindamicina?", [
                ("Bloquear la síntesis de exotoxinas bacterianas al inhibir la subunidad ribosómica 50S", True, "Reduce la tormenta de toxinas estreptocócicas y estafilocócicas incluso en bacterias en fase estacionaria."),
                ("Sustituir por completo el desbridamiento quirúrgico", False, "Ningún antibiótico sustituye al desbridamiento radical."),
                ("Tratar infecciones micóticas profundas", False, "Clindamicina es antibacteriana, no antifúngica."),
                ("Prevenir trombosis venosa profunda", False, "No tiene efecto anticoagulante."),
            ]),
            preg(4, "Una paciente tiene un panadizo (felón) purulento a tensión en el pulpejo del dedo índice. ¿Por qué debe drenarse oportunamente con una incisión lateral longitudinal?", [
                ("Para descomprimir los septos fibrosos cerrados, evitar necrosis del pulpejo y osteomielitis de la falange distal sin dejar cicatriz dolorosa en la superficie de pinza", True, "Los tabiques fibrosos crean un síndrome compartimental en miniatura en el pulpejo."),
                ("Porque los antibióticos tópicos siempre curan el felón en 24 horas", False, "Las colecciones cerradas en el pulpejo requieren drenaje quirúrgico."),
                ("Para cortar deliberadamente el tendón flexor profundo", False, "El tendón flexor se inserta proximalmente y debe respetarse."),
                ("Porque la incisión en boca de pez da mejores resultados sensitivos", False, "La incisión en boca de pez produce cicatriz dolorosa e insensibilidad del pulpejo."),
            ]),
            preg(5, "¿Qué infección de la mano puede diseminarse desde el pulgar hasta el meñique formando un absceso en herradura?", [
                ("Tenosinovitis flexora purulenta a través de la comunicación entre la bolsa radial y la bolsa cubital en el espacio de Parona", True, "Es una anatomía clásica que explica el compromiso bilateral de los dedos extremos."),
                ("Paroniquia del dedo medio", False, "Se limita al pliegue ungueal."),
                ("Fractura del quinto metacarpiano", False, "No genera absceso en herradura."),
                ("Esguince del ligamento colateral cubital", False, "Lesión ligamentaria no infecciosa."),
            ]),
            preg(6, "¿Cuál es la característica microbiológica de la fascitis necrotizante tipo II frente al tipo I?", [
                ("Tipo II es monomicrobiana (clásicamente Streptococcus pyogenes o SARM) y puede afectar pacientes jóvenes previamente sanos", True, "El tipo I es polimicrobiano (aerobios + anaerobios) típico de diabéticos o inmunocomprometidos."),
                ("Tipo II es siempre causada por hongos del suelo", False, "Es bacteriana monomicrobiana."),
                ("Tipo II solo ocurre en recién nacidos", False, "Puede ocurrir a cualquier edad."),
                ("Tipo II nunca requiere cirugía", False, "Ambas exigen desbridamiento quirúrgico inmediato."),
            ]),
            preg(7, "Al explorar en quirófano una pierna con sospecha de fascitis necrotizante, encuentras tejido subcutáneo pálido que no sangra, líquido grisáceo en 'agua de lavar platos' y la fascia se despega sin resistencia al pasar el dedo. ¿Cuál es el paso siguiente?", [
                ("Desbridamiento agresivo de todo el tejido necrótico hasta borde sano sangrante, herida abierta y second-look programado a las 24 horas", True, "El desbridamiento completo y la reexploración a 24 horas son los determinantes principales de supervivencia."),
                ("Cerrar primariamente la herida con puntos herméticos para evitar contaminación", False, "Cerrar una fascitis encierra la necrosis y es letal."),
                ("Tomar solo un hisopo superficial y cerrar", False, "Debe resecarse todo el tejido inviable y tomar biopsias/cultivos profundos."),
                ("Inyectar esteroides en la fascia", False, "Contraindicado."),
            ]),
            preg(8, "En un paciente con celulitis no purulenta no complicada sin datos sistémicos ni alarma fascial, ¿cuál es el manejo correcto?", [
                ("Delimitación con marcador, elevación de la extremidad, antibiótico dirigido contra estreptococos y S. aureus y reevaluación estrecha", True, "Permite verificar respuesta clínica rápida y detectar cualquier progresión atípica."),
                ("Fasciotomía de urgencia en todos los casos", False, "Reservada para síndrome compartimental o fascitis necrotizante."),
                ("Incisión y drenaje aunque no exista absceso ni fluctuación", False, "No se incide una celulitis sin colección drenable."),
                ("Alta sin antibióticos ni seguimiento", False, "La celulitis requiere tratamiento antibiótico y vigilancia."),
            ]),
        ],
        "caso": {
            "titulo": "Eritema leve con dolor desproporcionado en paciente diabético",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Atiendes a un hombre diabético de 56 años con herida menor en el tobillo hace 24 horas. La piel muestra eritema discreto de 8 cm, pero grita con dolor 10/10 hasta la rodilla, FC 122/min, PA 94/58 mmHg y temperatura 38.7 °C. ¿Cuál es tu sospecha y acción inmediata?",
                    "opciones": [
                        {"t": "Sospechar fascitis necrotizante; iniciar reanimación, triple terapia IV con clindamicina y activar desbridamiento quirúrgico inmediato", "fb": "El dolor desproporcionado que rebasa el eritema junto con inestabilidad hemodinámica exige cirugía inmediata sin esperar RM.", "ir": "n1", "ok": True},
                        {"t": "Marcar el eritema, dar antibiótico oral y reevaluar en 12 horas tras resonancia", "fb": "Demorar el desbridamiento duplica la mortalidad en fascitis necrotizante.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "En quirófano se confirma exudado en 'agua de lavar platos' y fascia necrótica. Tras el desbridamiento radical hasta borde sano sangrante, ¿qué dejas programado?",
                    "opciones": [
                        {"t": "Herida abierta con curación estéril y reexploración quirúrgica ('second look') obligatoria a las 24 horas", "fb": "La necrosis fascial puede extenderse; el second look a las 24 h garantiza control total del foco.", "ir": "fin", "ok": True},
                        {"t": "Cierre cutáneo primario hermético y alta en 48 horas", "fb": "Nunca se cierra primariamente una fascitis necrotizante aguda.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Reconocer la clínica temprana de fascitis necrotizante y priorizar el quirófano sobre pruebas lentas salva la extremidad y la vida.",
                },
            },
        },
        "guion": {
            "entrada": "Una extremidad roja en urgencias puede ser una celulitis simple, una tenosinovitis que destruye un tendón en cuarenta y ocho horas o una fascitis necrotizante que cuesta la vida en una noche. Hoy vamos a afilar tu criterio clínico para distinguirlas en minutos.",
            "puentes": [
                "Empecemos ordenando las infecciones superficiales y digitales: celulitis, abscesos, paroniquia y panadizo.",
                "Pasemos a la mano profunda para dominar los cuatro signos de Kanavel y el absceso en herradura.",
                "Ahora revisemos la mayor urgencia infecciosa de la traumatología: cómo detectar a tiempo una fascitis necrotizante.",
                "Cerremos en el quirófano: prueba del dedo, desbridamiento radical, second look y el papel vital de la clindamicina.",
            ],
            "cierre": "Grábate dos reflejos: cuatro signos de Kanavel equivalen a lavado urgente de la vaina flexora, y dolor desproporcionado más allá del eritema con toxicidad sistémica equivale a quirófano inmediato sin esperar resonancia.",
        },
    }

    # =========================================================================
    # TEMA 7.3: Procedimientos de consultorio y quirófano del R1
    # =========================================================================
    t3 = {
        "esquema": 1,
        "slug": "procedimientos-consultorio-quirofano-r1",
        "titulo": "Procedimientos de consultorio y quirófano del R1",
        "anio": "R1",
        "bloque": 7,
        "numero": 3,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "AO Surgery Reference — Basic Principles of External Fixation & Safe Zones", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/"},
            {"nombre": "Allgöwer-Donati Modified Vertical Mattress Suture & Skin Perfusion Studies (JBJS/JOT)", "anio": 2005, "url": "https://pubmed.ncbi.nlm.nih.gov/16056080/"},
        ],
        "ilustracion": "El R1 domina cinco técnicas diarias con precisión anatómica: artrocentesis estéril de rodilla, infiltración segura de hombro, sutura respetuosa de la piel (Allgöwer-Donati), lavado quirúrgico y fijador externo simple en zona segura.",
        "preguntaInicial": "Al cerrar una incisión quirúrgica sobre la tibia o el calcáneo donde la piel tiene poca irrigación, ¿por qué el punto modificado de Allgöwer-Donati supera al colchonero vertical tradicional?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Gran parte de tu éxito y seguridad en el primer año de residencia depende de ejecutar con técnica limpia, anatómica y reproducible los procedimientos básicos de urgencias, consultorio y quirófano. Hacer bien una punción, una sutura o un clavo de Schanz evita infecciones, necrosis cutáneas y lesiones neurovasculares evitables.",
            "secciones": [
                {
                    "titulo": "Artrocentesis de rodilla: referencias y antisepsia estricta",
                    "rotulos": ["Acceso superolateral como ruta más segura", "Contraindicación absoluta: celulitis sobre el sitio de punción", "Envío ordenado de las muestras"],
                    "puntos": [
                        "La artrocentesis de rodilla sirve tanto para diagnóstico (descartar artritis séptica o cristales) como para alivio en hemartrosis a tensión. El acceso superolateral es el más seguro y reproducible: con la rodilla extendida y el cuádriceps relajado, identifica el borde superior y lateral de la rótula, entra un centímetro proximal y un centímetro lateral dirigiendo una aguja calibre 18G–20G hacia el espacio retropatelar con ligera inclinación posterior dentro de la bolsa suprapatelar.",
                        "Mantén técnica estéril estricta (clorhexidina al dos por ciento con alcohol al setenta por ciento, guantes estériles y campo estéril). La contraindicación local absoluta es atravesar piel con celulitis activa o placa de psoriasis infectada sobre el trayecto de la aguja, porque introducirías bacterias a una articulación sana; en cambio, la anticoagulación terapéutica con INR en rango rara vez contraindica una punción diagnóstica necesaria si se usa aguja fina y compresión.",
                        "Reparte inmediatamente el líquido aspirado en el orden correcto: tubo con EDTA (tapa morada) para recuento celular y diferencial (evita que el líquido coagule), tubo estéril sin aditivos para tinción de Gram, cultivo y cristales, e inoculación directa en frascos de hemocultivo aerobio y anaerobio cuando sospechas infección para multiplicar el rescate bacteriano.",
                    ],
                    "figura": fig("proc-nb3-artrocentesis-rodilla", "Anatomía de la artrocentesis superolateral de rodilla: entrada un centímetro proximal y lateral al ángulo superolateral de la rótula dirigida hacia el receso suprapatelar."),
                    "ejercicio": {
                        "pregunta": "Tras puncionar una rodilla con sospecha de artritis séptica, ¿en qué tubos colocas el líquido sinovial para que el laboratorio pueda hacer recuento celular y aumentar la sensibilidad del cultivo?",
                        "respuesta": "Tubo con EDTA (tapa morada) para conteo celular y diferencial sin coágulos, tubo estéril para Gram y cristales, e inoculación directa en frascos de hemocultivo para elevar la sensibilidad microbiológica.",
                    },
                },
                {
                    "titulo": "Infiltraciones básicas de hombro y límites de seguridad",
                    "rotulos": ["Acceso posterolateral subacromial", "Por qué evitar inyectar dentro del tendón", "Precauciones con corticoesteroides y artroplastias futuras"],
                    "puntos": [
                        "La infiltración del espacio subacromial es útil en síndrome de pinzamiento y bursitis subacromial refractaria a rehabilitación. El acceso posterolateral es el punto de entrada clásico: palpa la esquina posterolateral del acromion, desciende dos centímetros y desplázate un centímetro hacia medial (el llamado 'punto blando'), dirigiendo la aguja hacia adelante y ligeramente arriba apuntando hacia la apófisis coracoides, lejos del nervio axilar.",
                        "Dos reglas de seguridad evitan complicaciones graves: aspira siempre antes de inyectar para descartar punción vascular, y nunca empujes el émbolo contra alta resistencia, pues la inyección intratendinosa directa con corticoesteroide debilita el colágeno y precipita rotura tendinosa.",
                        "Evita infiltraciones repetidas frecuentes (limita a un máximo de dos a tres por año en la misma articulación), advierte al paciente diabético sobre elevación transitoria de glucemia por cuarenta y ocho a setenta y dos horas y recuerda la regla quirúrgica moderna: no realices infiltraciones intraarticulares con esteroides en los tres meses previos a una artroplastia electiva porque elevan el riesgo de infección periprotésica.",
                    ],
                    "figura": fig("proc-nb3-infiltracion-hombro", "Referencias anatómicas del abordaje posterolateral subacromial del hombro entrando debajo de la esquina posterolateral del acromion con dirección hacia la coracoides."),
                },
                {
                    "titulo": "Suturas en trauma ortopédico y técnica de Allgöwer-Donati",
                    "rotulos": ["Respeto por los bordes cutáneos y tensión cero", "Punto simple frente a Allgöwer-Donati", "Tiempos de retiro y cierre por planos"],
                    "puntos": [
                        "En cirugía de trauma (pilón tibial, calcáneo, meseta tibial, tobillo) la necrosis de bordes cutáneos es la antesala de una infección catastrófica del implante. Maneja siempre los bordes dérmicos con ganchos finos o pinzas atraumáticas sin aplastarlos, aproxima la fascia y el plano subcutáneo profundo para absorber la tensión y jamás cierres piel blanqueada a tensión excesiva.",
                        "El punto colchonero vertical modificado de Allgöwer-Donati es el estándar de oro en piel delicada de trauma ortopédico: entra y sale percutáneamente en un lado de la herida (lejos-cerca), pero en el borde contralateral viaja únicamente por la dermis profunda sin atravesar la epidermis. Estudios de perfusión cutánea demuestran que logra excelente eversión de bordes preservando significativamente mejor la microcirculación del colgajo que el colchonero vertical clásico.",
                        "Retira los puntos no absorbibles según la vascularización y tensión regional: cinco a siete días en cara, diez a catorce días en extremidad superior y tronco, y catorce a veintiún días en extremidad inferior, tobillo o zonas sobre articulaciones de carga.",
                    ],
                    "figura": fig("proc-nb3-suturas-donati", "Comparación en corte transversal entre sutura simple interrumpida y técnica modificada de Allgöwer-Donati que respeta la vascularización epidérmica del borde contralateral."),
                },
                {
                    "titulo": "Lavado quirúrgico y colocación segura de fijador externo tibial",
                    "rotulos": ["Principios de desbridamiento e irrigación (ensayo FLOW)", "Corredor seguro anteromedial en tibia", "Geometría de un marco estable"],
                    "puntos": [
                        "En heridas contaminadas y fracturas expuestas, el desbridamiento sistemático capa por capa (piel, subcutáneo, fascia, músculo evaluando las cuatro C: color, consistencia, contractilidad y sangrado capilar, y hueso desvitalizado sin inserción blanda) es más decisivo que cualquier antiséptico. El ensayo clínico FLOW demostró que la irrigación con solución salina fisiológica a baja presión tiene menos reoperaciones que la irrigación con jabón y resultados equivalentes a la alta presión, sin empujar bacterias más profundo.",
                        "Para colocar un fijador externo monolateral de control de daños en la tibia, inserta los clavos de Schanz a través de la cara anteromedial subcutánea (corredor seguro libre de grandes vasos y nervios), haciendo incisión cutánea suficiente para evitar tensión dérmica, disección roma hasta el hueso, perforación previa con broca aguda refrigerada para evitar necrosis térmica en anillo y anclaje bicortical preciso sin sobrepasar la cortical posterior.",
                        "Para maximizar la estabilidad del marco con solo cuatro clavos: usa clavos de mayor diámetro (cinco milímetros en tibia/fémur adulto), aplica el principio 'cerca-lejos' (un clavo cerca del foco fuera de la zona de fractura/flictenas y otro lejos en cada fragmento), acerca la barra de carbono lo más posible a la piel sin tocarla (reduciendo el brazo de palanca) y añade una segunda barra paralela o configuración en delta si necesitas rigidez adicional.",
                    ],
                    "figura": fig("proc-nb3-fijador-tibia", "Fijador externo modular unilateral en tibia mostrando la inserción bicortical de clavos de Schanz por el corredor seguro anteromedial conectados mediante barra de carbono cercana al hueso."),
                    "ejercicio": {
                        "pregunta": "¿Qué dos cambios geométricos sencillos aumentan más la rigidez de un fijador externo monolateral sin cambiar el número de clavos?",
                        "respuesta": "Acercar la barra longitudinal al hueso (disminuyendo la distancia hueso-barra) y aumentar el diámetro de los clavos de Schanz (la rigidez crece con la cuarta potencia del radio), además de separar bien los clavos en cada fragmento ('cerca-lejos').",
                    },
                },
            ],
            "perlas": [
                "Artrocentesis de rodilla: acceso superolateral con técnica estéril, nunca a través de celulitis, y siembra en EDTA + tubo estéril + frascos de hemocultivo.",
                "Nunca inyectes esteroides contra resistencia (intratendinoso) ni dentro de los 3 meses previos a una artroplastia electiva.",
                "El punto modificado de Allgöwer-Donati protege la perfusión del borde cutáneo en trauma de tobillo, pilón y calcáneo.",
                "Según el ensayo FLOW, irriga con solución salina a baja presión tras desbridamiento meticuloso; en fijador externo tibial usa el corredor seguro anteromedial y acerca la barra al hueso.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuál es el sitio de entrada más seguro y reproducible para artrocentesis de rodilla?", "Acceso superolateral: 1 cm proximal y 1 cm lateral al ángulo superolateral de la rótula, entrando al receso suprapatelar."),
            card(2, "¿Cuál es la contraindicación local absoluta para realizar una artrocentesis?", "Celulitis activa o infección cutánea directamente sobre el trayecto de la aguja."),
            card(3, "¿En qué tubo se envía el líquido sinovial para recuento celular y diferencial?", "En tubo con EDTA (tapa morada) para evitar coagulación del espécimen."),
            card(4, "¿Cómo se aumenta la sensibilidad diagnóstica del cultivo de líquido sinovial?", "Inoculando líquido directamente en frascos de hemocultivo aerobio y anaerobio."),
            card(5, "¿Dónde se ubica el punto de entrada posterolateral para infiltración subacromial del hombro?", "2 cm inferior y 1 cm medial a la esquina posterolateral del acromion, apuntando hacia la coracoides."),
            card(6, "¿Cuánto tiempo mínimo conviene esperar entre una infiltración intraarticular con corticoesteroide y una artroplastia electiva?", "Al menos 3 meses para evitar elevar el riesgo de infección periprotésica."),
            card(7, "¿Qué ventaja ofrece la sutura de Allgöwer-Donati frente al colchonero vertical clásico en piel de trauma?", "Recorre únicamente la dermis en el borde contralateral sin perforar su epidermis, preservando mejor la perfusión cutánea."),
            card(8, "¿Cuáles son las '4 C' para juzgar la viabilidad del músculo durante un desbridamiento quirúrgico?", "Color, Consistencia, Contractilidad (al pellizco/cauterio) y Capacidad de sangrado capilar."),
            card(9, "¿Qué demostró el ensayo clínico FLOW sobre la irrigación en fracturas expuestas?", "La solución salina fisiológica a baja presión ofrece igual o mejor perfil que alta presión y menores reoperaciones que la irrigación con jabón."),
            card(10, "¿Cuál es el corredor seguro para insertar clavos de Schanz en la diáfisis tibial?", "La cara anteromedial subcutánea de la tibia."),
            card(11, "¿Por qué se perfora previamente con broca refrigerada antes de insertar un clavo de Schanz en cortical diafisaria?", "Para prevenir necrosis térmica ósea ('secuestro en anillo') y aflojamiento precoz del clavo."),
            card(12, "¿Qué tres factores aumentan más la rigidez de un fijador externo?", "Mayor diámetro del clavo (r⁴), menor distancia entre el hueso y la barra, y separación 'cerca-lejos' de los clavos más doble barra."),
        ],
        "preguntas": [
            preg(1, "Al preparar una artrocentesis diagnóstica de rodilla en urgencias, notas una placa extensa de celulitis purulenta justo sobre el cuadrante superolateral. ¿Qué haces?", [
                ("No puncionar a través de la piel infectada; buscar una ventana de piel completamente sana (p. ej. acceso medial limpio) o valorar abordaje guiado seguro", True, "Atravesar celulitis activa inocula bacterias dentro de la articulación."),
                ("Puncionar directamente sobre la celulitis tras pasar alcohol", False, "El alcohol no esteriliza la dermis infectada profunda."),
                ("Administrar esteroides intraarticulares por ese mismo sitio", False, "Absolutamente contraindicado."),
                ("Cancelar el estudio diagnóstico sin alternativas", False, "Si existe sospecha de artritis séptica, se busca un trayecto limpio alternativo."),
            ]),
            preg(2, "Un paciente de 66 años tiene artrosis severa de rodilla y está programado para prótesis total de rodilla en cuatro semanas. Pide una infiltración con corticoesteroide hoy para aguantar el mes. ¿Qué le recomiendas?", [
                ("Evitar la infiltración intraarticular de esteroide porque aplicarla en los 3 meses previos a la prótesis aumenta significativamente el riesgo de infección periprotésica", True, "Múltiples estudios y guías desaconsejan infiltraciones de esteroides dentro de los 3 meses previos a una artroplastia."),
                ("Infiltrar dosis doble hoy sin problema", False, "Eleva el riesgo de una complicación devastadora como la infección protésica."),
                ("Infiltrar dentro del tendón rotuliano", False, "Produce necrosis y rotura tendinosa."),
                ("Cambiar el esteroide por antibiótico intraarticular", False, "No tiene indicación analgésica."),
            ]),
            preg(3, "¿Por qué el punto de Allgöwer-Donati es preferido por cirujanos de trauma para cerrar heridas sobre el calcáneo o el pilón tibial?", [
                ("Logra buena eversión y afrontamiento sin estrangular el plexo subdérmico del borde vulnerable al pasar solo intradérmico en un lado", True, "Estudios de flujo cutáneo demuestran superior perfusión respecto al colchonero vertical tradicional."),
                ("Se absorbe solo en 48 horas", False, "Se realiza habitualmente con nylon monofilamento no absorbible."),
                ("No requiere cerrar el plano fascial profundo", False, "El cierre profundo sin tensión sigue siendo indispensable."),
                ("Permite cerrar piel isquémica bajo tensión extrema sin riesgo", False, "Ninguna sutura tolera tensión excesiva sobre piel comprometida."),
            ]),
            preg(4, "Durante el lavado quirúrgico de una fractura expuesta de tibia, ¿qué combinación de solución y presión respalda el ensayo clínico aleatorizado FLOW?", [
                ("Solución salina fisiológica a baja presión tras un desbridamiento meticuloso de tejido desvitalizado", True, "FLOW demostró superioridad de salina frente a jabón y equivalencia de baja presión sin lesionar tejidos."),
                ("Jabón líquido a muy alta presión pulsátil", False, "Tuvo mayor tasa de reoperaciones en el estudio FLOW."),
                ("Agua oxigenada pura a presión alta", False, "Es citotóxica para osteoblastos y conlleva riesgo de embolia gaseosa."),
                ("Antibiótico tópico puro sin desbridamiento mecánico", False, "El desbridamiento mecánico es irreemplazable."),
            ]),
            preg(5, "Al evaluar el músculo durante el desbridamiento de una fractura expuesta, ¿cuál de las cuatro 'C' se considera el indicador menos confiable por sí solo frente a contractilidad y sangrado?", [
                ("El color superficial aislado (puede oscurecerse por hematoma sin estar necrosado)", True, "La contractilidad al estímulo y el sangrado rojo vivo al corte son más fiables que el color aislado."),
                ("El sangrado capilar vivo al corte", False, "Es un excelente indicador de perfusión activa."),
                ("La contractilidad al pellizco o electrocauterio", False, "Confirma viabilidad neuromuscular."),
                ("La consistencia firme elástica", False, "El músculo necrótico es friable y pastoso."),
            ]),
            preg(6, "¿Por cuál corredor anatómico seguro debes colocar los clavos de Schanz en un fijador externo unilateral de la diáfisis tibial?", [
                ("La cara anteromedial subcutánea de la tibia", True, "Está libre de paquetes neurovasculares mayores y ofrece acceso óseo directo."),
                ("La cara posterior atravesando los gemelos y el paquete tibial posterior", False, "Pone en riesgo directo el paquete neurovascular posterior."),
                ("A través de la cabeza del peroné", False, "Pone en peligro inmediato al nervio peroneo común."),
                ("Atravesando la arteria tibial anterior en el compartimento anterior", False, "Riesgo vascular y muscular innecesario."),
            ]),
            preg(7, "Al armar un fijador externo de control de daños en tibia, colocaste la barra de carbono a 12 cm de la piel porque las abrazaderas quedaron lejos. ¿Cómo afecta esto a la estabilidad y cómo lo corriges?", [
                ("Disminuye drásticamente la rigidez al aumentar el brazo de palanca; acerca la barra a 2–3 cm de la piel (dejando espacio para edema y limpieza)", True, "La distancia hueso-barra es uno de los factores más sensibles de estabilidad del marco."),
                ("Aumenta la estabilidad por efecto péndulo", False, "Falso; mayor brazo de palanca genera mayor flexión y pérdida de reducción."),
                ("No tiene ningún efecto biomecánico", False, "Afecta fuertemente la rigidez axial y angular."),
                ("Se corrige usando clavos más delgados de 2 mm", False, "Clavos más delgados desploman la rigidez a la cuarta potencia."),
            ]),
            preg(8, "Durante una infiltración subacromial posterolateral del hombro, al presionar el émbolo notas resistencia dura e inmediata. ¿Qué debes hacer?", [
                ("Detener la inyección y reposicionar suavemente la aguja hasta sentir paso libre al espacio subacromial, nunca inyectar contra resistencia", True, "La alta resistencia indica punta dentro del tendón del manguito rotador o hueso; inyectar corticoide intratendinoso causa necrosis y rotura."),
                ("Empujar con ambas manos hasta vencer la resistencia", False, "Provoca rotura tendinosa iatrogénica."),
                ("Cambiar a una jeringa más grande para generar más presión", False, "Agrava el daño tisular."),
                ("Retirar la aguja y dar antibiótico IV de urgencia", False, "Basta con reposicionar antes de inyectar."),
            ]),
        ],
        "caso": {
            "titulo": "Montaje de fijador externo en guardia nocturna",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "A las dos de la mañana recibes a un motociclista con fractura expuesta Gustilo IIIA de tibia distal con edema severo. Tras el lavado y desbridamiento con salina a baja presión, vas a colocar un fijador externo temporal. ¿Por qué plano entras con los clavos de Schanz en la diáfisis tibial?",
                    "opciones": [
                        {"t": "Por la cara anteromedial subcutánea tras incisión cutánea libre de tensión y perforación previa con broca aguda", "fb": "Respeta el corredor seguro neurovascular, evita necrosis cutánea por presión y previene necrosis térmica ósea.", "ir": "n1", "ok": True},
                        {"t": "Desde lateral a través del compartimento anterior sin perforar previamente", "fb": "Arriesga vasos tibiales anteriores, atrapa tendones y genera calor excesivo en cortical gruesa.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "Los cuatro clavos están firmes y bicorticales. ¿Cómo optimizas la rigidez del marco antes de bloquear las rótulas?",
                    "opciones": [
                        {"t": "Acercar la barra de carbono a 2–3 cm de la piel con disposición cerca-lejos y añadir una segunda barra si persiste movilidad", "fb": "Minimiza el brazo de palanca y maximiza la estabilidad para proteger las partes blandas.", "ir": "fin", "ok": True},
                        {"t": "Dejar la barra a 15 cm de la piel para que no estorbe las vendas", "fb": "Un brazo de palanca largo vuelve inestable el montaje.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Desbridamiento meticuloso, irrigación salina a baja presión, corredor seguro anteromedial y geometría estable resumen la técnica segura del R1.",
                },
            },
        },
        "guion": {
            "entrada": "Saber teoría sin técnica limpia en las manos te deja a medias en la guardia. Hoy vamos a recorrer cinco procedimientos esenciales que harás desde tu primer mes como R1: artrocentesis de rodilla, infiltración de hombro, suturas que respetan la piel, lavado quirúrgico y fijación externa básica.",
            "puentes": [
                "Empecemos con la artrocentesis de rodilla: cómo entrar sin fallar, cuándo detenerte y cómo repartir los tubos.",
                "Pasemos a las infiltraciones de hombro y las reglas que protegen el tendón y una futura prótesis.",
                "Revisemos ahora por qué el punto de Allgöwer-Donati salva piel en fracturas de tobillo y calcáneo.",
                "Cerremos en quirófano con el lavado basado en el ensayo FLOW y la geometría exacta de un fijador externo tibial seguro.",
            ],
            "cierre": "Llévate cuatro hábitos técnicos desde el día uno: punción superolateral estéril lejos de celulitis, nunca inyectes contra resistencia, cierra piel frágil con Allgöwer-Donati y monta tu fijador externo por la cara anteromedial con barra cercana al hueso.",
        },
    }

    # =========================================================================
    # TEMA 7.4: Asepsia, torniquete neumático y cirugía segura
    # =========================================================================
    t4 = {
        "esquema": 1,
        "slug": "asepsia-torniquete-cirugia-segura",
        "titulo": "Asepsia, torniquete neumático y cirugía segura",
        "anio": "R1",
        "bloque": 7,
        "numero": 4,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "WHO Surgical Safety Checklist & Global Guidelines for Prevention of Surgical Site Infection", "anio": 2018, "url": "https://www.who.int/teams/integrated-health-services/patient-safety/research/safe-surgery"},
            {"nombre": "CDC Guideline for the Prevention of Surgical Site Infection (JAMA Surgery)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28467526/"},
        ],
        "ilustracion": "La infección de sitio quirúrgico es la complicación más temida de la ortopedia: combina profilaxis antibiótica en ventana exacta, antisepsia con clorhexidina-alcohol, tiempos y presiones seguras del torniquete y la lista OMS con marcaje de sitio quirúrgico.",
        "preguntaInicial": "Un paciente entra a cirugía de tobillo con torniquete en el muslo: ¿a qué presión máxima lo inflas, cuál es el límite seguro de tiempo de isquemia y qué haces exactamente antes de la incisión?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "En cirugía ortopédica colocamos metal y polietileno permanentes dentro del hueso: una sola bacteria en un implante forma biopelícula (biofilm) en horas y convierte una cirugía rutinaria en múltiples lavados y discapacidad. Dominar la prevención de infección de sitio quirúrgico, el uso fisiológico del torniquete neumático y la cultura de cirugía segura OMS te convierte en un residente confiable en cualquier quirófano.",
            "secciones": [
                {
                    "titulo": "Torniquete neumático: presiones, tiempos seguros y complicaciones",
                    "rotulos": ["Presión basada en presión de oclusión de la extremidad (LOP)", "Límite seguro de dos horas y reperfusión", "Prevención de quemaduras químicas y neuropraxia"],
                    "puntos": [
                        "El torniquete neumático proporciona un campo exangüe que mejora la visualización anatómica, pero mal utilizado provoca parálisis nerviosa (más frecuente en nervio radial en brazo y peroneo común en pierna), necrosis muscular, quemaduras químicas y trombosis. Usa siempre el manguito ancho y contorneado más adecuado al perímetro del miembro (un manguito ancho ocluye el flujo a menor presión que uno estrecho) sobre dos vueltas lisas sin arrugas de guata suave.",
                        "Las presiones modernas evitan los valores fijos excesivos del pasado: idealmente se ajusta según la presión de oclusión de la extremidad (LOP) más un margen de seguridad de cuarenta a ochenta milímetros de mercurio; cuando no se mide LOP, las guías prácticas usan presión arterial sistólica más cincuenta a setenta y cinco milímetros de mercurio en miembro superior (máximo habitual doscientos cincuenta mmHg) y sistólica más cien a ciento cincuenta en miembro inferior (máximo habitual trescientos a trescientos cincuenta mmHg).",
                        "El límite seguro estándar de isquemia continua es de noventa a ciento veinte minutos. Si la cirugía requiere más tiempo, se desinfla el torniquete durante quince a veinte minutos para permitir reperfusión y lavado de metabolitos ácidos (avisando a anestesia por la hipotensión transitoria y aumento de CO₂ espirado) antes de reinflar por un segundo periodo breve. Sella siempre el borde distal del manguito con barrera impermeable antes de la antisepsia para impedir que la solución alcohólica se acumule debajo del manguito y cause quemaduras químicas graves.",
                    ],
                    "figura": fig("asepsia-nb3-torniquete", "Colocación correcta de manguito neumático ancho y contorneado sobre protección suave en el muslo proximal, distribuyendo uniformemente la presión por encima del paquete neurovascular."),
                    "ejercicio": {
                        "pregunta": "Durante una cirugía compleja de meseta tibial, el circulante avisa que el torniquete lleva 118 minutos inflado y faltan todavía 40 minutos de procedimiento. ¿Qué debes hacer?",
                        "respuesta": "Avisar a anestesia, desinflar el torniquete al cumplir las dos horas, realizar hemostasia y permitir 15–20 minutos de reperfusión antes de valorar si realmente necesitas reinflarlo.",
                    },
                },
                {
                    "titulo": "Prevención basada en evidencia de infección de sitio quirúrgico (ISQ)",
                    "rotulos": ["Profilaxis antibiótica en ventana exacta", "Clorhexidina alcohólica y secado completo", "Normotermia, control glucémico y tráfico en quirófano"],
                    "puntos": [
                        "Las guías CDC y OMS identifican cinco medidas con impacto comprobado contra la ISQ en ortopedia. Primera: profilaxis antibiótica intravenosa (cefazolina dos gramos —o tres gramos si pesa ≥120 kg— administrada dentro de los sesenta minutos previos a la incisión y ANTES de inflar el torniquete; vancomicina o clindamicina iniciada sesenta a ciento veinte minutos antes si hay alergia severa a betalactámicos o colonización por SARM), con redosificación intraoperatoria si la cirugía supera cuatro horas (dos vidas medias de cefazolina) o el sangrado excede mil quinientos mililitros.",
                        "Segunda: preparación cutánea con solución basada en alcohol (preferentemente clorhexidina al dos por ciento en alcohol isopropílico al setenta por ciento), respetando el tiempo completo de secado al aire (al menos tres minutos) tanto para su eficacia bactericida como para evitar incendios quirúrgicos al activar el electrocauterio. No rasures con navaja: si el vello estorba, recórtalo con rasuradora eléctrica (clipper) justo antes de operar.",
                        "Tercera: mantener normotermia intraoperatoria (>36 °C), control glucémico perioperatorio (<200 mg/dL incluso en no diabéticos), doble enguantado quirúrgico (cambiando los guantes externos cada noventa minutos o tras manipular cemento/hueso afilado) y minimizar la apertura de puertas y el número de personas dentro de la sala para preservar la presión positiva y el flujo laminar.",
                    ],
                    "figura": fig("asepsia-nb3-campo-esteril", "Distribución del campo quirúrgico estéril bajo flujo de aire limpio separando claramente la zona estéril central de la periferia circulante."),
                },
                {
                    "titulo": "Vestido quirúrgico, disciplina estéril y manejo del campo",
                    "rotulos": ["Principios de asepsia al vestir la extremidad", "Zonas estériles reales de la bata quirúrgica", "Qué hacer si se rompe la esterilidad"],
                    "puntos": [
                        "Al preparar y vestir una extremidad inferior o superior, un ayudante sostiene el miembro de forma segura mientras se aplica la antisepsia de lo más limpio hacia la periferia sin volver sobre zonas ya pintadas. Luego se envuelve el pie o mano distal con media impermeable estéril, se coloca la sábana hendida y una barrera adhesiva transparente (yodada si no hay alergia) que sella la piel alrededor de la incisión.",
                        "Recuerda las fronteras reales de esterilidad en quirófano: en tu bata, únicamente la parte anterior desde el pecho hasta el nivel de la mesa quirúrgica y las mangas desde cinco centímetros arriba del codo hasta el puño son estériles; la espalda, el cuello, las axilas y cualquier superficie por debajo del nivel de la mesa se consideran NO estériles. Cruza siempre frente a frente o espalda con espalda al moverte entre compañeros vestidos.",
                        "Una regla ética inquebrantable de quirófano es la honestidad estéril: si rozas una lámpara sin mango estéril, perforas un guante o contaminas un instrumento, dilo en voz alta inmediatamente y cámbialo sin dudar. Ocultar una contaminación por pena pone en riesgo directo la pierna y la vida del paciente.",
                    ],
                    "figura": fig("asepsia-nb3-vestido-quirurgico", "Capas de preparación antiséptica y vestido estéril de una extremidad inferior con barrera impermeable y ventana quirúrgica delimitada."),
                },
                {
                    "titulo": "Lista de verificación OMS y prevención de cirugía en sitio equivocado",
                    "rotulos": ["Las tres pausas de la lista OMS", "Marcaje del sitio quirúrgico despierto y antes de sedar", "Contraindicaciones del torniquete"],
                    "puntos": [
                        "La lista de verificación de seguridad quirúrgica de la OMS redujo significativamente la mortalidad y las complicaciones mayores mediante tres pausas obligatorias: Entrada (antes de inducir anestesia: identidad, sitio marcado, consentimiento, alergias, vía aérea y riesgo de sangrado), Pausa quirúrgica o Time-Out (antes de incidir la piel: todo el equipo se presenta, confirma paciente, procedimiento, lateralidad exacta, antibiótico administrado, implantes disponibles y estudios de imagen visibles) y Salida (antes de salir de sala: conteo completo de gasas, compresas, agujas e instrumentos, etiquetado de muestras y plan postoperatorio).",
                        "Ortopedia es la especialidad con mayor riesgo histórico de cirugía en lado equivocado ('wrong-site surgery'). La barrera definitiva es el marcaje del sitio con marcador indeleble con las iniciales del cirujano sobre la extremidad correcta ANTES de administrar sedación, con participación activa del paciente despierto y verificación cruzada contra expediente y radiografías.",
                        "Por último, recuerda cuándo NO usar torniquete neumático: enfermedad arterial periférica severa o injerto vascular en la extremidad, infección activa grave con riesgo de diseminación por exanguinación (en infecciones se eleva la extremidad sin exanguinar con venda de Esmarch), trombosis venosa profunda aguda en el miembro y precaución extrema en anemia de células falciformes.",
                    ],
                },
            ],
            "perlas": [
                "Cefazolina IV (2 g; 3 g si ≥120 kg) dentro de los 60 min previos a la incisión y ANTES de inflar el torniquete; redosifica a las 4 h o si sangrado >1.5 L.",
                "Torniquete: límite seguro 90–120 minutos, sella el borde distal contra quemadura química por alcohol y evita venda de Esmarch en infecciones o tumores.",
                "Deja secar completamente la clorhexidina alcohólica (~3 min) antes de usar electrocauterio para evitar incendios quirúrgicos.",
                "Marcaje del sitio quirúrgico con paciente despierto + Time-Out OMS real previenen la cirugía en lado equivocado.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuál es la ventana temporal correcta para administrar cefazolina profiláctica antes de la incisión?", "Dentro de los 60 minutos previos a la incisión quirúrgica y siempre ANTES de inflar el torniquete."),
            card(2, "¿Cuándo debe redosificarse la cefazolina durante una cirugía ortopédica prolongada?", "Cada 4 horas intraoperatorias (2 vidas medias) o si la pérdida sanguínea supera 1,500 mL."),
            card(3, "¿Qué dosis de cefazolina profiláctica corresponde a un paciente que pesa 125 kg?", "3 gramos IV (frente a 2 g en pacientes <120 kg)."),
            card(4, "¿Cuál es el límite de tiempo seguro continuo de un torniquete neumático?", "90 a 120 minutos; si se necesita más tiempo, desinflar 15–20 minutos para reperfusión."),
            card(5, "¿Qué nervios se lesionan con mayor frecuencia por presión excesiva o tiempo prolongado de torniquete?", "El nervio radial en el brazo y el nervio peroneo común (o ciático) en el muslo."),
            card(6, "¿Por qué se sella el borde distal del torniquete con barrera impermeable antes de la antisepsia?", "Para evitar que la solución alcohólica escurra debajo del manguito y provoque quemaduras químicas graves."),
            card(7, "¿Por qué debe evitarse la venda de Esmarch para exanguinar una extremidad con infección o tumor óseo?", "Porque la compresión mecánica puede diseminar bacterias o células tumorales por vía venosa; basta elevar la extremidad 2–3 minutos."),
            card(8, "¿Cómo debe manejarse el vello en el sitio quirúrgico según CDC/OMS?", "No rasurar con navaja; si interfiere, recortar con rasuradora eléctrica (clipper) justo antes de la cirugía."),
            card(9, "¿Por qué es obligatorio respetar el tiempo de secado de la clorhexidina alcohólica (~3 minutos)?", "Garantiza máxima acción bactericida y elimina vapores inflamables que pueden causar incendio con el electrocauterio."),
            card(10, "¿Cuáles son las tres pausas de la Lista de Verificación de Seguridad Quirúrgica de la OMS?", "Entrada (antes de anestesia), Pausa quirúrgica / Time-Out (antes de incidir piel) y Salida (antes de abandonar la sala)."),
            card(11, "¿Cuándo y cómo debe marcarse el sitio quirúrgico para prevenir error de lateralidad?", "Antes de sedar al paciente, con el paciente despierto participando, con marcador indeleble en el sitio exacto verificado contra expediente e imagen."),
            card(12, "¿Qué zonas de una bata quirúrgica estéril se consideran realmente estériles?", "Solo el frente desde el pecho hasta el nivel de la mesa quirúrgica y las mangas desde 5 cm arriba del codo hasta los puños."),
        ],
        "preguntas": [
            preg(1, "Un paciente de 130 kg entra a reemplazo total de rodilla sin alergias medicamentosas. ¿Qué esquema de profilaxis antibiótica cumple las guías actuales?", [
                ("Cefazolina 3 g IV administrada dentro de los 60 minutos previos a la incisión y antes de inflar el torniquete", True, "En pacientes ≥120 kg la dosis de cefazolina se ajusta a 3 g y debe perfundir el tejido antes de inflar el torniquete."),
                ("Cefazolina 1 g IV después de cerrar la piel", False, "Dosis insuficiente y momento ineficaz."),
                ("Cefazolina 2 g IV justo después de inflar el torniquete", False, "Si el torniquete ya está inflado, el antibiótico no llega al tejido de la pierna."),
                ("Amoxicilina oral una noche antes", False, "No es un régimen profiláctico quirúrgico estándar."),
            ]),
            preg(2, "Un paciente entra a drenaje quirúrgico de una osteomielitis aguda tibial con torniquete colocado en el muslo. ¿Cómo debes vaciar la sangre de la pierna antes de inflar el manguito?", [
                ("Elevando la extremidad durante 2 a 3 minutos sin usar venda elástica compresiva de Esmarch", True, "La venda de Esmarch está contraindicada en infecciones activas y tumores malignos por riesgo de diseminación hematógena."),
                ("Exanguinando con doble venda de Esmarch muy apretada", False, "Contraindicado en infección activa."),
                ("Inflando el torniquete a 500 mmHg sin elevar", False, "Presión excesiva con altísimo riesgo de parálisis nerviosa."),
                ("Puncionando la vena safena", False, "Improcedente."),
            ]),
            preg(3, "Al preparar la pierna con clorhexidina al 2 % en alcohol al 70 %, notas que quedó un charco de solución bajo el borde del torniquete y la piel aún brilla húmeda. ¿Qué dos peligros corres si empiezas de inmediato?", [
                ("Quemadura química grave bajo el torniquete e incendio quirúrgico al activar el electrocauterio", True, "El alcohol atrapado quema químicamente la piel comprimida y sus vapores se encienden con el cauterio."),
                ("Ninguno, el alcohol húmedo protege contra quemaduras", False, "Justo lo contrario."),
                ("Únicamente enfriamiento leve del paciente", False, "Ignora dos riesgos mayores de seguridad del paciente."),
                ("Desinflado automático del torniquete", False, "No desinfla el manguito."),
            ]),
            preg(4, "¿Cuál es la medida de preparación del vello respaldada por las guías CDC y OMS para disminuir la infección de sitio quirúrgico?", [
                ("No eliminar el vello salvo que interfiera con la cirugía y, si es necesario, usar recortadora eléctrica (clipper) inmediatamente antes de operar", True, "El rasurado con navaja produce microabrasiones que colonizan bacterias y aumentan las ISQ."),
                ("Rasurar con navaja la noche anterior en el domicilio", False, "Eleva significativamente la tasa de infección de sitio quirúrgico."),
                ("Aplicar crema depilatoria sobre heridas abiertas", False, "Irrita y daña gravemente la piel."),
                ("Arrancar el vello con cinta adhesiva", False, "Provoca foliculitis y microlesiones."),
            ]),
            preg(5, "Durante una fijación compleja de pelvis sin torniquete, la cirugía alcanza las 4 horas y 10 minutos con sangrado de 1,200 mL. El paciente recibió cefazolina 2 g antes de la incisión. ¿Qué acción antibiótica corresponde?", [
                ("Administrar una dosis de refuerzo intraoperatoria de cefazolina 2 g IV", True, "La cefazolina se redosifica cada 4 horas (2 vidas medias) o ante sangrado >1,500 mL para mantener niveles tisulares bactericidas."),
                ("No dar más antibiótico hasta el día siguiente", False, "Los niveles tisulares caen por debajo de la concentración mínima inhibitoria tras 4 horas."),
                ("Cambiar a antifúngico IV", False, "Sin indicación."),
                ("Lavar la herida con alcohol puro", False, "Citotóxico e inflamable."),
            ]),
            preg(6, "¿Cuál es la barrera de seguridad más eficaz para prevenir una cirugía ortopédica en la extremidad equivocada?", [
                ("Marcar el sitio con tinta indeleble con participación del paciente despierto antes de la sedación y confirmar todo en el Time-Out OMS antes de incidir", True, "Combina verificación activa del paciente, señal física visible en el campo y pausa del equipo."),
                ("Confiar únicamente en la memoria del cirujano", False, "Fuente principal de eventos centinela evitables."),
                ("Marcar la extremidad después de intubar al paciente", False, "El paciente ya no puede confirmar su lateralidad."),
                ("Marcar la pierna sana con una X", False, "Nunca se marca el sitio NO operatorio porque genera confusión catastrófica."),
            ]),
            preg(7, "Mientras ayudas a sostener una pierna en quirófano, tu guante externo roza accidentalmente el borde inferior de la mesa metálica por debajo del campo estéril. ¿Qué haces?", [
                ("Lo comunicas de inmediato en voz alta y cambias ambos guantes (o el externo si el interno quedó íntegro y lejos del contacto) antes de volver al campo", True, "Todo lo que está por debajo del nivel de la mesa quirúrgica se considera no estéril; la disciplina estéril exige corrección inmediata."),
                ("Sigues operando porque nadie te vio", False, "Falta ética grave que pone en riesgo de infección profunda al paciente."),
                ("Limpias el guante con una gasa seca", False, "Una gasa seca no reesteriliza un guante contaminado."),
                ("Esperas a que termine la cirugía para avisar", False, "Ya habrías contaminado el implante."),
            ]),
            preg(8, "¿En cuál de las siguientes situaciones está contraindicado el uso de torniquete neumático en miembro inferior?", [
                ("Paciente con enfermedad arterial periférica severa e injerto femoropoplíteo en esa extremidad", True, "La compresión puede trombosar el injerto y precipitar isquemia crítica irreversible."),
                ("Artroscopia electiva de rodilla en joven de 24 años sano", False, "Puede usarse con presiones y tiempos seguros."),
                ("Osteosíntesis de tobillo en adulto de 35 años sin comorbilidades", False, "Uso habitual respetando <120 min."),
                ("Liberación de túnel del carpo en mano", False, "No afecta el miembro inferior y suele tolerarse bien."),
            ]),
        ],
        "caso": {
            "titulo": "Pausa quirúrgica antes de osteosíntesis de tobillo",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Vas a iniciar una fijación interna de tobillo derecho en un paciente de 90 kg. El residente circulante está a punto de inflar el torniquete a 300 mmHg, pero anestesia comenta que todavía no ha pasado la cefazolina. ¿Qué indicas?",
                    "opciones": [
                        {"t": "Detener el inflado del torniquete, administrar cefazolina 2 g IV y esperar unos minutos para que perfunda la pierna antes de inflar", "fb": "Inflar el torniquete antes de pasar el antibiótico deja la extremidad operada sin protección antimicrobiana.", "ir": "n1", "ok": True},
                        {"t": "Inflar el torniquete ya y pasar la cefazolina después de la incisión", "fb": "El antibiótico no cruzará el torniquete inflado hacia el tobillo.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "Ya pasó la cefazolina, se pintó con clorhexidina alcohólica y el equipo hace el Time-Out OMS antes de incidir. ¿Qué comprobación final evita un error grave de seguridad?",
                    "opciones": [
                        {"t": "Confirmar identidad, marca visible en tobillo derecho, secado completo del alcohol y disponibilidad de placas y tornillos", "fb": "El Time-Out completo previene cirugía en sitio equivocado, incendios quirúrgicos y retrasos evitables.", "ir": "fin", "ok": True},
                        {"t": "Saltar el Time-Out porque ya todos conocen al paciente", "fb": "Saltar la lista OMS es la vía directa a eventos centinela evitables.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "La disciplina en profilaxis antibiótica, torniquete, secado de antisépticos y lista OMS protege al paciente en cada cirugía.",
                },
            },
        },
        "guion": {
            "entrada": "Una cirugía técnicamente perfecta fracasa si el implante se infecta o si se lesiona un nervio por un torniquete mal vigilado. Hoy vamos a repasar las reglas de oro de la seguridad en quirófano: torniquete neumático, prevención de infección de sitio quirúrgico, disciplina estéril y lista OMS.",
            "puentes": [
                "Empecemos con el torniquete neumático: presiones fisiológicas, el límite de dos horas y cómo evitar quemaduras químicas.",
                "Pasemos a las medidas con evidencia sólida para prevenir infección de sitio quirúrgico desde antes de la incisión.",
                "Revisemos el vestido quirúrgico, las zonas estériles reales de tu bata y la ética inquebrantable de la asepsia.",
                "Cerremos con la lista de verificación OMS y el marcaje del sitio quirúrgico que impide errores de lateralidad.",
            ],
            "cierre": "Antes de pedir el bisturí recuerda cuatro comprobaciones: cefazolina pasada antes del torniquete, alcohol completamente seco, marca visible del sitio correcto y reloj de isquemia controlado bajo ciento veinte minutos.",
        },
    }

    # =========================================================================
    # TEMA 7.5: Bioética, consentimiento informado y medicina basada en evidencia
    # =========================================================================
    t5 = {
        "esquema": 1,
        "slug": "bioetica-consentimiento-mbe",
        "titulo": "Bioética, consentimiento informado y medicina basada en evidencia",
        "anio": "R1",
        "bloque": 7,
        "numero": 5,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "NOM-004-SSA3-2012: Del expediente clínico (Diario Oficial de la Federación, México)", "anio": 2012, "url": "https://dof.gob.mx/nota_detalle_popup.php?codigo=5272787"},
            {"nombre": "Oxford Centre for Evidence-Based Medicine (OCEBM Levels of Evidence)", "anio": 2011, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3124652/"},
        ],
        "ilustracion": "La excelencia ortopédica une rigor clínico con respeto ético, documentación precisa bajo la NOM-004 y lectura crítica de la evidencia científica para decidir siempre en beneficio real del paciente.",
        "preguntaInicial": "Un familiar firma rápidamente una hoja de consentimiento en blanco mientras el paciente está despierto y lúcido: ¿tiene validez ética y legal ese documento bajo la NOM-004?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Ser un gran cirujano ortopedista exige mucho más que operar bien: requiere comunicarse con honestidad, obtener un verdadero consentimiento informado, documentar cada hallazgo conforme a la NOM-004-SSA3-2012 y leer artículos científicos con criterio propio sin dejarse llevar por modas de implantes o estudios sesgados.",
            "secciones": [
                {
                    "titulo": "Cuatro principios de bioética y el verdadero consentimiento informado",
                    "rotulos": ["Autonomía, beneficencia, no maleficencia y justicia", "Consentimiento como proceso, no simple firma", "Requisitos obligatorios bajo la NOM-004-SSA3-2012"],
                    "puntos": [
                        "La bioética clínica de Beauchamp y Childress descansa sobre cuatro pilares: autonomía (respetar la capacidad del paciente informado para decidir sobre su propio cuerpo), beneficencia (actuar activamente en su mejor interés), no maleficencia (primum non nocere, evitar daños desproporcionados) y justicia (distribución equitativa de recursos y trato digno sin discriminación).",
                        "El consentimiento informado NO es un formulario burocrático para proteger al médico: es un proceso de diálogo comprensible en lenguaje claro donde explicas diagnóstico, procedimiento propuesto, beneficios esperados, riesgos frecuentes y graves específicos (p. ej. infección, lesión nerviosa, seudoartrosis, retiro de material), alternativas reales incluida la opción no quirúrgica y consecuencias de no tratarse. Si el paciente adulto está consciente y competente, ÉL es quien debe consentir, no un familiar.",
                        "La NOM-004-SSA3-2012 exige que la carta de consentimiento informado contenga nombre de la institución, título del documento, lugar y fecha, acto autorizado, señalamiento claro de riesgos y beneficios esperados, autorización al personal para atender contingencias y urgencias derivadas del acto, y nombre completo y firma del paciente (o representante legal solo si hay incapacidad o minoría de edad), del médico y de dos testigos. En urgencia vital inmediata donde peligra la vida o un órgano y el paciente no puede decidir ni hay representante, se actúa en beneficencia documentando dos médicos la urgencia en el expediente.",
                    ],
                },
                {
                    "titulo": "Expediente clínico NOM-004: protección clínica y médico-legal",
                    "rotulos": ["Propiedad del expediente y derecho del paciente", "Qué nunca debe faltar en una nota de traumatología", "Correcciones honestas y conservación mínima"],
                    "puntos": [
                        "Conforme a la NOM-004-SSA3-2012, el expediente clínico es propiedad de la institución o del prestador de servicios que lo genera, pero los datos personales y el derecho a recibir un resumen clínico veraz pertenecen al paciente, quien además tiene derecho estricto a la confidencialidad. El expediente debe conservarse por un periodo mínimo de cinco años contados a partir de la fecha del último acto médico.",
                        "En traumatología, las notas bien hechas previenen errores asistenciales y litigios: incluye siempre fecha, hora, signos vitales, mecanismo exacto de lesión, lateralidad escrita sin abreviaturas ambiguas ('derecho' o 'izquierdo', nunca solo 'D' o 'I'), exploración neurovascular distal ANTES y DESPUÉS de toda reducción o férula, interpretación propia de las radiografías, plan claro, signos de alarma explicados al paciente y nombre completo, cédula profesional y firma.",
                        "Nunca alteres retroactivamente una nota, uses corrector líquido ni inventes hallazgos que no exploraste ('neurovascular sin alteraciones' copiado y pegado cuando nunca palpaste pulsos). Si cometiste un error de redacción, traza una línea simple que deje legible el texto original o redacta una nota aclaratoria fechada y firmada con la hora real.",
                    ],
                },
                {
                    "titulo": "Pirámide de evidencia científica y niveles en ortopedia",
                    "rotulos": ["Del nivel cinco al nivel uno", "Ensayo clínico aleatorizado frente a cohorte y casos-controles", "Valor real de las revisiones sistemáticas y metaanálisis"],
                    "puntos": [
                        "La medicina basada en evidencia integra tres elementos inseparables: la mejor evidencia científica disponible, la experiencia clínica del cirujano y los valores y preferencias del paciente. La jerarquía clásica ordena los estudios terapéuticos en cinco niveles (OCEBM / JBJS): nivel cinco corresponde a opinión de expertos y biomecánica de laboratorio; nivel cuatro a series de casos sin grupo control; nivel tres a estudios de casos y controles o cohortes retrospectivas; nivel dos a estudios de cohorte prospectivos o ensayos aleatorizados de menor calidad; y nivel uno a ensayos clínicos aleatorizados (ECA) de alta calidad y revisiones sistemáticas o metaanálisis de ECA homogéneos.",
                        "La aleatorización es poderosa porque distribuye equitativamente tanto los factores de confusión conocidos (edad, tabaquismo, diabetes) como los desconocidos entre el grupo intervenido y el control. Sin embargo, un metaanálisis que agrupa estudios mal diseñados o heterogéneos ('basura entra, basura sale') NO supera automáticamente a un solo ensayo clínico grande y riguroso.",
                        "En ortopedia muchos avances técnicos nacen en series de casos (nivel cuatro), pero antes de adoptar un implante costoso o cambiar una conducta estándar debes preguntar si existe un ensayo aleatorizado con seguimiento suficiente y desenlaces relevantes para el paciente (función, dolor, reoperación) y no solo una radiografía bonita.",
                    ],
                    "figura": fig("bioetica-nb3-piramide-mbe", "Pirámide jerárquica de la medicina basada en evidencia desde la opinión de expertos y series de casos en la base hasta ensayos clínicos aleatorizados y revisiones sistemáticas de alta calidad en la cúspide."),
                    "ejercicio": {
                        "pregunta": "Un representante comercial te muestra un artículo con 25 pacientes operados con una placa nueva sin grupo comparador y con seguimiento de 3 meses concluyendo que es 'superior'. ¿Qué nivel de evidencia tiene y cuál es su limitación principal?",
                        "respuesta": "Es una serie de casos sin grupo control (nivel IV de evidencia). Sin grupo comparador, sin aleatorización y con seguimiento muy corto, no puede demostrar superioridad ni descartar complicaciones tardías.",
                    },
                },
                {
                    "titulo": "Lectura crítica práctica: PICO, sesgos, significancia clínica y NNT",
                    "rotulos": ["Formular preguntas PICO y evaluar validez interna", "Valor p frente a diferencia mínima clínicamente importante (MCID)", "Número necesario a tratar (NNT) y conflictos de interés"],
                    "puntos": [
                        "Para responder dudas reales de guardia formula preguntas estructuradas en formato PICO: Paciente/Población, Intervención, Comparador y Desenlace (Outcome). Al leer un artículo revisa tres preguntas rápidas: ¿los resultados son válidos (aleatorización oculta, seguimiento mayor de ochenta por ciento, análisis por intención de tratar)?, ¿cuál es la magnitud del efecto? y ¿son aplicables a mi paciente real?",
                        "Un error muy común al leer literatura ortopédica es confundir significancia estadística (p < 0.05) con relevancia clínica. Con una muestra muy grande, una diferencia de dos puntos en una escala funcional de cien puede dar p = 0.001 y ser completamente imperceptible para el paciente; compara siempre la diferencia observada con la Diferencia Mínima Clínicamente Importante (MCID) de la escala usada.",
                        "Traduce los riesgos a medidas clínicas intuitivas: el riesgo relativo puede sonar impresionante ('reduce cincuenta por ciento el riesgo'), pero si el riesgo basal baja de dos por ciento a uno por ciento, la reducción absoluta de riesgo es uno por ciento y el Número Necesario a Tratar (NNT = 1 / reducción absoluta de riesgo) es cien pacientes para evitar un solo evento. Revisa siempre al final del artículo los conflictos de interés financieros con fabricantes de implantes.",
                    ],
                    "figura": fig("bioetica-nb3-piramide-mbe", "Lectura crítica estructurada: combinar nivel de evidencia, validez interna, relevancia clínica (MCID) y aplicabilidad al paciente individual."),
                },
            ],
            "perlas": [
                "Bajo la NOM-004, el consentimiento informado es un diálogo con el paciente lúcido (no un trámite con familiares), lleva firmas de paciente, médico y dos testigos, y el expediente se conserva mínimo 5 años.",
                "Escribe siempre la lateralidad completa ('derecho'/'izquierdo') y registra exploración neurovascular ANTES y DESPUÉS de cada reducción o férula.",
                "No confundas p < 0.05 con beneficio real: compara el efecto contra la Diferencia Mínima Clínicamente Importante (MCID) y calcula el NNT.",
                "La mejor evidencia (nivel I) solo cobra sentido cuando se integra con la experiencia clínica y las metas funcionales de tu paciente.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuáles son los cuatro principios clásicos de la bioética clínica?", "Autonomía, beneficencia, no maleficencia y justicia."),
            card(2, "¿Quién debe firmar el consentimiento informado si un paciente adulto está despierto y mentalmente competente?", "El propio paciente (junto con el médico y dos testigos según NOM-004); los familiares no sustituyen su autonomía."),
            card(3, "¿Qué tiempo mínimo debe conservarse el expediente clínico según la NOM-004-SSA3-2012?", "Mínimo 5 años a partir de la fecha del último acto médico."),
            card(4, "¿Cómo se corrige un error en una nota clínica escrita para cumplir con la NOM-004?", "Sin borrar ni usar corrector; tachando con una línea que deje legible el original o haciendo una nota aclaratoria fechada y firmada."),
            card(5, "¿Qué elementos nunca deben faltar en una nota de urgencias de traumatología?", "Lateralidad completa sin abreviar, mecanismo, estado neurovascular pre y post procedimiento, interpretación de imagen, plan y firma con cédula."),
            card(6, "¿Qué es un estudio de nivel I de evidencia terapéutica?", "Ensayo clínico aleatorizado (ECA) de alta calidad o revisión sistemática/metaanálisis de ECA homogéneos."),
            card(7, "¿Qué nivel de evidencia corresponde a una serie de casos sin grupo control?", "Nivel IV."),
            card(8, "¿Qué logra principalmente la aleatorización en un ensayo clínico?", "Equilibra entre ambos grupos tanto los factores de confusión conocidos como los desconocidos."),
            card(9, "¿Qué significa el acrónimo PICO para estructurar preguntas clínicas?", "Paciente/Población, Intervención, Comparador y Desenlace (Outcome)."),
            card(10, "¿Qué es el análisis por intención de tratar (intention-to-treat)?", "Analizar a los pacientes en el grupo al que fueron aleatorizados originalmente, preservando el equilibrio de la aleatorización y evitando sesgos."),
            card(11, "¿Qué diferencia hay entre significancia estadística (p < 0.05) y MCID?", "p < 0.05 solo indica baja probabilidad de azar; MCID es el cambio mínimo que el paciente realmente percibe como beneficio clínico."),
            card(12, "¿Cómo se calcula el Número Necesario a Tratar (NNT)?", "NNT = 1 dividido entre la Reducción Absoluta de Riesgo (RAR)."),
        ],
        "preguntas": [
            preg(1, "Un hombre de 70 años, orientado y completamente lúcido, ingresa para fijación de fractura de tobillo. Su hijo pide que no le digan los riesgos 'para no asustarlo' y ofrece firmar él el consentimiento. ¿Qué es ética y legalmente correcto bajo la NOM-004?", [
                ("Informar con sensibilidad y claridad directamente al paciente y recabar su propia firma, respetando su principio de autonomía", True, "Un paciente adulto competente tiene derecho exclusivo a ser informado y decidir sobre su propio cuerpo."),
                ("Aceptar la firma del hijo para agilizar el ingreso a quirófano", False, "Viola la autonomía del paciente y carece de validez legal estando el paciente competente."),
                ("Operarlo sin consentimiento porque ya está en el hospital", False, "Solo se omite el consentimiento en urgencia vital inmediata sin capacidad ni representante."),
                ("Dar de alta al paciente sin tratamiento", False, "La respuesta correcta es dialogar respetuosamente con el paciente."),
            ]),
            preg(2, "Según la NOM-004-SSA3-2012, ¿cuál es el plazo mínimo obligatorio de conservación del expediente clínico en México?", [
                ("5 años contados a partir de la fecha del último acto médico", True, "Establecido expresamente en el numeral 5.4 de la NOM-004-SSA3-2012."),
                ("6 meses tras el alta hospitalaria", False, "Insuficiente según la norma."),
                ("1 año únicamente en urgencias", False, "El mínimo general es de 5 años."),
                ("30 días tras retirar suturas", False, "Incorrecto."),
            ]),
            preg(3, "Un ensayo clínico aleatorizado compara dos implantes y muestra que el nuevo reduce la tasa de complicación de 4 % a 2 % (reducción relativa de 50 %, p = 0.03). ¿Cuál es la reducción absoluta de riesgo y el NNT?", [
                ("Reducción absoluta de 2 % (0.02) y NNT = 50 pacientes", True, "RAR = 4 % − 2 % = 2 %; NNT = 1 / 0.02 = 50 pacientes tratados para evitar un evento."),
                ("Reducción absoluta de 50 % y NNT = 2 pacientes", False, "Confunde reducción relativa con reducción absoluta."),
                ("Reducción absoluta de 6 % y NNT = 16 pacientes", False, "Error aritmético."),
                ("No puede calcularse con esos datos", False, "Se calcula directamente con la diferencia de tasas."),
            ]),
            preg(4, "Un estudio de 2,000 pacientes encuentra que una cirugía costosa mejora la escala de hombro en 3 puntos sobre 100 respecto a fisioterapia (p = 0.002), pero la Diferencia Mínima Clínicamente Importante (MCID) de esa escala es de 12 puntos. ¿Cómo interpretas el hallazgo?", [
                ("Es estadísticamente significativo por el gran tamaño muestral, pero clínicamente irrelevante para el paciente", True, "Cuando la diferencia real es muy inferior a la MCID, el paciente no percibe mejoría tangible pese a p < 0.05."),
                ("Demuestra un beneficio enorme porque p es muy pequeña", False, "El valor p no mide magnitud ni importancia clínica."),
                ("Obliga a operar a todos los pacientes con dolor de hombro", False, "Al contrario, desaconseja asumir costos y riesgos por un beneficio imperceptible."),
                ("Indica que el estudio es nivel V", False, "No define el nivel de diseño."),
            ]),
            preg(5, "¿Por qué el análisis por intención de tratar (intention-to-treat) es fundamental en los ensayos clínicos aleatorizados?", [
                ("Conserva el equilibrio pronóstico creado por la aleatorización y refleja mejor el efecto real en la práctica clínica", True, "Excluir a quienes cambiaron de grupo o abandonaron introduce sesgo de desgaste y sobreestima el beneficio."),
                ("Permite descartar los resultados negativos del estudio", False, "Al contrario, evita maquillar los resultados."),
                ("Aumenta artificialmente el valor de p", False, "Protege contra sesgos, no manipula p."),
                ("Elimina la necesidad de tener grupo control", False, "Aplica específicamente a ensayos controlados aleatorizados."),
            ]),
            preg(6, "Acabas de redactar una nota de evolución y te das cuenta de que escribiste por error 'rodilla izquierda' en lugar de 'rodilla derecha'. ¿Cómo debes corregirlo para respetar la NOM-004?", [
                ("Dejar trazable la corrección (en papel una línea simple que deje legible el error con fecha y firma, o en expediente electrónico mediante nota aclaratoria fechada y firmada)", True, "La integridad y trazabilidad del expediente prohíben borrar, tachar ilegiblemente o alterar registros previos."),
                ("Arrancar la hoja y reescribir todo sin avisar", False, "Destruir hojas del expediente es una falta grave."),
                ("Cubrir el error con corrector líquido blanco", False, "Prohibido explícitamente por normas de documentación clínica."),
                ("Dejarlo escrito mal porque 'todos saben qué rodilla es'", False, "Es una fuente directa de cirugía en sitio equivocado."),
            ]),
            preg(7, "¿Qué diseño de investigación corresponde a un nivel IV de evidencia terapéutica?", [
                ("Serie de casos retrospectiva sin grupo comparador", True, "Describe la evolución de un grupo tratado sin compararlo contra otra intervención o control."),
                ("Ensayo clínico aleatorizado doble ciego multicéntrico", False, "Corresponde a nivel I."),
                ("Metaanálisis de ensayos clínicos aleatorizados homogéneos", False, "Corresponde a nivel I."),
                ("Estudio de cohorte prospectivo comparativo bien controlado", False, "Corresponde a nivel II."),
            ]),
            preg(8, "Un paciente llega inconsciente tras accidente vehicular con hemorragia arterial activa en una fractura expuesta de fémur y sin acompañantes. ¿Cómo actúas respecto al consentimiento informado?", [
                ("Proceder de inmediato al tratamiento quirúrgico que salva la vida y la extremidad bajo principio de beneficencia, documentando dos médicos la urgencia en el expediente", True, "La NOM-004 contempla expresamente la excepción de urgencia cuando peligra la vida o un órgano y no es posible obtener consentimiento."),
                ("Esperar cuatro horas a que aparezca un familiar para firmar", False, "Retrasar atención vital viola el deber médico y ético."),
                ("Llamar a un juez antes de controlar la hemorragia", False, "Inaceptable ante riesgo vital inminente."),
                ("No documentar nada en el expediente", False, "La justificación médica de la urgencia debe quedar firmada por dos médicos."),
            ]),
        ],
        "caso": {
            "titulo": "Evaluando una placa nueva en sesión académica",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "En la sesión bibliográfica se presenta un artículo patrocinado por un fabricante sobre una placa nueva: 30 pacientes sin grupo control, seguimiento de 4 meses y 93 % de consolidación. Un compañero propone cambiar todas las cirugías del servicio a ese implante. ¿Cuál es tu análisis crítico?",
                    "opciones": [
                        {"t": "Señalar que es nivel IV (serie de casos sin comparador, seguimiento corto y posible conflicto de interés), insuficiente para cambiar el estándar", "fb": "Sin comparador aleatorizado ni seguimiento suficiente no se demuestra superioridad clínica ni costo-efectividad.", "ir": "n1", "ok": True},
                        {"t": "Adoptarla de inmediato porque 93 % suena excelente", "fb": "Un porcentaje aislado sin grupo control puede ser igual o inferior al estándar actual.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "Luego revisan un ensayo aleatorizado (nivel I) que compara ambos implantes: la placa nueva cuesta el triple y mejora 2 puntos en una escala de 100 (p = 0.04; MCID = 10 puntos). ¿Qué concluyes?",
                    "opciones": [
                        {"t": "La diferencia es estadísticamente significativa pero clínicamente irrelevante (menor a la MCID) y no justifica el costo adicional bajo el principio de justicia", "fb": "Integrar nivel de evidencia, MCID y uso responsable de recursos protege al paciente y al sistema de salud.", "ir": "fin", "ok": True},
                        {"t": "Usarla siempre porque p < 0.05 demuestra gran superioridad", "fb": "Confunde significancia estadística con relevancia clínica real.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "La combinación de bioética, documentación impecable bajo NOM-004 y lectura crítica basada en evidencia completa la formación integral del residente de primer año.",
                },
            },
        },
        "guion": {
            "entrada": "Para cerrar el temario completo de R1, hablemos de las herramientas que protegen tanto a tu paciente como a tu criterio profesional: la bioética cotidiana, el consentimiento informado real bajo la NOM-004 y la lectura crítica de artículos ortopédicos.",
            "puentes": [
                "Empecemos por los cuatro principios de bioética y por qué el consentimiento informado es un diálogo, nunca una firma en blanco.",
                "Pasemos a la NOM-004 y los hábitos de documentación clínica que salvan al paciente y respaldan tu trabajo.",
                "Subamos ahora por la pirámide de evidencia científica para ubicar qué valor real tiene cada tipo de estudio en ortopedia.",
                "Cerremos con lectura crítica práctica: PICO, la diferencia entre valor p y relevancia clínica real, y el cálculo rápido del NNT.",
            ],
            "cierre": "Cierra tu primer año con este estándar profesional: dialoga con honestidad con cada paciente, documenta lateralidad y estado neurovascular sin atajos, y evalúa cada estudio por su beneficio clínico real y no solo por un valor p.",
        },
    }

    lessons = [t1, t2, t3, t4, t5]
    for t in lessons:
        write_poster(t["slug"], t["titulo"], t["bloque"], t["numero"], t["ilustracion"])

    dst = GALERIA / "tyo-r1-b7.json"
    dst.write_bytes((json.dumps(lessons, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    tyo_path = GALERIA / "tyo.json"
    tyo = json.loads(tyo_path.read_text(encoding="utf-8"))
    if tyo[6].get("lote") != "tyo-r1-b7":
        tyo[6]["lote"] = "tyo-r1-b7"
        tyo_path.write_bytes((json.dumps(tyo, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    print(f"OK: {dst.name} generado con 5 temas + 5 pósteres SVG y lote registrado en tyo.json.")
    return lessons


if __name__ == "__main__":
    build_b7()
