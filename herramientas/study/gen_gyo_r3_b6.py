"""Generador de Ginecología y Obstetricia R3 Bloque 6: Obstetricia Crítica y Cirugía Obstétrica Avanzada.
Produce apps/study/galeria/gyo-r3-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r3-b6-svg-hpp-refractaria-blynch",
        "Hemorragia obstétrica masiva refractaria",
        "OMS/FIGO/ICM 2025 · WOMAN y transfusión masiva · Suturas compresivas · Ligaduras e histerectomía",
        [
            (
                "DISPARADOR 2025",
                "Umbral operativo y oxitocina segura",
                "OMS/FIGO/ICM 2025: >=300 mL con inestabilidad o >=500 mL en 24 h. Oxitocina 20–40 UI/1,000 mL IV lenta; nunca bolo IV rápido.",
            ),
            (
                "REANIMACIÓN 1:1",
                "WOMAN, fibrinógeno y triada letal",
                "Ácido tranexámico 1 g IV en <3 h (segunda dosis si persiste). Transfusión masiva 1:1:1 y meta de fibrinógeno >=200 mg/dL.",
            ),
            (
                "SUTURAS UTERINAS",
                "B-Lynch, Hayman y puntos de Cho",
                "B-Lynch exige histerotomía previa; Hayman usa dos suturas verticales sin abrir cavidad; Cho crea cuadros hemostáticos en foco placentario.",
            ),
            (
                "DESVASC. E HIST.",
                "Ligaduras escalonadas y control daños",
                "Arterias uterinas bilaterales, útero-ováricas e hipogástricas protegiendo uréter. Histerectomía urgente si falla o empaquetamiento pélvico.",
            ),
        ],
        nota="Comprueba siempre hemostasia bimanual antes de suturar compresivamente y prioriza corregir hipotermia, acidosis e hipocalcemia.",
    )
    write_clinical_svg(
        "gyo-r3-b6-svg-uci-obstetrica",
        "Manejo en UCI obstétrica",
        "Sepsis SMFM 47 · Embolia líquido amniótico · Hígado graso Swansea · Miocardiopatía periparto",
        [
            (
                "SEPSIS SMFM 47",
                "Bolo 1–2 L, antibiótico y vasopresor",
                "Disfunción orgánica +/- fiebre. Cultivos y lactato sin demora, antibiótico IV <1 h, bolo cristaloide 1–2 L y norepinefrina primera línea.",
            ),
            (
                "EMBOLIA L. AMN.",
                "Colapso súbito y coagulopatía aguda",
                "Falla ventricular derecha aguda, hipoxemia grave y coagulación intravascular diseminada en parto o cesárea; soporte vital inmediato.",
            ),
            (
                "HÍGADO GRASO",
                "Criterios Swansea e interrupción",
                "Náusea, hipoglucemia grave, leucocitosis, transaminasas altas y coagulopatía. >=6 criterios Swansea confirman sospecha; parto urgente.",
            ),
            (
                "MIOCARDIOPATÍA",
                "Diagnóstico FEVI y manejo BOARD",
                "Falla cardíaca al final del embarazo o meses posparto con FEVI <45 %. Evitar IECA en gestación; valorar bromocriptina según ESC/HFA.",
            ),
        ],
        nota="En preeclampsia grave con creatinina >1.1 mg/dL o uresis <30 mL/h, ajusta MgSO4 a 1 g/h o suspende vigilando reflejo y FR.",
    )
    write_clinical_svg(
        "gyo-r3-b6-svg-cesarea-perimortem",
        "Soporte vital avanzado y cesárea perimortem",
        "Desplazamiento uterino izquierdo · Vía aérea difícil · Regla de 4 min · Reanimación neonatal",
        [
            (
                "DESPLAZAMIENTO",
                "Alivio manual aortocavo >=20 sem",
                "Empujar útero manualmente hacia la izquierda con fondo en ombligo o superior durante compresiones a 100–120/min en decúbito supino.",
            ),
            (
                "ACLS ADAPTADO",
                "Desfibrilación y vías supradiafragm.",
                "Energía estándar tras retirar monitores fetales. Vías IV arriba del diafragma, suspensión de MgSO4 con calcio IV e intubación precoz.",
            ),
            (
                "REGLA 4–5 MIN",
                "Histerotomía reanimadora en el sitio",
                "Decidir al minuto 4 sin retorno de pulso para extraer al feto antes del minuto 5. Incisión vertical media sin traslado a quirófano.",
            ),
            (
                "NEONATO/POSPARO",
                "Equipo dual y cuidado posreanimación",
                "Reanimación neonatal paralela desde el primer minuto. Tras retorno de pulso: oxigenación controlada, temperatura y causa reversible.",
            ),
        ],
        nota="La histerotomía reanimadora prioriza la supervivencia materna al liberar la compresión aortocava y duplicar la eficacia hemodinámica.",
    )
    write_clinical_svg(
        "gyo-r3-b6-svg-trauma-cx-embarazo",
        "Trauma y cirugía no obstétrica en embarazo",
        "Estabilización materna primero · Imagen segura · SAGES laparoscopía · Analgesia y monitoreo",
        [
            (
                "TRAUMA MAYOR",
                "ABCDE materno e índice de choque",
                "Estabilizar a la madre salva al feto. Vías 14–16 G, desplazamiento izquierdo, descartar DPPNI y prueba de Kleihauer-Betke en Rh negativa.",
            ),
            (
                "IMAGEN SEGURA",
                "No diferir tomografía por radiación",
                "Ultrasonido y resonancia sin gadolinio son primera elección en abdomen agudo; en trauma grave la tomografía jamás debe retrasarse.",
            ),
            (
                "SAGES LAPAROSC.",
                "Cirugía en cualquier trimestre",
                "La laparoscopía es segura en todo el embarazo con neumoperitoneo 10–15 mmHg, entrada Hasson o Palmer y posición lateral izquierda.",
            ),
            (
                "ANALGESIA/FETO",
                "AINEs restringidos y monitoreo fetal",
                "Evitar AINEs desde semana 20 (oligohidramnios) y contraindicar >30 sem (conducto arterioso). Monitoreo fetal pre y posoperatorio viable.",
            ),
        ],
        nota="La apendicitis y la colecistitis complicadas requieren cirugía oportuna; diferirla multiplica el riesgo de perforación y pérdida fetal.",
    )
    write_clinical_svg(
        "gyo-r3-b6-svg-mortalidad-mmeg",
        "Mortalidad materna y MMEG",
        "Criterios OMS Near-Miss · Tres demoras · Auditoría MPDSR / ACR / AMFE · Cultura justa",
        [
            (
                "NEAR-MISS OMS",
                "Disfunción orgánica como marcador",
                "Sobrevive a complicación mortal con falla clínica, de laboratorio o intervención crítica (transfusión >=5 U, intubación o histerectomía).",
            ),
            (
                "TRES DEMORAS",
                "Eslabones críticos evitables",
                "Demora 1: decidir buscar ayuda. Demora 2: acceder al hospital. Demora 3: recibir atención resolutiva oportuna y basada en evidencia.",
            ),
            (
                "AUDITORÍA ACR",
                "Análisis causa raíz y AMFE",
                "Enfoque MPDSR/ACR sin punitivismo para identificar fallas latentes de sistema; AMFE prioriza riesgos antes de que ocurra el daño.",
            ),
            (
                "PAQUETES SEG.",
                "Prevención y respuesta hospitalaria",
                "Código Mater, simulación periódica, carros rojos obstétricos, AAS 150 mg/noche en riesgo (12–36 sem) y cuidado de segundas víctimas.",
            ),
        ],
        nota="Cada caso de morbilidad materna extremadamente grave ofrece evidencia valiosa y directa para evitar muertes maternas futuras.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b6-hemorragia-masiva-refractaria",
            "numero": 1,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Hemorragia obstétrica masiva refractaria",
            "subtitulo": "Activación por criterios OMS/FIGO/ICM 2025, reanimación hemostática balanceada con ácido tranexámico y fibrinógeno, suturas compresivas uterinas (B-Lynch, Hayman, Cho), desvascularización pélvica secuencial e histerectomía obstétrica de urgencia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Escalón quirúrgico y hemostático en hemorragia obstétrica masiva refractaria: umbral OMS/FIGO/ICM 2025, protocolo transfusional 1:1:1, suturas compresivas B-Lynch/Hayman/Cho, ligaduras arteriales secuenciales, histerectomía obstétrica y empaquetamiento pélvico",
            "preguntaInicial": "Atiendes a una tercigesta de 38 semanas con cesárea iterativa por placenta previa que sangra 1,800 mililitros pese a infusión de oxitocina, carbetocina, ergometrina y ácido tranexámico; la presión arterial cae a 82/48 mmHg y el útero permanece flácido en el segmento inferior. ¿Cómo integras la reanimación hemostática con la secuencia quirúrgica escalonada para preservar la vida y decidir el momento de la histerectomía?",
            "resumen": {
                "intro": "La hemorragia obstétrica masiva refractaria constituye una de las emergencias quirúrgicas más exigentes en Ginecología y Obstetricia. Ocurre cuando el sangrado persiste tras medidas mecánicas iniciales, uterotónicos de primera y segunda línea y antifibrinolíticos. Su control exige sincronizar reanimación hemostática, prevención de la tríada letal y dominio escalonado desde suturas compresivas hasta histerectomía urgente y empaquetamiento pélvico, evitando retrasos que precipiten coagulopatía irreversible y falla multiorgánica.",
                "secciones": [
                    {
                        "titulo": "Diagnóstico temprano OMS/FIGO/ICM 2025, etiología 4T y fracaso de primera línea",
                        "rotulos": [
                            "Definición operativa actualizada 2025",
                            "Cuantificación objetiva frente a estimación",
                            "Descarte sistemático de las cuatro T",
                            "Oxitocina segura y límite de uterotónicos",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b6-svg-hpp-refractaria-blynch",
                            "Algoritmo integrador de hemorragia obstétrica masiva refractaria: umbrales OMS/FIGO/ICM 2025, reanimación 1:1:1, suturas compresivas y control quirúrgico definitivo.",
                        ),
                        "puntos": [
                            "Conforme al consenso consolidado OMS/FIGO/ICM 2025, el paquete terapéutico de hemorragia posparto se dispara ante una pérdida sanguínea acumulada mayor o igual a 300 mililitros acompañada de signos de inestabilidad hemodinámica o hipovolemia, o bien mayor o igual a 500 mililitros dentro de las primeras 24 horas posteriores al nacimiento. Definir el umbral por repercusión fisiológica evita retrasos peligrosos en pacientes con anemia previa o preeclampsia grave con volumen circulante contraído.",
                            "La estimación visual subestima hasta la mitad del volumen perdido. Todo nacimiento de riesgo debe vigilarse pesando gasas y compresas (un gramo equivale a un mililitro) o usando bolsas graduadas, junto con índice de choque (frecuencia cardíaca entre sistólica). Valores >=0.9 alertan y >1.1 anticipan transfusión.",
                            "Antes de etiquetar un sangrado como refractario, revisa las cuatro T: tono (atonía, 70 a 80 %), trauma (desgarros, hematomas o rotura uterina), tejido (restos placentarios o acretismo) y trombina (coagulopatía, desprendimiento o embolia). No escales a suturas compresivas sin inspeccionar canal blando y cavidad.",
                            "La oxitocina intravenosa de primera línea se administra en infusión lenta de 20 a 40 unidades internacionales diluidas en 1,000 mililitros de solución cristaloide; nunca debe aplicarse en bolo intravenoso rápido por riesgo de vasodilatación brusca, hipotensión grave e isquemia miocárdica. Cuando fracasa junto con metilergonovina (contraindicada en hipertensión), misoprostol o carboprost (contraindicado en asma), se declara refractariedad y se activa de inmediato el protocolo masivo.",
                        ],
                    },
                    {
                        "titulo": "Reanimación hemostática, protocolo de transfusión masiva, fibrinógeno y ácido tranexámico",
                        "rotulos": [
                            "Ácido tranexámico temprano según WOMAN",
                            "Proporciones balanceadas y sangre O negativo",
                            "Meta crítica de fibrinógeno >=200 mg/dL",
                            "Corrección de hipotermia, acidosis e hipocalcemia",
                        ],
                        "puntos": [
                            "El ensayo clínico aleatorizado WOMAN demostró que administrar un gramo intravenoso de ácido tranexámico en diez minutos, idealmente dentro de las primeras tres horas del parto o cesárea, reduce en cerca de un tercio la mortalidad atribuible a hemorragia obstétrica sin incrementar eventos tromboembólicos. Si el sangrado continúa pasados treinta minutos o reinicia en las siguientes veinticuatro horas, se repite una segunda dosis intravenosa de un gramo.",
                            "Cuando el sangrado supera 1,500 mililitros, persiste activo o el índice de choque rebasa 1.4, se activa el protocolo de transfusión masiva manteniendo una proporción balanceada cercana a 1:1:1 entre concentrados eritrocitarios, plasma fresco congelado y concentrados plaquetarios (o una aféresis por cada seis unidades). En inestabilidad extrema sin pruebas cruzadas, no se espera laboratorio: se infunden concentrados O Rh negativo sin demora.",
                            "El fibrinógeno desciende de forma más precoz que el resto de los factores de coagulación durante la hemorragia obstétrica masiva y su valor inferior a 200 miligramos por decilitro predice con altísima especificidad la progresión hacia sangrado grave y necesidad quirúrgica invasiva. Se debe reponer temprano con crioprecipitados (una unidad por cada diez kilogramos o mezcla estándar de diez unidades) o concentrado liofilizado guiado por tromboelastografía.",
                            "Ninguna sutura detiene una hemorragia si persiste la díada o tríada letal ampliada con hipocalcemia. La transfusión rápida con citrato quelante reduce el calcio iónico por debajo de 1.0 milimol por litro, agravando la atonía uterina y la disfunción miocárdica; por ello se repone cloruro o gluconato de calcio intravenoso temprano. Al mismo tiempo se calientan líquidos y hemoderivados, se evita sobrecarga de cristaloides y se monitorizan lactato y déficit de base.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente poscesárea acumula 2,100 mililitros de sangrado, recibió 1 gramo de ácido tranexámico hace 45 minutos, cuatro concentrados eritrocitarios sin plasma y presenta fibrinógeno de 130 mg/dL con calcio iónico de 0.85 mmol/L. ¿Qué correcciones hemostáticas inmediatas ordenas antes de seguir suturando?",
                            "respuesta": "Aplicar la segunda dosis de 1 gramo intravenoso de ácido tranexámico, solicitar de inmediato crioprecipitados o concentrado de fibrinógeno para llevarlo por arriba de 200 mg/dL, equilibrar plasma fresco congelado y plaquetas en esquema 1:1:1, y administrar calcio intravenoso para revertir la coagulopatía e hipocontractilidad miocárdica.",
                        },
                    },
                    {
                        "titulo": "Taponamiento intrauterino, índice de choque y transición al quirófano",
                        "rotulos": [
                            "Indicaciones reales del balón intrauterino",
                            "Prueba de taponamiento y criterio de fracaso",
                            "Preparación quirúrgica y posición en litotomía",
                            "Criterio del tiempo dorado en sangrado activo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Evaluación hemodinámica estructurada del choque: reconocimiento de hipoperfusión temprana, índice de choque y metas de reanimación simultánea en hemorragia crítica.",
                        ),
                        "puntos": [
                            "El balón hidrostático intrauterino (Bakri o dispositivos equivalentes de doble lumen) constituye un puente eficaz en atonía uterina refractaria tras parto vaginal o cesárea cuando no existe rotura uterina ni retención placentaria. Se coloca bajo visión o guía ecográfica confirmando que quede íntegro arriba del orificio cervical interno y se llena con solución salina tibia hasta 300 a 500 mililitros, manteniendo drenaje permeable para medir pérdidas reales.",
                            "La prueba de taponamiento resulta positiva si el sangrado disminuye marcadamente en quince a treinta minutos y el gasto por el puerto distal permanece mínimo; en ese escenario se mantiene doce a veinticuatro horas con cobertura antibiótica profiláctica según protocolo local y vigilancia estrecha. Si la hemorragia continúa fluyendo por el canal vaginal o alrededor del balón, o si el estado hemodinámico se deteriora, debe asumirse fracaso inmediato.",
                            "En el quirófano se recomienda colocar a la paciente en posición de litotomía modificada (brazos abiertos, accesos venosos gruesos calibre 14 a 16 y acceso vaginal despejado), lo que permite inspección simultánea de sangrado vaginal, masaje uterino y control abdominal. La incisión laparotómica ideal ante hemorragia inestable es la media infraumbilical (extensible hacia arriba si precisa exposición retroperitoneal completa), nunca insistir en aperturas transversas estrechas.",
                            "La principal causa de muerte por hemorragia masiva en hospitales con quirófano es la indecisión temporal. Insistir más de veinte minutos con maniobras conservadoras fallidas en una paciente con coagulopatía dilucional, acidosis o vasopresores crecientes agota su reserva fisiológica. Fija hitos cronometrados y transita sin dudas hacia procedimientos definitivos.",
                        ],
                    },
                    {
                        "titulo": "Suturas compresivas uterinas: técnica comparativa de B-Lynch, Hayman y Cho",
                        "rotulos": [
                            "Prueba de compresión bimanual previa",
                            "Técnica original de B-Lynch con histerotomía",
                            "Modificación de Hayman sin abrir cavidad",
                            "Puntos cuadrados de Cho y complicaciones tardías",
                        ],
                        "puntos": [
                            "Antes de colocar cualquier sutura compresiva es obligatorio exteriorizar el útero y ejecutar la prueba de compresión bimanual vigorosa: un ayudante comprime paredes anterior y posterior mientras otro observa el flujo vaginal. Si el sangrado cede ostensiblemente, las suturas compresivas ofrecen alta probabilidad de éxito; si no cede por acretismo o coagulopatía severa, se debe pasar directamente a desvascularización o histerectomía.",
                            "La sutura clásica de B-Lynch requiere histerotomía abierta (ideal tras cesárea) y sutura absorbible gruesa de lenta reabsorción (poliglactina 1 o monocryl 1 en aguja curva larga de 70 milímetros). El punto entra tres centímetros debajo del ángulo izquierdo de la histerotomía, sale tres centímetros arriba, cruza el fondo a tres o cuatro centímetros del cuerno, atraviesa la pared posterior a nivel del ligamento uterosacro, regresa al lado derecho y se anuda tensamente manteniendo compresión bimanual constante.",
                            "La sutura de Hayman simplifica la técnica cuando no hay histerotomía abierta (hemorragia posparto vaginal): se colocan dos lazadas longitudinales independientes que perforan de cara anterior a posterior inmediatamente por encima del pliegue vesicouterino, rodean el fondo uterino y se anudan sobre la cúpula. Suele complementarse con puntos transversos istmicocervicales si el segmento inferior sangra abundantemente, permitiendo además drenaje central relativo.",
                            "Los puntos hemostáticos cuadrados de Cho resultan idóneos para hemorragia localizada en el lecho placentario o segmento inferior (como placenta previa sin acretismo invasivo): cuatro punciones transmurales forman un cuadrado de dos a tres centímetros obliterando directamente la luz vascular en el foco sangrante. Entre las complicaciones tardías de las suturas compresivas figuran sinequias intrauterinas (síndrome de Asherman), piometra, erosión miometrial y necrosis uterina isquémica cuando se combinan excesivamente con ligaduras.",
                        ],
                    },
                    {
                        "titulo": "Desvascularización pélvica secuencial: uterinas, útero-ováricas e hipogástricas",
                        "rotulos": [
                            "Ligadura bilateral de arterias uterinas (O'Leary)",
                            "Ligadura escalonada de ramos útero-ováricos",
                            "Anatomía quirúrgica de la ilíaca interna",
                            "Riesgos ureterales y vasculares retroperitoneales",
                        ],
                        "puntos": [
                            "La ligadura bilateral de las arterias uterinas (técnica de O'Leary) constituye el primer escalón vascular por su rapidez y baja morbilidad. Se desplaza inferiormente la vejiga para proteger los uréteres y se toma en bloque dos a tres centímetros de miometrio lateral junto con el paquete vascular ascendente, dos centímetros por debajo del nivel de la histerotomía, utilizando sutura absorbible calibre 1 sin necesidad de esqueletizar la arteria ni abrir retroperitoneo.",
                            "Si persiste sangrado del fondo uterino tras ligar las arterias uterinas, se añade la ligadura baja de las ramas ováricas o útero-ováricas en el ligamento propio del ovario (desvascularización progresiva de Tsirulnikov o AbdRabbo), evitando abarcar la trompa de Falopio cuando se desea conservar fertilidad. Esta secuencia reduce sustancialmente la presión de pulso en el lecho placentario preservando perfusión colateral segura mediante anastomosis pélvicas.",
                            "La ligadura de las arterias ilíacas internas (hipogástricas) reduce la presión arterial de pulso pélvica hasta en un 85 %, pero demanda dominio anatómico avanzado y no debe intentarse en manos inexpertas durante choque profundo. Se abre el peritoneo posterior lateral a la bifurcación de la ilíaca común, se identifica y separa cuidadosamente el uréter (que cruza anteriormente sobre la bifurcación), y se liga la división anterior con seda 0 o 1 unos dos centímetros distales al origen posterior.",
                            "La complicación catastrófica de la ligadura hipogástrica es la lesión lacerante de la vena ilíaca interna (de pared fina y adherida posteriormente) al disecar con pinza de ángulo recto; para evitarla se diseca de lateral a medial raspando suavemente la adventicia arterial con vista directa. Asimismo, se verifica integridad de pulsos femorales e ilíacos externos antes y después del nudo para descartar confusión anatómica con la arteria ilíaca externa.",
                        ],
                    },
                    {
                        "titulo": "Histerectomía obstétrica de urgencia, empaquetamiento pélvico y vigilancia transfusional",
                        "rotulos": [
                            "Indicaciones absolutas y subtotal frente a total",
                            "Pasos críticos para evitar lesión ureteral",
                            "Empaquetamiento pélvico de control de daños",
                            "Vigilancia de TRALI, TACO y embolización",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Seguridad transfusional en hemorragia masiva: reconocimiento diferencial y manejo inmediato de lesión pulmonar aguda (TRALI), sobrecarga circulatoria (TACO) y reacciones graves.",
                        ),
                        "puntos": [
                            "La histerectomía obstétrica de urgencia no representa un fracaso del ginecoobstetra, sino la decisión quirúrgica oportuna que salva la vida cuando fracasan medidas conservadoras, existe acretismo invasivo extenso, rotura uterina irreparable o choque refractario. En atonía fúndica con cuello íntegro y paciente inestable, la histerectomía subtotal (supracervical) acorta tiempo quirúrgico y sangrado; en placenta previa sangrante, acretismo cervical o desgarro bajo se exige histerectomía total obligatoria.",
                            "Durante la gestación el útero gestante y el edema tisular desplazan lateralmente las estructuras vasculares e incrementan el riesgo de lesión vesical y ureteral. Se aplican pinzas curvas fuertes pegadas estrictamente al borde uterino (técnica de doble pinzamiento por pedículo voluminoso), se desciende la vejiga mediante disección cortante en el plano avascular y se verifica la integridad ureteral antes de cerrar cúpula vaginal o realizar hemostasia profunda.",
                            "Cuando tras la histerectomía persiste sangrado venoso en capa difuso del lecho presacro o cúpula parametrial atribuible a coagulopatía refractaria, insistir en suturas agrava la pérdida y la hipotermia. En ese punto se aplica cirugía de control de daños mediante empaquetamiento pélvico firme con compresas radio-opacas estériles (o balón de Logothetopulos), cierre temporal abdominal o bolsa de Bogotá, traslado a unidad de cuidados intensivos para reanimación fisiológica y retiro programado en 24 a 48 horas.",
                            "Toda transfusión masiva exige vigilancia estrecha de complicaciones pulmonares y metabólicas: la lesión pulmonar aguda relacionada con transfusión (TRALI) se presenta con hipoxemia aguda e infiltrados bilaterales sin hipertensión auricular izquierda, mientras que la sobrecarga circulatoria (TACO) responde a diuréticos y ventilación con presión positiva. La radiología intervencionista mediante embolización arterial selectiva solo procede en pacientes estabilizadas cuyo centro disponga de sala hemodinámica inmediata.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras concluir una histerectomía obstétrica total por acretismo focal, la paciente mantiene temperatura de 34.4 °C, pH de 7.14, fibrinógeno de 115 mg/dL y rezume venoso difuso en toda la pelvis sin un vaso arterial identificable. ¿Cuál es la conducta de cierre correcta?",
                            "respuesta": "Evitar prolongar el tiempo quirúrgico buscando puntos imposibles: ejecutar empaquetamiento pélvico firme con compresas contadas y radio-opacas, realizar cierre abdominal temporal, corregir hipotermia, acidosis y coagulopatía en terapia intensiva, y programar reexploración para desempaquetamiento en 24 a 48 horas.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Escalón quirúrgico y hemostático en hemorragia obstétrica refractaria",
                    "columnas": ["Intervención", "Indicación óptima", "Requisito o alerta clave"],
                    "filas": [
                        ["TXA 1 g IV (<3 h)", "Toda HPP >=300 mL inestable o >=500 mL", "Repetir 1 g si persiste a los 30 min o reinicia <24 h"],
                        ["Balón intrauterino", "Atonía refractaria sin rotura ni restos", "Prueba positiva en 15–30 min; drenaje permeable"],
                        ["B-Lynch / Hayman", "Atonía con prueba bimanual positiva", "B-Lynch con histerotomía; Hayman sin abrir cavidad"],
                        ["Ligadura O'Leary / hipogástrica", "Falla de suturas o sangrado lateral", "Desplazar vejiga; identificar uréter y vena ilíaca interna"],
                        ["Histerectomía / empaquetamiento", "Choque refractario, acretismo o coagulopatía", "Total en sangrado bajo; control de daños si tríada letal"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar oxitocina en bolo intravenoso rápido provocando hipotensión súbita y paro cardiorrespiratorio.",
                    "Retrasar la transfusión masiva 1:1:1 o la reposición de fibrinógeno esperando biometría cuando el índice de choque supera 1.4.",
                    "Realizar sutura de B-Lynch o Hayman sin haber comprobado primero respuesta con compresión bimanual ni descartar restos o desgarros.",
                    "Intentar ligadura de arterias hipogástricas a ciegas o sin aislar el uréter y la vena ilíaca interna.",
                    "Prolongar una histerectomía con rezume venoso difuso en acidosis e hipotermia en lugar de efectuar empaquetamiento pélvico.",
                ],
                "perlas": [
                    "El umbral OMS/FIGO/ICM 2025 dispara acción inmediata con >=300 mL más inestabilidad hemodinámica o >=500 mL en las primeras 24 horas.",
                    "El ácido tranexámico salva vidas cuando se infunde en las primeras 3 horas; después pierde su beneficio demostradamente significativo en el ensayo WOMAN.",
                    "Un fibrinógeno <200 mg/dL predice hemorragia grave progresiva: repón crioprecipitados o concentrado temprano sin esperar caída total de plaquetas.",
                    "No olvides el calcio iónico: el citrato de los hemoderivados induce hipocalcemia que perpetúa tanto la atonía uterina como la hipotensión refractaria.",
                    "En histerectomía obstétrica por acretismo bajo o placenta previa sangrante, la técnica total controla los vasos cervicales que la subtotal deja sangrando.",
                    "Empaquetar a tiempo en la tríada letal no es rendirse: convierte una muerte en mesa quirúrgica en una reexploración programada tras estabilización en UCI.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos el bloque seis de Ginecología y Obstetricia R3 enfocado en obstetricia crítica y cirugía obstétrica avanzada. En este primer tema abordamos la hemorragia obstétrica masiva refractaria: cómo unir reanimación hemostática precisa con una secuencia quirúrgica decidida que salve vidas.",
                "puentes": [
                    "Comencemos por el disparador actualizado OMS/FIGO/ICM 2025, la cuantificación objetiva y el uso seguro de oxitocina sin bolos rápidos.",
                    "Revisemos la reanimación hemostática: ácido tranexámico temprano del estudio WOMAN, proporción 1:1:1, fibrinógeno y calcio.",
                    "Analicemos el papel exacto del balón intrauterino y cómo decidir sin demoras el paso definitivo al quirófano.",
                    "Comparemos ahora paso a paso las tres suturas compresivas esenciales: B-Lynch, Hayman y los puntos cuadrados de Cho.",
                    "Avancemos hacia la desvascularización pélvica secuencial, destacando la anatomía crítica de la arteria ilíaca interna.",
                    "Cerremos con la histerectomía obstétrica de urgencia, el empaquetamiento pélvico de control de daños y la vigilancia de TRALI y TACO.",
                ],
                "cierre": "Cuantifica siempre, corrige coagulación e hipocalcemia en paralelo y opera con hitos de tiempo claros: tu decisión oportuna evita el punto de no retorno.",
            },
            "tarjetas": [
                card("¿Cuál es la diferencia técnica fundamental entre la sutura de B-Lynch y la modificación de Hayman en atonía uterina refractaria?", "La sutura de B-Lynch clásica requiere una histerotomía abierta para introducir y sacar el hilo antes y después de la incisión, mientras que Hayman utiliza dos lazadas verticales independientes transmurales sin necesidad de abrir la cavidad uterina."),
                card("¿En qué situación anatómica específica de hemorragia obstétrica se prefieren los puntos hemostáticos cuadrados de Cho sobre B-Lynch?", "En sangrado focalizado persistente del lecho placentario o del segmento uterino inferior (como placenta previa sin acretismo invasivo), ya que obliteran directamente las luces vasculares locales mediante cuatro punciones transmurales."),
                card("En el ensayo clínico WOMAN, ¿cuál es el beneficio principal del ácido tranexámico 1 g IV y su ventana temporal estricta?", "Reduce cerca de un tercio la mortalidad por sangrado obstétrico sin elevar eventos trombóticos cuando se administra dentro de las primeras 3 horas del parto o cesárea; se permite una segunda dosis de 1 g IV si el sangrado persiste tras 30 min o reinicia en 24 h."),
                card("Según OMS/FIGO/ICM 2025, ¿qué umbral clínico exacto activa el paquete de tratamiento de hemorragia posparto?", "Pérdida sanguínea >=300 mL acompañada de signos de inestabilidad hemodinámica o hipovolemia, o pérdida >=500 mL dentro de las primeras 24 horas posteriores al nacimiento."),
                card("¿Por qué está estrictamente prohibido administrar oxitocina en bolo intravenoso rápido durante una hemorragia obstétrica grave?", "Porque produce vasodilatación sistémica brusca, hipotensión grave, taquicardia refleja e isquemia miocárdica aguda; debe infundirse lentamente a 20–40 UI diluidas en 1,000 mL de cristaloide."),
                card("¿Qué marcador bioquímico desciende con mayor precocidad en la hemorragia masiva obstétrica y cuál es su meta terapéutica mínima?", "El fibrinógeno sérico; valores <200 mg/dL predicen progresión hacia hemorragia grave y exigen reposición temprana con crioprecipitados o concentrado de fibrinógeno para mantenerlo >=200 mg/dL."),
                card("¿Qué alteración electrolítica asociada a la transfusión rápida con citrato perpetúa tanto la atonía uterina como la disfunción miocárdica?", "La hipocalcemia ionizada (<1.0 mmol/L), que requiere vigilancia seriada y reposición temprana con cloruro o gluconato de calcio intravenoso durante la transfusión masiva."),
                card("¿Cuál es la maniobra quirúrgica obligatoria antes de colocar una sutura de B-Lynch o Hayman para predecir su eficacia?", "Exteriorizar el útero y realizar la prueba de compresión bimanual sostenida mientras se verifica que el sangrado vaginal disminuya de manera ostensible; si no cede, pasar a desvascularización o histerectomía."),
                card("¿A qué altura anatómica se coloca la ligadura bilateral de arterias uterinas de O'Leary y qué estructura debe protegerse primero?", "Aproximadamente 2 cm por debajo del nivel de la histerotomía tomando 2–3 cm de miometrio lateral en bloque con sutura absorbible 1, habiendo desplazado inferiormente la vejiga para proteger ambos uréteres."),
                card("¿Cuál es el vaso venoso de mayor riesgo de laceración catastrófica durante la ligadura quirúrgica de la arteria ilíaca interna (hipogástrica)?", "La vena ilíaca interna, ubicada inmediatamente posterior a la arteria con pared fina y adherida; por ello se diseca con suavidad pegado a la adventicia arterial de lateral a medial bajo visión directa."),
                card("En una histerectomía obstétrica urgente por placenta previa sangrante o desgarro cervical bajo, ¿por qué se indica técnica total en lugar de subtotal?", "Porque la técnica supracervical conserva el cuello y el segmento inferior irrigados por ramas cervicales y vaginales ascendentes que continuarían sangrando activamente."),
                card("¿Cuáles son los criterios para suspender la búsqueda de sangrado puntual y aplicar empaquetamiento pélvico de control de daños?", "Persistencia de rezume venoso difuso en capa con hipotermia, acidosis grave y coagulopatía refractaria (tríada letal), empaquetando con compresas radio-opacas para reanimación en UCI y reexploración en 24–48 horas."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una segundigesta posparto vaginal pierde 400 mL de sangre medidos en bolsa graduada, pero presenta frecuencia cardíaca de 118 lpm y presión arterial de 88/54 mmHg. Según el consenso OMS/FIGO/ICM 2025, ¿cuál es la interpretación y acción correcta?",
                    [
                        ("No cumple criterios de hemorragia posparto por estar debajo de 500 mL; vigilar en una hora", False, "Desde OMS/FIGO/ICM 2025, una pérdida >=300 mL con inestabilidad hemodinámica activa inmediatamente el paquete de tratamiento."),
                        ("Activar de inmediato el paquete de hemorragia posparto porque supera 300 mL con datos de inestabilidad hemodinámica", True, "Exacto: el criterio 2025 incorpora la repercusión hemodinámica desde los 300 mL para evitar retrasos letales en mujeres vulnerables."),
                        ("Administrar un bolo rápido de 10 UI de oxitocina intravenosa directa en diez segundos", False, "La oxitocina nunca se aplica en bolo IV rápido por riesgo de colapso hemodinámico e isquemia coronaria."),
                        ("Realizar histerectomía obstétrica directa sin evaluar canal vaginal ni uterotónicos", False, "Primero se activa reanimación, se descartan las cuatro T y se aplican uterotónicos y ácido tranexámico escalonadamente."),
                    ],
                ),
                preg(
                    2,
                    "En una hemorragia obstétrica grave una hora después del nacimiento, ¿qué pauta de ácido tranexámico refleja exactamente el ensayo clínico WOMAN?",
                    [
                        ("5 g IV en bolo lento únicamente si el sangrado rebasa seis horas de evolución", False, "Pasadas 3 horas el ácido tranexámico pierde beneficio significativo sobre mortalidad hemorrágica y la dosis estándar no es de 5 g."),
                        ("100 mg IV intramusculares repetidos cada 12 horas durante tres días", False, "Ni la dosis ni la vía ni el esquema coinciden con la evidencia del ensayo WOMAN."),
                        ("1 g IV en 10 minutos dentro de las primeras 3 horas, con segunda dosis de 1 g IV si continúa sangrando a los 30 min o reinicia en 24 h", True, "Correcto: esta pauta reduce significativamente la muerte materna por sangrado sin elevar el riesgo tromboembólico."),
                        ("Está contraindicado en obstetricia por elevar al triple la tromboembolia pulmonar", False, "En el ensayo WOMAN no hubo aumento estadístico de eventos tromboembólicos frente a placebo."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente con hemorragia poscesárea masiva ya recibió seis concentrados eritrocitarios sin plasma ni crioprecipitados. Tiene presión arterial 80/45 mmHg, fibrinógeno de 110 mg/dL y calcio iónico de 0.82 mmol/L. ¿Cuál es la prioridad terapéutica?",
                    [
                        ("Infundir dos litros rápidos de solución salina 0.9 % fría y suspender hemoderivados", False, "Los cristaloides fríos diluyen factores de coagulación y agravan hipotermia y acidosis metabólica."),
                        ("Reponer exclusivamente concentrados eritrocitarios hasta lograr hemoglobina mayor a 12 g/dL", False, "Sin fibrinógeno, plasma ni plaquetas, la coagulopatía dilucional impide la hemostasia quirúrgica."),
                        ("Administrar únicamente hierro intravenoso y eritropoyetina recombinante", False, "Esos fármacos carecen de utilidad en la reanimación de choque hemorrágico agudo."),
                        ("Transfundir plasma fresco, plaquetas y crioprecipitados (meta fibrinógeno >=200 mg/dL), además de calcio IV y calentamiento activo", True, "Exacto: corrige simultáneamente coagulopatía por consumo/dilución e hipocalcemia inducida por citrato."),
                    ],
                ),
                preg(
                    4,
                    "Durante una cesárea por atonía uterina refractaria comprimes bimanualmente el útero y el sangrado vaginal cesa por completo. Decides colocar una sutura compresiva clásica de B-Lynch. ¿Cuál afirmación describe correctamente su ejecución?",
                    [
                        ("Se aplica por debajo de la vejiga alrededor del cuello uterino ligando ambas arterias ilíacas internas", False, "Esa maniobra describe una ligadura vascular o cerclaje, no la sutura compresiva de B-Lynch."),
                        ("Requiere histerotomía abierta, sutura absorbible calibre 1 que abraza anterior y posteriormente el fondo uterino y anudado firme bajo compresión manual", True, "Correcto: la técnica original de B-Lynch precisa acceso por histerotomía y compresión sostenida por el ayudante al anudar."),
                        ("Se reserva exclusivamente para pacientes con placenta percreta que invade vejiga", False, "En acretismo invasivo extenso la sutura compresiva fracasa y se indica histerectomía obstétrica planificada o de urgencia."),
                        ("Solo funciona si se utiliza sutura no absorbible metálica permanente", False, "Se emplea sutura absorbible sintética gruesa de lenta reabsorción para reducir necrosis tardía o erosión."),
                    ],
                ),
                preg(
                    5,
                    "Tras un parto vaginal complicado con atonía que no responde a uterotónicos ni balón hidrostático, realizas laparotomía y encuentras un útero íntegro sin histerotomía. ¿Qué sutura compresiva evita abrir la cavidad uterina?",
                    [
                        ("Sutura de Hayman con dos lazadas verticales transmurales sobre el fondo uterino", True, "Correcto: la modificación de Hayman comprime eficazmente el fondo y puede sumarse a puntos istmicocervicales sin requerir histerotomía."),
                        ("Sutura de B-Lynch clásica abriendo obligatoriamente el segmento con bisturí", False, "Abrir un útero íntegro solo para colocar B-Lynch añade tiempo y sangrado innecesarios cuando Hayman logra compresión directa."),
                        ("Técnica de Pfannenstiel subcutánea sobre la fascia de los rectos", False, "Es una incisión de pared abdominal, no una técnica hemostática uterina."),
                        ("Cierre simple de la piel con compresión externa abdominal sin entrar a cavidad", False, "No controla la hemorragia uterina refractaria ni sustituye hemostasia quirúrgica."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es el riesgo anatómico principal al realizar la ligadura bilateral de las arterias ilíacas internas (hipogástricas) en un sangrado pélvico grave?",
                    [
                        ("Sección del conducto colédoco retroduodenal", False, "El colédoco se sitúa en el cuadrante superior derecho lejos de la bifurcación ilíaca pélvica."),
                        ("Laceración de la vena ilíaca interna posterior o ligadura inadvertida del uréter o arteria ilíaca externa", True, "Exacto: exige experiencia retroperitoneal, visualización del uréter, disección delicada de la adventicia arterial y chequeo de pulsos femorales."),
                        ("Necrosis aguda del páncreas por isquemia esplácnica inmediata", False, "La irrigación pancreática depende del tronco celíaco y mesentérica superior."),
                        ("Parálisis definitiva de cuerdas vocales por lesión laríngea recurrente", False, "El nervio laríngeo recurrente es cervical/torácico, sin relación con la pelvis."),
                    ],
                ),
                preg(
                    7,
                    "Una multípara con placenta previa central y sangrado torrencial bajo del segmento inferior requiere histerectomía obstétrica urgente. ¿Por qué prefieres técnica total sobre subtotal?",
                    [
                        ("Porque la técnica total nunca presenta riesgo de lesión vesical o ureteral", False, "Al contrario, disecar bajo en la pelvis eleva el riesgo urológico y exige máxima precaución anatómica."),
                        ("Porque la técnica subtotal se encuentra prohibida legalmente en México", False, "La técnica subtotal es válida en atonía fúndica con cuello intacto y paciente sumamente inestable."),
                        ("Porque la técnica total reseca el segmento inferior y el cuello uterino donde persiste el lecho placentario sangrante", True, "Correcto: dejar el muñón cervical en placenta previa o acretismo bajo mantiene activa la hemorragia arterial cervical."),
                        ("Porque la histerectomía subtotal requiere siempre embolización previa", False, "La subtotal se elige precisamente para acelerar la cirugía en inestabilidad crítica sin depender de angiografía."),
                    ],
                ),
                preg(
                    8,
                    "Al finalizar una histerectomía por hemorragia masiva, la paciente se encuentra en hipotermia de 34.2 °C, acidosis grave (pH 7.12), INR de 3.2 y presenta rezume venoso difuso sin foco arterial claro. ¿Qué acción quirúrgica corresponde?",
                    [
                        ("Mantener abdomen abierto sin compresas durante seis horas esperando coagulación espontánea", False, "Dejar el lecho sin compresión agrava la pérdida hemática y la hipotermia."),
                        ("Pinzar en bloque la fascia retroperitoneal presacra hasta que deje de salir sangre", False, "El pinzamiento ciego provoca lesiones vasculares mayores, ureterales y neurológicas."),
                        ("Cerrar piel herméticamente con drenajes succionadores potentes y retirar hemoderivados", False, "La succión activa perpetúa hemorragia en coagulopatía y puede causar síndrome compartimental abdominal."),
                        ("Efectuar empaquetamiento pélvico firme con compresas radio-opacas, cierre temporal abdominal y estabilización en UCI para retiro en 24–48 h", True, "Exacto: el control de daños rompe la tríada letal y permite reintervención segura tras recuperar perfusión y coagulación."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Atonía refractaria poscesárea con evolución a coagulopatía",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes una cesárea iterativa en paciente de 34 años. Tras la extracción placentaria notas flacidez uterina total, pérdida cuantificada de 1,300 mL en 15 minutos, presión arterial 86/52 mmHg y frecuencia cardíaca 124 lpm. Recibe oxitocina 20 UI/1,000 mL IV lenta y masaje sin respuesta. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {"t": "Aplicar bolo directo de 20 UI de oxitocina IV en cinco segundos y esperar una hora antes de revaluar", "ok": False, "ir": "n1", "fb": "Error crítico: el bolo IV rápido desencadena colapso tensional y demorar la escalada en sangrado activo precipita choque grave."},
                            {"t": "Activar protocolo de hemorragia masiva, infundir ácido tranexámico 1 g IV en 10 min, uterotónicos de segunda línea, calentar líquidos, pedir sangre 1:1:1 y descartar restos o desgarros", "ok": True, "ir": "n2", "fb": "Conducta sobresaliente: aplicas paquete OMS/FIGO/ICM 2025, evidencia WOMAN y reanimación temprana coordinada."},
                            {"t": "Cerrar la histerotomía rápidamente para ver si la compresión de la pared abdominal detiene el sangrado", "ok": False, "ir": "n1", "fb": "Cerrar sin controlar atonía solo oculta el hemoperitoneo y retrasa el control hemostático."},
                        ],
                    },
                    "n2": {
                        "texto": "La cavidad está vacía y sin rotura. El sangrado alcanza 2,000 mL pese a segunda línea médica. Exteriorizas el útero y la compresión bimanual frena casi por completo el flujo vaginal. La histerotomía sigue abierta. ¿Cuál es el mejor paso quirúrgico ahora?",
                        "opciones": [
                            {"t": "Ejecutar sutura compresiva de B-Lynch con sutura absorbible calibre 1 (y ligadura de arterias uterinas de O'Leary si persiste rezume)", "ok": True, "ir": "n3", "fb": "Excelente criterio: prueba bimanual positiva e histerotomía abierta son el escenario ideal para B-Lynch más desvascularización inicial si requiere."},
                            {"t": "Colocar exclusivamente un paquete vaginal superficial de gasas secas sin suturar el útero", "ok": False, "ir": "n2", "fb": "El taponamiento vaginal superficial oculta hemorragia intracavitaria y no trata la atonía."},
                            {"t": "Trasladar a la paciente inestable a sala de tomografía para angiografía diagnóstica", "ok": False, "ir": "n2", "fb": "Nunca se traslada a imagen a una paciente con choque hemorrágico activo no estabilizado."},
                        ],
                    },
                    "n3": {
                        "texto": "Veinte minutos después se reanuda hemorragia masiva (>3,000 mL), pH 7.15, temperatura 34.6 °C y fibrinógeno de 105 mg/dL. Procedes a histerectomía obstétrica urgente; al ligar pedículos uterinos persiste rezume venoso difuso en toda la pelvis. ¿Cómo completas la cirugía?",
                        "opciones": [
                            {"t": "Pinzar profundamente el retroperitoneo presacro sin aislar estructuras hasta detener el rezume", "ok": False, "ir": "n3", "fb": "Pinzar a ciegas en pelvis profunda produce lesiones ureterales y venosas ilíacas mortales."},
                            {"t": "Aplicar únicamente solución salina fría y cerrar definitivamente la pared abdominal", "ok": False, "ir": "n3", "fb": "Agravará la hipotermia, la coagulopatía y provocará muerte por sangrado oculto posoperatorio."},
                            {"t": "Administrar crioprecipitados, calcio IV y segunda dosis de ácido tranexámico, realizar empaquetamiento pélvico firme con compresas radio-opacas, cierre abdominal temporal y traslado a UCI para reevaluación en 24–48 h", "ok": True, "ir": "fin", "fb": "Dominio de control de daños: priorizas fisiología sobre anatomía perfecta y rompes la tríada letal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Resolviste exitosamente una hemorragia obstétrica masiva refractaria integrando disparador OMS/FIGO/ICM 2025, evidencia WOMAN, suturas compresivas, histerectomía obstétrica y empaquetamiento pélvico de control de daños.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO/FIGO/ICM Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://iris.who.int/"},
                {"nombre": "WOMAN Trial Collaborators — Effect of early tranexamic acid administration on mortality in post-partum haemorrhage (Lancet)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28456509/"},
                {"nombre": "ACOG Practice Bulletin No. 183 — Postpartum Hemorrhage", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28937571/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b6-uci-obstetrica-emergencias",
            "numero": 2,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Manejo en UCI obstétrica (enfoque del ginecoobstetra)",
            "subtitulo": "Fisiología crítica materna, choque séptico obstétrico según SMFM Consult Series 47, embolia de líquido amniótico, hígado graso agudo del embarazo con criterios de Swansea, miocardiopatía periparto y ajuste renal de sulfato de magnesio",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmos de unidad de cuidados intensivos obstétricos: sepsis SMFM 47 (bolo 1–2 L, antibióticos <1 h, norepinefrina), embolia de líquido amniótico, hígado graso agudo (Swansea), miocardiopatía periparto (ESC/HFA) y ajuste renal de MgSO4",
            "preguntaInicial": "Ingresa a terapia intensiva obstétrica una primigesta de 35+2 semanas con ictericia, hipoglucemia de 42 mg/dL, vómito incoercible, transaminasas de 410 UI/L y coagulopatía sin hipertensión arterial; al mismo tiempo, en la cama contigua, una puérpera desarrolla disnea súbita e hipotensión grave con lactato de 4.2 mmol/L. ¿Cómo diferencias hígado graso agudo, síndrome HELLP, sepsis obstétrica y embolia de líquido amniótico para dirigir la conducta salvadora?",
            "resumen": {
                "intro": "El ginecoobstetra de tercer año que lidera o co-dirige pacientes en terapia intensiva requiere dominar los cuatro síndromes obstétricos de mayor letalidad no hemorrágica: choque séptico, embolia de líquido amniótico, hígado graso agudo del embarazo y miocardiopatía periparto. Dado que las adaptaciones cardiovasculares, respiratorias y hematológicas de la gestación modifican valores normales de gasometría, creatinina y frecuencia cardíaca, aplicar ciegamente parámetros del adulto no gestante retrasa diagnósticos críticos o provoca sobrecarga hídrica mortal. La coordinación temprana entre obstetricia, medicina crítica, anestesiología y neonatología define la supervivencia del binomio.",
                "secciones": [
                    {
                        "titulo": "Fisiología crítica materna, criterios de ingreso a UCI y monitoreo invasivo",
                        "rotulos": [
                            "Adaptaciones fisiológicas que confunden al clínico",
                            "Criterios obstétricos de escalamiento a UCI",
                            "Monitoreo dinámico y metas de perfusión",
                            "Ventilación protectora y oxigenación materna",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b6-svg-uci-obstetrica",
                            "Síndromes críticos en UCI obstétrica: sepsis SMFM 47, embolia de líquido amniótico, hígado graso agudo (Swansea) y miocardiopatía periparto (ESC/HFA).",
                        ),
                        "puntos": [
                            "Durante el embarazo normal existe alcalosis respiratoria compensada con presión parcial de dióxido de carbono entre 28 y 32 milímetros de mercurio; por tanto, un valor aparentemente normal de 40 milímetros de mercurio en una gestante taquipneica anuncia fatiga muscular y fallo respiratorio inminente. Asimismo, el gasto cardíaco se incrementa casi 50 %, la creatinina sérica baja a 0.4–0.6 miligramos por decilitro y la presión coloidosmótica disminuye, favoreciendo edema agudo pulmonar ante exceso hídrico.",
                            "Las indicaciones principales de ingreso a unidad de cuidados intensivos obstétricos comprenden inestabilidad hemodinámica que requiere vasopresores, insuficiencia respiratoria hipoxémica o necesidad de ventilación mecánica, transfusión masiva, coagulación intravascular diseminada, falla renal aguda con oliguria persistente, hipertensión grave refractaria con edema pulmonar o encefalopatía, y disfunción neurológica aguda. El traslado oportuno supera al rescate tardío tras paro cardíaco.",
                            "El monitoreo incluye línea arterial continua cuando se emplean vasopresores o titulaciones antihipertensivas intravenosas intensivas, sonda vesical para diuresis horaria estricta (meta mayor o igual a 0.5 mililitros por kilogramo por hora), gasometrías seriadas y ecocardiografía en el punto de atención. Esta última diferencia de manera inmediata choque hipovolémico, falla ventricular derecha aguda, taponamiento cardíaco o disfunción sistólica biventricular antes de administrar bolos repetidos.",
                            "Cuando se requiere ventilación mecánica invasiva se busca saturación arterial periférica mayor o igual a 95 % para preservar la transferencia placentaria de oxígeno, manteniendo ventilación protectora (volumen corriente de 6 mililitros por kilogramo de peso corporal predicho y presión meseta menor de 30 centímetros de agua), evitando tanto hipocapnia extrema (que induce vasoconstricción uterina) como acidosis respiratoria grave que dificulte la descarga fetal de dióxido de carbono.",
                        ],
                    },
                    {
                        "titulo": "Sepsis y choque séptico obstétrico según SMFM Consult Series 47",
                        "rotulos": [
                            "Reconocimiento por disfunción orgánica",
                            "Primera hora: cultivos, lactato y antimicrobianos",
                            "Bolo de cristaloides 1–2 L y norepinefrina",
                            "Control del foco y criterio sobre el parto",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Evaluación sistemática de sepsis y disfunción orgánica múltiple: escalas de alarma, paquete inicial de estabilización y vigilancia de perfusión tisular en estado crítico.",
                        ),
                        "puntos": [
                            "La guía SMFM Consult Series 47 subraya que la sepsis obstétrica se identifica por disfunción orgánica aguda secundaria a infección —taquipnea, hipotensión, confusión, oliguria, trombocitopenia, hiperbilirrubinemia o elevación de creatinina por arriba de 1.1 miligramos por decilitro— incluso en ausencia de fiebre. Las etiologías más frecuentes son pielonefritis aguda, corioamnionitis o triple I, endometritis posparto, neumonía grave e infección necrotizante de tejidos blandos.",
                            "Durante la primera hora se obtienen hemocultivos periféricos y cultivos dirigidos (orina, endometrio, líquido amniótico o herida), lactato sérico, pruebas de coagulación y panel hepatorrenal, sin postergar el antibiótico empírico intravenoso de amplio espectro por esperar estudios. Cada hora de demora antimicrobiana tras instaurarse choque séptico eleva de modo dramático la mortalidad materna. Si se emplea gentamicina y la tasa de filtrado glomerular es menor a 30 mililitros por minuto, debe ajustarse el intervalo por niveles o evitarse salvo indicación vital.",
                            "A diferencia de esquemas rígidos de 30 mililitros por kilogramo en población general, SMFM 47 recomienda un bolo inicial prudente de uno a dos litros de cristaloide intravenoso con reevaluación hemodinámica y auscultación pulmonar estrecha para evitar edema agudo pulmonar, particularmente si coexiste preeclampsia o cardiopatía. Si la presión arterial media persiste menor de 65 milímetros de mercurio o continúa la hipoperfusión, la norepinefrina es el vasopresor de primera línea.",
                            "El tratamiento fracasa si el foco infeccioso no se controla rápidamente: drenaje de absceso pélvico o renal, evacuación uterina en aborto séptico o corioamnionitis, desbridamiento urgente en fascitis necrotizante e histerectomía en endometritis gangrenosa refractaria. En la gestante con feto viable, SMFM enfatiza que la presencia aislada de sepsis no obliga a cesárea inmediata; el nacimiento responde a indicaciones obstétricas o deterioro infeccioso cuyo foco es intrauterino.",
                        ],
                    },
                    {
                        "titulo": "Embolia de líquido amniótico: fisiopatología, criterios diagnósticos y soporte vital",
                        "rotulos": [
                            "Presentación bifásica fulminante",
                            "Cuatro criterios diagnósticos de consenso",
                            "Soporte cardiovascular e inotrópicos de rescate",
                            "Control de coagulopatía masiva y exclusiones",
                        ],
                        "puntos": [
                            "La embolia de líquido amniótico es una reacción anafilactoide e inmunomediada impredecible ante el paso de antígenos fetales o amnióticos a la circulación materna, no una simple obstrucción mecánica. Evoluciona clásicamente en dos fases: una inicial de vasoespasmo pulmonar intenso con hipertensión pulmonar aguda, falla ventricular derecha, hipoxemia severa y paro cardíaco; seguida en sobrevivientes por falla ventricular izquierda, edema pulmonar no cardiogénico y coagulopatía de consumo fulminante.",
                            "Al carecer de prueba de laboratorio confirmatoria específica, el diagnóstico es clínico por exclusión conforme a los criterios de consenso SMFM/Clark: aparición súbita de colapso cardiorrespiratorio o hipotensión con hipoxemia, coagulación intravascular diseminada manifiesta precozmente, inicio durante el trabajo de parto, cesárea o primeros treinta minutos posparto, y ausencia de fiebre u otra explicación clínica equivalente como hemorragia masiva o anafilaxia farmacológica.",
                            "No existe antídoto específico; el éxito radica en reanimación cardiopulmonar inmediata de alta calidad, oxigenación agresiva, estabilización de la poscarga del ventrículo derecho y evitación estricta de sobrecarga hídrica que dilata el ventrículo derecho y comprime el izquierdo. Si la ecocardiografía confirma cor pulmonale agudo refractario, se valora uso de inodilatadores o vasoconstrictores pulmonares inhalados (como milrinona o óxido nítrico inhalado) junto con soporte circulatorio avanzado.",
                            "Casi simultáneamente aparece hemorragia incoercible por coagulación intravascular diseminada con consumo extremo de fibrinógeno. Debe activarse el protocolo de transfusión masiva 1:1:1 con reposición precoz de crioprecipitados, plaquetas y ácido tranexámico, mientras el ginecoobstetra ejecuta control hemostático uterino o cesárea perimortem antes del minuto cinco en caso de paro cardíaco sin pulso en gestante mayor o igual a 20 semanas.",
                        ],
                    },
                    {
                        "titulo": "Hígado graso agudo del embarazo, criterios de Swansea y diferencia con HELLP",
                        "rotulos": [
                            "Fisiopatología mitocondrial y déficit LCHAD",
                            "Criterios diagnósticos de Swansea (>=6)",
                            "Claves diferenciales frente a síndrome HELLP",
                            "Interrupción inmediata y vigilancia posparto",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Espectro crítico hipertensivo y hepático del embarazo: criterios comparativos de preeclampsia con datos de severidad, síndrome HELLP y señales de falla orgánica materna.",
                        ),
                        "puntos": [
                            "El hígado graso agudo del embarazo es una emergencia metabólica rara del tercer trimestre vinculada a defectos en la beta-oxidación mitocondrial de ácidos grasos fetales (principalmente deficiencia de la deshidrogenasa de 3-hidroxiacil-CoA de cadena larga). La infiltración grasa microvesicular hepática desencadena insuficiencia hepática fulminante con alto riesgo de encefalopatía, coagulopatía grave, hipoglucemia mortal y daño renal agudo si no se resuelve el embarazo con prontitud.",
                            "El diagnóstico se sustenta clínicamente mediante los criterios de Swansea cuando se cumplen seis o más parámetros en ausencia de otra causa: vómito, dolor abdominal, polidipsia/poliuria, encefalopatía, bilirrubina elevada (>0.8 mg/dL), hipoglucemia (<72 mg/dL), leucocitosis (>11,000/mm³), hiperuricemia (>5.7 mg/dL), transaminasas altas (>42 UI/L), hiperamonemia, daño renal (creatinina >1.7 mg/dL), coagulopatía (TP >14 s o TTPa >34 s), ascitis o hígado brillante en ecografía y esteatosis microvesicular en biopsia (rara vez necesaria).",
                            "Diferenciarlo del síndrome HELLP resulta vital para evitar dilaciones: mientras HELLP suele acompañarse de hipertensión grave, proteinuria, hemólisis microangiopática prominente y trombocitopenia severa con glucosa normal, el hígado graso agudo suele cursar con normotensión o elevación leve, hipoglucemia profunda, elevación desproporcionada de bilirrubinas, leucocitosis marcada, polidipsia por diabetes insípida transitoria y coagulopatía temprana con prolongación de tiempos de coagulación.",
                            "La única terapia definitiva es estabilizar primero glucemia (dextrosa intravenosa continua al 10 %), coagulopatía (plasma fresco, crioprecipitados y plaquetas) y estado ácido-base, e interrumpir el embarazo de inmediato por la vía más rápida y segura —preferentemente vaginal si es inminente, o cesárea con anestesia evaluada por riesgo de sangrado neuroaxial—. La recuperación hepática inicia días posparto; casos refractarios requieren evaluación de trasplante hepático.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una primigesta de 36 semanas acude por vómitos, ictericia leve y somnolencia. Registra PA 122/78 mmHg, glucosa 46 mg/dL, leucocitos 19,500/mm³, AST 290 UI/L, bilirrubina total 4.2 mg/dL, creatinina 1.9 mg/dL e INR 2.1. ¿Cuál es el diagnóstico prioritario y la conducta inmediata?",
                            "respuesta": "Hígado graso agudo del embarazo (cumple más de seis criterios de Swansea). Prioridad: corregir de inmediato hipoglucemia con dextrosa intravenosa y coagulopatía con plasma/crioprecipitados, ingresar a UCI, notificar hepatología y neonatología, e interrumpir urgentemente el embarazo una vez estabilizada.",
                        },
                    },
                    {
                        "titulo": "Miocardiopatía periparto: diagnóstico ecocardiográfico y manejo ESC/HFA",
                        "rotulos": [
                            "Ventana temporal y exclusión obligatoria",
                            "Ecocardiografía, biomarcadores y signos de choque",
                            "Esquema farmacológico seguro gestante frente a posparto",
                            "Bromocriptina y riesgo tromboembólico asociado",
                        ],
                        "puntos": [
                            "La miocardiopatía periparto es una insuficiencia cardíaca idiopática con fracción de eyección ventricular izquierda reducida (habitualmente menor al 45 %) que debuta hacia el final del embarazo o en los primeros meses posteriores al parto, sin evidencia de cardiopatía estructural previa ni otra causa identificable. El clínico debe distinguir disnea fisiológica del tercer trimestre de ortopnea súbita, disnea paroxística nocturna, estertores bibasales, taquicardia sostenida y edema agudo.",
                            "La sospecha obliga a solicitar electrocardiograma, radiografía de tórax, péptidos natriuréticos (BNP o NT-proBNP, normalmente bajos en gestación sana) y ecocardiografía transtorácica urgente. Esta última confirma dilatación o hipocinesia ventricular izquierda, mide la fracción de eyección, descarta cardiopatía valvular oculta, trombos intracavitarios o preeclampsia severa aislada, y orienta el soporte hemodinámico si la paciente cursa con choque cardiogénico.",
                            "Durante la gestación se evita estrictamente el uso de IECA, ARA2, inhibidores de neprilisina y antagonistas del receptor de mineralocorticoides por fetotoxicidad; se emplean diuréticos de asa para congestión, betabloqueadores selectivos (metoprolol) sin choque y combinación de hidralazina más nitratos para reducción de poscarga. Tras el nacimiento, la lactancia se evalúa individualmente y se optimiza el tratamiento completo de insuficiencia cardíaca según guías ESC/HFA.",
                            "La fisiopatología involucra la fragmentación oxidativa de la prolactina en un péptido de 16 kDa antiangiogénico y cardiotóxico. Por ello, la posición ESC/HFA 2019 respalda considerar bromocriptina adyuvante (siguiendo el esquema BOARD: bromocriptina, oxígeno/ventilación, anticoagulación, relajación/vasodilatadores y diuréticos) especialmente en formas graves con fracción de eyección muy reducida o choque cardiogénico, siempre acompañada de tromboprofilaxis con heparina por riesgo protrombótico.",
                        ],
                    },
                    {
                        "titulo": "Lesión renal aguda, ajuste de sulfato de magnesio e hipertensión refractaria",
                        "rotulos": [
                            "Causas prerrenales, intrínsecas y microangiopatías",
                            "Ajuste renal estricto de sulfato de magnesio",
                            "Antihipertensivos agudos según ACOG CO 767",
                            "Consejería futura y coordinación multidisciplinaria",
                        ],
                        "puntos": [
                            "La lesión renal aguda en UCI obstétrica suele reflejar hipoperfusión por hemorragia masiva, choque séptico, necrosis tubular aguda o microangiopatías trombóticas como preeclampsia grave, síndrome HELLP, hígado graso agudo o síndrome urémico hemolítico atípico. Como la filtración glomerular normal se incrementa en el embarazo, una creatinina de 1.1 a 1.2 miligramos por decilitro ya traduce disfunción renal significativa que amerita investigación etiológica inmediata.",
                            "El sulfato de magnesio se excreta exclusivamente por vía renal, por lo que una lesión aguda desencadena toxicidad neuromuscular y paro cardiorrespiratorio rápidamente. La dosis de impregnación (cuatro a seis gramos intravenosos en quince a veinte minutos) no se modifica; sin embargo, ante creatinina mayor a 1.1 miligramos por decilitro o uresis menor a 30 mililitros por hora, el mantenimiento se reduce a un gramo por hora o se suspende, vigilando reflejos patelares, frecuencia respiratoria mayor o igual a doce y magnesio sérico.",
                            "Ante hipertensión grave aguda sostenida (mayor o igual a 160/110 milímetros de mercurio), ACOG Committee Opinion 767 establece iniciar en los primeros treinta a sesenta minutos labetalol intravenoso en escalada (20, luego 40 y 80 miligramos cada diez minutos, máximo acumulado 300 miligramos), hidralazina intravenosa (5 a 10 miligramos cada veinte minutos, cambiando si no cede tras 20 miligramos) o nifedipino oral de liberación inmediata.",
                            "Cuando existe intoxicación por magnesio manifestada por abolición de reflejos, depresión respiratoria o bradicardia, se suspende de inmediato la infusión y se administra gluconato de calcio al 10 % (un gramo, equivalente a diez mililitros intravenosos lentos en tres a diez minutos) preparando ventilación asistida. Finalmente, antes del egreso de UCI se documenta consejería reproductiva y riesgo de recurrencia futura (elevado en miocardiopatía periparto y en portadoras de mutación LCHAD).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferencial rápido en UCI obstétrica",
                    "columnas": ["Entidad crítica", "Datos pivote diagnósticos", "Intervención salvadora prioritaria"],
                    "filas": [
                        ["Choque séptico (SMFM 47)", "Disfunción orgánica ± fiebre, lactato alto", "Antibiótico <1 h, bolo 1–2 L, norepinefrina, control de foco"],
                        ["Embolia líquido amniótico", "Colapso agudo, hipoxemia y CID en parto/cesárea", "RCP alta calidad, soporte VD, transfusión masiva 1:1:1"],
                        ["Hígado graso (Swansea)", "Vómito, ictericia, hipoglucemia grave, >=6 criterios", "Dextrosa IV, corregir coagulopatía y parto urgente"],
                        ["Miocardiopatía periparto", "Ortopnea, congestión, FEVI <45 % fin/posparto", "Manejo IC seguro, anticoagular y valorar bromocriptina"],
                        ["Toxicidad por MgSO4", "Cr >1.1 o diuresis <30 mL/h, arreflexia, bradipnea", "Suspender Mg, gluconato de calcio 10 % 1 g IV lento"],
                    ],
                },
                "banderas_rojas": [
                    "Interpretar una PaCO2 de 40 mmHg en una embarazada taquipneica como gasometría normal cuando anuncia fallo respiratorio inminente.",
                    "Retrasar antibióticos intravenosos en sospecha de choque séptico obstétrico por esperar cultivos o porque la paciente no presenta fiebre.",
                    "Mantener sulfato de magnesio a 2 g/h en una paciente con creatinina >1.1 mg/dL o diuresis <30 mL/h sin ajustar a 1 g/h ni suspender.",
                    "Confundir hígado graso agudo con gastritis o HELLP clásico pasando por alto hipoglucemia grave e INR prolongado.",
                    "Prescribir IECA, ARA2 o antagonistas de mineralocorticoides en una gestante con insuficiencia cardíaca por miocardiopatía periparto.",
                ],
                "perlas": [
                    "En sepsis obstétrica, SMFM 47 prioriza bolo prudente de 1–2 L de cristaloides con vigilancia pulmonar y norepinefrina como vasopresor de primera línea.",
                    "La embolia de líquido amniótico no tiene laboratorio patognomónico: se sospecha ante colapso brusco más CID fulminante durante parto, cesárea o 30 min posparto.",
                    "La hipoglucemia profunda y la leucocitosis marcada diferencian clásicamente al hígado graso agudo (Swansea >=6) del síndrome HELLP típico.",
                    "Ante toxicidad por sulfato de magnesio no esperes el reporte de laboratorio: detén la infusión e infunde gluconato de calcio al 10 % (1 g IV lento).",
                    "La bromocriptina en miocardiopatía periparto según ESC/HFA siempre debe acompañarse de profilaxis anticoagulante con heparina por riesgo de trombosis.",
                    "Usa gentamicina con extrema cautela y ajuste de intervalo si la TFG es <30 mL/min; evita su uso salvo indicación vital sin alternativa segura.",
                ],
            },
            "guion": {
                "entrada": "Pasamos al segundo tema del bloque seis de R3: el manejo en UCI obstétrica desde la perspectiva del ginecoobstetra. Integraremos los cuatro grandes síndromes críticos no hemorrágicos junto con la vigilancia renal y antihipertensiva.",
                "puentes": [
                    "Arranquemos con la fisiología crítica materna y los valores normales modificados que evitan errores de interpretación en UCI.",
                    "Revisemos la sepsis y el choque séptico obstétrico bajo la guía SMFM Consult Series 47.",
                    "Analicemos la embolia de líquido amniótico: sus dos fases hemodinámicas y los criterios diagnósticos de consenso.",
                    "Distingamos con precisión el hígado graso agudo del embarazo usando los criterios de Swansea frente al síndrome HELLP.",
                    "Revisemos la miocardiopatía periparto según la posición europea ESC/HFA y el esquema BOARD.",
                    "Cerremos con la lesión renal aguda, el ajuste estricto del sulfato de magnesio y el tratamiento antihipertensivo agudo.",
                ],
                "cierre": "Cuando pienses en terapia intensiva obstétrica, interpreta cada cifra con fisiología gestacional y actúa antes de que la reserva materna colapse.",
            },
            "tarjetas": [
                card("En una gestante taquipneica ingresada a UCI obstétrica, ¿por qué una PaCO2 de 40 mmHg constituye una bandera roja extrema?", "Porque el embarazo normal mantiene alcalosis respiratoria compensada con PaCO2 de 28–32 mmHg; alcanzar 40 mmHg indica fatiga muscular respiratoria grave y riesgo inminente de paro respiratorio."),
                card("En choque séptico obstétrico refractario a un bolo inicial de 1–2 L de cristaloides según SMFM 47, ¿cuál es el vasopresor de primera elección?", "Norepinefrina intravenosa para mantener una presión arterial media >=65 mmHg, evitando sobrecarga excesiva de líquidos que predisponga a edema agudo pulmonar."),
                card("¿Cuáles son los cuatro criterios diagnósticos clínicos de consenso (SMFM/Clark) para embolia de líquido amniótico?", "Colapso cardiorrespiratorio súbito o hipotensión con hipoxemia, coagulación intravascular diseminada temprana, aparición durante parto/cesárea o primeros 30 min posparto, y ausencia de fiebre u otra causa explicable."),
                card("¿Cuál es la fisiopatología metabólica fetal asociada clásicamente con el hígado graso agudo del embarazo en el tercer trimestre?", "Defectos en la beta-oxidación mitocondrial de ácidos grasos, destacando la deficiencia fetal de la deshidrogenasa de 3-hidroxiacil-CoA de cadena larga (LCHAD)."),
                card("¿Cuántos criterios de Swansea se requieren para diagnosticar hígado graso agudo del embarazo y qué dato metabólico lo separa del HELLP?", "Se requieren seis o más criterios de Swansea en ausencia de otra etiología; la hipoglucemia grave (<72 mg/dL), leucocitosis elevada e INR prolongado sin hipertensión severa distinguen típicamente al hígado graso del HELLP."),
                card("¿Qué fármacos estándar de insuficiencia cardíaca están estrictamente contraindicados durante el embarazo en miocardiopatía periparto?", "Inhibidores de la enzima convertidora de angiotensina (IECA), antagonistas de receptores de angiotensina II (ARA2), inhibidores de neprilisina y antagonistas de mineralocorticoides por fetotoxicidad."),
                card("En miocardiopatía periparto grave según la posición ESC/HFA 2019, ¿qué intervención adyuvante bloquea la cascada de prolactina y qué profilaxis exige?", "Bromocriptina adyuvante (esquema BOARD), siempre acompañada de anticoagulación profiláctica con heparina por incremento del riesgo tromboembólico."),
                card("¿Qué valor umbral de creatinina sérica o uresis obliga a reducir el sulfato de magnesio de mantenimiento a 1 g/h o suspenderlo?", "Creatinina sérica >1.1 mg/dL o uresis <30 mL/h; se mantiene vigilancia estrecha de reflejos patelares, frecuencia respiratoria >=12/min y magnesio sérico."),
                card("¿Cuál es el antídoto específico, concentración y velocidad de administración ante intoxicación grave por sulfato de magnesio?", "Gluconato de calcio al 10 %, 1 gramo (10 mL) intravenoso lento en 3 a 10 minutos, suspendiendo simultáneamente el sulfato de magnesio y asegurando soporte ventilatorio."),
                card("¿Qué escalada intravenosa de labetalol indica ACOG Committee Opinion 767 para urgencia hipertensiva aguda >=160/110 mmHg en embarazo?", "20 mg IV inicial, seguido de 40 mg y luego 80 mg IV cada 10 minutos según respuesta, sin superar una dosis acumulada máxima de 300 mg."),
                card("En una gestante con sepsis grave y feto viable, ¿la sepsis por sí sola constituye indicación automática de cesárea inmediata según SMFM 47?", "No; la decisión de interrumpir el embarazo depende de indicaciones obstétricas habituales o de si el propio útero representa el foco infeccioso incontrolable (por ejemplo, corioamnionitis)."),
                card("¿Qué precaución renal exige la gentamicina cuando se prescribe en infecciones obstétricas complicadas con lesión renal aguda?", "Ajustar el intervalo según tasa de filtrado glomerular y niveles séricos, y evitarla si la TFG es <30 mL/min salvo indicación vital sin alternativa segura."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Ingresa a UCI obstétrica una embarazada de 32 semanas con neumonía, frecuencia respiratoria de 34 por minuto, pH 7.36 y PaCO2 de 41 mmHg. ¿Cuál es la interpretación fisiológica correcta?",
                    [
                        ("Gasometría completamente normal por pH en rango fisiológico; mantener solo oxígeno por puntas", False, "En embarazo la PaCO2 normal es 28–32 mmHg; normalizarla en una gestante taquipneica traduce claudicación respiratoria."),
                        ("Alcalosis respiratoria benigna habitual del tercer trimestre", False, "La PaCO2 de 41 mmHg indica retención relativa de dióxido de carbono y pérdida de la compensación hiperventilatoria."),
                        ("Retención relativa de CO2 que advierte fatiga respiratoria grave e intubación endotraqueal inminente", True, "Exacto: en gestación una PaCO2 >=40 mmHg con taquipnea es signo ominoso de fallo ventilatorio próximo."),
                        ("Intoxicación segura por exceso de oxígeno suplementario", False, "No es el mecanismo esperado en neumonía hipoxémica de una gestante joven."),
                    ],
                ),
                preg(
                    2,
                    "Una puérpera presenta hipotensión de 78/44 mmHg, lactato 4.5 mmol/L y sospecha de endometritis séptica sin fiebre elevada. De acuerdo con SMFM Consult Series 47, ¿qué acción es prioritaria en la primera hora?",
                    [
                        ("Esperar resultado de hemocultivos a las 48 horas antes de iniciar antibióticos", False, "Cada hora de retraso antimicrobiano en choque séptico incrementa drásticamente la mortalidad materna."),
                        ("Tomar cultivos y lactato, iniciar antibióticos empíricos IV en menos de 1 hora, bolo prudente de 1–2 L de cristaloides y norepinefrina si persiste hipotensión", True, "Correcto: cumple puntualmente la guía SMFM 47 evitando además sobrecarga excesiva de líquidos."),
                        ("Administrar 30 mL/kg en diez minutos de manera obligatoria sin revaluar pulmones", False, "SMFM 47 desaconseja bolos rígidos masivos sin reevaluación por alto riesgo de edema agudo pulmonar obstétrico."),
                        ("Posponer toda intervención porque la temperatura es de 37.3 °C", False, "La sepsis obstétrica se sospecha por disfunción orgánica e hipoperfusión incluso sin fiebre."),
                    ],
                ),
                preg(
                    3,
                    "Durante una cesárea electiva una paciente presenta súbitamente agitación, desaturación de 68 %, hipotensión grave seguida de paro cardíaco y sangrado difuso no coagulable por el lecho quirúrgico. ¿Cuál es la primera sospecha diagnóstica?",
                    [
                        ("Hígado graso agudo del embarazo de debut intraoperatorio", False, "El hígado graso evoluciona en días con pródromos digestivos e hipoglucemia, no como colapso fulminante instantáneo durante extracción."),
                        ("Miocardiopatía periparto compensada de bajo riesgo", False, "La miocardiopatía periparto suele presentar congestión progresiva, no coagulopatía intravascular súbita intraoperatoria."),
                        ("Embolia de líquido amniótico con falla ventricular derecha aguda y coagulación intravascular diseminada", True, "Exacto: cumple la tríada clásica intraoperatoria de hipoxemia grave, colapso hemodinámico y CID fulminante."),
                        ("Hipoglucemia leve por ayuno prolongado prequirúrgico", False, "La hipoglucemia por ayuno jamás induce CID fulminante ni hipertensión pulmonar aguda."),
                    ],
                ),
                preg(
                    4,
                    "Una gestante de 35+4 semanas consulta por náuseas intensas, malestar general, polidipsia e ictericia discreta. Tiene PA 118/76 mmHg, glucosa 44 mg/dL, leucocitos 21,000/mm³, AST 320 UI/L, bilirrubina 4.8 mg/dL, creatinina 1.9 mg/dL y TP 19 s. ¿Qué entidad cumple criterios diagnósticos?",
                    [
                        ("Hígado graso agudo del embarazo diagnosticado mediante criterios de Swansea", True, "Correcto: reúne al menos siete criterios de Swansea (vómito, polidipsia, hipoglucemia, leucocitosis, AST alta, bilirrubina elevada, creatinina y coagulopatía)."),
                        ("Colestasis intrahepática benigna del embarazo susceptible de manejo ambulatorio", False, "La colestasis cursa con prurito y ácidos biliares altos, nunca con hipoglucemia grave, leucocitosis intensa ni coagulopatía."),
                        ("Hiperémesis gravídica tardía con hidratación oral en casa", False, "La hiperémesis no genera falla hepatorrenal aguda ni INR prolongado en el tercer trimestre."),
                        ("Colelitiasis asintomática incidental", False, "No explica coagulopatía, falla renal ni hipoglucemia profunda."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál hallazgo diferencia de forma más confiable al hígado graso agudo del embarazo del síndrome HELLP clásico?",
                    [
                        ("Presencia obligatoria de presión arterial mayor a 180/120 mmHg", False, "La hipertensión severa es mucho más típica de HELLP; el hígado graso suele cursar normotenso o con elevación leve."),
                        ("Hipoglucemia profunda, leucocitosis marcada y coagulopatía temprana con prolongación de tiempos de coagulación", True, "Exacto: el daño hepatocelular microvesicular compromete gluconeogénesis y síntesis de factores precozmente."),
                        ("Ausencia total de náuseas y elevación exclusiva de fosfatasa alcalina", False, "Las náuseas y vómitos son pródromos cardinales del hígado graso agudo."),
                        ("Mejoría espontánea al esperar dos semanas de maduración fetal", False, "La conducta expectante en hígado graso agudo conduce rápidamente a falla multiorgánica y muerte materna."),
                    ],
                ),
                preg(
                    6,
                    "En una mujer de 34 semanas diagnosticada con miocardiopatía periparto (FEVI 32 %), ¿qué combinación terapéutica es segura durante la gestación?",
                    [
                        ("Enalapril más espironolactona en dosis plenas", False, "Ambos están contraindicados durante el embarazo por fetotoxicidad renal y malformaciones."),
                        ("Losartán más sacubitrilo-valsartán", False, "Los ARA2 e inhibidores de neprilisina están estrictamente prohibidos en el embarazo."),
                        ("Únicamente sulfato de magnesio en infusión continua prolongada", False, "El magnesio no es tratamiento de insuficiencia cardíaca por disfunción sistólica."),
                        ("Diurético de asa si hay congestión, betabloqueador selectivo (metoprolol) e hidralazina con nitratos", True, "Correcto: reduce congestión y poscarga sin exponer al feto a fármacos teratógenos o fetotóxicos."),
                    ],
                ),
                preg(
                    7,
                    "Según la posición ESC/HFA 2019 en miocardiopatía periparto grave con fracción de eyección muy disminuida, ¿qué precaución acompaña obligatoriamente el uso de bromocriptina?",
                    [
                        ("Suspender toda tromboprofilaxis para evitar sangrado posparto", False, "La bromocriptina aumenta el riesgo de trombosis arterial y venosa; suspender anticoagulación es peligroso."),
                        ("Administrar anticoagulación profiláctica con heparina concomitante", True, "Exacto: el esquema BOARD exige anticoagulación junto con bromocriptina por riesgo protrombótico significativo."),
                        ("Administrar ergometrina intramuscular diaria para evitar atonía", False, "La ergometrina produce vasoespasmo coronario y sobrecarga aguda del ventrículo izquierdo."),
                        ("Restringir totalmente la monitorización ecocardiográfica por seis meses", False, "Se requiere vigilancia seriada estrecha de recuperación de la fracción de eyección."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente con preeclampsia grave recibe sulfato de magnesio a 2 g/h. Su creatinina sube de 0.7 a 1.6 mg/dL, la uresis baja a 18 mL/h, tiene reflejos patelares ausentes y frecuencia respiratoria de 10 por minuto. ¿Qué ordenas al instante?",
                    [
                        ("Duplicar el sulfato de magnesio a 4 g/h para prevenir eclampsia inminente", False, "Duplicar la dosis provocará paro cardiorrespiratorio inmediato por toxicidad grave."),
                        ("Continuar igual y solicitar magnesio sérico para revisar mañana", False, "Los signos clínicos de toxicidad (arreflexia y bradipnea) exigen rescate inmediato sin esperar laboratorio."),
                        ("Suspender el sulfato de magnesio, infundir gluconato de calcio al 10 % (1 g IV lento) y preparar asistencia ventilatoria", True, "Exacto: el gluconato de calcio antagoniza rápidamente el bloqueo neuromuscular y cardíaco por hipermagnesemia."),
                        ("Infundir furosemida en bolo único sin detener la infusión de magnesio", False, "No revierte el bloqueo neuromuscular agudo ni protege la vía aérea."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Choque séptico e insuficiencia hepatorrenal aguda en UCI obstétrica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a UCI una secundigesta de 34+6 semanas con escalofríos, presión arterial 80/48 mmHg, frecuencia cardíaca 128 lpm, uresis de 15 mL/h, creatinina 1.5 mg/dL y lactato 3.9 mmol/L por pielonefritis complicada. Su temperatura axilar es de 37.5 °C. ¿Cuál es la primera orden?",
                        "opciones": [
                            {"t": "Activar protocolo SMFM 47: hemocultivos y urocultivo, antibióticos IV de amplio espectro en <1 h (evitando gentamicina salvo indicación vital por TFG baja), bolo inicial 1–2 L de cristaloides y norepinefrina si no remonta PAM >=65 mmHg", "ok": True, "ir": "n2", "fb": "Ejecución exacta: reconoces sepsis por disfunción orgánica pese a escasa fiebre y proteges función renal evitando aminoglucósidos."},
                            {"t": "Retrasar antibióticos seis horas hasta tener fiebre mayor a 38.5 °C y resultado de urocultivo", "ok": False, "ir": "n1", "fb": "Error mortal: la sepsis obstétrica puede no cursar con fiebre y cada hora sin antibiótico dispara mortalidad."},
                            {"t": "Realizar cesárea inmediata de emergencia únicamente por diagnóstico de pielonefritis séptica", "ok": False, "ir": "n1", "fb": "SMFM 47 indica que la sepsis extrauterina no es por sí sola indicación de interrupción quirúrgica inmediata."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras dos horas, la presión arterial media se estabiliza en 68 mmHg con norepinefrina baja, pero desarrolla hipertensión refleja y luego preeclampsia agregada con presión de 166/112 mmHg sostenida. Además mantiene creatinina de 1.5 mg/dL y uresis de 22 mL/h. ¿Cómo manejas la prevención de eclampsia y la crisis hipertensiva?",
                        "opciones": [
                            {"t": "Usar sulfato de magnesio a 2 g/h fijo sin vigilancia renal ni antihipertensivo", "ok": False, "ir": "n2", "fb": "Peligro doble: alto riesgo de hipermagnesemia letal y de evento vascular cerebral hipertensivo."},
                            {"t": "Iniciar labetalol IV escalonado (20–40–80 mg c/10 min) según ACOG CO 767 y ajustar el mantenimiento de MgSO4 a 1 g/h (o suspenderlo) tras impregnación vigilando reflejos, FR y magnesio sérico", "ok": True, "ir": "n3", "fb": "Excelente precisión: controlas la urgencia hipertensiva y ajustas exactamente el MgSO4 a la lesión renal."},
                            {"t": "Indicar enalapril oral y losartán combinado con furosemida para normalizar la presión", "ok": False, "ir": "n2", "fb": "IECA y ARA2 están estrictamente contraindicados durante el embarazo por fetotoxicidad."},
                        ],
                    },
                    "n3": {
                        "texto": "En los estudios de control destacan además náusea persistente, glucosa de 48 mg/dL, leucocitosis de 20,400/mm³, AST 310 UI/L, bilirrubina 4.1 mg/dL e INR 1.9. El embarazo sigue en 35 semanas. ¿Qué sospecha adicional cambia por completo el plan obstétrico?",
                        "opciones": [
                            {"t": "Considerar colestasis benigna y programar cesárea electiva en tres semanas", "ok": False, "ir": "n3", "fb": "Ignorar hipoglucemia grave e INR alto conlleva falla hepática fulminante materna y muerte fetal."},
                            {"t": "Diagnosticar hígado graso agudo del embarazo (Swansea >=6), corregir de inmediato hipoglucemia con dextrosa IV y coagulopatía con plasma/crioprecipitados, y planear interrupción urgente estabilizada", "ok": True, "ir": "fin", "fb": "Brillante integración clínica: identificas una segunda emergencia superpuesta y ejecutas estabilización e interrupción oportuna."},
                            {"t": "Administrar solo omeprazol IV y observar la curva de glucosa en ayuno mañana", "ok": False, "ir": "n3", "fb": "Una hipoglucemia de 48 mg/dL en insuficiencia hepática exige reposición inmediata continua."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje integral en UCI obstétrica: sepsis SMFM 47, cautela renal con gentamicina, ajuste de MgSO4, urgencia hipertensiva ACOG CO 767 y diagnóstico oportuno de hígado graso agudo del embarazo.",
                    },
                },
            },
            "guias": [
                {"nombre": "SMFM Consult Series #47 — Sepsis During Pregnancy and the Puerperium", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30684460/"},
                {"nombre": "SMFM Clinical Guidelines No. 9 (Pacheco et al.) — Amniotic Fluid Embolism: Diagnosis and Management", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26987420/"},
                {"nombre": "HFA/ESC Position Statement (Bauersachs et al.) — Peripartum Cardiomyopathy", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31245852/"},
                {"nombre": "StatPearls / NCBI Bookshelf — Acute Fatty Liver of Pregnancy (Swansea Criteria)", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK559074/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b6-soporte-vital-cesarea-perimortem",
            "numero": 3,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Soporte vital avanzado en la paciente embarazada y cesárea perimortem",
            "subtitulo": "Adaptaciones fisiológicas y anatómicas del paro materno, desplazamiento uterino izquierdo manual, desfibrilación y fármacos ACLS según AHA 2015/2020, causas reversibles obstétricas, histerotomía reanimadora con regla de 4–5 minutos y reanimación neonatal inmediata",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo de paro cardíaco en el embarazo (AHA): desplazamiento uterino izquierdo manual continuo, vía aérea precoz, accesos supradiafragmáticos, desfibrilación segura, causas reversibles obstétricas A–H, incisión de cesárea perimortem al minuto 4 para extracción antes del minuto 5 y cuidado posparo",
            "preguntaInicial": "Una gestante de 35 semanas se desploma en la sala de espera de urgencias obstétricas con ausencia de pulso carotídeo y respiración agónica. ¿Cuál es la modificación anatómica obligatoria desde el primer segundo de compresiones torácicas, dónde colocas las vías venosas, qué ocurre al llegar al minuto cuatro sin retorno de circulación espontánea y dónde ejecutas la cesárea perimortem?",
            "resumen": {
                "intro": "El paro cardiorrespiratorio en la paciente embarazada constituye un evento poco frecuente pero de altísima mortalidad que exige coordinar simultáneamente dos equipos —materno y neonatal— bajo presión extrema. Los cambios fisiológicos gestacionales comprimen los grandes vasos abdominales, reducen la reserva funcional de oxígeno y dificultan la intubación orotraqueal. Dominar las recomendaciones de soporte vital avanzado obstétrico de la American Heart Association (AHA 2015 y actualización 2020), ejecutar sin titubeos el desplazamiento uterino izquierdo manual y dominar la histerotomía reanimadora dentro de la regla de los cuatro a cinco minutos maximizan las probabilidades de supervivencia materna y fetal.",
                "secciones": [
                    {
                        "titulo": "Cambios anatómicos y fisiológicos del embarazo que modifican la reanimación",
                        "rotulos": [
                            "Compresión aortocava desde las 20 semanas",
                            "Menor reserva de oxígeno y apnea crítica",
                            "Vía aérea edematosa y riesgo de aspiración",
                            "Inmunidad relativa a compresiones ineficaces",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b6-svg-cesarea-perimortem",
                            "Secuencia cronometrada del paro cardiorrespiratorio materno: desplazamiento uterino izquierdo, ACLS adaptado, histerotomía reanimadora en 4–5 minutos y soporte neonatal.",
                        ),
                        "puntos": [
                            "A partir de las 20 semanas de gestación —o siempre que el fondo uterino alcance o rebase el nivel del ombligo— el útero grávido en decúbito supino comprime severamente la vena cava inferior y la aorta abdominal. Esta obstrucción reduce hasta en 30 a 40 % el retorno venoso y el gasto cardíaco generado por las compresiones torácicas externas, provocando una reanimación inútil si no se corrige mecánicamente desde el primer instante.",
                            "El consumo materno de oxígeno aumenta cerca de 20 %, mientras que el ascenso diafragmático disminuye la capacidad residual funcional pulmonar entre 15 y 25 %. En consecuencia, la gestante se desatura de manera fulminante en apnea, mucho más rápido que un adulto no embarazado. A esto se suma acidosis metabólica progresiva y mayor sensibilidad miocárdica al daño hipóxico, acortando la ventana cerebral antes del daño irreversible.",
                            "El edema hormonal de la mucosa orofaríngea y laríngea, la hipertrofia mamaria y la mayor fragilidad capilar predisponen a sangrado y vía aérea difícil. Adicionalmente, la relajación del esfínter esofágico inferior y el vaciamiento gástrico lento elevan el riesgo de regurgitación y broncoaspiración química ácida durante ventilación con bolsa-válvula-mascarilla o maniobras prolongadas de intubación, justificando la intervención temprana del profesional más experto.",
                            "El desplazamiento del diafragma y la pared abdominal distendida pueden tentar a comprimir demasiado arriba o a inclinar toda la camilla. La evidencia biomecánica demostró que las compresiones sobre una mesa inclinada pierden fuerza vertical y eficacia coronaria. Por tanto, el cuerpo debe permanecer totalmente plano sobre tabla rígida mientras un reanimador dedicado libera la compresión aortocava de forma manual y exclusiva.",
                        ],
                    },
                    {
                        "titulo": "Cadena de supervivencia obstétrica, compresiones, desplazamiento izquierdo y vía aérea",
                        "rotulos": [
                            "Activación simultánea de equipo multidisciplinario",
                            "Desplazamiento uterino izquierdo manual continuo",
                            "Frecuencia, profundidad y posición de manos",
                            "Oxigenación temprana y tamaño de tubo endotraqueal",
                        ],
                        "puntos": [
                            "La respuesta ante un paro cardiorrespiratorio materno requiere activar de inmediato el código obstétrico integrando liderazgo de reanimación, ginecoobstetra con capacidad quirúrgica, anestesiólogo, enfermería experta y equipo de reanimación neonatal. Un solo cronometrador anuncia en voz alta cada minuto transcurrido desde el colapso —con aviso enfático en el minuto tres y cuatro— para erradicar la ceguera temporal que suele retrasar intervenciones definitivas.",
                            "El desplazamiento uterino izquierdo manual es la maniobra estándar superior a la inclinación lateral de la camilla. Puede realizarse con una mano (desde el lado derecho empujando el borde derecho del útero hacia la izquierda) o con dos manos (desde el lado izquierdo jalando suavemente el útero hacia sí), siempre evitando presionar hacia abajo sobre la vena cava. Esta técnica mantiene el tórax horizontal para compresiones máximas de calidad.",
                            "Las compresiones torácicas se ejecutan con igual frecuencia (100 a 120 por minuto), profundidad (5 a 6 centímetros) y descompresión completa que en el adulto no gestante, sobre la mitad inferior del esternón. En embarazos avanzados no se recomienda desplazar las manos más arriba de la referencia esternal habitual, según la actualización AHA 2020, cambiando de reanimador cada dos minutos para prevenir fatiga y mantener perfusión coronaria adecuada.",
                            "Respecto a la vía aérea, se inicia ventilación con oxígeno al 100 % en relación 30:2 hasta asegurar vía aérea avanzada. La intubación orotraqueal debe realizarla el operador más experimentado utilizando habitualmente un tubo endotraqueal medio o un número menor al habitual (6.0 a 6.5 milímetros con globo) por el edema glótico, con videolaringoscopía si está disponible y verificación obligatoria mediante capnografía cuantitativa de onda.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante un paro cardiorrespiratorio en una paciente de 34 semanas, un asistente coloca una cuña rígida de 30° bajo toda la espalda para inclinarla. ¿Por qué corriges esta acción y cómo la reemplazas?",
                            "respuesta": "Porque la inclinación lateral reduce sustancialmente la eficacia vertical de las compresiones torácicas externas. La retiro para dejar el tórax plano sobre superficie firme y asigno un reanimador exclusivo al desplazamiento uterino izquierdo manual continuo durante toda la reanimación.",
                        },
                    },
                    {
                        "titulo": "Desfibrilación, fármacos ACLS, toxicidad por magnesio y acceso vascular",
                        "rotulos": [
                            "Desfibrilación bifásica con energía estándar",
                            "Vías venosas obligatorias arriba del diafragma",
                            "Fármacos ACLS y dosificación sin recortes",
                            "Detección de toxicidad por MgSO4 y opioides",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b7-acls-reanimacion",
                            "Algoritmo estándar de soporte vital cardiovascular avanzado (ACLS): ritmos desfibrilables frente a no desfibrilables, ciclos farmacológicos y calidad de compresiones.",
                        ),
                        "puntos": [
                            "Ante fibrilación ventricular o taquicardia ventricular sin pulso, la desfibrilación nunca debe posponerse por temor a dañar al feto: se aplica con idénticos niveles de energía bifásica que en el adulto no gestante (habitualmente 120 a 200 joules según fabricante). Se prefiere usar parches autoadhesivos en lugar de palas y desconectar monitores fetales internos o externos previamente para eliminar riesgo de arco eléctrico.",
                            "Todos los accesos venosos periféricos gruesos o intraóseos (mínimo dos calibre 14 a 16) deben instalarse por arriba del diafragma —fosa antecubital, extremidades superiores o vía humeral intraósea—. Los medicamentos administrados por debajo del diafragma (venas femorales o miembros inferiores) sufren secuestro por la compresión aortocava y tardan en alcanzar la circulación coronaria central hasta que el útero sea evacuado.",
                            "Las dosis farmacológicas de soporte vital avanzado no se reducen durante el embarazo: adrenalina un miligramo intravenoso cada tres a cinco minutos en ritmos no desfibrilables o desfibrilables refractarios, amiodarona (300 miligramos seguidos de 150 miligramos) o lidocaína cuando proceda. El beneficio de restaurar la circulación materna supera ampliamente cualquier riesgo teórico fetal transitorio de estos fármacos de emergencia.",
                            "En toda gestante o puérpera que sufre paro cardiorrespiratorio debe verificarse de inmediato si recibía sulfato de magnesio intravenoso: si es así, se corta la infusión y se administra cloruro de calcio o gluconato de calcio al 10 % (10 mililitros intravenosos en caso de gluconato) sin esperar niveles séricos. Asimismo, si existe sospecha de sobredosis de opioides se administra naloxona y en toxicidad por anestésicos locales se inicia emulsión lipídica al 20 %.",
                        ],
                    },
                    {
                        "titulo": "Etiologías reversibles obstétricas (regla A–H de AHA) en paro materno",
                        "rotulos": [
                            "Complicaciones anestésicas y hemorragia masiva",
                            "Causa cardiovascular, fármacos y embolia",
                            "Fiebre, sepsis y causas no obstétricas",
                            "Hipertensión grave y enfermedad obstétrica",
                        ],
                        "puntos": [
                            "Además de las H y T clásicas, AHA recomienda repasar activamente las causas obstétricas específicas mediante la nemotecnia alfabética A–H. La letra A alude a complicaciones anestésicas (bloqueo neuroaxial alto con parálisis respiratoria o broncoaspiración) y la letra B a sangrado masivo oculto o visible (atonía, acretismo, desprendimiento placentario, rotura uterina o embarazo ectópico roto en primer trimestre).",
                            "La letra C abarca etiologías cardiovasculares como infarto agudo al miocardio (disección coronaria espontánea), disección aórtica aguda, arritmias malignas o miocardiopatía periparto descompensada. La letra D engloba fármacos y drogas (intoxicación por sulfato de magnesio, toxicidad sistémica por anestésicos locales, opioides o anafilaxia). La letra E señala eventos embólicos críticos: tromboembolia pulmonar masiva y embolia de líquido amniótico.",
                            "La letra F corresponde a fiebre y choque séptico fulminante (corioamnionitis, pielonefritis o fascitis necrotizante), cuya identificación exige antibióticos de amplio espectro e intervención sobre el foco una vez recuperado el pulso. La letra G engloba causas generales no obstétricas de las H y T tradicionales, tales como hipoxia, hipokalemia, acidosis metabólica grave, neumotórax a tensión y taponamiento cardíaco.",
                            "Por último, la letra H representa los trastornos hipertensivos graves del embarazo (eclampsia, síndrome HELLP con hematoma o rotura hepática espontánea y hemorragia cerebral hipertensiva). Cuando la ecocardiografía en el punto de atención identifica un ventrículo derecho gravemente dilatado en sospecha de tromboembolia pulmonar masiva, la fibrinólisis sistémica de rescate no está contraindicada en paro materno si es la única medida capaz de restaurar la circulación.",
                        ],
                    },
                    {
                        "titulo": "Cesárea perimortem (histerotomía reanimadora): regla de 4–5 minutos y técnica exprés",
                        "rotulos": [
                            "Propósito prioritario: supervivencia materna",
                            "Decisión al minuto 4 y extracción antes del 5",
                            "Ejecución en el mismo lugar sin trasladar",
                            "Incisión rápida, extracción y hemostasia",
                        ],
                        "puntos": [
                            "La cesárea perimortem —actualmente denominada histerotomía reanimadora— tiene como objetivo primario salvar a la madre al evacuar inmediatamente el útero y eliminar la compresión aortocava, lo cual incrementa sustancialmente la eficacia de las compresiones y puede restaurar el pulso de forma inmediata. Si la altura uterina supera el ombligo (>=20 semanas), no debe dudarse ni siquiera ante sospecha de feto no viable o muerto.",
                            "De acuerdo con AHA 2015/2020, si no existe retorno de la circulación espontánea tras cuatro minutos de reanimación cardiopulmonar adecuada, el médico debe iniciar la histerotomía reanimadora al minuto cuatro con la meta estricta de lograr la extracción fetal antes del minuto cinco. En causas manifiestamente irreversibles sin cirugía previa (trauma masivo o colapso sin testigo prolongado), puede comenzarse de inmediato sin esperar cuatro minutos.",
                            "Uno de los errores más letales es intentar trasladar a la paciente desde urgencias, terapia intensiva o sala de labor hasta el quirófano. El traslado interrumpe la calidad de las compresiones y consume minutos fatales. La histerotomía reanimadora se realiza en el mismo sitio donde ocurrió el paro con una preparación antiséptica mínima (bisturí, pinzas y compresas disponibles en el carro de emergencias obstétricas) sin detener jamás las compresiones torácicas.",
                            "Se prefiere incisión abdominal media vertical infra-supraumbilical con bisturí grande por su rapidez y exposición anatómica amplia, seguida de incisión uterina vertical clásica o segmentaria según comodidad del operador, extrayendo velozmente al neonato y entregándolo al equipo pediátrico tras pinzar y cortar el cordón. Una vez extraída la placenta se realiza empaquetamiento rápido uterino o cierre veloz cuando retorne el pulso, iniciando oxitocina en infusión lenta y antibióticos de amplio espectro.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las 10:04 horas se cumplen cuatro minutos de reanimación de alta calidad en una gestante de 33 semanas en la sala de choque de urgencias sin retorno de pulso. El quirófano central está a tres minutos en elevador. ¿Qué ordenas exactamente?",
                            "respuesta": "No trasladarla. Mantener compresiones torácicas y desplazamiento izquierdo, verter antiséptico rápido sobre abdomen y ejecutar inmediatamente histerotomía reanimadora vertical media en la misma sala de choque para extraer al feto antes del minuto cinco (10:05 h), entregándolo al equipo neonatal mientras se continúa la reanimación materna.",
                        },
                    },
                    {
                        "titulo": "Reanimación neonatal inmediata, cuidados posparo y control dirigido de temperatura",
                        "rotulos": [
                            "Entrega inmediata y algoritmo neonatal paralelo",
                            "Cuidados hemodinámicos y ventilatorios posparo",
                            "Control dirigido de temperatura sin neurodaño",
                            "Cierre hemostático, antibióticos y soporte humano",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-rcp-posparo",
                            "Cuidados posparo cardiorrespiratorio y soporte hemodinámico: optimización de oxigenación, perfusión cerebral, control dirigido de temperatura y prevención de daño secundario.",
                        ),
                        "puntos": [
                            "El recién nacido extraído mediante histerotomía reanimadora suele presentar asfixia perinatal grave, bradicardia profunda o apnea secundaria. El equipo de neonatología debe estar preparado en el mismo espacio desde el inicio del código para iniciar estabilización inmediata: calor radiante, secado y aspiración solo si hay obstrucción, ventilación con presión positiva temprana, monitorización de frecuencia cardíaca, compresiones coordinadas si permanece menor a 60 latidos por minuto y evaluación de gases de cordón.",
                            "En la madre que recupera circulación espontánea se prioriza evitar tanto hipoxemia como hiperoxemia excesiva (titulando fracción inspirada de oxígeno para saturación entre 94 y 98 % y normocapnia prudente), mantener presión arterial media mayor o igual a 65 milímetros de mercurio mediante fluidos cautelosos o norepinefrina, vigilar glucemia evitando hipoglucemias y realizar traslado seguro a quirófano para cierre definitivo de pared y revisión hemostática.",
                            "Según las guías AHA, el control dirigido de la temperatura (mantener normotermia estricta evitando fiebre y considerar hipotermia terapéutica entre 32 y 36 grados Celsius en pacientes comatosas) no está contraindicado durante el embarazo ni poscesárea, aunque requiere coordinación estrecha con hematología y cirugía para vigilar riesgo de coagulopatía, sangrado uterino y bradicardia en caso de gestación continuada.",
                            "Al restablecerse el pulso e iniciarse la perfusión uterina puede aparecer hemorragia posparto masiva súbita en la incisión previamente exangüe: prevé uterotónicos en infusión lenta (oxitocina 20 a 40 UI/1,000 mL), ácido tranexámico y protocolo de sangre. Se administran antibióticos profilácticos de amplio espectro contra flora polimicrobiana, se informa con claridad y empatía a la familia, y se realiza sesión de debriefing interdisciplinario para atender el impacto emocional del equipo.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Cronograma de soporte vital avanzado obstétrico (AHA)",
                    "columnas": ["Tiempo / Fase", "Intervención crítica", "Punto de seguridad obligatorio"],
                    "filas": [
                        ["Minuto 0", "Compresiones 100–120/min + desplazamiento izq.", "Tórax plano, manos en esternón inferior, sin cuña lateral"],
                        ["Minutos 0–2", "Vía aérea experta, O2 100 %, accesos IV arriba", "Tubo 6.0–6.5 mm, capnografía y quitar monitores fetales"],
                        ["Minutos 1–3", "Desfibrilación estándar y revisión A–H", "Dosis ACLS completas; suspender MgSO4 + calcio si aplica"],
                        ["Minuto 4–5", "Histerotomía reanimadora en el mismo sitio", "No trasladar a quirófano; extracción fetal antes del min 5"],
                        ["Posretorno", "Cierre hemostático, antibióticos y UCI", "Vigilar HPP súbita, normotermia/TCD y debriefing"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar compresiones torácicas sobre una camilla inclinada lateralmente en vez de aplicar desplazamiento uterino izquierdo manual con tórax plano.",
                    "Trasladar a una paciente en paro cardiorrespiratorio hasta el quirófano central para intentar la cesárea perimortem.",
                    "Colocar vías venosas femorales por debajo del diafragma durante la reanimación de una gestante avanzada.",
                    "Omitir la desfibrilación indicada o reducir la energía bifásica por temor infundado a lesionar al feto.",
                    "Retrasar la decisión quirúrgica después del minuto cuatro esperando confirmar vitalidad fetal con ultrasonido.",
                ],
                "perlas": [
                    "El desplazamiento uterino izquierdo manual desde el primer segundo mejora drásticamente el retorno venoso sin comprometer la mecánica de las compresiones.",
                    "Si el fondo uterino llega al ombligo o lo supera (>=20 semanas), la histerotomía reanimadora se indica aunque el feto no sea viable o exista óbito.",
                    "Decide al minuto 4 y extrae al feto antes del minuto 5 en el mismo sitio del colapso; cada minuto de demora desploma la supervivencia intacta.",
                    "Durante el paro materno, nunca reduzcas la dosis de adrenalina ni de amiodarona, ni pospongas la desfibrilación estándar tras desconectar sensores fetales.",
                    "En toda paciente con paro y antecedente de preeclampsia, corta de inmediato el sulfato de magnesio y aplica calcio intravenoso sin esperar magnesio sérico.",
                    "Prepárate para sangrado torrencial cuando retorne el pulso: un útero previamente exangüe comienza a sangrar profusamente al recuperarse la presión arterial.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al tercer tema del bloque seis de R3: soporte vital avanzado en la paciente embarazada y cesárea perimortem. Aquí cada minuto cuenta y el ginecoobstetra juega un papel irremplazable junto al equipo de reanimación y neonatología.",
                "puentes": [
                    "Repasemos primero los cambios anatómicos y fisiológicos del embarazo que alteran la circulación y la vía aérea durante un paro cardiorrespiratorio.",
                    "Revisemos la ejecución exacta del desplazamiento uterino izquierdo manual, compresiones de calidad y vía aérea difícil.",
                    "Veamos los fármacos ACLS, la desfibrilación segura, las vías supradiafragmáticas y el rescate ante toxicidad por magnesio.",
                    "Recorramos las causas reversibles obstétricas con la nemotecnia A–H de la American Heart Association.",
                    "Analicemos la regla de los cuatro a cinco minutos y la técnica exprés de la histerotomía reanimadora sin trasladar a la paciente.",
                    "Cerremos con la atención neonatal paralela, los cuidados posparo y la prevención de hemorragia tras recuperar el pulso.",
                ],
                "cierre": "Mantén tórax plano, desplaza manualmente el útero a la izquierda, pide un cronómetro en voz alta y ejecuta la cesárea perimortem sin dudar al minuto cuatro.",
            },
            "tarjetas": [
                card("¿A partir de qué referencia anatómica gestacional se vuelve obligatorio aliviar la compresión aortocava durante un paro cardiorrespiratorio?", "Desde las 20 semanas de gestación o siempre que el fondo uterino alcance o rebase el nivel del ombligo en posición supina."),
                card("¿Por qué el desplazamiento uterino izquierdo manual es superior a la inclinación lateral de la mesa en RCP obstétrica?", "Porque libera la vena cava inferior manteniendo el tórax totalmente plano sobre superficie firme, lo cual maximiza la fuerza vertical y la eficacia hemodinámica de las compresiones torácicas."),
                card("Según AHA 2015/2020, ¿en qué minuto exacto se decide la histerotomía reanimadora y antes de qué minuto debe extraerse el feto?", "Decisión al minuto 4 de reanimación sin retorno de circulación espontánea, con meta estricta de extracción fetal antes del minuto 5 en el mismo sitio del colapso."),
                card("¿Cuál es el objetivo terapéutico primario de la cesárea perimortem o histerotomía reanimadora?", "Optimizar la supervivencia materna al evacuar el útero y eliminar instantáneamente la compresión aortocava, duplicando la eficacia de las compresiones y favoreciendo el retorno del pulso."),
                card("¿En qué sitio físico debe ejecutarse la cesárea perimortem ante un paro materno en urgencias o sala de labor?", "En el mismo lugar donde ocurrió el paro cardiorrespiratorio, sin trasladar a la paciente al quirófano ni interrumpir jamás las compresiones torácicas."),
                card("¿Por qué todos los accesos venosos o intraóseos durante el paro materno deben colocarse por arriba del diafragma?", "Porque la compresión de la vena cava inferior impide que los fármacos administrados en extremidades inferiores o venas femorales lleguen adecuadamente a la circulación coronaria central."),
                card("¿Qué precaución específica con el monitoreo fetal y la energía debe tomarse antes de desfibrilar a una gestante en paro?", "Desconectar o retirar sensores y monitores fetales internos o externos para evitar arcos eléctricos, y aplicar exactamente la energía bifásica estándar del adulto sin reducirla."),
                card("¿Qué diámetro sugerido de tubo endotraqueal se elige habitualmente en una embarazada en paro y por qué?", "Un tubo medio a un tamaño menor al habitual (6.0 a 6.5 mm con globo), debido al edema fisiológico y mayor friabilidad vascular de la vía aérea gestacional."),
                card("En la nemotecnia A–H de AHA para causas reversibles de paro materno, ¿qué representan las letras A, B, D y E?", "A: complicaciones anestésicas; B: sangrado/hemorragia masiva; D: fármacos/drogas (incluyendo magnesio y anestésicos locales); E: embolia (tromboembolia pulmonar o líquido amniótico)."),
                card("Ante un paro cardiorrespiratorio en una paciente que recibe infusión activa de sulfato de magnesio, ¿cuál es la acción farmacológica inmediata?", "Suspender de inmediato la infusión de sulfato de magnesio y administrar calcio intravenoso (cloruro o gluconato de calcio al 10 %) sin esperar niveles séricos."),
                card("¿Debe posponerse la histerotomía reanimadora si el ultrasonido confirma ausencia de latido fetal en una gestante de 28 semanas en paro?", "No; la evacuación uterina se realiza para salvar a la madre al liberar la compresión aortocava, independientemente de la vitalidad fetal cuando el fondo alcanza el ombligo."),
                card("¿Qué complicación quirúrgica súbita debe anticiparse en la incisión uterina en el momento exacto en que la madre recupera pulso espontáneo?", "Hemorragia posparto abrupta al restablecerse la perfusión sanguínea en el miometrio e incisión previamente exangües, exigiendo oxitocina IV lenta, ácido tranexámico y cierre hemostático rápido."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 36 semanas colapsa en sala de tococirugía sin pulso ni respiración efectiva. ¿Cuál es la primera maniobra mecánica que acompaña de inmediato a las compresiones torácicas?",
                    [
                        ("Colocar almohadas bajo el hombro derecho para inclinar todo el tronco 45 grados", False, "Inclinar demasiado el tronco disminuye gravemente la eficacia de las compresiones torácicas externas."),
                        ("Desplazamiento uterino izquierdo manual continuo manteniendo la espalda plana sobre superficie rígida", True, "Exacto: alivia la compresión aortocava sin comprometer la mecánica vertical de las compresiones."),
                        ("Poner a la paciente en decúbito prono con soporte pélvico", False, "No es factible en gestación avanzada e impide el acceso inmediato a vía aérea e histerotomía."),
                        ("Elevar las piernas a 60 grados prescindiendo del desplazamiento uterino", False, "No libera la obstrucción mecánica que ejerce el útero grávido sobre la vena cava inferior."),
                    ],
                ),
                preg(
                    2,
                    "Durante la reanimación de una paciente de 32 semanas con taquicardia ventricular sin pulso, el equipo duda sobre la desfibrilación. ¿Cuál es la conducta recomendada por AHA?",
                    [
                        ("Diferir la descarga hasta extraer al feto para evitar daño térmico", False, "Retrasar la desfibrilación reduce drásticamente la supervivencia materna y fetal."),
                        ("Usar únicamente 20 joules bifásicos por protección miocárdica fetal", False, "Dosis insuficientes no revierten la arritmia letal; se emplea energía estándar del adulto."),
                        ("Retirar monitores fetales conectados y aplicar descarga con energía bifásica estándar del adulto inmediatamente", True, "Correcto: los parches autoadhesivos con retiro previo de sensores fetales permiten desfibrilación segura y eficaz."),
                        ("Reemplazar la desfibrilación por infusión lenta de sulfato de magnesio", False, "El magnesio no sustituye la desfibrilación inmediata en taquicardia ventricular sin pulso."),
                    ],
                ),
                preg(
                    3,
                    "En un paro cardíaco materno, el personal de enfermería intenta canalizar la vena femoral derecha como único acceso. ¿Por qué solicitas cambiar el sitio de acceso?",
                    [
                        ("Porque los fármacos administrados bajo el diafragma sufren secuestro por compresión aortocava y tardan en llegar al corazón", True, "Exacto: deben preferirse accesos venosos gruesos o intraóseos humerales por arriba del diafragma."),
                        ("Porque las venas femorales están totalmente ausentes durante el tercer trimestre", False, "Anatómicamente están presentes, pero su drenaje está comprometido por el útero grávido."),
                        ("Porque la adrenalina pierde efecto químico al pasar por la pelvis materna", False, "El problema es hemodinámico de retorno venoso, no de inactivación química."),
                        ("Porque la ley exige canalizar exclusivamente el dorso del pie en embarazadas", False, "Los miembros inferiores tienen exactamente la misma limitación de drenaje venoso."),
                    ],
                ),
                preg(
                    4,
                    "Al cumplirse el cuarto minuto de reanimación en una gestante de 30 semanas en el área de urgencias obstétricas sin retorno de pulso, ¿cuál es la acción correcta respecto a la cesárea perimortem?",
                    [
                        ("Esperar diez minutos adicionales y pedir interconsulta a cardiología para autorizar el corte", False, "Superar la ventana de 4–5 minutos desploma la probabilidad de supervivencia neurológicamente intacta."),
                        ("Iniciar traslado rápido por elevador al quirófano central antes de abrir piel", False, "Trasladar interrumpe las compresiones y consume minutos fatales; se ejecuta en el mismo lugar del paro."),
                        ("Confirmar primero con ecografía formal si el feto tiene frecuencia cardíaca mayor a 110 lpm", False, "La histerotomía reanimadora se realiza primordialmente para salvar a la madre, no depende de comprobar vitalidad fetal."),
                        ("Ejecutar histerotomía reanimadora en el mismo sitio al minuto 4 para lograr extracción antes del minuto 5 sin detener compresiones", True, "Exacto: cumple estrictamente la regla AHA 2015/2020 de los cuatro a cinco minutos."),
                    ],
                ),
                preg(
                    5,
                    "Una gestante de 26 semanas con preeclampsia grave en infusión de sulfato de magnesio entra súbitamente en asistolia. ¿Qué medida específica adicional incorporas al ACLS?",
                    [
                        ("Mantener la infusión de magnesio a la mitad de dosis para prevenir eclampsia posparo", False, "Continuar el magnesio en un paro por posible toxicidad impide la recuperación cardíaca."),
                        ("Aumentar el magnesio para relajar las arterias coronarias", False, "Agrava directamente la bradicardia extrema y el colapso electromecánico."),
                        ("Suspender de inmediato el sulfato de magnesio y administrar calcio intravenoso empíricamente sin esperar magnesio sérico", True, "Correcto: revierte de inmediato el bloqueo neuromuscular y miocárdico potencialmente causal."),
                        ("Infundir potasio en bolo rápido como antídoto primario", False, "El potasio no antagoniza la hipermagnesemia y puede provocar asistolia irreversible."),
                    ],
                ),
                preg(
                    6,
                    "En la revisión de causas reversibles obstétricas (regla A–H de AHA), una paciente en paro tras anestesia neuroaxial alta y otra con colapso por anafilaxia farmacológica corresponden respectivamente a las letras:",
                    [
                        ("A (anestesia) y D (drogas/fármacos)", True, "Correcto: A engloba complicaciones anestésicas y D fármacos, toxinas, magnesio, opioides y reacciones medicamentosas."),
                        ("B (sangrado) y F (fiebre)", False, "B corresponde a hemorragia masiva y F a fiebre o choque séptico."),
                        ("C (cardiovascular) y E (embolia)", False, "C alude a patología cardiovascular y E a tromboembolia pulmonar o líquido amniótico."),
                        ("F (fiebre) y H (hipertensión)", False, "No coinciden con anestesia alta ni reacciones farmacológicas."),
                    ],
                ),
                preg(
                    7,
                    "Durante la intubación orotraqueal de una embarazada de 37 semanas en paro cardiorrespiratorio, ¿qué ajuste de equipo resulta más acertado?",
                    [
                        ("Elegir obligatoriamente un tubo 8.5 mm sin balón para aumentar el diámetro", False, "El edema glótico hace que tubos grandes traumatizen y sangren la vía aérea; siempre se requiere balón para evitar aspiración."),
                        ("Usar un tubo endotraqueal más pequeño (6.0–6.5 mm con balón) colocado por el operador más experto y confirmar con capnografía", True, "Exacto: previene trauma mucoso, minimiza intentos prolongados y reduce riesgo de broncoaspiración."),
                        ("Intentar cinco laringoscopías sucesivas sin interrumpir jamás con ventilación de rescate", False, "Las interrupciones prolongadas empeoran rápidamente la hipoxia grave del binomio."),
                        ("Omitir cualquier verificación de posición del tubo hasta terminar la cirugía", False, "La capnografía cuantitativa de onda es indispensable para descartar intubación esofágica inadvertida."),
                    ],
                ),
                preg(
                    8,
                    "Tres minutos después de extraer al feto mediante histerotomía reanimadora en una paciente con retorno súbito del pulso arterial, el útero y la incisión comienzan a sangrar abundantemente. ¿Cómo manejas esta transición?",
                    [
                        ("Evitar uterotónicos por completo y dejar el útero abierto sin compresión", False, "La reperfusión inmediata genera atonía y hemorragia masiva letal si no se controla."),
                        ("Activar oxitocina en infusión IV lenta (20–40 UI/1,000 mL), ácido tranexámico si procede, hemostasia quirúrgica definitiva y antibióticos profilácticos", True, "Correcto: el retorno de circulación espontánea exige prevención agresiva de hemorragia posparto, control de foco y profilaxis infecciosa."),
                        ("Aplicar únicamente hielo tópico abdominal y dar de alta de urgencias", False, "Conducta totalmente inadecuada ante una paciente crítica posparo."),
                        ("Administrar dosis repetidas rápidas de nitroglicerina intravenosa para relajar el útero", False, "Los vasodilatadores relajan el útero y precipitan hipotensión y hemorragia incoercible."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Paro cardiorrespiratorio materno a las 34 semanas en urgencias obstétricas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Una gestante de 34 semanas en espera de consulta se desploma súbitamente en el pasillo de admisión; no responde, no respira y no tiene pulso carotídeo. El fondo uterino rebasa el ombligo. ¿Cuáles son tus tres acciones iniciales inmediatas?",
                        "opciones": [
                            {"t": "Llamar a camillero para llevarla hasta el quinto piso de quirófano antes de comprimir", "ok": False, "ir": "n1", "fb": "Retrasar compresiones por traslado mata neuronas cerebrales y empeora irreversiblemente el desenlace."},
                            {"t": "Activar código obstétrico con cronometrador y neonatología, iniciar compresiones torácicas planas 100–120/min y aplicar desplazamiento uterino izquierdo manual continuo", "ok": True, "ir": "n2", "fb": "Inicio ejemplar: cumples calidad de RCP y alivio aortocavo desde el primer segundo."},
                            {"t": "Buscar Doppler fetal durante tres minutos para ver si el bebé sigue vivo antes de reanimar", "ok": False, "ir": "n1", "fb": "La reanimación materna inmediata tiene prioridad absoluta; jamás se pospone por Doppler fetal."},
                        ],
                    },
                    "n2": {
                        "texto": "En el minuto dos el monitor muestra fibrilación ventricular. La enfermera tiene una vía periférica antecubital permeable y pregunta si reduce la energía del desfibrilador y si administra la mitad de adrenalina. ¿Qué instruyes?",
                        "opciones": [
                            {"t": "Desfibrilar inmediatamente con energía bifásica estándar del adulto (sin sensores fetales conectados), mantener adrenalina 1 mg IV en dosis plenas cada 3–5 min por vía supradiafragmática e intubar con tubo 6.0–6.5 mm", "ok": True, "ir": "n3", "fb": "Precisión total AHA 2015/2020: ni la energía ni las dosis ACLS se reducen durante el embarazo."},
                            {"t": "Suspender la desfibrilación y usar solo compresiones porque la electricidad daña al feto", "ok": False, "ir": "n2", "fb": "Sin desfibrilación temprana, la fibrilación ventricular resulta prácticamente fatal para ambos."},
                            {"t": "Canalizar exclusivamente vena femoral derecha y administrar la cuarta parte de adrenalina", "ok": False, "ir": "n2", "fb": "Las vías infradiafragmáticas fallan por compresión aortocava y la subdosis reduce perfusión coronaria."},
                        ],
                    },
                    "n3": {
                        "texto": "El cronometrador canta minuto cuatro: no hay retorno de circulación espontánea tras dos descargas y adrenalina. La paciente recibe una infusión previa de sulfato de magnesio iniciada por preeclampsia grave. ¿Qué haces simultáneamente?",
                        "opciones": [
                            {"t": "Esperar hasta el minuto diez de RCP para decidir si vale la pena llamar al cirujano", "ok": False, "ir": "n3", "fb": "Pasar de los 5 minutos compromete críticamente tanto la supervivencia materna como el pronóstico neonatal."},
                            {"t": "Subir al doble el sulfato de magnesio y continuar solo con ventilación con bolsa", "ok": False, "ir": "n3", "fb": "Riesgo grave de agravar toxicidad por magnesio y omitir el alivio mecánico aortocavo."},
                            {"t": "Suspender MgSO4 y dar calcio IV, y ejecutar de inmediato histerotomía reanimadora en el mismo sitio (extracción antes del minuto 5) entregando al recién nacido al equipo neonatal", "ok": True, "ir": "fin", "fb": "Decisión que salva dos vidas: abordas causa reversible y ejecutas oportunamente la cesárea perimortem."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la secuencia completa de soporte vital avanzado obstétrico según AHA 2015/2020: desplazamiento izquierdo manual, desfibrilación y dosis plenas, rescate ante magnesio e histerotomía reanimadora antes del minuto cinco.",
                    },
                },
            },
            "guias": [
                {"nombre": "AHA Scientific Statement (Jeejeebhoy et al.) — Cardiac Arrest in Pregnancy", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/26435908/"},
                {"nombre": "AHA Guidelines for CPR and ECC (Panchal et al.) — Part 3: Adult Basic and Advanced Life Support", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/33081529/"},
                {"nombre": "SMFM Clinical Guidelines No. 9 (Pacheco et al.) — Amniotic Fluid Embolism: Diagnosis and Management", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26987420/"},
                {"nombre": "WHO/FIGO/ICM Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://iris.who.int/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b6-trauma-cirugia-no-obstetrica",
            "numero": 4,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Trauma y cirugía no obstétrica durante el embarazo",
            "subtitulo": "Evaluación primaria del trauma mayor gestante, riesgo de desprendimiento placentario y prueba de Kleihauer-Betke, abdomen agudo por apendicitis y patología biliar, laparoscopía segura según SAGES, seguridad anestésica y restricción de AINEs FDA 2020",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo combinado de trauma mayor y cirugía no obstétrica en el embarazo: estabilización materna primero, imagen segura sin diferir tomografía en trauma grave, laparoscopía SAGES en cualquier trimestre, prevención de AINEs (FDA 2020) y monitoreo fetal",
            "preguntaInicial": "Llega a urgencias una segundigesta de 28 semanas tras colisión vehicular frontal con dolor abdominal moderado y signos vitales maternos aparentemente normales (PA 112/70 mmHg, FC 98 lpm). Al mismo tiempo, en piso, una gestante de 22 semanas presenta dolor en flanco derecho y fiebre de 38.2 °C compatible con apendicitis aguda. ¿Qué peligros ocultos debes descartar en cada una y cómo eliges imagen, cirugía y analgesia seguras?",
            "resumen": {
                "intro": "El trauma afecta hasta uno de cada doce embarazos y constituye la principal causa no obstétrica de mortalidad materna, mientras que cerca de uno a dos por ciento de las gestantes requieren cirugía no obstétrica por padecimientos agudos como apendicitis o colecistitis complicada. El principio rector es categórico: estabilizar óptimamente a la madre representa la mejor estrategia para proteger al feto. Los cambios anatómicos desplazan vísceras, enmascaran la hipovolemia temprana y generan dudas infundadas frente a estudios de imagen o laparoscopía. Conducir ambos escenarios con guías ACOG, EAST y SAGES evita perforaciones tardías, pérdida fetal y exposición farmacológica peligrosa.",
                "secciones": [
                    {
                        "titulo": "Evaluación primaria materna, mecanismos de lesión y prevención en trauma",
                        "rotulos": [
                            "Regla materna primero y secuencia ABCDE",
                            "Hipervolemia engañosa y choque compensado",
                            "Riesgo de violencia de pareja y colisión vial",
                            "Evaluación del útero y edad gestacional",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b6-svg-trauma-cx-embarazo",
                            "Mapa integrado de trauma y cirugía no obstétrica en el embarazo: estabilización materna, imagen segura, técnica laparoscópica SAGES y límites de AINEs.",
                        ),
                        "puntos": [
                            "En el manejo del trauma obstétrico rige la evaluación primaria ABCDE estandarizada con tres adaptaciones inmediatas: protección temprana de vía aérea por edema y riesgo de aspiración, oxígeno suplementario para mantener saturación materna mayor o igual a 95 % (previniendo hipoxia fetal) y desplazamiento uterino izquierdo manual desde las 20 semanas para eliminar compresión aortocava. La exploración obstétrica detallada y el monitoreo fetal corresponden a la evaluación secundaria; si ocurre paro cardiorrespiratorio con fondo uterino en el ombligo o superior, se aplica la regla de los cuatro a cinco minutos para histerotomía reanimadora en el mismo sitio del trauma.",
                            "La expansión fisiológica del volumen plasmático gestacional en 40 a 50 % permite que la embarazada pierda entre 1,200 y 1,500 mililitros de sangre (hasta 30 % de su volemia) antes de mostrar hipotensión franca o taquicardia materna marcada. Por ello, una presión arterial aparentemente normal jamás garantiza bienestar fetal: la vasoconstricción esplácnica y uterina sacrifica tempranamente la perfusión placentaria provocando bradicardia o acidosis fetal mucho antes del colapso materno.",
                            "Los mecanismos más frecuentes de lesión son accidentes automovilísticos (uso correcto del cinturón de tres puntos: banda pélvica por debajo del abdomen sobre las crestas ilíacas y diagonal entre ambas mamas), caídas domésticas y violencia física por pareja íntima. Toda gestante traumatizada debe tamizarse en privado sobre seguridad y violencia doméstica, ya que las agresiones repetidas incrementan gravemente la morbimortalidad del binomio.",
                            "En el primer trimestre la pelvis ósea protege al útero; a partir del segundo trimestre el útero abdominal se expone directamente a impacto contundente, cizallamiento placentario y lesión penetrante alta, mientras que el intestino se comprime hacia el cuadrante superior. Es obligatorio determinar de inmediato edad gestacional estimada, sangrado transvaginal, actividad uterina, hipersensibilidad miometrial y estado de las membranas evitando tacto vaginal antes de excluir placenta previa.",
                        ],
                    },
                    {
                        "titulo": "Trauma mayor, desprendimiento placentario, imagen segura y prueba de Kleihauer-Betke",
                        "rotulos": [
                            "Desprendimiento placentario y rotura uterina",
                            "Imagen diagnóstica sin temor a radiación",
                            "Hemorragia fetomaterna y profilaxis anti-D",
                            "Indicaciones de monitoreo fetal continuo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Monitorización hemodinámica del choque traumático oculto: perfusión tisular, reposición racional de cristaloides/hemoderivados e índice de choque antes del colapso tensional.",
                        ),
                        "puntos": [
                            "Incluso tras un traumatismo cerrado aparentemente leve, el desprendimiento prematuro de placenta normoinserta constituye la causa más frecuente de muerte fetal por trauma, consecuencia de la elasticidad diferencial entre miometrio y placenta rígida. Sospecharlo ante dolor uterino, hipertonía, contracciones frecuentes o alteración de la frecuencia cardíaca fetal; recuerda que la sensibilidad ecográfica para hematoma retroplacentario agudo es limitada y un ultrasonido normal nunca lo excluye. Las lesiones penetrantes abdominales superiores suelen dañar asas intestinales desplazadas, requiriendo exploración quirúrgica liberal según mecanismo y trayectoria; las heridas por debajo del ombligo comprometen con alta frecuencia útero y feto.",
                            "El ultrasonido FAST evalúa con rapidez líquido libre abdominal y vitalidad fetal, pero nunca sustituye la tomografía computarizada cuando está indicada en trauma mayor inestable o sospecha de lesión visceral, vascular o craneal grave. ACOG y EAST enfatizan que las dosis diagnósticas habituales de tomografía abdominal (muy por debajo del umbral teratogénico de 50 a 100 miligray) jamás deben retrasarse ni omitirse por preocupación sobre radiación fetal.",
                            "Toda gestante Rh negativa traumatizada requiere grupo sanguíneo, prueba de Coombs indirecto y cuantificación de hemorragia fetomaterna (prueba de Kleihauer-Betke o citometría de flujo). Debe administrarse una ampolleta estándar de 300 microgramos de inmunoglobulina anti-D dentro de las primeras 72 horas (que neutraliza hasta 30 mililitros de sangre fetal entera), agregando dosis adicionales según cálculo exacto cuando la hemorragia fetomaterna rebasa ese volumen.",
                            "A partir de la viabilidad fetal (23 a 24 semanas), todo trauma abdominal exige mínimo cuatro horas de monitoreo cardiotocográfico electrónico continuo y observación materna. El registro debe prolongarse 24 horas si existen cuatro o más contracciones por hora, sensibilidad uterina, sangrado vaginal, rotura de membranas, trazado no tranquilizador o mecanismo de alta energía, añadiendo además tamizaje de coagulación con fibrinógeno (riesgo precoz de consumo).",
                        ],
                    },
                    {
                        "titulo": "Apendicitis aguda en la gestante: diagnóstico diferencial y cirugía oportuna",
                        "rotulos": [
                            "Incidencia y desplazamiento anatómico progresivo",
                            "Ultrasonido graduado y resonancia sin gadolinio",
                            "Riesgo exponencial de perforación y pérdida fetal",
                            "Vía quirúrgica y antibioticoterapia perioperatoria",
                        ],
                        "puntos": [
                            "La apendicitis aguda es la urgencia quirúrgica no obstétrica más común del embarazo. El crecimiento uterino desplaza progresivamente el ciego y el apéndice en sentido cefálico y lateral derecho —hacia el flanco o hipocondrio derecho hacia el tercer trimestre—, atenuando signos clásicos de irritación peritoneal como rebote o rigidez abdominal. La leucocitosis fisiológica gestacional (hasta 15,000–16,000/mm³) limita el valor diagnóstico aislado del laboratorio.",
                            "La sospecha clínica se estudia inicialmente mediante ultrasonido de compresión graduada (sin radiación ionizante), cuya sensibilidad disminuye al avanzar la gestación por interposición uterina. Cuando el ultrasonido resulta no concluyente, la resonancia magnética sin contraste con gadolinio ofrece excelente precisión diagnóstica evitando exposición ionizante. Solo si no se dispone de resonancia y la duda persiste con deterioro clínico se recurre a tomografía de baja dosis.",
                            "Retrasar la apendicectomía por miedo infundado a complicaciones obstétricas eleva drásticamente la tasa de perforación apendicular. Mientras la mortalidad fetal en apendicitis no complicada ronda 1 a 2 %, ante perforación con peritonitis difusa y choque séptico asciende hasta 20 a 35 % junto con riesgo severo de parto pretérmino. La regla clásica sigue vigente: ante alta sospecha clínica, es preferible aceptar una tasa modesta de apéndices sanos que una perforación tardía.",
                            "La apendicectomía puede ejecutarse con seguridad por laparoscopía o vía abierta en cualquier trimestre según experiencia del cirujano y tamaño uterino, con cobertura antibiótica perioperatoria segura (como cefalosporina de segunda o tercera generación más metronidazol). No existe indicación de tocólisis profiláctica rutinaria; únicamente se monitoriza actividad uterina y se administra tocolítico si aparecen contracciones regulares sintomáticas en gestación pretérmino.",
                        ],
                    },
                    {
                        "titulo": "Patología biliar complicada, pancreatitis y otras urgencias quirúrgicas",
                        "rotulos": [
                            "Colecistitis litiásica y cólico biliar recurrente",
                            "Pancreatitis biliar y riesgo fetal elevado",
                            "Obstrucción intestinal y torsión anexial",
                            "Criterio quirúrgico frente a tratamiento conservador",
                        ],
                        "puntos": [
                            "La progesterona induce hipomotilidad vesicular y los estrógenos aumentan la saturación biliar de colesterol, predisponiendo a litiasis, cólico biliar y colecistitis aguda —segunda indicación más frecuente de cirugía no obstétrica—. Mientras antes se favorecía manejo conservador y posponer cirugía hasta el posparto, la evidencia contemporánea respalda colecistectomía laparoscópica temprana en cualquier trimestre ante colecistitis aguda o cólico recurrente para evitar recaídas graves y pancreatitis.",
                            "La pancreatitis aguda gestacional obedece mayormente a litiasis biliar —aunque la hipertrigliceridemia grave mayor a 1,000 mg/dL representa una causa secundaria importante del tercer trimestre que precisa dieta estricta baja en grasas e insulina intravenosa si es refractaria—; su manejo inicial es soporte con hidratación balanceada, analgesia segura sin AINEs avanzados, dieta progresiva temprana y prevención de complicaciones sépticas. Cuando se confirma coledocolitiasis sintomática con colangitis u obstrucción persistente, la colangiopancreatografía retrógrada endoscópica (CPRE) es factible con protección abdominal plomada y mínima fluoroscopía, seguida de colecistectomía durante la misma hospitalización para prevenir recurrencias.",
                            "La obstrucción intestinal mecánica (generalmente por adherencias de cirugías previas o vólvulo) se manifiesta con dolor cólico, distensión asimétrica, vómito fecaloide e imposibilidad para evacuar gases, pudiendo confundirse peligrosamente con hiperémesis o trabajo de parto. Asimismo, la torsión anexial (quistes funcionales o cuerpos lúteos grandes en primer y segundo trimestre) exige detorsión laparoscópica urgente para preservar el ovario.",
                            "En general, ACOG Committee Opinion 775 establece que ninguna cirugía médicamente necesaria debe negarse ni diferirse por el solo hecho de cursar con embarazo. Las cirugías verdaderamente electivas se postergan idealmente para después del parto; las urgentes o semiurgentes que amenazan la salud materna si se retrasan se efectúan en el momento en que se diagnostican, sin esperar forzosamente al segundo trimestre.",
                        ],
                    },
                    {
                        "titulo": "Principios de laparoscopía segura (SAGES) y seguridad anestésica",
                        "rotulos": [
                            "Seguridad en cualquier trimestre según SAGES",
                            "Entrada abdominal, presión y posición lateral",
                            "Cuidados anestésicos y homeostasis materna",
                            "Restricción estricta de AINEs (FDA 2020)",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Seguridad perioperatoria en cirugía mayor: optimización hemodinámica, vigilancia cardiorrespiratoria, prevención de hipotensión y detección temprana de complicaciones.",
                        ),
                        "puntos": [
                            "Las guías SAGES confirman que la laparoscopía diagnóstica y terapéutica es segura y eficaz durante los tres trimestres de gestación cuando la realiza un cirujano entrenado. Ofrece menor dolor posoperatorio, menor requerimiento de opioides, deambulación precoz, menos riesgo de trombosis venosa e íleo, y menor tasa de infección de herida quirúrgica en comparación con laparotomías amplias.",
                            "La técnica laparoscópica adaptada exige: entrada abierta (Hasson) o punción en el punto de Palmer (cuadrante superior izquierdo) ajustando los trócares cefálicamente según la altura uterina; insuflación controlada con dióxido de carbono entre 10 y 15 milímetros de mercurio (la mínima presión que permita visualización segura); y decúbito lateral izquierdo parcial desde las 20 semanas para evitar compresión aortocava agravada por el neumoperitoneo.",
                            "Desde la perspectiva anestésica, no existe evidencia de teratogenicidad con agentes anestésicos modernos en dosis clínicas habituales. La prioridad absoluta es evitar hipoxemia, hipotensión materna, hipercapnia o hipocapnia extrema manteniendo monitorización continua de dióxido de carbono espirado (capnografía) y presión arterial media. La inducción de secuencia rápida con intubación orotraqueal protege contra broncoaspiración por reflujo gestacional.",
                            "En analgesia posoperatoria se prioriza paracetamol, bloqueos regionales locales y cursos breves de opioides cuando son necesarios. Por alerta de seguridad de la FDA 2020, los antiinflamatorios no esteroideos (AINEs) deben evitarse a partir de la semana 20 de gestación por riesgo de disfunción renal fetal y oligohidramnios, y están estrictamente contraindicados después de la semana 30 por riesgo de cierre prematuro del conducto arterioso e hipertensión pulmonar neonatal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una gestante de 29 semanas sometida a colecistectomía laparoscópica pide analgesia posoperatoria y el interno indica ketorolaco intravenoso 30 mg cada 6 horas. ¿Cuál es tu corrección inmediata?",
                            "respuesta": "Suspender de inmediato el ketorolaco. Por la alerta FDA 2020, los AINEs deben evitarse desde la semana 20 (oligohidramnios por daño renal fetal) y se contraindican >30 semanas (cierre prematuro del conducto arterioso). Indicar en su lugar paracetamol, infiltración/bloqueo regional y analgesia opioide de rescate mínima.",
                        },
                    },
                    {
                        "titulo": "Monitoreo fetal perioperatorio, tromboprofilaxis y coordinación obstétrica",
                        "rotulos": [
                            "Evaluación fetal pre y posoperatoria según ACOG",
                            "Criterios para monitoreo intraoperatorio continuo",
                            "Esteroides antenatales y preparación de viabilidad",
                            "Tromboprofilaxis mecánica y farmacológica",
                        ],
                        "puntos": [
                            "ACOG Committee Opinion 775 establece que la vigilancia fetal perioperatoria se individualiza según edad gestacional y tipo de intervención. En fetos aún previables suele bastar documentar la frecuencia cardíaca fetal con Doppler antes y después del procedimiento. Una vez alcanzada la viabilidad, debe realizarse registro cardiotocográfico electrónico con tocodinamometría antes y después de la cirugía para detectar sufrimiento fetal o actividad uterina inducida.",
                            "El monitoreo fetal electrónico intraoperatorio continuo se reserva para casos selectos en que concurren tres requisitos simultáneos: el feto es viable, el procedimiento permite físicamente colocar transductores sin invadir el campo estéril y existe un equipo obstétrico-neonatal inmediatamente disponible capaz de ejecutar una cesárea de urgencia durante la intervención si aparece bradicardia persistente.",
                            "Si la paciente cursa entre 24+0 y 33+6 semanas y el procedimiento entraña riesgo significativo de parto pretérmino o deterioro materno, se considera administrar corticosteroides antenatales (betametasona 12 miligramos intramusculares cada 24 horas por dos dosis) con coordinación neonatológica. De igual forma, antes de cualquier cirugía mayor con feto viable se discute el plan contingente de emergencia por si ocurre desaceleración fetal refractaria.",
                            "El embarazo combinado con cirugía abdominal y neumoperitoneo conforma un estado de altísimo riesgo tromboembólico venoso. Por ello, las guías SAGES recomiendan aplicar dispositivos de compresión neumática intermitente desde antes de la inducción anestésica en todas las gestantes, valorar deambulación temprana y añadir tromboprofilaxis farmacológica con heparina de bajo peso molecular (ajustada a peso y función renal) cuando se cumplan criterios de riesgo adicional o inmovilización.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de trauma y cirugía no obstétrica en gestación",
                    "columnas": ["Escenario", "Prueba o técnica de elección", "Límite / precaución obligatoria"],
                    "filas": [
                        ["Trauma mayor >=20 sem", "ABCDE + desplazamiento izq. + TC si indicada", "No omitir TC; Kleihauer-Betke + anti-D si Rh negativo"],
                        ["Apendicitis sospechada", "USG compresión graduada -> RM sin gadolinio", "No diferir cirugía (perforación eleva muerte fetal a 20–35 %)"],
                        ["Colecistitis aguda", "Colecistectomía laparoscópica temprana", "Segura en cualquier trimestre; no posponer hasta posparto"],
                        ["Laparoscopía (SAGES)", "Entrada Hasson/Palmer, CO2 10–15 mmHg", "Posición lateral izq. >=20 sem; compresión neumática TVP"],
                        ["Analgesia posoperatoria", "Paracetamol, bloqueos y opioides cortos", "AINEs evitar >=20 sem; contraindicados >30 sem (FDA 2020)"],
                    ],
                },
                "banderas_rojas": [
                    "Asumir estabilidad fetal tras un trauma solo porque la madre mantiene presión arterial normal sin considerar la hipervolemia gestacional.",
                    "Retrasar o cancelar una tomografía abdominal necesaria en trauma mayor grave por temor infundado a la radiación diagnóstica.",
                    "Omitir la prueba de Kleihauer-Betke y la inmunoglobulina anti-D dentro de 72 horas en una gestante Rh negativa traumatizada.",
                    "Diferir una apendicectomía o colecistectomía aguda hasta después del parto aumentando riesgo de perforación, sepsis y pérdida fetal.",
                    "Prescribir AINEs sistémicos desde la semana 20 (oligohidramnios) o después de la semana 30 (cierre prematuro del conducto arterioso).",
                ],
                "perlas": [
                    "En trauma obstétrico, salvar primero a la madre es la mejor forma de salvar al feto: el choque materno compensado sacrifica antes la placenta.",
                    "El desprendimiento placentario puede presentarse incluso tras golpes abdominales menores y requiere mínimo 4 horas de monitoreo fetal desde viabilidad.",
                    "Ningún estudio diagnóstico de tomografía urgente indicado supera la dosis umbral teratogénica fetal; prioriza siempre el diagnóstico vital materno.",
                    "Según SAGES, la laparoscopía es segura en cualquier trimestre usando entrada Hasson o Palmer, presión de 10–15 mmHg y lateralización izquierda.",
                    "Una cirugía no obstétrica médicamente necesaria nunca debe posponerse solo por esperar al segundo trimestre si amenaza la salud materna.",
                    "La tromboprofilaxis mecánica con compresión neumática intermitente es obligatoria durante la cirugía laparoscópica de toda paciente embarazada.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al cuarto tema del bloque seis de R3: trauma y cirugía no obstétrica durante el embarazo. Veremos cómo equilibrar el cuidado agudo materno, la seguridad fetal y las técnicas quirúrgicas actuales.",
                "puentes": [
                    "Comencemos con la evaluación primaria ABCDE adaptada, el peligro de la hipervolemia gestacional y la detección de violencia.",
                    "Revisemos el trauma mayor, el desprendimiento placentario, la seguridad real de la tomografía y la profilaxis anti-D.",
                    "Analicemos la apendicitis aguda en la embarazada y por qué retrasar su diagnóstico y cirugía dispara la mortalidad fetal.",
                    "Abordemos ahora la patología biliar complicada, la pancreatitis y otras urgencias quirúrgicas no obstétricas.",
                    "Revisemos las reglas SAGES de laparoscopía segura, la anestesia y la restricción estricta de AINEs de la FDA 2020.",
                    "Cerremos con el monitoreo fetal perioperatorio de ACOG y la tromboprofilaxis obligatoria.",
                ],
                "cierre": "Estabiliza a la madre primero, utiliza la imagen adecuada sin demoras y recuerda que operar a tiempo protege mucho mejor al feto que esperar una perforación.",
            },
            "tarjetas": [
                card("En una gestante traumatizada, ¿qué porcentaje de volumen sanguíneo puede perder antes de desarrollar hipotensión arterial franca?", "Hasta 30 % de su volemia (aproximadamente 1,200 a 1,500 mL) debido a la expansión fisiológica plasmática, aunque el feto ya sufra hipoperfusión placentaria."),
                card("¿Cuál es la complicación obstétrica más frecuente causante de muerte fetal tras un traumatismo abdominal cerrado incluso de baja energía?", "El desprendimiento prematuro de placenta normoinserta (DPPNI), por la diferencia de elasticidad entre el miometrio elástico y la placenta relativamente rígida."),
                card("¿Cuál es la dosis estándar inicial de inmunoglobulina anti-D en una gestante Rh negativa tras trauma y qué volumen fetal neutraliza?", "300 microgramos dentro de las primeras 72 horas, suficiente para neutralizar hasta 30 mL de sangre fetal entera; se calcula dosis extra con la prueba de Kleihauer-Betke."),
                card("¿Cuántas horas mínimas de monitoreo cardiotocográfico electrónico exige un trauma abdominal en una gestante con feto viable?", "Mínimo 4 horas continuas en ausencia de síntomas, prolongándose hasta 24 horas si hay >=4 contracciones/h, sangrado, dolor uterino o mecanismo de alta energía."),
                card("¿Cuál es el estudio de imagen de primera elección y el de segunda elección sin radiación en sospecha de apendicitis aguda gestacional?", "Primera elección: ultrasonido abdominal de compresión graduada; segunda elección cuando el ultrasonido no es concluyente: resonancia magnética sin contraste con gadolinio."),
                card("¿Cómo varía la mortalidad fetal entre una apendicitis no complicada y una apendicitis perforada durante el embarazo?", "En apendicitis no complicada ronda 1 a 2 %, mientras que ante perforación con peritonitis y sepsis asciende drásticamente a 20–35 %."),
                card("Según las guías SAGES, ¿en qué trimestres es segura la laparoscopía y qué rango de presión de neumoperitoneo se recomienda?", "Es segura en los tres trimestres del embarazo, manteniendo una presión de insuflación de CO2 entre 10 y 15 mmHg (la mínima que brinde exposición segura)."),
                card("¿Qué dos vías de entrada abdominal y qué posición materna se prefieren en laparoscopía gestacional mayor a 20 semanas según SAGES?", "Acceso abierto (técnica de Hasson) o punción en el punto de Palmer (cuadrante superior izquierdo) ajustados a la altura uterina, con decúbito lateral izquierdo parcial."),
                card("¿Por qué la alerta FDA 2020 restringe los AINEs a partir de las semanas 20 y 30 de gestación en analgesia perioperatoria?", "Desde la semana 20 pueden inducir disfunción renal fetal y oligohidramnios; después de la semana 30 están contraindicados por riesgo de cierre prematuro del conducto arterioso."),
                card("¿Cuál es la posición correcta del cinturón de seguridad de tres puntos en el automóvil para prevenir lesión fetal por trauma?", "Banda pélvica colocada firmemente por debajo del abdomen grávido sobre las crestas ilíacas y banda diagonal pasando entre las mamas y sobre el hombro."),
                card("Según ACOG Committee Opinion 775, ¿cuál es el principio ético y clínico frente a una cirugía no obstétrica médicamente necesaria?", "Jamás debe negarse ni diferirse por el solo hecho de existir embarazo; solo las cirugías genuinamente electivas se postergan hasta después del nacimiento."),
                card("¿Qué tres requisitos simultáneos justifican realizar monitoreo fetal electrónico intraoperatorio continuo durante cirugía no obstétrica?", "Que el feto sea viable, que la colocación de sensores no invada el campo quirúrgico estéril y que haya equipo obstétrico-neonatal listo para cesárea urgente si ocurre bradicardia."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una segundigesta de 28 semanas sufre accidente automovilístico frontal. Llega con presión arterial 112/72 mmHg y frecuencia cardíaca de 96 lpm. ¿Qué interpretación clínica sobre el bienestar fetal es correcta?",
                    [
                        ("La normotensión materna descarta completamente hipovolemia y sufrimiento fetal", False, "La hipervolemia fisiológica oculta pérdidas hasta de 1,500 mL mientras la vasoconstricción uterina ya compromete al feto."),
                        ("Puede existir hipoperfusión placentaria o desprendimiento oculto aunque la madre mantenga presión normal", True, "Exacto: siempre se evalúa bienestar fetal, contracciones y signo de DPPNI tras trauma independientemente de signos vitales maternos normales."),
                        ("Solo existe riesgo fetal si la madre tiene fractura de fémur expuesta", False, "Incluso traumatismos cerrados menores pueden provocar desprendimiento placentario grave."),
                        ("La frecuencia cardíaca materna de 96 lpm indica choque clase IV irreversible", False, "En gestación puede estar ligeramente elevada basalmente; la clave es no confiarse ante cifras aparentemente estables."),
                    ],
                ),
                preg(
                    2,
                    "Tras una caída grave por escaleras con sospecha de lesión hepática o esplénica en una embarazada de 26 semanas hemodinámicamente compensada, el médico duda en pedir tomografía computarizada abdominal. ¿Qué conducta dictan ACOG y EAST?",
                    [
                        ("Prohibir toda radiación ionizante hasta después del parto sin importar el riesgo materno", False, "Retrasar el diagnóstico de lesiones internas graves incrementa severamente mortalidad materna y fetal."),
                        ("Realizar exclusivamente radiografía simple de cráneo y dar de alta", False, "No descarta hemorragia intraabdominal ni trauma visceral oculto."),
                        ("Solicitar la tomografía indicada sin demora porque las dosis diagnósticas son muy inferiores al umbral de daño fetal y el diagnóstico oportuno protege al binomio", True, "Correcto: nunca se debe omitir ni retrasar una tomografía médicamente indicada en trauma mayor gestante."),
                        ("Esperar 48 horas para comprobar si desciende la hemoglobina espontáneamente", False, "La observación ciega de posible sangrado esplénico o hepático activo pone en riesgo ambas vidas."),
                    ],
                ),
                preg(
                    3,
                    "Una gestante Rh negativa de 29 semanas sufre trauma abdominal cerrado con sangrado vaginal leve. ¿Qué prueba de laboratorio y profilaxis son indispensables?",
                    [
                        ("Prueba de Kleihauer-Betke (o citometría) para cuantificar hemorragia fetomaterna e inmunoglobulina anti-D 300 mcg dentro de las 72 h", True, "Exacto: 300 mcg cubren hasta 30 mL de sangre fetal entera y Kleihauer-Betke determina si se necesitan dosis adicionales."),
                        ("Únicamente biometría hemática de control a la semana siguiente", False, "No cuantifica sangrado fetomaterno ni previene isoinmunización Rh materna."),
                        ("Inmunoglobulina anti-D exclusivamente si se confirma que el padre es Rh negativo", False, "En urgencia traumática se administra empíricamente sin retrasar la ventana de 72 horas."),
                        ("Anticuerpos antinucleares y perfil tiroideo urgente", False, "No tienen relación con la prevención de enfermedad hemolítica perinatal."),
                    ],
                ),
                preg(
                    4,
                    "Una gestante de 25 semanas presenta dolor progresivo en flanco derecho, náusea y febrícula con sospecha de apendicitis aguda. El ultrasonido abdominal inicial resulta no concluyente. ¿Cuál es el siguiente paso diagnóstico ideal?",
                    [
                        ("Suspender valoración y administrar únicamente analgésicos opioides por una semana", False, "Enmascarar el dolor favorece perforación apendicular y dispara mortalidad fetal hasta 20–35 %."),
                        ("Solicitar tomografía de alta dosis con contraste oral e intravenoso como primera alternativa sin revisar resonancia", False, "Si existe resonancia disponible, debe preferirse por carecer de radiación ionizante."),
                        ("Programar laparoscopía diagnóstica únicamente después de las 37 semanas", False, "Diferir semanas una apendicitis aguda conduce a peritonitis fulminante y muerte fetal."),
                        ("Realizar resonancia magnética abdominal sin contraste con gadolinio", True, "Correcto: posee altísima sensibilidad/especificidad en embarazo sin exponer al feto a radiación ionizante ni gadolinio."),
                    ],
                ),
                preg(
                    5,
                    "Una gestante de 18 semanas ingresa por segundo episodio de colecistitis aguda litiásica en un mes. ¿Qué decisión terapéutica respaldan SAGES y ACOG?",
                    [
                        ("Colecistectomía laparoscópica temprana durante la misma hospitalización", True, "Correcto: el manejo quirúrgico oportuno en cualquier trimestre previene recaídas graves, pancreatitis biliar y hospitalizaciones repetidas."),
                        ("Manejo conservador obligatorio hasta seis meses después del parto", False, "La conducta expectante reiterada conlleva elevada tasa de recidiva grave, colangitis y pérdida fetal."),
                        ("Colocar únicamente catéter de nefrostomía percutánea derecha", False, "La nefrostomía es para obstrucción urinaria, no para patología vesicular litiásica."),
                        ("Indicar dieta rica en grasas para estimular el vaciamiento vesicular", False, "Provoca contracción dolorosa y empeora colecistitis o migración de cálculos al colédoco."),
                    ],
                ),
                preg(
                    6,
                    "Al preparar una laparoscopía en una paciente de 26 semanas de gestación siguiendo las guías SAGES, ¿qué combinación técnica es correcta?",
                    [
                        ("Punción ciega con aguja de Veress sobre el ombligo, CO2 a 22 mmHg y decúbito supino plano", False, "Eleva peligrosamente el riesgo de punción uterina, hipercapnia y compresión aortocava grave."),
                        ("Entrada abierta (Hasson) o punto de Palmer, presión de CO2 de 10–15 mmHg, lateralización izquierda parcial y compresión neumática intermitente", True, "Exacto: refleja puntualmente las adaptaciones seguras de SAGES para embarazadas."),
                        ("Omitir cualquier profilaxis contra trombosis venosa profunda por ser cirugía corta", False, "El embarazo más neumoperitoneo aumentan significativamente el riesgo tromboembólico."),
                        ("Usar tocólisis profiláctica sistemática en todas las pacientes sin contracciones", False, "No se recomienda tocólisis profiláctica de rutina sin actividad uterina documentada."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 31 semanas es operada de apendicectomía no complicada. Para controlar el dolor posoperatorio, ¿qué fármaco está estrictamente contraindicado según la alerta FDA 2020?",
                    [
                        ("Paracetamol intravenoso u oral en dosis terapéuticas estándar", False, "El paracetamol es la base analgésica segura durante los tres trimestres."),
                        ("Infiltración local de herida con bupivacaína en dosis segura", False, "La anestesia regional o infiltración local reduce el consumo de opioides sin riesgo ductal."),
                        ("Ketorolaco o ibuprofeno sistémicos por riesgo de cierre prematuro del conducto arterioso y oligohidramnios", True, "Exacto: los AINEs se evitan desde la semana 20 y se contraindican estrictamente después de la semana 30."),
                        ("Dosis mínimas cortas de morfina para dolor agudo intenso refractario", False, "Los opioides breves supervisados son preferibles a los AINEs en el tercer trimestre tardío."),
                    ],
                ),
                preg(
                    8,
                    "Según ACOG Committee Opinion 775, ¿cuándo se indica monitoreo cardiotocográfico electrónico continuo intraoperatorio en una cirugía no obstétrica?",
                    [
                        ("En todos los embarazos de cinco a siete semanas antes de la organogénesis", False, "Antes de la viabilidad fetal no procede monitoreo electrónico continuo ni cesárea de rescate."),
                        ("Solo cuando se prohíbe al equipo obstétrico ingresar al quirófano durante el procedimiento", False, "Sin equipo listo para intervenir, el monitoreo intraoperatorio carece de capacidad resolutiva."),
                        ("Únicamente si el procedimiento es menor a diez minutos bajo anestesia local tópica", False, "Un procedimiento tópico mínimo no suele requerirlo y la decisión depende de viabilidad y posibilidad de rescate."),
                        ("Cuando el feto es viable, es técnicamente posible sin invadir el campo y existe equipo listo para cesárea urgente en caso de compromiso", True, "Correcto: cumple exactamente los tres requisitos operativos establecidos por ACOG CO 775."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Trauma vehicular seguido de abdomen agudo quirúrgico a las 28 semanas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a una primigesta de 28 semanas Rh negativa tras colisión vehicular frontal. Presenta PA 110/70 mmHg, FC 98 lpm, leve dolor suprapúbico y cinturón mal colocado sobre el abdomen. ¿Cuál es tu primera acción integrada?",
                        "opciones": [
                            {"t": "Aplicar ABCDE con oxígeno y desplazamiento uterino izquierdo manual, pedir FAST (y TC si hay duda visceral), cuantificar Kleihauer-Betke con anti-D 300 mcg e iniciar monitoreo fetal continuo mínimo 4 h", "ok": True, "ir": "n2", "fb": "Manejo sobresaliente: no confías en signos vitales aparentemente normales y proteges tanto a la madre como al feto Rh positivo potencial."},
                            {"t": "Dar de alta de inmediato porque la presión arterial está normal y no hay fracturas visibles", "ok": False, "ir": "n1", "fb": "Omisión gravísima: puede existir desprendimiento placentario oculto e isoinmunización Rh."},
                            {"t": "Colocar únicamente una bolsa de hielo sobre el abdomen y prescribir ibuprofeno 600 mg cada 8 horas", "ok": False, "ir": "n1", "fb": "Doble error: omites evaluación traumática y prescribir AINEs a las 28 semanas viola la alerta FDA 2020 (oligohidramnios)."},
                        ],
                    },
                    "n2": {
                        "texto": "Descartado trauma visceral grave y normalizado el monitoreo inicial, en la observación de 12 horas la paciente desarrolla dolor intenso progresivo en flanco derecho, náusea, fiebre de 38.3 °C y defensa localizada. El ultrasonido abdominal es no concluyente. ¿Qué solicitas y decides?",
                        "opciones": [
                            {"t": "Esperar tres días más a que disminuya la leucocitosis fisiológica antes de evaluar cirugía", "ok": False, "ir": "n2", "fb": "Retrasar apendicitis en el tercer trimestre dispara riesgo de perforación y muerte fetal hasta 20–35 %."},
                            {"t": "Solicitar resonancia magnética sin gadolinio de urgencia y preparar exploración quirúrgica laparoscópica temprana si confirma apendicitis aguda", "ok": True, "ir": "n3", "fb": "Excelente secuencia diagnóstica: evitas radiación innecesaria y no demoras el control quirúrgico oportuno."},
                            {"t": "Administrar dosis altas de diclofenaco intramuscular y mandarla a reposo domiciliario", "ok": False, "ir": "n2", "fb": "AINEs están contraindicados por riesgo fetal desde semana 20 y enmascaras una perforación intraabdominal."},
                        ],
                    },
                    "n3": {
                        "texto": "La resonancia confirma apendicitis aguda edematosa no perforada. El equipo de cirugía y anestesiología entra a quirófano contigo. ¿Qué medidas clave de seguridad SAGES/ACOG/FDA aplicas?",
                        "opciones": [
                            {"t": "Veress ciego en el ombligo, CO2 a 20 mmHg, supino plano y ketorolaco posoperatorio", "ok": False, "ir": "n3", "fb": "Incumple simultáneamente SAGES, posición materna y alerta FDA 2020 de AINEs."},
                            {"t": "Suspender profilaxis trombótica y negar monitoreo fetal pre y posoperatorio", "ok": False, "ir": "n3", "fb": "Eleva riesgo de tromboembolia y omite detectar compromiso fetal o parto pretérmino."},
                            {"t": "Entrada Hasson o Palmer ajustada, CO2 10–15 mmHg, lateralización izquierda, compresión neumática intermitente, monitoreo fetal pre y posoperatorio (contingencia obstétrica lista) y analgesia con paracetamol/bloqueo evitando AINEs", "ok": True, "ir": "fin", "fb": "Ejecución ejemplar nivel R3: integras técnica SAGES, vigilancia fetal ACOG y farmacovigilancia FDA 2020."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Condujiste con éxito trauma mayor y cirugía no obstétrica en gestación avanzada integrando ABCDE materno, Kleihauer-Betke, imagen segura, laparoscopía SAGES, ACOG CO 775 y alerta FDA 2020.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Committee Opinion No. 775 — Nonobstetric Surgery During Pregnancy", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30913200/"},
                {"nombre": "SAGES Guidelines for the Use of Laparoscopy During Pregnancy", "anio": 2024, "url": "https://link.springer.com/article/10.1007/s00464-024-10810-1"},
                {"nombre": "EAST Practice Management Guidelines (Barraco et al.) — Injury in the Pregnant Patient", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/20622592/"},
                {"nombre": "Mendez-Figueroa et al. — Trauma in Pregnancy: An Updated Systematic Review (AJOG)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23333541/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b6-mortalidad-materna-mmeg",
            "numero": 5,
            "anio": "R3",
            "bloque": 6,
            "titulo": "Mortalidad materna y morbilidad materna extremadamente grave (MMEG)",
            "subtitulo": "Epidemiología y razón de mortalidad materna, criterios OMS Near-Miss de disfunción orgánica, modelo de las tres demoras y eslabones críticos, auditoría MPDSR con análisis causa raíz (ACR) y matriz AMFE, paquetes de seguridad y cultura justa",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Marco institucional de vigilancia y prevención de mortalidad materna y MMEG: indicadores de razón y letalidad, criterios OMS Near-Miss, eslabones de las tres demoras, auditoría ACR/AMFE, paquetes de respuesta rápida y cultura justa para segundas víctimas",
            "preguntaInicial": "Tu hospital registró en el último trimestre ocho casos de hemorragia masiva con transfusión mayor a cinco unidades y un fallecimiento por sepsis puerperal no reconocida en urgencias. ¿Cómo utilizas los criterios de morbilidad materna extremadamente grave (OMS Near-Miss), el modelo de las tres demoras y el análisis causa raíz para diseñar cambios sistémicos reales sin caer en cacería de culpables?",
            "resumen": {
                "intro": "Cada muerte materna constituye una tragedia familiar y un indicador contundente de la calidad y equidad del sistema de salud, pues una proporción muy elevada resulta evitable mediante intervenciones conocidas. Sin embargo, dado que en un hospital individual los fallecimientos absolutos son escasos, analizar únicamente muertes impide detectar patrones recurrentes con rapidez. El estudio estructurado de la morbilidad materna extremadamente grave (MMEG o maternal near-miss) multiplica la evidencia clínica disponible, expone fallas latentes en procesos de urgencias y tococirugía y permite implementar paquetes preventivos que interrumpen la cadena hacia el desenlace fatal.",
                "secciones": [
                    {
                        "titulo": "Epidemiología, definiciones internacionales y razón de mortalidad materna",
                        "rotulos": [
                            "Muerte materna directa frente a indirecta",
                            "Cálculo de la razón de mortalidad materna",
                            "Causas principales en México y a nivel global",
                            "Muerte tardía y exclusión de causas incidentales",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b6-svg-mortalidad-mmeg",
                            "Arquitectura de vigilancia materna hospitalaria: criterios OMS Near-Miss, tres demoras, análisis causa raíz/AMFE y cultura justa institucional.",
                        ),
                        "puntos": [
                            "La Organización Mundial de la Salud define muerte materna como el fallecimiento de una mujer durante el embarazo o dentro de los 42 días siguientes a su terminación, independientemente de la duración o localización del embarazo, por cualquier causa relacionada o agravada por la gestación o su manejo. Las muertes directas derivan de complicaciones obstétricas propias (hemorragia, trastornos hipertensivos, sepsis obstétrica o aborto inseguro); las indirectas provienen de enfermedades previas agravadas (cardiopatías, diabetes, neoplasias).",
                            "El indicador poblacional fundamental es la razón de mortalidad materna (RMM), calculada dividiendo el número total de muertes maternas en un periodo entre el total de nacidos vivos registrados en ese mismo lapso, multiplicado por 100,000. A diferencia de una tasa pura, la RMM emplea nacidos vivos en el denominador como aproximación operativa de los embarazos en riesgo y facilita comparaciones temporales e internacionales estandarizadas.",
                            "En México y América Latina las tres causas directas predominantes continúan siendo hemorragia obstétrica, trastornos hipertensivos del embarazo (preeclampsia con datos de severidad y eclampsia) y sepsis o infecciones puerperales, aunque las causas indirectas —cardiopatías descompensadas, enfermedad tromboembólica y comorbilidades metabólicas— ganan peso relativo creciente conforme aumenta la edad materna y la obesidad. Las muertes accidentales o incidentales quedan fuera del conteo de RMM.",
                            "Se denomina muerte materna tardía aquella ocurrida por causa obstétrica directa o indirecta después de los 42 días y antes de completar un año tras el término gestacional. Su vigilancia resulta esencial porque complicaciones como miocardiopatía periparto, suicidio posparto vinculado a depresión grave y eventos tromboembólicos tardíos suelen concentrarse más allá del puerperio clásico y permanecen subregistrados si solo se audita el periodo agudo.",
                        ],
                    },
                    {
                        "titulo": "Criterios de morbilidad materna extremadamente grave (OMS Near-Miss) e indicadores",
                        "rotulos": [
                            "Definición operativa de caso near-miss",
                            "Tres categorías OMS: clínica, laboratorio e intervención",
                            "Tamizaje de dos pasos ACOG/SMFM OCC #5",
                            "Índice de mortalidad y razón near-miss/muerte",
                        ],
                        "puntos": [
                            "La OMS define la morbilidad materna extremadamente grave (MMEG o near-miss) como aquella mujer que casi muere pero sobrevive a una complicación ocurrida durante el embarazo, el parto o los primeros 42 días posparto. Estudiar estos casos supera el subregistro y el temor punitivo, ofrece entre cinco y diez veces más eventos auditables por unidad médica y aporta el testimonio directo de las sobrevivientes sobre barreras de acceso y trato.",
                            "Para unificar comparaciones hospitalarias, los criterios OMS Near-Miss clasifican la disfunción orgánica grave en tres grupos: criterios clínicos (cianosis aguda, jadeo, choque, oliguria refractaria, pérdida de conciencia >12 horas, convulsiones incontrolables o ictericia con preeclampsia), criterios de laboratorio (saturación <90 % por >=60 minutos, lactato >5 mmol/L, plaquetas <50,000/mm³, creatinina >=3.5 mg/dL, bilirrubina >6 mg/dL o pH <7.1) e intervenciones críticas (transfusión >=5 concentrados eritrocitarios, intubación >=60 minutos, diálisis, vasopresores continuos, histerectomía por infección/hemorragia o reanimación cardiopulmonar).",
                            "En complemento, el Consenso Obstétrico ACOG/SMFM número 5 propone un cribado institucional pragmático de dos pasos para identificar morbilidad severa: primero detectar automáticamente cualquier ingreso a unidad de cuidados intensivos o transfusión de cuatro o más unidades de hemoderivados; después someter cada caso positivo a una revisión interdisciplinaria estructurada que determine si existieron oportunidades concretas de mejora en el proceso asistencial.",
                            "Los indicadores de desempeño hospitalario derivados de la MMEG revelan la capacidad resolutiva real: el índice de mortalidad (muertes maternas divididas entre la suma de casos near-miss más muertes, expresado en porcentaje) mide cuántas mujeres con falla orgánica letal fallecen; cuanto menor sea este porcentaje, mejor es la capacidad de rescate. De igual modo, una razón near-miss/muerte materna alta demuestra detección y respuesta hospitalaria efectivas.",
                        ],
                    },
                    {
                        "titulo": "Modelo de las tres demoras y análisis de eslabones críticos en la ruta materna",
                        "rotulos": [
                            "Demora 1: decisión de buscar atención médica",
                            "Demora 2: acceso físico y referencia efectiva",
                            "Demora 3: calidad y oportunidad intrahospitalaria",
                            "Cuarta demora y barreras de continuidad posparto",
                        ],
                        "puntos": [
                            "El modelo clásico de las tres demoras (Thaddeus y Maine) permite mapear con rigor dónde se quebró la cadena de supervivencia. La primera demora acontece en el hogar o la comunidad al retrasarse la decisión de buscar atención: desconocimiento de señales de alarma obstétrica (cefalea intensa, fosfenos, sangrado, fiebre o disnea), experiencias previas de maltrato obstétrico, factores culturales o falta de autonomía económica y familiar de la gestante.",
                            "La segunda demora consiste en el tiempo y obstáculos para alcanzar un establecimiento resolutivo: distancia geográfica prolongada, carencia de transporte de emergencia obstétrica, carreteras intransitables, costos de traslado o referencias burocráticas fallidas donde la paciente es rechazada de una unidad de primer nivel sin estabilización previa ni comunicación directa con el hospital receptor. Cada traslado sin vía venosa permeable ni coordinación multiplica la mortalidad.",
                            "La tercera demora ocurre dentro del hospital —y es responsabilidad directa del equipo clínico y directivo—: demora en el triage obstétrico, espera excesiva en sala de urgencias, falla en reconocer signos de choque compensado o sepsis sin fiebre, escasez de banco de sangre o uterotónicos, falta de quirófano disponible las 24 horas o indecisión quirúrgica para intervenir. En instituciones urbanas mexicanas, la tercera demora explica la mayor proporción de casos evitables.",
                            "Muchos sistemas añaden hoy la vigilancia de una cuarta etapa centrada en el egreso y seguimiento posparto: entrega incompleta de datos de alarma escritos, ausencia de control tensional dentro de las primeras 72 horas a siete días en mujeres con preeclampsia, falta de enlace a anticoncepción posparto eficaz o abandono de pacientes con cardiopatías o depresión grave. Prevenir muertes tardías exige extender los eslabones seguros más allá del alta hospitalaria.",
                        ],
                    },
                    {
                        "titulo": "Auditoría de casos (MPDSR), análisis causa raíz y matriz de fallas AMFE",
                        "rotulos": [
                            "Ciclo continuo de vigilancia y respuesta MPDSR",
                            "Análisis causa raíz centrado en el sistema",
                            "Enfoque prospectivo AMFE para anticipar fallas",
                            "Plan de acción medible con responsables y fechas",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Herramientas de seguridad del paciente: comparación operativa entre análisis causa raíz (reactivo) y análisis modal de fallos y efectos AMFE (prospectivo) para mitigar errores de sistema.",
                        ),
                        "puntos": [
                            "El marco internacional de Vigilancia y Respuesta a la Muerte Materna y Perinatal (MPDSR) de la OMS convierte la auditoría en un ciclo continuo obligatorio: identificación y notificación oportuna (dentro de 24 a 48 horas), revisión confidencial multidisciplinaria, formulación de recomendaciones específicas, implementación real y monitoreo de cumplimiento. Auditar sin ejecutar cambios ni verificar resultados solo genera archivos burocráticos estériles.",
                            "El análisis causa raíz (ACR) utiliza herramientas estructuradas como los cinco porqués o el diagrama de Ishikawa (espina de pescado) para rastrear factores humanos, de comunicación, equipamiento, protocolos, supervisión y organización. En lugar de detenerse en el error individual superficial («el residente no inició antibiótico»), el ACR descubre la causa latente sistémica («no existía alerta automática de sepsis ni antimicrobianos empíricos en el carro de choque de urgencias»).",
                            "Mientras el ACR es reactivo (ocurre tras un evento adverso o MMEG), el Análisis Modal de Fallos y Efectos (AMFE) es prospectivo: reúne al equipo antes del daño para recorrer paso a paso un proceso crítico —por ejemplo, activación nocturna de sangre O negativo o traslado a quirófano de preeclampsia eclámptica— asignando puntuación de severidad, ocurrencia y detectabilidad para priorizar rediseños donde el número de prioridad de riesgo sea mayor.",
                            "Toda auditoría de calidad debe concluir con un plan de acción específico, medible, alcanzable, relevante y con plazo definido (metas con responsable nominado, fecha límite e indicador de auditoría). Por ejemplo: en vez de recomendar ambiguamente «mejorar capacitación», se ordena «colocar paquete de antibiótico empírico en gaveta obstétrica de urgencias e iniciar simulacros trimestrales de Código Mater con medición de tiempo a dosis inicial <60 minutos».",
                        ],
                        "ejercicio": {
                            "pregunta": "En un ACR por una muerte séptica puerperal en urgencias, el comité propone como única acción correctiva «amonestar por escrito al médico interno que recibió a la paciente». ¿Por qué es una mala recomendación y cómo la reformulas?",
                            "respuesta": "Porque castigar al individuo en el extremo final oculta las fallas latentes del sistema y perpetúa el riesgo. La reformulo mediante diseño seguro: instalar alertas tempranas de signos vitales maternos (MEOWS), kit de cultivos y antibióticos empíricos <1 h en urgencias, supervisión activa obligatoria por residente superior y simulacros trimestrales medibles.",
                        },
                    },
                    {
                        "titulo": "Paquetes de seguridad obstétrica, Código Mater y prevención hospitalaria",
                        "rotulos": [
                            "Cuatro dominios de paquetes AIM / OMS",
                            "Código Mater, alerta MEOWS y carros rojos",
                            "Prevención primaria ambulatoria (AAS 150 mg)",
                            "Simulación interprofesional y listas de verificación",
                        ],
                        "puntos": [
                            "Los paquetes de seguridad obstétrica (como los promovidos por Alliance for Innovation on Maternal Health y la OMS) agrupan intervenciones basadas en evidencia en cuatro pilares operativos: preparación (equipos, carros, convenios de sangre), reconocimiento y prevención (sistemas de alerta temprana, tamizaje de riesgo de hemorragia), respuesta estandarizada (listas de acción y Código Mater) e informe y aprendizaje (debriefing y revisión de eventos).",
                            "El sistema de alerta temprana obstétrica modificada (MEOWS) utiliza códigos de color (parámetros amarillos y rojos) sobre signos vitales maternos —frecuencia respiratoria, saturación, presión arterial, pulso, temperatura, estado neurológico y uresis— para detectar deterioro fisiológico horas antes del paro. Al activarse criterios críticos se detona el Código Mater convocando en menos de dos minutos al equipo multidisciplinario con roles preasignados.",
                            "La prevención hospitalaria comienza desde el control prenatal oportuno: identificación de alto riesgo de preeclampsia para prescribir ácido acetilsalicílico 150 miligramos por la noche desde la semana 12 (antes de la 16) hasta la 36 conforme a la guía nacional vigente, tamizaje ecográfico de placenta previa o espectro de acretismo en pacientes con cesáreas previas, optimización de anemia ferropénica antes del parto y profilaxis antibiótica correcta en cesárea no electiva.",
                            "Contar con protocolos escritos en carpeta jamás salva vidas por sí solo; los equipos adquieren fluidez mediante simulacros regulares in situ (hemorragia masiva, eclampsia, distocia de hombros, sepsis y cesárea perimortem) con listas de verificación visibles en la pared, comunicación de bucle cerrado («repito: oxitocina 20 UI/1,000 mL iniciada») y medición sistemática de tiempos críticos como el paso del diagnóstico a la administración del antihipertensivo o del ácido tranexámico.",
                        ],
                    },
                    {
                        "titulo": "Cultura justa, segundas víctimas, consentimiento informado y bioética institucional",
                        "rotulos": [
                            "Cultura justa frente a culpa o impunidad",
                            "Atención estructurada a segundas víctimas",
                            "Comunicación abierta y honesta con la familia",
                            "Confidencialidad y liderazgo ético del R3",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Calidad asistencial y bioética clínica: integración de cultura de seguridad no punitiva, transparencia con pacientes y familias, aprendizaje organizacional y liderazgo médico.",
                        ),
                        "puntos": [
                            "Una cultura justa distingue con equidad entre tres conductas: el error humano involuntario (que requiere consuelo y mejora de procesos), la conducta de riesgo por atajos normalizados (que exige retroalimentación y entrenamiento) y la conducta temeraria dolosa (que sí amerita sanción proporcional). Este equilibrio fomenta el reporte voluntario de incidentes sin temor a represalias arbitrarias, requisito indispensable para aprender antes de que ocurra una tragedia.",
                            "Tras un evento crítico grave o una muerte materna, los profesionales de la salud involucrados suelen experimentar trauma psicológico agudo —el fenómeno de la segunda víctima—, manifestado por ansiedad, insomnio, culpa incapacitante, hipervigilancia o intención de abandonar la especialidad. Todo hospital debe instaurar un protocolo de apoyo emocional inmediato, relevo prudente de casos agudos durante el turno y seguimiento confidencial por salud mental.",
                            "La transparencia ética exige comunicar de manera compasiva, temprana, factual y libre de tecnicismos defensivos lo sucedido tanto a la paciente sobreviviente como a sus familiares, evitando especulaciones prematuras sobre culpables. Un diálogo honesto acompañado de disculpa empática por el sufrimiento vivido —respetando la normatividad legal institucional— honra la dignidad de la familia y reduce el resentimiento derivado del ocultamiento o la frialdad clínica.",
                            "La revisión de expedientes en comités de mortalidad materna y MMEG se protege bajo estricto anonimato y confidencialidad de datos personales; nunca se comparten fotografías, nombres ni números de expediente fuera de los canales institucionales autorizados. Como futuro especialista senior, el residente de tercer año modela el respeto a cada paciente, combate el trato deshumanizado y convierte cada caso crítico en docencia rigurosa para mejorar la seguridad colectiva.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas de vigilancia y prevención de mortalidad materna y MMEG",
                    "columnas": ["Herramienta / Indicador", "Qué mide o analiza", "Uso práctico institucional"],
                    "filas": [
                        ["RMM", "Muertes maternas / 100,000 nacidos vivos", "Tendencia epidemiológica anual y comparación poblacional"],
                        ["OMS Near-Miss", "Falla orgánica clínica, laboratorio o intervención", "Detecta 5–10 veces más casos evitables que la mortalidad"],
                        ["Índice de mortalidad", "Muertes / (Near-Miss + Muertes) × 100 %", "Evalúa capacidad real de rescate en terapia intensiva"],
                        ["Tres demoras", "Decisión, acceso físico y calidad hospitalaria", "Localiza eslabón exacto de falla en la ruta materna"],
                        ["ACR vs AMFE", "Reactivo (pos-evento) vs prospectivo (pre-evento)", "Rediseña sistemas, alertas MEOWS y paquetes de acción"],
                    ],
                },
                "banderas_rojas": [
                    "Convertir el comité de mortalidad materna en un tribunal punitivo que oculta fallas sistémicas y destruye el reporte voluntario de incidentes.",
                    "Archivar conclusiones de auditoría sin asignar acciones concretas, responsable nominado, fecha límite ni indicador verificable.",
                    "Auditar exclusivamente fallecimientos e ignorar los casos de MMEG (transfusión masiva >=5 U o ingreso a UCI), perdiendo la oportunidad de prevención.",
                    "Difundir datos identificables de pacientes, fotografías clínicas o expedientes durante sesiones académicas de revisión de casos.",
                    "Dejar sin apoyo emocional ni relevo al equipo clínico directamente involucrado en una muerte materna inesperada (segundas víctimas).",
                ],
                "perlas": [
                    "Las tres grandes causas directas en México siguen siendo hemorragia, trastornos hipertensivos y sepsis, con ascenso progresivo de causas indirectas.",
                    "Analizar MMEG multiplica la evidencia auditable e identifica fallas latentes con el testimonio vivo de la paciente que sobrevivió.",
                    "En hospitales urbanos de tercer nivel, la tercera demora (calidad y oportunidad intrahospitalaria) suele concentrar la mayoría de oportunidades de prevención.",
                    "La prevención de la preeclampsia comienza desde el primer trimestre: AAS 150 mg por la noche desde semana 12 hasta la 36 en mujeres de alto riesgo.",
                    "Los simulacros in situ con comunicación de bucle cerrado y tiempos medidos superan ampliamente a los protocolos archivados sin práctica.",
                    "Cultura justa no significa ausencia de responsabilidad: significa consolar el error humano, corregir conductas de riesgo y reservar sanción para la temeridad.",
                ],
            },
            "guion": {
                "entrada": "Concluimos el bloque seis de Ginecología y Obstetricia R3 examinando mortalidad materna y morbilidad materna extremadamente grave. Aquí damos el salto de la destreza quirúrgica individual al liderazgo sistémico de seguridad hospitalaria.",
                "puentes": [
                    "Comencemos por la epidemiología, la razón de mortalidad materna y la diferencia entre muertes directas, indirectas y tardías.",
                    "Revisemos los criterios OMS Near-Miss, el tamizaje ACOG/SMFM en dos pasos y el índice de mortalidad como termómetro de rescate.",
                    "Recorramos el modelo de las tres demoras y la vigilancia posparto para ubicar con precisión cada eslabón crítico.",
                    "Comparemos el análisis causa raíz reactivo con la matriz prospectiva AMFE dentro del ciclo MPDSR de la OMS.",
                    "Veamos cómo los paquetes de seguridad obstétrica, MEOWS, Código Mater y los simulacros previenen los desastres antes del colapso.",
                    "Cerremos con cultura justa, cuidado de segundas víctimas, transparencia compasiva y liderazgo ético del R3.",
                ],
                "cierre": "Cada near-miss bien estudiado es una vida futura que salvas: lidera equipos seguros, mide tus tiempos y nunca dejes que una tragedia quede sin aprendizaje real.",
            },
            "tarjetas": [
                card("¿Cómo se define el denominador exacto y el factor multiplicador de la razón de mortalidad materna (RMM)?", "Se divide el total de muertes maternas (durante embarazo o hasta 42 días posparto) entre el total de nacidos vivos del mismo periodo, multiplicado por 100,000."),
                card("¿Qué diferencia a una muerte materna directa, una indirecta y una muerte materna tardía según la OMS?", "Directa: por complicaciones propias del embarazo/parto/puerperio; indirecta: por enfermedad previa agravada por la gestación; tardía: ocurrida entre los días 43 y 364 tras el término del embarazo."),
                card("¿Qué tres dominios integran los criterios estandarizados de la OMS para clasificar un caso de morbilidad materna extremadamente grave (Near-Miss)?", "Criterios clínicos de falla orgánica, criterios de laboratorio de disfunción grave (ej. lactato >5 mmol/L, plaquetas <50,000/mm³) e intervenciones críticas (ej. transfusión >=5 U, diálisis, intubación o histerectomía)."),
                card("¿Qué dos disparadores automáticos recomienda el Consenso ACOG/SMFM número 5 para el primer paso del tamizaje de morbilidad materna severa?", "Cualquier ingreso a unidad de cuidados intensivos obstétricos o la transfusión de 4 o más unidades de hemoderivados, seguido de revisión interdisciplinaria en un segundo paso."),
                card("¿Qué indica un índice de mortalidad institucional bajo en la fórmula Muertes / (Near-Miss + Muertes) × 100 %?", "Refleja alta eficacia hospitalaria de rescate ante complicaciones que amenazan la vida: la mayoría de las pacientes con disfunción orgánica grave sobreviven."),
                card("En el modelo de las tres demoras de Thaddeus y Maine, ¿qué fallas engloba la tercera demora y cuál es su importancia hospitalaria?", "Incluye retrasos intrahospitalarios en triage, reconocimiento de choque o sepsis, disponibilidad de sangre/quirófano y decisión quirúrgica; concentra la mayor proporción de oportunidades evitables en hospitales."),
                card("¿Cuál es la diferencia operativa fundamental entre el análisis causa raíz (ACR) y el análisis modal de fallos y efectos (AMFE)?", "El ACR es reactivo (investiga fallas latentes tras ocurrir una muerte o MMEG), mientras que el AMFE es prospectivo (anticipa y prioriza fallas en un proceso antes de que cause daño)."),
                card("En la metodología MPDSR de la OMS, ¿qué convierte una auditoría de muerte materna en un verdadero ciclo de mejora?", "La fase de respuesta: traducir hallazgos en acciones específicas con responsable, fecha límite e indicador de cumplimiento medible, evitando archivar informes burocráticos sin cambios."),
                card("¿Para qué sirve un sistema de alerta temprana obstétrica modificada (MEOWS) en pisos de maternidad y urgencias?", "Para detectar mediante parámetros de color en signos vitales el deterioro fisiológico sutil (taquipnea, oliguria, taquicardia o hipertensión) horas antes del paro cardiorrespiratorio y activar Código Mater."),
                card("¿Qué dosis, horario y ventana de ácido acetilsalicílico previenen preeclampsia en pacientes identificadas con alto riesgo prenatal?", "150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 de gestación, conforme a la guía nacional GPC-IMSS-028-22."),
                card("Dentro del marco de cultura justa en seguridad del paciente, ¿qué tres tipos de conducta se distinguen y cómo se manejan?", "Error humano involuntario (consuelo y rediseño), conducta de riesgo por atajos (retroalimentación y capacitación) y conducta temeraria intencional (sanción justa y proporcional)."),
                card("¿Qué se entiende por síndrome de segunda víctima tras una muerte materna y qué obligación tiene la institución?", "El trauma psicológico agudo que sufre el personal de salud involucrado en un evento crítico grave; requiere apoyo emocional inmediato, relevo prudente del caso y seguimiento confidencial."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer fallece por miocardiopatía periparto descompensada a los 18 días de haber nacido su hijo. ¿Cómo se clasifica esta defunción para la vigilancia epidemiológica?",
                    [
                        ("Muerte incidental no contabilizable en la razón de mortalidad materna", False, "Las causas incidentales son accidentes externos no agravados ni provocados por la gestación."),
                        ("Muerte materna tardía excluida del registro de 42 días", False, "La muerte tardía ocurre después del día 42 y antes de cumplir el año."),
                        ("Muerte materna incluida dentro del numerador de la RMM (antes de los 42 días posparto)", True, "Exacto: ocurre dentro de los 42 días posteriores al término del embarazo y se relaciona directamente con la gestación."),
                        ("Aborto séptico no clasificable por edad gestacional", False, "No tiene relación alguna con aborto séptico."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de las siguientes pacientes cumple un criterio de intervención crítica de la OMS para ser registrada como caso de morbilidad materna extremadamente grave (Near-Miss)?",
                    [
                        ("Embarazada con náusea leve matutina en semana 10 tratada con piridoxina", False, "Es un síntoma fisiológico menor sin amenaza vital ni falla orgánica."),
                        ("Puérpera con hemorragia masiva que requirió transfusión de 6 concentrados eritrocitarios e histerectomía de urgencia", True, "Correcto: transfundir >=5 unidades e histerectomía por hemorragia o infección son criterios explícitos de intervención crítica OMS."),
                        ("Primigesta de término con cesárea electiva sin sangrado extra ni complicaciones", False, "Una cesárea electiva no complicada no representa morbilidad extremadamente grave."),
                        ("Paciente con infección urinaria baja ambulatoria resuelta en 3 días", False, "Cistitis no complicada sin sepsis ni disfunción orgánica queda fuera de MMEG."),
                    ],
                ),
                preg(
                    3,
                    "Un hospital de tercer nivel reporta en un año 2 muertes maternas y 38 casos de morbilidad materna extremadamente grave (OMS Near-Miss). ¿Cuál es su índice de mortalidad y qué refleja?",
                    [
                        ("5.0 %, lo que refleja una buena capacidad institucional de rescate ante disfunción orgánica grave", True, "Exacto: 2 / (38 + 2) × 100 = 5.0 %; una razón near-miss/muerte de 19:1 traduce respuesta oportuna eficaz."),
                        ("50.0 %, indicando colapso absoluto del servicio de urgencias", False, "El cálculo correcto no es 2 entre 4 sino 2 entre el total de 40 casos potencialmente letales."),
                        ("95.0 %, demostrando ausencia de terapia intensiva obstétrica", False, "95 % es la tasa de supervivencia de los casos extremadamente graves, no de mortalidad."),
                        ("0.2 %, indicando error aritmético sin utilidad hospitalaria", False, "El indicador se calcula en porcentaje sobre el total de casos near-miss más defunciones."),
                    ],
                ),
                preg(
                    4,
                    "Una gestante acude de inmediato a urgencias ante cefalea y sangrado, llega en 15 minutos, pero permanece sentada dos horas sin toma de signos vitales ni activación médica hasta que convulsiona. ¿Qué demora ocurrió?",
                    [
                        ("Primera demora atribuible exclusivamente a negligencia familiar", False, "La familia reconoció signos de alarma y buscó atención con prontitud."),
                        ("Segunda demora por distancia geográfica intransitable", False, "La paciente arribó en solo 15 minutos al establecimiento."),
                        ("Cuarta demora por ausencia de anticoncepción posparto", False, "Ocurrió antes del parto y dentro del hospital, no en el seguimiento posalta."),
                        ("Tercera demora intrahospitalaria por falla grave en triage y respuesta clínica oportuna", True, "Exacto: la tercera demora corresponde a deficiencias de atención dentro de la unidad de salud y suele ser la más prevenible."),
                    ],
                ),
                preg(
                    5,
                    "En una auditoría MPDSR de un caso near-miss por retraso transfusional nocturno, el comité decide mapear proactivamente el proceso entero de solicitud, cruce y traslado de sangre O negativo para corregir cuellos de botella antes de un próximo evento. ¿Qué herramienta emplea?",
                    [
                        ("Análisis Modal de Fallos y Efectos (AMFE) de carácter prospectivo", True, "Correcto: el AMFE evalúa severidad, ocurrencia y detectabilidad en cada paso para prevenir fallas futuras de sistema."),
                        ("Sanción disciplinaria anónima contra todo el personal de turno nocturno", False, "No analiza procesos ni mejora la logística de suministro hemático."),
                        ("Encuesta de satisfacción estética del edificio de maternidad", False, "Irrelevante para resolver tiempos críticos de transfusión en urgencias."),
                        ("Revisión exclusiva de bibliografía sin evaluar los tiempos reales del hospital", False, "El valor del AMFE radica en estudiar el flujo real local con equipos interprofesionales."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es el defecto más frecuente que convierte una sesión de análisis causa raíz (ACR) en un documento inútil?",
                    [
                        ("Invitar a enfermería, banco de sangre y anestesiología a opinar", False, "La participación multidisciplinaria es indispensable para entender las causas reales."),
                        ("Detenerse en la culpa individual o cerrar con recomendaciones vagas sin responsable, fecha ni indicador verificable", True, "Exacto: un ACR eficaz identifica causas latentes del sistema y fija metas concretas auditables."),
                        ("Utilizar el diagrama de Ishikawa o la técnica de los cinco porqués", False, "Ambas son herramientas validadas para profundizar más allá del síntoma superficial."),
                        ("Proteger la identidad y datos personales de la paciente revisada", False, "La confidencialidad es un deber ético y legal innegociable."),
                    ],
                ),
                preg(
                    7,
                    "¿Qué estrategia preventiva ambulatoria y hospitalaria reduce de forma comprobada la morbimortalidad materna por preeclampsia grave?",
                    [
                        ("Prescribir reposo estricto en cama y restricción total de sal desde el segundo trimestre", False, "Ni el reposo estricto ni la dieta hiposódica severa previenen la preeclampsia."),
                        ("Omitir mediciones de presión arterial hasta después de las 36 semanas", False, "Retrasa el diagnóstico oportuno durante el periodo crítico de mayor riesgo."),
                        ("Tamizaje de riesgo temprano con ácido acetilsalicílico 150 mg/noche desde sem 12 hasta 36, alertas MEOWS y seguimiento posparto temprano", True, "Correcto: combina prevención farmacológica basada en evidencia (GPC-IMSS-028-22) con detección oportuna anteparto y posparto."),
                        ("Indicar cesárea programada universal en todas las primigestas sanas", False, "Eleva morbilidad hemorrágica, infecciosa y acretismo en gestaciones futuras sin prevenir preeclampsia."),
                    ],
                ),
                preg(
                    8,
                    "Tras un fallecimiento materno inesperado en quirófano, ¿cuál actuación refleja una verdadera cultura justa institucional?",
                    [
                        ("Publicar los nombres del médico y la paciente en redes internas como advertencia", False, "Viola confidencialidad, destruye el reporte seguro y daña irreversiblemente la moral clínica."),
                        ("Ocultar el suceso a la familia afirmando que nunca hubo complicaciones graves", False, "La falta de transparencia vulnera la bioética clínica y aumenta el conflicto médico-legal."),
                        ("Ignorar el impacto emocional del equipo exigiendo que continúen operando sin relevo", False, "Desatender a las segundas víctimas incrementa errores inmediatos y deterioro psicológico."),
                        ("Analizar fallas latentes en sesión confidencial no punitiva, apoyar a las segundas víctimas, sancionar solo temeridad dolosa y dialogar honestamente con la familia", True, "Exacto: integra seguridad de sistemas, equidad moral, apoyo humano y respeto transparente a los dolientes."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Auditoría de morbilidad materna extremadamente grave por choque séptico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante el último trimestre tu hospital atendió una puérpera con sepsis grave que requirió ventilación mecánica por 48 h, norepinefrina y transfusión de 5 concentrados eritrocitarios, pero sobrevivió. Algunos colegas sugieren no revisarla porque «no se murió». ¿Cuál es tu postura como jefe de residentes?",
                        "opciones": [
                            {"t": "Darla por cerrada y felicitar al servicio porque no afectó el indicador de mortalidad", "ok": False, "ir": "n1", "fb": "Desperdiciar un caso near-miss oculta las mismas fallas sistémicas que producen la siguiente muerte materna."},
                            {"t": "Incluirla como caso de morbilidad materna extremadamente grave (criterios OMS Near-Miss y ACOG/SMFM OCC #5) y convocar revisión multidisciplinaria confidencial", "ok": True, "ir": "n2", "fb": "Liderazgo acertado: identificas múltiples criterios OMS Near-Miss y conviertes la supervivencia en oportunidad de prevención."},
                            {"t": "Enviar las capturas de pantalla del expediente completo por un grupo personal de mensajería para discutirla", "ok": False, "ir": "n1", "fb": "Infracción grave de confidencialidad y protección de datos personales en salud."},
                        ],
                    },
                    "n2": {
                        "texto": "En la revisión confidencial se documenta que la paciente consultó de inmediato, llegó en 20 minutos, pero esperó 110 minutos en urgencias con frecuencia respiratoria de 28 y presión 88/54 sin activar código ni recibir antibióticos. ¿Qué demora y causa raíz sistémica identificas?",
                        "opciones": [
                            {"t": "Tercera demora intrahospitalaria por ausencia de alerta temprana MEOWS, falta de kit antimicrobiano de primera hora y cuellos de botella en triage", "ok": True, "ir": "n3", "fb": "Diagnóstico sistémico exacto: pasas del síntoma superficial a las causas latentes corregibles."},
                            {"t": "Primera demora porque la paciente debió diagnosticarse sola en su domicilio", "ok": False, "ir": "n2", "fb": "La paciente actuó correctamente al acudir de inmediato al hospital."},
                            {"t": "No hubo ninguna falla; se recomienda solo escribir en acta que la enfermera tuvo mala suerte", "ok": False, "ir": "n2", "fb": "Atribuir fallas sistémicas a la «mala suerte» perpetúa el peligro para futuras pacientes."},
                        ],
                    },
                    "n3": {
                        "texto": "Al redactar las conclusiones del comité para dirección médica, además de observar que el residente de guardia quedó muy afectado y no durmió en dos días, ¿qué cierre integral propones?",
                        "opciones": [
                            {"t": "Amonestar públicamente al residente en el pase de visita y archivar el expediente sin seguimiento", "ok": False, "ir": "n3", "fb": "Enfoque punitivo contrario a cultura justa que además omite mejorar el sistema y daña a la segunda víctima."},
                            {"t": "Emitir una circular genérica diciendo «pongan más atención» sin fechas ni métricas", "ok": False, "ir": "n3", "fb": "Las recomendaciones ambiguas carecen de impacto verificable sobre tiempos críticos."},
                            {"t": "Implantar alerta MEOWS con responsable y meta (<60 min a antibiótico), efectuar AMFE en el flujo de urgencias, iniciar simulacros trimestrales y brindar apoyo confidencial de segunda víctima al equipo", "ok": True, "ir": "fin", "fb": "Gestión hospitalaria sobresaliente: unes ACR, AMFE prospectivo, cultura justa y soporte emocional."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la auditoría integral de MMEG: criterios OMS Near-Miss, análisis de la tercera demora, ACR más AMFE prospectivo, paquetes MEOWS/Código Mater y cultura justa con apoyo a segundas víctimas.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO — Evaluating the Quality of Care for Severe Pregnancy Complications: The WHO Near-Miss Approach", "anio": 2011, "url": "https://iris.who.int/"},
                {"nombre": "ACOG/SMFM Obstetric Care Consensus No. 5 — Severe Maternal Morbidity: Screening and Review", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27548555/"},
                {"nombre": "WHO — Maternal and Perinatal Death Surveillance and Response (MPDSR): Materials to Support Implementation", "anio": 2021, "url": "https://www.who.int/"},
                {"nombre": "WHO/FIGO/ICM Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://iris.who.int/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(6, build_lessons(), anio="R3")
