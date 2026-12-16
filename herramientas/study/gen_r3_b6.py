"""Generador de TyO R3 Bloque 6: Artroscopía Avanzada y Cirugía de Pie y Tobillo.
Produce apps/study/galeria/tyo-r3-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r3_helpers import card, fig_png, fig_svg, preg, save_r3_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r3-dep-hombro-avanzado",
        "Cirugía avanzada de hombro: manguito doble fila, pérdida ósea (Latarjet) y artroplastia",
        "Reparación puente transóseo · Glenoid Track & Hill-Sachs · Anatómica vs Reversa",
        [
            ("Manguito Rotador", "Evaluar tamaño, retracción (Patte) e infiltración grasa (Goutallier >=3 = mal pronóstico)", "Reparación artroscópica en doble fila equivalente transósea (TOE) maximiza la huella de contacto y la resistencia inicial en desgarros medianos-grandes."),
            ("Pérdida Ósea", "Concepto de Glenoid Track (GT = 0.83 × D - d): lesión Hill-Sachs 'off-track' engancha en abducción-RE", "Pérdida glenoidea subcrítica (>13.5 % en atletas) o crítica (>20 %): falla Bankart aislado -> requiere procedimiento de Latarjet (coracoides + efecto hamaca)."),
            ("Artroplastia Anat.", "Indicación clásica: artrosis glenohumeral primaria CON manguito rotador íntegro y buena glenoide", "Requiere integridad del subescapular y el supraespinoso; preserva el centro de rotación anatómico."),
            ("Artroplastia Rev.", "Artropatía por desgarro masivo de manguito, fracturas complejas 4 partes en anciano y revisiones", "Medializa e inferioriza el centro de rotación para aumentar el brazo de palanca del deltoides (exige deltoides y nervio axilar intactos)."),
        ],
        nota="La infiltración grasa Goutallier grado 3–4 en la RM sagital oblicua en Y predice fracaso de la reparación del manguito; orienta hacia prótesis reversa en mayores.",
    )
    write_clinical_svg(
        "r3-dep-rodilla-cadera",
        "Rodilla multiligamentaria, osteotomía tibial alta (HTO) y pinzamiento femoroacetabular",
        "Schenck KD I–V · Esquina posterolateral (Dial test) · Punto de Fujisawa · Cam vs Pincer",
        [
            ("Rodilla Multilig.", "Descartar SIEMPRE lesión de arteria poplítea (ITB <0.9 -> angio-TC) y nervio peroneo común (25 %)", "Clasificación de Schenck (KD I–V). Esquina posterolateral (LCL, poplíteo, popliteofibular): Dial test + a 30° (aislada) vs 30° y 90° (EPL + LCP)."),
            ("Osteotomía HTO", "Indicación: adulto joven-activo (<55–60 a) con artrosis unicompartimental medial y varo tibial (MPTA <85°)", "HTO valguizante de apertura medial llevando el eje mecánico al punto de Fujisawa (~62 % del ancho de la meseta tibial, justo lateral a la espina lateral)."),
            ("PFA (Cadera)", "CAM (joroba en unión cabeza-cuello, ángulo alfa >55°–60°, varones jóvenes -> daña cartílago acetabular)", "PINCER (sobrecobertura acetabular: coxa profunda/retroversión -> aplasta el labrum). Mixto es el más frecuente (>70 %)."),
            ("Artroscopía Cadera", "Prueba FADIR +, dolor inguinal en 'signo de la C' · Resección de Cam/Pincer + reparación del labrum", "Contraindicación mayor de artroscopía de cadera: artrosis avanzada (espacio articular <2 mm en Rx) o displasia severa (LCEA <20° -> osteotomía periacetabular)."),
        ],
        nota="Si reconstruyes un LCA o LCP sin reparar una esquina posterolateral lesionada concomitante, el injerto cruzado fracasará precozmente por sobrecarga en varo/rotación.",
    )
    write_clinical_svg(
        "r3-dep-antepie-hallux",
        "Deformidades del antepié: hallux valgus, hallux rigidus y metatarsalgias",
        "Ángulos HVA, IMA y DMAA · Selección Chevron / Scarf / Lapidus · Coughlin-Shurnas",
        [
            ("Hallux Valgus", "Medir en Rx con CARGA: HVA (<15°), IMA (<9°) y congruencia MTF · Sesamoideos subluxados", "Leve (IMA <13°): Chevron distal; Moderado (IMA 13°–15°): Scarf / osteotomía diafisaria; Severo (IMA >15° o hipermovilidad 1.er radio): Lapidus (artrodesis TMT-1)."),
            ("Hallux Rigidus", "Artrosis de 1.ª MTF con osteofito dorsal y pérdida dolorosa de dorsiflexión (Coughlin-Shurnas 0–4)", "Grados 1–2 (cartílago conservado): queilectomía dorsal (+ osteotomía de Moberg); Grados 3–4 (artrosis avanzada): artrodesis 1.ª MTF (estándar de oro)."),
            ("Metatarsalgias", "Metatarsalgia de transferencia (2.° radio sobrecargado por insuficiencia del 1.er radio o 2.° MTT largo)", "Rotura de placa plantar ('signo del dedo en V' o subluxación dorsal): osteotomía de Weil + reparación de placa plantar si falla plantilla retrocapital."),
            ("Dedos Menores", "Martillo (flexión IFP) · Mazo (flexión IFD) · Garra (hiperextensión MTF + flexión IFP/IFD)", "Diferenciar deformidad flexible (transferencia FDL / tenotomía) de rígida (resección artroplástica o artrodesis IFP + liberación MTF)."),
        ],
        nota="Nunca operes un hallux valgus por estética sin dolor: las complicaciones (recurrencia, hallux varus iatrogénico y metatarsalgia de transferencia) pueden dejar un pie peor.",
    )
    write_clinical_svg(
        "r3-dep-retropie-tobillo",
        "Patología del retropié y tobillo: PCFD (tibial posterior), inestabilidad lateral y artrosis",
        "Clasificación PCFD (A–E) · Prueba 'demasiados dedos' · Broström-Gould · Artrosis de tobillo",
        [
            ("PCFD / Tibial Post.", "Pie plano colapsado progresivo del adulto (PCFD): dolor medial, 'too many toes' e incapacidad punta de un pie", "Estadio 1 (flexible): osteotomía medializadora de calcáneo + transferencia FDL + alargamiento columna lateral (Evans) + Strayer; Estadio 2 (rígido): doble o triple artrodesis."),
            ("Inestab. Lateral", "Falla crónica de LPAA y LPC tras esguinces repetidos -> cajón anterior e inclinación talar positivos", "Estándar quirúrgico si falla propiocepción: reparación anatómica de Broström modificada por Gould (retináculo extensor) +/- aumento con cinta interna; si varo de retropié -> corregir calcáneo."),
            ("Lesión Osteocondral", "OLT astragalina (posteromedial atraumática/inversión; anterolateral traumática): RM evalúa estabilidad", "Lesiones <10–15 mm: microfractura/perforación artroscópica; >15 mm o quísticas/fallidas: OATS (mosaicoplastia), aloinjerto osteocondral o matriz biológica."),
            ("Artrosis Tobillo", "El 70–80 % es POSTRAUMÁTICA (fracturas de pilón y tobillo) a diferencia de cadera y rodilla", "Manejo escalonado: AINE, tobillera AFO/suela en balancín, infiltraciones -> osteotomía supramaleolar si asimétrica, o artrodesis / artroplastia si difusa."),
        ],
        nota="En un tobillo con inestabilidad lateral crónica + retropié en VARO (prueba de Coleman), un Broström aislado fracasará si no corriges la deformidad ósea del calcáneo.",
    )
    write_clinical_svg(
        "r3-dep-artrodesis-artroplastia-tobillo",
        "Artrodesis vs Artroplastia Total de Tobillo (TAA): indicaciones, posición y rehabilitación",
        "Posición neutra 0° + 5° valgo + 5°-10° RE · Prótesis modernas 3.ª-4.ª gen. · Riesgos",
        [
            ("Artrodesis (TT)", "Estándar en jóvenes (<50–55 a), trabajadores pesados, IMC alto, deformidad severa (>15°), Charcot o infección previa", "Posición funcional EXACTA: dorsiflexión NEUTRA (0°), 5° de valgo de retropié, 5°–10° de rotación externa y astrágalo ligeramente posteriorizado."),
            ("Artroplastia (TAA)", "Candidato ideal: adulto >55–60 años, baja-moderada demanda, buena alineación (<10°–15°), buen stock óseo y artrosis adyacente", "Preserva marcha más fisiológica y protege las articulaciones subastragalina y de Chopart contra la sobrecarga artrósica acelerada."),
            ("Contraindic. TAA", "Infección activa/reciente, neuroartropatía de Charcot, necrosis avascular extensa del astrágalo, isquemia grave o parálisis", "También precaución extrema en fumadores activos y diabetes mal controlada por necrosis de la herida anterior del tobillo."),
            ("Abordajes y Rehab", "Abordaje anterior (entre tibial anterior y EHL, protegiendo nervio peroneo profundo y arteria pedia) o artroscópico (en fusión)", "Artrodesis: 6–8 sem sin apoyo hasta puentes en Rx/TC. TAA: movilización temprana protegida en bota tras cicatrización impecable de la piel anterior."),
        ],
        nota="La posición en equino de una artrodesis de tobillo produce hiperextensión dolorosa de la rodilla (genu recurvatum) y sobrecarga del antepié; fija SIEMPRE a 0°.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Cirugía artroscópica avanzada de hombro
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-dep-hombro-avanzado",
            "titulo": "Cirugía artroscópica avanzada de hombro",
            "anio": "R3",
            "bloque": 6,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Manguito rotador doble fila, inestabilidad con pérdida ósea (Latarjet) y artroplastia de hombro",
            "minutos": 19,
            "preguntaInicial": "Un jugador de rugby de 22 años sufre su cuarta luxación anterior traumática de hombro derecho. La TC 3D con sustracción humeral muestra una pérdida ósea glenoidea anterior del 22 % y una lesión de Hill-Sachs profunda que resulta 'off-track': ¿por qué una reparación artroscópica de Bankart aislada tiene altísima probabilidad de fracaso y cuál es el triple mecanismo estabilizador del procedimiento de Latarjet?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La cirugía avanzada del hombro ha evolucionado de la simple reparación de tejidos blandos hacia una toma de decisiones altamente cuantitativa basada en la biología muscular, la pérdida ósea bipolar y la biomecánica del centro de rotación. Para el residente de tercer año, dominar los criterios de reparabilidad del manguito rotador (Goutallier y reparación en doble fila), el concepto de 'glenoid track' y el procedimiento de Latarjet en la inestabilidad con pérdida ósea, así como la selección precisa entre prótesis anatómica y reversa de hombro, representa competencias indispensables de la especialidad.",
                "secciones": [
                    {
                        "h": "1. Desgarros del manguito rotador: evaluación de reparabilidad y reparación en doble fila",
                        "rotulos": ["Clasificación Goutallier", "Doble fila (TOE)", "Desgarros irreparables"],
                        "puntos": [
                            "Antes de indicar una reparación del manguito rotador, el cirujano evalúa en la resonancia magnética tres factores pronósticos críticos: el tamaño y número de tendones rotos, el grado de retracción tendinosa en el plano coronal (clasificación de Patte: grado 1 cerca del troquíter, grado 2 cabeza humeral, grado 3 a nivel de la glenoide) y la infiltración grasa muscular en cortes sagitales oblicuos en 'Y' de la escápula (clasificación de Goutallier modificada por Fuchs: 0 normal, 1 estrías grasas, 2 más músculo que grasa, 3 igual músculo que grasa, 4 más grasa que músculo).",
                            "La infiltración grasa Goutallier >=3 y una distancia acromiohumeral <6–7 mm en la radiografía AP (ascenso estático de la cabeza humeral) indican degeneración muscular irreversible con tasas de re-rotura muy elevadas (>60–80 %) tras reparación directa.",
                            "En desgarros de espesor completo reparables medianos a grandes (>2–3 cm), la reparación artroscópica en DOBLE FILA equivalente transósea ('suture bridge' / TOE: anclas mediales junto al cartílago articular cuyas suturas cruzan el tendón y se fijan sin tensión excesiva en anclas laterales en el troquíter) restaura ~100 % del área de contacto anatómica ('footprint'), aumenta la resistencia inicial a la tracción y disminuye la tasa de re-rotura estructural frente a la fila simple, siempre que no se estrangule la irrigación medial con nudos excesivamente tensos.",
                            "La preparación biológica del lecho óseo del troquíter (desbridamiento del tejido blando y microperforaciones o decorticación superficial sin violar la cortical de anclaje) y la evaluación concomitante de la porción larga del bíceps (tenotomía en mayores de baja demanda vs tenodesis subpectoral o suprapectoral en activos para evitar el signo de Popeye y calambres) complementan la reparación.",
                            "Para pacientes jóvenes y activos (<60–65 años) sin artrosis glenohumeral que presentan un desgarro posterosuperior verdaderamente IRREPARABLE, las opciones preservadoras de articulación incluyen reparación parcial balanceada de la pareja de fuerzas, reconstrucción capsular superior (SCR), espaciador subacromial biodegradable o transferencias tendinosas (dorsal ancho o trapecio inferior para pérdida de rotación externa; pectoral mayor o dorsal ancho para desgarro irreparable del subescapular).",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hombro-latarjet.png",
                            "Conceptos de cirugía avanzada de hombro: reparación artroscópica en doble fila del manguito rotador y estabilización ósea anterior de Latarjet.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Inestabilidad glenohumeral con pérdida ósea: concepto de Glenoid Track (On-Track vs Off-Track)",
                        "rotulos": ["Pérdida bipolar", "Fórmula Glenoid Track", "Límite subcrítico 13.5 %"],
                        "puntos": [
                            "La causa principal de fracaso tras una reparación artroscópica estándar de Bankart (recurrencia de hasta 40–65 %) es subestimar la pérdida ósea bipolar: el defecto óseo anterior de la glenoide ('Bankart óseo' o erosión en 'pera invertida') combinado con la fractura por impactación posterolateral de la cabeza humeral (lesión de Hill-Sachs).",
                            "El paradigma contemporáneo del 'Glenoid Track' (Di Giacomo, Itoi y Burkhart) cuantifica la interacción dinámica de ambas lesiones en la TC 3D: el ancho del carril glenoideo intacto equivale a 83 % del diámetro glenoideo normal (D) menos la pérdida ósea glenoidea anterior (d): GT = (0.83 × D) − d.",
                            "Si el intervalo de la lesión de Hill-Sachs (HSI: ancho del Hill-Sachs + puente óseo hasta la inserción del manguito) es MENOR que el Glenoid Track, la lesión es 'ON-TRACK' (no engancha sobre el reborde glenoideo); si HSI es MAYOR que GT, la lesión es 'OFF-TRACK' (engancha en abducción-rotación externa y fracasa con Bankart aislado).",
                            "Umbrales quirúrgicos modernos de pérdida ósea glenoidea: 1) Pérdida mínima (<13.5 %) con lesión ON-TRACK -> reparación artroscópica de Bankart; 2) Pérdida mínima (<13.5 %) con lesión OFF-TRACK -> Bankart + procedimiento de 'REMPLISSAGE' (tenodesis capsular posterior del infraespinoso dentro del defecto de Hill-Sachs para hacerlo extraarticular e impedir el enganche); 3) Pérdida subcrítica (13.5 %–20 %) en deportistas de contacto o pérdida crítica (>20 %) -> reconstrucción ósea anterior (Latarjet o injerto libre de tibia distal/cresta ilíaca).",
                            "La escala ISIS (Instability Severity Index Score: edad <20 años, deporte competitivo/contacto, hiperlaxitud, Hill-Sachs visible en AP en RE y pérdida de contorno glenoideo) sigue siendo una herramienta rápida en consulta para alertar cuándo solicitar TC 3D y considerar Latarjet de entrada.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-hombro-avanzado.svg",
                            "Algoritmo decisorio para manguito rotador, pérdida ósea bipolar (Glenoid Track / Latarjet) y prótesis anatómica vs reversa.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Procedimiento de Latarjet: triple efecto estabilizador, técnica y complicaciones",
                        "rotulos": ["Triple efecto Latarjet", "Split del subescapular", "Nervio musculocutáneo"],
                        "puntos": [
                            "El procedimiento de Latarjet consiste en transferir la apófisis coracoides (~20–25 mm) junto con su inserción del tendón conjunto (cabeza corta del bíceps y coracobraquial) a través de una división horizontal (split) del músculo subescapular para fijarla al borde anteroinferior de la glenoide con dos tornillos paralelos (3.5–4.0 mm) o botones corticales.",
                            "Su altísima eficacia (tasa de recurrencia <3–5 % incluso en deportistas de contacto) obedece al famoso 'TRIPLE EFECTO' de Patte: 1) Efecto óseo (restaura y amplía el arco glenoideo anteroinferior); 2) Efecto hamaca o cabestrillo ('sling effect': el tendón conjunto tenso atraviesa el subescapular inferior y refuerza dinámicamente la parte anteroinferior en abducción y rotación externa); y 3) Efecto capsular (reparación del ligamento coracoacromial remanente a la cápsula anterior).",
                            "Reglas técnicas clave en quirófano: osteotomizar la coracoides justo anterior a los ligamentos coracoclaviculares (protegiendo el nervio musculocutáneo que entra al coracobraquial a ~3–5 cm distal a la punta —evitar retracción medial vigorosa—), decorticar la cara inferior de la coracoides y el cuello glenoideo, y posicionar el injerto estrictamente A RAS (flush) o 1 mm medial a la superficie articular (¡NUNCA sobresaliendo lateralmente!).",
                            "Posicionar el injerto coracoideo sobresaliendo hacia lateral choca contra la cabeza humeral y desencadena artrosis glenohumeral acelerada; por el contrario, colocarlo demasiado medial o muy superior no bloquea la traslación anterior y favorece recurrencia.",
                            "Las complicaciones del Latarjet (incidencia global ~10–15 %) incluyen neuropraxia del nervio axilar o musculocutáneo, pseudoartrosis o osteólisis del injerto coracoideo (si hay poca pérdida ósea glenoidea previa, ley de Wolff), prominencia posterior de tornillos (riesgo de irritar el nervio supraescapular en la escotadura espinoglenoidea si los tornillos son largos y se inclinan >10° medialmente) y artrosis a largo plazo.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hombro-latarjet.png",
                            "Mecánica del bloque óseo coracoideo a ras de la glenoide y del efecto hamaca del tendón conjunto en el procedimiento de Latarjet.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Artroplastia anatómica de hombro (TSA): indicaciones y manejo de la glenoide (Walch)",
                        "rotulos": ["Manguito íntegro obligatorio", "Clasificación de Walch", "Vía deltopectoral"],
                        "puntos": [
                            "La artroplastia total anatómica de hombro (TSA) es el estándar de oro para la osteoartrosis glenohumeral primaria avanzada (y necrosis avascular avanzada o artritis reumatoide con tendones sanos) bajo una condición biológica indispensable: manguito rotador completamente ÍNTEGRO y funcionante (especialmente supraespinoso y subescapular).",
                            "La morfología y desgaste de la glenoide se clasifican en la TC preoperatoria mediante la clasificación de Walch modificada: Tipo A (desgaste concéntrico: A1 leve, A2 profundo central); Tipo B (subluxación posterior de la cabeza humeral con desgaste posterior asimétrico: B1 estrechamiento posterior, B2 glenoide 'bicóncava' clásica, B3 erosión posterior monoconcava con retroversión >15° o subluxación >70 %); Tipo C (retroversión displásica >25°); y Tipo D (anteversión o subluxación anterior).",
                            "En glenoides B2 o B3 con retroversión moderada-severa (>15°–20°), el fresado excéntrico anterior excesivo destruye hueso subcondral y favorece el aflojamiento glenoideo temprano ('efecto mecedora' o rocking-horse); las soluciones actuales incluyen componentes glenoideos aumentados posteriormente, injerto óseo o elegir directamente una prótesis reversa (especialmente en mayores de 70 años con Walch B2/B3 severa).",
                            "El manejo y reparación segura del tendón del subescapular en el abordaje deltopectoral (tenotomía directa, desinserción peel o osteotomía de la tuberosidad menor) es el punto más crítico de la TSA: su falla posoperatoria causa inestabilidad anterior y fracaso del implante (proteger rotación externa pasiva las primeras 4–6 semanas).",
                            "A largo plazo, la causa más frecuente de revisión en la TSA anatómica es el aflojamiento aséptico del componente glenoideo de polietileno y la falla secundaria tardía del manguito rotador.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-hombro-avanzado.svg",
                            "Criterios anatómicos para artroplastia anatómica frente a artroplastia reversa de hombro y manejo de glenoides Walch.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Artroplastia reversa de hombro (RSA): biomecánica de Grammont y complicaciones específicas",
                        "rotulos": ["Principio de Grammont", "Medializa e inferioriza", "Scapular notching"],
                        "puntos": [
                            "Diseñada originalmente por Paul Grammont para la artropatía por desgarro masivo del manguito rotador (artrosis + ascenso humeral con pseudoparálisis), la artroplastia reversa de hombro (RSA) invierte la anatomía colocando una glenosfera convexa en la escápula y un inserto cóncavo en el húmero.",
                            "Biomecánica clave de la RSA: al MEDIALIZAR (respecto al centro nativo) e INFERIORIZAR el centro de rotación, se tensan las fibras del músculo deltoides y se incrementa significativamente su brazo de palanca abductor, permitiendo que el deltoides eleve el brazo sin necesidad de manguito rotador. Requisito absoluto: nervio axilar y músculo deltoides funcionales.",
                            "Indicaciones expandidas actuales de la RSA: 1) Artropatía por desgarro de manguito; 2) Desgarro masivo irreparable con pseudoparálisis en mayores de 65–70 años; 3) Fracturas complejas de húmero proximal (3–4 partes, luxación o split cefálico) en ancianos >70 años (superando a la hemiartroplastia por no depender de la consolidación aleatoria de las tuberosidades, aunque SIEMPRE deben reinsertarse las tuberosidades para mejorar rotación externa y estabilidad); 4) Artrosis primaria con desgaste glenoideo posterior severo Walch B2/B3/C; y 5) Revisiones de TSA o hemiartroplastia fallida.",
                            "Complicaciones propias de la RSA que todo R3 debe conocer: 1) Escotadura escapular ('scapular notching': choque repetitivo del borde medial del polietileno contra el pilar inferior de la escápula -> se previene colocando la glenosfera inferior con ligera inclinación inferior y diseños modernos ligeramente lateralizados con ángulo cuello-diáfisis de 135°–145°); 2) Luxación protésica (tensión insuficiente del deltoides o falla del subescapular); 3) Fractura por estrés de la espina escapular o acromion (por sobre-tensionamiento excesivo del deltoides, manifestada como dolor agudo posterior tras meses de excelente evolución); y 4) Infección periprotésica por Cutibacterium acnes.",
                            "Recordatorio microbiológico específico de cirugía de hombro: Cutibacterium acnes (antes Propionibacterium acnes) coloniza profundamente las glándulas sebáceas de la axila y el hombro (especialmente en hombres), causa infecciones indolentes con PCR/VSG normales y exige incubación prolongada de cultivos anaerobios (14 días); la preparación preoperatoria con peróxido de benzoilo + clorhexidina reduce significativamente su carga.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hombro-latarjet.png",
                            "Principios de estabilidad glenoidea y restauración del brazo de palanca biomecánico en el hombro.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Rehabilitación posoperatoria diferenciada y prevención de rigidez",
                        "rotulos": ["Protección del manguito", "Latarjet y subescapular", "Criterios de retorno deportivo"],
                        "puntos": [
                            "Tras reparación de manguito rotador en doble fila, existe un balance delicado entre prevenir la rigidez capsular y no arrancar los tendones antes de su cicatrización histológica (que tarda 12–16 semanas): se indica cabestrillo con almohada de abducción 4–6 semanas, ejercicios pendulares y movilidad pasiva suave supervisada, movilidad activa asistida a partir de las 6 semanas y fortalecimiento progresivo a las 10–12 semanas.",
                            "Después de un procedimiento de Latarjet, el split horizontal del subescapular (sin desinsertarlo) permite una rehabilitación mucho más ágil que la tenotomía, logrando consolidación ósea en TC hacia los 3–4 meses y retorno a deportes de contacto habitualmente entre los 4 y 6 meses una vez confirmada la unión del bloque coracoideo.",
                            "En artroplastia anatómica (TSA), proteger la reparación del subescapular es prioritario: evitar rotación externa pasiva más allá de 20°–30° y rotación interna activa contra resistencia durante las primeras 6 semanas.",
                            "En artroplastia reversa (RSA), se evita la combinación de extensión + aducción + rotación interna (llevar la mano detrás de la espalda o apoyarse con el brazo extendido al levantarse de una silla) durante las primeras 6–12 semanas por ser la posición de máximo riesgo de luxación anterior-superior.",
                            "Ante dolor inexplicado, rigidez o aflojamiento precoz tras cualquier cirugía abierta o protésica de hombro, recuerda solicitar cultivos prolongados por 14 días para Cutibacterium acnes incluso cuando la PCR y VSG resulten normales.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-hombro-avanzado.svg",
                            "Protocolos diferenciados de protección posoperatoria para manguito, Latarjet, TSA y RSA.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Patología de hombro", "Criterio / medida clave", "Técnica de elección", "Alerta específica"],
                    "filas": [
                        ["Manguito reparable >2 cm", "Goutallier <=2, retracción móvil", "Artroscopía doble fila (TOE)", "Cicatrización 12–16 sem; no forzar"],
                        ["Inestab. pérdida <13.5 % off-track", "HSI > GT (0.83 × D − d)", "Bankart artroscópico + Remplissage", "Leve limitación de rotación externa"],
                        ["Inestab. pérdida >13.5–20 %", "Atleta contacto / defecto bipolar", "Procedimiento de Latarjet (flush)", "Injerto lateralizado -> artrosis precoz"],
                        ["Artropatía de manguito", "Ascenso humeral, Goutallier 3–4", "Prótesis reversa de hombro (RSA)", "Deltoides/axilar íntegros; C. acnes"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una reparación de Bankart artroscópica aislada en una lesión off-track o con pérdida ósea glenoidea >20 %: tasa de reluxación inaceptable (>40–65 %).",
                    "Colocar el bloque óseo del Latarjet sobresaliendo lateralmente respecto a la superficie articular glenoidea: provoca artrosis glenohumeral rápida por choque humeral.",
                    "Indicar una prótesis reversa de hombro en un paciente con parálisis del nervio axilar / deltoides no funcionante: contraindicación absoluta con alto riesgo de luxación e incapacidad de elevar el brazo.",
                    "Descartar infección periprotésica de hombro solo porque la PCR y VSG son normales y los cultivos a 48 h salen negativos: Cutibacterium acnes exige incubación anaerobia de 14 días.",
                ],
                "perlas": [
                    "Goutallier grado 3–4 en corte sagital en 'Y' de RM y espacio acromiohumeral <6–7 mm indican manguito rotador crónicamente irreparable.",
                    "Fórmula del Glenoid Track: GT = (0.83 × D) − d; si el intervalo de Hill-Sachs supera el GT es 'off-track' y fracasa con Bankart aislado.",
                    "El triple efecto de Latarjet combina bloque óseo glenoideo, efecto hamaca dinámico del tendón conjunto y refuerzo capsular del ligamento coracoacromial.",
                    "La prótesis reversa medializa e inferioriza el centro de rotación para potenciar al deltoides; recuerda reinsertar las tuberosidades en fracturas de ancianos.",
                    "Dolor agudo en la parte superior/posterior del hombro meses después de una RSA exitosa obliga a descartar fractura por estrés de la espina escapular o acromion.",
                ],
            },
            "guion": {
                "entrada": "La cirugía avanzada del hombro en el R3 gira en torno a tres grandes decisiones: cuándo reparar un manguito rotador en doble fila, cómo cuantificar la pérdida ósea para elegir entre Bankart, remplissage y Latarjet, y cómo decidir entre una prótesis anatómica y una reversa. Hoy vas a dominar las fórmulas y claves técnicas que diferencian al especialista.",
                "puentes": [
                    "Empecemos por el manguito rotador: cómo leer la clasificación de Goutallier en la resonancia y qué aporta la reparación en doble fila equivalente transósea.",
                    "Pasemos ahora a la inestabilidad anterior recurrente y al concepto dinámico que cambió la ortopedia deportiva: el Glenoid Track y las lesiones off-track.",
                    "Cuando la pérdida ósea supera el umbral crítico, entra en escena el procedimiento de Latarjet: analicemos su triple efecto y cómo evitar artrosis o lesiones nerviosas.",
                    "Entremos a la artroplastia de hombro: empezando por la prótesis total anatómica y cómo leer el desgaste glenoideo posterior de Walch.",
                    "Veamos ahora la ingeniería detrás de la prótesis reversa de Grammont, sus indicaciones actuales y complicaciones propias como el scapular notching y Cutibacterium acnes.",
                    "Cerramos resumiendo las precauciones de rehabilitación específicas que protegen cada una de estas reconstrucciones.",
                ],
                "cierre": "Guarda estos tres pilares del hombro avanzado: Goutallier manda en el manguito, Glenoid Track decide entre Bankart, remplissage o Latarjet, y la integridad del manguito y del deltoides separan la prótesis anatómica de la reversa. Practícalo ahora en el caso clínico.",
            },
            "guias": [
                {"t": "Di Giacomo G, Itoi E, Burkhart SS — Evolving Concept of Bipolar Bone Loss and the Hill-Sachs Lesion (Arthroscopy 2014)", "u": "https://pubmed.ncbi.nlm.nih.gov/24384275/"},
                {"t": "AAOS Clinical Practice Guideline — Management of Rotator Cuff Injuries (2019/2025)", "u": "https://www.aaos.org/quality/quality-programs/upper-extremity-programs/rotator-cuff-injuries/"},
                {"t": "Walch et al. — Modified Walch Classification of Glenoid Morphology in Primary Glenohumeral OA (JSES 2016)", "u": "https://pubmed.ncbi.nlm.nih.gov/27045811/"},
                {"t": "AAOS / OrthoInfo — Reverse Total Shoulder Replacement & Shoulder Instability", "u": "https://orthoinfo.aaos.org/en/treatment/reverse-total-shoulder-replacement/"},
            ],
            "tarjetas": [
                card("¿Qué grado de infiltración grasa de Goutallier predice mal pronóstico y alta re-rotura tras reparar el manguito rotador?", "Goutallier grado 3 (igual grasa que músculo) y grado 4 (más grasa que músculo), evaluados en corte sagital en 'Y' de RM."),
                card("¿Qué ventaja biomecánica ofrece la reparación artroscópica del manguito en doble fila equivalente transósea (TOE)?", "Restaura casi el 100 % de la huella anatómica ('footprint'), aumenta la fuerza de fijación inicial y reduce la tasa de re-rotura en desgarros medianos-grandes."),
                card("¿Cuál es la fórmula del Glenoid Track (carril glenoideo) en la TC 3D de inestabilidad de hombro?", "GT = (0.83 × D) − d, donde D es el diámetro glenoideo estimado y d es la pérdida ósea glenoidea anterior."),
                card("¿Cuándo se clasifica una lesión bipolar de hombro como 'off-track' y qué ocurre si solo se hace Bankart?", "Cuando el intervalo de Hill-Sachs (HSI) es mayor que el Glenoid Track; la cabeza se engancha en abducción-RE y el Bankart aislado tiene altísima tasa de reluxación."),
                card("¿En qué consiste el procedimiento artroscópico de 'remplissage' y cuándo está indicado?", "Tenodesis capsulotendinosa del infraespinoso dentro del defecto de Hill-Sachs (volviéndolo extraarticular); indicado en lesiones off-track con pérdida glenoidea <13.5–15 %."),
                card("¿Cuáles son los tres componentes del 'triple efecto' estabilizador del procedimiento de Latarjet?", "1) Aumento óseo glenoideo (coracoides); 2) Efecto hamaca dinámico del tendón conjunto en abducción-RE; 3) Refuerzo capsular del ligamento coracoacromial."),
                card("¿Cómo debe posicionarse el bloque coracoideo en el Latarjet para evitar artrosis acelerada?", "Estrictamente a ras ('flush') o 1 mm medial a la superficie articular glenoidea, NUNCA sobresaliendo hacia lateral."),
                card("¿Qué nervio corre riesgo por retracción medial excesiva debajo de la coracoides durante el Latarjet?", "El nervio musculocutáneo (penetra el coracobraquial a ~3–5 cm distal a la punta de la coracoides), además del nervio axilar e inferiormente el supraescapular si los tornillos son largos."),
                card("¿Qué define a una glenoide Walch tipo B2 en la artrosis glenohumeral?", "Subluxación posterior de la cabeza humeral con erosión posterior asimétrica creando una glenoide bicóncava."),
                card("¿Cómo permite la prótesis reversa de hombro (RSA) elevar el brazo sin manguito rotador?", "Al medializar e inferiorizar el centro de rotación, aumenta la tensión y el brazo de palanca abductor del músculo deltoides (exige nervio axilar y deltoides íntegros)."),
                card("¿Qué complicación específica sospechas ante dolor agudo en el borde superior/posterior de la escápula meses después de una RSA exitosa?", "Fractura por estrés de la espina escapular o del acromion secundaria al aumento de tensión del deltoides."),
                card("¿Qué bacteria indolente es la causa principal de infección periprotésica crónica de hombro y cuánto deben incubarse sus cultivos?", "Cutibacterium acnes (antes P. acnes); requiere incubación anaerobia prolongada durante 14 días y suele cursar con PCR/VSG normales."),
            ],
            "preguntas": [
                preg("Un atleta de 22 años practicante de rugby presenta su cuarta luxación anterior traumática de hombro. La TC 3D demuestra una pérdida ósea glenoidea anterior del 22 % y una lesión de Hill-Sachs off-track. ¿Cuál es el procedimiento de elección?", ["Procedimiento de Latarjet (o injerto óseo glenoideo equivalente)", "Reparación artroscópica de Bankart aislada", "Prótesis reversa de hombro", "Fisioterapia aislada sin cirugía"], 0, "Con pérdida glenoidea >20 % en un atleta de contacto y defecto off-track, el Latarjet logra las tasas más bajas de recurrencia (<3–5 %)."),
                preg("En una paciente de 59 años con desgarro crónico del supraespinoso retraído a la glenoide (Patte 3) e infiltración grasa Goutallier grado 4 en la RM, pero con dolor leve y buena elevación activa compensada, ¿qué hallazgo predice altísimo fracaso de una reparación primaria?", ["Infiltración grasa Goutallier grado 4 (reemplazo muscular irreversible por grasa)", "Edad menor de 65 años", "Presencia de tendón bicipital íntegro", "Espacio acromiohumeral de 10 mm"], 0, "La degeneración grasa Goutallier 3–4 es irreversible incluso si el tendón se sutura, disparando la tasa de re-rotura."),
                preg("Un paciente de 25 años tiene inestabilidad anterior recurrente con pérdida ósea glenoidea mínima (6 %), pero una lesión de Hill-Sachs mediana que resulta 'off-track' en el cálculo de TC 3D. ¿Qué adición artroscópica convierte el defecto en on-track junto con el Bankart?", ["Procedimiento de remplissage (capsulotenodesis del infraespinoso en el defecto de Hill-Sachs)", "Acromioplastia anterior", "Tenotomía del bíceps", "Resección de la clavícula distal"], 0, "Cuando la pérdida glenoidea es <13.5 % pero existe Hill-Sachs enganchante off-track, Bankart + remplissage impide el enganche con baja morbilidad."),
                preg("¿Cuál es la consecuencia clínica principal de colocar el injerto coracoideo sobresaliendo lateralmente ('overhang') en el procedimiento de Latarjet?", ["Artrosis glenohumeral postquirúrgica acelerada por choque repetitivo contra la cabeza humeral", "Mejora adicional de la rotación interna", "Disminución del riesgo de artrosis", "Curación más rápida del tendón del bíceps"], 0, "El injerto debe quedar estrictamente a ras o 1 mm medial a la glenoide para no erosionar el cartílago humeral."),
                preg("Una mujer de 74 años con artropatía avanzada por desgarro masivo del manguito rotador presenta pseudoparálisis (elevación activa 40°, pasiva 140°), ascenso humeral marcado y deltoides con fuerza 5/5. ¿Qué implante está indicado?", ["Artroplastia reversa de hombro (RSA)", "Artroplastia total anatómica de hombro", "Hemiartroplastia simple", "Reparación de Bankart"], 0, "Sin manguito rotador funcionante la TSA anatómica fracasa por efecto mecedora glenoideo; la RSA con deltoides sano es el estándar de oro."),
                preg("¿Qué contraindicación ABSOLUTA impide implantar una artroplastia reversa de hombro?", ["Parálisis completa del nervio axilar con músculo deltoides no funcionante", "Desgarro irreparable del supraespinoso", "Edad de 78 años", "Desgaste posterior glenoideo Walch B2"], 0, "Toda la biomecánica elevadora y estabilizadora de la RSA depende de un músculo deltoides funcionante."),
                preg("A los 10 meses de una prótesis reversa de hombro con evolución inicial excelente, una paciente de 76 años siente un chasquido repentino al levantar una olla seguido de dolor agudo en el borde superior posterior del hombro e incapacidad súbita para elevar el brazo. La prótesis sigue reducida en la radiografía AP. ¿Qué debes buscar en radiografía axilar o TC?", ["Fractura por estrés de la espina escapular o del acromion", "Lesión de Bankart óseo", "Tendinitis del palmar largo", "Sinostosis radiocubital"], 0, "La fractura por estrés de la espina escapular/acromion es una complicación característica de la RSA por mayor carga deltoidea."),
                preg("Un hombre de 65 años presenta dolor sordo y rigidez progresiva 14 meses después de una TSA anatómica, con PCR y VSG normales. Al tomar muestras profundas de revisión, ¿qué protocolo microbiológico debes ordenar obligatoriamente?", ["Incubación prolongada anaerobia y aerobia durante 14 días para detectar Cutibacterium acnes", "Descartar cultivos porque la PCR es normal", "Cultivo de 24 horas exclusivamente", "Solo tinción de Gram en fresco"], 0, "Cutibacterium acnes crece lentamente en anaerobiosis (7–14 días) y frecuentemente no eleva los reactantes de fase aguda."),
            ],
            "caso": {
                "titulo": "Inestabilidad anterior de hombro con pérdida ósea bipolar en atleta de contacto",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un jugador de rugby de 22 años acude tras su cuarta luxación anterior de hombro derecho (la última ocurrió durmiendo). En la TC 3D con sustracción humeral mides un diámetro glenoideo estimado (D) de 30 mm con pérdida anterior (d) de 6.5 mm (21.6 % de pérdida) y un intervalo de Hill-Sachs (HSI) de 21 mm. Calculas GT = (0.83 × 30) − 6.5 = 18.4 mm (lesión OFF-TRACK). ¿Qué cirugía le ofrece el mejor control a largo plazo?",
                        "opciones": [
                            {"t": "Procedimiento de Latarjet (transferencia de coracoides con tendón conjunto a través de split del subescapular), colocando el injerto a ras de la superficie glenoidea", "ok": True, "ir": "n2", "fb": "Indicación impecable: pérdida glenoidea >20 % + lesión off-track + deporte de contacto -> Latarjet aporta el triple efecto y baja la recurrencia a <5 %."},
                            {"t": "Reparación artroscópica de Bankart aislada con 3 anclas sin tocar el hueso", "ok": False, "ir": "n1", "fb": "Error mayor: con 21.6 % de pérdida glenoidea y defecto off-track en rugby, el Bankart aislado tiene tasas de falla superiores al 50 %."},
                            {"t": "Artroplastia reversa de hombro para impedir nuevas luxaciones", "ok": False, "ir": "n1", "fb": "Contraindicación absoluta en un atleta de 22 años sin artrosis y con manguito sano."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante el procedimiento de Latarjet preparas el lecho glenoideo y fijas la coracoides con dos tornillos canulados de 4.0 mm. Al verificar la posición final antes del cierre, ¿qué dos errores técnicos críticos debes descartar obligatoriamente?",
                        "opciones": [
                            {"t": "Que el injerto sobresalga lateralmente sobre el cartílago glenoideo (causa artrosis rápida) y que los tornillos salgan excesivamente largos hacia posterior-medial (riesgo para el nervio supraescapular)", "ok": True, "ir": "fin", "fb": "Verificación de especialista: injerto estrictamente a ras (flush) y tornillos paralelos sin prominencia posterior blindan al paciente contra artrosis y parálisis supraescapular."},
                            {"t": "Que el tendón conjunto quede insertado en la coracoides, por lo que debe seccionarse", "ok": False, "ir": "n2", "fb": "Error: seccionar el tendón conjunto destruye el efecto hamaca dinámico, principal ventaja del Latarjet sobre un injerto libre."},
                            {"t": "Que los tornillos queden paralelos a la superficie articular, por lo que deben inclinarse hacia adentro de la articulación", "ok": False, "ir": "n2", "fb": "Error grave: tornillos intraarticulares destruyen la cabeza humeral en semanas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El bloque coracoideo queda a ras con fijación bicortical paralela y sin prominencia posterior. La TC a los 4 meses confirma consolidación ósea sólida y el jugador regresa al rugby competitivo a los 6 meses con hombro completamente estable.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Cirugía artroscópica avanzada de rodilla y cadera
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-dep-rodilla-cadera",
            "titulo": "Cirugía artroscópica avanzada de rodilla y cadera",
            "anio": "R3",
            "bloque": 6,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Lesiones multiligamentarias (LCP, esquina posterolateral), osteotomía tibial alta y PFA",
            "minutos": 19,
            "preguntaInicial": "Un motociclista de 31 años llega con luxación de rodilla reducida en ambulancia y signo de cajón posterior positivo más prueba del dial (Dial test) positiva tanto a 30° como a 90° de flexión: ¿qué dos estructuras anatómicas están lesionadas, qué evaluación vascular inmediata es obligatoria antes de planear cualquier reconstrucción y por qué debes reparar la esquina posterolateral junto con el ligamento cruzado?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La medicina deportiva y la preservación articular en el nivel R3 trascienden la meniscectomía o el LCA aislado para abordar tres escenarios de alta complejidad anatómica y biomecánica: las lesiones multiligamentarias de rodilla (LCP y esquina posterolateral), la osteotomía tibial alta (HTO) para descargar el compartimento medial en adultos jóvenes con varo, y la cirugía artroscópica de preservación de cadera en el pinzamiento femoroacetabular (PFA). En los tres campos, respetar la alineación ósea y las estructuras secundarias es el secreto que distingue una cirugía duradera de una recidiva temprana.",
                "secciones": [
                    {
                        "h": "1. Lesiones multiligamentarias de rodilla, LCP y esquina posterolateral (EPL)",
                        "rotulos": ["Vascular primero (ITB)", "Schenck KD I–V", "Dial test 30° vs 90°"],
                        "puntos": [
                            "Toda lesión multiligamentaria (rotura >=2 de los 4 ligamentos mayores: LCA, LCP, LCM y LCL/EPL) se comporta como una luxación de rodilla (incluso si llegó reducida espontáneamente): la prioridad #1 absoluta en urgencias es descartar lesión de la ARTERIA POPLÍTEA (~10–20 %, riesgo de amputación si la isquemia supera 6–8 h) mediante exploración de pulsos e índice tobillo-brazo (ITB <0.9 -> angio-TC inmediata; signos duros -> cirugía vascular de urgencia) y documentar la función del NERVIO PERONEO COMÚN (lesionado en 20–30 %, especialmente en lesiones de la esquina posterolateral).",
                            "La clasificación anatómica de Schenck categoriza las luxaciones de rodilla en KD-I (un cruzado + colateral), KD-II (LCA + LCP aislados), KD-III (ambos cruzados + un colateral: IIIM medial o IIIL lateral —la más frecuente—), KD-IV (todos los ligamentos) y KD-V (fractura-luxación), añadiendo 'C' si hay lesión arterial y 'N' si hay lesión nerviosa.",
                            "El ligamento cruzado posterior (LCP, con fascículos anterolateral —tenso en flexión, el más fuerte— y posteromedial —tenso en extensión—) es el principal freno a la traslación posterior tibial; las lesiones aisladas grado I–II (<10 mm) suelen manejarse exitosamente con rehabilitación dirigida al cuádriceps y férula dinámica de soporte tibial anterior, mientras que las grado III (>10–12 mm), avulsiones óseas desplazadas o lesiones combinadas (LCP + EPL) requieren reconstrucción quirúrgica.",
                            "La esquina posterolateral (EPL) está integrada por tres estabilizadores estáticos mayores: ligamento colateral lateral (LCL), tendón del poplíteo y ligamento popliteofibular. Su diagnóstico clínico clave es la PRUEBA DEL DIAL (rotación externa tibial comparativa en prono): un aumento >=10° solo a 30° de flexión indica lesión aislada de la EPL; un aumento >=10° tanto a 30° como a 90° indica lesión COMBINADA de EPL + LCP.",
                            "Regla biomecánica de oro en rodilla multiligamentaria: reconstruir un LCA o LCP dejando una esquina posterolateral inestable o un varo óseo no corregido conduce al fracaso mecánico precoz del injerto cruzado; hoy la reconstrucción anatómica de EPL (técnica de LaPrade con aloinjerto reconstruyendo LCL, poplíteo y popliteofibular) supera ampliamente a la reparación simple de partes blandas.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hto-cadera.png",
                            "Osteotomía tibial alta valguizante de apertura medial con placa bloqueada y anatomía artroscópica del pinzamiento femoroacetabular tipo Cam y reparación labral.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Estrategia temporal y técnica en rodilla multiligamentaria",
                        "rotulos": ["Aguda (<3 sem) vs diferida", "Secuencia de tensado", "Prevención artrofibrosis"],
                        "puntos": [
                            "El momento quirúrgico en lesiones multiligamentarias sin urgencia vascular/abierta suele situarse en fase aguda temprana (dentro de las primeras 2–3 semanas una vez baja el edema y la piel permite cirugía segura), logrando mejores resultados funcionales que el manejo diferido crónico, o bien en dos tiempos si existe rigidez severa inicial o fijador externo por inestabilidad grosera.",
                            "Las lesiones del complejo medial (LCM) a menudo cicatrizan adecuadamente con ortesis articulada (salvo lesión tipo Stener del LCM con interposición de la pata de ganso o avulsión tibial distal irreductible), mientras que las lesiones agudas de la esquina posterolateral (avulsión del peroné / signo del arco) rara vez cicatrizan estables y exigen reparación/reconstrucción temprana.",
                            "En la reconstrucción simultánea de múltiples ligamentos se deben planificar cuidadosamente la orientación de los túneles óseos (en especial en el cóndilo femoral lateral para evitar convergencia entre el túnel del LCA y los túneles de LCL/poplíteo) y el orden de fijación: primero se reduce y tensa el LCP (a 90° de flexión con cajón anterior reduciendo el escalón tibiofemoral) para restablecer la posición neutra central, luego la EPL (a 30° en rotación neutra/valgo ligero) y finalmente el LCA (cerca de extensión).",
                            "Tras una luxación de rodilla con lesión del nervio peroneo común, se coloca férula antiequino (AFO) inmediata para prevenir contractura del Aquiles y se evalúa el nervio durante el abordaje lateral; ~50 % recuperan función útil si el nervio está en continuidad, mientras que una sección completa o ausencia de recuperación a los 12–18 meses puede tratarse con transferencia del tendón tibial posterior.",
                            "La complicación más frecuente tras cirugía multiligamentaria es la artrofibrosis (rigidez): la movilización temprana protegida (evitando sobrecarga posterior de isquiotibiales los primeros meses tras reconstrucción de LCP) y la liberación artroscópica precoz si no alcanza 90° de flexión a las 8–12 semanas salvan el arco de movimiento.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-rodilla-cadera.svg",
                            "Algoritmo integrado de rodilla multiligamentaria, planificación de HTO en punto de Fujisawa y pinzamiento femoroacetabular.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Osteotomía tibial alta (HTO): biomecánica, selección de paciente y punto de Fujisawa",
                        "rotulos": ["Varo tibial MPTA <85°", "Punto de Fujisawa 62 %", "Bisagra lateral intacta"],
                        "puntos": [
                            "La osteotomía tibial alta valguizante (HTO) es la cirugía estrella de preservación articular en el adulto joven o de mediana edad físicamente activo (<55–60 años, IMC razonable, no fumador) que presenta osteoartrosis unicompartimental MEDIAL sintomática (o lesión condral/meniscal medial tras meniscectomía, o inestabilidad crónica con varo de empuje lateral 'varus thrust') asociada a deformidad en varo de origen tibial (ángulo tibial proximal medial MPTA <85° en tele-radiografía en bipedestación con carga).",
                            "Antes de indicar una HTO debe analizarse el origen exacto del varo en la tele-radiografía de miembros inferiores (eje mecánico desde el centro de la cabeza femoral al centro del tobillo): si el varo proviene de la tibia (MPTA bajo) se hace HTO; si proviene del fémur distal (LDFA >90°) se realiza osteotomía femoral distal (DFO) para evitar crear una interlínea articular oblicua patológica (>5°).",
                            "Meta de corrección clásica en artrosis medial: trasladar el eje mecánico desde el compartimento medial artrósico hacia el PUNTO DE FUJISAWA (aproximadamente el 62 % del ancho de la meseta tibial desde el borde medial, justo lateral a la espina tibial lateral —o 55–57 % en casos más leves/lesiones condrales para evitar sobrecorrección excesiva—), logrando un valgo mecánico leve de 2°–4°.",
                            "La técnica más difundida actualmente es la HTO de APERTURA MEDIAL biplanar (dejando la tuberosidad tibial intacta en el fragmento distal o proximal según planeación, para proteger la altura de la rótula y evitar patela baja), fijada con placa bloqueada de ángulo fijo de alta estabilidad (tipo TomoFix), que permite apoyo progresivo precoz y no requiere osteotomía de peroné ni disección del nervio peroneo (grandes ventajas sobre la antigua HTO de cierre lateral).",
                            "Tres detalles técnicos que definen el éxito de la apertura medial: 1) Preservar SIEMPRE íntegra la bisagra cortical lateral (terminando el corte a ~1 cm del borde lateral justo a la altura de la punta superior de la cabeza del peroné, zona segura de Takeuchi) —una fractura de la bisagra lateral inestabiliza el montaje y causa pérdida de corrección—; 2) Mantener la abertura posterior mayor que la anterior (relación 3:2) para NO aumentar inadvertidamente la pendiente tibial posterior (lo cual sobrecargaría el LCA); y 3) Proteger los vasos poplíteos posteriores flexionando la rodilla con separador radiolúcido pegado a la cortical posterior.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hto-cadera.png",
                            "Osteotomía tibial alta biplanar de apertura medial respetando la bisagra cortical lateral y protegiendo la pendiente tibial.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Pinzamiento femoroacetabular (PFA): morfología Cam, Pincer y exploración clínica",
                        "rotulos": ["Cam vs Pincer", "Ángulo alfa y LCEA", "Signo de la C y FADIR"],
                        "puntos": [
                            "El pinzamiento femoroacetabular (PFA, descrito por Ganz) es un conflicto mecánico dinámico entre el fémur proximal y el reborde acetabular durante la flexión y rotación interna de la cadera, constituyendo una causa mayor de dolor inguinal en adultos jóvenes activos y un precursor demostrado de osteoartrosis precoz de cadera.",
                            "Morfología tipo CAM (más frecuente en varones jóvenes deportistas, fútbol/hockey): pérdida de esfericidad en la unión cabeza-cuello femoral anterosuperior ('joroba' o deformidad en empuñadura de pistola, ángulo alfa >55°–60° en proyección de Dunn 45°/90° o RM radial). Al flexionar la cadera, la joroba entra en el acetábulo y genera cizallamiento que despega el cartílago articular acetabular del hueso subcondral ('delaminación condral en alfombra').",
                            "Morfología tipo PINCER (más frecuente en mujeres de mediana edad): sobrecobertura acetabular focal (retroversión acetabular con 'signo del lazo o cross-over' y signo de la pared posterior) o global (coxa profunda / protrusio acetabuli, ángulo centro-borde lateral de Wiberg LCEA >40°). Al flexionar, el cuello femoral impacta contra el borde óseo aplastando y osificando el LABRUM acetabular (daño cartilaginoso más lineal y tardío). En >70 % de los pacientes coexiste una morfología MIXTA (Cam + Pincer).",
                            "Clínicamente el paciente señala dolor profundo en la ingle abarcando la cadera con pulgar e índice ('signo de la C'), exacerbado al estar sentado largo tiempo, subir al coche o hacer sentadillas profundas. En la exploración física existe limitación de la rotación interna con la cadera en 90° de flexión y prueba de pinzamiento anterior FADIR (Flexión + Aducción + Rotación Interna) francamente positiva.",
                            "Estudio de imagen obligatorio: radiografía AP pélvica bien centrada (medir LCEA, índice de Tönnis y signo del cross-over) + proyección axial de Dunn a 45° (medir ángulo alfa) + RM o artro-RM de cadera para evaluar roturas del labrum, delaminación condral y edema subcondral, más TC 3D si se planea resección compleja o ante sospecha de torsión femoral anormal.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-rodilla-cadera.svg",
                            "Diferencias radiológicas y biomecánicas entre morfología Cam, Pincer y displasia acetabular (LCEA <20°).",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Artroscopía de cadera en PFA: indicaciones, técnica y contraindicaciones mayores",
                        "rotulos": ["Reparación labral + osteoplastia", "Cierre capsular", "Límites: artrosis y displasia"],
                        "puntos": [
                            "El tratamiento inicial del PFA sintomático incluye fisioterapia dirigida al control pélvico y fortalecimiento del core/glúteo medio, modificación de actividades en flexión profunda y AINE; cuando los síntomas persisten tras 3–6 meses, los ensayos aleatorizados multicéntricos (UK FASHIoN, FAIT) han demostrado superioridad clínica significativa de la artroscopía de cadera frente a la fisioterapia continuada.",
                            "La cirugía artroscópica moderna de cadera (bajo tracción controlada en mesa ortopédica, idealmente sin poste perineal para evitar neuropraxia pudenda) consta de cuatro pilares técnicos: 1) Resección ósea de la sobrecobertura acetabular (acetabuloplastia en Pincer); 2) REPARACIÓN anatómica del labrum con anclas (superior al desbridamiento porque el labrum mantiene el sello de succión hidrostática y la estabilidad articular; si el labrum es irreparable se reconstruye con injerto); 3) Osteocondroplastia femoral (resección de la joroba Cam comprobando bajo fluoroscopía y visión dinámica libre de choque); y 4) CIERRE CAPSULAR rutinario del ligamento iliofemoral al finalizar para evitar microinestabilidad o luxación iatrogénica posoperatoria.",
                            "Contraindicaciones mayores donde la artroscopía de cadera FRACASA y acelera la progresión a prótesis total: 1) Osteoartrosis avanzada con espacio articular remanente <2 mm (Tönnis grado >=2–3); y 2) DISPLASIA ACETABULAR verdadera (ángulo centro-borde lateral LCEA <20°): hacer una resección del borde acetabular o una capsulotomía en una cadera displásica provoca subluxación e inestabilidad catastrófica (la displasia sintomática sin artrosis se trata con osteotomía periacetabular de Ganz —PAO—, NO con artroscopía aislada).",
                            "Complicaciones propias de la artroscopía de cadera: neuropraxia del nervio pudendo (por tracción contra poste perineal —limitar tiempo de tracción <90–120 min o usar mesa sin poste—), lesión del nervio femorocutáneo lateral en el portal anterior, lesión condral iatrogénica al entrar, subcorrección residual del Cam (causa #1 de cirugía de revisión) y osificación heterotópica (se previene con AINE posoperatorios como naproxeno o indometacina 2–3 semanas).",
                            "La rehabilitación posartroscopía de cadera inicia con bicicleta estacionaria sin resistencia y circunducción pasiva precoz para evitar adherencias capsulolabrales, apoyo parcial protegido 2–4 semanas (protegiendo el cierre capsular y la osteoplastia femoral contra fractura de cuello) y retorno deportivo progresivo hacia los 4–6 meses.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hto-cadera.png",
                            "Principio de osteocondroplastia femoral y preservación del sello de succión labral mediante anclaje artroscópico.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Integración de criterios de preservación articular frente a reemplazo protésico",
                        "rotulos": ["Conservar hueso nativo", "Alineación global", "Selección del paciente"],
                        "puntos": [
                            "Tanto en la rodilla (HTO/DFO y cirugía multiligamentaria) como en la cadera (artroscopía de PFA y PAO), la cirugía de preservación articular tiene como denominador común restaurar la mecánica antes de que el cartílago alcance el colapso hueso-sobre-hueso.",
                            "Una perla práctica compartida por rodilla y cadera: el tabaquismo activo eleva exponencialmente el riesgo de pseudoartrosis en una osteotomía tibial de apertura medial (>10 mm de brecha suele beneficiarse de injerto óseo autólogo o sustituto estructural y cese tabáquico obligatorio) y empeora la cicatrización labral.",
                            "En pacientes jóvenes con insuficiencia crónica del LCA + varo constitucional severo + aumento marcado de la pendiente tibial posterior (>12°–14°) que ya sufrieron una o dos re-roturas del injerto de LCA, realizar una osteotomía tibial correctora de la pendiente posterior (osteotomía deflexora) y del varo —en uno o dos tiempos con la revisión del LCA— es indispensable para detener los fracasos repetidos.",
                            "Nunca indiques una HTO en pacientes con artrosis tricompartimental o lateral avanzada, artritis inflamatoria (artritis reumatoide), arco de movilidad <90° o déficit de extensión >10°–15°, ni inestabilidad ligamentaria no resuelta.",
                            "La documentación objetiva con escalas de resultados reportados por el paciente (IKDC/KOOS en rodilla; iHOT-12/HOS en cadera) permite auditar la recuperación funcional y guiar el retorno seguro al deporte.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-rodilla-cadera.svg",
                            "Resumen de criterios de selección y contraindicaciones en cirugía de preservación articular de rodilla y cadera.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario", "Prueba / medida diagnóstica", "Conducta de elección", "Trampa a evitar"],
                    "filas": [
                        ["Rodilla multiligamentaria", "ITB (<0.9 -> angio-TC) + Dial test", "Descartar vascular -> reconstr. LCP + EPL", "Dejar EPL rota (rompe el LCA/LCP)"],
                        ["Artrosis medial + varo joven", "Tele-Rx: MPTA <85°, cartílago lat. sano", "HTO apertura medial -> punto Fujisawa", "Romper bisagra lateral / subir pendiente"],
                        ["PFA Cam / Pincer", "FADIR +, Dunn alfa >55°–60°, RM", "Artroscopía: reparar labrum + Cam + cápsula", "Operar con espacio <2 mm o displasia"],
                        ["Displasia acetabular joven", "LCEA <20° en AP pelvis", "Osteotomía periacetabular (PAO)", "Hacer artroscopía aislada (inestabilidad)"],
                    ],
                },
                "banderas_rojas": [
                    "Luxación de rodilla o lesión multiligamentaria con ITB <0.9 o pulsos asimétricos: angio-TC inmediata o exploración vascular (riesgo de amputación si la isquemia arterial supera 6–8 horas).",
                    "Artroscopía de cadera en una displasia acetabular verdadera (LCEA <20°) o artrosis con espacio articular <2 mm: contraindicada; provoca inestabilidad severa o progresión rápida a ATC.",
                    "Fractura de la bisagra cortical lateral durante una HTO de apertura medial: requiere estabilización inmediata (tornillo o placa lateral adicional) para evitar pérdida de corrección y no unión.",
                    "Aumentar la pendiente tibial posterior en una HTO de apertura medial (abriendo demasiado adelante): incrementa la traslación tibial anterior y sobrecarga o rompe el LCA.",
                ],
                "perlas": [
                    "Dial test positivo (+10° RE) solo a 30° = esquina posterolateral aislada; positivo a 30° Y a 90° = esquina posterolateral + LCP.",
                    "Punto de Fujisawa en HTO valguizante: ~62 % del ancho de la meseta tibial desde el borde medial (justo lateral a la espina tibial lateral).",
                    "En PFA: el Cam (ángulo alfa >55°–60°) produce delaminación del cartílago acetabular ('alfombra'); el Pincer (sobrecobertura) aplasta el labrum.",
                    "La causa #1 de cirugía de revisión tras artroscopía de cadera por PFA es la resección INCOMPLETA de la deformidad Cam.",
                    "Cerrar rutinariamente la cápsula (ligamento iliofemoral) y reparar (no solo resecar) el labrum optimizan estabilidad y longevidad en artroscopía de cadera.",
                ],
            },
            "guion": {
                "entrada": "Cuando un paciente joven sufre una luxación de rodilla, presenta artrosis medial en varo a los cuarenta años o acude con dolor inguinal por pinzamiento de cadera, tu objetivo ya no es poner una prótesis, sino salvar su articulación nativa. Hoy vamos a dominar la rodilla multiligamentaria, la osteotomía tibial alta y la artroscopía moderna de cadera.",
                "puentes": [
                    "Empecemos en urgencias y quirófano con la rodilla multiligamentaria: primero la arteria poplítea, luego la interpretación exacta del Dial test y la esquina posterolateral.",
                    "Revisemos la estrategia temporal, la secuencia de tensado de ligamentos y cómo prevenir la artrofibrosis tras una luxación de rodilla.",
                    "Pasemos ahora a la preservación de la rodilla en varo: cómo planificar una osteotomía tibial alta al punto de Fujisawa protegiendo la bisagra lateral y la pendiente tibial.",
                    "Subamos a la cadera del adulto joven para analizar la biomecánica del pinzamiento femoroacetabular tipo Cam y Pincer y sus ángulos radiográficos clave.",
                    "Entremos a la artroscopía de cadera: por qué se repara el labrum, por qué se cierra la cápsula y las dos contraindicaciones que jamás debes cruzar —artrosis y displasia.",
                    "Cerramos integrando los criterios de selección del paciente, la corrección de pendiente en revisiones de LCA y el seguimiento funcional.",
                ],
                "cierre": "Llévate estas cuatro claves: en rodilla multiligamentaria descarta siempre la arteria poplítea y repara la EPL; en HTO apunta al punto de Fujisawa sin romper la bisagra lateral; y en PFA repara el labrum, reseca por completo el Cam, cierra la cápsula y nunca operes por artroscopía una displasia severa ni un espacio menor de 2 milímetros. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "LaPrade et al. — Posterolateral Corner of the Knee: Anatomy, Diagnosis, and Reconstruction (AJSM / JAAOS)", "u": "https://pubmed.ncbi.nlm.nih.gov/20489217/"},
                {"t": "Griffin et al. — Hip Arthroscopy vs Best Conservative Care for FAI (UK FASHIoN Trial, Lancet 2018)", "u": "https://pubmed.ncbi.nlm.nih.gov/29893223/"},
                {"t": "ESSKA Consensus — Osteotomy Around the Painful Degenerative Varus Knee (KSSTA 2022)", "u": "https://pubmed.ncbi.nlm.nih.gov/35147727/"},
                {"t": "AAOS / OrthoInfo — Femoroacetabular Impingement (FAI) & Posterior Cruciate Ligament Injuries", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/femoroacetabular-impingement/"},
            ],
            "tarjetas": [
                card("¿Qué evaluación vascular es obligatoria en toda luxación de rodilla o lesión multiligamentaria?", "Exploración de pulsos e índice tobillo-brazo (ITB); si ITB <0.9 realizar angio-TC inmediata (lesión de arteria poplítea en 10–20 %)."),
                card("¿Cómo se interpreta la prueba del dial (Dial test) a 30° y 90° de flexión de rodilla?", "Aumento >=10° de rotación externa solo a 30° = lesión aislada de esquina posterolateral (EPL); positivo tanto a 30° como a 90° = lesión combinada de EPL + LCP."),
                card("¿Cuáles son los tres estabilizadores estáticos mayores de la esquina posterolateral (EPL) de la rodilla?", "Ligamento colateral lateral (LCL), tendón del poplíteo y ligamento popliteofibular."),
                card("¿Qué ocurre si se reconstruye un LCA o LCP sin corregir una lesión concomitante de la esquina posterolateral?", "Sobrecarga biomecánica en varo y rotación externa que provoca el fracaso y elongación precoz del injerto del ligamento cruzado."),
                card("¿Qué es el punto de Fujisawa en la planificación de una osteotomía tibial alta valguizante (HTO)?", "El punto situado aproximadamente al 62 % del ancho de la meseta tibial desde el borde medial (justo lateral a la espina tibial lateral) donde debe pasar el eje mecánico."),
                card("¿Qué ángulo en la tele-radiografía confirma que la deformidad en varo se origina en la tibia proximal (indicando HTO)?", "Ángulo tibial proximal medial (MPTA) <85° (normal ~87°); si el LDFA femoral es >90° el origen es femoral."),
                card("¿Cómo afecta a la pendiente tibial posterior el abrir más la parte anterior que la posterior en una HTO de apertura medial?", "Aumenta la pendiente tibial posterior, lo que incrementa la traslación tibial anterior y sobrecarga el LCA (la brecha posterior debe ser mayor en proporción 3:2)."),
                card("¿Qué diferencia la morfología Cam de la Pincer en el pinzamiento femoroacetabular (PFA)?", "Cam: joroba en unión cabeza-cuello femoral (ángulo alfa >55°–60°, delamina el cartílago acetabular); Pincer: sobrecobertura acetabular (aplasta/osifica el labrum)."),
                card("¿Cuál es la maniobra clínica de provocación más sensible para el pinzamiento femoroacetabular anterior?", "Prueba de FADIR (Flexión a 90° + Aducción + Rotación Interna) reproduciendo el dolor inguinal ('signo de la C')."),
                card("¿Cuáles son las dos contraindicaciones mayores para realizar una artroscopía de cadera por PFA?", "1) Artrosis avanzada con espacio articular <2 mm (Tönnis >=2–3); 2) Displasia acetabular verdadera (LCEA <20°, candidata a osteotomía periacetabular PAO)."),
                card("¿Cuál es la causa más frecuente de revisión tras una artroscopía de cadera por PFA?", "Resección ósea insuficiente (subcorrección residual) de la deformidad tipo Cam."),
                card("¿Por qué se cierra rutinariamente la cápsula articular (ligamento iliofemoral) al terminar una artroscopía de cadera?", "Para preservar la estabilidad anterior de la cadera y prevenir microinestabilidad dolorosa o subluxación posoperatoria."),
            ],
            "preguntas": [
                preg("Un paciente de 30 años sufre traumatismo de alta energía en rodilla derecha. Presenta cajón posterior grado III y una prueba del dial con +15° de rotación externa respecto a la rodilla sana tanto a 30° como a 90° de flexión. ¿Qué estructuras están lesionadas?", ["Esquina posterolateral (EPL) Y ligamento cruzado posterior (LCP)", "Esquina posterolateral aislada con LCP intacto", "Ligamento colateral medial aislado", "Menisco medial únicamente"], 0, "El Dial test positivo únicamente a 30° indica EPL aislada; cuando permanece positivo a 90° indica lesión combinada de EPL + LCP."),
                preg("Antes de programar la reconstrucción ligamentaria de un paciente que llegó con luxación de rodilla reducida en ambulancia y pulsos pedios disminuidos con ITB de 0.78, ¿cuál es el paso inmediato obligatorio?", ["Solicitar angio-TC urgente de extremidad inferior (y consulta de cirugía vascular) para descartar lesión de arteria poplítea", "Colocar una férula y solicitar RM ambulatoria en 2 semanas", "Pasar de inmediato a reconstrucción artroscópica del LCA", "Administrar AINE y observar 48 horas"], 0, "Un ITB <0.9 tras luxación de rodilla exige angio-TC urgente por el alto riesgo de lesión intimal o trombosis poplítea."),
                preg("Un carpintero activo de 44 años no fumador presenta dolor medial severo de rodilla por artrosis unicompartimental medial (compartimento lateral y patelofemoral sanos, arco 0°–130°). La tele-radiografía muestra 8° de varo con MPTA de 81° y LDFA normal de 87°. ¿Cuál es la cirugía de preservación ideal?", ["Osteotomía tibial alta (HTO) valguizante de apertura medial llevando el eje mecánico hacia el punto de Fujisawa (~62 %)", "Artroplastia total de rodilla con bisagra", "Osteotomía femoral distal en varo", "Meniscectomía total lateral"], 0, "Joven activo con artrosis medial aislada y varo de origen tibial (MPTA <85°) es el candidato clásico de HTO de apertura medial."),
                preg("Durante una HTO de apertura medial, ¿qué precaución técnica evita aumentar peligrosamente la pendiente tibial posterior?", ["Mantener una brecha de apertura más amplia posteriormente que anteriormente (proporción ~3:2) y proteger la bisagra lateral", "Abrir únicamente la cortical anterior sobre la tuberosidad tibial", "Fracturar intencionalmente la cortical lateral para facilitar la apertura", "Resecar 15 mm de cabeza de peroné"], 0, "Abrir más adelante que atrás incrementa la pendiente posterior tibial y sobrecarga el LCA."),
                preg("Un futbolista de 26 años consulta por dolor inguinal profundo al hacer sentadillas y girar ('signo de la C'), rotación interna limitada a 10° y prueba FADIR positiva. La proyección de Dunn 45° muestra ángulo alfa de 72°, LCEA de 30° y espacio articular de 4.5 mm. ¿Qué tipo de lesión predomina y qué daño intraarticular produce típicamente?", ["Pinzamiento tipo Cam; produce cizallamiento y delaminación del cartílago acetabular anterosuperior", "Pinzamiento tipo Pincer puro; produce coxa protrusa", "Displasia severa; requiere PAO", "Artrosis terminal Tönnis 3; requiere ATC"], 0, "Ángulo alfa >55°–60° con LCEA normal (30°) define morfología Cam, característica por delaminar el cartílago acetabular."),
                preg("Una bailarina de 24 años consulta por dolor inguinal crónico con rotura del labrum en la RM; sin embargo, en la radiografía AP de pelvis mides un ángulo centro-borde lateral (LCEA) de 14° (espacio articular conservado). ¿Por qué está CONTRAINDICADA una artroscopía de cadera aislada con acetabuloplastia?", ["Porque presenta displasia acetabular verdadera (LCEA <20°); recortar el borde o abrir la cápsula empeora la inestabilidad y acelera el fracaso (candidata a PAO)", "Porque la edad de 24 años es demasiado joven para artroscopía", "Porque el labrum no duele en la displasia", "Porque requiere artroplastia total inmediata"], 0, "La displasia acetabular verdadera (LCEA <20°) se trata redirigiendo el acetábulo mediante osteotomía periacetabular (PAO), nunca resecando el borde por artroscopía."),
                preg("En una artroscopía de cadera por pinzamiento femoroacetabular con desgarro reparable del labrum, ¿por qué se prefiere la REPARACIÓN del labrum con anclas sobre su resección simple?", ["Porque preserva el sello de succión hidrostática de la cadera, distribuye mejor las cargas y ofrece mejores resultados funcionales y menor progresión artrósica", "Porque la reparación impide que vuelva a crecer hueso Cam", "Porque el labrum no tiene aporte vascular en su base capsular", "Porque evita tener que hacer osteocondroplastia"], 0, "Preservar y reanclar el labrum mantiene el sellado articular y la estabilidad biomecánica de la cadera."),
                preg("Un atleta joven sufre una segunda re-rotura de reconstrucción de LCA bien posicionada; la radiografía lateral larga de tibia revela una pendiente tibial posterior de 15° (normal 7°–10°). ¿Qué factor óseo clave debe corregirse junto con la revisión del LCA?", ["La pendiente tibial posterior excesiva mediante una osteotomía tibial deflexora (de cierre anterior)", "Realizar solo una tenodesis del bíceps", "Aumentar la pendiente a 20°", "Colocar una prótesis unicompartimental"], 0, "Una pendiente tibial posterior >12°–14° multiplica la fuerza de cizallamiento anterior sobre el LCA y exige osteotomía deflexora en revisiones."),
            ],
            "caso": {
                "titulo": "Lesión multiligamentaria KD-IIIL (LCA + LCP + EPL) con sospecha vascular",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un motociclista de 31 años ingresa tras luxación de rodilla izquierda reducida en el sitio del accidente. La rodilla está globosa e inestable en varo, con cajón posterior grado III, Lachman positivo y pie izquierdo tibio con pulso pedio palpable pero ligeramente más débil que el contralateral; el índice tobillo-brazo (ITB) mide 0.82 y la dorsiflexión del tobillo es 2/5 (lesión del nervio peroneo). ¿Cuál es tu acción inmediata prioritaria?",
                        "opciones": [
                            {"t": "Inmovilizar la rodilla en férula en 20°–30° de flexión, solicitar angio-TC urgente por ITB <0.9 (consulta de cirugía vascular) y documentar/proteger la lesión del nervio peroneo", "ok": True, "ir": "n2", "fb": "Prioridad que salva la extremidad: un pulso presente pero asimétrico con ITB 0.82 (<0.9) puede ocultar un desgarro intimal de la arteria poplítea que se trombosa en horas."},
                            {"t": "Pasar de inmediato a quirófano para reconstruir artroscópicamente el LCA y el LCP sin estudio vascular", "ok": False, "ir": "n1", "fb": "Error potencialmente catastrófico: operar con bomba de artroscopía sin descartar lesión arterial (ITB 0.82) puede causar síndrome compartimental masivo e isquemia irreversible."},
                            {"t": "Dar de alta con rodillera y cita en consulta externa en 3 semanas porque el pie está tibio", "ok": False, "ir": "n1", "fb": "Inaceptable: un ITB <0.9 tras luxación de rodilla es indicación absoluta de angio-TC inmediata."},
                        ],
                    },
                    "n2": {
                        "texto": "La angio-TC descarta lesión arterial (espasmo resuelto, ITB normaliza a 1.0). La RM confirma lesión completa de LCA, LCP y esquina posterolateral (KD-IIIL). Dos semanas después, ya en quirófano para reconstrucción anatómica en un tiempo, ¿en qué orden biomecánico debes fijar y tensar los injertos y qué precaución tomas con la EPL?",
                        "opciones": [
                            {"t": "Fijar y tensar primero el LCP (a 90° reduciendo el escalón tibial) para restablecer el pivote central, luego la reconstrucción anatómica de la EPL (LaPrade) y finalmente el LCA, evitando convergencia de túneles en el cóndilo femoral lateral", "ok": True, "ir": "fin", "fb": "Ejecución quirúrgica de excelencia: reducir primero el LCP evita fijar la tibia en subluxación posterior y reconstruir la EPL protege a ambos cruzados."},
                            {"t": "Reconstruir únicamente el LCA y dejar el LCP y la esquina posterolateral sin tocar para que cicatricen solos", "ok": False, "ir": "n2", "fb": "Fracaso garantizado: sin LCP ni EPL, el LCA aislado se elonga y rompe rápidamente y la rodilla queda crónicamente inestable en varo-posterior."},
                            {"t": "Tensar primero el LCA al máximo antes de reducir el cajón posterior del LCP", "ok": False, "ir": "n2", "fb": "Error técnico grave: fijar el LCA con la tibia subluxada posteriormente bloquea la rodilla en una relación tibiofemoral patológica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La reconstrucción anatómica secuencial (LCP -> EPL -> LCA) logra una rodilla estable sin convergencia de túneles. Con férula antiequino y rehabilitación dirigida, el nervio peroneo recupera fuerza 4+/5 a los 7 meses y el paciente camina y corre suavemente al año.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Deformidades del antepié
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-dep-antepie",
            "titulo": "Deformidades del antepié",
            "anio": "R3",
            "bloque": 6,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Hallux valgus (ángulos y osteotomías), hallux rigidus y metatarsalgias/dedos en garra",
            "minutos": 19,
            "preguntaInicial": "Una mujer de 51 años consulta por dolor persistente sobre el juanete medial y callosidad plantar dolorosa bajo la cabeza del 2.° metatarsiano que no cede con calzado ancho. Las radiografías en bipedestación con carga muestran HVA de 38°, IMA de 17° e hipermovilidad sintomática de la primera articulación tarsometatarsiana: ¿por qué una osteotomía distal tipo Chevron es insuficiente y qué cirugía corrige la raíz de la deformidad?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La cirugía del antepié tiene fama engañosa de sencilla, pero pocas regiones del aparato locomotor castigan tanto una indicación mal medida o un acortamiento no planeado del primer metatarsiano. Un hallux valgus tratado sin medir ángulos en radiografías con carga o sin corregir la pronación e hipermovilidad del primer radio recurre o desencadena metatarsalgias de transferencia muy difíciles de rescatar. En esta clase dominarás el algoritmo radiográfico del hallux valgus, la estadificación y cirugía del hallux rigidus y el manejo sistemático de las metatarsalgias y deformidades de los dedos menores.",
                "secciones": [
                    {
                        "h": "1. Hallux valgus: biomecánica tridimensional y ángulos radiográficos con carga",
                        "rotulos": ["Rx en carga obligatoria", "HVA, IMA y DMAA", "Pronación y sesamoideos"],
                        "puntos": [
                            "El hallux valgus no es simplemente una prominencia ósea medial ('bunion'): es una deformidad compleja TRIDIMENSIONAL que combina desviación medial en varo del 1.er metatarsiano (metatarsus primus varus), desviación lateral en valgo y PRONACIÓN axial del primer radio, subluxación lateral relativa del complejo sesamoideo respecto a la cabeza metatarsiana y desequilibrio muscular (el aductor del hallux y el EHL/FHL actúan como cuerda de arco agravando el valgo).",
                            "Regla diagnóstica innegociable: la evaluación radiográfica SIEMPRE se realiza en proyecciones AP, lateral y oblicua EN BIPEDESTACIÓN CON CARGA (las radiografías sin carga subestiman gravemente el IMA, la subluxación de sesamoideos y el colapso del arco).",
                            "Los cuatro parámetros radiográficos clave del hallux valgus son: 1) Ángulo de hallux valgus (HVA, entre eje del 1.er MTT y falange proximal: normal <15°; leve 15°–20°; moderado 20°–40°; severo >40°); 2) Ángulo intermetatarsiano 1-2 (IMA, entre ejes del 1.er y 2.° MTT: normal <9°; leve 9°–13°; moderado 13°–15°; severo >15°); 3) Ángulo articular metatarsiano distal (DMAA o PASA, inclinación lateral de la superficie articular: normal <10°); y 4) Congruencia de la 1.ª MTF y posición de los sesamoideos.",
                            "La exploración clínica obligatoria incluye evaluar la calidad vascular/neurológica, flexibilidad de la deformidad, movilidad de la 1.ª MTF (descartar artrosis/hallux rigidus), hipermovilidad de la primera articulación tarsometatarsiana (TMT-1, prueba de traslación dorsal-plantar >8–10 mm) y queratosis plantares bajo el 2.°–3.er metatarsiano (signo de metatarsalgia de transferencia).",
                            "Principio ético y clínico fundamental: el manejo inicial es SIEMPRE conservador (calzado de puntera ancha y tacón bajo, separadores de silicona, almohadillas y plantillas) y la cirugía está indicada ÚNICAMENTE por DOLOR funcional refractario y dificultad real para calzarse, NUNCA por motivos puramente cosméticos.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hallux.png",
                            "Geometría radiográfica del hallux valgus (ángulos HVA e IMA, subluxación de sesamoideos) y corrección mediante osteotomía metafisaria o artrodesis TMT-1.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Selección quirúrgica en hallux valgus: Chevron, Scarf, Akin y procedimiento de Lapidus",
                        "rotulos": ["Chevron (leve)", "Scarf / basal (moderado)", "Lapidus (severo / hipermóvil)"],
                        "puntos": [
                            "La elección del procedimiento quirúrgico se basa en la severidad del ángulo IMA, la congruencia articular, la pronación del 1.er radio y la estabilidad de la 1.ª TMT (nunca basta resecar la exostosis medial aislada —procedimiento de Silver—, pues recurre en casi todos los casos).",
                            "Hallux valgus LEVE a moderado inicial (IMA <13°, HVA <30°, sin hipermovilidad TMT-1): osteotomía distal en V de CHEVRON (desplazamiento lateral de la cabeza metatarsiana de hasta 30–50 % del ancho, con liberación lateral controlada del ligamento sesamoideo-metatarsiano lateral y plicatura capsular medial; modernamente también mediante cirugía mínimamente invasiva MICA/PECA con tornillos biselados de 3.ª/4.ª generación).",
                            "Hallux valgus MODERADO a severo (IMA 13°–16°, HVA 30°–40°): osteotomía diafisaria en Z de SCARF (gran estabilidad inherente con dos tornillos canulados, permite traslación lateral amplia, descenso plantar ligero para evitar metatarsalgia y corrección de DMAA) u osteotomía proximal/basal (crescentic, apertura medial o Ludloff) combinada con liberación distal de partes blandas.",
                            "Hallux valgus SEVERO (IMA >15°–16°, HVA >40°), recidiva previa o HIPERMOVILIDAD sintomática de la 1.ª TMT: procedimiento de LAPIDUS modificado (artrodesis correctora de la 1.ª articulación tarsometatarsiana en los tres planos —corrigiendo IMA, pronación rotacional y flexión plantar— fijada con placas bloqueadas plantares/dorsomediales o tornillos cruzados), que ofrece la menor tasa de recurrencia a largo plazo en deformidades graves.",
                            "La osteotomía falángica de cierre medial de AKIN es un excelente gesto adyuvante (nunca aislado para un IMA alto) cuando existe hallux valgus interfalángico o desviación residual de la falange proximal tras corregir el metatarsiano. Regla de oro en toda osteotomía del 1.er MTT: evitar acortar o elevar dorsalmente la cabeza del 1.er metatarsiano para no desencadenar metatarsalgia de transferencia al 2.° metatarsiano.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-antepie-hallux.svg",
                            "Algoritmo quirúrgico del hallux valgus según IMA/hipermovilidad, clasificación del hallux rigidus y manejo de dedos menores.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Complicaciones del hallux valgus y cómo evitarlas",
                        "rotulos": ["Recurrencia (#1)", "Hallux varus iatrogénico", "Necrosis avascular"],
                        "puntos": [
                            "La RECURRENCIA de la deformidad es la complicación más frecuente a mediano plazo (~10–20 %); sus causas principales son subestimar un IMA >15° o una hipermovilidad TMT-1 haciendo un Chevron simple, no corregir la pronación del primer metatarsiano (sesamoideos siguen subluxados lateralmente) y no liberar las estructuras laterales retraídas.",
                            "El HALLUX VARUS iatrogénico (desviación medial del pulgar, clásicamente por sobrecorrección): ocurre principalmente por resección excesiva de la eminencia medial (llevándose la cresta crista), escisión del sesamoideo fibular (¡nunca extirpar rutinariamente el sesamoideo lateral!), sobretraslación de la cabeza metatarsiana o plicatura medial desmedida; si es flexible se rescata con transferencia del EHL o reconstrucción ligamentaria, y si es rígido o artrósico con artrodesis de la 1.ª MTF.",
                            "La metatarsalgia de transferencia hacia la cabeza del 2.° metatarsiano aparece cuando la osteotomía acorta o eleva (dorsiflexiona) la cabeza del 1.er metatarsiano, descargando el primer radio y transfiriendo el peso al segundo.",
                            "La necrosis avascular (NAV) de la cabeza del 1.er metatarsiano es poco frecuente pero grave cuando se combinan una osteotomía distal amplia con una liberación lateral intracapsular agresiva que destruye la red vascular plantar-lateral de la cabeza metatarsiana; preservar el plexo plantar-lateral y evitar desperiostizaciones extensas minimiza el riesgo.",
                            "En cirugía de rescate tras fracaso múltiple, artrosis severa concomitante o artritis reumatoide grave del hallux valgus, la artrodesis de la 1.ª MTF proporciona el alivio definitivo más predecible y estable.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hallux.png",
                            "Importancia de la reducción del complejo sesamoideo y prevención de elevación o acortamiento del primer metatarsiano.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Hallux rigidus: clasificación de Coughlin-Shurnas, queilectomía y artrodesis MTF",
                        "rotulos": ["Artrosis 1.ª MTF", "Queilectomía (G1–2)", "Artrodesis 1.ª MTF (G3–4)"],
                        "puntos": [
                            "El hallux rigidus es la osteoartrosis degenerativa de la 1.ª articulación metatarsofalángica (segunda patología más frecuente del primer radio tras el hallux valgus), caracterizada por pérdida progresiva y dolorosa de la DORSIFLEXIÓN del dedo gordo, prominencia de un osteofito dorsal (que roza con el calzado y comprime el nervio cutáneo dorsomedial) y dolor durante la fase de despegue de la marcha.",
                            "La clasificación clínico-radiográfica de Coughlin y Shurnas (grados 0 a 4) guía exactamente el tratamiento: Grado 0 (rigidez sin dolor, Rx normal); Grado 1 (dorsiflexión 30°–40°, dolor leve al final del arco, osteofito dorsal leve y espacio articular conservado); Grado 2 (dorsiflexión 10°–30°, osteofitos moderados, <50 % estrechamiento articular); Grado 3 (dorsiflexión <=10°, dolor constante en extremos, >50 % estrechamiento y quistes subcondrales); y Grado 4 (dolor en TODO el arco medio de movimiento —'midrange pain'— con obliteración articular).",
                            "El manejo conservador de primera línea consiste en calzado con puntera alta y suela rígida o en balancín ('rocker-bottom') más inserto rígido de fibra de carbono (extensión de Morton) para limitar la dorsiflexión dolorosa de la 1.ª MTF.",
                            "En estadios tempranos (Grados 1 y 2 sin dolor en el rango medio de movimiento), la cirugía preservadora de movimiento es la QUEILECTOMÍA DORSAL (resección del osteofito dorsal y del 25–30 % dorsal de la cabeza metatarsiana hasta lograr >=70° de dorsiflexión pasiva intraoperatoria; puede combinarse con osteotomía dorsiflexora de la falange proximal de Moberg para desplazar el arco útil hacia dorsiflexión).",
                            "En estadios avanzados (Grados 3 y 4 con dolor en el arco medio o fracaso de queilectomía), el ESTÁNDAR DE ORO mundial indiscutible es la ARTRODESIS DE LA 1.ª MTF (tasas de fusión >90–95 % y satisfacción >90 %, permitiendo incluso caminar rápido, senderismo y correr suavemente). Posición óptima de artrodesis: 10°–15° de valgo (paralelo al 2.° dedo sin chocar), 10°–15° de dorsiflexión respecto al suelo (el pulpejo toca el piso con ligera presión permitiendo pasar la punta de un dedo bajo la falange proximal simulando carga) y rotación neutra. La artroplastia protésica (implantes sintéticos de polivinilo/silicona) presenta tasas de fracaso y revisión superiores a la artrodesis.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-antepie-hallux.svg",
                            "Selección entre queilectomía dorsal (grados 1–2) y artrodesis de la 1.ª MTF (grados 3–4) en el hallux rigidus.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Metatarsalgias, rotura de placa plantar y neuroma de Morton",
                        "rotulos": ["Placa plantar (dedo en V)", "Osteotomía de Weil", "Neuroma de Morton (3.er espacio)"],
                        "puntos": [
                            "La metatarsalgia (dolor plantar bajo las cabezas de los metatarsianos menores 2.°–4.°) se clasifica en primaria (factores anatómicos propios: 2.° MTT excesivamente largo, equino de gastrocnemio), secundaria (enfermedades sistémicas, gota, artritis reumatoide, fractura por estrés de Freiberg —osteocondrosis de la 2.ª cabeza MTT en adolescentes—) y iatrogénica o de transferencia (tras cirugía del 1.er radio o fracturas mal consolidadas).",
                            "La rotura degenerativa de la PLACA PLANTAR de la 2.ª MTF es la causa más común de inestabilidad dolorosa del segundo dedo: inicia como 'sinovitis de la 2.ª MTF' con dolor plantar distal, prueba del cajón vertical positiva (Lachman del dedo), separación progresiva entre 2.° y 3.er dedo ('signo del dedo en V') y finalmente subluxación/luxación dorsal en dedo cruzado ('crossover toe').",
                            "El tratamiento conservador de metatarsalgias y lesiones tempranas de placa plantar (plantilla con barra o almohadilla retrocapital justo proximal a las cabezas metatarsianas, calzado con balancín y estiramiento de gastrocnemio) resuelve >75 % de los casos. Si fracasa, la cirugía combina reparación directa de la placa plantar (abordaje dorsal o plantar) con osteotomía de acortamiento distal oblicua de WEIL (controlando rigurosamente no acortar más de 3–5 mm para prevenir el 'dedo flotante' —floating toe—, complicación más común de Weil).",
                            "El neuroma de Morton no es un tumor verdadero sino una fibrosis perineural compresiva del nervio digital plantar común bajo el ligamento intermetatarsiano transverso profundo, localizado clásicamente en el 3.er espacio intermetatarsiano (~70–80 %, donde se anastomosan ramas del plantar medial y lateral), seguido del 2.° espacio.",
                            "Cursa con dolor urente plantar irradiado a los dos dedos adyacentes que alivia al quitarse el zapato y masajear el pie, con signo de compresión lateral de Mulder positivo (chasquido doloroso al apretar las cabezas MTT). Tras falla de calzado ancho, almohadilla metatarsiana e infiltración única (no repetir esteroides para no romper la placa plantar ni atrofiar la grasa), se realiza neurectomía por abordaje dorsal (menor riesgo de cicatriz plantar dolorosa) dividiendo el ligamento intermetatarsiano y seccionando el nervio proximalmente dentro de músculo sano.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hallux.png",
                            "Distribución biomecánica de cargas del antepié entre el primer radio y los metatarsianos menores.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Deformidades de los dedos menores: martillo, mazo y garra",
                        "rotulos": ["Martillo vs Mazo vs Garra", "Flexible vs rígido", "Corrección escalonada"],
                        "puntos": [
                            "Definición exacta de las tres deformidades de dedos menores para evitar confusión en consulta y examen: 1) Dedo en MARTILLO ('hammertoe'): flexión de la IFP (con MTF neutra o levemente extendida e IFD neutra o extendida); 2) Dedo en MAZO ('mallet toe'): flexión aislada de la IFD (queratosis en la punta del dedo); y 3) Dedo en GARRA ('claw toe'): hiperextensión marcada de la MTF + flexión tanto de la IFP como de la IFD (suele ser bilateral y obliga a descartar causa neurológica como Charcot-Marie-Tooth, diabetes o lesión medular).",
                            "El paso exploratorio decisivo es distinguir si la deformidad es FLEXIBLE (corrige pasivamente al aplicar presión bajo la cabeza metatarsiana —prueba de Kelikian-Ducroquet—) o RÍGIDA (contractura capsular fija).",
                            "En dedos en martillo o garra FLEXIBLES que no ceden con calzado profundo y ortesis de silicona, las cirugías de partes blandas bastan: transferencia del flexor largo de los dedos (FDL) al aparato extensor de la falange proximal (procedimiento de Girdlestone-Taylor) para convertir el flexor en depresor de la MTF, o tenotomía flexora percutánea en el dedo en mazo flexible.",
                            "En dedos RÍGIDOS se requiere corrección ósea: artrodesis de la IFP (preferida en deformidades severas o inestables con clavija o implante intramedular) o resección artroplástica de la cabeza de la falange proximal (DuVries), añadiendo obligatoriamente liberación dorsal de la cápsula MTF y alargamiento en Z del tendón extensor si existe hiperextensión MTF fija.",
                            "Regla de cuidado posoperatorio en el antepié: el edema distal del pie tarda fisiológicamente de 3 a 6 meses en desaparecer por completo; advertir esto al paciente desde la consulta preoperatoria y usar zapato posoperatorio rígido de suela plana durante 4–6 semanas evita ansiedad innecesaria y mejora la adherencia.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-antepie-hallux.svg",
                            "Resumen de clasificación y corrección quirúrgica de dedos en martillo, mazo y garra según flexibilidad.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Deformidad antepié", "Hallazgo clave (Rx en carga)", "Manejo inicial", "Cirugía de elección"],
                    "filas": [
                        ["Hallux valgus leve", "IMA <13°, HVA <30°, TMT estable", "Calzado puntera ancha", "Osteotomía distal de Chevron (+/- Akin)"],
                        ["Hallux valgus severo", "IMA >15° o hipermovilidad TMT-1", "Calzado / ortesis", "Procedimiento de Lapidus (artrodesis TMT-1)"],
                        ["Hallux rigidus G3–4", "Dolor arco medio, artrosis severa", "Suela rígida / carbono", "Artrodesis 1.ª MTF (10°-15° valgo y DF)"],
                        ["Neuroma de Morton", "3.er espacio, signo de Mulder +", "Calzado ancho + plantilla", "Neurectomía por vía dorsal + cortar lig. IMT"],
                    ],
                },
                "banderas_rojas": [
                    "Operar un hallux valgus sin radiografías en bipedestación con carga o en un paciente asintomático solo por estética: altísimo riesgo de insatisfacción, recurrencia o metatarsalgia iatrogénica.",
                    "Dedos en garra bilaterales progresivos en un adolescente o adulto joven: descarta siempre pie cavo neurogénico (enfermedad de Charcot-Marie-Tooth) o patología espinal.",
                    "Extirpar el sesamoideo lateral (fibular) rutinariamente en cirugía de hallux valgus: causa clásica de hallux varus iatrogénico doloroso.",
                    "Indicar queilectomía dorsal aislada en un hallux rigidus grado 3–4 con dolor en todo el rango medio de movimiento: fracasa por dolor persistente (requiere artrodesis de 1.ª MTF).",
                ],
                "perlas": [
                    "Radiografías de antepié SIEMPRE con carga: HVA normal <15°, IMA normal <9°; si IMA >15° o hay hipermovilidad TMT-1, elige Lapidus en vez de Chevron.",
                    "Nunca acortes ni dorsiflexiones la cabeza del 1.er metatarsiano al corregir hallux valgus o provocarás metatarsalgia de transferencia bajo el 2.° metatarsiano.",
                    "En hallux rigidus avanzado (Coughlin-Shurnas 3–4), la artrodesis de la 1.ª MTF en 10°–15° de valgo y 10°–15° de dorsiflexión es el estándar de oro.",
                    "El neuroma de Morton se localiza en el 3.er espacio intermetatarsiano (~75 %) y se opera preferentemente por vía DORSAL para evitar cicatrices dolorosas en la planta.",
                    "Martillo = IFP flexionada; Mazo = IFD flexionada; Garra = MTF hiperextendida + IFP/IFD flexionadas.",
                ],
            },
            "guion": {
                "entrada": "La cirugía del antepié exige mentalidad de ingeniero: dos milímetros de elevación o acortamiento en el primer metatarsiano cambian por completo la pisada del paciente. Hoy vamos a dominar los ángulos y osteotomías del hallux valgus, las indicaciones precisas de queilectomía frente a artrodesis en hallux rigidus, y el manejo moderno de la placa plantar, el neuroma de Morton y los dedos menores.",
                "puentes": [
                    "Empecemos por la anatomía tridimensional del hallux valgus y los ángulos que debes medir siempre sobre radiografías en bipedestación con carga.",
                    "Con los ángulos claros, revisemos cómo elegir exactamente entre Chevron, Scarf, Akin y el procedimiento de Lapidus.",
                    "Analicemos las complicaciones clásicas del hallux valgus —recurrencia, hallux varus y metatarsalgia de transferencia— para que nunca te sorprendan.",
                    "Pasemos ahora al hallux rigidus: cómo diferenciar los estadios tempranos candidatos a queilectomía de los estadios avanzados donde la artrodesis de la primera MTF es imbatible.",
                    "Revisemos las causas más frecuentes de dolor bajo los metatarsianos menores: rotura de la placa plantar, osteotomía de Weil y neuroma de Morton.",
                    "Cerramos poniendo orden definitivo a las definiciones y cirugías de los dedos en martillo, en mazo y en garra.",
                ],
                "cierre": "Recuerda las reglas que salvan resultados en el antepié: mide siempre con carga, elige Lapidus en deformidades severas o hipermóviles, no acortes ni eleves el primer metatarsiano, y confía en la artrodesis de primera MTF en el hallux rigidus avanzado. Ponlo en práctica en el caso clínico.",
            },
            "guias": [
                {"t": "Coughlin MJ, Shurnas PS — Hallux Rigidus: Grading and Long-Term Results of Operative Treatment (JBJS Am 2003)", "u": "https://pubmed.ncbi.nlm.nih.gov/14630834/"},
                {"t": "Robinson AHN, Limbers JP — Modern Concepts in the Treatment of Hallux Valgus (JBJS Br / Bone Joint J 2005)", "u": "https://pubmed.ncbi.nlm.nih.gov/16049235/"},
                {"t": "AOFAS / AAOS OrthoInfo — Bunions (Hallux Valgus) & Stiff Big Toe (Hallux Rigidus)", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/stiff-big-toe-hallux-rigidus/"},
                {"t": "Thomson et al. — Interventions for the Treatment of Morton's Neuroma (Cochrane / Foot Ankle Int)", "u": "https://pubmed.ncbi.nlm.nih.gov/15266520/"},
            ],
            "tarjetas": [
                card("¿Cuáles son los valores normales de HVA e IMA en una radiografía de pie con carga?", "Ángulo de hallux valgus (HVA) <15° y ángulo intermetatarsiano 1-2 (IMA) <9°."),
                card("¿Qué cirugía de hallux valgus se indica en deformidades leves (IMA <13°), moderadas (13°–15°) y severas (>15° o hipermovilidad TMT-1)?", "Leve: Chevron distal; Moderada: Scarf/diafisaria; Severa o con hipermovilidad TMT-1: Lapidus modificado (artrodesis TMT-1)."),
                card("¿Cuál es la complicación más frecuente a mediano plazo tras la cirugía de hallux valgus y cuál es su causa principal?", "Recurrencia de la deformidad, generalmente por subestimar el IMA/hipermovilidad TMT-1 o no corregir la pronación rotacional y los sesamoideos."),
                card("¿Qué error técnico durante una cirugía de hallux valgus causa clásicamente hallux varus iatrogénico?", "Extirpación del sesamoideo lateral (fibular), resección excesiva de la eminencia medial o sobretraslación/plicatura medial excesiva."),
                card("¿Por qué el acortamiento o dorsiflexión del 1.er metatarsiano tras cirugía de hallux valgus causa dolor bajo el 2.° dedo?", "Descarga el primer radio y transfiere el peso a la cabeza del 2.° metatarsiano (metatarsalgia de transferencia)."),
                card("¿Cuál es el hallazgo clínico que distingue un hallux rigidus grado 1–2 (queilectomía) de un grado 3–4 (artrodesis)?", "El dolor en el RANGO MEDIO de movimiento ('midrange pain') con estrechamiento >50 % indica daño condral difuso (grados 3–4) y exige artrodesis de 1.ª MTF."),
                card("¿Cuál es la posición funcional óptima para realizar una artrodesis de la 1.ª articulación MTF?", "10°–15° de valgo (paralelo al 2.° dedo), 10°–15° de dorsiflexión respecto al suelo y rotación neutra."),
                card("¿Qué lesión produce dolor plantar en la 2.ª MTF, prueba del cajón vertical positiva y separación progresiva ('signo del dedo en V')?", "Rotura degenerativa de la placa plantar de la 2.ª MTF."),
                card("¿Cuál es la complicación más frecuente de la osteotomía oblicua de acortamiento de Weil en metatarsianos menores?", "El 'dedo flotante' ('floating toe': pérdida de contacto plantar del pulpejo) por desplazamiento plantar del eje interóseo o acortamiento excesivo."),
                card("¿En qué espacio intermetatarsiano aparece clásicamente el neuroma de Morton y qué signo clínico lo sugiere?", "3.er espacio intermetatarsiano (~75 %); signo de compresión lateral de Mulder (chasquido doloroso al comprimir el antepié)."),
                card("¿Por qué se prefiere el abordaje DORSAL sobre el plantar en la neurectomía primaria de un neuroma de Morton?", "Evita cicatrices dolorosas en la zona de carga plantar y permite carga más precoz (el plantar se reserva para revisiones)."),
                card("¿Qué distingue anatómicamente un dedo en martillo, un dedo en mazo y un dedo en garra?", "Martillo: flexión IFP; Mazo: flexión IFD; Garra: hiperextensión MTF + flexión IFP e IFD (descartar etiología neurológica si es bilateral)."),
            ],
            "preguntas": [
                preg("Una mujer de 51 años tiene dolor severo en el juanete medial y callosidad bajo el 2.° metatarsiano refractarios a calzado ancho. En la radiografía AP con carga mides HVA 38°, IMA 17°, subluxación completa de sesamoideos e hipermovilidad marcada de la 1.ª TMT en la exploración. ¿Cuál es el procedimiento quirúrgico más confiable?", ["Procedimiento de Lapidus modificado (artrodesis correctora triplanar de la 1.ª TMT) con liberación distal", "Exostectomía simple de Silver aislada", "Osteotomía distal de Chevron aislada", "Extirpación del sesamoideo lateral"], 0, "Con IMA >15° e hipermovilidad de la 1.ª TMT, el Lapidus corrige el ápex de la deformidad en los tres planos con la menor tasa de recurrencia."),
                preg("Un hombre de 58 años presenta dolor severo en el dedo gordo durante TODO el arco de movimiento ('midrange pain'), rigidez con dorsiflexión de 5° y radiografía con pérdida completa del espacio articular de la 1.ª MTF y grandes osteofitos (Coughlin-Shurnas grado 4). ¿Cuál es el estándar de oro quirúrgico tras falla de suela rígida?", ["Artrodesis de la 1.ª MTF en 10°–15° de valgo y 10°–15° de dorsiflexión", "Queilectomía dorsal aislada", "Osteotomía de Chevron", "Tenotomía del flexor largo del hallux"], 0, "En hallux rigidus grado 3–4 con dolor en rango medio, la artrodesis de la 1.ª MTF ofrece >90 % de alivio duradero y excelente función."),
                preg("Una paciente operada hace 8 meses de hallux valgus en otro centro acude con desviación medial dolorosa del primer dedo (hallux varus) que le impide calzarse; la radiografía muestra ausencia del sesamoideo lateral y resección excesiva de la cabeza medial. ¿Qué error técnico originó esta complicación?", ["Resección del sesamoideo fibular y sobre-resección de la eminencia medial/cresta sesamoidea", "No haber realizado una osteotomía de Weil en el 5.° dedo", "Haber indicado radiografías con carga", "Haber preservado el ligamento colateral lateral"], 0, "La extirpación del sesamoideo lateral y la resección excesiva medial destruyen el equilibrio lateral causando hallux varus iatrogénico."),
                preg("Una mujer de 49 años refiere ardor plantar agudo entre el 3.° y 4.° dedos al usar zapatos cerrados que alivia al descalzarse y masajear el pie; al comprimir lateralmente las cabezas metatarsianas percibes un clic doloroso (signo de Mulder positivo). ¿Cuál es el diagnóstico y abordaje quirúrgico preferido si fracasa el tratamiento conservador?", ["Neuroma de Morton del 3.er espacio; neurectomía por abordaje DORSAL seccionando el ligamento intermetatarsiano transverso", "Enfermedad de Freiberg; artrodesis del tobillo", "Hallux rigidus; queilectomía", "Fascitis plantar; liberación del gastrocnemio"], 0, "El cuadro es clásico de neuroma de Morton del 3.er espacio; la vía dorsal evita cicatrices plantares dolorosas."),
                preg("Un paciente de 54 años acude con dolor plantar bajo la 2.ª cabeza metatarsiana, prueba del cajón vertical de la 2.ª MTF positiva y apertura progresiva en 'V' entre el 2.° y 3.er dedos. ¿Qué estructura anatómica está desgarrada?", ["La placa plantar de la 2.ª articulación MTF", "El tendón tibial posterior", "El ligamento peroneoastragalino anterior", "El tendón flexor largo del hallux"], 0, "La rotura de la placa plantar causa inestabilidad vertical de la 2.ª MTF, signo del dedo en V y finalmente dedo cruzado ('crossover toe')."),
                preg("¿Qué hallazgo físico obliga a estudiar una enfermedad neuromuscular (como Charcot-Marie-Tooth) en un paciente de 20 años con deformidades de dedos menores?", ["Dedos en garra bilaterales progresivos (hiperextensión MTF + flexión IFP/IFD) asociados a pie cavo varo", "Dedo en mazo aislado en el 3.er dedo derecho por zapato corto", "Hallux valgus leve unilateral", "Callosidad sobre un nódulo de Heberden"], 0, "La deformidad bilateral en garra con arco plantar alto (cavo varo) es el sello de una neuropatía hereditaria tipo Charcot-Marie-Tooth."),
                preg("¿Cuál es la complicación posoperatoria más frecuente descrita tras una osteotomía de acortamiento metatarsiano de Weil?", ["Dedo flotante ('floating toe') sin contacto plantar efectivo", "Trombosis de arteria poplítea", "Necrosis de la cabeza del astrágalo", "Ruptura del tendón de Aquiles"], 0, "El desplazamiento del eje de los interóseos hacia dorsal respecto al centro de rotación MTF en la osteotomía de Weil predispone al dedo flotante."),
                preg("En una paciente de 42 años con hallux rigidus grado 1 (dorsiflexión de 35°, dolor únicamente al final de la dorsiflexión por choque de un osteofito dorsal, espacio articular preservado y SIN dolor en el rango medio), ¿qué cirugía preserva el movimiento con excelentes resultados?", ["Queilectomía dorsal (resecando el 25–30 % dorsal de la cabeza metatarsiana y osteofito)", "Artrodesis de la 1.ª MTF", "Amputación del hallux", "Procedimiento de Lapidus"], 0, "En grados 1–2 con cartílago plantar/central sano y sin dolor en arco medio, la queilectomía dorsal alivia el pinzamiento manteniendo movilidad."),
            ],
            "caso": {
                "titulo": "Hallux valgus severo con hipermovilidad de la 1.ª TMT",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una enfermera de 50 años con dolor incapacitante sobre el juanete izquierdo al usar calzado hospitalario y una callosidad plantar dolorosa bajo la 2.ª cabeza metatarsiana. Tras 6 meses de zapatos anchos y plantillas sin alivio, tomas radiografías en bipedestación con carga: HVA = 39°, IMA = 17°, sesamoideos completamente subluxados lateralmente, articulación 1.ª MTF sin artrosis y clara hipermovilidad dorsal de la 1.ª articulación TMT en la exploración. ¿Cuál es la cirugía indicada?",
                        "opciones": [
                            {"t": "Procedimiento de Lapidus modificado (artrodesis triplanar de la 1.ª TMT corrigiendo IMA y pronación, con leve descenso plantar del 1.er MTT) más liberación lateral controlada", "ok": True, "ir": "n2", "fb": "Plan quirúrgico exacto: corrige el origen de la deformidad severa (IMA 17° + hipermovilidad TMT-1) y restaura la carga del primer radio aliviando la sobrecarga del segundo."},
                            {"t": "Resección simple del juanete (Silver) y plicatura medial sin osteotomía", "ok": False, "ir": "n1", "fb": "Error: resecar la exostosis sin corregir un IMA de 17° ni la hipermovilidad TMT-1 garantiza recurrencia temprana."},
                            {"t": "Osteotomía distal de Chevron aislada con resección del sesamoideo lateral", "ok": False, "ir": "n1", "fb": "Doble error: el Chevron se queda corto para un IMA de 17° con hipermovilidad TMT-1 y resecar el sesamoideo lateral arriesga hallux varus iatrogénico."},
                        ],
                    },
                    "n2": {
                        "texto": "Al preparar las superficies de la 1.ª TMT para el Lapidus modificado, ¿qué precaución geométrica sobre el plano sagital y la rotación del primer metatarsiano evita la metatarsalgia de transferencia y la recurrencia?",
                        "opciones": [
                            {"t": "Evitar acortamiento excesivo, corregir la pronación axial reduciendo los sesamoideos bajo la cabeza del 1.er MTT y mantener una ligera flexión plantar (nunca dorsiflexión) antes de fijar la placa/tornillos", "ok": True, "ir": "fin", "fb": "Técnica de libro: reducir la pronación frena la recurrencia y mantener la cabeza plantarizada restaura el apoyo normal del trípode plantar."},
                            {"t": "Acortar 10 mm y dorsiflexionar 15° el primer metatarsiano para dar más holgura al zapato", "ok": False, "ir": "n2", "fb": "Desastre biomecánico: acortar y elevar el primer radio dispara una metatarsalgia de transferencia incapacitante bajo el 2.° y 3.er metatarsianos."},
                            {"t": "Ignorar la rotación del primer metatarsiano dejando los sesamoideos en posición subluxada", "ok": False, "ir": "n2", "fb": "Dejar la pronación sin corregir con sesamoideos subluxados es el principal predictor radiográfico de recurrencia del hallux valgus."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La artrodesis TMT-1 consolida en 8 semanas con IMA corregido a 7°, sesamoideos centrados y excelente apoyo del primer radio. A los 5 meses la paciente vuelve a sus turnos hospitalarios sin dolor ni callosidad bajo el 2.° metatarsiano.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Patología del retropié y tobillo
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-dep-retropie-tobillo",
            "titulo": "Patología del retropié y tobillo",
            "anio": "R3",
            "bloque": 6,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Disfunción del tendón tibial posterior (PCFD), inestabilidad crónica lateral y artrosis de tobillo",
            "minutos": 19,
            "preguntaInicial": "Una mujer de 54 años con IMC de 32 refiere dolor crónico detrás del maléolo medial y aplanamiento progresivo del pie derecho. Al mirarla desde atrás ves el signo de 'demasiados dedos' y no logra elevarse de puntillas sobre ese solo pie, aunque la deformidad en valgo del talón todavía corrige pasivamente a neutro (PCFD estadio 1 flexible): ¿qué combinación quirúrgica preserva la articulación subastragalina y por qué está contraindicada todavía una triple artrodesis de entrada?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La estabilidad del retropié y el tobillo sostiene cada paso de la vida diaria a través de una arquitectura estrechamente acoplada entre ligamentos, tendones dinámicos y alineación ósea del calcáneo. En el nivel R3 debemos dominar tres patologías de alta prevalencia en consulta especializada: el pie plano colapsado progresivo del adulto (PCFD, antes disfunción del tendón tibial posterior), la inestabilidad lateral crónica del tobillo con sus trampas en el retropié varo, y las lesiones osteocondrales y artrosis postraumática del tobillo.",
                "secciones": [
                    {
                        "h": "1. Pie plano colapsado progresivo del adulto (PCFD / disfunción del tibial posterior)",
                        "rotulos": ["Clasificación PCFD (A–E)", "Prueba punta de un pie", "Signo demasiados dedos"],
                        "puntos": [
                            "El término moderno de consenso internacional (2020) es Deformidad de Pie Plano Colapsado Progresivo (PCFD, Progressive Collapsing Foot Deformity), reconociendo que no es solo un fallo aislado del tendón tibial posterior (TTP), sino una falla progresiva de los estabilizadores mediales (ligamento calcaneonavicular plantar o 'spring ligament', ligamento deltoideo y fascia plantar) y del ligamento interóseo talocalcáneo.",
                            "Fisiopatología mecánica: al perderse la acción inversora del TTP (tendón más anterior del túnel tarsiano medial) y ceder el ligamento en resorte ('spring ligament'), la cabeza del astrágalo cae hacia plantar y medial, el calcáneo desvía en VALGO, el antepié se ABDUCE y SUPINA compensatoriamente, y el tendón de Aquiles se convierte en un evertor lateral que acelera el colapso y genera dolor por pinzamiento subfibular lateral.",
                            "Signos clínicos cardinales: dolor e inflamación retromaleolar medial, signo de 'demasiados dedos' ('too many toes' vistos desde atrás al explorar en bipedestación), incapacidad dolorosa para realizar una elevación de puntillas monopodal ('single-limb heel rise': normalmente el talón debe invertirse a varo; su falla es altamente sensible para PCFD) y contractura del gastrocnemio (prueba de Silfverskiöld positiva).",
                            "La clasificación moderna de PCFD reemplaza el antiguo esquema de Johnson-Strom/Myerson dividiendo primero la flexibilidad en ESTADIO 1 (deformidad FLEXIBLE) y ESTADIO 2 (deformidad RÍGIDA), y luego especificando los 5 componentes anatómicos presentes (A a E): Clase A = valgo de retropié; Clase B = abducción mediotarsiana/antepié (>35–40 % de descubrimiento de la cabeza astragalina en Rx AP con carga); Clase C = inestabilidad/varo de la columna medial; Clase D = subluxación peritalar; y Clase E = inestabilidad del tobillo en valgo (fallo del ligamento deltoideo).",
                            "El manejo conservador de primera línea (plantilla moldeada con soporte de arco medial y cuña supinadora de talón, órtesis tipo Arizona AFO en casos moderados-severos, pérdida de peso y fisioterapia) es exitoso en gran número de pacientes y obligatorio antes de cirugía.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-tobillo.png",
                            "Biomecánica del colapso en valgo del retropié, complejo ligamentario lateral del tobillo y anatomía articular tibiotalar.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Cirugía reconstructiva del PCFD: estadio 1 flexible vs estadio 2 rígido",
                        "rotulos": ["Estadio 1: preservar articulaciones", "Calcáneo + FDL + Evans", "Estadio 2: doble/triple artrodesis"],
                        "puntos": [
                            "La regla decisoria fundamental en cirugía del PCFD es distinguir entre Estadio 1 (FLEXIBLE) y Estadio 2 (RÍGIDO o artrósico), utilizando siempre radiografías de pie y tobillo EN CARGA (ángulo de Meary astrágalo-1.er MTT interrumpido hacia plantar, cobertura talonavicular y alineación del retropié en proyección de Saltzman).",
                            "En PCFD ESTADIO 1 (deformidad flexible sin artrosis del retropié), la cirugía reconstruye la alineación PRESERVANDO las articulaciones mediante un 'menú a la carta' según las clases presentes: 1) Osteotomía medializadora de desplazamiento del calcáneo (MCO, traslada la tuberosidad ~10 mm a medial para reorientar el vector del Aquiles como inversor -> trata Clase A); 2) Transferencia del flexor largo de los dedos (FDL) al navicular (reemplaza la fuerza dinámica del TTP enfermo) + reparación del ligamento en resorte; 3) Alargamiento de columna lateral (osteotomía de Evans en el calcáneo anterior o distracción calcaneocuboidea -> corrige abducción >35–40 %, Clase B); 4) Osteotomía de Cotton (cuña dorsal de apertura en la 1.ª cuña -> corrige supinación residual del antepié, Clase C); y 5) Recesión del gastrocnemio (Strayer) o alargamiento del Aquiles si Silfverskiöld es positivo.",
                            "En PCFD ESTADIO 2 (deformidad RÍGIDA irreductible o artrosis establecida de las articulaciones subastragalina y talonavicular), las transferencias tendinosas y osteotomías flexibles fracasan: se requiere artrodesis correctora de retropié —clásicamente DOBLE artrodesis (subastragalina + talonavicular, que logra casi idéntica corrección preservando algo de movilidad calcaneocuboidea y evitando la herida lateral riesgosa) o TRIPLE artrodesis (subastragalina + talonavicular + calcaneocuboidea).",
                            "Cuando existe Clase E (inclinación en valgo del astrágalo dentro de la mortaja del tobillo por insuficiencia del ligamento deltoideo + artrosis tibiotalar), las cirugías aisladas de retropié no bastan: se requiere reconstrucción ligamentaria deltoidea compleja o artrodesis tibiotalocalcánea (TTC) / artroplastia de tobillo con balance ligamentario.",
                            "Complicación prevenible clave en el alargamiento de columna lateral (Evans): la sobrecorrección excesiva transfiere demasiada carga al borde lateral del pie causando dolor crónico en la columna lateral y fracturas por estrés del 5.° metatarsiano.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-retropie-tobillo.svg",
                            "Algoritmo quirúrgico del pie plano colapsado del adulto (PCFD), inestabilidad crónica lateral y lesiones osteocondrales.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Inestabilidad crónica lateral de tobillo: diagnóstico, Broström-Gould y trampas ocultas",
                        "rotulos": ["LPAA y LPC", "Broström-Gould", "Trampa del retropié varo"],
                        "puntos": [
                            "Hasta el 20 % de los esguinces laterales agudos de tobillo evolucionan a inestabilidad lateral crónica (sensación repetida de 'fallo' o torcedura en terrenos irregulares), afectando primariamente al ligamento peroneoastragalino anterior (LPAA, tenso en flexión plantar e inversión, el más débil y primero en romperse) y secundariamente al ligamento peroneocalcáneo (LPC, tenso en dorsiflexión).",
                            "La evaluación clínica busca cajón anterior positivo (evalúa LPAA), prueba de inclinación talar en varo ('talar tilt', evalúa LPC + LPAA) y, de manera OBLIGATORIA, descartar tres patologías concomitantes frecuentes que hacen fracasar una cirugía aislada: 1) Desgarros longitudinales de los tendones PERONEOS (especialmente peroneo corto, dolor retromaleolar lateral); 2) Lesiones osteocondrales del astrágalo (dolor profundo intrarticular); y 3) Deformidad en VARO del retropié (pie cavo varo).",
                            "El tratamiento inicial de toda inestabilidad lateral crónica es rehabilitación propioceptiva intensiva (tabla de equilibrio y fortalecimiento de los músculos peroneos durante >=6–12 semanas). Cuando fracasa, el estándar de oro quirúrgico es la reparación anatómica directa de BROSTRÖM modificada por GOULD (retensado y reinserción del LPAA y LPC al peroné distal reforzado con el retináculo extensor inferior; modernamente puede suplementarse con cinta interna de sutura sintética —'internal brace'— en atletas o hiperlaxos, y acompañarse de artroscopía de tobillo inicial para tratar pinzamiento anterolateral o lesiones condrales).",
                            "Regla biomecánica innegociable: si el paciente tiene un pie cavo varo (prueba del bloque de Coleman para verificar si el varo del talón es impulsado por un primer radio plantarizado flexible o es un varo fijo del retropié), una reparación de Broström aislada se elongará y FRACASARÁ; debe asociarse una osteotomía lateralizadora/valguizante de calcáneo (Dwyer) +/- dorsiflexión del 1.er MTT.",
                            "En pacientes con tejido ligamentario destruido, revisiones fallidas, obesidad severa o hiperlaxitud generalizada (Beighton >=4/9), se indica una reconstrucción anatómica de LPAA y LPC con aloinjerto o autoinjerto de gracilis/semitendinoso (túneles anatómicos en peroné, astrágalo y calcáneo), evitando las antiguas tenodesis no anatómicas (Chrisman-Snook/Evans) que bloqueaban la articulación subastragalina.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-tobillo.png",
                            "Complejo ligamentario lateral del tobillo (LPAA, LPC) y relación crítica con los tendones peroneos y la alineación del calcáneo.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Lesiones osteocondrales del astrágalo (OLT) y patología de los tendones peroneos",
                        "rotulos": ["OLT medial vs lateral", "Umbral 10–15 mm", "Tendón peroneo corto"],
                        "puntos": [
                            "Las lesiones osteocondrales del astrágalo (OLT) son causa frecuente de dolor profundo crónico tras un esguince o fractura de tobillo; clásicamente las lesiones ANTEROLATERALES son superficiales, en oblea y de claro origen traumático, mientras que las POSTEROMEDIALES suelen ser más profundas, en forma de copa y de origen multifactorial o por microtrauma repetitivo.",
                            "La RM (y la TC de cortes finos para medir con precisión el tamaño óseo real y quistes subcondrales sin el sesgo del edema en RM) guían el tratamiento: lesiones estables asintomáticas o en niños se manejan conservadoramente; en lesiones sintomáticas primarias <10–15 mm de diámetro (<100–150 mm2) sin quiste grande, el estándar inicial es la artroscopía de tobillo con desbridamiento y estimulación medular (microfracturas/nanofracturas), logrando ~80–85 % de buenos resultados.",
                            "Para lesiones grandes (>15 mm), lesiones quísticas profundas o fallas de microfractura previa, se requieren técnicas de reemplazo osteocondral (injerto osteocondral autólogo OATS tomado de zona no carga de la rodilla, aloinjerto osteocondral fresco para lesiones masivas o matriz de cartílago particulado/autólogo, requiriendo a menudo osteotomía del maléolo medial para acceder a lesiones posteromediales).",
                            "Los desgarros longitudinales divididos ('split tears') del tendón peroneo corto (que queda comprimido entre el peroneo largo y el surco retromaleolar del peroné) se tratan mediante tubularización si queda >50 % de tendón sano, o tenodesis al peroneo largo si la degeneración supera el 50 %.",
                            "La subluxación crónica de los tendones peroneos por desgarro del retináculo peroneo superior (frecuente en esquiadores) produce chasquido doloroso sobre el maléolo lateral al eversión contra resistencia y se trata con profundización del surco retromaleolar del peroné más reparación directa del retináculo.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-retropie-tobillo.svg",
                            "Guía práctica de lesiones osteocondrales astragalinas, patología peronea y evaluación de artrosis de tobillo.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Artrosis de tobillo: etiología postraumática y manejo escalonado preservador",
                        "rotulos": ["70–80 % postraumática", "Estadios Takakura", "Osteotomía supramaleolar"],
                        "puntos": [
                            "A diferencia de la cadera y la rodilla (donde domina la artrosis primaria idiopática), entre el 70 % y el 80 % de las artrosis de tobillo son POSTRAUMÁTICAS (secuela de fracturas de pilón tibial, fracturas maleolares mal reducidas, fracturas de astrágalo o inestabilidad crónica lateral de larga evolución), afectando en promedio a pacientes 10–15 años más jóvenes.",
                            "El cartílago del tobillo es más delgado (~1–1.5 mm) pero metabólicamente mucho más resistente a la degeneración primaria que el de la rodilla; sin embargo, es sumamente intolerante a la incongruencia articular (>1–2 mm de escalón) y a la mala alineación axial en varo o valgo.",
                            "El tratamiento conservador inicial combina calzado con suela en balancín ('rocker-bottom') para reducir la exigencia de flexoextensión tibiotalar, órtesis tobillo-pie (AFO rígida o tobillera con cordones), control de peso, modificación de impacto y ciclos cortos de AINE o infiltraciones guiadas (corticosteroide para crisis dolorosas, evitando infiltraciones repetidas en los 3 meses previos a una artroplastia por riesgo de infección).",
                            "En artrosis asimétrica incipiente a moderada en pacientes jóvenes con al menos 50 % de la superficie articular preservada y deformidad angular supraarticular en varo o valgo (estadios tempranos de Takakura), la osteotomía supramaleolar (SMOT) realinea el eje de carga hacia el compartimento sano y retrasa o evita la artrodesis/prótesis.",
                            "El desbridamiento artroscópico anterior de osteofitos tibiales y astragalinos está indicado específicamente en el 'tobillo del futbolista' (pinzamiento óseo anterior con dolor en dorsiflexión y espacio articular preservado), pero ofrece escaso alivio duradero en la artrosis difusa terminal.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-tobillo.png",
                            "Correlación entre incongruencia articular, ejes de carga del tobillo y estrategias de preservación articular.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Tendinopatía insercional y no insercional de Aquiles y deformidad de Haglund",
                        "rotulos": ["No insercional (2–6 cm)", "Ejercicios excéntricos", "Insercional y Haglund"],
                        "puntos": [
                            "En el retropié posterior es indispensable distinguir la tendinopatía NO INSERCIONAL del tendón de Aquiles (zona hipovascular 2–6 cm proximal a la inserción calcánea) de la tendinopatía INSERCIONAL (dolor directo en la tuberosidad posterior del calcáneo, asociada frecuentemente a bursitis retrocalcánea, entesofito calcificado y prominencia posterosuperior del calcáneo o deformidad de Haglund).",
                            "La piedra angular del manejo en tendinopatía no insercional es la rehabilitación con carga progresiva (protocolo excéntrico de Alfredson o carga lenta pesada 'heavy slow resistance' durante 12 semanas), logrando mejoría en ~75–85 % de los casos; las infiltraciones con corticosteroides DENTRO o pegadas al tendón de Aquiles están CONTRAINDICADAS por el alto riesgo de ruptura tendinosa espontánea.",
                            "En la tendinopatía insercional refractaria (>6 meses de talonera elevadora, fisioterapia sin dorsiflexión forzada y ondas de choque), la cirugía consiste en desbridamiento del tejido tendinoso degenerado (tendinosis), resección del entesofito y de la prominencia ósea de Haglund, y reinserción del tendón de Aquiles con anclas en doble fila (añadiendo transferencia del tendón flexor largo del hallux —FHL— cuando la degeneración obliga a resecar >50 % del espesor tendinoso).",
                            "En todo abordaje posterior o lateral del retropié, identifica y protege el nervio sural (corre junto a la vena safena menor lateral al tendón de Aquiles) para evitar neuromas muy molestos al calzar.",
                            "La integración biomecánica del retropié recuerda que casi todas las deformidades complejas del pie involucran acortamiento del complejo gastrocnemio-sóleo; evaluar siempre la prueba de Silfverskiöld (dorsiflexión del tobillo con rodilla extendida vs flexionada a 90°) define si basta una recesión selectiva del gastrocnemio (Strayer) o se requiere alargamiento del Aquiles.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-retropie-tobillo.svg",
                            "Resumen de patología posterior y lateral del retropié, prueba de Silfverskiöld y criterios de transferencia FHL.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Patología", "Signo / prueba clave", "Estadio / subtipo", "Tratamiento quirúrgico"],
                    "filas": [
                        ["PCFD flexible", "Too many toes, falla punta un pie", "Estadio 1 (sin artrosis)", "Osteotomía calcáneo + FDL + Evans + Strayer"],
                        ["PCFD rígido", "Valgo irreductible / artrosis", "Estadio 2 (artrosis retropié)", "Doble (ST + TN) o triple artrodesis"],
                        ["Inestab. lateral crónica", "Cajón anterior +, talar tilt +", "Alineación neutra vs varo", "Broström-Gould (+ Dwyer si retropié varo)"],
                        ["OLT astragalina", "RM + TC (medir tamaño real)", "<15 mm vs >15 mm / quiste", "<15 mm: microfractura · >15 mm: OATS/aloinj."],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una reparación ligamentaria lateral de Broström aislada en un paciente con retropié en VARO (pie cavo varo): la sobrecarga lateral estirará el ligamento y la cirugía fracasará.",
                    "Infiltrar corticosteroides directamente en el tendón de Aquiles por tendinopatía: alto riesgo de ruptura completa espontánea del tendón.",
                    "Realizar reconstrucción tendinosa flexible (FDL + osteotomía calcánea) en un PCFD estadio 2 RÍGIDO o con artrosis subastragalina/talonavicular: fracaso doloroso garantizado.",
                    "Ignorar dolor retromaleolar lateral persistente en un paciente con inestabilidad crónica de tobillo: suele esconder un desgarro longitudinal del tendón peroneo corto o una OLT.",
                ],
                "perlas": [
                    "Prueba de elevación de puntillas monopodal ('single-limb heel rise'): si el talón no invierte a varo o el paciente no logra despegarlo, sospecha PCFD (tibial posterior).",
                    "PCFD Estadio 1 (flexible) = preservar articulaciones (MCO + FDL + Evans/Cotton + Strayer); Estadio 2 (rígido/artrósico) = doble o triple artrodesis.",
                    "Prueba de Silfverskiöld: si la dorsiflexión mejora al flexionar la rodilla 90°, la contractura es aislada del gastrocnemio (tratar con recesión de Strayer).",
                    "Prueba del bloque de Coleman en pie cavo varo: si el talón corrige a valgo al apoyar el borde lateral en un bloque, el varo es flexible impulsado por el 1.er radio plantarizado.",
                    "El 70–80 % de las artrosis de tobillo son postraumáticas; las infiltraciones con esteroides deben evitarse al menos 3 meses antes de una prótesis de tobillo.",
                ],
            },
            "guion": {
                "entrada": "El retropié y el tobillo funcionan como un sistema de engranajes: cuando cede un tendón medial como el tibial posterior o cuando el calcáneo está en varo, todo el pie colapsa o se tuerce repetidamente. Hoy vas a dominar el pie plano colapsado del adulto con su clasificación moderna PCFD, la inestabilidad crónica lateral sin caer en trampas ocultas, y las lesiones osteocondrales y artrosis del tobillo.",
                "puentes": [
                    "Arrancamos con el pie plano colapsado progresivo del adulto: por qué cambió de nombre, cómo explorarlo desde atrás y cómo usar la clasificación PCFD.",
                    "Con el diagnóstico claro, comparemos el menú quirúrgico preservador del estadio 1 flexible frente a la doble o triple artrodesis del estadio 2 rígido.",
                    "Pasemos al lado lateral del tobillo: cómo ejecutar una reparación de Broström-Gould y por qué el retropié varo es la trampa número uno que arruina esta cirugía.",
                    "Revisemos las lesiones osteocondrales del astrágalo y los desgarros de tendones peroneos que frecuentemente acompañan a los esguinces mal curados.",
                    "Analicemos la artrosis de tobillo, predominantemente postraumática, y cómo las osteotomías supramaleolares pueden rescatar casos asimétricos jóvenes.",
                    "Cerramos con el tendón de Aquiles posterior, la prueba de Silfverskiöld y las indicaciones reales de transferencia del flexor largo del hallux.",
                ],
                "cierre": "Grábate estas cuatro perlas del retropié: evalúa siempre la flexibilidad antes de elegir entre osteotomías y artrodesis en PCFD, corrige el varo calcáneo antes o junto con un Broström, usa la TC para medir el tamaño real de una OLT astragalina y nunca infiltres esteroides en el tendón de Aquiles. Ponlo a prueba en el caso clínico.",
            },
            "guias": [
                {"t": "Myerson MS et al. — Classification and Nomenclature: Progressive Collapsing Foot Deformity (PCFD, Foot Ankle Int 2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/32856471/"},
                {"t": "AOFAS / Karlsson et al. — Management of Chronic Lateral Ankle Instability (Foot Ankle Int / KSSTA)", "u": "https://pubmed.ncbi.nlm.nih.gov/30367238/"},
                {"t": "International Consensus Meeting on Cartilage Repair of the Ankle — Osteochondral Lesions of the Talus (Foot Ankle Int 2018)", "u": "https://pubmed.ncbi.nlm.nih.gov/29909693/"},
                {"t": "AAOS / OrthoInfo — Posterior Tibial Tendon Dysfunction & Chronic Ankle Instability", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/posterior-tibial-tendon-dysfunction/"},
            ],
            "tarjetas": [
                card("¿Cómo reemplaza la clasificación moderna PCFD (2020) a los estadios clásicos del pie plano adquirido del adulto?", "Divide primero en Estadio 1 (flexible) y Estadio 2 (rígido), y añade las clases anatómicas A (valgo retropié), B (abducción mediotarsiana), C (varo antepié), D (subluxación peritalar) y E (tobillo en valgo)."),
                card("¿Cuál es el ligamento estático medial clave que falla junto con el tendón tibial posterior en el PCFD?", "El ligamento calcaneonavicular plantar ('spring ligament' o ligamento en resorte)."),
                card("¿Qué dos signos físicos clásicos se observan al explorar un PCFD desde detrás del paciente?", "El signo de 'demasiados dedos' ('too many toes') y la incapacidad o dolor al elevarse de puntillas sobre un solo pie ('single-limb heel rise') sin inversión del talón."),
                card("¿Cuál es la combinación quirúrgica estándar para un PCFD Estadio 1 flexible (clases A y B)?", "Osteotomía medializadora de calcáneo (MCO) + transferencia del FDL al navicular + alargamiento de columna lateral (Evans si abducción >35–40 %) + recesión de gastrocnemio (Strayer)."),
                card("¿Cuál es la conducta quirúrgica en un PCFD Estadio 2 (rígido o con artrosis subastragalina/talonavicular)?", "Doble artrodesis (subastragalina + talonavicular) o triple artrodesis correctora."),
                card("¿Qué ligamentos se reparan y qué estructura se añade en el procedimiento de Broström-Gould para inestabilidad lateral de tobillo?", "Se retensan/reinsertan LPAA y LPC (Broström) y se refuerza suturando el retináculo extensor inferior sobre el peroné distal (modificación de Gould)."),
                card("¿Qué prueba clínica evalúa si un retropié en varo es flexible (impulsado por el 1.er radio) o rígido?", "La prueba del bloque de Coleman (apoyar el talón y borde lateral sobre un bloque dejando caer libremente el 1.er radio; si el talón corrige a valgo, el retropié es flexible)."),
                card("¿Qué sucede si se hace un procedimiento de Broström aislado en un tobillo con pie cavo varo no corregido?", "La sobrecarga crónica en varo estira la reparación y conduce al fracaso recurrente; debe asociarse osteotomía valguizante de calcáneo (Dwyer)."),
                card("¿Qué umbral de diámetro orienta entre microfractura artroscópica y reemplazo osteocondral (OATS/aloinjerto) en una OLT del astrágalo?", "Lesiones primarias <10–15 mm sin quiste grande -> estimulación medular (microfractura); >15 mm, quísticas profundas o fallidas -> OATS / aloinjerto osteocondral."),
                card("¿Cuál es la causa principal (70–80 %) de la artrosis de tobillo a diferencia de cadera y rodilla?", "Etiología POSTRAUMÁTICA (fracturas de pilón, tobillo, astrágalo e inestabilidad crónica), afectando pacientes más jóvenes."),
                card("¿Qué demuestra una prueba de Silfverskiöld positiva y qué cirugía selectiva indica?", "Si la dorsiflexión del tobillo mejora claramente al flexionar la rodilla 90°, la retracción es aislada del gastrocnemio -> recesión de gastrocnemio (Strayer)."),
                card("¿Cuándo se añade una transferencia del tendón flexor largo del hallux (FHL) al operar una tendinopatía insercional severa de Aquiles?", "Cuando el desbridamiento del tejido degenerado obliga a resecar >50 % del espesor del tendón de Aquiles (o en pacientes mayores/defectos amplios)."),
            ],
            "preguntas": [
                preg("Una mujer de 54 años con PCFD (disfunción del tibial posterior) presenta dolor medial, signo de demasiados dedos e imposibilidad para ponerse de puntillas sobre un pie, pero el valgo del talón corrige pasivamente a neutro y no hay artrosis subastragalina ni talonavicular (Estadio 1, Clases A y B con 45 % de descubrimiento talonavicular). ¿Qué plan quirúrgico es el más apropiado tras fallar plantillas?", ["Osteotomía medializadora de calcáneo + transferencia del FDL al navicular + alargamiento de columna lateral (Evans) + recesión del gastrocnemio", "Triple artrodesis inmediata de entrada", "Resección del tendón de Aquiles", "Procedimiento de Broström lateral"], 0, "En PCFD estadio 1 flexible sin artrosis se preservan las articulaciones combinando realineación ósea (MCO + Evans), transferencia FDL y Strayer."),
                preg("Un paciente de 29 años sufre esguinces laterales repetidos de tobillo derecho que no mejoran tras 4 meses de propiocepción. En la exploración notas cajón anterior positivo, arco plantar muy alto y retropié en VARO evidente que NO corrige con el bloque de Coleman. ¿Cuál es el plan quirúrgico correcto?", ["Reparación lateral de Broström-Gould COMBINADA con osteotomía lateralizadora/valguizante de calcáneo (Dwyer)", "Broström-Gould aislado sin tocar el calcáneo", "Artrodesis tibiotalar de entrada", "Transferencia del FDL al navicular"], 0, "Un retropié varo rígido hará fracasar cualquier reparación ligamentaria lateral aislada; corregir el eje del calcáneo es obligatorio."),
                preg("Un futbolista de 27 años presenta dolor profundo en tobillo 1 año después de un esguince grave. La RM y TC demuestran una lesión osteocondral inestable de 9 mm de diámetro en la cúpula anterolateral del astrágalo sin quiste grande. ¿Cuál es el tratamiento quirúrgico primario más aceptado?", ["Artroscopía anterior de tobillo con desbridamiento del fragmento inestable y microfracturas/estimulación medular", "Artroplastia total de tobillo", "Triple artrodesis", "Inmovilización con yeso 6 meses"], 0, "Las OLT primarias sintomáticas <10–15 mm sin quiste grande responden en ~80–85 % con desbridamiento artroscópico y estimulación medular."),
                preg("Durante la evaluación de un paciente con pie plano del adulto, notas dorsiflexión del tobillo de -5° con la rodilla en extensión completa, pero al flexionar la rodilla a 90° la dorsiflexión alcanza +15°. ¿Qué prueba acabas de hacer y qué te indica?", ["Prueba de Silfverskiöld positiva: contractura aislada del gastrocnemio (candidato a recesión de Strayer en lugar de alargamiento completo del Aquiles)", "Prueba de Coleman positiva: indica pie cavo rígido", "Prueba de Mulder positiva: neuroma de Morton", "Prueba de Thompson positiva: rotura completa de Aquiles"], 0, "Al flexionar la rodilla se relajan los gastrocnemios (que cruzan la rodilla) mientras el sóleo sigue tenso; ganar dorsiflexión confirma contractura aislada del gastrocnemio."),
                preg("Un paciente de 63 años con PCFD de larga evolución presenta un pie plano en valgo severo completamente RÍGIDO con dolor lateral subfibular intenso y artrosis avanzada subastragalina y talonavicular (Estadio 2), pero articulación tibiotalar del tobillo bien conservada. ¿Cuál es la cirugía indicada?", ["Doble artrodesis (subastragalina + talonavicular) o triple artrodesis correctora", "Transferencia del FDL aislada", "Osteotomía de Chevron del primer metatarsiano", "Artroscopía simple de tobillo"], 0, "En PCFD estadio 2 rígido con artrosis de retropié, las cirugías flexibles fracasan; la doble o triple artrodesis corrige el valgo y elimina el dolor."),
                preg("Un corredor de 44 años con tendinopatía no insercional crónica del tendón de Aquiles (4 cm sobre el calcáneo) pide una infiltración de triamcinolona para poder correr un maratón en 2 semanas. ¿Cuál es tu respuesta basada en evidencia?", ["Contraindicar la infiltración intratendinosa/peritendinosa de corticosteroide por alto riesgo de ruptura del Aquiles e iniciar programa de carga excéntrica/progresiva", "Infiltrar triamcinolona directamente en el centro del nódulo tendinoso", "Operar de urgencia haciendo transferencia de FHL hoy", "Prescribir fluoroquinolonas profilácticas"], 0, "Los corticosteroides locales debilitan las fibras de colágeno del Aquiles y disparan las rupturas espontáneas (al igual que las fluoroquinolonas)."),
                preg("Un esquiador de 31 años refiere un chasquido doloroso visible en la cara lateral del tobillo cada vez que realiza eversión y dorsiflexión tras un giro forzado hace 4 meses. ¿Cuál es el diagnóstico más probable y su manejo quirúrgico?", ["Subluxación crónica de los tendones peroneos por desgarro del retináculo peroneo superior; profundización del surco retromaleolar + reparación del retináculo", "Ruptura del tendón tibial posterior; transferencia de FDL", "Hallux rigidus; queilectomía", "Fascitis plantar crónica"], 0, "El chasquido palpable de los peroneos saltando sobre el maléolo lateral en eversión es diagnóstico de inestabilidad peronea crónica."),
                preg("¿Qué porcentaje aproximado de las artrosis avanzadas de tobillo tiene origen postraumático?", ["70 % a 80 %", "Menos del 10 %", "20 % aproximadamente", "100 % son de origen reumatoide"], 0, "A diferencia de la rodilla y cadera (mayormente primarias), el 70–80 % de la artrosis tibiotalar deriva de trauma previo."),
            ],
            "caso": {
                "titulo": "PCFD estadio 1 flexible vs inestabilidad peritalar en paciente de 53 años",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una maestra de 53 años con 18 meses de dolor retromaleolar medial y colapso progresivo del arco plantar derecho que no mejoró tras 6 meses con plantillas a medida y tobillera. En bipedestación ves valgo del talón y signo de 'demasiados dedos'; no logra despegar el talón en apoyo monopodal, y la prueba de Silfverskiöld es positiva. Sin embargo, el valgo del retropié corrige pasivamente a neutro y las radiografías con carga muestran 42 % de descubrimiento de la cabeza astragalina SIN artrosis subastragalina ni talonavicular (PCFD Estadio 1, Clases A y B). ¿Cuál es el plan quirúrgico óptimo?",
                        "opciones": [
                            {"t": "Reconstrucción preservadora de articulaciones: osteotomía medializadora de calcáneo (MCO) + transferencia de FDL al navicular + alargamiento de columna lateral (Evans) + recesión de gastrocnemio (Strayer)", "ok": True, "ir": "n2", "fb": "Plan quirúrgico integral: corrige cada componente presente (valgo retropié, falla TTP, abducción >40 % y equino del gastrocnemio) sin sacrificar las articulaciones del retropié."},
                            {"t": "Triple artrodesis inmediata de todo el retropié pese a ser completamente flexible y sin artrosis", "ok": False, "ir": "n1", "fb": "Sobretratamiento: en estadio 1 flexible con articulaciones sanas, la reconstrucción con osteotomías conserva movilidad y evita sobrecargar el tobillo."},
                            {"t": "Transferencia del FDL aislada sin ninguna osteotomía ósea correctora", "ok": False, "ir": "n1", "fb": "Error clásico: un tendón transferido solo no puede sostener un retropié en valgo y un antepié abducido sin realineación ósea; se elongará y fallará en meses."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras completar la osteotomía medializadora de calcáneo, la transferencia de FDL y el alargamiento de columna lateral (Evans) en quirófano, simulas apoyo plantar en neutro y notas que la cabeza del 1.er metatarsiano queda elevada dorsalmente (supinación residual fija del antepié, Clase C). ¿Qué gesto óseo complementario resuelve esta supinación sin sacrificar la 1.ª articulación TMT?",
                        "opciones": [
                            {"t": "Osteotomía dorsomedial de apertura plantarizante de la cuña medial (osteotomía de Cotton) para apoyar el primer radio de forma plantígrada", "ok": True, "ir": "fin", "fb": "Precisión quirúrgica de subespecialista: la osteotomía de Cotton plantariza la columna medial preservando la articulación y equilibrando el trípode plantar."},
                            {"t": "Dejar el primer metatarsiano flotando en el aire para que el paciente camine solo sobre el borde lateral", "ok": False, "ir": "n2", "fb": "Dejar supinación residual obliga a sobrecargar el 5.° metatarsiano, produciendo dolor lateral crónico y fracturas por estrés."},
                            {"t": "Resecar completamente la cabeza del primer metatarsiano", "ok": False, "ir": "n2", "fb": "Mutilante e innecesario; empeora gravemente la insuficiencia del primer radio."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La osteotomía de Cotton equilibra el apoyo del primer radio y completa un pie plantígrado armónico. Tras 6 semanas sin carga y rehabilitación progresiva, la paciente logra elevarse de puntillas sin dolor y vuelve a dar clases todo el día con calzado normal.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Artrodesis y artroplastia de tobillo
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-dep-artrodesis-artroplastia-tobillo",
            "titulo": "Artrodesis y artroplastia de tobillo",
            "anio": "R3",
            "bloque": 6,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Indicaciones, abordajes, técnicas de fijación y rehabilitación en artrosis terminal de tobillo",
            "minutos": 19,
            "preguntaInicial": "Evalúas en consulta a dos pacientes con artrosis terminal dolorosa de tobillo: un albañil de 41 años con IMC 34 y deformidad postraumática en varo de 20° tras fractura de pilón, y una jubilada de 67 años con IMC 26, alineación neutra, buena calidad ósea y artrosis moderada concomitante en la articulación subastragalina: ¿cuál es la cirugía ideal para cada uno y qué posición tridimensional exacta exige una artrodesis de tobillo?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Cuando la artrosis tibiotalar alcanza su estadio terminal y el dolor limita cada cuadra caminada pese a plantillas, órtesis y calzado en balancín, el cirujano ortopédico cuenta con dos procedimientos definitivos extraordinariamente eficaces: la artrodesis tibiotalar y la artroplastia total de tobillo (TAA). Durante décadas la artrodesis fue el estándar único; hoy, los implantes de tercera y cuarta generación han convertido a la artroplastia en una alternativa consolidada para pacientes bien seleccionados. El residente R3 debe dominar los criterios exactos de selección, los abordajes seguros, la posición funcional milimétrica de la fusión y la prevención de complicaciones cutáneas y mecánicas.",
                "secciones": [
                    {
                        "h": "1. Selección del paciente: artrodesis tibiotalar vs artroplastia total de tobillo (TAA)",
                        "rotulos": ["Perfil artrodesis", "Perfil artroplastia", "Contraindicaciones TAA"],
                        "puntos": [
                            "La evidencia comparativa contemporánea (incluyendo el ensayo aleatorizado británico TARVA publicado en Annals of Internal Medicine) demuestra que tanto la artrodesis como la artroplastia total de tobillo logran mejoras espectaculares y muy similares en el alivio del dolor y calidad de vida a corto-mediano plazo, con un perfil distinto de ventajas y riesgos: la artrodesis tiene menor tasa de reoperaciones a largo plazo, mientras que la artroplastia preserva movilidad, genera una marcha más simétrica y protege a las articulaciones vecinas (subastragalina y talonavicular).",
                            "Candidato clásico de ARTRODESIS TIBIOTALAR: paciente joven (<50–55 años), alta demanda física o trabajo manual pesado/deportes de impacto, obesidad severa, deformidad coronal severa (>15°–20° irreductible), mala calidad ósea o necrosis avascular extensa del astrágalo, antecedente de infección profunda del tobillo, neuropatía periférica o pie de Charcot, y enfermedad vascular significativa.",
                            "Candidato ideal de ARTROPLASTIA TOTAL DE TOBILLO (TAA): adulto mayor (>55–60 años) de demanda baja a moderada, IMC controlado, buena densidad ósea y cobertura cutánea anterior íntegra, alineación neutra o deformidad corregible (<10°–15°), sin neuropatía ni infección previa; resulta especialmente valiosa en pacientes con ARTROSIS BILATERAL de tobillo o artrosis/fusión previa de las articulaciones subastragalina y de Chopart (donde fusionar también el tobillo dejaría un pie completamente rígido).",
                            "Contraindicaciones ABSOLUTAS de la artroplastia de tobillo: infección activa o antecedente reciente de artritis séptica/osteomielitis local, neuroartropatía de Charcot o déficit sensitivo severo, necrosis avascular masiva (>50 %) del cuerpo del astrágalo, parálisis muscular severa/pie caído no corregible e isquemia arterial periférica.",
                            "Contraindicaciones relativas importantes que elevan dramáticamente la necrosis de la herida anterior en TAA: tabaquismo activo (exigir suspensión >=4–6 semanas), diabetes mellitus mal controlada (HbA1c >7.5–8 %), inmunosupresión con esteroides crónicos y cicatrices previas múltiples adheridas sobre la cara anterior del tobillo.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-artrodesis-artroplastia-tobillo.svg",
                            "Criterios comparativos de selección, contraindicaciones y metas biomecánicas entre artrodesis y artroplastia total de tobillo.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Artrodesis de tobillo: posición funcional exacta, abordajes y técnicas de fijación",
                        "rotulos": ["0° neutra + 5° valgo", "Artroscópica vs abierta", "Tornillos cruzados / placa"],
                        "puntos": [
                            "El factor más determinante de la función y la satisfacción a largo plazo tras una artrodesis de tobillo es la POSICIÓN TRIDIMENSIONAL DE FUSIÓN: 1) Plano sagital: DORSIFLEXIÓN NEUTRA (0°, es decir, pie a 90° respecto al eje de la tibia —JAMÁS en equino/flexión plantar porque genera genu recurvatum doloroso de rodilla y sobrecarga del antepié, ni en dorsiflexión excesiva que sobrecarga el talón—); 2) Plano coronal: 5° DE VALGO del retropié (desbloquea las articulaciones transversas del tarso permitiendo amortiguación durante la marcha; ¡el varo bloquea el mediopié y causa dolor lateral severo!); 3) Plano axial: 5°–10° de ROTACIÓN EXTERNA (igualando el pie contralateral); y 4) Ligera traslación POSTERIOR del astrágalo bajo la tibia para acortar el brazo de palanca del antepié.",
                            "La artrodesis ARTROSCÓPICA de tobillo está indicada cuando la deformidad coronal es mínima (<10°–15°) y no existen grandes defectos óseos: ofrece menor lesión de tejidos blandos, menor sangrado, tasas de fusión altísimas (~90–95 %), menor estancia hospitalaria y consolidación más rápida frente a la técnica abierta.",
                            "La artrodesis ABIERTA está indicada en deformidades severas (>15°), pérdida ósea o necesidad de retirar material previo; los abordajes más empleados son el ANTERIOR (entre tibial anterior y extensor largo del hallux, protegiendo el paquete neurovascular anterior: arteria tibial anterior/pedia y nervio peroneo profundo), el TRANSFIBULAR lateral (excelente exposición y autoinjerto local de peroné distal, pero sacrifica el peroné si luego se quisiera convertir a prótesis) y el mini-abierto anterior-lateral.",
                            "Fijación rígida: dos o tres tornillos canulados grandes de compresión (6.5–7.3 mm) colocados en configuración cruzada o 'trípode' (con un tornillo clave 'home-run' de posterior-proximal tibial hacia el cuello del astrágalo para máxima resistencia torsional), o bien una placa anterior bloqueada combinada con un tornillo compresivo interfragmentario en hueso osteoporótico o revisiones.",
                            "Cuando coexiste artrosis severa tanto del tobillo como de la articulación subastragalina (o en reconstrucciones de rescate/Charcot), se realiza artrodesis tibiotalocalcánea (TTC) fijada preferentemente con un clavo intramedular retrógrado compresivo a través del talón (protegiendo el paquete neurovascular plantar lateral en el punto de entrada).",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-tobillo.png",
                            "Relación anatómica de la mortaja tibiotalar, eje de fijación en posición neutra y preservación del paquete neurovascular anterior.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "3. Artroplastia total de tobillo (TAA): diseños modernos, abordajes y procedimientos adyuvantes",
                        "rotulos": ["Diseños 3.ª–4.ª gen.", "Abordaje anterior vs lateral", "Balance ligamentario"],
                        "puntos": [
                            "Las prótesis totales de tobillo modernas (3.ª y 4.ª generación: fijación no cementada porosa de titanio/trabecular con resección ósea mínima y polietileno altamente entrecruzado) alcanzan tasas de supervivencia del 85–90 % a 10 años; existen diseños de inserto FIJO (2 componentes, menor riesgo de luxación del inserto y cada vez más preferidos) y de inserto MÓVIL (3 componentes, requieren ligamentos colaterales impecables).",
                            "El abordaje más utilizado es el ANTERIOR longitudinal clásico (intervalo entre tendón tibial anterior medial y extensor largo del hallux lateral, identificando y protegiendo la rama del nervio peroneo superficial en subcutáneo y retrayendo lateralmente el paquete neurovascular tibial anterior/nervio peroneo profundo); un diseño específico moderno emplea abordaje LATERAL transfibular con osteotomía y placa de peroné para proteger la piel anterior comprometida y mejorar la resección tibial curva.",
                            "La planeación mediante TC con guías de corte personalizadas impresas en 3D (PSI, patient-specific instrumentation) mejora la precisión del alineamiento mecánico y reduce el tiempo quirúrgico y la exposición fluoroscópica.",
                            "Regla de oro para la longevidad de una TAA: NUNCA implantar una prótesis de tobillo sobre un pie mal alineado o inestable. Los procedimientos adyuvantes (en el mismo tiempo o escalonados) son frecuentes (~30–50 %): alargamiento de gastrocnemio/Aquiles (si falta dorsiflexión), liberación deltoidea o Broström lateral para balance ligamentario, y osteotomías calcáneas o artrodesis subastragalina para corregir deformidades inframaleolares.",
                            "Una ventaja anatómica importante de la artrodesis anterior (vs transfibular) y de las TAA modernas con baja resección ósea es preservar el stock del astrágalo y ambos maléolos para futuras revisiones.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-artrodesis-artroplastia-tobillo.svg",
                            "Anatomía del abordaje anterior de tobillo, protección del paquete neurovascular y protocolos de balance en TAA.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "4. Complicaciones específicas en artrodesis vs artroplastia de tobillo",
                        "rotulos": ["Pseudoartrosis y artrosis vecina", "Necrosis de herida anterior", "Quistes periprotésicos"],
                        "puntos": [
                            "En la ARTRODESIS de tobillo, las complicaciones principales son: 1) Pseudoartrosis (5–10 %, mucho mayor en fumadores, diabetes, necrosis avascular de astrágalo o fijación inestable; se confirma con TC a los 4–6 meses); 2) Mala unión (especialmente en equino o varo, mal tolerada funcionalmente); y 3) Artrosis sintomática de las articulaciones ADYACENTES (subastragalina y talonavicular, presente radiográficamente en >50 % a 10–20 años por sobrecarga mecánica compensatoria, aunque solo una fracción requiere fusión secundaria).",
                            "En la ARTROPLASTIA total de tobillo (TAA), la complicación precoz más temida es la DEHISCENCIA o NECROSIS DE LA HERIDA ANTERIOR (piel fina sin músculo sobre tendones extensores, donde cualquier exposición conduce a infección periprotésica); se previene con manejo atraumático sin pinzas sobre bordes cutáneos, incisión suficientemente larga para evitar tracción excesiva, cierre meticuloso del retináculo extensor (para evitar 'bowstringing' del tibial anterior y sellar la articulación) y suspensión obligatoria del tabaco.",
                            "Complicaciones intraoperatorias y tardías de la TAA: fractura del maléolo medial durante los cortes o impactación (siempre colocar un tornillo/clavija profiláctico si el maléolo medial queda delgado <10 mm), aflojamiento aséptico y osteólisis con QUISTES PERIPROTÉSICOS (por partículas de desgaste del polietileno o micromovimiento; requiere seguimiento radiográfico/TC anual para injertar quistes antes del colapso), pinzamiento de las goteras maleolares e infección periprotésica.",
                            "En la infección periprotésica de tobillo crónica, el rescate sigue el protocolo estándar de retiro completo del implante, espaciador de cemento con antibióticos y posterior conversión a revisión protésica o artrodesis de salvamento (frecuentemente TTC con aloinjerto estructural de cabeza femoral o metal trabecular por la pérdida ósea).",
                            "Al convertir una artrodesis de tobillo dolorosa (o con artrosis adyacente severa) a una artroplastia total de tobillo ('takedown'), es indispensable comprobar integridad de ambos maléolos y adecuada función del tríceps sural.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-tobillo.png",
                            "Zonas vulnerables de cobertura anterior, integridad maleolar y articulaciones adyacentes del retropié.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "5. Rehabilitación posoperatoria comparada y expectativas reales de marcha",
                        "rotulos": ["Descarga 6–8 sem fusión", "Movilización en TAA", "Expectativas deportivas"],
                        "puntos": [
                            "Tras una ARTRODESIS de tobillo, el protocolo estándar exige descarga estricta sin apoyo (inmovilización en férula/yeso o bota rígida) durante 6 a 8 semanas hasta observar trabeculación cruzando la interlínea en radiografías (y TC en caso de duda), pasando luego a carga progresiva protegida en bota CAM durante 4–6 semanas más; la consolidación completa suele alcanzarse entre las 10 y 14 semanas.",
                            "Tras una ARTROPLASTIA total de tobillo (TAA), la prioridad de las primeras 2–3 semanas es el reposo en férula en neutro con elevación estricta para garantizar la cicatrización impecable de la herida anterior (no forzar dorsiflexión ni quitar suturas prematuramente antes de las 3 semanas si hay tensión); una vez cicatrizada la piel y según la estabilidad primaria (y si hubo osteotomías asociadas), se inicia movilidad activa suave del tobillo y apoyo progresivo en bota entre las 3 y 6 semanas.",
                            "Expectativas funcionales realistas que debes explicar al paciente antes de operar: tras una artrodesis de tobillo bien posicionada, la mayoría de los pacientes caminan en terreno plano casi sin cojera evidente usando tenis con ligera suela curva ('rocker-bottom'), pueden andar en bicicleta, nadar, caminar largas distancias y hacer trabajo físico pesado, pero tendrán mayor dificultad en terrenos muy inclinados o escaleras rápidas y no deben usar tacones altos.",
                            "Tras una TAA, el arco medio de movilidad tibiotalar logrado es de ~25°–35° (suficiente para una marcha sumamente fluida y natural en pendientes y escaleras), permitiendo actividades de bajo impacto (caminar, ciclismo, golf, natación, esquí suave), pero se desaconsejan deportes de alto impacto repetitivo (correr maratones, fútbol o saltos) para proteger el polietileno y la interfaz hueso-implante.",
                            "En ambos procedimientos, la profilaxis tromboembólica basada en riesgo individual durante el periodo de inmovilización en yeso/descarga y el control estricto de la glucemia perioperatoria reducen complicaciones sistémicas e infecciosas.",
                        ],
                        "figura": fig_svg(
                            "r3-dep-artrodesis-artroplastia-tobillo.svg",
                            "Cronograma comparado de rehabilitación y recomendaciones de actividad tras artrodesis frente a artroplastia de tobillo.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Rescate quirúrgico ante falla: pseudoartrosis y pérdida ósea tibiotalar",
                        "rotulos": ["Revisión de pseudoartrosis", "Clavo TTC y conos", "Prevención de amputación"],
                        "puntos": [
                            "Ante una pseudoartrosis sintomática tras artrodesis de tobillo, es obligatorio descartar primero infección indolente (VSG, PCR, cultivos profundos) y corregir factores metabólicos (vitamina D, cese absoluto de tabaquismo); la revisión exige desbridamiento hasta hueso sangrante, autoinjerto óseo esponjoso y fijación de mayor rigidez (placa anterior + tornillos compresivos o clavo retrógrado TTC).",
                            "Cuando una artroplastia total de tobillo fracasa por aflojamiento masivo con pérdida ósea grave del astrágalo o infección resuelta, existen dos caminos de rescate: revisión a una prótesis de tobillo de revisión con vástago tibial largo/componentes planos sobre astrágalo si hay hueso remanente viable, o artrodesis TTC de salvamento rellenando el defecto óseo con aloinjerto de cabeza femoral o cuñas/esferas de metal trabecular poroso (tantalio/titanio 3D) atravesadas por un clavo retrógrado compresivo.",
                            "La técnica de fijación externa circular (Ilizarov) con compresión axial progresiva sigue siendo el recurso de salvamento irreemplazable en pseudoartrosis infectadas de tobillo con pérdida ósea severa o cobertura cutánea precaria.",
                            "Antes de realizar cualquier cirugía de rescate en tobillo, la evaluación vascular (pulsos, Doppler o angio-TC si hay duda) y la planificación conjunta con cirugía plástica en pacientes con cicatrices anteriores múltiples evitan la pérdida de la extremidad.",
                            "El seguimiento a largo plazo con radiografías en carga (anual en TAA para vigilar quistes periprotésicos asintomáticos) permite intervenir con injertos óseos sencillos antes de que el implante se hunda y exija un rescate mayor.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-tobillo.png",
                            "Criterios de preservación de stock óseo en el astrágalo y opciones de rescate tibiotalocalcáneo ante fallas complejas.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Criterio clínico", "Artrodesis tibiotalar", "Artroplastia total (TAA)", "Perla práctica"],
                    "filas": [
                        ["Edad / demanda", "<50–55 años / trabajo pesado", ">55–60 años / demanda baja-mod.", "Individualizar según artrosis vecina"],
                        ["Alineación / hueso", "Tolera varo/valgo >15° y NAV", "Deformidad <10°–15°, buen hueso", "En TAA corregir siempre el pie asociado"],
                        ["Infección / Charcot", "Preferida (incluso con fijador ext.)", "CONTRAINDICADA absolutamente", "Charcot -> clavo TTC o fijador circular"],
                        ["Complicación típica", "Pseudoartrosis / artrosis vecina", "Necrosis herida ant. / quistes", "Cerrar retináculo extensor en vía anterior"],
                    ],
                },
                "banderas_rojas": [
                    "Fusionar un tobillo en EQUINO (flexión plantar) o en VARO de retropié: genera genu recurvatum doloroso de rodilla, bloqueo del mediopié y dolor lateral incapacitante.",
                    "Implantar una prótesis total de tobillo en un paciente con pie de Charcot, infección previa o necrosis avascular masiva del astrágalo: contraindicaciones absolutas con fracaso catastrófico.",
                    "Operar una TAA en un fumador activo o con mala piel anterior sin optimización: altísimo riesgo de necrosis cutánea anterior e infección periprotésica.",
                    "Retirar prematuramente suturas o forzar dorsiflexión agresiva en las primeras 2 semanas tras abordaje anterior de tobillo: causa dehiscencia de la herida anterior.",
                ],
                "perlas": [
                    "Posición mágica de artrodesis de tobillo: 0° de dorsiflexión (neutra), 5° de valgo de retropié, 5°–10° de rotación externa y ligera traslación posterior del astrágalo.",
                    "En el abordaje anterior del tobillo se entra entre el tendón tibial anterior (medial) y el extensor largo del hallux (lateral), retrayendo lateralmente la arteria tibial anterior y el nervio peroneo profundo.",
                    "El ensayo aleatorizado TARVA confirmó que tanto la TAA como la artrodesis mejoran de forma notable y comparable el dolor y la función en pacientes mayores de 50 años.",
                    "La TAA brilla especialmente cuando existe artrosis bilateral de tobillo o artrosis/fusión previa de la articulación subastragalina.",
                    "Protege el maléolo medial en TAA (colocando tornillo profiláctico si queda fino) y vigila con radiografías anuales la aparición de quistes periprotésicos asintomáticos.",
                ],
            },
            "guion": {
                "entrada": "Durante décadas, un paciente con artrosis terminal de tobillo tenía una sola salida: fusionarlo. Hoy el residente de tercer año debe dominar por igual las dos caras de la moneda —la artrodesis tibiotalar y la artroplastia total de tobillo— sabiendo con exactitud a quién beneficia cada una, cómo colocar un tobillo fusionado al grado exacto y cómo cuidar la delicada piel anterior del tobillo.",
                "puentes": [
                    "Comenzamos comparando cara a cara los perfiles ideales y las contraindicaciones absolutas de la artrodesis frente a la artroplastia total de tobillo.",
                    "Entremos al detalle técnico de la artrodesis: la posición tridimensional exacta que garantiza una marcha sin cojera y cuándo elegir técnica artroscópica o abierta.",
                    "Pasemos ahora a la artroplastia total de tobillo moderna: los diseños actuales, el abordaje anterior seguro y por qué el balance ligamentario es indispensable.",
                    "Revisemos las complicaciones que todo especialista debe prevenir: pseudoartrosis y artrosis vecina en la fusión, frente a necrosis cutánea anterior y quistes en la prótesis.",
                    "Comparemos la rehabilitación posoperatoria y las expectativas reales de marcha y deporte que debes explicar en consulta.",
                    "Cerramos con las estrategias de rescate cuando ocurre una pseudoartrosis o un fracaso protésico con pérdida ósea astragalina.",
                ],
                "cierre": "Recuerda siempre las cuatro cifras de oro de la artrodesis de tobillo —cero grados neutros, cinco grados de valgo y cinco a diez de rotación externa— y respeta las contraindicaciones absolutas de la prótesis de tobillo como el Charcot y la infección. Ponlo en práctica ahora en el caso clínico.",
            },
            "guias": [
                {"t": "Goldberg et al. — Total Ankle Replacement vs Arthrodesis (TARVA Randomized Trial, Ann Intern Med 2022)", "u": "https://pubmed.ncbi.nlm.nih.gov/36375153/"},
                {"t": "Glazebrook et al. — Evidence-Based Indications for Ankle Arthroplasty vs Arthrodesis (Foot Ankle Int / JBJS)", "u": "https://pubmed.ncbi.nlm.nih.gov/30854877/"},
                {"t": "AOFAS / AAOS OrthoInfo — Arthritis of the Foot and Ankle & Total Ankle Replacement", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/arthritis-of-the-foot-and-ankle/"},
                {"t": "AO Surgery Reference — Ankle Arthrodesis Techniques", "u": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/malleoli"},
            ],
            "tarjetas": [
                card("¿Cuál es la posición funcional óptima de una artrodesis de tobillo en los tres planos?", "0° de dorsiflexión (neutra), 5° de valgo de retropié, 5°–10° de rotación externa y ligera traslación posterior del astrágalo."),
                card("¿Qué complicaciones biomecánicas provoca fusionar un tobillo en EQUINO o en VARO?", "Equino -> hiperextensión dolorosa de rodilla (genu recurvatum) y metatarsalgia; Varo -> bloquea la articulación transversa del tarso causando dolor en el borde lateral."),
                card("¿Qué perfil de paciente es el candidato clásico para artrodesis de tobillo frente a artroplastia total (TAA)?", "Artrodesis: joven (<50–55 a), trabajo pesado, IMC alto, deformidad >15°, Charcot o infección previa. TAA: >55–60 a, baja-mod. demanda, alineación <10°–15°, buen hueso y artrosis adyacente."),
                card("¿Cuáles son las contraindicaciones absolutas para una artroplastia total de tobillo (TAA)?", "Infección activa/previa, pie de Charcot/neuropatía severa, necrosis avascular extensa del astrágalo, parálisis muscular severa e isquemia grave."),
                card("¿Qué intervalo muscular se utiliza en el abordaje anterior clásico del tobillo y qué paquete neurovascular se protege?", "Entre el tendón tibial anterior (medial) y el extensor largo del hallux (lateral); se protege lateralmente la arteria tibial anterior y el nervio peroneo profundo."),
                card("¿Cuándo está especialmente indicada la artrodesis ARTROSCÓPICA frente a la abierta?", "En artrosis terminal con deformidad mínima (<10°–15°) y sin defectos óseos grandes: menor daño cutáneo, recuperación más rápida y fusión >90–95 %."),
                card("¿Por qué el cierre cuidadoso del retináculo extensor inferior es clave al finalizar el abordaje anterior del tobillo?", "Previene la subluxación anterior ('bowstringing') del tendón tibial anterior y crea una barrera profunda que protege la articulación contra dehiscencia cutánea."),
                card("¿Cuál es la complicación precoz más temida tras una artroplastia total de tobillo por vía anterior?", "Dehiscencia o necrosis de la herida cutánea anterior (por piel fina subcutánea sin músculo, agravada por tabaco y diabetes)."),
                card("¿Qué complicación a largo plazo ocurre en >50 % radiográfico tras una artrodesis de tobillo?", "Artrosis degenerativa compensatoria de las articulaciones adyacentes (subastragalina y talonavicular)."),
                card("¿Qué demostró el ensayo clínico aleatorizado TARVA comparando TAA frente a artrodesis de tobillo?", "Ambos procedimientos logran mejorías clínicas muy grandes y similares en dolor y función en mayores de 50 años, con ventajas específicas en perfil de movilidad vs reoperaciones."),
                card("¿Cuándo está indicada una artrodesis tibiotalocalcánea (TTC) con clavo retrógrado?", "Cuando existe artrosis/destrucción combinada del tobillo Y de la articulación subastragalina, en rescate de TAA fallida o en reconstrucción de Charcot de retropié."),
                card("¿Qué estructura ósea está en riesgo de fractura intraoperatoria durante los cortes de una TAA y cómo se previene?", "El maléolo medial; si queda delgado (<10 mm) se coloca un tornillo canulado profiláctico preventivo."),
            ],
            "preguntas": [
                preg("¿Cuál es la posición exacta de fijación recomendada al realizar una artrodesis tibiotalar para optimizar la marcha y proteger la rodilla y el mediopié?", ["0° de dorsiflexión neutra, 5° de valgo de retropié, 5°–10° de rotación externa y ligera traslación posterior del astrágalo", "15° de equino y 10° de varo", "20° de dorsiflexión y 15° de rotación interna", "10° de equino y traslación anterior del astrágalo"], 0, "0° de dorsiflexión evita genu recurvatum y 5° de valgo desbloquea la articulación de Chopart para una marcha fluida."),
                preg("Una mujer de 67 años con IMC 25, no fumadora, presenta artrosis dolorosa terminal de tobillo izquierdo bien alineado (3° de varo), buena densidad ósea y artrosis moderada ya establecida en la articulación subastragalina ipsilateral. ¿Qué procedimiento ofrece la mejor preservación funcional de su marcha?", ["Artroplastia total de tobillo (TAA)", "Artrodesis tibiotalocalcánea masiva de entrada", "Infiltraciones repetidas de esteroides cada mes", "Osteotomía de Chevron"], 0, "Mayor de 60 años, baja-moderada demanda, bien alineada y con artrosis subastragalina concomitante es el perfil ideal donde la TAA supera a la fusión."),
                preg("Un trabajador de la construcción de 40 años con IMC 35 presenta artrosis postraumática severa con deformidad en varo de 22° y antecedente de infección profunda hace 3 años tras una fractura abierta de pilón tibial. ¿Qué cirugía está indicada?", ["Artrodesis tibiotalar abierta correctora (tras confirmar erradicación completa de infección)", "Artroplastia total de tobillo de 3 componentes", "Desbridamiento artroscópico simple de osteofitos", "Reparación de Broström"], 0, "Joven, trabajo pesado, IMC alto, deformidad severa y antecedente de infección profunda contraindican absolutamente la TAA; la artrodesis es el estándar."),
                preg("En el abordaje anterior del tobillo utilizado tanto para artrodesis abierta como para TAA, ¿entre qué dos tendones se realiza el plano profundo y dónde queda el paquete neurovascular anterior?", ["Entre el tendón tibial anterior (medial) y el extensor largo del hallux (lateral), protegiendo la arteria tibial anterior y el nervio peroneo profundo hacia lateral", "Entre el peroneo corto y el tendón de Aquiles", "Entre el tibial posterior y el flexor largo de los dedos", "A través del centro del tendón de Aquiles"], 0, "El intervalo entre tibial anterior y EHL expone directamente la cápsula anterior manteniendo seguro el paquete neurovascular lateralmente."),
                preg("¿Cuál de las siguientes condiciones constituye una contraindicación ABSOLUTA para implantar una artroplastia total de tobillo?", ["Neuroartropatía de Charcot con neuropatía sensitiva severa", "Edad de 68 años", "Artrosis postraumática bien alineada de hace 15 años", "Artrosis concomitante de la articulación subastragalina"], 0, "El pie de Charcot destruye la interfaz hueso-prótesis provocando aflojamiento rápido, infección y pérdida de la extremidad."),
                preg("Un paciente operado hace 3 años de artrodesis de tobillo en otro hospital consulta por dolor severo en la cara posterior de la rodilla al caminar e hiperextensión visible de la rodilla en la fase de apoyo medio. La radiografía lateral del tobillo fusionado confirma unión sólida en 15° de flexión plantar (equino). ¿Qué explica su dolor de rodilla?", ["Genu recurvatum compensatorio forzado por una mala unión en equino de la artrodesis de tobillo", "Rotura aguda del ligamento cruzado anterior", "Tendinopatía de la pata de ganso independiente", "Neuroma de Morton"], 0, "La fijación en equino impide que la tibia avance sobre el pie durante la marcha, empujando la rodilla hacia hiperextensión en cada paso."),
                preg("Durante el seguimiento anual de un paciente asintomático con una artroplastia total de tobillo implantada hace 5 años, observas en radiografías y TC un quiste osteolítico periprotésico expansivo de 18 mm en la tibia distal con el implante aún estable. ¿Cuál es la conducta recomendada?", ["Planificar curetaje e injerto óseo del quiste (y recambio del polietileno si hay desgaste) antes de que colapse el soporte óseo y afloje el implante", "Retirar toda la prótesis y amputar", "Ignorar por completo porque no duele aún", "Iniciar antibióticos orales por 6 meses sin diagnóstico"], 0, "Detectar y rellenar precozmente los quistes periprotésicos asintomáticos salva el implante antes de que ocurra colapso catastrófico."),
                preg("¿Qué ventaja principal ofrece la artrodesis ARTROSCÓPICA de tobillo frente a la abierta en un paciente con artrosis terminal y deformidad menor de 10°?", ["Menor agresión a los tejidos blandos y la irrigación cutánea, menor tasa de complicaciones de herida y consolidación más rápida con tasas de fusión >90 %", "Permite corregir deformidades angulares de 35° sin cortes óseos", "No requiere ningún tiempo de descarga posoperatoria", "Preserva 40° de flexoextensión tibiotalar"], 0, "Cuando la alineación es casi neutra (<10°–15°), la artrodesis artroscópica minimiza problemas de herida y logra fusión rápida y confiable."),
            ],
            "caso": {
                "titulo": "Decisión entre artrodesis y artroplastia en artrosis postraumática de tobillo",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 43 años, técnico de mantenimiento industrial (trabajo de pie y cargando peso todo el día), con artrosis postraumática terminal del tobillo derecho 6 años después de una fractura de pilón tibial. Tiene dolor EVA 8/10 refractario a bota y suela en balancín, IMC 32, deformidad en varo de 18° e integridad perfecta de la articulación subastragalina y mediopié. ¿Cuál es el procedimiento quirúrgico óptimo?",
                        "opciones": [
                            {"t": "Artrodesis tibiotalar abierta correctora (llevando el tobillo a 0° neutros, 5° de valgo y 5°–10° de rotación externa) con fijación rígida", "ok": True, "ir": "n2", "fb": "Indicación impecable: edad joven (43 años), alta demanda laboral física, IMC 32 y deformidad de 18° en varo con subastragalina sana hacen de la artrodesis la opción más durable y predecible."},
                            {"t": "Artroplastia total de tobillo (TAA) para que pueda cargar 50 kg y saltar en la fábrica", "ok": False, "ir": "n1", "fb": "Mala indicación: la combinación de edad joven, alta carga mecánica laboral, IMC 32 y varo de 18° dispara el desgaste y aflojamiento precoz de una TAA."},
                            {"t": "Artrodesis tibiotalocalcánea (TTC) fusionando también su articulación subastragalina completamente sana", "ok": False, "ir": "n1", "fb": "Error: jamás se sacrifica una articulación subastragalina sana, pues su movilidad compensatoria es clave para caminar cómodamente tras fusionar el tobillo."},
                        ],
                    },
                    "n2": {
                        "texto": "Al ejecutar la artrodesis por abordaje anterior, preparas las superficies tibiotalares retirando todo el cartílago hasta hueso subcondral sangrante y compruebas la alineación en fluoroscopía antes de insertar los tornillos definitivos. ¿Qué alineación exacta debes confirmar antes de fijar?",
                        "opciones": [
                            {"t": "Dorsiflexión neutra (0°, ángulo recto respecto a la tibia), 5° de valgo de retropié, 5°–10° de rotación externa igual al pie sano y ligera traslación posterior del astrágalo", "ok": True, "ir": "fin", "fb": "Alineación perfecta: protege la rodilla contra genu recurvatum, desbloquea el mediopié y permite marcha sumamente funcional."},
                            {"t": "10° de flexión plantar (equino) y 5° de varo para darle mayor altura al paciente", "ok": False, "ir": "n2", "fb": "Error grave de posicionamiento: el equino provoca dolor de rodilla en recurvatum y el varo bloquea el mediopié provocando sobrecarga lateral dolorosa."},
                            {"t": "20° de dorsiflexión forzada para facilitar subir escaleras", "ok": False, "ir": "n2", "fb": "La dorsiflexión excesiva sobrecarga crónicamente el talón y dificulta la fase de apoyo medio y despegue."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Fijas la artrodesis en posición anatómica exacta con tres tornillos canulados de compresión (incluyendo tornillo home-run) y cierras el retináculo extensor sin tensión. A las 12 semanas la TC confirma fusión sólida y a los 6 meses el paciente regresa a su trabajo sin dolor ni cojera perceptible.",
                    },
                },
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r3_block(6, lessons)
    print("OK: tyo-r3-b6.json guardado (5 temas + pósteres SVG + lote en tyo.json).")


if __name__ == "__main__":
    main()
