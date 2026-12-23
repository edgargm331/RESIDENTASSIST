"""Generador de Ginecología y Obstetricia R2 Bloque 5: Patología del Tracto Genital Inferior y Colposcopía.
Produce apps/study/galeria/gyo-r2-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r2-b5-svg-vph-prevencion",
        "VPH, vacunación profiláctica y tamizaje cervical",
        "Oncoproteínas E6/E7 · Historia natural · Esquema OMS 2022 · Prueba primaria, co-test y triaje",
        [
            (
                "GENOMA Y E6/E7",
                "Oncoproteínas virales y pérdida de E2",
                "E6 degrada p53 y bloquea la apoptosis; E7 inactiva pRb, libera E2F y eleva p16. La integración del ADN suele romper E2 y desinhibir ambos oncogenes.",
            ),
            (
                "HISTORIA NATURAL",
                "Depuración inmune frente a persistencia",
                "De 80 a 90 % de las infecciones se eliminan en 12 a 24 meses. La persistencia de VPH-AR 16 y 18 origina ~70 % de los cánceres cervicales en 10 a 20 años.",
            ),
            (
                "VACUNACIÓN VPH",
                "Partículas L1 profilácticas y pauta OMS",
                "Nonavalente protege frente a 6, 11, 16, 18, 31, 33, 45, 52 y 58. OMS 2022 avala 1–2 dosis de 9 a 20 años; personas con VIH requieren mínimo 2–3 dosis.",
            ),
            (
                "TAMIZAJE ACTUAL",
                "Prueba primaria, co-test y salida segura",
                "21–29 años: citología cada 3 años. 30–65 años: VPH-AR o co-test cada 5 años (o citología cada 3). VPH 16/18 positivo pasa directo a colposcopía.",
            ),
        ],
        nota="NOM-014-SSA2-1994 y guías internacionales coinciden: la vacuna no sustituye al tamizaje periódico en la vida adulta.",
    )
    write_clinical_svg(
        "gyo-r2-b5-svg-colposcopia-ifcpc",
        "Principios de colposcopía y clasificación IFCPC 2011",
        "Salina y filtro verde · Ácido acético y Lugol · Zona de transformación tipos 1–3 · Biopsia dirigida",
        [
            (
                "SECUENCIA ÓPTICA",
                "Salina, ácido acético 3–5 % y Lugol",
                "Salina con filtro verde muestra vasos nativos; acético coagula nucleoproteínas en 60 s; Lugol tiñe glucógeno. Yodonegativo equivale a Schiller positivo.",
            ),
            (
                "ZT IFCPC 2011",
                "Visibilidad y tipos 1, 2 y 3",
                "Tipo 1: totalmente ectocervical y visible. Tipo 2: componente endocervical pero visible. Tipo 3: extensión endocervical no visible por completo.",
            ),
            (
                "MENOR VS MAYOR",
                "Grado 1, grado 2 y sospecha de invasión",
                "Menor: aceto delgado, borde irregular, mosaico o punteado fino. Mayor: denso rápido, brocales, gruesos, borde interno y cresta. Invasión: vasos atípicos.",
            ),
            (
                "BIOPSIA Y CANAL",
                "Toma múltiple y correlación histológica",
                "Dos a cuatro biopsias en peor sitio elevan sensibilidad para NIC 2+. LEC si ZT tipo 2/3 o discordancia; nunca se realiza durante el embarazo.",
            ),
        ],
        nota="Documenta adecuación, visibilidad de la unión escamocolumnar, tipo de ZT, ubicación por carátula horaria y correlación.",
    )
    write_clinical_svg(
        "gyo-r2-b5-svg-lie-ais-leep",
        "Manejo de LIEBG, LIEAG y adenocarcinoma in situ",
        "Umbrales ASCCP 2019 · Conservador vs escisional · AIS y lesiones en salto · LEEP vs cono frío",
        [
            (
                "ASCCP 2019",
                "Decisiones guiadas por riesgo de NIC 3+",
                "Riesgo inmediato >=4 % indica colposcopía y >=25 % (60 % preferido) permite escisión. Menos de 0.15 % a 5 años permite regresar a tamizaje cada 5 años.",
            ),
            (
                "LIEBG VS LIEAG",
                "Observación en NIC 1 y escisión en NIC 3",
                "NIC 1 de bajo riesgo se vigila un año por alta regresión. NIC 3 exige tratamiento. NIC 2 en <25 años con UEC visible puede observarse cada 6 meses.",
            ),
            (
                "AIS GLANDULAR",
                "Pieza única e histerectomía estándar",
                "Ligado a VPH 18 y lesiones en salto. Exige cono íntegro >=10 mm sin fragmentar; histerectomía estándar salvo deseo fértil con márgenes negativos.",
            ),
            (
                "LEEP VS FRÍO",
                "Ventajas técnicas y riesgo obstétrico",
                "LEEP: ambulatorio, menos sangrado y leve artefacto térmico. Cono frío: márgenes limpios en AIS o microinvasión. >10–15 mm eleva parto pretérmino.",
            ),
        ],
        nota="Evita técnicas ablativas si hay componente endocervical oculto, lesión glandular, invasión sospechada o LEC positivo.",
    )
    write_clinical_svg(
        "gyo-r2-b5-svg-vin-vain-liquen",
        "Patología premaligna de vulva y vagina",
        "ISSVD 2015 (HSIL vs dVIN) · Liquen escleroso · Neoplasia vaginal (VaIN) · Úlceras vulvares",
        [
            (
                "ISSVD 2015 VIN",
                "Dos vías etiopatogénicas muy distintas",
                "HSIL vulvar depende de VPH 16, suele ser multifocal en jóvenes y admite escisión, láser o imiquimod. dVIN es VPH-negativo, asociado a TP53 y alto riesgo.",
            ),
            (
                "LIQUEN ESCLEROSO",
                "Dermatosis crónica y clobetasol 0.05 %",
                "Placa blanca atrófica en ocho con prurito y fusión labial; respeta vagina. Ungüento de clobetasol diario 4 sem, alterno 4 sem y sostén 2 veces por semana.",
            ),
            (
                "VAIN VAGINAL",
                "Tercio superior y antecedente de NIC",
                "Afecta sobre todo cúpula vaginal tras histerectomía por LIEAG. VaIN 1 se observa; VaIN 2/3 requiere láser, escisión o 5-fluorouracilo/imiquimod tópico.",
            ),
            (
                "ÚLCERAS VULVARES",
                "Diagnóstico diferencial infeccioso y no",
                "Sífilis: chancro indoloro indurado. VHS: vesículas dolorosas agrupadas. Chancroide: base sucia dolorosa. Descarta Behçet, Paget y carcinoma escamoso.",
            ),
        ],
        nota="Toda dVIN exige escisión quirúrgica completa con márgenes negativos; toda lesión sospechosa requiere biopsia en sacabocado.",
    )
    write_clinical_svg(
        "gyo-r2-b5-svg-seguimiento-gestacion",
        "Seguimiento postratamiento y manejo en el embarazo",
        "Prueba de curación y 25 años · Deciduosis cervical · Biopsia sin LEC · Reevaluación posparto",
        [
            (
                "POSTRATAMIENTO",
                "Vigilancia prolongada al menos 25 años",
                "Tras NIC 2/3: VPH o co-test a los 6 meses; si negativo, anual por 3 años y luego cada 3 años >=25 años, incluso tras histerectomía o pasando los 65 años.",
            ),
            (
                "CÉRVIX GESTANTE",
                "Fisiología que imita lesión maligna",
                "Hiperemia, edema, eversión glandular, deciduosis y reacción de Arias-Stella simulan atipia o tumor. Exige colposcopista con experiencia obstétrica.",
            ),
            (
                "GESTACIÓN SEGURA",
                "Biopsia segura; LEC y LEEP prohibidos",
                "ASC-US/LIEBG se difieren a >=6 sem posparto; LIEAG requiere colposcopía inmediata. Biopsia dirigida sí es segura; LEC y cono se reservan para invasión.",
            ),
            (
                "PARTO Y POSPARTO",
                "Vía vaginal segura y vacunación lactando",
                "LIEBG/LIEAG no indican cesárea. Control 6 a 12 sem posparto. Vacuna VPH no se aplica gestando pero es segura lactando; no interrumpir si se puso.",
            ),
        ],
        nota="En embarazos tras cono profundo (>10–15 mm) o repetido, realiza cervicometría seriada durante el segundo trimestre.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b5-vph-prevencion-primaria",
            "numero": 1,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Virus del papiloma humano (VPH) y prevención primaria",
            "subtitulo": "Virología y oncoproteínas E6/E7, historia natural y cofactores de persistencia, vacunación profiláctica OMS 2022, marco de la NOM-014-SSA2-1994 y estrategias modernas de tamizaje y triaje molecular",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Genoma viral y oncogenes E6/E7, depuración frente a persistencia, vacunas profilácticas L1 con esquema OMS 2022, estrategias de citología, prueba primaria de VPH y co-test con triaje 16/18",
            "preguntaInicial": "En la consulta externa atiendes a una mujer de 32 años con vacuna contra VPH aplicada a los 13 años que pregunta si todavía necesita pruebas de tamizaje y qué significa que una prueba de ácidos nucleicos resulte positiva para VPH 16 con citología negativa: ¿por qué continúa el tamizaje, qué mecanismo explica la transformación por VPH 16 y cuál es la conducta inmediata?",
            "resumen": {
                "intro": "El cáncer cervicouterino sigue siendo una prioridad sanitaria en México, aunque resulta casi totalmente prevenible mediante vacunación y tamizaje organizado. Para el residente de segundo año de GyO, dominar la biología del virus del papiloma humano y su tropismo por la unión escamocolumnar permite interpretar pruebas moleculares, orientar sin estigmas y tomar decisiones precisas basadas en riesgo.",
                "secciones": [
                    {
                        "titulo": "Biología molecular del VPH, clasificación y oncoproteínas E6 y E7",
                        "rotulos": [
                            "Estructura genómica y tropismo basal",
                            "Genotipos de bajo y alto riesgo oncogénico",
                            "Acción oncogénica de E6 y E7",
                            "Integración viral y ruptura de E2",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b5-svg-vph-prevencion",
                            "Síntesis visual de las oncoproteínas E6 y E7, la historia natural de depuración frente a persistencia, los esquemas de vacunación OMS 2022 y las modalidades vigentes de tamizaje cervical.",
                        ),
                        "puntos": [
                            "El virus del papiloma humano es un agente desnudo de ácido desoxirribonucleico bicatenario circular (~8 kilobases) con tropismo por queratinocitos basales escamosos. Accede mediante microtraumas epiteliales, hallando vulnerabilidad particular en células metaplásicas inmaduras de la unión escamocolumnar cervical.",
                            "Existen más de doscientos genotipos; los alfa-papilomavirus mucosales se dividen en bajo riesgo (6 y 11 causan ~90 % de los condilomas acuminados y papilomatosis laríngea) y alto riesgo (16, 18, 31, 33, 35, 39, 45, 51, 52, 56, 58 y 59). Los tipos 16 y 18 explican ~70 % del cáncer cervical invasor.",
                            "La carcinogénesis depende de E6 y E7. E6 induce degradación proteasómica de p53, anulando la apoptosis ante daño genético. Simultáneamente, E7 inactiva pRb, libera E2F para impulsar replicación continua en fase S y provoca sobreexpresión compensatoria de p16.",
                            "En infecciones transitorias el genoma permanece episomal bajo control del represor E2. Durante la progresión neoplásica suele integrarse al cromosoma huésped, rompiendo E2, liberando la transcripción sostenida de E6 y E7 y generando inestabilidad genómica acumulativa.",
                        ],
                    },
                    {
                        "titulo": "Historia natural de la infección, depuración viral y cofactores de persistencia",
                        "rotulos": [
                            "Alta frecuencia y depuración espontánea",
                            "Cronología hacia neoplasia intraepitelial y cáncer",
                            "Cofactores modificables y conductuales",
                            "Inmunosupresión y VIH como aceleradores",
                        ],
                        "puntos": [
                            "La infección por VPH es la infección de transmisión sexual más frecuente. Sin embargo, entre ochenta y noventa por ciento de los episodios nuevos se resuelven mediante inmunidad celular mediada por linfocitos T en doce a veinticuatro meses sin lesión clínica.",
                            "La persistencia del mismo genotipo de alto riesgo más de uno a dos años resulta indispensable para originar lesiones precursoras. En una minoría, la neoplasia de alto grado emerge en tres a diez años y la progresión invasora toma diez a veinte años.",
                            "Entre los cofactores que favorecen la persistencia destacan el tabaquismo activo o pasivo —que concentra metabolitos carcinógenos en el moco cervical y reduce la densidad de células de Langerhans—, el inicio precoz de vida sexual, múltiples parejas sexuales, alta paridad, coinfecciones como Chlamydia trachomatis o virus del herpes simple tipo dos, y el uso prolongado de anticonceptivos hormonales combinados por más de cinco años.",
                            "Las pacientes con inmunosupresión celular presentan una historia natural acelerada con menor depuración, mayor prevalencia de infecciones múltiples, mayor recurrencia postratamiento y progresión más rápida. Destacan las mujeres que viven con virus de la inmunodeficiencia humana, receptoras de trasplante de órgano sólido, pacientes en terapia biológica o esteroidea crónica y aquellas con enfermedades autoinmunes sistémicas, en quienes el tamizaje debe iniciarse y repetirse con mayor estrechez.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 23 años acude angustiada tras un resultado positivo para VPH de alto riesgo porque considera que inevitablemente desarrollará cáncer cervical y culpa a su pareja actual de una infidelidad reciente. ¿Qué tres ideas clínicas debes explicarle?",
                            "respuesta": "Primero, la mayoría de infecciones en menores de 25 años son transitorias y se depuran en 12 a 24 meses gracias a la inmunidad celular. Segundo, la persistencia y no la infección aislada origina displasia en una ventana de muchos años. Tercero, el virus puede permanecer latente durante años sin permitir precisar el momento ni la persona de adquisición.",
                        },
                    },
                    {
                        "titulo": "Vacunación profiláctica contra VPH: plataformas, eficacia y esquema OMS 2022",
                        "rotulos": [
                            "Tecnología de partículas similares a virus L1",
                            "Comparación entre bivalente, tetravalente y nonavalente",
                            "Esquemas actualizados de dosificación OMS 2022",
                            "Alcance profiláctico y seguridad clínica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Integración de la vacunación profiláctica contra VPH como eje de prevención primaria y reducción de inequidades en salud pública, articulada con educación comunitaria y tamizaje.",
                        ),
                        "puntos": [
                            "Todas las vacunas autorizadas contra VPH se elaboran mediante tecnología recombinante con proteína mayor de la cápside L1, autoensamblada en partículas similares a virus vacías que carecen de ácido desoxirribonucleico viral. Por esta razón resultan estrictamente no infecciosas, incapaces de causar infección ni cáncer, e inducen títulos de anticuerpos neutralizantes muy superiores a los observados tras una infección natural.",
                            "La vacuna bivalente protege contra los genotipos 16 y 18; la tetravalente añade los tipos 6 y 11 para prevenir condilomas acuminados y papilomatosis laríngea; y la nonavalente agrega además 31, 33, 45, 52 y 58, ampliando la cobertura teórica cercana al noventa por ciento de los carcinomas cervicales y una fracción relevante de neoplasias vulvares, vaginales, anales y orofaríngeas vinculadas al virus.",
                            "En diciembre de 2022 la Organización Mundial de la Salud actualizó su documento de posición avalando un esquema de una o dos dosis para niñas y mujeres de nueve a veinte años (idealmente entre nueve y catorce años antes de la exposición sexual), y dos dosis separadas por seis meses a partir de los veintiún años. En personas con inmunocompromiso o virus de inmunodeficiencia humana se recomiendan mínimo dos y de preferencia tres dosis.",
                            "La vacunación es puramente profiláctica y no terapéutica: carece de eficacia para erradicar una infección preexistente o curar lesiones establecidas, aunque puede disminuir la recurrencia de reinfecciones tras un tratamiento escisional en poblaciones seleccionadas. Su perfil de seguridad es excelente; el evento adverso más frecuente es dolor local autolimitado y síncope vasovagal en adolescentes, por lo que se indica observación sentada de quince minutos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una madre pregunta si su hija de 12 años viviendo con VIH bien controlado puede recibir únicamente una dosis de vacuna contra VPH conforme al nuevo calendario alternativo de la OMS. ¿Qué indicas?",
                            "respuesta": "No. La recomendación de dosis única no aplica a personas inmunocomprometidas ni a mujeres viviendo con VIH; ellas deben recibir un esquema de al menos dos dosis y de preferencia tres dosis (0, 1 a 2 y 6 meses) para asegurar una respuesta inmune protectora y sostenida.",
                        },
                    },
                    {
                        "titulo": "Marco mexicano de prevención primaria y tamizaje según NOM-014-SSA2-1994",
                        "rotulos": [
                            "Objetivo sanitario y población blanco en México",
                            "Periodicidad de citología cervical en la norma",
                            "Incorporación de pruebas moleculares institucionales",
                            "Eliminación del estigma y adherencia comunitaria",
                        ],
                        "puntos": [
                            "La Norma Oficial Mexicana NOM-014-SSA2-1994, con su modificación publicada en mayo de 2007, regula la prevención, detección, diagnóstico, tratamiento, control y vigilancia epidemiológica del cáncer cervicouterino en el país. Establece el acceso gratuito a la citología en el sistema público, define responsabilidades de notificación y referencia oportuna hacia clínicas de displasias y prioriza el alcance hacia mujeres con mayor rezago social.",
                            "Conforme a la norma mexicana vigente, el tamizaje citológico rutinario (Papanicolaou) se dirige a mujeres de veinticinco a sesenta y cuatro años, realizando citología anual; tras dos resultados consecutivos negativos a intervalo de un año, la periodicidad puede espaciarse cada tres años en mujeres sin factores de alto riesgo. Cualquier paciente menor de veinticinco años o mayor de sesenta y cuatro que lo solicite o presente síntomas debe recibir atención.",
                            "En el ámbito programático nacional se han incorporado paulatinamente pruebas de detección de ADN de VPH de alto riesgo en mujeres de treinta y cinco a sesenta y cuatro años, empleando la citología convencional o en base líquida como prueba de triaje cuando el resultado molecular resulta positivo. La vacunación universal escolar complementa este tamizaje sin reemplazarlo, ya que las cohortes adultas continúan expuestas.",
                            "En México persisten barreras estructurales y culturales que explican la mortalidad evitable: temor al dolor del espéculo, vergüenza, lejanía geográfica, retraso en la entrega de resultados y pérdida en el seguimiento tras una prueba anormal. El residente de segundo año debe garantizar una toma de muestra con técnica respetuosa, datos completos de contacto y verificación activa de que toda paciente positiva complete su referencia.",
                        ],
                    },
                    {
                        "titulo": "Estrategias de tamizaje cervical: citología, prueba primaria de VPH y co-test",
                        "rotulos": [
                            "Sensibilidad y limitaciones de la citología",
                            "Prueba primaria de VPH-AR validada",
                            "Co-test y criterios de intervalo seguro",
                            "Cuándo no tamizar y criterios de salida",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico aplicado al tamizaje cervical: comparación de sensibilidad, especificidad y valor predictivo negativo entre citología, prueba primaria de VPH-AR y co-test.",
                        ),
                        "puntos": [
                            "La citología cervical convencional o en base líquida tiene alta especificidad pero sensibilidad limitada (cincuenta a setenta por ciento en una sola toma) para detectar lesiones intraepiteliales de alto grado y menor rendimiento aún para adenocarcinoma endocervical. En guías estadounidenses (USPSTF 2018) se recomienda iniciar a los veintiún años exclusivamente con citología cada tres años entre veintiuno y veintinueve años, evitando tamizar antes por altísima depuración viral.",
                            "Entre los treinta y sesenta y cinco años, la prueba primaria de VPH de alto riesgo validada ofrece la mayor sensibilidad (noventa a noventa y cinco por ciento) y un valor predictivo negativo superior al noventa y nueve por ciento para NIC 3 o mayor en cinco años. Esto permite espaciar el intervalo con plena seguridad cada cinco años en mujeres con resultado negativo, además de admitir autotoma vaginal validada en programas comunitarios.",
                            "El co-test combina citología y prueba de VPH-AR simultáneas cada cinco años en mujeres de treinta a sesenta y cinco años; aunque detecta ocasionalmente lesiones raras VPH-negativas, añade costo y falsos positivos marginales frente a la prueba primaria de VPH con triaje reflejo. Las plataformas diagnósticas emplean amplificación de ácidos nucleicos (NAAT), captura de híbridos o detección de ARN mensajero de E6 y E7, esta última con mayor especificidad.",
                            "El tamizaje puede suspenderse después de los sesenta y cinco años únicamente cuando exista documentación confiable de tamizaje previo adecuado negativo —tres citologías consecutivas negativas o dos pruebas de VPH o co-test negativos en los últimos diez años, con la más reciente en cinco años o menos— y ausencia de NIC 2 o mayor durante los últimos veinticinco años. Tampoco se tamiza tras histerectomía total benigna sin antecedente de lesión de alto grado.",
                        ],
                    },
                    {
                        "titulo": "Triaje molecular, genotipificación parcial 16/18 y comunicación clínica",
                        "rotulos": [
                            "VPH 16 y 18 frente a otros doce genotipos",
                            "Citología refleja y tinción dual p16/Ki-67",
                            "Interpretación de pruebas de ARN mensajero",
                            "Consejería sin culpa ante positividad viral",
                        ],
                        "puntos": [
                            "Dado que la positividad global para VPH-AR tiene especificidad limitada para lesión de alto grado, toda prueba primaria positiva exige triaje antes de saturar la consulta de colposcopía. Con genotipificación parcial, un resultado positivo para VPH 16 o VPH 18 conlleva riesgo inmediato elevado de lesión precursora (especialmente 16 para carcinoma escamoso y 18 para adenocarcinoma) y justifica referencia directa a colposcopía aun con citología normal.",
                            "Cuando el resultado informa otros genotipos de alto riesgo distintos de 16 y 18, la estrategia estándar es realizar citología refleja a partir del mismo vial en base líquida. Si la citología resulta negativa, se repite la prueba de VPH o co-test en doce meses; si reporta ASC-US o cualquier lesión mayor, se refiere a colposcopía inmediata según las guías de riesgo ASCCP 2019.",
                            "La tinción inmunocitoquímica dual para p16 y Ki-67 constituye una herramienta adicional de triaje aprobada en plataformas seleccionadas: la coexpresión simultánea dentro de una misma célula refleja desregulación del ciclo celular mediada por E7 y permite identificar pacientes con alto riesgo real de NIC 2 o mayor evitando colposcopías innecesarias en infecciones transitorias productivas.",
                            "Comunicar una prueba positiva requiere tacto y precisión: aclarar que el VPH no equivale a cáncer, no impide relaciones sexuales ni el embarazo, no exige tratamiento farmacológico erradicador inexistente y no debe interpretarse como evidencia de infidelidad. Entregar por escrito la fecha exacta de seguimiento asegura continuidad diagnóstica y reduce la ansiedad de la paciente y su pareja.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 36 años recibe resultado de prueba primaria de VPH-AR positiva específicamente para genotipo 18, con citología refleja negativa para lesión intraepitelial. ¿Cuál es la siguiente conducta según ASCCP 2019?",
                            "respuesta": "Referir directamente a colposcopía. El genotipo 18 (al igual que el 16) confiere un riesgo elevado de lesión de alto grado y de adenocarcinoma endocervical oculto incluso en presencia de citología normal, por lo que no se difiere un año.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación de estrategias de tamizaje cervical en población de riesgo promedio",
                    "columnas": ["Estrategia", "Grupo de edad", "Intervalo", "Ventaja y limitación clave"],
                    "filas": [
                        ["NOM-014-SSA2-1994 (citología)", "25–64 años", "Anual; tras 2 neg., cada 3 años", "Base normativa en México; menor sensibilidad en toma única"],
                        ["Citología sola (USPSTF 2018)", "21–29 años", "Cada 3 años", "Alta especificidad; evita sobretratar infecciones transitorias"],
                        ["Prueba primaria VPH-AR (NAAT)", "30–65 años", "Cada 5 años", "Mayor sensibilidad (90–95 %); requiere triaje por genotipo o citología"],
                        ["Co-test (VPH-AR + citología)", "30–65 años", "Cada 5 años", "Máxima detección combinada; mayor costo y más pruebas innecesarias"],
                        ["Criterio de salida", ">65 años", "Suspender si adecuado", "Exige 3 citologías o 2 VPH/co-test neg. en 10 años y sin NIC 2+ en 25 años"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir el tamizaje cervical en mujeres adultas solo por contar con antecedente de vacunación contra VPH en la adolescencia.",
                    "Iniciar pruebas de detección en menores de 21 años asintomáticas, exponiéndolas a procedimientos escisionales innecesarios por infecciones transitorias.",
                    "Diferir un año a una paciente positiva para VPH 16 o VPH 18 por tener citología refleja negativa, ignorando su alto riesgo inmediato de lesión precursora o glandular.",
                    "Aplicar esquema de dosis única de vacuna VPH en mujeres con VIH o inmunosupresión celular en lugar del esquema de mínimo dos a tres dosis.",
                    "Suspender el tamizaje a los 65 años sin verificar tamizaje previo adecuado negativo ni descartar antecedente de NIC 2 o mayor en los últimos 25 años.",
                ],
                "perlas": [
                    "E6 degrada p53 anulando la apoptosis; E7 inactiva pRb liberando E2F y provocando sobreexpresión compensatoria de p16.",
                    "Los genotipos VPH 16 y 18 explican cerca del 70 % de los cánceres cervicales; el 16 predomina en escamoso y el 18 se asocia más a adenocarcinoma.",
                    "Entre 80 y 90 % de las infecciones por VPH se depuran espontáneamente en 12 a 24 meses; el verdadero riesgo radica en la persistencia viral.",
                    "La vacuna nonavalente con partículas L1 es profiláctica y no terapéutica: nunca erradica infecciones previas ni elimina la necesidad de tamizaje.",
                    "El esquema OMS 2022 admite una o dos dosis de 9 a 20 años inmunocompetentes, pero exige al menos dos o tres dosis en inmunocompromiso o VIH.",
                    "Una prueba positiva para VPH no permite fechar el contagio ni probar infidelidad; comunica siempre el plan de seguimiento por escrito.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos el bloque cinco de Ginecología y Obstetricia R2 dedicado a la patología del tracto genital inferior. En este primer tema revisamos cómo el VPH transforma el epitelio cervical y cómo la vacunación y el tamizaje molecular logran prevenir casi todos los casos de cáncer.",
                "puentes": [
                    "Arranquemos con la virología esencial: genotipos de alto y bajo riesgo y el eje oncogénico de E6, E7 y la ruptura de E2.",
                    "Ahora revisemos la historia natural, distinguiendo la depuración inmune habitual de la persistencia acelerada por tabaquismo o VIH.",
                    "Pasemos a la prevención primaria mediante vacunas L1, comparando su cobertura y los esquemas actualizados de la OMS 2022.",
                    "Ubicaremos estas estrategias en el marco sanitario mexicano revisando la NOM-014-SSA2-1994 y sus retos de adherencia.",
                    "Comparemos luego el rendimiento de la citología, la prueba primaria de VPH y el co-test, junto con los criterios de salida segura.",
                    "Cerremos con el triaje molecular por genotipificación 16 y 18, tinción dual p16/Ki-67 y la comunicación empática ante un resultado positivo.",
                ],
                "cierre": "Vacunar antes del inicio sexual, tamizar con la prueba adecuada a cada edad y comunicar la positividad viral sin culpa ni estigmas constituye la piedra angular para erradicar el cáncer cervicouterino.",
            },
            "tarjetas": [
                card("¿Qué supresores tumorales inactivan respectivamente las oncoproteínas E6 y E7 del VPH de alto riesgo y qué marcador celular se sobreexpresa?", "E6 degrada p53 mediante ubiquitina anulando la apoptosis; E7 inactiva pRb liberando E2F y provocando sobreexpresión compensatoria de p16 en bloque."),
                card("¿Qué papel desempeña la ruptura del gen viral E2 durante la integración del ADN del VPH al genoma del huésped?", "E2 actúa como represor transcripcional natural; al interrumpirse durante la integración cromosómica se desinhibe la expresión sostenida de E6 y E7."),
                card("¿Qué porcentaje aproximado de carcinomas cervicales invasores se atribuye a los genotipos VPH 16 y 18 y qué estirpe favorece el 18?", "Aproximadamente 70 % de los cánceres cervicales; el VPH 16 predomina en carcinoma escamoso y el 18 muestra mayor afinidad relativa por adenocarcinoma endocervical."),
                card("¿Qué proporción de nuevas infecciones por VPH se depura de forma espontánea en 12 a 24 meses en mujeres inmunocompetentes?", "Entre 80 y 90 % gracias a la inmunidad celular mediada por linfocitos T; solo la persistencia viral prolongada origina neoplasia intraepitelial."),
                card("¿Por qué el tabaquismo incrementa el riesgo de persistencia de VPH y progresión a lesión de alto grado en el cérvix?", "Concentra metabolitos carcinógenos en el moco cervical y reduce la densidad y función presentadora de antígenos de las células de Langerhans locales."),
                card("¿Qué genotipos cubre la vacuna nonavalente contra VPH y por qué es incapaz de causar infección o cáncer?", "Cubre 6, 11, 16, 18, 31, 33, 45, 52 y 58; contiene solo partículas similares a virus de la proteína L1 recombinante sin ADN viral."),
                card("Según el documento de posición de la OMS de 2022, ¿cuál es el esquema de vacunación VPH en mujeres de 9 a 20 años sanas frente a personas con VIH?", "Inmunocompetentes de 9 a 20 años: 1 o 2 dosis (ideal 9–14 años). Personas con VIH o inmunosupresión: mínimo 2 y preferentemente 3 dosis."),
                card("¿Qué grupo de edad e intervalo establece la modificación 2007 de la NOM-014-SSA2-1994 para la citología cervical en México?", "Mujeres de 25 a 64 años con citología anual; tras dos resultados negativos consecutivos separados por un año, se espacia cada tres años."),
                card("En el tamizaje entre los 30 y 65 años, ¿qué ventaja fundamental ofrece la prueba primaria de VPH-AR validada frente a una citología única?", "Mayor sensibilidad (90–95 % frente a 50–70 %) y valor predictivo negativo >99 %, lo que permite intervalos seguros de cinco años cuando es negativa."),
                card("¿Qué requisitos deben cumplirse para suspender de manera segura el tamizaje cervical en una mujer mayor de 65 años?", "Tres citologías negativas o dos pruebas VPH/co-test negativas en los últimos 10 años (la última en <=5 años) y sin antecedente de NIC 2+ en 25 años."),
                card("En el triaje de una prueba primaria positiva por NAAT, ¿cuál es la conducta ante VPH 16 o 18 positivo con citología refleja negativa?", "Referencia directa a colposcopía sin esperar un año, debido al elevado riesgo inmediato de NIC 3+ y de adenocarcinoma in situ oculto."),
                card("¿Qué indica la coexpresión positiva en la tinción inmunocitoquímica dual p16/Ki-67 durante el triaje de una paciente con VPH-AR?", "Refleja desregulación proliferativa del ciclo celular inducida por E7, ayudando a identificar lesiones de alto grado reales frente a infecciones transitorias."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una estudiante de 19 años que recibió la vacuna nonavalente a los 12 años acude a su primera consulta ginecológica pidiendo un Papanicolaou anual para prevenir cáncer cervical. Está asintomática y sin inmunosupresión. ¿Cuál es la conducta basada en guías internacionales?",
                    [
                        ("Iniciar citología anual de inmediato porque ya es sexualmente activa", False, "En menores de 21 años la altísima depuración viral genera falsos positivos, ansiedad y sobretratamiento escisional innecesario."),
                        ("Posponer el inicio del tamizaje citológico hasta los 21 años (o 25 años según NOM-014) y reforzar consejería de salud sexual y uso de preservativo", True, "Exacto: ni USPSTF 2018 ni la NOM-014-SSA2-1994 recomiendan tamizaje rutinario en menores de 21 años inmunocompetentes, aunque debe mantenerse la prevención de infecciones."),
                        ("Realizar prueba primaria de VPH-AR cada año por haber recibido vacuna antes de los 14 años", False, "Las pruebas moleculares de VPH no se recomiendan como tamizaje antes de los 25–30 años por su bajísima especificidad en jóvenes."),
                        ("Indicar refuerzo inmediato con dos dosis adicionales de vacuna bivalente", False, "No existe indicación de revacunar con bivalente tras completar esquema nonavalente; tampoco sustituye al tamizaje futuro."),
                    ],
                ),
                preg(
                    2,
                    "Durante la carcinogénesis inducida por VPH 16, ¿qué evento molecular desencadena la sobreexpresión compensatoria de la proteína p16 utilizada como biomarcador histológico?",
                    [
                        ("La inactivación de pRb por la oncoproteína viral E7 con liberación de E2F y entrada sostenida a fase S", True, "Correcto: al bloquear pRb, E7 elimina el freno de G1/S y el epitelio responde sobreexpresando p16 de forma difusa en bloque."),
                        ("La degradación de p53 por la proteína estructural L1 de la cápside viral", False, "L1 es una proteína estructural de cápside sin actividad oncogénica; p53 es degradada por E6, no por L1."),
                        ("La activación del represor transcripcional E2 tras la fase episomal", False, "E2 frena la transcripción de E6 y E7; su ruptura por integración viral es lo que dispara la oncogénesis."),
                        ("La hiperglucogenación del epitelio escamoso maduro por estrógenos elevados", False, "El glucógeno abundante es propio del epitelio escamoso normal y no se relaciona con sobreexpresión de p16."),
                    ],
                ),
                preg(
                    3,
                    "Una mujer de 34 años se realiza una prueba primaria de VPH-AR mediante NAAT en su consulta de control y resulta positiva para VPH 18; la citología refleja reporta ausencia de lesión intraepitelial o malignidad. ¿Cuál es el siguiente paso?",
                    [
                        ("Repetir prueba de VPH-AR y citología en cinco años por citología refleja negativa", False, "Un intervalo de cinco años es exclusivo de pacientes con VPH negativo; ignorar VPH 18 positivo eleva el riesgo de neoplasia oculta."),
                        ("Repetir únicamente citología en doce meses sin estudio colposcópico", False, "El seguimiento a doce meses aplica para otros genotipos distintos de 16 y 18 con citología negativa, no para VPH 18."),
                        ("Referir directamente a colposcopía para evaluación y muestreo dirigido o endocervical según visibilidad", True, "Exacto: tanto VPH 16 como VPH 18 tienen un riesgo inmediato elevado de lesión precursora y de lesión glandular endocervical aun con citología normal."),
                        ("Indicar óvulos antivirales tópicos durante seis semanas y repetir NAAT", False, "No existe tratamiento farmacológico tópico aprobado para erradicar el VPH latente ni sustituir la evaluación colposcópica."),
                    ],
                ),
                preg(
                    4,
                    "En una brigada de salud escolar aplicas vacunación contra VPH conforme al documento de posición de la OMS de diciembre de 2022. ¿En qué paciente NO debes emplear un esquema de dosis única?",
                    [
                        ("Niña sana de 11 años sin antecedentes médicos relevantes", False, "En población sana de 9 a 20 años la OMS avala explícitamente esquemas de una o dos dosis."),
                        ("Adolescente sana de 16 años que acude para vacunación de rescate", False, "Las mujeres sanas hasta los 20 años también pueden ser elegibles para esquemas alternativos de una o dos dosis."),
                        ("Adolescente de 13 años con infección por VIH en tratamiento antirretroviral", True, "Correcto: en personas con VIH o inmunosupresión celular no se recomienda dosis única; requieren mínimo dos y idealmente tres dosis."),
                        ("Niña sana de 10 años con esquema infantil previo completo", False, "No presenta inmunocompromiso y se encuentra dentro de la cohorte prioritaria sana de 9 a 14 años."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de las siguientes pacientes cumple criterios para suspender de forma definitiva el tamizaje de cáncer cervicouterino?",
                    [
                        ("Mujer de 66 años con dos co-tests negativos a los 58 y 63 años y sin antecedente de NIC 2+ en los últimos 25 años", True, "Exacto: reúne tamizaje adecuado negativo en los últimos 10 años (el más reciente hace <=5 años) y ausencia de lesión de alto grado previa."),
                        ("Mujer de 67 años con una sola citología negativa hace cuatro años y sin estudios previos documentados", False, "Una única citología negativa no cumple el requisito de tamizaje previo adecuado (tres citologías o dos pruebas VPH/co-test)."),
                        ("Mujer de 68 años tratada con cono LEEP por NIC 3 hace nueve años, aunque hoy tiene citología normal", False, "Tras NIC 2/3 se requiere vigilancia prolongada durante al menos 25 años incluso superando los 65 años de edad."),
                        ("Mujer de 48 años con histerectomía subtotal conservando el cérvix por miomatosis benigna", False, "Al conservar el cuello uterino debe continuar con el esquema habitual de tamizaje hasta cumplir criterios de salida."),
                    ],
                ),
                preg(
                    6,
                    "De acuerdo con la modificación 2007 de la NOM-014-SSA2-1994 en México, una mujer de 40 años asintomática cuenta con dos citologías cervicales anuales consecutivas negativas y sin factores de alto riesgo. ¿Cuándo corresponde su siguiente citología?",
                    [
                        ("A los seis meses para vigilancia reforzada", False, "Los intervalos cortos se reservan para resultados anormales o vigilancia postratamiento, no para dos citologías normales consecutivas."),
                        ("Cada tres años a partir de la segunda citología negativa", True, "Correcto: la NOM-014-SSA2-1994 establece citología anual en mujeres de 25 a 64 años y, tras dos negativas consecutivas, periodicidad trienal."),
                        ("Cada diez años si nunca ha presentado sangrado poscoital", False, "Un intervalo de diez años no está avalado por ninguna norma nacional ni guía internacional."),
                        ("Suspender el tamizaje definitivamente porque ya tuvo dos resultados normales", False, "A los 40 años debe continuar vigilancia periódica hasta alcanzar los criterios de salida mayores de 64–65 años."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 28 años vacunada con tetravalente a los 14 años pregunta qué porcentaje aproximado de cánceres cervicales adicionales cubre la vacuna nonavalente respecto a los tipos 16 y 18. ¿Qué afirmación explica mejor el espectro de las vacunas VPH?",
                    [
                        ("La vacuna nonavalente añade protección contra 31, 33, 45, 52 y 58, acercando la cobertura teórica al 90 % de los cánceres cervicales", True, "Exacto: además de 6, 11, 16 y 18, la nonavalente protege frente a cinco tipos adicionales de alto riesgo que suman ~20 % extra de casos."),
                        ("La vacuna tetravalente ya elimina el 100 % de los genotipos oncogénicos y dispensa cualquier tamizaje", False, "Cubre los tipos 16 y 18 (~70 % del cáncer) más 6 y 11; no cubre otros genotipos de alto riesgo ni sustituye el tamizaje."),
                        ("La vacuna bivalente es terapéutica y elimina lesiones NIC 3 establecidas en adultos", False, "Ninguna vacuna L1 comercializada es terapéutica; todas previenen nuevas infecciones pero no curan lesiones preexistentes."),
                        ("La vacuna nonavalente contiene ADN viral atenuado capaz de replicarse levemente en mucosa vaginal", False, "Todas las vacunas utilizan partículas similares a virus L1 recombinantes sin ADN viral, por lo que no se replican."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 39 años recibe prueba primaria de VPH-AR positiva para «otros genotipos distintos de 16 y 18» y su citología refleja es negativa. ¿Cuál es el seguimiento correcto según guías ASCCP 2019?",
                    [
                        ("Programar cono LEEP diagnóstico de inmediato por positividad viral", False, "Tratar sin lesión confirmada ni riesgo inmediato elevado constituye sobretratamiento grave con morbilidad obstétrica."),
                        ("Repetir prueba de VPH-AR o co-test en doce meses para evaluar depuración o persistencia", True, "Correcto: el riesgo inmediato de NIC 3+ es bajo (<4 %), por lo que corresponde vigilancia en un año; si persiste positiva entonces se refiere a colposcopía."),
                        ("Volver al tamizaje rutinario cada cinco años como si la prueba fuera negativa", False, "La positividad de VPH-AR incrementa el riesgo a cinco años y prohíbe regresar directamente al intervalo de cinco años."),
                        ("Realizar biopsias aleatorias de los cuatro cuadrantes sin colposcopía", False, "Las biopsias a ciegas no sustituyen la vigilancia ni la evaluación colposcópica dirigida."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Prevención primaria y tamizaje molecular en consulta externa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 33 años, G1P1, tabaquismo de cinco cigarrillos al día, que recibió dos dosis de vacuna bivalente a los 15 años. Niega síntomas y pregunta si debe hacerse tamizaje o si la vacuna ya la exime. ¿Cuál es tu recomendación inicial?",
                        "opciones": [
                            {"t": "Explicar que la vacuna bivalente brinda protección definitiva de por vida y omitir el tamizaje hasta la menopausia", "ok": False, "ir": "n2", "fb": "Error: la vacuna no cubre todos los genotipos de alto riesgo ni protege frente a infecciones previas; el tamizaje sigue siendo obligatorio."},
                            {"t": "Indicar prueba primaria de VPH-AR validada (o co-test) con consejería para cesación tabáquica, explicando que la vacunación no sustituye el tamizaje", "ok": True, "ir": "n2", "fb": "Acertaste: en mayores de 30 años la prueba primaria de VPH-AR ofrece máxima sensibilidad y dejar de fumar reduce un cofactor clave de persistencia."},
                            {"t": "Tomar únicamente una prueba serológica de anticuerpos IgG contra VPH 16 y 18 en sangre", "ok": False, "ir": "n2", "fb": "La serología no forma parte del tamizaje ni identifica infecciones cervicales activas ni riesgo de displasia."},
                        ],
                    },
                    "n2": {
                        "texto": "Dos semanas después llega el resultado por NAAT: VPH-AR positivo para genotipo 16, citología refleja negativa para lesión intraepitelial. La paciente llora preocupada porque cree tener cáncer terminal y sospecha infidelidad reciente. ¿Qué acción clínica y comunicativa es prioritaria?",
                        "opciones": [
                            {"t": "Tranquilizar con evidencia (no implica cáncer ni fecha el contagio) y referir directamente a colposcopía por positividad de VPH 16", "ok": True, "ir": "n3", "fb": "Excelente integración: combinas consejería empática sin estigma con referencia colposcópica inmediata exigida para genotipo 16."},
                            {"t": "Indicarle antibióticos orales de amplio espectro y citarla en cinco años porque la citología fue negativa", "ok": False, "ir": "n3", "fb": "Los antibióticos no tratan virus y diferir cinco años con VPH 16 positivo expone a omitir una lesión precursora oculta."},
                            {"t": "Programar histerectomía profiláctica laparoscópica inmediata por tratarse del genotipo más agresivo", "ok": False, "ir": "n3", "fb": "Una prueba viral aislada jamás indica histerectomía ni procedimiento escisional sin evaluación colposcópica e histológica."},
                        ],
                    },
                    "n3": {
                        "texto": "Además pregunta si su hija sana de 11 años debería vacunarse antes de la secundaria y qué esquema recomienda la OMS 2022. ¿Cómo respondes?",
                        "opciones": [
                            {"t": "Recomendar esperar hasta después del primer embarazo para evaluar primero si se contagia", "ok": False, "ir": "fin", "fb": "La vacuna es profiláctica; retrasarla hasta después de la exposición reduce sustancialmente su eficacia protectora."},
                            {"t": "Desaconsejar la vacuna porque puede causar cáncer cervical al contener ADN viral vivo", "ok": False, "ir": "fin", "fb": "Falso: las vacunas emplean partículas L1 sin ADN viral y son completamente no infecciosas y seguras."},
                            {"t": "Recomendar vacunación profiláctica (idealmente nonavalente) entre 9 y 14 años; la OMS 2022 avala una o dos dosis en niñas sanas de 9 a 20 años", "ok": True, "ir": "fin", "fb": "Dominaste el tema: articulaste vacunación temprana segura, esquema OMS 2022 y tamizaje adulto basado en evidencia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de VPH y prevención primaria: eje oncogénico E6/E7, depuración frente a persistencia, vacunación profiláctica OMS 2022, NOM-014-SSA2-1994 y tamizaje molecular con triaje 16/18.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO — Human Papillomavirus Vaccines: WHO Position Paper (December 2022)", "anio": 2022, "url": "https://www.who.int/publications/i/item/who-wer9750-645-672"},
                {"nombre": "WHO Guideline for Screening and Treatment of Cervical Pre-cancer Lesions (2nd ed.)", "anio": 2021, "url": "https://www.who.int/publications/i/item/9789240030824"},
                {"nombre": "Modificación a la NOM-014-SSA2-1994 — Cáncer Cérvico Uterino (DOF México)", "anio": 2007, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=4916892&fecha=31/05/2007"},
                {"nombre": "USPSTF — Cervical Cancer: Screening Recommendation Statement", "anio": 2018, "url": "https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening"},
                {"nombre": "ASCCP 2019 Risk-Based Management Consensus Guidelines (Perkins et al.)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32243307/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b5-colposcopia-ifcpc",
            "numero": 2,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Principios de colposcopía y clasificación IFCPC",
            "subtitulo": "Metodología secuencial con solución salina, filtro verde, ácido acético y Lugol, evaluación de la zona de transformación IFCPC 2011 (tipos 1, 2 y 3), hallazgos menores y mayores, biopsia dirigida y correlación cito-colpo-histológica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Secuencia colposcópica estándar, tipos de zona de transformación IFCPC 2011, gradación de hallazgos menores, mayores y sospecha de invasión, biopsias dirigidas múltiples y correlación",
            "preguntaInicial": "Evalúas en la clínica de displasias a una mujer de 37 años referida por citología LIEAG con VPH 16 positivo; tras aplicar ácido acético al 5 % observas acetoblanqueamiento denso rápido y mosaico grueso en el radio de las 12, pero la unión escamocolumnar se introduce parcialmente al canal sin lograr ver su límite superior: ¿cómo clasificas la zona de transformación IFCPC 2011, qué grado de hallazgo documentas y qué muestreos son obligatorios?",
            "resumen": {
                "intro": "La colposcopía representa el puente diagnóstico esencial entre un tamizaje anormal y el tratamiento definitivo de las lesiones premalignas cervicales. Su propósito no es emitir un diagnóstico histológico definitivo con la vista, sino delimitar la zona de transformación, identificar el área de mayor sospecha y dirigir biopsias precisas que permitan una correlación confiable. Dominar la terminología internacional IFCPC 2011 estandariza el lenguaje clínico y evita subestimar lesiones endocervicales u ocultas.",
                "secciones": [
                    {
                        "titulo": "Indicaciones clínicas, equipo óptico y preparación previa al estudio",
                        "rotulos": [
                            "Indicaciones de referencia colposcópica",
                            "Óptica binocular y filtro verde",
                            "Preparación y consentimiento de la paciente",
                            "Inspección inicial macroscópica",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b5-svg-colposcopia-ifcpc",
                            "Diagrama operativo de la secuencia colposcópica, los tres tipos de zona de transformación IFCPC 2011, la distinción entre hallazgos menores y mayores y la estrategia de biopsia dirigida.",
                        ),
                        "puntos": [
                            "Las indicaciones primarias comprenden un riesgo inmediato de NIC 3 o mayor igual o superior al cuatro por ciento según ASCCP 2019: VPH 16 o 18 positivo, ASC-US con VPH-AR positivo, ASC-H, LIEAG, células glandulares atípicas, carcinoma sospechado o persistencia de LIEBG. También ameritan colposcopía la sospecha visual de lesión cervical macroscópica y el sangrado poscoital persistente sin causa benigna aparente.",
                            "El colposcopio es un microscopio estereoscópico binocular con iluminación coaxial potente y aumentos escalonados usualmente entre 7.5 y 15 veces (panorámico bajo de cuatro a siete veces para ubicar la lesión, medio de diez a quince para valorar márgenes y alto de quince a veinte veces para analizar capilares). Incorpora un filtro verde que absorbe las longitudes de onda rojas, haciendo que los capilares superficiales contrasten en tono negro intenso sobre un epitelio pálido.",
                            "Antes de iniciar se obtiene consentimiento informado explicando la indicación, los posibles hallazgos y que el examen puede generar ardor leve transitorio con ácido acético y molestia cólica breve si se toma biopsia. Conviene recomendar evitar duchas vaginales, tampones, óvulos o coito 24 a 48 horas previas; sin embargo, no debe posponerse el estudio indefinidamente si se sospecha invasión ni ante menstruación leve si existe urgencia diagnóstica. El espéculo se coloca suavemente sin lubricante espeso ni trauma epitelial.",
                            "Todo estudio comienza a simple vista examinando vulva, periné, región perianal y paredes vaginales antes de fijar la atención en el cérvix, ya que la infección por VPH es un trastorno de campo multicéntrico que con frecuencia produce lesiones sincrónicas extracervicales. Una vez expuesto el cuello uterino se retira con suavidad el exceso de moco con torunda humedecida en solución salina, sin frotar vigorosamente para no desprender epitelio displásico frágil ni desencadenar hemorragia capilar.",
                        ],
                    },
                    {
                        "titulo": "Metodología secuencial: solución salina, filtro verde, ácido acético y Lugol",
                        "rotulos": [
                            "Evaluación con solución salina y filtro verde",
                            "Mecanismo del ácido acético al 3–5 %",
                            "Prueba de Schiller con solución de Lugol",
                            "Trampa terminológica yodonegativa",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico estructurado en colposcopía: aplicación ordenada de salina, ácido acético y Lugol para mejorar especificidad y guiar la selección del sitio de biopsia.",
                        ),
                        "puntos": [
                            "La primera aplicación es solución salina fisiológica al 0.9 %, que mantiene translúcido el epitelio y permite inspeccionar el patrón vascular nativo antes de que el ácido acético blanquee el tejido. Activando el filtro verde se identifican vasos finos regulares, punteado, mosaico o vasos atípicos, así como lesiones queratósicas previas (leucoplasia), úlceras, pólipos o ectropión fisiológico.",
                            "Posteriormente se aplica ácido acético al tres o cinco por ciento de manera abundante y se aguarda al menos sesenta segundos para que actúe. El ácido deshidrata y coagula reversiblemente las nucleoproteínas intranucleares; los tejidos con alta densidad nuclear y relación núcleo-citoplasma aumentada —displasias y metaplasia inmadura— bloquean el reflejo rojo estromal y se vuelven blancos (acetoblancos). El efecto se revierte en pocos minutos y puede reaplicarse.",
                            "La prueba de Schiller consiste en aplicar solución yodoyodurada de Lugol. El epitelio escamoso maduro normal contiene abundante glucógeno citoplasmático y reacciona con el yodo adquiriendo color marrón caoba homogéneo. Por el contrario, las áreas carentes de glucógeno —displasia, epitelio cilíndrico, atrofia posmenopáusica, metaplasia inmadura o inflamación aguda— permanecen amarillo mostaza o pálidas.",
                            "Un error terminológico frecuente en residencias consiste en confundir yodonegativo con Schiller negativo. En la práctica colposcópica correcta, el epitelio normal marrón es yodopositivo (Schiller negativo, sin sospecha), mientras que el área amarilla sin captación de yodo es yodonegativa (Schiller positivo, sospechosa si coincide con acetoblanqueamiento). El Lugol delimita muy bien márgenes vaginales y ectocervicales antes de una escisión.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colposcopía de control omitiste aplicar solución salina y filtro verde antes del ácido acético al 5 %. ¿Qué información diagnóstica crucial puedes perder al saltarte ese paso inicial?",
                            "respuesta": "Se reduce la visibilidad de los patrones vasculares finos y atípicos porque el edema y blanqueamiento acético enmascaran los capilares superficiales; además dificulta reconocer si una placa blanca correspondía a leucoplasia preexistente antes del ácido.",
                        },
                    },
                    {
                        "titulo": "Evaluación general IFCPC 2011 y zona de transformación tipos 1, 2 y 3",
                        "rotulos": [
                            "Adecuación y motivo de limitación",
                            "Visibilidad de la unión escamocolumnar",
                            "Zona de transformación tipos 1, 2 y 3",
                            "Hallazgos colposcópicos normales",
                        ],
                        "puntos": [
                            "La nomenclatura de la Federación Internacional de Patología Cervical y Colposcopía (IFCPC 2011, acordada en Río de Janeiro) exige iniciar todo informe con la evaluación general para estandarizar criterios entre centros y auditorías clínicas. Se consigna si el estudio es adecuado o inadecuado; si es inadecuado debe especificarse obligatoriamente el motivo exacto, como inflamación grave, sangrado activo, cicatrización deformante, atrofia marcada o imposibilidad anatómica para exponer el cérvix.",
                            "A continuación se describe la visibilidad de la unión escamocolumnar original o nueva: completamente visible, parcialmente visible o no visible. Cuando la unión no se aprecia fácilmente en la superficie ectocervical se utiliza un espéculo endocervical o aplicadores finos para entreabrir con delicadeza el orificio cervical externo, documentando siempre si hubo que maniobrar el canal antes de concluir que el límite permanece oculto.",
                            "Con base en la posición de dicha unión se clasifica la zona de transformación: tipo 1 cuando es completamente ectocervical y totalmente visible (pequeña o grande); tipo 2 cuando presenta un componente endocervical pero sigue siendo totalmente visible con o sin ayuda de espéculo endocervical; y tipo 3 cuando tiene componente endocervical cuyo límite superior no logra visualizarse por completo. Esta distinción guía directamente la profundidad de escisión y la indicación de legrado endocervical.",
                            "Dentro de los hallazgos normales la IFCPC incluye el epitelio escamoso original (maduro o atrófico), el epitelio cilíndrico (ectropión), el epitelio escamoso metaplásico con quistes de Naboth u orificios glandulares abiertos, y la deciduosis del embarazo. Reconocer esta anatomía fisiológica normal evita sobreinterpretar la metaplasia inmadura tenue, una atrofia posmenopáusica friable o un quiste de retención vascularizado como si fueran neoplasia intraepitelial.",
                        ],
                    },
                    {
                        "titulo": "Hallazgos anormales grado 1 (menores), grado 2 (mayores) e inespecíficos",
                        "rotulos": [
                            "Principios generales: ubicación y tamaño",
                            "Grado 1 o hallazgos menores",
                            "Grado 2 o hallazgos mayores",
                            "Hallazgos inespecíficos y leucoplasia",
                        ],
                        "puntos": [
                            "Todo hallazgo anormal debe ubicarse describiendo si está dentro o fuera de la zona de transformación, precisando las horas de la carátula horaria cervical y su extensión estimada mediante el número de cuadrantes comprometidos y el porcentaje aproximado de superficie cervical. Las lesiones situadas dentro de la zona de transformación conllevan una probabilidad histológica mucho mayor de ser neoplásicas.",
                            "Los hallazgos grado 1 o menores sugieren infección viral o lesión de bajo grado: epitelio acetoblanco delgado y traslúcido, de aparición lenta y desaparición rápida, bordes irregulares o geográficos, mosaico fino regular y punteado fino regular con distancias intercapilares cortas y simétricas. No obstante, un porcentaje pequeño puede ocultar NIC 2 o mayor, por lo que no se descarta biopsia cuando el riesgo basal es alto.",
                            "Los hallazgos grado 2 o mayores predicen fuertemente lesión de alto grado: epitelio acetoblanco denso opaco (aspecto blanco ostra o tiza), aparición rápida y persistencia prolongada, borde bien delimitado y nítido, orificios glandulares engrosados en brocal blanco, mosaico grueso irregular y punteado grueso dilatado. Se suman dos signos muy específicos: el signo del borde interno (doble densidad concéntrica) y el signo de la cresta (elevación opaca).",
                            "Entre los hallazgos inespecíficos se encuentran la leucoplasia o queratosis (placa blanca visible antes del ácido acético que puede encubrir displasia o cáncer debajo y obliga a biopsia), la erosión epitelial y la captación de Lugol moteada o yodonegativa no específica sin acetoblanqueamiento denso. Jamás debe asumirse que una queratosis gruesa es benigna únicamente por su apariencia superficial.",
                        ],
                    },
                    {
                        "titulo": "Sospecha colposcópica de invasión y criterios de calidad",
                        "rotulos": [
                            "Patrón de vasos atípicos",
                            "Signos epiteliales de invasión franca",
                            "Documentación iconográfica estandarizada",
                            "Auditoría de calidad y puntuación Swede",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Identificación temprana de neovascularización atípica, ulceración y necrosis en el cérvix como puente hacia la biopsia oportuna y la estadificación oncológica correcta.",
                        ),
                        "puntos": [
                            "El marcador vascular cardinal de invasión estromal es la presencia de vasos atípicos secundarios a neoangiogénesis tumoral: capilares frágiles de calibre irregular, curso aberrante o interrumpido bruscamente, con morfologías en tirabuzón, horquilla abierta, coma o ramificación en árbol seco sin dicotomía normal. Suelen sangrar fácilmente al contacto suave con una torunda o espéculo.",
                            "Otros signos de sospecha de invasión comprenden superficie nodular o irregular friable, lesión exofítica papilomatosa endurecida, necrosis, ulceración necrótica o tumoración cervical macroscópica. Ante cualquiera de estos hallazgos se debe obtener biopsia directa amplia (evitando áreas puramente necróticas para no reportar falsos negativos) y evitar procedimientos destructivos o un cono LEEP a ciegas si el cáncer macroscópico ya es evidente.",
                            "Para garantizar reproducibilidad clínica y control de calidad, el informe colposcópico ideal incluye diagrama anatómico o fotografía digital con escala, tipo de zona de transformación, descripción IFCPC completa, ubicación exacta de cada biopsia y registro de complicaciones inmediatas. En el seguimiento de pacientes referidas permite comparar objetivamente si una lesión persiste, regresa o progresa.",
                            "Herramientas complementarias como el puntaje de Swede (cinco variables calificadas de cero a dos puntos: acetoblanqueamiento, bordes/superficie, vasos, tamaño de lesión y captación de yodo; total de cero a diez) apoyan la estratificación de riesgo. Puntuaciones de ocho a diez presentan elevada especificidad para NIC 2 o mayor y pueden respaldar estrategias expeditas en entornos seleccionados.",
                        ],
                    },
                    {
                        "titulo": "Biopsia dirigida, muestreo endocervical y correlación cito-colpo-histológica",
                        "rotulos": [
                            "Técnica de biopsias múltiples dirigidas",
                            "Indicaciones y contraindicación del LEC",
                            "Hemostasia y manejo posbiopsia",
                            "Regla de correlación y manejo de discordancia",
                        ],
                        "puntos": [
                            "Una sola biopsia cervical omite hasta un tercio de las lesiones de alto grado presentes; por ello, las guías ASCCP y los estándares colposcópicos modernos recomiendan tomar dos a cuatro biopsias dirigidas de las áreas con peor apariencia (acetoblanqueamiento más denso, mosaico grueso o signo del borde interno) usando pinzas afiladas tipo Tischler o Kevorkian. En pacientes de alto riesgo con colposcopía aparentemente normal pueden requerirse biopsias aleatorias de los cuadrantes.",
                            "El legrado endocervical (LEC) o cepillado endocervical vigoroso evalúa el epitelio oculto del canal. Se indica ante zona de transformación tipo 2 o 3 no evaluable en su totalidad, citología de células glandulares atípicas o adenocarcinoma in situ, ASC-H o LIEAG con colposcopía negativa o inadecuada, y cuando existe discrepancia entre citología e histología. Está estrictamente contraindicado durante el embarazo.",
                            "Cada muestra debe rotularse por separado especificando la hora del reloj cervical para facilitar la correlación ulterior y planear la extensión de una posible escisión. La hemostasia inmediata se logra con presión directa y solución de Monsel (subsulfato férrico) o barra de nitrato de plata; se indica evitar relaciones sexuales, tampones y baños de inmersión durante una semana y avisar si hay sangrado profuso.",
                            "La correlación cito-colpo-histológica verifica congruencia diagnóstica (diferencia máxima aceptable de un grado). Si una paciente tiene citología LIEAG o ASC-H pero colposcopía normal o biopsia con NIC 1 o negativa, se configura discordancia mayor: antes de tranquilizarla se deben revisar las laminillas citológicas e histológicas, inspeccionar vagina y vulva en busca de lesión extracervical y descartar enfermedad oculta en el canal mediante LEC o escisión diagnóstica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 42 años presenta citología de LIEAG y VPH 16 positivo; la colposcopía reporta ZT tipo 3 y dos biopsias ectocervicales informan cervicitis crónica sin displasia. ¿Puedes darla de alta a tamizaje en cinco años?",
                            "respuesta": "De ningún modo. Existe discordancia cito-histológica mayor con riesgo altísimo de lesión de alto grado o invasión oculta dentro del canal no visualizado. Corresponde revisar laminillas, evaluar vagina y realizar legrado endocervical o directamente una escisión diagnóstica según ASCCP 2019.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación operativa de hallazgos colposcópicos según IFCPC 2011",
                    "columnas": ["Categoría IFCPC", "Características visuales clave", "Significado probable"],
                    "filas": [
                        ["ZT tipo 1 / 2 / 3", "Tipo 1: totalmente ecto; tipo 2: endo visible; tipo 3: endo no visible", "Define adecuación y necesidad de LEC o escisión diagnóstica"],
                        ["Grado 1 (menores)", "Acetoblanco delgado, borde irregular, mosaico o punteado fino", "Infección productiva por VPH o probable LIEBG (NIC 1)"],
                        ["Grado 2 (mayores)", "Acetoblanco denso rápido, brocales, gruesos, cresta, borde interno", "Alta sospecha de LIEAG (NIC 2 o NIC 3)"],
                        ["Inespecíficos", "Leucoplasia (queratosis), erosión, Lugol moteado/yodonegativo", "Leucoplasia obliga a biopsia para descartar lesión oculta"],
                        ["Sospecha de invasión", "Vasos atípicos, friabilidad, úlcera, necrosis, lesión exofítica", "Biopsia amplia evitando necrosis y referencia oncológica"],
                    ],
                },
                "banderas_rojas": [
                    "Confundir un epitelio yodonegativo (Schiller positivo) con resultado normal y omitir la biopsia en un área densamente acetoblanca.",
                    "Ejecutar legrado endocervical en una paciente embarazada con prueba de embarazo no descartada.",
                    "Tomar una única biopsia en una lesión extensa o heterogénea, reduciendo sustancialmente la sensibilidad para detectar NIC 2 o mayor.",
                    "Aceptar como tranquilizadora una biopsia benigna o NIC 1 frente a una citología de LIEAG o ASC-H sin resolver la discordancia mayor.",
                    "Realizar biopsia exclusivamente sobre el centro necrótico de un tumor cervical exofítico y reportar erróneamente ausencia de malignidad.",
                ],
                "perlas": [
                    "Aplica siempre solución salina con filtro verde antes del ácido acético para observar la arquitectura vascular nativa sin enmascaramiento.",
                    "Recuerda la regla nemotécnica del yodo: el epitelio sano con glucógeno capta yodo (yodopositivo = Schiller negativo); el anormal no capta (yodonegativo = Schiller positivo).",
                    "La zona de transformación tipo 3 implica límite superior endocervical no visible y casi siempre exige muestreo endocervical o escisión diagnóstica en alto riesgo.",
                    "El signo del borde interno y el signo de la cresta son marcadores colposcópicos grado 2 muy específicos de lesión de alto grado.",
                    "Tomar dos a cuatro biopsias dirigidas de las peores áreas y rotularlas por carátula horaria mejora drásticamente la detección de NIC 2+.",
                    "Ante leucoplasia visible antes del ácido acético, realiza biopsia obligada porque la queratosis gruesa puede ocultar displasia o invasión subyacente.",
                ],
            },
            "guion": {
                "entrada": "Pasamos al segundo tema del bloque cinco: principios de colposcopía y terminología IFCPC 2011. Aquí aprenderás a mirar el cérvix en orden, distinguir lo normal de lo sospechoso y tomar biopsias precisas que no omitan lesiones de alto grado.",
                "puentes": [
                    "Comencemos por las indicaciones actuales basadas en riesgo, el equipo óptico con filtro verde y la preparación cuidadosa antes de colocar el espéculo.",
                    "Ahora repasemos la secuencia indispensable: salina fisiológica, ácido acético al tres o cinco por ciento y solución de Lugol sin confundir la terminología.",
                    "A continuación clasifiquemos la evaluación general IFCPC 2011 y los tres tipos de zona de transformación según la visibilidad endocervical.",
                    "Revisemos la diferencia entre hallazgos menores grado uno, hallazgos mayores grado dos e inespecíficos como la leucoplasia.",
                    "Detengámonos en los vasos atípicos y signos de invasión franca, junto con herramientas de calidad como el puntaje de Swede.",
                    "Concluyamos con la técnica de biopsias múltiples dirigidas, cuándo está indicado o prohibido el LEC y cómo resolver una discordancia cito-histológica.",
                ],
                "cierre": "Una colposcopía excelente no adivina la histología: describe la zona de transformación con precisión IFCPC, dirige múltiples biopsias al peor sitio y exige coherencia entre citología, imagen y patología.",
            },
            "tarjetas": [
                card("¿Para qué se activa el filtro verde del colposcopio durante la fase inicial con solución salina fisiológica?", "Absorbe longitudes de onda rojas para resaltar los capilares superficiales en negro intenso sobre fondo pálido antes de que el ácido acético blanquee el tejido."),
                card("¿Por qué el epitelio cervical displásico adquiere color blanco tras aplicar ácido acético al 3–5 % durante 60 segundos?", "El ácido acético coagula reversiblemente nucleoproteínas; al poseer mayor densidad nuclear, el epitelio displásico bloquea el reflejo rojo estromal y luce opaco."),
                card("En la prueba de Schiller con Lugol, ¿qué significa clínicamente un epitelio yodonegativo (amarillo mostaza)?", "Equivale a Schiller positivo: indica escasez de glucógeno (displasia, metaplasia inmadura, atrofia o epitelio cilíndrico) y delimita márgenes sospechosos si es acetoblanco."),
                card("¿Cómo define la nomenclatura IFCPC 2011 una zona de transformación tipo 1, tipo 2 y tipo 3?", "Tipo 1: totalmente ectocervical y visible. Tipo 2: componente endocervical pero totalmente visible. Tipo 3: componente endocervical cuyo límite superior no es visible."),
                card("Menciona tres hallazgos colposcópicos anormales clasificados como grado 1 (menores) según IFCPC 2011.", "Epitelio acetoblanco delgado, borde irregular o geográfico, mosaico fino y punteado fino regular (compatibles frecuentemente con infección viral o LIEBG)."),
                card("¿Qué dos signos colposcópicos adicionales de la IFCPC 2011 refuerzan fuertemente un hallazgo grado 2 (mayor)?", "El signo del borde interno (doble densidad acetoblanca concéntrica) y el signo de la cresta (prominencia opaca sobreelevada), muy específicos de LIEAG."),
                card("¿Qué morfologías vasculares definen a los vasos atípicos con sospecha colposcópica de invasión estromal?", "Capilares frágiles de calibre irregular, curso aberrante o interrumpido, en tirabuzón, horquilla rota, coma o ramificación en árbol seco sin dicotomía normal."),
                card("¿Por qué una placa de leucoplasia (queratosis) visible antes del ácido acético exige biopsia aunque no cambie con el acético?", "Se clasifica como hallazgo inespecífico porque la capa gruesa de queratina oculta la visualización estromal y puede cubrir displasia grave o carcinoma invasor."),
                card("¿Cuántas biopsias dirigidas se recomiendan hoy en una colposcopía con hallazgos anormales para maximizar la detección de NIC 2+?", "Entre dos y cuatro biopsias dirigidas de las áreas con peor apariencia (mayor densidad acetoblanca o mosaico grueso), rotuladas por carátula horaria."),
                card("¿Cuáles son las principales indicaciones del legrado endocervical (LEC) y cuál es su contraindicación absoluta?", "Indicado en ZT tipo 2 o 3, AGC/AIS, ASC-H/LIEAG con colposcopía negativa o discordancia. Contraindicación absoluta: embarazo."),
                card("¿Qué variables integra el puntaje de Swede y qué rango sugiere alta especificidad para lesión de alto grado?", "Acetoblanqueamiento, bordes/superficie, vasos, tamaño de lesión y captación de yodo (0–2 puntos cada una, máximo 10). Puntajes de 8 a 10 son muy específicos de NIC 2+."),
                card("¿Qué conducta exige una discordancia mayor como citología LIEAG con biopsia ectocervical negativa o NIC 1 en una ZT tipo 3?", "Revisar laminillas citológicas e histológicas, inspeccionar vagina y vulva y efectuar LEC o escisión diagnóstica; nunca tranquilizar con seguimiento rutinario."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 35 años acude por citología ASC-US con VPH-AR positivo. Con ayuda del espéculo endocervical logras ver la unión escamocolumnar completa, aunque esta penetra unos milímetros dentro del canal. Según IFCPC 2011, ¿cómo clasificas la zona de transformación?",
                    [
                        ("Zona de transformación tipo 1 porque es completamente visible", False, "El tipo 1 exige además ubicación puramente ectocervical sin ningún componente dentro del canal."),
                        ("Zona de transformación tipo 2 porque tiene componente endocervical pero es totalmente visible", True, "Exacto: el tipo 2 combina ubicación endocervical parcial con visualización completa empleando o no espéculo endocervical."),
                        ("Zona de transformación tipo 3 porque ingresa al orificio cervical externo", False, "El tipo 3 se reserva para los casos donde la unión escamocolumnar endocervical no es visible por completo."),
                        ("Colposcopía inadecuada aunque se observe la unión por requerir pinzas", False, "Usar espéculo endocervical es parte normal de la técnica y no vuelve inadecuado al estudio si todo es visible."),
                    ],
                ),
                preg(
                    2,
                    "En una colposcopía realizas la prueba de Schiller con Lugol y una extensa área acetoblanca densa permanece color amarillo mostaza. ¿Cómo redactas este hallazgo con exactitud?",
                    [
                        ("Lesión yodopositiva, Schiller negativa, compatible con epitelio sano", False, "El epitelio sano con glucógeno capta el yodo y se torna marrón caoba; esa descripción es totalmente opuesta."),
                        ("Lesión yodonegativa, Schiller positiva, concordante con pérdida de glucógeno y sospecha de lesión", True, "Correcto: yodonegativo y Schiller positivo son sinónimos que señalan falta de captación de yodo en áreas displásicas, cilíndricas o atróficas."),
                        ("Epitelio metaplásico normal por respuesta adecuada al ácido acético", False, "Un área densamente acetoblanca que además no capta yodo es altamente sospechosa y amerita biopsia dirigida."),
                        ("Prueba de Schiller inválida por presencia de sangre oculta", False, "La falta focal de tinción en área acetoblanca no invalida la prueba sino que ayuda a delimitar la lesión."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes hallazgos colposcópicos corresponde a la categoría grado 2 (mayores) de la clasificación IFCPC 2011?",
                    [
                        ("Epitelio acetoblanco delgado con borde geográfico irregular", False, "Estas características corresponden a hallazgos grado 1 o menores, propios de cambios virales o LIEBG."),
                        ("Mosaico fino regular con desaparición acética rápida", False, "El mosaico fino y blanqueamiento lento o fugaz pertenecen a los hallazgos menores."),
                        ("Quistes de Naboth con epitelio metaplásico liso alrededor", False, "Los quistes de Naboth y la metaplasia lisa son hallazgos colposcópicos normales."),
                        ("Acetoblanqueamiento denso de aparición rápida con mosaico grueso y signo de la cresta", True, "Exacto: densidad acética rápida, mosaico o punteado gruesos, orificios glandulares engrosados, borde interno y cresta definen grado 2."),
                    ],
                ),
                preg(
                    4,
                    "Al inspeccionar el cérvix de una mujer de 51 años con sangrado poscoital observas, con solución salina y filtro verde, vasos gruesos en tirabuzón que se interrumpen bruscamente junto a una zona ulcerada que sangra al roce. ¿Cuál es la conducta inmediata?",
                    [
                        ("Programar crioterapia inmediata por tratarse de un ectropión sangrante", False, "Ablación ante sospecha de invasión destruye el espécimen e impide diagnosticar y estadificar un cáncer invasor."),
                        ("Omitir biopsia y repetir citología en tres meses tras ciclo de antibióticos", False, "Los vasos atípicos y la ulceración exigen diagnóstico histológico urgente sin demoras."),
                        ("Tomar biopsia dirigida amplia de la zona viable (evitando tejido necrótico) y referir de forma prioritaria por sospecha de carcinoma invasor", True, "Correcto: los vasos atípicos y la friabilidad ulcerada son banderas rojas de invasión; debe confirmarse histología evitando muestrear solo necrosis."),
                        ("Realizar exclusivamente prueba de VPH-AR antes de decidir si requiere biopsia", False, "Ante sospecha clínica de cáncer invasor nunca se espera un resultado viral; el estándar es biopsia directa inmediata."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál es la mejor explicación técnica para tomar de dos a cuatro biopsias dirigidas durante una colposcopía con lesión sospechosa en lugar de una sola muestra?",
                    [
                        ("Aumenta significativamente la sensibilidad para detectar NIC 2 o mayor, pues una sola biopsia puede omitir hasta un tercio de lesiones de alto grado", True, "Exacto: los focos displásicos suelen ser heterogéneos y el muestreo múltiple de las peores áreas evita falsos negativos graves."),
                        ("Sustituye siempre la necesidad de legrado endocervical en zonas de transformación tipo 3", False, "Las biopsias ectocervicales múltiples no evalúan la enfermedad oculta dentro del canal endocervical."),
                        ("Permite emitir el alta definitiva inmediata aunque exista citología de LIEAG discordante", False, "Si existe discordancia mayor se requiere revisión y descartar lesión oculta endocervical o vaginal."),
                        ("Elimina por completo el sangrado posterior al estimular vasoconstricción refleja", False, "Más sitios de biopsia no producen vasoconstricción; la hemostasia se controla con Monsel o nitrato de plata."),
                    ],
                ),
                preg(
                    6,
                    "Observas una placa blanca nacarada y sobreelevada en el labio anterior del cérvix desde el primer momento de la inspección con solución salina, antes de aplicar ácido acético. ¿Cómo se clasifica y maneja?",
                    [
                        ("Hallazgo normal tipo quiste de Naboth que no amerita seguimiento", False, "Los quistes de Naboth son elevaciones translúcidas o amarillentas con vasos finos ramificados, no placas queratósicas opacas."),
                        ("Hallazgo menor que únicamente requiere observación en cinco años", False, "No es hallazgo menor y su presencia antes del acético impide evaluar el epitelio subyacente."),
                        ("Hallazgo inespecífico (leucoplasia o queratosis) que requiere biopsia obligada para descartar displasia o cáncer oculto", True, "Correcto: la leucoplasia puede encubrir lesiones de alto grado o invasión bajo la capa córnea y exige confirmación histológica."),
                        ("Artefacto de luz halógena del colposcopio sin relevancia clínica", False, "Si persiste al cambiar ángulo e intensidad lumínica corresponde a queratosis verdadera, no a reflejo óptico."),
                    ],
                ),
                preg(
                    7,
                    "¿En cuál de las siguientes situaciones está estrictamente contraindicado realizar un legrado endocervical durante la colposcopía?",
                    [
                        ("Mujer de 46 años no embarazada con ZT tipo 3 y citología ASC-H", False, "En esta paciente el LEC sí está indicado para descartar lesión endocervical oculta."),
                        ("Mujer de 27 años con gestación de 14 semanas y biopsia ectocervical de NIC 2", True, "Exacto: el LEC está contraindicado en el embarazo por riesgo de hemorragia obstétrica, infección, rotura de membranas y pérdida gestacional."),
                        ("Mujer de 38 años posmenopáusica precoz con citología AGC sin lesión ectocervical", False, "Ante AGC es imprescindible muestrear el canal endocervical (y endometrio según edad/riesgo)."),
                        ("Mujer de 41 años con LIEAG y colposcopía adecuada sin lesiones visibles en ectocérvix", False, "Cuando la citología sugiere alto grado y no hay lesión visible ectocervical, el LEC es fundamental."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente de 39 años llega con citología de LIEAG y VPH 16 positivo. El colposcopista describe ZT tipo 3, observa un área acetoblanca tenue en el radio de las 6 y la biopsia reporta NIC 1. ¿Cuál es la interpretación correcta?",
                    [
                        ("Correlación perfecta porque cualquier displasia explica la citología de alto grado", False, "Existe una brecha de más de un grado entre citología LIEAG y biopsia NIC 1 con canal no evaluado."),
                        ("Regresión espontánea completa comprobada por la biopsia ectocervical", False, "No puede declararse regresión con una ZT tipo 3 no visible y VPH 16 positivo."),
                        ("Discordancia cito-colpo-histológica mayor; se requiere revisión de laminillas, descartar lesión vaginal y efectuar LEC o escisión diagnóstica", True, "Correcto: el riesgo de NIC 2+ o cáncer oculto sigue siendo muy elevado; nunca se tranquiliza ni se regresa a control anual simple."),
                        ("Realizar crioterapia ablativa del radio de las 6 sin revisar el canal endocervical", False, "La crioterapia está contraindicada ante ZT tipo 3 y discordancia mayor por riesgo de tratar mal o enmascarar cáncer."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Estudio colposcópico sistemático en zona de transformación tipo 3",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente de 41 años, G2P2, prueba de embarazo negativa, referida por citología LIEAG y VPH 16 positivo. Después de colocar suavemente el espéculo y retirar moco, ¿qué solución y ajuste aplicas primero?",
                        "opciones": [
                            {"t": "Aplicar directamente solución de Lugol para ahorrar tiempo", "ok": False, "ir": "n2", "fb": "El Lugol inicial tiñe la superficie y bloquea tanto la valoración vascular nativa como la respuesta al ácido acético."},
                            {"t": "Aplicar solución salina fisiológica al 0.9 % y examinar con filtro verde antes del ácido acético al 3–5 %", "ok": True, "ir": "n2", "fb": "Técnica impecable: observas primero los capilares nativos y posibles zonas de leucoplasia antes del blanqueamiento acético."},
                            {"t": "Raspar vigorosamente el ectocérvix con gasa seca hasta provocar sangrado", "ok": False, "ir": "n2", "fb": "Frotar con fuerza desprende epitelio displásico frágil y empeora la visibilidad con hemorragia."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras aplicar ácido acético al 5 % y esperar 60 segundos identificas un área acetoblanca densa de aparición rápida con orificios glandulares engrosados y mosaico grueso en el radio de las 11 a 1; la unión escamocolumnar se introduce al canal y no se visualiza su límite superior ni con espéculo endocervical. ¿Cómo clasificas el estudio?",
                        "opciones": [
                            {"t": "ZT tipo 1 con hallazgos normales por tratarse de metaplasia madura", "ok": False, "ir": "n3", "fb": "Incorrecto: el borde superior no se visualiza y los hallazgos descritos son claramente de alto grado."},
                            {"t": "ZT tipo 2 con hallazgos menores grado 1 que permiten diferir biopsia", "ok": False, "ir": "n3", "fb": "Equivocas tanto la visibilidad de la UEC (es tipo 3) como la gravedad del patrón colposcópico (es grado 2)."},
                            {"t": "ZT tipo 3 con hallazgos mayores grado 2 sospechosos de LIEAG", "ok": True, "ir": "n3", "fb": "Clasificación IFCPC 2011 exacta: reconociste el componente endocervical oculto y los datos clásicos de alto grado."},
                        ],
                    },
                    "n3": {
                        "texto": "Con los hallazgos documentados y sabiendo que la paciente no está embarazada, ¿qué procedimiento de muestreo realizas en este acto colposcópico?",
                        "opciones": [
                            {"t": "Tomar dos a cuatro biopsias dirigidas de las peores áreas (rotuladas por hora) más legrado endocervical, registrando correlación futura", "ok": True, "ir": "fin", "fb": "Dominaste el tema: maximizas sensibilidad con biopsias múltiples, evalúas el canal oculto mediante LEC y aseguras correlación rigurosa."},
                            {"t": "Realizar una sola biopsia superficial del borde externo y omitir el LEC por la edad", "ok": False, "ir": "fin", "fb": "Una biopsia única marginal puede subestimar la lesión y omitir el LEC en ZT tipo 3 deja el canal sin estudio."},
                            {"t": "Aplicar crioterapia en el mismo acto sin confirmación histológica ni evaluación endocervical", "ok": False, "ir": "fin", "fb": "Ablación con ZT tipo 3 y sospecha de alto grado está contraindicada porque no trata enfermedad oculta ni entrega pieza histológica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de colposcopía y clasificación IFCPC 2011: secuencia salina-filtro verde-acético-Lugol, tipos de ZT, hallazgos menores y mayores, biopsias múltiples y correlación cito-histológica.",
                    },
                },
            },
            "guias": [
                {"nombre": "IFCPC 2011 Colposcopic Terminology (Bornstein et al., Obstet Gynecol)", "anio": 2012, "url": "https://pubmed.ncbi.nlm.nih.gov/22914406/"},
                {"nombre": "ASCCP 2019 Risk-Based Management Consensus Guidelines (Perkins et al.)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32243307/"},
                {"nombre": "IFCPC — Official Clinical Education & Colposcopy Resources", "anio": 2024, "url": "https://www.ifcpc.org"},
                {"nombre": "ASCCP Management Guidelines Official Web Application", "anio": 2024, "url": "https://app.asccp.org"},
                {"nombre": "Modificación a la NOM-014-SSA2-1994 — Cáncer Cérvico Uterino (DOF México)", "anio": 2007, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=4916892&fecha=31/05/2007"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b5-liebg-lieag-ais-cono",
            "numero": 3,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Lesiones intraepiteliales escamosas (LIEBG/LIEAG) y adenocarcinoma in situ",
            "subtitulo": "Decisiones basadas en riesgo ASCCP 2019, manejo conservador de LIEBG y NIC 2 en jóvenes, tratamiento escisional frente a ablativo de LIEAG, diagnóstico y manejo de AIS (SGO 2020), comparación entre LEEP y cono frío, márgenes y complicaciones",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Umbrales ASCCP 2019, conducta conservadora en NIC 1 frente a escisión en NIC 2/3, pieza íntegra en AIS y tabla técnica comparativa entre LEEP y cono con bisturí frío",
            "preguntaInicial": "Atiendes a dos pacientes: una de 23 años con biopsia de NIC 2 y unión escamocolumnar completamente visible que desea embarazarse en tres años, y otra de 36 años con biopsia de adenocarcinoma in situ y paridad satisfecha: ¿por qué una es candidata a observación estrecha mientras la otra requiere cono diagnóstico íntegro e histerectomía?",
            "resumen": {
                "intro": "El tratamiento de las lesiones precursoras cervicales busca equilibrar dos metas opuestas: eliminar de manera curativa la enfermedad con potencial de invasión y evitar escisiones innecesarias que incrementen el riesgo de parto pretérmino en futuras gestaciones. El consenso ASCCP 2019 sustituyó las decisiones aisladas por un modelo basado en el riesgo real de NIC 3 o mayor, integrando edad, antecedente viral, paridad y anatomía de la zona de transformación, mientras las guías SGO 2020 precisan la mayor exigencia quirúrgica del adenocarcinoma in situ.",
                "secciones": [
                    {
                        "titulo": "Umbrales ASCCP 2019 y nomenclatura histológica de dos niveles (LAST)",
                        "rotulos": [
                            "Terminología LAST y utilidad de p16 en NIC 2",
                            "Riesgo inmediato de NIC 3+ como eje clínico",
                            "Tratamiento expedito o «ver y tratar»",
                            "Principio de equidad entre pruebas",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b5-svg-lie-ais-leep",
                            "Cuadro comparativo de los umbrales de riesgo ASCCP 2019, el manejo diferenciado de LIEBG, LIEAG y adenocarcinoma in situ y la elección entre cono LEEP y cono frío.",
                        ),
                        "puntos": [
                            "El proyecto LAST estandarizó la nomenclatura histológica en dos niveles biológicos: LIEBG (equivalente a NIC 1, expresión productiva viral usualmente transitoria) y LIEAG (agrupa NIC 2 y NIC 3). Como NIC 2 tiene reproducibilidad diagnóstica intermedia, la tinción inmunohistoquímica p16 resulta decisiva: si es negativa o irregular se clasifica biológicamente como LIEBG; si es positiva difusa en bloque confirma LIEAG.",
                            "Las guías ASCCP 2019 basan cada decisión en el riesgo inmediato y a cinco años de NIC 3 o mayor. Un riesgo inmediato inferior a cuatro por ciento se maneja con vigilancia (un año si el riesgo a cinco años es igual o mayor a 0.55 %, tres años entre 0.15 y 0.54 %, y cinco años si es menor a 0.15 %). Entre cuatro y veinticuatro por ciento corresponde colposcopía obligatoria.",
                            "Cuando el riesgo inmediato alcanza entre veinticinco y cincuenta y nueve por ciento resulta aceptable tanto la colposcopía con biopsia como el tratamiento escisional expedito; a partir de sesenta por ciento se prefiere el tratamiento expedito sin esperar biopsias previas en mujeres no embarazadas de veinticinco años o más (por ejemplo, citología LIEAG con VPH 16 positivo o pérdida prolongada de tamizaje).",
                            "Un pilar conceptual clave del consenso es tratar riesgos iguales de forma igual, independientemente de la combinación de pruebas que originó esa cifra. Por ello, una paciente con antecedente reciente de VPH persistente y resultado aparentemente leve puede superar el umbral de referencia, mientras otra con tamizaje previo negativo frecuente tiene un riesgo sustancialmente menor.",
                        ],
                    },
                    {
                        "titulo": "Manejo de LIEBG (NIC 1) y conducta en pacientes menores de 25 años",
                        "rotulos": [
                            "Alta regresión de NIC 1 de bajo riesgo",
                            "NIC 1 precedida por citología de alto grado",
                            "Persistencia mayor o igual a dos años",
                            "Enfoque conservador en menores de 25 años",
                        ],
                        "puntos": [
                            "Cuando se confirma histológicamente NIC 1 tras una citología o prueba de bajo riesgo (ASC-US, LIEBG o VPH positivo distinto de 16 y 18), la conducta recomendada es estrictamente conservadora sin tratamiento escisional ni ablativo. Entre sesenta y ochenta por ciento de estas lesiones regresionan espontáneamente en dos años, por lo que basta vigilancia con prueba de VPH o co-test a los doce meses.",
                            "El escenario cambia cuando la biopsia de NIC 1 fue precedida por un resultado de alto riesgo como ASC-H o LIEAG. En esa situación el riesgo de una lesión de alto grado no muestreada sigue siendo significativo: se recomienda revisar las laminillas, verificar que la colposcopía sea adecuada y sin componente endocervical oculto y optar por escisión diagnóstica o vigilancia muy estrecha a seis meses si existe deseo genésico.",
                            "Si la lesión NIC 1 persiste documentada durante al menos dos años consecutivos pero la zona de transformación es visible y la paciente desea evitar intervención, continuar bajo observación periódica sigue siendo una alternativa aceptable y segura; no obstante, si la adherencia es incierta, la paciente lo prefiere o el límite superior no es visible, puede ofrecerse tratamiento escisional o ablativo según criterios.",
                            "En pacientes menores de veinticinco años el potencial de regresión espontánea es extraordinariamente alto y el cáncer invasor resulta sumamente raro, mientras que los procedimientos escisionales pueden aumentar morbilidad obstétrica futura. Por lo tanto, no se trata NIC 1 y el manejo de NIC 2 se individualiza con prioridad hacia la preservación cervical cuando el seguimiento es confiable.",
                        ],
                    },
                    {
                        "titulo": "Manejo de LIEAG (NIC 2 y NIC 3), criterios de ablación y fertilidad",
                        "rotulos": [
                            "NIC 3 como indicación de tratamiento obligado",
                            "NIC 2 conservadora en deseo reproductivo",
                            "Requisitos estrictos para métodos ablativos",
                            "Cuándo prohibir crioterapia o termocoagulación",
                        ],
                        "puntos": [
                            "El diagnóstico histológico de NIC 3 conlleva un riesgo sustancial de progresión a carcinoma invasor cercano al treinta por ciento en treinta años cuando no se trata, por lo que el tratamiento escisional constituye la conducta obligatoria en toda paciente no embarazada independientemente de la edad. No se acepta observación expectante de rutina para NIC 3 fuera del embarazo.",
                            "En NIC 2 confirmada en mujeres menores de veinticinco años —o de cualquier edad cuando el riesgo obstétrico de un cono pesa más que el riesgo oncológico y se cuenta con excelente adherencia— es aceptable la observación conservadora siempre que la unión escamocolumnar sea completamente visible y el canal esté sano. Consiste en colposcopía y citología cada seis meses hasta veinticuatro meses; si persiste o progresa se trata.",
                            "Las técnicas ablativas (crioterapia, vaporización con láser de dióxido de carbono o termocoagulación) destruyen el epitelio superficial sin entregar espécimen patológico. Solo pueden emplearse si se cumplen todos los criterios de seguridad: lesión totalmente ectocervical y visible (zona de transformación tipo 1), legrado endocervical negativo, biopsia concordante sin invasión, ausencia de enfermedad glandular y sin antecedente de tratamiento previo.",
                            "Los procedimientos ablativos están formalmente prohibidos ante cualquier sospecha de microinvasión o carcinoma invasor, adenocarcinoma in situ, zona de transformación tipo 3, lesión extensa no abarcada por la criosonda, discordancia cito-histológica o antecedente de conización. En esos contextos se requiere forzosamente un método escisional que permita evaluación completa de márgenes y descarte invasión oculta.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 22 años nuligesta presenta biopsia de NIC 2 p16 positiva, unión escamocolumnar completamente visible en el ectocérvix, LEC negativo y gran deseo de embarazarse en cuatro años. ¿Qué opciones explicas?",
                            "respuesta": "Aunque el tratamiento es aceptable, en menores de 25 años o cuando prima la preocupación reproductiva con ZT tipo 1 y adherencia garantizada, la opción preferida es observación estrecha con colposcopía y citología cada 6 meses hasta por 24 meses; si progresa a NIC 3 o persiste se realiza escisión.",
                        },
                    },
                    {
                        "titulo": "Adenocarcinoma in situ (AIS): desafíos diagnósticos y guías SGO 2020",
                        "rotulos": [
                            "Origen endocervical y lesiones en salto",
                            "Escisión diagnóstica en pieza única íntegra",
                            "Histerectomía como estándar definitivo",
                            "Criterios estrictos de preservación fértil",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Enfoque oncológico de precisión ante el adenocarcinoma in situ endocervical: descartar invasión oculta mediante cono íntegro antes de definir histerectomía o vigilancia fértil.",
                        ),
                        "puntos": [
                            "El adenocarcinoma in situ es el precursor glandular del adenocarcinoma cervical y se vincula principalmente con VPH 18 y 16. A diferencia de las lesiones escamosas, asienta en lo profundo de las criptas endocervicales, se detecta con menor sensibilidad mediante citología y colposcopía, suele ser multifocal y presenta las temidas lesiones en salto que dejan epitelio aparentemente sano entre focos neoplásicos.",
                            "Por su elevada asociación con adenocarcinoma invasor oculto (cerca de quince por ciento tras una biopsia inicial de AIS), las guías SGO/ASCCP 2020 exigen siempre un procedimiento escisional diagnóstico antes de tomar una decisión definitiva. El espécimen debe obtenerse en una pieza única, intacta y no fragmentada con longitud mínima recomendada de diez milímetros; se desaconseja la escisión en dos partes tipo sombrero.",
                            "Una vez descartado cáncer invasor en el cono, la histerectomía total extrafascial constituye el tratamiento definitivo estándar en toda mujer con paridad satisfecha o cuando los márgenes endocervicales o estromales resultan positivos (en cuyo caso incluso puede requerirse reconización previa a la histerectomía para excluir carcinoma invasor que exigiría cirugía radical).",
                            "El manejo conservador preservador de fertilidad solo resulta admisible tras un cono íntegro con márgenes negativos y muestreo endocervical residual negativo, en pacientes plenamente informadas sobre el riesgo residual de hasta diez por ciento y comprometidas con vigilancia estricta mediante co-test y legrado endocervical cada seis meses durante tres años, seguido de vigilancia anual hasta completar paridad e histerectomía posterior recomendada.",
                        ],
                    },
                    {
                        "titulo": "Comparación técnica: cono con asa diatérmica (LEEP) frente a cono frío",
                        "rotulos": [
                            "Indicaciones y ejecución del LEEP",
                            "Indicaciones y técnica del cono con bisturí frío",
                            "Artefacto térmico y calidad de márgenes",
                            "Estrategia estéril y elección del tamaño",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Aplicación de principios estrictos de asepsia, exposición anatómica segura y hemostasia controlada en el campo quirúrgico durante la realización de LEEP o conización con bisturí frío.",
                        ),
                        "puntos": [
                            "La escisión electroquirúrgica con asa diatérmica (LEEP) utiliza corriente eléctrica de alta frecuencia con modo corte o mezcla para extraer la zona de transformación de forma ambulatoria bajo anestesia local paracervical con vasoconstrictor. Ofrece menor sangrado intraoperatorio, menor duración quirúrgica, menor costo y eficacia curativa superior al noventa por ciento en lesiones escamosas de alto grado.",
                            "La conización con bisturí frío se practica en quirófano bajo anestesia regional o general, empleando suturas hemostáticas laterales de ángulo para ligar las ramas cervicovaginales descendentes de la arteria uterina y disección geométrica con bisturí sin energía eléctrica. Al preservar intacto el epitelio marginal sin quemadura, sigue siendo la técnica preferida para adenocarcinoma in situ, sospecha de microinvasión o zonas de transformación tipo 3 profundas.",
                            "La desventaja principal del LEEP es el artefacto térmico de coagulación en el borde de sección (de 0.2 a 0.5 milímetros), que ocasionalmente dificulta al patólogo confirmar el estado real del margen si se emplea energía excesiva o se realiza paso muy lento. No obstante, ejecutado en un solo trazo limpio con asa acorde al tamaño de la lesión, proporciona excelente legibilidad histológica en NIC 2 y NIC 3.",
                            "La profundidad de escisión se adapta al tipo de zona de transformación IFCPC 2011: de siete a diez milímetros en tipo 1, diez a quince milímetros en tipo 2 y hasta quince o veinte milímetros en tipo 3 (o según necesidad diagnóstica en AIS). Se debe aplicar asepsia vaginal adecuada, confirmar ausencia de embarazo, utilizar evacuador de humos con filtración viral en LEEP y verificar hemostasia con electrocoagulación en bola o solución de Monsel.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 años sin hijos tiene biopsia de adenocarcinoma in situ y requiere cono diagnóstico preservador de fertilidad. ¿Qué técnica minimiza el artefacto térmico en márgenes y cuál es la longitud mínima recomendada?",
                            "respuesta": "El cono con bisturí frío es preferido porque ofrece una pieza única intacta con márgenes limpios sin artefacto térmico; la longitud mínima recomendada por SGO 2020 es de al menos 10 milímetros (evitando resecciones fragmentadas tipo sombrero).",
                        },
                    },
                    {
                        "titulo": "Márgenes quirúrgicos, complicaciones del cono y seguimiento inicial",
                        "rotulos": [
                            "Conducta ante márgenes positivos en NIC 2/3",
                            "Complicaciones agudas y tardías",
                            "Riesgo obstétrico proporcional a la profundidad",
                            "Cuidados posoperatorios e instrucciones de alarma",
                        ],
                        "puntos": [
                            "En NIC 2 o NIC 3, un margen ectocervical positivo tras LEEP no indica reconización ni histerectomía inmediata; la ASCCP 2019 recomienda vigilancia con prueba de VPH o co-test a los seis meses, ya que el tejido restante cauterizado frecuentemente erradica residuos marginales. Si el margen endocervical o el LEC poscono resultan positivos en pacientes de veinticinco años o más, se individualiza entre vigilancia estrecha a seis meses o nueva escisión si la fertilidad está completa.",
                            "Las complicaciones inmediatas incluyen hemorragia perioperatoria (especialmente en cono frío), quemaduras térmicas vaginales accidentales en LEEP y lesión rara de vejiga o recto en resecciones profundas. La hemorragia secundaria ocurre habitualmente entre los siete y catorce días al desprenderse la escara hemostática; se suma riesgo de infección pélvica o absceso y, a mediano plazo, estenosis cicatrizal cervical capaz de producir hematometra o dificultar el muestreo futuro.",
                            "La secuela reproductiva de mayor impacto es el incremento de parto pretérmino espontáneo, rotura prematura de membranas y bajo peso al nacer. Este riesgo no es absoluto ni homogéneo: aumenta proporcionalmente con la profundidad y el volumen extirpado —particularmente cuando se superan los diez a quince milímetros— y se multiplica ante conos repetidos. Por ello se debe extirpar solo el tejido necesario sin excesos.",
                            "Al egreso se aconseja evitar coito, tampones, duchas vaginales y ejercicio extenuante durante cuatro semanas mientras completa la epitelización cervical. La paciente debe recibir instrucciones claras de alarma para acudir a urgencias: sangrado mayor al de una menstruación abundante con coágulos, fiebre, flujo fétido purulento o dolor pélvico progresivo. La primera prueba de curación molecular suele programarse a los seis meses.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa: LEEP frente a conización con bisturí frío",
                    "columnas": ["Característica", "Cono con asa diatérmica (LEEP)", "Cono con bisturí frío"],
                    "filas": [
                        ["Entorno y anestesia", "Ambulatorio / anestesia local paracervical", "Quirófano / regional o general"],
                        ["Artefacto térmico en margen", "Leve (0.2–0.5 mm); menor si trazo limpio", "Ausente (márgenes limpios óptimos)"],
                        ["Indicaciones preferidas", "LIEAG (NIC 2/3), ZT tipos 1 y 2", "AIS, sospecha de microinvasión, ZT tipo 3 profunda"],
                        ["Sangrado y costo", "Menores; electrocoagulación / Monsel", "Mayores; requiere suturas hemostáticas"],
                        ["Riesgo obstétrico futuro", "Menor si <=10 mm; sube si >10–15 mm", "Mayor riesgo de estenosis e incompetencia cervical"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar ablación con crioterapia o láser ante un adenocarcinoma in situ, sospecha de microinvasión, zona de transformación tipo 3 o LEC positivo.",
                    "Realizar un cono fragmentado en dos piezas (tipo sombrero) en adenocarcinoma in situ, comprometiendo la evaluación de márgenes libres.",
                    "Proceder directamente a histerectomía simple tras biopsia de AIS sin efectuar primero un cono diagnóstico que excluya adenocarcinoma invasor oculto.",
                    "Ejecutar tratamiento escisional de rutina en una mujer con NIC 1 precedida por citología de bajo riesgo ignorando su alta tasa de regresión.",
                    "Rechazar el seguimiento poscono ante márgenes negativos en AIS, olvidando la naturaleza multifocal y las lesiones en salto.",
                ],
                "perlas": [
                    "En NIC 2, la tinción p16 separa el comportamiento biológico: negativa equivale a LIEBG; positiva en bloque difuso confirma LIEAG.",
                    "Según ASCCP 2019, un riesgo inmediato de NIC 3+ >=4 % indica colposcopía y >=25 % (preferido >=60 %) permite tratamiento escisional expedito.",
                    "El adenocarcinoma in situ suele vincularse a VPH 18, presenta lesiones en salto y exige cono diagnóstico íntegro >=10 mm antes de definir conducta.",
                    "La histerectomía total es el estándar definitivo tras AIS si la paridad está satisfecha o los márgenes del cono resultan positivos.",
                    "Un margen ectocervical positivo en NIC 2/3 tras LEEP se vigila con prueba de VPH o co-test a los 6 meses sin reconizar automáticamente.",
                    "El riesgo de parto pretérmino poscono se relaciona directamente con la profundidad de resección (>10–15 mm) y los procedimientos repetidos.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tema tres del bloque cinco: manejo de lesiones intraepiteliales escamosas y adenocarcinoma in situ. Aquí aprenderás a equilibrar el control oncológico estricto con la preservación de la fertilidad aplicando los umbrales de riesgo ASCCP 2019 y las guías SGO 2020.",
                "puentes": [
                    "Empecemos por la nomenclatura LAST de dos niveles, el uso de p16 en NIC 2 y los umbrales cuantitativos de riesgo inmediato en ASCCP 2019.",
                    "Ahora diferenciemos el manejo conservador de la lesión de bajo grado y por qué las menores de veinticinco años reciben especial protección cervical.",
                    "Revisemos después el tratamiento obligado de NIC 3, las excepciones conservadoras en NIC 2 y las condiciones estrictas para aplicar ablación.",
                    "Detengámonos en el adenocarcinoma in situ: por qué sus lesiones en salto obligan a un cono único íntegro e histerectomía como estándar definitivo.",
                    "Comparemos con precisión quirúrgica el cono LEEP ambulatorio frente al cono con bisturí frío en quirófano, cuidando la profundidad y la asepsia.",
                    "Cerremos evaluando la conducta ante márgenes positivos, las complicaciones poscono y el seguimiento inicial con datos de alarma.",
                ],
                "cierre": "Trata con firmeza lo que tiene verdadero potencial invasor, respeta el cérvix cuando el riesgo es bajo y exige piezas íntegras con márgenes legibles ante cualquier lesión glandular.",
            },
            "tarjetas": [
                card("¿Cómo ayuda la inmunohistoquímica p16 en una biopsia cervical informada inicialmente como NIC 2 según el consenso LAST?", "Separa dos comportamientos biológicos: p16 negativa o irregular se clasifica como LIEBG; p16 positiva difusa en bloque confirma LIEAG."),
                card("En el consenso ASCCP 2019, ¿qué umbrales de riesgo inmediato de NIC 3+ guían la colposcopía y el tratamiento escisional expedito?", "Riesgo inmediato >=4 % indica colposcopía; >=25 % hace aceptable el tratamiento expedito y >=60 % lo señala como conducta preferida en >=25 años no embarazadas."),
                card("¿Cuál es el manejo de primera línea ante una biopsia de NIC 1 precedida por citología ASC-US o LIEBG y por qué?", "Observación conservadora con prueba de VPH o co-test a los 12 meses; entre 60 y 80 % regresionan espontáneamente sin requerir escisión."),
                card("¿Bajo qué condiciones es aceptable la observación conservadora de una NIC 2 histológica en lugar del tratamiento escisional inmediato?", "En pacientes <25 años (o si preocupa el riesgo obstétrico futuro) con UEC totalmente visible, sin sospecha de invasión y adherencia a colposcopía/citología c/6 meses."),
                card("Menciona cinco requisitos obligatorios para elegir una terapia ablativa (crioterapia o láser) en lugar de un método escisional.", "ZT tipo 1 totalmente visible, LEC negativo, sin sospecha de invasión, sin enfermedad glandular (AIS), biopsia concordante y sin tratamiento escisional previo."),
                card("¿Qué son las lesiones en salto del adenocarcinoma in situ (AIS) y qué implicación quirúrgica directa generan?", "Son focos glandulares neoplásicos multifocales separados por epitelio aparentemente sano en las criptas endocervicales; obligan a un cono íntegro y favorecen histerectomía."),
                card("¿Qué longitud mínima y característica geométrica recomienda la SGO 2020 para la escisión diagnóstica en un caso de AIS?", "Una pieza única, intacta y no fragmentada con longitud mínima de 10 mm; se desaconseja fragmentarla en resecciones escalonadas tipo sombrero."),
                card("¿Por qué está contraindicada la histerectomía simple inmediata tras una biopsia por punción que reporta AIS sin cono previo?", "Porque cerca de 15 % pueden ocultar un adenocarcinoma invasor subyacente que exigiría linfadenectomía o cirugía radical en lugar de histerectomía simple."),
                card("¿En qué situación se prefiere el cono con bisturí frío sobre el asa diatérmica LEEP a pesar de su mayor sangrado?", "En adenocarcinoma in situ, sospecha de microinvasión o ZT tipo 3 profunda, pues entrega márgenes limpios sin artefacto térmico de coagulación."),
                card("¿Qué medida técnica durante un LEEP reduce la exposición del equipo de salud a partículas virales presentes en el vapor quirúrgico?", "El uso obligatorio de un sistema evacuador de humos con filtración de alta eficiencia y equipo de protección respiratoria adecuado."),
                card("Según ASCCP 2019, ¿cuál es la conducta habitual ante un margen ectocervical positivo en un cono LEEP realizado por NIC 2/3?", "No reconizar automáticamente; vigilancia con prueba de VPH-AR o co-test a los 6 meses, ya que el margen térmico cauterizado suele eliminar residuos focales."),
                card("¿Qué factor quirúrgico del cono cervical se asocia más estrechamente con el riesgo de parto pretérmino en embarazos posteriores?", "La profundidad o longitud del espécimen escindido (particularmente >10–15 mm), el volumen total retirado y la realización de conos repetidos."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 29 años presenta biopsia cervical de NIC 1 tras haber tenido citología LIEBG y VPH positivo distinto de 16 y 18. La colposcopía mostró ZT tipo 1 y ausencia de datos mayores. ¿Cuál es el manejo recomendado?",
                    [
                        ("Cono LEEP ambulatorio para evitar progresión a carcinoma invasor", False, "Sobretratamiento: la NIC 1 de bajo riesgo regresiona espontáneamente en 60–80 % de los casos."),
                        ("Crioterapia inmediata en consultorio porque la zona es tipo 1", False, "Incluso con criterios para ablación, no se trata una NIC 1 recién diagnosticada de bajo riesgo."),
                        ("Observación conservadora con prueba de VPH-AR o co-test en doce meses", True, "Exacto: el riesgo de progresión inmediata es mínimo y el seguimiento a un año permite confirmar depuración sin morbilidad cervical."),
                        ("Histerectomía total extrafascial si ya tiene dos hijos", False, "Indicación totalmente desproporcionada e injustificada para una infección viral productiva benigna."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 31 años no embarazada acude con citología de LIEAG, VPH 16 positivo y sin tamizajes previos en ocho años. El cálculo ASCCP 2019 arroja riesgo inmediato de NIC 3+ superior a 60 %. ¿Cuál conducta se prefiere?",
                    [
                        ("Repetir únicamente citología en doce meses para verificar persistencia", False, "Con un riesgo inmediato tan elevado diferir un año es inseguro y retrasa un diagnóstico potencialmente invasor."),
                        ("Tratamiento escisional expedito («ver y tratar») sin requerir biopsia previa obligatoria tras valorar el cuello", True, "Correcto: en >=25 años no embarazadas con riesgo inmediato >=60 % la ASCCP 2019 prefiere el tratamiento escisional expedito si no hay sospecha visual de cáncer franco."),
                        ("Aplicar crioterapia a ciegas sin visualizar la unión escamocolumnar", False, "La ablación está prohibida sin histología confirmada y sin excluir invasión ni enfermedad endocervical."),
                        ("Realizar únicamente colposcopía anual durante cinco años", False, "Solo en NIC 2 seleccionada en <25 años o embarazo se considera observación; aquí procede escisión oportuna."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de las siguientes pacientes con lesión escamosa de alto grado es la ÚNICA candidata aceptable a un método ablativo como crioterapia o vaporización láser?",
                    [
                        ("Paciente de 34 años con biopsia de adenocarcinoma in situ focal en el radio de las 12", False, "El AIS contraindica de forma absoluta cualquier terapia ablativa por lesiones en salto y riesgo de invasión."),
                        ("Paciente de 40 años con NIC 3, ZT tipo 3 y sospecha de invasión microscópica", False, "Tanto ZT tipo 3 como sospecha de invasión obligan a escisión histológica."),
                        ("Paciente de 30 años con NIC 2 concordante, ZT tipo 1 completamente visible, LEC negativo y sin sospecha de invasión", True, "Exacto: cumple todos los criterios estrictos de seguridad para ablación si se elige esa modalidad frente al LEEP."),
                        ("Paciente de 37 años con NIC 3 recurrente dos años después de un primer cono LEEP", False, "El antecedente de tratamiento escisional previo contraindica la ablación y exige nueva escisión histológica."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 38 años con dos hijos y paridad satisfecha recibe biopsia dirigida con diagnóstico de adenocarcinoma in situ (AIS). ¿Cuál es el siguiente paso obligatorio según las guías SGO/ASCCP 2020?",
                    [
                        ("Programar de inmediato una histerectomía total simple sin cono previo", False, "Peligroso: ~15 % pueden ocultar un adenocarcinoma invasor que requiere estadificación o cirugía radical, no histerectomía simple."),
                        ("Realizar cono diagnóstico en pieza única íntegra >=10 mm (preferido bisturí frío) para descartar invasión antes de la histerectomía", True, "Correcto: el cono íntegro excluye invasión oculta y evalúa márgenes; tras confirmar ausencia de invasión, se efectúa histerectomía definitiva."),
                        ("Aplicar ablación láser y vigilancia citológica cada tres años", False, "La ablación está totalmente prohibida en AIS debido a afectación glandular profunda y lesiones en salto."),
                        ("Observar sin tratamiento durante veinticuatro meses por deseo de evitar cirugía", False, "El AIS tiene alto riesgo de progresión y de cáncer oculto; no se maneja con observación sin escisión previa."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 32 años con paridad satisfecha se somete a LEEP por NIC 3 con ZT tipo 2; el reporte histológico descarta invasión y señala margen ectocervical focalmente positivo con margen endocervical y LEC negativos. ¿Cuál es la conducta recomendada?",
                    [
                        ("Prueba de curación con VPH-AR o co-test a los seis meses sin reconizar de inmediato", True, "Exacto: según ASCCP 2019 el margen ectocervical positivo no obliga a reconización ni histerectomía inmediata, pues la vigilancia molecular a 6 meses detecta eficazmente enfermedad persistente."),
                        ("Histerectomía radical inmediata por falla terapéutica demostrada", False, "Desproporcionado e injustificado para una lesión intraepitelial sin invasión."),
                        ("Alta directa a tamizaje de rutina cada cinco años porque el LEC fue negativo", False, "Toda paciente tratada por NIC 2/3 mantiene alto riesgo y jamás regresa de inmediato a cada cinco años."),
                        ("Radioterapia intracavitaria pélvica profiláctica complementaria", False, "La radioterapia no tiene indicación en patología intraepitelial cervical."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es la causa más frecuente de sangrado vaginal inesperado que ocurre a los diez días de haberse realizado un cono cervical con asa diatérmica?",
                    [
                        ("Rotura uterina espontánea secundaria al vasoconstrictor local", False, "El vasoconstrictor tiene efecto fugaz de minutos y no ocasiona rotura uterina."),
                        ("Desprendimiento normal de la escara hemostática superficial con eventual infección leve", True, "Correcto: la hemorragia secundaria típica surge entre los días 7 y 14 al caerse la escara de cicatrización; amerita revisión y hemostasia focal."),
                        ("Embolia aérea masiva retrasada provocada por el humo quirúrgico", False, "El humo electroquirúrgico representa un riesgo ocupacional respiratorio, no de embolia vascular tardía."),
                        ("Perforación vesical diferida causada por la solución de Monsel", False, "La solución de Monsel es un hemostático tópico superficial que no perfora la vejiga."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 29 años que desea preservar fertilidad tiene biopsia de AIS; se le realiza un cono con bisturí frío de 12 mm en pieza única con márgenes endocervical y estromal negativos y LEC residual negativo. ¿Qué condición es indispensable para ofrecer vigilancia conservadora?",
                    [
                        ("Suspender todo seguimiento hasta que complete su primer embarazo", False, "Imprudente: existe riesgo residual de hasta ~10 % por lesiones en salto multifocales."),
                        ("Realizar únicamente prueba de Papanicolaou convencional cada tres años", False, "La citología aislada cada tres años es insuficiente para detectar recurrencia glandular endocervical."),
                        ("Adherencia estricta a vigilancia con co-test y legrado endocervical cada seis meses por tres años y luego anual, aconsejando histerectomía al completar paridad", True, "Correcto: es el protocolo estricto SGO/ASCCP 2020 para manejo fértil tras cono íntegro con márgenes negativos."),
                        ("Completar una segunda conización automática a las cuatro semanas", False, "Con pieza única >=10 mm y márgenes negativos no se indica reconización inmediata."),
                    ],
                ),
                preg(
                    8,
                    "Durante la consejería reproductiva previa a un cono cervical por NIC 3 en una nuligesta de 28 años, ¿qué afirmación sobre el riesgo obstétrico futuro es más exacta?",
                    [
                        ("El riesgo de parto pretérmino aumenta en proporción directa a la profundidad de resección (>10–15 mm) y a los conos repetidos", True, "Exacto: resecar únicamente el tejido requerido minimiza la pérdida de integridad estromal cervical y el riesgo de pretérmino."),
                        ("El LEEP elimina por completo cualquier riesgo de parto pretérmino sin importar la profundidad extirpada", False, "LEEP profundos o repetidos también incrementan significativamente el riesgo de parto pretérmino y rotura de membranas."),
                        ("El cono cervical impide por completo el embarazo y exige fertilización in vitro obligada", False, "La gran mayoría conserva fertilidad espontánea; solo una estenosis severa dificultaría el paso espermático."),
                        ("El parto vaginal queda prohibido de por vida tras cualquier cono LEEP", False, "Un cono previo no contraindica el parto vaginal ni indica cesárea electiva."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Del riesgo ASCCP 2019 a la elección entre LEEP y cono frío",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente de 36 años, G2P2 con paridad satisfecha y oclusión tubárica bilateral previa. Acude con resultado de biopsia dirigida que informa adenocarcinoma in situ (AIS) endocervical sin invasión aparente. ¿Cuál es la decisión quirúrgica correcta?",
                        "opciones": [
                            {"t": "Programar histerectomía total extrafascial directa la próxima semana para ahorrar un procedimiento", "ok": False, "ir": "n2", "fb": "Error oncológico grave: cerca de 15 % de las biopsias de AIS coexisten con adenocarcinoma invasor oculto que cambiaría la cirugía a radical."},
                            {"t": "Realizar cono diagnóstico en pieza única íntegra >=10 mm (preferido con bisturí frío) antes de decidir el tratamiento definitivo", "ok": True, "ir": "n2", "fb": "Decisión precisa acorde con SGO 2020: obtienes márgenes limpios sin artefacto térmico y descartas invasión oculta antes de la histerectomía."},
                            {"t": "Practicar vaporización láser ambulatoria y citar en doce meses con citología sola", "ok": False, "ir": "n2", "fb": "Totalmente contraindicado: las lesiones en salto glandulares no se resuelven con ablación ni permiten estudiar márgenes."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano preparas el campo estéril para el cono frío. ¿Qué práctica quirúrgica evita comprometer la lectura anatomopatológica del espécimen?",
                        "opciones": [
                            {"t": "Extraer el tejido en una sola pieza íntegra orientada con sutura a las 12 horas, usando suturas hemostáticas laterales sin fulgurar el margen", "ok": True, "ir": "n3", "fb": "Excelente técnica: garantizas orientación espacial, pieza no fragmentada y márgenes óptimamente legibles para el patólogo."},
                            {"t": "Realizar dos resecciones escalonadas tipo sombrero para facilitar la extracción", "ok": False, "ir": "n3", "fb": "Las piezas fragmentadas impiden evaluar con certeza si el margen endocervical profundo quedó libre o comprometido."},
                            {"t": "Cauterizar con energía monopolar alta todo el lecho de corte antes de extraer la pieza", "ok": False, "ir": "n3", "fb": "Quemar los bordes destruye la arquitectura glandular marginal y dificulta descartar invasión estromal temprana."},
                        ],
                    },
                    "n3": {
                        "texto": "La patología definitiva reporta AIS confinado al espécimen de 14 mm sin evidencia de adenocarcinoma invasor y con márgenes endocervical y estromal positivos focales. Considerando que la paciente tiene paridad satisfecha, ¿qué sigue?",
                        "opciones": [
                            {"t": "Dar de alta a tamizaje cada tres años porque ya no hay invasión en el cono", "ok": False, "ir": "fin", "fb": "Con márgenes positivos en AIS el riesgo de enfermedad residual o invasión oculta es muy elevado y exige acción definitiva."},
                            {"t": "Mantener observación con citología anual únicamente", "ok": False, "ir": "fin", "fb": "Inaceptable con márgenes positivos y paridad satisfecha; la vigilancia ni siquiera es segura en esas condiciones."},
                            {"t": "Valorar reconización previa para excluir invasión oculta y completar histerectomía total extrafascial como estándar definitivo", "ok": True, "ir": "fin", "fb": "Dominaste el tema: priorizaste descartar invasión oculta ante márgenes positivos antes de ejecutar la histerectomía definitiva."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de LIEBG, LIEAG y AIS: umbrales ASCCP 2019, criterios de ablación, exigencia de pieza íntegra >=10 mm en AIS, LEEP frente a cono frío y manejo de márgenes.",
                    },
                },
            },
            "guias": [
                {"nombre": "SGO Evidence-Based Review — Diagnosis and Management of Adenocarcinoma in Situ", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7098444/"},
                {"nombre": "ASCCP 2019 Risk-Based Management Consensus Guidelines (Perkins et al.)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32243307/"},
                {"nombre": "WHO Guideline for Screening and Treatment of Cervical Pre-cancer Lesions (2nd ed.)", "anio": 2021, "url": "https://www.who.int/publications/i/item/9789240030824"},
                {"nombre": "ASCCP Management Guidelines Official Web Application", "anio": 2024, "url": "https://app.asccp.org"},
                {"nombre": "Modificación a la NOM-014-SSA2-1994 — Cáncer Cérvico Uterino (DOF México)", "anio": 2007, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=4916892&fecha=31/05/2007"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b5-premaligna-vulva-vagina",
            "numero": 4,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Patología premaligna de vulva y vagina",
            "subtitulo": "Terminología ISSVD 2015 (LSIL, HSIL y dVIN), diagnóstico y manejo del liquen escleroso (ACOG PB 224), biopsia vulvar en sacabocado y terapias de VIN (ACOG CO 675), neoplasia intraepitelial vaginal (VaIN) y diagnóstico diferencial de úlceras vulvares",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Vías duales de VIN según ISSVD 2015, manejo con clobetasol del liquen escleroso, localización y terapia de VaIN en tercio superior vaginal y tabla diferencial de úlceras vulvares",
            "preguntaInicial": "Atiendes a una mujer de 68 años con prurito vulvar intenso de cinco años, placas blancas atróficas nacaradas con fusión de labios menores y una úlcera hiperqueratósica persistente en el labio mayor derecho que no mejoró con cremas antimicóticas: ¿qué diagnóstico de base sospechas, por qué debes biopsiar de inmediato y qué diferencia terapéutica crucial existe entre HSIL vulvar y dVIN?",
            "resumen": {
                "intro": "La patología del tracto genital inferior no termina en el cuello uterino: la vulva y la vagina comparten susceptibilidad al efecto de campo del VPH y además albergan dermatosis crónicas no virales de alto riesgo oncogénico. Debido a que muchas mujeres son tratadas empíricamente durante meses por candidiasis refractaria antes de recibir una exploración sistemática y biopsia, el residente de segundo año debe reconocer precozmente las lesiones premalignas vulvares, vaginales y las úlceras de alto riesgo.",
                "secciones": [
                    {
                        "titulo": "Terminología ISSVD 2015 y etiopatogenia dual de la neoplasia vulvar",
                        "rotulos": [
                            "Clasificación ISSVD 2015 en tres categorías",
                            "Vía dependiente de VPH: LSIL y HSIL vulvar",
                            "Vía independiente de VPH: dVIN y TP53",
                            "Enfermedad multicéntrica del tracto inferior",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b5-svg-vin-vain-liquen",
                            "Mapa conceptual de la clasificación ISSVD 2015 para VIN, el manejo estándar del liquen escleroso con clobetasol, la neoplasia intraepitelial vaginal y el diferencial de úlceras vulvares.",
                        ),
                        "puntos": [
                            "La Sociedad Internacional para el Estudio de la Enfermedad Vulvovaginal (ISSVD 2015) sustituyó los términos antiguos VIN 1, 2 y 3 por tres categorías alineadas con la biología tumoral: lesión escamosa intraepitelial de bajo grado vulvar (LSIL), lesión escamosa intraepitelial de alto grado vulvar (HSIL, antes VIN usual) y neoplasia intraepitelial vulvar diferenciada (dVIN). Reconocer esta distinción predice tanto el potencial maligno como el tratamiento.",
                            "La LSIL vulvar corresponde a cambios virales productivos o condilomas planos usualmente por VPH 6 y 11, con potencial maligno mínimo y sin necesidad de cirugía agresiva salvo síntomas o estética. En contraste, la HSIL vulvar (subtipos basaloide, condilomatoso o mixto) se asocia a VPH de alto riesgo —predominantemente genotipo 16—, afecta a mujeres jóvenes o de mediana edad, suele ser multifocal y se potencia con tabaquismo e inmunosupresión.",
                            "La dVIN representa menos del diez por ciento de las lesiones diagnosticadas pero concentra una peligrosidad clínica desproporcionada. Es independiente de VPH, deriva de mutaciones en TP53 en el contexto de dermatosis inflamatorias crónicas —sobre todo liquen escleroso y liquen plano—, afecta a mujeres posmenopáusicas, suele ser unifocal y exhibe riesgo de progresión a carcinoma escamoso queratinizante invasor hasta cinco veces mayor y mucho más veloz que la HSIL.",
                            "La infección oncogénica por VPH afecta el epitelio anogenital como un campo continuo. Por ello, toda paciente diagnosticada con HSIL vulvar amerita evaluación minuciosa del cérvix, la vagina y la región perianal o anal según factores de riesgo, ya que la neoplasia multicéntrica sincrónica o metacrónica aparece en una proporción relevante de los casos.",
                        ],
                    },
                    {
                        "titulo": "Liquen escleroso y otras dermatosis vulvares crónicas preneoplásicas",
                        "rotulos": [
                            "Manifestaciones clínicas del liquen escleroso",
                            "Tratamiento con propionato de clobetasol 0.05 %",
                            "Liquen plano erosivo y liquen simple crónico",
                            "Errores frecuentes de manejo empírico",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-farmacodermias-sjs-dress",
                            "Enfoque dermatológico clínico para distinguir dermatosis vulvares inflamatorias, autoinmunes y erosivas del liquen escleroso antes de prescribir esteroides o tomar biopsia.",
                        ),
                        "puntos": [
                            "El liquen escleroso es una dermatosis inflamatoria crónica de probable origen autoinmune con predilección posmenopáusica (aunque también ocurre en etapa prepuberal y reproductiva). Produce prurito intenso nocturno, ardor, dispareunia y fisuras, manifestándose como placas blancas atróficas de aspecto aporcelanado o «papel cigarrillo» distribuidas en figura de ocho sobre vulva, periné y región perianal, respetando invariablemente la mucosa vaginal.",
                            "Sin tratamiento adecuado ocasiona cicatrización progresiva con pérdida irreversible de arquitectura vulvar —fusión y borramiento de labios menores, enterramiento del clítoris y estenosis del introito—, además de elevar el riesgo vital de carcinoma escamoso vulvar entre tres y cinco por ciento. Según ACOG Practice Bulletin 224, el tratamiento estándar es ungüento de propionato de clobetasol al 0.05 %: diario cuatro semanas, días alternos cuatro semanas y mantenimiento dos veces por semana a largo plazo.",
                            "El liquen plano erosivo afecta tanto la piel vulvar como la mucosa vaginal (diferencia clave frente al liquen escleroso), provocando erosiones dolorosas con borde reticulado blanco de Wickham, secreción y sinequias vaginales que pueden obliterar el canal; también conlleva riesgo maligno. El liquen simple crónico resulta del ciclo rascado-prurito secundario a irritantes o dermatitis crónica y produce piel engrosada y liquenificada sin riesgo intrínseco elevado.",
                            "El error clínico más frecuente consiste en prescribir tratamientos empíricos repetidos con antimicóticos tópicos o cremas combinadas con antibiótico sin explorar adecuadamente la vulva. Asimismo, el ungüento se prefiere siempre sobre la crema porque contiene menos conservadores irritantes; los estrógenos tópicos no sustituyen al corticoesteroide ultrapotente como terapia de fondo del liquen escleroso.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 62 años diagnosticada con liquen escleroso hace tres años presenta remisión completa del prurito usando clobetasol en ungüento dos veces por semana y pregunta si puede suspenderlo definitivamente. ¿Qué le recomiendas?",
                            "respuesta": "Recomendar mantener la terapia de sostén dos veces por semana junto con vigilancia vulvar periódica. El mantenimiento prolongado con clobetasol no solo controla síntomas sino que frena la cicatrización arquitectónica y disminuye significativamente el riesgo de desarrollar carcinoma escamoso vulvar.",
                        },
                    },
                    {
                        "titulo": "Biopsia vulvar en sacabocado y modalidades terapéuticas de VIN",
                        "rotulos": [
                            "Indicaciones absolutas de biopsia vulvar",
                            "Técnica de biopsia con sacabocado de Keyes",
                            "Opciones terapéuticas para HSIL vulvar",
                            "Escisión obligada para dVIN",
                        ],
                        "puntos": [
                            "Conforme a ACOG Committee Opinion 675, debe realizarse biopsia ante toda lesión vulvar visible sin diagnóstico clínico seguro, áreas pigmentadas, úlceras o nódulos persistentes, lesiones asimétricas o hiperqueratósicas, dermatosis que no responden al tratamiento estándar, presuntos condilomas en mujeres posmenopáusicas y cualquier foco sospechoso dentro de un liquen escleroso. No se debe confiar únicamente en el ácido acético vulvar por su baja especificidad en piel pilosa.",
                            "La biopsia con sacabocado de Keyes (de cuatro a seis milímetros) es un procedimiento ambulatorio seguro con anestesia local con lidocaína más epinefrina. Se selecciona el área más gruesa, indurada, pigmentada o el borde de una úlcera (evitando necrosis central), procurando incluir dermis papilar para que el patólogo descarte invasión; ante sospecha de liquen, se evita el sitio de excoriación superficial para conservar arquitectura histológica.",
                            "Para la HSIL vulvar sin invasión oculta existen tres enfoques aceptados: escisión local amplia (márgenes macroscópicos de medio a un centímetro), preferida cuando se sospecha microinvasión; ablación con láser de dióxido de carbono cuando la invasión ya fue excluida mediante biopsias representativas (útil en áreas multifocales o próximas al clítoris); y tratamiento médico con crema de imiquimod al cinco por ciento tres veces por semana por doce a dieciséis semanas.",
                            "En cambio, la dVIN representa una urgencia relativa de extirpación: tanto la ablación destructiva como el imiquimod están absolutamente contraindicados debido a su altísima tasa de progresión y frecuente coexistencia con carcinoma escamoso oculto. Toda dVIN requiere escisión quirúrgica completa buscando márgenes negativos de tejido sano y estudio histológico minucioso del espécimen.",
                        ],
                    },
                    {
                        "titulo": "Neoplasia intraepitelial vaginal (VaIN): clasificación y manejo",
                        "rotulos": [
                            "Epidemiología y ubicación clásica en cúpula",
                            "Evaluación colposcópica vaginal y estrógenos",
                            "Diferencia entre VaIN 1 y VaIN 2/3",
                            "Modalidades escisionales, ablativas y tópicas",
                        ],
                        "puntos": [
                            "La neoplasia intraepitelial vaginal es mucho menos frecuente que la cervical y representa menos del uno por ciento de las neoplasias intraepiteliales del tracto genital inferior. Se asocia estrechamente al VPH de alto riesgo, antecedente de NIC 2 o 3, histerectomía previa por lesión de alto grado o radioterapia pélvica. En la inmensa mayoría de casos se ubica en el tercio superior de la vagina y particularmente en los ángulos de la cúpula vaginal.",
                            "El diagnóstico suele surgir tras citología o prueba de VPH anormal después de una histerectomía, seguida de vaginoscopía con ácido acético al tres o cinco por ciento y solución de Lugol (el epitelio vaginal glucogénico sano delimita claramente las placas yodonegativas). En mujeres posmenopáusicas con atrofia marcada, un ciclo breve de estrógenos vaginales previos mejora notablemente la especificidad diagnóstica y evita biopsias falsamente sospechosas.",
                            "Siguiendo la terminología LAST, la VaIN 1 (LSIL vaginal) corresponde a infección productiva benigna con elevada tasa de regresión y se maneja con observación periódica. En contraste, la VaIN 2 y 3 (HSIL vaginal) conlleva un riesgo real de progresión hacia carcinoma escamoso vaginal invasor (estimado alrededor de cinco a doce por ciento sin tratamiento) y requiere intervención dirigida tras descartar invasión mediante biopsias.",
                            "Las opciones terapéuticas para VaIN 2/3 incluyen ablación con láser de dióxido de carbono (respetando la delgada pared hacia vejiga y recto), escisión local o vaginectomía parcial superior (preferida en recesos cicatrizales de la cúpula donde se sospecha carcinoma oculto) y agentes tópicos como crema de 5-fluorouracilo al cinco por ciento o imiquimod en enfermedad multifocal. Conviene evitar exceso de radioterapia salvo invasión probada.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico diferencial clínico y microbiológico de úlceras vulvares",
                        "rotulos": [
                            "Úlceras infecciosas de transmisión sexual",
                            "Úlceras no infecciosas inflamatorias y sistémicas",
                            "Estudio diagnóstico racional y pruebas",
                            "No perder de vista el carcinoma ulcerado",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico diferencial de las úlceras vulvares combinando dolor, induración, número de lesiones, adenopatías inguinales y pruebas microbiológicas o biopsia.",
                        ),
                        "puntos": [
                            "En el diagnóstico diferencial infeccioso, el herpes simple genital presenta múltiples vesículas y úlceras superficiales intensamente dolorosas en racimo. La sífilis primaria (Treponema pallidum) produce el chancro clásico: úlcera única, indolora, de base limpia y bordes firmes indurados con adenopatía indolora. El chancroide (Haemophilus ducreyi) causa úlceras dolorosas de base sucia necrótica y bubón inguinal fluctuante doloroso.",
                            "Otras causas infecciosas menos habituales son el linfogranuloma venéreo (Chlamydia trachomatis L1 a L3), con pápula fugaz seguida de adenopatía inguinal dolorosa y signo del surco, y la donovanosis o granuloma inguinal (Klebsiella granulomatis), caracterizada por úlceras indoloras de tejido de granulación rojo carnoso que sangra fácilmente al contacto.",
                            "Entre las causas no infecciosas figuran las úlceras aftosas agudas de Lipschütz (típicas de adolescentes sin exposición sexual previa, muy dolorosas y autolimitadas), la enfermedad de Behçet (úlceras orales y genitales recurrentes más uveítis), enfermedad de Crohn cutánea con úlceras en «corte de cuchillo», pénfigo o penfigoide mucoso, eritema fijo medicamentoso y liquen plano erosivo.",
                            "El abordaje exige historia sexual detallada, exploración oral y ocular cuando proceda, pruebas NAAT para herpes simple y sífilis (más serología treponémica y no treponémica), y descartar virus de inmunodeficiencia humana. Toda úlcera persistente más de dos semanas que no responda al tratamiento específico o presente bordes indurados requiere biopsia para descartar carcinoma escamoso vulvar ulcerado o enfermedad de Crohn.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 26 años acude con una úlcera vulvar única de diez días de evolución, totalmente indolora, de bordes limpios indurados al tacto y ganglios inguinales bilaterales no dolorosos. ¿Qué agente etiológico encabeza tu sospecha y cómo procedes?",
                            "respuesta": "Treponema pallidum (chancro sifilítico primario). Debes solicitar serología para sífilis (treponémica y no treponémica) o NAAT de exudado, tamizaje de otras infecciones incluyendo VIH y administrar penicilina G benzatínica 2.4 millones de unidades intramuscular dosis única.",
                        },
                    },
                    {
                        "titulo": "Vigilancia a largo plazo y enfermedad de Paget extramamaria vulvar",
                        "rotulos": [
                            "Esquema de seguimiento vital tras VIN",
                            "Enfermedad de Paget extramamaria vulvar",
                            "Tamizaje de neoplasias sincrónicas",
                            "Estrategia preventiva mediante vacunación",
                        ],
                        "puntos": [
                            "Tanto las pacientes tratadas por HSIL vulvar como aquellas con dVIN presentan tasas elevadas de recurrencia local —entre treinta y cincuenta por ciento— incluso tras escisiones con márgenes negativos. Por ello, las guías ACOG recomiendan vigilancia visual cuidadosa de la vulva y la región perianal a los seis y doce meses postratamiento, seguida de exploración clínica anual de por vida acompañada de educación sobre autoinspección.",
                            "La enfermedad de Paget extramamaria vulvar es un adenocarcinoma intraepitelial raro predominante en mujeres posmenopáusicas. Se manifiesta clínicamente como una placa eritematosa, aterciopelada y pruriginosa con descamación blanquecina focal que recuerda al glaseado de pastel y no responde a cremas antimicóticas ni esteroides suaves. La biopsia demuestra células grandes pálidas de Paget en la epidermis.",
                            "Tras confirmar histológicamente enfermedad de Paget vulvar resulta indispensable realizar tamizaje de adenocarcinomas invasores subyacentes o neoplasias malignas sincrónicas de colon, vejiga, uretra, mama o cuello uterino, ya que hasta un cuarto de las pacientes alberga un tumor asociado. Su tratamiento clásico es escisión quirúrgica amplia, aunque las tasas de recurrencia marginal son elevadas y el seguimiento es indefinido.",
                            "La vacunación profiláctica contra VPH antes del inicio de la vida sexual constituye una medida altamente eficaz para prevenir una proporción considerable de HSIL vulvar y VaIN 2/3, sumándose a la cesación tabáquica —factor modificable determinante en la recurrencia— y al control estrecho del liquen escleroso con clobetasol para reducir neoplasias no dependientes de VPH.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diagnóstico diferencial rápido de las principales úlceras vulvares",
                    "columnas": ["Entidad", "Dolor", "Morfología clásica", "Estudio / clave clínica"],
                    "filas": [
                        ["Sífilis primaria (chancro)", "Indolora", "Úlcera única, base limpia, borde indurado", "Serología + NAAT; adenopatía indolora"],
                        ["Herpes simple (VHS-1/2)", "Muy dolorosa", "Múltiples vesículas/úlceras en racimo", "NAAT de base vesicular; recurrencias"],
                        ["Chancroide (H. ducreyi)", "Dolorosa", "Bordes excavados, base purulenta sucia", "Bubón inguinal doloroso fluctuante"],
                        ["Úlcera de Lipschütz / Behçet", "Muy dolorosa", "Aftas profundas necróticas", "Descartar ETS; revisar boca y ojos"],
                        ["dVIN / Carcinoma escamoso", "Variable o nula", "Placa blanca, indurada o úlcera fija >2 sem", "Biopsia en sacabocado obligatoria"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar láser ablativo o crema de imiquimod para tratar una neoplasia intraepitelial vulvar diferenciada (dVIN) en lugar de escisión quirúrgica completa.",
                    "Prolongar tratamientos empíricos con antimicóticos durante meses en mujeres posmenopáusicas con prurito crónico o placas blancas sin explorar ni biopsiar.",
                    "Suspender el ungüento de mantenimiento con clobetasol al 0.05 % apenas desaparecen los síntomas del liquen escleroso, favoreciendo cicatrización y neoplasia.",
                    "Omitir la biopsia de una úlcera vulvar persistente más de dos semanas, indurada o de un presunto condiloma refractario en paciente posmenopáusica.",
                    "Diagnosticar enfermedad de Paget extramamaria vulvar y no realizar tamizaje para adenocarcinoma invasor subyacente o sincrónico de colon, vejiga o mama.",
                ],
                "perlas": [
                    "La ISSVD 2015 separa HSIL vulvar (VPH 16, multifocal, jóvenes) de dVIN (independiente de VPH, TP53, liquen escleroso, mayor y rápida progresión).",
                    "El liquen escleroso afecta vulva y periné en figura de ocho respetando siempre la vagina; su estándar es ungüento de clobetasol al 0.05 % con sostén crónico.",
                    "El liquen plano erosivo, a diferencia del liquen escleroso, sí compromete la mucosa vaginal provocando erosiones dolorosas y riesgo de sinequias.",
                    "Toda dVIN exige escisión quirúrgica completa con márgenes negativos; ablación e imiquimod se reservan únicamente para HSIL vulvar sin invasión.",
                    "La VaIN suele localizarse en el tercio superior vaginal (cúpula) tras histerectomía por LIEAG; los estrógenos previos optimizan su colposcopía posmenopáusica.",
                    "Tras tratar cualquier VIN, indica revisión visual vulvar a los 6 y 12 meses y luego de forma anual de por vida por recurrencia de 30 a 50 %.",
                ],
            },
            "guion": {
                "entrada": "Entramos al cuarto tema del bloque cinco: patología premaligna de vulva y vagina. Reconocer a tiempo la dVIN, el liquen escleroso y las úlceras de riesgo cambia por completo el pronóstico oncológico y la calidad de vida de nuestras pacientes.",
                "puentes": [
                    "Comencemos por la terminología ISSVD 2015 para distinguir con claridad las vías viral y no viral de la neoplasia intraepitelial vulvar.",
                    "Sigamos con el liquen escleroso y el liquen plano erosivo, comprendiendo por qué el clobetasol en ungüento requiere mantenimiento crónico.",
                    "Revisemos cuándo y cómo hacer una biopsia en sacabocado y por qué la dVIN jamás se trata con láser ni imiquimod.",
                    "Subamos al tercio superior vaginal para estudiar la neoplasia intraepitelial vaginal tras histerectomía y sus opciones de tratamiento.",
                    "Recorramos ahora el diagnóstico diferencial ordenado de las úlceras vulvares infecciosas y no infecciosas.",
                    "Cerremos con la vigilancia vital postratamiento y la enfermedad de Paget extramamaria como señal de búsqueda de neoplasias asociadas.",
                ],
                "cierre": "Inspecciona siempre la vulva y la vagina con la misma rigurosidad que el cérvix: biopsia toda lesión persistente, trata agresivamente la dVIN y acompaña el liquen escleroso toda la vida.",
            },
            "tarjetas": [
                card("Según la terminología ISSVD 2015, ¿qué diferencia etiopatogénica y clínica principal separa a la HSIL vulvar de la dVIN?", "HSIL depende de VPH 16, suele ser multifocal en jóvenes y progresa lento; dVIN es VPH-negativa (TP53), asociada a liquen escleroso en mayores y progresa rápido."),
                card("¿Qué área anatómica del tracto genital inferior respeta invariablemente el liquen escleroso pero SÍ suele comprometer el liquen plano erosivo?", "La mucosa vaginal; el liquen escleroso afecta piel vulvar, periné y región perianal en figura de ocho sin comprometer vagina."),
                card("¿Cuál es la formulación y el esquema estándar de mantenimiento del tratamiento de elección del liquen escleroso (ACOG PB 224)?", "Ungüento de propionato de clobetasol 0.05 % (preferido sobre crema): diario 4 sem, días alternos 4 sem y mantenimiento crónico dos veces por semana."),
                card("¿Por qué está contraindicada la crema de imiquimod y la ablación láser en el tratamiento de la dVIN?", "Porque la dVIN tiene altísima tasa de progresión y frecuente carcinoma escamoso invasor oculto; exige siempre escisión quirúrgica completa con márgenes negativos."),
                card("¿Cuáles son las tres modalidades terapéuticas aceptadas para la HSIL vulvar una vez descartada invasión oculta?", "Escisión local amplia (márgenes macroscópicos 0.5–1 cm), ablación con láser de dióxido de carbono y crema tópica de imiquimod al 5 % fuera de indicación."),
                card("¿Qué características clínicas exigen realizar una biopsia vulvar en sacabocado de Keyes (4–6 mm) incluyendo dermis papilar?", "Lesiones sin diagnóstico claro, pigmentadas, hiperqueratósicas, úlceras >2 semanas, dermatosis refractarias o aparentes verrugas en mujeres posmenopáusicas."),
                card("¿En qué sitio anatómico se localiza con mayor frecuencia la neoplasia intraepitelial vaginal (VaIN) y tras qué antecedente suele detectarse?", "En el tercio superior de la vagina (ángulos de la cúpula vaginal), típicamente en mujeres con histerectomía previa por NIC 2/3 o VPH de alto riesgo."),
                card("¿Qué intervención previa optimiza la vaginoscopía con Lugol en una paciente posmenopáusica con atrofia severa y sospecha de VaIN?", "Un ciclo breve de estrógenos locales vaginales, que madura el epitelio con glucógeno y reduce falsos positivos de áreas yodonegativas por atrofia."),
                card("¿Cómo se diferencian clínicamente el chancro sifilítico primario, el herpes genital y el chancroide?", "Sífilis: único, indoloro, indurado y base limpia. Herpes: múltiples vesículas/úlceras dolorosas en racimo. Chancroide: doloroso, base sucia purulenta y bubón doloroso."),
                card("¿Qué define a las úlceras de Lipschütz frente a la enfermedad de Behçet en el diagnóstico diferencial no infeccioso?", "Lipschütz: aftas vulvares agudas muy dolorosas y autolimitadas en adolescentes sin exposición sexual. Behçet: úlceras orales y genitales recurrentes más uveítis."),
                card("¿Qué aspecto clínico sugiere enfermedad de Paget extramamaria vulvar y qué búsqueda diagnóstica adicional es obligatoria?", "Placa eritematosa pruriginosa refractaria con descamación en glaseado de pastel; obliga a tamizaje de adenocarcinomas sincrónicos de colon, vejiga, mama o cérvix."),
                card("¿Qué frecuencia de vigilancia clínica se recomienda tras tratar cualquier neoplasia intraepitelial vulvar según ACOG CO 675?", "Inspección visual cuidadosa de vulva y región perianal a los 6 y 12 meses, seguida de vigilancia clínica anual de por vida por recurrencia de 30–50 %."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 69 años con antecedente de liquen escleroso presenta una placa blanca indurada única en el labio mayor derecho cuya biopsia en sacabocado confirma neoplasia intraepitelial vulvar diferenciada (dVIN). ¿Cuál es el tratamiento correcto?",
                    [
                        ("Aplicar crema de imiquimod al 5 % tres veces por semana por dieciséis semanas", False, "Imiquimod es útil en HSIL vulvar pero está contraindicado en dVIN por su altísimo riesgo de invasión oculta."),
                        ("Escisión quirúrgica completa buscando márgenes negativos y revisión histológica exhaustiva", True, "Exacto: la dVIN es independiente de VPH, muy agresiva y exige siempre extirpación quirúrgica íntegra para excluir carcinoma escamoso oculto."),
                        ("Reforzar únicamente el ungüento de clobetasol y citar en doce meses", False, "El esteroide controla el liquen escleroso subyacente pero jamás trata ni erradica una dVIN."),
                        ("Vaporización láser superficial para preservar estética vulvar", False, "La ablación impide analizar márgenes y riesgo invasor en una lesión de tan alto potencial maligno."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente de 58 años consulta por prurito vulvar nocturno intenso y dispareunia de tres años. Al explorar observas piel blanca atrófica apergaminada en figura de ocho sobre vulva y periné con fusión parcial de labios menores, pero mucosa vaginal completamente sana. ¿Cuál es el diagnóstico más probable y su manejo inicial tras biopsia confirmatoria?",
                    [
                        ("Candidiasis vulvovaginal crónica tratada con fluconazol semanal de por vida", False, "La atrofia blanca en ocho con fusión labial no corresponde a candidiasis; tratarla empíricamente retrasa diagnóstico."),
                        ("Liquen plano erosivo vaginal tratado con estrógenos orales exclusivamente", False, "El liquen plano erosivo típicamente compromete la mucosa vaginal con erosiones y sinequias."),
                        ("Liquen escleroso tratado con ungüento de propionato de clobetasol al 0.05 % con pauta de descenso y mantenimiento crónico", True, "Correcto: cumple el cuadro típico (respeta vagina) y ACOG PB 224 indica clobetasol ultrapotente en ungüento con sostén dos veces por semana."),
                        ("Condilomatosis acuminada tratada con podofilina tópica", False, "Los condilomas son pápulas exofíticas verrugosas, no placas atróficas porcelanizadas con pérdida arquitectónica."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes hallazgos distingue mejor una HSIL vulvar (ISSVD 2015) de una dVIN?",
                    [
                        ("Presencia de mutación en TP53 sin relación con VPH en una anciana con liquen escleroso", False, "Esa es precisamente la firma molecular y clínica de la dVIN, no de la HSIL."),
                        ("Asociación con VPH 16, afectación multifocal en mujeres más jóvenes y opción de escisión, láser o imiquimod", True, "Exacto: la HSIL vulvar es dependiente de VPH, suele ser multicéntrica y admite modalidades conservadoras una vez excluida invasión."),
                        ("Potencial maligno absolutamente nulo que nunca amerita tratamiento", False, "Eso corresponde a la LSIL o condilomas simples, no a HSIL vulvar (riesgo de progresión 9–16 % sin tratamiento)."),
                        ("Restricción exclusiva al tercio superior de la vagina tras histerectomía", False, "Esa descripción corresponde a la neoplasia intraepitelial vaginal (VaIN)."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 61 años con histerectomía total hace seis años por NIC 3 acude con prueba de VPH-AR positiva y citología de cúpula vaginal con LIEAG. ¿Dónde esperas encontrar con mayor probabilidad una lesión VaIN y qué ayuda antes de la vaginoscopía?",
                    [
                        ("En el introito vulvar posterior; conviene aplicar ácido tricloroacético previo", False, "La VaIN se concentra en el tercio superior vaginal, y el ácido tricloroacético es destructivo, no diagnóstico."),
                        ("En el tercio superior y ángulos de la cúpula vaginal; un ciclo breve de estrógenos locales previos mejora la evaluación con Lugol", True, "Correcto: los ángulos de cúpula tras histerectomía por NIC 3 son el sitio clásico y la estrogenización corrige la atrofia posmenopáusica."),
                        ("En el borde uretral distal; basta realizar Papanicolaou de orina", False, "No es el sitio típico ni existe prueba citológica urinaria para VaIN."),
                        ("No puede haber neoplasia vaginal tras histerectomía total, por lo que es un falso positivo seguro", False, "La ausencia de cérvix no protege la cúpula vaginal; las mujeres histerectomizadas por NIC 2/3 mantienen riesgo elevado."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 24 años acude por tres úlceras vulvares sumamente dolorosas de cinco días de evolución con base necrótica sucia, bordes blandos excavados y una adenopatía inguinal unilateral dolorosa y fluctuante. ¿Cuál es el diagnóstico infeccioso más probable?",
                    [
                        ("Sífilis primaria (Treponema pallidum)", False, "El chancro sifilítico típico es único, indoloro, de bordes indurados y base limpia con adenopatía indolora."),
                        ("Chancroide (Haemophilus ducreyi)", True, "Exacto: úlcera dolorosa de base sucia purulenta con bordes excavados y bubón inguinal doloroso fluctuante es la presentación clásica del chancroide."),
                        ("Granuloma inguinal o donovanosis (Klebsiella granulomatis)", False, "La donovanosis cursa típicamente con úlceras indoloras rojo carnoso que sangran con facilidad sin bubón agudo."),
                        ("Liquen escleroso atrófico no complicado", False, "No provoca úlceras purulentas agudas ni bubones inguinales fluctuantes."),
                    ],
                ),
                preg(
                    6,
                    "Una adolescente de 15 años virgen acude febril con malestar general y aparición súbita de dos úlceras vulvares profundas intensamente dolorosas con fibrina amarillenta. Descartas infecciones de transmisión sexual. ¿Cuál es el diagnóstico más probable?",
                    [
                        ("Úlcera aftosa aguda de Lipschütz", True, "Correcto: es una causa no infecciosa característica de adolescentes sin exposición sexual previa, usualmente asociada a síndromes virales sistémicos y autolimitada."),
                        ("Carcinoma escamoso vulvar queratinizante invasor", False, "Excepcional en adolescentes y de evolución indolente crónica, no febril súbita."),
                        ("Enfermedad de Paget extramamaria vulvar", False, "Afecta casi exclusivamente a posmenopáusicas como placa eccematosa crónica pruriginosa."),
                        ("Chancro sifilítico primario congénito tardío", False, "Incompatible con cuadro febril agudo muy doloroso sin exposición sexual."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es el hallazgo clave en una mujer posmenopáusica con eccema vulvar pruriginoso persistente que hace sospechar enfermedad de Paget extramamaria y obliga a realizar estudios de extensión adicionales?",
                    [
                        ("Placa eritematosa aterciopelada con descamación en «glaseado de pastel» refractaria a esteroides; requiere descartar adenocarcinoma invasor subyacente o sincrónico de colon, vejiga o mama", True, "Exacto: ~20–25 % de los casos se asocian con un carcinoma invasor local o en otros órganos pélvicos/extrapélvicos."),
                        ("Respuesta curativa definitiva a siete días de clotrimazol tópico en crema", False, "La falta de respuesta a antimicóticos y esteroides suaves es justamente la señal de alarma."),
                        ("Ausencia absoluta de células atípicas en la biopsia con sacabocado", False, "La histología demuestra las clásicas células grandes pálidas de Paget en la epidermis."),
                        ("Lesiones ampollosas únicamente en mucosas orales sin lesión vulvar", False, "La enfermedad de Paget vulvar se presenta como placa cutánea vulvar crónica, no solo oral."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 42 años recibió tratamiento con láser de dióxido de carbono por HSIL vulvar multifocal tras descartar invasión. ¿Cuál es la frecuencia correcta de seguimiento recomendada por ACOG Committee Opinion 675?",
                    [
                        ("Alta definitiva a los treinta días cuando cicatrice la piel", False, "La tasa de recurrencia oscila entre 30 y 50 %, prohibiendo el alta temprana."),
                        ("Inspección visual cuidadosa de vulva a los 6 y 12 meses, y posteriormente de forma anual de por vida", True, "Correcto: el riesgo vital de recurrencia y neoplasia multicéntrica exige vigilancia clínica continua y autoinspección."),
                        ("Únicamente una citología cervical cada cinco años sin volver a revisar la vulva", False, "La citología cervical no vigila recidivas en piel vulvar."),
                        ("Tomografía pélvica contrastada cada seis meses por diez años", False, "Los estudios de imagen no están indicados en seguimiento rutinario de lesiones intraepiteliales vulvares."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Lesión vulvar refractaria en paciente con liquen escleroso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 67 años con prurito vulvar intenso tratado por dos años con cremas antimicóticas. Al explorar ves piel blanca porcelana atrófica en figura de ocho, fusión parcial de labios menores, vagina sana y una placa blanca gruesa ulcerada de 1.5 cm en labio mayor derecho. ¿Cuál es tu paso inmediato?",
                        "opciones": [
                            {"t": "Prescribir fluconazol oral por tres meses y revisar si se cierra la úlcera", "ok": False, "ir": "n2", "fb": "Error grave: demoras peligrosamente el diagnóstico de dVIN o carcinoma escamoso vulvar en una placa ulcerada refractaria."},
                            {"t": "Aplicar clobetasol sin biopsiar primero y citar en un año", "ok": False, "ir": "n2", "fb": "Nunca debe ocultarse una lesión indurada o ulcerada sospechosa bajo esteroides sin obtener antes confirmación histológica."},
                            {"t": "Realizar biopsia en sacabocado de Keyes (4–6 mm) de la placa ulcerada y del borde incluyendo dermis papilar, además de documentar el liquen escleroso", "ok": True, "ir": "n2", "fb": "Decisión impecable: aseguras diagnóstico histológico profundo para descartar dVIN o carcinoma invasor oculto."},
                        ],
                    },
                    "n2": {
                        "texto": "La patología reporta liquen escleroso de fondo y un foco de dVIN en la placa hiperqueratósica sin invasión franca en el fragmento analizado. ¿Qué tratamiento defines para la dVIN?",
                        "opciones": [
                            {"t": "Escisión quirúrgica local amplia completa buscando márgenes negativos para descartar carcinoma invasor oculto", "ok": True, "ir": "n3", "fb": "Exacto: ante dVIN la única conducta segura es escisión completa, jamás ablación ni inmunomoduladores tópicos."},
                            {"t": "Iniciar imiquimod crema al 5 % tres veces por semana por dieciséis semanas", "ok": False, "ir": "n3", "fb": "Contraindicado en dVIN por su agresividad y frecuente carcinoma escamoso coexistente."},
                            {"t": "Vaporizar la zona con láser CO2 sin analizar márgenes", "ok": False, "ir": "n3", "fb": "Destruir la lesión sin estudio histológico marginal expone a dejar un carcinoma invasor sin tratar."},
                        ],
                    },
                    "n3": {
                        "texto": "Una vez cicatrizada la escisión con márgenes negativos para dVIN y sin invasión, ¿cuál es el plan crónico para el liquen escleroso y la vigilancia oncológica?",
                        "opciones": [
                            {"t": "Suspender toda medicación y dar de alta definitiva a primer nivel", "ok": False, "ir": "fin", "fb": "Riesgo muy elevado de recidiva de dVIN, carcinoma invasor y progresión cicatrizal del liquen escleroso."},
                            {"t": "Aplicar estrógenos vaginales diarios únicamente y revisar solo si vuelve el prurito", "ok": False, "ir": "fin", "fb": "Los estrógenos no tratan el liquen escleroso ni sustituyen la vigilancia visual reglada."},
                            {"t": "Mantener ungüento de clobetasol 0.05 % (pauta de descenso y sostén 2 veces/sem) más inspección vulvar a los 6 y 12 meses y anual de por vida", "ok": True, "ir": "fin", "fb": "Dominaste el tema: controlas la dermatosis de base reduciendo riesgo neoplásico y aseguras vigilancia vital oportuna."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de patología premaligna de vulva y vagina: clasificación ISSVD 2015 (HSIL frente a dVIN), liquen escleroso con clobetasol, VaIN en cúpula y diagnóstico diferencial de úlceras.",
                    },
                },
            },
            "guias": [
                {"nombre": "ISSVD 2015 Terminology of Vulvar Squamous Intraepithelial Lesions (PMID: 26704327)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26704327/"},
                {"nombre": "ACOG Practice Bulletin No. 224 — Diagnosis and Management of Vulvar Skin Disorders", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32590724/"},
                {"nombre": "ACOG Committee Opinion No. 675 — Management of Vulvar Intraepithelial Neoplasia", "anio": 2016, "url": "https://journals.lww.com/greenjournal/Abstract/2016/10000/ACOG_Committee_Opinion_No__675__Management_of.39.aspx"},
                {"nombre": "ISSVD — Official Terminology and Clinical Guidelines Archive", "anio": 2024, "url": "https://www.issvd.org"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b5-seguimiento-postratamiento-embarazo",
            "numero": 5,
            "anio": "R2",
            "bloque": 5,
            "titulo": "Seguimiento postratamiento y manejo en el embarazo",
            "subtitulo": "Vigilancia a 25 años tras tratamiento de NIC 2/3 y AIS, tamizaje y cambios fisiológicos cervicales en gestación, seguridad colposcópica (biopsia sí, LEC y cono no), conducta por grado, reevaluación posparto, lactancia y consejería reproductiva post-cono",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Línea de tiempo postratamiento de 25 años, cambios gravídicos cervicales (deciduosis y Arias-Stella), prohibición del LEC y cono en gestación y calendario posparto y lactancia",
            "preguntaInicial": "Atiendes a una gestante de 16 semanas con citología de LIEAG y VPH 16 positivo cuya biopsia dirigida confirma NIC 2–3 sin sospecha de invasión: ¿por qué no realizas legrado endocervical ni cono LEEP durante el embarazo, con qué periodicidad la vigilas, qué vía de parto recomiendas y cuándo aplicas la vacuna contra VPH pendiente?",
            "resumen": {
                "intro": "El cuidado de la patología cervical no termina cuando cicatriza el cono ni se detiene al confirmarse una prueba de embarazo positiva. Las pacientes tratadas por lesiones de alto grado conservan un riesgo elevado de recurrencia y cáncer invasor durante décadas, exigiendo disciplina de seguimiento a largo plazo. Por otra parte, el embarazo introduce cambios hormonales que simulan displasia y obliga a proteger tanto la salud oncológica materna como la integridad obstétrica fetal evitando intervenciones innecesarias.",
                "secciones": [
                    {
                        "titulo": "Seguimiento postratamiento de LIEAG y AIS: vigilancia mínima de 25 años",
                        "rotulos": [
                            "Prueba de curación molecular a los seis meses",
                            "Escalonamiento anual y luego cada tres años",
                            "Vigilancia tras histerectomía o pasando los 65 años",
                            "Protocolo diferenciado tras AIS conservador",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b5-svg-seguimiento-gestacion",
                            "Síntesis visual del calendario de vigilancia postratamiento a 25 años, cambios gravídicos fisiológicos, límites de seguridad en colposcopía gestacional y manejo posparto.",
                        ),
                        "puntos": [
                            "Después del tratamiento escisional o ablativo de una NIC 2 o NIC 3, el riesgo absoluto de recurrencia o cáncer invasor permanece tres a cinco veces por encima de la población general, con mayor concentración en los primeros dos años pero persistencia demostrada durante décadas. Por ello, las guías ASCCP 2019 sustituyeron las citologías aisladas por una prueba de curación molecular con VPH-AR o co-test a los seis meses.",
                            "Una prueba de VPH o co-test negativa a los seis meses posee un valor predictivo negativo cercano al noventa y ocho por ciento. Si resulta negativa, se repite anualmente durante tres años consecutivos; completando esos tres controles anuales negativos, la paciente pasa a vigilancia cada tres años durante al menos veinticinco años a partir del tratamiento inicial, sin regresar nunca al intervalo de cinco años.",
                            "Esta vigilancia mínima de veinticinco años se mantiene incluso si la paciente supera los sesenta y cinco años de edad o si posteriormente se somete a histerectomía total —en cuyo caso se realiza muestreo periódico de la cúpula vaginal—. Por el contrario, si en cualquier punto del seguimiento la prueba de VPH o la citología resultan positivas, corresponde referencia inmediata a colposcopía (y legrado endocervical según zona de transformación).",
                            "En mujeres tratadas de forma conservadora por adenocarcinoma in situ con cono íntegro y márgenes negativos, el riesgo glandular residual obliga a una vigilancia más estrecha: co-test combinado con legrado endocervical cada seis meses durante los primeros tres años y posteriormente de forma anual hasta completar la paridad y realizar la histerectomía recomendada. El seguimiento incompleto es la principal causa de cáncer recurrente.",
                        ],
                    },
                    {
                        "titulo": "Tamizaje prenatal y cambios fisiológicos cervicales durante el embarazo",
                        "rotulos": [
                            "Tamizaje obstétrico cuando corresponde por edad",
                            "Eversión fisiológica e hiperemia cervical",
                            "Deciduosis cervical simuladora de tumor",
                            "Reacción de Arias-Stella en anatomía patológica",
                        ],
                        "puntos": [
                            "El control prenatal constituye una oportunidad invaluable para captar a mujeres sin tamizaje reciente. Las indicaciones e intervalos basados en edad y pruebas previas aplican igual durante el embarazo: si la paciente requiere citología o prueba de VPH por calendario vencido, debe realizarse en la primera visita prenatal usando espátula y cepillo suave, sin omitirla por el estado gravídico salvo placenta previa o sangrado activo.",
                            "Bajo el influjo de niveles crecientes de estrógenos y progesterona, el cérvix gestante aumenta drásticamente su volumen, vascularización y edema estromal. El epitelio cilíndrico sufre eversión fisiológica formando un ectropión prominente que curiosamente expone con facilidad la unión escamocolumnar, acompañado de moco cervical espeso y abundante que exige aspiración o limpieza delicada con solución salina.",
                            "La deciduosis cervical es un cambio estromal benigno caracterizado por nódulos elevados rosados, amarillentos o violáceos sumamente vascularizados que pueden simular pólipos, displasia severa o incluso carcinoma exofítico. Al aplicar ácido acético, el epitelio gestacional tiende a reaccionar de forma más rápida e intensa produciendo falsos positivos colposcópicos si el explorador carece de experiencia obstétrica.",
                            "En el plano microscópico, el patólogo debe ser avisado obligatoriamente del estado de embarazo porque puede aparecer la reacción de Arias-Stella: glándulas endocervicales con núcleos agrandados, hipercromáticos y atípicos de naturaleza enteramente hormonal benigna. Omitir el antecedente gravídico en la solicitud de patología ha conducido históricamente a diagnósticos erróneos de adenocarcinoma cervical in situ o invasor.",
                        ],
                    },
                    {
                        "titulo": "Colposcopía en la embarazada: seguridad, biopsia y prohibición del LEC",
                        "rotulos": [
                            "Seguridad del ácido acético y cautela con Lugol",
                            "Biopsia cervical dirigida en sospecha alta",
                            "Contraindicación absoluta de LEC y cono para NIC",
                            "Única excepción para escisión diagnóstica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Priorización de la seguridad materno-fetal en la paciente obstétrica: evaluación colposcópica cuidadosa preservando el embarazo y reservando procedimientos invasivos solo ante sospecha de invasión.",
                        ),
                        "puntos": [
                            "La colposcopía resulta completamente segura en cualquier trimestre de la gestación. El ácido acético al tres o cinco por ciento no atraviesa la placenta ni daña al feto. Aunque una aplicación aislada de Lugol no tiene teratogenicidad demostrada, muchos colposcopistas prefieren evitarla en el embarazo debido a la sobreexposición de glucógeno que reduce su especificidad y a la mayor reactividad mucosa.",
                            "Cuando existe sospecha colposcópica de NIC 3 o cáncer invasor, la biopsia cervical dirigida es segura y no incrementa significativamente el riesgo de aborto ni parto pretérmino si se efectúa con pinza afilada tomando un fragmento focal. Dado el aumento masivo del flujo sanguíneo pélvico, conviene preparar con antelación gasa, presión firme y solución de Monsel o nitrato de plata; si sangra persistentemente se controla con punto hemostático fino reabsorbible.",
                            "Por el contrario, el legrado endocervical, el cepillado vigoroso del canal interno, las terapias ablativas y los procedimientos escisionales terapéuticos para lesiones intraepiteliales (LEEP o cono frío) están estrictamente contraindicados durante todo el embarazo. Ocasionan riesgo sustancial de hemorragia obstétrica grave, infección ascendente, rotura prematura de membranas, aborto espontáneo y parto pretérmino severo.",
                            "La única excepción que justifica una escisión diagnóstica durante la gestación es la evidencia firme —por colposcopía, biopsia o citología— de probable carcinoma cervical invasor en la cual confirmar profundidad de invasión modifica radicalmente la conducta oncológica y obstétrica. De requerirse, se programa preferentemente entre las catorce y veinte semanas en quirófano junto con un equipo multidisciplinario materno-fetal y oncológico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el control colposcópico de una gestante de 15 semanas con citología de LIEAG, la biopsia dirigida muestra NIC 3 sin invasión y la unión escamocolumnar se introduce parcialmente al canal. Un compañero sugiere hacer LEC o LEEP para asegurar que no quede nada oculto. ¿Qué contestas?",
                            "respuesta": "Rechazas ambas intervenciones. En ausencia de sospecha fundada de carcinoma invasor, tanto el LEC como la escisión están contraindicados en el embarazo por riesgo de hemorragia, rotura de membranas y pérdida gestacional; se vigila de forma segura hasta el posparto.",
                        },
                    },
                    {
                        "titulo": "Manejo diferenciado por grado de lesión durante la gestación",
                        "rotulos": [
                            "Conducta diferida ante ASC-US y LIEBG",
                            "Colposcopía inmediata ante ASC-H, LIEAG y AGC",
                            "Seguimiento trimestral de NIC 2/3 confirmada",
                            "Seguridad del parto vaginal en lesiones intraepiteliales",
                        ],
                        "puntos": [
                            "Según las guías ASCCP 2019, en embarazadas con resultados citológicos de bajo riesgo como ASC-US o LIEBG (con o sin VPH-AR positivo), resulta seguro diferir la colposcopía hasta por lo menos seis semanas después del parto. Esta estrategia evita biopsias innecesarias y ansiedad materna sin comprometer el pronóstico oncológico, dado que el riesgo de cáncer invasor oculto en este subgrupo es sumamente bajo.",
                            "Por el contrario, cuando la citología reporta ASC-H, LIEAG, células glandulares atípicas o cualquier dato sospechoso de invasión, se indica colposcopía inmediata durante el embarazo (idealmente realizada por un especialista experimentado). No obstante, la biopsia se reserva únicamente para los sitios que muestren criterios colposcópicos de NIC 3 o sospecha de invasión; las apariencias menores se pueden vigilar sin biopsiar.",
                            "Una vez confirmada histológicamente NIC 2 o NIC 3 sin invasión, el tratamiento definitivo se difiere siempre hasta después del nacimiento. La paciente se vigila con colposcopía y citología (opcional) en intervalos de doce a veinticuatro semanas —en la práctica habitual una valoración por trimestre— repitiendo biopsia únicamente si la apariencia empeora de forma clara o surgen signos de invasión estromal.",
                            "Un concepto tranquilizador esencial para la paciente es que ninguna lesión intraepitelial cervical (LIEBG, LIEAG ni incluso adenocarcinoma in situ con invasión descartada) constituye indicación de operación cesárea. El parto vaginal es completamente seguro, no acelera la progresión tumoral y no se asocia a transmisión neonatal grave comparable a una infección herpética activa; la vía de nacimiento se decide exclusivamente por criterios obstétricos.",
                        ],
                    },
                    {
                        "titulo": "Reevaluación posparto, lactancia materna y vacunación contra VPH",
                        "rotulos": [
                            "Ventana ideal de reevaluación posparto",
                            "Alta tasa de regresión tras el parto",
                            "Seguridad de la vacuna VPH en lactancia",
                            "Exposición inadvertida durante el embarazo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Continuidad preventiva en el puerperio: vacunación segura contra VPH durante la lactancia, planificación familiar y reevaluación colposcópica programada para evitar pérdidas en el seguimiento.",
                        ),
                        "puntos": [
                            "La reevaluación definitiva con colposcopía, citología y prueba de VPH según riesgo no debe efectuarse antes de las cuatro semanas posparto; la ventana óptima se sitúa entre las seis y doce semanas tras el nacimiento. Este periodo permite la involución de la deciduosis, el cierre de pequeños desgarros y la regresión del edema vascular gravídico, devolviendo alta especificidad tanto al colposcopio como a la citología.",
                            "La literatura documenta tasas sustanciales de regresión espontánea posparto en lesiones NIC 2 y NIC 3 diagnosticadas en el embarazo —frecuentemente entre treinta y sesenta por ciento en diversas cohortes—, posiblemente relacionadas con remodelación epitelial y activación inmunológica puerperal. Por ello, nunca debe indicarse un cono automático posparto sin repetir primero la colposcopía y eventual biopsia confirmatoria.",
                            "La vacuna profiláctica contra VPH no se recomienda de forma rutinaria durante el embarazo por principio de precaución ante datos controlados limitados en ensayos clínicos. Sin embargo, sí es plenamente segura e indicada durante la lactancia materna en mujeres elegibles hasta los veintiséis años (o mayores tras decisión compartida), sin necesidad de suspender ni extraer leche materna después de la inyección.",
                            "Si una paciente descubre que estaba embarazada después de haber recibido inadvertidamente una o dos dosis de vacuna contra VPH, debe tranquilizarse de inmediato: los registros internacionales de farmacovigilancia no muestran incremento de malformaciones ni pérdidas gestacionales. Basta suspender temporalmente las dosis restantes hasta completar el parto y reanudarlas durante el puerperio sin necesidad alguna de interrumpir la gestación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 22 años recibió la primera dosis de vacuna contra VPH dos semanas antes de confirmar un embarazo no planeado de seis semanas y teme daño fetal grave. ¿Cuál es la orientación correcta?",
                            "respuesta": "Tranquilizarla con evidencia: la vacunación inadvertida en embarazo no incrementa malformaciones ni abortos y jamás indica interrupción gestacional. Simplemente se posponen las dosis pendientes hasta el posparto o la lactancia, etapa en que es totalmente segura.",
                        },
                    },
                    {
                        "titulo": "Consejería reproductiva post-cono y prevención del parto pretérmino",
                        "rotulos": [
                            "Intervalo de espera y anticoncepción poscono",
                            "Cervicometría seriada en gestación futura",
                            "Estrategias ante pérdida en el seguimiento",
                            "Cierre del ciclo de prevención integral",
                        ],
                        "puntos": [
                            "Tras un cono LEEP o frío se aconseja esperar al menos cuatro semanas para cicatrización epitelial completa y posponer el intento de embarazo idealmente tres a seis meses para reducir inflamación cicatrizal y confirmar recuperación anatómica (sin olvidar anticoncepción segura si la paciente no desea gestación). Conviene explicar que la fertilidad espontánea suele mantenerse intacta y que la mayoría logra embarazos a término.",
                            "En mujeres que conciben después de un procedimiento escisional cervical profundo (mayor a diez o quince milímetros) o tras múltiples conos, el obstetra debe clasificar la gestación con mayor riesgo de parto pretérmino espontáneo. La intervención recomendada es la vigilancia mediante cervicometría transvaginal seriada durante el segundo trimestre (entre las dieciséis y veinticuatro semanas); no se realiza cerclaje profiláctico automático sin criterios clínicos o ecográficos claros.",
                            "Uno de los mayores fracasos programáticos de las clínicas de displasias ocurre entre el parto y la cita de seis a doce semanas: el cuidado del recién nacido y la carga familiar provocan ausentismo elevado. Agendar la fecha exacta antes del egreso hospitalario, involucrar al personal de enfermería para recordatorios telefónicos y aprovechar la consulta de planificación familiar y vacunación del lactante duplican las tasas de asistencia.",
                            "Integrar la prevención primaria, la colposcopía rigurosa, el tratamiento proporcional y el seguimiento disciplinado a veinticinco años o en el embarazo cierra un círculo clínico verdaderamente transformador. Al comprender que cada intervención excesiva daña un cérvix joven y cada retraso injustificado cuesta una vida, el residente de segundo año domina con criterio maduro la patología del tracto genital inferior.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Conducta práctica según momento clínico (postratamiento y embarazo)",
                    "columnas": ["Escenario", "Conducta recomendada", "Lo que debe evitarse"],
                    "filas": [
                        ["Post-NIC 2/3 (prueba inicial)", "VPH-AR o co-test a los 6 meses", "Regresar de inmediato a cada 5 años"],
                        ["Post-NIC 2/3 (negativa x 3 años)", "VPH/co-test cada 3 años >=25 años", "Suspender a los 65 años o tras histerectomía"],
                        ["Embarazo: ASC-US / LIEBG", "Diferir colposcopía >=6 sem posparto", "Biopsias rutinarias o LEEP gestacional"],
                        ["Embarazo: LIEAG / ASC-H / AGC", "Colposcopía inmediata; biopsia selectiva", "LEC, cepillado agresivo o cono por NIC"],
                        ["Posparto / lactancia", "Reevaluar 6–12 sem; vacuna VPH segura", "Cesárea por NIC o aborto por vacuna previa"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar legrado endocervical o cono LEEP terapéutico por NIC 2 o NIC 3 durante el embarazo en ausencia de sospecha fundada de carcinoma invasor.",
                    "Programar operación cesárea electiva únicamente por antecedente o diagnóstico activo de LIEBG, LIEAG o AIS sin invasión.",
                    "Suspender la vigilancia cervical a los 65 años o tras histerectomía total benigna en una paciente tratada por NIC 2/3 hace menos de 25 años.",
                    "Omitir informar al patólogo que la biopsia cervical pertenece a una embarazada, propiciando falsos diagnósticos de neoplasia ante reacción de Arias-Stella.",
                    "Aconsejar la interrupción de un embarazo por haber recibido inadvertidamente una dosis de vacuna contra VPH poco antes de la concepción.",
                ],
                "perlas": [
                    "Tras tratar NIC 2/3: VPH o co-test a los 6 meses; si negativo, anual 3 años consecutivos y luego cada 3 años por al menos 25 años.",
                    "La vigilancia poscono de 25 años continúa incluso pasando los 65 años de edad o tras una histerectomía (muestreo de cúpula vaginal).",
                    "La deciduosis cervical y la reacción de Arias-Stella son cambios gravídicos benignos que imitan displasia o adenocarcinoma; avisa siempre al patólogo.",
                    "En el embarazo, ASC-US y LIEBG se difieren a >=6 semanas posparto; LIEAG requiere colposcopía inmediata y biopsia dirigida solo si sospechas NIC 3 o invasión.",
                    "La vacuna contra VPH no se recomienda gestando, pero es segura en lactancia materna y jamás exige interrumpir una gestación expuesta.",
                    "En embarazos posteriores a un cono profundo (>10–15 mm) o repetido, vigila la longitud cervical con cervicometría transvaginal en segundo trimestre.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque cinco de Ginecología y Obstetricia R2 con dos escenarios donde la continuidad clínica salva vidas: el seguimiento a largo plazo tras tratar una lesión precursora y el manejo seguro durante el embarazo y el puerperio.",
                "puentes": [
                    "Arranquemos con la prueba de curación molecular a los seis meses y por qué la vigilancia tras NIC 2 o 3 dura al menos veinticinco años.",
                    "Ahora revisemos cómo se tamiza a la embarazada y qué cambios fisiológicos como la deciduosis o Arias-Stella imitan atipia maligna.",
                    "Precisemos los límites de seguridad colposcópica en gestación: por qué la biopsia dirigida es segura pero el LEC y el LEEP están prohibidos.",
                    "Ordenemos la conducta por grado citológico e histológico en el embarazo y reafirmemos que la vía vaginal es segura.",
                    "Pasemos luego a la reevaluación óptima entre seis y doce semanas posparto y a la seguridad de la vacuna contra VPH durante la lactancia.",
                    "Concluyamos con la consejería reproductiva post-cono, la cervicometría en segundo trimestre y las estrategias para evitar pérdidas en el seguimiento.",
                ],
                "cierre": "Vigila durante veinticinco años a quien ya trataste, protege el embarazo de intervenciones innecesarias y amarra siempre la cita posparto antes de que la paciente abandone el hospital.",
            },
            "tarjetas": [
                card("¿Cuándo se realiza la prueba de curación inicial tras un tratamiento por NIC 2 o NIC 3 y qué herramienta se prefiere según ASCCP 2019?", "A los 6 meses postratamiento mediante prueba de VPH-AR o co-test, ya que ofrece un valor predictivo negativo cercano al 98 % para persistencia."),
                card("Tras una prueba de curación negativa a los 6 meses post-NIC 2/3, ¿cuál es el calendario escalonado mínimo durante los siguientes 25 años?", "Prueba de VPH-AR o co-test anual durante 3 años consecutivos; si permanecen negativos, vigilancia cada 3 años durante al menos 25 años."),
                card("¿Se suspende la vigilancia cervical post-NIC 2/3 si la paciente cumple 65 años o se somete a histerectomía total?", "No. La vigilancia continúa durante al menos 25 años desde el tratamiento inicial, evaluando la cúpula vaginal en caso de histerectomía."),
                card("¿Cuál es el esquema de seguimiento postratamiento si una paciente fue tratada de manera conservadora por AIS con márgenes negativos?", "Co-test combinado con legrado endocervical cada 6 meses durante 3 años y luego anual hasta completar paridad e histerectomía definitiva recomendada."),
                card("¿Qué dos fenómenos fisiológicos del embarazo pueden confundirse con neoplasia cervical a la colposcopía y en la biopsia respectivamente?", "En colposcopía la deciduosis cervical (nódulos friables vascularizados); en histología la reacción de Arias-Stella (atipia nuclear hormonal benigna)."),
                card("¿Por qué el cirujano debe indicar siempre en la solicitud de patología que una biopsia cervical pertenece a una mujer embarazada?", "Para evitar que el patólogo interprete erróneamente la reacción hipersecretora benigna de Arias-Stella como un adenocarcinoma in situ o invasor."),
                card("¿Cuál es la conducta recomendada en una embarazada cuya citología reporta ASC-US o LIEBG según guías ASCCP 2019?", "Es seguro posponer la evaluación colposcópica hasta por lo menos 6 semanas posparto, evitando biopsias y ansiedad materna innecesarias."),
                card("En una gestante con NIC 2 o NIC 3 confirmada por biopsia sin invasión, ¿cada cuánto se vigila y qué procedimientos permanecen prohibidos?", "Colposcopía (y citología opcional) cada 12 a 24 semanas (una por trimestre). Prohibidos LEC, cepillado vigoroso, ablación y escisión terapéutica."),
                card("¿Cuál es la única excepción clínica que justifica realizar una escisión diagnóstica cervical durante el embarazo y cuándo se prefiere?", "Fuerte sospecha de carcinoma cervical invasor en la que definir profundidad cambia la conducta; idealmente se practica entre semanas 14 y 20."),
                card("¿Indican cesárea electiva las lesiones intraepiteliales cervicales (LIEBG, LIEAG o AIS sin invasión) diagnosticadas durante la gestación?", "No. El parto vaginal es seguro, no empeora el pronóstico oncológico materno y la vía de nacimiento se rige únicamente por criterios obstétricos."),
                card("¿Cuál es la conducta correcta si una paciente recibe inadvertidamente una dosis de vacuna VPH estando embarazada y durante la lactancia?", "No interrumpir el embarazo ni temer malformaciones; posponer dosis pendientes hasta el posparto. Durante la lactancia materna la vacuna sí es segura."),
                card("¿Qué vigilancia obstétrica se sugiere en embarazos posteriores a una conización profunda (>10–15 mm) o múltiples conos previos?", "Cervicometría transvaginal seriada durante el segundo trimestre (16–24 semanas) para detectar acortamiento cervical; no cerclaje profiláctico automático."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 34 años tratada hace seis meses con LEEP por NIC 3 tiene hoy su primera prueba de curación con co-test completamente negativo. ¿Cuándo corresponden sus próximos controles si todo sigue normal?",
                    [
                        ("Regresar directamente al tamizaje rutinario cada cinco años", False, "Tras NIC 2/3 el riesgo sigue elevado y no se permite regresar al intervalo de cinco años."),
                        ("Co-test o prueba de VPH-AR anual por tres años consecutivos y luego cada tres años durante al menos 25 años", True, "Exacto: es el algoritmo de vigilancia prolongada ASCCP 2019 diseñado para detectar recurrencias tardías."),
                        ("Alta definitiva al año porque el VPN supera el 95 %", False, "Las recurrencias pueden aparecer muchos años después; se requiere seguimiento mínimo de 25 años."),
                        ("Histerectomía preventiva al cumplir dos años con VPH negativo", False, "Injustificada tras respuesta molecular negativa y sin enfermedad glandular."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 67 años tuvo un cono LEEP por NIC 3 a los 56 años y cuenta con tres co-tests negativos recientes. Pregunta si ya puede suspender definitivamente las pruebas por haber pasado los 65 años. ¿Qué respondes?",
                    [
                        ("Sí, a partir de los 65 años toda mujer suspende siempre el tamizaje", False, "La regla de los 65 años excluye explícitamente a pacientes con antecedente de NIC 2+ en los últimos 25 años."),
                        ("Sí, porque solo faltaría una citología a los 70 años", False, "Requiere vigilancia periódica trienal continua hasta cumplir al menos 25 años desde el tratamiento."),
                        ("No; debe continuar vigilancia cada tres años hasta completar al menos 25 años desde el tratamiento (alrededor de los 81 años)", True, "Correcto: el antecedente de NIC 2/3 obliga a mantener pruebas trienales por >=25 años aunque supere los 65 años."),
                        ("Solo debe continuar si se le practica biopsia anual de endometrio", False, "El seguimiento es cervical/molecular cada tres años, no endometrial."),
                    ],
                ),
                preg(
                    3,
                    "Una primigesta de 28 años con 11 semanas de embarazo trae una citología prenatal reportada como LIEBG. Está asintomática y niega sangrado. ¿Cuál es la conducta recomendada según ASCCP 2019?",
                    [
                        ("Diferir la colposcopía hasta por lo menos seis semanas después del parto", True, "Exacto: en ASC-US y LIEBG durante el embarazo el riesgo de invasión oculta es bajísimo y posponer la colposcopía al posparto es seguro."),
                        ("Realizar colposcopía más legrado endocervical urgente hoy mismo", False, "El LEC está absolutamente contraindicado en la gestación y la colposcopía ni siquiera es urgente en LIEBG."),
                        ("Programar crioterapia en segundo trimestre para evitar contagio al recién nacido", False, "La ablación está prohibida durante el embarazo y el nacimiento vaginal no conlleva riesgo grave comparable al VHS."),
                        ("Ejecutar cono LEEP ambulatorio a las 16 semanas con anestesia local", False, "Nunca se trata una lesión intraepitelial mediante cono durante el embarazo."),
                    ],
                ),
                preg(
                    4,
                    "En una gestante de 14 semanas con citología de LIEAG y VPH 16 positivo, realizas colposcopía y observas un área acetoblanca densa con mosaico grueso. ¿Qué acción diagnóstica es segura y correcta?",
                    [
                        ("Aplicar solución salina y ácido acético, tomar biopsia cervical dirigida de la zona de mayor sospecha y evitar por completo el LEC", True, "Correcto: la biopsia dirigida focal es segura con hemostasia preparada (Monsel), mientras el LEC está contraindicado en el embarazo."),
                        ("Realizar legrado endocervical únicamente y evitar biopsia externa", False, "Inviertes exactamente la regla de seguridad obstétrica: biopsia sí, LEC no."),
                        ("Omitir todo procedimiento y no volver a valorarla hasta dentro de dos años", False, "Ante citología LIEAG es obligatorio descartar carcinoma invasor durante el embarazo."),
                        ("Practicar cono LEEP terapéutico inmediato para curarla antes del parto", False, "Contraindicado para lesiones intraepiteliales por riesgo de hemorragia, rotura de membranas y pérdida fetal."),
                    ],
                ),
                preg(
                    5,
                    "Una gestante de 22 semanas con NIC 3 confirmada en biopsia sin datos de invasión ya tuvo su control trimestral sin cambios sospechosos. ¿Qué vía de parto recomiendas si evoluciona obstétricamente normal?",
                    [
                        ("Cesárea electiva obligatoria a las 37 semanas para evitar progresión tumoral", False, "Las lesiones intraepiteliales no indican cesárea y la vía abdominal no mejora el pronóstico oncológico."),
                        ("Cesárea urgente a las 34 semanas seguida de histerectomía obstétrica", False, "Desproporcionado y con grave morbilidad neonatal y materna para una lesión intraepitelial."),
                        ("Parto vaginal espontáneo según indicaciones obstétricas, con reevaluación colposcópica 6 a 12 semanas posparto", True, "Exacto: el parto vaginal es completamente seguro y además se ha observado alta tasa de regresión posparto."),
                        ("Inducción inmediata de parto pretérmino a las 32 semanas", False, "El parto pretérmino iatrogénico no se justifica ante NIC 3 sin invasión."),
                    ],
                ),
                preg(
                    6,
                    "Durante la revisión histológica de una biopsia cervical tomada a una embarazada de 20 semanas, el patólogo observa glándulas con núcleos agrandados, hipercromáticos y aspecto secretor atípico sin infiltración estromal. No se informó en la orden que estaba gestando. ¿Qué cambio benigno debe considerarse?",
                    [
                        ("Reacción hormonal benigna de Arias-Stella propia del embarazo", True, "Correcto: la reacción de Arias-Stella imita adenocarcinoma in situ o invasor; siempre se debe advertir el embarazo al laboratorio de patología."),
                        ("Carcinoma neuroendocrino de células pequeñas metastásico", False, "Presenta alta tasa mitótica y necrosis extensa, no reacción secretora gestacional benigna."),
                        ("Enfermedad de Paget extramamaria cervical", False, "Afecta clásicamente la epidermis vulvar en posmenopáusicas, no glándulas endocervicales gravídicas."),
                        ("Artefacto térmico provocado por solución de Lugol", False, "El Lugol es una solución yodada sin efecto térmico destructivo."),
                    ],
                ),
                preg(
                    7,
                    "Una puérpera de 24 años que lacta exclusivamente a su hijo acude a revisión de seis semanas posparto y desea iniciar el esquema de vacunación contra VPH que nunca recibió. ¿Cuál es la indicación correcta?",
                    [
                        ("Esperar a suspender por completo la lactancia aunque tarde dos años", False, "Retrasar la vacunación es innecesario; las vacunas L1 son seguras durante la lactancia."),
                        ("Aplicar la vacuna contra VPH de forma segura sin interrumpir la lactancia materna", True, "Correcto: la vacunación VPH es segura en mujeres lactantes elegibles y no requiere desechar ni suspender la leche materna."),
                        ("Desaconsejarla de por vida porque ya tuvo un embarazo", False, "Aunque la eficacia máxima es previa a la exposición, sigue protegiendo frente a genotipos aún no adquiridos."),
                        ("Realizar primero cono profiláctico antes de autorizar la vacuna", False, "Injustificado y perjudicial; la vacuna no requiere cirugía previa."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 31 años con embarazo actual de 15 semanas refiere antecedente de dos conos LEEP previos (profundidad acumulada de 20 mm) por NIC 3 recurrente. ¿Qué estrategia obstétrica está mejor sustentada?",
                    [
                        ("Mantener vigilancia habitual sin medir nunca el cérvix por tratarse solo de LEEP", False, "Dos conos previos y 20 mm de profundidad elevan sustancialmente el riesgo de parto pretérmino espontáneo."),
                        ("Indicar cesárea programada a las 34 semanas por antecedente de LEEP", False, "El antecedente de conos no indica cesárea electiva ni parto pretérmino iatrogénico."),
                        ("Realizar cervicometría transvaginal seriada durante el segundo trimestre (16–24 semanas) para identificar acortamiento cervical oportunamente", True, "Exacto: permite detectar insuficiencia cervical y decidir progesterona o cerclaje indicado sin realizar cerclajes profilácticos innecesarios."),
                        ("Indicar reposo absoluto en cama desde la semana 15 hasta el parto", False, "El reposo absoluto en cama carece de beneficio comprobado y eleva el riesgo tromboembólico."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Manejo integral de NIC 3 diagnosticada en la semana 16 de gestación",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente de 29 años, G2P1, con 16 semanas de gestación, traída por citología prenatal de LIEAG y VPH 16 positivo. El examen muestra cérvix hiperémico con moco espeso y nódulos blandos friables compatibles con deciduosis. ¿Cuál es tu paso inmediato?",
                        "opciones": [
                            {"t": "Practicar colposcopía con salina y ácido acético, tomando biopsia dirigida únicamente de áreas sospechosas de NIC 3 o invasión y evitando el LEC", "ok": True, "ir": "n2", "fb": "Acertaste: realizas evaluación obstétrica segura, alertas al patólogo sobre el embarazo y evitas riesgos del LEC."},
                            {"t": "Diferir todo estudio hasta doce semanas después del parto por temor a dañar al feto", "ok": False, "ir": "n2", "fb": "Diferir solo aplica para ASC-US y LIEBG; ante LIEAG debes descartar carcinoma invasor durante el embarazo."},
                            {"t": "Efectuar legrado endocervical y LEEP inmediato en consultorio", "ok": False, "ir": "n2", "fb": "Riesgo severo de hemorragia obstétrica, rotura de membranas y aborto; contraindicado en gestación."},
                        ],
                    },
                    "n2": {
                        "texto": "La biopsia dirigida (enviada con aviso de embarazo de 16 semanas) reporta NIC 3 sin signos de invasión estromal. ¿Cuál es el plan durante el resto de la gestación y la vía de parto?",
                        "opciones": [
                            {"t": "Programar cono frío en quirófano a la semana 20 para no esperar al parto", "ok": False, "ir": "n3", "fb": "No hay invasión sospechada; una escisión diagnóstica en gestación solo se reserva cuando se sospecha cáncer invasor."},
                            {"t": "Indicar cesárea programada a las 37 semanas para impedir contagio neonatal", "ok": False, "ir": "n3", "fb": "Error conceptual: NIC 3 sin invasión nunca indica cesárea electiva."},
                            {"t": "Vigilancia con colposcopía y citología cada 12 a 24 semanas (sin tratar en embarazo) y parto vaginal según criterios obstétricos", "ok": True, "ir": "n3", "fb": "Manejo ejemplar: proteges el embarazo de intervenciones innecesarias y mantienes vigilancia oncológica segura."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente tiene parto vaginal eutócico sin complicaciones. Antes del alta del puerperio pregunta cuándo volver a revisión, si puede vacunarse contra VPH lactando y cuánto tiempo durará su vigilancia si llegara a requerir un cono posparto. ¿Qué plan de cierre entregas?",
                        "opciones": [
                            {"t": "Reevaluar a los 6 días posparto, evitar vacuna durante toda la lactancia y dar de alta al primer resultado normal", "ok": False, "ir": "fin", "fb": "Seis días es demasiado pronto por inflamación puerperal, la vacuna sí es segura lactando y el alta temprana es peligrosa."},
                            {"t": "Agendar reevaluación 6–12 semanas posparto, ofrecer vacuna VPH segura en lactancia y explicar que si requiere tratamiento deberá vigilarse >=25 años", "ok": True, "ir": "fin", "fb": "Dominaste todo el bloque: aseguraste ventana óptima posparto, vacunación en lactancia y disciplina de vigilancia a 25 años."},
                            {"t": "Diferir revisión tres años y prohibir la lactancia si decide vacunarse", "ok": False, "ir": "fin", "fb": "Inaceptable: pierdes el seguimiento tras una NIC 3 confirmada y desaconsejas sin base la lactancia materna."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de seguimiento postratamiento y manejo en el embarazo: vigilancia >=25 años tras NIC 2/3, cambios gravídicos, biopsia sin LEC, reevaluación 6–12 sem posparto y vacunación en lactancia.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCCP 2019 Risk-Based Management Consensus Guidelines (Perkins et al.)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32243307/"},
                {"nombre": "ASCCP Management Guidelines Official Web Application", "anio": 2024, "url": "https://app.asccp.org"},
                {"nombre": "WHO — Human Papillomavirus Vaccines: WHO Position Paper (December 2022)", "anio": 2022, "url": "https://www.who.int/publications/i/item/who-wer9750-645-672"},
                {"nombre": "SGO Evidence-Based Review — Diagnosis and Management of Adenocarcinoma in Situ", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7098444/"},
                {"nombre": "Modificación a la NOM-014-SSA2-1994 — Cáncer Cérvico Uterino (DOF México)", "anio": 2007, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=4916892&fecha=31/05/2007"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(5, build_lessons(), anio="R2")
