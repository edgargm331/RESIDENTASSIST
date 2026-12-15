"""Enriquece los 5 temas de TyO R2 Bloque 1 a >=1,800 palabras reales
con secciones quirúrgicas, rehabilitación y errores críticos de R2.
"""
from __future__ import annotations

import json
import pathlib

GALERIA = pathlib.Path(__file__).resolve().parents[2] / "apps" / "study" / "galeria"


def fig(archivo: str, descripcion: str, fmt: str = "png") -> dict:
    d = {"archivo": archivo, "descripcion": descripcion}
    if fmt != "svg":
        d["formato"] = fmt
    return d


def enrich() -> None:
    path = GALERIA / "tyo-r2-b1.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    add = {
        "r2-sup-humero-escapula": (
            [
                {
                    "titulo": "Luxofracturas de hombro, luxación posterior inveterada y fracturas de coracoides/acromion",
                    "rotulos": ["Luxofractura anterior y riesgo neurovascular axilar", "Luxación posterior bloqueada con lesión de Hill-Sachs invertida", "Fracturas de coracoides y acromion en el anillo SSSC"],
                    "puntos": [
                        "Una luxofractura anterior del húmero proximal en cuatro partes exige exploración inmediata del plexo braquial y la arteria axilar; intentar manipulaciones cerradas vigorosas en urgencias suele fracasar y puede agravar la avulsión vascular o desplazar la cabeza hacia la axila. Se programa reducción abierta urgente con preparación simultánea de osteosíntesis y prótesis según la edad y viabilidad.",
                        "En la luxación posterior inveterada o fractura-luxación posterior (típica tras convulsiones o descarga eléctrica), el defecto por impactación anterior de la cabeza humeral ('Hill-Sachs invertido') determina la reconstrucción: si afecta menos de veinticinco por ciento se reduce estable; entre veinticinco y cincuenta por ciento se realiza transferencia del troquín con el subescapular (procedimiento de McLaughlin modificado por Neer) o aloinjerto osteocondral; y por encima de cuarenta y cinco a cincuenta por ciento en mayores se indica artroplastia.",
                        "Las fracturas aisladas del acromion o de la apófisis coracoides suelen manejarse sin cirugía, salvo cuando existe desplazamiento hacia el espacio subacromial que limita la elevación, seudoartrosis dolorosa o cuando forman parte de una doble disrupción del complejo suspensorio superior del hombro (p. ej. coracoides + clavícula distal).",
                    ],
                    "figura": fig("r2-sup-nb3-hombro-placa", "Planificación comparativa entre preservación con placa bloqueada y reemplazo protésico en luxofracturas complejas del hombro."),
                },
                {
                    "titulo": "Checklist perioperatorio y manejo de complicaciones en hombro complejo",
                    "rotulos": ["Posición en silla de playa y acceso libre de arco en C", "Detección precoz de osteonecrosis y muesca escapular (notching)", "Errores críticos del R2 en cirugía de hombro"],
                    "puntos": [
                        "En posición de silla de playa (beach-chair), asegura siempre que la escápula sobresalga libremente del borde lateral de la mesa para que el arco en C obtenga vistas AP verdadera y axilar limpias sin estorbos metálicos, controla estrictamente la presión arterial cerebral con anestesia y mantén el brazo en un posicionador estéril.",
                        "En el seguimiento de placas bloqueadas vigila la aparición tardía de necrosis avascular (hasta doce a veinticuatro meses después) con colapso cefálico y protrusión secundaria de tornillos que destruyen la glena. En prótesis reversa, vigila el 'notching' o muesca escapular inferior (minimizado con inclinación inferior y lateralización de la glenosfera), la inestabilidad protésica por tensión insuficiente del deltoides y las fracturas por estrés del acromion.",
                        "Evita tres errores graves de R2: olvidar la exploración del nervio axilar pre y postoperatoria, aceptar una reducción en varo pensando que los tornillos bloqueados 'la aguantarán', y operar una fractura de escápula sin haber descartado antes un neumotórax oculto o una lesión vascular torácica.",
                    ],
                    "figura": fig("r2-sup-nb3-escapula", "Revisión sistemática de la anatomía escapular posterior y las referencias neurovasculares en cirugía compleja de cintura escapular."),
                },
                {
                    "titulo": "Resumen táctico para pase de visita y planificación en hombro y escápula",
                    "rotulos": ["Tres preguntas antes de elegir implante en húmero proximal", "Confirmación de estabilidad bajo arco en C en cinco vistas"],
                    "puntos": [
                        "Antes de llevar a quirófano cualquier fractura compleja del húmero proximal responde tres preguntas concretas en tu nota preoperatoria: ¿la cabeza humeral es biológicamente viable según Hertel y edad fisiológica?, ¿dispongo de suficiente hueso metafisario y soporte de calcar medial para evitar varo o debo tener injerto peroneo y prótesis reversa en la sala?, y ¿qué estado tiene el nervio axilar y el manguito rotador previo al traumatismo?",
                        "En quirófano, al terminar la osteosíntesis con placa bloqueada, realiza un barrido fluoroscópico continuo en AP verdadera, rotación interna máxima, rotación externa máxima y axilar confirmando que ningún tornillo cefálico perfora el cartílago subcondral y que las tuberosidades se mueven en bloque sin crepitación; en escápula verifica que el ángulo glenopolar quedó restaurado por encima de veinticinco grados y el escalón glenoideo menor de dos milímetros.",
                    ],
                    "figura": fig("r2-sup-hombro-algoritmo", "Síntesis táctica final para decidir y verificar reconstrucciones complejas de húmero proximal y escápula.", fmt="svg"),
                },
            ],
            [
                "Repasemos escenarios especiales del hombro complejo: luxofracturas, Hill-Sachs invertido y lesiones de coracoides y acromion.",
                "Cerremos con el checklist de quirófano en silla de playa y el seguimiento de complicaciones tardías.",
                "Antes de pasar al codo, repasemos las tres preguntas preoperatorias y las vistas fluoroscópicas finales obligatorias.",
            ],
        ),
        "r2-sup-humero-distal-triada": (
            [
                {
                    "titulo": "Fijación de la osteotomía de olécranon y fracturas en adultos jóvenes frente a mayores",
                    "rotulos": ["Cómo cerrar la osteotomía en chevron sin escalón", "Cuándo evitar osteotomía usando ventana paratricipital", "Criterios estrictos de artroplastia total de codo"],
                    "puntos": [
                        "Al terminar la reconstrucción del húmero distal tras una osteotomía en chevron del olécranon, la fijación del olécranon debe ser tan rígida como la del húmero para permitir movilidad precoz: puede realizarse con placa anatómica bloqueada posterior de olécranon, tornillo intramedular de 6.5 mm con banda de tensión o cerclaje clásico con agujas de Kirschner ancladas en la cortical anterior distal a la coronoides (evitando invadir la articulación radiocubital proximal).",
                        "En fracturas extraarticulares bajas (13A), articulares simples (13C1) o en cualquier paciente candidato a prótesis total de codo, NUNCA realices osteotomía de olécranon: emplea un abordaje preservador del tríceps (ventana paratricipital de Alonso-Llames o reflejo de Bryan-Morrey) para dejar intacto el aparato extensor y el canal cubital proximal.",
                        "Cuando eliges artroplastia total de codo en un adulto mayor con fractura 13C3 irreconstructible, informa con total claridad antes de operar la restricción permanente de levantamiento de peso (no superar dos punto cinco a cinco kilogramos de forma repetitiva) para evitar el aflojamiento aséptico temprano del componente cubital.",
                    ],
                    "figura": fig("r2-sup-nb3-humero-distal", "Relación entre la osteotomía en chevron del olécranon y la reconstrucción paralela en doble columna del húmero distal."),
                },
                {
                    "titulo": "Inestabilidad posterolateral rotatoria (PLRI) y luxofractura de Monteggia compleja",
                    "rotulos": ["Mecanismo y pruebas clínicas de PLRI crónica", "Monteggia Bado II en el adulto mayor", "Checklist fluoroscópico final del codo"],
                    "puntos": [
                        "Cuando una luxación simple o tríada terrible cicatriza con insuficiencia del ligamento colateral cubital lateral (LUCL), el paciente desarrolla inestabilidad posterolateral rotatoria (PLRI): sensación de chasquido doloroso o fallo al levantarse de una silla empujando con los brazos. Se diagnostica con las pruebas de pivote lateral (lateral pivot-shift), la prueba de empuje en silla (chair push-up) y la prueba de la mesa (tabletop relocation), y se trata con reconstrucción ligamentaria usando injerto tendinoso (palmar largo o grácilis).",
                        "En el adulto mayor, las lesiones de Monteggia suelen ser Bado tipo dos (luxación posterior de cabeza radial con fractura metafisaria proximal conminuta del cúbito y fractura asociada de cabeza radial y coronoides). Exigen placa dorsal robusta en el cúbito que restaure exactamente el ángulo dorsal proximal del cúbito (PUDA, alrededor de cinco a siete grados) más fijación/prótesis radial y reparación ligamentaria lateral.",
                        "Antes de cerrar cualquier cirugía de codo complejo verifica bajo fluoroscopia dinámica en todo el arco: congruencia cubitohumeral sin gapping lateral, línea radiocapitelar centrada en flexión y extensión, ausencia de tornillos penetrando la fosa olecraneana o coronoidea (que bloquean extensión o flexión) y estabilidad sin subluxación al menos hasta treinta grados de extensión.",
                    ],
                    "figura": fig("r2-sup-nb3-triada-codo", "Comprobación dinámica de la estabilidad lateral y cubitohumeral tras reconstruir cabeza radial, coronoides y complejo ligamentario lateral."),
                },
                {
                    "titulo": "Resumen táctico del R2 en trauma complejo de codo",
                    "rotulos": ["Planificación de placas y tornillos en húmero distal", "Errores críticos que debes evitar en tríada terrible"],
                    "puntos": [
                        "En toda fractura bicondílea AO 13C del húmero distal prepara en la mesa quirúrgica tanto placas paralelas medial y lateral como pinzas reductoras puntiagudas, agujas de Kirschner temporales para armar primero el bloque articular y tornillos largos que crucen completamente la tróclea interdigitándose entre ambas placas; confirma que las fosas olecraneana y coronoidea queden totalmente libres para no bloquear la extensión ni la flexión.",
                        "En tríada terrible evita tres errores que condenan el codo al fracaso: resecar la cabeza radial en lugar de fijarla o colocar prótesis, implantar una prótesis demasiado alta que sobrellena la articulación y erosiona el capitelum, o inmovilizar rígidamente el codo durante un mes en lugar de iniciar movilización activa protegida en la primera semana tras demostrar estabilidad concéntrica hasta treinta grados de extensión.",
                    ],
                    "figura": fig("r2-sup-codo-columnas", "Checklist táctico definitivo de reconstrucción de doble columna y tríada terrible del codo.", fmt="svg"),
                },
            ],
            [
                "Revisemos cómo cerrar limpiamente la osteotomía de olécranon y cuándo conviene evitarla usando abordajes preservadores del tríceps.",
                "Cerremos con la inestabilidad posterolateral rotatoria, el patrón Monteggia Bado dos del adulto mayor y el checklist fluoroscópico final.",
                "Sinteticemos en un último bloque la táctica de quirófano y los tres errores que jamás debes cometer en codo complejo.",
            ],
        ),
        "r2-sup-radio-carpo-complejo": (
            [
                {
                    "titulo": "Lesiones del complejo fibrocartílago triangular (CFCT) e inestabilidad DRUJ",
                    "rotulos": ["Anatomía de los ligamentos radiocubitales volares y dorsales", "Evaluación intraoperatoria de la DRUJ tras fijar el radio", "Manejo de inestabilidad persistente en supinación o fijación temporal"],
                    "puntos": [
                        "El principal estabilizador de la articulación radiocubital distal (DRUJ) son las fibras profundas (foveales) de los ligamentos radiocubitales palmar y dorsal dentro del complejo fibrocartílago triangular (CFCT), insertadas en la fóvea en la base de la estiloides cubital. Por eso una fractura de la base de la estiloides cubital tiene mucho mayor potencial de inestabilidad que una avulsión de la punta.",
                        "Al terminar cualquier fijación interna compleja del radio distal, realiza SIEMPRE la prueba de peloteo (ballottement) de la cabeza cubital en pronación, neutro y supinación comparando con el lado contralateral. Si la DRUJ se reduce y se estabiliza en supinación, suele bastar inmovilizar en supinación con férula en pinza de azúcar durante tres a cuatro semanas.",
                        "Si la DRUJ sigue luxándose tras reducir anatómicamente el radio (fosa sigmoidea congruente), procede a reparar la inserción foveal del CFCT (o fijar la base desplazada de la estiloides cubital con banda de tensión/tornillo) y estabiliza temporalmente el radio al cúbito con dos agujas de Kirschner transversales proximales a la DRUJ en posición reducida durante cuatro a seis semanas.",
                    ],
                    "figura": fig("sup-nb3-galeazzi", "Estabilidad de la articulación radiocubital distal y del complejo fibrocartílago triangular como paso obligatorio tras reconstruir el radio."),
                },
                {
                    "titulo": "Inestabilidad escafolunar aguda frente a crónica y muñeca SLAC",
                    "rotulos": ["Signo de Terry-Thomas y prueba de desplazamiento de Watson", "Reparación aguda directa frente a reconstrucción ligamentaria", "Diferencia sutil entre SLAC y SNAC"],
                    "puntos": [
                        "El ligamento interóseo escafolunar (en especial su porción dorsal, la más fuerte) mantiene sincronizada la primera fila del carpo. Su ruptura aguda aislada —frecuente tras caídas deportivas o asociada a fracturas de la estiloides radial (Chauffeur)— se sospecha con dolor dorsal sobre el intervalo escafolunar, prueba de desplazamiento del escafoides (Watson) positiva con chasquido doloroso y diástasis escafolunar mayor de tres milímetros en la AP en puño cerrado ('signo de Terry-Thomas').",
                        "En lesiones agudas (primeras cuatro a seis semanas), la reparación directa del ligamento escafolunar dorsal con anclas de sutura más capsulodesis dorsal y agujas temporales ofrece la mejor probabilidad de preservar la cinemática carpiana; en lesiones crónicas reducibles sin artrosis se recurre a reconstrucciones tendinosas tipo Brunelli modificado o tenodesis dorsal.",
                        "Sin tratamiento, la disociación escafolunar crónica evoluciona a colapso avanzado escafolunar (muñeca SLAC), siguiendo una progresión artrósica paralela a SNAC (estadio uno estiloides radial, estadio dos fosa escafoidea, estadio tres articulación capitolunar) pero respetando igualmente la fosa semilunar, lo que permite salvamento con carpectomía de primera fila o artrodesis de cuatro esquinas.",
                    ],
                    "figura": fig("sup-nb3-escafoides", "Relación anatómica entre el escafoides, el ligamento escafolunar y el semilunar en la génesis de inestabilidad DISI y muñeca SLAC/SNAC."),
                },
                {
                    "titulo": "Abordaje dorsal en fracturas de radio distal y checklist de complicaciones",
                    "rotulos": ["Cuándo todavía se necesita un abordaje dorsal", "Consolidación viciosa de radio distal y osteotomía correctiva", "Prevención de tenosinovitis, SDRC y rigidez de muñeca"],
                    "puntos": [
                        "Aunque la placa volar bloqueada resuelve más de noventa por ciento de las fracturas complejas de radio distal, el abordaje dorsal (habitualmente entre el tercer y cuarto compartimento extensor transponiendo el extensor largo del pulgar a plano subcutáneo) sigue siendo indispensable ante fracturas de Barton dorsal puras, fragmentos dorsocubitales impactados irreductibles desde volar o luxofracturas perilunares.",
                        "Cuando un radio distal consolida con inclinación dorsal sintomática mayor de quince a veinte grados o acortamiento severo con impactación cubitocarpiana en un adulto activo, una osteotomía correctiva de cuña abierta con injerto óseo y placa volar restaura la congruencia radiocubital y la fuerza de agarre.",
                        "Cierra todo caso complejo de muñeca verificando cuatro puntos: sensibilidad del nervio mediano intacta, extensión libre del pulgar sin roce metálico, rotación completa del antebrazo sin bloqueo en la DRUJ y movilización digital activa desde el primer día postoperatorio.",
                    ],
                    "figura": fig("sup-nb3-radio-distal", "Evaluación final de la restauración de la inclinación palmar, la altura radial y la congruencia articular en el radio distal complejo."),
                },
                {
                    "titulo": "Resumen táctico en muñeca compleja: radio, DRUJ y carpo",
                    "rotulos": ["Lectura dirigida de la TC preoperatoria en muñeca", "Protocolo de vigilancia postoperatoria en lesiones perilunares"],
                    "puntos": [
                        "Al planear una osteosíntesis de radio distal complejo en la TC revisa sistemáticamente cinco columnas y fragmentos: estiloides radial, fosa escafoidea, pared dorsal conminuta, impactación central die-punch de la fosa semilunar y el fragmento marginal lunar volar; definirlos antes de entrar a sala te dice si basta una placa volar anatómica o si necesitas placa específica con gancho, placa puente dorsal o soporte dorsal complementario.",
                        "Tras operar una luxofractura perilunar o una seudoartrosis de escafoides con injerto óseo, advierte con franqueza al paciente que la recuperación de la muñeca es prolongada (inmovilización inicial de seis a ocho semanas en perilunares con retiro de agujas temporales hacia las ocho semanas, y verificación por tomografía de puentes trabeculares en escafoides antes de autorizar carga pesada), manteniendo movilidad activa de los dedos desde el primer día para evitar rigidez digital.",
                    ],
                    "figura": fig("r2-sup-perilunar-mayfield", "Síntesis final de toma de decisiones en trauma complejo de radio distal, articulación radiocubital distal y carpo.", fmt="svg"),
                    "ejercicio": {
                        "pregunta": "En una fractura-luxación transescafoperilunar aguda ya reducida en urgencias, ¿por qué se opera tempranamente en lugar de mantenerla ocho semanas en yeso?",
                        "respuesta": "Porque el desplazamiento del escafoides y la ruptura completa de los ligamentos intercarpianos producen inestabilidad severa con redesplazamiento casi constante en yeso, seudoartrosis y colapso artrósico precoz del carpo.",
                    },
                },
            ],
            [
                "Completemos la muñeca evaluando el complejo fibrocartílago triangular y la prueba intraoperatoria de la radiocubital distal.",
                "Revisemos ahora la rotura escafolunar aguda frente a crónica y su paralelo con la muñeca SLAC.",
                "Cerremos precisando cuándo sigue indicado el abordaje dorsal y el checklist final para evitar complicaciones tendinosas.",
                "Para cerrar el tema, repasemos la lectura de cinco puntos en la TC de muñeca y el seguimiento realista del carpo complejo.",
            ],
        ),
        "r2-sup-tendones-nervios": (
            [
                {
                    "titulo": "Lesiones combinadas de muñeca ('muñeca en espagueti') y reconstrucción en dos tiempos",
                    "rotulos": ["Orden sistemático ante múltiples estructuras seccionadas", "Injerto tendinoso libre y reconstrucción en dos tiempos con varilla de Hunter", "Tenólisis secundaria: cuándo indicarla"],
                    "puntos": [
                        "Una laceración volar profunda en zona cinco ('spaghetti wrist' o muñeca en espagueti) secciona simultáneamente múltiples tendones flexores, nervios mediano y cubital y arterias radial y/o cubital. El secreto para no perder la orientación en quirófano es etiquetar todos los cabos ordenadamente antes de suturar, reparar primero al menos una arteria si hay isquemia, luego todos los flexores profundos y el flexor largo del pulgar (priorizando FDP sobre FDS si hay cicatrización extrema, aunque en agudo se reparan todos los posibles) y finalmente realizar las neurorrafias microquirúrgicas de mediano y cubital sin tensión.",
                        "En lesiones flexoras crónicas no diagnosticadas en zona dos donde la vaina fibrosa ya se colapsó y las poleas están cicatrizadas, una reparación directa o injerto primario fracasan por adherencias masivas. La solución clásica es la reconstrucción en dos tiempos de Hunter: primero se implanta una varilla pasiva de silicona reconstruyendo poleas A2 y A4 para crear una pseudovaina lisa; tres meses después, con movilidad pasiva completa del dedo, se sustituye la varilla por un injerto tendinoso libre (palmar largo o plantar delgado).",
                        "Cuando tras una reparación flexora bien hecha el paciente conserva movilidad pasiva completa pero presenta un déficit severo de flexión activa por adherencias que no mejora tras cuatro a seis meses de terapia de mano, la tenólisis quirúrgica (idealmente bajo anestesia local despierto sin torniquete, técnica WALANT, para comprobar excursión activa en vivo) rescata el arco de movimiento.",
                    ],
                    "figura": fig("sup-nb3-flexores-mano", "Arquitectura de la vaina flexora y poleas A2/A4 cuya preservación o reconstrucción define el éxito de la cirugía primaria y de rescate."),
                },
                {
                    "titulo": "Principios de transferencias tendinosas y nerviosas ante parálisis irreparables",
                    "rotulos": ["Reglas de Brand para transferencias tendinosas exitosas", "Esquema clásico de transferencia para parálisis radial irreparable", "Transferencias nerviosas distales modernas (Oberlin y AIN)"],
                    "puntos": [
                        "Cuando una lesión nerviosa no recupera tras el límite biológico (doce a dieciocho meses) o es irreparable, las transferencias tendinosas devuelven función inmediata siguiendo principios estrictos: articulaciones pasivamente móviles sin contracturas, tejido blando sin cicatriz en el trayecto, músculo donador prescindible con fuerza al menos cuatro de cinco (pierde aproximadamente un grado de fuerza al transferirse), línea de tracción recta y excursión sinérgica adecuada.",
                        "Todo R2 debe conocer de memoria el esquema clásico de transferencia tendinosa para parálisis alta irreparable del nervio radial: pronador redondo (PT) al extensor radial corto del carpo (ECRC) para extensión de muñeca, flexor radial del carpo (FCR) o flexor cubital del carpo (FCU) al extensor común de los dedos (EDC) para extensión digital, y palmar largo (PL) al extensor largo del pulgar (EPL) para retropulsión y extensión del pulgar.",
                        "En lesiones nerviosas altas recientes (antes de seis a nueve meses), las transferencias nerviosas distales complementan o superan a los injertos largos al acercar axones sanos a milímetros del músculo blanco: ejemplos clásicos son la transferencia de un fascículo redundante del cubital (FCU) al ramo del bíceps (técnica de Oberlin) para restaurar flexión de codo en parálisis alta del plexo braquial, y la transferencia del nervio interóseo anterior (pronador cuadrado) al ramo motor profundo cubital en lesiones altas del nervio cubital.",
                    ],
                    "figura": fig("r2-sup-nervios-sunderland", "Toma de decisiones escalonada desde neurorrafia primaria e injertos hasta transferencias nerviosas distales y transferencias tendinosas.", fmt="svg"),
                },
                {
                    "titulo": "Anestesia WALANT en cirugía de mano y vigilancia de complicaciones",
                    "rotulos": ["Ventajas de operar tendones con paciente despierto sin torniquete", "Signos de rotura de tenorrafia y de neuroma doloroso", "Seguimiento estructurado con terapia de mano"],
                    "puntos": [
                        "La técnica WALANT (Wide-Awake Local Anesthesia No Tourniquet, utilizando lidocaína con epinefrina diluida tamponada con bicarbonato) revolucionó la cirugía de tendones de la mano: al evitar sedación y torniquete, el paciente extiende y flexiona activamente el dedo en plena cirugía, permitiéndote detectar de inmediato si la reparación forma brecha (gap) o se atora bajo una polea y corregirla antes de cerrar la piel.",
                        "Durante las primeras seis semanas postoperatorias —el periodo de mayor debilidad biomecánica de la reparación tendinosa— enseña al paciente a reconocer los signos de rotura aguda (chasquido súbito y pérdida brusca de la flexión activa) que exigen reexploración rápida antes de que el tendón se retraiga.",
                        "En reparaciones nerviosas, documenta mensualmente el avance distal del signo de Tinel (~2.5–3 cm por mes), la discriminación estática y móvil de dos puntos y la reeducación sensorial, evitando quemaduras o cortes accidentales mientras la punta del dedo permanece insensible.",
                    ],
                    "figura": fig("bases-nb3-plexo-braquial", "Integración del trayecto nervioso periférico desde el plexo braquial hasta la mano para vigilar la recuperación sensitiva y motora."),
                },
            ],
            [
                "Veamos cómo afrontar escenarios complejos: la muñeca en espagueti, la reconstrucción flexora en dos tiempos y la tenólisis.",
                "Repasemos ahora los principios de transferencias tendinosas para parálisis radial y las transferencias nerviosas distales modernas.",
                "Cerremos con la cirugía de mano despierto bajo técnica WALANT y el seguimiento estructurado de tendones y nervios.",
            ],
        ),
        "r2-sup-amputaciones-cobertura": (
            [
                {
                    "titulo": "Cobertura de defectos mayores de la mano: colgajos regionales e injertos",
                    "rotulos": ["Escalera reconstructiva en trauma de mano", "Cuándo basta un injerto de piel y cuándo exige colgajo", "Colgajo interóseo posterior, radial chino y colgajo inguinal"],
                    "puntos": [
                        "Para cubrir defectos cutáneos mayores de la mano aplica la escalera reconstructiva según el lecho receptor: un injerto de piel de espesor parcial o total SOLO prende sobre un lecho ricamente vascularizado (músculo, tejido subcutáneo, paratendón intacto o periostio sano), y FRACASA inevitablemente sobre hueso denudado sin periostio, tendón sin paratendón, cartílago articular expuesto o material de osteosíntesis.",
                        "Cuando existen tendones desnudos, nervios o hueso expuesto en el dorso de la mano o la palma, se requiere tejido vascularizado propio mediante colgajo. Las opciones regionales de trabajo más frecuentes incluyen el colgajo interóseo posterior en flujo reverso (respeta las arterias radial y cubital mayores), el colgajo anterobraquial radial reverso ('colgajo chino', muy confiable pero sacrifica la arteria radial por lo que exige prueba de Allen perfecta previa) y el colgajo inguinal pediculado de McGregor (gran volumen de cobertura en lesiones de enguante o aplastamiento, dividiendo el pedículo a las tres semanas).",
                        "En defectos extensos o compuestos de alta energía en centros especializados, los colgajos libres microvasculares (como el colgajo anterolateral de muslo o gracilis) permiten cobertura definitiva en un solo tiempo y rehabilitación temprana sin fijar la mano a la ingle.",
                    ],
                    "figura": fig("r2-sup-reimplante-colgajos", "Selección ordenada de cobertura blanda desde curación dirigida e injertos hasta colgajos locales y regionales según la exposición de hueso o tendón.", fmt="svg"),
                },
                {
                    "titulo": "Amputaciones por avulsión de anillo (ring avulsion) y manejo del muñón mayor",
                    "rotulos": ["Clasificación de Urbaniak en avulsiones por anillo", "Por qué las avulsiones tienen menor tasa de éxito microquirúrgico", "Niveles funcionales clave en amputaciones proximales"],
                    "puntos": [
                        "El enganche de un anillo metálico en una reja o maquinaria produce una lesión por avulsión de partes blandas y vasos llamada 'ring avulsion', clasificada por Urbaniak en tres clases: clase uno con circulación adecuada (se trata el hueso y la piel sin revascularización); clase dos con circulación comprometida pero esqueleto/tendones reparables (revascularización microvascular urgente); y clase tres con desguantamiento completo o amputación completa.",
                        "Las lesiones por avulsión presentan daño endotelial extenso lejos de la herida visible ('signo de la cinta' o red line sign): si se intenta reimplantar, suele requerir resección amplia del segmento arterial dañado e interposición de injertos venosos del dorso del pie o antebrazo; en clase tres con fractura articular y sección flexora en adulto suele ofrecer mejor función global una amputación rayo/remodelación limpia que un dedo rígido e insensible.",
                        "En amputaciones más proximales (mano, muñeca o antebrazo), preserva siempre toda la longitud ósea viable recubierta de piel sana y sensible para optimizar el ajuste de prótesis mioeléctricas o mecánicas futuras, protege los nervios principales enterrándolos lejos de zonas de presión (o mediante reinervación muscular dirigida moderna) y coordina rehabilitación y apoyo psicológico desde el ingreso.",
                    ],
                    "figura": fig("sup-nb3-flexores-mano", "Importancia de la integridad vascular longitudinal y de los paquetes colaterales para estratificar avulsiones digitales y planear cobertura."),
                },
                {
                    "titulo": "Protocolo postoperatorio de reimplante y complicaciones tardías",
                    "rotulos": ["Reglas de sala tibia, hidratación y control antitrombótico", "Tolerancia al frío y recuperación sensitiva esperada", "Rehabilitación escalonada y criterios de reintervención"],
                    "puntos": [
                        "El éxito de un reimplante se gana tanto en las setenta y dos horas posteriores como bajo el microscopio: mantén la habitación a veinticuatro a veintiséis grados, hidratación IV generosa, elevación suave a nivel cardíaco, vendaje abultado flojo con la punta del dedo visible para vigilancia horaria, prohibición absoluta de tabaco y cafeína, y profilaxis antitrombótica individualizada (habitualmente ácido acetilsalicílico y heparina de bajo peso molecular o dextrán según protocolo).",
                        "Advierte con transparencia al paciente desde el inicio sobre las dos secuelas más frecuentes incluso tras un reimplante exitoso: la intolerancia al frío (que suele mejorar gradualmente en uno a dos años) y una rigidez articular parcial o necesidad de procedimientos secundarios como tenólisis o corrección de contracturas.",
                        "La vigilancia estricta cada hora durante las primeras cuarenta y ocho horas permite rescatar más de la mitad de las trombosis arteriales o venosas si el paciente regresa al quirófano de inmediato ante los primeros cambios de color, temperatura o turgencia.",
                    ],
                    "figura": fig("r2-sup-nb3-humero-distal", "Visión integral del manejo reconstructivo complejo de extremidad superior desde la urgencia hasta la rehabilitación especializada."),
                },
            ],
            [
                "Ampliemos la cobertura hacia defectos mayores de la mano: cuándo sirve un injerto y cuándo necesitas un colgajo regional o libre.",
                "Revisemos las avulsiones por anillo de Urbaniak y cómo preservar la máxima función en amputaciones más proximales.",
                "Cerremos con el protocolo estricto de las primeras setenta y dos horas post-reimplante que define la supervivencia microvascular.",
            ],
        ),
    }

    for t in data:
        slug = t["slug"]
        if slug in add:
            secs, bridges = add[slug]
            t["resumen"]["secciones"].extend(secs)
            t["guion"]["puentes"].extend(bridges)

    path.write_bytes((json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print("OK: R2 Bloque 1 enriquecido.")


if __name__ == "__main__":
    enrich()
