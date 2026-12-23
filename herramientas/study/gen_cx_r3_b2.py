"""Generador de Cirugía General R3 Bloque 2: Cirugía Hepatopancreatobiliar (HPB) Avanzada (Nivel R3).
Produce apps/study/galeria/cx-r3-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,850–2,100 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r3-b2-svg-resecciones-hepaticas",
        "Anatomía hepática quirúrgica y resecciones hepáticas",
        "Couinaud I–VIII · Brisbane 2000 · Pringle · PVC baja (<5 mmHg) · FLR e ISGLS",
        [
            (
                "Couinaud y Planos",
                "Línea de Cantlie y ocho segmentos funcionales",
                "Línea de Cantlie (fosa vesicular a cava) sigue la vena suprahepática media y separa hígado derecho (V–VIII) de izquierdo (II–IV); caudado (I) drena directo a la VCI.",
            ),
            (
                "Control Vascular",
                "Abordaje glissoniano vs. hiliar, Pringle y PVC baja",
                "Pringle intermitente: 15/5 min en hígado sano y 10/5 min en cirrosis o esteatosis. Mantener PVC <5 mmHg reduce de forma dramática el sangrado venoso retrógrado.",
            ),
            (
                "Remanente Futuro",
                "Umbrales seguros de volumen hepático remanente (FLR)",
                "FLR >=20 % en hígado sano, >=30 % tras quimioterapia prolongada o esteatosis relevante y >=40 % en cirrosis Child A bien compensada; evaluar también ICG R15.",
            ),
            (
                "Falla Poshepatectomía",
                "Definición ISGLS >= día 5 y prevención dirigida",
                "INR elevado e hiperbilirrubinemia concomitantes desde el día 5 (A: sin cambio; B: médico no invasivo; C: soporte invasivo). Sangrado persistente en Pringle apunta a suprahepáticas.",
            ),
        ],
        nota="La preservación de flujo de entrada portal, salida venosa suprahepática y drenaje biliar define un remanente funcional; el ligamento falciforme NO separa los hemohígados funcionales.",
    )
    write_clinical_svg(
        "cx-r3-b2-svg-neoplasias-hepaticas",
        "Neoplasias hepáticas primarias y metástasis colorrectales",
        "BCLC 2022 · Milán · CHC · CRLM 1 vs. 2 tiempos y liver-first · PVE / ALPPS",
        [
            (
                "CHC y BCLC 2022",
                "Integrar función hepática, hipertensión portal y tumor",
                "Resección si lesión única sin HTP severa ni hiperbilirrubinemia; criterios de Milán (1 <=5 cm o <=3 <=3 cm) para trasplante; BCLC B a TACE/selección; C a inmunoterapia.",
            ),
            (
                "CRLM Resecables",
                "La meta es margen R0 preservando el remanente futuro",
                "Sin límite rígido de número: margen >=1 mm basta si quedan >=2 segmentos contiguos con entrada, salida y vía biliar íntegras y FLR suficiente.",
            ),
            (
                "Secuencia Quirúrgica",
                "Un tiempo, clásico, liver-first o en dos tiempos",
                "Liver-first prioriza quimioterapia neoadyuvante y resección hepática antes del recto asintomático; dos tiempos (TSH) rescata enfermedad bilobar extensa.",
            ),
            (
                "Hipertrofia del FLR",
                "Embolización portal (PVE), doble embolización y ALPPS",
                "PVE ipsilateral hipertrofia 20–40 % en 4–6 semanas. La doble embolización venosa acelera ganancia; ALPPS logra 60–90 % en 1–2 semanas con mayor morbimortalidad.",
            ),
        ],
        nota="No prolongues la quimioterapia de conversión más allá del momento en que las metástasis colorrectales se vuelven resecables: oxaliplatino e irinotecán lesionan el remanente.",
    )
    write_clinical_svg(
        "cx-r3-b2-svg-reconstruccion-biliar",
        "Lesiones complejas de vía biliar y cáncer biliar",
        "Strasberg E1–E5 · Hepp-Couinaud · Klatskin (Bismuth-Corlette) · Cáncer de vesícula",
        [
            (
                "Lesiones E1–E5",
                "Controlar sepsis y estudiar anatomía vascular primero",
                "Drenar biloma y estabilizar sepsis antes de derivar a centro HPB. Colangiorresonancia define altura biliar y angio-TC detecta lesión asociada de arteria hepática derecha.",
            ),
            (
                "Hepp-Couinaud",
                "Hepaticoyeyunoanastomosis amplia sobre conducto izquierdo",
                "Descender placa hiliar en base de IVb expone la porción horizontal larga y bien vascularizada del conducto izquierdo para anastomosis mucosa-a-mucosa en Y de Roux de 50–70 cm.",
            ),
            (
                "Klatskin (I–IV)",
                "Drenaje selectivo del FLR y resección con caudado",
                "Drenar solo el remanente futuro cuando hay colangitis, desnutrición o FLR <30–40 %. Resección en bloque exige hepatectomía, linfadenectomía y lobectomía del caudado (I).",
            ),
            (
                "Vesícula Incidental",
                "Re-resección guiada por profundidad T en la pieza",
                "Tis/T1a: colecistectomía simple curativa. >=T1b (invade muscular): resección en bloque de segmentos IVb/V más linfadenectomía portal; vía biliar solo si margen cístico positivo.",
            ),
        ],
        nota="Nunca intentes reparar en campo inflamado una lesión biliar compleja fuera de un centro HPB: cada reparación fallida asciende la estenosis y compromete el pronóstico vital.",
    )
    write_clinical_svg(
        "cx-r3-b2-svg-cancer-pancreas",
        "Cáncer de páncreas, Whipple y complicaciones ISGPS",
        "NCCN resecabilidad · Neoadyuvancia · Arteria hepática derecha reemplazada · RAMPS · POPF",
        [
            (
                "Criterios NCCN",
                "Resecable, limítrofe y localmente avanzado en TC trifásica",
                "Limítrofe: contacto arterial <=180° (AMS/celíaco), AHC reconstruible o VP/VMS >180° reconstruible. Localmente avanzado: >180° arterial o trombosis venosa no reconstruible.",
            ),
            (
                "Neoadyuvancia y R0",
                "Terapia sistémica activa antes o después de resecar",
                "Limítrofe y localmente avanzado reciben mFOLFIRINOX o gemcitabina/nab-paclitaxel antes de reevaluar. Vigilar arteria hepática derecha reemplazada (nace de AMS en 15–20 %).",
            ),
            (
                "Whipple y RAMPS",
                "Control de margen uncinado y plano retroperitoneal",
                "Clásica y preservación pilórica son oncológicamente equivalentes; en cuerpo/cola, RAMPS asegura disección posterior de la AMS y ganglios N1 con márgenes limpios.",
            ),
            (
                "Escalas ISGPS",
                "Fístula pancreática, vaciamiento retardado y hemorragia",
                "POPF (amilasa drenaje >=3× día >=3): bioquímica (ex-A), B (cambia manejo) y C (reoperación/falla orgánica). PPH tardía (>24 h) exige angio-TC urgente por pseudoaneurisma.",
            ),
        ],
        nota="Ante un sangrado centinela por drenajes o sonda nasogástrica después del día 5 pos-Whipple, sospecha pseudoaneurisma por fístula pancreática: prioriza angiografía sobre laparotomía.",
    )
    write_clinical_svg(
        "cx-r3-b2-svg-quistes-pnet",
        "Neoplasias quísticas y neuroendocrinas pancreáticas",
        "Kyoto 2024 · IPMN, MCN, SCA y Frantz · USE (glucosa/CEA) · ENETS 2023 y Wirsung",
        [
            (
                "Diferencial Quístico",
                "Edad, sexo, comunicación ductal y aspecto radiológico",
                "Seroso (abuela, panal, benigno); mucinoso (madre, cuerpo/cola, sin comunicación, estroma ovárico); IPMN (abuelo, comunica con ducto); Frantz (hija, sólido-quístico, resecar).",
            ),
            (
                "IPMN Kyoto 2024",
                "Estigmas de alto riesgo vs. características preocupantes",
                "Alto riesgo (resecar): ictericia, nódulo >=5 mm, Wirsung >=10 mm o citología maligna. Preocupante (USE): >=3 cm, Wirsung 5–9 mm, crecimiento >=2.5 mm/año o DM reciente.",
            ),
            (
                "USE y Líquido",
                "Glucosa <=50 mg/dL y CEA >192 ng/mL definen mucinoso",
                "La glucosa intraquística <=50 mg/dL supera al CEA en precisión para distinguir quistes mucinosos de serosos; amilasa alta orienta a comunicación ductal o pseudoquiste.",
            ),
            (
                "PanNET (ENETS 2023)",
                "Funcionantes vs. no funcionantes y distancia al Wirsung",
                "Funcionantes (insulinoma, gastrinoma, glucagonoma, VIPoma): resecar tras control hormonal. No funcionantes >2 cm: resección formal; <=2 cm G1: vigilancia activa segura.",
            ),
        ],
        nota="La enucleación pancreática solo es segura si la lesión está a >=2–3 mm del conducto de Wirsung comprobado por ultrasonido intraoperatorio y no requiere linfadenectomía.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b2-anatomia-resecciones-hepaticas",
            "numero": 1,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Anatomía hepática quirúrgica y resecciones hepáticas",
            "subtitulo": "Segmentación de Couinaud, terminología Brisbane 2000, abordaje glissoniano vs. hiliar, maniobra de Pringle, PVC baja, transección parenquimatosa, FLR y falla hepática ISGLS",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Segmentación hepática de Couinaud, línea de Cantlie, maniobra de Pringle intermitente, PVC baja, umbrales de volumen remanente futuro (FLR) y criterios ISGLS",
            "preguntaInicial": "Planeas una hepatectomía derecha en un paciente de 62 años con antecedente de 6 ciclos de quimioterapia con oxaliplatino y volumen hepático remanente futuro calculado en 24 %: ¿cómo se define la anatomía quirúrgica que guiará la transección, qué límites de oclusión vascular y PVC baja aplicarás y por qué ese remanente obliga a reconsiderar la estrategia antes de entrar a quirófano?",
            "resumen": {
                "intro": "La cirugía hepática moderna dejó de depender de la anatomía superficial para basarse en la arquitectura segmentaria portal y venosa suprahepática descrita por Couinaud y estandarizada en Brisbane 2000. Para el residente de tercer año, dominar estos planos permite ejecutar resecciones anatómicas con menor hemorragia, controlar con precisión la isquemia-reperfusión mediante maniobra de Pringle o exclusión vascular selectiva y prevenir la complicación más temida tras una hepatectomía mayor: la falla hepática poshepatectomía definida por el grupo ISGLS.",
                "secciones": [
                    {
                        "titulo": "Segmentación de Couinaud, planos vasculares y terminología Brisbane 2000",
                        "rotulos": [
                            "Ocho segmentos funcionales",
                            "Línea de Cantlie y venas",
                            "Particularidad del caudado",
                            "Nomenclatura Brisbane 2000",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b2-svg-resecciones-hepaticas",
                            "Arquitectura funcional de Couinaud, control vascular intraoperatorio, umbrales de FLR y clasificación ISGLS de falla poshepatectomía.",
                        ),
                        "puntos": [
                            "La clasificación de Couinaud divide el hígado en ocho segmentos independientes (I–VIII), cada uno con su pedículo glissoniano (rama portal, arteria hepática y conducto biliar) envuelto en cápsula de Glisson. El plano portal transversal separa los segmentos superiores (II, IVa, VIII y VII) de los inferiores (III, IVb, V y VI), base de toda resección anatómica.",
                            "La línea de Cantlie (cisura principal) une el centro de la fosa vesicular con el borde izquierdo de la vena cava inferior suprahepática y sigue la vena suprahepática media. Divide el hígado derecho funcional (V–VIII) del izquierdo (II–IV); en cambio, el ligamento falciforme NO separa los hemohígados sino el sector lateral izquierdo (II–III) del medial (IV).",
                            "El lóbulo caudado (segmento I) ocupa una posición posterior autónoma abrazando la vena cava inferior. Recibe aporte portal y arterial bilateral y drena directo a la cava mediante venas hepáticas cortas (de Spiegel). Esa autonomía explica su hipertrofia en Budd-Chiari y su resección obligada en colangiocarcinoma hiliar.",
                            "La terminología Brisbane 2000 estandariza las resecciones: hepatectomía derecha (V–VIII), izquierda (II–IV), triseccionectomía derecha o extendida (IV–VIII ± I), izquierda extendida (II–IV, V y VIII ± I), seccionectomía lateral izquierda (II–III) y central (IV, V y VIII), evitando ambigüedades entre cirugía, radiología y oncología.",
                        ],
                    },
                    {
                        "titulo": "Pedículo portal, abordaje glissoniano y disección hiliar intrafascial",
                        "rotulos": [
                            "Anatomía portal e hiliar",
                            "Abordaje glissoniano (Takasaki)",
                            "Disección hiliar individual",
                            "Selección según patología",
                        ],
                        "puntos": [
                            "En el hilio hepático, la vena porta suele dividirse en una rama derecha corta y gruesa que penetra pronto al parénquima y una rama izquierda más larga con trayecto horizontal por la base del segmento IVb hasta el receso umbilical. Conocer la alta frecuencia de variantes anatómicas arteriales (arteria hepática derecha desde mesentérica superior o izquierda desde gástrica izquierda) y trifurcaciones biliares resulta indispensable antes de cualquier pinzamiento selectivo.",
                            "El abordaje pedicular glissoniano extrahepático (descrito por Takasaki) diseca los pedículos principales o seccionales en conjunto sin abrir la vaina fibrosa de Glisson para individualizar arteria, porta y conducto. Sus ventajas clave son un control vascular rápido, preservación de la anatomía de los conductos aberrantes dentro de la vaina, menor riesgo de lesión biliar iatrogénica contralateral y demarcación isquémica nítida del segmento objetivo en quirófano.",
                            "La disección hiliar intrafascial clásica individualiza, rodea y liga por separado la arteria hepática, la rama portal y el conducto biliar del lado a resecar antes de iniciar la transección parenquimatosa. Aunque consume más tiempo y expone mayor riesgo ante variantes biliares o vasculares, permite evaluar invasión proximal milimétrica y realizar reconstrucciones arteriales, venosas portales o derivaciones biliares con visibilidad anatómica completa.",
                            "La elección táctica depende de la indicación oncológica: en carcinoma hepatocelular o metástasis colorrectales alejadas del hilio, el abordaje glissoniano suele ser más veloz y seguro; en colangiocarcinoma hiliar, tumores centrales adheridos a la placa hiliar o lesiones que requieren resección en bloque de vía biliar y linfadenectomía formal, la disección hiliar intrafascial resulta obligatoria para asegurar márgenes microscópicos negativos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una resección de metástasis en los segmentos VI y VII utilizas el abordaje glissoniano extrahepático y controlas el pedículo posterior derecho. ¿Qué signo visual inmediato confirma que elegiste el pedículo correcto antes de cortar el parénquima?",
                            "respuesta": "Aparece una línea de demarcación isquémica nítida (cambio violáceo) limitada exactamente al sector posterior derecho (segmentos VI y VII), verificable además con ultrasonido Doppler intraoperatorio o fluorescencia negativa con verde de indocianina.",
                        },
                    },
                    {
                        "titulo": "Control vascular intraoperatorio: maniobra de Pringle y exclusión total",
                        "rotulos": [
                            "Técnica de Pringle",
                            "Límites sano vs. cirrótico",
                            "Exclusión vascular total",
                            "Sangrado venoso retrógrado",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Disciplina de campo quirúrgico, exposición costal amplia y control vascular sistemático durante una hepatectomía mayor abierta o mínimamente invasiva.",
                        ),
                        "puntos": [
                            "La maniobra de Pringle consiste en la oclusión temporal del ligamento hepatoduodenal a través del foramen de Winslow para interrumpir el flujo arterial hepático y venoso portal aferente. Antes de aplicarla siempre debe descartarse una arteria hepática izquierda aberrante en el epiplón menor (ligamento gastrohepático), pues seguiría irrigando el hígado izquierdo y mantendría sangrado arterial pese a un torniquete aparentemente correcto.",
                            "El pinzamiento intermitente supera al continuo porque reduce la lesión por isquemia-reperfusión. En hígado sano se emplean ciclos de 15 minutos de pinzamiento por 5 minutos de reperfusión, tolerando usualmente entre 60 y 120 minutos acumulados; en hígado cirrótico, colestásico, esteatósico o dañado por quimioterapia, los ciclos deben acortarse a 10 minutos de oclusión por 5 de reperfusión con límites acumulados mucho más conservadores (30 a 60 minutos).",
                            "La exclusión vascular total (TVE) añade al Pringle el pinzamiento de la vena cava inferior infrahepática y suprahepática para resecar tumores que invaden la confluencia hepato-caval. Exige prueba previa de tolerancia hemodinámica junto con anestesiología porque el retorno venoso cae abruptamente entre 40 % y 50 %. Cuando el tumor respeta la cava, la exclusión vascular selectiva con control extraparenquimatoso de venas suprahepáticas evita esa inestabilidad.",
                            "Una regla práctica vital en quirófano indica que si tras aplicar una maniobra de Pringle efectiva persiste hemorragia abundante de sangre oscura no pulsátil, el origen no es arterial ni portal sino retrógrado desde las venas suprahepáticas o la vena cava inferior. En ese escenario insistir en apretar el pedículo solo agrava la isquemia; corresponde optimizar la presión venosa central y reparar directamente la brecha venosa.",
                        ],
                    },
                    {
                        "titulo": "Anestesia con PVC baja y tecnologías de transección parenquimatosa",
                        "rotulos": [
                            "Fisiología de PVC baja",
                            "Cuidados anestésicos y renal",
                            "Crush-clamp y disector CUSA",
                            "Energía, clips y aerostasis",
                        ],
                        "puntos": [
                            "La presión venosa central (PVC) baja —idealmente menor de 5 mmHg (rango práctico 2–4 mmHg)— constituye la medida anestésica más eficaz para reducir el sangrado durante la transección parenquimatosa. Como las venas suprahepáticas carecen de válvulas, cualquier aumento en la presión auricular derecha se transmite directo hacia los sinusoides expuestos; mantener PVC baja colapsa esas venas, mejora la visibilidad de los planos y disminuye significativamente las transfusiones.",
                            "Para lograr PVC baja se combinan restricción hídrica relativa previa a la transección, posición leve en Trendelenburg invertido, ventilación con presión positiva teleespiratoria baja y, si persiste alta, nitroglicerina o diuréticos titulados en estrecha comunicación con anestesiología. Una vez finalizada la transección y confirmada la hemostasia se repone volumen guiado por metas para proteger la perfusión renal, sin olvidar el riesgo de embolia aérea en brechas venosas mayores.",
                            "No existe una única herramienta superior en todos los casos para transecar el parénquima: la técnica clásica de crush-clamp (fractura controlada con pinza de Kelly o Pean) resulta rápida, barata y eficaz en hígados blandos o fibrosos, mientras que el disector ultrasónico CUSA fragmenta selectivamente los hepatocitos por cavitación y preserva estructuras ricas en colágeno (vasos y conductos biliares) para ligarlos o cliparlos bajo visión directa.",
                            "Los dispositivos de energía avanzada —bisturí armónico, selladores bipolares y radiofrecuencia— junto con el hidrojet complementan la transección y acortan el tiempo en hepatectomías laparoscópicas o robóticas. Toda estructura mayor de 2 a 3 mm se controla con clips metálicos o poliméricos, engrapadoras vasculares lineales en venas suprahepáticas o suturas continuas de polipropileno 4-0/5-0; al concluir se realiza prueba de fuga biliar con gasa limpia o solución.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una hepatectomía derecha abierta con Pringle aplicado, la superficie de corte sangra de manera oscura y continua cada vez que el ventilador realiza una inspiración profunda, y el monitor registra PVC de 11 mmHg. ¿Qué ajuste inmediato priorizas con anestesiología?",
                            "respuesta": "Suspender transitoriamente la carga rápida de cristaloides, disminuir la PEEP, colocar leve Trendelenburg invertido y considerar vasodilatación controlada para descender la PVC por debajo de 5 mmHg; si se trata de un desgarro suprahepático mayor, controlar temporalmente con compresión suave y suturar con polipropileno fino.",
                        },
                    },
                    {
                        "titulo": "Volumen hepático remanente futuro (FLR) y reserva funcional preoperatoria",
                        "rotulos": [
                            "Volumetría y FLR estandarizado",
                            "Umbrales sano, quimio y cirrosis",
                            "Calidad parenquimatosa y MASLD",
                            "Pruebas dinámicas (ICG R15)",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-masld-fibrosis-hepatica",
                            "La esteatosis, la fibrosis asociada a enfermedad metabólica y el daño por quimioterapia reducen la reserva regenerativa del remanente hepático y elevan el FLR mínimo exigido.",
                        ),
                        "puntos": [
                            "La resección segura depende menos de cuánto hígado se extrae y más de la cantidad y calidad del volumen hepático remanente futuro (FLR) que permanece perfundido y drenado. Mediante volumetría por tomografía trifásica o resonancia se recomienda calcular el FLR estandarizado (sFLR), dividiendo el volumen remanente medido entre el volumen hepático total estimado por área de superficie corporal, evitando sesgos por hepatomegalia tumoral.",
                            "Los umbrales internacionales exigidos para evitar insuficiencia hepática se estratifican según la salud intrínseca del parénquima: al menos 20 % en un hígado completamente sano sin quimioterapia previa; al menos 30 % en pacientes con esteatosis moderada a severa, colestasis tratada o exposición prolongada a quimioterapia citotóxica; y al menos 40 % en hígados cirróticos Child-Pugh A bien compensados sin hipertensión portal clínicamente significativa.",
                            "La enfermedad hepática esteatósica asociada a disfunción metabólica (MASLD), la esteatohepatitis inducida por irinotecán y el síndrome de obstrucción sinusoidal por oxaliplatino deterioran gravemente la regeneración hepatocitaria pese a pruebas bioquímicas basales normales. Por ello, ante un FLR limítrofe en estos escenarios no basta con avanzar al quirófano: deben considerarse biopsia del parénquima no tumoral y técnicas de hipertrofia preoperatoria como embolización de vena porta.",
                            "Las pruebas funcionales dinámicas complementan a la volumetría: la tasa de retención del verde de indocianina a los 15 minutos (ICG R15) evalúa excreción canalicular y flujo hepático. En criterios clásicos orientados a cirróticos (Makuuchi), una retención menor de 10 % permite hepatectomías mayores, entre 10 % y 19 % restringe a seccionectomía o bisegmentectomía, mientras valores mayores de 30 % a 40 % solo autorizan enucleaciones o ablaciones locales.",
                        ],
                    },
                    {
                        "titulo": "Prevención, diagnóstico y gradación de la falla hepática poshepatectomía (ISGLS)",
                        "rotulos": [
                            "Definición ISGLS >= día 5",
                            "Grados A, B y C",
                            "Criterio 50-50 y diferenciales",
                            "Prevención y rescate en UCI",
                        ],
                        "puntos": [
                            "El grupo internacional de cirugía hepática (ISGLS 2011) define la falla hepática poshepatectomía (PHLF) como el deterioro adquirido en la capacidad de síntesis, excreción y detoxificación del hígado caracterizado por INR elevado e hiperbilirrubinemia concomitantes —por arriba de los límites normales locales— en el día 5 posoperatorio o después. Se eligió ese día porque las alteraciones transitorias normales de la resección alcanzan su pico antes y tienden a resolverse.",
                            "La gravedad ISGLS se clasifica estrictamente por impacto terapéutico: Grado A presenta alteraciones de laboratorio sin requerir cambios en el manejo habitual; Grado B exige desviaciones no invasivas del curso regular (albúmina, diuréticos, plasma fresco en sangrado, vitamina K, lactulosa o vigilancia extendida en cuidados intermedios); y Grado C demanda intervenciones invasivas como ventilación mecánica, terapia de reemplazo renal, radiología intervencionista, reoperación o soporte hepático en terapia intensiva.",
                            "El clásico criterio 50-50 de Balzan (tiempo de protrombina menor de 50 % e hiperbilirrubinemia mayor de 50 µmol/L, equivalente a ~3 mg/dL en el día 5) identifica subgrupos de mortalidad crítica (~59 %). Antes de etiquetar PHLF primaria deben descartarse causas corregibles que la simulan: obstrucción o fuga biliar, colección infectada con sepsis intraabdominal, trombosis de vena porta o arteria hepática (evaluables con Doppler urgente) y congestión venosa de salida.",
                            "La prevención es infinitamente superior al rescate: optimizar nutrición y colestasis preoperatoria, lograr FLR adecuado mediante embolización portal si es insuficiente, minimizar pérdidas sanguíneas y transfusiones con PVC baja, respetar límites de Pringle y aplicar principios ERAS hepáticos (suspensión de alcohol y tabaco cuatro semanas antes, movilización precoz y vigilancia estricta de lactato, amonio y glucemia). En PHLF C refractaria sin contraindicación oncológica puede valorarse rescate con trasplante.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente posoperado de triseccionectomía derecha presenta en el día 5 posoperatorio bilirrubina total de 4.2 mg/dL, INR de 1.9, ascitis moderada y encefalopatía grado I; responde a lactulosa, albúmina y diuréticos sin requerir ventilación ni diálisis. ¿Cómo lo clasificas según ISGLS y qué estudio inmediato debes pedir?",
                            "respuesta": "Clasifica como falla hepática poshepatectomía ISGLS Grado B (desviación clínica con manejo exclusivamente no invasivo). Debes solicitar de inmediato ultrasonido Doppler hepático o angio-TC para descartar trombosis vascular, obstrucción biliar o sepsis abdominal tratable.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: parámetros clave de seguridad en cirugía hepática mayor",
                    "columnas": ["Parámetro", "Hígado sano", "Esteatosis / posquimio", "Cirrosis Child A"],
                    "filas": [
                        ["FLR mínimo (sFLR)", ">=20 %", ">=30 %", ">=40 %"],
                        ["Pringle intermitente (pinza / pausa)", "15 min / 5 min", "10–15 min / 5 min", "10 min / 5 min"],
                        ["Tiempo acumulado habitual Pringle", "60–120 min", "45–60 min", "30–45 min"],
                        ["PVC meta durante transección", "<5 mmHg (2–4 mmHg)", "<5 mmHg (2–4 mmHg)", "<5 mmHg (sin hipoperfusión)"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una hepatectomía mayor con FLR <20 % en hígado sano, <30 % tras quimioterapia/esteatosis o <40 % en cirrosis sin estrategia previa de hipertrofia.",
                    "Mantener la maniobra de Pringle continua o apretar aún más el torniquete cuando el sangrado es oscuro, continuo y proviene de las venas suprahepáticas o de la cava.",
                    "Omitir identificar una arteria hepática izquierda reemplazada en el epiplón menor antes del pinzamiento del ligamento hepatoduodenal o una derecha reemplazada junto al colédoco.",
                    "Atribuir hiperbilirrubinemia e INR elevado en el día 5 únicamente a 'poco remanente' sin descartar por Doppler/TC trombosis portal, arterial o fuga biliar séptica.",
                    "Permitir sobrecarga hídrica con PVC >8–10 mmHg durante la transección parenquimatosa multiplicando la hemorragia venosa y las transfusiones alogénicas.",
                ],
                "perlas": [
                    "La línea de Cantlie (fosa vesicular a borde izquierdo de la cava) sigue la vena suprahepática media; el ligamento falciforme NO separa los hemohígados funcionales.",
                    "El segmento I (caudado) posee drenaje venoso directo a la vena cava inferior mediante venas cortas y recibe aporte vascular portal bilateral.",
                    "El abordaje glissoniano extrahepático delimita segmentos rápidamente y reduce el riesgo de lesión biliar contralateral, mientras el hiliar es obligatorio en cáncer hiliar.",
                    "Durante la maniobra de Pringle intermitente, el sangrado venoso oscuro persistente delata origen retrógrado suprahepático o caval y exige optimizar PVC baja (<5 mmHg).",
                    "Los umbrales de volumen hepático remanente futuro (FLR) son >=20 % sano, >=30 % posquimioterapia o esteatosis y >=40 % en cirrosis Child A.",
                    "Según ISGLS 2011, la falla hepática poshepatectomía exige INR elevado e hiperbilirrubinemia desde el día 5: A sin cambios, B médico no invasivo y C soporte invasivo.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el segundo bloque de Cirugía General R3 entrando al terreno de la cirugía hepatopancreatobiliar avanzada. En este primer tema vas a dominar el mapa tridimensional del hígado, cómo controlar la sangre sin lesionar el remanente y cómo evitar la falla hepática poshepatectomía.",
                "puentes": [
                    "Empecemos revisando la segmentación de Couinaud, la línea de Cantlie, las venas suprahepáticas y la terminología estandarizada de Brisbane dos mil.",
                    "Acerquémonos ahora al hilio hepático para contrastar el abordaje glissoniano extrahepático de Takasaki frente a la disección hiliar intrafascial individualizada.",
                    "Pasemos al control vascular intraoperatorio: límites seguros de la maniobra de Pringle en hígado sano frente a cirrótico, exclusión vascular total y cómo interpretar el sangrado retrógrado.",
                    "Veamos el trabajo en equipo con anestesiología para sostener una presión venosa central menor de cinco milímetros de mercurio y elegir entre pinza, ultrasonido o energía al transecar el parénquima.",
                    "Analicemos la regla más importante antes de cortar un milímetro de hígado: los umbrales de volumen hepático remanente futuro según calidad parenquimatosa y las pruebas dinámicas.",
                    "Cerremos integrando la prevención, el diagnóstico diferencial y los tres grados de gravedad de la falla hepática poshepatectomía según el consenso internacional.",
                ],
                "cierre": "Recuerda que un buen cirujano hepatobiliar no presume cuánto hígado logra extirpar, sino la salud, el volumen y la perfusión impecable del remanente que deja funcionando. Domina estos planos y entrarás seguro a cualquier hepatectomía mayor.",
            },
            "tarjetas": [
                card("¿Qué estructura venosa mayor recorre la línea de Cantlie y qué hemohígados funcionales separa exactamente?", "La vena suprahepática media (trazada de la fosa vesicular al borde izquierdo de la VCI); separa el hígado derecho funcional (segmentos V–VIII) del izquierdo (II–IV)."),
                card("¿Por qué el segmento I (lóbulo caudado) se hipertrofia en el síndrome de Budd-Chiari y debe resecarse en colangiocarcinoma hiliar?", "Por su drenaje venoso autónomo directo hacia la VCI mediante venas cortas de Spiegel, su aporte portal/arterial bilateral y sus conductos que drenan en la confluencia."),
                card("En terminología Brisbane 2000, ¿qué segmentos comprende una triseccionectomía derecha (hepatectomía derecha extendida) vs. seccionectomía lateral izquierda?", "Triseccionectomía derecha: segmentos IV, V, VI, VII y VIII (± I). Seccionectomía lateral izquierda: únicamente segmentos II y III."),
                card("¿Cuándo prefieres la disección hiliar intrafascial individualizada sobre el abordaje pedicular glissoniano extrahepático (Takasaki)?", "En colangiocarcinoma hiliar, tumores adheridos a la placa hiliar o cuando se requiere resección/reconstrucción vascular o biliar proximal y linfadenectomía formal."),
                card("¿Qué intervalos de maniobra de Pringle intermitente se recomiendan en hígado sano frente a un hígado cirrótico o esteatósico severo?", "Hígado sano: 15 min de oclusión / 5 min de reperfusión (~60–120 min acumulados). Cirrótico o esteatósico: 10 min / 5 min (límite acumulado ~30–45 min)."),
                card("Si durante una hepatectomía con maniobra de Pringle bien aplicada persiste sangrado abundante oscuro y continuo, ¿cuál es su origen anatómico?", "Flujo venoso retrógrado desde las venas suprahepáticas o la vena cava inferior (no arterial ni portal); debe optimizarse la PVC baja y reparar el defecto venoso."),
                card("¿Qué valor de presión venosa central (PVC) se persigue durante la transección parenquimatosa y qué complicación específica debe vigilarse?", "PVC <5 mmHg (idealmente 2–4 mmHg) para colapsar las venas suprahepáticas avalvuladas; deben vigilarse la hipoperfusión renal y el riesgo de embolia aérea venosa."),
                card("¿En qué principio físico se basa el disector ultrasónico CUSA para ofrecer seguridad durante la transección hepática?", "Fragmenta selectivamente hepatocitos ricos en agua mediante cavitación ultrasónica preservando vasos y conductos ricos en colágeno para ligarlos o cliparlos bajo visión directa."),
                card("¿Cuáles son los tres umbrales mínimos estándar de volumen hepático remanente futuro (FLR) según la calidad del parénquima?", ">=20 % en hígado sano, >=30 % tras quimioterapia prolongada o esteatosis significativa, y >=40 % en cirrosis Child-Pugh A bien compensada."),
                card("¿Qué mide la tasa de retención de verde de indocianina a 15 minutos (ICG R15) y qué umbral permite hepatectomía mayor en cirrosis?", "Evalúa la función excretora y el flujo hepático; según criterios de Makuuchi, un ICG R15 <10 % suele autorizar resecciones hepáticas mayores."),
                card("¿Cómo define el grupo ISGLS (2011) la falla hepática poshepatectomía y qué diferencia los grados A, B y C?", "INR elevado e hiperbilirrubinemia concomitantes desde el día >=5 posoperatorio. Grado A: sin cambio clínico; B: manejo médico no invasivo; C: soporte o intervención invasiva."),
                card("¿Qué valores definen el criterio 50-50 de Balzan en el día 5 poshepatectomía y qué mortalidad hospitalaria predice aproximadamente?", "Tiempo de protrombina <50 % junto con bilirrubina sérica >50 µmol/L (~3 mg/dL) en el día 5; se asocia clásicamente con mortalidad posoperatoria cercana a 59 %."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Durante una hepatectomía abierta para resecar un tumor confinado a los segmentos V, VI, VII y VIII, un residente menor señala el ligamento falciforme como el plano que separa el hígado derecho del izquierdo. ¿Cuál es la corrección anatómica exacta?",
                    [
                        ("El ligamento falciforme solo separa los segmentos VI y VII del caudado", False, "El sector posterior derecho se ubica lateral a la fisura derecha, sin relación con el ligamento falciforme."),
                        ("El plano funcional derecho-izquierdo es la línea de Cantlie (fosa vesicular a borde izquierdo de la VCI), que contiene la vena suprahepática media; el falciforme separa los sectores lateral y medial izquierdos", True, "Exacto: la línea de Cantlie sigue la vena suprahepática media y separa los segmentos V–VIII de II–IV; el falciforme separa II–III de IV."),
                        ("La separación entre ambos hemohígados sigue el eje exacto de la vena suprahepática derecha", False, "La vena suprahepática derecha divide el sector anterior derecho (V/VIII) del posterior derecho (VI/VII)."),
                        ("El segmento IVb pertenece al hígado derecho funcional según la terminología Brisbane 2000", False, "El segmento IV (a y b) forma el sector medial del hígado izquierdo funcional."),
                    ],
                ),
                preg(
                    2,
                    "Un varón de 64 años con metástasis hepáticas colorrectales recibió 8 ciclos de FOLFOX y presenta esteatosis moderada en la resonancia. La volumetría por TC estima un FLR estandarizado de 23 % tras una proyectada hepatectomía derecha. ¿Cuál es la conducta preoperatoria más segura?",
                    [
                        ("No proceder directamente a hepatectomía derecha porque tras quimioterapia prolongada y esteatosis se requiere un FLR >=30 %; indicar estrategia de hipertrofia (como embolización portal)", True, "Correcto: el daño sinusoidal y la esteatosis elevan el umbral de seguridad a >=30 %, por lo que operar con 23 % conlleva alto riesgo de falla hepática poshepatectomía."),
                        ("Operar de inmediato porque cualquier remanente mayor de 20 % garantiza recuperación segura sin importar la quimioterapia", False, "El umbral de 20 % aplica únicamente a parénquima completamente sano sin daño quimioterápico ni esteatosis."),
                        ("Sustituir la volumetría por medición simple de AST/ALT y operar si son menores de dos veces el límite normal", False, "Las transaminasas basales normales no descartan lesión sinusoidal por oxaliplatino ni esteatohepatitis."),
                        ("Aplicar exclusión vascular total intraoperatoria para compensar el bajo volumen remanente", False, "La exclusión vascular total reduce hemorragia retrógrada pero no aumenta la masa funcional hepática remanente."),
                    ],
                ),
                preg(
                    3,
                    "En una hepatectomía izquierda en paciente con cirrosis compensada Child-Pugh A, aplicas la maniobra de Pringle intermitente. ¿Qué esquema de oclusión y reperfusión se considera más seguro para minimizar la lesión por isquemia-reperfusión en este parénquima?",
                    [
                        ("Oclusión continua de 45 minutos sin intervalos de reperfusión", False, "El pinzamiento continuo prolongado en cirrosis precipita necrosis hepatocitaria grave y falla hepática."),
                        ("Ciclos de 25 minutos de pinzamiento por 2 minutos de reperfusión", False, "El tiempo de oclusión es excesivo y la reperfusión insuficiente para lavar metabolitos tóxicos."),
                        ("Ciclos cortos de 10 minutos de oclusión por 5 minutos de reperfusión, respetando un tiempo acumulado conservador", True, "Acertado: en hígado cirrótico o esteatósico se acorta el ciclo a 10/5 min (frente a 15/5 min en hígado sano) para proteger la regeneración."),
                        ("Pinzar únicamente la vena cava inferior suprahepática manteniendo la porta abierta", False, "Eso provocará congestión hepática masiva y sangrado sinusoidal torrencial sin controlar el flujo aferente."),
                    ],
                ),
                preg(
                    4,
                    "Durante la transección parenquimatosa profunda con maniobra de Pringle colocada, el campo se inunda bruscamente de sangre oscura no pulsátil. La PVC reportada es de 10 mmHg. ¿Cuál es la primera interpretación anatómica y acción prioritaria?",
                    [
                        ("Reaplicar el torniquete más fuerte sobre el ligamento hepatoduodenal asumiendo fuga portal", False, "Un Pringle eficaz ya controla la entrada portal; apretarlo más agrava la isquemia sin detener el sangrado."),
                        ("Pensar en una arteria hepática izquierda reemplazada pulsátil", False, "El sangrado arterial es rojo brillante y pulsátil, no oscuro ni continuo."),
                        ("Iniciar bolo de 2 litros de cristaloides para elevar la precarga mientras se sigue cortando", False, "Aumentar la PVC eleva directamente la presión en venas suprahepáticas y empeora el sangrado retrógrado."),
                        ("Identificar sangrado retrógrado de venas suprahepáticas o vena cava inferior; comprimir suavemente, descender PVC <5 mmHg con anestesiología y reparar el defecto venoso", True, "Exacto: el sangrado venoso oscuro persistente bajo Pringle proviene del drenaje suprahepático/caval."),
                    ],
                ),
                preg(
                    5,
                    "Un paciente sometido a triseccionectomía derecha cursa su día 6 posoperatorio con INR de 1.75 (normal <1.2), bilirrubina total de 3.8 mg/dL, distensión abdominal leve y somnolencia; requiere albúmina, lactulosa y diuréticos pero no ha necesitado ventilación mecánica ni diálisis ni reintervención. ¿Qué grado ISGLS presenta?",
                    [
                        ("Falla hepática poshepatectomía ISGLS Grado B (requiere desviación médica no invasiva)", True, "Correcto: cumple definición desde el día >=5 con alteración en manejo sin requerir procedimientos invasivos."),
                        ("Falla hepática poshepatectomía ISGLS Grado A (sin desviación del curso habitual)", False, "El Grado A no requiere ningún cambio en el manejo clínico rutinario."),
                        ("Falla hepática poshepatectomía ISGLS Grado C (sujeta a soporte orgánico invasivo)", False, "El Grado C exige terapias invasivas como ventilación, diálisis, drenaje intervencionista o reoperación."),
                        ("No cumple criterios de ISGLS hasta después del día 14 posoperatorio", False, "La definición de ISGLS aplica específicamente en o después del día 5 posoperatorio."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál de las siguientes afirmaciones sobre el lóbulo caudado (segmento I) explica correctamente su comportamiento en hipertensión portal y oncología hepatobiliar?",
                    [
                        ("Depende exclusivamente de la vena suprahepática derecha para su drenaje venoso", False, "Drena directamente hacia la vena cava inferior mediante venas hepáticas cortas independientes."),
                        ("Presenta venas hepáticas cortas directas a la cava, aporte vascular bilateral y drenaje biliar hacia la confluencia hiliar", True, "Exacto: estas tres propiedades definen su autonomía funcional en Budd-Chiari y su obligada resección en colangiocarcinoma hiliar."),
                        ("Carece por completo de irrigación de la arteria hepática izquierda", False, "Recibe aporte arterial y portal proveniente tanto del sistema derecho como del izquierdo."),
                        ("Es resecable únicamente mediante triseccionectomía derecha completa", False, "Puede resecarse de forma aislada o en bloque con hepatectomía derecha o izquierda según la indicación."),
                    ],
                ),
                preg(
                    7,
                    "En una hepatectomía por colangiocarcinoma hiliar Bismuth IIIa que exige resección de la vía biliar extrahepática y evaluación de invasión vascular proximal, ¿qué técnica de abordaje pedicular se prefiere?",
                    [
                        ("Abordaje glissoniano en masa a ciegas sin abrir la vaina fibrosa", False, "No permite valorar infiltración proximal milimétrica ni reconstrucción arterial/portal/biliar en cáncer hiliar."),
                        ("Únicamente exclusión vascular total sin disección del ligamento hepatoduodenal", False, "La exclusión total no sustituye la disección oncológica del hilio ni la linfadenectomía."),
                        ("Disección hiliar intrafascial individualizada de arteria, vena porta y conducto biliar con linfadenectomía regional", True, "Correcto: en cáncer hiliar la disección intrafascial asegura márgenes proximales precisos y estadificación ganglionar adecuada."),
                        ("Ablación por radiofrecuencia ciega del hilio hepático", False, "La ablación térmica en el hilio causa estenosis y necrosis biliar catastrófica sin intención curativa."),
                    ],
                ),
                preg(
                    8,
                    "Un paciente de 58 años presenta un absceso hepático resuelto y cirrosis Child-Pugh A con tasa de retención de verde de indocianina a 15 minutos (ICG R15) de 34 %. ¿Qué extensión quirúrgica resulta más prudente si el tumor es periférico?",
                    [
                        ("Hepatectomía derecha anatómica formal (segmentos V–VIII)", False, "Un ICG R15 >30 % contraindica resecciones mayores por altísimo riesgo de falla hepática letal."),
                        ("Triseccionectomía derecha con resección del caudado", False, "Completamente contraindicada con esa reserva excretora gravemente deteriorada."),
                        ("Hepatectomía izquierda extendida con Pringle continuo", False, "Provocaría insuficiencia hepática aguda irreversible."),
                        ("Resección limitada no anatómica/enucleación mínima o ablación térmica locorregional", True, "Acertado: siguiendo los criterios de Makuuchi, un ICG R15 >30 % restringe la intervención a enucleación limitada o terapias locorregionales no resectivas."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Quirófano HPB: planeación segura y rescate intraoperatorio en hepatectomía derecha",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Presentas en sesión a un varón de 61 años con metástasis única en segmentos VI–VIII tras 7 ciclos de quimioterapia con oxaliplatino. El radiólogo reporta hígado graso moderado y un FLR estandarizado estimado de 25 % si se ejecuta hepatectomía derecha. ¿Qué decisión propones en el comité?",
                        "opciones": [
                            {"t": "Programar hepatectomía derecha directa esta semana porque el FLR supera 20 %", "ok": False, "ir": "n1", "fb": "Error crítico: con quimioterapia prolongada y esteatosis, el umbral mínimo de FLR seguro es >=30 %, no 20 %."},
                            {"t": "Solicitar embolización de vena porta derecha preoperatoria para hipertrofiar el remanente izquierdo hasta >=30 % antes de resecar", "ok": True, "ir": "n2", "fb": "Excelente criterio R3: reconoces el impacto hepatotóxico del oxaliplatino y previenes la falla hepática poshepatectomía."},
                            {"t": "Realizar una triseccionectomía derecha extendida para mejorar márgenes", "ok": False, "ir": "n1", "fb": "Agravaría aún más el déficit de volumen remanente provocando falla hepática fatal."},
                        ],
                    },
                    "n2": {
                        "texto": "Seis semanas después el FLR alcanza 36 % y entras a quirófano. Durante la transección parenquimatosa con maniobra de Pringle (ciclo 10/5 min) surge sangrado oscuro continuo y notas que anestesiología infundió líquido rápido elevando la PVC a 11 mmHg. ¿Qué haces?",
                        "opciones": [
                            {"t": "Apretar aún más el ligamento hepatoduodenal y pedir un litro adicional de cristaloide", "ok": False, "ir": "n2", "fb": "Aumentar la PVC y apretar más el pedículo no frena el sangrado suprahepático y agrava la isquemia."},
                            {"t": "Comprimir suavemente, verificar PVC <5 mmHg con anestesiología (restricción hídrica, bajar PEEP, leve Trendelenburg invertido) e identificar la brecha venosa suprahepática para repararla", "ok": True, "ir": "n3", "fb": "Manejo exacto: distingues sangrado venoso retrógrado de entrada aferente y corriges la causa fisiológica."},
                            {"t": "Ligar de inmediato la arteria hepática común para secar el campo", "ok": False, "ir": "n2", "fb": "Ligar la arteria hepática común produce isquemia catastrófica del hígado remanente y de la vía biliar."},
                        ],
                    },
                    "n3": {
                        "texto": "En el día 5 posoperatorio el paciente presenta bilirrubina de 3.6 mg/dL, INR de 1.8 y leve ascitis sin fiebre ni datos de choque. Responde bien a diuréticos, albúmina y vigilancia sin requerir UCI invasiva. ¿Qué clasificación ISGLS registras y qué estudio solicitas?",
                        "opciones": [
                            {"t": "PHLF ISGLS Grado C y laparotomía exploradora inmediata", "ok": False, "ir": "n3", "fb": "El Grado C se reserva para soporte o intervenciones invasivas; no hay indicación de reoperar sin evidencia de complicación quirúrgica."},
                            {"t": "Cambios normales posoperatorios sin necesidad de estudios", "ok": False, "ir": "n3", "fb": "Bilirrubina e INR elevados concomitantes en el día 5 cumplen la definición formal de falla hepática ISGLS."},
                            {"t": "PHLF ISGLS Grado B (manejo médico no invasivo) más ultrasonido Doppler/angio-TC para descartar trombosis vascular o fuga biliar oculta", "ok": True, "ir": "fin", "fb": "Impecable: graduaste con exactitud ISGLS B y descartaste causas mecánicas corregibles antes de asumir insuficiencia primaria."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste volumetría segura tras quimioterapia, control de sangrado venoso retrógrado mediante PVC baja y clasificación ISGLS de falla hepática poshepatectomía.",
                    },
                },
            },
            "guias": [
                {"nombre": "IHPBA — The Brisbane 2000 Terminology of Liver Anatomy and Resections", "anio": 2000, "url": "https://doi.org/10.1016/S1365-182X(17)30755-4"},
                {"nombre": "ISGLS — Posthepatectomy Liver Failure: Definition and Grading", "anio": 2011, "url": "https://doi.org/10.1016/j.surg.2010.10.001"},
                {"nombre": "ERAS Society — Guidelines for Perioperative Care for Liver Surgery", "anio": 2022, "url": "https://doi.org/10.1007/s00268-022-06732-5"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Hepatobiliary Cancers", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b2-neoplasias-hepaticas-metastasis",
            "numero": 2,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Neoplasias hepáticas primarias y metástasis",
            "subtitulo": "Carcinoma hepatocelular (BCLC 2022, Milán, ablación, TACE e inmunoterapia), metástasis colorrectales (sincrónicas, liver-first, dos tiempos), PVE y ALPPS",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo BCLC 2022 para carcinoma hepatocelular, criterios de Milán, secuencias quirúrgicas en metástasis colorrectales (liver-first, 2 tiempos) y embolización portal",
            "preguntaInicial": "Un paciente de 65 años con cirrosis compensada Child A, plaquetas de 165,000/µL y sin várices debuta con un carcinoma hepatocelular único de 4.2 cm, mientras en la cama contigua ingresa un hombre de 54 años con cáncer de recto asintomático y cinco metástasis hepáticas bilobares sincrónicas: ¿qué estrategia curativa corresponde a cada uno según BCLC 2022 y los principios modernos para metástasis colorrectales?",
            "resumen": {
                "intro": "En cirugía oncológica hepática confluyen dos grandes escenarios con biología y estrategia opuestas: el carcinoma hepatocelular (CHC), que suele nacer sobre un hígado cirrótico enfermo donde la reserva funcional y la hipertensión portal dictan tanto como el tumor; y las metástasis hepáticas de cáncer colorrectal (CRLM), donde el hígado suele ser inicialmente sano y la quimioterapia moderna, el abordaje secuencial y la hipertrofia portal amplían drásticamente las opciones curativas R0.",
                "secciones": [
                    {
                        "titulo": "Diagnóstico no invasivo y estadificación BCLC 2022 del carcinoma hepatocelular",
                        "rotulos": [
                            "Vigilancia y criterios LI-RADS",
                            "Hipertensión portal y Child/ALBI",
                            "Estadios BCLC 0, A y B",
                            "Estadios BCLC C, D y migración",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b2-svg-neoplasias-hepaticas",
                            "Integración del algoritmo BCLC 2022 en carcinoma hepatocelular, tácticas quirúrgicas en metástasis colorrectales y técnicas de hipertrofia del remanente futuro.",
                        ),
                        "puntos": [
                            "En pacientes con cirrosis o hepatitis B crónica se indica vigilancia semestral con ultrasonido y alfa-fetoproteína (AFP). En hígado cirrótico, un nódulo >=1 cm con realce arterial no periférico, lavado portal/tardío y cápsula (LI-RADS 5) confirma CHC sin biopsia; en hígado no cirrótico o imagen atípica la biopsia es indispensable.",
                            "El sistema Barcelona Clinic Liver Cancer (BCLC 2022) integra carga tumoral, ECOG y función hepática (Child-Pugh, MELD y ALBI). La hipertensión portal clínicamente significativa (gradiente >=10 mmHg, várices, ascitis o esplenomegalia con plaquetas <100,000/µL) es decisiva porque triplica la descompensación y mortalidad tras hepatectomía mayor.",
                            "El estadio BCLC 0 (único <=2 cm, Child A, ECOG 0) se trata con ablación, resección o trasplante. El BCLC A (único sin hipertensión portal severa ni hiperbilirrubinemia, o <=3 nódulos <=3 cm) permite resección en compensados; con hipertensión portal severa dentro de Milán, la prioridad es trasplante o ablación.",
                            "El BCLC B (multinodular fuera de Milán sin invasión vascular ni metástasis) se subclasifica en 2022 hacia trasplante extendido, TACE o terapia sistémica si es difuso. BCLC C recibe inmunoterapia; BCLC D, soporte paliativo. Además, el concepto de migración terapéutica permite escalar si la opción ideal no es factible.",
                        ],
                    },
                    {
                        "titulo": "Resección, ablación, trasplante (Milán), TACE e inmunoterapia en CHC",
                        "rotulos": [
                            "Resección frente a ablación",
                            "Criterios de Milán y puente",
                            "TACE y radioembolización",
                            "Inmunoterapia de primera línea",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-shr-chc-celiaca",
                            "Correlación clínica entre cirrosis descompensada, hipertensión portal y selección terapéutica individualizada del carcinoma hepatocelular según función hepática.",
                        ),
                        "puntos": [
                            "La resección es preferible en CHC único sin cirrosis o Child-Pugh A con bilirrubina normal, sin hipertensión portal severa y FLR >=40 %; su desventaja es la recurrencia intrahepática (50–70 % a 5 años). En lesiones <=3 cm, la ablación térmica (radiofrecuencia/microondas) logra supervivencia comparable salvo junto a vasos grandes (efecto disipador de calor).",
                            "El trasplante hepático cura tumor y cirrosis. Los criterios de Milán (único <=5 cm o <=3 nódulos <=3 cm, sin invasión macrovascular ni extrahepática) logran ~70 % de supervivencia a 5 años. Con esperas >6 meses se usan terapias puente (ablación/TACE/TARE) y downstaging selectivo (AFP <1,000 ng/mL).",
                            "La TACE es estándar en BCLC B seleccionado (función preservada, porta permeable). Se contraindica en Child C descompensado, ascitis refractaria o trombosis portal principal completa por riesgo de falla fulminante; la radioembolización con itrio-90 (TARE) sirve en invasión portal segmentaria o hipertrofia contralateral.",
                            "En BCLC C, atezolizumab más bevacizumab (IMbrave150) es primera línea si no hay várices de alto riesgo (endoscopía previa obligatoria). Durvalumab más tremelimumab (HIMALAYA) es alternativa sin antiangiogénico en pacientes con várices o riesgo cardiovascular; lenvatinib y sorafenib quedan ante contraindicación a inmunoterapia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 59 años con cirrosis por hepatitis C, Child-Pugh A, várices esofágicas pequeñas y plaquetas de 78,000/µL presenta un CHC único de 3.2 cm en el segmento VII sin invasión vascular ni enfermedad extrahepática. ¿Por qué no priorizarías una hepatectomía derecha mayor y qué opción curativa es superior?",
                            "respuesta": "Porque tiene hipertensión portal clínicamente significativa (várices y plaquetas <100,000/µL), lo que eleva drásticamente el riesgo de descompensación poshepatectomía. Como cumple criterios de Milán (único <=5 cm), el trasplante hepático es la estrategia curativa óptima (con ablación o TACE como puente mientras espera órgano).",
                        },
                    },
                    {
                        "titulo": "Metástasis hepáticas de cáncer colorrectal (CRLM): principios y resecabilidad",
                        "rotulos": [
                            "Sincrónicas vs. metacrónicas",
                            "Criterio moderno de resecabilidad",
                            "Márgenes y quimiotoxicidad",
                            "Vigilancia y recurrencia",
                        ],
                        "puntos": [
                            "Cerca de la mitad de los cánceres colorrectales desarrollan metástasis hepáticas: sincrónicas si aparecen al diagnóstico o antes de 6 meses, y metacrónicas después. El estudio basal incluye TC toracoabdominopélvica, resonancia hepática con difusión/contraste hepatoespecífico (lesiones <1 cm) y antígeno carcinoembrionario (ACE).",
                            "La resecabilidad ya no depende del número clásico de lesiones, sino del hígado que permanece: es resecable toda enfermedad susceptible de extirpación R0 preservando al menos dos segmentos contiguos con entrada portal y arterial, salida venosa suprahepática, drenaje biliar íntegros y un FLR suficiente. Los criterios clínicos y biológicos complementan esta evaluación anatómica, pues lesiones sincrónicas múltiples, progresión bajo quimioterapia o niveles muy altos de ACE exigen prudencia multidisciplinaria.",
                            "Un margen microscópico negativo >=1 mm sustituye la vieja regla histórica de 1 cm, permitiendo resecciones anatómicas ahorradoras de parénquima (cuñas amplias o segmentectomías) que preservan reserva hepática y facilitan futuras re-resecciones si aparece recaída. Además, conviene limitar la quimioterapia preoperatoria a 4–6 ciclos porque el exceso de oxaliplatino provoca obstrucción sinusoidal y el irinotecán induce esteatohepatitis tóxica.",
                            "Las mutaciones RAS, BRAF V600E, MSI y lateralidad tumoral guían pronóstico y biológicos. Aunque 60–70 % recaen tras una primera hepatectomía, las re-resecciones selectivas alcanzan supervivencias a 5 años >40 % en centros HPB.",
                        ],
                    },
                    {
                        "titulo": "Secuencia quirúrgica en CRLM sincrónicas: un tiempo, clásico y liver-first",
                        "rotulos": [
                            "Abordaje en un solo tiempo",
                            "Secuencia clásica (primario primero)",
                            "Enfoque inverso (liver-first)",
                            "Resección en dos tiempos (TSH)",
                        ],
                        "puntos": [
                            "El abordaje simultáneo o en un tiempo reseca el tumor primario colorrectal y las metástasis hepáticas en la misma intervención. Es seguro y reduce estancias hospitalarias cuando el tumor primario es poco complejo (colectomía derecha o sigmoidectomía electiva) y la hepatectomía es menor (<=2–3 segmentos). Debe evitarse combinar una resección rectal baja difícil o paciente frágil con una hepatectomía mayor por el efecto sumatorio de sangrado, sepsis y falla hepática.",
                            "La estrategia clásica (primario primero) consiste en operar primero el colon o recto, administrar quimioterapia y posteriormente resecar el hígado. Su indicación indiscutible hoy es el tumor primario sintomático con obstrucción intestinal aguda, perforación o hemorragia no controlable endoscópicamente. Su riesgo en casos asintomáticos radica en que una complicación posoperatoria colónica (fuga anastomótica) retrase meses la quimioterapia permitiendo progresión hepática irresecable.",
                            "El enfoque inverso o liver-first (reverse) inicia con quimioterapia sistémica neoadyuvante (para controlar micrometástasis y probar biología tumoral), prosigue con la resección hepática curativa y concluye con la cirugía del primario (y quimiorradioterapia si es recto). Resulta la secuencia ideal en pacientes con cáncer de recto localmente avanzado o colon asintomático acompañados de alta carga hepática potencialmente resecable cuya ventana oncológica no tolera retrasos.",
                            "Cuando existen múltiples metástasis bilobares extensas imposibles de eliminar de una sola vez sin caer debajo del FLR seguro, la hepatectomía en dos tiempos (TSH) ofrece una alternativa curativa. En el primer tiempo se limpia por completo el lóbulo futuro remanente (usualmente el izquierdo mediante cuñas o ablación combinada) y se ocluye la vena porta derecha (PVE); semanas después, con el izquierdo hipertrofiado, se realiza la hepatectomía derecha definitiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 55 años presenta adenocarcinoma de recto medio T3N1 completamente asintomático con cuatro metástasis hepáticas bilobares sincrónicas que requerirán resección hepática mayor. ¿Qué secuencia terapéutica multidisciplinaria eliges y por qué?",
                            "respuesta": "Enfoque inverso (liver-first): quimioterapia sistémica neoadyuvante inicial para controlar la carga hepática y evaluar respuesta, seguida de resección hepática curativa primero y posteriormente radioterapia/resección rectal, evitando que complicaciones de la cirugía pélvica bloqueen la curación del hígado.",
                        },
                    },
                    {
                        "titulo": "Quimioterapia de conversión y terapias blanco en metástasis hepáticas",
                        "rotulos": [
                            "Objetivo de conversión a R0",
                            "Biomarcadores RAS, BRAF y lado",
                            "Respuesta radiológica y vanished",
                            "Duración óptima preoperatoria",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "La selección de anticuerpos anti-EGFR frente a anti-VEGF según perfil molecular (RAS/BRAF) y lateralidad tumoral optimiza la tasa de conversión quirúrgica.",
                        ),
                        "puntos": [
                            "Entre 15 % y 30 % de las metástasis colorrectales inicialmente irresecables pueden convertirse en resecables mediante quimioterapia de conversión intensiva. Los esquemas de mayor tasa de respuesta combinan dobletes (FOLFOX o FOLFIRI) o tripletes (FOLFOXIRI) con terapias biológicas dirigidas. Evaluar la respuesta de forma temprana cada 8 a 12 semanas junto al cirujano hepático evita perder la ventana óptima de operabilidad.",
                            "La biología molecular determina el biológico acompañante (guías ESMO 2023): en tumores de colon izquierdo con RAS y BRAF no mutados (wild-type), añadir un anti-EGFR (cetuximab o panitumumab) produce las mayores tasas de reducción volumétrica para conversión; en colon derecho o en presencia de mutación RAS/BRAF, se prefiere anti-VEGF (bevacizumab), recordando suspender bevacizumab al menos 4 a 6 semanas antes de la hepatectomía por riesgo de sangrado y mala cicatrización.",
                            "Un fenómeno delicado tras la quimioterapia muy eficaz son las lesiones 'desaparecidas' (vanishing liver metastases), que dejan de verse en tomografía pero aún conservan células tumorales viables en más de 50 % a 80 % de los casos. Por ello, antes de empezar quimioterapia conviene mapear exactamente su ubicación con resonancia hepática y considerar marcar lesiones pequeñas profundas; si no son visibles al operar debe resecarse el sitio anatómico cuando sea seguro o vigilarse estrechamente.",
                            "La quimioterapia prolongada nunca debe continuarse 'hasta respuesta máxima' una vez que el paciente alcanza resecabilidad: cada ciclo adicional eleva fibrosis sinusoidal, síndrome de obstrucción sinusoidal (oxaliplatino) y esteatohepatitis (irinotecán), disparando la falla hepática y la morbilidad biliar posoperatoria. Operar apenas se vuelve resecable —típicamente tras 4 a 6 ciclos y dejando 4 semanas de lavado— maximiza la supervivencia libre de complicaciones.",
                        ],
                    },
                    {
                        "titulo": "Embolización de vena porta (PVE), doble embolización venosa y concepto ALPPS",
                        "rotulos": [
                            "Fisiología de la hipertrofia portal",
                            "Indicaciones y cinética (KGR)",
                            "Doble embolización venosa (LVD)",
                            "ALPPS y criterios de selección",
                        ],
                        "puntos": [
                            "Cuando el volumen hepático remanente futuro cae por debajo de los umbrales de seguridad (20 %, 30 % o 40 % según parénquima), la embolización percutánea de vena porta (PVE) ipsilateral desvía el 100 % del flujo portal rico en factores hepatotróficos (insulina, factor de crecimiento hepatocitario) hacia el remanente contralateral. La atrofia ipsilateral y la hipertrofia compensadora alcanzan usualmente un aumento de 20 % a 40 % del FLR en cuatro a seis semanas.",
                            "Además del tamaño absoluto, la tasa de crecimiento cinético (KGR, ganancia porcentual semanal del volumen estandarizado) refleja la capacidad regenerativa real: un KGR mayor de 2 % por semana se correlaciona con mínima incidencia de falla hepática poshepatectomía. En pacientes que requieren hepatectomía derecha extendida afectando al segmento IV puede considerarse embolizar también selectivamente ramas portales del segmento IV (siempre en manos experimentadas) para potenciar el crecimiento de segmentos II–III.",
                            "La limitación principal de la PVE aislada es la progresión tumoral en el intervalo de espera (20 % a 30 % no llegan al segundo tiempo) o la hipertrofia insuficiente. La doble embolización venosa o deprivación venosa hepática (LVD) combina en un mismo procedimiento radiológico la embolización portal derecha más la oclusión de la vena suprahepática derecha (y a veces media), logrando mayor rapidez e intensidad de hipertrofia (40 % a 60 % en 3–4 semanas) con perfil de seguridad muy favorable.",
                            "El procedimiento ALPPS (asociación de partición hepática y ligadura portal para hepatectomía en dos tiempos) realiza en el primer tiempo la transección parenquimatosa in situ junto con ligadura portal derecha, induciendo una hipertrofia explosiva de 60 % a 90 % en solo 7 a 14 días. Debido a su mayor morbilidad y mortalidad histórica (fugas biliares, sepsis), hoy se reserva para pacientes jóvenes con excelente reserva y rescate tras falla de PVE en centros HPB de muy alto volumen.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente con metástasis colorrectales bilobares y FLR basal de 21 % recibe quimioterapia y luego PVE derecha. A las 5 semanas el nuevo FLR es 33 % pero su KGR fue de 2.4 %/semana y en la reevaluación no hay progresión. ¿Es buen candidato para proceder al segundo tiempo quirúrgico?",
                            "respuesta": "Sí: alcanzó un FLR superior al umbral de 30 % posquimioterapia, demostró excelente capacidad regenerativa biológica (KGR >2 %/semana) y ausencia de progresión tumoral durante la prueba biológica de espera, maximizando la seguridad posoperatoria.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: selección terapéutica en CHC (BCLC 2022) y CRLM",
                    "columnas": ["Escenario", "Criterio decisivo", "Terapia de elección", "Consideración crítica"],
                    "filas": [
                        ["CHC BCLC 0 / A sin HTP", "Único, Child A, bilirrubina normal, FLR >=40 %", "Resección quirúrgica (o ablación si <=3 cm)", "Vigilar recurrencia intrahepática (50–70 % a 5 años)"],
                        ["CHC BCLC A con HTP / Milán", "1 <=5 cm o <=3 <=3 cm, várices/plaq <100k", "Trasplante hepático (puente con ablación/TACE)", "Resección mayor triplica riesgo de descompensación"],
                        ["CHC BCLC C (avanzado)", "Invasión portal / extrahepática / ECOG 1–2", "Atezolizumab+bevacizumab o durvalumab+tremelimumab", "Endoscopía previa obligatoria antes de bevacizumab"],
                        ["CRLM sincrónicas bilobares", "FLR insuficiente / recto asintomático", "Liver-first + PVE/LVD o resección en 2 tiempos", "Operar apenas sea resecable (4–6 ciclos máx.)"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar resección hepática mayor en un paciente cirrótico con hipertensión portal clínicamente significativa (várices, plaquetas <100,000/µL o gradiente >=10 mmHg) ignorando el trasplante.",
                    "Iniciar atezolizumab más bevacizumab en CHC avanzado sin realizar endoscopía previa ni tratar várices esofágicas de alto riesgo por peligro de hemorragia fatal.",
                    "Prolongar la quimioterapia de conversión más de 6–8 ciclos en metástasis colorrectales ya resecables o no suspender bevacizumab 4–6 semanas antes de operar.",
                    "Asumir que una metástasis hepática que 'desapareció' en la tomografía tras quimioterapia está curada histológicamente sin planear resección del sitio o vigilancia estricta.",
                    "Indicar TACE en un CHC con trombosis completa de la vena porta principal o cirrosis Child-Pugh C descompensada por alto riesgo de necrosis hepática aguda.",
                ],
                "perlas": [
                    "En hígado cirrótico, un nódulo >=1 cm con realce arterial, lavado venoso y cápsula (LI-RADS 5) confirma CHC sin necesidad de biopsia previa.",
                    "Los criterios clásicos de Milán (1 tumor <=5 cm o <=3 tumores <=3 cm sin invasión vascular ni extrahepática) ofrecen ~70 % de supervivencia a 5 años tras trasplante.",
                    "En BCLC 2022, la combinación atezolizumab + bevacizumab (tras descartar várices de riesgo) o durvalumab + tremelimumab lideran la primera línea del CHC avanzado.",
                    "La resecabilidad de las metástasis colorrectales se define por lo que queda (FLR sano, >=2 segmentos con entrada, salida y vía biliar) y margen >=1 mm, no por el número clásico.",
                    "El enfoque liver-first prioriza quimioterapia neoadyuvante y cirugía hepática antes de resecar un cáncer de recto asintomático con alta carga metastásica.",
                    "La PVE ipsilateral induce 20–40 % de hipertrofia en 4–6 semanas; un KGR >2 %/semana predice regeneración segura y ALPPS se reserva para centros de muy alto volumen.",
                ],
            },
            "guion": {
                "entrada": "En el segundo tema contrastamos los dos grandes tumores malignos que llenan la consulta hepatobiliar: el carcinoma hepatocelular, casi siempre anidado en un hígado cirrótico frágil, y las metástasis de cáncer colorrectal, donde la cirugía moderna logra curaciones que antes parecían imposibles.",
                "puentes": [
                    "Empecemos con el carcinoma hepatocelular: vigilancia semestral, criterios de imagen no invasiva y cómo la actualización Barcelona dos mil veintidós integra función hepática e hipertensión portal.",
                    "Revisemos ahora el abanico terapéutico del hepatocarcinoma: cuándo resecar, cuándo trasplantar bajo criterios de Milán y cuándo elegir ablación, quimioembolización o inmunoterapia.",
                    "Cambiemos hacia las metástasis hepáticas de cáncer colorrectal para entender el giro moderno de resecabilidad, los márgenes seguros y la toxicidad de la quimioterapia.",
                    "Analicemos la coreografía quirúrgica en enfermedad sincrónica: resección simultánea, abordaje clásico, secuencia liver-first y estrategia en dos tiempos.",
                    "Acerquémonos a la quimioterapia de conversión y a las terapias blanco según perfil molecular para no perder la ventana de cirugía ni sobretratar el remanente.",
                    "Concluiremos explicando cómo hacer crecer un remanente insuficiente mediante embolización de vena porta, doble embolización venosa y el papel selectivo del procedimiento ALPPS.",
                ],
                "cierre": "Cuando pienses en tumores hepáticos, pregúntate siempre dos cosas: en hepatocarcinoma, si el hígado enfermo tolera cortar o exige trasplante; y en metástasis colorrectales, cómo asegurar un remanente sano y limpio operando en el momento exacto.",
            },
            "tarjetas": [
                card("¿Qué tres hallazgos trifásicos (LI-RADS 5) confirman carcinoma hepatocelular en un hígado cirrótico sin necesidad de biopsia?", "Lesión >=1 cm con hiperrealce en fase arterial no periférico, lavado en fase venosa portal o tardía y realce capsular periférico."),
                card("En el algoritmo BCLC 2022, ¿qué datos clínicos alertan sobre hipertensión portal clínicamente significativa que frena la resección hepática mayor?", "Gradiente venoso hepático >=10 mmHg, várices esofagogástricas, ascitis o esplenomegalia acompañada de trombocitopenia <100,000/µL."),
                card("¿Qué definen exactamente los criterios de Milán para trasplante hepático en carcinoma hepatocelular?", "Un tumor único <=5 cm o hasta 3 tumores <=3 cm cada uno, en ausencia de invasión vascular macroscópica y de enfermedad extrahepática."),
                card("¿Por qué la ablación térmica (radiofrecuencia/microondas) pierde eficacia en nódulos de CHC pegados a venas suprahepáticas o porta mayores?", "Por el efecto disipador de calor (heat-sink): el flujo sanguíneo constante enfría la zona perivascular y deja células tumorales viables aumentando la recurrencia local."),
                card("En BCLC C, ¿qué precaución obligatoria debe cumplirse antes de iniciar atezolizumab + bevacizumab y qué inmunoterapia alternativa evita antiangiogénico?", "Realizar endoscopía alta previa para descartar/tratar várices de alto riesgo hemorrágico; la alternativa sin bevacizumab es durvalumab + tremelimumab (HIMALAYA)."),
                card("¿Qué par de contraindicaciones clásicas descartan la quimioembolización transarterial (TACE) en carcinoma hepatocelular?", "Trombosis completa de la vena porta principal y cirrosis Child-Pugh C descompensada (o ascitis refractaria/encefalopatía), por riesgo de falla hepática fulminante."),
                card("¿Cómo se define la resecabilidad moderna de las metástasis hepáticas colorrectales respecto a margen mínimo y número de lesiones?", "No existe tope numérico rígido: se exige extirpación R0 (margen >=1 mm aceptado) preservando >=2 segmentos contiguos con flujo portal/arterial, drenaje venoso, biliar y FLR suficiente."),
                card("¿En qué escenario clínico es ideal la secuencia terapéutica inversa o liver-first en metástasis hepáticas colorrectales sincrónicas?", "En pacientes con tumor primario de recto localmente avanzado o colon asintomático acompañados de alta carga hepática potencialmente resecable."),
                card("¿Qué lesión hepática tóxica específica causan oxaliplatino e irinotecán respectivamente cuando se exceden ciclos preoperatorios?", "Oxaliplatino induce síndrome de obstrucción sinusoidal (hígado azul congestivo); irinotecán induce esteatohepatitis tóxica asociada a quimioterapia."),
                card("Antes de operar una hepatectomía por metástasis colorrectales, ¿con cuánta anticipación mínima debe suspenderse bevacizumab y por qué?", "Al menos 4 a 6 semanas previas para reducir el riesgo de hemorragia perioperatoria, dehiscencia anastomótica y retraso de cicatrización o regeneración hepática."),
                card("¿Qué porcentaje de hipertrofia logra la embolización portal ipsilateral (PVE), en cuánto tiempo y qué valor de KGR predice seguridad?", "Incrementa el FLR entre 20 % y 40 % en 4 a 6 semanas; una tasa de crecimiento cinético (KGR) >2 %/semana se asocia a muy bajo riesgo de falla hepática."),
                card("¿En qué se diferencia la doble embolización venosa (LVD) del procedimiento ALPPS para inducir hipertrofia del remanente?", "La LVD ocluye percutáneamente vena porta y suprahepática derecha (40–60 % en 3–4 semanas, menor morbilidad); ALPPS agrega transección in situ quirúrgica (60–90 % en 7–14 días, mayor riesgo)."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un hombre de 63 años con cirrosis alcohólica abstinente, Child-Pugh A (bilirrubina 0.9 mg/dL, sin ascitis ni várices, plaquetas 190,000/µL) presenta un CHC único periférico de 4.6 cm en el segmento III con FLR proyectado de 72 %. ¿Cuál es la primera opción terapéutica recomendada por BCLC 2022?",
                    [
                        ("Seccionectomía lateral izquierda / resección quirúrgica curativa", True, "Exacto: en lesión única de cualquier tamaño con función preservada y sin hipertensión portal significativa, la resección es el tratamiento de primera línea."),
                        ("Únicamente quimioembolización transarterial (TACE) paliativa", False, "TACE se reserva para estadio intermedio BCLC B o terapia puente, no como primera línea en un tumor único resecable sin HTP."),
                        ("Inmunoterapia sistémica con atezolizumab más bevacizumab de inicio", False, "La terapia sistémica corresponde a BCLC C o falla a terapias locorregionales, no a tumores tempranos resecables."),
                        ("Cuidados paliativos exclusivos por superar 4 cm", False, "El paciente es Child A sin hipertensión portal con excelente pronóstico quirúrgico."),
                    ],
                ),
                preg(
                    2,
                    "Un varón de 58 años con cirrosis por hepatitis B presenta tres nódulos compatibles con LI-RADS 5 (2.8 cm, 2.1 cm y 1.7 cm) sin invasión vascular ni enfermedad extrahepática, además de várices medianas y plaquetas de 68,000/µL. ¿Qué estrategia ofrece la mayor supervivencia a largo plazo?",
                    [
                        ("Hepatectomía derecha ampliada inmediata", False, "Con multifocalidad e hipertensión portal severa la resección conlleva altísimo riesgo de descompensación y recurrencia."),
                        ("Terapia exclusivamente con sorafenib oral", False, "El sorafenib es paliativo de segunda línea en estadio avanzado, no curativo en enfermedad dentro de Milán."),
                        ("Trasplante hepático (cumple criterios de Milán), considerando ablación o TACE como terapia puente", True, "Correcto: 3 lesiones <=3 cm sin invasión vascular ni extrahepática cumplen Milán; el trasplante cura el tumor y la cirrosis subyacente."),
                        ("Doble embolización venosa con ALPPS", False, "ALPPS no es apropiado en cirrosis multifocal con hipertensión portal clínicamente significativa."),
                    ],
                ),
                preg(
                    3,
                    "Un paciente de 67 años con CHC BCLC C por trombosis tumoral de rama portal derecha tiene várices esofágicas grandes con estigmas rojos recientes en endoscopía. ¿Cuál es la primera línea sistémica más segura y eficaz según guías actuales?",
                    [
                        ("Iniciar de inmediato atezolizumab + bevacizumab sin tratar las várices", False, "Bevacizumab incrementa gravemente el riesgo de hemorragia variceal mortal si no se erradican várices de alto riesgo."),
                        ("Régimen durvalumab + tremelimumab (evita antiangiogénico y ofrece beneficio en supervivencia global)", True, "Acertado: la doble inmunoterapia (HIMALAYA) constituye primera línea preferente cuando existe riesgo hemorrágico variceal elevado."),
                        ("Quimioembolización hepática global bilateral en una sola sesión", False, "La TACE está contraindicada ante invasión portal tumoral extensa y riesgo de falla hepática."),
                        ("Quimioterapia citotóxica sistémica con FOLFOXIRI", False, "El CHC es altamente quimiorresistente a regímenes citotóxicos convencionales."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál de las siguientes situaciones corresponde estrictamente a una metástasis hepática colorrectal técnicamente IRRESECABLE pese a utilizar quimioterapia moderna o hipertrofia portal?",
                    [
                        ("Cuatro metástasis ubicadas únicamente en el lóbulo derecho con hígado izquierdo sano de 42 %", False, "Es claramente resecable mediante hepatectomía derecha o resecciones ahorradoras de parénquima."),
                        ("Tres metástasis en el derecho y una de 1.5 cm en el segmento II con margen posible >=1 mm", False, "Factible en un tiempo (hepatectomía derecha + cuña izquierda) o mediante estrategia ahorradora de parénquima."),
                        ("Invasión tumoral simultánea de los tres troncos venosos suprahepáticos y de la bifurcación portal sin posibilidad de reconstrucción ni preservación de >=2 segmentos drenados", True, "Correcto: la imposibilidad de conservar salida venosa y entrada vascular hacia un FLR adecuado define irresecabilidad técnica."),
                        ("Una metástasis única de 5.5 cm en el segmento VI que permite margen limpio de 3 mm", False, "El tamaño >5 cm y un margen de 3 mm (>=1 mm) no impiden la resección curativa."),
                    ],
                ),
                preg(
                    5,
                    "Una mujer de 52 años es diagnosticada con adenocarcinoma de colon izquierdo completamente asintomático y múltiples metástasis hepáticas bilobares sincrónicas. Recibe 5 ciclos de FOLFOX + cetuximab (RAS/BRAF wild-type) logrando excelente respuesta y se vuelve resecable. ¿Cuál es la recomendación más apropiada?",
                    [
                        ("Administrar 7 ciclos más hasta que desaparezcan todas las lesiones en la TC antes de consultar al cirujano", False, "Prolongar quimioterapia induce obstrucción sinusoidal y oculta lesiones 'desaparecidas' con células viables."),
                        ("Proceder a resección quirúrgica oportunamente (en dos tiempos o enfoque liver-first), sin esperar toxicidad hepática acumulada", True, "Exacto: en conversión debe operarse apenas el tumor sea resecable (4–6 ciclos) para maximizar la seguridad hepática."),
                        ("Descartar para siempre la cirugía porque tenía más de tres metástasis al inicio", False, "El número inicial no contraindica cirugía si se logra remoción R0 preservando un remanente suficiente."),
                        ("Suspender toda terapia y vigilar sin intervenir por un año", False, "Interrumpir el plan curativo tras la respuesta óptima lleva a rápida progresión."),
                    ],
                ),
                preg(
                    6,
                    "En un varón de 60 años con cáncer de colon sigmoide y metástasis bilobares en hígado sano, el FLR basal tras proyectar hepatectomía derecha extendida es 17 %. Se realiza embolización portal derecha (PVE). ¿Qué resultado volumétrico a las 5 semanas confirma mejor que podrá operarse con bajo riesgo de PHLF?",
                    [
                        ("FLR de 18 % con KGR de 0.2 %/semana", False, "Muestra pobre hipertrofia y fracaso biológico de regeneración."),
                        ("Aumento del CEA al triple tras la PVE con FLR de 22 %", False, "Sugiere progresión tumoral agresiva durante la ventana biológica."),
                        ("Atrofia del hígado izquierdo con dilatación biliar nueva", False, "Indica complicación adversa y contraindicación para resecar el derecho."),
                        ("FLR de 28–31 % con KGR >2 %/semana y estabilidad oncológica en TC/RM", True, "Correcto: alcanza umbral seguro y demuestra regeneración hepática vigorosa sin progresión extrahepática."),
                    ],
                ),
                preg(
                    7,
                    "Respecto al uso de anticuerpos monoclonales para conversión en metástasis hepáticas de cáncer colorrectal, ¿qué combinación es la más adecuada en un paciente con tumor primario de colon descendente (izquierdo) RAS y BRAF wild-type?",
                    [
                        ("FOLFOX o FOLFIRI asociado a un agente anti-EGFR (cetuximab o panitumumab)", True, "Acertado: las guías ESMO 2023 demuestran las mayores tasas de reducción tumoral en colon izquierdo RAS/BRAF wild-type con anti-EGFR."),
                        ("Monoterapia con sorafenib oral", False, "Sorafenib es un inhibidor usado en CHC, sin papel en conversión colorrectal."),
                        ("Anti-EGFR en un paciente con mutación KRAS exón 2", False, "Las mutaciones RAS confieren resistencia absoluta a los anti-EGFR y pueden empeorar los resultados."),
                        ("Bevacizumab mantenido hasta 48 horas antes de la hepatectomía", False, "Bevacizumab debe suspenderse 4 a 6 semanas antes de cirugía hepática mayor."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la ventaja principal y la desventaja más temida del procedimiento ALPPS frente a la embolización de vena porta tradicional?",
                    [
                        ("No requiere cirugía abierta ni laparoscópica pero tarda 6 meses en hipertrofiar", False, "ALPPS es quirúrgico en dos tiempos y produce la hipertrofia más rápida conocida."),
                        ("Evita toda recurrencia oncológica pero tiene costo menor que una cuña", False, "No elimina la recurrencia y es un procedimiento complejo de alto costo y morbilidad."),
                        ("Genera hipertrofia muy rápida (60–90 % en 7–14 días) pero presenta mayor morbimortalidad (fugas biliares y sepsis) que exige selección estricta", True, "Exacto: ALPPS acelera drásticamente el crecimiento del FLR reduciendo el abandono entre etapas, pero eleva complicaciones."),
                        ("Se indica de rutina en cualquier paciente cirrótico Child C con CHC avanzado", False, "Está contraindicado en cirrosis descompensada y tumores avanzados."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Comité multidisciplinario HPB: del CHC cirrótico a las metástasis sincrónicas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Primer caso del comité: varón de 60 años con cirrosis Child-Pugh A, várices esofágicas grado II, esplenomegalia y plaquetas de 74,000/µL. La resonancia muestra un único nódulo LI-RADS 5 de 3.8 cm en el segmento VIII sin trombosis portal ni metástasis. ¿Qué indicación defiendes?",
                        "opciones": [
                            {"t": "Hepatectomía derecha abierta inmediata porque es Child-Pugh A", "ok": False, "ir": "n1", "fb": "Peligroso: la hipertensión portal clínicamente significativa (várices + plaquetas <100k) eleva severamente la descompensación poshepatectomía."},
                            {"t": "Enlistar para trasplante hepático (cumple criterios de Milán) y ofrecer ablación térmica o TACE como terapia puente", "ok": True, "ir": "n2", "fb": "Decisión exacta: reconociste el peso de la hipertensión portal y priorizaste la opción curativa óptima."},
                            {"t": "Iniciar quimioterapia con FOLFOX para reducir el nódulo", "ok": False, "ir": "n1", "fb": "El CHC no responde a FOLFOX y no sustituye las opciones curativas del estadio BCLC A."},
                        ],
                    },
                    "n2": {
                        "texto": "Segundo caso: mujer de 53 años con adenocarcinoma de recto medio asintomático (cT3N1, RAS/BRAF wild-type) y cinco metástasis hepáticas bilobares sincrónicas que requieren hepatectomía derecha ampliada (FLR basal 20 % tras quimioterapia). ¿Qué secuencia propones?",
                        "opciones": [
                            {"t": "Resección rectal baja simultánea con triseccionectomía derecha esta misma semana", "ok": False, "ir": "n2", "fb": "Inaceptable morbilidad sumatoria y FLR basal insuficiente posquimioterapia."},
                            {"t": "Operar el recto primero y dejar el hígado para dentro de 6 meses sin quimioterapia", "ok": False, "ir": "n2", "fb": "Alto riesgo de progresión hepática irreversible y pérdida de ventana curativa."},
                            {"t": "Enfoque inverso (liver-first): quimioterapia de conversión con anti-EGFR (4–6 ciclos), seguida de hipertrofia portal (PVE o LVD) + resección hepática y finalmente manejo del recto", "ok": True, "ir": "n3", "fb": "Sobresaliente: proteges la ventana hepática, optimizas la conversión biológica y aseguras un remanente futuro suficiente."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras 5 ciclos de FOLFOX + panitumumab las metástasis reducen 45 % y se realiza PVE derecha; 5 semanas después el FLR sube de 20 % a 33 % (KGR 2.6 %/semana) sin progresión. El oncólogo sugiere dar 6 ciclos adicionales 'para rematar'. ¿Qué respondes?",
                        "opciones": [
                            {"t": "Detener quimioterapia e ir a resección hepática ahora (tras 4 semanas de lavado) para evitar hepatotoxicidad y lesiones desaparecidas", "ok": True, "ir": "fin", "fb": "Excelente liderazgo R3: operar en el punto óptimo preserva la salud del remanente y maximiza la supervivencia libre de complicaciones."},
                            {"t": "Aceptar 6 ciclos más de oxaliplatino antes de operar", "ok": False, "ir": "n3", "fb": "El exceso de ciclos provoca obstrucción sinusoidal grave y multiplica el riesgo de falla hepática posoperatoria."},
                            {"t": "Cancelar la cirugía definitivamente porque una lesión ya mide menos de 1 cm", "ok": False, "ir": "n3", "fb": "Más de la mitad de las lesiones radiológicamente desaparecidas conservan células tumorales viables y requieren resección del plan original."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste criterios de Milán con hipertensión portal, secuencia liver-first, terapias blanco y momento quirúrgico exacto tras hipertrofia portal.",
                    },
                },
            },
            "guias": [
                {"nombre": "BCLC — Strategy for Prognosis Prediction and Treatment Recommendation: 2022 Update", "anio": 2022, "url": "https://doi.org/10.1016/j.jhep.2021.11.018"},
                {"nombre": "AASLD — Practice Guidance on Prevention, Diagnosis, and Treatment of Hepatocellular Carcinoma", "anio": 2023, "url": "https://doi.org/10.1097/HEP.0000000000000466"},
                {"nombre": "EASL — Clinical Practice Guidelines on the Management of Hepatocellular Carcinoma", "anio": 2025, "url": "https://doi.org/10.1016/j.jhep.2024.08.028"},
                {"nombre": "ESMO — Metastatic Colorectal Cancer: Clinical Practice Guideline", "anio": 2023, "url": "https://doi.org/10.1016/j.annonc.2022.10.003"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Hepatocellular and Colon Cancers", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b2-reconstruccion-biliar-klatskin",
            "numero": 3,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Reconstrucción de lesiones complejas de vía biliar y cáncer biliar",
            "subtitulo": "Lesiones Strasberg E1–E5, evaluación vascular, Hepp-Couinaud en Y de Roux, colangiocarcinoma hiliar (Bismuth-Corlette I–IV, lóbulo caudado) y cáncer de vesícula incidental",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación Strasberg E1–E5, técnica Hepp-Couinaud en Y de Roux, colangiocarcinoma hiliar Bismuth-Corlette I–IV y re-resección en cáncer de vesícula incidental",
            "preguntaInicial": "Te derivan desde otro hospital a una mujer de 42 años al día 7 poscolecistectomía con fiebre, biloma de 12 cm y fuga biliar alta compatible con lesión Strasberg E3, y en la consulta ves a una paciente de 63 años cuya pieza de colecistectomía reporta adenocarcinoma pT1b incidental: ¿qué pasos salvan la vida y el pronóstico a largo plazo en cada una?",
            "resumen": {
                "intro": "Tanto la lesión compleja de la vía biliar como el cáncer biliar exigen un respeto absoluto por la irrigación axial del colédoco, la anatomía del hilio hepático y el volumen remanente. Una reparación improvisada en campo séptico condena al paciente a estenosis recurrentes y cirrosis biliar secundaria, mientras que una cirugía incompleta en un tumor de Klatskin o en un cáncer de vesícula pT1b pierde la única oportunidad de curación oncológica.",
                "secciones": [
                    {
                        "titulo": "Lesiones complejas de vía biliar (Strasberg E1–E5) y control inicial de sepsis",
                        "rotulos": [
                            "Clasificación Strasberg E1–E5",
                            "Control de sepsis primero",
                            "Mapa biliar y lesión vascular",
                            "Momento de reparación en centro HPB",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b2-svg-reconstruccion-biliar",
                            "Estrategia secuencial ante lesiones Strasberg E1–E5, reconstrucción Hepp-Couinaud, manejo del tumor de Klatskin y conducta en cáncer de vesícula incidental.",
                        ),
                        "puntos": [
                            "Mientras las lesiones Strasberg A–D corresponden a fugas menores (cístico, Luschka), clips parciales o secciones laterales sin pérdida de continuidad, el grupo E (equivalente a Bismuth I–V) representa transecciones o estenosis circunferenciales completas del eje biliar principal. La E1 afecta >2 cm distal a la confluencia; E2 <2 cm; E3 involucra el techo de la confluencia conservando comunicación derecha-izquierda; E4 separa los conductos derecho e izquierdo; y E5 suma un conducto sectorial derecho aberrante lesionado.",
                            "Ante una lesión compleja diagnosticada en el posoperatorio, la prioridad vital inmediata nunca es 'entrar a reconectar el conducto', sino controlar la sepsis. Debe reanimarse con líquidos, iniciar antibióticos de amplio espectro dirigidos a flora biliar, descomprimir cualquier biloma o colección mediante drenaje percutáneo guiado (o drenaje laparoscópico si hay peritonitis biliar difusa), controlar la fístula biliar externa, corregir coagulopatía y desnutrición, y referir pronto a un centro HPB.",
                            "La preparación obligatoria previa a cualquier reconstrucción combina dos estudios complementarios: la colangiorresonancia magnética (CRMN), que dibuja de forma no invasiva el árbol biliar proximal incluyendo conductos aislados no comunicantes, y la angiotomografía trifásica. Esta última es indispensable porque entre 25 % y 30 % de las lesiones E3–E5 asocian lesión de la arteria hepática derecha, predisponiendo a isquemia ductal, necrosis anastomótica, pseudoaneurismas hemorrágicos y atrofia hepática.",
                            "El momento quirúrgico óptimo depende de la detección y la inflamación (guías WSES 2021): la reparación inmediata solo se justifica en el mismo acto operatorio si existe un cirujano HPB experimentado y sin inflamación local; fuera de ese contexto, si han pasado más de 72 horas o hay peritonitis biliar, la reparación diferida (6 a 8 semanas —o hasta 12— tras enfriar el proceso y resolver sepsis) logra permeabilidad duradera superior a 90 %.",
                        ],
                    },
                    {
                        "titulo": "Técnica de Hepp-Couinaud: hepaticoyeyunoanastomosis en Y de Roux",
                        "rotulos": [
                            "Principios de irrigación biliar",
                            "Descenso de la placa hiliar",
                            "Construcción mucosa-a-mucosa",
                            "Lesiones E4 y atrofia lobar",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-via-biliar-ictericia",
                            "La dilatación intrahepática y la colestasis obstructiva permiten delinear con colangiorresonancia la altura exacta de una lesión E1–E5 o de un tumor perihiliar.",
                        ),
                        "puntos": [
                            "Las anastomosis término-terminales ducto-ducto casi siempre fracasan ante lesiones térmicas o pérdidas de sustancia porque la vascularización axial del colédoco (vasos en las horas 3 y 9) queda destruida provocando tensión, isquemia y estenosis tardía. Por ello el estándar dorado reconstructivo para lesiones complejas Strasberg E es la hepaticoyeyunoanastomosis término-lateral amplia hacia el nivel hiliar donde el plexo arterial intrahepático ofrece irrigación abundante y confiable.",
                            "La técnica de Hepp-Couinaud aprovecha la anatomía singular del conducto hepático izquierdo: posee un trayecto horizontal extrahepático largo que discurre por debajo de la base del segmento IVb protegido por la placa hiliar. Incidiendo y descendiendo dicha placa hiliar se expone una porción amplia y sana de la cara anterior del conducto izquierdo y la confluencia, permitiendo abrir una ostomía ancha de 2 a 3 cm sin sacrificar parénquima.",
                            "El asa yeyunal desfuncionalizada en Y de Roux debe medir entre 50 y 70 cm para impedir reflujo enterobiliar y colangitis ascendente, ascendida habitualmente de forma transmesocólica o antecólica sin tensión alguna. La anastomosis se efectúa en un solo plano mucosa-a-mucosa con puntos separados (o continua posterior cuidadosa en ducto grande) de sutura monofilamento absorbible fina calibre 4-0 o 5-0, dejando drenaje cerrado vecino para detectar fugas tempranas.",
                            "Las lesiones Strasberg E4 (separación de conductos derecho e izquierdo) exigen reconstrucción individualizada creando una neoconfluencia adyacente o dos anastomosis separadas sobre el asa de Roux, preferentemente ayudadas con disección alta en el hilio. Si además existe lesión vascular arterial grave acompañada de atrofia hepática unilateral, colangitis recurrente o abscesos crónicos sectoriales, debe valorarse una hepatectomía formal del lado dañado junto con reconstrucción del remanente sano.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la preparación de una mujer con lesión Strasberg E3 ocurrida hace 10 días y ya drenada percutáneamente, la angio-TC descubre oclusión de la arteria hepática derecha con lóbulo derecho aún viable. ¿Por qué esta información cambia radicalmente tu técnica y seguimiento?",
                            "respuesta": "Porque la isquemia arterial aumenta el riesgo de estenosis biliar y necrosis del muñón derecho distal; obliga a llevar la reconstrucción bien arriba mediante Hepp-Couinaud hacia el conducto izquierdo sano y mantener vigilancia prolongada (o valorar hepatectomía derecha si desarrolla atrofia o colangitis crónica).",
                        },
                    },
                    {
                        "titulo": "Colangiocarcinoma hiliar (Klatskin): estadificación Bismuth-Corlette e irresecabilidad",
                        "rotulos": [
                            "Clasificación Bismuth-Corlette",
                            "Criterios de irresecabilidad",
                            "Estadificación integral y biopsia",
                            "Pronóstico y diferenciación IgG4",
                        ],
                        "puntos": [
                            "El colangiocarcinoma perihiliar o tumor de Klatskin representa el 50 % a 60 % de los colangiocarcinomas. La clasificación de Bismuth-Corlette orienta la extensión biliar y el plan de resección: tipo I debajo de la confluencia; tipo II afecta la confluencia sin alcanzar ramas secundarias; tipo IIIa extiende al conducto derecho y secundarias derechas; tipo IIIb extiende al conducto izquierdo y secundarias izquierdas; y tipo IV compromete ramas secundarias bilaterales o enfermedad multicéntrica.",
                            "Los criterios clásicos de irresecabilidad (Jarnagin-Blumgart) incluyen: metástasis a distancia o compromiso ganglionar extra-regional (paraaórtico, celíaco o retropancreático), atrofia lobar con afectación contralateral de vena porta o ramas biliares secundarias incompatible con FLR seguro, afectación portal principal bilateral no reconstruible y extensión biliar bilateral de segundo orden (aunque algunos centros altamente especializados evalúan reconstrucciones complejas en tipo IV muy seleccionado).",
                            "Antes de operar se requieren colangiorresonancia y TC trifásica de alta calidad (siempre realizadas antes de colocar prótesis biliares que generen artefacto y colangitis), además de laparoscopía estadificadora en sospecha de diseminación peritoneal u oculta (rescata hasta 20–30 % de laparotomías innecesarias). No se exige biopsia histológica positiva para resecar una estenosis hiliar maligna típica, pero siempre debe descartarse colangitis esclerosante asociada a IgG4.",
                            "Conviene recordar que la clasificación de Bismuth-Corlette solo describe extensión ductal y no predice por sí sola invasión vascular ni ganglios, por lo que la estadificación final combina AJCC/TNM y relación con vena porta y arterias hepáticas. La resección R0 constituye la única posibilidad de curación; la supervivencia a 5 años alcanza 30 % a 45 % con márgenes negativos frente a menos de 5 % en enfermedad paliativa.",
                        ],
                    },
                    {
                        "titulo": "Drenaje biliar selectivo y resección en bloque con lóbulo caudado",
                        "rotulos": [
                            "Drenaje biliar selectivo del FLR",
                            "CPRE frente a DTBP",
                            "Lobectomía obligatoria del caudado",
                            "Adyuvancia y enfermedad avanzada",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-hepatitis-autoinmune-biliar",
                            "El diagnóstico diferencial de las colangiopatías benignas (colangitis por IgG4 y colangitis esclerosante) evita resecciones mayores innecesarias ante estenosis biliares hiliares.",
                        ),
                        "puntos": [
                            "El drenaje biliar preoperatorio en tumor de Klatskin NO es rutinario sino selectivo del FLR ante colangitis, desnutrición severa, hiperbilirrubinemia intensa o PVE previa. Drenar segmentos a resecar o contrastarlos sin drenar causa colangitis grave y eleva la mortalidad.",
                            "Entre drenaje endoscópico (CPRE con sonda nasobiliar o prótesis plástica dirigida al FLR) y transhepático percutáneo (DTBP) decide la anatomía Bismuth y experiencia local. En tipos III–IV la DTBP suele ofrecer acceso más selectivo, vigilando menor riesgo de siembra cuando CPRE es factible.",
                            "La operación curativa incluye resección en bloque de vía biliar extrahepática, hepatectomía mayor correspondiente (derecha extendida en IIIa o izquierda en IIIb), linfadenectomía portal, HYA en Y de Roux y lobectomía obligatoria del segmento I (caudado), cuyos conductos drenan en la confluencia y generan recurrencia local.",
                            "El margen biliar proximal se verifica por congelación intraoperatoria. La adyuvancia estándar es capecitabina 6 meses (BILCAP, ESMO 2023). En enfermedad avanzada, la primera línea es gemcitabina + cisplatino + durvalumab (TOPAZ-1) más perfil molecular buscando IDH1, FGFR2 o HER2.",
                        ],
                        "ejercicio": {
                            "pregunta": "A un paciente con colangiocarcinoma hiliar Bismuth IIIa que requiere hepatectomía derecha extendida con FLR izquierdo de 28 % e ictericia de 18 mg/dL, ¿qué lóbulo debe drenarse preoperatoriamente antes de realizar embolización portal derecha y qué segmento adicional debe resecarse obligatoriamente en quirófano?",
                            "respuesta": "Debe drenarse selectivamente únicamente el hígado izquierdo (FLR) —evitando contaminar el derecho que se extirpará— para permitir regeneración y PVE segura; en quirófano es obligatorio añadir la lobectomía del segmento I (lóbulo caudado) en bloque.",
                        },
                    },
                    {
                        "titulo": "Cáncer de vesícula biliar incidental: re-resección guiada por estadio T",
                        "rotulos": [
                            "Presentación incidental",
                            "Tis / T1a vs. >=T1b",
                            "Alcance de la re-resección radical",
                            "Vía biliar y sitios de puerto",
                        ],
                        "puntos": [
                            "Más del 60 % de los cánceres de vesícula operables se descubren incidentalmente en el reporte histopatológico después de una colecistectomía realizada por litiasis aparentemente benigna. Antes de planear una reoperación resulta imprescindible revisar personalmente el informe completo (profundidad T exacta, estado del margen del conducto cístico, perforación biliar intraoperatoria) y realizar una tomografía toracoabdominopélvica contrastada de reestadificación para descartar metástasis a distancia.",
                            "La profundidad tumoral T dicta de manera tajante la conducta: en carcinoma in situ (Tis) o pT1a (limitado a lámina propia) con margen cístico negativo, la colecistectomía simple ya fue curativa (supervivencia >95 %) y solo requiere seguimiento; en cambio, todo tumor >=pT1b (invade capa muscular), pT2 (perimuscular peritoneal T2a o lado hepático T2b —peor pronóstico—) o pT3 exige re-resección oncológica formal en ausencia de metástasis.",
                            "La re-resección radical (colecistectomía extendida) comprende la resección anatómica en bloque del lecho hepático correspondiente a los segmentos IVb y V (o cuña amplia de 2–3 cm con margen R0) junto con linfadenectomía formal del ligamento hepatoduodenal, arteria hepática común y región retropancreática superior (buscando al menos 6 ganglios para estadificación precisa). El momento óptimo suele ser entre 4 y 8 semanas tras la primera colecistectomía.",
                            "Dos prácticas históricas ya no se indican de forma rutinaria: la resección de la vía biliar extrahepática se reserva estrictamente para cuando el margen del conducto cístico es positivo o existe invasión directa (resecarla sin margen positivo aumenta fístulas biliares sin mejorar supervivencia); y la resección rutinaria de los sitios de puertos laparoscópicos dejó de recomendarse porque indica enfermedad sistémica sin aportar beneficio en supervivencia global.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones tardías, colangitis recurrente y enfoque multidisciplinario HPB",
                        "rotulos": [
                            "Estenosis de HYA y manejo",
                            "Riesgo de cirrosis biliar secundaria",
                            "Relevancia del volumen hospitalario",
                            "Seguimiento y terapias dirigidas",
                        ],
                        "puntos": [
                            "Incluso tras una hepaticoyeyunoanastomosis técnicamente correcta, entre 5 % y 15 % de los pacientes desarrollan estenosis tardía (la mayoría dentro de los primeros 2 a 3 años), manifestada por elevación persistente de fosfatasa alcalina, episodios de colangitis o litiasis intrahepática. El manejo escalonado prioriza primero dilatación percutánea transhepática o endoscopía asistida por balón (de enteroscopía de doble balón) antes de indicar una difícil reoperación reconstructiva.",
                            "Una obstrucción biliar compleja mal tratada o una estenosis crónica de anastomosis bilioentérica desencadena fibrosis progresiva, colangitis supurada repetida, atrofia segmentaria y finalmente cirrosis biliar secundaria con hipertensión portal e insuficiencia hepática. Este desenlace dramático subraya por qué las lesiones E1–E5 requieren un control estricto de pruebas hepáticas, imagen periódica y corrección oportuna desde el primer episodio de colestasis.",
                            "Las auditorías multicéntricas demuestran consistentemente que cuando la reparación de una lesión Strasberg E se realiza en centros HPB de alto volumen frente al hospital donde ocurrió el accidente, la tasa de fracaso se reduce drásticamente y la mortalidad posoperatoria baja de forma sustancial. La colaboración precoz entre cirujanos HPB, radiólogos intervencionistas, endoscopistas avanzados, patólogos y oncólogos determina el resultado vital y funcional.",
                            "En el cáncer biliar resecado (Klatskin y vesícula >=T1b) la vigilancia combina exploración, biomarcador CA 19-9 y tomografía cada 3 a 6 meses los primeros dos años, integrando oportunamente la quimioterapia adyuvante con capecitabina (BILCAP). Ante recaída o cáncer biliar avanzado, la secuenciación molecular (NGS) resulta obligatoria desde el inicio (ESMO 2023) para detectar fusiones FGFR2, mutaciones IDH1, amplificación HER2, BRAF V600E o inestabilidad microsatelital.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 64 años fue sometida a colecistectomía laparoscópica hace 3 semanas y patología reporta adenocarcinoma moderadamente diferenciado pT2b en la cara hepática de la vesícula con margen del conducto cístico negativo y sin ganglios visibles en TC. ¿Cuál es la cirugía exacta que le propones?",
                            "respuesta": "Re-resección oncológica radical con bisegmentectomía hepática IVb/V en bloque y linfadenectomía formal del ligamento hepatoduodenal/portal (meta >=6 ganglios), sin necesidad de resecar la vía biliar extrahepática ni los sitios de puerto de rutina.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: lesiones Strasberg E, Klatskin y cáncer de vesícula incidental",
                    "columnas": ["Entidad / estadio", "Estudio clave previo", "Conducta quirúrgica estándar", "Detalle técnico decisivo"],
                    "filas": [
                        ["Strasberg E1–E3 (tardía)", "CRMN + angio-TC (ver AHD)", "Drenar sepsis -> HYA Hepp-Couinaud (Y de Roux)", "Descender placa hiliar; esperar 6–8 semanas"],
                        ["Strasberg E4 (separadas)", "CRMN + angio-TC", "Neoconfluencia / doble HYA en Y de Roux", "Valorar hepatectomía si atrofia + lesión arterial"],
                        ["Klatskin (Bismuth I–IV)", "CRMN + TC antes de prótesis", "Drenaje selectivo FLR + hepatectomía + caudado", "Lobectomía segmento I obligatoria + BILCAP"],
                        ["Vesícula incidental >=T1b", "TC reestadificación + cístico", "Resección segmentos IVb/V + ganglios portales", "Resecar colédoco solo si margen cístico positivo"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar reparar de urgencia una lesión biliar Strasberg E en un campo peritonítico, inflamado o fuera de un centro HPB sin controlar primero la sepsis.",
                    "Reconstruir una lesión biliar compleja sin realizar angio-TC previa, pasando por alto una lesión concomitante de la arteria hepática derecha (25–30 % de los casos).",
                    "Colocar prótesis biliares en el hígado que se va a resecar o drenar sin plan en colangiocarcinoma hiliar antes de completar la estadificación trifásica.",
                    "Realizar la cirugía curativa de un tumor de Klatskin omitiendo la lobectomía en bloque del segmento I (caudado), principal fuente de recurrencia local.",
                    "Dar por terminada una colecistectomía simple en un adenocarcinoma de vesícula incidental pT1b o mayor, perdiendo la oportunidad de re-resección IVb/V curativa.",
                ],
                "perlas": [
                    "En lesiones Strasberg E tardías, la secuencia salvadora es: controlar sepsis y biloma -> CRMN + angio-TC -> derivación a centro HPB -> reparación diferida Hepp-Couinaud.",
                    "La técnica de Hepp-Couinaud baja la placa hiliar en la base de IVb para exponer el conducto hepático izquierdo largo, ancho y bien vascularizado.",
                    "Entre 25 % y 30 % de las lesiones complejas E3–E5 presentan lesión vascular concomitante (especialmente arteria hepática derecha), lo que aumenta el riesgo de estenosis e isquemia.",
                    "En colangiocarcinoma hiliar, el drenaje biliar preoperatorio es estrictamente selectivo del remanente futuro (FLR) cuando hay colangitis, desnutrición o necesidad de PVE.",
                    "Todo colangiocarcinoma hiliar resecado con intención curativa exige resección en bloque del lóbulo caudado (segmento I) y linfadenectomía portal, seguida de capecitabina adyuvante.",
                    "En cáncer de vesícula incidental, Tis/T1a con cístico negativo se cura con colecistectomía simple; >=T1b exige segmentos IVb/V + linfadenectomía portal (colédoco solo si cístico positivo).",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tercer tema del bloque para abordar dos retos mayores del hilio hepático: la reconstrucción definitiva de lesiones complejas de la vía biliar y la cirugía oncológica del colangiocarcinoma hiliar y del cáncer de vesícula incidental.",
                "puentes": [
                    "Comencemos por las lesiones complejas de Strasberg: qué diferencia cada nivel, por qué la sepsis se controla antes de operar y qué revela la angiotomografía.",
                    "Entremos al plano anatómico de la reconstrucción de Hepp-Couinaud para entender por qué el conducto hepático izquierdo ofrece una anastomosis duradera en Y de Roux.",
                    "Analicemos ahora el colangiocarcinoma hiliar o tumor de Klatskin: clasificación Bismuth-Corlette, criterios de irresecabilidad y cómo descartar simuladores benignos.",
                    "Revisemos la táctica operatoria decisiva en Klatskin: drenaje biliar selectivo únicamente del remanente futuro y resección en bloque incluyendo el lóbulo caudado.",
                    "Pasemos al escenario frecuente del cáncer de vesícula incidental: cómo leer la profundidad tumoral en patología para decidir cuándo basta la colecistectomía y cuándo re-resecar.",
                    "Cerraremos con las complicaciones tardías de las derivaciones bilioentéricas, la importancia del volumen hospitalario y el enfoque molecular moderno del cáncer biliar.",
                ],
                "cierre": "En la vía biliar no hay margen para la improvisación: en una lesión iatrogénica, el tiempo y el drenaje salvan la anastomosis; en el cáncer biliar, el drenaje selectivo, el caudado y los segmentos cuatro b y cinco salvan la vida.",
            },
            "tarjetas": [
                card("¿Cómo se diferencian anatómica y funcionalmente las lesiones Strasberg E3 y E4?", "En la E3 la lesión está en el techo de la confluencia pero se conserva la comunicación entre los conductos derecho e izquierdo; en la E4 se destruye la confluencia y ambos conductos quedan aislados."),
                card("¿Qué caracteriza a una lesión biliar Strasberg E5?", "Afectación simultánea del eje biliar principal (conducto hepático común) acompañada de la sección o estenosis de un conducto hepático derecho sectorial aberrante."),
                card("¿Por qué es obligatoria una angio-TC trifásica junto con la colangiorresonancia antes de reconstruir una lesión Strasberg E3–E5?", "Porque entre 25 % y 30 % asocian lesión de la arteria hepática derecha, lo que provoca isquemia ductal, estenosis de anastomosis, pseudoaneurismas o atrofia lobar."),
                card("¿Cuál es la ventaja anatómica fundamental que aprovecha la técnica de Hepp-Couinaud al descender la placa hiliar?", "Expone la porción horizontal extrahepática larga, ancha y ricamente vascularizada del conducto hepático izquierdo bajo el segmento IVb para construir una HYA sin tensión."),
                card("¿Qué longitud debe tener el asa desfuncionalizada en Y de Roux en una hepaticoyeyunoanastomosis compleja y qué sutura se emplea?", "50 a 70 cm para minimizar reflujo y colangitis ascendente, utilizando sutura monofilamento absorbible fina (4-0 o 5-0) en un plano mucosa-a-mucosa."),
                card("En la clasificación Bismuth-Corlette del tumor de Klatskin, ¿qué distingue un tipo IIIa de un tipo IIIb y de un tipo IV?", "IIIa compromete confluencia y ramas secundarias derechas; IIIb compromete confluencia y ramas secundarias izquierdas; IV extiende a ramas secundarias bilaterales o es multicéntrico."),
                card("¿Cuándo está indicado el drenaje biliar preoperatorio en el colangiocarcinoma hiliar y qué parte del hígado debe drenarse?", "De forma selectiva únicamente sobre el volumen hepático remanente futuro (FLR) ante colangitis, desnutrición severa, ictericia alta previa a PVE o FLR marginal (<30–40 %)."),
                card("¿Por qué la resección curativa del colangiocarcinoma hiliar exige incluir obligatoriamente el lóbulo caudado (segmento I)?", "Porque los conductos biliares del caudado drenan directamente en la confluencia hiliar y albergan invasión tumoral microscópica, siendo el foco principal de recurrencia local."),
                card("¿Qué esquema adyuvante y qué primera línea sistémica avanzada recomiendan las guías ESMO 2023 para el colangiocarcinoma?", "Capecitabina oral por 6 meses como adyuvancia (BILCAP); en enfermedad avanzada/irresecable, gemcitabina + cisplatino asociado a inmunoterapia con durvalumab (TOPAZ-1)."),
                card("En un cáncer de vesícula incidental con margen cístico negativo, ¿a partir de qué estadio T está indicada la re-resección radical?", "En Tis y pT1a basta la colecistectomía simple (curación >95 %). A partir de pT1b (invasión de capa muscular), T2 y T3 se indica re-resección oncológica formal."),
                card("¿En qué consiste exactamente la re-resección radical de un cáncer de vesícula incidental >=pT1b?", "Resección hepática en bloque del lecho vesicular (segmentos IVb y V) más linfadenectomía formal portal/hepatoduodenal (meta >=6 ganglios), entre 4 y 8 semanas tras la primera cirugía."),
                card("¿Cuándo se debe resecar la vía biliar extrahepática durante la re-resección de un cáncer de vesícula incidental?", "Únicamente si el margen del conducto cístico es positivo para malignidad o hay invasión directa de la vía biliar; hacerlo de rutina no mejora supervivencia y aumenta fístulas."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 39 años es referida al día 9 poscolecistectomía difícil por fiebre de 38.8 °C, bilis abundante por el drenaje y colección subhepática de 10 cm. Está taquicárdica (112 lpm) pero normotensa. ¿Cuál es la primera conducta correcta?",
                    [
                        ("Entrar hoy mismo a laparotomía para hacer anastomosis término-terminal del colédoco", False, "Reparar en campo séptico/inflamado y anastomosis ducto-ducto conllevan altísima tasa de estenosis y fuga."),
                        ("Controlar la sepsis con antibióticos, drenaje percutáneo del biloma, soporte nutricional y realizar CRMN + angio-TC para planear reparación diferida Hepp-Couinaud en centro HPB", True, "Exacto: WSES 2021 prioriza el control de sepsis y mapeo biliovascular antes de la reconstrucción diferida a 6–8 semanas."),
                        ("Retirar el drenaje abdominal y observar con analgésicos orales", False, "Retirar el drenaje precipita peritonitis biliar generalizada y choque séptico."),
                        ("Colocar únicamente un clip laparoscópico a ciegas en la fuga", False, "Agrava la altura de la lesión y puede causar lesión vascular iatrogénica adicional."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de las siguientes lesiones descritas en la colangiorresonancia corresponde a una lesión Strasberg E4?",
                    [
                        ("Fuga del muñón del conducto cístico con eje biliar principal íntegro", False, "Eso define una lesión Strasberg tipo A."),
                        ("Estenosis circunferencial del colédoco distal situada a 3 cm por debajo de la confluencia", False, "Corresponde a una lesión Strasberg E1 (>2 cm distal a la confluencia)."),
                        ("Destrucción completa de la confluencia hiliar dejando los conductos hepáticos derecho e izquierdo separados y sin comunicación entre sí", True, "Correcto: la pérdida de continuidad entre ambos conductos principales caracteriza al nivel E4 (Bismuth IV)."),
                        ("Lesión térmica lateral menor que compromete 30 % de la circunferencia del colédoco", False, "Eso corresponde a una lesión Strasberg tipo D."),
                    ],
                ),
                preg(
                    3,
                    "Durante la planeación reconstructiva de una lesión Strasberg E3 en un centro HPB, ¿por qué se prefiere realizar una hepaticoyeyunoanastomosis según la técnica de Hepp-Couinaud?",
                    [
                        ("Porque desciende la placa hiliar bajo el segmento IVb exponiendo el trayecto horizontal largo y bien vascularizado del conducto hepático izquierdo para una anastomosis amplia sin tensión", True, "Acertado: aprovecha la anatomía extraparenquimatosa del conducto izquierdo evitando estenosis tardía."),
                        ("Porque permite suturar directamente al colédoco distal isquémico sin usar intestino", False, "Hepp-Couinaud siempre emplea un asa yeyunal en Y de Roux, nunca ducto-ducto."),
                        ("Porque evita por completo el uso de asa desfuncionalizada en Y de Roux", False, "Requiere un asa en Y de Roux de 50 a 70 cm."),
                        ("Porque implica realizar obligatoriamente una pancreatectomía distal concomitante", False, "No guarda ninguna relación con la cola pancreática."),
                    ],
                ),
                preg(
                    4,
                    "Un paciente de 66 años presenta ictericia obstructiva indolora y la colangiorresonancia (realizada antes de endoscopía) muestra una masa hiliar que involucra la confluencia y se extiende a los conductos secundarios del lado izquierdo (sin infiltrar secundarios derechos ni metástasis). ¿Qué tipo de Bismuth-Corlette es?",
                    [
                        ("Tipo I", False, "El tipo I se limita por debajo de la confluencia hepática."),
                        ("Tipo II", False, "El tipo II involucra la confluencia pero no penetra a ramas secundarias."),
                        ("Tipo IIIa", False, "El IIIa invade el lado derecho y sus conductos secundarios."),
                        ("Tipo IIIb", True, "Exacto: el tipo IIIb compromete la confluencia y las ramas secundarias del conducto hepático izquierdo."),
                    ],
                ),
                preg(
                    5,
                    "Al preparar para cirugía curativa a un paciente con tumor de Klatskin Bismuth IIIa que presenta bilirrubina de 20 mg/dL, desnutrición leve y necesitará hepatectomía derecha extendida con PVE previa, ¿qué principio rige el drenaje biliar preoperatorio?",
                    [
                        ("Drenar de rutina ambos hemohígados con cuatro prótesis metálicas no retirables", False, "Las prótesis metálicas interfieren con el margen quirúrgico y drenar el lado resecable eleva el riesgo de sepsis."),
                        ("Evitar siempre cualquier drenaje aunque exista colangitis activa", False, "La colangitis y la bilirrubina elevada previa a PVE son indicaciones claras de drenaje selectivo."),
                        ("Drenar selectivamente únicamente el volumen hepático remanente futuro (lóbulo izquierdo) para optimizar su función y regeneración", True, "Correcto: el drenaje selectivo del FLR reduce colangitis y favorece la hipertrofia tras embolización portal."),
                        ("Colocar únicamente un drenaje biliar externo en el lóbulo derecho que se va a extirpar", False, "Drenar solo el lado que se resecará deja colestásico e insuficiente al futuro remanente izquierdo."),
                    ],
                ),
                preg(
                    6,
                    "En una hepatectomía curativa por colangiocarcinoma hiliar (Klatskin), ¿qué segmento hepático adicional debe resecarse sistemáticamente en bloque para disminuir drásticamente la recurrencia local?",
                    [
                        ("Segmento III de forma aislada", False, "No resuelve el drenaje biliar directo hacia la confluencia."),
                        ("Segmento I (lóbulo caudado)", True, "Acertado: los conductos del caudado drenan directamente en la confluencia hiliar y suelen estar infiltrados microscópicamente."),
                        ("Segmento VI únicamente", False, "El segmento VI es lateral posterior derecho y no tiene relación ductal directa con la confluencia."),
                        ("Ninguno; basta la enucleación mucosa intraluminal", False, "La enucleación mucosa deja enfermedad invasiva residual con recaída casi segura."),
                    ],
                ),
                preg(
                    7,
                    "Patología reporta adenocarcinoma incidental de vesícula biliar limitado estrictamente a la lámina propia (pT1a) con margen del conducto cístico negativo en una mujer de 54 años poscolecistectomía laparoscópica sin perforación. ¿Cuál es la conducta indicada?",
                    [
                        ("Vigilancia clínica y seguimiento: la colecistectomía simple es curativa (>95 %)", True, "Exacto: solo a partir de pT1b (invasión muscular) se indica re-resección radical IVb/V con linfadenectomía."),
                        ("Re-resección hepática urgente de segmentos IVb/V más resección del colédoco", False, "Constituye sobretratamiento con morbilidad innecesaria en estadio pT1a."),
                        ("Quimiorradioterapia neoadyuvante seguida de hepatectomía derecha", False, "Sin sustento alguno en carcinoma pT1a completamente resecado."),
                        ("Escisión quirúrgica de todos los sitios de puertos laparoscópicos", False, "No está indicada ni siquiera en estadios mayores de forma rutinaria."),
                    ],
                ),
                preg(
                    8,
                    "Un hombre de 61 años operado hace 4 semanas de colecistectomía laparoscópica presenta en el reporte final adenocarcinoma vesicular pT2a (invade tejido conectivo perimuscular peritoneal) con margen cístico negativo y TC sin metástasis. ¿Qué extensión quirúrgica corresponde?",
                    [
                        ("Únicamente vigilancia con ultrasonido anual sin reoperar", False, "Los tumores >=pT1b tienen alto riesgo de invasión hepática y ganglionar oculta."),
                        ("Resección obligatoria del colédoco y de los sitios de puertos laparoscópicos dejando intacto el hígado", False, "Omite la resección hepática y ganglionar esencial e incluye maniobras innecesarias con cístico negativo."),
                        ("Pancreatoduodenectomía de Whipple profiláctica", False, "Desproporcionada y no indicada en ausencia de enfermedad peripancreática invasiva."),
                        ("Re-resección radical con bisegmentectomía hepática IVb/V en bloque y linfadenectomía formal portal/hepatoduodenal (meta >=6 ganglios), conservando la vía biliar", True, "Correcto: cumple el estándar oncológico exacto para >=pT1b con margen cístico negativo."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Dos decisiones decisivas en el hilio: lesión Strasberg E y Klatskin Bismuth IIIa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes de un hospital periférico a una paciente de 44 años al día 8 tras una colecistectomía difícil, con fiebre de 38.6 °C, fuga de 600 mL/día de bilis por el drenaje y un biloma subhepático de 9 cm. No se ha realizado angio-TC ni colangiorresonancia. ¿Qué ordenas primero?",
                        "opciones": [
                            {"t": "Llevarla de inmediato a quirófano para reparar con hepaticoyeyunoanastomosis en agudo", "ok": False, "ir": "n1", "fb": "Error de alto riesgo: operar en agudo sobre peritonitis biliar y sin mapa vascular multiplica las estenosis y la mortalidad."},
                            {"t": "Estabilizar, antibióticos IV, drenaje percutáneo del biloma, soporte nutricional y solicitar CRMN + angio-TC para evaluar lesión vascular asociada antes de planeación diferida", "ok": True, "ir": "n2", "fb": "Excelente criterio: controlas la sepsis primero y aseguras el mapeo biliovascular indispensable."},
                            {"t": "Retirar el drenaje externo y vigilar con omeprazol por 48 horas", "ok": False, "ir": "n1", "fb": "Empeora rápidamente hacia peritonitis biliar difusa y choque séptico."},
                        ],
                    },
                    "n2": {
                        "texto": "La CRMN revela una lesión Strasberg E3 (en el techo de la confluencia con comunicación derecha-izquierda preservada) y la angio-TC descarta lesión arterial. Seis semanas después, ya fría y sin sepsis, entras a reconstruir en centro HPB. ¿Qué técnica ejecutas?",
                        "opciones": [
                            {"t": "Anastomosis ducto-ducto término-terminal sobre una sonda en T", "ok": False, "ir": "n2", "fb": "Altísima tasa de estenosis tardía por isquemia y tensión sobre los extremos lesionados."},
                            {"t": "Hepaticoyeyunoanastomosis amplia en Y de Roux (50–70 cm) con técnica de Hepp-Couinaud descendiendo la placa hiliar bajo IVb", "ok": True, "ir": "n3", "fb": "Impecable: garantizas anastomosis amplia, bien vascularizada y sin tensión."},
                            {"t": "Hepaticoduodenostomía tensa en la primera porción duodenal", "ok": False, "ir": "n2", "fb": "No es la reconstrucción preferida en lesiones hiliares por tensión, reflujo y riesgo de fístula duodenal."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente valoras un segundo caso: colangiocarcinoma hiliar Bismuth IIIa sin metástasis con bilirrubina de 19 mg/dL que requerirá hepatectomía derecha extendida. El endoscopista pregunta si drena todo el hígado y tu residente pregunta qué incluye la pieza definitiva. ¿Qué indicas?",
                        "opciones": [
                            {"t": "Drenar selectivamente solo el remanente futuro izquierdo y resecar en bloque vía biliar, hígado derecho extendido, linfadenectomía portal y lóbulo caudado (segmento I)", "ok": True, "ir": "fin", "fb": "Excelente dominio HPB: drenaje selectivo del FLR + resección obligatoria del caudado maximizan la curación y seguridad."},
                            {"t": "Drenar ambos lóbulos con stents metálicos no retirables y preservar siempre el segmento I", "ok": False, "ir": "n3", "fb": "Contamina el lado resecable, dificulta márgenes y omitir el caudado dispara la recurrencia local."},
                            {"t": "No drenar ni resecar el hígado; limitarse a resecar el conducto colédoco aislado", "ok": False, "ir": "n3", "fb": "La resección aislada de la vía biliar en Bismuth IIIa deja tumor residual con pésima supervivencia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Dominaste la secuencia segura en lesiones Strasberg E3, la técnica Hepp-Couinaud y la estrategia oncológica curativa en el tumor de Klatskin.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES — Detection and Management of Bile Duct Injury During Cholecystectomy", "anio": 2021, "url": "https://doi.org/10.1186/s13017-021-00369-w"},
                {"nombre": "ESMO — Biliary Tract Cancer: Clinical Practice Guideline", "anio": 2023, "url": "https://doi.org/10.1016/j.annonc.2022.10.506"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Biliary Tract Cancers", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
                {"nombre": "ERAS Society — Guidelines for Perioperative Care for Liver Surgery", "anio": 2022, "url": "https://doi.org/10.1007/s00268-022-06732-5"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b2-cancer-pancreas-whipple",
            "numero": 4,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Cáncer de páncreas y tumores periampulares",
            "subtitulo": "Adenocarcinoma ductal pancreático y periampulares, criterios NCCN de resecabilidad, neoadyuvancia, Whipple, RAMPS y complicaciones ISGPS (POPF, DGE y PPH)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Criterios vasculares NCCN, pancreatoduodenectomía de Whipple (arteria hepática derecha reemplazada), pancreatectomía distal RAMPS y complicaciones ISGPS",
            "preguntaInicial": "Un paciente de 67 años con ictericia indolora, pérdida de peso y CA 19-9 de 420 U/mL presenta en la TC pancreática trifásica una masa de 3.2 cm en la cabeza pancreática con contacto de 120° sobre la arteria mesentérica superior y además una arteria hepática derecha originada en la propia mesentérica superior: ¿cómo lo estadificas según NCCN, qué estrategia oncológica priorizas y qué complicaciones específicas ISGPS vigilarás tras el Whipple?",
            "resumen": {
                "intro": "El adenocarcinoma ductal pancreático mantiene uno de los pronósticos más severos de la oncología digestiva, pero la combinación de estadificación vascular precisa (NCCN), neoadyuvancia sistémica moderna, técnica quirúrgica estandarizada (Whipple y RAMPS) y rescate temprano de complicaciones ISGPS ha duplicado la supervivencia de los pacientes operados en centros de alto volumen. Este tema consolida el criterio quirúrgico y oncológico esencial para el R3.",
                "secciones": [
                    {
                        "titulo": "Adenocarcinoma ductal pancreático, tumores periampulares y protocolo diagnóstico",
                        "rotulos": [
                            "Cuatro tumores periampulares",
                            "Presentación y signo de Courvoisier",
                            "TC trifásica y CA 19-9",
                            "USE-biopsia y laparoscopía",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b2-svg-cancer-pancreas",
                            "Clasificación vascular NCCN de resecabilidad, pasos críticos en Whipple y RAMPS, y definiciones ISGPS de fístula pancreática, DGE y hemorragia.",
                        ),
                        "puntos": [
                            "Las neoplasias periampulares se originan en la vecindad de la ampolla de Vater y comparten presentación obstructiva y cirugía (pancreatoduodenectomía de Whipple), aunque difieren notablemente en pronóstico. De mayor a menor supervivencia a 5 años se ordenan habitualmente: carcinoma ampular (40–60 %), adenocarcinoma duodenal (35–50 %), colangiocarcinoma distal (25–35 %) y adenocarcinoma ductal pancreático (15–25 % tras resección R0 y adyuvancia), explicando la importancia del muestreo patológico exacto.",
                            "El adenocarcinoma ductal pancreático (PDAC) predomina en cabeza y proceso uncinado (65–70 %), debutando con ictericia obstructiva indolora, coluria, acolia, pérdida ponderal y vesícula palpable indolora (signo de Courvoisier-Terrier). Los tumores de cuerpo y cola cursan de forma silenciosa y suelen presentarse tardíamente con dolor dorsal irradiado (infiltración celíaca) o metástasis; la diabetes mellitus de reciente inicio después de los 50 años representa una pista diagnóstica clave.",
                            "El estándar de estadificación es la tomografía computada multidetector en protocolo pancreático trifásico con cortes finos (1 a 3 mm): fase arterial pancreática tardía (resalta la hipodensidad tumoral y arterias) y fase venosa portal (evalúa hígado, vena porta y vena mesentérica superior). El marcador CA 19-9 orienta pronóstico y respuesta, recordando dos trampas: se eleva falsamente con colestasis/ictericia y resulta indetectable en 5 % a 10 % de la población Lewis negativa.",
                            "No se requiere biopsia obligatoria para ir directo a cirugía en un tumor claramente resecable típico, pero sí resulta indispensable (preferentemente por ultrasonido endoscópico con aguja fina/gruesa, USE-PAAF/B) antes de iniciar neoadyuvancia o quimioterapia paliativa. En tumores resecables o limítrofes con factores de alto riesgo (CA 19-9 muy elevado, lesión >3 cm, cuerpo/cola), la laparoscopía estadificadora descarta metástasis peritoneales o subcapsulares ocultas evitando laparotomías inútiles.",
                        ],
                    },
                    {
                        "titulo": "Criterios NCCN de resecabilidad vascular y papel de la terapia neoadyuvante",
                        "rotulos": [
                            "Resecable vs. limítrofe",
                            "Localmente avanzado",
                            "Neoadyuvancia y adyuvancia",
                            "Medicina de precisión (BRCA)",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "La integración de regímenes sistémicos activos (mFOLFIRINOX, gemcitabina/nab-paclitaxel y mantenimiento dirigido) ha transformado la resecabilidad y supervivencia del cáncer de páncreas.",
                        ),
                        "puntos": [
                            "Las guías NCCN clasifican el contacto tumoral en tres grupos: resecable cuando no hay contacto arterial (tronco celíaco, arteria mesentérica superior [AMS] ni arteria hepática común [AHC]) y no hay contacto venoso con VMS/VP o es <=180° sin irregularidad del contorno venoso; y limítrofe (borderline) ante contacto arterial <=180° con AMS o tronco celíaco, contacto corto reconstruible con AHC sin extensión a la bifurcación, o compromiso venoso >180° o <=180° con irregularidad o trombosis que permita reconstrucción venosa segura.",
                            "Se considera localmente avanzado (irresecable de inicio) aquel tumor con contacto >180° sobre AMS o tronco celíaco, contacto directo con la aorta o trombosis venosa no reconstruible por extensión distal a las ramas yeyunales. El enfoque internacional ABC suma al eje anatómico (A) los factores biológicos (B: CA 19-9 >500 U/mL o ganglios sospechosos) y condicionales (C: ECOG >=2 o comorbilidad severa) que favorecen quimioterapia neoadyuvante inicial antes de intentar una resección de alto riesgo.",
                            "La neoadyuvancia es el estándar actual en tumores limítrofes y en intento de conversión de localmente avanzados, utilizando regímenes activos como mFOLFIRINOX o gemcitabina más nab-paclitaxel (± quimiorradioterapia selectiva). Su lógica doble elimina micrometástasis tempranas, mejora la tasa de márgenes R0 y selecciona biológicamente a quienes realmente se benefician de un Whipple. En pacientes resecables operados de inicio, la adyuvancia estándar es mFOLFIRINOX por 6 meses (PRODIGE 24, ESMO 2023) o gemcitabina más capecitabina.",
                            "Toda persona diagnosticada con cáncer de páncreas debe recibir asesoramiento y prueba genética germinal (guías NCCN/ESMO) independientemente de la historia familiar: las mutaciones en BRCA1/2 o PALB2 (~5–8 %) confieren alta sensibilidad a platino y permiten terapia de mantenimiento con olaparib (estudio POLO) en enfermedad metastásica estable. Igualmente, el tamizaje somático de inestabilidad microsatelital (MSI-H) abre opciones de inmunoterapia dirigida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una TC pancreática muestra un adenocarcinoma de cabeza de 3.0 cm que rodea 140° de la arteria mesentérica superior y estrecha el contorno lateral de la vena porta en 180°, sin metástasis hepáticas ni ascitis. ¿Cómo se clasifica según NCCN y cuál es el siguiente paso?",
                            "respuesta": "Se clasifica como limítrofe (borderline resectable) por contacto arterial <=180° con la AMS e irregularidad venosa. El siguiente paso es biopsia por USE-PAAF/B para confirmación histológica (más drenaje biliar si hay ictericia alta/colangitis) seguida de quimioterapia neoadyuvante antes de reevaluar cirugía.",
                        },
                    },
                    {
                        "titulo": "Pancreatoduodenectomía de Whipple: principios técnicos y variaciones anatómicas",
                        "rotulos": [
                            "Clásica vs. preservación pilórica",
                            "Drenaje biliar preoperatorio",
                            "Arteria hepática derecha reemplazada",
                            "Margen uncinado y reconstrucción",
                        ],
                        "puntos": [
                            "La pancreatoduodenectomía clásica de Whipple (con antrectomía) y la variante con preservación pilórica (Longmire-Traverso) ofrecen resultados oncológicos, tasas de margen R0 y supervivencia equivalentes en ensayos aleatorizados. La decisión suele basarse en la extensión proximal hacia bulbo duodenal y preferencia del centro. En cambio, el drenaje biliar preoperatorio NO debe hacerse de rutina en tumores resecables operables de inmediato salvo colangitis, ictericia extrema o retraso por neoadyuvancia.",
                            "Una trampa anatómica capital en el ligamento hepatoduodenal es la arteria hepática derecha reemplazada o accesoria (15–20 % de los pacientes): nace de la AMS y asciende posterior y lateral al colédoco y vena porta. Identificarla en la TC trifásica y preservarla evita necrosis hepática, abscesos y dehiscencia bilioentérica. Igualmente, antes de dividir la arteria gastroduodenal siempre se realiza la prueba de oclusión temporal palpando flujo pulsátil en la arteria hepática propia para descartar estenosis crítica del tronco celíaco (ligamento arcuato medio).",
                            "El margen quirúrgico que con mayor frecuencia resulta positivo (R1) tras un Whipple es el retroperitoneal o uncinado (tejido perineural y linfático adherido a la cara derecha de la AMS). El abordaje artery-first (disección temprana de la AMS antes de seccionar el cuello pancreático) confirma resecabilidad arterial real evitando quedar atrapado en un margen inextirpable y permite resecar en bloque todo el mesopancreas incluyendo la lámina derecha perivascular.",
                            "La secuencia reconstructiva tradicional utiliza una única asa yeyunal distal: primero la pancreatoyeyunoanastomosis (ducto-mucosa o invaginación, pieza clave para prevenir fístula), seguida de la hepaticoyeyunoanastomosis término-lateral (un plano absorbible fino) y finalmente la gastroyeyuno o duodenoyeyunoanastomosis. La ruta antecólica de la anastomosis gástrica tiende a reducir la incidencia de vaciamiento gástrico retardado y facilita reintervenciones endoscópicas si fuese necesario.",
                        ],
                    },
                    {
                        "titulo": "Pancreatectomía distal radical RAMPS en tumores de cuerpo y cola",
                        "rotulos": [
                            "Indicación y esplenectomía",
                            "Concepto anatómico RAMPS",
                            "Plano anterior vs. posterior",
                            "Profilaxis pos-esplenectomía",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "Las relaciones retroperitoneales del cuerpo, cola y cuello pancreáticos con los vasos esplénicos, vena porta y arteria mesentérica superior guían los planos de Whipple y RAMPS.",
                        ),
                        "puntos": [
                            "Los adenocarcinomas ductales de cuerpo y cola pancreáticos requieren pancreatectomía distal acompañada obligatoriamente de esplenectomía en bloque para lograr una linfadenectomía adecuada (ganglios del hilio esplénico y arteria esplénica) y márgenes mediales limpios. A diferencia de lesiones benignas o quísticas seleccionadas, en adenocarcinoma invasivo no se intenta preservar el bazo ni los vasos esplénicos.",
                            "La técnica RAMPS (pancreatosplenectomía modular anterógrada radical, Strasberg) mejora los márgenes posteriores R0 y el recuento ganglionar frente a la retrógrada clásica. Avanza de derecha a izquierda: secciona temprano el cuello pancreático, controla los vasos esplénicos en su origen y diseca el flanco izquierdo de la AMS.",
                            "Según la profundidad posterior se eligen dos planos: RAMPS anterior (por delante de la fascia renal respetando la suprarrenal izquierda) o RAMPS posterior (si roza o invade la fascia renal, extirpando en bloque la fascia de Gerota y la glándula suprarrenal izquierda).",
                            "Tras esplenectomía es obligatoria la vacunación contra encapsulados (neumococo, meningococo y Haemophilus influenzae tipo b), idealmente 2 semanas antes o previo al egreso. Cerrar cuidadosamente el muñón (engrapadora reforzada o sutura selectiva del Wirsung) reduce la fístula distal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un tumor ductal invasivo de 4 cm en la cola pancreática contacta la fascia de Gerota izquierda en la TC pero respeta el tronco celíaco y la AMS. ¿Qué plano quirúrgico seleccionas durante la técnica RAMPS y qué profilaxis infecciosa es obligatoria?",
                            "respuesta": "Se ejecuta RAMPS posterior, incluyendo en bloque la fascia renal anterior (Gerota) y la glándula suprarrenal izquierda para asegurar margen retroperitoneal R0; además se indica vacunación frente a bacterias encapsuladas (neumococo, meningococo y Haemophilus influenzae tipo b).",
                        },
                    },
                    {
                        "titulo": "Fístula pancreática posoperatoria (ISGPS 2016/2017): prevención y manejo",
                        "rotulos": [
                            "Criterio diagnóstico día >=3",
                            "Fuga bioquímica vs. B y C",
                            "Factores de riesgo (FRS)",
                            "Estrategia terapéutica escalonada",
                        ],
                        "puntos": [
                            "La fístula pancreática posoperatoria (POPF) representa el motor principal de morbimortalidad tras cirugía pancreática. El consenso ISGPS (2016/2017) la define como cualquier volumen medible de líquido de drenaje en el día 3 posoperatorio o después con actividad de amilasa superior a tres veces el límite superior sérico normal institucional, asociado obligatoriamente a una condición clínicamente relevante directamente atribuible a la fuga enzimática.",
                            "La reforma internacional convirtió el antiguo grado A en fuga bioquímica (amilasa >3× sin repercusión clínica ni cambio en el manejo rutinario, por lo que ya no constituye complicación mayor). El Grado B exige modificación del curso clínico (drenaje mantenido >3 semanas, reposicionamiento o drenaje percutáneo/endoscópico, antibióticos dirigidos o falla orgánica transitoria). El Grado C define gravedad extrema: reoperación de urgencia, falla orgánica persistente o múltiple, o muerte atribuible.",
                            "El riesgo de POPF se estratifica mediante el Fistula Risk Score, siendo los factores predictivos más potentes la textura glandular blanda (no fibrótica, típica de ampulomas o tumores quísticos), un conducto de Wirsung fino (<=3 mm), patología distinta al adenocarcinoma ductal y pérdida sanguínea intraoperatoria elevada. En pacientes de muy bajo riesgo puede considerarse retiro temprano de drenajes si la amilasa en el día 1 resulta muy baja.",
                            "El manejo de la fístula grado B privilegia siempre el abordaje menos invasivo (step-up): drenaje percutáneo dirigido de colecciones, irrigación, antibióticos guiados por cultivo, nutrición enteral distal (preferida sobre parenteral si no hay íleo severo) y vigilancia estricta de signos sépticos. La reoperación queda restringida al fracaso hemodinámico, sepsis incontrolable o necrosis anastomótica (pancreatectomía total de salvamento o drenaje amplio en Grado C).",
                        ],
                    },
                    {
                        "titulo": "Vaciamiento gástrico retardado (DGE) y hemorragia pospancreatectomía (PPH)",
                        "rotulos": [
                            "Vaciamiento retardado A–C",
                            "Descartar colección oculta",
                            "PPH temprana vs. tardía",
                            "Sangrado centinela y angio-TC",
                        ],
                        "puntos": [
                            "El vaciamiento gástrico retardado (DGE, ISGPS 2007) afecta al 15 % a 30 % de los Whipples sin implicar necesariamente obstrucción mecánica de la anastomosis. Se gradúa por necesidad de sonda nasogástrica (SNG) o intolerancia a dieta sólida: Grado A (SNG 4–7 días o sin sólidos al día 7); Grado B (SNG 8–14 días o sin sólidos al día 14); Grado C (SNG >14 días o imposibilidad de sólidos al día 21), requiriendo soporte nutricional enteral distal o parenteral si se prolonga.",
                            "Regla clínica esencial ante cualquier DGE inesperado: hasta 60 % de los casos son secundarios a una complicación intraabdominal oculta, principalmente una fístula pancreática, fuga bilioentérica o colección infectada retrogástrica que ocasiona íleo regional. Por lo tanto, antes de atribuir el cuadro a atonía gástrica primaria y prescribir únicamente procinéticos (eritromicina o metoclopramida), siempre debe obtenerse una TC contrastada para descartar y drenar cualquier colección subyacente.",
                            "La hemorragia pospancreatectomía (PPH, ISGPS 2007) temprana (<=24 h) refleja falla hemostática o coagulopatía y exige reexploración o endoscopía; la tardía (>24 h, días 5–14) suele originarse por digestión enzimática de muñones arteriales (gastroduodenal o hepática común) con pseudoaneurisma.",
                            "Cualquier sangre roja leve por drenajes o sonda desde el día 5 es un sangrado centinela anunciando ruptura catastrófica de pseudoaneurisma. En estables prioriza angio-TC urgente y embolización o stent recubierto; la laparotomía se reserva para choque refractario.",
                        ],
                        "ejercicio": {
                            "pregunta": "En el día 9 pos-Whipple, un paciente con fístula pancreática Grado B en vigilancia expulsa 120 mL de sangre roja fresca por el drenaje y su FC sube brevemente a 108 lpm, normalizándose a 88 lpm con PA 116/74 mmHg. ¿Cuál es la conducta inmediata salvadora?",
                            "respuesta": "Reconocerlo como un sangrado centinela de probable pseudoaneurisma de arteria gastroduodenal/hepática erosionado por la fístula; activar protocolo de emergencia, cruzar sangre y realizar angio-TC urgente con radiología intervencionista lista para stent recubierto o embolización, evitando laparotomía ciega de primera intención.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: resecabilidad NCCN y complicaciones mayores ISGPS",
                    "columnas": ["Categoría / complicación", "Definición clave", "Manejo estándar", "Trampa crítica a evitar"],
                    "filas": [
                        ["NCCN Limítrofe (borderline)", "Arteria <=180° (AMS/celíaco) o VP/VMS >180° reconstruible", "Biopsia USE + neoadyuvancia -> reevaluar Whipple", "Operar directo sin descartar margen uncinado positivo"],
                        ["POPF Grado B (ISGPS 2016)", "Amilasa >=3× día >=3 + cambio de manejo no reop.", "Drenaje >3 sem, drenaje percutáneo, ATB, nutrición", "Confundir fuga bioquímica (ex-A) con fístula real"],
                        ["DGE (ISGPS 2007)", "SNG >=4–7 d (A), 8–14 d (B), >14 d (C)", "TC para excluir colección + procinéticos/nutrición", "Asumir DGE primario sin descartar absceso o POPF"],
                        ["PPH tardía (>24 h)", "Sangrado centinela por erosión/pseudoaneurisma", "Angio-TC urgente + embolización o stent recubierto", "Reoperar a ciegas en paciente estable con sangrado"],
                    ],
                },
                "banderas_rojas": [
                    "Ignorar en la TC trifásica una arteria hepática derecha reemplazada nacida de la AMS (15–20 % de los casos), arriesgando necrosis hepática y dehiscencia biliar en el Whipple.",
                    "Tratar como 'sin importancia' un sangrado centinela escaso por drenajes o sonda nasogástrica después del día 5 pos-Whipple sin activar angio-TC y radiología intervencionista.",
                    "Asumir vaciamiento gástrico retardado aislado y mantener sonda semanas sin realizar tomografía que descarte una fístula pancreática o colección oculta subyacente.",
                    "Operar de inicio un tumor pancreático anatómicamente limítrofe (>180° venoso o <=180° AMS) sin ofrecer quimioterapia neoadyuvante previa.",
                    "Omitir la vacunación contra bacterias encapsuladas en todo paciente sometido a pancreatectomía distal radical (RAMPS) con esplenectomía.",
                ],
                "perlas": [
                    "De mejor a peor supervivencia tras cirugía periampular: ampuloma > adenocarcinoma duodenal > colangiocarcinoma distal > adenocarcinoma ductal pancreático.",
                    "En TC pancreática trifásica, el contacto arterial <=180° (AMS/celíaco) o venoso >180° reconstruible define enfermedad limítrofe tributaria de neoadyuvancia.",
                    "El margen quirúrgico más frecuentemente positivo (R1) en el Whipple es el retroperitoneal/uncinado (AMS); el abordaje artery-first mejora la evaluación y radicalidad.",
                    "La arteria hepática derecha reemplazada surge de la AMS en 15–20 % de los pacientes y asciende posterior y lateral al colédoco; debe buscarse siempre antes de cortar.",
                    "La reforma ISGPS 2016/2017 convirtió la antigua fístula grado A en 'fuga bioquímica' sin relevancia clínica; solo los grados B y C son verdaderas fístulas.",
                    "Ante hemorragia tardía (>24 h) pos-Whipple, sospecha pseudoaneurisma por fístula pancreática: angio-TC y terapia endovascular superan ampliamente a la reoperación inmediata en estables.",
                ],
            },
            "guion": {
                "entrada": "Entramos al cuarto tema, dedicado al cáncer de páncreas y los tumores periampulares. Vamos a unir la precisión anatómica de la tomografía trifásica con las decisiones clave del Whipple, la pancreatectomía distal radical y el rescate inteligente de las complicaciones.",
                "puentes": [
                    "Empecemos diferenciando los cuatro tumores periampulares, el valor de la tomografía pancreática trifásica y las trampas clásicas del marcador CA diecinueve guión nueve.",
                    "Pasemos a los criterios de resecabilidad vascular de la red NCCN y por qué la quimioterapia neoadyuvante y las pruebas genéticas cambiaron la estrategia.",
                    "Entremos ahora al quirófano del Whipple para revisar el margen uncinado, la preservación pilórica y la obligada búsqueda de una arteria hepática derecha reemplazada.",
                    "Avancemos hacia el cuerpo y cola del páncreas con la técnica radical anterógrada modular, diferenciando sus planos anterior y posterior.",
                    "Analicemos la actualización internacional de fístula pancreática: qué es una fuga bioquímica frente a los grados B y C, y cómo manejarlas paso a paso.",
                    "Cerremos integrando las otras dos complicaciones definitorias: el vaciamiento gástrico retardado y la hemorragia tardía con su temido sangrado centinela.",
                ],
                "cierre": "En cirugía pancreática la mitad de la batalla se gana leyendo la tomografía antes de la incisión, y la otra mitad se gana reconociendo sin demora un sangrado centinela o una colección oculta en el posoperatorio.",
            },
            "tarjetas": [
                card("Ordena los cuatro tumores periampulares de mejor a peor supervivencia esperada a 5 años tras resección R0.", "1. Ampuloma (40–60 %), 2. Adenocarcinoma duodenal (35–50 %), 3. Colangiocarcinoma distal (25–35 %), 4. Adenocarcinoma ductal pancreático (15–25 %)."),
                card("¿Qué dos trampas clínicas limitan la interpretación del CA 19-9 en el cáncer de páncreas?", "5–10 % de los pacientes son antígeno Lewis negativos (falsos negativos) y la colestasis/ictericia obstructiva produce elevaciones falsamente altas."),
                card("Según criterios NCCN, ¿qué hallazgos vasculares definen un adenocarcinoma pancreático limítrofe (borderline resectable)?", "Contacto arterial <=180° con AMS o tronco celíaco, contacto corto reconstruible con AHC, o contacto venoso >180° (o <=180° con irregularidad/trombosis reconstruible)."),
                card("¿Qué hallazgo anatómico define un cáncer de páncreas localmente avanzado según NCCN?", "Contacto >180° con la arteria mesentérica superior o tronco celíaco, contacto directo con la aorta u oclusión venosa VMS/VP no reconstruible."),
                card("¿Qué régimen adyuvante demostró mayor supervivencia en cáncer de páncreas resecado (PRODIGE 24) y qué terapia de mantenimiento aplica si hay mutación BRCA?", "mFOLFIRINOX por 6 meses como adyuvancia (o gemcitabina + capecitabina); en enfermedad metastásica BRCA1/2 sensible a platino, mantenimiento con olaparib (POLO)."),
                card("¿De dónde nace la arteria hepática derecha reemplazada (15–20 % de los pacientes) y qué trayecto peligroso sigue durante un Whipple?", "Se origina en la arteria mesentérica superior y asciende posterior y lateral al colédoco y a la vena porta dentro del ligamento hepatoduodenal."),
                card("¿Cuál es el margen quirúrgico más frecuentemente positivo (R1) tras una pancreatoduodenectomía de Whipple y qué abordaje ayuda a controlarlo?", "El margen retroperitoneal/uncinado adyacente a la arteria mesentérica superior; el abordaje artery-first permite evaluar e incidir ese margen tempranamente."),
                card("¿Qué diferencia el plano anatómico de la técnica RAMPS anterior del RAMPS posterior en la pancreatectomía distal radical?", "Anterior diseca por delante de la fascia renal respetando la suprarrenal izquierda; posterior incluye en bloque la fascia de Gerota y la glándula suprarrenal izquierda."),
                card("¿Cómo define la actualización ISGPS (2016/2017) la fuga bioquímica frente a la fístula pancreática posoperatoria Grado B y C?", "Amilasa en drenaje >=3× el límite sérico normal en día >=3. Bioquímica (ex-A): sin impacto clínico. Grado B: altera manejo (drenaje >3 sem, percutáneo, ATB). Grado C: reoperación, falla orgánica o muerte."),
                card("¿Qué factores intraoperatorios conforman el perfil de máximo riesgo de fístula pancreática (Fistula Risk Score)?", "Parénquima pancreático blando, conducto de Wirsung fino (<=3 mm), patología distinta de adenocarcinoma ductal y pérdida sanguínea intraoperatoria elevada."),
                card("¿Cuáles son los grados de vaciamiento gástrico retardado (DGE, ISGPS 2007) y qué causa secundaria debe descartarse siempre primero?", "Grado A: SNG 4–7 d (o sin sólidos día 7); B: 8–14 d (día 14); C: >14 d (día 21). Siempre realizar TC para descartar colección oculta o fístula pancreática."),
                card("¿Qué fisiopatología suele causar una hemorragia pospancreatectomía tardía (>24 h) y cuál es su manejo inicial en el paciente estable?", "Erosión enzimática de muñones arteriales (AGD o AHC) por fístula pancreática generando pseudoaneurisma; exige angio-TC urgente y stent recubierto o embolización."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En la evaluación de un varón de 68 años con masa de 2.8 cm en la cabeza pancreática sin metástasis a distancia, la TC trifásica reporta contacto de 210° sobre la arteria mesentérica superior (AMS) y permeable la vena mesentérica superior. ¿Cómo se clasifica según NCCN?",
                    [
                        ("Resecable de inicio", False, "No cumple criterios resecables al involucrar ampliamente la AMS."),
                        ("Limítrofe (borderline resectable)", False, "El grupo limítrofe arterial admite contacto <=180° con la AMS."),
                        ("Localmente avanzado (irresecable de inicio, candidato a terapia sistémica)", True, "Exacto: contacto >180° con la AMS define enfermedad localmente avanzada según NCCN."),
                        ("Enfermedad metastásica estadio IV", False, "No presenta metástasis a distancia documentadas."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de las siguientes variaciones vasculares obliga a cuidadosa identificación en la TC preoperatoria antes de disecar el ligamento hepatoduodenal durante un Whipple por riesgo de necrosis hepática y dehiscencia bilioentérica?",
                    [
                        ("Arteria hepática derecha reemplazada originada en la arteria mesentérica superior", True, "Correcto: presente en 15–20 % de los pacientes, asciende posterior/lateral al colédoco y debe preservarse."),
                        ("Arteria gastroepiploica derecha naciendo de la gastroduodenal", False, "Es la anatomía normal habitual y se liga en la antrectomía."),
                        ("Vena gástrica izquierda desembocando en la vena porta", False, "Constituye una variante común en cirugía gástrica pero no es el riesgo arterial crítico del Whipple."),
                        ("Arteria cólica media permeable", False, "Es rama normal de la AMS; debe cuidarse al movilizar el mesocolon pero no irriga el hígado ni el colédoco."),
                    ],
                ),
                preg(
                    3,
                    "Un paciente posoperado de pancreatoduodenectomía cursa su día 4 con drenaje seroso claro sin fiebre, tolera dieta líquida progresiva y la amilasa del drenaje reporta 4.5 veces el límite superior sérico normal. Evoluciona excelente y se retira el drenaje al día 5 sin intervenciones. ¿Cómo se clasifica según ISGPS 2016/2017?",
                    [
                        ("Fístula pancreática Grado C", False, "No presenta falla orgánica ni reoperación ni mortalidad."),
                        ("Fístula pancreática Grado B", False, "No hubo modificación del manejo, ni drenaje >3 semanas ni intervención."),
                        ("Vaciamiento gástrico retardado Grado A", False, "Tolera dieta oral normalmente."),
                        ("Fuga bioquímica (antigua grado A, no se considera fístula clínicamente relevante)", True, "Acertado: la reforma 2016/2017 reclasificó la elevación enzimática sin impacto clínico como fuga bioquímica."),
                    ],
                ),
                preg(
                    4,
                    "En el día 10 pos-Whipple, un hombre de 64 años con drenaje mantenido por fístula pancreática Grado B presenta salida súbita de 100 mL de sangre arterial por la sonda nasogástrica y el drenaje. Está hemodinámicamente estable (PA 118/76 mmHg, FC 94 lpm). ¿Cuál es el mejor paso inmediato?",
                    [
                        ("Observar 24 horas y repetir biometría porque se detuvo espontáneamente", False, "El sangrado centinela precede con frecuencia a una ruptura masiva fatal de pseudoaneurisma."),
                        ("Activar angio-TC urgente y radiología intervencionista para embolización o stent recubierto arterial", True, "Exacto: en PPH tardía estable la terapia endovascular tiene menor mortalidad que la laparotomía urgente."),
                        ("Administrar únicamente vitamina K intramuscular y procinéticos", False, "No resuelve una erosión pseudoaneurismática arterial."),
                        ("Retirar todos los drenajes de inmediato para evitar fricción", False, "Impide controlar la fístula y detectar resangrado activo."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál es el margen quirúrgico que con mayor frecuencia resulta microscópicamente positivo (R1) después de una pancreatoduodenectomía de Whipple por adenocarcinoma ductal de cabeza pancreática?",
                    [
                        ("El margen gástrico proximal", False, "Raramente es positivo en tumores cefálicos."),
                        ("El margen yeyunal distal", False, "Está muy alejado de la infiltración tumoral."),
                        ("El margen retroperitoneal o uncinado adyacente a la arteria mesentérica superior", True, "Correcto: el tejido perineural y linfático alrededor de la AMS concentra la mayoría de los márgenes R1."),
                        ("El margen vesicular del conducto cístico", False, "Solo preocupa en colangiocarcinoma o cáncer de vesícula, no en el uncinado."),
                    ],
                ),
                preg(
                    6,
                    "Un paciente pos-Whipple permanece en el día 11 sin poder tolerar dieta sólida y requiriendo sonda nasogástrica por distensión y vómito bilioso. Antes de etiquetar vaciamiento gástrico retardado (DGE) primario y dar solo procinéticos, ¿qué debes realizar obligatoriamente?",
                    [
                        ("Tomografía computada contrastada abdominal para descartar colección intraabdominal o fístula pancreática oculta", True, "Acertado: la mayoría de los casos de DGE son secundarios a una colección o fuga retrogástrica que requiere drenaje."),
                        ("Reoperar de inmediato para convertir en gastrectomía total", False, "Totalmente innecesario y mórbido sin diagnóstico anatómico."),
                        ("Iniciar dieta hipercalórica sólida forzada para estimular peristalsis", False, "Aumenta el vómito y riesgo de broncoaspiración."),
                        ("Suspender la descompresión nasogástrica sin evaluación de imagen", False, "Puede precipitar aspiración grave en un paciente con estasis gástrica marcada."),
                    ],
                ),
                preg(
                    7,
                    "Un paciente de 62 años con cáncer de páncreas metastásico portador de mutación germinal en BRCA2 logró respuesta parcial tras 5 meses de FOLFIRINOX. ¿Qué terapia de mantenimiento demostró prolongar significativamente la supervivencia libre de progresión (estudio POLO)?",
                    [
                        ("Mantenimiento con imatinib oral", False, "Imatinib es el estándar en GIST, no en adenocarcinoma pancreático."),
                        ("Mantenimiento con erlotinib combinado con talidomida", False, "No es el estándar en pacientes con mutación BRCA."),
                        ("Mantenimiento oral con el inhibidor de PARP olaparib", True, "Exacto: en pacientes con BRCA1/2 germinal que no progresan tras platino, olaparib duplica la supervivencia libre de progresión."),
                        ("Inhibición dual de checkpoint sin biomarcador MSI", False, "La inmunoterapia en PDAC solo muestra alto beneficio en MSI-H/dMMR."),
                    ],
                ),
                preg(
                    8,
                    "Durante una pancreatectomía distal radical RAMPS por adenocarcinoma de cuerpo pancreático que infiltra la fascia de Gerota izquierda, ¿qué diferencia técnica asegura el margen posterior R0 respecto a la técnica anterior?",
                    [
                        ("Se preserva el bazo y se deja la cola adherida a la fascia renal", False, "En adenocarcinoma ductal está contraindicada la preservación esplénica y dejar tumor adherido."),
                        ("Se omite siempre la ligadura de los vasos esplénicos", False, "RAMPS exige control temprano en el origen de arteria y vena esplénicas."),
                        ("Se evita la vacunación contra encapsulados para no retrasar el alta", False, "La esplenectomía exige vacunación obligatoria contra neumococo, meningococo y H. influenzae b."),
                        ("El plano de disección retroperitoneal se extiende por detrás de la fascia renal anterior incluyendo la glándula suprarrenal izquierda (RAMPS posterior)", True, "Correcto: el RAMPS posterior reseca en bloque Gerota y suprarrenal izquierda cuando hay contacto posterior."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Ruta completa del Whipple: neoadyuvancia, arteria variante y sangrado centinela",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 65 años con ictericia indolora, pérdida de 8 kg y masa cefálica pancreática de 3.1 cm. La TC pancreática trifásica reporta contacto de 150° con la arteria mesentérica superior (AMS), vena porta permeable y una arteria hepática derecha reemplazada originada en la AMS. ¿Cuál es la estrategia inicial?",
                        "opciones": [
                            {"t": "Llevarlo directo a Whipple esta semana sin biopsia ni neoadyuvancia", "ok": False, "ir": "n1", "fb": "Error oncológico: con contacto arterial <=180° en la AMS es un tumor limítrofe que se beneficia fuertemente de neoadyuvancia."},
                            {"t": "Obtener biopsia por USE, colocar drenaje biliar si la ictericia impide quimioterapia, iniciar mFOLFIRINOX neoadyuvante y documentar la arteria hepática derecha reemplazada", "ok": True, "ir": "n2", "fb": "Excelente planeación: estadificación NCCN exacta, histología segura y alerta vascular para el quirófano."},
                            {"t": "Declararlo inoperable definitivo y enviarlo a cuidados paliativos", "ok": False, "ir": "n1", "fb": "Es limítrofe, no localmente avanzado ni metastásico; merece intento curativo multimodal."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras 4 meses de neoadyuvancia el tumor se reduce y permanece sin metástasis. Realizas un Whipple preservando cuidadosamente la arteria hepática derecha reemplazada detrás del colédoco y usando abordaje artery-first sobre la AMS. En el día 8 posoperatorio el drenaje sigue con amilasa 6× el límite normal y el paciente tolera dieta blanda con antibióticos por colección peripancreática drenada percutáneamente. ¿Cómo clasificas esta fístula?",
                        "opciones": [
                            {"t": "Fuga bioquímica sin importancia clínica", "ok": False, "ir": "n2", "fb": "Al requerir drenaje percutáneo y antibióticos ya altera el manejo clínico."},
                            {"t": "Fístula pancreática posoperatoria ISGPS Grado B", "ok": True, "ir": "n3", "fb": "Exacto: cambio terapéutico dirigido (drenaje percutáneo + antibióticos) sin falla orgánica persistente ni reoperación."},
                            {"t": "Fístula pancreática posoperatoria ISGPS Grado C", "ok": False, "ir": "n2", "fb": "El Grado C requiere reoperación, falla orgánica severa o muerte atribuible."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día 10 el drenaje evacua de golpe 150 mL de sangre arterial roja brillante; el paciente tiene PA 112/70 mmHg y FC 102 lpm. ¿Qué haces en los siguientes minutos?",
                        "opciones": [
                            {"t": "Reoperar de inmediato a ciegas en medio de tejido friable inflamado", "ok": False, "ir": "n3", "fb": "En un paciente estable con PPH tardía, la laparotomía de entrada tiene mayor mortalidad que la arteriografía terapéutica."},
                            {"t": "Administrar solo analgesia y volver a valorar en 12 horas", "ok": False, "ir": "n3", "fb": "Riesgo fatal: este sangrado centinela anuncia la ruptura inminente de un pseudoaneurisma erosionado por la fístula."},
                            {"t": "Activar angio-TC urgente y sala de radiología intervencionista para stent recubierto o embolización preservando flujo hepático", "ok": True, "ir": "fin", "fb": "Decisión salvadora: identificaste el sangrado centinela y optaste por el rescate endovascular de primera línea."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia. Integraste criterios NCCN, neoadyuvancia, preservación arterial en Whipple, clasificación ISGPS de fístula y rescate endovascular del sangrado centinela.",
                    },
                },
            },
            "guias": [
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Pancreatic Adenocarcinoma", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
                {"nombre": "ESMO — Pancreatic Cancer: Clinical Practice Guideline", "anio": 2023, "url": "https://doi.org/10.1016/j.annonc.2023.08.009"},
                {"nombre": "ISGPS — 2016 Update: Definition and Grading of Postoperative Pancreatic Fistula", "anio": 2017, "url": "https://doi.org/10.1016/j.surg.2016.11.014"},
                {"nombre": "ISGPS — Postpancreatectomy Hemorrhage (PPH) Definition", "anio": 2007, "url": "https://doi.org/10.1016/j.surg.2007.02.001"},
                {"nombre": "ISGPS — Delayed Gastric Emptying (DGE) Definition", "anio": 2007, "url": "https://doi.org/10.1016/j.surg.2007.05.005"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b2-quistes-neuroendocrinos-pancreas",
            "numero": 5,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Neoplasias quísticas y neuroendocrinas pancreáticas",
            "subtitulo": "Diferencial quístico (IPMN, MCN, SCA y Frantz), guías Kyoto 2024, USE (CEA/glucosa/amilasa), tumores neuroendocrinos ENETS 2023 y cirugía preservadora de parénquima",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Diagnóstico diferencial quístico, criterios Kyoto 2024 para IPMN, tumores neuroendocrinos funcionantes y no funcionantes (ENETS 2023) y relación con conducto de Wirsung",
            "preguntaInicial": "En una misma jornada valoras tres hallazgos incidentales: una mujer de 26 años con masa sólido-quística en cola, un hombre de 69 años con quiste de rama secundaria de 3.2 cm y Wirsung de 7 mm, y una mujer de 48 años con insulinoma de 1.4 cm situado a 4 mm del conducto de Wirsung. ¿Cómo distingues el riesgo maligno y qué técnica operatoria exacta corresponde a cada paciente?",
            "resumen": {
                "intro": "El uso masivo de tomografía y resonancia multiplicó los hallazgos incidentales pancreáticos quísticos y neuroendocrinos. El desafío del cirujano R3 es exactamente dual: evitar sobretratar lesiones benignas mediante resecciones mórbidas como el Whipple cuando basta la vigilancia estructurada (Kyoto 2024 o ENETS 2023), sin retrasar jamás la cirugía oportuna en neoplasias con alto potencial maligno ni dañar el conducto de Wirsung al optar por una enucleación.",
                "secciones": [
                    {
                        "titulo": "Diagnóstico diferencial de las neoplasias quísticas pancreáticas",
                        "rotulos": [
                            "Cistoadenoma seroso (SCA)",
                            "Cistoadenoma mucinoso (MCN)",
                            "IPMN rama, principal y mixto",
                            "Tumor de Frantz y pseudoquiste",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b2-svg-quistes-pnet",
                            "Claves morfológicas de las neoplasias quísticas, estratificación Kyoto 2024 para IPMN, análisis por USE y decisiones quirúrgicas en PanNET según ENETS 2023.",
                        ),
                        "puntos": [
                            "El cistoadenoma seroso (SCA) afecta mujeres >60 años ('la abuela'). Es microquístico en panal de abejas con cicatriz central calcificada y sin comunicación ductal; su riesgo maligno es <1 %, por lo que se observa salvo síntomas compresivos o duda tras USE.",
                            "El cistoadenoma mucinoso (MCN) ocurre en mujeres de 40–50 años ('la madre'), >90 % en cuerpo y cola, sin comunicación con el Wirsung, con posible calcificación en cáscara de huevo y estroma tipo ovárico. Se reseca si mide >=4 cm, da síntomas o tiene nódulo mural.",
                            "La neoplasia papilar mucinosa intraductal (IPMN) afecta ambos sexos (60–70 años) y comunica con el árbol ductal. Se divide en rama secundaria (BD-IPMN, riesgo ~10–25 %), conducto principal (MD-IPMN, Wirsung >=10 mm, riesgo >40–60 %) y mixto (alto riesgo similar).",
                            "El tumor pseudopapilar sólido o de Frantz predomina en mujeres de 20–30 años ('la hija'): masa encapsulada sólido-quística con hemorragia en cuerpo o cola; exige resección curativa (supervivencia >95 %, mutación CTNNB1). El pseudoquiste pospancreatitis carece de epitelio.",
                        ],
                    },
                    {
                        "titulo": "Criterios Kyoto 2024 (actualización Fukuoka) y estudio por USE en IPMN",
                        "rotulos": [
                            "Estigmas de alto riesgo (HRS)",
                            "Características preocupantes (WF)",
                            "Análisis de líquido (CEA/glucosa)",
                            "Vigilancia y suspensión a 5 años",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "La colangiorresonancia y el ultrasonido endoscópico evalúan con precisión la comunicación con el conducto de Wirsung, el diámetro ductal y la presencia de nódulos murales.",
                        ),
                        "puntos": [
                            "Las guías internacionales Kyoto 2024 (actualización basada en evidencia sistemática del consenso Fukuoka 2017) definen los estigmas de alto riesgo (HRS), los cuales indican resección quirúrgica directa en pacientes aptos: ictericia obstructiva provocada por quiste cefálico, nódulo mural o componente sólido que realza >=5 mm, dilatación del conducto pancreático principal >=10 mm y —novedad destacada en Kyoto 2024— citología positiva o sospechosa de displasia de alto grado o adenocarcinoma invasivo.",
                            "Las características preocupantes (WF) exigen evaluación más profunda mediante ultrasonido endoscópico (USE): quiste >=3 cm, pared engrosada o con realce, nódulo mural menor de 5 mm, Wirsung de 5 a 9 mm, cambio abrupto del calibre ductal con atrofia parenquimatosa distal, linfadenopatía regional, elevación de CA 19-9, pancreatitis aguda atribuible y dos actualizaciones clave de Kyoto 2024: tasa de crecimiento >=2.5 mm/año y diabetes mellitus de inicio reciente o empeoramiento.",
                            "En el análisis del líquido quístico obtenido por USE-PAAF, el CEA >192 ng/mL respalda origen mucinoso con alta especificidad, mientras la glucosa intraquística <=50 mg/dL supera al CEA en precisión diagnóstica global (>90 %) para distinguir quistes mucinosos (glucosa baja) de serosos (glucosa alta). La amilasa elevada sugiere comunicación ductal o pseudoquiste; además, el perfil molecular secuencial detecta mutaciones KRAS/GNAS/RNF43 en IPMN frente a alteraciones de VHL en cistoadenomas serosos.",
                            "Kyoto 2024 ajusta la vigilancia por tamaño (<2 cm más espaciada, 2–3 cm semestral/anual y >3 cm evaluación estrecha) y permite suspenderla tras 5 años estables en BD-IPMN <2 cm sin signos de alarma en mayores de 75 años o no operables. Los principales o mixtos resecados sí mantienen vigilancia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hombre de 68 años asintomático y funcional tiene un BD-IPMN de 3.3 cm en el cuerpo pancreático con conducto de Wirsung de 6 mm y sin ictericia. El USE muestra nódulo mural realzado de 3 mm y glucosa intraquística de 28 mg/dL con CEA de 410 ng/mL. ¿Qué nivel de riesgo Kyoto 2024 cumple y cuál es la conducta?",
                            "respuesta": "Presenta múltiples características preocupantes (tamaño >=3 cm, Wirsung 5–9 mm, nódulo <5 mm) con líquido claramente mucinoso (glucosa <=50 mg/dL, CEA >192 ng/mL), pero no estigmas de alto riesgo absolutos; debe presentarse en comité HPB para valorar resección frente a vigilancia estrecha según riesgo quirúrgico y citología.",
                        },
                    },
                    {
                        "titulo": "Tumores neuroendocrinos pancreáticos (PanNET): biología, grado y estadificación",
                        "rotulos": [
                            "Grado OMS por Ki-67 y mitosis",
                            "Imagen arterial y 68Ga-DOTATATE",
                            "Síndrome MEN-1 y genética",
                            "Marcadores inmunohistoquímicos",
                        ],
                        "puntos": [
                            "Los tumores neuroendocrinos pancreáticos (PanNET) representan 1 % a 2 % de las neoplasias pancreáticas y tienen mucho mejor pronóstico que el adenocarcinoma ductal. Se confirman mediante inmunohistoquímica positiva para cromogranina A, sinaptofisina e INSM1. La clasificación OMS divide los tumores bien diferenciados en G1 (Ki-67 <3 %), G2 (Ki-67 3–20 %) y G3 (Ki-67 >20 %), distinguiéndolos estrictamente del carcinoma neuroendocrino pobremente diferenciado (NEC), de comportamiento sumamente agresivo.",
                            "En la tomografía o resonancia trifásica, los PanNET suelen manifestarse como masas sólidas bien circunscritas con intenso hiperrealce en fase arterial (a diferencia del adenocarcinoma ductal hipodenso). Para la estadificación completa de los tumores bien diferenciados G1–G2 que expresan receptores de somatostatina (SSTR), el estudio funcional estándar de oro es el PET/TC con 68Ga-DOTATATE, capaz de revelar metástasis ganglionares, hepáticas u óseas ocultas que modifican el plan quirúrgico.",
                            "Hasta 10 % de los PanNET forman parte de síndromes hereditarios, sobresaliendo la neoplasia endocrina múltiple tipo 1 (MEN-1): asociación clásica de hiperparatiroidismo primario, adenoma hipofisario y tumores pancreatoduodenales (frecuentemente múltiples). Sospechar MEN-1 ante pacientes jóvenes, multifocalidad o hipercalcemia cambia radicalmente la táctica: primero debe corregirse el hiperparatiroidismo antes de abordar un gastrinoma y se privilegian resecciones preservadoras razonadas evitando pancreatectomía total profiláctica innecesaria.",
                            "Antes de programar cualquier intervención debe definirse bioquímica y clínicamente si el PanNET es funcionante (con síndrome hormonal activo, ~30–40 % de las series quirúrgicas) o no funcionante (~60–70 %). Aunque los no funcionantes pueden secretar péptidos inactivos como polipéptido pancreático o cromogranina A sin dar síntomas, el tamizaje dirigido (glucemia, insulina, gastrina, potasio) resulta indispensable para no llevar a quirófano una crisis hormonal ni un desequilibrio electrolítico no controlado.",
                        ],
                    },
                    {
                        "titulo": "PanNET funcionantes (ENETS 2023): insulinoma, gastrinoma, glucagonoma y VIPoma",
                        "rotulos": [
                            "Insulinoma y tríada de Whipple",
                            "Gastrinoma y Zollinger-Ellison",
                            "Glucagonoma y síndrome 4D",
                            "VIPoma (Verner-Morrison)",
                        ],
                        "puntos": [
                            "El insulinoma cursa con tríada de Whipple (síntomas neuroglucopénicos o autonómicos, glucemia <55 mg/dL y alivio rápido con glucosa). La prueba de ayuno supervisado de 72 horas confirma insulina >=3 µU/mL, péptido C >=0.6 ng/mL, proinsulina elevada y ausencia de sulfonilureas. Más de 90 % son benignos, solitarios y menores de 2 cm; en quirófano se localizan con ultrasonido intraoperatorio y palpación cuidadosa siendo candidatos ideales a enucleación.",
                            "El gastrinoma (síndrome de Zollinger-Ellison) ocasiona úlceras pépticas múltiples, distales o refractarias acompañadas de diarrea secretora que mejora con IBP. Se confirma con gastrina en ayuno >1,000 pg/mL (o >10 veces el normal) y pH gástrico <=2 (o prueba de secretina si es dudoso). Entre 80 % y 90 % residen en el triángulo de los gastrinomas (unión cístico-colédoco, D2–D3 y cuello pancreático), frecuentemente submucosos duodenales; ~60 % son malignos y exigen resección formal con linfadenectomía.",
                            "El glucagonoma origina el síndrome 4D: dermatitis característica (eritema necrolítico migratorio en pliegues y extremidades), diabetes mellitus, diarrea o trombosis venosa profunda y depresión. Suele localizarse en cuerpo o cola pancreáticos como lesión grande y frecuentemente maligna o metastásica al diagnóstico; exige optimización nutricional, anticoagulación profiláctica por alto riesgo tromboembólico y pancreatectomía distal con linfadenectomía cuando resulta resecable.",
                            "El VIPoma (síndrome de Verner-Morrison o WDHA) se caracteriza por diarrea acuosa secretora masiva persistente en ayuno, hipokalemia grave y aclorhidria. Antes de intervenir resulta indispensable corregir deshidratación, acidosis metabólica y déficit profundo de potasio junto con análogos de somatostatina (octreótido) para frenar la secreción intestinal. De acuerdo con ENETS 2023, en todos los PanNET funcionantes localizados la cirugía persigue erradicar el tumor y controlar definitivamente el síndrome hormonal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hombre de 41 años presenta úlceras recurrentes en la tercera porción duodenal y diarrea crónica que mejora con omeprazol. Suspende el IBP y reporta gastrina en ayuno de 1,350 pg/mL con pH gástrico de 1.5; la TC no logra visualizar masa clara en el páncreas. ¿Dónde debes buscar primero el tumor y qué estudio funcional pides?",
                            "respuesta": "Se trata de un síndrome de Zollinger-Ellison (gastrinoma). Debe buscarse en el triángulo de los gastrinomas (con énfasis en la submucosa de D2–D3 mediante USE y palpación intraoperatoria) y solicitar PET/TC con 68Ga-DOTATATE para estadificar.",
                        },
                    },
                    {
                        "titulo": "PanNET no funcionantes: vigilancia activa frente a resección oncológica",
                        "rotulos": [
                            "Criterio ENETS <=2 cm vs. >2 cm",
                            "Criterios de alto riesgo en <2 cm",
                            "Resección formal y ganglios",
                            "Terapia en enfermedad avanzada",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "La valoración preoperatoria individualizada equilibra el riesgo de malignidad y crecimiento frente a la morbilidad pancreática en lesiones neuroendocrinas incidentales pequeñas.",
                        ),
                        "puntos": [
                            "La mayoría de los PanNET descubiertos incidentalmente hoy son no funcionantes pequeños. Según las guías ENETS 2023, los tumores mayores de 2 cm exigen resección oncológica formal con linfadenectomía regional (pancreatoduodenectomía de Whipple en cabeza o pancreatectomía distal/RAMPS en cuerpo y cola), debido al claro incremento en la tasa de metástasis ganglionares, hepáticas y recurrencia tardía a partir de dicho umbral.",
                            "En cambio, los PanNET no funcionantes incidentales <=2 cm (particularmente menores de 1.5 cm), bien diferenciados (G1 o G2 bajo confirmado por USE-biopsia), asintomáticos y sin dilatación del conducto de Wirsung ni de la vía biliar pueden manejarse con seguridad mediante vigilancia activa (imagen de alta resolución cada 6 a 12 meses), evitando diabetes, insuficiencia exocrina y mortalidad posoperatoria de una resección pancreática mayor.",
                            "Sin embargo, la vigilancia activa se abandona a favor de cirugía cuando aparece cualquier señal de alarma en un tumor <=2 cm: crecimiento sostenido, dilatación del conducto de Wirsung o de la vía biliar, sospecha de ganglios positivos, captación intensa con FDG en PET, grado Ki-67 más alto o preferencia informada del paciente joven sano que rechaza vigilancia de por vida.",
                            "En PanNET avanzados irresecables o metastásicos, los análogos de somatostatina (octreótido LAR o lanreótido) frenan la progresión en tumores bien diferenciados SSTR positivos. Otras armas sistémicas secuenciales comprenden terapia dirigida (everolimus o sunitinib), radiofármacos con péptidos marcados (PRRT con 177Lu-DOTATATE) y quimioterapia con capecitabina más temozolomida (CAPTEM), manteniendo incluso citorreducción hepática selectiva cuando es posible.",
                        ],
                    },
                    {
                        "titulo": "Resecciones con preservación de parénquima: enucleación y pancreatectomía central",
                        "rotulos": [
                            "Regla de >=2–3 mm al Wirsung",
                            "Ultrasonido intraoperatorio",
                            "Pancreatectomía central",
                            "Balance fístula vs. diabetes",
                        ],
                        "puntos": [
                            "Cuando una lesión pancreática es benigna o de muy bajo grado maligno —como un insulinoma solitario o un pequeño tumor quístico sintomático—, la cirugía preservadora de parénquima evita insuficiencia exocrina y diabetes mellitus posoperatoria. El criterio anatómico determinante es la distancia exacta respecto al conducto pancreático principal.",
                            "La enucleación solo es segura en ausencia de sospecha maligna o ganglionar y cuando el borde tumoral se ubica a una distancia >=2 a 3 mm del conducto de Wirsung. Verificar esta separación con ultrasonido intraoperatorio (USIO) resulta obligatorio: si la lesión contacta o desplaza el ducto principal, enuclear dispara fístulas pancreáticas grado B/C muy difíciles de controlar y exige cambiar a una resección segmentaria o distal.",
                            "La pancreatectomía central (istmectomía) resulta idónea para lesiones benignas o de bajo grado ubicadas en el cuello o cuerpo proximal del páncreas (por ejemplo, tumor de Frantz pequeño o MCN), preservando tanto la cabeza como la cola y conservando >90 % de la función endocrina y exocrina. Su desventaja técnica conocida es una mayor incidencia de fístula pancreática posoperatoria por crear simultáneamente un muñón cefálico cerrado y una pancreatoyeyunoanastomosis distal.",
                            "Las lesiones >2 cm no funcionantes, los gastrinomas por su alto potencial ganglionar, los IPMN con estigmas malignos o cualquier sospecha de invasión local no deben enuclearse ni someterse a pancreatectomía central: requieren invariablemente resección oncológica formal (Whipple o pancreatectomía distal con esplenectomía) garantizando márgenes R0 y linfadenectomía adecuada. La selección exacta equilibra preservación funcional frente a radicalidad curativa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la exploración de un insulinoma único de 1.5 cm en el cuerpo pancreático confirmas por ultrasonido intraoperatorio que el borde posterior se encuentra a 1 mm del conducto de Wirsung. ¿Puedes enuclearlo con seguridad o qué conducta tomas?",
                            "respuesta": "No debes enuclearlo: la distancia es <2–3 mm y existe altísimo riesgo de lesionar el Wirsung produciendo fístula pancreática grave. Debes optar por una pancreatectomía central (si quieres preservar parénquima en paciente joven) o una pancreatectomía distal preservadora de bazo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: quistes pancreáticos (Kyoto 2024) y PanNET (ENETS 2023)",
                    "columnas": ["Entidad", "Pista diagnóstica / umbral clave", "Riesgo maligno", "Conducta quirúrgica estándar"],
                    "filas": [
                        ["Cistoadenoma seroso (SCA)", "Mujer >60, panal + cicatriz central, glucosa alta", "Casi nulo (<1 %)", "Observación (resecar solo si síntomas/duda)"],
                        ["MCN / Tumor de Frantz", "MCN: 40–50 a sin ducto | Frantz: 20–30 a sólido-quíst.", "Moderado / bajo", "MCN >=4 cm o síntoma: resecar | Frantz: resecar siempre"],
                        ["IPMN (Kyoto 2024)", "HRS: ictericia, nódulo >=5 mm, Wirsung >=10 mm, cito+", "Alto si HRS / MD", "Resección formal si HRS; USE si WF (crec. >=2.5 mm/a)"],
                        ["PanNET func. / no func.", "Func.: Whipple, ZES | No func.: >2 cm vs. <=2 cm G1", "Variable (Ki-67)", "Enucleación >=2–3 mm Wirsung (insulinoma); >2 cm formal"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar enuclear un insulinoma o PanNET situado a <2–3 mm del conducto de Wirsung sin ultrasonido intraoperatorio, ocasionando lesión ductal y fístula pancreática grave.",
                    "Tratar con enucleación aislada un PanNET no funcionante >2 cm o un gastrinoma, omitiendo la linfadenectomía oncológica indispensable.",
                    "Dejar en observación un IPMN de conducto principal (Wirsung >=10 mm), un nódulo mural >=5 mm o un tumor pseudopapilar sólido de Frantz en paciente quirúrgicamente apto.",
                    "Confundir un pseudoquiste pancreático o un cistoadenoma seroso (glucosa alta, CEA bajo) con un quiste mucinoso e indicar un Whipple innecesario.",
                    "Operar un VIPoma deshidratado e hipokalémico sin reanimación hidroelectrolítica agresiva previa ni bloqueo secretor con octreótido.",
                ],
                "perlas": [
                    "La regla demográfica orienta rápido: seroso ('abuela', benigno), mucinoso ('madre', sin ducto, estroma ovárico), IPMN ('abuelo', comunica con ducto) y Frantz ('hija', resecar).",
                    "En el líquido quístico por USE, la glucosa <=50 mg/dL supera al CEA >192 ng/mL para distinguir quistes mucinosos de serosos.",
                    "Kyoto 2024 añade citología maligna como estigma de alto riesgo y define como características preocupantes crecimiento >=2.5 mm/año y diabetes de inicio reciente.",
                    "En el gastrinoma (Zollinger-Ellison), 80–90 % habitan el triángulo de los gastrinomas y con frecuencia son pequeños en la submucosa duodenal (D2–D3).",
                    "Según ENETS 2023, los PanNET no funcionantes >2 cm exigen resección oncológica formal con linfadenectomía; los <=2 cm G1 asintomáticos admiten vigilancia activa.",
                    "La enucleación pancreática exige distancia >=2–3 mm al conducto de Wirsung verificada con ultrasonido intraoperatorio y ausencia de sospecha maligna.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el segundo bloque de Cirugía General R3 con dos mundos fascinantes de los incidentalomas pancreáticos: las neoplasias quísticas guiadas por el consenso de Kioto dos mil veinticuatro y los tumores neuroendocrinos pancreáticos bajo la mirada de las guías europeas dos mil veintitrés.",
                "puentes": [
                    "Iniciemos con el diagnóstico diferencial quístico básico recordando quiénes son el seroso, el mucinoso, el papilar intraductal y el tumor sólido pseudopapilar de Frantz.",
                    "Pasemos ahora a los criterios de Kioto dos mil veinticuatro para distinguir estigmas de alto riesgo frente a características preocupantes y aprovechar el análisis de líquido por ultrasonido endoscópico.",
                    "Entremos al universo neuroendocrino: grado tumoral según índice proliferativo, hiperrealce arterial y el papel decisivo del estudio PET con galio sesenta y ocho DOTATATE.",
                    "Revisemos los cuatro síndromes funcionantes clásicos —insulinoma, gastrinoma, glucagonoma y VIPoma— junto con sus claves de preparación antes del quirófano.",
                    "Analicemos la frontera actual en tumores no funcionantes: por qué operamos con linfadenectomía los mayores de dos centímetros y vigilamos con seguridad los pequeños grado uno.",
                    "Terminaremos definiendo cuándo preservar parénquima con enucleación o pancreatectomía central respetando siempre la distancia mínima al conducto de Wirsung.",
                ],
                "cierre": "Con este tema completas todo el bloque hepatopancreatobiliar avanzado: sabes cuándo vigilar sin miedo, cuándo preservar parénquima y cuándo ejecutar una resección oncológica mayor impecable. ¡Excelente trabajo, R3!",
            },
            "tarjetas": [
                card("¿Qué tres rasgos patognomónicos diferencian un cistoadenoma seroso (SCA) de un cistoadenoma mucinoso (MCN)?", "SCA: mujeres >60 años, microquístico en 'panal' con cicatriz central y glucosa alta. MCN: mujeres 40–50 años, cuerpo/cola sin comunicación ductal y estroma ovárico."),
                card("¿Qué define el perfil clásico y el tratamiento del tumor pseudopapilar sólido (Frantz)?", "Mujeres jóvenes (20–30 años), masa grande encapsulada sólido-quística con hemorragia/necrosis en cuerpo o cola; siempre requiere resección quirúrgica curativa (supervivencia >95 %)."),
                card("En las guías Kyoto 2024 para IPMN, ¿qué cuatro estigmas de alto riesgo (HRS) indican resección en pacientes aptos?", "Ictericia obstructiva por el quiste cefálico, nódulo mural realzado >=5 mm, conducto pancreático principal >=10 mm y citología positiva/sospechosa de malignidad."),
                card("¿Qué dos novedades clave incorporó Kyoto 2024 entre las características preocupantes (WF) del IPMN?", "Tasa de crecimiento ajustada a >=2.5 mm/año (antes 5 mm/2 años) y presencia de diabetes mellitus de inicio reciente o empeoramiento."),
                card("¿Qué valores de glucosa, CEA y amilasa en el líquido quístico por USE-PAAF definen mejor un quiste mucinoso frente a uno seroso o pseudoquiste?", "Mucinoso: glucosa <=50 mg/dL y CEA >192 ng/mL. Seroso: glucosa alta y CEA bajo (<5 ng/mL). Pseudoquiste: amilasa muy alta y CEA bajo."),
                card("¿Cuál es la ventaja del estudio PET/TC con 68Ga-DOTATATE en tumores neuroendocrinos pancreáticos bien diferenciados (G1–G2)?", "Aprovecha la alta expresión de receptores de somatostatina (SSTR) para detectar metástasis ganglionares, hepáticas y óseas ocultas mejorando la estadificación."),
                card("¿Qué criterios bioquímicos durante la prueba de ayuno de 72 horas confirman un insulinoma?", "Glucemia <55 mg/dL con síntomas (tríada de Whipple), insulina >=3 µU/mL, péptido C >=0.6 ng/mL, proinsulina elevada y cribado negativo de sulfonilureas."),
                card("¿Qué tres límites anatómicos forman el triángulo de los gastrinomas y qué % aproximado resultan malignos?", "Unión cístico-colédoco, porciones D2–D3 del duodeno y unión cuello-cabeza pancreática; alrededor de 60 % son malignos y exigen resección oncológica con linfadenectomía."),
                card("¿En qué consiste el síndrome 4D del glucagonoma y el síndrome WDHA del VIPoma?", "Glucagonoma: dermatitis (eritema necrolítico migratorio), diabetes, diarrea/trombosis y depresión. VIPoma: diarrea acuosa secretora, hipokalemia grave y aclorhidria."),
                card("Según las guías ENETS 2023, ¿cuál es el umbral de tamaño que separa vigilancia activa de resección oncológica en PanNET no funcionantes?", "Tumores <=2 cm incidentales, G1 y asintomáticos admiten vigilancia activa (cada 6–12 meses); tumores >2 cm exigen resección formal con linfadenectomía regional."),
                card("¿Cuál es la distancia mínima al conducto de Wirsung que autoriza una enucleación pancreática segura y cómo se verifica en quirófano?", "Al menos 2 a 3 mm de separación al conducto de Wirsung, verificada obligatoriamente mediante ultrasonido intraoperatorio (USIO) y en ausencia de sospecha maligna."),
                card("¿Qué ventaja metabólica y qué riesgo específico ofrece la pancreatectomía central frente a la distal o al Whipple?", "Preserva parénquima cefálico y caudal reduciendo diabetes e insuficiencia exocrina, pero conlleva mayor tasa de fístula pancreática por generar dos superficies pancreáticas."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 67 años presenta en una resonancia incidental un quiste pancreático de 3.8 cm en el proceso uncinado con aspecto microquístico en 'panal de abejas', cicatriz central calcificada y sin comunicación con el conducto de Wirsung. ¿Cuál es el diagnóstico y conducta?",
                    [
                        ("Cistoadenoma mucinoso; programar pancreatectomía distal", False, "El MCN predomina en mujeres de 40–50 años en cuerpo/cola y es macroquístico."),
                        ("Cistoadenoma seroso; observación salvo síntomas compresivos o duda diagnóstica", True, "Exacto: el SCA ('abuela') presenta aspecto microquístico con cicatriz central y riesgo maligno casi nulo."),
                        ("IPMN de conducto principal; Whipple urgente", False, "No existe comunicación ductal ni dilatación del Wirsung."),
                        ("Tumor pseudopapilar sólido (Frantz); resección curativa", False, "El Frantz ocurre en mujeres jóvenes (20–30 años) con componente sólido-quístico."),
                    ],
                ),
                preg(
                    2,
                    "Un varón de 71 años asintomático es evaluado por un quiste pancreático comunicado con el ducto en la cabeza del páncreas. Según las guías Kyoto 2024, ¿cuál de los siguientes hallazgos se considera un estigma de alto riesgo (HRS) que indica resección directa en un paciente apto?",
                    [
                        ("Tamaño del quiste de 2.4 cm estable en dos años", False, "Ni siquiera alcanza el umbral de característica preocupante (>=3 cm)."),
                        ("Dilatación del conducto pancreático principal de 6 mm sin nódulos", False, "Un Wirsung de 5 a 9 mm es característica preocupante (WF), no estigma de alto riesgo."),
                        ("Diabetes mellitus de inicio reciente en el último año", False, "Kyoto 2024 incorporó la diabetes reciente como característica preocupante (WF)."),
                        ("Nódulo mural que realza de 7 mm (o conducto principal >=10 mm / ictericia / citología maligna)", True, "Acertado: esos cuatro criterios constituyen los estigmas de alto riesgo absolutos en Kyoto 2024."),
                    ],
                ),
                preg(
                    3,
                    "En el análisis del líquido obtenido por punción guiada por USE de un quiste pancreático indeterminado de 3.2 cm, ¿qué marcador bioquímico posee mayor precisión global para diferenciar un quiste mucinoso (MCN/IPMN) de un cistoadenoma seroso?",
                    [
                        ("Amilasa sérica total basal", False, "La amilasa sérica no distingue el epitelio mucinoso del seroso."),
                        ("Glucosa intraquística <=50 mg/dL (alta precisión >90 %, complementada con CEA >192 ng/mL)", True, "Correcto: los quistes mucinosos consumen glucosa mostrando niveles <=50 mg/dL con precisión superior al CEA aislado."),
                        ("Lipasa elevada en orina de 24 horas", False, "Carece de utilidad en la caracterización de lesiones quísticas pancreáticas."),
                        ("CA 125 en líquido quístico mayor de 10 U/mL", False, "No es el estándar discriminador mucinoso vs. seroso en guías Kyoto."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 25 años consulta por plenitud posprandial; la TC muestra una masa encapsulada de 7.5 cm bien circunscrita en la cola pancreática con áreas sólidas y quísticas con degeneración hemorrágica. ¿Cuál es el diagnóstico más probable y su manejo?",
                    [
                        ("Pseudoquiste pancreático; drenaje endoscópico con prótesis", False, "Sin antecedente de pancreatitis ni aspecto homogéneo líquido."),
                        ("Cistoadenoma seroso microquístico; vigilancia anual", False, "Es típico de mujeres >60 años con patrón en panal de abejas."),
                        ("Tumor pseudopapilar sólido (Frantz); resección quirúrgica curativa con excelente supervivencia (>95 %)", True, "Exacto: lesión clásica de mujeres jóvenes ('hija') que requiere siempre resección completa."),
                        ("Pancreatoblastoma metastásico irresecable; quimioterapia exclusiva", False, "Se trata de un tumor de Frantz localizado altamente curable por resección."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de los siguientes síndromes clínicos orienta específicamente al diagnóstico de un VIPoma pancreático?",
                    [
                        ("Diarrea acuosa secretora masiva persistente en ayuno, hipokalemia grave y aclorhidria (WDHA)", True, "Acertado: la tríada clásica de Verner-Morrison exige reanimación, reposición de potasio y octreótido antes de operar."),
                        ("Eritema necrolítico migratorio, trombosis venosa y depresión", False, "Corresponde al síndrome 4D característico del glucagonoma."),
                        ("Hipoglucemia en ayuno aliviada inmediatamente tras glucosa oral", False, "Es la tríada de Whipple típica del insulinoma."),
                        ("Úlceras múltiples refractarias en D2–D3 con pH gástrico <=2", False, "Define el síndrome de Zollinger-Ellison por gastrinoma."),
                    ],
                ),
                preg(
                    6,
                    "Un paciente de 61 años sin síntomas hormonales presenta incidentalmente un tumor sólido hipervascular arterial de 1.3 cm en el cuerpo pancreático; la biopsia por USE confirma PanNET bien diferenciado grado 1 (Ki-67 de 1.5 %) sin dilatación del Wirsung ni ganglios. ¿Qué estrategia respalda ENETS 2023?",
                    [
                        ("Pancreatectomía total preventiva inmediata", False, "Desproporcionada con altísima morbilidad metabólica."),
                        ("Vigilancia activa con estudios de imagen periódicos cada 6–12 meses", True, "Correcto: los PanNET no funcionantes incidentales <=2 cm G1 asintomáticos pueden vigilarse con alta seguridad."),
                        ("Radioterapia ablativa externa radical de entrada", False, "No es el manejo estándar en PanNET G1 incidental <=2 cm."),
                        ("Quimioterapia citotóxica sistémica con gemcitabina", False, "No indicada en tumores localizados pequeños de muy bajo grado."),
                    ],
                ),
                preg(
                    7,
                    "En una mujer de 46 años con insulinoma único de 1.2 cm en la cabeza pancreática, ¿qué condición intraoperatoria resulta indispensable para efectuar una enucleación segura en lugar de un Whipple?",
                    [
                        ("Que el tumor se localice a <0.5 mm tocando directamente el Wirsung", False, "Esa cercanía dispara lesiones ductales y fístula pancreática refractaria."),
                        ("Realizar obligatoriamente linfadenectomía celíaca extendida y esplenectomía", False, "Más de 90 % de los insulinomas esporádicos <2 cm son benignos sin requerir esplenectomía."),
                        ("Confirmar por ultrasonido intraoperatorio una distancia >=2–3 mm respecto al conducto pancreático de Wirsung", True, "Exacto: el margen de seguridad al Wirsung verificado por USIO evita lesión ductal mayor."),
                        ("Confirmar secreción elevada de gastrina mayor de 1,000 pg/mL", False, "Eso diagnosticaría un gastrinoma, contraindicando una enucleación aislada."),
                    ],
                ),
                preg(
                    8,
                    "Un hombre de 54 años presenta un gastrinoma localizado de 1.8 cm en la pared duodenal con sospecha de un ganglio peripancreático en el estudio 68Ga-DOTATATE. ¿Cuál es la conducta quirúrgica más adecuada frente a un insulinoma esporádico del mismo tamaño?",
                    [
                        ("Tratarlo con enucleación superficial simple sin tocar ganglios", False, "A diferencia del insulinoma, ~60 % de los gastrinomas son malignos y metastatizan a ganglios."),
                        ("Resección con intención curativa incluyendo linfadenectomía regional del triángulo de los gastrinomas (o Whipple si compromiso cefálico extenso)", True, "Acertado: la alta tasa de malignidad del gastrinoma obliga a estadificación y limpieza ganglionar."),
                        ("Únicamente vigilancia endoscópica sin cirugía ni IBP", False, "Riesgo severo de perforación ulcerosa y progresión metastásica hepática."),
                        ("Realizar exclusivamente adrenalectomía bilateral profiláctica", False, "No tiene ningún papel en el síndrome de Zollinger-Ellison."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Consultorio HPB: IPMN bajo Kyoto 2024 y decisión fina con el Wirsung",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 68 años con un quiste de rama secundaria de 3.4 cm comunicado con el ducto en la cabeza pancreática, diabetes mellitus de inicio reciente hace 8 meses y crecimiento de 3 mm en el último año. El conducto principal mide 6 mm y no hay ictericia. Según Kyoto 2024, ¿qué paso sigue?",
                        "opciones": [
                            {"t": "Dar alta definitiva sin seguimiento porque no tiene ictericia", "ok": False, "ir": "n1", "fb": "Error: acumula múltiples características preocupantes (tamaño >=3 cm, Wirsung 5–9 mm, crecimiento >=2.5 mm/año y DM reciente)."},
                            {"t": "Solicitar ultrasonido endoscópico (USE) con análisis de líquido (glucosa, CEA, amilasa) y citología para descartar nódulo mural o displasia de alto grado", "ok": True, "ir": "n2", "fb": "Decisión exacta conforme a Kyoto 2024: las características preocupantes exigen caracterización avanzada con USE."},
                            {"t": "Indicar radiación pancreática paliativa inmediata", "ok": False, "ir": "n1", "fb": "La radioterapia no tiene papel en la evaluación de un IPMN sospechoso."},
                        ],
                    },
                    "n2": {
                        "texto": "El USE muestra un nódulo mural realzado de 6 mm en la pared del quiste, glucosa de 24 mg/dL, CEA de 520 ng/mL y citología sospechosa de displasia de alto grado. El paciente es ECOG 0 y apto quirúrgicamente. ¿Qué decides?",
                        "opciones": [
                            {"t": "Mantener en vigilancia bianual porque aún no tiene ictericia", "ok": False, "ir": "n2", "fb": "Presenta dos estigmas de alto riesgo (nódulo >=5 mm y citología sospechosa/positiva)."},
                            {"t": "Proponer pancreatoduodenectomía de Whipple oncológica formal en centro HPB", "ok": True, "ir": "n3", "fb": "Correcto: los estigmas de alto riesgo en paciente apto indican resección formal para prevenir carcinoma invasivo."},
                            {"t": "Intentar enucleación mínima raspando el interior del quiste", "ok": False, "ir": "n2", "fb": "Altísimo riesgo de margen positivo, siembra de mucina y carcinoma residual."},
                        ],
                    },
                    "n3": {
                        "texto": "Tu siguiente paciente es una mujer de 42 años con tríada de Whipple y prueba de ayuno positiva para insulinoma único de 1.4 cm en el cuello pancreático. En el ultrasonido intraoperatorio observas que está separado apenas 1 mm del conducto de Wirsung. ¿Qué procedimiento eliges?",
                        "opciones": [
                            {"t": "Pancreatectomía central preservando cabeza y cola (o distal según anatomía) evitando lesionar el Wirsung por enucleación", "ok": True, "ir": "fin", "fb": "Maestría R3: respetaste la regla de >=2–3 mm al Wirsung evitando una fístula pancreática catastrófica y preservaste función pancreática."},
                            {"t": "Enucleación rápida sobre el conducto de Wirsung aunque se toque la pared ductal", "ok": False, "ir": "n3", "fb": "Causa lesión ductal directa y fístula pancreática persistente muy mórbida."},
                            {"t": "Suspender la cirugía y dejar vigilancia anual con glucosa oral", "ok": False, "ir": "n3", "fb": "Todo insulinoma sintomático localizado tiene indicación de resección curativa."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 2 de Cirugía General R3 completado con excelencia. Dominaste la estrategia integral hepatopancreatobiliar avanzada desde la anatomía hepática hasta Kyoto 2024 y ENETS 2023.",
                    },
                },
            },
            "guias": [
                {"nombre": "IAP — International Evidence-Based Kyoto Guidelines for IPMN", "anio": 2024, "url": "https://doi.org/10.1016/j.pan.2023.12.009"},
                {"nombre": "ENETS — 2023 Guidance Paper for Functioning Pancreatic Neuroendocrine Tumour Syndromes", "anio": 2023, "url": "https://doi.org/10.1111/jne.13318"},
                {"nombre": "ENETS — 2023 Guidance Paper for Nonfunctioning Pancreatic Neuroendocrine Tumours", "anio": 2023, "url": "https://doi.org/10.1111/jne.13343"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Neuroendocrine and Adrenal Tumors", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(2, build_lessons(), anio="R3")
