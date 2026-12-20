"""Generador de Cirugía General R2 Bloque 5: Cirugía de Mama, Tiroides y Paratiroides (Nivel R2).
Produce apps/study/galeria/cx-r2-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,870–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r2-b5-svg-mama-benigna",
        "Patología benigna y premaligna de mama (Nivel R2)",
        "Evaluación triple · Fibroadenoma vs. Filodes · Papiloma · Mastitis · Alto riesgo",
        [
            ("Evaluación Triple", "Clínica + imagen BI-RADS + biopsia Tru-Cut", "Concordancia radiopatológica obligatoria: toda discordancia entre sospecha clínica/imagen e histología benigna exige repetir biopsia o escisión quirúrgica."),
            ("Fibroadenoma vs. Filodes", "Vigilancia dirigida frente a margen amplio >=1 cm", "Fibroadenoma típico <3 cm estable se vigila; operar si crece, mide >3 cm o presenta atipia. Tumor filodes requiere escisión amplia >=1 cm sin disección axilar."),
            ("Papiloma y Mastitis", "Telorrea unilateral y mastitis granulomatosa idiopática", "Papiloma intraductal produce telorrea sanguinolenta unilateral y se trata con escisión selectiva de conducto. Mastitis granulomatosa requiere descartar cáncer/TB y evitar resecciones mutilantes."),
            ("Lesiones de Alto Riesgo", "HDA, neoplasia lobulillar (CLIS/ALH) y cicatriz radial", "HDA y CLIS pleomórfico indican escisión quirúrgica por riesgo de subdiagnóstico; CLIS clásico concordante y ALH se vigilan con quimioprevención (tamoxifeno/inhibidores de aromatasa)."),
        ],
        nota="Nunca operes una masa mamaria sospechosa sin biopsia de corte grueso previa ni resección mutilante en mastitis granulomatosa sin excluir neoplasia.",
    )
    write_clinical_svg(
        "cx-r2-b5-svg-cancer-mama",
        "Cáncer de mama: estadificación y manejo quirúrgico (R2)",
        "AJCC 8.ª ed. · Subtipos moleculares · Cirugía conservadora vs. MRM · Ganglio centinela",
        [
            ("AJCC 8.ª y Subtipos", "TNM anatómico + grado + RE/RP, HER2 y Ki-67", "Luminal A (RE+/RP+ alto, HER2-, Ki-67 bajo), Luminal B, HER2 enriquecido y Triple Negativo definen pronóstico, necesidad de neoadyuvancia y terapia blanco."),
            ("Cirugía Conservadora", "Márgenes óptimos y radioterapia adyuvante obligatoria", "Márgenes negativos: 'no tinta en tumor' en carcinoma invasor y >=2 mm en CDIS. Contraindicada en enfermedad multicéntrica, embarazo temprano o irradiación previa."),
            ("Mastectomía y Axila", "Madden, preservadora piel/pezón y doble trazador BGC", "Ganglio centinela con azul patente + Tc-99m. Criterios ACOSOG Z0011 permiten omitir disección axilar en T1–T2 cN0 con 1–2 ganglios centinela positivos si reciben CCM + RT."),
            ("Neoadyuvancia y Riesgos", "Subestadificación y preservación nerviosa axilar", "Neoadyuvancia en HER2+, triple negativo >=T2/N+ o localmente avanzado permite evaluar respuesta patológica completa. Proteger nervios torácico largo y toracodorsal."),
        ],
        nota="En cirugía conservadora con radioterapia total de mama, ampliar márgenes más allá de 'no tinta en tumor' en invasor no reduce recurrencia y empeora la estética.",
    )
    write_clinical_svg(
        "cx-r2-b5-svg-tiroides-quirurgica",
        "Patología tiroidea quirúrgica y anatomía cervical crítica",
        "TSH + TI-RADS + Bethesda · Graves y Lugol · Extensión ATA · NLR y urgencias",
        [
            ("Abordaje del Nódulo", "TSH inicial, ultrasonido TI-RADS y citología Bethesda", "TSH suprimida obliga a gammagrama antes de puncionar. BAAF clasifica Bethesda I–VI; en III–IV (indeterminados) las pruebas moleculares evitan lobectomías innecesarias."),
            ("Bocio e Hipertiroidismo", "Compresión intratorácica y preparación en Graves", "Operar bocio multinodular con compresión traqueal/esofágica o extensión subesternal. En Graves refractario preparar con antitiroideos + solución de Lugol 7–10 días."),
            ("Extensión ATA y Anatomía", "Lobectomía vs. total; NLR, RELS y paratiroides", "ATA avala lobectomía en CDT 1–4 cm sin extensión extratiroidea ni ganglios. Identificar visualmente NLR en surco traqueoesofágico, preservar RELS y vascularidad paratiroidea."),
            ("Urgencias Posoperatorias", "Hematoma sofocante a pie de cama e hipocalcemia", "Estridor y cuello a tensión exigen abrir suturas cutáneas y musculares de inmediato en la cama antes de intubar. Vigilar calcio/PTH a las 4–24 h para suplementación oportuna."),
        ],
        nota="Ante un hematoma cervical expansivo con compromiso de vía aérea, la apertura inmediata de la herida a pie de cama salva la vida antes de trasladar a quirófano.",
    )
    write_clinical_svg(
        "cx-r2-b5-svg-hiperparatiroidismo",
        "Hiperparatiroidismo primario, secundario y terciario",
        "Diagnóstico bioquímico · 5.º Taller · Localización · Criterio de Miami · Hueso hambriento",
        [
            ("Diagnóstico Bioquímico", "Hipercalcemia + PTH elevada o inapropiadamente normal", "Excluir hipercalcemia hipocalciúrica familiar mediante relación depuración calcio/creatinina urinaria (CCCR >0.01 sugiere HPTP; <0.01 orienta a HHF no quirúrgica)."),
            ("5.º Taller Internacional", "Criterios quirúrgicos en HPTP asintomático", "Operar si calcio >1 mg/dL sobre el límite superior, TFG <60 mL/min, T-score <=-2.5 o fractura vertebral, hipercalciuria/nefrolitiasis o edad <50 años."),
            ("Localización y Miami", "US + Sestamibi/TC-4D solo para planeación quirúrgica", "Nunca usar imagen para diagnosticar HPTP. En paratiroidectomía dirigida el criterio de Miami exige caída de PTH intraoperatoria >=50 % a los 10 min postescisión."),
            ("ERC y Hueso Hambriento", "Subtotal 3.5 vs. total con autotrasplante", "En HPT secundario/terciario refractario realizar subtotal (3.5 glándulas) o total con autotrasplante en braquiorradial. Vigilar hipocalcemia profunda con hipofosfatemia."),
        ],
        nota="La localización preoperatoria negativa no descarta hiperparatiroidismo primario ni contraindica cirugía: indica exploración cervical bilateral de cuatro glándulas.",
    )
    write_clinical_svg(
        "cx-r2-b5-svg-suprarrenal-basica",
        "Patología suprarrenal básica y cirugía mínimamente invasiva",
        "Incidentaloma · Tamizaje hormonal · TC sin contraste · Feocromocitoma · Conn",
        [
            ("Dos Preguntas Clave", "¿Es funcionalmente activo? y ¿es maligno?", "Todo incidentaloma exige prueba de supresión con 1 mg de dexametasona y metanefrinas (libres plasmáticas o urinarias 24 h); agregar relación aldosterona/renina si HTA o hipokalemia."),
            ("Caracterización por TC", "Atenuación <10 UH, lavado >60 % y tamaño >4–6 cm", "Lesión homogénea <=10 UH en TC simple confirma adenoma rico en lípidos. Si >10 UH evaluar lavado absoluto >60 % a 15 min; >4–6 cm eleva riesgo de carcinoma adrenocortical."),
            ("Feocromocitoma", "Bloqueo alfa 7–14 días + volumen ANTES de beta", "Preparación obligatoria con fenoxibenzamina o doxazosina y expansión salina/hídrica antes de añadir betabloqueador. Ligadura precoz de vena suprarrenal con mínima manipulación."),
            ("Conn y Adrenalectomía", "Cateterismo venoso >35 años y vía laparoscópica", "En hiperaldosteronismo primario >35 años confirmar lateralización con cateterismo venoso suprarrenal. Laparoscopía lateral/retroperitoneal en benignos; abierta si carcinoma infiltrante."),
        ],
        nota="Jamás biopies una masa suprarrenal sin descartar feocromocitoma ni inicies betabloqueador antes del bloqueo alfa por riesgo de crisis hipertensiva mortal.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b5-mama-benigna-premaligna",
            "numero": 1,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Patología benigna y premaligna de mama",
            "subtitulo": "Evaluación triple, fibroadenoma vs. tumor filodes, papiloma intraductal, mastitis granulomatosa y lesiones de alto riesgo",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Evaluación triple BI-RADS/Tru-Cut, fibroadenoma vs. filodes, papiloma intraductal, mastitis granulomatosa y lesiones premalignas de alto riesgo",
            "preguntaInicial": "Una paciente de 41 años acude con un nódulo mamario palpable de 4.2 cm que creció en seis meses, reportado como lesión fibroepitelial celular en biopsia con aguja de corte grueso: ¿cómo integras la evaluación triple, diferencias fibroadenoma de tumor filodes y defines el margen quirúrgico sin sobretratar la axila?",
            "resumen": {
                "intro": "Más del ochenta por ciento de las consultas quirúrgicas por masa palpable, dolor o telorrea corresponden a patología mamaria benigna o proliferativa de alto riesgo. Para el residente de segundo año, el reto ya no consiste solo en descartar cáncer de forma básica, sino en exigir concordancia radiopatológica estricta en la evaluación triple, distinguir tumores fibroepiteliales que requieren márgenes amplios como el tumor filodes, evitar cirugías mutilantes en mastitis granulomatosa idiopática y decidir con criterio basado en evidencia cuándo escindir lesiones premalignas y cuándo ofrecer vigilancia estrecha con quimioprevención.",
                "secciones": [
                    {
                        "titulo": "Evaluación triple y concordancia radiopatológica en nivel R2",
                        "rotulos": [
                            "Pilares de evaluación triple",
                            "Estratificación BI-RADS",
                            "Biopsia Tru-Cut estándar",
                            "Concordancia obligatoria",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b5-svg-mama-benigna",
                            "Ruta diagnóstica y terapéutica de las lesiones benignas, fibroepiteliales, inflamatorias y premalignas de mama.",
                        ),
                        "puntos": [
                            "La evaluación triple integra exploración clínica dirigida, estudios de imagen ajustados por edad (ultrasonido como primera línea en menores de treinta años y mastografía más ultrasonido desde los treinta o treinta y cinco años) y confirmación tisular. Cuando los tres pilares concuerdan en benignidad absoluta, el valor predictivo negativo supera el noventa y nueve por ciento y evita resecciones diagnósticas innecesarias.",
                            "El sistema ACR BI-RADS estandariza la sospecha radiológica y la conducta operativa: categorías 1 y 2 son benignas de tamizaje habitual; BI-RADS 3 tiene probabilidad de malignidad menor al dos por ciento y amerita seguimiento a seis meses; mientras que BI-RADS 4 (subdividido en 4A, 4B y 4C) y BI-RADS 5 obligan invariablemente a obtener diagnóstico histológico antes de plantear cualquier intervención.",
                            "La biopsia con aguja de corte grueso (Tru-Cut o biopsia asistida por vacío) guiada por ultrasonido o estereotaxia constituye el estándar de oro frente a la aspiración con aguja fina, pues preserva la arquitectura histológica completa, distingue carcinoma in situ de carcinoma invasor, permite realizar receptores hormonales y HER2 desde el diagnóstico inicial, coloca un clip metálico de referencia para localización futura y orienta la planeación quirúrgica definitiva desde la consulta externa.",
                            "El paso crítico que define la madurez del cirujano R2 es verificar formalmente la concordancia radiopatológica junto con radiología y patología: si una lesión BI-RADS 4C o 5 arroja tejido mamario normal o cambios fibroquísticos inespecíficos en Tru-Cut, existe discordancia por probable error de muestreo y resulta obligatorio repetir una biopsia de mayor calibre asistida por vacío o efectuar escisión quirúrgica dirigida con marcaje preoperatorio (arpón, semilla radiactiva o reflector de radar).",
                        ],
                    },
                    {
                        "titulo": "Fibroadenoma: vigilancia segura frente a criterios de escisión",
                        "rotulos": [
                            "Perfil clínico y ecográfico",
                            "Criterios de vigilancia",
                            "Indicaciones de escisión",
                            "Fibroadenoma juvenil gigante",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Valoración clínica preoperatoria y selección racional entre observación ecográfica o enucleación quirúrgica mamaria.",
                        ),
                        "puntos": [
                            "El fibroadenoma es el tumor sólido benigno más frecuente en mujeres entre quince y treinta y cinco años. Representa una hiperplasia estromal y epitelial hormonodependiente que se palpa como un nódulo bien delimitado, móvil, indoloro y de consistencia ahulada; en ultrasonido muestra forma ovalada, eje paralelo a la piel, bordes circunscritos y sombra acústica lateral fina.",
                            "En mujeres jóvenes con lesión típica menor de dos a tres centímetros, asintomática, estable y con biopsia Tru-Cut concordante (o BI-RADS 3 clásico en menores de veinticinco años), el manejo conservador con seguimiento ecográfico seriado cada seis meses durante dos años es seguro, ya que hasta un tercio regresa espontáneamente o permanece sin cambios.",
                            "Las indicaciones quirúrgicas claras de enucleación o escisión local incluyen tamaño superior a tres centímetros, crecimiento documentado mayor al veinte por ciento en seis meses, aparición de novo después de los treinta y cinco o cuarenta años, dolor persistente, asimetría estética significativa, discordancia radiopatológica o hallazgo de celularidad estromal sospechosa de tumor filodes o atipia epitelial.",
                            "Los fibroadenomas complejos contienen quistes mayores de tres milímetros, adenosis esclerosante o calcificaciones epiteliales y confieren un modesto incremento del riesgo relativo de cáncer mamario (aproximadamente dos veces), sin exigir márgenes oncológicos. En adolescentes con fibroadenoma gigante juvenil (>5 cm) la escisión conservadora a través de incisiones periareolares o inframamarias preserva el brote mamario en desarrollo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 23 años con nódulo mamario ovalado, móvil, de 1.8 cm en cuadrante superoexterno, BI-RADS 3, con Tru-Cut que reporta fibroadenoma simple sin atipia y estable a los seis meses. ¿Debes programar escisión quirúrgica inmediata?",
                            "respuesta": "No. Al existir plena concordancia triple de fibroadenoma simple menor de 3 cm sin crecimiento ni atipia, la conducta de elección es vigilancia clínica y ecográfica periódica, evitando cicatrices y deformidades innecesarias.",
                        },
                    },
                    {
                        "titulo": "Tumor filodes: espectro biológico y cirugía con margen amplio",
                        "rotulos": [
                            "Clasificación histológica",
                            "Diagnóstico preoperatorio",
                            "Margen amplio >=1 cm",
                            "Manejo axilar y recurrencia",
                        ],
                        "puntos": [
                            "El tumor filodes representa menos del uno por ciento de las neoplasias mamarias y se clasifica por la OMS en benigno, limítrofe (borderline) y maligno según celularidad estromal, pleomorfismo nuclear, índice mitótico, sobrecrecimiento estromal y bordes infiltrativos. Suele aparecer en mujeres de treinta y cinco a cincuenta y cinco años como una masa indolora de crecimiento rápido que puede superar cinco centímetros.",
                            "En la biopsia con aguja de corte grueso con frecuencia resulta imposible diferenciar con certeza un fibroadenoma celular de un tumor filodes benigno, por lo que el patólogo reporta lesión fibroepitelial celular. Este diagnóstico constituye indicación formal de escisión quirúrgica completa para evaluar toda la arquitectura del estroma, el conteo mitótico y los bordes periféricos, evitando subestimar un filodes limítrofe o maligno con potencial de recurrencia rápida.",
                            "El pilar terapéutico en las variantes limítrofe y maligna —y el objetivo tradicional en filodes confirmado— es la escisión local amplia con margen libre de al menos un centímetro en todas direcciones, orientando cuidadosamente la pieza con suturas o tinta, pues la enucleación simple se asocia con tasas de recurrencia local superiores al veinte o treinta por ciento. Si la relación tumor-mama impide lograr márgenes adecuados con cosmética aceptable o existe recurrencia múltiple, se indica mastectomía simple.",
                            "Dado que el tumor filodes maligno metastatiza casi exclusivamente por vía hematógena (principalmente a pulmón y hueso) y la afectación ganglionar axilar ocurre en menos del dos al cinco por ciento de los casos, no está indicada la biopsia de ganglio centinela ni la disección axilar rutinaria salvo adenopatía clínicamente palpable comprobada por biopsia. La radioterapia adyuvante se individualiza en filodes malignos o recurrentes con márgenes estrechos.",
                        ],
                    },
                    {
                        "titulo": "Papiloma intraductal y abordaje quirúrgico de la telorrea",
                        "rotulos": [
                            "Telorrea patológica",
                            "Estudio dirigido",
                            "Escisión selectiva ductal",
                            "Papiloma con atipia",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación aséptica y técnica delicada en la microductectomía selectiva y escisión quirúrgica mamaria benigna.",
                        ),
                        "puntos": [
                            "La causa más frecuente de telorrea patológica —definida como secreción espontánea, unilateral, procedente de un único conducto, persistente y de aspecto sanguinolento o serosanguinolento— es el papiloma intraductal solitario central, seguido por ectasia ductal y carcinoma ductal in situ o invasor en diez a quince por ciento de los casos. La secreción bilateral, multiductal, lechosa o verdosa provocada al exprimir suele ser fisiológica o endocrina.",
                            "El estudio de la telorrea patológica comienza con mastografía diagnóstica (en mayores de treinta años) y ultrasonido retroareolar de alta resolución buscando dilatación ductal con nódulo intraluminal. Cuando la imagen convencional es negativa pese a secreción sanguinolenta espontánea persistente, la resonancia magnética con contraste supera a la galactografía tradicional para localizar lesiones ocultas y descartar malignidad subyacente.",
                            "El tratamiento clásico del papiloma sintomático o con telorrea patológica persistente es la escisión selectiva del conducto afectado (microductectomía), canulando el poro secretor con sonda lagrimal fina o tiñéndolo suavemente y resecando el conducto a través de una incisión periareolar estética. En pacientes posmenopáusicas con secreción de múltiples conductos puede realizarse escisión total de conductos subareolares (procedimiento de Hadfield).",
                            "En papilomas intraductales incidentales detectados por Tru-Cut sin atipia y plenamente concordantes con una lesión pequeña, las guías contemporáneas de la ASBrS permiten considerar vigilancia estrecha o escisión asistida por vacío en centros experimentados; sin embargo, todo papiloma con atipia, tamaño mayor de uno a dos centímetros, localización periférica múltiple o discordancia radiológica exige escisión quirúrgica abierta completa por riesgo de subdiagnóstico de carcinoma.",
                        ],
                    },
                    {
                        "titulo": "Mastitis lactacional frente a mastitis granulomatosa idiopática",
                        "rotulos": [
                            "Mastitis lactacional",
                            "Drenaje de absceso",
                            "Mastitis granulomatosa",
                            "Evitar cirugía mutilante",
                        ],
                        "puntos": [
                            "La mastitis lactacional ocurre generalmente en las primeras semanas posparto por estasis láctea y colonización retrograda por Staphylococcus aureus (incluido SARM en la comunidad). Se maneja manteniendo el vaciamiento mamario frecuente o lactancia activa, antiinflamatorios, compresas y antibióticos dirigidos como dicloxacilina, cefalexina o clindamicina/trimetoprim-sulfametoxazol según perfil de resistencia local.",
                            "Si la mastitis lactacional no mejora en cuarenta y ocho horas o presenta fluctuación, el ultrasonido mamario diferencia celulitis de absceso. Los abscesos menores de tres a cinco centímetros sin necrosis cutánea se resuelven de primera línea mediante aspiración seriada con aguja gruesa guiada por ultrasonido o colocación de catéter fino, reservando la incisión y drenaje quirúrgico para colecciones multiloculadas grandes, refractarias o con piel isquémica.",
                            "La mastitis granulomatosa idiopática afecta característicamente a mujeres jóvenes en edad fértil con antecedente reciente de lactancia y se manifiesta como una masa inflamatoria firme, dolorosa, con piel eritematosa, retracción y fístulas crónicas que simulan estrechamente carcinoma inflamatorio de mama o mastitis tuberculosa. Por ello resulta imperativo obtener biopsia Tru-Cut amplia, cultivos para bacterias, hongos y micobacterias (BAAR/PCR) y descartar Corynebacterium kroppenstedtii.",
                            "El error quirúrgico más grave en la mastitis granulomatosa idiopática es realizar resecciones amplias o cuadrantectomías repetidas en fase inflamatoria activa, lo que provoca dehiscencia crónica, fístulas persistentes y deformidad mutilante con altísima recurrencia. Confirmado el diagnóstico por exclusión, el manejo inicial es conservador: observación en formas leves o corticosteroides sistémicos/intralesionales (y metotrexato en refractarias), limitando al cirujano al drenaje mínimo de colecciones purulentas bien formadas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 32 años, dos años posparto, con masa inflamatoria mamaria derecha de 5 cm, piel engrosada y dos trayectos fistulosos crónicos refractarios a antibióticos. El Tru-Cut muestra granulomas no caseificantes lobulillares sin malignidad y cultivos negativos para tuberculosis y hongos. ¿Cuál es la conducta quirúrgica correcta?",
                            "respuesta": "Evitar una resección quirúrgica amplia o cuadrantectomía mutilante. Establecer diagnóstico de mastitis granulomatosa idiopática, iniciar manejo médico con corticosteroides sistémicos (o metotrexato si refractaria) y reservar procedimientos mínimos únicamente para drenar abscesos confirmados.",
                        },
                    },
                    {
                        "titulo": "Lesiones de alto riesgo: HDA, neoplasia lobulillar y cicatriz radial",
                        "rotulos": [
                            "Hiperplasia ductal atípica",
                            "Neoplasia lobulillar",
                            "Cicatriz radial",
                            "Quimioprevención y seguimiento",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de escisión diagnóstica localizada con orientación de pieza y cierre estético en lesiones mamarias de alto riesgo.",
                        ),
                        "puntos": [
                            "La hiperplasia ductal atípica (HDA) comparte características citológicas con el carcinoma ductal in situ de bajo grado pero compromete menos de dos milímetros o menos de dos conductos completos. Cuando se diagnostica en biopsia Tru-Cut conlleva una tasa de subdiagnóstico (upgrade) hacia CDIS o carcinoma invasor del quince al treinta por ciento, por lo que continúa siendo indicación estándar de escisión quirúrgica dirigida con marcaje.",
                            "La neoplasia lobulillar engloba la hiperplasia lobulillar atípica (ALH) y el carcinoma lobulillar in situ (CLIS), considerados marcadores bilaterales de riesgo elevado (cuatro a diez veces) más que precursores obligados inmediatos en su variante clásica. En CLIS clásico o ALH plenamente concordantes con imagen (hallazgo incidental sin masa), la ASBrS avala vigilancia sin escisión; en cambio, el CLIS pleomórfico o con comedonecrosis se comporta como CDIS y exige escisión quirúrgica con márgenes libres.",
                            "La cicatriz radial (lesión esclerosante compleja cuando supera diez milímetros) produce una imagen espiculada con centro radiolúcido en mastografía que imita estrechamente un carcinoma tubular o invasor. Aunque históricamente se extirpaban todas, las guías actuales de la ASBrS permiten vigilancia clínica y radiológica estrecha si la lesión es pequeña, carece por completo de atipia citológica y fue extensamente muestreada mediante biopsia asistida por vacío concordante; ante atipia asociada, tamaño grande o muestreo limitado se recomienda escisión quirúrgica dirigida.",
                            "Una vez descartado cáncer oculto, el seguimiento de pacientes con HDA, ALH o CLIS clásico requiere estratificación formal de riesgo de por vida, vigilancia anual con mastografía (considerando resonancia magnética suplementaria en riesgo acumulado superior al veinte por ciento) y consejería sobre quimioprevención durante cinco años con moduladores selectivos del receptor estrogénico (tamoxifeno en premenopáusicas, raloxifeno en posmenopáusicas) o inhibidores de aromatasa (anastrozol o exemestano en posmenopáusicas).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía operativa R2: Patología benigna, fibroepitelial y lesiones mamarias de alto riesgo",
                    "columnas": ["Entidad clínica", "Hallazgo diagnóstico clave", "Indicación quirúrgica", "Manejo axilar / adyuvancia"],
                    "filas": [
                        ["Fibroadenoma típico", "Nódulo ovalado BI-RADS 2–3, Tru-Cut benigno", "Vigilancia si <3 cm; enucleación si crece, >3 cm o atipia", "Sin cirugía axilar ni terapia sistémica"],
                        ["Tumor filodes", "Masa de crecimiento rápido; estroma hipercelular", "Escisión amplia con margen >=1 cm (o mastectomía simple)", "Sin BGC ni disección axilar de rutina"],
                        ["Papiloma intraductal", "Telorrea sanguinolenta unilateral uniductal", "Microductectomía selectiva (obligatoria si atipia)", "Descartar CDIS subyacente en pieza"],
                        ["Mastitis granulomatosa", "Masa inflamatoria/fístulas; granulomas no caseificantes", "Evitar resección mutilante; drenar solo abscesos", "Descartar cáncer/TB; esteroides o metotrexato"],
                        ["HDA / CLIS pleomórfico", "Microcalcificaciones en Tru-Cut con atipia", "Escisión quirúrgica dirigida por riesgo de upgrade", "Consejería de quimioprevención 5 años"],
                    ],
                },
                "banderas_rojas": [
                    "Aceptar un resultado benigno en biopsia Tru-Cut frente a una lesión clínica o radiológica BI-RADS 4C o 5 sin exigir rebiopsia o escisión (discordancia radiopatológica).",
                    "Enuclear de forma simple un tumor filodes limítrofe o maligno dejando márgenes <1 cm, o realizar disección axilar rutinaria innecesaria.",
                    "Ejecutar cuadrantectomías o resecciones amplias en fase aguda de mastitis granulomatosa idiopática antes de descartar carcinoma inflamatorio/tuberculosis y probar esteroides.",
                    "Omitir la escisión quirúrgica en hiperplasia ductal atípica (HDA) o en carcinoma lobulillar in situ pleomórfico diagnosticados por biopsia con aguja gruesa.",
                    "Tratar una telorrea espontánea, unilateral y sanguinolenta solo con observación o antibióticos sin descartar papiloma intraductal o carcinoma ductal oculto.",
                ],
                "perlas": [
                    "La evaluación triple solo protege contra falsos negativos cuando existe concordancia estricta entre clínica, imagen BI-RADS y biopsia con aguja de corte grueso.",
                    "Todo reporte de lesión fibroepitelial celular en Tru-Cut obliga a escisión quirúrgica para diferenciar fibroadenoma celular de tumor filodes.",
                    "El tumor filodes metastatiza por vía hematógena: exige margen amplio >=1 cm pero no requiere biopsia de ganglio centinela ni disección axilar rutinaria.",
                    "La secreción mamaria patológica (espontánea, unilateral, uniductal y hemática) exige imagen dirigida y microductectomía selectiva si persiste.",
                    "En mastitis granulomatosa idiopática menos cirugía significa mejores resultados: descarta neoplasia y tuberculosis antes de iniciar corticosteroides.",
                    "La HDA y el CLIS pleomórfico requieren escisión quirúrgica, mientras que el CLIS clásico concordante se vigila ofreciendo quimioprevención por cinco años.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos el Bloque 5 de Cirugía General R2 con la patología benigna y premaligna de mama. Aprenderás a aplicar la evaluación triple con criterio de concordancia, distinguir lesiones fibroepiteliales que exigen margen amplio y manejar con precisión mastitis granulomatosa y lesiones de alto riesgo.",
                "puentes": [
                    "Comencemos consolidando los tres pilares de la evaluación triple, la categoría BI-RADS y el concepto crítico de concordancia radiopatológica.",
                    "En segundo lugar revisaremos el fibroadenoma y los criterios exactos que separan una vigilancia segura de la indicación de escisión quirúrgica.",
                    "Ahora contrastemos el fibroadenoma con el tumor filodes: por qué exige márgenes de al menos un centímetro y por qué no operamos la axila.",
                    "Pasemos al abordaje de la telorrea patológica, el diagnóstico del papiloma intraductal y la técnica de escisión selectiva de conducto.",
                    "A continuación compararemos la mastitis lactacional con la mastitis granulomatosa idiopática para evitar resecciones mamarias mutilantes.",
                    "Cerraremos con las lesiones premalignas de alto riesgo —HDA, neoplasia lobulillar y cicatriz radial— integrando escisión frente a quimioprevención.",
                ],
                "cierre": "En cirugía mamaria benigna de nivel R2 tu mayor virtud es la precisión diagnóstica: exige concordancia radiopatológica, respeta el margen de un centímetro en filodes, frena el bisturí en mastitis granulomatosa y estratifica el riesgo en cada lesión atípica.",
            },
            "tarjetas": [
                card("¿Cuál es el valor predictivo negativo de una evaluación triple completamente concordante en benignidad mamaria?", "Supera el 99 %, permitiendo vigilancia segura sin escisión quirúrgica siempre que clínica, imagen BI-RADS y biopsia Tru-Cut coincidan."),
                card("¿Qué conducta es obligatoria ante una biopsia Tru-Cut benigna obtenida de una lesión mamaria BI-RADS 4C o 5?", "Declarar discordancia radiopatológica y repetir biopsia de mayor calibre/vacío o realizar escisión quirúrgica dirigida con marcaje."),
                card("¿Qué criterios clínicos o histológicos indican escisión quirúrgica en un fibroadenoma mamario?", "Tamaño >3 cm, crecimiento >20 % en 6 meses, dolor o deformidad, aparición de novo >35–40 años, atipia o sospecha de tumor filodes."),
                card("¿Qué margen quirúrgico es el estándar en la resección de un tumor filodes limítrofe o maligno de mama?", "Escisión local amplia con margen libre >=1 cm en todas direcciones (o mastectomía simple si la relación tumor-mama impide lograrlo)."),
                card("¿Por qué no está indicada la biopsia de ganglio centinela ni la disección axilar rutinaria en el tumor filodes maligno?", "Porque disemina casi exclusivamente por vía hematógena (pulmón/hueso) y la metástasis ganglionar axilar ocurre en menos del 2–5 % de los casos."),
                card("¿Qué características definen una telorrea patológica sospechosa de papiloma intraductal o carcinoma?", "Secreción espontánea, unilateral, procedente de un único conducto, persistente y de aspecto sanguinolento o serosanguinolento."),
                card("¿Cuál es el procedimiento quirúrgico de elección para un papiloma intraductal solitario central con telorrea sanguinolenta?", "Microductectomía o escisión selectiva del conducto afectado a través de una incisión periareolar preservando el resto del parénquima."),
                card("¿Cuál es el manejo de primera línea para un absceso mamario lactacional menor de 3–5 cm sin necrosis cutánea?", "Aspiración guiada por ultrasonido (seriada o con catéter fino) más antibioticoterapia antiestafilocócica y mantenimiento del vaciamiento mamario."),
                card("¿Qué dos diagnósticos deben excluirse obligatoriamente antes de confirmar mastitis granulomatosa idiopática?", "Carcinoma inflamatorio de mama (mediante biopsia Tru-Cut representativa) e infecciones granulomatosas como tuberculosis mamaria (BAAR/cultivo/PCR) o micosis."),
                card("¿Por qué debe evitarse la cuadrantectomía amplia inicial en fase activa de mastitis granulomatosa idiopática?", "Porque provoca alta tasa de recurrencia, dehiscencia, fístulas persistentes y deformidad mutilante; el manejo primario es médico (esteroides o metotrexato)."),
                card("¿Cuál es la conducta quirúrgica estándar ante el diagnóstico de hiperplasia ductal atípica (HDA) en biopsia con aguja gruesa?", "Escisión quirúrgica dirigida con marcaje debido a una tasa de subdiagnóstico (upgrade) hacia CDIS o cáncer invasor del 15 al 30 %."),
                card("¿Cómo difiere el manejo quirúrgico del CLIS clásico concordante frente al CLIS pleomórfico en biopsia Tru-Cut?", "El CLIS clásico concordante permite vigilancia estrecha más quimioprevención sin escisión; el CLIS pleomórfico o con comedonecrosis exige escisión con márgenes libres."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 46 años presenta una masa espiculada de 1.6 cm catalogada como BI-RADS 5 en mastografía y ultrasonido. La biopsia con aguja gruesa (Tru-Cut) reporta tejido mamario fibroso benigno sin atipia. ¿Cuál es el paso correcto?",
                    [
                        "Programar seguimiento rutinario anual porque la histología descarta cáncer",
                        "Declarar discordancia radiopatológica e indicar nueva biopsia guiada o escisión quirúrgica dirigida",
                        "Iniciar tamoxifeno profiláctico por cinco años sin repetir estudios",
                        "Realizar mastectomía radical modificada inmediata por el BI-RADS 5",
                    ],
                    1,
                    "Una histología benigna frente a una lesión BI-RADS 5 es discordante y obliga a repetir biopsia o escisión diagnóstica antes de cualquier decisión definitiva.",
                ),
                preg(
                    "Una mujer de 44 años acude por un nódulo mamario de 4.8 cm que duplicó su tamaño en cinco meses. La biopsia Tru-Cut informa lesión fibroepitelial celular sugestiva de tumor filodes limítrofe; la axila es clínicamente negativa. ¿Cuál es el tratamiento quirúrgico indicado?",
                    [
                        "Enucleación intracapsular simple para conservar la máxima estética",
                        "Mastectomía radical modificada con vaciamiento axilar niveles I y II",
                        "Escisión local amplia con margen libre >=1 cm sin biopsia de ganglio centinela ni disección axilar",
                        "Vigilancia ecográfica cada seis meses y repetir biopsia en un año",
                    ],
                    2,
                    "El tumor filodes limítrofe requiere escisión amplia con margen >=1 cm para prevenir recurrencia local; al diseminar por vía hematógena no requiere estadificación axilar rutinaria.",
                ),
                preg(
                    "¿Cuál de las siguientes pacientes con diagnóstico confirmado de fibroadenoma mamario tiene una indicación clara de escisión quirúrgica en lugar de vigilancia?",
                    [
                        "Mujer de 21 años con fibroadenoma típico de 1.5 cm asintomático y estable por un año",
                        "Mujer de 24 años con dos fibroadenomas bilaterales de 1.2 cm concordantes BI-RADS 3",
                        "Mujer de 28 años con nódulo de 2.0 cm en seguimiento estable durante 18 meses",
                        "Mujer de 38 años con fibroadenoma de 3.6 cm que aumentó 35 % de diámetro en seis meses",
                    ],
                    3,
                    "Un tamaño >3 cm y el crecimiento rápido (>20 % en 6 meses) en una paciente >35 años son indicaciones claras de escisión para aliviar síntomas y descartar tumor filodes.",
                ),
                preg(
                    "Mujer de 51 años acude por telorrea sanguinolenta espontánea, persistente y proveniente de un solo conducto del pezón izquierdo durante ocho semanas. La mastografía y el ultrasonido muestran un conducto retroareolar dilatado con una lesión intraluminal de 6 mm. ¿Cuál es el diagnóstico más probable y su manejo de elección?",
                    [
                        "Papiloma intraductal solitario; biopsia dirigida o microductectomía selectiva del conducto afectado",
                        "Galactorrea por prolactinoma; solicitar prolactina e iniciar cabergolina",
                        "Ectasia ductal bilateral benigna; indicar compresas tibias y observación",
                        "Enfermedad de Paget del pezón; realizar mastectomía total inmediata sin biopsia",
                    ],
                    0,
                    "La telorrea espontánea, unilateral, uniductal y hemática se debe más frecuentemente a un papiloma intraductal y se trata mediante escisión selectiva del conducto.",
                ),
                preg(
                    "Una mujer de 30 años, con antecedente de lactancia hace 18 meses, consulta por una masa dolorosa indurada de 6 cm con eritema y dos fístulas cutáneas en mama derecha que no respondió a dicloxacilina ni clindamicina. ¿Qué conducta inicial es obligatoria?",
                    [
                        "Realizar cuadrantectomía amplia urgente para extirpar todo el tejido inflamado",
                        "Obtener biopsia Tru-Cut y cultivos para descartar carcinoma inflamatorio y tuberculosis antes de tratar mastitis granulomatosa idiopática",
                        "Indicar mastectomía simple por fracaso del tratamiento antibiótico",
                        "Administrar tamoxifeno empírico sin biopsia tisular",
                    ],
                    1,
                    "La mastitis granulomatosa idiopática imita cáncer inflamatorio y tuberculosis; primero se confirma por biopsia y cultivos y se maneja médicamente evitando cirugías mutilantes.",
                ),
                preg(
                    "Una mujer de 54 años se somete a biopsia estereotáctica por microcalcificaciones agrupadas BI-RADS 4B; el reporte histopatológico es hiperplasia ductal atípica (HDA) en tres cilindros. ¿Cuál es la recomendación estándar?",
                    [
                        "Vigilancia anual con mastografía sin necesidad de cirugía",
                        "Mastectomía bilateral reductora de riesgo inmediata",
                        "Escisión quirúrgica dirigida con marcaje por riesgo del 15–30 % de carcinoma oculto",
                        "Radioterapia externa adyuvante sobre la mama ipsilateral sin escisión",
                    ],
                    2,
                    "La HDA en biopsia percutánea conlleva un riesgo sustancial de subdiagnóstico hacia CDIS o carcinoma invasor, por lo que requiere escisión quirúrgica dirigida.",
                ),
                preg(
                    "En una mujer de 58 años posmenopáusica, una biopsia con aguja gruesa por microcalcificaciones benignas revela de forma incidental carcinoma lobulillar in situ (CLIS) clásico, plenamente concordante con la imagen y sin masa ni necrosis. ¿Cuál es la conducta recomendada actualmente?",
                    [
                        "Mastectomía simple con biopsia de ganglio centinela ipsilateral",
                        "Radioterapia total de mama para erradicar el CLIS clásico",
                        "Escisión amplia con margen >=1 cm obligatoria en todos los casos",
                        "Vigilancia estrecha de alto riesgo más consejería para quimioprevención (raloxifeno o inhibidor de aromatasa) por cinco años",
                    ],
                    3,
                    "El CLIS clásico concordante es un marcador bilateral de riesgo, no requiere escisión rutinaria ni radioterapia, y se beneficia de vigilancia de alto riesgo y quimioprevención.",
                ),
                preg(
                    "¿Cuál de las siguientes variantes de lesión lobulillar detectada en biopsia con aguja gruesa exige escisión quirúrgica con márgenes libres por comportarse biológicamente de forma similar al CDIS?",
                    [
                        "Carcinoma lobulillar in situ (CLIS) pleomórfico o con comedonecrosis",
                        "Hiperplasia lobulillar atípica (ALH) focal incidental concordante",
                        "Adenosis esclerosante simple sin atipia citológica",
                        "Cambio fibroquístico con metaplasia apocrina benigna",
                    ],
                    0,
                    "El CLIS pleomórfico o florido con comedonecrosis presenta alta tasa de asociación a carcinoma invasor y se maneja con escisión quirúrgica completa con márgenes negativos.",
                ),
            ],
            "caso": {
                "titulo": "Consulta de mama R2: lesión fibroepitelial de crecimiento rápido y riesgo oncológico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 43 años consulta por un nódulo indoloro en mama izquierda que creció de 2 cm a 4.5 cm en siete meses. A la exploración es firme, lobulado, móvil, sin cambios cutáneos ni adenopatías axilares palpables. Mastografía y ultrasonido reportan masa circunscrita lobulada de 4.6 cm BI-RADS 4A. ¿Cuál es el paso diagnóstico inicial correcto?",
                        "opciones": [
                            {"t": "Programar enucleación quirúrgica directa en quirófano sin biopsia previa porque luce bien delimitada", "ok": False, "ir": "n1", "fb": "Error de abordaje: toda lesión BI-RADS 4 exige confirmación histológica preoperatoria con Tru-Cut para planear márgenes adecuados."},
                            {"t": "Realizar biopsia con aguja de corte grueso (Tru-Cut) guiada por ultrasonido antes de decidir la extensión quirúrgica", "ok": True, "ir": "n2", "fb": "Correcto: completas la evaluación triple obteniendo arquitectura estromal y epitelial antes de entrar a quirófano."},
                            {"t": "Indicar observación ecográfica en seis meses porque un nódulo circunscrito siempre es un fibroadenoma", "ok": False, "ir": "n1", "fb": "Peligroso: el crecimiento rápido >4 cm a los 43 años y el BI-RADS 4A obligan a descartar tumor filodes o carcinoma circunscrito."},
                        ],
                    },
                    "n2": {
                        "texto": "La biopsia Tru-Cut reporta lesión fibroepitelial con aumento de celularidad estromal y cuatro mitosis por diez campos de gran aumento, sugestiva de tumor filodes. La paciente pregunta si requiere biopsia de ganglio centinela y qué operación harás. ¿Cuál es tu plan quirúrgico?",
                        "opciones": [
                            {"t": "Enucleación extracapsular ajustada al tumor para minimizar cicatriz sin márgenes adicionales", "ok": False, "ir": "n2", "fb": "Incorrecto: la enucleación en tumor filodes conlleva tasas de recurrencia local superiores al 20–30 %."},
                            {"t": "Escisión local amplia con margen libre >=1 cm en todas direcciones, sin biopsia de ganglio centinela ni disección axilar", "ok": True, "ir": "n3", "fb": "Excelente decisión R2: aseguras control local con margen >=1 cm y evitas morbilidad axilar innecesaria."},
                            {"t": "Mastectomía radical modificada con disección axilar niveles I y II de rutina", "ok": False, "ir": "n2", "fb": "Sobretratamiento: la diseminación ganglionar del filodes es excepcional (<5 %) y la mama permite resección amplia conservadora."},
                        ],
                    },
                    "n3": {
                        "texto": "La patología definitiva confirma tumor filodes limítrofe de 4.7 cm completamente resecado con márgenes libres de 1.3 cm; sin embargo, en un cuadrante vecino biopsiado por microcalcificaciones agrupadas se reportó hiperplasia ductal atípica (HDA) en Tru-Cut. ¿Cómo manejas ese hallazgo contralateral/vecino?",
                        "opciones": [
                            {"t": "Ignorar la HDA porque ya se resecó el tumor filodes con margen amplio", "ok": False, "ir": "n3", "fb": "Incorrecto: la HDA en biopsia gruesa tiene 15–30 % de riesgo de subdiagnóstico de CDIS o cáncer invasor y requiere escisión dirigida."},
                            {"t": "Indicar escisión quirúrgica dirigida con marcaje del área de HDA y, si se descarta cáncer, ofrecer vigilancia de alto riesgo y consejería de quimioprevención", "ok": True, "ir": "fin", "fb": "Manejo integral impecable: resuelves el riesgo inmediato de subdiagnóstico y reduces el riesgo futuro de cáncer de mama."},
                            {"t": "Administrar quimioterapia sistémica adyuvante para erradicar tanto el filodes como la HDA", "ok": False, "ir": "n3", "fb": "No indicado: ni el tumor filodes limítrofe resecado R0 ni la HDA se tratan con quimioterapia citotóxica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste la evaluación triple, la escisión amplia >=1 cm sin cirugía axilar en tumor filodes y el abordaje quirúrgico y preventivo de la hiperplasia ductal atípica.",
                    },
                },
            },
            "guias": [
                {"nombre": "NCCN Clinical Practice Guidelines in Oncology: Breast Cancer Screening and Diagnosis", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_2"},
                {"nombre": "American Society of Breast Surgeons (ASBrS) — Consensus Guidelines on Concordance Assessment and High-Risk Breast Lesions", "anio": 2023, "url": "https://www.breastsurgeons.org/resources/statements"},
                {"nombre": "NCCN Clinical Practice Guidelines in Oncology: Breast Cancer Risk Reduction", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_2"},
                {"nombre": "ACR BI-RADS Atlas — American College of Radiology Breast Imaging Reporting and Data System", "anio": 2024, "url": "https://www.acr.org/Clinical-Resources/Reporting-and-Data-Systems/Bi-Rads"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b5-cancer-mama-r2",
            "numero": 2,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Cáncer de mama (enfoque R2)",
            "subtitulo": "AJCC 8.ª edición y subtipos moleculares, cirugía conservadora vs. mastectomía, ganglio centinela (ACOSOG Z0011) y neoadyuvancia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "AJCC 8.ª edición y subtipos moleculares, márgenes en cirugía conservadora vs. mastectomía, doble trazador BGC/Z0011 y terapia neoadyuvante",
            "preguntaInicial": "Una mujer de 52 años con carcinoma ductal infiltrante cT2N0M0 (2.6 cm), RE+/RP+, HER2-, grado 2, es operada con cirugía conservadora y biopsia de ganglio centinela resultando dos de tres ganglios con macrometástasis sin extensión extranodal macroscópica: ¿requiere disección axilar complementaria o aplica el criterio ACOSOG Z0011?",
            "resumen": {
                "intro": "El tratamiento contemporáneo del cáncer de mama ha transitado desde cirugías radicales mutilantes hacia una oncología personalizada donde la biología molecular, la terapia sistémica neoadyuvante y la desescalada axilar dictan cada decisión en quirófano. En el nivel R2 de Cirugía General es indispensable dominar la estadificación pronóstica de la octava edición del AJCC, aplicar con exactitud las definiciones de margen en cirugía conservadora, elegir entre las variantes de mastectomía, ejecutar e interpretar la biopsia de ganglio centinela bajo criterios ACOSOG Z0011 y reconocer cuándo la quimioterapia neoadyuvante debe preceder al bisturí.",
                "secciones": [
                    {
                        "titulo": "Estadificación anatómica y pronóstica AJCC 8.ª edición y subtipos moleculares",
                        "rotulos": [
                            "TNM anatómico clave",
                            "Estadio pronóstico AJCC 8",
                            "Subtipos moleculares",
                            "Impacto terapéutico",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b5-svg-cancer-mama",
                            "Mapa quirúrgico del cáncer de mama: estadificación AJCC 8.ª ed., márgenes, mastectomía, ganglio centinela y neoadyuvancia.",
                        ),
                        "puntos": [
                            "La estadificación anatómica TNM clasifica el tumor primario por tamaño e invasión local: Tis (carcinoma in situ), T1 (<=2 cm), T2 (>2 a <=5 cm), T3 (>5 cm) y T4 (extensión a pared torácica T4a, edema/ulceración cutánea o piel de naranja T4b, ambos T4c o carcinoma inflamatorio T4d). El estado ganglionar N distingue enfermedad clínica y patológica (pN1: 1–3 ganglios axilares; pN2: 4–9; pN3: >=10 o infraclaviculares/supraclaviculares) y M1 define metástasis a distancia.",
                            "La octava edición del AJCC incorporó el estadio pronóstico clínico y patológico integrando el grado histológico de Nottingham (1–3), receptores de estrógeno (RE), receptores de progesterona (RP), sobreexpresión o amplificación de HER2 (inmunohistoquímica 3+ o 2+ confirmado por FISH) y firmas genómicas como Oncotype DX en tumores seleccionados RE+/HER2-. Así, dos tumores anatómicos T2N0 pueden ubicarse en estadios pronósticos muy distintos según su biología.",
                            "Por inmunohistoquímica aproximada distinguimos cuatro grandes subtipos moleculares: luminal A (RE+, RP alto, HER2-, Ki-67 bajo <14–20 %, excelente respuesta endocrina y menor sensibilidad a quimioterapia), luminal B (RE+, HER2- con Ki-67 alto/RP bajo o HER2+, mayor riesgo de recaída), HER2 enriquecido (RE-/RP-, HER2+, agresivo pero altamente sensible a doble bloqueo anti-HER2) y triple negativo (RE-/RP-/HER2-, alta tasa proliferativa y predilección visceral temprana).",
                            "Establecer el perfil inmunohistoquímico completo en la biopsia con aguja grueso inicial resulta indispensable antes de operar, ya que determina no solo el pronóstico y la secuencia de quimioterapia o terapia endocrina adyuvante, sino si la paciente debe recibir terapia sistémica neoadyuvante antes de la cirugía mamaria y axilar.",
                        ],
                    },
                    {
                        "titulo": "Cirugía conservadora de mama: selección, márgenes y radioterapia",
                        "rotulos": [
                            "Equivalencia oncológica",
                            "Márgenes SSO-ASTRO",
                            "Contraindicaciones clave",
                            "Radioterapia obligatoria",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Integración de biomarcadores RE/RP, HER2 y terapias dirigidas con la estrategia quirúrgica conservadora y neoadyuvante.",
                        ),
                        "puntos": [
                            "Ensayos históricos con seguimiento mayor de veinte años (NSABP B-06 y Milán) demostraron que la cirugía conservadora de mama (CCM) seguida de radioterapia total de mama ofrece supervivencia global idéntica a la mastectomía en estadios tempranos. El objetivo técnico es extirpar el tumor con bordes limpios manteniendo una relación volumen tumoral-mama que permita un resultado estético satisfactorio, apoyándose en técnicas oncoplásticas cuando es necesario.",
                            "Las guías de consenso SSO-ASTRO-ASCO establecen definiciones precisas de margen negativo: en carcinoma invasor estadio I y II el estándar es 'no tinta en tumor' (ausencia de células invasoras o CDIS tocando la tinta de patología), sin beneficio al reescindir márgenes cercanos negativos; en cambio, en carcinoma ductal in situ (CDIS) puro tratado con CCM y radioterapia se requiere un margen óptimo de al menos dos milímetros.",
                            "Las contraindicaciones absolutas de CCM incluyen enfermedad multicéntrica (dos o más tumores en cuadrantes diferentes imposibles de resecar con una incisión estética), microcalcificaciones difusas de aspecto maligno en toda la mama, antecedente de radioterapia previa sobre la pared torácica o mama, persistencia de márgenes positivos tras reescisiones razonables y embarazo en primer o segundo trimestre cuando no pueda diferirse la radioterapia posparto.",
                            "La radioterapia adyuvante tras CCM es obligatoria en la inmensa mayoría de las pacientes porque reduce a menos de la mitad la recurrencia local y mejora la supervivencia específica por cáncer de mama. Solo en mujeres mayores de setenta años con tumores T1N0, RE+, HER2- y adherencia asegurada a terapia endocrina puede valorarse multidisciplinariamente su omisión (ensayos CALGB 9343 y PRIME II).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 49 años con carcinoma ductal infiltrante T1cN0 RE+ es operada con cirugía conservadora. Patología reporta tumor completamente resecado, borde anterior libre a 0.8 mm sin tinta tocando tumor invasor ni CDIS. ¿Debes llevarla a quirófano para reescisión del margen anterior?",
                            "respuesta": "No. Según el consenso SSO-ASTRO para carcinoma invasor tratado con cirugía conservadora y radioterapia, el margen adecuado es 'no tinta en tumor'; un margen libre de 0.8 mm es negativo y reescindir no disminuye la recurrencia local.",
                        },
                    },
                    {
                        "titulo": "Mastectomía radical modificada y variantes preservadoras de piel y pezón",
                        "rotulos": [
                            "Mastectomía de Madden",
                            "Mastectomía simple",
                            "Preservadora piel y pezón",
                            "Planos anatómicos seguros",
                        ],
                        "puntos": [
                            "La mastectomía radical modificada (técnica de Madden) consiste en extirpar todo el parénquima mamario, el complejo areola-pezón, la piel sobreyacente y la fascia del pectoral mayor en continuidad con la disección de ganglios axilares niveles I y II, preservando ambos músculos pectorales (mayor y menor) junto con los nervios pectorales medial y lateral. Reemplazó históricamente a la mastectomía radical clásica de Halsted y a la de Patey.",
                            "Cuando la axila es clínicamente negativa y se maneja mediante biopsia de ganglio centinela o en carcinoma ductal in situ extenso, se realiza mastectomía total (simple) sin vaciamiento axilar completo. En ambos procedimientos es clave disecar exactamente en el plano superficial de la fascia superficial entre el tejido celular subcutáneo y el parénquima glandular para no dejar tejido mamario residual ni adelgazar en exceso los colgajos cutáneos provocando necrosis.",
                            "En pacientes seleccionadas que desean reconstrucción mamaria inmediata, la mastectomía preservadora de piel (skin-sparing) reseca el complejo areola-pezón con mínima piel peritumoral preservando la envoltura cutánea. La mastectomía preservadora de pezón (nipple-sparing) conserva el complejo areola-pezón en tumores periféricos alejados del pezón (generalmente >1–2 cm), sin compromiso dérmico ni telorrea sanguinolenta, exigiendo siempre biopsia del margen retroareolar libre de tumor.",
                            "La reconstrucción inmediata (con expansor/implante o colgajo autólogo como DIEP o dorsal ancho) es oncológicamente segura y no retrasa la detección de recurrencias ni la quimioterapia adyuvante, aunque la necesidad anticipada de radioterapia posmastectomía (tumores T3–T4, N2–N3 o márgenes comprometidos) influye en elegir una reconstrucción diferida o en dos tiempos para minimizar contractura capsular y complicaciones de herida.",
                        ],
                    },
                    {
                        "titulo": "Estadificación axilar: biopsia de ganglio centinela y criterios ACOSOG Z0011",
                        "rotulos": [
                            "Técnica doble trazador",
                            "Indicaciones de BGC",
                            "Criterios ACOSOG Z0011",
                            "Límites y extensión",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Campo estéril axilar y delimitación anatómica durante biopsia de ganglio centinela y disección ganglionar reglada.",
                        ),
                        "puntos": [
                            "La biopsia de ganglio centinela (BGC) identifica el primer relevo linfático que drena el tumor mamario, evitando disecciones axilares innecesarias en pacientes con axila clínicamente negativa (cN0). Utilizar técnica de doble trazador —coloide marcado con tecnecio-99m detectado con sonda gamma más colorante azul vital (isosulfán o azul patente) inyectados subareolarmente— logra tasas de identificación superiores al noventa y cinco por ciento con falsos negativos menores al diez por ciento.",
                            "La BGC está indicada en cáncer de mama invasor cN0 (estadios I y II), en carcinoma ductal in situ extenso sometido a mastectomía (ya que tras retirar la mama no podrá mapearse la axila si aparece foco invasor oculto) y en pacientes cN1 que convierten a ycN0 tras quimioterapia neoadyuvante empleando doble trazador, marcaje con clip del ganglio biopsiado inicialmente (disección axilar dirigida) y resección de al menos tres ganglios centinela.",
                            "El ensayo aleatorizado ACOSOG Z0011 transformó la cirugía axilar moderna: demostró a diez años de seguimiento que omitir la disección axilar completa no compromete la supervivencia global ni el control regional en mujeres con tumores cT1–T2, axila clínicamente negativa (cN0), tratadas con cirugía conservadora más radioterapia tangencial total de mama y terapia sistémica adyuvante, que presentan únicamente uno o dos ganglios centinela positivos sin extensión extranodal macroscópica.",
                            "No deben aplicarse los criterios ACOSOG Z0011 de forma indiscriminada: quedan excluidas las pacientes con tumores T3–T4, tres o más ganglios centinela positivos, extensión extranodal gruesa, conglomerados ganglionares, quienes recibieron mastectomía sin radioterapia regional planificada (aunque el estudio AMAROS avala radioterapia axilar como alternativa equivalente a la disección en ciertos casos) y aquellas con enfermedad residual positiva tras quimioterapia neoadyuvante.",
                        ],
                    },
                    {
                        "titulo": "Disección ganglionar axilar y prevención de complicaciones anatómicas",
                        "rotulos": [
                            "Niveles de Berg",
                            "Nervio torácico largo",
                            "Paquete toracodorsal",
                            "Linfedema y seroma",
                        ],
                        "puntos": [
                            "La disección axilar oncológica estándar comprende los niveles I (lateral al borde externo del pectoral menor) y II (posterior al pectoral menor) de Berg, obteniendo idealmente un mínimo de diez ganglios para estadificación exacta. Sus límites anatómicos son la vena axilar por arriba, el músculo dorsal ancho por fuera, la pared torácica (serrato anterior) medialmente y el borde medial del pectoral menor; el nivel III se reseca solo si hay adenopatías macroscópicas.",
                            "Durante la disección medial sobre la pared torácica es imperativo identificar y preservar el nervio torácico largo (de Bell), adherido a la fascia del músculo serrato anterior. Su lesión provoca parálisis del serrato y escápula alada con limitación severa para elevar el brazo por encima del plano horizontal, una de las secuelas funcionales más incapacitantes de la cirugía axilar.",
                            "En el límite posterior y lateral corre el paquete neurovascular toracodorsal (arteria, vena y nervio toracodorsal) inervando al músculo dorsal ancho; su sección ocasiona debilidad en la aducción y rotación interna del hombro y además inutiliza el colgajo de dorsal ancho para una futura reconstrucción mamaria. El nervio intercostobraquial atraviesa el campo axilar y puede preservarse si no hay tumor adherido, aunque su sección suele causar solo hipoestesia en cara medial del brazo.",
                            "La complicación tardía más temida de la disección axilar es el linfedema crónico del miembro superior (incidencia de quince a veinticinco por ciento frente a menos del cinco por ciento en BGC), especialmente cuando se combina con radioterapia axilar y obesidad. Las complicaciones tempranas incluyen seroma axilar (prevenido con hemostasia meticulosa, drenaje cerrado succionado y rehabilitación temprana del hombro) e infección del sitio quirúrgico.",
                        ],
                        "ejercicio": {
                            "pregunta": "En el día 14 posterior a una mastectomía radical modificada derecha, la paciente refiere dificultad para peinarse y al empujar contra la pared se evidencia protrusión marcada del borde medial de la escápula derecha. ¿Qué estructura anatómica se lesionó y sobre qué músculo transcurre?",
                            "respuesta": "Se lesionó el nervio torácico largo (de Bell), que discurre verticalmente sobre la pared torácica medial a lo largo de la fascia del músculo serrato anterior, provocando parálisis de este músculo y escápula alada.",
                        },
                    },
                    {
                        "titulo": "Terapia sistémica neoadyuvante y coordinación multidisciplinaria",
                        "rotulos": [
                            "Objetivos neoadyuvantes",
                            "Candidatas prioritarias",
                            "Respuesta patológica",
                            "Planeación posneoadyuvante",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Evaluación multidisciplinaria preoperatoria y marcaje tumoral antes y después de terapia sistémica neoadyuvante.",
                        ),
                        "puntos": [
                            "La terapia sistémica neoadyuvante (quimioterapia, terapia anti-HER2, inmunoterapia o terapia endocrina preoperatoria) ofrece supervivencia equivalente a la terapia adyuvante pero aporta cuatro ventajas decisivas: vuelve operables tumores localmente avanzados o inflamatorios, reduce el volumen tumoral permitiendo cirugía conservadora en pacientes inicialmente candidatas a mastectomía, logra subestadificación axilar evitando vaciamientos en casi la mitad de las cN1 y evalúa in vivo la quimiosensibilidad tumoral.",
                            "Las candidatas prioritarias a neoadyuvancia según NCCN son todas las pacientes con cáncer de mama localmente avanzado (estadio III, carcinoma inflamatorio T4d), tumores HER2 positivos o triple negativos >=T2 (>=2 cm) o con ganglios positivos (cN+), y aquellas con tumores luminales voluminosos donde reducir tamaño permita conservar la mama. Antes del primer ciclo es obligatorio colocar un clip radiopaco en el tumor primario y en cualquier ganglio biopsiado positivo.",
                            "Alcanzar respuesta patológica completa (pCR, ausencia de carcinoma invasor residual en mama y axila) constituye el marcador pronóstico más potente en subtipos HER2+ y triple negativo. Cuando persiste enfermedad residual tras neoadyuvancia, se escalan tratamientos adyuvantes que mejoran la supervivencia global: trastuzumab emtansina (T-DM1) en HER2 positivo (ensayo KATHERINE) y capecitabina en triple negativo (ensayo CREATE-X).",
                            "En carcinoma inflamatorio de mama (T4d), la neoadyuvancia es siempre el primer paso y nunca se indica cirugía conservadora ni biopsia de ganglio centinela incluso con respuesta clínica completa: el estándar innegociable sigue siendo mastectomía radical modificada con disección axilar niveles I y II seguida de radioterapia torácica y regional para garantizar el control locorregional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen quirúrgico R2: Subtipos, márgenes y decisiones axilares en cáncer de mama",
                    "columnas": ["Escenario clínico", "Estándar quirúrgico mamario", "Estándar axilar", "Clave multidisciplinaria"],
                    "filas": [
                        ["Invasor cT1–T2 cN0 (CCM)", "Tumorectomía con margen 'no tinta en tumor'", "BGC con doble trazador; aplicar Z0011 si 1–2 GC+", "Radioterapia total de mama obligatoria"],
                        ["CDIS puro candidato a CCM", "Escisión con margen óptimo >=2 mm", "Sin BGC en CCM (BGC solo si mastectomía)", "RT adyuvante + terapia endocrina si RE+"],
                        ["HER2+ o TN >=2 cm o cN+", "Clip previo + cirugía posneoadyuvancia", "Disección axilar dirigida si ycN0; DA si ypN+", "T-DM1 (HER2+) o capecitabina (TN) si residual"],
                        ["Carcinoma inflamatorio T4d", "Mastectomía radical modificada (Madden)", "Disección axilar completa niveles I–II siempre", "Quimioterapia neoadyuvante inicial + RT"],
                    ],
                },
                "banderas_rojas": [
                    "Operar de entrada un carcinoma inflamatorio de mama (T4d) o intentar cirugía conservadora/ganglio centinela en lugar de iniciar quimioterapia neoadyuvante seguida de MRM.",
                    "Reescindir de forma innecesaria márgenes negativos cercanos en carcinoma invasor que cumplen el estándar 'no tinta en tumor', o dejar márgenes <2 mm en CDIS sin valorar reescisión.",
                    "Omitir la colocación de clips metálicos en el tumor primario y en el ganglio axilar positivo antes de iniciar quimioterapia neoadyuvante.",
                    "Aplicar los criterios ACOSOG Z0011 para omitir disección axilar en pacientes con >=3 ganglios centinela positivos, extensión extranodal gruesa, tumores T3–T4 o mastectomía sin radioterapia.",
                    "Lesionar el nervio torácico largo (escápula alada) o el paquete toracodorsal durante la disección axilar por no identificar los planos musculares profundos.",
                    "Indicar biopsia de ganglio centinela sin doble trazador en axila convertida a ycN0 tras neoadyuvancia, elevando inaceptablemente la tasa de falsos negativos.",
                ],
                "perlas": [
                    "La estadificación pronóstica AJCC 8.ª edición combina TNM anatómico con grado histológico, RE, RP, HER2 y firmas genómicas para definir el riesgo real.",
                    "En cirugía conservadora con radioterapia, el margen óptimo es 'no tinta en tumor' para carcinoma invasor y >=2 mm para CDIS puro.",
                    "ACOSOG Z0011 evita la disección axilar en T1–T2 cN0 tratadas con CCM más radioterapia total de mama cuando existen solo uno o dos ganglios centinela positivos.",
                    "La mastectomía radical modificada de Madden preserva ambos músculos pectorales y diseca niveles axilares I y II.",
                    "El doble trazador (Tc-99m más colorante azul vital) maximiza la identificación del ganglio centinela y minimiza falsos negativos.",
                    "En HER2+ y triple negativo >=2 cm o N+, la neoadyuvancia evalúa respuesta patológica completa y permite escalar adyuvancia con T-DM1 o capecitabina si hay tumor residual.",
                ],
            },
            "guion": {
                "entrada": "Continuamos el Bloque 5 de Cirugía General R2 con cáncer de mama. Analizaremos cómo la biología molecular y la estadificación AJCC octava edición guían la selección entre cirugía conservadora, mastectomía, biopsia de ganglio centinela bajo criterios Z0011 y terapia neoadyuvante.",
                "puentes": [
                    "Comencemos integrando el TNM anatómico con el estadio pronóstico AJCC octava edición y los cuatro grandes subtipos moleculares.",
                    "Ahora precisaremos las reglas de la cirugía conservadora de mama: criterios de márgenes SSO-ASTRO, contraindicaciones y papel insustituible de la radioterapia.",
                    "En tercer lugar compararemos la mastectomía radical modificada de Madden frente a la mastectomía simple y las técnicas preservadoras de piel y pezón.",
                    "Pasemos a la estadificación axilar moderna: doble trazador en ganglio centinela y cuándo aplicar o no los criterios ACOSOG Z0011.",
                    "Después revisaremos la anatomía crítica de la disección axilar niveles I y II para proteger los nervios torácico largo y toracodorsal y reducir linfedema.",
                    "Cerraremos revisando el papel estratégico de la terapia neoadyuvante, el marcaje con clips y el impacto pronóstico de la respuesta patológica completa.",
                ],
                "cierre": "El cirujano moderno de cáncer de mama opera con la biología en mente: respeta los márgenes basados en evidencia, desescala la axila cuando Z0011 lo permite y coordina la neoadyuvancia antes de la primera incisión cuando el subtipo lo demanda.",
            },
            "tarjetas": [
                card("¿Qué variables biológicas agrega el estadio pronóstico del AJCC 8.ª edición al TNM anatómico en cáncer de mama?", "Grado histológico, receptores de estrógeno (RE), receptores de progesterona (RP), estado HER2 y paneles genómicos (como Oncotype DX) en tumores RE+/HER2- seleccionados."),
                card("¿Cómo se define inmunohistoquímicamente el subtipo luminal A de cáncer de mama?", "RE positivo, RP alto, HER2 negativo y Ki-67 bajo (<14–20 %); conlleva mejor pronóstico y alta sensibilidad a terapia endocrina."),
                card("¿Cuál es la definición estándar SSO-ASTRO de margen negativo en cirugía conservadora por cáncer de mama invasor estadio I–II?", "'No tinta en tumor' (ausencia de células de carcinoma invasor o CDIS tocando la tinta de patología), siempre acompañada de radioterapia adyuvante."),
                card("¿Qué ancho de margen quirúrgico se recomienda como estándar en cirugía conservadora por carcinoma ductal in situ (CDIS) puro?", "Al menos 2 mm libre de enfermedad en todas direcciones cuando se administra radioterapia total de mama adyuvante."),
                card("¿Qué contraindicaciones absolutas impiden realizar cirugía conservadora de mama?", "Enfermedad multicéntrica, microcalcificaciones malignas difusas, radioterapia previa sobre esa mama/tórax, márgenes persistentemente positivos y embarazo en 1.º–2.º trimestre."),
                card("¿Qué estructuras anatómicas reseca y cuáles preserva la mastectomía radical modificada técnica de Madden?", "Reseca mama, complejo areola-pezón, fascia del pectoral mayor y ganglios axilares niveles I–II; preserva los músculos pectoral mayor y pectoral menor."),
                card("¿Qué requisito intraoperatorio es indispensable durante una mastectomía preservadora de pezón (nipple-sparing)?", "Obtener y confirmar margen retroareolar subyacente negativo para carcinoma; si resulta positivo, debe resecarse el complejo areola-pezón."),
                card("¿Qué dos agentes integran el doble trazador estándar para maximizar la precisión de la biopsia de ganglio centinela?", "Radiocoloide de tecnecio-99m (sonda gamma) combinado con colorante azul vital (isosulfán o azul patente) inyectados periareolar o peritumoralmente."),
                card("¿Cuáles son los cinco requisitos fundamentales para omitir disección axilar aplicando ACOSOG Z0011?", "Tumor cT1–T2, axila cN0, 1–2 ganglios centinela positivos sin extensión extranodal gruesa, cirugía conservadora con radioterapia total de mama y terapia sistémica adyuvante."),
                card("¿Qué secuela clínica produce la lesión del nervio torácico largo durante una disección ganglionar axilar?", "Parálisis del músculo serrato anterior manifestada como escápula alada y dificultad para elevar el brazo por encima de la horizontal."),
                card("¿Por qué es importante preservar el paquete neurovascular toracodorsal en una disección axilar niveles I y II?", "Evita debilidad de aducción/rotación interna del hombro por denervación del dorsal ancho y preserva este músculo para una posible reconstrucción mamaria con colgajo."),
                card("¿Qué subtipos de cáncer de mama estadio II–III se benefician prioritariamente de quimioterapia neoadyuvante antes de cirugía?", "Tumores HER2 positivos y triple negativos >=2 cm o con ganglios positivos (cN+), así como todo carcinoma inflamatorio (T4d) y tumores localmente avanzados."),
            ],
            "preguntas": [
                preg(
                    "Una paciente de 55 años presenta carcinoma ductal infiltrante cT1cN0M0, grado 1, RE 95 %, RP 90 %, HER2 negativo y Ki-67 de 8 %. ¿A qué subtipo molecular aproximado corresponde?",
                    [
                        "Luminal A",
                        "Luminal B HER2 positivo",
                        "HER2 enriquecido puro",
                        "Basal-like / Triple negativo",
                    ],
                    0,
                    "RE positivo fuerte, RP alto, HER2 negativo y Ki-67 bajo definen al subtipo luminal A, de curso más indolente y alta sensibilidad a hormonoterapia.",
                ),
                preg(
                    "Mujer de 50 años operada con cirugía conservadora por carcinoma ductal in situ (CDIS) puro grado 2 de 2.4 cm. Patología reporta foco de CDIS a 0.5 mm del margen medial sin tinta sobre el tumor. ¿Cuál es la recomendación acorde a las guías SSO-ASTRO-ASCO?",
                    [
                        "Aceptar el margen de 0.5 mm porque en CDIS también aplica 'no tinta en tumor'",
                        "Realizar reescisión del margen medial para alcanzar el estándar óptimo de >=2 mm",
                        "Efectuar disección ganglionar axilar inmediata niveles I y II",
                        "Omitir la radioterapia adyuvante para evitar fibrosis",
                    ],
                    1,
                    "A diferencia del carcinoma invasor ('no tinta en tumor'), en el CDIS puro tratado con cirugía conservadora y radioterapia el margen óptimo estándar es >=2 mm.",
                ),
                preg(
                    "¿En cuál de las siguientes pacientes con cáncer de mama está absolutamente contraindicada la cirugía conservadora de mama?",
                    [
                        "Mujer de 62 años con tumor único de 2.8 cm en cuadrante superoexterno de mama grande",
                        "Mujer de 48 años con tumor de 1.9 cm RE negativo y HER2 positivo que respondió a neoadyuvancia",
                        "Mujer de 44 años con antecedente de radioterapia torácica previa en manto por linfoma de Hodgkin y tumor invasor de 1.5 cm",
                        "Mujer de 57 años con carcinoma ductal infiltrante de 2.2 cm y un ganglio centinela positivo",
                    ],
                    2,
                    "El antecedente de irradiación previa de la mama o pared torácica impide administrar la radioterapia adyuvante obligatoria y contraindica la cirugía conservadora.",
                ),
                preg(
                    "Mujer de 53 años con carcinoma ductal infiltrante cT2 (3.0 cm) cN0 RE+/HER2-, operada con cirugía conservadora y biopsia de ganglio centinela con doble trazador. Patología reporta 2 de 4 ganglios centinela con macrometástasis sin extensión extranodal macroscópica y márgenes libres. Recibirá radioterapia total de mama y terapia sistémica. ¿Qué conducta axilar corresponde?",
                    [
                        "Completar disección ganglionar axilar niveles I y II en un segundo tiempo",
                        "Realizar mastectomía radical modificada por tener dos ganglios positivos",
                        "Extirpar exclusivamente los ganglios del nivel III infraclavicular",
                        "Omitir la disección axilar complementaria aplicando los criterios ACOSOG Z0011",
                    ],
                    3,
                    "Cumple todos los criterios de ACOSOG Z0011 (T1–T2, cN0, 1–2 GC positivos sin extensión extranodal gruesa, CCM + radioterapia total de mama + terapia sistémica).",
                ),
                preg(
                    "¿Por qué se realiza biopsia de ganglio centinela en una paciente con carcinoma ductal in situ (CDIS) extenso que será sometida a mastectomía total, pero no en una paciente con CDIS pequeño sometida a cirugía conservadora?",
                    [
                        "Porque si la pieza de mastectomía revela un foco invasor oculto, después de extirpar la mama ya no será posible mapear el drenaje linfático centinela",
                        "Porque el CDIS metastatiza a la axila en más del 35 % de las pacientes operadas con mastectomía",
                        "Porque la mastectomía total requiere obligatoriamente resecar al menos diez ganglios axilares",
                        "Porque el colorante azul vital no puede usarse durante una cirugía conservadora",
                    ],
                    0,
                    "Tras una mastectomía se interrumpen las vías linfáticas mamarias; realizar BGC simultánea protege contra tener que efectuar una disección axilar completa si aparece microinvasión o invasión oculta.",
                ),
                preg(
                    "Durante una disección axilar niveles I y II se lesiona inadvertidamente el nervio que desciende en la profundidad posterior acompañando a los vasos que irrigan al músculo dorsal ancho. ¿Qué estructura se dañó y qué implicación quirúrgica adicional tiene?",
                    [
                        "Nervio torácico largo; genera escápula alada inmediata",
                        "Nervio toracodorsal; causa debilidad de aducción del hombro y compromete el uso futuro del colgajo de dorsal ancho",
                        "Nervio pectoral medial; provoca parálisis del diafragma ipsilateral",
                        "Nervio intercostobraquial; paraliza el músculo bíceps braquial",
                    ],
                    1,
                    "El paquete toracodorsal inerva e irriga al dorsal ancho; preservarlo mantiene la fuerza del hombro y la opción reconstructiva con colgajo miocutáneo.",
                ),
                preg(
                    "Mujer de 46 años con tumor mamario de 3.2 cm y un ganglio axilar palpable biopsiado positivo (cT2N1M0), subtipo HER2 positivo (IHQ 3+, RE-/RP-). ¿Cuál es la secuencia terapéutica inicial óptima?",
                    [
                        "Mastectomía radical modificada inmediata seguida de tamoxifeno oral",
                        "Cirugía conservadora inmediata con omisión de terapia sistémica",
                        "Colocación de clips en tumor y ganglio positivo, quimioterapia neoadyuvante con doble bloqueo anti-HER2 y posterior cirugía",
                        "Radioterapia neoadyuvante exclusiva seguida de observación",
                    ],
                    2,
                    "En cáncer de mama HER2+ >=2 cm o N+, la terapia neoadyuvante con bloqueo anti-HER2 es estándar para subestadificar mama/axila y guiar la terapia adyuvante (T-DM1 si hay enfermedad residual).",
                ),
                preg(
                    "Una mujer de 56 años presenta eritema difuso y piel de naranja que abarca más de un tercio de la mama derecha de instalación rápida en seis semanas; la biopsia confirma carcinoma ductal infiltrante con émbolos tumorales en linfáticos dérmicos (cT4dN1M0). Tras completar quimioterapia neoadyuvante con respuesta clínica completa, ¿qué cirugía está indicada?",
                    [
                        "Cirugía conservadora con biopsia de ganglio centinela",
                        "Mastectomía preservadora de pezón sin cirugía axilar",
                        "Vigilancia sin cirugía por respuesta clínica completa",
                        "Mastectomía radical modificada (Madden) con disección axilar niveles I–II seguida de radioterapia",
                    ],
                    3,
                    "En el carcinoma inflamatorio de mama (T4d), la neoadyuvancia es seguida siempre por mastectomía radical modificada y radioterapia; la CCM y la BGC están contraindicadas por alto riesgo de recaída.",
                ),
            ],
            "caso": {
                "titulo": "Comité de mama R2: cirugía conservadora, axila Z0011 y neoadyuvancia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 54 años con carcinoma ductal infiltrante único en cuadrante superoexterno izquierdo de 2.4 cm (cT2), axila clínicamente y ecográficamente negativa (cN0), sin metástasis a distancia (M0), grado 2, RE 90 %, RP 80 %, HER2 negativo, Ki-67 12 %. Desea conservar su mama y no tiene antecedente de irradiación torácica. ¿Qué plan quirúrgico inicial propones?",
                        "opciones": [
                            {"t": "Cirugía conservadora de mama con orientación de márgenes y biopsia de ganglio centinela con doble trazador", "ok": True, "ir": "n2", "fb": "Correcto: tumor luminal A T2N0 único en paciente candidata a radioterapia es ideal para cirugía conservadora más BGC."},
                            {"t": "Mastectomía radical modificada con disección axilar niveles I y II obligatoria por medir más de 2 cm", "ok": False, "ir": "n1", "fb": "Innecesario: tumores T2 únicos con buena relación tumor-mama tienen supervivencia idéntica con cirugía conservadora + RT y axila cN0 se estadifica con BGC."},
                            {"t": "Cirugía conservadora sin radioterapia adyuvante por ser RE positivo", "ok": False, "ir": "n1", "fb": "Error oncológico: a los 54 años la radioterapia adyuvante es obligatoria tras CCM para mantener el control local y la supervivencia."},
                        ],
                    },
                    "n2": {
                        "texto": "La patología definitiva confirma carcinoma ductal infiltrante de 2.5 cm, todos los márgenes libres (el más cercano a 1.0 mm, sin tinta en tumor) y un ganglio centinela con macrometástasis de 3 mm de un total de tres ganglios centinela extirpados, sin extensión extranodal macroscópica. ¿Cuál es tu decisión respecto a márgenes y axila?",
                        "opciones": [
                            {"t": "Reoperar para ampliar el margen de 1.0 mm a >=5 mm y efectuar disección axilar completa", "ok": False, "ir": "n2", "fb": "Sobretratamiento: 1.0 mm sin tinta en tumor es margen negativo en invasor y 1 ganglio centinela positivo cumple criterios ACOSOG Z0011."},
                            {"t": "Declarar márgenes negativos ('no tinta en tumor') y omitir la disección axilar complementaria bajo criterios ACOSOG Z0011, continuando a radioterapia total de mama y terapia sistémica", "ok": True, "ir": "n3", "fb": "Excelente manejo R2 basado en evidencia: aplicas exactamente SSO-ASTRO y ACOSOG Z0011 evitando linfedema."},
                            {"t": "Omitir la disección axilar pero suspender la radioterapia para evitar neumonitis", "ok": False, "ir": "n2", "fb": "Grave error: el beneficio y seguridad de omitir la disección axilar en Z0011 dependen directamente de administrar radioterapia total de mama."},
                        ],
                    },
                    "n3": {
                        "texto": "En la misma sesión de comité discuten a una segunda paciente de 42 años con carcinoma ductal infiltrante de 3.4 cm, ganglio axilar biopsiado positivo (cT2N1M0), subtipo triple negativo (RE-/RP-/HER2-). ¿Qué secuencia terapéutica recomiendas?",
                        "opciones": [
                            {"t": "Operar de inmediato con mastectomía simple y omitir quimioterapia si los márgenes salen limpios", "ok": False, "ir": "n3", "fb": "Incorrecto: el cáncer triple negativo T2N1 requiere terapia sistémica neoadyuvante antes de la cirugía."},
                            {"t": "Colocar clips en tumor y ganglio positivo, iniciar quimioinmunoterapia neoadyuvante y revalorar respuesta para cirugía dirigida", "ok": True, "ir": "fin", "fb": "Decisión impecable: permites subestadificación mamaria/axilar y evalúas respuesta patológica completa para ajustar la adyuvancia."},
                            {"t": "Iniciar terapia endocrina neoadyuvante con anastrozol durante seis meses", "ok": False, "ir": "n3", "fb": "Inútil: los tumores triple negativos carecen de receptores hormonales y no responden a inhibidores de aromatasa."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste estadificación AJCC 8.ª edición, márgenes SSO-ASTRO, desescalada axilar ACOSOG Z0011 y selección adecuada para terapia neoadyuvante.",
                    },
                },
            },
            "guias": [
                {"nombre": "NCCN Clinical Practice Guidelines in Oncology: Breast Cancer", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
                {"nombre": "SSO-ASTRO Consensus Guideline on Margins for Breast-Conserving Surgery (Moran MS et al., Ann Surg Oncol)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24515565/"},
                {"nombre": "ACOSOG Z0011 (Alliance) 10-Year Randomized Clinical Trial (Giuliano AE et al., JAMA)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28898379/"},
                {"nombre": "American Society of Breast Surgeons (ASBrS) — Consensus Guideline on Axillary Management in Breast Cancer", "anio": 2022, "url": "https://www.breastsurgeons.org/resources/statements"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b5-patologia-tiroidea-quirurgica",
            "numero": 3,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Patología tiroidea quirúrgica",
            "subtitulo": "Nódulo tiroideo (TI-RADS y Bethesda), bocio compresivo, enfermedad de Graves, extensión ATA, preservación nerviosa y urgencias cervicales",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo TSH/TI-RADS/Bethesda, preparación en Graves con Lugol, lobectomía vs. total ATA, nervio laríngeo recurrente y hematoma sofocante",
            "preguntaInicial": "A las cuatro horas de una tiroidectomía total por enfermedad de Graves refractaria, una mujer de 39 años presenta inquietud súbita, voz entrecortada, estridor inspiratorio leve y cuello abombado y tenso: ¿cuál es la secuencia inmediata que salva la vía aérea antes de llevarla a quirófano?",
            "resumen": {
                "intro": "La cirugía tiroidea combina una evaluación diagnóstica altamente algorítmica —donde la TSH, la estratificación ecográfica TI-RADS y la citología Bethesda definen exactamente a quién operar— con una anatomía cervical de milímetros que exige respeto absoluto por los nervios laríngeos y las glándulas paratiroides. En el nivel R2 de Cirugía General debes dominar cuándo basta una lobectomía según las guías ATA, cómo preparar con seguridad a un paciente hipertiroideo para evitar tormenta tiroidea, y cómo actuar en segundos frente al hematoma cervical sofocante y la hipocalcemia posoperatoria.",
                "secciones": [
                    {
                        "titulo": "Abordaje sistemático del nódulo tiroideo: TSH, TI-RADS, Bethesda y pruebas moleculares",
                        "rotulos": [
                            "TSH como primer paso",
                            "Ultrasonido ACR TI-RADS",
                            "Sistema Bethesda I–VI",
                            "Pruebas moleculares III–IV",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b5-svg-tiroides-quirurgica",
                            "Algoritmo quirúrgico tiroideo R2: TSH/TI-RADS/Bethesda, preparación de Graves, extensión ATA y complicaciones críticas.",
                        ),
                        "puntos": [
                            "El estudio de todo nódulo tiroideo palpable o incidental comienza invariablemente con TSH sérica y ultrasonido cervical de alta resolución de tiroides y compartimentos ganglionares. Si la TSH está suprimida, el paso obligado es un gammagrama con yodo-123 o tecnecio-99m para identificar nódulos autónomos hipercaptantes ('calientes'), cuyo riesgo de malignidad es menor al uno por ciento y no deben someterse a biopsia por aspiración con aguja fina (BAAF).",
                            "Cuando la TSH es normal o elevada, el ultrasonido clasifica el nódulo mediante ACR TI-RADS según composición sólida, hipoecogenicidad, forma más alta que ancha, márgenes irregulares y focos ecogénicos puntiformes (microcalcificaciones). Los umbrales para BAAF son >=2.5 cm en TR3, >=1.5 cm en TR4 y >=1.0 cm en TR5, evitando puncionar quistes puros o nódulos espongiformes.",
                            "La citología obtenida por BAAF ecoguiada se clasifica en las seis categorías Bethesda: I no diagnóstica (repetir BAAF), II benigna (seguimiento ecográfico), III atipia de significado indeterminado (riesgo 13–30 %), IV neoplasia folicular (23–34 %), V sospechoso de malignidad (67–83 %) y VI maligno (>97 %).",
                            "En nódulos indeterminados Bethesda III y IV, las pruebas moleculares (clasificadores de expresión génica o paneles mutacionales BRAF V600E, RAS, TERT y fusiones RET/PTC) estratifican con precisión el riesgo de cáncer, evitando lobectomías diagnósticas innecesarias en lesiones benignas y orientando hacia tiroidectomía total cuando aparecen mutaciones agresivas.",
                        ],
                    },
                    {
                        "titulo": "Indicaciones quirúrgicas en bocio multinodular e hipertiroidismo refractario",
                        "rotulos": [
                            "Bocio compresivo",
                            "Extensión intratorácica",
                            "Graves refractario",
                            "Preparación con Lugol",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-tiroides-eje",
                            "Fisiología del eje hipotálamo-hipófisis-tiroides, bloqueo de síntesis hormonal y efecto Wolff-Chaikoff preoperatorio.",
                        ),
                        "puntos": [
                            "En el bocio multinodular eutiroideo la cirugía está indicada ante síntomas compresivos objetivos (disnea posicional, estridor, disfagia o disfonía), desviación o estrechamiento traqueal significativo en tomografía, sospecha citológica o ecográfica de malignidad, crecimiento progresivo o deformidad cervical marcada. La maniobra de Pemberton (plétora facial, ingurgitación yugular y disnea al elevar ambos brazos) evidencia compresión del opérculo torácico.",
                            "El bocio intratorácico o subesternal (>50 % del volumen debajo de la horquilla esternal) requiere tomografía cervical-torácica sin contraste yodado (para no precipitar hipertiroidismo ni interferir con yodo radiactivo si hubiera cáncer) a fin de definir la relación con tráquea y grandes vasos. Más del noventa por ciento logra extraerse con seguridad por vía cervical mediante tracción suave y ligadura temprana de los vasos tiroideos superiores, reservando la esternotomía para tumores del mediastino posterior o invasivos.",
                            "En la enfermedad de Graves la tiroidectomía total casi total constituye el tratamiento definitivo preferido frente a yodo radiactivo cuando existe oftalmopatía moderada a grave, bocio grande compresivo, nódulo sospechoso o maligno coexistente, deseo de embarazo a corto plazo, intolerancia o toxicidad grave por antitiroideos (agranulocitosis/hepatotoxicidad) o hipertiroidismo refractario que requiere control rápido y definitivo.",
                            "Nunca se debe operar electivamente a un paciente en tirotoxicosis franca por riesgo letal de tormenta tiroidea intraoperatoria. La preparación obligatoria incluye alcanzar eutiroidismo con antitiroideos (metimazol o propiltiouracilo), controlar frecuencia cardiaca con betabloqueadores (propranolol) y administrar solución de Lugol o yoduro potásico durante siete a diez días previos en enfermedad de Graves, aprovechando el efecto Wolff-Chaikoff para reducir drásticamente la vascularidad, friabilidad y sangrado glandular.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 34 años con enfermedad de Graves, oftalmopatía activa moderada, bocio de 95 g y fracaso a 18 meses de metimazol, programada para tiroidectomía total. Además de optimizar metimazol y propranolol hasta normalizar T4 libre, ¿qué fármaco preoperatorio añades 7–10 días antes y con qué objetivo quirúrgico?",
                            "respuesta": "Solución de Lugol (yoduro inorgánico) durante 7 a 10 días previos. Mediante el efecto Wolff-Chaikoff inhibe la organificación y liberación hormonal y reduce notablemente la hipervascularidad y friabilidad tiroidea, disminuyendo el sangrado intraoperatorio y el riesgo de tormenta tiroidea.",
                        },
                    },
                    {
                        "titulo": "Extensión quirúrgica según guías ATA y manejo del compartimento central",
                        "rotulos": [
                            "Lobectomía en CDT",
                            "Tiroidectomía total",
                            "Vaciamiento central",
                            "Cirugía de completamiento",
                        ],
                        "puntos": [
                            "Las guías de la Asociación Americana de Tiroides (ATA) y de la AAES avalan la lobectomía tiroidea (hemitiroidectomía con istmectomía) como tratamiento inicial suficiente en carcinoma diferenciado de tiroides (papilar o folicular) de bajo riesgo entre uno y cuatro centímetros, intratiroideo, unifocal, sin invasión extratiroidea macroscópica, sin metástasis ganglionares clínicas ni a distancia, sin antecedente de irradiación cervical y sin indicación prevista de yodo radiactivo adyuvante.",
                            "La tiroidectomía total sigue siendo el procedimiento indicado en tumores mayores de cuatro centímetros, invasión extratiroidea evidente, metástasis ganglionares clínicas (cN1) o a distancia, enfermedad multifocal bilateral, historia de radiación en cabeza y cuello, subtipos histológicos agresivos (células altas, columnar, esclerosante difuso), nódulos contralaterales significativos o cuando se planee terapia adyuvante con yodo-131 y seguimiento estrecho con tiroglobulina.",
                            "El vaciamiento ganglionar del compartimento central (nivel VI, delimitado por el hueso hioides arriba, la horquilla esternal abajo y las arterias carótidas lateralmente) está claramente indicado de forma terapéutica cuando existen ganglios sospechosos confirmados clínica o ecográficamente (cN1a). El vaciamiento central profiláctico no se realiza rutinariamente en tumores T1–T2 cN0 por aumentar el hipoparatiroidismo y lesión recurrencial, reservándose para tumores avanzados T3–T4 o cN1b lateral.",
                            "Cuando se efectúa una lobectomía diagnóstica por Bethesda III o IV y la patología definitiva revela un carcinoma diferenciado de riesgo intermedio o alto (por ejemplo invasión vascular extensa, márgenes positivos o variante agresiva), se indica tiroidectomía de completamiento. Esta reintervención sobre el lóbulo contralateral virgen puede realizarse de forma segura en días posteriores o tras seis a doce semanas sin incrementar morbilidad si se mantiene el campo contralateral intacto.",
                        ],
                    },
                    {
                        "titulo": "Anatomía quirúrgica crítica: nervios laríngeos y preservación paratiroidea",
                        "rotulos": [
                            "Nervio laríngeo recurrente",
                            "Rama externa laríngeo sup",
                            "Triángulo de Jolles",
                            "Glándulas paratiroides",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Exposición cervical reglada, disección capsular meticulosa y protección de nervios laríngeos y paratiroides in situ.",
                        ),
                        "puntos": [
                            "La identificación visual directa del nervio laríngeo recurrente (NLR) en todo su trayecto cercano al ligamento de Berry constituye el estándar de oro indiscutible para prevenir su lesión. El NLR izquierdo rodea el cayado aórtico y asciende verticalmente dentro del surco traqueoesofágico; el derecho rodea la arteria subclavia derecha con trayecto más oblicuo y en menos del uno por ciento es no recurrente (asociado a subclavia derecha aberrante). Su punto de mayor vulnerabilidad es el ingreso laríngeo junto al tubérculo de Zuckerkandl y el ligamento de Berry.",
                            "La rama externa del nervio laríngeo superior (RELS) inerva el músculo cricotiroideo, tensor de las cuerdas vocales; su lesión produce fatiga vocal, incapacidad para alcanzar tonos agudos y pérdida de proyección de la voz (crítica en docentes y cantantes). Para protegerla deben ligarse individualmente las ramas de los vasos tiroideos superiores directamente sobre la cápsula del polo superior en lugar de realizar ligaduras en masa altas cerca del triángulo avascular cricotiroideo de Joll.",
                            "La monitorización nerviosa intraoperatoria (IONM) complementa —mas nunca reemplaza— la identificación visual y resulta especialmente valiosa en reoperaciones, bocios gigantes, cáncer invasivo y para prevenir parálisis bilateral: si se pierde la señal del NLR tras resecar el primer lóbulo en una cirugía bilateral programada, debe considerarse detener el procedimiento y diferir el segundo lado (tiroidectomía en dos tiempos) para evitar traqueostomía por parálisis cordal bilateral.",
                            "Las cuatro glándulas paratiroides (dos superiores posteriores al plano del NLR y dos inferiores anteriores al mismo, habitualmente nutridas por ramas terminales de la arteria tiroidea inferior) se preservan mediante disección capsular estricta ligando las ramas vasculares mediales pegadas a la tiroides. Si una paratiroides queda desvascularizada o se extirpa inadvertidamente, se confirma visualmente (o biopsia mínima), se fragmenta en cubos de un milímetro y se autotrasplanta en un bolsillo del músculo esternocleidomastoideo.",
                        ],
                    },
                    {
                        "titulo": "Urgencias posoperatorias inmediatas: hematoma sofocante y lesión nerviosa",
                        "rotulos": [
                            "Hematoma cervical agudo",
                            "Apertura a pie de cama",
                            "Disfonía unilateral",
                            "Parálisis bilateral",
                        ],
                        "puntos": [
                            "El hematoma cervical expansivo posoperatorio ocurre en aproximadamente el uno por ciento de las tiroidectomías, presentándose en más del ochenta por ciento dentro de las primeras seis a veinticuatro horas. Su peligro mortal no radica en la pérdida sanguínea sino en la compresión venosa y linfática rápida dentro del compartimento cerrado pretraqueal, que desencadena edema laríngeo severo, obstrucción abrupta de la vía aérea y paro hipóxico en cuestión de minutos.",
                            "Los signos tempranos de alerta —inquietud o ansiedad súbita, sensación de opresión cervical, disfagia, cambio de voz, aumento del perímetro cervical, herida abombada o estridor— constituyen una emergencia absoluta. Nunca traslades al paciente a quirófano sin descomprimir ni pierdas tiempo esperando radiografías o saturación baja: abre inmediatamente los puntos cutáneos y las suturas de los músculos pretiroideos a pie de cama para evacuar el coágulo, asegura la vía aérea y traslada entonces a quirófano para hemostasia definitiva.",
                            "La lesión unilateral del NLR causa disfonía, voz soplada y riesgo de microaspiración por parálisis de la cuerda vocal ipsilateral en posición paramediana. La mayoría son neuropraxias transitorias por tracción o calor que recuperan en semanas a seis meses con terapia de voz y evaluación por nasofibrolaringoscopía; si persiste más de seis a doce meses se valoran procedimientos de medialización cordal.",
                            "La parálisis bilateral de nervios laríngeos recurrentes coloca ambas cuerdas vocales adducidas cerca de la línea media, provocando estridor inspiratorio intenso e insuficiencia respiratoria inmediata tras la extubación pese a una voz paradójicamente conservada. Exige reintubación urgente (evitando traumatizar cuerdas), corticoides sistémicos y evaluación multidisciplinaria para traqueostomía o cordotomía posterior si no recupera función.",
                        ],
                        "ejercicio": {
                            "pregunta": "En el posoperatorio de seis horas tras tiroidectomía total, la enfermera reporta taquicardia de 116 lpm, agitación, opresión en cuello y cuello tenso y abombado con saturación todavía en 96 %. ¿Debes observar hasta que desature o llevarlo directo a quirófano con la herida cerrada?",
                            "respuesta": "Ninguna de las dos. La saturación de oxígeno cae tardíamente; ante signos de hematoma cervical a tensión debes abrir de inmediato los planos cutáneo y muscular pretiroideo a pie de cama para descomprimir la vía aérea y luego trasladar a quirófano para hemostasia y cierre.",
                        },
                    },
                    {
                        "titulo": "Hipocalcemia posoperatoria, manejo metabólico y seguimiento seguro",
                        "rotulos": [
                            "Fisiopatología hipocalcemia",
                            "PTH posoperatoria precoz",
                            "Calcio oral e IV",
                            "Levotiroxina y vigilancia",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Cierre estético cervical sin tensión con aproximación selectiva de planos que permite descompresión rápida en urgencia.",
                        ),
                        "puntos": [
                            "La hipocalcemia transitoria por aturdimiento vascular o resección inadvertida de paratiroides es la complicación más frecuente de la tiroidectomía total (veinte a treinta por ciento transitoria; uno a tres por ciento permanente >6–12 meses). Suele manifestarse entre las veinticuatro y cuarenta y ocho horas con parestesias peribucales y acrales, calambres musculares, signos de Chvostek y Trousseau positivos, espasmo carpopedal, laringoespasmo o prolongación del intervalo QT.",
                            "Medir la hormona paratiroidea (PTH) intacta a las cuatro horas del posoperatorio (o en recuperación) predice con altísima sensibilidad el riesgo de hipocalcemia: una PTH normal (>15 pg/mL) permite egreso seguro con suplementación profiláctica breve de carbonato o citrato de calcio, mientras que una PTH baja (<10–15 pg/mL) obliga a iniciar precozmente calcio oral en dosis altas más calcitriol (0.25–0.5 µg cada 12 h) y vigilancia seriada del calcio ionizado o corregido por albúmina.",
                            "La hipocalcemia leve (calcio corregido 7.5–8.4 mg/dL) se trata con calcio elemental oral (1–3 g/día divididos, prefiriendo citrato si usa inhibidores de bomba de protones), calcitriol y reposición de magnesio. La hipocalcemia grave (<7.5 mg/dL) o sintomática (tetania, Trousseau franco, QTc prolongado) exige bolo intravenoso lento de gluconato de calcio al 10 % (1–2 g en 10–20 min con monitoreo cardiaco) seguido de infusión si recurre.",
                            "Tras tiroidectomía total se inicia levotiroxina (1.6 µg/kg/día en ayuno), ajustando la TSH a las 6–8 semanas según enfermedad benigna o riesgo oncológico ATA. Tras lobectomía unilateral más del 70 % permanece eutiroideo sin suplementación.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Referencia rápida R2: Sistema Bethesda y decisiones quirúrgicas en tiroides",
                    "columnas": ["Categoría Bethesda", "Riesgo de malignidad", "Conducta recomendada", "Nota quirúrgica clave"],
                    "filas": [
                        ["I — No diagnóstica", "5–20 %", "Repetir BAAF guiada por US", "No operar sin repetir salvo alta sospecha clínica"],
                        ["II — Benigna", "2–7 %", "Vigilancia ecográfica", "Operar solo por compresión o crecimiento marcado"],
                        ["III — AUS (Atipia indet.)", "13–30 %", "Repetir BAAF o pruebas moleculares", "Evitar lobectomía si panel molecular benigno"],
                        ["IV — Neoplasia folicular", "23–34 %", "Pruebas moleculares o lobectomía", "BAAF no distingue adenoma de carcinoma folicular"],
                        ["V–VI — Sospechoso / Maligno", "67–99 %", "Lobectomía (1–4 cm bajo riesgo) o total", "Mapeo ecográfico ganglionar cervical previo siempre"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar BAAF de un nódulo tiroideo con TSH suprimida sin practicar antes un gammagrama que descarte adenoma tóxico hipercaptante.",
                    "Operar electivamente una enfermedad de Graves en hipertiroidismo activo sin antitiroideos, betabloqueador y solución de Lugol previa por riesgo de tormenta tiroidea.",
                    "Retrasar la apertura a pie de cama de un hematoma cervical expansivo con estridor o cuello tenso esperando desaturación, estudios de imagen o disponibilidad de quirófano.",
                    "Ligar en masa el pedículo vascular tiroideo superior lejos de la cápsula, lesionando la rama externa del nervio laríngeo superior.",
                    "Continuar hacia el segundo lóbulo tiroideo tras pérdida confirmada de señal del NLR en el primer lado sin evaluar diferir la cirugía para prevenir parálisis bilateral.",
                    "Egresar tras tiroidectomía total sin evaluar PTH/calcio posoperatorios ni educar al paciente sobre síntomas precoces de tetania e hipocalcemia.",
                ],
                "perlas": [
                    "La TSH sérica precede siempre a la BAAF: un nódulo caliente en gammagrama casi nunca es maligno y no debe puncionarse.",
                    "En Bethesda III y IV las pruebas moleculares evitan más de la mitad de las lobectomías diagnósticas innecesarias por nódulos benignos.",
                    "En enfermedad de Graves, administrar solución de Lugol durante 7–10 días antes de operar reduce notablemente la vascularidad glandular por efecto Wolff-Chaikoff.",
                    "Las guías ATA permiten lobectomía suficiente en carcinoma diferenciado intratiroideo de 1–4 cm sin ganglios ni factores de alto riesgo.",
                    "La ligadura capsular pegada al polo superior protege la rama externa del nervio laríngeo superior y la disección capsular inferior preserva las paratiroides.",
                    "Ante hematoma cervical posoperatorio con compromiso de vía aérea, abrir suturas cutáneas y musculares a pie de cama precede a cualquier intento de traslado o intubación.",
                ],
            },
            "guion": {
                "entrada": "Entramos al tercer tema del Bloque 5 de Cirugía General R2: patología tiroidea quirúrgica. Recorreremos desde la TSH inicial y la clasificación Bethesda hasta la preparación de la enfermedad de Graves, la anatomía del nervio laríngeo recurrente y el rescate del hematoma cervical sofocante.",
                "puentes": [
                    "Primero estructuremos el estudio del nódulo tiroideo: TSH, ultrasonido TI-RADS, categorías Bethesda y el papel ahorrador de cirugía de las pruebas moleculares.",
                    "Ahora analicemos las indicaciones quirúrgicas en bocio multinodular compresivo o intratorácico y la preparación con solución de Lugol en la enfermedad de Graves.",
                    "En tercer lugar aplicaremos las guías ATA para decidir con criterio entre lobectomía, tiroidectomía total y vaciamiento del compartimento central.",
                    "Pasemos al quirófano para dominar la anatomía crítica: nervio laríngeo recurrente, rama externa del laríngeo superior y autotrasplante paratiroideo.",
                    "A continuación repasaremos las urgencias inmediatas en recuperación: apertura a pie de cama del hematoma sofocante y manejo de lesiones laríngeas.",
                    "Cerraremos con el diagnóstico temprano y tratamiento práctico de la hipocalcemia posoperatoria guiado por PTH precoz y reposición hormonal.",
                ],
                "cierre": "La cirugía tiroidea segura nace de tres hábitos inquebrantables: prepara al hipertiroideo hasta el eutiroidismo con Lugol, identifica siempre el nervio laríngeo recurrente pegado a la cápsula y nunca dudes en abrir un hematoma cervical a tensión a pie de cama.",
            },
            "tarjetas": [
                card("¿Qué estudio debe solicitarse antes de puncionar un nódulo tiroideo cuando la TSH sérica se encuentra suprimida?", "Un gammagrama tiroideo (yodo-123 o Tc-99m): si el nódulo es hipercaptante ('caliente'), el riesgo de cáncer es <1 % y no requiere BAAF."),
                card("¿Cuáles son los umbrales de tamaño ACR TI-RADS para indicar BAAF en nódulos TR3, TR4 y TR5?", "TR3 (levemente sospechoso): >=2.5 cm; TR4 (moderadamente sospechoso): >=1.5 cm; TR5 (altamente sospechoso): >=1.0 cm."),
                card("¿En qué categorías del sistema Bethesda aportan mayor valor clínico las pruebas moleculares tiroideas?", "En Bethesda III (atipia de significado indeterminado) y Bethesda IV (neoplasia folicular), para evitar lobectomías diagnósticas innecesarias o guiar cirugía total."),
                card("¿Qué demuestra la maniobra de Pemberton positiva durante la exploración de un bocio multinodular?", "Compresión del opérculo torácico por bocio subesternal o intratorácico, manifestada por plétora facial, ingurgitación yugular y disnea al elevar los brazos."),
                card("¿Qué beneficios aporta la solución de Lugol administrada 7 a 10 días antes de tiroidectomía en la enfermedad de Graves?", "Induce el efecto Wolff-Chaikoff reduciendo la síntesis/liberación hormonal y disminuye notablemente la vascularidad y friabilidad tiroidea, reduciendo sangrado y tormenta tiroidea."),
                card("¿En qué escenario de carcinoma diferenciado de tiroides avalan las guías ATA realizar lobectomía tiroidea en lugar de tiroidectomía total?", "Tumor intratiroideo unifocal de 1 a 4 cm, sin extensión extratiroidea, sin ganglios clínicos (cN0), sin metástasis ni radiación cervical previa ni plan de yodo-131."),
                card("¿Cuál es la indicación clara de vaciamiento ganglionar del compartimento central (nivel VI) en cáncer diferenciado de tiroides?", "Presencia de adenopatías centrales clínicamente sospechosas o confirmadas (cN1a), o en forma profiláctica selectiva en tumores avanzados T3–T4 o cN1b lateral."),
                card("¿Cuál es el punto anatómico de mayor riesgo de lesión del nervio laríngeo recurrente durante la tiroidectomía?", "Su ingreso a la laringe en estrecha relación con el ligamento suspensorio de Berry y el tubérculo de Zuckerkandl."),
                card("¿Cómo se previene la lesión de la rama externa del nervio laríngeo superior al movilizar el polo tiroideo superior?", "Ligando individualmente las ramas vasculares tiroideas superiores directamente sobre la cápsula glandular y evitando ligaduras en masa altas en el espacio cricotiroideo."),
                card("¿Qué debe hacerse si una glándula paratiroides queda desvascularizada o se reseca inadvertidamente durante una tiroidectomía?", "Confirmar el tejido, fragmentarlo en pequeños cubos de ~1 mm y autotrasplantarlo de inmediato en un bolsillo del músculo esternocleidomastoideo."),
                card("¿Cuál es la primera maniobra salvadora ante un hematoma cervical posoperatorio a tensión con estridor e inquietud súbita?", "Abrir inmediatamente las suturas cutáneas y de los músculos pretiroideos a pie de cama para descomprimir la vía aérea antes de intubar o trasladar a quirófano."),
                card("¿Cómo orienta la medición de PTH intacta a las 4 horas posoperatorias el manejo de la hipocalcemia tras tiroidectomía total?", "Una PTH normal (>15 pg/mL) predice bajo riesgo de hipocalcemia grave; una PTH baja (<10–15 pg/mL) indica iniciar de forma precoz calcio oral en dosis altas más calcitriol."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 48 años consulta por un nódulo tiroideo palpable de 2.4 cm. Los laboratorios muestran TSH de 0.04 mUI/L (suprimida) y T4 libre en el límite superior normal. ¿Cuál es el siguiente estudio indicado?",
                    [
                        "Biopsia por aspiración con aguja fina (BAAF) inmediata sin otros estudios",
                        "Gammagrama tiroideo con yodo-123 o Tc-99m para evaluar autonomía funcional del nódulo",
                        "Tiroidectomía total directa por riesgo alto de carcinoma anaplásico",
                        "Tomografía de cuello con contraste yodado intravenoso urgente",
                    ],
                    1,
                    "Ante TSH suprimida siempre debe realizarse gammagrama antes de puncionar: un nódulo autónomo hipercaptante es casi siempre benigno y no requiere BAAF.",
                ),
                preg(
                    "Un varón de 42 años presenta un nódulo tiroideo sólido hipoecoico de 1.8 cm con TSH normal. La BAAF guiada por ultrasonido se reporta como Bethesda III (atipia de significado indeterminado). ¿Cuál es el manejo más apropiado en la actualidad?",
                    [
                        "Tiroidectomía total con vaciamiento central bilateral inmediata",
                        "Yodo radiactivo ablativo sin confirmación quirúrgica",
                        "Repetir BAAF o solicitar pruebas moleculares tiroideas para estratificar riesgo de malignidad antes de decidir cirugía",
                        "Alta definitiva sin seguimiento porque Bethesda III equivale a lesión benigna",
                    ],
                    2,
                    "En Bethesda III (riesgo de cáncer ~13–30 %), repetir la BAAF o aplicar un panel molecular permite evitar lobectomías innecesarias en lesiones benignas.",
                ),
                preg(
                    "Mujer de 36 años con enfermedad de Graves refractaria, oftalmopatía moderada activa y bocio difuso de 85 g programada para tiroidectomía total. ¿Cuál es la preparación preoperatoria correcta?",
                    [
                        "Operar de inmediato sin fármacos para resolver rápido el hipertiroidismo",
                        "Administrar levotiroxina en dosis altas por dos semanas antes de la intervención",
                        "Indicar únicamente yodo radiactivo dos días antes de entrar a quirófano",
                        "Alcanzar eutiroidismo con antitiroideos + betabloqueador y añadir solución de Lugol durante 7–10 días previos",
                    ],
                    3,
                    "La preparación con antitiroideos, propranolol y solución de Lugol (efecto Wolff-Chaikoff) previene la tormenta tiroidea y reduce drásticamente el sangrado por hipervascularidad.",
                ),
                preg(
                    "Mujer de 45 años con carcinoma papilar de tiroides confirmado (Bethesda VI) de 2.1 cm en el lóbulo derecho, intratiroideo, unifocal, sin invasión extratiroidea, sin adenopatías cervicales en mapeo ecográfico y sin antecedente de irradiación. Según las guías ATA, ¿cuál es una opción quirúrgica inicial adecuada?",
                    [
                        "Lobectomía tiroidea derecha con istmectomía (hemitiroidectomía) sin vaciamiento central profiláctico",
                        "Tiroidectomía total con vaciamiento cervical central y lateral bilateral obligatorio",
                        "Enucleación simple del nódulo preservando todo el resto del lóbulo derecho",
                        "Observación sin cirugía por medir más de 2 cm",
                    ],
                    0,
                    "Las guías ATA avalan la lobectomía como tratamiento suficiente en carcinomas diferenciados de bajo riesgo entre 1 y 4 cm sin extensión extratiroidea ni ganglios clínicos.",
                ),
                preg(
                    "Tras una tiroidectomía total sin incidentes aparentes, una cantante profesional refiere fatiga vocal progresiva e incapacidad para emitir notas agudas, aunque su voz conversacional es clara y ambas cuerdas vocales abducen normalmente. ¿Qué nervio se lesionó con mayor probabilidad?",
                    [
                        "Nervio laríngeo recurrente derecho",
                        "Rama externa del nervio laríngeo superior",
                        "Nervio hipogloso ipsilateral",
                        "Asa cervical del plexo cervical",
                    ],
                    1,
                    "La rama externa del nervio laríngeo superior inerva el músculo cricotiroideo (tensor de las cuerdas vocales); su lesión impide alcanzar tonos agudos y genera fatiga vocal.",
                ),
                preg(
                    "Durante una tiroidectomía total por bocio multinodular bilateral, tras completar la lobectomía derecha se registra pérdida completa y confirmada de la señal del nervio laríngeo recurrente derecho en la monitorización intraoperatoria. ¿Cuál es la decisión quirúrgica más segura?",
                    [
                        "Continuar rápidamente con el lóbulo izquierdo sin modificar el plan",
                        "Realizar traqueostomía profiláctica inmediata y completar la resección izquierda",
                        "Detener la operación tras verificar la lesión y diferir la resección del lóbulo contralateral (cirugía en dos tiempos) para evitar parálisis bilateral",
                        "Administrar solución de Lugol intravenosa y seccionar el nervio derecho",
                    ],
                    2,
                    "Detener el procedimiento tras pérdida confirmada de señal del primer NLR evita el riesgo catastrófico de parálisis cordal bilateral y obstrucción laríngea al extubar.",
                ),
                preg(
                    "Tres horas después de una tiroidectomía total, el paciente desarrolla agitación, sensación de ahogo, estridor inspiratorio creciente y abombamiento firme de la herida cervical. ¿Cuál es la primera acción inmediata?",
                    [
                        "Solicitar una tomografía de cuello urgente para medir el volumen del hematoma",
                        "Administrar dexametasona IV y observar la oximetría durante 30 minutos",
                        "Intentar intubación con la herida cerrada sin descomprimir el cuello",
                        "Abrir de inmediato las suturas cutáneas y musculares pretiroideas a pie de cama para evacuar el hematoma y liberar la vía aérea",
                    ],
                    3,
                    "El hematoma cervical sofocante comprime el retorno venoso causando edema laríngeo rápido; abrir la herida a pie de cama descomprime la tráquea y salva la vida antes de intubar y regresar a quirófano.",
                ),
                preg(
                    "Treinta horas después de una tiroidectomía total con vaciamiento central, un paciente presenta parestesias peribucales intensas, espasmo carpopedal espontáneo, calcio sérico corregido de 6.9 mg/dL y prolongación del intervalo QTc. ¿Cuál es el manejo inmediato de elección?",
                    [
                        "Gluconato de calcio al 10 % intravenoso lento bajo monitoreo cardiaco, seguido de calcio oral, calcitriol y corrección de magnesio",
                        "Carbonato de calcio oral en dosis única y egreso a domicilio",
                        "Furosemida intravenosa para estimular la reabsorción ósea de calcio",
                        "Levotiroxina en bolo intravenoso inmediato",
                    ],
                    0,
                    "La hipocalcemia sintomática grave (<7.5 mg/dL con tetania o QTc prolongado) exige gluconato de calcio IV lento monitorizado más inicio paralelo de calcio oral, calcitriol y control de magnesio.",
                ),
            ],
            "caso": {
                "titulo": "Guardia quirúrgica R2: tiroidectomía en Graves y emergencia cervical en piso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 38 años con enfermedad de Graves de dos años, oftalmopatía moderada activa y bocio compresivo de 90 g, candidata a tiroidectomía total tras recaída con antitiroideos. Actualmente está eutiroidea con metimazol y propranolol. ¿Qué indicación preoperatoria específica agregas 7 a 10 días antes de la cirugía?",
                        "opciones": [
                            {"t": "Suspender propranolol y metimazol diez días antes para evitar hipotiroidismo posoperatorio", "ok": False, "ir": "n1", "fb": "Muy peligroso: suspender el bloqueo antitiroideo y beta precipita una tormenta tiroidea intraoperatoria."},
                            {"t": "Mantener eutiroidismo con metimazol y propranolol y agregar solución de Lugol oral durante 7–10 días para disminuir la vascularidad tiroidea", "ok": True, "ir": "n2", "fb": "Correcto: el efecto Wolff-Chaikoff reduce notablemente el sangrado y la friabilidad en el Graves."},
                            {"t": "Administrar una dosis ablativa de yodo-131 cinco días antes de quirófano", "ok": False, "ir": "n1", "fb": "Contraindicado: el yodo-131 empeora la oftalmopatía de Graves y desencadena tiroiditis aguda con tormenta tiroidea."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la tiroidectomía total identificas y preservas ambos nervios laríngeos recurrentes; sin embargo, al liberar el polo inferior izquierdo notas que la paratiroides inferior izquierda quedó oscura, isquémica y separada de su pedículo vascular. ¿Cuál es la conducta intraoperatoria correcta?",
                        "opciones": [
                            {"t": "Descartar la glándula en la pieza quirúrgica porque quedan otras tres paratiroides", "ok": False, "ir": "n2", "fb": "Subóptimo: perder una paratiroides viable aumenta significativamente el riesgo de hipoparatiroidismo permanente."},
                            {"t": "Confirmar visualmente el tejido paratiroideo, fragmentarlo en cubos de 1 mm y autotrasplantarlo en un bolsillo del músculo esternocleidomastoideo", "ok": True, "ir": "n3", "fb": "Excelente técnica endocrina: el autotrasplante inmediato recupera función hormonal en semanas."},
                            {"t": "Suturar la glándula desvascularizada sobre la tráquea sin fragmentarla", "ok": False, "ir": "n2", "fb": "Incorrecto: una glándula entera sobre cartílago traqueal no logra neovascularización y se necrosa."},
                        ],
                    },
                    "n3": {
                        "texto": "Cuatro horas después del procedimiento en sala de recuperación, te llaman de urgencia: la paciente está agitada, refiere dificultad para tragar y opresión cervical, tiene estridor inspiratorio leve y el cuello se encuentra abombado, tenso y con hematoma bajo la incisión. ¿Qué haces en este instante?",
                        "opciones": [
                            {"t": "Solicitar un ultrasonido cervical urgente para cuantificar el volumen del hematoma antes de abrir", "ok": False, "ir": "n3", "fb": "Error potencialmente fatal: jamás retrases la descompresión por estudios de imagen ante signos de vía aérea comprometida."},
                            {"t": "Abrir inmediatamente las suturas cutáneas y los planos musculares pretiroideos a pie de cama para evacuar el coágulo y descomprimir la tráquea, asegurar la vía aérea y llevar a quirófano para hemostasia", "ok": True, "ir": "fin", "fb": "Maniobra salvadora ejecutada a tiempo: liberaste la presión venosa pretraqueal antes del paro hipóxico."},
                            {"t": "Colocar mascarilla con oxígeno de alto flujo y trasladar a quirófano manteniendo cerrada la herida", "ok": False, "ir": "n3", "fb": "Peligroso: el edema laríngeo progresa en minutos y puede impedir la intubación al llegar al quirófano."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Dominaste la preparación con solución de Lugol en Graves, el autotrasplante paratiroideo intraoperatorio y la descompresión a pie de cama del hematoma cervical sofocante.",
                    },
                },
            },
            "guias": [
                {"nombre": "ATA Management Guidelines for Adult Patients with Thyroid Nodules and Differentiated Thyroid Cancer (Haugen BR et al., Thyroid)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26462967/"},
                {"nombre": "ATA Guidelines for Diagnosis and Management of Hyperthyroidism and Other Causes of Thyrotoxicosis (Ross DS et al., Thyroid)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27521067/"},
                {"nombre": "AAES Guidelines for the Definitive Surgical Management of Thyroid Disease in Adults (Patel KN et al., Ann Surg)", "anio": 2020, "url": "https://doi.org/10.1097/SLA.0000000000003580"},
                {"nombre": "ACR TI-RADS — American College of Radiology Thyroid Imaging Reporting and Data System", "anio": 2023, "url": "https://www.acr.org/Clinical-Resources/Reporting-and-Data-Systems/TI-RADS"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b5-hiperparatiroidismo",
            "numero": 4,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Hiperparatiroidismo primario y secundario",
            "subtitulo": "Diagnóstico bioquímico, criterios del 5.º Taller Internacional, localización preoperatoria, criterio de Miami (PTHio), ERC y hueso hambriento",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Diagnóstico bioquímico y exclusión de HHF, 5.º Taller Internacional, Sestamibi/TC-4D, criterio de Miami PTHio, HPT renal y hueso hambriento",
            "preguntaInicial": "Un varón asintomático de 47 años presenta calcio sérico corregido de 11.4 mg/dL, PTH intacta de 118 pg/mL y relación de depuración calcio/creatinina urinaria de 0.024, pero su ultrasonido cervical y gammagrama Sestamibi resultan negativos: ¿sigue teniendo indicación quirúrgica y qué abordaje operatorio debes planear?",
            "resumen": {
                "intro": "El hiperparatiroidismo constituye una de las afecciones quirúrgicas más gratificantes de la cirugía endocrina cuando el cirujano respeta una regla de oro inquebrantable: el diagnóstico siempre es bioquímico y los estudios de imagen solo sirven para planear la operación. En el nivel R2 debes excluir diagnósticos diferenciales no quirúrgicos como la hipercalcemia hipocalciúrica familiar, aplicar los criterios actualizados del Quinto Taller Internacional, interpretar correctamente la caída de PTH intraoperatoria mediante el criterio de Miami y distinguir el manejo del hiperparatiroidismo renal junto con la prevención del síndrome de hueso hambriento.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología y diagnóstico bioquímico del hiperparatiroidismo primario",
                        "rotulos": [
                            "Etiología paratiroidea",
                            "Perfil bioquímico clásico",
                            "Exclusión de HHF (CCCR)",
                            "Deficiencia de vitamina D",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b5-svg-hiperparatiroidismo",
                            "Flujo integral del hiperparatiroidismo primario, secundario y terciario: diagnóstico, criterios quirúrgicos, PTHio y hueso hambriento.",
                        ),
                        "puntos": [
                            "El hiperparatiroidismo primario (HPTP) resulta de la secreción autónoma de hormona paratiroidea que induce resorción ósea osteoclástica, reabsorción tubular renal de calcio con fosfaturia y mayor síntesis renal de calcitriol (aumentando la absorción intestinal de calcio). Aproximadamente el ochenta a ochenta y cinco por ciento obedece a un adenoma único solitario, el diez a quince por ciento a hiperplasia multiglandular, el dos a cinco por ciento a adenomas dobles y menos del uno por ciento a carcinoma paratiroideo.",
                            "El diagnóstico es estrictamente bioquímico: hipercalcemia (calcio total corregido por albúmina o calcio ionizado elevado en al menos dos determinaciones) acompañada de PTH intacta francamente elevada o inapropiadamente normal (es decir, no suprimida pese al calcio alto), usualmente junto con fósforo sérico normal-bajo o disminuido. Esta combinación lo distingue de la hipercalcemia de malignidad (mediada por PTHrP o metástasis líticas), donde la PTH intacta está profundamente suprimida.",
                            "Antes de indicar paratiroidectomía es obligatorio medir la excreción urinaria de calcio en veinticuatro horas y calcular la relación de depuración calcio/creatinina (CCCR = [Ca urinario × Cr sérica] / [Ca sérico × Cr urinaria]) para descartar hipercalcemia hipocalciúrica familiar (HHF), un trastorno autosómico dominante del receptor sensor de calcio. Una CCCR mayor de 0.02 (y habitualmente >0.01) apoya HPTP; una CCCR menor de 0.01 obliga a estudio genético CASR y contraindica cirugía porque la paratiroidectomía no cura la HHF.",
                            "Asimismo deben suspenderse o evaluarse fármacos que elevan el calcio y la PTH como tiazidas y litio, y cuantificar 25-hidroxivitamina D sérica. La deficiencia concomitante de vitamina D (muy común en HPTP) enmascara la magnitud de la hipercalcemia, eleva aún más la PTH y dispara el riesgo de hipocalcemia posoperatoria severa; las guías AAES recomiendan reponer suavemente vitamina D preoperatoria sin desencadenar crisis hipercalcémica.",
                        ],
                    },
                    {
                        "titulo": "Indicaciones quirúrgicas y criterios del 5.º Taller Internacional (2022)",
                        "rotulos": [
                            "Enfermedad sintomática",
                            "Criterios bioquímicos/edad",
                            "Criterios óseos y renales",
                            "Contraindicación de biopsia",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-suprarrenal-calcio",
                            "Regulación hormonal del metabolismo calcio-fósforo, eje PTH-vitamina D y repercusión renal y esquelética.",
                        ),
                        "puntos": [
                            "La paratiroidectomía es el único tratamiento definitivo y curativo del hiperparatiroidismo primario, logrando tasas de curación superiores al noventa y cinco por ciento en manos experimentadas. Todo paciente con enfermedad sintomática —nefrolitiasis, nefrocalcinosis, fracturas por fragilidad, osteítis fibrosa quística, pancreatitis hipercalcémica, crisis hipercalcémica o debilidad neuromuscular proximal clara— tiene indicación absoluta de cirugía salvo contraindicación anestésica insalvable.",
                            "En pacientes aparentemente asintomáticos, el Quinto Taller Internacional sobre HPTP (Bilezikian et al., 2022) establece cinco grupos de criterios quirúrgicos claros: primero, calcio sérico mayor de 1.0 mg/dL por encima del límite superior normal de laboratorio; segundo, edad menor de cincuenta años al diagnóstico (por mayor riesgo acumulado de progresión ósea y renal a lo largo de la vida).",
                            "Los criterios óseos y renales del Quinto Taller incluyen: osteoporosis en densitometría DEXA de tres sitios —incluyendo obligatoriamente el tercio distal del radio, hueso cortical muy sensible a la PTH— con T-score menor o igual a −2.5 (o fractura vertebral silenciosa en imagen); tasa de filtración glomerular menor de 60 mL/min/1.73 m²; hipercalciuria significativa (>250 mg/24 h en mujeres o >300 mg/24 h en hombres) o presencia de litiasis/nefrocalcinosis oculta en imagen renal.",
                            "Las guías AAES recuerdan dos principios quirúrgicos clave: los pacientes que no cumplen criterios estrictos pero desean cirugía o en quienes el seguimiento médico resulta inviable siguen siendo candidatos legítimos si el riesgo operatorio es bajo, y nunca debe realizarse biopsia por punción con aguja fina de un presunto adenoma paratiroideo porque provoca hemorragia, fibrosis que dificulta la cirugía y riesgo de siembra paratiroidea (paratiromatosis) o diseminación en caso de carcinoma.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 58 años asintomática con HPTP bioquímicamente confirmado: calcio sérico de 10.9 mg/dL (límite normal 10.2), TFG de 74 mL/min, sin litiasis renal, calcio urinario de 210 mg/24 h, pero DEXA muestra T-score de −2.7 en el tercio distal del radio izquierdo (cadera −1.6, columna −1.4). ¿Cumple criterio quirúrgico del 5.º Taller Internacional?",
                            "respuesta": "Sí. Un T-score <=−2.5 en cualquiera de los tres sitios (incluyendo el tercio distal del radio, hueso cortical preferentemente afectado por la PTH) constituye criterio formal de paratiroidectomía incluso con calcio <1 mg/dL sobre el límite.",
                        },
                    },
                    {
                        "titulo": "Localización preoperatoria: ultrasonido, Tc-99m Sestamibi y TC-4D",
                        "rotulos": [
                            "Regla de planeación",
                            "Ultrasonido cervical",
                            "Gammagrama Sestamibi",
                            "TC-4D y estudios negativos",
                        ],
                        "puntos": [
                            "Los estudios de localización paratiroidea jamás confirman ni descartan el diagnóstico de hiperparatiroidismo primario ni deciden si el paciente debe operarse; su único propósito es localizar un posible adenoma único para planear un abordaje mínimamente invasivo dirigido en lugar de una exploración cervical bilateral de las cuatro glándulas.",
                            "La combinación inicial estándar consiste en ultrasonido cervical de alta resolución realizado por un operador experimentado —económico, sin radiación, que además evalúa patología tiroidea concomitante— junto con gammagrama de doble fase con tecnecio-99m Sestamibi (idealmente SPECT/TC). El Sestamibi se acumula en células oxifílicas ricas en mitocondrias y se lava más lento del adenoma paratiroideo que del parénquima tiroideo normal.",
                            "Cuando el ultrasonido y el Sestamibi resultan discordantes, negativos o en reoperaciones por HPTP persistente o recurrente, la tomografía computarizada en cuatro dimensiones (TC-4D: fase simple, arterial precoz y venosa tardía) ofrece la mayor sensibilidad anatómica al mostrar el patrón característico de adenoma hipodenso sin contraste, realce arterial intenso y lavado venoso rápido, además de mapear ectopias mediastínicas o retroesofágicas.",
                            "Un error frecuente en consulta es rechazar la cirugía cuando el ultrasonido y el Sestamibi son negativos. La sensibilidad de la imagen desciende notablemente en hiperplasia multiglandular y adenomas pequeños o dobles; un paciente con diagnóstico bioquímico sólido e imagen negativa sigue siendo candidato quirúrgico pleno, simplemente planeando una exploración cervical bilateral sistemática de cuatro glándulas.",
                        ],
                    },
                    {
                        "titulo": "Paratiroidectomía dirigida, criterio de Miami (PTHio) y exploración bilateral",
                        "rotulos": [
                            "Paratiroidectomía dirigida",
                            "Criterio de Miami PTHio",
                            "Exploración de 4 glándulas",
                            "Ectopias embriológicas",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Abordaje cervical focalizado frente a exploración bilateral sistemática respetando el plano del nervio laríngeo recurrente.",
                        ),
                        "puntos": [
                            "Cuando dos modalidades de imagen concuerdan en un adenoma único (o existe localización clara sin sospecha de enfermedad hereditaria como MEN1 o MEN2A), la paratiroidectomía mínimamente invasiva dirigida logra curación equivalente a la exploración bilateral con incisión menor, menos tiempo operatorio, menor hipocalcemia transitoria y mínima disección del lado contralateral.",
                            "La seguridad curativa de la cirugía dirigida se sustenta en el monitoreo intraoperatorio de hormona paratiroidea (PTHio), aprovechando su semivida plasmática ultracorta de tres a cinco minutos. El criterio de Miami define curación bioquímica intraoperatoria cuando la PTH desciende al menos un cincuenta por ciento a los diez minutos tras extirpar el adenoma respecto al valor basal más alto (preincisión o preescisión).",
                            "Si la PTH no desciende >=50 % a los diez minutos (o desciende pero permanece francamente elevada según criterios estrictos cuando se sospecha enfermedad multiglandular), el cirujano debe convertir inmediatamente a exploración cervical bilateral para inspeccionar sistemáticamente las cuatro glándulas y descartar un segundo adenoma oculto o hiperplasia de las cuatro glándulas. En sospecha de síndrome MEN1, exposición a litio o imagen negativa se indica exploración bilateral desde el inicio.",
                            "Dominar la embriología resuelve los adenomas difíciles: las paratiroides superiores derivan de la cuarta bolsa faríngea con migración corta, ubicándose siempre posteriores al plano del nervio laríngeo recurrente (en el surco traqueoesofágico o retroesofágicas); las inferiores derivan de la tercera bolsa junto al timo, ubicándose anteriores al NLR con trayecto largo que explica sus ectopias frecuentes en el ligamento tirotímico, el timo mediastínico anterior o intratiroideas.",
                        ],
                    },
                    {
                        "titulo": "Hiperparatiroidismo secundario y terciario en enfermedad renal crónica",
                        "rotulos": [
                            "Fisiopatología HPT renal",
                            "Secundario vs. terciario",
                            "Subtotal 3.5 vs. total+AT",
                            "Timectomía cervical",
                        ],
                        "puntos": [
                            "En la enfermedad renal crónica (ERC) avanzada, la retención de fósforo, la reducción de la síntesis renal de calcitriol (1,25-dihidroxivitamina D) y la hipocalcemia crónica estimulan de manera sostenida a las cuatro glándulas paratiroides produciendo hiperplasia difusa policlonal e hiperparatiroidismo secundario (calcio sérico normal o bajo con PTH muy elevada, frecuentemente >800 pg/mL).",
                            "Cuando la estimulación prolongada induce autonomía nodular monoclonal —particularmente evidente tras un trasplante renal exitoso donde persiste hipercalcemia franca junto con PTH elevada— hablamos de hiperparatiroidismo terciario. Las indicaciones quirúrgicas en HPT renal refractario a terapia médica (quelantes de fósforo, análogos de vitamina D y calcimiméticos como cinacalcet) incluyen PTH persistentemente >800 pg/mL con hipercalcemia/hiperfosfatemia refractarias, dolor óseo incapacitante, fracturas, prurito intratable o calcifilaxis.",
                            "Porque las cuatro glándulas son patológicas, existen dos técnicas quirúrgicas estándar en HPT secundario/terciario: la paratiroidectomía subtotal (resecar tres glándulas y media dejando un remanente viable bien vascularizado de aproximadamente 40–50 mg marcado con un clip metálico no absorbible) o la paratiroidectomía total con autotrasplante inmediato de fragmentos paratiroideos en el músculo braquiorradial del antebrazo no dominante (o sin fístula arteriovenosa), facilitando futuras reintervenciones bajo anestesia local si recurre.",
                            "En ambos abordajes es fundamental realizar timectomía transcervical bilateral de los cuernos tímicos superiores, ya que hasta un quince a veinte por ciento de los pacientes presentan una quinta glándula paratiroides supernumeraria o ectópica intratímica responsable de enfermedad persistente o recurrente difícil de controlar en diálisis.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 51 años en hemodiálisis desde hace ocho años con hiperparatiroidismo secundario refractario a cinacalcet (PTH 1,450 pg/mL, dolor óseo severo, calcificaciones vasculares y fosfatasa alcalina muy elevada). ¿Basta resecar únicamente la glándula más grande localizada en ultrasonido?",
                            "respuesta": "No. En el hiperparatiroidismo secundario por ERC existe hiperplasia de las cuatro glándulas (y frecuente tejido supernumerario tímico); debe realizarse exploración cervical bilateral con paratiroidectomía subtotal (3.5 glándulas) o total con autotrasplante en el antebrazo sin fístula arteriovenosa, asociada a timectomía cervical.",
                        },
                    },
                    {
                        "titulo": "Síndrome de hueso hambriento y manejo posoperatorio especializado",
                        "rotulos": [
                            "Mecanismo hueso hambriento",
                            "Factores de riesgo alto",
                            "Distinción metabólica",
                            "Reposición agresiva",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Vigilancia electrolítica estrecha posoperatoria de calcio, fósforo y magnesio para prevenir tetania y arritmias.",
                        ),
                        "puntos": [
                            "El síndrome de hueso hambriento consiste en una hipocalcemia profunda (<8.0–8.5 mg/dL) y prolongada (más de cuatro días y a veces semanas) causada por la captación ávida y abrupta de calcio, fósforo y magnesio por el hueso desmineralizado en el momento en que cae súbitamente la PTH tras la paratiroidectomía, cesando la resorción osteoclástica mientras continúa intensamente la formación ósea osteoblástica.",
                            "Sus principales factores predictores preoperatorios son hiperparatiroidismo secundario o terciario renal grave, HPTP severo con enfermedad ósea radiológica (osteítis fibrosa quística), niveles preoperatorios muy elevados de PTH (>1,000 pg/mL), fosfatasa alcalina alta (marcador de recambio óseo acelerado), edad avanzada, déficit grave de vitamina D y adenomas paratiroideos de gran volumen.",
                            "La clave diagnóstica bioquímica para diferenciar el síndrome de hueso hambriento del hipoparatiroidismo posoperatorio clásico es el comportamiento del fósforo sérico: en el hipoparatiroidismo por falta de PTH el calcio cae pero el fósforo se eleva (hiperfosfatemia), mientras que en el síndrome de hueso hambriento el hueso absorbe todos los minerales simultáneamente causando hipocalcemia severa junto con hipofosfatemia e hipomagnesemia.",
                            "La prevención inicia precirugía reponiendo vitamina D y administrando calcitriol profiláctico unos días antes en pacientes renales de alto riesgo. En el posoperatorio exige monitorización de calcio, fósforo y magnesio cada seis a ocho horas, infusión intravenosa continua de gluconato de calcio si hay síntomas o calcio <7.5 mg/dL, dosis altas de calcio oral y calcitriol (hasta 2–4 µg/día), reposición de magnesio para restaurar la sensibilidad tisular y cautela al reponer fósforo salvo hipofosfatemia grave (<1.0 mg/dL) para no precipitar más hipocalcemia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa R2: Trastornos del eje paratiroideo y estrategia quirúrgica",
                    "columnas": ["Entidad", "Bioquímica clave", "Indicación / Exclusión", "Técnica quirúrgica estándar"],
                    "filas": [
                        ["HPTP por adenoma único", "Ca alto, PTH alta/normal, CCCR >0.01", "Sintomáticos o criterios 5.º Taller (2022)", "Paratiroidectomía dirigida + PTHio (Miami >=50 %)"],
                        ["HHF (receptor CASR)", "Ca alto, PTH normal/alta, CCCR <0.01", "NO quirúrgica (estudio genético)", "Contraindicada la paratiroidectomía"],
                        ["HPTP imagen negativa / MEN1", "Ca alto, PTH alta/normal", "Imagen negativa NO excluye cirugía", "Exploración bilateral de 4 glándulas (subtotal en MEN1)"],
                        ["HPT secundario / terciario ERC", "PTH >800, Ca bajo-normal (2.º) o alto (3.º)", "Refractario a cinacalcet/médico o calcifilaxis", "Subtotal 3.5 o total + autotrasplante en antebrazo + timectomía"],
                    ],
                },
                "banderas_rojas": [
                    "Utilizar un ultrasonido o gammagrama Sestamibi negativo para descartar hiperparatiroidismo primario o negar cirugía a un paciente bioquímicamente confirmado.",
                    "Operar un paciente con hipercalcemia y PTH elevada sin calcular antes la relación calcio/creatinina urinaria (CCCR), arriesgándose a operar una hipercalcemia hipocalciúrica familiar.",
                    "Realizar punción-biopsia con aguja fina (BAAF) de un supuesto adenoma paratiroideo, generando fibrosis densa, hemorragia o paratiromatosis.",
                    "Dar por terminada una paratiroidectomía dirigida sin caída >=50 % de la PTH intraoperatoria a los 10 minutos (falla del criterio de Miami), dejando enfermedad multiglandular no tratada.",
                    "Confundir el síndrome de hueso hambriento (hipocalcemia + hipofosfatemia + hipomagnesemia) con hipoparatiroidismo simple y subestimar las enormes necesidades de calcio IV y calcitriol.",
                ],
                "perlas": [
                    "El hiperparatiroidismo primario se diagnostica en el laboratorio (hipercalcemia con PTH elevada o inapropiadamente normal); la imagen solo sirve para localizar y planear la cirugía.",
                    "Una relación depuración calcio/creatinina urinaria (CCCR) <0.01 orienta a hipercalcemia hipocalciúrica familiar, enfermedad genética que no debe operarse.",
                    "El 5.º Taller Internacional indica cirugía en HPTP asintomático con calcio >1 mg/dL sobre el límite, TFG <60, T-score <=-2.5 (incluido tercio distal del radio), litiasis/hipercalciuria o edad <50 años.",
                    "El criterio de Miami confirma curación intraoperatoria si la PTH cae >=50 % a los 10 minutos postescisión; si no cae, convierte a exploración bilateral de 4 glándulas.",
                    "Las paratiroides superiores se ubican posteriores al plano del nervio laríngeo recurrente y las inferiores anteriores a este, descendiendo a menudo hasta el timo.",
                    "A diferencia del hipoparatiroidismo clásico (fósforo alto), el síndrome de hueso hambriento cursa con hipocalcemia severa acompañada de hipofosfatemia e hipomagnesemia.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al cuarto tema del Bloque 5 de Cirugía General R2: hiperparatiroidismo primario y secundario. Revisaremos el diagnóstico bioquímico preciso, los criterios quirúrgicos del Quinto Taller Internacional, el uso correcto de la localización y el criterio de Miami, así como el manejo del paciente renal y del hueso hambriento.",
                "puentes": [
                    "Primero aseguraremos las bases fisiopatológicas y bioquímicas del hiperparatiroidismo primario y cómo excluir la hipercalcemia hipocalciúrica familiar.",
                    "En segundo lugar aplicaremos los criterios del Quinto Taller Internacional para decidir qué pacientes asintomáticos deben operarse.",
                    "Ahora precisaremos el papel real del ultrasonido, el gammagrama Sestamibi y la TC-4D: planear la cirugía sin descartar jamás el diagnóstico.",
                    "Pasemos al quirófano para contrastar la paratiroidectomía dirigida guiada por el criterio de Miami frente a la exploración bilateral de cuatro glándulas.",
                    "Después abordaremos el hiperparatiroidismo secundario y terciario de la enfermedad renal crónica, eligiendo entre técnica subtotal o total con autotrasplante.",
                    "Cerraremos reconociendo y tratando de manera agresiva el síndrome de hueso hambriento para evitar hipocalcemia letal en el posoperatorio.",
                ],
                "cierre": "En cirugía paratiroidea cuatro certezas guían tu criterio: diagnostica en el laboratorio, excluye siempre la HHF, exige una caída de PTH mayor al cincuenta por ciento en el criterio de Miami y vigila fósforo y calcio tras operar enfermedad ósea severa.",
            },
            "tarjetas": [
                card("¿Qué perfil bioquímico define el diagnóstico de hiperparatiroidismo primario frente a la hipercalcemia de malignidad?", "Hipercalcemia con PTH intacta elevada o inapropiadamente normal (y fósforo normal-bajo); en hipercalcemia maligna la PTH intacta está profundamente suprimida."),
                card("¿Para qué se calcula la relación de depuración calcio/creatinina urinaria (CCCR) antes de operar un hiperparatiroidismo primario?", "Para excluir hipercalcemia hipocalciúrica familiar (HHF): una CCCR >0.01–0.02 apoya HPTP, mientras que <0.01 orienta a HHF donde la cirugía está contraindicada."),
                card("¿Cuáles son los cinco criterios del 5.º Taller Internacional (2022) para operar un HPTP asintomático?", "Calcio >1 mg/dL arriba del límite superior, edad <50 años, osteoporosis T-score <=-2.5 o fractura vertebral, TFG <60 mL/min y litiasis/hipercalciuria (>250 mg mujer / >300 mg hombre)."),
                card("¿Qué tercer sitio óseo debe incluirse obligatoriamente en la densitometría DEXA del hiperparatiroidismo primario?", "El tercio distal del radio, ya que está compuesto por hueso cortical que sufre pérdida mineral preferencial mediada por la PTH."),
                card("¿Cuál es la regla fundamental sobre el uso del ultrasonido y el gammagrama Tc-99m Sestamibi en hiperparatiroidismo primario?", "Se emplean únicamente para planeación y localización quirúrgica, nunca para establecer ni descartar el diagnóstico ni para negar una operación indicada."),
                card("¿Por qué está contraindicada la biopsia por aspiración con aguja fina (BAAF) de un presunto adenoma paratiroideo?", "Porque causa hemorragia y fibrosis densa que dificulta la resección segura y conlleva riesgo de siembra paratiroidea (paratiromatosis) o diseminación de carcinoma."),
                card("¿Cuándo aporta mayor rendimiento la tomografía computarizada en cuatro dimensiones (TC-4D) en hiperparatiroidismo?", "En localización discordante o negativa de US/Sestamibi, sospecha de adenomas ectópicos mediastínicos y reoperaciones por enfermedad persistente o recurrente."),
                card("¿Qué exige el criterio de Miami para declarar curación bioquímica intraoperatoria con PTH rápida (PTHio)?", "Una caída >=50 % de la PTH plasmática a los 10 minutos tras la resección del adenoma respecto al valor basal más alto (preincisión o preescisión)."),
                card("¿Cómo orienta la embriología la posición anatómica de las paratiroides superiores e inferiores respecto al nervio laríngeo recurrente?", "Las superiores (4.ª bolsa) están posteriores al plano del NLR; las inferiores (3.ª bolsa, junto al timo) están anteriores al NLR y con mayor frecuencia son ectópicas tímicas."),
                card("¿Qué dos técnicas quirúrgicas estándar se emplean en el hiperparatiroidismo secundario o terciario refractario de la ERC?", "Paratiroidectomía subtotal (3.5 glándulas dejando remanente de 40–50 mg) o paratiroidectomía total con autotrasplante en músculo braquiorradial, ambas más timectomía cervical."),
                card("¿Por qué suele añadirse timectomía transcervical bilateral al operar hiperparatiroidismo renal secundario o terciario?", "Porque hasta 15–20 % de los pacientes poseen una quinta glándula paratiroides supernumeraria o ectópica en los cuernos tímicos capaz de causar recurrencia."),
                card("¿Qué hallazgo de laboratorio distingue al síndrome de hueso hambriento del hipoparatiroidismo posoperatorio simple?", "En el síndrome de hueso hambriento la hipocalcemia profunda cursa con hipofosfatemia e hipomagnesemia (captación ósea masiva), mientras en hipoparatiroidismo el fósforo sube."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 38 años asintomático tiene calcio sérico de 11.1 mg/dL, PTH intacta de 74 pg/mL (normal 15–65), fósforo de 2.9 mg/dL, función renal normal y relación de depuración calcio/creatinina urinaria (CCCR) de 0.006 con antecedente paterno de hipercalcemia leve estable. ¿Cuál es la conducta correcta?",
                    [
                        "Programar paratiroidectomía dirigida urgente tras Sestamibi",
                        "Sospechar hipercalcemia hipocalciúrica familiar (HHF), solicitar estudio genético CASR y evitar paratiroidectomía",
                        "Realizar exploración cervical bilateral de cuatro glándulas con timectomía",
                        "Iniciar diuréticos tiazídicos para normalizar la excreción urinaria de calcio",
                    ],
                    1,
                    "Una CCCR <0.01 con historia familiar de hipercalcemia leve sugiere HHF; es una condición benigna del receptor sensor de calcio que no se cura ni se trata con cirugía.",
                ),
                preg(
                    "Según las guías del 5.º Taller Internacional sobre hiperparatiroidismo primario asintomático, ¿cuál de los siguientes pacientes cumple criterio formal para paratiroidectomía?",
                    [
                        "Mujer de 66 años con calcio 10.7 mg/dL (límite 10.2), TFG 78 mL/min, T-score mínimo −1.4 y calcio urinario 180 mg/24 h",
                        "Varón de 71 años con calcio 10.5 mg/dL, TFG 82 mL/min, sin litiasis y DEXA normal en tres sitios",
                        "Mujer de 46 años con calcio 10.8 mg/dL (límite 10.2), sin síntomas, TFG 85 mL/min y DEXA normal",
                        "Mujer de 63 años con calcio 10.6 mg/dL, creatinina normal y antecedente de HHF confirmada genéticamente",
                    ],
                    2,
                    "La edad menor de 50 años al diagnóstico constituye por sí sola un criterio quirúrgico formal del 5.º Taller Internacional debido al alto riesgo de progresión a largo plazo.",
                ),
                preg(
                    "Una mujer de 54 años presenta HPTP confirmado con calcio de 11.8 mg/dL, PTH de 145 pg/mL, CCCR de 0.025 y litiasis renal recurrente. Tanto el ultrasonido cervical como el gammagrama Tc-99m Sestamibi resultan negativos. ¿Cuál es la decisión apropiada?",
                    [
                        "Descartar HPTP y cancelar la cirugía porque no se visualiza ningún adenoma",
                        "Indicar observación por dos años hasta que el adenoma crezca lo suficiente para verse",
                        "Realizar biopsias ciegas con aguja fina de los cuatro polos tiroideos",
                        "Confirmar que sigue teniendo indicación quirúrgica y planear TC-4D opcional o exploración cervical bilateral de cuatro glándulas",
                    ],
                    3,
                    "Los estudios de imagen nunca descartan el diagnóstico ni la indicación quirúrgica; ante imagen negativa se procede a exploración bilateral sistemática de cuatro glándulas (o TC-4D para localización adicional).",
                ),
                preg(
                    "Durante una paratiroidectomía dirigida por presunto adenoma inferior derecho, la PTH basal preincisión fue de 180 pg/mL y preescisión de 210 pg/mL. A los 10 minutos tras extirpar la glándula, la PTH intraoperatoria resulta en 142 pg/mL. ¿Qué debes hacer?",
                    [
                        "No se cumple el criterio de Miami (caída <50 %); continuar la disección y explorar bilateralmente las demás glándulas buscando un segundo adenoma o hiperplasia",
                        "Cerrar la herida porque la PTH ya bajó por debajo del valor preincisión",
                        "Administrar gluconato de calcio IV para suprimir la PTH residual y concluir",
                        "Esperar al seguimiento ambulatorio de un mes para evaluar si se curó",
                    ],
                    0,
                    "El criterio de Miami exige caída >=50 % respecto al valor basal más alto (<=105 pg/mL en este caso); 142 pg/mL indica tejido paratiroideo hiperfuncionante residual y obliga a exploración bilateral.",
                ),
                preg(
                    "Durante una exploración cervical por HPTP no encuentras la paratiroides inferior derecha en el polo inferior tiroideo. Basándote en su origen embriológico en la tercera bolsa faríngea, ¿en qué localización ectópica debes buscar prioritariamente?",
                    [
                        "En el triángulo posterior del cuello por detrás del músculo trapecio",
                        "En el ligamento tirotímico y el cuerno tímico superior (mediastino anterosuperior), anterior al plano del NLR",
                        "Siempre en la pared posterior del esófago torácico inferior",
                        "Adherida a la glándula submandibular contralateral",
                    ],
                    1,
                    "Las paratiroides inferiores migran junto con el timo desde la tercera bolsa faríngea, por lo que su localización ectópica más frecuente es intratímica o en el trayecto tirotímico anterior al NLR.",
                ),
                preg(
                    "¿Cuál es la diferencia fundamental entre el hiperparatiroidismo secundario y el hiperparatiroidismo terciario en pacientes con enfermedad renal crónica?",
                    [
                        "El secundario se debe siempre a un adenoma solitario y el terciario a carcinoma",
                        "El secundario cursa con PTH suprimida y el terciario con hipocalcemia severa",
                        "El secundario es una respuesta fisiopatológica con calcio normal/bajo y PTH alta; el terciario refleja secreción autónoma con hipercalcemia persistente y PTH alta (típico postrasplante renal)",
                        "El terciario solo ocurre en pacientes sin antecedente de enfermedad renal",
                    ],
                    2,
                    "En el HPT terciario la hiperplasia paratiroidea prolongada de la ERC adquiere autonomía nodular, manteniendo PTH elevada pese a hipercalcemia franca (frecuente tras trasplante renal).",
                ),
                preg(
                    "Un paciente en hemodiálisis por ERC terminal con HPT secundario grave refractario (PTH 1,620 pg/mL y calcifilaxis) será sometido a paratiroidectomía total con autotrasplante. ¿Dónde conviene implantar los fragmentos paratiroideos?",
                    [
                        "En el músculo esternocleidomastoideo del lado de la fístula arteriovenosa",
                        "En el espacio retroperitoneal perirrenal",
                        "Directamente dentro del tejido celular subcutáneo del brazo de la fístula",
                        "En el músculo braquiorradial del antebrazo contralateral a la fístula arteriovenosa, marcando el sitio con clips",
                    ],
                    3,
                    "El implante en el braquiorradial del antebrazo sin fístula permite confirmar recurrencia mediante gradiente venoso bilateral y resecar tejido excedente bajo anestesia local si recidiva.",
                ),
                preg(
                    "Al tercer día posterior a una paratiroidectomía subtotal en un varón con HPT secundario renal grave y fosfatasa alcalina preoperatoria de 680 U/L, desarrolla parestesias intensas, signo de Trousseau positivo, calcio sérico de 6.7 mg/dL, fósforo de 1.7 mg/dL y magnesio de 1.3 mg/dL. ¿Cuál es el diagnóstico?",
                    [
                        "Síndrome de hueso hambriento",
                        "Hipoparatiroidismo posoperatorio clásico aislado",
                        "Hipercalcemia hipocalciúrica familiar",
                        "Intoxicación aguda por vitamina D",
                    ],
                    0,
                    "La tríada bioquímica de hipocalcemia severa prolongada, hipofosfatemia e hipomagnesemia tras paratiroidectomía en enfermedad de alto recambio óseo define al síndrome de hueso hambriento.",
                ),
            ],
            "caso": {
                "titulo": "Quirófano endocrino R2: hiperparatiroidismo primario, PTHio y exploración bilateral",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 53 años remitida por calcio sérico de 11.6 mg/dL (normal hasta 10.2), PTH intacta de 136 pg/mL, fósforo de 2.4 mg/dL, creatinina normal y osteoporosis en radio distal (T-score −2.8). Antes de programar cirugía, ¿qué estudio bioquímico resulta obligatorio para excluir un diagnóstico diferencial no quirúrgico?",
                        "opciones": [
                            {"t": "Biopsia por punción con aguja fina de la glándula paratiroides más grande", "ok": False, "ir": "n1", "fb": "Contraindicado: la BAAF paratiroidea produce fibrosis y riesgo de paratiromatosis sin distinguir HPTP de HHF."},
                            {"t": "Calcio y creatinina en orina de 24 horas para calcular la relación de depuración calcio/creatinina (CCCR) y excluir HHF, más nivel de 25-OH vitamina D", "ok": True, "ir": "n2", "fb": "Correcto: descartas hipercalcemia hipocalciúrica familiar y evalúas hipercalciuria y déficit de vitamina D."},
                            {"t": "Gammagrama Sestamibi inmediato para confirmar si realmente tiene hiperparatiroidismo", "ok": False, "ir": "n1", "fb": "Error conceptual: la imagen jamás confirma ni descarta el diagnóstico de HPTP; primero se completa la bioquímica."},
                        ],
                    },
                    "n2": {
                        "texto": "La CCCR resulta en 0.029 (descartando HHF) y la vitamina D está repletada. El ultrasonido y el Sestamibi concuerdan en un adenoma inferior izquierdo de 1.4 cm. Inicias paratiroidectomía mínimamente invasiva dirigida: la PTH basal más alta fue 150 pg/mL; a los 10 minutos tras resecar la glándula inferior izquierda la PTHio reporta 118 pg/mL. ¿Qué decides en el quirófano?",
                        "opciones": [
                            {"t": "Dar por terminada la cirugía porque el adenoma localizado por imagen ya fue extirpado", "ok": False, "ir": "n2", "fb": "Error crítico: la PTH solo cayó 21 % (no cumple el criterio de Miami >=50 %), indicando otro adenoma o hiperplasia residual."},
                            {"t": "Ampliar el abordaje a exploración cervical bilateral sistemática de las cuatro glándulas para identificar un segundo adenoma o hiperplasia multiglandular", "ok": True, "ir": "n3", "fb": "Decisión impecable: el monitoreo de PTHio detectó enfermedad multiglandular no vista en la imagen preoperatoria."},
                            {"t": "Administrar calcitriol IV y repetir el Sestamibi al día siguiente", "ok": False, "ir": "n2", "fb": "Incorrecto: debes resolver la persistencia bioquímica en el mismo acto quirúrgico evitando una reoperación compleja."},
                        ],
                    },
                    "n3": {
                        "texto": "Durante la exploración bilateral encuentras un segundo adenoma en la paratiroides superior derecha (posterior al NLR) y dos glándulas restantes de tamaño normal. Tras extirpar el segundo adenoma, la PTH a los 10 minutos cae a 34 pg/mL (caída del 77 %). En el posoperatorio día 2, la paciente tiene calcio 7.9 mg/dL, fósforo 2.1 mg/dL y hormigueo peribucal leve sin tetania. ¿Cuál es tu manejo?",
                        "opciones": [
                            {"t": "Indicar calcio elemental oral en dosis divididas más calcitriol oral, vigilar calcio/magnesio seriados y reevaluar síntomas", "ok": True, "ir": "fin", "fb": "Excelente: controlas con seguridad la hipocalcemia leve posoperatoria con reposición oral dirigida y seguimiento estrecho."},
                            {"t": "No administrar calcio porque la caída de PTH demuestra curación definitiva y el calcio subirá solo sin síntomas", "ok": False, "ir": "n3", "fb": "Peligroso: la hipocalcemia sintomática posparatiroidectomía puede progresar rápidamente a tetania y laringoespasmo."},
                            {"t": "Reexplorar de urgencia el cuello por sospecha de hematoma cervical", "ok": False, "ir": "n3", "fb": "No indicado: el cuadro corresponde a hipocalcemia metabólica leve tras curación de doble adenoma, sin signos compresivos cervicales."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Aplicaste el diagnóstico bioquímico con exclusión de HHF, el criterio de Miami para detectar un doble adenoma y el manejo seguro del posoperatorio paratiroideo.",
                    },
                },
            },
            "guias": [
                {"nombre": "Fifth International Workshop on Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines (Bilezikian JP et al., JBMR)", "anio": 2022, "url": "https://doi.org/10.1002/jbmr.4677"},
                {"nombre": "AAES Guidelines for Definitive Management of Primary Hyperparathyroidism (Wilhelm SM et al., JAMA Surg)", "anio": 2016, "url": "https://doi.org/10.1001/jamasurg.2016.2310"},
                {"nombre": "KDIGO Clinical Practice Guideline Update for Chronic Kidney Disease–Mineral and Bone Disorder (CKD-MBD)", "anio": 2017, "url": "https://doi.org/10.7326/M17-2640"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b5-patologia-suprarrenal-basica",
            "numero": 5,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Patología suprarrenal básica",
            "subtitulo": "Incidentaloma suprarrenal, tamizaje hormonal y TC sin contraste, preparación alfa/beta en feocromocitoma, adenoma de Conn y adrenalectomía laparoscópica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Evaluación funcional y radiológica del incidentaloma, bloqueo alfa antes de beta en feocromocitoma, cateterismo en Conn y adrenalectomía laparoscópica",
            "preguntaInicial": "Un varón de 49 años hipertenso presenta un incidentaloma suprarrenal izquierdo de 4.4 cm con 28 unidades Hounsfield en TC simple y metanefrinas libres plasmáticas elevadas cuatro veces sobre el límite superior: ¿qué secuencia farmacológica preoperatoria es obligatoria durante 7–14 días antes de abordar la vena suprarrenal en quirófano?",
            "resumen": {
                "intro": "El uso extendido de la tomografía computarizada abdominal ha convertido al incidentaloma suprarrenal en un motivo frecuente de interconsulta para el residente de Cirugía General R2. Frente a toda masa suprarrenal mayor o igual a un centímetro, la disciplina quirúrgica se resume en responder sistemáticamente dos preguntas antes de tocar el bisturí o indicar una biopsia: ¿es hormonalmente funcional? y ¿es maligna? Dominar el tamizaje endocrino, la caracterización por unidades Hounsfield, la preparación estricta con bloqueo alfa previo al beta en feocromocitoma, el cateterismo venoso en adenoma de Conn y la elección entre abordaje laparoscópico y abierto evita tragedias hemodinámicas en quirófano.",
                "secciones": [
                    {
                        "titulo": "Abordaje sistemático del incidentaloma suprarrenal y tamizaje hormonal obligatorio",
                        "rotulos": [
                            "Dos preguntas cardinales",
                            "Supresión dexametasona 1 mg",
                            "Descarte feocromocitoma",
                            "Tamizaje aldosteronismo",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b5-svg-suprarrenal-basica",
                            "Algoritmo quirúrgico suprarrenal R2: tamizaje hormonal, TC simple/lavado, bloqueo alfa en feocromocitoma, Conn y laparoscopía.",
                        ),
                        "puntos": [
                            "Un incidentaloma suprarrenal es toda masa suprarrenal >=1 cm descubierta en un estudio de imagen solicitado por una causa distinta a patología adrenal. Aunque más del setenta y cinco por ciento corresponde a adenomas corticales benignos no funcionantes, la evaluación inicial debe responder invariablemente dos preguntas: primero si la lesión produce exceso hormonal (cortisol, catecolaminas o aldosterona) y segundo si presenta riesgo de malignidad primaria (carcinoma adrenocortical) o metástasis.",
                            "Para evaluar secreción autónoma de cortisol (Cushing subclínico o MACS), todo incidentaloma requiere prueba de supresión nocturna con 1 mg de dexametasona a las 23:00 h y cortisol sérico a las 08:00 h: un valor <=1.8 µg/dL (<=50 nmol/L) la excluye, mientras que >1.8 µg/dL obliga a confirmar supresión de ACTH y evaluar comorbilidades para decidir cirugía.",
                            "Descartar feocromocitoma antes de cualquier cirugía o biopsia es obligatorio mediante metanefrinas libres plasmáticas o fraccionadas en orina de 24 h (sensibilidad >95 %). Aunque ESE-ENSAT 2023 señala riesgo mínimo en masas homogéneas <=10 UH, en toda lesión >10 UH, hipertensa o quirúrgica las metanefrinas son indispensables.",
                            "En todo incidentaloma con hipertensión arterial o hipokalemia es obligatorio medir la relación aldosterona/renina (ARR) matutina en bipedestación, corrigiendo primero el potasio y suspendiendo antagonistas mineralocorticoides interferentes para no ocultar un hiperaldosteronismo primario.",
                        ],
                    },
                    {
                        "titulo": "Caracterización radiológica por TC sin contraste, lavado y riesgo de malignidad",
                        "rotulos": [
                            "TC simple <10 UH",
                            "Lavado absoluto >60 %",
                            "Tamaño y carcinoma",
                            "Prohibición de biopsia",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Integración del eje hipotálamo-hipófisis-suprarrenal con el tamizaje hormonal y caracterización tomográfica de masas adrenales.",
                        ),
                        "puntos": [
                            "La tomografía computarizada abdominal sin contraste constituye la piedra angular para caracterizar benignidad: los adenomas corticales típicos poseen abundante contenido lipídico intracelular y muestran densidad homogénea menor o igual a diez unidades Hounsfield (<=10 UH) con bordes regulares. Según las guías ESE-ENSAT 2023, un incidentaloma homogéneo <=10 UH y no funcionante es confiablemente benigno y no requiere nuevas tomografías seriadas de vigilancia.",
                            "Aproximadamente el treinta por ciento de los adenomas son pobres en lípidos (>10 UH en fase simple) y requieren diferenciarse de feocromocitoma, metástasis o carcinoma mediante protocolo de TC con contraste y fase tardía a los quince minutos: los adenomas muestran realce rápido y lavado rápido, definiendo benignidad un lavado absoluto mayor del sesenta por ciento o un lavado relativo mayor del cuarenta por ciento (aunque algunos feocromocitomas hipervasculares pueden mimetizar lavado rápido).",
                            "El diámetro tumoral y la heterogeneidad son predictores decisivos de carcinoma adrenocortical (CAC): el riesgo de malignidad es menor al dos por ciento en lesiones <4 cm, asciende al seis por ciento entre 4 y 6 cm y supera el veinticinco por ciento cuando mide >6 cm. Otros rasgos sospechosos de CAC son atenuación >20 UH, necrosis central, calcificaciones, márgenes irregulares, invasión vascular/vecina o crecimiento rápido, requiriendo además medir andrógenos (DHEA-S, testosterona) si hay datos de virilización o masa grande indeterminada.",
                            "La biopsia percutánea de una masa suprarrenal está contraindicada de forma rutinaria: jamás debe realizarse antes de excluir bioquímicamente un feocromocitoma (riesgo de crisis hipertensiva mortal o hemorragia catastrófica), no distingue de manera fiable un adenoma de un carcinoma adrenocortical y conlleva riesgo de siembra tumoral en el trayecto de la aguja. Su única indicación excepcional es confirmar una metástasis suprarrenal aislada en pacientes con cáncer extraadrenal conocido cuando cambiará el manejo sistémico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 57 años normotensa con hallazgo incidental en TC abdominal por litiasis renal de una masa suprarrenal derecha homogénea de 2.4 cm con densidad de 4 UH en fase simple, bordes regulares, cortisol pos-1 mg de dexametasona de 0.9 µg/dL y metanefrinas normales. ¿Qué conducta corresponde?",
                            "respuesta": "Se trata de un adenoma suprarrenal rico en lípidos (<=10 UH), pequeño y no funcionante. No tiene indicación de cirugía, biopsia ni estudios tomográficos repetidos de seguimiento según las guías ESE-ENSAT 2023.",
                        },
                    },
                    {
                        "titulo": "Feocromocitoma: fisiopatología, genética y preparación preoperatoria obligatoria",
                        "rotulos": [
                            "Clínica y genética",
                            "Bloqueo alfa 7–14 días",
                            "Expansión de volumen",
                            "Bloqueo beta secundario",
                        ],
                        "puntos": [
                            "El feocromocitoma es un tumor neuroendocrino productor de catecolaminas originado en células cromafines de la médula suprarrenal (paraganglioma cuando es extraadrenal). Se manifiesta con hipertensión sostenida o paroxística y la tríada clásica de cefalea, diaforesis y palpitaciones, aunque hoy muchos se descubren como incidentalomas. Hasta el treinta a cuarenta por ciento obedece a mutaciones germinales (MEN2A/RET, VHL, NF1, SDHx), por lo que todo paciente diagnosticado debe recibir asesoramiento y prueba genética.",
                            "La preparación preoperatoria durante 7–14 días es obligatoria para prevenir crisis hipertensivas, arritmias y choque vasopléjico. Primero se inicia bloqueo alfa-adrenérgico con fenoxibenzamina (no selectivo irreversible) o doxazosina (alfa-1 selectivo), titulando hasta PA <130/80 mmHg sentado y sistólica >90 mmHg de pie.",
                            "El exceso crónico de catecolaminas produce contracción severa del volumen intravascular; por ello, tras iniciar el bloqueo alfa se indica dieta rica en sodio e hidratación oral abundante (más cristaloides IV la noche previa) para expandir la volemia y atenuar la hipotensión tras ligar la vena suprarrenal.",
                            "Jamás inicies un betabloqueador (propranolol/metoprolol) antes de lograr bloqueo alfa eficaz: antagonizar receptores beta-2 vasodilatadores deja sin oposición la vasoconstricción alfa-1 y desencadena crisis hipertensiva mortal o edema pulmonar. El bloqueo beta se añade solo después si persiste taquicardia refleja >80–90 lpm.",
                        ],
                    },
                    {
                        "titulo": "Manejo intraoperatorio del feocromocitoma y control precoz de la vena suprarrenal",
                        "rotulos": [
                            "Vía aérea y monitoreo",
                            "Mínima manipulación",
                            "Ligadura venosa precoz",
                            "Hipotensión posresección",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-suprarrenal-calcio",
                            "Dinámica catecolaminérgica y hemodinámica perioperatoria antes y después de la ligadura de la vena suprarrenal.",
                        ),
                        "puntos": [
                            "La cirugía del feocromocitoma exige comunicación continua entre cirujano y anestesiólogo, línea arterial invasiva previa a la inducción, accesos venosos de grueso calibre y bombas listas con vasodilatadores de acción ultracorta (nicardipino, clevidipino o nitroprusiato), esmolol y vasopresores (noradrenalina/vasopresina). Evitar fármacos liberadores de histamina o estimulantes simpáticos (metoclopramida, morfina en bolo, desflurano) reduce picos catecolaminérgicos durante la inducción.",
                            "El principio técnico primordial en quirófano es la disección 'sin tocar el tumor' (no-touch technique): movilizar la glándula traccionando únicamente la grasa perisuprarrenal y tejidos adyacentes, evitando comprimir o exprimir el parénquima tumoral y limitando la presión de neumoperitoneo a niveles moderados (10–12 mmHg) para evitar descargas masivas de adrenalina y noradrenalina.",
                            "El hito anatómico clave es la identificación y ligadura precoz de la vena suprarrenal principal antes de completar la movilización extensa de la glándula. Conviene recordar la asimetría venosa fundamental: la vena suprarrenal derecha es muy corta (5–10 mm) y drena directamente en la cara posterolateral de la vena cava inferior (exigiendo extremo cuidado para no desgarrar la cava), mientras que la vena suprarrenal izquierda es más larga y drena en la vena renal izquierda tras unirse con la vena frénica inferior.",
                            "Al instante de clipar la vena suprarrenal principal —comunicándolo en voz alta al anestesiólogo— cesa bruscamente la liberación de catecolaminas frente a receptores alfa bloqueados, produciendo hipotensión brusca que se trata con volumen rápido y vasopresores (noradrenalina o vasopresina). En las primeras veinticuatro a cuarenta y ocho horas posoperatorias también debe vigilarse hipoglucemia de rebote al restaurarse la secreción insulínica antes inhibida por catecolaminas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente con feocromocitoma suprarrenal derecho de 4 cm recibe diagnóstico en urgencias con presión arterial de 186/112 mmHg y FC de 118 lpm. Un interno propone iniciar de inmediato metoprolol IV para bajar la frecuencia cardiaca antes de comenzar doxazosina. ¿Es segura esa indicación?",
                            "respuesta": "No, está estrictamente contraindicada. El bloqueo beta aislado deja sin oposición la estimulación alfa-1 periférica, precipitando vasoconstricción extrema, crisis hipertensiva letal y edema agudo pulmonar. Siempre se establece primero bloqueo alfa (fenoxibenzamina/doxazosina) más expansión de volumen durante 7–14 días y solo después se agrega bloqueo beta si persiste taquicardia.",
                        },
                    },
                    {
                        "titulo": "Adenoma productor de aldosterona (síndrome de Conn) y cateterismo venoso",
                        "rotulos": [
                            "Confirmación de Conn",
                            "Adenoma vs. hiperplasia",
                            "Cateterismo venoso >35 años",
                            "Preparación y resultados",
                        ],
                        "puntos": [
                            "El hiperaldosteronismo primario es la causa endocrina más frecuente de hipertensión arterial secundaria (cinco a diez por ciento de los hipertensos y hasta veinte por ciento en hipertensión resistente), aunque más de la mitad de los pacientes presentan potasio sérico normal. Tras una relación aldosterona/renina elevada se confirma autonomía mediante pruebas de supresión (carga salina oral o infusión intravenosa de solución salina, prueba de fludrocortisona o reto con captopril).",
                            "El objetivo esencial de la estadificación subsecuente es diferenciar el adenoma unilateral productor de aldosterona (síndrome de Conn, ~35–40 % de casos, potencialmente curable con adrenalectomía unilateral) de la hiperplasia suprarrenal idiopática bilateral (~60 %, cuyo tratamiento de elección es médico con antagonistas del receptor mineralocorticoide como espironolactona o eplerenona).",
                            "La TC por sí sola falla en 20–30 % de mayores de 35 años por incidentalomas no funcionantes coexistentes o microadenomas contralaterales ocultos. Por ello la Endocrine Society exige cateterismo venoso suprarrenal bilateral (AVS) en todo candidato quirúrgico >35 años, omitiéndolo solo en <35 años con hipokalemia espontánea, aldosterona muy alta y nódulo unilateral típico >1 cm con glándula contralateral normal.",
                            "Previo a la adrenalectomía laparoscópica en Conn se corrige la hipokalemia y se controla la presión con espironolactona o eplerenona, suspendiéndolas al día siguiente de operar para evitar hiperkalemia posoperatoria; la hipokalemia se cura en casi 100 % y la hipertensión cura o mejora marcadamente.",
                        ],
                    },
                    {
                        "titulo": "Principios quirúrgicos de la adrenalectomía laparoscópica y conversión abierta",
                        "rotulos": [
                            "Vía transperitoneal lateral",
                            "Vía retroperitoneoscópica",
                            "Conversión y carcinoma",
                            "Cobertura esteroidea",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Selección preoperatoria de vía laparoscópica transperitoneal, retroperitoneoscópica o abierta según tamaño e invasión adrenal.",
                        ),
                        "puntos": [
                            "La adrenalectomía laparoscópica es el estándar de oro para la gran mayoría de lesiones suprarrenales benignas funcionantes (Conn, Cushing, feocromocitoma no invasivo) e incidentalomas indeterminados pequeños (<6 cm) sin datos de infiltración local, ofreciendo menor sangrado, menos dolor, menor morbilidad parietal y estancia hospitalaria de uno a dos días. El abordaje más difundido en Cirugía General es el transperitoneal lateral en decúbito lateral a 60–90 grados, que brinda anatomía familiar, excelente espacio de trabajo y acceso cómodo tanto a lesiones grandes como a cirugía combinada abdominal.",
                            "El abordaje retroperitoneoscópico posterior (en decúbito prono en navaja, descrito por Walz) accede directamente al lecho suprarrenal sin ingresar a la cavidad peritoneal ni movilizar hígado, colon o páncreas-bazo. Resulta ideal en tumores menores de cuatro a seis centímetros, pacientes con múltiples cirugías abdominales previas (abdomen hostil) o adrenalectomía bilateral simultánea sin necesidad de reposicionar al paciente, aunque ofrece un espacio más reducido y requiere curva de aprendizaje específica.",
                            "La adrenalectomía abierta anterior (subcostal o línea media) o la conversión temprana desde laparoscopía están estrictamente indicadas ante sospecha o evidencia de carcinoma adrenocortical infiltrante, invasión a órganos vecinos o vena cava/renal, linfadenopatía regional sospechosa, lesiones muy voluminosas (>6–8 cm con rasgos malignos) o sangrado venoso difícil de controlar. En carcinoma adrenocortical la prioridad absoluta es resección R0 en bloque sin ruptura capsular, pues la violación de la cápsula condiciona carcinomatosis peritoneal prácticamente incurable.",
                            "Finalmente, todo paciente operado por adenoma productor de cortisol (síndrome de Cushing clínico o MACS confirmado) desarrolla inevitablemente insuficiencia suprarrenal secundaria transitoria por atrofia del eje HHA y de la glándula contralateral. Es obligatorio administrar hidrocortisona intravenosa de estrés en la inducción anestésica y continuar un esquema oral de reemplazo con reducción gradual supervisada durante seis a dieciocho meses hasta comprobar recuperación del cortisol matutino.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo R2: Evaluación, preparación y cirugía de masas suprarrenales",
                    "columnas": ["Patología suprarrenal", "Prueba clave / Imagen", "Preparación preoperatoria crítica", "Abordaje quirúrgico indicado"],
                    "filas": [
                        ["Incidentaloma <=10 UH no func.", "Cortisol pos-1 mg dexa <=1.8; TC <=10 UH", "Ninguna (lesión benigna rica en lípidos)", "Sin cirugía ni TC seriadas (ESE-ENSAT 2023)"],
                        ["Feocromocitoma", "Metanefrinas libres plasmáticas / orina 24 h", "Bloqueo alfa 7–14 d + volumen ANTES de beta", "Laparoscópica no-touch + ligadura venosa precoz"],
                        ["Adenoma de Conn", "Relación aldosterona/renina + AVS si >35 años", "Espironolactona/eplerenona + corregir K+", "Adrenalectomía laparoscópica unilateral"],
                        ["Adenoma Cushing / MACS", "Cortisol pos-1 mg dexa >1.8 µg/dL + ACTH baja", "Hidrocortisona de estrés perioperatoria", "Laparoscópica + destete esteroideo 6–18 meses"],
                        ["Sospecha carcinoma (>4–6 cm inv.)", "TC >20 UH, heterogéneo, invasión local", "Descartar feocromocitoma y Cushing previos", "Adrenalectomía abierta en bloque R0 sin ruptura"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar un betabloqueador en un feocromocitoma antes de lograr bloqueo alfa-adrenérgico eficaz y expansión de volumen, precipitando crisis hipertensiva mortal.",
                    "Realizar biopsia percutánea o cirugía sobre un incidentaloma suprarrenal indeterminado (>10 UH) sin descartar primero feocromocitoma con metanefrinas.",
                    "Operar un hiperaldosteronismo primario en mayores de 35 años basándose únicamente en un nódulo visto por TC sin cateterismo venoso suprarrenal (riesgo de resecar la glándula equivocada).",
                    "Intentar resección laparoscópica forzada con riesgo de ruptura capsular en un tumor grande (>6 cm) sospechoso de carcinoma adrenocortical infiltrante en lugar de cirugía abierta R0 en bloque.",
                    "Omitir hidrocortisona de estrés perioperatoria tras resecar un adenoma productor de cortisol (Cushing o MACS), desencadenando crisis suprarrenal aguda en el posoperatorio.",
                    "Traccionar bruscamente una masa suprarrenal derecha sin controlar la corta vena suprarrenal derecha que desemboca directo en la vena cava inferior.",
                ],
                "perlas": [
                    "Ante todo incidentaloma suprarrenal responde siempre dos preguntas antes de decidir: ¿es hormonalmente funcional? y ¿es maligno?",
                    "Una densidad homogénea <=10 unidades Hounsfield en TC sin contraste identifica un adenoma benigno rico en lípidos y evita nuevas tomografías si no es funcionante.",
                    "En feocromocitoma la regla de seguridad es innegociable: bloqueo alfa 7–14 días más expansión de volumen primero, y bloqueo beta solo después si hay taquicardia.",
                    "La vena suprarrenal derecha es muy corta y drena directo a la vena cava inferior; la izquierda es más larga y desemboca en la vena renal izquierda.",
                    "En hiperaldosteronismo primario el cateterismo venoso suprarrenal es obligatorio en mayores de 35 años para confirmar lateralización antes de operar.",
                    "En sospecha de carcinoma adrenocortical infiltrante la conversión o cirugía abierta en bloque R0 sin romper la cápsula prima sobre la mínima invasión.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 5 de Cirugía General R2 con la patología suprarrenal básica. Aprenderás el algoritmo ordenado del incidentaloma suprarrenal, la lectura quirúrgica de la TC simple, la preparación estricta del feocromocitoma, el cateterismo del adenoma de Conn y la selección entre adrenalectomía laparoscópica y abierta.",
                "puentes": [
                    "Comencemos por las dos preguntas que gobiernan todo incidentaloma suprarrenal y el protocolo obligatorio de tamizaje hormonal.",
                    "Ahora interpretemos la tomografía computarizada sin contraste: el corte de diez unidades Hounsfield, el lavado mayor del sesenta por ciento y por qué evitar biopsias.",
                    "En tercer lugar revisaremos el feocromocitoma y la regla vital de preparar siete a catorce días con bloqueo alfa y volumen antes de cualquier betabloqueador.",
                    "Pasemos al quirófano del feocromocitoma para dominar la técnica sin manipulación tumoral, la asimetría venosa y el manejo de la hipotensión posligadura.",
                    "Después analizaremos el adenoma productor de aldosterona o síndrome de Conn y por qué los mayores de treinta y cinco años necesitan cateterismo venoso suprarrenal.",
                    "Cerraremos comparando la adrenalectomía laparoscópica transperitoneal lateral, la retroperitoneoscópica y los criterios absolutos de cirugía abierta en carcinoma.",
                ],
                "cierre": "La cirugía suprarrenal segura se decide mucho antes de entrar a la sala: tamiza hormonas siempre, respeta la secuencia alfa antes de beta en feocromocitoma, lateraliza el Conn con cateterismo y protege la cápsula tumoral en toda lesión sospechosa de carcinoma.",
            },
            "tarjetas": [
                card("¿Cuáles son las dos preguntas fundamentales que deben responderse ante todo incidentaloma suprarrenal >=1 cm?", "1) ¿Es hormonalmente funcional (cortisol, catecolaminas o aldosterona)? y 2) ¿Existe riesgo de malignidad (carcinoma adrenocortical o metástasis)?"),
                card("¿Qué prueba hormonal de tamizaje es obligatoria en todo incidentaloma suprarrenal para detectar hipercortisolismo autónomo leve (MACS)?", "Prueba de supresión nocturna con 1 mg de dexametasona: cortisol matutino <=1.8 µg/dL (<=50 nmol/L) lo excluye; >1.8 µg/dL sugiere autonomía."),
                card("¿Cuándo está indicado medir la relación aldosterona/renina (ARR) durante el estudio de un incidentaloma suprarrenal?", "En todo paciente con hipertensión arterial o hipokalemia (espontánea o provocada por diuréticos) para detectar hiperaldosteronismo primario."),
                card("¿Qué significa una densidad homogénea <=10 unidades Hounsfield (UH) en una TC sin contraste de un incidentaloma suprarrenal?", "Identifica confiablemente un adenoma cortical benigno rico en lípidos; si no es funcionante, no requiere cirugía ni nuevas TC de vigilancia (ESE-ENSAT 2023)."),
                card("¿Qué umbral de lavado de contraste a los 15 minutos en TC sugiere adenoma benigno en masas suprarrenales pobres en lípidos (>10 UH)?", "Lavado absoluto >60 % o lavado relativo >40 %, aunque siempre debe haberse excluido feocromocitoma bioquímicamente porque puede mimetizar lavado rápido."),
                card("¿Por qué está contraindicada la biopsia percutánea rutinaria de una masa suprarrenal indeterminada?", "Porque puede desencadenar crisis hipertensiva letal si hay feocromocitoma no descartado, no diferencia adenoma de carcinoma adrenocortical y siembra el trayecto."),
                card("¿Cuál es la secuencia farmacológica preoperatoria obligatoria durante 7–14 días en un feocromocitoma antes de la cirugía?", "Primero bloqueo alfa-adrenérgico (fenoxibenzamina o doxazosina) más dieta rica en sodio/expansión de volumen; solo después agregar betabloqueador si persiste taquicardia."),
                card("¿Qué sucede fisiológicamente si se administra un betabloqueador antes del bloqueo alfa en un paciente con feocromocitoma?", "Bloquea la vasodilatación mediada por receptores beta-2 dejando sin oposición la vasoconstricción alfa-1, precipitando crisis hipertensiva mortal y edema pulmonar."),
                card("¿Qué diferencia anatómica clave existe entre la vena suprarrenal derecha y la vena suprarrenal izquierda durante la adrenalectomía?", "La derecha es muy corta y drena directamente en la vena cava inferior (alto riesgo de sangrado caval); la izquierda es más larga y drena en la vena renal izquierda."),
                card("¿Por qué el cateterismo venoso suprarrenal (AVS) es indispensable en pacientes >35 años con hiperaldosteronismo primario antes de operar?", "Porque los incidentalomas no funcionantes son frecuentes tras los 35 años y operar guiándose solo por TC conduce a extirpar la glándula equivocada en 20–30 % de casos."),
                card("¿Qué ventaja principal ofrece la adrenalectomía retroperitoneoscópica posterior frente a la laparoscópica transperitoneal lateral?", "Accede directamente al retroperitoneo evitando adherencias abdominales previas y movilización visceral, y permite cirugía bilateral sin reposicionar al paciente en tumores <4–6 cm."),
                card("¿Cuál es la indicación estricta de adrenalectomía abierta o conversión temprana frente a laparoscopía en patología suprarrenal?", "Sospecha de carcinoma adrenocortical infiltrante, invasión vascular o de órganos vecinos, adenopatías o masas grandes con riesgo de ruptura capsular."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 60 años con hipertensión arterial controlada presenta en una TC abdominal por cólico biliar un incidentaloma suprarrenal izquierdo de 2.8 cm con densidad de 18 UH en fase simple. ¿Qué conjunto completo de estudios hormonales iniciales debes solicitar?",
                    [
                        "Únicamente cortisol basal matutino sin supresión",
                        "Prueba de supresión nocturna con 1 mg de dexametasona, metanefrinas libres plasmáticas (o urinarias 24 h) y relación aldosterona/renina",
                        "Biopsia percutánea guiada por TC antes de medir hormonas",
                        "Solo catecolaminas séricas al azar y testosterona total",
                    ],
                    1,
                    "Todo incidentaloma indeterminado (>10 UH) en un paciente hipertenso exige descartar exceso de cortisol (1 mg dexametasona), feocromocitoma (metanefrinas) e hiperaldosteronismo (ARR).",
                ),
                preg(
                    "En la caracterización por tomografía computarizada de un incidentaloma suprarrenal de 3.0 cm, ¿qué hallazgo confirma con mayor fiabilidad un adenoma cortical benigno rico en lípidos?",
                    [
                        "Densidad homogénea de 42 UH en fase simple con necrosis central",
                        "Calcificaciones gruesas periféricas y bordes infiltrativos",
                        "Densidad homogénea <=10 unidades Hounsfield (UH) en TC sin contraste",
                        "Lavado absoluto del 15 % a los 15 minutos con tamaño en rápido crecimiento",
                    ],
                    2,
                    "La atenuación homogénea <=10 UH en fase simple refleja abundante lípido intracelular y tiene altísima especificidad para adenoma cortical benigno.",
                ),
                preg(
                    "Mujer de 44 años diagnosticada con feocromocitoma suprarrenal izquierdo de 3.8 cm (metanefrinas plasmáticas 6 veces sobre el límite superior), PA 168/98 mmHg y FC 104 lpm. ¿Cuál es el esquema preoperatorio correcto antes de programar adrenalectomía?",
                    [
                        "Iniciar propranolol oral durante 10 días y operar sin bloqueo alfa",
                        "Restringir sodio y administrar furosemida diaria para descongestionar el volumen",
                        "Administrar dexametasona a dosis altas y realizar biopsia confirmatoria",
                        "Iniciar bloqueo alfa (fenoxibenzamina o doxazosina) por 7–14 días con dieta alta en sodio e hidratación, añadiendo betabloqueador solo tras bloqueo alfa eficaz",
                    ],
                    3,
                    "El bloqueo alfa previo más expansión de volumen corrige la vasoconstricción y depleción de volumen; el betabloqueador solo se agrega después si persiste taquicardia.",
                ),
                preg(
                    "Durante una adrenalectomía laparoscópica derecha por feocromocitoma, el residente identifica una vena suprarrenal principal de escasos 8 mm de longitud. ¿En qué vaso mayor desemboca directamente esta vena?",
                    [
                        "Cara posterolateral de la vena cava inferior",
                        "Vena porta hepática principal",
                        "Vena renal derecha cerca del hilio renal",
                        "Vena mesentérica superior",
                    ],
                    0,
                    "La vena suprarrenal derecha es corta y desemboca directamente en la vena cava inferior, por lo que una tracción excesiva puede provocar un desgarro caval grave.",
                ),
                preg(
                    "Inmediatamente después de clipar y seccionar la vena suprarrenal principal durante la resección de un feocromocitoma, la presión arterial del paciente desciende de 145/85 a 78/46 mmHg sin hemorragia visible en el campo quirúrgico. ¿Cuál es la fisiopatología y el manejo inmediato?",
                    [
                        "Crisis tirotóxica; administrar solución de Lugol intravenosa",
                        "Caída abrupta de catecolaminas circulantes ante receptores alfa bloqueados y vasodilatación súbita; tratar con carga rápida de cristaloides y vasopresores (noradrenalina/vasopresina)",
                        "Embolia aérea masiva por lesión de vena renal; realizar toracotomía inmediata",
                        "Exceso súbito de aldosterona; administrar espironolactona IV",
                    ],
                    1,
                    "Tras ligar la vena suprarrenal cesa el flujo tumoral de catecolaminas provocando vasoplejía brusca; el tratamiento es expansión de volumen y soporte vasopresor transitorio.",
                ),
                preg(
                    "Un varón de 52 años con hipertensión arterial resistente e hipokalemia (3.0 mEq/L) tiene hiperaldosteronismo primario bioquímicamente confirmado y una TC abdominal que muestra un nódulo suprarrenal izquierdo de 1.3 cm con suprarrenal derecha de aspecto normal. ¿Cuál es el siguiente paso antes de decidir cirugía?",
                    [
                        "Realizar adrenalectomía laparoscópica izquierda inmediata basada solo en la TC",
                        "Realizar adrenalectomía bilateral laparoscópica preventiva",
                        "Practicar cateterismo venoso suprarrenal bilateral (AVS) para confirmar lateralización funcional de la secreción de aldosterona",
                        "Indicar radioterapia estereotáctica sobre la glándula izquierda",
                    ],
                    2,
                    "En mayores de 35 años el nódulo visible por TC puede ser un incidentaloma no funcionante mientras la producción proviene del lado opuesto o de ambos; el AVS evita operar el lado erróneo.",
                ),
                preg(
                    "Una mujer de 56 años presenta una masa suprarrenal izquierda de 7.4 cm, heterogénea, de 36 UH en TC simple, con áreas de necrosis, sospecha de invasión focal de la grasa perirrenal y niveles elevados de cortisol y DHEA-S (metanefrinas negativas). ¿Cuál es el abordaje quirúrgico indicado?",
                    [
                        "Observación con TC de control en doce meses",
                        "Adrenalectomía retroperitoneoscópica posterior por mínima invasión",
                        "Biopsia percutánea seguida de radiofrecuencia ablativa",
                        "Adrenalectomía abierta en bloque (con resección de tejido adyacente afectado si se requiere) asegurando márgenes R0 sin ruptura capsular",
                    ],
                    3,
                    "Una masa >6 cm heterogénea con rasgos infiltrativos y exceso hormonal mixto es altamente sospechosa de carcinoma adrenocortical y exige cirugía abierta en bloque R0 sin violar la cápsula.",
                ),
                preg(
                    "Una mujer de 45 años es sometida a adrenalectomía laparoscópica unilateral exitosa por un adenoma productor de cortisol de 3.2 cm (síndrome de Cushing clínico). ¿Qué medida farmacológica perioperatoria es indispensable para prevenir una complicación letal?",
                    [
                        "Administrar cobertura de estrés con hidrocortisona IV en la inducción y continuar reemplazo oral con destete progresivo hasta recuperación del eje HHA contralateral",
                        "Suspender todos los corticosteroides de por vida desde el término de la cirugía",
                        "Mantener bloqueo alfa con fenoxibenzamina durante tres meses posoperatorios",
                        "Administrar espironolactona a dosis altas durante seis semanas para evitar hiperkalemia",
                    ],
                    0,
                    "El exceso crónico de cortisol suprime la ACTH y atrofia la glándula suprarrenal contralateral; sin cobertura con hidrocortisona sobreviene insuficiencia y crisis suprarrenal posoperatoria.",
                ),
            ],
            "caso": {
                "titulo": "Cirugía endocrina R2: manejo integral de incidentaloma hipertensivo y feocromocitoma",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 48 años con episodios de hipertensión lábil, cefalea pulsátil y sudoración ocasional. Una TC abdominal solicitada por dolor en flanco descubre una masa suprarrenal derecha de 4.2 cm, de bordes lisos pero heterogénea con 31 UH sin contraste, sin signos de invasión vascular ni a órganos vecinos. ¿Cuál es tu primera acción diagnóstica?",
                        "opciones": [
                            {"t": "Solicitar biopsia guiada por TC para saber si es adenoma o carcinoma antes de gastar en laboratorios", "ok": False, "ir": "n1", "fb": "Error potencialmente mortal: biopsiar un feocromocitoma no descartado precipita crisis hipertensiva y hemorragia fatal."},
                            {"t": "Realizar tamizaje hormonal completo: metanefrinas libres plasmáticas (o urinarias 24 h), prueba de supresión con 1 mg de dexametasona y relación aldosterona/renina", "ok": True, "ir": "n2", "fb": "Correcto: siempre respondes la pregunta funcional con bioquímica antes de cualquier procedimiento invasivo."},
                            {"t": "Llevarlo de inmediato a adrenalectomía laparoscópica porque mide >4 cm", "ok": False, "ir": "n1", "fb": "Peligroso: operar un feocromocitoma sin preparación previa eleva la mortalidad perioperatoria drásticamente."},
                        ],
                    },
                    "n2": {
                        "texto": "Las metanefrinas libres plasmáticas resultan elevadas cinco veces por encima del límite superior normal, confirmando feocromocitoma suprarrenal derecho (cortisol posdexametasona normal). Su PA actual es 172/102 mmHg y FC 108 lpm. ¿Cómo preparas al paciente antes de la cirugía?",
                        "opciones": [
                            {"t": "Iniciar metoprolol oral hoy mismo para controlar la taquicardia de 108 lpm y programar cirugía pasado mañana", "ok": False, "ir": "n2", "fb": "Contraindicación absoluta: el betabloqueador antes del bloqueo alfa deja sin oposición los receptores alfa-1 y dispara crisis hipertensiva mortal."},
                            {"t": "Iniciar bloqueo alfa-adrenérgico (fenoxibenzamina o doxazosina) durante 7–14 días con dieta alta en sodio e hidratación oral, agregando betabloqueador solo después de lograr bloqueo alfa efectivo si persiste taquicardia", "ok": True, "ir": "n3", "fb": "Preparación de libro: bloqueas receptores alfa, expandes el volumen contraído y solo después regulas la frecuencia cardiaca."},
                            {"t": "Administrar espironolactona y dieta estrictamente hiposódica por tres semanas", "ok": False, "ir": "n2", "fb": "Inadecuado: la restricción salina agrava la contracción de volumen y el colapso hemodinámico posresección en feocromocitoma."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras 12 días de preparación óptima entra a adrenalectomía laparoscópica transperitoneal lateral derecha. Al abordar el hilio adrenal derecho, ¿qué principio anatómico y hemodinámico guía el momento crítico de la operación?",
                        "opciones": [
                            {"t": "Manipular y exprimir primero toda la glándula para vaciarla antes de buscar el drenaje venoso", "ok": False, "ir": "n3", "fb": "Grave error: la manipulación tumoral provoca descargas masivas de catecolaminas y arritmias ventriculares."},
                            {"t": "Aplicar técnica no-touch, identificar y ligar precozmente la corta vena suprarrenal derecha en su desembocadura a la vena cava inferior avisando al anestesiólogo, y anticipar hipotensión posligadura e hipoglucemia posoperatoria", "ok": True, "ir": "fin", "fb": "Ejecución quirúrgica y fisiológica sobresaliente: proteges la cava inferior y coordinas el soporte hemodinámico inmediato."},
                            {"t": "Disecar la vena renal derecha para ligar la vena suprarrenal derecha distalmente a ella", "ok": False, "ir": "n3", "fb": "Error anatómico: la vena suprarrenal izquierda drena a la vena renal izquierda, pero la derecha desemboca directamente en la vena cava inferior."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste el tamizaje del incidentaloma, el bloqueo alfa previo al beta con expansión de volumen y el control precoz de la vena suprarrenal derecha.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESE-ENSAT Clinical Practice Guidelines on the Management of Adrenal Incidentalomas (Fassnacht M et al., Eur J Endocrinol)", "anio": 2023, "url": "https://doi.org/10.1093/ejendo/lvad066"},
                {"nombre": "Endocrine Society Clinical Practice Guideline: Pheochromocytoma and Paraganglioma (Lenders JW et al., JCEM)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24893135/"},
                {"nombre": "Endocrine Society Clinical Practice Guideline: Management of Primary Aldosteronism (Funder JW et al., JCEM)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26934393/"},
                {"nombre": "SAGES Guidelines for Minimally Invasive Treatment of Adrenal Pathology", "anio": 2023, "url": "https://www.sages.org/publications/guidelines/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(5, build_lessons(), anio="R2")
