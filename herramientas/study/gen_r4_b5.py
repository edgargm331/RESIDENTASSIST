"""Generador de TyO R4 Bloque 5: Innovación Tecnológica, Robótica y Cirugía Asistida.
Produce apps/study/galeria/tyo-r4-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r4_helpers import card, fig_png, fig_svg, preg, save_r4_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r4-tec-navegacion-robotica",
        "Navegación quirúrgica y cirugía robótica en artroplastia y columna",
        "Sistemas activos vs semiactivos · Registro óptico/TC · Alineación funcional · Curva de aprendizaje",
        [
            ("Tipos de Robot", "Pasivo (solo guía visual/navegación) · Semiactivo/háptico (brazo con límites virtuales que el cirujano pilota) · Activo (fresa autónoma)", "En ortopedia moderna dominan los sistemas semiactivos hápticos y guías robóticas de corte que protegen partes blandas (LCP, vasos poplíteos)."),
            ("Registro y Flujo", "Basado en imagen (TC preoperatoria 3D: planeación exacta de tamaño, versión y rotaciones) vs sin imagen (mapeo intraoperatorio de puntos)", "Requiere pines de referencia óseos (riesgo 0.5–1 % de fractura por estrés en diáfisis tibial/femoral o cresta ilíaca: evitar penetración bicortical excéntrica)."),
            ("Artroplastia", "ATR: precisión <1° y <1 mm en cortes; habilita alineación cinemática restringida o funcional ajustando brechas en tiempo real antes de cortar", "ATC: reduce drásticamente outliers de inclinación/anteversión acetabular y discrepancia de longitud; mejora resultados en espinopélvica rígida."),
            ("Columna / Evidencia", "Tornillos pediculares robóticos/navegados: precisión >96–98 % (Gertzbein-Robbins A/B), menor radiación al cirujano en MIS y deformidad", "La curva de aprendizaje de tiempos se aplana tras 15–30 casos; la evidencia a largo plazo aún evalúa si la mayor precisión reduce revisiones a 10–15 años."),
        ],
        nota="El robot nunca sustituye el juicio anatómico ni el balance ligamentario del cirujano: una mala colocación del pin de referencia o un error de registro produce cortes erróneos con precisión milimétrica.",
    )
    write_clinical_svg(
        "r4-tec-planeacion-3d",
        "Planeación quirúrgica virtual (VSP), guías PSI e impresión 3D en ortopedia",
        "DICOM a STL · Guías específicas (PSI) · Impresión metálica porosa (EBM/DMLS) · Validación",
        [
            ("Flujo Digital", "TC fina (cortes <=1 mm sin gantry tilt) -> segmentación DICOM -> malla 3D (STL) -> osteotomía o resección virtual -> diseño de guía/implante", "Una TC con cortes gruesos (>2 mm) o artefacto metálico sin algoritmo MAR invalida la adaptación milimétrica de las guías específicas."),
            ("Guías PSI", "Bloques de polímero biocompatible esterilizable que encajan en relieves óseos únicos (osteotomías complejas, resecciones oncológicas pélvicas)", "Exigen limpieza meticulosa de periostio/cartílago en la huella de apoyo, pero sin dañar las referencias óseas que garantizan el asentamiento."),
            ("Implantes Custom", "Manufactura aditiva en titanio Ti-6Al-4V por fusión por haz de electrones (EBM) o sinterizado láser directo (DMLS) con porosidad trabecular", "Indicaciones estrella: defectos acetabulares Paprosky IIIB con discontinuidad pélvica, hemipelvectomías oncológicas y grandes pérdidas óseas segmentarias."),
            ("Riesgos y Plazos", "Tiempo de fabricación de implantes metálicos a medida: 4–8 semanas (no apto para urgencias ni tumores con crecimiento explosivo sin margen)", "Siempre contar con 'plan B' estándar en quirófano por si la anatomía real (p. ej. lisis progresiva o fibrosis) impide asentar la guía o el implante."),
        ],
        nota="La impresión 3D aporta mayor beneficio clínico donde la anatomía estándar desapareció: deformidades multiplanares severas, defectos acetabulares masivos y resecciones oncológicas pélvicas.",
    )
    write_clinical_svg(
        "r4-tec-mis-endoscopia",
        "Cirugía mínimamente invasiva (MIS), endoscopía espinal y protección radiológica",
        "Endoscopía uniportal/UBE · Navegación 3D intraoperatoria · ALARA · Dosimetría",
        [
            ("Endoscopía Espinal", "Abordaje transforaminal (triángulo de seguridad de Kambin: raíz saliente, platillo inferior, raíz pasante/articular) o interlaminar", "Alternativa UBE (endoscopía biportal unilateral): dos portales independientes (óptica y trabajo) con irrigación continua y curva más rápida en estenosis."),
            ("Navegación 3D", "TC intraoperatoria (arco en O / arco C 3D) integrada a navegación óptica: colocación percutánea de tornillos pediculares e iliosacros sin fluoroscopía continua", "En anillo pélvico y columna torácica deformada evita radiación repetida al equipo quirúrgico y permite verificar la trayectoria antes de abandonar la sala."),
            ("Principio ALARA", "Tiempo (pulsos cortos, colimación, modo pulsado bajo), Distancia (ley del cuadrado inverso: doblar distancia reduce dosis a 1/4) y Blindaje", "Posición del arco en C: tubo emisor SIEMPRE debajo de la mesa y receptor arriba para minimizar radiación dispersa hacia ojos y tiroides del cirujano."),
            ("Complicaciones MIS", "En endoscopía: irritación del ganglio de la raíz dorsal, desgarro dural difícil de suturar, hipertensión epidural por presión excesiva de bomba (<30–40 mmHg)", "Regla de seguridad: no sacrificar la exposición adecuada ni la calidad de la descompresión por orgullo de hacer una incisión pequeña."),
        ],
        nota="La cirugía mínimamente invasiva debe minimizar el daño tisular manteniendo los mismos objetivos mecánicos y neurológicos de la cirugía abierta; nunca es sinónimo de cirugía incompleta.",
    )
    write_clinical_svg(
        "r4-tec-ia-registros",
        "Inteligencia artificial aplicada y registros nacionales de artroplastia",
        "Visión por computadora · Modelos predictivos · Registros (NJR, AJRR, SAR) · Sesgo y validación",
        [
            ("IA en Imagen", "Redes convolucionales (CNN) para cribado de fracturas ocultas (escafoides, cuello femoral), medición automática de ángulos y clasificación de implantes previos", "Utilidad práctica en revisión: identificar marca/modelo de una prótesis antigua en segundos a partir de una radiografía AP para pedir el instrumental correcto."),
            ("Predicción Clínica", "Algoritmos de aprendizaje automático estiman riesgo individualizado de transfusión, estancia prolongada, luxación o infección periprotésica", "Limitación crítica: un modelo entrenado solo en población de un país falla si carece de validación externa prospectiva y calibración local."),
            ("Registros Nacionales", "Suecia (SAR/SHAR), Reino Unido (NJR), Australia (AOANJRR), EE. UU. (AJRR): vigilan supervivencia de implantes por marca, fijación y par de fricción", "Detectaron alertas tempranas catastróficas (prótesis metal-metal de gran diámetro) años antes que los ensayos clínicos convencionales."),
            ("Requisitos del Registro", "Para ser válido un registro necesita captura >90 % de centros, identificación única de dispositivo (UDI) y enlace con revisiones/mortalidad", "Las métricas clave son la tasa acumulada de revisión (CRR), revisiones por 100 años-componente observados y PROMs (HOOS/KOOS/Oxford)."),
        ],
        nota="La inteligencia artificial es una herramienta de apoyo a la decisión clínica (co-piloto), nunca un sustituto de la responsabilidad médica; exige explicabilidad, validación externa y vigilancia de sesgos.",
    )
    write_clinical_svg(
        "r4-tec-teleortopedia",
        "Teleortopedia, telerehabilitación y protección de datos clínicos digitales",
        "Seguimiento remoto · Sensores inerciales (IMU) · Triage de heridas · Privacidad LFPDPPP",
        [
            ("Indicaciones Ideales", "Seguimiento de evolución posoperatoria no complicada, control de rehabilitación tras ATR/ATC/LCA, revisión radiográfica en áreas rurales", "No sustituye la exploración física presencial cuando hay sospecha de infección profunda, inestabilidad ligamentaria, déficit neurológico o síndrome compartimental."),
            ("Monitorización Remota", "Sensores portátiles (acelerómetros/IMU en rodilleras o relojes), apps de ejercicios con fotometría de arco de movimiento y cuestionarios PROMs digitales", "Ensayos aleatorizados muestran equivalencia clínica de la telerehabilitación estructurada frente a fisioterapia presencial estándar tras ATR no complicada."),
            ("Banderas Remotas", "Cualquier foto de herida con drenaje purulento, dehiscencia, eritema progresivo, fiebre o pérdida súbita de movilidad exige valoración presencial urgente", "Definir siempre un protocolo de escalamiento claro con tiempos máximos de respuesta antes de incluir a un paciente en programa remoto."),
            ("Marco Legal / Datos", "El expediente de teleconsulta debe cumplir NOM-004 (consentimiento informado específico de telemedicina, notas fechadas y firmadas)", "Bajo LFPDPPP en México los datos de salud son datos personales sensibles: prohibido compartir fotos clínicas por mensajería sin cifrado ni autorización escrita."),
        ],
        nota="La teleortopedia amplía el acceso y mejora la adherencia a la rehabilitación, pero exige criterios estrictos de exclusión presencial, consentimiento específico y resguardo cifrado de datos sensibles.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "r4-tec-navegacion-robotica",
            "numero": 1,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Navegación quirúrgica y cirugía robótica en ortopedia",
            "subtitulo": "Aplicación en artroplastia de rodilla/cadera y colocación de tornillos pediculares; curva de aprendizaje y resultados",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Sistemas semiactivos hápticos, alineación funcional en ATR/ATC, navegación pedicular y seguridad en pines",
            "preguntaInicial": "Durante una ATR asistida por brazo robótico semiactivo basado en TC, tras golpearse el arreglo reflectante femoral el punto de verificación marca un error de 4.8 mm y el pin femoral gira flojo sin repuestos: ¿cuál es la conducta segura inmediata y qué ventajas reales aporta la robótica frente a la técnica convencional?",
            "resumen": {
                "intro": "La cirugía ortopédica asistida por computadora —que abarca desde la navegación óptica sin brazos mecánicos hasta los sistemas robóticos semiactivos con retroalimentación háptica— ha transformado la precisión geométrica en artroplastia total de rodilla, artroplastia total de cadera e instrumentación pedicular de columna. Como residente de cuarto año próximo a ejercer de manera independiente, no basta con conocer el nombre comercial de las plataformas: necesitas dominar los principios de registro espacial, comprender cuándo la robótica ofrece una ventaja clínica real frente a la técnica convencional, prevenir complicaciones exclusivas de la tecnología (como fracturas por pines de referencia o errores de registro) y evaluar de forma crítica el equilibrio entre costo, curva de aprendizaje y resultados a largo plazo.",
                "secciones": [
                    {
                        "titulo": "Taxonomía tecnológica: navegación pasiva, robots semiactivos y activos",
                        "rotulos": ["Pasivo vs semiactivo", "Límites hápticos", "Sistemas con o sin imagen"],
                        "figura": fig_svg("r4-tec-navegacion-robotica", "Esquema comparativo de sistemas de navegación y robótica en artroplastia y cirugía espinal."),
                        "puntos": [
                            "Los sistemas pasivos (navegación quirúrgica convencional) rastrean la posición de los instrumentos y del hueso mediante cámaras infrarrojas o sensores electromagnéticos y proyectan la orientación en tiempo real en una pantalla, pero no restringen físicamente la mano del cirujano.",
                            "Los sistemas semiactivos o hápticos —los más extendidos actualmente en artroplastia de rodilla y cadera— incorporan un brazo robótico o una guía de corte posicionada electrónicamente que crea fronteras estereotácticas tridimensionales: el cirujano pilota la sierra o la fresa, pero el sistema detiene el corte si intenta salir del volumen planeado, protegiendo el ligamento cruzado posterior, el colateral medial y los vasos poplíteos.",
                            "Los sistemas totalmente activos ejecutan el fresado óseo de manera autónoma tras la fijación rígida de la extremidad y el registro anatómico, con supervisión constante del cirujano mediante pedal de paro de emergencia; su uso actual es menor por rigidez del flujo y tiempos de preparación.",
                            "Según la adquisición anatómica, existen plataformas basadas en imagen (tomografía computarizada preoperatoria 3D que permite planificar tamaños, versión y profundidad antes de abrir piel) y plataformas sin imagen (image-free) que reconstruyen la geometría intraoperatoriamente mediante palpación óptica de puntos anatómicos clave y cinemática del centro de rotación.",
                            "Cualquier plataforma depende de la línea de visión óptica entre la cámara infrarroja y los arreglos reflectantes fijados al hueso; la interposición de ayudantes, lámparas o sangre sobre las esferas interrumpe el rastreo y obliga a mantener disciplina ergonómica en quirófano.",
                            "La elección entre plataformas cerradas (que solo aceptan implantes de un fabricante específico) y plataformas abiertas (compatibles con múltiples marcas de prótesis o tornillos pediculares) condiciona tanto el poder de negociación hospitalaria como la versatilidad del equipo quirúrgico en casos de revisión o anatomías atípicas."
                        ]
                    },
                    {
                        "titulo": "Aplicación en artroplastia total de rodilla y paradigmas de alineación",
                        "rotulos": ["Precisión submilimétrica", "Alineación funcional", "Protección de partes blandas"],
                        "figura": fig_png("r3-art-nb3-atr", "Referencia anatómica de cortes óseos, eje mecánico y balance de brechas en artroplastia total de rodilla."),
                        "puntos": [
                            "En artroplastia total de rodilla (ATR), la asistencia robótica demuestra consistentemente una reducción significativa de valores atípicos (outliers >3° del objetivo coronal y sagital) tanto en el componente femoral como en el tibial, con errores medios inferiores a 1° y 1 mm respecto al plan.",
                            "Su aportación más disruptiva no es simplemente cortar recto en alineación mecánica neutra, sino cuantificar en milímetros las brechas medial y lateral en extensión y flexión ANTES de ejecutar los cortes óseos, habilitando estrategias personalizadas como la alineación cinemática restringida o la alineación funcional.",
                            "Ajustar finamente en la pantalla virtual 1° a 2° de varo tibial o rotación femoral para equilibrar las brechas ligamentarias reduce la necesidad de liberaciones extensas de partes blandas (como liberaciones amplias del ligamento colateral medial superficial), lo que se traduce en menor dolor posoperatorio temprano y menor edema.",
                            "En artroplastia unicompartimental de rodilla (UKA), donde el margen de error biomecánico es mucho más estrecho y la tasa de revisión histórica en manos de bajo volumen era alta, las series y registros muestran que la asistencia robótica mejora la reproducibilidad del contacto femorotibial y reduce fallas tempranas por malposición.",
                            "A pesar de la superioridad radiográfica y la recuperación funcional temprana en algunos estudios, los ensayos aleatorizados y metaanálisis a mediano plazo (2 a 5 años) muestran diferencias modestas o no clínicamente trascendentes en escalas funcionales globales frente a cirujanos experimentados con instrumentación convencional.",
                            "En deformidades severas en varo o valgo (>15°), secuelas postraumáticas extraarticulares o canales intramedulares obstruidos por material de osteosíntesis previo, la navegación y la robótica eliminan la necesidad de invadir el canal femoral, disminuyendo el sangrado medular y el riesgo de embolia grasa."
                        ]
                    },
                    {
                        "titulo": "Aplicación en artroplastia total de cadera y relación espinopélvica",
                        "rotulos": ["Zona segura dinámica", "Longitud y offset", "Reproducción de versión"],
                        "figura": fig_svg("r4-tec-navegacion-robotica", "Control robótico de inclinación, anteversión acetabular y balance de longitud/offset en cadera."),
                        "puntos": [
                            "En artroplastia total de cadera (ATC), el brazo robótico con guía háptica de fresado e impactación acetabular permite alcanzar la inclinación y anteversión planeadas dentro de un margen de ±2° a ±3°, reduciendo casi a cero las copas colocadas fuera del objetivo.",
                            "Esta precisión adquiere máximo valor clínico en pacientes con rigidez espinopélvica (fusión lumbosacra previa, espondilitis anquilosante o desequilibrio sagital severo), en quienes la zona segura tradicional de Lewinnek no basta y se requiere ajustar la anteversión funcional según radiografías sentado y de pie.",
                            "Los sistemas basados en TC calculan en tiempo real la restitución del centro de rotación, el offset femoral global y la discrepancia de longitud de miembros pélvicos, disminuyendo el riesgo de alargamiento inadvertido o pinzamiento protésico.",
                            "El fresado acetabular en un solo paso controlado hápticamente preserva hueso subcondral y evita la sobrefresada medial accidental en pacientes con hueso osteoporótico o protrusión acetabular.",
                            "No obstante, la robótica en cadera exige verificación manual obligatoria de la estabilidad intraoperatoria en todo el arco de movimiento (flexión con rotación interna, extensión con rotación externa y prueba de shuck) porque el software no palpa la tensión capsular ni detecta osteofitos residuales no segmentados.",
                            "La planeación 3D preoperatoria con TC también cuantifica con exactitud la anteversión femoral nativa y la anteversión combinada (regla de Ranawat/Widmer entre 25° y 45°), permitiendo ajustar la orientación de la copa cuando el vástago femoral no cementado adopta una versión dictada por la geometría del canal."
                        ]
                    },
                    {
                        "titulo": "Navegación 3D y robótica en instrumentación pedicular de columna",
                        "rotulos": ["Precisión Gertzbein-Robbins", "Deformidad compleja", "Menos radiación"],
                        "figura": fig_png("r3-col-nb3-lumbar", "Anatomía pedicular lumbar y relaciones neurológicas críticas durante la instrumentación guiada por navegación."),
                        "puntos": [
                            "En cirugía de columna toracolumbar y lumbosacra, la navegación acoplada a TC intraoperatoria y los sistemas robóticos guiados por trayectoria logran tasas de colocación pedicular grado A o B de Gertzbein-Robbins superiores al 96–98 %, superando a la técnica a mano alzada especialmente en pedículos torácicos estrechos y escoliosis rotacionales.",
                            "En cirugía mínimamente invasiva (MIS-TLIF o fijación percutánea), el robot elimina la fluoroscopía repetida paso a paso, reduciendo la exposición a radiación ionizante del cirujano y del personal de quirófano en más de 70–80 %.",
                            "Una causa clásica de error en columna robótica es el deslizamiento de la cánula o fresa sobre la vertiente lateral empinada de la faceta articular ('skiving'), que desvía el tornillo lateralmente; se previene aplanando el punto de entrada con fresa de alta velocidad antes de taladrar y evitando ejercer palanca sobre el brazo guía.",
                            "Otro fenómeno crítico es el desplazamiento del marco de referencia fijado a una apófisis espinosa o a la espina ilíaca posterosuperior: si un separador golpea el arreglo óptico o la columna se mueve durante la colocación de tornillos en niveles distantes al pin, toda la navegación pierde calibración.",
                            "Por protocolo de seguridad innegociable, antes de instrumentar cada segmento el cirujano debe tocar un punto anatómico visible conocido (p. ej., la punta de una espinosa o una faceta expuesta) con el puntero navegado para confirmar concordancia visual de <1 mm; si hay discrepancia, se recalibra o se pasa a técnica convencional.",
                            "Además de los tornillos pediculares, la navegación 3D espinal guía con seguridad trayectorias complejas como tornillos corticales (CBT), tornillos S2 alares ilíacos (S2AI) y osteotomías de sustracción pedicular, integrando referencias anatómicas profundas sin multiplicar disparos de fluoroscopía."
                        ]
                    },
                    {
                        "titulo": "Complicaciones propias de la tecnología y fallas de registro",
                        "rotulos": ["Fractura por pines", "Error de registro", "Pérdida de calibración"],
                        "figura": fig_svg("r4-tec-navegacion-robotica", "Puntos críticos de seguridad: ubicación de pines de referencia y verificación de puntos de control."),
                        "puntos": [
                            "Las fracturas por estrés o traumáticas en el sitio de los pines de referencia ocurren en 0.5 a 1.5 % de las artroplastias asistidas si se colocan pines de gran diámetro en la diáfisis tibial anterior o femoral distal con perforación transcortical excéntrica (efecto 'muesca' en una sola cortical).",
                            "Para prevenir fracturas por pines se recomienda emplear pines de menor calibre (3.0–3.2 mm), colocarlos en hueso metafisario en lugar de diafisario cuando el diseño lo permita, evitar múltiples intentos en el mismo plano y jamás perforar tangencialmente la cortical posterior o lateral.",
                            "Las infecciones superficiales en los sitios de pines (1–2 %) y el sangrado o irritación del nervio femorocutáneo lateral en pines ilíacos son complicaciones evitables mediante incisiones amplias sin tensión térmica al perforar y cierre cuidadoso.",
                            "Un error de registro anatómico ('garbage in, garbage out') —por ejemplo, palpar cartílago grueso creyendo que es hueso subcondral o confundir el maléolo lateral— provoca que el robot ejecute cortes erróneos con precisión absoluta; el cirujano siempre debe corroborar la alineación con sentido clínico y guías de verificación.",
                            "Toda cirugía robótica requiere plan de contingencia inmediata: el instrumental convencional de respaldo debe estar disponible en la institución y el equipo quirúrgico debe ser capaz de convertir a técnica manual sin contratiempos ante fallas de software, cámara o energía eléctrica.",
                            "La formación de residentes en hospitales con robótica exige un equilibrio cuidadoso: el aprendiz debe dominar primero las referencias anatómicas clásicas (línea de Whiteside, eje transepicondíleo, ligamento transverso acetabular y anatomía pedicular) para no volverse dependiente de la pantalla ni quedar indefenso ante una falla técnica."
                        ]
                    },
                    {
                        "titulo": "Curva de aprendizaje, costo-efectividad y lectura crítica de la evidencia",
                        "rotulos": ["15–30 casos", "Inversión y consumibles", "Supervivencia a largo plazo"],
                        "figura": fig_png("r3-ges-nb3-kaplan", "Curva de supervivencia de implantes: criterio definitivo para evaluar si la precisión robótica reduce revisiones a largo plazo."),
                        "puntos": [
                            "La curva de aprendizaje en términos de tiempo quirúrgico suele estabilizarse tras 15 a 30 procedimientos, momento en que la duración se aproxima a la cirugía convencional (añadiendo en promedio 5 a 15 minutos por colocación de pines y registro), mientras que la precisión radiográfica se alcanza prácticamente desde el primer caso.",
                            "El análisis económico debe contabilizar no solo el precio de adquisición del equipo (frecuentemente entre medio y más de un millón de dólares), sino el contrato anual de mantenimiento, los consumibles desechables por caso (arreglos ópticos, fresas específicas, campos estériles) y la TC preoperatoria cuando el sistema la exige.",
                            "Para que un hospital recupere la inversión se requieren altos volúmenes anuales de artroplastias o procedimientos espinales, menor tasa de estancia hospitalaria, menor uso de bandejas estériles (ahorro en esterilización) o demostración de una reducción sostenida en revisiones tempranas.",
                            "Al leer estudios patrocinados por fabricantes, el R4 debe identificar sesgos de conflicto de interés, desenlaces subrogados (ángulos radiográficos perfectos que no siempre se traducen en diferencia mínima clínicamente importante en dolor o función) y periodos de seguimiento cortos.",
                            "La conclusión equilibrada basada en evidencia actual es que la robótica es un amplificador extraordinario de la precisión y del entrenamiento en casos complejos o deformidades severas, siempre que se integre dentro de un programa estructurado y nunca desplace los fundamentos de técnica quirúrgica abierta.",
                            "Al presentar un proyecto de adquisición robótica ante un comité hospitalario, debe elaborarse un análisis realista de punto de equilibrio (volumen anual mínimo requerido, ahorro proyectado en días de estancia y complicaciones, y capacitación certificada de cirujanos y enfermería) evitando decisiones motivadas solo por mercadotecnia."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa clínica de modalidades asistidas por computadora en ortopedia",
                    "columnas": ["Modalidad", "Mecanismo de acción", "Ventaja principal", "Riesgo específico"],
                    "filas": [
                        ["Navegación óptica pasiva", "Rastreo infrarrojo sin brazo mecánico", "Menor costo y sin consumibles robóticos pesados", "Sin restricción física de sierra/fresa (depende de mano)"],
                        ["Robot semiactivo háptico", "Brazo con fronteras 3D controladas por cirujano", "Precisión <1°/1 mm y protección de tejidos blandos", "Costo alto, fractura por pines y curva de flujo"],
                        ["Robótica con TC previa", "Planeación 3D preoperatoria con DICOM", "Anticipa tamaño, osteofitos, versión y discrepancia", "Radiación adicional y logística previa de TC"],
                        ["Robótica sin imagen", "Mapeo intraoperatorio de superficies y cinemática", "Evita TC preoperatoria y demora diagnóstica", "Sensible a errores de palpación en osteofitos severos"],
                        ["Navegación 3D espinal", "TC intraoperatoria (arco O) + rastreo óptico", "Precisión >96 % pedicular y mínima radiación MIS", "Desplazamiento del marco de referencia y skiving"]
                    ]
                },
                "banderas_rojas": [
                    "Discrepancia visual mayor a 1–2 mm al tocar un punto óseo de verificación (checkpoint) con el puntero navegado: detener inmediatamente y recalibrar antes de cortar o taladrar.",
                    "Perforación excéntrica o múltiple con pin de referencia en diáfisis tibial o femoral: riesgo elevado de fractura espiral posoperatoria durante la carga.",
                    "Deslizamiento ('skiving') de la cánula robótica sobre facetas hipertróficas en columna torácica: riesgo de brecha medial y lesión medular o radicular.",
                    "Confiar ciegamente en los números de pantalla sin comprobar físicamente la tensión ligamentaria, los osteofitos posteriores y la estabilidad protésica."
                ],
                "perlas": [
                    "En ATR robótica, el mayor salto cualitativo no es la alineación mecánica perfecta, sino medir y balancear las brechas en extensión y flexión ANTES de hacer un solo corte óseo.",
                    "Un robot jamás convierte a un mal plan quirúrgico en un buen resultado: solo ejecuta el plan con precisión milimétrica.",
                    "Siempre verifica un punto anatómico de control ('landmark check') justo antes de instrumentar un pedículo lejano al marco de referencia."
                ]
            },
            "guion": {
                "entrada": "Bienvenido a este primer tema del bloque de innovación tecnológica de cuarto año. Hoy vamos a desmitificar la navegación quirúrgica y la cirugía robótica en ortopedia con mirada crítica de cirujano: entenderemos cómo funcionan, dónde aportan valor real en rodilla, cadera y columna, qué complicaciones propias pueden causar y qué dice realmente la evidencia científica.",
                "puentes": [
                    "Empecemos por clasificar las plataformas. No toda tecnología en quirófano es igual: conviene distinguir entre navegación pasiva, brazos semiactivos hápticos y robots activos, así como los sistemas basados en tomografía frente a los que mapean sin imagen.",
                    "Veamos ahora qué ha cambiado en la artroplastia total de rodilla. Más allá de lograr ejes radiográficos impecables, la gran revolución de la robótica es predecir el balance de brechas antes de tocar el hueso con la sierra.",
                    "En la artroplastia total de cadera el reto es distinto: hablamos de lograr copas exactas en pacientes con rigidez espinopélvica y restaurar la longitud y el offset sin sorpresas posoperatorias.",
                    "Pasemos a la cirugía de columna, donde la navegación 3D y la robótica pedicular brillan en deformidades complejas y accesos mínimamente invasivos, siempre que sepamos prevenir el deslizamiento de cánula o skiving.",
                    "Pero toda herramienta nueva trae complicaciones propias que antes no existían. Revisemos cómo evitar fracturas por pines de referencia, fallas de registro y qué hacer si el sistema pierde calibración.",
                    "Para cerrar con criterio de especialista, analicemos la curva de aprendizaje, el costo real de propiedad y cómo leer críticamente los estudios clínicos que comparan cirugía robótica con cirugía convencional."
                ],
                "cierre": "La tecnología robótica es un aliado extraordinario cuando potencia a un cirujano que domina la anatomía y los principios biomecánicos. Nunca olvides comprobar con tus ojos y manos lo que muestra la pantalla, mantén siempre un plan convencional listo y evalúa cada innovación por su beneficio real para el paciente."
            },
            "tarjetas": [
                card("¿Qué caracteriza a un sistema robótico semiactivo (háptico) en artroplastia?", "El cirujano pilota la sierra o fresa, pero el brazo impone límites virtuales 3D que impiden cortar fuera del volumen planeado y protegen partes blandas."),
                card("¿Cuál es la precisión angular y lineal habitual de la ATR asistida por robot frente al plan?", "Error medio inferior a 1° en alineación y menor de 1 mm en profundidad de corte, reduciendo drásticamente los outliers >3°."),
                card("¿Por qué la robótica facilita la alineación funcional en artroplastia de rodilla?", "Porque mide en milímetros las brechas medial y lateral en extensión y flexión ANTES de hacer los cortes óseos, permitiendo microajustes virtuales."),
                card("¿En qué perfil de paciente de ATC aporta mayor beneficio clínico la precisión acetabular robótica?", "En pacientes con rigidez espinopélvica (fusión lumbosacra, espondilitis) que requieren anteversión funcional personalizada para evitar luxación."),
                card("¿Qué es el fenómeno de 'skiving' en cirugía espinal robótica?", "El deslizamiento lateral de la cánula o fresa sobre la pendiente oblicua de una faceta articular, desviando la trayectoria del tornillo pedicular."),
                card("¿Cómo se previene el 'skiving' al colocar tornillos pediculares con robot?", "Aplanando el punto de entrada con fresa de alta velocidad (burr), evitando presión lateral sobre el brazo guía y verificando la trayectoria visualmente."),
                card("¿Cuál es la complicación mecánica más temida de los pines de referencia en ATR robótica?", "La fractura por estrés o traumática diafisaria (0.5–1.5 %) causada por perforación excéntrica, pines gruesos o múltiples orificios en la diáfisis."),
                card("¿Cómo se minimiza el riesgo de fractura por pines de referencia en rodilla?", "Usando pines delgados (3.0–3.2 mm), en hueso metafisario cuando es posible, con entrada perpendicular centrada y evitando perforaciones excéntricas."),
                card("¿Qué acción es obligatoria si al tocar un punto óseo conocido el puntero navegado muestra un error >2 mm?", "Detener el procedimiento de inmediato, revisar si el marco de referencia se movió y recalibrar el registro (o convertir a técnica convencional)."),
                card("¿Tras cuántos casos suele aplanarse la curva de aprendizaje en tiempo quirúrgico de un sistema robótico?", "Aproximadamente tras 15 a 30 procedimientos, aunque la precisión radiográfica suele alcanzarse desde los primeros casos."),
                card("¿Cuál es la ventaja ocupacional clave de la navegación 3D y robótica en cirugía espinal MIS?", "Reduce en más de 70–80 % la exposición a radiación ionizante del cirujano y del personal de quirófano al evitar fluoroscopía continua."),
                card("¿Qué limitación principal señala la evidencia actual sobre la robótica en artroplastia primaria?", "Pese a su superioridad radiográfica, los ensayos a mediano plazo aún muestran diferencias clínicas modestas y se requiere seguimiento a 10–15 años para confirmar menor tasa de revisión.")
            ],
            "preguntas": [
                preg("Durante una ATR asistida por brazo robótico semiactivo, al tocar el punto de verificación femoral antes del corte distal, la pantalla marca una desviación de 4.5 mm. ¿Cuál es la conducta correcta?",
                     ["Continuar el corte porque el brazo compensa automáticamente", "Detener el corte, revisar la fijación del marco de referencia y repetir el registro (o convertir a técnica manual)", "Aumentar el grosor del inserto de polietileno 4 mm al final", "Apagar la alerta de verificación en el software"], 1,
                     "Un error >1–2 mm en el checkpoint indica pérdida de registro o movimiento del marco de referencia; cortar así produciría una resección errónea grave."),
                preg("¿Qué ventaja biomecánica distintiva aporta la ATR robótica respecto a la instrumentación convencional en el balance ligamentario?",
                     ["Permite prescindir del cemento óseo en todos los pacientes", "Cuantifica las brechas medial y lateral en extensión y flexión antes de realizar los cortes óseos", "Elimina por completo el riesgo de infección periprotésica", "Permite conservar ambos ligamentos cruzados en todos los diseños"], 1,
                     "Evaluar brechas virtuales antes de cortar habilita microajustes de alineación funcional y disminuye liberaciones extensas de partes blandas."),
                preg("Un paciente de 72 años con artrodesis lumbosacra L3–S1 previa requiere artroplastia total de cadera por coxartrosis severa. ¿Por qué resulta especialmente útil la asistencia robótica basada en TC?",
                     ["Porque evita la necesidad de anestesia regional", "Porque permite planificar y ejecutar con precisión ±2° la anteversión acetabular funcional adaptada a su rigidez espinopélvica", "Porque elimina el uso de copa acetabular metálica", "Porque permite usar cabezas de 22 mm sin riesgo de luxación"], 1,
                     "En rigidez espinopélvica la pelvis no bascula al sentarse, reduciendo el margen de seguridad acetabular; la precisión robótica ayuda a posicionar la copa en la zona funcional específica."),
                preg("Al instrumentar con robot un tornillo pedicular torácico en una escoliosis, la cánula apoya sobre una faceta hipertrófica muy inclinada y tiende a deslizarse lateralmente. ¿Cómo se denomina este fenómeno y cómo se evita?",
                     ["Efecto Coriolis; aumentando la velocidad de la broca", "Skiving; aplanando el punto de entrada con fresa de alta velocidad y evitando palanca sobre la guía", "Efecto sombra óptica; apagando las lámparas del quirófano", "Pandeo térmico; irrigando con solución fría"], 1,
                     "El skiving desvía el tornillo fuera del pedículo sobre superficies corticales oblicuas; preparar la entrada con burr elimina la pendiente y garantiza entrada coaxial."),
                preg("Un paciente operado hace 6 semanas de ATR robótica consulta por dolor agudo en la cara anterior de la tibia al levantarse de una silla, con fractura espiral que atraviesa un orificio cortical en la diáfisis. ¿Cuál fue el factor técnico predisponente más probable?",
                     ["Uso de cemento con antibiótico", "Colocación de pines de referencia gruesos o con perforación cortical excéntrica en la diáfisis tibial", "Alineación coronal en 1° de varo", "Uso de torniquete neumático de 45 minutos"], 1,
                     "Los pines diafisarios excéntricos actúan como concentradores de estrés cortical y generan fracturas por estrés posoperatorias."),
                preg("¿Cuál de las siguientes afirmaciones describe con mayor rigor la evidencia científica actual sobre ATR asistida por robot frente a ATR convencional realizada por cirujanos de alto volumen?",
                     ["Demuestra una reducción probada de 50 % en revisiones a 15 años", "Mejora de forma consistente la precisión radiográfica y reduce outliers, con diferencias aún modestas en escalas funcionales globales a mediano plazo", "Presenta mayor tasa de malposición coronal que la técnica convencional", "Está contraindicada en deformidades en varo mayores de 10°"], 1,
                     "La superioridad en precisión radiográfica está bien demostrada, pero la superioridad en supervivencia de implantes a 10–15 años sigue bajo evaluación en registros y ensayos."),
                preg("En una artroplastia asistida por navegación óptica sin imagen (image-free), ¿qué requisito técnico es indispensable para mantener la precisión?",
                     ["Realizar una resonancia magnética preoperatoria con gadolinio", "Palpar con exactitud los relieves anatómicos verdaderos y mantener despejada la línea de visión entre cámaras y arreglos", "Colocar los pines exclusivamente en el peroné proximal", "Utilizar fluoroscopía continua durante todo el procedimiento"], 1,
                     "Los sistemas sin imagen construyen su modelo de referencia a partir de los puntos palpados intraoperatoriamente; un error en el mapeo compromete todos los cálculos."),
                preg("Al evaluar la compra de una plataforma robótica para un hospital de Traumatología y Ortopedia, ¿qué parámetro financiero suele subestimarse si solo se mira el precio de lista del equipo?",
                     ["El salario de los residentes", "El costo recurrente de contratos de mantenimiento anual, consumibles desechables por caso y estudios de imagen preoperatorios", "El precio de las suturas cutáneas", "El consumo eléctrico de la sala"], 1,
                     "El costo total de propiedad depende críticamente de los consumibles por procedimiento, el mantenimiento anual y el volumen quirúrgico capaz de amortizarlos.")
            ],
            "caso": {
                "titulo": "Discrepancia de registro durante una ATR asistida por robot",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Eres R4 asistiendo en una ATR primaria con brazo robótico semiactivo basado en TC. Tras colocar los pines de referencia en fémur y tibia y completar el registro óseo, un separador de Hohmann golpea accidentalmente el arreglo reflectante femoral mientras se expone la tibia. Antes de ejecutar el corte femoral distal, realizas la verificación en el punto de control (checkpoint) y el software reporta un error de 4.8 mm. ¿Qué conducta decides?",
                        "opciones": [
                            {"t": "Detener el corte, inspeccionar la firmeza del pin femoral, reapretar el arreglo y repetir el registro femoral completo hasta confirmar error <1 mm", "ok": True, "ir": "n2", "fb": "Correcto. Ante cualquier error de checkpoint >1–2 mm tras un golpe al arreglo, jamás se debe cortar sin reestablecer el registro y verificar precisión submilimétrica."},
                            {"t": "Ignorar la alerta y hacer el corte distal porque el golpe fue leve y el hueso está bien expuesto", "ok": False, "ir": "n1", "fb": "Error crítico: un desfase de 4.8 mm producirá un corte femoral profundamente erróneo en altura, flexión o valgo."},
                            {"t": "Continuar con el corte robótico y compensar restando 5 mm de polietileno al final", "ok": False, "ir": "n1", "fb": "Incorrecto: el error espacial es tridimensional (no solo en espesor) y compromete la línea articular y el balance de brechas."}
                        ]
                    },
                    "n2": {
                        "texto": "Al inspeccionar el arreglo femoral notas que el pin óseo perdió anclaje en un hueso metafisario osteoporótico y gira libremente, y el equipo no cuenta con pines de repuesto en esa sala. El paciente está anestesiado con el abordaje abierto. ¿Cuál es la decisión quirúrgica más segura?",
                        "opciones": [
                            {"t": "Retirar el pin flojo, verificar que no exista fractura cortical y convertir de inmediato a la instrumentación convencional de respaldo que se preparó para el caso", "ok": True, "ir": "fin", "fb": "Excelente criterio quirúrgico. Retirar el pin inestable y convertir limpiamente a técnica convencional protege al paciente y demuestra dominio técnico integral."},
                            {"t": "Perforar 4 orificios adicionales contiguos en la diáfisis femoral hasta que el pin agarre", "ok": False, "ir": "n2", "fb": "Peligroso: múltiples perforaciones en la diáfisis osteoporótica crean un concentrador de estrés con altísimo riesgo de fractura periprotésica posoperatoria."},
                            {"t": "Sostener el arreglo óptico con la mano del ayudante mientras el brazo robótico ejecuta el corte", "ok": False, "ir": "n2", "fb": "Inaceptable: un arreglo no fijado rígidamente al hueso se mueve durante el corte y destruye la referencia geométrica."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con seguridad máxima. Confirmaste el valor del checkpoint obligatorio antes de cada corte y ejecutaste la conversión ordenada a técnica convencional sin comprometer la integridad ósea ni el resultado protésico."
                    }
                }
            },
            "guias": [
                {"nombre": "AAOS Clinical Practice Guideline — Surgical Management of Osteoarthritis of the Knee (Robotic & Navigation Evidence)", "anio": 2022, "url": "https://www.aaos.org/quality/quality-programs/lower-extremity-programs/osteoarthritis-of-the-knee/"},
                {"nombre": "NICE Guidance — Joint Replacement (Primary): Hip, Knee and Shoulder (NG157)", "anio": 2020, "url": "https://www.nice.org.uk/guidance/ng157"},
                {"nombre": "PubMed — Robotic-Assisted vs Conventional Total Knee and Hip Arthroplasty & Spine Pedicle Accuracy", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/36716982/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "r4-tec-planeacion-impresion-3d",
            "numero": 2,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Planeación quirúrgica virtual e impresión 3D",
            "subtitulo": "Guías de corte específicas para el paciente, modelos anatómicos preoperatorios e implantes personalizados",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Cadena DICOM-STL, biomodelos 1:1, guías PSI en osteotomías/oncología e implantes trabeculares EBM/DMLS",
            "preguntaInicial": "Una paciente de 68 años presenta discontinuidad pélvica y defecto acetabular Paprosky IIIB con migración intrapélvica de la copa y cultivos negativos: ¿qué protocolo de imagen previo es obligatorio antes de diseñar un implante triflanged impreso en 3D y qué estrategia de fijación y plan de respaldo exige el quirófano?",
            "resumen": {
                "intro": "La planeación quirúrgica virtual (VSP) y la manufactura aditiva o impresión tridimensional (3D) han pasado de ser curiosidades experimentales a convertirse en herramientas indispensables en la ortopedia reconstructiva de alta complejidad. Desde imprimir un biomodelo económico para premoldear una placa acetabular antes de entrar al quirófano hasta diseñar guías de corte específicas para el paciente (PSI) o implantes pélvicos metálicos porosos a la medida, el residente de cuarto año debe dominar la cadena digital completa —adquisición DICOM, segmentación, validación biomecánica, esterilización y planes de contingencia— para indicar estas soluciones donde realmente cambian el pronóstico.",
                "secciones": [
                    {
                        "titulo": "Flujo digital completo: de la tomografía DICOM al modelo STL",
                        "rotulos": ["Protocolo DICOM <=1 mm", "Segmentación y MAR", "Malla STL y validación"],
                        "figura": fig_svg("r4-tec-planeacion-3d", "Cadena digital desde la adquisición DICOM hasta la fabricación de biomodelos, guías PSI e implantes metálicos 3D."),
                        "puntos": [
                            "Todo proyecto 3D comienza con la calidad de la imagen: se exige una tomografía computarizada helicoidal con cortes finos (0.5 a 1.0 mm), incremento contiguo, sin inclinación del gantry (0° tilt) y abarcando la articulación proximal y distal cuando se planifican correcciones axiales.",
                            "En presencia de material de osteosíntesis o prótesis metálicas previas es imprescindible aplicar algoritmos de reducción de artefacto metálico (MAR) y, en oncología, fusionar la TC ósea con la resonancia magnética (co-registro TC-RM) para delinear con exactitud la extensión intramedular y de partes blandas del tumor.",
                            "La segmentación consiste en separar digitalmente el tejido óseo de interés (mediante umbrales de unidades Hounsfield y corrección manual de zonas osteoporóticas) para exportar una malla tridimensional de triángulos en formato STL u OBJ.",
                            "Un error frecuente en hueso osteoporótico o metafisario es la 'perforación artificial' de corticales delgadas durante la segmentación automática, lo que lleva a sobreestimar defectos óseos o diseñar guías que no asientan sobre la superficie real.",
                            "Antes de autorizar la manufactura, el cirujano responsable —nunca únicamente el ingeniero biomédico— debe revisar interactivamente el modelo 3D, comprobar planos de osteotomía, trayectorias de tornillos y margen neurovascular, y emitir aprobación escrita formal.",
                            "En deformidades unilaterales de antebrazo, húmero, fémur o pelvis, adquirir la TC bilateral permite generar un modelo especular ('espejo') de la extremidad sana contralateral, ofreciendo una plantilla fisiológica exacta para restaurar longitud, rotación, traslación y congruencia articular."
                        ]
                    },
                    {
                        "titulo": "Biomodelos anatómicos 1:1 y premoldeado de implantes",
                        "rotulos": ["Escala real 1:1", "Premoldeado de placas", "Menor tiempo quirúrgico"],
                        "figura": fig_png("r4-adv-nb3-pelvis3d", "Reconstrucción pélvica compleja con apoyo en modelo 3D e implante trabecular personalizado."),
                        "puntos": [
                            "Los biomodelos anatómicos a escala real 1:1 fabricados mediante modelado por deposición fundida (FDM) o estereolitografía (SLA) representan el escalón más accesible y costo-efectivo de la impresión 3D hospitalaria ('point-of-care 3D printing').",
                            "En fracturas complejas del acetábulo (ambas columnas, columna anterior con hemitransversa posterior), meseta tibial posterior, pilón tibial o maluniones de radio distal, imprimir la pelvis o el segmento contralateral en espejo permite premoldear las placas de reconstrucción antes de la cirugía y esterilizarlas.",
                            "Diversos ensayos y metaanálisis demuestran que el uso de biomodelos 3D en trauma pélvico-acetabular y deformidades complejas reduce significativamente el tiempo quirúrgico (entre 20 y 40 minutos en promedio), la pérdida sanguínea intraoperatoria y el número de disparos de fluoroscopía.",
                            "Además de la planeación técnica, los biomodelos son una herramienta poderosa para el consentimiento informado: mostrar al paciente y a su familia en la mano la anatomía exacta de su deformidad o tumor eleva drásticamente la comprensión de riesgos y expectativas.",
                            "En formación de residentes, practicar la reducción y colocación de placas sobre un biomodelo plástico antes de la cirugía real acorta la curva de aprendizaje sin exponer al paciente a tiempos anestésicos prolongados.",
                            "En fracturas complejas de meseta tibial, pilón tibial o calcáneo, dividir el biomodelo en fragmentos codificados por color facilita elegir con precisión el abordaje (posteromedial, posterolateral o combinado) y anticipar la dirección óptima de los tornillos de soporte subcondral."
                        ]
                    },
                    {
                        "titulo": "Guías específicas para el paciente (PSI) en osteotomías y oncología",
                        "rotulos": ["Huella anatómica única", "Osteotomías multiplanares", "Márgenes oncológicos"],
                        "figura": fig_svg("r4-tec-planeacion-3d", "Principios de diseño y asentamiento de guías de corte específicas (PSI) en osteotomía y oncología."),
                        "puntos": [
                            "Las guías específicas para el paciente (Patient-Specific Instrumentation, PSI) son plantillas personalizadas fabricadas en polímeros biocompatibles esterilizables (p. ej. poliamida PA12 mediante sinterizado láser selectivo, SLS, o resinas médicas autoclavables) que encajan como una llave en una cerradura sobre una superficie ósea única.",
                            "En maluniones multiplanares complejas de antebrazo (radio/cúbito), húmero distal (cúbito varo), fémur o tibia, la planeación virtual calcula el plano exacto de osteotomía de cuña de apertura o cierre y la posición de los orificios de los tornillos ANTES del corte, de modo que al aplicar la placa el hueso se alinea automáticamente en los tres planos.",
                            "En cirugía oncológica de pelvis y sacro, donde la anatomía es profunda y no existen referencias geométricas simples, las guías PSI permiten ejecutar cortes tridimensionales con márgenes libres de tumor (R0) de precisión de 2 a 3 mm, preservando raíces sacras o articulaciones vecinas cuando es oncológicamente seguro.",
                            "El talón de Aquiles de cualquier guía PSI es la interposición de partes blandas: si queda periostio grueso, cápsula o tejido cicatricial en la zona de apoyo, la guía 'flota' unos milímetros y desvía el ángulo de corte; al mismo tiempo, no se deben resecar los osteofitos que el diseñador usó como tope anatómico.",
                            "Por el contrario, en artroplastia primaria de rodilla sin deformidad extraarticular severa, los metaanálisis demuestran que las guías PSI no superan de manera consistente a la instrumentación convencional en alineación ni en resultados funcionales, por lo que su indicación selectiva debe reservarse para canales obstruidos, hardware retenido o deformidades extraarticulares.",
                            "Al diseñar una guía PSI para resecciones oncológicas o maluniones, incluir mangas metálicas protectoras en las ranuras de sierra y orificios de pines evita que la sierra oscilante desgaste el polímero y libere partículas plásticas dentro del campo quirúrgico."
                        ]
                    },
                    {
                        "titulo": "Implantes metálicos personalizados por manufactura aditiva (EBM y DMLS)",
                        "rotulos": ["Titanio Ti-6Al-4V", "Porosidad trabecular", "Paprosky IIIB y pelvis"],
                        "figura": fig_png("r4-adv-nb3-pelvis3d", "Prótesis pélvica personalizada en titanio trabecular impreso en 3D para reconstrucción de grandes defectos."),
                        "puntos": [
                            "La manufactura aditiva metálica construye implantes capa por capa fundiendo polvo fino de aleación de titanio (Ti-6Al-4V) o tantalio mediante láser (DMLS/SLM) o haz de electrones (EBM), logrando geometrías internas imposibles de mecanizar por fresado tradicional.",
                            "Su mayor ventaja biológica es el diseño de arquitecturas porosas trabeculares controladas (tamaño de poro de 500 a 700 micras, porosidad 60–75 %) que emulan el módulo elástico del hueso esponjoso, disminuyen el estrés protector (stress shielding) y promueven la osteointegración profunda.",
                            "Las indicaciones de mayor impacto clínico incluyen defectos acetabulares masivos Paprosky IIIB con discontinuidad pélvica (copas triflanged personalizadas con tornillos dirigidos al hueso ilíaco remanente, isquion y pubis), reconstrucciones pélvicas post-resección oncológica (Enneking-Dunham II/I+II) y pérdidas segmentarias masivas de tobillo/astrágalo.",
                            "Cada implante metálico a medida debe incorporar trayectorias de tornillos planificadas hacia los corredores óseos de mayor densidad en la TC (corredor supraacetabular, columna posterior, ala sacra) y superficies pulidas en zonas de contacto con tendones o vasos.",
                            "La principal vulnerabilidad de estas reconstrucciones masivas sigue siendo la infección periprotésica profunda (10–25 % en series oncológicas y revisiones complejas) y el aflojamiento aséptico de bridas si no se logra estabilidad primaria absoluta con múltiples tornillos divergentes.",
                            "En defectos segmentarios diafisarios o artrodesis complejas de tobillo tras falla de prótesis o osteomielitis curada, las jaulas trabeculares impresas a medida rellenas con autoinjerto esponjoso restauran la longitud de la extremidad y permiten carga temprana estable con tasas de fusión superiores al 80–85 %."
                        ]
                    },
                    {
                        "titulo": "Plazos logísticos, planes de contingencia y seguridad en quirófano",
                        "rotulos": ["Ventana 4–8 semanas", "Progresión tumoral", "Plan B obligatorio"],
                        "figura": fig_svg("r4-tec-planeacion-3d", "Lista de verificación preoperatoria para cirugía con guías PSI e implantes personalizados."),
                        "puntos": [
                            "El diseño colaborativo, análisis por elementos finitos, impresión metálica, tratamiento térmico, limpieza de polvo residual, empaque y esterilización de un implante custom requiere típicamente de 4 a 8 semanas.",
                            "Por ese plazo, los implantes metálicos personalizados no son viables para fracturas agudas ni para tumores malignos de crecimiento acelerado sin control neoadyuvante; si pasa más de 4–6 semanas en un sarcoma agresivo, la TC original puede haber quedado obsoleta por progresión tumoral.",
                            "Es indispensable verificar el método de esterilización validado para cada material: ciertos polímeros fotocurables se deforman con autoclave de vapor a 134 °C y requieren plasma de peróxido de hidrógeno o óxido de etileno; deformar una guía en la central de esterilización arruina toda la precisión.",
                            "Antes de iniciar la cirugía debe existir un 'Plan B' completo en sala (implantes modulares de revisión, conos/aumentos de tantalio, injerto estructural o placas convencionales) por si durante la exposición la pérdida ósea real supera lo estimado en la TC o la guía no asienta.",
                            "Guardar una copia impresa estéril (o pantalla visible) de las capturas paso a paso de la planeación virtual —indicando qué pin va primero, la longitud exacta de cada tornillo y el orden de corte— evita confusiones durante los momentos críticos del procedimiento.",
                            "También es recomendable solicitar junto con el implante definitivo una réplica de prueba ('trial') impresa en polímero esterilizable y el biomodelo óseo del defecto, permitiendo ensayar el asiento exacto y rebajar pequeños osteofitos antes de abrir el costoso implante metálico final."
                        ]
                    },
                    {
                        "titulo": "Regulación, impresión hospitalaria (Point-of-Care) y responsabilidad profesional",
                        "rotulos": ["Dispositivos a medida", "Trazabilidad y COFEPRIS", "Responsabilidad médica"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Control de calidad, verificación de trazabilidad y lista de seguridad antes de implantar dispositivos personalizados."),
                        "puntos": [
                            "Los dispositivos médicos impresos en 3D se clasifican regulatoriamente según su contacto e invasividad: un biomodelo anatómico puramente visual fuera del campo estéril tiene bajo riesgo, mientras que una guía PSI en contacto con hueso o un implante metálico permanente exigen estándares estrictos de biocompatibilidad (ISO 10993), validación mecánica y trazabilidad de lote.",
                            "En el entorno regulatorio mexicano (COFEPRIS y NOM-241-SSA1 de buenas prácticas de fabricación) y bajo criterios internacionales (FDA/MDR), el fabricante del dispositivo personalizado debe documentar la materia prima, el proceso de impresión, la limpieza de partículas metálicas y la validación de esterilización.",
                            "Cuando un hospital monta un laboratorio propio de impresión 3D ('point-of-care'), los biomodelos educativos y de planeación preoperatoria fuera de campo estéril son viables con control de calidad interno, pero fabricar guías intraoperatorias o implantes sin sistema de gestión de calidad certificado y autorización sanitaria expone a graves riesgos legales y de seguridad del paciente.",
                            "La aprobación final del diseño 3D corresponde legal y éticamente al cirujano tratante: delegar decisiones de margen oncológico o fijación mecánica exclusivamente al proveedor de ingeniería representa una falla de responsabilidad profesional.",
                            "Documentar en el expediente clínico la versión del plan aprobado, el número de serie del implante personalizado y el consentimiento informado específico que mencione su naturaleza hecha a la medida protege al paciente y al equipo quirúrgico.",
                            "El seguimiento clínico y radiográfico prospectivo de todos los implantes personalizados mediante un registro institucional (con evaluación de osteointegración a 6, 12 y 24 meses y complicaciones) resulta éticamente obligatorio para auditar su supervivencia real y justificar su costo."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Niveles de aplicación de la impresión 3D en Traumatología y Ortopedia",
                    "columnas": ["Nivel 3D", "Material típico", "Tiempo / Costo", "Indicación principal", "Requisito regulatorio"],
                    "filas": [
                        ["Biomodelo 1:1 no estéril", "PLA / ABS / resina SLA", "Horas · Muy bajo", "Planeación y consentimiento en trauma complejo", "Control dimensional interno"],
                        ["Biomodelo esterilizable", "Resina biocompatible / PA12", "1–3 días · Bajo", "Premoldeado intraoperatorio de placas pélvicas", "Biocompatibilidad + ciclo validado"],
                        ["Guía de corte (PSI)", "Poliamida PA12 (SLS) / resina médica", "1–3 semanas · Medio", "Osteotomías multiplanares y márgenes oncológicos", "Validación estéril + diseño aprobado"],
                        ["Implante metálico custom", "Titanio Ti-6Al-4V (EBM/DMLS)", "4–8 semanas · Alto", "Paprosky IIIB, hemipelvectomías, defectos masivos", "ISO 10993, validación mecánica, registro/permiso sanitario"]
                    ]
                },
                "banderas_rojas": [
                    "Tomografía preoperatoria con cortes mayores a 1.5–2 mm o artefacto metálico severo sin algoritmo MAR: produce modelos inexactos y guías PSI que no asientan.",
                    "Esterilizar una guía polimérica en autoclave de vapor a alta temperatura sin verificar compatibilidad térmica: la deformación milimétrica invalida los cortes.",
                    "Entrar a quirófano con un implante custom sin contar con un Plan B modular de rescate disponible en sala.",
                    "Usar una planeación 3D obtenida hace >6–8 semanas en un sarcoma de alto grado sin repetir estudio para descartar progresión tumoral."
                ],
                "perlas": [
                    "Al preparar el hueso para una guía PSI, limpia bien el periostio y el tejido blando del área de apoyo, pero NO reseques los osteofitos que el diseño utiliza como referencia de anclaje.",
                    "El beneficio más costo-efectivo de la impresión 3D en un hospital público es imprimir biomodelos 1:1 de fracturas de acetábulo y meseta tibial para premoldear las placas antes de abrir piel.",
                    "El cirujano aprueba la biología y la mecánica; el ingeniero ejecuta el CAD: nunca apruebes un plan 3D sin revisar los cortes axiales originales junto con la malla."
                ]
            },
            "guion": {
                "entrada": "Continuamos en el bloque de innovación tecnológica con la planeación quirúrgica virtual y la impresión 3D. Esta herramienta ha revolucionado la reconstrucción pélvica, las osteotomías multiplanares y la cirugía oncológica. Vamos a recorrer paso a paso cómo transformar una tomografía en una solución segura en quirófano.",
                "puentes": [
                    "Todo nace en la calidad de la imagen. Revisemos los requisitos del protocolo DICOM, la segmentación ósea y por qué el cirujano jamás debe delegar ciegamente la validación de la malla 3D.",
                    "Antes de pensar en implantes costosos, veamos el escalón más rentable y práctico para cualquier servicio de ortopedia: los biomodelos anatómicos a escala real y el premoldeado preoperatorio de placas.",
                    "En el segundo nivel entran las guías específicas para el paciente o PSI: cómo nos permiten ejecutar cortes oncológicos y osteotomías tridimensionales con precisión milimétrica y cuál es el error más común al colocarlas.",
                    "Ahora pasemos a la cumbre tecnológica: los implantes metálicos de titanio trabecular impresos en 3D para defectos acetabulares masivos y reconstrucción pélvica oncológica.",
                    "Toda planeación personalizada tiene limitaciones logísticas. Analicemos tiempos de fabricación, compatibilidad de esterilización y la regla de oro del Plan B en sala.",
                    "Por último, revisemos el marco regulatorio y la responsabilidad médico-legal de la impresión 3D hospitalaria y de los implantes hechos a medida."
                ],
                "cierre": "La impresión 3D no es para todos los casos: úsala donde la anatomía normal se perdió y donde la geometría tridimensional define el éxito. Con buena imagen, validación quirúrgica estricta y un Plan B listo, es una de las mejores herramientas de la ortopedia moderna."
            },
            "tarjetas": [
                card("¿Qué grosor máximo de corte tomográfico se exige para planeación virtual e impresión 3D precisa?", "Cortes finos contiguos de 0.5 a 1.0 mm, sin inclinación del gantry (0° tilt) y con reducción de artefacto metálico (MAR) si hay implantes previos."),
                card("¿Qué beneficio aporta la fusión TC-RM en la planeación 3D de un sarcoma pélvico?", "Combina la geometría cortical exacta de la TC para diseñar las guías PSI con la extensión real intramedular y de partes blandas de la RM."),
                card("¿Cuál es la aplicación más costo-efectiva de la impresión 3D en trauma acetabular complejo?", "Imprimir un biomodelo 1:1 (o en espejo del lado sano) para premoldear y esterilizar las placas antes de la cirugía, reduciendo tiempo quirúrgico y sangrado."),
                card("¿Qué precaución anatómica es crítica al asentar una guía de corte PSI sobre el hueso?", "Limpiar meticulosamente el periostio y partes blandas de la huella de apoyo, pero SIN resecar los osteofitos usados por el diseño como tope de referencia."),
                card("¿Qué dicen los metaanálisis sobre guías PSI en artroplastia primaria de rodilla sin deformidad extraarticular?", "No superan de manera consistente a la instrumentación convencional en alineación ni resultados funcionales; se reservan para deformidades extraarticulares o canales obstruidos."),
                card("¿Qué técnicas de manufactura aditiva fabrican implantes ortopédicos metálicos porosos en titanio?", "Sinterizado láser directo de metal (DMLS/SLM) y fusión por haz de electrones (EBM) sobre polvo de Ti-6Al-4V."),
                card("¿Qué tamaño de poro y porosidad optimizan la osteointegración en titanio trabecular impreso en 3D?", "Poros de 500 a 700 micras con porosidad total de 60 a 75 %, reduciendo el módulo elástico y favoreciendo el crecimiento óseo interno."),
                card("¿Cuáles son las indicaciones estrella de implantes metálicos impresos a medida?", "Defectos acetabulares masivos Paprosky IIIB con discontinuidad pélvica, reconstrucciones oncológicas pélvicas (Enneking-Dunham) y pérdidas segmentarias masivas."),
                card("¿Cuál es el plazo habitual para diseñar, fabricar y esterilizar un implante metálico personalizado?", "De 4 a 8 semanas, lo que limita su uso en trauma agudo o tumores de crecimiento explosivo sin control neoadyuvante."),
                card("¿Qué riesgo existe al esterilizar una guía PSI de resina fotocurada en autoclave a 134 °C sin validación?", "Deformación térmica de la guía, lo que arruina el asentamiento anatómico y desvía los planos de osteotomía."),
                card("¿Qué significa la regla del 'Plan B' en cirugía con implantes 3D personalizados?", "Disponer siempre en quirófano de implantes modulares estándar de rescate por si la pérdida ósea intraoperatoria excede la TC o la guía no ajusta."),
                card("¿Quién asume la responsabilidad clínica final del diseño de una guía PSI o implante personalizado?", "El cirujano tratante que revisa y aprueba formalmente el plan quirúrgico virtual, nunca exclusivamente el ingeniero biomédico.")
            ],
            "preguntas": [
                preg("Para diseñar una guía de corte específica (PSI) para una osteotomía correctiva de malunión tridimensional del radio distal, ¿qué protocolo de imagen debes solicitar?",
                     ["Radiografías simples AP y lateral con regla metálica", "TC con cortes finos <=1 mm sin gantry tilt incluyendo todo el antebrazo bilateral (espejo sano)", "Ultrasonido Doppler de alta resolución", "TC con cortes de 5 mm exclusivamente de la muñeca"], 1,
                     "Los cortes finos <=1 mm permiten reconstrucción STL submilimétrica y el antebrazo contralateral sirve como plantilla fisiológica en espejo."),
                preg("Durante una resección oncológica pélvica con guía PSI, el ayudante intenta asentar la guía y nota que bascula 3 mm sobre el hueso ilíaco. ¿Cuál es la causa técnica más frecuente y la solución inmediata?",
                     ["Empujar la guía con martillo hasta fijarla", "Interposición de periostio/partes blandas en la huella de apoyo (o resección involuntaria de un relieve de referencia); revisar limpieza tisular y cotejar con el biomodelo 1:1 antes de cortar", "Cortar libremente sin revisar el modelo", "Duplicar la velocidad de la sierra oscilante"], 1,
                     "Cualquier tejido blando interpuesto impide el encaje único de la PSI; si tras limpiar no asienta perfectamente, se debe verificar en el biomodelo o cambiar a navegación/referencias abiertas."),
                preg("¿Qué ventaja clínica demuestran consistentemente los biomodelos anatómicos 3D en fracturas complejas de acetábulo?",
                     ["Eliminan la necesidad de abordajes quirúrgicos", "Permiten premoldear las placas antes de la incisión, reduciendo tiempo quirúrgico, sangrado y exposición a fluoroscopía", "Aumentan la resistencia del cartílago acetabular", "Permiten dar carga completa al día siguiente"], 1,
                     "El premoldeado preoperatorio sobre el biomodelo en espejo agiliza la fijación interna y reduce maniobras de moldeado repetidas dentro de un campo profundo."),
                preg("¿Por qué los implantes metálicos personalizados impresos por EBM/DMLS incorporan zonas de titanio poroso trabecular en su interfaz ósea?",
                     ["Para reducir el peso del paquete de envío", "Para disminuir el módulo elástico (menos stress shielding) y favorecer la osteointegración biológica profunda", "Para disolverse en 6 meses como un polímero reabsorbible", "Para evitar que aparezcan en radiografías de control"], 1,
                     "La estructura trabecular de 500–700 micras permite invasión vascular y ósea, mejorando la fijación biológica a largo plazo."),
                preg("Un paciente con osteosarcoma pélvico de alto grado tiene una TC de hace 9 semanas mientras esperaba un implante custom sin haber respondido a quimioterapia. ¿Cuál es el mayor riesgo de operar directamente con ese diseño antiguo?",
                     ["Que el titanio haya caducado", "Progresión tumoral que invalide los márgenes planeados, provocando resección intralesional (R1/R2) o falta de ajuste del implante", "Que el paciente haya ganado masa ósea", "Que las suturas no cierren"], 1,
                     "Los sarcomas sin respuesta pueden expandirse en semanas; siempre se debe reestadificar con imagen reciente antes de ejecutar una planeación antigua."),
                preg("¿Cuál es la complicación posoperatoria más frecuente y devastadora tras una reconstrucción acetabular o pélvica masiva con implante metálico 3D personalizado?",
                     ["Alergia al polietileno", "Infección periprotésica profunda (10–25 % en revisiones masivas y oncología)", "Osificación heterotópica asintomática grado I", "Discrepancia de 2 mm"], 1,
                     "Los tiempos prolongados, la gran superficie metálica y los tejidos previamente irradiados o multioperados elevan marcadamente el riesgo de infección profunda."),
                preg("Un servicio de ortopedia decide imprimir en una impresora 3D de escritorio del hospital una guía de corte en plástico PLA estándar y esterilizarla en autoclave para usarla en una osteotomía tibial. ¿Qué error grave se comete?",
                     ["Ninguno, el PLA resiste 150 °C", "El PLA no es biocompatible para contacto óseo quirúrgico, se deforma a ~60 °C en autoclave y carece de validación sanitaria como dispositivo médico", "Solo falta teñirlo de azul", "Se requiere únicamente remojarlo en alcohol 10 minutos"], 1,
                     "El PLA de escritorio se reblandece alrededor de 55–65 °C y no cumple ISO 10993 ni regulación sanitaria para contacto intraoperatorio estéril."),
                preg("¿En cuál de los siguientes escenarios de ATR tiene mayor justificación técnica el uso de guías PSI o planeación 3D?",
                     ["Gonartrosis primaria leve sin deformidad extraarticular", "Deformidad femoral extraarticular severa o presencia de clavo/material retenido que impide introducir la guía intramedular convencional", "Paciente con meniscopatía degenerativa sin artrosis", "Artroscopia diagnóstica de rodilla"], 1,
                     "Cuando el canal femoral está obstruido o existe angulación diafisaria severa, las guías PSI permiten planear cortes sin invadir el canal intramedular.")
            ],
            "caso": {
                "titulo": "Revisión acetabular Paprosky IIIB con copa triflanged impresa en 3D",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en consulta de alta especialidad a una mujer de 68 años con aflojamiento aséptico crónico de una revisión previa de cadera, migración intrapélvica de la copa y defecto acetabular Paprosky IIIB con discontinuidad pélvica. Ya descartaste infección periprotésica (VSG, PCR y aspiración sinovial negativas). Planean un implante acetabular triflanged personalizado en titanio trabecular 3D. ¿Qué paso inicial es indispensable antes de enviar el archivo al fabricante?",
                        "opciones": [
                            {"t": "Solicitar TC pélvica con cortes <=1 mm, protocolo de reducción de artefacto metálico (MAR) y angiotomografía si la copa migró medial a la línea de Köhler, revisando personalmente la segmentación y los corredores de tornillos", "ok": True, "ir": "n2", "fb": "Correcto. La TC fina con MAR permite modelar el hueso real remanente y la angio-TC descarta adherencia de los vasos ilíacos externos a la copa migrada."},
                            {"t": "Enviar únicamente la radiografía AP de pelvis y las medidas de la copa anterior para que el ingeniero diseñe el implante", "ok": False, "ir": "n1", "fb": "Imposible: sin TC 3D fina no pueden calcularse la geometría del defecto ni los corredores óseos para los tornillos."},
                            {"t": "Pedir TC con cortes de 5 mm para reducir el tamaño del archivo DICOM", "ok": False, "ir": "n1", "fb": "Error técnico: cortes de 5 mm destruyen la precisión de superficie y hacen que las bridas del implante no asienten en el hueso real."}
                        ]
                    },
                    "n2": {
                        "texto": "Seis semanas después llega el implante custom estéril junto con un biomodelo pélvico estéril y guías de fresado. Durante el abordaje posterolateral extendido y tras retirar la copa migrada, descubres que el defecto del borde ilíaco posterior es ligeramente mayor de lo previsto, pero la brida ilíaca y la isquiática asientan bien tras limpiar fibrosis y rellenar la cavidad con aloinjerto morcelizado. ¿Cuál es la prioridad biomecánica al fijar la copa personalizada?",
                        "opciones": [
                            {"t": "Verificar la congruencia exacta contra el biomodelo, lograr estabilidad primaria absoluta con múltiples tornillos divergentes largos hacia el corredor supraacetabular, isquion y pubis según el mapa preoperatorio, y cementar una copa de doble movilidad en la orientación funcional", "ok": True, "ir": "fin", "fb": "Excelente. La fijación rígida con tornillos largos en hueso sano más doble movilidad maximiza osteointegración y minimiza el riesgo de luxación en reconstrucciones masivas."},
                            {"t": "Colocar solo dos tornillos cortos de 20 mm en la brida superior para ahorrar tiempo quirúrgico", "ok": False, "ir": "n2", "fb": "Falla garantizada: en discontinuidad pélvica el micromovimiento impide la osteointegración del titanio trabecular y provoca fatiga de tornillos."},
                            {"t": "Ignorar el plan de trayectorias de tornillos y dirigir todos los tornillos hacia el cuadrante anterosuperior del acetábulo", "ok": False, "ir": "n2", "fb": "Peligro mortal: el cuadrante anterosuperior es la zona de riesgo vascular directo de la arteria y vena ilíacas externas."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Reconstrucción ejecutada con precisión y seguridad. Integraste angio-TC con MAR, revisión activa del diseño 3D, verificación con biomodelo y fijación rígida respetando los cuadrantes seguros de Wasielewski."
                    }
                }
            },
            "guias": [
                {"nombre": "PubMed — 3D Printing and Patient-Specific Instrumentation in Complex Orthopaedic Reconstruction and Oncology", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/36988421/"},
                {"nombre": "PMC — Clinical Applications and Regulatory Considerations of Point-of-Care 3D Printing in Orthopedics", "anio": 2022, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9284122/"},
                {"nombre": "DOF México — NOM-241-SSA1-2021 Buenas prácticas de fabricación de dispositivos médicos", "anio": 2021, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5638793&fecha=20/12/2021"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "r4-tec-mis-endoscopia-avanzada",
            "numero": 3,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Cirugía mínimamente invasiva y endoscópica avanzada",
            "subtitulo": "Endoscopía de columna, fijación percutánea guiada por navegación 3D y reducción de radiación intraoperatoria",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Endoscopía espinal uniportal/UBE, fijación percutánea pélvica navegada 3D y principio ALARA",
            "preguntaInicial": "Un varón de 34 años con disrupción sacroilíaca desplazada y sacro dismórfico será operado con tornillos iliosacros percutáneos guiados por navegación 3D: ¿qué paso es indispensable antes del escaneo 3D y qué reglas del principio ALARA protegen al equipo quirúrgico durante el control fluoroscópico?",
            "resumen": {
                "intro": "La cirugía mínimamente invasiva (MIS) en Traumatología y Ortopedia tiene un propósito biológico concreto: preservar la inserción muscular, la irrigación perióstica y los estabilizadores ligamentarios mientras se cumplen los mismos objetivos mecánicos y neurológicos que en la cirugía abierta. En el último año de residencia te enfrentarás a procedimientos altamente técnicos como la endoscopía espinal uniportal y biportal (UBE), la fijación percutánea pélvico-sacra y espinal guiada por navegación 3D, y la gestión rigurosa de la seguridad radiológica ocupacional bajo el principio ALARA.",
                "secciones": [
                    {
                        "titulo": "Endoscopía espinal uniportal (transforaminal e interlaminar) y biportal (UBE)",
                        "rotulos": ["Triángulo de Kambin", "Interlaminar L5-S1", "Endoscopía biportal UBE"],
                        "figura": fig_svg("r4-tec-mis-endoscopia", "Anatomía del triángulo de Kambin, abordajes endoscópicos de columna y principios de seguridad radiológica."),
                        "puntos": [
                            "La endoscopía espinal completa (full-endoscopic) opera a través de una incisión de 7–10 mm bajo irrigación salina continua, preservando el músculo multífido, los ligamentos interespinosos y la estabilidad facetaria, con mínima pérdida hemática y alta ambulatoria o en 24 horas en casos seleccionados.",
                            "El abordaje transforaminal accede al disco y al receso lateral a través del triángulo de seguridad de Kambin, delimitado por la raíz nerviosa saliente (hipotenusa superior-anterior), el platillo vertebral superior de la vértebra inferior (base) y el borde lateral de la raíz pasante o apófisis articular superior (cateto posterior).",
                            "En el nivel L5–S1, una cresta ilíaca alta y procesos transversos anchos con frecuencia bloquean la trayectoria transforaminal, por lo que suele preferirse el abordaje interlaminar aprovechando la amplitud natural de la ventana interlaminar L5–S1.",
                            "La endoscopía biportal unilateral (UBE) separa el portal de visualización (óptica artroscópica estándar de 0° o 30°) del portal de trabajo (instrumentos convencionales de columna como pinzas de Kerrison y fresas de alta velocidad), ofreciendo gran libertad de triangulación y una curva de aprendizaje más corta para descompresiones bilaterales por estenosis del canal ('over-the-top').",
                            "El manejo de la bomba de irrigación es vital: la presión hidrostática debe mantenerse baja (25–35 mmHg) con flujo de salida libre; presiones elevadas o tiempo prolongado sin drenaje pueden desencadenar hipertensión epidural, cefalea intensa, crisis convulsivas o síndrome compartimental retroperitoneal en abordajes transforaminales.",
                            "La anatomía fluoroscópica de seguridad al posicionar la cánula transforaminal exige confirmar en proyección AP que la punta de la aguja NO cruce medialmente la línea interpedicular medial antes de alcanzar el muro posterior vertebral en la proyección lateral, protegiendo el saco tecal de perforación inadvertida."
                        ]
                    },
                    {
                        "titulo": "Complicaciones específicas de la endoscopía espinal y criterios de conversión",
                        "rotulos": ["Disestesia de GRD", "Desgarro dural", "Hematoma epidural"],
                        "figura": fig_png("r3-col-nb3-lumbar", "Relación del ganglio de la raíz dorsal y saco tecal en los recesos laterales lumbares."),
                        "puntos": [
                            "La complicación más frecuente del abordaje transforaminal (2–8 % en curva temprana) es la disestesia posoperatoria transitoria por irritación o compresión del ganglio de la raíz dorsal (GRD) saliente con la cánula de trabajo; se minimiza realizando foraminoplastía controlada sobre el borde ventral de la apófisis articular superior y evitando retracción excesiva.",
                            "Los desgarros durales incidentales en endoscopía son difíciles de suturar de forma directa; los pequeños (<4–5 mm) sin herniación radicular suelen manejarse con parche de colágeno/sellante de fibrina, reducción inmediata de presión de irrigación y cierre hermético de piel/fascia, mientras que los desgarros grandes con atrapamiento radicular exigen conversión a microcirugía abierta.",
                            "La descompresión incompleta o los fragmentos discales migrados retenidos son la primera causa de reintervención temprana durante los primeros 30–50 casos de la curva de aprendizaje; identificar claramente el borde lateral de la raíz pasante pulsátil libre confirma la descompresión.",
                            "Un hematoma epidural posoperatorio sintomático se presenta con dolor radicular intenso creciente y déficit motor progresivo en las primeras horas y exige evacuación quirúrgica urgente.",
                            "La indicación de endoscopía no sustituye la fusión cuando existe inestabilidad segmentaria manifiesta (espondilolistesis móvil dinámica o deformidad severa): descomprimir mínimamente un segmento inestable no corrige el dolor mecánico y puede acelerar el colapso.",
                            "En abordajes transforaminales altos (L1–L3) o con trayectorias demasiado anteriores existe riesgo real de lesionar estructuras retroperitoneales (vasos segmentarios, uréter, colon o riñón), por lo que la planeación del ángulo de entrada cutáneo directamente sobre la TC/RM axial preoperatoria es obligatoria."
                        ]
                    },
                    {
                        "titulo": "Fijación percutánea pélvico-sacra y espinal guiada por navegación 3D",
                        "rotulos": ["Corredores óseos", "Tornillos S1/S2", "TC intraoperatoria"],
                        "figura": fig_png("r4-adv-nb3-pelvis-atc", "Anatomía pélvica profunda y corredores óseos para fijación percutánea segura."),
                        "puntos": [
                            "La fijación percutánea de fracturas del anillo pélvico (tornillos iliosacros en S1/S2, tornillos transiliosacros y tornillos retrógrados/anterógrados de rama púbica o columna posterior) reduce drásticamente el sangrado, las infecciones de herida y el trauma de partes blandas respecto a los abordajes abiertos posteriores.",
                            "Sin embargo, los corredores óseos seguros pélvicos son estrechos —especialmente en sacro dismórfico, presente en hasta 30–40 % de la población— donde el corredor S1 es oblicuo y angosto y una desviación de pocos grados puede lesionar la raíz L5 anterior, el plexo sacro en el foramen S1 o los vasos ilíacos internos.",
                            "La navegación 3D acoplada a arco en O o arco en C 3D intraoperatorio permite visualizar simultáneamente planos axial, coronal y sagital virtuales del corredor óseo, elevando la precisión de tornillos iliosacros y pediculares toracolumbares y verificando la posición final antes de despertar al paciente.",
                            "En trauma espinal sin déficit neurológico que requiere estabilización posterior (fracturas estallido sin compresión crítica o lesiones en hiperextensión en columna anquilosada DISH/EA), la fijación pedicular percutánea guiada por navegación 3D disminuye la morbilidad sistémica y la pérdida sanguínea de forma notable.",
                            "La limitación crucial en trauma inestable es que si los fragmentos pélvicos o vertebrales se desplazan después de adquirir el escaneo 3D (por ejemplo al reducir una fractura con pinzas o comprimir un tornillo), el mapa virtual deja de reflejar la anatomía real: la navegación 3D exige estabilidad previa de la reducción o nueva adquisición tras reducir.",
                            "Independientemente de usar navegación 3D, el cirujano debe dominar las proyecciones fluoroscópicas clásicas pélvicas (inlet, outlet y lateral verdadera del sacro con superposición de las líneas ilíacas densas) para validar visualmente cada guía antes de pasar el tornillo definitivo."
                        ]
                    },
                    {
                        "titulo": "Principio ALARA y protección radiológica integral del equipo quirúrgico",
                        "rotulos": ["Tiempo-Distancia-Blindaje", "Ley cuadrado inverso", "Tubo abajo"],
                        "figura": fig_svg("r4-tec-mis-endoscopia", "Geometría segura del arco en C y medidas cuantitativas del principio ALARA en quirófano."),
                        "puntos": [
                            "Los traumatólogos y cirujanos de columna que realizan procedimientos percutáneos figuran entre los especialistas médicos con mayor exposición acumulada a radiación dispersa (scatter), la cual se asocia con mayor riesgo de cataratas subcapsulares posteriores, tumores tiroideos y neoplasias en manos y mama.",
                            "El principio ALARA (As Low As Reasonably Achievable) descansa en tres pilares físicos: Tiempo (modo pulsado de baja frecuencia, disparos cortos, nunca pedal continuo, uso de imagen congelada), Distancia (ley del cuadrado inverso: duplicar la distancia desde el paciente reduce la dosis a una cuarta parte) y Blindaje.",
                            "La orientación del arco en C modifica dramáticamente la radiación al equipo: en proyección AP el tubo emisor de rayos X debe colocarse SIEMPRE debajo de la mesa quirúrgica y el intensificador/detector plano arriba, de modo que la radiación dispersa rebote hacia el suelo y piernas en vez de hacia ojos y tiroides.",
                            "En proyección lateral, el cirujano debe posicionarse en el lado del receptor/detector y NO en el lado del tubo emisor, donde la intensidad de radiación dispersa puede ser 4 a 10 veces mayor.",
                            "La colimación estrecha al área exacta de interés no solo reduce la dosis al paciente y al cirujano al disminuir el volumen irradiado, sino que mejora el contraste y nitidez de la imagen fluoroscópica.",
                            "Mantener el receptor lo más cerca posible del paciente y el tubo lo más alejado posible maximiza el campo visual, reduce la dosis cutánea de entrada al paciente y disminuye la dispersión hacia el personal; asimismo, el uso de mini-arco en C en cirugía de mano y pie reduce significativamente la exposición sistémica pero sigue exigiendo evitar que las manos entren en el haz directo."
                        ]
                    },
                    {
                        "titulo": "Equipos de protección personal (EPP), dosimetría y límites ocupacionales",
                        "rotulos": ["Delantal 0.5 mm Pb", "Gafas y collarín", "Dosimetría reglamentaria"],
                        "figura": fig_png("asepsia-nb3-vestido-quirurgico", "Integración de protección radiológica debajo de la bata estéril y ergonomía en quirófano."),
                        "puntos": [
                            "El equipo de protección personal obligatorio en procedimientos guiados por fluoroscopía comprende delantal emplomado envolvente (equivalencia mínima de 0.5 mm de plomo en frente), protector tiroideo (reduce >90 % la dosis a tiroides) y gafas emplomadas con protección lateral (0.75 mm Pb) para prevenir cataratas radioinducidas.",
                            "El límite internacional recomendado por la ICRP (Comisión Internacional de Protección Radiológica) para el cristalino fue reducido drásticamente a 20 mSv/año promediado en 5 años (sin superar 50 mSv en un solo año), lo que hace inaceptable operar MIS sin lentes emplomados.",
                            "El límite ocupacional de dosis efectiva de cuerpo entero es de 20 mSv/año promediado en 5 años (máximo 50 mSv en un año) y 500 mSv/año en extremidades/piel; las manos del cirujano NUNCA deben entrar directamente en el haz primario de rayos X (usar pinzas largas o soportes radiotransparentes).",
                            "En residentes y cirujanas embarazadas, al declarar el embarazo la dosis al feto durante el resto de la gestación no debe superar 1 mSv (requiriendo delantal específico abdominal y dosímetro fetal bajo el delantal).",
                            "Los delantales emplomados deben colgarse en percheros adecuados y jamás doblarse, pues las fracturas internas del blindaje pasan desapercibidas a simple vista y exigen inspección fluoroscópica periódica anual.",
                            "El uso constante de dosímetro personal (colocado en el cuello por fuera del delantal para estimar dosis a tiroides/cristalino y, cuando se utiliza doble dosimetría, un segundo dosímetro bajo el delantal a nivel torácico) permite auditar la exposición acumulada mensual y corregir hábitos riesgosos tempranamente."
                        ]
                    },
                    {
                        "titulo": "Indicaciones racionales, curva de aprendizaje y ética de la mínima invasión",
                        "rotulos": ["Objetivos intactos", "Simulación previa", "Conversión oportuna"],
                        "figura": fig_svg("r4-tec-mis-endoscopia", "Criterios de selección, curva de aprendizaje y conversión segura en cirugía mínimamente invasiva."),
                        "puntos": [
                            "La premisa ética fundamental de la MIS es que la reducción de la incisión jamás debe comprometer la calidad de la reducción articular, la estabilidad mecánica ni la descompresión neurológica: una 'cicatriz bonita' con una fractura mal reducida o una raíz comprimida es un fracaso quirúrgico.",
                            "En trauma de extremidades (MIPO — osteosíntesis con placa mínimamente invasiva), las malrotaciones y alteraciones de longitud son más frecuentes que en técnica abierta; controlar la rotación con el cable de cauterio, la forma del trocánter menor o comparación clínica bilateral es obligatorio antes de bloquear la placa.",
                            "Las técnicas endoscópicas espinales presentan una curva de aprendizaje pronunciada (típicamente 20 a 40 casos para estabilizar tiempos y reducir complicaciones), por lo que su adquisición segura exige talleres en cadáver/simulador, observación en centros de alto volumen y selección inicial de casos sencillos (hernias blandas paramedianas L4–L5 sin estenosis calcificada).",
                            "En cirugía ambulatoria o de estancia corta por MIS deben establecerse protocolos escritos de egreso seguro: control del dolor oral, micción espontánea, exploración neurológica documentada y signos de alarma claros para reingreso inmediato.",
                            "El buen cirujano MIS es aquel que sabe exactamente cuándo NO usar MIS y cuándo convertir tempranamente a abordaje abierto antes de que la frustración o el sangrado pongan en riesgo al paciente.",
                            "Evaluar el tiempo quirúrgico, la exposición a radiación y el costo de consumibles desechables frente al beneficio clínico real (menos dolor, menor sangrado y egreso más rápido) mantiene la práctica mínimamente invasiva anclada en la medicina basada en evidencia y no en tendencias comerciales."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Referencia rápida de protección radiológica y técnicas MIS avanzadas",
                    "columnas": ["Aspecto", "Regla técnica de oro", "Impacto clínico / físico"],
                    "filas": [
                        ["Posición tubo arco C (AP)", "Tubo abajo de la mesa, receptor arriba", "Desvía radiación dispersa hacia suelo, no hacia ojos/tiroides"],
                        ["Posición cirujano (Lateral)", "Ubicarse del lado del receptor/detector", "4–10× menos radiación dispersa que del lado del tubo"],
                        ["Distancia (ALARA)", "Dar un paso atrás al disparar (ley 1/d²)", "Doblar distancia reduce dosis recibida a 25 %"],
                        ["Cristalino (ICRP)", "Gafas emplomadas con protección lateral", "Límite ocupacional estricto: 20 mSv/año (previene cataratas)"],
                        ["Endoscopía espinal", "Presión bomba 25–35 mmHg + salida libre", "Previene hipertensión epidural y cefalea/convulsiones"],
                        ["Navegación 3D pélvica", "Reducir ANTES del escaneo 3D", "Evita desfase virtual al mover fragmentos inestables"]
                    ]
                },
                "banderas_rojas": [
                    "Irrigación endoscópica espinal a alta presión (>40–50 mmHg) o sin retorno libre: riesgo de hipertensión epidural aguda, cefalea severa, bradicardia y convulsiones.",
                    "Colocar la mano dentro del haz primario de fluoroscopía para sostener una reducción: multiplica exponencialmente la dosis cutánea en dedos.",
                    "Operar en proyección AP con el tubo emisor encima de la mesa o pararse junto al tubo en lateral: expone directamente cristalino y tiroides a máxima dispersión.",
                    "Confiar en un escaneo 3D intraoperatorio después de haber manipulado o reducido un fragmento pélvico inestable."
                ],
                "perlas": [
                    "Recuerda los límites del triángulo de Kambin: raíz saliente arriba-adelante, platillo inferior abajo y raíz pasante/articular atrás.",
                    "En L5–S1 con cresta ilíaca alta, la ventana interlaminar suele ser mucho más segura y directa que forzar una trayectoria transforaminal.",
                    "La mejor protección contra la radiación que no cuesta un peso es pulsar corto, colimar el haz, poner el tubo abajo y dar un paso atrás."
                ]
            },
            "guion": {
                "entrada": "En este tercer tema analizamos la cirugía mínimamente invasiva y endoscópica avanzada, junto con un aspecto que determina la salud a largo plazo de todo cirujano ortopedista: la seguridad radiológica. Veremos endoscopía espinal, fijación percutánea navegada en 3D y cómo aplicar el principio ALARA cada día en quirófano.",
                "puentes": [
                    "Comencemos por la endoscopía de columna. Compararemos el abordaje transforaminal por el triángulo de Kambin, la vía interlaminar y la técnica biportal UBE, haciendo énfasis en el control de la presión de irrigación.",
                    "Conocer la técnica implica anticipar sus complicaciones. Revisemos cómo prevenir la disestesia del ganglio de la raíz dorsal, cómo manejar un desgarro dural endoscópico y cuándo convertir a cirugía abierta.",
                    "Pasemos ahora a la fijación percutánea de pelvis y columna guiada por navegación 3D: cómo nos ayuda en sacros dismórficos y cuál es la trampa crítica si el fragmento se mueve después del escaneo.",
                    "Hablemos ahora de tu propia salud ocupacional. El principio ALARA y la posición exacta del tubo del arco en C marcan la diferencia entre operar seguro treinta años o sufrir daño acumulativo.",
                    "Complementemos esto con los límites internacionales de dosimetría para cristalino, cuerpo entero y embarazo, así como el cuidado adecuado del equipo de protección emplomado.",
                    "Cerraremos reflexionando sobre la ética de la mínima invasión: cómo estructurar una curva de aprendizaje responsable sin sacrificar nunca los objetivos mecánicos ni neurológicos."
                ],
                "cierre": "La verdadera cirugía mínimamente invasiva combina respeto absoluto por la biología tisular, precisión anatómica y autocuidado radiológico. Protege tus ojos, tu tiroides y tus manos en cada turno de quirófano, y nunca sacrifiques la calidad de una reducción por una incisión más pequeña."
            },
            "tarjetas": [
                card("¿Cuáles son los tres límites anatómicos del triángulo de seguridad de Kambin?", "Hipotenusa: raíz nerviosa saliente; base: platillo superior de la vértebra inferior; límite posterior: borde lateral de la raíz pasante / apófisis articular superior."),
                card("¿Por qué en L5–S1 suele preferirse el abordaje endoscópico interlaminar sobre el transforaminal?", "Porque una cresta ilíaca alta y apófisis transversas anchas obstruyen la trayectoria transforaminal, mientras la ventana interlaminar L5–S1 es naturalmente amplia."),
                card("¿Qué caracteriza a la endoscopía espinal biportal unilateral (UBE)?", "Usa dos portales separados (uno para óptica artroscópica y otro para instrumental de columna convencional), logrando gran maniobrabilidad y descompresión bilateral eficaz."),
                card("¿Qué presión máxima de bomba de irrigación se recomienda mantener durante la endoscopía espinal?", "Alrededor de 25 a 35 mmHg con flujo de salida libre, para evitar hipertensión epidural, cefalea o convulsiones."),
                card("¿Cuál es la complicación más frecuente del abordaje endoscópico transforaminal lumbar?", "La disestesia posoperatoria transitoria por irritación o compresión del ganglio de la raíz dorsal (GRD) saliente."),
                card("¿Cuál es el requisito previo indispensable para navegar en 3D la fijación percutánea de una fractura pélvica desplazada?", "Obtener y estabilizar la reducción ANTES del escaneo 3D (o repetir el escaneo tras reducir), ya que mover fragmentos invalida el mapa virtual."),
                card("¿Cómo debe posicionarse el arco en C en proyección AP para minimizar la radiación dispersa al cirujano?", "Con el tubo emisor SIEMPRE debajo de la mesa quirúrgica y el receptor/intensificador encima del paciente."),
                card("En fluoroscopía lateral, ¿de qué lado del arco en C debe colocarse el cirujano?", "Del lado del receptor/detector, nunca del lado del tubo emisor (donde la radiación dispersa es 4 a 10 veces mayor)."),
                card("Según la ley del cuadrado inverso, ¿cuánto disminuye la dosis de radiación al duplicar tu distancia del paciente?", "Se reduce a una cuarta parte (25 % de la dosis original)."),
                card("¿Cuál es el límite ocupacional anual recomendado por la ICRP para el cristalino del cirujano?", "20 mSv/año promediado en 5 años (máximo 50 mSv en un solo año), lo que hace indispensables las gafas emplomadas."),
                card("¿Qué daño causa doblar los delantales emplomados en lugar de colgarlos?", "Genera grietas internas invisibles en el blindaje de plomo que dejan zonas desprotegidas frente a la radiación dispersa."),
                card("¿Cuál es la causa #1 de reintervención temprana en MIPO de huesos largos si no se toman precauciones?", "Malrotación o discrepancia de longitud por falta de control rotacional sistemático antes de bloquear la placa.")
            ],
            "preguntas": [
                preg("Al realizar una discectomía endoscópica transforaminal L4–L5, ¿qué estructura anatómica forma el borde anterosuperior (hipotenusa) del triángulo de Kambin y corre mayor riesgo de lesión o irritación?",
                     ["La arteria aorta abdominal", "La raíz nerviosa saliente (L4 en el nivel L4–L5) y su ganglio de la raíz dorsal", "El ligamento longitudinal anterior", "El cono medular"], 1,
                     "La raíz saliente cruza oblicuamente por encima del triángulo de Kambin; su irritación con la cánula causa disestesia radicular posoperatoria."),
                preg("Durante una endoscopía espinal lumbar bajo anestesia local/sedación, el paciente desarrolla repentinamente cefalea occipital intensa, cervicalgia, hipertensión y agitación tras aumentar la presión de la bomba a 70 mmHg para controlar un sangrado venoso. ¿Cuál es la causa y la acción inmediata?",
                     ["Reacción alérgica al titanio; administrar antihistamínicos", "Hipertensión epidural por exceso de presión de irrigación; detener/bajar inmediatamente la presión de la bomba, asegurar drenaje libre y evaluar signos neurológicos", "Tromboembolia pulmonar masiva; anticoagular en sala", "Migraña benigna; continuar a 70 mmHg"], 1,
                     "La irrigación a alta presión sin salida libre eleva la presión epidural y del líquido cefalorraquídeo; bajar la presión y abrir el drenaje resuelve el cuadro."),
                preg("En una fijación percutánea con arco en C en proyección AP de fémur, el técnico coloca el tubo emisor arriba del paciente y el receptor debajo de la mesa. ¿Por qué debes pedirle invertir el arco en C?",
                     ["Porque la imagen sale al revés en blanco y negro", "Porque el tubo arriba dirige la radiación dispersa máxima hacia los ojos, tiroides y torso del cirujano", "Porque el receptor debajo de la mesa bloquea el taladro", "No existe diferencia alguna en la dosis recibida"], 1,
                     "El 90 % de la radiación dispersa se refleja hacia el lado del tubo emisor; colocarlo debajo de la mesa protege la parte superior del cuerpo del equipo."),
                preg("Si durante un disparo de fluoroscopía lateral te colocas a 2 metros del paciente en lugar de a 1 metro, ¿cuánto se reduce aproximadamente tu exposición a radiación dispersa?",
                     ["Se reduce a la mitad (50 %)", "Se reduce a una cuarta parte (25 %) por la ley del cuadrado inverso", "Se reduce solo un 10 %", "No cambia porque la sala está cerrada"], 1,
                     "La intensidad de la radiación disminuye proporcionalmente a 1/d²; duplicar la distancia cuadruplica la protección."),
                preg("¿Qué hallazgo anatómico en la TC preoperatoria de una fractura sacra hace especialmente valiosa la navegación 3D intraoperatoria frente a la fluoroscopía 2D convencional?",
                     ["Sacro completamente normal sin desplazamiento", "Dismorfismo sacro (presente en ~30–40 % de la población) con corredor S1 estrecho y oblicuo que acerca el tornillo a la raíz L5 y al foramen S1", "Ausencia de fractura en el anillo anterior", "Paciente con talla mayor de 1.85 m"], 1,
                     "En el sacro dismórfico el corredor transiliosacro S1 puede ser estrecho o inexistente y la navegación 3D verifica en tres planos la seguridad de S1/S2."),
                preg("Al comparar la endoscopía biportal unilateral (UBE) con la uniportal en estenosis central y bilateral severa del canal lumbar, ¿cuál es una ventaja práctica reconocida de la UBE?",
                     ["No requiere irrigación salina", "Separa la óptica del instrumental de trabajo permitiendo triangulación libre y uso de pinzas de Kerrison y fresas convencionales para descompresión bilateral", "Se realiza sin incisiones en la piel", "Elimina cualquier riesgo de desgarro dural"], 1,
                     "La independencia entre portal de cámara y portal de trabajo facilita maniobras bilaterales 'over-the-top' con curva de aprendizaje más accesible."),
                preg("¿Cuál es la recomendación actual de la ICRP sobre el límite anual de dosis al cristalino para cirujanos expuestos a fluoroscopía?",
                     ["150 mSv/año sin necesidad de lentes", "20 mSv/año promediado en 5 años (máximo 50 mSv en un año), haciendo obligatorias las gafas emplomadas", "500 mSv/año igual que en manos", "No existe límite establecido para cristalino"], 1,
                     "La evidencia epidemiológica de cataratas radioinducidas motivó bajar drásticamente el umbral a 20 mSv/año."),
                preg("Durante un procedimiento MIPO de diáfisis femoral con placa larga, ¿qué error geométrico ocurre con mayor frecuencia que en la reducción abierta si no se verifica activamente?",
                     ["Falla de cobertura cutánea", "Malrotación del segmento distal respecto al proximal", "Lesión del nervio ciático", "Fractura de la rótula"], 1,
                     "Sin visualizar directamente el trazo de fractura, la rotación puede desviarse >15°; siempre debe compararse el perfil del trocánter menor y la rotación clínica con la extremidad contralateral.")
            ],
            "caso": {
                "titulo": "Tornillo iliosacro percutáneo en sacro dismórfico con arco en C y navegación 3D",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un varón de 34 años sufrió una fractura inestable del anillo pélvico (APC III con disrupción sacroilíaca derecha) tras accidente en motocicleta. Ya fue reanimado y estabilizado en la UCI; ahora planeas fijación percutánea con tornillos iliosacros guiada por navegación 3D (arco en O). En la TC preoperatoria identificas un sacro dismórfico con platillo S1 colinear con las crestas ilíacas y mamilas prominentes. Antes de iniciar el escaneo 3D, la articulación sacroilíaca aún muestra 12 mm de desplazamiento vertical y apertura anterior. ¿Cuál es la secuencia correcta?",
                        "opciones": [
                            {"t": "Lograr y mantener primero la reducción cerrada anatómica (tracción/pinza de reducción o fijador anterior temporal) y SOLO DESPUÉS adquirir el escaneo 3D para navegar los tornillos en S1 oblicuo y/o S2 transiliosacro", "ok": True, "ir": "n2", "fb": "Correcto. Reducir y estabilizar antes del escaneo asegura que el volumen 3D coincida con la anatomía real donde avanzarán los tornillos."},
                            {"t": "Hacer el escaneo 3D primero con la pelvis desplazada y luego aplicar tracción mientras navegas el tornillo", "ok": False, "ir": "n1", "fb": "Error peligroso: al mover la hemipelvis tras el escaneo, el mapa virtual queda desfasado de la anatomía real y el tornillo puede invadir el foramen S1 o dañar la raíz L5."},
                            {"t": "Colocar un tornillo transiliosacro recto horizontal a través de S1 sin revisar la oblicuidad del corredor", "ok": False, "ir": "n1", "fb": "Alto riesgo neurológico: en un sacro dismórfico un tornillo horizontal en S1 perfora la cortical anterior alar y lesiona la raíz L5."}
                        ]
                    },
                    "n2": {
                        "texto": "Lograste una reducción anatómica y realizaste el escaneo 3D. Durante la comprobación adicional con fluoroscopía lateral (inlet/outlet/lateral sacra), notas que el ayudante está sosteniendo la guía con la mano dentro del campo de rayos X y de pie junto al tubo emisor sin lentes emplomados. ¿Qué orden das antes de presionar el pedal?",
                        "opciones": [
                            {"t": "Detener el disparo, exigir que use pinza larga fuera del haz primario, colocarse gafas emplomadas, pasar al lado del receptor y dar un paso atrás usando modo pulsado colimado", "ok": True, "ir": "fin", "fb": "Excelente liderazgo en seguridad ocupacional: aplicas los tres pilares de ALARA y proteges directamente manos y cristalino del equipo."},
                            {"t": "Hacer un disparo rápido en modo continuo para terminar pronto", "ok": False, "ir": "n2", "fb": "Inaceptable: la exposición directa de la mano al haz primario y del cristalino junto al tubo emisor multiplica innecesariamente la radiación acumulada."},
                            {"t": "Pedirle que solo cierre los ojos durante el disparo", "ok": False, "ir": "n2", "fb": "Los párpados no detienen los rayos X; únicamente el vidrio emplomado (0.75 mm Pb) protege el cristalino."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Procedimiento seguro y exitoso. Confirmaste la reducción antes de navegar en un sacro dismórfico y aplicaste liderazgo firme en protección radiológica ALARA para todo tu equipo."
                    }
                }
            },
            "guias": [
                {"nombre": "AO Surgery Reference — Pelvic Ring Percutaneous Iliosacral Fixation & Safe Corridors", "anio": 2023, "url": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/pelvic-ring"},
                {"nombre": "PubMed — Radiation Safety and ALARA Principles in Orthopaedic Surgery", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35139045/"},
                {"nombre": "PMC — Full-Endoscopic and Unilateral Biportal Endoscopic Spine Surgery: Indications and Complications", "anio": 2023, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10142513/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "r4-tec-ia-registros-artroplastia",
            "numero": 4,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Inteligencia artificial y registros nacionales de artroplastia",
            "subtitulo": "Análisis predictivo de complicaciones, evaluación de radiografías y valor epidemiológico de registros",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Visión por computadora en trauma/revisión, calibración predictiva, registros NJR/AOANJRR/SAR y trazabilidad UDI",
            "preguntaInicial": "Un proveedor propone sustituir tu sistema de prótesis de cadera con 15 años de supervivencia >95 % en registros nacionales por un vástago novedoso con solo 1 año de seguimiento en 60 casos de los diseñadores: ¿qué criterios epidemiológicos de registros aplicas para decidir y cómo respalda la trazabilidad UDI ante una alerta sanitaria?",
            "resumen": {
                "intro": "La combinación de grandes volúmenes de datos clínicos estructurados —encabezados por los registros nacionales de artroplastia— con algoritmos modernos de inteligencia artificial (IA) y aprendizaje automático (machine learning) está redefiniendo la vigilancia poscomercialización de implantes, la lectura radiográfica y la estratificación preoperatoria de riesgo. Para el residente de cuarto año, comprender cómo funcionan estos sistemas, cómo auditar su validez externa y qué enseñanzas históricas nos han legado los registros de Suecia, Reino Unido, Australia y Estados Unidos es indispensable para ejercer una ortopedia basada en datos y no en mercadotecnia.",
                "secciones": [
                    {
                        "titulo": "Fundamentos de inteligencia artificial y aprendizaje profundo en ortopedia",
                        "rotulos": ["Machine learning", "CNN en imagen", "Entrenamiento y prueba"],
                        "figura": fig_svg("r4-tec-ia-registros", "Aplicaciones prácticas de la IA y valor epidemiológico de los registros nacionales de artroplastia."),
                        "puntos": [
                            "La inteligencia artificial engloba técnicas computacionales capaces de reconocer patrones complejos; dentro de ella, el aprendizaje automático (machine learning) aprende relaciones estadísticas a partir de datos sin reglas fijas programadas manualmente, y el aprendizaje profundo (deep learning) emplea redes neuronales multicapa (como redes convolucionales, CNN) especialmente eficaces para imágenes médicas.",
                            "Las aplicaciones de visión por computadora ya alcanzan sensibilidades comparables a especialistas en la detección de fracturas sutiles (cadera no desplazada, escafoides, radio distal, columna cervical) actuando como 'segundo lector' en guardias nocturnas de urgencias para disminuir falsos negativos.",
                            "Una aplicación de altísimo valor práctico en cirugía de revisión es la identificación automática del fabricante y modelo de una prótesis implantada años atrás a partir de una radiografía AP simple, evitando sorpresas al solicitar extractores o cabezas/insertos compatibles.",
                            "Los modelos de visión también automatizan mediciones radiográficas repetitivas —ángulo cadera-rodilla-tobillo (HKA), ángulo de Cobb, inclinación pélvica, estadio de Kellgren-Lawrence o índice cortical femoral— mejorando la reproducibilidad interobservador.",
                            "Sin embargo, los modelos de IA son frágiles ante cambios de dominio ('domain shift'): un algoritmo entrenado en radiografías digitales de un solo hospital europeo puede degradar su desempeño al enfrentarse a equipos portátiles, proyecciones rotadas o poblaciones con diferente índice de masa corporal.",
                            "Evaluar el desempeño de un clasificador radiográfico exige revisar sensibilidad, especificidad, valor predictivo positivo y negativo según la prevalencia real del servicio: una herramienta con alta sensibilidad sirve como tamizaje rápido para no omitir fracturas ocultas, pero requiere verificación experta para evitar sobrediagnóstico."
                        ]
                    },
                    {
                        "titulo": "Modelos predictivos clínicos: estratificación de riesgo y calibración",
                        "rotulos": ["AUROC y calibración", "Validación externa", "Riesgo individualizado"],
                        "figura": fig_png("r3-ges-nb3-kaplan", "Modelado de riesgo acumulado y supervivencia de implantes en grandes cohortes ortopédicas."),
                        "puntos": [
                            "Los algoritmos predictivos integran variables demográficas, comorbilidades, laboratorios y datos quirúrgicos para estimar probabilidades individualizadas de complicaciones mayores: infección periprotésica, tromboembolia venosa, transfusión sanguínea, reingreso a 30 días o necesidad de estancia en rehabilitación.",
                            "La calidad de un modelo predictivo nunca debe juzgarse solo por su discriminación (área bajo la curva ROC o AUROC): un modelo con AUROC 0.85 pero mala calibración (sobreestima o subestima sistemáticamente el riesgo absoluto en tu hospital) puede inducir decisiones clínicas erróneas.",
                            "El estándar mínimo para adoptar una calculadora de riesgo basada en IA es la validación externa (probada en una cohorte independiente de otro hospital o país) y, idealmente, estudios de impacto clínico prospectivo que demuestren que usarla mejora los desenlaces del paciente.",
                            "En la toma de decisiones compartida preoperatoria, los modelos calibrados ayudan a mostrar a un paciente con obesidad mórbida, HbA1c >8.5 % y tabaquismo cómo modificar cada factor reduce cuantitativamente su riesgo real de infección antes de programar una artroplastia electiva.",
                            "Los modelos de lenguaje natural (NLP) también están automatizando la extracción de eventos adversos desde notas quirúrgicas no estructuradas hacia bases de datos de calidad hospitalaria, reduciendo la carga administrativa del personal médico.",
                            "La guía TRIPOD-AI establece los estándares internacionales de reporte para modelos predictivos basados en aprendizaje automático: exige transparencia en los datos faltantes, partición temporal o geográfica de la validación, curvas de calibración y evaluación de utilidad clínica neta mediante curvas de decisión."
                        ]
                    },
                    {
                        "titulo": "Registros nacionales de artroplastia: arquitectura y métricas clave",
                        "rotulos": ["Captura >90 %", "UDI y trazabilidad", "CRR y PROMs"],
                        "figura": fig_svg("r4-tec-ia-registros", "Requisitos estructurales y métricas epidemiológicas de un registro nacional de artroplastia."),
                        "puntos": [
                            "Un registro nacional de artroplastia es un sistema observacional prospectivo continuo que captura todas las prótesis primarias y de revisión implantadas en un país, vinculando cada dispositivo con la evolución del paciente a lo largo de décadas.",
                            "Para ser epidemiológicamente confiable, un registro debe cumplir cuatro pilares: cobertura casi universal (>90–95 % de hospitales y cirujanos para evitar sesgo de selección), identificación única del dispositivo (UDI/código de barras de cada componente), enlace longitudinal con revisiones en cualquier hospital del país y enlace con estadísticas nacionales de mortalidad.",
                            "Los referentes mundiales incluyen el Registro Sueco (SAR, pionero desde 1975 en rodilla y 1979 en cadera), el Registro Nacional del Reino Unido (NJR, el mayor por volumen acumulado), el Registro Australiano (AOANJRR, líder en alertas tempranas automatizadas) y el Registro Estadounidense (AJRR de la AAOS).",
                            "Las métricas fundamentales son la tasa acumulada porcentual de revisión (Cumulative Percent Revision, CPR) calculada por Kaplan-Meier o riesgo competitivo (Aalen-Johansen, que corrige el sesgo por muerte del paciente anciano), y la tasa de revisiones por 100 años-componente observados.",
                            "Actualmente los registros de nueva generación incorporan desenlaces reportados por el paciente (PROMs: Oxford Hip/Knee Score, HOOS-JR, KOOS-JR, EQ-5D), porque una prótesis dolorosa pero no revisada representa una falla funcional que las tasas de revisión por sí solas ocultan.",
                            "La introducción escalonada de nuevos implantes ('introducción controlada por fases' o modelo IDEAL) propone probar cualquier prótesis innovadora primero mediante radioestereometría (RSA, que detecta micromigración temprana en 2 años) y cohortes controladas antes de permitir su comercialización masiva en la población general."
                        ]
                    },
                    {
                        "titulo": "Lecciones históricas de los registros: alertas tempranas y cambios de práctica",
                        "rotulos": ["Metal-metal (MoM)", "Polietileno HXLPE", "Fijación por edad"],
                        "figura": fig_png("r3-ges-nb3-protesis", "Comportamiento a largo plazo de implantes y pares de fricción documentado por registros nacionales."),
                        "puntos": [
                            "El mayor triunfo de salud pública de los registros nacionales fue la detección temprana del fracaso catastrófico de las prótesis de cadera metal-metal (MoM) de gran diámetro (como ASR): el registro australiano (AOANJRR) y el británico (NJR) emitieron alertas de tasas de revisión anómalamente altas años antes de que los pequeños estudios clínicos unicéntricos lo advirtieran, logrando su retiro mundial.",
                            "Los registros demostraron a escala de millones de caderas la reducción masiva de revisiones por osteólisis y desgaste con el polietileno altamente entrecruzado (HXLPE) frente al polietileno convencional, consolidando la combinación cerámica o cromo-cobalto sobre HXLPE como estándar de oro.",
                            "En pacientes mayores de 70–75 años con artroplastia de cadera, múltiples registros (NJR, AOANJRR, SAR) evidenciaron consistentemente una menor tasa de fractura periprotésica temprana y menor revisión global con vástagos femorales cementados o fijación híbrida frente a vástagos no cementados, modificando guías clínicas en todo el mundo.",
                            "De manera similar, los registros han cuantificado la 'paradoja del volumen': cirujanos y hospitales con volumen anual muy bajo de artroplastias unicompartimentales o revisiones exhiben tasas de revisión significativamente mayores que centros dedicados.",
                            "Gracias a las evaluaciones de registros (como el sistema ODEP en Reino Unido, que otorga calificaciones 10A*, 15A* según supervivencia comprobada), hoy resulta éticamente difícil justificar la implantación masiva de prótesis 'novedosas' sin evidencia de seguimiento frente a implantes con supervivencia demostrada >95 % a 10–15 años.",
                            "Asimismo, los datos de registros sobre la durabilidad del polietileno altamente entrecruzado y las cabezas cerámicas o de aleación avanzada han reducido drásticamente el temor histórico al desgaste en pacientes activos menores de 60 años, afinando las indicaciones de artroplastia."
                        ]
                    },
                    {
                        "titulo": "Sesgos, limitaciones éticas y gobernanza de la IA en medicina",
                        "rotulos": ["Sesgo algorítmico", "Caja negra", "Responsabilidad legal"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Principios de auditoría, transparencia y responsabilidad médica frente a sistemas de apoyo algorítmico."),
                        "puntos": [
                            "Todo algoritmo hereda los sesgos de los datos con los que fue entrenado: si un modelo se entrena con bases de datos donde ciertos grupos socioeconómicos tienen menor acceso a consulta o cirugía, el algoritmo puede subestimar sistemáticamente su necesidad clínica real ('sesgo de representación y de etiqueta').",
                            "El problema de la 'caja negra' ocurre cuando una red profunda emite una predicción sin explicar qué hallazgos la sustentan; en imagen médica se exigen mapas de saliencia o explicabilidad (Grad-CAM) para que el ortopedista verifique que el algoritmo miró realmente la fractura y no una marca metálica o el tipo de camilla ('atajo espurio').",
                            "El fenómeno de 'sesgo de automatización' describe el riesgo de que un médico cansado confíe acríticamente en un resultado normal de la IA y pase por alto una fractura obvia o un signo clínico de alarma.",
                            "Desde el punto de vista ético y médico-legal actual (OMS, FDA, normativa sanitaria), el software de IA autorizado opera como dispositivo de apoyo a la decisión clínica (SaMD); la responsabilidad final del diagnóstico, de la indicación quirúrgica y de la comunicación con el paciente recae íntegramente en el médico.",
                            "Los datos clínicos utilizados para entrenar o alimentar algoritmos requieren anonimización robusta, evaluación de comité de ética y cumplimiento estricto de las leyes de protección de datos personales sensibles.",
                            "Los organismos reguladores exigen vigilancia continua posimplementación ('drift monitoring') porque un algoritmo clínico puede perder precisión con el paso del tiempo si cambian los protocolos de imagen, los tipos de implantes o el perfil demográfico de los pacientes atendidos."
                        ]
                    },
                    {
                        "titulo": "Cómo construir y auditar un registro institucional en México y Latinoamérica",
                        "rotulos": ["Registro local", "Variables mínimas", "Mejora continua"],
                        "figura": fig_svg("r4-tec-ia-registros", "Ruta práctica para implementar captura estructurada de implantes y desenlaces en tu hospital."),
                        "puntos": [
                            "Aunque México y diversos países latinoamericanos avanzan gradualmente hacia registros nacionales integrados, todo servicio de Traumatología y Ortopedia puede y debe mantener un registro institucional prospectivo de artroplastias y osteosíntesis de alto riesgo.",
                            "El conjunto mínimo de datos debe ser breve para garantizar adherencia real: edad, sexo, IMC, ASA, diagnóstico etiológico, lateralidad, abordaje, marca/modelo/lote (UDI) exacto de cada componente implantado, tipo de fijación, profilaxis antibiótica y antitrombótica, y contacto de seguimiento.",
                            "Incluir una verificación rápida de complicaciones a 30 y 90 días (infección superficial/profunda, luxación, fractura periprotésica, trombosis, reingreso) y un PROM corto (HOOS-JR o KOOS-JR) basal y al año transforma la auditoría clínica en aprendizaje real.",
                            "Registrar sistemáticamente la etiqueta de lote y fabricante de cada implante en la hoja quirúrgica y en la base local permite contactar de inmediato a los pacientes afectados ante una alerta sanitaria o retiro voluntario (recall) de COFEPRIS o FDA.",
                            "Como R4 y futuro adscrito, impulsar una cultura de medición transparente —sin carácter punitivo sino orientado a mejorar resultados— es la herramienta más potente para elevar la calidad de tu servicio.",
                            "Participar en iniciativas multicéntricas nacionales y latinoamericanas de registro de artroplastias y trauma de cadera permite además generar evidencia epidemiológica propia, corrigiendo la dependencia exclusiva de estadísticas europeas o norteamericanas con perfiles de comorbilidad distintos."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Claves para evaluar críticamente herramientas de IA y datos de registros",
                    "columnas": ["Herramienta / Concepto", "Qué aporta realmente", "Señal de alerta crítica"],
                    "filas": [
                        ["IA detección de fracturas", "Segundo lector que reduce falsos negativos en guardia", "Entrenada solo en 1 hospital sin validación externa"],
                        ["IA identificación de implantes", "Reconoce marca/modelo en radiografía antes de revisión", "Confiar sin pedir hoja quirúrgica previa si existe"],
                        ["Calculadora predictiva ML", "Cuantifica riesgo individualizado para consentimiento", "Solo reporta AUROC sin mostrar calibración local"],
                        ["Registro nacional (NJR/AOANJRR)", "Detecta fallas tempranas de implantes a escala real", "Cobertura <80 % o falta de enlace con revisiones externas"],
                        ["PROMs en registros", "Mide dolor y función desde la perspectiva del paciente", "Baja tasa de respuesta al año (>30 % pérdida de seguimiento)"]
                    ]
                },
                "banderas_rojas": [
                    "Adoptar un implante protésico 'novedoso' de alto costo sin datos de supervivencia en registros nacionales ni ensayos independientes.",
                    "Usar una herramienta de IA diagnóstica como veredicto único sin correlación clínica ni lectura directa de las radiografías ('sesgo de automatización').",
                    "Evaluar un modelo predictivo únicamente por su AUROC ignorando calibración, validación externa y sesgos de población.",
                    "No registrar los números de lote y serie (UDI) de los implantes en el expediente: impide localizar pacientes ante una alerta sanitaria."
                ],
                "perlas": [
                    "La medicina es una disciplina de precisión: revisa los informes anuales públicos de AOANJRR, NJR y SAR al elegir implantes para tu práctica.",
                    "Los registros nacionales (AOANJRR, NJR, SAR) detectaron el desastre de las prótesis metal-metal de gran diámetro años antes que la literatura de ensayos tradicionales.",
                    "En pacientes >70–75 años sometidos a ATC, los registros muestran menor tasa de fractura periprotésica temprana con vástago cementado frente al no cementado.",
                    "En estudios de supervivencia de prótesis en adultos mayores, el método de riesgo competitivo (Aalen-Johansen) corrige la sobreestimación de revisiones que produce Kaplan-Meier cuando los pacientes fallecen por otras causas.",
                    "Antes de confiar en una calculadora predictiva de IA en tu servicio, audita tres elementos: validación externa independiente, curva de calibración en población comparable y ausencia de sesgo de representación en sus datos de entrenamiento."
                ]
            },
            "guion": {
                "entrada": "Llegamos al cuarto tema del bloque tecnológico: inteligencia artificial y registros nacionales de artroplastia. En la práctica moderna, los datos a gran escala y los algoritmos predictivos son tu mejor defensa contra las modas pasajeras de implantes y los errores evitables. Vamos a revisarlos con rigor clínico.",
                "puentes": [
                    "Primero aterrizaremos qué hace hoy la inteligencia artificial en ortopedia: desde detectar fracturas ocultas en urgencias hasta identificar la marca de una prótesis vieja en una radiografía.",
                    "Después veremos cómo funcionan los modelos predictivos de complicaciones y por qué el AUROC por sí solo no basta si el modelo carece de buena calibración y validación externa.",
                    "Pasaremos al corazón epidemiológico de la ortopedia moderna: los registros nacionales de artroplastia, sus requisitos de cobertura y las métricas de supervivencia y PROMs que todo R4 debe saber interpretar.",
                    "Repasaremos las lecciones históricas más poderosas que nos han dado estos registros, desde el retiro de las prótesis metal-metal hasta la fijación cementada en pacientes mayores de 70 años.",
                    "También abordaremos la cara ética y legal de la IA: sesgos algorítmicos, mapas de explicabilidad, sesgo de automatización y responsabilidad médica indelegable.",
                    "Y cerraremos con pasos concretos para implementar un registro institucional útil y trazable en cualquier hospital de México o Latinoamérica."
                ],
                "cierre": "La inteligencia artificial no reemplaza al ortopedista, pero el ortopedista que sabe auditar datos y leer registros toma decisiones infinitamente más seguras que quien se guía solo por folletos comerciales. Mide tus resultados, exige trazabilidad UDI y valida siempre con juicio clínico."
            },
            "tarjetas": [
                card("¿Qué aplicación práctica inmediata tiene la visión por computadora (CNN) en cirugía de revisión de artroplastia?", "Identificar automáticamente el fabricante y modelo exacto de una prótesis antigua a partir de una radiografía simple para pedir el instrumental correcto."),
                card("¿Qué es el 'domain shift' (cambio de dominio) en un algoritmo de IA médica?", "La caída en el rendimiento de un algoritmo entrenado en una población o equipo de rayos X específico al aplicarlo en un hospital o población diferente."),
                card("¿Por qué el AUROC por sí solo es insuficiente para validar un modelo predictivo clínico?", "Porque solo mide discriminación (capacidad de ordenar riesgos), pero no calibración (si la probabilidad predicha coincide con la tasa real de eventos en tu hospital)."),
                card("¿Qué porcentaje mínimo de cobertura nacional se busca en un registro de artroplastia para evitar sesgo de selección?", "Más del 90–95 % de los hospitales y procedimientos del país, enlazados longitudinalmente con revisiones y mortalidad."),
                card("¿Qué son las siglas UDI en el contexto de registros de implantes y tecnovigilancia?", "Identificador Único de Dispositivo (Unique Device Identifier), que registra exactamente fabricante, modelo y lote de cada componente implantado."),
                card("¿Cuál fue el hallazgo histórico más célebre detectado precozmente por los registros australiano (AOANJRR) y británico (NJR)?", "La tasa de revisión anómalamente alta y fallas por reacción adversa a detritos metálicos en prótesis de cadera metal-metal (MoM) de gran diámetro."),
                card("¿Qué muestran consistentemente los registros nacionales sobre la fijación femoral en ATC en pacientes mayores de 70–75 años?", "Menor tasa de fractura periprotésica temprana y menor revisión global con vástagos cementados (o fijación híbrida) frente a vástagos no cementados."),
                card("¿Por qué el análisis de riesgo competitivo (Aalen-Johansen) complementa a Kaplan-Meier en registros de artroplastia?", "Porque en pacientes ancianos la muerte compite con la revisión; Kaplan-Meier censura las muertes y puede sobreestimar la probabilidad acumulada de revisión."),
                card("¿Qué aportan los PROMs (HOOS-JR, KOOS-JR, Oxford) dentro de un registro nacional de artroplastia?", "Capturan el dolor y función percibidos por el paciente, revelando prótesis dolorosas insatisfactorias que nunca llegan a ser revisadas."),
                card("¿Qué es el 'sesgo de automatización' al usar software de IA en radiología ortopédica?", "La tendencia del médico a aceptar acríticamente una predicción errónea de la IA (por ejemplo un falso negativo) omitiendo su propio criterio clínico."),
                card("¿Para qué sirven los mapas de saliencia (como Grad-CAM) en algoritmos de diagnóstico radiográfico?", "Resaltan qué región de la radiografía influyó en la decisión de la red neuronal, permitiendo detectar atajos espurios ajenos a la lesión real."),
                card("¿Sobre quién recae la responsabilidad legal final cuando se utiliza un sistema de IA de apoyo al diagnóstico?", "Íntegramente sobre el médico tratante, quien utiliza la IA como herramienta auxiliar y responde por el diagnóstico y conducta final.")
            ],
            "preguntas": [
                preg("Un proveedor te presenta una calculadora basada en machine learning que predice infección periprotésica con un AUROC de 0.88 en su hospital de origen, pero no muestra datos de calibración ni validación fuera de ese centro. ¿Cuál es tu evaluación crítica?",
                     ["Es perfecta para implementarse de inmediato en cualquier hospital", "Es incompleta: sin validación externa ni curva de calibración en tu población, el modelo puede sobreestimar o subestimar severamente el riesgo real", "Un AUROC de 0.88 significa que acierta exactamente el 88 % de los casos sin error", "Las calculadoras de IA nunca necesitan validación externa"], 1,
                     "La discriminación interna suele ser optimista; la utilidad clínica exige validación externa y buena calibración en la población objetivo."),
                preg("¿Qué evento histórico demostró de forma contundente el valor irreemplazable de los registros nacionales de artroplastia para la seguridad del paciente?",
                     ["El descubrimiento de los antibióticos cefalosporínicos", "La detección temprana del fracaso acelerado de prótesis metal-metal de gran diámetro en Australia y Reino Unido años antes de los ensayos tradicionales", "La invención de la radiografía digital", "La estandarización de la anestesia general"], 1,
                     "Los registros nacionales con captura >90 % detectaron el exceso de revisiones de prótesis MoM tempranamente y motivaron alertas y retiros globales."),
                preg("Al analizar la supervivencia a 15 años de una prótesis total de cadera en octogenarios, un estudio usa solo Kaplan-Meier clásico mientras otro usa incidencia acumulada con riesgo competitivo (Aalen-Johansen). ¿Qué sesgo corrige el segundo método?",
                     ["El sesgo de memoria del cirujano", "La sobreestimación de la tasa acumulada de revisión cuando una proporción elevada de pacientes fallece antes de requerir revisión", "La falta de radiografías laterales", "El sesgo de publicación en revistas abiertas"], 1,
                     "En cohortes con alta mortalidad competitiva, censurar los fallecimientos en Kaplan-Meier infla artificialmente la probabilidad estimada de revisión."),
                preg("En una guardia nocturna de urgencias, el software de IA de cribado radiográfico marca como 'sin fractura' la radiografía AP de cadera de una mujer de 82 años con caída, acortamiento y dolor intenso en la ingle. ¿Cuál es la conducta correcta?",
                     ["Darla de alta con analgésicos confiando en la IA", "Explorar cuidadosamente, revisar proyecciones adicionales y solicitar TC o RM de cadera ante alta sospecha clínica, evitando el sesgo de automatización", "Repetir la misma radiografía 24 horas después sin analgesia", "Solicitar únicamente ultrasonido de partes blandas"], 1,
                     "La IA es un segundo lector; jamás debe anular un cuadro clínico clásico de fractura oculta de cadera."),
                preg("¿Por qué los registros nacionales actuales exigen incluir PROMs (como Oxford o KOOS-JR) además de la tasa de revisión quirúrgica?",
                     ["Porque las revisiones no importan", "Porque aproximadamente 10–20 % de los pacientes con ATR pueden tener dolor persistente o insatisfacción funcional sin llegar a operarse de revisión", "Para reemplazar la historia clínica del hospital", "Porque los PROMs sustituyen las radiografías posoperatorias"], 1,
                     "La tasa de revisión es un desenlace duro pero insensible al dolor crónico no reoperado; los PROMs miden el beneficio real percibido por el paciente."),
                preg("¿Cuál de las siguientes variables es obligatoria en un registro institucional de artroplastia para responder eficazmente ante una alerta sanitaria (recall) de un implante?",
                     ["El color del empaque externo", "El identificador único (UDI), marca, modelo y número de lote de cada componente implantado vinculado al expediente", "El horario exacto en que comió el paciente", "El nombre comercial del antiséptico cutáneo"], 1,
                     "La trazabilidad exacta por UDI/lote permite identificar en minutos qué pacientes portan un componente sujeto a alerta de tecnovigilancia."),
                preg("Un algoritmo de IA entrenado para detectar fracturas de cadera logra alta precisión en su centro de origen, pero al analizar sus mapas de saliencia (Grad-CAM) se descubre que se enfoca en la etiqueta metálica de 'equipo portátil de urgencias' en la esquina de la placa. ¿Cómo se llama este problema?",
                     ["Sobreajuste por atajo espurio (shortcut learning)", "Validación cruzada perfecta", "Calibración ideal", "Efecto Hawthorne"], 0,
                     "El algoritmo aprendió una correlación espuria (los equipos portátiles se usan más en pacientes fracturados) en lugar de reconocer el trazo cortical."),
                preg("Según los grandes registros nacionales (NJR, AOANJRR, SAR), ¿qué hallazgo ha modificado la selección de fijación femoral en artroplastia total de cadera en pacientes mayores de 75 años?",
                     ["Los vástagos no cementados tienen cero fracturas periprotésicas", "Los vástagos cementados muestran menor riesgo de fractura periprotésica temprana y menor tasa global de revisión en este grupo etario", "El polietileno convencional supera al altamente entrecruzado", "Las cabezas de 22 mm tienen menos luxaciones que las de 32–36 mm"], 1,
                     "En hueso osteoporótico anciano, la fijación cementada distribuye mejor las cargas y reduce significativamente las fracturas periprotésicas tempranas.")
            ],
            "caso": {
                "titulo": "Auditoría de un implante nuevo y alerta de registro en comité hospitalario",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Como R4 participas en la sesión del comité de compras de implantes de tu hospital. Un representante comercial propone sustituir el sistema de prótesis total de cadera híbrida (con 15 años de supervivencia >95 % en el NJR y AOANJRR) por un vástago corto no cementado recién lanzado hace 18 meses, respaldado por un folleto con resultados a 1 año de 60 casos realizados por los propios diseñadores. ¿Qué postura basada en evidencia defiendes?",
                        "opciones": [
                            {"t": "Mantener el sistema con supervivencia comprobada a largo plazo en registros nacionales y exigir para cualquier implante nuevo evidencia independiente de seguimiento mediano/largo plazo y calificación ODEP/registro antes de adopción masiva", "ok": True, "ir": "n2", "fb": "Correcto. La adopción masiva sin datos de registros independientes expone a los pacientes a fallas tempranas evitables (lección histórica de implantes retirados)."},
                            {"t": "Aprobar el cambio inmediato para el 100 % de los pacientes porque lo más nuevo siempre es superior", "ok": False, "ir": "n1", "fb": "Error histórico en ortopedia: múltiples implantes innovadores con buenos datos iniciales de los diseñadores fracasaron a los 3–5 años en registros independientes."},
                            {"t": "Rechazar el implante únicamente por su diseño sin evaluar evidencia ni proponer un protocolo", "ok": False, "ir": "n1", "fb": "El argumento debe ser estrictamente científico y epidemiológico: ausencia de datos independientes a mediano/largo plazo en registros."}
                        ]
                    },
                    "n2": {
                        "texto": "Meses después, el fabricante de un inserto de polietileno utilizado en el hospital dos años atrás emite una alerta de seguridad por empaque defectuoso con riesgo de oxidación acelerada. El jefe de servicio te pide identificar a todos los pacientes afectados en menos de 48 horas. ¿Qué elemento de la gestión de datos hace posible resolver esta contingencia de forma segura?",
                        "opciones": [
                            {"t": "El registro institucional estructurado con trazabilidad UDI/número de lote de cada componente implantado, permitiendo localizar a los pacientes, evaluar clínicamente/radiográficamente y notificar a tecnovigilancia", "ok": True, "ir": "fin", "fb": "Excelente. La trazabilidad sistemática por lote/UDI convierte una crisis potencial en un seguimiento ordenado, transparente y oportuno."},
                            {"t": "Revisar manualmente las notas de evolución sin buscar números de lote porque todos los polietilenos son iguales", "ok": False, "ir": "n2", "fb": "Ineficaz: sin el número de lote/UDI es imposible saber qué pacientes recibieron el lote afectado y cuáles no."},
                            {"t": "No avisar a los pacientes para evitar generar ansiedad y esperar a que acudan si sienten dolor", "ok": False, "ir": "n2", "fb": "Falla ética y regulatoria grave: las alertas de tecnovigilancia exigen comunicación transparente y vigilancia activa según el nivel de riesgo."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Decisión clínica y epidemiológica impecable. Protegiste a tus pacientes aplicando el estándar de evidencia de registros nacionales y demostraste el valor práctico de la trazabilidad UDI."
                    }
                }
            },
            "guias": [
                {"nombre": "AAOS — American Joint Replacement Registry (AJRR) & Orthopaedic Registry Standards", "anio": 2023, "url": "https://www.aaos.org/registries/registry-program/american-joint-replacement-registry/"},
                {"nombre": "NICE Guidance — Joint Replacement (Primary) Implant Evidence & ODEP Standards", "anio": 2020, "url": "https://www.nice.org.uk/guidance/ng157"},
                {"nombre": "WHO Guidance — Ethics and Governance of Artificial Intelligence for Health", "anio": 2021, "url": "https://www.who.int/publications/i/item/9789240029200"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "r4-tec-teleortopedia-monitorizacion",
            "numero": 5,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Teleortopedia y monitorización remota posoperatoria",
            "subtitulo": "Seguimiento digital de rehabilitación, telerehabilitación y protección de datos clínicos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Modelo híbrido, telerehabilitación basada en evidencia, sensores IMU, triage de heridas y LFPDPPP",
            "preguntaInicial": "Una paciente de 71 años operada de ATR hace 14 días reporta en tu plataforma remota pérdida brusca de flexión, dolor nocturno creciente y fotografía con eritema en expansión y secreción turbia: ¿qué protocolo de escalamiento aplicas y qué norma mexicana regula el resguardo de sus fotografías clínicas?",
            "resumen": {
                "intro": "La teleortopedia y la monitorización remota posoperatoria han dejado de ser soluciones improvisadas de emergencia para consolidarse como modelos híbridos de atención capaces de mejorar el acceso en regiones distantes, reducir costos de traslado para pacientes con movilidad limitada y mantener una vigilancia continua durante las semanas críticas de rehabilitación. No obstante, su uso seguro exige criterios claros sobre qué puede resolverse a distancia y qué requiere manos presenciales, dominio de las herramientas digitales de rehabilitación (apps, sensores inerciales y PROMs remotos) y cumplimiento irrestricto de la normativa mexicana de expediente clínico y protección de datos personales sensibles.",
                "secciones": [
                    {
                        "titulo": "Indicaciones clínicas validadas y contraindicaciones de la teleortopedia",
                        "rotulos": ["Modelo híbrido", "Control posoperatorio", "Límites presenciales"],
                        "figura": fig_svg("r4-tec-teleortopedia", "Flujo clínico de teleortopedia, monitorización remota y criterios de escalamiento presencial."),
                        "puntos": [
                            "La teleortopedia funciona de manera óptima dentro de un modelo híbrido: combina visitas presenciales estratégicas (evaluación diagnóstica inicial, exploración ligamentaria o neurológica compleja, retiro de puntos) con videoconsultas estructuradas de seguimiento y monitoreo asíncrono.",
                            "Las indicaciones con mayor respaldo en ensayos clínicos incluyen el seguimiento posoperatorio no complicado de artroplastias de cadera y rodilla, reconstrucción de LCA, cirugía artroscópica de hombro y revisión de evolución radiográfica en fracturas estables manejadas conservadoramente en áreas rurales o foráneas.",
                            "La exploración física virtual tiene validez demostrada para medir arcos de movimiento globales (flexo-extensión de rodilla, elevación de hombro, pronosupinación mediante goniómetro digital en pantalla) y realizar pruebas funcionales observacionales como levantarse de una silla o marcha asistida.",
                            "Por el contrario, la teleconsulta NO puede sustituir la exploración presencial cuando se requieren pruebas de estabilidad ligamentaria pasiva (Lachman, cajón posterior, estrés en varo/valgo), palpación profunda de compartimentos, pruebas provocativas finas de columna/cadera o evaluación vascular periférica dudosa.",
                            "Está contraindicada como vía única en trauma agudo no valorado, sospecha de infección periprotésica o de sitio quirúrgico, déficit neurológico de nueva aparición, dolor desproporcionado o pacientes con barreras sensoriales/cognitivas sin acompañante capacitado.",
                            "Para realizar una exploración virtual estructurada y reproducible conviene enviar previamente al paciente una guía de 3 puntos: vestir ropa corta que deje visible ambas extremidades para comparación bilateral, colocar la cámara estable a 2 metros con luz frontal y contar con espacio despejado para mostrar la marcha."
                        ]
                    },
                    {
                        "titulo": "Telerehabilitación basada en evidencia tras cirugía ortopédica mayor",
                        "rotulos": ["Equivalencia en ATR/ATC", "Adherencia guiada", "Menor deserción"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Seguimiento estructurado de metas funcionales y alertas de seguridad durante la rehabilitación remota."),
                        "puntos": [
                            "Múltiples ensayos clínicos aleatorizados y metaanálisis demuestran que la telerehabilitación estructurada (sesiones sincrónicas por video o plataformas asincrónicas guiadas con retroalimentación periódica) alcanza resultados equivalentes en dolor, arco de movimiento y función (WOMAC, KOOS, Oxford) respecto a la fisioterapia presencial tradicional tras artroplastia total de rodilla y cadera no complicadas.",
                            "Su ventaja operativa más clara es eliminar la barrera del traslado en pacientes ancianos o recién operados con andadera, incrementando la adherencia a la rutina diaria de ejercicios y reduciendo costos directos de transporte y tiempo del cuidador.",
                            "En reconstrucción de ligamento cruzado anterior y reparación de manguito rotador, la telerehabilitación permite supervisar hitos por fases (extensión completa de rodilla en semana 2, control de carga y calidad de sentadilla en fases intermedias) y detectar precozmente rigidez o artrofibrosis incipiente.",
                            "El éxito de un programa de telerehabilitación depende de definir objetivos cuantificables por semana (por ejemplo: alcanzar 90° de flexión de rodilla a las 2–3 semanas tras ATR) y programar una revisión presencial inmediata si el paciente no cumple el hito para valorar fisioterapia intensiva o manipulación bajo anestesia oportuna.",
                            "La educación preoperatoria digital ('escuela de prótesis' virtual en video interactivo) reduce la ansiedad prequirúrgica, mejora la preparación domiciliaria contra caídas y se integra directamente con los protocolos de recuperación acelerada (ERAS).",
                            "Además, el seguimiento remoto mediante mensajería estructurada permite vigilar el descenso escalonado de analgésicos opioides en las primeras 2–4 semanas posoperatorias, previniendo dependencia prolongada y efectos adversos evitables en casa."
                        ]
                    },
                    {
                        "titulo": "Sensores portátiles (wearables), visión fotométrica y PROMs digitales",
                        "rotulos": ["Sensores IMU", "Conteo real de pasos", "Detección de meseta"],
                        "figura": fig_svg("r4-tec-teleortopedia", "Integración de sensores inerciales, fotometría de movilidad y PROMs electrónicos en seguimiento remoto."),
                        "puntos": [
                            "Los dispositivos portátiles con unidades de medición inercial (IMU: acelerómetros y giroscopios triaxiales integrados en rodilleras, plantillas inteligentes, teléfonos o relojes) miden de forma objetiva el número diario de pasos, simetría de marcha, cadencia y rango articular en el hogar.",
                            "Esta telemetría objetiva corrige el sesgo de recuerdo del paciente en consulta y permite detectar caídas súbitas de actividad física que con frecuencia preceden en días a la manifestación clínica de una complicación posoperatoria (trombosis, infección o aflojamiento).",
                            "Las aplicaciones con visión por computadora en teléfonos inteligentes estiman ángulos articulares desde la cámara del paciente, generando curvas semanales de recuperación de flexo-extensión que el cirujano revisa en segundos.",
                            "La recolección automatizada de cuestionarios PROMs electrónicos (KOOS-JR, HOOS-JR, DASH, ODI) junto con escalas visuales de dolor y consumo de opioides permite identificar a los pacientes que requieren intervención temprana sin saturar las citas presenciales de quienes evolucionan de maravilla.",
                            "No obstante, la monitorización remota genera 'fatiga de alertas' si no existe un sistema de triage definido: todo dato que entra a una plataforma debe tener un responsable clínico que lo revise en plazos explícitos, o de lo contrario se convierte en un pasivo médico-legal.",
                            "Antes de adoptar cualquier aplicación comercial o sensor portátil en el servicio debe verificarse su validación clínica publicada frente a goniometría estándar o laboratorio de marcha, su facilidad real de uso en adultos mayores y su interoperabilidad con el expediente clínico."
                        ]
                    },
                    {
                        "titulo": "Vigilancia digital de heridas quirúrgicas y protocolos de escalamiento",
                        "rotulos": ["Fotografía estandarizada", "Triage de herida", "Escalamiento urgente"],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Criterios estrictos de vigilancia de herida quirúrgica y detección precoz de infección profunda."),
                        "puntos": [
                            "El seguimiento fotográfico estructurado de la herida quirúrgica durante las primeras 2–4 semanas posoperatorias permite detectar oportunamente eritema creciente, flictenas, dehiscencia o drenaje persistente en pacientes que viven lejos del hospital.",
                            "Para que una fotografía clínica sea evaluable debe estandarizarse: buena iluminación natural o difusa sin flash directo que blanquee el eritema, fondo neutro, distancia fija con una referencia visual y enfoque nítido tanto de la incisión completa como de cualquier zona sospechosa.",
                            "Una herida seca, afrontada y sin secreción puede vigilarse de manera segura a distancia; en cambio, CUALQUIER drenaje persistente más allá de 5–7 días tras una artroplastia, secreción purulenta, separación de bordes, aumento súbito de calor/dolor o fiebre >=38 °C constituye una bandera roja absoluta que exige valoración presencial urgente (el mismo día).",
                            "Error crítico en teleortopedia: iniciar antibióticos orales empíricos a distancia ante una herida sospechosa sobre una prótesis o placa sin valoración presencial ni toma de cultivos profundos; esto enmascara una infección periprotésica y destruye la posibilidad de rescate.",
                            "Todo programa remoto debe entregar por escrito al paciente un semáforo de síntomas (verde: evolución esperada; amarillo: llamar al equipo en 24 h; rojo: acudir inmediatamente a urgencias) dejando claro que la plataforma digital NO es un servicio de emergencias.",
                            "En pacientes con fracturas manejadas con yeso o férula, la vigilancia remota de signos tempranos de compresión (edema progresivo de dedos, hormigueo, dolor creciente que no cede con elevación ni analgésicos) acelera la detección de complicaciones y orienta el retorno inmediato para bivalvar la inmovilización."
                        ]
                    },
                    {
                        "titulo": "Privacidad, ciberseguridad y marco normativo mexicano (NOM-004 y LFPDPPP)",
                        "rotulos": ["Datos sensibles LFPDPPP", "Expediente NOM-004", "Consentimiento telemedicina"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Resguardo cifrado de datos sensibles de salud y requisitos documentales de la teleconsulta."),
                        "puntos": [
                            "En México, la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) —y la LGPDPPSO en instituciones públicas— clasifica toda información relacionada con el estado de salud físico o mental, radiografías y fotografías clínicas como datos personales SENSIBLES que requieren consentimiento expreso y por escrito y medidas reforzadas de seguridad.",
                            "El uso informal de aplicaciones de mensajería personal no institucionales, el almacenamiento de fotos de heridas o radiografías con nombre del paciente en la galería personal del celular del médico y el reenvío a grupos de chat no autorizados representan violaciones graves de privacidad y secreto profesional.",
                            "Toda plataforma de teleortopedia debe garantizar cifrado de extremo a extremo en tránsito y en reposo, autenticación robusta, respaldo seguro y acceso restringido por roles dentro de un expediente clínico electrónico.",
                            "Conforme a la NOM-004-SSA3-2012 del expediente clínico, cada teleconsulta debe quedar formalmente documentada con nota de evolución fechada, hora, modalidad remota empleada, identidad verificada del paciente, hallazgos observados, indicaciones, signos de alarma y firma del médico (electrónica o autógrafa según sistema).",
                            "Debe obtenerse un consentimiento informado específico para atención a distancia donde el paciente comprenda los alcances y limitaciones de la exploración remota, la política de privacidad de sus imágenes y las situaciones en que deberá acudir presencialmente.",
                            "En interconsultas teleortopédicas entre hospitales rurales y centros de referencia ('médico-a-médico' para triage de fracturas complejas o trauma pélvico), la transmisión de estudios DICOM debe realizarse mediante portales institucionales cifrados con identificación clara del médico remitente y del especialista interconsultado."
                        ]
                    },
                    {
                        "titulo": "Equidad digital, brecha de acceso y diseño de un servicio híbrido sostenible",
                        "rotulos": ["Brecha digital", "Acompañante digital", "Evaluación de calidad"],
                        "figura": fig_svg("r4-tec-teleortopedia", "Componentes de un programa híbrido de teleortopedia centrado en accesibilidad, seguridad y equidad."),
                        "puntos": [
                            "La telemedicina mal diseñada puede ampliar las desigualdades en salud si excluye a adultos mayores sin teléfono inteligente, pacientes con baja alfabetización digital o comunidades sin conectividad estable; el modelo híbrido debe ofrecer siempre la alternativa presencial o apoyo en clínicas comunitarias locales (interconsulta médico-médico).",
                            "Involucrar a un familiar o cuidador designado ('acompañante digital') desde la consulta preoperatoria facilita la correcta colocación de la cámara durante las videoconsultas, la toma de fotografías nítidas de la herida y la adherencia a los ejercicios.",
                            "Antes de lanzar una clínica de teleortopedia, el servicio debe estandarizar plantillas de nota remota, tiempos máximos de respuesta a mensajes asíncronos (p. ej. <24 horas hábiles) y criterios objetivos de alta o escalamiento presencial.",
                            "Los indicadores de calidad de un programa remoto incluyen tasa de resolución sin visita innecesaria a urgencias, tasa de detección temprana de complicaciones de herida, cumplimiento de hitos de movilidad, satisfacción del paciente y cero incidentes de fuga de datos.",
                            "En definitiva, la teleortopedia exitosa no se trata de ver menos al paciente, sino de verlo de forma más inteligente y oportuna durante los meses en que realmente se construye su recuperación funcional.",
                            "Al disminuir traslados innecesarios de cientos de kilómetros para controles rutinarios de 10 minutos, la teleortopedia reduce también la huella económica familiar por pérdida de jornadas laborales y libera espacios presenciales para atender más rápido a pacientes complejos y urgentes."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Matriz de decisión en teleortopedia: remoto vs presencial obligatorio",
                    "columnas": ["Escenario clínico", "Modalidad recomendada", "Justificación clínica y legal"],
                    "filas": [
                        ["Control de rehabilitación semana 3 post-ATR estable", "Teleconsulta + telerehabilitación", "Equivalencia demostrada en ensayos; evita traslados penosos"],
                        ["Revisión radiográfica de fractura de radio consolidando", "Teleconsulta con DICOM/imagen previa", "Evalúa consolidación y movilidad global sin desplazamiento"],
                        ["Drenaje persistente día 7 post-prótesis de cadera", "Presencial URGENTE (mismo día)", "Bandera roja de infección profunda; prohibido antibiótico oral empírico remoto"],
                        ["Sospecha de lesión de LCA o inestabilidad rotatoria", "Presencial obligatorio", "Requiere maniobras pasivas (Lachman/pivot shift) imposibles por video"],
                        ["Envío de foto de herida por paciente", "Plataforma cifrada con aviso de privacidad", "Cumplimiento estricto de LFPDPPP y NOM-004 (nunca galería personal)"]
                    ]
                },
                "banderas_rojas": [
                    "Recetar antibióticos orales por videoconsulta o mensaje ante una herida con secreción sobre una prótesis o material de osteosíntesis: enmascara una infección profunda y arruina los cultivos.",
                    "Recibir datos o alertas de síntomas graves en una app remota sin un protocolo ni horario definido de respuesta: riesgo grave para el paciente y responsabilidad médico-legal.",
                    "Almacenar fotografías clínicas o radiografías identificables en la galería personal del celular o compartirlas en grupos de mensajería no institucionales (violación de LFPDPPP).",
                    "Intentar diagnosticar inestabilidad ligamentaria, síndrome compartimental o déficit neurológico agudo únicamente por videollamada."
                ],
                "perlas": [
                    "La telerehabilitación estructurada tras ATR y ATC no complicadas logra resultados funcionales equivalentes a la fisioterapia presencial con mayor adherencia y menor costo de traslado.",
                    "Define metas cuantitativas semanales (p. ej. flexión >=90° a las 2–3 semanas post-ATR): quien no cumple el hito en teleconsulta pasa automáticamente a revisión presencial.",
                    "Todo programa de teleortopedia debe dejar constancia en el expediente (NOM-004) y consentimiento específico de atención remota y manejo de datos sensibles (LFPDPPP).",
                    "Una plataforma de monitorización remota solo es segura cuando cuenta con un protocolo explícito de triage y tiempos máximos de respuesta; recibir datos críticos sin vigilancia humana activa multiplica la responsabilidad clínica y legal.",
                    "En comunidades rurales o pacientes con movilidad severamente limitada, la teleconsulta médico-a-médico desde el centro de salud local permite evaluar radiografías DICOM, ajustar inmovilizaciones y coordinar traslados oportunos sin gastos innecesarios."
                ]
            },
            "guion": {
                "entrada": "Cerramos el bloque de innovación tecnológica con la teleortopedia y la monitorización remota posoperatoria. Aprenderemos a diseñar un seguimiento híbrido seguro y basado en evidencia, a aprovechar la telerehabilitación y los sensores portátiles, y a proteger los datos clínicos de nuestros pacientes conforme a la ley mexicana.",
                "puentes": [
                    "Comencemos por delimitar con claridad el terreno: qué consultas se benefician enormemente de la teleortopedia y en qué situaciones clínicas la exploración presencial con tus propias manos es insustituible.",
                    "Revisemos la sólida evidencia detrás de la telerehabilitación tras artroplastia y reconstrucción ligamentaria, y cómo fijar metas semanales que eviten rigidez inadvertida.",
                    "Veamos ahora el papel de los sensores inerciales, la fotometría desde el celular y los PROMs digitales, junto con el cuidado necesario para evitar la fatiga de alertas sin respuesta.",
                    "Uno de los momentos más delicados del seguimiento a distancia es la vigilancia de la herida quirúrgica. Repasemos cómo estandarizar fotografías y qué error con antibióticos jamás debemos cometer a distancia.",
                    "Pasemos al marco legal mexicano: qué exigen la NOM-004 y la LFPDPPP sobre consentimiento remoto, registro en expediente y manejo de datos personales sensibles.",
                    "Finalmente, analicemos cómo evitar que la brecha digital excluya a adultos mayores y cómo medir la calidad real de un servicio híbrido sostenible."
                ],
                "cierre": "La teleortopedia bien implementada acerca al cirujano al hogar del paciente justo cuando más necesita acompañamiento. Respeta siempre las banderas rojas presenciales, protege celosamente los datos sensibles y documenta cada teleconsulta con el mismo rigor que una consulta en hospital."
            },
            "tarjetas": [
                card("¿Qué demuestran los ensayos aleatorizados sobre telerehabilitación frente a fisioterapia presencial tras ATR no complicada?", "Resultados equivalentes en dolor, arco de movimiento y escalas funcionales, con menor costo de traslado y mayor adherencia."),
                card("¿Qué maniobras ortopédicas NO pueden sustituirse mediante videoconsulta?", "Pruebas pasivas de estabilidad ligamentaria (Lachman, pivot shift, varo/valgo), palpación compartimental, exploración vascular dudosa y déficit neurológico agudo."),
                card("¿Qué parámetro clínico de herida quirúrgica en seguimiento remoto exige valoración presencial urgente el mismo día?", "Drenaje persistente más allá de 5–7 días post-artroplastia, secreción purulenta, dehiscencia, eritema expansivo o fiebre >=38 °C."),
                card("¿Qué error grave jamás debe cometerse por teleconsulta ante una herida sospechosa sobre una prótesis?", "Prescribir antibióticos orales empíricos a distancia sin evaluación presencial ni toma de cultivos profundos."),
                card("¿Qué miden los sensores inerciales portátiles (IMU) durante la monitorización remota posoperatoria?", "Conteo objetivo de pasos, cadencia, simetría de marcha y rango de movimiento articular en la vida diaria del paciente."),
                card("¿Qué riesgo médico-legal genera la 'monitorización pasiva sin triage' en una app posoperatoria?", "Que el paciente reporte una complicación grave en la plataforma sin que nadie la revise ni escale a tiempo."),
                card("¿Cómo clasifica la LFPDPPP en México a las fotografías de heridas, radiografías e información clínica?", "Como datos personales SENSIBLES, que exigen consentimiento expreso por escrito y medidas reforzadas de cifrado y resguardo."),
                card("¿Por qué está prohibido almacenar fotos de heridas con datos identificables en la galería personal del celular del médico?", "Constituye una vulneración del secreto profesional y de la LFPDPPP por falta de cifrado institucional y riesgo de exposición no autorizada."),
                card("¿Qué exige la NOM-004-SSA3-2012 respecto a la documentación de una teleconsulta ortopédica?", "Registrar nota formal fechada en el expediente clínico indicando modalidad remota, identidad verificada, hallazgos, plan, signos de alarma y firma del médico."),
                card("¿Qué hito funcional en teleconsulta a las 2–3 semanas tras ATR debe activar una revisión presencial temprana?", "No progresar hacia ~90° de flexión o presentar déficit de extensión progresivo, para intensificar terapia o valorar manipulación oportuna."),
                card("¿Qué estrategia mitiga la brecha digital en adultos mayores incluidos en programas de teleortopedia?", "Designar un 'acompañante digital' familiar desde el preoperatorio y mantener siempre disponible la opción presencial o interconsulta local."),
                card("¿Qué debe aclarar explícitamente el 'semáforo de síntomas' entregado en programas de teleortopedia?", "Qué signos son normales, cuáles requieren contacto en 24 h y cuáles exigen acudir inmediatamente a urgencias (la app nunca sustituye a urgencias).")
            ],
            "preguntas": [
                preg("Un paciente de 66 años operado hace 8 días de artroplastia total de rodilla envía por la plataforma institucional una foto nítida donde se observa secreción serosanguinolenta persistente en el tercio proximal de la herida y refiere aumento de dolor y febrícula de 38.1 °C. ¿Cuál es la conducta correcta?",
                     ["Indicar cefalexina oral por 10 días y pedir nueva foto en una semana", "Indicar valoración presencial URGENTE el mismo día en el hospital para exploración, marcadores inflamatorios y valoración de desbridamiento/cultivos SIN iniciar antibiótico empírico antes de cultivos", "Pedirle que aplique pomada antibiótica local y cubrir con gasa", "Aumentar la frecuencia de ejercicios de flexión remota"], 1,
                     "El drenaje persistente >5–7 días con fiebre sobre una prótesis es bandera roja de infección profunda; iniciar antibióticos orales remotos arruina los cultivos y retrasa el rescate quirúrgico."),
                preg("¿Qué hallazgo respaldan consistentemente los ensayos clínicos aleatorizados sobre la telerehabilitación estructurada tras artroplastia primaria de rodilla sin complicaciones?",
                     ["Es claramente inferior en flexión final a la terapia presencial", "Obtiene resultados funcionales y de dolor equivalentes a la fisioterapia presencial convencional, reduciendo barreras de traslado y costos", "Aumenta el riesgo de luxación protésica", "Elimina la necesidad de ejercicios activos del cuádriceps"], 1,
                     "Múltiples ensayos y metaanálisis confirman no inferioridad clínica y alta satisfacción del paciente en programas estructurados."),
                preg("¿En cuál de los siguientes pacientes está CONTRAINDICADO el manejo exclusivamente por teleconsulta?",
                     ["Control de ejercicios en semana 4 tras ATR con herida seca y buena evolución", "Paciente joven con traumatismo rotacional agudo de rodilla, hemartrosis a tensión y sensación de inestabilidad que requiere valoración ligamentaria", "Revisión de radiografía de consolidación de clavícula en semana 8 sin dolor", "Seguimiento de cuestionarios PROMs a los 6 meses post-ATC"], 1,
                     "Una rodilla traumática aguda con hemartrosis exige exploración física presencial directa (descartar bloqueo, lesión ligamentaria compleja o fractura osteocondral)."),
                preg("Un residente toma con su celular personal fotos de la herida abierta y de la radiografía con el nombre completo de un paciente y las envía a un grupo informal de mensajería para pedir opinión. ¿Qué normativa mexicana principal se vulnera?",
                     ["Solo el reglamento de estacionamiento del hospital", "La LFPDPPP (protección de datos personales sensibles) y los principios de confidencialidad de la NOM-004-SSA3-2012", "Ninguna, si el grupo es solo de médicos", "Únicamente la Ley Federal del Trabajo"], 1,
                     "Las imágenes clínicas identificables son datos personales sensibles; compartirlas sin cifrado institucional ni anonimización/autorización viola la ley de protección de datos y el secreto profesional."),
                preg("Durante un programa de monitorización remota con sensores portátiles (IMU) tras ATC, el algoritmo detecta que un paciente pasó abruptamente de 3,500 pasos diarios a menos de 200 pasos durante tres días consecutivos. ¿Cuál es el valor clínico de esta alerta?",
                     ["Ninguno, solo indica pereza", "Funciona como marcador temprano objetivo que debe disparar contacto clínico proactivo para descartar dolor agudo, caída, trombosis o infección incipiente", "Indica que ya puede darse de alta definitiva", "Significa que la prótesis se consolidó"], 1,
                     "La caída súbita de la actividad medida objetivamente suele anteceder a consultas tardías por complicaciones posoperatorias."),
                preg("¿Qué elemento documental es indispensable para que una teleconsulta de seguimiento ortopédico cumpla con la NOM-004-SSA3-2012?",
                     ["Solo guardar una captura de pantalla del video", "Integrar nota formal en el expediente clínico con fecha, modalidad remota, identidad verificada, hallazgos, indicaciones, datos de alarma y firma del médico", "Enviar un mensaje de voz al paciente", "No requiere nota si el paciente está bien"], 1,
                     "La atención a distancia mantiene exactamente los mismos requisitos de registro médico-legal en el expediente clínico."),
                preg("Para estandarizar fotografías de heridas enviadas por pacientes en teleortopedia y evitar falsos positivos/negativos de eritema, ¿qué instrucción debes darles?",
                     ["Tomar la foto a oscuras con flash directo a 5 cm", "Usar luz natural o ambiental uniforme sin flash directo, encuadre nítido perpendicular de toda la herida y fondo neutro", "Aplicar filtros de contraste antes de enviarla", "Fotografiar la herida cubierta con el apósito"], 1,
                     "El flash directo blanquea el enrojecimiento y los filtros distorsionan el color real de los tejidos; la luz uniforme sin flash permite una evaluación mucho más confiable."),
                preg("Al diseñar un servicio de teleortopedia en un hospital público con alta proporción de adultos mayores rurales, ¿cuál es la estrategia más ética y eficaz para evitar inequidad?",
                     ["Obligar a todos los pacientes a usar la app o perder su cita", "Implementar un modelo híbrido que combine acompañante digital familiar, interconsultas desde clínicas rurales locales y acceso presencial garantizado para quien carezca de conectividad", "Atender únicamente a pacientes menores de 40 años", "Eliminar por completo las consultas presenciales"], 1,
                     "La tecnología debe reducir brechas de acceso, nunca excluir a pacientes vulnerables por limitaciones socioeconómicas o digitales.")
            ],
            "caso": {
                "titulo": "Triage remoto de complicación temprana tras artroplastia de rodilla",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Coordinas el programa piloto de seguimiento remoto posoperatorio de artroplastias de tu servicio. Una paciente de 71 años que vive a 90 minutos del hospital, operada hace 14 días de ATR derecha, sube a la plataforma cifrada su reporte semanal: su flexión bajó de 85° a 65° en 48 horas, aumentó el dolor nocturno y en la foto bien iluminada se aprecia eritema perilesional en expansión y un punto de salida de líquido turbio en el extremo distal de la incisión. ¿Qué acción tomas de inmediato?",
                        "opciones": [
                            {"t": "Activar el protocolo rojo de escalamiento: contactar telefónicamente a la paciente para acudir hoy mismo a valoración presencial en el hospital, advertirle NO tomar antibióticos por su cuenta y preparar evaluación de VSG/PCR y posible artrocentesis/desbridamiento", "ok": True, "ir": "n2", "fb": "Correcto. La combinación de pérdida rápida de movilidad, dolor creciente, eritema expansivo y drenaje turbio al día 14 exige evaluación presencial inmediata y diagnóstico microbiológico limpio."},
                            {"t": "Mandarle receta electrónica de ciprofloxacino y clindamicina por 14 días y revalorar por video en una semana", "ok": False, "ir": "n1", "fb": "Error grave: los antibióticos orales empíricos a distancia negativizan cultivos y permiten la maduración de biopelícula sobre la prótesis."},
                            {"t": "Indicarle únicamente hielo local y ejercicios más intensos porque a los 14 días es normal perder flexión", "ok": False, "ir": "n1", "fb": "Peligroso: una pérdida súbita de flexión acompañada de secreción turbia es signo clásico de infección aguda articular, no de rigidez benigna."}
                        ]
                    },
                    "n2": {
                        "texto": "La paciente acude esa misma tarde, confirmas infección aguda periprotésica y se realiza DAIR (desbridamiento, antibióticos, irrigación y retención con recambio de polietileno) oportuno con recuperación excelente. Días después, el residente menor propone compartir las fotos del antes y después de la herida con el nombre de la paciente en un grupo abierto de mensajería para enseñar el caso. ¿Qué indicación le das?",
                        "opciones": [
                            {"t": "Prohibir el envío por mensajería no cifrada; recordarle que bajo la LFPDPPP las imágenes clínicas son datos sensibles y que cualquier uso académico requiere anonimización estricta, ausencia de datos identificables y consentimiento informado del paciente", "ok": True, "ir": "fin", "fb": "Excelente formación ética y legal. Proteges la privacidad del paciente y enseñas al equipo a cumplir estrictamente la LFPDPPP y la NOM-004."},
                            {"t": "Permitir enviarlo si solo se borra el apellido paterno", "ok": False, "ir": "n2", "fb": "Insuficiente: dejar el nombre o datos que permitan identificar a la paciente sigue constituyendo divulgación indebida de datos sensibles."},
                            {"t": "Autorizarlo porque el fin es educativo y eso anula la ley de protección de datos", "ok": False, "ir": "n2", "fb": "Incorrecto: la docencia médica jamás exime de la anonimización ni del respeto legal a la confidencialidad del paciente."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manejo ejemplar de teleortopedia segura. Detectaste precozmente una infección aguda gracias al seguimiento remoto, evitaste el antibiótico empírico a distancia y protegiste la privacidad legal de los datos clínicos."
                    }
                }
            },
            "guias": [
                {"nombre": "DOF México — NOM-004-SSA3-2012 Del expediente clínico", "anio": 2012, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5272787&fecha=15/10/2012"},
                {"nombre": "DOF México — Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP)", "anio": 2010, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5150631&fecha=05/07/2010"},
                {"nombre": "PubMed — Telerehabilitation vs Face-to-Face Rehabilitation After Total Knee and Hip Arthroplasty (Meta-analysis)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35254325/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_r4_block(5, build_lessons())
