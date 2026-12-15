"""Actualiza Bloque 4 (Urgencias Traumáticas y Politraumatizado Nivel R1)
a ~1,950-2,100 palabras/tema con secciones clínicas profundas, láminas NB3 y guiones v4,
preservando intactas las secciones, laboratorios y pruebas existentes.
"""
from __future__ import annotations

import json
import pathlib

GALERIA = pathlib.Path(__file__).resolve().parents[2] / "apps" / "study" / "galeria"


def fig(archivo: str, descripcion: str, formato: str = "png") -> dict:
    d = {"archivo": archivo, "descripcion": descripcion}
    if formato != "svg":
        d["formato"] = formato
    return d


def upgrade_b4() -> None:
    path = GALERIA / "tyo-r1-b4.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    updates = {
        "trauma-politrauma": {
            "extra": [
                {
                    "titulo": "Anillos pélvicos inestables (Young-Burgess) y contención inmediata",
                    "rotulos": ["Compresión lateral, anteroposterior y cizallamiento vertical", "Colocación exacta del cinturón pélvico en los trocánteres mayores", "Hemorragia venosa frente a arterial y empaquetamiento/angioembolización"],
                    "puntos": [
                        "En el politraumatizado hipotenso, la pelvis es una de las mayores cavidades de hemorragia oculta (puede albergar más de tres litros de sangre en el retroperitoneo). La clasificación mecanística de Young-Burgess distingue compresión lateral (la más común, asociada a trauma craneal/abdominal), compresión anteroposterior ('libro abierto', con mayor riesgo de hemorragia venosa presacra y arterial por rotura de ligamentos sacroilíacos) y cizallamiento vertical (máxima inestabilidad global).",
                        "Un error técnico frecuente en la sala de choque es colocar la sábana o cinturón pélvico sobre las crestas ilíacas o el abdomen, donde no cierra la pelvis y puede empeorar la deformidad: debe colocarse centrado exactamente sobre ambos trocánteres mayores con rotación interna suave de los pies unidos por las rodillas y tobillos.",
                        "Más de ochenta por ciento del sangrado pélvico procede del plexo venoso presacro y de las superficies óseas fracturadas, que ceden al cerrar el volumen pélvico y reanimar con transfusión balanceada uno a uno a uno (concentrados eritrocitarios, plasma y plaquetas) más ácido tranexámico dentro de las primeras tres horas (ensayo CRASH-2). Si persiste inestabilidad hemodinámica tras el cierre pélvico y se descartó hemorragia torácica o intraperitoneal con FAST, se procede de urgencia a empaquetamiento pélvico preperitoneal o angioembolización arterial selectiva.",
                    ],
                    "figura": fig("inf-nb3-femur-fuerzas", "Integración del control rápido de fracturas mayores (pelvis y fémur) dentro de la secuencia ATLS para frenar el choque hemorrágico."),
                },
                {
                    "titulo": "Fisiología del control de daños ortopédico (DCO) frente a atención temprana total (ETC)",
                    "rotulos": ["Tríada letal y parámetros del paciente en el límite", "Atención temprana apropiada (Early Appropriate Care)", "Secuencia priorizada de lesiones ortopédicas en politrauma"],
                    "puntos": [
                        "Decidir entre fijación definitiva inmediata (Early Total Care) o estabilización temporal rápida con fijador externo (Damage Control Orthopedics) depende de la respuesta fisiológica a la reanimación y no solo de las radiografías. Los marcadores que orientan a control de daños incluyen lactato persistente mayor de dos punto cinco a cuatro milimoles por litro, pH menor de siete punto veinticinco, exceso de base menor de menos cinco punto cinco, coagulopatía activa, hipotermia menor de treinta y cinco grados o contusión pulmonar severa.",
                        "Bajo el concepto contemporáneo de Atención Temprana Apropiada (Early Appropriate Care), si el paciente responde rápidamente a la reanimación corrigiendo acidosis y lactato (<4 mmol/L y en descenso), la fijación definitiva temprana de fémur, pelvis o columna dentro de las primeras veinticuatro a treinta y seis horas reduce neumonía, embolia grasa y estancia en UCI.",
                        "Cuando el politraumatizado tiene múltiples lesiones ortopédicas, prioriza en orden estricto de riesgo vital y de extremidad: primero hemorragia activa (torniquete o cierre pélvico), segundo isquemia arterial crítica o síndrome compartimental, tercero fracturas expuestas contaminadas y luxaciones mayores irreductibles o con piel amenazada, y cuarto fijación definitiva de huesos largos y fracturas articulares.",
                    ],
                    "figura": fig("proc-nb3-fijador-tibia", "Estabilización modular rápida mediante fijación externa temporal como pilar del control de daños ortopédico en el paciente inestable."),
                },
                {
                    "titulo": "Revisión terciaria obligatoria: atrapar lesiones inadvertidas a las 24 horas",
                    "rotulos": ["Por qué hasta 15 % de lesiones se detectan tarde", "Regiones más frecuentemente omitidas en politrauma", "Integración con cirugía general y terapia intensiva"],
                    "puntos": [
                        "En el caos de la reanimación inicial, un paciente intubado, sedado o distraído por una fractura dolorosa de fémur no puede señalar fracturas menores o inestabilidades ligamentarias. Entre cinco y quince por ciento de los politraumatizados presentan lesiones musculoesqueléticas omitidas en la revisión primaria y secundaria.",
                        "La revisión terciaria consiste en una reexploración física completa de cabeza a pies y revisión sistemática de todos los estudios de imagen a las veinticuatro horas (y nuevamente al despertar o extubar al paciente), buscando específicamente en las zonas más frecuentemente perdidas: pies y manos (Lisfranc, escafoides, calcáneo), columna cervical/toracolumbar, cuello femoral ipsilateral, clavícula/escápula y ligamentos de rodilla.",
                        "Mantener comunicación diaria directa con cirugía de trauma y terapia intensiva sobre coagulación, tromboprofilaxis, prevención de úlceras y momento seguro de conversión de fijadores externos es la firma de un residente verdaderamente competente.",
                    ],
                    "ejercicio": {
                        "pregunta": "Llega un politraumatizado con fractura pélvica en libro abierto (APC III) e hipotensión arterial de 80/50 mmHg. ¿Sobre qué referencia anatómica exacta colocas el cinturón pélvico?",
                        "respuesta": "Centrado exactamente sobre ambos trocánteres mayores (nunca sobre las crestas ilíacas), acompañado de rotación interna suave de los miembros inferiores y reanimación hemostática balanceada.",
                    },
                },
            ],
            "guion": {
                "entrada": "Cuando entra un politraumatizado grave a la sala de choque, la ortopedia nunca trabaja aislada: primero salvamos la vida bajo ATLS, cerramos la hemorragia oculta de la pelvis y decidimos con la fisiología en mano si fijamos de forma definitiva o aplicamos control de daños.",
                "puentes": [
                    "Empecemos ordenando la evaluación primaria ATLS para que ninguna fractura distraiga de la vía aérea o el sangrado.",
                    "Busquemos los compartimentos donde se esconde la sangre que explica el choque.",
                    "Veamos cómo coordinar con cirugía y anestesia el momento del tratamiento definitivo.",
                    "Practiquemos los primeros cinco minutos en un caso simulado de sala de choque.",
                    "Entremos al taller práctico de contención pélvica para cerrar el anillo sin errores.",
                    "Aprendamos a leer la respuesta a los líquidos y hemoderivados para distinguir al paciente estable del inestable.",
                    "Contrastemos reanimación y control de daños para evitar el segundo golpe inflamatorio.",
                    "Organicemos una entrega ortopédica clara que incluya reevaluación seriada.",
                    "Profundicemos ahora en los patrones de Young-Burgess y la altura exacta del cinturón pélvico en los trocánteres.",
                    "Afinemos los umbrales de lactato y pH que separan la fijación temprana apropiada del control de daños.",
                    "Cerremos con la revisión terciaria obligatoria a las veinticuatro horas para cazar cualquier fractura inadvertida.",
                ],
                "cierre": "En politrauma manda siempre esta jerarquía: vida antes que extremidad, cinturón pélvico sobre los trocánteres mayores, lactato y pH guían entre fijación temprana y control de daños, y revisión terciaria obligatoria al día siguiente.",
            },
        },
        "trauma-expuestas": {
            "extra": [
                {
                    "titulo": "Clasificación de Gustilo-Anderson en quirófano y cobertura antibiótica exacta",
                    "rotulos": ["Por qué se clasifica definitivamente en quirófano", "Esquemas por grado y escenarios especiales (tierra, agua, granja)", "Por qué la primera dosis en menos de una hora manda"],
                    "puntos": [
                        "La clasificación de Gustilo y Anderson gradúa las fracturas expuestas según energía, tamaño de herida, daño muscular, periostio y lesión arterial: tipo uno (<1 cm, baja energía y contaminación mínima), tipo dos (1–10 cm sin daño extenso de partes blandas ni colgajos) y tipo tres (>10 cm, alta energía, contaminación grave, fractura segmentaria o herida por arma de fuego de alta velocidad), dividida en tres A (cobertura blanda adecuada posible), tres B (pérdida extensa de partes blandas con periostio despegado que requiere colgajo local o libre) y tres C (cualquier fractura expuesta con lesión arterial que exige reparación para salvar la extremidad). La clasificación definitiva se asigna DESPUÉS del primer desbridamiento en quirófano, nunca solo mirando la piel en urgencias.",
                        "El factor modificable más potente para prevenir infección profunda es administrar la primera dosis de antibiótico intravenoso tan pronto llega el paciente (objetivo <60 minutos desde el ingreso): cefazolina 2 g IV en Gustilo uno y dos (clindamicina o vancomicina en alérgicos a betalactámicos); en Gustilo tres añadir cobertura contra gramnegativos (piperacilina-tazobactam o cefazolina más gentamicina/ceftriaxona); y en contaminación agrícola, tierra o lesiones por aplastamiento añadir cobertura antianaerobia con penicilina G, metronidazol o piperacilina-tazobactam. En lesiones sumergidas en agua dulce considera Pseudomonas/Aeromonas y en agua salada Vibrio.",
                        "Prolongar antibióticos profilácticos durante semanas tras el cierre no reduce infecciones y selecciona bacterias resistentes: las guías modernas recomiendan mantenerlos veinticuatro horas tras el cierre en tipos uno y dos y hasta setenta y dos horas (o veinticuatro horas postcobertura) en tipo tres.",
                    ],
                    "figura": fig("proc-nb3-fijador-tibia", "Estabilización inicial con fijador externo modular en fracturas expuestas complejas respetando partes blandas mientras se coordina cobertura."),
                },
                {
                    "titulo": "Tiempo al desbridamiento, ortoplástica y cobertura blanda en 72 horas a 7 días",
                    "rotulos": ["Mito de la regla rígida de seis horas frente a calidad del desbridamiento", "Cobertura precoz en Gustilo IIIB ('fix and flap')", "Cuidados en urgencias: foto clínica única y apósito estéril húmedo"],
                    "puntos": [
                        "Aunque históricamente se citaba una 'regla de seis horas' hasta el quirófano, estudios multicéntricos modernos demuestran que, una vez administrado el antibiótico IV temprano y descartadas urgencias inmediatas (lesión arterial, síndrome compartimental, contaminación masiva agrícola o luxación abierta), realizar un desbridamiento meticuloso dentro de las primeras doce a veinticuatro horas por un equipo experimentado logra tasas de infección equivalentes sin improvisar en madrugada.",
                        "En urgencias, realiza UNA sola inspección inicial, retira contaminación macroscópica gruesa evidente, toma una fotografía clínica anonimizada para que todo el equipo la vea sin destapar la herida repetidamente, cubre con gasa estéril humedecida en solución salina, alinea e inmoviliza la extremidad y NO tomes cultivos superficiales en urgencias (los cultivos predesbridamiento no predicen el germen de una infección tardía).",
                        "En fracturas Gustilo IIIB con hueso expuesto sin cobertura, el enfoque 'ortoplástico' conjunto entre traumatología y cirugía plástica busca lograr cobertura definitiva con colgajo vascularizado (gastrocnemio en tercio proximal de tibia, sóleo en tercio medio y colgajo libre en tercio distal) idealmente dentro de las primeras setenta y dos horas y siempre antes de siete días para minimizar la infección crónica.",
                    ],
                    "figura": fig("asepsia-nb3-campo-esteril", "Principios de desbridamiento ordenado en sala de operaciones y coordinación temprana ortoplástica para cerrar el lecho óseo."),
                },
                {
                    "titulo": "Manejo de defectos óseos y vigilancia de infección tras fractura expuesta",
                    "rotulos": ["Técnica de Masquelet (membrana inducida)", "Perlas o espaciador de cemento con antibiótico", "Reconocer tempranamente una infección relacionada con fractura"],
                    "puntos": [
                        "Cuando el desbridamiento de una fractura expuesta de alta energía deja un defecto óseo segmentario grande, la técnica de Masquelet en dos tiempos ofrece una solución reproducible: en el primer tiempo se estabiliza el hueso y se rellena el defecto con un espaciador de cemento acrílico (PMMA) cargado con antibiótico termoestable (vancomicina y tobramicina), que induce una membrana biológica ricamente vascularizada; seis a ocho semanas después se retira el cemento conservando esa membrana y se rellena con autoinjerto esponjoso.",
                        "En el seguimiento postoperatorio, identifica de inmediato los criterios confirmatorios de Infección Relacionada con Fractura (FRI): aparición de fístula o sinus comunicando con hueso o implante, dehiscencia con exudado purulento o hallazgo de pus en reexploración, junto con criterios sugestivos como eritema creciente, dolor nuevo, fiebre y elevación sostenida de PCR.",
                        "Recuerda también verificar siempre el estado vacunal antitetánico en toda fractura expuesta: herida sucia/propensa a tétanos con menos de tres dosis previas o esquema desconocido requiere TANTO vacuna Td/Tdap COMO inmunoglobulina antitetánica (TIG) en sitios anatómicos distintos.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un agricultor sufre fractura expuesta de tibia contaminada con tierra de granja y recibe cefazolina sola en urgencias. ¿Qué cobertura antibiótica crítica falta y por qué?",
                        "respuesta": "Falta cobertura contra gramnegativos (p. ej. gentamicina/ceftriaxona o piperacilina-tazobactam) y específicamente cobertura antianaerobia contra Clostridium (penicilina G, metronidazol o piperacilina-tazobactam), además de revisar vacuna y TIG antitetánica.",
                    },
                },
            ],
            "guion": {
                "entrada": "En una fractura expuesta el enemigo número uno es la infección profunda, y los primeros sesenta minutos en urgencias pesan más que cualquier antibiótico posterior. Hoy repasamos cómo actuar desde el primer contacto, clasificar con Gustilo-Anderson en quirófano y coordinar cobertura blanda.",
                "puentes": [
                    "Empecemos por lo que debes hacer en urgencias mucho antes de conocer el grado definitivo.",
                    "Entendamos cómo se clasifica realmente la lesión por el daño tisular y no solo por los centímetros de piel.",
                    "Identifiquemos los dos retrasos que disparan la tasa de infección profunda.",
                    "Practiquemos el primer contacto con una herida abierta: foto única, gasa húmeda estéril y alineación.",
                    "Comparemos los esquemas antibióticos vigentes y sus diferencias entre guías internacionales.",
                    "Entremos a quirófano para repasar el desbridamiento sistemático capa por capa.",
                    "Coordinemos la estabilización ósea junto con la cobertura temprana de partes blandas.",
                    "Practiquemos las decisiones exactas de profilaxis antitetánica con vacuna e inmunoglobulina.",
                    "Profundicemos ahora en los grados de Gustilo-Anderson y en escenarios especiales de tierra o agua.",
                    "Aclaremos la evidencia actual sobre el tiempo al quirófano y el enfoque ortoplástico en Gustilo tres B.",
                    "Cerremos con el manejo de defectos óseos tipo Masquelet y la detección precoz de infección relacionada con fractura.",
                ],
                "cierre": "Grábate la secuencia de fractura expuesta: antibiótico IV en menos de una hora, tétanos al día, foto única con gasa húmeda sin cultivos superficiales, desbridamiento meticuloso con salina a baja presión y cobertura blanda temprana.",
            },
        },
        "trauma-compartimental": {
            "extra": [
                {
                    "titulo": "Síndrome compartimental en antebrazo, muslo, glúteo y pie",
                    "rotulos": ["Antebrazo volar profundo y contractura de Volkmann", "Muslo tras fractura de fémur o anticoagulación", "Pie y niños: las tres A de alerta pediátrica"],
                    "puntos": [
                        "Aunque la pierna concentra casi la mitad de los síndromes compartimentales agudos, cualquier compartimento osteofascial cerrado puede sufrirlo. En el miembro superior, el compartimento volar profundo del antebrazo (flexor profundo de los dedos y flexor largo del pulgar) tras fracturas supracondíleas o de antebrazo es el más vulnerable; si no se descomprime a tiempo evoluciona a la devastadora contractura isquémica de Volkmann con mano rígida en garra.",
                        "En el muslo (tres compartimentos: anterior, posterior y medial), el síndrome compartimental es menos frecuente por su gran volumen, pero aparece tras traumatismos de alta energía, contusiones deportivas masivas o hemorragia intramuscular en pacientes anticoagulados. En el pie, los aplastamientos y fracturas de calcáneo o Lisfranc exigen vigilancia estrecha por riesgo de dedos en garra.",
                        "En niños pequeños, las clásicas 'P' del adulto fallan con frecuencia porque el niño no sabe verbalizar el dolor isquémico. Utiliza siempre la regla pediátrica de las 'tres A': Ansiedad inexplicable, Agitación inconsolable y Aumento progresivo en el requerimiento de Analgesia; la necesidad creciente de opioides en un niño con fractura supracondílea o de tibia es la señal más temprana de síndrome compartimental.",
                    ],
                    "figura": fig("bases-nb3-compartimentos-pierna", "Anatomía transversal de los cuatro compartimentos de la pierna recordando la necesidad de liberar tanto los compartimentos anteriores/laterales como el posterior profundo."),
                },
                {
                    "titulo": "Técnica de fasciotomía de dos incisiones en pierna y errores fatales",
                    "rotulos": ["Incisión anterolateral: anterior y lateral protegiendo el peroneo superficial", "Incisión posteromedial: posterior superficial y profundo", "El error número uno: olvidar liberar el compartimento posterior profundo"],
                    "puntos": [
                        "El método estándar de descompresión en la pierna es la técnica de dos incisiones (anterolateral y posteromedial) con aperturas cutáneas y fasciales generosas a lo largo de casi toda la longitud de la pierna (habitualmente quince a veinte centímetros o más), pues una incisión cutánea corta puede actuar ella misma como banda constrictiva.",
                        "La incisión anterolateral se traza a mitad de camino entre la cresta tibial y el peroné: se realiza una pequeña incisión transversa en la fascia para localizar el tabique intermuscular lateral y el nervio peroneo superficial distal, y luego se abren longitudinalmente en toda su extensión los compartimentos anterior y lateral con tijera roma dirigida hacia proximal y distal.",
                        "La incisión posteromedial se sitúa dos centímetros posterior al borde posteromedial de la tibia (protegiendo la vena y el nervio safenos hacia anterior): se libera primero el compartimento posterior superficial y luego se desinserta el puente del músculo sóleo de la tibia posterior para abrir directamente la fascia del compartimento posterior profundo y visualizar el tibial posterior. Dejar cerrado el compartimento posterior profundo es la falla técnica más común en fasciotomías incompletas.",
                    ],
                    "figura": fig("bases-nb3-compartimentos-pierna", "Relación entre las vías anterolateral y posteromedial y el acceso directo a los cuatro compartimentos fasciales de la pierna."),
                },
                {
                    "titulo": "Cuidado postfasciotomía, rabdomiólisis y cierre diferido seguro",
                    "rotulos": ["Vigilancia renal, CPK e hiperpotasemia", "Cierre con técnica de cordón de zapato (shoelace) o injerto", "Por qué nunca se cierra piel a tensión en el mismo acto"],
                    "puntos": [
                        "Después de descomprimir una extremidad que sufrió isquemia muscular prolongada, vigila activamente el síndrome de reperfusión y rabdomiólisis: solicita CPK sérica, potasio, creatinina y examen de orina, manteniendo hidratación intravenosa agresiva con gasto urinario objetivo mayor de uno a dos mililitros por kilogramo por hora para proteger los riñones de la mioglobinuria.",
                        "Las heridas de fasciotomía se dejan siempre abiertas al finalizar la cirugía, cubiertas con apósitos húmedos no adherentes o terapia de presión negativa, y se programa revisión quirúrgica ('second look') a las cuarenta y ocho horas para desbridar cualquier fibra muscular necrótica.",
                        "Cuando el edema cede entre los días tres y siete, la técnica de aproximación elástica progresiva tipo 'cordón de zapato' (vessel loops trenzados con grapas) permite lograr cierre primario diferido en gran parte de los casos sin tensión; si los bordes no aproximan suavemente, un injerto cutáneo de espesor parcial es siempre más seguro que forzar un cierre que recree un nuevo síndrome compartimental.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un niño de 6 años operado de fractura supracondílea de húmero despierta muy agitado, llorando inconsolablemente y requiere tres dosis seguidas de morfina en dos horas aunque los dedos están rosados. ¿Qué sospechas?",
                        "respuesta": "Síndrome compartimental agudo incipiente del antebrazo (regla pediátrica de las tres A: ansiedad, agitación y aumento de requerimientos analgésicos); debes abrir de inmediato el vendaje hasta la piel y evaluar fasciotomía urgente.",
                    },
                },
            ],
            "guion": {
                "entrada": "El síndrome compartimental agudo es la urgencia donde esperar a tener 'certeza absoluta' con ausencia de pulsos significa llegar demasiado tarde. Hoy vamos a dominar el círculo de presión, el cálculo del delta P, los cuatro compartimentos de la pierna y la fasciotomía de dos incisiones.",
                "puentes": [
                    "Empecemos entendiendo el círculo vicioso de edema, presión tisular e isquemia microvascular.",
                    "Apliquemos ahora la resta decisiva: presión diastólica menos presión intracompartimental o delta P.",
                    "Distingamos con claridad qué hallazgos clínicos no permiten esperar una hora más.",
                    "Recorramos en detalle los cuatro compartimentos de la pierna y qué músculo estira cada uno.",
                    "Organicemos el protocolo de vigilancia seriada y cómo activar la llamada urgente al quirófano.",
                    "Aprendamos a calibrar y posicionar correctamente el medidor para obtener una lectura interpretable.",
                    "Practiquemos el cálculo del margen de perfusión y la lectura de tendencias.",
                    "Entremos a la fasciotomía descompresiva y la importancia de la segunda exploración.",
                    "Ampliemos nuestra mirada al antebrazo, el muslo, el pie y la regla pediátrica de las tres A.",
                    "Revisemos la técnica exacta de las dos incisiones en pierna para nunca olvidar el compartimento posterior profundo.",
                    "Cerremos con el manejo postfasciotomía: rabdomiólisis, protección renal y cierre diferido sin tensión.",
                ],
                "cierre": "Recuerda cuatro verdades del síndrome compartimental: el pulso palpable jamás lo descarta, delta P menor de treinta milímetros de mercurio o clínica florida significan fasciotomía inmediata, en niños manda la regla de las tres A y en la pierna siempre se abren los cuatro compartimentos.",
            },
        },
        "trauma-luxaciones": {
            "extra": [
                {
                    "titulo": "Lesiones óseas asociadas clásicas: Bankart, Hill-Sachs y Pipkin",
                    "rotulos": ["Hill-Sachs y Bankart en luxación anterior de hombro", "Luxación posterior de hombro: signo de la bombilla", "Fracturas de cabeza femoral (Pipkin) y cadera en menos de seis horas"],
                    "puntos": [
                        "En la luxación anterior de hombro (más de noventa y cinco por ciento de las luxaciones glenohumerales), busca en la radiografía postreducción dos lesiones clásicas por impacto: la fractura por impactación posterolateral de la cabeza humeral (lesión de Hill-Sachs) y la avulsión del borde anteroinferior de la glena (lesión de Bankart ósea), además de descartar rotura del manguito rotador en pacientes mayores de cuarenta años y evaluar siempre la sensibilidad del nervio axilar.",
                        "La luxación posterior de hombro —típica de convulsiones, descargas eléctricas o golpes frontales— se pasa por alto en hasta cincuenta por ciento de las urgencias porque la AP parece 'casi normal'. Sospecha siempre ante bloqueo completo de la rotación externa, busca el 'signo de la bombilla' (cabeza humeral redondeada en rotación interna fija) y el signo del borde vacío en la AP, y confirma siempre con proyección axilar o Velpeau.",
                        "En la luxación posterior de cadera (típica de choque frontal con rodilla contra el tablero, extremidad acortada en flexión, aducción y rotación interna), reducir la articulación en menos de seis horas disminuye drásticamente el riesgo de necrosis avascular de la cabeza femoral. Revisa siempre el nervio ciático antes y después de reducir, solicita TC postreducción para descartar fragmentos intraarticulares o fracturas de la pared posterior acetabular y cabeza femoral (clasificación de Pipkin) y confirma congruencia concéntrica.",
                    ],
                    "figura": fig("inf-nb3-cadera-fracturas", "Relación anatómica de la cabeza y el cuello femoral con la cápsula y sus vasos retinaculares, razón por la cual toda luxación de cadera exige reducción urgente en menos de seis horas."),
                },
                {
                    "titulo": "Luxación de rodilla: amenaza arterial oculta y reducción espontánea",
                    "rotulos": ["Clasificación de Schenck y luxaciones autorreducidas", "Índice tobillo-brazo (<0.9) frente a signos duros", "Lesión del nervio peroneo común y fijación temporal"],
                    "puntos": [
                        "Una luxación tibiofemoral de rodilla es una emergencia vascular encubierta: hasta cincuenta por ciento se reducen espontáneamente en la escena del accidente antes de llegar al hospital, por lo que una radiografía alineada NO descarta luxación previa. Sospecha luxación autorreducida siempre que una rodilla muestre inestabilidad grosera en dos o más ligamentos principales (clasificación de Schenck KD-I a KD-V) o tras trauma en paciente con obesidad mórbida (luxación de ultrabaja velocidad).",
                        "La arteria poplítea se lesiona en hasta veinte a treinta por ciento de las luxaciones de rodilla, a menudo como desgarro intimal que trombosa horas después con pulsos inicialmente palpables. Si hay signos duros de isquemia (pie frío, pálido, sin pulso tras reducir, hematoma expansivo) se va de inmediato a quirófano con cirugía vascular; si los pulsos están presentes, se mide el índice tobillo-brazo (ITB): si es menor de cero punto nueve se solicita angiotomografía inmediata, y si es mayor o igual a cero punto nueve se mantiene vigilancia vascular seriada hospitalaria por veinticuatro a cuarenta y ocho horas.",
                        "Explora también sistemáticamente el nervio peroneo común (lesionado en veinte a treinta por ciento por tracción en varo/posterolateral) documentando dorsiflexión del tobillo y del primer dedo antes y después de la reducción e inmovilización.",
                    ],
                    "figura": fig("inf-nb3-tobillo-orif", "Importancia de la reducción anatómica urgente y la protección cutánea y vascular en las grandes luxaciones de miembro inferior."),
                },
                {
                    "titulo": "Reducción segura con analgesia y criterios de reducción irreducible",
                    "rotulos": ["Nunca forzar contra espasmo muscular", "Qué hacer cuando dos intentos bien sedados fallan", "Checklist postreducción obligatorio"],
                    "puntos": [
                        "El secreto de una reducción cerrada elegante nunca es la fuerza bruta, sino la relajación muscular real mediante analgesia y sedación procedimental adecuada (o bloqueo intraarticular en hombro), tracción longitudinal suave y sostenida, y maniobras atraumáticas. Forzar una reducción con el paciente tenso produce fracturas iatrogénicas del cuello humeral o femoral.",
                        "Si tras uno o dos intentos técnicos correctos bajo sedación óptima la articulación no reduce suavemente o no queda completamente concéntrica en la radiografía de control, detente: existe interposición de cápsula, tendón, labrum o fragmento óseo que exige reducción abierta en quirófano.",
                        "Ninguna reducción termina al sentir el 'clic': completa siempre el checklist postreducción de cuatro pasos —reexploración neurovascular documentada, radiografías en dos proyecciones ortogonales confirmando congruencia sin fractura iatrogénica, inmovilización adecuada y valoración de TC en cadera, pelvis o codo complejo.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un paciente sufre una convulsión tónico-clónica y llega sujetándose el brazo derecho en aducción y rotación interna fija, incapaz de rotarlo hacia afuera. La AP muestra una cabeza humeral simétrica con forma de bombilla. ¿Qué diagnóstico sospechas y qué vista lo confirma?",
                        "respuesta": "Luxación posterior de hombro (signo de la bombilla en AP). Se confirma con una proyección axilar (o de Velpeau modificada) y tomografía si se sospecha fractura por impactación anterior (Hill-Sachs invertida).",
                    },
                },
            ],
            "guion": {
                "entrada": "Reducir una luxación traumática devuelve el alivio inmediato al paciente y salva piel, cartílago y arterias. Pero cada articulación tiene su técnica segura, sus trampas ocultas y su evaluación obligatoria antes y después del clic. Hoy las recorremos todas de hombro a tobillo.",
                "puentes": [
                    "Empecemos por lo que siempre debes explorar y documentar antes de tocar una articulación luxada.",
                    "Veamos cómo elegir la maniobra correcta según el patrón anatómico de cada luxación.",
                    "Revisemos el checklist obligatorio justo después de recuperar la alineación.",
                    "Organicemos al equipo, la sedación y los límites seguros antes de iniciar la maniobra.",
                    "Practiquemos la luxación anterior de hombro y la elegancia de la manipulación escapular.",
                    "Pasemos al codo posterior con tracción sostenida y comprobación de estabilidad en flexión.",
                    "Bajemos a la cadera posterior y el principio de Allis recordando el reloj de seis horas.",
                    "Analicemos la luxación tibiofemoral de rodilla y el peligro silencioso de la arteria poplítea.",
                    "Revisemos el tobillo luxado y por qué reducir protege la piel antes incluso de las placas.",
                    "Profundicemos ahora en Bankart, Hill-Sachs, el signo de la bombilla de la luxación posterior de hombro y la TC postreducción en cadera.",
                    "Reforcemos el protocolo vascular del índice tobillo-brazo y las luxaciones autorreducidas de rodilla.",
                    "Cerremos con las reglas de relajación muscular, cuándo detener intentos cerrados y el checklist final postreducción.",
                ],
                "cierre": "Reduce con sedación y suavidad, nunca con fuerza bruta; busca luxación posterior de hombro ante bloqueo de rotación externa, reduce toda cadera en menos de seis horas y vigila la arteria poplítea en toda rodilla inestable incluso si llegó reducida.",
            },
        },
        "trauma-embolia-vascular": {
            "extra": [
                {
                    "titulo": "Fisiopatología dual del síndrome de embolia grasa y diagnóstico diferencial",
                    "rotulos": ["Teoría mecánica frente a teoría bioquímica", "Triada clásica a las 24–72 horas y signo de las petequias", "Diferenciar embolia grasa de tromboembolia pulmonar y trauma craneal"],
                    "puntos": [
                        "El síndrome de embolia grasa (SEG) aparece habitualmente entre doce y setenta y dos horas tras fracturas de huesos largos (especialmente fémur y pelvis) o procedimientos intramedulares. Dos mecanismos actúan juntos: la teoría mecánica (glóbulos de grasa medular entran a sinusoides venosos desgarrados y ocluyen capilares pulmonares y sistémicos) y la teoría bioquímica (lipasas degradan la grasa en ácidos grasos libres tóxicos que dañan el endotelio capilar pulmonar y desencadenan distrés respiratorio y coagulopatía).",
                        "La tríada clásica combina hipoxemia/taquipnea (es el hallazgo más temprano y frecuente, presente en más de setenta y cinco por ciento), alteración neurológica fluctuante (confusión, somnolencia o focalidad transitoria sin lesión estructural en TC cerebral) y exantema petequial no blanqueable en conjuntivas, mucosa oral, cuello anterior y pliegues axilares (presente en veinte a cincuenta por ciento y muy específico).",
                        "En la guardia debes diferenciar el SEG de una tromboembolia pulmonar (TEP suele aparecer más tarde tras días de inmovilización y se confirma por angio-TC pulmonar), de un traumatismo craneoencefálico tardío (descartado con TC de cráneo) y de choque séptico. No existe un antídoto farmacológico específico: los esteroides rutinarios no están establecidos universalmente y la heparina no sirve; el tratamiento es soporte respiratorio intensivo (oxígeno hasta ventilación protectora), reanimación cuidadosa y prevención mediante fijación precoz de las fracturas de huesos largos.",
                    ],
                    "figura": fig("inf-nb3-femur-fuerzas", "La estabilización temprana de fracturas de huesos largos como el fémur es la medida preventiva más eficaz frente al síndrome de embolia grasa."),
                },
                {
                    "titulo": "Lesión arterial traumática: signos duros, signos blandos y ventana de seis horas",
                    "rotulos": ["Seis horas de isquemia caliente para salvar la extremidad", "Signos duros directos a quirófano frente a signos blandos con ITB", "Secuencia quirúrgica: derivación temporal (shunt), hueso y reparación definitiva"],
                    "puntos": [
                        "El músculo esquelético tolera aproximadamente seis horas de isquemia caliente completa antes de sufrir necrosis masiva irreversible. Por ello, ante signos duros de lesión arterial —hemorragia pulsátil activa, hematoma expansivo, soplo o frémito palpable, o extremidad fría, pálida y sin pulso distal que NO recupera perfusión inmediatamente al alinear la fractura o reducir la luxación— el paciente va directo a quirófano con cirugía vascular sin demorar horas en estudios de imagen.",
                        "Ante signos blandos (antecedente de sangrado importante en la escena, hematoma estable no expansivo, herida o fractura próxima a un trayecto arterial mayor, déficit nervioso adyacente o pulso asimétrico disminuido), mide el índice tobillo-brazo (ITB = presión sistólica en el tobillo lesionado dividida entre la presión sistólica braquial más alta): un ITB menor de cero punto nueve exige angiotomografía urgente.",
                        "Cuando coexisten isquemia arterial crítica y una fractura inestable (por ejemplo, fractura supracondílea de fémur o meseta tibial con lesión poplítea), la secuencia coordinada moderna usa primero una derivación vascular temporal (shunt intraluminal) para restaurar de inmediato el flujo sanguíneo en minutos, después traumatología estabiliza rápidamente el hueso con fijador externo o placa para que el injerto vascular definitivo no se desgarre al manipular el hueso, luego cirugía vascular realiza el injerto definitivo de vena safena y al final se realiza fasciotomía profiláctica de los cuatro compartimentos por el síndrome de reperfusión.",
                    ],
                    "figura": fig("bases-nb3-compartimentos-pierna", "Por qué tras revascularizar una extremidad isquémica (>4–6 h) es obligatoria la fasciotomía profiláctica de los compartimentos para evitar síndrome compartimental por reperfusión."),
                },
                {
                    "titulo": "Uso correcto del torniquete de control de hemorragia y fasciotomía por reperfusión",
                    "rotulos": ["Torniquete táctico en hemorragia exanguinante de extremidad", "Registrar la hora exacta y evitar falsas seguridades", "Vigilancia postoperatoria del injerto vascular"],
                    "puntos": [
                        "En una hemorragia arterial catastrófica de extremidad que no cede con presión directa firme, colocar un torniquete táctico comercial cinco a ocho centímetros proximal a la herida (nunca sobre una articulación) ajustado hasta detener por completo el sangrado y el pulso distal salva la vida en segundos. Anota siempre la hora exacta de aplicación con marcador sobre el torniquete y la frente del paciente.",
                        "Una vez que cirugía vascular restaura el flujo tras más de cuatro a seis horas de isquemia, el reingreso brusco de sangre produce edema masivo por daño endotelial capilar: realizar fasciotomía profiláctica en el mismo tiempo quirúrgico evita perder el injerto y el músculo por síndrome compartimental post-reperfusión.",
                        "En las primeras cuarenta y ocho horas postoperatorias, vigila cada hora señales Doppler de pulsos distales, temperatura, llenado capilar, diuresis y potasio sérico, manteniendo comunicación directa entre traumatología y cirugía vascular.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un paciente llega con fractura desplazada de fémur distal y pie frío, pálido y sin pulso que persiste sin flujo tras alinear la fractura, con cuatro horas de evolución desde el accidente. ¿Cuál es la secuencia quirúrgica óptima entre traumatología y cirugía vascular?",
                        "respuesta": "Ir directo a quirófano sin perder tiempo en estudios lentos: colocar primero un shunt vascular temporal para restaurar perfusión inmediata, luego estabilizar el hueso (fijador externo o fijación rápida), realizar reparación vascular definitiva y completar fasciotomía profiláctica por reperfusión.",
                    },
                },
            ],
            "guion": {
                "entrada": "Dos emergencias distintas pueden amenazar la vida o la extremidad después de una fractura de hueso largo o una luxación de rodilla: un deterioro respiratorio y neurológico a las cuarenta y ocho horas por embolia grasa, o un pie frío y sin pulso por lesión arterial. Hoy aprenderás a reconocer ambas a tiempo.",
                "puentes": [
                    "Empecemos reconociendo el patrón sistémico típico del síndrome de embolia grasa.",
                    "Veamos cómo usar los criterios de Gurd como guía clínica sin esperar a que aparezcan todos.",
                    "Pasemos ahora a la otra gran urgencia: identificar una amenaza arterial en minutos.",
                    "Comparemos ambos escenarios en la guardia para no confundir prioridades.",
                    "Construyamos juntos una hipótesis diagnóstica aplicando los criterios de Gurd en un caso.",
                    "Organicemos el soporte respiratorio y el diagnóstico diferencial frente a tromboembolia pulmonar.",
                    "Practiquemos el cálculo exacto del índice tobillo-brazo cuando el paciente está estable.",
                    "Coordinemos el trabajo conjunto entre traumatología y cirugía vascular para restaurar el flujo y fijar el hueso.",
                    "Profundicemos en las teorías mecánica y bioquímica de la embolia grasa y por qué la fijación precoz es la mejor prevención.",
                    "Repasemos signos duros frente a blandos, la ventana de seis horas y el papel del shunt vascular temporal.",
                    "Cerremos con el uso salvavidas del torniquete táctico y la fasciotomía obligatoria tras reperfusión prolongada.",
                ],
                "cierre": "Llévate dos reglas claras de urgencias: ante hipoxemia, confusión y petequias tras fractura de fémur piensa en embolia grasa y brinda soporte inmediato; ante pie frío sin pulso tras alinear, no pierdas tiempo en ITB ni esperas —shunt vascular, estabilidad ósea, reparación definitiva y fasciotomía profiláctica.",
            },
        },
    }

    for t in data:
        u = updates.get(t["slug"])
        if u:
            t["minutos"] = 22
            t["resumen"]["secciones"].extend(u["extra"])
            t["guion"] = u["guion"]

    path.write_bytes((json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print("OK: Bloque 4 actualizado a ~2,000+ palabras y guiones didácticos v4.")


if __name__ == "__main__":
    upgrade_b4()
