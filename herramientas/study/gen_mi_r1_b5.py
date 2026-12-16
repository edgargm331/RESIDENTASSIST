"""Generador de Medicina Interna R1 Bloque 5: Gastroenterología y Hepatología (Nivel R1).
Produce apps/study/galeria/mi-r1-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r1-b5-svg-hemorragia",
        "Hemorragia digestiva alta y baja: abordaje inicial en urgencias",
        "Treitz · Transfusión restrictiva · Glasgow-Blatchford / Oakland · No variceal vs variceal",
        [
            (
                "REANIMACIÓN",
                "Estabilización y umbral transfusional restrictivo",
                "Dos vías 16–18G, cristaloides, vía aérea en hematemesis masiva. Transfundir si Hb <7 g/dL (meta 7–9); <8 g/dL en cardiopatía isquémica.",
            ),
            (
                "ESTRATIFICACIÓN",
                "Glasgow-Blatchford (HDA) y puntaje de Oakland (HDB)",
                "GBS 0–1 permite manejo ambulatorio seguro sin endoscopía urgente. En HDB, Oakland <=8 identifica bajo riesgo para estudio ambulatorio.",
            ),
            (
                "HDA PRE-EDA",
                "No variceal (IBP + eritromicina) vs variceal (<12 h)",
                "No variceal: IBP IV + eritromicina 250 mg IV y EDA <24 h (Forrest Ia-IIa: terapia dual). Variceal: octreótido/terlipresina + ceftriaxona 1 g/24 h + EDA <12 h.",
            ),
            (
                "HDB / CAUSAS",
                "Diverticulosis, angiodisplasias, isquemia y cáncer",
                "Descartar origen alto en hematoquecia inestable. Colonoscopía tras preparación colónica; angio-TC y embolización si sangrado activo inestable.",
            ),
        ],
        nota="La reanimación precede a la endoscopía: evitar sobretransfusión en cirrosis y nunca retrasar vasoactivo ni antibiótico si se sospecha várice.",
    )
    write_clinical_svg(
        "mi-r1-b5-svg-peptica-diarrea",
        "Enfermedad ácido-péptica, ERGE, C. difficile y diarrea",
        "H. pylori (cuádruple con bismuto) · Alarmas ERGE · Algoritmo 2 pasos ICD · Diarrea crónica",
        [
            (
                "H. PYLORI",
                "Diagnóstico sin IBP y terapia cuádruple 14 días",
                "Aliento 13C o antígeno fecal sin IBP 2 sem ni antibióticos/bismuto 4 sem. En México (>15 % resistencia a claritromicina): IBP + bismuto + tetraciclina + metronidazol 14 d.",
            ),
            (
                "ERGE / BARRETT",
                "Prueba con IBP, signos de alarma y uso racional",
                "Endoscopía temprana si disfagia, pérdida de peso, anemia, sangrado o inicio >60 años. Vigilar Barrett; desprescribir IBP si ERGE leve sin indicación crónica.",
            ),
            (
                "C. DIFFICILE",
                "Algoritmo 2 pasos y vancomicina/fidaxomicina 1.ª línea",
                "Probar solo heces diarreicas (GDH/PCR + toxina EIA). Primera línea: vancomicina 125 mg VO c/6 h o fidaxomicina 10 d; fulminante: vanco 500 VO + metronidazol IV.",
            ),
            (
                "DIARREA CRÓNICA",
                "Osmótica, secretora, inflamatoria y esteatorrea",
                "Osmótica cede en ayuno (brecha >100); secretora persiste (brecha <50); inflamatoria eleva calprotectina; esteatorrea orienta a celíaca o insuficiencia pancreática.",
            ),
        ],
        nota="Lavado con agua y jabón en C. difficile (el alcohol no elimina esporas) y siempre confirmar erradicación de H. pylori >=4 semanas post-tratamiento.",
    )
    write_clinical_svg(
        "mi-r1-b5-svg-pancreatitis",
        "Pancreatitis aguda: Atlanta, WATERFALL y manejo basado en evidencia",
        "Criterios 2 de 3 · Reanimación moderada · Nutrición enteral temprana · CPRE selectiva",
        [
            (
                "DIAGNÓSTICO",
                "Criterios de Atlanta revisados (2 de 3) y etiología",
                "Dolor epigástrico en cinturón + lipasa/amilasa >=3× LSN + imagen. Causas en México: biliar #1 (USG al ingreso), alcohol #2, TG >1,000 mg/dL, fármacos.",
            ),
            (
                "GRAVEDAD",
                "Atlanta (falla orgánica >48 h) y escala BISAP",
                "Leve: sin falla ni complicaciones; moderada: falla <48 h o complicación local; grave: falla orgánica persistente >48 h. BISAP >=3 predice mortalidad.",
            ),
            (
                "FLUIDOS / DOLOR",
                "WATERFALL: Ringer lactato moderado y opioides seguros",
                "RL 1.5 mL/kg/h (bolo 10 mL/kg solo si hipovolemia): evita sobrecarga pulmonar de la pauta agresiva. Analgesia escalonada con opioides seguros.",
            ),
            (
                "NUTRICIÓN / CPRE",
                "Enteral <24–48 h, sin antibióticos profilácticos",
                "Iniciar VO en cuanto tolere. NO antibióticos en necrosis estéril. CPRE <24 h SOLO si colangitis/obstrucción. Colecistectomía en misma hospitalización si biliar leve.",
            ),
        ],
        nota="No pedir TC urgente en las primeras 24–48 h si ya cumple criterios clínicos y bioquímicos; la necrosis tarda 72 h en delimitarse.",
    )
    write_clinical_svg(
        "mi-r1-b5-svg-cirrosis",
        "Cirrosis hepática y sus descompensaciones agudas",
        "Child-Pugh / MELD 3.0 · GASA y paracentesis · PBE + albúmina · West Haven y várices",
        [
            (
                "ASCITIS / GASA",
                "Paracentesis diagnóstica obligatoria al ingreso",
                "Realizar en todo cirrótico hospitalizado sin transfundir plasma por INR. GASA >=1.1 g/dL = hipertensión portal. Dieta <2 g Na/d + espironolactona/furosemida 100:40 mg.",
            ),
            (
                "PBE / ALBÚMINA",
                "PMN >=250/mm³: cefotaxima/ceftriaxona + albúmina",
                "Iniciar antibiótico empírico sin esperar cultivo. Albúmina IV 1.5 g/kg día 1 y 1 g/kg día 3 previene SHR y mortalidad. En LVP >5 L: albúmina 6–8 g por litro.",
            ),
            (
                "ENCEFALOPATÍA",
                "West Haven, precipitantes, lactulosa y rifaximina",
                "Buscar PBE, sangrado, estreñimiento, hipokalemia y sedantes. Lactulosa titulando 2–3 evacuaciones blandas/d + rifaximina 550 mg c/12 h. No restringir proteínas.",
            ),
            (
                "VÁRICES / MELD",
                "Profilaxis con carvedilol/propranolol y ligadura",
                "Primaria: BBNS (carvedilol preferido) o EVL. Secundaria: BBNS + EVL seriada. Estadificar con Child-Pugh y MELD-Na / MELD 3.0 (>=15 evaluar trasplante).",
            ),
        ],
        nota="Un paciente cirrótico hospitalizado con ascitis nunca se queda sin paracentesis diagnóstica: la PBE puede cursar sin fiebre ni dolor abdominal.",
    )
    write_clinical_svg(
        "mi-r1-b5-svg-ictericia",
        "Abordaje de ictericia y elevación de transaminasas",
        "Bilirrubina indirecta vs directa · Factor R · Transaminasas >1,000 · Serología viral y DILI",
        [
            (
                "BILIRRUBINA",
                "Indirecta (hemólisis/Gilbert) vs directa (hepática/biliar)",
                "Indirecta sin coluria: evaluar hemólisis (reticulocitos, DHL, haptoglobina) o Gilbert. Directa con coluria: diferenciar daño hepatocelular vs obstrucción biliar.",
            ),
            (
                "FACTOR R / >1000",
                "R = (ALT/LSN) / (FA/LSN) y tríada de ALT >1,000",
                "R >=5 hepatocelular; R <=2 colestásico; 2–5 mixto. Transaminasas >1,000 U/L: hepatitis isquémica (DHL muy alta), tóxica/paracetamol o viral aguda.",
            ),
            (
                "VIRALES / TOKIO",
                "Serología VHA/VHB/VHC y colangitis aguda (TG18)",
                "VHA: IgM+. VHB: HBsAg + anti-HBc IgM (aguda/ventana). VHC: anti-VHC + ARN-VHC. Colestasis: USG 1.ª línea; colangitis TG18 = antibiótico IV + CPRE.",
            ),
            (
                "DILI / LEY DE HY",
                "ALT >3× + BT >2× sin colestasis = alta mortalidad",
                "Interrogar fármacos y herbolaria; suspender agente de inmediato. En paracetamol o FHA temprana (INR >=1.5 + EH), iniciar N-acetilcisteína sin retraso.",
            ),
        ],
        nota="Nunca olvides preguntar por herbolaria y suplementos ante una elevación inexplicable de transaminasas, ni revisar INR y estado mental para detectar FHA.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b5-hemorragia-digestiva",
            "titulo": "Hemorragia digestiva alta y baja",
            "anio": "R1",
            "bloque": 5,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Diferenciación en el ligamento de Treitz, reanimación con umbral restrictivo, estratificación Glasgow-Blatchford/Oakland, manejo preendoscópico no variceal vs variceal y abordaje de HDB.",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 62 años con cirrosis llega con hematemesis abundante, PA 86/52 mmHg, FC 118 lpm y Hb 6.8 g/dL: ¿qué cuatro intervenciones simultáneas debes indicar antes de que llegue el endoscopista y cuál es tu meta de hemoglobina?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La hemorragia digestiva es una de las emergencias más frecuentes en las guardias de Medicina Interna y pone a prueba tu capacidad para priorizar la reanimación sobre el diagnóstico definitivo. Antes de discutir qué estudio endoscópico o de imagen solicitar, tu primera obligación como R1 es sostener la perfusión tisular, evitar tanto la hipoperfusión como la sobretransfusión dañina, diferenciar en minutos si el sangrado proviene de un origen alto no variceal, alto variceal o bajo, y activar el paquete farmacológico correcto. Dominar las escalas de estratificación clínica, la clasificación endoscópica de Forrest y el momento oportuno de cada procedimiento reduce de manera directa la mortalidad hospitalaria y evita hospitalizaciones o endoscopías innecesarias.",
                "secciones": [
                    {
                        "titulo": "Diferenciación anatómica en el ligamento de Treitz y pistas clínicas",
                        "rotulos": [
                            "Límite anatómico de Treitz",
                            "Presentación clínica de HDA",
                            "Trampa de la hematoquecia masiva",
                            "Relación BUN/creatinina y lavado",
                            "Claves de HDB e historia dirigida",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "División anatómica del tubo digestivo en el ligamento de Treitz, fuentes principales de hemorragia digestiva alta y baja y sitios críticos de intervención hemostática.",
                        ),
                        "puntos": [
                            "El ligamento suspensorio del duodeno o ligamento de Treitz, ubicado en la unión duodenoyeyunal, divide la hemorragia digestiva en alta (proximal: esófago, estómago y duodeno, que representa cerca del 80 % de los casos) y baja (distal: yeyuno, íleon, colon y recto). Esta frontera guía el abordaje farmacológico y la elección del estudio endoscópico inicial.",
                            "La hemorragia digestiva alta (HDA) suele manifestarse como hematemesis (sangre roja brillante o en pozos de café por contacto con ácido gástrico) y melena (evacuaciones negras, alquitranadas y fétidas, que requieren al menos 50–100 mL de sangre digerida en el tubo digestivo superior durante varias horas).",
                            "Nunca asumas de forma automática que la sangre roja por recto siempre corresponde a una hemorragia digestiva baja (HDB): entre 10 y 15 % de los pacientes con hematoquecia profusa acompañada de taquicardia o hipotensión tienen en realidad una HDA masiva con tránsito intestinal acelerado que exige valoración endoscópica superior prioritaria.",
                            "Una relación nitrógeno ureico sanguíneo sobre creatinina (BUN/Cr) mayor de 30–35 apoya un origen digestivo alto debido a la absorción intestinal de proteínas hemáticas digeridas y la hipoperfusión prerrenal; en cambio, la colocación rutinaria de sonda nasogástrica para lavado ya no se recomienda porque un aspirado sin sangre no descarta sangrado duodenal y provoca incomodidad y complicaciones.",
                            "La historia clínica dirigida en los primeros cinco minutos debe indagar consumo de AINEs, ácido acetilsalicílico, anticoagulantes o antiagregantes, antecedentes de úlcera previa, alcoholismo o estigmas de cirrosis, cirugías aórticas (riesgo de fístula aortoentérica), irradiación pélvica y síntomas constitucionales sugestivos de neoplasia.",
                        ],
                    },
                    {
                        "titulo": "Reanimación hemodinámica inicial y estrategia transfusional restrictiva",
                        "rotulos": [
                            "Accesos gruesos y monitoreo",
                            "Protección de la vía aérea",
                            "Umbral transfusional restrictivo",
                            "Excepción en cardiopatía isquémica",
                            "Manejo de anticoagulación y plaquetas",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-hemorragia",
                            "Algoritmo rápido de reanimación hemodinámica, umbrales transfusionales y decisiones preendoscópicas en hemorragia digestiva.",
                        ),
                        "puntos": [
                            "La reanimación hemodinámica precede siempre a la endoscopía: canaliza de inmediato dos accesos venosos periféricos de calibre grueso (16–18G), instala monitoreo continuo, administra cristaloides isotónicos en bolos titulados según perfusión y solicita biometría hemática, química sanguínea con BUN/creatinina, tiempos de coagulación, pruebas hepáticas y tipaje con cruce de concentrados eritrocitarios.",
                            "Evalúa de manera temprana la necesidad de intubación endotraqueal electiva en pacientes con hematemesis activa masiva, encefalopatía hepática avanzada o incapacidad para proteger la vía aérea, con el fin de prevenir broncoaspiración catastrófica antes o durante la endoscopía.",
                            "Con base en el ensayo pivotal de Villanueva y las guías ACG/ESGE/Baveno VII, adopta una estrategia transfusional restrictiva: transfunde concentrado eritrocitario cuando la hemoglobina desciende por debajo de 7 g/dL, buscando una meta de 7 a 9 g/dL. En pacientes con cirrosis, la sobretransfusión incrementa bruscamente la presión portal, favorece el resangrado temprano y aumenta la mortalidad.",
                            "La excepción clínica más importante al umbral de 7 g/dL es el paciente con cardiopatía isquémica activa, síndrome coronario agudo o inestabilidad cardiovascular sintomática, en quien se recomienda transfundir con umbral más alto (Hb <8 g/dL). Recuerda además que en un sangrado agudo masivo la hemoglobina inicial puede lucir falsamente normal antes de la hemodilución, por lo que la hipotensión refractaria guía la transfusión de emergencia.",
                            "Revisa los fármacos antitrombóticos al ingreso: en sangrado mayor con antagonistas de vitamina K (warfarina) e INR supraterapéutico administra concentrado de complejo protrombínico de 4 factores más vitamina K IV; en usuarios de anticoagulantes orales directos evalúa tiempo desde última dosis y agentes reversores específicos si hay compromiso vital, sin retrasar la endoscopía cuando el INR está en rango seguro o moderado (<2.5).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 56 años con cirrosis Child-Pugh B llega por melena y hematemesis moderada, PA 102/64 mmHg tras 500 mL de Ringer lactato, FC 98 lpm y Hb inicial de 7.8 g/dL sin angina ni cambios en el ECG. ¿Debes transfundir concentrado eritrocitario ahora?",
                            "respuesta": "No. Con hemodinamia estable, ausencia de cardiopatía isquémica activa y Hb de 7.8 g/dL se mantiene la estrategia restrictiva (umbral <7 g/dL), vigilando estrechamente signos vitales y Hb seriada para evitar elevar la presión portal y precipitar resangrado.",
                        },
                    },
                    {
                        "titulo": "Estratificación de riesgo: puntaje de Glasgow-Blatchford y puntaje de Oakland",
                        "rotulos": [
                            "Propósito del puntaje Glasgow-Blatchford",
                            "Componentes clínicos y bioquímicos",
                            "Criterio de alta segura (GBS 0–1)",
                            "Puntaje de Oakland en HDB",
                            "Limitaciones de escalas preendoscópicas",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-hemorragia",
                            "Resumen operativo de las escalas Glasgow-Blatchford (HDA) y Oakland (HDB) para triage de urgencias y decisión de hospitalización.",
                        ),
                        "puntos": [
                            "El puntaje de Glasgow-Blatchford (GBS) es la herramienta preendoscópica mejor validada en HDA porque no requiere datos de la endoscopía y predice con altísima sensibilidad la necesidad de intervención hospitalaria (transfusión, terapia endoscópica, cirugía) o muerte.",
                            "El GBS integra ocho variables disponibles desde urgencias: nitrógeno ureico (BUN), hemoglobina diferenciada por sexo, presión arterial sistólica, frecuencia cardiaca >=100 lpm, presencia de melena, síncope, enfermedad hepática conocida e insuficiencia cardiaca.",
                            "Un puntaje Glasgow-Blatchford de 0 o 1 identifica a pacientes con riesgo extremadamente bajo (<1 %) de requerir intervención urgente o morir; las guías internacionales respaldan su egreso seguro desde urgencias con IBP oral y cita de endoscopía ambulatoria, siempre que tengan red de apoyo y acceso a reevaluación si recurre el sangrado.",
                            "En la hemorragia digestiva baja, el puntaje de Oakland evalúa edad, sexo, hospitalización previa por HDB, hallazgos al tacto rectal, frecuencia cardiaca, presión arterial sistólica y hemoglobina. Una puntuación de Oakland menor o igual a 8 puntos predice con >95 % de precisión un curso benigno apto para alta segura y colonoscopía ambulatoria electiva.",
                            "Aunque las escalas orientan el triage y evitan ingresos innecesarios, jamás sustituyen el juicio clínico ante un paciente con deterioro hemodinámico dinámico, comorbilidad descompensada o sospecha de sangrado variceal, quien siempre debe hospitalizarse y vigilarse estrechamente.",
                        ],
                    },
                    {
                        "titulo": "Manejo preendoscópico y clasificación de Forrest en HDA no variceal",
                        "rotulos": [
                            "Causas principales no variceales",
                            "IBP intravenoso y procinético eritromicina",
                            "Momento óptimo de la endoscopía",
                            "Forrest de alto riesgo (Ia, Ib, IIa)",
                            "Forrest IIb, IIc y III: conducta práctica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Estigmas endoscópicos de hemorragia ulcerosa péptica y puntos de hemostasia endoscópica en HDA no variceal.",
                        ),
                        "puntos": [
                            "La enfermedad ulcerosa péptica (asociada a AINEs o Helicobacter pylori) sigue siendo la causa más frecuente de HDA no variceal, seguida de esofagitis erosiva grave, gastritis/duodenitis erosiva, desgarro de Mallory-Weiss, malformaciones vasculares como lesión de Dieulafoy y neoplasias gastroesofágicas.",
                            "En el manejo preendoscópico de la HDA no variceal, administra un inhibidor de la bomba de protones (IBP) intravenoso (p. ej., omeprazol o pantoprazol 80 mg bolo seguido de infusión o dosis intermitente alta) para elevar el pH gástrico por encima de 6 y estabilizar el coágulo; asimismo, la eritromicina IV 250 mg aplicada 30 a 120 minutos antes de la endoscopía acelera el vaciamiento gástrico de sangre, mejora la visualización y reduce la necesidad de repetir el procedimiento.",
                            "La endoscopía digestiva alta debe realizarse dentro de las primeras 24 horas tras lograr una reanimación inicial adecuada; en pacientes de muy alto riesgo hemodinámico la endoscopía hiperaguda (<6 h) no demostró menor mortalidad frente a hacerla entre 6 y 24 horas en el ensayo de Lau (NEJM 2020), siempre que el paciente se estabilice correctamente.",
                            "La clasificación de Forrest estratifica el riesgo de resangrado de la úlcera péptica: Forrest Ia (sangrado arterial activo en chorro), Ib (sangrado activo babeante o en capa) y IIa (vaso visible no sangrante) implican alto riesgo (40–90 %) y exigen terapia endoscópica dual —inyección de adrenalina combinada con método térmico o mecánico con hemoclips— más IBP en dosis altas por 72 horas.",
                            "En Forrest IIb (coágulo adherido) se intenta irrigación vigorosa y remoción controlada para tratar una lesión de alto riesgo subyacente si aparece; en cambio, Forrest IIc (mancha plana pigmentada) y Forrest III (úlcera de base limpia con fibrina) tienen riesgo de resangrado menor al 5–10 %, no requieren terapia endoscópica, permiten reiniciar dieta oral temprana y pasar a IBP oral estándar.",
                        ],
                    },
                    {
                        "titulo": "Hemorragia digestiva alta variceal: paquete de emergencia en cirrosis",
                        "rotulos": [
                            "Sospecha temprana y tríada terapéutica",
                            "Vasoactivos esplácnicos antes de EDA",
                            "Profilaxis antibiótica obligatoria",
                            "Endoscopía <12 h y ligadura elástica",
                            "Hemorragia refractaria y TIPS temprano",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-cirrosis-hipertension-portal",
                            "Circulación colateral portosistémica y formación de várices gastroesofágicas en la cirrosis con hipertensión portal.",
                        ),
                        "puntos": [
                            "Todo paciente con cirrosis conocida o estigmas clínicos de hipertensión portal (ascitis, telangiectasias, esplenomegalia, trombocitopenia) que consulta por HDA debe tratarse desde su llegada a urgencias como hemorragia variceal hasta demostrar lo contrario en la endoscopía, sin esperar confirmación visual para iniciar fármacos.",
                            "Inicia de inmediato un fármaco vasoactivo esplácnico que disminuya la presión portal mediante vasoconstricción arteriolar: octreótido (bolo IV de 50 mcg seguido de infusión continua de 50 mcg/h) o terlipresina (2 mg IV cada 4 horas las primeras 24–48 h y luego 1 mg cada 4 horas, vigilando hiponatremia e isquemia), manteniéndolo durante 2 a 5 días para prevenir resangrado precoz.",
                            "La profilaxis antibiótica intravenosa es obligatoria desde el ingreso aunque no exista fiebre ni foco infeccioso aparente, porque reduce las infecciones bacterianas, el resangrado y la mortalidad. El esquema de elección en cirrosis descompensada o en entornos con alta resistencia a quinolonas es ceftriaxona 1 g IV cada 24 horas durante 5 a 7 días.",
                            "A diferencia de la HDA no variceal, en sospecha de sangrado variceal la endoscopía debe efectuarse tan pronto se estabilice el paciente y siempre en menos de 12 horas; el tratamiento de elección para várices esofágicas es la ligadura con bandas elásticas (EVL), mientras que las várices gástricas fúndicas se manejan con obturación con cianoacrilato.",
                            "Si el sangrado variceal es refractario a ligadura y vasoactivos, se recurre a taponamiento temporal con balón (Sengstaken-Blakemore) o colocación de prótesis esofágica metálica autoexpandible (stent Danis) como puente hacia una derivación portosistémica intrahepática transyugular (TIPS). En pacientes de alto riesgo (Child-Pugh C de 10–13 puntos o Child-Pugh B >7 con sangrado activo en endoscopía), el TIPS preventivo temprano (<72 horas) mejora de forma significativa la supervivencia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega una mujer de 59 años con cirrosis por MASLD (Child-Pugh C) con hematemesis profusa y PA 84/50 mmHg. Ya tiene dos accesos 16G y cristaloides. ¿Qué dos fármacos intravenosos específicos debes indicar de inmediato además de la reanimación y en qué plazo debe realizarse la endoscopía?",
                            "respuesta": "Debes iniciar de inmediato un vasoactivo esplácnico (octreótido bolo 50 mcg IV + infusión 50 mcg/h o terlipresina IV) y profilaxis antibiótica con ceftriaxona 1 g IV cada 24 h, y coordinar endoscopía urgente con ligadura en menos de 12 horas tras estabilización.",
                        },
                    },
                    {
                        "titulo": "Hemorragia digestiva baja: etiologías principales y algoritmo diagnóstico",
                        "rotulos": [
                            "Diverticulosis colónica: causa líder",
                            "Angiodisplasias y colitis isquémica",
                            "Neoplasias, patología anorrectal y postpolipectomía",
                            "Colonoscopía tras preparación colónica",
                            "Angio-TC y embolización en sangrado activo",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-hemorragia",
                            "Abordaje diagnóstico diferencial y secuencial de la hemorragia digestiva baja según estabilidad hemodinámica.",
                        ),
                        "puntos": [
                            "La hemorragia diverticular es la causa más frecuente de HDB clínicamente significativa en adultos mayores (30–50 % de los casos). Se produce por ruptura arterial de los vasos rectos en el domo o cuello del divertículo, cursa de manera característicamente indolora con hematoquecia abundante y cede espontáneamente en cerca del 75–80 % de los episodios, aunque conlleva riesgo importante de recurrencia.",
                            "Las angiodisplasias (ectasias vasculares submucosas, predominantes en ciego y colon ascendente) ocasionan sangrado venocapilar indoloro, a menudo intermitente u oculto, y se asocian con edad avanzada, enfermedad renal crónica y estenosis aórtica severa (síndrome de Heyde por consumo del factor de von Willebrand). Por su parte, la colitis isquémica se presenta en adultos mayores con aterosclerosis o episodios de bajo gasto como dolor cólico izquierdo seguido de diarrea sanguinolenta, afectando las zonas limítrofes del ángulo esplénico y la unión rectosigmoidea.",
                            "Otras causas relevantes de HDB incluyen patología anorrectal benigna (hemorroides internas y fisuras anales, que producen sangre roja rutilante al final de la evacuación o en el papel higiénico), neoplasias colorrectales y pólipos (sangrado generalmente crónico u oculto, aunque ocasionalmente manifiesto), enfermedad inflamatoria intestinal, colitis infecciosa y sangrado posterior a polipectomía.",
                            "En el paciente hospitalizado hemodinámicamente estable con HDB, la colonoscopía completa tras una adecuada preparación intestinal con polietilenglicol es el estudio de elección porque permite diagnóstico etiológico y hemostasia (clips, coagulación bipolar o argón plasma). Los ensayos recientes y la guía ACG 2023 demuestran que la colonoscopía urgente (<24 h) no supera a la colonoscopía intrahospitalaria bien preparada en mortalidad ni resangrado.",
                            "Cuando el paciente con HDB presenta inestabilidad hemodinámica persistente o sangrado activo continuo pese a reanimación (una vez descartada HDA), el estudio inmediato más rentable es la angiotomografía abdominal (angio-TC sin preparación previa), capaz de detectar extravasación desde 0.3–0.5 mL/min y dirigir rápidamente una angiografía con embolización arterial transcatéter selectiva.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de manejo agudo en hemorragia digestiva",
                    "columnas": [
                        "Escenario clínico",
                        "Fármacos iniciales en urgencias",
                        "Ventana de estudio / intervención",
                        "Clave de seguridad",
                    ],
                    "filas": [
                        [
                            "HDA no variceal (sospecha úlcera)",
                            "IBP IV (80 mg bolo) + eritromicina 250 mg IV pre-EDA",
                            "Endoscopía <24 h; terapia dual si Forrest Ia–IIa",
                            "Hb umbral <7 g/dL (<8 si cardiopatía isquémica)",
                        ],
                        [
                            "HDA variceal (cirrosis / HT portal)",
                            "Octreótido o terlipresina IV + ceftriaxona 1 g IV c/24 h",
                            "Endoscopía <12 h con ligadura elástica (EVL)",
                            "NO sobretransfundir (meta Hb 7–9); evaluar TIPS <72 h",
                        ],
                        [
                            "HDA muy bajo riesgo (GBS 0–1)",
                            "IBP oral según sospecha clínica",
                            "Alta segura y endoscopía ambulatoria programada",
                            "Confirmar estabilidad, red de apoyo y datos de alarma",
                        ],
                        [
                            "HDB hemodinámicamente estable",
                            "Reanimación y suspender anticoagulantes/AINEs si procede",
                            "Colonoscopía tras preparación con PEG (Oakland <=8: ambulatorio)",
                            "Siempre realizar tacto rectal y revisar signos vitales",
                        ],
                        [
                            "HDB con sangrado activo inestable",
                            "Reanimación vigorosa + descartar HDA masiva",
                            "Angio-TC abdominal urgente -> embolización transcatéter",
                            "No perder tiempo preparando colon en choque activo",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Hematoquecia abundante con taquicardia o hipotensión: descartar siempre hemorragia digestiva alta masiva antes de asumir origen colónico.",
                    "Transfundir sistemáticamente hasta hemoglobina >10 g/dL en un cirrótico con sangrado variceal: aumenta la presión portal y precipita resangrado mortal.",
                    "Retrasar el inicio de octreótido/terlipresina o ceftriaxona esperando la confirmación endoscópica en un paciente con estigmas de hepatopatía crónica.",
                    "Omitir la protección de la vía aérea en pacientes con hematemesis copiosa y encefalopatía o deterioro del estado de alerta.",
                ],
                "perlas": [
                    "La relación BUN/creatinina >30 orienta hacia origen digestivo alto, pero la estabilidad hemodinámica siempre manda sobre cualquier laboratorio.",
                    "Un Glasgow-Blatchford de 0–1 en HDA o un puntaje de Oakland <=8 en HDB permite evitar hospitalizaciones innecesarias con alta seguridad clínica.",
                    "En Forrest Ia, Ib y IIa la monoterapia con inyección de adrenalina es insuficiente: siempre debe combinarse con hemoclip o método térmico.",
                    "En HDB inestable con sangrado activo, la angio-TC seguida de embolización supera a una colonoscopía mal preparada y sin visibilidad.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al bloque de Gastroenterología y Hepatología de Medicina Interna R1. Arrancamos con una urgencia que enfrentarás desde tus primeras guardias: la hemorragia digestiva alta y baja. Aprenderás a reanimar sin dañar, a estratificar el riesgo desde urgencias y a distinguir en minutos el protocolo de una úlcera sangrante, una várice esofágica y un sangrado colónico.",
                "puentes": [
                    "Comencemos por el mapa anatómico. El ligamento de Treitz divide el tubo digestivo en alto y bajo, pero la clínica tiene trampas importantes como la hematoquecia por sangrado alto masivo.",
                    "Antes de pensar en la endoscopía, aseguremos la reanimación hemodinámica y el umbral transfusional restrictivo que demostró reducir la mortalidad, especialmente en cirróticos.",
                    "Ahora veamos cómo objetivar quién necesita cama hospitalaria y quién puede egresar con seguridad usando Glasgow-Blatchford en HDA y el puntaje de Oakland en HDB.",
                    "Enfoquémonos en la hemorragia alta no variceal: qué fármacos dar antes de la endoscopía, cuándo entrar con el endoscopio y cómo interpretar la clasificación de Forrest.",
                    "Cambiemos de escenario a la hemorragia variceal, donde cada minuto cuenta y el paquete de vasoactivo, antibiótico y endoscopía en menos de doce horas salva vidas.",
                    "Por último, revisemos las causas frecuentes de hemorragia digestiva baja y cómo elegir entre colonoscopía preparada y angiotomografía con embolización.",
                ],
                "cierre": "Recuerda la secuencia de oro en hemorragia digestiva: primero vía aérea y reanimación con transfusión restrictiva, después estratificación y fármacos preendoscópicos según sospecha variceal o no variceal, y finalmente el estudio endoscópico o vascular en su ventana exacta.",
            },
            "guias": [
                {
                    "nombre": "ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding (Laine et al., Am J Gastroenterol)",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/33929377/",
                },
                {
                    "nombre": "ESGE Guideline Update: Endoscopic Diagnosis and Management of Nonvariceal Upper GI Hemorrhage (Gralnek et al., Endoscopy)",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/33567467/",
                },
                {
                    "nombre": "Baveno VII Consensus Workshop: Renewing Consensus in Portal Hypertension (de Franchis et al., J Hepatol)",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/35120736/",
                },
                {
                    "nombre": "ACG Clinical Guideline: Management of Patients With Acute Lower Gastrointestinal Bleeding (Sengupta et al., Am J Gastroenterol)",
                    "anio": 2023,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/36735555/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué estructura anatómica divide la hemorragia digestiva en alta y baja?",
                    "El ligamento de Treitz (unión duodenoyeyunal): proximal es hemorragia digestiva alta (HDA) y distal es hemorragia digestiva baja (HDB).",
                ),
                card(
                    "¿Cuál es el umbral transfusional restrictivo en HDA y cuál es su principal excepción?",
                    "Transfundir con Hb <7 g/dL (meta 7–9 g/dL) en la mayoría de los pacientes; usar umbral Hb <8 g/dL en cardiopatía isquémica activa o enfermedad cardiovascular sintomática.",
                ),
                card(
                    "¿Qué puntuación de Glasgow-Blatchford permite egresar de urgencias a un paciente con HDA para estudio ambulatorio?",
                    "Glasgow-Blatchford de 0 a 1 punto (riesgo <1 % de requerir intervención hospitalaria o morir).",
                ),
                card(
                    "¿Qué utilidad tiene el puntaje de Oakland en la hemorragia digestiva baja?",
                    "Una puntuación <=8 identifica a pacientes de bajo riesgo con HDB autolimitada que pueden egresar con seguridad para colonoscopía ambulatoria.",
                ),
                card(
                    "¿Por qué se administra eritromicina IV 250 mg antes de la endoscopía en HDA?",
                    "Es un procinético agonista de motilina que vacía el estómago de sangre y coágulos 30–120 min antes de la EDA, mejorando la visibilidad y evitando repetir el estudio.",
                ),
                card(
                    "¿Qué lesiones de la clasificación de Forrest requieren terapia endoscópica dual obligatoria?",
                    "Forrest Ia (sangrado arterial en chorro), Ib (sangrado babeante) y IIa (vaso visible no sangrante): adrenalina + método térmico o hemoclips más IBP altas dosis 72 h.",
                ),
                card(
                    "¿Cuál es la conducta ante una úlcera Forrest IIc o Forrest III en la endoscopía?",
                    "No requieren terapia endoscópica por su bajo riesgo de resangrado (<5–10 %); se inicia IBP oral, dieta temprana y evaluación de egreso precoz.",
                ),
                card(
                    "¿Qué dos fármacos IV son obligatorios ANTES de la endoscopía si se sospecha HDA variceal?",
                    "Un vasoactivo esplácnico (octreótido 50 mcg bolo + 50 mcg/h o terlipresina) y profilaxis antibiótica (ceftriaxona 1 g IV c/24 h por 5–7 días).",
                ),
                card(
                    "¿Cuál es el plazo máximo recomendado para realizar endoscopía en HDA variceal vs no variceal?",
                    "En HDA variceal debe hacerse en menos de 12 horas tras estabilización; en HDA no variceal dentro de las primeras 24 horas.",
                ),
                card(
                    "¿Qué porcentaje de pacientes con hematoquecia masiva e hipotensión tienen en realidad una HDA?",
                    "Entre 10 y 15 % presentan una hemorragia digestiva alta grave con tránsito acelerado; siempre descartar origen alto ante inestabilidad hemodinámica.",
                ),
                card(
                    "¿Cuál es la causa más frecuente de hemorragia digestiva baja grave en adultos mayores?",
                    "La enfermedad diverticular del colon (30–50 %), caracterizada por sangrado arterial indoloro que cede espontáneamente en 75–80 % de los casos.",
                ),
                card(
                    "¿Qué estudio está indicado de primera línea en HDB con sangrado activo e inestabilidad hemodinámica persistente?",
                    "Angiotomografía abdominal (angio-TC) sin preparación colónica para localizar extravasación activa y guiar embolización arterial transcatéter.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 68 años con antecedente de infarto agudo al miocardio hace 4 meses acude por melena y mareo ortostático. Su PA es 108/68 mmHg tras cristaloides, FC 96 lpm y su hemoglobina desciende a 7.6 g/dL con discreto dolor torácico opresivo. ¿Cuál es la decisión transfusional correcta?",
                    [
                        "Transfundir concentrado eritrocitario porque presenta cardiopatía isquémica sintomática y umbral de 8 g/dL",
                        "Esperar hasta que la hemoglobina baje de 7.0 g/dL sin excepción",
                        "Transfundir hasta alcanzar una hemoglobina superior a 11 g/dL",
                        "Administrar solo hierro intravenoso y evitar concentrados eritrocitarios",
                    ],
                    0,
                    "Aunque la estrategia transfusional restrictiva (Hb <7 g/dL) es el estándar general en HDA, los pacientes con cardiopatía isquémica activa o sintomática requieren un umbral más alto de Hb <8 g/dL.",
                ),
                preg(
                    "Un hombre de 34 años sin comorbilidades consulta por un episodio aislado de vómito con trazas en pozos de café tras consumo de ibuprofeno. Tiene PA 124/76 mmHg, FC 78 lpm, Hb 14.2 g/dL, BUN 14 mg/dL, sin melena ni síncope (Glasgow-Blatchford = 0). ¿Cuál es el manejo más apropiado?",
                    [
                        "Hospitalizar en terapia intermedia y realizar endoscopía en menos de 6 horas",
                        "Colocar sonda nasogástrica para lavado continuo durante 24 horas",
                        "Egresar de urgencias con IBP oral, datos de alarma y endoscopía ambulatoria programada",
                        "Iniciar infusión continua de octreótido y ceftriaxona intravenosa",
                    ],
                    2,
                    "Un puntaje de Glasgow-Blatchford de 0 o 1 identifica pacientes de muy bajo riesgo (<1 % de intervención o muerte) que pueden manejarse con seguridad de forma ambulatoria.",
                ),
                preg(
                    "Durante una endoscopía por HDA no variceal se identifica una úlcera duodenal con un vaso visible protuberante sin sangrado activo (Forrest IIa). ¿Qué tratamiento endoscópico y farmacológico corresponde?",
                    [
                        "Ninguna terapia endoscópica y dieta normal con IBP vía oral",
                        "Inyección única de adrenalina diluida sin terapia adicional",
                        "Terapia endoscópica dual (adrenalina + hemoclip o método térmico) seguida de IBP en dosis altas por 72 horas",
                        "Colocación inmediata de balón de Sengstaken-Blakemore",
                    ],
                    2,
                    "Las lesiones Forrest Ia, Ib y IIa tienen alto riesgo de resangrado y requieren hemostasia endoscópica combinada (nunca adrenalina sola) más IBP en dosis altas durante 72 horas.",
                ),
                preg(
                    "Una paciente de 58 años con cirrosis alcohólica Child-Pugh B ingresa por hematemesis profusa. Está afebril y sin síntomas urinarios ni respiratorios. Además de la reanimación y octreótido IV, ¿qué intervención adicional disminuye comprobablemente la mortalidad hospitalaria?",
                    [
                        "Esperar resultados de hemocultivos antes de dar cualquier antibiótico",
                        "Administrar ceftriaxona 1 g IV cada 24 horas durante 5 a 7 días como profilaxis antibiótica",
                        "Transfundir plasma fresco congelado hasta normalizar el INR a 1.0",
                        "Diferir la endoscopía 48 horas hasta completar el esquema de IBP",
                    ],
                    1,
                    "En hemorragia variceal la profilaxis antibiótica empírica (ceftriaxona 1 g IV c/24 h) reduce infecciones bacterianas, resangrado temprano y mortalidad independientemente de la ausencia de fiebre.",
                ),
                preg(
                    "¿Cuál es el beneficio demostrado de administrar eritromicina 250 mg IV 30 a 120 minutos antes de la endoscopía en un paciente con HDA grave?",
                    [
                        "Reduce directamente la presión portal en pacientes con várices esofágicas",
                        "Sustituye la profilaxis con ceftriaxona en pacientes cirróticos",
                        "Aumenta el pH gástrico con mayor potencia que los inhibidores de la bomba de protones",
                        "Acelera el vaciamiento gástrico de sangre y coágulos, mejorando la visualización endoscópica y disminuyendo segundas endoscopías",
                    ],
                    3,
                    "La eritromicina actúa como agonista de los receptores de motilina; aplicada antes de la EDA despeja la mucosa gástrica, mejora el rendimiento diagnóstico y reduce la necesidad de repetir el procedimiento.",
                ),
                preg(
                    "Un hombre de 74 años con hipertensión arterial acude por tres evacuaciones abundantes de sangre rojo oscuro con coágulos, completamente indoloras. Su PA es 118/72 mmHg, FC 84 lpm y Hb 10.6 g/dL. ¿Cuál es la etiología más probable de su hemorragia?",
                    [
                        "Diverticulosis colónica",
                        "Desgarro esofágico de Mallory-Weiss",
                        "Colitis infecciosa por Shigella",
                        "Fisura anal crónica",
                    ],
                    0,
                    "La enfermedad diverticular es la causa más común de HDB grave en adultos mayores y se caracteriza por hematoquecia abundante e indolora de origen arterial.",
                ),
                preg(
                    "Un paciente de 79 años con estenosis aórtica severa y anemia ferropénica recurrente presenta episodios intermitentes de hematoquecia indolora con colonoscopía que revela lesiones vasculares planas rojo cereza en el ciego. ¿Qué diagnóstico integra este cuadro?",
                    [
                        "Colitis isquémica del ángulo esplénico",
                        "Síndrome de Heyde secundario a angiodisplasias colónicas",
                        "Úlcera solitaria de recto",
                        "Fístula aortoentérica primaria",
                    ],
                    1,
                    "El síndrome de Heyde asocia estenosis aórtica severa con hemorragia digestiva por angiodisplasias (frecuentemente en colon derecho/ciego) debido a degradación por cizallamiento de multímeros grandes del factor de von Willebrand.",
                ),
                preg(
                    "Un adulto mayor llega con hematoquecia roja abundante, PA 78/46 mmHg, FC 128 lpm y diaforesis; la endoscopía alta urgente descartó sangrado proximal y persiste con evacuaciones hemáticas activas pese a reanimación. ¿Qué estudio es el siguiente paso más adecuado?",
                    [
                        "Iniciar preparación oral con 4 litros de polietilenglicol y esperar 12 horas para colonoscopía",
                        "Solicitar cápsula endoscópica de intestino delgado",
                        "Realizar angiotomografía abdominal urgente para localizar sangrado activo y guiar embolización transcatéter",
                        "Solicitar sangre oculta en heces por guayaco",
                    ],
                    2,
                    "En HDB con sangrado activo e inestabilidad hemodinámica tras descartar HDA, la angio-TC localiza con rapidez el sitio de extravasación sin preparación previa y dirige la embolización selectiva.",
                ),
            ],
            "caso": {
                "titulo": "Hematemesis profusa en paciente con cirrosis en urgencias",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a un hombre de 61 años con cirrosis hepática por alcohol (Child-Pugh B, 8 puntos) que presentó tres episodios de hematemesis roja abundante hace una hora. Está somnoliento pero responde al llamado, PA 84/50 mmHg, FC 122 lpm, SpO2 96 %, abdomen con ascitis moderada. Tienes dos vías 16G permeables. ¿Cuál es el conjunto inicial de medidas más correcto?",
                        "opciones": [
                            {
                                "t": "Reanimación titulada con cristaloides, solicitar BH/tiempos/cruce, iniciar de inmediato octreótido IV (50 mcg bolo + 50 mcg/h) y ceftriaxona 1 g IV c/24 h, y coordinar endoscopía en <12 horas",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente. En todo cirrótico con HDA se inicia vasoactivo esplácnico y profilaxis antibiótica desde urgencias sin esperar la endoscopía, a la par de una reanimación hemodinámica cuidadosa.",
                            },
                            {
                                "t": "Administrar 3 litros de solución salina rápida, iniciar solo omeprazol IV y esperar la endoscopía mañana por la mañana para confirmar várices antes de dar octreótido o antibiótico",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. La sobrecarga hídrica aumenta la presión portal y retrasar vasoactivos, antibióticos y la endoscopía (>12 h) incrementa directamente el resangrado y la mortalidad.",
                            },
                            {
                                "t": "Colocar inmediatamente sonda de Sengstaken-Blakemore en urgencias sin haber intentado farmacoterapia ni endoscopía",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Prematuro y riesgoso. El balón de taponamiento se reserva como terapia puente en sangrado refractario exanguinante cuando fallan los fármacos o la endoscopía.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Tras 1,000 mL de Ringer lactato la PA sube a 98/62 mmHg y la FC baja a 102 lpm. Llega la biometría hemática: Hb 6.4 g/dL, plaquetas 78,000/mm³, INR 1.7. El paciente no tiene cardiopatía isquémica. ¿Cómo manejas la transfusión de hemoderivados?",
                        "opciones": [
                            {
                                "t": "Transfundir 1 unidad de concentrado eritrocitario buscando una meta restrictiva de Hb entre 7 y 9 g/dL, sin transfundir plasma fresco congelado por el INR de 1.7",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Correcto. Con Hb <7 g/dL está indicada la transfusión restrictiva con meta 7–9 g/dL; el plasma fresco congelado no corrige el sangrado variceal y empeora la sobrecarga portal.",
                            },
                            {
                                "t": "Transfundir 3 concentrados eritrocitarios para llevar la Hb a 11 g/dL y 4 unidades de plasma fresco congelado para normalizar el INR",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error peligroso. La transfusión liberal y el volumen del plasma elevan la presión portal, desencadenan resangrado precoz y aumentan la mortalidad en cirrosis.",
                            },
                            {
                                "t": "No transfundir nada hasta que la hemoglobina descienda por debajo de 5.0 g/dL",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto. El umbral restrictivo basado en evidencia es Hb <7.0 g/dL; esperar a 5.0 g/dL expone al paciente a isquemia tisular y choque.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "A las 6 horas del ingreso se realiza endoscopía alta: se observan várices esofágicas grandes con sangrado activo en chorro que se controlan exitosamente con ligadura elástica (EVL). El paciente pasa a hospitalización estable. ¿Cuál es la conducta correcta para los días siguientes?",
                        "opciones": [
                            {
                                "t": "Mantener octreótido 2–5 días y ceftriaxona 5–7 días, valorar TIPS preventivo temprano (<72 h) por ser Child-Pugh B >7 con sangrado activo, y planear profilaxis secundaria con betabloqueador no selectivo + ligadura seriada",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Impecable manejo integral. Continuar vasoactivo y antibiótico previene resangrado e infección, y Baveno VII identifica a Child-Pugh B >7 con sangrado activo como candidato a TIPS preventivo temprano.",
                            },
                            {
                                "t": "Suspender de inmediato octreótido y ceftriaxona al salir de endoscopía porque ya se colocaron las ligas",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto. El periodo de mayor riesgo de resangrado variceal e infección abarca los primeros 5 días; ambos fármacos deben completarse.",
                            },
                            {
                                "t": "Iniciar enoxaparina profiláctica a dosis terapéuticas y alta en 24 horas con omeprazol por 6 meses",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inadecuado. La anticoagulación terapéutica tras sangrado variceal agudo es riesgosa sin indicación mayor, y el IBP prolongado sin úlcera no previene resangrado variceal y aumenta riesgo de PBE.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste reanimación segura con transfusión restrictiva, terapia preendoscópica variceal inmediata, endoscopía en ventana <12 h y estrategia postendoscópica acorde a Baveno VII.",
                    },
                },
            },
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b5-acido-peptica-diarrea",
            "titulo": "Enfermedad ácido-péptica, ERGE y diarrea aguda/crónica",
            "anio": "R1",
            "bloque": 5,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Enfermedad ulcerosa péptica (AINEs y H. pylori con terapia cuádruple con bismuto), ERGE y signos de alarma, algoritmo en 2 pasos de Clostridioides difficile y clasificación fisiopatológica de la diarrea.",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 67 años hospitalizado por neumonía tratada con ceftriaxona desarrolla 6 evacuaciones líquidas fétidas al día, leucocitos de 18,400/mm³ y creatinina de 1.9 mg/dL: ¿qué estrategia diagnóstica en 2 pasos confirmará Clostridioides difficile y cuál es el tratamiento de primera línea?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La enfermedad ácido-péptica, el reflujo gastroesofágico (ERGE) y la diarrea aguda o crónica son motivos diarios de consulta e interconsulta en Medicina Interna. Los errores clásicos cuestan caro: indicar terapia triple con claritromicina en México pese a resistencia >15 %, mantener IBP indefinidamente sin indicación, omitir signos de alarma esofágicos, tratar *Clostridioides difficile* con metronidazol obsoleto o estudiar heces formadas. Dominar los algoritmos vigentes garantiza un manejo racional y seguro.",
                "secciones": [
                    {
                        "titulo": "Enfermedad ulcerosa péptica: fisiopatología, AINEs y diferenciación clínica",
                        "rotulos": [
                            "Desequilibrio ácido-defensa mucosa",
                            "Úlcera duodenal frente a gástrica",
                            "Lesión por AINEs y profilaxis",
                            "Complicaciones agudas de la úlcera",
                            "Estudio endoscópico y control gástrico",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Localización anatómica de las úlceras gástricas y duodenales, mecanismos de agresión mucosa y sitios frecuentes de hemorragia o perforación.",
                        ),
                        "puntos": [
                            "La enfermedad ulcerosa péptica (EUP) es una solución de continuidad mucosa que rebasa la muscularis mucosae por desequilibrio entre ácido/pepsina y barrera mucosa (moco, bicarbonato y prostaglandinas). *Helicobacter pylori* y los AINEs o aspirina causan más del 90 % de los casos.",
                            "La úlcera duodenal produce dolor epigástrico urente en ayuno o 2–3 horas tras comer, a menudo nocturno, que alivia con alimento o antiácidos por vaciamiento del ácido duodenal; la úlcera gástrica suele empeorar inmediatamente tras comer y acompañarse de náuseas, saciedad precoz o pérdida ponderal, aunque la presentación clínica aislada no basta para distinguirlas con certeza sin endoscopía.",
                            "Los AINEs lesionan la mucosa por toxicidad tópica directa y por inhibición sistémica de la ciclooxigenasa-1 (COX-1), disminuyendo las prostaglandinas protectoras del flujo mucoso y la secreción de bicarbonato. En usuarios de alto riesgo (antecedente de úlcera complicada, edad >65 años, uso simultáneo de anticoagulantes, doble antiagregación o corticosteroides) es obligatoria la gastroprotección continua con IBP y la búsqueda y erradicación de *H. pylori*.",
                            "Sus cuatro complicaciones agudas son hemorragia digestiva (la más común), perforación libre (dolor transfictivo, abdomen en tabla y neumoperitoneo), penetración pancreática y estenosis pilórica con vómito tardío y alcalosis hipoclorémica.",
                            "Toda úlcera gástrica requiere biopsias de bordes para descartar adenocarcinoma y endoscopía de control a las 8–12 semanas para confirmar cicatrización; las úlceras duodenales no complicadas rara vez son malignas y no requieren seguimiento rutinario.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico y erradicación de Helicobacter pylori en México",
                        "rotulos": [
                            "Indicaciones de prueba y tratamiento",
                            "Pruebas no invasivas y lavado de IBP",
                            "Por qué evitar la serología IgG",
                            "Terapia cuádruple con bismuto 14 días",
                            "Confirmación obligatoria de erradicación",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-peptica-diarrea",
                            "Algoritmo diagnóstico no invasivo sin IBP y esquema cuádruple con bismuto de primera línea para Helicobacter pylori.",
                        ),
                        "puntos": [
                            "Indicaciones de búsqueda y erradicación de *H. pylori*: úlcera péptica activa o previa, linfoma MALT de bajo grado, dispepsia no investigada en <60 años sin alarmas, anemia ferropénica inexplicable, púrpura trombocitopénica inmune, antecedente familiar de cáncer gástrico e inicio de AINEs crónicos.",
                            "Las pruebas no invasivas de elección para infección activa son la prueba de aliento con urea 13C y el antígeno monoclonal fecal (sensibilidad y especificidad >95 %). Regla indispensable: suspender IBP al menos 2 semanas y antibióticos o bismuto 4 semanas antes para evitar falsos negativos.",
                            "La serología IgG contra *H. pylori* no distingue infección activa de exposición pasada, permanece positiva años después de curar y nunca sirve para verificar erradicación.",
                            "En México la resistencia primaria a claritromicina supera el 15 %, por lo que ACG 2024 y Maastricht VI contraindican la triple terapia empírica con claritromicina. La primera línea empírica es la terapia cuádruple con bismuto por 14 días: IBP c/12 h + bismuto + tetraciclina 500 mg c/6 h + metronidazol 500 mg c/8 h (o esquemas con vonoprazán según disponibilidad).",
                            "Confirma SIEMPRE la erradicación mediante prueba de aliento o antígeno fecal al menos 4 semanas después de finalizar los antibióticos y tras 2 semanas sin IBP.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 42 años con dispepsia no complicada toma omeprazol 20 mg diarios desde hace un mes y solicita una prueba de antígeno fecal para H. pylori mañana mismo. ¿Qué indicación le das y qué esquema iniciarías si resulta positiva en México?",
                            "respuesta": "Debe suspender el omeprazol al menos 2 semanas antes de recolectar la muestra (puede usar antiácidos o famotidina hasta 48 h antes si requiere alivio) para evitar falsos negativos. Si resulta positiva, el esquema empírico de primera línea en México es la terapia cuádruple con bismuto por 14 días (IBP c/12 h + bismuto + tetraciclina + metronidazol).",
                        },
                    },
                    {
                        "titulo": "ERGE, signos de alarma, esófago de Barrett y uso racional de IBP",
                        "rotulos": [
                            "Diagnóstico clínico y prueba con IBP",
                            "Signos de alarma para endoscopía",
                            "Esófago de Barrett y vigilancia",
                            "Uso racional y desprescripción de IBP",
                            "Indicaciones de IBP a largo plazo",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-peptica-diarrea",
                            "Criterios de endoscopía temprana en ERGE, diagnóstico de esófago de Barrett y estrategia de desprescripción segura de IBP.",
                        ),
                        "puntos": [
                            "La ERGE se diagnostica clínicamente en menores de 60 años con pirosis y regurgitación sin signos de alarma, indicando prueba terapéutica con IBP una vez al día durante 8 semanas (30–60 min antes del desayuno) más pérdida de peso, elevación de cabecera y cena >=3 horas antes de acostarse.",
                            "Los signos de alarma que exigen endoscopía temprana sin demora son disfagia progresiva, odinofagia, pérdida de peso involuntaria, hemorragia digestiva, anemia ferropénica, vómito persistente, masa epigástrica o inicio de síntomas en >60 años.",
                            "El esófago de Barrett consiste en metaplasia intestinal especializada (epitelio columnar con células caliciformes) en el esófago distal por reflujo crónico; se pesquisa en varones >50 años con ERGE >5 años y factores de riesgo (obesidad, tabaquismo), requiriendo IBP continuo y vigilancia endoscópica.",
                            "Tras 8 semanas de respuesta en ERGE no erosiva o esofagitis leve (LA A–B), reduce el IBP a dosis mínima eficaz o suspende progresivamente para evitar riesgos del uso crónico injustificado: infección por *C. difficile*, hipomagnesemia, déficit de vitamina B12, nefritis intersticial aguda y fracturas.",
                            "Mantén IBP indefinidamente solo con indicación formal: esofagitis erosiva grave (LA C–D), esófago de Barrett, estenosis péptica, síndrome de Zollinger-Ellison o profilaxis de sangrado de alto riesgo con AINEs/doble antiagregación.",
                        ],
                    },
                    {
                        "titulo": "Infección por Clostridioides difficile: diagnóstico en dos pasos y terapia actual",
                        "rotulos": [
                            "Factores de riesgo y selección de muestra",
                            "Algoritmo diagnóstico en dos pasos",
                            "Clasificación de gravedad y fulminante",
                            "Primera línea: vancomicina o fidaxomicina",
                            "Manejo fulminante y control de esporas",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-peptica-diarrea",
                            "Algoritmo diagnóstico en dos pasos (GDH/toxina/PCR) y terapia estratificada por gravedad en infección por Clostridioides difficile.",
                        ),
                        "puntos": [
                            "*Clostridioides difficile* es la causa líder de diarrea nosocomial tras antibióticos (clindamicina, fluoroquinolonas, cefalosporinas de 3ª generación, carbapenémicos) e IBP. Analiza SOLO heces no formadas (>=3 líquidas en 24 h, Bristol 6–7) sin laxantes recientes, y nunca pidas prueba de curación.",
                            "El algoritmo diagnóstico en dos pasos recomendado por IDSA/SHEA y ACG evita confundir colonización asintomática con infección productora de toxinas: combina un tamizaje de alta sensibilidad con glutamato deshidrogenasa (GDH) o prueba de amplificación de ácidos nucleicos (NAAT/PCR) junto con inmunoensayo enzimático (EIA) para toxinas A y B. GDH+/Toxina+ confirma enfermedad activa; un resultado discordante (GDH+/Toxina−) requiere arbitraje mediante NAAT/PCR interpretado estrictamente junto con la gravedad clínica del paciente.",
                            "Clasifica la gravedad al diagnóstico para definir monitoreo y esquema: no grave (leucocitos <15,000/mm³ y creatinina <1.5 mg/dL), grave (leucocitos >=15,000/mm³ o creatinina >1.5 mg/dL) y fulminante (hipotensión o choque séptico, íleo paralítico o megacolon tóxico). Suspende de inmediato el antibiótico desencadenante y los IBP innecesarios siempre que sea clínicamente viable.",
                            "En episodio inicial no grave o grave, la primera línea es vancomicina 125 mg VO c/6 h o fidaxomicina 200 mg VO c/12 h por 10 días (preferida por menor recurrencia donde haya acceso). NO uses metronidazol de primera línea salvo indisponibilidad absoluta en enfermedad no grave.",
                            "En colitis fulminante indica vancomicina 500 mg VO/SNG c/6 h (+ enema rectal si íleo) MÁS metronidazol 500 mg IV c/8 h y valoración quirúrgica. Aplica aislamiento de contacto e higiene con agua y jabón (el alcohol gel no destruye esporas).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 71 años en piso presenta 5 evacuaciones líquidas tras 7 días de ciprofloxacino. La prueba rápida reporta GDH positivo y toxina EIA positiva; sus leucocitos son 12,400/mm³, creatinina 1.1 mg/dL y está normotenso. ¿Cuál es el esquema antibiótico correcto y qué medida de higiene es indispensable?",
                            "respuesta": "Se trata de una infección por C. difficile no grave confirmada. El tratamiento de primera línea es vancomicina 125 mg VO cada 6 horas (o fidaxomicina 200 mg VO c/12 h) durante 10 días —no metronidazol—, suspender ciprofloxacino si es posible, aislamiento de contacto y lavado de manos con agua y jabón (el alcohol gel no destruye esporas).",
                        },
                    },
                    {
                        "titulo": "Abordaje clínico de la diarrea aguda en adultos",
                        "rotulos": [
                            "Definiciones temporales y etiología",
                            "Rehidratación: pilar terapéutico",
                            "Cuándo solicitar estudios microbiológicos",
                            "Antibióticos empíricos selectivos",
                            "Antidiarreicos: cuándo están contraindicados",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-peptica-diarrea",
                            "Criterios de estudio diagnóstico, hidratación oral/IV y uso selectivo de antimicrobianos en diarrea aguda.",
                        ),
                        "puntos": [
                            "Por su duración, la diarrea (>=3 evacuaciones disminuidas de consistencia en 24 horas) se clasifica en aguda (<14 días), persistente (14 a 29 días) y crónica (>=4 semanas). Más del 80 % de los episodios agudos en adultos inmunocompetentes en la comunidad son de origen viral (norovirus, rotavirus) o toxinfecciones autolimitadas que resuelven en 3 a 5 días.",
                            "La prioridad terapéutica absoluta en toda diarrea aguda es prevenir y corregir la deshidratación y los desequilibrios hidroelectrolíticos: en cuadros leves a moderados indica soluciones de rehidratación oral de baja osmolaridad (como Vida Suero Oral) a libre demanda; reserva cristaloides intravenosos (Ringer lactato o NaCl 0.9 %) para hipovolemia grave, choque, vómito incoercible o alteración del estado mental.",
                            "No solicites coprocultivos ni paneles moleculares de rutina en diarrea acuosa leve de pocos días. Reserva el estudio microbiológico (coprocultivo, PCR múltiple, parasitoscopía si >7 días) para pacientes con fiebre >38.5 °C, disentería (sangre o moco franco), dolor abdominal intenso, deshidratación grave que exige hospitalización, duración mayor de 7 días, edad >70 años, inmunocompromiso o brote hospitalario.",
                            "El uso indiscriminado de antibióticos en diarrea aguda comunitaria incrementa resistencia y riesgo de *C. difficile*, y está formalmente contraindicado si se sospecha *E. coli* productora de toxina Shiga (STEC) por riesgo de precipitar síndrome hemolítico urémico. Limita la terapia empírica (usualmente azitromicina por creciente resistencia de *Campylobacter* y *Shigella* a fluoroquinolonas) a diarrea disentérica febril grave, sepsis, diarrea del viajero severa o huésped inmunocomprometido.",
                            "Los agentes antimotilidad como la loperamida pueden emplearse por periodos breves para alivio sintomático en diarrea acuosa leve sin fiebre, pero están contraindicados en presencia de fiebre elevada, sangre en heces o sospecha de colitis por *C. difficile* debido al riesgo de prolongar el aclaramiento del patógeno y precipitar megacolon tóxico.",
                        ],
                    },
                    {
                        "titulo": "Abordaje fisiopatológico de la diarrea crónica (>=4 semanas)",
                        "rotulos": [
                            "Clasificación en cuatro mecanismos",
                            "Diarrea osmótica y brecha osmolar",
                            "Diarrea secretora: causas clave",
                            "Diarrea inflamatoria y calprotectina",
                            "Esteatorrea: celíaca y páncreas exocrino",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "Relación anatomofuncional entre páncreas exocrino, mucosa duodenal e intestino en los síndromes de malabsorción y esteatorrea.",
                        ),
                        "puntos": [
                            "Cuando la diarrea persiste cuatro semanas o más, las causas infecciosas ceden protagonismo frente a mecanismos no infecciosos (salvo parásitos como *Giardia* o *Cryptosporidium* en inmunosuprimidos). Ordenar el abordaje según cuatro patrones fisiopatológicos —osmótica, secretora, inflamatoria y esteatorreica— evita estudios dispersos y acelera el diagnóstico.",
                            "La diarrea osmótica ocurre por solutos no absorbibles en la luz intestinal que arrastran agua (intolerancia a la lactosa, sorbitol, fructosa, laxantes con magnesio). Su sello clínico es que cede drásticamente con el ayuno y presenta una brecha osmolar fecal elevada (>100–125 mOsm/kg, calculada como 290 − 2 × [Na+ fecal + K+ fecal]).",
                            "La diarrea secretora se debe a secreción activa de electrolitos o inhibición de su absorción, produciendo evacuaciones acuosas abundantes (>1 L/día) que persisten incluso durante el ayuno y despiertan al paciente de noche, con brecha osmolar fecal baja (<50 mOsm/kg). Sus causas incluyen colitis microscópica (típica en mujeres mayores usuarias de AINEs, IBP o ISRS; diagnóstico por biopsias colónicas en mucosa macroscópicamente normal), diarrea por ácidos biliares (poscolecistectomía o resección ileal), medicamentos y tumores neuroendocrinos raros.",
                            "La diarrea inflamatoria cursa con heces frecuentes de menor volumen acompañadas de sangre, moco, tenesmo, fiebre o pérdida de peso, elevando marcadores fecales de inflamación como la calprotectina fecal (o lactoferrina). Sus principales etiologías son la enfermedad inflamatoria intestinal (colitis ulcerosa y enfermedad de Crohn), colitis infecciosas invasivas, enteritis por radiación, colitis isquémica y neoplasias colorrectales, obligando a valoración endoscópica con biopsias.",
                            "La diarrea por malabsorción o esteatorrea se manifiesta con heces voluminosas, pálidas, fétidas, grasosas y difíciles de drenar en el inodoro, junto con pérdida ponderal y deficiencias de vitaminas liposolubles (A, D, E, K), hierro o B12. Sus dos grandes causas para el R1 son la enfermedad celíaca (tamizaje serológico con anticuerpos anti-transglutaminasa tisular IgA más IgA sérica total mientras el paciente consume gluten) y la insuficiencia pancreática exocrina (confirmada con elastasa fecal-1 disminuida <200 mcg/g).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Claves diferenciales de la diarrea crónica por mecanismo",
                    "columnas": [
                        "Patrón",
                        "Respuesta al ayuno / Brecha osmolar",
                        "Hallazgos clave en laboratorio",
                        "Causas principales a investigar",
                    ],
                    "filas": [
                        [
                            "Osmótica",
                            "Cede con el ayuno · Brecha >100–125 mOsm/kg",
                            "pH fecal ácido si malabsorción de carbohidratos",
                            "Intolerancia a lactosa, edulcorantes (sorbitol), laxantes con Mg",
                        ],
                        [
                            "Secretora",
                            "Persiste en ayuno (nocturna) · Brecha <50 mOsm/kg",
                            "Electrolitos fecales elevados; calprotectina normal",
                            "Colitis microscópica, ácidos biliares, fármacos, neuroendocrinos",
                        ],
                        [
                            "Inflamatoria",
                            "No cede por completo; volumen menor con sangre/moco",
                            "Calprotectina fecal elevada, PCR/VSG altas, anemia",
                            "EII (Crohn/CUCI), infecciones invasivas, colitis isquémica, cáncer",
                        ],
                        [
                            "Esteatorrea / Malabsorción",
                            "Mejora al suspender grasas; heces grasosas flotantes",
                            "Anti-tTG IgA + IgA total; elastasa fecal-1 <200 mcg/g",
                            "Enfermedad celíaca, pancreatitis crónica (IPE), giardiasis, SIBO",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Disfagia progresiva, pérdida ponderal involuntaria, anemia ferropénica o inicio de dispepsia/ERGE en >60 años: endoscopía temprana obligatoria, nunca ensayo empírico prolongado con IBP.",
                    "Diarrea nosocomial con leucocitos >=15,000/mm³, creatinina >1.5 mg/dL, hipotensión o distensión abdominal: sospechar C. difficile grave o fulminante e iniciar manejo inmediato.",
                    "Prescribir loperamida en diarrea con fiebre alta o sangre en heces: riesgo de megacolon tóxico y bacteriemia.",
                    "Omitir biopsias de control en una úlcera gástrica: riesgo de retrasar el diagnóstico de cáncer gástrico ulcerado.",
                ],
                "perlas": [
                    "Suspende IBP 2 semanas y antibióticos/bismuto 4 semanas antes de realizar prueba de aliento o antígeno fecal para H. pylori, o tendrás falsos negativos.",
                    "En México, la terapia cuádruple con bismuto por 14 días sustituye a la vieja triple terapia con claritromicina por alta resistencia primaria.",
                    "Para C. difficile, solicita estudio únicamente en heces líquidas y usa vancomicina VO o fidaxomicina como primera línea; el metronidazol solo se combina IV en cuadros fulminantes.",
                    "Una brecha osmolar fecal >100 mOsm/kg que cede en ayuno define diarrea osmótica, mientras que una calprotectina fecal elevada orienta de inmediato a diarrea inflamatoria.",
                ],
            },
            "guion": {
                "entrada": "Continuamos en nuestro bloque de Gastroenterología R1 integrando cuatro motivos de consulta e interconsulta que verás todos los días: la enfermedad ulcerosa péptica, el reflujo gastroesofágico, la colitis por Clostridioides difficile y el estudio racional de la diarrea aguda y crónica.",
                "puentes": [
                    "Empecemos revisando la fisiopatología de la úlcera péptica, cómo distinguir úlcera duodenal de gástrica y por qué las úlceras gástricas siempre obligan a descartar malignidad.",
                    "Ahora resolvamos las dos trampas más frecuentes en Helicobacter pylori: cómo evitar falsos negativos al pedir pruebas no invasivas y por qué en México debemos elegir terapia cuádruple con bismuto por catorce días.",
                    "Pasemos al reflujo gastroesofágico: cuándo hacer prueba terapéutica con IBP, qué signos de alarma exigen endoscopía temprana y cómo desprescribir IBP sin poner en riesgo al paciente.",
                    "En el hospital, la gran amenaza diarreica es Clostridioides difficile. Revisemos su algoritmo diagnóstico en dos pasos y el cambio definitivo hacia vancomicina o fidaxomicina de primera línea.",
                    "A continuación ordenemos el abordaje de la diarrea aguda comunitaria: hidratación como prioridad, indicaciones precisas de coprocultivo y cuándo evitar antibióticos y loperamida.",
                    "Cerraremos con el método fisiopatológico para desglosar cualquier diarrea crónica en cuatro mecanismos claros: osmótica, secretora, inflamatoria y esteatorrea.",
                ],
                "cierre": "Si recuerdas suspender los IBP antes de buscar H. pylori, usar terapia cuádruple en México, identificar signos de alarma en ERGE, confirmar C. difficile solo en heces líquidas con tratamiento de primera línea y clasificar la diarrea crónica por mecanismo, resolverás casi cualquier consulta gastrointestinal de primer año con solidez.",
            },
            "guias": [
                {
                    "nombre": "ACG Clinical Guideline: Treatment of Helicobacter pylori Infection (Chey et al., Am J Gastroenterol)",
                    "anio": 2024,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/39626064/",
                },
                {
                    "nombre": "ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease (Katz et al., Am J Gastroenterol)",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/34807007/",
                },
                {
                    "nombre": "IDSA/SHEA Focused Update Guidelines on Management of Clostridioides difficile Infection in Adults (Johnson et al., Clin Infect Dis)",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/34164674/",
                },
                {
                    "nombre": "AGA Clinical Practice Guidelines on the Laboratory Evaluation of Functional Diarrhea and Diarrhea-Predominant IBS (Smalley et al., Gastroenterology)",
                    "anio": 2019,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/31302098/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Cuánto tiempo deben suspenderse los IBP y los antibióticos antes de una prueba de aliento o antígeno fecal para H. pylori?",
                    "Suspender IBP al menos 2 semanas antes y antibióticos o compuestos de bismuto al menos 4 semanas antes para evitar falsos negativos.",
                ),
                card(
                    "¿Cuál es el esquema empírico de primera línea para erradicar H. pylori en México (resistencia a claritromicina >15 %)?",
                    "Terapia cuádruple con bismuto por 14 días: IBP c/12 h + bismuto + tetraciclina 500 mg c/6 h + metronidazol 500 mg c/8 h.",
                ),
                card(
                    "¿Por qué la serología IgG NO sirve para confirmar la erradicación de H. pylori?",
                    "Porque los anticuerpos IgG permanecen positivos durante años tras la curación y no distinguen infección activa de exposición pasada.",
                ),
                card(
                    "¿Qué diferencia obliga a tomar biopsias y realizar endoscopía de control en una úlcera gástrica frente a una duodenal?",
                    "La úlcera gástrica puede ser manifestación de adenocarcinoma gástrico, por lo que requiere biopsias de bordes y confirmación de cicatrización a las 8–12 semanas.",
                ),
                card(
                    "¿Cuáles son los principales signos de alarma en ERGE que indican endoscopía temprana?",
                    "Disfagia progresiva, odinofagia, pérdida de peso involuntaria, hemorragia digestiva, anemia ferropénica, vómito persistente o inicio >60 años.",
                ),
                card(
                    "¿Cómo se define histológicamente el esófago de Barrett?",
                    "Reemplazo del epitelio escamoso esofágico distal por epitelio columnar con metaplasia intestinal especializada (presencia de células caliciformes).",
                ),
                card(
                    "¿Qué requisito preanalítico es indispensable antes de enviar heces para estudio de Clostridioides difficile?",
                    "Solo analizar heces líquidas o no formadas (>=3 evacuaciones Bristol 6–7 en 24 h) en pacientes sin laxantes recientes; nunca hacer prueba de curación.",
                ),
                card(
                    "¿En qué consiste el algoritmo diagnóstico en 2 pasos para Clostridioides difficile?",
                    "Tamizaje sensible con GDH (o NAAT) combinado con EIA para toxinas A/B; si GDH+ y toxina− se arbitra con PCR/NAAT junto con la clínica.",
                ),
                card(
                    "¿Cuál es el tratamiento antibiótico de primera línea para un primer episodio no grave o grave de C. difficile?",
                    "Vancomicina 125 mg VO cada 6 h por 10 días o fidaxomicina 200 mg VO cada 12 h por 10 días (NO metronidazol de primera línea).",
                ),
                card(
                    "¿Cuál es el esquema antibiótico en colitis fulminante por C. difficile (hipotensión, íleo o megacolon)?",
                    "Vancomicina 500 mg VO/SNG c/6 h (añadir enema rectal si hay íleo) MÁS metronidazol 500 mg IV c/8 h y valoración quirúrgica temprana.",
                ),
                card(
                    "¿Cómo se diferencia la diarrea osmótica de la secretora mediante ayuno y brecha osmolar fecal?",
                    "La osmótica cede con el ayuno y tiene brecha osmolar fecal >100–125 mOsm/kg; la secretora persiste en ayuno y tiene brecha <50 mOsm/kg.",
                ),
                card(
                    "¿Qué pruebas iniciales orientan las dos causas principales de esteatorrea crónica en Medicina Interna?",
                    "Anticuerpos anti-transglutaminasa tisular IgA + IgA total para enfermedad celíaca y elastasa fecal-1 (<200 mcg/g) para insuficiencia pancreática exocrina.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 49 años con úlcera duodenal diagnosticada por endoscopía en México requiere erradicación empírica de Helicobacter pylori. No es alérgico a medicamentos y no cuenta con cultivo ni pruebas moleculares de sensibilidad. ¿Qué esquema recomiendan las guías actuales?",
                    [
                        "Omeprazol + claritromicina + amoxicilina por 7 días",
                        "Terapia cuádruple con bismuto por 14 días (IBP c/12 h + bismuto + tetraciclina + metronidazol)",
                        "Omeprazol en monoterapia por 8 semanas seguido de serología IgG",
                        "Metronidazol + ciprofloxacino durante 5 días",
                    ],
                    1,
                    "En regiones con resistencia a claritromicina >15 % como México, la terapia cuádruple con bismuto durante 14 días es el régimen empírico de primera línea recomendado por ACG 2024 y Maastricht VI.",
                ),
                preg(
                    "Una paciente de 63 años acude por pirosis de 4 meses de evolución acompañada de disfagia progresiva a sólidos y pérdida de 6 kg de peso no intencionada. Su hemoglobina es 10.4 g/dL con VCM 74 fL. ¿Cuál es la conducta inmediata correcta?",
                    [
                        "Iniciar prueba terapéutica con omeprazol 20 mg diarios por 8 semanas y revalorar",
                        "Solicitar endoscopía digestiva alta de forma temprana",
                        "Indicar únicamente dieta antirreflujo y ranitidina por las noches",
                        "Realizar manometría esofágica antes de cualquier visualización endoscópica",
                    ],
                    1,
                    "La disfagia progresiva, la pérdida de peso, la anemia ferropénica y la edad >60 años son signos de alarma que exigen endoscopía alta temprana para descartar neoplasia esofagogástrica.",
                ),
                preg(
                    "Un paciente de 55 años terminó hace 10 días tratamiento de erradicación para H. pylori y sigue tomando pantoprazol 40 mg diarios. Desea saber hoy si ya se curó. ¿Qué debes indicarle?",
                    [
                        "Solicitar anticuerpos IgG séricos de inmediato",
                        "Hacer una prueba de antígeno fecal hoy mismo sin suspender el pantoprazol",
                        "Esperar al menos 4 semanas tras finalizar antibióticos y suspender pantoprazol al menos 2 semanas antes de realizar prueba de aliento o antígeno fecal",
                        "No se requiere confirmar erradicación en ningún paciente con úlcera péptica",
                    ],
                    2,
                    "La confirmación de erradicación requiere pruebas de infección activa (aliento 13C o antígeno fecal) >=4 semanas post-antibiótico y >=2 semanas sin IBP para evitar falsos negativos.",
                ),
                preg(
                    "Un paciente de 74 años hospitalizado por fractura de cadera que recibió clindamicina presenta 8 evacuaciones líquidas al día, temperatura 38.2 °C, PA 82/50 mmHg, distensión abdominal con íleo en la radiografía, leucocitos 24,000/mm³ y creatinina 2.3 mg/dL. El panel de C. difficile es GDH+/Toxina+. ¿Cuál es el tratamiento indicado?",
                    [
                        "Metronidazol 500 mg VO cada 8 horas en monoterapia",
                        "Vancomicina 125 mg IV cada 6 horas",
                        "Loperamida 4 mg inicial y observación en piso",
                        "Vancomicina 500 mg VO/SNG c/6 h (+ enema rectal de vancomicina por íleo) MÁS metronidazol 500 mg IV c/8 h y valoración quirúrgica",
                    ],
                    3,
                    "La hipotensión y el íleo definen colitis fulminante por C. difficile; exige vancomicina oral a dosis alta (500 mg c/6 h) + enema rectal si hay íleo + metronidazol IV + interconsulta quirúrgica. Recuerda que la vancomicina IV no alcanza la luz colónica.",
                ),
                preg(
                    "Un interno solicita prueba de toxina para Clostridioides difficile a un paciente asintomático con heces formadas que terminó vancomicina oral hace 3 días para 'asegurarse de que ya está negativo antes del alta'. ¿Qué le explicas?",
                    [
                        "Es obligatorio comprobar toxina negativa antes de levantar el aislamiento y dar el alta",
                        "Nunca debe solicitarse prueba de C. difficile en heces formadas ni como prueba de curación porque las toxinas y el ADN pueden persistir positivos tras resolución clínica",
                        "Debe solicitarse solo si la albúmina sérica es menor de 3.0 g/dL",
                        "Se debe cambiar a metronidazol oral otros 14 días preventivamente",
                    ],
                    1,
                    "Las guías IDSA/SHEA prohíben realizar pruebas en heces formadas o como prueba de curación; la respuesta terapéutica en C. difficile es estrictamente clínica.",
                ),
                preg(
                    "Una mujer de 64 años con antecedente de colecistectomía y consumo crónico de sertralina y naproxeno consulta por 3 meses de diarrea acuosa abundante (6–8 veces/día) que continúa incluso cuando ayuna y la despierta por la noche. Su brecha osmolar fecal es de 32 mOsm/kg y la calprotectina fecal es normal. La colonoscopía se reporta macroscópicamente normal. ¿Qué paso diagnóstico es fundamental?",
                    [
                        "Tomar biopsias escalonadas de colon derecho e izquierdo para descartar colitis microscópica",
                        "Suspender todo estudio y diagnosticar síndrome de intestino irritable sin biopsias",
                        "Iniciar metronidazol empírico por 10 días",
                        "Realizar prueba de aliento con lactosa exclusivamente",
                    ],
                    0,
                    "La diarrea secretora crónica (persiste en ayuno, nocturna, brecha osmolar <50 mOsm/kg) en mujeres mayores usuarias de AINEs/ISRS/IBP con colonoscopía de aspecto normal es el cuadro clásico de colitis microscópica, que solo se diagnostica por histología.",
                ),
                preg(
                    "Un paciente de 38 años consulta por 6 meses de evacuaciones voluminosas, pálidas, aceitosas que flotan y dejan película grasa, pérdida de 8 kg, fatiga y anemia ferropénica. ¿Cuál par de estudios iniciales evalúa de forma más eficiente las dos causas principales de este patrón?",
                    [
                        "Serología IgG para H. pylori y calprotectina fecal",
                        "Anticuerpos anti-transglutaminasa tisular IgA + IgA sérica total y elastasa fecal-1",
                        "Brecha osmolar fecal y prueba de urea en aliento",
                        "Coprocultivo estándar y toxina de C. difficile",
                    ],
                    1,
                    "La esteatorrea orienta a malabsorción; sus dos etiologías principales en el adulto son enfermedad celíaca (anti-tTG IgA + IgA total) e insuficiencia pancreática exocrina (elastasa fecal-1).",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes tiene indicación formal de MANTENER terapia crónica indefinida con inhibidor de la bomba de protones y NO debe desprescribirse?",
                    [
                        "Un adulto de 35 años que tomó omeprazol 8 semanas por pirosis leve con endoscopía normal y está asintomático",
                        "Un paciente dado de alta de piso que recibió profilaxis de úlcera por estrés durante su estancia sin factores de riesgo ambulatorios",
                        "Un varón de 60 años con diagnóstico confirmado de esófago de Barrett y esofagitis previa Los Ángeles grado C",
                        "Una mujer de 29 años con dispepsia funcional que ya completó erradicación exitosa de H. pylori",
                    ],
                    2,
                    "El esófago de Barrett y la esofagitis erosiva grave (LA C o D) son indicaciones formales de supresión ácida continua a largo plazo.",
                ),
            ],
            "caso": {
                "titulo": "Diarrea nosocomial grave en piso de Medicina Interna",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en piso a una mujer de 69 años hospitalizada hace 9 días por neumonía adquirida en la comunidad tratada con ceftriaxona y claritromicina; además recibe omeprazol diario sin indicación clara. Desde ayer presenta 7 evacuaciones líquidas verdosas muy fétidas (Bristol 7), dolor abdominal tipo cólico y fiebre de 38.4 °C. Su PA es 104/64 mmHg, FC 106 lpm, leucocitos 17,800/mm³ y creatinina 1.8 mg/dL (basal 0.9). ¿Cuál es tu conducta diagnóstica y de aislamiento inmediata?",
                        "opciones": [
                            {
                                "t": "Instaurar aislamiento de contacto con higiene de manos con agua y jabón, recolectar muestra de heces líquidas para algoritmo en 2 pasos de C. difficile (GDH + toxinas A/B, arbitraje con PCR si discordante) y evaluar suspender antibióticos previos e IBP",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Correcto. Las heces no formadas tras antibióticos de amplio espectro en hospitalización ameritan algoritmo en 2 pasos, medidas de contacto con agua y jabón contra esporas y revisión de fármacos predisponentes.",
                            },
                            {
                                "t": "Indicar loperamida para frenar las evacuaciones, usar únicamente gel antibacterial al entrar a la habitación y solicitar coprocultivo convencional sin buscar C. difficile",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Triple error: la loperamida está contraindicada ante sospecha de colitis por C. difficile, el alcohol gel no inactiva esporas y un coprocultivo rutinario no detecta C. difficile.",
                            },
                            {
                                "t": "Esperar 5 días a ver si la diarrea cede sola antes de pedir estudios, porque ya terminó su esquema de neumonía",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Riesgoso. La leucocitosis >=15,000/mm³ y la creatinina >1.5 mg/dL ya indican una infección grave que puede progresar a colitis fulminante si se retrasa el diagnóstico y tratamiento.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El laboratorio reporta GDH positivo y toxinas A/B por EIA positivas. La paciente está normotensa (PA 108/68 mmHg tras hidratación IV), sin íleo ni distensión en la radiografía abdominal, pero mantiene leucocitos de 17,800/mm³ y creatinina de 1.8 mg/dL. ¿Qué esquema terapéutico de primera línea indicas?",
                        "opciones": [
                            {
                                "t": "Vancomicina 125 mg VO cada 6 horas durante 10 días (o fidaxomicina 200 mg VO c/12 h por 10 días si está disponible), hidratación IV y suspensión de omeprazol",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Exacto. Cumple criterios de enfermedad grave (leucocitos >=15,000 y Cr >1.5) sin criterios fulminantes; tanto vancomicina VO como fidaxomicina VO son primera línea y el retiro del IBP innecesario reduce recurrencia.",
                            },
                            {
                                "t": "Metronidazol 500 mg VO cada 8 horas por 10 días porque es su primer episodio",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto. El metronidazol oral dejó de ser primera línea en las guías IDSA/SHEA y ACG, y menos aún en enfermedad grave donde presenta alta tasa de falla terapéutica.",
                            },
                            {
                                "t": "Vancomicina 1 g IV cada 12 horas porque tiene creatinina elevada y diarrea grave",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error farmacológico clásico: la vancomicina intravenosa NO se excreta en concentraciones terapéuticas a la luz del colon y es completamente ineficaz contra C. difficile.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al décimo día de vancomicina oral la paciente lleva 4 días con evacuaciones formadas (Bristol 4), afebril, leucocitos de 7,600/mm³ y creatinina de 1.0 mg/dL. El médico residente rotante sugiere repetir la prueba de toxinas en heces antes del egreso para confirmar curación. ¿Qué respondes?",
                        "opciones": [
                            {
                                "t": "No solicitar prueba de curación; la resolución clínica completa con heces formadas confirma éxito terapéutico, dar de alta con educación sobre signos de recurrencia y evitar antibióticos o IBP innecesarios",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Correcto. Repetir pruebas tras la resolución clínica solo produce falsos positivos por excreción residual y lleva a sobretratamiento innecesario.",
                            },
                            {
                                "t": "Repetir PCR y toxina en heces formadas y prolongar vancomicina 14 días más si sale positiva",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto. Nunca se procesan heces formadas ni se realiza prueba de curación en C. difficile.",
                            },
                            {
                                "t": "Mantener omeprazol 40 mg diarios de por vida como protector gástrico por haber tomado antibióticos",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Contraproducente: el uso injustificado de IBP aumenta significativamente el riesgo de recurrencia de C. difficile.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con rigor basado en evidencia. Aplicaste el algoritmo en 2 pasos sobre heces líquidas, control de esporas con agua y jabón, terapia de primera línea para ICD grave y evitaste la trampa de la prueba de curación.",
                    },
                },
            },
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b5-pancreatitis-aguda",
            "titulo": "Pancreatitis aguda",
            "anio": "R1",
            "bloque": 5,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Criterios de Atlanta revisados, etiología en México (biliar, alcohol, hipertrigliceridemia), estratificación BISAP/Atlanta, reanimación hídrica moderada (WATERFALL), nutrición enteral temprana y CPRE selectiva.",
            "minutos": 18,
            "preguntaInicial": "Ingresa una paciente de 46 años con dolor epigástrico en cinturón de 8 horas, lipasa de 1,850 U/L, cálculos vesiculares en USG, afebril y bilirrubina normal: ¿requiere TC abdominal hoy, qué velocidad de Ringer lactato le indicas según el ensayo WATERFALL y cuándo debe operarse la vesícula?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La pancreatitis aguda es una de las causas más frecuentes de ingreso gastrointestinal en México y su manejo basado en evidencia ha cambiado radicalmente. Viejos dogmas —reanimación hídrica agresiva, prohibir morfina por supuesto espasmo de Oddi, ayuno estricto hasta normalizar lipasa, antibióticos profilácticos en necrosis o CPRE urgente sistemática— fueron refutados por ensayos clínicos aleatorizados. Dominar el enfoque actual (WATERFALL, nutrición enteral temprana y cirugía biliar oportuna) reduce directamente complicaciones y mortalidad.",
                "secciones": [
                    {
                        "titulo": "Criterios diagnósticos de Atlanta revisados y uso racional de imagen",
                        "rotulos": [
                            "Regla diagnóstica de 2 de 3",
                            "Características del dolor pancreático",
                            "Lipasa frente a amilasa sérica",
                            "Cuándo NO pedir tomografía al ingreso",
                            "Ventana ideal para TC contrastada",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "Anatomía pancreatobiliar, activación prematura de tripsinógeno acinar y vías de inflamación local y sistémica en pancreatitis aguda.",
                        ),
                        "puntos": [
                            "El diagnóstico de pancreatitis aguda se establece con los criterios de Atlanta revisados (2012), que exigen cumplir al menos DOS de los siguientes tres elementos: 1) dolor abdominal típico; 2) actividad de lipasa o amilasa sérica >=3 veces el límite superior normal (LSN); y 3) hallazgos característicos de pancreatitis aguda en tomografía contrastada, resonancia magnética o ultrasonido abdominal.",
                            "El dolor clásico es agudo, constante e intenso en epigastrio, irradiado en cinturón hacia la espalda, que empeora en decúbito supino y alivia al inclinarse hacia adelante, con náuseas y vómito.",
                            "La lipasa sérica supera a la amilasa por mayor sensibilidad, especificidad y vida media prolongada (7–14 días frente a 3–5 días). Su magnitud numérica NO predice gravedad y repetirla a diario no guía la dieta ni el alta.",
                            "Si el paciente ya cumple dolor típico y lipasa >=3× LSN al ingreso, NO solicites TC abdominal en las primeras 24–48 horas: irradia sin beneficio, expone a nefrotoxicidad y subestima necrosis (que tarda >=72 h en delimitarse).",
                            "La TC abdominal con contraste IV en fase pancreática se reserva para tres escenarios concretos: 1) duda diagnóstica al ingreso (p. ej., sospecha de isquemia mesentérica o perforación visceral con enzimas equívocas); 2) falta de mejoría clínica o deterioro progresivo tras 48 a 72 horas de hospitalización; y 3) caracterización de complicaciones locales (necrosis, colecciones líquidas o seudoquistes) a partir del cuarto o quinto día.",
                        ],
                    },
                    {
                        "titulo": "Etiologías principales en México y abordaje etiológico inicial",
                        "rotulos": [
                            "Etiología biliar: causa #1 en México",
                            "Pancreatitis alcohólica: causa #2",
                            "Hipertrigliceridemia grave (>1,000 mg/dL)",
                            "Fármacos, post-CPRE e hipercalcemia",
                            "Estudios etiológicos obligatorios al ingreso",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-via-biliar-ictericia",
                            "Obstrucción ampular por litiasis biliar en el conducto común biliopancreático: principal mecanismo de pancreatitis aguda en México.",
                        ),
                        "puntos": [
                            "En México, la etiología biliar (litiasis vesicular, microlitiasis o lodo biliar que migran y obstruyen transitoriamente la ámpula de Vater) ocupa el primer lugar (40–55 % de los casos), predominando en mujeres y en adultos con obesidad o síndrome metabólico. Una elevación temprana de ALT >=3× LSN (o >150 U/L) al ingreso tiene un valor predictivo positivo superior al 95 % para origen biliar.",
                            "El consumo crónico y excesivo de alcohol constituye la segunda causa más frecuente (25–30 %), predominando en varones; suele requerir varios años de consumo elevado (>50–80 g/día) y un porcentaje importante de estos pacientes ya presentan daño parenquimatoso subyacente de pancreatitis crónica que debuta con un brote agudo.",
                            "La hipertrigliceridemia es la tercera gran causa metabólica y resulta especialmente relevante en nuestra población con alta prevalencia de diabetes mellitus tipo 2 descontrolada y dislipidemia. Se considera etiología clara cuando los triglicéridos séricos superan 1,000 mg/dL (idealmente medidos al ingreso antes de días de ayuno); además de hidratación y analgesia, requiere infusión intravenosa de insulina regular (con dextrosa para prevenir hipoglucemia) para activar la lipoproteína lipasa y llevar triglicéridos <500 mg/dL, valorando plasmaféresis en cuadros graves con falla orgánica.",
                            "Otras causas que debes rastrear sistemáticamente son: medicamentos (azatioprina, 6-mercaptopurina, ácido valproico, didanosina, furosemida, tiazidas, L-asparaginasa, mesalazina y, raramente, agonistas GLP-1), post-CPRE (donde la indometacina rectal profiláctica reduce el riesgo), hipercalcemia (hiperparatiroidismo, malignidad), traumatismo abdominal, pancreatitis autoinmune (IgG4) y neoplasias pancreatobiliares en mayores de 40 años sin etiología evidente.",
                            "El paquete etiológico básico obligatorio al ingreso de todo paciente con pancreatitis aguda incluye historia detallada de alcohol y fármacos, ultrasonido abdominal de hígado y vías biliares (para detectar litiasis o dilatación biliar), pruebas de función hepática, perfil de lípidos con triglicéridos y calcio sérico corregido.",
                        ],
                    },
                    {
                        "titulo": "Estratificación de gravedad: clasificación de Atlanta revisada y puntaje BISAP",
                        "rotulos": [
                            "Tres categorías de Atlanta revisada",
                            "Falla orgánica: puntaje Marshall modificado",
                            "Escala BISAP en las primeras 24 horas",
                            "Marcadores dinámicos: BUN y hematocrito",
                            "Complicaciones locales antes y después de 4 sem",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-pancreatitis",
                            "Estratificación de gravedad en pancreatitis aguda mediante clasificación de Atlanta revisada, sistema Marshall y puntaje BISAP.",
                        ),
                        "puntos": [
                            "La clasificación de Atlanta revisada define tres grados de gravedad con impacto pronóstico directo: pancreatitis leve (80 % de los casos: sin falla orgánica ni complicaciones locales o sistémicas, mortalidad <1 %), moderadamente grave (falla orgánica transitoria que resuelve en <48 horas y/o complicaciones locales o exacerbación de comorbilidades, mortalidad ~2–5 %) y grave (falla orgánica PERSISTENTE por >48 horas, mortalidad del 20 al 40 %).",
                            "La falla orgánica se objetiva mediante el sistema de puntuación de Marshall modificado evaluando tres aparatos: respiratorio (PaO2/FiO2 <=300), renal (creatinina sérica >=1.9 mg/dL) y cardiovascular (presión arterial sistólica <90 mmHg que no responde a líquidos); una puntuación >=2 en cualquiera de estos tres sistemas define falla orgánica.",
                            "Para predecir riesgo desde las primeras 24 horas en urgencias, la escala BISAP es práctica, rápida y tan precisa como APACHE II sin requerir 48 horas como Ranson. Evalúa 5 variables (1 punto cada una): BUN >25 mg/dL, deterioro del estado mental (Impaired mental status, Glasgow <15), presencia de SIRS (>=2 criterios), edad >60 años y derrame Pleural en imagen; una puntuación BISAP >=3 predice con fuerza falla orgánica y mortalidad elevada.",
                            "Dos marcadores de laboratorio sencillos y dinámicos que debes vigilar al ingreso y a las 24 horas son el hematocrito (>44 % refleja hemoconcentración por fuga capilar al tercer espacio) y el nitrógeno ureico (BUN >20 mg/dL al ingreso o cualquier ascenso a las 24 horas se asocia con mayor riesgo de necrosis y muerte).",
                            "La clasificación morfológica también distingue pancreatitis edematosa intersticial frente a necrotizante, y colecciones agudas (<4 semanas: colección líquida peripancreática aguda o colección necrótica aguda, sin pared bien definida) frente a colecciones tardías (>=4 semanas: seudoquiste pancreático o necrosis encapsulada o 'walled-off necrosis', con pared inflamatoria madura).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años ingresa con pancreatitis aguda, FC 114 lpm, FR 24 rpm, leucocitos 16,200/mm³, BUN 29 mg/dL, consciente (Glasgow 15) y con derrame pleural izquierdo en la radiografía de tórax. ¿Cuál es su puntaje BISAP y qué significa si desarrolla creatinina de 2.4 mg/dL que persiste al tercer día?",
                            "respuesta": "Su puntaje BISAP es de 4 puntos (BUN >25, SIRS >=2, edad >60 y derrame pleural), lo cual indica alto riesgo de gravedad y mortalidad. Al presentar falla renal (Marshall >=2) que persiste más de 48 horas, se clasifica según Atlanta revisada como pancreatitis aguda GRAVE.",
                        },
                    },
                    {
                        "titulo": "Reanimación hídrica moderada (ensayo WATERFALL) y manejo analgésico",
                        "rotulos": [
                            "Cambio de paradigma: ensayo WATERFALL",
                            "Ringer lactato 1.5 mL/kg/h guiado por metas",
                            "Riesgos reales de la hidratación agresiva",
                            "Reevaluación hemodinámica cada 4–6 horas",
                            "Analgesia escalonada: opioides seguros",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-pancreatitis",
                            "Protocolo WATERFALL de hidratación moderada con Ringer lactato guiada por metas y esquema analgésico seguro.",
                        ),
                        "puntos": [
                            "Durante años se promovió la hidratación intravenosa agresiva en pancreatitis aguda, hasta que el ensayo clínico aleatorizado multicéntrico WATERFALL (de-Madaria et al., NEJM 2022) se detuvo prematuramente por seguridad: la reanimación agresiva (bolo 20 mL/kg + 3 mL/kg/h) triplicó la tasa de sobrecarga hídrica (20.5 % frente a 6.3 %) sin reducir el desarrollo de pancreatitis moderadamente grave o grave.",
                            "Con base en WATERFALL y la guía ACG 2024, el estándar actual es la reanimación hídrica MODERADA con cristaloides balanceados —preferentemente solución de Ringer lactato sobre NaCl 0.9 %, porque atenúa la acidosis metabólica hiperclorémica y reduce los niveles de PCR y SIRS— iniciando una infusión continua de 1.5 mL/kg/h, acompañada de un bolo inicial de 10 mL/kg ÚNICAMENTE si el paciente presenta datos clínicos de hipovolemia.",
                            "Sobrecargar de volumen a un paciente con pancreatitis desencadena edema pulmonar, insuficiencia respiratoria que obliga a intubación, síndrome compartimental abdominal e íleo intestinal prolongado, empeorando el pronóstico en especial en adultos mayores y pacientes con cardiopatía o enfermedad renal.",
                            "La fluidoterapia nunca debe dejarse 'en piloto automático': reevalúa el estado volémico cada 4 a 6 horas durante las primeras 24 a 48 horas ajustando la tasa según metas clínicas y bioquímicas claras (diuresis >0.5 mL/kg/h, descenso de frecuencia cardiaca, PAM >=65 mmHg, reducción de BUN y hematocrito), y suspende los líquidos intravenosos en cuanto el paciente tolere adecuadamente la vía oral.",
                            "El control efectivo del dolor es una prioridad humanitaria y fisiológica. Usa analgesia multimodal escalonada (paracetamol o metamizol/AINEs si función renal normal, escalando a opioides IV como buprenorfina, fentanilo, morfina o hidromorfona según intensidad). Desecha el viejo mito de que la morfina empeora la pancreatitis por espasmo del esfínter de Oddi: las revisiones sistemáticas confirman que los opioides son seguros, efectivos y no aumentan complicaciones pancreáticas.",
                        ],
                    },
                    {
                        "titulo": "Nutrición enteral temprana y política estricta de antibióticos",
                        "rotulos": [
                            "Alimentación oral precoz (<24–48 h)",
                            "Ventaja biológica de la vía enteral",
                            "Sonda nasogástrica frente a nasoyeyunal",
                            "NO antibióticos en necrosis estéril",
                            "Diagnóstico y manejo escalonado de infección",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-pancreatitis",
                            "Inicio temprano de dieta oral/enteral para proteger la barrera intestinal y manejo conservador de la necrosis pancreática estéril.",
                        ),
                        "puntos": [
                            "En pancreatitis aguda leve y moderada, inicia la alimentación oral temprana (dentro de las primeras 24 a 48 horas) en cuanto disminuya el dolor abdominal, cesen las náuseas o vómitos y el paciente tenga apetito. No es necesario esperar a que se normalice la lipasa ni empezar obligatoriamente con dieta líquida clara prolongada: una dieta sólida baja en grasas se tolera igual de bien y acorta la estancia hospitalaria.",
                            "La nutrición enteral precoz —a diferencia del ayuno prolongado o la nutrición parenteral total (NPT)— preserva la integridad de la barrera mucosa intestinal, evita la atrofia vellositaria y frena la traslocación bacteriana hacia el tejido pancreático necrótico, reduciendo significativamente la necrosis infectada, la falla orgánica y la mortalidad.",
                            "Si un paciente con pancreatitis moderadamente grave o grave no tolera la vía oral después de 48 a 72 horas (o hasta 3–5 días según evolución), inicia soporte nutricional por sonda enteral. Los ensayos aleatorizados demuestran que la sonda nasogástrica es tan segura y eficaz como la sonda nasoyeyunal, reservando la NPT exclusivamente para intolerancia enteral verdadera, íleo severo o síndrome compartimental abdominal.",
                            "Una de las reglas más firmes de Medicina Interna es NO administrar antibióticos profilácticos en pancreatitis aguda, incluso cuando la tomografía muestre necrosis pancreática extensa. La necrosis pancreática estéril produce fiebre y leucocitosis por respuesta inflamatoria sistémica pura; dar antibióticos profilácticos no reduce mortalidad y selecciona bacterias multirresistentes e infecciones fúngicas.",
                            "Inicia antimicrobianos únicamente si existe infección extrapancreática documentada (colangitis, neumonía, IVU) o sospecha firme de necrosis pancreática infectada —habitualmente a partir de la segunda a cuarta semana, con deterioro séptico o presencia de gas dentro de la necrosis en la TC—, eligiendo fármacos con alta penetración pancreática (carbapenémicos como meropenem/imipenem o quinolona/cefepima más metronidazol) y aplicando el enfoque escalonado ('step-up': antibióticos -> drenaje percutáneo o endoscópico diferido idealmente >=4 semanas -> necrosectomía mínimamente invasiva solo si falla).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hombre de 50 años con pancreatitis aguda necrotizante (40 % del parénquima) cursa su día 5 hospitalario con febrícula de 37.9 °C, leucocitos de 13,500/mm³, estabilidad hemodinámica y TC sin gas en la colección. ¿Debes iniciar meropenem profiláctico para evitar que la necrosis se infecte?",
                            "respuesta": "No. La fiebre leve y la leucocitosis en los primeros días responden a inflamación estéril. Las guías ACG e IAP/APA desaconsejan estrictamente los antibióticos profilácticos en necrosis estéril porque no previenen infección ni muerte y favorecen cepas resistentes y candidiasis.",
                        },
                    },
                    {
                        "titulo": "Cuándo indicar CPRE urgente y momento óptimo de la colecistectomía",
                        "rotulos": [
                            "CPRE urgente <24 h: SOLO colangitis/obstrucción",
                            "Evidencia del ensayo APEC sin colangitis",
                            "Estudio de vía biliar con CPRM/USE",
                            "Colecistectomía en la misma hospitalización",
                            "Manejo en biliar grave y prevención de recaída",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "Toma de decisiones intervencionistas en pancreatitis biliar: indicación selectiva de CPRE y prevención definitiva con colecistectomía.",
                        ),
                        "puntos": [
                            "La colangiopancreatografía retrógrada endoscópica (CPRE) urgente dentro de las primeras 24 horas está indicada ÚNICAMENTE en pacientes con pancreatitis biliar que presentan colangitis aguda concomitante (fiebre, ictericia/colestasis, deterioro infeccioso) u obstrucción biliar persistente demostrada.",
                            "En pacientes con pancreatitis aguda biliar —incluso predicha como grave— que NO tienen colangitis ni obstrucción biliar persistente, la CPRE urgente no aporta beneficios y expone a complicaciones del procedimiento: el ensayo multicéntrico APEC (Schepers et al., Lancet 2020) demostró que la CPRE temprana no redujo la mortalidad ni las complicaciones mayores frente al manejo conservador.",
                            "Si tras el cuadro agudo persiste duda sobre coledocolitiasis residual (elevación persistente de bilirrubina o fosfatasa alcalina, o dilatación del colédoco en ultrasonido) sin criterios de colangitis, utiliza primero un estudio no invasivo de alta precisión —colangiopancreatografía por resonancia magnética (CPRM) o ultrasonido endoscópico (USE)— antes de someter al paciente a una CPRE diagnóstica innecesaria.",
                            "En la pancreatitis aguda biliar LEVE, la colecistectomía laparoscópica debe realizarse durante la MISMA hospitalización índice una vez resuelto el episodio agudo (ensayo PONCHO, Lancet 2015). Diferir la cirugía para consulta externa eleva drásticamente el riesgo de reingreso por pancreatitis recurrente, cólico biliar o colangitis (15–20 % en las primeras semanas).",
                            "En cambio, en pancreatitis biliar moderadamente grave o grave con colecciones peripancreáticas o necrosis activa, la colecistectomía se difiere hasta que la inflamación local se resuelva o las colecciones se estabilicen (generalmente 6 semanas o más) para evitar complicaciones quirúrgicas e infección de las colecciones. En pancreatitis alcohólica o por triglicéridos, la intervención definitiva consiste en consejería intensiva de abstinencia y control estricto de lípidos y glucemia antes del egreso.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de decisiones clave en pancreatitis aguda",
                    "columnas": [
                        "Intervención",
                        "Conducta recomendada (Evidencia actual)",
                        "Error clásico a evitar",
                    ],
                    "filas": [
                        [
                            "Reanimación hídrica",
                            "Ringer lactato moderado 1.5 mL/kg/h (bolo 10 mL/kg solo si hipovolemia; WATERFALL)",
                            "Hidratación agresiva 3 mL/kg/h + bolo 20 mL/kg (causa sobrecarga pulmonar)",
                        ],
                        [
                            "Tomografía abdominal",
                            "No al ingreso si ya cumple 2 de 3; solicitar a las >=48–72 h si no mejora o duda diagnóstica",
                            "Pedir TC contrastada en urgencias a todo paciente con lipasa elevada",
                        ],
                        [
                            "Analgesia",
                            "Escalonada incluyendo opioides IV seguros (fentanilo, morfina, buprenorfina)",
                            "Negar opioides por el mito del espasmo del esfínter de Oddi",
                        ],
                        [
                            "Nutrición",
                            "Dieta oral temprana (<24–48 h) baja en grasas en cuanto tolere; sonda enteral si no tolera",
                            "Ayuno prolongado hasta normalizar lipasa o iniciar NPT de rutina",
                        ],
                        [
                            "Antibióticos y CPRE",
                            "NO profilaxis en necrosis estéril; CPRE <24 h SOLO si colangitis u obstrucción persistente",
                            "Iniciar carbapenémico preventivo o CPRE urgente en toda pancreatitis biliar",
                        ],
                        [
                            "Colecistectomía",
                            "Misma hospitalización en pancreatitis biliar leve (ensayo PONCHO)",
                            "Dar de alta con cita abierta a cirugía en 3–6 meses (recaída 15–20 %)",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Fiebre, escalofríos, ictericia progresiva o inestabilidad hemodinámica en pancreatitis biliar: sospechar colangitis aguda e indicar antibióticos IV y CPRE urgente en <24 horas.",
                    "Aumento del BUN o hematocrito >44 % a las 24 horas, taquipnea o oliguria: signos tempranos de evolución a falla orgánica persistente que exigen escalar monitoreo a UCI.",
                    "Disnea, estertores bibasales o caída de SpO2 durante la fluidoterapia: detener la sobrehidratación de inmediato (sobrecarga hídrica o SDRA).",
                    "Deterioro séptico tardío (>7–14 días) o burbujas de gas dentro de la necrosis pancreática en TC: sospechar necrosis infectada e iniciar antibiótico de penetración pancreática y abordaje step-up.",
                ],
                "perlas": [
                    "El ensayo WATERFALL consolidó la reanimación moderada con Ringer lactato a 1.5 mL/kg/h: hidrata el páncreas sin inundar el pulmón.",
                    "El nivel de lipasa diagnostica la pancreatitis (>=3× LSN), pero NO predice gravedad ni sirve para decidir cuándo dar de comer.",
                    "La falla orgánica persistente >48 horas (respiratoria, renal o cardiovascular en Marshall modificado) es lo que define la pancreatitis aguda grave en Atlanta.",
                    "En pancreatitis biliar leve, operar la vesícula durante el mismo internamiento evita hasta uno de cada cinco reingresos por complicaciones biliares.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema del bloque revisaremos la pancreatitis aguda, una patología donde la evidencia reciente ha derribado casi todos los mitos antiguos. Veremos cómo diagnosticarla con precisión, cómo estratificar la gravedad desde urgencias y cómo aplicar la reanimación hídrica moderada, la nutrición temprana y la cirugía oportuna.",
                "puentes": [
                    "Empecemos por los criterios diagnósticos de Atlanta revisados y por qué solicitar una tomografía demasiado pronto en urgencias suele perjudicar más de lo que ayuda.",
                    "Ahora analicemos las causas más frecuentes en México —con la litiasis biliar a la cabeza, seguida del alcohol y los triglicéridos mayores de mil— y qué estudios solicitar desde el ingreso.",
                    "Pasemos a la estratificación de gravedad: cómo distinguir pancreatitis leve, moderada y grave por falla orgánica persistente y cómo calcular el puntaje BISAP en la primera guardia.",
                    "Llegamos al mayor cambio terapéutico de los últimos años: la reanimación hídrica moderada con Ringer lactato demostrada por el ensayo WATERFALL y el manejo analgésico seguro con opioides.",
                    "Enseguida derribaremos dos dogmas clásicos: el ayuno prolongado y los antibióticos preventivos, revisando por qué la nutrición enteral temprana protege el intestino y cuándo tratar una necrosis.",
                    "Para cerrar, definiremos con claridad cuándo está indicada la CPRE de urgencia y por qué en la pancreatitis biliar leve la colecistectomía debe hacerse antes del egreso.",
                ],
                "cierre": "Recuerda las cinco columnas del manejo moderno de la pancreatitis aguda: diagnóstico 2 de 3 sin TC prematura, Ringer lactato moderado guiado por metas, analgesia sin miedo a opioides, alimentación enteral temprana sin antibióticos profilácticos y resolución biliar oportuna.",
            },
            "guias": [
                {
                    "nombre": "American College of Gastroenterology Guidelines: Management of Acute Pancreatitis (Tenner et al., Am J Gastroenterol)",
                    "anio": 2024,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/38857482/",
                },
                {
                    "nombre": "Aggressive or Moderate Fluid Resuscitation in Acute Pancreatitis — WATERFALL Trial (de-Madaria et al., N Engl J Med)",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/36103415/",
                },
                {
                    "nombre": "Classification of Acute Pancreatitis 2012: Revision of the Atlanta Classification (Banks et al., Gut)",
                    "anio": 2013,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/23100216/",
                },
                {
                    "nombre": "Urgent ERCP with Sphincterotomy versus Conservative Treatment in Predicted Severe Acute Gallstone Pancreatitis — APEC Trial (Schepers et al., Lancet)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32682482/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Cuáles son los 3 criterios de Atlanta revisados para diagnosticar pancreatitis aguda (requiere >=2)?",
                    "1) Dolor abdominal epigástrico típico irradiado en cinturón; 2) lipasa o amilasa >=3× LSN; 3) hallazgos característicos en imagen (TC, RM o USG).",
                ),
                card(
                    "¿Por qué NO debe solicitarse TC abdominal en urgencias si el paciente ya cumple dolor típico y lipasa >=3× LSN?",
                    "Porque el diagnóstico ya está confirmado y la necrosis pancreática tarda al menos 72 horas en delimitarse; hacerla precozmente expone a radiación y contraste innecesarios.",
                ),
                card(
                    "¿Cuáles son las tres causas principales de pancreatitis aguda en México?",
                    "1) Biliar (litiasis/microlitiasis, #1); 2) consumo crónico de alcohol (#2); 3) hipertrigliceridemia grave (>1,000 mg/dL).",
                ),
                card(
                    "¿Qué hallazgo de laboratorio al ingreso tiene un valor predictivo positivo >95 % para pancreatitis de origen biliar?",
                    "Una elevación temprana de ALT >=3 veces el límite superior normal (o >150 U/L) junto con ultrasonido vesicular positivo.",
                ),
                card(
                    "¿Qué define a la pancreatitis aguda GRAVE según la clasificación de Atlanta revisada?",
                    "La presencia de falla orgánica PERSISTENTE durante más de 48 horas (sistema de Marshall modificado >=2 en aparato respiratorio, renal o cardiovascular).",
                ),
                card(
                    "¿Qué cinco variables integran la escala pronóstica BISAP al ingreso?",
                    "BUN >25 mg/dL, deterioro del estado mental (Impaired mental status), SIRS (>=2 criterios), Edad >60 años y derrame Pleural (>=3 puntos = alto riesgo).",
                ),
                card(
                    "¿Cuál es el esquema de reanimación hídrica recomendado por el ensayo WATERFALL y la guía ACG 2024?",
                    "Reanimación MODERADA con Ringer lactato a 1.5 mL/kg/h, añadiendo un bolo de 10 mL/kg solo si existe hipovolemia clínica (evitar la pauta agresiva de 3 mL/kg/h).",
                ),
                card(
                    "¿Por qué se prefiere Ringer lactato sobre solución salina 0.9 % en pancreatitis aguda?",
                    "Porque reduce la acidosis metabólica hiperclorémica y disminuye la respuesta inflamatoria sistémica (SIRS y PCR) frente a solución salina isotónica.",
                ),
                card(
                    "¿Son seguros los opioides (morfina, fentanilo, buprenorfina) para tratar el dolor de la pancreatitis aguda?",
                    "Sí. Son seguros y eficaces; el antiguo temor a que la morfina empeore la pancreatitis por espasmo del esfínter de Oddi no tiene sustento clínico.",
                ),
                card(
                    "¿Cuándo debe iniciarse la alimentación oral o enteral en la pancreatitis aguda y por qué?",
                    "Tempranamente (<24–48 h) en cuanto disminuya el dolor y cedan náuseas/vómitos, sin esperar normalización de lipasa; protege la barrera intestinal y reduce infección.",
                ),
                card(
                    "¿Cuándo está indicada la CPRE urgente (<24 h) en pancreatitis aguda biliar?",
                    "SOLO cuando existe colangitis aguda concomitante u obstrucción biliar persistente demostrada; NO en pancreatitis biliar grave sin colangitis (ensayo APEC).",
                ),
                card(
                    "¿En qué momento debe realizarse la colecistectomía en una pancreatitis aguda biliar leve?",
                    "Durante la MISMA hospitalización índice una vez resuelto el cuadro agudo (ensayo PONCHO), para prevenir hasta 15–20 % de recurrencias biliares.",
                ),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 44 años llega a urgencias con dolor epigástrico intenso irradiado a espalda de 6 horas de evolución, vómito biliar y lipasa sérica de 2,400 U/L (LSN 60 U/L). Está normotensa y afebril. ¿Qué estudio de imagen está indicado en este momento?",
                    [
                        "Tomografía computarizada abdominal trifásica de urgencia inmediata",
                        "Ultrasonido abdominal de hígado y vías biliares para evaluar etiología biliar, difiriendo la TC salvo duda diagnóstica o falta de mejoría a las 48–72 horas",
                        "Colangiopancreatografía retrógrada endoscópica (CPRE) diagnóstica inmediata",
                        "Ningún estudio de imagen durante toda la hospitalización",
                    ],
                    1,
                    "Ya cumple 2 de 3 criterios de Atlanta (dolor típico + lipasa >=3× LSN). El USG al ingreso busca litiasis biliar (#1 en México), mientras que la TC precoz no aporta valor y subestima necrosis.",
                ),
                preg(
                    "De acuerdo con el ensayo clínico aleatorizado WATERFALL (NEJM 2022) y la guía ACG 2024, ¿cuál fue el principal hallazgo al comparar hidratación agresiva frente a hidratación moderada con Ringer lactato en pancreatitis aguda?",
                    [
                        "La hidratación agresiva redujo a la mitad la mortalidad y la necrosis pancreática",
                        "Ambas pautas tuvieron idéntica tasa de sobrecarga hídrica",
                        "La hidratación agresiva incrementó significativamente la sobrecarga hídrica sin disminuir la pancreatitis moderadamente grave o grave",
                        "La solución salina 0.9 % agresiva fue superior al Ringer lactato moderado",
                    ],
                    2,
                    "WATERFALL se detuvo anticipadamente porque la reanimación agresiva (bolo 20 mL/kg + 3 mL/kg/h) elevó la sobrecarga hídrica a 20.5 % frente a 6.3 % con pauta moderada (1.5 mL/kg/h), sin beneficio clínico.",
                ),
                preg(
                    "Un paciente de 52 años con pancreatitis aguda presenta al ingreso PaO2/FiO2 de 240 y creatinina de 2.2 mg/dL. Tras manejo en UCI, al cuarto día (96 horas) persiste con PaO2/FiO2 de 210 y creatinina de 2.6 mg/dL. ¿Cómo se clasifica según los criterios de Atlanta revisados?",
                    [
                        "Pancreatitis aguda leve",
                        "Pancreatitis aguda moderadamente grave",
                        "Pancreatitis aguda intersticial complicada",
                        "Pancreatitis aguda grave",
                    ],
                    3,
                    "La presencia de falla orgánica (Marshall modificado >=2) que persiste más de 48 horas define pancreatitis aguda grave en la clasificación de Atlanta revisada.",
                ),
                preg(
                    "Un varón de 39 años con diabetes tipo 2 mal controlada acude con pancreatitis aguda, suero lipémico y triglicéridos séricos de 2,850 mg/dL, glucemia de 310 mg/dL y sin cálculos en el ultrasonido. Además de Ringer lactato moderado y analgesia, ¿qué terapia dirigida está indicada para descender rápidamente los triglicéridos?",
                    [
                        "Infusión intravenosa de insulina regular con vigilancia de glucemia y potasio (añadiendo dextrosa cuando glucemia <200 mg/dL) para llevar triglicéridos <500 mg/dL",
                        "Suspender toda insulina y administrar solo atorvastatina vía oral",
                        "Colocar stent pancreático profiláctico por CPRE",
                        "Iniciar ceftriaxona más metronidazol profilácticos por 10 días",
                    ],
                    0,
                    "La hipertrigliceridemia >1,000 mg/dL desencadena pancreatitis; la insulina IV activa la lipoproteína lipasa degradando quilomicrones y reduciendo triglicéridos rápidamente hacia meta <500 mg/dL.",
                ),
                preg(
                    "Una paciente de 55 años con pancreatitis aguda biliar leve lleva 28 horas de hospitalización; el dolor epigástrico cedió casi por completo, no tiene náuseas y refiere hambre, aunque su lipasa de control sigue en 680 U/L. ¿Cuál es la conducta nutricional correcta?",
                    [
                        "Mantener ayuno estricto hasta que la lipasa sea menor de 60 U/L",
                        "Iniciar nutrición parenteral total por catéter venoso central",
                        "Iniciar vía oral temprana con dieta blanda baja en grasas según tolerancia, sin esperar normalización de lipasa",
                        "Colocar sonda nasoyeyunal guiada por endoscopía antes de probar vía oral",
                    ],
                    2,
                    "La alimentación oral temprana (<24–48 h) con dieta baja en grasas en cuanto ceden dolor y náuseas es segura, reduce estancia y no depende del valor de lipasa.",
                ),
                preg(
                    "Un paciente de 63 años ingresa por pancreatitis aguda biliar predicha como grave (BISAP 3) con cálculos en vesícula, sin dilatación del colédoco, bilirrubina total 1.3 mg/dL, afebril y hemocultivos negativos. ¿Cuál es la indicación respecto a la CPRE urgente?",
                    [
                        "Realizar CPRE urgente en menos de 24 horas en todo caso predicho como grave",
                        "NO realizar CPRE urgente porque no existe colangitis aguda ni obstrucción biliar persistente",
                        "Hacer CPRE urgente solo si la amilasa supera 1,500 U/L",
                        "Realizar esfinterotomía profiláctica y diferir la hidratación",
                    ],
                    1,
                    "El ensayo APEC y la guía ACG 2024 confirman que la CPRE urgente (<24 h) solo beneficia a pacientes con colangitis aguda u obstrucción biliar persistente.",
                ),
                preg(
                    "Al sexto día de hospitalización por pancreatitis aguda grave, una TC contrastada muestra necrosis del 35 % del cuerpo pancreático sin gas intralesional; el paciente está hemodinámicamente estable con temperatura de 37.8 °C y leucocitos de 13,000/mm³. ¿Qué conducta antimicrobiana debes tomar?",
                    [
                        "Iniciar imipenem IV profiláctico por 14 días para evitar infección de la necrosis",
                        "Administrar ciprofloxacino + metronidazol profilácticos por 7 días",
                        "NO iniciar antibióticos profilácticos en necrosis pancreática estéril y vigilar evolución clínica",
                        "Programar necrosectomía abierta de urgencia ese mismo día",
                    ],
                    2,
                    "Los antibióticos profilácticos no están indicados en necrosis pancreática estéril; tampoco se interviene quirúrgicamente de forma temprana una colección necrótica aguda no infectada.",
                ),
                preg(
                    "Una paciente de 48 años se recupera completamente al cuarto día de una pancreatitis aguda biliar leve; tolera dieta normal y sus pruebas hepáticas son normales. ¿Cuál es la recomendación basada en evidencia sobre su litiasis vesicular?",
                    [
                        "Programar colecistectomía laparoscópica durante esta misma hospitalización antes del alta",
                        "Diferir la colecistectomía 12 semanas de forma ambulatoria para evitar inflamación",
                        "Indicar ácido ursodesoxicólico por 6 meses en lugar de cirugía",
                        "Realizar únicamente observación sin cirugía si no vuelve a doler",
                    ],
                    0,
                    "El ensayo PONCHO demostró que la colecistectomía en la misma hospitalización índice en pancreatitis biliar leve reduce drásticamente las recurrencias y reingresos biliares sin incrementar complicaciones.",
                ),
            ],
            "caso": {
                "titulo": "Pancreatitis aguda biliar en la guardia de urgencias",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en urgencias a una mujer de 51 años (peso 70 kg) con 10 horas de dolor epigástrico severo irradiado en cinturón y vómitos. Está consciente, afebril (36.8 °C), PA 106/68 mmHg, FC 104 lpm, mucosas ligeramente secas. Lipasa 2,150 U/L (LSN 60), ALT 240 U/L, bilirrubina total 1.2 mg/dL, BUN 19 mg/dL, hematocrito 43 %, triglicéridos 165 mg/dL. El ultrasonido en urgencias muestra múltiples litos vesiculares sin dilatación del colédoco. ¿Cuál es tu orden inicial de líquidos, analgesia e imagen?",
                        "opciones": [
                            {
                                "t": "Ringer lactato moderado: bolo 10 mL/kg (700 mL) por datos leves de hipovolemia seguido de 1.5 mL/kg/h (~105 mL/h), analgesia escalonada incluyendo opioide IV si requiere y NO pedir TC abdominal hoy",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Perfecto. Aplicaste el protocolo WATERFALL de reanimación moderada con Ringer lactato, analgesia eficaz sin temores infundados a opioides y evitaste una TC innecesaria en las primeras 24 horas.",
                            },
                            {
                                "t": "Solución salina 0.9 % bolo de 2,000 mL seguida de 250 mL/h, prohibir opioides y solicitar TC abdominal contrastada inmediata",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Triple error contra la evidencia actual: la pauta agresiva con NaCl 0.9 % aumenta acidosis y sobrecarga hídrica, los opioides son seguros y la TC precoz no está indicada al cumplirse ya 2 criterios de Atlanta.",
                            },
                            {
                                "t": "Solicitar CPRE urgente en menos de 12 horas por tener ALT de 240 U/L y litos vesiculares",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. La ALT elevada confirma origen biliar, pero sin colangitis (afebril) ni obstrucción persistente del colédoco la CPRE urgente no mejora desenlaces.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "A las 30 horas de hospitalización, la paciente está hemodinámicamente estable (FC 78 lpm, diuresis 60 mL/h, BUN 13 mg/dL), el dolor epigástrico bajó a 2/10, no tiene náuseas y refiere apetito. Su lipasa de control en la mañana sigue en 520 U/L. ¿Cuál es el siguiente paso?",
                        "opciones": [
                            {
                                "t": "Iniciar dieta oral temprana baja en grasas según tolerancia, suspender gradualmente líquidos IV y solicitar interconsulta a Cirugía General para planear colecistectomía",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente. La nutrición enteral temprana (<48 h) en cuanto cede el dolor acelera la recuperación y protege la barrera mucosa sin esperar a que normalice la lipasa.",
                            },
                            {
                                "t": "Mantener en ayuno absoluto otros 3 días hasta que la lipasa descienda por debajo de 60 U/L",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error clásico. El ayuno prolongado guiado por lipasa prolonga la estancia y favorece traslocación bacteriana.",
                            },
                            {
                                "t": "Iniciar ceftriaxona profiláctica porque la lipasa sigue elevada al segundo día",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto. Los antibióticos profilácticos carecen de indicación en pancreatitis aguda sin foco infeccioso.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al cuarto día de internamiento la paciente tolera perfectamente dieta sólida, está completamente asintomática y sin complicaciones locales ni falla orgánica (pancreatitis biliar leve). El residente de Cirugía pregunta si prefieres darla de alta hoy con cita en 8 semanas para colecistectomía ambulatoria u operarla antes de egresar. ¿Qué recomiendas?",
                        "opciones": [
                            {
                                "t": "Realizar colecistectomía laparoscópica durante esta misma hospitalización índice para prevenir recurrencias biliares precoces",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Correcto. Con base en el ensayo PONCHO y la guía ACG 2024, la colecistectomía en la misma hospitalización en pancreatitis biliar leve reduce drásticamente el riesgo de nuevos episodios de pancreatitis o colangitis.",
                            },
                            {
                                "t": "Egresarla hoy y programar la colecistectomía en 3 meses porque cualquier cirugía temprana aumenta la mortalidad",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto en pancreatitis leve: diferir la cirugía se asocia a 15–20 % de complicaciones biliares recurrentes mientras espera turno quirúrgico.",
                            },
                            {
                                "t": "No operarla y prescribir dieta sin grasas de por vida",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inadecuado. Sin colecistectomía el riesgo acumulado de pancreatitis biliar recurrente grave es muy elevado.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado magistralmente. Aplicaste criterios de Atlanta, reanimación moderada WATERFALL, analgesia segura, alimentación oral precoz y colecistectomía en la hospitalización índice.",
                    },
                },
            },
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b5-cirrosis-descompensaciones",
            "titulo": "Cirrosis hepática y sus descompensaciones",
            "anio": "R1",
            "bloque": 5,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Estadificación Child-Pugh y MELD-Na/MELD 3.0, paracentesis diagnóstica obligatoria y GASA, manejo de ascitis y PBE con albúmina, encefalopatía hepática West Haven y profilaxis variceal.",
            "minutos": 18,
            "preguntaInicial": "Ingresa un varón de 58 años con cirrosis alcohólica y ascitis crónica por confusión aguda de 12 horas; está afebril y sin dolor abdominal, con INR 2.1 y plaquetas 58,000/mm³: ¿por qué es obligatoria una paracentesis diagnóstica inmediata sin transfundir plasma y qué hallazgo celular cambia tu manejo en el acto?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La cirrosis hepática es una de las principales causas de hospitalización y mortalidad en Medicina Interna en México, impulsada por alcohol, MASLD y hepatitis virales. La transición de cirrosis compensada (supervivencia >12 años) a descompensada (ascitis, hemorragia variceal, encefalopatía o ictericia, supervivencia ~2 años) exige decisiones precisas desde urgencias: estadificar gravedad, realizar paracentesis diagnóstica sin demora, tratar la peritonitis bacteriana espontánea con albúmina, corregir precipitantes de encefalopatía y asegurar profilaxis variceal.",
                "secciones": [
                    {
                        "titulo": "Hipertensión portal y estadificación pronóstica: Child-Pugh, MELD-Na y MELD 3.0",
                        "rotulos": [
                            "Fisiopatología de la hipertensión portal",
                            "Escala de Child-Turcotte-Pugh",
                            "Puntaje MELD-Na y MELD 3.0",
                            "Referencia temprana a trasplante",
                            "Reglas generales de seguridad en cirrosis",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-cirrosis-hipertension-portal",
                            "Mecanismos de hipertensión portal sinusoidal, vasodilatación esplácnica, activación neurohumoral y descompensaciones mayores de la cirrosis.",
                        ),
                        "puntos": [
                            "La fibrosis eleva la resistencia intrahepática; con GPVH >=10 mmHg aparece hipertensión portal clínicamente significativa, vasodilatación esplácnica (óxido nítrico), hipovolemia arterial efectiva y activación de SRAA y ADH, causando retención de sodio, ascitis y síndrome hepatorrenal.",
                            "Child-Turcotte-Pugh evalúa cinco parámetros (bilirrubina, albúmina, INR, ascitis y encefalopatía) sumando 5–15 puntos: clase A (5–6, compensada), B (7–9, compromiso significativo) y C (10–15, descompensación grave y alto riesgo quirúrgico).",
                            "MELD estima mortalidad a 90 días y prioriza trasplante hepático. MELD-Na incorporó el sodio sérico y MELD 3.0 añade sexo femenino y albúmina para corregir disparidades y mejorar precisión pronóstica.",
                            "Refiere temprano a valoración de trasplante ante la primera descompensación mayor o MELD-Na/MELD 3.0 >=15 puntos, y mantén tamizaje semestral de carcinoma hepatocelular con ultrasonido (± alfafetoproteína).",
                            "Tres prohibiciones clave en el cirrótico hospitalizado: evita AINEs (precipitan LRA y ascitis refractaria), suspende IECA/ARA-II ante ascitis o hipotensión y evita benzodiacepinas u opioides que desencadenan encefalopatía.",
                        ],
                    },
                    {
                        "titulo": "Ascitis: paracentesis diagnóstica obligatoria y gradiente GASA",
                        "rotulos": [
                            "Indicación obligatoria al ingreso",
                            "Coagulopatía NO contraindica paracentesis",
                            "Estudios esenciales del líquido ascítico",
                            "Interpretación del gradiente GASA >=1.1",
                            "Proteínas totales y causas no portales",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-cirrosis",
                            "Algoritmo de paracentesis diagnóstica obligatoria, cálculo del GASA y clasificación etiológica del líquido ascítico.",
                        ),
                        "puntos": [
                            "La paracentesis diagnóstica es OBLIGATORIA en todo cirrótico con ascitis hospitalizado (aun afebril y sin dolor), en ascitis nueva y ante cualquier deterioro (fiebre, encefalopatía, LRA, leucocitosis o sangrado). Retrasarla >12 h aumenta la mortalidad si hay infección oculta.",
                            "La coagulopatía crónica cirrótica (INR elevado, trombocitopenia leve-moderada) es una hemostasia rebalanceada: AASLD 2021 y EASL indican NO transfundir plasma fresco congelado ni plaquetas profilácticos antes de la paracentesis (salvo CID o fibrinólisis activa).",
                            "Punciona en cuadrante inferior izquierdo guiado por ultrasonido y solicita: conteo celular con PMN, albúmina y proteínas totales en líquido (con albúmina sérica simultánea) e inoculación de 10 mL en frascos de hemocultivo a la cabecera.",
                            "El gradiente de albúmina suero-ascitis (GASA = albúmina sérica − albúmina ascitis) >=1.1 g/dL confirma hipertensión portal con 97 % de precisión.",
                            "Con GASA >=1.1 g/dL, proteínas <2.5 g/dL apuntan a cirrosis y >=2.5 g/dL a causa poshepática/cardiaca (IC derecha, pericarditis constrictiva, Budd-Chiari). Un GASA <1.1 g/dL descarta hipertensión portal (carcinomatosis, tuberculosis peritoneal, pancreatitis o nefrótico).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 62 años con ascitis nueva presenta albúmina sérica de 3.2 g/dL, albúmina en ascitis de 1.8 g/dL, proteínas totales en ascitis de 3.1 g/dL y PMN de 40/mm³. ¿Cuál es su GASA y hacia qué etiología te orientan estos resultados?",
                            "respuesta": "Su GASA es 3.2 − 1.8 = 1.4 g/dL (>=1.1 g/dL), lo que confirma hipertensión portal. Sin embargo, al tener proteínas totales en ascitis >=2.5 g/dL (3.1 g/dL), debes sospechar una causa poshepática/cardiaca (insuficiencia cardiaca derecha, pericarditis constrictiva o Budd-Chiari) más que cirrosis aislada.",
                        },
                    },
                    {
                        "titulo": "Manejo terapéutico de la ascitis y paracentesis evacuadora de gran volumen",
                        "rotulos": [
                            "Restricción moderada de sodio (<2 g/d)",
                            "Esquema diurético 100:40 mg",
                            "Metas de peso y vigilancia electrolítica",
                            "Paracentesis >5 L y albúmina 6–8 g/L",
                            "Manejo de ascitis refractaria",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-cirrosis",
                            "Tratamiento escalonado de la ascitis cirrótica: dieta hiposódica, titulación de espironolactona/furosemida y reposición de albúmina en LVP.",
                        ),
                        "puntos": [
                            "La base del manejo es abstinencia de alcohol y restricción moderada de sodio (<2 g/día de sodio, ~88 mEq/d). La restricción hídrica solo se indica si Na sérico <125 mEq/L.",
                            "El esquema diurético inicial mantiene proporción 100:40 mg en toma matutina única: espironolactona 100 mg/d + furosemida 40 mg/d, logrando natriuresis efectiva con normokalemia.",
                            "Titula cada 3–5 días hasta un máximo de 400:160 mg/d, buscando pérdida de peso <=0.5 kg/d sin edema (o <=1.0 kg/d con edema). Suspende diuréticos ante encefalopatía, LRA, Na <125 o K >5.5–6.0 mEq/L.",
                            "En ascitis a tensión o refractaria realiza paracentesis evacuadora de gran volumen (LVP); si extraes >5 litros, administra OBLIGATORIAMENTE albúmina IV 6–8 g por CADA litro extraído para prevenir disfunción circulatoria posparacentesis (PPCD) y SHR.",
                            "La ascitis refractaria (sin respuesta a 400:160 mg/d o intratable por efectos adversos) requiere LVP periódicas con albúmina, evaluación para TIPS en candidatos seleccionados y priorización de trasplante hepático.",
                        ],
                    },
                    {
                        "titulo": "Peritonitis bacteriana espontánea (PBE): diagnóstico, antibiótico y albúmina",
                        "rotulos": [
                            "Definición y microbiología predominante",
                            "Criterio diagnóstico PMN >=250/mm³",
                            "Antibiótico empírico inmediato (cefalosporina 3ª)",
                            "Albúmina días 1 y 3 para prevenir SHR",
                            "Peritonitis secundaria y profilaxis post-PBE",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-cirrosis",
                            "Protocolo diagnóstico y terapéutico de la peritonitis bacteriana espontánea (PBE) con esquema de albúmina protectora renal.",
                        ),
                        "puntos": [
                            "La peritonitis bacteriana espontánea (PBE) es la infección del líquido ascítico en ausencia de una fuente quirúrgica intraabdominal (como perforación o absceso). Ocurre por traslocación de bacterias entéricas a través de una mucosa intestinal edematosa e hipoperfundida, predominando bacilos Gram negativos como *Escherichia coli* y *Klebsiella pneumoniae* (y estreptococos en menor proporción). Hasta un tercio de los pacientes se presentan sin fiebre ni dolor abdominal, manifestándose únicamente con encefalopatía o empeoramiento renal.",
                            "El diagnóstico se establece con un conteo de leucocitos polimorfonucleares (PMN) >=250 células/mm³ en líquido ascítico, independientemente de que el cultivo sea negativo ('ascitis neutrocítica con cultivo negativo', que se trata exactamente igual). Si la punción fue traumática con sangre, corrige el conteo restando 1 PMN por cada 250 eritrocitos en el líquido.",
                            "Apenas confirmes PMN >=250/mm³, inicia antibiótico intravenoso empírico SIN esperar el cultivo: en PBE adquirida en la comunidad el tratamiento de elección es una cefalosporina de tercera generación —cefotaxima 2 g IV cada 8 horas o ceftriaxona 2 g IV cada 24 horas— durante 5 días. En PBE nosocomial o en pacientes con exposición reciente a antibióticos o choque séptico, amplía la cobertura contra enterobacterias BLEE/enterococos (p. ej., piperacilina-tazobactam o meropenem según epidemiología local) y desescala con cultivos.",
                            "Además del antibiótico, administra albúmina humana IV según el esquema clásico de Sort (NEJM 1999): 1.5 g/kg dentro de las primeras 6 horas del diagnóstico (día 1) y 1.0 g/kg el día 3. Esta expansión de volumen plasmático reduce la incidencia de lesión renal aguda/síndrome hepatorrenal del 33 % al 10 % y disminuye la mortalidad hospitalaria casi a la mitad, con máximo beneficio cuando bilirrubina >4 mg/dL, creatinina >1.0 mg/dL o BUN >30 mg/dL.",
                            "Sospecha peritonitis bacteriana SECUNDARIA (perforación visceral o absceso) si el cultivo es polimicrobiano, no descienden los PMN >=25 % en una paracentesis de control a las 48 horas o se cumplen >=2 criterios de Runyon (glucosa <50 mg/dL, proteínas totales >1 g/dL, DHL mayor al límite superior sérico), lo que exige TC abdominal urgente, cobertura anaerobia y cirugía. Todo paciente que sobrevive a un episodio de PBE debe egresar con profilaxis antibiótica secundaria indefinida (p. ej., ciprofloxacino o norfloxacino oral, o TMP-SMX según disponibilidad).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 60 kg con cirrosis y ascitis ingresa por somnolencia; su paracentesis muestra 640 PMN/mm³, creatinina 1.6 mg/dL y bilirrubina total 5.2 mg/dL. ¿Qué esquema exacto de antibiótico y albúmina indicas para los primeros 3 días?",
                            "respuesta": "PBE confirmada (PMN >=250/mm³). Indicas de inmediato cefotaxima 2 g IV cada 8 h (o ceftriaxona 2 g IV c/24 h) por 5 días MÁS albúmina humana IV: 90 g (1.5 g/kg) el día 1 en las primeras 6 horas y 60 g (1.0 g/kg) el día 3 para prevenir síndrome hepatorrenal y muerte.",
                        },
                    },
                    {
                        "titulo": "Encefalopatía hepática: West Haven, precipitantes, lactulosa y rifaximina",
                        "rotulos": [
                            "Clasificación clínica de West Haven",
                            "Papel limitado del amonio sérico",
                            "Paso #1: buscar y corregir precipitantes",
                            "Lactulosa titulada y rifaximina",
                            "Nutrición proteica: nunca restringir",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-cirrosis",
                            "Gradación de West Haven, lista sistemática de precipitantes y algoritmo terapéutico con lactulosa y rifaximina en encefalopatía hepática.",
                        ),
                        "puntos": [
                            "La encefalopatía hepática (EH) es un síndrome neuropsiquiátrico potencialmente reversible causado por insuficiencia hepática y derivación portosistémica. Se estadifica clínicamente con los criterios de West Haven: grado 1 (alteración leve de atención, euforia o ansiedad, inversión del ciclo sueño-vigilia), grado 2 (letargia, desorientación temporal, cambios de personalidad y asterixis o 'flapping'), grado 3 (somnolencia profunda o estupor que responde a estímulos, desorientación grave) y grado 4 (coma sin respuesta verbal ni motora voluntaria, con riesgo de broncoaspiración que obliga a proteger vía aérea).",
                            "El diagnóstico de encefalopatía hepática es esencialmente CLÍNICO tras descartar otras causas neurológicas o metabólicas (hipoglucemia, hematoma subdural, intoxicación, sepsis). Un nivel elevado de amonio sérico NO confirma el diagnóstico ni sirve para graduar gravedad o vigilar respuesta terapéutica; su único valor práctico es que un amonio completamente normal debe hacerte dudar del diagnóstico y buscar otra etiología.",
                            "La intervención más importante ante todo episodio agudo de EH es identificar y tratar el factor precipitante (presente en >80 % de los casos): infecciones (sobre todo PBE e IVU -> siempre haz paracentesis!), hemorragia digestiva (la sangre digerida genera carga nitrogenada), estreñimiento, desequilibrios hidroelectrolíticos por diuréticos (hipokalemia y alcalosis metabólica que aumentan el amoniaco no ionizado NH3 que cruza la barrera hematoencefálica), hipovolemia/LRA y fármacos sedantes.",
                            "El tratamiento farmacológico de primera línea es la lactulosa (disacárido no absorbible que acidifica el lumen colónico convirtiendo NH3 en ion amonio NH4+ no absorbible y acelera el tránsito): administra 20 a 30 mL (15–30 g) vía oral cada 1 a 2 horas hasta lograr la primera evacuación y luego ajusta la dosis (habitualmente cada 6–8 horas) con la meta estricta de 2 a 3 evacuaciones blandas al día (evitando diarrea profusa que causa hipernatremia y deshidratación). En West Haven grado 3–4 o íleo, utiliza enemas de retención de lactulosa (300 mL en 700 mL de agua) o sonda nasogástrica.",
                            "La rifaximina (550 mg VO cada 12 horas) es un antibiótico no absorbible que modula la microbiota productora de amonio y se añade a la lactulosa como terapia de mantenimiento tras un segundo episodio de EH manifiesta (reduciendo recaídas y rehospitalizaciones en más del 50 %) o como adyuvante en casos refractarios. Abandona el mito obsoleto de restringir proteínas: el paciente cirrótico necesita 1.2 a 1.5 g/kg/día de proteína y una colación nocturna para evitar sarcopenia, ya que el músculo esquelético ayuda a depurar amonio.",
                        ],
                    },
                    {
                        "titulo": "Hipertensión portal y hemorragia variceal: profilaxis primaria y secundaria",
                        "rotulos": [
                            "Tamizaje y criterios Baveno VII",
                            "Profilaxis primaria: carvedilol preferido",
                            "Ligadura endoscópica en profilaxis primaria",
                            "Profilaxis secundaria combinada",
                            "Cuándo pausar betabloqueadores no selectivos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-cirrosis-hipertension-portal",
                            "Estrategias de profilaxis primaria y secundaria de hemorragia variceal mediante betabloqueadores no selectivos y ligadura endoscópica.",
                        ),
                        "puntos": [
                            "La ruptura de várices esofagogástricas conlleva una mortalidad del 15 al 20 % en cada episodio, por lo que la prevención es fundamental. Según el consenso Baveno VII, los pacientes con cirrosis compensada que presentan rigidez hepática por elastografía <20 kPa Y plaquetas >150,000/mm³ tienen riesgo mínimo de várices que ameriten tratamiento y pueden evitar la endoscopía de tamizaje mientras mantengan esos valores.",
                            "En pacientes con hipertensión portal clínicamente significativa o várices esofágicas de mediano/gran tamaño (o pequeñas con signos rojos o en Child-Pugh C) sin antecedente de sangrado, la profilaxis primaria de primera línea son los betabloqueadores no selectivos (BBNS). Actualmente se prefiere carvedilol (iniciando 6.25 mg/d hasta 12.5 mg/d en dosis dividida o única) sobre propranolol o nadolol porque su bloqueo alfa-1 adicional disminuye la resistencia intrahepática, logra mayor reducción del GPVH y reduce la primera descompensación (ascitis y sangrado).",
                            "Cuando el paciente tiene intolerancia o contraindicación formal a betabloqueadores (asma grave, bloqueo AV avanzado, bradicardia sintomática o hipotensión sostenida), la alternativa equivalente de profilaxis primaria para várices medianas o grandes es la ligadura endoscópica con bandas elásticas (EVL) en sesiones periódicas hasta su erradicación.",
                            "En la profilaxis secundaria —todo paciente que ya sobrevivió a un episodio de hemorragia variceal— el riesgo de resangrado al año sin tratamiento supera el 60 %. Por ello, el estándar de oro es la COMBINACIÓN de un betabloqueador no selectivo (carvedilol o propranolol titulado según frecuencia cardiaca y presión arterial) MÁS sesiones seriadas de ligadura endoscópica cada 2 a 4 semanas hasta obliterar las várices.",
                            "En pacientes con cirrosis avanzada y ascitis refractaria existe una 'ventana terapéutica' para los betabloqueadores: debes reducir la dosis o suspender temporalmente el BBNS si aparece hipotensión arterial persistente (PAS <90 mmHg o PAM <65 mmHg), hiponatremia grave (Na <130 mEq/L), lesión renal aguda o peritonitis bacteriana espontánea con inestabilidad hemodinámica, reintroduciéndolo cuidadosamente al resolverse el evento agudo.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía de guardia para descompensaciones agudas de la cirrosis",
                    "columnas": [
                        "Descompensación",
                        "Criterio diagnóstico clave",
                        "Manejo de primera línea",
                        "Meta / Prevención crítica",
                    ],
                    "filas": [
                        [
                            "Ascitis no complicada",
                            "Paracentesis obligatoria; GASA >=1.1 g/dL (proteínas <2.5 = cirrosis)",
                            "Na <2 g/d + espironolactona 100 mg + furosemida 40 mg/d",
                            "Si LVP >5 L: albúmina 6–8 g por cada litro extraído",
                        ],
                        [
                            "Peritonitis bacteriana espontánea",
                            "PMN >=250/mm³ en líquido ascítico (no esperar cultivo)",
                            "Cefotaxima 2 g IV c/8 h o ceftriaxona 2 g IV c/24 h (5 d)",
                            "Albúmina 1.5 g/kg día 1 + 1.0 g/kg día 3 (previene SHR)",
                        ],
                        [
                            "Encefalopatía hepática",
                            "Clínica (West Haven 1–4); amonio NO diagnostica ni vigila",
                            "Corregir precipitantes + lactulosa VO (o enema) + rifaximina",
                            "Titular 2–3 evacuaciones blandas/d; NO restringir proteínas",
                        ],
                        [
                            "Profilaxis variceal",
                            "Várices de riesgo / HT portal (primaria) o post-sangrado (secundaria)",
                            "Primaria: carvedilol (o propranolol/EVL). Secundaria: BBNS + EVL",
                            "Pausar BBNS si PAS <90, Na <130 o LRA/PBE inestable",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Omitir la paracentesis diagnóstica al ingreso en un cirrótico con ascitis por estar afebril o por tener INR elevado: la PBE silente aumenta drásticamente la mortalidad si se retrasa.",
                    "Drenar >5 litros en una paracentesis evacuadora sin reponer albúmina (6–8 g/L): precipita disfunción circulatoria posparacentesis y síndrome hepatorrenal.",
                    "Prescribir AINEs o benzodiacepinas a un paciente cirrótico descompensado: causas prevenibles de LRA, ascitis refractaria y coma hepático.",
                    "Solicitar amonios seriados para ajustar la lactulosa o restringir proteínas dietéticas: errores que desvían de la clínica y agravan la sarcopenia.",
                ],
                "perlas": [
                    "Todo cirrótico con ascitis que ingresa al hospital merece una paracentesis diagnóstica temprana, sin transfundir plasma por el INR.",
                    "Un GASA >=1.1 g/dL significa hipertensión portal con 97 % de precisión; revisa proteínas <2.5 g/dL (cirrosis) frente a >=2.5 g/dL (cardiaca/poshepática).",
                    "En PBE (PMN >=250/mm³), la combinación de cefotaxima/ceftriaxona más albúmina día 1 (1.5 g/kg) y día 3 (1 g/kg) salva riñones y vidas.",
                    "En encefalopatía hepática el amonio no guía el tratamiento: busca el precipitante, titula lactulosa a 2–3 evacuaciones blandas/día y agrega rifaximina para prevenir recaídas.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al cuarto tema del bloque: la cirrosis hepática y sus descompensaciones. Ninguna patología en Medicina Interna premia tanto el orden sistemático como un cirrótico descompensado. Hoy revisaremos cómo estadificarlo, cuándo y cómo puncionar la ascitis, cómo frenar una peritonitis bacteriana espontánea, cómo revertir la encefalopatía y cómo prevenir el sangrado variceal.",
                "puentes": [
                    "Arranquemos comprendiendo cómo la hipertensión portal dispara las descompensaciones y cómo calcular e interpretar Child-Pugh, MELD-Na y el nuevo MELD 3.0.",
                    "Pasemos a la ascitis y a una regla innegociable de guardia: la paracentesis diagnóstica obligatoria al ingreso sin miedo injustificado al INR, y el cálculo del gradiente GASA.",
                    "Una vez confirmada la ascitis por hipertensión portal, revisemos su manejo escalonado con restricción de sodio, la relación 100 a 40 de espironolactona y furosemida y la reposición de albúmina en paracentesis mayores de cinco litros.",
                    "Ahora abordemos la complicación infecciosa más temida: la peritonitis bacteriana espontánea, su umbral de doscientos cincuenta polimorfonucleares y el protocolo salvador de cefalosporina más albúmina día uno y día tres.",
                    "Continuemos con la encefalopatía hepática: graduación de West Haven, por qué no perseguir niveles de amonio, cacería de precipitantes y uso correcto de lactulosa, rifaximina y nutrición proteica.",
                    "Por último, revisemos la prevención primaria y secundaria de la hemorragia variceal con carvedilol, propranolol y ligadura endoscópica, sabiendo cuándo pausar los betabloqueadores.",
                ],
                "cierre": "Cuando ingreses a un paciente con cirrosis descompensada, aplica siempre tu lista mental: Child-Pugh y MELD, paracentesis diagnóstica temprana, albúmina en PBE y LVP mayor de cinco litros, búsqueda activa de precipitantes en encefalopatía y profilaxis variceal bien indicada.",
            },
            "guias": [
                {
                    "nombre": "AASLD Practice Guidance: Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and Hepatorenal Syndrome (Biggins et al., Hepatology)",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/33942342/",
                },
                {
                    "nombre": "EASL Clinical Practice Guidelines for the Management of Patients with Decompensated Cirrhosis (Angeli et al., J Hepatol)",
                    "anio": 2018,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/29653741/",
                },
                {
                    "nombre": "Baveno VII Consensus Workshop: Portal Hypertension (de Franchis et al., J Hepatol)",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/35120736/",
                },
                {
                    "nombre": "EASL Clinical Practice Guidelines on the Management of Hepatic Encephalopathy (Montagnese et al., J Hepatol)",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/35724930/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué cinco variables integran la clasificación de Child-Pugh y qué rangos definen A, B y C?",
                    "Bilirrubina, albúmina, INR, ascitis y encefalopatía hepática. Clase A: 5–6 puntos; Clase B: 7–9 puntos; Clase C: 10–15 puntos.",
                ),
                card(
                    "¿Qué variables adicionales incorporó MELD 3.0 respecto a MELD-Na?",
                    "Además de bilirrubina, INR, creatinina y sodio, MELD 3.0 añadió sexo femenino y albúmina sérica para mejorar la equidad y precisión pronóstica.",
                ),
                card(
                    "¿Cuándo es obligatoria la paracentesis diagnóstica en un paciente con cirrosis y ascitis?",
                    "En TODO cirrótico con ascitis que ingresa al hospital (aunque esté afebril y sin dolor), en ascitis de nuevo inicio y ante cualquier deterioro clínico, encefalopatía o LRA.",
                ),
                card(
                    "¿Se debe transfundir plasma fresco congelado o plaquetas de rutina antes de una paracentesis en un cirrótico con INR 2.2 y plaquetas 55,000?",
                    "No. La coagulopatía crónica de la cirrosis está rebalanceada y no contraindica la paracentesis ni justifica transfusión profiláctica.",
                ),
                card(
                    "¿Cómo se calcula e interpreta el gradiente de albúmina suero-ascitis (GASA)?",
                    "GASA = albúmina sérica − albúmina en ascitis. Un GASA >=1.1 g/dL indica hipertensión portal con 97 % de precisión (<1.1 descarta hipertensión portal).",
                ),
                card(
                    "¿Cuál es la proporción inicial clásica de diuréticos en la ascitis cirrótica y por qué?",
                    "Espironolactona 100 mg/día + furosemida 40 mg/día en dosis única matutina (titulable hasta 400:160 mg) para maximizar natriuresis manteniendo normokalemia.",
                ),
                card(
                    "¿Cuál es la dosis obligatoria de albúmina IV tras una paracentesis evacuadora de gran volumen (>5 litros)?",
                    "6 a 8 gramos de albúmina IV por CADA litro total extraído para prevenir disfunción circulatoria posparacentesis y síndrome hepatorrenal.",
                ),
                card(
                    "¿Qué recuento celular en líquido ascítico diagnostica peritonitis bacteriana espontánea (PBE)?",
                    "Polimorfonucleares (PMN) >=250 células/mm³ en líquido ascítico (corrigiendo −1 PMN por cada 250 eritrocitos si punción hemática), sin esperar el cultivo.",
                ),
                card(
                    "¿Cuál es el esquema empírico de antibiótico y albúmina en PBE comunitaria?",
                    "Cefotaxima 2 g IV c/8 h o ceftriaxona 2 g IV c/24 h por 5 días MÁS albúmina IV 1.5 g/kg el día 1 (<6 h) y 1.0 g/kg el día 3.",
                ),
                card(
                    "¿Qué caracteriza clínicamente al grado 2 de West Haven en la encefalopatía hepática?",
                    "Letargia, desorientación temporal, alteración de conducta y presencia clásica de asterixis ('flapping').",
                ),
                card(
                    "¿Cuál es la meta terapéutica al titular lactulosa en encefalopatía hepática y cuándo agregar rifaximina?",
                    "Titular lactulosa para lograr 2 a 3 evacuaciones blandas al día (no guiar por amonio); añadir rifaximina 550 mg VO c/12 h tras el segundo episodio para prevenir recurrencias.",
                ),
                card(
                    "¿Cuál es el esquema estándar de profilaxis primaria frente a profilaxis secundaria de hemorragia variceal?",
                    "Primaria: BBNS (carvedilol preferido o propranolol) o EVL. Secundaria (tras sangrado): COMBINACIÓN obligatoria de BBNS + ligadura endoscópica seriada.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 57 años con cirrosis por VHC ingresa al hospital por descontrol glucémico; tiene ascitis moderada conocida, está afebril, sin dolor abdominal, con INR 2.0 y plaquetas 62,000/mm³. ¿Cuál es la conducta correcta respecto a su ascitis?",
                    [
                        "No realizar paracentesis porque está afebril y sin dolor abdominal",
                        "Transfundir 4 unidades de plasma fresco congelado antes de realizar la paracentesis",
                        "Realizar paracentesis diagnóstica temprana al ingreso sin transfusión profiláctica de plasma ni plaquetas",
                        "Esperar 72 horas y solo puncionar si presenta fiebre >38.5 °C",
                    ],
                    2,
                    "La paracentesis diagnóstica es obligatoria en todo cirrótico con ascitis hospitalizado (la PBE puede ser asintomática) y el INR crónico de la cirrosis no requiere transfusión profiláctica.",
                ),
                preg(
                    "En una paracentesis diagnóstica de un paciente cirrótico de 70 kg se reportan 480 PMN/mm³, proteínas totales 0.8 g/dL, glucosa 98 mg/dL, DHL normal, creatinina sérica 1.5 mg/dL y bilirrubina total 4.8 mg/dL. ¿Cuál es el manejo completo más adecuado?",
                    [
                        "Cefotaxima 2 g IV c/8 h (o ceftriaxona 2 g IV c/24 h) + albúmina IV 1.5 g/kg día 1 y 1.0 g/kg día 3",
                        "Esperar 48 horas el resultado del cultivo antes de iniciar antibióticos",
                        "Administrar únicamente cefotaxima IV sin albúmina porque no se drenaron más de 5 litros",
                        "Iniciar metronidazol oral y alta hospitalaria con diuréticos",
                    ],
                    0,
                    "PMN >=250/mm³ confirma PBE; se inicia de inmediato cefalosporina de tercera generación más albúmina 1.5 g/kg día 1 y 1 g/kg día 3 (que previene SHR y muerte, sobre todo con Cr >1 o BT >4).",
                ),
                preg(
                    "A un paciente con cirrosis y ascitis a tensión que provoca disnea se le realiza una paracentesis evacuadora total obteniendo 7 litros de líquido ascítico claro. ¿Qué medida intravenosa es obligatoria para prevenir disfunción circulatoria posparacentesis?",
                    [
                        "Administrar solución salina 0.9 % volumen a volumen (7 litros IV)",
                        "Administrar albúmina humana IV a dosis de 6 a 8 gramos por cada litro extraído (42 a 56 g en total)",
                        "No reponer nada si la presión arterial sistólica es >100 mmHg",
                        "Administrar furosemida 80 mg IV inmediatamente después del drenaje",
                    ],
                    1,
                    "En paracentesis de gran volumen (>5 L), la reposición con 6–8 g de albúmina IV por cada litro total extraído previene PPCD, hiponatremia y síndrome hepatorrenal.",
                ),
                preg(
                    "Un paciente de 63 años con cirrosis Child-Pugh B presenta su primer episodio de ascitis moderada con edema bimaleolar, creatinina 0.9 mg/dL, sodio 136 mEq/L y potasio 4.1 mEq/L. Además de dieta con sodio <2 g/día, ¿qué esquema diurético inicial recomiendan las guías?",
                    [
                        "Furosemida 80 mg IV cada 12 horas en monoterapia",
                        "Hidroclorotiazida 50 mg/día más restricción hídrica estricta a 800 mL/día",
                        "Espironolactona 100 mg/día + furosemida 40 mg/día en dosis única matutina",
                        "Espironolactona 400 mg/día + acetazolamida 500 mg/día",
                    ],
                    2,
                    "La relación inicial 100:40 mg de espironolactona y furosemida en una toma matutina es el estándar para lograr natriuresis efectiva conservando normokalemia.",
                ),
                preg(
                    "Una mujer de 54 años con cirrosis ingresa con letargia, desorientación temporal y asterixis franca (West Haven grado 2). Su potasio es 2.9 mEq/L tras aumento reciente de furosemida y no ha evacuado en 4 días. ¿Cuál es el enfoque terapéutico correcto?",
                    [
                        "Suspender diuréticos, reponer potasio, descartar infección (paracentesis), iniciar lactulosa titulando 2–3 evacuaciones blandas/día y mantener aporte proteico adecuado (1.2–1.5 g/kg/d)",
                        "Indicar dieta estricta sin proteínas (<0.4 g/kg/d) y repetir niveles de amonio cada 6 horas hasta que normalicen",
                        "Administrar diazepam IV para controlar la agitación y mantener la furosemida",
                        "Iniciar únicamente rifaximina sin lactulosa y continuar con la misma dosis de diurético",
                    ],
                    0,
                    "El manejo de la EH se basa en corregir precipitantes (hipokalemia, estreñimiento, infecciones), titular lactulosa a 2–3 evacuaciones blandas/día y evitar restricción proteica.",
                ),
                preg(
                    "En una paracentesis diagnóstica por ascitis de reciente aparición se obtienen: albúmina sérica 3.8 g/dL, albúmina en ascitis 3.1 g/dL (GASA 0.7 g/dL), proteínas totales en ascitis 4.2 g/dL y predominio linfocitario. ¿Cuál diagnóstico queda virtualmente descartado y hacia cuáles debes dirigir el estudio?",
                    [
                        "Se confirma cirrosis descompensada como causa principal",
                        "Se descarta hipertensión portal; investigar carcinomatosis peritoneal o tuberculosis peritoneal",
                        "Se confirma síndrome de Budd-Chiari agudo",
                        "Se confirma insuficiencia cardiaca derecha descompensada",
                    ],
                    1,
                    "Un GASA <1.1 g/dL descarta hipertensión portal; con proteínas altas y predominio linfocitario las principales causas son tuberculosis peritoneal y carcinomatosis peritoneal.",
                ),
                preg(
                    "Un paciente de 59 años sobrevivió hace 5 días a una hemorragia por várices esofágicas controlada con ligadura elástica. Se encuentra estable, PA 116/72 mmHg, FC 86 lpm, Na 135 mEq/L y sin LRA. ¿Cuál es la estrategia óptima de profilaxis secundaria antes del alta?",
                    [
                        "Mantener exclusivamente omeprazol 40 mg diarios de por vida",
                        "Realizar únicamente sesiones de ligadura sin betabloqueadores",
                        "Prescribir solo propranolol sin nuevas endoscopías",
                        "Combinar betabloqueador no selectivo (carvedilol o propranolol) MÁS ligadura endoscópica seriada hasta erradicación de várices",
                    ],
                    3,
                    "En profilaxis secundaria post-hemorragia variceal, la combinación de BBNS más ligadura endoscópica seriada es superior a cualquiera de las dos intervenciones por separado.",
                ),
                preg(
                    "Un paciente con cirrosis y ascitis que toma carvedilol 12.5 mg/día ingresa por PBE con PA 82/50 mmHg, sodio sérico de 126 mEq/L y elevación de creatinina a 2.1 mg/dL. ¿Qué debes hacer con el carvedilol durante este episodio agudo?",
                    [
                        "Duplicar la dosis para proteger las várices durante la infección",
                        "Suspenderlo temporalmente por hipotensión, hiponatremia grave y LRA, y revalorar su reintroducción una vez resuelto el evento agudo",
                        "Cambiarlo a enalapril 10 mg cada 12 horas",
                        "Mantenerlo sin cambios porque los betabloqueadores nunca se suspenden en cirrosis",
                    ],
                    1,
                    "Los BBNS deben reducirse o suspenderse temporalmente cuando existe PAS <90 mmHg, sodio <130 mEq/L o LRA/PBE con compromiso hemodinámico porque deterioran la perfusión renal.",
                ),
            ],
            "caso": {
                "titulo": "Cirrótico hospitalizado con confusión aguda y ascitis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a tu guardia un varón de 56 años (peso 70 kg) con cirrosis hepática por alcohol y ascitis moderada habitual, traído por su familia por somnolencia, inversión del sueño y temblor en manos de 24 horas. Está afebril (36.9 °C), PA 106/64 mmHg, FC 94 lpm, desorientado en tiempo y con asterixis evidente (West Haven grado 2). Abdomen blando con matidez cambiante, sin rebote. Laboratorios: Hb 11.4 g/dL, leucocitos 10,800/mm³, plaquetas 64,000/mm³, INR 1.9, Cr 1.4 mg/dL (basal 0.9), Na 133 mEq/L, K 3.4 mEq/L, BT 4.4 mg/dL, albúmina 2.6 g/dL. ¿Cuál es tu paso diagnóstico prioritario?",
                        "opciones": [
                            {
                                "t": "Realizar paracentesis diagnóstica inmediata (conteo PMN, albúmina/proteínas, frascos de hemocultivo) sin transfundir plasma por el INR, además de EGO/urocultivo y búsqueda completa de precipitantes de encefalopatía",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente. La encefalopatía hepática y la LRA son formas clásicas de presentación de PBE oculta aun sin fiebre ni dolor; la paracentesis temprana sin plasma es obligatoria.",
                            },
                            {
                                "t": "Solicitar amonio sérico y diferir la paracentesis hasta corregir el INR a <1.4 con plasma fresco congelado",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Doble error: el amonio no descarta infección ni guía manejo, y transfundir plasma retrasa peligrosamente una paracentesis segura y sobrecarga la presión portal.",
                            },
                            {
                                "t": "Iniciar lactulosa sola sin paracentesis porque el abdomen está blando y no tiene fiebre",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error frecuente en guardia: hasta un tercio de las PBE cursan sin fiebre ni signos peritoneales y desencadenan encefalopatía y SHR si no se diagnostican.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La paracentesis diagnóstica reporta: líquido amarillo turbio, leucocitos 820/mm³ con 74 % de PMN (607 PMN/mm³), albúmina en ascitis 0.9 g/dL (GASA 1.7 g/dL), proteínas totales 0.9 g/dL, glucosa 92 mg/dL y DHL normal. Ya se inocularon los frascos de hemocultivo. ¿Qué indicaciones terapéuticas inmediatas escribes?",
                        "opciones": [
                            {
                                "t": "Iniciar cefotaxima 2 g IV c/8 h (o ceftriaxona 2 g IV c/24 h), administrar albúmina humana IV 1.5 g/kg hoy (105 g) y 1.0 g/kg el día 3 (70 g), iniciar lactulosa VO titulando 2–3 evacuaciones blandas/día, pausar diuréticos y corregir potasio",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo impecable. Cubriste de inmediato la PBE (PMN >=250), protegiste la función renal con el esquema Sort de albúmina, suspendiste diuréticos por LRA/EH e iniciaste lactulosa titulada.",
                            },
                            {
                                "t": "Esperar 48 horas el resultado del cultivo del líquido ascítico antes de iniciar antibióticos y restringir proteínas a 0.3 g/kg/día",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Grave error. Nunca se espera el cultivo cuando PMN >=250/mm³ y jamás se restringen proteínas en encefalopatía hepática.",
                            },
                            {
                                "t": "Iniciar ceftriaxona IV sin albúmina y aumentar la furosemida a 80 mg IV para eliminar el líquido infectado",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Peligroso. Omitir la albúmina con Cr 1.4 y BT 4.4 eleva mucho el riesgo de síndrome hepatorrenal, y forzar diuresis agrava la hipoperfusión renal y la encefalopatía.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al quinto día el cultivo desarrolló Escherichia coli sensible a cefalosporinas, el paciente está completamente orientado sin asterixis, su creatinina volvió a 0.9 mg/dL y ya tuvo un episodio previo de encefalopatía hace 3 meses. Antes de darlo de alta, ¿qué dos medidas preventivas ambulatorias son indispensables?",
                        "opciones": [
                            {
                                "t": "Profilaxis antibiótica secundaria post-PBE (p. ej., ciprofloxacino/norfloxacino o TMP-SMX según disponibilidad), mantener lactulosa titulada + añadir rifaximina 550 mg VO c/12 h por ser segundo episodio de EH, y referir a valoración de trasplante hepático",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente planeación de egreso. Previenes recurrencia de PBE (que alcanza 70 % al año sin profilaxis), previenes nuevos ingresos por EH con lactulosa + rifaximina y canalizas oportunamente a trasplante.",
                            },
                            {
                                "t": "Suspender todos los antibióticos y la lactulosa al egreso porque ya recuperó su estado neurológico basal",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto. Sin profilaxis secundaria la recurrencia de PBE y de encefalopatía es altísima.",
                            },
                            {
                                "t": "Indicar metamizol y diclofenaco para malestar abdominal y suspender definitivamente el aporte proteico",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Contraindicado. Los AINEs precipitan falla renal y descompensación en cirrosis, y la restricción proteica acelera la sarcopenia.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con nivel sobresaliente. Ejecutaste la paracentesis obligatoria sin demoras, trataste la PBE con antibiótico más albúmina días 1 y 3, revertiste la encefalopatía corrigiendo precipitantes y aseguraste profilaxis secundaria al egreso.",
                    },
                },
            },
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b5-ictericia-transaminasas",
            "titulo": "Abordaje de ictericia y elevación de transaminasas",
            "anio": "R1",
            "bloque": 5,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Hiperbilirrubinemia indirecta vs directa, patrón de PFH y factor R, transaminasas >1,000 U/L, serología de hepatitis virales agudas, obstrucción biliar con criterios de Tokio y DILI con ley de Hy y N-acetilcisteína.",
            "minutos": 18,
            "preguntaInicial": "Un hombre de 32 años con tuberculosis pulmonar en tratamiento con isoniazida, rifampicina y pirazinamida desde hace 3 semanas acude por ictericia y náuseas; tiene ALT 460 U/L (LSN 40), FA 110 U/L (LSN 120), bilirrubina total 4.8 mg/dL (directa 3.9) e INR 1.6: ¿qué patrón bioquímico tiene según el factor R, qué implica la ley de Hy y cuál es tu conducta inmediata?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La ictericia y las alteraciones de las pruebas de función hepática (PFH) son motivos diarios de consulta y urgencia en Medicina Interna. Pedir baterías desordenadas retrasa diagnósticos críticos como colangitis aguda, hepatotoxicidad grave o falla hepática aguda. Un método de cuatro pasos —fraccionar bilirrubina, calcular el factor R, evaluar transaminasas >1,000 U/L y verificar INR y estado mental— acota en minutos el diferencial con seguridad.",
                "secciones": [
                    {
                        "titulo": "Hiperbilirrubinemia indirecta frente a directa: primer punto de bifurcación",
                        "rotulos": [
                            "Umbral clínico de ictericia",
                            "Hiperbilirrubinemia indirecta y hemólisis",
                            "Síndrome de Gilbert: variante benigna",
                            "Hiperbilirrubinemia directa y coluria",
                            "Evaluación de la verdadera función sintética",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-via-biliar-ictericia",
                            "Metabolismo de la bilirrubina desde el catabolismo del hemo hasta la conjugación hepatocitaria y la excreción por el árbol biliar.",
                        ),
                        "puntos": [
                            "La ictericia aparece en escleróticas cuando la bilirrubina total supera 2.5–3.0 mg/dL (la carotenemia respeta escleróticas). El primer paso diagnóstico es fraccionar bilirrubina en indirecta (no conjugada) y directa (conjugada).",
                            "Si >80 % es indirecta con transaminasas y FA normales, no existe coluria (la indirecta unida a albúmina no filtra en glomérulo). Descarta primero hemólisis (reticulocitos altos, DHL alta, haptoglobina baja, frotis) o reabsorción de hematomas.",
                            "Descartada la hemólisis, la causa más común de hiperbilirrubinemia indirecta aislada en adultos jóvenes es el síndrome de Gilbert, un polimorfismo autosómico recesivo benigno en el promotor del gen UGT1A1 presente en 5 a 10 % de la población general. Cursa con bilirrubina total habitualmente menor de 4 mg/dL que oscila al alza ante ayuno prolongado, deshidratación, estrés, infecciones intercurrentes o ejercicio intenso, con transaminasas, FA y biometría completamente normales; no requiere biopsia ni tratamiento, únicamente educación y tranquilidad al paciente.",
                            "La hiperbilirrubinemia directa o conjugada (>20–50 % de la bilirrubina total) es hidrosoluble, atraviesa el glomérulo renal generando coluria (orina oscura color té o refresco de cola) y, cuando existe obstrucción del flujo biliar, se acompaña de acolia (heces pálidas) y prurito generalizado; siempre traduce enfermedad hepatocelular o biliar (salvo síndromes hereditarios raros como Dubin-Johnson o Rotor) y exige estudiar el patrón de PFH e imagen.",
                            "AST, ALT y FA miden lesión, NO síntesis: la función sintética real del hígado se evalúa con el INR/TP (sensible a cambios agudos por vida media corta del factor VII) y la albúmina sérica (marcador de cronicidad).",
                        ],
                    },
                    {
                        "titulo": "Patrones bioquímicos de PFH y cálculo exacto del factor R",
                        "rotulos": [
                            "Transaminasas AST/ALT y cociente AST/ALT",
                            "Fosfatasa alcalina confirmada con GGT",
                            "Fórmula del factor R de lesión hepática",
                            "Interpretación: hepatocelular, colestásico y mixto",
                            "Causas frecuentes de elevación leve-moderada",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-ictericia",
                            "Cálculo práctico del factor R = (ALT/LSN)/(FA/LSN) y diferenciación de patrones hepatocelular, colestásico y mixto.",
                        ),
                        "puntos": [
                            "La ALT es específica del hígado, mientras que la AST también existe en músculo, miocardio y eritrocitos (ante AST aislada alta, pide CPK). Un cociente AST/ALT >=2 con valores <300–500 U/L sugiere hepatopatía alcohólica (daño mitocondrial y déficit de piridoxal fosfato).",
                            "La fosfatasa alcalina (FA) se eleva en lesión biliar, pero también procede de hueso y placenta; confírmala siempre con gamma-glutamil transferasa (GGT): GGT alta confirma origen hepatobiliar, GGT normal apunta a hueso.",
                            "Calcula el factor R usando múltiplos del límite superior normal (LSN): R = (ALT / LSN_ALT) ÷ (FA / LSN_FA).",
                            "Interpretación práctica del factor R: R >=5 indica patrón HEPATOCELULAR (virus, tóxicos/fármacos, isquemia, alcohol, MASLD, autoinmune); R <=2 indica patrón COLESTÁSICO (priorizar USG biliar); y 2 < R < 5 define patrón MIXTO (frecuente en DILI como amoxicilina-clavulanato).",
                            "En elevaciones crónicas leves (<5× LSN) hepatocelulares en México predominan MASLD, alcohol, VHB/VHC y fármacos; si no hay causa evidente, investiga hepatitis autoinmune, hemocromatosis, Wilson (<40 años), déficit de alfa-1 antitripsina y enfermedad celíaca.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 54 años acude por ictericia indolora de 2 semanas con ALT de 120 U/L (LSN 40 U/L) y fosfatasa alcalina de 540 U/L (LSN 120 U/L) con GGT de 410 U/L. Calcula su factor R, clasifica el patrón y señala el primer estudio de imagen.",
                            "respuesta": "ALT/LSN = 120/40 = 3.0; FA/LSN = 540/120 = 4.5. Factor R = 3.0 ÷ 4.5 = 0.67 (<=2), lo que confirma un patrón COLESTÁSICO de origen hepatobiliar (GGT alta). El estudio de primera línea inmediato es el ultrasonido abdominal de hígado y vías biliares.",
                        },
                    },
                    {
                        "titulo": "Elevación extrema de transaminasas (>1,000 U/L): las tres grandes urgencias",
                        "rotulos": [
                            "Diagnóstico diferencial acotado >1,000 U/L",
                            "Hepatitis isquémica ('hígado de choque')",
                            "Hepatotoxicidad aguda por paracetamol",
                            "Hepatitis viral aguda fulminante o severa",
                            "Trampa biliar: paso agudo de un cálculo",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-ictericia",
                            "Algoritmo diferencial de transaminasas >1,000 U/L: hepatitis isquémica, intoxicación por paracetamol, viral aguda y paso litiásico.",
                        ),
                        "puntos": [
                            "Transaminasas >1,000 U/L acotan el diagnóstico diferencial a tres grandes causas prioritarias: 1) hepatitis isquémica, 2) toxicidad aguda (especialmente paracetamol) y 3) hepatitis viral aguda.",
                            "La hepatitis isquémica ('hígado de choque') sigue a hipotensión, choque o falla cardiaca derecha aguda: genera pico brusco de AST/ALT (>1,000–5,000 U/L) con DHL marcadamente elevada (relación ALT/DHL <1.5) y descenso veloz (>50 % en 48–72 h) al restaurar perfusión.",
                            "La toxicidad por paracetamol (necrosis centrilobulillar zona 3) cursa con ALT/AST >3,000 U/L e INR rápidamente alto; solicita siempre paracetamol sérico ante transaminasas >1,000 U/L incluso sin sobredosis confesada (posible toxicidad accidental con >4 g/d en alcoholismo o desnutrición).",
                            "Las hepatitis virales agudas (VHA, VHB y raramente VHE o herpes) alcanzan >1,000 U/L con ascenso más gradual tras pródromo pseudogripal e ictericia, descendiendo lentamente en semanas.",
                            "Tres causas adicionales capaces de superar 1,000 U/L son el paso agudo de un cálculo por el colédoco (dolor biliar + pico transitorio de ALT previo a FA/bilirrubina), hepatitis autoinmune fulminante y síndrome de Budd-Chiari agudo.",
                        ],
                    },
                    {
                        "titulo": "Hepatitis virales agudas: interpretación serológica de precisión (VHA, VHB y VHC)",
                        "rotulos": [
                            "Hepatitis A: IgM aguda y curso autolimitado",
                            "Hepatitis B: HBsAg y el periodo ventana",
                            "Hepatitis B: vacunación vs infección resuelta",
                            "Hepatitis C: tamizaje anti-VHC + carga ARN",
                            "Hepatitis E y signos de alarma virales",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-ictericia",
                            "Tabla interpretativa de serología de hepatitis virales agudas y crónicas: VHA, VHB (incluyendo periodo ventana) y VHC.",
                        ),
                        "puntos": [
                            "El VHA (transmisión fecal-oral, nunca cronifica) se diagnostica con anti-VHA IgM positivo; anti-VHA IgG aislado traduce inmunidad pasada o vacuna.",
                            "En el panel del virus de la hepatitis B (VHB), el antígeno de superficie (HBsAg) señala infección activa (aguda si dura menos de 6 meses, crónica si persiste más de 6 meses), mientras que el anticuerpo anti-HBc IgM es el marcador definitivo de infección AGUDA y resulta indispensable para rescatar el diagnóstico durante el 'periodo ventana', cuando el HBsAg ya se depuró pero el anti-HBs todavía no aparece.",
                            "Para distinguir inmunidad vacunal frente a infección natural resuelta por VHB revisa ambos anticuerpos: anti-HBs positivo aislado con anti-HBc total negativo confirma inmunidad por VACUNACIÓN, mientras que anti-HBs positivo acompañado de anti-HBc total (IgG) positivo y HBsAg negativo demuestra infección pasada resuelta con inmunidad natural. Por su parte, HBeAg y niveles elevados de ADN-VHB reflejan replicación viral activa y alta infectividad.",
                            "En VHC el tamizaje es anti-VHC (negativo las primeras 6–8 semanas de infección aguda) y la confirmación obligatoria de infección activa es ARN-VHC por PCR; cronifica en 70–80 % pero cura >95 % con antivirales directos.",
                            "Investiga VHE (anti-VHE IgM) si panel A/B/C es negativo, sobre todo en embarazadas (alto riesgo fulminante). Vigila siempre INR y estado mental para detectar progresión a falla hepática aguda.",
                        ],
                    },
                    {
                        "titulo": "Obstrucción biliar extrahepática, ultrasonido y colangitis aguda (Criterios de Tokio)",
                        "rotulos": [
                            "Ultrasonido abdominal: primera línea en colestasis",
                            "Vía biliar dilatada vs no dilatada",
                            "Colangitis aguda: Criterios de Tokio (TG18)",
                            "Estratificación de gravedad TG18",
                            "Manejo: antibióticos IV y drenaje por CPRE",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-via-biliar-ictericia",
                            "Árbol biliar intra y extrahepático, sitios clásicos de obstrucción (coledocolitiasis, neoplasia periampular) y drenaje endoscópico en colangitis.",
                        ),
                        "puntos": [
                            "Ante todo paciente con ictericia de predominio directo o patrón colestásico (R <=2), el estudio de imagen de PRIMERA LÍNEA es el ultrasonido (USG) abdominal: es rápido, económico, libre de radiación y posee excelente sensibilidad para detectar dilatación de la vía biliar intrahepática o del colédoco (>6–7 mm en pacientes con vesícula intacta) y litiasis vesicular.",
                            "Si el USG muestra dilatación biliar se trata de colestasis EXTRAHEPÁTICA (coledocolitiasis, adenocarcinoma de cabeza de páncreas, colangiocarcinoma, ampuloma, estenosis benigna o síndrome de Mirizzi), prosiguiendo con CPRM o TC contrastada si se sospecha masa, o directamente con CPRE si hay obstrucción confirmada susceptible de drenaje. Si la vía biliar NO está dilatada (y la clínica no sugiere obstrucción aguda incipiente), aborda colestasis INTRAHEPÁTICA: DILI colestásico, sepsis, colangitis biliar primaria (anticuerpos antimitocondriales AMA), colangitis esclerosante primaria o infiltración hepática.",
                            "La urgencia máxima de la obstrucción biliar es la colangitis aguda ascendente. Debido a que la tríada clásica de Charcot (fiebre, ictericia, dolor en hipocondrio derecho) tiene sensibilidad limitada (~25–50 %) y la péntada de Reynolds (tríada + hipotensión + confusión) aparece tardíamente, el estándar diagnóstico actual son los Criterios de Tokio 2018 (TG18): A) Inflamación sistémica (fiebre >38 °C/escalofríos o leucocitos <4,000 o >10,000 o PCR >=1 mg/dL); B) Colestasis (bilirrubina >=2 mg/dL o FA/GGT/AST/ALT >1.5× LSN); C) Imagen (dilatación biliar o evidencia de causa como lito, estenosis o prótesis). Un criterio de A + uno de B + uno de C establece diagnóstico DEFINITIVO.",
                            "Los criterios TG18 clasifican la gravedad en tres grados para definir la urgencia del drenaje: grado III (grave: disfunción orgánica cardiovascular, neurológica, respiratoria, renal, hepática con INR >1.5 o plaquetas <100,000), grado II (moderada: >=2 de leucocitos >12k/<4k, fiebre >=39 °C, edad >=75 años, BT >=5 mg/dL o albúmina baja) y grado I (leve: sin criterios de II ni III).",
                            "El tratamiento de la colangitis aguda descansa en dos pilares simultáneos: 1) reanimación y antibióticos IV empíricos con cobertura para Gram negativos entéricos y anaerobios según gravedad y origen (p. ej., piperacilina-tazobactam, cefepima + metronidazol, o ceftriaxona + metronidazol en comunitaria leve); y 2) descompresión biliar mediante CPRE con esfinterotomía o stent (urgente tan pronto se estabilice en grado III, temprana <24–48 h en grado II, y electiva o si no responde en grado I).",
                        ],
                    },
                    {
                        "titulo": "Lesión hepática inducida por fármacos (DILI), ley de Hy y N-acetilcisteína",
                        "rotulos": [
                            "Interrogatorio obligatorio de fármacos y herbolaria",
                            "DILI intrínseco (paracetamol) vs idiosincrásico",
                            "Ley de Hy: marcador de mortalidad >=10 %",
                            "Definición de falla hepática aguda (FHA)",
                            "N-acetilcisteína en paracetamol y FHA no-paracetamol",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b5-svg-ictericia",
                            "Evaluación de hepatotoxicidad (DILI), criterios de alarma de la ley de Hy e indicaciones tempranas de N-acetilcisteína en falla hepática aguda.",
                        ),
                        "puntos": [
                            "La lesión hepática inducida por fármacos (DILI) es un diagnóstico de exclusión que exige sospecha activa e interrogatorio minucioso no solo de medicamentos recetados en los últimos 3 a 6 meses, sino de medicamentos de venta libre y productos de HERBOLARIA y suplementos dietéticos (tés para bajar de peso, extracto de té verde, suplementos deportivos), que en México y Latinoamérica representan una proporción creciente de hepatotoxicidad grave.",
                            "El DILI se clasifica en intrínseco (predecible, dosis-dependiente, latencia corta de horas a días; prototipo absoluto: paracetamol, cuyo metabolito reactivo NAPQI agota el glutatión hepático cuando la ingesta aguda supera 7.5–10 g o dosis repetidas >4 g/d) e idiosincrásico (impredecible, dependiente del huésped, latencia de días a meses; principales responsables: amoxicilina-clavulanato —causa #1 en occidente, patrón colestásico/mixto—, antifímicos isoniazida/rifampicina/pirazinamida, AINEs, anticonvulsivos y minociclina).",
                            "La Ley de Hy es la regla pronóstica más temida en DILI: se cumple cuando un fármaco provoca lesión hepatocelular con ALT o AST >3× LSN combinada con ictericia (bilirrubina total >2× LSN) en ausencia de obstrucción biliar o colestasis predominante (FA <2× LSN) y sin otra causa explicable. Cumplir la Ley de Hy conlleva un riesgo de mortalidad o necesidad de trasplante hepático de al menos 10 a 50 % y obliga a SUSPENDER DE INMEDIATO el fármaco sospechoso y hospitalizar para vigilancia estrecha.",
                            "Debes vigilar obsesivamente la aparición de falla hepática aguda (FHA), definida por la tríada de: 1) lesión hepática aguda grave, 2) coagulopatía (INR >=1.5) y 3) CUALQUIER grado de encefalopatía hepática, en un paciente SIN enfermedad hepática crónica ni cirrosis previa (duración <26 semanas). La FHA exige ingreso a UCI y contacto precoz con un centro de trasplante hepático.",
                            "La N-acetilcisteína (NAC) repone las reservas hepáticas de glutatión y neutraliza al NAPQI. En sobredosis aguda de paracetamol se guía con el nomograma de Rumack-Matthew a partir de las 4 horas postingesta (máxima eficacia si se inicia dentro de las primeras 8 horas, aunque beneficia incluso en presentaciones tardías o ingesta escalonada). Además, las guías AASLD y EASL recomiendan administrar NAC intravenosa en pacientes con falla hepática aguda NO relacionada con paracetamol en estadios tempranos de encefalopatía (grados I–II), porque mejora significativamente la supervivencia libre de trasplante.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 36 años sin hepatopatía previa acude 14 horas después de ingerir 18 gramos de paracetamol. Tiene ALT 1,420 U/L, bilirrubina 2.1 mg/dL, INR 1.7 y ligera somnolencia con asterixis (encefalopatía grado 1–2). ¿Qué diagnóstico de gravedad integra y qué tratamiento específico debes iniciar de inmediato?",
                            "respuesta": "Integra falla hepática aguda (lesión hepática aguda + INR >=1.5 + encefalopatía sin cirrosis previa) por hepatotoxicidad por paracetamol. Debes iniciar de inmediato N-acetilcisteína intravenosa (sigue siendo altamente benéfica incluso pasadas 8 horas), ingreso a UCI y referencia urgente a un centro de trasplante hepático.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Interpretación rápida del panel serológico de Hepatitis B (VHB)",
                    "columnas": [
                        "Escenario clínico",
                        "HBsAg",
                        "Anti-HBc IgM",
                        "Anti-HBc total (IgG)",
                        "Anti-HBs",
                    ],
                    "filas": [
                        ["Susceptible (no infectado, no vacunado)", "Negativo", "Negativo", "Negativo", "Negativo"],
                        ["Inmunidad por vacunación", "Negativo", "Negativo", "Negativo", "Positivo"],
                        ["Infección pasada resuelta (inmunidad natural)", "Negativo", "Negativo", "Positivo", "Positivo"],
                        ["Infección aguda activa", "Positivo", "Positivo", "Positivo", "Negativo"],
                        ["Infección aguda en periodo ventana", "Negativo", "Positivo", "Positivo", "Negativo"],
                        ["Infección crónica (>6 meses)", "Positivo", "Negativo", "Positivo", "Negativo"],
                    ],
                },
                "banderas_rojas": [
                    "Cumplir la Ley de Hy (ALT >3× LSN + bilirrubina >2× LSN sin colestasis por fármacos/herbolaria): mortalidad >=10 %; suspender de inmediato el agente causal y vigilar INR.",
                    "INR >=1.5 más cualquier grado de encefalopatía en un paciente sin cirrosis previa: falla hepática aguda — UCI, N-acetilcisteína y contacto inmediato con trasplante hepático.",
                    "Fiebre, ictericia y dilatación biliar con hipotensión, confusión o INR elevado (colangitis aguda grado III de Tokio): antibiótico IV de inmediato y drenaje biliar urgente por CPRE.",
                    "Confiar solo en anti-VHC en sospecha de hepatitis C aguda o no pedir paracetamol sérico ante transaminasas >1,000 U/L.",
                ],
                "perlas": [
                    "Usa el factor R = (ALT/LSN) ÷ (FA/LSN) desde la primera valoración: R >=5 es hepatocelular, R <=2 es colestásico y entre 2 y 5 es mixto.",
                    "Transaminasas >1,000 U/L reducen el diferencial principal a tres causas: isquémica (DHL altísima y caída veloz), paracetamol/tóxica y viral aguda.",
                    "En hepatitis B aguda en periodo ventana, el HBsAg ya se negativizó y el anti-HBs aún no surge: el marcador que rescata el diagnóstico es el anti-HBc IgM.",
                    "La N-acetilcisteína no solo salva vidas en intoxicación por paracetamol: también mejora la supervivencia libre de trasplante en falla hepática aguda no-paracetamol temprana.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque de Gastroenterología y Hepatología R1 con uno de los ejercicios diagnósticos más satisfactorios de la Medicina Interna: el abordaje sistemático de la ictericia y la elevación de transaminasas. Hoy convertiremos un panel de pruebas hepáticas en un algoritmo limpio que detecta urgencias biliares, hepatitis virales y hepatotoxicidad mortal sin perder tiempo.",
                "puentes": [
                    "Empecemos por el primer cruce de caminos: distinguir hiperbilirrubinemia indirecta —donde pensamos en hemólisis y síndrome de Gilbert— de la directa con coluria, sin olvidar mirar INR y albúmina como verdaderas pruebas de síntesis.",
                    "Ahora aprendamos a hablar con precisión calculando el factor R para separar lesión hepatocelular, colestásica y mixta, y a confirmar el origen hepático de la fosfatasa alcalina con GGT.",
                    "Cuando las transaminasas rebasan mil unidades por litro el reloj corre rápido: revisemos la tríada clásica de hepatitis isquémica, paracetamol y hepatitis viral aguda, más el paso agudo de un cálculo biliar.",
                    "Pasemos a la interpretación serológica de las hepatitis virales agudas A, B y C, poniendo especial atención al famoso periodo ventana del virus B y a la necesidad del ARN en hepatitis C.",
                    "A continuación abordaremos la colestasis extrahepática con el ultrasonido como primera línea y los Criterios de Tokio para diagnosticar y drenar a tiempo una colangitis aguda.",
                    "Para concluir, revisaremos la lesión hepática inducida por fármacos y herbolaria, la ley de Hy como bandera roja de mortalidad y el uso oportuno de N-acetilcisteína en paracetamol y falla hepática aguda.",
                ],
                "cierre": "Cada vez que veas a un paciente ictérico o con transaminasas elevadas, sigue tus cuatro pasos en orden: fracciona la bilirrubina, calcula el factor R, investiga tóxicos, virus o isquemia si supera mil, y revisa siempre el INR y el estado mental para no pasar por alto una falla hepática aguda ni una colangitis.",
            },
            "guias": [
                {
                    "nombre": "ACG Clinical Guideline: Evaluation of Abnormal Liver Chemistries (Kwo et al., Am J Gastroenterol)",
                    "anio": 2017,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/27995906/",
                },
                {
                    "nombre": "ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury (Chalasani et al., Am J Gastroenterol)",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/33929376/",
                },
                {
                    "nombre": "Tokyo Guidelines 2018: Diagnostic Criteria and Severity Grading of Acute Cholangitis (Kiriyama et al., J Hepatobiliary Pancreat Sci)",
                    "anio": 2018,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/29032610/",
                },
                {
                    "nombre": "EASL Clinical Practical Guidelines on the Management of Acute (Fulminant) Liver Failure (Wendon et al., J Hepatol)",
                    "anio": 2017,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/28417882/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué caracteriza a la hiperbilirrubinemia indirecta aislada frente a la directa en el examen general de orina?",
                    "La indirecta viaja unida a albúmina, NO se filtra en el glomérulo y cursa sin coluria (causas: hemólisis y síndrome de Gilbert); la directa es hidrosoluble y produce coluria.",
                ),
                card(
                    "¿Cuál es el defecto genético y el comportamiento clínico del síndrome de Gilbert?",
                    "Polimorfismo benigno de la enzima UGT1A1 (5–10 % de adultos): bilirrubina indirecta aislada <4 mg/dL que sube con ayuno, estrés o infecciones, sin hemólisis y con PFH normales.",
                ),
                card(
                    "¿Cómo se calcula el factor R y qué puntos de corte definen los patrones de lesión hepática?",
                    "R = (ALT / LSN_ALT) ÷ (FA / LSN_FA). R >=5: hepatocelular; R <=2: colestásico; 2 < R < 5: mixto.",
                ),
                card(
                    "¿Cómo confirmas que una elevación aislada de fosfatasa alcalina (FA) es de origen hepatobiliar y no óseo?",
                    "Midiendo gamma-glutamil transferasa (GGT): GGT elevada confirma origen hepatobiliar; GGT normal apunta a origen óseo o placentario.",
                ),
                card(
                    "¿Cuáles son las tres causas principales de elevación extrema de transaminasas >1,000 U/L?",
                    "1) Hepatitis isquémica ('hígado de choque', DHL muy alta y caída veloz); 2) toxicidad aguda por fármacos/paracetamol; 3) hepatitis viral aguda.",
                ),
                card(
                    "¿Qué patrón serológico de VHB corresponde a una infección aguda en el 'periodo ventana'?",
                    "HBsAg negativo, anti-HBs negativo y anti-HBc IgM POSITIVO.",
                ),
                card(
                    "¿Cómo diferencias en serología de VHB inmunidad por vacunación frente a infección pasada resuelta?",
                    "Vacunación: SOLO anti-HBs positivo (anti-HBc total negativo). Infección pasada resuelta: anti-HBs positivo Y anti-HBc total positivo (HBsAg negativo).",
                ),
                card(
                    "¿Qué estudio confirma infección activa por virus de la hepatitis C tras un tamizaje anti-VHC positivo (o en sospecha aguda temprana)?",
                    "La detección de ARN-VHC (carga viral por PCR), ya que el anti-VHC no distingue infección curada de activa y puede tardar 6–8 semanas en positivizarse.",
                ),
                card(
                    "¿Cuál es el estudio de imagen de primera línea en ictericia colestásica o hiperbilirrubinemia directa?",
                    "Ultrasonido (USG) abdominal de hígado y vías biliares, para evaluar dilatación biliar intra/extrahepática y litiasis vesicular.",
                ),
                card(
                    "¿Cuáles son los tres componentes de los Criterios de Tokio (TG18) para diagnóstico definitivo de colangitis aguda?",
                    "A) Inflamación sistémica (fiebre/leucocitosis/PCR); B) Colestasis (BT >=2 o PFH >1.5× LSN); C) Imagen (dilatación biliar o causa: lito/estenosis). Requiere 1 de cada grupo.",
                ),
                card(
                    "¿Qué define la Ley de Hy en lesión hepática inducida por fármacos (DILI) y qué pronóstico implica?",
                    "ALT/AST >3× LSN + bilirrubina total >2× LSN sin colestasis significativa (FA <2× LSN) ni otra causa -> predice mortalidad o trasplante >=10 %; suspender el fármaco de inmediato.",
                ),
                card(
                    "¿Cuáles son los criterios que definen falla hepática aguda (FHA) y qué papel tiene la N-acetilcisteína?",
                    "Lesión hepática aguda + INR >=1.5 + encefalopatía hepática en paciente SIN cirrosis previa. La NAC es el antídoto en paracetamol y también mejora la supervivencia en FHA no-paracetamol temprana.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un estudiante de medicina de 23 años acude por ictericia conjuntival leve tras una semana de guardias con poco sueño y ayuno prolongado. Niega coluria. Laboratorios: Hb 15.2 g/dL, reticulocitos 0.9 %, haptoglobina normal, DHL normal, AST 22 U/L, ALT 24 U/L, FA 78 U/L, bilirrubina total 3.1 mg/dL (directa 0.3 mg/dL). ¿Cuál es el diagnóstico más probable?",
                    [
                        "Síndrome de Gilbert",
                        "Hepatitis viral A aguda anictérica",
                        "Coledocolitiasis incipiente",
                        "Anemia hemolítica autoinmune",
                    ],
                    0,
                    "Hiperbilirrubinemia indirecta aislada (<4 mg/dL), sin coluria, con pruebas de hemólisis y PFH completamente normales que se acentúa con ayuno o estrés es clásica del síndrome de Gilbert.",
                ),
                preg(
                    "Una paciente de 45 años consulta por ictericia y fatiga; sus laboratorios muestran ALT 360 U/L (LSN 40), FA 120 U/L (LSN 120) y bilirrubina total 3.4 mg/dL. ¿Cuál es su factor R y qué patrón de lesión hepática presenta?",
                    [
                        "Factor R = 1.0 (patrón colestásico)",
                        "Factor R = 3.0 (patrón mixto)",
                        "Factor R = 9.0 (patrón hepatocelular)",
                        "Factor R = 0.33 (patrón obstructivo)",
                    ],
                    2,
                    "ALT/LSN = 360/40 = 9.0; FA/LSN = 120/120 = 1.0; R = 9.0 ÷ 1.0 = 9.0. Como R >=5, corresponde a un patrón francamente hepatocelular.",
                ),
                preg(
                    "Un varón de 72 años con insuficiencia cardiaca sufre un episodio de hipotensión (PA 68/40 mmHg por 3 horas) secundario a fibrilación auricular rápida. A las 24 horas presenta AST 3,850 U/L, ALT 3,120 U/L, DHL 4,900 U/L e INR 1.4; a las 72 horas, ya estabilizado, sus transaminasas caen a 820 U/L. ¿Cuál es la etiología más probable?",
                    [
                        "Hepatitis C aguda",
                        "Hepatitis isquémica ('hígado de choque')",
                        "Colangitis biliar primaria",
                        "Síndrome de Gilbert exacerbado",
                    ],
                    1,
                    "El antecedente de hipoperfusión/choque, el ascenso súbito de transaminasas >1,000 U/L con DHL masivamente elevada (ALT/DHL <1.5) y el descenso rápido al corregir hemodinamia son la firma de la hepatitis isquémica.",
                ),
                preg(
                    "Un paciente de 31 años acude por ictericia tras 3 semanas de malestar general. Su panel viral reporta: anti-VHA IgM negativo, anti-VHC negativo, HBsAg negativo, anti-HBs negativo y anti-HBc IgM POSITIVO. ¿Cómo interpretas este resultado?",
                    [
                        "Inmunidad secundaria a vacunación previa contra VHB",
                        "Hepatitis B crónica inactiva",
                        "Hepatitis B aguda en el periodo ventana",
                        "Resultado falso positivo sin significado clínico",
                    ],
                    2,
                    "Durante el periodo ventana de la hepatitis B aguda, el HBsAg ya se depuró y el anti-HBs aún no aparece, siendo el anti-HBc IgM el único marcador serológico diagnóstico.",
                ),
                preg(
                    "Una enfermera recibe su esquema completo de vacunación contra hepatitis B hace 6 meses y se realiza un panel serológico de control. ¿Qué combinación confirma inmunidad exitosa por vacunación?",
                    [
                        "HBsAg positivo, anti-HBc total positivo, anti-HBs negativo",
                        "HBsAg negativo, anti-HBc total negativo, anti-HBs positivo",
                        "HBsAg negativo, anti-HBc total positivo, anti-HBs positivo",
                        "HBsAg negativo, anti-HBc IgM positivo, anti-HBs negativo",
                    ],
                    1,
                    "La vacuna recombinante contiene exclusivamente antígeno de superficie (HBsAg), por lo que genera anti-HBs positivo aislado con anti-HBc negativo.",
                ),
                preg(
                    "Un hombre de 69 años ingresa con fiebre de 39.2 °C, escalofríos, ictericia (BT 6.4 mg/dL, directa 5.5), FA 480 U/L, leucocitos 17,200/mm³, PA 84/52 mmHg, somnolencia y USG con colédoco dilatado de 12 mm con un cálculo distal. Según los Criterios de Tokio (TG18), ¿cuál es el diagnóstico, grado y conducta correcta?",
                    [
                        "Colangitis aguda grado I (leve); dar ciprofloxacino oral y observar 7 días",
                        "Hepatitis viral aguda; solicitar serología y evitar cualquier procedimiento biliar",
                        "Colecistitis crónica no complicada; programar cirugía electiva en 2 meses",
                        "Colangitis aguda grado III (grave); iniciar reanimación, antibióticos IV empíricos de inmediato y drenaje biliar urgente por CPRE",
                    ],
                    3,
                    "Cumple los 3 pilares de TG18 (A inflamación + B colestasis + C imagen) y presenta disfunción cardiovascular y neurológica (grado III grave), requiriendo antibiótico IV inmediato y CPRE urgente.",
                ),
                preg(
                    "Una mujer de 48 años inicia un suplemento herbolario 'quemagrasa' y amoxicilina-clavulanato hace 3 semanas. Acude ictérica con ALT 520 U/L (LSN 40, >12×), FA 140 U/L (LSN 120, 1.1×) y bilirrubina total 5.6 mg/dL (LSN 1.2, >4.5×), con USG y panel viral negativos. ¿Qué concepto pronóstico aplica y qué acción es prioritaria?",
                    [
                        "Es una elevación benigna adaptativa; puede continuar ambos productos bajo vigilancia ambulatoria",
                        "Cumple la Ley de Hy (mortalidad/trasplante >=10 %); suspender de inmediato los agentes sospechosos, hospitalizar y vigilar INR y estado neurológico",
                        "Indica obstrucción biliar maligna; programar CPRE urgente hoy mismo",
                        "Confirma hepatitis alcohólica crónica; iniciar prednisolona sin suspender los suplementos",
                    ],
                    1,
                    "ALT >3× LSN + BT >2× LSN en ausencia de colestasis predominante (FA <2× LSN) por DILI cumple la Ley de Hy, presagiando alta mortalidad y exigiendo retiro inmediato y vigilancia hospitalaria.",
                ),
                preg(
                    "Un varón de 29 años sin antecedentes hepáticos desarrolla falla hepática aguda (ALT 2,400 U/L, INR 2.2, encefalopatía West Haven grado 1–2) secundaria a hepatitis aguda por VHB/fármaco no-paracetamol (niveles de paracetamol indetectables). Además de manejo en UCI y contacto con centro de trasplante, ¿qué intervención farmacológica temprana mejora su supervivencia libre de trasplante?",
                    [
                        "Administrar megadosis de vitamina K y plasma fresco congelado de rutina cada 6 horas",
                        "Iniciar prednisona 1 mg/kg/día empírica en toda falla hepática aguda",
                        "Evitar N-acetilcisteína porque solo sirve cuando hay paracetamol detectable",
                        "Administrar N-acetilcisteína intravenosa",
                    ],
                    3,
                    "Los ensayos aleatorizados y las guías AASLD/EASL respaldan la administración de N-acetilcisteína IV también en falla hepática aguda no-paracetamol con encefalopatía temprana (grados I–II) por mejorar la supervivencia libre de trasplante.",
                ),
            ],
            "caso": {
                "titulo": "Ictericia aguda y elevación de transaminasas durante tratamiento antituberculoso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a una mujer de 37 años sin hepatopatía previa que hace 4 semanas inició esquema antifímico (isoniazida, rifampicina, pirazinamida y etambutol) por tuberculosis pulmonar. Desde hace 3 días refiere náuseas, astenia intensa, orina muy oscura y coloración amarilla en ojos. Está orientada, afebril, PA 112/70 mmHg. Laboratorios: ALT 580 U/L (LSN 40), AST 490 U/L (LSN 40), FA 135 U/L (LSN 120), BT 5.4 mg/dL (directa 4.5), INR 1.3, albúmina 3.8 g/dL. ¿Cuál es tu interpretación inicial del patrón bioquímico y tu acción inmediata?",
                        "opciones": [
                            {
                                "t": "Factor R = 12.9 (patrón hepatocelular) que cumple criterios de la Ley de Hy (ALT >3× LSN + BT >2× LSN sin colestasis); suspender de inmediato los fármacos hepatotóxicos (isoniazida, rifampicina y pirazinamida), hospitalizar y descartar otras causas (panel viral, USG, paracetamol)",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente razonamiento. Calculaste correctamente el factor R hepatocelular, reconociste la Ley de Hy (riesgo de mortalidad/trasplante >=10 %) y suspendiste de inmediato los antifímicos hepatotóxicos sin esperar.",
                            },
                            {
                                "t": "Mantener el esquema antifímico completo porque el INR todavía está en 1.3 y solo reevaluar PFH en 2 semanas por consulta externa",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Muy peligroso. Continuar fármacos hepatotóxicos en un paciente sintomático que ya cumple la Ley de Hy puede precipitar falla hepática fulminante fatal.",
                            },
                            {
                                "t": "Solicitar CPRE urgente porque la bilirrubina directa es 4.5 mg/dL y tiene coluria",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. La hiperbilirrubinemia directa ocurre tanto en daño hepatocelular como en colestasis; aquí el factor R es 12.9 (francamente hepatocelular) y la FA es casi normal.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Hospitalizas a la paciente y suspendes los antifímicos hepatotóxicos. El USG abdominal reporta parénquima homogéneo sin dilatación de la vía biliar ni litos; el panel viral (anti-VHA IgM, HBsAg, anti-HBc IgM, anti-VHC, ARN-VHC) y niveles de paracetamol resultan negativos. Sin embargo, a las 36 horas del ingreso notas que está letárgica, desorientada en fecha, con asterixis (West Haven grado 2), su ALT sube a 1,350 U/L y su INR alcanza 2.1. ¿Qué diagnóstico integra ahora y qué manejo de urgencia activas?",
                        "opciones": [
                            {
                                "t": "Evolucionó a falla hepática aguda (lesión hepática aguda + INR >=1.5 + encefalopatía sin cirrosis previa); trasladar a UCI, iniciar N-acetilcisteína intravenosa, vigilancia estricta de glucemia/edema cerebral y contactar de inmediato a un centro de trasplante hepático",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Conducta salvadora. Reconociste la transición a FHA por DILI idiosincrásico, iniciaste NAC IV (indicada en FHA no-paracetamol temprana grados I–II) y activaste oportunamente UCI y referencia a trasplante.",
                            },
                            {
                                "t": "Administrar plasma fresco congelado cada 8 horas para normalizar el INR y mantener en piso general con observación",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error crítico. En FHA sin sangrado activo NO se transfunde plasma profiláctico porque borra el principal marcador pronóstico (INR) y sobrecarga volumen; además, la paciente requiere UCI y valoración de trasplante.",
                            },
                            {
                                "t": "Iniciar haloperidol o lorazepam IV para la confusión y dar lactulosa sola sin avisar a UCI",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Contraindicado. Los sedantes enmascaran la progresión neurológica hacia edema cerebral y empeoran la encefalopatía en la FHA.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Gracias al manejo intensivo y la N-acetilcisteína temprana, al sexto día la paciente recupera estado neurológico normal, el INR desciende a 1.2 y la ALT baja a 160 U/L sin requerir trasplante. Todavía necesita completar su tratamiento antituberculoso. ¿Cuál es el principio seguro para su seguimiento?",
                        "opciones": [
                            {
                                "t": "Registrar el evento adverso grave en el expediente (evitando reexponer a pirazinamida/agente responsable si hubo FHA), coordinar con Infectología/Neumología un esquema antituberculoso alternativo no hepatotóxico o reintroducción altamente vigilada solo tras normalización completa de PFH",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente juicio clínico y de seguridad del paciente. Tras una hepatotoxicidad grave que progresó a FHA, la reexposición imprudente puede ser mortal; la selección del esquema alterno se coordina en equipo multidisciplinario.",
                            },
                            {
                                "t": "Reiniciar mañana mismo los cuatro fármacos simultáneamente a dosis plena para no perder días de tratamiento",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inaceptable: reintroducir todos los hepatotóxicos juntos tras un episodio de FHA por DILI conlleva un riesgo gravísimo de recurrencia fulminante.",
                            },
                            {
                                "t": "Suspender de por vida cualquier tratamiento contra la tuberculosis pulmonar activa",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto. La tuberculosis activa requiere tratamiento efectivo; existen fármacos de menor hepatotoxicidad (como etambutol, fluoroquinolonas, aminoglucósidos/linezolid) que Infectología puede combinar de forma segura.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia clínica. Aplicaste el factor R, identificaste la Ley de Hy, retiraste a tiempo los hepatotóxicos, diagnosticaste la falla hepática aguda e indicaste N-acetilcisteína y referencia oportuna a UCI y trasplante.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(5, build_lessons(), anio="R1")
