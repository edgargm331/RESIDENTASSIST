"""Generador de Ginecología y Obstetricia R2 Bloque 1: Obstetricia de Alto Riesgo I (Complicaciones Médicas).
Produce apps/study/galeria/gyo-r2-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r2-b1-svg-preeclampsia-hellp",
        "Preeclampsia severa, eclampsia y síndrome de HELLP",
        "Disfunción placentaria · Crisis ACOG CO 767 · MgSO4 renal · Momento de interrupción",
        [
            (
                "PREVENCIÓN",
                "AAS 150 mg nocturno sem 12 a 36",
                "GPC-IMSS-028-22, FIGO e ISSHP recomiendan 150 mg/noche desde sem 12 (antes de 16) a 36 en alto riesgo; ACOG y USPSTF usan 81 mg/día.",
            ),
            (
                "DIAGNÓSTICO",
                "Criterios de severidad y tríada HELLP",
                "TA >=160/110, plaquetas <100 mil, Cr >1.1, transaminasas >=2x LSN, edema pulmonar o clínica cerebral. HELLP: LDH >=600, AST >=70 y plaq <100 mil.",
            ),
            (
                "CRISIS Y MGSO4",
                "ACOG CO 767 y ajuste renal de magnesio",
                "Labetalol 20-40-80 mg IV, hidralazina 5-10 mg IV o nifedipino LI 10-20 mg VO. MgSO4 4-6 g IV; con Cr >1.1 o diuresis <30 mL/h bajar a 1 g/h o parar.",
            ),
            (
                "INTERRUPCIÓN",
                "Estabilizar primero, nacer después",
                "Sin severidad: >=37 sem; con severidad: >=34 sem. Antes de 34 sem, expectante solo estable en tercer nivel; nunca operar en convulsión activa.",
            ),
        ],
        nota="Mantenimiento crónico: labetalol 100-200 mg c/12 h o nifedipino LP 30-60 mg c/24 h; prohibidos IECA y ARA-II.",
    )
    write_clinical_svg(
        "gyo-r2-b1-svg-diabetes-embarazo",
        "Diabetes gestacional y pregestacional",
        "Tamizaje 1 vs 2 pasos · Metas glucémicas · Insulina vs metformina · CAD y posparto",
        [
            (
                "TAMIZAJE 24-28",
                "Un paso (75 g) frente a dos pasos (50/100 g)",
                "CTOG 75 g: ayuno >=92, 1 h >=180 o 2 h >=153 mg/dL (1 valor). Dos pasos: 50 g >=130-140 y CTOG 100 g con >=2 valores altos (95/180/155/140).",
            ),
            (
                "METAS DIARIAS",
                "Nutrición médica y control glucémico",
                "Ayuno <95 mg/dL, 1 h posprandial <140 mg/dL y 2 h <120 mg/dL. En diabetes tipo 1 o 2, tiempo en rango 63-140 mg/dL >70 % y HbA1c <6.0 %.",
            ),
            (
                "FÁRMACOS",
                "Insulina preferida y límite renal metformina",
                "Insulina no cruza placenta y es primera línea. Metformina máx 1,000 mg/día con TFG 30-44 y contraindicada <30. Dar AAS 150 mg/noche en pregestacional.",
            ),
            (
                "CAD Y POSPARTO",
                "Potasio >=3.5 y reclasificación 4-12 sem",
                "CAD obstétrica puede ser euglucémica; no iniciar insulina con K <3.5 mEq/L. Tras el parto, realizar CTOG 75 g entre semanas 4 y 12 para reclasificar.",
            ),
        ],
        nota="Intraparto: mantener glucosa materna 70-110 mg/dL para reducir hipoglucemia neonatal; lactancia disminuye riesgo futuro.",
    )
    write_clinical_svg(
        "gyo-r2-b1-svg-tiroides-hemato-les",
        "Tiroides, hematología y autoinmunidad obstétrica",
        "PTU vs metimazol · Anemia y trombocitopenia · LES, hidroxicloroquina y SAF",
        [
            (
                "TIROIDES",
                "Levotiroxina +25-30 % y PTU en 1er trimestre",
                "En hipotiroidismo previo subir dosis temprano y vigilar TSH trimestral. En Graves usar PTU en primer trimestre y metimazol después; meta T4L alta normal.",
            ),
            (
                "ANEMIA Y HIERRO",
                "Cortes Hb <11.0 / <10.5 y hierro IV",
                "Ferropenia con ferritina <30 ng/mL: hierro oral en días alternos. Usar hierro IV ante intolerancia o anemia tardía moderada-grave; transfundir si Hb <7.",
            ),
            (
                "PLAQUETAS",
                "Gestacional frente a PTI y microangiopatía",
                "Gestacional es leve (>70-80 mil) y asintomática. En PTI tratar si <30 mil o parto (>=50 mil vaginal/cesárea; >=70-80 mil neuroaxial). Descartar HELLP.",
            ),
            (
                "LES Y SAF",
                "Hidroxicloroquina continua, AAS y HBPM",
                "Mantener hidroxicloroquina, azatioprina o prednisona baja; prohibidos micofenolato y metotrexato. SAF obstétrico: AAS 150 mg/noche más HBPM.",
            ),
        ],
        nota="Con anti-Ro/SSA vigilar bloqueo cardíaco fetal (16-26 sem). Evitar estrógenos combinados en SAF o LES con aPL.",
    )
    write_clinical_svg(
        "gyo-r2-b1-svg-cardio-nefro-tev",
        "Cardiopatía, nefropatía y enfermedad tromboembólica",
        "Clasificación mWHO · ERC e hipertensión · Estratificación ESC 2019 · HBPM y ASRA 2025",
        [
            (
                "RIESGO MWHO",
                "Clase IV contraindica embarazo electivo",
                "Hipertensión pulmonar, Eisenmenger, FEVI <30 %, aorta dilatada o estenosis mitral severa sintomática elevan mortalidad materna hasta 40-100 %.",
            ),
            (
                "ERC Y FÁRMACOS",
                "Suspender IECA/ARA-II y ajustar MgSO4",
                "Creatinina >0.9 mg/dL ya es anormal. Cambiar a labetalol o nifedipino LP, dar AAS 150 mg/noche, evitar gentamicina si TFG <30 y ajustar MgSO4.",
            ),
            (
                "TEV Y TEP",
                "Ultrasonido compresivo, V/Q o angio-TAC",
                "Dímero D no descarta en segundo ni tercer trimestre. En TEP aplicar ESC 2019; sPESI 0 con VD dilatado y troponina alta es riesgo intermedio-alto.",
            ),
            (
                "HBPM Y PARTO",
                "Ventanas ASRA 2025 y sin DOACs",
                "HBPM es elección; warfarina se evita sem 6-12 y DOACs están prohibidos. Pausa pre-neuroaxial: >=12 h profiláctica, >=24 h terapéutica; 6 sem posparto.",
            ),
        ],
        nota="Evitar bolos rápidos de oxitocina en cardiopatía; en HPP usar 20-40 UI/1,000 mL en infusión IV lenta.",
    )
    write_clinical_svg(
        "gyo-r2-b1-svg-torch-vertical",
        "Infecciones perinatales: TORCH y triple eliminación",
        "Sífilis, VIH y VHB · Toxoplasmosis, rubéola y CMV · VHS, varicela y vacunas",
        [
            (
                "SÍFILIS",
                "Penicilina G benzatínica: única eficaz",
                "2.4 M UI IM x1 (temprana) o x3 semanales (tardía/desconocida). Si alergia: desensibilizar obligatoriamente. Vigilar Jarisch-Herxheimer y títulos 4x.",
            ),
            (
                "VIH Y VHB",
                "Supresión viral, cesárea y HBIG al nacer",
                "VIH con carga >1,000 o desconocida a 34-36 sem: cesárea sem 38 más ZDV IV. VHB con ADN >200,000 UI/mL: TDF desde sem 28-32 más HBIG y vacuna <12 h.",
            ),
            (
                "TOXO Y CMV",
                "Avidez IgG y NAAT en líquido amniótico",
                "Toxoplasmosis: espiramicina o pirimetamina-sulfadiazina fetal. CMV: NAAT >=21 sem y considerar valaciclovir especializado en primer trimestre.",
            ),
            (
                "VHS Y SEPSIS",
                "Supresión sem 36, vacunas y SMFM 47",
                "VHS: aciclovir/valaciclovir sem 36; cesárea si lesión activa. Vacunas inactivadas seguras (Tdpa 20-36 sem); SRP viva prohibida. Sepsis: bolo 1-2 L.",
            ),
        ],
        nota="SGB positivo exige profilaxis intraparto siempre (ACOG CO 797), sin condicionarla a rotura de membranas >=18 horas.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b1-preeclampsia-severa-hellp",
            "numero": 1,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Preeclampsia severa, eclampsia y síndrome de HELLP",
            "subtitulo": "Fisiopatología placentaria y desbalance angiogénico, profilaxis con ácido acetilsalicílico, criterios de severidad y HELLP, estabilización antihipertensiva, sulfato de magnesio con ajuste renal y momento óptimo de interrupción",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Remodelación anormal de arterias espirales, desbalance sFlt-1/PlGF, crisis hipertensiva ACOG CO 767, sulfato de magnesio con vigilancia renal, criterios de HELLP y manejo posparto seguro",
            "preguntaInicial": "Ingresa una primigesta de 31+4 semanas con cefalea holocraneana persistente, fosfenos, tensión arterial de 168/112 mmHg confirmada a los 15 minutos, plaquetas de 84,000/µL y creatinina de 1.3 mg/dL: ¿qué secuencia farmacológica inmediata aplicas para evitar enfermedad vascular cerebral y eclampsia, cómo ajustas el sulfato de magnesio y qué define si puedes esperar maduración pulmonar?",
            "resumen": {
                "intro": "La preeclampsia severa, la eclampsia y el síndrome de HELLP figuran entre las principales causas de mortalidad materna prevenible en México. El residente de segundo año debe integrar la fisiopatología angiogénica con decisiones oportunas: reconocer daño a órgano blanco antes del colapso, controlar la crisis hipertensiva en menos de sesenta minutos, ajustar con seguridad el sulfato de magnesio en falla renal y definir el momento exacto de interrupción.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología placentaria, angiogénesis y profilaxis con ácido acetilsalicílico",
                        "rotulos": [
                            "Remodelación defectuosa en dos etapas",
                            "Desbalance sFlt-1 frente a PlGF",
                            "Tamizaje multiparamétrico del primer trimestre",
                            "Profilaxis nocturna con AAS 150 mg",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b1-svg-preeclampsia-hellp",
                            "Resumen clínico de prevención con AAS 150 mg, criterios de severidad y HELLP, estabilización con antihipertensivos y MgSO4 renal, y momento de interrupción.",
                        ),
                        "puntos": [
                            "El modelo clásico plantea dos etapas: primero ocurre invasión insuficiente del citotrofoblasto extravelloso hacia las arterias espirales uterinas durante la placentación temprana, dejando vasos estrechos de alta resistencia. Esa hipoperfusión intermitente genera estrés oxidativo y liberación de mediadores antiangiogénicos hacia la circulación materna, originando disfunción endotelial sistémica en el segundo y tercer trimestre. El Doppler de arterias uterinas con índice de pulsatilidad elevado refuerza la detección precoz de pacientes de alto riesgo antes de las manifestaciones clínicas.",
                            "La placenta isquémica libera exceso de tirosina cinasa soluble similar a fms-1 (sFlt-1) y endoglina soluble, que secuestran al factor de crecimiento placentario (PlGF) y al factor de crecimiento endotelial vascular. Un cociente sFlt-1/PlGF <=38 posee alto valor predictivo negativo a una semana para descartar preeclampsia en pacientes con sospecha clínica entre las semanas 24 y 36+6.",
                            "La endoteliosis glomerular explica la proteinuria, la activación plaquetaria induce microtrombos hepáticos y renales, y la pérdida de autorregulación cerebral precipita encefalopatía posterior reversible antes de la eclampsia. Factores mayores como preeclampsia previa, hipertensión crónica, diabetes pregestacional, nefropatía, lupus o síndrome antifosfolípido y embarazo múltiple obligan a realizar cribado multiparamétrico temprano.",
                            "GPC-IMSS-028-22, FIGO e ISSHP recomiendan ácido acetilsalicílico 150 mg/día nocturno desde semana 12 (antes de la 16) hasta semana 36 con >=1 factor alto o >=2 moderados, ya que en esa ventana favorece la remodelación placentaria. Como referencia, ACOG y USPSTF indican 81 mg/día y la guía previa IMSS-020-08 señalaba 100 mg/día antes de la semana 16.",
                        ],
                    },
                    {
                        "titulo": "Criterios diagnósticos de severidad, síndrome de HELLP y diferenciales críticos",
                        "rotulos": [
                            "Definición de preeclampsia y severidad",
                            "Diagnóstico estricto de síndrome de HELLP",
                            "Clasificación operativa de Mississippi",
                            "Diferenciales: hígado graso agudo, PTT y SHU",
                        ],
                        "puntos": [
                            "Tras la semana 20, preeclampsia exige TA >=140/90 mmHg en dos tomas (>=4 h) más proteinuria (>=300 mg/24 h, índice proteína/creatinina >=0.3 o tira >=2+). Sin proteinuria, basta cualquier criterio de severidad: plaquetas <100,000/µL, creatinina >1.1 mg/dL (o doble basal), transaminasas >=2x LSN, edema pulmonar o síntomas cerebrales o visuales persistentes refractarios a tratamiento.",
                            "La hipertensión severa (>=160/110 mmHg confirmada a los 15 minutos) constituye una emergencia obstétrica incluso sin proteinuria ni cefalea. El dolor persistente en epigastrio o hipocondrio derecho sin otra causa refleja distensión de la cápsula de Glisson, necrosis periportal y riesgo elevado de hematoma subcapsular hepático o rotura potencialmente mortal.",
                            "El síndrome de HELLP integra hemólisis microangiopática (LDH >=600 UI/L con esquistocitos o haptoglobina baja), elevación hepática (AST o ALT >=2x LSN o >=70 UI/L) y plaquetas <100,000/µL según Tennessee. La clasificación de Mississippi estratifica por plaquetas en clase 1 (<=50,000/µL), clase 2 (50,001–100,000/µL) y clase 3 (100,001–150,000/µL) para estimar gravedad hemorrágica.",
                            "Entre los diferenciales críticos, el hígado graso agudo del embarazo destaca por hipoglucemia severa, hiperbilirrubinemia, encefalopatía, coagulopatía desproporcionada y >=6 criterios de Swansea. La púrpura trombocitopénica trombótica (ADAMTS13 <10 %) y el síndrome hemolítico urémico atípico no remiten tras el parto y exigen plasmaféresis o bloqueo del complemento. Ante duda diagnóstica, solicita frotis periférico, bilirrubinas, fibrinógeno, tiempos de coagulación y glucosa capilar cada cuatro a seis horas para vigilar progresión hacia falla multiorgánica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una gestante de 33 semanas acude con epigastralgia intensa, presión arterial de 148/94 mmHg, tira urinaria negativa, plaquetas de 62,000/µL, AST de 190 UI/L y LDH de 890 UI/L. ¿Cumple criterios diagnósticos de preeclampsia severa y HELLP pese a no tener proteinuria?",
                            "respuesta": "Sí. La ausencia de proteinuria no descarta preeclampsia cuando hay daño hematológico y hepático severo. Además reúne la tríada completa de HELLP (clase 2 de Mississippi) y exige estabilización inmediata con sulfato de magnesio y planeación de nacimiento expedito.",
                        },
                    },
                    {
                        "titulo": "Estabilización hemodinámica y terapia antihipertensiva aguda y de mantenimiento",
                        "rotulos": [
                            "Algoritmo agudo ACOG CO 767",
                            "Elección entre labetalol, hidralazina y nifedipino",
                            "Esquemas orales de mantenimiento seguros",
                            "Manejo restrictivo de líquidos parenterales",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Evaluación clínica de preeclampsia severa y HELLP integrando lesión endotelial multisistémica, control antihipertensivo rápido y protección hepatorrenal.",
                        ),
                        "puntos": [
                            "Toda TA sostenida >=160/110 mmHg durante 15 minutos exige antihipertensivo en los primeros 30 a 60 minutos para reducir el riesgo de hemorragia intracerebral materna. La meta es descender gradualmente a 140–150/90–100 mmHg, evitando caídas >25 % que comprometan la perfusión uteroplacentaria y provoquen desaceleraciones fetales.",
                            "Según ACOG CO 767: labetalol IV 20 → 40 → 80 mg cada 10 minutos (máximo acumulado 300 mg; evitar en asma activa o bradicardia); hidralazina 5–10 mg IV cada 20 minutos (si no responde tras 20 mg, cambiar fármaco); o nifedipino de liberación inmediata 10 → 20 → 20 mg VO cada 20 minutos cuando falta acceso venoso.",
                            "En mantenimiento oral se emplea labetalol 100–200 mg cada 12 horas (máximo 2,400 mg/día) como primera línea o nifedipino LP 30–60 mg cada 24 horas (máximo 120 mg/día, sin partir ni masticar), sin preferir amlodipino. Los IECA y ARA-II están estrictamente prohibidos por fetopatía renal, hipoplasia pulmonar y oligohidramnios.",
                            "La preeclampsia severa cursa con contracción del volumen intravascular acompañada de fuga capilar e hipoalbuminemia; el exceso de cristaloides precipita edema agudo pulmonar. Limita el aporte total habitual a ~80 mL/h (alrededor de 1 mL/kg/h) salvo sangrado activo, vigilando saturación de oxígeno, auscultación pulmonar y balance hídrico horario. Evita diuréticos de asa de forma rutinaria porque reducen aún más el volumen circulante efectivo y solo resérvalos si aparece congestión o edema pulmonar confirmado.",
                        ],
                    },
                    {
                        "titulo": "Sulfato de magnesio, toxicidad renal y manejo agudo de la eclampsia",
                        "rotulos": [
                            "Esquema de impregnación y mantenimiento",
                            "Ajuste obligatorio ante falla renal u oliguria",
                            "Vigilancia clínica y antídoto específico",
                            "Secuencia inmediata ante crisis eclámptica",
                        ],
                        "puntos": [
                            "El sulfato de magnesio supera a fenitoína y diazepam para prevenir y tratar las convulsiones eclámpticas, disminuyendo la recurrencia en más de la mitad. El esquema IV (Zuspan) administra impregnación de 4–6 g en 15–20 minutos más mantenimiento de 2 g/h; sin bomba, Pritchard aplica 4 g IV más 10 g IM repartidos en ambos glúteos.",
                            "Por eliminación exclusivamente glomerular, la lesión renal aguda multiplica el riesgo de intoxicación mortal. Según ACOG PB 222, conserva la impregnación inicial; si la creatinina supera 1.1 mg/dL o la diuresis cae bajo 30 mL/h, baja el mantenimiento a 1 g/h o suspéndelo vigilando magnesio sérico cada 4–6 horas.",
                            "El nivel terapéutico oscila entre 4.8 y 8.4 mg/dL (4–7 mEq/L); vigila en cada guardia reflejo patelar presente, frecuencia respiratoria >=12/min y uresis >=30 mL/h. La pérdida de reflejos ocurre hacia 9 mg/dL, la depresión respiratoria hacia 12 mg/dL y el paro sobre 24 mg/dL. Antídoto: gluconato de calcio 10 %, 1 g (10 mL) IV lento en 3–10 minutos.",
                            "Ante una convulsión eclámptica: protege la vía aérea, coloca en decúbito lateral izquierdo con oxígeno, evita objetos en la boca y administra MgSO4 IV (o bolo extra de 2 g si recurre). La bradicardia fetal suele ser transitoria por hipoxia materna; jamás practiques cesárea durante la crisis activa sin estabilizar primero a la madre. Una vez recuperado el estado neurológico y estabilizada la presión arterial, reevalúa el trazo fetal y define la vía más segura de nacimiento.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con preeclampsia severa bajo infusión de sulfato de magnesio a 2 g/h presenta en dos horas consecutivas diuresis de 18 mL/h, creatinina sérica de 1.6 mg/dL, frecuencia respiratoria de 10/min y abolición del reflejo patelar. ¿Qué tres acciones inmediatas ejecutas?",
                            "respuesta": "Suspender de inmediato el sulfato de magnesio, asegurar oxigenación y permeabilidad de vía aérea (preparar ventilación asistida si empeora) y administrar gluconato de calcio al 10 % (1 g o 10 mL IV lento en 3 a 10 minutos), solicitando magnesio sérico urgente y vigilando recuperación de reflejos y respiración.",
                        },
                    },
                    {
                        "titulo": "Criterios de interrupción, maduración pulmonar y elección de vía de nacimiento",
                        "rotulos": [
                            "Ventanas gestacionales por severidad",
                            "Criterios que impiden manejo expectante",
                            "Corticosteroides antenatales y plaquetas",
                            "Preferencia de vía vaginal y anestesia",
                        ],
                        "puntos": [
                            "La resolución definitiva de la preeclampsia es el nacimiento de la placenta, equilibrando progresión materna frente a prematurez: sin datos de severidad se interrumpe a las 37+0 semanas; con datos de severidad estable se interrumpe desde las 34+0 semanas una vez completada la estabilización hemodinámica y neurológica.",
                            "Entre 24+0 y 33+6 semanas el manejo expectante solo aplica en tercer nivel si madre y feto permanecen estables bajo vigilancia estrecha. Se contraindica ante eclampsia, edema agudo pulmonar, CID, DPPNI, falla renal progresiva, síndrome de HELLP confirmado, hipertensión severa refractaria o trazo fetal categoría III persistente.",
                            "Antes de las 34 semanas, si es seguro diferir 24–48 horas, indica betametasona (12 mg IM c/24 h por dos dosis) o dexametasona (6 mg IM c/12 h por cuatro dosis) para maduración pulmonar. En HELLP no sustituye al nacimiento; transfunde plaquetas si <20,000/µL en parto vaginal o <50,000/µL en cesárea o sangrado activo.",
                            "Ni la preeclampsia severa ni la eclampsia estabilizada ni el HELLP obligan automáticamente a cesárea. Con cérvix favorable y feto estable prefiere inducción vaginal porque conlleva menor pérdida sanguínea y menor estrés quirúrgico; para anestesia neuroaxial segura suele requerirse recuento plaquetario >=70,000/µL con tendencia estable. Si la paciente presenta restricción grave del crecimiento con flujo reverso diastólico o desprendimiento placentario, la cesárea sí se prioriza para acortar la hipoxia aguda.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 29+5 semanas diagnosticada con preeclampsia severa ingresa estable tras bajar la presión a 142/92 mmHg con labetalol; tiene síntomas neurológicos resueltos, plaquetas de 128,000/µL, función renal y hepática normales y trazo fetal categoría I. ¿Cuál es la estrategia obstétrica óptima?",
                            "respuesta": "Iniciar esquema de maduración pulmonar fetal con betametasona o dexametasona, mantener sulfato de magnesio por 24 horas y vigilancia estricta materno-fetal en tercer nivel (laboratorios cada 6–12 h, curvas de PA y bienestar fetal), planeando manejo expectante hasta las 34 semanas o interrupción inmediata si aparece deterioro.",
                        },
                    },
                    {
                        "titulo": "Cuidados en el puerperio crítico, hemorragia posparto y riesgo cardiovascular futuro",
                        "rotulos": [
                            "Vigilancia estrecha de los días 3 a 6 posparto",
                            "Prevención y manejo de hemorragia posparto",
                            "Analgesia segura: AINEs y tramadol",
                            "Consejería metabólica y cardiovascular",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Valoración hemodinámica crítica ante complicaciones posparto de preeclampsia severa o HELLP como choque hemorrágico, sobrecarga hídrica o edema pulmonar.",
                        ),
                        "puntos": [
                            "Un tercio de las crisis eclámpticas surge en el puerperio y la presión arterial alcanza un pico fisiológico entre los días 3 y 6 posparto por movilización del tercer espacio hacia el lecho vascular. Mantén MgSO4 por 24 horas tras el parto o última convulsión, hospitaliza >=72 horas y revisa entre días 7 y 10 (en 72 horas si persistió severa).",
                            "En hemorragia posparto (OMS/FIGO/ICM 2025: >=300 mL con inestabilidad hemodinámica o >=500 mL en 24 horas), utiliza oxitocina 20–40 UI diluidas en 1,000 mL de cristaloide en infusión IV lenta (nunca bolo rápido), misoprostol o ácido tranexámico; la metilergonovina está contraindicada en pacientes hipertensas por vasoespasmo grave.",
                            "Evita AINEs desde la semana 20 (oligohidramnios, alerta FDA 2020) y contraindícalos tras la semana 30 por cierre ductal; en puerperio úsalos con cautela solo si la presión está controlada y la función renal es normal, prefiriendo paracetamol si existe lesión renal. Evita tramadol en lactancia (FDA 2017; Grupo II en México).",
                            "La preeclampsia severa temprana o con restricción fetal multiplica de dos a cuatro veces el riesgo futuro de hipertensión crónica, cardiopatía isquémica, evento cerebrovascular y enfermedad renal crónica. Al egreso documenta normalización tensional, ofrece anticoncepción libre de estrógenos si persiste HTA y establece vigilancia metabólica anual. Educa además sobre signos de alarma en casa (cefalea refractaria, fosfenos, disnea o epigastralgia) durante las seis semanas puerperales y coordina referencia temprana a medicina interna.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Esquema terapéutico de emergencia en preeclampsia severa y eclampsia",
                    "columnas": ["Intervención", "Esquema canónico", "Ajuste crítico / contraindicación"],
                    "filas": [
                        ["Prevención (alto riesgo)", "AAS 150 mg/día nocturno sem 12 (antes de 16) a 36", "GPC-IMSS-028-22, FIGO, ISSHP (ACOG/USPSTF: 81 mg)"],
                        ["Labetalol IV (crisis)", "20 → 40 → 80 mg IV c/10 min (máx. 300 mg)", "Evitar en asma activa, bloqueo AV o FC <60/min"],
                        ["Hidralazina IV (crisis)", "5–10 mg IV c/20 min", "Si no responde tras 20 mg, cambiar de fármaco"],
                        ["Nifedipino LI VO (crisis)", "10 → 20 → 20 mg VO c/20 min", "Vía oral rápida; no usar sublingual por hipotensión"],
                        ["MgSO4 (neuroprotección)", "4–6 g IV en 15–20 min; luego 2 g/h IV", "Cr >1.1 o uresis <30 mL/h: bajar a 1 g/h o suspender"],
                        ["Mantenimiento crónico", "Labetalol 100–200 mg c/12 h o nifedipino LP 30–60 mg/24 h", "IECA y ARA-II prohibidos por fetopatía"],
                    ],
                },
                "banderas_rojas": [
                    "Tensión arterial >=160/110 mmHg sostenida >=15 min sin iniciar antihipertensivo IV u oral rápido en menos de 60 minutos.",
                    "Abolición de reflejos patelares, frecuencia respiratoria <12/min o diuresis <30 mL/h durante infusión de sulfato de magnesio.",
                    "Dolor epigástrico persistente, vómito o descenso brusco de hemoglobina en HELLP por sospecha de hematoma o rotura hepática subcapsular.",
                    "Presencia de coagulación intravascular diseminada, edema pulmonar, hipoglucemia o creatinina ascendente intentando manejo expectante.",
                    "Administrar metilergonovina para hemorragia posparto en paciente hipertensa o sobrecargar con cristaloides desencadenando edema pulmonar.",
                ],
                "perlas": [
                    "El ácido acetilsalicílico nocturno a 150 mg desde la semana 12 hasta la 36 previene principalmente preeclampsia temprana (<34 semanas).",
                    "Un cociente sFlt-1/PlGF <=38 descarta preeclampsia a corto plazo (una semana) con muy alto valor predictivo negativo.",
                    "En preeclampsia severa, la ausencia de proteinuria jamás excluye el diagnóstico si existe trombocitopenia, elevación de creatinina o transaminasas.",
                    "Ante creatinina >1.1 mg/dL o diuresis <30 mL/h, mantén la impregnación de MgSO4 pero baja el mantenimiento a 1 g/h o suspéndelo vigilando reflejos y Mg sérico.",
                    "Nunca practiques cesárea durante una convulsión eclámptica activa; estabiliza primero vía aérea, presión y oxigenación materna.",
                    "La preeclampsia severa multiplica el riesgo cardiovascular futuro y exige seguimiento médico anual de por vida tras el puerperio.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos Ginecología y Obstetricia R2 Bloque 1 con la emergencia médica más trascendente de nuestra especialidad: preeclampsia severa, eclampsia y síndrome de HELLP. Aquí cada minuto y cada ajuste renal salvan dos vidas.",
                "puentes": [
                    "Primero comprendamos la falla de placentación en dos etapas, el desbalance angiogénico sFlt-1/PlGF y la profilaxis con aspirina de 150 miligramos nocturna.",
                    "Ahora repasemos los criterios diagnósticos de severidad sin proteinuria, la tríada de HELLP y los simuladores críticos como el hígado graso agudo.",
                    "Pasemos al algoritmo antihipertensivo de urgencia ACOG CO 767, las opciones orales seguras y por qué restringimos líquidos para evitar edema pulmonar.",
                    "Revisemos la dosis, la vigilancia clínica y el ajuste renal obligatorio del sulfato de magnesio, así como la secuencia ante una crisis eclámptica.",
                    "A continuación decidamos cuándo interrumpir el embarazo, cuándo sí es posible madurar pulmones y por qué la vía vaginal sigue siendo preferente.",
                    "Cerremos en el puerperio crítico: pico tensional de los días tres a seis, manejo seguro de hemorragia posparto y seguimiento cardiovascular futuro.",
                ],
                "cierre": "Estabiliza siempre antes de operar: controla la crisis en menos de una hora, respeta el riñón al infundir magnesio, evita uterotónicos vasopresores y acompaña a la mujer mucho más allá del parto.",
            },
            "tarjetas": [
                card("¿Qué dosis y horario de ácido acetilsalicílico recomienda la GPC-IMSS-028-22 (FIGO/ISSHP) para prevenir preeclampsia de inicio temprano?", "150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 en alto riesgo; ACOG y USPSTF citan 81 mg/día."),
                card("¿Qué utilidad clínica tiene un cociente sérico sFlt-1/PlGF <=38 entre las semanas 24 y 36+6 ante sospecha de preeclampsia?", "Aporta un elevado valor predictivo negativo a una semana para descartar el desarrollo inmediato de preeclampsia."),
                card("¿Qué criterio hematológico, hepático y láctico define el síndrome de HELLP completo según Tennessee?", "Hemólisis con LDH >=600 UI/L, elevación de AST o ALT >=2 veces el límite superior normal (>=70 UI/L) y plaquetas <100,000/µL."),
                card("En la clasificación de Mississippi del síndrome de HELLP, ¿qué cifra de plaquetas corresponde a la clase 1 más grave?", "Plaquetas <=50,000/µL (clase 2: 50,001–100,000/µL; clase 3: 100,001–150,000/µL), con mayor riesgo de hemorragia grave."),
                card("Según el algoritmo ACOG CO 767, ¿cuál es la escalada exacta de labetalol IV ante hipertensión obstétrica severa >=160/110 mmHg?", "20 mg IV inicial, luego 40 mg y después 80 mg cada 10 minutos hasta controlar la presión (dosis máxima acumulada 300 mg)."),
                card("En el algoritmo ACOG CO 767, ¿qué ocurre si tras administrar 20 mg acumulados de hidralazina IV no cede la crisis hipertensiva?", "Debe cambiarse de fármaco antihipertensivo de primera línea (p. ej., a labetalol IV o nifedipino de liberación inmediata VO)."),
                card("¿Cómo se ajusta el sulfato de magnesio en preeclampsia severa con creatinina >1.1 mg/dL o diuresis <30 mL/h según ACOG PB 222?", "La impregnación (4–6 g IV) no cambia; el mantenimiento se reduce a 1 g/h o se suspende, vigilando reflejo patelar, FR >=12 y Mg sérico."),
                card("¿Cuál es el antídoto intravenoso y la dosis específica ante intoxicación aguda por sulfato de magnesio?", "Gluconato de calcio al 10 %, 1 gramo (10 mL) intravenoso lento en 3 a 10 minutos, además de suspender el magnesio y asegurar oxigenación."),
                card("¿Qué diferencia clínica y de laboratorio orienta hacia hígado graso agudo del embarazo en lugar de síndrome de HELLP?", "Hipoglucemia intensa, hiperbilirrubinemia, encefalopatía, coagulopatía desproporcionada y >=6 criterios de Swansea."),
                card("¿A partir de qué edad gestacional se indica interrumpir la preeclampsia con datos de severidad estable y la sin severidad?", "Con severidad estable desde las 34+0 semanas; sin datos de severidad desde las 37+0 semanas."),
                card("¿En qué ventana posparto suele presentarse el pico máximo de hipertensión tras una preeclampsia y cuánto tiempo se mantiene MgSO4?", "Pico tensional entre los días 3 y 6 posparto; el sulfato de magnesio se mantiene 24 horas tras el nacimiento o la última convulsión."),
                card("¿Qué uterotónico de segunda línea está contraindicado en la hemorragia posparto de una mujer con preeclampsia severa?", "La metilergonovina (ergometrina), porque induce vasoconstricción severa y puede desencadenar crisis hipertensiva o hemorragia cerebral."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una primigesta de 32+2 semanas ingresa con cefalea intensa, visión borrosa y tensión arterial de 166/114 mmHg confirmada a los 15 minutos. Tiene antecedente de asma persistente tratada con salbutamol diario. ¿Qué fármaco antihipertensivo de primera línea eliges según ACOG CO 767?",
                    [
                        ("Nifedipino de liberación inmediata 10 mg VO (repetible con 20 mg c/20 min) o hidralazina 5–10 mg IV", True, "Exacto: el labetalol está contraindicado en asma activa por bloqueo beta; nifedipino LI oral o hidralazina IV son opciones seguras y rápidas."),
                        ("Labetalol 20 mg IV en bolo inicial seguido de 40 mg a los 10 minutos", False, "El asma activa contraindica betabloqueadores no selectivos como labetalol por riesgo de broncoespasmo grave."),
                        ("Enalaprilato intravenoso en infusión continua para evitar vasoespasmo renal", False, "Los inhibidores de la ECA están prohibidos durante el embarazo por fetopatía e insuficiencia renal fetal."),
                        ("Nifedipino de liberación prolongada 30 mg masticado debajo de la lengua", False, "La presentación de liberación prolongada nunca se mastica ni se emplea sublingual para crisis aguda."),
                    ],
                ),
                preg(
                    2,
                    "Recibes a una paciente con preeclampsia severa y creatinina de 1.5 mg/dL, oliguria de 22 mL/h y sin edema pulmonar. Acabas de completar 4 g IV de impregnación de sulfato de magnesio. ¿Cuál es la conducta correcta para el mantenimiento?",
                    [
                        ("Indicar mantenimiento estándar de 2 g/h IV sin modificar porque el riñón no depura magnesio", False, "El magnesio se excreta casi exclusivamente por vía renal; mantener 2 g/h en oliguria lleva rápidamente a paro respiratorio."),
                        ("Cambiar sulfato de magnesio por fenitoína intravenosa como profilaxis primaria estándar", False, "La fenitoína es significativamente inferior al magnesio para prevenir eclampsia y solo se usa ante contraindicación absoluta como miastenia gravis."),
                        ("Reducir el mantenimiento a 1 g/h IV o suspenderlo, vigilando reflejo patelar, FR >=12/min y magnesio sérico seriado", True, "Correcto: ACOG PB 222 indica impregnación habitual y reducción a 1 g/h o suspensión si Cr >1.1 mg/dL o diuresis <30 mL/h."),
                        ("Administrar un bolo de 3,000 mL de solución salina para forzar la diuresis a 100 mL/h", False, "Cargas masivas de cristaloides en preeclampsia precipitan edema agudo de pulmón por fuga capilar e hipoalbuminemia."),
                    ],
                ),
                preg(
                    3,
                    "Una gestante de 30+6 semanas sin antecedentes tiene presión arterial de 146/94 mmHg persistente, ausencia de proteinuria en recolección de 24 horas, plaquetas de 88,000/µL y AST de 112 UI/L. ¿Cuál es el diagnóstico correcto?",
                    [
                        ("Hipertensión gestacional leve porque la proteinuria de 24 horas resultó negativa", False, "Desde ACOG 2013 y 2020, el daño plaquetario o hepático sustituye a la proteinuria para diagnosticar preeclampsia con severidad."),
                        ("Preeclampsia con datos de severidad pese a la ausencia de proteinuria", True, "Exacto: plaquetas <100,000/µL y transaminasas >=2 veces el límite superior bastan para diagnosticar preeclampsia con datos de severidad."),
                        ("Trombocitopenia gestacional benigna coincidente con hipertensión de bata blanca", False, "La trombocitopenia gestacional no se acompaña de hipertensión ni elevación de transaminasas."),
                        ("Hipertensión crónica esencial sin riesgo materno-fetal adicional", False, "La aparición tras la semana 20 con daño orgánico agudo no corresponde a hipertensión crónica aislada."),
                    ],
                ),
                preg(
                    4,
                    "Mientras valoras a una mujer de 35 semanas con preeclampsia severa, presenta convulsión tónico-clónica generalizada y el monitor fetal muestra bradicardia de 85 lpm durante el episodio. ¿Cuál es la decisión obstétrica prioritaria?",
                    [
                        ("Trasladar de inmediato a quirófano para cesárea urgente sin detenerse a oxigenar ni dar magnesio", False, "Operar durante la convulsión activa aumenta mortalidad materna; la bradicardia suele ser transitoria y resuelve al reanimar a la madre."),
                        ("Mantener en decúbito supino y administrar bolo de diazepam 20 mg IV rápido", False, "El decúbito supino agrava compresión aortocava y aspiración; el magnesio es superior a las benzodiacepinas."),
                        ("Aplicar enalapril sublingual y esperar dos horas para repetir el registro fetal", False, "Los IECA están prohibidos en embarazo y no detienen una convulsión eclámptica."),
                        ("Colocar en decúbito lateral izquierdo, oxigenar, administrar MgSO4 IV (o bolo extra de 2 g si ya lo tenía) y estabilizar antes de interrumpir", True, "Correcto: la reanimación materna revierte la hipoxia fetal transitoria; tras estabilizar se procede a interrupción del embarazo."),
                    ],
                ),
                preg(
                    5,
                    "En una mujer de 28+4 semanas con síndrome de HELLP confirmado (plaquetas 46,000/µL, AST 240 UI/L, LDH 1,100 UI/L) y feto en presentación cefálica con trazo categoría I, ¿qué plan es el correcto?",
                    [
                        ("Manejo expectante hasta la semana 34 con dexametasona diaria para intentar elevar plaquetas", False, "El síndrome de HELLP contraindica el manejo expectante prolongado por riesgo de rotura hepática, CID y muerte materna."),
                        ("Estabilizar con MgSO4 y antihipertensivos, preparar hemoderivados e interrumpir el embarazo sin demora indebida", True, "Exacto: HELLP es indicación de resolución expedita tras estabilización materna; la vía depende de condiciones obstétricas y estado fetal."),
                        ("Mantener únicamente reposo absoluto y repetir biometría hemática en siete días", False, "Riesgo altísimo de coagulopatía diseminada, hematoma hepático y óbito fetal."),
                        ("Indicar ácido acetilsalicílico 150 mg/noche para revertir el síndrome de HELLP activo", False, "El AAS es preventivo entre semanas 12 y 36, no trata la enfermedad microangiopática instalada."),
                    ],
                ),
                preg(
                    6,
                    "Durante la prevención de preeclampsia en una gestante de 11 semanas con antecedente de preeclampsia temprana a las 31 semanas e hipertensión crónica, ¿qué recomendación coincide con GPC-IMSS-028-22, FIGO e ISSHP?",
                    [
                        ("Iniciar ácido acetilsalicílico 150 mg/día por la noche desde semana 12 (antes de la 16) hasta semana 36", True, "Correcto: esa es la dosis canónica adoptada por GPC-IMSS-028-22, FIGO e ISSHP (ACOG/USPSTF recomiendan 81 mg/día)."),
                        ("Iniciar ibuprofeno 400 mg cada 12 horas hasta el parto", False, "Los AINEs deben evitarse desde la semana 20 (oligohidramnios) y están contraindicados tras la semana 30."),
                        ("Administrar ácido acetilsalicílico 500 mg cada 8 horas desde la semana 28", False, "Dosis excesiva analgésica y tardía; no ofrece beneficio profiláctico y eleva riesgo hemorrágico y ductal."),
                        ("Evitar el ácido acetilsalicílico hasta detectar proteinuria de 300 mg/24 h", False, "Esperar la proteinuria pierde por completo la ventana de placentación en la que actúa la profilaxis."),
                    ],
                ),
                preg(
                    7,
                    "En una paciente de 36 semanas con preeclampsia severa estabilizada que acaba de tener un parto vaginal, presenta sangrado acumulado de 580 mL con útero atónico e hipotensión incipiente. ¿Qué acción farmacológica es segura y prioritaria?",
                    [
                        ("Administrar metilergonovina 0.2 mg intramuscular inmediata para lograr contracción rápida", False, "Contraindicada en estados hipertensivos por riesgo de crisis hipertensiva y hemorragia intracerebral."),
                        ("Administrar oxitocina 20 UI en bolo IV directo en 30 segundos", False, "El bolo rápido de oxitocina causa vasodilatación, hipotensión grave y colapso hemodinámico."),
                        ("Infusión lenta de oxitocina 20–40 UI en 1,000 mL de cristaloide más compresión bimanual y considerar ácido tranexámico", True, "Exacto: cumple la definición OMS/FIGO/ICM 2025 (>=300 mL con inestabilidad o >=500 mL) y utiliza la vía segura sin bolos rápidos ni ergotamínicos."),
                        ("Vigilar otros 500 mL de sangrado porque la hemorragia posparto solo inicia después de 1,000 mL", False, "OMS/FIGO/ICM 2025 activa el paquete desde >=300 mL con inestabilidad hemodinámica o >=500 mL en 24 horas."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál hallazgo apoya con mayor fuerza un diagnóstico de hígado graso agudo del embarazo en lugar de preeclampsia severa con síndrome de HELLP?",
                    [
                        ("Tensión arterial de 165/112 mmHg con proteinuria de 4 g en 24 horas", False, "Predomina ampliamente en preeclampsia severa."),
                        ("Hipoglucemia severa (46 mg/dL), hiperbilirrubinemia intensa, encefalopatía y coagulopatía desproporcionada", True, "Exacto: estos datos integran los criterios de Swansea propios de la falla hepática aguda mitocondrial del embarazo."),
                        ("Plaquetas de 80,000/µL con glucemia de 96 mg/dL y bilirrubina normal", False, "Mucho más compatible con HELLP típico o preeclampsia con severidad."),
                        ("Presencia de edema maleolar simétrico en el tercer trimestre", False, "Es un hallazgo fisiológico inespecífico sin valor diferenciador."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Primigesta de 31+4 semanas con crisis hipertensiva y oliguria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una primigesta de 31+4 semanas con cefalea frontal persistente, fosfenos y tensión arterial de 168/112 mmHg en dos tomas separadas por 15 minutos. Niega asma. Laboratorios urgentes reportan plaquetas de 84,000/µL, AST 135 UI/L, LDH 720 UI/L y creatinina 1.3 mg/dL. ¿Cuál es tu acción inmediata en los primeros 15 minutos?",
                        "opciones": [
                            {"t": "Administrar 1,500 mL de solución salina rápida y repetir la presión arterial en cuatro horas", "ok": False, "ir": "n1", "fb": "Retrasar el antihipertensivo eleva el riesgo de evento vascular cerebral y sobrecargar volumen puede precipitar edema pulmonar."},
                            {"t": "Iniciar labetalol 20 mg IV (esquema ACOG CO 767) más impregnación de MgSO4 4–6 g IV en 15–20 min y vigilancia estrecha", "ok": True, "ir": "n2", "fb": "Secuencia exacta: proteges el cerebro materno contra hemorragia y eclampsia mientras preparas evaluación diagnóstica."},
                            {"t": "Indicar exclusivamente alfa-metildopa 250 mg VO y enviar a consulta externa en 48 horas", "ok": False, "ir": "n1", "fb": "La metildopa no sirve para crisis aguda y esta paciente cursa con síndrome de HELLP y lesión renal aguda."},
                        ],
                    },
                    "n2": {
                        "texto": "La tensión arterial baja a 148/96 mmHg tras una segunda dosis de labetalol (40 mg IV). La sonda vesical registra solo 18 mL de orina en la última hora (creatinina 1.3 mg/dL). ¿Cómo ajustas la infusión de mantenimiento de sulfato de magnesio?",
                        "opciones": [
                            {"t": "Reducir mantenimiento a 1 g/h IV o suspenderlo, vigilando reflejo patelar, FR >=12/min, diuresis y magnesio sérico", "ok": True, "ir": "n3", "fb": "Excelente seguridad farmacológica: ante Cr >1.1 mg/dL u oliguria <30 mL/h evitas intoxicación mortal por magnesio (ACOG PB 222)."},
                            {"t": "Subir el mantenimiento a 4 g/h IV para garantizar neuroprotección renal y fetal", "ok": False, "ir": "n2", "fb": "Dosis tóxica peligrosa cuando la filtración glomerular está disminuida."},
                            {"t": "Mantener 2 g/h IV sin vigilar reflejos hasta cumplir 48 horas seguidas", "ok": False, "ir": "n2", "fb": "Sin ajuste renal ni exploración seriada existe riesgo alto de paro respiratorio."},
                        ],
                    },
                    "n3": {
                        "texto": "Con los datos confirmados de síndrome de HELLP completo (LDH 720, AST 135, plaquetas 84,000) y lesión renal aguda, el feto está en presentación cefálica con trazo categoría I y Bishop desfavorable. ¿Cuál es la conducta obstétrica correcta?",
                        "opciones": [
                            {"t": "Esperar hasta la semana 34+0 en casa con vigilancia semanal de plaquetas", "ok": False, "ir": "n3", "fb": "El síndrome de HELLP con lesión renal aguda contraindica el manejo expectante y jamás se vigila ambulatoriamente."},
                            {"t": "Indicar metilergonovina preventiva antes de iniciar la inducción o cesárea", "ok": False, "ir": "n3", "fb": "La metilergonovina está contraindicada en pacientes con preeclampsia por riesgo de crisis severa."},
                            {"t": "Interrumpir el embarazo tras estabilización materna, asegurando hemoderivados disponibles, anestesia segura y profilaxis de HPP con oxitocina lenta", "ok": True, "ir": "fin", "fb": "Decisión impecable: integraste fisiopatología, estabilización renal-hemodinámica, contraindicación de manejo expectante y prevención segura de HPP."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el manejo crítico de preeclampsia severa, eclampsia y HELLP: prevención con AAS 150 mg/noche, crisis ACOG CO 767, ajuste renal de MgSO4 (ACOG PB 222), interrupción segura y vigilancia puerperal.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 222 — Gestational Hypertension and Preeclampsia", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2020/06/gestational-hypertension-and-preeclampsia"},
                {"nombre": "ACOG Committee Opinion No. 767 — Emergent Therapy for Acute-Onset, Severe Hypertension", "anio": 2019, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2019/02/emergent-therapy-for-acute-onset-severe-hypertension-during-pregnancy-and-the-postpartum-period"},
                {"nombre": "ACOG Practice Bulletin No. 203 — Chronic Hypertension in Pregnancy", "anio": 2019, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2019/01/chronic-hypertension-in-pregnancy"},
                {"nombre": "GPC-IMSS-028-22 — Prevención, Diagnóstico y Tratamiento de la Preeclampsia (Portal IMSS)", "anio": 2022, "url": "https://www.imss.gob.mx/profesionales-salud/gpc"},
                {"nombre": "FIGO — First-Trimester Screening and Prevention of Pre-eclampsia", "anio": 2019, "url": "https://www.figo.org/resources/figo-guidelines"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b1-diabetes-gestacional-pregestacional",
            "numero": 2,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Diabetes gestacional y pregestacional",
            "subtitulo": "Fisiopatología endocrina del embarazo, tamizaje temprano y curva de tolerancia oral a la glucosa (uno vs dos pasos), metas glucémicas, terapia nutricional, insulina frente a metformina, cetoacidosis euglucémica y reclasificación posparto",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Resistencia insulínica placentaria, cribado 75 g frente a 50/100 g, metas capilares, ajuste de insulina, cetoacidosis diabética obstétrica con corte de potasio >=3.5 y curva posparto 4–12 semanas",
            "preguntaInicial": "Atiendes a una paciente de 26 semanas con índice de masa corporal de 33 kg/m² cuya curva de tolerancia oral con 75 g muestra ayuno de 96 mg/dL, 1 hora de 174 mg/dL y 2 horas de 149 mg/dL: ¿establece diabetes gestacional, qué metas diarias y tratamiento inicial indicas, y por qué la cetoacidosis diabética obstétrica exige vigilar potasio antes de iniciar insulina?",
            "resumen": {
                "intro": "La hiperglucemia obstétrica incluye la diabetes pregestacional (tipo 1 y 2 previas) y la diabetes gestacional detectada en la segunda mitad. En México, ante alta prevalencia de obesidad y síndrome metabólico, dominar el tamizaje con curva de tolerancia oral, las metas diarias, el ajuste de insulina, la cetoacidosis euglucémica y la reclasificación posparto evita malformaciones, macrosomía, distocia de hombros y progresión a diabetes tipo 2.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología metabólica del embarazo y complicaciones materno-fetales",
                        "rotulos": [
                            "Ambiente diabetogénico progresivo",
                            "Hipótesis de Pedersen y macrosomía",
                            "Embriopatía por hiperglucemia preconcepcional",
                            "Diferencia entre gestacional y pregestacional",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b1-svg-diabetes-embarazo",
                            "Algoritmo visual de tamizaje con CTOG de uno frente a dos pasos, metas glucémicas capilares, insulina vs metformina, CAD obstétrica y seguimiento posparto.",
                        ),
                        "puntos": [
                            "Durante la primera mitad predomina una fase anabólica que almacena reservas energéticas maternas; a partir de las semanas 20–24, el lactógeno placentario humano, la progesterona, la hormona de crecimiento placentaria y el cortisol inducen resistencia periférica a la insulina hasta un 50 % mayor. Cuando la hiperplasia de células beta no logra compensar esa demanda metabólica emerge la hiperglucemia materna.",
                            "La glucosa materna atraviesa la placenta por difusión facilitada mediante transportadores GLUT-1, mientras que la insulina materna no cruza la barrera placentaria. Conforme postuló Pedersen, el exceso de glucosa fetal estimula hiperinsulinemia endógena, depósito adiposo visceral y organomegalia selectiva (corazón, hígado y mayor diámetro biacromial), desencadenando macrosomía, distocia de hombros, policitemia e hipoglucemia neonatal severa tras el pinzamiento umbilical.",
                            "En diabetes pregestacional mal controlada durante la organogénesis (primeras siete a ocho semanas embrionarias), el estrés oxidativo eleva de dos a cuatro veces el riesgo de malformaciones estructurales mayores: destacan cardiopatías congénitas complejas, defectos del tubo neural y el síndrome de regresión caudal, además de mayor frecuencia de aborto espontáneo, vasculopatía placentaria, restricción fetal y preeclampsia temprana.",
                            "Identificar desde la primera consulta una diabetes tipo 2 oculta modifica radicalmente el manejo prenatal porque comparte riesgo teratogénico y necesidad inmediata de evaluar retina, riñón y función cardiovascular. Alcanzar una hemoglobina glucosilada preconcepcional menor a 6.5 % (idealmente menor a 6.0 % sin hipoglucemia grave) constituye la intervención más eficaz para abatir anomalías congénitas.",
                        ],
                    },
                    {
                        "titulo": "Tamizaje temprano y diagnóstico: estrategia de un paso frente a dos pasos",
                        "rotulos": [
                            "Detección de diabetes franca en primer trimestre",
                            "Estrategia de un paso (IADPSG/OMS)",
                            "Estrategia de dos pasos (ACOG/Carpenter-Coustan)",
                            "Controversia poblacional y elección local",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-dm2-organos",
                            "Evaluación del daño a órgano blanco (retinopatía, nefropatía, enfermedad cardiovascular y neuropatía) indispensable en pacientes con diabetes pregestacional.",
                        ),
                        "puntos": [
                            "En mujeres con factores de riesgo (obesidad, antecedente de diabetes gestacional, macrosomía previa, síndrome de ovario poliquístico o historia familiar directa) se realiza cribado antes de las semanas 15–20 para descartar diabetes pregestacional oculta: glucosa en ayuno >=126 mg/dL, HbA1c >=6.5 %, glucosa a las dos horas tras carga de 75 g >=200 mg/dL o azar >=200 mg/dL con síntomas clásicos.",
                            "Entre las semanas 24 y 28 se tamiza universalmente a toda gestante sin diagnóstico previo. La estrategia de un paso (IADPSG, OMS y avalada por ADA) utiliza una sola curva oral con 75 g de glucosa en ayuno de ocho horas; basta un único valor alterado para diagnosticar diabetes gestacional: ayuno >=92, 1 hora >=180 o 2 horas >=153 mg/dL.",
                            "La estrategia de dos pasos (preferida por ACOG y frecuente en México) inicia con tamiz de 50 g sin ayuno midiendo glucosa a la hora: si resulta >=130–140 mg/dL se efectúa curva diagnóstica de 100 g con ayuno tras tres días de ingesta normal de carbohidratos. Exige >=2 valores alterados (Carpenter-Coustan): ayuno >=95, 1 h >=180, 2 h >=155 y 3 h >=140 mg/dL.",
                            "Una cifra >=200 mg/dL en el tamiz de 50 g sugiere con altísima probabilidad diabetes manifiesta, permitiendo evitar otra sobrecarga masiva si las glucemias en ayuno resultan claramente elevadas. Nunca utilices HbA1c para tamizar diabetes gestacional entre semanas 24 y 28 por el recambio acelerado eritrocitario y su baja sensibilidad frente a hiperglucemia posprandial leve.",
                        ],
                    },
                    {
                        "titulo": "Terapia nutricional médica, actividad física y metas glucémicas estrictas",
                        "rotulos": [
                            "Distribución calórica y prevención de cetosis",
                            "Beneficio del ejercicio aeróbico posprandial",
                            "Metas capilares en diabetes gestacional",
                            "Monitoreo continuo en diabetes tipo 1 y 2",
                        ],
                        "puntos": [
                            "Entre el 70 y 85 % de las mujeres con diabetes gestacional alcanza control óptimo solo con terapia nutricional médica y ejercicio. Limita carbohidratos complejos al 35–45 % (mínimo 175 g/día) repartidos en tres comidas y dos a tres colaciones ricas en fibra y proteína magra, evitando pérdida de peso excesiva o cetonuria matutina por inanición.",
                            "Caminar a paso moderado entre 15 y 30 minutos después de las comidas principales favorece la captación muscular de glucosa independiente de insulina y reduce picos posprandiales. Se recomiendan al menos 150 minutos semanales de actividad aeróbica salvo contraindicaciones obstétricas como placenta previa sangrante, amenaza de parto pretérmino o preeclampsia severa.",
                            "El automonitoreo capilar mínimo cuatro veces al día (ayuno y 1 o 2 horas posprandiales) persigue metas idénticas de ADA y ACOG: ayuno <95 mg/dL, 1 hora posprandial <140 mg/dL y 2 horas <120 mg/dL. Si tras una o dos semanas más del 20–30 % de los registros excede la meta, debe agregarse farmacoterapia.",
                            "En diabetes tipo 1 y tipo 2, el monitoreo continuo de glucosa complementa el control diario detectando hipoglucemias nocturnas inadvertidas. Los objetivos gestacionales con sensor son tiempo en rango (63–140 mg/dL) >70 %, tiempo <63 mg/dL menor a 4 % y <54 mg/dL menor a 1 %, con meta trimestral de HbA1c <6.0 % (<7.0 % si tendencia a hipoglucemia grave).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente diagnosticada con diabetes gestacional lleva dos semanas con dieta adecuada y registra glucemias en ayuno de 104, 108, 102 y 111 mg/dL, mientras sus valores posprandiales a la hora oscilan entre 122 y 135 mg/dL. ¿Qué decisión terapéutica corresponde?",
                            "respuesta": "Iniciar farmacoterapia (preferentemente insulina basal NPH nocturna o detemir, titular para ayuno <95 mg/dL), pues las cifras en ayuno fallan de forma persistente pese al plan nutricional y son las que más se asocian con macrosomía e hiperinsulinemia fetal.",
                        },
                    },
                    {
                        "titulo": "Insulinoterapia, papel de metformina y manejo de comorbilidades asociadas",
                        "rotulos": [
                            "Insulina como tratamiento farmacológico estándar",
                            "Cálculo y ajuste por trimestre gestacional",
                            "Metformina: límites, paso placentario y función renal",
                            "AAS 150 mg y suspensión de teratógenos",
                        ],
                        "puntos": [
                            "Las insulinas humanas y análogos avalados (NPH, detemir, lispro y aspart) constituyen la primera línea porque no atraviesan la placenta y permiten titulación segura sin exposición fetal directa. Emplea NPH nocturna o detemir cuando predomina hiperglucemia en ayuno y bolos prandiales de lispro o aspart ante elevaciones después de las comidas.",
                            "El requerimiento diario promedio suele aumentar conforme avanza la placenta: alrededor de 0.7 UI/kg/día en primer trimestre, 0.8 UI/kg/día en segundo y 0.9–1.0 UI/kg/día (incluso mayor en obesidad severa) en tercer trimestre. En diabetes tipo 1 suele disminuir transitoriamente entre semanas 8 y 12; una caída brusca al final del embarazo obliga a descartar insuficiencia placentaria.",
                            "La metformina atraviesa la placenta en niveles cercanos a los maternos y ACOG no la recomienda como primera línea, aunque se considera alternativa válida si la paciente rechaza insulina o carece de refrigeración segura. Respeta estrictamente el candado renal: máximo 1,000 mg/día con TFG 30–44 mL/min (sin iniciarla en ese rango) y contraindicada si <30 mL/min; evítala además en restricción fetal o preeclampsia.",
                            "Toda mujer con diabetes pregestacional requiere ácido acetilsalicílico 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la 36 según GPC-IMSS-028-22, FIGO e ISSHP (ACOG y USPSTF señalan 81 mg/día). Suspende IECA, ARA-II y estatinas; en hipertensión crónica cambia a labetalol 100–200 mg c/12 h o nifedipino LP 30–60 mg c/24 h.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 13 semanas con diabetes tipo 2 en tratamiento previo con enalapril, atorvastatina y metformina presenta depuración de creatinina de 38 mL/min y presión arterial de 138/88 mmHg. ¿Qué ajustes farmacológicos inmediatos realizas?",
                            "respuesta": "Suspender enalapril y atorvastatina de inmediato, iniciar ácido acetilsalicílico 150 mg/día nocturno hasta la semana 36, valorar insulina en sustitución de metformina (si se mantuviera transitoriamente no superar 1,000 mg/día y nunca usar si TFG <30), y en caso de requerir antihipertensivo elegir labetalol 100–200 mg c/12 h o nifedipino LP 30–60 mg c/24 h.",
                        },
                    },
                    {
                        "titulo": "Cetoacidosis diabética obstétrica y vigilancia de bienestar fetal",
                        "rotulos": [
                            "Riesgo de CAD euglucémica en el embarazo",
                            "Criterios consenso 2024 y candado de potasio",
                            "Estabilización antes de cualquier cirugía fetal",
                            "Vigilancia fetal y ecocardiografía estructural",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-cad-ehh-fisiopat",
                            "Mecanismos fisiopatológicos de la cetoacidosis diabética (déficit insulínico, lipólisis y cetogénesis) que en el embarazo ocurre incluso con glucemias cercanas a 200 mg/dL.",
                        ),
                        "puntos": [
                            "La cetoacidosis diabética obstétrica conlleva una mortalidad fetal alarmante de 10 a 35 % cuando se retrasa su reconocimiento. Por el consumo placentario acelerado de glucosa, la hemodilución y la menor reserva amortiguadora de bicarbonato debida a hiperventilación fisiológica, hasta un tercio se presenta como cetoacidosis euglucémica (<200–250 mg/dL), disparada por vómito, infecciones o uso de corticosteroides antenatales.",
                            "Según el consenso ADA/EASD/JBDS/AACE/DTS 2024, el diagnóstico exige cetonemia con beta-hidroxibutirato >=3.0 mmol/L (o cetonuria >=2+), pH <7.30 y/o bicarbonato <18 mmol/L junto a hiperglucemia o diabetes conocida. Inicia cristaloides isotónicos guiados por hemodinamia y verifica siempre potasio sérico antes de infundir insulina: con potasio <3.5 mEq/L repón potasio primero y difiere la insulina IV para prevenir arritmias letales.",
                            "La acidosis materna provoca vasoconstricción uteroplacentaria y desaceleraciones tardías o mínima variabilidad en el monitoreo fetal; sin embargo, practicar una cesárea de urgencia antes de corregir el pH materno y la hipovolemia dispara la mortalidad materna sin rescatar necesariamente al feto. Rehidratar, corregir electrolitos e infundir insulina suele normalizar el registro fetal conforme mejora el equilibrio ácido-base.",
                            "En diabetes pregestacional se indica ultrasonido estructural y ecocardiografía fetal especializada entre las semanas 18 y 22 por mayor incidencia de cardiopatías congénitas, sumados a biometrías seriadas cada tres a cuatro semanas para detectar macrosomía o restricción por vasculopatía. Las pruebas sin estrés o perfil biofísico inician habitualmente hacia la semana 32 si existen fármacos o diabetes previa.",
                        ],
                    },
                    {
                        "titulo": "Momento del nacimiento, manejo glucémico intraparto y seguimiento posparto",
                        "rotulos": [
                            "Ventanas de parto y umbral de cesárea",
                            "Infusión intraparto de insulina y dextrosa",
                            "Reclasificación obligatoria 4 a 12 semanas",
                            "Analgesia, lactancia y anticoncepción segura",
                        ],
                        "puntos": [
                            "La diabetes gestacional controlada con dieta puede aguardar parto espontáneo o inducción entre 39+0 y 40+6 semanas. Si requiere insulina o metformina, o en pregestacional bien controlada, se planea entre 39+0 y 39+6 semanas; ante mal control o vasculopatía se individualiza entre 36+0 y 38+6 semanas. Para evitar distocia de hombros severa, ACOG sugiere ofrecer cesárea si el peso fetal estimado alcanza >=4,500 g.",
                            "Durante el trabajo de parto activo y la cesárea se busca mantener glucemia capilar materna estricta entre 70 y 110 mg/dL, evitando la hiperglucemia intraparto que precipita hiperinsulinemia aguda e hipoglucemia neonatal grave. Suspende bolos prandiales al iniciar labor, mide glucosa cada una a dos horas e inicia infusión IV de insulina regular con dextrosa si supera 110 mg/dL.",
                            "Inmediatamente tras el alumbramiento placentario se desploma la resistencia insulínica: suspende fármacos en diabetes gestacional y reduce 30–50 % la insulina en tipo 1 o 2 vigilando hipoglucemia. Entre las semanas 4 y 12 posparto es obligatorio reclasificar con CTOG de 75 g en ayuno y dos horas (no solo HbA1c), repitiendo tamizaje metabólico cada uno a tres años por riesgo elevado de diabetes tipo 2.",
                            "La lactancia materna exclusiva mejora la sensibilidad insulínica materna y protege metabólicamente al recién nacido, reduciendo la progresión futura a diabetes tipo 2. Recuerda evitar AINEs desde la semana 20 (oligohidramnios, FDA 2020) y contraindicarlos tras la semana 30; evita tramadol en lactancia (FDA 2017; Grupo II en México). Prefiere anticoncepción con DIU o implante, evitando estrógenos combinados si existe vasculopatía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer con antecedente de diabetes gestacional tratada con insulina tuvo su parto vaginal hace ocho semanas y pregunta si basta una HbA1c aislada hoy para darse de alta. ¿Qué prueba solicitas y qué seguimiento explicas?",
                            "respuesta": "Se requiere obligatoriamente una curva de tolerancia oral con 75 g de glucosa (ayuno y 2 horas) entre las semanas 4 y 12 posparto, pues la HbA1c puede verse falsamente baja por recambio eritrocitario del embarazo reciente. Si resulta normal, debe repetir tamizaje metabólico cada 1 a 3 años y mantener lactancia y cambios de estilo de vida.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Criterios diagnósticos, metas y conducta por tipo de diabetes en el embarazo",
                    "columnas": ["Escenario", "Criterio / umbral clave", "Manejo o seguimiento"],
                    "filas": [
                        ["CTOG 75 g (1 paso, 24–28 sem)", "Ayuno >=92, 1 h >=180 o 2 h >=153 mg/dL (1 valor)", "Diagnóstico DMG; dieta + automonitoreo"],
                        ["CTOG 100 g (2 pasos, tras 50 g)", "95 / 180 / 155 / 140 mg/dL (>=2 valores)", "Carpenter-Coustan; si 50 g >=130–140 mg/dL"],
                        ["Metas capilares diarias", "Ayuno <95 · 1 h <140 · 2 h <120 mg/dL", "Si >20–30 % fuera de meta → farmacoterapia"],
                        ["DM1 / DM2 sensor continuo", "TIR 63–140 mg/dL >70 % · HbA1c <6.0 %", "AAS 150 mg/noche sem 12–36 + ecocardiograma"],
                        ["CAD obstétrica (consenso 2024)", "BHB >=3.0 mmol/L, pH <7.30 o HCO3 <18", "Verificar K >=3.5 mEq/L antes de insulina IV"],
                        ["Posparto (4–12 semanas)", "CTOG 75 g (ayuno y 2 horas)", "Repetir tamizaje cada 1–3 años de por vida"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir el tamizaje temprano en primer trimestre en pacientes obesas o con antecedentes de DMG dejando oculta una diabetes pregestacional.",
                    "Iniciar insulina IV en cetoacidosis diabética obstétrica con potasio sérico <3.5 mEq/L o sin revisar electrolitos por riesgo de arritmia mortal.",
                    "Practicar cesárea de urgencia por desaceleraciones fetales secundarias a CAD antes de rehidratar y estabilizar la acidosis materna.",
                    "Continuar inhibidores de la ECA, ARA-II o estatinas tras confirmar embarazo en diabetes pregestacional o usar metformina con TFG <30 mL/min.",
                    "Usar exclusivamente HbA1c posparto entre las semanas 4 y 12 en lugar de curva oral con 75 g de glucosa para reclasificar a la madre.",
                ],
                "perlas": [
                    "Las hormonas placentarias inducen resistencia insulínica máxima tras la semana 24; la insulina materna no cruza la placenta, pero la glucosa sí lo hace.",
                    "Una glucosa en ayuno persistente >=95 mg/dL es el predictor más fuerte de macrosomía fetal y amerita iniciar insulina basal si falla la dieta.",
                    "Toda paciente con diabetes tipo 1 o 2 debe recibir AAS 150 mg/día nocturno desde semana 12 a 36 y ecocardiografía fetal entre semanas 18 y 22.",
                    "En el embarazo, la cetoacidosis diabética puede cursar con glucemias menores a 200 mg/dL; ante náusea, vómito y taquipnea mide cetonas y gasometría.",
                    "Una caída abrupta de requerimientos de insulina al final del tercer trimestre sugiere insuficiencia placentaria y exige vigilancia fetal inmediata.",
                    "La reclasificación entre semanas 4 y 12 posparto con CTOG 75 g es obligatoria; hasta la mitad de las mujeres desarrollará diabetes tipo 2 en diez años.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al segundo tema de Ginecología y Obstetricia R2 Bloque 1: diabetes gestacional y pregestacional. Diagnosticar a tiempo, ajustar insulina con precisión y evitar una cetoacidosis euglucémica cambian el pronóstico materno y neonatal.",
                "puentes": [
                    "Arranquemos con la fisiopatología placentaria, la cascada de Pedersen y por qué la hiperglucemia preconcepcional causa embriopatía.",
                    "Ahora comparemos el tamizaje temprano de diabetes franca y las dos estrategias clásicas entre semanas 24 y 28: uno frente a dos pasos.",
                    "Revisemos la terapia nutricional médica, el ejercicio posprandial y las metas glucémicas capilares y de monitoreo continuo.",
                    "Pasemos a la farmacoterapia: cálculo de insulina, papel y candado renal de la metformina, aspirina de 150 miligramos y suspensión de teratógenos.",
                    "Analicemos la emergencia más temida: la cetoacidosis diabética obstétrica euglucémica con su candado de potasio, más la vigilancia fetal.",
                    "Cerremos con el momento del nacimiento, el control estricto intraparto y la reclasificación obligatoria entre las cuatro y doce semanas posparto.",
                ],
                "cierre": "Controla el metabolismo desde antes de concebir, respeta las metas capilares, jamás inicies insulina en cetoacidosis con potasio bajo y no olvides la curva de 75 gramos después del parto.",
            },
            "tarjetas": [
                card("¿Qué valores diagnósticos exige la curva oral de 75 g (estrategia de un paso IADPSG/ADA) entre las semanas 24 y 28?", "Basta un valor alterado: ayuno >=92 mg/dL, 1 hora >=180 mg/dL o 2 horas >=153 mg/dL."),
                card("¿Cuántos valores alterados y qué cortes (Carpenter-Coustan) requiere la curva de 100 g tras tamiz de 50 g positivo?", "Al menos dos valores iguales o superiores a: ayuno 95, 1 hora 180, 2 horas 155 y 3 horas 140 mg/dL."),
                card("¿Cuáles son las metas glucémicas capilares diarias consensuadas por ADA y ACOG en diabetes durante el embarazo?", "Ayuno <95 mg/dL, 1 hora posprandial <140 mg/dL y 2 horas posprandial <120 mg/dL."),
                card("En el monitoreo continuo de glucosa de mujeres con diabetes tipo 1 embarazadas, ¿qué rango y porcentaje objetivo se busca?", "Tiempo en rango de 63 a 140 mg/dL superior al 70 %, con <4 % debajo de 63 mg/dL y <1 % debajo de 54 mg/dL."),
                card("¿Por qué la insulina es el tratamiento farmacológico de primera línea sobre metformina en diabetes gestacional según ACOG?", "Porque no atraviesa la placenta, logra ajuste flexible ante hiperglucemia creciente y evita exposición fetal directa."),
                card("¿Cuál es el límite diario de metformina en insuficiencia renal con TFG 30–44 mL/min y bajo qué umbral está contraindicada?", "Máximo 1,000 mg/día (sin iniciarla en ese rango) y estrictamente contraindicada con TFG <30 mL/min (FDA 2016 / KDIGO 2022)."),
                card("¿Qué anomalía congénita se considera altamente característica (aunque no exclusiva) de la embriopatía por diabetes pregestacional?", "El síndrome de regresión caudal, además de cardiopatías congénitas y defectos del tubo neural."),
                card("¿Qué umbral de potasio sérico bloquea el inicio inmediato de insulina en cetoacidosis diabética obstétrica (consenso 2024)?", "Potasio <3.5 mEq/L: debe reponerse potasio primero y diferir la insulina hasta alcanzar >=3.5 mEq/L."),
                card("¿Por qué la cetoacidosis diabética en el embarazo suele presentarse con glucemias cercanas o menores a 200 mg/dL?", "Por mayor consumo fetoplacentario de glucosa, hemodilución y menor amortiguación de bicarbonato debida a hiperventilación fisiológica."),
                card("¿Qué implica una caída súbita y no explicada de los requerimientos de insulina al final del tercer trimestre?", "Alerta potencial de insuficiencia placentaria que obliga a evaluación inmediata del bienestar fetal y crecimiento."),
                card("¿Con qué peso fetal estimado en una paciente diabética sugiere ACOG ofrecer cesárea programada para prevenir distocia de hombros?", "Peso fetal estimado >=4,500 gramos en mujeres con diabetes gestacional o pregestacional."),
                card("¿Qué estudio exacto y en qué intervalo posparto reclasifica obligatoriamente a una mujer que cursó con diabetes gestacional?", "Curva de tolerancia oral con 75 g de glucosa (ayuno y 2 horas) entre las semanas 4 y 12 posparto; después cada 1–3 años."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 26 semanas se realiza curva de tolerancia oral con 75 g de glucosa en un paso y reporta: ayuno 94 mg/dL, 1 hora 172 mg/dL y 2 horas 148 mg/dL. ¿Cuál es la interpretación correcta?",
                    [
                        ("Resultado normal porque solo un valor superó el punto de corte", False, "En la curva de 75 g de un paso (IADPSG/ADA/OMS) basta un único valor alterado para establecer el diagnóstico."),
                        ("Diabetes gestacional confirmada por glucemia en ayuno >=92 mg/dL", True, "Exacto: en la estrategia de un paso se requiere >=1 valor alterado (ayuno >=92, 1 h >=180 o 2 h >=153 mg/dL)."),
                        ("Diabetes pregestacional manifiesta que exige ecocardiograma fetal urgente mañana", False, "Para diabetes franca se requiere ayuno >=126 mg/dL o HbA1c >=6.5 %; el ayuno de 94 mg/dL define DMG."),
                        ("Curva no válida que debe repetirse con carga de 100 gramos en cuatro semanas", False, "No se retrasa ni se reemplaza una curva de 75 g correctamente realizada."),
                    ],
                ),
                preg(
                    2,
                    "En una mujer de 10 semanas con diabetes tipo 1 mal controlada (HbA1c 8.6 %), ¿qué estudio prenatal dirigido es indispensable agregar alrededor de las semanas 18 a 22 además del ultrasonido estructural?",
                    [
                        ("Ecocardiografía fetal especializada por alto riesgo de cardiopatía congénita", True, "Correcto: la hiperglucemia preconcepcional duplica a cuadruplica las malformaciones cardíacas mayores fetales."),
                        ("Radiografía simple de abdomen materno para descartar regresión caudal", False, "Las radiografías no son estudio de tamizaje estructural fetal en segundo trimestre."),
                        ("Amniocentesis rutinaria para medir insulina en líquido amniótico", False, "No sustituye el tamizaje estructural ni ecocardiográfico en diabetes pregestacional."),
                        ("Curva de tolerancia oral de 75 gramos para confirmar la diabetes tipo 1", False, "Una carga de glucosa en diabetes tipo 1 conocida es innecesaria y riesgosa por riesgo de cetoacidosis."),
                    ],
                ),
                preg(
                    3,
                    "Una gestante de 30 semanas con diabetes tipo 1 consulta por vómito persistente, taquipnea y malestar general. La glucosa capilar es de 178 mg/dL, el beta-hidroxibutirato es 4.1 mmol/L, el pH arterial 7.23, bicarbonato 14 mmol/L y potasio 3.1 mEq/L. ¿Qué paso terapéutico va primero?",
                    [
                        ("Descartar cetoacidosis porque la glucosa está por debajo de 250 mg/dL y dar metoclopramida oral", False, "Cetoacidosis euglucémica confirmada por BHB >=3.0 mmol/L, pH <7.30 y bicarbonato <18."),
                        ("Administrar bolo de insulina regular IV 10 UI inmediatamente antes de obtener potasio de control", False, "Iniciar insulina con potasio <3.5 mEq/L induce hipokalemia letal y arritmias ventriculares."),
                        ("Hidratación con cristaloide isotónico y reposición inmediata de potasio IV, difiriendo insulina hasta lograr K >=3.5 mEq/L", True, "Exacto: bajo el consenso ADA/EASD/JBDS 2024, la hipokalemia <3.5 mEq/L bloquea el inicio de insulina hasta reponer potasio."),
                        ("Realizar cesárea de urgencia antes de corregir la acidosis para proteger el pH cerebral fetal", False, "La estabilización hemodinámica y metabólica materna siempre precede a la decisión de interrupción."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál es la meta recomendada de glucosa materna durante el trabajo de parto activo y la cesárea en una paciente con diabetes tratada con insulina para minimizar la hipoglucemia neonatal?",
                    [
                        ("140 a 180 mg/dL", False, "Ese rango eleva el riesgo de hiperinsulinemia aguda y posterior hipoglucemia neonatal severa."),
                        ("70 a 110 mg/dL", True, "Correcto: el control estricto intraparto (70–110 mg/dL) con monitoreo cada 1–2 h reduce significativamente la hipoglucemia del recién nacido."),
                        ("50 a 70 mg/dL", False, "Expone a hipoglucemia materna sintomática y neuroglucopenia."),
                        ("180 a 220 mg/dL", False, "Rango marcadamente hiperglucémico con acidosis e hipoglucemia neonatal reactiva."),
                    ],
                ),
                preg(
                    5,
                    "Respecto al tamizaje de diabetes gestacional en México mediante estrategia de dos pasos, ¿qué secuencia es correcta a las 24–28 semanas?",
                    [
                        ("HbA1c en ayuno seguida de insulina basal sérica", False, "La HbA1c carece de sensibilidad suficiente para tamizar DMG entre semanas 24 y 28."),
                        ("Tamiz de 50 g sin ayuno (corte >=130–140 mg/dL a la hora) seguido de CTOG de 100 g buscando >=2 valores altos", True, "Exacto: reproduce el protocolo clásico ACOG / Carpenter-Coustan en dos pasos."),
                        ("Glucosa capilar posprandial única; si >=120 mg/dL diagnosticar diabetes pregestacional", False, "Una medición capilar aislada no reemplaza el protocolo de dos pasos."),
                        ("CTOG de 75 g seguida siempre de una segunda curva de 100 g", False, "Son estrategias alternativas mutuamente excluyentes, no secuenciales."),
                    ],
                ),
                preg(
                    6,
                    "En una paciente de 29 semanas con diabetes gestacional bajo dieta adecuada, ¿cuál de los siguientes patrones obliga a iniciar insulina?",
                    [
                        ("Ayunos de 84 a 91 mg/dL con posprandiales de 1 hora entre 118 y 132 mg/dL", False, "Todos los valores cumplen perfectamente las metas de ADA y ACOG."),
                        ("Un único valor aislado de 146 mg/dL tras una comida festiva con 95 % restante en meta", False, "Un registro aislado no indica fármacos; se refuerza la educación nutricional y se vigila."),
                        ("Ayunos de 102 a 112 mg/dL en cuatro de siete días pese a apego estricto al plan nutricional", True, "Correcto: más de 20–30 % de cifras fuera de meta en ayuno (<95 mg/dL) indica iniciar insulina basal."),
                        ("Cetonuria matutina leve que desaparece al añadir una colación nocturna de carbohidratos complejos", False, "Corregir la cetosis de inanición con colación nocturna es el manejo dietético correcto."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente con diabetes tipo 2 de ocho años de evolución y retinopatía leve acude a las 11+3 semanas. Además de ajustar insulina y suspender estatinas e IECA, ¿qué profilaxis obstétrica corresponde?",
                    [
                        ("Ácido acetilsalicílico 150 mg/día por la noche desde semana 12 hasta semana 36", True, "Exacto: la diabetes pregestacional es factor mayor de preeclampsia (GPC-IMSS-028-22, FIGO, ISSHP; ACOG indica 81 mg/día)."),
                        ("Naproxeno 500 mg c/12 h a partir de la semana 24 para disminuir inflamación vascular", False, "Los AINEs deben evitarse desde la semana 20 y están contraindicados tras la semana 30."),
                        ("Metformina 2,550 mg/día incluso si la TFG cae a 24 mL/min", False, "La metformina está contraindicada con TFG <30 mL/min por riesgo de acidosis láctica."),
                        ("Ninguna profilaxis hasta que la tensión arterial supere 160/110 mmHg", False, "La profilaxis con AAS se inicia antes de la semana 16, no cuando ya apareció crisis hipertensiva."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer con diabetes gestacional controlada con dieta se encuentra en la semana 38+4 con peso fetal estimado de 3,350 g, líquido normal y trazo categoría I. ¿Cuándo conviene planear el nacimiento?",
                    [
                        ("Cesárea programada hoy mismo a las 38+4 semanas por el diagnóstico de DMG", False, "No existe indicación de cesárea electiva ni de parto antes de las 39 semanas en DMG dietética sin complicaciones."),
                        ("Inducción electiva urgente a las 36+0 semanas en todos los casos", False, "Inducir antes de término sin complicaciones aumenta morbilidad respiratoria neonatal."),
                        ("Esperar hasta la semana 43 para maximizar el peso neonatal", False, "Prolongar más allá de 40+6–41 semanas incrementa riesgo de óbito y macrosomía."),
                        ("Permitir parto espontáneo o programar inducción entre las 39+0 y 40+6 semanas", True, "Correcto: en DMG bien controlada con dieta sin complicaciones fetales ni maternas se puede esperar hasta 39+0–40+6 semanas."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Diabetes gestacional con ayuno rebelde e ingreso tardío con vómito",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente de 26 semanas con índice de masa corporal de 33 kg/m². La curva oral con 75 g reporta: ayuno 96 mg/dL, 1 hora 174 mg/dL y 2 horas 149 mg/dL. ¿Cuál es tu diagnóstico y manejo inicial?",
                        "opciones": [
                            {"t": "Descartar diabetes gestacional porque solo tiene un valor alterado y dar dieta libre", "ok": False, "ir": "n1", "fb": "En la curva de 75 g de un paso basta un solo valor alterado (ayuno >=92 mg/dL) para diagnosticar diabetes gestacional."},
                            {"t": "Diagnosticar diabetes gestacional, indicar terapia nutricional, ejercicio posprandial y automonitoreo con metas <95 / <140 / <120 mg/dL", "ok": True, "ir": "n2", "fb": "Diagnóstico exacto y primer escalón terapéutico basado en metas claras de ADA y ACOG."},
                            {"t": "Programar cesárea inmediata a las 37 semanas con metformina 2,000 mg/día sin probar dieta", "ok": False, "ir": "n1", "fb": "70–85 % responden a dieta y ejercicio, y la DMG controlada puede llegar a 39–40+6 semanas."},
                        ],
                    },
                    "n2": {
                        "texto": "Dos semanas después, el registro capilar muestra ayunos de 106–114 mg/dL en cinco de siete días, con posprandiales entre 125 y 138 mg/dL. ¿Qué ajuste realizas?",
                        "opciones": [
                            {"t": "Iniciar insulina basal nocturna (NPH o detemir) titulada para alcanzar ayuno <95 mg/dL y planear vigilancia fetal desde semana 32", "ok": True, "ir": "n3", "fb": "Excelente manejo: el fallo persistente del ayuno amerita insulina basal (primera línea) y seguimiento fetal estrecho."},
                            {"t": "Suprimir los carbohidratos por completo (<30 g/día) para bajar el ayuno aunque genere cetonuria", "ok": False, "ir": "n2", "fb": "La restricción extrema provoca cetonemia de inanición perjudicial para el neurodesarrollo fetal."},
                            {"t": "Aumentar la meta de ayuno a 130 mg/dL para evitar inyecciones", "ok": False, "ir": "n2", "fb": "Elevar las metas favorece macrosomía, policitemia e hipoglucemia neonatal."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente completa su gestación con buen control, peso fetal estimado de 3,620 g y parto vaginal eutócico a las 39+2 semanas. ¿Qué indicación de egreso garantiza prevención metabólica a largo plazo?",
                        "opciones": [
                            {"t": "Continuar la misma dosis de insulina de tercer trimestre durante un año sin controles", "ok": False, "ir": "n3", "fb": "La resistencia insulínica placentaria cae tras el parto; mantener esa dosis causaría hipoglucemias severas."},
                            {"t": "Dar de alta definitiva con una sola HbA1c a las dos semanas del parto", "ok": False, "ir": "n3", "fb": "La HbA1c temprana no sustituye la curva diagnóstica posparto recomendada."},
                            {"t": "Suspender insulina, fomentar lactancia materna y reclasificar con CTOG de 75 g entre semanas 4 y 12 posparto (luego cada 1–3 años)", "ok": True, "ir": "fin", "fb": "Plan integral impecable: protege a la madre de hipoglucemia puerperal y detecta oportunamente diabetes tipo 2 o prediabetes."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje de diabetes gestacional y pregestacional: curvas de uno frente a dos pasos, metas diarias, insulina frente a metformina, CAD obstétrica con potasio >=3.5 y reclasificación posparto.",
                    },
                },
            },
            "guias": [
                {"nombre": "ADA Standards of Care in Diabetes — Management of Diabetes in Pregnancy", "anio": 2025, "url": "https://diabetesjournals.org/care/issue/48/Supplement_1"},
                {"nombre": "ACOG Practice Bulletin No. 190 — Gestational Diabetes Mellitus", "anio": 2018, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2018/02/gestational-diabetes-mellitus"},
                {"nombre": "ACOG Practice Bulletin No. 201 — Pregestational Diabetes Mellitus", "anio": 2018, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2018/12/pregestational-diabetes-mellitus"},
                {"nombre": "GPC-IMSS-028-22 — Prevención de Preeclampsia (AAS en Diabetes Pregestacional)", "anio": 2022, "url": "https://www.imss.gob.mx/profesionales-salud/gpc"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b1-tiroidea-hematologica-autoinmune",
            "numero": 3,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Patología tiroidea, hematológica y autoinmune en el embarazo",
            "subtitulo": "Adaptación tiroidea e hipo/hipertiroidismo gestacional (PTU vs metimazol), anemia ferropénica severa y hierro intravenoso, trombocitopenia gestacional frente a PTI, lupus eritematoso sistémico y síndrome antifosfolípido",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Eje hipotálamo-hipófisis-tiroides en embarazo, propiltiouracilo frente a metimazol, cortes de anemia y hierro IV, algoritmo de trombocitopenia, actividad lúpica vs preeclampsia y síndrome antifosfolípido",
            "preguntaInicial": "Atiendes a una mujer de 9 semanas con enfermedad de Graves sintomática, historia de anemia microcítica con intolerancia al hierro oral y lupus eritematoso sistémico en remisión tratado con hidroxicloroquina: ¿por qué debes cambiar a propiltiouracilo durante el primer trimestre, qué no puedes suspender del manejo lúpico y qué estudios distinguirán más adelante un brote renal lúpico de preeclampsia?",
            "resumen": {
                "intro": "Las enfermedades tiroideas, hematológicas y autoinmunes coinciden frecuentemente en edad fértil y pueden simular urgencias como preeclampsia severa. El residente de segundo año debe ajustar rangos gestacionales, prescribir fármacos seguros por trimestre, distinguir trastornos benignos de amenazas hematológicas reales y vigilar al feto ante anticuerpos anti-Ro o TRAb.",
                "secciones": [
                    {
                        "titulo": "Adaptación tiroidea fisiológica, hipotiroidismo manifiesto y subclínico",
                        "rotulos": [
                            "Efecto de estrógenos y hCG sobre el eje",
                            "Rangos trimestrales de TSH y T4 libre",
                            "Hipotiroidismo manifiesto y ajuste de levotiroxina",
                            "Conducta en hipotiroidismo subclínico y anti-TPO",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b1-svg-tiroides-hemato-les",
                            "Resumen operativo de patología tiroidea (PTU vs metimazol), anemia y hierro IV, trombocitopenia gestacional vs PTI, y manejo de LES y SAF en el embarazo.",
                        ),
                        "puntos": [
                            "Durante la gestación coinciden tres adaptaciones endocrinas: los estrógenos duplican la globulina fijadora de tiroxina elevando T4 y T3 totales; la gonadotropina coriónica humana comparte subunidad alfa con TSH y estimula débilmente su receptor reduciendo su concentración en primer trimestre; y aumenta la depuración renal de yodo junto al consumo fetoplacentario. Por ello, una tiroides sana incrementa su síntesis hormonal entre un 25 y un 50 %.",
                            "La guía ATA 2017 recomienda emplear rangos de referencia locales específicos por trimestre; cuando no se cuenta con valores poblacionales validados, debe restarse aproximadamente 0.4 mU/L al límite superior normal no gestante (lo que sitúa el corte cercano a 4.0 mU/L en lugar del antiguo umbral rígido de 2.5 mU/L). Además, considera que los ensayos automatizados de T4 libre pueden subestimar levemente durante el tercer trimestre.",
                            "El hipotiroidismo manifiesto no tratado aumenta significativamente aborto espontáneo, preeclampsia, desprendimiento placentario, anemia, parto pretérmino y alteración del neurodesarrollo fetal, ya que el feto depende de tiroxina materna hasta las semanas 16–20. Inicia levotiroxina de inmediato; en mujeres con diagnóstico previo incrementa empíricamente la dosis un 25–30 % (por ejemplo, dos tabletas extra por semana) controlando TSH cada cuatro semanas durante la primera mitad.",
                            "En el hipotiroidismo subclínico, ATA 2017 recomienda tratar con levotiroxina si los anticuerpos anti-peroxidasa tiroidea (anti-TPO) son positivos y la TSH supera el límite trimestral específico (y siempre cuando TSH >10 mU/L sin importar anticuerpos). Puede considerarse tratamiento con anti-TPO negativo cuando TSH supera 4.0 mU/L; tras el nacimiento regresa a la dosis preconcepcional y solicita control de TSH a las seis semanas posparto. Aconseja tomar levotiroxina en ayuno separada al menos cuatro horas del hierro o calcio.",
                        ],
                    },
                    {
                        "titulo": "Hipertiroidismo gestacional, enfermedad de Graves y tormenta tiroidea",
                        "rotulos": [
                            "Tirotoxicosis gestacional transitoria vs Graves",
                            "Elección trimestral: PTU frente a metimazol",
                            "Meta hormonal y riesgo fetal por TRAb",
                            "Manejo agudo de la tormenta tiroidea",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-tiroides-eje",
                            "Regulación del eje hipotálamo-hipófisis-tiroides para diferenciar supresión fisiológica por hCG en hiperémesis de enfermedad autoinmune de Graves.",
                        ),
                        "puntos": [
                            "La causa más frecuente de TSH suprimida con T4 libre o T3 libre levemente elevadas al inicio del embarazo es la tirotoxicosis gestacional transitoria, asociada con hiperémesis gravídica o gestación múltiple. Carece de bocio, exoftalmos y anticuerpos contra el receptor de TSH (TRAb), cede espontáneamente hacia las semanas 14–18 y solo precisa soporte hidroelectrolítico sin antitiroideos. Por el contrario, la enfermedad de Graves cursa con TRAb positivos y exige manejo farmacológico.",
                            "El propiltiouracilo (PTU) es el antitiroideo preferido durante el primer trimestre (y en planeación preconcepcional inmediata) porque el metimazol se asocia a embriopatía característica: aplasia cutis, atresia de coanas y fístula traqueoesofágica. A partir del segundo trimestre suele rotarse a metimazol para reducir el riesgo raro pero grave de hepatotoxicidad materna fulminante vinculado al PTU, vigilando siempre transaminasas y biometría hemática ante fiebre u odinofagia por agranulocitosis.",
                            "El objetivo terapéutico con antitiroideos durante el embarazo es mantener la T4 libre en el límite superior normal (o discretamente por arriba) utilizando la mínima dosis posible; intentar normalizar completamente la TSH conduce a hipotiroidismo y bocio fetal por paso transplacentario. Mide anticuerpos TRAb temprano y hacia semanas 18–22: títulos elevados (>3 veces el límite) exigen vigilar crecimiento, bocio y taquicardia fetal con ultrasonido seriado.",
                            "La tormenta tiroidea obstétrica es infrecuente pero conlleva alta mortalidad materna por edema pulmonar, taquiarritmias e insuficiencia cardíaca de alto gasto. Ante fiebre alta, taquicardia desproporcionada (>140 lpm) y agitación (puntaje de Burch-Wartofsky >=45) ingresa a unidad crítica e inicia carga de PTU, solución yodada saturada al menos una hora después, betabloqueo con propranolol, hidrocortisona IV y antitérmicos; evita cesárea urgente antes de lograr estabilización.",
                        ],
                    },
                    {
                        "titulo": "Anemia severa, ferropenia gestacional y hemoglobinopatías de alto riesgo",
                        "rotulos": [
                            "Cortes gestacionales y ferritina diagnóstica",
                            "Hierro oral en días alternos vs hierro IV",
                            "Criterios de transfusión eritrocitaria",
                            "Talasemias y enfermedad de células falciformes",
                        ],
                        "puntos": [
                            "La expansión del volumen plasmático (40–50 %) supera al aumento de masa eritrocitaria (20–30 %), ocasionando hemodilución fisiológica. No obstante, la OMS y ACOG PB 233 definen anemia gestacional con hemoglobina <11.0 g/dL en el primer y tercer trimestre o <10.5 g/dL en el segundo; valores <7.0 g/dL constituyen anemia severa asociada con parto pretérmino, menor tolerancia a hemorragia, bajo peso neonatal y mayor mortalidad materna.",
                            "La ferropenia es la etiología predominante y se confirma con ferritina sérica <30 ng/mL sin inflamación aguda. En formas leves a moderadas administra 60–100 mg de hierro elemental oral en días alternos, esquema que evita picos sostenidos de hepcidina, eleva la absorción fraccional y mejora la tolerancia digestiva. Indica hierro intravenoso (sacarosa o carboximaltosa férrica) desde segundo trimestre ante intolerancia, malabsorción o anemia moderada-severa tardía, verificando ascenso de hemoglobina y reticulocitos a las dos o tres semanas.",
                            "Reserva la transfusión de concentrados eritrocitarios para hemoglobina <7.0 g/dL, cifras de 7.0–8.0 g/dL con inestabilidad cardiopulmonar o sangrado obstétrico activo. Cuando irrumpe una hemorragia posparto (OMS/FIGO/ICM 2025: >=300 mL con inestabilidad hemodinámica o >=500 mL en 24 horas), la anemia previa acelera drásticamente el choque hipovolémico; optimizar reservas de hierro antes del nacimiento resulta altamente preventivo.",
                            "Ante microcitosis persistente con ferritina normal o elevada (índice de Mentzer <13), descarta rasgos talasémicos mediante electroforesis de hemoglobina antes de indicar hierro intravenoso innecesario. En la enfermedad de células falciformes prescribe ácido fólico alto (4–5 mg/día), profilaxis de preeclampsia con AAS 150 mg/noche de semana 12 a 36, hidratación adecuada y vigilancia estrecha de crisis vasooclusivas o síndrome torácico agudo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 32 semanas con hemoglobina de 7.8 g/dL, volumen corpuscular medio de 71 fL y ferritina de 9 ng/mL suspendió el sulfato ferroso por vómito incoercible. Se encuentra asintomática en reposo y hemodinámicamente estable. ¿Cuál es la intervención óptima?",
                            "respuesta": "Administrar hierro intravenoso (sacarosa o carboximaltosa férrica) para repleción rápida y segura antes del nacimiento, ya que se encuentra en tercer trimestre con intolerancia oral y anemia ferropénica moderada-severa sin criterio urgente de transfusión.",
                        },
                    },
                    {
                        "titulo": "Trombocitopenia gestacional, PTI y exclusión de microangiopatías",
                        "rotulos": [
                            "Diagnóstico de trombocitopenia gestacional",
                            "Púrpura trombocitopénica inmune (PTI)",
                            "Umbrales para parto y bloqueo neuroaxial",
                            "Diagnósticos diferenciales potencialmente mortales",
                        ],
                        "puntos": [
                            "La trombocitopenia gestacional benigna afecta al 5–10 % de los embarazos por hemodilución y mayor depuración plaquetaria fisiológica. Aparece habitualmente al final del segundo o tercer trimestre, rara vez desciende debajo de 70,000–80,000/µL, cursa normotensa y asintomática y remite espontáneamente tras el alumbramiento sin riesgo hemorrágico neonatal ni necesidad de esteroides o cesárea electiva.",
                            "Sospecha púrpura trombocitopénica inmune (PTI) cuando la plaquetopenia precede al embarazo, se detecta desde el primer trimestre o cae por debajo de 70,000/µL fuera de preeclampsia. Se trata si existen plaquetas <30,000/µL, sangrado mucocutáneo o en el tercer trimestre antes del nacimiento mediante corticosteroides orales (prednisona 0.5–1 mg/kg/día) o inmunoglobulina intravenosa para respuesta acelerada.",
                            "Las metas seguras de recuento plaquetario son >=50,000/µL tanto para parto vaginal como para cesárea, y >=70,000/µL con tendencia estable y coagulación normal para anestesia neuroaxial según consensos SOAP/ASRA. Debido al paso transplacentario de anticuerpos IgG antiplaquetarios, evita monitoreo fetal invasivo con electrodos y maniobras instrumentadas traumáticas, aunque la cesárea rutinaria no resulta protectora.",
                            "Cualquier descenso súbito de plaquetas exige excluir causas mortales: solicita frotis periférico para descartar pseudotrombocitopenia por EDTA, tensión arterial y enzimas hepáticas para preeclampsia severa o HELLP, glucosa y bilirrubinas para hígado graso agudo, tiempos para coagulación intravascular diseminada y actividad de ADAMTS13 si sospechas púrpura trombocitopénica trombótica (sin demorar plasmaféresis cuando esté indicada).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 35 semanas con PTI conocida asintomática presenta descenso progresivo de plaquetas de 68,000 a 34,000/µL en tres semanas. Desea analgesia epidural y parto vaginal. ¿Qué tratamiento inicial indicas para elevar plaquetas en pocos días?",
                            "respuesta": "Iniciar prednisona oral o, si se requiere respuesta más veloz cerca del parto, inmunoglobulina intravenosa (IVIG 1 g/kg), con meta >=50,000/µL para parto o cesárea y >=70,000/µL estables para bloqueo neuroaxial seguro.",
                        },
                    },
                    {
                        "titulo": "Lupus eritematoso sistémico (LES) y síndrome antifosfolípido (SAF)",
                        "rotulos": [
                            "Planeación preconcepcional y fármacos compatibles",
                            "Brote lúpico renal frente a preeclampsia",
                            "Criterios de SAF y esquema antitrombótico",
                            "Vigilancia de anticuerpos anti-Ro y anti-La",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b5-les-saf",
                            "Mecanismos inmunológicos y clínicos del lupus eritematoso sistémico y síndrome antifosfolípido, enfatizando el riesgo de brotes, trombosis y morbilidad obstétrica.",
                        ),
                        "puntos": [
                            "El éxito obstétrico en lupus eritematoso sistémico exige al menos seis meses previos de remisión clínica y función renal estable sin teratógenos. Mantén hidroxicloroquina durante todo el embarazo y la lactancia porque disminuye brotes y trombosis; también son compatibles azatioprina, tacrolimus, ciclosporina y prednisona en dosis bajas. Están estrictamente prohibidos micofenolato mofetilo, metotrexato y ciclofosfamida.",
                            "En el tercer trimestre resulta esencial distinguir un brote renal lúpico de preeclampsia severa, pues ambos causan hipertensión y proteinuria: el brote suele disminuir complemento C3 y C4, elevar anticuerpos anti-dsDNA y mostrar sedimento urinario activo con cilindros hemáticos, respondiendo a inmunosupresión. La preeclampsia preserva complemento normal o alto, eleva sFlt-1/PlGF y ácido úrico, y se resuelve al nacer.",
                            "El síndrome antifosfolípido (criterios clínicos y ACR/EULAR 2023) combina trombosis o morbilidad obstétrica con positividad persistente (>=12 semanas) de anticoagulante lúpico, anticardiolipina o anti-beta2-glucoproteína I. En SAF obstétrico indica ácido acetilsalicílico 150 mg/día nocturno de semana 12 a 36 (GPC-IMSS-028-22, FIGO, ISSHP; ACOG 81 mg) más HBPM profiláctica; en SAF trombótico corresponde HBPM terapéutica.",
                            "Los anticuerpos maternos anti-Ro/SSA (y en menor proporción anti-La/SSB) atraviesan la placenta generando un riesgo de 1 a 2 % de bloqueo auriculoventricular congénito fetal, cifra que asciende a 15–18 % ante antecedente previo. La hidroxicloroquina reduce significativamente esa recurrencia; coordina ecocardiografía fetal periódica entre las semanas 16 y 26 para detectar alteraciones de conducción tempranas, derrame pericárdico o fibroelastosis endocárdica antes de que el bloqueo completo resulte irreversible.",
                        ],
                    },
                    {
                        "titulo": "Seguridad analgésica, vigilancia renal y anticoncepción en el puerperio",
                        "rotulos": [
                            "Ajuste de MgSO4 en nefritis lúpica",
                            "Seguridad perinatal de AINEs y tramadol",
                            "Profilaxis trombótica puerperal en SAF",
                            "Anticoncepción libre de estrógenos",
                        ],
                        "puntos": [
                            "Las pacientes con nefritis lúpica previa presentan alta incidencia de preeclampsia severa superpuesta y lesión renal aguda tardía. Si desarrollan creatinina >1.1 mg/dL o diuresis <30 mL/h, conserva la impregnación inicial de sulfato de magnesio pero reduce el mantenimiento a 1 g/h o suspéndelo vigilando reflejo patelar, frecuencia respiratoria >=12/min y magnesio sérico (ACOG PB 222).",
                            "En el control del dolor autoinmune o articular perinatal evita estrictamente AINEs desde la semana 20 de gestación por riesgo de disfunción renal fetal y oligohidramnios (alerta FDA 2020) y contraindícalos después de la semana 30 por cierre prematuro del conducto arterioso. Evita tramadol en lactancia (FDA 2017; riesgo neonatal en metabolizadores ultrarrápidos y Grupo II en México).",
                            "El puerperio multiplica tanto los brotes lúpicos como los eventos tromboembólicos. Continúa HBPM profiláctica durante seis semanas posparto en síndrome antifosfolípido obstétrico y mantén warfarina (compatible con lactancia) o HBPM terapéutica indefinida en el SAF trombótico. Si surge infección puerperal con daño renal, evita gentamicina con TFG <30 mL/min salvo indicación vital ajustando niveles.",
                            "Antes del egreso ofrece asesoría anticonceptiva conforme a los Criterios Médicos de Elegibilidad de la OMS: en síndrome antifosfolípido o lupus con anticuerpos antifosfolípido positivos, los hormonales combinados con estrógenos constituyen Categoría 4 por altísimo riesgo trombótico. Prefiere dispositivos intrauterinos de cobre o levonorgestrel (que además reducen menorragia asociada a anticoagulación).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 28 años con antecedente de trombosis venosa profunda y anticuerpos anticardiolipina persistentemente positivos solicita anticonceptivos orales combinados tras su parto. ¿Qué recomiendas?",
                            "respuesta": "Contraindicar de forma absoluta los hormonales combinados con estrógenos (Categoría 4 OMS) por alto riesgo de trombosis recurrente. Ofrecer dispositivo intrauterino de cobre o liberador de levonorgestrel (que además ayuda a controlar menorragia por anticoagulación) y mantener anticoagulación posparto.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de fármacos seguros frente a prohibidos en patología médica materna",
                    "columnas": ["Entidad", "Primera línea / compatible", "Evitar o contraindicado"],
                    "filas": [
                        ["Hipotiroidismo", "Levotiroxina (+25–30 % en gestación previa)", "Dejar sin ajuste TSH elevada en 1er trimestre"],
                        ["Enfermedad de Graves", "PTU (1er trim) → Metimazol (2do y 3er trim)", "Metimazol en 1er trim; yodo radiactivo I-131"],
                        ["Anemia ferropénica", "Hierro oral días alternos; hierro IV desde 2do trim", "Transfundir por rutina si estable con Hb >7 g/dL"],
                        ["PTI en embarazo", "Prednisona o IVIG (meta >=50 mil parto / >=70 mil epidural)", "Cesárea rutinaria o monitoreo invasivo fetal"],
                        ["LES / anti-Ro", "Hidroxicloroquina, azatioprina, tacrolimus", "Micofenolato, metotrexato y ciclofosfamida"],
                        ["SAF obstétrico / trombótico", "AAS 150 mg/noche + HBPM profiláctica o terapéutica", "DOACs; estrógenos combinados en posparto"],
                    ],
                },
                "banderas_rojas": [
                    "Suspender la hidroxicloroquina en una paciente con lupus al confirmar embarazo, disparando brotes renales y riesgo de bloqueo cardíaco fetal.",
                    "Mantener metimazol durante la organogénesis temprana o continuar propiltiouracilo innecesariamente con datos de hepatotoxicidad materna.",
                    "Confundir un brote de nefritis lúpica con preeclampsia (o viceversa) sin evaluar complemento C3/C4, anti-dsDNA y sedimento urinario.",
                    "Omitir el cambio preconcepcional de micofenolato, metotrexato o ciclofosfamida exponiendo al embrión a malformaciones graves.",
                    "Prescribir anticonceptivos con estrógenos combinados en el puerperio de una paciente con SAF o anticuerpos antifosfolípido positivos.",
                ],
                "perlas": [
                    "En mujeres con hipotiroidismo previo, incrementa empíricamente la dosis de levotiroxina un 25–30 % desde el primer control y vigila TSH cada cuatro semanas.",
                    "Recuerda la regla tiroidea por trimestre: propiltiouracilo en el primero para evitar embriopatía; metimazol desde el segundo para reducir hepatotoxicidad materna.",
                    "En enfermedad de Graves embarazada ajusta antitiroideos para mantener la T4 libre en el límite superior normal, evitando inducir bocio fetal.",
                    "La trombocitopenia gestacional es leve (>70–80,000/µL) y benigna; en PTI apunta a >=50,000/µL para el nacimiento y >=70,000/µL estables para neuroaxial.",
                    "La hidroxicloroquina es segura en embarazo y lactancia y constituye la piedra angular que protege tanto a la madre con LES como al corazón fetal si hay anti-Ro.",
                    "Ante LES con nefritis, la tríada complemento bajo + anti-dsDNA alto + cilindros hemáticos favorece brote lúpico sobre preeclampsia pura.",
                ],
            },
            "guion": {
                "entrada": "Seguimos en Ginecología y Obstetricia R2 Bloque 1 integrando tres grandes capítulos médicos: patología tiroidea, trastornos hematológicos y enfermedades autoinmunes. Aquí las decisiones de primer trimestre definen el pronóstico fetal completo.",
                "puentes": [
                    "Comencemos por los cambios fisiológicos del eje tiroideo y cómo ajustar levotiroxina en hipotiroidismo manifiesto y subclínico.",
                    "Ahora diferenciemos la tirotoxicosis gestacional transitoria de la enfermedad de Graves, y la rotación estratégica entre PTU y metimazol.",
                    "Pasemos a la anemia ferropénica gestacional, cuándo usar hierro oral en días alternos frente a intravenoso y cómo abordar hemoglobinopatías.",
                    "Revisemos la trombocitopenia gestacional frente a la púrpura trombocitopénica inmune, con umbrales exactos para parto y analgesia neuroaxial.",
                    "Entremos al corazón inmunológico: lupus eritematoso sistémico, cómo distinguir brote renal de preeclampsia y esquemas en síndrome antifosfolípido.",
                    "Cerremos con seguridad analgésica, vigilancia renal con magnesio y elección de anticoncepción libre de estrógenos en el puerperio.",
                ],
                "cierre": "Ajusta hormonas pensando en ambos pacientes, no suspendas hidroxicloroquina, exige cifras plaquetarias seguras antes de puncionar y blinda el puerperio contra la trombosis.",
            },
            "tarjetas": [
                card("¿Cuánto se recomienda aumentar empíricamente la dosis previa de levotiroxina al confirmar embarazo en mujeres con hipotiroidismo?", "Aproximadamente un 25 a 30 % (por ejemplo, dos tabletas extra a la semana), vigilando TSH cada 4 semanas en la primera mitad."),
                card("¿Qué cambio en los rangos de TSH sugiere ATA 2017 cuando el laboratorio no dispone de valores locales específicos del primer trimestre?", "Restar aproximadamente 0.4 mU/L al límite superior normal no gestante (aprox. 4.0 mU/L), en vez de aplicar 2.5 mU/L rígido a todas."),
                card("¿Qué antitiroideo se prefiere en el primer trimestre de enfermedad de Graves y a cuál se rota en el segundo trimestre?", "Propiltiouracilo (PTU) en el primer trimestre (menor riesgo de embriopatía); rotar a metimazol desde el segundo (menor hepatotoxicidad materna)."),
                card("¿Qué diferencia clínica y serológica permite distinguir tirotoxicosis gestacional transitoria de enfermedad de Graves?", "La transitoria se asocia a hiperémesis, carece de bocio/exoftalmos y tiene TRAb negativos; Graves presenta TRAb positivos y requiere antitiroideos."),
                card("¿Cuál es la meta de T4 libre bajo antitiroideos en el embarazo para evitar hipotiroidismo y bocio fetal?", "Mantener la T4 libre en el límite superior normal (o ligeramente por encima) usando la mínima dosis eficaz del antitiroideo."),
                card("¿Qué puntos de corte de hemoglobina definen anemia en el primer, segundo y tercer trimestre gestacional (OMS/ACOG PB 233)?", "Hemoglobina <11.0 g/dL en primer y tercer trimestre, y <10.5 g/dL en el segundo trimestre (severa si <7.0 g/dL)."),
                card("¿Por qué administrar hierro oral en días alternos puede mejorar el tratamiento de la anemia ferropénica gestacional leve?", "Porque evita picos sostenidos de hepcidina, incrementa la absorción intestinal fraccional y reduce intolerancia gastrointestinal."),
                card("¿Cuáles son los umbrales plaquetarios típicos en PTI para permitir parto/cesárea y bloqueo neuroaxial seguro?", "Al menos 50,000/µL para parto vaginal o cesárea y >=70,000/µL con tendencia estable para anestesia neuroaxial (SOAP/ASRA)."),
                card("¿Qué inmunomodulador debe continuarse durante todo el embarazo y la lactancia en lupus eritematoso sistémico?", "La hidroxicloroquina, porque disminuye brotes maternos, trombosis y recurrencia de bloqueo cardíaco fetal en madres anti-Ro positivas."),
                card("¿Qué tres inmunosupresores utilizados en lupus están estrictamente prohibidos en el embarazo por teratogenicidad?", "Micofenolato mofetilo, metotrexato y ciclofosfamida (deben suspenderse y cambiarse a opciones seguras antes de concebir)."),
                card("¿Qué perfil de laboratorio ayuda a diferenciar un brote de nefritis lúpica frente a preeclampsia severa en el tercer trimestre?", "Brote lúpico: C3 y C4 bajos, anti-dsDNA elevado y cilindros hemáticos. Preeclampsia: complemento normal/alto, sFlt-1/PlGF alto y ácido úrico elevado."),
                card("En el síndrome antifosfolípido obstétrico sin trombosis previa, ¿qué esquema farmacológico se indica durante el embarazo y puerperio?", "AAS 150 mg/día nocturno sem 12 a 36 (GPC-IMSS-028-22; ACOG 81 mg) más HBPM en dosis profiláctica, continuándola 6 semanas posparto."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 8 semanas con antecedente de hipotiroidismo primario en manejo con levotiroxina 75 mcg/día acude a su primera consulta prenatal sintiéndose bien. ¿Qué ajuste empírico inicial corresponde mientras solicitas TSH?",
                    [
                        ("Suspender la levotiroxina hasta la semana 12 para evitar hiperestimulación con hCG", False, "Suspender levotiroxina en primer trimestre provoca hipotiroidismo grave con riesgo de aborto y daño neurocognitivo fetal."),
                        ("Aumentar la dosis entre 25 y 30 % (dos tabletas extra por semana) y citar control de TSH en cuatro semanas", True, "Exacto: el aumento de TBG y el consumo fetoplacentario elevan requerimientos tempranamente; ATA 2017 respalda incremento empírico del 25–30 %."),
                        ("Cambiar de inmediato levotiroxina por propiltiouracilo oral", False, "El PTU es un antitiroideo para hipertiroidismo, completamente contraindicado en hipotiroidismo."),
                        ("Mantener la dosis actual y revisar TSH únicamente en el puerperio", False, "No vigilar TSH durante la gestación deja subtratada a la mayoría de las pacientes."),
                    ],
                ),
                preg(
                    2,
                    "Una primigesta de 9 semanas consulta por náusea severa, vómito de 6 episodios diarios, pérdida ponderal de 3 kg, TSH de 0.04 mU/L y T4 libre levemente elevada. No tiene bocio ni exoftalmos y sus anticuerpos TRAb son negativos. ¿Cuál es la conducta apropiada?",
                    [
                        ("Iniciar metimazol 30 mg diarios por diagnóstico definitivo de Graves", False, "Sin TRAb ni signos oculares/bocio, se trata de tirotoxicosis gestacional transitoria; además el metimazol es teratogénico en 1er trimestre."),
                        ("Programar tiroidectomía subtotal urgente durante el primer trimestre", False, "Procedimiento injustificado ante un cuadro fisiológico autolimitado."),
                        ("Indicar soporte hídrico, electrolítico y antieméticos sin antitiroideos, repitiendo perfil tiroideo en 3–4 semanas", True, "Correcto: la tirotoxicosis mediada por hCG en hiperémesis suele resolverse espontáneamente al descender la hCG."),
                        ("Administrar yodo radiactivo I-131 en dosis ablativa baja", False, "El yodo radiactivo está absolutamente contraindicado durante todo el embarazo por destruir la tiroides fetal."),
                    ],
                ),
                preg(
                    3,
                    "En una gestante de 7 semanas con enfermedad de Graves activa (TRAb 5 veces el límite superior), ¿cuál opción terapéutica minimiza el riesgo teratogénico en el primer trimestre y qué se hace después?",
                    [
                        ("Iniciar propiltiouracilo (PTU) en primer trimestre y considerar cambio a metimazol en el segundo trimestre", True, "Exacto: evita la embriopatía por metimazol en organogénesis y reduce el riesgo de hepatotoxicidad materna por PTU en la segunda mitad."),
                        ("Mantener metimazol en dosis altas hasta la semana 36 para suprimir totalmente la TSH materna", False, "Exposición teratogénica en primer trimestre y sobretratamiento que genera bocio fetal."),
                        ("Administrar levotiroxina combinada con yodo radiactivo", False, "El I-131 está prohibido y levotiroxina empeoraría la tirotoxicosis."),
                        ("Suspender toda medicación porque Graves no afecta nunca al feto", False, "Los anticuerpos TRAb y el hipertiroidismo no controlado causan preeclampsia, falla cardíaca materna, óbito y tirotoxicosis fetal."),
                    ],
                ),
                preg(
                    4,
                    "Una gestante de 33 semanas con anemia (Hb 8.2 g/dL, VCM 69 fL, ferritina 8 ng/mL) presenta diarrea e intolerancia severa a las tabletas de hierro. Está estable y sin síntomas de choque. ¿Cuál es la conducta de elección?",
                    [
                        ("Transfundir dos concentrados eritrocitarios hoy aunque esté completamente estable", False, "La transfusión se reserva habitualmente para Hb <7.0 g/dL o descompensación cardiopulmonar/hemorragia activa."),
                        ("Suspender hierro y esperar que mejore espontáneamente después del parto", False, "Aumenta el riesgo de choque en HPP, prematurez y transfusión innecesaria."),
                        ("Indicar hierro intravenoso (carboximaltosa o sacarosa) para reposición rápida antes del nacimiento", True, "Correcto: en segundo/tercer trimestre con intolerancia oral y poco tiempo antes del parto, el hierro IV es seguro y eficaz."),
                        ("Cambiar a ácido fólico aislado 5 mg/día sin reponer hierro", False, "La microcitosis con ferritina 8 ng/mL es ferropenia pura y no responde a folato solo."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál hallazgo distingue mejor una trombocitopenia gestacional benigna de otras causas graves en el tercer trimestre?",
                    [
                        ("Plaquetas de 28,000/µL acompañadas de equimosis espontáneas desde la semana 9", False, "Cifras tan bajas y aparición temprana orientan fuertemente a PTI."),
                        ("Plaquetas de 92,000/µL detectadas a las 34 semanas en mujer normotensa, asintomática, con frotis y transaminasas normales", True, "Exacto: cuadro típico benigno >70–80,000/µL que resuelve tras el parto sin requerir tratamiento."),
                        ("Plaquetas de 65,000/µL con LDH de 980 UI/L y presión arterial de 162/106 mmHg", False, "Compatible con síndrome de HELLP / preeclampsia severa."),
                        ("Plaquetas de 18,000/µL con fiebre, déficit neurológico focal y esquistocitos abundantes", False, "Alarma crítica de púrpura trombocitopénica trombótica que requiere plasmaféresis urgente."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer con lupus eritematoso sistémico en remisión hace 10 meses acude en consulta preconcepcional tomando hidroxicloroquina, micofenolato mofetilo y enalapril. ¿Qué ajuste realizas antes de autorizar el embarazo?",
                    [
                        ("Suspender los tres fármacos juntos para que no tome ninguna pastilla", False, "Suspender hidroxicloroquina dispara brotes graves y pérdidas fetales."),
                        ("Suspender únicamente hidroxicloroquina y mantener micofenolato porque protege el riñón", False, "El micofenolato es altamente teratógeno y debe suspenderse antes de concebir."),
                        ("Mantener hidroxicloroquina, sustituir micofenolato por azatioprina y suspender enalapril (cambiar a labetalol o nifedipino LP si requiere)", True, "Exacto: mantiene control lúpico seguro en gestación y retira dos fármacos con alta teratogenicidad comprobada."),
                        ("Sustituir micofenolato por metotrexato semanal de baja dosis", False, "El metotrexato es también un potente teratógeno prohibido en embarazo."),
                    ],
                ),
                preg(
                    7,
                    "En una paciente de 31 semanas con lupus y anticuerpos anti-Ro/SSA positivos, ¿qué complicación fetal específica se vigila mediante ecocardiografía periódica entre las semanas 16 y 26?",
                    [
                        ("Hipertensión pulmonar persistente del recién nacido", False, "No es la complicación típica del paso transplacentario de anti-Ro."),
                        ("Hipotiroidismo fetal congénito bocioso", False, "Se vincula con antitiroideos en exceso o anticuerpos antitiroideos bloqueantes."),
                        ("Síndrome de transfusión feto-fetal", False, "Exclusivo de gestaciones gemelares monocoriales."),
                        ("Bloqueo auriculoventricular congénito fetal", True, "Correcto: los anticuerpos IgG anti-Ro/La pueden lesionar el nodo AV fetal; la hidroxicloroquina reduce significativamente este riesgo."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer con tres pérdidas gestacionales tempranas consecutivas y anticardiolipina IgG moderada-alta persistente a las 12 semanas acude embarazada de 10 semanas sin historia de trombosis. ¿Cuál es el esquema estándar?",
                    [
                        ("Ácido acetilsalicílico 150 mg/día nocturno (sem 12–36) más HBPM profiláctica todo el embarazo y 6 semanas posparto", True, "Exacto: esquema de elección en SAF obstétrico según GPC-IMSS-028-22/FIGO/ISSHP (ACOG 81 mg) junto con heparina profiláctica."),
                        ("Rivaroxabán 20 mg oral cada 24 horas hasta la semana 38", False, "Los anticoagulantes orales directos cruzan la placenta y están contraindicados en embarazo y lactancia."),
                        ("Ibuprofeno 400 mg cada 8 horas combinado con estrógenos orales", False, "AINEs perjudiciales tras semana 20 y estrógenos aumentan dramáticamente trombosis."),
                        ("Observación clínica sin medicación porque nunca ha tenido una trombosis venosa", False, "El SAF obstétrico requiere profilaxis antitrombótica para prevenir nueva pérdida e insuficiencia placentaria."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Graves, anemia ferropénica y lupus en una gestación de alto riesgo",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a una gestante de 9 semanas con enfermedad de Graves en tratamiento con metimazol 10 mg/día y lupus eritematoso sistémico con anti-Ro positivos en remisión tomando hidroxicloroquina 400 mg/día y prednisona 5 mg/día. ¿Qué ajuste inmediato realizas en el primer trimestre?",
                        "opciones": [
                            {"t": "Suspender hidroxicloroquina y mantener metimazol todo el embarazo sin cambios", "ok": False, "ir": "n1", "fb": "Error doble: el metimazol en organogénesis produce embriopatía y suspender hidroxicloroquina aumenta riesgo de brote y bloqueo fetal."},
                            {"t": "Rotar metimazol a propiltiouracilo (PTU) durante el primer trimestre y mantener hidroxicloroquina y prednisona baja", "ok": True, "ir": "n2", "fb": "Excelente criterio: proteges la organogénesis y mantienes la remisión lúpica y protección contra bloqueo AV fetal."},
                            {"t": "Administrar yodo radiactivo urgente y agregar metotrexato profiláctico", "ok": False, "ir": "n1", "fb": "Ambos tratamientos están absolutamente contraindicados en el embarazo."},
                        ],
                    },
                    "n2": {
                        "texto": "Hacia la semana 28 la paciente ya fue rotada de nuevo a metimazol en dosis mínima (T4 libre en límite superior normal). Refiere fatiga intensa; reporta Hb 8.4 g/dL, VCM 70 fL, ferritina 10 ng/mL e intolerancia gástrica total al hierro oral. Además tiene eco cardíaco fetal normal. ¿Cómo manejas la anemia?",
                        "opciones": [
                            {"t": "Administrar hierro intravenoso (sacarosa o carboximaltosa férrica) para reponer reservas antes del nacimiento", "ok": True, "ir": "n3", "fb": "Decisión óptima: tolera mal la vía oral y tiene anemia ferropénica moderada en tercer trimestre, sin criterio urgente de transfusión."},
                            {"t": "Indicar transfusión de tres paquetes globulares de inmediato por Hb 8.4 g/dL asintomática", "ok": False, "ir": "n2", "fb": "Sobretransfundir añade riesgo aloinmune innecesario cuando el hierro IV corrige eficazmente."},
                            {"t": "Suspender metimazol para curar la anemia ferropénica", "ok": False, "ir": "n2", "fb": "El hipertiroidismo no tratado precipita crisis tiroidea y pérdida fetal; la anemia es ferropénica."},
                        ],
                    },
                    "n3": {
                        "texto": "En la semana 34 presenta tensión arterial de 148/96 mmHg y proteinuria de 1.1 g/24 h. ¿Qué panel analítico ayuda a diferenciar un brote de nefritis lúpica frente a preeclampsia superpuesta?",
                        "opciones": [
                            {"t": "Solicitar únicamente ferritina sérica y velocidad de sedimentación globular", "ok": False, "ir": "n3", "fb": "Inespecíficas en embarazo; no distinguen actividad lúpica renal de disfunción placentaria."},
                            {"t": "Indicar inmediatamente anticonceptivos con estrógenos tras el parto aunque tenga anticuerpos antifosfolípido", "ok": False, "ir": "n3", "fb": "Los estrógenos están contraindicados en LES con anticuerpos antifosfolípido positivos."},
                            {"t": "Evaluar complemento C3/C4, anticuerpos anti-dsDNA, sedimento urinario activo (cilindros hemáticos) y cociente sFlt-1/PlGF junto con ácido úrico", "ok": True, "ir": "fin", "fb": "Razonamiento de excelencia: integraste la diferenciación inmunológica frente a placentaria antes de decidir inmunosupresión o interrupción."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el manejo de patología tiroidea, hematológica y autoinmune en el embarazo: PTU frente a metimazol, hierro IV, umbrales de PTI, protección con hidroxicloroquina y distinción brote lúpico frente a preeclampsia.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 223 — Thyroid Disease in Pregnancy", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2020/06/thyroid-disease-in-pregnancy"},
                {"nombre": "American Thyroid Association (ATA) Guidelines for Thyroid Disease During Pregnancy", "anio": 2017, "url": "https://www.liebertpub.com/doi/10.1089/thy.2016.0457"},
                {"nombre": "ACOG Practice Bulletin No. 233 — Anemia in Pregnancy", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2021/08/anemia-in-pregnancy"},
                {"nombre": "ACOG Practice Bulletin No. 207 — Thrombocytopenia in Pregnancy", "anio": 2019, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2019/03/thrombocytopenia-in-pregnancy"},
                {"nombre": "ACR Reproductive Health Guideline for Rheumatic and Musculoskeletal Diseases", "anio": 2020, "url": "https://www.rheumatology.org/practice-quality/clinical-support/clinical-practice-guidelines/reproductive-health"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b1-cardiopatia-nefropatia-tev",
            "numero": 4,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Cardiopatía, nefropatía y enfermedad tromboembólica en el embarazo",
            "subtitulo": "Cambios hemodinámicos y clasificación mWHO de riesgo cardíaco, valvulopatías y miocardiopatía periparto, enfermedad renal crónica y seguridad farmacológica, estratificación de TEP según ESC 2019, anticoagulación con HBPM y manejo en labor",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Sobrecarga cardiovascular gestacional, riesgo mWHO I–IV, estenosis mitral y prótesis mecánicas, ajuste renal de fármacos, algoritmo de tromboembolia pulmonar ESC 2019 y ventanas neuroaxiales ASRA 2025",
            "preguntaInicial": "Atiendes a una gestante de 30 semanas con antecedente de estenosis mitral reumática moderada que inicia disnea progresiva, ortopnea y edema unilateral de pierna izquierda: ¿qué clase de riesgo mWHO representa, qué estudio confirma tromboembolia venosa o pulmonar sin abusar del dímero D, cómo dosificas y ajustas la HBPM ante posible daño renal y qué ventana exige la analgesia epidural?",
            "resumen": {
                "intro": "La cardiopatía y la tromboembolia pulmonar figuran entre las principales causas de mortalidad materna actual. Junto con la nefropatía crónica, exigen al límite la reserva fisiológica en tercer trimestre y puerperio inmediato. El residente debe clasificar el riesgo mWHO, evitar fármacos nefrotóxicos o teratógenos y dominar la anticoagulación con HBPM y las ventanas neuroaxiales.",
                "secciones": [
                    {
                        "titulo": "Adaptación cardiovascular materna y clasificación mWHO de riesgo",
                        "rotulos": [
                            "Sobrecarga fisiológica y autotransfusión puerperal",
                            "Escala modificada de la OMS (mWHO I–IV)",
                            "Patologías en clase IV que contraindican gestación",
                            "Equipo multidisciplinario cardio-obstétrico",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b1-svg-cardio-nefro-tev",
                            "Guía visual rápida de riesgo cardíaco mWHO, manejo seguro en nefropatía crónica, estratificación ESC 2019 en TEP y anticoagulación con HBPM y ventanas ASRA 2025.",
                        ),
                        "puntos": [
                            "Desde la sexta semana gestacional caen las resistencias vasculares sistémicas, el volumen plasmático crece 40–50 % y el gasto cardíaco aumenta 30–50 % con elevación de la frecuencia cardíaca de 10–20 lpm. Durante el alumbramiento, la descompresión aortocava y la involución uterina provocan autotransfusión brusca de 300–500 mL capaz de precipitar edema pulmonar en cardiopatías vulnerables.",
                            "La clasificación modificada de la OMS (mWHO), adoptada por ESC 2018 y ACOG PB 212, estratifica el riesgo cardiovascular materno en cinco categorías (I, II, II–III, III y IV). Mientras la clase I comparte riesgo cercano a la población general, la clase III (prótesis valvular mecánica, ventrículo derecho sistémico o Fontan) exige seguimiento quincenal en centro de tercer nivel.",
                            "La clase mWHO IV agrupa entidades con riesgo de eventos cardíacos mayores de 40 a 100 % en las que el embarazo está contraindicado y requiere consejería especializada: hipertensión arterial pulmonar, síndrome de Eisenmenger, disfunción VI grave (FEVI <30 % o NYHA III–IV), miocardiopatía periparto previa residual, estenosis mitral o aórtica severa sintomática, coartación severa y aorta dilatada (>45 mm en Marfan o >50 mm en bicúspide).",
                            "En toda paciente clase mWHO II–III o superior se conforma desde el primer trimestre un equipo cardio-obstétrico integrado por ginecoobstetra, cardiólogo, anestesiólogo obstétrico y neonatólogo. El plan documentado establece monitoreo o telemetría intraparto, analgesia epidural temprana, vía vaginal con segunda fase acortada y vigilancia estrecha durante las primeras 48 a 72 horas posparto. Además revisa semanalmente disnea progresiva, ortopnea, estertores basales y saturación de oxígeno para detectar descompensación temprana.",
                        ],
                    },
                    {
                        "titulo": "Valvulopatías, prótesis mecánicas y miocardiopatía periparto",
                        "rotulos": [
                            "Estenosis mitral y aórtica en embarazo",
                            "Dilema antitrombótico en válvulas mecánicas",
                            "Criterios de miocardiopatía periparto",
                            "Anticoagulantes prohibidos y monitoreo anti-Xa",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b1-valvulopatias",
                            "Fisiopatología de las valvulopatías obstructivas y regurgitantes para comprender por qué la estenosis mitral y aórtica toleran mal la taquicardia y sobrecarga gestacional.",
                        ),
                        "puntos": [
                            "Las lesiones regurgitantes suelen tolerarse mejor por caída de la poscarga, pero las obstructivas son peligrosas. La estenosis mitral reumática se descompensa con la taquicardia gestacional porque acorta el llenado diastólico e incrementa la presión auricular izquierda. Trata con metoprolol cardioselectivo, restricción salina y diuréticos prudentes; si es refractaria en segundo trimestre, considera valvuloplastia percutánea con balón.",
                            "En prótesis valvulares mecánicas surge un dilema entre trombosis valvular materna mortal y embriopatía warfarínica (semanas 6 a 12). Según ESC/ACOG, cuando la dosis de warfarina es <=5 mg/día puede continuarse con consentimiento informado por menor trombosis; si requiere >5 mg/día se sustituye por HBPM ajustada o HNF IV entre semanas 6 y 12, retornando posteriormente a warfarina hasta la semana 36.",
                            "Cuando se emplea HBPM terapéutica en prótesis mecánicas, nunca basta calcular dosis ciega por peso debido al mayor aclaramiento renal del embarazo: vigila actividad anti-Xa pico (4 horas posdosis, meta 0.8–1.2 UI/mL) combinada con ácido acetilsalicílico a dosis baja. Los anticoagulantes orales directos están absolutamente prohibidos en válvulas mecánicas y durante todo el embarazo y la lactancia.",
                            "La miocardiopatía periparto se define como insuficiencia cardíaca con FEVI <45 % desde el último mes gestacional hasta cinco meses posparto sin otra causa identificable. El manejo incluye betabloqueadores compatibles, hidralazina más nitratos durante la gestación (reservando IECA compatibles como enalapril o captopril para el puerperio), diuréticos de asa y consideración especializada de bromocriptina junto con tromboprofilaxis. Si persiste disfunción residual, un embarazo ulterior conlleva alto riesgo de recaída.",
                        ],
                    },
                    {
                        "titulo": "Nefropatía crónica, preeclampsia superpuesta y ajuste renal de fármacos",
                        "rotulos": [
                            "Creatinina fisiológica y riesgo obstétrico renal",
                            "Control tensional seguro y prevención AAS 150 mg",
                            "Reglas renales de MgSO4, gentamicina y AINEs",
                            "Terapia sustitutiva renal en el embarazo",
                        ],
                        "puntos": [
                            "La hiperfiltración glomerular fisiológica reduce la creatinina sérica materna a 0.4–0.8 mg/dL, por lo que cifras >0.9–1.0 mg/dL ya reflejan disfunción renal oculta que amerita estudio. La enfermedad renal crónica eleva en proporción al estadio y proteinuria basal el riesgo de preeclampsia superpuesta, restricción del crecimiento fetal, parto pretérmino y pérdida irreversible de función renal.",
                            "Suspende desde el inicio IECA y ARA-II, sustituyéndolos por labetalol 100–200 mg cada 12 horas (máximo 2,400 mg/día) o nifedipino de liberación prolongada 30–60 mg cada 24 horas (máximo 120 mg/día; ACOG PB 203), evitando amlodipino como primera línea. Añade profilaxis con AAS 150 mg/día nocturno de semana 12 a 36 según GPC-IMSS-028-22, FIGO e ISSHP (ACOG/USPSTF indican 81 mg/día).",
                            "En deterioro renal aplica cuatro candados farmacológicos: en preeclampsia severa con creatinina >1.1 mg/dL o diuresis <30 mL/h baja el mantenimiento de MgSO4 a 1 g/h o suspéndelo (ACOG PB 222); evita AINEs desde la semana 20 y contraindícalos tras la semana 30 (FDA 2020); evita gentamicina con TFG <30 mL/min salvo urgencia vital; y topa metformina a 1,000 mg/día en TFG 30–44 (prohibida <30).",
                            "En hemodiálisis crónica gestacional se intensifican las sesiones a cinco a siete por semana (>36 horas semanales) buscando nitrógeno ureico predialítico <35–45 mg/dL para reducir polihidramnios y óbito. Ante lesión renal aguda secundaria a sepsis obstétrica, reanima con bolos prudentes de cristaloide de 1 a 2 litros con reevaluación hemodinámica (SMFM Consult 47), sin aplicar esquemas rígidos de 30 mL/kg.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una gestante de 22 semanas con enfermedad renal crónica estadio 3b (creatinina 1.6 mg/dL, TFG estimada 38 mL/min) acude con infecciones urinarias recurrentes y presión de 146/94 mmHg tomando losartán. ¿Qué cambios de seguridad realizas hoy?",
                            "respuesta": "Suspender losartán de inmediato y cambiar a labetalol 100–200 mg c/12 h o nifedipino LP 30–60 mg c/24 h; iniciar AAS 150 mg/noche hasta semana 36; evitar AINEs y reservar gentamicina solo si es vital con ajuste estricto; y si luego desarrolla preeclampsia severa, ajustar el mantenimiento de MgSO4 a 1 g/h o suspenderlo.",
                        },
                    },
                    {
                        "titulo": "Diagnóstico y estratificación de enfermedad tromboembólica en el embarazo",
                        "rotulos": [
                            "Tríada de Virchow y predilección izquierda",
                            "Diagnóstico de TVP y limitación del dímero D",
                            "Imagen pulmonar: gammagrafía V/Q vs angio-TAC",
                            "Estratificación pronóstica ESC 2019 en TEP",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-tep-pulmonar",
                            "Abordaje diagnóstico y hemodinámico de la tromboembolia pulmonar integrando sobrecarga de ventrículo derecho, biomarcadores y estratificación de riesgo ESC 2019.",
                        ),
                        "puntos": [
                            "El embarazo multiplica cuatro a cinco veces el riesgo de tromboembolia venosa (y de 20 a 60 veces en las primeras seis semanas posparto) por hipercoagulabilidad, estasis y lesión endotelial (tríada de Virchow). Entre el 80 y 90 % de las trombosis venosas profundas compromete el miembro inferior izquierdo debido a la compresión anatómica de la vena ilíaca común izquierda.",
                            "Estudia toda sospecha de trombosis venosa profunda proximal mediante ultrasonido compresivo venoso con Doppler de extremidades inferiores, añadiendo angiorresonancia pélvica sin gadolinio si sospechas compromiso iliofemoral aislado con rastreo negativo. El dímero D se eleva fisiológicamente con cada trimestre: nunca lo emplees de forma aislada para descartar tromboembolia durante segundo ni tercer trimestre.",
                            "Ante sospecha clínica de tromboembolia pulmonar (disnea súbita, dolor pleurítico, taquicardia o desaturación) no retrases ni niegues la imagen diagnóstica por temor a radiación, pues la dosis fetal es muy inferior a 50 mGy. Inicia radiografía de tórax: si resulta normal, la gammagrafía V/Q disminuye la radiación mamaria; si es anormal, realiza angio-TAC pulmonar.",
                            "Estratifica la TEP confirmada conforme a ESC 2019 en cuatro categorías: alto riesgo (choque o hipotensión persistente), intermedio-alto (ventrículo derecho dilatado más troponina elevada, incluso con puntaje sPESI de 0, requiriendo vigilancia estrecha y trombólisis de rescate si se deteriora), intermedio-bajo (solo un marcador positivo) y bajo riesgo. Inicia anticoagulación empírica ante alta sospecha clínica. En riesgo alto evalúa trombólisis sistémica salvavidas con equipo multidisciplinario.",
                        ],
                    },
                    {
                        "titulo": "Anticoagulación con HBPM, heparina no fraccionada y fármacos contraindicados",
                        "rotulos": [
                            "HBPM como fármaco obstétrico de elección",
                            "Cuándo preferir heparina no fraccionada (HNF)",
                            "Warfarina, DOACs y profilaxis de riesgo",
                            "Ajuste en obesidad y TFG <30 mL/min",
                        ],
                        "puntos": [
                            "La heparina de bajo peso molecular (HBPM), especialmente enoxaparina, representa el anticoagulante de elección en obstetricia (ASH 2018 y ACOG PB 196) porque no atraviesa la placenta, ofrece respuesta predecible y genera menos osteoporosis y trombocitopenia inducida por heparina que la no fraccionada. Dosis profiláctica habitual: 40 mg SC c/24 h; terapéutica: 1 mg/kg SC c/12 h (ajustable en obesidad extrema).",
                            "Con insuficiencia renal grave (TFG <30 mL/min) la HBPM se acumula peligrosamente, por lo que conviene preferir heparina no fraccionada subcutánea o intravenosa (o HBPM estrictamente reducida guiada por actividad anti-Xa). Asimismo, elige heparina no fraccionada ante inestabilidad hemodinámica, trombólisis posible o cercanía al trabajo de parto gracias a su vida media corta y reversibilidad completa con sulfato de protamina.",
                            "La warfarina cruza la placenta y debe evitarse entre semanas 6 y 12 (riesgo de embriopatía) y al término (hemorragia fetal), salvo excepciones seleccionadas de válvulas mecánicas; resulta compatible con la lactancia materna. Los anticoagulantes orales directos (apixabán, rivaroxabán, edoxabán y dabigatrán) están estrictamente prohibidos durante todo el embarazo y la lactancia.",
                            "Se indica tromboprofilaxis prenatal o posparto ante antecedentes de TEV no provocado o asociado a estrógenos, trombofilias de alto riesgo, síndrome antifosfolípido o factores poscesárea acumulados como obesidad grave o sepsis. Todo evento agudo de tromboembolia diagnosticado en el embarazo requiere tratamiento anticoagulante por al menos tres meses totales incluyendo mínimo seis semanas posparto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 semanas con TEP agudo hemodinámicamente estable presenta creatinina de 2.4 mg/dL (TFG de 24 mL/min). ¿Qué esquema anticoagulante es más seguro y por qué?",
                            "respuesta": "Heparina no fraccionada intravenosa guiada por TTPa o actividad anti-Xa (o HBPM estrictamente ajustada si es estable y monitorizada, pero HNF resulta preferible con TFG <30 mL/min). La HNF no depende de depuración renal exclusiva, tiene vida media corta y es completamente reversible con protamina ante un parto inminente.",
                        },
                    },
                    {
                        "titulo": "Manejo intraparto, ventanas neuroaxiales ASRA 2025 y puerperio seguro",
                        "rotulos": [
                            "Vía vaginal protegida en cardiopatías",
                            "Ventanas de suspensión para bloqueo neuroaxial",
                            "Prevención de HPP sin colapso hemodinámico",
                            "Reinicio posparto y lactancia segura",
                        ],
                        "puntos": [
                            "En la mayoría de las cardiopatías maternas se prefiere el parto vaginal con analgesia epidural bien titulada porque genera menor hemorragia, trombosis e infección que la cesárea (reservada para dilatación aórtica severa o inestabilidad grave). En clases mWHO III–IV se recomienda acortar la segunda fase mediante expulsivo asistido para evitar maniobras prolongadas de Valsalva que abaten el retorno venoso.",
                            "Respetar las ventanas de suspensión previas al bloqueo neuroaxial según ASRA 5.ª edición (2025) y SOAP evita el hematoma espinal compresivo irreversible: HBPM profiláctica requiere >=12 horas sin dosis; HBPM terapéutica >=24 horas; HNF profiláctica baja requiere 4–6 horas; y HNF IV terapéutica precisa 4–6 horas verificando normalización del TTPa.",
                            "En hemorragia posparto (OMS/FIGO/ICM 2025: pérdida >=300 mL con inestabilidad hemodinámica o >=500 mL en las primeras 24 horas), aplica oxitocina 20–40 UI diluidas en 1,000 mL de cristaloide en infusión IV lenta, jamás en bolo rápido por vasodilatación y taquicardia refleja. Evita metilergonovina en hipertensión y carboprost en asma o hipertensión pulmonar.",
                            "Verificada la hemostasia materna, suele reiniciarse HBPM profiláctica entre 4–6 horas tras parto vaginal o 6–12 horas tras cesárea (y la terapéutica idealmente a las 12–24 horas sin sangrado), esperando siempre >=4 horas después de retirar el catéter epidural según ASRA 2025. Tanto HNF, HBPM como warfarina son compatibles con lactancia; evita anticoncepción con estrógenos. Prefiere DIU de cobre, liberador de levonorgestrel o implante de progestágeno tras el parto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa en trabajo de parto activo de 6 cm una gestante de 38 semanas que se aplicó enoxaparina terapéutica de 80 mg SC hace exactamente 14 horas. ¿Es seguro colocar analgesia epidural en este momento?",
                            "respuesta": "No. La dosis terapéutica de HBPM exige una ventana mínima de >=24 horas desde la última aplicación antes de cualquier punción neuroaxial (ASRA 5.ª ed., 2025) por riesgo de hematoma espinal. Deben ofrecerse alternativas analgésicas sistémicas no neuroaxiales hasta cumplir 24 horas.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: riesgo mWHO, fármacos renales y ventanas neuroaxiales",
                    "columnas": ["Área clínica", "Criterio / dosis clave", "Restricción o acción obligatoria"],
                    "filas": [
                        ["mWHO IV", "HAP, Eisenmenger, FEVI <30 %, Marfan aorta >45 mm", "Contraindica embarazo; equipo cardio-obstétrico"],
                        ["Nefropatía + HTA", "Labetalol 100–200 mg c/12 h o nifedipino LP 30–60 mg/24 h", "IECA/ARA-II prohibidos; AAS 150 mg/noche sem 12–36"],
                        ["Ajuste TFG <30 mL/min", "Preferir HNF; evitar gentamicina y metformina", "MgSO4: bajar a 1 g/h o parar si Cr >1.1 o <30 mL/h"],
                        ["TEP intermedio-alto", "sPESI 0 con VD dilatado + troponina alta (ESC 2019)", "Vigilancia estrecha y trombólisis de rescate si deteriora"],
                        ["HBPM pre-neuroaxial", "Profiláctica >=12 h · Terapéutica >=24 h", "ASRA 5.ª ed. 2025; no punzar dentro de la ventana"],
                        ["HPP en cardiopatía", "Oxitocina 20–40 UI/1,000 mL en infusión IV lenta", "Nunca bolo rápido; evitar ergometrina/carboprost"],
                    ],
                },
                "banderas_rojas": [
                    "Autorizar embarazo sin asesoría multidisciplinaria en una paciente clase mWHO IV (hipertensión pulmonar, Eisenmenger o FEVI <30 %).",
                    "Descartar tromboembolia pulmonar en el tercer trimestre únicamente mediante un dímero D negativo o negar imagen por temor injustificado a radiación.",
                    "Colocar bloqueo neuroaxial a menos de 24 horas de una dosis terapéutica de HBPM o prescribir DOACs durante embarazo o lactancia.",
                    "Administrar bolos rápidos de oxitocina intravenosa en una paciente con estenosis mitral severa o hipertensión pulmonar durante el alumbramiento.",
                    "Mantener inhibidores de la ECA, ARA-II, gentamicina con TFG <30 mL/min o dosis plenas de MgSO4 en insuficiencia renal aguda.",
                ],
                "perlas": [
                    "La descompresión aortocava y la autotransfusión posparto elevan súbitamente la precarga: las primeras 24–72 h posparto son críticas en cardiopatía.",
                    "En embarazo, una creatinina sérica >0.9–1.0 mg/dL ya refleja filtración glomerular disminuida y obliga a buscar nefropatía oculta.",
                    "La trombosis venosa profunda gestacional afecta en un 80–90 % al miembro inferior izquierdo por compresión anatómica de la vena ilíaca común.",
                    "Bajo ESC 2019, un TEP con sPESI 0 pero ventrículo derecho dilatado y troponina elevada se maneja como riesgo intermedio-alto.",
                    "La HBPM no cruza la placenta y es primera línea; ante TFG <30 mL/min o parto inminente se prefiere heparina no fraccionada reversible con protamina.",
                    "En cardiopatías mWHO III–IV prefiere parto vaginal con epidural titulada y fase expulsiva asistida para evitar esfuerzos sostenidos de Valsalva.",
                ],
            },
            "guion": {
                "entrada": "Entramos al cuarto tema de Ginecología y Obstetricia R2 Bloque 1: cardiopatía, nefropatía y enfermedad tromboembólica. Dominar la fisiología hemodinámica y la anticoagulación marca la frontera entre un parto seguro y una tragedia prevenible.",
                "puentes": [
                    "Empecemos midiendo la sobrecarga circulatoria gestacional y el significado práctico de las clases mWHO I a IV.",
                    "Ahora abordemos las valvulopatías obstructivas, el dilema de las prótesis mecánicas y la miocardiopatía periparto.",
                    "Pasemos al riñón obstétrico: creatinina esperada, antihipertensivos seguros y ajustes indispensables ante TFG menor a treinta.",
                    "Revisemos cómo diagnosticar trombosis y tromboembolia pulmonar sin trampas del dímero D, y cómo estratificar riesgo con ESC 2019.",
                    "A continuación dominemos la dosificación segura de HBPM frente a heparina no fraccionada y qué anticoagulantes quedan proscritos.",
                    "Cerremos en sala de labor: expulsivo asistido, ventanas neuroaxiales ASRA 2025, oxitocina lenta y lactancia segura.",
                ],
                "cierre": "Evalúa siempre la reserva cardiopulmonar y renal antes de administrar fármacos o líquidos, respeta cada hora de las ventanas ASRA y coordina desde el primer trimestre al equipo cardio-obstétrico.",
            },
            "tarjetas": [
                card("¿Qué entidades principales pertenecen a la clase mWHO IV en la que el embarazo está contraindicado por altísimo riesgo materno?", "Hipertensión pulmonar, síndrome de Eisenmenger, FEVI <30 %, estenosis mitral/aórtica severa sintomática y Marfan con aorta >45 mm."),
                card("¿Por qué el puerperio inmediato (primeras 24–72 h) suele desencadenar edema pulmonar en mujeres con estenosis mitral severa?", "Por autotransfusión brusca tras involución uterina y descompresión aortocava que elevan súbitamente la precarga sobre una válvula obstructiva."),
                card("¿Cómo se define la miocardiopatía periparto y cuál es su corte característico de fracción de eyección ventricular izquierda?", "Insuficiencia cardíaca idiopática en el último mes del embarazo o primeros 5 meses posparto con FEVI <45 %, descartando otras causas."),
                card("¿Qué parámetro de laboratorio y meta debe monitorizarse si se usa HBPM terapéutica en una gestante con prótesis valvular mecánica?", "Actividad anti-Xa pico (4 horas tras la inyección) con meta habitual entre 0.8 y 1.2 UI/mL, por aclaramiento renal incrementado."),
                card("¿Por qué una creatinina sérica de 1.1 mg/dL ya se considera patológica durante una gestación normal?", "Porque la hiperfiltración glomerular fisiológica reduce la creatinina a 0.4–0.8 mg/dL; >0.9–1.0 mg/dL sugiere disfunción renal."),
                card("¿En qué extremidad ocurre el 80–90 % de las trombosis venosas profundas gestacionales y cuál es su mecanismo anatómico?", "Miembro inferior izquierdo, por compresión de la vena ilíaca común izquierda entre la arteria ilíaca derecha y el útero grávido."),
                card("¿Cómo se clasifica según ESC 2019 una TEP con puntaje sPESI de 0 pero disfunción del ventrículo derecho y troponina elevada?", "Como riesgo intermedio-alto (requiere vigilancia estrecha y trombólisis de rescate si presenta deterioro hemodinámico)."),
                card("¿Qué anticoagulantes están estrictamente contraindicados durante todo el embarazo y la lactancia materna?", "Los anticoagulantes orales directos (DOACs: rivaroxabán, apixabán, edoxabán y dabigatrán), porque cruzan placenta y leche."),
                card("¿Qué anticoagulante se prefiere en embarazo con TFG <30 mL/min o trabajo de parto inminente y cuál es su antídoto?", "Heparina no fraccionada (HNF), por menor dependencia renal, vida media corta y reversibilidad completa con sulfato de protamina."),
                card("¿Cuál es el tiempo mínimo de espera antes de un bloqueo neuroaxial tras HBPM profiláctica frente a terapéutica (ASRA 5.ª ed. 2025)?", "Al menos 12 horas tras dosis profiláctica y al menos 24 horas tras última dosis terapéutica para evitar hematoma espinal."),
                card("¿Qué ventaja ofrece la gammagrafía pulmonar V/Q frente a la angio-TAC en sospecha de TEP con radiografía de tórax normal?", "Menos radiación hacia el tejido mamario materno, manteniendo dosis fetal muy baja y segura en ambos estudios."),
                card("¿Por qué deben evitarse bolos rápidos de oxitocina intravenosa al prevenir HPP en una paciente con estenosis mitral o hipertensión pulmonar?", "Porque el bolo rápido produce vasodilatación sistémica aguda, hipotensión y taquicardia refleja capaces de colapsar el gasto cardíaco."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 26 años con síndrome de Eisenmenger acude a consejería reproductiva deseando embarazarse. ¿Qué clasificación mWHO corresponde y cuál es el asesoramiento ético basado en evidencia?",
                    [
                        ("mWHO I; embarazo de bajo riesgo con seguimiento prenatal habitual en primer nivel", False, "Eisenmenger es una de las cardiopatías más letales del embarazo."),
                        ("mWHO II; riesgo moderado que se resuelve con reposo en el tercer trimestre", False, "Subestima gravemente una mortalidad materna que supera el 30–50 %."),
                        ("mWHO IV; el embarazo conlleva mortalidad materna muy alta y está contraindicado, requiriendo anticoncepción segura", True, "Exacto: tanto ESC 2018 como ACOG PB 212 ubican la hipertensión pulmonar y Eisenmenger en mWHO IV."),
                        ("mWHO III; puede concebir sin contraindicación tomando rivaroxabán profiláctico", False, "Además de clasificarla erróneamente, rivaroxabán está contraindicado en embarazo."),
                    ],
                ),
                preg(
                    2,
                    "Una gestante de 29 semanas con estenosis mitral reumática moderada inicia disnea de pequeños esfuerzos y frecuencia cardíaca de 124 lpm. ¿Qué intervención farmacológica mejora inicialmente el llenado diastólico?",
                    [
                        ("Metoprolol (betabloqueador cardioselectivo) para prolongar el tiempo de diástole, junto con diurético prudente si hay congestión", True, "Correcto: disminuir la frecuencia cardíaca prolonga el llenado ventricular a través de la válvula estenótica y reduce presión auricular izquierda."),
                        ("Hidralazina en bolo IV para provocar vasodilatación y taquicardia refleja", False, "La taquicardia acorta la diástole y precipita edema pulmonar agudo fulminante."),
                        ("Bolo intravenoso de 2,000 mL de cristaloide para aumentar el volumen circulante", False, "La sobrecarga hídrica agrava de inmediato la hipertensión venocapilar pulmonar."),
                        ("Suspender toda medicación y estimular con oxitocina", False, "No resuelve la fisiopatología hemodinámica y añade riesgo de parto pretérmino."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes hallazgos en una mujer de 25 semanas con enfermedad renal crónica estadio 3 implica una prescripción incorrecta y peligrosa?",
                    [
                        ("Ácido acetilsalicílico 150 mg/día por la noche desde semana 12 a 36", False, "Correcto y recomendado por GPC-IMSS-028-22, FIGO e ISSHP."),
                        ("Labetalol 200 mg vía oral cada 12 horas para control tensional", False, "Primera línea segura según ACOG PB 203."),
                        ("Nifedipino de liberación prolongada 30 mg cada 24 horas sin masticar", False, "Alternativa segura y recomendada."),
                        ("Telmisartán 40 mg diarios combinado con ibuprofeno 600 mg cada 8 horas por lumbalgia", True, "Exacto: los ARA-II causan fetopatía renal grave y los AINEs deben evitarse desde la semana 20 (oligohidramnios) y se contraindican tras la 30."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente de 32 semanas consulta por disnea súbita, dolor pleurítico y frecuencia cardíaca de 116 lpm. ¿Por qué no debes solicitar un dímero D aislado para descartar tromboembolia pulmonar?",
                    [
                        ("Porque el dímero D siempre da cero durante el tercer trimestre", False, "Ocurre exactamente lo contrario: se eleva fisiológicamente."),
                        ("Porque el dímero D se eleva fisiológicamente en el embarazo generando muchos falsos positivos y careciendo de utilidad aislada para descartar", True, "Correcto: ante sospecha intermedia o alta de TEP deben emplearse estudios de imagen seguros (ultrasonido venoso, V/Q o angio-TAC)."),
                        ("Porque el dímero D atraviesa la placenta y lesiona el hígado fetal", False, "Es un producto de degradación endógeno materno, no un fármaco."),
                        ("Porque el único estudio válido en embarazo es la angiografía invasiva con catéter", False, "La angio-TAC o la gammagrafía V/Q son los estudios no invasivos de primera línea."),
                    ],
                ),
                preg(
                    5,
                    "Una gestante de 36 semanas se encuentra en tratamiento terapéutico con enoxaparina 80 mg SC cada 12 horas por TVP reciente. Llega en trabajo de parto activo y se aplicó la última dosis hace 10 horas. ¿Qué conducta anestésica es segura?",
                    [
                        ("Colocar analgesia epidural inmediatamente porque ya pasaron más de seis horas", False, "Ventana insegura con altísimo riesgo de hematoma espinal paralizante."),
                        ("Diferir el bloqueo neuroaxial hasta cumplir >=24 horas desde la última dosis terapéutica y ofrecer analgesia sistémica alternativa", True, "Exacto: la guía ASRA 5.ª ed. (2025) exige >=24 horas tras HBPM terapéutica y >=12 horas tras profiláctica."),
                        ("Aplicar rivaroxabán 15 mg para equilibrar la coagulación", False, "Totalmente absurdo y contraindicado en embarazo."),
                        ("Administrar vitamina K intravenosa para revertir la enoxaparina en diez minutos", False, "La vitamina K solo revierte antagonistas de vitamina K como warfarina, no HBPM."),
                    ],
                ),
                preg(
                    6,
                    "Tras confirmar una tromboembolia pulmonar aguda en una mujer de 28 semanas con presión arterial normal, sPESI de 0, dilatación del ventrículo derecho en ecocardiograma y troponina elevada, ¿cómo la clasificas según ESC 2019?",
                    [
                        ("Riesgo bajo apta para alta domiciliaria el mismo día", False, "Desatiende la disfunción ventricular y daño miocárdico documentados."),
                        ("Riesgo alto con indicación inmediata de embolectomía quirúrgica", False, "Riesgo alto exige hipotensión o choque persistente."),
                        ("Riesgo intermedio-alto que requiere ingreso para vigilancia estrecha y trombólisis de rescate si se deteriora", True, "Exacto: según nota de tabla 8 de ESC 2019 (PEITHO), VD dilatado + troponina positiva con sPESI 0 se maneja como intermedio-alto."),
                        ("Embolia fisiológica del embarazo sin necesidad de anticoagulación", False, "Toda TEP confirmada exige anticoagulación inmediata y prolongada."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es el medicamento antitrombótico seguro durante el embarazo en una mujer de 24 semanas con trombosis venosa profunda proximal izquierda recién diagnosticada y función renal normal?",
                    [
                        ("Heparina de bajo peso molecular (p. ej. enoxaparina 1 mg/kg SC c/12 h)", True, "Correcto: no atraviesa placenta, tiene excelente biodisponibilidad y es primera línea en ASH 2018 y ACOG PB 196."),
                        ("Apixabán 5 mg vía oral cada 12 horas", False, "Los DOACs están prohibidos en embarazo y lactancia."),
                        ("Warfarina 5 mg diarios durante todo el primer trimestre sin evaluar otras opciones", False, "Alto riesgo teratogénico en semanas 6–12 fuera de excepciones puntuales de válvulas mecánicas."),
                        ("Ácido acetilsalicílico 150 mg/día como único tratamiento de la TVP aguda", False, "Insuficiente para tratar una trombosis venosa profunda proximal."),
                    ],
                ),
                preg(
                    8,
                    "Durante el alumbramiento de una paciente con miocardiopatía periparto estabilizada (FEVI 38 %), presenta pérdida de 420 mL con taquicardia e hipotensión leve. ¿Cómo aplicas la oxitocina para hemorragia posparto?",
                    [
                        ("Metilergonovina 0.2 mg IV en bolo más 20 UI de oxitocina IV directa en 15 segundos", False, "Combina vasoconstricción coronaria/pulmonar con colapso vasodilatador por bolo rápido."),
                        ("Infusión intravenosa lenta de oxitocina 20–40 UI diluidas en 1,000 mL de cristaloide, vigilando balance hídrico y evitando bolos", True, "Exacto: cumple el umbral OMS/FIGO/ICM 2025 (>=300 mL con inestabilidad) y protege la hemodinamia ventricular."),
                        ("No tratar hasta que la pérdida supere los 1,500 mL totales", False, "Retrasar el paquete HPP ante signos de hipovolemia con >=300 mL dispara la mortalidad."),
                        ("Administrar 3 litros de solución salina rápida antes de evaluar el útero", False, "Sobrecarga catastrófica en una paciente con FEVI de 38 %."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Estenosis mitral, edema unilateral y anticoagulación periparto",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una gestante de 30 semanas con antecedente de estenosis mitral reumática moderada que acude por disnea de moderados esfuerzos y edema doloroso asimétrico de miembro inferior izquierdo. Tiene pulso de 112 lpm y saturación de 94 %. ¿Qué estudio inicial solicitas para la pierna antes de considerar tórax?",
                        "opciones": [
                            {"t": "Solicitar únicamente dímero D y si sale negativo descartar toda tromboembolia", "ok": False, "ir": "n1", "fb": "El dímero D se eleva fisiológicamente en el tercer trimestre y no descarta TVP ni TEP."},
                            {"t": "Iniciar heparina terapéutica empírica ante sospecha clínica alta y realizar ultrasonido compresivo venoso con Doppler (además de valoración cardiopulmonar)", "ok": True, "ir": "n2", "fb": "Conducta impecable: el 80–90 % de las TVP ocurren en la pierna izquierda y el tratamiento empírico evita embolia fatal mientras se confirma."},
                            {"t": "Enviar a casa con reposo, medias cortas e ibuprofeno 600 mg c/8 h", "ok": False, "ir": "n1", "fb": "Riesgo mortal de TEP y además los AINEs se evitan desde semana 20 y se contraindican tras semana 30."},
                        ],
                    },
                    "n2": {
                        "texto": "El ultrasonido confirma trombosis venosa profunda femoral izquierda; además la paciente mantiene creatinina de 0.7 mg/dL y radiografía pulmonar normal sin datos de TEP masivo. ¿Cuál es el anticoagulante de elección en casa hasta la cercanía del parto?",
                        "opciones": [
                            {"t": "Heparina de bajo peso molecular (enoxaparina 1 mg/kg SC c/12 h) con seguimiento cardio-obstétrico y control de frecuencia cardíaca", "ok": True, "ir": "n3", "fb": "Exacto: HBPM no cruza la placenta y es primera línea en gestación con función renal conservada."},
                            {"t": "Rivaroxabán 20 mg VO diario para comodidad sin inyecciones", "ok": False, "ir": "n2", "fb": "Los DOACs están estrictamente contraindicados en embarazo y lactancia."},
                            {"t": "Solo AAS 150 mg/noche porque la heparina produce malformaciones óseas", "ok": False, "ir": "n2", "fb": "El AAS no trata TVP aguda y la HBPM no causa teratogénesis."},
                        ],
                    },
                    "n3": {
                        "texto": "Se planifica parto vaginal a las 38 semanas para evitar cesárea innecesaria en su cardiopatía. ¿Qué protocolo peri-parto garantiza seguridad neuroaxial y prevención de edema pulmonar o HPP?",
                        "opciones": [
                            {"t": "Aplicar enoxaparina terapéutica 6 horas antes de colocar epidural y usar bolo rápido de oxitocina", "ok": False, "ir": "n3", "fb": "Viola la ventana ASRA 2025 (>=24 h terapéutica) y el bolo rápido colapsa la hemodinamia mitral."},
                            {"t": "Permitir Valsalva vigoroso durante tres horas sin analgesia", "ok": False, "ir": "n3", "fb": "Las maniobras prolongadas de Valsalva y el dolor extremo descompensan la estenosis mitral."},
                            {"t": "Suspender HBPM >=24 h antes de epidural (ASRA 2025), acortar expulsivo con parto asistido, infundir oxitocina 20–40 UI/1,000 mL lenta y mantener anticoagulación >=6 sem posparto", "ok": True, "ir": "fin", "fb": "Manejo integral perfecto: protege la médula espinal, evita edema pulmonar posparto y asegura cobertura antitrombótica total."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje de cardiopatía, nefropatía y enfermedad tromboembólica en el embarazo: mWHO, ERC, ESC 2019, HBPM frente a HNF, ventanas ASRA 2025 y alumbramiento cardioprotector.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESC Guidelines for the Management of Cardiovascular Diseases during Pregnancy", "anio": 2018, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Cardiovascular-Diseases-during-Pregnancy"},
                {"nombre": "ACOG Practice Bulletin No. 212 — Pregnancy and Heart Disease", "anio": 2019, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2019/05/pregnancy-and-heart-disease"},
                {"nombre": "ACOG Practice Bulletin No. 196 — Thromboembolism in Pregnancy", "anio": 2018, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2018/07/thromboembolism-in-pregnancy"},
                {"nombre": "ASH 2018 Guidelines — Venous Thromboembolism in the Context of Pregnancy", "anio": 2018, "url": "https://ashpublications.org/bloodadvances/article/2/22/3317/16143/American-Society-of-Hematology-2018-guidelines-for"},
                {"nombre": "KDIGO Clinical Practice Guidelines — CKD & Blood Pressure", "anio": 2024, "url": "https://kdigo.org/guidelines/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b1-infecciones-perinatales-torch",
            "numero": 5,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Infecciones perinatales (TORCH y VIH/VHB/Sífilis)",
            "subtitulo": "Estrategia de triple eliminación vertical (sífilis, VIH y VHB), diagnóstico e intervención en toxoplasmosis, rubéola y citomegalovirus (NAAT), manejo de herpes, varicela y parvovirus B19, vacunación materna y sepsis obstétrica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Rutas de transmisión vertical, esquemas de penicilina en sífilis, carga viral VIH y tenofovir en VHB, avidez IgG y NAAT amniótica en toxoplasmosis y CMV, vacunación materna y paquete de sepsis SMFM 47",
            "preguntaInicial": "Atiendes en control prenatal a una mujer de 22 semanas con VDRL 1:64, prueba treponémica positiva y reporte de alergia grave previa a penicilina; simultáneamente revisas una gestante sin control previo que llega en labor con prueba rápida positiva para VIH y fiebre materna: ¿cómo garantizas la curación fetal de sífilis, qué vía de nacimiento eliges para VIH sin carga viral conocida y cómo reanimas una sepsis obstétrica?",
            "resumen": {
                "intro": "Las infecciones verticales agrupan patógenos prevenibles responsables de secuelas neurológicas, sordera y muerte fetal. La triple eliminación (VIH, hepatitis B y sífilis) se integra con el espectro TORCH (toxoplasmosis, rubéola, citomegalovirus, herpes, varicela y parvovirus B19). Dominar avidez de IgG, pruebas NAAT, esquemas exactos, vacunas permitidas y sepsis obstétrica define el estándar del R2.",
                "secciones": [
                    {
                        "titulo": "Triple eliminación vertical y bases biológicas del espectro TORCH",
                        "rotulos": [
                            "Ventanas de tamizaje universal perinatal",
                            "Tres rutas de transmisión vertical",
                            "Relación edad gestacional frente a daño fetal",
                            "Principios de interpretación serológica",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b1-svg-torch-vertical",
                            "Esquema de prevención vertical para sífilis, VIH, hepatitis B, toxoplasmosis, citomegalovirus, herpes simple, vacunación materna y sepsis obstétrica.",
                        ),
                        "puntos": [
                            "La Organización Mundial de la Salud impulsa la triple eliminación vertical de VIH, sífilis y hepatitis B mediante tamizaje universal en el primer control prenatal, repetición en tercer trimestre en alto riesgo o zonas endémicas y pruebas rápidas en sala de labor para toda mujer sin registro completo. Detectar temprano permite prevenir más del 90 al 98 % de los contagios perinatales.",
                            "Existen tres rutas principales de transmisión vertical: transplacentaria durante la gestación (predominante en sífilis, toxoplasmosis, rubéola, citomegalovirus y parvovirus B19), intraparto por contacto con sangre o secreciones del canal (crucial en VIH, hepatitis B y herpes simple) y posparto mediante lactancia materna (relevante sobre todo en VIH). Cada patógeno exige una estrategia temporal ajustada a su vía dominante.",
                            "En la mayoría de las infecciones transplacentarias rige una relación inversa entre frecuencia de transmisión y gravedad del daño: en el primer trimestre la probabilidad de cruce placentario es menor pero la lesión sobre la organogénesis suele resultar devastadora (microcefalia, sordera, cardiopatía); en el tercer trimestre se infecta más fácilmente pero predominan presentaciones neonatales subclínicas o leves.",
                            "Una determinación aislada de IgM positiva jamás confirma por sí sola infección materna aguda reciente debido a persistencia prolongada y reacciones cruzadas. La confirmación exige documentar seroconversión de IgG en sueros pareados, realizar prueba de avidez de IgG temprana y, cuando procede evaluar afectación fetal, obtener NAAT (reacción en cadena de la polimerasa) en líquido amniótico.",
                        ],
                    },
                    {
                        "titulo": "Sífilis gestacional y prevención obligatoria de sífilis congénita",
                        "rotulos": [
                            "Algoritmo diagnóstico tradicional e inverso",
                            "Penicilina G benzatínica: única terapia eficaz",
                            "Desensibilización en alergia y Jarisch-Herxheimer",
                            "Seguimiento serológico y evaluación fetal",
                        ],
                        "puntos": [
                            "El diagnóstico de sífilis gestacional combina pruebas no treponémicas cuantitativas (VDRL o RPR, esenciales para seguimiento de títulos) con pruebas treponémicas confirmatorias (FTA-ABS, TPPA o inmunoensayo) bajo algoritmo tradicional o inverso. Ante cualquier discordancia debe solicitarse una segunda prueba treponémica de tecnología distinta y estadificar clínicamente a la paciente.",
                            "La penicilina G benzatínica intramuscular es el único antibiótico con eficacia comprobada para curar a la madre y prevenir sífilis congénita (CDC 2021): administra 2.4 millones de UI IM dosis única en sífilis primaria, secundaria o latente temprana, y tres dosis semanales consecutivas en latente tardía o de duración desconocida. Un retraso >9 días (ideal <=7 días) obliga a reiniciar todo el esquema.",
                            "Ni doxiciclina (teratógena), ni azitromicina ni ceftriaxona sustituyen a la penicilina en el embarazo por fallas documentadas para prevenir infección fetal. Toda gestante con alergia verdadera debe hospitalizarse para desensibilización formal seguida de penicilina. Vigila la reacción febril de Jarisch-Herxheimer en las primeras 24 horas (fiebre, contracciones o desaceleraciones fetales) con soporte antipirético y monitoreo sin suspender el tratamiento.",
                            "Para considerarse tratamiento adecuado debe concluirse idealmente al menos 30 días antes del nacimiento e incluir terapia simultánea de la pareja sexual para evitar reinfección. En embarazos mayores a 20 semanas realiza ultrasonido fetal previo buscando hepatomegalia, ascitis, hidrops o anemia fetal; el éxito materno se verifica con caída de cuatro veces en el título no treponémico. Si nace antes de cumplir 30 días o sin respuesta, notifica a neonatología para estudio y tratamiento empírico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 23 semanas con sífilis latente de duración desconocida (VDRL 1:32, TPPA positivo) recibió su primera dosis de penicilina G benzatínica, pero regresa 14 días después por olvido. ¿Cuál es la conducta correcta?",
                            "respuesta": "Reiniciar por completo el esquema de tres dosis semanales de 2.4 millones de UI IM de penicilina G benzatínica, pues en el embarazo un intervalo mayor a 9 días (ideal <=7 días según CDC) invalida la secuencia previa para garantizar curación fetal.",
                        },
                    },
                    {
                        "titulo": "VIH y hepatitis B: supresión viral, vía de nacimiento e inmunoprofilaxis",
                        "rotulos": [
                            "TAR inmediato y corte de cesárea en VIH",
                            "Zidovudina intraparto y lactancia materna",
                            "Tenofovir materno ante carga alta de VHB",
                            "Inmunoprofilaxis neonatal en primeras 12 horas",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Abordaje diagnóstico dirigido de infecciones con foco específico y terapias antimicrobianas seguras que sirven de base para controlar transmisión vertical en VIH y hepatitis B.",
                        ),
                        "puntos": [
                            "Toda mujer embarazada con diagnóstico nuevo o previo de VIH debe iniciar o continuar de inmediato terapia antirretroviral combinada segura (p. ej., inhibidor de integrasa como dolutegravir más dos nucleósidos compatibles) sin aguardar recuento de linfocitos CD4 ni carga viral. El objetivo terapéutico sostenido es suprimir la carga viral materna por debajo de 50 copias/mL durante todo el embarazo.",
                            "La vía de nacimiento en VIH depende de la carga viral cercana a las semanas 34–36: si supera 1,000 copias/mL o resulta desconocida, programa cesárea electiva a las 38+0 semanas antes de labor o rotura de membranas más zidovudina IV intraparto (carga 2 mg/kg en una hora y luego 1 mg/kg/h). Si es indetectable (<50–1,000) con adherencia se ofrece parto vaginal; en México suele sustituirse la lactancia materna.",
                            "En hepatitis B realiza tamizaje universal mediante antígeno de superficie (HBsAg) y, si resulta positivo, cuantifica ADN viral de VHB entre las semanas 26 y 28. Con carga >200,000 UI/mL (frecuentemente acompañada de HBeAg positivo), las guías AASLD y OMS indican iniciar tenofovir disoproxilo fumarato (TDF) 300 mg/día desde semanas 28–32 hasta el parto o puerperio temprano.",
                            "La medida neonatal definitiva contra hepatitis B ocurre en sala de partos: todo recién nacido de madre HBsAg positiva debe recibir inmunoglobulina específica contra hepatitis B (HBIG) más la primera dosis de vacuna anti-VHB en sitios distintos dentro de las primeras 12 horas de vida. Esta estrategia combinada previene el 90–95 % de transmisión crónica, no obliga a cesárea y permite lactancia segura. Completa posteriormente el esquema de vacunación infantil y serología posvacunal del lactante.",
                        ],
                    },
                    {
                        "titulo": "Toxoplasmosis, rubéola y citomegalovirus (CMV) materno-fetales",
                        "rotulos": [
                            "Avidez de IgG y terapia en toxoplasmosis",
                            "Prevención y síndrome de rubéola congénita",
                            "Citomegalovirus: NAAT fetal y valaciclovir",
                            "Higiene preventiva en seronegativas",
                        ],
                        "puntos": [
                            "En toxoplasmosis, una prueba de avidez de IgG alta obtenida antes de la semana 16 excluye infección materna reciente de los últimos tres a cuatro meses. Ante infección aguda sin confirmar daño fetal inicia espiramicina (concentra en placenta para disminuir cruce); si la amniocentesis con NAAT en líquido amniótico (>=18 semanas y >=4 semanas posinfección) es positiva cambia a pirimetamina más sulfadiazina y ácido folínico.",
                            "La rubéola materna en las primeras 12 semanas causa síndrome de rubéola congénita hasta en 85 % de los embriones expuestos, integrando catarata congénita, sordera neurosensorial y cardiopatía (persistencia del conducto arterioso). Como carece de antiviral específico, su prevención radica en la vacuna SRP preconcepcional (virus vivos atenuados, contraindicada durante gestación; evitar embarazo por cuatro semanas tras aplicarla).",
                            "El citomegalovirus es la causa infecciosa más común de sordera neurosensorial congénita no genética y secuelas neurológicas infantiles. El diagnóstico materno requiere seroconversión IgG o IgM con baja avidez, y la confirmación fetal exige NAAT en líquido amniótico >=21 semanas y >=6–8 semanas tras la infección. En primoinfección documentada del primer trimestre, consensos recientes respaldan valorar valaciclovir especializado (8 g/día). Los hallazgos ecográficos típicos incluyen ventriculomegalia, calcificaciones periventriculares e intestino hiperecogénico.",
                            "La educación en higiene cotidiana disminuye hasta en un 50 % la infección primaria por toxoplasmosis y citomegalovirus en mujeres susceptibles: cocinar completamente carnes, lavar frutas y verduras, utilizar guantes en jardinería o al limpiar arena de gato, no compartir cubiertos, bebidas ni saliva con niños pequeños y lavarse las manos tras cambiar pañales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 13 semanas con ecografía normal obtiene toxoplasmosis IgG positiva, IgM positiva y prueba de avidez de IgG muy elevada. ¿Cómo interpretas este resultado y prescribirías pirimetamina?",
                            "respuesta": "Una avidez de IgG alta en el primer trimestre indica infección antigua adquirida al menos 3–4 meses antes (previa a la concepción). No se indica pirimetamina ni espiramicina; se tranquiliza a la paciente y se continúa control prenatal habitual.",
                        },
                    },
                    {
                        "titulo": "Herpes simple, varicela, parvovirus B19 y vacunación materna",
                        "rotulos": [
                            "Supresión antiviral y cesárea en VHS",
                            "Varicela materna y riesgo periparto",
                            "Parvovirus B19 y Doppler PSV-ACM",
                            "Vacunas seguras frente a vivas contraindicadas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Estrategias de inmunización materna (vacunas inactivadas recomendadas y vivas contraindicadas) y prevención perinatal centrada en equidad y acceso oportuno.",
                        ),
                        "puntos": [
                            "El herpes neonatal acarrea altísima letalidad especialmente tras primoinfección materna en tercer trimestre. En gestantes con antecedente de herpes genital inicia supresión desde la semana 36 con aciclovir 400 mg VO c/8 h o valaciclovir 500 mg c/12 h (ACOG PB 220). Indica cesárea obligatoria si existen lesiones activas o síntomas prodrómicos al iniciar labor o rotura de membranas.",
                            "Ante exposición de gestante susceptible a varicela administra inmunoglobulina específica (VZIG) dentro de los primeros 10 días para prevenir neumonía materna grave (que exige aciclovir IV inmediato). El síndrome de varicela congénita aparece sobre todo entre semanas 8 y 20, mientras que la erupción materna cinco días antes hasta dos días después del parto causa varicela neonatal grave.",
                            "El parvovirus B19 inhibe temporalmente la eritropoyesis fetal destruyendo precursores eritroides hepáticos y medulares, generando anemia severa e hidrops no inmune. Ante seroconversión materna realiza seguimiento ecográfico semanal con velocidad pico sistólica de arteria cerebral media (PSV-ACM) durante ocho a doce semanas; cifras >=1.5 MoM sugieren anemia moderada-severa y ameritan valorar cordocentesis con transfusión intrauterina.",
                            "La vacunación materna brinda protección pasiva segura y eficaz: se indican vacunas inactivadas o de subunidades incluyendo influenza inactivada en cualquier trimestre, Tdpa en cada embarazo (semanas 20–36, preferente 27–36 según CENSIA/NOM-036/ACOG), COVID-19 y vacuna materna contra VSR (semanas 32–36 según disponibilidad). Permanecen contraindicadas las vacunas de virus vivos atenuados: SRP, varicela y BCG.",
                        ],
                    },
                    {
                        "titulo": "Sepsis obstétrica, antibióticos seguros y profilaxis intraparto de SGB",
                        "rotulos": [
                            "Bolo inicial SMFM 47 en sepsis obstétrica",
                            "Cautela renal con gentamicina y analgésicos",
                            "Profilaxis intraparto de SGB (ACOG CO 797)",
                            "Prevención de HPP y atención integral",
                        ],
                        "puntos": [
                            "Las infecciones perinatales pueden evolucionar rápidamente a corioamnionitis, endometritis o sepsis obstétrica con choque refractario. Siguiendo SMFM Consult Series 47 (2019), la reanimación hídrica inicial ante hipotensión o lactato elevado emplea bolos prudentes de 1 a 2 L de cristaloide con reevaluación hemodinámica frecuente —no el esquema fijo de 30 mL/kg que precipita edema pulmonar—, hemocultivos y antibiótico amplio espectro en menos de una hora.",
                            "Al prescribir esquemas antimicrobianos con gentamicina (como en corioamnionitis o endometritis), ajusta el intervalo según TFG y niveles séricos y evita su uso con TFG <30 mL/min salvo indicación vital. En analgesia perinatal recuerda evitar AINEs desde la semana 20 (oligohidramnios, FDA 2020) y contraindicarlos tras la semana 30; evita además tramadol en lactancia (FDA 2017; Grupo II en México).",
                            "El tamizaje recto-vaginal universal para estreptococo del grupo B (SGB) se realiza entre las semanas 36+0 y 37+6. De acuerdo con ACOG CO 797 (2020), todo cultivo positivo (o antecedente de sepsis neonatal previa por SGB o bacteriuria por SGB actual) indica profilaxis antibiótica intraparto siempre —penicilina G IV 5 millones de UI inicial y luego 2.5–3 millones cada 4 horas— sin condicionarla a rotura >=18 horas.",
                            "La corioamnionitis y la sepsis puerperal deterioran la contractilidad miometrial aumentando el riesgo de hemorragia posparto (OMS/FIGO/ICM 2025: >=300 mL con inestabilidad hemodinámica o >=500 mL en 24 horas). Tras el alumbramiento administra oxitocina 20–40 UI diluidas en 1,000 mL de cristaloide en infusión IV lenta (nunca en bolo rápido) y coordina vigilancia estrecha neonatal con pediatría.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa a labor una mujer de 39 semanas con cultivo recto-vaginal positivo para SGB y membranas íntegras. Su pareja pregunta si se puede esperar 18 horas antes de poner antibiótico. ¿Qué respondes?",
                            "respuesta": "Se inicia profilaxis antibiótica intraparto de inmediato con penicilina G IV (5 millones UI inicial y 2.5–3 millones c/4 h hasta el parto). Según ACOG CO 797 (2020), el cultivo positivo exige profilaxis siempre, sin esperar rotura de membranas >=18 horas.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Esquemas esenciales de prevención y manejo de infecciones perinatales",
                    "columnas": ["Infección", "Confirmación / corte clave", "Intervención materno-fetal"],
                    "filas": [
                        ["Sífilis gestacional", "VDRL/RPR + TPPA/FTA-ABS", "Penicilina G benzatínica 2.4 M UI IM x1 o x3 (desensibilizar si alergia)"],
                        ["VIH en embarazo", "Carga viral 34–36 sem (>1,000 o desconocida)", "TAR inmediato; cesárea sem 38 + ZDV IV si >1,000/desconocida"],
                        ["Hepatitis B (VHB)", "HBsAg+ y ADN VHB >200,000 UI/mL", "TDF 300 mg/d sem 28–32 + HBIG y vacuna neonatal <12 h"],
                        ["Toxoplasmosis", "Avidez IgG (<16 sem); NAAT líquido >=18 sem", "Espiramicina (materna) o pirimetamina-sulfadiazina (fetal)"],
                        ["Citomegalovirus", "Seroconversión / baja avidez; NAAT >=21 sem", "Higiene; valorar valaciclovir especializado en 1er trim"],
                        ["VHS / SGB / Sepsis", "Lesión activa; SGB 36–37+6; lactato/hipotensión", "Cesárea VHS; penicilina SGB siempre; bolo sepsis 1–2 L"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir azitromicina, doxiciclina o ceftriaxona en lugar de desensibilizar y tratar con penicilina G benzatínica a una gestante con sífilis alérgica.",
                    "Permitir parto vaginal en una mujer con VIH y carga viral >1,000 copias/mL o desconocida sin iniciar zidovudina IV ni programar cesárea.",
                    "Omitir la inmunoglobulina HBIG y primera dosis de vacuna anti-VHB en las primeras 12 horas de vida en un neonato de madre HBsAg positiva.",
                    "Aplicar vacunas de virus vivos atenuados (SRP o varicela) durante el embarazo o esperar 18 horas de rotura de membranas para dar profilaxis SGB.",
                    "Infundir un bolo rígido de 30 mL/kg en sepsis obstétrica desencadenando edema pulmonar en lugar de reanimar con 1–2 L y reevaluación (SMFM 47).",
                ],
                "perlas": [
                    "En sífilis gestacional, retrasar una dosis semanal de penicilina G benzatínica más de 9 días (ideal <=7 días) obliga a reiniciar todo el esquema.",
                    "En VIH con carga viral >1,000 copias/mL o desconocida a las 34–36 semanas: cesárea programada a las 38 semanas más zidovudina IV intraparto.",
                    "En madres HBsAg positivas con ADN VHB >200,000 UI/mL, tenofovir desde semanas 28–32 más HBIG y vacuna neonatal <12 h evita >90–95 % de transmisión.",
                    "La avidez alta de IgG en toxoplasmosis antes de las 16 semanas descarta infección reciente adquirida durante el embarazo actual.",
                    "Ante infección materna por parvovirus B19, vigila semanalmente PSV-ACM durante 8–12 semanas; >=1.5 MoM sugiere anemia fetal severa.",
                    "Un cultivo positivo para SGB siempre indica profilaxis antibiótica intraparto (ACOG CO 797), independientemente del tiempo de rotura de membranas.",
                ],
            },
            "guion": {
                "entrada": "Concluimos Ginecología y Obstetricia R2 Bloque 1 con las infecciones perinatales: la estrategia de triple eliminación para VIH, hepatitis B y sífilis, el espectro TORCH y las decisiones agudas en sepsis obstétrica.",
                "puentes": [
                    "Empecemos con la lógica de la triple eliminación, las tres vías de contagio vertical y cómo la edad gestacional modula la severidad fetal.",
                    "Ahora repasemos sífilis gestacional: por qué la penicilina G benzatínica no tiene sustituto y qué hacer ante alergia o retraso de dosis.",
                    "Pasemos a VIH y hepatitis B: cortes exactos de carga viral para cesárea, tenofovir materno e inmunoprofilaxis neonatal en doce horas.",
                    "Revisemos toxoplasmosis, síndrome de rubéola congénita y citomegalovirus, usando avidez de IgG y NAAT en líquido amniótico.",
                    "A continuación integremos herpes simple, varicela, parvovirus B19 con Doppler cerebral medio y el calendario de vacunación materna segura.",
                    "Cerremos en sala de labor con sepsis obstétrica según SMFM 47, cautela renal con gentamicina y profilaxis intraparto obligatoria de SGB.",
                ],
                "cierre": "Tamiza temprano, repite en alto riesgo, trata con el único fármaco que cura al feto en sífilis, suprime cargas virales antes de nacer y nunca pierdas la ventana de doce horas en hepatitis B.",
            },
            "tarjetas": [
                card("En sífilis gestacional, ¿qué antibiótico es el único eficaz para prevenir sífilis congénita y qué conducta exige una alergia grave documentada?", "Penicilina G benzatínica IM; ante alergia grave es obligatoria la desensibilización hospitalaria para administrar penicilina (ni azitromicina ni doxiciclina sustituyen)."),
                card("¿Qué ocurre en el embarazo si una paciente con sífilis latente tardía retrasa su dosis semanal de penicilina G benzatínica más de 9 días (ideal <=7 días)?", "Se invalida el esquema y debe reiniciarse por completo desde la primera de las tres dosis semanales de 2.4 millones de UI IM."),
                card("En embarazo con VIH, ¿qué valor de carga viral a las 34–36 semanas indica cesárea programada a las 38 semanas y qué fármaco IV se agrega?", "Carga viral >1,000 copias/mL o desconocida; se agrega zidovudina IV intraparto (2 mg/kg en 1 h, luego 1 mg/kg/h hasta pinzar el cordón)."),
                card("En madres HBsAg positivas, ¿sobre qué umbral de ADN viral de hepatitis B se inicia tenofovir y qué recibe el neonato en las primeras 12 horas?", "Con ADN VHB >200,000 UI/mL se inicia TDF 300 mg/día desde sem 28–32; al nacer aplicar HBIG más primera dosis de vacuna anti-VHB <12 horas."),
                card("¿Qué significa una prueba de avidez de IgG alta para toxoplasmosis realizada antes de la semana 16 de gestación?", "Excluye una infección aguda adquirida durante los últimos tres a cuatro meses (antes de la concepción), descartando riesgo reciente."),
                card("En toxoplasmosis aguda materna, ¿cuándo se utiliza espiramicina frente a pirimetamina más sulfadiazina más ácido folínico?", "Espiramicina ante infección materna sin confirmar fetal; pirimetamina-sulfadiazina-ácido folínico tras confirmar infección fetal por NAAT >=18 semanas."),
                card("¿Cuál es la tríada clínica clásica del síndrome de rubéola congénita y qué tipo de vacuna está contraindicada en el embarazo?", "Catarata congénita, sordera neurosensorial y cardiopatía (ductus persistente). La vacuna SRP (virus vivos atenuados) está contraindicada en embarazo."),
                card("¿A partir de qué edad gestacional se realiza la amniocentesis con NAAT para confirmar infección fetal por citomegalovirus (CMV)?", "Desde las 21 semanas de gestación y al menos 6 a 8 semanas después de la infección materna primaria."),
                card("En gestantes con herpes genital recurrente, ¿cuándo se inicia terapia supresora y qué hallazgo obliga a cesárea intraparto?", "Supresión desde semana 36 (aciclovir 400 mg c/8 h o valaciclovir 500 mg c/12 h); cesárea obligatoria ante lesiones activas o síntomas prodrómicos."),
                card("Tras infección materna confirmada por parvovirus B19, ¿qué parámetro Doppler se mide semanalmente por 8–12 semanas y qué umbral sugiere anemia fetal?", "Velocidad pico sistólica de la arteria cerebral media (PSV-ACM); >=1.5 MoM sugiere anemia fetal moderada-severa."),
                card("Según SMFM Consult Series 47 (2019), ¿qué volumen inicial de cristaloide se recomienda en sepsis obstétrica con hipotensión o lactato elevado?", "Bolo inicial prudente de 1 a 2 litros con reevaluación hemodinámica frecuente, no 30 mL/kg fijo."),
                card("Según ACOG Committee Opinion 797 (2020), ¿en qué situación un cultivo positivo de SGB exige profilaxis antibiótica intraparto?", "Siempre, de forma rutinaria durante la labor activa (penicilina G IV 5 M UI luego 2.5–3 M c/4 h), sin esperar >=18 horas de rotura de membranas."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 22 semanas presenta VDRL 1:64, FTA-ABS positivo y antecedente documentado de anafilaxia a la penicilina. ¿Qué esquema terapéutico previene eficazmente la sífilis congénita?",
                    [
                        ("Doxiciclina 100 mg vía oral cada 12 horas por 28 días", False, "La doxiciclina está contraindicada en embarazo por teratogénesis y efectos óseos/dentales fetales."),
                        ("Azitromicina 2 g vía oral dosis única para evitar alergia", False, "Tasa inaceptable de resistencia y fallas en prevenir sífilis congénita."),
                        ("Desensibilización hospitalaria formal a penicilina seguida de penicilina G benzatínica 2.4 millones de UI IM", True, "Exacto: CDC 2021 establece que la penicilina G benzatínica es el único tratamiento validado para prevenir sífilis congénita."),
                        ("Ceftriaxona 1 g IM diario por tres días sin necesidad de penicilina", False, "Los datos de ceftriaxona son insuficientes para reemplazar a la penicilina en el embarazo."),
                    ],
                ),
                preg(
                    2,
                    "Acude a urgencias en fase latente de trabajo de parto una mujer de 38 semanas sin control prenatal cuya prueba rápida para VIH resulta positiva. No se conoce su carga viral. ¿Qué plan intraparto reduce mejor la transmisión vertical?",
                    [
                        ("Permitir parto vaginal espontáneo rápido realizando amniotomía precoz", False, "Sin carga viral conocida ni TAR previo, la vía vaginal y la amniotomía disparan el contagio intraparto."),
                        ("Programar/ejecutar cesárea antes de fase activa avanzada más infusión de zidovudina IV (2 mg/kg carga y 1 mg/kg/h) e inicio de profilaxis neonatal", True, "Correcto: ante carga viral >1,000 copias/mL o desconocida se indica cesárea + zidovudina IV."),
                        ("Esperar tres semanas en hospitalización hasta obtener el resultado de carga viral", False, "Imposible esperar estando ya en trabajo de parto a las 38 semanas."),
                        ("Indicar lactancia materna exclusiva inmediata aunque no tenga TAR ni fórmula segura disponible", False, "En entornos con acceso a sucedáneos seguros como México se evita lactancia para eliminar transmisión posparto."),
                    ],
                ),
                preg(
                    3,
                    "Una gestante de 28 semanas es portadora crónica de hepatitis B (HBsAg positivo, ADN viral de 1,400,000 UI/mL). ¿Qué dos intervenciones combinadas reducen la transmisión vertical por encima del 90–95 %?",
                    [
                        ("Iniciar tenofovir disoproxilo fumarato 300 mg/día ahora + aplicar HBIG y vacuna anti-VHB al recién nacido dentro de las primeras 12 horas", True, "Exacto: la carga >200,000 UI/mL indica TDF materno desde sem 28–32 y profilaxis combinada inmediata al nacimiento."),
                        ("Realizar cesárea obligatoria sin antivirales y diferir la vacuna del bebé hasta los dos meses", False, "La cesárea no reemplaza la profilaxis y diferir la vacuna provoca infección crónica en el neonato."),
                        ("Administrar interferón pegilado durante el tercer trimestre y prohibir la lactancia materna", False, "El interferón no se usa en embarazo y la lactancia es segura tras HBIG + vacuna."),
                        ("Tratar con espiramicina oral hasta la semana 36", False, "La espiramicina se usa en toxoplasmosis materna, no tiene acción contra VHB."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente de 20 semanas diagnosticada con toxoplasmosis aguda materna tiene amniocentesis que confirma infección fetal por NAAT positiva en líquido amniótico. ¿Qué régimen terapéutico debe indicarse?",
                    [
                        ("Mantener únicamente espiramicina porque elimina completamente el parásito en el cerebro fetal", False, "La espiramicina se concentra en placenta para prevenir cruce, pero cruza mal hacia el feto ya infectado."),
                        ("Cambiar a pirimetamina más sulfadiazina más ácido folínico con vigilancia hematológica", True, "Exacto: es el esquema terapéutico dirigido para tratar infección fetal confirmada después del primer trimestre."),
                        ("Administrar vacuna viva contra toxoplasmosis durante el segundo trimestre", False, "No existe vacuna humana comercial contra toxoplasmosis."),
                        ("Indicar metotrexato semanal para reducir la respuesta inflamatoria placentaria", False, "Altamente teratogénico y sin efecto antiparasitario útil."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál infección perinatal viral se asocia clásicamente a sordera neurosensorial congénita como principal causa infecciosa no genética y requiere NAAT en líquido amniótico >=21 semanas para confirmar infección fetal?",
                    [
                        ("Parvovirus B19", False, "Parvovirus provoca principalmente anemia fetal e hidrops no inmune."),
                        ("Estreptococo del grupo B", False, "Es una bacteria que causa sepsis neonatal temprana, no sordera congénita viral."),
                        ("Citomegalovirus (CMV)", True, "Correcto: el CMV congénito es la principal causa infecciosa de hipoacusia neurosensorial y se confirma prenatalmente >=21 semanas y >=6–8 sem posinfección."),
                        ("Hepatitis B", False, "Causa hepatitis crónica/cirrosis futura, no hipoacusia congénita típica."),
                    ],
                ),
                preg(
                    6,
                    "Una gestante de 38+2 semanas con antecedente de herpes genital recurrente acude en trabajo de parto inicial refiriendo ardor vulvar prodrómico intenso y muestra una pequeña vesícula dolorosa en labio mayor izquierdo. ¿Cuál es la conducta correcta?",
                    [
                        ("Indicar cesárea urgente para evitar transmisión intraparto de herpes neonatal", True, "Exacto: cualquier lesión genital activa o pródromo al inicio del parto exige cesárea (ACOG PB 220)."),
                        ("Permitir parto vaginal tras aplicar aciclovir en crema local", False, "No protege al neonato del contacto con secreciones virales."),
                        ("Romper membranas para acelerar el parto y minimizar la exposición", False, "La amniotomía incrementa aún más el riesgo de infección ascendente."),
                        ("Administrar penicilina G benzatínica y continuar labor vaginal", False, "La penicilina no actúa contra el virus del herpes simple."),
                    ],
                ),
                preg(
                    7,
                    "Una mujer de 28 semanas que estuvo expuesta a un niño con eritema infeccioso confirma seroconversión reciente por parvovirus B19. ¿Qué estudio seriado detecta la principal complicación fetal?",
                    [
                        ("Determinación semanal de glucosa en ayuno materna", False, "No guarda relación con la fisiopatología eritroide del parvovirus B19."),
                        ("Ecocardiograma fetal aislado a la semana 36 para buscar bloqueo cardíaco", False, "El bloqueo AV se relaciona con anti-Ro/SSA en lupus, no con parvovirus."),
                        ("Radiografía abdominal materna mensual para vigilar calcificaciones", False, "Inútil y con exposición innecesaria a radiación."),
                        ("Medición semanal Doppler de la velocidad pico sistólica de la arteria cerebral media (PSV-ACM) por 8–12 semanas", True, "Correcto: PSV-ACM >=1.5 MoM detecta anemia fetal moderada-severa para evaluar cordocentesis y transfusión intrauterina."),
                    ],
                ),
                preg(
                    8,
                    "Ingresa una puérpera séptica febril de 60 kg con tensión arterial de 84/50 mmHg, lactato de 3.8 mmol/L y creatinina de 2.2 mg/dL (TFG de 26 mL/min). ¿Qué par de decisiones coincide con SMFM Consult Series 47 y las alertas renales vigentes?",
                    [
                        ("Infundir 3,000 mL de cristaloide rápido y prescribir gentamicina plena diaria más ketorolaco", False, "Sobrecarga pulmonar, nefrotoxicidad grave por aminoglucósido y mayor daño renal por AINE."),
                        ("Administrar bolo inicial prudente de 1–2 L de cristaloide con reevaluación hemodinámica, antibiótico amplio espectro <1 h evitando gentamicina si TFG <30 salvo indicación vital", True, "Exacto: reanimación segura guiada por respuesta (SMFM 47) y respeto al límite renal de aminoglucósidos."),
                        ("Esperar resultados finales de hemocultivos (48 h) antes de iniciar cualquier antibiótico", False, "Cada hora de retraso antibiótico en choque séptico dispara la mortalidad materna."),
                        ("Administrar solo paracetamol oral y vigilar tensión arterial al día siguiente", False, "Manejo omiso potencialmente mortal ante choque séptico obstétrico."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Triple eliminación y urgencia infecciosa en sala de labor",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 26 semanas con VDRL 1:64 y TPPA positivo que refiere antecedente de anafilaxia con urticaria y edema de glotis tras recibir penicilina años atrás. Además su prueba de HBsAg resulta positiva. ¿Cuál es la conducta inmediata para tratar la sífilis gestacional?",
                        "opciones": [
                            {"t": "Prescribir azitromicina 2 g VO dosis única para evitar la alergia", "ok": False, "ir": "n1", "fb": "La azitromicina no previene con seguridad la sífilis congénita y tiene alta tasa de fracaso."},
                            {"t": "Hospitalizar para desensibilización formal y administrar penicilina G benzatínica 2.4 millones de UI IM según estadio (esquema completo sin retrasos >9 días)", "ok": True, "ir": "n2", "fb": "Decisión exacta (CDC 2021): es el único esquema capaz de curar al feto y erradicar la sífilis congénita."},
                            {"t": "Indicar doxiciclina 100 mg c/12 h por 14 días", "ok": False, "ir": "n1", "fb": "Contraindicada en embarazo por efectos óseos y dentales fetales."},
                        ],
                    },
                    "n2": {
                        "texto": "Al revisar el perfil de hepatitis B de la misma paciente obtienes un ADN viral de VHB de 850,000 UI/mL a las 28 semanas (sin cirrosis). ¿Qué medidas verticales completas previenen la infección crónica del recién nacido?",
                        "opciones": [
                            {"t": "Iniciar tenofovir disoproxilo fumarato (TDF) 300 mg/día desde ahora y aplicar al recién nacido HBIG + vacuna anti-VHB dentro de las primeras 12 horas", "ok": True, "ir": "n3", "fb": "Excelente manejo: reduce drásticamente el riesgo de transmisión cuando la carga supera 200,000 UI/mL."},
                            {"t": "Programar cesárea a las 35 semanas sin dar antivirales ni inmunoglobulina neonatal", "ok": False, "ir": "n2", "fb": "La cesárea no sustituye al tenofovir ni a la inmunoprofilaxis neonatal de 12 horas."},
                            {"t": "Prohibir cualquier vacuna al neonato hasta cumplir un año de edad", "ok": False, "ir": "n2", "fb": "Retrasar la vacuna permite cronicidad del VHB en hasta el 90 % de neonatos infectados."},
                        ],
                    },
                    "n3": {
                        "texto": "A las 38 semanas llega en trabajo de parto inicial. Su cultivo recto-vaginal de semana 36 resultó positivo para SGB, sus membranas están íntegras y se encuentra afebril. ¿Qué profilaxis aplicas ahora?",
                        "opciones": [
                            {"t": "Esperar hasta completar 18 horas de rotura de membranas antes de administrar antibiótico", "ok": False, "ir": "n3", "fb": "ACOG CO 797 (2020) elimina esa condición ante un cultivo SGB positivo."},
                            {"t": "Administrar gentamicina en dosis alta aislada aunque tenga TFG <30 mL/min", "ok": False, "ir": "n3", "fb": "Gentamicina no es profilaxis de SGB y debe evitarse con TFG <30 mL/min salvo indicación vital."},
                            {"t": "Iniciar de inmediato penicilina G IV (5 millones UI inicial y 2.5–3 millones c/4 h hasta el parto) sin esperar rotura >=18 h, aplicando HBIG + vacuna VHB al nacer", "ok": True, "ir": "fin", "fb": "Cierre perfecto: garantizaste triple prevención neonatal para sífilis, hepatitis B y sepsis temprana por SGB."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje de infecciones perinatales (TORCH y VIH/VHB/Sífilis): desensibilización en sífilis, corte viral en VIH/VHB, avidez y NAAT en toxoplasmosis y CMV, vacunas seguras, SMFM 47 y SGB según ACOG CO 797.",
                    },
                },
            },
            "guias": [
                {"nombre": "CDC STI Treatment Guidelines — Syphilis During Pregnancy", "anio": 2021, "url": "https://www.cdc.gov/std/treatment-guidelines/syphilis-in-pregnancy.htm"},
                {"nombre": "HHS Clinical Guidelines — Recommendations for the Use of Antiretroviral Drugs During Pregnancy", "anio": 2024, "url": "https://clinicalinfo.hiv.gov/en/guidelines/perinatal/whats-new"},
                {"nombre": "WHO — Triple Elimination Initiative (HIV, Syphilis and Hepatitis B)", "anio": 2024, "url": "https://www.who.int/teams/global-hiv-hepatitis-and-stis-programmes/hiv/prevention/mother-to-child-transmission-of-hiv"},
                {"nombre": "ACOG Practice Bulletin No. 151 — Cytomegalovirus, Parvovirus B19, Varicella Zoster, and Toxoplasmosis", "anio": 2015, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2015/06/cytomegalovirus-parvovirus-b19-varicella-zoster-and-toxoplasmosis-in-pregnancy"},
                {"nombre": "ACOG Practice Bulletin No. 220 — Management of Genital Herpes in Pregnancy", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2020/05/management-of-herpes-in-pregnancy"},
                {"nombre": "AASLD Practice Guidance — Prevention, Diagnosis, and Treatment of Chronic Hepatitis B", "anio": 2018, "url": "https://www.aasld.org/practice-guidelines/chronic-hepatitis-b"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(1, build_lessons(), anio="R2")
