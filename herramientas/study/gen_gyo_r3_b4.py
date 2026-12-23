"""Generador de Ginecología y Obstetricia R3 Bloque 4: Cirugía Uroginecológica y Reconstructiva del Piso Pélvico.
Produce apps/study/galeria/gyo-r3-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r3-b4-svg-cirugia-iue-tvt-tot",
        "Cirugía de incontinencia urinaria de esfuerzo",
        "Evaluación preoperatoria · TVT retropúbica vs TOT · Alternativas sin malla · Cistoscopía",
        [
            (
                "PREOPERATORIO",
                "Paciente índice frente a no índice",
                "Confirmar IUE objetiva, EGO y residuo posmiccional. Urodinamia no obligatoria en índice; sí en falla previa, urgencia severa o prolapso oculto.",
            ),
            (
                "TVT RETROPUB.",
                "Espacio de Retzius y déficit esfinteriano",
                "Mayor eficacia en deficiencia esfinteriana intrínseca. Riesgo de perforación vesical (3–5 %), hematoma y retención; exige cistoscopía con lente de 70°.",
            ),
            (
                "TOT OBTURATR.",
                "Agujero obturatriz y menor lesión vesical",
                "Evita Retzius y reduce perforación vesical y hematoma mayor. Riesgo de dolor inguinal neuropático y menor durabilidad en deficiencia esfinteriana.",
            ),
            (
                "SIN MALLA",
                "Pubovaginal, Burch y agentes de volumen",
                "Cabestrillo fascial autólogo o Burch si rechaza malla o hubo complicación. Agentes abultantes uretrales ofrecen mínima invasión y menor permanencia.",
            ),
        ],
        nota="La cistoscopía intraoperatoria con verificación de chorros ureterales bilaterales es obligatoria en vía retropúbica, Burch y cabestrillo fascial.",
    )
    write_clinical_svg(
        "gyo-r3-b4-svg-reparacion-prolapso",
        "Reparación quirúrgica del prolapso pélvico",
        "Niveles de DeLancey · Uterosacros vs sacroespinoso · Colporrafia · Colpocleisis",
        [
            (
                "NIVEL I APICAL",
                "Regla de oro reconstructiva",
                "La histerectomía aislada no corrige el prolapso apical. Toda reparación de cúpula o útero exige suspensión de nivel I (OPTIMAL: eficacia similar).",
            ),
            (
                "UTEROSACROS",
                "Suspensión intraperitoneal y uréter",
                "Fijación medial a lateral sobre ligamentos uterosacros altos. Riesgo de acodamiento ureteral: cistoscopía universal obligatoria tras apretar suturas.",
            ),
            (
                "SACROESPINOSO",
                "Dos cm mediales a la espina ciática",
                "Abordaje extraperitoneal unilateral derecho. Suturar 2 cm medial a la espina protege el paquete pudendo y vasos glúteos; vigilar dolor glúteo agudo.",
            ),
            (
                "COLPOCLEISIS",
                "Obliteración de altísima durabilidad",
                "Le Fort (exige biopsia endometrial y citología previas) o total pos-histerectomía. Curación >90 % en pacientes que renuncian al coito vaginal.",
            ),
        ],
        nota="Los kits comerciales de malla transvaginal para prolapso anterior o apical fueron retirados por la FDA (2019); priorizar tejido nativo.",
    )
    write_clinical_svg(
        "gyo-r3-b4-svg-sacrocolpopexia",
        "Sacrocolpopexia laparoscópica y abierta",
        "Promontorio sacro · Vena ilíaca común izq. · Malla en Y tipo 1 · Complicaciones y CARE",
        [
            (
                "ZONA SEGURA",
                "Ligamento longitudinal anterior en S1",
                "Disecar medial al uréter derecho y lateral al sigmoide. Proteger vena ilíaca común izquierda, arteria sacra media y plexo hipogástrico superior.",
            ),
            (
                "MALLA EN Y",
                "Polipropileno macroporo sin tensión",
                "Poros >75 µm, fijación parcial sin perforar mucosa vaginal con suturas reabsorbibles lentas. Evitar sobrecorrección y peritonizar sobre la malla.",
            ),
            (
                "HISTERECTOMIA",
                "Supracervical y morcelación contenida",
                "Conservar el cuello reduce exposición de malla frente a histerectomía total. Excluir malignidad previa y extraer espécimen en bolsa contenida.",
            ),
            (
                "COMPLICACIONES",
                "Exposición, espondilodiscitis y CARE",
                "Dolor lumbar progresivo y elevación de proteína C reactiva obligan a RM por espondilodiscitis. A 7 años (CARE), Burch profiláctico reduce IUE.",
            ),
        ],
        nota="Ante hemorragia del plexo venoso presacro o vena ilíaca común izquierda, aplica presión directa sostenida; evita cauterio o clips a ciegas.",
    )
    write_clinical_svg(
        "gyo-r3-b4-svg-fistulas-latzko",
        "Fístulas genitourinarias y rectovaginales",
        "Prueba de doble colorante · Latzko vs O'Conor · Colgajo de Martius · Fístula rectovaginal",
        [
            (
                "DIAGNOSTICO",
                "Doble colorante y urotomografía",
                "Azul de metileno vesical más fenazopiridina oral distingue vesicovaginal (azul) de ureterovaginal (naranja). Descartar lesión ureteral concomitante.",
            ),
            (
                "MOMENTO Y LEY",
                "Cierre sin tensión y sin superposición",
                "Esperar 8–12 semanas posquirúrgicas (6–12 meses posradiación). Drenaje vesical continuo 10–21 días, capas perpendiculares e interposición vascular.",
            ),
            (
                "LATZKO O'CONOR",
                "Vaginal frente a abdominal con epiplón",
                "Latzko desepiteliza en anillos la mucosa vaginal sin entrar a vejiga (curación >90 %). O'Conor si requiere reimplante ureteral o cúpula inaccesible.",
            ),
            (
                "MARTIUS Y FRV",
                "Colgajo adiposo y esfínter anal",
                "Martius bulbocavernoso refuerza casos recurrentes o irradiados. En fístula rectovaginal evaluar esfínter; evitar fistulotomía simple destructiva.",
            ),
        ],
        nota="Tras reparar una fístula obstétrica o rectovaginal compleja, todo embarazo futuro debe finalizar mediante cesárea programada (FIGO/OMS).",
    )
    write_clinical_svg(
        "gyo-r3-b4-svg-disfuncion-vh-dolor",
        "Disfunción miccional, vejiga hiperactiva y dolor",
        "Prueba de vaciamiento · AUA/SUFU 2024 · ROSETTA · Cistitis intersticial y dolor crónico",
        [
            (
                "RETENCION POS",
                "Prueba de llenado y liberación precoz",
                "Falla si residuo >=150 mL. En obstrucción por cinta, el aflojamiento en los primeros 7–14 días preserva continencia antes de la fibrosis definitiva.",
            ),
            (
                "VH REFRACTARIA",
                "Menú compartido AUA/SUFU 2024",
                "Sin escalera rígida. Descartar infección, malla o retención. Ofrecer toxina botulínica, estimulación tibial o neuromodulación sacra en foramen S3.",
            ),
            (
                "TOXINA VS SNM",
                "Dosis clínica 100 U y estudio ROSETTA",
                "En VH idiopática usar 100 U (no 200 U); exige capacidad de autocateterismo (5–10 % retención). ROSETTA mostró leve ventaja en 200 U con más ITU.",
            ),
            (
                "DOLOR CRONICO",
                "Lesiones de Hunner y miofascial",
                "En cistitis intersticial (AUA 2022) cistoscopía temprana busca lesiones de Hunner. Evitar Kegel en piso hipertónico y vigilar mácula con pentosano.",
            ),
        ],
        nota="La retención crónica y el prolapso grave pueden inducir hidronefrosis bilateral y lesión renal posrenal; monitoriza creatinina y ultrasonido.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b4-cirugia-incontinencia-esfuerzo",
            "numero": 1,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Cirugía de incontinencia urinaria de esfuerzo",
            "subtitulo": "Evaluación preoperatoria índice y no índice, cabestrillos mediouretrales TVT frente a TOT y minicintas, alternativas sin malla (fascia autóloga, Burch, agentes de volumen), cistoscopía obligatoria y consejería sobre malla sintética",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Esquema anatómico quirúrgico de incontinencia urinaria de esfuerzo comparando el trayecto retropúbico (TVT) frente al transobturatriz (TOT), la colposuspensión de Burch al ligamento de Cooper, el cabestrillo pubovaginal autólogo y los puntos clave de cistoscopía con lente de 70 grados",
            "preguntaInicial": "Acude una mujer de 52 años con incontinencia urinaria de esfuerzo persistente tras fisioterapia pélvica, antecedente de uretropexia fallida y residuo posmiccional de 110 mL; ¿qué estudios preoperatorios adicionales exige este perfil no índice, qué ventaja mecánica ofrece la vía retropúbica o autóloga sobre la transobturatriz y qué debes documentar obligatoriamente durante la cistoscopía?",
            "resumen": {
                "intro": "La cirugía de la incontinencia urinaria de esfuerzo (IUE) exige al residente de tercer año dominar la anatomía retropúbica y obturatriz, individualizar el procedimiento según el fenotipo uretral y garantizar una consejería transparente sobre materiales sintéticos y alternativas autólogas. Las guías AUA/SUFU 2023 y NICE NG123 subrayan que el éxito duradero depende tanto de la selección precisa de la paciente como de la prevención intraoperatoria de perforación vesical, lesión vascular y obstrucción uretral, evitando tratamientos estandarizados que ignoren la deficiencia esfinteriana intrínseca, la incontinencia mixta o las cirugías previas.",
                "secciones": [
                    {
                        "titulo": "Evaluación preoperatoria, fenotipo índice y papel selectivo de la urodinamia",
                        "rotulos": [
                            "Definición de paciente índice",
                            "Pruebas básicas indispensables",
                            "Criterios para urodinamia multicanal",
                            "Incontinencia oculta y consentimiento",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b4-svg-cirugia-iue-tvt-tot",
                            "Comparación operativa entre evaluación preoperatoria, cinta retropúbica TVT, vía transobturatriz TOT y alternativas quirúrgicas sin malla sintética.",
                        ),
                        "puntos": [
                            "Según AUA/SUFU 2023, la paciente índice presenta IUE pura o predominante de esfuerzo, prolapso mínimo o ausente, sin cirugía antiincontinencia previa y sin enfermedad neurológica o radiación pélvica. Distinguirla de la paciente no índice (falla previa, prolapso avanzado, residuo elevado, fístula o urgencia severa) evita subestimar riesgos de retención, falla quirúrgica y necesidad de reconstrucción compleja o uso de fascia autóloga.",
                            "La evaluación preoperatoria obligatoria comprende historia dirigida de gravedad e impacto funcional, examen pélvico para cuantificar prolapso y movilidad uretral, examen general de orina o urocultivo para excluir infección, medición de residuo posmiccional y demostración objetiva de escape urinario mediante prueba de esfuerzo con vejiga llena. Si la prueba es negativa en decúbito, se repite en bipedestación antes de indicar cirugía.",
                            "Los estudios urodinámicos multicanal no se requieren de forma rutinaria en la paciente índice no complicada, pues no modifican el desenlace quirúrgico frente a la evaluación clínica rigurosa. Se reservan para pacientes no índice: recurrencia posquirúrgica, incontinencia mixta con urgencia predominante, duda sobre vaciamiento o sospecha de vejiga neurogénica, así como cuando existe sospecha clínica de deficiencia esfinteriana intrínseca grave.",
                            "En candidatas con prolapso sintomático sin escape clínico manifiesto se realiza reducción del prolapso con espéculo o pesario para desenmascarar IUE oculta. La decisión de agregar procedimiento concomitante se toma de forma compartida sopesando menor escape posoperatorio contra mayor riesgo transitorio de retención, infección urinaria o perforación vesical, documentando siempre el consentimiento específico sobre alternativas con y sin malla sintética.",
                        ],
                    },
                    {
                        "titulo": "Cabestrillo mediouretral retropúbico (TVT): anatomía, eficacia y complicaciones",
                        "rotulos": [
                            "Anatomía del espacio de Retzius",
                            "Indicación en deficiencia esfinteriana",
                            "Ascendente frente a descendente",
                            "Complicaciones vasculares y vesicales",
                        ],
                        "puntos": [
                            "La cinta retropúbica (TVT) emplea malla macroporosa monofilamento de polipropileno tipo 1 colocada sin tensión bajo la uretra media, atravesando el espacio de Retzius pegada a la cara posterior de la sínfisis púbica hasta salir por incisiones suprapúbicas. Su vector vertical proporciona sostén suburetral firme en hamaca y restaura el cierre dinámico frente a aumentos súbitos de la presión intraabdominal.",
                            "En pacientes con deficiencia esfinteriana intrínseca (uretra fija o presión de cierre uretral máxima <20 cmH2O y presión de escape en Valsalva <60 cmH2O), la vía retropúbica alcanza mayores tasas de curación subjetiva y objetiva que la transobturatriz, según la revisión Cochrane de Ford y colaboradores. Por ello constituye el cabestrillo sintético preferido en recurrencia pos-TOT o escasa movilidad uretral.",
                            "El paso de agujas puede realizarse de abajo hacia arriba (vaginal a suprapúbico, técnica TVT clásica) o de arriba hacia abajo (suprapúbico a vaginal). La evidencia comparativa favorece el trayecto ascendente vaginal-abdominal porque ofrece tasas significativamente menores de perforación vesical, menor exposición vaginal de malla y mejor sensación táctil al abrazar la cara posterior del hueso púbico con vaciamiento vesical completo.",
                            "Las complicaciones propias incluyen perforación vesical en tres a cinco por ciento de los casos (resuelta retirando y recolocando la aguja más lateralmente, con drenaje vesical corto), hematoma retropúbico, retención urinaria transitoria algo mayor que en TOT y, de manera infrecuente pero letal, lesión de vasos ilíacos externos, epigástricos inferiores o asa intestinal cuando la aguja pierde contacto con el pubis.",
                        ],
                    },
                    {
                        "titulo": "Vía transobturatriz (TOT/TVT-O) y minicintas de incisión única",
                        "rotulos": [
                            "Trayecto anatómico obturatriz",
                            "Ventajas frente a vía retropúbica",
                            "Dolor inguinal y lesión de surcos",
                            "Perfil de las minicintas actuales",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación rigurosa de campo estéril ginecológico con cambio de guantes previo a manipular malla de polipropileno para minimizar riesgo de infección y exposición vaginal.",
                        ),
                        "puntos": [
                            "La técnica transobturatriz dirige la cinta en sentido horizontal a través de los agujeros obturatrices, rodeando el borde posterior de la rama isquiopúbica inferior a la altura del clítoris (fuera hacia dentro en TOT o dentro hacia fuera en TVT-O). Al permanecer bajo el elevador del ano y fuera del espacio de Retzius, proporciona un ángulo suburetral más plano y menor compresión uretral.",
                            "Su ventaja principal radica en tasas drásticamente menores de perforación vesical, hematoma retropúbico, lesión vascular mayor y disfunción miccional obstructiva temprana comparada con la vía retropúbica. Por tal perfil de seguridad resulta atractiva en mujeres con múltiples laparotomías pélvicas previas, cirugía retropúbica previa o alto riesgo hemorrágico que conservan buena movilidad uretral y carecen de deficiencia esfinteriana grave.",
                            "El evento adverso característico es el dolor inguinal o en cara medial del muslo, atribuido a irritación de ramas del nervio obturador o inserción en músculos aductores, con mayor frecuencia en la modalidad dentro hacia fuera. Asimismo, la angulación insuficiente del trocar favorece la perforación de los fondos de saco laterales vaginales; cualquier desgarro inadvertido obliga a reparar la mucosa y recolocar o abortar la cinta.",
                            "Las minicintas de incisión única (SIMS) prescinden de salida cutánea suprapúbica o inguinal, anclándose en la membrana obturatriz mediante arpones internos. Ofrecen menor dolor posoperatorio y recuperación rápida; según AUA/SUFU 2023 pueden incluirse en la consejería compartida tras ensayos de no inferioridad a mediano plazo, advirtiendo claramente que los datos comparativos a muy largo plazo siguen siendo menores que en TVT y TOT.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una TVT retropúbica en una mujer con dos cesáreas previas, al avanzar la aguja izquierda notas resistencia ósea súbita seguida de hipotensión y llenado rápido del campo. ¿Qué sospechas y qué acción inmediata ejecutas?",
                            "respuesta": "Sospecha lesión de vasos ilíacos externos o plexo venoso retropúbico por desviación lateral de la aguja. Retira o protege la guía sin traccionar a ciegas, pide ayuda quirúrgica y anestesia inmediata, aplica compresión retropúbica firme, activa protocolo de transfusión y considera laparotomía exploradora o laparoscopía de control vascular urgente.",
                        },
                    },
                    {
                        "titulo": "Alternativas sin malla: cabestrillo pubovaginal autólogo, Burch y agentes abultantes",
                        "rotulos": [
                            "Cabestrillo de fascia autóloga",
                            "Colposuspensión de Burch",
                            "Agentes de volumen uretral",
                            "Indicaciones de evitación de malla",
                        ],
                        "puntos": [
                            "El cabestrillo pubovaginal autólogo utiliza una banda de fascia de rectos abdominales o fascia lata fijada sobre el cuello vesical y anudada sin tensión encima de la aponeurosis. Aporta excelente eficacia a largo plazo en deficiencia esfinteriana intrínseca, falla de mallas previas, fístula uretral reparada o rechazo informado a material sintético, asumiendo mayor dolor en sitio donador, tiempo operatorio y riesgo de retención urinaria.",
                            "La colposuspensión de Burch (abierta o laparoscópica) suspende la fascia paravaginal periuretral al ligamento iliopectíneo de Cooper mediante dos pares de suturas no absorbibles o de absorción lenta por lado, dejando un puente laxo sin sobrecorregir la uretra. Ofrece durabilidad comprobada sin cuerpo extraño vaginal, pero incrementa la aparición de enterocele o prolapso posterior tardío y exige experiencia laparoscópica o incisión abdominal.",
                            "Los agentes de volumen uretral (como hidrogel de poliacrilamida inyectado bajo control cistoscópico en la submucosa uretral proximal) representan una alternativa ambulatoria mínimamente invasiva. Muestran tasa de eventos adversos excepcionalmente baja, sin necesidad de anestesia general ni retención prolongada, y resultan ideales en ancianas frágiles, mala reserva cardiopulmonar o mujeres que desean posponer cirugía mayor, aunque su durabilidad suele exigir refuerzos.",
                            "Conviene ofrecer explícitamente estas alternativas sin malla a toda paciente candidata a cirugía de IUE, especialmente cuando existen antecedentes de dolor pélvico crónico, dispareunia grave, inmunosupresión, tabaquismo intenso, irradiación pélvica previa o exposición previa de malla. La decisión documentada protege tanto la seguridad anatómica como la autonomía clínica frente a la controversia internacional en torno a los implantes sintéticos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 49 años con antecedente de erosión vesical por cinta transobturatriz retirada hace un año regresa con IUE grave y uretra rígida. ¿Cuál es la mejor opción quirúrgica reconstructiva?",
                            "respuesta": "Cabestrillo pubovaginal autólogo de fascia de rectos (o fascia lata) sin material sintético, previa evaluación urodinámica y cistoscopía de integridad vesical. Ofrece alta eficacia en deficiencia esfinteriana y elimina el riesgo de nueva extrusión o erosión de malla.",
                        },
                    },
                    {
                        "titulo": "Cistoscopía intraoperatoria obligatoria, hemostasia y profilaxis perioperatoria",
                        "rotulos": [
                            "Técnica de cistoscopía con 70°",
                            "Verificación de chorros ureterales",
                            "Manejo inmediato de perforación",
                            "Profilaxis y ajuste farmacológico",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Valoración perioperatoria integral: profilaxis antibiótica oportuna en los 60 minutos previos a la incisión, verificación del estado renal, anticoagulación y lista de seguridad quirúrgica.",
                        ),
                        "puntos": [
                            "La cistoscopía intraoperatoria sistemática con lente de 70 grados tras colocar los trocares o suturas y antes de cortar las fundas es obligatoria en toda TVT retropúbica, Burch y cabestrillo pubovaginal. La vejiga debe distenderse suavemente con 250 a 300 mL de solución para desplegar los pliegues e inspeccionar de forma ordenada trígono, cuello uretral, paredes laterales y cúpula vesical buscando malla o suturas.",
                            "Además de excluir cuerpo extraño intravesical, en Burch y en cabestrillos con disección extensa debe confirmarse la permeabilidad ureteral bilateral observando chorros rítmicos claros. El uso selectivo de fluoresceína sódica intravenosa a baja dosis o dextrosa hipertónica al 10–50 % como medio de distensión facilita visualizar ambos meatos cuando existe duda por edema mucoso o sangrado leve durante el procedimiento.",
                            "Si se detecta perforación vesical por aguja o trocar retropúbico antes de desplegar la malla, se retira inmediatamente la aguja, se verifica ausencia de lesión intestinal y se recoloca más lateral y medial al hueso púbico, confirmando integridad mediante segunda cistoscopía limpia. Posteriormente se mantiene drenaje vesical con sonda Foley durante 24 a 72 horas según el tamaño de la perforación y se vigila hematuria.",
                            "En profilaxis quirúrgica basta una dosis única de cefazolina intravenosa (2 g, o 3 g si peso >=120 kg) dentro de los 60 minutos previos a la incisión, evitando prolongar antibióticos posoperatorios innecesarios. Si se emplean aminoglucósidos como gentamicina por alergia grave, extrema precaución con TFG <30 mL/min; para analgesia posoperatoria evita AINEs en insuficiencia renal o embarazo desde semana 20 y tramadol en lactancia.",
                        ],
                    },
                    {
                        "titulo": "Tensionamiento de la cinta, seguimiento y manejo de complicaciones de malla",
                        "rotulos": [
                            "Técnica de ajuste sin tensión",
                            "Exposición vaginal de la cinta",
                            "Erosión vesical o uretral",
                            "Consejería a largo plazo",
                        ],
                        "puntos": [
                            "El tensionamiento correcto de una cinta mediouretral exige interponer una pinza o tijera roma de Metzenbaum plana entre la malla y la uretra media sin indentarla ni comprimirla antes de retirar las fundas plásticas. Una tensión excesiva condiciona obstrucción uretral, urgencia de novo y retención prolongada, mientras que dejarla excesivamente holgada provoca falla temprana con persistencia de escape al mínimo esfuerzo.",
                            "La exposición vaginal de la cinta (uno a tres por ciento) se manifiesta como sangrado poscoital, flujo fétido, dispareunia de pareja o malla palpable. Exposiciones asintomáticas menores de cinco milímetros pueden responder inicialmente a estrógenos tópicos vaginales; aquellas sintomáticas, persistentes o mayores requieren resección parcial del segmento expuesto con movilización lateral de mucosa y cierre vaginal en dos planos sin tensión.",
                            "La erosión intravesical o intrauretral produce hematuria persistente, infecciones urinarias recurrentes, litiasis adherida a fibras sintéticas y dolor miccional intenso. Ante cualquiera de estos signos se indica cistoscopía inmediata; el manejo definitivo requiere escisión completa del segmento erosionado por vía endoscópica o abierta con reconstrucción en planos de la uretra o vejiga y posible interposición de colgajo adiposo de Martius.",
                            "En la consulta posoperatoria se recomienda reposo pélvico y abstinencia sexual por seis semanas, evitar carga pesada y prevenir estreñimiento para proteger la integración fibroblástica. Se debe documentar la marca, lote y tamaño exacto de cualquier implante en el expediente clínico, diferenciar con claridad las cintas mediouretrales de las mallas transvaginales prohibidas para prolapso y mantener vigilancia ante recurrencia tardía.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa quirúrgica de opciones para incontinencia urinaria de esfuerzo",
                    "columnas": ["Procedimiento", "Eficacia en ISD", "Riesgo vesical/retención", "Complicación distintiva", "Cistoscopía"],
                    "filas": [
                        ["TVT retropúbica", "Alta (estándar sintético)", "Perforación 3–5 % / retención moderada", "Hematoma retropúbico o lesión ilíaca rara", "Obligatoria (70°)"],
                        ["TOT / TVT-O", "Moderada a baja", "Perforación <1 % / retención menor", "Dolor inguinal o surco vaginal lateral", "Selectiva / recomendada"],
                        ["Minicinta (SIMS)", "En evaluación a largo plazo", "Bajo riesgo vesical y menor dolor", "Menor respaldo >3–5 años vs TVT/TOT", "Recomendada"],
                        ["Fascia autóloga", "Muy alta (preferida sin malla)", "Mayor retención y urgencia de novo", "Dolor o hernia en sitio donador fascial", "Obligatoria (70°)"],
                        ["Burch colposuspensión", "Moderada a alta", "Lesión ureteral o retención temporal", "Enterocele o prolapso posterior tardío", "Obligatoria (70°)"],
                        ["Agentes de volumen", "Baja-moderada (refuerzos)", "Mínimo riesgo de retención", "Necesidad frecuente de reinyección", "Guiada por cistoscopía"],
                    ],
                },
                "banderas_rojas": [
                    "Hipotensión súbita, taquicardia o sangrado expansivo en espacio de Retzius tras paso de aguja retropúbica (sospechar lesión de vasos ilíacos externos o plexo venoso).",
                    "Hematuria macroscópica persistente, disuria grave o infecciones urinarias de repetición con antecedente de cinta (descartar erosión vesical o uretral por cistoscopía).",
                    "Dolor abdominal progresivo, fiebre, íleo o datos peritoneales en las primeras 48–72 horas pos-TVT (excluir perforación intestinal oculta en el trayecto ciego).",
                    "Dolor inguinal neuropático incapacitante o imposibilidad para deambular tras TOT/TVT-O (compromiso agudo de ramas obturatrices o hematoma pélvico profundo).",
                    "Fiebre, secreción fétida y dolor vaginal intenso acompañados de malla expuesta infectada (requiere antibioticoterapia dirigida y evaluación de retiro segmentario o completo).",
                ],
                "perlas": [
                    "En una paciente índice no complicada, la urodinamia rutinaria no supera a una evaluación clínica estructurada con prueba de esfuerzo y residuo posmiccional.",
                    "Mantener las agujas de TVT pegadas a la cara posterior del pubis con vejiga vacía reduce de forma drástica la lesión de vejiga y vasos ilíacos.",
                    "En deficiencia esfinteriana intrínseca o falla previa de cinta sintética, prefiere TVT retropúbica o cabestrillo pubovaginal autólogo sobre TOT.",
                    "La revisión con lente de 70 grados permite inspeccionar cuello y paredes anterolaterales; una lente de 0 o 30 grados puede omitir perforaciones.",
                    "Diferencia explícitamente en el consentimiento que las mallas transvaginales retiradas para prolapso no equivalen a las cintas mediouretrales de polipropileno tipo 1.",
                    "Jamás sobrecorrijas la uretra: el sostén debe ser plano y sin tensión para evitar obstrucción crónica e hiperactividad vesical de novo.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al módulo quirúrgico de incontinencia urinaria de esfuerzo; hoy pasamos de la teoría conservadora de R2 a las decisiones de quirófano que definen continencia duradera sin lesiones evitables.",
                "puentes": [
                    "Primero filtramos qué paciente requiere urodinamia antes de empuñar el trocar.",
                    "Definida la indicación, revisemos el trayecto retropúbico de la TVT y sus riesgos mayores.",
                    "Contrastemos ahora la seguridad vesical de la TOT y el lugar real de las minicintas.",
                    "Cuando la malla no es ideal o la paciente la rechaza, dominemos las técnicas autólogas y Burch.",
                    "Ningún paso de aguja termina hasta confirmar integridad vesical y ureteral por cistoscopía.",
                    "Cerramos con el ajuste sin tensión y el abordaje preciso de exposiciones o erosiones.",
                ],
                "cierre": "Regresa al caso inicial: una falla previa con residuo limítrofe exige urodinamia, cistoscopía, consejería sobre fascia autóloga o TVT y revisión completa con lente de 70 grados.",
            },
            "tarjetas": [
                card(1, "¿Qué define a la paciente índice de IUE según AUA/SUFU 2023?", "IUE pura o predominante sin prolapso avanzado, sin cirugía antiincontinencia previa, sin enfermedad neurológica ni antecedente de radiación pélvica."),
                card(2, "¿Cuándo es obligatoria la urodinamia multicanal antes de cirugía de IUE?", "En pacientes no índice: falla quirúrgica previa, urgencia predominante, sospecha de deficiencia esfinteriana grave, residuo elevado o vejiga neurogénica."),
                card(3, "¿Qué valores sugieren deficiencia esfinteriana intrínseca en urodinamia?", "Presión de cierre uretral máxima <20 cmH2O o presión de escape en Valsalva <60 cmH2O, orientando a TVT o cabestrillo pubovaginal autólogo."),
                card(4, "¿Cuál es el trayecto retropúbico correcto del trocar de TVT clásica?", "De abajo hacia arriba (vaginal a suprapúbico), rozando continuamente la cara posterior de la sínfisis púbica con la vejiga completamente vacía."),
                card(5, "¿Qué ventaja principal aporta la vía transobturatriz (TOT) frente a TVT?", "Evita el espacio de Retzius, disminuyendo perforación vesical (<1 %), hematoma retropúbico, lesión vascular mayor y retención temprana."),
                card(6, "¿Cuál es la complicación neuropática distintiva del cabestrillo TOT/TVT-O?", "Dolor inguinal o en cara medial del muslo por irritación de ramas del nervio obturador o paso muscular aductor."),
                card(7, "¿Qué ángulo de lente cistoscópico es indispensable tras colocar una TVT?", "Lente de 70 grados para visualizar cúpula, cuello vesical y paredes anterolaterales, confirmando además chorros ureterales bilaterales."),
                card(8, "¿Qué estructuras une la sutura de la colposuspensión de Burch?", "La fascia paravaginal a la altura de la uretra proximal/cuello vesical con el ligamento iliopectíneo de Cooper, dejando un puente sin tensión."),
                card(9, "¿Qué riesgo tardío de piso pélvico se asocia clásicamente a la técnica de Burch?", "Mayor aparición de enterocele o prolapso del compartimento posterior por la tracción anterior del eje vaginal."),
                card(10, "¿En qué perfil clínico destacan los agentes de volumen uretral como poliacrilamida?", "Pacientes frágiles, con alto riesgo anestésico, deseo de mínima invasión o rechazo a malla, aceptando menor durabilidad y posibles refuerzos."),
                card(11, "¿Cómo se trata una exposición vaginal de cinta sintética pequeña y asintomática?", "Puede iniciarse prueba con estrógenos tópicos vaginales; si es grande, persistente o sintomática requiere excisión parcial y cierre sin tensión."),
                card(12, "¿Qué conducta inmediata corresponde ante perforación vesical detectada durante TVT?", "Retirar la aguja antes de liberar la malla, recolocarla más medial al pubis, repetir cistoscopía limpia y dejar sonda Foley 24 a 72 horas."),
            ],
            "preguntas": [
                preg(1, "Mujer de 48 años, paciente índice con IUE pura, prueba de esfuerzo positiva, EGO normal y residuo de 25 mL. ¿Qué exige AUA/SUFU 2023 antes de programar cabestrillo?", [
                    ("Urodinamia multicanal obligatoria en todos los casos", False, "No es obligatoria en pacientes índice no complicadas."),
                    ("Consejería sobre todas las opciones con y sin malla y consentimiento informado", True, "AUA/SUFU 2023 indica aconsejar todas las vías viables (malla, fascia autóloga, Burch, volumen) sin exigir urodinamia rutinaria."),
                    ("Uretrocistoscopía diagnóstica de consultorio de rutina", False, "Solo se indica si hay hematuria, síntomas irritativos atípicos o cirugía previa."),
                    ("Resonancia magnética de pelvis para medir el esfínter uretral", False, "No forma parte del protocolo preoperatorio estándar en IUE índice."),
                ]),
                preg(2, "¿Cuál es la principal razón anatómica para preferir TVT o cabestrillo fascial autólogo sobre TOT en una paciente con deficiencia esfinteriana intrínseca?", [
                    ("Mayor vector vertical de soporte suburetral con mejores tasas de curación", True, "La orientación retropúbica vertical y el cabestrillo autólogo logran mejor sostén en uretras fijas o con baja presión de cierre."),
                    ("Evitar el riesgo de enterocele posterior posoperatorio", False, "El enterocele se asocia clásicamente a la colposuspensión de Burch."),
                    ("Menor tasa de perforación vesical que la vía transobturatriz", False, "La vía retropúbica tiene mayor riesgo de perforación vesical (3–5 %) que la TOT."),
                    ("Ausencia total de riesgo de dolor o retención urinaria", False, "Ambas tienen mayor riesgo de retención transitoria que TOT."),
                ]),
                preg(3, "En la cistoscopía de control tras una TVT retropúbica identificas el borde brillante de la funda con malla atravesando la pared lateral derecha vesical. ¿Cuál es el paso correcto?", [
                    ("Cortar el extremo intravesical con tijera y continuar", False, "Dejar malla intramural condiciona litiasis, infección y erosión grave."),
                    ("Dejar la cinta intacta y administrar antibiótico por 14 días", False, "Un cuerpo extraño intravesical requiere retiro inmediato."),
                    ("Retirar la aguja, recolocarla más medial pegada al pubis y repetir cistoscopía", True, "La perforación intraoperatoria se resuelve reposicionando el trocar antes de desplegar la cinta y confirmando indemnidad con nueva cistoscopía."),
                    ("Convertir de inmediato a laparotomía con cistorrafia abierta", False, "No es necesario para perforaciones puntiformes por aguja sin lesión visceral extensa."),
                ]),
                preg(4, "Una mujer con dos cesáreas previas se somete a cabestrillo mediouretral por IUE con buena movilidad uretral y desea minimizar riesgo de perforación vesical. ¿Qué vía sintética se alinea mejor con este objetivo?", [
                    ("Colocación de cinta retropúbica de arriba hacia abajo", False, "La vía descendente incluso presenta mayor perforación vesical que la ascendente."),
                    ("Colposuspensión de Burch retropúbica sin cistoscopía", False, "Burch exige cistoscopía y aborda el espacio de Retzius cicatrizal."),
                    ("Cinta retropúbica con tensión máxima para evitar escape", False, "La tensión excesiva provoca obstrucción urinaria severa."),
                    ("Cabestrillo transobturatriz (TOT)", True, "Al evitar el espacio de Retzius reduce marcadamente la perforación vesical y el hematoma retropúbico."),
                ]),
                preg(5, "¿Cuál de las siguientes situaciones favorece elegir un cabestrillo pubovaginal de fascia autóloga sobre una cinta de polipropileno?", [
                    ("IUE recurrente tras erosión previa de malla sintética", True, "La fascia autóloga evita introducir nuevo material sintético y es altamente eficaz en falla previa o deficiencia esfinteriana."),
                    ("Paciente que solicita alta el mismo día con mínima incisión", False, "La fascia autóloga implica mayor morbilidad abdominal y recuperación más lenta."),
                    ("Incontinencia de urgencia pura sin componente de esfuerzo", False, "No es indicación de cabestrillo antiincontinencia."),
                    ("Preferencia por anestesia tópica ambulatoria en consultorio", False, "Ese perfil corresponde mejor a agentes de volumen uretral."),
                ]),
                preg(6, "¿Cuál es la complicación posoperatoria más característica del paso transobturatriz (TOT/TVT-O) en comparación con la vía retropúbica?", [
                    ("Hematoma retropúbico en el espacio de Retzius", False, "Complicación típica del trayecto retropúbico (TVT)."),
                    ("Lesión de la arteria sacra media", False, "Corresponde al promontorio sacro en sacrocolpopexia."),
                    ("Dolor inguinal o en cara medial del muslo", True, "Se produce por irritación de ramas del nervio obturador o paso muscular cercano."),
                    ("Perforación intraperitoneal de sigmoides", False, "Evento extremadamente raro vinculado casi exclusivamente a trayecto retropúbico desviado."),
                ]),
                preg(7, "Respecto a la tensión adecuada al retirar las fundas de una cinta mediouretral, ¿qué maniobra intraoperatoria se recomienda?", [
                    ("Tensar hasta ocluir completamente la luz uretral en uretrocistoscopía", False, "Provocaría retención urinaria obstructiva y urgencia grave."),
                    ("Dejar una tijera o pinza roma plana sin comprimir entre malla y uretra media", True, "Asegura soporte libre de tensión manteniendo la coaptación dinámica sin obstruir el vaciamiento."),
                    ("Anudar la malla directamente al periostio de la sínfisis púbica", False, "Error técnico grave con riesgo de osteítis y obstrucción."),
                    ("Colocar puntos de seda en la mucosa vaginal perforándola", False, "Incrementa infección, erosión y fístula uretrovaginal."),
                ]),
                preg(8, "Paciente de 64 años presenta hematuria microscópica, infecciones urinarias recurrentes y disuria dos años después de una TVT. ¿Qué estudio es prioritario?", [
                    ("Urodinamia de llenado exclusiva", False, "No detecta cuerpos extraños ni erosión de malla en vejiga."),
                    ("Indicar estrógeno tópico por tres meses y no revalorar", False, "Ante hematuria e infecciones recurrentes nunca debe diferirse la cistoscopía."),
                    ("Iniciar antibioticoterapia supresora empírica indefinida", False, "Retrasa el diagnóstico de erosión sintética y favorece sepsis o daño renal."),
                    ("Cistoscopía diagnóstica", True, "Es indispensable para descartar erosión intravesical o uretral de malla con litiasis incrustada."),
                ]),
            ],
            "caso": {
                "titulo": "Recurrencia de IUE y toma de decisión intraoperatoria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 56 años con IUE severa tras una cinta TOT colocada hace cuatro años (actualmente retirada parcialmente por exposición). Refiere escape con tos leve y al incorporarse; residuo posmiccional de 40 mL y EGO normal. ¿Cuál es el mejor paso preoperatorio?",
                        "opciones": [
                            {"t": "Operar de inmediato con nueva cinta TOT sin estudios adicionales", "ok": False, "ir": "n1", "fb": "Se trata de una paciente no índice por falla y complicación previa de malla; requiere urodinamia y cistoscopía."},
                            {"t": "Realizar urodinamia multicanal y cistoscopía para descartar erosión y evaluar deficiencia esfinteriana", "ok": True, "ir": "n2", "fb": "Correcto. Confirma ausencia de malla residual, caracteriza función uretral y descarta hiperactividad detrusora."},
                            {"t": "Iniciar antibiótico profiláctico y programar Burch sin explorar vejiga", "ok": False, "ir": "n1", "fb": "Omitir cistoscopía previa arriesga ignorar erosión o litiasis residual."},
                        ],
                    },
                    "n2": {
                        "texto": "La cistoscopía es limpia y la urodinamia muestra presión de escape en Valsalva de 45 cmH2O sin contracciones involuntarias del detrusor. La paciente rechaza rotundamente colocar otra malla sintética. ¿Qué cirugía ofreces?",
                        "opciones": [
                            {"t": "Cabestrillo pubovaginal autólogo con fascia de rectos abdominales", "ok": True, "ir": "n3", "fb": "Excelente. Ofrece alta eficacia en deficiencia esfinteriana intrínseca y elimina el riesgo de nueva complicación por malla."},
                            {"t": "Minicinta sintética de incisión única por ser más pequeña", "ok": False, "ir": "n2", "fb": "Respeta el rechazo explícito a malla sintética; además su evidencia en ISD recurrente es limitada."},
                            {"t": "Colpocleisis total aunque mantenga vida sexual activa", "ok": False, "ir": "n2", "fb": "La colpocleisis oblitera la vagina y no es indicación primaria para IUE en paciente sexualmente activa."},
                        ],
                    },
                    "n3": {
                        "texto": "Colocas la fascia autóloga por vía retropúbica. Antes de anudar las suturas suprapúbicas, ¿qué verificación es obligatoria en quirófano?",
                        "opciones": [
                            {"t": "Retirar la sonda definitivamente sin explorar la vejiga", "ok": False, "ir": "n3", "fb": "En todo paso retropúbico la inspección endoscópica es mandatoria."},
                            {"t": "Cistoscopía con lente de 70° verificando integridad mural y chorros ureterales bilaterales", "ok": True, "ir": "fin", "fb": "Correcto. Confirma ausencia de sutura intravesical y permeabilidad ureteral antes de anudar sin tensión."},
                            {"t": "Apretar firmemente la fascia contra la uretra hasta bloquear el paso de una sonda 12 Fr", "ok": False, "ir": "n3", "fb": "Generaría obstrucción grave y retención prolongada."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la secuencia clínica: estratificación no índice, elección sin malla en deficiencia esfinteriana intrínseca y verificación cistoscópica con lente de 70 grados antes de finalizar sin tensión.",
                    },
                },
            },
            "guias": [
                {"nombre": "AUA/SUFU Guideline: Updates to Surgical Treatment of Female Stress Urinary Incontinence", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37096580/"},
                {"nombre": "Cochrane: Mid-urethral sling operations for stress urinary incontinence in women (Ford et al.)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28756647/"},
                {"nombre": "ACOG/AUGS Practice Bulletin No. 155: Urinary Incontinence in Women", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/26488524/"},
                {"nombre": "NICE NG123: Urinary incontinence and pelvic organ prolapse in women: management", "anio": 2019, "url": "https://www.nice.org.uk/guidance/ng123"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b4-reparacion-quirurgica-prolapso",
            "numero": 2,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Reparación quirúrgica del prolapso de órganos pélvicos",
            "subtitulo": "Niveles de DeLancey, suspensión apical vaginal con tejido nativo (ligamentos uterosacros frente a sacroespinoso y ensayo OPTIMAL), colporrafia anterior/posterior y perineorrafia, obliteración mediante colpocleisis y estatus de las mallas transvaginales",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Diagrama quirúrgico de los niveles de soporte de DeLancey destacando la suspensión de cúpula a ligamentos uterosacros altos (riesgo ureteral), fijación al ligamento sacroespinoso a 2 cm mediales de la espina ciática (paquete pudendo) y cierre obliterativo tipo Le Fort",
            "preguntaInicial": "Se programa una mujer de 69 años con prolapso uterovaginal estadio III (punto C +3) y cistocele sintomático que desea conservar actividad sexual; ¿por qué una histerectomía vaginal aislada fracasará con alta probabilidad, qué diferencia anatómica clave protege al uréter en la suspensión uterosacra frente al paquete pudendo en la fijación sacroespinosa y qué requisitos exige una colpocleisis si en cambio renunciara al coito?",
            "resumen": {
                "intro": "La cirugía reconstructiva del prolapso de órganos pélvicos (POP) exige comprender la biomecánica de los tres niveles de soporte descritos por DeLancey y reconocer que la falla apical es el motor oculto de la mayoría de los prolapsos avanzados anteriores y posteriores. Para el residente de tercer año, dominar las técnicas con tejido nativo —suspensión alta a ligamentos uterosacros, fijación al ligamento sacroespinoso, colporrafias equilibradas y perineorrafia— así como la colpocleisis obliterativa permite ofrecer soluciones duraderas, seguras y fieles a los objetivos funcionales y sexuales de cada paciente.",
                "secciones": [
                    {
                        "titulo": "Niveles de soporte de DeLancey y principio obligatorio de suspensión apical",
                        "rotulos": [
                            "Nivel I apical cardinal-uterosacro",
                            "Nivel II paravaginal y rectovaginal",
                            "Nivel III cuerpo perineal y hiato",
                            "Falla de histerectomía aislada",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b4-svg-reparacion-prolapso",
                            "Esquema de los principios de reconstrucción nativa del prolapso: nivel I obligatorio, ligamentos uterosacros, sacroespinoso seguro y colpocleisis.",
                        ),
                        "puntos": [
                            "El nivel I corresponde al complejo de ligamentos uterosacros y cardinales, encargado de suspender el cérvix y el tercio superior vaginal en dirección posterior y superior hacia el sacro. Su debilitamiento origina prolapso uterino o de cúpula y explica hasta la mitad de la variabilidad anatómica observada en los cistoceles avanzados, razón por la cual siempre debe evaluarse antes de reparar paredes aisladas.",
                            "El nivel II proporciona soporte lateral al tercio medio vaginal mediante la inserción de la fascia pubocervical y rectovaginal en el arco tendinoso de la fascia pélvica y el músculo elevador del ano. La pérdida de estas fijaciones condiciona defectos anteriores centrales o paravaginales y rectoceles que se manifiestan clínicamente como abultamiento, pesadez o sensación de vaciamiento incompleto que obliga a digitación vaginal.",
                            "El nivel III comprende el cuerpo perineal, los músculos transversos del periné, el esfínter anal externo y la fijación uretral distal. Su ensanchamiento aumenta el hiato genital y la longitud total expuesta a presión intraabdominal; ignorarlo durante una reparación apical o anterior eleva drásticamente la tasa de recurrencia temprana porque las fuerzas gravitacionales sobrecargan directamente las suturas de suspensión superior.",
                            "Según ACOG/AUGS PB 214 y NICE NG123, una histerectomía vaginal o abdominal aislada jamás constituye un tratamiento adecuado para el prolapso uterovaginal. Sin suspensión formal de nivel I, la cúpula vaginal queda sin anclaje y recurre precozmente; asimismo, puede considerarse histeropexia en mujeres bien seleccionadas sin patología uterina o endometrial que desean preservar el útero tras consejería informada. En cualquier escenario se recomienda cuantificar previamente todos los compartimentos mediante el sistema POP-Q en Valsalva máximo y registrar hiato genital, cuerpo perineal y longitud vaginal total para comparar resultados posoperatorios de manera objetiva.",
                        ],
                    },
                    {
                        "titulo": "Suspensión alta a ligamentos uterosacros (USLS): técnica y prevención ureteral",
                        "rotulos": [
                            "Exposición intraperitoneal segura",
                            "Colocación medial a lateral",
                            "Relación anatómica del uréter",
                            "Cistoscopía universal obligatoria",
                        ],
                        "puntos": [
                            "La suspensión alta a ligamentos uterosacros (técnica intraperitoneal de Shull) se efectúa tras histerectomía vaginal con empaquetamiento intestinal en Trendelenburg suave y separación cuidadosa del recto posteriormente. Los ligamentos se identifican por palpación y tracción firme hacia la línea media a la altura o por arriba de las espinas ciáticas, exponiendo su porción proximal robusta libre de peritoneo flácido.",
                            "Se colocan habitualmente dos a tres suturas bilaterales (una de absorción lenta y una no absorbible o ambas de absorción prolongada) atravesando el cuerpo del ligamento de medial a lateral, evitando abarcar la pared rectal o peritoneo laxo anterior. Los cabos se anclan al espesor total de las fascias pubocervical y rectovaginal de la cúpula vaginal restaurando un eje anatómico fisiológico profundo. Conviene incluir suturas tanto anteriores como posteriores en la cúpula para cerrar cualquier enterocele incipiente y evitar tracción asimétrica durante el anudado final, manteniendo además un calibre vaginal adecuado para la función sexual futura.",
                            "El principal peligro intraoperatorio es el acodamiento u obstrucción del uréter, situado apenas uno a dos centímetros lateral y anterior al ligamento uterosacro a nivel de la espina ciática. La tracción medial constante del ligamento y la colocación de los puntos ligeramente posteriores y mediales reducen el riesgo de lesión directa, pero la plicatura cercana al peritoneo lateral puede acodarlo sin penetrar su luz.",
                            "La cistoscopía universal inmediata tras anudar las suturas apicales es innegociable en toda USLS, pues las series reportan obstrucción ureteral transitoria en tres a once por ciento de los casos antes de liberar hilos. Si falta chorro ureteral vigoroso de un lado, se retiran las suturas apicales de manera secuencial iniciando por la más cefálica y lateral hasta comprobar restablecimiento completo del flujo.",
                        ],
                    },
                    {
                        "titulo": "Fijación al ligamento sacroespinoso (SSLF) y evidencia del ensayo OPTIMAL",
                        "rotulos": [
                            "Abordaje extraperitoneal derecho",
                            "Zona segura: 2 cm medial a espina",
                            "Dolor glúteo y lesión pudenda",
                            "Resultados del ensayo OPTIMAL",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principio de manejo atraumático de suturas y tensión distribuida en reparaciones fasciales y fijaciones ligamentarias con tejido nativo del piso pélvico.",
                        ),
                        "puntos": [
                            "La fijación al ligamento sacroespinoso suele realizarse de manera unilateral derecha por vía extraperitoneal a través del espacio pararrectal, evitando el recto y colon sigmoides ubicados a la izquierda. Tras rechazar medialmente el recto con valva de Breisky, se identifica la espina ciática y se limpia digitalmente la cara anterior del complejo músculo coccígeo-ligamento sacroespinoso desde la espina hacia el sacro.",
                            "La regla anatómica crítica dicta colocar dos suturas mediante dispositivo de captura o portaagujas guiado al menos dos centímetros mediales a la espina ciática y por debajo del borde superior del ligamento. Este margen protege el paquete neurovascular pudendo interno (detrás de la espina y en el canal de Alcock), el nervio ciático y los vasos glúteos inferiores que discurren en dirección craneal.",
                            "Entre diez y quince por ciento de las pacientes desarrolla dolor glúteo o posterior del muslo ipsilateral por atrapamiento de fibras S2–S4 o pudendas. La mayoría cede en semanas con analgesia y medidas conservadoras; sin embargo, el dolor radicular neuropático intenso o progresivo en los primeros días obliga a reintervenir tempranamente para retirar la sutura y prevenir lesión nerviosa permanente. El eje desviado favorece ligeramente cistocele anterior posterior.",
                            "El ensayo multicéntrico OPTIMAL (Barber et al., JAMA 2014) comparó USLS frente a SSLF con y sin terapia conductual perioperatoria. A dos años no hubo diferencia significativa en éxito quirúrgico compuesto (alrededor de 60 %) ni en eventos adversos graves, y la terapia conductual no mejoró los desenlaces anatómicos ni urinarios; a cinco años la recurrencia compuesta aumentó progresivamente pero las reintervenciones siguieron siendo bajas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la cistoscopía inmediata tras apretar las suturas de una USLS bilateral observas chorro derecho enérgico pero ausencia total de flujo izquierdo pese a buena diuresis. ¿Cuál es la conducta inmediata exacta?",
                            "respuesta": "Retirar secuencialmente las suturas apicales izquierdas empezando por la más alta (cefálica) y lateral, repitiendo la cistoscopía tras cada corte hasta confirmar chorro ureteral izquierdo normal. Si persiste obstrucción, realizar pielografía retrógrada y colocar catéter doble J o reparar el uréter.",
                        },
                    },
                    {
                        "titulo": "Colporrafias anterior y posterior, enterocele y restauración del cuerpo perineal",
                        "rotulos": [
                            "Colporrafia anterior anatómica",
                            "Colporrafia posterior dirigida",
                            "Culdoplastia para enterocele",
                            "Perineorrafia e hiato genital",
                        ],
                        "puntos": [
                            "La colporrafia anterior diseca cuidadosamente la mucosa vaginal separándola de la capa fibromuscular subyacente (fascia pubocervical) para realizar plicatura en línea media sin resecar exceso de epitelio vaginal. Resecciones agresivas predisponen a acortamiento, estenosis y dispareunia severa; siempre debe recordarse que la reparación anterior sin soporte apical previo muestra tasas elevadas de recidiva anatómica y sintomática.",
                            "En el compartimento posterior, la reparación específica de defecto o plicatura central de la fascia rectovaginal corrige el rectocele restaurando el tabique entre vagina y recto sin recurrir a la miorrafia rutinaria del elevador del ano en mujeres sexualmente activas. La plicatura agresiva de los músculos elevadores estrecha drásticamente la vagina creando una banda fibrosa responsable de dispareunia de inserción crónica refractaria.",
                            "Cuando existe enterocele o fondo de saco de Douglas profundo, se incorpora una culdoplastia tipo McCall (externa o interna en vía vaginal) o cierre tipo Moschcowitz o Halban para obliterar el espacio peritoneal posterior incorporando ambos ligamentos uterosacros. Esto previene la herniación recurrente de asas intestinales detrás de la cúpula vaginal una vez suspendido el ápice.",
                            "La perineorrafia final reconstruye el cuerpo perineal aproximando los músculos transversos superficiales y la fascia distal para reducir un hiato genital patológicamente ensanchado (>4–5 cm). Esta medida actúa como soporte basal de nivel III que descarga mecánicamente las suturas apicales y reduce la probabilidad de falla anterior o posterior sin estrechar excesivamente el introito en pacientes con actividad sexual.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente pos-histerectomía vaginal refiere dolor intenso unilateral en el glúteo derecho irradiado al periné desde que despertó de una fijación sacroespinosa derecha hace 24 horas. ¿Qué sospechas y cuál es la conducta correcta?",
                            "respuesta": "Atrapamiento agudo de ramas pudendas o sacras (S2–S4) por sutura colocada demasiado cercana a la espina ciática o borde superior del ligamento. Requiere exploración vaginal temprana para cortar y reposicionar la sutura medialmente antes de generar neuropatía irreversible.",
                        },
                    },
                    {
                        "titulo": "Cirugía obliterativa: colpocleisis parcial (Le Fort) y total",
                        "rotulos": [
                            "Candidata y decisión definitiva",
                            "Colpocleisis parcial de Le Fort",
                            "Colpocleisis total pos-histerectomía",
                            "Miorrafia y cribaje de IUE oculta",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Rigurosa delimitación estéril y hemostasia quirúrgica en intervenciones vaginales reconstructivas u obliterativas para prevenir infección, hematoma y dehiscencia posoperatoria.",
                        ),
                        "puntos": [
                            "La colpocleisis constituye la intervención quirúrgica con mayor durabilidad anatómica (>90–95 %), menor pérdida sanguínea, menor tiempo operatorio y recuperación más rápida para el prolapso avanzado. Está indicada en mujeres mayores o con comorbilidad elevada que declaran con plena convicción no desear relaciones sexuales vaginales con penetración en el futuro; debe documentarse minuciosamente la ausencia de dudas y la consejería sobre irreversibilidad.",
                            "En la colpocleisis parcial de Le Fort (cuando el útero permanece in situ) se resecan rectángulos simétricos de mucosa vaginal anterior y posterior suturando entre sí ambos planos fibromusculares en hileras imbricadas, dejando túneles laterales estrechos para drenaje de secreciones. Resulta obligatorio realizar previamente biopsia endometrial, ultrasonido pélvico y citología cervical normal porque el acceso futuro a la cavidad uterina quedará bloqueado.",
                            "La colpocleisis total se emplea en prolapso de cúpula pos-histerectomía: se desepiteliza la circunferencia vaginal completa respetando dos a tres centímetros proximales al meato uretral y al anillo himeneal, invaginando posteriormente la bolsa con suturas circulares escalonadas en bolsa de tabaco. En pacientes frágiles incluso puede realizarse bajo anestesia regional o sedación profunda combinada con infiltración local.",
                            "Tanto Le Fort como la técnica total exigen asociar miorrafia del elevador del ano y perineorrafia alta para cerrar el hiato genital y prevenir el desprendimiento del bloque invertido. Asimismo se evalúa IUE oculta preoperatoriamente reduciendo el prolapso; de existir escape franco puede asociarse cabestrillo mediouretral simultáneo sopesando discretamente mayor riesgo de retención transitoria frente a continencia posoperatoria.",
                        ],
                    },
                    {
                        "titulo": "Estatus de las mallas transvaginales y cuidados perioperatorios integrales",
                        "rotulos": [
                            "Retiro FDA 2019 de kits vaginales",
                            "Diferencia con sacrocolpopexia",
                            "Estrogenización y prevención trombótica",
                            "Criterios de éxito y alta segura",
                        ],
                        "puntos": [
                            "En abril de 2019 la FDA ordenó cesar la comercialización en Estados Unidos de los kits comerciales de malla transvaginal para reparación anterior y apical del prolapso porque los fabricantes no demostraron una relación beneficio-riesgo superior frente al tejido nativo. Por consiguiente, en la práctica contemporánea la reconstrucción vaginal primaria se fundamenta en tejido nativo, reservando mallas abdominales para sacrocolpopexia.",
                            "El residente debe distinguir claramente durante la consejería y la docencia tres escenarios con perfiles regulatorios distintos: mallas transvaginales para POP (retiradas en la mayoría de sistemas), malla abdominal de polipropileno tipo 1 en sacrocolpopexia (estándar vigente más durable con menor exposición vaginal) y cintas mediouretrales para IUE (aceptadas tras consentimiento informado riguroso).",
                            "En pacientes posmenopáusicas con atrofia vulvovaginal marcada, la estrogenoterapia tópica vaginal iniciada cuatro a seis semanas antes y reanudada tras la epitelización mejora el grosor mucoso, reduce infecciones y favorece la cicatrización. De forma paralela se aplica profilaxis tromboembólica mecánica y farmacológica según puntaje Caprini, profilaxis antibiótica preincisional con cefazolina y control activo del dolor multimodal sin abuso opioide, recordando evitar tramadol durante la lactancia y AINEs en insuficiencia renal o embarazo desde la semana 20.",
                            "Los desenlaces quirúrgicos deben medirse combinando criterios anatómicos y sintomáticos centrados en la paciente, especialmente ausencia de abultamiento vaginal molesto y no necesidad de reintervención. Al alta se indican seis semanas de reposo pélvico y ausencia de esfuerzo intenso, laxantes osmóticos para evitar pujo crónico, vigilancia de vaciamiento vesical y signos de alarma infecciosa o dolor radicular.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de cirugía vaginal reconstructiva y obliterativa del prolapso",
                    "columnas": ["Técnica", "Estructuras clave", "Complicación específica", "Tasa/perfil", "Requisito crítico"],
                    "filas": [
                        ["USLS (Shull)", "Ligamentos uterosacros altos", "Acodamiento ureteral (3–11 % intraop)", "Éxito ~60 % compuesto (2 a)", "Cistoscopía universal obligatoria"],
                        ["SSLF (unilateral der.)", "Lig. sacroespinoso / coccígeo", "Dolor glúteo, lesión pudenda/ciática", "Éxito similar a USLS (OPTIMAL)", "Suturar 2 cm medial a espina ciática"],
                        ["Colporrafia ant./post.", "Fascia pubocervical/rectovaginal", "Dispareunia si resección/miorrafia", "Alta recidiva sin nivel I", "Combinar con soporte apical + perineo"],
                        ["Le Fort (parcial)", "Mucosa ant./post. (con útero)", "Ocultar neoplasia endometrial futura", "Curación anatómica >90–95 %", "Biopsia endometrial + citología previas"],
                        ["Colpocleisis total", "Desepitelización pos-histerect.", "Retención urinaria / regret sexual", "Curación >90–95 %, baja morb.", "Renuncia definitiva al coito + perineo"],
                    ],
                },
                "banderas_rojas": [
                    "Ausencia unilateral o bilateral de chorro ureteral en cistoscopía inmediatamente después de anudar suturas de suspensión uterosacra (acodamiento ureteral agudo).",
                    "Dolor glúteo o perineal neuropático intenso de inicio inmediato tras fijación sacroespinosa (posible atrapamiento del nervio pudendo o raíces S2–S4).",
                    "Sangrado venoso profuso en espacio pararrectal profundo cerca del borde superior del ligamento sacroespinoso (lesión de plexo venoso glúteo inferior o pudendo interno).",
                    "Fiebre persistente, leucocitosis y dolor lumbar o flanco progresivo en la primera semana posquirúrgica (descartar obstrucción ureteral tardía, urinoma o absceso de cúpula).",
                    "Sangrado transvaginal anormal poscolpocleisis de Le Fort (obligación de descartar neoplasia uterina oculta pese a bloqueo parcial del canal vaginal).",
                ],
                "perlas": [
                    "Una histerectomía sin suspensión formal de nivel I no cura el prolapso uterovaginal; trata la anatomía, no solo la presencia del útero.",
                    "En la suspensión uterosacra, los puntos siempre van mediales y acompañados de cistoscopía universal antes de dar por concluida la operación.",
                    "En la fijación sacroespinosa, mide mentalmente dos centímetros mediales a la espina ciática para alejarte del canal de Alcock y del paquete pudendo.",
                    "Evita la miorrafia agresiva del elevador del ano en pacientes sexualmente activas: es una causa clásica e innecesaria de dispareunia crónica.",
                    "En Le Fort, nunca omitas el estudio endometrial y cervical previo: la obliteración cierra la ventana diagnóstica futura del útero.",
                    "El ensayo OPTIMAL demostró eficacia comparable entre USLS y SSLF; la elección se individualiza según anatomía, eje vaginal y experiencia del cirujano.",
                ],
            },
            "guion": {
                "entrada": "En este bloque consolidamos la reconstrucción vaginal nativa y obliterativa del prolapso: reparar el techo apical primero y proteger dos vecinos traicioneros, el uréter y el nervio pudendo.",
                "puentes": [
                    "Partimos de los tres niveles de DeLancey para entender por qué el nivel I manda.",
                    "En la vía intraperitoneal uterosacra, toda nuestra atención está puesta en el uréter.",
                    "Pasamos al espacio pararrectal sacroespinoso y las cifras clave del ensayo OPTIMAL.",
                    "Completamos con colporrafias equilibradas, culdoplastia y la importancia del cuerpo perineal.",
                    "Cuando la durabilidad supera el deseo de coito, revisemos las reglas de seguridad de la colpocleisis.",
                    "Cerramos diferenciando el estatus actual de las mallas vaginales y el cuidado perioperatorio.",
                ],
                "cierre": "Volviendo al inicio: si conserva vida sexual requiere suspensión de nivel I (USLS con cistoscopía o SSLF 2 cm medial a la espina); si renuncia definitivamente al coito, Le Fort con estudio endometrial previo ofrece >90 % de curación.",
            },
            "tarjetas": [
                card(1, "¿Qué estructuras integran el nivel I de soporte pélvico según DeLancey?", "El complejo de ligamentos uterosacros y cardinales, cuya falla produce prolapso uterino o de cúpula y contribuye fuertemente al cistocele."),
                card(2, "¿Por qué una histerectomía aislada es insuficiente para el prolapso uterovaginal?", "Porque no restaura el soporte apical de nivel I y conlleva alto riesgo de prolapso recurrente de la cúpula vaginal."),
                card(3, "¿Qué estructura se encuentra en mayor riesgo durante la suspensión alta a ligamentos uterosacros (USLS)?", "El uréter, que transcurre apenas 1 a 2 cm lateral y anterior al ligamento uterosacro a nivel de la espina ciática."),
                card(4, "¿Qué debes hacer si falta chorro ureteral izquierdo tras anudar suturas de USLS?", "Retirar las suturas apicales izquierdas de forma secuencial iniciando por la más cefálica y lateral, repitiendo cistoscopía hasta ver flujo."),
                card(5, "¿A qué distancia de la espina ciática se colocan las suturas en la fijación sacroespinosa (SSLF)?", "Al menos 2 cm mediales a la espina ciática y debajo del borde superior del ligamento para proteger paquete pudendo y vasos glúteos."),
                card(6, "¿Por qué suele preferirse la fijación sacroespinosa unilateral derecha?", "Para evitar la cercanía anatómica del recto y el colon sigmoides situados predominantemente hacia la izquierda."),
                card(7, "¿Qué concluyó el ensayo OPTIMAL (Barber et al., JAMA 2014) sobre USLS frente a SSLF?", "Mostró eficacia quirúrgica compuesta y eventos adversos graves similares a 2 años, sin beneficio adicional de la terapia conductual perioperatoria."),
                card(8, "¿Qué error técnico en la colporrafia posterior provoca dispareunia crónica en mujeres activas?", "La miorrafia rutinaria o agresiva del músculo elevador del ano que estrecha el conducto vaginal creando una banda rígida."),
                card(9, "¿Qué función cumple la perineorrafia al final de una cirugía reconstructiva de POP?", "Restaurar el cuerpo perineal (nivel III) y reducir el hiato genital patológicamente ensanchado para disminuir la recurrencia apical."),
                card(10, "¿Qué estudios son obligatorios antes de una colpocleisis parcial de Le Fort?", "Biopsia endometrial, ultrasonido pélvico y citología cervical normal, porque el acceso futuro a la cavidad uterina queda bloqueado."),
                card(11, "¿Cuál es el requisito psicosocial absoluto antes de realizar una colpocleisis total o parcial?", "La decisión definitiva e informada de la paciente de renunciar permanentemente a las relaciones sexuales vaginales con penetración."),
                card(12, "¿Qué ocurrió con los kits comerciales de malla transvaginal para prolapso anterior/apical en 2019?", "La FDA suspendió su comercialización por falta de beneficio-riesgo superior frente al tejido nativo, diferenciándolos de la sacrocolpopexia."),
            ],
            "preguntas": [
                preg(1, "Según los niveles de DeLancey, ¿qué falla estructural impulsa con mayor frecuencia la recurrencia tras una colporrafia anterior aislada?", [
                    ("Falta de corrección del soporte apical de nivel I", True, "Los defectos del complejo uterosacro-cardinal generan la mayoría de los prolapsos avanzados anteriores y provocan recidiva si se omiten."),
                    ("Hipertrofia del músculo transverso superficial", False, "No es causa de recurrencia de cistocele."),
                    ("Exceso de estrógenos locales vaginales", False, "Al contrario, los estrógenos tópicos mejoran el trofismo mucoso."),
                    ("Colocación de perineorrafia de nivel III", False, "La perineorrafia reduce, no aumenta, el riesgo de recurrencia."),
                ]),
                preg(2, "¿Cuál es la distancia y dirección seguras para colocar los puntos en la fijación al ligamento sacroespinoso?", [
                    ("Directamente sobre el borde inferior de la espina ciática", False, "Se encuentra inmediatamente junto al nervio y vasos pudendos internos."),
                    ("Dos centímetros laterales a la espina ciática hacia el agujero obturador", False, "Zona incorrecta con riesgo neurológico y vascular grave."),
                    ("Dos centímetros mediales a la espina ciática, por debajo del borde superior", True, "Protege el canal de Alcock/paquete pudendo, el nervio ciático y los vasos glúteos inferiores."),
                    ("Por encima del borde superior perforando el músculo piriforme", False, "Pone en riesgo directo el nervio ciático y vasos glúteos."),
                ]),
                preg(3, "En la suspensión alta a ligamentos uterosacros (USLS), ¿qué porcentaje aproximado de obstrucción ureteral intraoperatoria se reporta en la literatura y qué medida la detecta?", [
                    ("Menor al 0.1 %; no requiere revisión endoscópica", False, "Es mucho más frecuente y la revisión visual es obligatoria."),
                    ("25 %; tomografía simple a la semana de la cirugía", False, "Esperar una semana ocasiona daño renal evitable."),
                    ("5 %; solo es necesario revisarla en cirugías abdominales", False, "El riesgo principal ocurre precisamente en la vía vaginal USLS."),
                    ("3 a 11 %; cistoscopía universal obligatoria tras anudar las suturas", True, "El acodamiento extrínseco suele corregirse al instante si se identifica mediante cistoscopía sistemática."),
                ]),
                preg(4, "¿Qué hallazgo principal aportó el ensayo aleatorizado OPTIMAL publicado en JAMA (2014)?", [
                    ("La SSLF superó ampliamente en curación a la USLS con cero dolor glúteo", False, "La eficacia fue similar y la SSLF presentó más dolor glúteo transitorio."),
                    ("USLS y SSLF obtuvieron eficacia compuesta similar a 2 años", True, "Ambas vías con tejido nativo lograron resultados comparables (~60 %) y perfiles de eventos adversos similares."),
                    ("La terapia conductual perioperatoria eliminó todas las fallas anatómicas", False, "No mejoró de forma significativa los puntajes anatómicos ni urinarios a 2 años."),
                    ("Los kits de malla transvaginal deben reemplazar al tejido nativo", False, "OPTIMAL evaluó exclusivamente tejido nativo."),
                ]),
                preg(5, "Una paciente de 78 años con cardiopatía isquémica y prolapso uterino estadio IV desea cirugía definitiva y afirma no querer vida sexual penetrante nunca más. ¿Qué procedimiento ofrece la mayor durabilidad con mínima morbilidad?", [
                    ("Histerectomía abdominal abierta con Burch", False, "Mayor morbilidad quirúrgica y tiempo operatorio sin necesidad."),
                    ("Colporrafia anterior aislada sin soporte apical", False, "Altísima tasa de falla temprana en estadio IV."),
                    ("Colpocleisis parcial de Le Fort previa biopsia endometrial y citología", True, "Ofrece >90–95 % de curación anatómica con menor tiempo quirúrgico y sangrado, exigiendo exclusión previa de neoplasia uterina."),
                    ("Implante de kit comercial de malla transvaginal", False, "Retirado del mercado estadounidense por balance desfavorable."),
                ]),
                preg(6, "¿Cuál es la principal desventaja de realizar miorrafia rutinaria del elevador del ano durante una reparación posterior en una mujer de 46 años sexualmente activa?", [
                    ("Dispareunia crónica por estenosis rígida de la vagina", True, "Genera una cresta dolorosa fibrosa en la pared posterior que dificulta o impide la penetración."),
                    ("Mayor riesgo de perforación del promontorio sacro", False, "Corresponde a sacrocolpopexia abdominal/laparoscópica."),
                    ("Aumento de infecciones respiratorias altas", False, "No guarda relación anatómica."),
                    ("Abolición total del riesgo de rectocele recurrente sin efectos adversos", False, "El beneficio no justifica el alto impacto sexual adverso."),
                ]),
                preg(7, "En la colpocleisis total pos-histerectomía, ¿qué maniobra basal se asocia sistemáticamente para evitar la recurrencia del bloque vaginal invertido?", [
                    ("Dejar intacto un hiato genital amplio (>6 cm)", False, "Predispone directamente a falla obliterativa."),
                    ("Fijación bilateral al ligamento de Cooper", False, "Ese anclaje corresponde a la colposuspensión de Burch."),
                    ("Colocar malla en Y fijada a S1", False, "No se combina con cirugía obliterativa."),
                    ("Miorrafia del elevador del ano y perineorrafia alta", True, "Cierra el hiato genital y aporta un piso resistente bajo la obliteración."),
                ]),
                preg(8, "A las 18 horas de una SSLF derecha la paciente presenta dolor glúteo lancinante intratable que impide apoyarse y disestesias perineales. ¿Cuál es la acción más apropiada?", [
                    ("Alta temprana con opioides fuertes por un mes", False, "Retrasar la liberación arriesga neuropatía pudenda o sacra permanente."),
                    ("Explorar tempranamente por vía vaginal para liberar y reposicionar la sutura", True, "El dolor neuropático severo inmediato sugiere atrapamiento nervioso y se resuelve liberando el punto afectado."),
                    ("Colocar pesario de anillo para traccionar el ligamento", False, "Empeora la tensión local sobre la sutura."),
                    ("Programar resonancia lumbar en seis meses", False, "Retrasa el tratamiento de una causa quirúrgica reversible inmediata."),
                ]),
            ],
            "caso": {
                "titulo": "Decisión apical y rescate intraoperatorio de uréter",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 66 años, sexualmente activa, presenta prolapso uterovaginal estadio III (punto C +2, Ba +3, Bp -1, hiato genital 5 cm). ¿Cuál es el plan quirúrgico vaginal con tejido nativo más apropiado?",
                        "opciones": [
                            {"t": "Histerectomía vaginal aislada sin suspensión apical", "ok": False, "ir": "n1", "fb": "Sin suspensión de nivel I la recurrencia de cúpula es elevada."},
                            {"t": "Histerectomía vaginal con suspensión apical (USLS o SSLF), colporrafia anterior y perineorrafia", "ok": True, "ir": "n2", "fb": "Correcto. Corrige el nivel I, el compartimento anterior y reduce el hiato genital de nivel III."},
                            {"t": "Colpocleisis de Le Fort sin consultar su vida sexual", "ok": False, "ir": "n1", "fb": "Está contraindicada si mantiene y desea conservar actividad sexual vaginal."},
                        ],
                    },
                    "n2": {
                        "texto": "Optas por USLS bilateral. Al completar la cistoscopía de control con fluoresceína ves chorro derecho rápido y ausencia completa de salida por el meato ureteral izquierdo tras dos minutos. ¿Qué haces?",
                        "opciones": [
                            {"t": "Cerrar la mucosa vaginal porque probablemente es espasmo pasajero", "ok": False, "ir": "n2", "fb": "Inaceptable: obliga a descartar y liberar acodamiento ureteral antes de salir de quirófano."},
                            {"t": "Cortar la sutura uterosacra izquierda más alta/lateral y repetir cistoscopía secuencialmente", "ok": True, "ir": "n3", "fb": "Correcto. El acodamiento suele liberarse de inmediato al retirar la sutura cefálica/lateral culpable."},
                            {"t": "Colocar malla transvaginal anterior para compensar", "ok": False, "ir": "n2", "fb": "No resuelve la obstrucción ureteral y agrega morbilidad."},
                        ],
                    },
                    "n3": {
                        "texto": "Al liberar el punto cefálico izquierdo reaparece un chorro ureteral fuerte y bilateral. La paciente también tiene hiato genital residual de 5.5 cm. ¿Cuál es el cierre final adecuado?",
                        "opciones": [
                            {"t": "Perineorrafia moderada que reduzca el hiato sin estrechar excesivamente el introito", "ok": True, "ir": "fin", "fb": "Excelente. Refuerza el nivel III preservando la función sexual y disminuyendo la recidiva."},
                            {"t": "Miorrafia radical de ambos elevadores cerrando casi totalmente la vagina", "ok": False, "ir": "n3", "fb": "Causaría dispareunia severa en una paciente sexualmente activa."},
                            {"t": "Dejar abierto el hiato para evitar dolor posoperatorio", "ok": False, "ir": "n3", "fb": "Un hiato >=5 cm sobrecarga el nivel I y favorece recurrencia temprana."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la reconstrucción: soporte apical obligatorio, resolución inmediata del acodamiento ureteral por cistoscopía universal y cierre de nivel III respetando la función sexual.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG/AUGS Practice Bulletin No. 214: Pelvic Organ Prolapse", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31651875/"},
                {"nombre": "OPTIMAL Trial (Barber et al., JAMA): Uterosacral vs Sacrospinous Ligament Fixation", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24618964/"},
                {"nombre": "NICE NG123: Urinary incontinence and pelvic organ prolapse in women: management", "anio": 2019, "url": "https://www.nice.org.uk/guidance/ng123"},
                {"nombre": "IUGA/ICS Joint Report: Terminology for Female Pelvic Floor Dysfunction (Haylen et al.)", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/19937315/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b4-sacrocolpopexia-lap-abierta",
            "numero": 3,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Sacrocolpopexia laparoscópica/abierta",
            "subtitulo": "Estándar de oro para prolapso apical complejo: comparación de vías abierta, laparoscópica y robótica, anatomía crítica del promontorio sacro, malla en Y de polipropileno tipo 1, histerectomía supracervical, evidencia del ensayo CARE y complicaciones de malla",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Vista laparoscópica del promontorio sacro mostrando la bifurcación aórtica, la vena ilíaca común izquierda (zona de hemorragia letal), la arteria sacra media, el uréter derecho, el plexo hipogástrico superior y la colocación sin tensión de una malla en Y de polipropileno tipo 1",
            "preguntaInicial": "Ingresa a quirófano una mujer de 54 años con prolapso de cúpula estadio III recurrente tras una fijación sacroespinosa previa; ¿qué ventaja anatómica ofrece la sacrocolpopexia laparoscópica con malla en Y sobre una segunda vía vaginal, cuáles son exactamente las zonas vasculares letales del promontorio sacro y qué estudio de imagen es prioritario si meses después presenta lumbalgia progresiva y fiebre baja?",
            "resumen": {
                "intro": "La sacrocolpopexia —abierta, laparoscópica convencional o asistida por robot— representa el procedimiento reconstructivo más duradero para el prolapso apical avanzado o recurrente, al replicar el eje fisiológico vaginal mediante una malla sintética fijada al ligamento longitudinal anterior sacro. Para el residente de tercer año, la maestría en esta operación no radica únicamente en suturar en profundidad, sino en navegar sin accidentes las estructuras vasculares mortales del promontorio, elegir correctamente el tipo de malla y suturas, reducir la exposición vaginal y reconocer precozmente complicaciones graves como la espondilodiscitis.",
                "secciones": [
                    {
                        "titulo": "Indicaciones y comparación entre vía abierta, laparoscópica y robótica",
                        "rotulos": [
                            "Candidata ideal para sacrocolpopexia",
                            "Vía abierta frente a mínima invasión",
                            "Laparoscopía frente a robótica",
                            "Eficacia anatómica a largo plazo",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b4-svg-sacrocolpopexia",
                            "Mapa técnico del promontorio sacro en S1, malla en Y macroporo sin tensión, estrategia supracervical y prevención/manejo de complicaciones de malla.",
                        ),
                        "puntos": [
                            "La sacrocolpopexia se prefiere en prolapso de cúpula recurrente tras cirugía nativa fallida, prolapso apical multicompartimental estadio III–IV en mujeres jóvenes sexualmente activas, eje vaginal acortado, tejido fascial atrófico o necesidad simultánea de rectopexia o cirugía abdominal. En comparación con las suspensiones vaginales, preserva mejor la longitud vaginal total y reduce recurrencia apical a costa de riesgos abdominales y protésicos.",
                            "La vía abierta abdominal mantiene tiempos operatorios habitualmente menores y permite abordar adherencias extremas o grandes masas concomitantes. Sin embargo, las revisiones sistemáticas y metaanálisis en red confirman que las rutas mínimamente invasivas (laparoscópica y robótica) igualan el éxito anatómico reduciendo significativamente el sangrado estimado, el dolor posoperatorio, la infección de herida quirúrgica y la estancia hospitalaria.",
                            "Entre laparoscopía convencional y robótica asistida, los desenlaces anatómicos y funcionales resultan virtualmente equivalentes. La plataforma robótica facilita la sutura intracorpórea ergonómica en espacios profundos y acorta la curva de aprendizaje inicial, pero eleva costos hospitalarios y a menudo prolonga el tiempo total de ocupación de sala; la selección depende de la pericia del equipo y disponibilidad institucional.",
                            "Con seguimiento prolongado, la sacrocolpopexia ofrece tasas muy bajas de reintervención por recurrencia apical (aproximadamente cinco por ciento), aunque la falla compuesta estricta aumenta gradualmente con el tiempo. El equilibrio real entre durabilidad anatómica y riesgo de exposición de malla exige una selección cuidadosa y consentimiento detallado antes de preferirla sobre una reparación vaginal nativa en casos primarios simples. También deben considerarse factores que incrementan falla protésica como tabaquismo activo, diabetes descontrolada, obesidad mórbida, uso crónico de esteroides o antecedentes de radioterapia pélvica previa.",
                        ],
                    },
                    {
                        "titulo": "Anatomía crítica del promontorio sacro y prevención de hemorragia letal",
                        "rotulos": [
                            "Anclaje en ligamento longitudinal",
                            "Vena ilíaca común izquierda",
                            "Arteria sacra media y uréter",
                            "Plexo hipogástrico y hemorragia",
                        ],
                        "puntos": [
                            "El sitio objetivo de fijación es el ligamento longitudinal anterior sobre la prominencia ventral de la vértebra S1 (excepcionalmente S2 proximal si S1 es inaccesible), identificado palpando o visualizando el disco L5–S1 inmediatamente inferior a la bifurcación aórtica. Las suturas deben ser superficiales en el espesor fibroso del ligamento para evitar penetrar el periostio profundo o el disco intervertebral, origen de espondilodiscitis.",
                            "La estructura vascular más temida es la vena ilíaca común izquierda, que cruza de izquierda a derecha medial al promontorio por debajo de la arteria ilíaca común derecha; debido al neumoperitoneo en laparoscopía se aplana y puede simular tejido fibroso innocuo. Mantener la disección sobre el borde derecho del promontorio y liberar cuidadosamente la grasa presacra antes de suturar evita laceraciones catastróficas. En pacientes con obesidad visceral marcada o variación anatómica de la bifurcación aórtica conviene identificar primero la arteria ilíaca común derecha por palpación instrumental suave o pulsación directa, reduciendo progresivamente el Trendelenburg solo tras lograr una exposición retroperitoneal nítida y completamente exangüe.",
                            "Otros límites obligatorios son la arteria y el plexo venoso sacro medio en la línea media anterior del sacro, el uréter derecho discurriendo lateralmente al cruzar el estrecho pélvico y la arteria ilíaca común derecha como frontera lateral. La disección del peritoneo parietal inicia medial al uréter derecho y lateral al mesocolon sigmoide, extendiendo el túnel extraperitoneal hacia el fondo de saco posterior.",
                            "Conviene preservar las fibras simpáticas del plexo hipogástrico superior evitando cauterización térmica amplia sobre el promontorio para no alterar función vesical, defecatoria o sexual. Si ocurre hemorragia presacra grave, no apliques cauterio ni clips a ciegas que agrandan el desgarro venoso: ejerce compresión directa sostenida con gasa o torunda, solicita ayuda vascular, avisa a anestesia y emplea agentes hemostáticos o chincheta hemostática si persiste.",
                        ],
                    },
                    {
                        "titulo": "Selección de malla en Y, disección vesico/rectovaginal y tensionamiento",
                        "rotulos": [
                            "Polipropileno macroporo tipo 1",
                            "Disección anterior y posterior",
                            "Suturas parciales y tensión nula",
                            "Cierre peritoneal sobre la malla",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Riguroso protocolo de barrera estéril, vestido quirúrgico y preparación vaginal/abdominal combinada para reducir contaminación bacteriana y colonización temprana de la malla en Y.",
                        ),
                        "puntos": [
                            "Se utiliza exclusivamente malla sintética de polipropileno monofilamento macroporosa tipo 1 (tamaño de poro >75 micras), que permite migración de macrófagos, neovascularización e integración fibroblástica reduciendo infección y extrusión frente a mallas multifilamento o microporosas retiradas del uso clínico. El diseño en Y cuenta con una rama anterior, una posterior y un brazo proximal que alcanza el promontorio sacro.",
                            "La disección vesicovaginal se profundiza anteriormente separando la vejiga de la pared vaginal hasta aproximarse al trígono (habitualmente cuatro a seis centímetros o más si hay cistocele), ayudada por manipulación vaginal y llenado vesical intermitente si existe duda. Posteriormente se abre el tabique rectovaginal descendiendo hacia el cuerpo perineal para distribuir equitativamente la tracción sobre ambos compartimentos y evitar rectocele residual.",
                            "Cada hoja de malla se fija con múltiples puntos de espesor parcial (sin atravesar nunca la mucosa vaginal, comprobándolo con tacto vaginal o espéculo) preferentemente con sutura monofilamento de absorción prolongada como polidioxanona, pues las suturas trenzadas permanentes elevan el riesgo de exposición. La tensión final hacia S1 debe ser suave y neutra, elevando el ápice sin tensarlo como cuerda de guitarra.",
                            "Al finalizar la fijación se recomienda cerrar el peritoneo parietal sobre toda la extensión de la malla y sus brazos para aislarla de las asas intestinales. Aunque algunos autores debaten su necesidad absoluta, la peritonización cuidadosa minimiza el riesgo de adherencias firmes, obstrucción intestinal por hernia interna y erosión tardía hacia colon sigmoides o intestino delgado sin añadir morbilidad relevante.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una sacrocolpopexia laparoscópica colocas la sutura proximal en S1 y se desencadena sangrado venoso oscuro rápido proveniente de la zona medial del promontorio. ¿Qué dos errores técnicos debes evitar de inmediato?",
                            "respuesta": "Evitar cauterizar a ciegas con energía monopolar/bipolar profunda y evitar disparar clips o puntos profundos sin visión exacta, pues ambos agrandan la brecha de la vena ilíaca común izquierda o plexo presacro. Aplica presión directa firme sostenida, optimiza exposición y alerta a cirugía vascular.",
                        },
                    },
                    {
                        "titulo": "Histerectomía supracervical concomitante y morcelación segura",
                        "rotulos": [
                            "Supracervical frente a total",
                            "Cúpula total de alto riesgo",
                            "Exclusión de neoplasia uterina",
                            "Extracción en bolsa contenida",
                        ],
                        "puntos": [
                            "Cuando el útero se encuentra in situ sin patología cervical ni endometrial, la histerectomía supracervical concomitante constituye la estrategia preferida frente a la histerectomía total. Conservar un muñón cervical sano proporciona un estroma robusto para anclar la malla y evita abrir la vagina, reduciendo dramáticamente las exposiciones de malla de cinco a diez por ciento en histerectomía total a cifras menores de uno a dos por ciento.",
                            "La histerectomía total simultánea se reserva únicamente para indicaciones específicas como displasia cervical persistente, neoplasia o sangrado patológico que contraindique preservar el cuello. En ese escenario se cierra la cúpula vaginal en doble plano hermético con sutura absorbible procurando alejar el anclaje de la malla de la línea de sutura, evitar electrocauterio térmico excesivo y evaluar terapia estrogénica local.",
                            "Antes de realizar una histerectomía supracervical o conservar el útero (sacrohisteropexia en pacientes que desean fertilidad o preservación uterina tras consejería), es obligatorio descartar malignidad cervical y endometrial mediante citología reciente, ultrasonido transvaginal y biopsia endometrial ante cualquier sangrado anormal o factor de riesgo, para evitar dejar un cáncer inadvertido unido a la malla.",
                            "Dado el riesgo de diseminación intraperitoneal de un leiomiosarcoma uterino oculto advertido por la FDA, el cuerpo uterino extraído en supracervical jamás debe morcelarse de forma libre en cavidad abdominal. Se requiere extracción en bolsa contenida (morcelación eléctrica o manual protegida dentro de endobolsa) o mediante colpotomía posterior o minilaparotomía según el tamaño de la pieza quirúrgica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 51 años sin displasia cervical ni sangrado anormal desea sacrocolpopexia por prolapso uterino estadio III. ¿Qué ventaja ofrece realizar histerectomía supracervical en lugar de total y qué requisito exige extraer el útero?",
                            "respuesta": "La preservación del cérvix evita la apertura vaginal y disminuye significativamente la tasa de exposición protésica (<1–2 % vs 5–10 %). Antes se descarta patología endometrial/cervical y la pieza debe extraerse dentro de bolsa contenida o minilaparotomía evitando morcelación libre.",
                        },
                    },
                    {
                        "titulo": "Evidencia a largo plazo: ensayo CARE y manejo de incontinencia oculta",
                        "rotulos": [
                            "Diseño del ensayo CARE",
                            "Hallazgos anatómicos a 7 años",
                            "Burch profiláctico y SUI",
                            "Evolución de erosión de malla",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Protocolo perioperatorio multimodal de recuperación mejorada: profilaxis antibiótica oportuna, tromboprofilaxis, control analgésico ahorrador de opioides, deambulación temprana y vigilancia de íleo.",
                        ),
                        "puntos": [
                            "El ensayo multicéntrico CARE (Colpopexy and Urinary Reduction Efforts) aleatorizó a mujeres continentes sometidas a sacrocolpopexia abdominal abierta para recibir o no colposuspensión de Burch profiláctica simultánea. Su seguimiento extendido a siete años (Nygaard et al., JAMA 2013) se convirtió en un hito clave para la consejería preoperatoria basada en evidencia realista sobre durabilidad, continencia y eventos protésicos.",
                            "A siete años, la probabilidad estimada de falla compuesta (combinando parámetros anatómicos POP-Q, síntomas de abultamiento o retratamiento) alcanzó entre 34 y 48 % según la definición estricta empleada, aunque la probabilidad de reintervención real por prolapso recurrente se mantuvo muy baja (alrededor de cinco por ciento). Esto demuestra que la pérdida anatómica leve no equivale necesariamente a insatisfacción clínica.",
                            "La realización de Burch profiláctico retrasó y redujo significativamente la aparición de incontinencia urinaria de esfuerzo posoperatoria a largo plazo frente al grupo sin Burch, demostrando que desenmascarar y tratar la incontinencia oculta o potencial reduce secuelas urinarias molestas. En práctica contemporánea se discute añadir Burch o cinta mediouretral (según vía abierta o laparoscópica) de forma compartida e individualizada.",
                            "Un aprendizaje trascendental del estudio CARE fue la acumulación progresiva de erosiones de malla o sutura, cuya probabilidad estimada a siete años alcanzó 10.5 % cuando se utilizaban frecuentemente mallas multifilamento, histerectomía total concomitante y suturas trenzadas permanentes. Esta evidencia impulsó el estándar actual: polipropileno tipo 1 macroporo, histerectomía supracervical preferente y suturas parciales de absorción prolongada.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones tardías de malla, clasificación IUGA/ICS y espondilodiscitis",
                        "rotulos": [
                            "Clasificación IUGA/ICS (categoría-plazo-sitio)",
                            "Exposición vaginal de la malla",
                            "Espondilodiscitis e osteomielitis sacra",
                            "Erosión visceral y vigilancia",
                        ],
                        "puntos": [
                            "La terminología conjunta IUGA/ICS (Haylen et al., 2011) estandariza cualquier complicación de prótesis combinando categoría anatómica (uno a siete: exposición vaginal, infección, dolor, perforación visceral o compromiso sistémico), plazo temporal (plazo 1 <48 horas, plazo 2 de 48 horas a 2 meses, plazo 3 de 2 a 12 meses y plazo 4 >12 meses) y sitio anatómico específico para auditar y comparar resultados clínicos.",
                            "La exposición vaginal moderna de malla en sacrocolpopexia oscila entre 0.5 y 5 % y suele presentarse con sangrado escaso, flujo persistente o dispareunia de pareja. Las exposiciones pequeñas (<5 mm) asintomáticas pueden responder a estrógenos tópicos vaginales; las sintomáticas o extensas exigen escisión transvaginal parcial del segmento expuesto, movilización libre de tensión y cierre en dos planos (o excisión laparoscópica si hay trayecto profundo infectado).",
                            "La complicación infecciosa más grave y potencialmente mortal es la espondilodiscitis u osteomielitis sacra en S1–S2, favorecida por fijación profunda con grapas/tachuelas metálicas o suturas en el disco. Cursa con lumbalgia progresiva severa irradiada, a menudo febrícula o incluso apirexia inicial, elevación de velocidad de sedimentación y proteína C reactiva, y en ocasiones descarga purulenta vaginal; la resonancia magnética lumbosacra con contraste confirma el diagnóstico.",
                            "El tratamiento de la espondilodiscitis requiere manejo multidisciplinario inmediato (uroginecología, columna vertebral e infectología): antibioticoterapia intravenosa dirigida prolongada y retiro completo de la malla con desbridamiento local si existe absceso, trayecto fistuloso o falla médica. De modo similar, la erosión hacia vejiga o recto confirmada por endoscopía demanda resección quirúrgica completa del segmento invadido, reparación en planos e interposición de epiplón. Es buena práctica mantener un registro exacto de lote y dimensiones del implante, además de informar a la paciente qué síntomas de alarma justifican valoración urgente incluso varios años después de la cirugía.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Puntos críticos anatómicos y de seguridad en sacrocolpopexia",
                    "columnas": ["Elemento", "Referencia anatómica / estándar", "Riesgo si se vulnera", "Conducta preventiva / rescate"],
                    "filas": [
                        ["Lig. longitudinal ant.", "Promontorio sacro (S1), evitar disco L5–S1", "Espondilodiscitis / osteomielitis sacra", "Sutura superficial sin grapas profundas; RM ante lumbalgia"],
                        ["Vena ilíaca común izq.", "Medial al promontorio bajo arteria der.", "Hemorragia venosa masiva letal", "Visualizar antes de suturar; presión directa, no cauterio"],
                        ["Arteria/plexo sacro medio", "Línea media anterior de S1", "Sangrado venoso oscuro persistente", "Exposición nítida; hemostáticos o compresión prolongada"],
                        ["Uréter derecho", "Lateral al promontorio en estrecho pélvico", "Lesión térmica o ligadura ureteral", "Abrir peritoneo medial al uréter derecho"],
                        ["Malla en Y", "Polipropileno monofilamento macroporo tipo 1", "Exposición, infección o rigidez vaginal", "Fijación parcial, tensión neutra, peritonización"],
                        ["Histerectomía simultánea", "Supracervical preferida si cérvix sano", "Exposición vaginal 5–10 % (total) / sarcoma", "Excluir neoplasia + extracción en bolsa contenida"],
                    ],
                },
                "banderas_rojas": [
                    "Sangrado venoso oscuro súbito y masivo al disecar o suturar el promontorio (posible laceración de vena ilíaca común izquierda o plexo venoso presacro; jamás cauterizar a ciegas).",
                    "Lumbalgia baja intensa progresiva, fiebre persistente o febrícula y elevación de proteína C reactiva semanas o meses después (espondilodiscitis sacra: solicitar RM lumbosacra urgente).",
                    "Descarga vaginal fétida purulenta o presencia de fístula hacia cúpula en paciente con dolor lumbar (infección ascendente del trayecto protésico hasta el sacro).",
                    "Hematuria persistente, infecciones urinarias recurrentes o expulsión de gas/heces por vagina (erosión vesical o rectal de la malla; requiere endoscopía inmediata).",
                    "Distensión abdominal marcada, vómito biliar e imposibilidad para canalizar gases en el posoperatorio (obstrucción intestinal por hernia interna, íleo o lesión visceral inadvertida).",
                ],
                "perlas": [
                    "La vena ilíaca común izquierda puede colapsarse con el neumoperitoneo y pasar inadvertida; identifícala siempre antes de apoyar la aguja en el promontorio.",
                    "Suturas superficiales al ligamento longitudinal anterior en S1 evitan perforar el disco intervertebral y reducen el riesgo catastrófico de espondilodiscitis.",
                    "Usa exclusivamente malla en Y de polipropileno macroporoso tipo 1, suturas de espesor parcial sin perforar mucosa y tensión neutra sin sobrecorrección.",
                    "Preservar el cérvix mediante histerectomía supracervical disminuye marcadamente la exposición protésica; nunca realices morcelación uterina libre sin bolsa.",
                    "El ensayo CARE demostró que la pérdida anatómica leve a siete años no equivale a reintervención y que Burch profiláctico reduce la IUE tardía.",
                    "Toda lumbalgia progresiva pos-sacrocolpopexia debe asumirse espondilodiscitis hasta demostrar lo contrario mediante resonancia magnética con contraste.",
                ],
            },
            "guion": {
                "entrada": "Entramos al estándar de oro para el prolapso apical complejo: la sacrocolpopexia; una operación de altísima durabilidad donde cada milímetro junto al promontorio sacro define la seguridad vital.",
                "puentes": [
                    "Revisemos primero qué pacientes se benefician y cómo se comparan las rutas abierta, laparoscópica y robótica.",
                    "Ahora memoriza el mapa vascular del promontorio para respetar la vena ilíaca común izquierda.",
                    "Elegida la vía, preparemos la malla en Y tipo 1, la disección bilateral y la tensión neutra.",
                    "Si el útero sigue presente, decide entre supracervical y total protegiendo el cérvix y evitando morcelación libre.",
                    "El seguimiento de siete años del estudio CARE aterriza expectativas reales de éxito e incontinencia.",
                    "Terminamos con la clasificación IUGA/ICS y el diagnóstico rápido de espondilodiscitis sacra.",
                ],
                "cierre": "Volviendo al inicio: la sacrocolpopexia laparoscópica ofrece excelente eje vaginal; respeta la vena ilíaca común izquierda y, ante lumbalgia con elevación de proteína C reactiva, solicita RM lumbosacra urgente por sospecha de espondilodiscitis.",
            },
            "tarjetas": [
                card(1, "¿Cuál es la estructura vascular más letal ubicada medial al promontorio sacro durante una sacrocolpopexia?", "La vena ilíaca común izquierda, que cruza hacia la derecha bajo la arteria ilíaca común derecha y se aplana con el neumoperitoneo."),
                card(2, "¿En qué estructura ligamentaria y nivel vertebral se ancla el brazo proximal de la malla en Y?", "En el ligamento longitudinal anterior sobre la prominencia ventral de S1, con suturas superficiales evitando el disco intervertebral."),
                card(3, "¿Qué estructura retroperitoneal define el límite lateral derecho al iniciar la disección presacra?", "El uréter derecho al cruzar el estrecho pélvico; la incisión peritoneal debe abrirse medial al uréter y lateral al sigmoide."),
                card(4, "¿Qué maniobra inicial correcta corresponde ante hemorragia presacra masiva en laparoscopía o cirugía abierta?", "Aplicar presión directa firme sostenida y llamar a ayuda vascular; nunca cauterizar ni colocar clips profundos a ciegas."),
                card(5, "¿Qué características físicas exige la malla estándar en Y de sacrocolpopexia?", "Polipropileno monofilamento macroporoso tipo 1 (poro >75 µm) que permite integración celular y reduce infección o extrusión."),
                card(6, "¿Por qué se prefieren suturas de espesor parcial de absorción prolongada al fijar la malla a la vagina?", "Evitan atravesar la mucosa vaginal y reducen las tasas de exposición o erosión de malla y sutura comparadas con trenzadas permanentes."),
                card(7, "¿Qué ventaja ofrece la histerectomía supracervical frente a la total durante una sacrocolpopexia?", "Evita la apertura vaginal y conserva el estroma cervical para anclaje, reduciendo la exposición de malla de 5–10 % a <1–2 %."),
                card(8, "¿Qué precaución exige la FDA al extraer el cuerpo uterino tras una histerectomía supracervical?", "Excluir malignidad previa y evitar morcelación libre, realizando extracción en bolsa contenida o minilaparotomía para no diseminar sarcoma oculto."),
                card(9, "¿Qué demostró el ensayo CARE a siete años respecto al Burch profiláctico concomitante?", "Redujo y retrasó significativamente la aparición de IUE posoperatoria en mujeres previamente continentes sometidas a sacrocolpopexia."),
                card(10, "¿Cuál fue la probabilidad acumulada de erosión de malla/sutura a 7 años en la cohorte histórica del CARE?", "Alrededor de 10.5 %, impulsando el abandono de mallas multifilamento y suturas trenzadas permanentes en favor del protocolo actual."),
                card(11, "¿Qué estudio de imagen es el estándar de oro ante sospecha de espondilodiscitis pos-sacrocolpopexia?", "La resonancia magnética de columna lumbosacra con contraste, combinada con evaluación de proteína C reactiva y velocidad de sedimentación."),
                card(12, "¿Qué desventaja específica aumenta el uso de grapas o tachuelas metálicas profundas en S1 frente a suturas?", "Mayor riesgo de perforación del disco intervertebral, osteomielitis sacra y espondilodiscitis refractaria."),
            ],
            "preguntas": [
                preg(1, "Al iniciar la disección del promontorio sacro durante una sacrocolpopexia laparoscópica observas el neumoperitoneo presionando un vaso ancho y aplanado inmediatamente medial y superior al sitio de sutura. ¿De qué estructura se trata?", [
                    ("Arteria uterina derecha", False, "Discurre en la pelvis menor a nivel del istmo uterino."),
                    ("Arteria mesentérica inferior", False, "Se ubica más cefálica e izquierda en el mesocolon."),
                    ("Vena ilíaca común izquierda", True, "Cruza medial al promontorio y se colapsa bajo la presión del neumoperitoneo, representando la lesión vascular más letal."),
                    ("Ligamento redondo derecho", False, "Se origina en el cuerno uterino hacia el canal inguinal."),
                ]),
                preg(2, "¿En qué comparación superan de manera consistente las sacrocolpopexias laparoscópica y robótica a la vía abierta abdominal?", [
                    ("Menor sangrado, dolor posoperatorio y estancia hospitalaria con eficacia similar", True, "Los metaanálisis muestran éxito anatómico equivalente con recuperación perioperatoria mucho más favorable."),
                    ("Mayor tasa de infección de herida quirúrgica", False, "Al contrario, las vías mínimamente invasivas reducen infecciones de herida."),
                    ("Tiempos operatorios siempre inferiores a 30 minutos", False, "Suelen requerir tiempos quirúrgicos iguales o más largos que la vía abierta."),
                    ("Ausencia absoluta de exposición de malla a largo plazo", False, "La exposición depende del material, cierre y técnica cervical."),
                ]),
                preg(3, "¿Qué estrategia quirúrgica respecto al útero disminuye en mayor medida el riesgo de exposición vaginal de malla en una sacrocolpopexia con cérvix sano?", [
                    ("Histerectomía total radical con resección vaginal amplia", False, "Aumenta considerablemente el riesgo de exposición protésica."),
                    ("Histerectomía supracervical concomitante", True, "Conserva el muñón cervical cerrado y evita abrir la vagina, reduciendo la exposición a <1–2 %."),
                    ("Morcelación uterina libre sin evaluación endometrial", False, "Práctica riesgosa y desaconsejada por riesgo de leiomiosarcoma oculto."),
                    ("Fijación de la malla directamente a través de la mucosa vaginal abierta", False, "Contamina y expone directamente la malla."),
                ]),
                preg(4, "¿Qué característica de la malla y la fijación vaginal refleja el estándar contemporáneo para minimizar complicaciones?", [
                    ("Malla microporosa multifilamento con suturas trenzadas permanentes transfixiantes", False, "Asociada a la mayor tasa de infección y erosión."),
                    ("Malla biológica de colágeno no reticulado con sobrecorrección tensa", False, "Ofrece menor durabilidad apical y la sobrecorrección causa dolor y disfunción."),
                    ("Grapas metálicas atravesando el disco L5–S1", False, "Elevan el riesgo de espondilodiscitis sacra."),
                    ("Malla macroporosa monofilamento tipo 1 con suturas parciales de absorción prolongada", True, "Facilita integración celular y evita la perforación mucosa y el anclaje de bacterias en trenzas permanentes."),
                ]),
                preg(5, "Una mujer presenta lumbalgia baja progresiva, febrícula, descarga vaginal purulenta y proteína C reactiva muy elevada cinco meses después de una sacrocolpopexia con tachuelas metálicas. ¿Cuál es el diagnóstico prioritario y estudio de elección?", [
                    ("Contractura lumbar mecánica; solo fisioterapia", False, "Ignora signos claros de infección profunda relacionada con la malla."),
                    ("Recurrencia de cistocele; colocación de pesario", False, "El pesario está contraindicado ante infección activa."),
                    ("Espondilodiscitis / osteomielitis sacra; RM lumbosacra con contraste", True, "Cuadro clásico que exige RM urgente, antibioticoterapia IV prolongada y retiro completo multidisciplinario de la malla."),
                    ("Litiasis renal simple; únicamente hidratación oral", False, "No explica el dolor focal en S1 ni la descarga vaginal purulenta."),
                ]),
                preg(6, "¿Cuál de las siguientes afirmaciones corresponde fielmente al ensayo CARE (Nygaard et al., JAMA 2013) a siete años?", [
                    ("El Burch profiláctico empeoró gravemente la continencia de esfuerzo", False, "Por el contrario, retrasó y redujo la IUE posoperatoria."),
                    ("La tasa de reintervención por prolapso recurrente superó el 50 %", False, "Aunque la falla compuesta anatómica subió a 34–48 %, la reintervención real permaneció cercana al 5 %."),
                    ("No se detectó ningún caso de erosión de malla o sutura", False, "Se registró un 10.5 % acumulado bajo el protocolo histórico del estudio."),
                    ("El Burch profiláctico redujo la IUE tardía y la erosión de malla se acumuló progresivamente", True, "Resumen preciso de ambos hallazgos cardinales a 7 años."),
                ]),
                preg(7, "¿Qué maniobra está estrictamente contraindicada ante un sangrado venoso oscuro rápido proveniente de la zona presacra durante la fijación en S1?", [
                    ("Aplicar cauterio o clips profundos a ciegas en la zona hemorrágica", True, "La energía térmica o clips ciegos desgarran aún más la pared frágil del plexo venoso o de la vena ilíaca común izquierda."),
                    ("Ejercer presión directa sostenida con gasa o torunda", False, "Es la medida inicial salvadora recomendada."),
                    ("Solicitar apoyo inmediato de cirugía vascular y hemoderivados", False, "Es un paso indispensable ante sangrado mayor."),
                    ("Optimizar la visualización del promontorio antes de reparar", False, "Es fundamental controlar con visión clara."),
                ]),
                preg(8, "Según la clasificación conjunta IUGA/ICS (2011) de complicaciones protésicas, ¿qué tres ejes descriptivos ordenan cada evento adverso?", [
                    ("Costo del implante, tipo de anestesia y edad de la paciente", False, "No corresponden a la taxonomía oficial."),
                    ("Categoría anatómica, plazo temporal y sitio específico", True, "Estandariza exposición, perforación, infección o dolor según tiempo transcurrido y localización exacta."),
                    ("Paridad, peso corporal y grado de cistocele", False, "Son factores clínicos, no ejes de clasificación CTS."),
                    ("Marca comercial, longitud de la malla y antibiótico empleado", False, "No conforman los ejes oficiales IUGA/ICS."),
                ]),
            ],
            "caso": {
                "titulo": "Sacrocolpopexia laparoscópica y fiebre lumbar tardía",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 53 años con prolapso de cúpula vaginal recurrente estadio III tras SSLF previa. Mantiene actividad sexual y sin comorbilidad grave. ¿Qué abordaje reconstruye con mayor durabilidad su nivel I?",
                        "opciones": [
                            {"t": "Sacrocolpopexia laparoscópica con malla en Y de polipropileno tipo 1", "ok": True, "ir": "n2", "fb": "Correcto. Estándar más durable en prolapso recurrente de cúpula con recuperación rápida y mínima pérdida hemática."},
                            {"t": "Colpocleisis total sin valorar su deseo sexual", "ok": False, "ir": "n1", "fb": "Contraindicada en paciente sexualmente activa."},
                            {"t": "Colporrafia anterior aislada sin anclaje apical", "ok": False, "ir": "n1", "fb": "No trata el defecto de cúpula y recurre con rapidez."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la disección en el promontorio sacro para fijar el brazo proximal, ¿cuál es el punto de anclaje seguro y qué límite debes identificar antes de dar el primer punto?",
                        "opciones": [
                            {"t": "Disco intervertebral L5–S1 perforándolo con tachuelas profundas", "ok": False, "ir": "n2", "fb": "Factor de riesgo directo para espondilodiscitis y osteomielitis sacra."},
                            {"t": "Ligamento longitudinal anterior sobre S1 superficial, protegiendo vena ilíaca común izq. y uréter der.", "ok": True, "ir": "n3", "fb": "Correcto. Garantiza anclaje firme reduciendo hemorragia catastrófica e infección discal."},
                            {"t": "Pared anterior del recto distal sin abrir peritoneo", "ok": False, "ir": "n2", "fb": "Provocaría perforación rectal y sepsis pélvica."},
                        ],
                    },
                    "n3": {
                        "texto": "A los cuatro meses posoperatorios acude por lumbalgia baja intensa progresiva, febrícula, proteína C reactiva elevada y flujo vaginal escaso. ¿Cuál es la conducta diagnóstica y terapéutica correcta?",
                        "opciones": [
                            {"t": "Indicar AINEs por dos semanas sin estudios de imagen", "ok": False, "ir": "n3", "fb": "Retrasaría el diagnóstico de una infección grave potencialmente letal."},
                            {"t": "Solicitar RM lumbosacra con contraste e interconsulta multidisciplinaria por sospecha de espondilodiscitis", "ok": True, "ir": "fin", "fb": "Excelente. La RM confirma compromiso sacro/discal para iniciar antibiótico IV prolongado y planear retiro completo de malla."},
                            {"t": "Aplicar estrógeno vaginal y repetir evaluación en seis meses", "ok": False, "ir": "n3", "fb": "El estrógeno solo sirve para pequeñas exposiciones asintomáticas sin infección lumbar."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la secuencia: elección durable en recurrencia apical, navegación vascular segura en S1 y detección oportuna de espondilodiscitis con RM contrastada.",
                    },
                },
            },
            "guias": [
                {"nombre": "CARE Trial 7-Year Outcomes (Nygaard et al., JAMA): Abdominal Sacrocolpopexy", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23677313/"},
                {"nombre": "Network meta-analysis: open, laparoscopic and robotic-assisted sacrocolpopexy", "anio": 2021, "url": "https://doi.org/10.1007/s11701-021-01329-x"},
                {"nombre": "Management of Sacrocolpopexy Mesh Complications (Int Urogynecol J)", "anio": 2024, "url": "https://doi.org/10.1007/s00192-024-05955-5"},
                {"nombre": "IUGA/ICS Joint Classification of Prosthesis/Mesh Complications (Haylen et al.)", "anio": 2011, "url": "https://pubmed.ncbi.nlm.nih.gov/21181958/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b4-fistulas-genitourinarias-rectovaginales",
            "numero": 4,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Fístulas genitourinarias y rectovaginales",
            "subtitulo": "Diagnóstico con prueba de doble colorante, cistoscopía y urotomografía, momento óptimo de reparación, técnica de Latzko frente a O'Conor abdominal, colgajo de Martius y epiplón, manejo de fístula rectovaginal según ASCRS 2022 y criterios FIGO/OMS",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Representación quirúrgica de la prueba de doble colorante (azul de metileno frente a fenazopiridina), los anillos de desepitelización concéntrica de la técnica de Latzko sin entrar en vejiga, el abordaje abdominal de O'Conor con epiplón y la rotación del colgajo adiposo de Martius",
            "preguntaInicial": "Diez días después de una histerectomía total laparoscópica una paciente de 44 años comienza con salida continua de orina por vagina acompañada de micciones espontáneas parcialmente conservadas; ¿cómo diferencias una fístula vesicovaginal de una ureterovaginal concomitante, cuánto tiempo esperas antes de operar y cuándo prefieres una reparación de Latzko frente a un abordaje abdominal de O'Conor?",
            "resumen": {
                "intro": "Las fístulas genitourinarias y rectovaginales producen un impacto devastador en la salud física, psicológica y social de la mujer, constituyendo uno de los retos reconstructivos más exigentes de la ginecología quirúrgica. Mientras en entornos urbanos predominan las causas iatrogénicas pos-histerectomía o posradiación, en zonas con acceso limitado persisten las fístulas obstétricas por trabajo de parto obstruido. Para el residente de tercer año, dominar el algoritmo diagnóstico con doble colorante, los principios clásicos de cierre sin tensión, la técnica de Latzko, los colgajos vascularizados y la estratificación rectovaginal define el éxito desde el primer intento.",
                "secciones": [
                    {
                        "titulo": "Etiología, presentación clínica y prueba diagnóstica de doble colorante",
                        "rotulos": [
                            "Causa iatrogénica frente a obstétrica",
                            "Diferencia entre FVV y FUV",
                            "Prueba de doble colorante",
                            "Cistoscopía y urotomografía",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b4-svg-fistulas-latzko",
                            "Resumen de diagnóstico con doble colorante, principios de cierre en planos no superpuestos, técnica de Latzko, O'Conor abdominal, colgajo de Martius y FRV.",
                        ),
                        "puntos": [
                            "En hospitales de referencia mexicanos alrededor de 75 a 80 % de las fístulas vesicovaginales (FVV) son secundarias a histerectomía benigna u oncológica, manifestándose típicamente entre el séptimo y decimocuarto día posoperatorio por necrosis térmica o isquémica tardía. En contraste, las fístulas obstétricas derivan de isquemia prolongada por compresión entre cabeza fetal y pubis durante labor obstruida, generando cicatrización extensa y frecuente compromiso uretral o rectal.",
                            "La FVV típica produce pérdida urinaria continua, indolora y constante tanto de día como de noche; si coexiste con ausencia de micción espontánea sugiere defecto amplio. En cambio, la fístula ureterovaginal (FUV) permite conservar micciones normales porque el uréter contralateral sigue llenando la vejiga, asociándose con frecuencia a dolor en flanco, fiebre o hidronefrosis. Asimismo, una hematuria cíclica sin escape vaginal (síndrome de Youssef) orienta a fístula vesicouterina poscesárea.",
                            "La prueba clásica de tres gasas o tampones con doble colorante se realiza administrando fenazopiridina oral (tiñe la orina renal de color naranja) e instilando azul de metileno diluido o leche estéril en la vejiga mediante sonda Foley. Si se mancha de azul la gasa superior se confirma FVV; si aparece coloración naranja sin azul en la parte alta existe FUV; y si solo se humedece la gasa inferior orienta a incontinencia transuretral.",
                            "Antes de planear cualquier cierre son obligatorias la cistoscopía diagnóstica (define número, tamaño, cercanía a meatos ureterales y trígono, permitiendo biopsia ante antecedente oncológico o radioterapia) y la urotomografía excretora o pielografía retrógrada. Esta evaluación descarta una lesión ureteral concomitante presente en aproximadamente diez a doce por ciento de las FVV pos-histerectomía, evitando reparaciones vaginales incompletas que fracasan inevitablemente.",
                        ],
                    },
                    {
                        "titulo": "Conservador inicial, momento óptimo de reparación y principios quirúrgicos",
                        "rotulos": [
                            "Drenaje temprano en microfístulas",
                            "Ventana de espera posoperatoria",
                            "Reglas de cierre sin tensión",
                            "Cuidados posoperatorios críticos",
                        ],
                        "puntos": [
                            "En FVV agudas muy pequeñas (<3 a 5 mm), no irradiadas y diagnosticadas precozmente, puede intentarse drenaje vesical continuo con sonda Foley de buen calibre durante dos a cuatro semanas junto con control de infección. En fístulas obstétricas frescas, las guías OMS/FIGO enfatizan igualmente la cateterización inmediata porque entre diez y quince por ciento de los microdefectos pueden cerrar espontáneamente al evitar la epitelización del trayecto.",
                            "Si fracasa el drenaje conservador o el defecto es maduro, el momento clásico de reparación aguarda la resolución del edema, necrosis y reacción inflamatoria local: habitualmente ocho a doce semanas tras cirugía ginecológica y seis a doce meses después de radioterapia pélvica. Solo casos excepcionales diagnosticados en menos de 48–72 horas con tejido limpio y sin infección pueden considerarse para cierre inmediato por equipos con alta experiencia.",
                            "Toda reparación exitosa respeta principios universales: exposición quirúrgica óptima, disección amplia para movilizar planos independientes sin comprometer irrigación, cierre hermético en múltiples capas libres de tensión con suturas absorbibles (nunca permanentes trenzadas dentro de vejiga por litiasis), líneas de sutura no superpuestas en planos perpendiculares y comprobación intraoperatoria de hermeticidad instilando azul de metileno o leche estéril.",
                            "Tras la intervención es indispensable mantener drenaje vesical continuo ininterrumpido durante diez a catorce días (y hasta tres semanas en fístulas complejas, uretrales o irradiadas) para evitar sobredistensión que desgarre la sutura. Se añaden antimuscarínicos o agonistas beta-3 para prevenir espasmos vesicales, ablandadores fecales, reposo sexual por seis a ocho semanas y prueba de colorante antes de retirar la sonda (recomendaciones FIGO 2025).",
                        ],
                    },
                    {
                        "titulo": "Técnica vaginal de Latzko frente a reparación abdominal de O'Conor",
                        "rotulos": [
                            "Colpocleisis parcial de Latzko",
                            "Reparación vaginal por planos",
                            "Bivalvación vesical de O'Conor",
                            "Cuándo indicar reimplante ureteral",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principio de sutura en planos escalonados no superpuestos con tensión cero y respeto a los bordes vasculares para asegurar hermeticidad de primera intención en cierres fistulosos.",
                        ),
                        "puntos": [
                            "La técnica de Latzko (colpocleisis parcial alta) es el procedimiento vaginal de elección para FVV pequeñas o medianas de cúpula pos-histerectomía, logrando tasas de curación mayores de 90 a 95 %. Consiste en desepitelizar de forma concéntrica una elipse de mucosa vaginal de 1.5 a 2 cm alrededor del orificio sin resecar el trayecto fistuloso ni abrir la vejiga, cerrando la capa fibromuscular en tres o cuatro planos imbricados.",
                            "Al no penetrar la mucosa vesical ni resecar los bordes, el procedimiento de Latzko causa sangrado mínimo, respeta la capacidad vesical y permite que el urotelio cubra rápidamente la cara interna sin hematuria grave. Su acortamiento vaginal es mínimo (uno a dos centímetros), preservando habitualmente la función sexual; no obstante, está contraindicada cuando la fístula involucra el trígono, los meatos ureterales o es secundaria a neoplasia o radiación amplia.",
                            "Las fístulas vesicovaginales bajas, de cuello vesical o uretrales se reparan habitualmente por vía transvaginal en planos clásicos (separación amplia vejiga-vagina, cierre independiente sin tensión de fascia vesical y mucosa vaginal). En contraste, cuando el defecto es alto e inaccesible por vagina rígida o estrecha, se asocia a capacidad vesical reducida o requiere cirugía intraabdominal simultánea, se elige el abordaje abdominal.",
                            "La técnica de O'Conor (abierta, laparoscópica o asistida por robot) realiza una cistotomía media que bivalva verticalmente la vejiga hasta alcanzar el trayecto fistuloso. Tras separar ampliamente la pared vesical de la vaginal y resecar el tejido necrótico o cicatrizal, ambas vísceras se cierran de forma independiente e intercalando epiplón mayor; resulta indispensable cuando se requiere reimplante ureteral (ureteroneocistostomía) por proximidad o compromiso de un meato.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 46 años con antecedente de histerectomía abdominal hace tres meses presenta FVV única de 6 mm en el vértice de cúpula vaginal, a 3 cm de ambos meatos ureterales, con urotomografía normal. ¿Qué técnica ofrece >90 % de éxito con menor morbilidad?",
                            "respuesta": "Reparación transvaginal mediante técnica de Latzko (colpocleisis parcial alta): desepitelización concéntrica de mucosa vaginal sin entrar en vejiga ni resecar el trayecto, cierre en tres a cuatro planos imbricados y drenaje vesical continuo.",
                        },
                    },
                    {
                        "titulo": "Colgajos de interposición vascularizada: Martius, epiplón y gracilis",
                        "rotulos": [
                            "Colgajo adiposo de Martius",
                            "Colgajo en J de epiplón mayor",
                            "Colgajo muscular de gracilis",
                            "Indicaciones de tejido interpuesto",
                        ],
                        "puntos": [
                            "El colgajo de Martius es un pedículo fibroadiposo del músculo/cojín bulbocavernoso obtenido del labio mayor, irrigado principalmente en su base posterior por ramas de la arteria pudenda interna (arteria perineal) o en su base anterior por la pudenda externa. Se tuneliza subcutáneamente bajo la pared vaginal para interponerse entre la sutura vesical o rectal y la vaginal, rellenando espacio muerto y aportando neovascularización saludable.",
                            "En el abordaje abdominal o laparoscópico (O'Conor), el colgajo en J de epiplón mayor movilizado sobre el arco gastroepiploico derecho o izquierdo constituye el material de interposición más versátil y robusto. Su abundante red linfática y vascular favorece la cicatrización, absorbe secreciones, sella microfugas tempranas y mantiene separadas definitivamente la vejiga y la vagina, elevando sustancialmente la probabilidad de curación en reparaciones complejas.",
                            "Cuando existe radioterapia pélvica intensa, múltiples fallas quirúrgicas previas, enfermedad de Crohn grave o necrosis extensa con pérdida tisular perineal, el tejido local y labial suele estar deteriorado. En esos escenarios se recurre al colgajo muscular de gracilis transpuesto desde la cara medial del muslo, cuyo volumen muscular bien irrigado permite cubrir defectos amplios rectovaginales o vesicovaginales y mejorar la reconstrucción funcional.",
                            "El uso selectivo de colgajos de interposición no reemplaza una disección limpia ni un cierre libre de tensión, pero resulta obligatorio en tres situaciones: fístulas recurrentes tras uno o más intentos fallidos, defectos posradiación con pobre microcirculación y fístulas que involucran el cuello vesical, la uretra o el tabique rectovaginal alto. En FVV simples primarias tratadas con Latzko no suele requerirse colgajo adicional.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el rescate de una FVV recurrente tras radioterapia pélvica para cáncer cervicouterino, la mucosa local luce pálida y fibrótica. ¿Qué dos principios adicionales debes exigir antes y durante la reparación?",
                            "respuesta": "Tomar biopsia obligatoria para descartar recurrencia tumoral y esperar 6–12 meses posradiación; además, interponer obligatoriamente tejido sano no irradiado altamente vascularizado (colgajo de epiplón abdominal, Martius o músculo gracilis) con drenaje prolongado de hasta tres semanas.",
                        },
                    },
                    {
                        "titulo": "Fístulas rectovaginales (FRV): estratificación y manejo según ASCRS 2022",
                        "rotulos": [
                            "Simple frente a compleja",
                            "Valoración del esfínter anal",
                            "Avance endorrectal frente a esfinteroplastia",
                            "Estrategia en Crohn y radiación",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Evaluación diagnóstica multimodal estructurada integrando historia clínica, exploración física dirigida, pruebas endoscópicas, ultrasonido endoanal e imagen por resonancia magnética en casos complejos.",
                        ),
                        "puntos": [
                            "La guía ASCRS 2022 clasifica las fístulas rectovaginales en simples (bajas, diámetro <2.5 cm, de origen obstétrico o traumático, sin enfermedad inflamatoria ni radiación) y complejas (altas, >2.5 cm, recurrentes o asociadas a Crohn, neoplasia o radioterapia). El diagnóstico integra anoscopía, examen con espéculo, enema de azul de metileno con gasa vaginal y resonancia magnética pélvica en casos complejos o recurrentes.",
                            "La exploración con ultrasonido endoanal resulta decisiva antes de reparar cualquier FRV obstétrica porque identifica defectos ocultos o francos del esfínter anal externo e interno coexistentes hasta en la mitad de los casos. Reparar solo la mucosa vaginal ignorando un esfínter lesionado deja incontinencia fecal persistente y eleva drásticamente el riesgo de recidiva temprana; jamás debe ejecutarse una fistulotomía simple destructiva.",
                            "En la FRV simple baja con esfínter íntegro se prefiere el colgajo de avance endorrectal transanal o reparación en planos transvaginal (eventualmente reforzada con Martius). Cuando existe lesión esfinteriana obstétrica o incontinencia fecal asociada, el estándar es la esfinteroplastia de superposición combinada con reconstrucción del cuerpo perineal y episioproctotomía en capas independientes libres de tensión.",
                            "Las FRV complejas por enfermedad de Crohn exigen controlar primero la inflamación rectal activa con terapia médica biológica (como anti-TNF) antes de intentar cierre quirúrgico; de persistir actividad grave o en fístulas posradiación o múltiples fallas se valora derivación fecal temporal (ileostomía o colostomía en asa) seguida de colgajo de gracilis, procedimiento de Turnbull-Cutait modificado o resección colorrectal.",
                        ],
                    },
                    {
                        "titulo": "Seguimiento estandarizado FIGO/OMS e incontinencia posreparación",
                        "rotulos": [
                            "Separar cierre y continencia",
                            "Incontinencia residual (POFRI)",
                            "Prevención obstétrica futura",
                            "Rehabilitación integral",
                        ],
                        "puntos": [
                            "Las recomendaciones de buenas prácticas FIGO 2025 para evaluar desenlaces tras cirugía de FVV prohíben reportar simplemente éxito global sin diferenciar estado anatómico de continencia funcional. Es obligatorio documentar con claridad mediante prueba de colorante previo al retiro de sonda si la fístula está cerrada y seca, cerrada pero con incontinencia residual, o abierta con falla de cierre, evitando dar altas prematuras sin tratamiento.",
                            "Entre diez y treinta por ciento de las pacientes con fístula obstétrica cerrada con éxito anatómico sufren incontinencia urinaria persistente posreparación (POFRI), habitualmente por daño severo del mecanismo esfinteriano uretral, pérdida de longitud uretral o vejiga fibrosa de baja capacidad. Su manejo exige estudio urodinámico, rehabilitación del piso pélvico y consejería especializada antes de considerar cabestrillo fascial autólogo o reconstrucción uretral.",
                            "Tanto las directrices de la OMS como de FIGO establecen una regla obstétrica categórica: toda mujer que ha sido sometida a reparación exitosa de una fístula obstétrica o de una fístula genitourinaria o rectovaginal compleja debe recibir consejería formal sobre planificación familiar y parto por cesárea programada en cualquier embarazo futuro. Permitir un trabajo de parto vaginal expone a rotura devastadora y recidiva refractaria.",
                            "La rehabilitación integral aborda además secuelas psicosociales graves como estigmatización, depresión, dispareunia por estenosis cicatrizal y deterioro nutricional. El seguimiento multidisciplinario a mediano plazo junto con fisioterapia pélvica suave, apoyo psicológico, control de anemia o desnutrición y manejo de infecciones urinarias recurrentes cierra la brecha entre un cierre anatómico en quirófano y la reintegración plena a la vida diaria.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Abordaje comparativo de fístulas genitourinarias y rectovaginales",
                    "columnas": ["Escenario clínico", "Estudio / clave", "Técnica quirúrgica preferida", "Interposición / nota crítica"],
                    "filas": [
                        ["FVV pequeña alta pos-histerect.", "Doble colorante + urotac + cisto", "Latzko vaginal (colpocleisis alta)", "Sin entrar a vejiga; éxito >90–95 %"],
                        ["FVV cercana a meato ureteral", "Cistoscopía + urotomografía", "O'Conor abdominal/lap + reimplante", "Colgajo en J de epiplón mayor"],
                        ["FVV aguda <3–5 mm no irradiada", "Confirmar ausencia de FUV", "Drenaje Foley continuo 2–4 semanas", "Cierre espontáneo ~10–15 %"],
                        ["FVV/FRV recurrente o irradiada", "Biopsia obligatoria (descartar Ca)", "Reparación diferida (6–12 m pos-RT)", "Colgajo Martius, epiplón o gracilis"],
                        ["FRV baja simple + esfínter sano", "Ultrasonido endoanal + anoscopía", "Avance endorrectal o cierre vaginal", "Nunca fistulotomía simple destructiva"],
                        ["FRV obstétrica + defecto esfínter", "USG endoanal / RM pélvica", "Esfinteroplastia superpuesta + perineo", "Futuro parto por cesárea programada"],
                    ],
                },
                "banderas_rojas": [
                    "Salida continua de orina por vagina acompañada de dolor en flanco, fiebre y micciones parcialmente conservadas (sospechar fístula ureterovaginal con hidronefrosis y posible sepsis urinaria).",
                    "Fístula vesicovaginal o rectovaginal en paciente con antecedente oncológico pélvico o radioterapia (obligatorio tomar biopsia de bordes para excluir recurrencia tumoral antes de reparar).",
                    "Obstrucción o acodamiento de sonda Foley posreparación con dolor suprapúbico agudo (la sobredistensión vesical rasga la línea de sutura fresca; irrigar o recalibrar de inmediato).",
                    "Secreción purulenta, fiebre persistente o dehiscencia en paciente con FRV por Crohn activo sin tratamiento biológico previo (alto riesgo de fracaso séptico y extensión perineal).",
                    "Inicio de trabajo de parto vaginal en embarazada con antecedente de reparación de fístula obstétrica o rectovaginal compleja (riesgo extremo de recidiva catastrófica; cesárea obligatoria).",
                ],
                "perlas": [
                    "En toda FVV pos-histerectomía descarta una fístula ureterovaginal concomitante (10–12 %): nunca omitas urotomografía ni prueba de doble colorante.",
                    "La técnica de Latzko triunfa porque desepiteliza concéntricamente la vagina sin resecar el trayecto ni abrir la mucosa vesical.",
                    "Cuando la FVV involucra o roza un meato ureteral, la vía abdominal de O'Conor permite bivalvar vejiga, reimplantar uréter e interponer epiplón.",
                    "El drenaje vesical continuo sin interrupciones por 10 a 21 días y los antimuscarínicos contra espasmos protegen la integridad de la sutura tanto como la técnica.",
                    "Antes de operar cualquier FRV obstétrica realiza ultrasonido endoanal: reparar solo el tabique dejando roto el esfínter asegura fracaso funcional.",
                    "Diferencia siempre cierre anatómico de continencia funcional (FIGO 2025) y exige cesárea programada en gestaciones posteriores a reparación exitosa.",
                ],
            },
            "guion": {
                "entrada": "Hoy abordamos uno de los escenarios más trascendentes de la urología ginecológica: las fístulas genitourinarias y rectovaginales, donde el éxito suele ganarse en el primer intento respetando principios clásicos.",
                "puentes": [
                    "Empezamos con el diagnóstico fino usando doble colorante para no pasar por alto el uréter.",
                    "Definido el trayecto, repasamos cuándo drenar con sonda y cuándo respetar la ventana de espera.",
                    "Comparamos ahora la sencillez efectiva de Latzko con la versatilidad abdominal de O'Conor.",
                    "Si el tejido está cicatrizado o irradiado, revisemos Martius, epiplón y músculo gracilis.",
                    "Pasamos al tabique posterior con la clasificación ASCRS 2022 para fístulas rectovaginales.",
                    "Cerramos con la evaluación separada de cierre y continencia según FIGO 2025 y OMS.",
                ],
                "cierre": "Volviendo al inicio: con micciones conservadas y pérdida continua sospecha fístula ureterovaginal además de FVV; ejecuta doble colorante y urotomografía, espera 8–12 semanas posquirúrgicas y elige Latzko si está lejos de meatos u O'Conor si requiere reimplante.",
            },
            "tarjetas": [
                card(1, "¿Qué resultado indica una prueba de doble colorante positiva para fístula ureterovaginal?", "Tinción naranja por fenazopiridina oral en la gasa vaginal superior sin coloración azul del azul de metileno instilado en vejiga."),
                card(2, "¿Por qué es obligatoria una urotomografía antes de reparar una FVV pos-histerectomía?", "Para descartar una lesión o fístula ureterovaginal concomitante, presente hasta en 10 a 12 % de los casos."),
                card(3, "¿Qué caracteriza clínicamente al síndrome de Youssef?", "Fístula vesicouterina poscesárea manifestada por menouria (hematuria cíclica), amenorrea y usual ausencia de incontinencia urinaria vaginal."),
                card(4, "¿Cuál es la ventana clásica de espera antes de reparar una FVV posquirúrgica frente a una posradiación?", "Habitualmente 8 a 12 semanas tras cirugía ginecológica benigna y 6 a 12 meses después de radioterapia pélvica."),
                card(5, "¿Cuál es el principio distintivo de la técnica vaginal de Latzko para FVV de cúpula?", "Desepitelización concéntrica de mucosa vaginal alrededor del orificio sin resecar el trayecto ni abrir la mucosa vesical."),
                card(6, "¿Cuándo se indica el abordaje abdominal de O'Conor en vez de Latzko?", "En FVV cercanas al trígono o meatos ureterales que requieren reimplante ureteral, vagina estrecha/inaccesible o capacidad vesical reducida."),
                card(7, "¿Qué irrigación sustenta principalmente al colgajo adiposo labial de Martius?", "Ramas de la arteria pudenda interna (arteria perineal) en su base posterior, o arteria pudenda externa si se basa anteriormente."),
                card(8, "¿Qué maniobra previa es obligatoria antes de reparar una fístula en paciente con cáncer o radioterapia previa?", "Tomar biopsia de los bordes fistulosos para descartar recurrencia maligna antes de planear el cierre."),
                card(9, "¿Qué estudio es esencial antes de operar una fístula rectovaginal obstétrica según ASCRS 2022?", "Ultrasonido endoanal para detectar defectos coexistentes del esfínter anal externo o interno."),
                card(10, "¿Por qué está contraindicada la fistulotomía simple en una fístula rectovaginal baja?", "Porque secciona el mecanismo esfinteriano anal provocando incontinencia fecal grave."),
                card(11, "¿Qué requisito antecede a la cirugía en una fístula rectovaginal asociada a enfermedad de Crohn?", "Controlar primero la inflamación rectal activa con tratamiento médico (biológicos anti-TNF) antes de intentar cierre quirúrgico."),
                card(12, "¿Qué vía de nacimiento recomiendan OMS y FIGO en embarazos posteriores a reparación de fístula obstétrica?", "Cesárea programada obligatoria para evitar rotura y recidiva catastrófica durante el trabajo de parto vaginal."),
            ],
            "preguntas": [
                preg(1, "Una paciente refiere salida continua de orina por vagina 11 días después de una histerectomía abdominal, pero continúa realizando micciones espontáneas. En la prueba de tres tampones la gasa superior se tiñe naranja sin color azul. ¿Qué sospechas?", [
                    ("Fístula ureterovaginal", True, "El color naranja (fenazopiridina renal) en el fondo superior sin azul vesical confirma comunicación directa del uréter con la vagina."),
                    ("Incontinencia de esfuerzo transuretral", False, "Mancharía húmeda la gasa inferior y no de forma continua por el techo."),
                    ("Fístula vesicovaginal pura", False, "Tiñe de azul intenso la gasa superior."),
                    ("Infección urinaria no complicada", False, "No explica el escape continuo ni el patrón naranja selectivo."),
                ]),
                preg(2, "¿En qué consiste exactamente la ventaja técnica del procedimiento de Latzko frente a una escisión fistulosa convencional?", [
                    ("Utiliza malla sintética de polipropileno sobre la vejiga", False, "Las mallas están contraindicadas en reparaciones de fístula."),
                    ("Exige siempre bivalvar completamente la vejiga por laparotomía", False, "Esa descripción corresponde al abordaje de O'Conor."),
                    ("Desepiteliza mucosa vaginal en anillos sin entrar en vejiga ni resecar el trayecto", True, "Minimiza sangrado, conserva capacidad vesical y logra >90–95 % de curación en FVV altas simples."),
                    ("Se realiza únicamente con antibiótico oral sin suturas", False, "Es un procedimiento quirúrgico de cierre en múltiples capas."),
                ]),
                preg(3, "Una FVV de 1.5 cm está situada exactamente sobre el borde del meato ureteral derecho tras histerectomía radical. ¿Qué vía quirúrgica es más apropiada?", [
                    ("Drenaje con sonda Foley por cinco días", False, "Insuficiente para un defecto grande junto al meato."),
                    ("Abordaje abdominal/laparoscópico de O'Conor con reimplante ureteral e interposición de epiplón", True, "Permite visualizar ambos meatos, reimplantar el uréter derecho sin obstruirlo y separar las vísceras con epiplón."),
                    ("Colpocleisis de Le Fort sin explorar uréteres", False, "Arriesga atrapar o bloquear el meato ureteral derecho."),
                    ("Cauterización superficial ambulatoria del orificio vaginal", False, "Inútil y capaz de agrandar la necrosis."),
                ]),
                preg(4, "¿Qué estructura anatómica aporta el colgajo de Martius utilizado para reforzar fístulas uretrovaginales o rectovaginales complejas?", [
                    ("Músculo recto abdominal tunelizado", False, "Ese sería el colgajo miocutáneo VRAM."),
                    ("Epiplón gastrocólico pasado por vía transrectal", False, "El epiplón se emplea en vía abdominal/laparoscópica."),
                    ("Fascia lata tomada de la pantorrilla", False, "La fascia lata se usa en cabestrillo pubovaginal, no como colgajo Martius."),
                    ("Tejido fibroadiposo bulbocavernoso del labio mayor", True, "Se moviliza conservando su pedículo pudendo interno posterior o externo anterior para interponer tejido vascularizado."),
                ]),
                preg(5, "Paciente con antecedente de radioterapia pélvica hace dos años acude con FVV confirmada. Además de planear un colgajo de interposición, ¿qué medida es indispensable antes del cierre?", [
                    ("Reparar de inmediato en 24 horas sin estudios", False, "En tejidos irradiados debe descartarse neoplasia y garantizar vascularización adecuada."),
                    ("Tomar biopsia de los bordes para descartar recurrencia tumoral", True, "Toda fístula tras cáncer o radiación exige descartar neoplasia activa antes de reconstruir."),
                    ("Usar suturas trenzadas permanentes intravesicales", False, "Generan litiasis vesical e infección crónica."),
                    ("Retirar la sonda Foley a las 12 horas posoperatorias", False, "Requiere drenaje prolongado de hasta 3 semanas."),
                ]),
                preg(6, "Según ASCRS 2022, una mujer con FRV obstétrica baja de 1 cm e incontinencia fecal parcial a gases y heces líquidas presenta en el ultrasonido endoanal un defecto del esfínter anal externo. ¿Qué procedimiento es de elección?", [
                    ("Fistulotomía simple con puesta a plano", False, "Contraindicada porque destruye aún más el esfínter anal."),
                    ("Taponamiento vaginal indefinido con gasas estériles", False, "Solo paliativo temporal sin curación."),
                    ("Esfinteroplastia de superposición con reconstrucción perineal en capas", True, "Corrige simultáneamente el trayecto fistuloso y el defecto esfinteriano restaurando la continencia."),
                    ("Histerectomía vaginal profiláctica aislada", False, "No trata ni la fístula ni el esfínter."),
                ]),
                preg(7, "¿Qué cuidado posoperatorio es más crítico durante las primeras dos semanas tras reparar una FVV compleja para evitar dehiscencia?", [
                    ("Asegurar drenaje vesical continuo ininterrumpido y controlar espasmos", True, "Evita tensión mecánica sobre las capas reparadas y permite cicatrización hermética."),
                    ("Mantener la sonda Foley cerrada intermitentemente para ejercitar vejiga", False, "La distensión vesical rasga la línea de sutura recién construida."),
                    ("Iniciar relaciones sexuales a los diez días para evitar estenosis", False, "Se exige reposo pélvico de seis a ocho semanas."),
                    ("Retirar la sonda en cuanto la orina aclare a las 24 horas", False, "Debe mantenerse 10–14 días (hasta 21 días en casos complejos)."),
                ]),
                preg(8, "De acuerdo con las recomendaciones FIGO 2025 tras cirugía de fístula vesicovaginal, ¿cómo debe documentarse el desenlace al alta?", [
                    ("Solo como exitoso si la paciente afirma sentirse satisfecha", False, "Puede pasar por alto fuga residual o fístula persistente."),
                    ("Omitiendo toda prueba diagnóstica tras retirar la sonda", False, "Se recomienda verificación objetiva con prueba de colorante antes del alta."),
                    ("Autorizando parto vaginal en futuros embarazos si el cierre fue hermético", False, "Todo embarazo futuro requiere cesárea programada."),
                    ("Separando estado anatómico de cierre y presencia de incontinencia residual mediante prueba de colorante", True, "Permite identificar y tratar la incontinencia posreparación (POFRI) en vez de encubrirla."),
                ]),
            ],
            "caso": {
                "titulo": "Fístula pos-histerectomía: diagnóstico y selección quirúrgica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 47 años consulta doce días después de histerectomía laparoscópica por salida continua de líquido claro por vagina; mantiene además alguna micción espontánea y leve molestia lumbar derecha. ¿Qué combinación diagnóstica inicial solicitas?",
                        "opciones": [
                            {"t": "Cauterizar el muñón vaginal de inmediato en consultorio", "ok": False, "ir": "n1", "fb": "Peligroso e ineficaz sin saber la anatomía del trayecto ni descartar lesión ureteral."},
                            {"t": "Prueba de doble colorante, cistoscopía y urotomografía excretora", "ok": True, "ir": "n2", "fb": "Correcto. Distingue FVV de FUV concomitante (10–12 %) y define ubicación exacta respecto a meatos."},
                            {"t": "Solo cultivo vaginal y óvulos de metronidazol", "ok": False, "ir": "n1", "fb": "Ignora el diagnóstico evidente de fístula urinaria posquirúrgica."},
                        ],
                    },
                    "n2": {
                        "texto": "Se confirma FVV única de 7 mm en cúpula vaginal, a 3.5 cm de ambos meatos, con urotomografía normal y sin infección activa. A las dos semanas el drenaje con Foley no logra cerrarla. ¿Cuál es el siguiente paso óptimo?",
                        "opciones": [
                            {"t": "Programar reparación transvaginal de Latzko tras 8–12 semanas de desinflamación", "ok": True, "ir": "n3", "fb": "Excelente. Latzko ofrece >90–95 % de curación con mínima morbilidad en esta localización alta lejos del trígono."},
                            {"t": "Ejecutar cistectomía total con derivación intestinal", "ok": False, "ir": "n2", "fb": "Completamente desproporcionado para una FVV simple pos-histerectomía."},
                            {"t": "Reparar con malla sintética transvaginal en doble capa", "ok": False, "ir": "n2", "fb": "Las mallas sintéticas están contraindicadas en reparaciones de fístula."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras un cierre de Latzko impecable con prueba de azul hermética, ¿cómo manejas las primeras dos semanas posoperatorias?",
                        "opciones": [
                            {"t": "Retirar la sonda Foley al día siguiente y reiniciar actividad física completa", "ok": False, "ir": "n3", "fb": "Incrementa drásticamente el riesgo de distensión vesical y dehiscencia."},
                            {"t": "Drenaje vesical continuo 10–14 días, antimuscarínico para espasmos y prueba de colorante antes del retiro", "ok": True, "ir": "fin", "fb": "Correcto. Garantiza cicatrización sin tensión y documenta objetivamente cierre y continencia (FIGO 2025)."},
                            {"t": "Realizar pinzamiento intermitente de la sonda cada cuatro horas", "ok": False, "ir": "n3", "fb": "El llenado intermitente somete la sutura a presión indeseable."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la ruta clínica: exclusión de FUV concomitante, técnica vaginal de Latzko en el momento oportuno y protección posoperatoria estricta según FIGO.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCRS Clinical Practice Guidelines: Anorectal Abscess, Fistula-in-Ano, and Rectovaginal Fistula", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35732009/"},
                {"nombre": "FIGO Good Practice Recommendations: Assessing Outcomes Following Vesicovaginal Fistula Surgery", "anio": 2025, "url": "https://pubmed.ncbi.nlm.nih.gov/39569762/"},
                {"nombre": "WHO Guideline: Obstetric Fistula — Guiding Principles for Clinical Management (de Bernis)", "anio": 2007, "url": "https://pubmed.ncbi.nlm.nih.gov/17880979/"},
                {"nombre": "EAU Guidelines on Non-neurogenic Female LUTS (incluye fístulas urogenitales)", "anio": 2024, "url": "https://uroweb.org/guideline/non-neurogenic-female-luts/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b4-disfuncion-miccional-vh-dolor-pelvico",
            "numero": 5,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Disfunción miccional posoperatoria, vejiga hiperactiva refractaria y dolor pélvico crónico",
            "subtitulo": "Retención urinaria posoperatoria y liberación temprana de cinta, paradigma AUA/SUFU 2024 en vejiga hiperactiva refractaria (toxina botulínica 100 U frente a neuromodulación sacra y ensayo ROSETTA), cistitis intersticial AUA 2022 con lesiones de Hunner y dolor pélvico crónico multidisciplinario",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo integrado de manejo posoperatorio y funcional: prueba de vaciamiento con llenado retrógrado, aflojamiento precoz de cinta frente a uretrolisis, menú AUA/SUFU 2024 (toxina botulínica intravesical, PTNS y neuromodulación en S3) y enfoque fenotípico del dolor pélvico crónico",
            "preguntaInicial": "Una mujer de 55 años operada de TVT hace diez días presenta chorro débil, residuo posmiccional persistente de 280 mL y dos intentos fallidos de retiro de sonda; ¿cuál es la ventana de oro para aflojar la cinta preservando continencia? En paralelo, ¿qué dosis de toxina botulínica intravesical corresponde a la vejiga hiperactiva idiopática refractaria frente al estudio ROSETTA y qué hallazgo cistoscópico cambia el manejo de la cistitis intersticial?",
            "resumen": {
                "intro": "El éxito integral en cirugía uroginecológica no culmina al cerrar la mucosa vaginal, sino cuando la paciente logra vaciamiento vesical eficiente, control de la urgencia y ausencia de dolor pélvico incapacitante. Para el residente de tercer año, saber cuándo aflojar una cinta obstructiva antes de la fibrosis, abandonar la antigua escalera rígida en favor del menú compartido AUA/SUFU 2024 y fenotipar correctamente el síndrome de vejiga dolorosa o la disfunción miofascial permite rescatar casos complejos evitando cirugías innecesarias y daño renal obstructivo.",
                "secciones": [
                    {
                        "titulo": "Disfunción miccional posoperatoria, prueba de llenado y rescate de cinta",
                        "rotulos": [
                            "Criterios de prueba de vaciamiento",
                            "Manejo inicial conservador",
                            "Aflojamiento precoz (7–14 días)",
                            "Uretrolisis tardía y diagnóstico",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b4-svg-disfuncion-vh-dolor",
                            "Resumen de criterios de retención posoperatoria, paradigma AUA/SUFU 2024 para vejiga hiperactiva refractaria, ROSETTA y fenotipificación del dolor pélvico crónico.",
                        ),
                        "puntos": [
                            "La retención urinaria transitoria ocurre en cinco a veinte por ciento de las pacientes tras cabestrillos o cirugía de prolapso. La prueba activa de vaciamiento por llenado retrógrado (instilar 300 mL de solución estéril, retirar sonda y medir volumen evacuado y residuo posmiccional) es ágil y reproducible; suele considerarse aprobada si evacua >=200 mL (o dos tercios del volumen) con residuo <100–150 mL.",
                            "Durante los primeros días posoperatorios, ante falla de vaciamiento deben descartarse causas reversibles: infección urinaria, dolor intenso, estreñimiento grave, edema periuretral o hematoma. El tratamiento inicial incluye tranquilización, analgesia multimodal (evitando opioides innecesarios y evitando tramadol en pacientes lactantes por alerta FDA 2017) y drenaje mediante autocateterismo intermitente limpio o sonda Foley en reposo durante tres a siete días.",
                            "Cuando persiste retención obstructiva franca más allá de siete a catorce días tras colocar una cinta mediouretral, existe una ventana de oro crítica antes de la integración fibroblástica firme: el aflojamiento o tracción inferior suave de la cinta en quirófano (sin cortarla) resuelve la obstrucción conservando la continencia en cerca de 70 a 80 % de los casos, superando ampliamente los resultados de una intervención tardía.",
                            "Pasadas cuatro a seis semanas la cinta suele estar fija por fibrosis; en retención persistente o síntomas obstructivos refractarios se solicita uroflujometría (flujo máximo <12–15 mL/s), cistoscopía para descartar erosión o estenosis y urodinamia de presión-flujo para distinguir obstrucción real (alta presión del detrusor con bajo flujo) de detrusor hipoactivo. Si hay obstrucción se indica incisión de cinta o uretrolisis asumiendo 15–25 % de IUE recurrente. Durante el seguimiento se monitoriza de cerca la resolución sintomática y el residuo posmiccional mediante ultrasonido vesical para evitar que una obstrucción persistente evolucione hacia descompensación detrusora crónica.",
                        ],
                    },
                    {
                        "titulo": "Vejiga hiperactiva refractaria: nuevo menú compartido AUA/SUFU 2024",
                        "rotulos": [
                            "Adiós a la escalera rígida",
                            "Exclusión de causas secundarias",
                            "Antimuscarínicos frente a beta-3",
                            "Estimulación tibial (PTNS)",
                        ],
                        "puntos": [
                            "La guía AUA/SUFU 2024 sobre vejiga hiperactiva idiopática sustituyó la antigua jerarquía escalonada obligatoria por un menú flexible de opciones agrupadas por invasividad, seleccionado mediante decisión compartida según metas, comorbilidades y tolerabilidad. Así, una paciente informada con impacto grave puede avanzar sin demoras burocráticas innecesarias a terapias mínimamente invasivas cuando el manejo conductual o farmacológico resulta inadecuado o intolerable.",
                            "Antes de etiquetar cualquier cuadro como refractario resulta obligatorio descartar causas tratables o peligrosas: infección urinaria oculta, hematuria o neoplasia urotelial, prolapso avanzado obstructivo, litiasis vesical, retención crónica con rebosamiento, cuerpo extraño o malla erosionada, enfermedad neurológica y poliuria nocturna o diabetes descompensada. Solicitar residuo posmiccional, examen general de orina y diario miccional evita escalar terapias equivocadas.",
                            "En farmacoterapia, los antimuscarínicos (solifenacina, tolterodina, darifenacina) son eficaces pero se restringen por sequedad bucal, estreñimiento, glaucoma de ángulo cerrado y riesgo comprobado de deterioro cognitivo o demencia asociado a carga anticolinérgica acumulada en adultas mayores. Los agonistas beta-3 (mirabegrón, vibegrón) ofrecen tolerabilidad superior sin efecto cognitivo, exigiendo vigilar presión arterial cuando se emplea mirabegrón en hipertensión descontrolada.",
                            "Entre las terapias mínimamente invasivas destaca la estimulación percutánea del nervio tibial posterior (PTNS), aplicada en doce sesiones semanales de treinta minutos más mantenimiento mensual. Aunque exige constancia en clínica, carece prácticamente de riesgo de retención urinaria, infección o implantes permanentes, constituyendo una alternativa valiosa en mujeres mayores, polimedicadas o reacias al autocateterismo intermitente.",
                        ],
                    },
                    {
                        "titulo": "Toxina botulínica intravesical, neuromodulación sacra y ensayo ROSETTA",
                        "rotulos": [
                            "Dosis clínica idiopática: 100 U",
                            "Requisitos y eventos de BoNT-A",
                            "Neuromodulación sacra (S3)",
                            "Resultados del ensayo ROSETTA",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Abordaje diagnóstico ordenado previo a terapias invasivas: diario miccional, urocultivo, residuo posmiccional, cistoscopía para descartar lesión orgánica y urodinamia selectiva.",
                        ),
                        "puntos": [
                            "La inyección intradetrusor de onabotulinumtoxinA (BoNT-A) aprobada para vejiga hiperactiva idiopática refractaria emplea exactamente 100 unidades diluidas en 10 mL e inyectadas en veinte puntos de 0.5 mL bajo guía cistoscópica. No debe confundirse con la dosis de 200 unidades reservada en práctica habitual para hiperactividad neurogénica del detrusor; su efecto clínico dura típicamente seis a nueve meses antes de requerir retratamiento.",
                            "Antes de administrar toxina botulínica es requisito indispensable evaluar y confirmar que la paciente sea capaz y esté dispuesta a realizar autocateterismo intermitente limpio si desarrolla retención urinaria, riesgo que oscila entre cinco y diez por ciento con 100 U. Además debe aconsejarse sobre el incremento de infección urinaria (20 a 30 %), profilaxis peri-procedimiento y exclusión previa de infección activa.",
                            "La neuromodulación sacra (SNM) opera en dos fases sobre la raíz sacra S3: una fase de prueba (evaluación percutánea o electrodo dentado) buscando respuesta motora clásica (contracción anal en fuelle y flexión plantar del primer dedo del pie). Si el diario miccional muestra mejoría >=50 %, se implanta el generador definitivo; ofrece además beneficio simultáneo en retención no obstructiva e incontinencia fecal. Antes de indicar estudios de imagen futuros siempre verifica si el dispositivo y electrodo implantados cuentan con compatibilidad certificada para resonancia magnética.",
                            "El ensayo ROSETTA (Amundsen et al., JAMA 2016) aleatorizó mujeres con incontinencia de urgencia refractaria a BoNT-A 200 U (dosis mayor al estándar idiopático actual de 100 U) frente a neuromodulación sacra. A seis meses, toxina botulínica logró reducción diaria ligeramente mayor (3.9 vs 3.3 episodios/día), pero con más infecciones urinarias (35 % vs 11 %) y autocateterismo transitorio (8 % al mes), mientras SNM presentó tres por ciento de revisión o retiro del dispositivo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 67 años con vejiga hiperactiva idiopática refractaria y severa artritis en manos que le impide manejar una sonda solicita terapia avanzada. ¿Qué ventaja ofrece la neuromodulación sacra (o PTNS) frente a toxina botulínica?",
                            "respuesta": "La incapacidad para efectuar autocateterismo intermitente limpio es una contraindicación práctica mayor para toxina botulínica por su riesgo de 5–10 % de retención; PTNS o neuromodulación sacra no requieren autocateterismo y conservan o incluso mejoran el vaciamiento vesical.",
                        },
                    },
                    {
                        "titulo": "Síndrome de vejiga dolorosa / cistitis intersticial (AUA 2022)",
                        "rotulos": [
                            "Definición y fenotipos AUA 2022",
                            "Cistoscopía y lesiones de Hunner",
                            "Pentosano y alerta retiniana",
                            "Instilaciones y piso hipertónico",
                        ],
                        "puntos": [
                            "La guía AUA 2022 define la cistitis intersticial o síndrome de vejiga dolorosa como una sensación desagradable (dolor, presión o molestia) percibida en relación con la vejiga urinaria, acompañada de síntomas del tracto inferior durante más de seis semanas en ausencia de infección u otra causa identificable. Al igual que en OAB, eliminó los antiguos niveles rígidos sustituyéndolos por un manejo flexible guiado por fenotipos.",
                            "La cistoscopía diagnóstica temprana adquiere papel central para identificar y tratar las lesiones de Hunner (parches eritematosos planos con vasos radiales que sangran tras distensión). Este subtipo inflamatorio responde de manera espectacular al tratamiento directo mediante fulguración eléctrica, ablación con láser o inyección intralesional de triamcinolona, logrando alivio prolongado que rara vez se alcanza únicamente con fármacos orales.",
                            "Las opciones multimodales incluyen educación, identificación de detonantes dietéticos, manejo del estrés, fisioterapia de liberación miofascial y fármacos orales como amitriptilina, hidroxicina o cimetidina. Si se considera polisulfato de pentosano sódico oral debe cumplirse la alerta formal de la FDA y AUA 2022 por riesgo de maculopatía pigmentaria irreversible: obliga a realizar evaluación oftalmológica basal y vigilancia periódica con tomografía de coherencia óptica.",
                            "Las instilaciones intravesicales (dimetilsulfóxido, heparina o lidocaína con bicarbonato sódico) ofrecen alivio directo en brotes agudos dolorosos. Un error clínico frecuente es indicar ejercicios de fortalecimiento de Kegel en pacientes con dolor vesical e hipertonía miofascial coexistente: contracción adicional exacerba el espasmo y el dolor; en este perfil está indicada la relajación guiada por fisioterapia pélvica especializada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 42 años presenta dolor suprapúbico que empeora con el llenado vesical y mejora al orinar durante ocho meses, con urocultivos estériles repetidos y hematuria microscópica. ¿Qué estudio es prioritario y qué subtipo terapéutico buscas?",
                            "respuesta": "Cistoscopía diagnóstica (descartando también neoplasia vesical por la hematuria) para identificar lesiones de Hunner; de confirmarse, la fulguración o inyección intralesional de triamcinolona ofrece alivio rápido y significativo.",
                        },
                    },
                    {
                        "titulo": "Dolor pélvico crónico multidisciplinario y protección renal posrenal",
                        "rotulos": [
                            "Definición y generadores (PB 218)",
                            "Disfunción miofascial y pudenda",
                            "Criterios de Nantes",
                            "Protección de vía urinaria superior",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-nefrona-lra-erc",
                            "Mecanismo de lesión renal posrenal sobre la nefrona: la retención urinaria crónica, el prolapso grave o la obstrucción ureteral generan hidronefrosis y daño crónico si no se corrigen a tiempo.",
                        ),
                        "puntos": [
                            "ACOG Practice Bulletin 218 (2020) define el dolor pélvico crónico como dolor no cíclico de seis o más meses localizado en pelvis, pared abdominal anterior bajo el ombligo, región lumbosacra o glútea que causa discapacidad funcional o exige atención médica. Requiere un enfoque biopsicosocial que integre causas ginecológicas (endometriosis, adenomiosis), urológicas, gastrointestinales (intestino irritable), musculoesqueléticas, neuropáticas y sensibilización central.",
                            "La disfunción miofascial de alto tono del piso pélvico (músculos elevadores del ano y obturador interno tensos con puntos gatillo palpables al tacto vaginal unidigital) constituye una causa sumamente prevalente y subdiagnosticada de dolor crónico y dispareunia. Su manejo de primera línea es fisioterapia pélvica de relajación manual, calor local y relajantes o neuromoduladores, evitando histerectomías inútiles por dolor de origen puramente muscular.",
                            "En la neuralgia del pudendo deben aplicarse los cinco criterios de Nantes: dolor en el territorio anatómico del nervio (del clítoris al ano), que empeora al sentarse, no suele despertar a la paciente de noche, cursa sin pérdida sensitiva objetiva franca y mejora claramente tras un bloqueo diagnóstico del nervio pudendo. Esto evita confundirla con endometriosis o indicar cirugías viscerales sin beneficio.",
                            "Finalmente, el residente debe vigilar siempre el tracto urinario superior ante cualquier disfunción miccional crónica, vejiga poco distensible o prolapso avanzado estadio III–IV. La obstrucción bilateral crónica transmite presión retrógrada hacia cálices y nefronas provocando hidronefrosis, lesión renal aguda posrenal y enfermedad renal crónica progresiva; solicita creatinina, tasa de filtrado glomerular y ultrasonido renal, ajustando medicamentos nefrotóxicos como AINEs o gentamicina. En obstrucción ureteral o vesical aguda la descompresión inmediata con sonda o derivación superior preserva la masa nefronal funcionante antes de planear la corrección definitiva.",
                        ],
                    },
                    {
                        "titulo": "Seguridad farmacológica, opioides y seguimiento coordinado",
                        "rotulos": [
                            "Evitar opioides como monoterapia",
                            "Alertas de AINEs y tramadol",
                            "Evaluación del sueño y salud mental",
                            "Cuándo referir a tercer nivel",
                        ],
                        "puntos": [
                            "En el dolor pélvico crónico y la cistitis intersticial deben evitarse los opioides crónicos como monoterapia, ya que favorecen hiperalgesia inducida por opioides, estreñimiento severo que agrava la presión pélvica y dependencia. La estrategia farmacológica prioriza neuromoduladores (amitriptilina, gabapentinoides o duloxetina), terapia tópica y bloques selectivos como puente mientras avanzan la rehabilitación miofascial y la psicoterapia cognitivo-conductual.",
                            "Al prescribir analgésicos en uroginecología revisa siempre comorbilidad renal y estado reproductivo: evita AINEs en enfermedad renal crónica avanzada, en sospecha de lesión renal posrenal y desde la semana 20 de gestación (alerta FDA 2020 por oligohidramnios y cierre ductal >semana 30). Asimismo evita tramadol y codeína durante la lactancia (alerta FDA 2017, Grupo II) y extrema precaución con gentamicina si TFG <30 mL/min.",
                            "La sensibilización central suele acompañar a las pacientes con dolor de larga evolución, manifestándose con fatiga, insomnio, ansiedad, catastrofismo o superposición con fibromialgia y migraña. Validar activamente el dolor, establecer metas realistas de función diaria más que ausencia mágica del síntoma y coordinar salud mental mejora drásticamente la adherencia y reduce consultas urgentes repetitivas o procedimientos invasivos infructuosos.",
                            "Los casos de vejiga de muy baja capacidad o no distensible con hidronefrosis refractaria a botulínica y neuromodulación, las neuralgias pudendas candidatas a descompresión quirúrgica y la retención crónica persistente con erosión protésica exigen referencia oportuna a equipos multidisciplinarios de tercer nivel (uroginecología, urología reconstructiva, clínica del dolor, fisioterapia especializada y nefrología).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida: retención posoperatoria, vejiga hiperactiva refractaria y dolor crónico",
                    "columnas": ["Cuadro clínico", "Criterio / umbral clave", "Tratamiento de elección", "Precaución / alerta mayor"],
                    "filas": [
                        ["Retención pos-MUS precoz", "7–14 días; falla si RPM >=150 mL", "Aflojamiento de cinta en quirófano", "Preserva continencia ~70–80 % antes de fibrosis"],
                        ["Retención tardía (>4–6 sem)", "Urodinamia: alta Pdet / bajo Qmax", "Incisión de cinta / uretrolisis", "Consejería por 15–25 % IUE recurrente"],
                        ["VH refractaria: BoNT-A", "Idiopática: 100 U (20 sitios)", "Inyección intradetrusor cistoscópica", "Capacidad de CISC (5–10 % retención; 20–30 % ITU)"],
                        ["VH refractaria: SNM", "Raíz S3 (>=50 % mejora en prueba)", "Implante generador en 2 etapas", "Fuelle anal + flexión hallux; útil en retención"],
                        ["VH refractaria: PTNS", "12 sesiones semanales 30 min", "Neuromodulación tibial ambulatoria", "Casi nulo riesgo retención; exige constancia"],
                        ["IC/BPS con Hunner", "Síntomas >6 sem sin infección", "Fulguración, láser o triamcinolona", "No Kegel en hipertonía; OCT si pentosano"],
                    ],
                },
                "banderas_rojas": [
                    "Retención urinaria persistente acompañada de elevación de creatinina, oliguria o hidronefrosis bilateral en ultrasonido (lesión renal aguda posrenal urgente; descomprimir con sonda de inmediato).",
                    "Hematuria macroscópica o microscópica persistente en paciente diagnosticada con vejiga hiperactiva o síndrome de vejiga dolorosa (descartar neoplasia vesical por cistoscopía antes de continuar tratamiento).",
                    "Pérdida visual progresiva, dificultad para leer con poca luz o metamorfopsias en paciente tratada con polisulfato de pentosano sódico (posible maculopatía pigmentaria tóxica; suspender y referir a oftalmología).",
                    "Retención urinaria acompañada de anestesia en silla de montar, debilidad de extremidades inferiores o incontinencia fecal súbita (descartar síndrome de cauda equina por RM urgente).",
                    "Fiebre alta, escalofríos y dolor lumbar tras inyección intravesical de toxina botulínica o implante de neuromodulación sacra (pielonefritis aguda o infección del generador/electrodo que puede requerir explante).",
                ],
                "perlas": [
                    "En obstrucción por cinta mediouretral, actuar entre los días 7 y 14 con un aflojamiento suave salva la continencia antes de que la fibrosis fije la malla.",
                    "La guía AUA/SUFU 2024 eliminó la escalera rígida en vejiga hiperactiva: presenta todas las opciones como un menú compartido según metas y comorbilidades.",
                    "No confundas dosis: vejiga hiperactiva idiopática usa 100 U de toxina botulínica (no las 200 U empleadas en el ensayo ROSETTA o en vejiga neurogénica).",
                    "Nunca inyectes toxina botulínica sin verificar antes que la paciente pueda y acepte realizar autocateterismo intermitente limpio si aparece retención.",
                    "En cistitis intersticial (AUA 2022), busca lesiones de Hunner mediante cistoscopía temprana y jamás indiques ejercicios de Kegel en un piso pélvico hipertónico.",
                    "En dolor pélvico crónico, aplica siempre los criterios de Nantes antes de asumir neuralgia pudenda y evita histerectomías dirigidas a dolor miofascial o vesical.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque integrando tres desafíos funcionales clave para el R3: rescatar la vejiga obstruida tras cirugía, dominar el menú avanzado de vejiga hiperactiva y abordar con rigor el dolor pélvico crónico.",
                "puentes": [
                    "Primero revisemos cómo evaluar el vaciamiento y aprovechar la ventana de 7 a 14 días tras una cinta.",
                    "Luego entramos al cambio de paradigma AUA/SUFU 2024 abandonando la escalera rígida en vejiga hiperactiva.",
                    "Comparamos ahora toxina botulínica de 100 U, neuromodulación sacra en S3 y los datos del ensayo ROSETTA.",
                    "En el dolor vesical, la guía AUA 2022 prioriza cistoscopía temprana para detectar lesiones de Hunner.",
                    "Ampliamos la mirada al dolor pélvico crónico miofascial, la neuralgia pudenda y la protección renal.",
                    "Terminamos con seguridad farmacológica, alertas regulatorias y criterios oportunos de referencia.",
                ],
                "cierre": "Volviendo al inicio: a los diez días pos-TVT con retención persistente el aflojamiento precoz preserva continencia; en VH idiopática la dosis clínica es 100 U (ROSETTA evaluó 200 U) y en cistitis intersticial la cistoscopía detecta lesiones de Hunner tratables directamente.",
            },
            "tarjetas": [
                card(1, "¿Cuál es el criterio estándar para aprobar una prueba activa de vaciamiento posoperatoria tras instilar 300 mL?", "Evacuar >=200 mL (o dos tercios del volumen) con residuo posmiccional menor a 100–150 mL."),
                card(2, "¿Cuál es la ventana temporal ideal para aflojar una cinta mediouretral obstructiva preservando continencia?", "Durante los primeros 7 a 14 días posoperatorios, antes de que ocurra integración fibroblástica firme (preserva continencia ~70–80 %)."),
                card(3, "¿Qué patrón urodinámico distingue obstrucción uretral real de hipoactividad del detrusor?", "Presión elevada del detrusor (Pdet@Qmax alta) combinada con flujo máximo bajo (Qmax <12–15 mL/s)."),
                card(4, "¿Qué cambio conceptual introdujo la guía AUA/SUFU 2024 en vejiga hiperactiva idiopática?", "Eliminó la escalera terapéutica rígida sustituyéndola por un menú flexible de opciones según invasividad y decisión compartida."),
                card(5, "¿Qué riesgo a largo plazo limita el uso crónico de antimuscarínicos en adultas mayores?", "Carga anticolinérgica acumulada asociada a deterioro cognitivo y demencia, además de sequedad bucal, estreñimiento y glaucoma de ángulo cerrado."),
                card(6, "¿Cuál es la dosis clínica estándar aprobada de onabotulinumtoxinA en vejiga hiperactiva idiopática?", "100 unidades intradetrusor divididas en 20 inyecciones de 0.5 mL (distinta a las 200 U neurogénicas o del ensayo ROSETTA)."),
                card(7, "¿Qué requisito práctico debe cumplir toda paciente antes de recibir toxina botulínica intravesical?", "Estar dispuesta y físicamente capaz de realizar autocateterismo intermitente limpio ante el 5–10 % de riesgo de retención urinaria."),
                card(8, "¿Qué respuesta motora confirma la colocación correcta del electrodo en el foramen S3 durante neuromodulación sacra?", "Contracción anal en fuelle acompañada de flexión plantar del primer dedo (hallux) ipsilateral."),
                card(9, "¿Qué mostró el ensayo ROSETTA (Amundsen et al., JAMA 2016) comparando BoNT-A 200 U frente a SNM?", "Reducción ligeramente mayor de episodios diarios con toxina (3.9 vs 3.3), pero mayores tasas de ITU (35 % vs 11 %) y autocateterismo."),
                card(10, "¿Qué hallazgo cistoscópico clave guía el tratamiento directo en la cistitis intersticial (AUA 2022)?", "Lesiones de Hunner (parches eritematosos con vasos radiales), tratables con fulguración, láser o triamcinolona intralesional."),
                card(11, "¿Qué vigilancia obliga el uso de polisulfato de pentosano sódico según AUA 2022 y la FDA?", "Evaluación oftalmológica basal y periódica con OCT para detectar oportunamente maculopatía pigmentaria tóxica irreversible."),
                card(12, "¿Cuáles son los cinco criterios de Nantes para diagnosticar neuralgia del pudendo?", "Dolor en territorio pudendo, empeora sentado, no despierta de noche, sin pérdida sensitiva objetiva y alivia con bloqueo diagnóstico pudendo."),
            ],
            "preguntas": [
                preg(1, "Diez días después de una TVT una paciente presenta retención persistente (residuo 280 mL) tras dos fallas de sonda y EGO negativo. ¿Cuál es la conducta quirúrgica más eficaz para resolver la obstrucción conservando continencia?", [
                    ("Esperar seis meses para realizar uretrolisis abdominal", False, "Dejarla obstruida seis meses consolida la fibrosis y deteriora calidad de vida."),
                    ("Aumentar dosis de antimuscarínicos sin drenaje", False, "Agrava la retención urinaria obstructiva."),
                    ("Aflojamiento o movilización temprana de la cinta en quirófano", True, "Realizado dentro de los primeros 7–14 días resuelve la obstrucción y mantiene continencia en ~70–80 %."),
                    ("Colocar inmediatamente un segundo cabestrillo más firme", False, "Empeoraría aún más la obstrucción uretral."),
                ]),
                preg(2, "¿Cuál fue la modificación principal incorporada por la guía AUA/SUFU 2024 para vejiga hiperactiva idiopática?", [
                    ("Reemplazar la escalera obligatoria por un menú compartido según invasividad", True, "Facilita adaptar el tratamiento a metas, comorbilidades y preferencias mediante decisión compartida."),
                    ("Prohibir completamente el uso de beta-3 agonistas", False, "Los beta-3 agonistas siguen recomendándose con excelente perfil cognitivo."),
                    ("Indicar cistectomía de primera línea en urgencia leve", False, "La cirugía mayor es último recurso para vejigas catastróficas refractarias."),
                    ("Exigir fracaso de cuatro antimuscarínicos antes de PTNS o botulínica", False, "Precisamente elimina esas barreras secuenciales rígidas."),
                ]),
                preg(3, "Una mujer de 74 años con deterioro cognitivo leve y vejiga hiperactiva refractaria requiere tratamiento farmacológico inicial. ¿Cuál es la opción preferida y qué precaución exige?", [
                    ("Antimuscarínico de vida media larga a dosis máxima", False, "Empeora deterioro cognitivo por carga anticolinérgica."),
                    ("Polisulfato de pentosano sódico a dosis alta", False, "Es un agente para cistitis intersticial, no OAB idiopática."),
                    ("Tramadol oral nocturno para disminuir la urgencia", False, "No trata la OAB y acarrea toxicidad innecesaria."),
                    ("Agonista beta-3 (mirabegrón o vibegrón), vigilando presión arterial con mirabegrón", True, "Ofrece eficacia comparable sin efectos anticolinérgicos centrales."),
                ]),
                preg(4, "¿Cuál es la dosis estándar aprobada de onabotulinumtoxinA en vejiga hiperactiva idiopática y qué complicación exige valoración previa?", [
                    ("200 U; riesgo exclusivo de cefalea", False, "200 U corresponde a hiperactividad neurogénica o al diseño del ensayo ROSETTA."),
                    ("100 U; riesgo de retención urinaria (5–10 %) que exige capacidad de autocateterismo", True, "También debe advertirse sobre incremento de ITU (20–30 %) antes de inyectar."),
                    ("500 U; riesgo nulo de infección urinaria", False, "Dosis excesiva con altísimo riesgo de parálisis vesical y toxicidad."),
                    ("20 U; necesidad de anestesia general obligatoria", False, "Dosis subterapéutica; suele realizarse con anestesia local o sedación ligera."),
                ]),
                preg(5, "Durante la colocación de un electrodo de prueba para neuromodulación sacra en el foramen S3, ¿qué respuesta motora confirma posición óptima?", [
                    ("Abducción de cadera y extensión violenta de rodilla", False, "Indica estimulación incorrecta de raíces lumbares/superiores."),
                    ("Contracción exclusiva de la pared abdominal superior", False, "Sin relación anatómica con S3."),
                    ("Contracción anal en fuelle y flexión plantar del primer dedo ipsilateral", True, "Reflejo clásico de estimulación adecuada de la raíz sacra S3."),
                    ("Ausencia total de respuesta motora con dolor lumbar agudo", False, "Sugiere colocación deficiente del electrodo."),
                ]),
                preg(6, "¿Cuál fue el hallazgo central del ensayo ROSETTA (Amundsen et al., JAMA 2016) en mujeres con incontinencia de urgencia refractaria?", [
                    ("La toxina botulínica 200 U logró reducción levemente mayor de episodios pero con más ITU y autocateterismo que SNM", True, "A seis meses: 3.9 vs 3.3 episodios/día, ITU 35 % vs 11 % y CISC transitorio 8 % vs 0 %."),
                    ("La SNM eliminó por completo la necesidad de cualquier revisión quirúrgica", False, "Tuvo 3 % de revisión o retiro del dispositivo."),
                    ("La toxina botulínica tuvo cero infecciones urinarias", False, "La incidencia fue significativamente mayor en el grupo de toxina."),
                    ("No hubo ninguna mejoría clínica en ambos grupos", False, "Ambas terapias redujeron sustancialmente la incontinencia de urgencia."),
                ]),
                preg(7, "¿Qué efecto adverso oftalmológico específico obliga a vigilancia con OCT en pacientes que reciben polisulfato de pentosano sódico para cistitis intersticial?", [
                    ("Catarata subcapsular bilateral reversible", False, "Típica de corticosteroides sistémicos prolongados."),
                    ("Glaucoma agudo de ángulo cerrado", False, "Riesgo típico de antimuscarínicos, no del pentosano."),
                    ("Neuritis óptica desmielinizante", False, "Asociada más bien a biológicos anti-TNF."),
                    ("Maculopatía pigmentaria tóxica irreversible", True, "Alerta formal de la FDA y guía AUA 2022 que exige tamizaje basal y seguimiento periódico."),
                ]),
                preg(8, "Mujer de 36 años presenta dolor pélvico y dispareunia de nueve meses, puntos gatillo muy dolorosos en músculo elevador del ano al tacto vaginal y deseo de evitar cirugía. ¿Qué intervención está indicada y cuál debe evitarse?", [
                    ("Indicar ejercicios intensivos de Kegel y programar histerectomía", False, "Tanto Kegel como la histerectomía empeoran o ignoran la hipertonía miofascial."),
                    ("Fisioterapia de liberación miofascial y evitar fortalecimiento tipo Kegel", True, "En el piso pélvico hipertónico la relajación muscular dirigida es la primera línea terapéutica."),
                    ("Opioides potentes indefinidos como monoterapia", False, "Desaconsejados por hiperalgesia, estreñimiento y dependencia."),
                    ("Cistoscopía repetida con dosis de 200 U de toxina sin dolor vesical", False, "No aborda la causa musculoesquelética identificada."),
                ]),
            ],
            "caso": {
                "titulo": "Rescate de retención pos-TVT y vejiga hiperactiva compleja",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 58 años operada de TVT hace nueve días presenta chorro muy débil, sensación de vaciamiento incompleto y residuo posmiccional de 310 mL en dos intentos consecutivos. EGO negativo y sin hematoma palpable. ¿Cuál es la mejor conducta?",
                        "opciones": [
                            {"t": "Mantener conducta expectante por seis meses sin drenaje", "ok": False, "ir": "n1", "fb": "Arriesga lesión renal posrenal, sobredistensión detrusora y consolidación de fibrosis sobre la cinta."},
                            {"t": "Ofrecer aflojamiento quirúrgico precoz de la cinta en esta ventana de 7–14 días", "ok": True, "ir": "n2", "fb": "Correcto. Movilizar suavemente la malla antes de la fibrosis resuelve la obstrucción conservando continencia en ~70–80 %."},
                            {"t": "Inyectar 200 U de toxina botulínica intravesical", "ok": False, "ir": "n1", "fb": "Empeoraría dramáticamente la retención urinaria."},
                        ],
                    },
                    "n2": {
                        "texto": "Se realiza el aflojamiento suave de la cinta y recupera vaciamiento óptimo (RPM 25 mL) con continencia de esfuerzo. Un año después desarrolla urgencia e incontinencia de urgencia severas refractarias a beta-3 agonista. Descartas infección, malla erosionada y retención. ¿Qué estudio previo o requisito define la elección entre toxina botulínica 100 U y neuromodulación sacra?",
                        "opciones": [
                            {"t": "Confirmar si puede y acepta realizar autocateterismo intermitente limpio antes de elegir botulínica", "ok": True, "ir": "n3", "fb": "Exacto. Es requisito indispensable ante el riesgo de 5–10 % de retención con 100 U; si no puede, priorizar SNM o PTNS."},
                            {"t": "Realizar inmediatamente una histerectomía abdominal", "ok": False, "ir": "n2", "fb": "No trata la vejiga hiperactiva refractaria."},
                            {"t": "Iniciar cuatro antimuscarínicos simultáneos", "ok": False, "ir": "n2", "fb": "Incrementa toxicidad anticolinérgica y riesgo de retención."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente prefiere evitar autocateterismo y opta por neuromodulación sacra. Durante la colocación del electrodo en el foramen S3, ¿qué signo asegura una implantación correcta para avanzar a fase de prueba?",
                        "opciones": [
                            {"t": "Contracción anal en fuelle y flexión plantar del primer dedo ipsilateral", "ok": True, "ir": "fin", "fb": "Excelente. Confirma estimulación exacta de S3; una mejoría >=50 % en diario miccional autoriza implante definitivo."},
                            {"t": "Extensión de la rodilla con ausencia de respuesta perineal", "ok": False, "ir": "n3", "fb": "Indica estimulación errónea fuera de la raíz S3."},
                            {"t": "Elevación brusca de la presión arterial", "ok": False, "ir": "n3", "fb": "No constituye parámetro de colocación del electrodo sacro."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la ruta funcional: aflojamiento oportuno de cinta antes de fibrosis, selección compartida AUA/SUFU 2024 respetando capacidad de CISC y confirmación motora exacta en S3.",
                    },
                },
            },
            "guias": [
                {"nombre": "AUA/SUFU Guideline: Diagnosis and Treatment of Idiopathic Overactive Bladder", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38651651/"},
                {"nombre": "AUA Guideline: Diagnosis and Treatment of Interstitial Cystitis/Bladder Pain Syndrome", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35536143/"},
                {"nombre": "ROSETTA Trial (Amundsen et al., JAMA): OnabotulinumtoxinA vs Sacral Neuromodulation", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27701661/"},
                {"nombre": "ACOG Practice Bulletin No. 218: Chronic Pelvic Pain", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32095593/"},
                {"nombre": "ICS Standard for Terminology in Chronic Pelvic Pain Syndromes", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27564065/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(4, build_lessons(), anio="R3")
