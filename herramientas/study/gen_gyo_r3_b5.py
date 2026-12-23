"""Generador de Ginecología y Obstetricia R3 Bloque 5: Biología de la Reproducción Humana e Infertilidad.
Produce apps/study/galeria/gyo-r3-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r3-b5-svg-implantacion-pgr",
        "Implantación y pérdida gestacional recurrente",
        "Ventana de implantación · ESHRE/ASRM >=2 pérdidas · 5 pilares diagnósticos · Manejo basado en evidencia",
        [
            (
                "VENTANA IMPLANT.",
                "Sincronía blastocisto y endometrio",
                "Ocurre entre LH+6 y LH+8 (P+5 a P+7). Depende de decidualización, pinopodos, LIF, HOXA10, integrina αvβ3 y tolerancia de células NK uterinas.",
            ),
            (
                "CRITERIO PGR",
                "Dos o más pérdidas clínicas previas",
                "ESHRE 2023 y ASRM definen PGR con >=2 pérdidas documentadas (no exige consecutivas en ESHRE). El pronóstico depende de edad y número previo.",
            ),
            (
                "ESTUDIO 5 PILAR",
                "Genético, anatómico, endocrino, SAF",
                "Cariotipo parenteral y microarreglos en restos; ecografía 3D/RM; TSH y HbA1c; anticuerpos SAF (>=2 pruebas >=12 sem); sin trombofilias de rutina.",
            ),
            (
                "TERAPIA PGR",
                "Intervenciones con y sin respaldo",
                "SAF obstétrico: AAS baja + HBPM profiláctica. Progesterona vaginal si >=3 pérdidas con sangrado. Evitar corticoides, IVIG o intralípidos empíricos.",
            ),
        ],
        nota="No se recomienda cribaje rutinario de trombofilias hereditarias ni inmunoterapia empírica en pérdida gestacional recurrente inexplicada.",
    )
    write_clinical_svg(
        "gyo-r3-b5-svg-tra-iiu-fiv-icsi",
        "Reproducción asistida: IIU, FIV e ICSI",
        "Selección por complejidad · Estimulación ovárica controlada · Disparo seguro · Laboratorio y eSET",
        [
            (
                "IIU BAJA COMPL.",
                "3 a 4 ciclos con estimulación suave",
                "Indicada en infertilidad inexplicable o factor masculino leve (TEM >5–10 millones). Letrozol o clomifeno; cancelar si >2–3 folículos maduros.",
            ),
            (
                "PROTOCOLO FIV",
                "Antagonista GnRH y disparo selectivo",
                "Antagonista preferido en normo/alta respondedora: permite disparo con agonista GnRH y estrategia congelar todo para prevenir SHO grave.",
            ),
            (
                "FIV VS ICSI",
                "Indicaciones estrictas ASRM 2020",
                "ICSI reservada para factor masculino severo, falla previa de fertilización o gametos criopreservados; sin beneficio rutinario en no masculino.",
            ),
            (
                "CULTIVO Y ESET",
                "Blastocisto y transferencia única",
                "Clasificación Gardner (expansión, MCI, trofoectodermo). ASRM 2021 recomienda transferir un solo embrión euploide para reducir gestación múltiple.",
            ),
        ],
        nota="El antagonista de GnRH combinado con disparo agonista y vitrificación total elimina casi por completo el SHO temprano severo.",
    )
    write_clinical_svg(
        "gyo-r3-b5-svg-sho-heterotopico",
        "Complicaciones graves de la reproducción asistida",
        "Fisiopatología VEGF · Prevención ASRM 2024 · Manejo de SHO severo · Embarazo heterotópico",
        [
            (
                "FISIOPATOLOGÍA",
                "Cascada hCG-VEGF y tercer espacio",
                "hCG dispara VEGF en células de la granulosa: permeabilidad capilar, ascitis, derrame pleural, hemoconcentración, oliguria y riesgo trombótico.",
            ),
            (
                "PREVENCIÓN SHO",
                "Estrategia combinada ASRM 2024",
                "Antagonista GnRH, disparo con agonista, congelar todo y cabergolina 0.5 mg VO/día por 8 días. Identificar AMH >3.4 ng/mL o RFA >16–20.",
            ),
            (
                "MANEJO SHO",
                "Soporte, paracentesis y HBPM",
                "Hto >45%, oliguria o ascitis a tensión: hospitalizar, cristaloides/albúmina, paracentesis guiada y HBPM. Evitar AINEs y diuréticos de rutina.",
            ),
            (
                "HETEROTÓPICO",
                "Trampa diagnóstica post-TRA",
                "Incidencia 1:100 a 1:500 tras TRA. Un saco intrauterino no descarta ectópico; metotrexato contraindicado. Cirugía laparoscópica conservadora.",
            ),
        ],
        nota="Toda paciente con antecedente de reproducción asistida y dolor o sangrado en primer trimestre requiere revisión sistemática de ambos anexos.",
    )
    write_clinical_svg(
        "gyo-r3-b5-svg-oncofertilidad",
        "Preservación de la fertilidad y oncofertilidad",
        "Riesgo gonadotóxico · Inicio aleatorio y letrozol · Tejido ovárico · Preservación electiva",
        [
            (
                "RIESGO ONCO.",
                "Alquilantes y radioterapia pélvica",
                "Ciclofosfamida, busulfán e ifosfamida agotan folículos primordiales independientemente del ciclo. Radioterapia pélvica >2–6 Gy daña ovario y útero.",
            ),
            (
                "VITRIFICACIÓN",
                "Inicio aleatorio y cáncer mamario",
                "Ovocitos o embriones en 10–14 días sin esperar menstruación. Añadir letrozol 5 mg/d en tumores con receptores de estrógeno positivos.",
            ),
            (
                "TEJIDO OVÁRICO",
                "Prepuberal o urgencia sin demora",
                "Criopreservación cortical ya no es experimental (ASRM/ESHRE). Riesgo de enfermedad residual en leucemia aguda; descartar antes de reimplantar.",
            ),
            (
                "OTRAS OPCIONES",
                "Supresión GnRH y planificada",
                "Agonistas GnRH no sustituyen vitrificación (ASCO 2025). Electiva ideal <35 años; ooforopexia ante radioterapia fuera del campo de irradiación.",
            ),
        ],
        nota="La consejería oncofertilidad debe ocurrir antes de la primera dosis gonadotóxica, integrando oncología, ginecología y reproducción asistida.",
    )
    write_clinical_svg(
        "gyo-r3-b5-svg-mullerianas-asrm",
        "Malformaciones müllerianas y cirugía reproductiva",
        "ASRM MAC 2021 vs ESHRE/ESGE · Ecografía 3D/RM · Metroplastia segura · Hidrosálpinx y miomas",
        [
            (
                "ASRM VS ESHRE",
                "Criterios estrictos de útero septado",
                "ASRM 2021: indentación interna >1 cm, ángulo <90° y hendidura externa <1 cm. ESHRE/ESGE (>50 % pared) tiende a sobrediagnosticar el septo.",
            ),
            (
                "IMAGEN Y RIÑÓN",
                "Ecografía 3D, RM y tamizaje renal",
                "La ecografía 3D coronal y la RM pélvica sustituyen la laparoscopía diagnóstica. Hasta 20–30 % asocian anomalías renales (síndrome OHVIRA).",
            ),
            (
                "METROPLASTIA",
                "Histeroscopía segura en septado",
                "Tijera fría o energía bipolar con solución isotónica (déficit máx. 2,500 mL). Prohibido resecar histeroscópicamente un útero bicorne.",
            ),
            (
                "TUBAS Y MIOMAS",
                "Hidrosálpinx y miomas FIGO 0–2",
                "Salpingectomía previa a FIV en hidrosálpinx duplica éxito. Resecar miomas que distorsionan cavidad (FIGO 0–2); evaluar riesgos de intramurales.",
            ),
        ],
        nota="Siempre descarta anomalías renales ipsilaterales en malformaciones obstructivas y diferencia rigurosamente útero septado frente a bicorne.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b5-implantacion-perdida-recurrente",
            "numero": 1,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Fisiología avanzada de la implantación y pérdida gestacional recurrente",
            "subtitulo": "Ventana de implantación, diálogo embriomaternal e inmunotolerancia, definición contemporánea de pérdida gestacional recurrente (>=2 pérdidas), abordaje diagnóstico de cinco pilares (genético, anatómico, endocrino, trombofílico e inmunológico) y terapéutica basada en evidencia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Esquema fisiopatológico y clínico de la ventana de implantación (LH+6 a LH+8), remodelación vascular trofoblástica y algoritmo de cinco pilares para pérdida gestacional recurrente según ESHRE 2023 y ASRM 2026",
            "preguntaInicial": "Acude a consulta de biología de la reproducción una mujer de 34 años con antecedente de dos pérdidas clínicas consecutivas a las 8 y 10 semanas sin hijos vivos previos; ¿cuáles son los cinco pilares diagnósticos recomendados actualmente, cuándo solicitas análisis cromosómico de restos y trombofilias, y qué tratamientos empíricos carecen de respaldo?",
            "resumen": {
                "intro": "La implantación embrionaria humana es uno de los procesos biológicos más estrechamente regulados y relativamente ineficientes de la fisiología reproductiva, requiriendo una sincronía molecular precisa entre un blastocisto competente y un endometrio receptivo durante un breve intervalo cíclico. Cuando esta interacción falla repetidamente o culmina en pérdida gestacional recurrente (PGR), el residente de tercer año de Ginecología y Obstetricia debe diferenciar las causas demostrables de los hallazgos incidentales, aplicar protocolos diagnósticos actualizados según ESHRE 2023 y ASRM 2026, y proteger a la pareja frente a pruebas no validadas o inmunoterapias empíricas sin beneficio demostrado.",
                "secciones": [
                    {
                        "titulo": "Ventana de implantación, decidualización y diálogo embriomaternal",
                        "rotulos": [
                            "Cronología y etapas secuenciales",
                            "Decidualización y marcadores moleculares",
                            "Invasión trofoblástica y arterias espirales",
                            "Pruebas comerciales de receptividad",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b5-svg-implantacion-pgr",
                            "Síntesis de la ventana de implantación, criterios actuales de pérdida gestacional recurrente (>=2 pérdidas), cinco pilares diagnósticos y manejo basado en evidencia.",
                        ),
                        "puntos": [
                            "La ventana de implantación ocurre entre los días 19 y 24 de un ciclo regular de 28 días, equivalentes a seis a ocho días tras el pico de hormona luteinizante (LH+6 a LH+8) o cinco a siete días de exposición continua a progesterona. Comprende tres fases secuenciales e irreversibles: aposición del blastocisto al epitelio luminal, adhesión firme mediada por selectinas e integrinas, e invasión controlada hacia el estroma decidualizado.",
                            "La progesterona y el monofosfato de adenosina cíclico impulsan la decidualización estromal, transformando fibroblastos en células secretoras poligonales. En este período emergen pinopodos epiteliales y aumenta la expresión coordinada de factor inhibidor de leucemia (LIF), genes HOXA10, integrina alfa-v beta-3, osteopontina y factor de crecimiento epidérmico unido a heparina, creando un microambiente adhesivo y nutricio indispensable para la supervivencia inicial del embrión.",
                            "Una vez adherido, el trofoectodermo se diferencia en sincitiotrofoblasto invasor y citotrofoblasto extravelloso. Este último penetra el tercio interno del miometrio, sustituye el endotelio de las arterias espirales y las convierte en vasos de baja resistencia y alto flujo. Una invasión deficiente predispone no solo a pérdida temprana, sino a placentación anómala, restricción del crecimiento y preeclampsia en trimestres posteriores.",
                            "Las pruebas transcriptómicas comerciales de receptividad endometrial (como los arreglos de ventana desplazada) surgieron para individualizar la transferencia embrionaria. Sin embargo, las recomendaciones de buena práctica de ESHRE 2023 sobre falla recurrente de implantación y los ensayos aleatorizados recientes concluyen que su uso rutinario no incrementa las tasas de nacido vivo y no debe indicarse fuera de protocolos estrictos de investigación.",
                        ],
                    },
                    {
                        "titulo": "Inmunotolerancia materna y fallo de implantación frente a PGR",
                        "rotulos": [
                            "Células NK uterinas y remodelación",
                            "Interacción HLA-G/HLA-C y linfocitos Treg",
                            "Definición de fallo recurrente (RIF)",
                            "Definición contemporánea de PGR",
                        ],
                        "puntos": [
                            "Durante la fase lútea media y el primer trimestre, las células asesinas naturales uterinas (fenotipo CD56 brillante, CD16 negativo) representan hasta setenta por ciento de los leucocitos deciduales. A diferencia de las células asesinas naturales periféricas, no ejercen citotoxicidad destructiva contra el embrión semi-alogeneico, sino que secretan citocinas angiogénicas como VEGF y factor de crecimiento placentario para coordinar la remodelación arterial.",
                            "El trofoblasto extravelloso evita la lisis inmunitaria al carecer de antígenos clásicos HLA-A y HLA-B y expresar selectivamente HLA-G, HLA-E y HLA-C. Simultáneamente, los linfocitos T reguladores (FoxP3 positivos) y un balance decidual modulado hacia perfil Th2 restringen respuestas inflamatorias agresivas. La alteración extrema de esta red participa en pérdida euploide, aunque medir células NK en sangre periférica carece de correlación clínica fiable.",
                            "El fallo recurrente de implantación (RIF) debe diferenciarse claramente de la pérdida gestacional recurrente. Según ESHRE 2023, el RIF no se define por un número fijo universal, sino mediante una probabilidad individualizada que considera edad materna, estadio embrionario y número de embriones transferidos sin lograr embarazo clínico. La aneuploidía embrionaria explica la mayoría de los intentos fallidos en mujeres mayores de treinta y cinco años.",
                            "Tanto ESHRE 2023 como la actualización ASRM 2026 definen pérdida gestacional recurrente como la ocurrencia de dos o más pérdidas clínicas confirmadas por ultrasonido o histopatología, ya sea en el primer trimestre o al inicio del segundo; ESHRE además no exige que sean consecutivas y permite incluir embarazos bioquímicos tras evaluar riesgo global. Aproximadamente la mitad de las parejas queda clasificada como idiopática tras completar el estudio.",
                        ],
                    },
                    {
                        "titulo": "Pilar genético y anatómico en la evaluación de PGR",
                        "rotulos": [
                            "Análisis cromosómico de restos ovulares",
                            "Cariotipo parental y translocaciones",
                            "Evaluación anatómica por ecografía 3D",
                            "Hallazgos uterinos tratables",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-genetica-farmacogenomica",
                            "Marco genómico y farmacogenético aplicable al estudio de aneuploidías embrionarias, microarreglos cromosómicos de restos ovulares y asesoramiento de translocaciones parentales.",
                        ),
                        "puntos": [
                            "Más del cincuenta al sesenta por ciento de las pérdidas esporádicas del primer trimestre obedecen a aneuploidías embrionarias aleatorias, cuya frecuencia asciende drásticamente desde los treinta y cinco años. El análisis cromosómico del producto de la concepción mediante microarreglos cromosómicos supera al cariotipo convencional porque evita fallas de cultivo celular, detecta microdeleciones y permite excluir contaminación materna cuando se añade genotipado de polimorfismos.",
                            "El cariotipo de sangre periférica en ambos progenitores identifica alteraciones estructurales balanceadas (translocaciones recíprocas, robertsonianas o inversiones) en dos a cinco por ciento de las parejas con PGR. ESHRE sugiere individualizarlo según edad, número de pérdidas y antecedentes familiares o de restos anómalos. Ante una translocación parental, el asesoramiento genético ofrece concepción natural vigilada o fertilización in vitro con prueba genética preimplantacional para reordenamientos estructurales.",
                            "Las anomalías uterinas congénitas y adquiridas explican diez a quince por ciento de las pérdidas recurrentes. La ecografía transvaginal tridimensional con reconstrucción en plano coronal verdadero constituye el método diagnóstico de primera línea por su alta sensibilidad, accesibilidad y nula radiación, reservando la sonohisterografía para lesiones intracavitarias y la resonancia magnética pélvica para malformaciones complejas o coexistencia de miomatosis distorsionante.",
                            "El útero septado concentra la mayor asociación con pérdida del primer y segundo trimestre debido a su escasa vascularización septal e implantación desfavorable; la corrección histeroscópica se discute caso por caso. También deben resolverse miomas submucosos que distorsionen la cavidad, pólipos endometriales mayores de un centímetro y adherencias intrauterinas (síndrome de Asherman). En pérdida del segundo trimestre sin contracciones, debe descartarse insuficiencia cervical.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 32 años acumula tres pérdidas clínicas en primer trimestre; en el último evento se realizó microarreglo de restos ovulares reportando trisomía 16. ¿Cómo cambia este hallazgo el asesoramiento y la extensión del protocolo diagnóstico?",
                            "respuesta": "Una trisomía 16 confirma una aneuploidía embrionaria autosómica letal, altamente vinculada al azar meiótico y no a una causa materna uterina o inmunitaria. El hallazgo tranquiliza a la pareja, reduce la probabilidad de que esa pérdida específica indique falla de tratamiento previo y orienta a completar de forma racional los pilares restantes (principalmente SAF y cavidad uterina), evitando estudios invasivos innecesarios o inmunoterapias empíricas.",
                        },
                    },
                    {
                        "titulo": "Pilar endocrino, metabólico y estilo de vida modificable",
                        "rotulos": [
                            "Hipotiroidismo manifiesto frente a subclínico",
                            "Anticuerpos antitiroideos en eutiroideas",
                            "Diabetes, prolactina y factores metabólicos",
                            "Ambiente, peso y factor masculino",
                        ],
                        "puntos": [
                            "El tamizaje endocrino basal en PGR incluye hormona estimulante de la tiroides (TSH) y anticuerpos antiperoxidasa tiroidea (anti-TPO). El hipotiroidismo manifiesto debe tratarse siempre con levotiroxina buscando TSH menor de 2.5 mUI/L antes de concebir. En hipotiroidismo subclínico con TSH mayor de 4.0 mUI/L se individualiza tratamiento, mientras que con valores entre 2.5 y 4.0 mUI/L sin anticuerpos la evidencia no respalda sustitución rutinaria.",
                            "Los ensayos aleatorizados TABLET y T4LIFE demostraron que administrar levotiroxina empírica a mujeres eutiroideas con anticuerpos anti-TPO positivos y antecedente de pérdida gestacional no incrementa la tasa de nacidos vivos. Por ello, ESHRE 2023 recomienda vigilar la TSH en el primer trimestre en lugar de medicar sistemáticamente a toda paciente eutiroidea autoinmune, ajustando dosis solo si evoluciona hacia hipotiroidismo bioquímico.",
                            "La diabetes mellitus mal controlada eleva significativamente el riesgo de aborto espontáneo y malformaciones congénitas, por lo que se solicita hemoglobina glucosilada buscando valores óptimos menores de 6.5 por ciento preconcepcional. La hiperprolactinemia franca y la insuficiencia lútea sintomática se corrigen de forma dirigida. En síndrome de ovario poliquístico, la optimización de peso y sensibilidad a insulina mejora el pronóstico más que la metformina indiscriminada.",
                            "Factores modificables como tabaquismo activo o pasivo, consumo excesivo de alcohol, obesidad (índice de masa corporal mayor o igual a 30 kg/m2) y cafeína mayor de 200 a 300 mg diarios incrementan el riesgo basal de aborto. Además, ESHRE incorpora el cribaje del factor masculino en PGR: valorar edad paterna avanzada, hábitos nocivos y considerar fragmentación elevada del ácido desoxirribonucleico espermático como factor contribuyente en casos seleccionados.",
                        ],
                    },
                    {
                        "titulo": "Pilar trombofílico: SAF obstétrico frente a trombofilias hereditarias",
                        "rotulos": [
                            "Criterios diagnósticos de SAF obstétrico",
                            "Manejo antitrombótico del SAF",
                            "Rechazo al cribado hereditario rutinario",
                            "Prevención diferenciada de preeclampsia",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b5-les-saf",
                            "Correlación clínica entre lupus eritematoso sistémico, síndrome antifosfolípido obstétrico y criterios serológicos persistentes para indicar heparina profiláctica y aspirina.",
                        ),
                        "puntos": [
                            "El síndrome antifosfolípido (SAF) obstétrico es la causa tratable autoinmune más relevante de PGR y requiere combinar criterios clínicos (tres o más pérdidas menores de diez semanas, una pérdida fetal mayor o igual a diez semanas morfológicamente normal, o nacimiento pretérmino antes de treinta y cuatro semanas por insuficiencia placentaria) con laboratorio positivo persistente en al menos dos determinaciones separadas por doce semanas.",
                            "El panel serológico incluye anticoagulante lúpico, anticardiolipina IgG o IgM (títulos moderados a altos) y anti-beta-2-glucoproteína I IgG o IgM. Una vez confirmado el SAF obstétrico puro sin trombosis previa, el estándar terapéutico consiste en ácido acetilsalicílico en dosis baja (75 a 100 mg diarios desde la preconcepción) más heparina de bajo peso molecular en dosis profiláctica (por ejemplo, enoxaparina 40 mg subcutáneos cada 24 horas) al confirmar embarazo.",
                            "En contraste categórico con prácticas históricas, tanto ESHRE 2023 como ASRM desaconsejan solicitar cribado rutinario de trombofilias hereditarias (factor V Leiden, mutación G20210A de protrombina, deficiencia de proteína C, proteína S o antitrombina) en mujeres con PGR sin antecedente personal de tromboembolia venosa ni historia familiar de alto riesgo. Tampoco se recomienda heparina empírica en PGR idiopática o trombofilia hereditaria aislada.",
                            "Es indispensable diferenciar la dosis de aspirina empleada en SAF obstétrico de la profilaxis de preeclampsia: en pacientes con alto riesgo placentario (antecedente de preeclampsia, hipertensión crónica, lupus, SAF o gestación múltiple), se indica aspirina 150 mg por la noche desde la semana 12 (idealmente antes de la semana 16) hasta la semana 36 según la guía mexicana GPC-IMSS-028-22, FIGO e ISSHP, reconociendo que ACOG y USPSTF emplean 81 mg.",
                        ],
                    },
                    {
                        "titulo": "Pilar infeccioso, endometritis crónica, inmunoterapia y pronóstico",
                        "rotulos": [
                            "Endometritis crónica y células CD138",
                            "Inmunoterapias sin evidencia científica",
                            "Papel de la progesterona vaginal",
                            "Pronóstico acumulativo y apoyo emocional",
                        ],
                        "puntos": [
                            "El cribado vaginal rutinario de micoplasmas, ureaplasmas o vaginosis bacteriana en mujeres asintomáticas con PGR no demuestra beneficios. En cambio, la endometritis crónica (inflamación endometrial persistente diagnosticada por presencia de células plasmáticas CD138 positivas en biopsia endometrial o sospecha histeroscópica de micropólipos e hiperemia) se asocia con PGR e implantación deficiente; cuando se documenta, un curso de doxiciclina 100 mg cada doce horas durante catorce días normaliza la histología.",
                            "ESHRE 2023 y ASRM 2026 prohíben recomendar de forma rutinaria corticoides sistémicos (prednisona), inmunoglobulina intravenosa, emulsiones de intralípidos, antagonistas de factor de necrosis tumoral alfa o inmunización alogénica con linfocitos paternos en PGR idiopática. Estas intervenciones carecen de eficacia consistente en ensayos aleatorizados de calidad y exponen a la madre y al feto a infecciones, trombosis, diabetes gestacional y reacciones anafilácticas graves.",
                            "La progesterona vaginal micronizada (400 mg cada doce horas) no mejora resultados en todas las pérdidas idiopáticas asintomáticas, pero los ensayos PROMISE y PRISM demostraron beneficio estadísticamente significativo en el subgrupo con tres o más pérdidas previas que presentan sangrado vaginal durante el primer trimestre. Por ello, su prescripción dirigida ante amenaza de aborto con antecedente de PGR sí cuenta con respaldo clínico sólido.",
                            "El pronóstico de una pareja con PGR idiopática es mucho más favorable de lo que suele percibir: la probabilidad de lograr un recién nacido vivo en la siguiente gestación oscila entre sesenta y setenta y cinco por ciento con cuidados de apoyo precoz, ecografías de seguimiento temprano y acompañamiento psicológico validado. Además, debe vigilarse cualquier complicación obstétrica hemorrágica aplicando definiciones OMS/FIGO/ICM 2025 si la gestación llega a término.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz diagnóstica y terapéutica en pérdida gestacional recurrente (PGR)",
                    "columnas": ["Pilar", "Estudio indicado", "Tratamiento respaldado", "Práctica NO recomendada"],
                    "filas": [
                        ["Genético", "Microarreglo en restos; cariotipo parental selectivo", "Consejo genético; PGT-SR en translocación", "PGT-A rutinario en PGR idiopática joven"],
                        ["Anatómico", "Ecografía 3D coronal; RM en complejas", "Resección de submucosos, pólipos y Asherman", "Laparoscopía diagnóstica de rutina"],
                        ["Endocrino", "TSH, anti-TPO, HbA1c, prolactina", "Levotiroxina si hipotiroidismo manifiesto", "Levotiroxina en eutiroidea anti-TPO+"],
                        ["Trombofílico", "AL, aCL, anti-β2GP1 (x2 >=12 sem)", "AAS 75–100 mg + HBPM profiláctica en SAF", "Cribado hereditario o HBPM empírica"],
                        ["Inmunológico/Inf.", "Biopsia CD138 si sospecha clínica", "Doxiciclina solo si endometritis probada", "Prednisona, IVIG, intralípidos, NK periféricas"],
                    ],
                },
                "banderas_rojas": [
                    "Sangrado abundante, inestabilidad hemodinámica o fiebre con restos retenidos: descartar aborto séptico y aplicar reanimación inicial (bolo 1–2 L cristaloides y antibióticos en menos de una hora).",
                    "Dolor pélvico agudo unilateral con retraso menstrual o gestación temprana: descartar embarazo ectópico o heterotópico antes de iniciar progesterona o conducta expectante.",
                    "Antecedente de tromboembolia venosa, pérdida fetal >=10 semanas morfológicamente normal o preeclampsia grave <34 semanas: sospechar SAF obstétrico o trombótico y derivar a medicina materno-fetal.",
                    "Expulsión indolora en segundo trimestre con membranas protruyentes: sospechar insuficiencia cervical y valorar cerclaje en embarazo subsecuente según criterios ecográficos o históricos.",
                    "Uso de inmunosupresores, corticoides en dosis altas o heparina sin indicación documentada en PGR idiopática: suspender de forma segura y corregir el diagnóstico.",
                ],
                "perlas": [
                    "La ventana de implantación ocurre entre LH+6 y LH+8; fuera de ese intervalo el endometrio permanece refractario incluso frente a un blastocisto cromosómicamente euploide.",
                    "ESHRE 2023 y ASRM 2026 definen pérdida gestacional recurrente con dos o más pérdidas clínicas, permitiendo iniciar un estudio estructurado sin esperar una tercera pérdida.",
                    "El microarreglo cromosómico de restos ovulares supera al cariotipo convencional al eliminar fallas de cultivo y detectar contaminación por tejido materno.",
                    "En eutiroideas con anticuerpos anti-TPO positivos, los ensayos TABLET y T4LIFE descartaron beneficio de la levotiroxina profiláctica sobre nacidos vivos.",
                    "El cribado rutinario de trombofilias hereditarias en PGR carece de utilidad clínica; solo el SAF obstétrico demostrado justifica heparina de bajo peso molecular más aspirina.",
                    "La progesterona vaginal 400 mg cada doce horas beneficia especialmente a pacientes con tres o más pérdidas previas que presentan sangrado en el primer trimestre.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al primer tema de Biología de la Reproducción Humana para R3. Hoy integraremos la fisiología molecular de la implantación con el abordaje moderno y basado en evidencia de la pérdida gestacional recurrente.",
                "puentes": [
                    "Comenzamos ubicando la ventana de implantación y sus marcadores endometriales, para comprender por qué la sincronía embriomaternal es indispensable.",
                    "Con esta base fisiológica, analizamos cómo la inmunotolerancia decidual permite el embarazo y en qué difiere el fallo recurrente de implantación de la PGR.",
                    "A continuación revisamos los dos primeros pilares clínicos de estudio: la evaluación genética del producto y padres, y la anatomía uterina en tres dimensiones.",
                    "Ahora pasamos al pilar endocrino y metabólico, diferenciando qué hallazgos tiroideos realmente requieren tratamiento y cuáles son incidentales.",
                    "En el bloque trombofílico contrastamos el síndrome antifosfolípido obstétrico verdadero frente al cribado innecesario de trombofilias hereditarias.",
                    "Cerramos con endometritis crónica, inmunoterapias sin respaldo científico, progesterona dirigida y el pronóstico alentador en parejas con PGR idiopática.",
                ],
                "cierre": "Dominar estos cinco pilares evita sobretratamientos costosos o riesgosos y permite ofrecer acompañamiento riguroso y humano. Practiquen las doce tarjetas y el caso clínico antes de avanzar a reproducción asistida.",
            },
            "tarjetas": [
                card("¿Qué días tras el pico de LH abarcan la ventana de implantación humana?", "Abarca de LH+6 a LH+8 (P+5 a P+7), equivalente a los días 19 a 24 de un ciclo regular de 28 días."),
                card("¿Qué tres fases secuenciales integran la implantación embrionaria?", "Aposición del blastocisto, adhesión firme (selectinas e integrinas) e invasión del estroma decidualizado."),
                card("¿Cuál es el fenotipo y función principal de las células NK uterinas en el primer trimestre?", "Fenotipo CD56 brillante y CD16 negativo; secretan citocinas angiogénicas para remodelar las arterias espirales, no son citotóxicas."),
                card("¿Qué antígenos HLA expresa el trofoblasto extravelloso para evitar lisis materna?", "Carece de HLA-A y HLA-B clásicos y expresa selectivamente HLA-G, HLA-E y HLA-C."),
                card("Según ESHRE 2023 y ASRM 2026, ¿cuántas pérdidas definen PGR?", "Dos o más pérdidas clínicas documentadas; ESHRE además no exige que sean consecutivas."),
                card("¿Qué ventaja tiene el microarreglo cromosómico frente al cariotipo convencional en restos ovulares?", "Evita fallas de cultivo celular, detecta microdeleciones y permite excluir contaminación materna."),
                card("¿Cuál es la conducta en una mujer eutiroidea con anticuerpos anti-TPO positivos y PGR?", "Vigilar TSH en el primer trimestre sin iniciar levotiroxina empírica (ensayos TABLET y T4LIFE negativos)."),
                card("¿Qué tres anticuerpos y qué intervalo temporal confirman SAF obstétrico?", "Anticoagulante lúpico, anticardiolipina IgG/IgM y anti-β2GP1 IgG/IgM en al menos dos mediciones separadas por 12 semanas o más."),
                card("¿Cuál es el esquema terapéutico de primera línea en SAF obstétrico puro?", "Ácido acetilsalicílico en dosis baja (75–100 mg/día preconcepcional) más HBPM profiláctica (ej. enoxaparina 40 mg SC/día) al confirmar gestación."),
                card("¿Está indicado el cribado rutinario de trombofilias hereditarias en PGR sin antecedente trombótico?", "No; ESHRE 2023 y ASRM recomiendan evitarlo porque no modifica pronóstico ni respalda HBPM empírica."),
                card("¿Qué inmunohistoquímica confirma endometritis crónica y cuál es su tratamiento?", "Células plasmáticas CD138 positivas en biopsia endometrial; tratamiento con doxiciclina 100 mg VO cada 12 horas por 14 días."),
                card("¿En qué subgrupo de PGR mostró beneficio claro la progesterona vaginal (ensayo PRISM)?", "En pacientes con tres o más pérdidas previas que presentan sangrado vaginal durante el primer trimestre (400 mg cada 12 horas)."),
            ],
            "preguntas": [
                preg(1, "¿Cuál es la principal causa de pérdida gestacional esporádica en el primer trimestre?", [
                    ("Aneuploidía embrionaria aleatoria, más frecuente después de los 35 años", True, "Representa entre 50 y 60 % de las pérdidas clínicas tempranas y aumenta progresivamente con la edad materna."),
                    ("Trombofilia hereditaria por mutación heterocigota de factor V Leiden", False, "No es la causa principal ni justifica cribado universal en pérdida temprana aislada."),
                    ("Incompatibilidad de antígenos HLA-A materno-paternos", False, "El trofoblasto no expresa HLA-A ni HLA-B clásicos; esta hipótesis no respalda inmunoterapia."),
                    ("Deficiencia aislada de células NK en sangre periférica", False, "Las células NK periféricas no reflejan la función angiogénica de las NK uterinas deciduales."),
                ]),
                preg(2, "¿Qué conducta respaldan los ensayos TABLET y T4LIFE en una mujer con PGR, TSH de 1.8 mUI/L y anti-TPO positivos?", [
                    ("Iniciar levotiroxina 50 mcg diarios desde la preconcepción", False, "No aumentó la tasa de nacidos vivos en eutiroideas con autoinmunidad tiroidea."),
                    ("Indicar yodo radioactivo profiláctico antes de concebir", False, "Contraindicado y carente de toda indicación en función tiroidea normal."),
                    ("No medicar de rutina y vigilar la TSH durante el primer trimestre", True, "La evidencia aleatorizada descarta beneficio empírico en eutiroideas anti-TPO+; solo se trata si aparece hipotiroidismo."),
                    ("Combinar levotiroxina con prednisona oral 10 mg diarios", False, "Los corticoides sistémicos empíricos aumentan morbilidad sin mejorar desenlaces en PGR."),
                ]),
                preg(3, "Una mujer de 31 años tuvo tres pérdidas a las 7–8 semanas. ¿Cuál estudio sí está indicado de rutina en su evaluación?", [
                    ("Panel completo de trombofilias hereditarias (factor V Leiden, protrombina, proteínas C y S)", False, "No se recomienda de forma rutinaria sin antecedente personal o familiar de trombosis."),
                    ("Ecografía transvaginal 3D coronal y anticuerpos antifosfolípido", True, "Ambos pilares identifican causas tratables de alto impacto como útero septado y SAF obstétrico."),
                    ("Determinación seriada de células NK periféricas CD56+", False, "No existe estandarización ni evidencia clínica de que prediga aborto o guíe tratamiento."),
                    ("Prueba transcriptómica comercial de ventana de implantación endometrial", False, "ESHRE 2023 desaconseja su uso rutinario fuera de investigación por falta de beneficio en nacidos vivos."),
                ]),
                preg(4, "Para confirmar el diagnóstico de síndrome antifosfolípido obstétrico, ¿qué requisito serológico es indispensable?", [
                    ("Una sola medición limítrofe de anticardiolipina IgM durante el embarazo", False, "Los títulos transitorios o bajos no cumplen criterios de laboratorio para SAF."),
                    ("Presencia aislada de anticuerpos antinucleares 1:80 sin antifosfolípidos", False, "Los ANA no forman parte de los criterios diagnósticos serológicos del SAF."),
                    ("Positividad de anticoagulante lúpico únicamente posparto", False, "Requiere confirmación persistente en una segunda muestra para excluir falsos positivos transitorios."),
                    ("Al menos un criterio serológico persistente en dos determinaciones separadas >=12 semanas", True, "Evita sobrediagnóstico por elevaciones transitorias posinfecciosas o inflamatorias."),
                ]),
                preg(5, "¿Cuál es la terapia recomendada durante la gestación en una paciente con SAF obstétrico puro y tres pérdidas previas?", [
                    ("Aspirina en dosis baja más heparina de bajo peso molecular en dosis profiláctica", True, "Es el estándar basado en evidencia para reducir recurrencia de pérdida y complicaciones placentarias en SAF obstétrico."),
                    ("Inmunoglobulina intravenosa mensual sin anticoagulación", False, "Carece de respaldo como primera línea y no sustituye la heparina más aspirina."),
                    ("Warfarina oral continua durante todo el primer trimestre", False, "Es teratogénica (embriopatía warfarínica) y está contraindicada en gestación temprana."),
                    ("Prednisona 20 mg diarios asociada a infusión de intralípidos", False, "Aumenta riesgo infeccioso y metabólico sin mejorar la tasa de nacidos vivos."),
                ]),
                preg(6, "¿Cuál hallazgo histológico confirma endometritis crónica en el estudio de PGR o RIF seleccionado?", [
                    ("Presencia de pinopodos maduros en la fase lútea media", False, "Son estructuras epiteliales normales asociadas a la ventana de implantación."),
                    ("Infiltrado de células plasmáticas positivas para CD138 en el estroma", True, "La tinción inmunohistoquímica CD138 identifica de forma objetiva células plasmáticas características de endometritis crónica."),
                    ("Predominio de linfocitos CD56 brillantes alrededor de arterias espirales", False, "Corresponde a la población fisiológica normal de células NK uterinas."),
                    ("Ausencia de glucógeno intracelular en fase proliferativa temprana", False, "Es un hallazgo esperado bajo estímulo estrogénico antes de la ovulación."),
                ]),
                preg(7, "¿En qué escenario clínico demostró beneficio la progesterona vaginal micronizada 400 mg cada 12 horas en el ensayo PRISM?", [
                    ("En todas las nuligestas asintomáticas con embarazo confirmado por laboratorio", False, "No existe indicación de progesterona universal sin factores de riesgo ni sangrado."),
                    ("En pacientes con antecedente de cesárea previa y sin sangrado actual", False, "La cicatriz uterina no constituye indicación para suplementación con progesterona."),
                    ("En mujeres con >=3 pérdidas previas que presentan sangrado en el primer trimestre", True, "El análisis de subgrupos preespecificado mostró mayor tasa de nacidos vivos en este perfil."),
                    ("Como sustituto de la heparina en pacientes con SAF obstétrico confirmado", False, "No sustituye la terapia antitrombótica en SAF."),
                ]),
                preg(8, "En una pareja joven con PGR idiopática tras completar los cinco pilares negativos, ¿cuál es el pronóstico aproximado de nacido vivo en el próximo embarazo?", [
                    ("Inferior a 10 % sin inmunoterapia alogénica", False, "Falso; la inmunoterapia alogénica carece de eficacia y no es necesaria."),
                    ("Entre 20 % y 25 % únicamente con fertilización in vitro", False, "Subestima drásticamente el pronóstico natural en PGR inexplicada."),
                    ("Cercano a 100 % si se indica prednisona empírica", False, "Ningún tratamiento garantiza 100 % y los corticoides añaden toxicidad innecesaria."),
                    ("Entre 60 % y 75 % con seguimiento obstétrico temprano y apoyo emocional", True, "La consejería honesta basada en el buen pronóstico acumulativo es un pilar clave de manejo."),
                ]),
            ],
            "caso": {
                "titulo": "Estudio racional de pérdida gestacional recurrente",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 33 años con dos pérdidas clínicas confirmadas (8 y 9 semanas), ciclos regulares e IMC de 24 kg/m2. Su última ecografía mostró cavidad sin estudiar en 3D y niega trombosis previa. ¿Cuál es el primer paso diagnóstico correcto?",
                        "opciones": [
                            {"t": "Explicar que aún no cumple criterio porque necesita tres pérdidas consecutivas", "ok": False, "ir": "n1", "fb": "Tanto ESHRE 2023 como ASRM 2026 permiten iniciar estudio desde dos pérdidas clínicas documentadas."},
                            {"t": "Iniciar estudio estructurado con ecografía 3D, TSH/anti-TPO, HbA1c y panel SAF", "ok": True, "ir": "n2", "fb": "Correcto. Cubre los pilares tratables de mayor rendimiento evitando paneles no validados."},
                            {"t": "Solicitar células NK periféricas, trombofilias hereditarias y prueba de receptividad", "ok": False, "ir": "n1", "fb": "Estas pruebas carecen de recomendación rutinaria y generan sobrediagnóstico y costos innecesarios."},
                        ],
                    },
                    "n2": {
                        "texto": "La ecografía 3D coronal es normal, TSH 1.9 mUI/L con anti-TPO positivos y HbA1c 5.2 %. El anticoagulante lúpico resulta positivo hoy y se confirma nuevamente 14 semanas después. ¿Cuál es la conducta preconcepcional y al confirmar embarazo?",
                        "opciones": [
                            {"t": "Indicar levotiroxina empírica más prednisona oral desde hoy", "ok": False, "ir": "n2", "fb": "En eutiroideas anti-TPO+ la levotiroxina no mejora nacidos vivos y la prednisona es perjudicial."},
                            {"t": "Indicar solo ácido fólico y conducta expectante sin antitrombóticos", "ok": False, "ir": "n2", "fb": "Un anticoagulante lúpico persistentemente positivo con historial compatible requiere profilaxis antitrombótica."},
                            {"t": "Vigilar TSH sin levotiroxina e iniciar AAS baja preconcepcional más HBPM profiláctica al embarazarse", "ok": True, "ir": "n3", "fb": "Exacto. Combina el manejo basado en evidencia del SAF obstétrico con vigilancia tiroidea racional."},
                        ],
                    },
                    "n3": {
                        "texto": "Llega embarazada a la semana 12+2 con vitalidad normal. Además del SAF obstétrico, presenta alto riesgo de preeclampsia. ¿Qué ajuste de dosis de aspirina y vigilancia realizas?",
                        "opciones": [
                            {"t": "Optimizar AAS a 150 mg/noche desde semana 12 hasta semana 36 según guía nacional/FIGO", "ok": True, "ir": "fin", "fb": "Correcto. En alto riesgo de preeclampsia GPC-IMSS-028-22, FIGO e ISSHP recomiendan 150 mg/noche entre semanas 12 (<16) y 36 (ACOG/USPSTF usan 81 mg)."},
                            {"t": "Suspender HBPM y cambiar a warfarina oral en semana 12", "ok": False, "ir": "n3", "fb": "No debe suspenderse la HBPM ni sustituirse por warfarina en SAF obstétrico."},
                            {"t": "Agregar ibuprofeno 400 mg diarios para mejorar perfusión placentaria", "ok": False, "ir": "n3", "fb": "Los AINEs no previenen preeclampsia y deben evitarse desde la semana 20 (alerta FDA 2020) y están contraindicados >30 semanas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Aplicaste los criterios contemporáneos de PGR (>=2 pérdidas), evitaste pruebas hereditarias e inmunoterapias innecesarias, trataste el SAF obstétrico con AAS y HBPM profiláctica, y ajustaste la prevención de preeclampsia a partir de la semana 12.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESHRE Guideline: Recurrent Pregnancy Loss (2022/2023 update, Hum Reprod Open)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/36873081/"},
                {"nombre": "ASRM Committee Opinion: Recurrent pregnancy loss (Fertil Steril)", "anio": 2026, "url": "https://pubmed.ncbi.nlm.nih.gov/42062119/"},
                {"nombre": "ESHRE Good Practice Recommendations on Recurrent Implantation Failure (Hum Reprod Open)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37332387/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b5-tecnicas-reproduccion-asistida",
            "numero": 2,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Técnicas de reproducción asistida de baja y alta complejidad",
            "subtitulo": "Selección escalonada entre inseminación intrauterina (IIU), fertilización in vitro (FIV) e ICSI, predicción de reserva ovárica, protocolos de estimulación ovárica controlada (antagonista GnRH frente a agonista largo y PPOS), disparo final seguro, laboratorio de blastocisto y transferencia única electiva",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo escalonado de técnicas de reproducción asistida: criterios de IIU con estimulación suave, protocolos de estimulación controlada en FIV, comparación FIV convencional frente a ICSI, clasificación de blastocisto y eSET",
            "preguntaInicial": "Pareja con infertilidad inexplicable de dos años y reserva ovárica alta (AMH 4.6 ng/mL, recuento folicular antral de 24); tras fallar tres ciclos de IIU con letrozol, ¿qué protocolo de estimulación ovárica controlada, qué fármaco de disparo final y cuántos embriones planeas transferir en su primer ciclo de FIV?",
            "resumen": {
                "intro": "Las técnicas de reproducción asistida (TRA) comprenden procedimientos de baja complejidad, como la inseminación intrauterina (IIU), y de alta complejidad, como la fertilización in vitro (FIV) convencional y la inyección intracitoplasmática de espermatozoides (ICSI). Para el residente de tercer año de Ginecología y Obstetricia, dominar la selección basada en evidencia de cada técnica, ajustar la estimulación ovárica controlada según la reserva ovárica, elegir el protocolo de supresión y el disparo más seguros y promover la transferencia única electiva constituyen pilares esenciales para maximizar nacidos vivos con mínima morbilidad materna y neonatal.",
                "secciones": [
                    {
                        "titulo": "Inseminación intrauterina (IIU): indicaciones, preparación y límites",
                        "rotulos": [
                            "Candidatas y requisito espermático TEM",
                            "Estimulación suave y criterios de cancelación",
                            "Sincronización del disparo e inseminación",
                            "Número óptimo de ciclos antes de FIV",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b5-svg-tra-iiu-fiv-icsi",
                            "Esquema operativo de selección entre IIU, FIV e ICSI, protocolos con antagonista de GnRH, disparo seguro y transferencia embrionaria única electiva.",
                        ),
                        "puntos": [
                            "La inseminación intrauterina es el procedimiento de baja complejidad de elección en infertilidad inexplicable, disfunción ovulatoria refractaria a coito programado, factor cervical y factor masculino leve. Exige al menos una trompa uterina permeable demostrada y una recuperación espermática poscapacitación (total de espermatozoides móviles progresivos, TEM) generalmente superior a cinco a diez millones; por debajo de ese umbral, la probabilidad por ciclo cae y conviene escalar directamente a alta complejidad.",
                            "La guía ASRM 2020 de infertilidad inexplicable recomienda asociar estimulación ovárica controlada suave para potenciar la tasa de éxito. Los agentes orales de primera línea son letrozol (2.5 a 5 mg diarios del día 3 al 7) o citrato de clomifeno (50 a 100 mg diarios), porque ofrecen eficacia similar a las gonadotropinas con menor riesgo de embarazo múltiple. Con gonadotropinas deben aplicarse dosis bajas y cancelar si desarrollan más de dos o tres folículos maduros mayores de 14 a 16 mm.",
                            "La capacitación espermática en laboratorio mediante lavado y gradientes de densidad separa el plasma seminal, elimina prostaglandinas y selecciona espermatozoides móviles y morfológicamente aptos. La maduración final se induce con gonadotropina coriónica humana (hCG) al alcanzar un folículo dominante de 18 mm o más, ejecutando la IIU entre treinta y cuatro y treinta y seis horas después, o a las veinticuatro horas de detectar un pico espontáneo de hormona luteinizante.",
                            "Las tasas acumulativas más altas en IIU ocurren durante los primeros tres a cuatro ciclos consecutivos; insistir más allá del cuarto intento en mujeres mayores de treinta y cinco años reduce la relación costo-efectividad y consume tiempo reproductivo valioso. Por tanto, tras tres o cuatro ciclos fallidos de IIU con estimulación oral (o antes en edad avanzada, reserva disminuida o factor tubárico bilateral), la transición oportuna hacia FIV ofrece mayor probabilidad por transferencia.",
                        ],
                    },
                    {
                        "titulo": "Evaluación de la reserva ovárica e individualización de la estimulación",
                        "rotulos": [
                            "Biomarcadores AMH y recuento antral",
                            "Criterios Poseidon de baja respuesta",
                            "Selección de gonadotropinas y dosis inicial",
                            "Vigilancia ecográfica y hormonal",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Regulación del eje hipotálamo-hipófisis-ovario y fundamentos endocrinos de la supresión hipofisaria, gonadotropinas y disparo ovulatorio en reproducción asistida.",
                        ),
                        "puntos": [
                            "La hormona antimülleriana (AMH) sérica y el recuento de folículos antrales (RFA) por ecografía transvaginal basal constituyen los mejores predictores cuantitativos de la respuesta ovárica a las gonadotropinas, aunque no predicen por sí solos la calidad ovocitaria ni la probabilidad exacta de embarazo espontáneo. Valores de AMH menores de 1.1 ng/mL o RFA menor de 5 a 7 definen baja respuesta esperada, mientras que AMH mayor de 3.4 ng/mL o RFA superior a 16 a 20 alertan hiperrespuesta.",
                            "La estratificación Poseidon clasifica a las pacientes con pronóstico subóptimo integrando edad materna (menor o mayor de treinta y cinco años), marcadores de reserva (AMH y RFA) y número previo de ovocitos recuperados. Diferencia a las bajas respondedoras inesperadas (grupos uno y dos, con buena reserva pero escasa respuesta) de las esperadas (grupos tres y cuatro, con reserva comprometida), permitiendo personalizar dosis, tipo de gonadotropina y número estimado de ciclos para obtener un blastocisto euploide.",
                            "La estimulación ovárica controlada emplea hormona foliculoestimulante recombinante (rFSH), gonadotropina menopáusica humana (hMG, que aporta actividad LH/hCG) o corifolitropina alfa de acción prolongada. En mujeres normorespondedoras las dosis iniciales oscilan entre 150 y 225 UI diarias; en hiperrespondedoras se reducen a 100 a 150 UI para prevenir complicaciones, mientras que en bajas respondedoras no existe beneficio demostrado de superar 300 UI diarias de FSH según la guía ESHRE.",
                            "El seguimiento combina ecografías transvaginales seriadas y mediciones de estradiol sérico (más progesterona basal y el día del disparo). Una elevación prematura de progesterona mayor de 1.5 ng/mL el día del disparo se asocia con desfase endometrial y menor implantación en ciclo fresco, constituyendo una indicación sólida para vitrificar todos los embriones y planear una transferencia diferida en un ciclo posterior.",
                        ],
                    },
                    {
                        "titulo": "Protocolos de supresión hipofisaria y disparo de maduración final",
                        "rotulos": [
                            "Antagonista de GnRH como estándar",
                            "Agonista largo y protocolo PPOS",
                            "Disparo hCG frente a agonista GnRH",
                            "Soporte de fase lútea diferenciado",
                        ],
                        "puntos": [
                            "El protocolo con antagonista de GnRH (cetrorelix o ganirelix, iniciado de forma fija en el día cinco o seis, o flexible cuando el folículo líder alcanza 12 a 14 mm) es el esquema preferido en la mayoría de los ciclos según ESHRE. Requiere menos días de inyecciones, menor dosis total de gonadotropinas, tasas equivalentes de nacidos vivos y reduce sustancialmente el síndrome de hiperestimulación ovárica (SHO) al habilitar un disparo alternativo sin hCG.",
                            "El protocolo largo con agonista de GnRH (iniciado en la fase lútea media del ciclo previo) logra una supresión profunda y sincronía folicular homogénea, aunque alarga el tratamiento y eleva el riesgo de SHO porque obliga a utilizar hCG como disparo final. Una alternativa reciente en ciclos sin transferencia fresca es la estimulación suprimida con progestinas (PPOS, medroxiprogesterona o progesterona oral), económica y eficaz para frenar el pico prematuro de LH en criopreservación total o donación.",
                            "El disparo de maduración final desencadena la reanudación de la meiosis ovocitaria treinta y cuatro a treinta y seis horas antes de la captura folicular. La hCG recombinante o urinaria imita el pico de LH pero persiste varios días en circulación, estimulando VEGF y desencadenando SHO. En ciclos con antagonista y alto riesgo de hiperrespuesta, el disparo con agonista de GnRH (triptorelina 0.2 mg o leuprolida) induce un pico fisiológico endógeno breve de LH y FSH que prácticamente elimina el SHO.",
                            "Cuando se usa disparo con agonista de GnRH, la luteólisis acelerada hace deficiente el soporte lúteo estándar, por lo que la estrategia más segura es congelar todos los embriones y transferir en diferido. Si se desea transferencia fresca en pacientes de riesgo intermedio, se emplea soporte lúteo intensificado o disparo dual (agonista más dosis mínima de hCG, por ejemplo 1,000 a 1,500 UI). En ciclos frescos convencionales se mantiene progesterona vaginal hasta la semana ocho a doce.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 29 años en ciclo con antagonista de GnRH presenta 22 folículos mayores de 11 mm, estradiol de 4,300 pg/mL y progesterona de 1.9 ng/mL el día del disparo. ¿Qué decisión de disparo y transferencia adoptas?",
                            "respuesta": "Está contraindicado disparar con dosis estándar de hCG y realizar transferencia en fresco tanto por alto riesgo de SHO severo como por desfase endometrial secundario a progesterona elevada (>1.5 ng/mL). Se administra disparo exclusivo con agonista de GnRH (triptorelina 0.2 mg), se inicia cabergolina profiláctica, se vitrifican todos los embriones resultantes (estrategia congelar todo) y se planifica transferencia diferida.",
                        },
                    },
                    {
                        "titulo": "Captura folicular, FIV convencional frente a ICSI y andrología",
                        "rotulos": [
                            "Técnica de aspiración folicular ecoguiada",
                            "Criterios estrictos para ICSI (ASRM 2020)",
                            "Manejo de factor masculino grave",
                            "Fecundación normal y pronúcleos",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Principios de ultrasonido transvaginal guiado en tiempo real para monitorización folicular, aspiración ovocitaria segura y transferencia embrionaria atraumática.",
                        ),
                        "puntos": [
                            "La captura folicular se realiza entre treinta y cuatro y treinta y seis horas tras el disparo bajo sedación intravenosa ligera y guía ecográfica transvaginal. Se identifican y respetan los vasos ilíacos y uterinos mediante Doppler color si existe duda anatómica, manteniendo presión de aspiración constante y punciones mínimas de la cápsula ovárica para prevenir hemoperitoneo, lesión intestinal o infección pélvica.",
                            "En la FIV convencional se coincuban los ovocitos rodeados de su cúmulo con decenas de miles de espermatozoides capacitados. La ICSI consiste en denudar enzimáticamente el cúmulo e inyectar un solo espermatozoide vivo en el citoplasma de cada ovocito maduro en metafase II. La opinión ASRM/SART 2020 subraya que la ICSI no aumenta las tasas de nacido vivo en infertilidad inexplicable, edad materna avanzada aislada ni baja respuesta ovocitaria sin factor masculino.",
                            "Las indicaciones sólidas de ICSI incluyen factor masculino severo (oligoastenozoospermia grave, concentración menor de cinco millones por mililitro o morfología extremadamente baja), falla previa total o casi total de fertilización en FIV convencional, uso de espermatozoides obtenidos quirúrgicamente del epidídimo o testículo (PESA, TESA o micro-TESE en azoospermia) y fertilización de ovocitos previamente vitrificados cuya zona pelúcida se ha endurecido.",
                            "Entre dieciséis y dieciocho horas después de la inseminación o microinyección se evalúa la fecundación normal: presencia de dos pronúcleos y dos corpúsculos polares (cigoto 2PN). Los cigotos monopronucleares o multipronucleares (3PN) se descartan por alto riesgo de triploidía o poliploidía. Los incubadores continuos con registro fotográfico secuencial (time-lapse) facilitan el seguimiento sin perturbar temperatura ni pH, aunque no han demostrado superioridad indiscutible sobre cultivo convencional moderno.",
                        ],
                    },
                    {
                        "titulo": "Cultivo a blastocisto, clasificación Gardner y prueba genética preimplantacional",
                        "rotulos": [
                            "Ventajas del cultivo hasta día cinco o seis",
                            "Escala morfológica de Gardner",
                            "PGT-A, PGT-M y PGT-SR",
                            "Vitrificación y preparación endometrial",
                        ],
                        "puntos": [
                            "El cultivo embrionario extendido hasta etapa de blastocisto (días cinco a seis de desarrollo) permite que el genoma embrionario se active por completo en el día tres y favorece la autoselección de embriones con mayor potencial implantatorio frente a la transferencia en estadio de división (día tres). Esta ventaja reduce el número de embriones necesarios por transferencia, aunque implica mayor riesgo de cancelar ciclos si ningún embrión alcanza blastocisto en bajas respondedoras.",
                            "La clasificación morfológica de Gardner evalúa tres componentes: grado de expansión y eclosión (escala uno a seis, siendo cuatro expandido y cinco o seis eclosionando), calidad de la masa celular interna que origina el embrión (letras A, B o C) y calidad del trofoectodermo que dará origen a la placenta (letras A, B o C). Un blastocisto 4AA o 4AB ofrece excelente probabilidad de implantación clínica.",
                            "La prueba genética preimplantacional mediante biopsia de cinco a diez células del trofoectodermo y vitrificación posterior se subdivide en PGT-M (enfermedades monogénicas conocidas como fibrosis quística o atrofia muscular), PGT-SR (reordenamientos estructurales en portadores de translocaciones) y PGT-A (cribado de aneuploidías). El PGT-A no se indica universalmente en pacientes jóvenes de buen pronóstico porque no siempre eleva la tasa acumulativa de nacidos vivos por punción.",
                            "La vitrificación emplea altas concentraciones de crioprotectores y enfriamiento ultrarrápido para impedir la formación de cristales de hielo intracelular, alcanzando supervivencias superiores al noventa y cinco por ciento. La transferencia embrionaria congelada puede programarse en ciclo natural o modificado (menor riesgo de preeclampsia y trastornos hipertensivos al conservar cuerpo lúteo) o en ciclo artificial sustituido con estrógenos y progesterona vaginal o intramuscular cuando la paciente es anovulatoria.",
                        ],
                    },
                    {
                        "titulo": "Transferencia embrionaria única electiva y seguridad materno-fetal",
                        "rotulos": [
                            "Guía ASRM 2021 de límite de embriones",
                            "Técnica de transferencia ecoguiada",
                            "Riesgo obstétrico y preeclampsia",
                            "Indicadores de calidad en un centro TRA",
                        ],
                        "puntos": [
                            "La guía conjunta ASRM/SART 2021 promueve categóricamente la gestación única como estándar de oro para reducir mortalidad perinatal, parto pretérmino y morbilidad materna asociada al embarazo múltiple. En cualquier grupo etario se recomienda transferir exclusivamente un solo embrión cuando se ha comprobado que es euploide (PGT-A normal). También se indica transferencia única electiva (eSET) en pacientes menores de treinta y cinco años con buen pronóstico y blastocisto de alta calidad.",
                            "La transferencia embrionaria se practica sin anestesia bajo guía ecográfica transabdominal con vejiga parcialmente llena para rectificar el ángulo cervicouterino. Se retira suavemente el moco cervical, se introduce un catéter blando y se deposita el embrión en una gota mínima de medio a uno o uno punto cinco centímetros del fondo uterino, evitando tocar el fondo para prevenir contracciones miometriales expulsivas y sangrado endometrial.",
                            "Los embarazos concebidos mediante TRA, en particular tras donación ovocitaria o ciclos artificiales sin cuerpo lúteo, exhiben mayor riesgo de preeclampsia, restricción del crecimiento fetal y hemorragia posparto. En pacientes con alto riesgo placentario debe considerarse profilaxis con ácido acetilsalicílico 150 mg por la noche desde la semana 12 (<16) hasta la semana 36 según GPC-IMSS-028-22, FIGO e ISSHP (ACOG y USPSTF emplean 81 mg).",
                            "El éxito integral de un programa de reproducción asistida no se mide únicamente por la tasa de prueba positiva de embarazo, sino por la tasa acumulativa de nacido vivo sano y único por ciclo iniciado, junto con tasas mínimas de SHO grave, gestación múltiple y embarazo ectópico. Asimismo, toda mujer embarazada tras TRA requiere seguimiento temprano por ultrasonido para confirmar localización intrauterina y evaluar anexos de forma sistemática.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa de técnicas de reproducción asistida",
                    "columnas": ["Técnica", "Indicaciones principales", "Protocolo / laboratorio clave", "Meta de seguridad"],
                    "filas": [
                        ["IIU", "Infertilidad inexplicable, factor masculino leve (TEM >5–10 M)", "Letrozol/clomifeno; hCG si folículo >=18 mm", "Cancelar si >2–3 folículos maduros; máx. 3–4 ciclos"],
                        ["FIV convencional", "Factor tubárico bilateral, falla de IIU, endometriosis", "Antagonista GnRH; coincubación ovocito-espermatozoide", "eSET en buen pronóstico; congelar todo si riesgo SHO"],
                        ["ICSI", "Factor masculino severo, falla previa FIV, ovocito vitrificado", "Denudación + inyección directa de espermatozoide", "No usar de rutina en infertilidad no masculina"],
                        ["PGT-M / PGT-SR / PGT-A", "Monogénica, translocación parental, aneuploidía selectiva", "Biopsia trofoectodermo día 5–6 + vitrificación", "Transferir siempre 1 solo embrión euploide"],
                    ],
                },
                "banderas_rojas": [
                    "Crecimiento de más de tres folículos mayores de 14–16 mm en un ciclo de IIU: cancelar inseminación y contraindicar relaciones sin protección por alto riesgo de embarazo múltiple de alto orden.",
                    "Estradiol >3,500–4,000 pg/mL o >=18–20 folículos >=11 mm el día del disparo en FIV: evitar disparo con hCG estándar, usar agonista GnRH y congelar todos los embriones.",
                    "Progesterona >1.5 ng/mL el día del disparo: diferir transferencia embrionaria por desfase de ventana de implantación endometrial.",
                    "Indicación rutinaria de ICSI en parejas con semen normal o transferencia de dos o más embriones euploides: prácticas contrarias a las guías ASRM 2020 y 2021.",
                    "Dolor abdominal progresivo, hipotensión o sangrado vaginal tras captura folicular: sospechar hemoperitoneo pospunción y evaluar de inmediato con ultrasonido y hemoglobina.",
                ],
                "perlas": [
                    "En infertilidad inexplicable, tres a cuatro ciclos de IIU con estimulación oral constituyen el tratamiento inicial antes de escalar a FIV.",
                    "La AMH y el recuento folicular antral predicen cantidad de ovocitos recuperables, pero la edad materna sigue siendo el mejor predictor de euploidía embrionaria.",
                    "El protocolo con antagonista de GnRH permite sustituir la hCG por un disparo con agonista de GnRH, clave para erradicar casi por completo el SHO temprano severo.",
                    "Según ASRM 2020, la ICSI no mejora tasas de nacido vivo cuando no existe factor masculino ni falla previa de fecundación.",
                    "La clasificación de Gardner evalúa expansión (1–6), masa celular interna (A–C) y trofoectodermo (A–C); un embrión 4AA refleja alta capacidad implantatoria.",
                    "La transferencia de un ciclo natural modificado conserva el cuerpo lúteo y reduce el riesgo de preeclampsia respecto al ciclo artificial sustituido.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema revisaremos cómo escalar racionalmente de la reproducción asistida de baja complejidad hacia la fertilización in vitro e ICSI, optimizando eficacia y seguridad desde la selección del protocolo hasta la transferencia.",
                "puentes": [
                    "Partimos de la inseminación intrauterina: sus requisitos tubáricos y seminales, la estimulación oral suave y cuándo detenerse para avanzar a FIV.",
                    "Después abordamos cómo la AMH, el recuento folicular antral y la clasificación Poseidon guían la dosis inicial de gonadotropinas.",
                    "En seguida comparamos antagonista frente a agonista largo y PPOS, destacando el valor preventivo del disparo con agonista de GnRH.",
                    "Entramos ahora al laboratorio: captura folicular segura y las indicaciones estrictas que separan a la FIV convencional de la ICSI.",
                    "Revisamos luego el cultivo a blastocisto con escala de Gardner, la prueba genética preimplantacional y la vitrificación embrionaria.",
                    "Concluimos con la transferencia única electiva de ASRM 2021 y la vigilancia placentaria temprana de los embarazos logrados mediante TRA.",
                ],
                "cierre": "El mejor indicador en TRA no es solo embarazar, sino lograr un recién nacido vivo único y sano sin complicar a la madre. Continúen con las tarjetas y el caso clínico antes de pasar a complicaciones de la TRA.",
            },
            "tarjetas": [
                card("¿Qué umbral mínimo de espermatozoides móviles progresivos poscapacitación (TEM) suele exigirse para IIU?", "Generalmente >5 a 10 millones de espermatozoides móviles progresivos; cifras menores reducen mucho la eficacia y orientan a FIV/ICSI."),
                card("¿Cuántos ciclos de IIU con estimulación oral se recomiendan antes de pasar a FIV en infertilidad inexplicable?", "Tres a cuatro ciclos según la guía ASRM 2020; después conviene escalar a fertilización in vitro."),
                card("¿Qué criterio obliga a cancelar un ciclo de IIU estimulado por riesgo de múltiple?", "Desarrollo de más de 2 a 3 folículos maduros (>=14–16 mm), especialmente en pacientes jóvenes."),
                card("¿Qué predicen la AMH y el recuento folicular antral en un ciclo de FIV?", "Predicen cantidad de ovocitos recuperables (respuesta ovárica), no directamente calidad cromosómica ni fertilidad natural aislada."),
                card("¿Qué ventaja crítica ofrece el protocolo con antagonista de GnRH frente al agonista largo?", "Permite emplear un disparo final con agonista de GnRH y estrategia congelar todo, reduciendo drásticamente el riesgo de SHO."),
                card("¿Qué nivel de progesterona el día del disparo sugiere diferir la transferencia embrionaria en fresco?", "Progesterona >1.5 ng/mL, asociada a desfase endometrial y menor implantación en ciclo fresco."),
                card("¿A cuántas horas del disparo ovulatorio se programa la captura folicular transvaginal?", "Entre 34 y 36 horas posteriores al disparo con hCG o agonista de GnRH."),
                card("Según ASRM 2020, ¿está indicada la ICSI de rutina en infertilidad inexplicable o edad materna avanzada?", "No; no mejora la tasa de nacidos vivos sin factor masculino, falla previa de fertilización u ovocitos vitrificados."),
                card("¿Qué define una fecundación normal evaluada 16–18 horas pos-FIV/ICSI?", "Presencia de dos pronúcleos y dos corpúsculos polares (cigoto 2PN); los 3PN se descartan por triploidía."),
                card("¿Qué evalúan el número y las dos letras de la clasificación Gardner (ej. 4AA)?", "Número (1–6): expansión y eclosión; primera letra (A–C): masa celular interna; segunda letra (A–C): trofoectodermo."),
                card("¿Cuántos embriones euploides recomienda transferir ASRM 2021 independientemente de la edad materna?", "Siempre un solo embrión euploide (eSET) para evitar embarazo múltiple y morbilidad perinatal."),
                card("¿Qué ventaja obstétrica ofrece la transferencia congelada en ciclo natural modificado frente al artificial?", "Conserva el cuerpo lúteo y secreción de relaxina, asociándose con menor riesgo de preeclampsia y trastornos hipertensivos."),
            ],
            "preguntas": [
                preg(1, "En una pareja de 30 años con infertilidad inexplicable, trompas permeables y TEM poscapacitación de 18 millones, ¿cuál es el manejo inicial recomendado por ASRM 2020?", [
                    ("Indicar FIV con ICSI y PGT-A desde el primer mes", False, "No es costo-efectivo ni necesario como primera línea ante pronóstico favorable."),
                    ("Realizar 3 a 4 ciclos de IIU combinada con letrozol o clomifeno", True, "Es la recomendación de primera línea basada en evidencia con bajo riesgo de gestación múltiple."),
                    ("Administrar seis ciclos de gonadotropinas en dosis altas con relaciones dirigidas", False, "Eleva sustancialmente el riesgo de embarazo múltiple de alto orden sin justificación."),
                    ("Indicar laparoscopía exploradora de rutina aunque no haya síntomas", False, "No mejora tasas de embarazo en ausencia de sospecha de endometriosis o factor tubárico."),
                ]),
                preg(2, "¿Cuál es la principal razón para preferir el protocolo antagonista de GnRH sobre el agonista largo en una paciente con SOP y AMH de 5.2 ng/mL?", [
                    ("Aumenta tres veces el número de embriones euploides obtenidos", False, "La tasa de euploidía depende principalmente de la edad materna, no del análogo GnRH."),
                    ("No requiere ultrasonido ni medición de estradiol durante la estimulación", False, "Todos los ciclos de FIV requieren monitoreo folicular estricto."),
                    ("Permite disparar la maduración final con agonista de GnRH en lugar de hCG", True, "Esto disminuye de forma marcada la activación prolongada de VEGF y el riesgo de SHO severo."),
                    ("Permite transferir embriones frescos sin importar el nivel de progesterona", False, "El desfase endometrial por progesterona elevada aplica independientemente del protocolo."),
                ]),
                preg(3, "En el día del disparo de un ciclo de FIV, una paciente registra estradiol de 3,900 pg/mL y progesterona de 2.0 ng/mL. ¿Qué conducta es la más segura?", [
                    ("Disparar con hCG 10,000 UI y transferir dos blastocistos en día 5", False, "Comporta riesgo extremo de SHO grave y menor implantación por progesterona elevada."),
                    ("Administrar disparo dual con doble dosis de hCG", False, "Agravaría el riesgo de hiperestimulación ovárica."),
                    ("Suspender toda vigilancia y esperar ovulación espontánea", False, "Se perdería el ciclo completo de manera innecesaria sin aprovechar la opción segura de vitrificación."),
                    ("Disparar con agonista de GnRH y vitrificar todos los embriones (congelar todo)", True, "Protege contra el SHO temprano y evita una transferencia fresca en un endometrio desfasado."),
                ]),
                preg(4, "Según ASRM/SART 2020, ¿en cuál de los siguientes escenarios SÍ existe indicación sólida de ICSI?", [
                    ("Azoospermia obstructiva con espermatozoides recuperados mediante PESA/TESE", True, "Las muestras quirúrgicas testiculares o epididimarias tienen baja concentración y motilidad, requiriendo ICSI."),
                    ("Infertilidad inexplicable con espermatobioscopía completamente normal", False, "Los ensayos no demuestran ventaja de ICSI sobre FIV convencional."),
                    ("Mujer de 39 años con semen normal y sin ciclos previos", False, "La edad avanzada aislada no constituye indicación rutinaria de ICSI."),
                    ("Presencia de cuatro folículos en una paciente sin factor masculino", False, "La baja respuesta no justifica ICSI rutinaria ante parámetros seminales normales."),
                ]),
                preg(5, "¿Qué representa el estadio '4AB' en la clasificación morfológica de blastocisto de Gardner?", [
                    ("Embrión en día tres con cuatro células y fragmentación leve", False, "La clasificación Gardner aplica únicamente a blastocistos en días 5–6."),
                    ("Blastocisto expandido (4), masa celular interna excelente (A) y trofoectodermo bueno (B)", True, "Indica un blastocisto de muy buena calidad con elevado potencial implantatorio."),
                    ("Embrión triploide descartado tras 18 horas de inseminación", False, "Los embriones anormales se identifican en etapa 3PN, no con Gardner."),
                    ("Blastocisto completamente eclosionado con masa celular deficiente", False, "El grado 6 corresponde a eclosionado y la letra A denota la mejor calidad de MCI."),
                ]),
                preg(6, "¿Cuál es la principal diferencia entre PGT-M y PGT-A?", [
                    ("PGT-M estudia enfermedades monogénicas específicas y PGT-A evalúa aneuploidías cromosómicas", True, "PGT-M detecta mutaciones hereditarias conocidas; PGT-A evalúa el número total de cromosomas."),
                    ("PGT-M se realiza en semen y PGT-A en sangre materna", False, "Ambas se realizan sobre biopsia de trofoectodermo del blastocisto."),
                    ("PGT-A se recomienda siempre en mujeres menores de 30 años", False, "Su uso rutinario en buen pronóstico joven no ha demostrado mejorar la tasa acumulativa por ciclo."),
                    ("PGT-M reemplaza la necesidad de confirmar la implantación por ultrasonido", False, "Siempre se requiere control gestacional temprano y seguimiento prenatal."),
                ]),
                preg(7, "¿Qué recomendación emite ASRM/SART 2021 para la transferencia de embriones comprobados como euploides?", [
                    ("Transferir dos embriones en mayores de 38 años para compensar la edad", False, "Una vez confirmada la euploidía, la tasa de implantación es alta en cualquier edad."),
                    ("Transferir tres embriones si la pareja tuvo una falla previa", False, "Incrementa inaceptablemente el riesgo de embarazo múltiple de alto orden."),
                    ("Transferir un único embrión euploide independientemente de la edad materna", True, "Maximiza la probabilidad de recién nacido único sano evitando gestación múltiple."),
                    ("Transferir un blastocisto fresco y uno congelado simultáneamente", False, "Carece de respaldo y duplica el riesgo de embarazo gemelar."),
                ]),
                preg(8, "¿Por qué el ciclo de transferencia embrionaria natural modificado reduce el riesgo de preeclampsia frente al ciclo artificial sustituido?", [
                    ("Porque utiliza dosis altas de estrógenos sintéticos durante todo el trimestre", False, "Los estrógenos exógenos elevados corresponden al ciclo artificial, no al natural."),
                    ("Porque evita por completo la secreción de progesterona endógena", False, "Al contrario, requiere función luteal activa o suplementación fisiológica."),
                    ("Porque requiere antibióticos profilácticos durante ocho semanas", False, "No se administran antibióticos prolongados en la preparación endometrial."),
                    ("Porque conserva el cuerpo lúteo y sus factores vasoactivos fisiológicos como la relaxina", True, "El cuerpo lúteo favorece la adaptación cardiovascular y remodelación placentaria materna."),
                ]),
            ],
            "caso": {
                "titulo": "Planeación de FIV en paciente con alta reserva ovárica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 31 años con SOP, infertilidad primaria y tres ciclos previos fallidos de IIU con letrozol. Tiene AMH de 4.8 ng/mL, RFA de 26 y espermatobioscopía normal. ¿Qué protocolo de estimulación y dosis inicial indicas?",
                        "opciones": [
                            {"t": "Agonista largo de GnRH con 300 UI diarias de rFSH", "ok": False, "ir": "n1", "fb": "Dosis excesiva y protocolo que impide usar disparo agonista; dispara el riesgo de SHO severo."},
                            {"t": "Antagonista de GnRH con dosis baja individualizada (125–150 UI de rFSH)", "ok": True, "ir": "n2", "fb": "Correcto. Optimiza respuesta segura en hiperrespondedora y habilita disparo con agonista de GnRH."},
                            {"t": "Cuarto a octavo intento adicional de IIU sin cambios", "ok": False, "ir": "n1", "fb": "Insistir más allá de 3–4 ciclos de IIU reduce rendimiento y retrasa la FIV indicada."},
                        ],
                    },
                    "n2": {
                        "texto": "Al día 10 de estimulación presenta 20 folículos >=12 mm, tres de ellos de 18–19 mm y estradiol de 4,100 pg/mL. ¿Qué disparo de maduración y técnica de fertilización eliges?",
                        "opciones": [
                            {"t": "Disparo con hCG 10,000 UI e ICSI rutinaria", "ok": False, "ir": "n2", "fb": "La hCG estándar expone a SHO grave y el semen normal no exige ICSI rutinaria."},
                            {"t": "Disparo con agonista de GnRH (triptorelina 0.2 mg) y FIV convencional", "ok": True, "ir": "n3", "fb": "Exacto. Minimiza SHO y aplica ASRM 2020 evitando ICSI innecesaria ante factor masculino normal."},
                            {"t": "Cancelar la captura y suspender todo seguimiento", "ok": False, "ir": "n2", "fb": "No hace falta perder el ciclo cuando se dispone de disparo agonista y estrategia congelar todo."},
                        ],
                    },
                    "n3": {
                        "texto": "Se vitrifican cuatro blastocistos de excelente calidad (4AA y 4AB). Un mes después se prepara en ciclo natural modificado con un embrión 4AA. ¿Cuántos embriones transfieres y qué recomendación das si logra gestar?",
                        "opciones": [
                            {"t": "Transferir un solo blastocisto (eSET) y confirmar localización intrauterina y anexos temprano", "ok": True, "ir": "fin", "fb": "Correcto. Aplica ASRM 2021 para evitar gestación múltiple y asegura tamizaje precoz de ectópico o heterotópico."},
                            {"t": "Transferir dos blastocistos 4AA para asegurar embarazo gemelar", "ok": False, "ir": "n3", "fb": "Incrementa parto pretérmino, preeclampsia y morbimortalidad neonatal en buen pronóstico."},
                            {"t": "Transferir tres embriones y evitar ultrasonido antes de la semana 12", "ok": False, "ir": "n3", "fb": "Contravención grave de seguridad reproductiva y obstétrica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Elegiste un protocolo antagonista de dosis reducida, disparaste con agonista de GnRH para evitar SHO, utilizaste FIV convencional según evidencia y aplicaste transferencia única electiva con seguimiento temprano.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESHRE Guideline: Ovarian stimulation for IVF/ICSI (2025 update, Hum Reprod)", "anio": 2026, "url": "https://pubmed.ncbi.nlm.nih.gov/41732035/"},
                {"nombre": "ASRM Guideline: Evidence-based treatments for couples with unexplained infertility (Fertil Steril)", "anio": 2020, "url": "https://doi.org/10.1016/j.fertnstert.2019.10.014"},
                {"nombre": "ASRM/SART Committee Opinion: ICSI for non-male factor indications (Fertil Steril)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32654822/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b5-complicaciones-reproduccion-sho",
            "numero": 3,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Complicaciones de la reproducción asistida",
            "subtitulo": "Fisiopatología VEGF y clasificación del síndrome de hiperestimulación ovárica (SHO), prevención combinada ASRM 2024, soporte hospitalario, paracentesis y tromboprofilaxis según RCOG Green-top No. 5, diagnóstico y cirugía del embarazo heterotópico, torsión ovárica y prevención de gestación múltiple",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tablero de emergencia en reproducción asistida: cascada hCG-VEGF en SHO, medidas preventivas ASRM 2024, criterios de ingreso/paracentesis/HBPM y reconocimiento quirúrgico del embarazo heterotópico",
            "preguntaInicial": "Ingresa a urgencias ginecológicas una mujer de 28 años siete días después de captura folicular y disparo con hCG por distensión abdominal dolorosa, disnea en decúbito, diuresis de 25 mL/h, hematocrito de 49 % y leucocitos de 19,000/mm3; ¿cómo clasificas la gravedad del SHO, qué medidas terapéuticas inmediatas indicas y qué fármacos debes evitar categóricamente?",
            "resumen": {
                "intro": "Aunque la reproducción asistida contemporánea ha mejorado notablemente su perfil de seguridad, sus complicaciones iatrogénicas pueden comprometer la vida de mujeres jóvenes y sanas. El síndrome de hiperestimulación ovárica (SHO) severo o crítico, el embarazo heterotópico, la gestación múltiple, la torsión ovárica y la hemorragia poscaptura exigen reconocimiento veloz y decisiones precisas por el residente de tercer año de Ginecología y Obstetricia. Dominar los lineamientos de ASRM 2024 y la cuarta edición de la guía RCOG Green-top No. 5 permite prevenir la mayoría de los casos y contener el daño cuando ocurren.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología y clasificación cronológica y de gravedad del SHO",
                        "rotulos": [
                            "Cascada hCG-VEGF y fuga capilar",
                            "SHO temprano frente a SHO tardío",
                            "Estadios leve y moderado",
                            "Criterios de SHO severo y crítico",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b5-svg-sho-heterotopico",
                            "Resumen de fisiopatología mediada por VEGF, prevención combinada del SHO, criterios terapéuticos hospitalarios y manejo seguro del embarazo heterotópico.",
                        ),
                        "puntos": [
                            "El desencadenante central del SHO es la exposición ovárica a gonadotropina coriónica humana (hCG) tras una estimulación multifolicular. La hCG induce sobreexpresión masiva del factor de crecimiento endotelial vascular (VEGF) en las células de la granulosa luteinizadas, incrementando la permeabilidad capilar peritoneal y sistémica. Esto provoca fuga de líquido rico en proteínas al tercer espacio (ascitis, derrame pleural y ocasional pericárdico), hemoconcentración, hipovolemia intravascular, lesión renal aguda e hipercoagulabilidad.",
                            "Desde el punto de vista cronológico, el SHO temprano inicia entre tres y siete días posteriores al disparo exógeno con hCG y suele autolimitarse si no se logra embarazo. En cambio, el SHO tardío aparece diez a diecisiete días tras la punción como consecuencia de la hCG endógena producida por el trofoblasto en una gestación naciente; tiende a ser más grave, prolongado y difícil de resolver que la forma temprana.",
                            "La guía RCOG Green-top No. 5 clasifica la enfermedad en cuatro grados. El SHO leve cursa con distensión abdominal discreta, molestias pélvicas leves y ovarios generalmente menores de ocho centímetros. El SHO moderado añade náusea, vómito, diarrea, evidencia ecográfica de ascitis y ovarios entre ocho y doce centímetros, manteniendo parámetros hematológicos estables y diuresis conservada.",
                            "El SHO severo presenta ascitis clínica a tensión, hidrotórax, hematocrito mayor de 45 por ciento, leucocitosis superior a 15,000/mm3, oliguria (<30 mL/h), elevación de creatinina, hiponatremia (<135 mEq/L), hiperkalemia (>5.0 mEq/L), hipoalbuminemia y elevación de transaminasas con ovarios habitualmente mayores de doce centímetros. El SHO crítico agrega hematocrito mayor de 55 por ciento, leucocitos >25,000/mm3, anuria, tromboembolia arterial o venosa, síndrome de dificultad respiratoria aguda o inestabilidad hemodinámica.",
                        ],
                    },
                    {
                        "titulo": "Prevención primaria y secundaria del SHO según ASRM 2024",
                        "rotulos": [
                            "Identificación previa de alto riesgo",
                            "Protocolo antagonista, agonista y congelar todo",
                            "Cabergolina como inhibidor de VEGFR-2",
                            "Medidas coadyuvantes y prácticas obsoletas",
                        ],
                        "puntos": [
                            "La prevención inicia antes de la primera inyección reconociendo factores predictores robustos: síndrome de ovario poliquístico, episodio previo de SHO, edad joven con bajo índice de masa corporal, hormona antimülleriana mayor de 3.4 ng/mL y recuento folicular antral superior a 16 a 20. Durante la estimulación, la presencia de más de dieciocho folículos mayores de once milímetros o estradiol sérico mayor de 3,500 a 4,000 pg/mL confirma alto riesgo.",
                            "La estrategia preventiva más poderosa combina un protocolo con antagonista de GnRH, dosis inicial conservadora de gonadotropinas, disparo final exclusivo con agonista de GnRH (en sustitución de la hCG) y vitrificación total de ovocitos o embriones (estrategia congelar todo). Esta tríada reduce la incidencia de SHO moderado y severo en más del ochenta al noventa por ciento sin comprometer las tasas acumulativas de nacidos vivos.",
                            "La cabergolina, un agonista dopaminérgico D2 que inhibe la fosforilación del receptor VEGFR-2 sin afectar la implantación ni la tasa de nacidos vivos, se recomienda en dosis de 0.5 mg vía oral diarios durante ocho días comenzando el día del disparo o de la captura folicular. En mujeres con síndrome de ovario poliquístico, la metformina iniciada antes y durante la estimulación reduce adicionalmente el riesgo de hiperrespuesta.",
                            "En cambio, la guía ASRM 2024 indica evitar el soporte lúteo con hCG exógena y no respalda el uso profiláctico sistemático de albúmina intravenosa ni el antiguo coasting prolongado cuando se dispone de antagonista más disparo agonista. Si el riesgo resulta extremo en un ciclo con agonista largo donde no se puede cambiar el disparo, cancelar el ciclo antes de administrar hCG es la única decisión completamente segura.",
                        ],
                    },
                    {
                        "titulo": "Manejo clínico y hospitalario del SHO (RCOG Green-top No. 5)",
                        "rotulos": [
                            "Manejo ambulatorio vigilado (leve/moderado)",
                            "Reposición hidroelectrolítica y albúmina",
                            "Paracentesis terapéutica y drenaje pleural",
                            "Tromboprofilaxis y fármacos prohibidos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Manejo hidroelectrolítico de la hemoconcentración, hiponatremia dilucional e hiperkalemia en el síndrome de hiperestimulación ovárica severo y crítico.",
                        ),
                        "puntos": [
                            "El SHO leve y el moderado hemodinámicamente estable pueden vigilarse de forma ambulatoria con educación escrita clara: peso y perímetro abdominal diarios, ingesta oral de líquidos guiada por la sed (evitando sobrecarga de agua libre que agrava hiponatremia), analgesia únicamente con paracetamol y abstinencia de ejercicio vigoroso o relaciones por riesgo de rotura o torsión de ovarios aumentados. Se reevalúa cada 48 a 72 horas.",
                            "Debe hospitalizarse toda paciente con dolor intenso, vómito intratable, disnea, ascitis a tensión, oliguria o hematocrito elevado. Se monitoriza balance hídrico horario, peso, electrólitos, creatinina, pruebas hepáticas y coagulación. La reanimación utiliza cristaloides isotónicos balanceados guiados por perfusión y diuresis; en hipovolemia intravascular refractaria con hemoconcentración persistente o hipoalbuminemia marcada se añade albúmina humana intravenosa al 20–25 por ciento. En choque distributivo o séptico concurrente se sigue la guía SMFM 47.",
                            "La paracentesis terapéutica guiada por ultrasonido (por vía transabdominal o transvaginal en manos expertas) constituye el pilar del alivio en ascitis a tensión, disnea, dolor severo u oliguria por síndrome compartimental abdominal. El drenaje se efectúa gradualmente (evitando evacuaciones rápidas mayores de cuatro litros sin apoyo coloide) para reducir presión sobre venas renales y cava inferior, logrando restauración casi inmediata de la diuresis. La toracocentesis se reserva para hidrotórax sintomático.",
                            "La trombosis venosa profunda, embolia pulmonar y trombosis arterial (yugular o subclavia) figuran entre las causas más temidas de muerte en SHO severo; por ello, toda paciente hospitalizada o con inmovilidad recibe tromboprofilaxis con heparina de bajo peso molecular (enoxaparina profiláctica) más medias de compresión graduada, prolongándola hasta el final del primer trimestre si logra embarazo. Están contraindicados los AINEs (empeoran perfusión renal y alerta FDA 2020 si gesta >=20 semanas) y los diuréticos rutinarios, que agravan hemoconcentración y trombosis.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente hospitalizada por SHO severo mantiene oliguria (20 mL/h), hematocrito de 50 %, sodio de 131 mEq/L y ascitis a tensión. Un interno sugiere indicar furosemida 40 mg IV y ketorolaco para el dolor. ¿Por qué son peligrosas ambas indicaciones y cuál es la conducta correcta?",
                            "respuesta": "La furosemida depleta aún más un espacio intravascular ya contraído, agravando hemoconcentración, lesión renal y riesgo de trombosis. El ketorolaco bloquea prostaglandinas vasodilatadoras renales y precipita insuficiencia renal aguda (además de alerta FDA 2020 en embarazo >=20 semanas). La conducta correcta es paracentesis guiada para liberar presión intraabdominal, hidratación balanceada/albúmina IV, analgesia con paracetamol y tromboprofilaxis con HBPM.",
                        },
                    },
                    {
                        "titulo": "Embarazo heterotópico: trampa diagnóstica y resolución quirúrgica",
                        "rotulos": [
                            "Epidemiología tras reproducción asistida",
                            "Diagnóstico ecográfico sistemático",
                            "Contraindicación absoluta de metotrexato",
                            "Opciones quirúrgicas y no tubáricas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Abordaje hemodinámico del choque hipovolémico por hemoperitoneo (embarazo heterotópico roto o pospunción) y de la descompensación crítica del SHO.",
                        ),
                        "puntos": [
                            "El embarazo heterotópico consiste en la coexistencia simultánea de una gestación intrauterina y otra ectópica. Aunque en la concepción espontánea ocurre apenas en uno de cada 30,000 embarazos, tras reproducción asistida asciende hasta uno de cada 100 a 500 ciclos, especialmente cuando se transfieren múltiples embriones, existe enfermedad tubárica previa o se ha realizado salpingostomía anterior. La regla clínica fundamental dicta que observar un saco intrauterino nunca descarta un ectópico tras TRA.",
                            "Cualquier mujer con antecedente de reproducción asistida que acuda con dolor abdominal lateralizado, sangrado, lipotimia o incluso asintomática en su ultrasonido temprano de semana cinco a siete requiere exploración deliberada de ambos anexos, regiones cornuales y fondo de saco de Douglas. El hallazgo de masa anexial heterogénea o líquido libre ecogénico en coexistencia con saco intrauterino confirma la sospecha, independientemente del valor sérico de hCG.",
                            "Cuando la gestación intrauterina es viable y deseada, el metotrexato sistémico está absolutamente contraindicado por su potente efecto teratogénico y embriotóxico, así como el misoprostol y las prostaglandinas. La referencia práctica de ACOG Practice Bulletin No. 193 aplica al componente ectópico tubárico: las pacientes hemodinámicamente inestables exigen estabilización inmediata (dos vías venosas gruesas, cristaloides y sangre cruzada) y resolución quirúrgica urgente.",
                            "El tratamiento de elección en localización tubárica es la laparoscopía (o laparotomía si hay choque grave) realizando salpingectomía cuidadosa con mínima manipulación uterina para proteger el embarazo intrauterino. En localizaciones atípicas (intersticial, cervical o sobre cicatriz de cesárea), centros especializados pueden emplear aspiración embrionaria e inyección local guiada por ecografía de cloruro de potasio o glucosa hiperosmolar, evitando siempre el metotrexato y vigilando riesgo hemorrágico.",
                        ],
                    },
                    {
                        "titulo": "Torsión ovárica, hemoperitoneo pospunción e infección pélvica",
                        "rotulos": [
                            "Torsión ovárica en ovarios hiperestimulados",
                            "Hemoperitoneo tras captura folicular",
                            "Absceso tuboovárico pospunción",
                            "Diferencial frente a sepsis obstétrica",
                        ],
                        "puntos": [
                            "El aumento marcado de volumen ovárico asociado a quistes luteínicos y ascitis incrementa la incidencia de torsión anexial hasta un cinco por ciento en pacientes con SHO y gestación temprana. Produce dolor súbito, intenso, intermitente o constante con náusea y vómito. Es crucial recordar que la presencia de flujo arterial en el Doppler color no descarta torsión debido al doble aporte ovárico y uterino; la sospecha clínica firme indica laparoscopía inmediata con destorsión conservadora aunque el ovario luzca violáceo.",
                            "El hemoperitoneo clínicamente significativo tras aspiración folicular ocurre en menos del 0.5 por ciento de las punciones, habitualmente por lesión de un vaso ovárico, uterino o lesión en la pared vaginal posterior. Se manifiesta en las primeras cuatro a veinticuatro horas con dolor creciente, taquicardia, hipotensión y descenso seriado de hemoglobina. Casos leves estables se vigilan en observación; inestabilidad o líquido libre expansivo obligan a laparoscopía hemostática.",
                            "La infección pélvica y el absceso tuboovárico son complicaciones infrecuentes pero graves, especialmente al puncionar inadvertidamente un endometrioma o hidrosálpinx. Se recomienda profilaxis antibiótica de dosis única (por ejemplo cefazolina o ceftriaxona más metronidazol según riesgo) previa a punción en pacientes con endometriomas grandes. En caso de fiebre, taquicardia y leucocitosis tras captura, iniciar antibióticos intravenosos en menos de una hora y evaluar drenaje guiado.",
                            "Cuando cualquiera de estas complicaciones evoluciona hacia sepsis pélvica o aborto séptico, el protocolo SMFM Consult Series 47 exige bolo inicial conservador de uno a dos litros de cristaloides balanceados guiado por respuesta hemodinámica, toma rápida de hemocultivos, antibióticos de amplio espectro en menos de sesenta minutos y norepinefrina como vasopresor de primera línea en choque séptico persistente.",
                        ],
                    },
                    {
                        "titulo": "Gestación múltiple iatrogénica y prevención secundaria obstétrica",
                        "rotulos": [
                            "Riesgo de monocorionicidad en blastocisto",
                            "Complicaciones maternas y perinatales",
                            "Impacto de la eSET sobre morbimortalidad",
                            "Profilaxis placentaria y vigilancia HPP",
                        ],
                        "puntos": [
                            "La gestación múltiple representa globalmente la complicación más frecuente y costosa de la reproducción asistida. Incluso cuando se transfiere un único blastocisto, existe un leve aumento en la división cigótica temprana (aproximadamente uno a dos por ciento) que produce gemelos monocoriónicos con mayor riesgo de síndrome de transfusión feto-fetal, restricción selectiva y pérdida perinatal. Confirmar corionicidad por signo lambda o signo T antes de las catorce semanas es obligatorio.",
                            "Los embarazos dobles y triples multiplican las tasas de parto pretérmino extremo, preeclampsia, diabetes gestacional, placenta previa y parálisis cerebral neonatal. En muchos países, la transferencia múltiple histórica en ciclos de FIV y la ausencia de criterios estrictos de cancelación en ciclos de IIU con gonadotropinas impulsaron epidemias prevenibles de nacimientos prematuros graves.",
                            "La adopción sistemática de la transferencia única electiva (eSET) promovida por ASRM 2021 y la cancelación de ciclos de IIU con más de dos o tres folículos maduros constituyen las medidas de salud pública reproductiva más eficaces. Reducen las tasas de embarazo gemelar a menos del dos a cinco por ciento manteniendo tasas acumulativas de recién nacido vivo comparables al sumar transferencias consecutivas de embriones congelados.",
                            "Las pacientes con gestación múltiple o nacida tras donación ovocitaria presentan riesgo elevado de preeclampsia y hemorragia posparto. Se indica ácido acetilsalicílico 150 mg por la noche desde la semana 12 (<16) hasta la semana 36 según GPC-IMSS-028-22, FIGO e ISSHP (ACOG/USPSTF usan 81 mg), y preparación activa de tercer periodo aplicando los umbrales OMS/FIGO/ICM 2025 para hemorragia posparto (>=300 mL con inestabilidad o >=500 mL en 24 horas).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estratificación rápida y manejo del SHO (RCOG Green-top No. 5 / ASRM 2024)",
                    "columnas": ["Grado", "Hallazgos clave", "Conducta principal", "Precaución crítica"],
                    "filas": [
                        ["Leve", "Distensión leve, ovarios <8 cm", "Ambulatorio, hidratación oral guiada por sed", "Analgesia con paracetamol; evitar ejercicio"],
                        ["Moderado", "Náusea, ascitis ecográfica, ovarios 8–12 cm", "Control cada 48–72 h, peso y perímetro", "Vigilar signo de alarma respiratorio u oliguria"],
                        ["Severo", "Ascitis clínica, Hto >45 %, oliguria, Na <135", "Hospitalizar, paracentesis guiada, albúmina, HBPM", "Prohibidos AINEs y diuréticos de rutina"],
                        ["Crítico", "Hto >55 %, leucocitos >25 mil, anuria, TEP/SDRA", "Cuidados intensivos, soporte multiorgánico, anticoagulación", "Alto riesgo de trombosis venosa y arterial"],
                    ],
                },
                "banderas_rojas": [
                    "Ascitis a tensión con disnea, saturación en descenso, oliguria <30 mL/h o hematocrito >45 % tras captura folicular: hospitalización inmediata por SHO severo.",
                    "Edema asimétrico de miembro, cefalea focal, disnea súbita o dolor cervical/supraclavicular en SHO: descartar tromboembolia venosa o arterial (yugular/subclavia).",
                    "Dolor anexial agudo con embarazo intrauterino confirmado post-TRA: descartar embarazo heterotópico; jamás indicar metotrexato si el embarazo intrauterino es viable.",
                    "Dolor pélvico súbito en cólico intenso con ovario hiperestimulado: sospechar torsión ovárica incluso con flujo arterial Doppler conservado.",
                    "Fiebre, taquicardia e hipotensión en las semanas posteriores a punción de endometrioma: iniciar protocolo de sepsis (bolo 1–2 L y antibióticos <1 h).",
                ],
                "perlas": [
                    "El eje hCG-VEGF explica la fuga capilar al tercer espacio, la ascitis y la hemoconcentración características del síndrome de hiperestimulación ovárica.",
                    "El SHO tardío (días 10–17 pospunción) está impulsado por hCG endógena del embarazo y suele ser más grave y prolongado que el temprano.",
                    "La tríada antagonista de GnRH + disparo agonista + vitrificación total, junto con cabergolina 0.5 mg VO por 8 días, reduce drásticamente el SHO severo.",
                    "En SHO severo están contraindicados los AINEs y los diuréticos rutinarios; los pilares son paracentesis guiada, reposición balanceada/albúmina y HBPM.",
                    "Tras reproducción asistida, un saco intrauterino visible nunca excluye embarazo heterotópico (incidencia 1:100 a 1:500); el metotrexato está contraindicado.",
                    "Un flujo Doppler arterial conservado no descarta torsión ovárica en un ovario hiperestimulado; ante sospecha firme procede destorsión laparoscópica conservadora.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al tema de complicaciones de la reproducción asistida. Hoy aprenderemos a prevenir y tratar el síndrome de hiperestimulación ovárica, a no pasar por alto un embarazo heterotópico y a manejar torsión, hemoperitoneo y gestación múltiple.",
                "puentes": [
                    "Empezamos con la cascada hCG-VEGF y los criterios exactos que separan el SHO temprano del tardío y los grados leve a crítico.",
                    "Después integramos la prevención combinada de ASRM 2024: antagonista, disparo agonista, congelar todo y cabergolina.",
                    "Ahora nos enfocamos en la sala de urgencias y hospitalización: soporte hidroelectrolítico, paracentesis, HBPM y qué fármacos están prohibidos.",
                    "Pasamos a la gran trampa clínica pos-TRA: el embarazo heterotópico, donde ver un saco intrauterino no permite bajar la guardia.",
                    "Revisamos luego tres emergencias quirúrgicas e infecciosas: torsión ovárica, hemoperitoneo poscaptura y absceso tuboovárico.",
                    "Cerramos con la gestación múltiple iatrogénica, el valor protector de la transferencia única electiva y la prevención placentaria posterior.",
                ],
                "cierre": "La seguridad reproductiva exige vigilancia activa y rechazo firme a conductas innecesariamente agresivas. Completen las doce tarjetas y el caso clínico antes de abordar oncofertilidad.",
            },
            "tarjetas": [
                card("¿Qué mediador molecular desencadena la permeabilidad capilar y ascitis en el SHO?", "El factor de crecimiento endotelial vascular (VEGF), sobreexpresado por las células de la granulosa tras exposición a hCG."),
                card("¿Cómo difieren cronológica y clínicamente el SHO temprano y el SHO tardío?", "Temprano (días 3–7 pos-hCG exógena): autolimitado. Tardío (días 10–17, por hCG endógena del embarazo): más grave y prolongado."),
                card("¿Qué hematocrito y cifra leucocitaria definen un SHO severo frente a uno crítico (RCOG No. 5)?", "Severo: Hto >45 % y leucocitos >15,000/mm3. Crítico: Hto >55 % y leucocitos >25,000/mm3 (junto con anuria, TEP o SDRA)."),
                card("¿Qué dosis y duración de cabergolina recomienda la prevención del SHO según ASRM 2024?", "Cabergolina 0.5 mg VO cada 24 horas durante 8 días desde el día del disparo o captura folicular (inhibe VEGFR-2)."),
                card("¿Cuál es la tríada preventiva más eficaz para eliminar el SHO temprano severo en FIV?", "Protocolo con antagonista de GnRH, disparo final con agonista de GnRH y vitrificación total de embriones (congelar todo)."),
                card("¿Por qué están contraindicados los AINEs y diuréticos rutinarios en el SHO severo?", "Los AINEs precipitan lesión renal aguda (y alerta FDA 2020 en gestación >=20 sem); los diuréticos agravan hemoconcentración y trombosis."),
                card("¿Qué intervención alivia con mayor rapidez la oliguria y disnea por ascitis a tensión en SHO?", "Paracentesis terapéutica guiada por ultrasonido con drenaje gradual y apoyo coloide cuando sea necesario."),
                card("¿Hasta cuándo debe mantenerse la tromboprofilaxis con HBPM si una paciente con SHO severo logra embarazo?", "Desde el ingreso hospitalario y prolongada hasta el final del primer trimestre por riesgo persistente de trombosis venosa y arterial."),
                card("¿Cuál es la incidencia aproximada de embarazo heterotópico tras TRA frente a concepción espontánea?", "1:100 a 1:500 tras TRA (frente a ~1:30,000 en embarazo espontáneo)."),
                card("¿Qué fármaco está estrictamente contraindicado en el embarazo heterotópico con feto intrauterino viable?", "El metotrexato sistémico (además de prostaglandinas) por teratogenicidad y embriotoxicidad grave."),
                card("¿Cuál es el manejo quirúrgico de elección del componente tubárico en embarazo heterotópico?", "Salpingectomía laparoscópica cuidadosa con mínima manipulación del útero grávido."),
                card("¿Descarta torsión ovárica la presencia de flujo arterial en el Doppler color en un ovario hiperestimulado?", "No; debido al doble aporte vascular ovárico-uterino, la sospecha clínica firme indica laparoscopía inmediata con destorsión conservadora."),
            ],
            "preguntas": [
                preg(1, "¿Cuál es la principal vía fisiopatológica que explica ascitis, derrame pleural y hemoconcentración en el SHO?", [
                    ("Aumento de aldosterona secundaria a deficiencia de progesterona", False, "No es el mecanismo primario de la fuga capilar masiva en SHO."),
                    ("Sobreexpresión de VEGF mediada por hCG con hiperpermeabilidad capilar", True, "La hCG activa masivamente VEGF en las células de la granulosa, fugando líquido proteico al tercer espacio."),
                    ("Hipoestrogenismo súbito tras disparo con agonista de GnRH", False, "El disparo con agonista previene precisamente el SHO."),
                    ("Vasoespasmo arterial renal inducido por letrozol", False, "El letrozol se utiliza para estimulación suave o preservación, no causa fuga capilar."),
                ]),
                preg(2, "¿Cuál de las siguientes medidas preventivas tiene mayor respaldo en ASRM 2024 para una hiperrespondedora en FIV?", [
                    ("Realizar coasting prolongado y añadir hCG de soporte lúteo", False, "El soporte con hCG agrava directamente el riesgo de SHO."),
                    ("Cambiar a protocolo largo con agonista de GnRH y albúmina profiláctica", False, "Impide el disparo con agonista y la albúmina profiláctica no se recomienda de rutina."),
                    ("Antagonista GnRH, disparo con agonista GnRH, congelar todo y cabergolina", True, "Esta combinación reduce la incidencia de SHO moderado/severo en más del 80–90 %."),
                    ("Administrar furosemida oral desde el día de la aspiración folicular", False, "Está contraindicada porque contrae aún más el volumen intravascular."),
                ]),
                preg(3, "Una mujer con SHO severo presenta ascitis a tensión, disnea, diuresis de 18 mL/h y Hto de 48 %. ¿Qué intervención resuelve más directamente su disnea y oliguria?", [
                    ("Paracentesis terapéutica guiada por ultrasonido", True, "Reduce la presión intraabdominal, descomprime las venas renales y cava, y restablece la diuresis rápidamente."),
                    ("Furosemida 60 mg IV en bolo repetido", False, "Empeora hemoconcentración, lesión renal y riesgo tromboembólico."),
                    ("Restricción total de líquidos intravenosos por 48 horas", False, "Incrementa el colapso circulatorio y el riesgo de trombosis."),
                    ("Indicar ibuprofeno 600 mg cada 8 horas para aliviar la distensión", False, "Los AINEs comprometen la perfusión renal y están contraindicados."),
                ]),
                preg(4, "¿Qué peculiaridad anatómica tiene la enfermedad tromboembólica en el SHO severo respecto a otras pacientes ginecológicas?", [
                    ("Afecta únicamente capilares digitales periféricos", False, "Se trata de trombosis venosa profunda y arterial de grandes vasos."),
                    ("Ocurre exclusivamente después de las 36 semanas de embarazo", False, "Predomina en el primer trimestre durante la hemoconcentración aguda."),
                    ("Puede afectar venas del cuello y miembros superiores (yugular/subclavia) y arterias", True, "La hipercoagulabilidad y el drenaje torácico explican esta presentación atípica potencialmente mortal."),
                    ("Se previene adecuadamente solo con ácido acetilsalicílico sin HBPM", False, "La heparina de bajo peso molecular es obligatoria en SHO severo."),
                ]),
                preg(5, "Paciente de 34 años con antecedente de FIV y transferencia de dos blastocistos acude a las 6+3 semanas con dolor en fosa ilíaca derecha. El ultrasonido muestra embrión intrauterino vivo. ¿Cuál es la conclusión correcta?", [
                    ("El embarazo ectópico queda descartado por completo al ver saco intrauterino", False, "Error crítico; en TRA el embarazo heterotópico ocurre en 1:100 a 1:500."),
                    ("Revisar obligatoriamente ambos anexos y fondo de saco para excluir embarazo heterotópico", True, "Confirmar gestación intrauterina nunca exime de explorar los anexos en reproducción asistida."),
                    ("Administrar dosis única de metotrexato 50 mg/m2 profiláctico", False, "Absolutamente contraindicado si el embarazo intrauterino es viable y deseado."),
                    ("Indicar observación ambulatoria sin explorar anexos", False, "Retrasar el diagnóstico expone a rotura tubárica y choque hipovolémico."),
                ]),
                preg(6, "Se confirma embarazo heterotópico ampular izquierdo íntegro con gestación intrauterina viable de 7 semanas. ¿Cuál es el tratamiento de elección?", [
                    ("Metotrexato intramuscular en dosis única", False, "Prohibido por riesgo teratogénico y muerte del embrión intrauterino."),
                    ("Misoprostol vaginal para evacuar el componente ectópico", False, "Totalmente contraindicado; causaría aborto del embarazo intrauterino."),
                    ("Salpingostomía o salpingectomía laparoscópica con mínima manipulación uterina", True, "Resuelve definitivamente el ectópico preservando el embarazo intrauterino."),
                    ("Conducta expectante hasta semana 20 independientemente de síntomas", False, "Alto riesgo de rotura tubárica y hemoperitoneo mortal."),
                ]),
                preg(7, "¿Qué afirma la evidencia respecto al Doppler color en el diagnóstico de torsión ovárica en pacientes con SHO?", [
                    ("Un flujo arterial presente descarta con 100 % de seguridad la torsión", False, "Falso; la irrigación dual mantiene flujo arterial en muchos casos de torsión."),
                    ("Si el ovario luce oscuro en laparoscopía siempre debe extirparse de inmediato", False, "Incluso los ovarios violáceos suelen recuperar vitalidad tras destorsión conservadora."),
                    ("Debe diferirse la cirugía hasta la desaparición total de los quistes", False, "Retrasar la cirugía provoca necrosis irreversible y sepsis."),
                    ("El flujo arterial conservado no descarta torsión; prima la sospecha clínica firme", True, "La laparoscopía temprana con destorsión conservadora preserva función ovárica y fertilidad."),
                ]),
                preg(8, "¿Qué complicación iatrogénica asociada a la TRA es la más frecuente y cómo se previene mejor?", [
                    ("Torsión bilateral simultánea; se previene con cabergolina", False, "La complicación más frecuente global es la gestación múltiple."),
                    ("Embarazo heterotópico; se previene con disparo de hCG", False, "Su incidencia es menor que la gestación múltiple y el disparo no lo previene."),
                    ("Gestación múltiple; se previene con transferencia única electiva y cancelación estricta en IIU", True, "eSET en FIV y cancelar IIU con >2–3 folículos maduros minimizan partos pretérmino y morbimortalidad."),
                    ("Absceso tuboovárico; se previene transfiriendo tres blastocistos", False, "La transferencia múltiple no reduce infecciones y eleva complicaciones perinatales."),
                ]),
            ],
            "caso": {
                "titulo": "SHO severo y vigilancia anexial tras FIV",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 27 años, día 12 tras captura folicular (disparo con hCG) y transferencia fresca de dos embriones. Acude con náusea, disnea, ascitis clínica moderada-severa, diuresis 20 mL/h, Hto 49 %, Na 132 mEq/L y prueba positiva de embarazo. ¿Cuál es el diagnóstico y prioridad?",
                        "opciones": [
                            {"t": "SHO tardío severo; hospitalizar, cristaloides balanceados/albúmina, HBPM y valorar paracentesis", "ok": True, "ir": "n2", "fb": "Correcto. El inicio tardío refleja hCG endógena del embarazo y exige manejo hospitalario con tromboprofilaxis."},
                            {"t": "SHO leve; egresar con ketorolaco y furosemida oral", "ok": False, "ir": "n1", "fb": "Error grave: presenta criterios severos y ambos fármacos dañan el riñón y agravan hemoconcentración."},
                            {"t": "Diagnóstico de gastroenteritis aguda; indicar tres litros de agua libre VO", "ok": False, "ir": "n1", "fb": "El exceso de agua libre empeoraría la hiponatremia dilucional y enmascara el SHO severo."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras paracentesis guiada de 2.5 L la diuresis sube a 55 mL/h y el Hto baja a 42 %. Dos días después refiere dolor agudo en fosa ilíaca izquierda. El ultrasonido confirma embrión intrauterino vivo de 5+6 semanas y además masa anexial izquierda compatible con embarazo ectópico con líquido ecogénico. ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {"t": "Administrar metotrexato sistémico para evitar cirugía", "ok": False, "ir": "n2", "fb": "Contraindicado de forma absoluta ante embarazo intrauterino viable y deseado."},
                            {"t": "Laparoscopía con salpingectomía izquierda cuidadosa manteniendo vigilancia del SHO", "ok": True, "ir": "n3", "fb": "Exacto. Resuelve el embarazo heterotópico preservando la gestación intrauterina."},
                            {"t": "Egresar con paracetamol por tratarse de quistes luteínicos esperados", "ok": False, "ir": "n2", "fb": "Ignorar una masa anexial compatible con heterotópico puede resultar en choque hemorrágico fatal."},
                        ],
                    },
                    "n3": {
                        "texto": "La cirugía transcurre sin incidentes y el embarazo intrauterino evoluciona bien. ¿Durante cuánto tiempo debes mantener la tromboprofilaxis con HBPM tras un SHO severo con gestación confirmada?",
                        "opciones": [
                            {"t": "Suspender inmediatamente el día de la laparoscopía", "ok": False, "ir": "n3", "fb": "El estado protrombótico del SHO tardío persiste durante semanas."},
                            {"t": "Sustituir por warfarina oral durante el primer trimestre", "ok": False, "ir": "n3", "fb": "La warfarina es teratogénica y no se emplea en embarazo temprano."},
                            {"t": "Mantener enoxaparina profiláctica hasta el final del primer trimestre", "ok": True, "ir": "fin", "fb": "Correcto. RCOG Green-top No. 5 recomienda tromboprofilaxis extendida durante todo el primer trimestre en SHO severo con embarazo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Trataste oportunamente un SHO tardío severo evitando AINEs y diuréticos, identificaste un embarazo heterotópico sin confiar falsamente en el saco intrauterino, lo resolviste por laparoscopía sin metotrexato y mantuviste HBPM durante el primer trimestre.",
                    },
                },
            },
            "guias": [
                {"nombre": "RCOG Green-top Guideline No. 5: Management of Ovarian Hyperstimulation Syndrome (4th ed., BJOG)", "anio": 2026, "url": "https://pubmed.ncbi.nlm.nih.gov/41975565/"},
                {"nombre": "ASRM Guideline: Prevention of moderate and severe OHSS (Fertil Steril)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38099867/"},
                {"nombre": "ASRM/SART Guidance on the limits to the number of embryos to transfer (Fertil Steril)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34330423/"},
                {"nombre": "ACOG Practice Bulletin No. 193: Tubal Ectopic Pregnancy (Obstet Gynecol)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29470343/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b5-preservacion-fertilidad-oncofertilidad",
            "numero": 4,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Preservación de la fertilidad (oncofertilidad y electiva)",
            "subtitulo": "Evaluación del riesgo gonadotóxico por quimioterapia y radioterapia, vitrificación de ovocitos y embriones con inicio aleatorio y protocolo con letrozol, criopreservación de tejido ovárico (prepuberal y urgencia) y riesgo de enfermedad mínima residual, supresión con agonistas de GnRH, ooforopexia y preservación electiva planificada",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Árbol de decisión en preservación de la fertilidad: estratificación de riesgo gonadotóxico, selección entre vitrificación de ovocitos/embriones (inicio aleatorio + letrozol), tejido ovárico cortical, ooforopexia y consejería electiva",
            "preguntaInicial": "Paciente de 26 años recién diagnosticada con cáncer de mama con receptores de estrógeno positivos que iniciará quimioterapia adyuvante con ciclofosfamida y doxorrubicina en dos semanas; está en el día 19 de su ciclo menstrual y no tiene pareja estable. ¿Qué técnica recomiendas hoy, cómo evitas elevar el estradiol y cuál es el papel de los agonistas de GnRH?",
            "resumen": {
                "intro": "El incremento en la supervivencia de pacientes jóvenes con cáncer y la postergación social de la maternidad han consolidado la preservación de la fertilidad como un estándar indispensable de la ginecología contemporánea. El residente de tercer año de Ginecología y Obstetricia debe identificar oportunamente el riesgo gonadotóxico antes del inicio del tratamiento, activar la derivación inmediata hacia oncofertilidad sin retrasar la terapia curativa y ofrecer opciones realistas tanto en indicaciones médicas (oncológicas y autoinmunes) como en preservación electiva planificada, siguiendo los consensos de ASCO 2025, ESHRE 2020 y ASRM.",
                "secciones": [
                    {
                        "titulo": "Evaluación del riesgo gonadotóxico y consejería oncofertilidad temprana",
                        "rotulos": [
                            "Quimioterapia y toxicidad de alquilantes",
                            "Impacto de la radioterapia pélvica",
                            "Reserva ovárica basal y edad",
                            "Momento obligatorio de la consejería",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b5-svg-oncofertilidad",
                            "Algoritmo comparativo de riesgo gonadotóxico, vitrificación con inicio aleatorio y letrozol, criopreservación de tejido ovárico y alternativas en oncofertilidad.",
                        ),
                        "puntos": [
                            "Los fármacos quimioterápicos más gonadotóxicos son los agentes alquilantes (ciclofosfamida, ifosfamida, busulfán, clorambucilo, melfalán y procarbazina), porque producen enlaces cruzados letales en el ácido desoxirribonucleico de folículos primordiales en reposo independientemente de la fase del ciclo celular, acelerando de forma dosis-dependiente la depleción folicular hacia insuficiencia ovárica prematura. Los derivados de platino presentan riesgo intermedio, mientras que antraciclinas, taxanos, vincristina y antimetabolitos suelen asociarse con toxicidad baja a intermedia.",
                            "La radioterapia abdominal o pélvica daña tanto el ovario como la vascularidad y distensibilidad uterina. Dosis ováricas tan bajas como dos Gray pueden destruir la mitad de los folículos primordiales, y la exposición pélvica mayor de seis Gray (o irradiación corporal total previa a trasplante de médula ósea) genera riesgo altísimo de falla ovárica. Asimismo, la irradiación uterina previa incrementa después aborto, parto pretérmino y restricción del crecimiento fetal.",
                            "La probabilidad real de conservar función ovárica posquimioterapia depende estrechamente de la edad al tratamiento y de la reserva basal medida por hormona antimülleriana (AMH) y recuento folicular antral. Una mujer de treinta y siete años con escasa reserva puede desarrollar amenorrea definitiva con esquemas que una paciente de veinticuatro años toleraría recuperando menstruaciones meses después. Además, ciertas enfermedades no oncológicas como lupus grave con ciclofosfamida o endometriosis severa recurrente requieren igual consideración.",
                            "Las guías ASCO 2025 y ESHRE 2020 establecen como obligación clínica informar y documentar el riesgo de infertilidad en toda paciente en edad reproductiva o pediátrica antes de la primera dosis de quimioterapia, radioterapia o cirugía gonadal, independientemente del pronóstico o paridad previa. La derivación rápida a una unidad multidisciplinaria permite ejecutar estrategias en días sin comprometer la supervivencia oncológica.",
                        ],
                    },
                    {
                        "titulo": "Vitrificación de ovocitos y embriones: inicio aleatorio y seguridad oncológica",
                        "rotulos": [
                            "Inicio aleatorio y doble estimulación",
                            "Protocolo con letrozol en tumores hormonales",
                            "Prevención estricta de SHO en cáncer",
                            "Ovocitos frente a embriones (ética)",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Integración entre agentes antineoplásicos citotóxicos o terapias blanco y la ventana segura de estimulación ovárica controlada antes del inicio del tratamiento oncológico.",
                        ),
                        "puntos": [
                            "Históricamente se esperaba la menstruación para iniciar estimulación ovárica, retrasando hasta cuatro semanas la quimioterapia. Hoy el protocolo de inicio aleatorio (random-start) permite comenzar gonadotropinas en cualquier momento del ciclo (fase folicular temprana, tardía o fase lútea), logrando número similar de ovocitos maduros y embriones en diez a catorce días gracias a las múltiples ondas foliculares continuas del ovario humano. Si se requiere mayor rendimiento urgente, la doble estimulación (DuoStim) obtiene dos capturas en un solo mes.",
                            "En neoplasias dependientes de estrógenos, especialmente cáncer de mama con receptores estrogénicos positivos o hiperplasia/carcinoma endometrial en manejo conservador, el protocolo de Oktay añade letrozol oral (5 mg diarios desde el inicio de gonadotropinas y hasta unos días después de la captura) junto con antagonista de GnRH. Este inhibidor de la aromatasa mantiene los picos de estradiol en rangos casi fisiológicos sin disminuir la maduración ovocitaria ni empeorar la supervivencia libre de enfermedad.",
                            "En oncofertilidad resulta prioritario prevenir cualquier retraso para el inicio de quimioterapia o radioterapia. Un episodio de síndrome de hiperestimulación ovárica severo, infección o hemoperitoneo pospunción puede posponer semanas una terapia vital. Por ello, se emplea sistemáticamente protocolo con antagonista de GnRH, disparo exclusivo con agonista de GnRH (triptorelina o leuprolida) y cabergolina profiláctica en pacientes de alto riesgo o elevada reserva ovárica.",
                            "La vitrificación ultrarrápida ha equiparado las tasas de supervivencia y nacido vivo de los ovocitos maduros con las de los embriones congelados en centros experimentados. La elección entre ambas opciones depende de factores médicos y legales: vitrificar ovocitos preserva la autonomía reproductiva individual de la mujer sin depender del consentimiento futuro de una pareja, mientras que criopreservar embriones aporta información temprana sobre fertilización pero exige gameto masculino y acuerdo legal conjunto para su disposición.",
                        ],
                    },
                    {
                        "titulo": "Criopreservación de tejido ovárico (CTO) y riesgo de enfermedad residual",
                        "rotulos": [
                            "Indicaciones exclusivas de CTO",
                            "Técnica quirúrgica y trasplante ortotópico",
                            "Estatus no experimental y eficacia",
                            "Riesgo de enfermedad mínima residual",
                        ],
                        "puntos": [
                            "La criopreservación de tejido ovárico constituye la única opción establecida en niñas prepuberales, ya que la inmadurez del eje hipotálamo-hipófisis impide la estimulación ovárica controlada con maduración de ovocitos. En pacientes pospuberales está especialmente indicada cuando el tratamiento gonadotóxico urgente no permite una demora de diez a catorce días para estimulación, como ocurre en leucemias agudas de inicio inmediato o ciertos linfomas agresivos.",
                            "El procedimiento se efectúa mediante laparoscopía ambulatoria extrayendo una porción amplia de corteza ovárica (donde reside más del noventa por ciento de los folículos primordiales) o realizando ooforectomía unilateral en alto riesgo extremo. El tejido se fragmenta en tiras delgadas y se criopreserva preferentemente mediante congelación lenta programada (o vitrificación en centros avanzados). Al concluir la curación oncológica, las tiras se reimplantan en forma ortotópica en el ovario remanente o en un bolsillo peritoneal pélvico.",
                            "Tanto ASRM (desde 2019 y actualizado en 2026) como ESHRE 2020 dejaron de considerar experimental la criopreservación de tejido ovárico. El trasplante ortotópico restaura la función endocrina cíclica en ochenta y cinco a noventa y cinco por ciento de las pacientes entre tres y seis meses después de la cirugía, con una duración promedio de varios años y tasas acumulativas de nacido vivo superiores al treinta a cuarenta por ciento en cohortes bien seleccionadas.",
                            "El mayor riesgo oncológico del autotrasplante cortical es reintroducir células malignas ocultas (enfermedad mínima residual). Dicho riesgo es alto en leucemia aguda, neuroblastoma y linfoma de Burkitt, moderado en otros linfomas y sarcoma de Ewing, y bajo en cáncer de mama no metastásico o linfoma de Hodgkin. Por ello, antes de reimplantar es obligatorio descartar contaminación tumoral mediante histología, inmunohistoquímica o reacción en cadena de la polimerasa molecular; en riesgo alto se investigan la maduración folicular in vitro y el ovario artificial.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una adolescente de 11 años prepuberal con linfoma de Hodgkin requiere quimioterapia con alquilantes en tres días, y una mujer de 22 años con leucemia mieloide aguda iniciará inducción mañana. ¿Qué opción comparten y en qué difiere el riesgo de autotrasplante futuro?",
                            "respuesta": "Ninguna es candidata a estimulación ovárica (inmadurez prepuberal en la primera e imposibilidad de demorar en la segunda), por lo que en ambas procede valorar criopreservación de tejido ovárico por laparoscopía. Sin embargo, el riesgo de reimplantar enfermedad mínima residual es bajo en linfoma de Hodgkin y muy alto en leucemia aguda, obligando en esta última a evaluación molecular exhaustiva o esperar tecnologías seguras de maduración in vitro antes de autotrasplantar.",
                        },
                    },
                    {
                        "titulo": "Supresión ovárica con agonistas de GnRH y transposición ovárica",
                        "rotulos": [
                            "Agonistas GnRH en cáncer de mama",
                            "Límites frente a vitrificación (ASCO 2025)",
                            "Transposición ovárica (ooforopexia)",
                            "Seguimiento endocrino postratamiento",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Mecanismo neuroendocrino de la supresión hipofisaria transitoria con agonistas de GnRH y evaluación del eje ovárico e insuficiencia ovárica prematura posoncológica.",
                        ),
                        "puntos": [
                            "La coadministración de un agonista de GnRH de depósito (como goserelina o triptorelina, iniciada al menos una semana antes de la quimioterapia y mantenida durante toda su duración) demostró en ensayos aleatorizados como POEMS y PROMISE reducir la incidencia de insuficiencia ovárica prematura e incrementar la recuperación menstrual y la tasa de embarazos en mujeres jóvenes con cáncer de mama.",
                            "No obstante, las guías ASCO 2025 y ESHRE 2020 advierten enfáticamente que la supresión ovárica con agonistas de GnRH no debe ofrecerse como sustituto de la vitrificación de ovocitos, embriones o tejido ovárico cuando estas técnicas son factibles. La evidencia de eficacia fuera del cáncer de mama sigue siendo inconsistente, por lo que su papel ideal es adyuvante (especialmente en cáncer mamario) para proteger la función endocrina o cuando las técnicas establecidas son inviables.",
                            "La transposición ovárica quirúrgica (ooforopexia laparoscópica) consiste en liberar los ovarios manteniendo intactos sus vasos infundibulopélvicos y fijarlos fuera del campo directo de irradiación pélvica, habitualmente en las correderas paracólicas altas por encima de la cresta ilíaca y marcados con clips radiopacos para guiar la planeación dosimétrica. Reduce la dosis recibida por el ovario en más de ochenta a noventa por ciento, aunque la radiación dispersa aún puede reducir la reserva futura.",
                            "Tras concluir el tratamiento oncológico, la recuperación menstrual no garantiza fertilidad normal ni descarta menopausia precoz acelerada. La evaluación periódica con FSH, estradiol y AMH orienta sobre insuficiencia ovárica prematura (que requiere terapia hormonal sustitutiva salvo contraindicación oncológica para proteger hueso y sistema cardiovascular). Además, en sobrevivientes de cáncer mamario o cardiotoxicidad por antraciclinas, toda gestación exige evaluación preconcepcional cardio-obstétrica y oncológica conjunta.",
                        ],
                    },
                    {
                        "titulo": "Preservación electiva planificada de ovocitos y consejería realista",
                        "rotulos": [
                            "Biología del envejecimiento ovocitario",
                            "Edad óptima y meta de ovocitos maduros",
                            "Límites, costos y almacenamiento",
                            "Riesgos obstétricos tardíos y vigilancia",
                        ],
                        "puntos": [
                            "El declive reproductivo femenino se acelera significativamente después de los treinta y cinco años debido tanto a la reducción cuantitativa de folículos primordiales como al aumento exponencial de aneuploidías meióticas ovocitarias (de menos del treinta por ciento antes de los treinta y dos años a más del sesenta a setenta por ciento después de los cuarenta). La preservación electiva o planificada (ASRM Ethics 2024) ofrece autonomía frente a este límite biológico.",
                            "La edad al momento de la vitrificación es el predictor determinante del éxito futuro. Según modelos predictivos clínicos, una mujer menor de treinta y cinco años necesita almacenar aproximadamente quince a veinte ovocitos maduros en metafase II (a menudo en uno o dos ciclos) para alcanzar una probabilidad estimada del setenta al ochenta y cinco por ciento de obtener al menos un recién nacido vivo. Después de los treinta y ocho años, esa misma meta puede exigir más de treinta ovocitos y varios ciclos.",
                            "La consejería ética y transparente exige evitar falsas promesas de garantía absoluta. La mayoría de las pacientes nunca utiliza finalmente todos sus ovocitos congelados, pero el procedimiento conlleva riesgos menores (SHO, sangrado o infección) y costos acumulativos de estimulación, almacenamiento anual y futura descongelación/ICSI. Además, es indispensable documentar por escrito las directivas anticipadas sobre el destino de los gametos en caso de fallecimiento, incapacidad o no renovación.",
                            "Si la paciente decide descongelar y gestar años después, especialmente pasada la edad de cuarenta años o mediante donación ovocitaria, enfrenta riesgos obstétricos incrementados de diabetes gestacional, preeclampsia, restricción de crecimiento, cesárea y hemorragia posparto. En gestaciones de alto riesgo placentario se aplica profilaxis con ácido acetilsalicílico 150 mg por la noche desde la semana 12 (<16) hasta la semana 36 según GPC-IMSS-028-22, FIGO e ISSHP (ACOG/USPSTF usan 81 mg).",
                        ],
                    },
                    {
                        "titulo": "Alternativas reproductivas, consideraciones éticas y seguimiento integral",
                        "rotulos": [
                            "Endometriomas y cirugía preservadora",
                            "Ovodonación y subrogación",
                            "Interacción con terapias blanco actuales",
                            "Embarazo después del cáncer y seguridad",
                        ],
                        "puntos": [
                            "La preservación no se limita al cáncer: patologías benignas con daño progresivo de la reserva ovárica, como endometriomas bilaterales recurrentes antes de cistectomía extensa, síndrome de Turner en mosaico antes de agotamiento folicular o enfermedades autoinmunes graves que exigen ciclofosfamida, ameritan consejería temprana. En endometriosis debe individualizarse vitrificación previa a cirugía repetida para minimizar pérdida cortical.",
                            "Cuando no fue posible preservar gametos propios o se ha agotado la reserva ovárica, existen alternativas válidas como la ovodonación (con tasas elevadas de éxito dependientes de la edad de la donante), la adopción de embriones o la adopción legal. Ante radiación pélvica severa con daño endometrial irreversible o histerectomía oncológica, la gestación subrogada puede valorarse únicamente en marcos legales donde esté autorizada y regulada.",
                            "En la era de terapias oncológicas dirigidas (inhibidores de tirosina cinasa, inhibidores PARP, anticuerpos monoclonales e inmunoterapia con inhibidores de puntos de control inmunitario), la información sobre gonadotoxicidad a largo plazo aún evoluciona. La recomendación prudente de ASCO 2025 consiste en mantener anticoncepción efectiva durante el tratamiento y un intervalo de lavado específico tras suspender el fármaco antes de intentar gestación natural o transferir embriones.",
                            "La evidencia contemporánea confirma que embarazarse tras completar el tratamiento de la mayoría de los cánceres (incluido cáncer de mama con receptores hormonales positivos tras suspender temporalmente terapia endocrina bajo seguimiento estricto, estudio POSITIVE) no incrementa el riesgo de recaída tumoral. El acompañamiento multidisciplinario asegura una transición segura desde la supervivencia oncológica hasta el cuidado obstétrico de alto nivel.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección de estrategias de preservación de la fertilidad",
                    "columnas": ["Estrategia", "Escenario ideal", "Tiempo requerido", "Consideración crítica"],
                    "filas": [
                        ["Vitrificación ovocitos", "Pospuberal sin pareja, electiva o tumores sólidos", "10–14 días (random-start)", "Autonomía individual; letrozol si RE+"],
                        ["Vitrificación embriones", "Pospuberal con pareja estable / donante definido", "10–14 días (random-start)", "Consentimiento legal conjunto obligatorio"],
                        ["Tejido ovárico (CTO)", "Prepuberal o quimioterapia urgente sin demora", "24–72 h (laparoscopía)", "Descartar EMR en leucemia aguda / Burkitt"],
                        ["Supresión GnRH", "Adyuvante en cáncer de mama joven", "Durante quimioterapia", "NO sustituye criopreservación (ASCO 2025)"],
                        ["Ooforopexia", "Previa a radioterapia pélvica directa", "Cirugía laparoscópica previa", "Marcar con clips; no evita daño uterino"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar agentes alquilantes (ciclofosfamida, busulfán, ifosfamida) o radioterapia pélvica sin haber documentado consejería de riesgo gonadotóxico y oferta de oncofertilidad.",
                    "Ofrecer supresión con agonistas de GnRH como reemplazo único de la vitrificación de ovocitos o embriones cuando existe tiempo suficiente para estimular.",
                    "Reimplantar tejido ovárico criopreservado en sobrevivientes de leucemia aguda, neuroblastoma o linfoma de Burkitt sin evaluación exhaustiva de enfermedad mínima residual.",
                    "Estimular cáncer de mama RE positivo sin añadir letrozol ni emplear disparo agonista de GnRH cuando existe alto riesgo de SHO que podría retrasar quimioterapia.",
                    "Prometer a pacientes mayores de 38 años una garantía segura de nacido vivo en preservación electiva con menos de diez ovocitos vitrificados.",
                ],
                "perlas": [
                    "Los agentes alquilantes destruyen folículos primordiales en reposo de forma dosis-dependiente e independiente del ciclo celular.",
                    "El inicio aleatorio (random-start) permite iniciar estimulación ovárica cualquier día del ciclo y completar la vitrificación en diez a catorce días.",
                    "Añadir letrozol 5 mg diarios durante la estimulación en cáncer de mama RE positivo mantiene estradiol fisiológico sin afectar la maduración ni el pronóstico oncológico.",
                    "La criopreservación de tejido ovárico dejó de ser experimental y constituye la única opción consolidada en niñas prepuberales o quimioterapia de urgencia inmediata.",
                    "El autotrasplante de corteza ovárica conlleva riesgo elevado de reimplantar enfermedad mínima residual en leucemia aguda, neuroblastoma y linfoma de Burkitt.",
                    "En preservación electiva, la edad al congelar domina el éxito: <35 años requiere ~15–20 ovocitos MII para ~70–85 % de al menos un nacido vivo.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al cuarto tema: preservación de la fertilidad oncológica y electiva. Aquí la rapidez y la precisión médica cambian de forma irreversible el proyecto de vida de nuestras pacientes jóvenes.",
                "puentes": [
                    "Comenzamos estratificando la toxicidad de quimioterapia y radioterapia, subrayando la obligación de consejería previa a la primera dosis.",
                    "Después analizamos la vitrificación de ovocitos y embriones con inicio aleatorio y protocolo protector de letrozol en cáncer de mama.",
                    "Revisamos ahora la criopreservación de tejido ovárico en niñas prepuberales y urgencias, poniendo énfasis en el riesgo de enfermedad mínima residual.",
                    "Evaluamos el papel real y los límites de los agonistas de GnRH y de la ooforopexia ante radioterapia pélvica.",
                    "Pasamos luego a la preservación electiva planificada: cómo comunicar metas realistas de ovocitos según la edad y los riesgos obstétricos futuros.",
                    "Cerramos con indicaciones benignas como endometriosis, terapias blanco y la seguridad de gestar tras completar el tratamiento oncológico.",
                ],
                "cierre": "Preservar fertilidad exige trabajo en equipo entre oncología y ginecología sin retrasar la curación. Practiquen las tarjetas y el caso clínico antes de concluir el bloque con malformaciones müllerianas.",
            },
            "tarjetas": [
                card("¿Qué clase de quimioterápicos presenta el mayor riesgo gonadotóxico sobre folículos primordiales?", "Los agentes alquilantes (ciclofosfamida, ifosfamida, busulfán, clorambucilo y procarbazina), por daño independiente del ciclo celular."),
                card("¿Qué permite el protocolo de inicio aleatorio (random-start) en oncofertilidad?", "Iniciar estimulación ovárica en cualquier día del ciclo (folicular o lúteo) y completar la vitrificación en 10–14 días sin retrasar quimioterapia."),
                card("¿Qué fármaco se añade a la estimulación ovárica en cáncer de mama con receptores de estrógeno positivos?", "Letrozol oral 5 mg diarios (protocolo Oktay) para suprimir picos suprafisiológicos de estradiol sin reducir maduración ovocitaria."),
                card("¿Qué ventaja ética/legal ofrece vitrificar ovocitos frente a embriones en pacientes oncológicas?", "Preserva la autonomía reproductiva individual de la mujer sin depender del consentimiento futuro de una pareja."),
                card("¿En qué dos escenarios clínicos es de elección la criopreservación de tejido ovárico (CTO)?", "En niñas prepuberales y cuando la quimioterapia urgente no permite esperar 10–14 días para estimulación ovárica."),
                card("¿En qué neoplasias es alto el riesgo de reimplantar enfermedad mínima residual con tejido ovárico?", "Leucemia aguda, neuroblastoma y linfoma de Burkitt."),
                card("¿Por qué porcentaje restaura la función endocrina el trasplante ortotópico de corteza ovárica?", "Aproximadamente 85 a 95 % de las pacientes recuperan función hormonal cíclica entre 3 y 6 meses después."),
                card("¿Sustituyen los agonistas de GnRH a la vitrificación de ovocitos o embriones según ASCO 2025?", "No; pueden añadirse como coadyuvantes en cáncer de mama para reducir insuficiencia ovárica, pero no reemplazan la criopreservación."),
                card("¿Qué técnica protege los ovarios antes de radioterapia pélvica directa y qué estructura permanece expuesta?", "La transposición ovárica (ooforopexia) con clips radiopacos; el útero y su vascularidad siguen expuestos al daño por radiación."),
                card("En preservación electiva antes de los 35 años, ¿cuántos ovocitos maduros suelen estimarse para ~70–85 % de nacido vivo?", "Aproximadamente 15 a 20 ovocitos en metafase II (con >30 necesarios frecuentemente después de los 38 años)."),
                card("¿Qué dosis aproximada de radioterapia ovárica puede destruir cerca del 50 % de los folículos primordiales?", "Dosis ováricas tan bajas como 2 Gy provocan pérdida masiva de la reserva folicular primordial."),
                card("¿Qué demostró el seguimiento sobre seguridad oncológica de gestar tras cáncer de mama RE+ (estudio POSITIVE)?", "La interrupción temporal controlada de la terapia endocrina para embarazarse no aumentó a corto plazo el riesgo de recaída tumoral."),
            ],
            "preguntas": [
                preg(1, "¿Cuál de los siguientes agentes antineoplásicos conlleva el mayor riesgo de depleción folicular e insuficiencia ovárica prematura?", [
                    ("Metotrexato en dosis estándar", False, "Los antimetabolitos tienen riesgo gonadotóxico bajo."),
                    ("Vincristina en monoterapia", False, "Los alcaloides de la vinca se consideran de bajo riesgo ovárico."),
                    ("Ciclofosfamida y otros agentes alquilantes", True, "Dañan folículos primordiales en reposo independientemente del ciclo celular de forma dosis-dependiente."),
                    ("Tamoxifeno aislado sin quimioterapia", False, "No destruye folículos primordiales de forma directa; su efecto principal es endocrino reversible."),
                ]),
                preg(2, "Mujer de 27 años en día 21 del ciclo con cáncer de mama RE+ requiere quimioterapia en 14 días. ¿Cuál es la estrategia óptima?", [
                    ("Esperar la próxima menstruación antes de iniciar gonadotropinas", False, "Retrasaría innecesariamente la quimioterapia curativa."),
                    ("Inicio aleatorio con antagonista GnRH más letrozol 5 mg/día y disparo agonista", True, "Obtiene ovocitos en 10–14 días manteniendo estradiol bajo y minimizando riesgo de SHO."),
                    ("Administrar únicamente goserelina mensual como sustituto definitivo", False, "ASCO 2025 desaconseja sustituir la vitrificación cuando hay tiempo para estimular."),
                    ("Realizar ooforectomía bilateral profiláctica inmediata sin criopreservación", False, "Destruiría irreversiblemente toda posibilidad reproductiva futura."),
                ]),
                preg(3, "¿Cuál es la única técnica consolidada para preservar fertilidad en una niña prepuberal de 8 años que recibirá acondicionamiento mieloablativo?", [
                    ("Vitrificación de ovocitos tras estimulación con FSH recombinante", False, "El eje hipotálamo-hipófisis inmaduro impide esta estrategia antes de la pubertad."),
                    ("Supresión ovárica exclusiva con triptorelina de depósito", False, "No posee eficacia demostrada en pacientes prepuberales."),
                    ("Criopreservación de tejido ovárico cortical por laparoscopía", True, "Ya no se considera experimental y preserva miles de folículos primordiales sin requerir pubertad ni demora."),
                    ("Transposición ovárica sin congelación ante busulfán oral", False, "La quimioterapia sistémica alcanza los ovarios sin importar su posición anatómica."),
                ]),
                preg(4, "¿En qué neoplasia el riesgo de reintroducir enfermedad mínima residual al autotrasplantar corteza ovárica es más elevado?", [
                    ("Leucemia aguda y linfoma de Burkitt", True, "Son neoplasias hematológicas con alto potencial de diseminación hacia el parénquima ovárico."),
                    ("Fibroadenoma mamario benigno", False, "Lesión benigna que no requiere quimioterapia ni conlleva riesgo de EMR."),
                    ("Cáncer de cuello uterino en estadio inicial sin metástasis", False, "Presenta bajo riesgo de infiltración ovárica comparado con leucemia aguda."),
                    ("Tumor benigno de ovario mucinoso", False, "No es una neoplasia maligna hematológica de alto riesgo de infiltración residual."),
                ]),
                preg(5, "¿Qué posición sustentan ASCO 2025 y ESHRE 2020 respecto a los agonistas de GnRH durante quimioterapia?", [
                    ("Reemplazan totalmente la necesidad de vitrificar ovocitos o embriones", False, "Son inferiores a las técnicas de criopreservación establecidas."),
                    ("Están contraindicados de forma absoluta en cáncer de mama", False, "Precisamente en cáncer de mama demostraron beneficio en reducir insuficiencia ovárica."),
                    ("Son igualmente eficaces que la vitrificación en todos los tumores sólidos y leucemias", False, "Su eficacia fuera del cáncer de mama sigue siendo inconsistente."),
                    ("Pueden ofrecerse como coadyuvantes en cáncer de mama, sin sustituir criopreservación", True, "Protegen parcialmente la función endocrina, pero no garantizan fertilidad futura."),
                ]),
                preg(6, "¿Cuál es la principal limitación anatómica de la transposición ovárica (ooforopexia) previa a radioterapia pélvica?", [
                    ("Impide realizar resonancia magnética pélvica posterior", False, "Los clips de titanio compatibles no suelen impedir el seguimiento por imagen."),
                    ("No protege al útero del daño vascular y fibrosis endometrial inducida por radiación", True, "Aunque salva los ovarios del campo directo, el útero irradiado eleva aborto y parto pretérmino."),
                    ("Provoca torsión tubárica inevitable en todos los casos", False, "Complicación poco frecuente si se fija adecuadamente en corredera paracólica."),
                    ("Requiere histerectomía obligatoria durante la misma intervención", False, "No requiere retirar el útero."),
                ]),
                preg(7, "Mujer sana de 32 años solicita preservación electiva de ovocitos. ¿Qué cifra aproximada de ovocitos maduros ofrece 70–85 % de probabilidad estimada de al menos un nacido vivo?", [
                    ("3 a 4 ovocitos en metafase II", False, "Cifra insuficiente; incluso en jóvenes se pierden ovocitos en descongelación, fecundación y blastocisto."),
                    ("15 a 20 ovocitos en metafase II", True, "Es el rango estándar orientativo en menores de 35 años según modelos clínicos validados."),
                    ("Al menos 60 ovocitos en un solo ciclo", False, "Es biológicamente excesivo e inseguro por riesgo severo de SHO."),
                    ("Un único ovocito si la AMH es normal", False, "Un solo ovocito tiene probabilidad baja de culminar en nacido vivo."),
                ]),
                preg(8, "¿Qué ventaja principal distingue a la vitrificación ultrarrápida sobre la antigua congelación lenta de ovocitos?", [
                    ("Utiliza únicamente solución salina sin crioprotectores", False, "Requiere altas concentraciones de crioprotectores para lograr estado vítreo."),
                    ("Evita la formación de cristales de hielo intracelular y eleva la supervivencia (>95 %)", True, "Preserva el huso meiótico delicado del ovocito maduro logrando tasas similares a ovocitos frescos."),
                    ("Permite almacenar los ovocitos a temperatura ambiente durante diez años", False, "Exige inmersión continua en nitrógeno líquido a -196 °C."),
                    ("Elimina por completo las aneuploidías relacionadas con la edad materna", False, "Detiene el reloj biológico en el momento de congelar, pero no revierte anomalías cromosómicas previas."),
                ]),
            ],
            "caso": {
                "titulo": "Decisión urgente de oncofertilidad en cáncer de mama",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Paciente de 29 años sin hijos y sin pareja, diagnosticada con cáncer de mama RE+ / HER2-, planea iniciar quimioterapia con ciclofosfamida y doxorrubicina en 16 días. Hoy se encuentra en día 18 del ciclo. ¿Cuál es tu recomendación principal?",
                        "opciones": [
                            {"t": "Derivar de inmediato para vitrificación de ovocitos con inicio aleatorio", "ok": True, "ir": "n2", "fb": "Correcto. Hay ventana suficiente (10–14 días) y los ovocitos preservan su autonomía reproductiva individual."},
                            {"t": "Esperar la menstruación para iniciar estimulación el día 2 del próximo ciclo", "ok": False, "ir": "n1", "fb": "Retrasaría peligrosamente el inicio de quimioterapia cuando random-start es igualmente eficaz."},
                            {"t": "Indicar solo goserelina mensual evitando cualquier estimulación ovárica", "ok": False, "ir": "n1", "fb": "ASCO 2025 establece que la supresión con agonistas GnRH no sustituye a la vitrificación cuando esta es factible."},
                        ],
                    },
                    "n2": {
                        "texto": "Tiene AMH de 3.8 ng/mL y RFA de 18. El oncólogo expresa preocupación por la elevación de estradiol durante la estimulación. ¿Qué protocolo farmacológico propones?",
                        "opciones": [
                            {"t": "Agonista largo de GnRH sin letrozol y disparo con hCG 10,000 UI", "ok": False, "ir": "n2", "fb": "Eleva estradiol suprafisiológico, prolonga tiempo y conlleva alto riesgo de SHO que retrasaría quimioterapia."},
                            {"t": "Antagonista de GnRH más letrozol 5 mg VO/día, disparo agonista y cabergolina", "ok": True, "ir": "n3", "fb": "Exacto. Mantiene estradiol en rango casi fisiológico y previene SHO para no demorar la oncología."},
                            {"t": "Sustituir gonadotropinas por estrógenos conjugados orales", "ok": False, "ir": "n2", "fb": "Contraindicado en cáncer de mama con receptores de estrógeno positivos."},
                        ],
                    },
                    "n3": {
                        "texto": "Se vitrifican 17 ovocitos maduros en día 12 sin complicaciones. Inicia quimioterapia a tiempo en el día 16. ¿Qué medida coadyuvante puede acordarse con oncología durante la quimioterapia y qué ocurre si desea gestar años después?",
                        "opciones": [
                            {"t": "Suspender toda anticoncepción durante la quimioterapia porque el alquilante es anticonceptivo", "ok": False, "ir": "n3", "fb": "La quimioterapia es teratogénica y nunca garantiza anticoncepción segura."},
                            {"t": "Prohibir permanentemente cualquier embarazo futuro por riesgo absoluto de recaída", "ok": False, "ir": "n3", "fb": "Falso; la gestación tras tratamiento controlado no aumenta el riesgo de recaída (estudio POSITIVE)."},
                            {"t": "Añadir agonista GnRH coadyuvante durante quimio para función endocrina y anticoncepción segura", "ok": True, "ir": "fin", "fb": "Correcto. Protege la función ovárica endocrina como coadyuvante y evita embarazos teratogénicos durante terapia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Elegiste vitrificación de ovocitos por inicio aleatorio sin retrasar quimioterapia, añadiste letrozol y prevención estricta de SHO, e integraste agonista de GnRH solo como coadyuvante durante la quimioterapia.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCO Guideline Update: Fertility Preservation in People With Cancer (J Clin Oncol)", "anio": 2025, "url": "https://pubmed.ncbi.nlm.nih.gov/40106739/"},
                {"nombre": "ESHRE Guideline: Female fertility preservation (Hum Reprod Open)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/33225079/"},
                {"nombre": "ASRM Committee Opinion: Fertility preservation in patients with medical indications (Fertil Steril)", "anio": 2026, "url": "https://doi.org/10.1016/j.fertnstert.2025.12.001"},
                {"nombre": "ASRM Ethics Committee Opinion: Planned oocyte cryopreservation (Fertil Steril)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38430080/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b5-malformaciones-mullerianas-cirugia",
            "numero": 5,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Malformaciones müllerianas complejas y cirugía reproductiva",
            "subtitulo": "Embriología mülleriana y asociación renal (OHVIRA), comparación diagnóstica ASRM MAC 2021 frente a ESHRE/ESGE 2013, ecografía 3D y resonancia magnética pélvica, metroplastia histeroscópica segura y control del déficit hídrico, cirugía tubárica (hidrosálpinx y recanalización) y miomectomía reproductiva",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Guía visual de malformaciones müllerianas y cirugía reproductiva: parámetros ASRM 2021 frente a ESHRE/ESGE 2013 para útero septado y bicorne, metroplastia bipolar, salpingectomía por hidrosálpinx y miomectomía FIGO 0–2",
            "preguntaInicial": "Acude una mujer de 30 años con dos pérdidas en el primer trimestre y ecografía 3D que reporta dos cavidades uterinas: indentación interna de 1.8 cm, ángulo interno de 65° y hendidura fúndica externa de 0.3 cm; además se detecta hidrosálpinx unilateral derecho de 3.2 cm previo a FIV. ¿Cómo clasificas la anomalía uterina según ASRM 2021, qué estudio adicional obligatorio solicitas y cuál es la secuencia quirúrgica segura?",
            "resumen": {
                "intro": "Las anomalías congénitas de los conductos müllerianos se presentan en cuatro a siete por ciento de la población general y hasta en quince por ciento de mujeres con pérdida gestacional recurrente, mientras que la patología tubárica y miomatosa sigue siendo causa mayor de infertilidad mecánica y falla de implantación. Para el residente de tercer año de Ginecología y Obstetricia, dominar la clasificación ASRM MAC 2021 frente a ESHRE/ESGE 2013, elegir la imagen pélvica adecuada, prevenir complicaciones fatales en histeroscopía y aplicar criterios quirúrgicos estrictos en hidrosálpinx y miomas optimiza radicalmente el pronóstico reproductivo.",
                "secciones": [
                    {
                        "titulo": "Embriología de los conductos de Müller y malformaciones obstructivas",
                        "rotulos": [
                            "Elongación, fusión y reabsorción septal",
                            "Asociación embrionaria con vía urinaria",
                            "Síndrome OHVIRA (Herlyn-Werner-Wunderlich)",
                            "Agenesia uterovaginal (MRKH)",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b5-svg-mullerianas-asrm",
                            "Cuadro comparativo ASRM MAC 2021 frente a ESHRE/ESGE 2013, criterios diagnósticos por imagen, seguridad en metroplastia histeroscópica, hidrosálpinx y miomas.",
                        ),
                        "puntos": [
                            "En ausencia de hormona antimülleriana y bajo la regulación de genes HOXA y WNT4, los conductos paramesonéfricos (de Müller) desarrollan el útero, las trompas uterinas y los dos tercios superiores de la vagina entre las semanas seis y doce de vida embrionaria. Este proceso incluye elongación caudal, fusión en línea media, canalización y reabsorción craneocaudal del tabique intermedio. Las fallas en cada etapa explican respectivamente la agenesia, el útero unicorne, didelfo/bicorne y septado.",
                            "Dado que los conductos mesonéfricos (de Wolff) actúan como inductores guía para la migración correcta de los conductos de Müller y originan simultáneamente los riñones y uréteres, veinte a treinta por ciento de las pacientes con malformaciones uterovaginales asocian anomalías renales y urinarias (agenesia renal unilateral, riñón ectópico o en herradura). Por ello, toda paciente con diagnóstico de anomalía mülleriana requiere evaluación renal obligatoria mediante ultrasonido o resonancia.",
                            "El síndrome OHVIRA (hemivagina obstruida con anomalía renal ipsilateral, también conocido como Herlyn-Werner-Wunderlich) combina útero didelfo, hemivagina ciega obstruida y agenesia renal ipsilateral. Suele manifestarse en la adolescencia poco después de la menarquia con dismenorrea severa progresiva, masa paravaginal dolorosa e incluso menstruaciones aparentemente normales procedentes del hemiútero no obstruido. Su tratamiento es la resección amplia del tabique vaginal obstructivo, evitando hemihisterectomías innecesarias.",
                            "El síndrome de Mayer-Rokitansky-Küster-Hauser (MRKH) constituye la agenesia congénita de útero y porción superior de vagina en mujeres con cariotipo 46,XX, ovarios funcionales y caracteres sexuales secundarios normales. Se diferencia del síndrome de insensibilidad completa a andrógenos (46,XY) por vello púbico y axilar conservado y perfil androgénico femenino. Su manejo integra dilatación vaginal progresiva no quirúrgica (Frank) como primera línea, apoyo psicológico y evaluación de opciones reproductivas.",
                        ],
                    },
                    {
                        "titulo": "Clasificación ASRM MAC 2021 frente a ESHRE/ESGE 2013",
                        "rotulos": [
                            "Estructura anatómica ESHRE/ESGE 2013",
                            "Crítica de sobrediagnóstico del septo",
                            "Categorías y umbrales ASRM MAC 2021",
                            "Diferencia entre septado, bicorne y arcuato",
                        ],
                        "puntos": [
                            "El consenso europeo ESHRE/ESGE 2013 introdujo un sistema descriptivo tridimensional muy útil para nombrar con precisión cualquier combinación: U (útero: U0 normal, U1 dismórfico, U2 septado, U3 bicorporal, U4 hemiútero, U5 aplásico, U6 no clasificado), C (cérvix C0 a C4) y V (vagina V0 a V4). Su claridad anatómica facilita describir anomalías obstructivas complejas que antes no encajaban en categorías rígidas.",
                            "Sin embargo, la crítica clínica más relevante a ESHRE/ESGE 2013 radica en su definición de útero septado como cualquier indentación interna mayor del cincuenta por ciento del grosor de la pared uterina. Diversos estudios comparativos demostraron que ese criterio relativo sobreclasifica como úteros septados variantes anatómicas normales (anteriormente arcuatos), lo cual incrementa el riesgo de metroplastias histeroscópicas innecesarias en pacientes fértiles.",
                            "La clasificación de la Sociedad Americana de Medicina Reproductiva (ASRM MAC 2021, liderada por Pfeifer) organiza nueve categorías descriptivas acompañadas de una herramienta gráfica interactiva: agenesia mülleriana, agenesia cervical, útero unicorne, didelfo, bicorne, septado, septo longitudinal vaginal, anomalías relacionadas con dietilestilbestrol y malformaciones complejas. Mantiene criterios morfométricos estrictos que reflejan mejor el riesgo reproductivo real.",
                            "Según ASRM MAC 2021, el útero septado exige una indentación fúndica interna mayor de un centímetro, ángulo interno agudo menor de noventa grados y contorno fúndico externo liso o con hendidura menor de un centímetro. En cambio, el útero bicorne presenta una hendidura externa mayor o igual a un centímetro que divide los dos cuernos miometriales. Una indentación interna igual o menor de un centímetro con ángulo mayor o igual a noventa grados se considera variante normal (arcuato) sin indicación quirúrgica.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico por imagen: ecografía 3D coronal y resonancia magnética",
                        "rotulos": [
                            "Ecografía 3D como estándar inicial",
                            "Resonancia magnética en anomalías complejas",
                            "Abandono de laparoscopía diagnóstica",
                            "Estudio obligatorio de tracto renal",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Aplicación de la ecografía transvaginal tridimensional en plano coronal verdadero y exploración renal dirigida para caracterizar malformaciones müllerianas sin radiación.",
                        ),
                        "puntos": [
                            "La ecografía transvaginal tridimensional (preferentemente en fase lútea cuando el endometrio es grueso y ecogénico) constituye el estándar de primera línea para evaluar la cavidad uterina. Permite obtener el plano coronal verdadero alineado con los ostia tubáricos y el contorno fúndico externo, diferenciando con precisión cercana al noventa y cinco a cien por ciento un útero septado de uno bicorne o normal sin exponer a la paciente a radiación ionizante.",
                            "La resonancia magnética pélvica representa el patrón de referencia no invasivo para malformaciones complejas, anomalías cervicales o vaginales obstructivas (como OHVIRA), evaluación de cuernos uterinos rudimentarios con endometrio funcional (riesgo de hematometra o embarazo en cuerno rudimentario) y sospecha concomitante de adenomiosis o miomas múltiples. Permite delimitar con exactitud planos musculares y contenido hemático en colecciones obstruidas.",
                            "A diferencia de décadas pasadas, cuando se exigía laparoscopía más histeroscopía combinada solo para distinguir un útero septado de un bicorne, hoy la laparoscopía puramente diagnóstica ha sido abandonada en anomalías no complejas. La combinación de ecografía 3D y resonancia magnética reserva la intervención quirúrgica exclusivamente para casos con indicación terapéutica comprobada.",
                            "La histerosalpingografía ya no es el estudio de elección para clasificar anomalías müllerianas porque únicamente dibuja la luz interna y no muestra el contorno seroso externo (siendo imposible distinguir útero septado de bicorne solo con radiología). Su papel actual se enfoca en confirmar permeabilidad tubárica. Independientemente de la técnica elegida, todo informe debe documentar número, posición y morfología de ambos riñones.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 15 años acude con dismenorrea severa desde la menarquia hace seis meses; reporta menstruaciones regulares y tumoración quística paravaginal dolorosa. La resonancia muestra dos cuerpos uterinos, hemivagina derecha distendida con líquido hemático y ausencia del riñón derecho. ¿Qué síndrome diagnosticas y qué cirugía planeas?",
                            "respuesta": "Se trata de un síndrome OHVIRA (hemivagina obstruida con anomalía renal ipsilateral / Herlyn-Werner-Wunderlich). El tratamiento curativo consiste en resección quirúrgica amplia del tabique vaginal obstructivo con drenaje del hematocolpos (conservando ambos úteros y evitando resecar el hemiútero), preservando fertilidad futura y aliviando inmediatamente la dismenorrea.",
                        },
                    },
                    {
                        "titulo": "Metroplastia histeroscópica: indicaciones, técnica y déficit hídrico",
                        "rotulos": [
                            "Indicaciones según ASRM 2024",
                            "Contraindicación en útero bicorne",
                            "Tijera fría, energía bipolar y déficit hídrico",
                            "Cuidados posoperatorios y prevención de sinequias",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Normas de asepsia quirúrgica, montaje estéril de torre histeroscópica, prevención de perforación e intoxicación hídrica y bioseguridad en cirugía reproductiva.",
                        ),
                        "puntos": [
                            "Según la guía basada en evidencia de ASRM 2024 sobre útero septado, la metroplastia histeroscópica está claramente indicada en mujeres con pérdida gestacional recurrente, antecedente de parto pretérmino atribuible al septo o infertilidad sin otra causa tras consejería compartida. En mujeres asintomáticas sin historial obstétrico previo no se recomienda cirugía rutinaria universal, sino una decisión individualizada ponderando deseos reproductivos y riesgos.",
                            "La diferenciación previa al quirófano es vital: resecar por error un útero bicorne mediante histeroscopía produce perforación fúndica masiva, hemorragia y lesión intestinal. El útero bicorne no se trata por histeroscopía; la metroplastia abdominal de Strassman se reserva excepcionalmente para pérdidas recurrentes repetidas tras descartar cualquier otra causa. En útero unicorne con cuerno rudimentario no comunicante y endometrio funcional, se realiza escisión laparoscópica del cuerno para prevenir hematometra, endometriosis y embarazo ectópico cornual.",
                            "La metroplastia histeroscópica se ejecuta preferentemente en fase folicular temprana con tijera fría o energía bipolar (evitando energía monopolar con soluciones hipotónicas como glicina por mayor riesgo de hiponatremia dilucional, edema cerebral y muerte). Se secciona el septo a nivel equidistante entre ambos ostia bajo visión directa (opcionalmente con guía ecográfica transabdominal) dejando al menos diez milímetros de miometrio fúndico remanente. El déficit hídrico máximo recomendado es 2,500 mL con solución isotónica bipolar (750–1,000 mL con hipotónica monopolar).",
                            "Tras la resección se vigila hemostasia y se valora prevención de sinequias intrauterinas (barreras antiadherentes de ácido hialurónico o revisión histeroscópica de segunda vista en septos extensos; no hay consenso universal de balón o estrógenos obligatorios en septos simples). Se aconseja posponer la concepción entre dos y tres meses para permitir reepitelización endometrial completa antes de una transferencia embrionaria o embarazo espontáneo.",
                        ],
                    },
                    {
                        "titulo": "Cirugía tubárica contemporánea: hidrosálpinx frente a recanalización",
                        "rotulos": [
                            "Impacto embriotóxico del hidrosálpinx",
                            "Salpingectomía previa a FIV (ASRM 2021)",
                            "Recanalización tras oclusión tubárica",
                            "Fimbrioplastia en enfermedad distal leve",
                        ],
                        "puntos": [
                            "El hidrosálpinx corresponde a la dilatación tubárica distal obstruida y llena de líquido inflamatorio seroso. Múltiples estudios y metaanálisis demuestran que su presencia reduce casi a la mitad las tasas de implantación y nacido vivo en ciclos de fertilización in vitro y duplica el riesgo de aborto temprano. Ello obedece a tres mecanismos: reflujo mecánico que arrastra el embrión, toxicidad directa sobre el embrión por citocinas y especies reactivas, y menor expresión endometrial de integrinas.",
                            "En consecuencia, la opinión ASRM 2021 sobre el papel de la cirugía tubárica en la era de la reproducción asistida recomienda firmemente realizar salpingectomía laparoscópica unilateral o bilateral antes de la transferencia embrionaria en pacientes con hidrosálpinx visible por ecografía. Si existen adherencias pélvicas densas (pelvis congelada) que vuelven peligrosa la disección del mesosálpinx, la oclusión tubárica proximal laparoscópica constituye una alternativa eficaz, preservando al máximo la vascularidad ovárica.",
                            "La reanastomosis o recanalización tubárica microquirúrgica (laparotómica o robótica/laparoscópica) ofrece una alternativa atractiva a la FIV en mujeres jóvenes (menores de treinta y cinco años) con esterilización quirúrgica previa que desean múltiples embarazos, poseen buena reserva ovárica, longitud tubárica residual mayor o igual a cuatro centímetros (ideal tras anillo o clip, peor tras electrocoagulación extensa) y pareja con espermatobioscopía normal. Debe advertirse mayor riesgo subsecuente de embarazo ectópico tubárico.",
                            "En enfermedad tubárica distal leve a moderada (fimbrias parcialmente preservadas sin fibrosis parietal gruesa ni hidrosálpinx masivo) en pacientes jóvenes, la fimbrioplastia o neosalpingostomía laparoscópica puede ofrecer embarazo espontáneo razonable. En cambio, en enfermedad tubárica severa, daño bipolar o pacientes mayores de treinta y ocho años, los resultados quirúrgicos son pobres y procede derivar directamente a fertilización in vitro.",
                        ],
                    },
                    {
                        "titulo": "Miomectomía reproductiva: criterios FIGO, abordaje y parto futuro",
                        "rotulos": [
                            "Miomas submucosos FIGO 0–2 y STEP-W",
                            "Miomas intramurales sin distorsión",
                            "Vía histeroscópica frente a laparoscópica",
                            "Riesgo de rotura uterina y cesárea futura",
                        ],
                        "puntos": [
                            "La guía ASRM 2017 sobre manejo de miomas en pacientes asintomáticas con infertilidad concluye con evidencia sólida que los miomas que distorsionan la cavidad endometrial —especialmente los submucosos FIGO tipo 0 (completamente intracavitarios), tipo 1 (menos de cincuenta por ciento intramural) y tipo 2 (cincuenta por ciento o más intramural)— disminuyen la implantación y elevan las pérdidas tempranas. Su resección mejora significativamente las tasas clínicas de embarazo.",
                            "Por el contrario, los miomas subserosos puros (FIGO tipos 6 y 7) no comprometen la fertilidad ni ameritan cirugía profiláctica salvo compresión pélvica sintomática o tamaño masivo que impida acceso folicular en FIV. Respecto a los miomas intramurales sin distorsión cavitaria (FIGO tipos 3 a 5), la evidencia sigue siendo mixta; suele individualizarse miomectomía si miden más de cuatro o cinco centímetros, provocan sangrado abundante o existen fallas repetidas de implantación embrionaria con embriones euploides.",
                            "La vía quirúrgica se define por tamaño, número y profundidad: los miomas FIGO 0 y 1 (y seleccionados tipo 2 menores de tres a cuatro centímetros) se abordan por histeroscopía (aplicando la puntuación STEP-W de Lasmar para estimar complejidad, penetración, tamaño, extensión basal y localización). Debe respetarse estrictamente el límite de déficit hídrico y nunca emplear morceladores eléctricos no contenidos por riesgo de diseminación accidental de leiomiosarcoma oculto; los intramurales múltiples o grandes requieren laparoscopía con sutura multicapa o minilaparotomía.",
                            "Toda miomectomía profunda o con entrada extensa a la cavidad endometrial exige documentar detalladamente el espesor miometrial reconstruido en la nota quirúrgica y aconsejar un intervalo preconcepcional de tres a seis meses. En gestaciones futuras aumenta el riesgo de rotura uterina (por lo que se programa cesárea electiva si hubo apertura amplia cavitaria o resección miometrial extensa) y de hemorragia posparto, aplicando preparación activa con los umbrales OMS/FIGO/ICM 2025 (>=300 mL con inestabilidad o >=500 mL en 24 horas).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen quirúrgico: anomalías müllerianas, hidrosálpinx y miomas",
                    "columnas": ["Patología", "Criterio clave", "Cirugía recomendada", "Cuidado / advertencia"],
                    "filas": [
                        ["Útero septado (ASRM 2021)", "Interna >1 cm, ángulo <90°, externa <1 cm", "Metroplastia histeroscópica bipolar/tijera", "Déficit isotónico <=2,500 mL; dejar >=10 mm fondo"],
                        ["Útero bicorne (ASRM 2021)", "Hendidura fúndica externa >=1 cm", "NO histeroscopía (conservador habitual)", "Alto riesgo de perforación fúndica"],
                        ["OHVIRA", "Didelfo + hemivagina ciega + agenesia renal", "Resección amplia de tabique vaginal", "Conservar ambos úteros; vigilar riñón único"],
                        ["Hidrosálpinx previo a FIV", "Dilatación tubárica visible en ecografía", "Salpingectomía laparoscópica (u oclusión)", "Duplica éxito en FIV; cuidar vascularidad ovárica"],
                        ["Mioma FIGO 0–2", "Distorsiona cavidad endometrial", "Miomectomía histeroscópica (STEP-W)", "Evitar morcelación no contenida; evaluar déficit"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar metroplastia histeroscópica en un útero diagnosticado sin plano coronal 3D o RM: alto riesgo de perforar catastróficamente un útero bicorne.",
                    "Déficit hídrico >1,000 mL con solución hipotónica monopolar (glicina) o >2,500 mL con isotónica bipolar en histeroscopía: suspender procedimiento inmediatamente por riesgo de hiponatremia severa y edema cerebral.",
                    "Omitir el estudio renal en cualquier malformación mülleriana diagnosticada (hasta 20–30 % asocian anomalía renal ipsilateral).",
                    "Transferir embriones en FIV dejando sin tratar un hidrosálpinx visible por ecografía: reduce casi a la mitad la probabilidad de nacido vivo.",
                    "No documentar en la nota quirúrgica de miomectomía si existió entrada a cavidad endometrial: impide planear correctamente la vía de nacimiento futura y el riesgo de rotura uterina.",
                ],
                "perlas": [
                    "ASRM MAC 2021 exige indentación interna >1 cm, ángulo <90° y hendidura externa <1 cm para definir útero septado, evitando el sobrediagnóstico de ESHRE/ESGE 2013.",
                    "La ecografía 3D en plano coronal verdadero y la RM pélvica sustituyen la laparoscopía puramente diagnóstica en anomalías müllerianas.",
                    "Ante toda malformación uterovaginal, evalúa siempre ambos riñones; en OHVIRA coexisten útero didelfo, hemivagina obstruida y agenesia renal ipsilateral.",
                    "El hidrosálpinx visible en ecografía reduce casi 50 % el éxito en FIV por efecto embriotóxico y mecánico; la salpingectomía previa es estándar de oro.",
                    "Los miomas FIGO 0, 1 y 2 que distorsionan cavidad se resecan para mejorar fertilidad; los subserosos puros (FIGO 6–7) no afectan implantación por sí mismos.",
                    "Nunca resecar histeroscópicamente un útero bicorne ni exceder el límite seguro de déficit hídrico (2,500 mL con solución isotónica bipolar).",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al cierre del bloque 5: malformaciones müllerianas complejas y cirugía reproductiva. Aquí un centímetro en la ecografía 3D puede separar una resección segura de una perforación uterina.",
                "puentes": [
                    "Partimos de la embriología mülleriana y su estrecha relación con el aparato renal, revisando OHVIRA y el síndrome de MRKH.",
                    "Después contrastamos los criterios de ESHRE/ESGE 2013 frente a los umbrales estrictos de ASRM MAC 2021 para evitar sobreoperar úteros arcuatos.",
                    "Ahora definimos la estrategia de imagen: por qué la ecografía 3D coronal y la resonancia magnética desplazaron a la laparoscopía diagnóstica.",
                    "Entramos a quirófano histeroscópico para revisar indicaciones ASRM 2024 de metroplastia, energía bipolar segura y límites de déficit hídrico.",
                    "Luego abordamos la cirugía tubárica moderna: por qué tratar el hidrosálpinx antes de FIV y cuándo ofrecer recanalización tras oclusión.",
                    "Terminamos con miomectomía reproductiva según clasificación FIGO, puntuación STEP-W y el seguimiento obstétrico del útero cicatrizado.",
                ],
                "cierre": "La cirugía reproductiva exitosa combina diagnóstico anatómico exacto, respeto tisular mínimo y prevención de complicaciones obstétricas futuras. Repasen las doce tarjetas y resuelvan el caso clínico final del bloque.",
            },
            "tarjetas": [
                card("¿Qué tres criterios morfométricos definen útero septado en ASRM MAC 2021?", "Indentación fúndica interna >1 cm, ángulo interno <90° y hendidura fúndica externa <1 cm."),
                card("¿Qué criterio diferencia el útero bicorne del septado según ASRM MAC 2021?", "El útero bicorne posee una hendidura fúndica externa >=1 cm que divide ambos cuernos miometriales."),
                card("¿Por qué ESHRE/ESGE 2013 ha sido criticada respecto al útero septado?", "Porque usar >50 % del grosor de la pared uterina tiende a sobrediagnosticar úteros septados y sobreindicar metroplastias en variantes normales."),
                card("¿Qué tríada integra el síndrome OHVIRA (Herlyn-Werner-Wunderlich)?", "Útero didelfo, hemivagina obstruida (hematocolpos unilateral) y agenesia renal ipsilateral."),
                card("¿Qué porcentaje aproximado de malformaciones müllerianas asocia anomalías renales o urinarias?", "Entre 20 y 30 %, debido a la inducción embriológica compartida con los conductos mesonéfricos de Wolff."),
                card("¿Por qué la histerosalpingografía no permite diferenciar un útero septado de uno bicorne?", "Porque solo contrasta la cavidad interna sin visualizar el contorno seroso fúndico externo."),
                card("¿Cuáles son los límites máximos de déficit hídrico en histeroscopía según solución?", "Hasta 2,500 mL con solución isotónica (energía bipolar) y 750–1,000 mL con solución hipotónica (glicina monopolar)."),
                card("¿Qué grosor mínimo de miometrio fúndico se busca preservar al finalizar una metroplastia histeroscópica?", "Al menos 10 mm de miometrio en el fondo uterino para prevenir perforación y rotura uterina futura."),
                card("¿Qué impacto produce un hidrosálpinx visible en ecografía sobre la tasa de nacido vivo en FIV?", "Reduce casi en 50 % las tasas de implantación y nacido vivo y duplica el riesgo de aborto temprano."),
                card("¿Cuál es el manejo quirúrgico de elección ante hidrosálpinx previo a FIV (ASRM 2021)?", "Salpingectomía laparoscópica previa a la transferencia embrionaria (u oclusión proximal si existe pelvis congelada)."),
                card("¿Qué tipos de miomas FIGO tienen indicación respaldada de resección en infertilidad asintomática?", "Los que distorsionan la cavidad endometrial: submucosos FIGO 0, 1 y 2 (no los subserosos puros 6 y 7)."),
                card("¿Qué longitud tubárica residual mínima favorece una recanalización microquirúrgica exitosa?", "Longitud residual >=4 cm en mujeres jóvenes (<35 años) con buena reserva ovárica y semen normal."),
            ],
            "preguntas": [
                preg(1, "Según ASRM MAC 2021, ¿qué hallazgo en plano coronal 3D corresponde a un útero septado?", [
                    ("Indentación interna de 0.7 cm con ángulo obtuso de 120°", False, "Corresponde a variante normal (arcuato) sin indicación de metroplastia."),
                    ("Hendidura fúndica externa de 2.1 cm dividiendo ambos cuernos", False, "Define un útero bicorne, en el cual está contraindicada la resección histeroscópica."),
                    ("Indentación interna >1 cm, ángulo <90° y hendidura externa <1 cm", True, "Cumple los criterios morfométricos estrictos de útero septado de ASRM MAC 2021."),
                    ("Ausencia completa de útero y vagina superior con ovarios normales", False, "Corresponde a agenesia mülleriana o síndrome de MRKH."),
                ]),
                preg(2, "Una adolescente de 14 años presenta dismenorrea progresiva, ciclos regulares y masa paravaginal dolorosa. ¿Qué órgano es obligatorio estudiar además de la pelvis?", [
                    ("Glándula paratiroides", False, "No existe relación embriológica con malformaciones müllerianas."),
                    ("Riñones y vías urinarias (sospecha de OHVIRA)", True, "Hasta 20–30 % de anomalías müllerianas asocian malformación renal, como agenesia ipsilateral en OHVIRA."),
                    ("Páncreas endocrino", False, "No está vinculado embriológicamente a los conductos de Wolff/Müller."),
                    ("Bazo accesorio", False, "No forma parte del tamizaje asociado a anomalías uterovaginales."),
                ]),
                preg(3, "¿Cuál es la principal desventaja de la histerosalpingografía para clasificar un útero doble?", [
                    ("Exige anestesia general e ingreso hospitalario", False, "Se realiza de forma ambulatoria sin anestesia."),
                    ("Solo visualiza la cavidad interna y no muestra el contorno fúndico externo", True, "Por ello es incapaz de distinguir con fiabilidad un útero septado de uno bicorne."),
                    ("No permite evaluar permeabilidad de las trompas uterinas", False, "Al contrario, su papel actual sigue siendo evaluar permeabilidad tubárica."),
                    ("No utiliza medio de contraste ni radiación", False, "Precisamente emplea fluoroscopía y contraste radiopaco."),
                ]),
                preg(4, "¿Qué energía y medio de distensión reducen al mínimo el riesgo de intoxicación hídrica e hiponatremia grave durante metroplastia histeroscópica?", [
                    ("Energía monopolar con glicina sin control de balance", False, "Conlleva el mayor riesgo de hiponatremia dilucional, edema cerebral y muerte."),
                    ("Energía bipolar o tijera fría con solución salina isotónica (déficit <=2,500 mL)", True, "El uso de electrolito isotónico y el monitoreo estricto del déficit hídrico son el estándar de seguridad."),
                    ("Láser de CO2 con insuflación directa de aire ambiente", False, "El aire en cavidad uterina comporta riesgo mortal de embolia gaseosa."),
                    ("Aspiración manual endouterina sin visualización directa", False, "No corrige un septo fibromuscular ni ofrece seguridad anatómica."),
                ]),
                preg(5, "¿En cuál malformación está estrictamente contraindicada la resección histeroscópica del tabique fúndico?", [
                    ("Útero septado completo con PGR", False, "La metroplastia histeroscópica sí está indicada tras consejería."),
                    ("Útero subseptado con dos pérdidas previas", False, "Es una indicación clásica de corrección histeroscópica."),
                    ("Útero bicorne", True, "El divisor es miometrio de pared completa con hendidura externa >=1 cm; resecarlo perfora el útero."),
                    ("Tabique vaginal longitudinal sintomático aislado", False, "Se corrige por vía vaginal, no representa riesgo fúndico."),
                ]),
                preg(6, "¿Por qué ASRM 2021 recomienda realizar salpingectomía laparoscópica antes de FIV en una paciente con hidrosálpinx visible en ecografía?", [
                    ("Porque el hidrosálpinx duplica la tasa de ovulación múltiple", False, "No afecta el número de folículos antrales ni la ovulación."),
                    ("Porque el líquido inflamatorio ejerce efecto mecánico y embriotóxico, reduciendo éxito casi 50 %", True, "Tratarlo antes de transferir duplica la probabilidad de implantación y nacido vivo."),
                    ("Porque permite lograr embarazo espontáneo bilateral inmediatamente después", False, "La salpingectomía bilateral elimina la concepción natural y se indica precisamente antes de FIV."),
                    ("Porque elimina por completo el riesgo de embarazo ectópico en cualquier localización", False, "Aún puede ocurrir embarazo ectópico intersticial o cervical aunque es mucho más raro."),
                ]),
                preg(7, "¿Qué afirmación resume correctamente la guía ASRM 2017 sobre miomas en mujeres asintomáticas con infertilidad?", [
                    ("Todo mioma subseroso mayor de 2 cm debe operarse antes de intentar embarazo", False, "Los subserosos puros (FIGO 6–7) no afectan fertilidad ni justifican cirugía profiláctica."),
                    ("Los miomas FIGO 0, 1 y 2 que distorsionan la cavidad deben resecarse para mejorar embarazo", True, "Su extirpación mejora significativamente las tasas clínicas de gestación y reduce aborto temprano."),
                    ("La miomectomía intramural profunda nunca requiere vigilancia obstétrica especial", False, "Aumenta riesgo de rotura uterina y exige documentar apertura cavitaria."),
                    ("El uso de morceladores eléctricos abiertos es obligatorio en todo mioma gigante", False, "Se evita la morcelación no contenida por riesgo de diseminación de sarcoma oculto."),
                ]),
                preg(8, "¿Cuál es la primera línea de manejo para crear una neovagina funcional en una paciente con síndrome de MRKH (46,XX)?", [
                    ("Histerectomía radical preventiva", False, "No existe útero funcional que extirpar en MRKH clásico."),
                    ("Metroplastia abdominal de Strassman", False, "Indicación excepcional de útero bicorne, no aplicable en agenesia uterovaginal."),
                    ("Resección del tabique vaginal transverso con balón gástrico", False, "MRKH presenta agenesia de los dos tercios superiores de vagina, no un tabique transverso simple."),
                    ("Terapia de dilatación vaginal progresiva no quirúrgica (técnica de Frank)", True, "Alcanza altas tasas de éxito anatómico y funcional con mínima morbilidad y sin cicatrices quirúrgicas."),
                ]),
            ],
            "caso": {
                "titulo": "Anomalía mülleriana asociada a hidrosálpinx previo a FIV",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 30 años con dos pérdidas de primer trimestre e infertilidad secundaria. La ecografía 3D coronal muestra indentación interna de 1.8 cm, ángulo interno de 65° y hendidura fúndica externa de 0.3 cm; además se visualiza hidrosálpinx derecho de 3.2 cm. ¿Cómo clasificas la anomalía uterina según ASRM MAC 2021 y qué estudio adicional indicas?",
                        "opciones": [
                            {"t": "Útero bicorne; no requiere estudios adicionales", "ok": False, "ir": "n1", "fb": "La hendidura externa es menor de 1 cm (<1 cm), por lo que NO es útero bicorne."},
                            {"t": "Útero septado (ASRM 2021); solicitar ultrasonido renal para descartar anomalías asociadas", "ok": True, "ir": "n2", "fb": "Correcto. Cumple >1 cm interno, <90° ángulo y <1 cm externo; siempre se evalúan ambos riñones."},
                            {"t": "Variante normal arcuato; proceder directo a FIV con hidrosálpinx", "ok": False, "ir": "n1", "fb": "Ni es arcuato (indentación >1 cm y ángulo agudo) ni debe ignorarse un hidrosálpinx previo a FIV."},
                        ],
                    },
                    "n2": {
                        "texto": "El ultrasonido renal es normal. Se planea cirugía reproductiva combinada (metroplastia histeroscópica más laparoscopía para el hidrosálpinx) antes de FIV. ¿Cuál es la combinación técnica más segura?",
                        "opciones": [
                            {"t": "Resección monopolar con glicina hasta 3,000 mL de déficit más aspiración simple del hidrosálpinx", "ok": False, "ir": "n2", "fb": "Déficit mortal con glicina y la aspiración simple tiene altísima recidiva en hidrosálpinx."},
                            {"t": "Metroplastia de Strassman abdominal y cistectomía ovárica bilateral", "ok": False, "ir": "n2", "fb": "Cirugía excesiva, invasiva e inadecuada tanto para útero septado como para hidrosálpinx."},
                            {"t": "Metroplastia histeroscópica bipolar isotónica (déficit <=2,500 mL) y salpingectomía derecha laparoscópica", "ok": True, "ir": "n3", "fb": "Exacto. Combina corrección uterina segura preservando >=10 mm de fondo y eliminación definitiva del líquido embriotóxico."},
                        ],
                    },
                    "n3": {
                        "texto": "La cirugía concluye sin incidentes con déficit isotónico de 400 mL y preservación de 12 mm de fondo uterino. ¿Cuánto tiempo de espera aconsejas antes de la transferencia embrionaria y cuál es la ventaja principal lograda?",
                        "opciones": [
                            {"t": "Esperar 2 a 3 meses para reepitelización endometrial; casi duplica éxito en FIV y reduce aborto", "ok": True, "ir": "fin", "fb": "Correcto. Permite cicatrización adecuada endometrial y maximiza implantación y nacido vivo."},
                            {"t": "Transferir el embrión a las 48 horas del quirófano", "ok": False, "ir": "n3", "fb": "Un endometrio cruento recién resecado impide la implantación y aumenta sinequias."},
                            {"t": "Esperar cinco años con estrógenos en dosis altas continuas", "ok": False, "ir": "n3", "fb": "Retraso innecesario y sin respaldo científico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Aplicaste los criterios exactos de ASRM MAC 2021 para distinguir útero septado frente a bicorne, solicitaste tamizaje renal, ejecutaste metroplastia bipolar segura con control estricto del déficit hídrico y trataste el hidrosálpinx antes de FIV.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASRM Müllerian Anomalies Classification 2021 (Pfeifer et al., Fertil Steril)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34736650/"},
                {"nombre": "ESHRE/ESGE Consensus Classification of Female Genital Tract Congenital Anomalies (Grimbizis et al., Hum Reprod)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23785289/"},
                {"nombre": "ASRM Guideline: Evidence-based diagnosis and treatment for uterine septum (Fertil Steril)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38556964/"},
                {"nombre": "ASRM Committee Opinion: Role of tubal surgery in the era of ART (Fertil Steril)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33642065/"},
                {"nombre": "ASRM Guideline: Removal of myomas in asymptomatic patients to improve fertility (Fertil Steril)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28865538/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(5, build_lessons(), anio="R3")
