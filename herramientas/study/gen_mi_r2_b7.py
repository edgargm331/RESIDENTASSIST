"""Generador de Medicina Interna R2 Bloque 7: Endocrinología Intermedia, Neurología, POCUS e Investigación.
Produce apps/study/galeria/mi-r2-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r2-b7-svg-hipofisis-suprarrenal",
        "Patología hipofisaria y suprarrenal en Medicina Interna R2",
        "Prolactinoma · Acromegalia/Cushing · Hipopituitarismo · Deficiencia de AVP · Incidentaloma",
        [
            ("Adenomas Selares", "Prolactinoma, acromegalia y enfermedad de Cushing", "PRL >200 ng/mL (descartar efecto gancho): cabergolina 1a línea. Acromegalia: IGF-1 + supresión GH con glucosa. Cushing: dex 1 mg, CLU 24 h y cortisol salival."),
            ("Hipopituitarismo", "Sustitución secuencial y apoplejía hipofisaria", "SIEMPRE inicia hidrocortisona ANTES que levotiroxina para evitar crisis suprarrenal. Apoplejía con déficit visual: hidrocortisona 100 mg IV y neurocirugía urgente."),
            ("Deficiencia AVP", "Poliuria hipotónica (>50 mL/kg/d) y copeptina", "OsmU <300 mOsm/kg sin diuresis osmótica. Copeptina estimulada <4.9 pmol/L confirma deficiencia de AVP (DDAVP); basal >=21.4 confirma resistencia renal."),
            ("Incidentaloma", "ESE/ENSAT 2023: malignidad (UH) y función", "TC simple <=10 UH homogéneo = benigno sin seguimiento. Todo incidentaloma lleva dex 1 mg (MACS >1.8 mcg/dL); bloqueo alfa 7-14 d ANTES de beta en feocromocitoma."),
        ],
        nota="En masas suprarrenales nunca realices biopsia percutánea sin descartar feocromocitoma; en hipopituitarismo siempre protege primero el eje corticosuprarrenal.",
    )
    write_clinical_svg(
        "mi-r2-b7-svg-neurologia-intermedia",
        "Neurología intermedia para el internista R2",
        "Epilepsia ILAE · Parkinson · Demencias · Esclerosis múltiple · Guillain-Barré · Miastenia",
        [
            ("Epilepsia/Parkinson", "Selección racional de FAC y protección de levodopa", "Evita valproato en mujeres en edad fértil y bloqueadores Na+ en generalizada. En Parkinson NUNCA suspendas levodopa ni uses haloperidol o metoclopramida."),
            ("Demencias", "Alzheimer, vascular, frontotemporal y cuerpos de Lewy", "Descarta delirium, B12, TSH e hidrocefalia normotensiva. En demencia con cuerpos de Lewy (fluctuaciones, alucinaciones visuales, REM): evitar antipsicóticos."),
            ("Esclerosis Múltiple", "Criterios McDonald (DIS + DIT) y brote agudo", "DIS en >=2 de 4 zonas típicas; DIT por captación heterogénea o bandas oligoclonales en LCR. Brote: metilprednisolona 1 g IV 3-5 d; diferenciar de NMOSD/MOGAD."),
            ("SGB y Miastenia", "Regla respiratoria 20/30/40 e inmunoterapia urgente", "CVF <20 mL/kg, PIM >-30 o PEM <40 cmH2O indican intubación temprana. SGB: IgIV o plasmaféresis (NO esteroides). Miastenia: evitar aminoglucósidos, quinolonas y Mg2+."),
        ],
        nota="En debilidad neuromuscular aguda vigila capacidad vital y función bulbar de forma seriada: nunca esperes a la desaturación o hipercapnia para asegurar la vía aérea.",
    )
    write_clinical_svg(
        "mi-r2-b7-svg-geriatria-beers",
        "Medicina del adulto mayor y síndromes geriátricos",
        "VGI · AGS Beers 2023 / STOPP-START v3 · Fragilidad · Sarcopenia EWGSOP2 · Caídas · Incontinencia",
        [
            ("VGI y Farmacología", "Cuatro dominios y cascada de prescripción", "Evalúa esfera clínica, funcional (Katz/Lawton), mental (CAM/Mini-Cog/GDS) y social. Busca siempre causas reversibles y evita tratar efectos adversos con más fármacos."),
            ("Beers y STOPP/START", "Deprescripción segura y prevención de omisiones", "Evita BZD, anticolinérgicos, AINEs crónicos, glibenclamida y antipsicóticos en demencia (Beers 2023). START previene omitir anticoagulación en FA o antirresortivos."),
            ("Fragilidad/Sarcopenia", "Fenotipo Fried, CFS y algoritmo EWGSOP2", "EWGSOP2 prioriza fuerza muscular baja (<27 kg H / <16 kg M o 5 sillas >15 s) + masa baja + marcha <=0.8 m/s. Pilar: ejercicio multicomponente y proteína 1.0-1.2 g/kg/d."),
            ("Caídas e Incontinencia", "FRIDs, ortostatismo y nemotecnia DIAPPERS", "Revisa FRIDs, TUG >=12 s y presión ortostática. Descarta causas transitorias de incontinencia (DIAPPERS); prefiere mirabegrón sobre oxibutinina en vejiga hiperactiva."),
        ],
        nota="En el adulto mayor, un síntoma atípico como delirium, caída o abatimiento funcional suele ser la primera manifestación de una enfermedad aguda grave.",
    )
    write_clinical_svg(
        "mi-r2-b7-svg-pocus-protocolos",
        "Ultrasonido a la cabecera del paciente (POCUS)",
        "Pulmón BLUE · VCI/VExUS · FoCUS 4 ventanas · eFAST/TVP · Protocolo RUSH en choque",
        [
            ("Pulmón (BLUE)", "Líneas A, líneas B, derrame y neumotórax", "Líneas B bilaterales difusas = edema pulmonar. Deslizamiento pleural o líneas B descartan neumotórax; punto pulmonar lo confirma 100 %. Derrame: signo de columna."),
            ("VCI y Congestión", "Estimación de PAD y límites hemodinámicos", "VCI <=2.1 cm y colapso >50 % sugiere PAD ~3 mmHg; VCI >2.1 cm y colapso <50 % sugiere PAD ~15 mmHg. VExUS detecta congestión venosa en porta, hepáticas y riñón."),
            ("FoCUS Cardiaco", "PLAX, PSAX, A4C y subcostal en 5 preguntas", "Evalúa contractilidad VI (EPSS >10 mm), derrame pericárdico (anterior a aorta descendente) con colapso VD/AD, y sobrecarga VD (VD:VI >=1 y signo de la D)."),
            ("eFAST, TVP y RUSH", "Bomba, tanque y tuberías en choque indiferenciado", "eFAST: Morison, esplenorrenal, pelvis, subxifoideo y tórax. Compresión venosa femoral/poplítea para TVP; aorta >=3 cm = AAA. RUSH clasifica choque en <5 minutos."),
        ],
        nota="El POCUS responde preguntas clínicas dicotómicas integradas a tu probabilidad pretest; corrobora siempre en dos planos y reevalúa dinámicamente tras cada intervención.",
    )
    write_clinical_svg(
        "mi-r2-b7-svg-metodologia-pico",
        "Metodología de la investigación y protocolo de tesis",
        "PICO/FINER · Diseños epidemiológicos · Sesgos · Bioestadística · Regresión · Bioética",
        [
            ("PICO y Diseños", "Pregunta clínica, criterios FINER y jerarquía", "Estructura P-I-C-O y evalúa Factible, Interesante, Novedosa, Ética y Relevante. Transversal (prevalencia), casos-controles (OR), cohorte (RR/HR) y ECA (causalidad/ITT)."),
            ("Sesgos y Reporte", "Selección, información, confusión y red EQUATOR", "Los sesgos no se arreglan aumentando n. Controla confusión por aleatorización o regresión; reporta modificación de efecto por estratos. Usa CONSORT, STROBE y PRISMA."),
            ("Bioestadística", "Normalidad, pruebas bivariadas e IC 95 %", "Normal: media/DE, t de Student/ANOVA/Pearson. No paramétrica: mediana/RIC, Mann-Whitney/Wilcoxon/Kruskal/Spearman. Categóricas: Chi2/Fisher/McNemar. NNT = 1/RAR."),
            ("Modelos y Bioética", "Regresión multivariable, supervivencia y NOM-012", "Lineal (continua), logística (dicotómica, ORa), Cox/Kaplan-Meier (tiempo al evento, HRa). Cumple Helsinki, Belmont, clasificación de riesgo (Art. 17 LGS) y dictamen de Comités."),
        ],
        nota="Un buen protocolo de tesis comienza con una pregunta PICO acotada, variables operacionalizadas sin ambigüedad y aprobación ética antes de capturar el primer registro.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Patología hipofisaria y suprarrenal
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b7-hipofisis-suprarrenal",
            "numero": 1,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Patología hipofisaria y suprarrenal",
            "subtitulo": "Adenomas hipofisarios (prolactinoma, acromegalia, enfermedad de Cushing), hipopituitarismo, diabetes insípida e incidentaloma suprarrenal",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmos bioquímicos y radiológicos de adenomas hipofisarios, hipopituitarismo, deficiencia de AVP e incidentaloma suprarrenal (ESE/ENSAT 2023)",
            "preguntaInicial": "Una mujer de 49 años con hipertensión de reciente inicio y diabetes tipo 2 descontrolada acude con una TC abdominal solicitada por dolor lumbar que muestra un nódulo suprarrenal izquierdo de 3.2 cm con atenuación de 24 UH sin contraste: ¿qué estudios hormonales ordenas primero, cuándo sospechas carcinoma o feocromocitoma y qué error preoperatorio podría resultar fatal?",
            "resumen": {
                "intro": "La patología hipofisaria y suprarrenal exige del internista R2 integrar la fisiología de los ejes neuroendocrinos con pruebas dinámicas bien indicadas e interpretación crítica de la neuroimagen y tomografía abdominal. Solicitar perfiles hormonales al azar genera falsos positivos, cirugías innecesarias y crisis endocrinas evitables. En esta lección abordarás los adenomas hipofisarios funcionantes, el reemplazo secuencial seguro del hipopituitarismo, la apoplejía selar, el diagnóstico moderno de la deficiencia de arginina vasopresina y la estratificación integral del incidentaloma suprarrenal según guías vigentes.",
                "secciones": [
                    {
                        "titulo": "1. Abordaje del adenoma hipofisario y manejo del prolactinoma",
                        "rotulos": [
                            "Clasificación selar y compromiso neurooftalmológico",
                            "Hiperprolactinemia: efecto gancho y macroprolactina",
                            "Efecto de tallo frente a prolactinoma verdadero",
                            "Agonistas dopaminérgicos y criterios quirúrgicos",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-hipofisis-suprarrenal",
                            "Mapa integrador de síndromes hipofisarios, reemplazo secuencial del hipopituitarismo, deficiencia de AVP e incidentaloma suprarrenal.",
                        ),
                        "puntos": [
                            "Los adenomas hipofisarios se clasifican en microadenomas (<10 mm) y macroadenomas (>=10 mm) mediante RM selar contrastada de cortes finos. Todo macroadenoma en contacto con el quiasma óptico exige campimetría computarizada para documentar hemianopsia bitemporal y tamizaje hormonal completo de los ejes anteriores, incluso en hallazgos incidentales.",
                            "Ante hiperprolactinemia descarta primero embarazo, hipotiroidismo primario (TRH estimula lactotropos), ERC y fármacos antidopaminérgicos (risperidona, haloperidol, metoclopramida, verapamilo). En asintomáticos solicita macroprolactina por precipitación con PEG; en cambio, ante un macroadenoma grande con prolactina moderada (<100–200 ng/mL), repite la muestra con dilución 1:100 para descartar el efecto gancho (hook effect).",
                            "La magnitud de la prolactina orienta la etiología: concentraciones >200–250 ng/mL (y habitualmente >500 ng/mL) son diagnósticas de macroprolactinoma, mientras que elevaciones leves-moderadas (40–150 ng/mL) con macroadenoma suelen corresponder a un adenoma no funcionante que comprime el tallo hipofisario interrumpiendo el tono dopaminérgico (efecto de tallo o stalk effect).",
                            "El tratamiento de primera línea del prolactinoma —micro o macroadenoma, incluso con defecto campimétrico— es médico con agonistas dopaminérgicos. La cabergolina supera a la bromocriptina en eficacia, reducción tumoral y tolerabilidad; la cirugía transesfenoidal se reserva para resistencia real, intolerancia, fístula de LCR o apoplejía con pérdida visual aguda.",
                        ],
                    },
                    {
                        "titulo": "2. Acromegalia y enfermedad de Cushing: confirmación y localización",
                        "rotulos": [
                            "Tamizaje y confirmación bioquímica de acromegalia",
                            "Manejo multimodal y comorbilidades de acromegalia",
                            "Pruebas de primera línea en sospecha de Cushing",
                            "Diferenciación ACTH-dependiente y muestreo petroso",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Flujo diagnóstico y terapéutico de adenomas hipofisarios funcionantes (prolactinoma, acromegalia, Cushing) y masas suprarrenales.",
                        ),
                        "puntos": [
                            "En sospecha de acromegalia (crecimiento acral, prognatismo, hiperhidrosis, túnel del carpo, SAOS o artropatía) jamás pidas GH basal aislada por su secreción pulsátil. El tamizaje de elección es IGF-1 ajustado por edad y sexo; se confirma con falta de supresión de GH tras carga oral de 75 g de glucosa (nadir >=0.4–1.0 ng/mL según ensayo).",
                            "Confirmada la acromegalia y localizado el adenoma en RM selar, la resección transesfenoidal es primera línea. Si persiste actividad se emplean análogos de somatostatina (octreótido LAR, lanreótido, pasireótido), pegvisomant o cabergolina; realiza colonoscopía de tamizaje al diagnóstico, tamizaje de SAOS y control cardiometabólico estrecho.",
                            "En sospecha de síndrome de Cushing excluye primero glucocorticoides exógenos (orales, inyectados, tópicos, inhalados o productos naturistas). Se requieren al menos dos pruebas de primera línea anormales: supresión nocturna con 1 mg de dexametasona (cortisol 8:00 h >1.8 mcg/dL), cortisol salival nocturno (>=2 muestras) o cortisol libre urinario de 24 horas (>=2 recolecciones).",
                            "Confirmado el hipercortisolismo endógeno, la ACTH clasifica el origen: ACTH suprimida (<5–10 pg/mL) indica causa suprarrenal (TC abdominal); ACTH >20 pg/mL indica origen ACTH-dependiente (enfermedad de Cushing ~80 % vs ectópico ~20 % en carcinoide o microcítico pulmonar). Si la RM selar es negativa o <6 mm, el muestreo bilateral de senos petrosos inferiores (BIPSS) confirma enfermedad de Cushing con gradiente central/periférico >=2 basal o >=3 estimulado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 44 años presenta macroadenoma hipofisario de 2.8 cm con hemianopsia bitemporal y prolactina reportada en 68 ng/mL. Antes de enviarlo a resección quirúrgica como adenoma no funcionante, ¿qué solicitud de laboratorio puede cambiar radicalmente su manejo?",
                            "respuesta": "Repetir la prolactina sérica con dilución 1:100 para descartar efecto gancho (hook effect): si la prolactina real supera 1,000–2,000 ng/mL se trata de un macroprolactinoma gigante cuyo tratamiento inicial de elección es cabergolina oral y no cirugía inmediata.",
                        },
                    },
                    {
                        "titulo": "3. Hipopituitarismo y emergencia por apoplejía hipofisaria",
                        "rotulos": [
                            "Etiología y orden clásico de pérdida hormonal",
                            "Evaluación correcta de ejes adrenal y tiroideo central",
                            "Regla de oro del reemplazo hormonal secuencial",
                            "Reconocimiento y manejo de apoplejía hipofisaria",
                        ],
                        "puntos": [
                            "El hipopituitarismo surge por macroadenomas, cirugía o radioterapia selar, necrosis posparto tras hemorragia obstétrica (síndrome de Sheehan), trauma craneal, enfermedades infiltrativas o hipofisitis autoinmune e inducida por inmunoterapia oncológica (anti-CTLA-4). En lesiones expansivas lentas suele perderse primero GH y gonadotropinas, luego TSH y finalmente ACTH, aunque la hipofisitis puede afectar ACTH de manera precoz.",
                            "Interpreta siempre la hormona trófica junto a su glándula diana: un cortisol 8:00 h <3 mcg/dL confirma insuficiencia suprarrenal secundaria y >15–18 mcg/dL la excluye; valores intermedios requieren prueba de cosintropina 250 mcg (recordando posibles falsos negativos en las primeras 4–6 semanas tras lesión aguda). En hipotiroidismo central la T4 libre está baja con TSH baja o normal; nunca uses la TSH para diagnosticar ni ajustar levotiroxina.",
                            "Regla de seguridad crítica: inicia SIEMPRE el reemplazo glucocorticoide (hidrocortisona 15–25 mg/día repartida) ANTES de administrar levotiroxina en panhipopituitarismo o déficit de ACTH no excluido. La hormona tiroidea acelera el metabolismo hepático del cortisol residual y puede precipitar una crisis suprarrenal letal con choque e hiponatremia.",
                            "La apoplejía hipofisaria es una emergencia neuroendocrina por hemorragia o infarto súbito en un adenoma, manifestándose con cefalea en trueno, oftalmoplejía (pares III, IV o VI), pérdida visual aguda e hipotensión. Indica de inmediato hidrocortisona 100 mg IV en bolo seguida de 50 mg cada 6 horas, reanimación hidroelectrolítica, RM selar urgente y valoración neuroquirúrgica para descompresión transesfenoidal ante compromiso visual o deterioro neurológico.",
                        ],
                    },
                    {
                        "titulo": "4. Deficiencia de arginina vasopresina (diabetes insípida) y poliuria",
                        "rotulos": [
                            "Nueva nomenclatura y confirmación de poliuria hipotónica",
                            "Causas centrales, renales y polidipsia primaria",
                            "Prueba de privación de agua y papel de la copeptina",
                            "Tratamiento seguro con desmopresina y prevención de hiponatremia",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-hipofisis-suprarrenal",
                            "Diferenciación fisiopatológica de la poliuria hipotónica mediante osmolaridad urinaria, desmopresina y copeptina estimulada.",
                        ),
                        "puntos": [
                            "Las sociedades internacionales de endocrinología recomiendan reemplazar el término clásico de diabetes insípida por deficiencia de arginina vasopresina (AVP-D, antes central) y resistencia a arginina vasopresina (AVP-R, antes nefrogénica) para evitar confusiones letales con diabetes mellitus en hospitalización. El diagnóstico exige documentar poliuria real (>50 mL/kg/24 h o >3 litros/día en adulto) de carácter hipotónico (osmolaridad urinaria <300 mOsm/kg), excluyendo previamente causas de diuresis osmótica como hiperglucemia, manitol o sobrecarga de urea.",
                            "La deficiencia de AVP obedece a daño neurohipofisario o hipotalámico por neurocirugía selar, craneofaringioma, metástasis, hipofisitis o trauma craneal; la resistencia a AVP adquirida del adulto suele ser inducida por litio, hipercalcemia, hipokalemia grave o recuperación de uropatía obstructiva; y la polidipsia primaria se asocia a trastornos psiquiátricos o alteración del centro de la sed, cursando habitualmente con sodio sérico en el límite inferior normal.",
                            "Clásicamente se utilizaba la prueba supervisada de privación de agua seguida de desmopresina (en AVP-D la osmolaridad urinaria incrementa >50 % tras desmopresina; en AVP-R completa cambia <10 %). Sin embargo, la medición de copeptina —fragmento estable cosecretado equimolarmente con AVP— ha transformado el diagnóstico: una copeptina basal >=21.4 pmol/L confirma resistencia renal sin privación hídrica, mientras que una copeptina <4.9 pmol/L tras estimulación osmótica con solución salina hipertónica (Na >147–150 mEq/L) distingue AVP-D de polidipsia primaria con precisión superior al 96 %.",
                            "El tratamiento de la deficiencia de AVP consiste en desmopresina (oral, sublingual o intranasal), ajustada a la dosis mínima que controle la nicturia y poliuria y permitiendo un breve periodo semanal de escape diurético para prevenir hiponatremia dilucional; mientras el mecanismo de la sed esté intacto, el libre acceso al agua protege contra hipernatremia grave. En la resistencia a AVP se corrige la causa subyacente (valorando suspender litio), se prescribe dieta hiposódica/baja en proteínas y se añade hidroclorotiazida o amilorida (que bloquea la entrada de litio por canales ENaC).",
                        ],
                    },
                    {
                        "titulo": "5. Incidentaloma suprarrenal: estratificación radiológica (ESE/ENSAT 2023)",
                        "rotulos": [
                            "Definición clínica y las dos preguntas obligatorias",
                            "Criterio de benignidad de <=10 UH en TC sin contraste",
                            "Manejo de masas indeterminadas y riesgo de carcinoma",
                            "Contraindicación de biopsia percutánea sin descartar feocromocitoma",
                        ],
                        "puntos": [
                            "Un incidentaloma suprarrenal se define como una masa suprarrenal >=1 cm descubierta inesperadamente en un estudio de imagen practicado por una indicación distinta a la sospecha de patología adrenal. Su prevalencia alcanza 3–7 % en mayores de 50 años y supera 10 % en octogenarios; aunque alrededor de 75–80 % corresponden a adenomas corticales benignos no funcionantes, todo hallazgo obliga a responder sistemáticamente dos interrogantes: si existe riesgo de malignidad y si la lesión es hormonalmente activa.",
                            "La guía conjunta ESE/ENSAT 2023 establece la tomografía abdominal sin contraste como primera herramienta discriminativa: toda masa homogénea con densidad de atenuación <=10 Unidades Hounsfield (UH) tiene un valor predictivo negativo prácticamente absoluto para malignidad (adenoma rico en lípidos benigno). Si la lesión es homogénea y <=10 UH, la actualización 2023 confirma que NO requiere estudios de imagen de seguimiento adicionales independientemente de su tamaño.",
                            "Cuando la lesión es heterogénea o presenta atenuación >10 UH se clasifica como radiológicamente indeterminada y requiere evaluación individualizada: en nódulos homogéneos <4 cm con densidad entre 11 y 20 UH suele bastar nueva imagen a los 6–12 meses o caracterización con TC de lavado, RM con desplazamiento químico o FDG-PET. En contraste, lesiones >=4 cm con >20 UH, bordes irregulares, necrosis o crecimiento >20 % (y >=5 mm) elevan la sospecha de carcinoma adrenocortical y ameritan discusión en comité multidisciplinario para adrenalectomía (abierta si hay sospecha de invasión local).",
                            "La biopsia suprarrenal percutánea guiada por imagen está formalmente CONTRAINDICADA en el abordaje rutinario del incidentaloma: no distingue de forma fiable entre adenoma y carcinoma adrenocortical, conlleva riesgo de siembra tumoral en el trayecto de la aguja y puede precipitar una tormenta catecolaminérgica letal si se punciona un feocromocitoma inadvertido. Solo se considera excepcionalmente ante sospecha de metástasis de un cáncer extraadrenal conocido cuando modifique la conducta oncológica y SIEMPRE tras exclusión bioquímica de feocromocitoma.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 61 años sin antecedente oncológico tiene un incidentaloma suprarrenal derecho homogéneo de 2.4 cm con atenuación de 4 UH en TC sin contraste, normotensa y con potasio normal. Según ESE/ENSAT 2023, ¿qué pruebas hormonales y seguimiento radiológico están indicados?",
                            "respuesta": "Por ser homogénea con <=10 UH es benigna y NO requiere nuevas TC de seguimiento ni tamizaje obligado de feocromocitoma si está asintomática; sí debe realizarse obligatoriamente prueba de supresión con 1 mg de dexametasona para descartar secreción autónoma leve de cortisol (MACS).",
                        },
                    },
                    {
                        "titulo": "6. Estudio funcional suprarrenal: MACS, feocromocitoma e hiperaldosteronismo",
                        "rotulos": [
                            "Secreción autónoma leve de cortisol (MACS)",
                            "Tamizaje bioquímico del feocromocitoma",
                            "Bloqueo alfa previo obligatorio en feocromocitoma",
                            "Hiperaldosteronismo primario y muestreo venoso suprarrenal",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Protocolo funcional de masas suprarrenales: supresión con dexametasona 1 mg, metanefrinas fraccionadas, ARR y preparación preoperatoria.",
                        ),
                        "puntos": [
                            "La guía ESE/ENSAT 2023 recomienda realizar la prueba de supresión nocturna con 1 mg de dexametasona en TODOS los pacientes con incidentaloma suprarrenal para detectar secreción autónoma leve de cortisol (MACS, antes denominada Cushing subclínico). Un cortisol sérico post-dexametasona >1.8 mcg/dL (50 nmol/L) en ausencia de estigmas clásicos de Cushing define MACS, entidad estrechamente ligada a hipertensión resistente, diabetes tipo 2, dislipidemia, fracturas vertebrales y mayor mortalidad cardiovascular; en pacientes con comorbilidades atribuibles y perfil quirúrgico favorable se valora adrenalectomía laparoscópica con cobertura esteroidea perioperatoria.",
                            "El tamizaje de feocromocitoma mediante metanefrinas fraccionadas libres en plasma o en orina de 24 horas (pruebas de mayor sensibilidad, >95 %) es indispensable en todo incidentaloma con densidad >10 UH, lesión heterogénea, antecedentes genéticos (NEM 2, VHL, NF1, SDHx) o síntomas paroxísticos (cefalea, palpitaciones, diaforesis, hipertensión lábil). Elevaciones mayores a dos o tres veces el límite superior de normalidad son altamente específicas tras descartar fármacos interferentes como antidepresivos tricíclicos o simpaticomiméticos.",
                            "Confirmado un feocromocitoma, la preparación preoperatoria durante 7 a 14 días es vital para prevenir arritmias e hipotensión posresectiva: se inicia bloqueo alfa-adrenérgico estricto (doxazosina selectiva o fenoxibenzamina no selectiva) acompañado de dieta rica en sodio e hidratación liberal para reexpandir el volumen intravascular contraído. El betabloqueador SOLO puede agregarse después de alcanzar bloqueo alfa adecuado para controlar taquicardia refleja; iniciar un betabloqueador primero bloquea la vasodilatación beta-2 y desata vasoconstricción alfa sin oposición con crisis hipertensiva y edema pulmonar catastróficos.",
                            "En todo paciente con incidentaloma suprarrenal acompañado de hipertensión arterial o hipokalemia debe solicitarse la relación aldosterona/actividad de renina plasmática (ARR) como tamizaje de hiperaldosteronismo primario (corrigiendo primero la hipokalemia y ajustando fármacos interferentes como espironolactona o eplerenona). Una vez confirmado bioquímicamente el exceso de aldosterona, en pacientes >35 años candidatos a cirugía se indica muestreo venoso suprarrenal (AVS) para diferenciar un adenoma unilateral (curable con adrenalectomía) de hiperplasia suprarrenal bilateral (manejo médico con antagonistas del receptor mineralocorticoide).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de pruebas diagnósticas y reglas de oro hipófisis-suprarrenal",
                    "columnas": ["Entidad clínica", "Prueba inicial de elección", "Confirmación / localización", "Manejo o regla de seguridad crítica"],
                    "filas": [
                        ["Prolactinoma", "PRL sérica (dilución 1:100 si macroadenoma)", "RM selar contrastada + campimetría", "Cabergolina 1a línea (aun con defecto visual)"],
                        ["Acromegalia", "IGF-1 ajustado a edad y sexo", "Supresión GH con 75 g glucosa + RM selar", "Cirugía transesfenoidal + tamizaje de colon/SAOS"],
                        ["Enfermedad de Cushing", ">=2 de: Dex 1 mg, CLU 24 h, salival nocturno", "ACTH (>20) + RM selar / BIPSS si <6 mm", "Descartar esteroides exógenos; resección selectiva"],
                        ["Hipopituitarismo / Apoplejía", "Cortisol 8 h, T4L/TSH, LH/FSH, IGF-1", "Cosintropina 250 mcg si cortisol intermedio", "SIEMPRE hidrocortisona ANTES que levotiroxina"],
                        ["Incidentaloma suprarrenal", "TC sin contraste + Dex 1 mg (MACS)", "Metanefrinas (>10 UH) y ARR (si HTA/hipoK+)", "NO biopsiar sin descartar feo; bloqueo alfa antes de beta"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar levotiroxina antes de sustituir glucocorticoides en un paciente con hipopituitarismo: puede desencadenar una crisis suprarrenal fulminante.",
                    "Administrar un betabloqueador antes del bloqueo alfa-adrenérgico en un feocromocitoma: provoca vasoconstricción alfa sin oposición y crisis hipertensiva mortal.",
                    "Indicar biopsia percutánea de un incidentaloma suprarrenal sin haber excluido previamente feocromocitoma o cuando se sospecha carcinoma adrenocortical primario.",
                    "Asumir que un macroadenoma selar con prolactina de 60 ng/mL es no funcionante sin repetir la determinación con dilución 1:100 para descartar efecto gancho.",
                ],
                "perlas": [
                    "El prolactinoma es el único adenoma hipofisario cuyo tratamiento de primera elección es médico (cabergolina) incluso en macroadenomas con afección del campo visual.",
                    "En hipotiroidismo central la TSH suele ser normal o baja; el diagnóstico y la titulación de levotiroxina se guían siempre por la T4 libre, nunca por la TSH.",
                    "Una copeptina basal >=21.4 pmol/L confirma resistencia renal a AVP sin privación de agua, y <4.9 pmol/L tras salina hipertónica diagnostica deficiencia de AVP con precisión >96 %.",
                    "Según ESE/ENSAT 2023, un incidentaloma suprarrenal homogéneo con <=10 UH en TC sin contraste es benigno y no necesita estudios de imagen de control, pero sí prueba de dexametasona 1 mg.",
                    "En feocromocitoma el orden preoperatorio es innegociable: primero bloqueo alfa durante 7–14 días con expansión de volumen y sal, y solo después betabloqueador si persiste taquicardia.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el bloque siete de Medicina Interna R2 explorando la endocrinología intermedia hipófisis-suprarrenal. Hoy aprenderás a diagnosticar adenomas funcionantes sin caer en trampas de laboratorio, a proteger el eje corticosuprarrenal en hipopituitarismo y apoplejía, a usar copeptina en poliuria hipotónica y a estratificar incidentalomas suprarrenales con el rigor de las guías ESE/ENSAT 2023.",
                "puentes": [
                    "Iniciemos con el abordaje de los adenomas selares y las trampas bioquímicas del prolactinoma como el efecto gancho y el efecto de tallo.",
                    "Pasemos ahora a la confirmación y localización exacta de la acromegalia y la enfermedad de Cushing ACTH-dependiente.",
                    "Revisemos la sustitución hormonal secuencial en hipopituitarismo y la conducta de urgencia frente a una apoplejía hipofisaria.",
                    "Abordemos la nueva nomenclatura de la deficiencia de arginina vasopresina y el salto diagnóstico que aporta la copeptina.",
                    "Entremos a la estratificación radiológica del incidentaloma suprarrenal con el punto de corte de diez Unidades Hounsfield.",
                    "Cerremos con el estudio funcional completo: MACS, bloqueo alfa obligatorio en feocromocitoma y muestreo venoso en hiperaldosteronismo.",
                ],
                "cierre": "Recuerda las tres salvaguardas de oro de esta clase: hidrocortisona antes que levotiroxina, bloqueo alfa antes que betabloqueador y nunca biopsiar una suprarrenal sin excluir feocromocitoma. Consolidemos todo en el caso clínico.",
            },
            "guias": [
                {"nombre": "Fassnacht M et al. — European Society of Endocrinology Clinical Practice Guidelines on the Management of Adrenal Incidentalomas (ESE/ENSAT 2023)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37318239/"},
                {"nombre": "Fleseriu M et al. — Consensus on Diagnosis and Management of Cushing's Disease: A Guideline Update (Pituitary Society / Lancet Diabetes Endocrinol)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34687601/"},
                {"nombre": "Petersenn S et al. — Diagnosis and Management of Prolactin-Secreting Pituitary Adenomas: Pituitary Society International Consensus", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37670148/"},
                {"nombre": "Fleseriu M et al. — Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice Guideline", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27736313/"},
                {"nombre": "Arima H et al. — Changing the Name of Diabetes Insipidus: Arginine Vasopressin Deficiency and Resistance (Endocrine Society / ESE)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/36283995/"},
            ],
            "tarjetas": [
                card("¿Qué es el 'efecto gancho' (hook effect) en un macroadenoma hipofisario y cómo se descarta?", "Falso resultado moderadamente bajo de prolactina por saturación de anticuerpos del ensayo ante niveles masivos; se descarta repitiendo la prolactina con dilución 1:100."),
                card("¿Cuál es el tratamiento de primera elección de un macroprolactinoma incluso cuando produce hemianopsia bitemporal?", "Agonistas dopaminérgicos (cabergolina de preferencia sobre bromocriptina), que normalizan la prolactina y reducen rápidamente el tamaño tumoral."),
                card("¿Cuál es la prueba inicial de tamizaje y la prueba confirmatoria de acromegalia?", "Tamizaje: IGF-1 sérico ajustado por edad y sexo; confirmación: prueba de supresión de GH tras carga oral de 75 g de glucosa."),
                card("¿Cuáles son las tres pruebas de primera línea para confirmar síndrome de Cushing endógeno?", "Supresión nocturna con 1 mg de dexametasona (>1.8 mcg/dL), cortisol salival nocturno (>=2 muestras) y cortisol libre urinario de 24 horas (>=2 recolecciones)."),
                card("En síndrome de Cushing ACTH-dependiente con RM selar negativa o lesión <6 mm, ¿qué estudio define el origen hipofisario vs ectópico?", "Muestreo bilateral de senos petrosos inferiores (BIPSS): gradiente central/periférico >=2 basal o >=3 tras estímulo confirma enfermedad de Cushing."),
                card("En un paciente con panhipopituitarismo, ¿qué hormona debe sustituirse obligatoriamente antes que la levotiroxina y por qué?", "Glucocorticoides (hidrocortisona), porque iniciar levotiroxina primero acelera el metabolismo del cortisol y precipita una crisis suprarrenal aguda."),
                card("¿Cómo se monitorea el ajuste de dosis de levotiroxina en el hipotiroidismo central?", "Mediante concentraciones séricas de T4 libre (meta en la mitad superior del rango normal), nunca mediante TSH."),
                card("¿Cuál es la conducta inmediata ante la sospecha clínica de apoplejía hipofisaria?", "Administrar hidrocortisona 100 mg IV en bolo (seguida de 50 mg c/6 h), estabilizar volemia/electrolitos, realizar RM selar urgente y valoración neuroquirúrgica."),
                card("¿Cómo interpretas la copeptina plasmática en el diagnóstico diferencial de poliuria hipotónica?", "Copeptina basal >=21.4 pmol/L confirma resistencia renal a AVP; copeptina estimulada <4.9 pmol/L con salina hipertónica confirma deficiencia de AVP."),
                card("Según ESE/ENSAT 2023, ¿qué hallazgo en TC simple clasifica un incidentaloma suprarrenal como benigno sin necesidad de seguimiento radiológico?", "Masa homogénea con densidad de atenuación <=10 Unidades Hounsfield (UH) en tomografía sin contraste."),
                card("¿Qué es el MACS en el estudio del incidentaloma suprarrenal y con qué prueba se diagnostica?", "Secreción autónoma leve de cortisol (sin estigmas clásicos de Cushing), diagnosticada universalmente mediante cortisol >1.8 mcg/dL tras 1 mg nocturno de dexametasona."),
                card("¿Por qué está contraindicado iniciar betabloqueadores antes del bloqueo alfa en un feocromocitoma?", "Porque el bloqueo beta-2 vasodilatador deja una estimulación alfa-1 vasoconstrictora sin oposición, desencadenando crisis hipertensiva grave y edema agudo pulmonar."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 38 años consulta por cefalea frontal, disminución de libido y hemianopsia bitemporal. Su RM selar revela un macroadenoma de 3.4 cm; la prolactina inicial sin diluir se reporta en 82 ng/mL. Al repetirla con dilución 1:100 resulta en 3,850 ng/mL. ¿Cuál es el tratamiento inicial de elección?",
                    [
                        "Resección transesfenoidal emergente antes de iniciar fármacos",
                        "Cabergolina oral con seguimiento campimétrico, bioquímico y por RM",
                        "Radioterapia estereotáctica fraccionada como primera línea",
                        "Octreótido LAR intramuscular mensual",
                    ],
                    1,
                    "La dilución 1:100 desenmascaró un efecto gancho confirmando macroprolactinoma gigante; la cabergolina es el tratamiento de primera línea aun con compresión quiasmática.",
                ),
                preg(
                    "Una mujer de 46 años presenta aumento del número de calzado, separación dental, hipertensión arterial y síndrome del túnel del carpo bilateral. ¿Qué combinación diagnóstica establece correctamente el diagnóstico de acromegalia?",
                    [
                        "Medición aislada de GH basal matutina mayor a 1 ng/mL sin otras pruebas",
                        "Cortisol libre urinario de 24 horas y ACTH plasmática",
                        "Elevación de IGF-1 ajustado a edad/sexo confirmada con falta de supresión de GH tras carga oral de 75 g de glucosa",
                        "Prueba de estimulación con cosintropina de 250 mcg",
                    ],
                    2,
                    "Debido a la secreción pulsátil de GH, el tamizaje de acromegalia se hace con IGF-1 y se confirma mediante prueba de supresión de GH con 75 g de glucosa oral.",
                ),
                preg(
                    "Una mujer de 34 años con hipertensión de difícil control, estrías violáceas anchas y debilidad proximal tiene cortisol tras 1 mg de dexametasona de 9.4 mcg/dL, dos cortisoles salivales nocturnos elevados y ACTH plasmática en 68 pg/mL. Su RM hipofisaria no muestra lesión definida. ¿Cuál es el siguiente paso diagnóstico de mayor precisión?",
                    [
                        "Muestreo bilateral de senos petrosos inferiores (BIPSS) para diferenciar enfermedad de Cushing de ACTH ectópico",
                        "Adrenalectomía bilateral inmediata",
                        "Repetir prolactina con dilución 1:100",
                        "Iniciar ketoconazol sin buscar el sitio de origen",
                    ],
                    0,
                    "En síndrome de Cushing ACTH-dependiente sin adenoma hipofisario claro (>=6–10 mm) en RM, el BIPSS es el estándar de oro para distinguir fuente hipofisaria de secreción ectópica.",
                ),
                preg(
                    "Un paciente de 55 años operado hace un año de un macroadenoma hipofisario acude por fatiga intensa, bradicardia, hiponatremia de 128 mEq/L, T4 libre baja (0.5 ng/dL), TSH normal-baja (0.9 mUI/L) y cortisol matutino a las 8:00 h de 2.1 mcg/dL. ¿Cuál es la secuencia terapéutica obligatoria?",
                    [
                        "Iniciar levotiroxina 100 mcg/día de inmediato y evaluar cortisol un mes después",
                        "Iniciar hidrocortisona primero y, una vez cubierta la insuficiencia suprarrenal, iniciar levotiroxina monitorizada con T4 libre",
                        "Administrar únicamente solución salina hipertónica al 3 % sin hormonas",
                        "Iniciar propiltiouracilo y betabloqueador",
                    ],
                    1,
                    "En hipopituitarismo con déficit de cortisol y T4L baja debe reemplazarse siempre hidrocortisona ANTES que levotiroxina para prevenir una crisis suprarrenal; la levotiroxina se titula con T4 libre.",
                ),
                preg(
                    "Un varón de 60 años presenta cefalea súbita en trueno, diplopía con ptosis izquierda (parálisis del III par), deterioro visual agudo y PA de 82/48 mmHg; la TC urgente muestra masa selar con componente hiperdenso hemorrágico. ¿Cuál es la intervención farmacológica inmediata prioritaria?",
                    [
                        "Desmopresina intranasal en dosis única",
                        "Cabergolina 2 mg por sonda nasogástrica",
                        "Hidrocortisona 100 mg IV en bolo seguida de dosis de estrés más reanimación hídrica y valoración neuroquirúrgica urgente",
                        "Anticoagulación plena con enoxaparina por sospecha de trombosis venosa",
                    ],
                    2,
                    "La apoplejía hipofisaria conlleva altísimo riesgo de insuficiencia suprarrenal aguda; la administración inmediata de hidrocortisona IV salva la vida mientras se coordina descompresión neuroquirúrgica.",
                ),
                preg(
                    "Un hombre de 52 años con antecedente de resección de craneofaringioma desarrolla diuresis de 6.2 L/día con sodio sérico de 149 mEq/L y osmolaridad urinaria de 140 mOsm/kg. ¿Qué estudio confirma deficiencia de AVP frente a polidipsia primaria y cuál es su tratamiento de mantenimiento?",
                    [
                        "Copeptina estimulada baja (<4.9 pmol/L) o aumento >50 % de Uosm tras DDAVP; manejo con desmopresina permitiendo escapes breves para evitar hiponatremia",
                        "Copeptina basal >25 pmol/L; manejo exclusivo con amilorida",
                        "Hemoglobina glucosilada; manejo con insulina basal",
                        "Aldosterona sérica; manejo con espironolactona",
                    ],
                    0,
                    "La deficiencia de arginina vasopresina cursa con poliuria hipotónica, hipernatremia y respuesta marcada a desmopresina (con copeptina baja); el mantenimiento con DDAVP debe evitar sobretratamiento e hiponatremia.",
                ),
                preg(
                    "Una paciente de 58 años asintomática con hipertensión grado 1 tiene en TC abdominal sin contraste un incidentaloma suprarrenal izquierdo homogéneo de 2.8 cm con densidad de 6 UH. De acuerdo con la guía ESE/ENSAT 2023, ¿cuál es el abordaje más adecuado?",
                    [
                        "Programar biopsia percutánea guiada por TC para descartar carcinoma adrenocortical",
                        "Indicar adrenalectomía laparoscópica inmediata por tamaño >2 cm",
                        "Solicitar supresión nocturna con 1 mg de dexametasona y relación aldosterona/renina (por HTA); no requiere imagen de seguimiento por ser <=10 UH homogénea",
                        "Repetir TC contrastada cada 3 meses durante 5 años sin perfil hormonal",
                    ],
                    2,
                    "ESE/ENSAT 2023 establece que una lesión homogénea <=10 UH es benigna y no precisa imagen de control, pero exige descartar MACS con dexametasona 1 mg y, al existir HTA, hiperaldosteronismo con ARR.",
                ),
                preg(
                    "Se confirma un feocromocitoma suprarrenal derecho de 4.5 cm en un varón de 42 años con PA de 168/104 mmHg y FC de 106 lpm. ¿Qué esquema preoperatorio debe completarse durante 7–14 días antes de la adrenalectomía laparoscópica?",
                    [
                        "Iniciar propranolol a dosis altas desde el día 1 y evitar bloqueadores alfa",
                        "Bloqueo alfa-adrenérgico (doxazosina o fenoxibenzamina) con ingesta liberal de sodio y líquidos primero, añadiendo betabloqueador solo tras lograr bloqueo alfa si persiste taquicardia",
                        "Restricción estricta de sodio y furosemida IV hasta lograr hipotensión ortostática severa",
                        "Realizar biopsia confirmatoria 48 horas antes de la cirugía",
                    ],
                    1,
                    "El bloqueo alfa previo durante 7–14 días más expansión con sal/líquidos previene crisis hipertensivas transoperatorias e hipotensión posresectiva; el betabloqueador nunca se administra antes del bloqueo alfa.",
                ),
            ],
            "caso": {
                "titulo": "Incidentaloma suprarrenal indeterminado: evitando la catástrofe perioperatoria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Evaluas en consulta de Medicina Interna a un varón de 51 años referido por un nódulo suprarrenal derecho de 3.8 cm descubierto en una TC simple hecha por litiasis renal. La lesión es ligeramente heterogénea con atenuación de 26 UH sin contraste. El paciente refiere hipertensión arterial desde hace 2 años con episodios ocasionales de cefalea pulsátil, palpitaciones y diaforesis, además de glucosa en ayuno de 132 mg/dL. Su médico previo sugirió una biopsia percutánea para descartar cáncer. ¿Cuál es tu decisión inicial correcta?",
                        "opciones": [
                            {
                                "t": "Cancelar la biopsia percutánea y solicitar de inmediato estudio hormonal completo: metanefrinas fraccionadas plasmáticas/urinarias, supresión nocturna con 1 mg de dexametasona y ARR",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente juicio clínico: ante un incidentaloma >10 UH nunca se biopsia sin descartar feocromocitoma, y por coexistir hipertensión y >10 UH debes evaluar los tres ejes funcionales.",
                            },
                            {
                                "t": "Autorizar la biopsia percutánea guiada por TC porque la densidad es >10 UH y urge descartar malignidad",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error potencialmente mortal: puncionar un feocromocitoma oculto puede desencadenar una crisis hipertensiva fulminante y hemorragia, además de que la biopsia no distingue adenoma de carcinoma adrenocortical.",
                            },
                            {
                                "t": "Tranquilizar al paciente sin pruebas hormonales ni seguimiento porque mide menos de 4 cm",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto: todo incidentaloma >=1 cm requiere estudio funcional (mínimo dexametasona 1 mg), y al tener >10 UH e hipertensión paroxística es obligado descartar feocromocitoma.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Los resultados muestran metanefrinas libres plasmáticas 6 veces por encima del límite superior normal y normetanefrinas 5 veces elevadas; el cortisol post-dexametasona es 1.1 mcg/dL y la ARR es normal. Se diagnostica feocromocitoma suprarrenal derecho y el cirujano solicita preparación preoperatoria. Hoy tiene PA de 164/98 mmHg y FC de 112 lpm. ¿Qué régimen indicas para las próximas dos semanas?",
                        "opciones": [
                            {
                                "t": "Iniciar metoprolol 100 mg cada 12 horas hoy mismo para controlar la taquicardia de 112 lpm antes de añadir otros antihipertensivos",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Peligro crítico: administrar un betabloqueador sin bloqueo alfa previo bloquea los receptores beta-2 vasodilatadores y provoca vasoconstricción alfa sin oposición con crisis hipertensiva severa.",
                            },
                            {
                                "t": "Iniciar bloqueo alfa con doxazosina en titulación ascendente durante 10–14 días junto con hidratación y dieta rica en sodio; añadir betabloqueador únicamente tras confirmar bloqueo alfa efectivo si persiste taquicardia",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Conducta impecable conforme a Endocrine Society y ESE/ENSAT: el bloqueo alfa previo más expansión de volumen reduce drásticamente la inestabilidad hemodinámica transoperatoria.",
                            },
                            {
                                "t": "Administrar furosemida oral y dieta estricta sin sal para normalizar la presión arterial antes de entrar a quirófano",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Contraproducente: los pacientes con feocromocitoma tienen contracción crónica del volumen intravascular; los diuréticos empeoran el colapso hipotensivo tras ligar la vena suprarrenal.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Tras 14 días de doxazosina, expansión con sal/líquidos y posterior adición de bisoprolol dosis baja, el paciente logra PA 122/76 mmHg y FC 74 lpm, sometiéndose a adrenalectomía laparoscópica exitosa. La patología confirma feocromocitoma sin criterios de malignidad evidente. ¿Qué dos acciones son esenciales en el seguimiento postoperatorio?",
                        "opciones": [
                            {
                                "t": "Vigilar hipoglucemia e hipotensión en el postoperatorio inmediato, repetir metanefrinas a las 2–6 semanas y ofrecer consejería/estudio genético (SDHx, RET, VHL, NF1) con seguimiento anual prolongado",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Manejo completo nivel R2: hasta 30–40 % de los feocromocitomas tienen base germinal hereditaria y requieren vigilancia bioquímica a largo plazo para detectar recurrencia o metástasis.",
                            },
                            {
                                "t": "Dar de alta definitiva sin laboratorios posteriores ni estudio genético porque todos los feocromocitomas esporádicos curan definitivamente sin riesgo de recurrencia",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: todo feocromocitoma tiene potencial metastásico y alta tasa de susceptibilidad genética germinal; exige verificación bioquímica de remisión y seguimiento mínimo de 10 años.",
                            },
                            {
                                "t": "Dejar reemplazo vitalicio con hidrocortisona y fludrocortisona tras una adrenalectomía unilateral con glándula contralateral normal",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Innecesario: tras resección unilateral de feocromocitoma (sin Cushing/MACS), la glándula contralateral sana mantiene la función corticosuprarrenal normal.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia. Evitaste una biopsia percutánea riesgosa, aplicaste el algoritmo funcional ESE/ENSAT 2023, ejecutaste el bloqueo alfa previo a beta sin incidentes y aseguraste vigilancia genética y bioquímica postoperatoria.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 2: Neurología intermedia para el internista
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b7-neurologia-intermedia",
            "numero": 2,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Neurología intermedia para el internista",
            "subtitulo": "Epilepsia, enfermedad de Parkinson, demencias (Alzheimer, vascular, cuerpos de Lewy), esclerosis múltiple, Guillain-Barré y miastenia gravis",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Decisiones clínicas de nivel R2 en epilepsia ILAE, enfermedad de Parkinson, demencias, esclerosis múltiple, Guillain-Barré y miastenia gravis",
            "preguntaInicial": "Un varón de 48 años ingresa tras 5 días de debilidad progresiva en miembros inferiores que hoy le impide incorporarse, arreflexia patelar y disfonía leve; su saturación por oximetría es de 96 % aire ambiente, pero su capacidad vital forzada bajó a 17 mL/kg: ¿por qué es un error esperar a la gasometría para intubar y qué inmunoterapia debes iniciar hoy?",
            "resumen": {
                "intro": "En las salas de Medicina Interna, los trastornos neurológicos subagudos y crónicos exigen una precisión semiológica y farmacológica que va mucho más allá del código ictus y el estatus epiléptico inicial del R1. Reconocer el tipo de epilepsia para evitar fármacos teratogénicos o agravantes, impedir la suspensión accidental de levodopa en un paciente hospitalizado con Parkinson, diferenciar una demencia con cuerpos de Lewy antes de prescribir un antipsicótico letal y anticipar el colapso respiratorio en Guillain-Barré o miastenia gravis definen la competencia clínica del internista de segundo año.",
                "secciones": [
                    {
                        "titulo": "1. Epilepsia del adulto: definición ILAE y selección de fármacos anticrisis",
                        "rotulos": [
                            "Definición operativa ILAE vs crisis sintomática aguda",
                            "Clasificación por inicio y evaluación diagnóstica",
                            "Selección racional de fármacos anticrisis (FAC)",
                            "Interacciones farmacológicas y farmacorresistencia",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-neurologia-intermedia",
                            "Resumen operativo de epilepsia ILAE, enfermedad de Parkinson, demencias, esclerosis múltiple y urgencias neuromusculares.",
                        ),
                        "puntos": [
                            "Según la definición operativa de la ILAE, se diagnostica epilepsia ante: >=2 crisis no provocadas separadas >24 horas; 1 sola crisis no provocada con riesgo de recurrencia >=60 % a 10 años (lesión epileptogénica en RM, descargas epileptiformes en EEG o crisis nocturna); o un síndrome epiléptico definido. Distínguela de crisis sintomáticas agudas (hipoglucemia, hiponatremia, abstinencia alcohólica o EVC agudo), donde se corrige la causa sin diagnosticar epilepsia crónica.",
                            "La clasificación ILAE organiza las crisis por inicio en focales (con o sin alteración de la conciencia), generalizadas (tónico-clónicas, mioclónicas o ausencias) o de inicio desconocido, integrando la etiología (estructural, genética, infecciosa, metabólica o autoinmune). Todo adulto con primera crisis no provocada requiere glucosa, electrolitos, ECG (descartar síncope arrítmico), RM cerebral con protocolo de epilepsia y EEG.",
                            "En epilepsia focal destacan lamotrigina, levetiracetam y lacosamida por su tolerabilidad y bajas interacciones (carbamazepina y oxcarbazepina conllevan riesgo de hiponatremia y Stevens-Johnson). En epilepsia generalizada idiopática, el valproato es el más eficaz en varones, pero está restringido en mujeres en edad fértil por teratogenicidad (>10 %) y déficit neurocognitivo fetal (preferir levetiracetam o lamotrigina); evita bloqueadores de canales de sodio (carbamazepina, fenitoína) porque empeoran ausencias y mioclonías.",
                            "Los inductores CYP (fenitoína, carbamazepina, fenobarbital) reducen peligrosamente concentraciones de ACODs, warfarina, anticonceptivos hormonales, estatinas e inmunosupresores. La epilepsia farmacorresistente —falla a dos fármacos anticrisis adecuados y tolerados— amerita referencia precoz a cirugía de epilepsia o neuromodulación.",
                        ],
                    },
                    {
                        "titulo": "2. Enfermedad de Parkinson y parkinsonismos atípicos en hospitalización",
                        "rotulos": [
                            "Criterios MDS y síntomas no motores prodrómicos",
                            "Banderas rojas de parkinsonismos atípicos y fármacos",
                            "Farmacoterapia dopaminérgica y complicaciones motoras",
                            "Seguridad intrahospitalaria: levodopa y fármacos prohibidos",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-neuro-intermedia",
                            "Integración diagnóstica y terapéutica de epilepsia, enfermedad de Parkinson, demencias, esclerosis múltiple y debilidad neuromuscular aguda.",
                        ),
                        "puntos": [
                            "Los criterios MDS exigen bradicinesia obligatoria —lentitud con decremento de amplitud y velocidad al repetir movimientos— más rigidez en rueda dentada o temblor de reposo asimétrico de 4–6 Hz. Años antes surgen pródromos no motores orientadores: hiposmia, trastorno conductual del sueño REM, estreñimiento y depresión.",
                            "Busca banderas rojas de parkinsonismos atípicos con pobre respuesta a levodopa: caídas precoces y parálisis supranuclear de la mirada vertical (PSP), disautonomía grave o ataxia cerebelosa temprana (atrofia multisistémica), apraxia asimétrica con miembro ajeno (degeneración corticobasal) y alucinaciones visuales tempranas con demencia (cuerpos de Lewy). Excluye siempre parkinsonismo farmacológico por antipsicóticos, metoclopramida, cinarizina o valproato.",
                            "Levodopa/carbidopa sigue siendo el tratamiento sintomático más eficaz y debe administrarse 30–60 minutos separada de comidas proteicas para no competir por su absorción. Los agonistas dopaminérgicos (pramipexol, ropinirol, rotigotina) conllevan riesgo de ataques de sueño y trastornos del control de impulsos (ludopatía, hipersexualidad); inhibidores de MAO-B (rasagilina) y COMT (entacapona) atenúan el 'wearing-off' y amantadina reduce discinesias.",
                            "En hospitalización rigen dos mandatos absolutos: jamás suspender abruptamente la medicación dopaminérgica (riesgo de síndrome parkinsonismo-hiperpirexia con rigidez extrema, fiebre y rabdomiólisis; en ayuno usa sonda enteral o parche de rotigotina) y PROHIBIR antagonistas D2 como haloperidol, risperidona o metoclopramida. Para náusea usa ondansetrón o domperidona, y en psicosis parkinsoniana elige quetiapina, clozapina o pimavanserina.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 72 años con enfermedad de Parkinson ingresa a piso por colecistitis aguda con indicación de ayuno y presenta náusea y agitación nocturna. El residente de guardia propone suspender levodopa hasta que coma e indicar metoclopramida y haloperidol IV. ¿Qué dos correcciones críticas realizas?",
                            "respuesta": "1) Mantener el estímulo dopaminérgico sin interrupción (levodopa por sonda enteral si es viable o conversión equivalente a parche transdérmico de rotigotina) para prevenir el síndrome parkinsonismo-hiperpirexia; 2) Prohibir metoclopramida y haloperidol (bloqueadores D2), sustituyéndolos por ondansetrón para náusea y manejo no farmacológico o quetiapina dosis baja si hay agitación grave.",
                        },
                    },
                    {
                        "titulo": "3. Demencias: enfermedad de Alzheimer, vascular, frontotemporal y cuerpos de Lewy",
                        "rotulos": [
                            "Abordaje diagnóstico y exclusión de causas reversibles",
                            "Enfermedad de Alzheimer y terapia actual",
                            "Demencia vascular y degeneración frontotemporal",
                            "Demencia con cuerpos de Lewy e hipersensibilidad neuroléptica",
                        ],
                        "puntos": [
                            "La demencia compromete la autonomía en actividades instrumentales o básicas, a diferencia del deterioro cognitivo leve. Excluye primero delirium, depresión (pseudodemencia) y causas reversibles con BH, perfil metabólico, TSH, vitamina B12, serologías según riesgo y neuroimagen estructural para descartar hematoma subdural crónico, neoplasias e hidrocefalia normotensiva (tríada de Hakim-Adams: apraxia de la marcha, incontinencia urinaria y demencia).",
                            "La enfermedad de Alzheimer (60–70 %) cursa con amnesia episódica anterógrada insidiosa, anomia, disfunción visuoespacial y atrofia hipocampal (apoyada hoy en biomarcadores Aβ42/40 y p-tau). Se trata con inhibidores de acetilcolinesterasa (donepezilo, rivastigmina, galantamina — vigilar bradicardia/bloqueo AV) en fase leve-moderada y memantina en moderada-grave; los anticuerpos antiamiloide (lecanemab, donanemab) requieren estadio temprano y vigilancia de ARIA por RM.",
                            "La demencia vascular muestra curso escalonado o perfil subcortical con disfunción ejecutiva prominente, signos focales e infartos lacunares/leucoaraiosis en RM; su pilar es el control intensivo de factores de riesgo vascular. La demencia frontotemporal suele debutar antes de los 65 años con desinhibición conductual, apatía o afasia progresiva primaria preservando inicialmente la memoria.",
                            "La demencia con cuerpos de Lewy (DCL) combina déficit atencional/visuoespacial con fluctuaciones cognitivas marcadas, alucinaciones visuales bien formadas, trastorno conductual del sueño REM y parkinsonismo espontáneo (demencia antes o dentro del primer año del parkinsonismo). Alerta vital: existe hipersensibilidad neuroléptica letal a antipsicóticos; responde particularmente bien a rivastigmina o donepezilo.",
                        ],
                    },
                    {
                        "titulo": "4. Esclerosis múltiple: criterios de McDonald, brotes y terapias modificadoras",
                        "rotulos": [
                            "Presentación clínica clásica y diagnóstico diferencial",
                            "Criterios de McDonald: DIS, DIT y bandas oligoclonales",
                            "Manejo del brote agudo y descarte de pseudobrote",
                            "Terapias modificadoras y farmacovigilancia clave",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-neurologia-intermedia",
                            "Criterios diagnósticos de McDonald (DIS y DIT), diferenciación frente a NMOSD/MOGAD y manejo del brote agudo en esclerosis múltiple.",
                        ),
                        "puntos": [
                            "La esclerosis múltiple (EM) es una enfermedad desmielinizante crónica del SNC predominante en mujeres jóvenes. Sus síndromes cardinales son neuritis óptica unilateral dolorosa con defecto pupilar aferente, mielitis transversa parcial (signo de Lhermitte), oftalmoplejía internuclear y ataxia; diferénciala de NMOSD (anti-AQP4, mielitis >=3 segmentos y neuritis óptica grave bilateral) y MOGAD (anti-MOG).",
                            "Los criterios de McDonald 2017 requieren diseminación en el espacio (DIS: lesiones T2 en >=2 de 4 territorios — periventricular con dedos de Dawson, cortical/yuxtacortical, infratentorial y médula espinal) y en el tiempo (DIT: coexistencia de lesiones captantes y no captantes de gadolinio, nueva lesión T2 en seguimiento o bandas oligoclonales exclusivas en LCR).",
                            "Un brote verdadero exige déficit neurológico objetivo >=24 horas sin fiebre ni infección; descarta primero pseudobrote (fenómeno de Uhthoff por calor o infección urinaria). El brote incapacitante se trata con metilprednisolona IV 1,000 mg/día por 3–5 días, reservando plasmaféresis para casos graves refractarios.",
                            "Las terapias modificadoras de enfermedad priorizan hoy agentes de alta eficacia tempranos (ocrelizumab, ofatumumab, natalizumab, alemtuzumab) frente a eficacia moderada (dimetilfumarato, teriflunomida, moduladores S1P, interferones, glatirámero). Vigila virus JC con natalizumab (riesgo de LMP), reactivación de VHB/TB con anti-CD20 y bradicardia inicial con moduladores S1P.",
                        ],
                    },
                    {
                        "titulo": "5. Síndrome de Guillain-Barré: reconocimiento temprano y soporte respiratorio",
                        "rotulos": [
                            "Cuadro clínico, desencadenantes y variantes",
                            "Disociación albúmino-citológica y electrodiagnóstico",
                            "Regla ventilatoria 20/30/40 y disautonomía letal",
                            "IgIV vs plasmaféresis y prohibición de esteroides",
                        ],
                        "puntos": [
                            "El síndrome de Guillain-Barré (SGB) es la causa más frecuente de parálisis flácida aguda generalizada, frecuentemente precedido en 1–4 semanas por infección gastrointestinal por Campylobacter jejuni (asociado a variantes axonales AMAN y anticuerpos anti-GM1), citomegalovirus, virus de Epstein-Barr, Mycoplasma o Zika. Se presenta con debilidad motora simétrica ascendente progresiva que alcanza su nadir antes de 4 semanas, acompañada de hiporreflexia o arreflexia universal, parestesias distales y dolor radicular; la variante de Miller Fisher integra la tríada de oftalmoplejía, ataxia y arreflexia con anticuerpos anti-GQ1b.",
                            "El diagnóstico es fundamentalmente clínico y se respalda con punción lumbar mostrando disociación albúmino-citológica (hiperproteinorraquia con pleocitosis ausente o <10 células/µL; una pleocitosis >50 células/µL obliga a descartar VIH, neuroborreliosis, sarcoidosis o carcinomatosis meníngea). Sin embargo, el LCR es normal hasta en 30–50 % durante la primera semana y un resultado normal JAMÁS descarta el diagnóstico ni retrasa el tratamiento; la electroneuromiografía diferencia el patrón desmielinizante clásico (AIDP) de las formas axonales (AMAN/AMSAN).",
                            "Entre 25 y 30 % de los pacientes evolucionan a falla ventilatoria neuromuscular y pueden fallecer por arritmias o inestabilidad presora disautonómica. Vigila de forma seriada la mecánica ventilatoria con la regla '20/30/40' para indicar intubación electiva temprana: capacidad vital forzada (CVF) <20 mL/kg, presión inspiratoria máxima (PIM) peor de -30 cmH2O o presión espiratoria máxima (PEM) <40 cmH2O, así como descenso rápido >=30 % de la CVF, disfunción bulbar (disfagia/tos ineficaz) o incapacidad para elevar la cabeza; nunca confíes en una oximetría o gasometría normal, pues la hipoxemia y la hipercapnia son eventos premortem tardíos.",
                            "El tratamiento inmunomodulador está indicado en pacientes incapaces de caminar sin ayuda o con progresión rápida/compromiso bulbar dentro de las primeras 2–4 semanas, con dos opciones de eficacia equivalente: inmunoglobulina intravenosa (IgIV 0.4 g/kg/día por 5 días) o recambio plasmático terapéutico (5 sesiones). Los glucocorticoides están formalmente desaconsejados por ser ineficaces en el SGB (a diferencia de la polineuropatía desmielinizante inflamatoria crónica, CIDP, que progresa >8 semanas); tampoco debe aplicarse plasmaféresis después de IgIV porque elimina la inmunoglobulina administrada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 36 años con debilidad ascendente progresiva de 4 días y arreflexia global tiene una punción lumbar con proteínas de 42 mg/dL y 2 leucocitos/µL; hoy ya no puede caminar sin apoyo. ¿Debes esperar una segunda punción lumbar la próxima semana antes de iniciar IgIV o plasmaféresis?",
                            "respuesta": "No. La disociación albúmino-citológica puede estar ausente en la primera semana del SGB; ante un cuadro clínico compatible sin pleocitosis y pérdida de la deambulación debe iniciarse IgIV (0.4 g/kg/día × 5 días) o plasmaféresis de inmediato junto con monitoreo estricto de CVF y telemetría.",
                        },
                    },
                    {
                        "titulo": "6. Miastenia gravis: diagnóstico, fármacos prohibidos y crisis miasténica",
                        "rotulos": [
                            "Fisiopatología postsináptica y serotipos (AChR/MuSK)",
                            "Confirmación clínica, serológica, neurofisiológica y timoma",
                            "Tratamiento crónico, timectomía y terapias dirigidas",
                            "Crisis miasténica y lista crítica de fármacos prohibidos",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-neuro-intermedia",
                            "Comparación de la unión neuromuscular en miastenia gravis frente a polirradiculoneuropatía en Guillain-Barré y manejo de la crisis respiratoria.",
                        ),
                        "puntos": [
                            "La miastenia gravis (MG) es un trastorno autoinmune postsináptico de la unión neuromuscular mediado principalmente por anticuerpos contra el receptor nicotínico de acetilcolina (anti-AChR ~85 %), contra la cinasa músculo-específica (anti-MuSK ~5–8 %, caracterizado por afección bulbar y respiratoria prominente con respuesta pobre a piridostigmina) o anti-LRP4. Su sello semiológico es la debilidad muscular fluctuante y fatigable que empeora con el uso repetido y hacia la tarde (ptosis asimétrica, diplopía, disartria nasal, disfagia, caída cefálica y debilidad proximal), manteniendo reflejos osteotendinosos y sensibilidad completamente íntegros.",
                            "Al pie de la cama, la prueba de la bolsa de hielo sobre el párpado ptósico durante 2 minutos mejora la apertura palpebral >=2 mm con alta sensibilidad. La confirmación incluye serología anti-AChR y anti-MuSK, estudios electrodiagnósticos (decremento >10 % en estimulación nerviosa repetitiva a 3 Hz y electromiografía de fibra única con aumento del jitter, el estudio más sensible) y tomografía de tórax contrastada obligatoria en todo paciente para detectar timoma (10–15 %) o hiperplasia tímica.",
                            "El manejo sintomático se inicia con piridostigmina oral; la mayoría de los pacientes con MG generalizada requieren inmunosupresión con prednisona (titulada gradualmente porque dosis iniciales muy altas pueden provocar empeoramiento paradójico transitorio) combinada con ahorradores de esteroides (azatioprina, micofenolato mofetilo o tacrolimus). La timectomía es obligatoria en todo timoma y demostró beneficio clínico sostenido (ensayo MGTX) en MG generalizada anti-AChR positiva de 18 a 65 años; en enfermedad refractaria o anti-MuSK se dispone de rituximab, inhibidores del complemento C5 (eculizumab, ravulizumab) y bloqueadores del receptor FcRn (efgartigimod).",
                            "La crisis miasténica es una insuficiencia ventilatoria potencialmente mortal precipitada por infecciones, cirugías o fármacos que bloquean la transmisión neuromuscular: el internista debe EVITAR estrictamente aminoglucósidos, fluoroquinolonas, macrólidos (azitromicina/claritromicina), sulfato de magnesio IV, betabloqueadores y bloqueadores neuromusculares no despolarizantes. Su manejo exige intubación temprana guiada por mecánica respiratoria (regla 20/30/40), terapia de rescate inmediata con IgIV o plasmaféresis, suspensión transitoria de piridostigmina mientras esté intubado (para disminuir secreciones bronquiales y riesgo de crisis colinérgica) y tratamiento agresivo de la infección desencadenante.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Claves diferenciales y trampas farmacológicas en neurología intermedia",
                    "columnas": ["Entidad", "Hallazgo diagnóstico pivote", "Tratamiento de elección", "Trampa / fármaco prohibido"],
                    "filas": [
                        ["Epilepsia generalizada", "Crisis tónico-clónicas, mioclonías o ausencias + punta-onda", "Levetiracetam / lamotrigina (valproato en varones)", "Valproato en mujeres fértiles; bloqueadores Na+ empeoran mioclonías"],
                        ["Enfermedad de Parkinson", "Bradicinesia + rigidez/temblor reposo asimétrico", "Levodopa/carbidopa (separada de proteínas)", "Suspender levodopa; dar haloperidol o metoclopramida"],
                        ["Demencia cuerpos de Lewy", "Fluctuaciones + alucinaciones visuales + REM + parkinsonismo", "Rivastigmina o donepezilo; medidas conductuales", "Antipsicóticos típicos/atípicos (hipersensibilidad letal)"],
                        ["Guillain-Barré (SGB)", "Debilidad ascendente + arreflexia + disociación LCR", "IgIV 0.4 g/kg/d × 5 d o plasmaféresis (5 sesiones)", "Usar esteroides (ineficaces) o esperar desaturación para intubar"],
                        ["Miastenia gravis", "Debilidad fatigable con reflejos preservados; anti-AChR/MuSK", "Piridostigmina + inmunosupresión; crisis: IgIV/PLEX", "Aminoglucósidos, fluoroquinolonas, macrólidos, Mg2+ IV"],
                    ],
                },
                "banderas_rojas": [
                    "Esperar a observar hipoxemia en el oxímetro o hipercapnia en la gasometría para intubar a un paciente con Guillain-Barré o crisis miasténica: la regla 20/30/40 detecta el fallo respiratorio antes del paro.",
                    "Prescribir haloperidol, risperidona o metoclopramida en un paciente con enfermedad de Parkinson o demencia con cuerpos de Lewy: puede desencadenar rigidez catastrófica, síndrome neuroléptico maligno y muerte.",
                    "Indicar glucocorticoides como tratamiento del síndrome de Guillain-Barré o administrar plasmaféresis inmediatamente después de inmunoglobulina IV.",
                    "Prescribir ácido valproico como primera opción en una mujer joven en edad fértil con epilepsia generalizada sin agotar alternativas seguras como levetiracetam o lamotrigina.",
                ],
                "perlas": [
                    "Una sola crisis no provocada con lesión epileptogénica en RM o actividad epileptiforme en EEG ya cumple criterios ILAE de epilepsia (>=60 % riesgo de recurrencia a 10 años).",
                    "Si un paciente con Parkinson queda en ayuno hospitalario, nunca suspendas la dopamina: usa sonda enteral para levodopa o cambia temporalmente a parche transdérmico de rotigotina.",
                    "En esclerosis múltiple, la presencia de bandas oligoclonales exclusivas en LCR sustituye a la diseminación en el tiempo (DIT) según los criterios de McDonald 2017.",
                    "La punción lumbar normal durante la primera semana NO descarta síndrome de Guillain-Barré y jamás debe retrasar el inicio de IgIV o plasmaféresis.",
                    "A diferencia del Guillain-Barré, la miastenia gravis conserva íntegros los reflejos osteotendinosos, afecta frecuentemente musculatura ocular/bulbar y exige siempre TC de tórax para buscar timoma.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda clase del bloque siete nos adentramos en la neurología intermedia que todo internista R2 enfrenta cada semana en piso y consulta. Revisaremos la toma de decisiones en epilepsia, enfermedad de Parkinson, demencias, esclerosis múltiple y las dos grandes emergencias neuromusculares: Guillain-Barré y miastenia gravis.",
                "puentes": [
                    "Empecemos aplicando los criterios actuales de la ILAE para diagnosticar epilepsia y elegir fármacos anticrisis sin teratogenicidad ni interacciones ocultas.",
                    "Veamos ahora la enfermedad de Parkinson, cómo detectar parkinsonismos atípicos y qué errores farmacológicos hospitalarios debes bloquear de raíz.",
                    "Pasemos al abordaje de las demencias para diferenciar Alzheimer, demencia vascular, frontotemporal y la crítica hipersensibilidad neuroléptica en cuerpos de Lewy.",
                    "Exploremos los criterios de McDonald en esclerosis múltiple, el manejo del brote agudo y la vigilancia de las terapias modificadoras.",
                    "Abordemos el síndrome de Guillain-Barré dominando la regla respiratoria veinte-treinta-cuarenta y la elección entre inmunoglobulina y plasmaféresis.",
                    "Cerremos con la miastenia gravis, sus serotipos, la búsqueda de timoma, los fármacos prohibidos y el rescate oportuno de la crisis miasténica.",
                ],
                "cierre": "La neurología intermedia premia la anticipación: protege la dopamina en Parkinson, evita neurolépticos en cuerpos de Lewy, mide capacidad vital antes de que aparezca hipercapnia y recuerda los antibióticos prohibidos en miastenia. Pasemos al caso clínico.",
            },
            "guias": [
                {"nombre": "Fisher RS et al. — ILAE Official Report: Operational Classification of Seizure Types and Practical Clinical Definition of Epilepsy", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28276060/"},
                {"nombre": "Postuma RB et al. — MDS Clinical Diagnostic Criteria for Parkinson's Disease (Movement Disorders)", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/26474316/"},
                {"nombre": "Thompson AJ et al. — Diagnosis of Multiple Sclerosis: 2017 Revisions of the McDonald Criteria (Lancet Neurol)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29275977/"},
                {"nombre": "van Doorn PA et al. — European Academy of Neurology / Peripheral Nerve Society Guideline on Diagnosis and Treatment of Guillain-Barré Syndrome (2023)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37814552/"},
                {"nombre": "Narayanaswami P et al. — International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update (Neurology / AAN)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33144515/"},
            ],
            "tarjetas": [
                card("¿Cuándo permite la definición operativa ILAE diagnosticar epilepsia tras una SOLA crisis no provocada?", "Cuando existe un riesgo estimado de recurrencia >=60 % a 10 años (por ejemplo, lesión estructural epileptogénica en RM o descargas epileptiformes en EEG)."),
                card("¿Por qué deben evitarse carbamazepina y fenitoína en la epilepsia generalizada idiopática (mioclónica juvenil o ausencias)?", "Porque los bloqueadores de canales de sodio pueden agravar paradójicamente las crisis mioclónicas y de ausencia."),
                card("¿Qué complicación grave desencadena la suspensión abrupta de levodopa en un paciente con Parkinson hospitalizado?", "El síndrome parkinsonismo-hiperpirexia (rigidez extrema, fiebre, elevación de CK, disautonomía y rabdomiólisis), semejante al síndrome neuroléptico maligno."),
                card("¿Qué trastornos neuropsiquiátricos adversos debes interrogar activamente en pacientes tratados con agonistas dopaminérgicos (pramipexol/ropinirol)?", "Trastornos del control de impulsos (ludopatía, compras compulsivas, hipersexualidad, atracones) y ataques súbitos de sueño."),
                card("¿Cuál es la tríada clínica clásica de la hidrocefalia normotensiva (tríada de Hakim-Adams), causa reversible de demencia?", "Apraxia de la marcha ('marcha magnética'), incontinencia urinaria y deterioro cognitivo subcortical."),
                card("¿Cuáles son los cuatro rasgos clínicos nucleares de la demencia con cuerpos de Lewy (DCL)?", "Fluctuaciones cognitivas marcadas, alucinaciones visuales recurrentes bien formadas, trastorno conductual del sueño REM y parkinsonismo espontáneo."),
                card("En los criterios de McDonald 2017 de esclerosis múltiple, ¿qué cuatro territorios anatómicos definen diseminación en el espacio (DIS)?", "Periventricular, cortical/yuxtacortical, infratentorial y médula espinal (se requieren lesiones T2 en >=2 de los 4 territorios)."),
                card("En la esclerosis múltiple, ¿cómo se diferencia un brote verdadero de un pseudobrote (fenómeno de Uhthoff)?", "El brote dura >=24 h sin fiebre ni infección y requiere metilprednisolona IV; el pseudobrote se precipita por fiebre, calor o infección y mejora al tratar el detonante."),
                card("¿Qué parámetros integran la regla ventilatoria '20/30/40' para indicar intubación temprana en Guillain-Barré o crisis miasténica?", "Capacidad vital forzada (CVF) <20 mL/kg, presión inspiratoria máxima (PIM) peor de -30 cmH2O o presión espiratoria máxima (PEM) <40 cmH2O."),
                card("¿Cuál es la eficacia de los glucocorticoides en el síndrome de Guillain-Barré frente a la CIDP?", "En el SGB los glucocorticoides son ineficaces y están desaconsejados (tratar con IgIV o plasmaféresis); en la CIDP (>8 semanas) sí son primera línea."),
                card("¿Qué estudio de imagen torácica es obligatorio en todo paciente con diagnóstico nuevo de miastenia gravis y por qué?", "Tomografía de tórax contrastada para descartar timoma (presente en 10–15 % de los pacientes) o hiperplasia tímica."),
                card("Menciona cuatro familias de fármacos estrictamente evitados por empeorar o precipitar crisis miasténica.", "Aminoglucósidos, fluoroquinolonas, macrólidos (azitromicina/claritromicina) y sulfato de magnesio IV (también betabloqueadores y bloqueadores neuromusculares no despolarizantes)."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 24 años presenta su segunda crisis tónico-clónica generalizada precedida de sacudidas mioclónicas matutinas al despertar; su EEG muestra complejos punta-onda generalizados a 4 Hz. ¿Qué fármaco anticrisis de primera línea eliges?",
                    [
                        "Ácido valproico como primera elección por ser el único fármaco eficaz",
                        "Carbamazepina de liberación prolongada",
                        "Levetiracetam (o lamotrigina vigilando mioclonías), evitando valproato por teratogenicidad y carbamazepina por agravamiento de mioclonías",
                        "Fenitoína oral en monoterapia",
                    ],
                    2,
                    "En epilepsia mioclónica juvenil de mujeres en edad fértil el levetiracetam es primera línea segura; el valproato es altamente teratogénico y los bloqueadores de sodio (carbamazepina, fenitoína) empeoran las mioclonías.",
                ),
                preg(
                    "Un varón de 68 años con enfermedad de Parkinson ingresa a hospitalización por neumonía y desarrolla alucinaciones visuales nocturnas con agitación moderada. ¿Qué conducta farmacológica es correcta?",
                    [
                        "Suspender levodopa 72 horas y administrar haloperidol 5 mg IM",
                        "Prescribir risperidona 2 mg cada 12 horas y metoclopramida para prevenir náusea",
                        "Descartar delirium infeccioso/hipoxia, mantener el régimen dopaminérgico basal y, si persiste psicosis incapacitante, utilizar quetiapina dosis baja (o pimavanserina/clozapina)",
                        "Duplicar inmediatamente la dosis de pramipexol nocturno",
                    ],
                    2,
                    "En Parkinson hospitalizado nunca se suspende abruptamente la levodopa ni se administran bloqueadores D2 (haloperidol, risperidona, metoclopramida); ante psicosis refractaria a corrección de delirium se elige quetiapina, clozapina o pimavanserina.",
                ),
                preg(
                    "Un hombre de 74 años acude por 18 meses de deterioro cognitivo fluctuante (días lúcidos alternados con confusión), alucinaciones visuales vívidas de niños en su sala, sueños actuados con gritos desde hace 5 años y bradicinesia leve. ¿Qué diagnóstico integra y qué fármaco debe evitarse estrictamente?",
                    [
                        "Demencia con cuerpos de Lewy; evitar antipsicóticos típicos y la mayoría de atípicos por hipersensibilidad neuroléptica severa",
                        "Enfermedad de Alzheimer típica; evitar inhibidores de acetilcolinesterasa",
                        "Demencia frontotemporal; iniciar haloperidol de depósito",
                        "Hidrocefalia normotensiva; iniciar levodopa en dosis altas",
                    ],
                    0,
                    "Fluctuaciones cognitivas, alucinaciones visuales bien formadas, trastorno del sueño REM y parkinsonismo temprano definen demencia con cuerpos de Lewy, con riesgo vital ante neurolépticos.",
                ),
                preg(
                    "Una mujer de 29 años presenta su primer episodio de neuritis óptica izquierda con dolor ocular; su RM cerebral revela tres lesiones periventriculares y una yuxtacortical en T2 sin captación de gadolinio, y el LCR muestra bandas oligoclonales positivas exclusivas del LCR. Conforme a los criterios de McDonald 2017, ¿cuál es tu interpretación?",
                    [
                        "No cumple criterios de esclerosis múltiple hasta esperar un segundo brote clínico en 2 años",
                        "Cumple criterios diagnósticos de esclerosis múltiple: las lesiones en >=2 territorios cumplen DIS y las bandas oligoclonales en LCR sustituyen a DIT",
                        "Es diagnóstico definitivo de neuromielitis óptica (NMOSD) sin requerir serología anti-AQP4",
                        "Corresponde a un pseudobrote y solo requiere observación sin seguimiento",
                    ],
                    1,
                    "Según McDonald 2017, lesiones T2 en >=2 territorios típicos (periventricular y yuxtacortical) establecen DIS, y las bandas oligoclonales exclusivas en LCR cumplen el criterio de DIT.",
                ),
                preg(
                    "Un paciente con esclerosis múltiple en remisión acude con empeoramiento transitorio de parestesias previas en piernas durante 12 horas coincidiendo con disuria y fiebre de 38.6 °C; el EGO confirma infección urinaria. ¿Cuál es la conducta apropiada?",
                    [
                        "Administrar metilprednisolona 1,000 mg IV por 5 días de inmediato",
                        "Indicar plasmaféresis urgente de 5 sesiones",
                        "Reconocer un pseudobrote (fenómeno de Uhthoff), tratar la infección urinaria y la fiebre, y evitar pulsos innecesarios de esteroides",
                        "Cambiar de inmediato su terapia modificadora por falla terapéutica confirmada",
                    ],
                    2,
                    "El empeoramiento transitorio de déficits previos desencadenado por fiebre o infección constituye un pseudobrote; se corrige tratando el foco infeccioso y la fiebre, sin requerir esteroides.",
                ),
                preg(
                    "Un varón de 42 años con gastroenteritis hace 12 días desarrolla debilidad ascendente en 4 días, arreflexia generalizada, disfagia incipiente y CVF de 18 mL/kg (descendió 35 % desde ayer), con SpO2 de 95 % aire ambiente. ¿Cuál es la combinación de acciones prioritarias?",
                    [
                        "Esperar gasometría con PaCO2 >50 mmHg para intubar e iniciar metilprednisolona 1 g IV/día",
                        "Asegurar vía aérea con intubación electiva temprana (regla 20/30/40 + compromiso bulbar) e iniciar IgIV 0.4 g/kg/día por 5 días o plasmaféresis",
                        "Dar de alta con prednisona oral porque la oximetría es normal",
                        "Administrar IgIV seguida inmediatamente de plasmaféresis esa misma noche",
                    ],
                    1,
                    "Una CVF <20 mL/kg, caída >=30 % y disfunción bulbar indican intubación preventiva en SGB; la terapia estándar es IgIV o plasmaféresis (nunca esteroides ni plasmaféresis tras IgIV).",
                ),
                preg(
                    "Una mujer de 33 años consulta por ptosis derecha y diplopía que empeoran al leer por la tarde, con mejoría notable tras aplicar una bolsa de hielo sobre el párpado; sus reflejos osteotendinosos y sensibilidad son normales. ¿Qué estudios confirman el diagnóstico y completan su evaluación obligatoria?",
                    [
                        "Anticuerpos anti-AChR (y anti-MuSK si negativos), estimulación nerviosa repetitiva/fibra única y tomografía de tórax para descartar timoma",
                        "Punción lumbar buscando disociación albúmino-citológica y anticuerpos anti-GM1",
                        "Biopsia muscular y niveles séricos de creatinfosfocinasa (CPK)",
                        "Electroencefalograma prolongado y niveles de cobre urinario",
                    ],
                    0,
                    "El cuadro es clásico de miastenia gravis; requiere confirmación serológica (anti-AChR/anti-MuSK) y electrodiagnóstica más TC de tórax obligatoria para descartar timoma.",
                ),
                preg(
                    "Una paciente de 56 años con miastenia gravis anti-AChR positiva bien controlada ingresa a urgencias por pielonefritis aguda. ¿Cuál de los siguientes antibióticos debe EVITARSE estrictamente por riesgo elevado de precipitar crisis miasténica?",
                    [
                        "Ceftriaxona intravenosa",
                        "Amoxicilina/clavulanato",
                        "Ciprofloxacino (fluoroquinolona) o amikacina (aminoglucósido)",
                        "Cefepime intravenoso",
                    ],
                    2,
                    "Fluoroquinolonas, aminoglucósidos y macrólidos interfieren gravemente con la transmisión neuromuscular y pueden precipitar una crisis miasténica; las cefalosporinas y betalactámicos son generalmente seguros.",
                ),
            ],
            "caso": {
                "titulo": "Debilidad aguda en piso: diferenciando SGB, crisis miasténica y fallo respiratorio oculto",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en hospitalización a una mujer de 45 años con antecedentes de miastenia gravis generalizada anti-AChR positiva en manejo con piridostigmina y azatioprina. Hace 3 días presentó cuadro respiratorio febril y en un consultorio externo le prescribieron levofloxacino oral. Hoy acude con ptosis bilateral severa, voz nasal, dificultad para tragar saliva y ortopnea. Tiene FR 28 rpm, FC 114 lpm, SpO2 95 % con puntas nasales a 2 L/min, reflejos osteotendinosos normales y capacidad vital forzada (CVF) medida al pie de la cama de 16 mL/kg (PIM -22 cmH2O). ¿Cuál es tu diagnóstico y primera acción inmediata?",
                        "opciones": [
                            {
                                "t": "Diagnosticar crisis miasténica precipitada por infección y fluoroquinolona; suspender levofloxacino, rotar antibiótico seguro (ej. ceftriaxona) y realizar intubación orotraqueal electiva inmediata por falla de mecánica respiratoria (regla 20/30/40)",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Acción salvavidas: reconociste el detonante iatrogénico (levofloxacino) y aplicaste la regla 20/30/40 sin dejarte engañar por la SpO2 de 95 %.",
                            },
                            {
                                "t": "Observar en piso general con oxígeno suplementario porque la SpO2 es de 95 % y continuar levofloxacino hasta completar 7 días",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: la desaturación en crisis miasténica es tardía y precede al paro respiratorio; además el levofloxacino agrava activamente el bloqueo neuromuscular.",
                            },
                            {
                                "t": "Administrar bolo de sulfato de magnesio IV por la taquicardia y duplicar la dosis de piridostigmina oral pese a la disfagia",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Doble peligro mortal: el magnesio IV bloquea la liberación presináptica de acetilcolina empeorando abruptamente la miastenia, y dar fármacos orales con disfagia severa induce broncoaspiración.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La paciente es intubada sin complicaciones evitando bloqueadores neuromusculares no despolarizantes y se traslada a UCI con ceftriaxona por neumonía basal derecha. Ahora debes indicar el tratamiento inmunomodulador de rescate agudo y ajustar la piridostigmina durante la ventilación mecánica. ¿Qué ordenas?",
                        "opciones": [
                            {
                                "t": "Iniciar terapia de rescate rápida con inmunoglobulina IV (0.4 g/kg/día por 5 días) o recambio plasmático terapéutico, y suspender transitoriamente la piridostigmina mientras permanezca intubada para evitar exceso de secreciones bronquiales",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo de libro de texto en crisis miasténica: IgIV o plasmaféresis actúan en días (a diferencia de esteroides/azatioprina) y suspender piridostigmina durante la VM reduce secreciones y evita crisis colinérgica.",
                            },
                            {
                                "t": "Iniciar únicamente azatioprina en dosis alta esperando respuesta en las próximas 24 horas sin IgIV ni plasmaféresis",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Insuficiente: la azatioprina tarda meses en ejercer efecto inmunosupresor y no rescata una crisis miasténica aguda.",
                            },
                            {
                                "t": "Combinar infusión continua de piridostigmina en dosis máximas con un bolo único de 1 g de metilprednisolona sin IgIV ni plasmaféresis",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Riesgoso: dosis altas de esteroides aislados pueden empeorar transitoriamente la debilidad en los primeros días, y el exceso de piridostigmina llena la vía aérea de secreciones.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Tras 5 sesiones de recambio plasmático y control de la neumonía, la paciente logra CVF de 34 mL/kg y PIM de -48 cmH2O, se reinicia piridostigmina y se extuba con éxito. Revisando su expediente notas que nunca se le realizó estudio de tórax desde su diagnóstico hace 1 año. ¿Cuál es el paso indispensable antes de su egreso?",
                        "opciones": [
                            {
                                "t": "Realizar tomografía de tórax contrastada para descartar timoma/evaluar timectomía, ajustar inmunosupresión crónica y entregar lista escrita de fármacos prohibidos (fluoroquinolonas, aminoglucósidos, macrólidos, magnesio IV)",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Cierre integral excelente: la TC de tórax es mandatoria en toda MG (timoma/MGTX) y la educación sobre fármacos prohibidos previene recaídas letales.",
                            },
                            {
                                "t": "Egresar solo con piridostigmina y recomendar levofloxacino profiláctico para evitar futuras neumonías",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Peligroso: repetir una fluoroquinolona precipitará otra crisis miasténica y omitir la TC torácica puede dejar sin diagnóstico un timoma resecable.",
                            },
                            {
                                "t": "Realizar una punción lumbar diagnóstica para buscar disociación albúmino-citológica",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Innecesario: la paciente tiene miastenia gravis anti-AChR confirmada con reflejos normales, no síndrome de Guillain-Barré.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con maestría. Anticipaste el colapso ventilatorio con la regla 20/30/40, retiraste el antibiótico precipitante, manejaste óptimamente la crisis miasténica en UCI y completaste el estudio tímico y prevención secundaria.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 3: Medicina del adulto mayor y síndromes geriátricos
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b7-geriatria-sindromes",
            "numero": 3,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Medicina del adulto mayor y síndromes geriátricos",
            "subtitulo": "Valoración geriátrica integral, polifarmacia (criterios de Beers 2023 y STOPP-START v3), fragilidad, sarcopenia (EWGSOP2), caídas e incontinencia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Valoración geriátrica integral, deprescripción con Beers 2023 / STOPP-START v3, fragilidad, sarcopenia EWGSOP2, caídas e incontinencia urinaria",
            "preguntaInicial": "Una mujer de 82 años con hipertensión, diabetes y osteoartritis acude por dos caídas en el último mes, pérdida de 5 kg, incontinencia de urgencia y confusión nocturna; toma nueve medicamentos que incluyen amlodipino, furosemida, oxibutinina, glibenclamida, clonazepam y diclofenaco: ¿qué cascada de prescripción identificas, qué criterios de Beers/STOPP aplica y cómo priorizas su deprescripción y plan funcional?",
            "resumen": {
                "intro": "Más de la mitad de las camas de Medicina Interna en hospitales generales están ocupadas por adultos mayores con multimorbilidad, polifarmacia y vulnerabilidad funcional. Aplicar guías diseñadas para adultos jóvenes con una sola enfermedad conduce a sobretratamiento, cascadas farmacológicas, delirium y pérdida irreversible de independencia. En esta lección integrarás la Valoración Geriátrica Integral, la deprescripción fundamentada en los criterios AGS Beers 2023 y STOPP/START v3, la identificación cuantitativa de fragilidad y sarcopenia (EWGSOP2), y el abordaje multifactorial de caídas e incontinencia.",
                "secciones": [
                    {
                        "titulo": "1. Valoración Geriátrica Integral (VGI) y farmacología del envejecimiento",
                        "rotulos": [
                            "Cuatro dominios de la Valoración Geriátrica Integral",
                            "Homeostenosis y presentación atípica de enfermedades",
                            "Cambios farmacocinéticos y farmacodinámicos clave",
                            "Metas terapéuticas individualizadas por pronóstico",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-geriatria-beers",
                            "Esquema operativo de Valoración Geriátrica Integral, criterios Beers 2023 / STOPP-START v3, fragilidad, sarcopenia y caídas.",
                        ),
                        "puntos": [
                            "La Valoración Geriátrica Integral (VGI) evalúa sistemáticamente cuatro esferas: biomédica (comorbilidades, revisión farmacológica, nutrición con MNA-SF, visión/audición), funcional (ABVD con Katz o Barthel; AIVD con Lawton y Brody), mental-afectiva (cognición con Mini-Cog/MoCA, depresión con GDS de Yesavage y delirium con CAM) y sociofamiliar (red de apoyo, sobrecarga del cuidador Zarit y riesgo de maltrato).",
                            "La homeostenosis —reducción fisiológica de reservas orgánicas— hace que padecimientos agudos (neumonía, infección urinaria grave, infarto o TEP) debuten de forma atípica sin fiebre ni dolor clásico, manifestándose inicialmente como delirium, caídas de repetición, incontinencia súbita o abatimiento funcional agudo.",
                            "La farmacocinética geriátrica explica gran parte de la toxicidad: el aumento de grasa corporal prolonga la vida media de lipofílicos (benzodiacepinas, amiodarona); la reducción de agua corporal eleva picos de hidrofílicos (digoxina, aminoglucósidos); y la TFG cae aun con creatinina sérica 'normal' por sarcopenia (estima siempre con Cockcroft-Gault/CKD-EPI). Además, existe hipersensibilidad cerebral a sedantes y anticolinérgicos.",
                            "Las metas crónicas deben individualizarse según funcionalidad y expectativa de vida: en adultos mayores frágiles se prefieren objetivos de HbA1c menos estrictos (7.5–8.5 %) para evitar hipoglucemias mortales, metas tensionales prudentes que eviten ortostatismo y alineación temprana con preferencias del paciente y directrices anticipadas.",
                        ],
                    },
                    {
                        "titulo": "2. Polifarmacia, cascada de prescripción y criterios Beers 2023 / STOPP-START v3",
                        "rotulos": [
                            "Polifarmacia y reconocimiento de cascadas farmacológicas",
                            "Criterios AGS Beers 2023 de medicamentos inapropiados",
                            "Criterios STOPP y prevención de omisiones con START v3",
                            "Metodología de deprescripción segura en cinco pasos",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-geriatria-investigacion",
                            "Síndromes geriátricos clave y marco de deprescripción con criterios AGS Beers 2023, STOPP/START v3 y prevención de cascadas medicamentosas.",
                        ),
                        "puntos": [
                            "La polifarmacia (>=5 medicamentos) multiplica interacciones, caídas y hospitalizaciones. Una causa clásica es la cascada de prescripción, donde un efecto adverso se trata como enfermedad nueva: amlodipino causa edema maleolar -> furosemida -> urgencia miccional -> oxibutinina -> delirium y retención urinaria; o metoclopramida induce parkinsonismo y se agrega levodopa.",
                            "Los criterios AGS Beers 2023 desaconsejan en >=65 años: benzodiacepinas e hipnóticos Z (caídas, fracturas, delirium), anticolinérgicos fuertes (difenhidramina, hidroxicina, oxibutinina, tricíclicos), AINEs crónicos (sangrado GI, LRA, descompensación de IC), sulfonilureas largas (glibenclamida/glimepirida), antipsicóticos en demencia (mayor EVC y mortalidad), aspirina en prevención primaria en >=60–70 años e IBP >8 semanas sin indicación sólida.",
                            "Los criterios europeos STOPP/START versión 3 (2023) identifican tanto prescripción inapropiada y duplicidades (STOPP) como omisiones terapéuticas por edadismo (START): por ejemplo, omitir anticoagulación en FA con CHA2DS2-VASc alto, olvidar calcio/vitamina D y antirresortivos tras fractura por fragilidad o vacunas de influenza, neumococo, VRS y herpes zóster.",
                            "La deprescripción segura sigue cinco pasos: conciliar toda la medicación real (incluyendo OTC y herbolaria), cuantificar carga anticolinérgica y riesgos, verificar alineación con objetivos actuales, retirar gradualmente agentes con efecto rebote o abstinencia (benzodiacepinas, IBP, betabloqueadores, ISRS) y monitorizar respuesta clínica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 79 años con hipertensión inicia amlodipino 10 mg; tres semanas después aparece edema bimaleolar sin disnea ni congestión pulmonar, por lo que le prescriben furosemida 40 mg y posteriormente oxibutinina por incontinencia nocturna, ingresando por delirium. ¿Qué fenómeno ocurrió y cómo lo resuelves?",
                            "respuesta": "Ocurrió una cascada de prescripción clásica (amlodipino -> edema vasodilatador -> furosemida -> incontinencia -> oxibutinina anticolinérgica -> delirium). La solución es suspender oxibutinina y furosemida (si no hay IC real) y reducir o sustituir amlodipino por otro antihipertensivo (ej. ARA-II o IECA).",
                        },
                    },
                    {
                        "titulo": "3. Fragilidad: modelos de Fried y Rockwood e intervenciones modificadoras",
                        "rotulos": [
                            "Definición biológica frente a multimorbilidad y discapacidad",
                            "Fenotipo físico de Fried y criterios operativos",
                            "Acumulación de déficits (Rockwood), CFS y escala FRAIL",
                            "Intervenciones basadas en evidencia para revertir prefragilidad",
                        ],
                        "puntos": [
                            "La fragilidad es un síndrome biológico de disminución multisistémica de reservas y vulnerabilidad extrema ante estresores menores, predictor potente de delirium, caídas, hospitalización, institucionalización y muerte. Aunque se solapa con multimorbilidad y discapacidad, un paciente puede ser frágil antes de volverse dependiente, ofreciendo una ventana terapéutica clave.",
                            "El fenotipo físico de Fried evalúa cinco criterios: pérdida involuntaria de peso (>=4.5 kg o >=5 % en 1 año), agotamiento, debilidad (baja fuerza de prensión con dinamómetro), lentitud de la marcha (<0.8 m/s en 4 metros) y baja actividad física: 0 = robusto, 1–2 = prefrágil y >=3 = frágil.",
                            "El modelo de acumulación de déficits de Rockwood sustenta la Escala Clínica de Fragilidad (CFS, 1 muy en forma a 9 enfermo terminal; >=5 frágil), muy útil para estratificar riesgo en cirugía, UCI y TAVI; en consulta ambulatoria resulta rápida la escala FRAIL (Fatiga, Resistencia, Deambulación, Enfermedades, Pérdida de peso).",
                            "Las intervenciones con mayor respaldo para revertir prefragilidad y frenar fragilidad son el ejercicio multicomponente supervisado (fuerza progresiva + equilibrio + aeróbico, tipo Vivifrail), aporte proteico de 1.0–1.2 g/kg/día (hasta 1.2–1.5 g/kg/día en enfermedad aguda sin ERC avanzada), reposición de vitamina D y revisión periódica de polifarmacia.",
                        ],
                    },
                    {
                        "titulo": "4. Sarcopenia (consenso EWGSOP2) y desacondicionamiento hospitalario",
                        "rotulos": [
                            "Paradigma EWGSOP2: baja fuerza muscular como eje",
                            "Algoritmo Find-Assess-Confirm-Severity y puntos de corte",
                            "Sarcopenia primaria, secundaria y obesidad sarcopénica",
                            "Prevención del deterioro funcional asociado a hospitalización",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-geriatria-beers",
                            "Algoritmo diagnóstico de sarcopenia EWGSOP2 (fuerza de prensión, silla 5 veces, DXA/BIA y velocidad de marcha) y prevención hospitalaria.",
                        ),
                        "puntos": [
                            "El consenso europeo EWGSOP2 (Cruz-Jentoft y colaboradores) redefinió la sarcopenia como una enfermedad muscular progresiva y generalizada (insuficiencia muscular) en la que la BAJA FUERZA MUSCULAR reemplaza a la baja masa muscular como criterio diagnóstico primario, dado que la fuerza predice con mucha mayor exactitud caídas, fracturas, discapacidad y mortalidad. El tamizaje inicial en consulta se realiza con el cuestionario SARC-F de cinco ítems (fuerza, asistencia para caminar, levantarse de silla, subir escaleras y caídas; puntaje >=4 positivo).",
                            "El algoritmo operativo EWGSOP2 sigue cuatro pasos ('Find-Assess-Confirm-Severity'): 1) Detección de fuerza muscular baja mediante dinamometría manual (<27 kg en hombres, <16 kg en mujeres) o prueba de levantarse 5 veces de una silla (>15 segundos), lo que ya establece 'sarcopenia probable' y justifica iniciar tratamiento de inmediato; 2) Confirmación mediante baja cantidad o calidad muscular por DXA (índice de masa muscular apendicular <7.0 kg/m2 en hombres o <5.5 kg/m2 en mujeres), bioimpedancia (BIA) o tomografía a nivel L3; y 3) Gravedad mediante desempeño físico bajo (velocidad de la marcha <=0.8 m/s, SPPB <=8 puntos o Timed Up and Go >=20 segundos = sarcopenia severa).",
                            "Debe diferenciarse la sarcopenia primaria (ligada principalmente al envejecimiento) de la sarcopenia secundaria acelerada por inmovilidad, reposo en cama, malnutrición proteico-calórica o inflamación crónica en cáncer, insuficiencia cardiaca, EPOC, cirrosis o enfermedad renal crónica. Presta especial atención a la obesidad sarcopénica, donde el exceso de tejido adiposo oculta una pérdida severa de masa y fuerza muscular, asociándose con peor desenlace quirúrgico y cardiometabólico.",
                            "La hospitalización representa un catalizador devastador de sarcopenia aguda: apenas 5 a 10 días de reposo absoluto en cama pueden provocar la pérdida de 1–2 % diario de masa muscular y hasta 10–15 % de fuerza en miembros inferiores, impidiendo al paciente recuperar su marcha al egreso. Por ello, todo internista debe prescribir movilización precoz desde las primeras 24 horas en piso, eliminar órdenes injustificadas de reposo en cama, retirar sondas y vías superfluas, asegurar soporte nutricional proteico adecuado y coordinar fisioterapia intrahospitalaria.",
                        ],
                    },
                    {
                        "titulo": "5. Caídas recurrentes y trastornos de la marcha en el adulto mayor",
                        "rotulos": [
                            "Impacto pronóstico y tamizaje sistemático de caídas",
                            "Evaluación multifactorial: marcha, ortostatismo y síncope",
                            "Fármacos incrementadores del riesgo de caídas (FRIDs)",
                            "Intervenciones efectivas y prevención secundaria de fracturas",
                        ],
                        "puntos": [
                            "Las caídas afectan aproximadamente a un tercio de los mayores de 65 años cada año y representan la causa principal de traumatismo craneoencefálico, fractura de cadera (con mortalidad del 20–30 % al primer año) y pérdida de autonomía. Incluso una caída sin fractura puede desencadenar el 'síndrome poscaída', un temor paralizante que lleva a restringir la movilidad, acelerar la sarcopenia y perpetuar nuevas caídas; las guías mundiales (World Falls Guidelines 2022) y la iniciativa STEADI recomiendan preguntar anualmente si hubo >=1 caída o sensación de inestabilidad.",
                            "Ante toda caída debes descartar en primer lugar un episodio sincopal oculto (arritmia, estenosis aórtica, TEP) o una enfermedad aguda subyacente. Superada la fase aguda, la valoración multifactorial evalúa velocidad de la marcha y equilibrio dinámico con la prueba Timed Up and Go (TUG >=12 segundos indica alto riesgo), presión arterial en decúbito y al minuto y tres minutos de bipedestación para detectar hipotensión ortostática (caída >=20 mmHg en PAS o >=10 mmHg en PAD), agudeza visual, neuropatía diabética, deformidades podológicas y barreras arquitectónicas domésticas.",
                            "La revisión dirigida de fármacos incrementadores del riesgo de caídas (FRIDs) es una de las medidas con mayor impacto clínico inmediato. Entre los principales culpables figuran benzodiacepinas, hipnóticos Z, antipsicóticos, antidepresivos (tanto tricíclicos como ISRS, que también incrementan caídas y riesgo de hiponatremia/fractura), opioides, antiepilépticos, anticolinérgicos, vasodilatadores/alfabloqueadores/diuréticos que provocan ortostatismo e hipoglucemiantes como sulfonilureas o insulina con metas demasiado estrictas.",
                            "El manejo exitoso nunca es unidireccional sino multicomponente: programas de ejercicio enfocados en equilibrio y fuerza (Tai Chi, programa Otago), deprescripción progresiva de FRIDs, corrección quirúrgica de cataratas, optimización de calzado cerrado antideslizante y adecuación domiciliaria (barras en baño, buena iluminación nocturna, eliminación de tapetes sueltos). Asimismo, toda caída con fractura por fragilidad obliga a solicitar densitometría ósea (DXA), calcular riesgo FRAX e iniciar tratamiento antiosteoporótico (bisfosfonatos o denosumab más calcio y vitamina D) conforme a criterios START.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un adulto mayor de 80 años presenta fuerza de prensión palmar de 22 kg, tarda 18 segundos en levantarse 5 veces de una silla y camina 4 metros en 6 segundos (velocidad 0.67 m/s); su DXA muestra índice de masa muscular apendicular de 6.3 kg/m2. Según EWGSOP2, ¿qué diagnóstico exacto estableces?",
                            "respuesta": "Sarcopenia severa: cumple los tres niveles de EWGSOP2 — baja fuerza muscular (<27 kg en hombre y >15 s en silla), baja masa muscular confirmada por DXA (<7.0 kg/m2) y bajo desempeño físico (velocidad de marcha <=0.8 m/s).",
                        },
                    },
                    {
                        "titulo": "6. Incontinencia urinaria y fecal y protección integral en hospitalización",
                        "rotulos": [
                            "Causas reversibles de incontinencia aguda (DIAPPERS)",
                            "Incontinencia crónica: esfuerzo, urgencia y rebosamiento",
                            "Elección farmacológica segura y residuo posmiccional",
                            "Incontinencia fecal, delirium y enfoque paliativo en fragilidad avanzada",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-geriatria-investigacion",
                            "Evaluación clínica de la incontinencia urinaria con nemotecnia DIAPPERS, manejo de sarcopenia y protección funcional del adulto mayor hospitalizado.",
                        ),
                        "puntos": [
                            "La incontinencia urinaria nunca debe aceptarse como una consecuencia 'normal' del envejecimiento. Ante un inicio agudo o empeoramiento reciente —especialmente durante una hospitalización— aplica la nemotecnia DIAPPERS para identificar causas transitorias reversibles: Delirium, Infección urinaria sintomática (recordando NO tratar bacteriuria asintomática sin síntomas urinarios ni sepsis), Atrofia vaginal o uretritis, Fármacos (Pharmaceuticals: diuréticos, anticolinérgicos, alfabloqueadores, sedantes, calcioantagonistas), Exceso de diuresis (hiperglucemia, redistribución nocturna de edema, hipercalcemia), Restricción de movilidad e Impactación fecal (Stool impaction).",
                            "Descartadas las causas transitorias, clasifica el mecanismo predominante de la incontinencia crónica: de esfuerzo (escapes con tos, risa o carga por debilidad del piso pélvico -> ejercicios supervisados de Kegel, pesarios o cirugía), de urgencia/vejiga hiperactiva (deseo miccional imperioso por hiperactividad del detrusor -> entrenamiento vesical, higiene de líquidos y cafeína), por rebosamiento (goteo continuo con vejiga distendida por hiperplasia prostática o vejiga neurogénica -> evaluar residuo posmiccional con ultrasonido vesical POCUS, patológico si >150–200 mL) y funcional (barreras cognitivas o motoras para llegar al sanitario).",
                            "Cuando se requiere farmacoterapia para incontinencia de urgencia refractaria a terapia conductual en el adulto mayor, los agonistas beta-3 adrenérgicos (mirabegrón o vibegrón; vigilar presión arterial en hipertensión severa) son preferidos sobre los antimuscarínicos tradicionales como la oxibutinina o tolterodina, dado que los anticolinérgicos penetran la barrera hematoencefálica y agravan el deterioro cognitivo, el delirium y el estreñimiento. En mujeres posmenopáusicas con atrofia genitourinaria, los estrógenos tópicos vaginales mejoran síntomas locales y reducen infecciones urinarias recurrentes sin riesgo sistémico relevante.",
                            "En la incontinencia fecal realiza siempre tacto rectal para descartar pseudodiarrea por rebosamiento secundaria a impactación fecal antes de prescribir antidiarreicos. Finalmente, integra todos los grandes síndromes geriátricos en tu pase de visita diario: aplica medidas no farmacológicas de prevención de delirium (paquete HELP: lentes, audífonos, orientación, higiene del sueño, retiro de sondas Foley), evalúa riesgo de úlceras por presión con Braden y, ante fragilidad muy avanzada o terminal (CFS 8–9), ofrece conversaciones tempranas sobre metas de cuidado y medicina paliativa.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Puntos de corte y herramientas esenciales de la práctica geriátrica R2",
                    "columnas": ["Síndrome / Dominio", "Herramienta o criterio clave", "Punto de corte patológico", "Intervención prioritaria"],
                    "filas": [
                        ["Polifarmacia / MPI", "AGS Beers 2023 y STOPP/START v3", ">=5 fármacos; MPI sin indicación sólida", "Conciliación, bajar carga anticolinérgica y deprescripción gradual"],
                        ["Fragilidad", "Fenotipo Fried / CFS / FRAIL", "Fried >=3 (1–2 prefrágil); CFS >=5", "Ejercicio multicomponente + proteína 1.0–1.2 g/kg/d + vit D"],
                        ["Sarcopenia", "Algoritmo EWGSOP2 (SARC-F >=4)", "Prensión <27 H / <16 M kg; 5 sillas >15 s; marcha <=0.8 m/s", "Entrenamiento de fuerza progresiva + movilización temprana"],
                        ["Caídas", "STEADI / TUG / Ortostatismo", "TUG >=12 s; caída PAS >=20 o PAD >=10 mmHg", "Retirar FRIDs, ejercicio de equilibrio (Tai Chi/Otago) y DXA"],
                        ["Incontinencia urinaria", "DIAPPERS + POCUS residuo posmiccional", "Residuo posmiccional >150–200 mL", "Tratar causas transitorias; preferir mirabegrón vs oxibutinina"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir antipsicóticos de rutina para agitación leve o insomnio en adultos mayores con demencia: conlleva aumento significativo de EVC, caídas y mortalidad.",
                    "Iniciar oxibutinina, difenhidramina o antidepresivos tricíclicos en pacientes mayores: su alta carga anticolinérgica precipita delirium, retención urinaria y deterioro cognitivo acelerado.",
                    "Tratar con antibióticos una bacteriuria asintomática en un adulto mayor solo por un EGO alterado o mal olor urinario, sin síntomas locales ni datos sistémicos de infección.",
                    "Mantener reposo absoluto en cama o sonda Foley sin indicación médica estricta en ancianos hospitalizados: acelera sarcopenia aguda, caídas, delirium e infecciones nosocomiales.",
                ],
                "perlas": [
                    "En geriatría, un fármaco nuevo prescrito para tratar un síntoma reciente debe hacerte sospechar siempre una cascada de prescripción antes que una nueva enfermedad.",
                    "Según EWGSOP2, la baja fuerza muscular (prensión <27 kg H / <16 kg M o >15 s en 5 sillas) ya define sarcopenia probable y justifica iniciar ejercicio de fuerza y optimización proteica sin esperar DXA.",
                    "Los criterios START v3 son igual de importantes que Beers y STOPP: evitan el edadismo terapéutico de omitir anticoagulación en FA o antirresortivos tras fractura por fragilidad.",
                    "En la incontinencia urinaria de urgencia del adulto mayor, el entrenamiento vesical es primera línea y, si se requiere fármaco, mirabegrón supera en seguridad cognitiva a la oxibutinina.",
                    "Nunca midas la función renal del adulto mayor solo mirando una creatinina sérica de 1.0 mg/dL: por la sarcopenia fisiológica puede corresponder a una TFG <40 mL/min.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos a la tercera clase del bloque siete: Medicina del adulto mayor y síndromes geriátricos. Aprenderás a mirar más allá de las guías unidimensionales para dominar la Valoración Geriátrica Integral, desarmar cascadas de prescripción con Beers 2023 y STOPP-START versión 3, diagnosticar fragilidad y sarcopenia, y prevenir caídas e incontinencia.",
                "puentes": [
                    "Comencemos estructurando los cuatro dominios de la Valoración Geriátrica Integral y los principios farmacocinéticos del envejecimiento.",
                    "Entremos al núcleo de la polifarmacia: cómo detectar cascadas de prescripción y aplicar los criterios AGS Beers 2023 y STOPP/START versión 3.",
                    "Comparemos ahora los modelos de fragilidad de Fried y Rockwood y las intervenciones que logran revertir la prefragilidad.",
                    "Revisemos el algoritmo EWGSOP2 de sarcopenia y cómo frenar el desacondicionamiento muscular durante la hospitalización.",
                    "Abordemos la evaluación multifactorial de caídas, la detección de FRIDs y la prevención secundaria de fracturas por fragilidad.",
                    "Cerremos aplicando la nemotecnia DIAPPERS a la incontinencia urinaria, eligiendo fármacos cognitivamente seguros e integrando el cuidado hospitalario del anciano.",
                ],
                "cierre": "Cuidar bien al adulto mayor significa preservar su autonomía y función tanto como controlar sus laboratorios: deprescribe con método, moviliza temprano en piso y busca siempre la cascada farmacológica oculta. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "American Geriatrics Society — 2023 Updated AGS Beers Criteria for Potentially Inappropriate Medication Use in Older Adults (J Am Geriatr Soc)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37139824/"},
                {"nombre": "O'Mahony D et al. — STOPP/START Criteria for Potentially Inappropriate Prescribing in Older People: Version 3 (Eur Geriatr Med)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37256475/"},
                {"nombre": "Cruz-Jentoft AJ et al. — Sarcopenia: Revised European Consensus on Definition and Diagnosis (EWGSOP2, Age Ageing)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30312372/"},
                {"nombre": "Montero-Odasso M et al. — World Guidelines for Falls Prevention and Management for Older Adults: A Global Initiative (Age Ageing)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/36178003/"},
            ],
            "tarjetas": [
                card("¿Cuáles son los cuatro dominios clásicos que integran la Valoración Geriátrica Integral (VGI)?", "Dominio clínico/biomédico, dominio funcional (Katz/Barthel y Lawton-Brody), dominio mental/afectivo (cognición, depresión, delirium) y dominio sociofamiliar."),
                card("¿Qué es una 'cascada de prescripción' en geriatría? Da un ejemplo clásico.", "Interpretar un efecto adverso de un medicamento como una enfermedad nueva y añadir otro fármaco; ej. amlodipino -> edema -> furosemida -> incontinencia -> oxibutinina -> delirium."),
                card("Menciona cinco clases de medicamentos fuertemente desaconsejados por los criterios AGS Beers 2023 en adultos mayores.", "Benzodiacepinas/fármacos Z, anticolinérgicos fuertes (difenhidramina, oxibutinina, tricíclicos), AINEs crónicos, sulfonilureas largas (glibenclamida) y antipsicóticos en demencia."),
                card("¿Qué diferencia esencial aportan los criterios START v3 frente a Beers y STOPP?", "Mientras Beers y STOPP detectan medicamentos inapropiados para retirar, START identifica omisiones terapéuticas beneficiosas por edadismo (ej. anticoagulación en FA, antirresortivos tras fractura)."),
                card("¿Cuáles son los cinco criterios del fenotipo físico de fragilidad de Linda Fried?", "Pérdida involuntaria de peso (>=4.5 kg o >=5 %/año), agotamiento, debilidad (baja fuerza de prensión), marcha lenta (<0.8 m/s) y baja actividad física (>=3 = frágil; 1–2 = prefrágil)."),
                card("Según el consenso EWGSOP2, ¿cuál es el criterio diagnóstico primario de sarcopenia probable y sus puntos de corte?", "Baja fuerza muscular: prensión palmar <27 kg en hombres o <16 kg en mujeres, o prueba de levantarse 5 veces de una silla >15 segundos."),
                card("¿Qué puntos de corte de EWGSOP2 confirman sarcopenia y definen sarcopenia severa?", "Confirmación (masa baja por DXA): índice apendicular <7.0 kg/m2 (H) o <5.5 kg/m2 (M); severidad: velocidad de marcha <=0.8 m/s, SPPB <=8 o TUG >=20 segundos."),
                card("¿Qué intervención no farmacológica y meta proteica tienen mayor evidencia para frenar la fragilidad y sarcopenia?", "Ejercicio multicomponente (fuerza progresiva + equilibrio + aeróbico) junto con aporte proteico de 1.0–1.2 g/kg/día (hasta 1.2–1.5 g/kg/d en enfermedad aguda sin ERC avanzada)."),
                card("¿Cómo se diagnostica hipotensión ortostática en la evaluación de caídas del adulto mayor?", "Descenso de la presión arterial sistólica >=20 mmHg o diastólica >=10 mmHg dentro de los 1 a 3 minutos tras pasar de decúbito supino a bipedestación."),
                card("¿Qué significan las letras de la nemotecnia DIAPPERS para causas reversibles de incontinencia urinaria aguda?", "Delirium, Infección sintomática, Atrofia vaginal/uretritis, Psicofármacos/diuréticos (Pharmaceuticals), Exceso de diuresis, Restricción de movilidad e Impactación fecal (Stool impaction)."),
                card("En un adulto mayor con incontinencia de urgencia refractaria a entrenamiento vesical, ¿qué fármaco se prefiere sobre oxibutinina y por qué?", "Mirabegrón (o vibegrón), agonista beta-3 adrenérgico, porque carece de efectos anticolinérgicos centrales que inducen delirium y deterioro cognitivo."),
                card("¿Qué hallazgo en ultrasonido vesical POCUS sugiere incontinencia urinaria por rebosamiento?", "Un volumen de residuo posmiccional elevado (habitualmente >150–200 mL) inmediatamente después de la micción."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 83 años con hipertensión, diabetes tipo 2 (HbA1c 6.1 %) y osteoartritis toma glibenclamida 5 mg c/12 h, clonazepam 1 mg nocturno, diclofenaco diario, amlodipino y aspirina 100 mg (sin cardiopatía ni EVC previos). Acude tras una caída matutina con mareo. Conforme a los criterios AGS Beers 2023, ¿qué conjunto de medicamentos debe priorizarse para deprescripción?",
                    [
                        "Suspender únicamente amlodipino y mantener clonazepam y glibenclamida",
                        "Deprescribir gradualmente clonazepam, sustituir/retirar glibenclamida (alto riesgo de hipoglucemia grave), retirar diclofenaco crónico y suspender aspirina de prevención primaria",
                        "Duplicar la dosis de glibenclamida para llevar HbA1c debajo de 5.5 %",
                        "Añadir difenhidramina nocturna para sustituir el clonazepam",
                    ],
                    1,
                    "Beers 2023 desaconseja fuertemente benzodiacepinas, sulfonilureas de acción larga (glibenclamida), AINEs crónicos y aspirina en prevención primaria en adultos mayores; además, difenhidramina es un anticolinérgico prohibido.",
                ),
                preg(
                    "Un varón de 78 años con fibrilación auricular permanente (CHA2DS2-VASc de 5 puntos, HAS-BLED de 2) y antecedente de fractura vertebral osteoporótica hace 6 meses acude a control sin anticoagulante oral ni tratamiento antiosteoporótico porque 'está muy grande para tomar tantas pastillas'. ¿Qué herramienta clínica identifica específicamente estas omisiones?",
                    [
                        "Criterios START versión 3 (detectan omisiones terapéuticas beneficiosas por edadismo o inercia clínica)",
                        "Escala de Braden para úlceras por presión",
                        "Cuestionario SARC-F de sarcopenia",
                        "Escala de Morse para caídas",
                    ],
                    0,
                    "Los criterios START v3 detectan la subprescripción inapropiada de terapias con beneficio demostrado en adultos mayores, como anticoagulación en FA de alto riesgo embólico y antirresortivos tras fractura por fragilidad.",
                ),
                preg(
                    "Una paciente de 76 años acude a valoración preoperatoria. Refiere pérdida involuntaria de 5.5 kg en 8 meses, agotamiento frecuente y sedentarismo; su fuerza de prensión palmar es de 13 kg y camina 4 metros a 0.65 m/s. ¿Cómo la clasificas según el fenotipo físico de Fried y qué estrategia reduce su riesgo de discapacidad?",
                    [
                        "Robusta; no requiere intervención preoperatoria",
                        "Prefrágil; indicar reposo absoluto domiciliario",
                        "Frágil (cumple 5/5 criterios de Fried); prescribir ejercicio multicomponente (fuerza + equilibrio), aporte proteico de 1.0–1.2 g/kg/día, vitamina D si hay déficit y revisión farmacológica",
                        "Únicamente sarcopenia leve; prohibir ejercicio de resistencia por edad",
                    ],
                    2,
                    "Cumplir >=3 criterios del fenotipo de Fried confirma fragilidad; la intervención con mayor evidencia es el ejercicio multicomponente con entrenamiento progresivo de fuerza y optimización proteica.",
                ),
                preg(
                    "De acuerdo con el consenso europeo EWGSOP2, ¿cuál de los siguientes parámetros establece por sí solo el diagnóstico de 'sarcopenia probable' y justifica iniciar medidas terapéuticas de inmediato?",
                    [
                        "Índice de masa corporal menor a 25 kg/m2",
                        "Fuerza de prensión palmar <27 kg en hombres (<16 kg en mujeres) o tiempo >15 segundos para levantarse 5 veces de una silla",
                        "Creatinina sérica de 0.7 mg/dL",
                        "Edad mayor a 75 años sin medición funcional",
                    ],
                    1,
                    "EWGSOP2 prioriza la baja fuerza muscular (dinamometría o prueba de silla 5 veces) como criterio de entrada de sarcopenia probable, suficiente para iniciar intervención.",
                ),
                preg(
                    "Un hombre de 81 años hipertenso con antecedentes de caídas presenta PA en decúbito supino de 148/84 mmHg y, a los 2 minutos de ponerse de pie, PA de 118/70 mmHg con sensación de aturdimiento; toma prazosina, hidroclorotiazida y sertralina. ¿Cuál es tu interpretación y medida inicial?",
                    [
                        "Hipotensión ortostática significativa (caída de 30/14 mmHg), revisar y deprescribir fármacos precipitantes (especialmente el alfabloqueador prazosina y ajustar diurético), hidratación y medidas físicas posturales",
                        "Respuesta fisiológica normal del envejecimiento; incrementar prazosina",
                        "Emergencia hipertensiva; iniciar labetalol intravenoso",
                        "Diagnóstico definitivo de enfermedad de Parkinson avanzada sin necesidad de revisar medicamentos",
                    ],
                    0,
                    "Una caída >=20 mmHg en PAS o >=10 mmHg en PAD al 1–3 min confirma hipotensión ortostática; los alfabloqueadores (prazosina/doxazosina) figuran en Beers 2023 por causar ortostatismo y caídas.",
                ),
                preg(
                    "Una mujer de 79 años sin deterioro cognitivo previo refiere escapes de orina precedidos de deseo miccional súbito e imperioso que no le permiten llegar al baño, con residuo posmiccional por POCUS de 25 mL y EGO normal. El entrenamiento vesical solo logró mejoría parcial. ¿Cuál es la opción farmacológica más segura?",
                    [
                        "Oxibutinina de liberación inmediata 5 mg cada 8 horas",
                        "Mirabegrón (agonista beta-3 adrenérgico), por su ausencia de carga anticolinérgica central, vigilando presión arterial",
                        "Colocación permanente de sonda Foley",
                        "Furosemida vespertina para vaciar la vejiga antes de dormir",
                    ],
                    1,
                    "Con residuo posmiccional normal e incontinencia de urgencia refractaria a terapia conductual, mirabegrón es más seguro que los anticolinérgicos (oxibutinina) en adultos mayores.",
                ),
                preg(
                    "Un varón de 84 años hospitalizado por neumonía desarrolla escapes continuos de orina e inquietud al tercer día; se le inició difenhidramina para dormir ayer. El POCUS vesical estima un volumen intravesical de 720 mL tras intentar orinar. ¿Qué tipo de incontinencia presenta y qué acción inmediata realizas?",
                    [
                        "Incontinencia de esfuerzo; iniciar ejercicios de Kegel",
                        "Incontinencia por rebosamiento/retención urinaria aguda precipitada por anticolinérgico; suspender difenhidramina, descomprimir vejiga con sonda transitoria y evaluar obstrucción prostática/impactación fecal",
                        "Vejiga hiperactiva primaria; añadir oxibutinina",
                        "Infección urinaria aislada; mantener difenhidramina e iniciar ciprofloxacino",
                    ],
                    1,
                    "Un residuo posmiccional de 720 mL confirma retención urinaria con incontinencia por rebosamiento, precipitada por difenhidramina (anticolinérgico Beers); exige suspender el fármaco y descompresión vesical.",
                ),
                preg(
                    "Una paciente de 86 años institucionalizada con demencia moderada tiene un EGO tomado de rutina con nitritos positivos y 25 leucocitos/campo, pero se encuentra afebril, normotensa, con estado mental en su basal y sin disuria ni dolor suprapúbico. ¿Qué conducta corresponde a la buena práctica geriátrica?",
                    [
                        "Iniciar meropenem intravenoso por 7 días por ser adulta mayor",
                        "Prescribir nitrofurantoína indefinida para esterilizar la orina",
                        "No administrar antibióticos (bacteriuria asintomática), mantener hidratación y vigilancia clínica",
                        "Colocar sonda Foley para cuantificar diuresis estricta",
                    ],
                    2,
                    "La bacteriuria asintomática es muy prevalente en ancianos institucionalizados; tratarla sin síntomas urinarios ni sepsis no reduce morbimortalidad y aumenta resistencia bacteriana y diarrea por C. difficile.",
                ),
            ],
            "caso": {
                "titulo": "Cascada de prescripción y caídas en el adulto mayor hospitalizado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en piso de Medicina Interna a una mujer de 82 años ingresada tras una caída nocturna en casa con contusión pélvica (sin fractura en radiografía). Su hija comenta que desde hace 3 meses está más torpe, ha perdido 5 kg y presenta confusión por las noches. Su lista de nueve medicamentos incluye amlodipino 10 mg, furosemida 40 mg (añadida hace 2 meses por edema de tobillos), oxibutinina 5 mg c/12 h (añadida hace 1 mes por urgencia urinaria), glibenclamida 5 mg c/12 h (HbA1c 6.0 %), clonazepam 1 mg nocturno y naproxeno diario. Tiene PA acostada 138/76 y de pie 112/64 mmHg, fuerza de prensión de 12 kg y glucosa capilar de 68 mg/dL. ¿Cuál es tu diagnóstico farmacológico y primera intervención?",
                        "opciones": [
                            {
                                "t": "Identificar cascada de prescripción (amlodipino -> edema -> furosemida -> urgencia urinaria -> oxibutinina -> delirium) más múltiples criterios Beers 2023 (glibenclamida, clonazepam, naproxeno, oxibutinina); suspender de inmediato oxibutinina, glibenclamida y naproxeno, y planear retiro gradual de clonazepam",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Valoración geriátrica impecable: desenmascaraste la cascada completa, explicaste la hipoglucemia (68 mg/dL), el ortostatismo (caída de 26 mmHg) y el delirium, y evitaste suspender abruptamente el clonazepam.",
                            },
                            {
                                "t": "Mantener todos sus medicamentos crónicos intactos y añadir haloperidol nocturno para la confusión y levodopa por la torpeza motora",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Grave error iatrogénico: añadir haloperidol y levodopa agravaría la cascada de prescripción, el riesgo de caídas y la mortalidad.",
                            },
                            {
                                "t": "Suspender de golpe en una sola noche el clonazepam que toma desde hace 4 años y aumentar la glibenclamida para controlar mejor su diabetes",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Doble peligro: la retirada brusca de benzodiacepinas crónicas desencadena síndrome de abstinencia y delirium grave, y con HbA1c de 6.0 % y glucosa de 68 mg/dL la glibenclamida está causando hipoglucemia.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Se suspenden oxibutinina, naproxeno y glibenclamida (ajustando meta de HbA1c a 7.5–8.0 % con metformina dosis ajustada a TFG), se reemplaza amlodipino + furosemida (sin datos de IC) por losartán dosis baja y se inicia esquema de descenso gradual de clonazepam. Al tercer día en piso la paciente está lúcida (CAM negativo), pero permanece acostada todo el día porque enfermería teme que vuelva a caer; su fuerza de prensión fue de 12 kg y su TUG previo al ingreso era de 17 segundos. ¿Qué ordenas para el resto de la hospitalización?",
                        "opciones": [
                            {
                                "t": "Mantener reposo estricto en cama con barandales elevados y colocar sonda Foley para evitar que se levante al baño",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Contraproducente: la inmovilización y la sonda Foley aceleran la sarcopenia hospitalaria, precipitan delirium e incrementan infecciones urinarias nosocomiales.",
                            },
                            {
                                "t": "Iniciar movilización precoz supervisada con fisioterapia, retirar cualquier dispositivo innecesario, asegurar aporte proteico de 1.2 g/kg/día y aplicar medidas no farmacológicas de prevención de delirium (paquete HELP)",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente manejo hospitalario geriátrico: proteges su masa muscular ante una sarcopenia probable (prensión 12 kg <16 kg) y evitas el desacondicionamiento funcional.",
                            },
                            {
                                "t": "Indicar difenhidramina nocturna para asegurar 8 horas de sueño continuo en el hospital",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error: la difenhidramina es altamente anticolinérgica (Beers 2023) y desencadenará de nuevo delirium y retención urinaria.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al momento del egreso la paciente camina con bastón acompañada de su hija, ya no tiene hipotensión ortostática y la urgencia urinaria mejoró notablemente tras suspender la furosemida. Sin embargo, persisten síntomas leves de vejiga hiperactiva y un antecedente de fractura de muñeca hace dos años nunca estudiado. ¿Qué plan ambulatorio integral cierra el caso conforme a Beers 2023 y STOPP/START v3?",
                        "opciones": [
                            {
                                "t": "Referir a programa de ejercicio multicomponente (fuerza y equilibrio/Otago), entrenamiento vesical (con mirabegrón solo si es necesario), solicitar DXA + vitamina D para iniciar terapia antiosteoporótica (criterio START) y adecuar el domicilio contra caídas",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Plan ambulatorio sobresaliente: combates la sarcopenia/caídas, corriges la omisión de osteoporosis bajo START v3 y proteges la función cognitiva.",
                            },
                            {
                                "t": "Reiniciar oxibutinina oral a dosis bajas y omitir estudio de osteoporosis porque a los 82 años ya no beneficia tratar los huesos",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Doble error: la oxibutinina reactivará el riesgo cognitivo y omitir el estudio tras fractura por fragilidad constituye edadismo contrario a START v3.",
                            },
                            {
                                "t": "Indicar reposo relativo en sillón durante 6 meses y prescribir aspirina 100 mg diarios para prevención cardiovascular primaria",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: el sedentarismo empeora fragilidad/sarcopenia y la aspirina en prevención primaria en mayores de 80 años está desaconsejada por Beers 2023 por riesgo hemorrágico.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia. Desactivaste una cascada de prescripción compleja, previniste el deterioro funcional intrahospitalario y consolidaste un plan ambulatorio alineado con Beers 2023, START v3 y EWGSOP2.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 4: Ultrasonido a la cabecera del paciente (POCUS)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b7-pocus-cabecera",
            "numero": 4,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Ultrasonido a la cabecera del paciente (POCUS)",
            "subtitulo": "Evaluación pulmonar (líneas B, derrame, neumotórax), vena cava inferior y VExUS, ecocardiografía focalizada (FoCUS), ultrasonido abdominal rápido (eFAST) y protocolo RUSH",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Protocolos POCUS para el internista: ultrasonido pulmonar BLUE, VCI/VExUS, ecocardiografía focalizada FoCUS, eFAST/TVP y RUSH en choque",
            "preguntaInicial": "Un varón de 64 años en piso de Medicina Interna desarrolla súbitamente disnea intensa, hipotensión de 82/50 mmHg y taquicardia de 126 lpm; el POCUS muestra líneas A bilaterales con deslizamiento pleural conservado, ventrículo derecho dilatado con relación VD:VI >1 y signo de la D, VCI fija de 2.5 cm y vena femoral común derecha no compresible: ¿qué diagnóstico confirmas en menos de 3 minutos y qué decisión terapéutica disparas?",
            "resumen": {
                "intro": "El ultrasonido a la cabecera del paciente (POCUS) se ha consolidado como el quinto pilar de la exploración física del internista moderno. Sin sustituir estudios formales cuando se requiere cuantificación avanzada, responde preguntas clínicas dicotómicas urgentes que elevan la precisión diagnóstica en disnea, choque y lesión renal aguda, a la vez que multiplica la seguridad de procedimientos invasivos. En esta lección dominarás el ultrasonido pulmonar, VCI y VExUS, ecocardiografía focalizada (FoCUS), eFAST/TVP y su síntesis en el protocolo RUSH.",
                "secciones": [
                    {
                        "titulo": "1. Física aplicada, transductores y optimización de imagen en POCUS",
                        "rotulos": [
                            "Frecuencia, penetración e impedancia acústica",
                            "Selección de sonda lineal, convexa y sectorial",
                            "Orientación del marcador y ajustes esenciales (knobology)",
                            "Principios clínicos y gobernanza POCUS (SHM)",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-pocus-protocolos",
                            "Arquitectura de protocolos POCUS para Medicina Interna: pulmón (BLUE), VCI/VExUS, ecocardiografía FoCUS, eFAST/TVP y RUSH.",
                        ),
                        "puntos": [
                            "El ultrasonido diagnóstico emplea cristales piezoeléctricos (2–15 MHz) bajo una regla física central: a mayor frecuencia, mayor resolución superficial pero menor penetración; a menor frecuencia, mayor profundidad a expensas de resolución. El líquido puro se observa negro (anecoico) con reforzamiento acústico posterior, mientras que el hueso y el aire reflejan casi toda la onda produciendo sombra acústica o reverberación.",
                            "En Medicina Interna usarás tres transductores: lineal de alta frecuencia (7–15 MHz: accesos venosos, TVP, línea pleural/neumotórax, tejidos blandos), convexo de baja frecuencia (2–5 MHz: eFAST, riñones, vejiga, aorta, ascitis y derrame pleural) y sectorial/phased-array de huella pequeña (1–5 MHz: ecocardiografía entre costillas, VCI y pulmón rápido).",
                            "Optimiza cada imagen dominando profundidad (estructura objetivo centrada con referencia posterior), ganancia/TGC, foco y modo M/Doppler color. Respeta la orientación del marcador de sonda: en examen general/abdominal apunta a cefálico o derecha del paciente (marcador de pantalla a la izquierda); en cardiología convencional el marcador de pantalla se ubica a la derecha.",
                            "Las guías de la Society of Hospital Medicine (SHM) establecen que el POCUS responde preguntas dicotómicas integradas a la probabilidad pretest (¿hay derrame pericárdico?, ¿hidronefrosis?, ¿líneas B difusas?). Corrobora siempre hallazgos en dos planos ortogonales, documenta en expediente y emplea fundas estériles en todo procedimiento invasivo.",
                        ],
                    },
                    {
                        "titulo": "2. Ultrasonido pulmonar: líneas A, líneas B, consolidación, derrame y neumotórax",
                        "rotulos": [
                            "Signo del murciélago, deslizamiento pleural y líneas A",
                            "Síndrome intersticial (líneas B): edema vs neumonía",
                            "Consolidación pulmonar y derrame pleural (signo de columna)",
                            "Descarte y confirmación de neumotórax (punto pulmonar)",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Patrones clave del ultrasonido pulmonar (líneas A, líneas B difusas, derrame pleural, neumotórax) y correlación con ventanas FoCUS y VCI.",
                        ),
                        "puntos": [
                            "El examen pulmonar parte del 'signo del murciélago': dos costillas adyacentes con su sombra acústica posterior y, medio centímetro por debajo, la línea pleural brillante e hiperecoica. En el pulmón aireado normal, el movimiento de la pleura visceral sobre la parietal genera el deslizamiento pleural ('hormigas marchando' en modo B y 'signo de la playa' o seashore sign en modo M) junto con líneas A —artefactos horizontales equidistantes de reverberación— que indican aireación normal, exacerbación de EPOC/asma o neumotórax cuando el deslizamiento desaparece.",
                            "Las líneas B son artefactos verticales hiperecoicos tipo rayo láser que nacen estrictamente en la línea pleural, borran las líneas A, se desplazan con la respiración y llegan hasta el borde inferior de la pantalla (>=3 por espacio intercostal define síndrome intersticial). Un patrón bilateral, simétrico y difuso con línea pleural fina y lisa sugiere fuertemente edema agudo pulmonar cardiogénico (sensibilidad y especificidad >90 %, superior a la radiografía portátil), mientras que líneas B focales o parcheadas con pleura irregular orientan a neumonía, SDRA o enfermedad pulmonar intersticial.",
                            "La consolidación muestra ecotextura tisular similar al hígado ('hepatización pulmonar'), borde profundo irregular ('signo del desgarro' o shred sign) y broncograma aéreo dinámico (burbujas hiperecoicas móviles en inspiración, altamente específicas de neumonía frente al broncograma estático de atelectasia). El derrame pleural aparece en zonas declives como colección anecoica sobre el diafragma con 'signo de la columna' (cuerpos vertebrales visibles cefálicos al diafragma) y 'signo del sinusoide' en modo M; el POCUS detecta derrames desde 20 mL y guía toracocentesis con menor riesgo de neumotórax.",
                            "En la búsqueda de neumotórax (insonado en el punto más anterior del tórax en decúbito supino), identificar deslizamiento pleural, pulso pulmonar o al menos una línea B DESCARTA neumotórax en ese punto con valor predictivo negativo cercano al 100 %. La ausencia de deslizamiento con 'signo del código de barras / estratosfera' en modo M sugiere neumotórax (recordando falsos positivos como intubación selectiva, apnea, pleurodesis o bullas), mientras que el 'punto pulmonar' —límite exacto donde el pulmón colapsado vuelve a tocar la pared— lo confirma con 100 % de especificidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente con EPOC y falla cardiaca ingresa con disnea aguda; el POCUS pulmonar anterior y lateral muestra múltiples líneas B bilaterales difusas en todas las zonas con línea pleural lisa y derrame pleural bilateral pequeño. ¿Qué diagnóstico apoya este patrón y por qué supera a la auscultación aislada?",
                            "respuesta": "Apoya fuertemente edema agudo pulmonar cardiogénico (síndrome intersticial difuso bilateral), ya que una exacerbación pura de EPOC mostraría líneas A bilaterales con deslizamiento conservado; el POCUS tiene >90 % de sensibilidad y especificidad frente a la baja sensibilidad de estertores o radiografía portátil.",
                        },
                    },
                    {
                        "titulo": "3. Vena cava inferior (VCI), congestión venosa (VExUS) y respuesta a fluidos",
                        "rotulos": [
                            "Técnica subcostal correcta y diferenciación de la aorta",
                            "Estimación de presión auricular derecha (criterios ASE)",
                            "Limitaciones fisiológicas de la VCI aislada",
                            "Evaluación multimodal de congestión (VExUS) y fluidos",
                        ],
                        "puntos": [
                            "La vena cava inferior se evalúa en eje longitudinal subcostal visualizando claramente su desembocadura en la aurícula derecha y la entrada de la vena hepática, midiendo su diámetro anteroposterior a 1–2 cm caudal a la vena hepática (2–3 cm de la unión cavoatrial). Distínguela siempre de la aorta abdominal, ubicada a la izquierda de la línea media, de paredes más gruesas y pulsátiles y con nacimiento del tronco celíaco y la arteria mesentérica superior.",
                            "En pacientes con ventilación espontánea, los criterios ASE estiman la presión auricular derecha (PAD): una VCI <=2.1 cm con colapso inspiratorio >50 % sugiere PAD baja (~3 mmHg, compatible con ausencia de congestión o hipovolemia); una VCI >2.1 cm con colapso <50 % refleja PAD elevada (~15 mmHg: sobrecarga hídrica, IC derecha, taponamiento cardiaco o TEP masivo); combinaciones intermedias corresponden a una PAD cercana a 8 mmHg.",
                            "Evita tratar la VCI aislada como una prueba infalible de respuesta a volumen: un esfuerzo inspiratorio intenso (crisis asmática, acidosis metabólica) genera presión intratorácica negativa extrema que la colapsa artificialmente; bajo ventilación mecánica con presión positiva la VCI se dilata en inspiración en lugar de colapsar; y la insuficiencia tricuspídea grave, hipertensión pulmonar crónica o hipertensión intraabdominal alteran su relación con la precarga.",
                            "El sistema VExUS (Venous Excess Ultrasound) cuantifica congestión venosa sistémica grave cuando la VCI supera 2.0 cm evaluando con Doppler pulsado las venas hepáticas, la vena porta (pulsatilidad >=30 % moderada y >=50 % severa) y las venas intrarrenales (flujo monofásico diastólico), prediciendo lesión renal aguda congestiva y guiando el retiro agresivo de volumen. En choque, combina el POCUS pulmonar con pruebas dinámicas como elevación pasiva de piernas y VTI del tracto de salida del VI.",
                        ],
                    },
                    {
                        "titulo": "4. Ecocardiografía focalizada (FoCUS): cuatro ventanas y cinco preguntas",
                        "rotulos": [
                            "Cuatro ventanas estándar y diferenciación pericárdica/pleural",
                            "Estimación cualitativa de FEVI y medición de EPSS",
                            "Derrame pericárdico y signos de taponamiento cardiaco",
                            "Sobrecarga aguda del ventrículo derecho y signo de la D",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-pocus-protocolos",
                            "Las cuatro ventanas de FoCUS (PLAX, PSAX, A4C y subcostal) y criterios sonográficos de disfunción VI, taponamiento y sobrecarga aguda del VD.",
                        ),
                        "puntos": [
                            "FoCUS emplea cuatro ventanas: paraesternal eje largo (PLAX), paraesternal eje corto (PSAX, músculos papilares), apical 4 cámaras (A4C) y subcostal 4 cámaras (clave en EPOC, obesidad y RCP). En PLAX, el derrame pericárdico discurre ANTERIOR a la aorta descendente y el derrame pleural POSTERIOR.",
                            "Estima la función sistólica del VI visualmente ('eyeballing': hiperdinámica, normal, moderada o gravemente deprimida) y con la separación del punto E mitral septal (EPSS en PLAX modo M: normal <7 mm; >10 mm predice FEVI <40–50 % sin estenosis mitral ni insuficiencia aórtica severa).",
                            "En derrame pericárdico, los signos sonográficos de taponamiento cardiaco incluyen colapso sistólico de la aurícula derecha (temprano y sensible), colapso diastólico del ventrículo derecho (alta especificidad), VCI pletórica fija sin colapso y 'swinging heart' en derrames masivos.",
                            "En sobrecarga aguda del VD (TEP de alto riesgo o hipertensión pulmonar), busca dilatación con relación VD:VI >=1.0 en A4C, aplanamiento septal en 'signo de la D' en PSAX, signo de McConnell (hipocinesia de pared libre con ápex preservado) y TAPSE <17 mm.",
                        ],
                    },
                    {
                        "titulo": "5. Ultrasonido abdominal rápido (eFAST), vía urinaria, aorta y TVP",
                        "rotulos": [
                            "Ventanas de eFAST para líquido libre y hemoperitoneo",
                            "Hidronefrosis y volumen vesical en lesión renal aguda",
                            "Tamizaje focalizado de aorta abdominal y vía biliar",
                            "Compresión venosa para TVP y guía de procedimientos",
                        ],
                        "puntos": [
                            "FAST evalúa líquido libre anecoico en cuatro ventanas: cuadrante superior derecho (receso de Morison y punta hepática inferior, sitio más sensible en supino), cuadrante superior izquierdo (esplenorrenal y subdiafragmático), pelvis suprapúbica (saco de Douglas/rectovesical) y subxifoidea pericárdica; eFAST suma tórax bilateral para neumotórax y hemotórax.",
                            "En lesión renal aguda, el POCUS descarta obstrucción posrenal buscando hidronefrosis bilateral (pelvis y cálices dilatados comunicantes sin flujo Doppler interno) y calculando volumen vesical (0.52 × ancho × alto × profundidad; >300–500 mL confirma retención urinaria aguda).",
                            "El rastreo de aorta abdominal desde epigastrio hasta bifurcación ilíaca (pared externa a externa) identifica aneurisma con >=3.0 cm (>=5.5 cm alto riesgo de ruptura en hipotensos con dolor lumbar). En hipocondrio derecho detecta litos con sombra acústica, pared vesicular >3 mm, líquido pericolecístico y signo de Murphy sonográfico.",
                            "La compresión venosa de 2–3 puntos con sonda lineal (femoral común, bifurcación femoral y poplítea) descarta o confirma TVP proximal (exactitud >90–95 %) según colapso completo de la vena. Además, la guía ecográfica en tiempo real es estándar obligatorio en accesos venosos centrales, paracentesis y toracocentesis.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 68 años con cáncer de ovario ingresa por hipotensión y disnea; en la ventana PLAX observas una banda anecoica circunferencial que se extiende ANTERIOR a la aorta torácica descendente, junto con colapso diastólico del ventrículo derecho y VCI de 2.4 cm sin colapso. ¿Cuál es el diagnóstico y conducta urgente?",
                            "respuesta": "Derrame pericárdico con fisiología de taponamiento cardiaco (anterior a la aorta descendente, colapso diastólico del VD y VCI pletórica fija). Exige pericardiocentesis urgente guiada por ultrasonido mientras se mantiene precarga cautelosa.",
                        },
                    },
                    {
                        "titulo": "6. Integración clínica: protocolo RUSH en choque y abordaje de disnea aguda",
                        "rotulos": [
                            "Arquitectura del protocolo RUSH: bomba, tanque y tuberías",
                            "Perfiles RUSH de choque hipovolémico y cardiogénico",
                            "Perfiles RUSH de choque obstructivo y distributivo",
                            "Errores frecuentes, reevaluación dinámica y calidad",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Síntesis clínica del protocolo RUSH ('Pump, Tank, Pipes') para diferenciar los cuatro tipos de choque en menos de cinco minutos.",
                        ),
                        "puntos": [
                            "Ante un paciente con hipotensión o choque indiferenciado, el protocolo RUSH (Rapid Ultrasound in Shock) integra las ventanas ya aprendidas en una secuencia mnemotécnica de tres compartimentos ejecutada en menos de cinco minutos: la BOMBA (FoCUS: contractilidad del VI, derrame pericárdico/taponamiento y sobrecarga del VD), el TANQUE (VCI para estimar precarga, pulmón para detectar líneas B o neumotórax, y ventanas FAST para buscar líquido libre pleural o peritoneal) y las TUBERÍAS (aorta abdominal para aneurisma/disección y compresión venosa femoral/poplítea para TVP).",
                            "En el choque hipovolémico o hemorrágico encontrarás una bomba hiperdinámica de cavidades pequeñas ('paredes ventriculares que se besan'), un tanque vacío (VCI pequeña <1.5 cm con colapso casi total y, si es hemorrágico, líquido libre en espacio de Morison, pelvis o cavidad pleural) y tuberías donde debe descartarse ruptura de aneurisma aórtico. En el choque cardiogénico verás una bomba gravemente hipocinética con VI dilatado y EPSS >10 mm, un tanque sobrecargado (VCI pletórica fija >2.1 cm acompañada de líneas B bilaterales difusas en pulmones) y tuberías sin alteraciones agudas.",
                            "El choque obstructivo se identifica de forma fulminante diferenciando sus tres causas reversibles: taponamiento cardiaco (derrame pericárdico con colapso diastólico de VD y VCI fija), tromboembolia pulmonar masiva (VD dilatado >=VI, signo de la D, VCI pletórica, líneas A pulmonares y frecuentemente TVP positiva en piernas) o neumotórax a tensión (ausencia de deslizamiento pleural y código de barras con VCI dilatada). Por su parte, el choque distributivo/séptico suele mostrar inicialmente una bomba hiperdinámica (aunque puede evolucionar a miocardiopatía séptica hipocinética), VCI colapsable antes de la reanimación y búsqueda dirigida del foco (consolidación neumónica, hidronefrosis infectada o colecistitis).",
                            "La máxima utilidad del POCUS reside en la reevaluación seriada: durante la reanimación con fluidos en sepsis, la aparición de nuevas líneas B bilaterales en el pulmón advierte precozmente congestión hidrostática y ordena detener bolos de cristaloides antes de causar edema pulmonar franco. Evita los errores clásicos del principiante: no confundas la grasa epicárdica anterior con derrame pericárdico, ni la vesícula biliar con la VCI, nunca diagnostiques sin dos planos ortogonales y recuerda que un hallazgo POCUS siempre se interpreta dentro del contexto clínico integral.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz integradora del protocolo RUSH en los cuatro tipos de choque",
                    "columnas": ["Tipo de choque", "Bomba (FoCUS)", "Tanque (VCI / Pulmón / FAST)", "Tuberías (Aorta / Venas)"],
                    "filas": [
                        ["Hipovolémico / Hemorrágico", "VI hiperdinámico ('paredes que se besan')", "VCI colapsada (<1.5 cm); líneas A; posible FAST+ o hemotórax", "Descartar aneurisma de aorta abdominal roto (>=3–5.5 cm)"],
                        ["Cardiogénico", "VI hipocinético dilatado (EPSS >10 mm)", "VCI pletórica fija (>2.1 cm); líneas B bilaterales difusas", "Normales (evaluar congestión venosa con VExUS)"],
                        ["Obstructivo (Taponamiento)", "Derrame pericárdico + colapso diastólico VD / sistólico AD", "VCI pletórica fija sin colapso; pulmón seco", "Normales"],
                        ["Obstructivo (TEP / Neumotórax)", "TEP: VD:VI >=1, signo D, McConnell; Neumotórax: normal/comprimido", "VCI pletórica; TEP: líneas A; Neumotórax: sin deslizamiento", "TEP: vena femoral o poplítea no compresible (TVP+)"],
                        ["Distributivo (Séptico)", "Hiperdinámico inicial (o hipocinético si miocardiopatía séptica)", "VCI variable/colapsable inicial; buscar foco (consolidación/pus)", "Normales; vigilar aparición de líneas B tras bolos de fluidos"],
                    ],
                },
                "banderas_rojas": [
                    "Confundir un derrame pleural izquierdo con un derrame pericárdico en PLAX e intentar pericardiocentesis innecesaria: el derrame pericárdico siempre pasa ANTERIOR a la aorta descendente.",
                    "Basar una carga agresiva de fluidos únicamente en una VCI colapsable en un paciente con esfuerzo inspiratorio extremo o bajo ventilación mecánica sin reevaluar líneas B pulmonares.",
                    "Diagnosticar neumotórax solo por ausencia de deslizamiento pleural sin considerar intubación selectiva, pleurodesis, apnea o ausencia de punto pulmonar en un paciente estable.",
                    "Utilizar una sonda lineal para evaluar líquido libre profundo en espacio de Morison o aorta abdominal en un paciente obeso: su alta frecuencia no penetra suficiente profundidad.",
                ],
                "perlas": [
                    "En ultrasonido pulmonar, detectar deslizamiento pleural o al menos una línea B descarta neumotórax en ese punto con valor predictivo negativo cercano al 100 %, mientras que el punto pulmonar lo confirma con 100 % de especificidad.",
                    "Un patrón bilateral difuso de líneas B con línea pleural lisa diagnostica edema agudo pulmonar cardiogénico con mayor precisión que la auscultación y la radiografía portátil de tórax.",
                    "En ventana paraesternal eje largo (PLAX), el derrame pericárdico discurre ANTERIOR a la aorta torácica descendente y el derrame pleural discurre POSTERIOR a ella.",
                    "Un EPSS >10 mm en modo M desde PLAX predice de forma rápida y fiable una FEVI reducida (<40–50 %) en ausencia de estenosis mitral o insuficiencia aórtica severa.",
                    "En el protocolo RUSH, combinar líneas A pulmonares + VD dilatado con signo de la D + VCI pletórica + vena femoral no compresible confirma TEP de alto riesgo al pie de la cama en menos de 5 minutos.",
                ],
            },
            "guion": {
                "entrada": "Llegamos a una de las herramientas más transformadoras de la residencia de Medicina Interna: el ultrasonido a la cabecera del paciente o POCUS. Hoy integrarás física básica y selección de transductores con ultrasonido pulmonar, VCI y VExUS, ecocardiografía focalizada FoCUS, eFAST abdominal y el protocolo RUSH para resolver disnea y choque en minutos.",
                "puentes": [
                    "Empecemos dominando los principios físicos, los tres transductores esenciales y el ajuste fino de imagen para evitar artefactos engañosos.",
                    "Pasemos al ultrasonido pulmonar: aprende a leer líneas A, líneas B, consolidaciones, derrame pleural y a descartar o confirmar neumotórax al instante.",
                    "Exploremos ahora la vena cava inferior, sus verdaderos límites hemodinámicos y el sistema VExUS para cuantificar congestión venosa orgánica.",
                    "Revisemos las cuatro ventanas de ecocardiografía focalizada FoCUS para evaluar contractilidad, EPSS, taponamiento y sobrecarga aguda del ventrículo derecho.",
                    "Avancemos al abdomen rápido con eFAST, evaluación de hidronefrosis y globo vesical, tamizaje de aorta abdominal y compresión venosa para TVP.",
                    "Cerremos integrando todo el bloque en el protocolo RUSH de bomba, tanque y tuberías para clasificar cualquier choque indiferenciado.",
                ],
                "cierre": "El POCUS convierte la incertidumbre de la guardia en decisiones fisiológicas precisas: confirma siempre en dos planos, integra tus hallazgos con la probabilidad pretest y reevalúa dinámicamente tras cada intervención. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "Soni NJ et al. — Society of Hospital Medicine (SHM) Position Statement on Point-of-Care Ultrasound for Hospitalists (J Hosp Med)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31251142/"},
                {"nombre": "Lichtenstein DA — BLUE-Protocol and FALLS-Protocol: Two Applications of Lung Ultrasound in the Critically Ill (Chest)", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/26033127/"},
                {"nombre": "Via G et al. — International Evidence-Based Recommendations for Focused Cardiac Ultrasound (FoCUS, J Am Soc Echocardiogr)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24951446/"},
                {"nombre": "Beaubien-Souligny W et al. — Quantifying Systemic Congestion with Point-of-Care Ultrasound: Development of the VExUS Grading System (Ultrasound J)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32270297/"},
                {"nombre": "Perera P et al. — The RUSH Exam: Rapid Ultrasound in SHock in the Evaluation of the Critically Ill (Emerg Med Clin North Am)", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/19945597/"},
            ],
            "tarjetas": [
                card("¿Qué transductor POCUS eliges para (a) acceso venoso/TVP, (b) eFAST/riñón y (c) ecocardiografía focalizada?", "(a) Lineal de alta frecuencia (7–15 MHz); (b) Convexo/curvilíneo de baja frecuencia (2–5 MHz); (c) Sectorial/phased-array de huella pequeña (1–5 MHz)."),
                card("En ultrasonido pulmonar, ¿qué características definen las líneas B patológicas y qué sugiere un patrón bilateral difuso y homogéneo?", "Artefactos verticales hiperecoicos nacidos en la línea pleural que borran líneas A y llegan al fondo (>=3/espacio); bilaterales difusos con pleura lisa sugieren edema agudo pulmonar cardiogénico."),
                card("¿Qué hallazgos en ultrasonido pulmonar DESCARTAN y cuál CONFIRMA con 100 % de especificidad un neumotórax?", "Deslizamiento pleural, pulso pulmonar o líneas B lo descartan (~100 % VPN); el 'punto pulmonar' (transición entre pulmón colapsado y aireado) lo confirma con 100 % de especificidad."),
                card("¿Qué es el 'signo de la columna' (spine sign) en la evaluación sonográfica del tórax?", "Visualización de los cuerpos vertebrales torácicos por encima del diafragma debido a la transmisión acústica a través de líquido pleural (derrame pleural o consolidación densa)."),
                card("Según criterios ASE en ventilación espontánea, ¿qué combinación de VCI sugiere PAD baja (~3 mmHg) vs PAD elevada (~15 mmHg)?", "PAD baja: VCI <=2.1 cm con colapso inspiratorio >50 %. PAD elevada: VCI >2.1 cm con colapso inspiratorio <50 %."),
                card("¿Por qué la colapsabilidad de la VCI NO sirve de la misma forma en pacientes bajo ventilación mecánica controlada?", "Porque la ventilación con presión positiva aumenta la presión intratorácica en inspiración y DILATA la VCI durante la inspiración en lugar de colapsarla."),
                card("¿Qué tres vasos analiza el protocolo VExUS cuando la VCI mide >2.0 cm para cuantificar congestión venosa sistémica?", "Venas hepáticas, vena porta (pulsatilidad >=30–50 %) y venas intrarrenales mediante Doppler pulsado."),
                card("En la ventana paraesternal eje largo (PLAX), ¿cómo distingues un derrame pericárdico de un derrame pleural izquierdo?", "Usando la aorta torácica descendente como referencia: el derrame pericárdico discurre ANTERIOR a la aorta descendente, mientras que el pleural pasa POSTERIOR."),
                card("¿Qué mide el parámetro EPSS en PLAX modo M y qué valor sugiere disfunción sistólica del ventrículo izquierdo?", "Mide la distancia mínima entre el punto E de la valva anterior mitral y el septum interventricular; un EPSS >10 mm correlaciona estrechamente con FEVI <40–50 %."),
                card("¿Cuáles son los dos signos ecocardiográficos más característicos de fisiología de taponamiento cardiaco en FoCUS?", "Colapso sistólico de la aurícula derecha (temprano/sensible) y colapso diastólico de la pared libre del ventrículo derecho (muy específico), con VCI pletórica fija."),
                card("¿Cuál es la ventana más sensible del protocolo FAST para detectar líquido libre intraperitoneal en decúbito supino?", "El cuadrante superior derecho: receso hepatorrenal (espacio de Morison) y la punta hepática inferior."),
                card("¿Qué evalúa el protocolo RUSH ('Pump, Tank, Pipes') y cuál es el perfil típico del choque cardiogénico?", "Bomba (FoCUS), Tanque (VCI, pulmón, FAST) y Tuberías (aorta, venas femorales/poplíteas). En choque cardiogénico: VI hipocinético (EPSS >10 mm) + VCI pletórica fija + líneas B bilaterales difusas."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 70 años con disnea aguda presenta en el POCUS torácico anterior derecho ausencia de deslizamiento pleural, signo del código de barras en modo M y, al deslizar la sonda lateralmente hacia la línea axilar media, se visualiza el límite donde reaparece el deslizamiento con cada inspiración ('punto pulmonar'). ¿Qué interpretación es correcta?",
                    [
                        "Confirma edema agudo pulmonar cardiogénico bilateral",
                        "Confirma neumotórax derecho con especificidad del 100 %",
                        "Descarta neumotórax porque el signo del código de barras es normal",
                        "Confirma derrame pleural masivo por signo de la columna",
                    ],
                    1,
                    "El punto pulmonar (transición dinámica donde el pulmón colapsado contacta la pleura parietal) tiene una especificidad del 100 % para confirmar neumotórax.",
                ),
                preg(
                    "Una paciente de 66 años con antecedente de EPOC e insuficiencia cardiaca acude con ortopnea súbita. En POCUS pulmonar tiene líneas A bilaterales con deslizamiento pleural conservado en los 8 cuadrantes y sin derrame pleural. ¿Qué diagnóstico se vuelve altamente improbable gracias a este hallazgo?",
                    [
                        "Exacerbación aguda de EPOC",
                        "Asma bronquial descompensada",
                        "Edema agudo pulmonar cardiogénico (que típicamente muestra líneas B bilaterales difusas)",
                        "Tromboembolia pulmonar sin infarto",
                    ],
                    2,
                    "El edema agudo pulmonar produce síndrome intersticial difuso con líneas B bilaterales; un pulmón completamente seco con líneas A bilaterales prácticamente descarta edema pulmonar cardiogénico y orienta a EPOC/asma o TEP.",
                ),
                preg(
                    "Durante la evaluación en ventana paraesternal eje largo (PLAX) de un paciente con fiebre y disnea observas líquido anecoico detrás de la pared posterior del ventrículo izquierdo que se extiende POSTERIOR a la aorta torácica descendente, sin colapso de cavidades derechas. ¿Qué corresponde este hallazgo?",
                    [
                        "Derrame pleural izquierdo",
                        "Taponamiento cardiaco masivo que exige pericardiocentesis inmediata",
                        "Aneurisma disecante de raíz aórtica",
                        "Trombo mural en aurícula izquierda",
                    ],
                    0,
                    "El líquido que se sitúa POSTERIOR a la aorta torácica descendente en PLAX corresponde a derrame pleural izquierdo; el derrame pericárdico siempre discurre ANTERIOR a la aorta descendente.",
                ),
                preg(
                    "En un paciente con choque séptico bajo ventilación mecánica invasiva controlada con PEEP de 10 cmH2O, ¿cuál es el enfoque correcto al interpretar la vena cava inferior (VCI) por POCUS?",
                    [
                        "Aplicar sin cambios el colapso inspiratorio >50 % de los criterios ASE porque la presión positiva no afecta la VCI",
                        "Reconocer que la presión positiva invierte el ciclo (la VCI se distiende en inspiración) y evitar basar la administración de fluidos en la VCI aislada, integrando pruebas dinámicas y vigilancia pulmonar de líneas B",
                        "Usar sonda lineal de 12 MHz para medir la VCI",
                        "Administrar 3 litros de solución salina si la VCI mide >2.4 cm y hay líneas B bilaterales",
                    ],
                    1,
                    "Bajo ventilación mecánica con presión positiva la VCI se dilata en inspiración y los criterios de colapso de ventilación espontánea no aplican; la reanimación debe guiarse por pruebas dinámicas y monitoreo pulmonar.",
                ),
                preg(
                    "Un paciente de 62 años con insuficiencia cardiaca descompensada presenta elevación de creatinina de 1.2 a 2.3 mg/dL. El POCUS muestra VCI de 2.5 cm sin colapso, pulsatilidad de la vena porta de 65 % y flujo venoso intrarrenal monofásico diastólico (VExUS grado 3). ¿Qué mecanismo explica la lesión renal y qué intervención orienta?",
                    [
                        "Hipovolemia prerrenal severa; administrar bolos repetidos de cristaloides IV",
                        "Congestión venosa sistémica severa (síndrome cardiorrenal congestivo); intensificar descongestión con diuréticos de asa y evitar cargas de volumen",
                        "Obstrucción ureteral bilateral; colocar sonda Foley de inmediato sin revisar vejiga",
                        "Glomerulonefritis rápidamente progresiva; iniciar ciclofosfamida",
                    ],
                    1,
                    "Un puntaje VExUS severo (VCI dilatada + alta pulsatilidad portal + flujo renal monofásico) demuestra congestión venosa grave causante de nefropatía congestiva, respondiendo a descongestión diurética y no a líquidos.",
                ),
                preg(
                    "En un varón de 59 años con taquipnea e hipotensión brusca tras cirugía de rodilla, el FoCUS muestra relación basal VD:VI de 1.3 en apical 4 cámaras, aplanamiento septal en 'signo de la D' en eje corto, VCI pletórica fija de 2.4 cm y vena poplítea derecha no compresible. ¿Qué fenotipo del protocolo RUSH integra?",
                    [
                        "Choque hipovolémico hemorrágico",
                        "Choque cardiogénico por infarto anterior extenso del VI",
                        "Choque obstructivo por tromboembolia pulmonar de alto riesgo con sobrecarga aguda del VD y TVP proximal",
                        "Choque distributivo anafiláctico",
                    ],
                    2,
                    "Sobrecarga aguda del VD (VD:VI >=1, signo de la D), VCI pletórica y TVP proximal en un paciente en choque integran el perfil clásico de choque obstructivo por TEP masivo.",
                ),
                preg(
                    "Al realizar un POCUS renal y vesical en un varón de 76 años con anuria de 14 horas y creatinina de 4.1 mg/dL, encuentras vejiga distendida con volumen estimado de 840 mL e hidronefrosis bilateral moderada confirmada sin flujo Doppler interno. ¿Cuál es la conducta inmediata?",
                    [
                        "Indicar hemodiálisis urgente antes de intentar drenaje urinario",
                        "Administrar furosemida 120 mg IV en bolo para forzar diuresis",
                        "Colocar sonda uretral (descompresión vesical) para resolver la lesión renal aguda posrenal obstructiva y vigilar poliuria posobstructiva",
                        "Solicitar biopsia renal percutánea de urgencia",
                    ],
                    2,
                    "El POCUS confirmó LRA posrenal por obstrucción infravesical; la descompresión vesical inmediata resuelve la causa y obliga a vigilar electrolitos y diuresis posobstructiva.",
                ),
                preg(
                    "Un varón de 71 años fumador crónico acude a urgencias por dolor lumbar súbito, diaforesis y PA de 78/46 mmHg. Al aplicar el protocolo RUSH observas corazón hiperdinámico, VCI colapsada, líquido libre en el receso de Morison y una aorta abdominal transversa de 6.8 cm de diámetro externo con trombo mural. ¿Qué diagnóstico inmediato estableces?",
                    [
                        "Aneurisma de aorta abdominal roto con choque hemorrágico, requiriendo activación emergente de cirugía vascular/endovascular y reanimación hemostática controlada",
                        "Cólico renoureteral simple; egresar con analgésicos orales",
                        "Choque cardiogénico puro; iniciar dobutamina y furosemida",
                        "Pancreatitis aguda leve; solicitar amilasa y observar 24 horas",
                    ],
                    0,
                    "En un paciente hipotenso con dolor lumbar, el hallazgo POCUS de AAA >=5.5–6.8 cm más choque hipovolémico/FAST positivo es ruptura de AAA hasta demostrar lo contrario y constituye emergencia quirúrgica absoluta.",
                ),
            ],
            "caso": {
                "titulo": "Protocolo RUSH en guardia R2: resolviendo un choque indiferenciado en cuatro minutos",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te llaman a piso de Medicina Interna por una mujer de 65 años hospitalizada hace 5 días por celulitis en pierna izquierda, quien bruscamente presenta disnea severa, ansiedad, PA de 78/48 mmHg, FC de 128 lpm, FR de 30 rpm y SpO2 de 87 % con mascarilla reservorio. La auscultación pulmonar es prácticamente limpia y el ECG muestra taquicardia sinusal con patrón S1Q3T3 inespecífico. Llevas el equipo de ultrasonido portátil a la cabecera. ¿Con qué protocolo estructurado y combinación de transductores abordas este choque indiferenciado?",
                        "opciones": [
                            {
                                "t": "Aplicar protocolo RUSH (Bomba-Tanque-Tuberías): sonda sectorial para FoCUS, pulmón y VCI; sonda convexa para eFAST/aorta; y sonda lineal para descartar neumotórax y realizar compresión venosa femoral/poplítea",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente sistematización: el protocolo RUSH integra los tres compartimentos en <5 minutos con la sonda óptima para cada profundidad.",
                            },
                            {
                                "t": "Administrar 2 litros de solución salina en bolo rápido sin usar el ultrasonido y esperar 3 horas al ecocardiograma formal del turno matutino",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Peligroso: en un posible choque obstructivo por TEP masivo o cardiogénico, sobrecargar con 2 litros de volumen puede distender aún más el VD, desplazar el septum y provocar paro cardiaco.",
                            },
                            {
                                "t": "Utilizar únicamente la sonda lineal de 12 MHz para explorar el corazón, la VCI y el espacio de Morison porque tiene mejor resolución",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error técnico de física acústica: la sonda lineal de alta frecuencia no penetra hasta el corazón ni estructuras abdominales profundas.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Ejecutas el protocolo RUSH en 3 minutos: 1) BOMBA (FoCUS): VI pequeño hiperdinámico sin derrame pericárdico, pero VD marcadamente dilatado (relación VD:VI de 1.4 en A4C), signo de la D septal en PSAX e hipocinesia de la pared libre del VD con ápex conservado (McConnell); 2) TANQUE: pulmones con líneas A bilaterales y deslizamiento pleural conservado (descarta neumotórax y edema pulmonar), VCI de 2.4 cm fija sin colapso y FAST negativo; 3) TUBERÍAS: aorta normal y vena femoral común izquierda no compresible con trombo intraluminal. ¿Qué diagnóstico integras y qué manejo inmediato inicias?",
                        "opciones": [
                            {
                                "t": "Choque obstructivo por tromboembolia pulmonar de alto riesgo (masiva) confirmada indirectamente por sobrecarga aguda del VD y TVP proximal; iniciar anticoagulación, soporte vasopresor (norepinefrina) evitando sobrecarga de volumen y activar terapia de reperfusión (trombólisis sistémica o trombectomía si hay contraindicación)",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Decisión magistral guiada por POCUS: conforme a guías ESC de TEP, en un paciente inestable no trasladable a angio-TC, la disfunción aguda del VD + TVP proximal en POCUS justifica reperfusión urgente.",
                            },
                            {
                                "t": "Choque séptico por celulitis refractaria; pasar 30 mL/kg de cristaloides rápidos sin anticoagular hasta conseguir angio-TC mañana",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error grave: ignoraste la sobrecarga severa del VD, la VCI pletórica fija y la TVP femoral; dar 30 mL/kg de fluidos agravará la falla derecha y el choque obstructivo.",
                            },
                            {
                                "t": "Choque cardiogénico izquierdo; administrar bolo de furosemida 80 mg IV y suspender anticoagulación",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: el VI es hiperdinámico y los pulmones están secos (líneas A); el problema es obstrucción arterial pulmonar aguda por TEP masivo.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Tras iniciar norepinefrina y administrar alteplasa sistémica (sin contraindicaciones hemorrágicas), la presión arterial sube a 112/70 mmHg y la SpO2 mejora a 94 % en la siguiente hora. Durante la reevaluación POCUS al día siguiente notas mejoría de la relación VD:VI y aparición de 2 líneas B aisladas en base derecha; además se requiere colocar un catéter venoso central yugular interno para continuar manejo en UCI. ¿Cómo optimizas la seguridad con POCUS?",
                        "opciones": [
                            {
                                "t": "Realizar la punción de vena yugular interna con guía ecográfica dinámica en tiempo real (sonda lineal con funda estéril, corroborando compresibilidad venosa frente a arteria carótida) y confirmar posteriormente deslizamiento pleural bilateral para descartar neumotórax iatrogénico",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Práctica segura de estándar internacional: la guía ecográfica en tiempo real reduce punciones arteriales y neumotórax, y el control pleural inmediato verifica ausencia de complicaciones.",
                            },
                            {
                                "t": "Colocar el catéter yugular a ciegas por referencias anatómicas ya que el POCUS solo sirve para diagnóstico y no para procedimientos",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Contraindicado en medicina moderna, especialmente en una paciente recién trombolizada donde una punción carotídea accidental sería catastrófica.",
                            },
                            {
                                "t": "Realizar la punción sin funda estéril ni gel estéril para ahorrar tiempo",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incumple normas de control de infecciones asociadas a catéter venoso central (barrera estéril máxima y funda estéril obligatoria).",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia. El protocolo RUSH permitió diagnosticar una TEP de alto riesgo en minutos, guiar la reperfusión sin sobrecargar el ventrículo derecho y proteger la colocación del acceso venoso central.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 5: Metodología de la investigación y protocolo de tesis
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b7-metodologia-investigacion",
            "numero": 5,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Metodología de la investigación y protocolo de tesis",
            "subtitulo": "Formulación de pregunta PICO/FINER, diseño de estudios observacionales y ensayos clínicos, sesgos, bioestadística intermedia, regresión, supervivencia y bioética del protocolo",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Formulación PICO/FINER, arquitectura de diseños epidemiológicos, control de sesgos, bioestadística intermedia, regresión multivariable y bioética del protocolo de tesis",
            "preguntaInicial": "Como residente R2 de Medicina Interna deseas estructurar tu protocolo de tesis para evaluar si el puntaje VExUS elevado al ingreso predice lesión renal aguda persistente a 7 días en pacientes con insuficiencia cardiaca descompensada: ¿cómo redactas la pregunta PICO/PECO, qué diseño y modelo de regresión multivariable eliges, cómo calculas el tamaño de muestra y qué clasificación de riesgo ético le corresponde en México?",
            "resumen": {
                "intro": "En el segundo año de Medicina Interna el residente transita de lector pasivo de guías a clínico científico capaz de auditar la literatura y diseñar un protocolo de tesis publicable. Una pregunta mal planteada, una prueba estadística incompatible con la distribución o un sesgo de confusión no controlado invalidan meses de recolección. En esta lección final del bloque siete integrarás PICO/FINER, diseños observacionales y ensayos clínicos, control de sesgos, bioestadística intermedia, regresión multivariable y bioética regulatoria.",
                "secciones": [
                    {
                        "titulo": "1. Formulación de pregunta PICO/PECO, criterios FINER y operacionalización",
                        "rotulos": [
                            "Anatomía de la pregunta PICO, PECO y tiempo (T)",
                            "Filtro de viabilidad y valor científico (FINER)",
                            "Alineación de objetivos e hipótesis estadísticas",
                            "Operacionalización y escalas de medición de variables",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-metodologia-pico",
                            "Mapa completo de metodología de la investigación: PICO/FINER, diseños epidemiológicos, pruebas estadísticas, regresión y marco ético.",
                        ),
                        "puntos": [
                            "Todo protocolo parte de una pregunta acotada mediante el marco PICO: Población (P), Intervención (I) —o Exposición (E) en diseños observacionales PECO—, Comparador (C) y Outcome/Desenlace medible (O), añadiendo horizonte de Tiempo (T); en exactitud diagnóstica se emplea PIRD. Una pregunta vaga impide definir criterios de selección, tamaño de muestra y plan estadístico.",
                            "Filtra tu pregunta con los criterios FINER antes de iniciar: Factible (pacientes disponibles en sede, tiempo de residencia, recursos y tutoría), Interesante, Novedosa (confirma, refuta o extiende evidencia local), Ética (aprobable por comités sin daño injustificado) y Relevante para la práctica clínica o políticas de salud.",
                            "El objetivo general debe alinearse exactamente con el título y la pregunta PICO, desglosándose en objetivos específicos con verbos operativos medibles. En estudios analíticos formula hipótesis explícitas: hipótesis nula (H0, ausencia de diferencia/asociación) e hipótesis alterna (H1, existencia de efecto), empleando pruebas de dos colas por estándar para detectar tanto beneficio como daño.",
                            "Operacionaliza cada variable indicando su función (independiente, dependiente o confusora) y escala de medición: cualitativa nominal (dicotómica o politómica), ordinal (KDIGO, NYHA), cuantitativa discreta o continua (creatinina, FEVI), precisando definición conceptual, definición operativa y unidad de medida.",
                        ],
                    },
                    {
                        "titulo": "2. Arquitectura de diseños: transversales, casos-controles, cohortes y ECA",
                        "rotulos": [
                            "Estudios transversales y ambigüedad temporal",
                            "Casos y controles: eficiencia y razón de momios (OR)",
                            "Estudios de cohorte: temporalidad, incidencia y RR/HR",
                            "Ensayo clínico aleatorizado: cegamiento e intención de tratar",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-geriatria-investigacion",
                            "Jerarquía y dirección temporal de los diseños epidemiológicos (transversal, casos y controles, cohorte y ECA) y medidas de asociación.",
                        ),
                        "puntos": [
                            "Los estudios transversales (encuestas o estudios de prevalencia) evalúan exposición y desenlace simultáneamente en un solo punto del tiempo. Son rápidos, económicos y útiles para describir carga de enfermedad y generar hipótesis; sin embargo, no permiten establecer secuencia temporal (ambigüedad temporal o causalidad inversa) y sufren sesgo de prevalencia-duración de Neyman al sobrerrepresentar enfermedades crónicas de larga sobrevida frente a padecimientos agudos rápidamente letales.",
                            "Los estudios de casos y controles parten del DESENLACE (seleccionan casos con la enfermedad y controles comparables sin ella procedentes de la misma población base) y miran retrospectivamente hacia exposiciones previas. Son ideales para enfermedades poco frecuentes, periodos de latencia largos y tesis de residencia, pero no miden incidencia ni riesgo relativo directo: su medida es la razón de momios (Odds Ratio, OR, que aproxima al RR solo si la prevalencia es <10 %) y son vulnerables al sesgo de recuerdo y selección de controles.",
                            "Los estudios de cohorte (prospectivos o retrospectivos/históricos) parten de la EXPOSICIÓN en sujetos inicialmente libres del desenlace y los siguen longitudinalmente en el tiempo. Establecen temporalidad clara, permiten calcular incidencia acumulada, tasa de incidencia, Riesgo Relativo (RR) y Hazard Ratio (HR), y evalúan múltiples desenlaces de una exposición; sus desventajas principales son el costo y tiempo en cohortes prospectivas y el sesgo de desgaste por pérdidas diferenciales durante el seguimiento.",
                            "El ensayo clínico aleatorizado (ECA) constituye el estándar de oro para causalidad terapéutica porque la asignación aleatoria equilibra confusores conocidos y desconocidos entre grupos. Su validez interna exige ocultamiento de la secuencia de asignación (allocation concealment, distinto del cegamiento), enmascaramiento y análisis por intención de tratar (ITT: analizar a cada participante en su grupo originalmente aleatorizado para preservar la comparabilidad y evitar sesgo de desgaste; el análisis por protocolo se complementa en ensayos de no inferioridad).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un estudio sigue durante 2 años a 400 pacientes con insuficiencia cardiaca (200 con VExUS elevado al ingreso y 200 con VExUS normal) para comparar la incidencia de rehospitalización por congestión. ¿Qué diseño epidemiológico es y qué medidas de asociación primarias permite calcular?",
                            "respuesta": "Es un estudio de cohorte prospectiva (parte de la exposición —VExUS elevado vs normal— y sigue en el tiempo hacia el desenlace). Permite calcular incidencia acumulada, Riesgo Relativo (RR) y, si se modela el tiempo hasta la rehospitalización, Hazard Ratio (HR).",
                        },
                    },
                    {
                        "titulo": "3. Sesgos, confusión frente a interacción y guías de reporte (CONSORT / STROBE)",
                        "rotulos": [
                            "Error aleatorio vs error sistemático (sesgos principales)",
                            "Confusión vs modificación de efecto (interacción)",
                            "Validez interna frente a validez externa clínica",
                            "Estándares internacionales EQUATOR (CONSORT, STROBE, PRISMA)",
                        ],
                        "puntos": [
                            "El error aleatorio se reduce aumentando el tamaño de muestra, pero el error sistemático (sesgo) distorsiona direccionalmente los resultados y solo se previene con buen diseño. Destacan el sesgo de selección (Berkson, pérdidas diferenciales, tiempo inmortal) y el sesgo de información (recuerdo, entrevistador, mala clasificación, efecto Hawthorne).",
                            "Una variable confusora está asociada a la exposición, es factor de riesgo independiente del desenlace y NO está en la vía causal; se controla mediante aleatorización, restricción, pareamiento, estratificación o regresión multivariable. La modificación de efecto (interacción) es un fenómeno biológico real donde el efecto varía por subgrupos y se reporta por estratos sin eliminarlo.",
                            "La lectura crítica separa validez interna (rigor libre de sesgos y confusión dentro del estudio) de validez externa o generalizabilidad (aplicabilidad a los pacientes de tu sede según criterios de selección y entorno clínico). Sin validez interna, la validez externa carece de sustento.",
                            "Las guías de la red EQUATOR estandarizan protocolos y manuscritos: CONSORT para ECA (con diagrama de flujo obligatorio), STROBE para estudios observacionales, PRISMA para revisiones sistemáticas y metaanálisis, STARD para exactitud diagnóstica y CARE para reportes de caso.",
                        ],
                    },
                    {
                        "titulo": "4. Bioestadística intermedia: normalidad, pruebas bivariadas, poder y muestra",
                        "rotulos": [
                            "Resumen descriptivo según evaluación de normalidad",
                            "Errores tipo I y II, poder estadístico e IC 95 %",
                            "Árbol de selección de pruebas de hipótesis bivariadas",
                            "Componentes esenciales del cálculo de tamaño de muestra",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b7-svg-metodologia-pico",
                            "Árbol de decisión de pruebas estadísticas paramétricas y no paramétricas, interpretación de intervalos de confianza y cálculo de tamaño de muestra.",
                        ),
                        "puntos": [
                            "Evalúa siempre la distribución de las variables cuantitativas mediante inspección gráfica (histograma, diagrama de caja, Q-Q plot) y pruebas de normalidad (Shapiro-Wilk para muestras pequeñas/moderadas o Kolmogorov-Smirnov para muestras grandes). Resume datos normales con media y desviación estándar (DE), datos asimétricos o no paramétricos (estancia hospitalaria, BNP, procalcitonina) u ordinales con mediana y rango intercuartílico (RIC, percentiles 25–75), y variables categóricas con frecuencias absolutas y porcentajes.",
                            "En el contraste de hipótesis, el error tipo I o alfa (α = 0.05) corresponde al falso positivo (rechazar H0 siendo verdadera) y el error tipo II o beta (β = 0.20) al falso negativo (no rechazar H0 cuando existe efecto real), fijando un poder estadístico (1 - β) mínimo de 80 %. El intervalo de confianza del 95 % (IC 95 %) supera al valor p aislado porque revela magnitud del efecto y precisión: si cruza el valor nulo (0 para diferencias de medias/riesgos; 1 para RR, OR o HR), no es estadísticamente significativo a α = 0.05.",
                            "Selección bivariada esencial: 2 grupos independientes cuantitativos -> t de Student (normal) vs U de Mann-Whitney (no paramétrica); 2 mediciones pareadas antes-después -> t pareada vs rangos con signo de Wilcoxon; >=3 grupos independientes -> ANOVA de una vía vs Kruskal-Wallis; categóricas independientes -> Chi-cuadrada de Pearson o prueba exacta de Fisher (si >20 % de casillas tienen frecuencia esperada <5); categóricas pareadas -> prueba de McNemar; correlación -> r de Pearson (lineal/normal) vs rho de Spearman (monotónica/ordinal).",
                            "El cálculo a priori del tamaño de muestra requiere cuatro insumos: nivel alfa (0.05), poder estadístico (>=80 %), magnitud de la diferencia mínima clínicamente relevante (delta) y variabilidad (DE) o proporción esperada en el grupo control tomada de la literatura, añadiendo 10–20 % extra por posibles pérdidas; un estudio subpotenciado es científicamente inútil y éticamente cuestionable.",
                        ],
                    },
                    {
                        "titulo": "5. Medidas de impacto clínico, regresión multivariable, supervivencia y curvas ROC",
                        "rotulos": [
                            "Riesgo relativo, reducción absoluta y NNT / NNH",
                            "Elección del modelo de regresión multivariable",
                            "Análisis de supervivencia: Kaplan-Meier, Log-Rank y Cox",
                            "Curvas ROC, área bajo la curva y puntos de corte",
                        ],
                        "puntos": [
                            "Distingue siempre medidas relativas de absolutas: si la mortalidad basal cae de 10 % a 8 %, el RR es 0.80 y la RRR es 20 %, pero la Reducción Absoluta de Riesgo (RAR) es 2 % (0.02) y el Número Necesario a Tratar es NNT = 1 / 0.02 = 50 pacientes (y NNH = 1 / incremento absoluto de daño).",
                            "Elige el modelo multivariable según el desenlace: regresión lineal múltiple para desenlace cuantitativo continuo (β), regresión logística binaria para desenlace dicotómico sí/no (OR ajustados) y regresión de Cox para tiempo-al-evento con censura (HR ajustados), procurando >=10 eventos por predictor para evitar sobreajuste.",
                            "El análisis de supervivencia incorpora observaciones censuradas sin excluirlas indebidamente: las curvas de Kaplan-Meier estiman probabilidad libre de evento en el tiempo, la prueba de Log-Rank compara curvas entre grupos y el modelo de Cox ajusta confusores verificando riesgos proporcionales.",
                            "En exactitud diagnóstica, sensibilidad, especificidad y LR+/LR- son independientes de la prevalencia, mientras que VPP y VPN cambian con ella. La curva ROC resume discriminación global mediante el AUC o estadístico C (0.50 azar, 0.70–0.79 aceptable, 0.80–0.89 excelente, >=0.90 sobresaliente) y el índice de Youden ubica el corte óptimo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un ensayo clínico aleatorizado en prevención secundaria reporta una incidencia de infarto de 12 % en el grupo placebo y de 9 % en el grupo tratado con el nuevo fármaco (p = 0.02). Calcula el RR, la RRR, la RAR y el NNT.",
                            "respuesta": "RR = 9 % / 12 % = 0.75; RRR = 1 - 0.75 = 25 %; RAR = 12 % - 9 % = 3 % (0.03); NNT = 1 / 0.03 = 33.3, que se redondea hacia arriba a 34 pacientes a tratar para prevenir un infarto.",
                        },
                    },
                    {
                        "titulo": "6. Estructura del protocolo de tesis, bioética y regulación en México",
                        "rotulos": [
                            "Secciones obligatorias del protocolo de tesis médica",
                            "Criterios de inclusión, exclusión y eliminación",
                            "Principios éticos (Helsinki, Belmont) y LGS Art. 17 en México",
                            "Integridad científica, privacidad de datos y autoría ICMJE",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-geriatria-investigacion",
                            "Ruta del protocolo de tesis de residencia: pregunta PICO, criterios de selección, clasificación ética del riesgo y aprobación por comités.",
                        ),
                        "puntos": [
                            "Un protocolo de tesis de Medicina Interna completo y listo para dictamen incluye: título informativo conciso (idealmente <=20 palabras, especificando población, exposición/intervención, desenlace y diseño), marco teórico actualizado que demuestre el vacío de conocimiento, planteamiento del problema y justificación (magnitud, trascendencia, vulnerabilidad y factibilidad), pregunta PICO, objetivos e hipótesis, apartado de material y métodos (diseño, sede, periodo, muestreo, tamaño de muestra, criterios de selección, cuadro de variables, plan estadístico detallado), consideraciones éticas, presupuesto/recursos, cronograma de Gantt y referencias en estilo Vancouver.",
                            "Un error sumamente frecuente en protocolos de residentes es redactar mal los criterios de selección. Los criterios de inclusión definen exactamente quién pertenece a la población diana; los criterios de exclusión NO son simplemente el opuesto lógico de los de inclusión, sino condiciones adicionales que, aun cumpliendo inclusión, sesgarían el estudio o pondrían en riesgo al participante (por ejemplo, embarazo o neoplasia terminal); y los criterios de eliminación aplican EXCLUSIVAMENTE a sujetos ya ingresados que posteriormente retiran su consentimiento, pierden seguimiento crítico o presentan expediente incompleto indispensable para el análisis.",
                            "La investigación clínica se rige internacionalmente por la Declaración de Helsinki (la salud y derechos del participante prevalecen sobre el interés científico y los ensayos deben registrarse públicamente) y el Informe Belmont (autonomía expresada en consentimiento informado, beneficencia/no maleficencia y justicia). En México, el Reglamento de la Ley General de Salud en Materia de Investigación para la Salud (artículo 17) y la NOM-012-SSA3-2012 clasifican todo protocolo en: investigación sin riesgo (estudios retrospectivos de expedientes o cuestionarios anónimos sin intervención), riesgo mínimo (toma de sangre periférica, somatometría, POCUS no invasivo) o riesgo mayor que el mínimo (ensayos clínicos con fármacos o procedimientos invasivos), exigiendo SIEMPRE dictamen aprobatorio vigente de los Comités de Investigación y de Ética en Investigación ANTES de capturar el primer dato.",
                            "La integridad científica prohíbe tajantemente la fabricación de datos, la falsificación de resultados y el plagio. La base de datos de tu tesis debe mantenerse estrictamente disociada mediante folios numéricos anónimos (jamás almacenar nombres completos, números de seguridad social ni claves oficiales de identificación personal en hojas de cálculo compartidas), documentar cada decisión analítica en un cuaderno reproducible y respetar los cuatro criterios de autoría del ICMJE (contribución sustancial al diseño/datos, redacción/revisión crítica, aprobación final y responsabilidad integral sobre la exactitud del trabajo).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de selección de pruebas estadísticas y modelos multivariables",
                    "columnas": ["Escenario analítico", "Distribución normal (paramétrica)", "No normal u ordinal (no paramétrica)", "Variable categórica / tiempo"],
                    "filas": [
                        ["Resumen descriptivo", "Media ± desviación estándar (DE)", "Mediana y rango intercuartílico (RIC)", "Frecuencia absoluta (n) y porcentaje (%)"],
                        ["2 grupos independientes", "t de Student independiente", "U de Mann-Whitney", "Chi-cuadrada o exacta de Fisher (esperados <5)"],
                        ["2 mediciones pareadas", "t de Student pareada", "Rangos con signo de Wilcoxon", "Prueba de McNemar"],
                        [">=3 grupos independientes", "ANOVA de una vía", "Prueba de Kruskal-Wallis", "Chi-cuadrada (tabla r × c)"],
                        ["Modelo multivariable", "Regresión lineal múltiple (β)", "Transformación / regresión cuantílica", "Logística (dicotómica, ORa) / Cox (tiempo, HRa)"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar la recolección de datos o revisión de expedientes para tu tesis sin contar primero con el dictamen aprobatorio de los Comités de Investigación y de Ética en Investigación.",
                    "Aplicar t de Student y reportar media ± DE en variables fuertemente asimétricas (como días de estancia hospitalaria, dímero D o BNP) sin verificar normalidad.",
                    "Aumentar el tamaño de muestra intentando 'corregir' un sesgo de selección o de confusión: un mayor tamaño muestral solo hace más preciso un resultado igualmente sesgado.",
                    "Incluir identificadores directos de pacientes (nombre completo o claves oficiales personales) en la base de datos de Excel/SPSS de tu protocolo de tesis.",
                ],
                "perlas": [
                    "Si el intervalo de confianza del 95 % cruza el valor nulo (0 en diferencia de medias/riesgos; 1 en RR, OR o HR), el hallazgo NO es estadísticamente significativo al nivel alfa de 0.05.",
                    "El análisis por intención de tratar (ITT) en un ECA preserva el equilibrio logrado por la aleatorización y evita inflar artificialmente el beneficio del fármaco.",
                    "Una variable confusora se controla en el diseño o en la regresión multivariable; una modificación de efecto (interacción) es un hallazgo biológico real que se reporta por estratos.",
                    "El Odds Ratio (OR) de un estudio de casos y controles aproxima adecuadamente al Riesgo Relativo (RR) únicamente cuando la prevalencia del desenlace es baja (<10 %).",
                    "El NNT (= 1 / RAR) redondeado hacia arriba traduce cualquier ensayo clínico en un dato directo y comprensible para tomar decisiones compartidas con tu paciente.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque siete de Medicina Interna R2 con la herramienta que convertirá tus preguntas de guardia en ciencia rigurosa y una tesis impecable: metodología de la investigación y bioestadística intermedia. Dominaremos PICO y FINER, la arquitectura de diseños epidemiológicos, el control de sesgos, las pruebas estadísticas y la bioética normativa en México.",
                "puentes": [
                    "Empecemos transformando una inquietud clínica en una pregunta PICO precisa, filtrada por criterios FINER y con variables operacionalizadas sin ambigüedad.",
                    "Comparemos ahora los cuatro grandes diseños de investigación desde el transversal hasta el ensayo clínico aleatorizado con análisis por intención de tratar.",
                    "Analicemos la diferencia crítica entre sesgos, confusión y modificación de efecto, junto con las guías internacionales CONSORT y STROBE.",
                    "Entremos a la bioestadística intermedia: evaluación de normalidad, poder estadístico, intervalos de confianza y el árbol de pruebas bivariadas.",
                    "Pasemos a las medidas de impacto clínico como el NNT, la elección del modelo de regresión multivariable, el análisis de supervivencia y las curvas ROC.",
                    "Cerremos estructurando el protocolo de tesis de residencia conforme a Helsinki, el Informe Belmont y la clasificación de riesgo del artículo 17 en México.",
                ],
                "cierre": "Investigar con rigor no exige fórmulas crípticas, sino coherencia absoluta entre tu pregunta PICO, tu diseño, tus pruebas estadísticas y la protección ética de cada paciente. Consolidemos estos conceptos en el caso metodológico final.",
            },
            "guias": [
                {"nombre": "Schulz KF et al. — CONSORT 2010 Statement: Updated Guidelines for Reporting Parallel Group Randomised Trials (BMJ)", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/20332509/"},
                {"nombre": "von Elm E et al. — Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) Statement (Lancet)", "anio": 2007, "url": "https://pubmed.ncbi.nlm.nih.gov/18064739/"},
                {"nombre": "World Medical Association — Declaration of Helsinki: Ethical Principles for Medical Research Involving Human Participants (JAMA 2024 Update)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/39425955/"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-012-SSA3-2012, Criterios para la ejecución de proyectos de investigación para la salud en seres humanos", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5284148&fecha=04/01/2013"},
            ],
            "tarjetas": [
                card("¿Qué significan las siglas PICO y FINER al formular una pregunta de investigación clínica?", "PICO: Población, Intervención (o Exposición), Comparador, Outcome/Desenlace; FINER: Factible, Interesante, Novedosa, Ética y Relevante."),
                card("¿Por qué los estudios transversales no pueden demostrar causalidad entre exposición y desenlace?", "Porque miden exposición y desenlace simultáneamente en un solo punto del tiempo, generando ambigüedad temporal (no se sabe cuál precedió al otro)."),
                card("¿Qué medida de asociación principal arroja un estudio de casos y controles y cuándo aproxima bien al Riesgo Relativo (RR)?", "La razón de momios (Odds Ratio, OR); aproxima adecuadamente al RR únicamente cuando el evento estudiado es poco frecuente (prevalencia <10 %, 'supuesto de enfermedad rara')."),
                card("¿Qué es el análisis por intención de tratar (ITT) en un ensayo clínico aleatorizado y por qué es indispensable?", "Analizar a todos los participantes en el grupo al que fueron asignados aleatoriamente, sin importar adherencia o cruces; preserva la aleatorización y evita sesgo de desgaste."),
                card("¿Cuáles son las tres condiciones que definen a una variable confusora en epidemiología?", "1) Está asociada a la exposición; 2) Es factor de riesgo independiente del desenlace; y 3) NO está en la cadena causal intermedia entre exposición y desenlace."),
                card("¿Qué diferencia al manejo de la confusión frente a la modificación de efecto (interacción)?", "La confusión es un sesgo indeseado que se controla/ajusta (aleatorización, regresión); la modificación de efecto es un hallazgo biológico real que se reporta por estratos."),
                card("¿Qué guías de la red EQUATOR se utilizan para reportar ECA, estudios observacionales y revisiones sistemáticas?", "CONSORT para ensayos clínicos aleatorizados, STROBE para estudios observacionales (cohorte, casos-controles, transversales) y PRISMA para revisiones sistemáticas/metaanálisis."),
                card("¿Qué define el error tipo I (α), el error tipo II (β) y el poder estadístico (1 - β)?", "Error tipo I (α): falso positivo (rechazar H0 verdadera, usual 0.05); error tipo II (β): falso negativo (no rechazar H0 falsa, usual 0.20); poder (1 - β): probabilidad de detectar un efecto real (>=80 %)."),
                card("¿Qué prueba estadística bivariada eliges para comparar dos grupos independientes con una variable cuantitativa NO normal (ej. estancia hospitalaria)?", "Prueba U de Mann-Whitney, resumiendo los datos con mediana y rango intercuartílico (RIC)."),
                card("¿Cómo se elige entre regresión lineal múltiple, regresión logística binaria y regresión de Cox?", "Lineal múltiple: desenlace cuantitativo continuo (β); logística binaria: desenlace dicotómico sí/no (ORa); Cox: desenlace tiempo-al-evento con censura (HRa)."),
                card("¿Cómo se calculan la Reducción Absoluta de Riesgo (RAR) y el Número Necesario a Tratar (NNT)?", "RAR = incidencia en control (I0) - incidencia en intervención (Ie); NNT = 1 / RAR (expresado en proporción, redondeado siempre al entero superior)."),
                card("¿En qué tres categorías clasifica el riesgo de investigación el artículo 17 del Reglamento de la LGS en México?", "Investigación sin riesgo (expedientes/encuestas anónimas sin intervención), investigación con riesgo mínimo (punción venosa, POCUS, antropometría) e investigación con riesgo mayor que el mínimo (ensayos clínicos/procedimientos invasivos)."),
            ],
            "preguntas": [
                preg(
                    "Un residente de Medicina Interna diseña un estudio donde identifica 60 pacientes con neumonía por Pneumocystis jirovecii y 120 pacientes hospitalizados comparables sin la infección, revisando retrospectivamente qué factores de riesgo farmacológicos tuvieron los 6 meses previos. ¿Qué diseño y medida de asociación corresponden?",
                    [
                        "Cohorte prospectiva; Riesgo Relativo (RR)",
                        "Estudio de casos y controles; Razón de momios (Odds Ratio, OR)",
                        "Ensayo clínico aleatorizado; Hazard Ratio (HR)",
                        "Estudio transversal descriptivo; tasa de incidencia acumulada",
                    ],
                    1,
                    "Partir del desenlace (casos con enfermedad vs controles sin ella) e indagar retrospectivamente exposiciones define un estudio de casos y controles, cuya medida de asociación es el OR.",
                ),
                preg(
                    "En un ensayo clínico aleatorizado de un nuevo anticoagulante, 15 % de los pacientes del grupo intervención abandonan el fármaco por efectos adversos y presentan más eventos trombóticos. Si los autores los excluyen del análisis final para evaluar solo a quienes completaron el medicamento, ¿qué principio violaron y qué sesgo introducen?",
                    [
                        "Violaron el análisis por intención de tratar (ITT), rompiendo la aleatorización e introduciendo sesgo de desgaste que sobreestima artificialmente la eficacia",
                        "Aplicaron correctamente el ocultamiento de la asignación",
                        "Eliminaron exitosamente el sesgo de recuerdo",
                        "Aumentaron la validez externa del estudio sin afectar la validez interna",
                    ],
                    0,
                    "Excluir a quienes abandonan el tratamiento rompe el equilibrio de la aleatorización (análisis por protocolo en lugar de ITT) y suele sesgar los resultados a favor de la intervención.",
                ),
                preg(
                    "En un estudio observacional que evalúa si el consumo de café se asocia a cáncer de pulmón, se observa una asociación positiva en el análisis crudo que desaparece por completo al ajustar por tabaquismo. ¿Qué papel desempeñó el tabaquismo en este análisis?",
                    [
                        "Modificador de efecto positivo que debe reportarse sin ajuste",
                        "Variable confusora (asociada a beber café, causa independiente de cáncer pulmonar y fuera de la vía causal café -> cáncer)",
                        "Sesgo de tiempo inmortal",
                        "Error aleatorio por falta de poder estadístico",
                    ],
                    1,
                    "El tabaquismo cumple los tres criterios clásicos de variable confusora; al ajustarlo mediante estratificación o regresión multivariable desaparece la asociación espuria.",
                ),
                preg(
                    "Un estudio compara los niveles séricos de procalcitonina (variable cuantitativa con distribución marcadamente asimétrica a la derecha, prueba de Shapiro-Wilk p <0.001) entre pacientes con sepsis que sobrevivieron (n = 85) y los que fallecieron (n = 30). ¿Cómo deben describirse los datos y qué prueba bivariada corresponde?",
                    [
                        "Media ± desviación estándar y prueba t de Student independiente",
                        "Mediana y rango intercuartílico (RIC) comparados con prueba U de Mann-Whitney",
                        "Porcentajes comparados con prueba de McNemar",
                        "Media geométrica comparada con ANOVA de medidas repetidas",
                    ],
                    1,
                    "Ante una variable cuantitativa no normal en dos grupos independientes se reportan mediana y RIC y se utiliza la prueba no paramétrica U de Mann-Whitney.",
                ),
                preg(
                    "Un metaanálisis reporta que el fármaco X reduce la mortalidad cardiovascular con un Hazard Ratio (HR) de 0.84 y un IC 95 % de 0.69 a 1.03 (p = 0.09). ¿Cuál es la interpretación bioestadística correcta?",
                    [
                        "Demuestra una reducción estadísticamente significativa de 16 % en la mortalidad",
                        "No alcanza significancia estadística al nivel alfa = 0.05 porque el IC 95 % incluye el valor nulo (1.0) y p >=0.05",
                        "Demuestra que el fármaco X aumenta significativamente la mortalidad",
                        "Prueba que el tamaño de muestra fue excesivo y generó error tipo I",
                    ],
                    1,
                    "Para razones (RR, OR, HR), el valor nulo es 1.0; como el IC 95 % (0.69–1.03) cruza el 1.0, el resultado no es estadísticamente significativo a α = 0.05.",
                ),
                preg(
                    "En un ECA sobre estatinas de alta intensidad en adultos de alto riesgo, la tasa de eventos cardiovasculares mayores a 5 años fue de 20 % en placebo y 15 % en el grupo tratado (p <0.001). ¿Cuál es la Reducción Relativa de Riesgo (RRR), la Reducción Absoluta de Riesgo (RAR) y el Número Necesario a Tratar (NNT)?",
                    [
                        "RRR = 5 %, RAR = 25 %, NNT = 4",
                        "RRR = 25 %, RAR = 5 %, NNT = 20",
                        "RRR = 75 %, RAR = 15 %, NNT = 7",
                        "RRR = 20 %, RAR = 5 %, NNT = 50",
                    ],
                    1,
                    "RR = 15/20 = 0.75 -> RRR = 1 - 0.75 = 25 %; RAR = 20 % - 15 % = 5 % (0.05); NNT = 1 / 0.05 = 20 pacientes a tratar durante 5 años para prevenir un evento mayor.",
                ),
                preg(
                    "Deseas construir un modelo multivariable para tu tesis donde la variable dependiente es el TIEMPO (en días desde el egreso hasta un máximo de 180 días, con pacientes censurados por pérdida de seguimiento) hasta la primera rehospitalización por insuficiencia cardiaca, ajustando por edad, FEVI, TFG y puntaje VExUS. ¿Qué modelo estadístico es el adecuado?",
                    [
                        "Regresión lineal múltiple",
                        "Prueba exacta de Fisher",
                        "Regresión de riesgos proporcionales de Cox (estima Hazard Ratios ajustados manejando censura)",
                        "Coeficiente de correlación de Pearson",
                    ],
                    2,
                    "Cuando el desenlace es tiempo-al-evento con datos censurados y se requiere ajustar múltiples covariables, el modelo estándar es la regresión de riesgos proporcionales de Cox.",
                ),
                preg(
                    "Un residente plantea un protocolo retrospectivo revisando expedientes clínicos de los últimos 3 años para asociar la relación neutrófilo/linfocito al ingreso con mortalidad hospitalaria en pancreatitis aguda, sin contactar pacientes ni modificar conductas y anonimizando los datos. Según el artículo 17 del Reglamento de la LGS en México, ¿qué clasificación ética tiene y qué requisito es obligatorio?",
                    [
                        "Investigación sin riesgo; aun así requiere aprobación previa de los Comités de Investigación y Ética en Investigación antes de iniciar la recolección y anonimización estricta de la base de datos",
                        "Investigación con riesgo mayor que el mínimo; requiere seguro de gastos médicos mayores para cada expediente",
                        "Investigación sin riesgo; por lo tanto puede ejecutarse y publicarse sin someterse a ningún comité institucional",
                        "Investigación con riesgo mínimo; requiere consentimiento informado firmado ante notario por dos testigos",
                    ],
                    0,
                    "Los estudios retrospectivos exclusivamente documentales sin intervención se clasifican como 'sin riesgo' bajo el Art. 17 del Reglamento de la LGS, pero exigen dictamen aprobatorio de los comités institucionales y estricta confidencialidad.",
                ),
            ],
            "caso": {
                "titulo": "Diseñando un protocolo de tesis R2 sin sesgos ni trampas estadísticas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Estás en tu segundo año de Medicina Interna y quieres presentar tu protocolo de tesis ante el Comité Local de Investigación. Tu idea inicial es: 'Estudiar el ultrasonido VExUS en pacientes con insuficiencia cardiaca en nuestro hospital'. Tu tutor te indica que así formulado será rechazado de inmediato porque carece de estructura PICO, criterios de selección y diseño claro. ¿Cómo reformulas metodológicamente la propuesta?",
                        "opciones": [
                            {
                                "t": "Definir una pregunta PECO/PICO acotada y FINER: en adultos hospitalizados por IC aguda descompensada (P), ¿un puntaje VExUS >=2 al ingreso (E) frente a VExUS 0–1 (C) incrementa el riesgo de lesión renal aguda persistente a 7 días (O)?, mediante una cohorte prospectiva con variables operacionalizadas",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente transformación metodológica: tu pregunta ahora fija población, exposición, comparador, desenlace, horizonte temporal y diseño de cohorte prospectiva.",
                            },
                            {
                                "t": "Mantener el título amplio y empezar a tomar ultrasonidos desde mañana a todos los pacientes en piso para ver después qué variable sale con p <0.05",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Doble falta grave: recolectar datos sin aprobación de comités viola la ética y la NOM-012, y buscar asociaciones sin hipótesis a priori ('p-hacking') infla el error tipo I.",
                            },
                            {
                                "t": "Convertirlo en un estudio transversal midiendo VExUS y creatinina una sola vez al egreso para demostrar causalidad directa",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto: un diseño transversal no establece temporalidad entre congestión venosa y desarrollo posterior de lesión renal.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Tu protocolo de cohorte prospectiva plantea realizar POCUS venoso no invasivo (VExUS) al ingreso y registrar laboratorios rutinarios durante 7 días. Al redactar los criterios de selección, el plan de análisis y el apartado ético, ¿qué combinación es metodológica y normativamente correcta?",
                        "opciones": [
                            {
                                "t": "Clasificar como riesgo mínimo (Art. 17 LGS) con consentimiento informado y dictamen previo de Comités; diferenciar criterios de exclusión (ej. ERC en hemodiálisis crónica) de eliminación (egreso voluntario antes de 48 h); y planear regresión logística multivariable ajustando confusores (edad, creatinina basal, diabetes, dosis de diurético) reportando ORa e IC 95 %",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Protocolo digno de publicación: clasificación ética precisa, distinción impecable entre exclusión y eliminación, y control multivariable de confusión mediante regresión logística para desenlace dicotómico a 7 días.",
                            },
                            {
                                "t": "Usar regresión lineal múltiple para el desenlace dicotómico (LRA sí/no), escribir como criterios de exclusión 'los que no cumplan inclusión' y almacenar nombre completo de cada paciente en una hoja de cálculo pública",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Tres errores clásicos de tesis: un desenlace dicotómico requiere regresión logística (no lineal), los criterios de exclusión no son el inverso de los de inclusión y almacenar identificadores viola la confidencialidad.",
                            },
                            {
                                "t": "Omitir el cálculo de tamaño de muestra porque reclutarás 'por conveniencia los que alcancen en dos meses' y solo aplicar t de Student a todas las variables sin revisar normalidad",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Deficiente: sin tamaño de muestra calculado por alfa, poder y prevalencia esperada el estudio corre alto riesgo de error tipo II, y variables asimétricas exigen pruebas no paramétricas.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Un año después concluyes el reclutamiento de 180 pacientes (sin pérdidas importantes) siguiendo la lista STROBE. Encuentras LRA persistente en 36 % del grupo VExUS >=2 frente a 16 % en VExUS 0–1 (RR crudo 2.25; ORa tras regresión logística = 2.84, IC 95 % 1.38–5.85, p = 0.004), y el análisis de días de estancia hospitalaria muestra distribución asimétrica con Shapiro-Wilk p <0.001. ¿Cómo reportas e interpretas tus resultados en la discusión de tesis?",
                        "opciones": [
                            {
                                "t": "Reportar estancia hospitalaria como mediana y RIC comparada con U de Mann-Whitney; destacar que el IC 95 % del ORa (1.38–5.85) no cruza el 1.0 confirmando asociación independiente significativa, discutir posibles confusores residuales y limitaciones de validez externa al ser unicéntrico",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Interpretación madura y rigurosa: elegiste estadística no paramétrica correcta, interpretaste adecuadamente el IC 95 % y reconociste con honestidad los límites de un estudio observacional unicéntrico.",
                            },
                            {
                                "t": "Reportar estancia hospitalaria como media ± DE con t de Student y afirmar que tu cohorte observacional prueba causalidad absoluta equivalente a un ECA multicéntrico",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: con Shapiro-Wilk p <0.001 debes usar mediana/RIC y U de Mann-Whitney, y un estudio observacional no equivale a un ECA ni descarta totalmente confusión residual.",
                            },
                            {
                                "t": "Concluir que el resultado no es significativo porque el límite inferior del IC 95 % (1.38) es menor a 2.0",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error conceptual: en razones (OR, RR, HR) el valor nulo es 1.0, no 2.0; un IC 95 % de 1.38 a 5.85 es claramente estadísticamente significativo.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Protocolo aprobado y tesis concluida con excelencia. Estructuraste una pregunta PICO/FINER sólida, aplicaste STROBE y bioestadística intermedia sin errores y respetaste integralmente el marco ético y legal de la investigación clínica.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(7, build_lessons(), anio="R2")
