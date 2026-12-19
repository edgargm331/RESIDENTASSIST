"""Generador de Cirugía General R1 Bloque 5: Trauma Inicial y Atención de Urgencias Quirúrgicas (ATLS).
Produce apps/study/galeria/cx-r1-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r1-b5-svg-atls-abcde",
        "Evaluación primaria ATLS: xABCDE, choque y transfusión masiva",
        "Control de exanguinación · Clases I–IV · Hipotensión permisiva · PTM 1:1:1 y TXA",
        [
            (
                "xA / B",
                "Hemorragia exsanguinante, vía aérea y ventilación",
                "Detener sangrado externo arterial con torniquete/empaquetamiento. Vía aérea permeable con restricción cervical (no collarín obstructivo en trauma penetrante aislado) y descompresión si neumotórax a tensión.",
            ),
            (
                "C · CHOQUE",
                "Clases I–IV y respuesta a bolo inicial de 1 L",
                "Pérdida >15% (II), 31–40% (III: hipotensión y oliguria) y >40% (IV: letargo y colapso). Clasificar como respondedor, transitorio o no respondedor para activar quirófano.",
            ),
            (
                "HIPOTENSIÓN",
                "Reanimación hipotensiva permisiva y daño mínimo",
                "En trauma penetrante o hemorragia no controlada sin TCE grave: meta PAS 80–90 mmHg (PAM ~50–65 mmHg) hasta control quirúrgico. Si TCE grave, sostener PAS >=100–110 mmHg.",
            ),
            (
                "PTM / TXA",
                "Balance 1:1:1, ácido tranexámico y tríada letal",
                "Activar PTM si ABC >=2 o índice de choque >=1: plasma:plaquetas:CE 1:1:1, calcio IV (meta iCa >1.1), TXA 1 g en <3 h + 1 g/8 h y calentar fluidos/paciente.",
            ),
        ],
        nota="Tratar cada amenaza vital conforme se identifica: no pasar de A a B sin resolver obstrucción ni retrasar el quirófano en un no respondedor.",
    )
    write_clinical_svg(
        "cx-r1-b5-svg-trauma-torax",
        "Trauma torácico letal y técnica de sonda endopleural",
        "Seis amenazas vitales · Descompresión digital/aguja · Triángulo de seguridad · Criterios de toracotomía",
        [
            (
                "NEUMOTÓRAX",
                "A tensión (clínico) y abierto (>2/3 tráquea)",
                "A tensión: disnea, ausencia de murmullo, hipotensión e ingurgitación yugular; descomprimir en 5.º EIC línea axilar anterior/media sin esperar Rx. Abierto: apósito valvulado 3 lados + sonda distante.",
            ),
            (
                "HEMOTÓRAX",
                "Masivo: >1,500 mL inicial o >200 mL/h x 2–4 h",
                "Matidez a la percusión, choque y ausencia de ruidos respiratorios. Reanimar con sangre y colocar sonda 28–32 Fr; considerar toracotomía si gasto masivo o deterioro continuo.",
            ),
            (
                "TAPONAMIENTO",
                "Tríada de Beck, eFAST y descompresión",
                "Ingurgitación yugular, hipotensión y ruidos apagados en herida precordial. Confirmar con eFAST/ventana pericárdica; toracotomía o esternotomía para cardiorrafia definitiva.",
            ),
            (
                "SONDA PLEURAL",
                "Triángulo de seguridad y borde costal superior",
                "4.º–5.º EIC entre pectoral mayor y dorsal ancho (sobre borde superior de costilla inferior). Disección roma, dedo guía 360°, conexión a sello de agua y Rx de control.",
            ),
        ],
        nota="En tórax inestable con contusión pulmonar la piedra angular es la analgesia multimodal y el soporte ventilatorio, nunca el vendaje circular compresivo.",
    )
    write_clinical_svg(
        "cx-r1-b5-svg-trauma-abdomen",
        "Trauma abdominal cerrado y penetrante: algoritmo para R1",
        "eFAST · Estabilidad hemodinámica · TC contrastada · Laparotomía vs manejo no operatorio",
        [
            (
                "INESTABLE",
                "eFAST positivo o peritonitis = laparotomía",
                "Paciente hipotenso sin respuesta con líquido libre en Morrison, esplenorrenal o Douglas, o evisceración/peritonitis franca: quirófano inmediato sin pasar por tomografía.",
            ),
            (
                "ESTABLE + TC",
                "TC abdominopélvica contrastada en trauma cerrado",
                "Evalúa grado AAST de hígado, bazo y riñón, extravasación activa (blush), lesión mesentérica/retroperitoneal y guía embolización o manejo no operatorio (MNO).",
            ),
            (
                "PENETRANTE",
                "Arma blanca (exploración local) vs arma de fuego",
                "Arma blanca estable asintomática: exploración local; si viola fascia anterior -> vigilancia seriada/TC/laparoscopía. Arma de fuego transperitoneal generalmente requiere laparotomía.",
            ),
            (
                "MNO / FALLA",
                "Vigilancia estricta en unidad de cuidados críticos",
                "Exige estabilidad, ausencia de peritonitis, recurso de quirófano 24/7 y monitoreo de Hb/abdomen. Cualquier inestabilidad, caída persistente de Hb o peritonitis = conversión a cirugía.",
            ),
        ],
        nota="La tomografía nunca reemplaza al juicio hemodinámico: un paciente en choque hemorrágico no pertenece a la sala de rayos X ni al tomógrafo.",
    )
    write_clinical_svg(
        "cx-r1-b5-svg-quemaduras",
        "Quemaduras térmicas, eléctricas y químicas: manejo inicial R1",
        "Regla de los 9 · Parkland 4 mL/kg/%SCQ · Escarotomía · Criterios de traslado ABA 2022",
        [
            (
                "VÍA AÉREA",
                "Lesión por inhalación y regla de los 9",
                "Intubar temprano si estridor, disfonía, hollín orofaríngeo, espacio cerrado o quemadura facial extensa. Sumar solo 2.º y 3.er grado (nunca eritema simple) con regla de los 9 o palma = 1%.",
            ),
            (
                "PARKLAND",
                "Ringer lactato 4 mL/kg/%SCQ (o ATLS 2 mL/kg)",
                "50% en las primeras 8 h desde la HORA DE LA QUEMADURA y 50% en las 16 h siguientes. Titular por uresis: 0.5 mL/kg/h adultos (1.0 mL/kg/h si quemadura eléctrica o niños).",
            ),
            (
                "ESCAROTOMÍA",
                "Tórax restrictivo o extremidad circunferencial",
                "Incisión medial/lateral (y línea axilar anterior en tórax) atravesando únicamente la escara hasta tejido subcutáneo elástico ante hipoxemia, presiones altas o pérdida de pulso Doppler.",
            ),
            (
                "TRASLADO ABA",
                "Criterios ABA 2022 de unidad de quemados",
                "2.º grado >=10% SCQ, cualquier 3.er grado, cara/manos/pies/genitales/articulaciones mayores, inhalación, eléctrica >=1,000 V, rayo, química, comorbilidades graves o trauma asociado.",
            ),
        ],
        nota="Las fórmulas de líquidos son solo un punto de partida: sobre-reanimar causa edema masivo y síndrome compartimental abdominal (fluid creep).",
    )
    write_clinical_svg(
        "cx-r1-b5-svg-tejidos-blandos",
        "Trauma de tejidos blandos, hemorragia externa y mordeduras",
        "STOP THE BLEED · Torniquete y hemostáticos · Profilaxis antitetánica · Rabia PEP (CDC)",
        [
            (
                "HEMORRAGIA",
                "Presión directa, empaquetamiento y torniquete",
                "Extremidad exsanguinante: torniquete proximal 5–7 cm sobre la herida (no sobre articulación), anotar hora exacta y NO aflojar en traslado. Unión/ingle: empaquetar con gasa hemostática.",
            ),
            (
                "HERIDAS",
                "Irrigación abundante, desbridamiento y cierre",
                "Evaluar daño neurovascular y tendinoso. Irrigar con solución fisiológica a presión moderada. Cierre primario seguro en rostro; diferir o dejar abierto si contaminación grave o mordedura de alto riesgo.",
            ),
            (
                "TÉTANOS",
                "Vacuna Td/Tdap e inmunoglobulina (TIG)",
                "Herida sucia/mordedura: si <3 dosis o esquema desconocido -> Tdap/Td + TIG 250 UI IM en sitio distinto. Si >=3 dosis -> refuerzo solo si última dosis >5 años (limpia: >10 años).",
            ),
            (
                "RABIA / ATB",
                "Lavado con agua y jabón, HRIG y vacuna 0-3-7-14",
                "Mordeduras: amoxicilina-clavulanato 1.ª línea (cubre Pasteurella y anaerobios). Si riesgo rábico y no vacunado: HRIG 20 UI/kg infiltrada en herida + vacuna IM deltoides días 0, 3, 7 y 14.",
            ),
        ],
        nota="Nunca inyectes vacuna antirrábica en el glúteo ni mezcles inmunoglobulina y vacuna en la misma jeringa o sitio anatómico.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b5-atls-evaluacion-primaria",
            "titulo": "Evaluación primaria y reanimación en trauma (ATLS)",
            "anio": "R1",
            "bloque": 5,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Protocolo ABCDE/xABCDE de ATLS, clasificación del choque hemorrágico, reanimación hipotensiva permisiva y activación del protocolo de transfusión masiva 1:1:1.",
            "minutos": 20,
            "preguntaInicial": "Ingresa un varón de 26 años con herida por arma de fuego en muslo izquierdo y abdomen, PA 76/44 mmHg, FC 134 lpm, piel fría y agitación: ¿qué intervenciones ordenas en los primeros dos minutos y qué metas de presión arterial y hemocomponentes persigues?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La evaluación primaria del paciente politraumatizado bajo la metodología del Soporte Vital Avanzado en Trauma (ATLS) es la competencia medular del residente de Cirugía General de primer año. Su propósito no es formular un diagnóstico anatómico definitivo en el primer minuto, sino identificar y tratar simultáneamente cada amenaza inmediata para la vida siguiendo un orden fisiológico riguroso. En esta lección revisarás la transición moderna de ABCDE hacia xABCDE, la fisiopatología y clasificación del choque hemorrágico, los criterios precisos para aplicar reanimación hipotensiva permisiva sin comprometer la perfusión cerebral y la activación temprana del protocolo de transfusión masiva con ácido tranexámico, control de calcio y prevención activa de la tríada letal.",
                "secciones": [
                    {
                        "titulo": "Preparación, triage y secuencia operativa xABCDE en la sala de choque",
                        "rotulos": [
                            "Preparación y roles del equipo",
                            "La X de hemorragia exsanguinante",
                            "Prioridad funcional simultánea",
                            "Reevaluación continua tras cambios",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-atls-abcde",
                            "Mapa secuencial de la evaluación primaria ATLS (xABCDE) desde el control de exanguinación hasta la exposición y control térmico.",
                        ),
                        "puntos": [
                            "Antes de recibir al paciente, el líder asigna roles claros (vía aérea, accesos, ultrasonido y registro), prepara equipo de protección, aspirador rígido, videolaringoscopio, calentador de fluidos y alerta al banco de sangre si el reporte prehospitalario sugiere choque.",
                            "La undécima edición de ATLS consolida el enfoque xABCDE anteponiendo la X (hemorragia externa exsanguinante) antes de la vía aérea. Una arteria femoral abierta mata en minutos; su control con presión directa, empaquetamiento hemostático o torniquete precede o corre en paralelo con la vía aérea.",
                            "El principio rector es tratar primero lo que mata antes: una obstrucción aérea se resuelve antes de auscultar el tórax y un neumotórax a tensión antes de explorar el abdomen. Con equipo completo, los pasos avanzan en paralelo bajo comunicación cerrada en bucle.",
                            "Cada cambio clínico —tras intubar, colocar sonda pleural o entrar a quirófano— exige repetir la evaluación primaria de la X a la E. Nunca pases a la revisión secundaria ni traslades fuera de choque con amenazas no controladas en A, B o C.",
                        ],
                    },
                    {
                        "titulo": "A y B: manejo de vía aérea, restricción cervical y ventilación de urgencia",
                        "rotulos": [
                            "Valoración rápida en diez segundos",
                            "Restricción de movimiento espinal",
                            "Criterios de vía aérea definitiva",
                            "Detección clínica de hipoxia letal",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-rcp-posparo",
                            "Algoritmo visual de aseguramiento de vía aérea, oxigenación, ventilación mecánica y reanimación de emergencia.",
                        ),
                        "puntos": [
                            "Pedirle al paciente su nombre y qué ocurrió permite evaluar en menos de diez segundos la permeabilidad de la vía aérea, la mecánica ventilatoria y la perfusión cerebral. Una respuesta clara con voz normal descarta obstrucción grave inmediata; en cambio, estridor, ronquera progresiva, gorgoteo, sangre abundante, enfisema subcutáneo cervical o agitación por hipoxia obligan a intervenir de inmediato con maniobra de tracción mandibular, aspiración y oxígeno suplementario de alto flujo.",
                            "En el trauma cerrado o con sospecha de lesión cervical se aplica restricción del movimiento espinal mediante alineación manual en línea durante la intubación y collarín semirrígido ajustado, sustituyendo el concepto rígido antiguo de inmovilización prolongada sobre tabla espinal dura, la cual provoca úlceras por presión y restricción ventilatoria. En heridas penetrantes cervicales aisladas sin déficit neurológico el collarín suele evitarse porque oculta hematomas expansivos.",
                            "La vía aérea definitiva consiste en un tubo con manguito inflado en la tráquea asegurado y conectado a oxígeno, indicado ante apnea, incapacidad para proteger la vía aérea, puntaje de Glasgow igual o menor de 8, trauma maxilofacial severo, lesión por inhalación con edema laríngeo o choque refractario con trabajo respiratorio extremo. En pacientes profundamente hipotensos se prefiere pre-reanimar brevemente antes de administrar inductores para evitar colapso cardiovascular periintubación.",
                            "El paso B evalúa el intercambio gaseoso más allá de la simple permeabilidad traqueal. Debes exponer ambos hemitórax, contar frecuencia respiratoria, vigilar saturación, inspeccionar asimetría o movimientos paradójicos, palpar crepitación y auscultar en busca de murmullo vesicular abolido. Ante incapacidad para intubar y ventilar, el residente debe conocer de memoria la vía aérea quirúrgica de rescate mediante cricotiroidotomía con bisturí, dedo y bougie en adultos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega un varón de 31 años tras colisión vehicular frontal con Glasgow de 7, respiración superficial, PA 74/42 mmHg y FC 132 lpm. ¿Qué precaución hemodinámica debes tomar al preparar la secuencia rápida de intubación?",
                            "respuesta": "Evitar inductores cardiodepresores en dosis plenas y optimizar primero la precarga con hemoderivados o bolo breve y vasopresor de soporte (p. ej., epinefrina en dosis bajas/push-dose si persiste choque extremo) mientras se mantiene restricción cervical en línea y se emplea videolaringoscopía con dosis reducida de ketamina o etomidato.",
                        },
                    },
                    {
                        "titulo": "C: diagnóstico y clasificación fisiológica del choque hemorrágico",
                        "rotulos": [
                            "Definición y cinco sitios ocultos",
                            "Clases ATLS I a IV",
                            "Déficit de base y lactato",
                            "Respuesta al reto inicial de fluidos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Variables hemodinámicas, perfusión tisular y estratificación del choque hipovolémico-hemorrágico en el paciente crítico.",
                        ),
                        "puntos": [
                            "Todo paciente politraumatizado taquicárdico con extremidades frías se encuentra en choque hemorrágico hasta demostrar lo contrario. El residente debe recordar los cinco compartimientos capaces de ocultar un volumen letal de sangre: el exterior (piso y ropa), el tórax, el abdomen, el retroperitoneo o pelvis, y los compartimientos musculares de huesos largos como el fémur. Las causas no hemorrágicas incluyen choque obstructivo (taponamiento o neumotórax a tensión), neurogénico y cardiogénico.",
                            "ATLS clasifica el choque hemorrágico en cuatro clases orientativas según el porcentaje de volumen sanguíneo perdido en un adulto de 70 kg: clase I hasta 15 % con signos vitales normales; clase II de 15 a 30 % con taquicardia leve, disminución de presión de pulso y ansiedad; clase III de 31 a 40 % con hipotensión manifiesta, taquipnea marcada y oliguria; y clase IV mayor de 40 % con colapso hemodinámico, piel marmórea y letargo.",
                            "Debido a que los adultos jóvenes y los atletas compensan hasta perder cerca de un tercio de su volemia, y los ancianos con betabloqueadores no desarrollan taquicardia confiable, el déficit de base arterial y el lactato sérico superan ampliamente a la presión arterial aislada para cuantificar la hipoperfusión oculta. Un déficit de base peor de menos 6 mmol/L o un lactato mayor de 2 a 4 mmol/L señala sangrado significativo aunque la cifra tensional luzca aceptable.",
                            "Tras canalizar dos vías periféricas de calibre grueso (14 a 16 G) y tomar muestras basales para gasometría, biometría, tiempos, fibrinógeno y tipaje con cruce, se evalúa la respuesta al reto inicial (máximo 1 litro de cristaloide tibio en adultos o mejor hemoderivados tempranos en choque grave). Los respondedores rápidos se estabilizan; los transitorios vuelven a caer y sugieren sangrado continuo; y los no respondedores exigen control anatómico quirúrgico o endovascular inmediato.",
                        ],
                    },
                    {
                        "titulo": "Reanimación hipotensiva permisiva y control temprano de daños",
                        "rotulos": [
                            "Riesgo del exceso de cristaloides",
                            "Metas de presión arterial permisiva",
                            "Excepciones obligatorias neurológicas",
                            "Concepto de reanimación hemostática",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-atls-abcde",
                            "Balance entre evitar el desalojo del coágulo con hipotensión permisiva y preservar la perfusión cerebral en traumatismo craneoencefálico.",
                        ),
                        "puntos": [
                            "La infusión agresiva de varios litros de solución salina isotónica para normalizar rápidamente la presión arterial provoca la tríada dañina de hemodilución de factores de coagulación, hipotermia iatrogénica y acidosis hiperclorémica. Además, elevar bruscamente la presión hidrostática intravascular antes de ligar o reparar el vaso lesionado desprende el coágulo hemostático inicial frágil (el fenómeno clásico de hacer saltar el coágulo) y aumenta el sangrado total y la mortalidad.",
                            "La reanimación hipotensiva permisiva consiste en restringir el aporte de volumen y tolerar deliberadamente una presión arterial sistólica de 80 a 90 mmHg (o presión arterial media de 50 a 65 mmHg, equivalente a mantener pulso radial palpable y estado mental preservado) únicamente hasta que el cirujano o el radiólogo intervencionista consigan el control mecánico de la fuente de hemorragia, especialmente en trauma penetrante de torso y sangrado activo no compresible.",
                            "Existen contraindicaciones y excepciones absolutas que debes reconocer desde la primera valoración. En pacientes con traumatismo craneoencefálico grave o moderado, lesión medular o hipertensión arterial crónica mal controlada, la hipotensión dispara la isquemia cerebral secundaria y multiplica la mortalidad. En estos casos está prohibida la hipotensión permisiva y la meta asciende a presión sistólica mayor o igual a 100 a 110 mmHg según edad y guías vigentes.",
                            "El objetivo final de esta estrategia nunca es mantener hipotenso al paciente durante horas, sino acortar el tiempo hacia el quirófano o la sala de angiografía mientras se sustituyen cristaloides por sangre total o hemoderivados equilibrados. Al controlar quirúrgicamente la hemorragia, la hipotensión permisiva finaliza de inmediato y la reanimación pasa a normalizar perfusión, lactato, gasto urinario y equilibrio ácido-base.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 29 años sufre herida por arma blanca en epigastrio, llega con Glasgow de 15, PA 86/54 mmHg, FC 118 lpm y pulso radial débil pero presente, sin lesión craneal. Ya va camino a quirófano. ¿Debes infundir dos litros rápidos de solución fisiológica para llevar su PA a 120/80 mmHg antes de la inducción?",
                            "respuesta": "No. Sin TCE asociado y con hemorragia penetrante activa camino a quirófano, está indicada la reanimación hipotensiva permisiva (meta PAS 80–90 mmHg) evitando sobrecarga de cristaloides y prefiriendo hemoderivados balanceados si la presión desciende o el choque progresa.",
                        },
                    },
                    {
                        "titulo": "Protocolo de transfusión masiva (PTM), antifibrinolíticos y tríada letal",
                        "rotulos": [
                            "Definición y puntajes de activación",
                            "Proporción balanceada 1:1:1",
                            "Ácido tranexámico y calcio iónico",
                            "Prevención activa de la tríada letal",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Componentes del protocolo de transfusión masiva, balance de hemocomponentes y corrección metabólica del choque hemorrágico.",
                        ),
                        "puntos": [
                            "Tradicionalmente se define transfusión masiva como el requerimiento de diez o más unidades de concentrados eritrocitarios en 24 horas o cuatro o más unidades en una hora con sangrado persistente. Para no esperar a que sea tarde, se activa el protocolo de transfusión masiva mediante el puntaje ABC mayor o igual a 2 puntos (mecanismo penetrante, PAS <=90 mmHg, FC >=120 lpm y eFAST positivo) o un índice de choque mayor o igual a 1.",
                            "Con base en el ensayo aleatorizado PROPPR, la estrategia estándar de reanimación hemostática emplea paquetes balanceados de plasma fresco congelado, plaquetas y concentrados eritrocitarios en proporción 1:1:1 (o sangre total baja en títulos de grupo O donde exista disponibilidad). Esta relación reduce la muerte por exanguinación durante las primeras 24 horas en comparación con la transfusión aislada de glóbulos rojos y facilita la hemostasia microvascular.",
                            "El ensayo CRASH-2 demostró que administrar ácido tranexámico (1 g IV en diez minutos seguido de 1 g en infusión durante ocho horas) dentro de las primeras tres horas desde la lesión reduce la mortalidad por hemorragia sin elevar eventos tromboembólicos; aplicarlo después de tres horas se asocia con mayor riesgo de muerte. Igualmente crítico es reponer calcio intravenoso (cloruro o gluconato) de forma temprana porque el citrato de los hemoderivados quela el calcio y empeora coagulopatía e inotropismo.",
                            "El control de la tríada letal —hipotermia, acidosis y coagulopatía inducida por trauma— comienza en urgencias, no en terapia intensiva. Retira ropa húmeda, utiliza mantas térmicas de aire forzado, administra exclusivamente líquidos y hemoderivados calentados, monitoriza fibrinógeno (meta >150–200 mg/dL, aportando crioprecipitado si desciende) y solicita estudios viscoelásticos (TEG o ROTEM) si tu hospital cuenta con ellos para individualizar la hemostasia.",
                        ],
                    },
                    {
                        "titulo": "D, E y anexos esenciales de la evaluación primaria",
                        "rotulos": [
                            "D: déficit neurológico y pupilas",
                            "E: exposición y control térmico",
                            "Anexos de imagen y sondas",
                            "Decisión de traslado sin retraso",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-atls-abcde",
                            "Cierre de la evaluación primaria con exploración neurológica focalizada, exposición completa y anexos diagnósticos portátiles.",
                        ),
                        "puntos": [
                            "La evaluación D (déficit neurológico) determina de manera rápida el puntaje de la escala de coma de Glasgow (ocular, verbal y motora), el tamaño y reactividad pupilar, la simetría motora de las cuatro extremidades y una glucemia capilar inmediata para descartar hipoglucemia simuladora. Cualquier deterioro igual o mayor a dos puntos en Glasgow exige reevaluar oxigenación, perfusión y descartar hematoma intracraneal en expansión.",
                            "La letra E (exposición y control del ambiente) obliga a retirar por completo toda la ropa del paciente para inspeccionar axilas, pliegues, región inguinal, periné y espalda (mediante giro en bloque o maniobra de rollo controlado con alineación cervical), evitando pasar por alto heridas penetrantes ocultas por proyectil o arma blanca. Acto seguido, el paciente se cubre de inmediato con sábanas secas y manta térmica porque la hipotermia empeora drásticamente la coagulopatía.",
                            "Los anexos de la evaluación primaria no retrasan la reanimación y comprenden monitorización electrocardiográfica, oximetría, capnografía continua en todo intubado, gasometría arterial o venosa con lactato, radiografías portátiles de tórax y pelvis cuando el mecanismo lo amerita, eFAST a la cabecera, sonda vesical (solo tras descartar sangre en meato uretral, hematoma escrotal o próstata desplazada) y sonda gástrica (orogástrica si existe sospecha de fractura de base de cráneo).",
                            "Cuando el paciente requiere recursos quirúrgicos o neuroquirúrgicos de los que carece tu hospital, la decisión de traslado se coordina en cuanto se identifican las amenazas mayores, comunicando al centro receptor con el formato estructurado ATMIST o SBAR. Nunca pospongas la transferencia solicitando tomografías no resolutivas que no cambiarán el manejo inicial en el hospital emisor.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación rápida del choque hemorrágico ATLS (adulto ~70 kg)",
                    "columnas": [
                        "Clase ATLS",
                        "Pérdida volémica",
                        "Signos vitales y clínica",
                        "Conducta transfusional inicial",
                    ],
                    "filas": [
                        [
                            "Clase I",
                            "<=15 % (<=750 mL)",
                            "FC normal, PA normal, alerta",
                            "Monitoreo y cristaloides mínimos si requiere",
                        ],
                        [
                            "Clase II",
                            "15–30 % (750–1,500 mL)",
                            "FC 100–120, PA normal, pulso estrecho, ansiedad",
                            "Evaluar necesidad de sangre según tendencia y déficit de base",
                        ],
                        [
                            "Clase III",
                            "31–40 % (1,500–2,000 mL)",
                            "FC 120–140, PA disminuida, oliguria, confusión",
                            "Iniciar hemoderivados balanceados; considerar PTM",
                        ],
                        [
                            "Clase IV",
                            ">40 % (>2,000 mL)",
                            "FC >140, PA muy baja, piel fría/marmórea, letargo",
                            "PTM 1:1:1 inmediata, TXA, calcio y control quirúrgico urgente",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Colocar collarín cervical rígido en herida penetrante aislada de cuello sin déficit neurológico: oculta hematomas en expansión y compromete la vía aérea.",
                    "Confiar únicamente en una presión arterial 'normal' para descartar choque hemorrágico en adultos jóvenes o usuarios de betabloqueadores sin revisar lactato o déficit de base.",
                    "Administrar ácido tranexámico después de tres horas de ocurrido el trauma: pierde beneficio y aumenta la mortalidad por hemorragia tardía.",
                    "Enviar a tomografía a un paciente no respondedor o con deterioro hemodinámico en lugar de llevarlo directamente a control quirúrgico.",
                ],
                "perlas": [
                    "Un puntaje ABC >=2 o un índice de choque (FC/PAS) >=1 justifica activar el protocolo de transfusión masiva sin esperar el conteo de diez unidades.",
                    "La meta de calcio iónico durante transfusión masiva es >1.1 mmol/L; el citrato de los hemocomponentes precipita falla contráctil y coagulopatía silenciosa.",
                    "La hipotensión permisiva (PAS 80–90 mmHg) está contraindicada en traumatismo craneoencefálico moderado-grave donde se exige PAS >=100–110 mmHg.",
                    "En trauma grave con hipoperfusión extrema, reanima brevemente antes de inducir la intubación para evitar paro cardiaco por pérdida de tono simpático.",
                    "El eFAST, el lactato y el déficit de base detectan hemorragia oculta mucho antes que el descenso inicial de la hemoglobina o del hematocrito.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al Bloque 5 de Cirugía General R1: Trauma Inicial y Atención de Urgencias Quirúrgicas. Iniciamos con la base de toda reanimación quirúrgica: la evaluación primaria ATLS, el choque hemorrágico, la hipotensión permisiva y el protocolo de transfusión masiva.",
                "puentes": [
                    "Empecemos por la preparación previa y el giro moderno hacia xABCDE, donde detener la hemorragia exsanguinante externa corre antes o junto con la vía aérea.",
                    "Revisemos cómo asegurar en segundos la vía aérea definitiva, proteger la columna cervical sin estorbar la exploración y reconocer la hipoxia letal.",
                    "Ahora cuantifiquemos el choque hemorrágico con las clases I a IV, los cinco compartimientos ocultos y por qué el déficit de base supera a la presión aislada.",
                    "Hablemos de cuándo aplicar reanimación hipotensiva permisiva y en qué pacientes neurológicos está terminantemente prohibida.",
                    "Entremos de lleno al protocolo de transfusión masiva 1:1:1, al ácido tranexámico antes de tres horas y al control agresivo del calcio y la hipotermia.",
                    "Cerremos con el déficit neurológico, la exposición completa en bloque, los anexos diagnósticos y los criterios claros de traslado oportuno.",
                ],
                "cierre": "La disciplina en la evaluación primaria salva más vidas que cualquier maniobra heroica aislada: detén la exanguinación, asegura oxígeno y ventilación, activa sangre balanceada temprano y lleva al no respondedor al quirófano sin perder minutos en estudios innecesarios.",
            },
            "guias": [
                {
                    "nombre": "ACS Committee on Trauma — Advanced Trauma Life Support (ATLS) 11th Edition Overview",
                    "anio": 2025,
                    "url": "https://www.facs.org/quality-programs/trauma/education/advanced-trauma-life-support/",
                },
                {
                    "nombre": "The European guideline on management of major bleeding and coagulopathy following trauma: sixth edition (Rossaint et al., Crit Care)",
                    "anio": 2023,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/36855171/",
                },
                {
                    "nombre": "PROPPR Randomized Clinical Trial: 1:1:1 vs 1:1:2 Transfusion Ratios (Holcomb et al., JAMA)",
                    "anio": 2015,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/25647021/",
                },
                {
                    "nombre": "CRASH-2 Trial: Tranexamic Acid in Bleeding Trauma Patients (Lancet)",
                    "anio": 2010,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/20554319/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué representa la letra X antepuesta en la evaluación primaria xABCDE de ATLS?",
                    "Control inmediato de la hemorragia externa exsanguinante (presión directa, empaquetamiento hemostático o torniquete) antes o en paralelo con la vía aérea.",
                ),
                card(
                    "¿Cuáles son los cinco sitios anatómicos capaces de ocultar un choque hemorrágico letal en trauma?",
                    "Exterior (escena/ropa), cavidad torácica, cavidad peritoneal, retroperitoneo/pelvis y compartimientos de huesos largos como el fémur.",
                ),
                card(
                    "¿Qué variables bioquímicas detectan hipoperfusión oculta mejor que la presión arterial inicial en trauma joven?",
                    "El déficit de base arterial (<= -6 mmol/L) y el lactato sérico elevado (>2–4 mmol/L).",
                ),
                card(
                    "¿Cuál es la meta tensional de la reanimación hipotensiva permisiva y cuándo está contraindicada?",
                    "PAS de 80–90 mmHg (PAM 50–65 mmHg) hasta control quirúrgico; contraindicada en TCE moderado-grave o lesión medular (meta PAS >=100–110 mmHg).",
                ),
                card(
                    "¿Qué variables integran el puntaje ABC para activar el protocolo de transfusión masiva?",
                    "Mecanismo penetrante, PAS <=90 mmHg, FC >=120 lpm y eFAST positivo (1 punto cada una; >=2 activa PTM).",
                ),
                card(
                    "¿Qué relación de hemocomponentes demostró reducir muerte por exanguinación a 24 h en el ensayo PROPPR?",
                    "Proporción balanceada 1:1:1 de plasma fresco congelado, plaquetas y concentrados eritrocitarios.",
                ),
                card(
                    "¿Cuál es la dosis y ventana temporal exacta del ácido tranexámico (TXA) según el ensayo CRASH-2?",
                    "1 g IV en 10 minutos seguido de 1 g IV en infusión durante 8 horas, iniciado obligatoriamente dentro de las primeras 3 horas del trauma.",
                ),
                card(
                    "¿Por qué se administra calcio intravenoso de manera rutinaria en el protocolo de transfusión masiva?",
                    "Porque el citrato usado como anticoagulante en los hemocomponentes quela el calcio sérico, causando hipocalcemia, coagulopatía y depresión miocárdica.",
                ),
                card(
                    "¿Qué tres componentes integran la tríada letal en el paciente politraumatizado grave?",
                    "Hipotermia, acidosis metabólica y coagulopatía inducida por trauma (empeoradas por el exceso de cristaloides fríos).",
                ),
                card(
                    "¿Qué valor de índice de choque (FC/PAS) alerta sobre transfusión masiva temprana en urgencias?",
                    "Un índice de choque mayor o igual a 0.9–1.0 identifica inestabilidad oculta y alta probabilidad de requerir hemoderivados.",
                ),
                card(
                    "¿Qué hallazgos obligan a evitar la sonda vesical uretral en un traumatismo pélvico hasta hacer uretrografía retrógrada?",
                    "Sangre en el meato uretral, hematoma escrotal o perineal significativo o sospecha clínica de lesión uretral anterior/posterior.",
                ),
                card(
                    "¿Cuál es la conducta inmediata ante un paciente politraumatizado catalogado como no respondedor al reto inicial de volumen?",
                    "Detener la infusión pasiva de cristaloides, activar PTM y trasladar de inmediato a quirófano o angiografía para control mecánico de hemorragia.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 24 años sufre herida por arma de fuego en muslo derecho con sangrado arterial pulsátil brillante en la sala de choque. A su ingreso tiene Glasgow 13 y respiración ruidosa. De acuerdo con el enfoque xABCDE de ATLS, ¿cuál es la acción inmediata más prioritaria?",
                    [
                        "Colocar torniquete arterial proximal o control directo inmediato de la exanguinación en paralelo con la apertura de la vía aérea",
                        "Solicitar radiografía de fémur y pelvis antes de manipular la extremidad",
                        "Canalizar un catéter venoso central subclavio para medir presión venosa central",
                        "Realizar tomografía craneal urgente por la alteración del estado de alerta",
                    ],
                    0,
                    "La hemorragia externa exsanguinante causa colapso fatal en minutos; xABCDE exige controlarla inmediatamente (en paralelo con vía aérea si hay equipo).",
                ),
                preg(
                    "Ingresa un joven de 22 años tras accidente en motocicleta con FC 118 lpm, PA 108/78 mmHg, ansiedad marcada y piel fría. ¿Qué clase de choque hemorrágico ATLS representa de forma más probable?",
                    [
                        "Clase I (pérdida <15 %)",
                        "Clase II (pérdida de 15 a 30 %)",
                        "Clase III (pérdida de 31 a 40 %)",
                        "Clase IV (pérdida >40 %)",
                    ],
                    1,
                    "El choque clase II presenta taquicardia, presión arterial sistólica conservada con presión de pulso estrecha (diastólica elevada) y ansiedad.",
                ),
                preg(
                    "Un paciente de 35 años recibe herida penetrante en tórax inferior y abdomen superior; llega con PA 84/52 mmHg, FC 128 lpm, eFAST positivo y Glasgow de 15 sin TCE. ¿Cuál es la meta tensional recomendada hasta lograr control quirúrgico?",
                    [
                        "PAS de 140–150 mmHg mediante tres litros de solución salina rápida",
                        "PAS de 80–90 mmHg (reanimación hipotensiva permisiva) con hemoderivados balanceados",
                        "PAM menor de 35 mmHg suspendiendo todo acceso vascular",
                        "No existen metas tensionales hasta obtener el hematocrito de laboratorio",
                    ],
                    1,
                    "En hemorragia penetrante activa sin traumatismo craneoencefálico, la hipotensión permisiva (PAS 80–90 mmHg) evita desprender el coágulo inicial y reduce la mortalidad.",
                ),
                preg(
                    "Un hombre de 40 años sufre colisión frontal grave con traumatismo craneoencefálico (Glasgow 6) y fractura de fémur con sangrado activo. ¿Por qué NO debes aplicar hipotensión permisiva en este paciente?",
                    [
                        "Porque los opioides solo funcionan con presión arterial alta",
                        "Porque la hipotensión reduce la presión de perfusión cerebral y agrava la lesión cerebral secundaria",
                        "Porque el torniquete femoral pierde eficacia con presión baja",
                        "Porque el ácido tranexámico solo actúa con PAS >140 mmHg",
                    ],
                    1,
                    "El TCE moderado o grave constituye una contraindicación absoluta para la hipotensión permisiva; se recomienda mantener PAS >=100–110 mmHg.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes cumple criterio formal del puntaje ABC (>=2) para activar de forma inmediata el protocolo de transfusión masiva?",
                    [
                        "Trauma cerrado, PAS 122 mmHg, FC 88 lpm y eFAST negativo",
                        "Herida por arma de fuego en abdomen, PAS 86 mmHg, FC 126 lpm y eFAST positivo",
                        "Esguince de tobillo con PAS 110 mmHg y FC 104 lpm por dolor",
                        "Herida superficial en antebrazo, PAS 130 mmHg, FC 90 lpm y eFAST negativo",
                    ],
                    1,
                    "Reúne los 4 criterios del puntaje ABC (mecanismo penetrante, PAS <=90, FC >=120 y eFAST positivo), prediciendo alta necesidad de transfusión masiva.",
                ),
                preg(
                    "En el ensayo CRASH-2, ¿en qué circunstancia la administración de ácido tranexámico se asoció con un incremento paradójico en la mortalidad por hemorragia?",
                    [
                        "Cuando se administra dentro de la primera hora del accidente",
                        "Cuando se combina con transfusión de plasma fresco congelado",
                        "Cuando se inicia más de 3 horas después de ocurrido el trauma",
                        "Cuando se administra en infusión de 8 horas tras el bolo inicial",
                    ],
                    2,
                    "El TXA reduce la mortalidad cuando se da en <3 horas (máximo beneficio en <1 hora), pero administrarlo después de 3 horas aumenta la mortalidad hemorrágica.",
                ),
                preg(
                    "Durante una reanimación con ocho unidades de concentrados eritrocitarios y plasma, el paciente desarrolla hipotensión refractaria y coagulopatía difusa. ¿Qué trastorno electrolítico secundario al conservador de los hemocomponentes debes buscar y corregir de inmediato?",
                    [
                        "Hipermagnesemia grave por bicarbonato",
                        "Hipocalcemia aguda por quelación con citrato",
                        "Hiponatremia dilucional por albúmina",
                        "Hipercloremia por dextrosa al 5 %",
                    ],
                    1,
                    "El citrato contenido en los productos sanguíneos quela el calcio iónico, causando hipotensión por disfunción miocárdica y agravando la coagulopatía.",
                ),
                preg(
                    "Al realizar el anexo E (exposición) en un paciente inconsciente por atropellamiento, ¿cuál es el error técnico más peligroso para la hemostasia?",
                    [
                        "Girar en bloque al paciente manteniendo alineación cervical para revisar el dorso",
                        "Dejar al paciente desnudo en una sala fría con sábanas húmedas sin control térmico activo",
                        "Cortar la ropa siguiendo las costuras para evitar movilizar fracturas",
                        "Revisar pliegues axilares e inguinales en busca de heridas ocultas",
                    ],
                    1,
                    "La exposición sin recalentamiento inmediato induce hipotermia grave, componente clave de la tríada letal que inhibe enzimas de la coagulación y plaquetas.",
                ),
            ],
            "caso": {
                "titulo": "Choque hemorrágico por herida penetrante en sala de choque",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa un varón de 28 años con herida por proyectil de arma de fuego en flanco izquierdo y sangrado venoso activo en muslo proximal izquierdo. Está diaforético, ansioso, Glasgow 14, PA 78/46 mmHg, FC 136 lpm, FR 28 rpm, SpO2 94 %. Ya tiene dos vías 14G. ¿Qué ordenas primero?",
                        "opciones": [
                            {
                                "t": "Control directo/torniquete en muslo, oxígeno alto flujo, eFAST inmediato, activar PTM 1:1:1 y TXA 1 g IV (<3 h)",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Correcto. Priorizas exanguinación externa, oxigenación, diagnóstico rápido del compartimiento abdominal y reanimación hemostática balanceada temprana.",
                            },
                            {
                                "t": "Infundir 3 L de solución salina fría y trasladar al tomógrafo para mapear el trayecto del proyectil",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: los cristaloides excesivos desencadenan la tríada letal y un paciente en choque clase III-IV jamás debe entrar al tomógrafo.",
                            },
                            {
                                "t": "Colocar sonda vesical y realizar radiografía lumbar antes de activar el banco de sangre",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. Esos estudios retrasan el control de la exanguinación y la activación del protocolo de transfusión masiva.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El torniquete detuvo el sangrado del muslo (hora anotada). El eFAST muestra abundante líquido libre en espacio de Morrison y Douglas. Tras el primer paquete 1:1:1 tibio, la PA sube transitoriamente a 90/56 mmHg y vuelve a bajar a 76/48 mmHg con FC 134 lpm. ¿Cuál es la decisión quirúrgica correcta?",
                        "opciones": [
                            {
                                "t": "Catalogarlo como no respondedor/transitorio y subir de inmediato a laparotomía exploradora con PTM en curso y control térmico",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente juicio quirúrgico. Un paciente con eFAST positivo y caída recurrente requiere control anatómico en quirófano sin demoras.",
                            },
                            {
                                "t": "Administrar un tercer litro de Ringer lactato y observar durante dos horas en urgencias",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto. Posponer la cirugía en sangrado intraabdominal activo no controlado provoca colapso cardiovascular irreversible.",
                            },
                            {
                                "t": "Suspender el protocolo de transfusión masiva hasta confirmar hemoglobina menor de 7 g/dL",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Peligroso. En hemorragia aguda masiva la hemoglobina inicial puede lucir falsamente normal antes de la hemodilución.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Ya en quirófano y tras controlar el sangrado abdominal, el anestesiólogo reporta calcio iónico de 0.86 mmol/L, pH 7.18 y temperatura de 34.4 °C. ¿Qué medidas corrigen la tríada letal en este momento?",
                        "opciones": [
                            {
                                "t": "Administrar cloruro/gluconato de calcio IV, recalentar activamente (mantas térmicas y fluidos tibios) y continuar hemostasia guiada",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Impecable. Revertir hipocalcemia, hipotermia y acidosis detiene la coagulopatía inducida por trauma y mejora la sobrevida.",
                            },
                            {
                                "t": "Retirar las mantas térmicas para evitar fiebre y detener toda transfusión de plasma",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto. La hipotermia agrava directamente la disfunción plaquetaria y enzimática de la coagulación.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Aplicaste la secuencia xABCDE, controlaste la hemorragia externa, activaste el protocolo de transfusión masiva con ácido tranexámico, identificaste al no respondedor y corregiste la tríada letal junto al equipo quirúrgico.",
                    },
                },
            },
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b5-trauma-toracico-pleural",
            "titulo": "Trauma torácico básico y drenaje pleural",
            "anio": "R1",
            "bloque": 5,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Manejo de urgencia del neumotórax a tensión y abierto, hemotórax masivo, taponamiento cardiaco, tórax inestable y técnica paso a paso de sonda endopleural.",
            "minutos": 20,
            "preguntaInicial": "Un paciente llega con herida por arma blanca en 5.º espacio intercostal derecho, PA 70/40 mmHg, ingurgitación yugular, tráquea desviada a la izquierda y ausencia de murmullo vesicular derecho: ¿qué procedimiento realizas en los próximos 30 segundos antes de pedir una radiografía?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Aproximadamente una de cada cuatro muertes evitables por trauma se origina en el tórax, pero la gran mayoría de las lesiones torácicas agudas —más del 85 %— se resuelve con maniobras salvadoras simples que no exigen una toracotomía mayor: asegurar la vía aérea, descomprimir el espacio pleural y colocar una sonda endopleural bien posicionada. Como residente de primer año debes distinguir de inmediato los diagnósticos clínicos que jamás esperan una radiografía, diferenciar con precisión las causas de choque obstructivo y hemorrágico intratorácico, instaurar analgesia eficaz en la fractura costal múltiple y dominar cada paso anatómico y de seguridad de la toracostomía cerrada con tubo.",
                "secciones": [
                    {
                        "titulo": "Panorama clínico y las seis amenazas torácicas letales de la evaluación primaria",
                        "rotulos": [
                            "Mortalidad prevenible sin toracotomía",
                            "Los seis letales de ATLS",
                            "Signos físicos diferenciadores",
                            "Diagnóstico clínico antes que imagen",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-trauma-torax",
                            "Mapa diagnóstico y terapéutico de las principales emergencias torácicas y técnica de drenaje pleural en el triángulo de seguridad.",
                        ),
                        "puntos": [
                            "El trauma torácico produce muerte rápida por tres mecanismos fisiopatológicos interrelacionados: hipoxia tisular grave, hipovolemia por hemorragia masiva e impedimento mecánico del llenado cardiaco. Por fortuna, el cirujano general resuelve entre 85 y 90 % de los casos en el área de choque mediante control de vía aérea, oxigenación, descompresión pleural y reanimación hemostática oportuna.",
                            "La evaluación primaria debe descartar sistemáticamente las seis lesiones torácicas inmediatamente letales definidas en ATLS: obstrucción de vía aérea, neumotórax a tensión, neumotórax abierto, hemotórax masivo, taponamiento cardiaco y lesión del árbol traqueobronquial. Todas comparten disnea o choque, pero su tratamiento específico difiere y equivocar el orden agrava la fisiología.",
                            "En el examen físico rápido bastan cuatro maniobras dirigidas: inspeccionar simetría y heridas soplantes, palpar crepitación subcutánea o tráquea desviada, percutir comparativamente (hiperresonancia en neumotórax frente a matidez en hemotórax) y auscultar el murmullo vesicular en ambos ápices y bases, complementando de inmediato con ultrasonido pulmonar y subxifoideo.",
                            "La regla de oro del trauma torácico inestable es que las amenazas letales se diagnostican clínicamente o con eFAST en segundos y se tratan antes de solicitar radiografías convencionales. Una radiografía portátil tiene gran valor después de estabilizar o para confirmar la posición de la sonda pleural, pero nunca debe retrasar la descompresión de un hemitórax a tensión.",
                        ],
                    },
                    {
                        "titulo": "Neumotórax a tensión y neumotórax abierto: descompresión y cierre valvulado",
                        "rotulos": [
                            "Fisiopatología de válvula unidireccional",
                            "Sitio anatómico actualizado de descompresión",
                            "Neumotórax abierto (>2/3 tráquea)",
                            "Conversión a sonda endopleural",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-rcp-posparo",
                            "Prioridades de ventilación, oxigenación y reversión inmediata de causas obstructivas durante el colapso cardiorrespiratorio.",
                        ),
                        "puntos": [
                            "El neumotórax a tensión ocurre cuando el aire penetra al espacio pleural por un mecanismo valvular unidireccional sin poder salir, colapsando el pulmón ipsilateral, desplazando el mediastino hacia el lado opuesto y torciendo las venas cavas hasta anular el retorno venoso. El paciente desarrolla disnea extrema, taquicardia, hipotensión, venas del cuello distendidas y ausencia unilateral de murmullo vesicular; la desviación traqueal es un signo tardío.",
                            "El tratamiento es la descompresión inmediata sin esperar imagen. ATLS 10.ª y 11.ª edición recomiendan realizarla en adultos preferentemente en el quinto espacio intercostal justo anterior a la línea axilar media (donde la pared torácica es más delgada que en el segundo espacio medio-clavicular) mediante catéter angiocatéter grueso y largo o descompresión digital directa con bisturí y dedo en pacientes muy graves o en ventilación mecánica.",
                            "El neumotórax abierto (herida torácica soplante) altera la ventilación cuando el diámetro del defecto parietal supera aproximadamente dos tercios del diámetro traqueal, haciendo que el aire siga la vía de menor resistencia por la pared en lugar de entrar por la tráquea. El manejo inmediato en urgencias consiste en aplicar un apósito oclusivo estéril fijado en tres lados (o un sello comercial valvulado) que permite escapar el aire en espiración pero bloquea su entrada en inspiración.",
                            "Tanto la descompresión con aguja como el parche de tres lados constituyen medidas temporales salvadoras, jamás definitivas. Acto seguido debe colocarse una sonda endopleural en un sitio distinto a la herida traumática para reexpandir el pulmón, vigilando cuidadosamente que el apósito no se convierta inadvertidamente en un cierre hermético de cuatro lados que desencadene un neumotórax a tensión secundario.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el manejo prehospitalario de un herido por escopeta en tórax derecho se colocó cinta adhesiva cerrando los cuatro bordes de un plástico sobre la herida. El paciente llega agitadísimo, hipotenso y con venas yugulares pletóricas. ¿Cuál es la primera maniobra de rescate en los primeros cinco segundos?",
                            "respuesta": "Retirar o despegar de inmediato un lado del apósito oclusivo para liberar la presión intrapleural acumulada (convirtiendo el neumotórax a tensión iatrogénico en abierto), administrar oxígeno y preparar la colocación urgente de una sonda endopleural en un sitio independiente.",
                        },
                    },
                    {
                        "titulo": "Hemotórax masivo y criterios claros de toracotomía de urgencia",
                        "rotulos": [
                            "Definición cuantitativa de gravedad",
                            "Diferenciación con choque obstructivo",
                            "Reanimación y calibre de sonda",
                            "Cuándo indicar toracotomía urgente",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Evaluación ultrasonográfica pulmonar y pleural a la cabecera para diferenciar hemotórax, neumotórax y derrame pericárdico.",
                        ),
                        "puntos": [
                            "El hemotórax masivo se define por la acumulación rápida de más de 1,500 mL de sangre en una cavidad pleural o por la pérdida de al menos un tercio de la volemia total del paciente. A diferencia del neumotórax a tensión, combina matidez a la percusión con ruidos respiratorios abolidos y choque hipovolémico; las venas del cuello suelen estar colapsadas salvo que coexista taponamiento cardiaco o compresión mediastinal masiva.",
                            "El manejo inicial simultáneo exige dos accesos venosos gruesos, activación temprana de hemoderivados balanceados (nunca inundar con cristaloides) y colocación de una sonda endopleural gruesa (28 a 32 Fr) en el quinto espacio intercostal anterior a la línea axilar media. Aunque estudios recientes muestran drenaje eficaz con sondas 28–32 Fr frente a 36–40 Fr con menos dolor, no debe utilizarse catéter pig-tail delgado en choque hemorrágico agudo.",
                            "La decisión de toracotomía exploradora de urgencia se apoya en criterios clásicos dinámicos: drenaje inmediato igual o mayor a 1,500 mL al insertar la sonda, gasto continuo mayor de 200 mL por hora durante dos a cuatro horas consecutivas, necesidad persistente de transfusión para mantener estabilidad hemodinámica o deterioro clínico tras sospecha de lesión de grandes vasos, tráquea o esófago.",
                            "Jamás pinces una sonda endopleural que está drenando sangre activa con la falsa esperanza de 'taponar' el sangrado; eso solo precipita colapso pulmonar y desviación mediastinal mortal. En pacientes estables cuyo hemotórax residual persiste visible en la tomografía tras las primeras 48 a 72 horas (hemotórax retenido >300–500 mL), las guías EAST favorecen la toracoscopía asistida por video (VATS) temprana para evacuar coágulos y prevenir empiema o fibrotórax.",
                        ],
                    },
                    {
                        "titulo": "Taponamiento cardiaco agudo y lesiones de la caja torácica",
                        "rotulos": [
                            "Caja torácica de riesgo y tríada de Beck",
                            "Papel decisivo del eFAST subxifoideo",
                            "Pericardiocentesis vs cirugía definitiva",
                            "Lesión traqueobronquial y diafragmática",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-trauma-torax",
                            "Abordaje diagnóstico del taponamiento cardiaco traumático mediante clínica, ultrasonido subxifoideo y descompresión quirúrgica.",
                        ),
                        "puntos": [
                            "Toda herida penetrante ubicada en la 'caja cardiaca' (delimitada superiormente por las clavículas, inferiormente por el reborde costal y lateralmente por las líneas medioclaviculares) obliga a sospechar lesión miocárdica o de grandes vasos hasta demostrar lo contrario. Debido a la rigidez del pericardio fibroso, apenas 100 a 150 mL de sangre bastan para igualar las presiones diastólicas y producir choque obstructivo mortal.",
                            "La tríada clásica de Beck —hipotensión arterial, distensión venosa yugular y ruidos cardiacos velados— está presente de forma completa en menos del 40 % de los pacientes con taponamiento traumático, especialmente si coexiste hipovolemia o el ruido de la sala de choque impide auscultar. El pulso paradójico (caída >10 mmHg en inspiración) y la actividad eléctrica sin pulso en herida precordial refuerzan la sospecha clínica inmediata.",
                            "El ultrasonido eFAST mediante ventana subxifoidea o paraesternal ofrece alta sensibilidad y rapidez para confirmar derrame pericárdico y colapso diastólico de cavidades derechas. El tratamiento definitivo del taponamiento traumático siempre es quirúrgico (toracotomía anterolateral izquierda o esternotomía media con cardiorrafia); la pericardiocentesis subxifoidea guiada se reserva exclusivamente como puente temporal desesperado cuando no existe cirujano ni quirófano disponible.",
                            "Otras lesiones letales ocultas incluyen la rotura traqueobronquial (sospechada ante enfisema subcutáneo masivo, hemoptisis y fuga aérea enorme continua que impide reexpandir el pulmón tras dos sondas pleurales) y la lesión aórtica cerrada (mecanismo de desaceleración brusca con mediastino ensanchado en radiografía, confirmada por angio-TC en paciente estable y reparada preferentemente mediante TEVAR).",
                        ],
                    },
                    {
                        "titulo": "Tórax inestable, contusión pulmonar y analgesia multimodal moderna",
                        "rotulos": [
                            "Definición de tórax inestable",
                            "Contusión pulmonar como amenaza real",
                            "Analgesia regional multimodal",
                            "Prohibición de vendaje compresivo",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-trauma-torax",
                            "Fisiopatología del segmento costal paradójico y pilares modernos del manejo conservador frente a ventilación mecánica selectiva.",
                        ),
                        "puntos": [
                            "El tórax inestable (volet costal) ocurre cuando existen dos o más fracturas en al menos dos o tres costillas consecutivas, generando un segmento libre de la pared que se mueve de forma paradójica: se hunde en inspiración por presión negativa y sobresale en espiración. Este signo suele pasar inadvertido inicialmente en pacientes obesos o cuando se oculta bajo espasmo muscular intenso.",
                            "El principal determinante de hipoxemia grave y mortalidad no es el movimiento paradójico mecánico en sí, sino la contusión pulmonar subyacente causada por energía de alta velocidad. En las primeras 24 a 48 horas se desarrolla edema alveolar, hemorragia intersticial y cortocircuito intrapulmonar; por ello, sobrecargar al paciente con líquidos cristaloides empeora drásticamente la insuficiencia respiratoria.",
                            "El manejo moderno de elección combina oxigenación titulada, restricción razonable de líquidos para evitar sobrecarga alveolar, higiene bronquial agresiva y analgesia multimodal temprana —combinando paracetamol, AINEs selectivos si función renal normal y bloqueos regionales (analgesia epidural torácica, bloqueo paravertebral o del plano del erector espinal) recomendados por las guías EAST— para permitir inspiraciones profundas y evitar atelectasia y neumonía.",
                            "Jamás apliques vendajes circulares ni sacos de arena sobre el tórax inestable porque reducen aún más la capacidad residual funcional e inducen hipoventilación e infección pulmonar. La intubación orotraqueal y ventilación con presión positiva se reservan para insuficiencia respiratoria clínica o fatiga; en casos seleccionados con desplazamiento severo o imposibilidad de destete, se evalúa la fijación quirúrgica de fracturas costales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 62 años sufre caída lateral con fracturas en cuatro costillas izquierdas en dos trazos (tórax inestable) y leve contusión pulmonar. Está alerta, con dolor 9/10, FR 28 rpm, respiración superficial y SpO2 92 % con oxígeno nasal. ¿Cuál es la intervención prioritaria más efectiva para evitar su intubación?",
                            "respuesta": "Instaurar analgesia multimodal temprana con bloqueo regional torácico (epidural, paravertebral o erector espinal) más fisioterapia respiratoria y aporte cuidadoso de líquidos sin sobrecarga, vigilando estrechamente gasometría y trabajo ventilatorio.",
                        },
                    },
                    {
                        "titulo": "Técnica paso a paso de toracostomía cerrada con sonda endopleural",
                        "rotulos": [
                            "Triángulo de seguridad anatómico",
                            "Preparación, anestesia e incisión",
                            "Disección roma y barrido digital",
                            "Fijación, sello de agua y control",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-trauma-torax",
                            "Pasos críticos y puntos de seguridad anatómica durante la inserción abierta de sonda endopleural.",
                        ),
                        "puntos": [
                            "El sitio anatómico estándar es el triángulo de seguridad, delimitado anteriormente por el borde lateral del pectoral mayor, posteriormente por el borde anterior del dorsal ancho e inferiormente por una línea horizontal a nivel de la tetilla o el quinto espacio intercostal (aproximadamente línea axilar anterior a media). Insertar demasiado bajo perfora el diafragma y lesiona hígado o bazo.",
                            "Tras asepsia amplia, campos estériles y profilaxis antibiótica de dosis única según protocolo institucional en trauma penetrante, se infiltra anestesia local generosamente en piel, tejido subcutáneo, periostio costal y pleura parietal (cuando el paciente está consciente). Se practica una incisión de 2 a 3 cm paralela al borde superior de la costilla inferior para proteger el paquete neurovascular intercostal alojado en el surco subcostal superior.",
                            "Con una pinza hemostática curva (Kelly) se diseca de forma roma cruzando músculos intercostales hasta perforar la pleura parietal (se percibe un chasquido característico y salida de aire o sangre). Nunca utilices el trocar metálico puntiagudo para puncionar a ciegas por el altísimo riesgo de laceración pulmonar, cardiaca o diafragmática. Introduce siempre tu dedo índice enguantado y barre 360 grados para confirmar entrada libre al espacio pleural y despejar adherencias.",
                            "Con la sonda sujeta en la punta de la pinza (dirigida hacia arriba y atrás en neumotórax, o posterior y basal en hemotórax), avanza hasta que todos los orificios laterales queden dentro de la cavidad pleural; verifica que el último orificio fenestrado no quede en el tejido subcutáneo. Conecta a sistema cerrado con sello de agua, confirma oscilación respiratoria y condensación, fija firmemente con seda gruesa 0 o 1 mediante sutura en bolsa de tabaco o punto en U, cubre con apósito estéril y solicita radiografía portátil de control.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diagnóstico diferencial rápido de las emergencias torácicas mayores",
                    "columnas": [
                        "Patología",
                        "Percusión y murmullo",
                        "Yugulares / choque",
                        "Acción inmediata R1",
                    ],
                    "filas": [
                        [
                            "Neumotórax a tensión",
                            "Hiperresonancia / abolido",
                            "Distendidas / obstructivo",
                            "Descompresión 5.º EIC inmediata + sonda pleural",
                        ],
                        [
                            "Neumotórax abierto",
                            "Herida soplante / disminuido",
                            "Variables / hipoxia",
                            "Apósito valvulado 3 lados + sonda distante",
                        ],
                        [
                            "Hemotórax masivo",
                            "Matidez / abolido",
                            "Colapsadas / hipovolémico",
                            "Sangre balanceada + sonda 28–32 Fr; evaluar toracotomía",
                        ],
                        [
                            "Taponamiento cardiaco",
                            "Normal / murmullo presente",
                            "Distendidas / obstructivo",
                            "eFAST subxifoideo + toracotomía/cardiorrafia urgente",
                        ],
                        [
                            "Tórax inestable",
                            "Movimiento paradójico / estertores",
                            "Normal o hipoxia progresiva",
                            "Analgesia regional multimodal + líquidos conservadores",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Esperar radiografía portátil de tórax antes de descomprimir un neumotórax a tensión clínico con hipotensión.",
                    "Usar el trocar metálico rígido para insertar la sonda endopleural: riesgo inaceptable de perforar miocardio, pulmón o hígado.",
                    "Pinzar una sonda endopleural ante un hemotórax masivo para 'detener' la hemorragia o cerrar los cuatro lados de una herida soplante.",
                    "Colocar la sonda por debajo del quinto espacio intercostal en pacientes con diafragma elevado por embarazo o distensión abdominal.",
                ],
                "perlas": [
                    "El 85–90 % de los traumas torácicos agudos se estabiliza sin toracotomía mayor mediante vía aérea, oxígeno y sonda endopleural correcta.",
                    "Diseca siempre sobre el borde superior de la costilla inferior para proteger vena, arteria y nervio intercostales.",
                    "El barrido digital de 360 grados antes de introducir el tubo es obligatorio para confirmar cavidad pleural libre y descartar vísceras abdominales.",
                    "Criterios de toracotomía en hemotórax: >=1,500 mL inicial o >=200 mL/h durante 2–4 horas con deterioro o transfusión continua.",
                    "La fuga aérea masiva persistente sin reexpansión pulmonar tras sonda bien colocada obliga a sospechar lesión traqueobronquial mayor.",
                ],
            },
            "guion": {
                "entrada": "Continuamos el bloque de trauma con una región anatómica donde las decisiones en treinta segundos definen la vida del paciente: el trauma torácico básico y la colocación segura de la sonda endopleural.",
                "puentes": [
                    "Primero revisemos las seis amenazas letales que ATLS exige descartar en la evaluación primaria y por qué el diagnóstico clínico manda sobre la radiografía.",
                    "Pasemos al neumotórax a tensión y al neumotórax abierto, con el sitio anatómico actualizado de descompresión y el parche valvulado de tres lados.",
                    "Ahora diferenciemos el hemotórax masivo, el calibre ideal de la sonda pleural y los umbrales exactos para considerar toracotomía de urgencia.",
                    "Revisemos la caja cardiaca, la tríada de Beck, el valor del eFAST subxifoideo y cuándo la pericardiocentesis es solo un puente temporal.",
                    "Analicemos el tórax inestable y por qué tratar la contusión pulmonar con analgesia multimodal supera a cualquier vendaje compresivo.",
                    "Por último, recorramos paso a paso la técnica quirúrgica de la toracostomía cerrada en el triángulo de seguridad para evitar complicaciones graves.",
                ],
                "cierre": "Graba tres reglas de oro del tórax en tu memoria de guardia: nunca esperes una placa para descomprimir tensión, nunca uses el trocar a ciegas para meter un tubo y recuerda que la sonda pleural resuelve casi nueve de cada diez traumas torácicos graves.",
            },
            "guias": [
                {
                    "nombre": "ACS Committee on Trauma — ATLS 11th Edition (Thoracic Trauma & Needle Decompression)",
                    "anio": 2025,
                    "url": "https://www.facs.org/quality-programs/trauma/education/advanced-trauma-life-support/",
                },
                {
                    "nombre": "EAST Practice Management Guidelines — Thoracic Trauma & Hemothorax",
                    "anio": 2023,
                    "url": "https://www.east.org/education-resources/practice-management-guidelines",
                },
                {
                    "nombre": "Pain Management for Blunt Thoracic Trauma: EAST & Trauma Anesthesiology Society Joint Guideline",
                    "anio": 2016,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/27603727/",
                },
                {
                    "nombre": "Management of Retained Hemothorax and Empyema: EAST Guidelines Update",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/35147560/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Cuál es el sitio anatómico preferido por ATLS 10.ª/11.ª ed. para descompresión con aguja del neumotórax a tensión en adultos?",
                    "Quinto espacio intercostal justo anterior a la línea axilar media (pared más delgada y menor tasa de falla que el 2.º espacio medioclavicular).",
                ),
                card(
                    "¿A partir de qué tamaño una herida torácica abierta se vuelve soplante e impide una ventilación efectiva?",
                    "Cuando el defecto parietal supera aproximadamente dos tercios del diámetro de la tráquea.",
                ),
                card(
                    "¿Cómo se coloca correctamente un apósito temporal en el neumotórax abierto?",
                    "Apósito oclusivo estéril fijado únicamente en tres lados (o válvula comercial) para dejar salir aire al espirar y bloquear su entrada al inspirar.",
                ),
                card(
                    "¿Cuáles son los criterios clásicos de hemotórax masivo que orientan a toracotomía urgente?",
                    "Drenaje inicial >=1,500 mL de sangre al colocar la sonda o gasto continuo >=200 mL/h durante 2 a 4 horas consecutivas.",
                ),
                card(
                    "¿Qué calibre de sonda endopleural se recomienda actualmente para drenar un hemotórax traumático agudo?",
                    "Sonda de 28 a 32 Fr (eficaz y menos dolorosa que calibres 36–40 Fr; evitar catéteres delgados en choque agudo).",
                ),
                card(
                    "¿Qué tres signos componen la tríada de Beck del taponamiento cardiaco agudo?",
                    "Hipotensión arterial, ingurgitación venosa yugular y ruidos cardiacos velados o apagados (completa en <40 % de casos traumáticos).",
                ),
                card(
                    "¿Cuál es el tratamiento definitivo del taponamiento cardiaco secundario a herida penetrante precordial?",
                    "Descompresión quirúrgica inmediata (toracotomía anterolateral izquierda o esternotomía media) y cardiorrafia; pericardiocentesis solo como puente extremo.",
                ),
                card(
                    "¿Qué límites anatómicos definen el triángulo de seguridad para insertar una sonda endopleural?",
                    "Borde lateral del pectoral mayor (anterior), borde anterior del dorsal ancho (posterior) y línea horizontal del 5.º espacio intercostal / tetilla (inferior).",
                ),
                card(
                    "¿Sobre qué borde costal se realiza la disección roma al colocar una sonda pleural y por qué?",
                    "Sobre el borde superior de la costilla inferior para evitar lesionar el paquete neurovascular intercostal ubicado en el surco subcostal superior.",
                ),
                card(
                    "¿Qué es la maniobra de seguridad obligatoria antes de deslizar la sonda endopleural dentro del tórax?",
                    "Barrido digital de 360 grados con el dedo índice para confirmar ingreso libre a la cavidad pleural y descartar adherencias o vísceras abdominales.",
                ),
                card(
                    "¿Cuál es la causa real de la hipoxemia progresiva y la mortalidad en el tórax inestable (volet costal)?",
                    "La contusión pulmonar subyacente con edema alveolar y cortocircuito intrapulmonar, agravada por dolor y sobrecarga de líquidos.",
                ),
                card(
                    "¿Cuándo debe sospecharse rotura mayor del árbol traqueobronquial tras trauma torácico?",
                    "Enfisema subcutáneo masivo, hemoptisis y fuga aérea persistente de alto débito sin reexpansión pulmonar pese a sonda pleural bien colocada.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 29 años sufre herida por arma blanca en hemitórax derecho. Llega con disnea extrema, PA 68/40 mmHg, FC 138 lpm, venas yugulares distendidas, hiperresonancia y ausencia total de murmullo vesicular derecho. ¿Cuál es la conducta inmediata?",
                    [
                        "Solicitar radiografía portátil de tórax para confirmar el grado de colapso",
                        "Realizar descompresión pleural inmediata en 5.º espacio intercostal derecho anterior a la línea axilar media sin esperar imagen",
                        "Indicar pericardiocentesis subxifoidea guiada por anatomía",
                        "Colocar vendaje compresivo circunferencial en ambos hemitórax",
                    ],
                    1,
                    "El neumotórax a tensión es un diagnóstico clínico que produce choque obstructivo letal y exige descompresión inmediata antes de cualquier radiografía.",
                ),
                preg(
                    "Tras herida penetrante en hemitórax izquierdo se coloca una sonda endopleural de 32 Fr y se evacúan de inmediato 1,750 mL de sangre oscura; el paciente persiste con PA 82/50 mmHg pese a transfusión de hemoderivados. ¿Cuál es la decisión quirúrgica correcta?",
                    [
                        "Pinzar la sonda durante 30 minutos para generar efecto tamponade hemostático",
                        "Retirar la sonda y solicitar tomografía simple de tórax",
                        "Mantener sonda abierta, activar PTM y preparar toracotomía exploradora de urgencia",
                        "Cambiar a un catéter pig-tail 8 Fr para disminuir el dolor",
                    ],
                    2,
                    "Un drenaje inmediato >=1,500 mL con inestabilidad persistente define hemotórax masivo quirúrgico; jamás debe pinzarse la sonda.",
                ),
                preg(
                    "Un paciente recibe una herida de 4 cm en la pared anterior derecha del tórax que burbujea con cada respiración. ¿Cuál es el manejo inicial correcto antes de colocar la sonda endopleural?",
                    [
                        "Suturar la herida herméticamente en sala de choque sin drenaje pleural",
                        "Aplicar un apósito oclusivo estéril fijado en tres lados (o sello valvulado) y colocar sonda pleural en un sitio distante",
                        "Empaquetar la cavidad pleural con gasas secas y no colocar sonda",
                        "Esperar gasometría arterial para decidir si requiere intervención",
                    ],
                    1,
                    "El apósito de tres lados evita convertir la herida soplante en neumotórax a tensión, y el tratamiento definitivo es la sonda pleural en otro sitio.",
                ),
                preg(
                    "Una paciente con herida precordial por arma blanca en 4.º espacio paraesternal izquierdo llega con PA 72/48 mmHg, yugulares pletóricas y murmullo vesicular bilateral presente; el eFAST subxifoideo confirma líquido pericárdico. ¿Cuál es el tratamiento definitivo?",
                    [
                        "Reposición exclusiva con 3 litros de solución salina",
                        "Observación seriada con troponinas y ecocardiograma en 24 horas",
                        "Toracotomía anterolateral izquierda o esternotomía media urgente para descompresión y cardiorrafia",
                        "Drenaje pleural derecho profiláctico",
                    ],
                    2,
                    "El taponamiento cardiaco traumático requiere resolución quirúrgica definitiva para reparar la lesión miocárdica o vascular subyacente.",
                ),
                preg(
                    "Durante la inserción abierta de una sonda endopleural, ¿qué acción técnica previene específicamente la lesión de la arteria intercostal?",
                    [
                        "Avanzar con trocar metálico recto apuntando hacia el ápice",
                        "Incindir y disecar sobre el borde superior de la costilla inferior",
                        "Insertar el tubo en el borde inferior de la costilla superior",
                        "Realizar la incisión en el octavo espacio intercostal medio",
                    ],
                    1,
                    "El paquete neurovascular intercostal discurre en el surco inferior de cada costilla; entrar por el borde superior de la costilla inferior lo protege.",
                ),
                preg(
                    "¿Cuál de los siguientes enunciados describe la mejor estrategia para prevenir la intubación y neumonía en un adulto con tórax inestable sin insuficiencia respiratoria inmediata?",
                    [
                        "Colocar vendaje torácico circular apretado para inmovilizar las costillas",
                        "Administrar analgesia multimodal con bloqueo regional torácico, fisioterapia respiratoria y aporte cuidadoso de líquidos",
                        "Infundir grandes volúmenes de cristaloides para asegurar presión >150/90 mmHg",
                        "Indicar reposo absoluto en cama y opioides en monoterapia hasta producir sedación profunda",
                    ],
                    1,
                    "La analgesia multimodal regional (EAST) y evitar sobrecarga hídrica tratan la causa real de complicación: dolor atelectasiante y contusión pulmonar.",
                ),
                preg(
                    "Un paciente politraumatizado permanece con sonda endopleural permeable bien colocada y presenta una fuga aérea burbujeante enorme en el sello de agua, enfisema subcutáneo progresivo y pulmón totalmente colapsado en la placa de control. ¿Qué lesión debes sospechar de inmediato?",
                    [
                        "Contusión miocárdica benigna aislada",
                        "Fractura simple de clavícula sin desplazamiento",
                        "Lesión mayor del árbol traqueobronquial",
                        "Hematoma hepático subcapsular grado I",
                    ],
                    2,
                    "La fuga aérea masiva persistente con falla de reexpansión pulmonar tras drenaje correcto sugiere rotura traqueobronquial y requiere broncoscopía/cirugía.",
                ),
                preg(
                    "En la evaluación de un hemotórax retenido (>400 mL de coágulos persistentes) en un paciente estable a las 72 horas del trauma, ¿qué procedimiento recomiendan preferentemente las guías EAST para evitar empiema y fibrotórax?",
                    [
                        "Retirar la sonda y dar alta con antiinflamatorios orales",
                        "Toracoscopía asistida por video (VATS) temprana para evacuación de coágulos",
                        "Administrar heparina intravenosa en infusión continua",
                        "Colocar una segunda aguja de descompresión en el 2.º espacio",
                    ],
                    1,
                    "La VATS temprana supera a la observación o colocación repetida de sondas para evacuar el hemotórax retenido y reducir la incidencia de empiema.",
                ),
            ],
            "caso": {
                "titulo": "Herida penetrante torácica y drenaje pleural de urgencia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a un hombre de 32 años con herida por arma blanca en 4.º espacio intercostal derecho, línea axilar anterior. Está ansioso, disneico, PA 74/48 mmHg, FC 132 lpm, SpO2 84 %, venas del cuello pletóricas y abolición total del murmullo vesicular derecho con hiperresonancia. ¿Cuál es tu paso inmediato?",
                        "opciones": [
                            {
                                "t": "Descomprimir de inmediato el 5.º espacio intercostal derecho anterior a la línea axilar media sin esperar radiografía y preparar sonda endopleural",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Exacto. Identificaste un neumotórax a tensión clínico y liberaste el choque obstructivo en segundos.",
                            },
                            {
                                "t": "Solicitar radiografía portátil de tórax AP y esperar a ver el desplazamiento mediastinal",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error mortal: el neumotórax a tensión inestable jamás se confirma con placa antes de descomprimir.",
                            },
                            {
                                "t": "Indicar bolo rápido de 2 litros de solución salina mientras llega el cardiólogo",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. Los cristaloides no alivian la compresión mecánica de las venas cavas.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Tras la descompresión digital/aguja sale aire a presión y la PA mejora a 104/68 mmHg con SpO2 95 %. Ahora debes colocar la sonda endopleural definitiva en el lado derecho. ¿Cómo ejecutas el paso anatómico clave?",
                        "opciones": [
                            {
                                "t": "Incisión en el triángulo de seguridad (5.º EIC) sobre el borde superior de la costilla inferior, disección roma con Kelly y barrido digital 360° antes de avanzar la sonda 28–32 Fr sin trocar",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente técnica. Protegiste el paquete neurovascular intercostal y confirmaste ingreso libre a pleura.",
                            },
                            {
                                "t": "Insertar la sonda usando directamente el trocar metálico puntiagudo en el 7.º espacio intercostal sobre el borde inferior de la costilla",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Técnica insegura: riesgo altísimo de lesionar diafragma, hígado y paquete neurovascular intercostal.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al conectar la sonda al sello de agua salen 1,620 mL de sangre venosa oscura de inmediato, la PA vuelve a descender a 82/52 mmHg y salen 250 mL adicionales en los siguientes 20 minutos. ¿Qué decides?",
                        "opciones": [
                            {
                                "t": "Mantener sonda abierta, activar PTM 1:1:1 y solicitar toracotomía exploradora urgente en quirófano",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Decisión impecable. Cumple criterios absolutos de hemotórax masivo quirúrgico (>1,500 mL inicial con choque).",
                            },
                            {
                                "t": "Pinzar la sonda endopleural para que la sangre haga presión y coagule sola",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Grave error: pinzar un hemotórax activo empeora el choque obstructivo sin detener el sangrado vascular.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con dominio clínico. Descomprimiste el neumotórax a tensión sin demoras, realizaste una toracostomía cerrada anatómica segura y escalaste oportunamente a toracotomía ante un hemotórax masivo.",
                    },
                },
            },
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b5-trauma-abdominal-r1",
            "titulo": "Trauma abdominal cerrado y penetrante (enfoque R1)",
            "anio": "R1",
            "bloque": 5,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Algoritmo R1 de trauma abdominal cerrado y penetrante: alcance del eFAST, indicaciones de TC contrastada, manejo no operatorio inicial e indicaciones absolutas de laparotomía.",
            "minutos": 20,
            "preguntaInicial": "Un motociclista de 24 años ingresa estable tras impacto cerrado en manubrio con dolor en hipocondrio izquierdo y equimosis de pared; el eFAST es negativo, pero su frecuencia cardiaca sube de 92 a 112 lpm: ¿por qué un eFAST negativo no te permite darle el alta y qué estudio solicitas?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El abdomen continúa siendo la causa líder de muerte evitable por hemorragia oculta en el politraumatizado, tanto en colisiones de alta energía como en heridas penetrantes por arma blanca o proyectil de arma de fuego. El residente de primer año debe construir un algoritmo mental claro y libre de vacilaciones donde la estabilidad hemodinámica mande sobre la tecnología de imagen: saber exactamente qué responde y qué no detecta el eFAST a la cabecera, cuándo solicitar tomografía contrastada en el paciente compensado, qué condiciones permiten un manejo no operatorio inicial seguro y cuáles son las indicaciones absolutas para subir de inmediato a una laparotomía exploradora.",
                "secciones": [
                    {
                        "titulo": "Anatomía quirúrgica regional, mecanismos y exploración física en trauma",
                        "rotulos": [
                            "Regiones anatómicas del abdomen",
                            "Mecanismo cerrado vs penetrante",
                            "Limitaciones del examen abdominal",
                            "Signos de alarma parietal",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-trauma-abdomen",
                            "Algoritmo integral de evaluación en trauma abdominal cerrado y penetrante basado en estabilidad hemodinámica y hallazgos clínicos.",
                        ),
                        "puntos": [
                            "Para predecir órganos en riesgo y elegir estudios o incisiones, el abdomen se divide en cuatro regiones funcionales: abdomen anterior (entre rebordes costales, ligamentos inguinales y líneas axilares anteriores), compartimiento toracoabdominal (desde el cuarto espacio intercostal o tetillas hasta el reborde costal, donde el diafragma asciende y expone hígado y bazo), flancos y dorso (con gran espesor muscular que protege al retroperitoneo).",
                            "En el trauma abdominal cerrado las fuerzas de compresión y desaceleración lesionan con mayor frecuencia órganos sólidos altamente vascularizados como el bazo (principal en colisión vehicular) y el hígado, seguidos de asas intestinales o mesenterio. En el trauma penetrante el arma blanca lacera estructuras contiguas al trayecto (hígado e intestino delgado), mientras que el arma de fuego transfiere energía cinética radial y lesiona múltiples vísceras distantes al orificio.",
                            "La exploración física abdominal serial aporta información invaluable cuando el paciente está alerta, pero su confiabilidad cae dramáticamente en presencia de traumatismo craneoencefálico, intoxicación etílica o por drogas, lesión medular o lesiones distractoras graves como fracturas de fémur o pelvis. Por tanto, un abdomen inicialmente blando en un paciente obnubilado nunca excluye hemoperitoneo ni lesión visceral.",
                            "La presencia del signo del cinturón de seguridad (equimosis transversal abdominal) obliga a sospechar lesión intestinal, desgarro mesentérico y fractura lumbar tipo Chance hasta demostrar lo contrario mediante imagen y observación estricta. Siempre inspecciona periné, genitales y dorso, y recuerda que el tacto rectal rutinario tiene baja sensibilidad salvo ante sospecha de trauma pélvico, lesión uretral o herida penetrante perineal/rectal.",
                        ],
                    },
                    {
                        "titulo": "Papel del eFAST en la sala de choque y sus puntos ciegos críticos",
                        "rotulos": [
                            "Las seis ventanas del eFAST",
                            "Ventaja operativa en inestabilidad",
                            "Sensibilidad y volumen detectable",
                            "Lesiones que el eFAST no descarta",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Ventanas ultrasonográficas a la cabecera del paciente para detección rápida de líquido libre peritoneal, pericárdico y pleural.",
                        ),
                        "puntos": [
                            "El examen enfocado extendido con ultrasonido en trauma (eFAST) evalúa en menos de tres minutos seis áreas clave: espacio hepatorrenal (fosa de Morrison), espacio esplenorrenal, pelvis (fondo de saco de Douglas o rectovesical), ventana pericárdica subxifoidea y ambos campos pleurales anteriores para detectar neumotórax o hemotórax. Es portátil, rápido, libre de radiación y repetible tras cambios hemodinámicos.",
                            "El mayor valor clínico del eFAST radica en el paciente hemodinámicamente inestable: un estudio positivo confirma en la cama de choque que el origen probable del colapso está en el abdomen y autoriza la laparotomía exploradora inmediata sin perder tiempo en traslados peligrosos. Un eFAST seriado resulta muy útil cuando el paciente inicialmente compensado sufre deterioro súbito durante la observación.",
                            "El umbral mínimo de detección del eFAST en manos entrenadas ronda los 200 a 500 mL de líquido libre intraperitoneal (con mayor sensibilidad cuando se realiza en leve posición de Trendelenburg o si se revisan las goteras parietocólicas). En el trauma cerrado inestable ofrece alta especificidad, pero su sensibilidad es imperfecta y depende del hábito corporal, enfisema subcutáneo y experiencia del operador.",
                            "El error más frecuente del residente es asumir que un eFAST negativo descarta lesiones abdominales graves. El ultrasonido tiene puntos ciegos notorios: no evalúa con fiabilidad el retroperitoneo (duodeno, páncreas, aorta, cava y riñones), rara vez detecta perforaciones tempranas de víscera hueca ni lesiones diafragmáticas aisladas, y puede dar falso negativo en etapas muy precoces de laceración esplénica o hepática con sangrado todavía pequeño.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega un varón de 20 años tras golpe cerrado abdominal por manubrio de bicicleta, con PA 118/74 mmHg, FC 98 lpm y dolor localizado en epigastrio con eFAST negativo. ¿Puedes egresarlo con analgésicos?",
                            "respuesta": "No. Un eFAST negativo no descarta lesiones retroperitoneales (duodeno, páncreas) ni perforación temprana de víscera hueca ni laceraciones menores de órgano sólido; debe observarse con exploración seriada o realizarse TC abdominopélvica contrastada.",
                        },
                    },
                    {
                        "titulo": "Tomografía computarizada (TC) en paciente estable y rol residual del LPD",
                        "rotulos": [
                            "Regla de oro de estabilidad",
                            "Beneficios de la TC contrastada",
                            "Hallazgos que cambian conducta",
                            "Lavado peritoneal diagnóstico hoy",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Evaluación de la respuesta hemodinámica como filtro obligatorio antes de trasladar al paciente al tomógrafo.",
                        ),
                        "puntos": [
                            "La tomografía computarizada abdominopélvica con contraste intravenoso es el estudio de elección en el trauma abdominal cerrado hemodinámicamente estable (o respondedor rápido sostenido). Nunca traslades a un paciente inestable o no respondedor al tomógrafo —conocido históricamente como el 'túnel de la muerte'— donde la vigilancia se reduce y la mortalidad se dispara en caso de paro hemorrágico.",
                            "La TC contrastada aporta sensibilidad y especificidad cercanas al 95–98 % para lesiones de órgano sólido, permite estadificar con exactitud el grado AAST de hígado, bazo y riñón, cuantifica el hemoperitoneo, visualiza el retroperitoneo (páncreas, duodeno, grandes vasos y fracturas pélvicas) y detecta extravasación arterial activa de contraste (blush), orientando a radiología intervencionista.",
                            "También exige lectura cuidadosa por parte del cirujano para detectar signos sutiles de lesión de víscera hueca o mesenterio: líquido libre moderado sin lesión visible de órgano sólido, neumoperitoneo mínimo o burbujas retroperitoneales, engrosamiento focal de pared intestinal, estriación mesentérica o seudoaneurisma vascular. Estos hallazgos obligan a reevaluación estrecha o exploración quirúrgica.",
                            "El lavado peritoneal diagnóstico (LPD) ha sido casi totalmente reemplazado por el eFAST y la TC en centros modernos, pero conserva un papel selectivo muy útil en hospitales rurales sin tomógrafo ni ultrasonido o ante trauma penetrante/pélvico confuso para descartar lesión intestinal oculta (positivo si >100,000 eritrocitos/mm³, >500 leucocitos/mm³, bilis, bacterias o fibras vegetales). En pacientes estables con lesión sospechosa y estudio dudoso, la laparoscopía diagnóstica evalúa con precisión el diafragma y la integridad fascial.",
                        ],
                    },
                    {
                        "titulo": "Trauma penetrante: herida por arma blanca frente a arma de fuego",
                        "rotulos": [
                            "Conducta en arma blanca anterior",
                            "Exploración local de la herida",
                            "Flanco, dorso y triple contraste",
                            "Herida por arma de fuego",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-trauma-abdomen",
                            "Diferencias operativas entre la exploración local en arma blanca y el alto riesgo visceral en heridas por proyectil de arma de fuego.",
                        ),
                        "puntos": [
                            "No todas las heridas por arma blanca en abdomen anterior requieren laparotomía rutinaria: entre 25 y 40 % ni siquiera penetran el peritoneo y otra proporción significativa no lesiona vísceras que requieran reparación. Por ello, si el paciente está hemodinámicamente estable, sin peritonitis ni evisceración, se aplica manejo selectivo evitando laparotomías no terapéuticas que conllevan morbilidad real por adherencias e infecciones.",
                            "La exploración local de la herida bajo anestesia local y condiciones estériles en abdomen anterior determina si el trayecto atraviesa la fascia anterior del músculo recto o la aponeurosis externa. Si la fascia está íntegra, la herida se cierra o cura y el paciente puede observarse brevemente o egresar; si la fascia está violada o la exploración es incierta, debe hospitalizarse para exploración física seriada cada 4–6 horas durante 24 horas o TC complementaria.",
                            "Las heridas por arma blanca en flanco o dorso no se exploran localmente por la profundidad muscular; en el paciente estable y sin peritonitis, la TC abdominopélvica contrastada (a menudo con enfoque dirigido a colon retroperitoneal, riñón y grandes vasos) guía de forma segura el manejo selectivo. En heridas toracoabdominales izquierdas asintomáticas, la laparoscopía diagnóstica es el estándar para descartar hernia diafragmática oculta.",
                            "Las heridas por proyectil de arma de fuego tienen una probabilidad superior al 85–90 % de lesionar vísceras intraabdominales cuando cruzan el peritoneo, por lo que tradicionalmente indican laparotomía exploradora. Sin embargo, las guías EAST reconocen el manejo selectivo no operatorio en centros con alta experiencia únicamente para trayectos tangenciales o aislados en cuadrante superior derecho (lesión hepática pura) en pacientes estrictamente estables, sin peritonitis y con TC que confirme integridad de víscera hueca.",
                        ],
                    },
                    {
                        "titulo": "Manejo no operatorio (MNO) inicial de lesiones de órgano sólido",
                        "rotulos": [
                            "Requisitos institucionales del MNO",
                            "Hígado y bazo: tasas de éxito",
                            "Papel de la embolización arterial",
                            "Criterios claros de falla",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-trauma-abdomen",
                            "Criterios de selección, vigilancia seriada y señales tempranas de falla durante el manejo no operatorio en trauma cerrado.",
                        ),
                        "puntos": [
                            "El manejo no operatorio (MNO) es actualmente el estándar de atención en la mayoría de las lesiones cerradas de hígado, bazo y riñón en pacientes hemodinámicamente estables. Sin embargo, exige requisitos estrictos: paciente valorable neurológicamente, ausencia de peritonitis o indicación de cirugía por otra víscera, acceso inmediato a quirófano las 24 horas, banco de sangre disponible y unidad de vigilancia continua con enfermería entrenada.",
                            "Cuando se respetan los criterios de selección, el MNO logra tasas de éxito superiores al 80–90 % en lesiones esplénicas y hepáticas de grados bajos e intermedios, preservando la función inmunológica esplénica y evitando la morbilidad quirúrgica. El monitoreo incluye signos vitales horarios, exploración abdominal repetida por el mismo equipo y hemoglobina/hematocrito seriados cada 4 a 6 horas durante el primer día.",
                            "En lesiones de alto grado (III–V) con estabilidad hemodinámica pero con extravasación arterial activa (blush) o seudoaneurisma en la TC contrastada, la angiografía con embolización arterial selectiva potencia drásticamente el éxito del MNO sin necesidad de laparotomía. En ningún caso debe utilizarse embolización en un paciente en choque refractario salvo protocolos híbridos dedicados.",
                            "El residente debe reconocer sin dilación la falla del MNO: caída hemodinámica persistente que exige transfusión progresiva (generalmente >=2 unidades de concentrado eritrocitario atribuibles al sangrado abdominal sin otra fuente), aparición de peritonitis difusa, fiebre séptica inexplicable o evidencia de lesión intestinal tardía. Ante cualquiera de estos signos se suspende el MNO y se procede inmediatamente a laparotomía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 34 años está en manejo no operatorio por laceración esplénica grado III (estable al ingreso, Hb 11.4 g/dL). Seis horas después presenta FC 124 lpm, PA 88/56 mmHg, defensa abdominal difusa y Hb de 8.6 g/dL. ¿Cuál es la conducta correcta?",
                            "respuesta": "Declarar falla del manejo no operatorio, iniciar transfusión de hemoderivados balanceados y subir inmediatamente a laparotomía exploradora sin repetir tomografía ni esperar otra biometría hemática.",
                        },
                    },
                    {
                        "titulo": "Indicaciones absolutas de laparotomía exploradora y preparación preoperatoria",
                        "rotulos": [
                            "Cinco indicaciones absolutas clásicas",
                            "Evisceración y empalamiento",
                            "Preparación rápida hacia quirófano",
                            "Antibióticos y control de daños",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-trauma-abdomen",
                            "Lista de verificación preoperatoria y criterios absolutos que obligan a laparotomía exploradora inmediata.",
                        ),
                        "puntos": [
                            "Las indicaciones absolutas de laparotomía exploradora de urgencia en trauma abdominal que todo R1 debe memorizar sin vacilar son: inestabilidad hemodinámica con eFAST positivo (o alta sospecha de origen abdominal en no respondedor), peritonitis difusa (dolor con rigidez o rebote involuntario), evisceración de vísceras u omento (salvo casos muy seleccionados sin signos peritoneales discutidos por el adscrito), hemorragia persistente del tubo digestivo o aparato genitourinario asociada al trauma y aire libre intraperitoneal o ruptura diafragmática evidente.",
                            "En el trauma penetrante por arma blanca se añaden las heridas en abdomen anterior en paciente inestable o con objeto empalado aún in situ; recuerda que un cuchillo u objeto empalado jamás se retira en urgencias porque puede estar taponando un vaso mayor como aorta o cava y solo debe extraerse bajo control directo en quirófano. Asimismo, el arma de fuego transperitoneal se considera indicación habitual salvo selección estricta guiada por TC.",
                            "Una vez tomada la decisión quirúrgica, tu misión es preparar al paciente en minutos sin retrasar la incisión: confirmar disponibilidad de sangre cruzada o grupo O en quirófano, administrar profilaxis antibiótica intravenosa de amplio espectro (cobertura aerobia gramnegativa y anaerobia, p. ej., cefazolina o ceftriaxona más metronidazol) antes de la incisión, mantener normotermia activa, colocar sonda vesical si no hay contraindicación y preparar la piel desde el mentón/tórax hasta el tercio medio de los muslos.",
                            "En el trauma grave con acidosis (pH <7.2), hipotermia (<35 °C) o coagulopatía manifiesta, el cirujano anticipa la estrategia de cirugía de control de daños: incisión mediana xifopúbica amplia, empaquetamiento rápido de los cuatro cuadrantes para detener la hemorragia, control de la contaminación intestinal sin realizar anastomosis complejas y cierre abdominal temporal para completar la reanimación fisiológica en la unidad de cuidados intensivos.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Árbol de decisión rápida en trauma abdominal para el R1",
                    "columnas": [
                        "Escenario clínico",
                        "Estudio inmediato",
                        "Conducta inicial",
                        "Cuándo ir a quirófano",
                    ],
                    "filas": [
                        [
                            "Cerrado INESTABLE",
                            "eFAST en sala de choque",
                            "PTM + preparación rápida (NO TC)",
                            "eFAST positivo o deterioro sin otra fuente",
                        ],
                        [
                            "Cerrado ESTABLE",
                            "TC abdominopélvica contrastada",
                            "MNO en órgano sólido (grados I–V selectos)",
                            "Peritonitis, neumoperitoneo o falla de MNO",
                        ],
                        [
                            "Arma blanca anterior ESTABLE",
                            "Exploración local estéril",
                            "Si viola fascia: vigilancia seriada 24 h",
                            "Peritonitis, evisceración o inestabilidad",
                        ],
                        [
                            "Toracoabdominal izq. ESTABLE",
                            "TC + laparoscopía diagnóstica",
                            "Descartar lesión diafragmática oculta",
                            "Defecto diafragmático o sangrado activo",
                        ],
                        [
                            "Arma de fuego abdominal",
                            "eFAST / evaluación directa",
                            "Preparar laparotomía en la mayoría",
                            "Transperitoneal, inestable o peritonitis",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Trasladar a tomografía a un paciente con choque hemorrágico no controlado o eFAST positivo en hipotensión.",
                    "Retirar en la sala de urgencias un cuchillo u objeto empalado en abdomen: puede provocar exanguinación fatal instantánea.",
                    "Dar de alta a un paciente con signo del cinturón de seguridad o con eFAST negativo sin observación ni tomografía.",
                    "Confiar en un abdomen blando en un paciente con traumatismo craneoencefálico, intoxicación etílica o lesión medular.",
                ],
                "perlas": [
                    "El eFAST positivo en paciente inestable manda a quirófano; el eFAST negativo NO excluye lesión retroperitoneal, diafragmática ni perforación intestinal temprana.",
                    "En heridas por arma blanca estables sin peritonitis, la exploración local evita laparotomías no terapéuticas si la fascia anterior está intacta.",
                    "La presencia de blush arterial en la TC en un paciente estable favorece embolización arterial selectiva y eleva el éxito del manejo no operatorio.",
                    "Las lesiones de duodeno, páncreas y colon retroperitoneal son clásicamente silenciosas en la exploración inicial y exigen alta sospecha y TC contrastada.",
                    "En toda laparotomía por trauma prepara el campo desde la horquilla esternal/tórax hasta muslos para permitir abordaje torácico o vascular sin reacomodo.",
                ],
            },
            "guion": {
                "entrada": "Seguimos en el bloque de trauma revisando el abdomen cerrado y penetrante con enfoque práctico para R1: qué aporta realmente el eFAST, cuándo pedir tomografía, cómo vigilar un manejo no operatorio y qué indicaciones mandan directo a laparotomía.",
                "puentes": [
                    "Iniciemos recordando las regiones anatómicas del abdomen, los mecanismos cerrado y penetrante y por qué la exploración falla en el paciente intoxicado o con TCE.",
                    "Revisemos las seis ventanas del eFAST, su enorme valor en inestabilidad y sus puntos ciegos críticos que nunca debes olvidar.",
                    "Pasemos al paciente estable, donde la tomografía contrastada reina para estadificar órganos sólidos y detectar signos sutiles de lesión intestinal.",
                    "Diferenciemos la conducta selectiva ante heridas por arma blanca frente al alto riesgo visceral de los proyectiles de arma de fuego.",
                    "Ahora repasemos los requisitos estrictos del manejo no operatorio, el apoyo de la embolización arterial y los signos inmediatos de falla.",
                    "Cerremos con las indicaciones absolutas de laparotomía exploradora, el manejo del objeto empalado y la preparación preoperatoria hacia quirófano.",
                ],
                "cierre": "Tu brújula en trauma abdominal es la estabilidad hemodinámica: inestable con eFAST positivo sube a quirófano, estable se define con tomografía o vigilancia seriada, y un eFAST negativo jamás reemplaza al juicio clínico.",
            },
            "guias": [
                {
                    "nombre": "EAST Practice Management Guidelines — Selective Nonoperative Management of Penetrating Abdominal Trauma (Como et al.)",
                    "anio": 2010,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/20220436/",
                },
                {
                    "nombre": "EAST Practice Management Guidelines — Evaluation of Blunt Abdominal Trauma",
                    "anio": 2023,
                    "url": "https://www.east.org/education-resources/practice-management-guidelines",
                },
                {
                    "nombre": "ACS Committee on Trauma — ATLS 11th Edition (Abdominal and Pelvic Trauma)",
                    "anio": 2025,
                    "url": "https://www.facs.org/quality-programs/trauma/education/advanced-trauma-life-support/",
                },
                {
                    "nombre": "Prophylactic Antibiotic Use in Penetrating Abdominal Trauma — EAST PMG",
                    "anio": 2012,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/22914084/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Cuál es el órgano sólido lesionado con mayor frecuencia en el trauma abdominal cerrado?",
                    "El bazo, seguido muy de cerca por el hígado.",
                ),
                card(
                    "¿Qué valor tiene el signo del cinturón de seguridad en un accidente vehicular?",
                    "Alerta sobre alto riesgo de lesión de víscera hueca (intestino delgado), desgarro mesentérico y fractura lumbar por flexión-distracción (Chance).",
                ),
                card(
                    "¿Cuál es el volumen mínimo aproximado de hemoperitoneo que detecta el eFAST en manos entrenadas?",
                    "Alrededor de 200 a 500 mL de líquido libre intraperitoneal (fosa de Morrison, esplenorrenal y fondo de saco de Douglas).",
                ),
                card(
                    "¿Qué lesiones abdominales constituyen los principales puntos ciegos del ultrasonido eFAST?",
                    "Órganos retroperitoneales (páncreas, duodeno, grandes vasos), perforaciones tempranas de víscera hueca y lesiones diafragmáticas aisladas.",
                ),
                card(
                    "¿Cuál es la condición indispensable para realizar una tomografía contrastada en trauma abdominal?",
                    "Estabilidad hemodinámica (paciente compensado o respondedor rápido sostenido); nunca ingresar en choque no controlado.",
                ),
                card(
                    "¿Qué indica el hallazgo de 'blush' en una tomografía abdominal contrastada tras trauma cerrado?",
                    "Extravasación arterial activa de contraste; en un paciente estable orienta a angiografía con embolización arterial selectiva.",
                ),
                card(
                    "¿Qué determina la exploración local estéril en una herida anterior por arma blanca en un paciente estable?",
                    "Si el trayecto viola o no la fascia anterior; si la fascia está intacta, excluye penetración peritoneal y evita laparotomía innecesaria.",
                ),
                card(
                    "¿Qué estudio es el estándar para descartar lesión diafragmática oculta en herida toracoabdominal izquierda asintomática?",
                    "La laparoscopía diagnóstica (la radiografía y la TC fallan con frecuencia en defectos pequeños no herniados).",
                ),
                card(
                    "¿Cuál es la conducta correcta ante un cuchillo u objeto empalado que permanece clavado en el abdomen en urgencias?",
                    "Dejarlo in situ estabilizado con apósitos y retirarlo únicamente en quirófano bajo visión y control vascular directo.",
                ),
                card(
                    "¿Cuáles son las indicaciones absolutas clásicas de laparotomía exploradora en trauma abdominal?",
                    "Inestabilidad hemodinámica con eFAST positivo/alta sospecha abdominal, peritonitis difusa, evisceración, aire libre intraperitoneal o sangrado digestivo/urinario persistente.",
                ),
                card(
                    "¿Qué esquema antibiótico profiláctico se administra antes de la laparotomía por trauma abdominal penetrante?",
                    "Cobertura de amplio espectro aerobia y anaerobia (p. ej., cefalosporina + metronidazol) en dosis preincisional; evitar cursos prolongados sin contaminación fecal.",
                ),
                card(
                    "¿Qué signos obligan a declarar falla del manejo no operatorio (MNO) en un trauma cerrado hepático o esplénico?",
                    "Inestabilidad hemodinámica o caída persistente de Hb que exige transfusión, peritonitis difusa o evidencia de lesión intestinal tardía.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 27 años llega tras colisión frontal en automóvil con PA 72/44 mmHg, FC 138 lpm y abdomen distendido; el eFAST muestra abundante líquido libre en la fosa de Morrison. ¿Cuál es el siguiente paso inmediato?",
                    [
                        "Solicitar tomografía abdominopélvica contrastada para clasificar el grado AAST antes de operar",
                        "Realizar lavado peritoneal diagnóstico para confirmar si es sangre o orina",
                        "Iniciar PTM y trasladar de inmediato a quirófano para laparotomía exploradora",
                        "Iniciar manejo no operatorio con vigilancia en cama de urgencias",
                    ],
                    2,
                    "Inestabilidad hemodinámica más eFAST positivo es indicación absoluta de laparotomía inmediata; jamás se envía al paciente al tomógrafo.",
                ),
                preg(
                    "Una mujer de 31 años ingresa alerta y estable tras impacto cerrado en abdomen con cinturón de seguridad visible en la pared anterior. El eFAST inicial resulta negativo. ¿Cuál es la conducta más segura?",
                    [
                        "Alta inmediata con paracetamol oral porque el eFAST negativo descarta lesiones",
                        "Realizar TC abdominopélvica contrastada y vigilancia clínica seriada para descartar lesión intestinal o mesentérica",
                        "Indicar laparotomía exploradora obligatoria de inmediato sin más estudios",
                        "Realizar exploración local con anestesia de la equimosis cutánea",
                    ],
                    1,
                    "El signo del cinturón de seguridad se asocia fuertemente a lesiones de víscera hueca/mesenterio, puntos ciegos del eFAST; requiere TC y observación.",
                ),
                preg(
                    "Un paciente de 23 años sufre herida por arma blanca de 2 cm en abdomen anterior. Está estable, Glasgow 15, sin peritonitis ni evisceración. La exploración local estéril demuestra que la fascia anterior está completamente íntegra. ¿Qué decides?",
                    [
                        "Laparotomía exploradora urgente para revisar todo el intestino",
                        "Manejo conservador de la herida con observación breve o alta con datos de alarma y profilaxis antitetánica",
                        "Colocación de sonda pleural izquierda profiláctica",
                        "Embolización arterial esplénica preventiva",
                    ],
                    1,
                    "Si la exploración local demuestra fascia anterior intacta, el peritoneo no fue penetrado y no está indicada la laparotomía ni el internamiento prolongado.",
                ),
                preg(
                    "Un hombre de 38 años estable con laceración hepática grado IV por trauma cerrado muestra extravasación arterial activa de contraste (blush) en la TC contrastada sin peritonitis ni otras lesiones quirúrgicas. ¿Cuál es el mejor tratamiento?",
                    [
                        "Resección hepática mayor inmediata en quirófano",
                        "Angiografía con embolización arterial selectiva manteniendo vigilancia en UCI",
                        "Alta a domicilio con reposo relativo y analgésicos",
                        "Lavado peritoneal diagnóstico seriado cada 4 horas",
                    ],
                    1,
                    "En un paciente estable con extravasación arterial activa (blush), la angioembolización selectiva aumenta sustancialmente el éxito del manejo no operatorio.",
                ),
                preg(
                    "¿Cuál de las siguientes lesiones se evalúa de manera más deficiente mediante el ultrasonido eFAST en la sala de choque?",
                    [
                        "Derrame pericárdico moderado",
                        "Líquido libre de 600 mL en el espacio hepatorrenal",
                        "Lesión pancreática o duodenal retroperitoneal temprana",
                        "Neumotórax anterior extenso",
                    ],
                    2,
                    "El retroperitoneo (duodeno, páncreas y vasos retroperitoneales) es uno de los mayores puntos ciegos del eFAST.",
                ),
                preg(
                    "Ingresa un paciente con un cuchillo clavado en el cuadrante superior izquierdo del abdomen, PA 112/74 mmHg y FC 96 lpm. ¿Qué acción está estrictamente prohibida en urgencias?",
                    [
                        "Estabilizar el mango del arma con gasas estériles alrededor",
                        "Canalizar dos accesos venosos gruesos y tipar sangre",
                        "Retirar el cuchillo en la sala de choque para facilitar la exploración física",
                        "Aplicar profilaxis antibiótica preoperatoria y preparar quirófano",
                    ],
                    2,
                    "Nunca se retira un objeto empalado fuera de quirófano porque puede estar taponando un vaso mayor y desencadenar exanguinación fulminante.",
                ),
                preg(
                    "Un paciente de 25 años recibe herida por arma blanca en 6.º espacio intercostal izquierdo línea axilar anterior. Está estable, sin peritonitis y su radiografía y TC no muestran hernia ni aire libre. ¿Qué estudio descarta con mayor certeza una lesión diafragmática oculta?",
                    [
                        "Nueva radiografía de tórax en espiración",
                        "Ultrasonido hepático doppler",
                        "Laparoscopía diagnóstica",
                        "Examen general de orina",
                    ],
                    2,
                    "Las heridas toracoabdominales izquierdas tienen alta incidencia de lesión diafragmática silenciosa que solo se descarta con certeza mediante laparoscopía.",
                ),
                preg(
                    "Durante el manejo no operatorio de una laceración esplénica grado III, el paciente presenta al día siguiente rigidez abdominal difusa, fiebre de 38.5 °C y taquicardia de 128 lpm. ¿Cuál es la interpretación y conducta adecuada?",
                    [
                        "Respuesta inflamatoria normal; continuar en cama y dar solo paracetamol",
                        "Sospechar falla del MNO (sangrado o lesión visceral oculta tardía) y proceder a laparotomía exploradora",
                        "Aplicar enema evacuante y dieta líquida clara",
                        "Repetir eFAST y si es negativo suspender el monitoreo",
                    ],
                    1,
                    "La aparición de peritonitis y signos sistémicos obliga a suspender el MNO y explorar quirúrgicamente para descartar hemorragia o perforación intestinal tardía.",
                ),
            ],
            "caso": {
                "titulo": "Decisión crítica entre TC, MNO y laparotomía en trauma abdominal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un conductor de 30 años tras choque lateral sin bolsa de aire. Está alerta, se queja de dolor en hipocondrio izquierdo y hombro izquierdo (signo de Kehr), PA 114/72 mmHg, FC 104 lpm, sin peritonitis difusa. El eFAST detecta una lámina fina de líquido en el espacio esplenorrenal. ¿Qué decides?",
                        "opciones": [
                            {
                                "t": "Mantener vigilancia continua, asegurar accesos gruesos y realizar TC abdominopélvica contrastada por estabilidad hemodinámica",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Correcto. Al estar compensado, la TC contrastada estadifica el grado esplénico y busca extravasación activa (blush) o lesiones asociadas.",
                            },
                            {
                                "t": "Llevarlo de inmediato a esplenectomía sin tomografía por el solo hecho de tener eFAST positivo",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Demasiado agresivo: un eFAST positivo en paciente estable NO es indicación automática de laparotomía sin caracterizar en TC.",
                            },
                            {
                                "t": "Darlo de alta con ibuprofeno porque su presión arterial es normal",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Grave error: el líquido esplenorrenal con signo de Kehr orienta a lesión esplénica potencialmente letal.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La TC reporta laceración esplénica grado III con hemoperitoneo moderado y un pequeño blush arterial focal, sin neumoperitoneo ni lesión hepática. Su PA es 112/70 mmHg y FC 100 lpm. ¿Cuál es la mejor conducta?",
                        "opciones": [
                            {
                                "t": "Ingresar a vigilancia intensiva para manejo no operatorio y coordinar angiografía con embolización arterial selectiva",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente. La angioembolización selectiva maximiza el salvamento esplénico y el éxito del MNO en paciente estable con blush.",
                            },
                            {
                                "t": "Dar dieta normal en piso general y revisar hemoglobina hasta el día siguiente",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Insuficiente. Un grado III con blush arterial requiere vigilancia estricta continua y terapia hemostática endovascular o quirúrgica.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Antes de bajar a radiología intervencionista, el paciente se torna pálido, diaforético, con PA 78/46 mmHg, FC 136 lpm y abdomen rígido. ¿Cuál es el cambio de plan inmediato?",
                        "opciones": [
                            {
                                "t": "Abortar radiología intervencionista, activar PTM y trasladar de inmediato a laparotomía exploradora",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Decisión que salva la vida: la inestabilidad súbita define falla del MNO y obliga a control quirúrgico inmediato.",
                            },
                            {
                                "t": "Continuar esperando en la sala de espera de angiografía administrando cristaloides",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error fatal. Un paciente en choque franco con peritonitis pertenece al quirófano, no a una sala de angiografía.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Tomaste decisiones dinámicas según hemodinamia: estadificaste con TC en estabilidad, indicaste angioembolización ante blush arterial y escalaste sin dudar a laparotomía cuando apareció el choque.",
                    },
                },
            },
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b5-quemaduras-parkland-r1",
            "titulo": "Quemaduras térmicas, eléctricas y químicas (nivel R1)",
            "anio": "R1",
            "bloque": 5,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Estimación de superficie corporal con regla de los 9, fórmula de Parkland/ATLS con metas de uresis, lesiones eléctricas y químicas, escarotomía y criterios ABA 2022.",
            "minutos": 20,
            "preguntaInicial": "Un obrero de 80 kg sufre quemaduras térmicas de segundo y tercer grado en 40 % de superficie corporal hace dos horas en espacio cerrado, con hollín nasal y disfonía leve: ¿cuál es tu primera acción, cuántos mililitros de Ringer lactato corresponderían en las primeras 8 horas por Parkland y qué meta de uresis persigues?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Un paciente gran quemado es ante todo un paciente politraumatizado cuya respuesta inflamatoria sistémica masiva puede conducir a edema de vía aérea irreversible, choque hipovolémico distributivo y rabdomiólisis grave en cuestión de horas. El residente de Cirugía General de primer año debe manejar con soltura la detección temprana de lesión por inhalación, calcular con precisión la superficie corporal quemada mediante la regla de los 9 (excluyendo el eritema superficial), titular líquidos con Parkland o la fórmula modificada de ATLS usando la uresis horaria como verdadero indicador fisiológico, reconocer las particularidades de quemaduras eléctricas y químicas, ejecutar oportunamente una escarotomía y aplicar los criterios vigentes de traslado a unidad de quemados.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología, zonas de Jackson y manejo prioritario de la vía aérea inhalatoria",
                        "rotulos": [
                            "Tres zonas de lesión de Jackson",
                            "Choque del gran quemado",
                            "Signos de lesión por inhalación",
                            "Intubación temprana y CO/cianuro",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-quemaduras",
                            "Resumen operativo de manejo agudo del paciente quemado: vía aérea, Parkland, escarotomía y traslado ABA 2022.",
                        ),
                        "puntos": [
                            "En toda quemadura térmica coexisten tres zonas concéntricas descritas por Jackson: la zona central de coagulación (necrosis celular irreversible), la zona intermedia de estasis (tejido viable pero isquémico que puede progresar a necrosis si el paciente sufre hipotensión, infección o desecación) y la zona periférica de hiperemia (inflamación reversible). Una reanimación adecuada y sin exceso de volumen busca rescatar la zona de estasis.",
                            "Por encima de 20 % de superficie corporal quemada (SCQ) en adultos se desencadena liberación masiva de mediadores inflamatorios con fuga capilar generalizada, hipoalbuminemia y edema tanto en áreas quemadas como sanas. Por ello, antes de calcular líquidos, siempre debes ejecutar la evaluación primaria ATLS (xABCDE) buscando trauma asociado por explosión, caída o colisión vehicular.",
                            "La lesión por inhalación multiplica la mortalidad y exige sospecha inmediata ante exposición a humo en espacio cerrado, quemaduras faciales, vibrisas nasales chamuscadas, hollín en orofaringe o esputo carbonáceo, disfonía progresiva o estridor laríngeo. El edema supraglótico se desarrolla velozmente durante las primeras 24 horas y puede imposibilitar la laringoscopía tardía.",
                            "Ante datos de edema de vía aérea o compromiso ventilatorio debes asegurar intubación endotraqueal temprana con tubo de calibre amplio (al menos 7.5 a 8.0 mm en adultos para facilitar broncoscopía y limpieza de secreciones), recordando que la oximetría de pulso convencional arroja valores falsamente normales ante intoxicación por monóxido de carbono (CO). Administra oxígeno al 100 % mientras mides carboxihemoglobina y evalúas intoxicación concomitante por cianuro en incendios industriales.",
                        ],
                    },
                    {
                        "titulo": "Clasificación de profundidad, regla de los 9 y método palmar",
                        "rotulos": [
                            "Grados de profundidad clínica",
                            "Distribución de la regla de los 9",
                            "Método palmar para áreas irregulares",
                            "Errores frecuentes de cálculo",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-quemaduras",
                            "Evaluación visual de profundidad de las quemaduras y estimación porcentual rápida en adultos y niños.",
                        ),
                        "puntos": [
                            "La profundidad define tanto la necesidad de injerto como el cálculo de líquidos: las quemaduras superficiales (primer grado, como la quemadura solar) son eritematosas, secas, dolorosas y blanquean a la presión, y NUNCA se suman al cálculo de SCQ. El espesor parcial superficial (segundo grado superficial) presenta flictenas húmedas, fondo rosado y gran dolor; el espesor parcial profundo es más pálido, menos sensible y suele cicatrizar con secuela o requerir injerto.",
                            "Las quemaduras de espesor total (tercer grado) destruyen dermis completa: muestran aspecto coriáceo, blanco nacarado, marrón o carbonizado, trombosis venosa superficial y anestesia al pinchazo por destrucción de terminaciones nerviosas. Las de cuarto grado comprometen fascia, músculo o hueso y ocurren con frecuencia en lesiones eléctricas de alto voltaje o contacto prolongado en inconsciencia.",
                            "La regla de los 9 de Wallace permite una estimación ágil en adultos: cabeza y cuello 9 %, cada extremidad superior 9 %, tronco anterior 18 %, tronco posterior 18 %, cada extremidad inferior 18 % y periné 1 %. En lactantes y niños pequeños la cabeza ocupa proporcionalmente más superficie (cercana al 18 %) y cada pierna menos (~13.5–14 %), por lo que resulta más exacto utilizar la tabla de Lund y Browder tan pronto termine la estabilización.",
                            "Para quemaduras parcheadas o distribuidas irregularmente, emplea el método palmar: la superficie completa de la palma del paciente junto con sus dedos cerrados equivale aproximadamente al 1 % de su propia superficie corporal total. Dos errores frecuentes del R1 son incluir eritemas de primer grado en el porcentaje y sobreestimar quemaduras en pliegues, lo que conduce directamente a sobre-reanimación hídrica peligrosa.",
                        ],
                    },
                    {
                        "titulo": "Fórmula de Parkland, actualización ATLS y titulación por gasto urinario",
                        "rotulos": [
                            "Cálculo Parkland 4 mL y ATLS 2 mL",
                            "Regla cronológica de las 8 y 16 horas",
                            "Titulación estricta por uresis",
                            "Prevención del fenómeno fluid creep",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Disfunción endotelial, fuga capilar y necesidad de titulación hemodinámica precisa para prevenir sobrecarga tisular.",
                        ),
                        "puntos": [
                            "El cristaloide de elección para iniciar la reanimación del gran quemado es el Ringer lactato (Hartmann) tibio, ya que grandes volúmenes de solución salina 0.9 % inducen acidosis metabólica hiperclorémica. La fórmula clásica de Parkland calcula 4 mL × kg de peso × %SCQ (solo 2.º y 3.er grado) para las primeras 24 horas; sin embargo, la 10.ª y 11.ª edición de ATLS y la ABA recomiendan iniciar más conservadoramente con 2 mL × kg × %SCQ en adultos térmicos (3 mL/kg en niños y 4 mL/kg en quemaduras eléctricas) para reducir complicaciones por exceso hídrico.",
                            "Un detalle cronológico vital que suele fallar en las guardias es que el reloj inicia a la HORA EXACTA DE LA QUEMADURA, nunca a la hora de llegada al hospital. La primera mitad del volumen total calculado se administra durante las primeras 8 horas postquemadura (si el paciente llega 2 horas tarde, ese 50 % debe completarse en las 6 horas restantes) y la segunda mitad durante las siguientes 16 horas.",
                            "Todas las fórmulas son únicamente una velocidad inicial de arranque, nunca una orden fija ciega. La verdadera brújula fisiológica para ajustar la infusión hora por hora es el gasto urinario medido con sonda vesical: 0.5 mL/kg/h en adultos (30 a 50 mL/h), 1.0 mL/kg/h en niños pequeños (<30 kg) y de 1.0 a 1.5 mL/kg/h en quemaduras eléctricas de alto voltaje con mioglobinuria hasta aclarar la orina.",
                            "La sobre-reanimación descontrolada provoca el fenómeno denominado 'fluid creep': edema masivo de vía aérea, síndrome compartimental de extremidades, edema pulmonar y síndrome compartimental abdominal que empeora drásticamente la mortalidad. Si el gasto urinario supera la meta durante dos horas consecutivas, debes reducir la velocidad de infusión de manera gradual entre 20 y 30 % en lugar de mantener el goteo teórico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un adulto de 70 kg sufre quemaduras térmicas de 2.º y 3.er grado en 40 % SCQ exactamente 2 horas antes de llegar a urgencias. Con la fórmula clásica de Parkland (4 mL/kg/%SCQ), ¿cuánto volumen total corresponde en 24 horas y a qué ritmo debe pasar la primera mitad en las horas restantes?",
                            "respuesta": "Total 24 h = 4 × 70 × 40 = 11,200 mL. La primera mitad (5,600 mL) corresponde a las primeras 8 h desde el accidente; como ya transcurrieron 2 h, debe infundirse en 6 h (~933 mL/h), titulando hora a hora según uresis meta de 35 mL/h (0.5 mL/kg/h).",
                        },
                    },
                    {
                        "titulo": "Quemaduras eléctricas y químicas: protocolos específicos de urgencia",
                        "rotulos": [
                            "Lesión eléctrica de alto voltaje",
                            "Riesgo oculto de arritmias y rabdomiólisis",
                            "Descontaminación de quemadura química",
                            "Agentes especiales (ácido fluorhídrico)",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Monitoreo cardiaco continuo, perfusión orgánica y manejo de complicaciones metabólicas agudas en urgencias.",
                        ),
                        "puntos": [
                            "Las quemaduras eléctricas de alto voltaje (>=1,000 V) producen lesiones cutáneas que suelen ser la punta del iceberg: la corriente viaja por tejidos profundos de menor resistencia (nervios, vasos y músculo), generando necrosis muscular extensa, mioglobinuria masiva y daño renal agudo incluso con pequeños orificios de entrada y salida. Es obligatorio realizar electrocardiograma inmediato y monitoreo cardiaco continuo durante al menos 24 horas ante alto voltaje, pérdida de conciencia o arritmia.",
                            "La reanimación en quemadura eléctrica exige un objetivo mayor de fluidos (4 mL/kg/%SCQ si hay lesión cutánea amplia, ajustando para sostener gasto urinario de 1.0 a 1.5 mL/kg/h o al menos 75–100 mL/h en adultos) hasta lograr que la orina pigmentada se aclare. Debes vigilar activamente signos tempranos de síndrome compartimental en extremidades afectadas y preparar fasciotomía urgente si aparece dolor extremo al estiramiento pasivo o déficit neurovascular.",
                            "En toda quemadura química, la prioridad absoluta es detener el proceso de daño antes de aplicar cualquier pomada: utiliza equipo de protección personal para no contaminarte, retira toda la ropa impregnada, cepilla suavemente polvos secos (como cal o sosa en polvo) antes de mojar y realiza irrigación continua copiosa con agua corriente tibia durante al menos 20 a 30 minutos (más de 60 minutos si se trata de álcalis, que provocan necrosis por licuefacción profunda). Nunca intentes neutralizar un ácido con una base porque la reacción exotérmica empeora la quemadura.",
                            "Las quemaduras oculares químicas exigen lavado inmediato prolongado con solución isotónica y valoración oftalmológica urgente. Un agente particular que todo residente debe reconocer es el ácido fluorhídrico, el cual penetra profundamente quelando calcio e induce hipocalcemia letal y arritmias ventriculares; además del lavado inmediato, requiere aplicación tópica de gel de gluconato de calcio y vigilancia estrecha del calcio sérico y el QT.",
                        ],
                    },
                    {
                        "titulo": "Cuidado inicial de heridas, analgesia y técnica de escarotomía",
                        "rotulos": [
                            "Limpieza y manejo de flictenas",
                            "Cobertura inicial y antibióticos",
                            "Indicaciones de escarotomía urgente",
                            "Líneas anatómicas de incisión",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-quemaduras",
                            "Cuidado agudo sin enfriamiento excesivo y líneas seguras de escarotomía torácica y en extremidades.",
                        ),
                        "puntos": [
                            "Si el traslado a unidad de quemados ocurrirá en las primeras 24 horas, basta retirar ropa adherida no fusionada, limpiar suavemente con agua tibia o solución salina y cubrir con sábanas estériles secas sin aplicar ungüentos grasosos ni sulfadiazina de plata que dificulten la evaluación del especialista receptor. Evita enfriar con agua helada o compresas frías sobre áreas mayores al 10 % SCQ porque precipita hipotermia mortal.",
                            "No se recomiendan antibióticos profilácticos sistémicos de rutina en el quemado agudo porque seleccionan flora resistente sin prevenir sepsis temprana. La analgesia debe administrarse por vía intravenosa en dosis tituladas (opioides de acción rápida como fentanilo o morfina, nunca vía intramuscular ni subcutánea por absorción errática en choque) y siempre debe verificarse el estado de vacunación antitetánica.",
                            "Las quemaduras circunferenciales de espesor total pierden elasticidad y actúan como un torniquete rígido conforme aumenta el edema subyacente. En el tórax provocan dificultad ventilatoria severa y presiones pico elevadas en el ventilador; en extremidades inducen isquemia distal progresiva, dolor profundo, parestesias y pérdida de señal Doppler arterial.",
                            "La escarotomía libera esa constricción mediante incisiones longitudinales que atraviesan ÚNICAMENTE la escara quemada insensible hasta notar separación franca hacia el tejido subcutáneo vital (se realiza habitualmente al pie de cama con electrocauterio, controlando hemostasia puntual). En el tórax se trazan líneas axilares anteriores bilaterales conectadas por una incisión transversal subcostal; en extremidades se efectúan incisiones medial y lateral evitando nervios ulnar y peroneo común.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón con quemadura circunferencial de tercer grado en antebrazo derecho presenta tres horas después aumento de tensión, parestesias en dedos y ausencia de señal Doppler arterial radial pese a elevación de la extremidad. ¿Qué procedimiento requiere y hasta qué profundidad se incide?",
                            "respuesta": "Requiere escarotomía de urgencia mediante incisiones longitudinales medial y lateral atravesando exclusivamente todo el espesor de la escara rígida hasta liberar el edema hacia tejido subcutáneo elástico; si persiste compromiso muscular profundo (especial en eléctrica), se valora fasciotomía.",
                        },
                    },
                    {
                        "titulo": "Criterios de traslado a unidad de quemados (ABA 2022) y estabilización",
                        "rotulos": [
                            "Criterios térmicos y áreas críticas",
                            "Criterios por mecanismo e inhalación",
                            "Población pediátrica y comorbilidades",
                            "Estabilización previa al transporte",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-quemaduras",
                            "Lista de verificación de los criterios actualizados de la American Burn Association (ABA) para consulta y traslado.",
                        ),
                        "puntos": [
                            "Las guías actualizadas de la American Burn Association (ABA 2022) establecen criterios claros de consulta inmediata y consideración de traslado a un centro especializado de quemados. En quemaduras térmicas incluyen: cualquier espesor parcial igual o mayor a 10 % SCQ, cualquier quemadura de espesor total (tercer grado) sin importar su tamaño, y cualquier quemadura potencialmente profunda que afecte cara, manos, pies, genitales, periné o articulaciones mayores por su alto riesgo funcional y estético.",
                            "Asimismo, deben consultarse y referirse todas las quemaduras químicas, todas las lesiones eléctricas de alto voltaje (>=1,000 V) y por rayo (las de bajo voltaje ameritan consulta para descartar secuelas tardías), y todos los pacientes con sospecha clínica de lesión por inhalación aunque la superficie cutánea quemada parezca mínima.",
                            "Otros escenarios que justifican referencia especializada incluyen pacientes pediátricos (<=14 años o <30 kg), personas con comorbilidades médicas graves que compliquen la recuperación (diabetes mal controlada, insuficiencia renal, inmunosupresión), dolor mal controlado y trauma asociado donde la quemadura representa el mayor riesgo. Recuerda la regla de oro: si existe un trauma vital concomitante (como hematoma subdural o bazo roto), primero se estabiliza en un centro de trauma y después se transfiere.",
                            "Antes de subir al paciente a la ambulancia de traslado debes documentar de forma rigurosa la hora exacta de la quemadura, peso, porcentaje calculado en diagrama, balance de líquidos infundidos y uresis horaria, estado de la vía aérea (asegurada si hay riesgo de edema), cobertura seca tibia con manta térmica y comunicación médica directa con el centro receptor.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de reanimación y criterios clave en quemaduras agudas",
                    "columnas": [
                        "Tipo de quemadura",
                        "Fórmula inicial recomendada",
                        "Meta de uresis",
                        "Acción específica crítica",
                    ],
                    "filas": [
                        [
                            "Térmica adulto (ATLS / Parkland)",
                            "2 mL/kg/%SCQ (ATLS) o 4 mL/kg/%SCQ (Parkland)",
                            "0.5 mL/kg/h (30–50 mL/h)",
                            "50 % en 8 h desde el evento; cubrir seco/tibio",
                        ],
                        [
                            "Térmica pediátrica (<30 kg)",
                            "3 mL/kg/%SCQ + mantenimiento glucosado",
                            "1.0 mL/kg/h",
                            "Usar tabla de Lund y Browder; vigilar glucemia",
                        ],
                        [
                            "Eléctrica alto voltaje (>=1,000 V)",
                            "4 mL/kg/%SCQ (titular a pigmento)",
                            "1.0–1.5 mL/kg/h",
                            "ECG/monitoreo 24 h; vigilar compartimental y mioglobinuria",
                        ],
                        [
                            "Química (ácidos / álcalis)",
                            "Según SCQ restante tras descontaminar",
                            "0.5 mL/kg/h",
                            "Cepillar polvo seco + irrigación >=20–60 min; NO neutralizar",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Sumar quemaduras de primer grado (eritema simple) al cálculo de la fórmula de Parkland: provoca fluid creep y síndrome compartimental.",
                    "Iniciar el conteo de las primeras 8 horas al momento de llegada a urgencias en lugar de la hora exacta en que ocurrió la quemadura.",
                    "Intentar neutralizar una quemadura por ácido con base (o viceversa) o aplicar agua fría sobre grandes extensiones corporales.",
                    "Omitir la intubación temprana ante disfonía, hollín orofaríngeo o estridor por esperar desaturación en el oxímetro de pulso.",
                ],
                "perlas": [
                    "El oxímetro de pulso no distingue carboxihemoglobina de oxihemoglobina: ante sospecha de inhalación administra oxígeno al 100 % y mide gasometría.",
                    "La mejor guía para ajustar líquidos hora a hora no es la fórmula matemática sino la uresis horaria (0.5 mL/kg/h en adultos).",
                    "La escarotomía incide únicamente la escara rígida hasta tejido subcutáneo elástico; la fasciotomía abre además las fascias musculares.",
                    "Nunca administres analgesia intramuscular o subcutánea ni antibióticos profilácticos sistémicos de rutina en el gran quemado agudo.",
                    "Cualquier quemadura química, eléctrica de alto voltaje, lesión por inhalación o espesor total de cualquier tamaño amerita consulta a unidad de quemados (ABA 2022).",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al cuarto tema del bloque de trauma: quemaduras térmicas, eléctricas y químicas a nivel R1. Aprenderás a proteger la vía aérea antes de que se edematice, calcular la superficie corporal, titular líquidos sin inundar al paciente y aplicar los criterios vigentes de traslado.",
                "puentes": [
                    "Comencemos con las zonas de Jackson y los datos tempranos de lesión por inhalación que exigen intubación antes de que se cierre la glotis.",
                    "Ahora repasemos la profundidad clínica, la regla de los 9, el método palmar y por qué el eritema solar jamás entra en la fórmula.",
                    "Entremos al cálculo de Parkland y ATLS modificado, destacando la hora cero del accidente, la uresis meta y cómo evitar el fluid creep.",
                    "Revisemos las reglas particulares de las quemaduras eléctricas de alto voltaje y la descontaminación segura de agentes químicos.",
                    "Enseguida hablemos del cuidado inicial limpio y seco, la prohibición de antibióticos profilácticos y la técnica exacta de la escarotomía.",
                    "Cerremos con los criterios actualizados ABA 2022 para traslado a unidad de quemados y el paquete mínimo antes del transporte.",
                ],
                "cierre": "En el paciente quemado recuerda tres principios salvadores: asegura la vía aérea temprano, usa las fórmulas solo como arranque guiándote por la uresis, y rescata la zona de estasis previniendo hipotermia, constricción y sobre-reanimación.",
            },
            "guias": [
                {
                    "nombre": "American Burn Association (ABA) — Burn Center Referral Guidelines",
                    "anio": 2022,
                    "url": "https://ameriburn.org/resources/burn-center-referral-criteria/",
                },
                {
                    "nombre": "ACS Committee on Trauma — ATLS 11th Edition (Thermal Injuries)",
                    "anio": 2025,
                    "url": "https://www.facs.org/quality-programs/trauma/education/advanced-trauma-life-support/",
                },
                {
                    "nombre": "ABA Clinical Practice Guidelines on Burn Shock Resuscitation (Cartotto et al., J Burn Care Res)",
                    "anio": 2024,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/37944018/",
                },
                {
                    "nombre": "International Society for Burn Injuries (ISBI) Practice Guidelines for Burn Care",
                    "anio": 2018,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/30170667/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Cuál de las tres zonas de Jackson en una quemadura térmica es rescatable mediante reanimación adecuada?",
                    "La zona intermedia de estasis (perfusión comprometida pero viable), evitando hipotensión, desecación e infección.",
                ),
                card(
                    "¿Qué grado de quemadura NUNCA debe incluirse al calcular el porcentaje de superficie corporal quemada (SCQ)?",
                    "La quemadura superficial de primer grado (eritema simple sin flictenas).",
                ),
                card(
                    "En la regla de los 9 de Wallace en adultos, ¿qué porcentaje corresponde a cabeza, cada brazo, tronco anterior y cada pierna?",
                    "Cabeza/cuello 9 %, cada extremidad superior 9 %, tronco anterior 18 %, tronco posterior 18 %, cada extremidad inferior 18 % y periné 1 %.",
                ),
                card(
                    "¿A qué porcentaje aproximado de SCQ equivale la palma completa con los dedos cerrados del propio paciente?",
                    "Aproximadamente al 1 % de su superficie corporal total (método palmar útil en quemaduras irregulares).",
                ),
                card(
                    "¿Cuál es la fórmula clásica de Parkland vs el arranque conservador de ATLS en quemadura térmica adulta?",
                    "Parkland: 4 mL × kg × %SCQ; ATLS actual: 2 mL × kg × %SCQ en adultos (50 % en las primeras 8 h desde el evento y 50 % en las 16 h siguientes).",
                ),
                card(
                    "¿A partir de qué momento exacto corre el reloj de las primeras 8 horas en la reanimación hídrica del quemado?",
                    "Desde la HORA EXACTA en que ocurrió la quemadura, nunca desde la hora de ingreso a urgencias.",
                ),
                card(
                    "¿Cuáles son las metas de gasto urinario horario en adultos térmicos, niños <30 kg y quemaduras eléctricas?",
                    "Adultos térmicos 0.5 mL/kg/h; niños <30 kg 1.0 mL/kg/h; eléctricas con mioglobinuria 1.0–1.5 mL/kg/h hasta aclarar orina.",
                ),
                card(
                    "¿Por qué la oximetría de pulso resulta engañosa en la lesión por inhalación con monóxido de carbono?",
                    "Porque el oxímetro estándar lee carboxihemoglobina igual que oxihemoglobina y arroja saturaciones falsamente normales.",
                ),
                card(
                    "¿Qué cuidado inmediato exige una quemadura química por polvo seco antes de iniciar irrigación abundante?",
                    "Retirar ropa contaminada y cepillar primero el polvo seco para evitar activar calor exotérmico al contacto con el agua; luego irrigar >=20–60 min.",
                ),
                card(
                    "¿Cuál es el riesgo específico grave y antídoto tópico de la quemadura por ácido fluorhídrico?",
                    "Hipocalcemia aguda letal y arritmias ventriculares; aplicar gel de gluconato de calcio tópico tras irrigación y monitorizar calcio y QT.",
                ),
                card(
                    "¿Qué diferencia anatómica existe entre una escarotomía y una fasciotomía?",
                    "La escarotomía incide únicamente la escara quemada hasta tejido subcutáneo elástico; la fasciotomía abre además los compartimientos fasciales musculares.",
                ),
                card(
                    "¿Qué criterios térmicos obligan a consultar o trasladar a una unidad de quemados según ABA 2022?",
                    "Espesor parcial >=10 % SCQ, cualquier espesor total, áreas críticas (cara, manos, pies, genitales, periné, articulaciones mayores), inhalación, eléctrica >=1,000 V o química.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 80 kg sufrió quemaduras de 2.º grado profundo en 30 % SCQ y de 1.er grado (eritema) en 10 % SCQ hace exactamente 2 horas. Con la fórmula clásica de Parkland, ¿cuál es el volumen correcto total para 24 horas?",
                    [
                        "4 × 80 × 40 = 12,800 mL",
                        "4 × 80 × 30 = 9,600 mL",
                        "2 × 80 × 40 = 6,400 mL",
                        "4 × 80 × 10 = 3,200 mL",
                    ],
                    1,
                    "Solo se incluyen quemaduras de 2.º y 3.er grado (30 % SCQ); el eritema de primer grado jamás se suma a la fórmula.",
                ),
                preg(
                    "En el paciente anterior (9,600 mL totales en 24 h) que llegó 2 horas después del accidente, ¿cuánto volumen debe pasar en las siguientes 6 horas?",
                    [
                        "4,800 mL en 6 horas (800 mL/h)",
                        "4,800 mL en 8 horas (600 mL/h)",
                        "9,600 mL en 6 horas (1,600 mL/h)",
                        "2,400 mL en 6 horas (400 mL/h)",
                    ],
                    0,
                    "La primera mitad (4,800 mL) debe completarse dentro de las primeras 8 horas desde la quemadura; al haber transcurrido 2 horas, restan 6 horas.",
                ),
                preg(
                    "Un adulto con quemaduras del 45 % SCQ recibe Ringer lactato y durante dos horas seguidas mantiene uresis de 120 mL/h (~1.5 mL/kg/h) sin mioglobinuria. ¿Cuál es la conducta correcta?",
                    [
                        "Mantener igual la velocidad teórica de Parkland sin modificarla",
                        "Aumentar la infusión un 50 % para prevenir hipotensión",
                        "Reducir gradualmente la velocidad de infusión (20–30 %) para evitar sobrecarga hídrica y fluid creep",
                        "Administrar un diurético de asa y retirar la sonda vesical",
                    ],
                    2,
                    "La uresis guía la reanimación; mantener el ritmo fijo ante uresis excesiva desencadena edema masivo, síndrome compartimental y falla orgánica.",
                ),
                preg(
                    "Un rescatista escapa de un incendio en sótano con quemaduras faciales, vibrisas nasales chamuscadas, hollín en lengua y disfonía leve; su SpO2 por oxímetro es 99 %. ¿Qué haces de inmediato?",
                    [
                        "Confiar en el oxímetro y dar oxígeno únicamente si baja de 90 %",
                        "Preparar intubación endotraqueal temprana con tubo grueso (7.5–8.0 mm), dar oxígeno 100 % y medir carboxihemoglobina",
                        "Administrar antibióticos profilácticos y nebulizar esteroides sin asegurar la vía aérea",
                        "Aplicar sulfadiazina de plata en la boca antes de trasladar",
                    ],
                    1,
                    "Los signos de lesión por inhalación exigen asegurar la vía aérea antes de que el edema supraglótico impida intubar; la SpO2 es falsamente normal en intoxicación por CO.",
                ),
                preg(
                    "Un electricista toca un cable de 13,000 V y presenta una pequeña quemadura seca en palma derecha y otra en pie izquierdo. ¿Cuál es tu prioridad durante las primeras 24 horas?",
                    [
                        "Alta con curación local porque la superficie cutánea es <2 %",
                        "Monitoreo cardiaco continuo, hidratación vigorosa con meta de uresis 1.0–1.5 mL/kg/h, vigilancia de rabdomiólisis y síndrome compartimental",
                        "Aplicar hielo directamente sobre la palma para reducir edema",
                        "Dar solo vía oral si el paciente camina sin dolor",
                    ],
                    1,
                    "Las lesiones de alto voltaje causan necrosis muscular profunda, arritmias letales y rabdomiólisis aunque la piel visible luzca mínima.",
                ),
                preg(
                    "Cae sosa cáustica (álcali fuerte) en el antebrazo de un trabajador. ¿Cuál es el principio fundamental del tratamiento inicial?",
                    [
                        "Aplicar vinagre o ácido débil sobre el brazo para neutralizar la sosa",
                        "Retirar ropa impregnada, cepillar residuos secos e irrigar con abundante agua corriente tibia al menos 30 a 60 minutos",
                        "Cubrir de inmediato con pomada grasa sin lavar la piel",
                        "Realizar escarotomía antes de retirar el producto químico",
                    ],
                    1,
                    "Nunca se neutraliza un agente químico por la reacción térmica destructiva; se descontamina retirando sólidos e irrigando copiosamente.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes cumple criterio formal ABA 2022 para traslado o consulta inmediata a una unidad especializada de quemados?",
                    [
                        "Quemadura solar de primer grado en espalda sin flictenas",
                        "Quemadura superficial de 2 % en muslo en adulto sano sin dolor",
                        "Quemadura de espesor parcial profundo de 4 % en dorso de mano derecha y dedos",
                        "Abrasión cutánea superficial de 1 cm en rodilla",
                    ],
                    2,
                    "Cualquier quemadura profunda en manos, cara, pies, genitales, periné o articulaciones mayores requiere referencia a centro de quemados por riesgo funcional.",
                ),
                preg(
                    "Un paciente con quemadura circunferencial de tercer grado en tórax desarrolla presión pico altísima en el ventilador e hipoxemia aguda cuatro horas después del ingreso. ¿Qué procedimiento corrige el problema de inmediato?",
                    [
                        "Escarotomía torácica en líneas axilares anteriores bilaterales conectadas por incisión transversal subcostal",
                        "Vendaje torácico elástico compresivo para sostener la escara",
                        "Administración de un tercer litro de solución salina fría",
                        "Cambiar el tubo endotraqueal a uno más pequeño",
                    ],
                    0,
                    "La escara rígida circunferencial impide la expansión costal; la escarotomía torácica libera de inmediato la distensibilidad de la pared.",
                ),
            ],
            "caso": {
                "titulo": "Gran quemado con sospecha de inhalación en urgencias",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa un varón de 70 kg rescatado de un incendio en cuarto cerrado hace 1 hora. Presenta quemaduras de 2.º y 3.er grado en tronco anterior, cara y ambas extremidades superiores (~40 % SCQ), hollín en orofaringe y ronquera incipiente; SpO2 98 %. ¿Cuál es tu prioridad inmediata?",
                        "opciones": [
                            {
                                "t": "Intubación endotraqueal temprana con tubo 7.5–8.0 mm, oxígeno al 100 %, gasometría con COHb y dos accesos IV gruesos",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Acertaste. Aseguraste la vía aérea antes de que el edema supraglótico la ocluya y no confiaste en la oximetría falsa ante posible CO.",
                            },
                            {
                                "t": "Aplicar crema de sulfadiazina de plata en todo el cuerpo y vigilar SpO2 sin intubar",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: retrasar la vía aérea ante hollín y ronquera puede culminar en imposibilidad total de intubar minutos después.",
                            },
                            {
                                "t": "Colocar sábanas empapadas en agua helada sobre el tronco durante una hora",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Peligroso: el enfriamiento agresivo en quemaduras extensas precipita hipotermia grave y coagulopatía.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La vía aérea ya está asegurada. Llegó 1 hora después de la quemadura. Usando Parkland clásico (4 mL/kg/%SCQ) con Ringer lactato, ¿cuál es el ritmo inicial para completar la primera mitad en las 7 horas restantes y qué parámetro usarás para titular?",
                        "opciones": [
                            {
                                "t": "5,600 mL en 7 h (~800 mL/h) y titular hora a hora por uresis meta de 35 mL/h (0.5 mL/kg/h)",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente cálculo. Respetaste la hora cero del accidente (1 h transcurrida -> quedan 7 h) y priorizaste la uresis.",
                            },
                            {
                                "t": "11,200 mL de solución salina en 8 horas sin colocar sonda vesical",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error grave: es el doble del volumen correcto, provoca acidosis hiperclorémica y no permite titular por gasto urinario.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Dos horas después la presión pico en el ventilador sube de 22 a 42 cmH2O y cae la saturación; la quemadura en tronco anterior y posterior es circunferencial y acartonada. ¿Qué realizas?",
                        "opciones": [
                            {
                                "t": "Descartar neumotórax y ejecutar escarotomía torácica en líneas axilares anteriores unidas por incisión subcostal, coordinando traslado ABA 2022",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Impecable manejo quirúrgico. Liberaste la restricción parietal torácica y garantizaste referencia a centro especializado.",
                            },
                            {
                                "t": "Mantener sin incidir y aplicar antibiótico profiláctico triple intravenoso",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto. Los antibióticos no resuelven la constricción mecánica causada por una escara circunferencial rígida.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor ATLS y ABA. Aseguraste la vía aérea de manera preventiva, calculaste correctamente los líquidos desde la hora de la lesión, realizaste escarotomía ante restricción torácica y activaste traslado a unidad de quemados.",
                    },
                },
            },
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b5-trauma-tejidos-blandos-mordeduras",
            "titulo": "Trauma de tejidos blandos y mordeduras",
            "anio": "R1",
            "bloque": 5,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Abordaje integral de heridas complejas, control de hemorragia externa (torniquete y agentes hemostáticos), profilaxis antitetánica y protocolo antirrábico postexposición.",
            "minutos": 19,
            "preguntaInicial": "Llega un paciente de 42 años tras mordedura profunda de perro callejero en mano derecha hace dos horas, con esquema antitetánico desconocido y sin vacuna antirrábica previa: ¿cierras la herida de forma primaria, qué antibiótico indicas y cuál es el paquete completo de tétanos y rabia?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Aunque las heridas de tejidos blandos suelen catalogarse como 'menores' cuando no involucran cavidades corporales mayores, un error básico en su atención inicial desencadena exanguinación prevenible, sepsis necrotizante, pérdida funcional de la mano o infecciones mortales como el tétanos y la rabia. En esta lección final del bloque de trauma aprenderás el control sistemático de la hemorragia externa bajo los principios de STOP THE BLEED, la técnica correcta de torniquete y empaquetamiento hemostático, el desbridamiento e irrigación de heridas complejas, el criterio seguro para diferir o cerrar una herida y los esquemas exactos de profilaxis antitetánica, antibiótica y antirrábica según las guías internacionales vigentes.",
                "secciones": [
                    {
                        "titulo": "Evaluación sistemática y preparación de heridas complejas de tejidos blandos",
                        "rotulos": [
                            "Examen neurovascular y tendinoso",
                            "Irrigación abundante y desbridamiento",
                            "Cuerpos extraños e imagen selectiva",
                            "Anestesia local y exploración",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-tejidos-blandos",
                            "Protocolo integral para control de hemorragia externa, manejo de heridas complejas y profilaxis antitetánica/antirrábica.",
                        ),
                        "puntos": [
                            "Antes de anestesiar o suturar cualquier herida compleja en una extremidad o en la cara, evalúa y documenta meticulosamente la función distal: pulsos arteriales, llenado capilar, sensibilidad discriminativa en territorios nerviosos clave (mediano, radial, ulnar) y movimiento activo contra resistencia de tendones flexores y extensores. Hacerlo después del bloqueo local impide detectar una sección nerviosa parcial o total.",
                            "La irrigación mecánica copiosa es la intervención aislada más eficaz para reducir la carga bacteriana y prevenir infección de sitio herido. Utiliza solución salina isotónica o agua potable corriente estéril a presión moderada (jeringa de 20–35 mL con aguja gruesa o catéter 18G) usando entre 100 y 250 mL o más según grado de suciedad, evitando antisépticos concentrados citotóxicos como peróxido de hidrógeno o yodopovidona pura dentro del tejido abierto.",
                            "El desbridamiento conservador retira todo tejido desvitalizado, contaminado con tierra, grasa desprendida o bordes contundidos no viables, ya que actúan como caldo de cultivo para anaerobios y retrasan la cicatrización. En zonas anatómicas con tejido insustituible como la cara, los párpados, los labios y las manos, el desbridamiento debe ser extremadamente ahorrador para no comprometer reconstrucción funcional ni cosmética.",
                            "Siempre sospecha y busca cuerpos extraños retenidos (vidrio, grava, fragmentos de madera, metal o dientes en mordeduras) mediante exploración visual cuidadosa en campo exangüe e imagen dirigida: las radiografías simples identifican vidrio y metal radiopacos, mientras que el ultrasonido resulta superior para fragmentos radiolúcidos como madera o plástico. En heridas profundas nunca cierres a ciegas sin explorar el fondo completo.",
                        ],
                    },
                    {
                        "titulo": "Control de hemorragia externa: presión, empaquetamiento y torniquete",
                        "rotulos": [
                            "Principios STOP THE BLEED",
                            "Colocación correcta del torniquete",
                            "Tiempos de seguridad y no aflojar",
                            "Empaquetamiento y agentes hemostáticos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Impacto sistémico de la pérdida sanguínea e inflamación microvascular cuando el control local de hemorragia se retrasa.",
                        ),
                        "puntos": [
                            "El programa STOP THE BLEED del Colegio Americano de Cirujanos define tres técnicas directas para detener hemorragia externa amenazante para la vida: presión firme y continua con ambas manos sobre el sitio exacto de sangrado, empaquetamiento profundo de la cavidad de la herida en zonas de unión (axila, ingle, cuello) y aplicación temprana de torniquete arterial en extremidades cuando el sangrado no cede o es pulsátil arterial.",
                            "El torniquete comercial (tipo CAT o SOFTT) se coloca sobre la piel expuesta o ropa delgada entre 5 y 7 cm proximal a la herida, jamás sobre una articulación (codo o rodilla) ni sobre bolsillos abultados. Debe apretarse con el molinete hasta que cese por completo el sangrado brillante y desaparezca el pulso distal (advierte al paciente que causará dolor intenso real), asegurando la barra en el seguro y anotando claramente la hora exacta de aplicación con marcador indeleble.",
                            "En entornos civiles urbanos con traslado rápido, un torniquete bien aplicado puede mantenerse de forma segura hasta por dos horas sin necrosis isquémica irreversible. Jamás aflojes periódicamente el torniquete durante la espera prehospitalaria o en la sala de choque 'para dar aire al tejido', pues cada liberación reanuda la hemorragia exsanguinante y el sangrado oculto en heridas graves.",
                            "Cuando la hemorragia proviene de un sitio no apto para torniquete —ingle, axila o base del cuello—, realiza empaquetamiento firme directo hasta el fondo del vaso con gasas impregnadas en agentes hemostáticos modernos (caolín o quitosano) seguido de presión manual sostenida durante al menos tres a cinco minutos continuos (diez minutos si usas gasa convencional sin hemostático) antes de colocar vendaje compresivo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa un ciclista con laceración arterial profunda en antebrazo derecho con torniquete aplicado hace 45 minutos que logró detener totalmente el sangrado. Un compañero sugiere aflojarlo cinco minutos cada media hora para evitar gangrena. ¿Aceptas la indicación?",
                            "respuesta": "No. Aflojar un torniquete antes de contar con control vascular quirúrgico definitivo provoca pérdida sanguínea recurrente y mayor mortalidad; debe permanecer firme anotando la hora de colocación hasta su retiro controlado en quirófano (<2 h idealmente).",
                        },
                    },
                    {
                        "titulo": "Decisiones de cierre primario frente a cierre diferido y profilaxis antibiótica",
                        "rotulos": [
                            "Cuándo cerrar de forma primaria",
                            "Cuándo diferir o dejar abierto",
                            "Indicaciones de antibiótico preventivo",
                            "Elección de antibiótico por mecanismo",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-tejidos-blandos",
                            "Criterios quirúrgicos para elegir entre cierre primario seguro, aproximación cosmética facial o cierre primario diferido.",
                        ),
                        "puntos": [
                            "Las heridas limpias de bordes nítidos con menos de 6 a 12 horas en extremidades o tronco (y hasta 24 horas en el rostro debido a su riquísima irrigación vascular) suelen beneficiarse de cierre primario tras irrigación y desbridamiento cuidadosos. Para el afrontamiento cutáneo emplea suturas no absorbibles monofilamento finas (5-0 o 6-0 en cara, 3-0 o 4-0 en tronco y extremidades) evitando estrangular los bordes por exceso de tensión.",
                            "En cambio, está contraindicado el cierre primario hermético en heridas muy contaminadas con tierra, materia fecal o saliva, lesiones por aplastamiento con necrosis dudosa, heridas punzantes profundas, lesiones que llevan demasiado tiempo sin aseo y mordeduras en manos o pies. En estos escenarios se prefiere dejar la herida abierta para granulación (cierre por segunda intención) o realizar cierre primario diferido en 3 a 5 días si luce limpia.",
                            "La única excepción clásica al cierre de mordeduras son las heridas faciales estéticamente críticas: tras irrigación vigorosa, desbridamiento delicado y cobertura antibiótica profiláctica, pueden aproximarse de forma primaria (usando idealmente pocos puntos laxos) porque el riesgo de infección en rostro es mucho menor y la secuela cicatricial sin cierre resulta devastadora.",
                            "La profilaxis antibiótica oral durante 3 a 5 días no se prescribe en toda laceración limpia, pero SÍ está indicada en mordeduras moderadas o graves, cualquier mordedura en mano, pie o cara, lesiones penetrantes de cápsula articular o hueso, pacientes inmunocomprometidos, diabéticos, esplenectomizados o con hepatopatía crónica. El esquema de primera línea para mordeduras es amoxicilina-clavulanato (875/125 mg VO c/12 h), que cubre eficientemente Pasteurella, estreptococos, estafilococos y anaerobios.",
                        ],
                    },
                    {
                        "titulo": "Mordeduras de perro, gato y humanas: microbiología e infecciones críticas",
                        "rotulos": [
                            "Flora oral de perro y gato",
                            "Peligro de mordedura felina y cerrada",
                            "Mordedura humana (puño cerrado)",
                            "Manejo de infección establecida",
                        ],
                        "figura": fig_png(
                            "infec-nb3-fascitis",
                            "Extensión profunda de infecciones de tejidos blandos en planos fasciales y señales de progresión necrotizante.",
                        ),
                        "puntos": [
                            "Las mordeduras de perro son las más frecuentes y producen principalmente lesiones por aplastamiento y desgarro tisular; las de gato son menos comunes pero se infectan hasta en el 50 % de los casos debido a que sus dientes afilados inoculan bacterias profundamente dentro de tendones, vainas y articulaciones. El patógeno característico de aparición rápida (<24 horas) en ambas es Pasteurella multocida, acompañada de Staphylococcus, Streptococcus, anaerobios orales y, en asplénicos, el grave riesgo de sepsis fulminante por Capnocytophaga canimorsus.",
                            "En las mordeduras humanas el espectro incluye estreptococos, Staphylococcus aureus, anaerobios y Eikenella corrodens, bacteria naturalmente resistente a cefalosporinas de primera generación y clindamicina. Todo paciente que consulta por una laceración sobre los nudillos tras un golpe contra dientes ajenos ('lesión en puño cerrado' o fight bite) debe explorarse minuciosamente en posición de puño porque al extender la mano el defecto tendinoso y capsular se retrae y oculta la inoculación intraarticular.",
                            "Una trampa terapéutica clásica en urgencias es prescribir cefalexina, dicloxacilina o clindamicina en monoterapia para mordeduras: estos fármacos NO cubren Pasteurella multocida ni Eikenella corrodens. En pacientes con alergia grave a penicilina se utilizan combinaciones como doxiciclina o fluoroquinolona o trimetoprim-sulfametoxazol MÁS metronidazol o clindamicina para asegurar cobertura anaerobia completa.",
                            "Si la herida acude ya con eritema expansivo, pus, fiebre o sospecha de tenosinovitis flexora (los cuatro signos de Kanavel en la mano: dedo en ligera flexión, aumento de volumen fusiforme, dolor a la palpación de la vaina y dolor intenso a la extensión pasiva), se toman cultivos, se inicia antibiótico intravenoso (p. ej., ampicilina-sulbactam) y se coordina desbridamiento y lavado quirúrgico de urgencia.",
                        ],
                    },
                    {
                        "titulo": "Profilaxis antitetánica y antirrábica paso a paso (guías CDC)",
                        "rotulos": [
                            "Matriz antitetánica limpia vs sucia",
                            "Inmunoglobulina antitetánica (TIG)",
                            "Manejo local y HRIG antirrábica",
                            "Esquema vacunal antirrábico vigente",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b5-svg-tejidos-blandos",
                            "Árbol práctico de decisión para vacuna Td/Tdap, TIG, lavado virucida, HRIG y esquema de vacunación antirrábica postexposición.",
                        ),
                        "puntos": [
                            "La prevención del tétanos depende del tipo de herida (limpia/menor frente a sucia, contaminada, punzante, mordedura, quemadura o tejido desvitalizado) y del antecedente vacunal. Si el paciente tiene menos de 3 dosis o desconoce su esquema: aplica vacuna (Tdap o Td) siempre, y añade inmunoglobulina antitetánica humana (TIG 250 UI IM en sitio anatómico distinto) en TODA herida sucia o mordedura. Si tiene 3 o más dosis: aplica refuerzo solo si pasaron >10 años en herida limpia o >5 años en herida sucia/mordedura.",
                            "En personas con infección por VIH o inmunodeficiencia grave que sufran una herida sucia o contaminada, las guías CDC recomiendan administrar TIG independientemente de cuántas dosis de vacuna antitetánica hayan recibido antes. Nunca sustituyas el lavado y el desbridamiento por antibióticos pensando que previenen el tétanos.",
                            "Ante toda exposición con riesgo de rabia (mordedura, rasguño o contacto de saliva con mucosas por fauna silvestre, murciélago o animal doméstico no observable o con conducta anormal), el primer paso obligatorio es el lavado inmediato y vigoroso durante 15 minutos con agua abundante y jabón, seguido idealmente de antiséptico virucida como yodopovidona. Esta medida mecánica simple reduce drásticamente el inóculo viral.",
                            "En un paciente NO vacunado previamente contra la rabia, la profilaxis postexposición (PEP) integra dos elementos: inmunoglobulina antirrábica humana (HRIG 20 UI/kg) en el día 0 —infiltrando el máximo volumen anatómicamente posible dentro y alrededor de la herida, y el remanente IM en un sitio distante— más la serie de 4 dosis de vacuna antirrábica intramuscular en el DELTOIDES los días 0, 3, 7 y 14 (5 dosis agregando día 28 si hay inmunosupresión). En pacientes previamente vacunados NO se aplica HRIG y solo se dan dos refuerzos los días 0 y 3. Nunca inyectes la vacuna en el glúteo por baja respuesta inmune.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un adulto de 60 kg sin vacunación previa contra rabia ni tétanos sufre mordedura profunda de perro callejero no localizable en muslo derecho. ¿Cuál es la dosis exacta de HRIG y en qué músculo jamás debes aplicar la vacuna antirrábica?",
                            "respuesta": "HRIG: 20 UI/kg = 1,200 UI, infiltrando todo lo posible en y alrededor de la herida (el resto IM distante en el día 0) más vacuna en deltoides días 0, 3, 7 y 14 (y Tdap + TIG en sitios separados). La vacuna antirrábica JAMÁS se aplica en la región glútea.",
                        },
                    },
                    {
                        "titulo": "Signos de alarma, detección de infección necrotizante y referencia oportuna",
                        "rotulos": [
                            "Señales de infección necrotizante",
                            "Criterios de ingreso hospitalario",
                            "Educación de signos de alarma",
                            "Vigilancia y reporte epidemiológico",
                        ],
                        "figura": fig_png(
                            "infec-nb3-fascitis",
                            "Diferenciación temprana entre celulitis simple y fascitis necrotizante que exige desbridamiento quirúrgico radical urgente.",
                        ),
                        "puntos": [
                            "La amenaza más grave en los días posteriores a un trauma de tejidos blandos es la infección necrotizante de tejidos blandos (fascitis necrotizante). Debes sospecharla ante dolor desproporcionado respecto a la apariencia cutánea, progresión rapidísima del eritema en cuestión de horas, edema leñoso, flictenas hemorrágicas, coloración violácea o crepitación subcutánea acompañada de taquicardia, hipotensión o deterioro mental.",
                            "La fascitis necrotizante es una emergencia quirúrgica absoluta donde ninguna tomografía ni antibiótico sustituye el ingreso inmediato a quirófano para desbridamiento amplio de todo tejido necrótico hasta sangrado sano, cultivo profundo y antibióticos intravenosos de amplio espectro incluyendo clindamicina o linezolid para frenar producción de toxinas estreptocócicas.",
                            "Deben hospitalizarse para observación y antibioticoterapia intravenosa las heridas de tejidos blandos asociadas con síntomas sistémicos, afectación de mano con sospecha de tenosinovitis o artritis séptica, celulitis progresiva tras falla de manejo oral, heridas extensas que requieren reparación compleja y pacientes inmunocomprometidos o sin posibilidad de seguimiento cercano.",
                            "En todo paciente egresado desde urgencias con mordedura o herida suturada se programará revisión clínica a las 48 a 72 horas, documentando datos de alarma claros para retorno inmediato (enrojecimiento que se extiende, aumento del dolor, pus, fiebre o pérdida de movilidad) y cumpliendo en México con la notificación epidemiológica correspondiente ante sospecha de rabia en coordinación con salud pública.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de profilaxis antitetánica y antirrábica (CDC)",
                    "columnas": [
                        "Escenario / vacuna previa",
                        "Herida limpia menor",
                        "Herida sucia / mordedura",
                        "Detalle crítico de aplicación",
                    ],
                    "filas": [
                        [
                            "Tétanos: <3 dosis o desconocida",
                            "Vacuna Tdap/Td (NO TIG)",
                            "Vacuna Tdap/Td + TIG 250 UI",
                            "Aplicar en jeringas y sitios anatómicos distintos",
                        ],
                        [
                            "Tétanos: >=3 dosis previas",
                            "Refuerzo solo si >10 años",
                            "Refuerzo solo si >5 años",
                            "TIG obligatoria en VIH/inmunodeprimido + sucia",
                        ],
                        [
                            "Rabia: NO vacunado previo",
                            "Según riesgo animal",
                            "HRIG 20 UI/kg + 4 dosis (0,3,7,14)",
                            "Infiltrar HRIG en herida; vacuna en DELTOIDES",
                        ],
                        [
                            "Rabia: vacunado previo",
                            "Según riesgo animal",
                            "2 dosis (días 0 y 3); NO HRIG",
                            "Inmunocomprometido no vacunado: 5 dosis (0,3,7,14,28)",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Aflojar el torniquete cada 30 minutos durante el traslado prehospitalario o urgencias: reactiva hemorragia exsanguinante mortal.",
                    "Cerrar herméticamente de forma primaria una mordedura profunda en mano o pie o recetar cefalexina/clindamicina sola (no cubre Pasteurella ni Eikenella).",
                    "Aplicar la vacuna antirrábica en el glúteo o mezclar la inmunoglobulina (HRIG/TIG) en la misma jeringa que la vacuna.",
                    "Omitir el desbridamiento quirúrgico urgente ante dolor desproporcionado, flictenas hemorrágicas o progresión veloz del eritema.",
                ],
                "perlas": [
                    "Evalúa y documenta pulsos, sensibilidad y función tendinosa SIEMPRE antes de aplicar anestesia local en una herida compleja.",
                    "Un torniquete comercial se coloca 5–7 cm proximal a la herida, nunca sobre articulación, y permanece puesto con hora registrada hasta el quirófano.",
                    "Las mordeduras faciales son la excepción clásica que puede cerrarse de forma primaria tras irrigación abundante y amoxicilina-clavulanato.",
                    "Amoxicilina-clavulanato es el antibiótico oral de 1.ª línea en mordeduras porque cubre Pasteurella multocida, Eikenella corrodens, cocos y anaerobios.",
                    "El lavado vigoroso con agua y jabón durante 15 minutos es la primera y más potente medida contra el virus de la rabia.",
                    "En una herida en nudillo tras golpe contra dientes ('fight bite'), explora en posición de puño para no pasar por alto perforación capsular o tendinosa.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al último tema del Bloque 5 de Cirugía General R1: trauma de tejidos blandos y mordeduras. Integrarás el control rápido de la hemorragia externa, la decisión segura entre cierre y vigilancia abierta, y los esquemas exactos de tétanos y rabia.",
                "puentes": [
                    "Iniciemos con la exploración neurovascular previa a la anestesia, la irrigación abundante y la búsqueda dirigida de cuerpos extraños.",
                    "Ahora revisemos las reglas STOP THE BLEED: cómo colocar un torniquete sin errores y cuándo usar gasas hemostáticas en zonas de unión.",
                    "Pasemos a la decisión entre cierre primario, excepción facial y cuándo dejar abierta una herida contaminada o indicar antibiótico.",
                    "Revisemos la microbiología peligrosa de las mordeduras de perro, gato y humanas, incluyendo la clásica lesión en puño cerrado.",
                    "Entremos en detalle a la matriz antitetánica y al protocolo completo de profilaxis antirrábica postexposición con HRIG y vacuna en deltoides.",
                    "Cerremos reconociendo de forma precoz la fascitis necrotizante, los criterios de ingreso y el reporte epidemiológico en urgencias.",
                ],
                "cierre": "Cuatro gestos simples previenen tragedias en tejidos blandos: detén el sangrado sin aflojar el torniquete, irriga con abundancia sin cerrar mordeduras riesgosas en mano, cubre Pasteurella y Eikenella con amoxicilina-clavulanato y completa tétanos y rabia sin fallar en sitio ni dosis.",
            },
            "guias": [
                {
                    "nombre": "ACS STOP THE BLEED — Official Bleeding Control Program",
                    "anio": 2024,
                    "url": "https://www.stopthebleed.org/",
                },
                {
                    "nombre": "IDSA Practice Guidelines for Skin and Soft Tissue Infections: Animal & Human Bites (Stevens et al., Clin Infect Dis)",
                    "anio": 2014,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/24973422/",
                },
                {
                    "nombre": "CDC Clinical Guidance for Tetanus Prophylaxis in Wound Management",
                    "anio": 2024,
                    "url": "https://www.cdc.gov/tetanus/hcp/clinical-guidance/index.html",
                },
                {
                    "nombre": "CDC Rabies Post-Exposure Prophylaxis (PEP) Clinical Care Guidelines",
                    "anio": 2024,
                    "url": "https://www.cdc.gov/rabies/hcp/clinical-care/index.html",
                },
            ],
            "tarjetas": [
                card(
                    "¿Cuál es la distancia y ubicación correcta para colocar un torniquete arterial en una extremidad?",
                    "5 a 7 cm proximal a la herida, apretado hasta detener el sangrado y pulso distal, anotando hora exacta y nunca sobre una articulación.",
                ),
                card(
                    "¿Cuántos minutos de presión sostenida se recomiendan tras empaquetar una herida de unión con gasa hemostática vs gasa simple?",
                    "Al menos 3 a 5 minutos continuos con gasa hemostática (caolín/quitosano) o 10 minutos con gasa convencional sin hemostático.",
                ),
                card(
                    "¿Por qué está prohibido aflojar periódicamente un torniquete durante el traslado civil urbano (<2 h)?",
                    "Porque cada liberación reanuda hemorragia arterial letal y aumenta la mortalidad sin evitar la isquemia en traslados menores a dos horas.",
                ),
                card(
                    "¿Qué paso diagnóstico es obligatorio realizar ANTES de infiltrar anestesia local en una herida compleja de extremidad?",
                    "Evaluar y documentar pulsos distales, llenado capilar, sensibilidad de nervios específicos y movilidad tendinosa activa.",
                ),
                card(
                    "¿Cuál es la única excepción anatómica habitual para realizar cierre primario en mordeduras limpiadas adecuadamente?",
                    "Las heridas en el rostro (por su excelente vascularidad y alto impacto estético), siempre con irrigación abundante y antibiótico profiláctico.",
                ),
                card(
                    "¿Cuál es el antibiótico oral de primera línea para profilaxis y tratamiento de mordeduras de perro, gato y humanas?",
                    "Amoxicilina-clavulanato (cubre Pasteurella multocida, Eikenella corrodens, Staphylococcus, Streptococcus y anaerobios).",
                ),
                card(
                    "¿Por qué falla la cefalexina o la clindamicina en monoterapia ante mordeduras animales o humanas?",
                    "Porque NO cubren adecuadamente Pasteurella multocida (perro/gato) ni Eikenella corrodens (mordedura humana).",
                ),
                card(
                    "¿Qué bacteria grave se asocia a sepsis fulminante tras mordedura de perro en pacientes asplénicos o con cirrosis?",
                    "Capnocytophaga canimorsus (bacilo gramnegativo de rápida progresión séptica).",
                ),
                card(
                    "En un paciente con >=3 dosis previas de vacuna antitetánica, ¿tras cuántos años se aplica refuerzo en herida limpia vs sucia/mordedura?",
                    "Más de 10 años en herida limpia menor; más de 5 años en herida sucia, contaminada, punzante o mordedura.",
                ),
                card(
                    "¿Cuándo debe aplicarse inmunoglobulina antitetánica humana (TIG 250 UI IM) en el manejo de heridas?",
                    "En toda herida sucia o mordedura cuando el paciente tiene <3 dosis, esquema desconocido o inmunodeficiencia grave/VIH.",
                ),
                card(
                    "¿Cuál es la dosis, sitio de aplicación y calendario completo de la PEP antirrábica en un adulto inmunocompetente no vacunado?",
                    "HRIG 20 UI/kg infiltrada en y alrededor de la herida (remanente IM distante) + 4 dosis de vacuna en DELTOIDES los días 0, 3, 7 y 14.",
                ),
                card(
                    "¿Cómo varía la profilaxis antirrábica postexposición en una persona que YA fue vacunada previamente?",
                    "Solo requiere 2 dosis de refuerzo en deltoides los días 0 y 3; la inmunoglobulina antirrábica (HRIG) está contraindicada/no indicada.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 36 años sufre herida profunda con sierra eléctrica en pierna derecha con sangrado arterial en chorro. El equipo aplica presión pero continúa sangrando profusamente. ¿Cuál es la acción más correcta?",
                    [
                        "Aplicar torniquete comercial 5–7 cm proximal a la herida sobre piel/ropa delgada, apretar hasta detener sangrado y anotar hora exacta",
                        "Colocar el torniquete directamente sobre la rodilla para comprimir mejor el hueso",
                        "Aflojar el torniquete cada 20 minutos mientras espera quirófano",
                        "Aplicar agua oxigenada pura dentro de la arteria para cauterizarla",
                    ],
                    0,
                    "El torniquete proximal no articular detiene la hemorragia exsanguinante de extremidades y debe permanecer fijo con hora registrada hasta quirófano.",
                ),
                preg(
                    "Un varón de 29 años tiene una herida punzante penetrante de 2 cm en la región inguinal izquierda con sangrado venoso y arterial abundante no compresible por torniquete. ¿Cuál es la maniobra indicada?",
                    [
                        "Intentar colocar un torniquete alrededor del cuello",
                        "Empaquetar profundamente la herida con gasa hemostática y aplicar presión manual firme continua 3–5 minutos",
                        "Suturar la piel superficial para ocultar la sangre",
                        "Esperar biometría hemática antes de tocar la herida",
                    ],
                    1,
                    "En zonas de unión (ingle, axila) donde el torniquete no aplica, el empaquetamiento profundo con gasa hemostática y presión sostenida salva la vida.",
                ),
                preg(
                    "Una mujer de 35 años acude por mordedura profunda de gato en el dorso de la mano derecha hace 3 horas. ¿Qué conducta sobre cierre y antibiótico es la más adecuada?",
                    [
                        "Cierre primario hermético y cefalexina oral en monoterapia",
                        "Irrigación abundante, desbridamiento conservador, dejar abierta/sin cierre primario y prescribir amoxicilina-clavulanato",
                        "Aplicar sutura continua bajo tensión sin antibiótico",
                        "Alta sin lavado porque la herida es pequeña y puntiforme",
                    ],
                    1,
                    "Las mordeduras de gato en mano tienen altísimo riesgo de infección profunda por Pasteurella; no se cierran primariamente y requieren amoxicilina-clavulanato.",
                ),
                preg(
                    "Un joven sufre laceración pequeña de 1.5 cm en el nudillo del dedo medio derecho tras golpear los dientes de otra persona en una riña. ¿Qué maniobra clínica es indispensable para no pasar por alto una artritis séptica futura?",
                    [
                        "Cerrar la piel con cianoacrilato sin explorar el fondo",
                        "Explorar la herida en posición de puño cerrado para visualizar alineación real de tendón y cápsula articular",
                        "Recetar únicamente paracetamol y hielo local",
                        "Indicar clindamicina en monoterapia por 3 días",
                    ],
                    1,
                    "En la lesión en puño cerrado ('fight bite'), la herida capsular y tendinosa queda oculta cuando el paciente extiende la mano; además exige cubrir Eikenella corrodens.",
                ),
                preg(
                    "Una paciente de 48 años con esquema completo de tétanos (>3 dosis) cuya última vacuna fue hace 7 años sufre una herida profunda sucia por mordedura de perro. ¿Qué profilaxis antitetánica corresponde?",
                    [
                        "Ninguna porque solo han pasado 7 años",
                        "Solo vacuna Tdap/Td de refuerzo (sin TIG)",
                        "Vacuna Tdap/Td más inmunoglobulina antitetánica humana (TIG)",
                        "Solo TIG sin vacuna",
                    ],
                    1,
                    "En heridas sucias o mordeduras con >=3 dosis previas, el refuerzo está indicado si han transcurrido más de 5 años, sin requerir TIG.",
                ),
                preg(
                    "Un paciente de 30 años previamente sano con esquema antitetánico DESCONOCIDO llega con una herida contaminada con tierra y estiércol. ¿Cuál es la indicación correcta?",
                    [
                        "No vacunar hasta verificar cartilla en casa la próxima semana",
                        "Solo aplicar vacuna Td en el brazo izquierdo",
                        "Aplicar vacuna Tdap/Td Y además inmunoglobulina antitetánica humana (TIG 250 UI IM) en sitios anatómicos separados",
                        "Administrar únicamente cefazolina oral por 5 días",
                    ],
                    2,
                    "Toda herida sucia en paciente con esquema desconocido o <3 dosis requiere inmunización activa (vacuna) y pasiva (TIG) en sitios distintos.",
                ),
                preg(
                    "Un hombre de 70 kg sin vacunación previa contra rabia es mordido por un perro callejero no localizable. Además de lavar 15 minutos con agua y jabón, ¿cómo se administra la inmunoglobulina antirrábica humana (HRIG)?",
                    [
                        "20 UI/kg (1,400 UI) infiltrando el máximo posible dentro y alrededor de la herida y el remanente IM en sitio distante en el día 0",
                        "Inyectar toda la dosis dentro de la misma jeringa que la vacuna en el glúteo",
                        "No usar HRIG y dar solo 2 dosis de vacuna",
                        "Administrar 100 UI/kg vía oral durante 14 días",
                    ],
                    0,
                    "La HRIG (20 UI/kg) se infiltra localmente para neutralizar el virus en el sitio de entrada; nunca se mezcla con la vacuna ni se omite en no vacunados.",
                ),
                preg(
                    "Dos días después de una herida por astilla sucia en muslo, un paciente regresa con dolor desproporcionado, fiebre de 39 °C, flictenas hemorrágicas y eritema violáceo que avanzó 8 cm en cuatro horas. ¿Cuál es la conducta vital inmediata?",
                    [
                        "Cambiar de antibiótico oral y citarlo en 48 horas",
                        "Realizar ultrasonido ambulatorio antes de decidir hospitalización",
                        "Activar desbridamiento quirúrgico radical urgente en quirófano, cultivos profundos y antibióticos IV de amplio espectro (incluyendo clindamicina/linezolid)",
                        "Aplicar compresas tibias y vendaje compresivo cerrado",
                    ],
                    2,
                    "El cuadro clásico de fascitis necrotizante es una emergencia quirúrgica absoluta donde solo el desbridamiento inmediato salva la vida.",
                ),
            ],
            "caso": {
                "titulo": "Mordedura profunda de perro con riesgo hemorrágico, tétanos y rabia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa un varón de 40 años (75 kg) mordido hace 90 minutos por un perro callejero que huyó. Tiene laceración profunda en antebrazo derecho con sangrado activo oscuro que cede con presión directa, y una herida de 3 cm en mejilla derecha. Desconoce cuándo recibió su última vacuna antitetánica y nunca se vacunó contra rabia. ¿Qué haces primero?",
                        "opciones": [
                            {
                                "t": "Documentar función neurovascular y tendinosa distal, realizar lavado vigoroso con agua y jabón 15 minutos e irrigar abundantemente con solución salina",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente inicio. La exploración neurovascular previa y el lavado virucida mecánico son las piedras angulares iniciales.",
                            },
                            {
                                "t": "Suturar herméticamente el antebrazo antes de lavar para detener el sangrado",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: atrapar saliva y bacterias dentro del antebrazo dispara infección profunda y riesgo de rabia.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Tras la limpieza y descartar lesión tendinosa o vascular mayor, debes decidir el cierre de ambas heridas y el esquema antibiótico. ¿Qué opción es la más correcta?",
                        "opciones": [
                            {
                                "t": "Dejar abierta la herida profunda del antebrazo para vigilancia/cierre diferido, realizar aproximación cuidadosa en la mejilla e iniciar amoxicilina-clavulanato",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo basado en evidencia: aplicas la excepción facial con profilaxis adecuada y cubres Pasteurella y anaerobios.",
                            },
                            {
                                "t": "Cerrar ambos sitios de forma hermética y recetar únicamente cefalexina oral",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error: las mordeduras de extremidades no se cierran primariamente y cefalexina no cubre Pasteurella multocida.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Falta completar la profilaxis antitetánica y antirrábica en este adulto de 75 kg no vacunado previamente. ¿Cuál es el paquete completo correcto?",
                        "opciones": [
                            {
                                "t": "Tdap + TIG 250 UI IM en sitios separados; HRIG 1,500 UI (20 UI/kg) infiltrada en heridas (resto IM distante) + vacuna antirrábica en DELTOIDES días 0, 3, 7 y 14",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Impecable. Aplicaste las dosis exactas y sitios correctos sin mezclar biológicos ni usar la región glútea.",
                            },
                            {
                                "t": "Solo vacuna antitetánica sin TIG y vacuna antirrábica en el glúteo días 0 y 3 sin HRIG",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error grave: esquema insuficiente tanto en tétanos como en rabia, además de sitio ineficaz (glúteo).",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia. Integraste exploración neurovascular previa, lavado virucida, decisión selectiva de cierre, antibioticoterapia correcta y profilaxis completa contra tétanos y rabia.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(5, build_lessons(), anio="R1")
