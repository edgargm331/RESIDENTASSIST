"""Enriquece los 5 temas de Bloque 5 (Extremidad Superior) a >=1,900 palabras reales
con secciones clínicas profundas de abordajes, rehabilitación, complicaciones y ejercicios.
"""
from __future__ import annotations

import json
import pathlib

GALERIA = pathlib.Path(__file__).resolve().parents[2] / "apps" / "study" / "galeria"


def fig(archivo: str, descripcion: str) -> dict:
    return {"archivo": archivo, "formato": "png", "descripcion": descripcion}


def enrich_b5() -> None:
    path = GALERIA / "tyo-r1-b5.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    additions: dict[str, tuple[list[dict], list[str]]] = {
        "superior-clavicula-ac": (
            [
                {
                    "titulo": "Técnica básica de osteosíntesis de clavícula y cuidados postoperatorios",
                    "rotulos": ["Placa superior frente a anteroinferior", "Protección de la cortical inferior y broca controlada", "Rehabilitación progresiva sin rigidez de hombro"],
                    "puntos": [
                        "Cuando se decide fijar una fractura del tercio medio de clavícula con placa bloqueada anatómica, existen dos posiciones principales: placa superior (más fácil de exponer y biomecánicamente resistente a la flexión superior, pero más palpable bajo piel delgada) y placa anteroinferior (menor prominencia cutánea y trayectoria de tornillos alejada de la vena subclavia, aunque con mayor disección del pectoral).",
                        "El gesto técnico más crítico al perforar la clavícula es colocar un separador romo subperióstico protegiendo la cara inferior y limitar el avance de la broca justo al sentir la segunda cortical. Una broca que penetra sin control en profundidad puede lacerar la vena subclavia, la arteria subclavia o la cúpula pleural provocando hemotórax o neumotórax intraoperatorio.",
                        "En el postoperatorio de una fijación estable (o a partir de la segunda semana en manejo conservador), el paciente inicia ejercicios pendulares suaves de Codman y movilidad activa de codo, muñeca y mano desde el día uno, elevando el brazo por encima de noventa grados hacia la sexta semana y evitando deportes de contacto hasta confirmar consolidación radiográfica entre las doce y dieciséis semanas.",
                    ],
                    "figura": fig("sup-nb3-clavicula", "Relación directa de la cortical inferior clavicular con el paquete subclavio que exige control estricto de la profundidad al perforar y elegir longitud de tornillos."),
                },
                {
                    "titulo": "Seguimiento de complicaciones: seudoartrosis, consolidación viciosa y rigidez",
                    "rotulos": ["Factores de riesgo de seudoartrosis clavicular", "Consolidación viciosa sintomática y discinesia escapular", "Criterios de retorno laboral y deportivo"],
                    "puntos": [
                        "En el seguimiento en consulta externa, la ausencia de signos progresivos de puente óseo acompañada de dolor mecánico a los cuatro a seis meses sugiere seudoartrosis. Los predictores más fuertes son desplazamiento mayor de cien por ciento, acortamiento mayor de veinte milímetros, tabaquismo activo, sexo femenino y fractura conminuta del tercio distal tipo Neer dos.",
                        "La consolidación viciosa con acortamiento severo altera la orientación tridimensional de la escápula, produce protracción escapular y fatiga dolorosa al trabajar con los brazos elevados; rara vez causa compresión tardía del plexo braquial por callo hipertrófico. Antes de ofrecer osteotomía correctiva, siempre se agota un programa estructurado de rehabilitación escapular.",
                        "Un residente ordenado entrega al alta un plan verificable: control clínico y radiográfico a las dos, seis y doce semanas, vigilancia de heridas o prominencia de implante, y autorización para carga pesada o deporte de impacto únicamente cuando existe ausencia total de dolor a la palpación del foco y puentes corticales continuos en dos proyecciones.",
                    ],
                    "figura": fig("sup-nb3-acromioclavicular", "Evaluación integral de la cintura escapular y el complejo suspensorio superior durante la rehabilitación funcional."),
                },
            ],
            [
                "Repasemos los detalles técnicos que hacen segura la fijación con placa y la rehabilitación temprana sin rigidez.",
                "Cerremos revisando cómo detectar a tiempo seudoartrosis, consolidación viciosa y cuándo autorizar el retorno deportivo.",
            ],
        ),
        "superior-humero-proximal-diafisis": (
            [
                {
                    "titulo": "Abordajes quirúrgicos del húmero y protección neurovascular",
                    "rotulos": ["Abordaje deltopectoral frente a anterolateral del hombro", "Abordaje anterolateral de Henry en diáfisis", "Abordaje posterior paratricipital y nervio radial"],
                    "puntos": [
                        "En el húmero proximal el abordaje deltopectoral es el caballo de batalla: utiliza el plano internervioso entre el deltoides (nervio axilar) y el pectoral mayor (nervios pectorales) guiado por la vena cefálica, y ofrece acceso directo al cuello quirúrgico y a la artroplastia. El abordaje lateral transdeltoideo con división del deltoides mejora la exposición del troquíter desplazado hacia posterior, pero obliga a identificar y proteger el nervio axilar a cinco centímetros del borde acromial.",
                        "En la diáfisis humeral, el abordaje anterolateral se realiza entre el bíceps y el braquiorradial, dividiendo el músculo braquial a lo largo de su línea media porque su mitad lateral recibe inervación radial y su mitad medial recibe inervación musculocutánea. El nervio radial descansa exactamente entre el braquial y el braquiorradial en el tercio distal, donde debe identificarse y protegerse con un asa vascular antes de colocar la placa.",
                        "El abordaje posterior —ya sea dividiendo el tríceps o mediante la ventana paratricipital de Alonso-Llames que preserva el aparato extensor— es ideal para fracturas del tercio medio-distal. El nervio radial cruza la cara posterior del húmero aproximadamente dos centímetros proximal al vértice de la aponeurosis tricipital, permitiendo explorarlo bajo visión directa cuando se requiere.",
                    ],
                    "figura": fig("sup-nb3-humero-radial", "Relación anatómica del nervio radial en la cara posterior del húmero, referencia clave para planear abordajes anterolaterales y posteriores seguros."),
                },
                {
                    "titulo": "Rehabilitación por fases en húmero proximal y diáfisis",
                    "rotulos": ["Fase uno: control del dolor y movilidad distal inmediata", "Fase dos: péndulos de Codman y elevación pasiva", "Fase tres: fortalecimiento y prevención de hombro congelado"],
                    "puntos": [
                        "El mayor enemigo funcional de una fractura de húmero proximal tratada de forma conservadora o con placa estable no es la consolidación ósea, sino la rigidez capsular severa. Desde el primer día se indica movilización activa frecuente de mano, muñeca y codo (retirando el antebrazo del cabestrillo tres veces al día para estirar el codo) y medidas antiedema.",
                        "En fracturas en una parte de Neer o tras osteosíntesis estable, los ejercicios pendulares de Codman comienzan entre los diez y catorce días siempre que el húmero se mueva como una sola unidad sin crepitación en el foco. Entre las semanas tres y seis se añade elevación pasiva asistida con bastón y rotación externa suave hasta el plano neutro, verificando con radiografía seriada que el troquíter no ascienda.",
                        "En fracturas diafisarias manejadas con brace funcional de Sarmiento, el paciente duerme semisentado las primeras semanas para que la gravedad mantenga la alineación axial, ajusta diariamente las correas conforme disminuye el edema del brazo y comienza fortalecimiento progresivo de deltoides y manguito rotador una vez documentado callo estable alrededor de las ocho a diez semanas.",
                    ],
                    "figura": fig("sup-nb3-sarmiento", "Uso correcto del brace funcional de Sarmiento durante la fase activa de consolidación, manteniendo libertad completa de codo y mano."),
                    "ejercicio": {
                        "pregunta": "¿Por qué en un paciente con fractura diafisaria de húmero en brace de Sarmiento se le indica evitar apoyar el codo sobre el descansabrazos de una silla durante las primeras semanas?",
                        "respuesta": "Porque empujar el codo hacia arriba comprime y acorta o angula el foco fracturario; dejar colgar suavemente el brazo permite que la gravedad mantenga la alineación longitudinal.",
                    },
                },
            ],
            [
                "Entremos al quirófano para repasar los abordajes anatómicos seguros del húmero proximal y la diáfisis.",
                "Cerremos con la rehabilitación por fases que previene el hombro congelado y garantiza el éxito del brace de Sarmiento.",
            ],
        ),
        "superior-codo-antebrazo": (
            [
                {
                    "titulo": "Triada terrible del codo e inestabilidad ligamentaria aguda",
                    "rotulos": ["Tres componentes de la tríada terrible", "Por qué la coronoides es clave contra la subluxación", "Protocolo quirúrgico escalonado de estabilidad"],
                    "puntos": [
                        "Se denomina tríada terrible del codo a la combinación de luxación posterior del codo, fractura de la cabeza radial y fractura de la apófisis coronoides. Históricamente recibió ese nombre por sus altas tasas de inestabilidad recurrente, rigidez severa y artrosis precoz cuando se trataba de forma conservadora o se resecaba la cabeza radial.",
                        "La apófisis coronoides actúa como tope óseo anterior fundamental frente al desplazamiento posterior del cúbito y da inserción a la cápsula anterior y al fascículo anterior del ligamento colateral medial. Cuando falta simultáneamente la cabeza radial (estabilizador secundario en valgo) y la coronoides, el codo se reluxa incluso en flexión moderada.",
                        "El protocolo moderno de manejo quirúrgico repara sistemáticamente de profundo a superficial: primero fija la coronoides o la cápsula anterior, segundo repara o reemplaza con prótesis la cabeza radial (jamás resección simple), tercero reinserta el complejo ligamentario colateral lateral (LCL) en el epicóndilo lateral y finalmente comprueba la estabilidad en extensión hasta treinta grados; solo si persiste inestabilidad se añade reparación medial o fijador externo articulado.",
                    ],
                    "figura": fig("sup-nb3-codo-mason-olecranon", "Anatomía osteoarticular lateral del codo que ilustra la interdependencia entre la cabeza radial, el olécranon y las estructuras estabilizadoras capsuloligamentarias."),
                },
                {
                    "titulo": "Complicaciones del trauma de codo y antebrazo: rigidez, osificación heterotópica y sinostosis",
                    "rotulos": ["Arco funcional de Morrey y prevención de rigidez", "Osificación heterotópica y profilaxis selectiva", "Síndrome compartimental y refractura tras retiro de placas"],
                    "puntos": [
                        "La mayoría de las actividades de la vida diaria requieren el arco funcional descrito por Morrey: de treinta a ciento treinta grados de flexoextensión y cincuenta grados tanto de pronación como de supinación. Como la cápsula anterior del codo se fibrosa en apenas dos a tres semanas de inmovilización rígida, toda lesión estable debe iniciar movilización activa protegida lo antes posible.",
                        "La osificación heterotópica (formación de hueso ectópico alrededor de la cápsula) es más frecuente tras luxofracturas complejas, traumatismo craneoencefálico asociado, quemaduras o cirugías tardías repetidas. Evitar manipulaciones pasivas forzadas y dolorosas durante la fisioterapia disminuye su aparición; en casos seleccionados de alto riesgo se valora profilaxis con indometacina o dosis única de radioterapia.",
                        "En el antebrazo, además de vigilar el síndrome compartimental volar agudo, recuerda dos reglas tardías: las fracturas de ambos huesos operadas a través de una sola incisión tienen mayor riesgo de sinostosis radiocubital, y el retiro rutinario de placas de antebrazo en adultos asintomáticos se desaconseja porque conlleva hasta quince a veinte por ciento de riesgo de refractura a través de los orificios de los tornillos durante el primer año.",
                    ],
                    "figura": fig("sup-nb3-galeazzi", "Integridad del espacio interóseo y de la articulación radiocubital distal, indispensables para preservar el arco funcional de pronosupinación."),
                    "ejercicio": {
                        "pregunta": "Un paciente joven se operó hace 14 meses de fractura de radio y cúbito con dos placas, está completamente asintomático y pide retirarse las placas 'para no tener metal'. ¿Qué riesgo importante debes explicarle?",
                        "respuesta": "El retiro rutinario de placas diafisarias de antebrazo en adultos asintomáticos conlleva riesgo significativo de refractura (15–20 %) a través de los orificios de los tornillos, además de riesgo de lesión nerviosa iatrogénica, por lo que generalmente se desaconseja.",
                    },
                },
            ],
            [
                "Veamos una combinación de altísima complejidad que todo R1 debe saber identificar en urgencias: la tríada terrible del codo.",
                "Cerremos repasando el arco funcional del codo, la osificación heterotópica y por qué evitamos retirar placas asintomáticas del antebrazo.",
            ],
        ),
        "superior-radio-distal": (
            [
                {
                    "titulo": "Evaluación paso a paso de la radiografía postreducción y seguimiento",
                    "rotulos": ["Checklist sistemático en la placa de control", "Calendario de controles para atrapar colapso a tiempo", "Cuándo pedir tomografía preoperatoria"],
                    "puntos": [
                        "Después de colocar una férula o yeso en urgencias, jamás cierres el expediente con la frase vaga 'buena reducción'. Documenta un checklist numérico verificable en la AP y lateral estricta: inclinación radial (objetivo mayor de quince grados), varianza cubital o acortamiento radial (menor de tres milímetros), inclinación palmar o dorsal (dorsal menor de diez grados en adultos activos), congruencia de la fosa sigmoidea, ausencia de escalón articular mayor de dos milímetros y confirmación de que el yeso no rebasa el pliegue palmar distal.",
                        "El calendario de vigilancia en manejo conservador es estricto: control clínico y radiográfico a los siete a diez días y nuevamente a las dos o tres semanas. Si la fractura pierde reducción dentro de las primeras dos semanas, todavía puede realizarse una reducción quirúrgica limpia antes de que se forme callo fibroso denso; descubrir un colapso a la sexta semana obliga a una osteotomía correctiva compleja.",
                        "Solicita tomografía computarizada con cortes axiales, sagitales y coronales en toda fractura intraarticular conminuta (AO tipo C), en fracturas marginales del borde lunar volar (volar lunate facet) que pueden escaparse a una placa estándar, y cuando sospechas impactación central de la fosa semilunar ('die-punch') que no se define bien en la radiografía simple.",
                    ],
                    "figura": fig("sup-nb3-radio-distal", "Medición sistemática de inclinación palmar/dorsal y alineación carpiana en las proyecciones laterales antes y después de la reducción."),
                },
                {
                    "titulo": "Claves técnicas de la placa volar bloqueada y rehabilitación de muñeca",
                    "rotulos": ["Abordaje palmar de Henry modificado y pronador cuadrado", "Prevención de rotura tendinosa dorsal y palmar", "Protocolo de rehabilitación y retorno funcional"],
                    "puntos": [
                        "La vía palmar de Henry modificada accede a través de la vaina del flexor radial del carpo protegiendo la arteria radial hacia lateral y la rama cutánea palmar del nervio mediano hacia medial. Se eleva el pronador cuadrado en forma de L desde su inserción radial para exponer la cara volar plana del radio distal y reducir los fragmentos bajo visión directa.",
                        "Dos proyecciones fluoroscópicas intraoperatorias evitan las complicaciones tendinosas más comunes: la vista lateral inclinada veintidós grados confirma que ningún tornillo penetra la articulación radiocarpiana, y la vista tangencial dorsal ('skyline view' con muñeca en flexión) demuestra que las puntas de los tornillos no sobresalen en la cortical dorsal donde desgastarían al extensor largo del pulgar.",
                        "Tras una osteosíntesis estable con placa volar bloqueada, el paciente mueve dedos de inmediato, retira la férula removible a las dos semanas para iniciar flexoextensión y pronosupinación suaves sin carga, inicia fortalecimiento de pinza y agarre a las seis semanas una vez visible la consolidación, y recupera cerca de ochenta a noventa por ciento de la fuerza hacia los tres a seis meses.",
                    ],
                    "figura": fig("sup-nb3-galeazzi", "Correlación de la congruencia radiocubital distal y la longitud radial, esenciales para recuperar una pronosupinación indolora."),
                },
                {
                    "titulo": "Fractura asociada de la estiloides cubital y fracturas por fragilidad",
                    "rotulos": ["Cuándo importa realmente la estiloides cubital", "Prevención secundaria de osteoporosis en mayores de 50 años", "Educación sobre signos de alarma en casa"],
                    "puntos": [
                        "Cerca de la mitad de las fracturas de radio distal se acompañan de fractura de la estiloides cubital. Los estudios clínicos modernos demuestran que, siempre que la articulación radiocubital distal permanezca estable tras reducir y fijar el radio, una fractura no fijada de la estiloides cubital —incluso si evoluciona a seudoartrosis asintomática— rara vez empeora el resultado funcional; solo se fija si persiste inestabilidad franca de la DRUJ.",
                        "Una fractura de radio distal por caída de propia altura en una persona mayor de cincuenta años suele ser la 'fractura centinela' que precede en cinco a diez años a una fractura de cadera. Incluir en la nota de alta la derivación para densitometría ósea, medición de vitamina D y evaluación de riesgo de caídas es medicina preventiva de altísimo impacto.",
                        "Antes de dar de alta de urgencias a cualquier paciente con yeso o férula de muñeca, entrega por escrito las banderas rojas que obligan a regresar de inmediato: dolor progresivo que no cede con elevación y analgesia, dedos pálidos, fríos o violáceos, adormecimiento nuevo en pulgar-índice-medio o sensación de yeso apretado.",
                    ],
                    "figura": fig("sup-nb3-escafoides", "Revisión simultánea del carpo y del escafoides en todo traumatismo de muñeca para no omitir lesiones carpianas asociadas."),
                },
            ],
            [
                "Aterricemos la práctica diaria con el checklist numérico de la placa postreducción y cuándo pedir tomografía.",
                "Revisemos ahora las claves de quirófano de la placa volar bloqueada y la vista tangencial dorsal que protege los tendones.",
                "Cerremos aclarando qué hacer con la estiloides cubital y por qué el radio distal es una fractura centinela de osteoporosis.",
            ],
        ),
        "superior-mano-muneca": (
            [
                {
                    "titulo": "Luxaciones interfalángicas, pulgar del guardabosques y lesiones del carpo",
                    "rotulos": ["Luxación interfalángica proximal dorsal y placa volar", "Lesión de Stener en el ligamento colateral cubital del pulgar", "Luxación perilunar y signo del pedazo de pastel"],
                    "puntos": [
                        "Las luxaciones dorsales de la interfalángica proximal suelen reducirse fácilmente con tracción suave bajo bloqueo digital, pero siempre debes tomar radiografía postreducción para medir si existe fractura avulsiva de la base volar de la falange media: si involucra más de treinta a cuarenta por ciento de la superficie articular, la articulación se subluxa en extensión y requiere fijación o férula de bloqueo dorsal.",
                        "En la base del pulgar, la abducción forzada desgarra el ligamento colateral cubital de la metacarpofalángica ('pulgar del esquiador o del guardabosques'). Cuando el ligamento desgarrado se retrae por encima de la aponeurosis del aductor del pulgar —la llamada lesión de Stener—, queda interpuesto un tejido que impide por completo la cicatrización con yeso y hace obligatoria la reparación quirúrgica.",
                        "En caídas de alta energía sobre la muñeca, nunca olvides buscar una luxación perilunar o del semilunar (casi veinticinco por ciento se pierden en la primera consulta): en la AP el semilunar adopta una forma triangular en 'pedazo de pastel' interrumpiendo los tres arcos lisos de Gilula, y en la lateral el semilunar queda inclinado hacia palmar como una 'taza derramada' comprimiendo el nervio mediano. Requiere reducción cerrada urgente y reparación quirúrgica temprana.",
                    ],
                    "figura": fig("sup-nb3-escafoides", "Arquitectura carpiana y arcos de Gilula para detectar no solo fracturas del escafoides sino también disociaciones escafolunares y luxaciones perilunares."),
                },
                {
                    "titulo": "Bloqueo anestésico digital, torniquete de dedo y manejo seguro de heridas",
                    "rotulos": ["Bloqueo digital palmar seguro en urgencias", "Regla de seguridad del torniquete digital", "Irrigación, radiografía de cuerpos extraños y tétanos"],
                    "puntos": [
                        "El bloqueo troncular digital (por vía palmar en la base de la falange proximal o en la comisura interdigital con dos a tres mililitros de lidocaína sin excesiva distensión de volumen) permite explorar heridas, reducir luxaciones de falanges y lavar traumatismos de uña sin dolor. Documenta siempre la sensibilidad de ambos nervios digitales colaterales ANTES de inyectar.",
                        "Si utilizas un torniquete de dedo durante un procedimiento breve en urgencias (como un drenaje de hematoma subungueal extenso o sutura de lecho ungueal), emplea siempre un dispositivo comercial visible o un dedo de guante enrollado sujeto con una pinza hemostática llamativa para que sea imposible olvidarlo puesto al vendar el dedo: un torniquete olvidado provoca necrosis digital irreversible en pocas horas.",
                        "En toda herida por vidrio, metal o espina en la mano, solicita radiografía en dos planos para buscar cuerpos extraños radiopacos, irriga generosamente con solución salina estéril, actualiza toxoide tetánico y evita suturar heridas sucias o por mordida humana/animal.",
                    ],
                    "figura": fig("sup-nb3-flexores-mano", "Relación anatómica de la vaina flexora y los paquetes neurovasculares colaterales que debes explorar antes de cualquier bloqueo digital."),
                    "ejercicio": {
                        "pregunta": "¿Por qué una lesión de Stener en el ligamento colateral cubital del pulgar no puede curar con una férula de pulgar?",
                        "respuesta": "Porque la aponeurosis del músculo aductor del pulgar se interpone físicamente entre el cabo desgarrado del ligamento colateral cubital y su sitio de inserción en la falange proximal, impidiendo la cicatrización.",
                    },
                },
                {
                    "titulo": "Rehabilitación de mano, control del edema y prevención de rigidez",
                    "rotulos": ["Elevación real por encima del corazón", "Movilización precoz de dedos no lesionados", "Seguimiento de fracturas estables de falanges y metacarpianos"],
                    "puntos": [
                        "El edema persistente en el dorso de la mano deposita fibrina rica en proteínas entre los tendones extensores y las cápsulas articulares, transformando en días una mano elástica en una mano rígida en posición intrínseca minus. Enseña al paciente a mantener la mano por encima del nivel del corazón durante las primeras setenta y dos horas y a evitar colgarla pasivamente en un cabestrillo prolongado.",
                        "Ninguna férula de dedo o metacarpiano debe inmovilizar articulaciones sanas innecesariamente ni prolongarse más allá de tres a cuatro semanas en fracturas estables de falanges: la consolidación clínica (ausencia de dolor a la palpación focal) precede varias semanas a la desaparición radiográfica del trazo en la mano, por lo que esperar a 'borrar la línea en la placa' antes de mover produce rigidez permanente.",
                        "Cuando retires una férula cubital por fractura del boxeador o una sindactilia por falange, inicia de inmediato ejercicios activos de deslizamiento tendinoso ('tendon gliding') y refiere tempranamente a terapia de mano ante cualquier signo de adherencia o déficit de extensión activa.",
                    ],
                    "figura": fig("sup-nb3-boxeador", "Seguimiento clínico-radiográfico de fracturas metacarpianas priorizando la ausencia de malrotación y el inicio temprano de movilidad digital."),
                },
            ],
            [
                "Ampliemos tu radar en urgencias de mano con tres lesiones clave: luxación interfalángica, lesión de Stener y luxación perilunar.",
                "Revisemos la técnica segura de bloqueo digital, las reglas del torniquete de dedo y el manejo de heridas contaminadas.",
                "Cerremos con las reglas de oro contra el edema y la rigidez, porque en la mano la consolidación clínica siempre manda antes que la radiografía.",
            ],
        ),
    }

    for t in data:
        slug = t["slug"]
        if slug in additions:
            secs, bridges = additions[slug]
            t["resumen"]["secciones"].extend(secs)
            t["guion"]["puentes"].extend(bridges)

    path.write_bytes((json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print("OK: Bloque 5 enriquecido.")


if __name__ == "__main__":
    enrich_b5()
