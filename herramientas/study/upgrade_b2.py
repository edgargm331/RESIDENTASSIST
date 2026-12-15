"""Actualiza Bloque 2 (Semiología, Imagenología y Evaluación Clínica Ortopédica)
a ~1,950-2,100 palabras/tema con secciones clínicas profundas y guiones didácticos v4,
preservando intactas las secciones, laboratorios y créditos Wikimedia existentes.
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


def upgrade_b2() -> None:
    path = GALERIA / "tyo-r1-b2.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    updates = {
        "evaluacion-historia-ortopedica": {
            "extra": [
                {
                    "titulo": "Banderas rojas sistémicas en la consulta ortopédica de primer contacto",
                    "rotulos": ["Dolor nocturno que despierta y sospecha neoplásica", "Fiebre, pérdida de peso e infección oculta", "Síndrome de cauda equina: emergencia medular absoluta"],
                    "puntos": [
                        "No todo dolor musculoesquelético en consulta externa es mecánico o degenerativo. El dolor óseo profundo, constante y progresivo que empeora por la noche y despierta al paciente sin relacionarse con la carga física obliga a buscar lesión tumoral primaria o metastásica (especialmente ante antecedente de cáncer de mama, próstata, pulmón, riñón o tiroides).",
                        "Fiebre, escalofríos, sudoración nocturna, pérdida ponderal inexplicada, inmunosupresión o uso de drogas intravenosas junto con dolor articular o vertebral son banderas rojas de artritis séptica, osteomielitis o espondilodiscitis; solicitar biometría, PCR, VSG e imagen temprana evita diagnósticos tardíos devastadores.",
                        "En cualquier paciente con lumbalgia debes preguntar dirigidamente por retención urinaria aguda, incontinencia fecal, anestesia en silla de montar en periné y debilidad progresiva bilateral en piernas: estos datos integran el síndrome de cauda equina, una emergencia quirúrgica de descompresión medular urgente tras resonancia magnética inmediata.",
                    ],
                    "figura": fig("infec-nb3-artritis-septica", "Correlación clínica entre señales de alarma sistémicas y patología osteoarticular urgente que nunca debe pasar como dolor mecánico simple."),
                },
                {
                    "titulo": "Documentación reproducible de la marcha, dismetría y ejes",
                    "rotulos": ["Marcha antiálgica frente a Trendelenburg y estepaje", "Medición de longitud real frente a aparente", "Descripción limpia de varo, valgo y recurvatum"],
                    "puntos": [
                        "Observar caminar al paciente desde que entra al consultorio aporta información inmediata: la marcha antiálgica acorta la fase de apoyo sobre el lado doloroso; la marcha de Trendelenburg inclina la pelvis hacia el lado contralateral por debilidad del glúteo medio (o inestabilidad de cadera); y el estepaje eleva exageradamente rodilla y cadera para no arrastrar un pie caído por déficit del peroneo común o raíz L5.",
                        "Al medir discrepancia de longitud de miembros inferiores con cinta métrica, distingue longitud real (desde la espina ilíaca anterosuperior hasta el maléolo medial) de longitud aparente (desde el ombligo hasta el maléolo medial, alterada por oblicuidad pélvica o contractura en aducción de cadera), colocando siempre ambas caderas en posición simétrica.",
                        "Para evitar confusiones en el pase de visita, recuerda la convención universal de desviaciones angulares: varo significa que el segmento distal apunta hacia la línea media del cuerpo (rodillas en paréntesis), mientras valgo significa que el segmento distal se aleja de la línea media (rodillas en X). Anota siempre grados estimados y comparación bilateral.",
                    ],
                    "figura": fig("bases-nb3-compartimentos-pierna", "Relación entre la exploración sistemática de fuerza distal, ejes y estado neurovascular basal en el miembro inferior."),
                },
                {
                    "titulo": "Errores de interrogatorio y exploración que debes evitar como R1",
                    "rotulos": ["Omitir mecanismo exacto y comorbilidades óseas", "Confundir debilidad por dolor con parálisis real", "Firmar notas con abreviaturas ambiguas de lateralidad"],
                    "puntos": [
                        "Preguntar únicamente '¿dónde le duele?' deja fuera datos que cambian por completo el tratamiento: altura de la caída, velocidad del impacto, si caminó después del golpe, diabetes, tabaquismo, uso de esteroides, anticoagulantes, bifosfonatos y nivel funcional previo (si caminaba independiente o con andadera).",
                        "Cuando el dolor impide valorar fuerza en una escala de Daniels/MRC, registra explícitamente 'fuerza limitada por dolor' en lugar de anotar '0/5' o 'normal': un registro falso de parálisis dispara alertas innecesarias y un registro falso de 'normal' oculta lesiones reales.",
                        "Finalmente, cumple a rajatabla la NOM-004 en cada nota de urgencias y consulta: fecha, hora, lateralidad escrita con palabra completa ('derecho' o 'izquierdo'), estado neurovascular distal basal y postprocedimiento, plan claro y nombre con firma.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un paciente de 55 años consulta por lumbalgia de tres días y al interrogatorio dirigido refiere dificultad para orinar desde anoche y adormecimiento en el periné. ¿Qué síndrome sospechas y cuál es la conducta?",
                        "respuesta": "Síndrome de cauda equina. Es una urgencia neuroquirúrgica/ortopédica absoluta: requiere exploración sensitiva perineal, tacto/tono rectal, resonancia magnética de columna lumbar inmediata y descompresión quirúrgica urgente.",
                    },
                },
            ],
            "guion": {
                "entrada": "Una buena historia clínica ortopédica resuelve más de la mitad del diagnóstico antes de mirar una sola radiografía. Hoy vamos a convertir el interrogatorio, la goniometría, la fuerza muscular y el registro neurovascular bajo la NOM-004 en una rutina rápida, ordenada y comparable entre turnos.",
                "puentes": [
                    "Empecemos ordenando el relato del paciente en una secuencia clara que revele el mecanismo lesional.",
                    "Distingamos ahora entre arco de movimiento articular y fuerza muscular real para no mezclar hallazgos.",
                    "Antes de tocar una fractura o colocar una férula, establezcamos siempre una línea de base neurovascular distal.",
                    "Transformemos el motivo de consulta en una línea de tiempo clínica útil para el pase de visita.",
                    "Apliquemos una estructura sistemática de exploración con salidas de seguridad cuando aparece dolor intenso.",
                    "Practiquemos la medición precisa del codo con goniómetro usando referencias óseas reproducibles.",
                    "Afinemos la escala de fuerza de Daniels para separar una parálisis real de una prueba limitada por dolor.",
                    "Veamos cómo entregar un examen neurovascular comparable entre distintos médicos de guardia.",
                    "Revisemos los requisitos obligatorios de la nota clínica en consulta y urgencias según la NOM-004.",
                    "Sumemos ahora las banderas rojas sistémicas —neoplasia, infección y cauda equina— que jamás debes pasar por alto.",
                    "Afiancemos la lectura rápida de la marcha, la discrepancia de longitud y las desviaciones en varo y valgo.",
                    "Cerremos con los tres errores más comunes del interrogatorio de R1 y cómo prevenirlos desde tu primera guardia.",
                ],
                "cierre": "Una nota ortopédica excelente responde siempre qué pasó, qué encontraste en ejes, movilidad, fuerza y perfusión antes y después de actuar, y descarta las banderas rojas sistémicas con claridad y apego a la NOM-004.",
            },
        },
        "evaluacion-exploracion-regional": {
            "extra": [
                {
                    "titulo": "Maniobras del manguito rotador e inestabilidad de hombro en consulta",
                    "rotulos": ["Jobe (lata vacía) y caída del brazo para supraespinoso", "Rotación externa resistida y signo de retraso para infraespinoso", "Belly-press, lift-off y aprehensión anterior"],
                    "puntos": [
                        "Tras descartar rigidez pasiva (hombro congelado), explora cada tendón del manguito de manera aislada: la prueba de Jobe (elevación a noventa grados en el plano escapular con rotación interna) busca debilidad o dolor del supraespinoso; recuerda que la debilidad real —no solo el dolor— predice mejor una rotura de espesor completo.",
                        "La rotación externa contra resistencia con el codo pegado al costado evalúa al infraespinoso y al redondo menor; si al soltar la muñeca colocada en rotación externa máxima el brazo cae hacia adentro (signo de retraso en rotación externa o external rotation lag sign), la sospecha de rotura posterosuperior masiva es altísima. Para el subescapular usa la prueba de presión abdominal (belly-press) o despegar la mano de la espalda (lift-off).",
                        "En jóvenes con historia de luxación o subluxación glenohumeral, realiza la prueba de aprehensión en decúbito supino (abducción a noventa grados y rotación externa progresiva): es positiva solo si aparece sensación de inminente salida del hombro —no dolor inespecífico— y se confirma si la aprehensión desaparece al empujar suavemente la cabeza humeral hacia posterior (prueba de recolocación de Jobe).",
                    ],
                    "figura": fig("bases-nb3-deltopectoral", "Referencias anatómicas del hombro anterior que ayudan a correlacionar cada maniobra exploratoria con su tendón o estabilizador capsulolabral."),
                },
                {
                    "titulo": "Meniscos, ligamentos colaterales y pivote en la exploración de rodilla",
                    "rotulos": ["Dolor en interlínea articular y prueba de Thessaly/McMurray", "Bostezo en valgo y varo a cero y treinta grados", "Cajón posterior y signo de caída tibial (posterior sag)"],
                    "puntos": [
                        "En lesiones meniscales, la sensibilidad puntual a la palpación de la interlínea articular combinada con la prueba de McMurray (rotación y extensión desde flexión) o Thessaly (rotación controlada apoyado sobre la rodilla en veinte grados de flexión) orienta el diagnóstico con mucha mayor fiabilidad que un solo signo aislado.",
                        "Para evaluar los ligamentos colaterales, aplica estrés en valgo (colateral medial) y varo (colateral lateral) primero a treinta grados de flexión para aislar cada ligamento y después en extensión completa a cero grados: una apertura franca en extensión completa indica lesión combinada grave que involucra la cápsula posterior y al menos un ligamento cruzado.",
                        "Antes de hacer una prueba de Lachman o cajón anterior, mira siempre el perfil lateral de ambas rodillas flexionadas a noventa grados: si la tuberosidad tibial se hunde hacia posterior (signo de caída posterior o posterior sag), existe rotura del ligamento cruzado posterior; ignorar ese hundimiento produce un falso Lachman positivo al simplemente devolver la tibia a su punto neutro.",
                    ],
                    "figura": fig("bases-nb3-artroscopia-rodilla", "Correlación entre las maniobras de exploración clínica de rodilla y las estructuras meniscales, condrales y ligamentarias intraarticulares."),
                },
                {
                    "titulo": "Columna cervical y lumbar: Spurling, Lasègue y valoración neurológica rápida",
                    "rotulos": ["Prueba de Spurling y signo de Lhermitte en cuello", "Elevación de pierna recta (Lasègue) y Lasègue cruzado", "Clonus y Babinski para descartar mielopatía"],
                    "puntos": [
                        "En radiculopatía cervical, la prueba de Spurling (extensión suave, inclinación hacia el lado sintomático y compresión axial moderada) estrecha el foramen intervertebral y reproduce el dolor irradiado siguiendo el dermatoma correspondiente al brazo. Jamás la realices si sospechas fractura, inestabilidad cervical o mielopatía.",
                        "En radiculopatía lumbar por hernia discal L4–L5 o L5–S1, la prueba de elevación de la pierna recta (Lasègue) es positiva únicamente cuando reproduce dolor radicular irradiado por debajo de la rodilla entre treinta y setenta grados de elevación (no simple tirantez isquiotibial posterior), y mejora al flexionar la rodilla; un Lasègue cruzado positivo al elevar la pierna sana es altamente específico de compresión discal significativa.",
                        "Por último, nunca olvides explorar signos de neurona motora superior —hiperreflexia, clonus aquíleo sostenido, signo de Babinski y signo de Hoffmann en la mano— en todo paciente con torpeza manual o inestabilidad de marcha para no pasar por alto una mielopatía cervical compresiva.",
                    ],
                    "ejercicio": {
                        "pregunta": "Al explorar una rodilla lesionada en accidente de moto, observas la tuberosidad tibial hundida posteriormente en flexión de 90°. ¿Qué ligamento está lesionado y qué trampa diagnóstica debes evitar?",
                        "respuesta": "Está roto el ligamento cruzado posterior (signo de posterior sag). Debes evitar interpretarlo como un falso signo de Lachman o cajón anterior positivo cuando la tibia simplemente regresa desde atrás hacia su posición neutra.",
                    },
                },
            ],
            "guion": {
                "entrada": "Cada maniobra ortopédica pone en tensión una estructura anatómica concreta, pero solo sirve si sabes qué esperar antes de tocar al paciente y separas dolor inespecífico de laxitud real. Hoy recorremos de hombro a tobillo y columna las maniobras clave que usarás en cada consulta.",
                "puentes": [
                    "Antes de provocar ningún síntoma, establezcamos las reglas de orden y comparación bilateral.",
                    "Veamos el mapa rápido de las tres articulaciones principales del miembro superior.",
                    "Hagamos lo mismo en el miembro inferior: cadera, rodilla y tobillo.",
                    "Aterricemos en el hombro con el arco doloroso y cómo interpretarlo sin apresurarse.",
                    "Pasemos al codo y la carga específica sobre el origen extensor lateral.",
                    "Bajemos a la muñeca con la prueba de Phalen y la correlación de síntomas medianos.",
                    "Exploremos la cadera y la provocación anterior con FADIR sin olvidar la movilidad pasiva.",
                    "Dominemos la rodilla con la técnica exacta de la prueba de Lachman para el cruzado anterior.",
                    "Revisemos en el tobillo el cajón anterior y cómo sujetar la tibia sin falsos negativos.",
                    "Profundicemos ahora en el manguito rotador y la aprehensión-recolocación en inestabilidad de hombro.",
                    "Sumemos meniscos, ligamentos colaterales y la trampa del cruzado posterior en la rodilla.",
                    "Cerremos con las maniobras esenciales de columna cervical y lumbar para distinguir radiculopatía de mielopatía.",
                ],
                "cierre": "Compara siempre con el lado sano, observa primero la movilidad pasiva antes de las pruebas especiales, revisa el hundimiento tibial posterior antes de Lachman y busca signos de neurona motora superior cuando haya torpeza o alteración de la marcha.",
            },
        },
        "evaluacion-radiologia-fracturas": {
            "extra": [
                {
                    "titulo": "Lectura sistemática ABCS y reglas de oro para evitar fracturas ocultas",
                    "rotulos": ["Método ABCS: alineación, hueso, cartílago y partes blandas", "Efecto de satisfacción de la búsqueda", "Proyecciones especiales indispensables en guardia"],
                    "puntos": [
                        "Para no omitir hallazgos sutiles en la guardia nocturna, lee toda radiografía musculoesquelética siguiendo siempre el orden ABCS: A de Alineación y congruencia articular (arcos de Gilula, línea de Shenton en cadera, línea radiocapitelar en codo); B de Bone o hueso siguiendo cada cortical de extremo a extremo sin despegar la vista; C de Cartílago evaluando amplitud simétrica de las interlíneas articulares; y S de Soft tissues o partes blandas buscando derrames, almohadillas grasas elevadas, lipohemartrosis o gas subcutáneo.",
                        "Uno de los sesgos cognitivos más peligrosos en radiología de urgencias es la 'satisfacción de la búsqueda': encontrar una fractura obvia en la placa y dejar de revisar el resto de la imagen, pasando por alto una segunda fractura, una luxación asociada o un cuerpo extraño. Sigue revisando siempre los cuatro bordes de la radiografía hasta el final.",
                        "Recuerda pedir vistas complementarias cuando la anatomía estándar oculta trazos: proyección axilar o Velpeau en hombro para luxación posterior, serie de escafoides con desviación cubital en muñeca, proyección de mortaja en tobillo, oblicuas de Judet en acetábulo y proyección de Broden o axial de Harris en calcáneo.",
                    ],
                    "figura": fig("sup-nb3-radio-distal", "Ejemplo de lectura geométrica sistemática comparando alineación sagital, escalón articular y desplazamiento cortical en proyecciones ortogonales."),
                },
                {
                    "titulo": "Fracturas pediátricas: clasificación de Salter-Harris y signos indirectos",
                    "rotulos": ["Regla mnemotécnica SALTR para las cinco lesiones fisarias", "Fracturas en tallo verde, torus y deformación plástica", "Riesgo de barra fisaria y seguimiento obligado"],
                    "puntos": [
                        "En niños y adolescentes el cartílago de crecimiento (fisis) es biomecánicamente más débil que los ligamentos, por lo que los esguinces verdaderos son raros y las fracturas fisarias frecuentes. La clasificación de Salter-Harris ordena los trazos con el acrónimo clásico SALTR: tipo uno atraviesa solo la fisis (Straight across), tipo dos sale hacia la metáfisis dejando el fragmento de Thurston-Holland (Above, el más frecuente ~75 %), tipo tres cruza la fisis hacia la epífisis e invade la articulación (Lower), tipo cuatro atraviesa metáfisis, fisis y epífisis (Through everything) y tipo cinco comprime o aplasta la fisis (ERasure/crush).",
                        "Además, el hueso infantil elástico produce patrones exclusivos: fractura en torus o rodete (compresión estable de una cortical sin ruptura completa, manejable con férula corta), fractura en tallo verde (ruptura de la cortical de tensión con cortical opuesta doblada) y deformación plástica (incurvación sin línea de fractura visible).",
                        "Los tipos tres y cuatro de Salter-Harris son intraarticulares y atraviesan la capa germinal de la fisis, por lo que exigen reducción anatómica estricta para prevenir tanto artrosis precoz como la formación de un puente óseo (barra fisaria) que detenga o angule el crecimiento longitudinal.",
                    ],
                    "figura": fig("infec-nb3-osteomielitis", "Referencia visual de la anatomía epifisaria, fisaria y metafisaria en el esqueleto inmaduro, base para interpretar la clasificación de Salter-Harris."),
                },
                {
                    "titulo": "Cómo presentar una radiografía en cinco frases frente al adscrito",
                    "rotulos": ["Estructura oral impecable en el pase de visita", "Evitar adjetivos vagos y cuantificar desplazamientos", "Integrar fractura, partes blandas y paciente"],
                    "puntos": [
                        "Presentar una radiografía de forma estructurada en treinta segundos demuestra dominio clínico inmediato. Sigue siempre seis datos en orden: primero tipo de estudio, proyecciones y lateralidad; segundo hueso y segmento anatómico (proximal, diafisario medio, distal, intra o extraarticular); tercero patrón del trazo (transverso, oblicuo, espiroideo, conminuto, segmentario); cuarto desplazamiento del fragmento DISTAL respecto al proximal (traslación en porcentaje o milímetros, angulación en grados y dirección del ápice o del fragmento distal, acortamiento y rotación); quinto integridad articular y lesiones asociadas; y sexto si es cerrada o expuesta más estado neurovascular.",
                        "Evita siempre la confusión de decir simplemente 'angulada hacia medial' sin aclarar si te refieres a la dirección del ápice de la fractura o a la dirección del fragmento distal: especificar 'varo de quince grados con ápice lateral' elimina toda ambigüedad en el equipo quirúrgico.",
                        "Finalmente, nunca presentes una radiografía aislada del paciente: concluye siempre con edad, ocupación, comorbilidades clave y propuesta inicial de manejo conservador o quirúrgico.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un niño de 10 años cae sobre la muñeca y la radiografía muestra un trazo que atraviesa la fisis distal del radio y se extiende proximalmente hacia la metáfisis formando un fragmento triangular dorsal. ¿Qué tipo de Salter-Harris es?",
                        "respuesta": "Salter-Harris tipo II (el más frecuente en pediatría); el fragmento metafisario triangular recibe el nombre de signo de Thurston-Holland y suele tener excelente pronóstico de crecimiento tras reducción cerrada.",
                    },
                },
            ],
            "guion": {
                "entrada": "Saber leer y describir una radiografía con precisión geométrica es el idioma oficial de la traumatología. Hoy vamos a pasar de mirar una placa de forma intuitiva a describir trazos, desplazamientos, clasificación AO/OTA y lesiones fisarias como un residente experimentado.",
                "puentes": [
                    "Empecemos por observar la radiografía antes de ponerle etiquetas apresuradas.",
                    "Aprendamos a describir con precisión qué se rompió y hacia dónde se desplazó antes de clasificar.",
                    "Entendamos cómo elegir una clasificación que realmente ayude a decidir tratamiento.",
                    "Practiquemos con una radiografía real de tibia y peroné buscando todas las lesiones visibles.",
                    "Comprobemos por qué dos proyecciones ortogonales cambian por completo lo que parecía alineado.",
                    "Distingamos los cuatro patrones clásicos del trazo y qué mecanismo mecánico los produjo.",
                    "Separemos traslación, angulación y longitud para comunicar medidas exactas sin confusión.",
                    "Apliquemos la lógica AO/OTA al radio distal usando una sola pregunta anatómica clave.",
                    "Veamos cómo cambian las letras A, B y C al pasar de un extremo articular a la diáfisis tibial.",
                    "Incorporemos el método sistemático ABCS para nunca caer en el sesgo de satisfacción de la búsqueda.",
                    "Sumemos las fracturas pediátricas y el acrónimo de Salter-Harris que debes dominar en urgencias.",
                    "Cerremos practicando cómo presentar cualquier radiografía en cinco frases impecables frente al adscrito.",
                ],
                "cierre": "Lee siempre en orden ABCS, pide dos vistas ortogonales incluyendo las dos articulaciones vecinas, describe el fragmento distal con medidas claras y recuerda revisar las fisis en todo paciente pediátrico.",
            },
        },
        "evaluacion-imagen-musculoesqueletica": {
            "extra": [
                {
                    "titulo": "Indicaciones exactas de TC, RM y ultrasonido en urgencias y consulta",
                    "rotulos": ["Cuándo la tomografía es imbatible", "Cuándo la resonancia magnética es irremplazable", "Fortalezas y límites del ultrasonido musculoesquelético"],
                    "puntos": [
                        "Elegir el estudio correcto ahorra horas, dinero y radiación al paciente. La tomografía computarizada (TC) con cortes finos y reconstrucción multiplanar y 3D es el estándar de oro para geometría ósea compleja: fracturas intraarticulares (meseta tibial, pilón, calcáneo, acetábulo, húmero proximal complejo, radio distal AO tipo C), sospecha de luxación esternoclavicular posterior (con contraste IV), confirmación de consolidación frente a seudoartrosis y valoración de osteoma osteoide.",
                        "La resonancia magnética (RM) es insustituible para médula ósea y partes blandas profundas: fracturas ocultas de cadera, escafoides o por estrés, roturas de meniscos, ligamentos cruzados y manguito rotador, osteonecrosis temprana, osteomielitis aguda en sus primeros días, abscesos epidurales, cauda equina y estadificación local de tumores musculoesqueléticos (siempre antes de la biopsia).",
                        "El ultrasonido musculoesquelético destaca por ser económico, libre de radiación, portátil y dinámico: permite confirmar derrame articular de cadera en niños febriles, guiar artrocentesis e infiltraciones, evaluar roturas tendinosas superficiales (Aquiles, supraespinoso, bíceps) y detectar cuerpos extraños radiolúcidos como madera o espinas, siendo su principal límite la dependencia del operador y la imposibilidad de ver a través de la cortical ósea.",
                    ],
                    "figura": fig("infec-nb3-osteomielitis", "Correlación de edema medular y colecciones subperiósticas donde la resonancia magnética supera ampliamente a la radiografía simple inicial."),
                },
                {
                    "titulo": "Cómo leer secuencias básicas de RM (T1, T2, STIR/DP Fat-Sat) sin perderte",
                    "rotulos": ["Clave rápida: mira la grasa y el agua", "Por qué T1 manda en anatomía y médula ósea", "Por qué las secuencias sensibles a líquido detectan casi toda patología"],
                    "puntos": [
                        "Para identificar en dos segundos qué secuencia de resonancia estás mirando, revisa la grasa subcutánea y el líquido articular (o líquido cefalorraquídeo): en T1 la grasa brilla blanca y el agua se ve oscura; en T2 el agua brilla blanca y la grasa también es relativamente brillante; y en secuencias con supresión grasa (STIR o densidad protónica Fat-Sat) la grasa se apaga en negro mientras el agua, el edema óseo y la inflamación brillan intensamente en blanco.",
                        "Las secuencias ponderadas en T1 son las mejores para la anatomía fina y para confirmar fracturas ocultas o reemplazo tumoral de la médula grasa normal (donde el tumor o la línea de fractura reemplazan el brillo graso por señal oscura).",
                        "Las secuencias STIR o DP con supresión grasa funcionan como la 'alarma de incendio' de la resonancia musculoesquelética: un edema óseo, un desgarro ligamentario, una contusión ósea por pivote de LCA o una infección precoz resaltan de inmediato como manchas blancas brillantes sobre el hueso oscuro.",
                    ],
                    "figura": fig("bases-nb3-artroscopia-rodilla", "Integración clínico-imagenológica entre hallazgos en secuencias de resonancia de rodilla y la anatomía directa del cartílago y meniscos."),
                },
                {
                    "titulo": "Seguridad en imagen: radiación, contraindicaciones de RM y contraste",
                    "rotulos": ["Contraindicaciones absolutas y seguridad con implantes ortopédicos", "Cuándo pedir contraste intravenoso (gadolinio) o artro-RM", "Tratar al paciente, nunca solo un hallazgo incidental"],
                    "puntos": [
                        "Antes de solicitar una resonancia magnética verifica siempre el cuestionario de seguridad: marcapasos no compatibles, clips vasculares cerebrales ferromagnéticos antiguos, implantes cocleares o fragmentos metálicos intraoculares son contraindicaciones críticas. En cambio, la gran mayoría de placas, tornillos, clavos y prótesis ortopédicas modernas de titanio o acero no ferromagnético son seguras en equipos de uno punto cinco a tres teslas, aunque producen artefacto metálico local que disminuye usando secuencias de reducción de artefacto metálico (MARS).",
                        "El contraste intravenoso con gadolinio se reserva para preguntas concretas: diferenciar absceso necrótico (realce en anillo) de flemón en infecciones, caracterizar tumores de partes blandas u óseos y valorar viabilidad tisular; la artro-RM (contraste intraarticular) mejora la detección de desgarros del labrum glenoideo y acetabular. Confirma siempre función renal adecuada antes de contrastes yodados o gadolinio.",
                        "Por último, recuerda la regla clínica fundamental de la imagen avanzada: personas sanas asintomáticas mayores de cincuenta años tienen con frecuencia desgarros meniscales degenerativos, protrusiones discales o tendinosis del manguito en la RM; toda imagen debe correlacionarse estrictamente con la exploración física antes de proponer cirugía.",
                    ],
                    "ejercicio": {
                        "pregunta": "Observas una resonancia de rodilla donde la grasa subcutánea es completamente negra y una zona de edema óseo en el cóndilo femoral brilla intensamente en blanco. ¿Qué tipo de secuencia estás mirando?",
                        "respuesta": "Una secuencia sensible a líquido con supresión grasa (como densidad protónica Fat-Sat o STIR), ideal para detectar edema óseo, fracturas ocultas, inflamación y lesiones ligamentarias.",
                    },
                },
            ],
            "guion": {
                "entrada": "Cuando la radiografía simple ya no responde tu pregunta clínica, elegir entre tomografía, resonancia magnética y ultrasonido marca la diferencia entre un diagnóstico exacto y perder tiempo valioso. Hoy aprenderás a comparar los tres métodos con imágenes clínicas reales y criterios prácticos de guardia.",
                "puentes": [
                    "Empecemos definiendo el terreno donde la tomografía computarizada es insuperable.",
                    "Pasemos ahora a la resonancia magnética y su contraste tisular único.",
                    "Veamos qué aporta el ultrasonido en tiempo real cuando el síntoma aparece al moverse.",
                    "Analicemos una radiografía de perfil de muñeca con fragmento marginal.",
                    "Comparemos esa misma muñeca con su reconstrucción tridimensional por tomografía.",
                    "Entremos a la rodilla revisando una resonancia ponderada en T1.",
                    "Cambiemos ahora a una secuencia con supresión grasa para ver cómo salta a la vista el edema.",
                    "Observemos una ecografía longitudinal real del tendón del supraespinoso.",
                    "Giremos el transductor al plano transversal para entender la anisotropía y evitar falsas roturas.",
                    "Apliquemos el ultrasonido dinámico a un chasquido real detrás del maléolo.",
                    "Resumamos las indicaciones exactas de TC, RM y ultrasonido para acertar siempre al pedir un estudio.",
                    "Afinemos tu lectura rápida de secuencias T1, T2 y supresión grasa en dos segundos.",
                    "Cerremos con seguridad de implantes en RM, uso de contraste y cómo evitar operar hallazgos incidentales.",
                ],
                "cierre": "Pide TC para mapas óseos complejos, RM para médula ósea, cartílago y partes blandas profundas, y ultrasonido para derrames y evaluación dinámica; recuerda mirar primero la grasa y el agua en RM y correlacionar siempre con tu paciente.",
            },
        },
        "evaluacion-valoracion-preoperatoria": {
            "extra": [
                {
                    "titulo": "Estratificación de riesgo quirúrgico (ASA, RCRI) y manejo de fármacos crónicos",
                    "rotulos": ["Clasificación ASA y riesgo cardiovascular (índice de Lee)", "Fármacos que se continúan frente a fármacos que se suspenden", "Manejo perioperatorio de anticoagulantes y biológicos"],
                    "puntos": [
                        "Toda valoración preoperatoria ordena el riesgo basal del paciente usando el estado físico ASA (de ASA uno sano hasta ASA cinco moribundo, añadiendo la letra E en urgencias) y el Índice de Riesgo Cardíaco Revisado de Lee (cardiopatía isquémica, insuficiencia cardíaca, evento cerebrovascular previo, diabetes insulinodependiente, creatinina mayor de dos y cirugía de alto riesgo). La capacidad funcional medida en equivalentes metabólicos (poder subir un piso de escaleras equivale aproximadamente a cuatro METs) predice mejor la tolerancia quirúrgica que solicitar pruebas cardíacas de rutina en pacientes asintomáticos.",
                        "Como regla práctica de medicamentos el día de la cirugía: continúa betabloqueadores, estatinas, antihipertensivos habituales (salvo IECA/ARA-II que muchos anestesiólogos suspenden la mañana quirúrgica para evitar hipotensión refractaria) y broncodilatadores; suspende hipoglucemiantes orales la mañana del ayuno (especialmente inhibidores SGLT2 tres a cuatro días antes por riesgo de cetoacidosis euglucémica) y ajusta la insulina basal sin omitirla por completo en diabetes tipo uno.",
                        "En pacientes con artritis reumatoide que van a cirugía electiva o artroplastia, el metotrexato generalmente se continúa de forma segura, mientras los fármacos biológicos (anti-TNF y similares) se programan al final de su intervalo de dosificación para disminuir la infección de sitio quirúrgico. En pacientes con stents coronarios recientes, NUNCA suspendas la doble antiagregación sin consultar antes con cardiología.",
                    ],
                    "figura": fig("asepsia-nb3-campo-esteril", "Coordinación preoperatoria integral entre traumatología, anestesiología y medicina interna antes de ingresar al quirófano."),
                },
                {
                    "titulo": "Tromboprofilaxis multimodal y manejo moderno de sangre del paciente (PBM)",
                    "rotulos": ["Profilaxis mecánica y farmacológica en trauma y artroplastia", "Duración diferenciada: rodilla frente a cadera", "Ácido tranexámico y optimización de anemia preoperatoria"],
                    "puntos": [
                        "La cirugía ortopédica mayor de miembro inferior (prótesis de cadera, prótesis de rodilla y fractura de cadera o pelvis) conlleva uno de los mayores riesgos hospitalarios de trombosis venosa profunda y tromboembolia pulmonar. La estrategia eficaz combina medidas mecánicas (deambulación precoz y compresión neumática intermitente desde el quirófano) con profilaxis farmacológica (heparina de bajo peso molecular como enoxaparina, anticoagulantes orales directos como apixabán/rivaroxabán o ácido acetilsalicílico en protocolos seleccionados de artroplastia de bajo riesgo).",
                        "Recuerda ajustar la duración al tipo de procedimiento: mínimo diez a catorce días en prótesis de rodilla y prolongada de veintiocho a treinta y cinco días en prótesis de cadera y fractura de cadera. Cuando exista sangrado activo, hemorragia intracraneal o trombocitopenia severa, inicia solo profilaxis mecánica hasta que sea seguro anticoagular.",
                        "El manejo moderno de sangre del paciente (Patient Blood Management) evita transfusiones innecesarias mediante tres pilares: detectar y tratar anemia ferropénica semanas antes en cirugías electivas, usar ácido tranexámico perioperatorio (intravenoso o tópico) para reducir sangrado y aplicar umbrales transfusionales restrictivos (hemoglobina menor de siete a ocho gramos por decilitro en pacientes estables sin isquemia coronaria activa).",
                    ],
                    "figura": fig("asepsia-nb3-torniquete", "Integración de medidas de ahorro sanguíneo, tromboprofilaxis mecánica y control hemodinámico perioperatorio."),
                },
                {
                    "titulo": "Analgesia multimodal, prevención de opioides en exceso y ayuno moderno",
                    "rotulos": ["Escalera multimodal y ahorro de opioides", "Protocolo de ayuno seguro ASA sin deshidratar al paciente", "Criterios de alta segura tras cirugía ortopédica"],
                    "puntos": [
                        "El control moderno del dolor postoperatorio abandona la monoterapia con opioides (que causa náuseas, íleo, depresión respiratoria, delirium y dependencia) y combina mecanismos complementarios: bloqueo nervioso regional periférico o infiltración periarticular, paracetamol programado, antiinflamatorios no esteroideos de curso breve si no hay contraindicación renal o gástrica, medidas físicas (elevación y crioterapia) y opioides únicamente como rescate de corta duración a la menor dosis eficaz.",
                        "Evita el hábito anticuado de dejar a un paciente 'en ayuno desde medianoche' hasta las cinco de la tarde: las guías modernas ASA permiten líquidos claros hasta dos horas antes de la inducción anestésica y comida ligera hasta seis horas antes (ocho horas para alimentos grasos), reduciendo sed, hipoglucemia, hipotensión inductora y delirium en adultos mayores.",
                        "Antes de autorizar el alta hospitalaria tras cualquier procedimiento, verifica cuatro metas funcionales: dolor controlado con vía oral, tolerancia a líquidos y micción espontánea, ausencia de signos de alarma neurovascular o sangrado activo de la herida y comprensión clara de tromboprofilaxis, carga permitida y fecha de cita de control.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un paciente diabético que toma empagliflozina (inhibidor SGLT2) está programado para prótesis total de rodilla electiva. ¿Por qué debe suspenderse este fármaco 3 a 4 días antes de la cirugía?",
                        "respuesta": "Para prevenir cetoacidosis diabética euglucémica perioperatoria, una complicación grave que puede presentarse con glucemias aparentemente casi normales durante el ayuno y el estrés quirúrgico.",
                    },
                },
            ],
            "guion": {
                "entrada": "Operar con seguridad empieza mucho antes de entrar a la sala. Hoy vamos a conectar la valoración preoperatoria con decisiones reales que salvan pacientes: balancear trombosis frente a sangrado, ajustar medicamentos crónicos, ahorrar sangre con evidencia y diseñar una analgesia que permita levantarse y caminar.",
                "puentes": [
                    "Empecemos por el equilibrio diario más delicado: prevenir trombosis sin provocar hemorragias.",
                    "Anticipemos ahora los otros dos grandes riesgos perioperatorios: infección y pérdida sanguínea.",
                    "Definamos qué significa una buena analgesia: no solo bajar un número, sino recuperar una función concreta.",
                    "Aprendamos a reconstruir la medicación real que toma el paciente y no solo la que aparece en la hoja.",
                    "Veamos cómo reaccionar cuando aparece un sangrado o un cambio clínico justo antes de entrar a quirófano.",
                    "Recordemos el reloj de la profilaxis antibiótica tomando siempre la hora de incisión como referencia.",
                    "Interpretemos la anemia preoperatoria en su contexto clínico y no como un número aislado.",
                    "Practiquemos cómo anticipar una pérdida sanguínea importante antes de empezar la cirugía.",
                    "Ensayemos un pase de recuperación ordenado que verifique función, perfusión y seguridad.",
                    "Sumemos la estratificación ASA y de Lee más las reglas prácticas de fármacos crónicos e inhibidores SGLT2.",
                    "Profundicemos en la tromboprofilaxis multimodal y el manejo moderno de sangre con ácido tranexámico.",
                    "Cerremos con analgesia multimodal ahorradora de opioides y las reglas modernas de ayuno preoperatorio.",
                ],
                "cierre": "Prepara cada cirugía con mentalidad sistémica: optimiza anemia y fármacos crónicos, administra antibiótico y ácido tranexámico en su ventana exacta, personaliza la tromboprofilaxis y diseña una analgesia multimodal orientada a movilizar temprano al paciente.",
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
    print("OK: Bloque 2 actualizado a ~2,000+ palabras y guiones didácticos v4.")


if __name__ == "__main__":
    upgrade_b2()
