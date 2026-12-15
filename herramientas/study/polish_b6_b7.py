"""Añade una sección práctica de cierre (checklist de guardia y errores de R1) a los temas
de B6 y B7 que quedaron entre 1,550 y 1,700 palabras para superar >=1,800 palabras reales.
"""
from __future__ import annotations

import json
import pathlib

GALERIA = pathlib.Path(__file__).resolve().parents[2] / "apps" / "study" / "galeria"


def fig(archivo: str, descripcion: str) -> dict:
    return {"archivo": archivo, "formato": "png", "descripcion": descripcion}


def apply() -> None:
    # --- B6 (tibia-perone y tobillo) ---
    b6_path = GALERIA / "tyo-r1-b6.json"
    b6 = json.loads(b6_path.read_text(encoding="utf-8"))
    b6_add = {
        "inferior-tibia-perone": (
            {
                "titulo": "Checklist de guardia en fracturas de tibia y errores frecuentes del R1",
                "rotulos": ["Antes de colocar la férula inicial", "Vigilancia horaria en las primeras 48 horas", "Errores clásicos que debes evitar en pase de visita"],
                "puntos": [
                    "Al recibir cualquier fractura de diáfisis tibial en urgencias, recorre siempre una lista ordenada en cinco minutos: revisa toda la circunferencia cutánea buscando heridas puntiformes ocultas en cara posterior que conviertan la lesión en fractura expuesta, documenta pulsos pedio y tibial posterior más dorsiflexión del hallux y sensibilidad del primer espacio interdigital, descarta dolor en rodilla y tobillo solicitando placas completas de ambas articulaciones y aplica férula suropedálica o inguinopédica acolchada con tobillo neutro a noventa grados.",
                    "Durante las primeras cuarenta y ocho horas hospitalarias —el periodo de máximo riesgo de síndrome compartimental— evita bloqueos regionales densos o bombas de analgesia epidural continua que enmascaren el dolor isquémico en pacientes de alto riesgo, y realiza exploraciones clínicas documentadas cada dos horas evaluando dolor basal, dolor al estiramiento pasivo de los dedos y tensión del compartimento anterior y posterior profundo.",
                    "Evita cuatro errores frecuentes del primer año: asumir que una fractura abierta no hace síndrome compartimental, ignorar una fractura espiroidea distal sin revisar el maléolo posterior, incidir directamente sobre flictenas hemorrágicas activas o aceptar una alineación fuera de la regla cinco diez uno confiando en que el adulto remodelará el hueso.",
                ],
                "figura": fig("inf-nb3-tibia-clavo", "Síntesis visual del cuidado integral en diáfisis tibial: control de partes blandas, vigilancia de compartimentos y alineación anatómica estable."),
            },
            "Para terminar tibia y peroné, repasemos un checklist rápido de guardia y los errores clásicos que debes evitar desde tu primer turno.",
        ),
        "inferior-tobillo": (
            {
                "titulo": "Checklist de guardia en trauma de tobillo y errores frecuentes del R1",
                "rotulos": ["Los cinco puntos de exploración que nunca debes saltar", "Evaluación de calidad de la radiografía de mortaja", "Errores de yeso y seguimiento que arruinan un tobillo"],
                "puntos": [
                    "Antes de decidir el destino de cualquier paciente con traumatismo de tobillo, palpa cinco estructuras en orden fijo: el borde posterior de ambos maléolos, la base del quinto metatarsiano, el hueso navicular, la sindesmosis anterior y la cabeza del peroné proximal para descartar Maisonneuve, además de verificar el pulso pedio, la integridad cutánea medial y el tendón de Aquiles.",
                    "Al revisar la proyección de mortaja comprueba tres detalles técnicos antes de medir: que exista superposición tibioperonea adecuada sin rotación excesiva, que la interlínea articular superior y medial sea paralela y simétrica alrededor de la cúpula astragalina, y que el espacio claro medial no supere cuatro milímetros ni el espacio claro superior.",
                    "Evita tres errores recurrentes en urgencias: dejar una luxofractura con piel blanquecina esperando placas en lugar de reducirla inmediatamente, dar de alta una fractura Weber B aparentemente aislada sin radiografía de estrés gravitacional o en carga protegida, y moldear una férula dejando el pie en equino o comprimiendo el talón sin suficiente algodón.",
                ],
                "figura": fig("inf-nb3-tobillo-orif", "Checklist final de tobillo combinando evaluación clínica, congruencia de la mortaja y reducción anatómica libre de diástasis."),
            },
            "Cerremos tobillo con un checklist rápido de urgencias y los tres errores que nunca volverás a cometer en guardia.",
        ),
    }
    for t in b6:
        if t["slug"] in b6_add:
            sec, bridge = b6_add[t["slug"]]
            t["resumen"]["secciones"].append(sec)
            t["guion"]["puentes"].append(bridge)
    b6_path.write_bytes((json.dumps(b6, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    # --- B7 (los 5 temas) ---
    b7_path = GALERIA / "tyo-r1-b7.json"
    b7 = json.loads(b7_path.read_text(encoding="utf-8"))
    b7_add = {
        "infecciones-artritis-osteomielitis": (
            {
                "titulo": "Checklist de urgencias en sospecha de infección osteoarticular",
                "rotulos": ["Secuencia cronológica en la primera hora", "Datos obligatorios en la solicitud de laboratorio", "Criterios clínicos de buena evolución postoperatoria"],
                "puntos": [
                    "Cuando sospeches una artritis séptica u osteomielitis aguda en guardia, ejecuta siempre la misma secuencia ordenada: evaluación hemodinámica inicial, toma de biometría hemática con PCR, VSG y dos pares de hemocultivos, artrocentesis diagnóstica estéril (guiada por ultrasonido si es cadera) ANTES de la primera dosis antimicrobiana salvo choque séptico inminente, inicio inmediato del antibiótico IV empírico tras la punción y notificación urgente a quirófano.",
                    "Asegúrate personalmente de que el líquido sinovial no se quede coagulado en el escritorio: envía el tubo con EDTA para conteo celular y diferencial, un tubo estéril para Gram y cristales con luz polarizada e inocula frascos de hemocultivo para elevar la sensibilidad frente a microorganismos exigentes como Kingella kingae.",
                    "Después del lavado articular o desbridamiento óseo, vigila cada veinticuatro a cuarenta y ocho horas la curva térmica, el dolor a la movilización pasiva y el descenso progresivo de la PCR: una PCR que no baja tras setenta y dos horas de drenaje y antibiótico obliga a buscar abscesos residuales, osteomielitis contigua o resistencia bacteriana.",
                ],
                "figura": fig("infec-nb3-artritis-septica", "Resumen operativo de la primera hora en artritis séptica: punción diagnóstica temprana, cultivos completos y lavado quirúrgico oportuno."),
            },
            "Cerremos con un checklist práctico de la primera hora en urgencias para no olvidar ningún paso frente a una articulación séptica.",
        ),
        "infecciones-tejidos-blandos-mano": (
            {
                "titulo": "Checklist de guardia ante infecciones graves de extremidades y mano",
                "rotulos": ["Tres preguntas que separan urgencia quirúrgica de manejo ambulatorio", "Qué preparar mientras se abre el quirófano", "Errores clásicos que cuestan extremidades"],
                "puntos": [
                    "Frente a cualquier extremidad roja o mano inflamada en urgencias, responde siempre tres preguntas antes de escribir una receta: ¿el dolor es desproporcionado al aspecto de la piel o rebasa el eritema?, ¿existen signos de compromiso profundo como los cuatro signos de Kanavel, absceso palmar o toxicidad sistémica?, y ¿hubo mecanismo de alto riesgo como mordida humana, mordida de gato o inyección a alta presión?",
                    "Si sospechas fascitis necrotizante o infección grave con sepsis, no pierdas minutos preciosos pidiendo resonancias ni esperando laboratorios completos: coloca dos vías gruesas, inicia líquidos y triple terapia antibiótica IV con clindamicina, toma hemocultivos, marca el borde del eritema con hora y avisa personalmente al cirujano de guardia y a anestesia.",
                    "Evita cuatro errores graves del primer año: cerrar una herida por mordida humana o animal en urgencias, recetar cefalexina sola para mordidas sin cubrir Pasteurella ni Eikenella, confiar en un puntaje LRINEC bajo frente a clínica florida de fascitis, o diferir el drenaje de una tenosinovitis flexora purulenta hasta el turno siguiente.",
                ],
                "figura": fig("infec-nb3-fascitis", "Síntesis visual de las señales de alarma profundas que distinguen una celulitis benigna de una urgencia quirúrgica vital."),
            },
            "Terminemos este tema con un checklist directo de guardia para separar en minutos una infección ambulatoria de una emergencia quirúrgica.",
        ),
        "procedimientos-consultorio-quirofano-r1": (
            {
                "titulo": "Checklist de preparación de procedimientos del R1 y prevención de complicaciones",
                "rotulos": ["Antes de tocar la piel: consentimiento, lateralidad y alergias", "Control de complicaciones inmediatas tras infiltración o punción", "Documentación exacta del procedimiento en el expediente"],
                "puntos": [
                    "Incluso en un procedimiento breve de consultorio o urgencias como una artrocentesis, un bloqueo digital o un drenaje subungueal, aplica una minipausa de seguridad: verifica nombre completo, lateralidad exacta, alergia a lidocaína o clorhexidina, uso de anticoagulantes y obtén consentimiento informado explicando el objetivo, posibles molestias y signos de infección posterior.",
                    "Mantén siempre al paciente en decúbito supino o semisentado durante punciones e infiltraciones para evitar caídas por síncope vasovagal, vigila durante diez a quince minutos tras el procedimiento y entrega indicaciones claras sobre signos de alarma (enrojecimiento creciente, fiebre, empeoramiento progresivo del dolor después de cuarenta y ocho horas o adormecimiento persistente).",
                    "Al finalizar, redacta una nota de procedimiento concisa que incluya indicación, sitio y vía de acceso, técnica de antisepsia, anestésico y volumen usado, características macroscópicas del líquido obtenido, muestras enviadas a laboratorio, tolerancia del paciente y estado neurovascular distal posterior.",
                ],
                "figura": fig("proc-nb3-infiltracion-hombro", "Ejecución sistemática y segura de procedimientos del R1 integrando referencias anatómicas, antisepsia y registro clínico completo."),
            },
            "Cerremos con un checklist breve para que cada procedimiento que realices en consultorio o urgencias sea seguro y quede perfectamente documentado.",
        ),
        "asepsia-torniquete-cirugia-segura": (
            {
                "titulo": "Checklist completo del R1 en sala de operaciones: de la entrada a la salida",
                "rotulos": ["Antes de vestir al paciente: diez minutos que evitan desastres", "Durante la cirugía: vigilancia del tiempo, temperatura y guantes", "Al cierre: conteo, pulsos y entrega clara a recuperación"],
                "puntos": [
                    "El R1 más valioso en quirófano anticipa los problemas antes del primer corte: comprueba que la marca quirúrgica sea visible, que las radiografías correctas estén desplegadas en el monitor, que los implantes y cajas de rescate estén en sala, que el torniquete tenga protección lisa y barrera impermeable distal, que el antibiótico profiláctico ya haya pasado y que el arco en C obtenga proyecciones limpias.",
                    "Durante el procedimiento lleva control mental y verbal de cuatro relojes de seguridad: el tiempo acumulado de torniquete (avisando al cirujano a los noventa minutos y sin exceder ciento veinte), la hora de redosificación antibiótica a las cuatro horas, el cambio periódico de guantes externos si se perforan o tras noventa minutos, y la temperatura corporal del paciente para prevenir hipotermia.",
                    "Antes de salir de sala participa activamente en la fase de Salida de la OMS: confirma conteo completo de gasas e instrumental, verifica etiquetado de cultivos, desinfla el torniquete comprobando llenado capilar y pulsos distales bajo el vendaje, y redacta órdenes postoperatorias claras sobre analgesia, tromboprofilaxis, carga permitida y vigilancia neurovascular.",
                ],
                "figura": fig("asepsia-nb3-campo-esteril", "Flujo ordenado del residente de primer año en quirófano uniendo asepsia, control de tiempos de seguridad y verificación OMS."),
            },
            "Por último, juntemos todo en un checklist real del R1 desde que el paciente entra a quirófano hasta que sale a recuperación.",
        ),
        "bioetica-consentimiento-mbe": (
            {
                "titulo": "Aplicación práctica diaria: de la sesión bibliográfica a la cama del paciente",
                "rotulos": ["Lista de cinco preguntas para leer cualquier artículo en diez minutos", "Toma de decisiones compartida en consulta ortopédica", "Equilibrio ético entre innovación y seguridad del paciente"],
                "puntos": [
                    "No necesitas ser bioestadístico para leer críticamente un artículo ortopédico en diez minutos. Haz siempre cinco preguntas directas: ¿cuál es exactamente la pregunta PICO?, ¿el diseño minimiza sesgos mediante aleatorización y seguimiento mayor de ochenta por ciento?, ¿el desenlace principal importa realmente al paciente (dolor, función, reoperación) o es solo un número radiográfico?, ¿la diferencia supera la MCID y cuál es el NNT?, y ¿existen conflictos de interés comerciales declarados?",
                    "En la consulta y en urgencias, practica la toma de decisiones compartida: combina esa evidencia con las metas concretas del paciente (no busca lo mismo un adulto mayor independiente en casa que un trabajador manual o un deportista), explica opciones en lenguaje sencillo sin tecnicismos intimidantes y confirma comprensión pidiendo al paciente que repita el plan con sus propias palabras.",
                    "Al concluir tu primer año de residencia, recuerda que la verdadera maestría quirúrgica no consiste en operar todos los trazos ni en adoptar primero cada implante nuevo, sino en saber cuándo operar, cuándo observar, cómo documentar con rigor y cómo tratar a cada persona con dignidad y ciencia.",
                ],
                "figura": fig("bioetica-nb3-piramide-mbe", "Puente práctico entre la pirámide de evidencia científica, la lectura crítica rápida y la toma de decisiones compartida con cada paciente."),
            },
            "Cerremos todo el año de R1 viendo cómo unir en diez minutos la lectura crítica de un artículo con la toma de decisiones compartida frente al paciente.",
        ),
    }
    for t in b7:
        if t["slug"] in b7_add:
            sec, bridge = b7_add[t["slug"]]
            t["resumen"]["secciones"].append(sec)
            t["guion"]["puentes"].append(bridge)
    b7_path.write_bytes((json.dumps(b7, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print("OK: B6 y B7 pulidos por encima de 1,800 palabras.")


if __name__ == "__main__":
    apply()
