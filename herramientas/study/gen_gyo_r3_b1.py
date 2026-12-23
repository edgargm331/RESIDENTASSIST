"""Generador de Ginecología y Obstetricia R3 Bloque 1: Medicina Materno-Fetal y Diagnóstico Prenatal.
Produce apps/study/galeria/gyo-r3-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r3-b1-svg-tamizaje-nipt",
        "Tamizaje combinado del primer trimestre y ADN fetal libre",
        "Biometría 11–13+6 sem · Translucencia nucal · Desempeño del NIPT · Preeclampsia y AAS",
        [
            (
                "COMBINADO 11-14",
                "TN, beta-hCG libre y PAPP-A",
                "Calcula riesgo basal con LCC de 45 a 84 mm. En trisomía 21 suben TN y beta-hCG libre mientras disminuye PAPP-A.",
            ),
            (
                "MARCADORES ECO",
                "Hueso nasal, ductus venoso y tricúspide",
                "El hueso nasal ausente, onda a reversa en ductus y regurgitación tricuspídea refinan el riesgo sin sustituir diagnóstico invasivo.",
            ),
            (
                "ADN FETAL LIBRE",
                "Fracción fetal, VPP y no diagnóstico",
                "Mayor sensibilidad para trisomía 21 (>99 %). Exige fracción fetal >=4 %; todo resultado de alto riesgo requiere confirmación invasiva.",
            ),
            (
                "PREECLAMPSIA",
                "Cribaje precoz y AAS 150 mg nocturnos",
                "Doppler uterino, PAM y PlGF detectan riesgo temprano. Iniciar AAS 150 mg por la noche de semana 12 a 36 (GPC-IMSS-028-22 y FIGO).",
            ),
        ],
        nota="Nunca decidas la interrupción del embarazo con un resultado aislado de NIPT ni con tamizaje combinado sin confirmación cariotípica.",
    )
    write_clinical_svg(
        "gyo-r3-b1-svg-usg-estructural",
        "Ultrasonido estructural del segundo trimestre (18–22 sem)",
        "Cortes craneales y SNC · Corazón ISUOG 2023 · Tórax y abdomen · Columna y extremidades",
        [
            (
                "CRÁNEO Y SNC",
                "Planos transtálamico, ventricular y cerebeloso",
                "Atrio ventricular <10 mm, cisterna magna de 2 a 10 mm y cavum del septum pellucidum visible descartan anomalías mayores del SNC.",
            ),
            (
                "CORAZÓN FETAL",
                "Cuatro cámaras, tractos de salida y 3VT",
                "Situs abdominal, eje de 45°, cruce aortopulmonar y vista de tres vasos con tráquea elevan la detección de cardiopatías críticas.",
            ),
            (
                "TÓRAX Y ABDOMEN",
                "Estómago, pared ventral, riñones y vejiga",
                "Diferencia onfalocele (saco y cordón central) de gastrosquisis (paraumbilical derecha sin saco). Pelvis renal <4 mm en segundo trimestre.",
            ),
            (
                "MARCADORES",
                "Enfoque ante marcadores blandos aislados",
                "Foco ecogénico o quiste plexo coroideo aislado rara vez indican invasivo con tamizaje previo negativo; pliegue nucal >=6 mm sí alerta.",
            ),
        ],
        nota="Realiza barrido sistemático con longitud cervical cuando corresponda y deriva anomalías mayores a medicina materno-fetal.",
    )
    write_clinical_svg(
        "gyo-r3-b1-svg-invasivo-terapia-fetal",
        "Diagnóstico prenatal invasivo y terapia fetal básica",
        "BVC frente a amniocentesis · Cordocentesis · Riesgo real y microarreglos · Terapia fetal",
        [
            (
                "BVC 10–13+6 S",
                "Trofoblasto temprano y mosaicismo confinado",
                "Transabdominal o transcervical; permite diagnóstico precoz. Mosaicismo confinado a placenta obliga a confirmar con amniocentesis posterior.",
            ),
            (
                "AMNIOCENTESIS",
                "Estándar >=15 sem y pérdida 0.1–0.3 %",
                "Evitar antes de 15 sem por pie equinovaro y fuga. Aporta células fetales reales para cariotipo, microarreglos y pruebas moleculares.",
            ),
            (
                "CORDOCENTESIS",
                "Acceso vascular >=18–20 sem para anemia",
                "Punción en raíz placentaria bajo guía continua; útil en anemia grave, transfusión intrauterina o hidrops con estudio dirigido.",
            ),
            (
                "TERAPIA FETAL",
                "Láser STFF, derivaciones y espina bífida",
                "Fetoscopía láser en STFF Quintero II–IV, shunt toracoamniótico o vesicoamniótico en casos selectos y cirugía fetal de mielomeningocele.",
            ),
        ],
        nota="Toda mujer RhD negativa no sensibilizada recibe inmunoglobulina anti-D tras procedimiento invasivo; respeta asepsia y consentimiento.",
    )
    write_clinical_svg(
        "gyo-r3-b1-svg-isoinmunizacion-psv",
        "Isoinmunización materno-fetal y anemia fetal",
        "Prevención anti-D · Títulos críticos · Velocidad pico sistólica ACM · Transfusión fetal",
        [
            (
                "PROFILAXIS RhD",
                "300 mcg IM en semana 28 y <72 h posparto",
                "Cubre hasta 30 mL de sangre fetal total. Cuantificar hemorragia fetomaterna con Kleihauer-Betke para ajustar dosis adicionales.",
            ),
            (
                "TÍTULOS CRÍTICOS",
                "Coombs indirecto y excepción anti-Kell",
                "Título crítico habitual >=1:16 (o >=1:32 según laboratorio). Anti-Kell suprime eritropoyesis y exige vigilancia desde títulos menores.",
            ),
            (
                "DOPPLER PSV-ACM",
                "Ángulo cercano a 0° y corte >1.5 MoM",
                "Medir en el tercio proximal de la arteria cerebral media más cercana al transductor. Mayor a 1.5 MoM predice anemia moderada o grave.",
            ),
            (
                "TERAPIA Y PARTO",
                "Cordocentesis con transfusión intrauterina",
                "Antes de 34–35 sem con PSV-ACM >1.5 MoM, realizar transfusión O RhD negativo irradiado. Nacimiento planeado entre 35 y 38 sem.",
            ),
        ],
        nota="Un antecedente de hidrops o anemia grave previo omite esperar títulos crecientes: inicia vigilancia Doppler directa desde semana 16–18.",
    )
    write_clinical_svg(
        "gyo-r3-b1-svg-acrecion-placentaria",
        "Espectro de acreción placentaria (PAS)",
        "Riesgo por cesáreas previas · Signos ecográficos · Manejo quirúrgico · HPP 2025",
        [
            (
                "RIESGO BASAL",
                "Placenta previa más cesáreas previas",
                "El riesgo escala de 3 % sin previa a ~11 % con 1 cesárea previa, 40 % con 2 y más de 60 % con 3 o más cesáreas previas.",
            ),
            (
                "IMAGEN PRENATAL",
                "Lagunas, zona clara ausente y puentes",
                "Ecografía con Doppler color busca lagunas turbulentas, pérdida de interfase retroplacentaria, miometrio <1 mm e hipervascularidad vesical.",
            ),
            (
                "CIRUGÍA PLANEADA",
                "34+0–35+6 sem sin despegar placenta",
                "Equipo multidisciplinario en centro nivel III/IV. Histerotomía corporal alta lejos del lecho e histerectomía con placenta in situ.",
            ),
            (
                "HPP 2025 Y PTM",
                "Umbral 300/500 mL, oxitocina y TXA <3 h",
                "Activa protocolo masivo 1:1:1 temprano; oxitocina 20–40 UI/1,000 mL IV lenta y ácido tranexámico 1 g IV antes de 3 horas.",
            ),
        ],
        nota="Nunca intentes tracción ni alumbramiento manual forzado ante sospecha de acreción: precipita choque hemorrágico catastrófico.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b1-tamizaje-1t-nipt",
            "numero": 1,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Tamizaje combinado del primer trimestre y ADN fetal libre (NIPT)",
            "subtitulo": "Evaluación estandarizada entre 11+0 y 13+6 semanas, translucencia nucal y marcadores secundarios, bioquímica sérica, rendimiento y limitaciones del ADN fetal libre (cfDNA), fracción fetal, gemelares y cribado precoz de preeclampsia con AAS 150 mg",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo R3 del tamizaje cromosómico y vascular del primer trimestre: translucencia nucal, marcadores secundarios, bioquímica, ADN fetal libre, interpretación de fracción fetal y prevención de preeclampsia",
            "preguntaInicial": "Acude una primigesta de 36 años con 12+3 semanas por longitud craneocaudal de 61 mm, translucencia nucal de 3.8 mm, hueso nasal ausente y un reporte previo de ADN fetal libre de bajo riesgo con fracción fetal de 3.1 %; ¿por qué no debes tranquilizar a la paciente con ese resultado y qué conducta diagnóstica y terapéutica procede?",
            "resumen": {
                "intro": "El tamizaje del primer trimestre evolucionó de una simple detección de trisomía 21 a una plataforma integral de riesgo fetal y materno. Para el residente de tercer año de Ginecología y Obstetricia, integrar biometría precisa, bioquímica placentaria, ADN fetal libre circulante (NIPT) y cálculo de riesgo de preeclampsia evita falsas seguridades, reduce procedimientos invasivos innecesarios y orienta decisiones diagnósticas oportunas.",
                "secciones": [
                    {
                        "titulo": "Fundamentos del tamizaje combinado de 11+0 a 13+6 semanas",
                        "rotulos": [
                            "Ventana biométrica 11–14",
                            "Criterios de TN",
                            "Perfil PAPP-A / beta-hCG",
                            "Detección y límites",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b1-svg-tamizaje-nipt",
                            "Resumen visual del tamizaje combinado de primer trimestre, marcadores ecográficos secundarios, desempeño del NIPT y cribado precoz de preeclampsia con AAS nocturno.",
                        ),
                        "puntos": [
                            "El tamizaje combinado exige una longitud craneocaudal (LCC) entre 45 y 84 milímetros, correspondiente a 11+0 hasta 13+6 semanas según los estándares ISUOG 2023. Si la LCC supera 84 milímetros ya no se aplica el modelo combinado y se transita a pruebas del segundo trimestre o ADN fetal libre. Esta ecografía confirma además vitalidad, número embrionario, corionicidad temprana y anomalías mayores evidentes.",
                            "La translucencia nucal (TN) se mide en corte sagital estricto con el feto en posición neutra, cabeza y tórax ocupando casi toda la pantalla, sin hiperextensión ni flexión y diferenciando con claridad el amnios de la piel fetal. Se colocan los calibradores de borde interno a borde interno sobre el espesor máximo; un error de medio milímetro altera de forma sustancial el riesgo calculado.",
                            "Los analitos séricos se expresan en múltiplos de la mediana (MoM) ajustados por peso materno, tabaquismo, origen étnico, diabetes y reproducción asistida. En trisomía 21 suelen elevarse la beta-hCG libre (cerca de 2.0 MoM) y la TN mientras desciende la PAPP-A (alrededor de 0.5 MoM). En trisomías 18 y 13 coexisten TN aumentada con descenso marcado tanto de beta-hCG libre como de PAPP-A.",
                            "Con una tasa de falsos positivos cercana al 5 %, el tamizaje combinado detecta alrededor del 85 al 90 % de las trisomías 21 y cerca del 90 % de las trisomías 18 y 13. Más allá de las aneuploidías, una TN >=3.5 milímetros (o >p99) obliga a descartar cardiopatía congénita, síndrome genético subyacente o infección congénita incluso cuando el resultado del ADN fetal libre sea normal.",
                        ],
                    },
                    {
                        "titulo": "Marcadores ecográficos secundarios y anatomía temprana",
                        "rotulos": [
                            "Hueso nasal",
                            "Ductus y tricúspide",
                            "Riesgo con TN >=3.5",
                            "Anatomía precoz ISUOG",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Aplicación sistemática del ultrasonido obstétrico enfocado para obtener planos sagitales reproducibles, valorar anatomía precoz y documentar marcadores del primer trimestre.",
                        ),
                        "puntos": [
                            "La evaluación del hueso nasal emplea el mismo plano sagital de la TN con el transductor perpendicular al perfil fetal, distinguiendo tres líneas paralelas: piel nasal, hueso nasal más ecogénico y punta de la nariz. Su ausencia o hipoplasia ocurre en cerca del 60 % de los fetos con trisomía 21 frente al 1 a 3 % de fetos euploides, variando según ancestría materna.",
                            "El Doppler pulsado del ductus venoso requiere muestra menor de un milímetro y ángulo menor a 30 grados evitando contaminación con la vena cava inferior o hepática. Una onda a reversa multiplica el cociente de verosimilitud para aneuploidía y cardiopatías graves. Por su parte, la regurgitación tricuspídea sostenida con velocidad mayor a 60 centímetros por segundo complementa el tamizaje cardiaco temprano.",
                            "Una TN aumentada >=3.5 milímetros confiere riesgo sustancial de anomalía estructural aun con cariotipo normal o NIPT de bajo riesgo. La probabilidad de cardiopatía congénita mayor supera el 5 % en ese umbral y asciende con el espesor nucal, lo que justifica ecocardiografía fetal detallada entre 18 y 22 semanas, estudio anatómico precoz y asesoría genética para considerar microarreglos cromosómicos.",
                            "Las guías ISUOG 2023 recomiendan aprovechar la exploración de 11 a 14 semanas para un barrido anatómico mínimo: integridad craneal (descartar acrania), simetría de plexos coroideos, perfil facial, corazón en cuatro cámaras básico, cámara gástrica, pared abdominal anterior (descartar gastrosquisis u onfalocele fisiológico persistente tras semana 12), vejiga urinaria (megavejiga >7 mm) y presencia segmentaria de las cuatro extremidades.",
                        ],
                    },
                    {
                        "titulo": "ADN fetal libre (NIPT): biología, rendimiento y valor predictivo",
                        "rotulos": [
                            "Origen placentario",
                            "Sensibilidad frente a VPP",
                            "Sexuales y microdeleciones",
                            "No es diagnóstico",
                        ],
                        "puntos": [
                            "El llamado ADN fetal libre circulante (cfDNA o NIPT) procede mayoritariamente de la apoptosis del citotrofoblasto y sincitiotrofoblasto placentarios, no directamente del embrión. Se puede tomar desde las 9 a 10 semanas cumplidas. Aunque posee desempeño extraordinario para tamizaje, su origen placentario explica discordancias biológicas por mosaicismo confinado a placenta, gemelo evanescente, cromosomopatía materna o neoplasia materna oculta.",
                            "En gestaciones únicas, el NIPT alcanza sensibilidades mayores al 99 % para trisomía 21, cercanas al 96 % para trisomía 18 y alrededor del 91 % para trisomía 13, con tasas de falsos positivos menores al 0.1 %. Sin embargo, el valor predictivo positivo (VPP) depende directamente de la prevalencia basal: en una mujer de 20 años, un resultado de alto riesgo para trisomía 21 puede tener VPP cercano al 50 %, mientras que a los 40 años supera el 90 %.",
                            "Para aneuploidías de cromosomas sexuales (monosomía X, XXY, XXX, XYY), el desempeño y el VPP son sustancialmente menores, sobre todo en síndrome de Turner donde abundan los falsos positivos por mosaicismo materno relacionado con la edad. Tanto ACOG como ACMG desaconsejan ofrecer paneles amplios de microdeleciones raras de forma rutinaria por su bajísimo VPP, alta carga de ansiedad y riesgo de procedimientos invasivos innecesarios.",
                            "Tanto ACOG Practice Bulletin 226 como ACMG 2023 reiteran una regla inquebrantable: el NIPT es una prueba de tamizaje, nunca diagnóstica. Jamás debe indicarse la interrupción del embarazo ni un cambio obstétrico irreversible basándose exclusivamente en un resultado de alto riesgo en cfDNA; toda prueba positiva requiere confirmación mediante biopsia de vellosidades coriales o amniocentesis según edad gestacional y hallazgos ecográficos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 24 años obtiene resultado de alto riesgo para trisomía 13 en ADN fetal libre sin anomalías visibles en el ultrasonido de 13 semanas y solicita interrupción inmediata. ¿Cuál es la consejería correcta?",
                            "respuesta": "Explicar que el NIPT es un tamizaje y que, por baja prevalencia a su edad y especificidad menor en trisomía 13, el VPP puede ser reducido (incluso menor al 25 %). Prohibir decisiones irreversibles sin diagnóstico invasivo: recomendar amniocentesis preferentemente (para evitar mosaicismo placentario) junto con ultrasonido anatómico detallado.",
                        },
                    },
                    {
                        "titulo": "Fracción fetal, resultados no reportables y escenarios especiales",
                        "rotulos": [
                            "Fracción fetal baja",
                            "Conducta en no-call",
                            "Gemelar y evanescente",
                            "Reproducción asistida",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-genetica-farmacogenomica",
                            "Principios de genética molecular, lectura crítica del valor predictivo positivo y asesoría responsable ante resultados discordantes o no concluyentes en pruebas de ADN libre.",
                        ),
                        "puntos": [
                            "La fracción fetal representa el porcentaje de fragmentos de ADN derivados de la placenta respecto al total circulante en plasma materno y suele oscilar entre 8 y 15 % hacia la semana 12, exigiéndose habitualmente >=4 % según la plataforma. Disminuye significativamente ante edad gestacional muy temprana, obesidad materna elevada, uso de heparinas de bajo peso molecular, embarazo múltiple y ciertas aneuploidías como trisomías 18, 13 o triploidía.",
                            "Un resultado no reportable o sin llamada (no-call) por fracción fetal baja no equivale a tranquilidad: confiere un riesgo incrementado de aneuploidía (hasta 3 a 5 % en distintas series, en especial trisomías 18, 13 y triploidía). Siguiendo ACOG Practice Bulletin 226 y SMFM, debe realizarse ultrasonido anatómico detallado y ofrecer diagnóstico invasivo directo o bien una sola repetición del cfDNA si la edad gestacional aún lo permite.",
                            "En gestaciones gemelares, el NIPT mantiene sensibilidad alta para trisomía 21 (alrededor de 98 %), aunque requiere reportar corionicidad y ajustar el umbral de fracción fetal por cada feto. Está contraindicado confiar en un cfDNA cuando existió un gemelo evanescente con embrión visible reciente, pues el trofoblasto residual continúa liberando ADN anormal durante semanas y produce falsos positivos prolongados.",
                            "Cuando el embarazo proviene de fertilización asistida con ovodonación o útero subrogado, debe registrarse rigurosamente la edad de la donante para calcular el riesgo basal en el tamizaje combinado y el VPP del NIPT. También resulta indispensable notificar transfusiones recientes, trasplantes alogénicos o antecedente de neoplasia materna activa, pues el ADN exógeno o tumoral distorsiona gravemente los algoritmos bioinformáticos de lectura.",
                        ],
                    },
                    {
                        "titulo": "Alternativas bioquímicas, tamizaje integrado y cuándo omitir NIPT",
                        "rotulos": [
                            "Tamizaje cuádruple tardío",
                            "Integrado y secuencial",
                            "Invasivo directo",
                            "Asesoría no directiva",
                        ],
                        "puntos": [
                            "Si la paciente ingresa al control prenatal después de las 13+6 semanas sin haberse efectuado tamizaje previo, el marcador sérico cuádruple entre 15+0 y 22+0 semanas (alfafetoproteína, hCG total, estriol no conjugado e inhibina A) ofrece una tasa de detección cercana al 80 % para trisomía 21, y la alfafetoproteína sérica materna además tamiza defectos abiertos del tubo neural cuando el ultrasonido es limitado.",
                            "Los esquemas integrados o secuenciales combinan los datos del primer trimestre con el marcador cuádruple del segundo, alcanzando sensibilidad de hasta 94 % para trisomía 21 con falsos positivos del 5 % cuando no se dispone de NIPT universal. En hospitales públicos de México resulta fundamental conocer qué estrategia ofrece la red local y evitar duplicar múltiples tamizajes contradictorios que confundan a la paciente.",
                            "ACOG Practice Bulletin 226 subraya que existen escenarios donde debe ofrecerse diagnóstico invasivo directo (con microarreglos cromosómicos) en lugar de depender de NIPT: malformación estructural mayor en ultrasonido, TN >=3.5 milímetros (o higroma quístico), antecedente de cromosomopatía desbalanceada parental o enfermedad monogénica conocida en la familia. En esas situaciones, el cfDNA no detecta variantes submicroscópicas ni reordenamientos estructurales.",
                            "La asesoría previa y posterior al tamizaje debe ser no directiva, clara y documentada en el expediente: explicar qué patologías se buscan y cuáles quedan fuera (como defectos anatómicos, autismo o errores innatos del metabolismo), la diferencia entre riesgo estadístico y certeza diagnóstica, y las opciones reales de seguimiento sin emitir juicios personales ni presiones sobre la decisión reproductiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "En una gestante de 12+5 semanas se observa higroma quístico tabicado de 6.2 mm con edema generalizado y probable defecto septal auriculoventricular. ¿Ofrecerías NIPT o biopsia de vellosidades coriales?",
                            "respuesta": "Ofrecer directamente procedimiento invasivo (biopsia de vellosidades coriales) con análisis cromosómico y microarreglos, no NIPT, porque las anomalías estructurales y una TN >=3.5 mm elevan el riesgo de deleciones, duplicaciones y síndromes que el ADN libre estándar no detecta.",
                        },
                    },
                    {
                        "titulo": "Cribado de preeclampsia en el primer trimestre y prevención con AAS",
                        "rotulos": [
                            "Algoritmo FMF / FIGO",
                            "Factores GPC-IMSS-028-22",
                            "AAS 150 mg/noche",
                            "Alerta FDA AINEs",
                        ],
                        "puntos": [
                            "La visita de 11+0 a 13+6 semanas representa la oportunidad idónea para estratificar riesgo de preeclampsia prematura mediante el algoritmo de la Fetal Medicine Foundation (respaldado por FIGO): combina factores maternos, presión arterial media medida bilateralmente en dos ocasiones, índice de pulsatilidad medio de las arterias uterinas por Doppler y factor de crecimiento placentario (PlGF) o PAPP-A cuando no existe PlGF.",
                            "En entornos sin acceso al algoritmo biofísico completo, la guía GPC-IMSS-028-22 (2022) indica profilaxis ante >=1 factor de alto riesgo (preeclampsia previa, hipertensión crónica, diabetes pregestacional, enfermedad renal crónica, enfermedad autoinmune o embarazo múltiple) o >=2 factores moderados (nuliparidad, edad >=35 años, obesidad >=30 kg/m², intervalo intergenésico >=10 años o antecedente familiar de preeclampsia).",
                            "Siguiendo la alineación canónica institucional (GPC-IMSS-028-22, FIGO e ISSHP), la profilaxis de elección consiste en ácido acetilsalicílico (AAS) 150 mg vía oral cada noche desde la semana 12 (idealmente antes de la 16) hasta la semana 36 de gestación. Conviene reconocer que ACOG y USPSTF emplean 81 mg/día en Estados Unidos y la guía antigua IMSS-020-08 citaba 100 mg/día, pero la evidencia del ensayo ASPRE sustenta 150 mg nocturnos.",
                            "Es crucial diferenciar esta dosis baja antiagregante del uso de otros AINEs analgésicos durante el embarazo: conforme a la alerta FDA 2020, los AINEs convencionales deben evitarse desde la semana 20 por riesgo de disfunción renal fetal y oligohidramnios y están contraindicados tras la semana 30 por cierre prematuro del conducto arterioso. El calcio (1.5 a 2 g/día) complementa en poblaciones con baja ingesta dietética.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa entre tamizaje combinado y ADN fetal libre (NIPT)",
                    "columnas": ["Parámetro", "Tamizaje combinado (11–13+6 sem)", "ADN fetal libre (cfDNA / NIPT)"],
                    "filas": [
                        ["Sensibilidad trisomía 21", "~85–90 % (FP ~5 %)", ">99 % (FP <0.1 %)"],
                        ["Sensibilidad trisomía 18 / 13", "~90 % (con TN + bioquímica)", "~96 % / ~91 %"],
                        ["Carácter de la prueba", "Tamizaje estadístico", "Tamizaje (requiere confirmación invasiva)"],
                        ["Límite crítico", "Exige LCC 45–84 mm y TN certificada", "Fracción fetal >=4 %; baja VPP en jóvenes"],
                        ["Valor adicional", "Datación, corionicidad, anatomía y PE", "Sin utilidad ante malformación o TN >=3.5 mm"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar interrupción del embarazo u omitir prueba diagnóstica invasiva basándose únicamente en un NIPT de alto riesgo sin confirmación cariotípica.",
                    "Tranquilizar falsamente a una paciente con TN >=3.5 mm, higroma quístico o anomalía estructural mayor porque su NIPT resultó de bajo riesgo.",
                    "Interpretar un reporte no reportable (no-call) por fracción fetal baja como resultado normal, olvidando su mayor riesgo de trisomías 18, 13 y triploidía.",
                    "Solicitar NIPT sin registrar un gemelo evanescente reciente con polo embrionario visible, generando falsos positivos placentarios persistentes.",
                    "Retrasar el inicio de AAS 150 mg nocturnos más allá de la semana 16 en pacientes con alto riesgo de preeclampsia (GPC-IMSS-028-22 y FIGO).",
                ],
                "perlas": [
                    "El ADN fetal libre es en realidad ADN placentario circulante: el mosaicismo confinado a placenta explica la mayoría de los falsos positivos biológicos.",
                    "Con una sensibilidad idéntica >99 %, el valor predictivo positivo de un NIPT positivo cae drásticamente en mujeres jóvenes por menor prevalencia basal.",
                    "Toda translucencia nucal >=3.5 mm obliga a ecocardiografía fetal detallada y ofrecer procedimiento invasivo con microarreglos cromosómicos.",
                    "Un resultado sin llamada por baja fracción fetal exige ecografía detallada y ofrecer diagnóstico invasivo o repetición única, nunca tranquilidad automática.",
                    "No confundas los paneles amplios de microdeleciones con tamizaje validado: su VPP bajo dispara procedimientos invasivos innecesarios (ACOG PB 226 y ACMG 2023).",
                    "Aprovecha la cita de semana 12 para iniciar AAS 150 mg/día nocturnos hasta la semana 36 en toda paciente de alto riesgo de preeclampsia.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos Ginecología y Obstetricia R3 Bloque 1, Medicina Materno-Fetal y Diagnóstico Prenatal, con el tamizaje combinado del primer trimestre y el ADN fetal libre. Integrar biometría, bioquímica, NIPT y cribado vascular de preeclampsia define el estándar moderno en semana 12.",
                "puentes": [
                    "Primero revisemos la ventana de 11 a 14 semanas, los criterios estrictos de translucencia nucal y los perfiles bioquímicos clásicos.",
                    "Pasemos a los marcadores secundarios como hueso nasal, ductus venoso y flujo tricuspídeo junto con el barrido anatómico precoz ISUOG 2023.",
                    "Analicemos ahora el ADN fetal libre: su origen placentario, la diferencia entre sensibilidad y valor predictivo positivo y por qué nunca es diagnóstico.",
                    "Veamos el manejo correcto de la fracción fetal baja, los resultados no reportables y situaciones complejas como el gemelo evanescente.",
                    "Comparemos las alternativas bioquímicas tardías y precisemos cuándo corresponde saltar el NIPT para ofrecer diagnóstico invasivo directo.",
                    "Cerremos con el cribado precoz de preeclampsia y el inicio oportuno de AAS 150 mg nocturnos de la semana 12 a la 36.",
                ],
                "cierre": "Recuerda siempre esta regla de oro: el tamizaje orienta riesgo y previene preeclampsia, pero ante una TN >=3.5 mm, una malformación o un NIPT positivo, solo el procedimiento invasivo confirma.",
            },
            "tarjetas": [
                card("¿Qué rango exacto de longitud craneocaudal (LCC) exige el tamizaje combinado del primer trimestre según ISUOG 2023?", "De 45 a 84 milímetros (equivalente a 11+0 hasta 13+6 semanas de gestación); fuera de este rango se recurre a tamizaje del segundo trimestre o NIPT."),
                card("¿Cómo cambian típicamente TN, PAPP-A y beta-hCG libre en un feto con trisomía 21 frente a uno con trisomía 18 o 13?", "En trisomía 21 suben TN y beta-hCG libre y baja PAPP-A. En trisomías 18 y 13 sube la TN pero descienden tanto beta-hCG libre como PAPP-A."),
                card("A partir de qué espesor de translucencia nucal se recomienda ecocardiografía fetal y ofrecer diagnóstico invasivo aun con NIPT bajo riesgo?", "A partir de >=3.5 milímetros (o >percentila 99), por riesgo significativo de cardiopatía congénita mayor, síndromes genéticos y variantes submicroscópicas."),
                card("¿Por qué el ADN fetal libre (cfDNA / NIPT) se considera una prueba de tamizaje y nunca un estudio diagnóstico definitivo?", "Porque analiza fragmentos de ADN mayoritariamente trofoblástico (placentario); el mosaicismo confinado a placenta, gemelo evanescente o variantes maternas causan falsos positivos."),
                card("¿Cuál es la relación entre la edad materna, la prevalencia basal y el valor predictivo positivo (VPP) de un NIPT positivo para trisomía 21?", "A menor edad materna menor prevalencia y menor VPP: pese a sensibilidad >99 %, un resultado positivo a los 20 años tiene VPP ~50 % frente a >90 % a los 40 años."),
                card("¿Qué umbral mínimo de fracción fetal requieren habitualmente las plataformas de NIPT y qué factores maternos la reducen?", "Habitualmente >=4 %. La reducen la edad gestacional muy temprana, obesidad materna elevada, heparinas de bajo peso molecular, embarazo múltiple y trisomías 18/13 o triploidía."),
                card("¿Qué conducta clínica corresponde ante un resultado de NIPT «no reportable» (no-call) por fracción fetal persistentemente baja?", "No dar tranquilidad automática: existe mayor riesgo de aneuploidía (especialmente trisomías 18, 13 y triploidía). Realizar ecografía detallada y ofrecer diagnóstico invasivo o repetición única."),
                card("¿Por qué no debe confiarse en el NIPT tras el antecedente reciente de un gemelo evanescente con polo embrionario visible?", "Porque el tejido trofoblástico residual del gemelo reabsorbido continúa liberando ADN anormal durante varias semanas y genera falsos positivos prolongados."),
                card("¿Qué recomiendan ACOG PB 226 y ACMG 2023 respecto al tamizaje rutinario de microdeleciones amplias mediante NIPT?", "Desaconsejan su aplicación rutinaria en población general debido a su muy bajo valor predictivo positivo, alta tasa de falsos positivos y riesgo de invasivos innecesarios."),
                card("¿Qué marcadores ecográficos secundarios entre semanas 11 y 14 refinan el riesgo de aneuploidía y cardiopatía congénita?", "Ausencia o hipoplasia del hueso nasal, onda a reversa en el ductus venoso y regurgitación tricuspídea sostenida (>60 cm/s)."),
                card("¿Qué alternativa bioquímica se ofrece entre semanas 15+0 y 22+0 cuando se perdió la ventana del tamizaje combinado y no hay NIPT?", "El marcador sérico cuádruple (alfafetoproteína, hCG total, estriol no conjugado e inhibina A), con sensibilidad cercana al 80 % para trisomía 21."),
                card("¿Cuál es la dosis canónica, horario e intervalo gestacional de AAS para prevenir preeclampsia según GPC-IMSS-028-22 y FIGO?", "150 mg vía oral cada noche desde la semana 12 (antes de la 16) hasta la semana 36 de gestación (mientras ACOG/USPSTF indican 81 mg/día)."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una primigesta de 22 años solicita asesoría sobre su NIPT tomado a las 11 semanas, que reporta alto riesgo para trisomía 21. El ultrasonido muestra LCC de 58 mm y TN de 1.7 mm sin anomalías aparentes. ¿Cuál es la explicación correcta respecto al VPP?",
                    [
                        ("Como la sensibilidad supera el 99 %, la probabilidad real de trisomía 21 en este feto es exactamente del 99.9 %", False, "Confunde sensibilidad con valor predictivo positivo; la baja prevalencia a los 22 años reduce sustancialmente el VPP."),
                        ("El valor predictivo positivo es considerablemente menor en mujeres jóvenes por baja prevalencia basal, por lo que debe confirmarse con procedimiento invasivo", True, "Exacto: un NIPT positivo nunca es diagnóstico y en edades tempranas puede tener VPP cercano al 50 %, exigiendo confirmación cariotípica."),
                        ("El resultado debe descartarse de inmediato como error de laboratorio sin ofrecer estudios adicionales", False, "Un alto riesgo en NIPT no puede ignorarse sin ofrecer confirmación diagnóstica invasiva."),
                        ("La sensibilidad del NIPT solo aplica para mayores de 35 años, por lo que nunca debió ofrecerse", False, "ACOG PB 226 y ACMG 2023 respaldan ofrecer NIPT a todas las gestantes sin importar edad."),
                    ],
                ),
                preg(
                    2,
                    "Acude una paciente de 12+4 semanas con obesidad grado III (IMC 42) cuyo NIPT reportó «no reportable» (no-call) por fracción fetal de 2.4 %. ¿Qué interpretación y conducta son correctas?",
                    [
                        ("Considerar el resultado como equivalente a bajo riesgo porque la obesidad solo diluye los resultados normales", False, "Un resultado no-call se asocia con mayor riesgo de trisomías 18, 13 y triploidía; nunca equivale a tranquilidad."),
                        ("Iniciar esteroides antenatales inmediatos para aumentar la fracción fetal en dos semanas", False, "Los esteroides no están indicados ni modifican el diagnóstico prenatal de aneuploidía."),
                        ("Explicar el riesgo aumentado de aneuploidía, efectuar ecografía anatómica detallada y ofrecer diagnóstico invasivo directo o una sola repetición del cfDNA", True, "Correcto: ACOG PB 226 advierte sobre el riesgo basal elevado ante resultados no reportables y recomienda estudio anatómico más invasivo o repetición única."),
                        ("Solicitar únicamente biometría hemática y repetir el tamizaje hasta la semana 30", False, "Postergar hasta la semana 30 impide consejería y diagnóstico oportunos."),
                    ],
                ),
                preg(
                    3,
                    "En el ultrasonido de 12+6 semanas (LCC 64 mm) de una gestante de 30 años observas translucencia nucal de 4.6 mm con tabicaciones y piel edematosa. Previamente se tomó un NIPT que resultó de bajo riesgo. ¿Cuál es el paso correcto?",
                    [
                        ("Dar seguimiento habitual en segundo nivel porque el NIPT descarta cualquier enfermedad fetal grave", False, "El NIPT no detecta cardiopatías aisladas ni múltiples síndromes genéticos o microdeleciones asociadas a TN >=3.5 mm."),
                        ("Ofrecer procedimiento invasivo directo con microarreglos cromosómicos y programar ecocardiografía fetal detallada", True, "Exacto: una TN >=3.5 mm o higroma quístico confiere alto riesgo estructural y genético no detectable por NIPT."),
                        ("Repetir el tamizaje bioquímico cuádruple en semana 16 como única acción adicional", False, "El tamizaje bioquímico es inferior frente a una anomalía estructural mayor que ya indica diagnóstico invasivo."),
                        ("Administrar furosemida materna para reducir el edema nucal fetal", False, "No existe terapia farmacológica materna para revertir la TN aumentada."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál es el patrón clásico del tamizaje combinado de primer trimestre (TN, beta-hCG libre y PAPP-A) sugestivo de trisomía 18?",
                    [
                        ("TN disminuida, beta-hCG libre elevada y PAPP-A elevada", False, "No corresponde a ningún patrón típico de trisomía."),
                        ("TN aumentada, beta-hCG libre muy elevada y PAPP-A normal", False, "La beta-hCG elevada caracteriza a trisomía 21, no a trisomía 18."),
                        ("TN aumentada, beta-hCG libre baja y PAPP-A baja", True, "Correcto: en trisomías 18 y 13 coexisten TN aumentada con marcado descenso tanto de beta-hCG libre como de PAPP-A."),
                        ("TN normal, beta-hCG libre normal y PAPP-A superior a 2.5 MoM", False, "Patrón compatible con embarazo sin riesgo cromosómico elevado."),
                    ],
                ),
                preg(
                    5,
                    "Una gestante de 11+5 semanas con embarazo logrado por transferencia embrionaria inicialmente doble presenta ahora un feto vivo de 49 mm y un saco contiguo con embrión sin actividad cardiaca reabsorbiéndose. ¿Por qué conviene preferir tamizaje combinado sobre NIPT?",
                    [
                        ("Porque el embrión sin latido continúa liberando ADN placentario que eleva falsos positivos en NIPT durante semanas", True, "Exacto: el gemelo evanescente es una causa reconocida de discordancia biológica y falsos positivos prolongados en cfDNA."),
                        ("Porque el NIPT no puede extraer ADN materno en presencia de dos sacos gestacionales", False, "El problema es la contaminación con ADN trofoblástico del gemelo evanescente, no la técnica de extracción."),
                        ("Porque la presencia de gemelo evanescente vuelve innecesaria la medición de TN", False, "La TN y marcadores ecográficos del feto vivo siguen siendo sumamente útiles."),
                        ("Porque los fetos sobrevivientes nunca tienen riesgo de trisomía", False, "El riesgo cromosómico del feto vivo persiste intacto."),
                    ],
                ),
                preg(
                    6,
                    "Durante el tamizaje de 12 semanas, una paciente presenta presión arterial media elevada, índice de pulsatilidad uterino >p95 y antecedente de preeclampsia grave en su embarazo previo. ¿Qué esquema profiláctico corresponde según GPC-IMSS-028-22 y FIGO?",
                    [
                        ("AAS 150 mg vía oral cada noche desde la semana 12 hasta la semana 36", True, "Correcto: la dosis canónica de 150 mg nocturnos iniciada idealmente antes de la semana 16 reduce significativamente la preeclampsia pretérmino."),
                        ("AAS 500 mg cada 8 horas durante todo el embarazo", False, "Dosis antiinflamatoria excesiva con riesgo de sangrado y cierre ductal."),
                        ("Indometacina 25 mg cada 12 horas desde la semana 20 hasta la 34", False, "Alerta FDA 2020: AINEs causan oligohidramnios desde semana 20 y cierre ductal tras semana 30."),
                        ("Ninguna profilaxis hasta que la presión arterial supere 140/90 mmHg", False, "Esperar a la hipertensión manifiesta pierde la ventana preventiva placentaria."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál de los siguientes hallazgos en el Doppler pulsado del ductus venoso entre 11+0 y 13+6 semanas aumenta significativamente el riesgo de aneuploidía y cardiopatía congénita?",
                    [
                        ("Flujo anterógrado continuo con onda a positiva", False, "Representa el patrón fisiológico normal del ductus venoso fetal."),
                        ("Onda a ausente o reversa medida con ángulo <30° y muestra <1 mm", True, "Exacto: la onda a reversa en el ductus venoso traduce disfunción diastólica o aumento de poscarga derecha y es un marcador secundario mayor."),
                        ("Velocidad pico sistólica mayor a 15 cm/s con onda a positiva", False, "No constituye criterio de anormalidad aislado."),
                        ("Ausencia de flujo umbilical venoso sistólico", False, "Hallazgo distinto y no aplicable a la evaluación clásica del ductus venoso."),
                    ],
                ),
                preg(
                    8,
                    "¿Qué técnica asegura una medición confiable de la translucencia nucal en la exploración de 11+0 a 13+6 semanas?",
                    [
                        ("Cortar en plano axial oblicuo con el cuello fetal en hiperextensión máxima", False, "La hiperextensión aumenta falsamente la TN y el plano axial es incorrecto."),
                        ("Medir de borde externo a borde externo incluyendo intencionalmente el amnios", False, "Incluir el amnios sobreestima gravemente la medida."),
                        ("Corte sagital medio con posición neutra, magnificación adecuada y calibradores de borde interno a borde interno diferenciando el amnios", True, "Correcto: los criterios estrictos de calidad ISUOG/FMF garantizan reproducibilidad y precisión en el cálculo de riesgo."),
                        ("Aplicar la medición solo cuando la LCC supere 90 milímetros", False, "Más allá de 84 mm ya se salió de la ventana validada para TN."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Translucencia nucal aumentada con NIPT previo no concluyente",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en consulta de alto riesgo a una mujer de 35 años con obesidad (IMC 36) y 12+5 semanas por LCC de 63 mm. Trae un NIPT externo reportado como «no reportable» por fracción fetal de 2.8 % y antecedente de preeclampsia prematura previa. En tu ultrasonido mides una TN de 4.1 mm con hueso nasal ausente y onda a reversa en ductus venoso. ¿Cuál es tu prioridad inicial?",
                        "opciones": [
                            {"t": "Tranquilizarla asegurando que el fallo del NIPT se debe solo a su IMC y citarla en semana 28", "ok": False, "ir": "n1", "fb": "Error crítico: TN de 4.1 mm con marcadores alterados y no-call elevan enormemente el riesgo cromosómico y estructural."},
                            {"t": "Explicar el riesgo aumentado, ofrecer diagnóstico invasivo con microarreglos cromosómicos (biopsia de vellosidades coriales) y no depender de repetir el NIPT", "ok": True, "ir": "n2", "fb": "Excelente criterio R3: la TN >=3.5 mm con marcadores anormales y no-call justifica directamente estudio invasivo y microarreglos."},
                            {"t": "Programar interrupción inmediata con base en la TN aislada sin confirmación genética", "ok": False, "ir": "n1", "fb": "Nunca se toman decisiones irreversibles sin confirmación diagnóstica invasiva."},
                        ],
                    },
                    "n2": {
                        "texto": "La paciente acepta consejería genética y pregunta qué otra evaluación fetal y qué prevención materna debe iniciarse en esta misma consulta de semana 12+5.",
                        "opciones": [
                            {"t": "Iniciar AAS 150 mg vía oral cada noche hasta la semana 36 (GPC-IMSS-028-22) y programar ecocardiografía fetal detallada a las 18–22 semanas", "ok": True, "ir": "n3", "fb": "Correcto: cubres prevención de preeclampsia prematura y cribado cardiaco ante TN >=3.5 mm."},
                            {"t": "Esperar a la semana 22 para iniciar indometacina profiláctica diaria", "ok": False, "ir": "n2", "fb": "Los AINEs no previenen preeclampsia y acarrean riesgo de oligohidramnios desde semana 20 (FDA 2020)."},
                            {"t": "Omitir ecocardiografía porque un cariotipo normal descarta al 100 % las cardiopatías", "ok": False, "ir": "n2", "fb": "Aun con cariotipo normal, la TN >=3.5 mm conlleva riesgo importante de cardiopatía congénita."},
                        ],
                    },
                    "n3": {
                        "texto": "Al planear la biopsia de vellosidades coriales verificas que la paciente es O RhD negativa sin anticuerpos irregulares (Coombs indirecto negativo). ¿Qué medida de seguridad materna completas tras el procedimiento?",
                        "opciones": [
                            {"t": "No requiere profilaxis anti-D porque el procedimiento se efectúa antes de las 14 semanas", "ok": False, "ir": "n3", "fb": "Todo procedimiento invasivo fetal en mujer RhD negativa no sensibilizada exige profilaxis anti-D."},
                            {"t": "Administrar profilaxis con inmunoglobulina anti-D intramuscular tras el procedimiento y documentar consentimiento informado y seguimiento de resultados", "ok": True, "ir": "fin", "fb": "Conducta completa y segura: previenes aloinmunización RhD y cierras adecuadamente el proceso diagnóstico."},
                            {"t": "Administrar AAS 500 mg cada 6 horas durante siete días para evitar cólicos", "ok": False, "ir": "n3", "fb": "Dosis antiinflamatoria inapropiada que eleva riesgo de sangrado."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la ruta diagnóstica y preventiva del primer trimestre: manejo de NIPT no reportable con TN >=3.5 mm, indicación de BVC con microarreglos, AAS 150 mg nocturnos, ecocardiografía fetal y profilaxis anti-D.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 226 — Screening for Fetal Chromosomal Abnormalities", "anio": 2020, "url": "https://doi.org/10.1097/AOG.0000000000004084"},
                {"nombre": "ISUOG Practice Guidelines — Performance of the 11–14-Week Ultrasound Scan", "anio": 2023, "url": "https://doi.org/10.1002/uog.26106"},
                {"nombre": "ACMG Evidence-Based Clinical Guideline — Noninvasive Prenatal Screening (NIPS)", "anio": 2023, "url": "https://doi.org/10.1016/j.gim.2022.11.004"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b1-usg-estructural-malformaciones",
            "numero": 2,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Ultrasonido estructural del segundo trimestre y malformaciones fetales",
            "subtitulo": "Protocolo sistemático ISUOG 2022 entre 18 y 22 semanas, planos craneales y neurosonografía básica, tamizaje cardiaco avanzado ISUOG 2023, anomalías torácicas, abdominales y nefrourológicas, columna y extremidades, y manejo de marcadores blandos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mapa anatómico del ultrasonido estructural de 18 a 22 semanas: planos cerebrales, cinco vistas cardiacas ISUOG 2023, defectos de pared abdominal, dilatación pielocalicial, defectos de tubo neural y reinterpretación de marcadores blandos",
            "preguntaInicial": "Durante un ultrasonido estructural a las 20+2 semanas observas imagen quística abdominal que desplaza el estómago al tórax izquierdo con dextroposición cardiaca, y además dudas si el cavum del septum pellucidum está presente; ¿qué cortes adicionales realizas para caracterizar ambos hallazgos y cómo orientas el pronóstico y la referencia?",
            "resumen": {
                "intro": "El ultrasonido estructural del segundo trimestre, idealmente realizado entre 18+0 y 22+0 semanas, constituye el eje anatómico del cuidado prenatal moderno. Para el residente de tercer año, dominar los planos obligatorios ISUOG 2022 y el tamizaje cardiaco 2023 permite detectar malformaciones críticas con impacto directo en el nacimiento, evitar alarmas innecesarias ante marcadores blandos aislados y coordinar referencia oportuna.",
                "secciones": [
                    {
                        "titulo": "Evaluación sistemática del cráneo, cerebro y cara fetal",
                        "rotulos": [
                            "Planos cerebrales ISUOG",
                            "Ventriculomegalia",
                            "Fosa posterior",
                            "Perfil facial",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b1-svg-usg-estructural",
                            "Síntesis operativa del ultrasonido estructural del segundo trimestre: planos craneales, tamizaje cardiaco ISUOG 2023, defectos toracoabdominales y marcadores blandos.",
                        ),
                        "puntos": [
                            "La guía ISUOG 2022 establece tres cortes axiales craneales obligatorios: plano transventricular (evalúa atrio del ventrículo lateral y plexos coroideos), plano transtálamico (mide diámetro biparietal y circunferencia cefálica y verifica cavum del septum pellucidum y tálamos) y plano transcerebeloso (mide diámetro transcerebeloso, vermis y cisterna magna). La ausencia del cavum del septum pellucidum alerta sobre agenesia del cuerpo calloso o displasia septo-óptica.",
                            "El atrio ventricular normal mide menos de 10 milímetros en cualquier edad gestacional durante la segunda mitad del embarazo. Se clasifica en ventriculomegalia leve de 10 a 12 milímetros, moderada de 13 a 15 milímetros y grave cuando supera 15 milímetros. Toda ventriculomegalia confirmada obliga a neurosonografía fetal detallada, resonancia magnética selectiva, estudio genético con microarreglos y tamizaje infeccioso para citomegalovirus y toxoplasma.",
                            "La cisterna magna normal mide entre 2 y 10 milímetros. Una cisterna magna borrada (<2 mm) junto con abombamiento frontal («signo del limón») y curvatura anterior del cerebelo («signo del plátano») obligan a explorar toda la columna para descartar espina bífida abierta (malformación de Chiari tipo II). En contraste, una cisterna magna >10 milímetros sugiere megacisterna magna, quiste aracnoideo o anomalía del espectro Dandy-Walker.",
                            "El barrido facial incluye ambas órbitas con cristalinos, perfil sagital (evaluando hueso nasal y descartando micrognatia), corte coronal de labio superior e intacto y fosa nasal bilateral. La fisura labial y palatina es el defecto craneofacial más frecuente; cuando se acompaña de otras anomalías o micrognatia marcada se eleva la sospecha de síndromes genéticos como deleción 22q11.2 o secuencia de Pierre Robin.",
                        ],
                    },
                    {
                        "titulo": "Tamizaje cardiaco fetal avanzado (ISUOG 2023)",
                        "rotulos": [
                            "Situs y 4 cámaras",
                            "Tractos de salida",
                            "Tres vasos y tráquea",
                            "Indicación de eco",
                        ],
                        "puntos": [
                            "Las cardiopatías congénitas figuran entre las malformaciones mayores más frecuentes y muchas carecen de factores de riesgo previos. El protocolo ISUOG 2023 inicia confirmando situs visceral (estómago y aorta descendente a la izquierda, vena cava inferior anterior y derecha) y el corte de cuatro cámaras: corazón ocupando un tercio del tórax, eje cardiaco de 45 grados hacia la izquierda y tamaño simétrico de ventrículos y aurículas.",
                            "Evaluar únicamente cuatro cámaras omite la mayoría de las anomalías conotruncales graves como transposición de grandes arterias, tetralogía de Fallot y tronco arterioso. Por ello son obligatorios los tractos de salida: el izquierdo verifica continuidad septoaórtica sin cabalgamiento del tabique, y el derecho confirma la arteria pulmonar emergiendo del ventrículo derecho y cruzándose perpendicularmente sobre la aorta ascendente.",
                            "El barrido cefálico culmina en la vista de tres vasos (pulmonar, aorta y cava superior en tamaño decreciente y alineación oblicua) y la vista de tres vasos con tráquea (3VT), que muestra los arcos aórtico y ductal formando una «V» a la izquierda de la tráquea con flujo anterógrado idéntico en Doppler color. Una «U» vascular delata arco aórtico derecho con posible anillo vascular.",
                            "La ecocardiografía fetal especializada se indica ante TN >=3.5 mm, sospecha en el tamizaje básico, diabetes pregestacional, lupus con anticuerpos anti-Ro o anti-La (riesgo de bloqueo auriculoventricular), antecedente familiar de primer grado, gemelos monocoriónicos o exposición a teratógenos. Un estudio normal reduce drásticamente el riesgo, pero no excluye comunicación interventricular pequeña, estenosis leves ni coartación evolutiva tardía.",
                        ],
                    },
                    {
                        "titulo": "Anomalías torácicas y malformaciones de la pared abdominal",
                        "rotulos": [
                            "Hernia diafragmática",
                            "Onfalocele vs gastrosquisis",
                            "Atresias digestivas",
                            "Intestino hiperecogénico",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Integración ecográfica de cavidades toracoabdominales fetales: evaluación de eje cardiaco, cámara gástrica, inserción del cordón y valoración dinámica del líquido amniótico.",
                        ),
                        "puntos": [
                            "En el tórax se descarta desplazamiento mediastinal y masas ecogénicas o quísticas. La hernia diafragmática congénita izquierda suele mostrar el estómago o asas intestinales dentro del hemitórax con corazón desviado a la derecha; su pronóstico se estima con la relación pulmón-cabeza observada/esperada (o/e LHR) y la posición hepática. La malformación congénita de vía aérea pulmonar (CPAM) requiere medir la razón de volumen CPAM para prever hidrops.",
                            "Los defectos de la pared anterior deben distinguirse con precisión por su riesgo genético opuesto. El onfalocele es central, cubierto por membrana peritoneal con inserción del cordón umbilical en el ápice del saco, y presenta alta asociación con aneuploidías (trisomías 18 y 13) y síndromes como Beckwith-Wiedemann. La gastrosquisis suele ser paraumbilical derecha, sin saco protector, con asas libres en líquido y riesgo cromosómico basal bajo.",
                            "La visualización de la cámara gástrica normal junto con polihidramnios orienta hacia obstrucciones digestivas altas. El signo de «doble burbuja» (estómago y bulbo duodenal dilatados) es clásico de atresia duodenal y hasta un tercio se asocia con trisomía 21. Un estómago persistentemente ausente o muy pequeño acompañado de polihidramnios debe alertar sobre atresia esofágica con o sin fístula traqueoesofágica.",
                            "El intestino hiperecogénico se define estrictamente cuando su ecogenicidad iguala o supera la del hueso ilíaco adyacente con ganancia baja. Aunque a menudo es transitorio o refleja deglución de sangre intraamniótica, obliga a descartar restricción del crecimiento fetal precoz, aneuploidía (trisomía 21), fibrosis quística (mediante cribado parental) e infección congénita por citomegalovirus antes de considerarlo un hallazgo benigno.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un ultrasonido de 19+5 semanas detectas asas intestinales flotando libres en el líquido amniótico a la derecha de una inserción umbilical normal, sin membrana envolvente. ¿Qué diagnóstico corresponde y qué consejería genética brindas?",
                            "respuesta": "Gastrosquisis. Se asocia a bajo riesgo de aneuploidías cromosómicas frente al onfalocele, pero requiere vigilancia de crecimiento fetal, dilatación intestinal y nacimiento en centro terciario con cirugía pediátrica para reparación neonatal oportuna.",
                        },
                    },
                    {
                        "titulo": "Sistema nefrourológico, columna vertebral y displasias esqueléticas",
                        "rotulos": [
                            "Sistema UTD",
                            "Agenesia y LUTO",
                            "Columna en 3 planos",
                            "Displasias esqueléticas",
                        ],
                        "puntos": [
                            "El sistema UTD estandariza la dilatación renal prenatal: en el segundo trimestre (16–27 sem) un diámetro anteroposterior de la pelvis renal <4 milímetros es normal, de 4 a <7 milímetros indica riesgo bajo (UTD A1) que requiere seguimiento en tercer trimestre, y >=7 milímetros (o dilatación calicial, uréter visible o parénquima adelgazado) define mayor riesgo (UTD A2–3) que amerita vigilancia especializada posnatal.",
                            "La ausencia de ambos riñones con vejiga persistentemente vacía y anhidramnios configura agenesia renal bilateral y secuencia de Potter, generalmente incompatible con la vida por hipoplasia pulmonar severa. En fetos masculinos, megavejiga persistente de pared engrosada con «signo de la cerradura» en uretra posterior y oligohidramnios apunta a válvulas uretrales posteriores, entidad en la que algunos centros seleccionan candidatos para derivación vesicoamniótica.",
                            "La columna vertebral debe evaluarse en los tres planos ortogonales (sagital, coronal y axial) desde la región cervical hasta el sacro buscando continuidad de la piel dorsal y paralelismo de los centros de osificación posteriores. Un defecto abierto del tubo neural suele asociarse con pérdida del contorno cutáneo, divergencia vertebral y signos intracraneales en fosa posterior, además de elevación de alfafetoproteína sérica materna.",
                            "En el esqueleto se verifica presencia, simetría, mineralización y alineación de los tres segmentos de cada extremidad, junto con la longitud femoral. Un fémur menor a percentila 5 aislado suele reflejar variación constitucional o restricción temprana placentaria; sin embargo, fémur marcadamente corto (<-3 o -4 desviaciones estándar), arqueamiento, fracturas, tórax estrecho en campana o hipomineralización craneal orientan hacia displasia esquelética (tanatofórica, osteogénesis imperfecta o acondroplasia).",
                        ],
                    },
                    {
                        "titulo": "Placenta, cordón, líquido amniótico y evaluación cervical",
                        "rotulos": [
                            "Placenta y vasa previa",
                            "Arteria umbilical única",
                            "Líquido amniótico",
                            "Longitud cervical",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico estructurado ante hallazgos ecográficos inesperados: integrar probabilidad previa, signos asociados y estudio confirmatorio dirigido.",
                        ),
                        "puntos": [
                            "Toda exploración estructural reporta ubicación placentaria y distancia del borde inferior al orificio cervical interno (OCI). Se habla de placenta de inserción baja cuando dista <=20 milímetros del OCI y de placenta previa cuando lo cubre; ambas exigen reevaluación hacia la semana 32. Conviene identificar inserción velamentosa del cordón o lóbulo succenturiato, aplicando Doppler color sobre el OCI para descartar vasa previa letal.",
                            "La arteria umbilical única (dos vasos en lugar de tres) ocurre en cerca del 0.5 a 1 % de las gestaciones y se observa mejor rodeando la vejiga fetal con Doppler color. Cuando es aislada tras un estructural y ecocardiografía cuidadosos, el riesgo de aneuploidía es bajo, aunque se justifica vigilar el crecimiento fetal en el tercer trimestre por incremento discreto de restricción del crecimiento.",
                            "El líquido amniótico se cuantifica mediante bolsillo vertical máximo (BVM; normal de 2 a 8 cm) o índice de líquido amniótico (ILA; normal de 5 a 24 cm). El oligohidramnios (BVM <2 cm) obliga a descartar ruptura prematura de membranas, patología renal fetal o insuficiencia placentaria grave (además de exposición a AINEs tras semana 20 por alerta FDA 2020); el polihidramnios (BVM >8 cm) exige descartar diabetes, obstrucción digestiva o aneuploidía.",
                            "La evaluación de la longitud cervical por vía transvaginal entre 18 y 24 semanas identifica cuellos cortos <=25 milímetros en gestaciones únicas asintomáticas, permitiendo iniciar progesterona vaginal micronizada (200 mg cada noche hasta 36+6 sem) para reducir parto pretérmino. Con antecedente previo espontáneo y acortamiento cervical <25 mm antes de semana 24, se evalúa además cerclaje cervical indicado por ultrasonido.",
                        ],
                    },
                    {
                        "titulo": "Interpretación moderna de marcadores blandos y consejería clínica",
                        "rotulos": [
                            "Marcadores benignos",
                            "Pliegue >=6 y hueso nasal",
                            "Integración con NIPT",
                            "Consejería empática",
                        ],
                        "puntos": [
                            "Los llamados marcadores blandos son variantes anatómicas transitorias presentes también en fetos sanos. De acuerdo con SMFM Consult Series 57 y ACOG, cuando un foco ecogénico intracardiaco, un quiste simple del plexo coroideo o una leve ectasia pielocalicial aparecen de forma estrictamente aislada en una paciente con tamizaje combinado o NIPT previo de bajo riesgo, NO justifican procedimiento invasivo ni mayor ansiedad materna.",
                            "Por el contrario, ciertos marcadores conservan mayor peso estadístico incluso de manera aislada: el engrosamiento del pliegue nucal >=6 milímetros entre 15 y 22 semanas, la ausencia o hipoplasia del hueso nasal y el intestino hiperecogénico grado 3. Ante cualquiera de ellos, si no existe NIPT reciente se ofrece ADN fetal libre o asesoría para valorar diagnóstico invasivo según el riesgo acumulado y preferencias de la paciente.",
                            "Cuando existen dos o más marcadores blandos simultáneos (o cualquiera asociado a anomalía estructural mayor), el abordaje cambia por completo: debe realizarse evaluación anatómica terciaria y ofrecer estudio genético invasivo con microarreglos cromosómicos. La era del NIPT eliminó la práctica antigua de aplicar razones de verosimilitud sobre un cribado ya negativo de ADN libre para trisomía 21.",
                            "Al comunicar hallazgos inesperados o anomalías mayores, el residente debe emplear lenguaje claro, compasivo y objetivo sin jerga técnica brusca, confirmar comprensión, evitar culpabilización y entregar un plan escrito de referencia a medicina materno-fetal, genética, cardiología o cirugía pediátrica. Un informe estructurado con imágenes archivadas protege la continuidad clínica y la seguridad médico-legal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 26 años con NIPT previo de bajo riesgo acude a su estructural de 20 semanas donde el único hallazgo es un foco ecogénico puntual en el ventrículo izquierdo sin anomalía cardiaca. ¿Cuál es la conducta recomendada?",
                            "respuesta": "Informar que es un marcador blando aislado sin repercusión funcional cardiaca; dado que ya cuenta con NIPT de bajo riesgo, no se recomienda repetir NIPT, indicar amniocentesis ni solicitar ecocardiografía fetal adicional por ese solo hallazgo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Cortes biométricos clave del ultrasonido estructural (18–22 semanas)",
                    "columnas": ["Estructura anatómica", "Rango normal", "Umbral de alerta / referencia"],
                    "filas": [
                        ["Atrio ventricular cerebral", "<10 mm", "10–12 leve; 13–15 moderada; >15 grave"],
                        ["Cisterna magna", "2–10 mm", "<2 mm (espina bífida) o >10 mm (fosa posterior)"],
                        ["Pliegue nucal (15–22 sem)", "<6 mm", ">=6 mm (marcador de mayor peso)"],
                        ["Pelvis renal (16–27 sem)", "<4 mm", "4–<7 mm UTD A1; >=7 mm UTD A2–3"],
                        ["Bolsillo vertical máximo", "2–8 cm", "<2 cm oligo; >8 cm polihidramnios"],
                        ["Distancia placentaria al OCI", ">20 mm", "<=20 mm inserción baja; Doppler por vasa previa"],
                        ["Longitud cervical (18–24 sem)", ">25 mm", "<=25 mm progesterona vaginal 200 mg/noche"],
                    ],
                },
                "banderas_rojas": [
                    "Limitar el tamizaje cardiaco al corte de cuatro cámaras sin evaluar tractos de salida ni vista de tres vasos y tráquea (ISUOG 2023).",
                    "Indicar amniocentesis innecesaria por un foco ecogénico intracardiaco o quiste de plexo coroideo aislado tras un NIPT de bajo riesgo.",
                    "Omitir la búsqueda de signos de Chiari II en la fosa posterior ante una cisterna magna borrada (<2 mm) o pasar por alto la columna.",
                    "Confundir onfalocele (saco central con alto riesgo cromosómico) con gastrosquisis (asas libres paraumbilicales derechas de bajo riesgo genético).",
                    "Dejar sin Doppler color sobre el orificio cervical interno una placenta de inserción baja o inserción velamentosa del cordón (riesgo de vasa previa).",
                ],
                "perlas": [
                    "El cavum del septum pellucidum visible descarta la mayoría de las formas graves de agenesia del cuerpo calloso y displasia septo-óptica.",
                    "Las vistas de tractos de salida y tres vasos con tráquea (3VT) elevan drásticamente la detección de anomalías conotruncales y arcos aórticos anormales.",
                    "El onfalocele obliga a ofrecer cariotipo/microarreglos por su alta asociación cromosómica; en gastrosquisis aislada el riesgo cromosómico es basal.",
                    "Una pelvis renal de 4 a <7 mm en segundo trimestre (UTD A1) se reevalúa en tercer trimestre; >=7 mm requiere seguimiento urológico especializado.",
                    "La «doble burbuja» con polihidramnios orienta a atresia duodenal y se asocia con trisomía 21 en aproximadamente un tercio de los casos.",
                    "Ante oligohidramnios sin RPM ni malformación renal, interroga siempre exposición reciente a AINEs desde la semana 20 (alerta FDA 2020).",
                ],
            },
            "guion": {
                "entrada": "Continuamos en Medicina Materno-Fetal con el ultrasonido estructural del segundo trimestre entre 18 y 22 semanas. Este estudio es la piedra angular anatómica del embarazo y exige una secuencia mental ordenada para no omitir defectos críticos.",
                "puentes": [
                    "Empecemos en el cráneo y cerebro revisando los tres cortes axiales ISUOG 2022, ventriculomegalia, fosa posterior y perfil facial.",
                    "Avancemos al tamizaje cardiaco actualizado ISUOG 2023: por qué cuatro cámaras no bastan y cómo integrar tractos de salida y tres vasos con tráquea.",
                    "Revisemos tórax y abdomen, diferenciando con claridad hernia diafragmática, onfalocele, gastrosquisis e intestino hiperecogénico.",
                    "Pasemos al sistema nefrourológico con la clasificación UTD, la columna en tres planos y el reconocimiento temprano de displasias esqueléticas.",
                    "Completemos la exploración con placenta, cordón, líquido amniótico, sospecha de vasa previa y longitud cervical transvaginal.",
                    "Cerremos interpretando marcadores blandos en la era del NIPT para evitar tanto omisiones graves como procedimientos invasivos innecesarios.",
                ],
                "cierre": "La sistemática derrota al olvido: verifica cada plano obligatorio, integra el contexto previo de tamizaje y refiere con oportunidad las malformaciones complejas a un centro terciario.",
            },
            "tarjetas": [
                card("¿Cuáles son los tres planos axiales craneales obligatorios en el ultrasonido estructural según ISUOG 2022?", "Plano transventricular (atrio <10 mm), plano transtálamico (DBP, CC y cavum del septum pellucidum) y plano transcerebeloso (cerebelo y cisterna magna de 2–10 mm)."),
                card("¿Cómo se clasifica la ventriculomegalia fetal según el diámetro del atrio del ventrículo lateral?", "Normal <10 mm; ventriculomegalia leve 10–12 mm; moderada 13–15 mm; y grave >15 mm, obligando a neurosonografía, microarreglos y tamizaje infeccioso."),
                card("¿Qué tríada intracraneal en la fosa posterior obliga a descartar espina bífida abierta (Chiari tipo II)?", "Cisterna magna obliterada (<2 mm), curvatura anterior del cerebelo («signo del plátano») y abombamiento de huesos frontales («signo del limón»)."),
                card("Según ISUOG 2023, ¿qué cortes cardiacos adicionales a cuatro cámaras son obligatorios para detectar anomalías conotruncales?", "Tracto de salida izquierdo (continuidad septoaórtica), tracto de salida derecho (cruce pulmonar sobre aorta), vista de tres vasos y vista de tres vasos con tráquea (3VT)."),
                card("¿Qué diferencia anatómica y genética principal separa al onfalocele de la gastrosquisis?", "El onfalocele es central, con saco y cordón en el ápice, y alta asociación a aneuploidías. La gastrosquisis suele ser paraumbilical derecha, sin saco, con riesgo cromosómico basal."),
                card("¿Qué anomalía digestiva y qué cromosomopatía se asocian típicamente con el signo de «doble burbuja» y polihidramnios?", "Atresia duodenal, que se asocia hasta en aproximadamente un tercio de los casos con trisomía 21."),
                card("En el segundo trimestre (16–27 sem), ¿qué cortes de diámetro anteroposterior de pelvis renal definen normal, UTD A1 y UTD A2–3?", "Normal <4 mm; UTD A1 (bajo riesgo) de 4 a <7 mm; UTD A2–3 (mayor riesgo) >=7 mm o acompañado de caliectasia, uréter dilatado o parénquima adelgazado."),
                card("¿Qué hallazgos en un feto masculino con oligohidramnios sugieren obstrucción urinaria baja por válvulas uretrales posteriores?", "Megavejiga persistente de pared engrosada con dilatación de la uretra proximal formando el «signo de la cerradura»."),
                card("¿Cuál es la conducta recomendada si una paciente con NIPT previo de bajo riesgo presenta un foco ecogénico intracardiaco o quiste de plexo coroideo aislado?", "Considerarlo variante benigna aislada: tranquilizar sin indicar amniocentesis, repetir NIPT ni ecocardiografía fetal adicional."),
                card("¿Qué marcadores blandos del segundo trimestre conservan mayor peso de riesgo y merecen valoración adicional aun siendo aislados?", "Pliegue nucal engrosado >=6 mm, hueso nasal ausente o hipoplásico e intestino hiperecogénico igual o mayor al hueso ilíaco."),
                card("¿Qué es el signo ecográfico de arteria umbilical única y qué seguimiento mínimo amerita si es estrictamente aislada?", "Presencia de solo dos vasos en el cordón umbilical (visible rodeando la vejiga con Doppler color). Si es aislada, riesgo bajo de aneuploidía pero requiere vigilancia del crecimiento fetal."),
                card("¿Qué distancia entre el borde placentario y el orificio cervical interno define placenta de inserción baja en el segundo trimestre?", "<=20 milímetros; exige reevaluación ecográfica en el tercer trimestre y barrido con Doppler color para descartar vasa previa si hay vasos cercanos al OCI."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En el ultrasonido estructural de 20+1 semanas identificas un defecto central de la pared abdominal cubierto por membrana peritoneal con inserción del cordón umbilical en la cima del saco y contenido hepático. ¿Cuál es la conducta prioritaria?",
                    [
                        ("Diagnosticar gastrosquisis y tranquilizar sobre riesgo genético nulo", False, "La gastrosquisis carece de saco membranoso y suele ser paraumbilical derecha."),
                        ("Diagnosticar onfalocele, realizar ecocardiografía fetal y ofrecer estudio diagnóstico invasivo con microarreglos cromosómicos", True, "Exacto: el onfalocele se asocia estrechamente con aneuploidías (trisomías 18 y 13), síndromes genéticos y cardiopatías."),
                        ("Indicar cesárea de urgencia a las 20 semanas para reparación fetal inmediata", False, "No es indicación de nacimiento prematuro ni de intervención urgente."),
                        ("Evitar cualquier consejería genética hasta después del nacimiento", False, "El pronóstico perinatal y la preparación del parto dependen del diagnóstico genético y cardiaco prenatal."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la ventaja crítica de añadir los tractos de salida y la vista de tres vasos con tráquea (3VT) al corte de cuatro cámaras en el segundo trimestre (ISUOG 2023)?",
                    [
                        ("Sustituir la medición del fémur y del líquido amniótico", False, "No sustituyen la biometría ni el volumen de líquido."),
                        ("Detectar anomalías conotruncales y del arco aórtico (como transposición de grandes arterias o tetralogía de Fallot) que suelen lucir normales en cuatro cámaras", True, "Correcto: el corte de cuatro cámaras aislado pasa por alto la mayoría de los defectos de salida ventricular y grandes vasos."),
                        ("Eliminar al 100 % el riesgo de bloqueo auriculoventricular por lupus materno", False, "El bloqueo cardiaco se vigila con intervalo PR mecánico y frecuencia cardiaca fetal seriada."),
                        ("Diagnosticar automáticamente fibrosis quística fetal", False, "La fibrosis quística no se diagnostica con vistas cardiacas."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente de 21+0 semanas acude para seguimiento; el único hallazgo del estructural es un atrio ventricular lateral de 12 mm bilateral con cavum del septum pellucidum visible y fosa posterior normal. ¿Cómo se clasifica y qué evaluación procede?",
                    [
                        ("Variante normal (<14 mm) que no requiere ningún seguimiento", False, "El límite superior normal del atrio ventricular es <10 mm."),
                        ("Ventriculomegalia grave que indica interrupción automática", False, "Grave es >15 mm; 10–12 mm corresponde a ventriculomegalia leve."),
                        ("Ventriculomegalia leve; requiere neurosonografía detallada, descartar infecciones (CMV/toxoplasma), consejería con microarreglos y seguimiento ecográfico", True, "Exacto: incluso la ventriculomegalia leve obliga a descartar anomalías asociadas, causas infecciosas y genéticas."),
                        ("Microcefalia grave por compresión de la cisterna magna", False, "La cisterna magna es normal y el tamaño ventricular está aumentado."),
                    ],
                ),
                preg(
                    4,
                    "Durante la evaluación renal a las 21 semanas mides una pelvis renal izquierda de 5.2 mm sin dilatación calicial ni alteración cortical o ureteral, con líquido amniótico normal. Según el consenso UTD, ¿cuál es el paso correcto?",
                    [
                        ("Clasificar como UTD A1 (bajo riesgo) y reevaluar con ultrasonido en el tercer trimestre", True, "Correcto: entre 16 y 27 semanas, 4 a <7 mm sin otros hallazgos corresponde a UTD A1 y amerita control hacia semana 32."),
                        ("Indicar derivación vesicoamniótica inmediata en quirófano fetal", False, "Absolutamente improcedente en ectasia leve unilateral sin oligohidramnios."),
                        ("Reportar displasia renal multiquística bilateral incompatible con la vida", False, "Una pelvis de 5.2 mm no representa displasia multiquística."),
                        ("Diagnosticar válvulas uretrales posteriores", False, "Las válvulas uretrales causan megavejiga, signo de la cerradura y oligohidramnios."),
                    ],
                ),
                preg(
                    5,
                    "Una gestante de 19+3 semanas con diabetes pregestacional mal controlada muestra en su estructural ausencia repetida del cavum del septum pellucidum y astas frontales fusionadas. ¿Qué patologías deben descartarse prioritariamente?",
                    [
                        ("Gastrosquisis y atresia esofágica", False, "Son malformaciones abdominales y torácicas."),
                        ("Agenesia del cuerpo calloso, displasia septo-óptica u holoprosencefalia", True, "Exacto: la ausencia del cavum del septum pellucidum es una bandera roja clave de defectos de la línea media cerebral."),
                        ("Arteria umbilical única aislada", False, "Hallazgo de cordón sin vínculo estructural con la línea media cerebral."),
                        ("Vasa previa de segundo trimestre", False, "Es una anomalía placentaria y vascular sobre el OCI."),
                    ],
                ),
                preg(
                    6,
                    "En una mujer de 28 años con tamizaje combinado negativo (1:5,000), el ultrasonido estructural de 20 semanas encuentra únicamente dos quistes simples del plexo coroideo de 4 mm y ninguna otra anomalía. ¿Qué conducta aplica?",
                    [
                        ("Programar cordocentesis urgente para descartar trisomía 18 letal", False, "Procedimiento injustificado con riesgo de pérdida fetal mayor al beneficio."),
                        ("Tranquilizar explicando que son variantes benignas transitorias aisladas que suelen resolverse y no indican estudio invasivo", True, "Correcto: un quiste de plexo coroideo aislado tras tamizaje negativo no incrementa significativamente el riesgo cromosómico."),
                        ("Iniciar antibióticos empíricos contra toxoplasmosis durante tres semanas", False, "No son hallazgo sugestivo de infección congénita."),
                        ("Programar resonancia magnética cerebral fetal urgente", False, "La resonancia no está indicada ante quistes simples aislados de plexo coroideo."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 20+4 semanas presenta polihidramnios (BVM 9.6 cm) y una imagen anecoica en «doble burbuja» en el hemiabdomen superior fetal sin otros defectos visibles. ¿Qué diagnóstico principal y asociación genética anticipas?",
                    [
                        ("Atresia duodenal con asociación de hasta ~30 % a trisomía 21", True, "Exacto: debe ofrecerse estudio genético prenatal y planear parto en centro con cirugía pediátrica."),
                        ("Agenesia renal bilateral asociada a secuencia de Potter", False, "La agenesia renal produce anhidramnios, no polihidramnios."),
                        ("Estenosis hipertrófica del píloro fetal asociada a monosomía X", False, "La estenosis pilórica es posnatal y no causa doble burbuja en semana 20."),
                        ("Hernia diafragmática izquierda asociada siempre a acondroplasia", False, "En hernia diafragmática el estómago asciende al tórax junto al corazón."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál de los siguientes hallazgos ecográficos obliga a sospechar displasia esquelética letal más allá de una simple variación constitucional o restricción del crecimiento?",
                    [
                        ("Fémur en percentila 8 con biometría craneal y abdominal simétricas", False, "Compatible con variación constitucional o feto pequeño sano."),
                        ("Fémur <-3 a -4 DE acompañado de tórax estrecho, arqueamiento u osteogénesis hipomineralizada con fracturas", True, "Correcto: la desproporción severa, arqueamiento, fracturas o hipoplasia torácica orientan a displasia esquelética."),
                        ("Fémur en percentila 15 con arteria umbilical normal", False, "Biometría completamente dentro de la normalidad."),
                        ("Foco ecogénico aislado en ventrículo izquierdo", False, "Es un marcador cardiaco blando sin relación con hueso."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Hernia diafragmática congénita detectada en estructural de semana 20",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Realizas un ultrasonido estructural de 20+2 semanas a una segundigesta de 29 años sin antecedentes relevantes. En el corte de cuatro cámaras notas el corazón desplazado hacia el hemitórax derecho y, contigua a él, una estructura anecoica llena de líquido en el hemitórax izquierdo; la cámara gástrica no se observa en el abdomen. ¿Cuál es tu diagnóstico presuntivo?",
                        "opciones": [
                            {"t": "Transposición de grandes arterias aislada", "ok": False, "ir": "n1", "fb": "No explica el desplazamiento cardiaco ni la ausencia del estómago en el abdomen."},
                            {"t": "Hernia diafragmática congénita izquierda con dextroposición cardiaca", "ok": True, "ir": "n2", "fb": "Exacto: el estómago y asas intestinales ocupan el hemitórax izquierdo desplazando el mediastino."},
                            {"t": "Quiste simple del plexo coroideo con situs inversus benigno", "ok": False, "ir": "n1", "fb": "Incongruente con la anatomía toracoabdominal descrita."},
                        ],
                    },
                    "n2": {
                        "texto": "Confirmas ausencia de defectos faciales y decides completar el protocolo diagnóstico y pronóstico antes de referirla a medicina materno-fetal terciaria. ¿Qué estudios son esenciales?",
                        "opciones": [
                            {"t": "Medir la relación pulmón-cabeza observada/esperada (o/e LHR), ubicar el hígado, descartar cardiopatía (ecocardiografía) y ofrecer diagnóstico invasivo con microarreglos", "ok": True, "ir": "n3", "fb": "Excelente abordaje R3: o/e LHR y posición hepática estratifican severidad e hipoplasia pulmonar; hasta 30 % asocia cardiopatía o anomalía genética."},
                            {"t": "Administrar indometacina materna cuatro semanas para reducir el tamaño pulmonar", "ok": False, "ir": "n2", "fb": "Peligroso e inútil: los AINEs causan oligohidramnios desde semana 20 y cierre ductal >30 sem."},
                            {"t": "Enviar a domicilio sin referencia y atender parto fortuito en clínica rural", "ok": False, "ir": "n2", "fb": "La hernia diafragmática exige nacimiento planeado en centro nivel III con UCIN y cirugía pediátrica."},
                        ],
                    },
                    "n3": {
                        "texto": "Al integrar los resultados, el equipo explica el pronóstico y el plan de nacimiento a la pareja. ¿Qué conducta obstétrica y neonatal se coordina habitualmente?",
                        "opciones": [
                            {"t": "Realizar cesárea prematura sistemática a las 31 semanas para operar al recién nacido cuanto antes", "ok": False, "ir": "n3", "fb": "La prematurez iatrogénica empeora drásticamente la hipoplasia pulmonar y sobrevida."},
                            {"t": "Referencia oportuna a centro terciario con cirugía pediátrica y soporte avanzado (disponibilidad de ECMO cuando aplique), evitando parto prematuro sin indicación y vigilando crecimiento y polihidramnios", "ok": True, "ir": "fin", "fb": "Manejo multidisciplinario óptimo que maximiza la madurez pulmonar y la estabilización neonatal inmediata."},
                            {"t": "Asegurar que la ventilación agresiva con bolsa-mascarilla en sala de expulsión es inocua", "ok": False, "ir": "n3", "fb": "La ventilación con bolsa-mascarilla distiende el estómago herniado; se requiere intubación endotraqueal y descompresión gástrica inmediata."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la evaluación estructural y la referencia terciaria de la hernia diafragmática congénita: identificación torácica, estratificación con o/e LHR y posición hepática, descarte genético/cardiaco y parto planeado.",
                    },
                },
            },
            "guias": [
                {"nombre": "ISUOG Practice Guidelines (updated) — Routine mid-trimester fetal ultrasound scan", "anio": 2022, "url": "https://doi.org/10.1002/uog.24888"},
                {"nombre": "ISUOG Practice Guidelines (updated) — Fetal cardiac screening", "anio": 2023, "url": "https://doi.org/10.1002/uog.26224"},
                {"nombre": "PubMed — ISUOG routine mid-trimester fetal ultrasound scan (PMID 35592929)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35592929/"},
                {"nombre": "ACOG Clinical Guidance — Obstetric Imaging & Practice Standards", "anio": 2024, "url": "https://www.acog.org/clinical/clinical-guidance"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b1-diagnostico-invasivo-terapia-fetal",
            "numero": 3,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Diagnóstico prenatal invasivo y terapia fetal básica",
            "subtitulo": "Biopsia de vellosidades coriales, amniocentesis genética y cordocentesis: indicaciones, ventanas seguras, complicaciones, profilaxis anti-D y transmisión vertical, comparación entre cariotipo, microarreglos y pruebas moleculares, y principios de terapia fetal intrauterina",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo integral de procedimientos invasivos prenatales (BVC, amniocentesis y cordocentesis), selección de estudios genéticos avanzados y terapias fetales basadas en evidencia (láser en STFF, derivaciones y reparación de espina bífida)",
            "preguntaInicial": "Ingresa una paciente de 13+1 semanas con higroma quístico y otra de 16+4 semanas con NIPT de alto riesgo para trisomía 18 y coinfección materna por VIH con carga viral detectable; ¿qué procedimiento invasivo corresponde a cada caso, cómo mitigas el riesgo de transmisión vertical e isoinmunización y qué estudio genético solicitas primero?",
            "resumen": {
                "intro": "El diagnóstico prenatal invasivo transforma una probabilidad estadística en certeza citogenética o molecular, mientras que la terapia fetal selecciona candidatos concretos donde intervenir dentro del útero mejora la supervivencia o reduce secuelas graves. El residente de tercer año debe dominar ventanas seguras, tasas reales de pérdida fetal, prevención de complicaciones infecciosas o hemolíticas y criterios modernos de referencia a centros de cirugía fetal.",
                "secciones": [
                    {
                        "titulo": "Biopsia de vellosidades coriales (BVC): técnica y mosaicismo",
                        "rotulos": [
                            "Ventana y vías",
                            "Indicaciones",
                            "Riesgo de pérdida",
                            "Mosaicismo placentario",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b1-svg-invasivo-terapia-fetal",
                            "Cuadro comparativo de biopsia de vellosidades coriales, amniocentesis, cordocentesis y principales modalidades de terapia fetal intrauterina.",
                        ),
                        "puntos": [
                            "La biopsia de vellosidades coriales (BVC) se efectúa entre las 10+0 y 13+6 semanas (en centros expertos incluso hasta 14+6), obteniendo tejido trofoblástico placentario bajo guía ecográfica continua en tiempo real. La vía transabdominal con aguja 18 a 20 G resulta preferible cuando la placenta es anterior o fúndica; la vía transcervical con cánula o pinza se reserva para placentas posteriores o bajas accesibles.",
                            "Permite resultados preliminares en 24 a 72 horas para aneuploidías comunes y diagnóstico molecular temprano de enfermedades monogénicas o hemoglobinopatías, ofreciendo mayor privacidad y menor riesgo materno si la paciente decide interrupción legal. Está contraindicada ante sangrado activo intenso, infección cervicovaginal aguda no tratada (para vía transcervical) o placenta inaccesible sin atravesar intestino o asas vasculares mayores.",
                            "Conforme a la evidencia contemporánea resumida por ISUOG 2016 y RCOG Green-top No. 8 (2021), la tasa de pérdida fetal atribuible directamente al procedimiento en manos experimentadas oscila entre 0.2 y 0.5 % (inferior al mito clásico del 1 %). No debe ejecutarse antes de las 10+0 semanas cumplidas por asociación histórica con defectos transversos de extremidades y micrognatia oromandibular.",
                            "Su principal limitación biológica reside en el mosaicismo confinado a placenta (1 a 2 % de muestras), donde el trofoblasto alberga una línea aneuploide distinta al feto real. Ante mosaicismo en BVC o en presencia de un NIPT positivo sin anomalía estructural ecográfica, suele preferirse confirmar directamente mediante amniocentesis para analizar células fetales genuinas y evitar un resultado discordante.",
                        ],
                    },
                    {
                        "titulo": "Amniocentesis genética: estándar, técnica y seguridad materna",
                        "rotulos": [
                            "Ventana >=15 sem",
                            "Técnica aséptica",
                            "Pérdida y sepsis",
                            "Anti-D y virus",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b7-acceso-venoso-usg",
                            "Principios universales de punción guiada por ultrasonido en tiempo real: visualización constante de la punta de la aguja, asepsia estricta y prevención de daño vascular o orgánico.",
                        ),
                        "puntos": [
                            "La amniocentesis diagnóstica se realiza a partir de las 15+0 semanas cumplidas cuando el amnios y el corion se han fusionado y existe volumen amniótico suficiente. La amniocentesis temprana (antes de 15 semanas) queda formalmente proscrita por elevar de manera inaceptable la tasa de pérdida fetal, fuga persistente de líquido y pie equinovaro congénito (talipes).",
                            "Se utiliza asepsia cutánea estéril, sonda cubierta y aguja espinal 20 a 22 G bajo visión ecográfica continua de la punta durante toda la trayectoria, buscando un bolsillo libre de feto y cordón umbilical. Se descartan los primeros 1 a 2 mililitros para reducir contaminación con células maternas y se aspiran 15 a 20 mililitros. En gemelos se punza cada saco con registro anatómico meticuloso o colorante seguro si existe duda.",
                            "Los metaanálisis actuales respaldan un riesgo atribuible de pérdida gestacional de apenas 0.1 a 0.3 % (1 en 300 a 1 en 1,000) tras amniocentesis en operadores entrenados. El cólico leve y manchado mínimo transitorio se resuelven con observación; sin embargo, fuga continua de líquido amniótico, fiebre, escalofríos o dolor uterino creciente obligan a descartar RPM y triple I o sepsis obstétrica (bolo inicial de 1 a 2 L de cristaloide y antibióticos en menos de 1 hora, SMFM 47).",
                            "Toda paciente RhD negativa no sensibilizada recibe inmunoglobulina anti-D (300 mcg IM en nuestro medio o según dosis local) tras cualquier BVC, amniocentesis o cordocentesis. En infecciones maternas crónicas como VIH, hepatitis B o hepatitis C, la transmisión vertical se minimiza evitando atravesar la placenta y asegurando carga viral indetectable bajo terapia antirretroviral o antiviral; nunca se realiza punción transplacentaria innecesaria en pacientes virémicas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 13+4 semanas con embarazo sin anomalías ecográficas pide «amniocentesis de una vez» hoy mismo por ansiedad tras edad materna de 39 años. ¿Cuál es la respuesta segura?",
                            "respuesta": "Rechazar amniocentesis antes de las 15+0 semanas cumplidas por alto riesgo de pie equinovaro, fuga y pérdida fetal. Ofrecer en cambio biopsia de vellosidades coriales ahora (10–13+6 sem), NIPT si desea tamizaje primero, o esperar a las 15+0 semanas para amniocentesis segura.",
                        },
                    },
                    {
                        "titulo": "Cordocentesis (funiculocentesis) y toma de sangre fetal",
                        "rotulos": [
                            "Indicaciones vigentes",
                            "Sitio de punción",
                            "Riesgos fetales",
                            "Pureza y esteroides",
                        ],
                        "puntos": [
                            "El muestreo percutáneo de sangre umbilical (cordocentesis) ha sido desplazado como prueba rutinaria de cariotipo por la mayor seguridad de la amniocentesis y las plataformas moleculares rápidas. En la actualidad se indica principalmente desde las 18 a 20 semanas para confirmar anemia fetal grave con opción inmediata de transfusión intrauterina, estudiar trombocitopenia aloinmune, investigar hidrops no inmune selectivo o aclarar mosaicismos complejos de sangre fetal.",
                            "El sitio predilecto es la vena umbilical cerca de su inserción placentaria por ofrecer mayor estabilidad anatómica y diámetro amplio; la vena intrahepática constituye una alternativa segura cuando la placenta es inaccesible. Se evita la punción en asa libre por movilidad y mayor riesgo de vasoespasmo, y jamás deben puncionarse intencionalmente las arterias umbilicales por riesgo elevado de bradicardia fetal prolongada.",
                            "Su tasa de pérdida fetal atribuible es mayor que la de la amniocentesis, variando alrededor de 1 a 2 % en fetos estructuralmente sanos y superando el 5 a 10 % en presencia de hidrops o restricción extrema. Las complicaciones incluyen sangrado del sitio de punción (autolimitado habitualmente en menos de dos minutos), hematoma funicular, bradicardia vagal fetal, infección y sensibilización RhD materno-fetal.",
                            "El procedimiento exige confirmación de pureza de la muestra mediante volumen corpuscular medio fetal (>100 fL) o prueba de Kleihauer-Betke rápida para descartar dilución materna. Si el feto es viable (>=24 semanas) suele realizarse en proximidad inmediata a quirófano obstétrico tras valorar esquema de corticosteroides antenatales, monitorización fetal continua posterior y profilaxis anti-D cuando proceda.",
                        ],
                    },
                    {
                        "titulo": "Selección del estudio genético: cariotipo, microarreglos y molecular",
                        "rotulos": [
                            "Pruebas rápidas",
                            "Cariotipo convencional",
                            "Microarreglos (CMA)",
                            "Exoma en trío",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-genetica-farmacogenomica",
                            "Estrategia escalonada de laboratorio en diagnóstico prenatal: selección precisa entre prueba cuantitativa rápida, cariotipo, microarreglos cromosómicos y secuenciación de exoma.",
                        ),
                        "puntos": [
                            "Al comunicar la indicación de una prueba invasiva o terapia fetal, se recaba consentimiento informado por escrito detallando riesgos reales, alternativas, tiempo de entrega y límites del estudio, documentando profilaxis anti-D y plan de seguimiento en el expediente clínico. Las pruebas rápidas como hibridación fluorescente in situ (FISH) o reacción en cadena de la polimerasa cuantitativa fluorescente entregan resultados en 24 a 72 horas para trisomías 21, 18, 13 y cromosomas sexuales, pero no reemplazan el análisis completo del genoma antes de tomar decisiones clínicas irreversibles salvo cuadro ecográfico inequívoco.",
                            "El cariotipo con bandeo G requiere cultivo celular (10 a 14 días) y detecta aneuploidías numéricas, triploidía y reordenamientos estructurales grandes mayores a 5 a 10 megabases, incluidas translocaciones balanceadas e inversiones. Continúa siendo indispensable cuando uno de los progenitores porta un reordenamiento balanceado o cuando se sospecha triploidía en ciertas plataformas.",
                            "Los microarreglos cromosómicos (CMA) representan la prueba de primera línea recomendada por ACOG y SMFM ante malformación estructural fetal mayor, TN >=3.5 milímetros o muerte fetal inexplicable. Sin exigir cultivo celular, identifican microdeleciones y microduplicaciones submicroscópicas (variantes en número de copias, como 22q11.2), incrementando el rendimiento diagnóstico entre 6 y 10 % adicional respecto al cariotipo normal.",
                            "Cuando el microarreglo resulta normal frente a malformaciones graves, displasia esquelética o anomalías multisistémicas sugestivas de causa monogénica, la secuenciación del exoma en trío (feto y ambos padres) eleva aún más el rendimiento diagnóstico (10 a 30 % en cohortes seleccionadas). Su interpretación requiere genetista perinatal por la posibilidad de variantes de significado incierto (VUS) y hallazgos incidentales maternos o paternos.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las 21 semanas se practica amniocentesis por cardiopatía conotruncal (interrupción del arco aórtico) con hipoplasia tímica. ¿Qué estudio genético ofrece el mayor rendimiento diagnóstico de primera línea?",
                            "respuesta": "Microarreglos cromosómicos (CMA), idealmente precedidos de prueba rápida de aneuploidías, ya que detectan la microdeleción 22q11.2 (síndrome de DiGeorge) que el cariotipo convencional no alcanza a visualizar por su límite de resolución.",
                        },
                    },
                    {
                        "titulo": "Terapia fetal intrauterina en complicaciones del embarazo monocoriónico",
                        "rotulos": [
                            "Láser en STFF",
                            "TRAP y reducción",
                            "Amniorreducción",
                            "TAPS y referencia",
                        ],
                        "puntos": [
                            "El síndrome de transfusión feto-fetal (STFF) afecta al 10–15 % de los gemelos monocoriónicos y se estadifica con Quintero (I: secuencia oligo/poli BVM <2 y >8–10 cm; II: vejiga del donador ausente; III: Doppler alterado; IV: hidrops; V: óbito). Según SMFM Consult Series 72 (2024), la ablación fetoscópica con láser de las anastomosis vasculares placentarias (técnica de dicorionización o «Solomon») es el tratamiento de elección para estadios II a IV entre 16 y 26 semanas.",
                            "En el estadio I de Quintero asintomático suele optarse por vigilancia semanal estrecha o láser selectivo si aparece acortamiento cervical severo o disconfort materno extremo. La amniorreducción seriada queda relegada a alivio temporal paliativo si no hay acceso inmediato a láser o tras la semana 26, pues no interrumpe las anastomosis arteriovenosas y puede dificultar una fetoscopía posterior.",
                            "En la secuencia de perfusión arterial reversa gemelar (TRAP o feto acárdico), el gemelo bomba irriga retrógradamente al co-gemelo malformado exponiéndose a insuficiencia cardiaca e hidrops; la oclusión vascular del cordón mediante ablación térmica o láser intrafetal protege la supervivencia del gemelo bomba. En anomalías letales discordantes monocoriónicas, la oclusión de cordón evita exanguinación del feto sano en caso de óbito.",
                            "La secuencia anemia-policitemia gemelar (TAPS) cursa con discordancia en la velocidad pico sistólica de la arteria cerebral media (>1.5 MoM en el donador y <1.0 MoM en el receptor) sin secuencia oligo-polihidramnios ni alteración vesical inicial. Exige vigilancia especializada y decisiones individualizadas entre ablación láser, transfusión intrauterina o nacimiento planeado; jamás se intenta indometacina prolongada tras semana 20 sin considerar alerta FDA 2020 de oligohidramnios y cierre ductal >30 sem.",
                        ],
                    },
                    {
                        "titulo": "Otras terapias fetales basadas en evidencia y cirugía fetal abierta",
                        "rotulos": [
                            "Mielomeningocele fetal",
                            "Derivaciones torácica/vesical",
                            "Oclusión traqueal FETO",
                            "Cuidados y MgSO4",
                        ],
                        "puntos": [
                            "El ensayo MOMS demostró que la reparación quirúrgica prenatal del mielomeningocele abierto (efectuada habitualmente entre 19+0 y 25+6 semanas por vía abierta o fetoscópica en centros de excelencia) reduce significativamente la necesidad de derivación ventriculoperitoneal y mejora la función motora a los 30 meses, a cambio de mayor riesgo de parto pretérmino, dehiscencia cicatricial uterina y necesidad obligada de cesárea en partos posteriores.",
                            "Las derivaciones intrauterinas (shunts) aplican en lesiones seleccionadas con riesgo de hipoplasia pulmonar o insuficiencia cardiaca: la derivación toracoamniótica drena hidrotórax fetal masivo o lesiones quísticas pulmonares grandes (CPAM macroquística) con desplazamiento mediastinal e hidrops; la vesicoamniótica se reserva a obstrucción urinaria baja grave con función renal conservada estimada mediante bioquímica urinaria fetal y líquido amniótico disminuido.",
                            "En hernia diafragmática congénita izquierda grave (relación pulmón-cabeza observada/esperada <25–30 %), la oclusión traqueal endoluminal fetoscópica con balón (FETO) ha mostrado beneficio en supervivencia en ensayos aleatorizados europeos (TOTAL) cuando se efectúa en centros altamente especializados con equipo disponible las 24 horas capaz de retirar el balón antes del nacimiento o ante amenaza de parto pretérmino inminente.",
                            "Tras toda cirugía fetal o fetoscopía, el manejo materno sigue principios obstétricos rigurosos: profilaxis antibiótica y anti-D según estatus Rh, vigilancia de RPM y desprendimiento placentario, corticosteroides antenatales si riesgo de nacimiento <34 semanas y neuroprotección con sulfato de magnesio ante parto inminente <32 semanas ajustando mantenimiento a 1 g/h o suspendiendo si creatinina >1.1 mg/dL o diuresis <30 mL/h (ACOG PB 222).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación práctica de los procedimientos diagnósticos invasivos fetales",
                    "columnas": ["Procedimiento", "Ventana segura", "Pérdida atribuible", "Limitación o riesgo clave"],
                    "filas": [
                        ["Biopsia vellosidades coriales", "10+0 – 13+6 sem", "~0.2–0.5 %", "Mosaicismo placentario (1–2 %); no <10 sem"],
                        ["Amniocentesis genética", ">=15+0 sem", "~0.1–0.3 %", "No <15 sem (pie equinovaro/fuga); RPM/triple I"],
                        ["Cordocentesis", ">=18–20 sem", "~1–2 % (mayor en hidrops)", "Bradicardia, hematoma funicular, sangrado"],
                        ["Microarreglos cromosómicos", "Muestra directa", "Según punción", "1.ª línea en malformación o TN >=3.5 mm (+6–10 %)"],
                        ["Ablación láser STFF", "16+0 – 26+0 sem", "Supervivencia mejorada", "Elección en Quintero II–IV (técnica Solomon)"],
                    ],
                },
                "banderas_rojas": [
                    "Practicar biopsia de vellosidades coriales antes de las 10+0 semanas (defectos de miembros) o amniocentesis antes de las 15+0 semanas (pie equinovaro y fuga).",
                    "Omitir la administración de inmunoglobulina anti-D tras BVC, amniocentesis o cordocentesis en una paciente RhD negativa no sensibilizada.",
                    "Atravesar innecesariamente la placenta durante amniocentesis en una gestante con VIH, hepatitis B o C con viremia detectable.",
                    "Confiar en un resultado aislado de prueba rápida para interrumpir el embarazo sin esperar confirmación estructural, cariotipo o microarreglos.",
                    "Realizar amniorreducción repetida prolongada como sustituto de ablación láser fetoscópica en STFF Quintero II–IV entre 16 y 26 semanas.",
                ],
                "perlas": [
                    "En centros con experiencia, el riesgo real atribuible de pérdida por amniocentesis es de 0.1 a 0.3 %, muy inferior al antiguo mito de 1 %.",
                    "Ante anomalía estructural mayor o TN >=3.5 mm, los microarreglos cromosómicos (CMA) aportan 6 a 10 % más diagnósticos que el cariotipo aislado.",
                    "El mosaicismo confinado a placenta (1–2 % en BVC) explica por qué la amniocentesis es preferible para confirmar un NIPT positivo sin defecto ecográfico.",
                    "La ablación fetoscópica láser con técnica Solomon constituye el tratamiento de elección del STFF Quintero estadios II a IV entre 16 y 26 semanas (SMFM 72).",
                    "La reparación prenatal de mielomeningocele reduce derivaciones ventriculoperitoneales pero exige cesárea en el embarazo índice y en gestaciones futuras.",
                    "Verifica pureza fetal de toda muestra de cordocentesis mediante volumen corpuscular medio fetal (>100 fL) o prueba de Kleihauer-Betke rápida.",
                ],
            },
            "guion": {
                "entrada": "En esta tercera lección de R3 Bloque 1 revisaremos diagnóstico prenatal invasivo y terapia fetal básica: cómo elegir entre BVC, amniocentesis y cordocentesis, qué estudio genético pedir y cuándo referir a cirugía fetal.",
                "puentes": [
                    "Empecemos con la biopsia de vellosidades coriales, sus vías de acceso, pérdida real y el desafío del mosaicismo confinado a la placenta.",
                    "Pasemos a la amniocentesis desde semana 15, técnica aséptica, riesgo real de pérdida, profilaxis anti-D y precauciones ante VIH o hepatitis.",
                    "Revisemos las indicaciones actuales de cordocentesis, su sitio óptimo de punción en la raíz placentaria y cómo verificar pureza fetal.",
                    "Comparemos ahora pruebas rápidas, cariotipo, microarreglos cromosómicos y secuenciación de exoma en trío para pedir el estudio correcto.",
                    "Analicemos la terapia fetal en gemelos monocoriónicos: láser fetoscópico para STFF Quintero II–IV, secuencia TRAP y vigilancia de TAPS.",
                    "Cerremos con cirugía fetal abierta y derivaciones en mielomeningocele, hidrotórax masivo, obstrucción urinaria baja y hernia diafragmática grave.",
                ],
                "cierre": "Cada punción fetal exige tres pilares: ventana gestacional segura, indicación genética o terapéutica precisa y prevención absoluta de transmisión vertical e isoinmunización RhD.",
            },
            "tarjetas": [
                card("¿Cuál es la ventana segura de la biopsia de vellosidades coriales (BVC) y qué complicación histórica aparece si se realiza antes de semana 10?", "De 10+0 a 13+6 semanas cumplidas; antes de las 10+0 semanas se asocia con defectos transversos de extremidades y micrognatia oromandibular."),
                card("¿Qué ventana gestacional mínima exige la amniocentesis diagnóstica y por qué se evita la amniocentesis temprana?", "A partir de las 15+0 semanas cumplidas; antes de esa edad aumenta marcadamente la pérdida gestacional, la fuga de líquido y el pie equinovaro congénito."),
                card("¿Cuál es la tasa actual de pérdida fetal atribuible directamente a la amniocentesis y a la BVC en operadores expertos (RCOG 2021 / ISUOG 2016)?", "Amniocentesis aproximadamente 0.1–0.3 % (1 en 300 a 1,000) y biopsia de vellosidades coriales aproximadamente 0.2–0.5 %."),
                card("¿Qué fenómeno biológico en el 1–2 % de las BVC justifica preferir amniocentesis para confirmar un NIPT positivo sin anomalía estructural?", "El mosaicismo confinado a placenta: el trofoblasto presenta alteración cromosómica distinta al tejido embrionario o fetal real."),
                card("¿Qué dos medidas protegen contra la transmisión vertical cuando se realiza amniocentesis en una paciente con VIH, hepatitis B o C?", "Asegurar carga viral indetectable (idealmente bajo tratamiento antirretroviral o antiviral) y evitar estrictamente la punción transplacentaria."),
                card("¿Cuál es el vaso y sitio anatómico preferido para realizar una cordocentesis y qué estudio rápido confirma origen fetal de la sangre?", "La vena umbilical en su inserción placentaria (evitando arterias umbilicales); se confirma origen fetal con volumen corpuscular medio (>100 fL) o prueba de Kleihauer-Betke."),
                card("¿Por qué los microarreglos cromosómicos (CMA) son la prueba de primera línea en fetos con malformación estructural mayor o TN >=3.5 mm?", "Porque sin necesidad de cultivo detectan microdeleciones y microduplicaciones submicroscópicas (como 22q11.2), sumando 6–10 % más diagnósticos que el cariotipo."),
                card("¿En qué situación prenatal resulta más útil la secuenciación del exoma en trío (feto y ambos padres)?", "Ante anomalías estructurales mayores, múltiples o displasia esquelética sospechada cuando las pruebas rápidas y los microarreglos cromosómicos resultaron normales."),
                card("¿Cuál es el tratamiento de elección para el síndrome de transfusión feto-fetal (STFF) Quintero estadios II a IV entre 16 y 26 semanas (SMFM 72)?", "La ablación fetoscópica con láser de las anastomosis vasculares placentarias (preferentemente con técnica de dicorionización tipo Solomon)."),
                card("¿Qué papel actual tiene la amniorreducción seriada frente a la ablación láser en el STFF?", "Solo alivio paliativo temporal cuando no se dispone de láser inmediato o tras la semana 26, pues no corrige las anastomosis placentarias."),
                card("¿Cuál fue el beneficio principal y el principal costo obstétrico de la reparación prenatal del mielomeningocele abierto (ensayo MOMS)?", "Redujo derivaciones ventriculoperitoneales y mejoró la función motora, pero incrementó parto pretérmino y exige cesárea en ese embarazo y futuros."),
                card("En toda paciente RhD negativa no sensibilizada sometida a BVC, amniocentesis o cordocentesis, ¿qué profilaxis resulta obligatoria?", "Administración de inmunoglobulina anti-D intramuscular (300 mcg estándar) tras el procedimiento para prevenir isoinmunización materno-fetal."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 15+3 semanas con NIPT de alto riesgo para trisomía 18 y ultrasonido normal acude para confirmación diagnóstica. ¿Por qué es razonable preferir amniocentesis sobre BVC en este escenario?",
                    [
                        ("Porque la BVC nunca detecta trisomía 18 en ningún trimestre", False, "La BVC sí detecta trisomía 18, pero analiza trofoblasto placentario."),
                        ("Porque la amniocentesis obtiene células fetales reales evitando el sesgo del mosaicismo confinado a placenta y ya cumple la ventana >=15 sem", True, "Exacto: en ausencia de malformación ecográfica, confirmar en líquido amniótico minimiza el riesgo de discordancia placentaria."),
                        ("Porque la amniocentesis conlleva riesgo de pérdida fetal diez veces menor al 0.01 %", False, "El riesgo atribuible ronda 0.1–0.3 %, no <0.001 %."),
                        ("Porque no requiere consentimiento informado ni asepsia", False, "Todo procedimiento invasivo exige asepsia y consentimiento informado."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de las siguientes situaciones representa una contraindicación para realizar amniocentesis a las 12+2 semanas?",
                    [
                        ("La edad gestacional menor a 15+0 semanas por aumento de pie equinovaro, fuga de líquido y pérdida fetal", True, "Correcto: antes de 15 semanas la alternativa temprana es BVC (>=10 sem), nunca amniocentesis."),
                        ("Que la paciente tenga grupo O RhD positivo", False, "Ser RhD positivo no contraindica el estudio."),
                        ("Que la placenta sea posterior sin interposición en la trayectoria", False, "La placenta posterior de hecho facilita la entrada transabdominal sin cruzarla."),
                        ("Que el feto tenga TN de 4.0 mm", False, "Una TN aumentada es indicación de estudio invasivo (BVC en esa semana), no contraindicación."),
                    ],
                ),
                preg(
                    3,
                    "Durante una amniocentesis en una gestante con VIH bajo tratamiento antirretroviral y carga viral aún detectable (1,200 copias/mL), ¿cuál es la medida técnica más importante para reducir la transmisión vertical?",
                    [
                        ("Realizar dos punciones rápidas a través del centro placentario", False, "Atravesar la placenta en paciente virémica eleva drásticamente el riesgo de transmisión vertical."),
                        ("Evitar la punción transplacentaria planificando una trayectoria limpia y diferir si no es urgente hasta optimizar carga viral", True, "Exacto: las guías recomiendan evitar cruzar la placenta y optimizar la supresión viral antes de cualquier procedimiento invasivo."),
                        ("Suspender los antirretrovirales 48 horas antes del procedimiento", False, "Suspender la terapia antiviral incrementa la viremia y el riesgo fetal."),
                        ("Usar únicamente aguja 14 G para acortar el tiempo", False, "Una aguja gruesa incrementa sangrado y fuga sin ventaja preventiva."),
                    ],
                ),
                preg(
                    4,
                    "A las 22 semanas se efectúa amniocentesis por defecto cardiaco complejo y retraso del crecimiento fetal. ¿Qué prueba genética de primera línea ofrece el mayor rendimiento diagnóstico adicional sobre el cariotipo?",
                    [
                        ("Solo prueba cuantitativa rápida de trisomías 21, 18 y 13", False, "No detecta microdeleciones ni reordenamientos submicroscópicos."),
                        ("Electroforesis de hemoglobina materna", False, "Evalúa talasemias maternas, no anomalías cromosómicas fetales."),
                        ("Microarreglos cromosómicos (CMA), que detectan variantes en número de copias submicroscópicas con 6–10 % más rendimiento", True, "Correcto: ACOG y SMFM recomiendan CMA como primera línea ante anomalías estructurales mayores."),
                        ("Medición aislada de alfafetoproteína sérica materna", False, "No diagnostica cardiopatías ni alteraciones cromosómicas submicroscópicas."),
                    ],
                ),
                preg(
                    5,
                    "En una gestación gemelar monocoriónica biamniótica de 20+1 semanas detectas un bolsillo vertical máximo de 1.1 cm en el feto A sin vejiga visible y 10.8 cm en el feto B con Doppler normal en ambos. ¿Cuál es el estadio de Quintero y el tratamiento de elección?",
                    [
                        ("Estadio I de Quintero; reposo absoluto en cama y esteroides", False, "Al estar ausente la vejiga del donador ya es estadio II, no estadio I."),
                        ("Estadio II de Quintero; ablación fetoscópica con láser de anastomosis placentarias (SMFM 72)", True, "Exacto: vejiga ausente en el donador define estadio II, donde la ablación láser fetoscópica es el tratamiento de elección entre 16 y 26 semanas."),
                        ("Estadio IV de Quintero; cesárea inmediata a las 20 semanas", False, "No hay hidrops fetal ni indicación de parto previable."),
                        ("Estadio V de Quintero; vigilancia mensual", False, "El estadio V implica muerte de uno o ambos gemelos."),
                    ],
                ),
                preg(
                    6,
                    "Durante una cordocentesis diagnóstica en una gestación de 25 semanas con anemia fetal sospechada, ¿cuál es el vaso ideal y cómo confirmas que la sangre obtenida es fetal y no materna?",
                    [
                        ("Arteria umbilical en asa libre; confirmación por color rojo brillante", False, "La punción arterial aumenta riesgo de vasoespasmo y bradicardia y el color no diferencia origen fetal."),
                        ("Vena umbilical en su inserción placentaria; confirmación con volumen corpuscular medio fetal (>100 fL) o prueba de Kleihauer-Betke rápida", True, "Correcto: la raíz placentaria venosa estabiliza la punción y el VCM elevado o Kleihauer confirman pureza fetal."),
                        ("Vena hepática materna; confirmación con grupo O", False, "Nunca se busca sangre materna."),
                        ("Cualquier vaso coriónico periférico sin control ecográfico", False, "Riesgo altísimo de hemorragia e inadecuada guía."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es el riesgo atribuible aproximado de pérdida gestacional después de una amniocentesis genética en el segundo trimestre realizada por un operador experimentado (RCOG 2021)?",
                    [
                        ("5 a 8 %", False, "Excede más de diez veces la tasa real actual."),
                        ("2 a 4 %", False, "Tasa no acorde con los metaanálisis modernos con guía continua."),
                        ("0.1 a 0.3 % (1 en 300 a 1 en 1,000)", True, "Exacto: la evidencia actual sitúa el riesgo atribuible muy por debajo de la cifra histórica del 1 %."),
                        ("0 % absoluto sin excepciones", False, "Todo procedimiento invasivo conserva un riesgo mínimo pero no nulo."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente de 32 semanas sufre fiebre de 38.9 °C, escalofríos, taquicardia materna e hipotensión 36 horas después de una amniocentesis tardía por polihidramnios. ¿Cuál es la primera medida de reanimación hemodinámica (SMFM Consult 47)?",
                    [
                        ("Tomar cultivos, administrar antibióticos de amplio espectro en menos de 1 hora y bolo inicial de 1 a 2 litros de cristaloide con reevaluación", True, "Correcto: la sepsis obstétrica posprocedimiento exige control rápido con antibióticos tempranos, bolo individualizado de 1–2 L y manejo obstétrico del foco."),
                        ("Administrar 30 mL/kg fijos sin reevaluar pulmón y esperar 24 h resultados del cultivo", False, "Retrasar antibióticos aumenta mortalidad y SMFM 47 prefiere bolo inicial de 1–2 L reevaluando respuesta en lugar de 30 mL/kg fijo."),
                        ("Indicar paracetamol oral y egreso con vigilancia telefónica", False, "Manejo peligroso en choque séptico obstétrico."),
                        ("Colocar indometacina rectal para frenar la fiebre", False, "Contraindicado tras la semana 30 (alerta FDA 2020) y enmascara/empeora el cuadro."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Gemelar monocoriónico con STFF y selección de terapia fetal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una secundigesta de 28 años con embarazo gemelar monocoriónico biamniótico confirmado en semana 12 (signo T). Actualmente cursa 21+3 semanas con distensión abdominal rápida. El ultrasonido muestra gemelo A con BVM de 1.0 cm, vejiga ausente y flujo diastólico ausente en arteria umbilical; gemelo B con BVM de 11.5 cm y vejiga sobredistendida sin hidrops. ¿Cuál es el estadio de Quintero?",
                        "opciones": [
                            {"t": "Estadio I de Quintero (solo oligo-polihidramnios)", "ok": False, "ir": "n1", "fb": "Además de oligo/poli hay vejiga ausente y Doppler alterado en arteria umbilical."},
                            {"t": "Estadio III de Quintero (vejiga ausente más Doppler fetal críticamente alterado sin hidrops)", "ok": True, "ir": "n2", "fb": "Correcto: el Doppler umbilical ausente en uno de los gemelos eleva el cuadro a estadio III de Quintero."},
                            {"t": "Estadio IV de Quintero (hidrops fetal establecido)", "ok": False, "ir": "n1", "fb": "El caso especifica explícitamente ausencia de hidrops fetal."},
                        ],
                    },
                    "n2": {
                        "texto": "Con diagnóstico de STFF estadio III a las 21+3 semanas, ¿cuál es el tratamiento definitivo de elección según SMFM Consult Series 72 y qué debes hacer si no cuentas con fetoscopía láser en tu hospital?",
                        "opciones": [
                            {"t": "Ablación fetoscópica con láser de las anastomosis placentarias (referencia urgente a centro de terapia fetal)", "ok": True, "ir": "n3", "fb": "Exacto: el láser fetoscópico (técnica Solomon) es el tratamiento de elección entre 16 y 26 semanas y exige traslado expedito."},
                            {"t": "Amniorreducciones seriadas cada tres días como tratamiento definitivo", "ok": False, "ir": "n2", "fb": "No interrumpen las anastomosis y pueden provocar desprendimiento o dificultar la fetoscopía posterior."},
                            {"t": "Iniciar indometacina por cuatro semanas para reducir el líquido del receptor", "ok": False, "ir": "n2", "fb": "Carece de indicación curativa en STFF y conlleva riesgo renal fetal grave (alerta FDA 2020)."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras la ablación láser exitosa, la paciente desarrolla contracciones frecuentes a las 26+4 semanas con dilatación progresiva y acude además con sospecha de preeclampsia leve. Confirmas embarazo RhD negativo sin anticuerpos. ¿Qué paquete preventivo y de seguridad completas?",
                        "opciones": [
                            {"t": "Omitir esteroides antenatales porque los gemelos maduran antes", "ok": False, "ir": "n3", "fb": "El esquema único de esteroides antenatales está indicado en <34 semanas con riesgo de parto en <7 días."},
                            {"t": "Corticosteroides antenatales (<34 sem), MgSO4 neuroprotector si parto inminente <32 sem (ajustando a 1 g/h o suspender si Cr >1.1 o diuresis <30 mL/h) e inmunoglobulina anti-D tras procedimiento invasivo", "ok": True, "ir": "fin", "fb": "Plan integral perfecto: cubres maduración pulmonar, neuroprotección renalmente segura y profilaxis anti-D."},
                            {"t": "Dar de alta a domicilio sin tocólisis ni profilaxis anti-D", "ok": False, "ir": "n3", "fb": "Pone en riesgo tanto prematurez extrema como sensibilización materna."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la secuencia clínica de terapia fetal en STFF estadio III: estadificación de Quintero, referencia urgente para ablación láser fetoscópica, maduración pulmonar, neuroprotección ajustada y profilaxis anti-D.",
                    },
                },
            },
            "guias": [
                {"nombre": "RCOG Green-top Guideline No. 8 — Amniocentesis and Chorionic Villus Sampling", "anio": 2021, "url": "https://doi.org/10.1111/1471-0528.16821"},
                {"nombre": "ISUOG Practice Guidelines — Invasive procedures for prenatal diagnosis", "anio": 2016, "url": "https://doi.org/10.1002/uog.15945"},
                {"nombre": "SMFM Consult Series #72 — Twin-twin transfusion syndrome and TAPS", "anio": 2024, "url": "https://doi.org/10.1016/j.ajog.2024.07.017"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b1-isoinmunizacion-anemia-fetal",
            "numero": 4,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Isoinmunización materno-fetal y anemia fetal",
            "subtitulo": "Fisiopatología de la enfermedad hemolítica perinatal, profilaxis sistemática con inmunoglobulina anti-D y prueba de Kleihauer-Betke, seguimiento de anticuerpos irregulares y títulos críticos (excepción anti-Kell), técnica estricta del Doppler PSV-ACM (>1.5 MoM), transfusión intrauterina y momento del nacimiento",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ruta completa de la aloinmunización eritrocitaria: prevención con anti-D y cálculo de hemorragia fetomaterna, títulos críticos frente a anti-Kell, medición estandarizada de PSV-ACM (>1.5 MoM), transfusión intrauterina y prevención de hidrops",
            "preguntaInicial": "Una paciente O RhD negativa sensibilizada en su segundo embarazo acude a las 22+0 semanas con anticuerpos anti-Kell en título de 1:8; su médico de primer nivel propone repetir títulos cada mes y esperar a que alcancen 1:32 antes de pedir Doppler. ¿Por qué esta conducta puede ocasionar hidrops y muerte fetal súbita?",
            "resumen": {
                "intro": "La profilaxis universal con inmunoglobulina anti-D redujo drásticamente la enfermedad hemolítica RhD grave, pero los casos por omisión profiláctica o anticuerpos atípicos como anti-Kell y anti-c persisten como causa prevenible de anemia fetal e hidrops. Dominar el umbral crítico de anticuerpos, el Doppler de arteria cerebral media y la transfusión intrauterina permite intervenir antes de la descompensación fetal.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología y prevención primaria con inmunoglobulina anti-D",
                        "rotulos": [
                            "Hemólisis IgG fetal",
                            "Profilaxis anti-D",
                            "Eventos sensibilizantes",
                            "Kleihauer-Betke",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b1-svg-isoinmunizacion-psv",
                            "Algoritmo visual de profilaxis anti-D, títulos críticos con excepción anti-Kell, técnica Doppler PSV-ACM (>1.5 MoM) y manejo con transfusión intrauterina.",
                        ),
                        "puntos": [
                            "La aloinmunización ocurre cuando eritrocitos fetales que expresan un antígeno paterno ausente en la madre (como RhD, c, E o Kell) pasan a la circulación materna e inducen respuesta primaria IgM seguida de memoria IgG. A diferencia de la IgM, la IgG atraviesa activamente la placenta, opsoniza los eritrocitos fetales y desencadena hemólisis extravascular en bazo e hígado, eritropoyesis extramedular, insuficiencia cardiaca de alto gasto, hidrops y muerte.",
                            "Según ACOG Practice Bulletin 181, toda gestante RhD negativa con Coombs indirecto negativo recibe profilaxis antenatal rutinaria de 300 microgramos (1,500 UI) IM de inmunoglobulina anti-D alrededor de la semana 28 (28–30 sem) y una dosis adicional de 300 microgramos dentro de las primeras 72 horas posparto si el recién nacido es RhD positivo. Esta doble estrategia reduce la sensibilización por debajo del 0.2 %.",
                            "Debe administrarse además profilaxis anti-D tras eventos potencialmente sensibilizantes: amenaza de aborto o pérdida gestacional, embarazo ectópico o mola, versión cefálica externa, trauma abdominal cerrado, placenta previa sangrante o procedimientos invasivos (BVC, amniocentesis, cordocentesis). Si se omitió accidentalmente el plazo de 72 horas tras un evento o parto, aún conserva beneficio parcial administrarla hasta los 28 días.",
                            "Una dosis estándar de 300 microgramos protege frente a 30 mililitros de sangre fetal total (15 mL de masa eritrocitaria fetal). Tras parto o trauma abdominal se efectúa inicialmente prueba de roseta cualitativa seguida de Kleihauer-Betke cuantitativa para detectar hemorragias fetomaternas mayores. Se administra un frasco adicional de 300 mcg por cada 30 mL de sangre fetal estimada, redondeando hacia arriba si el residuo decimal alcanza >=0.5.",
                        ],
                    },
                    {
                        "titulo": "Seguimiento de la gestante aloinmunizada y títulos críticos",
                        "rotulos": [
                            "Antígeno paterno",
                            "Título crítico",
                            "Excepción anti-Kell",
                            "Hidrops previo",
                        ],
                        "puntos": [
                            "Cuando el tamizaje detecta un anticuerpo irregular clínicamente significativo (anti-D, anti-c, anti-E, anti-Kell, anti-Fya), el primer paso es precisar su especificidad, revisar antecedente de transfusiones o hidrops previo y determinar el estatus antigénico paterno (heterocigoto frente a homocigoto) cuando la pareja es accesible y confiable. Si el feto resulta negativo mediante ADN fetal libre para RHD o amniocentesis selectiva, se evita vigilancia agresiva innecesaria.",
                            "En el primer embarazo sensibilizado sin pérdida previa por anemia, se cuantifican títulos de Coombs indirecto cada 2 a 4 semanas desde la consulta inicial (ACOG Practice Bulletin 192). El título crítico —habitualmente >=1:16 (o >=1:32 según el método de cada laboratorio)— señala riesgo significativo de anemia moderada o grave y obliga a abandonar el seguimiento solo por títulos para iniciar vigilancia Doppler fetal.",
                            "Los anticuerpos anti-Kell (K1) constituyen una excepción clínica letal: además de hemólisis, suprimen directamente la eritropoyesis en los precursores eritroides de la médula fetal. Por ello pueden provocar anemia fetal profunda e hidrops con títulos maternos bajos (como 1:8 o incluso 1:4). Toda gestante con anti-Kell y riesgo de feto K positivo amerita vigilancia Doppler PSV-ACM directa sin esperar alcanzar títulos de 1:16 o 1:32.",
                            "Una vez que la paciente ha tenido un feto afectado previamente por anemia grave, hidrops o requerimiento de transfusión intrauterina, los títulos maternos dejan de predecir de manera fiable la severidad en embarazos posteriores. En ese escenario se omite esperar elevación del título y se inicia vigilancia Doppler seriada de la arteria cerebral media desde las 16 a 18 semanas de gestación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una segundigesta O RhD negativa tiene antecedente de hijo previo que requirió dos transfusiones intrauterinas. En este embarazo su Coombs indirecto anti-D inicial a las 12 semanas reporta título 1:4. ¿Puedes vigilarla solo con títulos mensuales?",
                            "respuesta": "No. En pacientes con antecedente de anemia fetal grave previa, los títulos ya no predicen la gravedad actual. Se determina riesgo fetal (paterno o cfDNA) y se inicia vigilancia Doppler PSV-ACM directa desde semana 16–18 sin esperar títulos críticos.",
                        },
                    },
                    {
                        "titulo": "Doppler de velocidad pico sistólica de la arteria cerebral media (PSV-ACM)",
                        "rotulos": [
                            "Fisiología hiperdinámica",
                            "Ángulo cercano a 0°",
                            "Cortes en MoM",
                            "Límites >35 sem",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Precisión técnica del Doppler espectral pulsado a la cabecera: ventana axial apropiada, insonación coaxial casi a cero grados y ausencia de compresión craneal excesiva.",
                        ),
                        "puntos": [
                            "Conforme desciende el hematocrito fetal, disminuyen la viscosidad sanguínea y el contenido arterial de oxígeno, aumentando el gasto cardiaco fetal para preservar el aporte cerebral. Esto eleva la velocidad pico sistólica en la arteria cerebral media (PSV-ACM), permitiendo detectar no invasivamente anemia moderada o grave con sensibilidad cercana al 100 % y tasa de falsos positivos cercana al 12 %, reemplazando casi por completo la antigua espectrofotometría amniótica (delta OD450).",
                            "La validez del estudio depende de una técnica rigurosa (SMFM Clinical Guideline #8): obtener corte axial cerebral del polígono de Willis sin comprimir el cráneo fetal (la compresión reduce falsamente el flujo), ampliar la imagen, identificar la ACM proximal más cercana al transductor y colocar la muestra de 1 milímetro justo tras su origen de la carótida interna. El ángulo de insonación debe ser cercano a 0 grados (idealmente sin corrección angular ni >15–20°), midiendo el pico de tres ondas uniformes sin taquicardia ni respiración fetal.",
                            "La velocidad absoluta en centímetros por segundo asciende fisiológicamente con la edad gestacional; por ello siempre se convierte a múltiplos de la mediana (MoM) de Mari para esa semana. Una PSV-ACM <=1.29 MoM sugiere anemia ausente o leve (seguimiento cada 1 a 2 semanas); valores entre 1.29 y 1.50 MoM obligan a vigilancia semanal más estrecha; y una PSV-ACM >1.50 MoM repetida y confirmada predice anemia fetal moderada o grave.",
                            "El rendimiento de la PSV-ACM decae notablemente después de las 35 semanas por aumento de falsos positivos fisiológicos y también pierde precisión tras una primera transfusión intrauterina, porque la sangre adulta transfundida posee mayor rigidez eritrocitaria y viscosidad distinta a la hemoglobina fetal. Después de la primera o segunda transfusión suele preferirse programar el siguiente procedimiento mediante caída estimada del hematocrito (~1 % diario) y velocidad ACM ajustada.",
                        ],
                    },
                    {
                        "titulo": "Otras causas de anemia fetal no inmune y diagnóstico diferencial",
                        "rotulos": [
                            "Parvovirus B19",
                            "Talasemia y hemorragia",
                            "Hidrops no inmune",
                            "Trazo sinusoidal",
                        ],
                        "puntos": [
                            "El hidrops fetal se define por acumulación anormal de líquido en >=2 compartimentos (ascitis, derrame pleural, pericárdico o edema cutáneo >=5 mm). Antes de asumir causa isoinmune basta un Coombs indirecto materno negativo para orientarse al hidrops no inmune (~85–90 % de los casos actuales), cuya investigación sistemática exige ecocardiografía fetal, estudio cromosómico con microarreglos, tamizaje infeccioso y PSV-ACM.",
                            "Entre las causas hematológicas no inmunes sobresale el parvovirus B19 (eritema infeccioso): destruye directamente progenitores eritroides (eritroblastos) causando crisis aplásica fetal severa transitoria e incluso miocarditis. Se confirma mediante serología IgM/IgG materna y reacción en cadena de la polimerasa en líquido amniótico; suele vigilarse con PSV-ACM semanal durante 8 a 12 semanas tras la infección materna y responder notablemente a una sola transfusión intrauterina.",
                            "Otras causas no inmunes de anemia grave incluyen alfa-talasemia homocigota (hidrops de Bart, con cardiomegalia marcada y placenta engrosada), hemorragia fetomaterna masiva aguda espontánea (puede presentarse con disminución brusca de movimientos fetales y trazo sinusoidal), secuencia anemia-policitemia gemelar (TAPS) y malformaciones arteriovenosas placentarias como el corioangioma gigante.",
                            "El patrón cardiotocográfico sinusoidal persistente (oscilación suave uniforme de 3 a 5 ciclos por minuto con amplitud de 5 a 15 lpm y ausencia de variabilidad o aceleraciones) constituye un signo ominoso de anemia fetal grave aguda o acidosis hipóxica extrema. Exige evaluación obstétrica y Doppler inmediata sin esperar monitoreo rutinario, y nacimiento expedito o cordocentesis según edad gestacional.",
                        ],
                    },
                    {
                        "titulo": "Transfusión intrauterina (TIU) y preparación hemodinámica",
                        "rotulos": [
                            "Umbral Hto <30 %",
                            "Sangre irradiada",
                            "Vía intravascular",
                            "Meta y riesgos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Seguridad transfusional estricta y compatibilidad de componentes sanguíneos: selección, irradiación, leucorreducción y prevención de complicaciones inmunológicas o metabólicas.",
                        ),
                        "puntos": [
                            "Ante una PSV-ACM persistentemente >1.50 MoM antes de las 34–35 semanas o ante hidrops fetal incipiente, se prepara cordocentesis con transfusión intrauterina simultánea en un centro terciario. Se extrae muestra fetal inicial para hematocrito, hemoglobina, grupo/Rh y reticulocitos; si el hematocrito fetal resulta <30 % (o hemoglobina >=2 desviaciones estándar bajo la mediana para la edad gestacional), se inicia la transfusión de inmediato en la misma punción.",
                            "La sangre empleada debe cumplir especificaciones estrictas: concentrado eritrocitario grupo O RhD negativo (o compatible con anticuerpo materno específico, por ejemplo K negativo si anti-Kell), fresco (<7 días para evitar hiperpotasemia), leucorreducido, negativo para citomegalovirus, irradiado (para prevenir enfermedad injerto contra huésped fetal) y fuertemente concentrado con hematocrito de 75 a 85 % para no sobrecargar el volumen fetal.",
                            "La transfusión intravascular en la vena umbilical de la raíz placentaria es el método estándar desde semana 18–20, calculando el volumen según edad gestacional, peso estimado y hematocrito inicial frente a la meta de 40 a 45 % (en fetos con hidrops severo se evita elevar abruptamente el hematocrito en una sola sesión por riesgo de falla cardiaca). La vía intraperitoneal solo se emplea como rescate en gestaciones muy precoces (<18 sem) o acceso vascular imposible.",
                            "Las complicaciones incluyen bradicardia transitoria, sangrado del cordón, sobrecarga circulatoria, rotura de membranas, infección y pérdida fetal (1 a 2 % por procedimiento en fetos sin hidrops y mayor en hidrópicos). La supresión de eritropoyesis tras transfusiones seriadas condiciona en el recién nacido anemia hiporregenerativa tardía en semanas 2 a 8 de vida, por lo cual se requiere vigilancia pediátrica y seguimiento de hemoglobina posnatal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un centro de segundo nivel enviará una unidad de sangre para transfusión intrauterina en un feto de 26 semanas con anemia por anti-D. ¿Qué cinco atributos mínimos debe cumplir ese concentrado eritrocitario?",
                            "respuesta": "O RhD negativo (compatible con suero materno), fresco (<7 días), leucorreducido, CMV negativo, irradiado y concentrado a un hematocrito elevado de 75 a 85 %.",
                        },
                    },
                    {
                        "titulo": "Momento del parto, vigilancia neonatal y consejería futura",
                        "rotulos": [
                            "Momento del parto",
                            "Parto vs TIU",
                            "Cuidado neonatal",
                            "Consejería futura",
                        ],
                        "puntos": [
                            "En gestaciones aloinmunizadas estables sin signos de anemia grave (PSV-ACM siempre <=1.5 MoM), suele recomendarse nacimiento entre 37+0 y 38+6 semanas para evitar mayor exposición placentaria tardía y falsos positivos del Doppler. Si el feto recibió transfusiones intrauterinas seriadas, la última suele efectuarse alrededor de las 34 a 35 semanas y el parto se planifica entre las 35+0 y 37+0 semanas (individualizando tras curso de corticosteroides antenatales cuando proceda).",
                            "Pasadas las 35+0 semanas, el riesgo acumulado de una nueva cordocentesis con transfusión intrauterina suele superar el riesgo de un nacimiento prematuro tardío controlado. Por ello, ante anemia confirmada o sospechada >=35 semanas se prefiere la interrupción planeada en unidad con terapia neonatal lista para fototerapia intensiva, inmunoglobulina intravenosa o exanguinotransfusión si las bilirrubinas alcanzan umbrales críticos.",
                            "La aloinmunización aislada NO es indicación obligatoria de cesárea: la vía vaginal resulta segura cuando las condiciones obstétricas y el monitoreo fetal son favorables, evitando siempre trauma innecesario o partos instrumentados difíciles en fetos con posible trombocitopenia concomitante. Se envía sangre de cordón para grupo, Rh, Coombs directo, hemoglobina, reticulocitos y bilirrubinas totales para intervención pediátrica inmediata.",
                            "Es fundamental informar a la madre sensibilizada que los anticuerpos IgG suelen persistir de por vida y agravarse progresivamente en gestaciones futuras con fetos antígeno-positivos (en especial anti-D y anti-Kell). Al egreso se ofrece anticoncepción segura, se documenta claramente la especificidad del anticuerpo en su cartilla clínica y se planifica valoración preconcepcional para estudiar genotipo paterno o considerar alternativas reproductivas si hay pérdidas graves recurrentes.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía de acción según PSV-ACM y contexto de aloinmunización",
                    "columnas": ["Escenario o valor PSV-ACM", "Interpretación clínica", "Conducta recomendada"],
                    "filas": [
                        ["Anti-D <1:16 sin antecedente grave", "Bajo riesgo actual de anemia", "Coombs indirecto seriado c/2–4 sem"],
                        ["Anti-Kell (cualquier título bajo) o hidrops previo", "Riesgo alto aun con título bajo", "Doppler PSV-ACM directo desde sem 16–18"],
                        ["PSV-ACM <=1.29 MoM", "Anemia ausente o leve", "Repetir Doppler c/1–2 sem"],
                        ["PSV-ACM 1.29–1.50 MoM", "Zona gris / vigilancia estrecha", "Repetir Doppler semanal"],
                        ["PSV-ACM >1.50 MoM (<34–35 sem)", "Anemia moderada a grave probable", "Cordocentesis con TIU preparada (Hto <30 %)"],
                    ],
                },
                "banderas_rojas": [
                    "Esperar a que los anticuerpos anti-Kell alcancen título de 1:16 o 1:32 antes de iniciar Doppler PSV-ACM, arriesgando supresión medular e hidrops súbito.",
                    "Basar el seguimiento de una paciente con antecedente de transfusión intrauterina o hidrops previo únicamente en títulos maternos seriados.",
                    "Comprimir intensamente el cráneo fetal o medir la PSV-ACM con ángulo de insonación >20–30°, ocasionando falsos negativos que enmascaran anemia grave.",
                    "Transfundir sangre no irradiada, vieja o con hematocrito bajo durante una transfusión intrauterina, exponiendo a hiperpotasemia, sobrecarga o EICH.",
                    "Ignorar un trazo cardiotocográfico sinusoidal persistente tras trauma abdominal o disminución aguda de movimientos fetales (sospecha de hemorragia fetomaterna).",
                ],
                "perlas": [
                    "300 mcg IM de anti-D cubren hasta 30 mL de sangre fetal total (15 mL de eritrocitos fetales); cuantifica siempre con Kleihauer-Betke tras eventos mayores.",
                    "El anti-Kell suprime directamente la eritropoyesis fetal: requiere Doppler PSV-ACM temprano sin esperar los títulos críticos de 1:16–1:32.",
                    "La PSV-ACM debe medirse en el tercio proximal cercano al transductor, con ángulo cercano a 0° y sin presión excesiva sobre el cráneo fetal.",
                    "Ante parvovirus B19 agudo materno, vigila semanalmente PSV-ACM durante 8 a 12 semanas por riesgo de crisis aplásica fetal reversible con TIU.",
                    "El estándar de transfusión intrauterina es concentrado O RhD negativo, fresco (<7 días), leucorreducido, CMV negativo, irradiado y Hto 75–85 %.",
                    "Después de la semana 35, la PSV-ACM acumula falsos positivos y suele preferirse el nacimiento planeado en lugar de una nueva cordocentesis.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tema cuatro de R3 Bloque 1: isoinmunización materno-fetal y anemia fetal. Dominar prevención anti-D, excepciones peligrosas como anti-Kell y Doppler PSV-ACM salva fetos antes del hidrops.",
                "puentes": [
                    "Comencemos con la fisiopatología de la aloinmunización, la profilaxis anti-D estándar y el cálculo exacto con la prueba de Kleihauer-Betke.",
                    "Revisemos el seguimiento de títulos críticos y por qué el anticuerpo anti-Kell y el hidrops previo jamás esperan a 1:16 o 1:32.",
                    "Profundicemos en la técnica exacta del Doppler PSV-ACM en MoM y por qué pierde precisión tras la semana 35 o después de transfundir.",
                    "Repasemos causas no inmunes como parvovirus B19, alfa-talasemia, hemorragia fetomaterna y la alarma del trazo sinusoidal.",
                    "Detallaremos la transfusión intrauterina: umbral de hematocrito menor al 30 %, atributos obligatorios de la sangre y complicaciones clave.",
                    "Cerremos con el calendario seguro de nacimiento, los cuidados neonatales inmediatos y la consejería para embarazos futuros.",
                ],
                "cierre": "Cuando sospeches anemia fetal, recuerda: previene con anti-D a tiempo, respeta la excepción anti-Kell y mide la PSV-ACM con ángulo cero para intervenir antes del hidrops.",
            },
            "tarjetas": [
                card("¿Cuántos mililitros de sangre fetal total protege una dosis estándar de 300 mcg (1,500 UI) IM de inmunoglobulina anti-D?", "Hasta 30 mililitros de sangre fetal total (equivalentes a 15 mililitros de masa eritrocitaria fetal)."),
                card("¿Cuándo se administran de rutina las dosis profilácticas de inmunoglobulina anti-D en una mujer RhD negativa con Coombs indirecto negativo?", "300 mcg IM alrededor de la semana 28 (28–30 sem) y una segunda dosis de 300 mcg IM dentro de las 72 horas posteriores al parto de un neonato RhD positivo."),
                card("¿Qué prueba cuantitativa determina si se requieren dosis adicionales de anti-D tras parto, trauma abdominal o hemorragia fetomaterna sospechada?", "La prueba de Kleihauer-Betke (tras roseta cualitativa inicial), administrando un frasco de 300 mcg IM por cada 30 mL de sangre fetal estimada."),
                card("¿Por qué el anticuerpo anti-Kell (K1) es una excepción crítica frente a la regla habitual de esperar títulos de 1:16 o 1:32?", "Porque además de hemólisis suprime directamente la eritropoyesis en la médula ósea fetal, provocando anemia grave e hidrops incluso con títulos bajos (1:4 o 1:8)."),
                card("En una gestante con antecedente de hijo previo que requirió transfusión intrauterina o desarrolló hidrops, ¿qué valor tienen los títulos seriados de Coombs?", "Pierden utilidad para predecir la severidad actual: se inicia vigilancia Doppler PSV-ACM directa desde las 16–18 semanas si el feto es o podría ser antígeno-positivo."),
                card("¿Cuál es la técnica correcta para obtener una medición confiable de PSV-ACM en el tamizaje de anemia fetal?", "Corte axial del polígono de Willis sin comprimir el cráneo, vaso proximal cercano al transductor, muestra de 1 mm tras su origen y ángulo de insonación cercano a 0°."),
                card("¿Qué umbral de PSV-ACM expresado en MoM de Mari predice anemia fetal moderada a grave y justifica preparar cordocentesis?", "Una PSV-ACM >1.50 MoM confirmada (mientras <=1.29 MoM sugiere anemia ausente/leve y 1.29–1.50 MoM exige vigilancia semanal estrecha)."),
                card("¿Por qué disminuye la precisión de la PSV-ACM para predecir anemia después de la semana 35 y tras una primera transfusión intrauterina?", "Tras semana 35 aumentan los falsos positivos fisiológicos; tras transfusión, los eritrocitos adultos modifican rigidez y viscosidad reduciendo el aumento de velocidad."),
                card("¿Qué infección viral materna causa anemia fetal aplásica no inmune transitoria y durante cuánto tiempo se vigila con PSV-ACM semanal?", "El parvovirus B19, que destruye eritroblastos fetales; exige vigilancia semanal con PSV-ACM durante 8 a 12 semanas tras la infección materna aguda."),
                card("¿Qué patrón del registro cardiotocográfico sugiere fuertemente anemia fetal grave aguda o hemorragia fetomaterna catastrófica?", "Un trazo sinusoidal persistente (ondas suaves uniformes de 3–5 ciclos/min, amplitud 5–15 lpm, sin variabilidad ni aceleraciones)."),
                card("¿Qué requisitos debe cumplir el concentrado eritrocitario utilizado en una transfusión intrauterina fetal?", "Grupo O RhD negativo (y compatible con anticuerpos maternos), fresco (<7 días), leucorreducido, CMV negativo, irradiado y concentrado con Hto de 75–85 %."),
                card("¿En qué hematocrito fetal durante la cordocentesis suele iniciarse la transfusión intrauterina y cuál es la edad habitual de parto tras TIU seriadas?", "Se transfunde ante hematocrito fetal <30 % (o Hb >=2 DE bajo la mediana) hacia meta de 40–45 %, y suele planearse el parto entre 35+0 y 37+0 semanas."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante RhD negativa con Coombs indirecto negativo sufre un accidente automovilístico leve en la semana 31. La roseta cualitativa resulta positiva y la prueba de Kleihauer-Betke estima 75 mL de sangre fetal total en circulación materna. ¿Cuántas dosis de 300 mcg de anti-D deben administrarse?",
                    [
                        ("1 dosis única de 300 mcg porque es el tope por embarazo", False, "Cada dosis de 300 mcg cubre solo 30 mL de sangre fetal total."),
                        ("2 dosis (600 mcg), dejando sin cubrir los 15 mL restantes", False, "75 / 30 = 2.5; dejar residuo sin cubrir permite aloinmunización."),
                        ("3 dosis de 300 mcg (900 mcg en total) redondeando 2.5 hacia arriba", True, "Exacto: 75 mL / 30 mL = 2.5; cuando la fracción decimal es >=0.5 se redondea al entero superior (3 frascos)."),
                        ("Ninguna dosis porque ya recibió su profilaxis rutinaria de semana 28", False, "Ante hemorragia fetomaterna importante debe cuantificarse y cubrirse el exceso."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente de 20+3 semanas presenta anticuerpo anti-Kell positivo con título 1:8 y pareja confirmada heterocigota (K/k). ¿Cuál es el plan correcto de vigilancia fetal?",
                    [
                        ("Repetir títulos mensuales y pedir Doppler solo si supera 1:32", False, "Error peligroso: el anti-Kell suprime eritropoyesis y provoca anemia grave incluso con títulos <=1:8."),
                        ("Iniciar vigilancia Doppler seriada de PSV-ACM de inmediato sin esperar títulos críticos", True, "Correcto: ACOG PB 192 y SMFM destacan la excepción anti-Kell, iniciando evaluación fetal temprana por Doppler."),
                        ("Realizar cesárea inmediata a las 20 semanas", False, "Prematurez previable injustificada."),
                        ("Administrar inmunoglobulina anti-D para neutralizar los anticuerpos anti-Kell", False, "La anti-D solo previene formación primaria de anti-D en no sensibilizadas."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes ajustes técnicos durante la medición de la PSV-ACM puede provocar un resultado FALSAMENTE BAJO y ocultar una anemia fetal grave?",
                    [
                        ("Colocar la muestra en la ACM más cercana al transductor con ángulo de 0°", False, "Esa es precisamente la técnica correcta."),
                        ("Insonar la arteria con un ángulo muy abierto (>30–40°) o comprimir excesivamente el cráneo fetal con el transductor", True, "Exacto: el coseno del ángulo subestima la velocidad real y la compresión craneal reduce el flujo cerebral falsamente."),
                        ("Ampliar la imagen hasta visualizar el polígono de Willis completo", False, "Es un paso de control de calidad recomendado."),
                        ("Medir tres picos sistólicos uniformes en ausencia de movimientos respiratorios", False, "Asegura mayor reproducibilidad."),
                    ],
                ),
                preg(
                    4,
                    "En una mujer de 27+2 semanas con aloinmunización anti-D en título 1:64, el Doppler de arteria cerebral media reporta PSV-ACM de 1.72 MoM confirmada en dos mediciones separadas. ¿Qué conducta procede?",
                    [
                        ("Repetir el Doppler dentro de cuatro semanas", False, "Una PSV-ACM >1.50 MoM predice anemia fetal moderada/grave con riesgo inminente de hidrops."),
                        ("Programar cordocentesis en centro terciario con sangre preparada para transfusión intrauterina inmediata si Hto <30 %", True, "Correcto: antes de las 34–35 semanas, PSV-ACM >1.50 MoM indica evaluación invasiva y TIU en el mismo acto."),
                        ("Administrar eritropoyetina materna oral", False, "No atraviesa la placenta ni trata la hemólisis fetal."),
                        ("Realizar amniocentesis para delta OD450 antes de considerar transfusión", False, "El Doppler PSV-ACM reemplazó a la amniocentesis seriada para delta OD450."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de los siguientes componentes sanguíneos es el adecuado para una transfusión intrauterina fetal a las 26 semanas por enfermedad hemolítica anti-D?",
                    [
                        ("Sangre entera RhD positiva de más de 21 días sin irradiar", False, "Provocaría hemólisis masiva, hiperpotasemia y enfermedad injerto contra huésped."),
                        ("Concentrado eritrocitario O RhD negativo, <7 días, leucorreducido, CMV negativo, irradiado y con Hto de 75–85 %", True, "Exacto: reúne todas las garantías de compatibilidad, seguridad infecciosa, inmunológica y bajo volumen."),
                        ("Concentrado eritrocitario RhD negativo con Hto de 45 % para igualar el volumen total", False, "Un hematocrito bajo exige demasiado volumen y produce sobrecarga cardiaca fetal."),
                        ("Plasma fresco congelado ABO compatible", False, "El plasma no corrige la anemia eritrocitaria fetal."),
                    ],
                ),
                preg(
                    6,
                    "Una maestra de 24 semanas refiere contacto estrecho con brote de eritema infeccioso y su serología confirma IgM positiva para parvovirus B19. El ultrasonido inicial es normal. ¿Cuál es el seguimiento recomendado?",
                    [
                        ("Vigilar semanalmente con Doppler PSV-ACM durante 8 a 12 semanas por riesgo de crisis aplásica fetal", True, "Correcto: la supresión eritroide por parvovirus B19 puede causar anemia severa e hidrops semanas después de la infección materna."),
                        ("Indicar terminación inmediata del embarazo", False, "La mayoría de los fetos superan la infección sin complicaciones y la anemia es reversible con TIU."),
                        ("Dar inmunoglobulina anti-D cada dos semanas", False, "La anti-D no actúa contra virus."),
                        ("Dar de alta sin controles adicionales porque el parvovirus no afecta al feto", False, "Falso: el parvovirus B19 es una causa clásica de anemia no inmune e hidrops fetal."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente sensibilizada con anti-D a las 36+2 semanas tuvo su última transfusión intrauterina hace dos semanas y ahora presenta PSV-ACM límite de 1.56 MoM. ¿Cuál es la decisión más segura?",
                    [
                        ("Intentar una nueva transfusión intrauterina obligatoria a las 36+2 semanas y esperar hasta semana 41", False, "Pasadas las 35 semanas, el riesgo del procedimiento invasivo y los falsos positivos Doppler superan los beneficios frente al nacimiento."),
                        ("Planificar nacimiento entre 35+0 y 37+0 semanas en centro con neonatología preparada para manejo de hiperbilirrubinemia y anemia", True, "Exacto: a esta edad gestacional conviene finalizar con seguridad y tratar al recién nacido de forma directa."),
                        ("Diferir todo seguimiento hasta que inicie trabajo de parto espontáneo", False, "Incrementa riesgo de anemia grave e ictericia fetal."),
                        ("Administrar sulfato de magnesio neuroprotector porque es menor a 37 semanas", False, "La neuroprotección con MgSO4 aplica únicamente antes de las 32+0 semanas."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la causa más frecuente de aparición de un patrón sinusoidal persistente en el registro cardiotocográfico tras un golpe abdominal directo en el tercer trimestre?",
                    [
                        ("Sueño fisiológico fetal profundo", False, "El sueño reduce variabilidad temporalmente pero no produce ondas sinusoidales persistentes."),
                        ("Hemorragia fetomaterna aguda masiva con anemia fetal grave", True, "Correcto: el trazo sinusoidal persistente es señal de alarma de anemia severa o hipoxia aguda extrema."),
                        ("Efecto benigno de hierro oral materno", False, "El hierro oral no produce patrón sinusoidal."),
                        ("Hidratación intravenosa con solución salina", False, "No altera el trazo generando patrón sinusoidal."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Aloinmunización anti-D con PSV-ACM elevada en semana 29",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una tercigesta de 31 años, grupo O RhD negativa, que no recibió anti-D en su parto previo. Ahora cursa 29+1 semanas y su Coombs indirecto reporta anti-D en título de 1:64. El Doppler de arteria cerebral media muestra PSV-ACM de 67 cm/s (1.68 MoM para la edad gestacional), confirmada en una segunda lectura con ángulo de 4° y sin ascitis todavía. ¿Cuál es el diagnóstico funcional?",
                        "opciones": [
                            {"t": "Variación fisiológica benigna sin riesgo de anemia", "ok": False, "ir": "n1", "fb": "Una PSV-ACM de 1.68 MoM excede ampliamente el corte de 1.50 MoM."},
                            {"t": "Alta probabilidad de anemia fetal moderada a grave (estado prehidrópico) con indicación de evaluación invasiva", "ok": True, "ir": "n2", "fb": "Exacto: detectas oportunamente la anemia hiperdinámica antes de que se instaure hidrops fetal."},
                            {"t": "Hidrops fetal no inmune irreversible por trisomía 21", "ok": False, "ir": "n1", "fb": "Hay Coombs anti-D positivo de 1:64 y aún no existe hidrops."},
                        ],
                    },
                    "n2": {
                        "texto": "Decides referirla y preparar el procedimiento en centro de medicina materno-fetal nivel III. ¿Qué intervención realizas en el mismo acto si el hematocrito fetal resulta de 22 %?",
                        "opciones": [
                            {"t": "Cordocentesis en vena umbilical de inserción placentaria con transfusión intrauterina inmediata de concentrado O RhD negativo, fresco, leucorreducido, CMV negativo, irradiado y Hto 75–85 %", "ok": True, "ir": "n3", "fb": "Excelente manejo: elevas con seguridad el hematocrito fetal sin sobrecargar volumen ni exponer a EICH."},
                            {"t": "Transfusión de sangre materna total no irradiada directamente en la cavidad amniótica", "ok": False, "ir": "n2", "fb": "Contiene anticuerpos anti-D y no se absorbe en líquido amniótico."},
                            {"t": "Indicar cesárea urgente hoy mismo a las 29+1 semanas sin maduración pulmonar ni intento de TIU", "ok": False, "ir": "n2", "fb": "A las 29 semanas la TIU permite prolongar el embarazo con enorme beneficio sobre la prematurez."},
                        ],
                    },
                    "n3": {
                        "texto": "Al planear las siguientes semanas tras una TIU exitosa sin complicaciones, ¿qué esquema de seguimiento y momento de parto esperas?",
                        "opciones": [
                            {"t": "Repetir TIU según estimación de caída de hematocrito y PSV-ACM hasta cerca de semana 34–35, completando esteroides si hay riesgo de parto <34 sem y planeando nacimiento entre 35 y 37 semanas", "ok": True, "ir": "fin", "fb": "Conducta completa de nivel R3: consideras la pérdida de exactitud del Doppler tras transfusión y evitas TIU tardías >35 semanas."},
                            {"t": "Olvidar cualquier control porque una única TIU cura definitivamente la aloinmunización", "ok": False, "ir": "n3", "fb": "Los anticuerpos maternos siguen pasando la placenta y los eritrocitos transfundidos tienen vida limitada."},
                            {"t": "Aplicar inmunoglobulina anti-D para revertir los títulos 1:64 ya establecidos", "ok": False, "ir": "n3", "fb": "La anti-D nunca revierte una aloinmunización ya instalada."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la secuencia clínica de anemia fetal por aloinmunización anti-D: interpretación de PSV-ACM >1.5 MoM, cordocentesis con transfusión intrauterina de sangre irradiada/fresca y planeación segura del nacimiento.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 192 — Management of Alloimmunization During Pregnancy", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002528"},
                {"nombre": "ACOG Practice Bulletin No. 181 — Prevention of Rh D Alloimmunization", "anio": 2017, "url": "https://doi.org/10.1097/AOG.0000000000002232"},
                {"nombre": "SMFM Clinical Guideline #8 — The fetus at risk for anemia: diagnosis and management", "anio": 2015, "url": "https://doi.org/10.1016/j.ajog.2015.01.059"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b1-espectro-acrecion-placentaria",
            "numero": 5,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Espectro de acreción placentaria (placenta acreta/increta/percreta)",
            "subtitulo": "Epidemiología y factores de riesgo tras cesáreas previas, nomenclatura FIGO (acreta, increta, percreta), signos ecográficos en escala de grises y Doppler color, rol complementario de resonancia magnética, planeación multidisciplinaria en centro nivel III/IV, histerectomía cesárea con placenta in situ, manejo conservador selecto y protocolo HPP OMS/FIGO/ICM 2025",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo integral del espectro de acreción placentaria (PAS): estratificación de riesgo con placenta previa y cesáreas previas, signos ecográficos y resonancia, cirugía programada a las 34+0–35+6 semanas sin despegar placenta y paquete HPP OMS/FIGO/ICM 2025",
            "preguntaInicial": "Ingresa una paciente de 34+3 semanas con tres cesáreas previas y placenta previa anterior total que en Doppler muestra múltiples lagunas turbulentas, ausencia de zona clara retroplacentaria y vasos puente cruzando la serosa hacia la vejiga; ¿qué grado de invasión sospechas, cómo organizas la cesárea-histerectomía y qué error técnico precipitaría una hemorragia catastrófica?",
            "resumen": {
                "intro": "El espectro de acreción placentaria (placenta acreta, increta y percreta) se ha multiplicado paralelamente al incremento global de cesáreas y representa hoy una de las principales causas de hemorragia obstétrica masiva, histerectomía periparto y muerte materna. Para el residente de tercer año, sospecharlo prenatalmente, prohibir todo tacto o intento de despegamiento forzado y coordinar un equipo multidisciplinario salva vidas.",
                "secciones": [
                    {
                        "titulo": "Epidemiología, fisiopatología y clasificación FIGO del espectro",
                        "rotulos": [
                            "Grados FIGO",
                            "Cesáreas previas",
                            "Otros factores",
                            "Previa vs no previa",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b1-svg-acrecion-placentaria",
                            "Resumen de riesgo acumulado por cesáreas previas, hallazgos ecográficos y Doppler, cirugía programada sin despegar placenta y protocolo HPP OMS/FIGO/ICM 2025.",
                        ),
                        "puntos": [
                            "El espectro de acreción placentaria (PAS) se origina en una deficiencia de la decidua basal y de la capa de Nitabuch —usualmente sobre una cicatriz uterina previa— que permite el anclaje e invasión anómala del trofoblasto hacia el miometrio. Se clasifica en tres grados histopatológicos y clínicos (FIGO 2018): placenta acreta (adherencia superficial al miometrio sin invadirlo), increta (invasión profunda dentro del miometrio) y percreta (penetración de todo el espesor hasta la serosa o invasión a órganos vecinos como vejiga o parametrios).",
                            "El factor de riesgo individual más potente es la combinación de placenta previa con cesáreas previas. En presencia de placenta previa, el riesgo de PAS aumenta exponencialmente: cerca de 3 % sin cesárea previa, 11 % con una cesárea previa, 40 % con dos, 61 % con tres y 67 % con cuatro o más cesáreas previas. Incluso sin placenta previa, el antecedente quirúrgico incrementa el riesgo basal.",
                            "Otros factores relevantes incluyen legrados uterinos instrumentados repetidos, miomectomía previa con entrada a cavidad endometrial, resección histeroscópica de tabique o adherencias (síndrome de Asherman), fertilización asistida, edad materna avanzada y antecedente de irradiación pélvica. Una entidad precursora crítica del primer trimestre es el embarazo en cicatriz de cesárea previa, que sin tratamiento evoluciona con altísima frecuencia a acreción grave.",
                            "La ausencia de placenta previa NO excluye un trastorno del espectro en mujeres con cicatrices uterinas múltiples o miomectomía previa. En cualquier gestante con cesárea previa se impone siempre la obligación de documentar con precisión la relación entre la placenta anterior y el sitio de la cicatriz desde el primer trimestre, evitando diagnósticos sorpresa en el quirófano.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico prenatal: signos ecográficos y resonancia magnética",
                        "rotulos": [
                            "Escala de grises",
                            "Doppler color",
                            "Resonancia selectiva",
                            "Límite de imagen",
                        ],
                        "puntos": [
                            "El ultrasonido obstétrico (transabdominal con vejiga moderadamente llena y transvaginal cuidadoso) realizado por operador experimentado constituye el método diagnóstico de primera línea (sensibilidad ~85–90 %; especificidad >95 %). En escala de grises son clásicos: múltiples lagunas placentarias irregulares con aspecto en «queso suizo», pérdida de la zona clara hipoecoica retroplacentaria, adelgazamiento miometrial <1 milímetro e interrupción o abultamiento de la pared vesical.",
                            "El Doppler color aumenta notablemente la especificidad al demostrar flujo turbulento de alta velocidad (>15 cm/s) dentro de las lagunas, hipervascularidad uterovesical marcada, vasos puente perpendiculares que cruzan desde la placenta a través de la serosa hacia la pared vesical o parametrios, y un plexo vascular subplacentario denso. La evaluación temprana del embarazo en cicatriz entre semanas 6 y 9 también predice riesgo futuro.",
                            "La resonancia magnética pélvica sin gadolinio (no rutinaria ni superior al ultrasonido experto en placenta anterior) se reserva como complemento cuando la ecografía es equívoca, en placentas posteriores o laterales donde la acústica se dificulta, o para mapear la profundidad y extensión de invasión parametrial, cervical o vesical en sospecha de percreta antes de planear la disección quirúrgica.",
                            "ACOG/SMFM Obstetric Care Consensus No. 7 recalca que una imagen prenatal aparentemente normal NO descarta definitivamente la acreción cuando existen factores clínicos elevados (como placenta previa más tres cesáreas). La sospecha clínica alta obliga igualmente a referir a la paciente y preparar recursos quirúrgicos y de banco de sangre como si el espectro estuviera confirmado.",
                        ],
                    },
                    {
                        "titulo": "Regionalización, equipo multidisciplinario y momento de nacimiento",
                        "rotulos": [
                            "Nivel III/IV",
                            "Equipo dedicado",
                            "Ventana 34+0–35+6",
                            "Esteroides y no tacto",
                        ],
                        "puntos": [
                            "La evidencia demuestra menor mortalidad materna, menos pérdida sanguínea y menor uso de hemoderivados cuando los casos sospechados se manejan desde el diagnóstico en centros maternos de nivel III o IV con experiencia acumulada y protocolos de transfusión masiva activos. Toda paciente con placenta previa y cesárea previa amerita referencia temprana para mapeo y planeación sin esperar un sangrado urgente.",
                            "El equipo multidisciplinario ideal reúne ginecoobstetras expertos en cirugía pélvica compleja, ginecólogo oncólogo o cirujano pélvico, anestesiólogo obstétrico experimentado, urólogo (para cistoscopía o catéteres ureterales selectivos en sospecha de invasión vesical), banco de sangre con protocolo de transfusión masiva, radiología intervencionista si disponible, terapia intensiva adulta y neonatología avanzada.",
                            "Conforme a ACOG/SMFM Consensus No. 7 y FIGO 2018, el nacimiento programado en pacientes asintomáticas con sospecha de PAS se recomienda entre las 34+0 y 35+6 semanas de gestación, balanceando el riesgo de prematurez moderada frente a la probabilidad creciente de sangrado o trabajo de parto de emergencia con peores resultados. En caso de sangrado activo incontrolable o compromiso materno-fetal se interviene de inmediato.",
                            "Antes de la cirugía se optimiza la hemoglobina materna (hierro oral o intravenoso ante ferropenia) para aumentar la reserva eritrocitaria, se tipifica sangre con pruebas cruzadas reservadas en sala y se administra ciclo único de corticosteroides antenatales (betametasona 12 mg IM c/24 h × 2) antes del nacimiento planeado si aún no se recibió. El tacto digital vaginal está estrictamente contraindicado por la coexistencia frecuente de placenta previa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 31 semanas asintomática tiene dos cesáreas previas, placenta previa anterior y signos claros de increta en Doppler. ¿Debes programarla para las 39 semanas para madurez fetal?",
                            "respuesta": "No. Entre las semanas 36 y 39 se dispara la incidencia de sangrado masivo urgente y parto de emergencia con mucha mayor morbimortalidad. La ventana recomendada por ACOG/SMFM es 34+0 a 35+6 semanas con corticosteroides antenatales previos y equipo multidisciplinario.",
                        },
                    },
                    {
                        "titulo": "Técnica quirúrgica estándar: cesárea-histerectomía con placenta in situ",
                        "rotulos": [
                            "Histerotomía alta",
                            "Placenta in situ",
                            "Histerectomía total",
                            "Uréteres y anestesia",
                        ],
                        "puntos": [
                            "El estándar definitivo recomendado por ACOG/SMFM y FIGO es la histerectomía cesárea planeada dejando la placenta intacta in situ. Se prefiere incisión abdominal amplia (media infraumbilical o supraumbilical, o transversa amplia tipo Maylard si ofrece exposición equivalente) para inspeccionar el segmento anterior, los parametrios y la cúpula vesical antes de incidir el útero.",
                            "La histerotomía se realiza en una zona corporal o fúndica alta completamente alejada del borde placentario (frecuentemente guiada por ultrasonido estéril intraoperatorio). Una vez extraído el recién nacido, se pinza y secciona el cordón umbilical muy corto dejándolo dentro de la cavidad, se cierra rápidamente la histerotomía sin intentar explorar ni traccionar jamás la placenta, y se procede directamente a la histerectomía.",
                            "En sospecha de invasión vesical, debe considerarse colocación preoperatoria de catéteres ureterales doble J o cistoscopía intraoperatoria para identificar meatos. Si existe infiltración percreta inseparable de la pared vesical posterior, una cistotomía intencional controlada o resección parcial en cuña seguida de reparación en dos planos con apoyo urológico resulta mucho más segura que la disección forzada con desgarro catastrófico.",
                            "El uso rutinario de balones oclusivos profilácticos en arterias ilíacas internas carece de evidencia sólida uniforme y conlleva riesgo de trombosis, isquemia de miembros y disección vascular; se reserva a protocolos selectos en centros expertos. En cuanto a anestesia, tanto la neuroaxial combinada como la general son aceptables según riesgo de sangrado masivo, estabilidad hemodinámica y experiencia del anestesiólogo, garantizando accesos venosos gruesos (14–16 G) y línea arterial.",
                        ],
                    },
                    {
                        "titulo": "Reanimación hemostática y protocolo HPP OMS/FIGO/ICM 2025",
                        "rotulos": [
                            "Umbral OMS 2025",
                            "Oxitocina y TXA",
                            "Transfusión 1:1:1",
                            "Fibrinógeno y calcio",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Reanimación guiada por perfusión y control de choque hemorrágico obstétrico: accesos de grueso calibre, metas hemostáticas tempranas y prevención de la tríada letal.",
                        ),
                        "puntos": [
                            "La reanimación debe regirse por cuantificación gravimétrica real de pérdidas y los nuevos disparadores OMS/FIGO/ICM 2025: se activa el paquete de hemorragia posparto ante pérdida >=300 mililitros con signos de inestabilidad hemodinámica (hipovolemia) o >=500 mililitros acumulados en las primeras 24 horas. En el espectro de acreción las pérdidas suelen oscilar entre 2,000 y 5,000 mililitros, por lo que la activación temprana evita el choque descompensado.",
                            "Como uterotónicos (cuando aplica tras nacimiento o manejo conservador parcial, evitando promover despegamiento forzado si se planea histerectomía in situ), la dosis canónica de oxitocina consiste en 20 a 40 UI diluidas en 1,000 mililitros de cristaloide en infusión IV lenta, nunca en bolo rápido por riesgo de hipotensión y colapso. El ácido tranexámico (1 g IV en 10 minutos, repetible a los 30 minutos si persiste sangrado) debe administrarse antes de las 3 horas del inicio (ensayo WOMAN).",
                            "En sangrado grave o choque clase III–IV (o índice de choque >=1.4 como aviso de transfusión masiva), se activa de inmediato el protocolo transfusional balanceado en relación aproximada 1:1:1 de concentrados eritrocitarios, plasma fresco congelado y concentrados plaquetarios. No debe aguardarse el resultado de laboratorio para reponer factores cuando la paciente continúa sangrando abundantemente en quirófano.",
                            "Durante la reposición masiva resulta indispensable evitar la tríada letal de hipotermia (<35 °C con fluidos tibios y manta térmica), acidosis e hipocalcemia provocada por el citrato de los hemoderivados (reponer calcio intravenoso monitorizado). El fibrinógeno sérico debe mantenerse >=200 miligramos por decilitro mediante crioprecipitados o concentrado de fibrinógeno si desciende durante la coagulopatía dilucional o de consumo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una cesárea-histerectomía por placenta percreta la pérdida cuantificada alcanza 2,400 mL en 15 minutos con TA de 82/48 mmHg y FC de 128 lpm. ¿Qué medidas farmacológicas y transfusionales deben correr simultáneamente?",
                            "respuesta": "Activar protocolo de transfusión masiva balanceada (1:1:1 de eritrocitos, plasma y plaquetas), administrar ácido tranexámico 1 g IV (<3 h), vigilar calcio ionizado y fibrinógeno >=200 mg/dL, calentar fluidos y usar oxitocina solo en infusión lenta (20–40 UI/1,000 mL) si se requiere tono sin intentar despegar la placenta.",
                        },
                    },
                    {
                        "titulo": "Alternativas conservadoras, hallazgo inesperado y cuidado posoperatorio",
                        "rotulos": [
                            "Hallazgo sorpresa",
                            "Manejo conservador",
                            "Posoperatorio",
                            "Sepsis y trombosis",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Control de seguridad en transfusión masiva: prevención de coagulopatía dilucional, lesión pulmonar relacionada con transfusión (TRALI), sobrecarga circulatoria y vigilancia posoperatoria.",
                        ),
                        "puntos": [
                            "Si un cirujano se encuentra inesperadamente con una placenta percreta o sospecha fuerte de PAS al abrir el abdomen en un hospital sin recursos suficientes —y no existe sangrado activo ni compromiso fetal inmediato—, la conducta más segura consiste en NO abrir el útero ni despegar la placenta, cerrar la pared abdominal y trasladar urgentemente a la paciente estabilizada a un centro nivel III/IV. Si ya se extrajo al feto y la placenta no desprende, se deja in situ y se controla sangrado mientras llega apoyo experto.",
                            "Las alternativas conservadoras para preservar el útero se reservan únicamente a centros especializados y casos rigurosamente seleccionados con deseo reproductivo firme y consejería honesta sobre riesgos. Incluyen la resección focal miometrial con reconstrucción uterina (técnica de Triple-P o resección en cuña) en defectos pequeños bien delimitados, o el manejo expectante dejando la placenta in situ con antibióticos y seguimiento prolongado; sin embargo, este último conlleva tasas relevantes de infección grave, coagulopatía y reoperación urgente (histerectomía tardía >20–40 %).",
                            "En el posoperatorio inmediato se vigila estrechamente estabilidad hemodinámica, diuresis (>0.5 mL/kg/h), drenajes pélvicos (sangrado oculto o fuga urinaria), calcio, fibrinógeno, función renal y lesión pulmonar postransfusional (TRALI/TACO). Cuando se requirió empaquetamiento pélvico de control de daños, se planea desempaquetamiento controlado entre 24 y 48 horas tras corregir acidosis, temperatura y coagulopatía.",
                            "Toda mujer con sangrado masivo o cirugía prolongada debe recibir tromboprofilaxis mecánica desde el quirófano y farmacológica (heparina de bajo peso molecular) una vez estabilizada la hemostasia. Si presenta fiebre, hipotensión o leucocitosis por sepsis posquirúrgica, SMFM Consult 47 indica antibióticos en menos de 1 hora y bolo inicial de 1 a 2 litros de cristaloide con reevaluación hemodinámica. Al egreso se brinda apoyo psicológico, consejería reproductiva y documentación quirúrgica exacta.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Riesgo de PAS con placenta previa y conducta quirúrgica resumida",
                    "columnas": ["N.º cesáreas previas (con previa)", "Riesgo aproximado de PAS", "Principio clave de manejo"],
                    "filas": [
                        ["0 cesáreas previas", "~3 %", "Ecografía detallada + plan habitual"],
                        ["1 cesárea previa", "~11 %", "Buscar signos PAS + referencia temprana"],
                        ["2 cesáreas previas", "~40 %", "Nivel III/IV; planeación 34+0–35+6 sem"],
                        ["3 cesáreas previas", "~61 %", "Equipo multidisciplinario + placenta in situ"],
                        [">=4 cesáreas previas", "~67 %", "Histerectomía cesárea + protocolo masivo"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar tracción del cordón umbilical o alumbramiento manual forzado ante una placenta sospechosa de acreción o que no desprende espontáneamente.",
                    "Realizar tacto digital vaginal en una paciente con placenta previa y cesáreas previas buscando valorar dilatación cervical.",
                    "Abrir el útero sobre el lecho placentario anterior o insistir en resecar una percreta en un hospital sin banco de sangre masivo ni equipo entrenado.",
                    "Demorar la activación del protocolo de transfusión masiva (1:1:1) o del ácido tranexámico (>3 horas) esperando biometría o tiempos de coagulación.",
                    "Administrar oxitocina en bolo IV rápido (riesgo de hipotensión grave) o permitir hipotermia, hipocalcemia y fibrinógeno <200 mg/dL durante el sangrado.",
                ],
                "perlas": [
                    "La ausencia de signos ecográficos no excluye PAS cuando hay placenta previa más múltiples cesáreas: prepara siempre el entorno quirúrgico acorde al riesgo.",
                    "La histerectomía cesárea planeada entre 34+0 y 35+6 semanas con placenta in situ sigue siendo el estándar definitivo con menor mortalidad (ACOG/SMFM).",
                    "Si el diagnóstico es una sorpresa al abrir el abdomen sin sangrado ni urgencia fetal, no incidas el útero: cierra y refiere a un centro nivel III/IV.",
                    "Aplica los umbrales HPP OMS/FIGO/ICM 2025 (>=300 mL con inestabilidad o >=500 mL en 24 h), oxitocina lenta 20–40 UI/1,000 mL y TXA 1 g IV <3 horas.",
                    "En transfusión masiva corrige precozmente hipotermia (<35 °C), calcio ionizado y fibrinógeno (>=200 mg/dL) usando relación balanceada 1:1:1.",
                    "El embarazo en cicatriz de cesárea detectado en primer trimestre es el precursor anatómico temprano del espectro de acreción placentaria grave.",
                ],
            },
            "guion": {
                "entrada": "Cerramos Ginecología y Obstetricia R3 Bloque 1 con una de las emergencias más temibles de nuestra especialidad: el espectro de acreción placentaria. Preverlo prenatalmente y jamás despegar la placenta salva la vida materna.",
                "puentes": [
                    "Primero revisemos la fisiopatología decidual, los tres grados FIGO y cómo se dispara el riesgo con cada cesárea previa.",
                    "Pasemos al diagnóstico prenatal con signos en escala de grises, Doppler color y el rol selectivo de la resonancia magnética.",
                    "Veamos la regionalización obligatoria en centros nivel III/IV, el equipo multidisciplinario y la ventana óptima de 34+0 a 35+6 semanas.",
                    "Detallaremos la técnica estándar de histerectomía cesárea dejando la placenta in situ con histerotomía alta lejos del lecho vascular.",
                    "Alineemos la reanimación hemostática con los umbrales HPP OMS/FIGO/ICM 2025, oxitocina lenta, ácido tranexámico y transfusión masiva 1:1:1.",
                    "Cerremos con el manejo del hallazgo sorpresa intraoperatorio, alternativas conservadoras selectivas y vigilancia posoperatoria integral.",
                ],
                "cierre": "Frente a una placenta previa con cesáreas previas piensa siempre en acreción, refiere con tiempo a centro terciario y mantén intacta la placenta durante la histerectomía cesárea.",
            },
            "tarjetas": [
                card("¿Qué diferencia histopatológica y clínica separa a la placenta acreta, increta y percreta según FIGO 2018?", "Acreta: adherencia al miometrio sin invadirlo; increta: invasión dentro del miometrio; percreta: atraviesa todo el espesor hasta serosa u órganos vecinos como vejiga."),
                card("Con placenta previa anterior, ¿cómo escala el riesgo aproximado de espectro de acreción con 0, 1, 2, 3 y >=4 cesáreas previas?", "Aproximadamente 3 % (0 previas), 11 % (1), 40 % (2), 61 % (3) y 67 % (>=4 cesáreas previas)."),
                card("¿Qué cuatro signos ecográficos en escala de grises y Doppler color caracterizan al espectro de acreción placentaria?", "Lagunas placentarias irregulares turbulentas («queso suizo»), pérdida de la zona clara retroplacentaria, miometrio <1 mm y vasos puente uterovesicales o hipervascularidad subplacentaria."),
                card("¿Cuándo se utiliza la resonancia magnética pélvica sin gadolinio en la evaluación prenatal del espectro de acreción?", "Como estudio complementario en casos ecográficos equívocos, placentas posteriores/laterales o para delimitar extensión parametrial y vesical en sospecha de percreta."),
                card("¿Qué ventana gestacional recomiendan ACOG/SMFM Consensus No. 7 para el nacimiento programado en pacientes estables con sospecha de PAS?", "Entre 34+0 y 35+6 semanas de gestación en centro nivel III/IV con equipo multidisciplinario y corticosteroides antenatales previos."),
                card("¿Cuál es la conducta quirúrgica estándar definitiva ante sospecha alta de espectro de acreción en una cesárea planeada?", "Histerotomía corporal/fúndica alta lejos del lecho placentario e histerectomía cesárea total dejando la placenta intacta in situ (prohibido intentar despegarla)."),
                card("¿Qué debe hacer un obstetra si al abrir el abdomen descubre inesperadamente una placenta percreta antes de incidir el útero, sin sangrado ni urgencia fetal?", "No incidir el útero ni despegar la placenta; cerrar la pared abdominal y trasladar urgentemente a la paciente estabilizada a un centro nivel III/IV con equipo multidisciplinario."),
                card("¿Cuáles son los disparadores de paquete de tratamiento de hemorragia posparto según OMS/FIGO/ICM 2025?", "Pérdida sanguínea >=300 mL con signos de inestabilidad hemodinámica (hipovolemia) o >=500 mL en las primeras 24 horas posparto."),
                card("¿Cuál es la dosis y vía canónica de oxitocina y de ácido tranexámico en el manejo de la hemorragia posparto grave?", "Oxitocina 20–40 UI diluidas en 1,000 mL de cristaloide en infusión IV lenta (nunca bolo rápido) y ácido tranexámico 1 g IV en 10 min antes de 3 horas del inicio."),
                card("¿Qué metas bioquímicas y proporción transfusional guían la transfusión masiva durante una cesárea-histerectomía por PAS?", "Relación balanceada aproximada 1:1:1 (eritrocitos:plasma:plaquetas), fibrinógeno >=200 mg/dL, temperatura >35 °C y reposición de calcio ionizado."),
                card("¿Por qué el manejo expectante dejando la placenta in situ para preservar fertilidad se reserva solo a casos muy selectos en centros expertos?", "Porque se asocia a tasas elevadas de infección grave, coagulopatía, hemorragia secundaria e histerectomía de urgencia tardía (>20–40 %)."),
                card("¿Qué entidad del primer trimestre (6–9 semanas) se considera precursora temprana del espectro de acreción placentaria grave?", "El embarazo ectópico implantado en cicatriz de cesárea previa, que sin manejo oportuno suele progresar hacia invasión miometrial y percreta."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 33+4 semanas con tres cesáreas previas acude a control. La ecografía confirma placenta previa anterior total sin lograr visualizar con nitidez la pared vesical posterior en Doppler. ¿Cuál es el riesgo aproximado de PAS y la acción prioritaria?",
                    [
                        ("Riesgo menor al 1 %; programar cesárea electiva a las 39 semanas en hospital general", False, "Tres cesáreas previas con placenta previa conllevan ~61 % de riesgo de PAS."),
                        ("Riesgo ~61 %; referir inmediatamente a centro nivel III/IV para mapeo, equipo multidisciplinario y planeación quirúrgica entre 34+0 y 35+6 sem", True, "Exacto: ante riesgo tan elevado se requiere regionalización inmediata aunque la imagen no sea concluyente."),
                        ("Realizar tacto vaginal semanal para anticipar el inicio del trabajo de parto", False, "El tacto vaginal está absolutamente contraindicado en placenta previa."),
                        ("Programar inducción vaginal con misoprostol a las 35 semanas", False, "La placenta previa total contraindica la vía vaginal y misoprostol agrava riesgo."),
                    ],
                ),
                preg(
                    2,
                    "Durante una cesárea programada por sospecha de placenta increta, tras extraer al feto por histerotomía fúndica alta, la placenta no se separa espontáneamente y no hay sangrado activo. ¿Qué maniobra está estrictamente PROHIBIDA?",
                    [
                        ("Pinzar el cordón corto, cerrar rápidamente la histerotomía y proceder a histerectomía con placenta in situ", False, "Esa es precisamente la técnica estándar correcta."),
                        ("Intentar despegamiento manual forzado o tracción intensa del cordón umbilical", True, "Exacto: forzar el alumbramiento desgarra vasos profundos sin plano de clivaje y desencadena choque hemorrágico letal."),
                        ("Confirmar disponibilidad inmediata de sangre cruzada y accesos venosos gruesos", False, "Es una medida de seguridad esencial."),
                        ("Identificar el trayecto de los uréteres antes de pinzar pedículos bajos", False, "Protege contra lesión ureteral durante la histerectomía."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes hallazgos ecográficos con Doppler color tiene mayor especificidad para sospechar invasión placentaria del espectro de acreción?",
                    [
                        ("Placenta fúndica homogénea con zona clara retroplacentaria íntegra y miometrio de 6 mm", False, "Hallazgo placentario completamente normal."),
                        ("Lagunas placentarias irregulares con flujo turbulento, pérdida de zona clara y vasos puente cruzando hacia la pared vesical", True, "Correcto: el patrón vascular turbulento y los vasos puente uterovesicales son altamente sugestivos de PAS."),
                        ("Inserción central normal del cordón umbilical", False, "No guarda relación con acreción."),
                        ("Líquido amniótico en BVM de 5 cm", False, "Volumen normal sin vínculo diagnóstico."),
                    ],
                ),
                preg(
                    4,
                    "En un hospital básico sin banco de sangre masivo ni equipo multidisciplinario, abres la cavidad abdominal para una cesárea electiva y observas enormes vasos tortuosos invadiendo la serosa uterina y vejiga (placenta percreta inesperada). La paciente no sangra y el feto está estable. ¿Qué haces?",
                    [
                        ("Abrir directamente sobre el segmento anterior intentando despegar con rapidez", False, "Conducta catastrófica con alto riesgo de muerte materna en sala."),
                        ("No incidir el útero, cerrar la pared abdominal y trasladar de inmediato a un centro nivel III/IV estabilizando accesos", True, "Exacto: ACOG/SMFM y FIGO recomiendan detenerse ante hallazgo sorpresa sin urgencia vital para operar en un centro preparado."),
                        ("Realizar embolización improvisada sin angiografía", False, "Técnicamente imposible y peligroso."),
                        ("Administrar cuatro ámpulas de oxitocina en bolo IV rápido antes de incidir", False, "Los bolos rápidos de oxitocina producen colapso hipotensivo y no corrigen acreción."),
                    ],
                ),
                preg(
                    5,
                    "Según la actualización OMS/FIGO/ICM 2025, ¿qué pérdida sanguínea dispara formalmente el paquete de tratamiento de hemorragia posparto en las primeras 24 horas?",
                    [
                        ("Únicamente pérdidas mayores a 1,500 mL con anuria", False, "Espera demasiado y retrasa peligrosamente el tratamiento."),
                        ("Pérdida >=300 mL con signos de inestabilidad hemodinámica (hipovolemia) o >=500 mL en las primeras 24 horas", True, "Correcto: es el nuevo disparador unificado adoptado en la práctica clínica institucional."),
                        ("Solo pérdidas >1,000 mL en cualquier parto sin importar los signos vitales", False, "Corresponde al criterio antiguo menos sensible."),
                        ("Cualquier pérdida menor a 200 mL", False, "Es pérdida fisiológica habitual."),
                    ],
                ),
                preg(
                    6,
                    "Durante una cesárea-histerectomía complicada por PAS se inicia transfusión masiva tras pérdida de 3,000 mL. ¿Cuál es la meta mínima de fibrinógeno sérico y el plazo ideal para administrar ácido tranexámico?",
                    [
                        ("Fibrinógeno >=50 mg/dL y ácido tranexámico después de 6 horas", False, "Umbrales insuficientes; tras 3 horas el beneficio del TXA desaparece."),
                        ("Fibrinógeno >=200 mg/dL y ácido tranexámico 1 g IV dentro de las primeras 3 horas del inicio del sangrado", True, "Exacto: el fibrinógeno cae temprano en hemorragia obstétrica y el ensayo WOMAN respalda TXA <3 h."),
                        ("No vigilar fibrinógeno y dar TXA solo por vía oral", False, "El TXA oral no sirve en choque hemorrágico agudo."),
                        ("Fibrinógeno >=100 mg/dL únicamente si aparecen convulsiones", False, "Meta insuficiente para coagulopatía obstétrica."),
                    ],
                ),
                preg(
                    7,
                    "¿Por qué se recomienda evitar la oxitocina en bolo IV rápido durante el manejo de la hemorragia obstétrica?",
                    [
                        ("Porque provoca hipernatremia severa inmediata", False, "No es el mecanismo adverso agudo principal."),
                        ("Porque produce vasodilatación periférica aguda, hipotensión grave y riesgo de colapso cardiovascular; debe darse 20–40 UI/1,000 mL IV lenta", True, "Correcto: la infusión continua lenta mantiene tono uterino con seguridad hemodinámica."),
                        ("Porque impide transfundir plasma fresco congelado", False, "No existe incompatibilidad física con plasma."),
                        ("Porque causa cierre del conducto arterioso materno", False, "No aplica en la madre posparto."),
                    ],
                ),
                preg(
                    8,
                    "En una paciente con sospecha de placenta percreta e invasión vesical planeada en centro nivel IV, ¿qué estrategia quirúrgica reduce lesiones ureterales e iatrogénicas graves?",
                    [
                        ("Disección ciega rápida del espacio vesicouterino con electrocauterio alto", False, "Provoca desgarro vesical y sangrado masivo descontrolado."),
                        ("Considerar catéteres ureterales o cistoscopía, evitar disección forzada y realizar cistotomía controlada o resección parcial en cuña con apoyo urológico si existe infiltración inseparable", True, "Exacto: la reparación controlada en dos planos con urología minimiza fístulas y hemorragia catastrófica."),
                        ("Omitir por completo revisión vesical antes de cerrar el abdomen", False, "Una lesión vesical inadvertida condiciona urinoma y fístula vesicovaginal."),
                        ("Ligar de rutina ambas arterias renales antes de abrir útero", False, "Conducta totalmente errónea e incompatible con función renal."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Placenta percreta con invasión vesical y transfusión masiva",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en centro nivel III a una mujer de 34 años con tres cesáreas previas y 34+2 semanas. Es asintomática, tiene placenta previa anterior y el Doppler demuestra múltiples lagunas turbulentas, ausencia de zona clara y vasos puente hacia la pared vesical posterior. El equipo de urología y banco de sangre está disponible. ¿Cuál es la planificación quirúrgica correcta?",
                        "opciones": [
                            {"t": "Dar de alta y esperar trabajo de parto espontáneo en semana 38", "ok": False, "ir": "n1", "fb": "Aumenta drásticamente el riesgo de sangrado masivo urgente y mortalidad materna."},
                            {"t": "Programar cesárea-histerectomía entre 34+0 y 35+6 semanas con equipo multidisciplinario, catéteres ureterales/cistoscopía según criterio urológico, reserva de hemoderivados y esteroides previos", "ok": True, "ir": "n2", "fb": "Excelente planeación basada en ACOG/SMFM Consensus No. 7 y FIGO 2018."},
                            {"t": "Programar inducción vaginal con oxitocina en piso general", "ok": False, "ir": "n1", "fb": "Absolutamente contraindicado en placenta previa con sospecha de percreta."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano se confirma red vascular exuberante sobre el segmento anterior y la cúpula vesical. Tras realizar incisión abdominal amplia, ¿dónde trazas la histerotomía y qué haces con la placenta después de nacer el bebé?",
                        "opciones": [
                            {"t": "Incisión sobre el segmento anterior atravesando la placenta y tracción firme para despegarla de inmediato", "ok": False, "ir": "n2", "fb": "Desencadena hemorragia torrencial y choque incontrolable."},
                            {"t": "Histerotomía corporal/fúndica alta alejada de la placenta; tras nacer, pinzar cordón corto, cerrar histerotomía y realizar histerectomía total con placenta in situ", "ok": True, "ir": "n3", "fb": "Técnica estándar de referencia que reduce radicalmente la pérdida hemática y mortalidad."},
                            {"t": "Esperar 45 minutos dentro de quirófano dando masaje uterino vigoroso para ver si desprende", "ok": False, "ir": "n2", "fb": "No debe esperarse ni estimularse el despegamiento en una percreta confirmada."},
                        ],
                    },
                    "n3": {
                        "texto": "Durante la disección parametrial la pérdida cuantificada alcanza 2,800 mL, la presión cae a 86/50 mmHg y el fibrinógeno baja a 155 mg/dL. ¿Qué paquete hemostático aplicas de inmediato?",
                        "opciones": [
                            {"t": "Administrar solo cristaloides fríos hasta completar 6 litros sin hemoderivados", "ok": False, "ir": "n3", "fb": "Provoca hemodilución, hipotermia, acidosis y coagulopatía letal."},
                            {"t": "Activar protocolo masivo 1:1:1, ácido tranexámico 1 g IV (<3 h), crioprecipitados para fibrinógeno >=200 mg/dL, calcio IV y fluidos tibios (y oxitocina solo en infusión lenta si procede)", "ok": True, "ir": "fin", "fb": "Reanimación hemostática impecable que previno la tríada letal y estabilizó el cuadro."},
                            {"t": "Colocar bolo rápido de 40 UI de oxitocina pura IV directa y dar por cerrada la hemostasia", "ok": False, "ir": "n3", "fb": "El bolo rápido provoca hipotensión severa y no sustituye reposición hemostática."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la secuencia quirúrgica y hemostática del espectro de acreción placentaria: regionalización nivel III/IV, cesárea-histerectomía a las 34+0–35+6 semanas con placenta in situ y reanimación masiva conforme a OMS/FIGO/ICM 2025.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG/SMFM Obstetric Care Consensus No. 7 — Placenta Accreta Spectrum", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002983"},
                {"nombre": "FIGO Consensus Guidelines on Placenta Accreta Spectrum — Prenatal diagnosis and screening", "anio": 2018, "url": "https://doi.org/10.1002/ijgo.12408"},
                {"nombre": "FIGO Consensus Guidelines on Placenta Accreta Spectrum — Nonconservative surgical management", "anio": 2018, "url": "https://doi.org/10.1002/ijgo.12409"},
                {"nombre": "RCOG Green-top Guideline No. 27a — Placenta Praevia and Placenta Accreta", "anio": 2018, "url": "https://doi.org/10.1111/1471-0528.15306"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(1, build_lessons(), anio="R3")
