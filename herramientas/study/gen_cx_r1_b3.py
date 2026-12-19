"""Generador de Cirugía General R1 Bloque 3: Abdomen Agudo y Patología Quirúrgica Frecuente (Nivel R1).
Produce apps/study/galeria/cx-r1-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r1-b3-svg-abdomen-agudo",
        "Abordaje sistemático del abdomen agudo en urgencias",
        "5 síndromes · Exploración dirigida · Imagen racional · Criterios de laparotomía",
        [
            (
                "CLASIFICACIÓN",
                "Inflamatorio, obstructivo, perforativo, vascular y hemorrágico",
                "El patrón del dolor orienta el mecanismo: insidioso y localizado (inflamatorio), cólico con vómito (obstructivo), súbito en puñalada (perforativo), desproporcionado al examen (vascular) o con choque (hemorrágico).",
            ),
            (
                "ESTABILIZACIÓN",
                "ABCDE, accesos gruesos, analgesia segura y laboratorio",
                "Dos vías 16–18G, cristaloides, sonda Foley si choque, BH, QS, electrolitos, lactato, lipasa, PFH y prueba de embarazo. La analgesia temprana titulada no enmascara la irritación peritoneal.",
            ),
            (
                "IMAGEN RACIONAL",
                "Radiografía, ultrasonido dirigido y TC contrastada",
                "USG en vía biliar, pelvis y embarazo; TC contrastada es el estándar en abdomen agudo no traumático adulto. En choque inestable con hemoperitoneo o peritonitis franca, no retrases quirófano por imagen.",
            ),
            (
                "ALERTA ROJA",
                "Signos de irritación peritoneal e inestabilidad hemodinámica",
                "Rigidez en tabla, rebote difuso, neumoperitoneo libre, lactato elevado con dolor desproporcionado o choque refractario obligan a valoración quirúrgica inmediata y control temprano del foco.",
            ),
        ],
        nota="La reanimación y la reevaluación clínica seriada preceden a la imagen; el dolor abdominal indiferenciado sin diagnóstico claro exige vigilancia estrecha.",
    )
    write_clinical_svg(
        "cx-r1-b3-svg-apendicitis",
        "Apendicitis aguda: diagnóstico escalonado y manejo quirúrgico",
        "Alvarado / AIR · USG vs TC · No complicada vs complicada · Laparoscopía vs abierta",
        [
            (
                "ESCALAS CLÍNICAS",
                "Alvarado y AIR para estratificar probabilidad",
                "Migración del dolor a FID, anorexia, náusea, defensa en McBurney, fiebre y leucocitosis con neutrofilia. AIR incorpora PCR y gradúa la defensa; puntaje bajo (<5) permite observación o alta segura.",
            ),
            (
                "IMAGEN",
                "Ultrasonido de primera línea en jóvenes/embarazo; TC en adultos",
                "USG busca estructura tubular no compresible >6 mm con apendicolito o grasa ecogénica. En adultos con duda diagnóstica, TC con contraste logra sensibilidad y especificidad >95 %.",
            ),
            (
                "ESCENARIO CLÍNICO",
                "No complicada vs perforada, absceso o plastrón",
                "No complicada: apendicectomía temprana (estándar laparoscópico). Absceso >3–4 cm o plastrón estable: antibiótico IV y drenaje percutáneo; reevaluar colonoscopía en >40 años.",
            ),
            (
                "QUIRÓFANO",
                "Profilaxis antibiótica, técnica laparoscópica y abierta",
                "Cefazolina/ceftriaxona + metronidazol preincisional. En laparoscopía: tres trócares, sección del mesoapéndice y ligadura de base sana. En abierta: incisión McBurney o Rockey-Davis.",
            ),
        ],
        nota="En mujeres en edad fértil realiza siempre prueba de embarazo y USG pélvico para descartar embarazo ectópico, torsión ovárica o enfermedad pélvica inflamatoria.",
    )
    write_clinical_svg(
        "cx-r1-b3-svg-biliar-tokio",
        "Patología biliar benigna: criterios de Tokio y visión crítica",
        "Cólico vs colecistitis · Grados TG18 I–III · Visión crítica de Strasberg · Estrategia de rescate",
        [
            (
                "DIAGNÓSTICO TG18",
                "Signos locales (A) + sistémicos (B) + imagen (C)",
                "A: Murphy o dolor/masa en HCD. B: fiebre, PCR elevada o leucocitosis. C: pared engrosada >3–4 mm, edema, líquido pericolecístico o Murphy ecográfico. A+B+C confirma colecistitis aguda.",
            ),
            (
                "GRAVEDAD TG18",
                "Grado I (leve), II (moderada) y III (disfunción orgánica)",
                "Grado II: leucocitos >18,000, masa palpable, >72 h de evolución o inflamación local grave. Grado III: falla cardiovascular, neurológica, respiratoria, renal (Cr >2), hepática (INR >1.5) o plaquetas <100,000.",
            ),
            (
                "VISIÓN CRÍTICA",
                "Los 3 requisitos obligatorios de Strasberg (CVS)",
                "1) Triángulo hepatocístico libre de grasa y tejido fibroso; 2) tercio inferior de la vesícula despegado de la placa cística; 3) solo dos estructuras entran a la vesícula. No se requiere ver el colédoco.",
            ),
            (
                "RESCATE SEGURO",
                "Cuando no se obtiene CVS: detenerse y cambiar táctica",
                "Ante inflamación severa o anatomía hostil, realiza pausa de seguridad, pide apoyo senior, efectúa colangiografía o opta por colecistectomía subtotal (fenestrada o reconstitutiva) antes de clipar a ciegas.",
            ),
        ],
        nota="La causa principal de lesión mayor de la vía biliar es la ilusión perceptiva de confundir el colédoco con el conducto cístico; nunca cortes ni clipes sin CVS.",
    )
    write_clinical_svg(
        "cx-r1-b3-svg-obstruccion",
        "Obstrucción intestinal mecánica e íleo: triage y contraste hidrosoluble",
        "Bridas vs hernias · Íleo paralítico · Gastrografin 24 h · Criterios quirúrgicos",
        [
            (
                "ETIOLOGÍA",
                "Intestino delgado (bridas, hernias, tumores) vs íleo",
                "Bridas/adherencias son la primera causa en pacientes con cirugías previas; hernias encarceladas o estranguladas predominan en abdomen virgen. El íleo paralítico no tiene punto de transición mecánico.",
            ),
            (
                "IMAGEN / TC",
                "Punto de transición, asa cerrada y signos de isquemia",
                "La TC contrastada identifica nivel y causa. Busca signos de estrangulación: realce parietal disminuido, neumatosis, gas portal, líquido libre denso, ingurgitación mesentérica y signo del remolino.",
            ),
            (
                "MANEJO INICIAL",
                "Reanimación, descompresión SNG y contraste hidrosoluble",
                "Sin peritonitis ni estrangulación: ayuno, cristaloides, corrección de electrolitos (K, Mg) y SNG si distensión o vómito. Gastrografin: si llega al colon a las 24 h, alta probabilidad de resolución no operatoria.",
            ),
            (
                "CIRUGÍA URGENTE",
                "Indicaciones absolutas y límite temporal de 72 horas",
                "Exploración inmediata si peritonitis, choque, fiebre persistente, acidosis láctica, dolor continuo, hernia irreductible estrangulada o asa cerrada. Si falla manejo conservador a las 72 h, operar.",
            ),
        ],
        nota="Explora siempre todos los orificios herniarios (inguinal, femoral, umbilical e incisionales) en cualquier paciente con obstrucción intestinal, especialmente ancianos.",
    )
    write_clinical_svg(
        "cx-r1-b3-svg-ulcera-hinchey",
        "Úlcera péptica complicada y diverticulitis aguda (Hinchey)",
        "Parche de Graham · Riesgo Forrest · Clasificación de Hinchey modificada · Control de foco",
        [
            (
                "ÚLCERA PERFORADA",
                "Neumoperitoneo, reanimación y parche de Graham",
                "Dolor epigástrico súbito en tabla; TC confirma aire libre. Reanimación, IBP IV y antibiótico de amplio espectro. Reparación laparoscópica o abierta con parche de epiplón (Graham) y biopsia en úlceras gástricas.",
            ),
            (
                "SANGRADO ULCEROSO",
                "Reanimación restrictiva, IBP IV y hemostasia endoscópica",
                "Umbral transfusional Hb <7 g/dL (<8 en cardiopatía isquémica). Forrest Ia–IIa exige terapia endoscópica dual. Si falla endoscopía o persiste choque: embolización arterial o cirugía hemostática urgente.",
            ),
            (
                "HINCHEY 0–II",
                "Diverticulitis leve y abscesos pericólicos o pélvicos",
                "0: leve clínica. Ia: flemón/inflamación pericólica confinada. Ib: absceso pericólico <=4 cm. II: absceso pélvico, distante o retroperitoneal. Antibiótico selectivo en Ia; drenaje percutáneo si absceso >=4 cm.",
            ),
            (
                "HINCHEY III–IV",
                "Peritonitis purulenta y fecaloidea: cirugía urgente",
                "III: peritonitis purulenta generalizada. IV: peritonitis fecaloidea (alta mortalidad). Reanimación, antibiótico IV amplio y control quirúrgico: Hartmann en inestables/contaminación grave o resección con anastomosis selectiva.",
            ),
        ],
        nota="En úlcera perforada siempre busca e inicia erradicación de Helicobacter pylori y suspende AINEs al egreso; tras diverticulitis complicada, colonoscopía a las 6–8 semanas.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b3-abdomen-agudo-abordaje",
            "titulo": "Abordaje sistemático del abdomen agudo",
            "anio": "R1",
            "bloque": 3,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Clasificación fisiopatológica del abdomen agudo en cinco síndromes, exploración abdominal sistemática, analgesia temprana segura, selección racional de imagen y criterios de laparotomía urgente.",
            "minutos": 18,
            "preguntaInicial": "Un varón de 64 años llega a urgencias con dolor abdominal súbito de intensidad 10/10, diaforesis, PA 88/54 mmHg, FC 122 lpm y abdomen en tabla. ¿Qué acciones simultáneas ejecutas en los primeros diez minutos y por qué no debes enviarlo primero a tomografía?",
            "repasoClase": [1, 2, 3, 5, 6],
            "resumen": {
                "intro": "El abdomen agudo es el síndrome quirúrgico por excelencia en las guardias de Cirugía General R1 y se define como dolor abdominal de inicio súbito o evolución reciente menor de una semana que exige descartar de forma prioritaria patología potencialmente mortal o susceptible de intervención quirúrgica urgente. Más que memorizar listas interminables de diagnósticos diferenciales, el residente eficaz adopta un método clínico disciplinado: primero estabiliza la vía aérea y la perfusión tisular, clasifica el cuadro dentro de uno de los cinco grandes síndromes fisiopatológicos, ejecuta una exploración abdominal ordenada junto con estudios dirigidos, administra analgesia segura y decide con criterio cuándo observar, cuándo pedir tomografía y cuándo subir de inmediato al quirófano sin perder minutos vitales.",
                "secciones": [
                    {
                        "titulo": "Clasificación fisiopatológica en cinco grandes síndromes abdominales",
                        "rotulos": [
                            "Síndrome inflamatorio y evolución",
                            "Síndrome obstructivo y vómito",
                            "Síndrome perforativo súbito",
                            "Síndrome vascular y hemorrágico",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-abdomen-agudo",
                            "Clasificación fisiopatológica del abdomen agudo en cinco síndromes operativos para el residente de primer año.",
                        ),
                        "puntos": [
                            "El síndrome inflamatorio incluye apendicitis aguda, colecistitis, diverticulitis y pancreatitis. Suele comenzar como dolor visceral difuso y mal localizado en la línea media —epigastrio, mesogastrio o hipogastrio— para luego migrar hacia el cuadrante afectado cuando el proceso irrita el peritoneo parietal, acompañándose de fiebre, náusea, anorexia, leucocitosis y defensa focal progresiva en horas.",
                            "El síndrome obstructivo surge por impedimento mecánico al tránsito intestinal secundario a bridas, hernias encarceladas, neoplasias o vólvulos. Se caracteriza por dolor cólico rítmico en oleadas, distensión abdominal creciente, náusea, vómito cuyo aspecto orienta el nivel —bilioso si es proximal y fecaloideo si es distal— e incapacidad para canalizar gases o evacuar.",
                            "El síndrome perforativo resulta de la ruptura de una víscera hueca como úlcera péptica, colon diverticular o apéndice gangrenado. Produce dolor de instauración brusca en puñalada, recordado con el minuto exacto, seguido de irritación peritoneal química y bacteriana difusa, contractura involuntaria en tabla, abolición de ruidos peristálticos y frecuentemente neumoperitoneo subdiafragmático.",
                            "El síndrome vascular agudo —isquemia mesentérica trombótica, embólica o por bajo gasto— destaca clásicamente por dolor abdominal intensísimo desproporcionado a una exploración física inicialmente blanda, junto con acidosis metabólica y lactato elevado. En contraste, el síndrome hemorrágico por ruptura de aneurisma aórtico, embarazo ectópico o trauma cursa con hipotensión, palidez, taquicardia, síncope y distensión progresiva con choque hipovolémico.",
                        ],
                    },
                    {
                        "titulo": "Historia clínica dirigida y exploración abdominal sistemática",
                        "rotulos": [
                            "Interrogatorio temporal y migración",
                            "Antecedentes y banderas ginecológicas",
                            "Inspección, auscultación y percusión",
                            "Palpación, orificios herniarios y tacto",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "Referencia anatómica biliopancreática y retroperitoneal para orientar la exploración dirigida del dolor abdominal superior.",
                        ),
                        "puntos": [
                            "El interrogatorio estructurado con la nemotecnia ALICIA o equivalente evalúa inicio exacto, localización inicial, migración, irradiación —hombro derecho en vesícula, espalda en pancreatitis o aorta, ingle en cólico renoureteral—, carácter, intensidad y factores que agravan o alivian el dolor. Aclara además síntomas urinarios, respiratorios, última menstruación y presencia de sangrado digestivo.",
                            "Indaga sistemáticamente cirugías abdominales previas, hernias conocidas, consumo de AINEs, esteroides, anticoagulantes o alcohol, fibrilación auricular para sospechar embolia mesentérica, comorbilidades cardiovasculares e inmunosupresión, ya que el anciano, el diabético y el paciente con corticoides pueden presentar peritonitis grave con fiebre ausente y escasa defensa abdominal.",
                            "Explora siempre con buena iluminación desde el tórax inferior hasta el tercio proximal de los muslos. Inspecciona cicatrices, distensión, asimetrías, equimosis y movimiento respiratorio abdominal. Ausculta antes de palpar para detectar ruidos metálicos de lucha o silencio abdominal; luego percute con suavidad buscando timpanismo difuso, pérdida de la matidez hepática por neumoperitoneo o matidez cambiante.",
                            "Inicia la palpación superficial lejos del área más dolorosa para ganar confianza y distinguir defensa voluntaria de rigidez involuntaria verdadera. Evalúa rebote o percusión dolorosa en lugar de maniobras bruscas repetitivas, busca signos específicos como Murphy o McBurney, palpa invariablemente todos los orificios herniarios —incluyendo región femoral— y realiza tacto rectal o pélvico cuando el cuadro lo amerite.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 78 años con fibrilación auricular crónica sin anticoagulación consulta por dolor periumbilical súbito de intensidad 9/10 de tres horas de evolución, con náusea y dos evacuaciones diarreicas escasas. A la exploración tiene abdomen blando, depresible, sin rebote ni rigidez, pero FC 116 lpm y lactato arterial de 4.6 mmol/L. ¿Qué síndrome sospechas y cuál es la conducta prioritaria?",
                            "respuesta": "Sospechas abdomen agudo vascular por isquemia mesentérica aguda embólica, donde el dolor desproporcionado al examen físico benigno y la hiperlactatemia son rasgos cardinales. Requiere reanimación agresiva, anticoagulación sistémica si no hay contraindicación, antibióticos de amplio espectro y angiotomografía abdominal urgente para planear revascularización o laparotomía temprana.",
                        },
                    },
                    {
                        "titulo": "Estabilización inicial, analgesia temprana y laboratorio esencial",
                        "rotulos": [
                            "Reanimación ABCDE y monitoreo",
                            "Analgesia temprana sin enmascarar",
                            "Perfil bioquímico básico dirigido",
                            "Pruebas obligatorias de seguridad",
                        ],
                        "puntos": [
                            "En todo paciente con abdomen agudo potencialmente grave aplica primero el protocolo ABCDE: asegura vía aérea y oxigenoterapia si hay choque o deterioro mental, canaliza dos vías periféricas de calibre grueso 16 a 18G, inicia reanimación con cristaloides balanceados isotónicos titulados a perfusión y coloca sonda vesical para cuantificar diuresis horaria en cuadros sépticos o hemorrágicos.",
                            "Existe amplia evidencia clínica de que la analgesia intravenosa temprana titulada —por ejemplo, paracetamol más opioide de acción corta como morfina o fentanilo— reduce el sufrimiento y facilita una exploración abdominal más fiable sin enmascarar signos de irritación peritoneal ni retrasar el diagnóstico quirúrgico. Lo que sí debe evitarse son los antiinflamatorios no esteroideos si se sospecha úlcera péptica o lesión renal.",
                            "El laboratorio no sustituye la clínica, pero afina el riesgo y el diagnóstico diferencial: solicita biometría hemática con diferencial, química sanguínea con creatinina y electrolitos, gasometría venosa o arterial con lactato como marcador de hipoperfusión e isquemia, pruebas de función hepática completas y lipasa sérica —preferida sobre amilasa— ante dolor abdominal superior.",
                            "Incluye siempre examen general de orina para descartar infección urinaria o nefrolitiasis, tiempos de coagulación junto con grupo y cruce si existe posibilidad de quirófano, y de forma obligatoria una prueba de embarazo en orina o suero en toda mujer en edad fértil con dolor abdominal, independientemente del motivo aparente de consulta o del antecedente declarado.",
                        ],
                    },
                    {
                        "titulo": "Uso racional de estudios de imagen en el servicio de urgencias",
                        "rotulos": [
                            "Papel actual de la radiografía simple",
                            "Ultrasonido focalizado y obstétrico",
                            "Tomografía contrastada como estándar",
                            "Cuándo no retrasar el quirófano",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-abdomen-agudo",
                            "Algoritmo de selección racional de imagen según sospecha sindromática y estabilidad hemodinámica.",
                        ),
                        "puntos": [
                            "La radiografía simple de abdomen en decúbito y bipedestación o tele de tórax tiene sensibilidad y especificidad limitadas para el diagnóstico etiológico global; sin embargo, conserva valor rápido a pie de cama para confirmar neumoperitoneo libre bajo los hemidiafragmas, niveles hidroaéreos escalonados en obstrucción intestinal o cuerpos extraños radioopacos cuando la tomografía no está disponible inmediatamente.",
                            "El ultrasonido abdominal es el estudio inicial de elección en dolor del hipocondrio derecho por patología biliar, en pacientes pediátricos o delgados con sospecha de apendicitis, en mujeres embarazadas para evitar radiación ionizante y en evaluación pélvica transvaginal. Su principal limitación es ser operador-dependiente y perder nitidez con obesidad o distensión aérea abundante.",
                            "La tomografía computarizada abdominopélvica con contraste intravenoso constituye el estándar de oro diagnóstico en el adulto no gestante con abdomen agudo indiferenciado, con sensibilidad superior al 90–95 % para detectar apendicitis, diverticulitis, abscesos, obstrucción en asa cerrada, isquemia mesentérica mediante angio-TC y pequeñas cantidades de aire libre extraluminal o retroperitoneal.",
                            "La estabilidad hemodinámica dicta siempre el orden de las prioridades. Un paciente inestable con peritonitis difusa y neumoperitoneo, con sospecha de ruptura de aneurisma aórtico abdominal o con líquido libre abundante e hipotensión refractaria nunca debe abandonar el área de choque hacia el tomógrafo sin resolución quirúrgica; la ecografía rápida a pie de cama basta para decidir el traslado a quirófano.",
                        ],
                    },
                    {
                        "titulo": "Causas extraabdominales y trampas clínicas en poblaciones especiales",
                        "rotulos": [
                            "Simuladores torácicos y metabólicos",
                            "Presentación atípica en el anciano",
                            "Particularidades en el embarazo",
                            "Paciente diabético o inmunosuprimido",
                        ],
                        "puntos": [
                            "Antes de etiquetar un cuadro como abdomen agudo quirúrgico descarta simuladores extraabdominales potencialmente mortales: infarto agudo al miocardio de cara inferior, neumonía basal, tromboembolia pulmonar, disección aórtica, cetoacidosis diabética, insuficiencia suprarrenal aguda, porfiria e intoxicaciones. Un electrocardiograma oportuno en mayores de 40 años o diabéticos con epigastralgia evita errores catastróficos.",
                            "En el adulto mayor la reserva fisiológica disminuida, la polifarmacia con betabloqueadores o anticoagulantes y la menor sensibilidad visceral atenúan la fiebre, la taquicardia y la defensa abdominal. Más del 20 % de los ancianos con patología quirúrgica grave requieren intervención y presentan tasas altas de perforación temprana, isquemia mesentérica, diverticulitis y hernias femorales inadvertidas. Ante cualquier cambio en el estado mental, hipotensión leve o deterioro renal agudo en un anciano con molestia abdominal discreta, prioriza descartar sepsis abdominal oculta con estudios de imagen tempranos.",
                            "Durante el embarazo los cambios anatómicos desplazan progresivamente el apéndice hacia el flanco o hipocondrio derecho, mientras la leucocitosis fisiológica y la náusea dificultan la interpretación clínica. El ultrasonido es la primera herramienta y la resonancia magnética sin gadolinio constituye el siguiente paso seguro; si existe urgencia quirúrgica clara, la cirugía no debe posponerse por temor infundado, pues la perforación visceral eleva dramáticamente la mortalidad materna y la pérdida fetal en comparación con una intervención oportuna.",
                            "Los pacientes neutropénicos, trasplantados, con VIH avanzado o usuarios crónicos de esteroides pueden desarrollar perforación intestinal, colitis neutropénica o sepsis intraabdominal fulminante con síntomas mínimos y dolor leve. En estos escenarios mantén un umbral bajísimo para solicitar tomografía contrastada precoz, cobertura antibiótica de amplio espectro y seguimiento clínico estrecho. También recuerda el abdomen agudo del paciente hospitalizado o en terapia intensiva, donde la intubación y la sedación obligan a vigilar distensión, aumento de vasopresores, intolerancia enteral y acidosis láctica progresiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 68 años diabético e hipertenso acude por epigastralgia opresiva, náusea y diaforesis de una hora de evolución. Tiene abdomen blando sin Murphy ni rebote y lipasa normal. ¿Qué estudio indispensable debes realizar antes de darlo de alta como probable gastritis?",
                            "respuesta": "Un electrocardiograma de 12 derivaciones de inmediato junto con troponinas seriadas para descartar un síndrome coronario agudo de cara inferior, que en adultos mayores y diabéticos frecuentemente se manifiesta únicamente como dolor epigástrico y síntomas vegetativos.",
                        },
                    },
                    {
                        "titulo": "Indicaciones de laparotomía urgente, observación seriada y control de foco",
                        "rotulos": [
                            "Criterios absolutos de cirugía inmediata",
                            "Vigilancia clínica activa y reevaluación",
                            "Antibioticoterapia empírica oportuna",
                            "Comunicación clara con el cirujano",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Contexto anatómico del tubo digestivo en escenarios de hemorragia o perforación que obligan a control quirúrgico urgente.",
                        ),
                        "puntos": [
                            "Las indicaciones clásicas de intervención quirúrgica urgente o emergente incluyen peritonitis difusa con abdomen en tabla, neumoperitoneo libre o gas retroneumoperitoneal, inestabilidad hemodinámica por hemorragia intraabdominal o aneurisma roto, sospecha alta de isquemia o necrosis intestinal —asa cerrada, neumatosis o gas portal— y sepsis abdominal sin posibilidad de drenaje percutáneo.",
                            "Cuando el diagnóstico es incierto pero el paciente se encuentra hemodinámicamente estable y sin datos de peritonitis, la conducta segura es la observación hospitalaria activa con ayuno, hidratación parenteral, control del dolor y reevaluaciones físicas seriadas cada dos a cuatro horas, idealmente por el mismo examinador, documentando cambios en signos vitales, distensión y sensibilidad focal. Una mejoría clínica progresiva respalda manejo conservador, mientras que la aparición de defensa, fiebre nueva, taquicardia o elevación de lactato redefine la indicación de tomografía o cirugía sin perder tiempo.",
                            "En sospecha de sepsis intraabdominal o perforación visceral inicia antibioticoterapia intravenosa empírica de amplio espectro durante la primera hora sin esperar el ingreso a quirófano, cubriendo bacilos gramnegativos y anaerobios —por ejemplo, ceftriaxona más metronidazol o piperacilina-tazobactam en alto riesgo— ajustándola después según foco y cultivos. En pacientes con riesgo de organismos resistentes o exposición hospitalaria reciente, adapta la cobertura a la ecología microbiana local siguiendo las recomendaciones institucionales de optimización antimicrobiana.",
                            "Al presentar el caso al médico adscrito o al equipo de guardia emplea un formato estructurado como SBAR: edad y estabilidad hemodinámica actual, síndrome sospechado y hallazgos clave de la exploración, laboratorios e imagen relevantes, reanimación ya iniciada y la decisión específica que solicitas —tomografía urgente, ingreso a observación o pase inmediato a quirófano. Asimismo, verifica temprano el consentimiento informado, el ayuno, la disponibilidad de hemoderivados y la reserva de cama en terapia intensiva cuando el riesgo quirúrgico sea alto.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz rápida de los cinco síndromes de abdomen agudo",
                    "columnas": [
                        "Síndrome",
                        "Patrón del dolor",
                        "Hallazgo clave",
                        "Prioridad diagnóstica",
                    ],
                    "filas": [
                        [
                            "Inflamatorio",
                            "Insidioso, visceral que migra y se localiza",
                            "Fiebre, leucocitosis y defensa focal",
                            "USG biliar/apendicular o TC contrastada",
                        ],
                        [
                            "Obstructivo",
                            "Cólico en oleadas con vómito y constipación",
                            "Distensión, cicatrices previas o hernia",
                            "TC contrastada (descartar asa cerrada)",
                        ],
                        [
                            "Perforativo",
                            "Súbito en puñalada con progresión difusa",
                            "Rigidez en tabla y pérdida de matidez hepática",
                            "Reanimación y cirugía (RX/TC si estable)",
                        ],
                        [
                            "Vascular",
                            "Muy intenso, desproporcionado al examen",
                            "Lactato alto, acidosis y FA/aterosclerosis",
                            "Angio-TC urgente y revascularización",
                        ],
                        [
                            "Hemorrágico",
                            "Agudo con mareo, palidez o síncope",
                            "Hipotensión, taquicardia y choque",
                            "ABCDE, hemoderivados y quirófano inmediato",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Dolor abdominal súbito e intenso desproporcionado a un abdomen blando: sospechar isquemia mesentérica aguda hasta demostrar lo contrario.",
                    "Inestabilidad hemodinámica con abdomen en tabla o sospecha de aneurisma aórtico roto: jamás enviar a tomografía retrasando el control quirúrgico.",
                    "Omitir la exploración de los orificios herniarios (sobre todo región femoral en ancianas) ante un cuadro de obstrucción intestinal.",
                    "No solicitar prueba de embarazo en mujer en edad fértil ni electrocardiograma en diabético o adulto mayor con epigastralgia.",
                ],
                "perlas": [
                    "El dolor visceral viaja por fibras autónomas y es difuso en la línea media; el dolor parietal es agudo, bien localizado y produce defensa muscular.",
                    "Administrar analgesia opioide intravenosa temprana titulada mejora el confort y la exploración física sin ocultar la irritación peritoneal verdadera.",
                    "En abdomen agudo no traumático del adulto estable, la tomografía contrastada ofrece el mayor rendimiento diagnóstico global.",
                    "La reevaluación física seriada por el mismo residente cada 2 a 4 horas es la herramienta más valiosa ante un dolor abdominal indiferenciado.",
                    "En ancianos, diabéticos e inmunosuprimidos, la ausencia de fiebre o rebote franco jamás descarta una catástrofe intraabdominal en evolución.",
                    "La estabilidad hemodinámica y la reanimación ABCDE siempre mandan sobre el orden de los estudios de imagen.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al tercer bloque de Cirugía General R1: Abdomen Agudo y Patología Quirúrgica Frecuente. Arrancamos con la habilidad fundamental de toda guardia quirúrgica: el abordaje sistemático del abdomen agudo. Aprenderás a pensar en síndromes, explorar con método, pedir la imagen correcta y reconocer sin dudas al paciente que va directo a quirófano.",
                "puentes": [
                    "Primero ordenemos el mapa mental en cinco síndromes fisiopatológicos: inflamatorio, obstructivo, perforativo, vascular y hemorrágico.",
                    "Con esa sospecha en mente, pasemos a la historia clínica temporal y a la exploración física ordenada, sin olvidar los orificios herniarios ni el contexto ginecológico.",
                    "Antes de cualquier estudio, aseguremos la estabilización ABCDE, la analgesia temprana segura y los laboratorios indispensables que no pueden faltar.",
                    "Ahora definamos cómo usar de manera racional la radiografía simple, el ultrasonido y la tomografía contrastada según el paciente y su estabilidad.",
                    "Revisemos las trampas clínicas que más errores cobran en guardia: los simuladores extraabdominales y las presentaciones atípicas en ancianos, embarazo e inmunosuprimidos.",
                    "Cerremos con los criterios claros de laparotomía urgente, la vigilancia seriada en casos dudosos, el antibiótico oportuno y la presentación estructurada al adscrito.",
                ],
                "cierre": "Domina esta secuencia en cada guardia: reanima primero, clasifica el síndrome, explora de forma completa incluyendo hernias, indica analgesia segura y usa la imagen solo cuando el paciente esté estable y vaya a cambiar tu conducta quirúrgica.",
            },
            "guias": [
                {
                    "nombre": "WSES Guidelines for Management of Acute Appendicitis (contexto abdomen agudo RLQ, Di Saverio et al.)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32293463/",
                },
                {
                    "nombre": "Perforated and Bleeding Peptic Ulcer: WSES Guidelines (Tarasconi et al.)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/31911652/",
                },
                {
                    "nombre": "EAST Practice Management Guideline: Evaluation and Management of Small-Bowel Obstruction",
                    "anio": 2012,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/23117589/",
                },
                {
                    "nombre": "ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding (Laine et al.)",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/33929377/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Cuáles son los cinco grandes síndromes fisiopatológicos en la clasificación del abdomen agudo?",
                    "Inflamatorio, obstructivo, perforativo, vascular y hemorrágico.",
                ),
                card(
                    "¿Cuál es el rasgo clínico clásico que sugiere abdomen agudo vascular por isquemia mesentérica?",
                    "Dolor abdominal súbito e intensísimo desproporcionado a una exploración física inicialmente blanda, acompañado de lactato elevado o acidosis.",
                ),
                card(
                    "¿La analgesia opioide intravenosa temprana enmascara la irritación peritoneal en el abdomen agudo?",
                    "No. La evidencia demuestra que la analgesia titulada alivia el sufrimiento y facilita la exploración sin ocultar signos peritoneales verdaderos.",
                ),
                card(
                    "¿Por qué se prefiere la lipasa sérica sobre la amilasa en el dolor abdominal superior?",
                    "Porque la lipasa tiene mayor sensibilidad y especificidad pancreática y permanece elevada durante más tiempo.",
                ),
                card(
                    "¿Qué estudio obligatorio debe realizarse en toda mujer en edad fértil con dolor abdominal agudo?",
                    "Prueba de embarazo (en orina o suero) para descartar embarazo ectópico u otras urgencias obstétricas antes de irradiar o intervenir.",
                ),
                card(
                    "¿Cuál es el estudio de imagen inicial de elección en sospecha de patología biliar aguda o en el embarazo?",
                    "El ultrasonido abdominal (y pélvico/transvaginal cuando aplique), por su alta precisión biliar y ausencia de radiación ionizante.",
                ),
                card(
                    "¿Cuándo está contraindicado enviar a un paciente con abdomen agudo al tomógrafo?",
                    "Cuando presenta inestabilidad hemodinámica o choque refractario con peritonitis difusa o sospecha de hemorragia masiva que exige quirófano inmediato.",
                ),
                card(
                    "¿Qué signo percutorio sugiere neumoperitoneo libre por perforación de víscera hueca?",
                    "La pérdida o desaparición de la matidez hepática normal a la percusión en el hipocondrio derecho.",
                ),
                card(
                    "¿Qué simulador extraabdominal vital debe descartarse con ECG en mayores de 40 años o diabéticos con epigastralgia?",
                    "El infarto agudo al miocardio de cara inferior, que con frecuencia se manifiesta solo como dolor epigástrico y síntomas vegetativos.",
                ),
                card(
                    "¿Qué regiones anatómicas externas deben revisarse siempre en un paciente con sospecha de abdomen agudo obstructivo?",
                    "Todos los orificios herniarios: umbilical, epigástrico, cicatrices incisionales, región inguinal y especialmente el canal femoral.",
                ),
                card(
                    "¿Cuál es la conducta segura ante un abdomen agudo indiferenciado en un paciente estable sin peritonitis?",
                    "Observación hospitalaria activa con ayuno, hidratación IV y reevaluaciones físicas seriadas cada 2–4 horas por el mismo examinador.",
                ),
                card(
                    "¿En qué intervalo temporal debe iniciarse el antibiótico empírico si se sospecha sepsis intraabdominal por perforación?",
                    "Dentro de la primera hora desde el reconocimiento, cubriendo bacilos gramnegativos y anaerobios sin esperar la entrada a quirófano.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 72 años con antecedente de fibrilación auricular acude por dolor abdominal difuso muy intenso de dos horas de evolución. Su exploración muestra abdomen blando, sin rebote ni rigidez, pero PA 96/60 mmHg, FC 124 lpm y lactato de 5.1 mmol/L. ¿Cuál es el diagnóstico más probable?",
                    [
                        "Isquemia mesentérica aguda de origen embólico",
                        "Apendicitis aguda edematosa temprana",
                        "Cólico biliar no complicado",
                        "Diverticulitis aguda Hinchey Ia",
                    ],
                    0,
                    "El dolor intenso desproporcionado a los hallazgos abdominales en un paciente con fibrilación auricular e hiperlactatemia es la presentación clásica de la isquemia mesentérica aguda (síndrome vascular).",
                ),
                preg(
                    "Una paciente de 28 años acude con dolor en fosa iliaca derecha de 8 horas de evolución y vómito. Antes de considerar tomografía computarizada abdominal con contraste, ¿cuál es el paso de seguridad obligatorio?",
                    [
                        "Administrar dosis doble de AINEs y esperar doce horas en domicilio",
                        "Solicitar una prueba de embarazo en orina o suero",
                        "Indicar radiografía simple de abdomen en dos posiciones de inmediato",
                        "Aplicar enema evacuante para mejorar la ventana acústica",
                    ],
                    1,
                    "Toda mujer en edad fértil con dolor abdominal agudo requiere prueba de embarazo obligatoria para descartar embarazo ectópico y evitar exposición fetal innecesaria a radiación ionizante.",
                ),
                preg(
                    "Respecto al uso de analgesia intravenosa temprana en pacientes adultos con abdomen agudo indiferenciado en urgencias, ¿cuál afirmación es correcta?",
                    [
                        "Debe evitarse por completo hasta contar con el reporte definitivo de tomografía",
                        "Aumenta la tasa de perforaciones inadvertidas y retrasa el pase a quirófano",
                        "La analgesia opioide titulada mejora el confort y la exploración sin enmascarar la irritación peritoneal",
                        "Los antiinflamatorios no esteroideos son la primera línea aun con sospecha de úlcera perforada",
                    ],
                    2,
                    "Los ensayos clínicos y guías coinciden en que la analgesia opioide titulada temprana es segura y no enmascara signos peritoneales verdaderos ni perjudica la toma de decisiones quirúrgicas.",
                ),
                preg(
                    "Un hombre de 61 años llega pálido, diaforético, con dolor lumbar y abdominal súbito, PA 76/44 mmHg, FC 130 lpm y masa pulsátil epigástrica. ¿Cuál es la conducta inmediata más apropiada?",
                    [
                        "Solicitar tomografía trifásica abdominal y esperar resultado en observación",
                        "Realizar lavado peritoneal diagnóstico y endoscopía digestiva alta",
                        "Reanimación controlada, activación de quirófano y cirugía vascular urgente sin retraso por TC",
                        "Administrar 3 litros de solución salina rápida y solicitar ultrasonido programado",
                    ],
                    2,
                    "Un paciente hemodinámicamente inestable con alta sospecha de aneurisma aórtico abdominal roto no debe retrasar su traslado a quirófano para realizarse una tomografía.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos físicos orienta específicamente hacia perforación de víscera hueca con neumoperitoneo libre?",
                    [
                        "Signo de Murphy positivo en inspiración profunda",
                        "Desaparición de la matidez hepática normal a la percusión",
                        "Ruidos intestinales metálicos aumentados en intensidad",
                        "Equimosis en flanco izquierdo sin defensa abdominal",
                    ],
                    1,
                    "El aire libre intraperitoneal se interpone entre la pared abdominal anterior y el hígado en decúbito, provocando timpanismo y pérdida de la matidez hepática (signo de Jobert).",
                ),
                preg(
                    "¿Por qué el diagnóstico de abdomen agudo quirúrgico suele ser más difícil y tardío en adultos mayores o pacientes que toman esteroides crónicos?",
                    [
                        "Porque nunca desarrollan leucocitosis ni elevación de proteína C reactiva",
                        "Porque la respuesta inflamatoria y nociceptiva está atenuada, generando menos fiebre y defensa abdominal",
                        "Porque su tomografía abdominal no logra identificar líquido libre ni aire extraluminal",
                        "Porque las patologías perforativas no ocurren después de los 65 años",
                    ],
                    1,
                    "La inmunosenescencia, los esteroides y la polifarmacia disminuyen la sensibilidad visceral y la respuesta febril o defensiva, enmascarando cuadros graves hasta fases avanzadas.",
                ),
                preg(
                    "¿Cuál es la ventaja principal de la tomografía computarizada con contraste intravenoso frente a la radiografía simple en el abdomen agudo del adulto estable?",
                    [
                        "Elimina por completo la necesidad de realizar exploración física abdominal",
                        "Permite sensibilidad superior al 90 % para identificar causa, gravedad, abscesos, asa cerrada y aire libre mínimo",
                        "No utiliza radiación ionizante y puede repetirse sin restricción en el embarazo",
                        "Sustituye al ultrasonido como primera opción en cólico biliar no complicado",
                    ],
                    1,
                    "La TC contrastada es el estándar en el adulto estable con abdomen agudo indiferenciado porque identifica simultáneamente etiología, complicaciones locales y signos de isquemia o perforación.",
                ),
                preg(
                    "Un paciente de 55 años con epigastralgia intensa súbita, taquipnea y abdomen en tabla tiene diagnóstico presuntivo de perforación visceral y PA 98/64 mmHg. Además de cristaloides y valoración quirúrgica inmediata, ¿qué medida médica debe iniciarse dentro de la primera hora?",
                    [
                        "Antibioticoterapia IV empírica de amplio espectro cubriendo gramnegativos y anaerobios",
                        "Inicio de dieta líquida clara para proteger la mucosa gástrica",
                        "Administración oral de omeprazol y egreso con vigilancia en 48 horas",
                        "Esperar cultivos intraoperatorios antes de aplicar la primera dosis antibiótica",
                    ],
                    0,
                    "En sepsis intraabdominal o perforación visceral, la antibioticoterapia empírica intravenosa temprana (primera hora) reduce morbimortalidad sin esperar al quirófano ni a cultivos.",
                ),
            ],
            "caso": {
                "titulo": "Guardia nocturna: dolor abdominal súbito e inestabilidad",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 66 años con antecedente de tabaquismo e hipertensión arterial acude por dolor abdominal epigástrico y lumbar súbito de 45 minutos, diaforesis fría y síncope breve. Signos vitales: PA 82/48 mmHg, FC 126 lpm, FR 26 rpm, SpO2 93 %. Al palpar hay abdomen tenso con masa pulsátil dolorosa supraumbilical. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {
                                "t": "Asegurar dos vías 16G, activar quirófano/cirugía vascular de emergencia y solicitar cruce de sangre sin retrasar traslado por tomografía",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Correcto. La tríada de hipotensión, dolor abdominal/lumbar súbito y masa pulsátil en paciente inestable exige reanimación hemostática y control quirúrgico inmediato.",
                            },
                            {
                                "t": "Enviar de inmediato a tomografía trifásica abdominal antes de canalizar accesos venosos para confirmar anatomía",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Peligroso: un paciente inestable con alta sospecha de ruptura de aneurisma aórtico puede sufrir paro en el tomógrafo. La estabilización y el aviso a quirófano van primero.",
                            },
                            {
                                "t": "Administrar 4 litros de solución salina rápida buscando presión sistólica de 140 mmHg y pedir lipasa sérica",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. La sobrecarga agresiva de cristaloides rompe el coágulo y empeora la hemorragia por coagulopatía dilucional; en ruptura aórtica se aplica hipotensión permisiva (PAS 80–90 mmHg).",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Ya canalizaste accesos gruesos, activaste banco de sangre y el cirujano vascular baja rumbo a quirófano. El monitor marca PA 86/54 mmHg con paciente consciente y orientado. ¿Qué meta hemodinámica y estudio rápido a pie de cama apoyan el traslado seguro?",
                        "opciones": [
                            {
                                "t": "Mantener hipotensión permisiva (PAS 80–90 mmHg con paciente alerta), transfusión equilibrada lista y ultrasonido focalizado a pie de cama si no retrasa el pase",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente juicio. Mantener perfusión cerebral mínima evitando hipertensión que desplace el trombo reduce la pérdida sanguínea antes del pinzamiento aórtico.",
                            },
                            {
                                "t": "Infundir noradrenalina en dosis altas para llevar la PAS arriba de 150 mmHg mientras se espera el reporte de hemoglobina",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto. Elevar bruscamente la presión arterial incrementa la hemorragia activa antes del control vascular.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al ingresar a sala de choque otro residente pregunta si debería colocarse una sonda nasogástrica y dar ketorolaco IV por el dolor 10/10. ¿Qué indicas?",
                        "opciones": [
                            {
                                "t": "Evitar ketorolaco por sangrado/riñón y omitir maniobras que retrasen el traslado; usar analgesia IV suave solo si no compromete presión ni retrasa la inducción",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Preciso. Los AINEs empeoran función plaquetaria y renal en choque hemorrágico, y nada debe demorar la entrada inmediata a quirófano.",
                            },
                            {
                                "t": "Aplicar ketorolaco 30 mg IV y posponer el traslado hasta colocar sonda nasogástrica y radiografía portátil de abdomen",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error crítico: los AINEs son perjudiciales en choque hemorrágico y retrasar la cirugía por radiografía o SNG aumenta la mortalidad.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Identificaste de inmediato un abdomen agudo hemorrágico por probable ruptura de aneurisma aórtico abdominal, evitaste retrasos innecesarios en tomografía, aplicaste hipotensión permisiva y protegiste al paciente de fármacos contraindicados.",
                    },
                },
            },
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b3-apendicitis-aguda",
            "titulo": "Apendicitis aguda",
            "anio": "R1",
            "bloque": 3,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Fisiopatología y progresión de la apendicitis aguda, escalas clínicas Alvarado y AIR, uso selectivo de ultrasonido y tomografía, apendicitis no complicada versus complicada y técnica quirúrgica laparoscópica y abierta.",
            "minutos": 18,
            "preguntaInicial": "Un varón de 23 años acude con dolor migratorio de mesogastrio a fosa iliaca derecha de 18 horas, anorexia, febrícula de 37.9 °C, defensa en McBurney y leucocitos de 14,200/µL con 84 % de neutrófilos. ¿Qué puntaje Alvarado obtiene y cuál es tu siguiente paso diagnóstico o terapéutico?",
            "repasoClase": [1, 2, 4, 5, 6],
            "resumen": {
                "intro": "La apendicitis aguda es la urgencia quirúrgica abdominal más frecuente a lo largo de la vida y representa el primer procedimiento mayor que todo residente de Cirugía General R1 aprende a diagnosticar y resolver con seguridad. Su presentación clásica suele ser reconocible, pero hasta un tercio de los pacientes acuden con síntomas atípicos según la posición anatómica del apéndice, la edad o el embarazo. La clave del manejo moderno, respaldada por las guías WSES Jerusalem 2020, consiste en integrar escalas clínicas como Alvarado o AIR con imagen selectiva para minimizar apendicectomías negativas, diferenciar temprano la enfermedad no complicada de la complicada y ejecutar una apendicectomía segura por vía laparoscópica o abierta.",
                "secciones": [
                    {
                        "titulo": "Anatomía quirúrgica, fisiopatología y secuencia clínica clásica",
                        "rotulos": [
                            "Anatomía y variantes de posición",
                            "Obstrucción luminal y fases evolutivas",
                            "Migración visceral a somática",
                            "Signos clásicos y sus límites",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-apendicitis",
                            "Progresión clínica, escalas de estratificación y árbol de decisión quirúrgica en apendicitis aguda.",
                        ),
                        "puntos": [
                            "El apéndice cecal nace en la convergencia de las tres tenias colónicas en la cara posteromedial del ciego y está irrigado por la arteria apendicular, rama terminal de la arteria ileocólica contenida en el mesoapéndice. Su posición más frecuente es retrocecal —donde la irritación anterior puede ser discreta—, seguida de pélvica, subcecal y preileal o postileal.",
                            "La obstrucción luminal por un fecalito o apendicolito en adultos o hiperplasia linfoide en jóvenes detiene el drenaje mucoso, eleva la presión intraluminal y compromete primero el retorno venoso y linfático. La progresión secuencial atraviesa fases edematosa o catarral, supurada o flemonosa, gangrenada por isquemia arterial y finalmente perforada con peritonitis localizada, absceso o peritonitis difusa.",
                            "Clínicamente el cuadro típico inicia con dolor visceral sordo en epigastrio o mesogastrio debido a distensión apendicular mediada por fibras autónomas, acompañado habitualmente de anorexia y náusea. Horas después, al inflamarse el peritoneo parietal, el dolor migra y se fija en el cuadrante inferior derecho sobre el punto de McBurney, localizado en la unión del tercio lateral con los dos tercios mediales entre espina iliaca anterosuperior y ombligo.",
                            "Los signos clásicos apoyan la localización pero tienen sensibilidad aislada limitada: Blumberg indica irritación peritoneal por rebote, Rovsing despierta dolor en fosa iliaca derecha al comprimir el colon izquierdo, el signo del psoas sugiere apéndice retrocecal y el del obturador orienta a ubicación pélvica. Ningún signo único confirma ni descarta la enfermedad por sí solo.",
                        ],
                    },
                    {
                        "titulo": "Estratificación de riesgo con escalas clínicas Alvarado y AIR",
                        "rotulos": [
                            "Componentes del puntaje Alvarado",
                            "Ventajas de la escala AIR",
                            "Interpretación práctica por grupos",
                            "Cuidado con escalas en mujeres y ancianos",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-abdomen-agudo",
                            "Integración de escalas clínicas de fosa iliaca derecha dentro del abordaje general del abdomen agudo.",
                        ),
                        "puntos": [
                            "La escala de Alvarado suma hasta 10 puntos combinando síntomas, signos y laboratorio: migración del dolor (1), anorexia (1), náusea o vómito (1), dolor en fosa iliaca derecha (2), rebote (1), temperatura elevada (1), leucocitosis mayor de 10,000/µL (2) y desviación izquierda con neutrofilia mayor del 75 % (1). Su sencillez facilita el cribado inicial en urgencias.",
                            "La escala Appendicitis Inflammatory Response (AIR) alcanza hasta 12 puntos y mejora la especificidad frente a Alvarado al incorporar la proteína C reactiva, cuantificar con mayor precisión la intensidad de la defensa muscular (leve, moderada o grave) y estratificar el recuento de leucocitos y porcentaje de neutrófilos, reduciendo falsos positivos en dolor abdominal inespecífico.",
                            "Según las guías WSES Jerusalem 2020, un puntaje bajo (Alvarado menor de 5 o AIR menor de 5) hace muy improbable la apendicitis aguda y permite observación o egreso con datos de alarma. El grupo intermedio (Alvarado 5–6 o AIR 5–8) requiere invariablemente estudio de imagen dirigido, mientras el riesgo alto (AIR 9–12 o varón joven con Alvarado >=9) permite considerar cirugía directa o TC selectiva según entorno.",
                            "Las escalas clínicas fueron diseñadas para estratificar probabilidad, no para sustituir el juicio quirúrgico. En mujeres en edad fértil con alto riesgo de patología ginecológica concurrente y en adultos mayores donde la neoplasia cecal puede simular apendicitis, se recomienda mantener un umbral bajo para realizar estudio de imagen antes de entrar a quirófano.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 26 años acude con dolor en fosa iliaca derecha de 12 horas sin migración clara, náusea, temperatura 37.3 °C, defensa leve en FID, leucocitos 11,400/µL sin neutrofilia y sin rebote. Su prueba de embarazo es negativa. ¿Cuál es su puntaje Alvarado y qué conducta sigue?",
                            "respuesta": "Obtiene 5 puntos (náusea 1, dolor FID 2, leucocitosis 2), lo que la sitúa en riesgo intermedio. No debe operarse a ciegas ni egresarse sin vigilancia: corresponde solicitar ultrasonido abdominal y pélvico de primera línea (y tomografía o resonancia si resulta inconcluso).",
                        },
                    },
                    {
                        "titulo": "Diagnóstico por imagen selectiva y diagnósticos diferenciales clave",
                        "rotulos": [
                            "Ultrasonido graduado de primera línea",
                            "Tomografía computarizada en adultos",
                            "Resonancia magnética en el embarazo",
                            "Diagnósticos diferenciales frecuentes",
                        ],
                        "puntos": [
                            "El ultrasonido con compresión graduada es el primer estudio en niños, adolescentes, adultos jóvenes delgados y embarazadas. Los criterios sugestivos incluyen estructura tubular aperistáltica y no compresible de diámetro externo mayor de 6 mm, engrosamiento parietal, hiperemia Doppler, presencia de apendicolito hiperecogénico con sombra acústica, grasa periapendicular hiperecóica y líquido libre regional. Si el apéndice no se visualiza por completo, el reporte debe interpretarse como estudio no concluyente y nunca como exclusión definitiva de la enfermedad.",
                            "En adultos con riesgo intermedio o sobrepeso y en pacientes mayores de 40 años, la tomografía computarizada abdominopélvica con contraste intravenoso —con o sin contraste rectal u oral según protocolo— ofrece sensibilidad y especificidad superiores al 95 %. Permite además confirmar perforación, absceso pericólico, flemón o masas neoplásicas del ciego que imitan un proceso infeccioso benigno. La tomografía de baja dosis logra rendimiento comparable en jóvenes seleccionados reduciendo la exposición a radiación ionizante acumulada.",
                            "Durante la gestación, si el ultrasonido no visualiza el apéndice o resulta indeterminado, la resonancia magnética sin gadolinio es el estudio preferido por carecer de radiación ionizante y ofrecer alta exactitud diagnóstica. Si no se dispone de resonancia y la sospecha clínica es alta, no se debe retrasar indebidamente la valoración quirúrgica por riesgo materno-fetal. Recuerda que en el tercer trimestre el útero desplaza el apéndice hacia arriba, por lo que el dolor suele referirse más alto que el punto clásico de McBurney.",
                            "Los diagnósticos diferenciales obligatorios incluyen adenitis mesentérica y gastroenteritis infecciosa en jóvenes; embarazo ectópico, quiste ovárico roto, torsión anexial y enfermedad pélvica inflamatoria en mujeres; diverticulitis de colon derecho o de Meckel, ileítis terminal por enfermedad de Crohn, cólico renoureteral y carcinoma perforado de ciego en adultos mayores. Un interrogatorio dirigido sobre diarrea previa, síntomas urinarios, retraso menstrual y pérdida ponderal reciente ayuda a orientar la imagen adecuada antes de la cirugía.",
                        ],
                    },
                    {
                        "titulo": "Apendicitis no complicada versus complicada: absceso y plastrón",
                        "rotulos": [
                            "Definición de enfermedad complicada",
                            "Antibióticos en apendicitis no complicada",
                            "Manejo de plastrón y absceso grande",
                            "Vigilancia colonoscópica en mayores",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-eii-crohn-cuci",
                            "Referencia intestinal e ileocecal para distinguir apendicitis complicada de ileítis terminal o enfermedad de Crohn.",
                        ),
                        "puntos": [
                            "La apendicitis no complicada abarca las fases edematosa y supurada sin perforación, necrosis extensa, absceso ni peritonitis difusa. En cambio, la apendicitis complicada incluye gangrena transmural, perforación libre, flemón o plastrón inflamatorio y absceso periapendicular o pélvico, cuadros asociados con mayor estancia hospitalaria, infección de sitio quirúrgico y riesgo de sepsis.",
                            "Aunque las guías WSES 2020 y ensayos recientes como CODA demuestran que el manejo no operatorio con antibióticos puede ser una alternativa informada en pacientes adultos seleccionados con apendicitis no complicada sin apendicolito ni sepsis, la tasa de recurrencia alcanza 25 a 40 % a mediano plazo; por ello, la apendicectomía temprana continúa siendo el estándar de primera elección en la mayoría de los casos.",
                            "Cuando el paciente presenta síntomas prolongados (>5–7 días) con plastrón inflamatorio palpable o absceso bien delimitado mayor de 3 a 4 cm sin peritonitis difusa ni choque, la cirugía inmediata conlleva alto riesgo de lesión intestinal y resección cecal innecesaria. En ese escenario se prefiere antibioticoterapia intravenosa de amplio espectro más drenaje percutáneo guiado por ultrasonido o tomografía.",
                            "Tras el manejo no operatorio exitoso de un absceso o plastrón apendicular, sobre todo en pacientes mayores de 40 años, debe realizarse una colonoscopía de seguimiento entre 6 y 8 semanas después de resuelta la inflamación para descartar una neoplasia oculta de colon derecho o apéndice, cuya prevalencia en ese grupo resulta clínicamente significativa.",
                        ],
                    },
                    {
                        "titulo": "Preparación preoperatoria, apendicectomía laparoscópica y técnica abierta",
                        "rotulos": [
                            "Reanimación y profilaxis antibiótica",
                            "Pasos de apendicectomía laparoscópica",
                            "Técnica abierta McBurney y Rockey-Davis",
                            "Qué hacer si el apéndice luce normal",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-apendicitis",
                            "Esquema de los pasos técnicos de seguridad en apendicectomía laparoscópica y abordaje abierto clásico.",
                        ),
                        "puntos": [
                            "Antes de entrar a quirófano asegura hidratación intravenosa, corrección electrolítica, analgesia y una dosis profiláctica de antibiótico en los 60 minutos previos a la incisión —típicamente cefazolina o ceftriaxona más metronidazol— para cubrir flora colónica gramnegativa y anaerobia. En enfermedad no complicada no se requieren dosis adicionales posoperatorias.",
                            "La apendicectomía laparoscópica es el abordaje preferido en la mayoría de los centros por generar menos infección de herida, menor dolor, estancia más corta y excelente exploración en mujeres u obesos. Con tres trócares habituales —umbilical, suprapúbico y fosa iliaca izquierda— se identifica la base siguiendo las tenias, se controla el mesoapéndice con energía bipolar, clips o sutura y se liga la base sana con endoloops o engrapadora.",
                            "El abordaje abierto sigue siendo indispensable cuando no hay equipo laparoscópico, en contraindicación para neumoperitoneo o ante conversión difícil. Se emplea incisión oblicua de McBurney o transversa de Rockey-Davis con separación muscular por planos, exteriorización cuidadosa del ciego, ligadura escalonada del mesoapéndice y resección apendicular en la base con o sin inversión del muñón.",
                            "Si durante una laparoscopía se encuentra un apéndice macroscópicamente normal sin ninguna otra patología evidente —tras inspeccionar íleon distal buscando Meckel o Crohn, colon derecho y pelvis—, las guías WSES sugieren considerar su resección por la posibilidad de inflamación microscópica endoapendicular; si hay otra causa clara que explique el cuadro, trátala sin agregar morbilidad innecesaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una apendicectomía laparoscópica por apendicitis aguda no complicada observas una base apendicular sana y realizas ligadura segura sin perforación ni contaminación peritoneal. ¿Cuántos días de antibióticos intravenosos debes dejar después de la cirugía?",
                            "respuesta": "Ninguno. En apendicitis no complicada basta la profilaxis antibiótica preoperatoria; continuar antibióticos en el posoperatorio no reduce infecciones de sitio quirúrgico y sí aumenta resistencia antimicrobiana, diarrea por Clostridioides difficile y costos hospitalarios.",
                        },
                    },
                    {
                        "titulo": "Antibioticoterapia posoperatoria, complicaciones y seguimiento del R1",
                        "rotulos": [
                            "Duración antibiótica en perforada",
                            "Infección de herida y absceso pélvico",
                            "Íleo, fístula y apendicitis del muñón",
                            "Criterios de egreso y patología final",
                        ],
                        "puntos": [
                            "En apendicitis complicada o perforada con adecuado control quirúrgico del foco, la duración recomendada de antibioticoterapia posoperatoria es de 3 a 5 días guiada por la resolución de la fiebre, la leucocitosis y la tolerancia oral, evitando esquemas empíricos prolongados de 10 a 14 días que solo incrementan efectos adversos y selección bacteriana.",
                            "La complicación más frecuente es la infección de sitio quirúrgico —menor con laparoscopía y extracción dentro de bolsa protectora—, seguida del absceso intraabdominal o pélvico posoperatorio. Sospecha colección si reaparece fiebre en picos, leucocitosis, tenesmo rectal o diarrea entre el quinto y séptimo día; confirma con tomografía y resuelve habitualmente mediante drenaje percutáneo.",
                            "Otras complicaciones relevantes incluyen íleo posoperatorio prolongado, adherencias tardías, fístula enterocutánea o cecal por necrosis de la base no reconocida y la rara apendicitis del muñón cuando se deja un remanente mayor de 0.5 cm por identificación imprecisa de la unión cecocólica. Documentar la base clara en cada cirugía previene este error.",
                            "En apendicitis no complicada puede iniciarse dieta líquida temprana el mismo día y egresar con analgesia oral y signos de alarma claros en menos de 24 a 48 horas. Revisa siempre de forma sistemática el reporte histopatológico definitivo semanas después para detectar hallazgos inesperados como neoplasias neuroendocrinas, mucinosas o parasitosis que requieran seguimiento oncológico o médico adicional. Por último, educa al paciente sobre los datos de alarma que ameritan regreso inmediato a urgencias: fiebre nueva mayor de 38 °C, enrojecimiento o secreción purulenta de las heridas, vómito persistente, dolor abdominal creciente o distensión progresiva.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Conducta operativa según presentación de apendicitis aguda",
                    "columnas": [
                        "Escenario",
                        "Estudio / estratificación",
                        "Tratamiento de elección",
                        "Antibiótico posoperatorio",
                    ],
                    "filas": [
                        [
                            "Riesgo bajo (AIR <5)",
                            "Observación o alta con alarmas",
                            "Reevaluación si persiste dolor",
                            "No indicado",
                        ],
                        [
                            "Riesgo intermedio",
                            "USG 1.ª línea; TC si duda",
                            "Según confirmación por imagen",
                            "Según hallazgo definitivo",
                        ],
                        [
                            "No complicada confirmada",
                            "Prueba embarazo en mujeres",
                            "Apendicectomía laparoscópica temprana",
                            "Solo dosis profiláctica preincisional",
                        ],
                        [
                            "Perforada sin masa",
                            "TC y reanimación inicial",
                            "Apendicectomía urgente + aseo",
                            "3–5 días según evolución clínica",
                        ],
                        [
                            "Absceso >3–4 cm estable",
                            "TC contrastada diagnóstica",
                            "Antibiótico IV + drenaje percutáneo",
                            "Ajustar + colonoscopía si >40 años",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Operar un plastrón o absceso apendicular antiguo y estable sin indicación de peritonitis difusa: eleva drásticamente el riesgo de fístula y resección cecal.",
                    "Omitir la revisión del reporte de histopatología definitiva y pasar por alto un tumor neuroendocrino o adenocarcinoma apendicular.",
                    "Prolongar un muñón apendicular mayor de 0.5 cm por no identificar la convergencia de las tenias en la base cecal.",
                    "Indicar antibióticos por 7 días en una apendicitis no complicada o no sospechar absceso pélvico ante fiebre persistente al día 5–7.",
                ],
                "perlas": [
                    "La escala AIR mejora la especificidad frente a Alvarado al añadir proteína C reactiva y graduar objetivamente la defensa muscular.",
                    "Un apéndice no compresible de diámetro externo mayor de 6 mm en el ultrasonido apoya fuertemente el diagnóstico en pacientes delgados o embarazadas.",
                    "La presencia de un apendicolito en la tomografía aumenta el riesgo de perforación y de fracaso del manejo no operatorio con antibióticos.",
                    "La apendicectomía laparoscópica es el estándar de elección porque disminuye la infección de herida y facilita la exploración pélvica en mujeres.",
                    "Extrae siempre la pieza dentro de bolsa protectora e irriga solo si existe contaminación franca sin dispersar líquido infectado innecesariamente.",
                    "En mayores de 40 años con apendicitis complicada tratada de forma conservadora, programa colonoscopía en 6–8 semanas para descartar neoplasia cecal.",
                ],
            },
            "guion": {
                "entrada": "Seguimos en Cirugía General R1 Bloque 3 con el clásico por excelencia de toda guardia: la apendicitis aguda. Aquí aprenderás a combinar escalas clínicas e imagen selectiva, a distinguir cuándo operar de inmediato y cuándo drenar un absceso, y a dominar los pasos esenciales de la apendicectomía laparoscópica y abierta.",
                "puentes": [
                    "Empecemos con la anatomía del ciego y la fisiopatología obstructiva que explica por qué el dolor migra desde la línea media hasta la fosa iliaca derecha.",
                    "Veamos ahora cómo usar las escalas Alvarado y AIR para estratificar el riesgo de forma objetiva y reducir apendicectomías negativas.",
                    "En riesgo intermedio manda la imagen: revisemos cuándo pedir ultrasonido, tomografía contrastada o resonancia magnética en el embarazo y qué diferenciales descartar.",
                    "Diferenciemos con claridad la apendicitis no complicada del absceso y del plastrón, donde la prisa por operar puede causar más daño que beneficio.",
                    "Entremos al quirófano para repasar la profilaxis preincisional y los pasos clave de la apendicectomía laparoscópica y del abordaje abierto clásico.",
                    "Por último, ajustemos los días exactos de antibiótico posoperatorio y aprendamos a detectar pronto complicaciones como el absceso pélvico o la apendicitis del muñón.",
                ],
                "cierre": "Llévate esta regla práctica para tu próxima guardia: usa Alvarado o AIR para estratificar, apoya los casos dudosos con imagen, aplica solo profilaxis en la no complicada y deja la base apendicular perfectamente clara en cada intervención.",
            },
            "guias": [
                {
                    "nombre": "Diagnosis and Treatment of Acute Appendicitis: 2020 Update of the WSES Jerusalem Guidelines (Di Saverio et al.)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32293463/",
                },
                {
                    "nombre": "Perforated and Bleeding Peptic Ulcer: WSES Guidelines (manejo sepsis peritoneal, Tarasconi et al.)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/31911652/",
                },
                {
                    "nombre": "WSES Guidelines for the Management of Acute Colonic Diverticulitis (diagnóstico diferencial y abscesos, Sartelli et al.)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32381121/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Cuál es la arteria que irriga el apéndice cecal y de qué vaso principal se origina?",
                    "La arteria apendicular, rama terminal de la arteria ileocólica, que transcurre en el borde libre del mesoapéndice.",
                ),
                card(
                    "¿Qué marca anatómica ayuda al cirujano a localizar de forma infalible la base del apéndice?",
                    "La convergencia de las tres tenias colónicas en la pared posteromedial del ciego.",
                ),
                card(
                    "¿Qué ventaja aporta la escala AIR frente a la escala de Alvarado en la sospecha de apendicitis?",
                    "Incorpora la proteína C reactiva (PCR) y gradúa la intensidad de la defensa muscular, logrando mayor especificidad.",
                ),
                card(
                    "¿Cuál es el criterio ecográfico principal sugestivo de apendicitis aguda en adultos jóvenes o niños?",
                    "Una estructura tubular aperistáltica y no compresible en fosa iliaca derecha con diámetro externo mayor de 6 mm.",
                ),
                card(
                    "¿Qué estudio de imagen se prefiere en una embarazada con sospecha de apendicitis si el ultrasonido no es concluyente?",
                    "Resonancia magnética abdominopélvica sin gadolinio, por carecer de radiación ionizante y ofrecer alta exactitud.",
                ),
                card(
                    "¿Qué hallazgo en tomografía predice mayor fracaso del manejo no operatorio con antibióticos en apendicitis no complicada?",
                    "La presencia de un apendicolito (fecalito calcificado), que también incrementa el riesgo de perforación.",
                ),
                card(
                    "¿Cuál es el manejo inicial preferido para un absceso apendicular estable mayor de 3–4 cm sin peritonitis difusa?",
                    "Antibioticoterapia intravenosa de amplio espectro y drenaje percutáneo guiado por imagen, evitando una cirugía inicial mórbida.",
                ),
                card(
                    "¿Por qué se recomienda colonoscopía en pacientes >40 años tras manejo conservador de un absceso apendicular?",
                    "Para descartar una neoplasia oculta de ciego o apéndice una vez resuelto el proceso inflamatorio (6–8 semanas después).",
                ),
                card(
                    "¿Qué duración de antibiótico se indica después de una apendicectomía por apendicitis no complicada?",
                    "Ninguna dosis posoperatoria; basta la profilaxis intravenosa administrada en los 60 minutos previos a la incisión.",
                ),
                card(
                    "¿Cuál es la duración recomendada de antibiótico posoperatorio en apendicitis perforada con control quirúrgico del foco?",
                    "De 3 a 5 días guiada por respuesta clínica (fiebre, leucocitos y tolerancia oral).",
                ),
                card(
                    "¿Qué incisión quirúrgica abierta transversa se emplea clásicamente en apendicitis aguda?",
                    "La incisión transversa de Rockey-Davis (o la oblicua clásica de McBurney).",
                ),
                card(
                    "¿Qué complicación tardía se previene evitando dejar un remanente apendicular mayor de 0.5 cm?",
                    "La apendicitis del muñón, que puede ocurrir meses o años después si no se liga correctamente la base cecal.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 24 años acude con dolor migratorio de mesogastrio a FID, anorexia, náusea, temperatura de 38.1 °C, dolor y rebote en McBurney, leucocitos 13,500/µL y 82 % de neutrófilos. ¿Qué puntuación obtiene en la escala de Alvarado?",
                    [
                        "6 puntos",
                        "8 puntos",
                        "10 puntos",
                        "4 puntos",
                    ],
                    2,
                    "Suma todos los ítems de Alvarado: migración (1) + anorexia (1) + náusea (1) + dolor FID (2) + rebote (1) + fiebre (1) + leucocitosis (2) + desviación izquierda (1) = 10 puntos.",
                ),
                preg(
                    "¿Qué variable bioquímica adicional incluye la escala AIR que no aparece en la escala clásica de Alvarado?",
                    [
                        "Bilirrubina directa",
                        "Lipasa sérica",
                        "Proteína C reactiva (PCR)",
                        "Lactato deshidrogenasa",
                    ],
                    2,
                    "La escala AIR agrega la proteína C reactiva (PCR) y gradúa la defensa muscular, reduciendo falsos positivos frente a Alvarado.",
                ),
                preg(
                    "Una mujer de 30 años embarazada de 22 semanas acude por dolor en flanco derecho y náusea. El ultrasonido abdominal resulta no concluyente porque el útero grávido impide visualizar el apéndice. ¿Cuál es el siguiente estudio de elección?",
                    [
                        "Resonancia magnética abdominal sin gadolinio",
                        "Radiografía simple de abdomen en dos proyecciones",
                        "Laparotomía media exploradora de inmediato sin estudios",
                        "Enema de bario de urgencia",
                    ],
                    0,
                    "En el embarazo, la resonancia magnética sin gadolinio ofrece excelente precisión diagnóstica sin exponer al feto a radiación ionizante.",
                ),
                preg(
                    "Un varón de 58 años consulta con 7 días de dolor en FID, febrícula y masa palpable dolorosa sin peritonitis difusa. Está estable hemodinámicamente y la TC muestra un absceso periapendicular bien delimitado de 5.5 cm. ¿Cuál es la conducta inicial recomendada?",
                    [
                        "Apendicectomía urgente abierta inmediata con riesgo de hemicolectomía",
                        "Antibioticoterapia IV de amplio espectro más drenaje percutáneo guiado por imagen y colonoscopía posterior",
                        "Solo paracetamol oral y egreso con revisión en una semana",
                        "Laparoscopía exploradora para realizar drenaje sin antibióticos",
                    ],
                    1,
                    "En un absceso >3–4 cm estable sin peritonitis generalizada, el antibiótico IV con drenaje percutáneo minimiza la morbilidad quirúrgica; en mayores de 40 años debe seguirse con colonoscopía.",
                ),
                preg(
                    "En el ensayo clínico y las guías WSES 2020, ¿qué hallazgo en la TC predice significativamente mayor tasa de fracaso del tratamiento antibiótico exclusivo en apendicitis aguda no complicada?",
                    [
                        "Diámetro apendicular de 7 mm",
                        "Presencia de un apendicolito",
                        "Edad menor de 30 años",
                        "Presencia de náusea leve",
                    ],
                    1,
                    "El apendicolito se asocia con obstrucción mecánica persistente, mayor riesgo de perforación y fracaso sustancial del manejo no operatorio.",
                ),
                preg(
                    "Durante el posoperatorio de una apendicectomía por apendicitis perforada con aseo adecuado, ¿cuál es el esquema óptimo de antibióticos según evidencia actual?",
                    [
                        "3 a 5 días guiados por evolución clínica y resolución de signos de infección",
                        "14 días estrictos de antibiótico intravenoso aunque esté afebril",
                        "Suspensión total de antibióticos antes de salir del quirófano",
                        "Vancomicina oral durante 10 días de forma profiláctica",
                    ],
                    0,
                    "Una vez controlado adecuadamente el foco intraabdominal, 3 a 5 días de antibióticos efectivos bastan para evitar recurrencia séptica sin fomentar resistencia bacteriana.",
                ),
                preg(
                    "Un paciente sometido a apendicectomía laparoscópica hace seis días regresa con fiebre de 38.7 °C, leucocitosis de 16,800/µL, tenesmo rectal y evacuaciones mucosas escasas. ¿Cuál es la complicación más probable?",
                    [
                        "Fístula duodenal alta",
                        "Absceso pélvico intraabdominal posoperatorio",
                        "Apendicitis aguda recurrente en la primera semana",
                        "Trombosis venosa profunda proximal",
                    ],
                    1,
                    "La aparición de fiebre, leucocitosis y síntomas de irritación rectal (tenesmo, diarrea mucosa) entre los días 5 y 7 tras apendicectomía sugiere absceso pélvico en fondo de saco de Douglas.",
                ),
                preg(
                    "¿Cuál es la ventaja más consistente de la apendicectomía laparoscópica comparada con la abierta?",
                    [
                        "Aumenta significativamente la tasa de infección de sitio quirúrgico",
                        "Reduce la infección de herida, el dolor posoperatorio y permite explorar toda la cavidad abdominal",
                        "Impide realizar resección cuando el apéndice está localizado retrocecal",
                        "Evita por completo el uso de antibióticos profilácticos preoperatorios",
                    ],
                    1,
                    "La vía laparoscópica reduce las infecciones de herida, acelera la recuperación y resulta especialmente útil en mujeres en edad fértil y pacientes con obesidad.",
                ),
            ],
            "caso": {
                "titulo": "Fosa iliaca derecha de 7 días de evolución en un adulto mayor",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 59 años previamente sano consulta por dolor en fosa iliaca derecha de siete días de evolución que empeoró ayer. Signos vitales: TA 126/78 mmHg, FC 94 lpm, T 38.0 °C. A la exploración palpas una masa firme y dolorosa en FID sin rigidez generalizada. Leucocitos 16,200/µL. ¿Cuál es el siguiente paso más seguro?",
                        "opciones": [
                            {
                                "t": "Solicitar tomografía abdominal con contraste IV para definir si existe plastrón, absceso o neoplasia cecal antes de operar",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Acertado. Tras una semana de evolución con masa palpable, la TC diferencia un absceso drenable, un plastrón o una lesión tumoral del ciego antes de arriesgar una cirugía difícil.",
                            },
                            {
                                "t": "Llevarlo de inmediato a apendicectomía abierta sin imagen porque claramente es una apendicitis",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Riesgoso. Operar sin mapa anatómico una masa de 7 días en un paciente de 59 años aumenta mucho el riesgo de enterotomía, fístula o resección oncológica inadecuada.",
                            },
                            {
                                "t": "Egresarlo con ibuprofeno y ciprofloxacino oral por 5 días sin más estudios",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inseguro: un cuadro febril con masa dolorosa y leucocitosis requiere hospitalización e imagen contrastada.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La TC reporta un absceso periapendicular bien delimitado de 5.2 cm sin neumoperitoneo libre ni líquido difuso. El paciente sigue estable hemodinámicamente. ¿Cuál es tu manejo inicial?",
                        "opciones": [
                            {
                                "t": "Hospitalizar, iniciar antibióticos IV de amplio espectro y coordinar drenaje percutáneo guiado por TC o USG",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente. Esta estrategia es el estándar WSES 2020 para abscesos grandes bien delimitados en pacientes estables sin peritonitis difusa.",
                            },
                            {
                                "t": "Suspender antibióticos y dejar solo vigilancia con dieta normal esperando reabsorción espontánea",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto. Un absceso mayor de 4–5 cm tiene muy baja probabilidad de resolverse sin antibióticos ni drenaje de control de foco.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "A las 6 semanas el paciente está asintomático tras resolución completa del absceso con el drenaje y los antibióticos. ¿Qué indicación preventiva indispensable debes programar ahora?",
                        "opciones": [
                            {
                                "t": "Programar colonoscopía diagnóstica completa para descartar neoplasia oculta de ciego o apéndice",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Correcto. En adultos mayores de 40 años con apendicitis complicada tratada sin cirugía inicial, la colonoscopía de seguimiento es obligatoria para excluir cáncer oculto.",
                            },
                            {
                                "t": "Dar alta definitiva sin ningún estudio adicional porque el absceso ya cerró",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error de seguimiento: pasar por alto un adenocarcinoma de ciego que debutó simulando absceso apendicular puede ser devastador.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Demostraste criterio quirúrgico maduro: evitaste una cirugía inicial de alto riesgo sobre una masa inflamatoria de 7 días, indicaste drenaje percutáneo con antibiótico IV y aseguraste el tamizaje colonoscópico posterior.",
                    },
                },
            },
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b3-patologia-biliar-benigna",
            "titulo": "Patología biliar benigna aguda y crónica",
            "anio": "R1",
            "bloque": 3,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Espectro clínico desde colelitiasis y cólico biliar hasta colecistitis aguda según criterios de Tokio TG18, prevención de lesión de vía biliar con visión crítica de seguridad de Strasberg y estrategias de rescate.",
            "minutos": 18,
            "preguntaInicial": "Una mujer de 46 años con obesidad presenta dolor constante en hipocondrio derecho de 14 horas, fiebre de 38.4 °C, signo de Murphy positivo y leucocitos de 15,800/µL. ¿Qué exige TG18 para confirmar definitivamente el diagnóstico, cómo la clasificas y cuándo debe operarse?",
            "repasoClase": [1, 3, 4, 5, 6],
            "resumen": {
                "intro": "La enfermedad litiásica biliar constituye una de las causas más comunes de consulta y cirugía programada o urgente en todo el mundo. Comprender el continuo fisiopatológico desde la litiasis asintomática y el cólico biliar hasta la colecistitis aguda, la coledocolitiasis y la colangitis permite indicar la cirugía en el momento exacto sin sobretratar ni retrasar intervenciones necesarias. En Cirugía General R1, dos marcos internacionales son innegociables: las guías de Tokio 2018 (TG18) para diagnosticar, graduar gravedad y elegir el momento operatorio en colecistitis aguda, y la visión crítica de seguridad de Strasberg promovida por SAGES para prevenir la lesión iatrogénica de la vía biliar, la complicación más temida de la colecistectomía.",
                "secciones": [
                    {
                        "titulo": "Espectro clínico: colelitiasis asintomática, cólico biliar y colecistitis crónica",
                        "rotulos": [
                            "Litiasis asintomática y vigilancia",
                            "Fisiopatología del cólico biliar",
                            "Diferencia entre cólico y colecistitis",
                            "Indicaciones de cirugía electiva",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-via-biliar-ictericia",
                            "Anatomía del árbol biliar extrahepático, triángulo hepatocístico y sitios de obstrucción por cálculos.",
                        ),
                        "puntos": [
                            "La colelitiasis asintomática detectada de forma incidental afecta a una gran proporción de la población adulta y en general solo requiere vigilancia clínica sin cirugía, pues el riesgo anual de desarrollar síntomas oscila entre 1 y 3 %. Existen excepciones puntuales para colecistectomía profiláctica como vesícula en porcelana calcificada, pólipos vesiculares mayores de 10 mm o crecimiento rápido y cálculos gigantes mayores de 3 cm.",
                            "El cólico biliar ocurre cuando un cálculo impacta transitoriamente el cuello vesicular o el conducto cístico tras una comida rica en grasas que libera colecistocinina. Produce dolor visceral intenso y constante —no verdaderamente espasmódico— en epigastrio o hipocondrio derecho, a menudo irradiado al hombro derecho o escápula, que alcanza su meseta y suele ceder en menos de cuatro a seis horas al desimpactarse el lito.",
                            "A diferencia de la colecistitis aguda, el cólico biliar simple no produce fiebre, leucocitosis, signo de Murphy sostenido ni elevación de proteína C reactiva, y la pared vesicular suele conservar grosor normal en el ultrasonido. Cuando los episodios se repiten durante meses se desarrolla inflamación crónica fibrosa conocida como colecistitis crónica litiásica.",
                            "Una vez que los cálculos producen cólicos biliares sintomáticos recurrentes o complicaciones previas como pancreatitis biliar, el tratamiento definitivo es la colecistectomía laparoscópica electiva temprana, ya que la recurrencia del dolor supera el 50 % y cada nuevo episodio acarrea riesgo de evolucionar a colecistitis aguda, coledocolitiasis o pancreatitis.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico por ultrasonido y sospecha de coledocolitiasis o colangitis",
                        "rotulos": [
                            "Hallazgos ecográficos cardinales",
                            "Alternativas ante duda diagnóstica",
                            "Señales de coledocolitiasis asociada",
                            "Tríada de Charcot y colangitis",
                        ],
                        "puntos": [
                            "El ultrasonido de hígado y vías biliares es el estudio inicial de elección por su alta disponibilidad, ausencia de radiación y precisión superior al 90 % para litos. En colecistitis aguda busca litos enclavados en cuello, engrosamiento parietal mayor de 3 a 4 mm, imagen en doble riel por edema subseroso, líquido pericolecístico y signo de Murphy ecográfico al presionar con el transductor.",
                            "Cuando el ultrasonido resulta equívoco en un paciente con sospecha clínica alta puede recurrirse a gammagrafía biliar hepatocelular (HIDA), cuya falta de visualización vesicular confirma obstrucción funcional del cístico, o a tomografía computarizada abdominal para detectar complicaciones locales como gangrena, aire intramural en colecistitis enfisematosa o absceso pericolecístico.",
                            "Revisa siempre bilirrubina total y directa, fosfatasa alcalina, GGT y diámetro del colédoco en el ultrasonido. Un colédoco dilatado mayor de 6 mm —ajustando ligeramente por edad o colecistectomía previa—, ictericia clínica o bilirrubina mayor de 4 mg/dL obligan a sospechar coledocolitiasis concomitante y valorar colangiorresonancia magnética o CPRE según criterios de probabilidad ASGE.",
                            "Si al cuadro biliar se agregan fiebre elevada con escalofríos, ictericia y dolor en hipocondrio derecho —tríada de Charcot—, sospecha colangitis aguda ascendente; si aparecen hipotensión y alteración neurológica se integra la péntada de Reynolds. Esta es una emergencia médica y biliar que exige reanimación, antibióticos IV y drenaje biliar urgente mediante CPRE según las guías de Tokio.",
                        ],
                    },
                    {
                        "titulo": "Criterios diagnósticos y estratificación de gravedad de Tokio (TG18)",
                        "rotulos": [
                            "Regla diagnóstica A + B + C",
                            "Grado I leve y Grado II moderado",
                            "Grado III grave (falla orgánica)",
                            "Momento óptimo para colecistectomía",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-biliar-tokio",
                            "Resumen operativo de criterios diagnósticos, gradación de gravedad TG18 y visión crítica de seguridad.",
                        ),
                        "puntos": [
                            "Las guías de Tokio 2018 (TG18) confirman el diagnóstico definitivo de colecistitis aguda combinando tres dominios: signos locales de inflamación (A: signo de Murphy o dolor/masa en hipocondrio derecho), signos sistémicos (B: fiebre, PCR elevada o leucocitosis) y hallazgos de imagen compatibles (C). La combinación A más B sugiere sospecha diagnóstica; A más B más C establece confirmación definitiva.",
                            "En la clasificación de gravedad, el Grado I (leve) describe colecistitis en un paciente sano sin disfunción orgánica ni inflamación local severa. El Grado II (moderado) se define por cualquiera de los siguientes: leucocitos mayores de 18,000/µL, masa dolorosa palpable en cuadrante superior derecho, duración de síntomas mayor de 72 horas o inflamación local marcada como gangrena, absceso pericolecístico, colecistitis enfisematosa o peritonitis biliar.",
                            "El Grado III (grave) implica colecistitis aguda acompañada de disfunción de al menos un sistema orgánico: hipotensión que requiere dopamina o noradrenalina, alteración neurológica, PaO2/FiO2 menor de 300, oliguria o creatinina mayor de 2.0 mg/dL, INR mayor de 1.5 o plaquetas menores de 100,000/µL. Estos pacientes requieren reanimación intensiva antes de decidir cualquier procedimiento definitivo.",
                            "En pacientes con riesgo quirúrgico aceptable con colecistitis Grado I y Grado II seleccionados, la colecistectomía laparoscópica temprana durante el mismo ingreso —idealmente dentro de las primeras 72 horas desde el inicio del cuadro— reduce costos, recurrencias y estancia hospitalaria sin elevar la tasa de lesión biliar. En Grado III inestable o alto riesgo anestésico se prioriza antibiótico y drenaje percutáneo mediante colecistostomía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años llega con dolor en hipocondrio derecho de 96 horas de evolución, fiebre de 38.5 °C, Murphy positivo, leucocitos de 20,400/µL, creatinina de 1.0 mg/dL, plaquetas normales, INR 1.1 y ultrasonido con pared vesicular de 6 mm y litos. ¿Qué grado de Tokio TG18 tiene?",
                            "respuesta": "Colecistitis aguda Grado II (moderada). Presenta tres criterios de Grado II —evolución mayor de 72 horas, leucocitos mayores de 18,000/µL y hallazgos inflamatorios confirmados— sin ningún criterio de disfunción orgánica que lo eleve a Grado III.",
                        },
                    },
                    {
                        "titulo": "Visión crítica de seguridad (CVS) de Strasberg y prevención de lesiones",
                        "rotulos": [
                            "Ilusión perceptiva del colédoco",
                            "Los tres criterios de Strasberg",
                            "Referencias anatómicas del triángulo",
                            "Documentación y pausa de seguridad",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-via-biliar-ictericia",
                            "Delimitación del triángulo hepatocístico, arteria cística, conducto cístico y vía biliar principal.",
                        ),
                        "puntos": [
                            "La causa más frecuente de lesión mayor de la vía biliar principal durante una colecistectomía laparoscópica no es un descuido técnico menor, sino un error perceptivo: la ilusión clásica de confundir el colédoco traccionado con el conducto cístico y cliparlo o seccionarlo pensando que es seguro. Para neutralizar este sesgo cognitivo, SAGES y Strasberg establecieron la visión crítica de seguridad.",
                            "La visión crítica de seguridad exige cumplir simultáneamente tres requisitos antes de colocar un solo clip o cortar cualquier estructura: primero, el triángulo hepatocístico debe estar completamente libre de grasa y tejido fibroso; segundo, el tercio inferior de la vesícula debe despegarse de la placa cística del hígado; y tercero, deben verse únicamente dos estructuras entrando claramente a la vesícula biliar.",
                            "Observa que la visión crítica no requiere ni recomienda disecar de forma rutinaria el conducto hepático común o el colédoco para identificarlos directamente, pues esa disección innecesaria eleva el riesgo de isquemia y lesión vascular. Emplea también puntos de referencia anatómicos como el surco de Rouvière y el segmento IV para mantener tu plano siempre por encima y lateral al colédoco.",
                            "Las guías multi-sociedad de colecistectomía segura recomiendan realizar una pausa mental verbal —timeout anatómico— antes de clipar, confirmar la visión crítica tanto desde la cara anterior como desde la posterior (técnica de doble vista) y, cuando sea posible, documentar el momento con fotografía o video dentro del expediente quirúrgico.",
                        ],
                    },
                    {
                        "titulo": "Principios básicos de colecistectomía laparoscópica y estrategias de rescate",
                        "rotulos": [
                            "Acceso y tracción ergonómica",
                            "Técnica de disección del triángulo",
                            "Cuándo detenerse y pedir ayuda",
                            "Colecistectomía subtotal y drenaje",
                        ],
                        "puntos": [
                            "La colocación habitual usa cuatro trócares en configuración americana o francesa: umbilical para cámara, subxifoideo y dos subcostales derechos para pinzas de trabajo. Una tracción adecuada del fondo hacia cefálico y del infundíbulo o bolsa de Hartmann lateral e inferior abre el triángulo hepatocístico y evita alinear paralelamente el conducto cístico con el colédoco. En el residente principiante es crucial controlar siempre la punta de los instrumentos dentro del campo visual y evitar energía monopolar cerca del duodeno o de la vía biliar principal.",
                            "Inicia la disección sobre el borde lateral de la vesícula y mantente pegado a la pared vesicular durante todo el despeje peritoneal, alternando disección anterior y posterior con electrocauterio monopolar controlado o energía bipolar. Cuando los tres criterios de Strasberg están cumplidos con certeza, se clipan doblemente el conducto y la arteria cística antes de separarlos y despegar la vesícula del lecho hepático. Antes de extraer la pieza en bolsa protectora, inspecciona meticulosamente la hemostasia del lecho vesicular y confirma que no existan sangrados activos ni salida de bilis desde pequeños conductos subvesiculares de Luschka.",
                            "La sabiduría del residente en formación radica en reconocer pronto una colecistectomía hostil: fibrosis petrea en el triángulo, síndrome de Mirizzi, inflamación severa que impide despejar la placa cística o sangrado difícil. Ante imposibilidad de obtener la visión crítica tras un intento razonable, la regla de SAGES es clara: detente, no cortes ni clipes, llama a un cirujano con mayor experiencia y considera imagen intraoperatoria.",
                            "Cuando las condiciones locales prohíben disecar el triángulo con seguridad, recurre a tácticas de rescate o bailout: la colecistectomía subtotal —fenestrada dejando el muñón abierto con drenaje o reconstitutiva cerrando la pared remanente— evita lesionar la vía biliar principal; otra alternativa segura ante edema masivo e inestabilidad es colocar una colecistostomía de descompresión y reevaluar meses después.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colecistectomía laparoscópica por colecistitis aguda Grado II, el triángulo hepatocístico presenta fibrosis densa que impide liberar el tercio inferior de la vesícula de la placa cística y solo distingues una estructura tubular ancha. ¿Cuál es la conducta segura?",
                            "respuesta": "Detenerse sin clipar ni cortar nada. Al no cumplirse la visión crítica de seguridad debes hacer una pausa, pedir apoyo senior, considerar colangiografía intraoperatoria o realizar una táctica de rescate como colecistectomía subtotal para evitar una lesión mayor del colédoco.",
                        },
                    },
                    {
                        "titulo": "Antibióticos, manejo posoperatorio y reconocimiento de complicaciones",
                        "rotulos": [
                            "Esquema antibiótico según grado TG18",
                            "Vigilancia temprana tras colecistectomía",
                            "Sospecha de fuga biliar o lesión",
                            "Síndrome poscolecistectomía y diarrea",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-biliar-tokio",
                            "Criterios de antibióticos, vigilancia posoperatoria y banderas de fuga o lesión biliar.",
                        ),
                        "puntos": [
                            "El uso de antibióticos depende de la gravedad y del control del foco: en colecistitis Grado I basta habitualmente la profilaxis preoperatoria o un máximo de 24 horas posoperatorias si se realizó cirugía temprana. En Grado II o III con infección confirmada o gangrena se inicia cobertura IV contra enterobacterias y anaerobios —por ejemplo ceftriaxona más metronidazol— y se continúa unos días según respuesta clínica.",
                            "Tras una colecistectomía laparoscópica no complicada, el paciente tolera vía oral en pocas horas, deambula temprano y puede egresarse el mismo día o a las 24 horas con analgesia no opioide y datos de alarma claros. Advierte que el dolor leve referido al hombro derecho suele deberse a irritación diafragmática residual por dióxido de carbono del neumoperitoneo.",
                            "Nunca normalices el dolor abdominal progresivo, la fiebre, la distensión, la ictericia ni el aumento de bilirrubinas o salida de bilis por drenaje en el posoperatorio: estos hallazgos obligan a descartar inmediatamente fuga biliar por conducto de Luschka o deslizamiento de clip, lesión mayor de la vía biliar o coledocolitiasis residual mediante ultrasonido, tomografía y colangiorresonancia.",
                            "En una pequeña proporción de pacientes persisten síntomas dispépticos o diarrea acuosa tras el retiro vesicular por flujo biliar continuo hacia el intestino; suele mejorar con medidas dietéticas y ocasionalmente quelantes de ácidos biliares. Recuerda revisar siempre el estudio histopatológico definitivo para excluir el hallazgo incidental de carcinoma de vesícula biliar.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación de gravedad de Tokio (TG18) y conducta inicial",
                    "columnas": [
                        "Grado TG18",
                        "Criterio definitorio principal",
                        "Manejo quirúrgico / biliar preferido",
                        "Antibióticos",
                    ],
                    "filas": [
                        [
                            "Grado I (leve)",
                            "Sin falla orgánica ni criterios II",
                            "Colecistectomía laparoscópica temprana",
                            "Profilaxis / <=24 h si operada",
                        ],
                        [
                            "Grado II (moderada)",
                            "Leucos >18k, >72 h, masa o necrosis local",
                            "Colecistectomía temprana si bajo riesgo o drenaje",
                            "Cobertura IV gramnegativos +/- anaerobios",
                        ],
                        [
                            "Grado III (grave)",
                            "Disfunción orgánica (Cr >2, INR >1.5, choque)",
                            "Reanimación UCI + drenaje percutáneo/temprano selectivo",
                            "Amplio espectro inmediato",
                        ],
                        [
                            "Cólico biliar simple",
                            "Dolor <6 h sin fiebre ni inflamación",
                            "Analgesia y colecistectomía electiva",
                            "No indicados",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Clipar o seccionar una estructura tubular durante la colecistectomía sin haber obtenido los tres criterios de la visión crítica de seguridad.",
                    "Ignorar ictericia, fosfatasa alcalina elevada o colédoco dilatado antes de operar: riesgo de coledocolitiasis residual o colangitis.",
                    "Normalizar dolor abdominal creciente, taquicardia o hiperbilirrubinemia en el posoperatorio inmediato de una colecistectomía.",
                    "Omitir la revisión del reporte de histopatología definitiva ante riesgo bajo pero real de neoplasia incidental vesicular.",
                ],
                "perlas": [
                    "El diagnóstico definitivo de colecistitis aguda según TG18 requiere la tríada completa: signo local (A) + signo sistémico (B) + imagen compatible (C).",
                    "La visión crítica de seguridad exige limpiar el triángulo hepatocístico, despegar el tercio inferior de la vesícula y ver solo dos estructuras entrando a ella.",
                    "El surco de Rouvière sirve como referencia hepática segura para mantener toda la disección por encima del plano del colédoco.",
                    "Cuando la inflamación impide obtener la visión crítica, realizar una colecistectomía subtotal salva la vida del paciente y evita lesiones mayores de la vía biliar.",
                    "En colecistitis aguda Grado I y II con riesgo aceptable, la colecistectomía laparoscópica temprana reduce complicaciones y recurrencias frente a diferir semanas.",
                    "Toda colecistectomía con fiebre, ictericia y dolor en HCD (tríada de Charcot) exige pensar en colangitis y valorar descompresión biliar urgente.",
                ],
            },
            "guion": {
                "entrada": "En el tercer tema de Cirugía General R1 abordamos la patología biliar benigna aguda y crónica. Pasarás desde distinguir un cólico biliar simple de una colecistitis aguda usando los criterios de Tokio TG18, hasta interiorizar la regla de oro de seguridad del cirujano moderno: la visión crítica de seguridad de Strasberg.",
                "puentes": [
                    "Comencemos diferenciando la litiasis asintomática, el cólico biliar autolimitado y la colecistitis crónica para saber quién necesita cirugía electiva.",
                    "Sigamos con el ultrasonido biliar y las señales de alarma que obligan a descartar coledocolitiasis o colangitis aguda antes de entrar a quirófano.",
                    "Apliquemos ahora las guías de Tokio 2018 para confirmar el diagnóstico y graduar la gravedad en Grado I, II o III.",
                    "Entremos de lleno al principio más importante de prevención quirúrgica: los tres criterios exactos de la visión crítica de seguridad de Strasberg.",
                    "Repasemos los pasos técnicos de la colecistectomía laparoscópica y las tácticas de rescate cuando la anatomía resulta hostil.",
                    "Cerremos con el uso racional de antibióticos según grado TG18 y las banderas rojas del posoperatorio que nunca deben minimizarse.",
                ],
                "cierre": "Si recuerdas dos principios de este tema habrás salvado incontables pacientes: gradúa la colecistitis con Tokio TG18 para elegir el momento seguro, y nunca clipes ni cortes una sola estructura biliar sin ver claramente los tres criterios de Strasberg.",
            },
            "guias": [
                {
                    "nombre": "Tokyo Guidelines 2018: Diagnostic Criteria and Severity Grading of Acute Cholecystitis (Yokoe et al.)",
                    "anio": 2018,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/29281277/",
                },
                {
                    "nombre": "Tokyo Guidelines 2018: Flowchart for the Management of Acute Cholecystitis (Okamoto et al.)",
                    "anio": 2018,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/29397097/",
                },
                {
                    "nombre": "SAGES Safe Cholecystectomy Multi-Society Practice Guideline on Prevention of Bile Duct Injury (Surg Endosc)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32399788/",
                },
                {
                    "nombre": "Safe Cholecystectomy Multi-Society Practice Guideline and State-of-the-Art Consensus (Ann Surg)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32585405/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué tres dominios exige la guía de Tokio 2018 (TG18) para el diagnóstico definitivo de colecistitis aguda?",
                    "Signos locales de inflamación (A) + signos sistémicos de inflamación (B) + hallazgos de imagen compatibles (C).",
                ),
                card(
                    "¿Qué hallazgos clasifican una colecistitis aguda como Grado II (moderada) en TG18?",
                    "Leucocitos >18,000/µL, masa palpable dolorosa en HCD, evolución >72 h o inflamación local marcada (gangrena, absceso o enfisematosa).",
                ),
                card(
                    "¿Qué define una colecistitis aguda Grado III (grave) según TG18?",
                    "Presencia de disfunción de al menos un órgano o sistema: choque vasopresor, daño neurológico, PaO2/FiO2 <300, Cr >2 mg/dL, INR >1.5 o plaquetas <100,000/µL.",
                ),
                card(
                    "¿Cuál es la diferencia clínica fundamental entre cólico biliar simple y colecistitis aguda?",
                    "El cólico biliar suele ceder en menos de 4–6 horas sin fiebre, sin leucocitosis y sin Murphy sostenido ni inflamación ecográfica aguda.",
                ),
                card(
                    "¿Qué grosor parietal vesicular en ultrasonido apoya fuertemente colecistitis aguda?",
                    "Pared vesicular engrosada mayor de 3 a 4 mm asociada a edema en doble riel, líquido pericolecístico o Murphy ecográfico.",
                ),
                card(
                    "¿Cuáles son los tres criterios obligatorios de la visión crítica de seguridad (CVS) de Strasberg?",
                    "1) Triángulo hepatocístico libre de grasa y fibrosis; 2) tercio inferior vesicular despegado de la placa cística; 3) solo dos estructuras entrando a la vesícula.",
                ),
                card(
                    "¿Es obligatorio disecar el colédoco para completar la visión crítica de seguridad?",
                    "No. Disecar innecesariamente la vía biliar principal aumenta el riesgo de lesión e isquemia; basta confirmar que solo dos estructuras entran a la vesícula.",
                ),
                card(
                    "¿Qué referencia anatómica hepática ayuda a mantener la disección segura por encima del colédoco?",
                    "El surco de Rouvière en la cara inferior del lóbulo hepático derecho.",
                ),
                card(
                    "¿Qué táctica de rescate (bailout) recomienda SAGES cuando la inflamación impide obtener la visión crítica?",
                    "Realizar una colecistectomía subtotal (fenestrada o reconstitutiva) o una colecistostomía de descompresión en lugar de clipar a ciegas.",
                ),
                card(
                    "¿Qué conforma la tríada de Charcot en la colangitis aguda ascendente?",
                    "Fiebre con escalofríos, ictericia y dolor en hipocondrio derecho.",
                ),
                card(
                    "¿Qué excepciones justifican colecistectomía profiláctica en colelitiasis asintomática?",
                    "Vesícula en porcelana, pólipos vesiculares >10 mm (o en crecimiento) y cálculos gigantes >3 cm, entre casos seleccionados.",
                ),
                card(
                    "¿Qué error cognitivo explica la mayoría de las lesiones mayores del colédoco durante la laparoscopía?",
                    "La ilusión perceptiva de confundir el colédoco traccionado con el conducto cístico.",
                ),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 42 años llega con dolor constante en hipocondrio derecho de 16 horas, signo de Murphy positivo y temperatura de 38.2 °C, pero aún no tiene ultrasonido. Según los criterios TG18, ¿cómo se clasifica su diagnóstico?",
                    [
                        "Diagnóstico definitivo de colecistitis aguda",
                        "Sospecha diagnóstica de colecistitis aguda",
                        "Cólico biliar no complicado",
                        "Colangitis aguda grave confirmada",
                    ],
                    1,
                    "TG18 define sospecha diagnóstica con un ítem local (A) más uno sistémico (B); para diagnóstico definitivo se requiere además confirmación por imagen (C).",
                ),
                preg(
                    "Un paciente de 67 años con colecistitis aguda presenta PA 82/50 mmHg que requiere noradrenalina, creatinina de 2.4 mg/dL y plaquetas de 84,000/µL. ¿Qué grado de gravedad TG18 le corresponde?",
                    [
                        "Grado I (leve)",
                        "Grado II (moderada)",
                        "Grado III (grave)",
                        "Grado 0 (crónica reagudizada)",
                    ],
                    2,
                    "Cualquier disfunción orgánica (cardiovascular con vasopresor, renal Cr >2.0 o hematológica plaquetas <100,000) clasifica el cuadro como colecistitis aguda Grado III (grave).",
                ),
                preg(
                    "¿Cuál de los siguientes elementos NO forma parte de los tres criterios de la visión crítica de seguridad de Strasberg?",
                    [
                        "Triángulo hepatocístico completamente libre de grasa y tejido fibroso",
                        "Tercio inferior de la vesícula despegado de la placa cística",
                        "Exposición y disección circunferencial completa del colédoco hasta el duodeno",
                        "Confirmar que únicamente dos estructuras entran a la vesícula biliar",
                    ],
                    2,
                    "Exponer innecesariamente el colédoco aumenta el riesgo de lesión biliar y vascular; la visión crítica solo verifica las dos estructuras entrando a la vesícula tras despejar el triángulo y la placa cística.",
                ),
                preg(
                    "Durante una colecistectomía laparoscópica el adscrito encuentra un síndrome de Mirizzi con fibrosis severa que impide ver con seguridad las estructuras del triángulo. Según las guías SAGES, ¿cuál es la acción más segura?",
                    [
                        "Clipar la estructura tubular más visible para terminar rápidamente",
                        "Usar electrocauterio monopolar a máxima potencia en la zona del colédoco",
                        "Detenerse, considerar colangiografía o pedir ayuda y realizar una colecistectomía subtotal",
                        "Cerrar sin drenaje ni tratamiento adicional",
                    ],
                    2,
                    "Cuando no se logra la visión crítica de seguridad, las tácticas de rescate (colecistectomía subtotal, colangiografía o apoyo senior) evitan lesiones devastadoras de la vía biliar principal.",
                ),
                preg(
                    "Un hombre de 52 años tiene cálculos biliares de 1 cm hallados por ultrasonido de rutina, sin haber tenido nunca dolor abdominal, fiebre ni alteración en pruebas hepáticas. ¿Cuál es la conducta indicada?",
                    [
                        "Colecistectomía laparoscópica urgente en el mismo mes",
                        "Vigilancia clínica sin cirugía por bajo riesgo anual de síntomas",
                        "Colangiopancreatografía retrógrada endoscópica (CPRE) preventiva",
                        "Ciclo de antibióticos orales por cuatro semanas",
                    ],
                    1,
                    "La colelitiasis asintomática sin factores especiales (vesícula en porcelana, pólipo >10 mm, lito >3 cm) se maneja con vigilancia clínica.",
                ),
                preg(
                    "Una mujer de 39 años consulta por dolor en hipocondrio derecho de 2 horas tras comida grasa, irradiado a escápula, que cede con analgesia y sin fiebre ni leucocitosis. Su ultrasonido muestra litos móviles con pared de 2 mm y colédoco de 4 mm. ¿Qué diagnóstico corresponde?",
                    [
                        "Cólico biliar no complicado",
                        "Colecistitis aguda Grado II",
                        "Colangitis aguda ascendente",
                        "Colecistitis enfisematosa",
                    ],
                    0,
                    "El dolor típico posprandial de duración menor a 4–6 horas sin datos inflamatorios locales, sistémicos ni ecográficos corresponde a cólico biliar.",
                ),
                preg(
                    "Un paciente de 55 años operado de colecistectomía laparoscópica hace 72 horas consulta por dolor abdominal progresivo, náusea, fiebre de 38.3 °C y bilirrubina total de 4.2 mg/dL (predominio directo). ¿Qué debes descartar prioritariamente?",
                    [
                        "Irritación diafragmática benigna por neumoperitoneo residual",
                        "Fuga biliar, lesión de vía biliar principal o coledocolitiasis residual",
                        "Gastritis aguda por ketorolaco",
                        "Estreñimiento posoperatorio simple",
                    ],
                    1,
                    "El dolor creciente con fiebre e ictericia o hiperbilirrubinemia posoperatoria obliga a estudio inmediato de la vía biliar mediante ultrasonido/TC y colangiorresonancia.",
                ),
                preg(
                    "¿Cuál es el mejor momento para realizar colecistectomía laparoscópica en un paciente sano con colecistitis aguda Grado I según TG18?",
                    [
                        "De forma temprana durante la misma hospitalización",
                        "Esperar invariablemente 6 meses con antibióticos orales",
                        "Nunca operar laparoscópicamente una colecistitis aguda",
                        "Realizar colecistostomía percutánea en todos los casos",
                    ],
                    0,
                    "La colecistectomía laparoscópica temprana en Grado I (y Grado II seleccionados) reduce recurrencias, días de hospitalización y costos sin aumentar lesiones biliares.",
                ),
            ],
            "caso": {
                "titulo": "Colecistitis aguda Grado II y triángulo hepatocístico difícil",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 51 años sin comorbilidades graves acude por dolor constante en hipocondrio derecho de 80 horas, vómito y fiebre de 38.3 °C. Murphy positivo, leucocitos 19,100/µL, bilirrubina total 1.1 mg/dL, creatinina 0.8 mg/dL, INR 1.0 y plaquetas 240,000/µL. Ultrasonido: litos, pared de 5 mm y líquido pericolecístico. ¿Qué grado TG18 tiene?",
                        "opciones": [
                            {
                                "t": "Colecistitis aguda Grado II (moderada), tributaria de antibióticos IV y valoración de colecistectomía laparoscópica temprana por equipo capacitado",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Exacto. Cumple >72 horas de evolución y leucocitosis >18,000/µL sin falla orgánica (Grado II). Al tener buen estado funcional puede operarse con precauciones de seguridad.",
                            },
                            {
                                "t": "Colecistitis aguda Grado I (leve), sin necesidad de antibióticos",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. Tanto la evolución >72 h como los leucocitos >18,000/µL elevan el cuadro a Grado II (moderada).",
                            },
                            {
                                "t": "Colecistitis aguda Grado III (grave), contraindicando siempre cualquier cirugía",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. No presenta ninguna disfunción orgánica (renal, hepática, hematológica, neurológica, respiratoria ni cardiovascular).",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Durante la laparoscopía encuentras una vesícula muy tensa con edema intenso e induración fibrosa en el triángulo hepatocístico. Tras descomprimir la vesícula e intentar disección cuidadosa lateral no logras despejar el tercio inferior de la placa cística ni distinguir dos estructuras claras entrando a la vesícula. ¿Cuál es tu decisión?",
                        "opciones": [
                            {
                                "t": "Hacer pausa de seguridad sin clipar ni cortar nada, solicitar apoyo senior y considerar táctica de rescate como colecistectomía subtotal",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Conducta ejemplar según SAGES. Nunca se coloca un clip si no se cumple la visión crítica de seguridad; la subtotal protege el colédoco.",
                            },
                            {
                                "t": "Clipar la estructura tubular más larga que baja hacia el duodeno porque parece el cístico",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error catastrófico: esta es exactamente la ilusión perceptiva responsable de las lesiones mayores del colédoco.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Se realiza una colecistectomía subtotal fenestrada extrayendo todos los litos, con cierre seguro o cuidado del muñón y colocación de drenaje cerrado cerca del lecho. Al segundo día la paciente está afebril y tolera dieta líquida. ¿Qué seguimiento posoperatorio es correcto?",
                        "opciones": [
                            {
                                "t": "Vigilar características y débito del drenaje para descartar fuga biliar, completar antibióticos según evolución y revisar siempre la patología definitiva",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente. Una colecistectomía subtotal segura puede presentar fuga biliar menor autolimitada controlada por el drenaje, y revisar la histopatología cierra el ciclo de seguridad.",
                            },
                            {
                                "t": "Retirar el drenaje de inmediato sin observar el líquido y descartar la pieza quirúrgica sin patología",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto. Toda vesícula resecada requiere histopatología y en una subtotal debe vigilarse el drenaje antes de retirarlo.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Clasificaste correctamente con TG18, respetaste la visión crítica de seguridad de Strasberg frente a una anatomía hostil y ejecutaste una táctica de rescate segura que previno una lesión de la vía biliar.",
                    },
                },
            },
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b3-obstruccion-intestinal-ileo",
            "titulo": "Obstrucción intestinal mecánica e íleo",
            "anio": "R1",
            "bloque": 3,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Diferenciación entre obstrucción mecánica e íleo paralítico, bridas y hernias encarceladas o estranguladas, tomografía y signos de asa cerrada, prueba de contraste hidrosoluble (Gastrografin) y criterios quirúrgicos.",
            "minutos": 18,
            "preguntaInicial": "Un varón de 60 años con antecedente de laparotomía por traumatismo hace 5 años llega con vómito bilioso, dolor cólico intermitente, distensión abdominal y ausencia de canalización de gases por 24 horas. Está estable y sin rebote. ¿Qué prueba diagnóstica solicitas y qué papel terapéutico tiene el contraste hidrosoluble?",
            "repasoClase": [1, 2, 4, 5, 6],
            "resumen": {
                "intro": "La obstrucción intestinal representa una fracción sustancial de las admisiones urgentes en Cirugía General y exige una evaluación ágil porque el margen entre el éxito no operatorio y la necrosis intestinal catastrófica suele ser estrecho. Para el residente R1, el reto clínico central consiste en responder tres preguntas en secuencia: primero, ¿es una obstrucción mecánica verdadera o un íleo funcional?; segundo, ¿existen signos clínicos o tomográficos de estrangulación, isquemia o asa cerrada que obliguen a operar ahora mismo?; y tercero, si el paciente es candidato a manejo conservador, ¿cómo optimizar la reanimación, la descompresión nasogástrica y la prueba con contraste hidrosoluble para tomar una decisión definitiva dentro de las primeras 72 horas?",
                "secciones": [
                    {
                        "titulo": "Fisiopatología, etiologías principales y diferencia con el íleo paralítico",
                        "rotulos": [
                            "Causas en delgado: bridas y hernias",
                            "Obstrucción de colon y vólvulo",
                            "Mecanismo fisiopatológico progresivo",
                            "Clínica distinta del íleo funcional",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-obstruccion",
                            "Etiología, hallazgos tomográficos de peligro y algoritmo con contraste hidrosoluble en obstrucción intestinal.",
                        ),
                        "puntos": [
                            "En el intestino delgado, las bridas o adherencias posoperatorias ocasionan cerca del 60 a 75 % de las obstrucciones mecánicas en adultos con antecedentes quirúrgicos. Cuando el abdomen es virgen sin cicatrices previas, las primeras causas a descartar son las hernias externas encarceladas o estranguladas —inguinales, femorales, umbilicales—, seguidas de neoplasias, hernias internas, enfermedad de Crohn e intususcepción.",
                            "En el intestino grueso las causas más frecuentes son el adenocarcinoma colorrectal obstructivo, las estenosis benignas por diverticulitis previa y el vólvulo de sigmoides o ciego. Con una válvula ileocecal competente se genera una verdadera asa cerrada colónica con dilatación rápida del ciego; un diámetro cecal mayor de 10 a 12 cm conlleva alto riesgo de perforación por ley de Laplace.",
                            "Por encima de la obstrucción se acumulan aire deglutido y litros de secreciones digestivas ricas en sodio, potasio, cloro y bicarbonato, generando deshidratación isotónica, hipokalemia, alcalosis metabólica por vómito y tercer espacio. La distensión venosa parietal compromete progresivamente la perfusión capilar, favorece translocación bacteriana y conduce a isquemia, gangrena y perforación si no se resuelve.",
                            "El íleo paralítico o adinámico produce distensión, intolerancia oral, náusea y ausencia de canalización de gases, pero suele carecer de dolor cólico rítmico intenso y presenta ruidos intestinales disminuidos o ausentes sin un punto de transición mecánico en la imagen. Sus causas frecuentes son el posoperatorio inmediato, hipokalemia o hipomagnesemia, fármacos opioides, sepsis e infecciones retroperitoneales.",
                        ],
                    },
                    {
                        "titulo": "Evaluación clínica dirigida: bridas versus hernias estranguladas",
                        "rotulos": [
                            "Características del vómito según nivel",
                            "Exploración obligatoria de hernias",
                            "Datos clínicos de estrangulación",
                            "Diferencial del síndrome pseudoobstructivo",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-eii-crohn-cuci",
                            "Contexto de patología inflamatoria y estenosante intestinal que forma parte del diagnóstico diferencial obstructivo.",
                        ),
                        "puntos": [
                            "El patrón de síntomas orienta el sitio anatómico: las obstrucciones proximales en duodeno o yeyuno causan vómito temprano, abundante y bilioso con menor distensión abdominal; las obstrucciones distales de íleon presentan vómito tardío, progresivamente fecaloideo por sobrecrecimiento bacteriano, con mayor distensión abdominal y dolor cólico difuso.",
                            "Es un mandato absoluto descubrir y palpar cuidadosamente todos los orificios herniarios —umbilical, epigástrico, cicatrices de laparotomía o trócares, región inguinal y canal femoral— especialmente en adultos mayores delgados. Una hernia encarcelada puede estar irreductible pero aún viable; cuando hay dolor intenso continuo, eritema, calor, leucocitosis o irritación local debes asumir estrangulación.",
                            "Vigila los signos clínicos clásicos que advierten estrangulación o necrosis intestinal: transición de dolor cólico intermitente a dolor constante y severo, taquicardia desproporcionada, fiebre, leucocitosis elevada, acidosis metabólica con hiperlactatemia y defensa o rebote localizado. La ausencia aislada de fiebre no descarta isquemia en evolución.",
                            "El síndrome de Ogilvie o pseudoobstrucción colónica aguda simula obstrucción mecánica del colon en ancianos hospitalizados con comorbilidades graves, trauma o uso de sedantes, mostrando dilatación marcada sin lesión obstructiva en la tomografía. Su manejo inicial es médico con corrección de electrolitos, descompresión y neostigmina selectiva, reservando la cirugía para isquemia o perforación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 81 años delgada y sin cirugías previas acude por vómito bilioso, distensión abdominal moderada y dolor cólico de 16 horas. Al revisar la región inguinal derecha notas una pequeña tumoración dura, muy dolorosa e irreductible por debajo del ligamento inguinal. ¿Cuál es el diagnóstico y qué NO debes intentar?",
                            "respuesta": "Obstrucción intestinal mecánica secundaria a hernia femoral encarcelada o estrangulada. No debes intentar maniobras forzadas de reducción (taxis) si existe dolor intenso, tiempo prolongado o sospecha de compromiso vascular; corresponde reanimación rápida y exploración quirúrgica urgente.",
                        },
                    },
                    {
                        "titulo": "Estudios de imagen: radiografía simple y tomografía contrastada",
                        "rotulos": [
                            "Hallazgos en radiografía simple",
                            "Valor superior de la tomografía",
                            "Signos tomográficos de asa cerrada",
                            "Señales de isquemia intestinal en TC",
                        ],
                        "puntos": [
                            "La radiografía abdominal puede orientar rápidamente mostrando asas de intestino delgado dilatadas mayores de 3 cm con válvulas conniventes que cruzan toda la luz, múltiples niveles hidroaéreos escalonados en bipedestación y escasez o ausencia de gas en el colon y recto. No obstante, su sensibilidad para detectar estrangulación o determinar la etiología exacta es insuficiente. Por esa razón, la radiografía resulta útil como seguimiento seriado tras contraste hidrosoluble, pero rara vez sustituye la evaluación inicial con tomografía en el adulto.",
                            "Según las guías EAST y WSES Bologna, la tomografía computarizada abdominopélvica con contraste intravenoso es el estudio de elección porque confirma el diagnóstico, localiza el punto de transición entre asas dilatadas y colapsadas, define la causa —bridas, hernia, tumor o estenosis— y detecta signos de alarma que cambian de inmediato la conducta quirúrgica. En pacientes estables no es necesario demorar el estudio administrando contraste oral de rutina, pues el líquido retenido en las asas dilatadas suele actuar como excelente contraste intraluminal natural.",
                            "Reconoce en la tomografía la temida obstrucción en asa cerrada, donde un segmento intestinal queda atrapado en dos puntos contiguos —frecuente en hernias internas o bandas únicas— adoptando disposición en U o en C con convergencia de vasos mesentéricos, signo del remolino (whirl sign) o signo del pico de ave; esta condición tiene altísimo riesgo de necrosis temprana. A diferencia de la obstrucción simple por adherencias, el asa cerrada no responde al tratamiento con sonda nasogástrica y suele progresar silenciosamente hacia infarto transmural.",
                            "Los signos tomográficos de estrangulación o isquemia incluyen engrosamiento o adelgazamiento parietal con pérdida del realce mucoso tras el contraste, edema y congestionamiento venoso mesentérico, ascitis o líquido libre interasas abundante, neumatosis intestinal y gas en el sistema venoso portal. Cualquiera de estos hallazgos indica exploración quirúrgica urgente. Además, la ausencia de gas en las asas y el aumento progresivo de lactato sérico obligan a priorizar el paso directo a quirófano sin repetir estudios innecesarios.",
                        ],
                    },
                    {
                        "titulo": "Manejo conservador inicial y descompresión con sonda nasogástrica",
                        "rotulos": [
                            "Reanimación isotónica y electrolitos",
                            "Indicación selectiva de sonda SNG",
                            "Monitoreo de diuresis y gastos",
                            "Suspensión de fármacos pro-íleo",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-obstruccion",
                            "Pasos de estabilización inicial, descompresión nasogástrica y vigilancia en manejo no operatorio.",
                        ),
                        "puntos": [
                            "En el paciente hemodinámicamente estable con obstrucción por bridas y sin datos de estrangulación, peritonitis ni asa cerrada, el manejo no operatorio inicial resuelve hasta el 70 a 80 % de los casos. Inicia ayuno estricto, reanimación vigorosa con cristaloides balanceados isotónicos —evitando sobrecarga en cardiópatas— y reposición cuidadosa de potasio y magnesio para favorecer la motilidad.",
                            "La colocación de sonda nasogástrica de calibre adecuado (16–18 Fr) en succión intermitente descomprime el estómago y el intestino proximal, disminuye el dolor y la distensión y previene la broncoaspiración. Está indicada en pacientes con vómito persistente, distensión marcada o íleo severo, mientras que en cuadros leves o parciales sin vómito puede valorarse de forma selectiva.",
                            "Cuantifica con precisión el gasto diario de la sonda nasogástrica —reponiendo volumen e iones cuando es elevado— y coloca monitoreo urinario si existe deshidratación severa o lesión renal aguda buscando una meta de diuresis mayor de 0.5 mL/kg/h. Registra además la evolución del dolor, signos vitales, distensión abdominal y paso de gases o evacuaciones.",
                            "Suspende fármacos que frenen la motilidad intestinal como anticolinérgicos y reduce al mínimo los opioides sustituyéndolos parcialmente con analgesia multimodal segura. Realiza exploraciones abdominales seriadas cada 4 a 6 horas y laboratorios de control (lactato, leucocitos y electrolitos) para detectar sin retraso cualquier deterioro clínico.",
                        ],
                    },
                    {
                        "titulo": "Prueba de contraste hidrosoluble (Gastrografin): diagnóstico y terapia",
                        "rotulos": [
                            "Mecanismo osmótico y seguridad",
                            "Protocolo práctico de administración",
                            "Interpretación radiológica a las 24 h",
                            "Contraindicaciones y precauciones",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-abdomen-agudo",
                            "Criterios de peligro que excluyen la prueba conservadora y obligan a intervención quirúrgica inmediata.",
                        ),
                        "puntos": [
                            "En la obstrucción intestinal por adherencias sin sospecha de estrangulación, tanto EAST como las guías Bologna WSES respaldan la prueba con medio de contraste hidrosoluble hiperosmolar (como diatrizoato o Gastrografin). Su alta osmolaridad arrastra agua hacia la luz intestinal, reduce el edema parietal y estimula las contracciones peristálticas, ofreciendo efecto diagnóstico y terapéutico.",
                            "El protocolo habitual consiste en descomprimir primero el estómago con la sonda nasogástrica durante unas horas, administrar entre 50 y 100 mL de contraste hidrosoluble por la sonda o vía oral, pinzarla de una a tres horas para evitar aspiración inmediata y obtener una radiografía abdominal de control entre las 8 y 24 horas posteriores.",
                            "La llegada visible del contraste al colon en la radiografía obtenida dentro de las primeras 24 horas predice con una sensibilidad y especificidad cercanas al 90–96 % que la obstrucción se resolverá sin cirugía, permitiendo reiniciar dieta progresiva temprana y reducir la estancia hospitalaria. Si el contraste no alcanza el colon a las 24 horas, aumenta considerablemente la probabilidad de requerir laparotomía.",
                            "Nunca administres medio de contraste hidrosoluble si existe sospecha de perforación, estrangulación o inestabilidad hemodinámica, y protege estrictamente la vía aérea en pacientes con vómito activo o deterioro neurológico porque su aspiración pulmonar puede provocar neumonitis química grave. También evita el bario en obstrucción aguda porque se impacta y agrava una eventual peritonitis.",
                        ],
                        "ejercicio": {
                            "pregunta": "A un paciente estable con obstrucción intestinal por bridas se le administran 100 mL de Gastrografin tras descompresión con SNG. En la radiografía de control a las 24 horas se observa contraste abundante en el colon ascendente y el paciente acaba de canalizar gases. ¿Qué conducta corresponde?",
                            "respuesta": "Continuar manejo no operatorio con retiro progresivo de la sonda nasogástrica e inicio gradual de vía oral líquida a blanda, manteniendo vigilancia clínica, porque la llegada de contraste al colon en 24 horas predice fuertemente resolución sin cirugía.",
                        },
                    },
                    {
                        "titulo": "Criterios absolutos de cirugía, ventana de 72 horas y abordaje operatorio",
                        "rotulos": [
                            "Indicaciones absolutas urgentes",
                            "Límite seguro de 72 horas en NOM",
                            "Principios de laparotomía y viabilidad",
                            "Papel de la laparoscopía selectiva",
                        ],
                        "puntos": [
                            "Las indicaciones absolutas para intervención quirúrgica inmediata comprenden peritonitis generalizada o rebote franco, choque o sepsis persistente, dolor abdominal continuo refractario, hernia encarcelada con sospecha de estrangulación, obstrucción en asa cerrada, neumoperitoneo o signos tomográficos de isquemia como falta de realce parietal, neumatosis intestinal o gas portal.",
                            "En ausencia de criterios urgentes, el manejo no operatorio puede mantenerse de manera segura hasta un máximo aproximado de 72 horas siempre que exista estabilidad y mejoría gradual. Mantener una obstrucción mecánica sin resolución más allá de ese límite incrementa significativamente el riesgo de isquemia tardía, complicaciones sépticas y mortalidad posoperatoria.",
                            "En quirófano se inicia generalmente por laparotomía media, especialmente ante distensión severa o cirugías previas múltiples, con lisis cuidadosa de bridas y evaluación sistemática de la viabilidad intestinal tras liberar el segmento comprimido: color rosado, peristaltismo activo y pulso mesentérico palpable confirman vitalidad. En caso de duda espera 10 a 15 minutos bajo compresas tibias antes de decidir resección y anastomosis. Si una enterotomía accidental ocurre durante la disección, repárala de inmediato en el plano transversal o evalúa resección segmentaria según calidad del tejido.",
                            "El abordaje laparoscópico puede emplearse con seguridad en pacientes cuidadosamente seleccionados —pocas cirugías previas, distensión moderada, probable brida única y cirujano experimentado— usando acceso abierto en el cuadrante superior izquierdo para evitar lesionar asas dilatadas adheridas a la cicatriz previa, convirtiendo oportunamente a cirugía abierta si la visibilidad o el riesgo de enterotomía son altos. Recuerda que convertir a laparotomía para proteger al paciente jamás constituye un fracaso, sino una muestra de madurez y seguridad quirúrgica.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de decisiones en obstrucción intestinal e íleo",
                    "columnas": [
                        "Escenario clínico",
                        "Hallazgo clave / imagen",
                        "Conducta recomendada",
                        "Límite o meta crítica",
                    ],
                    "filas": [
                        [
                            "Bridas sin alarma",
                            "Punto de transición sin isquemia en TC",
                            "Reanimación, SNG y prueba Gastrografin",
                            "Operar si no resuelve en <=72 h",
                        ],
                        [
                            "Hernia estrangulada",
                            "Masa inguinal/femoral tensa y dolorosa",
                            "Reanimación y cirugía urgente (no taxis)",
                            "Evaluar viabilidad intestinal en vivo",
                        ],
                        [
                            "Asa cerrada / isquemia",
                            "Signo remolino, neumatosis o gas portal",
                            "Laparotomía inmediata + antibiótico IV",
                            "Resección si necrosis irreversible",
                        ],
                        [
                            "Íleo paralítico",
                            "Sin punto de transición mecánico",
                            "Corregir K/Mg, reducir opioides y deambular",
                            "Tratar causa desencadenante primaria",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Intentar reducción forzada (taxis) de una hernia encarcelada con eritema, dolor constante o sospecha de estrangulación.",
                    "Administrar bario oral ante sospecha de obstrucción intestinal aguda o posible perforación.",
                    "Prolongar indefinidamente el manejo conservador más allá de 72 horas sin mejoría clínica o cuando el contraste no llega al colon.",
                    "Omitir el examen de las regiones inguinales y femorales en una obstrucción sin cirugías abdominales previas.",
                ],
                "perlas": [
                    "Las bridas o adherencias causan hasta tres cuartas partes de las obstrucciones de delgado en pacientes operados; en abdomen virgen piensa primero en hernias.",
                    "La tomografía contrastada supera ampliamente a la radiografía simple al identificar punto de transición, asa cerrada y signos tempranos de isquemia.",
                    "Si el contraste hidrosoluble (Gastrografin) llega al colon en menos de 24 horas, predice resolución no operatoria en más del 90 % de los casos.",
                    "El cambio de dolor cólico en oleadas a dolor continuo y severo es la bandera clínica clásica de estrangulación intestinal.",
                    "Siempre corrige el potasio y el magnesio y suspende opioides innecesarios antes de concluir que un íleo posoperatorio es refractario.",
                    "Para ingresar por laparoscopía en abdomen previamente operado, utiliza acceso abierto fuera de la cicatriz media (habitualmente hipocondrio izquierdo).",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al cuarto tema de Cirugía General R1: obstrucción intestinal mecánica e íleo. En guardia aprenderás a diferenciar un íleo funcional de una obstrucción por bridas o hernia, a leer los signos de alarma en la tomografía y a aplicar con precisión la prueba de contraste hidrosoluble antes de cruzar la ventana crítica de las 72 horas.",
                "puentes": [
                    "Empecemos separando las causas de intestino delgado, colon e íleo paralítico, junto con la fisiopatología de los líquidos perdidos.",
                    "Pasemos a la exploración clínica indispensable: cómo orienta el vómito, por qué revisar siempre las hernias y cómo reconocer estrangulación temprana.",
                    "En la imagen manda la tomografía contrastada; revisemos qué significa una asa cerrada y qué signos obligan a operar de inmediato.",
                    "Para pacientes estables sin alarma, organicemos la reanimación, la reposición electrolítica y la descompresión con sonda nasogástrica.",
                    "Apliquemos ahora la prueba diagnóstica y terapéutica con contraste hidrosoluble y su lectura clave a las veinticuatro horas.",
                    "Terminemos repasando las indicaciones absolutas de quirófano, el límite de 72 horas y cómo valorar la viabilidad intestinal durante la cirugía.",
                ],
                "cierre": "Llévate esta secuencia clara para tu guardia: revisa siempre los orificios herniarios, descarta asa cerrada o isquemia con tomografía, descomprime y usa Gastrografin en bridas estables, y opera sin dudar ante peritonitis, deterioro o falla a las 72 horas.",
            },
            "guias": [
                {
                    "nombre": "EAST Practice Management Guideline: Evaluation and Management of Small-Bowel Obstruction (Maung et al.)",
                    "anio": 2012,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/23117589/",
                },
                {
                    "nombre": "Bologna Guidelines for Diagnosis and Management of Adhesive Small Bowel Obstruction (WSES 2017 Update)",
                    "anio": 2018,
                    "url": "https://doi.org/10.1186/s13017-018-0185-2",
                },
                {
                    "nombre": "WSES Guidelines for the Management of Acute Colonic Diverticulitis (causa obstructiva colónica, Sartelli et al.)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32381121/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Cuál es la causa más frecuente de obstrucción mecánica de intestino delgado en adultos con cirugías previas?",
                    "Las bridas o adherencias posoperatorias (aproximadamente 60–75 % de los casos).",
                ),
                card(
                    "¿Cuál es la primera causa de obstrucción de intestino delgado en un adulto sin cicatrices ni cirugías previas?",
                    "Las hernias externas encarceladas o estranguladas (inguinales, femorales o umbilicales).",
                ),
                card(
                    "¿Qué diferencia radiológica principal separa una obstrucción mecánica de un íleo paralítico?",
                    "La presencia de un punto de transición definido entre asas proximales dilatadas y distales colapsadas en la obstrucción mecánica.",
                ),
                card(
                    "¿Qué trastorno hidroelectrolítico suele acompañar al vómito abundante de una obstrucción intestinal alta?",
                    "Deshidratación con hipokalemia, hipocloremia y alcalosis metabólica.",
                ),
                card(
                    "¿Qué signo clínico sugiere que una obstrucción simple ha progresado a estrangulación intestinal?",
                    "La transición de dolor cólico intermitente a dolor constante y severo, asociada a taquicardia, fiebre o acidosis láctica.",
                ),
                card(
                    "¿Qué significa el signo del remolino (whirl sign) o de asa cerrada en la tomografía de abdomen?",
                    "Que un segmento intestinal está atrapado o torcido en dos puntos contiguos con alto riesgo de compromiso vascular y necrosis temprana.",
                ),
                card(
                    "¿Qué signos tomográficos confirman alta sospecha de isquemia o estrangulación intestinal?",
                    "Disminución o pérdida de realce parietal, neumatosis intestinal, gas venoso portal, líquido libre abundante e ingurgitación mesentérica.",
                ),
                card(
                    "¿Por qué se llama terapéutico al contraste hidrosoluble (Gastrografin) en la obstrucción por bridas?",
                    "Porque su hiperosmolaridad atrae agua hacia la luz, reduce el edema parietal y estimula la peristalsis, acelerando la resolución no operatoria.",
                ),
                card(
                    "¿Qué hallazgo en la prueba con Gastrografin predice con >90 % éxito del manejo conservador?",
                    "La visualización del medio de contraste en el colon en la radiografía obtenida dentro de las 24 horas siguientes.",
                ),
                card(
                    "¿Cuál es el riesgo de aspirar contraste hidrosoluble durante su administración por sonda o vía oral?",
                    "Provocar una neumonitis química grave; por ello debe descomprimirse primero el estómago y proteger la vía aérea.",
                ),
                card(
                    "¿Cuál es la duración máxima segura del manejo no operatorio en obstrucción por bridas sin mejoría?",
                    "Aproximadamente 72 horas según las guías Bologna WSES; si no resuelve debe indicarse intervención quirúrgica.",
                ),
                card(
                    "¿Qué criterios transoperatorios indican que un segmento intestinal liberado conserva viabilidad?",
                    "Color rosado uniforme, presencia de peristaltismo visible y latido arterial mesentérico palpable tras esperar con compresas tibias.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 54 años con antecedente de apendicectomía abierta acude por dolor cólico, distensión y vómito bilioso de 20 horas. Está hemodinámicamente estable, sin fiebre ni rebote. ¿Cuál es el estudio de elección para confirmar nivel, etiología y descartar isquemia?",
                    [
                        "Tomografía computarizada abdominopélvica con contraste IV",
                        "Colon por enema con bario de urgencia",
                        "Ultrasonido hepático y de vías biliares",
                        "Radiografía simple de abdomen únicamente, sin más estudios",
                    ],
                    0,
                    "La TC con contraste IV es el estándar de elección según EAST y WSES Bologna porque identifica punto de transición, etiología, asa cerrada y signos de isquemia intestinal.",
                ),
                preg(
                    "¿Qué hallazgo en la exploración física contraindica intentar la reducción manual (taxis) de una hernia inguinal encarcelada?",
                    [
                        "Antecedente de cirugía de próstata hace cinco años",
                        "Eritema cutáneo, dolor constante intenso, fiebre o sospecha de estrangulación",
                        "Distensión abdominal leve con ruidos presentes",
                        "Presencia de estreñimiento crónico ocasional",
                    ],
                    1,
                    "Ante sospecha de estrangulación o isquemia está contraindicada la reducción manual porque podría reintroducirse un asa necrótica a la cavidad peritoneal.",
                ),
                preg(
                    "Una mujer de 67 años presenta obstrucción intestinal por adherencias sin signos de estrangulación. Se descomprime con sonda nasogástrica y se administran 100 mL de contraste hidrosoluble. A las 24 horas el contraste se observa claramente en el colon derecho y canaliza gases. ¿Cuál es la interpretación correcta?",
                    [
                        "Alta probabilidad (>90 %) de resolución sin cirugía; avanzar manejo conservador",
                        "Indicación absoluta de laparotomía inmediata por perforación",
                        "Confirmación de vólvulo de sigmoides",
                        "Falla completa del tratamiento conservador",
                    ],
                    0,
                    "La llegada de contraste hidrosoluble al colon dentro de las primeras 24 horas predice fuertemente el éxito del manejo no operatorio y permite iniciar vía oral progresiva.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en la tomografía abdominal constituye una indicación para exploración quirúrgica inmediata?",
                    [
                        "Asas de delgado de 3.4 cm sin líquido libre ni alteración parietal",
                        "Gas en el sistema venoso portal y neumatosis intestinal",
                        "Diverticulosis colónica incidental sin inflamación",
                        "Coprostasis moderada en el recto",
                    ],
                    1,
                    "La neumatosis intestinal y el gas venoso portal son signos tardíos de isquemia o necrosis intestinal transmural que exigen cirugía urgente.",
                ),
                preg(
                    "¿Qué medio de contraste está contraindicado administrar vía oral ante una sospecha de obstrucción intestinal aguda con riesgo de perforación?",
                    [
                        "Solución isotónica salina para irrigación",
                        "Suspensión de bario",
                        "Contraste hidrosoluble con supervisión y vía aérea protegida en bridas estables",
                        "Aire ambiental para insuflación controlada",
                    ],
                    1,
                    "El bario se impacta proximal a la obstrucción y si existe perforación provoca una grave peritonitis química y bacteriana de muy alta mortalidad.",
                ),
                preg(
                    "Un paciente de 72 años en su segundo día posoperatorio de prótesis de cadera recibe morfina IV frecuente. Tiene distensión abdominal difusa sin dolor cólico, ruidos muy disminuidos, potasio de 2.7 mEq/L y TC sin punto de transición mecánico. ¿Cuál es el diagnóstico y manejo inicial?",
                    [
                        "Obstrucción en asa cerrada; laparotomía urgente",
                        "Íleo paralítico; corregir potasio, reducir opioides y movilización temprana",
                        "Hernia femoral estrangulada; exploración inguinal inmediata",
                        "Perforación de colon; colostomía de Hartmann",
                    ],
                    1,
                    "La ausencia de transición mecánica junto con hipokalemia y opioides define un íleo paralítico o funcional cuyo tratamiento es corregir desencadenantes.",
                ),
                preg(
                    "En una obstrucción mecánica de colon con válvula ileocecal competente, ¿a partir de qué diámetro cecal aproximado aumenta críticamente el riesgo de perforación?",
                    [
                        "4 a 5 cm",
                        "6 a 7 cm",
                        "10 a 12 cm",
                        "20 a 22 cm",
                    ],
                    2,
                    "Por la ley de Laplace, la pared cecal delgada soporta la mayor tensión; una dilatación sostenida mayor de 10–12 cm implica riesgo elevado de isquemia y perforación.",
                ),
                preg(
                    "Según las guías Bologna WSES, ¿en qué situación puede elegirse con seguridad la laparoscopía para lisis de adherencias en una obstrucción intestinal?",
                    [
                        "Paciente en choque séptico con abdomen muy distendido y múltiples laparotomías",
                        "Paciente estable con pocas cirugías previas, distensión moderada y sospecha de brida única por equipo experto",
                        "Paciente con sospecha confirmada de peritonitis fecaloidea",
                        "Siempre sin importar la dilatación de las asas intestinales",
                    ],
                    1,
                    "En casos seleccionados con acceso abierto fuera de la cicatriz previa (p. ej., cuadrante superior izquierdo), la laparoscopía reduce morbilidad y estancia.",
                ),
            ],
            "caso": {
                "titulo": "Obstrucción intestinal por bridas: del Gastrografin al quirófano",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 57 años con antecedente de histerectomía abdominal hace 8 años consulta por dolor cólico periumbilical, náusea, vómito bilioso y falta de canalización de gases desde hace 28 horas. PA 118/74 mmHg, FC 90 lpm, T 36.8 °C. Abdomen distendido, sin eritema herniario ni rebote. La TC muestra asas de yeyuno e íleon dilatadas hasta 3.8 cm con punto de transición único y sin isquemia ni asa cerrada. ¿Cuál es tu manejo inicial?",
                        "opciones": [
                            {
                                "t": "Ayuno, reanimación isotónica con electrolitos, descompresión con sonda nasogástrica y prueba con contraste hidrosoluble",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Acertado. Al estar estable y sin datos de estrangulación ni asa cerrada, cumple criterios ideales para manejo conservador y prueba de Gastrografin.",
                            },
                            {
                                "t": "Administrar bario oral y enviar a casa con cita abierta en dos días",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. El bario está contraindicado en obstrucción aguda y todo paciente obstruido requiere hospitalización y vigilancia seriada.",
                            },
                            {
                                "t": "Subirla de inmediato a laparotomía exploradora sin intentar tratamiento conservador",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Prematuro. Hasta 70–80 % de las obstrucciones por bridas no complicadas resuelven sin cirugía con reanimación, SNG y contraste hidrosoluble.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Se administraron 100 mL de Gastrografin tras descompresión gástrica. A las 24 horas la radiografía muestra el contraste detenido en intestino delgado sin llegar al colon; además en las últimas dos horas el dolor dejó de ser cólico para volverse continuo, la FC subió a 114 lpm y el lactato pasó de 1.1 a 3.0 mmol/L. ¿Qué haces ahora?",
                        "opciones": [
                            {
                                "t": "Indicar intervención quirúrgica urgente, iniciar antibióticos IV empíricos y optimizar reanimación previa a quirófano",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Decisión exacta. Dolor continuo, taquicardia progresiva, elevación de lactato y ausencia de avance del contraste indican alta sospecha de estrangulación en evolución.",
                            },
                            {
                                "t": "Repetir una segunda dosis de Gastrografin y esperar otras 48 horas para completar tres días",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error crítico: la ventana de 72 horas solo aplica mientras NO aparezcan signos de deterioro o isquemia.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "En la laparotomía liberas una brida única que estrangulaba un segmento de íleon de 18 cm. Al principio luce violáceo pero sin perforación evidente. ¿Qué maniobra haces antes de resecar?",
                        "opciones": [
                            {
                                "t": "Cubrir con compresas tibias húmedas durante 10 a 15 minutos y reevaluar color, peristaltismo y pulso arterial mesentérico",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente. Muchas asas congestivas recuperan vitalidad tras descompresión; solo se resecan segmentos que permanezcan necróticos o no viables.",
                            },
                            {
                                "t": "Resecar de inmediato un metro de intestino sin esperar para asegurar márgenes amplios",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto. La resección excesiva innecesaria expone al paciente a fuga anastomótica y síndrome de intestino corto.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Iniciaste manejo conservador apropiado con Gastrografin, reconociste sin demora la transición hacia estrangulación y evaluaste correctamente la viabilidad intestinal en quirófano.",
                    },
                },
            },
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b3-ulcera-peptica-diverticulitis",
            "titulo": "Enfermedad ulcerosa péptica complicada y diverticulitis inicial",
            "anio": "R1",
            "bloque": 3,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Úlcera péptica perforada y reparación con parche de Graham, hemorragia ulcerosa y clasificación de Forrest, y diverticulitis aguda colónica según clasificación de Hinchey modificada y manejo escalonado.",
            "minutos": 18,
            "preguntaInicial": "En la misma guardia ingresan dos urgencias: un varón de 45 años consumidor crónico de AINEs con dolor epigástrico en puñalada y neumoperitoneo libre, y una mujer de 62 años con dolor en fosa iliaca izquierda, fiebre y absceso pericólico de 5 cm en tomografía. ¿Qué intervención inmediata corresponde a cada uno?",
            "repasoClase": [1, 2, 4, 5, 6],
            "resumen": {
                "intro": "Aunque su incidencia ha disminuido gracias a los inhibidores de la bomba de protones y al tratamiento contra Helicobacter pylori, la enfermedad ulcerosa péptica complicada por perforación o hemorragia sigue provocando mortalidad elevada si el diagnóstico o el control del foco se retrasan. En paralelo, la diverticulitis aguda colónica es una consulta cada vez más frecuente en las guardias de Cirugía General R1. En este tema integrarás el manejo de la úlcera perforada con el clásico parche de epiplón de Graham, los principios de urgencia ante el sangrado ulceroso y la clasificación de Hinchey modificada que dicta cuándo observar, cuándo drenar por vía percutánea y cuándo operar de urgencia en diverticulitis.",
                "secciones": [
                    {
                        "titulo": "Úlcera péptica perforada: presentación, diagnóstico y reanimación inicial",
                        "rotulos": [
                            "Factores de riesgo principales",
                            "Tríada clínica y fases evolutivas",
                            "Imagen con aire libre y laboratorio",
                            "Reanimación e inicio antibiótico",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Anatomía gastroduodenal crítica para localizar complicaciones perforativas y hemorrágicas de la úlcera péptica.",
                        ),
                        "puntos": [
                            "Las dos causas primordiales de enfermedad ulcerosa péptica complicada son la infección por Helicobacter pylori y el consumo crónico de antiinflamatorios no esteroideos (AINEs) o ácido acetilsalicílico; el tabaquismo, el uso concomitante de esteroides, la edad avanzada y el estrés fisiológico grave multiplican el riesgo de perforación, afectando más frecuentemente la cara anterior de la primera porción duodenal.",
                            "La perforación cursa clásicamente en tres etapas: fase química inmediata (primeras dos horas) con dolor epigástrico súbito en puñalada y diaforesis; fase de reacción o aparente mejoría transitoria (2 a 12 horas) por dilución peritoneal que puede engañar al residente inexperto; y fase bacteriana (mayor de 12 horas) con fiebre, íleo, distensión, sepsis y choque.",
                            "A la exploración destaca rigidez involuntaria en tabla y pérdida de la matidez hepática. La radiografía de tórax en bipedestación muestra aire libre subdiafragmático en cerca del 70 a 80 % de los casos; sin embargo, la tomografía computarizada con contraste es el estudio más sensible porque detecta mínimas burbujas de aire libre, líquido supramesocólico y orienta el sitio de perforación.",
                            "Tan pronto sospeches perforación aplica reanimación vigorosa con cristaloides, ayuno estricto, descompresión con sonda nasogástrica, inhibidor de la bomba de protones intravenoso en dosis alta y antibióticos de amplio espectro en la primera hora —cubriendo gramnegativos, anaerobios y considerando antifúngico en pacientes críticos o con peritonitis grave o nosocomial según WSES 2020.",
                        ],
                    },
                    {
                        "titulo": "Reparación quirúrgica de la úlcera perforada: parche de Graham",
                        "rotulos": [
                            "Principio de cierre sin tensión",
                            "Pasos del parche de epiplón (Graham)",
                            "Úlcera gástrica y biopsia obligatoria",
                            "Manejo posterior y erradicación",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-ulcera-hinchey",
                            "Algoritmo quirúrgico de úlcera perforada (parche de Graham), sangrado ulceroso y clasificación de Hinchey.",
                        ),
                        "puntos": [
                            "En la mayoría de las perforaciones duodenales o gástricas benignas menores de 2 cm, las guías WSES 2020 recomiendan el cierre primario reforzado con parche de epiplón o la reparación con parche de epiplón vascularizado (técnica de Graham o Cellan-Jones), ya sea por laparoscopía en pacientes estables con equipo capacitado o por laparotomía media en choque séptico.",
                            "La técnica clásica de Graham consiste en colocar puntos separados de sutura absorbible o no absorbible a través de los bordes sanos de la perforación sin anudarlos de manera isquémica ni a tensión excesiva; luego se interpone un colgajo viable de epiplón mayor sobre el defecto y se anudan suavemente los hilos encima del parche, seguido de lavado peritoneal cuidadoso.",
                            "Una diferencia vital entre úlcera duodenal y úlcera gástrica perforada es el riesgo oncológico: las úlceras duodenales casi siempre son benignas, mientras que toda úlcera gástrica perforada obliga a tomar biopsias de los bordes durante la cirugía (o escisión en cuña según factibilidad) y repetir endoscopía con biopsias a las 6 a 8 semanas para descartar cáncer gástrico.",
                            "Después de la cirugía mantén inhibidor de la bomba de protones durante 6 a 8 semanas, suspende definitivamente AINEs y tabaco si es posible, e investiga e indica erradicación formal de Helicobacter pylori. Los procedimientos reductores de ácido como vagotomía o antrectomía se reservan hoy casi exclusivamente para escenarios excepcionales refractarios o perforaciones gigantes no cerrables.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparoscopía por peritonitis se identifica una perforación de 8 mm en la curvatura menor gástrica anterior. ¿Qué paso adicional indispensable debes ejecutar además del cierre con parche de Graham que normalmente no se exige en el duodeno?",
                            "respuesta": "Tomar biopsias múltiples de los bordes de la úlcera gástrica durante el procedimiento para descartar malignidad (adenocarcinoma gástrico perforado) y programar endoscopía de control con nuevas biopsias a las 6–8 semanas tras completar tratamiento con IBP.",
                        },
                    },
                    {
                        "titulo": "Sangrado ulceroso péptico: reanimación, Forrest y escalada quirúrgica",
                        "rotulos": [
                            "Umbral transfusional e IBP IV",
                            "Clasificación de Forrest y endoscopía",
                            "Úlcera duodenal posterior y arteria",
                            "Embolización y cirugía de salvamento",
                        ],
                        "puntos": [
                            "La hemorragia digestiva alta por úlcera péptica comparte las bases de reanimación ya vistas en urgencias: dos accesos gruesos, cristaloides, umbral transfusional restrictivo con hemoglobina menor de 7 g/dL (menor de 8 g/dL en cardiopatía isquémica activa), inhibidor de la bomba de protones intravenoso en dosis altas y eritromicina 250 mg IV previa a la endoscopía para vaciar sangre. Revisa además desde el ingreso el uso de anticoagulantes o antiagregantes para activar oportunamente su reversión farmacológica cuando exista choque o sangrado activo mayor.",
                            "La endoscopía digestiva alta dentro de las primeras 24 horas estratifica el riesgo de resangrado con la clasificación de Forrest: las lesiones Ia (chorro arterial), Ib (babeante) y IIa (vaso visible no sangrante) exigen terapia endoscópica dual —adrenalina más hemoclips o método térmico—. En cambio, Forrest IIc y III se tratan médicamente sin hemostasia local. En el escenario intermedio Forrest IIb (coágulo adherido) se intenta irrigación dirigida para evaluar y tratar una lesión de alto riesgo subyacente.",
                            "Recuerda la relación anatómica de mayor peligro quirúrgico: las úlceras perforadas suelen ubicarse en la pared anterior del duodeno, mientras que las úlceras sangrantes más graves suelen localizarse en la pared posterior de la primera porción duodenal, donde erosionan la arteria gastroduodenal causando hemorragia arterial masiva difícil de controlar.",
                            "Si el sangrado recurre tras un primer intento endoscópico se intenta generalmente una segunda endoscopía; si fracasa o existe choque refractario, las guías actuales prefieren la embolización arterial transcatéter selectiva cuando está disponible. La cirugía de salvamento —duodenotomía longitudinal y sutura hemostática en tres puntos de la arteria gastroduodenal o resección gástrica— queda reservada para falla o ausencia de radiología intervencionista.",
                        ],
                    },
                    {
                        "titulo": "Diverticulitis aguda: fisiopatología, clínica y confirmación por tomografía",
                        "rotulos": [
                            "Divertículos falsos y predominio izquierdo",
                            "Presentación clínica típica y alarma",
                            "Confirmación por TC contrastada",
                            "Antibiótico selectivo en no complicada",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Comparación de urgencias digestivas altas (úlcera complicada) frente a patología colónica aguda en la guardia.",
                        ),
                        "puntos": [
                            "En occidente, los divertículos colónicos son mayoritariamente falsos o por pulsión —protrusiones de mucosa y submucosa a través de los puntos débiles donde los vasos rectos penetran la muscular— y predominan en el colon sigmoides. La obstrucción e inflamación del cuello diverticular origina microperforación contenida que evoluciona desde flemón pericólico hasta absceso o peritonitis libre.",
                            "La diverticulitis aguda del lado izquierdo se manifiesta con dolor constante en fosa iliaca izquierda, febrícula o fiebre, cambios del hábito intestinal y ocasionalmente disuria por irritación vesical contigua. Ante neumaturia o fecaluria debes sospechar fístula colovesical, la complicación fistulosa más frecuente de la enfermedad diverticular.",
                            "La tomografía computarizada abdominopélvica con contraste intravenoso es el estándar diagnóstico de oro con sensibilidad mayor del 95 %: muestra engrosamiento mural segmentario, divertículos inflamados, estriación de la grasa pericólica, burbujas de aire extraluminal, colecciones abscedadas o líquido libre. Evita siempre realizar colonoscopía durante la fase aguda por riesgo elevado de perforación.",
                            "Tanto ASCRS 2020 como WSES 2020 respaldan un enfoque más conservador en la diverticulitis aguda no complicada en pacientes inmunocompetentes sin sepsis ni comorbilidades graves: hidratación, dieta líquida progresiva y analgesia bastan frecuentemente sin necesidad rutinaria de antibióticos, reservándolos para pacientes inmunosuprimidos, embarazadas, fiebre persistente, leucocitosis elevada o PCR muy alta.",
                        ],
                    },
                    {
                        "titulo": "Clasificación de Hinchey modificada y algoritmo inicial por estadio",
                        "rotulos": [
                            "Estadios 0 e Ia: flemón confinado",
                            "Estadios Ib y II: abscesos y drenaje",
                            "Estadio III: peritonitis purulenta",
                            "Estadio IV: peritonitis fecaloidea",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b3-svg-ulcera-hinchey",
                            "Resumen visual de los estadios de Hinchey modificada (0 a IV) y decisión terapéutica inmediata.",
                        ),
                        "puntos": [
                            "La clasificación de Hinchey modificada ordena la diverticulitis aguda según hallazgos tomográficos y quirúrgicos. El Estadio 0 representa diverticulitis clínica leve con mínimo engrosamiento mural; el Estadio Ia corresponde a inflamación pericólica confinada o flemón sin absceso. Ambos suelen manejarse ambulatoriamente u hospitalariamente de forma conservadora con excelente pronóstico.",
                            "El Estadio Ib incluye un absceso pericólico pequeño o confinado (clásicamente menor o igual a 4 cm en muchos protocolos, aunque las colecciones mayores también pueden ser pericólicas) y el Estadio II agrupa abscesos pélvicos, retroperitoneales o distantes. Los abscesos menores de 3 a 4 cm suelen responder a antibióticos intravenosos de amplio espectro, mientras que las colecciones mayores o refractarias de 4 cm o más requieren drenaje percutáneo guiado por tomografía más antibiótico. Esta estrategia evita con frecuencia cirugías de urgencia complejas y permite planear posteriormente un manejo definitivo con menor inflamación.",
                            "El Estadio III define peritonitis purulenta generalizada secundaria a la ruptura de un absceso pericólico o pélvico sin comunicación fecal franca con la luz colónica. Requiere reanimación agresiva, antibióticos IV tempranos y control quirúrgico urgente del foco mediante resección sigmoidea; el lavado laparoscópico solo se reserva a escenarios muy seleccionados con seguimiento estricto. En la mayoría de los hospitales de urgencia la resección segmentaria continúa siendo el estándar más seguro frente al riesgo de sepsis persistente.",
                            "El Estadio IV corresponde a peritonitis fecaloidea difusa por perforación macroscópica abierta del colon hacia la cavidad libre y conlleva la mortalidad más alta. Exige control quirúrgico inmediato: clásicamente resección sigmoidea con colostomía terminal y cierre del muñón rectal (procedimiento de Hartmann), aunque en pacientes hemodinámicamente estables y seleccionados puede considerarse resección con anastomosis primaria e ileostomía derivativa. Antes de entrar a quirófano marca siempre el sitio ideal del posible estoma en la pared abdominal y explica con claridad sus implicaciones al paciente y familiares.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 64 años con dolor en fosa iliaca izquierda, fiebre de 38.6 °C y leucocitos de 17,500/µL tiene una tomografía que demuestra un absceso pélvico bien delimitado de 6 cm en el fondo de saco de Douglas, sin líquido purulento difuso ni aire libre distante. ¿Qué estadio de Hinchey tiene y cuál es su manejo inicial?",
                            "respuesta": "Hinchey II (absceso pélvico o distante). En una paciente hemodinámicamente estable sin peritonitis difusa, el tratamiento de elección es antibioticoterapia IV de amplio espectro más drenaje percutáneo guiado por tomografía (o ultrasonido), evitando una colostomía de emergencia.",
                        },
                    },
                    {
                        "titulo": "Seguimiento colonoscópico, recurrencia y cirugía electiva individualizada",
                        "rotulos": [
                            "Colonoscopía tras resolución (6–8 sem)",
                            "Abandono de la regla de dos episodios",
                            "Prevención con fibra y estilo de vida",
                            "Banderas de alarma al egreso",
                        ],
                        "puntos": [
                            "Tras un episodio de diverticulitis complicada —absceso, perforación, fístula o estenosis— o un primer episodio en pacientes sin colonoscopía reciente de tamizaje, las guías ASCRS y WSES indican realizar una colonoscopía diagnóstica entre las 6 y 8 semanas después de resuelta la inflamación para excluir adenocarcinoma colorrectal oculto que imite un proceso diverticular.",
                            "El paradigma moderno abandonó la antigua regla mecánica de indicar resección sigmoidea electiva únicamente por haber sufrido dos episodios de diverticulitis no complicada. Hoy la decisión quirúrgica se individualiza considerando el impacto en la calidad de vida, síntomas persistentes, episodios frecuentes, estenosis o fístula, antecedente de episodio complicado y presencia de inmunosupresión severa.",
                            "Para disminuir el riesgo de recurrencia se recomienda dieta equilibrada rica en fibra vegetal, hidratación adecuada, actividad física regular, abandono del tabaco y reducción del consumo habitual de AINEs u opioides cuando sea posible. Ya no se prohíbe el consumo de nueces, semillas o palomitas de maíz porque la evidencia epidemiológica descartó que incrementen la incidencia de diverticulitis.",
                            "Todo paciente egresado tras manejo ambulatorio de diverticulitis no complicada debe recibir signos de alarma estrictos por escrito: fiebre persistente mayor de 38.5 °C, empeoramiento progresivo del dolor, vómito que impida hidratarse, distensión importante, escalofríos o deterioro general. Ante cualquiera de ellos debe regresar de inmediato a urgencias para reevaluación y nueva imagen.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación de Hinchey modificada en diverticulitis aguda",
                    "columnas": [
                        "Estadio",
                        "Hallazgo tomográfico / operatorio",
                        "Manejo inicial estándar",
                        "Seguimiento clave",
                    ],
                    "filas": [
                        [
                            "0 / Ia",
                            "Inflamación pericólica o flemón confinado",
                            "Dieta líquida, analgesia; antibiótico selectivo",
                            "Reevaluación clínica y signos alarma",
                        ],
                        [
                            "Ib",
                            "Absceso pericólico <=4 cm o confinado",
                            "Antibiótico IV; drenaje si >=4 cm o no mejora",
                            "Colonoscopía en 6–8 semanas",
                        ],
                        [
                            "II",
                            "Absceso pélvico, distante o retroperitoneal",
                            "Antibiótico IV + drenaje percutáneo guiado",
                            "Colonoscopía en 6–8 sem y valorar electiva",
                        ],
                        [
                            "III",
                            "Peritonitis purulenta generalizada",
                            "Cirugía urgente (resección; Hartmann o selectiva)",
                            "Control séptico UCI y seguimiento estoma",
                        ],
                        [
                            "IV",
                            "Peritonitis fecaloidea difusa",
                            "Laparotomía inmediata (Hartmann estándar)",
                            "Estabilización crítica y nutrición",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Omitir biopsias de los bordes en una úlcera gástrica perforada: riesgo de dejar sin diagnóstico un adenocarcinoma gástrico.",
                    "Realizar colonoscopía durante un episodio de diverticulitis aguda: puede convertir una microperforación contenida en perforación libre.",
                    "Confiar en la fase de aparente alivio transitorio (2–12 h) tras perforación ulcerosa y dar de alta sin descartar neumoperitoneo.",
                    "Retrasar la cirugía urgente en peritonitis fecaloidea Hinchey IV intentando manejo conservador con antibióticos.",
                ],
                "perlas": [
                    "Las úlceras perforadas suelen asentarse en la cara anterior duodenal; las sangrantes graves en la cara posterior erosionando la arteria gastroduodenal.",
                    "El parche de epiplón de Graham se asegura sobre puntos sueltos sin tensión excesiva para evitar isquemia del borde ulceroso.",
                    "En una úlcera gástrica perforada es obligatorio tomar biopsias de los bordes y confirmar cicatrización endoscópica a las 6–8 semanas.",
                    "En Forrest Ia, Ib y IIa la monoterapia con adrenalina es insuficiente: aplica siempre terapia dual (adrenalina + clip o método térmico).",
                    "Un absceso diverticular >=4 cm estable (Hinchey Ib/II) se maneja primero con antibiótico IV y drenaje percutáneo, no con colostomía inmediata.",
                    "La colonoscopía de seguimiento tras diverticulitis complicada se difiere de 6 a 8 semanas hasta que ceda la inflamación aguda.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al cierre del bloque de Abdomen Agudo de Cirugía General R1 integrando dos patologías perforativas y hemorrágicas clásicas: la enfermedad ulcerosa péptica complicada y la diverticulitis aguda inicial. Dominarás el parche de Graham, la lógica frente al sangrado ulceroso y la clasificación de Hinchey modificada.",
                "puentes": [
                    "Empecemos por la úlcera péptica perforada, sus tres fases clínicas engañadoras y la reanimación temprana con IBP y antibióticos.",
                    "Entremos al paso técnico esencial: cómo ejecutar un parche de epiplón de Graham sin tensión y por qué toda úlcera gástrica exige biopsia.",
                    "Revisemos ahora el sangrado ulceroso, recordando el contraste anatómico con la arteria gastroduodenal y la clasificación de Forrest.",
                    "Cambiemos al colon izquierdo para comprender la fisiopatología diverticular, la confirmación por tomografía y el uso selectivo de antibióticos.",
                    "Ordenemos la conducta terapéutica exacta usando la clasificación de Hinchey modificada desde el estadio cero hasta la peritonitis fecaloidea.",
                    "Cerremos con el seguimiento colonoscópico a las seis a ocho semanas y las indicaciones modernas e individualizadas de cirugía electiva.",
                ],
                "cierre": "Consolida estas tres imágenes mentales en tu práctica: Graham sin tensión más biopsia si es gástrica, terapia dual o embolización en la úlcera posterior sangrante, y Hinchey como brújula absoluta para decidir entre antibiótico, drenaje percutáneo o Hartmann urgente.",
            },
            "guias": [
                {
                    "nombre": "Perforated and Bleeding Peptic Ulcer: WSES Guidelines (Tarasconi et al.)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/31911652/",
                },
                {
                    "nombre": "ASCRS Clinical Practice Guidelines for the Treatment of Left-Sided Colonic Diverticulitis (Hall et al.)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32443003/",
                },
                {
                    "nombre": "2020 Update of the WSES Guidelines for the Management of Acute Colonic Diverticulitis (Sartelli et al.)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32381121/",
                },
                {
                    "nombre": "ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding (Laine et al.)",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/33929377/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué pared del duodeno suele afectarse en una úlcera perforada frente a una úlcera con sangrado arterial masivo?",
                    "La perforada suele ser anterior; la sangrante masiva suele ser posterior por erosión de la arteria gastroduodenal.",
                ),
                card(
                    "¿Qué caracteriza la fase de aparente mejoría (2 a 12 horas) de una úlcera péptica perforada?",
                    "El líquido peritoneal diluye el ácido y reduce transitoriamente el dolor intenso, lo cual puede enmascarar el avance hacia peritonitis bacteriana y sepsis.",
                ),
                card(
                    "¿En qué consiste quirúrgicamente el parche de Graham en una úlcera péptica perforada?",
                    "Interponer un colgajo vascularizado de epiplón mayor sobre la perforación, asegurado con puntos separados anudados suavemente sin tensión ni isquemia.",
                ),
                card(
                    "¿Qué procedimiento adicional es obligatorio al reparar una úlcera gástrica perforada pero no en la duodenal?",
                    "Tomar biopsias de los bordes (y repetir endoscopía con biopsias a las 6–8 semanas) para descartar adenocarcinoma gástrico perforado.",
                ),
                card(
                    "¿Cuál es la terapia endoscópica indicada ante una úlcera péptica Forrest Ia, Ib o IIa?",
                    "Hemostasia endoscópica dual (inyección de adrenalina combinada con hemoclips o método térmico) más IBP en dosis altas por 72 horas.",
                ),
                card(
                    "Si una úlcera duodenal sangrante fracasa a endoscopía repetida, ¿qué alternativa suele preferirse antes de la cirugía?",
                    "Embolización arterial transcatéter selectiva (radiología intervencionista) cuando el centro dispone del recurso.",
                ),
                card(
                    "¿Qué capas anatómicas forman los divertículos colónicos adquiridos de tipo falso en occidente?",
                    "Herniación de la mucosa y submucosa a través de defectos de la capa muscular por donde penetran los vasos rectos.",
                ),
                card(
                    "¿Qué síntoma sugiere una fístula colovesical como complicación de la enfermedad diverticular?",
                    "Neumaturia o fecaluria acompañadas de infecciones urinarias recurrentes.",
                ),
                card(
                    "¿Qué define a los estadios Hinchey Ia y Ib en la diverticulitis aguda modificada?",
                    "Ia: inflamación pericólica confinada o flemón sin absceso; Ib: absceso pericólico confinado.",
                ),
                card(
                    "¿Cuál es el manejo de elección para un absceso diverticular Hinchey Ib/II estable mayor o igual a 4 cm?",
                    "Antibioticoterapia intravenosa de amplio espectro y drenaje percutáneo guiado por tomografía o ultrasonido.",
                ),
                card(
                    "¿Qué diferencia a Hinchey III de Hinchey IV en la diverticulitis aguda perforada?",
                    "Hinchey III es peritonitis purulenta generalizada; Hinchey IV es peritonitis fecaloidea difusa con comunicación luminal abierta y mayor mortalidad.",
                ),
                card(
                    "¿En qué momento se realiza la colonoscopía de seguimiento tras un episodio de diverticulitis aguda complicada?",
                    "Entre las 6 y 8 semanas después de resuelta la inflamación aguda; está contraindicada en fase aguda por riesgo de perforación.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 48 años con consumo diario de naproxeno acude con dolor epigástrico súbito en puñalada, abdomen en tabla y pérdida de la matidez hepática. La radiografía de tórax muestra neumoperitoneo libre. ¿Cuál es la reparación quirúrgica estándar más segura para una perforación duodenal anterior benigna de 7 mm?",
                    [
                        "Cierre primario/parche de epiplón mayor (Graham) sin tensión con lavado peritoneal",
                        "Gastrectomía total con reconstrucción en Y de Roux de rutina",
                        "Manejo exclusivo con sucralfato oral y egreso hospitalario",
                        "Colocación de banda elástica endoscópica sin cirugía",
                    ],
                    0,
                    "Según las guías WSES 2020, las perforaciones pequeñas (<2 cm) benignas se resuelven de forma segura con parche de epiplón (Graham) y lavado peritoneal cuidadoso.",
                ),
                preg(
                    "Durante la reparación de una úlcera perforada en el antro gástrico, ¿qué acción es fundamental para la seguridad oncológica del paciente?",
                    [
                        "Evitar tocar los bordes y omitir endoscopía futura",
                        "Tomar biopsias de los bordes durante la cirugía y repetir endoscopía a las 6–8 semanas",
                        "Administrar solamente antiácidos líquidos sin buscar H. pylori",
                        "Indicar quimioterapia empírica antes de tener patología",
                    ],
                    1,
                    "Toda úlcera gástrica perforada debe biopsiarse para descartar carcinoma gástrico oculto y confirmarse su cicatrización endoscópica tras tratamiento con IBP.",
                ),
                preg(
                    "Un paciente con hematemesis severa tiene una úlcera en la pared posterior de la primera porción duodenal con sangrado arterial en chorro que falla a dos intentos endoscópicos. ¿Qué vaso sanguíneo es casi siempre el responsable?",
                    [
                        "Arteria mesentérica inferior",
                        "Arteria gastroduodenal",
                        "Arteria cólica derecha",
                        "Arteria esplénica distal",
                    ],
                    1,
                    "Las úlceras de la pared posterior del bulbo duodenal erosionan con frecuencia la arteria gastroduodenal, generando hemorragias arteriales masivas.",
                ),
                preg(
                    "Una mujer de 55 años inmunocompetente acude con dolor en fosa iliaca izquierda, febrícula leve y sin vómito. La TC contrastada confirma diverticulitis aguda sigmoidea Hinchey Ia sin absceso ni aire libre distante. Según ASCRS 2020 y WSES 2020, ¿cuál es la conducta correcta?",
                    [
                        "Hospitalización obligatoria con colostomía de Hartmann urgente",
                        "Manejo conservador (analgesia, dieta líquida y antibióticos selectivos solo si hay factores de riesgo)",
                        "Colonoscopía diagnóstica de urgencia al día siguiente",
                        "Resección sigmoidea laparoscópica programada para esa misma noche",
                    ],
                    1,
                    "En diverticulitis aguda no complicada (Hinchey Ia) en pacientes inmunocompetentes y estables, los antibióticos pueden usarse selectivamente y la cirugía urgente no está indicada.",
                ),
                preg(
                    "Un paciente de 68 años presenta una diverticulitis aguda complicada con un absceso pélvico de 5.5 cm en la tomografía, sin signos de peritonitis difusa y hemodinámicamente estable. ¿Qué estadio de Hinchey presenta y cómo se trata inicialmente?",
                    [
                        "Hinchey IV; laparotomía inmediata",
                        "Hinchey Ia; dieta blanda y egreso sin drenaje",
                        "Hinchey II; antibióticos IV de amplio espectro más drenaje percutáneo guiado",
                        "Hinchey III; colonoscopía terapéutica de urgencia",
                    ],
                    2,
                    "Los abscesos pélvicos o distantes corresponden a Hinchey II; si son >=4 cm y el paciente está estable, el drenaje percutáneo guiado más antibióticos IV es la primera línea.",
                ),
                preg(
                    "Un hombre de 70 años ingresa séptico con PA 78/50 mmHg y abdomen en tabla. En la laparotomía exploradora se confirma peritonitis fecaloidea difusa por perforación macroscópica de sigmoides. ¿Qué estadio de Hinchey es y qué cirugía es el estándar en un paciente inestable?",
                    [
                        "Hinchey Ib; drenaje simple con sonda fina",
                        "Hinchey III; lavado peritoneal exclusivamente",
                        "Hinchey IV; resección sigmoidea con colostomía terminal (procedimiento de Hartmann)",
                        "Hinchey 0; cierre de pared sin resección",
                    ],
                    2,
                    "La peritonitis fecaloidea corresponde a Hinchey IV; en inestabilidad hemodinámica o contaminación severa el procedimiento de Hartmann sigue siendo la opción más segura.",
                ),
                preg(
                    "¿Cuál de los siguientes estudios está contraindicado durante la fase aguda de una diverticulitis sigmoidea?",
                    [
                        "Tomografía computarizada abdominopélvica con contraste",
                        "Biometría hemática y proteína C reactiva",
                        "Colonoscopía óptica con insuflación",
                        "Cultivos sanguíneos en caso de fiebre y sepsis",
                    ],
                    2,
                    "La insuflación durante la colonoscopía aguda puede romper una perforación contenida y desencadenar peritonitis fecaloidea libre; debe diferirse 6–8 semanas.",
                ),
                preg(
                    "Respecto a la cirugía electiva tras diverticulitis aguda, ¿qué recomendación actual establecen las guías ASCRS 2020?",
                    [
                        "Operar automáticamente a todo paciente tras exactamente dos episodios leves",
                        "Individualizar la decisión según calidad de vida, frecuencia, complicaciones, síntomas persistentes e inmunosupresión",
                        "Prohibir estrictamente las nueces, semillas y palomitas de maíz de por vida",
                        "No ofrecer cirugía nunca en presencia de fístula colovesical",
                    ],
                    1,
                    "Las guías ASCRS 2020 eliminaron la regla rígida del número de episodios y recomiendan individualizar la colectomía electiva según carga sintomática y factores de riesgo.",
                ),
            ],
            "caso": {
                "titulo": "Dos urgencias en guardia: epigastrio en tabla y fosa iliaca izquierda",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 49 años con uso crónico de ketorolaco por lumbalgia ingresa por dolor epigástrico súbito de 4 horas, sudoración fría y abdomen en tabla. PA 102/66 mmHg, FC 112 lpm, T 37.8 °C. La TC muestra neumoperitoneo libre y líquido supramesocólico sin masa tumoral. ¿Cuál es tu paquete inicial correcto?",
                        "opciones": [
                            {
                                "t": "Reanimación con cristaloides, ayuno, SNG, IBP IV en dosis alta, antibióticos IV de amplio espectro en la primera hora y pase a cirugía para parche de Graham",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Perfecto. Este es el estándar WSES 2020 ante una úlcera péptica perforada con peritonitis difusa.",
                            },
                            {
                                "t": "Solicitar endoscopía digestiva alta inmediata con insuflación de aire para medir la úlcera",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Contraindicado. Insuflar aire en una perforación libre empeora el neumoperitoneo a tensión y la contaminación peritoneal.",
                            },
                            {
                                "t": "Dar omeprazol oral y observar 24 horas porque la presión arterial aún es mayor de 100 mmHg",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: la peritonitis difusa con neumoperitoneo exige control quirúrgico urgente del foco.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano se identifica una perforación anterior duodenal de 6 mm y se repara con parche vascularizado de epiplón (Graham) más lavado peritoneal. Una semana después, ya en seguimiento, ¿qué intervenciones médicas son indispensables para evitar recurrencia?",
                        "opciones": [
                            {
                                "t": "Mantener IBP 6–8 semanas, suspender definitivamente AINEs/tabaco y probar y erradicar Helicobacter pylori",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente. Corregir la causa de fondo (AINEs y H. pylori) reduce drásticamente el riesgo de una nueva perforación o hemorragia.",
                            },
                            {
                                "t": "Suspender el IBP al alta y reiniciar ketorolaco para su lumbalgia crónica",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Inaceptable: reexponer a AINEs sin erradicar H. pylori ni completar IBP conlleva altísimo riesgo de recurrencia.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "En la misma semana revisas en piso a un varón de 63 años con diverticulitis sigmoidea complicada Hinchey Ib/II (absceso pélvico de 5 cm) que respondió muy bien a antibióticos IV y drenaje percutáneo. ¿Cuál es la indicación obligatoria al egreso?",
                        "opciones": [
                            {
                                "t": "Programar colonoscopía diagnóstica en 6 a 8 semanas para descartar cáncer colorrectal oculto",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Correcto. La colonoscopía diferida una vez resuelta la inflamación aguda es un estándar de seguridad tras diverticulitis complicada.",
                            },
                            {
                                "t": "Realizar colonoscopía esta misma mañana antes de retirarle el catéter de drenaje",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Contraindicado durante la fase inflamatoria aguda por alto riesgo de perforación colónica.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Resolviste con seguridad tanto la úlcera duodenal perforada con parche de Graham y prevención de recurrencia como la diverticulitis complicada Hinchey II con drenaje percutáneo y colonoscopía diferida.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(3, build_lessons(), anio="R1")
