"""Genera el Bloque 6 completo de TyO R1 (Trauma Básico de Extremidad Inferior):
5 temas amplios (~1,900-2,100 palabras c/u), 12 tarjetas, 8 preguntas, casos clínicos,
12 láminas Nano Banana 3 (PNG), pósteres SVG y guiones didácticos v4.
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


def build_b6() -> list[dict]:
    # =========================================================================
    # TEMA 6.1: Fracturas de cadera en el adulto mayor
    # =========================================================================
    t1 = {
        "esquema": 1,
        "slug": "inferior-cadera-adulto-mayor",
        "titulo": "Fracturas de cadera en el adulto mayor",
        "anio": "R1",
        "bloque": 6,
        "numero": 1,
        "minutos": 22,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "AAOS Clinical Practice Guideline: Management of Hip Fractures in Older Adults", "anio": 2021, "url": "https://www.aaos.org/quality/quality-programs/lower-extremity-programs/hip-fractures-in-the-elderly/"},
            {"nombre": "NICE Clinical Guideline CG124: Hip fracture management", "anio": 2023, "url": "https://www.nice.org.uk/guidance/cg124"},
        ],
        "ilustracion": "La primera decisión en toda fractura de cadera es distinguir intracapsular (cuello femoral, riesgo de necrosis avascular) de extracapsular (intertrocantérica, rica vascularización pero riesgo de colapso), operar dentro de 24 a 48 horas y movilizar con carga temprana.",
        "preguntaInicial": "Dos pacientes de 80 años caen en su domicilio y llegan con la pierna acortada y en rotación externa: ¿por qué a uno le colocamos una prótesis y al otro un clavo cefalomedular?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "La fractura de cadera en el adulto mayor no es solo un problema mecánico del fémur proximal: es un evento sistémico de fragilidad con mortalidad al año cercana a veinte a treinta por ciento si se retrasa la cirugía o la rehabilitación. Tu trabajo desde urgencias consiste en clasificar con exactitud, controlar el dolor sin precipitar delirium, optimizar comorbilidades rápido y elegir el implante que permita caminar al día siguiente.",
            "secciones": [
                {
                    "titulo": "Intracapsular frente a extracapsular: la línea que decide el destino",
                    "rotulos": ["Presentación clínica clásica en urgencias", "Irrigación retinacular en cuello femoral", "Por qué la intertrocantérica consolida casi siempre"],
                    "puntos": [
                        "El cuadro clásico tras caída de propia altura es dolor inguinal o trocantérico, incapacidad para levantar el talón de la camilla y una extremidad acortada y en rotación externa por tracción del psoas ilíaco y los rotadores externos. Ante dolor persistente con radiografía AP y axial aparentemente normales, una fractura oculta exige resonancia magnética precoz (o TC fina si la RM está contraindicada).",
                        "La cápsula articular se inserta por delante en la línea intertrocantérica y por detrás ligeramente proximal a la cresta intertrocantérica. Las fracturas del cuello femoral son intracapsulares: carecen de periostio cambial externo, quedan bañadas por líquido sinovial y desgarran los vasos retinaculares de la arteria circunfleja femoral medial, elevando el riesgo de necrosis avascular y seudoartrosis.",
                        "En contraste, las fracturas intertrocantéricas son extracapsulares y atraviesan hueso esponjoso metafisario abundantemente vascularizado. Su riesgo de necrosis avascular es menor de dos por ciento y casi siempre consolidan; su amenaza real es el colapso en varo, el acortamiento y la pérdida de fijación mecánica (cut-out) si el implante no controla la inestabilidad.",
                    ],
                    "figura": fig("inf-nb3-cadera-fracturas", "Comparación anatómica de fracturas de cadera: fractura intracapsular desplazada del cuello femoral con interrupción de los vasos retinaculares (izquierda) frente a fractura extracapsular intertrocantérica en zona metafisaria vascularizada (derecha)."),
                    "ejercicio": {
                        "pregunta": "Una mujer de 82 años cae en el baño, presenta dolor inguinal intenso y no tolera apoyar, pero la AP de pelvis y lateral de cadera parecen normales. ¿Qué estudio confirma o descarta una fractura oculta?",
                        "respuesta": "Resonancia magnética de cadera dentro de las primeras 24 horas (máxima sensibilidad y especificidad para edema óseo y trazos no desplazados); si está contraindicada, tomografía multicorte.",
                    },
                },
                {
                    "titulo": "Clasificación de Garden y Pauwels en cuello femoral",
                    "rotulos": ["Garden uno y dos: no desplazadas", "Garden tres y cuatro: desplazadas", "Ángulo de Pauwels y fuerzas de cizallamiento"],
                    "puntos": [
                        "En la práctica clínica moderna la clasificación de Garden se agrupa operativamente en dos grandes categorías: fracturas no desplazadas o impactadas en valgo (Garden tipo uno incompleta impactada en valgo y tipo dos completa sin desplazamiento) y fracturas desplazadas (Garden tipo tres desplazamiento parcial en varo y tipo cuatro desplazamiento completo con pérdida total del contacto trabecular).",
                        "En adultos mayores, las fracturas Garden uno y dos suelen tratarse con fijación interna in situ mediante tres tornillos canulados en configuración de triángulo invertido (apoyados en el calcar inferior y cortical posterior) o tornillo deslizante de cadera; sin embargo, ante inclinación posterior marcada mayor de veinte grados en la lateral, el riesgo de falla sube y muchos equipos prefieren artroplastia.",
                        "La clasificación de Pauwels mide la verticalidad del trazo respecto a la horizontal (tipo uno menor de treinta grados, tipo dos treinta a cincuenta y tipo tres mayor de cincuenta grados). Cuanto más vertical es el trazo (Pauwels tres), mayores son las fuerzas de cizallamiento y la probabilidad de falla mecánica si se usan solo tornillos paralelos, especialmente en pacientes jóvenes.",
                    ],
                    "figura": fig("inf-nb3-cadera-fracturas", "Relación entre la localización del trazo cervical, el desplazamiento trabecular y el compromiso vascular en las fracturas intracapsulares."),
                },
                {
                    "titulo": "Elección de implante en cuello femoral: osteosíntesis, hemiartroplastia o ATC",
                    "rotulos": ["Paciente joven menor de sesenta a sesenta y cinco años", "Hemiartroplastia cementada en el adulto mayor frágil", "Artroplastia total de cadera en el mayor activo"],
                    "puntos": [
                        "En pacientes jóvenes menores de sesenta a sesenta y cinco años con fractura desplazada de cuello femoral, la prioridad es preservar la cabeza nativa mediante reducción anatómica urgente y fijación interna estable (tornillos canulados o tornillo-placa con tornillo antirrotatorio), aceptando el seguimiento estrecho por riesgo de necrosis avascular.",
                        "En el adulto mayor desplazado (Garden tres y cuatro), reemplazar la cabeza elimina los riesgos de seudoartrosis, necrosis avascular y reoperación. En pacientes frágiles, con baja demanda comunitaria o deterioro cognitivo, la hemiartroplastia cementada ofrece cirugía más rápida, menor sangrado y menor tasa de luxación que la prótesis total; el cemento reduce significativamente el riesgo de fractura periprotésica frente a vástagos no cementados en hueso osteoporótico.",
                        "En adultos mayores cognitivamente íntegros, deambuladores comunitarios independientes o con artrosis previa de cadera, la artroplastia total de cadera proporciona mejor puntuación funcional y menos dolor inguinal por erosión acetabular a mediano plazo, asumiendo una tasa de luxación ligeramente mayor.",
                    ],
                    "figura": fig("inf-nb3-cadera-implantes", "Comparación de reconstrucción quirúrgica en cadera: hemiartroplastia bipolar para fractura intracapsular desplazada (izquierda) frente a clavo cefalomedular con tornillo cefálico para fractura intertrocantérica (derecha)."),
                },
                {
                    "titulo": "Fracturas intertrocantéricas (AO/OTA 31A y Tronzo) y estabilidad",
                    "rotulos": ["Qué vuelve inestable a una intertrocantérica", "Tornillo deslizante de cadera (DHS) frente a clavo cefalomedular", "Distancia punta-ápice menor de veinticinco milímetros"],
                    "puntos": [
                        "Más importante que memorizar subtipos de Tronzo es reconocer los cuatro marcadores de inestabilidad en una intertrocantérica (AO/OTA 31A2–A3): conminución posteromedial con pérdida del trocánter menor, fractura de la pared lateral del trocánter mayor, extensión subtrocantérica y trazo de oblicuidad inversa (31A3).",
                        "En fracturas estables de dos fragmentos con pared lateral intacta (31A1), tanto el tornillo deslizante con placa (DHS) como el clavo cefalomedular funcionan excelentemente, siendo el DHS más económico. En cambio, ante pared lateral incompetente, conminución posteromedial grave, extensión subtrocantérica u oblicuidad inversa, el clavo cefalomedular es biomecánicamente superior porque tiene menor brazo de palanca y actúa como tope intramedular contra el colapso medial.",
                        "El predictor técnico más potente de éxito en cualquier tornillo cefálico (DHS o clavo) es lograr una reducción sin varo y una distancia punta-ápice (tip-apex distance o TAD, suma de distancias en AP y lateral al vértice cefálico) menor de veinticinco milímetros, con el tornillo centrado o ligeramente inferior en la AP y centrado en la lateral para evitar la migración superior o cut-out.",
                    ],
                    "figura": fig("inf-nb3-cadera-implantes", "Principios de fijación cefalomedular y colocación central del tornillo cefálico para prevenir el colapso en varo y el cut-out."),
                    "ejercicio": {
                        "pregunta": "En una fractura intertrocantérica de oblicuidad inversa (AO 31A3) con rotura de la pared lateral, ¿por qué fracasa un tornillo deslizante con placa (DHS) y qué implante debes elegir?",
                        "respuesta": "Sin pared lateral que frene el deslizamiento, el fragmento distal se medializa y el DHS falla mecánicamente; se debe elegir un clavo cefalomedular.",
                    },
                },
                {
                    "titulo": "Manejo ortogeriátrico temprano: ventana de 24–48 horas y analgesia",
                    "rotulos": ["Operar dentro de 24 a 48 horas reduce mortalidad", "Bloqueo nervioso regional en urgencias", "Prevención de trombosis, delirium y segunda fractura"],
                    "puntos": [
                        "Las guías AAOS y NICE coinciden en que operar la fractura de cadera dentro de las primeras veinticuatro a cuarenta y ocho horas desde el ingreso reduce la mortalidad, las úlceras por presión, la neumonía, el tromboembolismo y la estancia hospitalaria. Solo condiciones agudas corregibles a corto plazo (anemia grave, desequilibrio hidroelectrolítico severo, arritmia inestable, anticoagulación activa que requiera reversión) justifican demorar brevemente el quirófano; estudios extensos no urgentes nunca deben retrasar la cirugía.",
                        "El control multimodal del dolor comienza desde urgencias con paracetamol programado y bloqueo nervioso regional (bloqueo de la fascia ilíaca o del nervio femoral guiado por ultrasonido), reduciendo la necesidad de opioides sistémicos y la incidencia de delirium postoperatorio. Evita la tracción cutánea rutinaria preoperatoria, que no disminuye el dolor y lesiona piel frágil.",
                        "El manejo ortogeriátrico integral incluye ácido tranexámico intraoperatorio para disminuir transfusiones, tromboprofilaxis farmacológica prolongada hasta veintiocho a treinta y cinco días, deambulación con carga completa a tolerancia desde el primer día postoperatorio y evaluación de osteoporosis (calcio, vitamina D y tratamiento antirresortivo) para prevenir la segunda fractura de cadera.",
                    ],
                },
            ],
            "perlas": [
                "Radiografía normal con dolor inguinal e incapacidad de carga tras caída en anciano = RM precoz para descartar fractura oculta de cadera.",
                "Cuello femoral desplazado en adulto mayor = artroplastia (hemiartroplastia cementada en frágil, total en activo independiente).",
                "Intertrocantérica con pared lateral rota u oblicuidad inversa = clavo cefalomedular; mantén siempre TAD <25 mm.",
                "Bloqueo de fascia ilíaca en urgencias, cirugía dentro de 24–48 horas y carga precoz al día siguiente salvan vidas.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuál es la presentación física clásica de una fractura desplazada de cadera?", "Extremidad inferior acortada y en rotación externa con dolor inguinal e incapacidad para elevar el talón."),
            card(2, "¿Cuál es el estudio de elección ante sospecha clínica de fractura de cadera con radiografías iniciales normales?", "Resonancia magnética de cadera en las primeras 24 horas."),
            card(3, "¿Por qué las fracturas desplazadas del cuello femoral tienen alto riesgo de necrosis avascular?", "Son intracapsulares y lesionan los vasos retinaculares ascendentes de la arteria circunfleja femoral medial."),
            card(4, "¿Cómo se agrupan operativamente los cuatro grados de Garden?", "Garden I–II: no desplazadas/impactadas en valgo; Garden III–IV: desplazadas."),
            card(5, "¿Qué tratamiento es estándar en una fractura desplazada de cuello femoral en un adulto mayor frágil?", "Hemiartroplastia cementada (permite carga inmediata y reduce riesgo de fractura periprotésica)."),
            card(6, "¿Cuándo se prefiere artroplastia total de cadera sobre hemiartroplastia en fractura de cuello femoral?", "En adultos mayores activos, independientes en la comunidad, cognitivamente íntegros o con artrosis previa."),
            card(7, "¿Qué características hacen inestable a una fractura intertrocantérica?", "Conminución posteromedial, rotura de la pared lateral, extensión subtrocantérica y trazo de oblicuidad inversa (AO 31A3)."),
            card(8, "¿Qué implante se prefiere en una intertrocantérica de oblicuidad inversa o con pared lateral rota?", "Clavo cefalomedular."),
            card(9, "¿Qué es la distancia punta-ápice (TAD) y cuál es su límite seguro?", "Suma de distancias desde la punta del tornillo cefálico al ápice de la cabeza en AP y lateral; debe ser <25 mm para evitar cut-out."),
            card(10, "¿Cuál es la ventana temporal óptima para operar una fractura de cadera en el adulto mayor?", "Dentro de las primeras 24 a 48 horas desde el ingreso."),
            card(11, "¿Qué medida analgésica temprana en urgencias reduce opioides y delirium en fractura de cadera?", "Bloqueo nervioso regional (fascia ilíaca o nervio femoral) más paracetamol programado."),
            card(12, "¿Cuál es la duración recomendada de tromboprofilaxis tras cirugía de fractura de cadera?", "Prolongada de 28 a 35 días junto con movilización temprana."),
        ],
        "preguntas": [
            preg(1, "Una mujer de 84 años con demencia moderada y marcha limitada dentro de casa sufre fractura de cuello femoral Garden tipo IV. ¿Cuál es el tratamiento quirúrgico de primera elección?", [
                ("Hemiartroplastia cementada de cadera", True, "Elimina riesgo de seudoartrosis y necrosis, permite carga inmediata, tiene menor tasa de luxación que la ATC y el cemento reduce fracturas periprotésicas."),
                ("Tres tornillos canulados percutáneos", False, "En Garden IV del anciano tiene altísima tasa de falla y reoperación."),
                ("Tracción esquelética durante seis semanas", False, "Aumenta drásticamente la mortalidad por postración."),
                ("Clavo cefalomedular largo", False, "No es el implante indicado para cuello femoral desplazado en el anciano."),
            ]),
            preg(2, "Un varón de 79 años presenta fractura intertrocantérica de oblicuidad inversa (AO 31A3) con fractura de la pared lateral. ¿Qué implante ofrece la mayor estabilidad mecánica?", [
                ("Clavo cefalomedular", True, "El clavo actúa como soporte intramedular impidiendo la medialización diafisaria cuando falta la pared lateral."),
                ("Tornillo deslizante de cadera con placa lateral (DHS) sin soporte", False, "Tiene alto índice de colapso medial y falla mecánica en trazos de oblicuidad inversa."),
                ("Tres tornillos canulados paralelos", False, "Insuficientes para fracturas intertrocantéricas inestables."),
                ("Reposo en cama con analgesia", False, "El manejo no quirúrgico solo se reserva para pacientes moribundos."),
            ]),
            preg(3, "En el control fluoroscópico tras fijar una fractura intertrocantérica con clavo cefalomedular, mides una distancia punta-ápice (TAD) de 18 mm con tornillo centro-centro. ¿Qué indica este resultado?", [
                ("Colocación óptima con muy bajo riesgo de migración superior del tornillo (cut-out)", True, "Una TAD menor de 25 mm en posición centro-centro o centro-inferior predice mínima tasa de cut-out."),
                ("Riesgo inminente de perforación acetabular que exige cambiar a prótesis", False, "18 mm es la zona ideal, no perforación."),
                ("Falla técnica porque la TAD debe superar 40 mm", False, "Por encima de 25 mm aumenta exponencialmente el cut-out."),
                ("Contraindicación para apoyar la extremidad", False, "Un montaje estable con TAD <25 mm permite carga precoz."),
            ]),
            preg(4, "Una mujer de 76 años cae en casa; refiere dolor en ingle derecha y no puede caminar, pero las radiografías AP y lateral no muestran fractura. ¿Cuál es la conducta correcta?", [
                ("Solicitar resonancia magnética de cadera sin permitir carga hasta descartar fractura oculta", True, "La RM es el estudio de mayor sensibilidad para fracturas ocultas de cuello femoral."),
                ("Dar de alta con antiinflamatorios y marcha libre", False, "Una fractura oculta no desplazada puede desplazarse completamente en días."),
                ("Realizar gammagrafía en tres semanas", False, "Retrasa peligrosamente el diagnóstico y aumenta morbimortalidad."),
                ("Colocar tracción cutánea de 5 kg durante una semana", False, "La tracción cutánea rutinaria no aporta beneficio y daña la piel."),
            ]),
            preg(5, "¿Qué intervención preoperatoria en urgencias ha demostrado disminuir el dolor, el consumo de opioides y el delirium en adultos mayores con fractura de cadera?", [
                ("Bloqueo regional de la fascia ilíaca o nervio femoral combinado con paracetamol", True, "Respaldado con recomendación fuerte por las guías AAOS y NICE."),
                ("Tracción cutánea rutinaria con pesas", False, "Los ensayos clínicos muestran ausencia de beneficio y mayor riesgo de lesiones cutáneas."),
                ("Dosis altas repetidas de benzodiacepinas", False, "Las benzodiacepinas precipitan delirium y caídas."),
                ("Esperar cinco días para completar un ecocardiograma ambulatorio en paciente estable", False, "Retrasar cirugía >48 h incrementa mortalidad y complicaciones."),
            ]),
            preg(6, "Un adulto de 70 años, jubilado pero tenista recreativo, completamente independiente y sin deterioro cognitivo, sufre fractura desplazada del cuello femoral (Garden III). ¿Qué opción ofrece mejores resultados funcionales a mediano plazo?", [
                ("Artroplastia total de cadera", True, "En mayores activos independientes ofrece mejor función y menor dolor por desgaste acetabular que la hemiartroplastia."),
                ("Manejo conservador con andadera", False, "Conlleva incapacidad severa y alta mortalidad."),
                ("Resección artroplástica de Girdlestone", False, "Es un procedimiento de salvamento para infecciones intratables."),
                ("Fijador externo pélvico", False, "No tiene indicación en fracturas de cuello femoral."),
            ]),
            preg(7, "¿Cuál es la ventana de tiempo recomendada por las guías internacionales para operar a un adulto mayor con fractura de cadera médicamente optimizado?", [
                ("Dentro de las primeras 24 a 48 horas desde el ingreso", True, "Reduce mortalidad, complicaciones tromboembólicas, delirium y estancia hospitalaria."),
                ("Entre los días 7 y 10 para desinflamar la cadera", False, "La demora prolongada eleva significativamente la mortalidad."),
                ("Después de completar tres semanas de anticoagulación oral", False, "Contraindicado y peligroso."),
                ("Solo si no consolida tras un mes de reposo", False, "Nunca se espera consolidación espontánea en cadera desplazada."),
            ]),
            preg(8, "Tras una cirugía exitosa de fractura de cadera en una mujer de 81 años, ¿qué estrategia de prevención secundaria forma parte obligatoria del alta ortogeriátrica?", [
                ("Evaluación y tratamiento de osteoporosis (calcio, vitamina D y antirresortivo) junto con prevención de caídas", True, "Una fractura de cadera es la señal de alerta máxima de fragilidad; tratar la osteoporosis reduce fracturas contralaterales y mortalidad."),
                ("Reposo absoluto en cama durante ocho semanas", False, "La deambulación con carga a tolerancia inicia el primer día postoperatorio."),
                ("Suspender toda tromboprofilaxis el día del alta hospitalaria a las 48 horas", False, "La tromboprofilaxis debe prolongarse 28–35 días."),
                ("Prohibir terapia física hasta los tres meses", False, "La rehabilitación inmediata es clave para recuperar independencia."),
            ]),
        ],
        "caso": {
            "titulo": "Caída doméstica en mujer de 82 años",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Ingresa una mujer de 82 años con extremidad izquierda acortada y rotada externamente tras tropezar en su habitación. Refiere dolor severo 9/10. ¿Qué medida analgésica priorizas en urgencias junto con las radiografías?",
                    "opciones": [
                        {"t": "Paracetamol IV y bloqueo de la fascia ilíaca guiado por ultrasonido", "fb": "Controla eficazmente el dolor agudo reduciendo opioides y riesgo de delirium.", "ir": "n1", "ok": True},
                        {"t": "Colocar tracción cutánea pesada y benzodiacepinas IV", "fb": "La tracción cutánea lesiona piel senil y las benzodiacepinas disparan el delirium.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "La radiografía muestra fractura de cuello femoral Garden IV. La paciente caminaba solo en interiores con bastón y tiene deterioro cognitivo leve. ¿Cuál es el plan más seguro?",
                    "opciones": [
                        {"t": "Hemiartroplastia cementada dentro de 24–48 horas con carga precoz y tromboprofilaxis prolongada", "fb": "Ofrece rápida movilización, mínima tasa de luxación y menor riesgo de fractura periprotésica.", "ir": "fin", "ok": True},
                        {"t": "Tornillos canulados percutáneos y descarga estricta por 8 semanas", "fb": "Alto riesgo de falla mecánica y necrosis en Garden IV y los ancianos no logran mantener descarga estricta.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "El abordaje ortogeriátrico temprano —bloqueo regional, cirugía en 24–48 h, implante que permita carga inmediata y manejo de osteoporosis— transforma el pronóstico vital.",
                },
            },
        },
        "guion": {
            "entrada": "Dos adultos mayores llegan a tu guardia con exactamente la misma postura: pierna acortada y en rotación externa. Sin embargo, una sola línea anatómica —la cápsula articular— cambia por completo si vamos a colocar una prótesis o un clavo cefalomedular. Hoy vamos a dominar la fractura de cadera con mentalidad ortogeriátrica.",
            "puentes": [
                "Empecemos trazando la frontera que decide casi todo: fractura intracapsular frente a extracapsular.",
                "Revisemos ahora Garden y Pauwels para leer con precisión cualquier fractura del cuello femoral.",
                "Con el diagnóstico claro, elijamos el implante correcto entre tornillos, hemiartroplastia cementada y prótesis total.",
                "Pasemos a las fracturas intertrocantéricas para identificar inestabilidad, elegir entre placa y clavo y medir la distancia punta-ápice.",
                "Cerremos con el manejo ortogeriátrico que realmente salva vidas: ventana de cuarenta y ocho horas, bloqueo analgésico y prevención de la segunda fractura.",
            ],
            "cierre": "Recuerda la secuencia de oro en cadera geriátrica: bloqueo regional desde urgencias, cirugía dentro de veinticuatro a cuarenta y ocho horas, prótesis en cuello desplazado o clavo con TAD menor de veinticinco en intertrocantérica inestable, y carga temprana al día siguiente.",
        },
    }

    # =========================================================================
    # TEMA 6.2: Diáfisis femoral y rótula
    # =========================================================================
    t2 = {
        "esquema": 1,
        "slug": "inferior-femur-rotula",
        "titulo": "Fracturas de diáfisis femoral y rótula",
        "anio": "R1",
        "bloque": 6,
        "numero": 2,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "AO Surgery Reference — Femoral Shaft & Patella", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/femoral-shaft"},
            {"nombre": "Winquist RA, Hansen ST. Comminuted fractures of the femoral shaft treated by intramedullary nailing", "anio": 1984, "url": "https://pubmed.ncbi.nlm.nih.gov/6707031/"},
        ],
        "ilustracion": "En diáfisis femoral descarta siempre fractura oculta del cuello femoral ipsilateral y estabiliza temprano con clavo intramedular bloqueado; en la rótula, la prueba clínica decisiva es la elevación activa de la pierna extendida.",
        "preguntaInicial": "Un motociclista joven llega con fractura cerrada evidente de la diáfisis del fémur: ¿qué fractura ipsilateral oculta debes buscar deliberadamente en la pelvis y la cadera antes de bajar al quirófano?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "La fractura diafisaria de fémur en el adulto joven casi siempre implica alta energía con sangrado oculto de uno a dos litros en el muslo y riesgo de síndrome de embolia grasa. Por su parte, la fractura de rótula amenaza la integridad del mecanismo extensor de la rodilla. Dominar ambos temas conecta el control de daños con principios clásicos de biomecánica AO.",
            "secciones": [
                {
                    "titulo": "Fuerzas musculares deformantes y sangrado oculto en el fémur",
                    "rotulos": ["Por qué se deforma cada segmento", "Hemorragia en el muslo y evaluación ATLS", "Trampa vital: fractura ipsilateral del cuello femoral"],
                    "puntos": [
                        "En una fractura del tercio proximal o medio de la diáfisis femoral, el fragmento proximal se flexiona por tracción del psoas ilíaco y se abduce y rota externamente por acción de los glúteos medio y menor y rotadores externos. El fragmento distal se desplaza hacia medial y se acorta por acción de los aductores, mientras en el tercio distal los gastrocnemios flexionan el fragmento distal hacia posterior.",
                        "El muslo puede almacenar entre mil y mil quinientos mililitros de sangre tras una fractura cerrada de fémur sin herida externa visible. Evalúa siempre estabilidad hemodinámica bajo ATLS, palpa pulsos pedio y tibial posterior, y recuerda que una fractura de fémur aislada por sí sola rara vez explica choque hemorrágico refractario en un adulto sano sin buscar otro foco torácico, abdominal o pélvico.",
                        "Entre dos y nueve por ciento de las fracturas diafisarias de fémur de alta energía se acompañan de una fractura del cuello femoral ipsilateral, que con frecuencia es vertical (Pauwels tres) y no desplazada, pasando inadvertida hasta en treinta por ciento de los casos si no se busca activamente. Revisa siempre una AP de pelvis con rotación interna de cadera y cortes finos de tomografía del cuello femoral antes y durante el enclavado.",
                    ],
                    "figura": fig("inf-nb3-femur-fuerzas", "Fractura diafisaria de fémur con fuerzas musculares deformantes clásicas (psoas, abductores, aductores y gastrocnemios) junto con estabilización definitiva mediante clavo intramedular anterógrado bloqueado."),
                    "ejercicio": {
                        "pregunta": "Durante el enclavado de una fractura diafisaria de fémur en un motociclista de 24 años, ¿qué proyección obligatoria debes revisar antes y al terminar el procedimiento?",
                        "respuesta": "Radiografías dedicadas (y TC preoperatoria fina si disponible) del cuello femoral ipsilateral en AP con rotación interna y lateral para descartar una fractura oculta asociada del cuello femoral.",
                    },
                },
                {
                    "titulo": "Tracción inicial, control de daños y enclavado intramedular anterógrado",
                    "rotulos": ["Estabilización temprana en urgencias", "Enclavado fresado bloqueado como estándar de oro", "Fijación externa temporal en el paciente inestable"],
                    "puntos": [
                        "En urgencias, la tracción longitudinal suave con férula de tracción o tracción esquelética temporal alivia el dolor, restaura longitud aproximada, disminuye el sangrado del foco y facilita el traslado; está contraindicada la férula de tracción tipo Hare si coexiste fractura pélvica inestable o fractura compleja ipsilateral de tibia o tobillo.",
                        "En el paciente hemodinámicamente estable, el tratamiento definitivo estándar de oro es el enclavado intramedular anterógrado fresado y bloqueado estáticamente dentro de las primeras veinticuatro horas. Al trabajar en el eje mecánico central, el clavo comparte carga, preserva el hematoma fracturario y ofrece tasas de consolidación superiores al noventa y cinco por ciento con movilización precoz.",
                        "En el politraumatizado inestable ('en el límite' o in extremis con acidosis, hipotermia, coagulopatía o trauma torácico severo), aplicar el principio de control de daños ortopédico mediante fijador externo temporal rápido evita el 'segundo golpe' inflamatorio del fresado intramedular y permite convertir a clavo definitivo una vez resucitado el paciente entre los días cinco y diez.",
                    ],
                    "figura": fig("inf-nb3-femur-fuerzas", "Alineación del eje mecánico femoral con clavo intramedular anterógrado bloqueado proximal y distalmente para controlar longitud y rotación."),
                },
                {
                    "titulo": "Claves técnicas del enclavado y prevención de malrotación",
                    "rotulos": ["Punto de entrada piriforme frente a trocantérico", "Bloqueo estático y clasificación de Winquist", "Verificación de rotación y longitud en quirófano"],
                    "puntos": [
                        "El clavo anterógrado puede insertarse a través de la fosa piriforme (clavo recto alineado con el canal, pero con mayor riesgo teórico de daño a la arteria circunfleja medial en adolescentes y demanda técnica en obesos) o a través de la punta del trocánter mayor (clavo con curvatura lateral proximal, hoy preferido por su facilidad y menor riesgo vascular).",
                        "La clasificación de Winquist-Hansen describe el grado de conminución cortical (de tipo uno con fragmento menor de veinticinco por ciento hasta tipo cuatro con conminución circunferencial sin contacto cortical). Colocar tornillos de bloqueo proximales y distales en modo estático controla tanto el acortamiento como la rotación independientemente de la conminución.",
                        "La malrotación mayor de quince grados es la complicación técnica más frecuente del enclavado femoral conminuto. Antes de bloquear distalmente, compara el perfil del trocánter menor con la cadera sana contralateral y revisa el eje rotacional de la rótula y el pie bajo campos estériles.",
                    ],
                },
                {
                    "titulo": "Fracturas de rótula: mecanismo extensor y decisión clínica",
                    "rotulos": ["Trauma directo frente a contracción excéntrica", "Prueba clínica decisiva: elevación de pierna extendida", "Criterios de manejo conservador frente a quirúrgico"],
                    "puntos": [
                        "La rótula es el hueso sesamoideo más grande del cuerpo y aumenta el brazo de palanca del cuádriceps en aproximadamente treinta por ciento. Se fractura por impacto directo en el tablero o caída sobre la rodilla (patrón estrellado o conminuto) o por contracción excéntrica súbita del cuádriceps (patrón transverso con desgarro de los retináculos medial y lateral).",
                        "La exploración física más importante en urgencias consiste en comprobar si el paciente puede realizar elevación activa de la pierna extendida contra gravedad (straight leg raise). Si el dolor impide valorarla, aspira la hemartrosis a tensión e infiltra lidocaína estéril: si aun sin dolor no logra levantar el talón con la rodilla recta, los retináculos están rotos y el mecanismo extensor es incompetente.",
                        "El manejo conservador con rodillera inmovilizadora en extensión durante cuatro a seis semanas (con carga permitida en extensión) se reserva para fracturas con mecanismo extensor íntegro, separación interfragmentaria menor de tres milímetros y escalón articular menor de dos milímetros. Si el mecanismo extensor falló, la separación supera tres milímetros o el escalón articular excede dos milímetros, el tratamiento es quirúrgico.",
                    ],
                    "figura": fig("inf-nb3-rotula-obenque", "Fractura transversa desplazada de rótula con disrupción del retináculo extensor estabilizada mediante cerclaje en banda de tensión en ocho (obenque) sobre dos agujas longitudinales de Kirschner."),
                    "ejercicio": {
                        "pregunta": "Una paciente sufre fractura vertical no desplazada de rótula con escalón de 1 mm y logra elevar activamente la pierna completamente extendida tras analgesia. ¿Requiere cirugía?",
                        "respuesta": "No. Con mecanismo extensor intacto, separación <3 mm y escalón articular <2 mm, el manejo conservador con inmovilizador en extensión y rehabilitación gradual tiene excelente pronóstico.",
                    },
                },
                {
                    "titulo": "Banda de tensión (obenque) en rótula y complicaciones",
                    "rotulos": ["Cómo transforma tracción en compresión", "Alternativas en rótula conminuta o polo inferior", "Complicación número uno: intolerancia al material"],
                    "puntos": [
                        "En fracturas transversas simples desplazadas de rótula, la técnica clásica es la banda de tensión anterior modificada (obenque): se reduce anatómicamente la superficie articular confirmando congruencia digital o fluoroscópica, se insertan dos agujas longitudinales paralelas de Kirschner (o tornillos canulados) y se pasa un alambre o sutura de alta resistencia en figura de ocho por delante de la rótula, reparando siempre los retináculos desgarrados.",
                        "Al flexionar suavemente la rodilla durante la rehabilitación temprana, el cerclaje anterior absorbe las fuerzas de tensión del cuádriceps y comprime la superficie articular posterior, favoreciendo la consolidación directa. En fracturas muy conminutas o del polo inferior avulsivo, las placas anatómicas de bajo perfil o suturas transóseas en Krackow evitan la patelectomía parcial o total.",
                        "La complicación más frecuente tras un obenque metálico es la irritación subcutánea dolorosa de las agujas y nudos al arrodillarse, que obliga a retirar el material en treinta a cuarenta por ciento de los pacientes una vez consolidada la fractura; el uso contemporáneo de tornillos canulados con sutura de alta resistencia reduce notablemente esta molestia.",
                    ],
                    "figura": fig("inf-nb3-rotula-obenque", "Principio mecánico de la banda de tensión anterior en rótula: conversión de la tracción del cuádriceps en compresión articular estable."),
                },
            ],
            "perlas": [
                "En toda fractura diafisaria de fémur de alta energía busca activamente una fractura ipsilateral oculta del cuello femoral (2–9 %).",
                "Clavo intramedular anterógrado fresado y bloqueado en <24 h es el estándar en el paciente estable; fijador externo temporal en el politraumatizado inestable.",
                "En fractura de rótula, la elevación activa de la pierna extendida (tras analgesia/aspiración si hay hemartrosis) decide si el mecanismo extensor está íntegro.",
                "Banda de tensión en rótula exige congruencia articular <2 mm, reparación de retináculos y vigilancia de irritación subcutánea del material.",
            ],
        },
        "tarjetas": [
            card(1, "¿Qué fuerzas musculares deforman el fragmento proximal en una fractura del tercio proximal del fémur?", "El psoas ilíaco lo flexiona y los glúteos medio/menor lo abducen y rotan externamente."),
            card(2, "¿Cuánta sangre puede ocultarse en el muslo por una fractura cerrada diafisaria de fémur?", "Entre 1,000 y 1,500 mL."),
            card(3, "¿Qué fractura ipsilateral oculta ocurre en 2–9 % de las fracturas diafisarias de fémur de alta energía?", "Fractura del cuello femoral ipsilateral (frecuentemente vertical Pauwels III y no desplazada)."),
            card(4, "¿Cuál es el tratamiento definitivo estándar de oro en una fractura diafisaria femoral en paciente estable?", "Clavo intramedular anterógrado fresado y bloqueado estáticamente dentro de las primeras 24 horas."),
            card(5, "¿Cuándo se indica fijación externa temporal (control de daños) en una fractura de fémur?", "En el paciente politraumatizado inestable (acidosis, hipotermia, coagulopatía o trauma torácico severo)."),
            card(6, "¿Qué evalúa la clasificación de Winquist-Hansen en la diáfisis femoral?", "El porcentaje de conminución cortical para anticipar la estabilidad axial y rotacional."),
            card(7, "¿Cuál es la deformidad técnica más frecuente tras enclavado de un fémur conminuto?", "La malrotación (>15°); se previene comparando el perfil del trocánter menor con la cadera sana."),
            card(8, "¿Qué prueba física decide si el mecanismo extensor está íntegro en una fractura de rótula?", "Capacidad de elevación activa de la pierna completamente extendida contra gravedad (straight leg raise)."),
            card(9, "¿Qué criterios permiten tratar conservadoramente una fractura de rótula?", "Mecanismo extensor íntegro, separación <3 mm y escalón articular <2 mm."),
            card(10, "¿Cómo funciona la banda de tensión (obenque) en una fractura transversa de rótula?", "Convierte las fuerzas de tracción anteriores del cuádriceps durante la flexión en compresión sobre la superficie articular."),
            card(11, "¿Qué estructura blanda debe repararse siempre al operar una fractura desplazada de rótula?", "Los retináculos medial y lateral desgarrados."),
            card(12, "¿Cuál es la complicación tardía más frecuente del cerclaje metálico en rótula?", "Irritación sintomática del material subcutáneo que requiere retiro tras la consolidación."),
        ],
        "preguntas": [
            preg(1, "Un motociclista de 27 años llega estable con fractura cerrada del tercio medio de fémur. Antes de subirlo a quirófano para enclavado anterógrado, ¿qué estudio adicional es imprescindible revisar cuidadosamente?", [
                ("Radiografía dedicada de cadera/pelvis con rotación interna (y cortes finos de TC si existen) para descartar fractura oculta del cuello femoral ipsilateral", True, "Ocurre en 2–9 % y hasta 30 % se pasa por alto si no se busca deliberadamente."),
                ("Resonancia magnética de columna lumbar rutinaria", False, "No es obligatoria sin síntomas neurológicos lumbares."),
                ("Arteriografía invasiva en todos los pacientes con pulsos normales", False, "Con pulsos e ITB normales no se indica arteriografía rutinaria."),
                ("Gammagrafía ósea de cuerpo completo", False, "No tiene papel en trauma agudo."),
            ]),
            preg(2, "Un politraumatizado con fractura bilateral de fémur llega con pH 7.18, lactato 5.2 mmol/L, temperatura 34.8 °C y contusión pulmonar bilateral. ¿Cuál es la estrategia ortopédica correcta hoy?", [
                ("Fijación externa rápida temporal de ambos fémures (control de daños) y conversión a clavo tras estabilización sistémica", True, "El paciente está in extremis; el fresado bilateral inmediato desencadenaría un segundo golpe inflamatorio y respiratorio fatal."),
                ("Enclavado intramedular fresado bilateral inmediato durante 4 horas", False, "Aumenta gravemente la mortalidad en pacientes inestables."),
                ("Tracción cutánea en cama de terapia intensiva por tres semanas", False, "Impide la movilización y perpetúa el dolor y las complicaciones pulmonares."),
                ("Reducción abierta con doble placa bilateral de urgencia", False, "Provoca hemorragia masiva y tiempo quirúrgico excesivo."),
            ]),
            preg(3, "En una fractura del tercio proximal de la diáfisis femoral, ¿hacia dónde desplazan el fragmento proximal el psoas ilíaco y los abductores?", [
                ("En flexión, abducción y rotación externa", True, "Conocer esta postura guía el posicionamiento del punto de entrada del clavo y la reducción."),
                ("En extensión y aducción completa", False, "Esa deformidad es opuesta a la acción del psoas y glúteo medio."),
                ("Hacia posterior únicamente por acción del gastrocnemio", False, "El gastrocnemio actúa sobre el tercio distal, no sobre el proximal."),
                ("Sin ningún desplazamiento muscular", False, "El fémur proximal sufre fuerzas deformantes muy intensas."),
            ]),
            preg(4, "Una mujer de 48 años cae directamente sobre la rodilla y presenta fractura transversa de rótula con 6 mm de separación. Tras aspirar la hemartrosis e infiltrar lidocaína, NO logra elevar la pierna extendida. ¿Cuál es la conducta indicada?", [
                ("Reducción abierta y fijación interna con banda de tensión (o tornillos canulados con cerclaje) y reparación de retináculos", True, "La pérdida del mecanismo extensor y separación >3 mm son indicaciones claras de cirugía."),
                ("Rodillera en extensión por seis semanas y seguimiento", False, "Dejaría una brecha fibrosa y pérdida permanente de extensión activa."),
                ("Patelectomía total primaria de urgencia", False, "La patelectomía reduce gravemente la fuerza del cuádriceps y es último recurso."),
                ("Movilización inmediata sin inmovilización ni cirugía", False, "Aumentaría la diástasis y destruiría la función extensora."),
            ]),
            preg(5, "¿Qué hallazgo en una fractura de rótula permite manejo conservador seguro con inmovilizador en extensión?", [
                ("Elevación activa de pierna extendida conservada, separación <3 mm y escalón articular <2 mm", True, "Indica retináculos íntegros y superficie articular congruente."),
                ("Fractura transversa con 8 mm de separación sin dolor", False, "Supera el umbral de 3 mm y refleja disrupción retinacular."),
                ("Escalón articular de 4 mm en paciente joven", False, "Conduce a artrosis patelofemoral temprana."),
                ("Fractura expuesta con mecanismo extensor roto", False, "Requiere lavado quirúrgico urgente y fijación."),
            ]),
            preg(6, "¿Cuál es la complicación técnica intraoperatoria que debes prevenir comparando el perfil del trocánter menor con la cadera contralateral durante un enclavado femoral conminuto?", [
                ("Malrotación femoral", True, "Sin contacto cortical en fracturas conminutas, la rotación puede desviarse fácilmente si no se compara con el lado sano."),
                ("Necrosis avascular del astrágalo", False, "No guarda relación."),
                ("Lesión del nervio cubital", False, "Corresponde al miembro superior."),
                ("Ruptura del ligamento cruzado posterior", False, "No se evalúa con el perfil del trocánter menor."),
            ]),
            preg(7, "¿Cuál es la complicación tardía más frecuente que motiva una segunda cirugía tras fijar una rótula con agujas de Kirschner y alambre en ocho?", [
                ("Dolor e irritación subcutánea del material metálico que requiere retiro", True, "Ocurre en 30–40 % de los pacientes por la escasa cobertura blanda anterior de la rodilla."),
                ("Osteomielitis crónica en más del 50 % de los casos", False, "La infección en rótula cerrada es mucho menos frecuente."),
                ("Anquilosis ósea completa de la cadera", False, "No afecta la cadera."),
                ("Luxación espontánea del peroné proximal", False, "No guarda relación."),
            ]),
            preg(8, "¿En cuál escenario está contraindicada la férula de tracción portátil de urgencias en una fractura de fémur?", [
                ("Cuando coexiste una fractura inestable de pelvis o fractura ipsilateral de tobillo/tibia", True, "La contratracción en el isquion desplaza la pelvis y la tracción en el tobillo agrava una fractura distal."),
                ("En una fractura cerrada aislada del tercio medio femoral", False, "Es precisamente la indicación clásica."),
                ("En un adulto de 30 años hemodinámicamente estable", False, "Puede emplearse con seguridad si no hay contraindicaciones asociadas."),
                ("Antes de tomar la radiografía cuando el fémur está claramente acortado", False, "Si se descartó lesión pélvica o distal, alivia dolor y sangrado."),
            ]),
        ],
        "caso": {
            "titulo": "Choque frontal con fémur fracturado",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un varón de 31 años llega tras accidente vehicular con fractura cerrada del tercio medio del fémur derecho. Está estable hemodinámicamente y con pulsos distales simétricos. ¿Qué búsqueda dirigida haces antes del enclavado?",
                    "opciones": [
                        {"t": "Revisar AP de pelvis y cortes dedicados del cuello femoral ipsilateral para descartar fractura cervical oculta", "fb": "Hasta en 9 % de fracturas diafisarias femorales de alta energía coexiste fractura del cuello femoral.", "ir": "n1", "ok": True},
                        {"t": "Llevarlo directo a clavo viendo solo la radiografía del muslo medio", "fb": "Pasar por alto una fractura del cuello femoral provoca desplazamientos catastróficos durante el enclavado.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "El cuello femoral está intacto y la diáfisis presenta conminución Winquist tipo III. ¿Qué modalidad de fijación eliges?",
                    "opciones": [
                        {"t": "Clavo intramedular anterógrado fresado con bloqueo estático proximal y distal controlando longitud y rotación", "fb": "El bloqueo estático impide el acortamiento y la rotación en fracturas conminutas y logra >95 % de consolidación.", "ir": "fin", "ok": True},
                        {"t": "Clavo sin tornillos de bloqueo para que el hueso se impacte libremente", "fb": "En Winquist III sin contacto cortical, un clavo no bloqueado se acorta y rota gravemente.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Descartar lesión oculta de cuello femoral, aplicar control de daños solo si hay inestabilidad sistémica y controlar la rotación en el bloqueo estático definen un manejo de excelencia.",
                },
            },
        },
        "guion": {
            "entrada": "Dos lesiones muy distintas del miembro inferior, pero unidas por una regla común: no te quedes mirando solo el trazo obvio. En el fémur debes mirar la cadera y el estado sistémico del paciente; en la rótula debes mirar la función del mecanismo extensor. Vamos paso a paso.",
            "puentes": [
                "Empecemos por las fuerzas deformantes del fémur, el sangrado oculto en el muslo y la trampa del cuello femoral ipsilateral.",
                "Veamos cuándo pasar directo a clavo intramedular anterógrado y cuándo aplicar control de daños con fijador externo.",
                "Revisemos ahora tres detalles técnicos del enclavado que previenen la malrotación en quirófano.",
                "Bajemos a la rodilla para dominar la fractura de rótula y la prueba clínica decisiva de la pierna extendida.",
                "Cerremos con el principio mecánico de la banda de tensión anterior y cómo evitar sus complicaciones más frecuentes.",
            ],
            "cierre": "Recuerda dos reflejos clave: en todo fémur de alta energía busca activamente una fractura oculta del cuello femoral, y en toda fractura de rótula comprueba la elevación activa de la pierna extendida.",
        },
    }

    # =========================================================================
    # TEMA 6.3: Diáfisis tibial y peroné
    # =========================================================================
    t3 = {
        "esquema": 1,
        "slug": "inferior-tibia-perone",
        "titulo": "Fracturas de diáfisis tibial y peroné",
        "anio": "R1",
        "bloque": 6,
        "numero": 3,
        "minutos": 21,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "AO Surgery Reference — Tibial Shaft Fractures", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/tibial-shaft"},
            {"nombre": "SPRINT Trial: Reamed vs Unreamed Intramedullary Nailing of Tibial Shaft Fractures (JBJS)", "anio": 2008, "url": "https://pubmed.ncbi.nlm.nih.gov/19047701/"},
        ],
        "ilustracion": "La diáfisis tibial es el hueso largo más frecuentemente expuesto y la causa número uno de síndrome compartimental agudo: vigila compartimentos de forma seriada, aplica la regla 5–10–1 y domina el enclavado tibial.",
        "preguntaInicial": "Un paciente de 30 años con fractura cerrada de tibia está en observación con férula: ¿qué valores exactos de alineación definen si puede tratarse con yeso funcional o si requiere clavo intramedular?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Por su localización subcutánea en toda la cara anteromedial, la diáfisis tibial es la fractura de hueso largo más común, la que con mayor frecuencia se abre al exterior y la principal causante de síndrome compartimental agudo en urgencias. Su manejo exitoso depende tanto de proteger las partes blandas como de restaurar la alineación axial.",
            "secciones": [
                {
                    "titulo": "Vulnerabilidad anatómica de la tibia y vigilancia de compartimentos",
                    "rotulos": ["Cara anteromedial subcutánea y partes blandas", "La causa número uno de síndrome compartimental", "Lesión asociada del maléolo posterior en tercio distal"],
                    "puntos": [
                        "Un tercio completo de la circunferencia tibial carece de cobertura muscular y descansa directamente bajo la piel. Esta característica explica la alta frecuencia de fracturas expuestas, contusiones severas de partes blandas, flictenas por fractura y retrasos de consolidación en el tercio distal, donde además el aporte vascular perióstico y medular es más escaso.",
                        "Las fracturas diafisarias de tibia —tanto cerradas como expuestas— representan cerca de cuarenta por ciento de todos los síndromes compartimentales agudos. Un error fatal en urgencias es asumir que una fractura expuesta 'ya se descomprimió sola': el desgarro cutáneo rara vez abre adecuadamente los cuatro compartimentos fasciales, por lo que la vigilancia clínica cada dos horas es obligatoria en todos los casos.",
                        "En fracturas espiroideas del tercio distal de la tibia (especialmente asociadas a fractura proximal del peroné), hasta treinta por ciento presentan una fractura oculta no desplazada del maléolo posterior en el tobillo. Solicita siempre radiografías dedicadas del tobillo (y TC si el trazo es espiroideo distal) para no desplazar la superficie articular al insertar el clavo.",
                    ],
                    "figura": fig("inf-nb3-tibia-clavo", "Fractura diafisaria de tibia y peroné alineada y estabilizada con clavo intramedular tibial bloqueado proximal y distalmente, preservando la envoltura biológica de partes blandas."),
                    "ejercicio": {
                        "pregunta": "Un residente dice que no hace falta vigilar síndrome compartimental en un paciente con fractura tibial Gustilo II porque la herida abierta impide que suba la presión. ¿Es correcto?",
                        "respuesta": "Falso y peligroso. Las fracturas expuestas de tibia tienen incluso mayor riesgo de síndrome compartimental por la mayor energía del trauma; la herida cutánea no descomprime los cuatro compartimentos fasciales.",
                    },
                },
                {
                    "titulo": "Criterios de alineación aceptable (regla 5–10–1) y manejo conservador",
                    "rotulos": ["Los cuatro límites numéricos estrictos", "Yeso inguinopédico hacia yeso funcional de Sarmiento", "Cuándo fracasa el manejo conservador"],
                    "puntos": [
                        "A diferencia del húmero, la tibia soporta peso directo entre rodilla y tobillo y tolera muy poca deformidad antes de sobrecargar el cartílago articular. Los criterios clásicos de alineación aceptable en el adulto se resumen en la regla 5–10–1: menos de cinco grados de varo o valgo, menos de diez grados de angulación anterior o posterior, menos de un centímetro de acortamiento, al menos cincuenta por ciento de contacto cortical y menos de cinco a diez grados de malrotación (tolerándose menos la rotación interna que la externa).",
                        "Las fracturas cerradas de baja energía, estables y dentro de estos límites pueden tratarse conservadoramente iniciando con yeso inguinopédico con rodilla en mínima flexión durante dos a cuatro semanas y convirtiendo luego a un yeso o brace funcional suropedálico de Sarmiento con carga progresiva. El control radiográfico semanal durante las primeras tres semanas es obligatorio para detectar pérdida de reducción.",
                        "Los trazos oblicuos largos, espiroideos inestables, fracturas con peroné intacto que tienden al varo y fracturas con gran desplazamiento inicial suelen perder la reducción en el yeso; en adultos activos, el enclavado intramedular ofrece retorno más rápido y menor tasa de consolidación viciosa.",
                    ],
                    "figura": fig("inf-nb3-tibia-clavo", "Restauración de la longitud, el eje coronal (<5° varo/valgo) y el eje sagital (<10° procurvatum/recurvatum) mediante osteosíntesis endomedular."),
                },
                {
                    "titulo": "Principios del enclavado intramedular tibial y abordaje suprapatelar",
                    "rotulos": ["Estándar de oro en diáfisis tibial del adulto", "Abordaje infrapatelar frente a suprapatelar", "Evidencia SPRINT sobre fresado y dolor anterior de rodilla"],
                    "puntos": [
                        "El clavo intramedular bloqueado es el estándar de oro para la mayoría de las fracturas diafisarias desplazadas de tibia del adulto. El punto de entrada anatómico se ubica justo medial a la espina tibial lateral en la AP y en el borde anterior de la meseta articular en la lateral: entrar demasiado lateral o posterior desalinea los trazos proximales en valgo y procurvatum.",
                        "El abordaje suprapatelar en posición semiextendida (rodilla a quince a veinte grados de flexión) ha ganado enorme popularidad frente al infrapatelar en hiperflexión porque neutraliza la tracción extensora del tendón rotuliano en fracturas del tercio proximal, facilita la fluoroscopia y reduce la malalineación en procurvatum.",
                        "El ensayo SPRINT demostró que el enclavado fresado reduce significativamente las reoperaciones por falta de consolidación en fracturas cerradas de tibia, mientras en fracturas expuestas la diferencia es menor. La complicación crónica más frecuente tras un clavo tibial es el dolor anterior de rodilla, presente en hasta treinta a cuarenta por ciento de los pacientes.",
                    ],
                },
                {
                    "titulo": "Fracturas metafisarias proximales/distales, peroné y flictenas",
                    "rotulos": ["Tornillos bloqueadores (Poller) y placas mínimamente invasivas", "Cuándo fijar el peroné", "Manejo correcto de las flictenas por fractura"],
                    "puntos": [
                        "Cuando el trazo invade la metáfisis proximal o distal donde el canal medular es ancho, el clavo tiende a perder control angular. El uso de tornillos bloqueadores o de guía (Poller) estrecha funcionalmente el canal y corrige deformidades en valgo o procurvatum; en trazos muy distales intraarticulares (pilón) se recurre a fijación externa transarticular temporal seguida de placa por etapas.",
                        "Las fracturas diafisarias aisladas del peroné casi nunca requieren cirugía porque el peroné soporta menos de quince por ciento de la carga axial; sin embargo, ante una fractura proximal de peroné con dolor en el tobillo descarta siempre una lesión de Maisonneuve (ruptura de sindesmosis y deltoideo). La fijación del peroné en tibia distal solo se considera cuando ayuda a restaurar longitud o estabilidad de la mortaja.",
                        "Las flictenas por fractura (claras o hemorrágicas) revelan separación dermoepidérmica por edema agudo; las hemorrágicas indican lesión más profunda de la dermis. Evita realizar incisiones quirúrgicas directamente a través de flictenas activas: eleva la extremidad, aplica estabilización provisional (férula o fijador externo) y espera reepitelización antes de abordar la piel afectada.",
                    ],
                    "ejercicio": {
                        "pregunta": "En una fractura del tercio proximal de la tibia, ¿qué deformidad clásica ocurre si colocas la rodilla en hiperflexión durante un enclavado infrapatelar y cómo la evita el abordaje suprapatelar?",
                        "respuesta": "Ocurre deformidad en procurvatum (ápice anterior) y valgo por tracción del tendón rotuliano; el abordaje suprapatelar en semiextensión relaja el aparato extensor y facilita la alineación anatómica.",
                    },
                },
            ],
            "perlas": [
                "Recuerda la regla 5–10–1 en diáfisis tibial: <5° varo/valgo, <10° anteroposterior, <1 cm acortamiento y ≥50 % contacto cortical.",
                "Vigila los cuatro compartimentos de la pierna de forma seriada en TODA fractura de tibia, sea cerrada o expuesta.",
                "En fractura espiroidea distal de tibia busca siempre una fractura oculta del maléolo posterior en el tobillo.",
                "El dolor anterior de rodilla es la secuela más frecuente del enclavado tibial; el abordaje suprapatelar mejora la alineación en trazos proximales.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuál es la causa más frecuente de síndrome compartimental agudo en traumatología?", "Las fracturas de la diáfisis tibial (~40 % de los casos), tanto cerradas como expuestas."),
            card(2, "¿Una fractura expuesta de tibia descarta síndrome compartimental?", "No; la herida cutánea rara vez descomprime los cuatro compartimentos fasciales."),
            card(3, "¿Cuáles son los criterios de alineación aceptable en diáfisis tibial del adulto (regla 5–10–1)?", "<5° varo/valgo, <10° anteroposterior, <1 cm acortamiento, ≥50 % contacto cortical y <5–10° rotación."),
            card(4, "¿Qué fractura asociada debes buscar en toda fractura espiroidea del tercio distal de tibia?", "Fractura oculta del maléolo posterior del tobillo (presente hasta en 30 %)."),
            card(5, "¿Cuál es el estándar de oro quirúrgico en fracturas desplazadas de la diáfisis tibial del adulto?", "Clavo intramedular tibial fresado y bloqueado."),
            card(6, "¿Qué ventaja principal aporta el abordaje suprapatelar en semiextensión para el clavo tibial?", "Relaja el tendón rotuliano y reduce la deformidad en procurvatum y valgo en fracturas proximales."),
            card(7, "¿Qué hallazgo principal aportó el ensayo clínico SPRINT sobre el fresado en clavo tibial?", "El enclavado fresado redujo significativamente las reintervenciones por falta de unión en fracturas cerradas de tibia."),
            card(8, "¿Cuál es la complicación crónica más frecuente tras un enclavado intramedular de tibia?", "El dolor anterior de rodilla (hasta 30–40 %)."),
            card(9, "¿Para qué sirven los tornillos bloqueadores (Poller) en un enclavado tibial metafisario?", "Estrechan funcionalmente el canal ancho y redirigen el clavo para corregir varo, valgo o procurvatum."),
            card(10, "¿Qué significa una flictena hemorrágica frente a una flictena serosa sobre una fractura de tibia?", "La hemorrágica indica lesión dérmica más profunda y mayor sufrimiento de partes blandas; obliga a diferir incisiones en esa zona."),
            card(11, "¿Qué debes descartar en el tobillo cuando ves una fractura aislada del peroné proximal?", "Una lesión de Maisonneuve (ruptura sindesmal y del ligamento deltoideo)."),
            card(12, "¿Cuál es la deformidad clásica de una fractura del tercio proximal de tibia?", "Procurvatum (ápice anterior) y valgo."),
        ],
        "preguntas": [
            preg(1, "Un futbolista de 24 años sufre fractura cerrada del tercio medio de tibia. Tras reducción en urgencias queda con 8° de valgo y 1.5 cm de acortamiento. ¿Cumple criterios para manejo conservador definitivo con yeso?", [
                ("No; supera los límites de <5° en plano coronal y <1 cm de acortamiento, por lo que se indica clavo intramedular", True, "La regla 5–10–1 tolera <5° varo/valgo, <10° AP y <1 cm de acortamiento."),
                ("Sí; la tibia tolera hasta 20° de valgo y 3 cm de acortamiento", False, "Esos son los límites del húmero, no de la tibia."),
                ("Sí; solo importa que el peroné esté alineado", False, "La tibia soporta >85 % de la carga y exige alineación estricta."),
                ("No, pero debe tratarse con tracción esquelética por ocho semanas", False, "El estándar de oro es el enclavado intramedular."),
            ]),
            preg(2, "Un paciente con fractura expuesta Gustilo II de tibia en espera de fijación definitiva refiere dolor creciente que no cede con morfina IV y dolor agudo al flexionar plantarmente el primer dedo. ¿Cuál es la conducta inmediata?", [
                ("Fasciotomía descompresiva urgente de los cuatro compartimentos de la pierna", True, "Una fractura expuesta NO descarta síndrome compartimental; el cuadro clínico clásico exige descompresión inmediata."),
                ("Descartar síndrome compartimental porque la herida abierta libera la presión", False, "Mito peligroso que causa necrosis muscular y amputación."),
                ("Aumentar analgésicos y reevaluar en la mañana", False, "Cada hora de isquemia produce necrosis neuromuscular irreversible."),
                ("Colocar hielo directo y vendar más apretado", False, "Aumenta la presión compartimental y empeora la isquemia."),
            ]),
            preg(3, "Al revisar una fractura espiroidea del tercio distal de la diáfisis tibial antes de enclavarla, ¿qué lesión intraarticular oculta debes descartar con proyecciones dedicadas o TC de tobillo?", [
                ("Fractura del maléolo posterior", True, "Ocurre hasta en 30 % de las fracturas espiroideas distales de tibia y cambia la planificación quirúrgica."),
                ("Fractura de la rótula", False, "No tiene asociación específica con el trazo espiroideo distal."),
                ("Fractura del cuello femoral", False, "Se asocia clásicamente a la diáfisis femoral."),
                ("Luxación de Lisfranc", False, "No es la lesión clásica oculta de la tibia distal espiroidea."),
            ]),
            preg(4, "¿Cuál es la complicación tardía más común que debes advertir al paciente antes de realizar un enclavado intramedular de tibia?", [
                ("Dolor anterior de rodilla, especialmente al arrodillarse", True, "Afecta hasta 30–40 % de los pacientes independientemente de la consolidación ósea."),
                ("Necrosis avascular de la cabeza tibial", False, "Muy infrecuente en diáfisis."),
                ("Parálisis permanente del nervio ciático", False, "No es una complicación habitual del enclavado tibial."),
                ("Acortamiento progresivo de 5 cm tras bloqueo estático", False, "El bloqueo estático mantiene la longitud."),
            ]),
            preg(5, "Una fractura del tercio proximal de tibia tiende a desviarse en procurvatum y valgo al intentar enclavarla con rodilla en hiperflexión. ¿Qué estrategia técnica mejora directamente esta alineación?", [
                ("Abordaje suprapatelar en semiextensión complementado con tornillos bloqueadores (Poller) si es necesario", True, "La semiextensión neutraliza la tracción del tendón rotuliano y los tornillos Poller guían el clavo en la metáfisis ancha."),
                ("Entrar más posterior y lateral en la meseta tibial", False, "Ese punto de entrada empeora precisamente el valgo y el procurvatum."),
                ("Usar un clavo sin bloqueos proximales", False, "Perdería completamente el control del fragmento proximal."),
                ("Resecar la tuberosidad tibial anterior", False, "Destruiría el mecanismo extensor."),
            ]),
            preg(6, "Durante la evaluación preoperatoria de una fractura distal de tibia observas flictenas hemorrágicas tensas justo sobre la cara anteromedial donde planeabas colocar una placa. ¿Cuál es la decisión más segura?", [
                ("Evitar incidir sobre las flictenas activas; estabilizar provisionalmente con fijador externo o férula, elevar y esperar reepitelización de la piel", True, "Operar a través de flictenas hemorrágicas dispara la tasa de dehiscencia e infección profunda."),
                ("Incindir directamente sobre la flictena y cerrar a tensión", False, "Alto riesgo de necrosis de bordes e infección del implante."),
                ("Enviar a casa sin estabilización por un mes", False, "Requiere estabilización provisional y vigilancia."),
                ("Aplicar alcohol puro y vendaje oclusivo apretado", False, "Empeora el daño dérmico."),
            ]),
            preg(7, "¿Qué demostró el ensayo clínico aleatorizado SPRINT respecto al enclavado fresado frente al no fresado en fracturas diafisarias de tibia?", [
                ("El enclavado fresado redujo significativamente las reintervenciones por falta de consolidación en fracturas cerradas", True, "Es la base de la preferencia por clavos fresados en fracturas cerradas de tibia."),
                ("El enclavado fresado está contraindicado en todas las fracturas cerradas", False, "Justo lo contrario."),
                ("No existe diferencia alguna entre yeso y clavo en fracturas expuestas", False, "SPRINT comparó fresado vs no fresado, no yeso."),
                ("El clavo no fresado elimina completamente el dolor anterior de rodilla", False, "El dolor de rodilla no depende del fresado."),
            ]),
            preg(8, "Un paciente llega tras torsión de tobillo con dolor intenso sobre la cabeza del peroné y radiografía que muestra fractura aislada del peroné proximal. ¿Qué debes explorar inmediatamente en el tobillo?", [
                ("Dolor sobre el ligamento deltoideo medial, ensanchamiento del espacio claro medial y estabilidad de la sindesmosis (lesión de Maisonneuve)", True, "Una fractura proximal de peroné por rotación externa se acompaña con frecuencia de ruptura deltoidea y sindesmal completa."),
                ("Solo la movilidad de la cadera", False, "El peligro real está en la inestabilidad de la mortaja del tobillo."),
                ("El túnel del carpo", False, "No guarda relación."),
                ("Nada, pues las fracturas proximales de peroné nunca tienen lesión de tobillo", False, "Error clásico de guardia que deja tobillos inestables."),
            ]),
        ],
        "caso": {
            "titulo": "Fractura cerrada de tibia con dolor progresivo",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un varón de 28 años con fractura cerrada del tercio medio de tibia en espera de clavo refiere dolor 10/10 que no responde a opioides. Al abrir el vendaje notas pierna tensa y dolor intenso al flexionar pasivamente los dedos del pie, aunque el pulso pedio sigue presente. ¿Cuál es tu diagnóstico y acción?",
                    "opciones": [
                        {"t": "Síndrome compartimental agudo; activar quirófano para fasciotomía urgente de los cuatro compartimentos", "fb": "El dolor desproporcionado y al estiramiento pasivo confirman la sospecha clínica; esperar a perder el pulso causa necrosis irreversible.", "ir": "n1", "ok": True},
                        {"t": "Observación 6 horas más porque el pulso pedio es palpable", "fb": "La ausencia de pulso es un signo tardío de isquemia irreversible.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "Tras completar las fasciotomías y estabilizar temporalmente, el paciente evoluciona bien y la pierna desinflama. ¿Cuál es el objetivo de alineación al realizar el enclavado tibial definitivo?",
                    "opciones": [
                        {"t": "Alineación <5° en plano coronal, <10° en sagital, <1 cm acortamiento y rotación simétrica", "fb": "Cumplir la regla 5–10–1 protege la biomecánica de rodilla y tobillo a largo plazo.", "ir": "fin", "ok": True},
                        {"t": "Aceptar 12° de varo porque la tibia remodela completamente en el adulto", "fb": "En el adulto la tibia no remodela deformidades angulares y el varo provoca artrosis.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Proteger las partes blandas y los cuatro compartimentos precede siempre a la osteosíntesis definitiva en toda fractura de tibia.",
                },
            },
        },
        "guion": {
            "entrada": "La diáfisis tibial es la escuela más exigente de tu primer año: está justo debajo de la piel, es la causa número uno de síndrome compartimental agudo y no perdona deformidades angulares. Hoy vamos a dominar sus criterios numéricos, el enclavado intramedular y el cuidado de las partes blandas.",
            "puentes": [
                "Empecemos por la anatomía subcutánea de la tibia, por qué los compartimentos mandan y qué lesión oculta buscar en el tobillo.",
                "Memoriza ahora la regla cinco diez uno para saber exactamente cuándo sirve un yeso funcional y cuándo operar.",
                "Pasemos al quirófano: claves del enclavado tibial, abordaje suprapatelar y qué nos enseñó el ensayo SPRINT.",
                "Cerremos revisando trazos metafisarios, tornillos guía, fracturas del peroné y cómo respetar las flictenas por fractura.",
            ],
            "cierre": "Recuerda tres reglas en cada fractura de tibia: vigila los cuatro compartimentos incluso si es expuesta, exige cinco diez uno en la alineación y busca el maléolo posterior en todo trazo espiroideo distal.",
        },
    }

    # =========================================================================
    # TEMA 6.4: Fracturas y esguinces de tobillo
    # =========================================================================
    t4 = {
        "esquema": 1,
        "slug": "inferior-tobillo",
        "titulo": "Fracturas y esguinces de tobillo",
        "anio": "R1",
        "bloque": 6,
        "numero": 4,
        "minutos": 22,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "Stiell IG et al. Implementation of the Ottawa Ankle Rules (JAMA)", "anio": 1994, "url": "https://pubmed.ncbi.nlm.nih.gov/8114236/"},
            {"nombre": "AO Surgery Reference — Malleolar Fractures (Weber & Lauge-Hansen)", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/malleoli"},
        ],
        "ilustracion": "En el tobillo, un desplazamiento lateral del astrágalo de apenas un milímetro reduce más de cuarenta por ciento el área de contacto articular: aplica reglas de Ottawa, clasifica con Weber y Lauge-Hansen, y evalúa siempre el ligamento deltoideo y la sindesmosis.",
        "preguntaInicial": "Un paciente sufre fractura aislada del maléolo lateral (Weber B) aparentemente poco desplazada: ¿por qué una radiografía simple sin estrés no basta para asegurar que el tobillo es estable?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "El tobillo es la articulación de carga más frecuentemente lesionada en urgencias. La diferencia entre un esguince simple que se recupera en semanas y una fractura bimaleolar equivalente o lesión sindesmal que termina en artrosis precoz depende de saber cuándo pedir radiografías, cómo evaluar la estabilidad de la mortaja y cuándo reducir de urgencia una luxofractura.",
            "secciones": [
                {
                    "titulo": "Reglas de Ottawa y manejo funcional de los esguinces de tobillo",
                    "rotulos": ["Los cinco criterios de Ottawa para tobillo y mediopié", "Ligamento peroneoastragalino anterior como primer lesionado", "Protocolo funcional frente a yeso rígido"],
                    "puntos": [
                        "Las reglas de Ottawa tienen sensibilidad cercana al cien por ciento para descartar fracturas clínicamente significativas y evitan radiografías innecesarias. Solicita serie de tobillo (AP, mortaja con quince grados de rotación interna y lateral) si existe dolor en la zona maleolar más dolor óseo en el borde posterior o punta de los seis centímetros distales de cualquiera de los maléolos, o incapacidad para dar cuatro pasos seguidos en urgencias.",
                        "Solicita serie de pie si existe dolor en mediopié más dolor a la palpación en la base del quinto metatarsiano, en el hueso navicular (escafoides tarsiano) o incapacidad para caminar cuatro pasos. Palpa siempre además el peroné proximal para no pasar por alto una lesión de Maisonneuve.",
                        "En los esguinces por inversión se lesiona primero el ligamento peroneoastragalino anterior (LPAA), luego el peroneocalcáneo (LPC) y rara vez el peroneoastragalino posterior. El tratamiento basado en evidencia para esguinces grados uno a tres es rehabilitación funcional temprana (tobillera estabilizadora, carga progresiva según tolerancia, control del edema y propiocepción), que supera a la inmovilización rígida prolongada.",
                    ],
                    "figura": fig("inf-nb3-tobillo-ottawa", "Puntos anatómicos de palpación de las Reglas de Ottawa en tobillo y mediopié (borde posterior del maléolo lateral, base del quinto metatarsiano y navicular) para decidir estudios de imagen con alta sensibilidad."),
                    "ejercicio": {
                        "pregunta": "Una paciente sufre torcedura de tobillo por inversión, camina cojeando seis pasos en urgencias y tiene dolor solo sobre el seno del tarso anterolateral, sin dolor en los 6 cm posteriores de ambos maléolos ni en base del 5.º metatarsiano ni navicular. ¿Indican radiografía las reglas de Ottawa?",
                        "respuesta": "No. Al poder dar más de cuatro pasos y carecer de dolor en los puntos óseos de Ottawa, la probabilidad de fractura significativa es mínima y puede manejarse como esguince lateral.",
                    },
                },
                {
                    "titulo": "Clasificación de Weber y mecanismos de Lauge-Hansen",
                    "rotulos": ["Weber A, B y C según la sindesmosis", "Lauge-Hansen: posición del pie y dirección de la fuerza", "Por qué SER es el patrón más frecuente"],
                    "puntos": [
                        "La clasificación de Danis-Weber se basa en la altura del trazo peroneo respecto a la sindesmosis tibioperonea distal: Weber A es infrasindesmal (avulsión transversa por aducción, casi siempre estable si es aislada), Weber B es transindesmal (trazo oblicuo que nace al nivel de la mortaja, con lesión sindesmal variable en cerca de la mitad) y Weber C es suprasindesmal (siempre implica ruptura de la sindesmosis y membrana interósea, incluida la Maisonneuve).",
                        "La clasificación de Lauge-Hansen usa dos palabras: primero la posición del pie en el momento del golpe (supinación o pronación) y segundo la fuerza deformante sobre el astrágalo (rotación externa, abducción o aducción). Reconocer la secuencia predice las lesiones ligamentarias invisibles en la radiografía.",
                        "El mecanismo más frecuente —alrededor de setenta a ochenta por ciento de las fracturas de tobillo— es Supinación-Rotación Externa (SER), que progresa en sentido horario en cuatro estadios: estadio uno ruptura del ligamento tibioperoneo anteroinferior, estadio dos fractura oblicua transindesmal del peroné (Weber B), estadio tres lesión posterior (maléolo posterior o ligamento posterior) y estadio cuatro fractura del maléolo medial o ruptura equivalente del ligamento deltoideo.",
                    ],
                    "figura": fig("inf-nb3-tobillo-weber", "Niveles anatómicos de la clasificación de Danis-Weber respecto a la sindesmosis tibioperonea distal: infrasindesmal (A), transindesmal (B) y suprasindesmal (C)."),
                },
                {
                    "titulo": "Mortaja, espacio claro medial y la fractura 'bimaleolar equivalente'",
                    "rotulos": ["Cómo medir una proyección de mortaja normal", "Estrés gravitacional frente a estrés manual", "El error de tratar con bota una SER estadio cuatro"],
                    "puntos": [
                        "En la proyección de mortaja (quince a veinte grados de rotación interna para alinear ambos maléolos paralelos al chasis), la interlínea articular alrededor del astrágalo debe ser uniforme: un espacio claro medial mayor de cuatro milímetros (o mayor que el espacio claro superior) demuestra desplazamiento lateral del astrágalo e incompetencia del ligamento deltoideo profundo.",
                        "Una fractura aislada del maléolo lateral Weber B puede ser estable (SER estadio dos, deltoideo íntegro) o profundamente inestable (SER estadio cuatro, deltoideo roto = 'fractura bimaleolar equivalente'). El dolor o la equimosis medial por sí solos NO confirman ni descartan ruptura profunda; se requiere una radiografía de estrés gravitacional (o en carga protegida) para observar si el espacio claro medial se abre por encima de cuatro a cinco milímetros.",
                        "Esta distinción lo cambia todo: una Weber B estable con estrés negativo consolida excelentemente con bota funcional y carga a tolerancia; en cambio, una bimaleolar equivalente con apertura del espacio claro medial requiere reducción anatómica y osteosíntesis para evitar artrosis acelerada.",
                    ],
                    "figura": fig("inf-nb3-tobillo-orif", "Comparación entre fractura-luxación bimaleolar inestable con desgarro del ligamento deltoideo y ensanchamiento del espacio claro medial frente a reducción anatómica y fijación interna con placa lateral y tornillos maleolares."),
                    "ejercicio": {
                        "pregunta": "Un paciente tiene fractura transindesmal aislada del peroné (Weber B) con espacio claro medial de 3 mm en la radiografía estática, pero en la vista de estrés gravitacional el espacio claro medial se abre a 7 mm. ¿Qué estadio de SER es y cómo se trata?",
                        "respuesta": "Es una fractura SER estadio IV (bimaleolar equivalente por ruptura del ligamento deltoideo profundo). Es inestable y requiere reducción anatómica y osteosíntesis.",
                    },
                },
                {
                    "titulo": "Luxofracturas de tobillo, sindesmosis y principios quirúrgicos",
                    "rotulos": ["Reducción inmediata antes de radiografía si hay piel isquémica", "Restaurar longitud peronea y congruencia medial", "Evaluación y fijación de la sindesmosis"],
                    "puntos": [
                        "Ante una luxofractura de tobillo francamente deformada con piel tensa o blanquecina sobre el maléolo medial o compromiso neurovascular distal, la regla de urgencias es reducir e inmovilizar INMEDIATAMENTE bajo analgesia/sedación antes de perder treinta minutos esperando radiografías: reducir la luxación salva la piel de necrosis, alivia el dolor y disminuye el edema.",
                        "En quirófano, el principio clave es la reducción anatómica absoluta de la longitud y rotación del peroné (placa lateral o posterolateral) y la fijación del maléolo medial con tornillos de esponjosa o banda de tensión, evitando la interposición perióstica. El maléolo posterior se fija hoy cada vez más según la congruencia de la incisura peronea y la estabilidad sindesmal, no solo por la vieja regla rígida del veinticinco por ciento.",
                        "Al terminar la fijación maleolar, se realiza siempre una prueba intraoperatoria de estrés de la sindesmosis (prueba del gancho de Cotton o rotación externa) bajo fluoroscopia: si hay diástasis tibioperonea o apertura medial, se reduce la fíbula exactamente dentro de la incisura tibial y se estabiliza con tornillo(s) transindesmales o dispositivo dinámico de botón-sutura.",
                    ],
                    "figura": fig("inf-nb3-tobillo-orif", "Fijación interna anatómica de tobillo restaurando longitud del peroné, congruencia de la mortaja y estabilidad del complejo medial."),
                },
            ],
            "perlas": [
                "Aplica las Reglas de Ottawa en todo esguince de tobillo y palpa siempre el peroné proximal (Maisonneuve).",
                "Un milímetro de desplazamiento lateral del astrágalo reduce >40 % el área de contacto tibioastragalina: la mortaja exige reducción anatómica.",
                "En toda Weber B aparentemente aislada realiza vista de estrés gravitacional o en carga para separar SER II estable de SER IV (bimaleolar equivalente).",
                "Reduce de inmediato en urgencias toda luxofractura de tobillo con piel tensa o isquémica antes de esperar estudios de imagen.",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuáles son los criterios de las Reglas de Ottawa para solicitar radiografía de tobillo?", "Dolor maleolar + dolor en los 6 cm posteriores/punta de cualquiera de los maléolos O incapacidad para dar 4 pasos seguidos."),
            card(2, "¿Cuáles son los puntos óseos de las Reglas de Ottawa para solicitar radiografía de pie?", "Dolor en mediopié + dolor en la base del 5.º metatarsiano, en el hueso navicular O incapacidad para dar 4 pasos."),
            card(3, "¿Qué ligamento del tobillo se lesiona con mayor frecuencia en un esguince por inversión?", "El ligamento peroneoastragalino anterior (LPAA), seguido por el peroneocalcáneo (LPC)."),
            card(4, "¿Cómo define Danis-Weber los tipos A, B y C?", "A: infrasindesmal; B: transindesmal; C: suprasindesmal (siempre implica ruptura sindesmal)."),
            card(5, "¿Cuál es el mecanismo más frecuente en la clasificación de Lauge-Hansen y sus 4 estadios?", "Supinación-Rotación Externa (SER, 70–80 %): 1) AITFL, 2) peroné oblicuo Weber B, 3) posterior, 4) maléolo medial o deltoideo."),
            card(6, "¿Con qué rotación se toma una proyección de mortaja de tobillo?", "Con 15 a 20 grados de rotación interna de la pierna."),
            card(7, "¿Qué indica un espacio claro medial >4 mm en la proyección de mortaja?", "Desplazamiento lateral del astrágalo e incompetencia del ligamento deltoideo profundo (inestabilidad)."),
            card(8, "¿Qué es una fractura 'bimaleolar equivalente'?", "Fractura del maléolo lateral (Weber B/C) asociada a ruptura completa del ligamento deltoideo profundo."),
            card(9, "¿Cómo se distingue una Weber B estable (SER II) de una inestable (SER IV) cuando el espacio claro medial basal es normal?", "Mediante radiografía de estrés gravitacional (o en carga protegida) midiendo si el espacio claro medial se abre >4–5 mm."),
            card(10, "¿Cuál es la prioridad inmediata ante una luxofractura de tobillo con piel blanquecina sobre el maléolo medial?", "Reducción cerrada e inmovilización inmediata bajo analgesia antes de esperar radiografías para evitar necrosis cutánea."),
            card(11, "¿Cómo se verifica la estabilidad de la sindesmosis durante la cirugía de tobillo?", "Mediante la prueba intraoperatoria del gancho (Cotton) o de rotación externa bajo fluoroscopia."),
            card(12, "¿Qué es la fractura de Maisonneuve?", "Fractura proximal del peroné (Weber C) con ruptura extensa de la membrana interósea, sindesmosis y complejo medial."),
        ],
        "preguntas": [
            preg(1, "Un paciente de 34 años llega tras traumatismo en rotación externa con una luxofractura de tobillo en 45° de deformidad lateral y piel tensa y pálida sobre el maléolo medial. ¿Cuál es el primer paso en urgencias?", [
                ("Administrar analgesia/sedación y realizar reducción cerrada inmediata con férula antes de tomar radiografías", True, "Aliviar la tensión sobre la piel isquémica previene necrosis y conversión en fractura expuesta."),
                ("Enviar a tomografía computarizada antes de tocar el tobillo", False, "Retrasar la reducción con piel blanquecina provoca necrosis dérmica grave."),
                ("Colocar solo hielo y elevar la pierna sin reducir", False, "No libera la compresión ósea directa sobre la dermis."),
                ("Aplicar vendaje elástico compresivo sobre la deformidad", False, "Aumenta la isquemia cutánea."),
            ]),
            preg(2, "Un varón de 29 años sufre fractura transindesmal aislada del maléolo lateral (Weber B). En la mortaja inicial el espacio claro medial mide 3 mm, pero en la vista de estrés gravitacional se abre a 6.5 mm. ¿Qué conducta corresponde?", [
                ("Tratar como fractura inestable (bimaleolar equivalente / SER IV) con reducción anatómica y fijación interna", True, "La apertura >4–5 mm demuestra ruptura del deltoideo profundo e inestabilidad de la mortaja."),
                ("Manejar como esguince simple sin controles", False, "Conducirá a subluxación lateral del astrágalo y artrosis precoz."),
                ("Hacer resonancia magnética y esperar seis semanas", False, "La vista de estrés ya demostró inestabilidad mecánica."),
                ("Resecar el fragmento distal del peroné", False, "Destruiría la estabilidad lateral de la mortaja."),
            ]),
            preg(3, "Según las Reglas de Ottawa, ¿cuál de los siguientes pacientes requiere radiografía de pie?", [
                ("Paciente con dolor en mediopié y dolor puntual a la palpación de la base del quinto metatarsiano", True, "La base del 5.º metatarsiano y el navicular son los dos puntos óseos clave de Ottawa para pie."),
                ("Paciente que da 8 pasos sin dolor en maléolos, navicular ni base del 5.º metatarsiano", False, "No cumple criterios de Ottawa."),
                ("Paciente con hematoma solo sobre el ligamento peroneoastragalino anterior que camina bien", False, "Sugiere esguince lateral sin indicación radiográfica obligatoria."),
                ("Paciente con dolor crónico plantar de seis meses sin trauma", False, "Las reglas de Ottawa aplican a trauma agudo."),
            ]),
            preg(4, "¿Qué caracteriza a una fractura de tobillo Danis-Weber tipo C?", [
                ("Trazo peroneo proximal a la sindesmosis, asociado siempre a lesión sindesmal y de la membrana interósea", True, "Por definición, el trazo suprasindesmal implica disrupción de la sindesmosis."),
                ("Trazo transverso distal a la interlínea articular siempre estable", False, "Esa es la definición de Weber A."),
                ("Fractura exclusiva del calcáneo", False, "Weber clasifica fracturas maleolares del peroné."),
                ("Integridad garantizada del ligamento deltoideo", False, "Casi siempre hay lesión medial asociada."),
            ]),
            preg(5, "Durante una osteosíntesis de fractura Weber C de tobillo, tras fijar el peroné con placa realizas la prueba de Cotton con gancho y observas apertura de 5 mm entre tibia y peroné. ¿Qué debes hacer?", [
                ("Reducir anatómicamente el peroné en la incisura tibial y colocar fijación sindesmal (tornillo o botón-sutura)", True, "Dejar inestable la sindesmosis produce dolor crónico y artrosis tibioastragalina rápida."),
                ("Cerrar la herida porque la placa lateral sola basta", False, "La placa peronea sin fijación sindesmal no controla la diástasis."),
                ("Retirar la placa peronea", False, "Empeoraría la inestabilidad."),
                ("Colocar un tornillo en el escafoides tarsiano", False, "No guarda relación."),
            ]),
            preg(6, "¿Cuál es la secuencia correcta de estructuras lesionadas en el mecanismo Supinación-Rotación Externa (SER) de Lauge-Hansen?", [
                ("AITFL → peroné oblicuo (Weber B) → complejo posterior → maléolo medial o ligamento deltoideo", True, "Es el patrón más común de fracturas de tobillo (70–80 %) y progresa en sentido horario."),
                ("Maléolo medial → sindesmosis → peroné infrasindesmal → astrágalo", False, "No corresponde a la secuencia SER."),
                ("Ligamento deltoideo → peroné distal transverso → calcáneo", False, "Incorrecto."),
                ("Maléolo posterior → navicular → quinto metatarsiano", False, "Incorrecto."),
            ]),
            preg(7, "¿Cuál es el manejo más efectivo basado en evidencia para un esguince agudo lateral de tobillo sin fractura?", [
                ("Movilización funcional temprana con tobillera estabilizadora, carga progresiva y ejercicios de propiocepción", True, "Acelera el retorno funcional y previene inestabilidad crónica mejor que el yeso rígido prolongado."),
                ("Yeso suropedálico rígido durante seis semanas sin apoyar", False, "Aumenta rigidez, atrofia y retrasa la recuperación."),
                ("Reparación quirúrgica urgente del ligamento peroneoastragalino anterior", False, "Los esguinces agudos se tratan conservadoramente con excelentes resultados."),
                ("Infiltración inmediata con esteroides dentro del ligamento", False, "Debilita el colágeno y no está indicada."),
            ]),
            preg(8, "Un paciente sufre fractura Weber B aislada con prueba de estrés gravitacional negativa (espacio claro medial 2.8 mm, simétrico). ¿Cuál es el manejo de elección?", [
                ("Tratamiento conservador con bota ortopédica o férula funcional, carga progresiva según tolerancia y control radiográfico temprano", True, "Es una SER estadio II estable con deltoideo íntegro; consolida sin cirugía."),
                ("Osteosíntesis urgente con placa y tornillo sindesmal", False, "La cirugía innecesaria en fracturas estables añade riesgo sin mejorar resultados."),
                ("Artrodesis de tobillo", False, "Totalmente improcedente."),
                ("Tracción transcalcánea", False, "Sin indicación."),
            ]),
        ],
        "caso": {
            "titulo": "Fractura de peroné distal tras tropezón en escalón",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Una mujer de 41 años llega tras girar el tobillo bajando un escalón. La proyección de mortaja muestra fractura oblicua transindesmal del peroné (Weber B) con espacio claro medial de 3.2 mm. Presenta algo de dolor medial. ¿Cuál es el siguiente paso diagnóstico?",
                    "opciones": [
                        {"t": "Solicitar radiografía de estrés gravitacional (o en carga protegida) para evaluar la competencia del ligamento deltoideo profundo", "fb": "El dolor medial aislado no predice de forma fiable la ruptura profunda; la vista de estrés define estabilidad real.", "ir": "n1", "ok": True},
                        {"t": "Operarla de inmediato solo porque le duele al palpar el maléolo medial", "fb": "El dolor medial tiene muchos falsos positivos y llevaría a operar fracturas SER II estables.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "En la vista de estrés gravitacional el espacio claro medial permanece cerrado en 3.2 mm y la mortaja está completamente congruente. ¿Qué tratamiento indicas?",
                    "opciones": [
                        {"t": "Manejo conservador con bota funcional, carga progresiva a tolerancia y control radiográfico en 1–2 semanas", "fb": "Es una SER II estable; el tratamiento funcional ofrece resultados excelentes sin riesgos quirúrgicos.", "ir": "fin", "ok": True},
                        {"t": "Colocar placa lateral y dos tornillos sindesmales", "fb": "Sobretratamiento en una fractura comprobada como estable.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Separar objetivamente la Weber B estable de la bimaleolar equivalente evita tanto cirugías innecesarias como artrosis por subluxación no tratada.",
                },
            },
        },
        "guion": {
            "entrada": "El tobillo es la articulación que más veces verás en una guardia de traumatología. Hoy vamos a ordenar de manera cristalina cómo aplicar las reglas de Ottawa, cómo leer Weber y Lauge-Hansen sin enredarte, y cómo decidir con una simple vista de estrés si una fractura de peroné necesita bota o quirófano.",
            "puentes": [
                "Empecemos en el consultorio de urgencias: las reglas de Ottawa y el manejo funcional de los esguinces.",
                "Traduzcamos ahora Weber y Lauge-Hansen para entender qué ligamentos se rompieron detrás de cada fractura.",
                "Pasemos a la prueba que resuelve la duda más común del R1: medir la mortaja y detectar una bimaleolar equivalente.",
                "Cerremos con las urgencias de piel en luxofracturas, la reducción anatómica y la prueba intraoperatoria de la sindesmosis.",
            ],
            "cierre": "Llévate estas cuatro reglas de tobillo: Ottawa antes de radiografiar, estrés gravitacional en toda Weber B aislada, palpa siempre el peroné proximal y reduce de inmediato cualquier luxofractura con piel tensa.",
        },
    }

    # =========================================================================
    # TEMA 6.5: Trauma básico de pie (Calcáneo, astrágalo, Lisfranc, 5.º MTT)
    # =========================================================================
    t5 = {
        "esquema": 1,
        "slug": "inferior-pie",
        "titulo": "Trauma básico de pie",
        "anio": "R1",
        "bloque": 6,
        "numero": 5,
        "minutos": 22,
        "estado": "educativo",
        "aprobado": None,
        "guias": [
            {"nombre": "AO Surgery Reference — Foot: Calcaneus, Talus, Lisfranc & Metatarsals", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/foot"},
            {"nombre": "Hawkins LG. Fractures of the neck of the talus (JBJS)", "anio": 1970, "url": "https://pubmed.ncbi.nlm.nih.gov/5479485/"},
        ],
        "ilustracion": "El pie esconde lesiones de consecuencias devastadoras si no se buscan activamente: vigila la columna lumbar en calcáneo, la necrosis vascular en astrágalo, la equimosis plantar en Lisfranc y la zona de Jones en el quinto metatarsiano.",
        "preguntaInicial": "Un paciente cae de una escalera sobre los talones: ¿qué dos regiones fuera del pie debes explorar siempre y por qué una placa 'normal' de mediopié con equimosis plantar nunca se da de alta como esguince?",
        "repasoClase": [1, 3, 5, 7, 8],
        "resumen": {
            "intro": "Las fracturas y luxaciones del pie concentran algunos de los diagnósticos perdidos más costosos de la ortopedia. Desde una fractura de calcáneo que esconde una fractura vertebral hasta una lesión sutil de Lisfranc o una fractura de Jones que evoluciona a seudoartrosis, este cierre del bloque seis te da las claves diagnósticas y terapéuticas esenciales del R1.",
            "secciones": [
                {
                    "titulo": "Fracturas de calcáneo: ángulo de Böhler, columna y signo de la arruga",
                    "rotulos": ["Mecanismo axial y lesiones asociadas obligatorias", "Ángulo de Böhler y clasificación de Sanders en TC", "Por qué esperar el signo de la arruga antes de operar"],
                    "puntos": [
                        "El calcáneo es el hueso del tarso que se fractura con mayor frecuencia, casi siempre tras caída de altura sobre los talones o accidente vehicular. Hasta diez a quince por ciento de los pacientes presentan fractura vertebral asociada por compresión axial (especialmente en la unión toracolumbar) y diez por ciento tienen fractura bilateral de calcáneo o de pilón tibial: explora siempre la columna y el otro talón.",
                        "En la radiografía lateral mide el ángulo de Böhler (entre la tuberosidad posterior, el ápice de la carilla posterior y el proceso anterior), que normalmente mide veinte a cuarenta grados; su aplanamiento o inversión indica depresión de la carilla subtalar posterior. La tomografía en cortes coronales y axiales es obligatoria para planificar tratamiento usando la clasificación de Sanders (uno a cuatro según el número de fragmentos desplazados en la carilla posterior).",
                        "Dos urgencias inmediatas en calcáneo son el síndrome compartimental del pie y la fractura en pico de pato (avulsión de la tuberosidad por el tendón de Aquiles) que blanquea la piel posterior y exige reducción urgente para evitar necrosis cutánea. En las fracturas intraarticulares desplazadas programadas para abordaje lateral extenso, se eleva el pie con férula y se espera el 'signo de la arruga' cutánea (habitualmente siete a catorce días) para minimizar la dehiscencia de herida; los abordajes por seno del tarso reducen notablemente esta morbilidad.",
                    ],
                    "figura": fig("inf-nb3-calcaneo-bohler", "Corte anatómico lateral de fractura intraarticular de calcáneo mostrando la depresión de la carilla articular posterior y el aplanamiento del ángulo de Böhler respecto al contorno normal."),
                    "ejercicio": {
                        "pregunta": "Un albañil cae de tres metros sobre ambos pies y presenta fractura de calcáneo con ángulo de Böhler de 2° y dolor dorsal bajo. ¿Qué dos evaluaciones son obligatorias antes de fijar el plan definitivo?",
                        "respuesta": "Evaluar toda la columna toracolumbar (descartar fractura vertebral por carga axial) y el pie contralateral, además de solicitar TC de calcáneo (Sanders) y vigilar partes blandas y compartimentos del pie.",
                    },
                },
                {
                    "titulo": "Fracturas del cuello del astrágalo (Hawkins) y signo de Hawkins",
                    "rotulos": ["Irrigación retrógrada precaria", "Cuatro tipos de Hawkins y riesgo creciente de necrosis", "Signo de Hawkins: buena noticia en el seguimiento"],
                    "puntos": [
                        "El astrágalo carece de inserciones tendinosas y está cubierto en más de sesenta por ciento por cartílago articular. Su irrigación principal penetra por la cara inferior del cuello a través de la arteria del canal del tarso (rama de la tibial posterior) y fluye retrógradamente hacia el cuerpo. El mecanismo clásico es dorsiflexión forzada del pie contra el borde anterior de la tibia ('fractura del aviador').",
                        "La clasificación de Hawkins predice directamente el riesgo de osteonecrosis del cuerpo astragalino según las articulaciones subluxadas: tipo uno no desplazada (riesgo cero a quince por ciento); tipo dos con subluxación o luxación subtalar (veinte a cincuenta por ciento); tipo tres con luxación subtalar y tibioastragalina (ochenta a cien por ciento); y tipo cuatro (añadido por Canale) con luxación adicional astragaloescafoidea (casi cien por ciento).",
                        "Las luxaciones del astrágalo (Hawkins dos a cuatro) requieren reducción urgente para descomprimir la piel y vasos, seguida de reducción anatómica abierta y fijación estable. Entre las seis y ocho semanas postoperatorias busca el 'signo de Hawkins' en la AP de tobillo: una banda subcondral radiolúcida en la cúpula astragalina que indica reabsorción ósea activa y, por tanto, vascularización intacta (es un signo de BUEN pronóstico).",
                    ],
                    "figura": fig("inf-nb3-astragalo-vascular", "Fractura del cuello del astrágalo destacando el trayecto arterial retrógrado desde la arteria del canal del tarso hacia el cuerpo astragalino."),
                },
                {
                    "titulo": "Lesión de Lisfranc: el diagnóstico perdido que destruye el mediopié",
                    "rotulos": ["Anatomía de la clave de bóveda y ligamento de Lisfranc", "Equimosis plantar patognomónica y alineación radiográfica", "Radiografías en carga o TC cuando la placa inicial parece normal"],
                    "puntos": [
                        "El complejo tarsometatarsiano de Lisfranc estabiliza el arco del mediopié: la base del segundo metatarsiano encaja como piedra angular entre las cuñas y el ligamento oblicuo de Lisfranc une la cara plantar de la primera cuña con la base del segundo metatarsiano (no existe ligamento intermetatarsiano entre el primero y el segundo). Hasta veinte por ciento de las lesiones de Lisfranc se pasan por alto en urgencias.",
                        "La presencia de equimosis en el arco plantar tras un trauma de mediopié es altamente sugestiva de lesión de Lisfranc hasta demostrar lo contrario. En las radiografías de pie (AP, oblicua a treinta grados y lateral) comprueba tres alineaciones estrictas: en la AP, el borde medial del segundo metatarsiano debe alinearse con el borde medial de la segunda cuña; en la oblicua, el borde medial del cuarto metatarsiano debe alinearse con el borde medial del cuboides; y busca el 'signo de la mancha' (fleck sign), un pequeño fragmento avulsivo en el primer espacio intermetatarsiano.",
                        "Las lesiones puramente ligamentarias pueden verse completamente normales en una placa sin carga. Ante dolor persistente de mediopié o equimosis plantar con radiografías normales, solicita radiografías bilaterales en carga (si tolera) o resonancia/TC: cualquier diástasis mayor de dos milímetros o subluxación requiere reducción anatómica y fijación interna (o artrodesis primaria en lesiones ligamentarias severas) para evitar pie plano doloroso y artrosis incapacitante.",
                    ],
                    "figura": fig("inf-nb3-lisfranc", "Vista dorsal del mediopié con fractura-luxación de Lisfranc: ruptura del ligamento oblicuo entre la primera cuña y la base del segundo metatarsiano con divergencia lateral de los metatarsianos."),
                    "ejercicio": {
                        "pregunta": "Un futbolista gira el pie plantado y llega con edema en mediopié y equimosis plantar; en la AP sin carga ves un pequeño fragmento óseo entre la base del primero y segundo metatarsianos (fleck sign). ¿Qué significa ese hallazgo?",
                        "respuesta": "El fleck sign representa la avulsión del ligamento de Lisfranc y es virtualmente patognomónico de disrupción del complejo tarsometatarsiano, que requiere estudio con TC y estabilización quirúrgica anatómica.",
                    },
                },
                {
                    "titulo": "Fracturas de la base del quinto metatarsiano: tres zonas distintas",
                    "rotulos": ["Zona uno: avulsión de la tuberosidad (pseudo-Jones)", "Zona dos: fractura de Jones en zona vascular crítica", "Zona tres: fractura diafisaria por estrés"],
                    "puntos": [
                        "Las fracturas proximales del quinto metatarsiano se dividen en tres zonas de Lawrence y Botte con biología y pronóstico completamente distintos. Confundir una zona uno con una zona dos lleva a tratar mal una fractura con alto riesgo de seudoartrosis.",
                        "La zona uno es la avulsión de la tuberosidad (inserción de la fascia plantar lateral y el peroneo corto), representa más de noventa por ciento de los casos, ocurre en hueso esponjoso bien irrigado y consolida casi siempre con manejo funcional en zapato de suela rígida o bota con carga inmediata según tolerancia.",
                        "La zona dos es la verdadera fractura de Jones: atraviesa la unión metafisodiafisaria entrando en la articulación intermetatarsiana entre el cuarto y quinto metatarsianos, justo en una zona divisoria vascular (watershed) con riego pobre. Presenta tasas de seudoartrosis de hasta veinte a treinta por ciento con yeso, por lo que exige descarga estricta por seis a ocho semanas o fijación con tornillo intramedular en atletas y pacientes activos. La zona tres es distal a la articulación intermetatarsiana, suele ser una fractura por estrés en deportistas y también suele fijarse con tornillo intramedular.",
                    ],
                    "figura": fig("inf-nb3-quinto-mtt", "Base del quinto metatarsiano mostrando la diferenciación anatómica entre la avulsión de tuberosidad (zona uno), la fractura de Jones en la unión metafisodiafisaria hipovascular (zona dos) y la zona diafisaria proximal por estrés (zona tres)."),
                },
            ],
            "perlas": [
                "Caída sobre talones con fractura de calcáneo = explora columna toracolumbar y talón contralateral, mide Böhler (20–40°) y espera el signo de la arruga antes de un abordaje extenso.",
                "En fractura del cuello del astrágalo, el signo de Hawkins a las 6–8 semanas es de BUEN pronóstico (indica hueso vivo y vascularizado).",
                "Equimosis plantar tras trauma de mediopié = lesión de Lisfranc hasta probar lo contrario; revisa el alineamiento del 2.º metatarsiano con la 2.ª cuña y busca el fleck sign.",
                "Distingue siempre zona 1 del 5.º metatarsiano (avulsión, carga inmediata en suela rígida) de zona 2 (Jones hipovascular, descarga estricta o tornillo intramedular).",
            ],
        },
        "tarjetas": [
            card(1, "¿Cuál es el rango normal del ángulo de Böhler en la lateral del calcáneo?", "Entre 20° y 40°; su disminución indica colapso de la carilla subtalar posterior."),
            card(2, "¿Qué lesiones asociadas debes descartar siempre en una fractura de calcáneo por caída de altura?", "Fractura vertebral toracolumbar (10–15 %) y fractura contralateral de calcáneo (10 %)."),
            card(3, "¿Qué fractura de calcáneo constituye una urgencia cutánea inmediata?", "La fractura en pico de pato (avulsión de tuberosidad por el tendón de Aquiles) por riesgo de necrosis de la piel posterior."),
            card(4, "¿Qué indica el 'signo de la arruga' en fracturas de calcáneo?", "Resolución suficiente del edema agudo que permite realizar un abordaje lateral con menor riesgo de dehiscencia."),
            card(5, "¿Qué predice la clasificación de Hawkins en fracturas del cuello del astrágalo?", "El riesgo de necrosis avascular del cuerpo astragalino según las articulaciones subluxadas (I <15 %, II 20–50 %, III 80–100 %, IV ~100 %)."),
            card(6, "¿Qué significa observar el signo de Hawkins (banda radiolúcida subcondral) a las 6–8 semanas de una fractura de astrágalo?", "Es un signo de BUEN pronóstico: indica reabsorción ósea por vascularización conservada y descarta necrosis avascular extensa."),
            card(7, "¿Qué signo clínico en urgencias alerta fuertemente de una lesión de Lisfranc?", "La equimosis plantar en el arco del mediopié."),
            card(8, "¿Qué alineación radiográfica clave debes revisar en la AP de pie para descartar Lisfranc?", "El borde medial de la base del 2.º metatarsiano debe alinearse continuamente con el borde medial de la 2.ª cuña."),
            card(9, "¿Qué es el 'fleck sign' en una radiografía de pie?", "Pequeño fragmento óseo avulsivo en el espacio entre 1.º y 2.º metatarsianos por arrancamiento del ligamento de Lisfranc."),
            card(10, "¿Cómo se trata una fractura zona 1 (avulsión de tuberosidad) de la base del quinto metatarsiano?", "Manejo conservador funcional con zapato de suela rígida o bota y carga a tolerancia."),
            card(11, "¿Por qué la verdadera fractura de Jones (zona 2 del 5.º MTT) tiene alto riesgo de seudoartrosis?", "Ocurre en la unión metafisodiafisaria (articulación 4.º–5.º MTT), una zona divisoria hipovascular (watershed)."),
            card(12, "¿Qué tratamiento se recomienda para una fractura de Jones en un deportista activo?", "Fijación quirúrgica con tornillo intramedular canulado (o descarga estricta 6–8 semanas en pacientes de baja demanda)."),
        ],
        "preguntas": [
            preg(1, "Un trabajador cae de cuatro metros sobre los talones y presenta fractura intraarticular desplazada de calcáneo con ángulo de Böhler de 4°. ¿Qué otra estructura debes evaluar sistemáticamente en urgencias?", [
                ("La columna vertebral toracolumbar y el calcáneo contralateral", True, "Las fracturas vertebrales por compresión axial ocurren en 10–15 % y las bilaterales de calcáneo en 10 %."),
                ("Exclusivamente la muñeca izquierda", False, "Aunque se explora todo en trauma, la asociación clásica axial es columna lumbar y talón contralateral."),
                ("Solo la articulación acromioclavicular", False, "No es la asociación clásica."),
                ("Ninguna, las fracturas de calcáneo son siempre aisladas", False, "Error peligroso en traumas de caída de altura."),
            ]),
            preg(2, "Un paciente llega con avulsión desplazada de la tuberosidad posterior del calcáneo ('pico de pato') que tensa y blanquea intensamente la piel sobre el tendón de Aquiles. ¿Cuál es la conducta inmediata?", [
                ("Reducción y fijación urgente en quirófano para evitar necrosis cutánea posterior de espesor total", True, "A diferencia de las fracturas intraarticulares estándar donde se espera el signo de la arruga, el pico de pato con piel isquémica es urgencia quirúrgica inmediata."),
                ("Esperar catorce días hasta que aparezca el signo de la arruga", False, "La piel posterior se necrosará en horas exponiendo el tendón de Aquiles."),
                ("Colocar zapato de suela rígida y deambulación libre", False, "Empeoraría la tracción del Aquiles y la necrosis."),
                ("Aplicar compresas calientes", False, "Acelera el daño cutáneo isquémico."),
            ]),
            preg(3, "A las siete semanas de operar una fractura Hawkins tipo II del cuello del astrágalo, observas una fina línea radiolúcida subcondral en la cúpula astragalina en la AP de tobillo (signo de Hawkins). ¿Qué le explicas al paciente?", [
                ("Que es un signo favorable de hueso vivo y vascularizado con bajo riesgo de colapso por necrosis avascular", True, "La osteoporosis por desuso solo ocurre cuando llega flujo sanguíneo para activar osteoclastos."),
                ("Que confirma necrosis avascular completa y requiere artrodesis inmediata", False, "La necrosis produce esclerosis densa, no radiolucidez subcondral."),
                ("Que el tornillo se infectó", False, "El signo de Hawkins es un hallazgo biológico favorable, no infeccioso."),
                ("Que tiene una nueva fractura del pilón tibial", False, "Aparece en la cúpula del astrágalo."),
            ]),
            preg(4, "Una jugadora de futbol sufre torsión axial del mediopié. Tiene edema dorsal y una equimosis marcada en la planta del pie. La radiografía AP sin carga parece normal. ¿Qué conducta evita un diagnóstico perdido catastrófico?", [
                ("No dar de alta como esguince simple: inmovilizar en descarga y solicitar radiografías bilaterales en carga (si tolera) o TC/RM de mediopié para descartar lesión de Lisfranc", True, "La equimosis plantar obliga a descartar Lisfranc; las lesiones ligamentarias suelen revelarse solo en carga o en RM/TC."),
                ("Dar alta con vendaje elástico y retorno deportivo en una semana", False, "Es la vía clásica hacia una lesión de Lisfranc perdida con pie plano artrósico."),
                ("Indicar infiltración con corticoide plantar", False, "Contraindicado."),
                ("Tomar únicamente una lateral de rodilla", False, "No evalúa el mediopié."),
            ]),
            preg(5, "En la proyección oblicua a 30° de un pie sano, ¿qué relación ósea debe alinearse continuamente para descartar subluxación lateral de Lisfranc?", [
                ("El borde medial de la base del cuarto metatarsiano con el borde medial del hueso cuboides", True, "Junto con el alineamiento del borde medial del 2.º MTT con la 2.ª cuña en la AP, son las dos referencias esenciales."),
                ("El primer metatarsiano con el calcáneo", False, "No articulan entre sí."),
                ("El quinto metatarsiano con el astrágalo", False, "No articulan entre sí."),
                ("La falange distal del hallux con el maléolo medial", False, "Sin relación."),
            ]),
            preg(6, "Un paciente sufre torcedura por inversión del pie y presenta fractura extraarticular de la punta de la tuberosidad del quinto metatarsiano (zona 1). ¿Cuál es el tratamiento de primera elección?", [
                ("Zapato de suela rígida o bota funcional con carga progresiva según dolor", True, "Las fracturas de zona 1 están bien vascularizadas y consolidan con manejo funcional en >95 %."),
                ("Tornillo intramedular urgente en todos los casos", False, "Reservado para zona 2/3 o avulsiones intraarticulares muy desplazadas."),
                ("Yeso sin apoyo por doce semanas", False, "Sobretratamiento innecesario para zona 1."),
                ("Resección de la base del quinto metatarsiano", False, "Improcedente."),
            ]),
            preg(7, "Un basquetbolista universitario presenta fractura transversa de la base del quinto metatarsiano exactamente a nivel de la articulación intermetatarsiana 4.º–5.º (zona 2, fractura de Jones). ¿Por qué suele recomendarse fijación con tornillo intramedular?", [
                ("Porque es una zona divisoria hipovascular con alta tasa de seudoartrosis y refractura con yeso; el tornillo acelera la unión y el retorno seguro", True, "La zona 2 (Jones) tiene irrigación precaria y hasta 20–30 % de falla con tratamiento conservador en deportistas."),
                ("Porque es imposible que consolide cualquier fractura del pie sin cirugía", False, "Zona 1 consolida muy bien sin cirugía."),
                ("Porque la zona 2 siempre compromete el tendón de Aquiles", False, "El Aquiles se inserta en el calcáneo."),
                ("Porque los atletas no pueden usar muletas", False, "La razón central es biológica (hipovascularidad) y tasa de refractura."),
            ]),
            preg(8, "¿Qué grado de la clasificación de Hawkins en el cuello del astrágalo presenta luxación simultánea de las articulaciones subtalar y tibioastragalina con 80–100 % de riesgo de osteonecrosis?", [
                ("Hawkins tipo III", True, "El tipo III luxa el cuerpo astragalino fuera de la mortaja y la subtalar; el tipo IV añade además la articulación astragaloescafoidea."),
                ("Hawkins tipo I", False, "El tipo I no está desplazado (<15 % de necrosis)."),
                ("Hawkins tipo II", False, "El tipo II luxa solo la subtalar (20–50 % de necrosis)."),
                ("Sanders tipo I", False, "Sanders clasifica calcáneo, no astrágalo."),
            ]),
        ],
        "caso": {
            "titulo": "Esguince de mediopié con moretón en la planta",
            "inicio": "n0",
            "nodos": {
                "n0": {
                    "texto": "Un corredor de 33 años pisa un bache con el antepié en flexión plantar. Llega con dolor intenso en el dorso del mediopié y equimosis visible en el arco plantar. La AP sin carga muestra duda mínima entre el 1.º y 2.º metatarsiano. ¿Cuál es tu decisión?",
                    "opciones": [
                        {"t": "Sospechar lesión de Lisfranc, no dar de alta como esguince y solicitar radiografías bilaterales en carga o TC de pie", "fb": "La equimosis plantar tras trauma de mediopié es señal de alerta máxima de Lisfranc; una placa sin carga pasa por alto hasta 20 %.", "ir": "n1", "ok": True},
                        {"t": "Colocar vendaje elástico e indicar trote suave en diez días", "fb": "Una lesión de Lisfranc no tratada evoluciona a colapso del arco y artrosis grave.", "ir": "n1", "ok": False},
                    ],
                },
                "n1": {
                    "texto": "La TC confirma avulsión del ligamento de Lisfranc (fleck sign) y diástasis de 3.5 mm entre primera cuña y segundo metatarsiano. ¿Cuál es el objetivo terapéutico?",
                    "opciones": [
                        {"t": "Reducción anatómica exacta y estabilización quirúrgica del complejo tarsometatarsiano", "fb": "Una diástasis >2 mm requiere reducción anatómica para preservar el arco longitudinal y prevenir artrosis.", "ir": "fin", "ok": True},
                        {"t": "Manejo con zapato de suela rígida porque solo mide 3.5 mm", "fb": "El límite de tolerancia en Lisfranc es <2 mm.", "ir": "fin", "ok": False},
                    ],
                },
                "fin": {
                    "fin": True,
                    "texto": "Reconocer la equimosis plantar, revisar el alineamiento del segundo metatarsiano y actuar sobre una diástasis >2 mm salva la función del pie a largo plazo.",
                },
            },
        },
        "guion": {
            "entrada": "El pie guarda algunas de las trampas diagnósticas más famosas de toda la traumatología. Desde un calcáneo que oculta una fractura de columna hasta una equimosis plantar que avisa de una lesión de Lisfranc invisible en la primera placa, hoy vamos a cerrar el bloque de miembro inferior con ojo clínico afilado.",
            "puentes": [
                "Empecemos por el calcáneo: el ángulo de Böhler, la columna toracolumbar y cuándo esperar el signo de la arruga.",
                "Pasemos al cuello del astrágalo para dominar la clasificación de Hawkins y entender por qué el signo de Hawkins es una gran noticia.",
                "Revisemos la lesión que más se escapa en urgencias: el complejo de Lisfranc y sus líneas radiográficas exactas.",
                "Cerremos separando claramente las tres zonas del quinto metatarsiano para nunca confundir una avulsión benigna con una fractura de Jones.",
            ],
            "cierre": "Grábate estas cuatro alarmas del pie: calcáneo revisa columna, astrágalo cuida la irrigación, equimosis plantar descarta Lisfranc y quinto metatarsiano distingue siempre zona uno de zona dos de Jones.",
        },
    }

    lessons = [t1, t2, t3, t4, t5]
    for t in lessons:
        write_poster(t["slug"], t["titulo"], t["bloque"], t["numero"], t["ilustracion"])

    dst = GALERIA / "tyo-r1-b6.json"
    dst.write_bytes((json.dumps(lessons, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    tyo_path = GALERIA / "tyo.json"
    tyo = json.loads(tyo_path.read_text(encoding="utf-8"))
    if tyo[5].get("lote") != "tyo-r1-b6":
        tyo[5]["lote"] = "tyo-r1-b6"
        tyo_path.write_bytes((json.dumps(tyo, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    print(f"OK: {dst.name} generado con 5 temas + 5 pósteres SVG y lote registrado en tyo.json.")
    return lessons


if __name__ == "__main__":
    build_b6()
