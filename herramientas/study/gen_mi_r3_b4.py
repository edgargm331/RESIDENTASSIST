"""Generador de Medicina Interna R3 Bloque 4: Medicina Consultiva, Obstetricia Médica y Perioperatorio Avanzado.
Produce apps/study/galeria/mi-r3-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r3-b4-svg-obstetricia",
        "Medicina obstétrica: patología médica del embarazo",
        "Preeclampsia/HELLP · Diabetes gestacional · Tiroides · TEV/YEARS · Cardiopatía mWHO y MCPP",
        [
            ("Preeclampsia/HELLP", "Urgencia PA >=160/110 y sulfato de magnesio", "Trata PA grave en 30-60 min con labetalol IV, hidralazina IV o nifedipino VO. MgSO4 4-6 g IV + 1-2 g/h; antídoto gluconato de calcio 10 %."),
            ("Diabetes/Tiroides", "Metas estrictas e inicio seguro de antitiroideos", "DMG: ayuno <95, 1 h <140, 2 h <120 mg/dL; insulina 1a línea. Hipotiroidismo: subir LT4 25-30 %. Graves: PTU en 1T y cambio a metimazol en 2T-3T."),
            ("TEV Obstétrica", "Algoritmo YEARS, HBPM de elección y manejo periparto", "TVP iliofemoral izquierda predomina. Rx normal -> V/Q; anormal -> angio-TC. HBPM no cruza placenta; suspender 24 h (terapéutica) antes de neuroaxial."),
            ("Cardio-Obstetricia", "Clasificación mWHO IV y miocardiopatía periparto", "mWHO IV contraindica embarazo (HAP grave, FEVI <30 %, EM/EA grave). MCPP: FEVI <45 % al final del embarazo o <=5 m posparto; hidralazina + nitratos."),
        ],
        nota="La estabilización materna es la mejor protección fetal: nunca retrases estudios diagnósticos vitales ni terapia de emergencia por temor infundado a la gestación.",
    )
    write_clinical_svg(
        "mi-r3-b4-svg-interconsulta-compleja",
        "Interconsulta médica en el paciente quirúrgico complejo",
        "Cirrosis VOCAL-Penn · ERC/Diálisis · Stents/Anticoagulantes · Hipertensión pulmonar · CIED",
        [
            ("Cirrosis Mayor", "VOCAL-Penn, coagulopatía rebalanceada y ascitis", "Mortalidad prohibitiva en Child C o MELD >15-20. NO transfundir PFC para corregir INR aislado: eleva presión portal y TACO. Meta plaquetas >50,000."),
            ("ERC y Diálisis", "Sesión previa, potasio y protección de FAV", "HD 12-24 h antes sin ultrafiltración agresiva; drenar DP previo a cirugía. Evitar morfina/AINEs (usar fentanilo); desmopresina en sangrado urémico."),
            ("Stents y ACODs", "AHA/ACC 2024, DAPT y protocolo PAUSE sin puenteo", "Diferir electiva >=6 m tras DES (mínimo 3 m tiempo-sensible). ACODs sin puenteo; warfarina puenteo SOLO en válvula mitral, TEV <3 m o alto riesgo."),
            ("HAP y CIED", "Protección del ventrículo derecho y control de EMI", "NUNCA suspender prostaciclinas/PDE-5; sostener PAM > PAP con vasopresina/NE. CIED: VOO/DOO en marcapasos dependiente; desactivar choques en DAI."),
        ],
        nota="La medicina consultiva de excelencia sustituye los permisos genéricos por recomendaciones dosificadas, planes de contingencia y comunicación directa con quirófano.",
    )
    write_clinical_svg(
        "mi-r3-b4-svg-complicaciones-postop",
        "Complicaciones médicas posoperatorias de alto impacto",
        "MINS (VISION/MANAGE) · Falla respiratoria · Delirium HELP · LRA KDIGO · Íleo/Ogilvie · FAPO",
        [
            ("MINS e IAM-PO", "Troponina hs día 1-2 (>80 % silentes) y prevención", "Vigilancia en >=65 años o enfermedad CV. Corregir anemia/hipotensión/taquicardia; iniciar AAS + estatina y considerar dabigatrán 110 mg c/12 h (MANAGE)."),
            ("Pulmón y Delirium", "POCUS, soporte no invasivo y paquete HELP", "VMNI/CNAF reducen reintubación. Delirium hipoactivo es el más común y letal: tamizaje CAM diario, retiro de sondas y evitar BZD/anticolinérgicos."),
            ("LRA Posoperatoria", "Criterios KDIGO, globo vesical y nefroprotección", "Evitar PAM <65 mmHg y nefrotóxicos (AINEs, IECA/ARA-II, vancomicina+pip-tazo). Furosemida NO cura LRA; usar cristaloides balanceados guiados."),
            ("Íleo, Ogilvie y FAPO", "Neostigmina en ciego >=12 cm y control de FAPO", "Íleo: corregir K+/Mg2+, ahorrar opioides y descartar obstrucción con TC. Ogilvie refractario: neostigmina 2 mg IV lenta con ECG. FAPO: K+>4, Mg>2, BB."),
        ],
        nota="El deterioro posoperatorio rara vez es aislado: busca simultáneamente isquemia silente, hipoperfusión oculta, sepsis quirúrgica y eventos tromboembólicos.",
    )
    write_clinical_svg(
        "mi-r3-b4-svg-toxicologia",
        "Toxicología clínica para el internista hospitalario",
        "Toxíndromes · Paracetamol/NAC · Salicilatos/ATC · Betabloqueadores/BCC · Alcoholes tóxicos",
        [
            ("Toxíndromes", "Diferenciación autonómica y antídotos dirigidos", "Anticolinérgico (seco, íleo) vs simpaticomimético (diaforético). Colinérgico: atropina hasta secar broncorrea + 2-PAM. Serotoninérgico: clonus (Hunter)."),
            ("Paracetamol", "Nomograma Rumack-Matthew (4-24 h) y NAC temprana", "Línea de tratamiento 150 mcg/mL a las 4 h en ingesta aguda única. NAC ideal <8 h; criterios King's College (pH <7.30 o INR >6.5+Cr >3.4+EH III-IV)."),
            ("Salicilatos y ATC", "Alcalinización, riesgo de intubación y QRS >100 ms", "Salicilatos: alcalosis resp + acidosis AG; bicarbonato IV (pH urinario 7.5-8) y evitar intubación. ATC: bicarbonato si QRS >100 ms o R en aVR >3 mm."),
            ("BB, BCC y Alcoholes", "HIET, glucagón, azul de metileno y fomepizol", "BCC cursa con hiperglucemia vs BB hipoglucemia; pilar: insulina altas dosis euglucémica (HIET) + calcio/vasopresores. Metanol/etilenglicol: fomepizol + HD."),
        ],
        nota="En toxicología trata al paciente y al toxíndrome antes de esperar niveles: protege vía aérea, monitoriza ECG seriado y solicita siempre paracetamol y salicilatos.",
    )
    write_clinical_svg(
        "mi-r3-b4-svg-dermatologia-mi",
        "Dermatología en Medicina Interna: SCARs y enfermedades sistémicas",
        "SJS/NET (SCORTEN) · DRESS (RegiSCAR) · AGEP · Signos sistémicos · Vasculitis y doble biopsia",
        [
            ("SJS y NET", "Desprendimiento epidérmico, Nikolsky y SCORTEN", "SJS <10 %, superposición 10-30 %, NET >30 % SC + >=2 mucosas. SCORTEN día 1 y 3 guía traslado a quemados/UCI; suspender fármaco + oftalmología diaria."),
            ("DRESS y AGEP", "Latencia 2-8 sem vs 1-4 d y daño visceral", "DRESS: edema facial, eosinofilia, hepatitis/miocarditis (HHV-6); esteroide con descenso lento 6-12 sem. AGEP: pústulas estériles en pliegues y neutrofilia."),
            ("Claves Sistémicas", "Pioderma gangrenoso, dermatomiositis y lupus", "Pioderma gangrenoso (patergia): NO desbridar. Dermatomiositis: pápulas de Gottron y heliotropo (tamizar cáncer si anti-TIF1-gamma). Calcifilaxis: tiosulfato."),
            ("Vasculitis Cutánea", "Púrpura palpable, doble biopsia y tamizaje renal", "Biopsia H&E en lesión 24-48 h + IFD <24 h en medio de Michel (IgA vs pauciinmune ANCA vs crioglobulinas). SIEMPRE solicitar EGO, creatinina y complemento."),
        ],
        nota="La piel es una ventana diagnóstica de acceso inmediato: ante dolor cutáneo, compromiso mucoso o púrpura retiforme, actúa de inmediato como urgencia sistémica.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Medicina obstétrica (patología médica del embarazo)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b4-medicina-obstetrica",
            "numero": 1,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Medicina obstétrica (patología médica del embarazo)",
            "subtitulo": "Trastornos hipertensivos (preeclampsia/HELLP), diabetes gestacional, enfermedad tiroidea, tromboembolia y cardiopatía en el embarazo",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Preeclampsia con severidad y HELLP, diabetes y tiroides gestacional, algoritmo YEARS en TEV y cardiopatía materna mWHO/MCPP",
            "preguntaInicial": "Una primigesta de 34 semanas acude con PA 168/112 mmHg, cefalea frontal intensa, plaquetas de 78,000/µL, AST 240 U/L y disnea súbita con desaturación: ¿cómo priorizas la estabilización hipertensiva, el sulfato de magnesio, el descarte de tromboembolia o miocardiopatía periparto y el momento óptimo de resolución obstétrica?",
            "resumen": {
                "intro": "La medicina obstétrica exige reconocer que la gestación transforma la hemodinámica, la hemostasia, el metabolismo y los rangos de laboratorio, haciendo inaplicables las referencias del adulto no gestante. Subtratar una emergencia materna por temor injustificado al feto causa mortalidad evitable. Esta lección integra fisiología gestacional con el manejo basado en evidencia de preeclampsia grave y síndrome HELLP, diabetes gestacional, patología tiroidea, tromboembolia venosa y cardiopatías maternas de alto riesgo.",
                "secciones": [
                    {
                        "titulo": "1. Fisiología adaptativa del embarazo y principios de farmacoterapia obstétrica",
                        "rotulos": [
                            "Cambios cardiovasculares y compresión aortocava",
                            "Adaptación respiratoria, renal y hemostática",
                            "Seguridad farmacológica y teratógenos mayores",
                            "Principio de estabilización materna e imagen segura",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-obstetricia",
                            "Mapa integrador de patología médica del embarazo: preeclampsia/HELLP, metabolismo, tiroides, tromboembolia y cardio-obstetricia.",
                        ),
                        "puntos": [
                            "El volumen plasmático aumenta 40–50 % y el gasto cardiaco 30–50 % con caída de las resistencias vasculares sistémicas por vasodilatación mediada por progesterona y óxido nítrico. La masa eritrocitaria crece en menor proporción, generando anemia dilucional fisiológica (Hb >=11 g/dL en 1T y 3T, >=10.5 g/dL en 2T). A partir de las 20 semanas el útero grávido comprime la vena cava inferior en decúbito supino, por lo que toda exploración, traslado o reanimación cardiopulmonar exige desplazamiento uterino lateral izquierdo.",
                            "La progesterona estimula el centro respiratorio elevando el volumen corriente y generando alcalosis respiratoria crónica compensada con PaCO2 basal de 28–32 mmHg y bicarbonato de 18–22 mEq/L; una PaCO2 de 40 mmHg en una gestante disneica ya señala fatiga ventilatoria inminente. Simultáneamente, la tasa de filtración glomerular sube 40–50 % reduciendo la creatinina normal a 0.4–0.8 mg/dL, mientras aumentan fibrinógeno y factores VII, VIII y X con caída de proteína S, configurando un estado protrombótico.",
                            "La regla narrativa PLLR reemplazó las categorías alfabéticas de la FDA para sopesar el riesgo farmacológico frente al daño materno no tratado. Deben suspenderse o sustituirse teratógenos y fetotóxicos mayores: IECA, ARA-II y ARNI (disgenesia renal/oligohidramnios), warfarina entre semanas 6–12 (embriopatía cumarínica), metotrexato, micofenolato, ciclofosfamida, valproato, isotretinoína y estatinas salvo riesgo cardiovascular extremo individualizado.",
                            "La estabilización materna es la mejor protección fetal: nunca retrases fármacos vitales, vasopresores, antibióticos ni estudios urgentes por temor infundado. Una radiografía de tórax (<0.01 mGy) o angio-TC pulmonar (<1 mGy) exponen al feto muy por debajo del umbral determinístico de 50 mGy; el gadolinio sí debe evitarse salvo necesidad absoluta por paso placentario y acumulación amniótica.",
                        ],
                    },
                    {
                        "titulo": "2. Trastornos hipertensivos del embarazo: preeclampsia grave y síndrome HELLP",
                        "rotulos": [
                            "Clasificación ACOG y criterios de severidad",
                            "Síndrome HELLP y diagnóstico diferencial TMA",
                            "Control agudo y mantenimiento antihipertensivo",
                            "Sulfato de magnesio, resolución y prevención",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Algoritmo clínico visual de preeclampsia con datos de severidad, síndrome HELLP, manejo hipertensivo urgente y neuroprotección con magnesio.",
                        ),
                        "puntos": [
                            "ACOG clasifica estos trastornos en hipertensión crónica (<20 SDG), gestacional (>=20 SDG sin daño orgánico), preeclampsia con o sin severidad, eclampsia y preeclampsia sobreagregada. La preeclampsia exige PA >=140/90 mmHg (dos tomas >=4 h) tras semana 20 con proteinuria (>=300 mg/24 h o índice P/C >=0.3) o, sin proteinuria, criterios de severidad: PA >=160/110, plaquetas <100,000/µL, creatinina >1.1 mg/dL, AST/ALT >=2× LSN, edema pulmonar o síntomas cerebrales/visuales.",
                            "El síndrome HELLP es una microangiopatía grave definida por hemólisis (esquistocitos, LDH >=600 U/L o bilirrubina indirecta alta), transaminasas >=2× LSN y plaquetas <100,000/µL, con riesgo de hematoma subcapsular hepático, CID y desprendimiento placentario. Debe diferenciarse del hígado graso agudo del embarazo (hipoglucemia profunda, hiperamonemia, coagulopatía desproporcionada, criterios de Swansea) y de PTT/SHU atípico midiendo ADAMTS13 si empeora tras el parto.",
                            "Una PA sostenida >=160/110 mmHg es una emergencia hipertensiva obstétrica que debe tratarse en 30–60 minutos con meta de 140–150/90–100 mmHg para prevenir hemorragia cerebral sin hipoperfundir la placenta; los agentes de primera línea son labetalol IV (20–40–80 mg c/10 min), hidralazina IV (5–10 mg c/20 min) o nifedipino VO de liberación inmediata (10–20 mg). Para mantenimiento se usan labetalol, nifedipino XR o metildopa; el ensayo CHAP (2022) probó que tratar hipertensión crónica con meta <140/90 mmHg reduce preeclampsia grave sin restringir el crecimiento fetal.",
                            "El sulfato de magnesio previene y trata eclampsia en toda preeclampsia severa (carga 4–6 g IV en 15–20 min + 1–2 g/h hasta 24 h posparto), vigilando reflejos, FR (>=12 rpm) y diuresis (>=30 mL/h); ante toxicidad se suspende y se da gluconato de calcio 10 % 1 g IV. La resolución es el único manejo definitivo (>=37 SDG sin severidad; >=34 SDG con severidad o inmediata si inestable); en alto riesgo se indica aspirina 81–150 mg/d desde semanas 12–16.",
                        ],
                        "ejercicio": {
                            "pregunta": "Gestante de 33 SDG con preeclampsia severa en infusión de MgSO4 desarrolla creatinina 1.9 mg/dL, oliguria 15 mL/h, arreflexia patelar y FR 9 rpm. ¿Conducta inmediata?",
                            "respuesta": "Suspender de inmediato MgSO4 por toxicidad secundaria a LRA, administrar gluconato de calcio 10 % 1 g (10 mL) IV lento en 3–5 min, dar soporte ventilatorio y medir magnesemia.",
                        },
                    },
                    {
                        "titulo": "3. Diabetes gestacional y manejo de la diabetes pregestacional",
                        "rotulos": [
                            "Resistencia insulínica y tamizaje 24–28 semanas",
                            "Metas glucémicas estrictas y monitoreo",
                            "Insulina de primera línea frente a orales",
                            "CAD euglucémica obstétrica y reclasificación posparto",
                        ],
                        "puntos": [
                            "Desde el segundo trimestre, lactógeno placentario, hormona de crecimiento placentaria, cortisol y TNF-α inducen resistencia insulínica; la DMG surge cuando la reserva beta es insuficiente. El tamizaje universal a las 24–28 SDG usa estrategia de un paso IADPSG (CTOG 75 g: ayuno >=92, 1 h >=180 o 2 h >=153 mg/dL; basta un valor) o dos pasos Carpenter-Coustan (50 g -> 100 g), tamizando en la primera visita si existen factores de riesgo de DM pregestacional.",
                            "El control estricto reduce macrosomía, distocia de hombros, preeclampsia e hipoglucemia neonatal. Las metas ADA en DMG y diabetes pregestacional son ayuno <95 mg/dL, 1 h posprandial <140 mg/dL o 2 h <120 mg/dL, con HbA1c <6.0 % en pregestacional sin hipoglucemia grave (<7.0 % si alto riesgo). En DM1, el monitoreo continuo (MCG) buscando tiempo en rango 63–140 mg/dL >70 % mejora significativamente los resultados neonatales.",
                            "Nutrición y ejercicio controlan 70–85 % de las DMG; si en 1–2 semanas fallan las metas, la insulina es primera línea por no cruzar la placenta (NPH, detemir o glargina basales; lispro o aspart prandiales). Metformina y glibenclamida cruzan la placenta: metformina se considera en casos seleccionados advirtiendo falla secundaria y fetos pequeños en hipertensas; glibenclamida se evita por mayor macrosomía e hipoglucemia neonatal.",
                            "La CAD en el embarazo conlleva 10–35 % de mortalidad fetal y suele ser euglucémica (<200–250 mg/dL) por consumo placentario-fetal, menor reserva de bicarbonato y lipólisis acelerada; se trata con cristaloides, insulina IV con dextrosa temprana, potasio y monitoreo fetal. Tras el parto la insulina cae ~50 % al salir la placenta, y toda DMG exige CTOG 75 g a las 4–12 semanas posparto y tamizaje cada 1–3 años.",
                        ],
                    },
                    {
                        "titulo": "4. Enfermedad tiroidea gestacional y tiroiditis posparto",
                        "rotulos": [
                            "Fisiología tiroidea y papel de la beta-hCG",
                            "Hipotiroidismo manifiesto y subclínico en gestación",
                            "Enfermedad de Graves y selección de antitiroideos",
                            "Vigilancia fetal por TRAb y tiroiditis posparto",
                        ],
                        "puntos": [
                            "El hiperestrogenismo duplica la TBG elevando T4/T3 totales ~1.5×, mientras la β-hCG comparte subunidad alfa con TSH, suprimiendo fisiológicamente TSH y elevando levemente T4 libre al final del 1T. La función tiroidea se interpreta con TSH y T4 libre según rangos por trimestre del laboratorio (o restando 0.4 mUI/L al límite inferior y 0.5 mUI/L al superior de TSH del adulto no gestante).",
                            "El hipotiroidismo manifiesto aumenta aborto, preeclampsia, desprendimiento placentario y déficit neurocognitivo porque el feto depende de la T4 materna hasta las 18–20 SDG. Toda mujer con hipotiroidismo previo debe aumentar levotiroxina 25–30 % al confirmar embarazo (dos tabletas extra por semana) vigilando TSH cada 4 semanas (meta <2.5 mUI/L en 1T). En hipotiroidismo subclínico, ATA trata si TSH >4.0 mUI/L o >2.5 mUI/L con anti-TPO positivos.",
                            "En el 1T debe diferenciarse tirotoxicosis gestacional transitoria (hiperémesis gravídica, sin bocio ni oftalmopatía, TRAb negativos, solo soporte sin antitiroideos) de enfermedad de Graves. En Graves se indica propiltiouracilo (PTU) las primeras 16 SDG por menor embriopatía grave que metimazol, cambiando a metimazol en el 2T para evitar hepatotoxicidad fulminante por PTU, buscando T4L en límite superior normal; el yodo-131 está contraindicado.",
                            "En Graves actual o previo (incluso tras yodo-131 o cirugía) se miden TRAb al inicio y entre semanas 18–22: títulos >3× LSN predicen hipertiroidismo fetal/neonatal por paso de IgG y exigen vigilancia ecográfica fetal (taquicardia, bocio, hidrops). La tiroiditis posparto (5–10 %, mayor en anti-TPO+ o DM1) tiene fase tirotóxica destructiva manejada solo con propranolol (nunca antitiroideos), seguida de hipotiroidismo potencialmente permanente.",
                        ],
                    },
                    {
                        "titulo": "5. Tromboembolia venosa (TVP/TEP) en el embarazo y el puerperio",
                        "rotulos": [
                            "Predominio iliofemoral izquierdo y riesgo puerperal",
                            "Algoritmo YEARS adaptado e imagen racional",
                            "Anticoagulación segura y lactancia",
                            "Manejo periparto, neuroaxial y TEP de alto riesgo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Integración del abordaje diagnóstico seguro de tromboembolia pulmonar y manejo antitrombótico periparto en medicina obstétrica.",
                        ),
                        "puntos": [
                            "El embarazo multiplica 4–5× el riesgo de TEV y el puerperio 20–60×, siendo causa líder de mortalidad materna. Más del 80 % de las TVP gestacionales ocurren en la pierna izquierda y son iliofemorales por compresión de la vena iliaca común izquierda entre la arteria iliaca derecha y el útero grávido, manifestándose con edema de todo el muslo o dolor pélvico/lumbar que obliga a explorar venas iliacas.",
                            "En sospecha de TEP, el algoritmo YEARS adaptado al embarazo (signos de TVP, hemoptisis, TEP más probable) descarta con dímero D (<1,000 ng/mL sin criterios; <500 ng/mL con >=1), evitando radiación en ~40 %. Si hay síntomas de pierna inicia Doppler venoso bilateral (positivo permite anticoagular); sin TVP solicita radiografía de tórax: normal -> V/Q (menor radiación mamaria); anormal -> angio-TC pulmonar.",
                            "Las HBPM (enoxaparina 1 mg/kg c/12 h) son de elección durante todo el embarazo por no cruzar la placenta y causar menos TIH y osteoporosis que la HNF. La HNF se reserva para TFG <30 mL/min o inminencia de parto por su reversibilidad con protamina; los ACODs están contraindicados en embarazo y lactancia, mientras HBPM, HNF y warfarina son compatibles con lactancia materna.",
                            "En el periparto se suspende HBPM profiláctica >=12 h y terapéutica >=24 h antes de inducción o analgesia neuroaxial para prevenir hematoma epidural; con TEV muy reciente (<2–4 semanas) se transiciona a HNF IV suspendiéndola 4–6 h antes del parto. La duración mínima es 3 meses totales y >=6 semanas posparto; en TEP de alto riesgo con choque, la trombólisis sistémica o trombectomía NO están contraindicadas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Gestante de 29 SDG con disnea súbita, FC 118 lpm, SpO2 91 %, sin edema de piernas, radiografía de tórax normal y dímero D 1,450 ng/mL. ¿Qué estudio sigue y qué anticoagulante eliges?",
                            "respuesta": "Con radiografía normal y dímero D elevado sin signos de TVP se indica gammagrafía V/Q (o angio-TC si no hay V/Q urgente) por menor radiación mamaria; confirmada TEP, iniciar HBPM terapéutica (enoxaparina 1 mg/kg c/12 h).",
                        },
                    },
                    {
                        "titulo": "6. Cardiopatía en el embarazo y miocardiopatía periparto",
                        "rotulos": [
                            "Clasificación mWHO y Pregnancy Heart Team",
                            "Valvulopatías estenóticas y prótesis mecánicas",
                            "Diagnóstico de miocardiopatía periparto (MCPP)",
                            "Tratamiento BOARD, lactancia y consejería futura",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-obstetricia",
                            "Estratificación cardio-obstétrica mWHO, manejo de válvulas mecánicas y algoritmo terapéutico de la miocardiopatía periparto.",
                        ),
                        "puntos": [
                            "La enfermedad cardiovascular lidera la mortalidad materna indirecta y exige seguimiento por un Pregnancy Heart Team. La clase IV de la OMS modificada (mWHO IV, riesgo >40–100 %) contraindica el embarazo: HAP grave, FEVI <30 % o NYHA III–IV, estenosis mitral o aórtica grave sintomática, aorta >45 mm en Marfan (>50 mm en válvula bicúspide) y coartación aórtica severa.",
                            "Las regurgitaciones se toleran bien por caída de poscarga, pero las estenosis (mitral o aórtica graves) desencadenan edema pulmonar al subir gasto y frecuencia; se tratan con metoprolol, diuréticos cautelosos y valvuloplastia con balón en 2T si refractarias. En válvulas mecánicas: si warfarina <=5 mg/d suele continuarse con menor riesgo fetal; si >5 mg/d se valora HBPM guiada por anti-Xa pico (0.8–1.2 U/mL) en 1T regresando a warfarina en 2T–3T.",
                            "La miocardiopatía periparto (MCPP) es insuficiencia cardiaca idiopática con FEVI <45 % en el último mes de gestación o primeros 5 meses posparto tras excluir isquemia, valvulopatía o cardiopatía previa. Se asocia a multiparidad, embarazo múltiple, preeclampsia y variantes TTN, ligada a prolactina proapoptótica de 16 kDa; ortopnea o taquicardia posparto obligan a NT-proBNP y ecocardiograma urgente.",
                            "En el embarazo la MCPP se trata con diuréticos de asa, metoprolol e hidralazina más nitratos, añadiendo IECA (enalapril/captopril compatibles con lactancia), ARNI, ARM e iSGLT2 posparto según lactancia. El esquema BOARD considera bromocriptina (2.5 mg/d 1 semana o 2.5 mg c/12 h 2 semanas + 2.5 mg/d 6 semanas si FEVI <25 %) siempre con anticoagulación; si FEVI queda <50 %, un nuevo embarazo conlleva >30–50 % de recaída.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de decisiones críticas en Medicina Obstétrica",
                    "columnas": ["Escenario obstétrico", "Diagnóstico / Umbral clave", "Conducta de primera línea R3"],
                    "filas": [
                        ["Emergencia hipertensiva", "PA sostenida >=160/110 mmHg", "Labetalol IV, hidralazina IV o nifedipino VO en 30–60 min; meta 140–150/90–100"],
                        ["Preeclampsia grave / HELLP", "Plaq <100k, AST/ALT >=2×, LDH >=600, Cr >1.1", "MgSO4 4–6 g IV + 1–2 g/h; resolución >=34 SDG o inmediata si inestable"],
                        ["Diabetes gestacional", "Ayuno >=92, 1 h >=180, 2 h >=153 (IADPSG)", "Metas <95 / <140 (1 h) / <120 (2 h); insulina 1a línea; CTOG 4–12 sem posparto"],
                        ["Enfermedad de Graves", "TSH suprimida, T4L alta, TRAb positivos", "PTU en 1T -> cambiar a metimazol en 2T–3T; vigilar TRAb fetales sem 18–22"],
                        ["TEV en embarazo", "Algoritmo YEARS + Doppler / V/Q o angio-TC", "HBPM terapéutica; suspender 24 h antes de analgesia neuroaxial"],
                        ["Miocardiopatía periparto", "FEVI <45 % al final del embarazo o <=5 m posparto", "Hidralazina+nitratos+BB en embarazo; considerar bromocriptina + anticoagulación"],
                    ],
                },
                "banderas_rojas": [
                    "Demorar el tratamiento de una PA >=160/110 mmHg más de 60 minutos o utilizar nitroprusiato, IECA o ARA-II durante el embarazo.",
                    "Interpretar una creatinina de 1.1 mg/dL o una PaCO2 de 40 mmHg como 'normales' en una gestante del tercer trimestre sin ajustar a la fisiología obstétrica.",
                    "Administrar sulfato de magnesio sin vigilar diuresis y reflejos osteotendinosos en pacientes con lesión renal aguda, precipitando paro respiratorio.",
                    "Descartar cetoacidosis diabética en una embarazada acidótica únicamente porque la glucemia capilar está por debajo de 200 mg/dL.",
                    "Prescribir ACODs durante el embarazo o la lactancia, o suspender bruscamente anticoagulación en una portadora de prótesis valvular mecánica sin protocolo cardio-obstétrico.",
                ],
                "perlas": [
                    "Una creatinina >0.9–1.0 mg/dL ya refleja disfunción renal obstétrica y una PaCO2 >=40 mmHg anuncia falla respiratoria inminente.",
                    "El ensayo CHAP demostró que tratar hipertensión crónica gestacional hacia <140/90 mmHg reduce preeclampsia grave sin restringir el crecimiento fetal.",
                    "Al confirmar embarazo en hipotiroidismo tratado, sube empíricamente levotiroxina 25–30 % (dos tabletas extra/semana) sin esperar la primera TSH.",
                    "Usa propiltiouracilo en el primer trimestre por menor embriopatía y cambia a metimazol en el segundo para proteger el hígado materno.",
                    "Si un supuesto HELLP empeora >48–72 h posparto, descarta PTT (ADAMTS13), SHU atípico e hígado graso agudo del embarazo.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al Bloque 4 de Medicina Interna R3. Iniciamos con Medicina Obstétrica, una de las interconsultas más exigentes y de mayor responsabilidad ética del internista: dominar la fisiología del embarazo te permitirá salvar dos vidas simultáneamente con decisiones rápidas y basadas en evidencia.",
                "puentes": [
                    "Comenzaremos repasando los cambios hemodinámicos, renales, respiratorios y farmacológicos que redefinen todos los valores normales en la paciente gestante.",
                    "A continuación abordaremos las emergencias hipertensivas obstétricas, los criterios de severidad de la preeclampsia, el síndrome HELLP y el uso seguro del sulfato de magnesio.",
                    "Pasaremos después al manejo estricto de la diabetes gestacional y pregestacional, poniendo especial atención en la cetoacidosis euglucémica y la reclasificación posparto.",
                    "En la cuarta sección revisaremos el diagnóstico y tratamiento por trimestres del hipotiroidismo, la enfermedad de Graves y la tiroiditis posparto.",
                    "Seguiremos con el algoritmo diagnóstico YEARS y las reglas exactas de anticoagulación y neuroaxial en la tromboembolia venosa obstétrica.",
                    "Cerraremos con la estratificación cardio-obstétrica mWHO, las válvulas mecánicas y el abordaje moderno de la miocardiopatía periparto.",
                ],
                "cierre": "Recordar que la estabilización materna protege al feto, conocer los ajustes fisiológicos de cada trimestre y actuar sin retrasos ante preeclampsia grave, TEV o MCPP te convertirá en un interconsultante obstétrico indispensable.",
            },
            "tarjetas": [
                card("¿Cuáles son los valores basales normales de PaCO2 y creatinina sérica en el tercer trimestre del embarazo?", "PaCO2 de 28–32 mmHg (alcalosis respiratoria compensada) y creatinina de 0.4–0.8 mg/dL (por incremento de 40–50 % en la TFG)."),
                card("¿Qué tres hallazgos definen el síndrome HELLP y con qué dos entidades críticas debe diferenciarse si no mejora posparto?", "Hemólisis microangiopática (esquistocitos/LDH >=600), AST/ALT >=2× LSN y plaquetas <100,000/µL; diferenciar de hígado graso agudo del embarazo y PTT/SHU atípico."),
                card("¿Cuál es el antídoto inmediato ante toxicidad por sulfato de magnesio (arreflexia o depresión respiratoria) en preeclampsia?", "Suspender infusión de MgSO4 y administrar gluconato de calcio al 10 % 1 g (10 mL) IV lento en 3–5 minutos."),
                card("¿Qué demostró el ensayo clínico CHAP (2022) respecto a la meta de presión arterial en hipertensión crónica durante el embarazo?", "Que iniciar o titular tratamiento con meta <140/90 mmHg reduce preeclampsia con severidad y parto pretérmino sin incrementar fetos pequeños para edad gestacional."),
                card("¿Cuáles son las metas glucémicas de la ADA en diabetes gestacional para ayuno, 1 hora y 2 horas posprandiales?", "Ayuno <95 mg/dL, 1 hora posprandial <140 mg/dL o 2 horas posprandiales <120 mg/dL."),
                card("¿Por qué la cetoacidosis diabética en el embarazo se presenta frecuentemente con glucemias menores de 200 mg/dL?", "Por consumo placentario-fetal de glucosa, menor reserva de bicarbonato debida a alcalosis respiratoria crónica y aceleración de la lipólisis."),
                card("¿Qué ajuste inmediato de levotiroxina debe realizarse al confirmar embarazo en una paciente con hipotiroidismo previo?", "Incrementar la dosis semanal en 25–30 % (equivalente práctico a añadir dos tabletas adicionales por semana) y controlar TSH cada 4 semanas."),
                card("¿Cuál es la secuencia recomendada de antitiroideos por trimestre en una embarazada con enfermedad de Graves?", "Propiltiouracilo (PTU) en el primer trimestre (menor embriopatía) y cambio a metimazol desde el segundo trimestre (menor hepatotoxicidad materna)."),
                card("En una gestante con sospecha de TEP y radiografía de tórax normal sin síntomas de TVP, ¿por qué se prefiere gammagrafía V/Q sobre angio-TC?", "Porque expone el tejido mamario materno proliferativo a una dosis de radiación significativamente menor con rendimiento diagnóstico comparable."),
                card("¿Cuántas horas antes de analgesia neuroaxial o inducción deben suspenderse la HBPM profiláctica y la HBPM terapéutica?", "Al menos 12 horas para HBPM a dosis profiláctica y al menos 24 horas para HBPM a dosis terapéutica."),
                card("¿Qué cardiopatías corresponden a clase IV de la OMS modificada (mWHO IV) con contraindicación para el embarazo?", "Hipertensión arterial pulmonar grave, FEVI <30 %/NYHA III–IV, estenosis mitral o aórtica grave sintomática, aorta >45 mm en Marfan y coartación severa."),
                card("¿Cuál es la definición diagnóstica temporal y ecocardiográfica de la miocardiopatía periparto (MCPP)?", "Insuficiencia cardiaca idiopática con FEVI <45 % que aparece al final del embarazo (último mes) o en los primeros 5 meses posparto, excluyendo otras etiologías."),
            ],
            "preguntas": [
                preg(
                    "Una gestante de 35 semanas con hipertensión crónica acude por cefalea intensa, fotopsias y dolor en epigastrio. Tiene PA 172/114 mmHg repetida a los 15 minutos, plaquetas 84,000/µL, AST 190 U/L, creatinina 1.2 mg/dL y proteinuria negativa en tira reactiva. ¿Cuál es el diagnóstico y conducta prioritaria?",
                    [
                        "Hipertensión gestacional leve; observar 24 horas porque no existe proteinuria",
                        "Preeclampsia con criterios de severidad; administrar antihipertensivo IV/VO en 30–60 min, iniciar MgSO4 y planear resolución obstétrica",
                        "Migraña gestacional; indicar sumatriptán y diferir antihipertensivos hasta semana 37",
                        "Iniciar enalapril IV para normalizar PA a 110/70 mmHg de inmediato",
                    ],
                    1,
                    "La proteinuria ya NO es obligatoria para diagnosticar preeclampsia cuando existen criterios de severidad (PA >=160/110, plaquetas <100k, AST >=2×, Cr >1.1, síntomas cerebrales); exige control agudo en 30–60 min, MgSO4 y resolución >=34 SDG.",
                ),
                preg(
                    "Una mujer de 31 años con antecedente de diabetes tipo 1 y 28 semanas de gestación llega con vómito, taquipnea de 30 rpm, glucemia capilar de 178 mg/dL, pH arterial 7.21, HCO3 10 mEq/L, brecha aniónica 22 y beta-hidroxibutirato 5.2 mmol/L. ¿Cuál es la interpretación correcta?",
                    [
                        "Acidosis láctica fisiológica del embarazo que solo requiere hidratación oral",
                        "Alcalosis respiratoria descompensada; no requiere insulina porque la glucemia es <200 mg/dL",
                        "Cetoacidosis diabética euglucémica obstétrica; iniciar reanimación con cristaloides, insulina IV, dextrosa temprana, potasio y monitoreo fetal",
                        "Hígado graso agudo del embarazo exclusivamente, contraindicando insulina IV",
                    ],
                    2,
                    "La CAD en el embarazo ocurre frecuentemente con glucemias <200 mg/dL y conlleva alta mortalidad fetal; se trata de inmediato con líquidos IV, insulina IV (añadiendo dextrosa desde glucemia <200–250 mg/dL) y reposición de K+.",
                ),
                preg(
                    "Una paciente de 9 semanas de gestación con enfermedad de Graves confirmada (TSH <0.01 mUI/L, T4L 3.4 ng/dL, bocio difuso y TRAb fuertemente positivos) requiere iniciar tratamiento antitiroideo. ¿Qué estrategia minimiza riesgos fetales y maternos?",
                    [
                        "Iniciar metimazol a dosis altas desde la semana 9 para normalizar TSH en 1 semana",
                        "Administrar dosis ablativa de yodo-131 antes de la semana 12",
                        "No dar antitiroideos y vigilar expectantemente porque todo hipertiroidismo del 1T es transitorio",
                        "Iniciar propiltiouracilo (PTU) en el primer trimestre a la dosis mínima eficaz para T4L en límite superior normal y cambiar a metimazol en el segundo trimestre",
                    ],
                    3,
                    "El PTU evita la embriopatía por metimazol durante la organogénesis (1T), y el cambio a metimazol a partir del 2T reduce el riesgo materno de hepatotoxicidad grave por PTU.",
                ),
                preg(
                    "Una embarazada de 30 semanas presenta edema doloroso súbito de toda la pierna izquierda y dolor inguinal. La ecografía Doppler venosa confirma trombosis venosa profunda iliofemoral izquierda. Su TFG es de 115 mL/min. ¿Cuál es el régimen terapéutico de elección?",
                    [
                        "Enoxaparina terapéutica 1 mg/kg SC cada 12 horas, manteniéndola al menos 3 meses totales y mínimo 6 semanas posparto",
                        "Apixabán 10 mg VO cada 12 horas por 7 días seguido de 5 mg cada 12 horas",
                        "Warfarina oral ajustada a INR 2.0–3.0 desde la semana 30",
                        "Colocación rutinaria de filtro de vena cava inferior sin anticoagulación",
                    ],
                    0,
                    "La HBPM ajustada por peso es el anticoagulante de elección en el embarazo por eficacia, seguridad y no cruzar la placenta; los ACODs y la warfarina están contraindicados en TEV gestacional.",
                ),
                preg(
                    "Una puérpera de 3 semanas tras parto gemelar complicado con preeclampsia acude con ortopnea progresiva, crepitantes bibasales, ingurgitación yugular, NT-proBNP de 4,800 pg/mL y ecocardiograma con FEVI de 28 % sin valvulopatía ni isquemia. ¿Cuál de las siguientes afirmaciones es correcta respecto a la miocardiopatía periparto?",
                    [
                        "Los betabloqueadores están absolutamente contraindicados durante el puerperio",
                        "Debe iniciarse terapia guiada por guías de insuficiencia cardiaca (compatible con lactancia o ajustada si se suspende) y considerar bromocriptina asociada siempre a anticoagulación",
                        "No existe riesgo de recurrencia en futuros embarazos aunque la FEVI permanezca en 35 %",
                        "La definición de MCPP exige que el diagnóstico ocurra exclusivamente antes de la semana 32",
                    ],
                    1,
                    "La MCPP con FEVI <35 % exige manejo estándar de IC posparto y, si se utiliza bromocriptina (esquema BOARD), debe acompañarse obligatoriamente de anticoagulación al menos profiláctica por riesgo trombótico.",
                ),
                preg(
                    "En una gestante de 36 semanas con preeclampsia severa que recibe sulfato de magnesio, su evolución posparto a las 72 horas muestra persistencia de anemia hemolítica microangiopática (esquistocitos 4 %), plaquetas 22,000/µL, creatinina en ascenso a 3.6 mg/dL, transaminasas casi normales y confusión fluctuante. ¿Qué diagnóstico debes descartar prioritariamente?",
                    [
                        "Anemia dilucional fisiológica del puerperio",
                        "Tiroiditis posparto en fase hipotiroidea",
                        "Púrpura trombocitopénica trombótica (PTT, medir ADAMTS13) o síndrome hemolítico urémico atípico mediado por complemento",
                        "Diabetes gestacional mal clasificada",
                    ],
                    2,
                    "El HELLP mejora habitualmente en 48–72 h posparto; la progresión de microangiopatía trombótica con daño renal o neurológico severo y transaminasas bajas exige descartar PTT (plasmaféresis urgente) y SHU atípico (inhibición de C5).",
                ),
                preg(
                    "Una mujer de 27 años con antecedente de diabetes gestacional tratada con insulina acude a consulta de Medicina Interna 6 semanas después del parto. Actualmente sus glucemias capilares en ayuno son normales y está lactando. ¿Qué estudio de seguimiento está indicado?",
                    [
                        "Ninguno hasta los 45 años si sus glucemias posparto fueron normales",
                        "Solicitar únicamente HbA1c a las 4 semanas porque es más exacta que la CTOG en el puerperio",
                        "Mantener insulina NPH profiláctica indefinidamente durante la lactancia",
                        "Realizar una curva de tolerancia oral a la glucosa (CTOG) de 75 g entre las 4 y 12 semanas posparto y repetir tamizaje cada 1–3 años",
                    ],
                    3,
                    "La HbA1c puede estar falsamente alterada por el recambio eritrocitario del embarazo/parto; la ADA indica CTOG 75 g a las 4–12 semanas posparto para reclasificación definitiva.",
                ),
                preg(
                    "¿Cuál de las siguientes pacientes cardiópatas presenta una contraindicación clase IV de la OMS modificada (mWHO IV) para el embarazo por riesgo materno prohibitivo?",
                    [
                        "Mujer con hipertensión arterial pulmonar idiopática grave (PSAP 82 mmHg y disfunción del ventrículo derecho)",
                        "Mujer con prolapso leve de válvula mitral sin insuficiencia significativa",
                        "Mujer con comunicación interauricular reparada en la infancia sin hipertensión pulmonar",
                        "Mujer con estenosis pulmonar leve asintomática con función ventricular conservada",
                    ],
                    0,
                    "La hipertensión arterial pulmonar grave es una condición mWHO IV con mortalidad materna muy elevada (15–30 % o más) que contraindica la gestación y requiere manejo por equipo cardio-obstétrico.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta obstétrica crítica: preeclampsia grave, disnea y deterioro multiorgánico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te solicitan interconsulta urgente en labor por una primigesta de 34 semanas con PA 174/112 mmHg persistente, cefalea refractaria, epigastralgia intensa, plaquetas 72,000/µL, AST 265 U/L, LDH 820 U/L y creatinina 1.3 mg/dL. Está en decúbito supino y se queja de disnea leve. ¿Cuál es tu acción inmediata prioritaria?",
                        "opciones": [
                            {"t": "Indicar observación expectante 48 horas con metildopa oral porque aún no completa las 37 semanas", "ok": False, "ir": "n1", "fb": "Error crítico: presenta PA en rango de emergencia y criterios completos de síndrome HELLP; esperar 48 h con metildopa oral expone a EVC hemorrágico y ruptura hepática."},
                            {"t": "Colocarla en decúbito lateral izquierdo, bajar la PA en 30–60 min con labetalol IV (meta 140–150/90–100 mmHg), iniciar carga de MgSO4 4–6 g IV y coordinar estabilización para resolución obstétrica", "ok": True, "ir": "n2", "fb": "Excelente abordaje inicial: protegiste contra hemorragia cerebral y eclampsia mientras preparas la resolución definitiva del síndrome HELLP."},
                            {"t": "Administrar nitroprusiato IV y enalapril para llevar la PA rápidamente a 105/65 mmHg", "ok": False, "ir": "n1", "fb": "Peligroso: IECA están contraindicados en embarazo, nitroprusiato produce toxicidad por cianuro y bajar abruptamente la PA induce hipoperfusión placentaria."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras controlar la presión arterial y realizar cesárea de urgencia, la paciente continúa con infusión de sulfato de magnesio a 2 g/h en recuperación. Seis horas después notas diuresis de 12 mL/h en las últimas 3 horas, abolición de reflejos osteotendinosos, somnolencia marcada y FR de 8 rpm. ¿Cuál es tu conducta inmediata?",
                        "opciones": [
                            {"t": "Suspender inmediatamente el sulfato de magnesio, administrar gluconato de calcio al 10 % 1 g (10 mL) IV lento, dar soporte ventilatorio/oxígeno y solicitar magnesemia y función renal", "ok": True, "ir": "n3", "fb": "Decisión que salva vidas: reconociste toxicidad por magnesio precipitada por oliguria y administraste de inmediato el antagonista fisiológico."},
                            {"t": "Mantener la infusión de MgSO4 y añadir diazepam IV para sedarla por la somnolencia", "ok": False, "ir": "n2", "fb": "Catastrófico: la somnolencia y bradipnea son por hipermagnesemia grave; mantener MgSO4 y añadir benzodiacepinas precipitará paro cardiorrespiratorio."},
                            {"t": "Administrar 3 litros de solución salina rápida para forzar la diuresis sin suspender el magnesio", "ok": False, "ir": "n2", "fb": "Riesgoso: en preeclampsia existe fuga capilar con alto riesgo de edema agudo pulmonar por sobrecarga hídrica, y la prioridad es frenar la toxicidad por Mg2+."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente revierte la bradipnea y a las 48 horas posparto las plaquetas suben a 128,000/µL y las transaminasas descienden, pero al cuarto día posparto presenta dolor e hinchazón brusca de toda la pierna izquierda y taquicardia de 116 lpm. El Doppler confirma TVP iliofemoral izquierda. Ella desea continuar lactancia materna exclusiva. ¿Qué anticoagulante indicas?",
                        "opciones": [
                            {"t": "Rivaroxabán 15 mg VO c/12 h por ser más cómodo durante la lactancia", "ok": False, "ir": "n3", "fb": "Contraindicado: los ACODs pasan a la leche materna y no están aprobados ni recomendados durante la lactancia."},
                            {"t": "Enoxaparina terapéutica 1 mg/kg SC c/12 h (o puente a warfarina tras estabilización), ambos seguros en lactancia, durante al menos 3 meses y mínimo 6 semanas posparto", "ok": True, "ir": "fin", "fb": "Manejo impecable: tanto HBPM como warfarina son compatibles con la lactancia y cumplen las guías ASH/ACOG para TEV puerperal."},
                            {"t": "Aspirina 100 mg diarios exclusivamente por el antecedente reciente de HELLP", "ok": False, "ir": "n3", "fb": "Insuficiente: la aspirina no trata una TVP iliofemoral aguda y deja a la puérpera en riesgo inminente de TEP fatal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Interconsulta obstétrica resuelta con nivel R3 sobresaliente. Manejaste el síndrome HELLP con precisión, revertiste la toxicidad por magnesio antes del paro respiratorio y protegiste a la puérpera con anticoagulación segura compatible con lactancia.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 222 — Gestational Hypertension and Preeclampsia", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32443079/"},
                {"nombre": "Regitz-Zagrosek V et al. — 2018 ESC Guidelines for the Management of Cardiovascular Diseases During Pregnancy", "anio": 2018, "url": "https://academic.oup.com/eurheartj/article/39/34/3165/5078465"},
                {"nombre": "ADA — Standards of Care in Diabetes: Management of Diabetes in Pregnancy", "anio": 2024, "url": "https://diabetesjournals.org/care/article/47/Supplement_1/S282/153948/15-Management-of-Diabetes-in-Pregnancy-Standards-of"},
                {"nombre": "Alexander EK et al. — 2017 Guidelines of the American Thyroid Association for Thyroid Disease During Pregnancy and the Postpartum", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28056690/"},
                {"nombre": "Bates SM et al. — ASH 2018 Guidelines for Management of Venous Thromboembolism in the Context of Pregnancy", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/30482767/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 2: Interconsulta médica en el paciente quirúrgico complejo
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b4-interconsulta-quirurgico-complejo",
            "numero": 2,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Interconsulta médica en el paciente quirúrgico complejo",
            "subtitulo": "Manejo de paciente cirrótico, nefrópata, anticoagulado, con hipertensión pulmonar o dispositivo cardiaco en cirugía mayor",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estratificación VOCAL-Penn en cirrosis, hemodiálisis preoperatoria, DAPT/ACODs (AHA/ACC 2024), hipertensión pulmonar y CIEDs",
            "preguntaInicial": "Un varón de 64 años con cirrosis Child B (MELD-Na 16), INR 1.9, plaquetas 62,000/µL, stent coronario colocado hace 4 meses y marcapasos bicameral dependiente requiere colectomía por cáncer obstructivo: ¿por qué NO debes transfundir plasma fresco congelado para el INR, cómo manejas su doble antiagregación y qué programación exige su dispositivo?",
            "resumen": {
                "intro": "En el tercer año la valoración preoperatoria trasciende las listas rutinarias y se convierte en medicina consultiva de alta complejidad. Cuando un paciente con cirrosis avanzada, ERC terminal, stents coronarios recientes, hipertensión pulmonar o un desfibrilador implantable enfrenta cirugía mayor, las decisiones del internista definen la supervivencia perioperatoria. Esta lección integra las herramientas pronósticas y guías AHA/ACC 2024, ESC 2022, AGA y CHEST para blindar al paciente quirúrgico complejo.",
                "secciones": [
                    {
                        "titulo": "1. Medicina consultiva de alto valor y estratificación avanzada en cirugía mayor",
                        "rotulos": [
                            "Principios de Goldman para la interconsulta efectiva",
                            "Más allá del RCRI: NSQIP, DASI y biomarcadores",
                            "Optimización de anemia (PBM), fragilidad y nutrición",
                            "Condiciones cardiacas activas que difieren cirugía",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-interconsulta-compleja",
                            "Arquitectura de la interconsulta médica compleja en cirugía mayor: cirrosis, ERC, antitrombóticos, hipertensión pulmonar y CIED.",
                        ),
                        "puntos": [
                            "El internista consultor nunca emite un sello vacío de 'apto para cirugía': cuantifica riesgos absolutos, identifica factores modificables y acuerda un plan perioperatorio compartido. Siguiendo los diez principios de Goldman, la nota debe responder la pregunta exacta del equipo quirúrgico, clasificar la urgencia, emitir recomendaciones breves, concretas y dosificadas sin siglas ambiguas, limitar la lista a prioridades accionables y acompañarse siempre de comunicación verbal directa con cirujano y anestesiólogo cuando existen riesgos mayores.",
                            "El índice RCRI subestima eventos en cirugía vascular o torácica y omite edad y estado funcional; por ello las guías AHA/ACC 2024 y ESC 2022 integran calculadoras como ACS-NSQIP, la evaluación estructurada de capacidad funcional mediante el cuestionario DASI (un puntaje >34 equivale aproximadamente a >=4 METs y predice bajo riesgo) y biomarcadores preoperatorios. Medir BNP/NT-proBNP y troponina de alta sensibilidad basal en pacientes >=65 años o con enfermedad CV/RCRI >=1 sometidos a cirugía de riesgo intermedio-alto refina el pronóstico y facilita interpretar elevaciones posoperatorias.",
                            "La anemia preoperatoria afecta hasta a un tercio de los pacientes quirúrgicos mayores y se asocia independientemente con transfusión, infección, LRA y mortalidad; bajo el programa de Manejo de Sangre del Paciente (PBM), debe estudiarse con cinética de hierro al menos 2–4 semanas antes de cirugía electiva y corregirse preferentemente con hierro intravenoso en deficiencia ferropénica en lugar de transfundir rutinariamente. Evaluar fragilidad clínica (Clinical Frailty Scale >=5) y desnutrición (albúmina <3.0 g/dL) activa prehabilitación nutricional y metas de cuidado realistas.",
                            "En cirugía electiva es obligatorio descartar condiciones cardiacas activas que exigen diferir e estabilizar: síndrome coronario agudo <60 días, insuficiencia cardiaca descompensada, estenosis aórtica o mitral grave sintomática, arritmias inestables (FA rápida >110 lpm sintomática o bloqueo AV avanzado) e hipertensión pulmonar descompensada. En cardiopatía isquémica estable asintomática, las pruebas de estrés o revascularización profiláctica NO reducen infarto ni mortalidad.",
                        ],
                    },
                    {
                        "titulo": "2. El paciente con cirrosis hepática sometido a cirugía mayor",
                        "rotulos": [
                            "Fisiopatología de la descompensación quirúrgica",
                            "Child-Pugh, MELD-Na y superioridad de VOCAL-Penn",
                            "Coagulopatía rebalanceada: evitar PFC rutinario",
                            "Optimización de ascitis, encefalopatía y fármacos",
                        ],
                        "puntos": [
                            "El hígado cirrótico exhibe vasodilatación esplácnica, circulación hiperdinámica y autorregulación arterial dañada, haciéndolo muy vulnerable a hipotensión intraoperatoria, hipoxemia y sangrado. La hipertensión portal produce colaterales friables abdominales que elevan el sangrado quirúrgico, mientras la menor depuración hepática prolonga sedantes, opioides y relajantes musculares precipitando falla hepática aguda sobre crónica (ACLF).",
                            "La mortalidad histórica en cirugía abdominal mayor es ~10 % en Child A, ~30 % en Child B y 70–80 % en Child C, creciendo por cada punto sobre MELD 10–15. La guía AGA recomienda VOCAL-Penn, superior a MELD-Na y Mayo porque pondera el tipo quirúrgico (abdominal abierta vs laparoscópica, pared, ortopédica o cardiotorácica), edad, albúmina, plaquetas, bilirrubina, ASA y urgencia; en Child C o MELD >15–20 la cirugía electiva suele contraindicarse.",
                            "En la coagulopatía rebalanceada de la cirrosis disminuyen factores procoagulantes pero también anticoagulantes naturales (proteínas C, S y antitrombina) mientras suben el factor de von Willebrand y el factor VIII, por lo que el INR NO predice riesgo hemorrágico. Transfundir plasma fresco congelado (PFC) profiláctico para normalizar un INR de 1.8–2.5 NO reduce el sangrado, expande el volumen intravascular, eleva la presión portal y dispara paradójicamente hemorragia y TACO; se prefieren pruebas viscoelásticas (TEG/ROTEM), mantener plaquetas >50,000/µL y corregir fibrinógeno <100–120 mg/dL con crioprecipitado.",
                            "La optimización preoperatoria del cirrótico exige drenar y controlar la ascitis (diuréticos y restricción de sodio, o paracentesis con albúmina) para reducir dehiscencia de herida, fuga ascítica e infección, corregir hiponatremia e hipokalemia, prevenir encefalopatía con lactulosa, suspender benzodiacepinas y AINEs y evitar sobrecarga con NaCl 0.9 %. En pacientes con hipertensión portal grave que requieren cirugía abdominal electiva seleccionada puede discutirse TIPS preoperatorio en centros expertos, y con MELD >15–20 conviene valorar trasplante hepático antes de intervenciones electivas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Cirrótico Child B (MELD 15, INR 2.1, plaquetas 58,000/µL, fibrinógeno 165 mg/dL) será operado de hernia umbilical encarcelada. Cirugía pide 4 U de PFC para INR <1.3. ¿Qué respondes?",
                            "respuesta": "Desaconsejas el PFC profiláctico: el INR no predice sangrado en cirrosis y el volumen del PFC eleva presión portal y riesgo de hemorragia/TACO. Con plaquetas >50,000 y fibrinógeno >120 mg/dL puede operarse guiando sangrado activo con TEG/ROTEM.",
                        },
                    },
                    {
                        "titulo": "3. Paciente con enfermedad renal crónica avanzada y terapia de reemplazo renal",
                        "rotulos": [
                            "Riesgo cardiovascular y disfunción plaquetaria urémica",
                            "Programación de hemodiálisis y diálisis peritoneal",
                            "Electrolitos, fluidoterapia y protección de FAV",
                            "Selección segura de analgésicos y antimicrobianos",
                        ],
                        "puntos": [
                            "La ERC G4–G5 o en diálisis multiplica 3–5× el riesgo de MINS, edema pulmonar y arritmias posoperatorias, junto a hiperkalemia intraoperatoria y hemorragia por disfunción plaquetaria urémica. La nota preoperatoria debe registrar diuresis residual, peso seco objetivo, acceso vascular y fecha de la última diálisis, sin confundir creatinina falsamente moderada por sarcopenia con buena función renal.",
                            "En hemodiálisis intermitente se programa una sesión 12–24 horas antes de la cirugía para optimizar potasio (<5.0 mEq/L), acidosis y sobrecarga hídrica sin llevar al paciente a hipovolemia mediante ultrafiltración agresiva que precipite hipotensión al inducir anestesia. Si se requiere diálisis el día quirúrgico o en el posoperatorio temprano debe realizarse libre de heparina o con citrato regional; en diálisis peritoneal se drena por completo la cavidad abdominal antes de la inducción para evitar compromiso diafragmático y fugas.",
                            "Para fluidoterapia intraoperatoria se evita sobrecarga hídrica y exceso de NaCl 0.9 % (que genera acidosis hiperclorémica y salida celular de K+), prefiriendo cristaloides balanceados con vigilancia estrecha del potasio sérico. Ante sangrado mucocutáneo o quirúrgico urémico con tiempos normales, la desmopresina (DDAVP 0.3 mcg/kg IV en 30 minutos) libera multímeros de factor de von Willebrand y mejora adhesión plaquetaria durante 4–8 horas; además, es obligatorio señalizar con brazalete la extremidad con fístula arteriovenosa (FAV) prohibiendo venopunciones, catéteres y manguitos de presión arterial.",
                            "Para prevenir neurotoxicidad deben evitarse morfina (acumula morfina-6-glucurónido), meperidina (normeperidina convulsivante), AINEs (dañan función residual y causan sangrado) y gabapentinoides sin ajuste renal. Se prefieren fentanilo o hidromorfona titulada junto con paracetamol y anestesia regional; además debe evitarse succinilcolina si K+ >=5.0–5.5 mEq/L y ajustar cefalosporinas, vancomicina y aminoglucósidos a la TFG o diálisis.",
                        ],
                    },
                    {
                        "titulo": "4. Manejo avanzado de anticoagulación, antiagregación y stents coronarios",
                        "rotulos": [
                            "Tiempos seguros tras stents (DES) y DAPT 2024",
                            "Puenteo antiplaquetario con cangrelor en alto riesgo",
                            "Warfarina (BRIDGE) frente a protocolo PAUSE en ACODs",
                            "Reversión urgente de anticoagulantes en emergencia",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Esquema operativo de manejo perioperatorio de DAPT en stents coronarios, protocolo PAUSE para ACODs y prevención de isquemia miocárdica.",
                        ),
                        "puntos": [
                            "Suspender prematuramente la DAPT tras un DES es el mayor predictor de trombosis intrastent (mortalidad >20–40 %). Según AHA/ACC 2024, la cirugía electiva se difiere >=6 meses tras DES en enfermedad crónica (>=12 meses tras SCA), aceptando mínimo 3 meses solo en cirugías tiempo-sensibles con consenso; si no puede diferirse, mantener aspirina 81–100 mg (salvo neurocirugía/cámara posterior) y suspender P2Y12 (ticagrelor 3–5 d, clopidogrel 5 d, prasugrel 7 d).",
                            "En stents recientes de muy alto riesgo trombótico (tronco coronario izquierdo, bifurcación compleja, stent <30–90 d o trombosis previa) que exigen cirugía mayor inaplazable suspendiendo P2Y12 oral, puede usarse puenteo IV con cangrelor (vida media 3–6 min, suspendido 1–6 h antes de incisión). Nunca sustituir DAPT por heparina, pues NO previene trombosis plaquetaria intrastent.",
                            "Según BRIDGE y CHEST 2022, suspender warfarina 5 días antes SIN puenteo es superior en la mayoría de FA (menos sangrado sin subir embolia); el puenteo con HBPM/HNF se restringe a prótesis mecánica mitral, aórtica con factores de riesgo, TEV/EVC <3 meses, SAF alto riesgo o CHA2DS2-VASc >=7. Los ACODs NUNCA se puentean: PAUSE suspende 1 día (bajo-moderado riesgo) o 2 días (alto riesgo; 2–4 d dabigatrán si TFG <50) y reinicia a 24–72 h.",
                            "Ante cirugía de emergencia con alto riesgo hemorrágico se indica reversión específica inmediata: en warfarina con INR >1.5 dar concentrado de complejo protrombínico de 4 factores (CCP4) + vitamina K 5–10 mg IV lenta (no depender solo de PFC); en dabigatrán dar idarucizumab 5 g IV (dos bolos de 2.5 g); y en anti-Xa (apixabán/rivaroxabán) usar CCP4 (25–50 UI/kg) o andexanet alfa según disponibilidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 71 años con FA no valvular (CHA2DS2-VASc 4), TFG 68 mL/min y apixabán 5 mg c/12 h requiere RTU de próstata (alto riesgo hemorrágico). ¿Esquema perioperatorio exacto?",
                            "respuesta": "Protocolo PAUSE para alto riesgo hemorrágico: suspender apixabán 2 días completos antes de cirugía (última dosis día -3) SIN puenteo con heparina, reiniciando 48–72 h posoperatorias tras confirmar hemostasia.",
                        },
                    },
                    {
                        "titulo": "5. Hipertensión pulmonar y disfunción del ventrículo derecho en cirugía mayor",
                        "rotulos": [
                            "Espirales hemodinámicas letales del ventrículo derecho",
                            "Estratificación por grupos OMS y evaluación previa",
                            "Continuidad estricta de vasodilatadores pulmonares",
                            "Manejo de crisis de hipertensión pulmonar perioperatoria",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-interconsulta-compleja",
                            "Fisiopatología de la espiral de falla del ventrículo derecho y medidas de protección hemodinámica en hipertensión pulmonar quirúrgica.",
                        ),
                        "puntos": [
                            "La hipertensión pulmonar (PAPm >20 mmHg) conlleva mortalidad perioperatoria de 3–18 % y morbilidad >30 %, máxima en Grupo 1 (HAP) y Grupo 4 (HPTEC). Su amenaza es la espiral de muerte del VD: hipoxia, hipercapnia, acidosis, dolor o presión positiva elevan la RVP, dilatan el VD, abomban el septum hacia el VI, desploman el llenado izquierdo y la PAM, causando isquemia coronaria derecha.",
                            "Debe evaluarse en centro experto cuestionando siempre si la cirugía electiva es indispensable. Requiere ecocardiograma reciente (TAPSE <17 mm, dilatación del VD, derrame pericárdico), clase funcional OMS (III–IV indica riesgo extremo), caminata de 6 min, NT-proBNP y gases; cirugía urgente, duración >3 h, anestesia general y neumoperitoneo laparoscópico (eleva PaCO2 y presión intratorácica) multiplican la mortalidad.",
                            "Regla farmacológica absoluta: NUNCA suspender vasodilatadores pulmonares (epoprostenol/treprostinil, sildenafilo/tadalafilo o bosentán/macitentán) por riesgo de hipertensión pulmonar de rebote letal; en ayuno prolongado transicionar a vías IV o inhaladas. Preferir bloqueos regionales o neuroaxiales titulados cuando sea viable, y colocar línea arterial invasiva antes de inducir anestesia en cirugía mayor.",
                            "Ante una crisis de HP perioperatoria se corrigen vasoconstrictores pulmonares (O2 100 %, evitar hipercapnia, acidosis y PEEP excesiva) sosteniendo PAM > PAP para perfundir la coronaria derecha. Vasopresina o norepinefrina (vasopresina eleva RVS sin subir RVP) junto con óxido nítrico o epoprostenol inhalado son de elección, cuidando la precarga para evitar tanto hipovolemia como sobredistensión del VD.",
                        ],
                    },
                    {
                        "titulo": "6. Dispositivos electrónicos cardiacos implantables (marcapasos, DAI y TRC)",
                        "rotulos": [
                            "Interrogación previa y definición de dependencia",
                            "Riesgo de interferencia electromagnética (EMI)",
                            "Manejo diferenciado: marcapasos dependiente vs DAI",
                            "Vigilancia y reinterrogación posoperatoria obligatoria",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-interconsulta-compleja",
                            "Protocolo perioperatorio para dispositivos cardiacos implantables (CIED): control de EMI, modo asincrónico y desactivación temporal de DAI.",
                        ),
                        "puntos": [
                            "Ante un paciente con CIED y cirugía que implique interferencia electromagnética deben documentarse cuatro datos esenciales: tipo exacto (marcapasos, desfibrilador automático implantable [DAI] o terapia de resincronización [TRC]), fabricante y modelo (tarjeta o radiografía de tórax), fecha de última interrogación (<12 meses en marcapasos convencionales y <6 meses en DAI o TRC) y dependencia de estimulación (ausencia de ritmo intrínseco estable sin el dispositivo).",
                            "La interferencia electromagnética (EMI) del electrocauterio monopolar puede inhibir la estimulación (provocando asistolia en dependientes) o simular taquicardia ventricular detonando descargas inapropiadas del DAI, especialmente en cirugías supraumbilicales o a menos de 15 cm del generador. Para mitigar el riesgo se prefiere cauterio bipolar o bisturí armónico, se aplican ráfagas breves (<5 segundos) y se coloca la placa dispersiva alejada del generador evitando que el trayecto de corriente cruce el tórax.",
                            "En dependientes de marcapasos expuestos a EMI supraumbilical se reprograma a modo asincrónico (VOO/DOO) desactivando respuesta en frecuencia (o imán solo si se verificó su respuesta asincrónica). En portadores de DAI se desactivan terapias antitaquicardia por programador o imán —recordando que el imán NO pasa un DAI a modo asincrónico— con parches desfibriladores externos adheridos y monitoreo ECG continuo.",
                            "Ningún paciente con DAI o programación modificada puede abandonar recuperación monitorizada sin reinterrogación formal y restauración de terapias antitaquicardia. Además, la reinterrogación previa al alta es obligatoria tras cirugía cardiotorácica, EMI extensa, cardioversión o desfibrilación externa intraoperatoria, o cualquier sospecha de falla de captura o sensado en el ECG.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía consultiva rápida para pacientes quirúrgicos de alta complejidad",
                    "columnas": ["Escenario complejo", "Parámetro / Herramienta clave", "Intervención perioperatoria obligatoria"],
                    "filas": [
                        ["Cirrosis en cirugía mayor", "VOCAL-Penn, Child-Pugh y MELD-Na", "NO corregir INR aislado con PFC; mantener plaquetas >50k y controlar ascitis"],
                        ["ERC G5 / Hemodiálisis", "K+ <5.0 mEq/L, peso seco y FAV", "HD 12–24 h previas; evitar morfina/AINEs; DDAVP en sangrado urémico; proteger FAV"],
                        ["Stent coronario (DES)", "Tiempo desde implante (AHA/ACC 2024)", "Diferir electiva >=6 m (mínimo 3 m urgente); mantener AAS; suspender P2Y12 3–7 d"],
                        ["Anticoagulantes orales", "BRIDGE (warfarina) / PAUSE (ACODs)", "ACODs -1 a -2 d SIN puenteo; puenteo warfarina solo en válvula mitral o TEV <3 m"],
                        ["Hipertensión pulmonar", "Grupo OMS, TAPSE, NT-proBNP", "NUNCA suspender prostaciclinas/PDE-5; PAM > PAP con vasopresina/NE y NO inhalado"],
                        ["CIED (Marcapasos / DAI)", "Interrogación <6–12 m y dependencia", "VOO/DOO si dependiente + EMI; desactivar choques DAI con parches externos y restaurar"],
                    ],
                },
                "banderas_rojas": [
                    "Transfundir plasma fresco congelado profiláctico a un cirrótico para 'corregir' un INR de 1.8–2.5 antes de cirugía, elevando presión portal y causando TACO.",
                    "Sustituir la doble antiagregación plaquetaria con enoxaparina o heparina no fraccionada pensando que previene la trombosis de un stent coronario reciente.",
                    "Colocar un imán sobre un DAI asumiendo que también convertirá su función de marcapasos a modo asincrónico en un paciente dependiente.",
                    "Suspender infusiones de prostaciclinas o inhibidores de PDE-5 por ayuno preoperatorio en un paciente con hipertensión arterial pulmonar.",
                    "Permitir la toma de presión arterial o accesos venosos en la extremidad portadora de fístula arteriovenosa, o prescribir morfina/meperidina en ERC terminal.",
                ],
                "perlas": [
                    "En cirrosis la coagulación está rebalanceada: el INR no predice hemorragia quirúrgica y el PFC profiláctico empeora presión portal y TACO.",
                    "VOCAL-Penn supera a MELD-Na al estimar mortalidad quirúrgica en cirrosis porque pondera el tipo específico de cirugía y su urgencia.",
                    "Bajo el protocolo PAUSE los ACODs nunca requieren puenteo con heparina; solo ajusta los días de suspensión al riesgo hemorrágico y TFG.",
                    "En crisis de hipertensión pulmonar perioperatoria la vasopresina sostiene PAM > PAP sin contraer la vasculatura pulmonar.",
                    "Regla del imán: sobre un marcapasos activa modo asincrónico, pero sobre un DAI solo inhibe choques sin cambiar la estimulación a asincrónica.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección del Bloque 4 dominarás la medicina consultiva de alto nivel: pasarás de los algoritmos básicos del R1 a guiar el perioperatorio de los cinco escenarios quirúrgicos más temidos en un hospital de tercer nivel.",
                "puentes": [
                    "Iniciaremos definiendo los estándares de una interconsulta eficaz, el valor de biomarcadores preoperatorios y el programa PBM para anemia.",
                    "Después analizaremos al paciente cirrótico en cirugía mayor, derribando el mito de corregir el INR con plasma fresco y aplicando la escala VOCAL-Penn.",
                    "Continuaremos con la sincronización de hemodiálisis, manejo de uremia y analgesia segura en el paciente con enfermedad renal crónica avanzada.",
                    "En la cuarta sección profundizaremos en stents coronarios, cangrelor, protocolo PAUSE y reversión de emergencia de anticoagulantes según AHA/ACC 2024.",
                    "Seguiremos con la fisiopatología crítica del ventrículo derecho y el manejo de la hipertensión pulmonar durante la anestesia y el posoperatorio.",
                    "Finalizaremos con el manejo seguro de marcapasos, desfibriladores implantables y terapia de resincronización frente a la interferencia electromagnética.",
                ],
                "cierre": "Cuando un cirujano y un anestesiólogo reciben una valoración consultiva tuya que anticipa la fisiología de la cirrosis, la uremia, el stent, el ventrículo derecho y los CIEDs, la Medicina Interna demuestra todo su impacto en la supervivencia quirúrgica.",
            },
            "tarjetas": [
                card("¿Por qué la escala VOCAL-Penn supera a MELD-Na para predecir riesgo quirúrgico en pacientes con cirrosis?", "Porque integra además el tipo específico de cirugía, urgencia, edad, albúmina, plaquetas, bilirrubina y clase ASA, calibrando mucho mejor la mortalidad a 30–90 días."),
                card("¿Por qué está desaconsejado transfundir plasma fresco congelado (PFC) profiláctico para corregir un INR prolongado en cirrosis preoperatoria?", "Porque la cirrosis tiene coagulopatía rebalanceada donde el INR no predice sangrado, y el volumen del PFC eleva la presión portal aumentando hemorragia y riesgo de TACO."),
                card("¿Qué fármaco mejora rápidamente la disfunción plaquetaria urémica ante sangrado perioperatorio en enfermedad renal crónica avanzada?", "Desmopresina (DDAVP) a dosis de 0.3 mcg/kg IV en 30 minutos, que libera multímeros de factor de von Willebrand y acorta el tiempo de sangrado por 4–8 horas."),
                card("¿Qué dos opioides deben evitarse estrictamente en pacientes con ERC G5/diálisis en el posoperatorio y cuáles se prefieren?", "Evitar morfina (acumula morfina-6-glucurónido) y meperidina (normeperidina convulsivante); preferir fentanilo o hidromorfona titulada."),
                card("Según las guías AHA/ACC 2024, ¿cuánto tiempo se recomienda diferir una cirugía electiva o tiempo-sensible tras un stent liberador de fármacos (DES)?", "Idealmente >=6 meses para cirugía electiva (>=12 meses tras SCA), y un mínimo de 3 meses únicamente en cirugías tiempo-sensibles con consenso multidisciplinario."),
                card("¿Por qué la heparina (HBPM/HNF) NO sirve como terapia puente para sustituir inhibidores P2Y12 en un paciente con stent coronario reciente?", "Porque la trombosis intrastent es un proceso dependiente de activación plaquetaria que requiere antiagregantes (p. ej. cangrelor IV en riesgo extremo), no anticoagulación sola."),
                card("¿Cuál es la conducta con warfarina y con ACODs según los estudios BRIDGE y PAUSE en fibrilación auricular de riesgo trombótico moderado?", "Suspender sin terapia puente con heparina: warfarina 5 días antes y ACODs 1 día antes (riesgo hemorrágico bajo-moderado) o 2 días antes (alto riesgo)."),
                card("¿Qué agentes se utilizan para reversión de emergencia de dabigatrán y de warfarina antes de una cirugía inaplazable?", "Idarucizumab 5 g IV para dabigatrán; concentrado de complejo protrombínico de 4 factores (CCP4) más vitamina K IV para warfarina."),
                card("¿Cuál es el mecanismo de la 'espiral de muerte del ventrículo derecho' en pacientes con hipertensión pulmonar durante cirugía mayor?", "Hipoxia, hipercapnia o acidosis elevan RVP -> dilatan VD -> abomban septum hacia VI -> caen llenado VI y PAM sistémica -> isquemia coronaria derecha."),
                card("¿Qué vasopresor y vasodilatador selectivo son ideales en una crisis de hipertensión pulmonar perioperatoria?", "Vasopresina (o norepinefrina) para sostener PAM > PAP sin subir RVP, combinada con óxido nítrico o epoprostenol inhalado."),
                card("¿Qué efecto distinto produce colocar un imán sobre un marcapasos frente a colocarlo sobre un desfibrilador automático implantable (DAI)?", "En un marcapasos activa estimulación asincrónica (VOO/DOO), mientras que en un DAI únicamente suspende terapias antitaquicardia sin cambiar a modo asincrónico."),
                card("¿Qué umbral del cuestionario DASI equivale aproximadamente a >=4 METs de capacidad funcional en valoración preoperatoria AHA/ACC 2024?", "Un puntaje DASI mayor a 34 puntos, asociado a menor riesgo de eventos cardiovasculares mayores y MINS en cirugía no cardiaca."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 61 años con cirrosis alcohólica Child B (MELD-Na 14, albúmina 3.1 g/dL, plaquetas 68,000/µL, INR 2.0, fibrinógeno 190 mg/dL) requiere colecistectomía laparoscópica semielectiva por colecistitis litiásica recurrente. El cirujano pide normalizar el INR con 4 unidades de plasma fresco congelado antes de pasar a quirófano. ¿Cuál es la conducta basada en evidencia?",
                    [
                        "Transfundir 4 unidades de PFC y administrar 30 mg de vitamina K IM hasta lograr INR <=1.2",
                        "No transfundir PFC de forma profiláctica porque no reduce el sangrado y eleva la presión portal; optimizar ascitis y usar TEG/ROTEM solo si ocurre hemorragia activa",
                        "Administrar factor VIIa recombinante profiláctico previo a la incisión",
                        "Suspender definitivamente cualquier opción quirúrgica porque un INR de 2.0 implica 100 % de sangrado fatal",
                    ],
                    1,
                    "La guía AGA establece que el INR no predice hemorragia en cirrosis y desaconseja el PFC profiláctico por riesgo de sobrecarga, TACO e incremento de presión portal.",
                ),
                preg(
                    "Una mujer de 58 años en hemodiálisis tres veces por semana (lunes, miércoles y viernes) por nefropatía diabética está programada para reemplazo total de cadera el martes a las 08:00 h. Su potasio prediálisis suele ser 5.4 mEq/L y tiene una fístula arteriovenosa radiocefálica izquierda. ¿Cuál recomendación perioperatoria es correcta?",
                    [
                        "Realizar su sesión habitual de hemodiálisis el lunes evitando ultrafiltración excesiva, verificar K+ <5.0 mEq/L, señalizar la FAV izquierda para evitar punciones/manguito y elegir fentanilo o hidromorfona en lugar de morfina",
                        "Omitir la hemodiálisis del lunes para que llegue hipervolémica a quirófano y tolerar mejor la anestesia",
                        "Prescribir ketorolaco IV y morfina en bomba PCA para un control óptimo del dolor posoperatorio",
                        "Canalizar la vena de la fístula arteriovenosa izquierda para tener un acceso venoso de alto flujo durante la cirugía",
                    ],
                    0,
                    "Programar HD 12–24 h previas sin depleción agresiva, proteger estrictamente la extremidad de la FAV y evitar AINEs/morfina minimiza hipotensión, hiperkalemia y neurotoxicidad.",
                ),
                preg(
                    "Un paciente de 67 años recibió un stent liberador de fármacos en la descendente anterior hace 7 semanas tras un IAMSEST y toma aspirina 81 mg + ticagrelor 90 mg c/12 h. Se le diagnostica adenocarcinoma de colon localmente avanzado sin obstrucción aguda. ¿Cuál es la decisión consultiva más segura conforme a AHA/ACC 2024?",
                    [
                        "Suspender ambos antiagregantes hoy y operar en 48 horas con enoxaparina de puenteo",
                        "Posponer la resección oncológica al menos hasta completar 3 meses del stent si el equipo oncológico-quirúrgico lo considera seguro, o discutir puenteo con cangrelor IV manteniendo aspirina si resulta inaplazable",
                        "Operar de inmediato manteniendo ticagrelor y aspirina sin ajuste alguno",
                        "Suspender aspirina y continuar únicamente ticagrelor durante la cirugía",
                    ],
                    1,
                    "Operar a las 7 semanas tras SCA+DES conlleva altísimo riesgo de trombosis intrastent; se busca diferir >=3 meses (ideal >=6–12 m) o, si es impostergable, mantener aspirina y valorar puenteo IV con cangrelor, nunca con heparina.",
                ),
                preg(
                    "Un varón de 73 años con prótesis valvular mecánica mitral en posición adecuada (anticoagulado con warfarina, INR meta 2.5–3.5) requiere resección abierta de masa renal. ¿Qué estrategia de anticoagulación perioperatoria está indicada según CHEST 2022?",
                    [
                        "Suspender warfarina 5 días antes SIN puenteo con heparina como en el ensayo BRIDGE",
                        "Cambiar warfarina por apixabán 5 mg c/12 h una semana antes de la cirugía",
                        "Suspender warfarina 5 días antes e indicar terapia puente con HBPM (o HNF) terapéutica al caer el INR, deteniendo HBPM 24 h antes de la cirugía y reiniciando tras hemostasia",
                        "Operar con INR de 3.2 y revertir con CCP4 solo si sangra más de 2 litros",
                    ],
                    2,
                    "Las prótesis mecánicas en posición mitral pertenecen al grupo de muy alto riesgo trombótico donde SÍ está indicado el puenteo perioperatorio con HBPM o HNF (y los ACODs están contraindicados).",
                ),
                preg(
                    "Una mujer de 49 años con hipertensión arterial pulmonar idiopática (Grupo 1) en manejo con epoprostenol IV continuo y macitentán requiere reparación urgente de hernia femoral estrangulada bajo anestesia general. Durante la inducción cae la PA a 72/44 mmHg, aumenta la presión venosa central a 22 mmHg y baja la SpO2 a 84 %. ¿Cuál es la intervención hemodinámica prioritaria?",
                    [
                        "Suspender epoprostenol IV porque es vasodilatador y administrar bolos rápidos de 2 litros de solución salina",
                        "Aumentar la PEEP a 16 cmH2O para reclutar alvéolos e iniciar nitroglicerina IV",
                        "Mantener epoprostenol IV sin interrupción, optimizar oxigenación evitando hipercapnia/PEEP excesiva, iniciar vasopresina o norepinefrina para restaurar PAM > PAP y añadir óxido nítrico inhalado",
                        "Administrar fenilefrina en bolos repetidos y suspender macitentán durante 7 días",
                    ],
                    2,
                    "En crisis de HP nunca se suspende la prostaciclina ni se sobrecarga al VD; vasopresina/norepinefrina restablecen perfusión coronaria derecha y el óxido nítrico inhalado reduce selectivamente la RVP.",
                ),
                preg(
                    "Un paciente de 76 años portador de DAI bicameral por taquicardia ventricular isquémica (NO dependiente de marcapasos, ritmo sinusal basal a 66 lpm) será sometido a lobectomía pulmonar derecha con electrocauterio monopolar. ¿Cuál es el plan correcto para el dispositivo?",
                    [
                        "Desactivar las terapias antitaquicardia del DAI (programador o imán), adherir parches desfibriladores externos con monitorización ECG continua y reinterrogar para reactivarlo antes de salir de recuperación",
                        "No hacer ninguna modificación porque la cirugía está a más de 5 cm del generador",
                        "Desactivar definitivamente el DAI en la consulta externa una semana antes sin monitoreo",
                        "Retirar el generador antes de la lobectomía y reimplantarlo al finalizar",
                    ],
                    0,
                    "En cirugía torácica con cauterio monopolar existe alto riesgo de EMI que causaría choques inapropiados; se desactivan terapias antitaquicardia con respaldo desfibrilador externo y reactivación obligatoria posoperatoria.",
                ),
                preg(
                    "Un paciente con enfermedad coronaria crónica estable sin síntomas, capacidad funcional >4 METs (DASI 42) y RCRI de 1 punto será sometido a artroplastia de rodilla electiva. Su cirujano pregunta si requiere prueba de esfuerzo o coronariografía preventiva antes de operar. Según AHA/ACC 2024, ¿qué respondes?",
                    [
                        "Solicitar obligatoriamente gammagrafía de perfusión miocárdica con dipiridamol",
                        "Realizar angio-TC coronaria y colocar stent si hay estenosis >50 % antes de la prótesis",
                        "No están indicadas pruebas de estrés ni revascularización coronaria profiláctica; continuar su terapia médica óptima (estatina, aspirina/BB según indicación) y proceder con la cirugía",
                        "Diferir la cirugía 6 meses para realizar rehabilitación cardiaca formal",
                    ],
                    2,
                    "Los ensayos CARP y las guías AHA/ACC 2024 confirman que en pacientes estables con buena capacidad funcional las pruebas de estrés y revascularización profiláctica no reducen eventos y solo retrasan la cirugía.",
                ),
                preg(
                    "Un paciente de 70 años que toma dabigatrán 150 mg c/12 h por fibrilación auricular requiere laparotomía de emergencia por perforación de víscera hueca 4 horas después de su última dosis, con tiempo de trombina muy prolongado. ¿Cuál es el agente de reversión específico de elección?",
                    [
                        "Vitamina K 10 mg IV y sulfato de protamina",
                        "Plasma fresco congelado a dosis de 20 mL/kg",
                        "Ácido tranexámico exclusivamente",
                        "Idarucizumab 5 g IV (dos viales de 2.5 g) para neutralización inmediata y específica del dabigatrán",
                    ],
                    3,
                    "Idarucizumab es un fragmento de anticuerpo monoclonal humanizado que se une al dabigatrán con afinidad 350 veces mayor que la trombina, logrando reversión completa en minutos.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta de tercer nivel: cirrosis, stent reciente y DAI en cirugía oncológica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Eres el R3 interconsultante ante un varón de 66 años con carcinoma de colon transverso con anemia sintomática y suboclusión que requiere resección quirúrgica pronto. Tiene cirrosis Child B (MELD-Na 15, INR 1.9, plaquetas 64,000/µL, fibrinógeno 180 mg/dL, ascitis leve), un DES en coronaria derecha colocado hace 14 semanas (toma AAS + clopidogrel) y un DAI bicameral (no dependiente). Primero, el equipo quirúrgico solicita 4 unidades de PFC para corregir el INR de 1.9. ¿Qué indicas?",
                        "opciones": [
                            {"t": "Autorizar 4 unidades de PFC preoperatorias y vitamina K hasta llevar el INR por debajo de 1.3", "ok": False, "ir": "n1", "fb": "Error fisiopatológico: en la coagulopatía rebalanceada de la cirrosis el PFC profiláctico no reduce sangrado, eleva la presión portal y provoca TACO."},
                            {"t": "Contraindicar el PFC profiláctico, explicar que con plaquetas >50,000 y fibrinógeno >120 mg/dL puede operarse guiando sangrado con TEG/ROTEM, optimizar ascitis/electrolitos y calcular riesgo con VOCAL-Penn", "ok": True, "ir": "n2", "fb": "Respuesta de consultor experto: evitaste iatrogenia transfusional y aportaste una estimación pronóstica precisa con VOCAL-Penn."},
                            {"t": "Declarar contraindicación absoluta por Child B sin calcular riesgo quirúrgico ni discutir alternativas", "ok": False, "ir": "n1", "fb": "Prematuro: un cirrótico Child B con MELD 15 puede considerarse para cirugía oncológica necesaria tras estratificación VOCAL-Penn y optimización estrecha."},
                        ],
                    },
                    "n2": {
                        "texto": "Ahora debes definir el manejo de su doble antiagregación (stent liberador de fármacos implantado hace 14 semanas por angina estable) para la colectomía abdominal de alto riesgo hemorrágico. ¿Qué pauta escribes en tu nota consultiva?",
                        "opciones": [
                            {"t": "Suspender aspirina y clopidogrel 7 días antes y administrar enoxaparina terapéutica de puenteo", "ok": False, "ir": "n2", "fb": "Doble error grave: la heparina NO previene trombosis intrastent y suspender ambos antiagregantes a las 14 semanas dispara la trombosis coronaria."},
                            {"t": "Confirmar que ya rebasó el umbral mínimo de 3 meses para cirugía oncológica tiempo-sensible, CONTINUAR aspirina 81–100 mg sin interrupción, suspender clopidogrel 5 días antes y reiniciarlo en cuanto haya hemostasia segura", "ok": True, "ir": "n3", "fb": "Conducta alineada a AHA/ACC 2024: protegiste el stent manteniendo aspirina durante todo el perioperatorio y minimizaste el tiempo sin P2Y12."},
                            {"t": "Mantener clopidogrel y suspender aspirina 10 días antes para disminuir sangrado", "ok": False, "ir": "n2", "fb": "Incorrecto: el clopidogrel genera mucho mayor riesgo hemorrágico quirúrgico que la aspirina sola y requiere suspensión de 5 días."},
                        ],
                    },
                    "n3": {
                        "texto": "Finalmente, el cirujano usará electrocauterio monopolar en abdomen superior y te pregunta cómo manejar el DAI bicameral (interrogado hace 3 meses, ritmo intrínseco estable). ¿Cuál es tu recomendación exacta?",
                        "opciones": [
                            {"t": "Solicitar desactivación temporal de terapias antitaquicardia del DAI (programador o imán), colocar parches de desfibrilación externa con monitorización continua, preferir cauterio bipolar/ráfagas cortas y asegurar reinterrogación obligatoria antes de egresar de recuperación", "ok": True, "ir": "fin", "fb": "Plan irreprochable: eliminaste el riesgo de descargas inapropiadas por EMI y blindaste la restauración posoperatoria del DAI."},
                            {"t": "No modificar el DAI porque la cirugía es abdominal y no torácica", "ok": False, "ir": "n3", "fb": "Peligroso: el electrocauterio monopolar supraumbilical produce EMI suficiente para detonar choques inapropiados del DAI."},
                            {"t": "Desactivar el DAI antes de cirugía y reactivarlo hasta la consulta externa de cardiología en 3 semanas", "ok": False, "ir": "n3", "fb": "Inaceptable: un paciente con DAI jamás puede salir del monitoreo continuo con las terapias antitaquicardia desactivadas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Interconsulta compleja resuelta con maestría. Integraste coagulopatía rebalanceada de la cirrosis, manejo AHA/ACC 2024 de stents coronarios y protocolo integral de seguridad para CIEDs.",
                    },
                },
            },
            "guias": [
                {"nombre": "Thompson A et al. — 2024 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular Management for Noncardiac Surgery", "anio": 2024, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001285"},
                {"nombre": "Halvorsen S et al. — 2022 ESC Guidelines on Cardiovascular Assessment and Management of Patients Undergoing Non-Cardiac Surgery", "anio": 2022, "url": "https://academic.oup.com/eurheartj/article/43/39/3826/6675076"},
                {"nombre": "Northup PG et al. — AGA Clinical Practice Update on Surgical Risk Assessment and Perioperative Management in Cirrhosis", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30594575/"},
                {"nombre": "Douketis JD et al. — Perioperative Management of Antithrombotic Therapy: CHEST Clinical Practice Guideline", "anio": 2022, "url": "https://journal.chestnet.org/article/S0012-3692(22)01359-9/fulltext"},
                {"nombre": "Humbert M et al. — 2022 ESC/ERS Guidelines for the Diagnosis and Treatment of Pulmonary Hypertension", "anio": 2022, "url": "https://academic.oup.com/eurheartj/article/43/38/3618/6673929"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 3: Complicaciones médicas posoperatorias
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b4-complicaciones-posoperatorias",
            "numero": 3,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Complicaciones médicas posoperatorias",
            "subtitulo": "Infarto agudo al miocardio posoperatorio (MINS), falla respiratoria, delirium, lesión renal aguda e íleo posquirúrgico",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Vigilancia de MINS (VISION/MANAGE), soporte respiratorio no invasivo, paquete HELP en delirium, LRA KDIGO e íleo/Ogilvie",
            "preguntaInicial": "Un varón de 74 años en el segundo día tras hemicolectomía derecha permanece asintomático bajo analgesia epidural, pero su troponina I de alta sensibilidad sube de 12 a 168 ng/L, su creatinina pasa de 1.0 a 1.7 mg/dL y esa noche inicia confusión hipoactiva con abdomen distendido: ¿cómo priorizas y resuelves simultáneamente MINS, LRA, delirium e íleo posoperatorio?",
            "resumen": {
                "intro": "Más del 95 % de la mortalidad perioperatoria ocurre fuera del quirófano durante los primeros 30 días posoperatorios, fenómeno conocido como falla en el rescate. La respuesta inflamatoria, la analgesia y la sedación enmascaran síntomas clásicos de infarto, embolia pulmonar, sepsis e insuficiencia renal. Esta lección prepara al internista R3 para detectar y manejar con precisión MINS, falla respiratoria, delirium, LRA posoperatoria, íleo/Ogilvie y arritmias posquirúrgicas.",
                "secciones": [
                    {
                        "titulo": "1. Lesión miocárdica tras cirugía no cardiaca (MINS) e infarto posoperatorio",
                        "rotulos": [
                            "Definición de MINS y epidemiología silente (VISION)",
                            "Vigilancia con troponina y diferenciación tipo 1 vs 2",
                            "Tratamiento médico y papel de dabigatrán (MANAGE)",
                            "Criterios de coronariografía invasiva posoperatoria",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Algoritmo diagnóstico y terapéutico de lesión miocárdica tras cirugía no cardiaca (MINS) e infarto posoperatorio.",
                        ),
                        "puntos": [
                            "La lesión miocárdica tras cirugía no cardiaca (MINS) se define como una elevación aguda de troponina cardiaca de origen isquémico ocurrida durante los primeros 30 días posoperatorios —con o sin síntomas anginosos ni cambios electrocardiográficos— tras descartar causas no isquémicas como sepsis, embolia pulmonar, taquiarritmia rápida o insuficiencia cardiaca crónica estable. El estudio multicéntrico VISION demostró que >80 % de los eventos de MINS cursan silentes por la analgesia posoperatoria, pero cuadruplican la mortalidad a 30 días proporcionalmente al pico de troponina.",
                            "Las guías AHA/ACC 2024 y ESC 2022 recomiendan vigilancia sistemática con troponina de alta sensibilidad basal (preoperatoria) y en los días 1 y 2 posoperatorios en pacientes >=65 años o >=45 años con enfermedad cardiovascular aterosclerótica conocida sometidos a cirugía de riesgo intermedio-alto. Ante un ascenso agudo (>20 % respecto al basal o por encima del percentil 99) debe realizarse ECG seriado, explorar signos vitales y distinguir un IAM tipo 1 (rotura de placa coronaria por estado protrombótico quirúrgico) de un IAM tipo 2 (desequilibrio aporte-demanda por hipotensión, anemia, taquicardia o hipoxemia).",
                            "El manejo inmediato de MINS e IAM posoperatorio exige corregir enérgicamente los gatillos fisiológicos (tratar anemia grave, restaurar PAM >=65 mmHg, controlar taquicardia y dolor, corregir hipoxemia) e instaurar prevención secundaria con aspirina 81–100 mg y estatina de alta intensidad tan pronto la hemostasia quirúrgica lo permita. Además, el ensayo aleatorizado MANAGE demostró que añadir dabigatrán 110 mg cada 12 horas en pacientes con MINS sin alto riesgo de sangrado reduce eventos vasculares mayores sin incrementar hemorragia mortal o en órgano crítico.",
                            "La coronariografía invasiva urgente posoperatoria se reserva para escenarios de muy alto riesgo donde el beneficio supera el peligro hemorrágico de anticoagulación y DAPT: IAMCEST, angina refractaria, inestabilidad hemodinámica, edema pulmonar isquémico o arritmias ventriculares malignas. En el resto de MINS estables, la optimización médica y la estratificación isquémica diferida constituyen el estándar.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 72 años en día 1 tras prótesis de cadera; asintomática, ECG con depresión ST de 1 mm en V4–V6, troponina I hs sube de 10 a 145 ng/L, Hb 9.4 g/dL, PA 108/68 mmHg sin sangrado. ¿Qué indicas?",
                            "respuesta": "Diagnosticas MINS/IAMSEST posoperatorio: descarta TEP/sepsis, optimiza hemodinamia y oxigenación, inicia aspirina y estatina de alta intensidad en consenso con ortopedia, solicita ecocardiograma y valora dabigatrán 110 mg c/12 h (MANAGE).",
                        },
                    },
                    {
                        "titulo": "2. Falla respiratoria posoperatoria, atelectasias, neumonía y TEP",
                        "rotulos": [
                            "Fisiopatología de atelectasias y reducción de CRF",
                            "Prevención ERAS y analgesia ahorradora de opioides",
                            "Abordaje diagnóstico rápido con POCUS pulmonar",
                            "Soporte con VMNI/CNAF y manejo de TEP posquirúrgica",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-complicaciones-postop",
                            "Mapa diagnóstico y terapéutico de las grandes complicaciones médicas posoperatorias en hospitalización.",
                        ),
                        "puntos": [
                            "Las complicaciones pulmonares posoperatorias —atelectasia significativa, hipoxemia, neumonía nosocomial, edema pulmonar, broncoaspiración y falla respiratoria que exige reintubación— son tan frecuentes y letales como las cardiacas. La cirugía abdominal superior y torácica reduce la capacidad residual funcional (CRF) hasta 30–50 % por disfunción diafragmática refleja, dolor incisional, efecto residual de bloqueadores neuromusculares u opioides y sobrecarga hídrica perioperatoria, provocando colapso alveolar bibasal en las primeras 24–72 horas.",
                            "La prevención eficaz se apoya en paquetes multimodales (ERAS): movilización fuera de cama en las primeras 24 horas, cabecera elevada a 30–45°, higiene oral con clorhexidina en pacientes intubados, control analgésico multimodal con bloqueo regional o epidural torácica para minimizar depresión respiratoria por opioides, fisioterapia respiratoria y evitar la colocación rutinaria de sonda nasogástrica que aumenta microaspiración. La espirometría incentiva aislada sin deambulación ni analgesia adecuada tiene escasa eficacia clínica.",
                            "Ante hipoxemia aguda posoperatoria, la cronología clínica combinada con el ultrasonido pulmonar y cardiaco a la cabecera (POCUS) distingue rápidamente la causa: en las primeras 24–48 horas predominan atelectasia, sedación o bloqueo neuromuscular residual (valorar naloxona o sugammadex), broncoespasmo, neumotórax o edema pulmonar por sobrecarga (líneas B bilaterales difusas); entre los días 3 y 7 cobran protagonismo la neumonía intrahospitalaria (infiltrado nuevo + fiebre + esputo purulento -> cobertura empírica contra bacilos gramnegativos/Pseudomonas y SARM según riesgo) y la tromboembolia pulmonar aguda.",
                            "En insuficiencia respiratoria hipoxémica posoperatoria sin contraindicaciones (vómito incoercible, obstrucción de vía aérea o anastomosis esofagogástrica muy reciente vulnerable), VMNI (CPAP/BiPAP) o CNAF reducen significativamente reintubación y neumonía. Si se confirma TEP posquirúrgica se inicia anticoagulación inmediata (HNF IV si sangrado dudoso por su reversibilidad), reservando filtro de VCI recuperable solo ante contraindicación absoluta.",
                        ],
                    },
                    {
                        "titulo": "3. Delirium posoperatorio (POD) y deterioro neurocognitivo",
                        "rotulos": [
                            "Fenotipo hipoactivo y tamizaje sistemático CAM",
                            "Factores predisponentes y precipitantes reversibles",
                            "Paquete multicomponente no farmacológico (HELP)",
                            "Manejo seguro de la agitación grave sin iatrogenia",
                        ],
                        "puntos": [
                            "El delirium posoperatorio ocurre en 15–25 % de cirugías mayores electivas y hasta 50 % en fractura de cadera o cirugía cardiaca, elevando estancia, institucionalización, deterioro cognitivo y mortalidad al año. Más del 50–70 % corresponde al fenotipo hipoactivo (somnolencia, apatía e inatención silenciosa), que pasa inadvertido sin tamizaje por turno con 3D-CAM, CAM o CAM-ICU.",
                            "Surge de la interacción entre vulnerabilidad basal (edad >70 años, deterioro cognitivo, fragilidad, déficit sensorial) y disparadores orgánicos potencialmente letales. Siempre debe descartarse hipoxemia, hipotensión/MINS, sepsis oculta, hipoglucemia, hiponatremia, globo vesical, impactación fecal, dolor mal controlado, abstinencia alcohólica y fármacos delirogénicos (benzodiacepinas, anticolinérgicos, antihistamínicos H1, meperidina y metoclopramida).",
                            "La única intervención con evidencia nivel A para reducir delirium en 30–40 % es el paquete multicomponente no farmacológico (HELP / ESAIC 2024): reorientación y relojes visibles, lentes y audífonos desde recuperación, cuidado del ciclo sueño-vigilia sin interrupciones nocturnas innecesarias, hidratación y movilización tempranas, retiro diario de sondas/catéteres y analgesia ahorradora de opioides.",
                            "Ningún fármaco profiláctico (haloperidol, dexmedetomidina rutinaria en piso o inhibidores de colinesterasa) previene el delirium ni acorta su duración. Haloperidol (0.25–0.5 mg) o quetiapina a dosis mínimas se reservan exclusivamente para agitación hiperactiva peligrosa con riesgo de daño o retiro de dispositivos críticos, vigilando QTc, evitándolos en Parkinson o cuerpos de Lewy y proscribiendo benzodiacepinas salvo abstinencia.",
                        ],
                    },
                    {
                        "titulo": "4. Lesión renal aguda posoperatoria (LRA-PO)",
                        "rotulos": [
                            "Definición KDIGO e hipotensión intraoperatoria",
                            "Abordaje diagnóstico: globo vesical y sedimento",
                            "Paquete de nefroprotección KDIGO y fluidoterapia",
                            "Manejo de complicaciones e indicaciones de diálisis",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-complicaciones-postop",
                            "Protocolo integral de diagnóstico diferencial y paquete KDIGO para lesión renal aguda posoperatoria.",
                        ),
                        "puntos": [
                            "La LRA posoperatoria (criterios KDIGO: ascenso de creatinina >=0.3 mg/dL en 48 horas, >=1.5 veces el basal en 7 días o diuresis <0.5 mL/kg/h durante >=6 horas) ocurre en 5–15 % de las cirugías no cardiacas mayores y hasta en 30 % de las cirugías cardiacas o vasculares aórticas, multiplicando enfermedad renal crónica y mortalidad. Su causa principal es hipoperfusión renal —especialmente episodios incluso breves (>5–10 minutos) de PAM intraoperatoria <65 mmHg— potenciada por hipovolemia, congestión venosa, sepsis, rabdomiólisis, síndrome compartimental abdominal y nefrotóxicos.",
                            "La evaluación al pie de la cama inicia verificando permeabilidad de la sonda Foley o realizando ultrasonido vesical portátil para excluir globo vesical (muy frecuente tras anestesia neuroaxial u opioides). Luego revisa la hoja anestésica buscando hipotensión y sangrado, estima la volemia dinámicamente (POCUS de VCI/pulmón y elevación pasiva de piernas) y analiza el sedimento urinario microscópico para diferenciar lesión prerrenal funcional de necrosis tubular aguda (cilindros granulosos marrón lodoso) o nefritis intersticial aguda.",
                            "El paquete KDIGO frena la progresión a estadios 2–3: sostener PAM >=65 mmHg (>=70–75 en hipertensos crónicos), reanimar con cristaloides balanceados evitando exceso de NaCl 0.9 % (vasoconstricción hiperclorémica), mantener glucemia 140–180 mg/dL y suspender AINEs, IECA/ARA-II, aminoglucósidos, contraste innecesario y la combinación sinérgicamente nefrotóxica de vancomicina más piperacilina-tazobactam.",
                            "La furosemida NO previene ni cura la LRA y empeora la hipovolemia; se limita a sobrecarga hídrica y a la prueba de estrés con furosemida (1–1.5 mg/kg IV en estadio 1–2 euvolémico: diuresis <200 mL en 2 h predice estadio 3/diálisis). La diálisis urgente sigue la regla AEIOU: acidosis grave, hiperkalemia refractaria, intoxicación dializable, edema pulmonar resistente o uremia sintomática.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 68 años día 2 pos-aneurisma aórtico; creatinina sube de 1.1 a 2.3 mg/dL, diuresis 20 mL/h sin globo vesical, cilindros granulosos, PA 102/64 mmHg, recibe ketorolaco, lisinopril y vancomicina + piperacilina-tazobactam. ¿Cuatro acciones inmediatas?",
                            "respuesta": "1) Suspender ketorolaco y lisinopril; 2) cambiar piperacilina-tazobactam por cefepime o meropenem evitando nefrotoxicidad sinérgica con vancomicina; 3) optimizar PAM >=65–70 mmHg con cristaloides balanceados guiados; 4) vigilar K+/bicarbonato y ajustar dosis renales.",
                        },
                    },
                    {
                        "titulo": "5. Íleo posoperatorio, síndrome de Ogilvie y fiebre posquirúrgica",
                        "rotulos": [
                            "Íleo prolongado frente a obstrucción mecánica temprana",
                            "Medidas multimodales ERAS, electrolitos y alvimopán",
                            "Pseudoobstrucción colónica (Ogilvie) y neostigmina",
                            "Abordaje racional de la fiebre posoperatoria",
                        ],
                        "puntos": [
                            "El íleo posoperatorio es la inhibición transitoria de la motilidad intestinal por reflejos simpáticos, inflamación visceral y receptores µ-opioides entéricos. Si la distensión, intolerancia oral y ausencia de gases duran >4–5 días (íleo prolongado), o hay dolor cólico severo, fiebre, leucocitosis o peritonismo, debe solicitarse TC abdominal contrastada para descartar obstrucción mecánica, hematoma o fuga anastomótica.",
                            "El íleo no complicado se trata de forma conservadora: sonda nasogástrica solo ante vómito persistente o gran distensión gástrica, corrección estricta de K+, Mg2+ y fósforo, fluidoterapia moderada sin edema intestinal, deambulación precoz y analgesia ahorradora de opioides. Goma de mascar y alvimopán (antagonista periférico µ-opioide en cirugía colorrectal) aceleran la recuperación; metoclopramida y eritromicina carecen de beneficio consistente.",
                            "El síndrome de Ogilvie o pseudoobstrucción colónica aguda consiste en dilatación masiva del colon (especialmente ciego y colon derecho) sin obstrucción mecánica, frecuente tras cirugía ortopédica, cesárea, cirugía cardiaca o sepsis; un diámetro cecal >=12 cm conlleva alto riesgo de isquemia y perforación. Tras descartar obstrucción e isquemia con TC abdominal y fallar 24–48 horas de manejo conservador (ayuno, reposición de K+/Mg2+, retiro de opioides/anticolinérgicos y sonda rectal), se administra neostigmina 2 mg IV lenta en 3–5 minutos bajo monitorización ECG continua y atropina lista al pie de cama, pasando a descompresión colonoscópica si fracasa o está contraindicada.",
                            "La fiebre en las primeras 48 horas posoperatorias suele deberse a liberación no infecciosa de IL-6 por trauma tisular y NO justifica cultivos ni antibióticos automáticos en un paciente estable, pero sí obliga a descartar emergencias letales precoces: infección necrotizante de herida (S. pyogenes o Clostridium), fuga anastomótica temprana, neumonía por aspiración, reacción transfusional o hipertermia maligna. A partir del día 3–5 deben investigarse activamente infección de sitio quirúrgico, colección intraabdominal, neumonía nosocomial, CAUTI, bacteriemia asociada a catéter, Clostridioides difficile, fiebre medicamentosa y TVP/TEP.",
                        ],
                    },
                    {
                        "titulo": "6. Fibrilación auricular posoperatoria, hiperglucemia y transición al egreso",
                        "rotulos": [
                            "Fibrilación auricular posoperatoria (FAPO) y control",
                            "Anticoagulación y vigilancia a largo plazo de FAPO",
                            "Hiperglucemia hospitalaria y CAD euglucémica posop",
                            "Tromboprofilaxis extendida y conciliación al alta",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Manejo integrado de fibrilación auricular posoperatoria (FAPO), prevención de complicaciones tardías y conciliación terapéutica segura.",
                        ),
                        "puntos": [
                            "La fibrilación auricular posoperatoria (FAPO) alcanza su pico entre días 2 y 4 tras cirugía cardiotorácica (20–50 %) o abdominal/vascular (5–15 %). Antes de antiarrítmicos corrige gatillos (K+ >4.0 mEq/L, Mg2+ >2.0 mg/dL, hipoxemia, sepsis, sangrado o TEP); en pacientes estables el control de frecuencia con betabloqueador o BCC no dihidropiridínico equivale al control de ritmo, reservando cardioversión eléctrica para inestabilidad.",
                            "La FAPO no es un evento benigno: cuadruplica la recurrencia de FA y eleva el riesgo de EVC a largo plazo. Las guías AHA/ACC 2024 recomiendan anticoagular si persiste >48 h (o recurre) con CHA2DS2-VASc alto (>=2 varones, >=3 mujeres) una vez asegurada la hemostasia, con reevaluación y monitoreo ambulatorio del ritmo a los 30–90 días.",
                            "La hiperglucemia >180 mg/dL incrementa infección quirúrgica, LRA y muerte; la meta segura es 140–180 mg/dL con insulina basal-bolo o basal-corrección, proscribiendo la escala móvil aislada. Ante acidosis metabólica con brecha aniónica elevada, náuseas o taquipnea en usuarios recientes de iSGLT2, solicita beta-hidroxibutirato sérico de inmediato para descartar CAD euglucémica aunque la glucemia sea <200 mg/dL.",
                            "Una transición de cuidados segura evita reingresos: iniciar tromboprofilaxis farmacológica a las 12–24 h sin sangrado y extenderla 28 días tras cirugía oncológica abdominopélvica u ortopédica mayor, junto con conciliación estructurada para reiniciar oportunamente IECA/ARA-II, estatinas, anticoagulantes y fármacos crónicos una vez resueltos LRA y riesgo hemorrágico.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz diagnóstica y terapéutica de complicaciones médicas posoperatorias",
                    "columnas": ["Complicación posoperatoria", "Criterio diagnóstico / Alarma", "Acción terapéutica prioritaria R3"],
                    "filas": [
                        ["MINS / IAM posoperatorio", "Troponina hs aguda >p99 isquémica (>80 % silente)", "Corregir gatillos + AAS + estatina; considerar dabigatrán 110 mg c/12 h (MANAGE)"],
                        ["Falla respiratoria", "Hipoxemia, líneas B o consolidación en POCUS", "Analgesia multimodal, movilización, VMNI/CNAF; descartar TEP y neumonía"],
                        ["Delirium posoperatorio", "CAM / 3D-CAM positivo (hipoactivo >50 %)", "Descartar causa orgánica + paquete HELP; antipsicótico solo si agitación peligrosa"],
                        ["LRA posoperatoria", "Cr +0.3 en 48 h o >=1.5× basal (KDIGO)", "Descartar globo vesical, PAM >=65, cristaloides balanceados, suspender nefrotóxicos"],
                        ["Íleo / Síndrome Ogilvie", "Distensión >4–5 d / ciego >=12 cm sin obstrucción", "Corregir K+/Mg2+, TC si alarma; en Ogilvie refractario neostigmina 2 mg IV + ECG"],
                        ["FAPO (días 2–4)", "FA nueva tras cirugía mayor o torácica", "K+ >4.0, Mg2+ >2.0, descartar sepsis/TEP, BB/BCC; anticoagular si >48 h y riesgo alto"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir la vigilancia con troponina posoperatoria en pacientes de alto riesgo asumiendo que la ausencia de dolor torácico excluye infarto posoperatorio.",
                    "Administrar benzodiacepinas o anticolinérgicos para 'calmar' un delirium posoperatorio sin descartar hipoxemia, sepsis o retención urinaria.",
                    "Indicar bolos de furosemida para 'estimular el riñón' en un paciente posoperado oligúrico e hipovolémico con LRA prerrenal.",
                    "Mantener la combinación de vancomicina más piperacilina-tazobactam junto con AINEs en un paciente con elevación incipiente de creatinina.",
                    "Administrar neostigmina en síndrome de Ogilvie sin haber descartado obstrucción mecánica/perforación con TC ni disponer de monitor ECG y atropina al pie de cama.",
                ],
                "perlas": [
                    "Más del 80 % de los MINS cursan sin angina por la analgesia posoperatoria; vigilar troponina en grupos de alto riesgo salva vidas.",
                    "El ensayo MANAGE demostró que dabigatrán 110 mg c/12 h reduce eventos vasculares mayores en MINS sin elevar hemorragia letal.",
                    "La prueba de estrés con furosemida no cura la LRA, pero diuresis <200 mL en 2 h predice progresión a estadio 3 y diálisis.",
                    "El fenotipo hipoactivo del delirium es el más común y letal porque pasa inadvertido sin tamizaje diario con CAM.",
                    "Ante fiebre <48 h en paciente estable evita antibióticos reflejos, pero explora siempre la herida para descartar fascitis necrotizante.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al tercer tema del Bloque 4. Las complicaciones médicas posoperatorias representan el verdadero campo donde el internista hospitalista reduce la 'falla en el rescate' y transforma la mortalidad quirúrgica a 30 días.",
                "puentes": [
                    "Comenzaremos con MINS e infarto posoperatorio, explicando por qué más del 80 % son silentes y cómo aplicar la evidencia de VISION y MANAGE.",
                    "Después abordaremos la falla respiratoria posquirúrgica, el valor del POCUS pulmonar y el uso temprano de ventilación no invasiva y CNAF.",
                    "Pasaremos luego al delirium posoperatorio, enfatizando la detección del fenotipo hipoactivo y la superioridad del paquete no farmacológico HELP.",
                    "En la cuarta sección revisaremos la lesión renal aguda posoperatoria bajo criterios KDIGO, nefroprotección práctica y prueba de estrés con furosemida.",
                    "Continuaremos con el manejo racional del íleo prolongado, el síndrome de Ogilvie con neostigmina y la interpretación moderna de la fiebre posquirúrgica.",
                    "Cerraremos con la fibrilación auricular posoperatoria, la cetoacidosis euglucémica por iSGLT2 y la conciliación segura al egreso hospitalario.",
                ],
                "cierre": "Anticipar MINS, proteger al riñón y al cerebro envejecido, y reaccionar con criterio fisiopatológico ante la hipoxemia, la distensión y la arritmia posoperatoria define al internista consultor de excelencia.",
            },
            "tarjetas": [
                card("¿Qué porcentaje aproximado de episodios de lesión miocárdica tras cirugía no cardiaca (MINS) cursan sin síntomas isquémicos y por qué?", "Más del 80 % son silentes debido a la analgesia multimodal, opioides y sedación posoperatoria, por lo que solo se detectan con vigilancia de troponina."),
                card("¿Qué demostró el ensayo clínico MANAGE respecto al tratamiento antitrombótico en pacientes diagnosticados con MINS?", "Que dabigatrán 110 mg cada 12 horas (iniciado tras asegurar hemostasia) reduce eventos vasculares mayores sin aumentar hemorragia mortal o en órgano crítico."),
                card("¿A qué pacientes recomiendan las guías AHA/ACC 2024 y ESC 2022 realizar vigilancia seriada de troponina posoperatoria (días 1 y 2)?", "A pacientes >=65 años o >=45 años con enfermedad cardiovascular aterosclerótica conocida sometidos a cirugía no cardiaca de riesgo intermedio o alto."),
                card("¿Qué beneficio aporta la ventilación no invasiva (CPAP/BiPAP) o CNAF en insuficiencia respiratoria hipoxémica posoperatoria sin contraindicaciones?", "Reduce significativamente la necesidad de reintubación endotraqueal, la neumonía asociada y la estancia en cuidados intensivos."),
                card("¿Cuál es el fenotipo clínico más frecuente y de peor pronóstico del delirium posoperatorio y con qué herramienta se detecta?", "El fenotipo hipoactivo (>50–70 % de los casos), que pasa inadvertido sin tamizaje activo por turno con CAM, 3D-CAM o CAM-ICU."),
                card("¿Cuál es la única indicación justificada para administrar un antipsicótico en el delirium posoperatorio y qué debe vigilarse?", "Agitación hiperactiva grave con riesgo de autolesión o retiro de dispositivos vitales tras descartar causas orgánicas; usar dosis mínimas vigilando intervalo QTc."),
                card("¿Qué umbral de presión arterial media (PAM) intra y posoperatoria se asocia fuertemente con incremento de LRA y MINS?", "Episodios incluso breves (>5–10 minutos) de presión arterial media (PAM) por debajo de 65 mmHg."),
                card("¿Qué es la prueba de estrés con furosemida en lesión renal aguda estadio 1–2 euvolémica y qué indica una diuresis <200 mL en 2 horas?", "Administrar 1–1.5 mg/kg IV de furosemida; una diuresis <200 mL en 2 horas indica lesión tubular severa y predice progresión a estadio 3 y necesidad de diálisis."),
                card("¿Qué combinación antibiótica empírica hospitalaria debe evitarse en pacientes con riesgo de LRA posoperatoria por nefrotoxicidad sinérgica?", "Vancomicina combinada con piperacilina-tazobactam (sustituir piperacilina-tazobactam por cefepime o meropenem cuando proceda)."),
                card("¿Qué diámetro cecal en el síndrome de Ogilvie marca riesgo crítico de perforación y cuál es el tratamiento farmacológico de rescate?", "Un diámetro cecal >=12 cm; tras descartar obstrucción mecánica con TC y falla conservadora 24–48 h, administrar neostigmina 2 mg IV lenta con ECG y atropina lista."),
                card("¿Cuál es el mecanismo del alvimopán en la prevención y manejo del íleo tras cirugía colorrectal?", "Es un antagonista periférico selectivo de receptores µ-opioides que bloquea el efecto paralizante intestinal de los opioides sin revertir la analgesia central."),
                card("¿Qué tres hallazgos obligan a descartar cetoacidosis diabética euglucémica en el posoperatorio aunque la glucemia sea <200 mg/dL?", "Antecedente reciente de inhibidor de SGLT2 (empagliflozina/dapagliflozina), acidosis metabólica con brecha aniónica elevada y beta-hidroxibutirato sérico alto."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 73 años con hipertensión y enfermedad arterial periférica se somete a resección de aneurisma aórtico abdominal. En el día 1 posoperatorio no refiere dolor torácico ni disnea, pero el tamizaje rutinario muestra troponina I de alta sensibilidad de 210 ng/L (basal preoperatorio 14 ng/L), PA 112/70 mmHg, FC 98 lpm, Hb 9.8 g/dL y ECG sin elevación del ST. No hay sepsis ni TEP. ¿Cuál es el diagnóstico y conducta inicial?",
                    [
                        "Elevación fisiológica esperada por trauma abdominal sin implicación pronóstica",
                        "Lesión miocárdica tras cirugía no cardiaca (MINS); optimizar hemodinamia/frecuencia, iniciar aspirina y estatina de alta intensidad y valorar dabigatrán 110 mg c/12 h (MANAGE) tras asegurar hemostasia",
                        "Trombólisis sistémica inmediata con tenecteplasa por infarto silencioso",
                        "Coronariografía emergente en menos de 90 minutos obligatoria pese a estar estable y sin elevación del ST",
                    ],
                    1,
                    "El paciente cumple criterios exactos de MINS (elevación isquémica aguda de troponina en los primeros 30 días posoperatorios), con alta mortalidad a 30 días que se reduce con prevención secundaria intensiva y consideración de dabigatrán según MANAGE.",
                ),
                preg(
                    "Una mujer de 79 años operada hace 36 horas de fractura de cadera permanece callada, somnolienta, incapaz de recitar los meses del año hacia atrás y con atención fluctuante respecto al día previo. Sus familiares dicen que 'solo está cansada'. Tiene SpO2 90 % aire ambiente y globo vesical de 650 mL al ultrasonido. ¿Cuál es el manejo correcto?",
                    [
                        "Administrar lorazepam 1 mg IV para facilitar el descanso nocturno",
                        "Iniciar haloperidol 5 mg IM cada 6 horas de manera profiláctica",
                        "Reconocer delirium posoperatorio hipoactivo (CAM+), corregir hipoxemia y drenar la retención urinaria, revisar fármacos delirogénicos e implementar medidas no farmacológicas HELP",
                        "Solicitar resonancia magnética cerebral urgente antes de corregir oxigenación o drenar la vejiga",
                    ],
                    2,
                    "El delirium hipoactivo suele ser manifestación de precipitantes reversibles como hipoxia y retención urinaria; corregirlos e instaurar el paquete HELP es prioritario, evitando benzodiacepinas y antipsicóticos innecesarios.",
                ),
                preg(
                    "Un paciente de 66 años sometido a colectomía hace 48 horas presenta creatinina que subió de 0.9 a 1.8 mg/dL y diuresis de 18 mL/h en las últimas 6 horas. El ultrasonido vesical descarta retención urinaria, el POCUS pulmonar muestra líneas A bilaterales con VCI colapsable >50 %, y recibe en su hoja de indicaciones ketorolaco IV, enalapril, vancomicina y piperacilina-tazobactam. ¿Cuál intervención es PRIORITARIA?",
                    [
                        "Administrar furosemida 80 mg IV en bolo para forzar la diuresis y mantener el ketorolaco",
                        "Infundir cristaloides balanceados guiados por respuesta a volumen, suspender ketorolaco y enalapril, y sustituir piperacilina-tazobactam por cefepime si requiere cobertura antipseudomónica",
                        "Iniciar hemodiálisis de emergencia de inmediato aunque el potasio sea 4.4 mEq/L y el bicarbonato 21 mEq/L",
                        "Administrar dopamina a dosis bajas ('dosis renal') durante 48 horas",
                    ],
                    1,
                    "Presenta LRA posoperatoria con hipovolemia y exposición a múltiples nefrotóxicos; la reanimación con cristaloides balanceados y el retiro inmediato de AINEs, IECA y vancomicina+pip-tazo constituyen el núcleo del paquete KDIGO.",
                ),
                preg(
                    "Un varón de 75 años en el cuarto día tras reemplazo total de rodilla tratado con opioides presenta distensión abdominal masiva indolora, ruidos hidroaéreos disminuidos y ausencia de canalización de gases. La TC abdominal descarta obstrucción mecánica y perforación, pero muestra dilatación del ciego de 12.8 cm. Tras 24 horas de ayuno, corrección de K+/Mg2+ y suspensión de opioides el ciego mide 13.2 cm sin peritonismo. ¿Cuál es el siguiente paso terapéutico de elección?",
                    [
                        "Administrar neostigmina 2 mg IV lenta en 3–5 minutos bajo monitorización electrocardiográfica continua con atropina disponible al pie de cama",
                        "Indicar laparotomía exploradora inmediata con hemicolectomía derecha de primera intención",
                        "Iniciar morfina IV para aliviar la distensión y administrar loperamida",
                        "Dar dieta líquida completa y metoclopramida oral por 5 días más",
                    ],
                    0,
                    "En síndrome de Ogilvie con ciego >=12 cm refractario a manejo conservador y sin isquemia/perforación en la TC, la neostigmina IV monitorizada logra descompresión rápida en >80 % de los casos.",
                ),
                preg(
                    "Un paciente de 70 años en el tercer día tras lobectomía pulmonar desarrolla fibrilación auricular de inicio reciente a 138 lpm, PA 124/76 mmHg, SpO2 95 % con puntas nasales, potasio 3.3 mEq/L y magnesio 1.5 mg/dL. ¿Cuál es la secuencia terapéutica más apropiada?",
                    [
                        "Cardioversión eléctrica sincronizada inmediata de 200 J sin corregir electrolitos",
                        "No intervenir porque la FAPO desaparece sola y nunca conlleva riesgo embólico a futuro",
                        "Descartar sepsis/TEP/sangrado, reponer potasio (>4.0 mEq/L) y magnesio (>2.0 mg/dL), controlar la frecuencia con betabloqueador IV/VO y valorar anticoagulación si la FA supera 48 horas con CHA2DS2-VASc alto",
                        "Iniciar flecainida oral a dosis plenas antes de verificar enfermedad estructural cardiaca",
                    ],
                    2,
                    "El manejo de FAPO estable inicia corrigiendo electrolitos y gatillos junto con control de frecuencia (BB/BCC), y evalúa anticoagulación si persiste >48 h en pacientes con alto riesgo tromboembólico.",
                ),
                preg(
                    "Un varón de 59 años con DM2 usuario de empagliflozina (que olvidó suspender antes de una colecistectomía urgente) desarrolla a las 24 horas posoperatorias taquipnea de 28 rpm, náuseas y malestar general. Su glucemia capilar es de 162 mg/dL, pH arterial 7.24, HCO3 11 mEq/L, Na+ 138, Cl- 103 y lactato 1.4 mmol/L. ¿Qué estudio confirma el diagnóstico y cuál es el manejo?",
                    [
                        "Descartar cetoacidosis porque la glucemia es <200 mg/dL y tratar solo con antieméticos",
                        "Solicitar beta-hidroxibutirato sérico para confirmar cetoacidosis diabética euglucémica inducida por iSGLT2 e iniciar cristaloides, insulina IV, dextrosa temprana y potasio",
                        "Administrar bicarbonato de sodio IV exclusivamente sin insulina para no causar hipoglucemia",
                        "Reiniciar empagliflozina al día siguiente porque el lactato está normal",
                    ],
                    1,
                    "Los iSGLT2 causan CAD euglucémica perioperatoria (acidosis AG elevada con lactato normal y glucemia <200 mg/dL); requiere insulina IV junto con infusión simultánea de dextrosa para frenar la cetogénesis.",
                ),
                preg(
                    "Una paciente de 62 años a las 20 horas de una histerectomía abdominal presenta fiebre de 39.2 °C, FC 126 lpm, PA 86/54 mmHg, dolor desproporcionado en la incisión con eritema rápidamente progresivo, edema tenso y ampollas violáceas. ¿Cuál es la interpretación correcta?",
                    [
                        "Fiebre inflamatoria benigna de las primeras 48 horas por IL-6; indicar únicamente paracetamol",
                        "Atelectasia basal fisiológica; iniciar espirometría incentiva y revalorar mañana",
                        "Infección urinaria por sonda Foley; retirar sonda y esperar urocultivo 72 horas",
                        "Sospecha de infección necrotizante precoz de sitio quirúrgico (ej. S. pyogenes o Clostridium): iniciar antibióticos de amplio espectro + clindamicina y activar reexploración/desbridamiento quirúrgico inmediato",
                    ],
                    3,
                    "Aunque la fiebre precoz (<48 h) suele ser no infecciosa en pacientes estables, la inestabilidad hemodinámica con dolor desproporcionado y ampollas obliga a actuar de inmediato ante fascitis necrotizante.",
                ),
                preg(
                    "Un paciente de 69 años operado hace 36 horas de bypass gástrico presenta hipoxemia progresiva (SpO2 86 % con mascarilla simple), FR 28 rpm, sin hipotensión, con crepitantes bibasales y atelectasias en la radiografía sin neumotórax ni fuga clínica. ¿Qué medida terapéutica ha demostrado reducir la necesidad de reintubación en insuficiencia respiratoria hipoxémica posoperatoria?",
                    [
                        "Aplicación temprana de soporte respiratorio no invasivo (CNAF o CPAP/VMNI con presiones vigiladas) junto con analgesia ahorradora de opioides y fisioterapia respiratoria",
                        "Sedación profunda con midazolam IV para reducir la frecuencia respiratoria",
                        "Reposo estricto en decúbito supino plano durante 72 horas",
                        "Colocación de sonda nasogástrica profiláctica rutinaria en todos los pacientes",
                    ],
                    0,
                    "Tanto la CNAF como la VMNI/CPAP precoz (evaluando seguridad de suturas digestivas) reducen el trabajo respiratorio, reclutan atelectasias y disminuyen reintubación en el posoperatorio.",
                ),
            ],
            "caso": {
                "titulo": "Piso de cirugía día 2: el paciente con deterioro silencioso multisistémico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te interconsultan a las 48 horas de una hemicolectomía derecha por cáncer en un varón de 74 años con hipertensión y cardiopatía isquémica antigua. No refiere dolor torácico porque tiene analgesia epidural, pero la troponina I de alta sensibilidad de vigilancia subió de 11 ng/L (preoperatorio) a 185 ng/L, con depresión del ST de 1.5 mm en V4–V6, PA 106/64 mmHg, FC 104 lpm, Hb 9.5 g/dL y drenaje serohemático escaso. ¿Cuál es tu conducta inicial?",
                        "opciones": [
                            {"t": "Descartar evento cardiaco por ausencia de angina y no modificar órdenes médicas", "ok": False, "ir": "n1", "fb": "Error de rescate: más del 80 % de los MINS cursan sin angina; ignorar una troponina en ascenso agudo cuadruplica la mortalidad a 30 días."},
                            {"t": "Diagnosticar MINS/IAMSEST posoperatorio, descartar sepsis/TEP, corregir taquicardia e hipoperfusión, iniciar aspirina y estatina de alta intensidad en acuerdo con cirugía, y solicitar ecocardiograma", "ok": True, "ir": "n2", "fb": "Manejo de excelencia: actuaste de inmediato sobre una isquemia posoperatoria silente y estableciste prevención secundaria segura."},
                            {"t": "Administrar trombólisis IV con alteplasa de emergencia pese a cirugía abdominal mayor hace 48 horas", "ok": False, "ir": "n1", "fb": "Contraindicación absoluta: la cirugía mayor reciente contraindica trombólisis sistémica y además no existe elevación del ST."},
                        ],
                    },
                    "n2": {
                        "texto": "Esa misma tarde notas que su creatinina aumentó de 1.0 a 1.9 mg/dL y su diuresis cayó a 15 mL/h en las últimas 6 horas. El ultrasonido vesical muestra vejiga vacía (sonda permeable), el POCUS muestra VCI colapsable sin líneas B pulmonares, y en sus indicaciones figuran ketorolaco 30 mg IV c/8 h, losartán 50 mg y vancomicina + piperacilina-tazobactam por febrícula aislada del día 1. ¿Qué modificas de inmediato?",
                        "opciones": [
                            {"t": "Mantener todo igual y administrar un bolo de 80 mg IV de furosemida para forzar la diuresis", "ok": False, "ir": "n2", "fb": "Iatrogénico: el paciente está hipovolémico (VCI colapsable); la furosemida agravará la isquemia renal y la LRA."},
                            {"t": "Suspender ketorolaco y losartán, retirar o sustituir piperacilina-tazobactam (nefrotoxicidad sinérgica con vancomicina), reanimar con cristaloides balanceados guiados y vigilar PAM >=65 mmHg", "ok": True, "ir": "n3", "fb": "Aplicación impecable del paquete KDIGO: eliminaste simultáneamente la hipoperfusión y los nefrotóxicos evitables."},
                            {"t": "Iniciar hemodiálisis de emergencia antes de suspender los nefrotóxicos o reponer volumen", "ok": False, "ir": "n2", "fb": "Prematuro: no presenta criterios AEIOU refractarios y su LRA tiene componentes prerrenales y farmacológicos claramente reversibles."},
                        ],
                    },
                    "n3": {
                        "texto": "Al tercer día mejora la diuresis y se estabiliza la troponina, pero esa noche la enfermera te avisa que el paciente está desorientado, hipoactivo por momentos y luego inquieto intentando levantarse, con CAM positivo y distensión abdominal moderada sin peritonismo ni vómito, con K+ 3.1 mEq/L y Mg2+ 1.4 mg/dL. ¿Cuál es el plan integral correcto?",
                        "opciones": [
                            {"t": "Indicar diazepam 5 mg IV cada 8 horas para controlar la inquietud nocturna y colocar sonda nasogástrica de rutina", "ok": False, "ir": "n3", "fb": "Empeora ambos cuadros: las benzodiacepinas disparan el delirium posoperatorio y la SNG rutinaria sin vómito ni distensión severa aumenta neumonía."},
                            {"t": "Descartar hipoxemia/hipoglucemia/infección, reponer K+ y Mg2+ para el íleo, implementar paquete HELP (reorientación, lentes/audífonos, retiro de sondas innecesarias, ciclo de sueño) y ahorrar opioides sin usar benzodiacepinas", "ok": True, "ir": "fin", "fb": "Resolución integral: trataste los precipitantes metabólicos del delirium y del íleo y aplicaste medidas multicomponentes con evidencia nivel A."},
                            {"t": "Prescribir metoclopramida IV a dosis altas y difenhidramina nocturna para dormir", "ok": False, "ir": "n3", "fb": "Contraproducente: difenhidramina es fuertemente anticolinérgica y agrava tanto el delirium como el íleo posoperatorio."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Rescate posoperatorio sobresaliente. Detectaste un MINS silente, revertiste una LRA multifactorial con el paquete KDIGO y controlaste delirium e íleo sin caer en la cascada iatrogénica de fármacos delirogénicos.",
                    },
                },
            },
            "guias": [
                {"nombre": "Thompson A et al. — 2024 AHA/ACC Guideline for Perioperative Cardiovascular Management for Noncardiac Surgery", "anio": 2024, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001285"},
                {"nombre": "Ruetzler K et al. — Diagnosis and Management of Patients With Myocardial Injury After Noncardiac Surgery: AHA Scientific Statement", "anio": 2021, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001024"},
                {"nombre": "Aldecoa C et al. — ESAIC Evidence-Based and Consensus-Based Guideline on Postoperative Delirium in Adult Patients (Update)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/37599617/"},
                {"nombre": "Prowle JR et al. — Perioperative Quality Initiative (POQI) Consensus Statement on Postoperative Acute Kidney Injury", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33752855/"},
                {"nombre": "Gustafsson UO et al. — Guidelines for Perioperative Care in Elective Colorectal Surgery: ERAS Society Recommendations", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30426190/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 4: Toxicología clínica para el internista
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b4-toxicologia-clinica",
            "numero": 4,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Toxicología clínica para el internista",
            "subtitulo": "Toxíndromes, intoxicaciones por medicamentos (paracetamol, salicilatos, antidepresivos, betabloqueadores, calcioantagonistas) y drogas de abuso",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Toxíndromes autonómicos, nomograma de paracetamol y NAC, salicilatos/ATC, HIET en BB/BCC y fomepizol en alcoholes tóxicos",
            "preguntaInicial": "Un varón de 46 años llega a urgencias agitado, taquipneico y con tinnitus tras una sobredosis mixta desconocida; su gasometría muestra pH 7.42, PaCO2 19 mmHg, HCO3 12 mEq/L, brecha aniónica 24 y el ECG exhibe QRS de 136 ms con onda R terminal de 4 mm en aVR: ¿qué dos intoxicaciones coexisten y qué error en el manejo de la vía aérea podría provocar paro cardiaco inmediato?",
            "resumen": {
                "intro": "La toxicología clínica exige razonamiento rápido por patrones fisiológicos, pues la historia suele ser incompleta y los paneles urinarios rara vez cambian la conducta inicial. El internista R3 debe reconocer toxíndromes al pie de la cama, interpretar ECG y brechas aniónica/osmolar como biomarcadores de urgencia, y administrar sin demora N-acetilcisteína, bicarbonato de sodio, insulina a altas dosis euglucémica y fomepizol.",
                "secciones": [
                    {
                        "titulo": "1. Abordaje inicial del intoxicado, descontaminación y eliminación extracorpórea",
                        "rotulos": [
                            "ABCDE dirigido y riesgos del flumazenil empírico",
                            "Laboratorios clave: ECG, AG, brecha osmolar y niveles",
                            "Descontaminación racional: carbón activado y PEG",
                            "Eliminación mejorada y criterios EXTRIP de diálisis",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-toxicologia",
                            "Resumen operativo de toxicología clínica hospitalaria: toxíndromes, paracetamol, salicilatos, ATC, BB/BCC y alcoholes tóxicos.",
                        ),
                        "puntos": [
                            "La máxima toxicológica es tratar primero al paciente y sus signos vitales antes que al veneno: asegurar la vía aérea ante pérdida de reflejos protectores o hipoventilación, corregir hipoglucemia inmediatamente tras administrar tiamina en desnutridos o alcohólicos, y titular naloxona únicamente si existe depresión respiratoria. El flumazenil empírico está prácticamente proscrito en sobredosis desconocidas o mixtas porque desenmascara convulsiones intratables en coingesta de antidepresivos tricíclicos y precipita estatus epiléptico en usuarios crónicos de benzodiacepinas.",
                            "La evaluación paraclínica de alto rendimiento en toda intoxicación intencional incluye electrocardiograma de 12 derivaciones seriado (evaluando bloqueo de canales rápidos de Na+ [QRS >100 ms] y canales de K+ [QTc >500 ms]), gasometría con lactato, electrolitos con brecha aniónica, brecha osmolar medida frente a calculada (>10–15 mOsm/kg sugiere alcoholes tóxicos antes de metabolizarse), prueba de embarazo y concentraciones séricas OBLIGATORIAS de paracetamol y salicilatos debido a su toxicidad inicial silente; el tamizaje urinario tiene múltiples falsos positivos y negativos.",
                            "La descontaminación gastrointestinal ya no se realiza de rutina: el lavado gástrico casi se abandonó por alto riesgo de broncoaspiración y perforación, y la ipecacuana está contraindicada. El carbón activado dosis única (1 g/kg VO, máximo 50–100 g) aplica en ingestas potencialmente tóxicas atendidas dentro de las primeras 1–2 horas con vía aérea protegida, recordando que NO adsorbe alcoholes, litio, hierro, metales pesados ni cáusticos; la irrigación intestinal total con polietilenglicol (PEG) se reserva para body-packers, hierro o fármacos de liberación prolongada como litio o verapamilo.",
                            "La eliminación mejorada tiene indicaciones precisas: carbón activado en dosis múltiples (MDAC) acelera depuración de carbamazepina, dapsona, fenobarbital, quinina y teofilina; la alcalinización urinaria atrapa iones en salicilatos y fenobarbital; y la hemodiálisis según consensos EXTRIP trata intoxicaciones graves por metanol, etilenglicol, litio, salicilatos, valproato, metformina con acidosis láctica grave y teofilina.",
                        ],
                    },
                    {
                        "titulo": "2. Toxíndromes clásicos: reconocimiento al pie de la cama y antídotos",
                        "rotulos": [
                            "Anticolinérgico frente a simpaticomimético",
                            "Colinérgico: atropinización y oximas (2-PAM)",
                            "Opioide y sedante-hipnótico: titulación de naloxona",
                            "Serotoninérgico (Hunter) vs neuroléptico maligno",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-toxicologia-toxindromes",
                            "Tabla visual comparativa de los grandes toxíndromes clínicos (pupilas, piel, peristalsis, estado mental y antídotos de primera línea).",
                        ),
                        "puntos": [
                            "Simpaticomimético (cocaína, anfetaminas) y anticolinérgico (antihistamínicos H1, ATC, escopolamina) comparten taquicardia, midriasis, agitación, hipertensión e hipertermia. El separador al pie de la cama es sudor y abdomen: el simpaticomimético está empapado en diaforesis con peristalsis aumentada; el anticolinérgico presenta piel y axilas secas, íleo, globo vesical y delirium. Ambos reciben benzodiacepinas IV (fisostigmina solo en anticolinérgico puro con QRS normal).",
                            "El toxíndrome colinérgico (organofosforados/carbamatos) suma signos muscarínicos (DUMBELS: diarrea, urinación, miosis, broncorrea/broncoespasmo/bradicardia, emesis, lagrimeo, salivación) y nicotínicos (fasciculaciones y parálisis diafragmática). La broncorrea masiva mata primero: administrar atropina IV (1–3 mg, duplicando cada 5 min hasta secar pulmones, sin guiarse por pupilas ni FC) más pralidoxima (2-PAM) temprana para reactivar acetilcolinesterasa.",
                            "El toxíndrome opioide cursa con miosis puntiforme, depresión neurológica y bradipnea (<12 rpm). Primero ventilar con bolsa-válvula-mascarilla y titular dosis pequeñas de naloxona IV/IN (0.04–0.4 mg escalonados) buscando ventilación espontánea adecuada sin despertar bruscamente ni provocar abstinencia violenta o edema pulmonar; por su corta vida media (30–60 min), opioides largos como metadona exigen vigilancia o infusión continua.",
                            "El síndrome serotoninérgico (ISRS, IRSN, tramadol, linezolid, fentanilo, IMAO) se diagnostica por criterios de Hunter —clonus espontáneo, inducible u ocular e hiperreflexia en piernas—, inicia en horas y se trata suspendiendo agentes, benzodiacepinas, enfriamiento y ciproheptadina. El neuroléptico maligno por antidopaminérgicos evoluciona en días con rigidez en 'tubo de plomo', hiporreflexia y rabdomiólisis, tratándose con soporte, benzodiacepinas, dantroleno y bromocriptina.",
                        ],
                        "ejercicio": {
                            "pregunta": "Agricultor de 38 años llega con miosis puntiforme, sibilancias, broncorrea espumosa profusa, FC 44 lpm y fasciculaciones tras fumigar. ¿Criterio para titular atropina y segundo antídoto?",
                            "respuesta": "Titular atropina IV doblando dosis cada 5 min hasta secar secreciones bronquiales y ceder broncoespasmo (NO por pupilas), añadiendo pralidoxima (2-PAM) IV temprana para revertir efectos nicotínicos.",
                        },
                    },
                    {
                        "titulo": "3. Intoxicación por paracetamol (acetaminofén)",
                        "rotulos": [
                            "Fisiopatología de NAPQI y cuatro fases clínicas",
                            "Uso correcto del nomograma de Rumack-Matthew",
                            "Protocolos de N-acetilcisteína y extensión",
                            "Ingesta repetida y criterios de King's College",
                        ],
                        "puntos": [
                            "El paracetamol es la causa farmacológica principal de insuficiencia hepática aguda grave. Al saturarse glucuronidación y sulfatación (dosis tóxica aguda >=150 mg/kg o >=7.5–10 g, menor en desnutrición o consumo crónico de alcohol), CYP2E1 genera exceso de NAPQI que agota glutatión hepático y produce necrosis centrolobulillar (zona 3). Evoluciona en cuatro fases: 0–24 h síntomas inespecíficos o asintomático; 24–72 h elevación de AST/ALT y dolor en hipocondrio derecho; 72–96 h pico de falla hepática fulminante, coagulopatía, encefalopatía, LRA y acidosis láctica; >4 días recuperación o fallecimiento.",
                            "El nomograma de Rumack-Matthew estratifica el riesgo de hepatotoxicidad y fija la línea de tratamiento en 150 mcg/mL a las 4 horas posgestión (37.5 mcg/mL a las 12 h) bajo tres reglas estrictas: aplica ÚNICAMENTE para ingestas agudas únicas con hora conocida, exige nivel tomado entre las 4 y 24 horas posteriores (niveles antes de 4 h no descartan toxicidad), y NO es válido en ingestas supraterapéuticas repetidas, hora desconocida o coingestas con anticolinérgicos/opioides que retrasan la absorción.",
                            "La N-acetilcisteína (NAC) repone glutatión, detoxifica directamente al NAPQI y mejora la microcirculación hepática; ofrece protección casi completa administrada dentro de las primeras 8 horas y también reduce mortalidad en presentaciones tardías y falla hepática establecida. El consenso norteamericano 2023 respalda el régimen IV modificado de 2 bolsas (200 mg/kg en 4 horas seguidos de 100 mg/kg en 16 horas), con igual eficacia y marcada reducción de reacciones anafilactoides; en ingestas masivas (>300 mcg/mL a las 4 h) se duplica la infusión final y se prolonga mientras persista paracetamol detectable, AST/ALT en ascenso o INR >2.0.",
                            "En ingestas supraterapéuticas repetidas se inicia NAC si el paracetamol es detectable (>10–20 mcg/mL) o suben transaminasas sin usar nomograma. Ante falla hepática aguda contactar temprano a trasplante vigilando criterios de King's College: pH <7.30 posreanimación, O INR >6.5 + creatinina >3.4 mg/dL + encefalopatía grados III–IV (lactato >3.0–3.5 mmol/L alerta mal pronóstico).",
                        ],
                    },
                    {
                        "titulo": "4. Intoxicación por salicilatos y antidepresivos tricíclicos (ATC)",
                        "rotulos": [
                            "Salicilismo: trastorno ácido-base mixto y neuroglucopenia",
                            "Alcalinización, trampa mortal de la intubación y EXTRIP",
                            "Cardiotoxicidad por ATC: predictores ECG (QRS y aVR)",
                            "Bicarbonato de sodio y rescate en toxicidad por ATC",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-toxicologia-toxindromes",
                            "Manejo de emergencias toxicológicas críticas: salicilismo grave, bloqueo de canales de sodio por ATC e indicaciones de bicarbonato y diálisis.",
                        ),
                        "puntos": [
                            "Los salicilatos (AAS, aceite de gaulteria) estimulan el centro respiratorio produciendo alcalosis respiratoria primaria y simultáneamente desacoplan la fosforilación oxidativa causando acidosis metabólica con brecha aniónica elevada, hipertermia, tinnitus, edema pulmonar no cardiogénico y alteración mental. La neuroglucopenia (consumo cerebral acelerado de glucosa pese a glucemia sérica normal) exige administrar dextrosa ante cualquier síntoma neurológico.",
                            "El tratamiento del salicilismo se basa en la alcalinización sérica y urinaria con bicarbonato de sodio IV (bolo 1–2 mEq/kg seguido de infusión en dextrosa al 5 % buscando pH urinario de 7.5–8.0 sin superar pH sérico de 7.55), manteniendo al salicilato ionizado para frenar su entrada cerebral y acelerar excreción renal; debe corregirse agresivamente la hipokalemia porque impide alcalinizar la orina. La intubación prematura es letal porque cualquier pausa ventilatoria o hipercapnia precipita acidemia súbita, paso masivo de salicilato al SNC y paro cardiaco; según EXTRIP se indica hemodiálisis urgente si nivel >100 mg/dL (>90 en ERC), alteración mental, edema pulmonar o pH <=7.20.",
                            "Los antidepresivos tricíclicos (amitriptilina, imipramina, nortriptilina) producen mortalidad temprana por bloqueo de canales rápidos de sodio cardiacos (efecto IA), antagonismo alfa-1 adrenérgico (vasoplejía), efecto anticolinérgico y antagonismo GABA-A (convulsiones). El electrocardiograma es muy superior a los niveles séricos para predecir toxicidad grave: un QRS >100 ms predice convulsiones, un QRS >160 ms predice arritmias ventriculares malignas, y una onda R terminal >3 mm o relación R/S >0.7 en aVR confirma bloqueo de canales de sodio.",
                            "Ante QRS >100 ms, arritmia o hipotensión por ATC se dan bolos inmediatos de bicarbonato de sodio IV (1–2 mEq/kg cada 3–5 min hasta estrechar QRS + infusión hacia pH 7.50–7.55). Las convulsiones se tratan solo con benzodiacepinas (nunca fenitoína, antiarrítmicos IA/IC ni fisostigmina); ante choque o paro refractario se añaden norepinefrina y emulsión lipídica IV al 20 %.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 32 años con sobredosis de amitriptilina llega somnolienta, PA 82/48 mmHg, FC 132 lpm, QRS 148 ms y R de 5 mm en aVR. ¿Primer fármaco y pH arterial meta?",
                            "respuesta": "Bolos IV inmediatos de bicarbonato de sodio (1–2 mEq/kg) repitiendo hasta estrechar QRS + infusión buscando pH arterial 7.50–7.55, junto con líquidos y norepinefrina si persiste hipotensión.",
                        },
                    },
                    {
                        "titulo": "5. Intoxicación por betabloqueadores y bloqueadores de canales de calcio",
                        "rotulos": [
                            "Diferenciación metabólica y toxicidad particular (propranolol/sotalol)",
                            "Reanimación inicial, calcio IV y vasopresores",
                            "Glucagón y terapia de insulina a altas dosis (HIET)",
                            "Rescate refractario: azul de metileno, lípidos y VA-ECMO",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-toxicologia",
                            "Algoritmo escalonado de choque tóxico por betabloqueadores y calcioantagonistas: calcio, glucagón, HIET y terapias de rescate.",
                        ),
                        "puntos": [
                            "Betabloqueadores (BB) y calcioantagonistas (BCC) provocan bradicardia grave, bloqueo AV y choque cardiogénico o vasopléjico (típico de amlodipino). Clave metabólica: los BCC bloquean canales de calcio pancreáticos inhibiendo insulina y causando HIPERGLUCEMIA proporcional a la gravedad, mientras los BB cursan con normo o hipoglucemia; además, propranolol ensancha el QRS (canales de Na+) y sotalol prolonga QTc (torsades).",
                            "Se inicia con reanimación cautelosa, monitoreo y carbón activado o PEG en preparaciones XR (verapamilo/nifedipino). La atropina suele fallar; el calcio IV (cloruro 10 % 1–2 g central o gluconato 10 % 3–6 g periférico + infusión hacia calcio ionizado 2× normal) mejora contractilidad en BCC, mientras norepinefrina o epinefrina sostienen presión de perfusión.",
                            "En BB el glucagón IV (bolo 3–5 mg + infusión 2–5 mg/h con antiemético) activa adenilato ciclasa sin requerir receptores beta. En choque severo por BCC o BB, AHA 2023 prioriza la terapia de insulina a altas dosis euglucémica (HIET: bolo regular 1 UI/kg + infusión 0.5–1 UI/kg/h escalable hasta 10 UI/kg/h con dextrosa y vigilancia de K+) como inotrópico potente al restaurar el metabolismo miocárdico.",
                            "En choque refractario a vasopresores, calcio y HIET activar rescate precoz: azul de metileno (1–2 mg/kg IV) para vasoplejía por dihidropiridinas inhibiendo guanilato ciclasa; emulsión lipídica IV al 20 % para agentes lipofílicos (propranolol, verapamilo, diltiazem) en colapso extremo; y VA-ECMO temprano como puente hasta depurar el tóxico.",
                        ],
                    },
                    {
                        "titulo": "6. Drogas de abuso y alcoholes tóxicos en medicina hospitalaria",
                        "rotulos": [
                            "Estimulantes (cocaína/metanfetamina) y dolor torácico",
                            "Opioides sintéticos potentes y nuevas drogas",
                            "Metanol y etilenglicol: brecha osmolar y daño blanco",
                            "Fomepizol, cofactores y hemodiálisis urgente",
                        ],
                        "puntos": [
                            "Cocaína y metanfetamina desatan descarga catecolaminérgica con agitación, hipertermia maligna, rabdomiólisis, crisis hipertensiva, vasoespasmo coronario/IAM, disección aórtica y EVC hemorrágico. El pilar son benzodiacepinas IV generosas (reducen agitación, PA, FC y vasoespasmo) junto con enfriamiento activo y nitroglicerina o fentolamina; evitar betabloqueadores no selectivos puros en cocaína aguda por vasoconstricción alfa sin oposición.",
                            "Los opioides sintéticos ultrapotentes (fentanilo/carfentanilo) se adulteran frecuentemente con xilazina (agonista alfa-2 causante de sedación refractaria a naloxona y úlceras necróticas), mientras cannabinoides sintéticos detonan psicosis, convulsiones y LRA. Fentanilo puede exigir dosis repetidas de naloxona, ventilación por rigidez torácica y vigilancia de 2–4 h por renarcotización.",
                            "En metanol (alcohol adulterado o solventes) y etilenglicol (anticongelantes), una brecha osmolar inicial elevada (>10–15 mOsm/kg) evoluciona progresivamente a acidosis metabólica grave con brecha aniónica alta conforme la alcohol deshidrogenasa convierte el alcohol progenitor en metabolitos tóxicos. El metanol forma ácido fórmico que destruye el nervio óptico (visión borrosa 'en campo nevado', ceguera) y causa necrosis hemorrágica bilateral del putamen; el etilenglicol genera ácidos glicólico y oxálico, causando hipocalcemia, cristales urinarios de oxalato de calcio monohidratado y necrosis tubular aguda.",
                            "Ante sospecha fundada de metanol o etilenglicol NO debe esperarse el reporte confirmatorio de niveles séricos para bloquear la alcohol deshidrogenasa con fomepizol (dosis carga 15 mg/kg IV seguida de 10 mg/kg cada 12 horas, aumentando frecuencia en diálisis) o etanol IV si no se dispone de fomepizol. Se añaden cofactores metabólicos específicos —ácido folínico 50 mg IV c/6 h en metanol; tiamina 100 mg IV y piridoxina 50 mg IV c/6 h en etilenglicol— e indica hemodiálisis intermitente urgente si pH <7.25–7.30, alteraciones visuales, LRA, choque o nivel >50 mg/dL.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Antídotos y umbrales decisivos en Toxicología Clínica R3",
                    "columnas": ["Intoxicación / Toxíndrome", "Hallazgo clave / Umbral", "Antídoto / Intervención de primera línea"],
                    "filas": [
                        ["Organofosforados", "Broncorrea masiva, miosis, fasciculaciones", "Atropina IV doblando dosis c/5 min hasta secar pulmones + pralidoxima (2-PAM)"],
                        ["Paracetamol (agudo)", "Nivel >=150 mcg/mL a las 4 h (Rumack-Matthew)", "N-acetilcisteína IV (protocolo 2 bolsas); vigilar criterios King's College"],
                        ["Salicilatos", "Alcalosis resp + acidosis AG, tinnitus", "Bicarbonato IV (pH urinario 7.5–8.0), corregir K+, evitar intubación; HD EXTRIP"],
                        ["Antidepresivos tricíclicos", "QRS >100 ms o R terminal >3 mm en aVR", "Bolos bicarbonato de sodio 1–2 mEq/kg IV (meta pH 7.50–7.55) + BZD"],
                        ["Betabloqueadores / BCC", "Bradicardia, choque, hiperglucemia (BCC)", "Calcio IV, vasopresores, glucagón (BB) e insulina altas dosis euglucémica (HIET)"],
                        ["Metanol / Etilenglicol", "Brecha osmolar + acidosis AG + ceguera/LRA", "Fomepizol 15 mg/kg IV + folínico (metanol) o piridoxina/tiamina (EG) + HD"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar flumazenil de forma empírica en una sobredosis mixta o en un paciente con QRS prolongado, precipitando estatus epiléptico refractario.",
                    "Intubar precipitadamente a un paciente con intoxicación grave por salicilatos sin controlar la ventilación minuto, induciendo acidemia súbita y paro cardiaco.",
                    "Usar el nomograma de Rumack-Matthew antes de las 4 horas posgestión o aplicarlo a ingestas supraterapéuticas repetidas de paracetamol.",
                    "Administrar fisostigmina o fenitoína en un paciente con intoxicación por antidepresivos tricíclicos y prolongación del QRS.",
                    "Esperar el reporte confirmatorio de laboratorio de metanol o etilenglicol antes de iniciar fomepizol en un paciente con acidosis de brecha aniónica y brecha osmolar elevadas.",
                ],
                "perlas": [
                    "En toda sobredosis intencional o alteración mental inexplicada solicita siempre ECG seriado y niveles de paracetamol y salicilatos.",
                    "Las axilas separan al pie de la cama: el simpaticomimético suda profusamente, mientras el anticolinérgico está completamente seco.",
                    "En calcioantagonistas la hiperglucemia marca gravedad y la insulina altas dosis euglucémica (HIET) es un inotrópico de rescate esencial.",
                    "En salicilismo corrige siempre la hipokalemia: sin potasio el riñón retiene K+ excretando H+ e impide alcalinizar la orina.",
                    "Una brecha osmolar normal NO descarta metanol o etilenglicol tardío: el alcohol ya se metabolizó elevando la brecha aniónica.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al cuarto tema del Bloque 4: Toxicología Clínica para el Internista. En las guardias hospitalarias los pacientes intoxicados exigen reconocimiento instantáneo de toxíndromes, lectura fina del ECG y gasometría, y uso sin vacilaciones de antídotos críticos.",
                "puentes": [
                    "Iniciaremos con el abordaje ABCDE dirigido, el uso racional de carbón activado y los consensos EXTRIP para eliminación extracorpórea.",
                    "Después contrastaremos los grandes toxíndromes autonómicos y neurológicos para elegir el antídoto exacto al pie de la cama.",
                    "En la tercera sección revisaremos la intoxicación por paracetamol, los límites estrictos del nomograma de Rumack-Matthew, el protocolo de NAC y King's College.",
                    "A continuación abordaremos dos emergencias letales: la alcalinización y el riesgo de intubación en salicilatos, y el manejo guiado por QRS de los tricíclicos.",
                    "Seguiremos con el choque tóxico por betabloqueadores y calcioantagonistas, profundizando en glucagón, HIET, azul de metileno y soporte extracorpóreo.",
                    "Concluiremos con estimulantes, opioides sintéticos adulterados y el bloqueo enzimático urgente con fomepizol en metanol y etilenglicol.",
                ],
                "cierre": "Dominar los toxíndromes y los antídotos clave —NAC, bicarbonato, atropina, HIET y fomepizol— te permitirá revertir intoxicaciones potencialmente mortales antes de que se produzca daño orgánico irreversible.",
            },
            "tarjetas": [
                card("¿Por qué está contraindicado administrar flumazenil empírico en una sobredosis polimedicamentosa o con QRS ensanchado?", "Porque desenmascara convulsiones intratables ante coingesta de antidepresivos tricíclicos y precipita estatus epiléptico en usuarios crónicos de benzodiacepinas."),
                card("¿Qué tres hallazgos físicos permiten diferenciar al pie de la cama un toxíndrome anticolinérgico de un simpaticomimético?", "El anticolinérgico cursa con piel y mucosas secas (axilas secas), ruidos intestinales disminuidos/íleo y retención urinaria; el simpaticomimético presenta diaforesis profusa y peristalsis aumentada."),
                card("¿Qué hallazgo neurológico posee la mayor especificidad diagnóstica en los criterios de Hunter para síndrome serotoninérgico?", "La presencia de clonus espontáneo, clonus inducible u ocular acompañado de hiperreflexia (predominantemente en extremidades inferiores) y agitación o diaforesis."),
                card("¿Cuál es la meta clínica exacta al titular atropina IV en una intoxicación grave por organofosforados?", "Secar completamente las secreciones bronquiales (cese de broncorrea y broncoespasmo) y restaurar oxigenación, sin guiarse por el diámetro pupilar ni la taquicardia."),
                card("¿En qué condiciones exactas es válido aplicar el nomograma de Rumack-Matthew en intoxicación por paracetamol?", "Únicamente en ingesta aguda única con hora conocida y nivel sérico obtenido entre las 4 y 24 horas posteriores (línea de tratamiento en 150 mcg/mL a las 4 h)."),
                card("¿Cuáles son los criterios de King's College para trasplante hepático urgente en falla hepática aguda por paracetamol?", "pH arterial <7.30 tras reanimación hídrica, O bien la tríada de INR >6.5 + creatinina >3.4 mg/dL + encefalopatía hepática grados III–IV."),
                card("¿Por qué la intubación endotraqueal representa un riesgo letal en la intoxicación grave por salicilatos?", "Porque cualquier hipoventilación breve durante la secuencia induce hipercapnia y acidemia rápida, aumentando la fracción no ionizada del salicilato que penetra masivamente al SNC."),
                card("¿Qué hallazgos electrocardiográficos en intoxicación por antidepresivos tricíclicos predicen convulsiones y arritmias ventriculares?", "QRS >100 ms predice convulsiones, QRS >160 ms predice arritmias ventriculares, y una onda R terminal >3 mm o relación R/S >0.7 en aVR confirma bloqueo de canales de sodio."),
                card("¿Qué diferencia metabólica clásica orienta a sobredosis por calcioantagonistas frente a betabloqueadores en un paciente con choque y bradicardia?", "Los calcioantagonistas inhiben la secreción de insulina pancreática produciendo hiperglucemia proporcional a la gravedad, mientras que los betabloqueadores tienden a normo o hipoglucemia."),
                card("¿Cuál es la pauta inicial y fundamento de la terapia con insulina a altas dosis euglucémica (HIET) en choque por BCC o BB?", "Bolo IV de insulina regular 1 UI/kg seguido de infusión 0.5–1 UI/kg/h (con dextrosa y vigilancia de K+); actúa como potente inotrópico al optimizar el metabolismo miocárdico de carbohidratos."),
                card("¿Cuál es la explicación fisiopatológica de la 'brecha osmolar normal' en una presentación tardía por metanol o etilenglicol?", "Porque el alcohol progenitor osmóticamente activo ya fue metabolizado por la alcohol deshidrogenasa en ácidos orgánicos (fórmico/glicólico), bajando la brecha osmolar y elevando la brecha aniónica."),
                card("¿Qué cofactores metabólicos específicos se administran junto con fomepizol en metanol y en etilenglicol respectivamente?", "Ácido folínico (leucovorina) en metanol para metabolizar ácido fórmico; tiamina y piridoxina en etilenglicol para desviar ácido glioxílico hacia metabolitos no tóxicos."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 29 años es traído por sus amigos agitado, incoherente, tomando objetos inexistentes del aire, con FC 136 lpm, PA 148/88 mmHg, temperatura 38.6 °C, pupilas de 7 mm, piel roja y seca con axilas completamente secas, ruidos intestinales ausentes y globo vesical palpable. Su ECG tiene QRS de 86 ms y QTc de 430 ms. ¿Cuál es el toxíndrome más probable?",
                    [
                        "Toxíndrome simpaticomimético puro por cocaína",
                        "Toxíndrome anticolinérgico (ej. difenhidramina o escopolamina); manejo con benzodiacepinas IV y valoración de fisostigmina en casos graves con QRS normal",
                        "Toxíndrome colinérgico muscarínico por organofosforados",
                        "Toxíndrome opioide en fase de abstinencia aguda",
                    ],
                    1,
                    "La tríada de midriasis/taquicardia/delirium con piel seca, axilas secas, íleo y retención urinaria define clásicamente el toxíndrome anticolinérgico.",
                ),
                preg(
                    "Una mujer de 24 años confiesa haber ingerido 18 g de paracetamol de liberación inmediata hace exactamente 5 horas. Se encuentra asintomática con AST 24 U/L, ALT 20 U/L e INR 1.0, pero su concentración sérica de paracetamol a las 5 horas es de 175 mcg/mL (por encima de la línea de tratamiento del nomograma). ¿Cuál es la conducta correcta?",
                    [
                        "Dar de alta con vigilancia ambulatoria porque sus transaminasas e INR son normales",
                        "Esperar 12 horas para repetir AST/ALT y administrar NAC solo si las transaminasas superan 1,000 U/L",
                        "Iniciar inmediatamente N-acetilcisteína intravenosa (régimen modificado de 2 bolsas) sin esperar elevación de transaminasas",
                        "Indicar hemodiálisis de emergencia como única terapia de primera línea",
                    ],
                    2,
                    "En fase 1 (0–24 h) las transaminasas son normales; con nivel por encima de la línea de tratamiento del nomograma Rumack-Matthew debe iniciarse NAC de inmediato (<8 h confiere protección casi total).",
                ),
                preg(
                    "Un varón de 52 años con artritis crónica llega confuso, febril (38.5 °C), con tinnitus y FR de 32 rpm tras ingerir dosis excesivas de ácido acetilsalicílico. Gasometría: pH 7.41, PaCO2 18 mmHg, HCO3 11 mEq/L, brecha aniónica 25, K+ 3.0 mEq/L, glucemia 92 mg/dL y nivel de salicilatos de 88 mg/dL. ¿Cuál combinación de intervenciones es correcta?",
                    [
                        "Intubar de inmediato con secuencia rápida usando relajante neuromuscular y programar FR de 12 rpm",
                        "Administrar carbón activado únicamente y esperar 12 horas sin bicarbonato porque el pH es 7.41",
                        "Iniciar alcalinización con bicarbonato de sodio IV (meta pH urinario 7.5–8.0), corregir vigorosamente el potasio, administrar dextrosa por posible neuroglucopenia, evitar intubación y activar hemodiálisis urgente (alteración mental)",
                        "Administrar acetazolamida IV para forzar diuresis alcalina",
                    ],
                    2,
                    "El paciente tiene salicilismo grave con trastorno mixto (alcalosis respiratoria + acidosis AG) y alteración neurológica, criterio absoluto EXTRIP de hemodiálisis además de alcalinización con bicarbonato y reposición de K+ (la acetazolamida empeora la acidemia).",
                ),
                preg(
                    "Un paciente de 41 años ingresa tras sobredosis de nortriptilina. Desarrolla hipotensión de 78/46 mmHg, taquicardia sinusal de 138 lpm, convulsión tónico-clónica autolimitada y ECG con QRS de 154 ms y onda R terminal de 4.5 mm en aVR. ¿Cuál es la intervención farmacológica prioritaria inmediata?",
                    [
                        "Bolos intravenosos de bicarbonato de sodio (1–2 mEq/kg) titulados hasta estrechar el QRS y meta de pH arterial 7.50–7.55, más benzodiacepinas para convulsiones",
                        "Fenitoína IV de carga 20 mg/kg y procainamida IV",
                        "Fisostigmina 2 mg IV lenta para revertir el componente anticolinérgico",
                        "Flumazenil 0.5 mg IV para mejorar el estado de alerta",
                    ],
                    0,
                    "El bicarbonato de sodio IV revierte el bloqueo de canales rápidos de sodio por ATC; fenitoína, antiarrítmicos clase IA/IC, fisostigmina y flumazenil están contraindicados por riesgo de arritmias fatales y convulsiones.",
                ),
                preg(
                    "Una mujer de 55 años ingirió 30 tabletas de verapamilo de liberación prolongada hace 4 horas. Presenta FC 38 lpm (bloqueo AV completo), PA 66/38 mmHg, glucemia de 318 mg/dL y pobre respuesta a líquidos, atropina y calcio IV. ¿Cuál terapia inotrópica/antidótica constituye el pilar de primera línea según las guías AHA 2023?",
                    [
                        "Insulina regular en altas dosis euglucémica (HIET: bolo 1 UI/kg + infusión 0.5–1 UI/kg/h con dextrosa y monitoreo de K+) junto con vasopresores",
                        "Infusión exclusiva de bicarbonato de sodio hasta pH 7.60",
                        "Propranolol IV para estabilizar la membrana miocárdica",
                        "Sulfato de magnesio 4 g IV en bolo rápido",
                    ],
                    0,
                    "La hiperglucemia es típica de la intoxicación grave por BCC y la terapia HIET combinada con vasopresores y calcio es la intervención de mayor eficacia hemodinámica en el choque por verapamilo.",
                ),
                preg(
                    "Un varón de 48 años llega a urgencias 14 horas después de beber alcohol de procedencia clandestina; refiere visión borrosa 'como si viera a través de nieve' y dolor abdominal. Gasometría: pH 7.14, HCO3 8 mEq/L, Na+ 140, Cl- 102 (AG 30), lactato 2.8 mmol/L, osmolaridad medida 332 mOsm/kg y calculada 298 mOsm/kg (brecha osmolar 34). ¿Cuál es el manejo urgente sin esperar niveles confirmatorios?",
                    [
                        "Observar con hidratación oral hasta recibir cromatografía de metanol en 48 horas",
                        "Iniciar fomepizol IV (carga 15 mg/kg), ácido folínico 50 mg IV c/6 h, bicarbonato para acidemia severa y activar hemodiálisis intermitente urgente",
                        "Administrar N-acetilcisteína y naloxona en infusión continua",
                        "Indicar carbón activado en dosis múltiples y furosemida",
                    ],
                    1,
                    "Acidosis grave con brecha aniónica y brecha osmolar elevadas + síntomas visuales es diagnóstico clínico de intoxicación por metanol: requiere fomepizol inmediato, ácido folínico y hemodiálisis urgente.",
                ),
                preg(
                    "Una paciente de 34 años con depresión tratada con fluoxetina inicia linezolid por celulitis y 18 horas después desarrolla fiebre de 39.4 °C, diaforesis profusa, agitación, taquicardia de 140 lpm y clonus espontáneo bilateral en tobillos con hiperreflexia rotuliana 4+. ¿Cuál es el diagnóstico y tratamiento correcto?",
                    [
                        "Síndrome neuroléptico maligno; iniciar bromocriptina y dantroleno inmediatamente",
                        "Meningitis bacteriana exclusivamente; evitar benzodiacepinas",
                        "Síndrome serotoninérgico (criterios de Hunter positivos por interacción fluoxetina-linezolid): suspender ambos fármacos, iniciar benzodiacepinas IV, enfriamiento activo y considerar ciproheptadina",
                        "Crisis tirotóxica; administrar propiltiouracilo y yodo de Lugol",
                    ],
                    2,
                    "Linezolid es un inhibidor reversible de la MAO que precipita síndrome serotoninérgico al combinarse con ISRS; el clonus espontáneo cumple criterios de Hunter y se maneja con retiro del fármaco, benzodiacepinas y ciproheptadina.",
                ),
                preg(
                    "Un varón de 36 años con dolor torácico opresivo intenso, PA 196/114 mmHg, FC 128 lpm, diaforesis profusa y agitación severa 45 minutos después de consumir cocaína muestra elevación transitoria del ST de 1 mm en cara inferior. ¿Cuál es el medicamento de primera línea para controlar simultáneamente agitación, hipertensión y vasoespasmo coronario?",
                    [
                        "Propranolol IV a dosis altas como monoterapia",
                        "Atropina IV y haloperidol IM",
                        "Fenilefrina en infusión continua",
                        "Benzodiacepinas IV (ej. lorazepam o diazepam titulados) asociadas a aspirina y nitroglicerina si persiste dolor o hipertensión",
                    ],
                    3,
                    "Las benzodiacepinas reducen la descarga simpática central, la PA, la FC y el vasoespasmo coronario inducido por cocaína, evitando el riesgo de vasoconstricción alfa sin oposición de los betabloqueadores no selectivos.",
                ),
            ],
            "caso": {
                "titulo": "Guardia de Toxicología R3: sobredosis mixta con QRS ancho y acidosis de brecha aniónica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en choque a un varón de 44 años encontrado en casa junto a frascos vacíos de amitriptilina, ácido acetilsalicílico y paracetamol. Llega somnoliento pero reactivo, con FR 30 rpm, FC 134 lpm, PA 84/50 mmHg, SpO2 97 % aire ambiente y tinnitus cuando despierta. El ECG inmediato muestra taquicardia sinusal con QRS de 146 ms y onda R terminal de 4.5 mm en aVR. ¿Cuál es tu primera medida terapéutica inmediata?",
                        "opciones": [
                            {"t": "Administrar flumazenil 0.5 mg IV para despertarlo y luego lavado gástrico", "ok": False, "ir": "n1", "fb": "Error potencialmente letal: el flumazenil en sobredosis por ATC precipita convulsiones refractarias y el lavado gástrico aumenta aspiración."},
                            {"t": "Administrar bolos inmediatos de bicarbonato de sodio IV (1–2 mEq/kg) para estrechar el QRS (meta pH 7.50–7.55), iniciar líquidos/norepinefrina y solicitar niveles de salicilatos, paracetamol y gasometría", "ok": True, "ir": "n2", "fb": "Excelente priorización: trataste la amenaza arritmogénica inmediata del bloqueo de canales de sodio por ATC mientras evalúas las coingestas."},
                            {"t": "Administrar fisostigmina IV y fenitoína profiláctica para prevenir convulsiones", "ok": False, "ir": "n1", "fb": "Contraindicado: tanto fisostigmina como fenitoína empeoran la cardiotoxicidad por ATC y pueden desencadenar asistolia o TV."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras los bolos de bicarbonato el QRS se estrecha a 102 ms y la PA sube a 106/64 mmHg. Llegan los resultados tomados a las 6 horas de la ingesta: gasometría con pH 7.42, PaCO2 19 mmHg, HCO3 12 mEq/L, AG 24, K+ 3.1 mEq/L, salicilatos en 94 mg/dL y paracetamol en 165 mcg/mL (por encima de la línea de Rumack-Matthew). El paciente está ahora más confuso pero ventila espontáneamente a 32 rpm con SpO2 98 %. ¿Cuál es tu conducta integral?",
                        "opciones": [
                            {"t": "Intubar de inmediato con ventilación controlada a 12 rpm y esperar a repetir paracetamol en 12 horas", "ok": False, "ir": "n2", "fb": "Doble peligro: intubar y bajar su hiperventilación compensatoria en salicilismo precipita acidemia letal y paro, y retrasar NAC daña irreversiblemente el hígado."},
                            {"t": "Mantener ventilación espontánea evitando intubación innecesaria, continuar alcalinización con bicarbonato IV + reposición vigorosa de K+ + dextrosa, iniciar N-acetilcisteína IV de inmediato y activar hemodiálisis urgente (salicilismo con alteración mental)", "ok": True, "ir": "n3", "fb": "Manejo toxicológico magistral: atacaste las tres coingestas simultáneamente respetando los criterios EXTRIP y Rumack-Matthew."},
                            {"t": "Suspender el bicarbonato porque el pH arterial ya es 7.42 y dar solo carbón activado", "ok": False, "ir": "n2", "fb": "Incorrecto: el pH 7.42 oculta un trastorno mixto severo (salicilismo); se requiere alcalinización continua + hemodiálisis además de NAC."},
                        ],
                    },
                    "n3": {
                        "texto": "El paciente recibe hemodiálisis intermitente para depurar el salicilato (que cae a 24 mg/dL con recuperación total del estado de alerta) mientras continúa en infusión de N-acetilcisteína. Al completar las 20 horas del protocolo de NAC de 2 bolsas, sus laboratorios muestran AST 420 U/L (en ascenso desde 80 U/L), INR 1.8 y paracetamol aún detectable en 18 mcg/mL. ¿Qué decides respecto a la NAC?",
                        "opciones": [
                            {"t": "Suspender la N-acetilcisteína porque ya se cumplieron exactamente 20 horas de infusión", "ok": False, "ir": "n3", "fb": "Peligroso: mientras haya paracetamol detectable o transaminasas/INR en deterioro, suspender NAC deja al hígado expuesto a necrosis progresiva."},
                            {"t": "Prolongar la infusión continua de N-acetilcisteína (y ajustar dosis si se dializa nuevamente) hasta que el paracetamol sea indetectable, AST/ALT desciendan claramente y el INR se normalice", "ok": True, "ir": "fin", "fb": "Criterio experto conforme al consenso 2023: los protocolos de NAC nunca se detienen por reloj cuando persiste toxicidad activa o fármaco detectable."},
                            {"t": "Cambiar NAC por metilprednisolona IV a dosis altas para frenar la hepatitis tóxica", "ok": False, "ir": "n3", "fb": "Sin evidencia: los esteroides no sustituyen a la NAC en hepatotoxicidad por paracetamol."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Sobredosis mixta de máxima complejidad resuelta sin secuelas. Protegiste el miocardio con bicarbonato, evitaste la trampa mortal de la intubación en salicilismo y extendiste la NAC con criterio fisiopatológico.",
                    },
                },
            },
            "guias": [
                {"nombre": "Dart RC et al. — Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement (JAMA Netw Open)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37552484/"},
                {"nombre": "Juurlink DN et al. — Extracorporeal Treatment for Salicylate Poisoning: EXTRIP Workgroup Recommendations", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/25986310/"},
                {"nombre": "Lavonas EJ et al. — 2023 AHA Focused Update on the Management of Patients With Cardiac Arrest or Life-Threatening Toxicity Due to Poisoning", "anio": 2023, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001161"},
                {"nombre": "St-Onge M et al. — Experts Consensus Recommendations for the Management of Calcium Channel Blocker Poisoning in Adults", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27749343/"},
                {"nombre": "Chyka PA et al. — AACT/EAPCCT Position Paper: Single-Dose Activated Charcoal", "anio": 2005, "url": "https://pubmed.ncbi.nlm.nih.gov/15822758/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 5: Dermatología en Medicina Interna
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b4-dermatologia-medicina-interna",
            "numero": 5,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Dermatología en Medicina Interna",
            "subtitulo": "Farmacodermias graves (Stevens-Johnson/NET, DRESS, AGEP), manifestaciones cutáneas de enfermedades sistémicas y vasculitis cutáneas",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "SCARs (SJS/NET con SCORTEN, DRESS con RegiSCAR, AGEP), dermatosis de enfermedades sistémicas y vasculitis cutáneas con doble biopsia",
            "preguntaInicial": "Un varón de 56 años inicia alopurinol hace 3 semanas y acude con fiebre de 39 °C, eritrodermia con edema facial marcado, adenopatías cervicales, 2,400 eosinófilos/µL, linfocitos atípicos y ALT de 410 U/L sin erosiones mucosas ni desprendimiento epidérmico: ¿cómo diferencias DRESS de SJS/NET y AGEP, qué escalas aplicas y por qué su esteroide exige descenso prolongado?",
            "resumen": {
                "intro": "La piel es el centinela más accesible de reacciones farmacológicas letales, autoinmunidad sistémica, neoplasias ocultas e infecciones invasivas en hospitalización. El internista R3 debe distinguir un exantema simple de farmacodermias graves (SCARs), diferenciar vasculitis inflamatorias de vasculopatías oclusivas y ejecutar acciones inmediatas —retirar el culpable, solicitar doble biopsia o evitar desbridar un pioderma gangrenoso— que definen el pronóstico vital.",
                "secciones": [
                    {
                        "titulo": "1. Enfoque semiológico dermatológico del internista y banderas rojas cutáneas",
                        "rotulos": [
                            "Lesiones elementales y diascopia de púrpura",
                            "Signos de alarma de urgencia dermatológica",
                            "Exantema simple frente a SCARs y algoritmo ALDEN",
                            "Principios de biopsia cutánea en hospitalización",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-dermatologia-mi",
                            "Mapa integrador de Dermatología en Medicina Interna: SJS/NET, DRESS, AGEP, enfermedades sistémicas y vasculitis cutáneas.",
                        ),
                        "puntos": [
                            "El razonamiento dermatológico identifica primero la lesión elemental (mácula, pápula, placa, vesícula, ampolla, pústula, nódulo o púrpura), su distribución y cronología. Mediante diascopia el eritema blanquea por vasodilatación mientras la púrpura NO blanquea: la púrpura plana sugiere trombocitopenia o fragilidad capilar, la palpable orienta a vasculitis leucocitoclástica de pequeño vaso, y la púrpura retiforme estrellada indica oclusión microvascular trombótica.",
                            "Toda erupción hospitalaria aguda exige tamizaje inmediato de banderas rojas de urgencia sistémica: dolor cutáneo desproporcionado (anuncia necrosis epidérmica temprana o fascitis necrotizante), signo de Nikolsky positivo (desprendimiento epidérmico ante presión tangencial) y signo de Asboe-Hansen (extensión lateral de una ampolla al comprimirla), erosiones en >=2 mucosas, lesiones en diana atípicas o ampollas flácidas, edema centrofacial con fiebre alta, adenopatías, pústulas diseminadas, púrpura retiforme necrótica y disfunción orgánica (transaminasas, creatinina o eosinofilia).",
                            "El exantema morbiliforme simple (>90 % de las erupciones medicamentosas) aparece 7–14 días tras el fármaco (1–3 días con sensibilización previa) sin fiebre alta, mucosas, dolor cutáneo ni daño visceral, resolviendo al retirar el agente con esteroide tópico. Ante sospecha de SCAR debe construirse una cronología de las últimas 8–12 semanas (incluyendo herbolaria) aplicando el algoritmo ALDEN para suspender de inmediato al culpable.",
                            "La biopsia cutánea exige seleccionar lesión y técnica: en dermatosis inflamatorias y ampollosas se biopsia el borde activo (o piel perilesional para IFD); en paniculitis o vasculitis de mediano vaso se toma biopsia incisional profunda hasta subcutáneo; y en inmunocomprometidos con nódulos o úlceras necróticas se divide el tejido entre formol (histopatología) y solución salina estéril (cultivos bacterianos, fúngicos y micobacterianos).",
                        ],
                    },
                    {
                        "titulo": "2. Síndrome de Stevens-Johnson (SJS) y necrólisis epidérmica tóxica (NET)",
                        "rotulos": [
                            "Espectro clínico, superficie afectada y mucosas",
                            "Fármacos de alto riesgo, farmacogenómica y patogenia",
                            "Escala SCORTEN y soporte intensivo multidisciplinario",
                            "Terapia inmunomoduladora y prevención de secuelas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-farmacodermias-sjs-dress",
                            "Algoritmo visual comparativo de las grandes farmacodermias graves (SCARs): diferenciación entre SJS/NET, síndrome DRESS y AGEP.",
                        ),
                        "puntos": [
                            "SJS y NET conforman un continuo de necrosis queratinocítica masiva clasificado según el porcentaje de superficie corporal con epidermis desprendida o desprendible (Nikolsky+): SJS <10 %, superposición SJS/NET 10–30 % y NET >30 %. Suelen iniciar 4 a 28 días después de introducir el fármaco con pródromo pseudogripal febril seguido de dolor cutáneo intenso, máculas eritematovioláceas confluentes o lesiones en diana atípicas (dos zonas mal delimitadas), ampollas flácidas y erosiones hemorrágicas graves en al menos dos mucosas (oral, conjuntival y genital).",
                            "La lesión es mediada por linfocitos T CD8+ citotóxicos específicos del fármaco que liberan granulisina (principal mediador de apoptosis queratinocítica masiva), perforina, granzima B y ligando Fas. Los fármacos de mayor riesgo son alopurinol, lamotrigina, carbamazepina, fenitoína, fenobarbital, trimetoprima-sulfametoxazol y otras sulfonamidas, nevirapina y AINEs tipo oxicam; destacan asociaciones farmacogenómicas fuertes como HLA-B*1502 con carbamazepina en ascendencia asiática y HLA-B*5801 con alopurinol, que respaldan el tamizaje genético preventivo en poblaciones de riesgo.",
                            "La escala pronóstica SCORTEN (evaluada en días 1 y 3) suma 7 variables de 1 punto: edad >40 años, FC >120 lpm, neoplasia activa, desprendimiento >10 % al día 1, BUN >28 mg/dL, glucosa >252 mg/dL y bicarbonato <20 mEq/L (>=3 supera 35 % de mortalidad; >=5 rebasa 90 %). Un SCORTEN >=2 o >10 % SC exige traslado inmediato a unidad de quemados o UCI: suspender el fármaco, ambiente térmico cálido (30–32 °C), reposición hídrica cuidadosa (menor que la fórmula de Parkland), nutrición enteral precoz, valoración oftalmológica diaria (lubricación intensiva y membrana amniótica temprana para prevenir simbléfaron y ceguera) y evitar antibióticos profilácticos sin sepsis confirmada.",
                            "La inmunomodulación adyuvante precoz (<48–72 h) complementa el soporte: ciclosporina (3–5 mg/kg/d por 7–10 días) y etanercept (50 mg SC) poseen la mejor evidencia para reducir mortalidad y acelerar reepitelización; los esteroides cortos precoces son alternativa seleccionada (evitando cursos largos que aumentan sepsis; IGIV aislada carece de beneficio consistente). El fármaco culpable queda contraindicado de por vida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 52 años con carbamazepina hace 16 días presenta fiebre, dolor cutáneo severo, erosiones orales y conjuntivales, Nikolsky+ en 22 % SC, FC 128 lpm, BUN 34 mg/dL, glucosa 180 mg/dL y HCO3 18 mEq/L. ¿Diagnóstico, SCORTEN y medidas prioritarias?",
                            "respuesta": "Superposición SJS/NET (10–30 % SC) con SCORTEN 5 (edad >40, >10 % SC, FC >120, BUN >28, HCO3 <20; mortalidad >85 %). Suspender carbamazepina, trasladar a quemados/UCI, soporte térmico/hídrico, oftalmología diaria y valorar ciclosporina o etanercept precoz.",
                        },
                    },
                    {
                        "titulo": "3. Síndrome DRESS y pustulosis exantemática generalizada aguda (AGEP)",
                        "rotulos": [
                            "DRESS: latencia prolongada y criterios RegiSCAR",
                            "Afectación visceral grave y reactivación de HHV-6",
                            "Tratamiento esteroideo prolongado y vigilancia tardía",
                            "AGEP: pústulas estériles rápidas y neutrofilia",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-farmacodermias-sjs-dress",
                            "Claves clínicas y de laboratorio de síndrome DRESS (latencia 2–8 semanas, eosinofilia, daño visceral) y AGEP (pústulas estériles en pliegues).",
                        ),
                        "puntos": [
                            "El síndrome DRESS presenta una latencia prolongada característica de 2 a 8 semanas tras iniciar alopurinol, anticonvulsivantes aromáticos (carbamazepina, fenitoína, lamotrigina), vancomicina, sulfasalazina, minociclina o dapsona. Clínicamente combina fiebre alta (>38.5 °C), edema centrofacial llamativo, exantema morbiliforme infiltrado >50 % SC o eritrodermia, adenopatías en >=2 cadenas ganglionares y alteraciones hematológicas (eosinofilia >700–1,500/µL o linfocitos atípicos); el diagnóstico se valida formalmente mediante el puntaje RegiSCAR (>=6 puntos definitivo).",
                            "Su mortalidad (5–10 %) obedece al daño orgánico interno con mucosas respetadas o afección leve: hígado (hepatitis colestásica o hepatocelular, la afectación más frecuente), riñón (nefritis intersticial aguda típica de alopurinol y vancomicina), pulmón (neumonitis intersticial) y corazón (miocarditis eosinofílica o necrotizante, causa silente de muerte súbita que exige troponina, ECG y ecocardiograma ante disnea, hipotensión o taquicardia). La reactivación secuencial de herpesvirus humanos (HHV-6, VEB y CMV) explica brotes inflamatorios semanas después de retirar el fármaco.",
                            "El manejo exige retirar inmediatamente el culpable e iniciar esteroides sistémicos (prednisona 0.5–1 mg/kg/d o metilprednisolona IV) ante daño visceral (esteroide tópico potente solo en formas cutáneas leves). Regla crucial: NUNCA retirar el esteroide en 5–7 días; requiere descenso lento durante 6–12 semanas (o 3–6 meses en graves) para evitar recaídas, vigilando tiroiditis autoinmune o DM1 en meses posteriores.",
                            "La AGEP tiene latencia ultracorta de 1–4 días tras aminopenicilinas, macrólidos, quinolonas, diltiazem, hidroxicloroquina o terbinafina. Presenta fiebre >38 °C, cientos de pústulas estériles puntiformes no foliculares sobre eritema edematoso en pliegues y neutrofilia periférica >7,000/µL con rara afección visceral; resuelve en <15 días con descamación en collarete al suspender el fármaco y aplicar esteroide tópico.",
                        ],
                    },
                    {
                        "titulo": "4. Manifestaciones cutáneas de enfermedades autoinmunes y paraneoplásicas",
                        "rotulos": [
                            "Espectro cutáneo del lupus y síndromes inducidos",
                            "Dermatomiositis: signos patognomónicos y tamizaje cáncer",
                            "Dermatosis neutrofílicas: pioderma gangrenoso y Sweet",
                            "Marcadores cutáneos paraneoplásicos y metabólicos",
                        ],
                        "puntos": [
                            "El lupus cutáneo comprende formas agudas (eritema malar que respeta surcos nasolabiales, ligado a LES activo), subagudas (placas anulares o psoriasiformes fotosensibles con anti-Ro/SSA, inducibles por hidroclorotiazida, IBP, terbinafina o BCC) y discoides (atrofia y alopecia cicatricial). La livedo racemosa asimétrica o úlceras maleolares en lupus obligan a descartar síndrome antifosfolípido y vasculitis.",
                            "En dermatomiositis, pápulas de Gottron sobre nudillos, eritema en heliotropo y signos del chal/V pueden preceder meses a la debilidad muscular (amiopática). Anti-TIF1-γ y anti-NXP2 obligan a tamizaje oncológico exhaustivo por malignidad oculta; anti-MDA5 asocia úlceras necróticas y EPID rápidamente progresiva mortal; y las 'manos de mecánico' hiperqueratósicas señalan síndrome antisintetasa (anti-Jo1).",
                            "El pioderma gangrenoso inicia como pústula o nódulo que evoluciona rápidamente a úlcera necrótica extremadamente dolorosa con borde violáceo sobreelevado y socavado, asociada en >50 % a EII, artritis reumatoide o gammapatías/neoplasias hematológicas; por su fenómeno de patergia intenso está PROHIBIDO desbridarla quirúrgicamente y se trata con corticosteroides sistémicos, ciclosporina o anti-TNF. El síndrome de Sweet cursa con fiebre, neutrofilia periférica y placas eritematosas edematosas dolorosas de aspecto pseudovesiculoso asociadas a leucemia mieloide aguda, infecciones o G-CSF, con respuesta rápida a prednisona.",
                            "Diversos signos cutáneos delatan neoplasias o enfermedad metabólica: acantosis nigricans brusca con 'palmas en tripa' y signo de Leser-Trélat alertan sobre adenocarcinoma gástrico; eritema necrolítico migratorio periorificial sugiere glucagonoma; porfiria cutánea tarda (ampollas en dorso de manos e hipertricosis malar) obliga a investigar VHC y hemocromatosis; y necrobiosis lipoídica pretibial amarillenta orienta a diabetes mellitus.",
                        ],
                    },
                    {
                        "titulo": "5. Vasculitis cutáneas, vasculopatías oclusivas y calcifilaxis",
                        "rotulos": [
                            "Vasculitis leucocitoclástica y tamizaje sistémico",
                            "Regla de oro de la doble biopsia (H&E + IFD)",
                            "Vasculopatías trombóticas y púrpura retiforme",
                            "Calcifilaxis: diagnóstico clínico y manejo multimodal",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-dermatologia-mi",
                            "Diferenciación entre vasculitis cutánea (púrpura palpable + doble biopsia H&E/IFD), vasculopatías trombóticas y calcifilaxis.",
                        ),
                        "puntos": [
                            "La vasculitis leucocitoclástica de pequeño vaso produce púrpura palpable simétrica en zonas declives por fármacos, infecciones (VHC, VHB, endocarditis), autoinmunidad o vasculitis sistémicas (IgA, ANCA, crioglobulinemia). Aunque parezca limitada a la piel, TODO paciente exige tamizaje sistémico obligatorio: EGO con sedimento (eritrocitos dismórficos/cilindros), creatinina, pruebas hepáticas, C3/C4, ANCA, crioglobulinas y serologías virales.",
                            "La regla de la doble biopsia cutánea combina una muestra en formol de lesión de 24–48 horas para H&E (leucocitoclasia y necrosis fibrinoide) y una segunda muestra de lesión FRESCA <24 horas en medio de Michel para inmunofluorescencia directa (IFD), antes de degradarse los inmunocomplejos. La IFD distingue vasculitis por IgA, complejos inmunes/crioglobulinas (IgG/IgM/C3) y vasculitis ANCA pauciinmune.",
                            "La púrpura retiforme estrellada con necrosis precoz y escaso eritema orienta a vasculopatía oclusiva microvascular: CID/púrpura fulminante, SAF catastrófico, crioglobulinemia monoclonal tipo I, necrosis por warfarina (días 3–5 por déficit de proteína C), embolia de colesterol tras cateterismo y vasculopatía por cocaína adulterada con levamisol (necrosis auricular/facial con p-ANCA y neutropenia).",
                            "La calcifilaxis (arteriolopatía urémica calcificante) es una vasculopatía trombótica calcificante de arteriolas subcutáneas altamente letal (>50 % de mortalidad al año) que afecta principalmente a pacientes con ERC G5 en diálisis, obesidad, diabetes o usuarios de warfarina, manifestada por placas livedoides violáceas induradas y EXQUISITAMENTE dolorosas en zonas adiposas (abdomen, muslos, glúteos) que progresan a úlceras con escara negra adherente. El diagnóstico es fundamentalmente clínico (evitar biopsias innecesarias por riesgo de necrosis/infección); el manejo multimodal suspende warfarina, quelantes cálcicos y vitamina D activa, intensifica diálisis, optimiza calcio-fósforo/PTH, administra tiosulfato de sodio IV (25 g 3×/sem poshemodiálisis) y asegura analgesia y cuidado cuidadoso de heridas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 48 años con VHC crónico acude con púrpura palpable en piernas de 3 días, artralgias, C4 indetectable, creatinina 1.9 mg/dL y eritrocitos dismórficos en EGO. ¿Cómo pides la biopsia cutánea y qué entidad integras?",
                            "respuesta": "Doble biopsia: lesión de 24–48 h en formol para H&E (vasculitis leucocitoclástica) + lesión fresca <24 h en medio de Michel para IFD (IgM/IgG/C3), integrando vasculitis crioglobulinémica mixta por VHC con glomerulonefritis activa.",
                        },
                    },
                    {
                        "titulo": "6. Urgencias dermatológicas infecciosas, ampollosas y eritrodermia hospitalaria",
                        "rotulos": [
                            "Pénfigo vulgar frente a penfigoide ampolloso",
                            "Fascitis necrotizante y emergencias toxínicas",
                            "Infecciones cutáneas en el inmunocomprometido",
                            "Estabilización y abordaje diagnóstico de eritrodermia",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b4-svg-dermatologia-mi",
                            "Diferenciación de urgencias dermatológicas hospitalarias: enfermedades ampollosas autoinmunes, infecciones necróticas y manejo de eritrodermia.",
                        ),
                        "puntos": [
                            "El pénfigo vulgar (anti-desmogleína 3/1) afecta adultos de mediana edad con erosiones orales dolorosas tempranas, ampollas flácidas (Nikolsky+) e IFD en 'red de gallinero' intercelular. El penfigoide ampolloso (anti-BP180/BP230) predomina en ancianos —a menudo inducido por inhibidores DPP-4 (gliptinas) o diuréticos de asa— con ampollas TENSAS subepidérmicas (Nikolsky-), mucosas respetadas e IFD lineal IgG/C3 en membrana basal.",
                            "La fascitis necrotizante se sospecha por dolor desproporcionado, edema leñoso, anestesia cutánea, ampollas hemorrágicas, crepitación o choque: NUNCA demorar el desbridamiento quirúrgico por imagen o LRINEC normal, iniciando vancomicina/linezolid + piperacilina-tazobactam o meropenem + clindamicina antitoxina. En ERC o inmunosupresión, el síndrome de piel escaldada estafilocócica (SSSS) da Nikolsky+ pero respeta mucosas.",
                            "En neutropénicos o trasplantados, el ectima gangrenoso (escara necrótica negra con halo eritematoso) sugiere Pseudomonas aeruginosa pero también hongos angioinvasivos (Aspergillus, Fusarium, Mucorales), obligando a biopsia urgente con cultivo y terapia empírica inmediata. El herpes zóster diseminado (>20 vesículas extradermatoma) y criptococosis/histoplasmosis diseminadas exigen aislamiento apropiado y tratamiento intravenoso precoz.",
                            "La eritrodermia (dermatitis exfoliativa con eritema y descamación en >=90 % de la superficie corporal) constituye una insuficiencia cutánea aguda con riesgo de hipotermia, deshidratación hipernatrémica, hipoalbuminemia, insuficiencia cardiaca de alto gasto y sepsis estafilocócica, causada por psoriasis o eccema, fármacos (DRESS), linfoma cutáneo de células T/síndrome de Sézary o etiología idiopática. El internista prioriza estabilización hemodinámica, soporte térmico, balance hídrico, emolientes abundantes y biopsias cutáneas seriadas (más citometría de flujo en sangre periférica si sospecha Sézary), evitando esteroides sistémicos empíricos antes de excluir psoriasis pustulosa o linfoma.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Claves diagnósticas y terapéuticas de Dermatología en Medicina Interna R3",
                    "columnas": ["Entidad dermatológica", "Clave clínica / Diagnóstica", "Manejo prioritario del internista"],
                    "filas": [
                        ["SJS / NET", "Nikolsky+, >=2 mucosas, SCORTEN (días 1 y 3)", "Suspender fármaco, UCI/quemados, oftalmología diaria; ciclosporina/etanercept"],
                        ["Síndrome DRESS", "Latencia 2–8 sem, edema facial, eosinofilia, RegiSCAR", "Suspender fármaco; esteroide sistémico con descenso LENTO 6–12 semanas"],
                        ["AGEP", "Latencia 1–4 d, pústulas estériles en pliegues, neutrofilia", "Suspender fármaco + esteroide tópico; resuelve <15 d con descamación"],
                        ["Pioderma gangrenoso", "Úlcera dolorosa borde violáceo socavado + patergia", "NO desbridar quirúrgicamente; esteroide sistémico, ciclosporina o anti-TNF"],
                        ["Vasculitis cutánea", "Púrpura palpable; doble biopsia H&E (24–48 h) + IFD (<24 h)", "Tamizaje renal (EGO/Cr), C3/C4, ANCA, VHC/VHB; tratar causa/inmunosuprimir"],
                        ["Calcifilaxis", "Placas livedoides dolorosas -> escara negra en ERC/warfarina", "Suspender warfarina/Ca/vit D, tiosulfato de sodio IV, optimizar diálisis"],
                    ],
                },
                "banderas_rojas": [
                    "Desbridar quirúrgicamente una úlcera de pioderma gangrenoso confundiéndola con infección necrotizante, detonando expansión catastrófica por patergia.",
                    "Suspender en 5–7 días el esteroide sistémico en un síndrome DRESS, precipitando recaída visceral severa y miocarditis eosinofílica.",
                    "Omitir la valoración oftalmológica urgente y diaria en un paciente con SJS/NET, derivando en simbléfaron y ceguera irreversible.",
                    "Tomar la biopsia para inmunofluorescencia directa (IFD) de una lesión vasculítica antigua (>48–72 h) o fijarla en formol en lugar de medio de Michel.",
                    "Retrasar el desbridamiento quirúrgico en sospecha clínica de fascitis necrotizante esperando un puntaje LRINEC alto o estudios de imagen avanzados.",
                ],
                "perlas": [
                    "La latencia separa los SCARs: AGEP aparece en 1–4 días, SJS/NET en 4–28 días y DRESS tras 2–8 semanas del fármaco culpable.",
                    "Ante dolor cutáneo desproporcionado, mucosas erosionadas o signo de Nikolsky positivo, actúa de inmediato como urgencia dermatológica mayor.",
                    "La doble biopsia en vasculitis exige H&E de lesión de 24–48 h más IFD de lesión fresca <24 h en medio de Michel, siempre junto con EGO.",
                    "En dermatomiositis del adulto, los anticuerpos anti-TIF1-γ obligan a buscar neoplasia oculta y los anti-MDA5 alertan sobre EPID rápidamente progresiva.",
                    "El penfigoide ampolloso produce ampollas tensas con Nikolsky negativo en ancianos (revisar inhibidores DPP-4), a diferencia del pénfigo vulgar flácido con erosiones orales.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 4 de Medicina Interna R3 con Dermatología en Medicina Interna. En hospitalización, saber leer la piel te permite detectar en segundos una farmacodermia mortal, una vasculitis sistémica, una neoplasia oculta o una infección angioinvasiva.",
                "puentes": [
                    "Iniciaremos con la semiología cutánea de alto rendimiento, el uso de la diascopia y las banderas rojas que separan un exantema simple de una urgencia.",
                    "En la segunda sección dominaremos Stevens-Johnson y necrólisis epidérmica tóxica, aplicando SCORTEN, soporte en unidad de quemados y terapias inmunomoduladoras.",
                    "A continuación contrastaremos el síndrome DRESS y su descenso lento de esteroides frente a la pustulosis exantemática generalizada aguda.",
                    "Pasaremos después a las claves cutáneas de enfermedades autoinmunes, dermatosis neutrofílicas con patergia y síndromes paraneoplásicos.",
                    "En la quinta sección revisaremos la regla de oro de la doble biopsia en vasculitis cutáneas, las vasculopatías oclusivas retiformes y la calcifilaxis.",
                    "Finalizaremos con pénfigo frente a penfigoide, fascitis necrotizante, infecciones en el inmunocomprometido y estabilización de la eritrodermia.",
                ],
                "cierre": "Cuando exploras la piel y las mucosas con la misma rigurosidad que el corazón o el pulmón, anticipas complicaciones mortales y evitas errores iatrogénicos irreversibles en cada pase de visita.",
            },
            "tarjetas": [
                card("¿Cómo se clasifican SJS, superposición SJS/NET y NET según el porcentaje de superficie corporal desprendida?", "SJS <10 % de superficie corporal, superposición SJS/NET entre 10 y 30 %, y necrólisis epidérmica tóxica (NET) >30 %, habitualmente con >=2 mucosas afectadas."),
                card("¿Cuáles son las 7 variables de 1 punto de la escala pronóstica SCORTEN en SJS/NET?", "Edad >40 años, FC >120 lpm, neoplasia activa, desprendimiento >10 % al día 1, BUN >28 mg/dL, glucosa >252 mg/dL y bicarbonato <20 mEq/L."),
                card("¿Qué dos asociaciones farmacogenómicas HLA predicen SJS/NET grave y con qué fármacos específicos?", "HLA-B*1502 se asocia fuertemente a carbamazepina (ascendencia asiática) y HLA-B*5801 a alopurinol."),
                card("¿Qué diferencia la latencia típica de aparición entre AGEP, SJS/NET y síndrome DRESS?", "AGEP aparece en 1–4 días, SJS/NET entre 4 y 28 días, y el síndrome DRESS tras una latencia prolongada de 2 a 8 semanas."),
                card("¿Por qué el corticosteroide sistémico en síndrome DRESS debe descenderse lentamente durante 6 a 12 semanas?", "Porque el retiro rápido precipita recaídas inflamatorias graves, reactivación de HHV-6 y complicaciones viscerales letales como hepatitis o miocarditis eosinofílica."),
                card("¿Qué hallazgo clínico y de laboratorio define a la pustulosis exantemática generalizada aguda (AGEP)?", "Aparición rápida (1–4 días) de cientos de pústulas estériles no foliculares sobre eritema en pliegues, acompañada de fiebre alta y neutrofilia periférica >7,000/µL."),
                card("¿Por qué está contraindicado desbridar quirúrgicamente una úlcera por pioderma gangrenoso?", "Porque presenta fenómeno de patergia intenso: el trauma quirúrgico dispara inflamación neutrofílica masiva y agranda catastróficamente la úlcera; se trata con inmunosupresión."),
                card("¿Qué implicaciones pronósticas distintas tienen los anticuerpos anti-TIF1-gamma y anti-MDA5 en dermatomiositis?", "Anti-TIF1-gamma señala alto riesgo de neoplasia oculta (exige tamizaje oncológico), mientras anti-MDA5 se asocia a úlceras cutáneas necróticas y EPID rápidamente progresiva."),
                card("¿Cómo debe ejecutarse correctamente la regla de la doble biopsia cutánea en sospecha de vasculitis de pequeño vaso?", "Una biopsia de lesión de 24–48 h en formol para H&E (vasculitis leucocitoclástica) + una biopsia de lesión fresca <24 h en medio de Michel para inmunofluorescencia directa (IFD)."),
                card("¿Qué distingue clínicamente la púrpura palpable de la púrpura retiforme estrellada en el examen cutáneo?", "La púrpura palpable en zonas declives orienta a vasculitis leucocitoclástica inflamatoria, mientras la púrpura retiforme estrellada con necrosis sugiere vasculopatía oclusiva trombótica."),
                card("¿Cuáles son las tres medidas farmacológicas iniciales prioritarias en un paciente con calcifilaxis en hemodiálisis?", "Suspender warfarina, quelantes cálcicos y vitamina D activa; iniciar tiosulfato de sodio IV posdiálisis (25 g 3×/sem); y controlar estrictamente calcio, fósforo, PTH y dolor."),
                card("¿Qué diferencia a las ampollas, el signo de Nikolsky, el compromiso mucoso y la IFD entre pénfigo vulgar y penfigoide ampolloso?", "Pénfigo vulgar: ampollas flácidas, Nikolsky+, erosiones orales precoces e IFD en red intercelular; penfigoide: ampollas tensas en ancianos, Nikolsky-, raras mucosas e IFD lineal basal."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 61 años inició alopurinol hace 4 semanas por gota y acude con fiebre de 39.2 °C, edema facial pronunciado, erupción morbiliforme infiltrada en 70 % de superficie corporal sin erosiones mucosas ni signo de Nikolsky, adenopatías cervicales e inguinales, eosinófilos de 2,600/µL, linfocitos atípicos, ALT 380 U/L y creatinina 2.1 mg/dL. ¿Cuál es el diagnóstico y manejo correcto?",
                    [
                        "Exantema morbiliforme benigno; continuar alopurinol con cetirizina oral",
                        "Síndrome de Stevens-Johnson; indicar desbridamiento quirúrgico inmediato",
                        "Síndrome DRESS definitivo (RegiSCAR >=6); suspender alopurinol inmediatamente, iniciar esteroide sistémico con descenso lento durante 6–12 semanas y vigilar daño hepático, renal y cardiaco",
                        "AGEP; administrar esteroide oral por 3 días y suspender bruscamente",
                    ],
                    2,
                    "Latencia de 4 semanas, edema facial, eosinofilia con linfocitos atípicos, adenopatías y hepatitis/nefritis definen DRESS; exige retiro inmediato del alopurinol y esteroide sistémico con descenso lento 6–12 semanas.",
                ),
                preg(
                    "Una mujer de 49 años tratada con lamotrigina desde hace 18 días ingresa por fiebre, dolor cutáneo intenso, máculas violáceas confluentes con desprendimiento epidérmico en 35 % de superficie corporal (Nikolsky positivo) y erosiones hemorrágicas orales, conjuntivales y genitales. Tiene FC 126 lpm, BUN 32 mg/dL, glucosa 268 mg/dL y HCO3 17 mEq/L. ¿Cuál acción es INCORRECTA en su manejo?",
                    [
                        "Suspender de inmediato lamotrigina y trasladar a unidad de quemados o UCI (SCORTEN elevado)",
                        "Solicitar valoración oftalmológica urgente diaria para prevenir secuelas corneales y ceguera",
                        "Iniciar antibióticos profilácticos de amplio espectro de forma rutinaria sin evidencia de sepsis",
                        "Asegurar soporte térmico, hidratación cuidadosa, analgesia, nutrición y valorar ciclosporina o etanercept temprano",
                    ],
                    2,
                    "En NET el soporte especializado en unidad de quemados y oftalmología diaria son esenciales; los antibióticos profilácticos rutinarios sin sospecha de infección aumentan colonización por MDR y NO reducen mortalidad.",
                ),
                preg(
                    "Un paciente de 39 años recibe amoxicilina-clavulanato hace 48 horas por sinusitis y desarrolla súbitamente fiebre de 38.8 °C, placas eritematosas en axilas, ingles y cuello cubiertas por cientos de pústulas puntiformes no foliculares, mucosas respetadas, leucocitos 19,400/µL con 90 % neutrófilos y función hepática/renal normal. ¿Cuál es el diagnóstico más probable?",
                    [
                        "Pustulosis exantemática generalizada aguda (AGEP); suspender el antibiótico, descartar infección bacteriana en cultivos estériles y tratar con esteroides tópicos y soporte",
                        "Síndrome DRESS clásico por latencia ultracorta",
                        "Necrólisis epidérmica tóxica en fase inicial",
                        "Pénfigo vulgar inducido por betalactámicos",
                    ],
                    0,
                    "La latencia de 1–4 días tras aminopenicilina con pústulas estériles no foliculares en pliegues, fiebre y neutrofilia intensa caracteriza clásicamente a la AGEP.",
                ),
                preg(
                    "Una mujer de 34 años con colitis ulcerosa activa desarrolla en la cara anterior de la pierna una pústula dolorosa que en 5 días crece hasta formar una úlcera de 7 cm con fondo necrótico y borde violáceo sobreelevado y socavado. Cultivos bacterianos y fúngicos negativos; tras un desbridamiento menor en urgencias la úlcera duplicó su tamaño en 48 horas. ¿Cuál es el diagnóstico y conducta indicada?",
                    [
                        "Celulitis abscedada por SARM; programar desbridamiento quirúrgico amplio en quirófano",
                        "Pioderma gangrenoso con fenómeno de patergia; suspender cualquier desbridamiento quirúrgico e iniciar corticosteroides sistémicos (y valorar ciclosporina o anti-TNF) junto con control de la CUCI",
                        "Ectima gangrenoso; indicar amputación supracondílea urgente",
                        "Calcifilaxis urémica; iniciar tiosulfato de sodio IV",
                    ],
                    1,
                    "La úlcera dolorosa de borde violáceo socavado en EII que empeora abruptamente tras trauma quirúrgico (patergia) es patognomónica de pioderma gangrenoso y contraindica el desbridamiento.",
                ),
                preg(
                    "Un varón de 57 años con púrpura palpable simétrica en piernas de 48 horas tras iniciar cefalexina acude a valoración. Presenta creatinina normal pero EGO con 35 eritrocitos/campo dismórficos y proteinuria 2+. Se programa biopsia cutánea diagnóstica. ¿Cuál protocolo de biopsia ofrece mayor rendimiento diagnóstico?",
                    [
                        "Una sola biopsia en formol de una lesión necrótica de 5 días de evolución",
                        "Doble biopsia cutánea: lesión de 24–48 horas en formol para H&E + lesión fresca menor de 24 horas en medio de Michel para inmunofluorescencia directa (IFD)",
                        "Biopsia exclusivamente para IFD fijada en formol al 10 %",
                        "Evitar biopsia y omitir estudio renal porque la púrpura palpable siempre es benigna",
                    ],
                    1,
                    "El estándar de oro es la doble biopsia: H&E en lesión de 24–48 h demuestra vasculitis leucocitoclástica y la IFD en lesión <24 h en medio de Michel preserva los inmunocomplejos (IgA vs IgG/IgM vs pauciinmune).",
                ),
                preg(
                    "Una mujer de 63 años en hemodiálisis crónica y anticoagulada con warfarina por fibrilación auricular acude con placas livedoides violáceas induradas y extremadamente dolorosas en ambos muslos que progresan a úlceras con escaras negras adherentes. Su calcio es 10.4 mg/dL, fósforo 7.2 mg/dL y PTH 940 pg/mL. ¿Cuál es el diagnóstico y pilar terapéutico?",
                    [
                        "Eritema nodoso; indicar AINEs y mantener warfarina",
                        "Penfigoide ampolloso; iniciar dapsona oral",
                        "Calcifilaxis (arteriolopatía urémica calcificante); suspender warfarina, calcio y vitamina D activa, iniciar tiosulfato de sodio IV posdiálisis, intensificar hemodiálisis y controlar dolor/heridas",
                        "Vasculitis por IgA; administrar bolos de ciclofosfamida",
                    ],
                    2,
                    "Las placas livedoides extremadamente dolorosas con escara negra en zonas adiposas de una paciente en diálisis con warfarina e hiperparatiroidismo definen calcifilaxis, que exige retiro de warfarina y tiosulfato de sodio IV.",
                ),
                preg(
                    "Un varón de 78 años con diabetes tipo 2 (inició linagliptina hace 3 meses) presenta prurito intenso seguido de ampollas grandes TENSAS sobre placas eritematosas en tronco y flexuras, con signo de Nikolsky negativo y mucosa oral completamente respetada. ¿Cuál es el diagnóstico más probable y hallazgo esperado en la IFD?",
                    [
                        "Penfigoide ampolloso (probable asociación con inhibidor DPP-4); IFD con depósito lineal de IgG y C3 en la zona de la membrana basal",
                        "Pénfigo vulgar; IFD con patrón intercelular en 'red de gallinero'",
                        "Síndrome de Stevens-Johnson; necrosis epidérmica de espesor total sin depósitos en IFD",
                        "Síndrome de piel escaldada estafilocócica; depósito granular de IgA en papilas dérmicas",
                    ],
                    0,
                    "Anciano con ampollas tensas, Nikolsky negativo, mucosas respetadas y exposición reciente a gliptina (DPP-4i) es el cuadro clásico de penfigoide ampolloso (IFD lineal IgG/C3 en membrana basal).",
                ),
                preg(
                    "Una paciente de 58 años presenta eritema violáceo en párpados superiores, pápulas eritematovioláceas sobre nudillos de manos y debilidad muscular proximal progresiva de 2 meses, con CPK de 1,900 U/L y anticuerpos anti-TIF1-gamma positivos. Además de iniciar inmunosupresión, ¿qué acción es obligatoria para el internista?",
                    [
                        "Descartar únicamente infección urinaria sin estudios de imagen",
                        "Realizar tamizaje oncológico exhaustivo apropiado para edad y sexo (incluyendo TC toracoabdominopélvica y estudios ginecológicos/digestivos) por fuerte asociación con neoplasia oculta",
                        "Suspender toda inmunosupresión porque anti-TIF1-gamma indica enfermedad autolimitada",
                        "Administrar tiosulfato de sodio IV profiláctico",
                    ],
                    1,
                    "La dermatomiositis del adulto —especialmente con positividad de anti-TIF1-gamma— conlleva un riesgo muy elevado de neoplasia oculta subyacente y obliga a tamizaje oncológico dirigido.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta dermatológica crítica: erupción febril, falla multiorgánica y úlcera necrótica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te solicitan valoración urgente de un varón de 54 años que inició alopurinol hace 4 semanas por hiperuricemia asintomática. Ingresa con fiebre de 39.1 °C, edema facial notable, placas eritematosas infiltradas en 65 % de la superficie corporal sin ampollas ni afectación mucosa (Nikolsky negativo), adenopatías cervicales y axilares, eosinófilos de 2,800/µL, linfocitos atípicos y ALT de 460 U/L. ¿Cuál es tu diagnóstico y conducta inicial?",
                        "opciones": [
                            {"t": "Exantema morbiliforme simple; mantener alopurinol y administrar loratadina", "ok": False, "ir": "n1", "fb": "Peligroso: la fiebre alta, edema facial, eosinofilia >1,500, linfocitos atípicos y hepatitis son banderas rojas inequívocas de una farmacodermia grave."},
                            {"t": "Síndrome DRESS (RegiSCAR >=6); suspender alopurinol de inmediato, iniciar prednisona 1 mg/kg/día (o metilprednisolona IV), descartar daño renal/miocarditis y planear descenso lento de 6–12 semanas", "ok": True, "ir": "n2", "fb": "Diagnóstico y manejo de experto: identificaste DRESS por su latencia clásica de 4 semanas y protegiste contra falla hepática y recaídas."},
                            {"t": "Necrólisis epidérmica tóxica; indicar desbridamiento de toda la piel eritematosa", "ok": False, "ir": "n1", "fb": "Incorrecto: no hay desprendimiento epidérmico ni compromiso mucoso, y la latencia con edema facial y eosinofilia corresponde a DRESS."},
                        ],
                    },
                    "n2": {
                        "texto": "A la semana el paciente mejora clínicamente y su ALT cae a 110 U/L, por lo que el equipo tratante propone suspender la prednisona mañana al cumplir 7 días. Al mismo tiempo notas nueva taquicardia de 122 lpm y ligera disnea de esfuerzo. ¿Qué decides?",
                        "opciones": [
                            {"t": "Aprobar la suspensión abrupta de prednisona al día 7 porque la piel ya blanqueó", "ok": False, "ir": "n2", "fb": "Error crítico en DRESS: suspender esteroides precozmente dispara recaídas graves y reactivación viral."},
                            {"t": "Mantener el esteroide con plan de descenso gradual en 6–12 semanas Y solicitar de inmediato ECG, troponina de alta sensibilidad y ecocardiograma para descartar miocarditis eosinofílica asociada a DRESS", "ok": True, "ir": "n3", "fb": "Decisión que salva vidas: preveniste una recaída inflamatoria y buscaste proactivamente miocarditis por DRESS."},
                            {"t": "Reiniciar alopurinol a mitad de dosis para desensibilización rápida", "ok": False, "ir": "n2", "fb": "Contraindicado: la reexposición al fármaco culpable en un SCAR puede ser fulminante y mortal."},
                        ],
                    },
                    "n3": {
                        "texto": "Más tarde en el mismo turno te consultan por otra paciente: mujer de 42 años con enfermedad de Crohn que tras una venopunción en el antebrazo desarrolló una úlcera de 5 cm con fondo purulento-necrótico, dolor extremo y borde violáceo sobreelevado y socavado; cultivos negativos y sin gas en tejidos. Cirugía ofrece llevarla a quirófano para desbridamiento amplio. ¿Qué recomiendas?",
                        "opciones": [
                            {"t": "Aceptar el desbridamiento quirúrgico amplio inmediato para retirar el tejido necrótico", "ok": False, "ir": "n3", "fb": "Catastrófico: en pioderma gangrenoso el fenómeno de patergia hace que el desbridamiento agrande severamente la úlcera."},
                            {"t": "Evitar el desbridamiento quirúrgico por sospecha de pioderma gangrenoso (patergia), realizar biopsia solo si se requiere excluir infección/vasculitis atípica e iniciar corticosteroides sistémicos + manejo de la enfermedad de Crohn", "ok": True, "ir": "fin", "fb": "Criterio clínico R3 impecable: reconociste el borde violáceo socavado y la patergia evitando una iatrogenia quirúrgica devastadora."},
                            {"t": "Iniciar warfarina oral y compresión elástica intensa en el antebrazo", "ok": False, "ir": "n3", "fb": "Incorrecto: no es una úlcera venosa ni trombótica y el trauma mecánico agrava la lesión."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Guardia dermatológica hospitalaria resuelta con excelencia. Manejaste el síndrome DRESS con descenso prolongado, pesquisaste miocarditis eosinofílica y frenaste un desbridamiento contraindicado en pioderma gangrenoso.",
                    },
                },
            },
            "guias": [
                {"nombre": "Creamer D et al. — UK Guidelines for the Management of Stevens-Johnson Syndrome/Toxic Epidermal Necrolysis in Adults (Br J Dermatol)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27317286/"},
                {"nombre": "Shiohara T, Mizukawa Y — Drug-Induced Hypersensitivity Syndrome (DiHS)/DRESS: An Update in Pathogenesis and Management (Allergol Int)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31000444/"},
                {"nombre": "Sidoroff A et al. — Acute Generalized Exanthematous Pustulosis (AGEP): EuroSCAR Study Validation Criteria", "anio": 2001, "url": "https://pubmed.ncbi.nlm.nih.gov/11298732/"},
                {"nombre": "Nigwekar SU et al. — Calciphylaxis (N Engl J Med Review)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29719190/"},
                {"nombre": "Caproni M et al. — Guidelines for the Diagnosis and Treatment of Cutaneous Small-Vessel Vasculitis and Bullous Pemphigoid (JEADV)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35726565/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(4, build_lessons(), anio="R3")

