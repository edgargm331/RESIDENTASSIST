"""Generador de Medicina Interna R3 Bloque 6: Psiquiatría de Enlace, Adicciones y Salud Pública.
Produce apps/study/galeria/mi-r3-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote mi-r3-b6 en mi.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r3-b6-svg-psiquiatria-enlace",
        "Psiquiatría de enlace y urgencias psicofarmacológicas",
        "Depresión/Ansiedad · Riesgo suicida C-SSRS · Catatonia BFCRS · SNM vs Serotoninérgico",
        [
            ("1. Ánimo/Suic.", "PHQ-9/GAD-7, Appelbaum y tamizaje C-SSRS", "Distingue depresión de delirium hipoactivo. En riesgo suicida: vigilancia 1:1, retiro de medios letales y evitar altas sin plan de seguridad."),
            ("2. Catatonia", "Escala Bush-Francis (>=2) y prueba de lorazepam", "Lorazepam 1–2 mg IV/IM produce alivio rápido. Evita antipsicóticos (precipitan catatonia maligna); en disautonomía grave indica TEC urgente."),
            ("3. SNM (D2)", "Inicio en días · Rigidez tubo de plomo · CPK alta", "Bloqueo D2 o retiro brusco de levodopa. Suspender agente, enfriar, hidratar IV; casos graves: bromocriptina VO/SNG y/o dantroleno IV."),
            ("4. Serotonina", "Inicio <24 h · Clonus/hiperreflexia · Hunter", "Exceso 5-HT (ISRS + linezolid/tramadol/IMAO). Suspender fármacos, benzodiacepinas IV y ciproheptadina 12 mg inicial; enfriamiento activo."),
        ],
        nota="Clonus hiperagudo (<24 h) apunta a síndrome serotoninérgico; rigidez en tubo de plomo con CPK masiva a SNM.",
    )
    write_clinical_svg(
        "mi-r3-b6-svg-sustancias-abstinencia",
        "Trastornos por consumo de sustancias en piso (R3)",
        "PAWSS y CIWA-Ar · Delirium tremens · Wernicke · Sobredosis y MOUD (COWS)",
        [
            ("1. Abst. Alcohol", "6–24 h leve · 12–48 h crisis · 48–96 h DT", "PAWSS >=4 predice abstinencia complicada. BZD guiadas por CIWA-Ar (lorazepam/oxazepam en cirrosis); fenobarbital IV si refractaria."),
            ("2. Wernicke B1", "Criterios de Caine (>=2/4) · Tiamina pre-glucosa", "Tríada clásica completa solo en <30 %. En sospecha: tiamina 500 mg IV c/8 h x 2–3 d, luego 250 mg/d + reposición de magnesio."),
            ("3. Opioides", "Naloxona titulada 0.04–0.4 mg IV + ventilación", "Evita precipitar abstinencia severa. Evalúa abstinencia con COWS (>=8–12 para inducción estándar de buprenorfina) y previene fugas AMA."),
            ("4. MOUD y AUD", "Buprenorfina/metadona y naltrexona/acamprosato", "Mantén MOUD basal en dolor agudo hospitalario; usa microinducción Bernese con fentanilo. Acamprosato es seguro en cirrosis (renal puro)."),
        ],
        nota="Tratar abstinencia y vincular al alta con MOUD o terapia AUD abate fugas hospitalarias y mortalidad.",
    )
    write_clinical_svg(
        "mi-r3-b6-svg-preventiva-vacunas",
        "Medicina preventiva del adulto e inmunizaciones",
        "Tamizaje USPSTF · Prevención cuaternaria · Adulto sano · Inmunocompromiso y asplenia",
        [
            ("1. Cáncer", "CCR 45–75 · Mama 40–74 bienal · Pulmón 50–80", "Cérvix: VPH c/5 a (30–65). Próstata 55–69 solo decisión compartida (NO >=70). Evita sobrediagnóstico y valora expectativa de vida >10 a."),
            ("2. Cardio/Infec.", "DM2 >=35 · HTA anual · AAA 65–75 · DXA >=65", "Tamizaje infeccioso universal: VIH (15–65), VHC (18–79) y VHB triple panel. Aspirina primaria grado D en >=60 años; estatinas por riesgo."),
            ("3. Adulto Sano", "PCV20/21 (>=50) · Influenza · RZV (>=50) · VSR", "Tdap una vez + refuerzo c/10 a (y cada embarazo sem 27–36). VSR dosis única >=75 a (o 60–74 alto riesgo). VHB universal 19–59 años."),
            ("4. Inmunocomp.", "Vivas prohibidas si inmunosupresión o CD4 <200", "Inactivadas >=2 sem y vivas >=4 sem antes de inmunosupresión. Asplenia: PCV20/21 + MenACWY + MenB + Hib >=2 sem pre-esplenectomía."),
        ],
        nota="Cada hospitalización es oportunidad para cerrar brechas de tamizaje y aplicar vacunas inactivadas al egreso.",
    )
    write_clinical_svg(
        "mi-r3-b6-svg-determinantes-mexico",
        "Determinantes sociales de la salud y comunidad",
        "Modelo OMS · 5 dimensiones adherencia · Inequidades México · Migración · ECNT y HEARTS",
        [
            ("1. DSS (OMS)", "Estructurales (ingreso/género) e intermediarios", "Los DSS explican 50–80 % de los desenlaces en salud. Tamizar inseguridad alimentaria, vivienda, transporte y alfabetización en salud."),
            ("2. Adherencia", "50 % abandono ECNT al año · 5 dimensiones OMS", "Evalúa sin estigma (PDC >=80 %). Mejora con dosis fija combinada, esquemas simples, técnica teach-back, genéricos y apoyo familiar."),
            ("3. México/Migr.", "Gasto de bolsillo >40 % · Corredor migratorio", "Atención a migrantes sin exigir estatus migratorio (Art. 4). Esquemas portátiles, resumen clínico físico y manejo de trauma, TB y ECNT."),
            ("4. ECNT y CCM", "ENSANUT: >75 % sobrepeso · DM ~18 % · HEARTS", "Determinantes comerciales (NOM-051, impuesto bebidas). Modelo de Atención Crónica + enlace comunitario abaten reingresos evitables a 30 d."),
        ],
        nota="El mejor fármaco fracasa si el paciente no puede costearlo, comprenderlo o sostenerlo en su contexto social.",
    )
    write_clinical_svg(
        "mi-r3-b6-svg-nutricion-avanzada",
        "Nutrición clínica avanzada y post-bariátrica (R3)",
        "NRS-2002 y GLIM · Soporte enteral vs NPT · Realimentación ASPEN · Déficits y dumping",
        [
            ("1. GLIM y NRS", "NRS-2002 >=3 · GLIM >=1 fenotípico + etiológico", "Albúmina y prealbúmina son reactantes negativos de inflamación, NO reflejan nutrición aguda. Evaluar pérdida ponderal, IMC y masa muscular."),
            ("2. NE vs NPT", "NE temprana (<48 h) · 25–30 kcal/kg/d", "Proteína 1.2–1.5 g/kg/d. NPT por CVC si osmolaridad >850–900 mOsm/L; vigilar glucemia 140–180 mg/dL, TG <400, CLABSI e IFALD."),
            ("3. Realiment.", "Pico insulínico -> caída P, K, Mg y tiamina", "Criterios ASPEN: tiamina 100–300 mg IV ANTES de calorías, iniciar 5–20 kcal/kg/d lento, reponer electrolitos y vigilar c/12 h por 3 días."),
            ("4. Bariátrica", "Déficits Fe, B12, Vit D, citrato Ca, B1, Cu/Zn", "Suplementación vitalicia y evitar AINEs/tabaco. Dumping temprano (15–30 min) vs hipoglucemia tardía (1–3 h GLP-1): dieta + acarbosa."),
        ],
        nota="Iniciar lento y vigilar fósforo, magnesio y tiamina previene complicaciones nutricionales iatrogénicas letales.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Psiquiatría de enlace en hospitalización
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b6-psiquiatria-enlace",
            "titulo": "Psiquiatría de enlace en hospitalización",
            "subtitulo": "Depresión mayor, trastornos de ansiedad, riesgo suicida, catatonia, síndrome neuroléptico maligno y síndrome serotoninérgico",
            "anio": "R3",
            "bloque": 6,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Depresión mayor y ansiedad en hospitalización, riesgo suicida C-SSRS, catatonia con prueba de lorazepam, SNM y síndrome serotoninérgico",
            "minutos": 20,
            "preguntaInicial": "Ingresa a piso un varón de 56 años tratado con escitalopram que recibió linezolid IV hace 14 horas por neumonía nosocomial; desarrolla agitación, fiebre de 39.2 °C, diaforesis profusa y clonus espontáneo en tobillos: ¿cómo lo distingues en minutos del síndrome neuroléptico maligno y la catatonia maligna para iniciar la intervención que salva su vida?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Hasta un tercio de los pacientes internados en servicios de Medicina Interna padece un trastorno psiquiátrico primario o neuropsiquiátrico secundario que prolonga la estancia, reduce la adherencia y multiplica la morbimortalidad. La psiquiatría de enlace exige al internista R3 diferenciar depresión mayor de delirium hipoactivo, estratificar con rigor el riesgo suicida y la capacidad de decisión, y reconocer sin demora tres emergencias neuropsiquiátricas de alta letalidad: la catatonia, el síndrome neuroléptico maligno y el síndrome serotoninérgico.",
                "secciones": [
                    {
                        "titulo": "Depresión mayor en el paciente hospitalizado: diagnóstico diferencial y selección de antidepresivos",
                        "rotulos": [
                            "Criterios cognitivo-afectivos vs somáticos",
                            "Diagnóstico diferencial médico y farmacológico",
                            "Selección segura de antidepresivos por comorbilidad",
                            "Efectos adversos críticos en piso médico",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-psiquiatria-enlace",
                            "Mapa integrador de psiquiatría de enlace: depresión, ansiedad, riesgo suicida, catatonia, SNM y síndrome serotoninérgico.",
                        ),
                        "puntos": [
                            "Diagnosticar depresión mayor (DSM-5-TR: >=5 síntomas durante >=2 semanas con ánimo deprimido o anhedonia) en hospitalizados exige cautela, pues fatiga, insomnio y anorexia se confunden con enfermedad médica. Los síntomas cognitivo-afectivos —anhedonia persistente, desesperanza, culpa excesiva, inutilidad e ideación de muerte— ofrecen mayor especificidad; PHQ-2 y PHQ-9 (>=10) facilitan el tamizaje.",
                            "Antes de diagnosticar depresión primaria descarta causas reversibles y simuladores frecuentes. El delirium hipoactivo es el error más común en ancianos y se distingue por inicio agudo, curso fluctuante e inatención en la escala CAM. Evalúa también hipotiroidismo, anemia, déficit de B12, hipercalcemia, neoplasia oculta, EVC y fármacos depresógenos como esteroides, interferón o efavirenz.",
                            "El antidepresivo se selecciona según comorbilidades, interacciones CYP450 y seguridad. Sertralina es primera línea en cardiopatía isquémica e insuficiencia cardiaca por seguridad cardiovascular; escitalopram tiene perfil limpio vigilando QTc; mirtazapina ayuda ante insomnio, náusea o caquexia oncológica; y duloxetina o venlafaxina aportan beneficio dual cuando coexiste dolor neuropático crónico.",
                            "Todo antidepresivo hospitalario exige vigilar riesgos específicos: los ISRS causan SIADH con hiponatremia en las primeras 2–4 semanas (sobre todo en ancianos con tiazidas) y elevan el sangrado digestivo combinados con AINEs, antiagregantes o anticoagulantes. Evita antidepresivos tricíclicos y paroxetina en adultos mayores por carga anticolinérgica y delirium.",
                        ],
                    },
                    {
                        "titulo": "Trastornos de ansiedad, estrés hospitalario y manejo seguro de la agitación aguda",
                        "rotulos": [
                            "Ansiedad primaria vs descompensación orgánica",
                            "Estrategias farmacológicas y Criterios de Beers",
                            "Desescalada verbal y abordaje de agitación",
                            "Vigilancia electrocardiográfica en psicofármacos",
                        ],
                        "puntos": [
                            "La ansiedad generalizada (GAD-7 >=10), crisis de pánico y estrés agudo o post-UCI son frecuentes en piso y amplifican disnea o dolor torácico. Ante ansiedad súbita descarta siempre causas orgánicas agudas: hipoxemia, tromboembolia pulmonar, síndrome coronario, hipoglucemia, arritmias, tirotoxicosis, acatisia por metoclopramida o antipsicóticos, y abstinencia de alcohol o benzodiacepinas.",
                            "El manejo de base en ansiedad persistente combina intervención psicológica breve con ISRS (sertralina, escitalopram) o IRSN (venlafaxina, duloxetina), advirtiendo latencia de 2 a 6 semanas. En ancianos, las benzodiacepinas deben evitarse conforme a Criterios de Beers porque precipitan delirium, caídas, fractura de cadera, depresión respiratoria en EPOC y dependencia rápida.",
                            "En agitación psicomotriz aguda prioriza seguridad mediante desescalada verbal empática, reducción de estímulos, reorientación y corrección de precipitantes como retención urinaria, dolor o hipoxia. Si fracasa la contención verbal y existe riesgo físico, usa psicofármacos en dosis mínimas eficaces; reserva sujeción mecánica como último recurso con reevaluación horaria documentada.",
                            "Al usar antipsicóticos para agitación o delirium peligroso (haloperidol, olanzapina, quetiapina) revisa siempre el ECG basal, corrige K+ y Mg2+ y vigila QTc (evitar haloperidol IV o ziprasidona si QTc >500 ms o aumento >60 ms). En enfermedad de Parkinson o demencia por cuerpos de Lewy están proscritos haloperidol y risperidona.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 74 años hospitalizada por neumonía recibe metoclopramida IV c/8 h y desarrolla inquietud motora intensa, incapacidad para permanecer acostada y sensación subjetiva de angustia, con SpO2 96 % y ECG normal. ¿Cuál es el diagnóstico más probable y la conducta correcta?",
                            "respuesta": "Acatisia aguda inducida por bloqueo dopaminérgico de metoclopramida, frecuentemente confundida con ansiedad o agitación deliriosa. La conducta es suspender metoclopramida (evitar haloperidol que la empeora) y administrar propranolol en dosis baja o una dosis breve de benzodiacepina/difenhidramina si no hay contraindicación.",
                        },
                    },
                    {
                        "titulo": "Estratificación del riesgo suicida, seguridad ambiental y capacidad de decisión",
                        "rotulos": [
                            "Evaluación estructurada con escala C-SSRS",
                            "Factores de riesgo dinámicos en medicina interna",
                            "Precauciones ambientales y plan de seguridad",
                            "Capacidad de decisión (modelo de Appelbaum)",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-psiquiatria-enlace-snm",
                            "Infografía clínica de psiquiatría de enlace: riesgo suicida, algoritmos de catatonia, síndrome neuroléptico maligno y síndrome serotoninérgico.",
                        ),
                        "puntos": [
                            "Preguntar de manera directa y empática sobre ideación suicida no aumenta el riesgo; es una obligación clínica ante depresión, sobredosis intencional, dolor refractario o desesperanza. La escala Columbia (C-SSRS) estratifica desde deseo pasivo hasta ideación activa con método, intención, plan o conducta preparatoria reciente, guiando con precisión la vigilancia hospitalaria.",
                            "El riesgo suicida en piso se eleva tras diagnósticos graves recientes (cáncer, VIH, amputación), dolor crónico, trastornos por sustancias, aislamiento, acceso a medios letales e intento previo grave. Los 'contratos de no suicidio' carecen de validez clínica o legal y jamás sustituyen valoración psiquiátrica formal ni protección activa.",
                            "Ante riesgo suicida alto instaura precauciones ambientales inmediatas: observación continua 1:1, retiro de punzocortantes, cables, cinturones, bolsas y fármacos personales, y aseguramiento de ventanas. Antes del egreso confirma estabilidad con psiquiatría de enlace, elabora un plan de seguridad escrito y restringe el acceso domiciliario a medios letales.",
                            "Si un paciente rechaza manejo vital o pide alta voluntaria, evalúa su capacidad de decisión —específica de cada acto y distinta a competencia jurídica— con los cuatro pilares de Appelbaum: comprensión, apreciación, razonamiento y comunicación de elección. En México, la Ley General de Salud (reforma 2022) prioriza consentimiento informado y limita el internamiento involuntario a peligro inminente documentado.",
                        ],
                    },
                    {
                        "titulo": "Catatonia en el hospital general: reconocimiento clínico, escala Bush-Francis y tratamiento",
                        "rotulos": [
                            "Etiologías médicas y neuropsiquiátricas",
                            "Criterios DSM-5-TR y escala Bush-Francis",
                            "Prueba diagnóstica y terapia con lorazepam",
                            "Catatonia maligna y terapia electroconvulsiva",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-psiquiatria-enlace",
                            "Algoritmo diagnóstico y terapéutico de la catatonia hospitalaria frente a delirium, SNM y encefalitis autoinmune.",
                        ),
                        "puntos": [
                            "La catatonia es un síndrome neuropsiquiátrico psicomotor frecuentemente subdiagnosticado en pisos de Medicina Interna y confundido con delirium hipoactivo, mutismo acinético o depresión grave. Aunque históricamente se asoció a esquizofrenia, hoy es más prevalente en trastornos afectivos (bipolar y depresión mayor) y en al menos 20 a 30 % de los casos hospitalarios responde a etiologías médicas: encefalitis autoinmune anti-NMDA, lupus neuropsiquiátrico, infecciones del sistema nervioso central, uremia, hiponatremia y retiro abrupto de benzodiacepinas o clozapina.",
                            "El diagnóstico DSM-5-TR exige al menos tres de doce signos psicomotores cardinales: estupor, catalepsia, flexibilidad cérea, mutismo, negativismo, mantenimiento de posturas, manierismos, estereotipias, agitación no influida por estímulos externos, muecas, ecolalia y ecopraxia. La escala de evaluación de catatonia de Bush-Francis (BFCRS) utiliza los primeros catorce ítems como tamizaje (positivo con dos o más signos) y veintitrés ítems para cuantificar gravedad y monitorear objetivamente la respuesta al tratamiento.",
                            "La prueba terapéutica con lorazepam (1 a 2 mg por vía intravenosa, intramuscular o sublingual) confirma el diagnóstico al producir una resolución espectacular —aunque transitoria— de mutismo, rigidez y estupor en diez a treinta minutos en 70 a 80 % de los pacientes. Confirmada la respuesta, se programa lorazepam en horario fijo (habitualmente 1 a 2 mg cada 6 a 8 horas, escalando en casos refractarios hasta 8 a 24 mg diarios bajo monitoreo respiratorio) mientras se trata la causa médica subyacente y se evita tromboembolia, úlceras por presión y deshidratación.",
                            "Una regla de seguridad inquebrantable en catatonia es suspender y evitar antipsicóticos —en especial bloqueadores D2 de alta potencia—, pues pueden precipitar catatonia maligna, una emergencia letal caracterizada por fiebre elevada, hipertensión lábil, taquicardia, diaforesis y rigidez extrema clínicamente indistinguible del síndrome neuroléptico maligno. Ante catatonia maligna o falta de respuesta tras cuarenta y ocho a setenta y dos horas de lorazepam en dosis adecuadas, la terapia electroconvulsiva (TEC) urgente es el tratamiento definitivo de elección.",
                        ],
                    },
                    {
                        "titulo": "Síndrome neuroléptico maligno (SNM): fisiopatología, criterios y manejo intensivo",
                        "rotulos": [
                            "Desencadenantes dopaminérgicos y curso temporal",
                            "Tétrada clínica y hallazgos de laboratorio",
                            "Soporte crítico y prevención de rabdomiólisis",
                            "Terapia farmacológica específica y reinicio seguro",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-psiquiatria-enlace-snm",
                            "Comparación operativa entre síndrome neuroléptico maligno, síndrome serotoninérgico y catatonia maligna en hospitalización.",
                        ),
                        "puntos": [
                            "El síndrome neuroléptico maligno es una reacción idiosincrática grave mediada por hipoactividad dopaminérgica central abrupta en vías nigroestriatal e hipotalámica. Se desencadena clásicamente por antipsicóticos típicos de alta potencia (haloperidol, flufenazina), pero también por antipsicóticos atípicos (olanzapina, risperidona, clozapina), antieméticos antidopaminérgicos (metoclopramida, prometazina) y por la suspensión súbita de levodopa o agonistas dopaminérgicos en pacientes con enfermedad de Parkinson hospitalizados en ayuno. Su instauración es característicamente subaguda, evolucionando durante veinticuatro horas hasta dos semanas.",
                            "La tétrada clásica integra alteración del estado mental (delirium agitado que progresa a estupor o coma), rigidez muscular generalizada en 'tubo de plomo' con hiporreflexia o bradicinesia, hipertermia frecuentemente superior a 38.5–40 °C y disautonomía florida (taquicardia, presión arterial lábil, diaforesis y taquipnea). En el laboratorio destacan elevación marcada de creatina fosfocinasa (CPK usualmente >1,000 y con frecuencia >10,000 U/L por rabdomiólisis), leucocitosis neutrofílica sin infección, mioglobinuria con lesión renal aguda, elevación de transaminasas y descenso del hierro sérico.",
                            "El manejo inmediato exige suspender el agente bloqueador D2 (o restituir de inmediato levodopa si se trató de abstinencia dopaminérgica), trasladar al paciente a unidad de cuidados intensivos y establecer soporte intensivo: enfriamiento físico activo, hidratación intravenosa vigorosa con cristaloides para proteger contra necrosis tubular por mioglobina, corrección electrolítica, profilaxis antitrombótica y benzodiacepinas intravenosas para reducir agitación y tono muscular. Los antipiréticos como paracetamol carecen de eficacia porque la hipertermia es periférica y central no mediada por prostaglandinas.",
                            "En cuadros moderados a graves o refractarios al soporte inicial se indica farmacoterapia dirigida: bromocriptina (agonista D2, 2.5 a 5 mg vía oral o por sonda cada 8 horas, manteniendo al menos diez días y retirando gradualmente para evitar recaída) y/o dantroleno intravenoso (relajante directo del retículo sarcoplásmico a 1–2.5 mg/kg cada 6 horas, máximo 10 mg/kg/día, útil si hay rigidez extrema e hipertermia severa). Tras la resolución clínica y normalización de CPK, cualquier reinicio imprescindible de antipsicótico debe diferirse al menos dos semanas empleando un agente atípico de baja potencia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 68 años con enfermedad de Parkinson ingresa por colecistitis y permanece 72 horas en ayuno sin recibir su levodopa/carbidopa habitual. Desarrolla fiebre de 39.6 °C, rigidez en tubo de plomo, presión arterial fluctuante y CPK de 14,200 U/L. ¿Cuál es el diagnóstico y la intervención específica prioritaria?",
                            "respuesta": "Síndrome parkinsonismo-hiperpirexia (variante clínica indistinguible del SNM inducida por retiro súbito de dopaminérgicos). La intervención prioritaria junto con enfriamiento e hidratación intensiva es restituir inmediatamente levodopa/carbidopa por sonda nasogástrica (o rotigotina transdérmica/bromocriptina) y evitar antipsicóticos o metoclopramida.",
                        },
                    },
                    {
                        "titulo": "Síndrome serotoninérgico: criterios de Hunter, diferenciación clínica y terapéutica",
                        "rotulos": [
                            "Interacciones farmacológicas de alto riesgo",
                            "Criterios diagnósticos de toxicidad de Hunter",
                            "Contraste fisiopatológico con el SNM",
                            "Benzodiacepinas, ciproheptadina y control térmico",
                        ],
                        "puntos": [
                            "El síndrome serotoninérgico es una toxicidad predecible y dependiente de dosis provocada por hiperestimulación de receptores postsinápticos 5-HT1A y 5-HT2A en el sistema nervioso central y periférico. En hospitales de Medicina Interna surge típicamente dentro de las primeras seis a veinticuatro horas tras iniciar, escalar o combinar fármacos serotoninérgicos: ISRS o IRSN junto con linezolid (inhibidor débil de la MAO), azul de metileno, tramadol, fentanilo, meperidina, dextrometorfano, ondansetrón, triptanos, litio o hierba de San Juan.",
                            "Los Criterios de Toxicidad de Hunter constituyen la regla diagnóstica con mayor sensibilidad (84 %) y especificidad (97 %): en presencia de un agente serotoninérgico basta cumplir cualquiera de cinco condiciones —clonus espontáneo; clonus inducible más agitación o diaforesis; clonus ocular más agitación o diaforesis; temblor más hiperreflexia; o hipertonía con temperatura mayor a 38 °C más clonus ocular o inducible—. La tríada fisiopatológica abarca alteración mental, hiperactividad autonómica (midriasis, taquicardia, diaforesis, ruidos intestinales hiperactivos y diarrea) y excitabilidad neuromuscular.",
                            "Diferenciar con precisión síndrome serotoninérgico de SNM evita errores terapéuticos fatales. Mientras el SNM evoluciona durante días con bradicinesia, hiporreflexia, rigidez difusa en tubo de plomo y ruidos intestinales normales o disminuidos, el síndrome serotoninérgico estalla en horas tras el cambio farmacológico con hiperreflexia marcada y clonus predominante en extremidades inferiores, midriasis y peristalsis aumentada. Asimismo, el síndrome anticolinérgico se diferencia por piel seca y roja, retención urinaria, ausencia de diaforesis y ruidos intestinales abolidos.",
                            "La mayoría de los casos leves a moderados resuelve en veinticuatro a setenta y dos horas tras suspender todos los agentes serotoninérgicos y administrar soporte hídrico, enfriamiento externo y benzodiacepinas intravenosas (diazepam o lorazepam) para controlar agitación, temblor e hiperactividad autonómica. En cuadros moderados a graves se agrega ciproheptadina (antagonista 5-HT2A vía oral o por sonda nasogástrica: dosis de carga de 12 mg seguida de 2 mg cada 2 horas hasta respuesta clínica o 4–8 mg cada 6 horas). Si la temperatura supera 41.1 °C se impone intubación inmediata con relajación neuromuscular no despolarizante (rocuronio/vecuronio), evitando succinilcolina por riesgo de hiperkalemia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diagnóstico diferencial operativo de urgencias neuropsiquiátricas en piso",
                    "columnas": ["Entidad", "Inicio y fármaco clave", "Hallazgo neuromuscular pivote", "Tratamiento específico prioritario"],
                    "filas": [
                        ["Síndrome serotoninérgico", "<24 h (ISRS + linezolid, tramadol, IMAO, fentanilo)", "Clonus espontáneo/inducible e hiperreflexia (predominio piernas)", "Suspender agente + BZD IV + ciproheptadina 12 mg carga + enfriamiento"],
                        ["Síndrome neuroléptico maligno", "Días a 2 sem (antipsicóticos, metoclopramida, retiro levodopa)", "Rigidez en tubo de plomo + bradicinesia/hiporreflexia + CPK masiva", "Suspender D2 (o dar levodopa) + UCI/hidratación + bromocriptina/dantroleno"],
                        ["Catatonia / Catatonia maligna", "Horas a semanas (afectivo, anti-NMDA, LES, retiro BZD)", "Estupor, mutismo, negativismo, flexibilidad cérea (BFCRS >=2)", "Prueba de lorazepam 1–2 mg IV/IM; evitar antipsicóticos; TEC si maligna"],
                        ["Síndrome anticolinérgico", "Horas (tricíclicos, difenhidramina, biperideno, escopolamina)", "Sin rigidez ni clonus; piel seca/roja, midriasis, íleo y globo vesical", "Suspender agente + BZD IV; fisostigmina solo si QRS normal y supervisión"],
                        ["Hipertermia maligna", "Minutos a horas (anestésicos halogenados, succinilcolina)", "Rigidez maseterina/generalizada + hipercapnia (EtCO2 alto) + acidosis", "Suspender anestésico + dantroleno IV 2.5 mg/kg bolo + enfriamiento"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar haloperidol u otros antipsicóticos en un paciente con sospecha de catatonia, lo cual puede precipitar catatonia maligna mortal.",
                    "Confiar en un 'contrato de no suicidio' verbal o dar de alta a un paciente con ideación suicida activa sin valoración psiquiátrica ni plan de seguridad.",
                    "Prescribir linezolid, tramadol o azul de metileno a un paciente hospitalizado que recibe ISRS/IRSN sin vigilar signos de toxicidad serotoninérgica.",
                    "Suspender bruscamente levodopa por ayuno perioperatorio en enfermedad de Parkinson sin plan enteral o transdérmico, desencadenando síndrome parkinsonismo-hiperpirexia.",
                ],
                "perlas": [
                    "En pacientes hospitalizados, los síntomas cognitivo-afectivos (anhedonia, desesperanza, culpa) discriminan depresión mucho mejor que fatiga o anorexia.",
                    "La escala de Appelbaum evalúa capacidad médica para una decisión específica; tener un diagnóstico psiquiátrico no anula automáticamente dicha capacidad.",
                    "Un paciente con mutismo, estupor y negativismo merece una prueba de lorazepam 1–2 mg IV/IM antes de atribuir el cuadro a depresión refractaria o sepsis.",
                    "En los criterios de Hunter, la presencia de clonus espontáneo tras exposición serotoninérgica basta por sí sola para confirmar síndrome serotoninérgico.",
                    "Tanto en SNM como en síndrome serotoninérgico los antipiréticos convencionales son ineficaces porque la fiebre deriva de hiperactividad muscular y central, no de prostaglandinas.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al sexto bloque de Medicina Interna R3. Iniciaremos con psiquiatría de enlace en hospitalización, una frontera clínica decisiva donde el internista debe reconocer desde depresión encubierta y riesgo suicida hasta emergencias neuropsiquiátricas de altísima letalidad.",
                "puentes": [
                    "Comencemos por distinguir la depresión mayor de los síntomas somáticos de la enfermedad médica y elegir antidepresivos seguros según cada comorbilidad.",
                    "A continuación abordaremos la ansiedad hospitalaria, la acatisia inadvertida y el manejo seguro y escalonado de la agitación aguda.",
                    "Pasemos ahora a la estratificación estructurada del riesgo suicida con la escala Columbia y la valoración clínica de la capacidad de decisión.",
                    "Revisemos la catatonia en el hospital general, su evaluación mediante la escala Bush-Francis y el poder diagnóstico de la prueba de lorazepam.",
                    "Analicemos en profundidad el síndrome neuroléptico maligno, su variante por retiro de levodopa y las indicaciones de bromocriptina y dantroleno.",
                    "Cerraremos dominando los criterios de Hunter para síndrome serotoninérgico y las claves definitivas para distinguirlo en minutos del SNM.",
                ],
                "cierre": "Dominar la psiquiatría de enlace te protege contra diagnósticos tardíos devastadores: recuerda siempre evaluar capacidad y riesgo suicida con rigor, probar lorazepam ante sospecha de catatonia y distinguir el clonus hiperagudo serotoninérgico de la rigidez en tubo de plomo del SNM.",
            },
            "tarjetas": [
                card("En un paciente hospitalizado con enfermedad médica crónica, ¿qué síntomas tienen mayor especificidad para diagnosticar depresión mayor frente a enfermedad física?", "Los síntomas cognitivo-afectivos: anhedonia persistente, desesperanza, culpa excesiva, sentimientos de inutilidad e ideación de muerte (más que fatiga o anorexia)."),
                card("¿Qué antidepresivo es primera línea en pacientes con cardiopatía isquémica reciente y qué electrolito debe vigilarse al iniciar ISRS en ancianos?", "Sertralina por su seguridad cardiovascular y bajas interacciones; debe vigilarse sodio sérico por riesgo de hiponatremia por SIADH en las primeras 2–4 semanas."),
                card("¿Qué efecto adverso extrapiramidal inducido por metoclopramida o antipsicóticos suele confundirse con ansiedad aguda en piso?", "La acatisia aguda (inquietud motora interna e incapacidad para permanecer quieto); se trata suspendiendo el fármaco y usando propranolol o BZD breve, evitando haloperidol."),
                card("¿Cuáles son los cuatro pilares del modelo de Appelbaum para evaluar la capacidad de toma de decisiones médicas?", "Comprender la información médica relevante, apreciar la situación y consecuencias, razonar entre opciones y expresar consistentemente una elección."),
                card("¿Cuál es la validez clínica y legal de un 'contrato de no suicidio' en un paciente hospitalizado con ideación suicida activa?", "Nula: no reduce el riesgo suicida ni sustituye la escala C-SSRS, la vigilancia 1:1, las precauciones ambientales ni la valoración psiquiátrica formal."),
                card("¿Cuántos signos requiere el tamizaje positivo de catatonia en la escala Bush-Francis (BFCRS) y cuál es la prueba terapéutica inicial de elección?", "Dos o más signos de los primeros 14 ítems (DSM-5-TR exige >=3 de 12); la prueba diagnóstica y terapéutica inicial es lorazepam 1–2 mg IV, IM o SL."),
                card("¿Por qué están contraindicados los antipsicóticos en catatonia y cuál es el tratamiento definitivo de la catatonia maligna refractaria?", "Porque el bloqueo D2 puede precipitar catatonia maligna o SNM; el tratamiento definitivo de elección en catatonia maligna o refractaria a lorazepam es la terapia electroconvulsiva (TEC)."),
                card("¿Qué desencadenante no antipsicótico puede producir un cuadro clínico indistinguible del síndrome neuroléptico maligno en hospitalización?", "La suspensión brusca de levodopa o agonistas dopaminérgicos (síndrome parkinsonismo-hiperpirexia) o el uso de antieméticos antidopaminérgicos como metoclopramida."),
                card("¿Cuáles son los dos agentes farmacológicos específicos utilizados en síndrome neuroléptico maligno moderado a grave además del soporte intensivo?", "Bromocriptina (agonista D2, 2.5–5 mg VO/SNG c/8 h) y/o dantroleno IV (1–2.5 mg/kg c/6 h) para rigidez extrema e hipertermia refractaria."),
                card("¿Cuál es la regla diagnóstica de mayor precisión para síndrome serotoninérgico y qué hallazgo único basta para confirmarlo tras exposición farmacológica?", "Los Criterios de Toxicidad de Hunter (sensibilidad 84 %, especificidad 97 %); la presencia de clonus espontáneo basta por sí sola para el diagnóstico."),
                card("¿Qué antibiótico hospitalario frecuente actúa como inhibidor débil de la MAO y puede precipitar síndrome serotoninérgico en pacientes que toman ISRS?", "Linezolid (al igual que azul de metileno, tramadol, fentanilo y meperidina al combinarse con ISRS o IRSN)."),
                card("¿Cuál es el antagonista 5-HT2A indicado en síndrome serotoninérgico moderado-grave y su dosis de carga habitual?", "Ciproheptadina vía oral o por sonda nasogástrica: dosis de carga de 12 mg, seguida de 2 mg cada 2 horas hasta respuesta clínica (o 4–8 mg c/6 h)."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 61 años hospitalizado por celulitis recibe fluoxetina desde hace meses y se inicia linezolid IV por sospecha de SARM. A las 16 horas presenta temperatura de 39.4 °C, diaforesis profusa, agitación, ruidos intestinales hiperactivos, midriasis y clonus espontáneo bilateral en tobillos. ¿Cuál es el diagnóstico y tratamiento específico prioritario?",
                    [
                        "Síndrome serotoninérgico por interacción fluoxetina-linezolid; suspender ambos, iniciar enfriamiento, benzodiacepinas IV y ciproheptadina 12 mg de carga VO/SNG",
                        "Síndrome neuroléptico maligno; administrar bromocriptina y haloperidol IV para la agitación",
                        "Catatonia maligna; iniciar lorazepam y continuar linezolid por 7 días",
                        "Crisis anticolinérgica central; administrar fisostigmina IV y suspender antibióticos",
                    ],
                    0,
                    "El inicio hiperagudo (<24 h) tras combinar ISRS + linezolid con clonus espontáneo, diaforesis y peristalsis aumentada cumple criterios de Hunter para síndrome serotoninérgico; el manejo incluye retiro de agentes, BZD IV y ciproheptadina.",
                ),
                preg(
                    "Una mujer de 48 años con trastorno bipolar ingresa por deshidratación; permanece inmóvil, en mutismo absoluto, con mirada fija, adopta posturas mantenidas en brazos al moverlos (catalepsia) y resiste activamente la apertura ocular (negativismo). Signos vitales estables y TAC craneal normal. ¿Cuál es la conducta inmediata más apropiada?",
                    [
                        "Administrar haloperidol 5 mg IM para romper el negativismo y estimular la comunicación",
                        "Realizar una prueba diagnóstica y terapéutica con lorazepam 1–2 mg IV o IM y evaluar respuesta con escala Bush-Francis",
                        "Iniciar sertralina 50 mg VO y esperar cuatro semanas antes de revalorar",
                        "Colocar sujeción mecánica profiláctica e iniciar antibióticos de amplio espectro únicamente",
                    ],
                    1,
                    "Cumple criterios de catatonia (estupor, mutismo, catalepsia, negativismo). La prueba de lorazepam confirma el síndrome y suele revertirlo rápidamente; los antipsicóticos están contraindicados por riesgo de catatonia maligna.",
                ),
                preg(
                    "Un varón de 52 años inició haloperidol hace 6 días por psicosis aguda. Acude a urgencias con confusión fluctuante, temperatura de 40.1 °C, presión arterial entre 90/55 y 175/100 mmHg, rigidez difusa en tubo de plomo, reflejos osteotendinosos disminuidos y CPK de 19,500 U/L. ¿Qué característica distingue con mayor claridad este cuadro del síndrome serotoninérgico?",
                    [
                        "La presencia de fiebre mayor a 39 °C, que nunca ocurre en el síndrome serotoninérgico",
                        "La asociación con hipertensión arterial, ausente en el síndrome serotoninérgico",
                        "El inicio subagudo en días, la rigidez en tubo de plomo con hiporreflexia/bradicinesia y la elevación masiva de CPK",
                        "La alteración del estado mental, que es exclusiva del síndrome neuroléptico maligno",
                    ],
                    2,
                    "El SNM evoluciona en días con rigidez en tubo de plomo, bradicinesia/hiporreflexia y rabdomiólisis marcada, mientras que el síndrome serotoninérgico aparece en <24 h con hiperreflexia y clonus predominante en extremidades inferiores.",
                ),
                preg(
                    "Un paciente de 76 años con antecedente de infarto agudo al miocardio hace 3 meses y osteoartritis tratada con naproxeno presenta episodio depresivo mayor confirmado. ¿Cuál es la prescripción antidepresiva más segura junto con su medida preventiva indispensable?",
                    [
                        "Amitriptilina 75 mg nocturna por su efecto analgésico y sedante en adultos mayores",
                        "Citalopram 60 mg/día por su mínimo efecto sobre el intervalo QTc",
                        "Paroxetina 40 mg/día combinada con alprazolam horario por su bajo riesgo anticolinérgico",
                        "Sertralina iniciando en dosis baja, sustituyendo o protegiendo el AINE con IBP y vigilando sodio sérico a las 2–4 semanas",
                    ],
                    3,
                    "Sertralina es primera línea post-IAM; los ISRS aumentan sangrado GI con AINEs (retirar AINE o añadir IBP) y pueden causar hiponatremia por SIADH en ancianos. Tricíclicos, paroxetina y citalopram >20 mg en >60 años deben evitarse.",
                ),
                preg(
                    "Un varón de 64 años recientemente diagnosticado con cáncer pancreático metastásico comenta durante el pase de visita que 'ya tiene guardadas las pastillas de su casa para acabar con todo al salir del hospital'. ¿Cuál es la secuencia obligatoria del internista?",
                    [
                        "Aplicar tamizaje estructurado C-SSRS, instaurar vigilancia 1:1 con precauciones ambientales, solicitar valoración urgente por psiquiatría de enlace y evitar el alta hasta estabilización",
                        "Hacerle firmar un contrato escrito de no suicidio y darle de alta con cita ambulatoria en tres semanas",
                        "Evitar preguntarle por planes específicos para no reforzar la ideación autolesiva",
                        "Prescribir alprazolam al egreso para disminuir la angustia y pedirle a la familia que lo llame por teléfono",
                    ],
                    0,
                    "Ideación suicida activa con plan y acceso a medios implica riesgo alto: requiere C-SSRS, vigilancia continua 1:1, retiro de medios letales y valoración urgente de psiquiatría de enlace; los contratos de no suicidio carecen de eficacia.",
                ),
                preg(
                    "Un paciente de 59 años con cirrosis descompensada y encefalopatía grado I rechaza una paracentesis diagnóstica urgente pese a fiebre y dolor abdominal; al interrogarlo, no logra repetir para qué sirve el procedimiento ni reconoce que podría morir por peritonitis bacteriana espontánea. Según el modelo de Appelbaum, ¿qué conclusión es correcta?",
                    [
                        "Conserva capacidad plena porque expresó verbalmente un 'no' rotundo",
                        "Carece temporalmente de capacidad para esta decisión específica al fallar comprensión y apreciación; debe involucrarse al representante legal y documentar en expediente",
                        "Debe declararse incapacidad jurídica permanente ante un juez antes de poder tomar cualquier decisión clínica",
                        "La evaluación de capacidad solo puede realizarla un psiquiatra certificado y nunca un médico internista",
                    ],
                    1,
                    "Cualquier médico tratante puede y debe evaluar capacidad de decisión para un acto específico usando Appelbaum (comprensión, apreciación, razonamiento, elección); aquí fallan comprensión y apreciación por encefalopatía reversible.",
                ),
                preg(
                    "Un paciente con catatonia maligna (fiebre de 39.5 °C, taquicardia de 140 lpm, mutismo y rigidez grave) lleva 60 horas recibiendo lorazepam IV a dosis crecientes hasta 12 mg/día sin mejoría clínica ni autonómica. ¿Cuál es la intervención definitiva indicada?",
                    [
                        "Cambiar lorazepam por haloperidol IV en infusión continua",
                        "Suspender lorazepam y administrar únicamente paracetamol horario",
                        "Indicar terapia electroconvulsiva (TEC) urgente junto con soporte hemodinámico en cuidados intensivos",
                        "Iniciar fluoxetina por sonda nasogástrica y esperar dos semanas",
                    ],
                    2,
                    "La catatonia maligna refractaria a dosis adecuadas de lorazepam en 48–72 h tiene alta mortalidad y su tratamiento definitivo de primera línea es la terapia electroconvulsiva (TEC) urgente.",
                ),
                preg(
                    "Un paciente con síndrome serotoninérgico grave desarrolla temperatura central de 41.5 °C, rigidez torácica severa y acidosis metabólica progresiva pese a diazepam IV y enfriamiento externo. ¿Qué manejo de vía aérea y parálisis muscular está indicado?",
                    [
                        "Administrar paracetamol 2 g IV y esperar una hora antes de intubar",
                        "Intubar usando succinilcolina como relajante de primera línea por su inicio ultrarrápido",
                        "Administrar bromocriptina por sonda y evitar sedación profunda",
                        "Intubación endotraqueal inmediata con relajante neuromuscular no despolarizante (ej. rocuronio) para abolir la termogénesis muscular, evitando succinilcolina",
                    ],
                    3,
                    "Con temperatura >41.1 °C en síndrome serotoninérgico se requiere intubación y parálisis neuromuscular no despolarizante para detener la hipertermia muscular letal; succinilcolina debe evitarse por riesgo de hiperkalemia grave asociada a rabdomiólisis.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta nocturna en piso: fiebre, rigidez y confusión tras cambio farmacológico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te solicitan interconsulta a las 02:00 h por un varón de 54 años hospitalizado por osteomielitis de pie diabético. Tiene antecedente de depresión tratada con venlafaxina 150 mg/d y hace 12 horas se inició linezolid IV más tramadol por dolor intenso. Presenta agitación, diaforesis profusa, temperatura de 39.5 °C, FC 132 lpm, TA 168/98 mmHg, pupilas de 6 mm, ruidos intestinales hiperactivos y clonus espontáneo en ambos tobillos. ¿Cuál es tu diagnóstico prioritario?",
                        "opciones": [
                            {"t": "Síndrome neuroléptico maligno agudo por hospitalización prolongada", "ok": False, "ir": "n1", "fb": "El SNM requiere bloqueo dopaminérgico o retiro de levodopa, evoluciona en días y cursa con rigidez en tubo de plomo e hiporreflexia, no con clonus espontáneo hiperagudo."},
                            {"t": "Síndrome serotoninérgico grave por triple combinación (venlafaxina + linezolid + tramadol), confirmado por criterios de Hunter", "ok": True, "ir": "n2", "fb": "Exacto: el inicio en <24 h tras añadir linezolid (IMAO débil) y tramadol sobre venlafaxina, con clonus espontáneo, diaforesis e hiperactividad autonómica cumple criterios de Hunter."},
                            {"t": "Choque séptico por progresión de osteomielitis sin relación con fármacos", "ok": False, "ir": "n1", "fb": "Aunque siempre debes vigilar infección, el choque séptico no explica el clonus espontáneo bilateral, la midriasis ni la hipertensión con hiperreflexia desencadenadas tras linezolid + tramadol."},
                        ],
                    },
                    "n2": {
                        "texto": "Suspendes de inmediato venlafaxina, linezolid y tramadol (rotando antibiótico a daptomicina o vancomicina según función renal). El paciente continúa agitado, tembloroso y con temperatura de 39.8 °C. ¿Cuál es el paquete terapéutico inmediato más adecuado?",
                        "opciones": [
                            {"t": "Enfriamiento físico activo, hidratación IV, benzodiacepinas IV tituladas (diazepam o lorazepam) y carga de ciproheptadina 12 mg VO/SNG", "ok": True, "ir": "n3", "fb": "Manejo de libro: las benzodiacepinas controlan agitación, hipertonía y descarga adrenérgica, mientras ciproheptadina bloquea receptores 5-HT2A junto con soporte térmico e hídrico."},
                            {"t": "Paracetamol 1 g IV cada 6 horas y haloperidol 5 mg IM para controlar la agitación", "ok": False, "ir": "n2", "fb": "Error grave: paracetamol no corrige la hipertermia serotoninérgica y haloperidol puede empeorar la disautonomía, prolongar QTc o confundir el cuadro con rigidez extrapiramidal."},
                            {"t": "Bromocriptina 5 mg por sonda y propranolol IV en bolo inmediato", "ok": False, "ir": "n2", "fb": "Contraindicado: bromocriptina posee actividad serotoninérgica y puede agravar el síndrome; el betabloqueo aislado puede provocar hipotensión brusca en disautonomía lábil."},
                        ],
                    },
                    "n3": {
                        "texto": "A las 48 horas el síndrome serotoninérgico resolvió por completo, pero durante la visita el paciente expresa desesperanza profunda, llanto fácil y confiesa que planea autolesionarse en cuanto salga del hospital porque siente que 'perderá el pie y será una carga'. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {"t": "Pedirle que prometa verbalmente no lastimarse y esperar a que acuda a psiquiatría ambulatoria al egreso", "ok": False, "ir": "n3", "fb": "Peligroso: las promesas o contratos verbales no previenen el suicidio y omitir medidas intrahospitalarias expone al paciente a un desenlace fatal."},
                            {"t": "Reiniciar venlafaxina a doble dosis inmediatamente para mejorar su ánimo esa misma tarde", "ok": False, "ir": "n3", "fb": "Inadecuado: los antidepresivos tardan semanas en actuar, no resuelven una crisis suicida aguda y requieren precaución tras un síndrome serotoninérgico reciente."},
                            {"t": "Estratificar riesgo suicida con escala C-SSRS, activar vigilancia 1:1 y retiro de medios letales en habitación, y solicitar valoración urgente de psiquiatría de enlace", "ok": True, "ir": "n4", "fb": "Excelente: garantizas seguridad inmediata basada en riesgo estructurado mientras integras manejo psiquiátrico y control óptimo del dolor sin opioides serotoninérgicos."},
                        ],
                    },
                    "n4": {
                        "texto": "Cinco días después, tras estabilización psiquiátrica, plan de seguridad estructurado y buen control infeccioso, planean reiniciar tratamiento antidepresivo de mantenimiento compatible con su dolor neuropático diabético y seguro ante futuros antibióticos. ¿Qué conducta refleja mejor práctica de psiquiatría de enlace?",
                        "opciones": [
                            {"t": "Registrar la interacción previa en alergias/alertas del expediente, conciliar fármacos evitando combinaciones con linezolid/tramadol, consensuar inicio gradual con psiquiatría y asegurar seguimiento estrecho post-egreso", "ok": True, "ir": "fin", "fb": "Conducta ejemplar de medicina interna R3: prevención secundaria de interacciones graves, conciliación medicamentosa y transición segura al egreso."},
                            {"t": "Reiniciar venlafaxina junto con tramadol horario al egreso porque ya toleró ciproheptadina", "ok": False, "ir": "n4", "fb": "Repetir combinaciones de alto riesgo serotoninérgico sin conciliación ni alertas expone a recurrencia inmediata."},
                            {"t": "Dar de alta sin ningún plan de seguimiento psiquiátrico ni educación a la familia", "ok": False, "ir": "n4", "fb": "El periodo inmediatamente posterior al egreso hospitalario es de máximo riesgo de recurrencia suicida y requiere seguimiento activo y red de apoyo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con maestría. Identificaste un síndrome serotoninérgico hiperagudo mediante criterios de Hunter, ejecutaste soporte con BZD y ciproheptadina sin fármacos contraindicados y manejaste integralmente una crisis suicida intrahospitalaria.",
                    },
                },
            },
            "guias": [
                {"nombre": "APA — Practice Guideline for the Psychiatric Evaluation of Adults & Delirium/Catatonia Resources", "anio": 2023, "url": "https://www.psychiatry.org/psychiatrists/practice/clinical-practice-guidelines"},
                {"nombre": "NEJM — The Serotonin Syndrome (Boyer EW, Shannon M) & Hunter Toxicity Criteria", "anio": 2005, "url": "https://pubmed.ncbi.nlm.nih.gov/15784664/"},
                {"nombre": "British Association for Psychopharmacology — Evidence-based Consensus Guidelines for Catatonia", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37039026/"},
                {"nombre": "DOF México — Decreto de reforma a la Ley General de Salud en materia de Salud Mental y Adicciones", "anio": 2022, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5652074&fecha=16/05/2022"},
            ],
        },
        # =====================================================================
        # TEMA 2: Trastornos por consumo de sustancias en medicina hospitalaria
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b6-consumo-sustancias-hospitalaria",
            "titulo": "Trastornos por consumo de sustancias en medicina hospitalaria",
            "subtitulo": "Abstinencia alcohólica grave (delirium tremens, escala CIWA-Ar y PAWSS), encefalopatía de Wernicke y trastorno por consumo de opioides",
            "anio": "R3",
            "bloque": 6,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Abstinencia alcohólica grave con PAWSS/CIWA-Ar, delirium tremens, encefalopatía de Wernicke-Korsakoff, sobredosis opioide y terapia MOUD",
            "minutos": 20,
            "preguntaInicial": "Ingresa a piso por neumonía un varón de 49 años con consumo diario de 12 bebidas alcohólicas y antecedente de crisis por abstinencia; a las 36 horas inicia agitación grave, taquicardia de 136 lpm, nistagmo horizontal y refractariedad tras 60 mg de diazepam IV en dos horas: ¿cómo integras fenobarbital, tiamina parenteral y manejo seguro para evitar muerte por delirium tremens y Wernicke?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Los trastornos por consumo de alcohol y opioides son altamente prevalentes en camas de Medicina Interna, ya sea como motivo primario de ingreso o como comorbilidad silenciosa que descompensa cualquier hospitalización médica o quirúrgica. El abordaje moderno del R3 supera el estigma y combina medicina crítica basada en evidencia —prevención y manejo de abstinencia alcohólica grave, delirium tremens y encefalopatía de Wernicke— con el inicio intrahospitalario de farmacoterapia modificadora (buprenorfina, metadona, naltrexona y acamprosato) que reduce drásticamente fugas hospitalarias y mortalidad.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología, cronología clínica y estratificación de abstinencia alcohólica (PAWSS y CIWA-Ar)",
                        "rotulos": [
                            "Desequilibrio GABA-A y glutamato NMDA",
                            "Cronología de abstinencia y delirium tremens",
                            "Predicción de riesgo con escala PAWSS",
                            "Uso correcto y límites de la escala CIWA-Ar",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-sustancias-abstinencia",
                            "Algoritmo hospitalario de abstinencia alcohólica (PAWSS/CIWA-Ar), encefalopatía de Wernicke y manejo integral de opioides.",
                        ),
                        "puntos": [
                            "El consumo crónico de etanol potencia la inhibición GABA-A e inhibe receptores excitatorios NMDA; como neuroadaptación el cerebro reduce receptores GABA-A y sobreexpresa NMDA. Al suspender bruscamente el alcohol en hospitalización desaparece el freno inhibitorio y sobreviene una tormenta glutamatérgica y noradrenérgica causante de temblor, disautonomía, convulsiones y delirium tremens.",
                            "La cronología es superpuesta: síntomas menores (temblor, diaforesis, taquicardia, ansiedad) aparecen entre 6 y 24 horas; crisis convulsivas tónico-clónicas generalizadas y alucinosis alcohólica (alucinaciones con sensorio íntegro) entre 12 y 48 horas; y el delirium tremens (desorientación grave, agitación extrema, fiebre e inestabilidad autonómica) estalla entre 48 y 96 horas, pudiendo prolongarse más de 5 días.",
                            "La escala PAWSS predice con alta precisión abstinencia moderada-grave o complicada al integrar consumo reciente, episodios previos de abstinencia, convulsiones o DT, sedantes concomitantes, alcoholemia al ingreso >=200 mg/dL y signos autonómicos tempranos. Un PAWSS >=4 identifica alto riesgo y justifica profilaxis o monitoreo intensivo con benzodiacepinas.",
                            "La escala CIWA-Ar cuantifica diez parámetros para titular dosis: <8 abstinencia leve, 8–15 moderada y >=16 grave. Sin embargo, exige paciente comunicativo y sin otras causas de delirium (sepsis, encefalopatía hepática, hipoxemia); en UCI, intubados o confusión mixta emplea RASS o mMINDS en lugar de CIWA-Ar.",
                        ],
                    },
                    {
                        "titulo": "Farmacoterapia de la abstinencia alcohólica: benzodiacepinas, fenobarbital y casos refractarios",
                        "rotulos": [
                            "Régimen guiado por síntomas vs horario fijo",
                            "Selección de benzodiacepina según función hepática",
                            "Fenobarbital IV en abstinencia grave o refractaria",
                            "Papel adyuvante de dexmedetomidina y anticonvulsivos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-abstinencia-wernicke-opioides",
                            "Lámina clínica de abstinencia alcohólica grave, reposición de tiamina en Wernicke y protocolo de opioides intrahospitalarios.",
                        ),
                        "puntos": [
                            "Las benzodiacepinas son primera línea porque previenen convulsiones y reducen mortalidad del delirium tremens. En pacientes comunicativos bajo enfermería entrenada, el régimen guiado por síntomas (CIWA-Ar cada 1–4 h) logra menor dosis acumulada y estancia más corta; ante antecedente de DT, convulsiones o imposibilidad de aplicar CIWA-Ar se prefiere esquema programado o carga inicial.",
                            "Diazepam (inicio IV en 2–5 min, vida media larga con auto-descenso suave) y clordiazepóxido oral son ideales sin hepatopatía avanzada. En cirrosis descompensada (Child-Pugh B–C) o ancianos se prefieren lorazepam u oxazepam, metabolizados por glucuronidación directa sin metabolitos activos acumulables, evitando sedación prolongada y coma hepático.",
                            "La abstinencia refractaria a BZD (>40–50 mg diazepam/h o >200 mg en 3 h) se trata con fenobarbital IV (carga 10 mg/kg en 30 min o bolos escalonados de 130–260 mg cada 15–30 min bajo monitoreo respiratorio). Su doble mecanismo —prolonga apertura GABA-A y bloquea receptores AMPA/kainato— reduce la necesidad de ventilación mecánica.",
                            "En UCI, propofol es útil en pacientes ya intubados por acción GABAérgica y anti-NMDA. Dexmedetomidina sirve solo como adyuvante autonómico (NUNCA monoterapia: no tiene actividad GABA ni previene convulsiones ni DT). Gabapentina y carbamazepina se limitan a abstinencia leve ambulatoria (PAWSS <4).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 58 años con cirrosis Child-Pugh C ingresa por ascitis tensa y a las 18 horas desarrolla temblor intenso, diaforesis y CIWA-Ar de 17 puntos. ¿Qué benzodiacepina eliges y por qué evitas diazepam o clordiazepóxido?",
                            "respuesta": "Lorazepam (IV u oral, o oxazepam VO) porque se metaboliza únicamente por glucuronidación (fase II), preservada en cirrosis avanzada, y carece de metabolitos activos; diazepam y clordiazepóxido dependen de oxidación hepática (CYP) y acumulan metabolitos de vida media prolongada que precipitan coma hepático.",
                        },
                    },
                    {
                        "titulo": "Encefalopatía de Wernicke y síndrome de Korsakoff: diagnóstico clínico y reposición intensiva",
                        "rotulos": [
                            "Fisiopatología de la deficiencia de tiamina",
                            "Criterios de Caine frente a la tríada clásica",
                            "Regla tiamina-glucosa y dosis intravenosas",
                            "Reposición de magnesio y síndrome de Korsakoff",
                        ],
                        "puntos": [
                            "La encefalopatía de Wernicke es una urgencia neurológica reversible por deficiencia aguda de tiamina (vitamina B1, cofactor de piruvato deshidrogenasa, alfa-cetoglutarato deshidrogenasa y transcetolasa). Además del alcoholismo crónico, surge en cirugía bariátrica, hiperémesis gravídica, cáncer avanzado, obstrucción pilórica, diálisis y nutrición parenteral sin vitaminas.",
                            "La tríada clásica (encefalopatía, signos oculomotores como nistagmo o parálisis del VI par, y ataxia) aparece completa solo en 16–30 % de los casos. Los criterios de Caine alcanzan >85 % de sensibilidad requiriendo >=2 de 4: deficiencia nutricional, signos oculomotores, disfunción cerebelosa y estado mental alterado o memoria leve alterada. La RM apoya, pero nunca retrasa el tratamiento.",
                            "Administrar dextrosa sin tiamina en reservas agotadas precipita o agrava Wernicke: infunde tiamina IV antes o simultáneamente con glucosa (sin demorar nunca dextrosa ante hipoglucemia grave confirmada). Ante sospecha de Wernicke indica dosis altas parenterales: tiamina 500 mg IV en 30 min cada 8 h por 2–3 días, seguida de 250 mg IV/IM diarios por 3–5 días.",
                            "La tiamina oral tiene absorción intestinal saturable (<4.5 mg/dosis) y no sirve para Wernicke agudo. Además, el magnesio es cofactor obligatorio para activar la tiamina a pirofosfato de tiamina y debe reponerse sistemáticamente. Sin tratamiento temprano, hasta 80 % progresa a psicosis de Korsakoff con amnesia severa y confabulación irreversible.",
                        ],
                    },
                    {
                        "titulo": "Sobredosis aguda por opioides y manejo hospitalario de la abstinencia opioide (COWS)",
                        "rotulos": [
                            "Reconocimiento de sobredosis y opioides sintéticos",
                            "Reanimación ventilatoria y naloxona titulada",
                            "Cuantificación de abstinencia con escala COWS",
                            "Prevención de fugas hospitalarias y adyuvantes",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-sustancias-abstinencia",
                            "Protocolo hospitalario de sobredosis aguda por opioides, evaluación COWS y terapia con agonistas (buprenorfina/metadona).",
                        ),
                        "puntos": [
                            "La intoxicación aguda por opioides se manifiesta por depresión respiratoria central (frecuencia respiratoria <12 rpm o apnea por agonismo de receptores mu en el tronco encefálico), deterioro del estado de alerta y miosis puntiforme. En el contexto epidemiológico actual —particularmente en la frontera norte de México y corredores urbanos— el fentanilo ilícito de altísima potencia y adulterantes no opioides como xilazina (agonista alfa-2 causante de sedación prolongada, bradicardia y úlceras cutáneas necróticas) complican la respuesta clínica convencional.",
                            "La prioridad absoluta ante sobredosis con hipoventilación es asegurar oxigenación y ventilación asistida con bolsa-válvula-mascarilla mientras se administra naloxona. En lugar de bolos masivos que desatan abstinencia explosiva, vómito con broncoaspiración, agitación violenta o edema pulmonar no cardiogénico, en el hospital se prefiere naloxona titulada: 0.04 a 0.4 mg IV (o 0.4–2 mg IM/IN) cada dos a tres minutos hasta restablecer ventilación espontánea eficaz (FR >=12 rpm y SpO2 adecuada), sin buscar necesariamente despertar completo. Ante opioides de acción prolongada como metadona puede requerirse observación prolongada o infusión continua.",
                            "Cuando un paciente con dependencia física a opioides ingresa por celulitis, endocarditis u osteomielitis, la suspensión abrupta desencadena abstinencia opioide cuantificada mediante la escala COWS (Clinical Opiate Withdrawal Scale: 5–12 leve, 13–24 moderada, 25–36 moderada-grave y >36 grave), evaluando taquicardia, sudoración, inquietud, midriasis, dolores óseos, rinorrea/lagrimeo, síntomas gastrointestinales, temblor, bostezos, ansiedad y piloerección. Aunque la abstinencia opioide rara vez es letal por sí misma, el sufrimiento extremo impulsa altas voluntarias prematuras (AMA) y sobredosis mortales tras perder tolerancia.",
                            "El abordaje hospitalario efectivo trata activamente la abstinencia desde el primer día mediante agonistas opioides (buprenorfina o metadona) siempre que el paciente acepte, en lugar de limitarse a 'desintoxicación' punitiva que conlleva tasas de recaída superiores al 80 %. Los fármacos sintomáticos no opioides —clonidina o lofexidina para hiperactividad autonómica, ondansetrón para náusea, loperamida para diarrea y AINEs/paracetamol para mialgias— cumplen un papel exclusivamente coadyuvante durante la ventana previa a iniciar terapia con agonistas.",
                        ],
                    },
                    {
                        "titulo": "Terapia con agonistas opioides (MOUD), microinducción y control del dolor agudo",
                        "rotulos": [
                            "Beneficio en mortalidad de buprenorfina y metadona",
                            "Inducción estándar vs microinducción (Bernese)",
                            "Seguridad cardiovascular y QTc en metadona",
                            "Analgesia hospitalaria en pacientes bajo MOUD",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-abstinencia-wernicke-opioides",
                            "Guía visual de inducción de buprenorfina, microinducción Bernese y manejo del dolor agudo en trastorno por consumo de opioides.",
                        ),
                        "puntos": [
                            "La terapia con medicamentos para trastorno por consumo de opioides (MOUD) con buprenorfina o metadona es el estándar de oro respaldado por la OMS: reduce >50 % la mortalidad total y por sobredosis, disminuye transmisión de VIH/VHC y mejora la finalización de antibióticos IV. Iniciarla en el hospital duplica la vinculación ambulatoria.",
                            "Buprenorfina (agonista parcial mu de altísima afinidad con efecto techo respiratorio) exige en inducción estándar COWS >=8–12 (12–24 h tras opioide corto; 24–72 h tras metadona/fentanilo) para evitar abstinencia precipitada. En usuarios de fentanilo o dolor continuo, la microinducción (método Bernese) introduce dosis ascendentes (0.25–0.5 mg SL) durante 5–7 días sin suspender el opioide pleno.",
                            "Metadona (agonista mu pleno, vida media 24–36 h) se inicia a 20–30 mg VO (máx 40 mg día 1) con titulación lenta cada 3–5 días para prevenir acumulación tardía. Exige ECG basal y de control por prolongación de QTc (>500 ms obliga a reducir dosis o rotar a buprenorfina) y revisión de interacciones CYP3A4.",
                            "En dolor agudo hospitalario o posquirúrgico de pacientes bajo MOUD debe CONTINUARSE siempre la dosis basal (dividiendo buprenorfina c/8 h si ayuda a la analgesia), añadir analgesia multimodal (paracetamol, AINEs, bloqueos regionales, ketamina baja) y titular opioides plenos de alta afinidad (fentanilo, hidromorfona) según respuesta.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 34 años con trastorno por consumo de fentanilo ilícito ingresa por absceso epidural; tras 14 horas de su última dosis tiene COWS de 4 y dolor lumbar intenso. Un residente propone dar 8 mg de buprenorfina SL inmediatamente. ¿Qué riesgo existe y cuál es la alternativa correcta?",
                            "respuesta": "Alto riesgo de abstinencia precipitada severa porque el fentanilo lipofílico persiste en receptores mu y la buprenorfina tiene mayor afinidad con menor actividad intrínseca. La alternativa es esperar a COWS >=12–13 para inducción estándar o emplear microinducción (Bernese) manteniendo analgesia con opioides plenos o iniciar metadona.",
                        },
                    },
                    {
                        "titulo": "Farmacoterapia de mantenimiento del trastorno por alcohol y reducción de daños al egreso",
                        "rotulos": [
                            "Tamizaje AUDIT-C y diagnóstico DSM-5-TR",
                            "Naltrexona y acamprosato según función orgánica",
                            "Opciones de segunda línea en cirrosis y comorbilidad",
                            "Reducción de daños y vinculación sin estigma",
                        ],
                        "puntos": [
                            "La hospitalización constituye un 'momento enseñable' crítico que se desperdicia si el internista solo resuelve la abstinencia aguda sin ofrecer tratamiento de mantenimiento para el trastorno por consumo de alcohol (AUD). El tamizaje universal con AUDIT-C (positivo >=4 en varones y >=3 en mujeres) seguido de criterios DSM-5-TR (leve 2–3, moderado 4–5, grave >=6 criterios en doce meses) permite identificar candidatos a farmacoterapia de primera línea al alta, la cual reduce recaídas de consumo pesado con un número necesario a tratar cercano a 11–12.",
                            "La naltrexona (50 mg/día vía oral o 380 mg intramuscular mensual) bloquea receptores opioides mu reduciendo el refuerzo placentero y el craving alcohólico; puede iniciarse incluso antes de la abstinencia completa, pero está contraindicada en pacientes que requieren analgésicos opioides, en hepatitis aguda con transaminasas >3–5 veces el límite superior normal o en insuficiencia hepática aguda. El acamprosato (666 mg vía oral cada 8 horas tras lograr abstinencia) modula la transmisión glutamatérgica, se excreta exclusivamente por vía renal y es el fármaco de primera línea ideal en pacientes con cirrosis o hepatopatía avanzada (evitar solo si TFG <30 mL/min).",
                            "El disulfiram (inhibidor de la aldehído deshidrogenasa) produce una reacción aversiva severa al ingerir alcohol y solo debe emplearse en pacientes altamente motivados bajo administración supervisada, estando contraindicado en cardiopatía isquémica, psicosis y cirrosis descompensada. Como alternativas basadas en evidencia de segunda línea destacan topiramato (reduce días de consumo pesado; vigilar parestesias, nefrolitiasis y deterioro cognitivo), gabapentina (útil si coexiste insomnio o ansiedad post-abstinencia) y baclofeno (excreción renal, opción documentada en cirrosis con seguimiento estrecho).",
                            "Un egreso hospitalario de excelencia integra estrategias de reducción de daños con lenguaje centrado en la persona (evitando términos estigmatizantes como 'alcohólico' o 'drogadicto'): entrevista motivacional breve, prescripción y capacitación en naloxona intranasal para pacientes con consumo de opioides y sus acompañantes, tamizaje serológico completo de VIH, hepatitis B y C y sífilis con vacunación contra VHA/VHB si susceptibles, y enlace concreto antes del alta con clínicas comunitarias de salud mental y adicciones (CECOSAMA en México) o grupos de apoyo mutuo.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección farmacológica en abstinencia y mantenimiento de alcohol y opioides",
                    "columnas": ["Escenario clínico", "Primera línea", "Alternativa / Situación especial", "Error crítico a evitar"],
                    "filas": [
                        ["Abstinencia alcohólica (hígado sano)", "Diazepam o clordiazepóxido guiado por CIWA-Ar", "Fenobarbital IV si refractario a BZD", "Usar dexmedetomidina o haloperidol como monoterapia"],
                        ["Abstinencia alcohólica en cirrosis", "Lorazepam u oxazepam (glucuronidación directa)", "Fenobarbital titulado con vigilancia estrecha", "Diazepam repetido (acumula metabolitos y causa coma)"],
                        ["Sospecha de Wernicke", "Tiamina 500 mg IV c/8 h x 2–3 d + Mg2+ IV", "Luego 250 mg IV/IM/d x 3–5 d -> VO", "Dar tiamina VO sola o glucosa repetida sin tiamina IV"],
                        ["Mantenimiento AUD (sin hepatopatía)", "Naltrexona 50 mg/d VO (o 380 mg IM/mes)", "Acamprosato 666 mg c/8 h o topiramato", "Prescribir naltrexona si el paciente usa opioides"],
                        ["Mantenimiento AUD en cirrosis", "Acamprosato (si TFG >=30 mL/min)", "Baclofeno o gabapentina con ajuste", "Usar disulfiram o naltrexona en insuficiencia hepática grave"],
                        ["Trastorno por consumo de opioides", "Buprenorfina SL o metadona VO (MOUD)", "Microinducción Bernese si fentanilo", "Suspender MOUD basal ante dolor agudo o dar buprenorfina con COWS <8"],
                    ],
                },
                "banderas_rojas": [
                    "Utilizar dexmedetomidina como monoterapia en delirium tremens: enmascara la taquicardia sin ofrecer protección GABA contra crisis convulsivas ni muerte.",
                    "Administrar soluciones glucosadas seriadas a un paciente desnutrido o con alcoholismo crónico sin co-administrar tiamina intravenosa en dosis altas.",
                    "Aplicar bolos masivos de naloxona (2 mg IV de golpe) en sobredosis controlada en hospital, precipitando abstinencia violenta, broncoaspiración o edema pulmonar.",
                    "Inducir buprenorfina en dosis estándar (4–8 mg) con COWS <8 tras exposición reciente a fentanilo o metadona, provocando abstinencia precipitada severa.",
                ],
                "perlas": [
                    "La tríada clásica completa de Wernicke aparece en menos de un tercio de los casos; aplica criterios de Caine (>=2 de 4) y trata de inmediato con tiamina 500 mg IV c/8 h.",
                    "Corregir la hipomagnesemia es indispensable para que la tiamina se fosforile a su forma activa y revierta la encefalopatía de Wernicke.",
                    "En cirrosis descompensada prefiere lorazepam u oxazepam para abstinencia aguda y acamprosato para mantenimiento a largo plazo.",
                    "En pacientes bajo buprenorfina o metadona hospitalizados por cirugía o trauma, continúa siempre su dosis basal de MOUD y agrega analgesia multimodal encima.",
                    "La escala CIWA-Ar solo es válida en pacientes capaces de comunicarse y sin otra causa de delirium; en UCI o confusión mixta usa RASS o mMINDS.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección del Bloque 6 abordaremos los trastornos por consumo de sustancias en medicina hospitalaria, integrando evidencia crítica sobre abstinencia alcohólica grave, encefalopatía de Wernicke y manejo contemporáneo de opioides.",
                "puentes": [
                    "Empecemos por la neurobiología de la abstinencia alcohólica, su línea temporal hasta el delirium tremens y cómo estratificar riesgo con PAWSS y CIWA-Ar.",
                    "Ahora revisemos la farmacoterapia hospitalaria: elección de benzodiacepinas según función hepática y el papel decisivo del fenobarbital en casos refractarios.",
                    "Pasemos a una urgencia neurológica frecuentemente omitida: la encefalopatía de Wernicke, los criterios de Caine y las dosis intravenosas exactas de tiamina.",
                    "En la cuarta sección analizaremos la reanimación de sobredosis aguda por opioides con naloxona titulada y la evaluación de abstinencia mediante la escala COWS.",
                    "A continuación dominaremos el inicio hospitalario de buprenorfina y metadona, la microinducción tipo Bernese y el manejo correcto del dolor agudo bajo MOUD.",
                    "Concluiremos con la farmacoterapia de mantenimiento para trastorno por consumo de alcohol y las medidas de reducción de daños que salvan vidas tras el egreso.",
                ],
                "cierre": "Atender los trastornos por consumo de sustancias con precisión farmacológica y libre de estigma transforma una hospitalización de alto riesgo en un punto de inflexión terapéutico que previene secuelas neurológicas permanentes y muertes evitables.",
            },
            "tarjetas": [
                card("¿En qué ventana temporal tras la última ingesta de alcohol aparecen respectivamente las crisis convulsivas por abstinencia y el delirium tremens?", "Crisis convulsivas y alucinosis: 12–48 horas; delirium tremens: 48–96 horas (hasta 5–7 días), con desorientación grave e inestabilidad autonómica."),
                card("¿Qué puntuación en la escala PAWSS identifica alto riesgo de abstinencia alcohólica complicada en un paciente hospitalizado?", "PAWSS >=4 puntos (sensibilidad y especificidad >90 % para predecir abstinencia moderada-grave o complicada que requiere profilaxis/tratamiento activo)."),
                card("¿En qué escenarios clínicos resulta inválido aplicar la escala CIWA-Ar para guiar benzodiacepinas?", "En pacientes que no pueden comunicarse, están intubados o presentan delirium de origen no alcohólico (sepsis, encefalopatía hepática, hipoxemia); usar RASS o mMINDS."),
                card("¿Por qué el fenobarbital IV es altamente eficaz en la abstinencia alcohólica refractaria a benzodiacepinas?", "Porque actúa doblemente prolongando la apertura de canales GABA-A e inhibiendo directamente receptores excitatorios glutamatérgicos AMPA/kainato."),
                card("¿Por qué la dexmedetomidina nunca debe usarse como monoterapia en el manejo del delirium tremens?", "Porque es un agonista alfa-2 sin actividad GABAérgica: reduce signos adrenérgicos pero no previene crisis convulsivas ni progresión del delirium tremens."),
                card("¿Cuáles son los cuatro criterios de Caine para diagnosticar encefalopatía de Wernicke y cuántos se requieren?", "Deficiencia nutricional, signos oculomotores, disfunción cerebelosa y alteración del estado mental o memoria leve; bastan >=2 de 4 criterios."),
                card("¿Cuál es el esquema intravenoso de tiamina recomendado ante sospecha clínica de encefalopatía de Wernicke y qué electrolito cofactor debe reponerse?", "Tiamina 500 mg IV en 30 min cada 8 horas por 2–3 días, luego 250 mg IV/IM/día por 3–5 días, acompañado siempre de reposición de magnesio."),
                card("¿Cómo debe administrarse naloxona en sobredosis hospitalaria por opioides para revertir depresión respiratoria sin precipitar abstinencia violenta?", "Titulada en dosis pequeñas de 0.04 a 0.4 mg IV cada 2–3 min junto con ventilación asistida, buscando FR >=12 rpm y buena oxigenación (no despertar total inmediato)."),
                card("¿Qué puntaje mínimo en la escala COWS se requiere para inducción estándar de buprenorfina y qué ocurre si se administra antes?", "COWS >=8–12 puntos (tras 12–24 h de opioide corto o más tras fentanilo/metadona); administrarla antes desplaza al agonista pleno y causa abstinencia precipitada severa."),
                card("¿En qué consiste el método Bernese (microinducción) para iniciar buprenorfina en usuarios crónicos de fentanilo?", "Iniciar dosis muy bajas y crecientes de buprenorfina (0.25–0.5 mg SL) durante 5–7 días sin suspender abruptamente el agonista pleno hasta saturar receptores sin abstinencia precipitada."),
                card("¿Cuál es la conducta correcta respecto a la dosis basal de metadona o buprenorfina en un paciente hospitalizado con dolor agudo posquirúrgico?", "Continuar siempre la dosis basal de MOUD (dividiendo buprenorfina c/8 h si es necesario), añadir analgesia multimodal y titular opioides plenos de alta afinidad encima."),
                card("¿Qué fármaco de primera línea para mantenimiento del trastorno por consumo de alcohol se prefiere en cirrosis avanzada y por qué?", "Acamprosato (666 mg VO c/8 h) porque tiene excreción exclusivamente renal sin metabolismo hepático (evitar solo si TFG <30 mL/min); naltrexona y disulfiram se evitan en hepatopatía grave."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 46 años con consumo pesado diario de alcohol ingresa por pancreatitis aguda. A las 54 horas desarrolla confusión severa, alucinaciones visuales, fiebre de 38.7 °C, FC 138 lpm y diaforesis. Ha recibido 160 mg de diazepam IV en las últimas 2 horas y continúa gravemente agitado. ¿Cuál es la intervención farmacológica más apropiada ahora?",
                    [
                        "Añadir fenobarbital IV (carga escalonada de 130–260 mg o 10 mg/kg bajo monitoreo respiratorio) y considerar traslado a UCI",
                        "Suspender benzodiacepinas e iniciar monoterapia con dexmedetomidina IV",
                        "Administrar haloperidol 10 mg IV cada hora como tratamiento principal",
                        "Cambiar a gabapentina 300 mg VO cada 8 horas para evitar sedación",
                    ],
                    0,
                    "Se trata de delirium tremens refractario a benzodiacepinas; fenobarbital IV aporta sinergia GABAérgica y bloqueo glutamatérgico reduciendo necesidad de ventilación mecánica. Dexmedetomidina sola o haloperidol no previenen convulsiones.",
                ),
                preg(
                    "Una mujer de 51 años con alcoholismo crónico es traída a urgencias por somnolencia, marcha inestable (ataxia) y nistagmo horizontal bilateral; su glucosa capilar es de 48 mg/dL. ¿Cuál es la secuencia terapéutica correcta?",
                    [
                        "Esperar el resultado de resonancia magnética cerebral antes de iniciar vitaminas o glucosa",
                        "Administrar inmediatamente tiamina 500 mg IV simultáneamente con dextrosa IV para corregir la hipoglucemia, continuar tiamina 500 mg IV c/8 h y reponer magnesio",
                        "Corregir la hipoglucemia con dextrosa IV e iniciar tiamina 100 mg vía oral mañana por la mañana",
                        "Retrasar la corrección de hipoglucemia 2 horas hasta completar la infusión de tiamina",
                    ],
                    1,
                    "Cumple criterios de Caine para Wernicke. Nunca se retrasa dextrosa en hipoglucemia grave documentada, pero debe co-administrarse tiamina 500 mg IV de inmediato (no VO, por absorción saturable) y reponer magnesio.",
                ),
                preg(
                    "Un varón de 60 años con cirrosis alcohólica Child-Pugh B ingresa por hemorragia variceal controlada. Al segundo día presenta temblor grueso, ansiedad intensa y CIWA-Ar de 14. ¿Qué esquema para abstinencia alcohólica es más seguro?",
                    [
                        "Clordiazepóxido 50 mg VO cada 6 horas en esquema fijo por 5 días",
                        "Diazepam 20 mg IV cada 4 horas independientemente de síntomas",
                        "Lorazepam IV u oral guiado por síntomas (o monitoreo estrecho), evitando acumulación de metabolitos activos",
                        "Disulfiram 500 mg VO diario desde el segundo día de estancia",
                    ],
                    2,
                    "En cirrosis descompensada, lorazepam u oxazepam se glucuronidan directamente sin metabolitos activos de vida media larga, reduciendo drásticamente el riesgo de sedación prolongada y encefalopatía hepática.",
                ),
                preg(
                    "Un joven de 27 años llega a urgencias cianótico, con FR 5 rpm, SpO2 78 %, pupilas puntiformes y antecedente de consumo de heroína/fentanilo. ¿Cuál es el manejo inicial más seguro?",
                    [
                        "Administrar inmediatamente 4 mg de naloxona IV en bolo rápido sin ventilación asistida",
                        "Administrar flumazenil 0.5 mg IV y esperar respuesta clínica",
                        "Intubación orotraqueal inmediata sin intentar reversión con naloxona",
                        "Iniciar ventilación asistida con bolsa-válvula-mascarilla y administrar naloxona titulada (0.04–0.4 mg IV cada 2–3 min) hasta restaurar FR >=12 rpm",
                    ],
                    3,
                    "La prioridad es oxigenar/ventilar y titular naloxona en incrementos pequeños para revertir la depresión respiratoria sin desencadenar abstinencia explosiva, aspiración ni edema pulmonar.",
                ),
                preg(
                    "Una mujer de 39 años en programa estable de metadona 80 mg/día ingresa por fractura expuesta de tibia y requiere fijación quirúrgica urgente. ¿Cómo debes manejar su metadona y el dolor agudo perioperatorio?",
                    [
                        "Continuar metadona 80 mg/día basal (previa verificación de QTc), combinar analgesia multimodal y añadir opioides de acción corta (fentanilo o hidromorfona) titulados para el dolor agudo",
                        "Suspender la metadona al ingreso para evitar sobredosis con los anestésicos",
                        "Rotar inmediatamente a buprenorfina 8 mg SL el día de la cirugía",
                        "Indicar exclusivamente paracetamol 500 mg VO por su antecedente de adicción",
                    ],
                    0,
                    "Debe mantenerse siempre la dosis basal de MOUD (metadona no cubre el dolor agudo adicional), sumar analgesia multimodal y titular opioides plenos de acción corta; rotar a buprenorfina precipitaría abstinencia severa.",
                ),
                preg(
                    "Un varón de 44 años en tratamiento con metadona 110 mg/día ingresa por neumonía y recibe azitromicina IV. El ECG muestra ritmo sinusal con intervalo QTc de 538 ms y potasio sérico de 3.1 mEq/L. ¿Cuál es la conducta clínica prioritaria?",
                    [
                        "Mantener azitromicina y aumentar metadona a 130 mg/día por estrés hospitalario",
                        "Suspender azitromicina (cambiar a antibiótico sin prolongación de QTc), corregir agresivamente K+ y Mg2+, monitorear telemetría y reevaluar dosis de metadona o transición a buprenorfina",
                        "Administrar amiodarona profiláctica para prevenir arritmias ventriculares",
                        "Ignorar el QTc mientras el paciente no refiera palpitaciones",
                    ],
                    1,
                    "Metadona + macrólidos + hipokalemia conllevan riesgo inminente de torsades de pointes (QTc >500 ms). Debe retirarse el macrólido, reponer K+/Mg2+, monitorear ECG y ajustar MOUD.",
                ),
                preg(
                    "Un paciente de 55 años con cirrosis compensada Child-Pugh A, transaminasas 2 veces el límite normal y TFG de 72 mL/min egresa tras abstinencia alcohólica resuelta y desea farmacoterapia para evitar recaídas. ¿Cuál es la opción de primera línea con mejor perfil de seguridad hepática?",
                    [
                        "Disulfiram 250 mg/día sin supervisión",
                        "Naltrexona 150 mg/día a dosis triple",
                        "Acamprosato 666 mg VO cada 8 horas por su excreción renal pura sin metabolismo hepático",
                        "Lorazepam 2 mg VO cada 8 horas de forma indefinida",
                    ],
                    2,
                    "Acamprosato se excreta intacto por riñón y es el fármaco de primera línea más seguro en pacientes con hepatopatía/cirrosis y TFG >=30 mL/min.",
                ),
                preg(
                    "Un paciente hospitalizado por celulitis en brazo izquierdo refiere consumo diario de fentanilo fumado; a las 10 horas de su última inhalación tiene COWS de 6 y desea iniciar buprenorfina sin sufrir abstinencia precipitada. ¿Qué estrategia hospitalaria es la más adecuada?",
                    [
                        "Administrar buprenorfina 16 mg SL de carga en este momento",
                        "Indicarle que se dé de alta y regrese cuando lleve 72 horas sin consumir",
                        "Aplicar naloxona 2 mg IV para acelerar el inicio de la abstinencia",
                        "Esperar a que alcance COWS >=12–13 ofreciendo adyuvantes sintomáticos, o iniciar microinducción escalonada (método Bernese) desde 0.25–0.5 mg SL",
                    ],
                    3,
                    "Con fentanilo lipofílico y COWS de 6, una dosis estándar precipitaría abstinencia severa; esperar COWS >=12–13 o aplicar microinducción Bernese permite una transición segura y retiene al paciente.",
                ),
            ],
            "caso": {
                "titulo": "Guardia en piso: abstinencia refractaria y oftalmoplejía en paciente hospitalizado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 50 años hospitalizado hace 40 horas por neumonía adquirida en la comunidad. Su esposa comenta que bebe media botella de destilado al día desde hace diez años y tuvo una convulsión por abstinencia el año pasado. Presenta sudoración profusa, temblor distal, FC 124 lpm, TA 166/96 mmHg, ansiedad severa y CIWA-Ar de 18 puntos; bilirrubina, INR y albúmina son normales. ¿Cuál es tu conducta inicial prioritaria?",
                        "opciones": [
                            {"t": "Administrar solo clonidina oral y observar evolución sin benzodiacepinas", "ok": False, "ir": "n1", "fb": "Clonidina no previene convulsiones ni delirium tremens; el paciente tiene PAWSS >=4 y CIWA-Ar grave."},
                            {"t": "Iniciar benzodiacepinas IV (diazepam o lorazepam) tituladas rápidamente junto con tiamina IV profiláctica y reposición de electrolitos (K+, Mg2+, P)", "ok": True, "ir": "n2", "fb": "Correcto: el abordaje inmediato de abstinencia alcohólica grave exige carga GABAérgica IV, prevención de Wernicke y corrección de magnesio y potasio."},
                            {"t": "Dar haloperidol 5 mg IM para la ansiedad y suspender hidratación", "ok": False, "ir": "n1", "fb": "Los antipsicóticos disminuyen el umbral convulsivo, prolongan QTc y empeoran la mortalidad en abstinencia alcohólica."},
                        ],
                    },
                    "n2": {
                        "texto": "Dos horas después, pese a recibir 80 mg de diazepam IV en dosis fraccionadas, el paciente progresa a desorientación total, agitación extrema, alucinaciones táctiles y FC de 142 lpm. Además notas nistagmo horizontal bilateral y limitación en la abducción del ojo derecho. ¿Qué dos diagnósticos críticos coexisten y cómo ajustas el manejo?",
                        "opciones": [
                            {"t": "Delirium tremens refractario a BZD + encefalopatía de Wernicke: escalar a fenobarbital IV en UCI e iniciar tiamina 500 mg IV cada 8 h más sulfato de magnesio IV", "ok": True, "ir": "n3", "fb": "Diagnóstico y manejo impecables: reconoces simultáneamente la refractariedad a BZD (indicando fenobarbital) y los signos oculomotores de Wernicke (exigiendo tiamina 500 mg IV c/8 h + Mg2+)."},
                            {"t": "Solo delirium tremens: iniciar dexmedetomidina como monoterapia y tiamina 100 mg VO", "ok": False, "ir": "n2", "fb": "Doble error grave: dexmedetomidina sola no protege contra convulsiones y la tiamina oral no sirve para tratar encefalopatía de Wernicke establecida."},
                            {"t": "Evento vascular cerebral isquémico aislado: suspender benzodiacepinas y trombolizar", "ok": False, "ir": "n2", "fb": "Suspender terapia GABAérgica en delirium tremens activo es letal; la oftalmoplejía con confusión en alcoholismo crónico exige tratar Wernicke de inmediato."},
                        ],
                    },
                    "n3": {
                        "texto": "Con fenobarbital IV en UCI y tiamina 500 mg IV cada 8 horas por 72 horas, ceden el delirium tremens y la parálisis del VI par, y la neumonía evoluciona favorablemente. Antes del egreso el paciente expresa motivación genuina para dejar de beber; su PFH y función renal son normales y no consume opioides. ¿Qué estrategia de mantenimiento al egreso ofrece mayor respaldo basado en evidencia?",
                        "opciones": [
                            {"t": "Indicar únicamente fuerza de voluntad y alta sin fármacos porque ya pasó la abstinencia", "ok": False, "ir": "n3", "fb": "Sin farmacoterapia ni seguimiento, las tasas de recaída en consumo pesado superan el 70 % en los primeros meses."},
                            {"t": "Prescribir diazepam oral a permanencia durante seis meses para prevenir recaídas", "ok": False, "ir": "n3", "fb": "Las benzodiacepinas crónicas causan dependencia cruzada y riesgo letal de depresión respiratoria si el paciente recae en alcohol."},
                            {"t": "Iniciar naltrexona 50 mg/día VO (o acamprosato como alternativa), completar tiamina oral, tamizar VHB/VHC/VIH y vincular a clínica ambulatoria de adicciones con entrevista motivacional", "ok": True, "ir": "n4", "fb": "Excelente: aprovechas la hospitalización para iniciar farmacoterapia de primera línea contra AUD y asegurar continuidad ambulatoria."},
                        ],
                    },
                    "n4": {
                        "texto": "Al redactar la nota de egreso y conversar con el paciente y su esposa, ¿qué comunicación y educación de seguridad completa el cuidado hospitalario?",
                        "opciones": [
                            {"t": "Explicar con lenguaje sin estigma cómo tomar naltrexona (advirtiendo que bloquea analgésicos opioides en caso de urgencia), signos de recaída y cita confirmada de seguimiento en 7 días", "ok": True, "ir": "fin", "fb": "Cierre ejemplar: educación práctica, seguridad farmacológica, reducción de estigma y seguimiento temprano post-egreso."},
                            {"t": "Etiquetarlo como 'paciente alcohólico incumplido' en el resumen para alertar a su clínica", "ok": False, "ir": "n4", "fb": "El lenguaje estigmatizante deteriora la alianza terapéutica y reduce activamente la búsqueda de atención médica."},
                            {"t": "Advertirle que si toma una copa con naltrexona sufrirá un infarto inmediato como con disulfiram", "ok": False, "ir": "n4", "fb": "Falso farmacológicamente: naltrexona no provoca reacción tipo disulfiram; disminuye el placer y el deseo compulsivo de continuar bebiendo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor R3. Integraste PAWSS/CIWA-Ar, escalamiento a fenobarbital IV en delirium tremens refractario, tratamiento intensivo de encefalopatía de Wernicke con tiamina y magnesio, e inicio de naltrexona al egreso.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASAM — Clinical Practice Guideline on Alcohol Withdrawal Management", "anio": 2020, "url": "https://www.asam.org/quality-care/clinical-guidelines/alcohol-withdrawal-management-guideline"},
                {"nombre": "ASAM — National Practice Guideline for the Treatment of Opioid Use Disorder (Focused Update)", "anio": 2020, "url": "https://www.asam.org/quality-care/clinical-guidelines/national-practice-guideline"},
                {"nombre": "EFNS — Guidelines for Diagnosis, Therapy and Prevention of Wernicke Encephalopathy", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/20642790/"},
                {"nombre": "APA — Practice Guideline for the Pharmacological Treatment of Patients With Alcohol Use Disorder", "anio": 2018, "url": "https://psychiatryonline.org/doi/book/10.1176/appi.books.9781615371969"},
            ],
        },
        # =====================================================================
        # TEMA 3: Medicina preventiva del adulto e inmunizaciones
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b6-preventiva-adulto-inmunizaciones",
            "titulo": "Medicina preventiva del adulto e inmunizaciones",
            "subtitulo": "Tamizaje basado en evidencia (cáncer, cardiovascular y metabólico), prevención cuaternaria y esquemas de vacunación en adultos sanos e inmunocomprometidos",
            "anio": "R3",
            "bloque": 6,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Tamizaje oncológico y cardiovascular USPSTF, prevención cuaternaria y esquemas de vacunación en adultos sanos, asplenia e inmunocompromiso",
            "minutos": 20,
            "preguntaInicial": "Acude a tu consulta una mujer de 54 años con artritis reumatoide a punto de iniciar rituximab en cuatro semanas, con tabaquismo de 25 paquetes-año y sin vacunas desde la juventud: ¿qué tamizajes oncológicos y metabólicos aplican hoy y cómo ordenas exactamente sus vacunas vivas e inactivadas antes de la depleción de linfocitos B?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La medicina preventiva basada en evidencia es una de las intervenciones de mayor impacto poblacional que ejerce el médico internista, pero exige rigor metodológico para evitar tanto la omisión de pruebas que salvan vidas como las cascadas iatrogénicas del sobrediagnóstico. En esta lección integrarás los principios epidemiológicos del tamizaje, las recomendaciones vigentes de cribado oncológico, cardiovascular, metabólico e infeccioso, y el dominio actualizado de inmunizaciones en adultos sanos, con asplenia e inmunocomprometidos.",
                "secciones": [
                    {
                        "titulo": "Principios epidemiológicos del tamizaje, sesgos y prevención cuaternaria",
                        "rotulos": [
                            "Criterios de Wilson-Jungner y grados USPSTF",
                            "Sesgos de tiempo de adelanto y de duración",
                            "Sobrediagnóstico y cascadas diagnósticas",
                            "Expectativa de vida y prevención cuaternaria",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-preventiva-vacunas",
                            "Resumen operativo de tamizaje USPSTF basado en evidencia y esquemas de vacunación del adulto sano e inmunocomprometido.",
                        ),
                        "puntos": [
                            "Un tamizaje poblacional solo se justifica si cumple los criterios de Wilson y Jungner: la enfermedad representa un problema prioritario de salud pública, posee una fase preclínica detectable y prolongada, existe una prueba válida, segura y aceptable, y el tratamiento temprano reduce realmente la mortalidad o morbilidad dura frente al manejo al aparecer síntomas. La USPSTF sintetiza el balance riesgo-beneficio en grados A y B (ofrecer activamente), C (decisión compartida individualizada), D (no ofrecer por daño neto o futilidad) e I (evidencia insuficiente).",
                            "Juzgar un programa de tamizaje únicamente por la 'supervivencia a cinco años desde el diagnóstico' engaña mediante dos sesgos metodológicos clásicos: el sesgo de tiempo de adelanto (lead-time bias) anticipa la fecha diagnóstica en el calendario sin posponer la muerte real, y el sesgo de duración (length-time bias) detecta desproporcionadamente tumores indolentes de crecimiento lento con mejor pronóstico frente a neoplasias agresivas de intervalo. Solo los ensayos clínicos aleatorizados que demuestran reducción de mortalidad específica y global validan un cribado.",
                            "El sobrediagnóstico ocurre al detectar lesiones histológicamente reales —como microcarcinomas papilares de tiroides o cáncer prostático Gleason 6 en octogenarios— que jamás habrían producido síntomas ni acortado la vida del paciente, derivando en cirugías, radiación, ansiedad y complicaciones sin beneficio neto. Por esta razón, las guías basadas en evidencia proscriben cribados masivos sin sustento como ultrasonido tiroideo, CA-125 ovárico, marcadores tumorales múltiples o tomografía corporal total en adultos asintomáticos.",
                            "La prevención cuaternaria protege al paciente del intervencionismo médico innecesario y las cascadas diagnósticas evitables. Para decidir cuándo suspender tamizajes oncológicos en adultos mayores importa mucho más la expectativa de vida estimada que la edad cronológica aislada: dado que el beneficio en mortalidad del tamizaje de cáncer colorrectal o mama tarda alrededor de diez años en materializarse, continuar tamizando a pacientes con esperanza de vida inferior a diez años genera daños inmediatos sin probabilidad real de beneficio.",
                        ],
                    },
                    {
                        "titulo": "Tamizaje oncológico basado en evidencia en adultos (mama, colon, cérvix, pulmón y próstata)",
                        "rotulos": [
                            "Cáncer colorrectal y opciones de tamizaje",
                            "Cáncer de mama y cervicouterino vigentes",
                            "Cáncer pulmonar con TC de dosis baja",
                            "Próstata (grado C/D) y cribados proscritos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Guía visual integrada de tamizajes oncológicos, prevención cardiovascular, vacunas del adulto y determinantes sociales.",
                        ),
                        "puntos": [
                            "En riesgo promedio, el tamizaje de cáncer colorrectal se recomienda de los 45 a 75 años (grado B en 45–49, grado A en 50–75; individualizar 76–85). Opciones equivalentes: colonoscopia c/10 años, FIT anual, ADN fecal-FIT c/1–3 años o colonografía por TC c/5 años; todo resultado positivo no colonoscópico obliga a colonoscopia completa, nunca repetir FIT.",
                            "En cáncer de mama, USPSTF 2024 recomienda mastografía bienal de los 40 a 74 años (grado B; en México NOM-041-SSA2 inicia a los 40). En cáncer cervicouterino: 21–29 años citología c/3 años; 30–65 prueba VPH de alto riesgo c/5 años, co-prueba c/5 años o citología c/3 años; suspender >65 años si cribado previo adecuado negativo sin NIC2+.",
                            "El tamizaje de cáncer pulmonar con TC helicoidal de dosis baja anual (grado B) se indica en adultos de 50 a 80 años con >=20 paquetes-año activos o que dejaron hace <15 años, suspendiéndolo si superan 15 años sin fumar o no son candidatos a cirugía curativa, siempre junto con apoyo antitabáquico.",
                            "El PSA en cáncer de próstata es grado C entre 55 y 69 años (decisión compartida explicando falsos positivos y sobrediagnóstico) y grado D (no ofrecer) desde los 70 años. Son también grado D en asintomáticos de riesgo promedio los cribados de ovario, páncreas, testículo y tiroides.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 68 años asintomático con historia de tabaquismo de 30 paquetes-año que dejó de fumar hace 8 años pregunta qué estudios oncológicos de tamizaje debe realizarse hoy (nunca se ha hecho colonoscopia). ¿Qué le indicas y qué le explicas sobre el PSA?",
                            "respuesta": "Indicas tamizaje de cáncer colorrectal (colonoscopia o FIT anual, edad 45–75) y TC de tórax de dosis baja anual para cáncer pulmonar (cumple 50–80 años, >=20 paquetes-año y <15 años de haber dejado), además de ultrasonido abdominal único para AAA (varón 65–75 ex-fumador). Respecto al PSA (edad 55–69), realizas decisión compartida (grado C) explicando beneficios modestos frente a riesgos de sobrediagnóstico y secuelas terapéuticas.",
                        },
                    },
                    {
                        "titulo": "Tamizaje cardiovascular, metabólico, de densidad ósea e infeccioso universal",
                        "rotulos": [
                            "Hipertensión, riesgo CV, estatinas y aspirina",
                            "Prediabetes, diabetes tipo 2 y AAA",
                            "Osteoporosis y herramienta FRAX",
                            "Tamizaje universal de VIH, VHC, VHB y TB latente",
                        ],
                        "puntos": [
                            "El cribado de hipertensión inicia a los 18 años (anual si >=40 años o riesgo), confirmando siempre con MAPA o AMPA para descartar bata blanca. En prevención CV primaria (40–75 años), estima riesgo a 10 años (PREVENT/PCE) para estatina (>=10 % grado B; 7.5–10 % grado C). No iniciar aspirina en prevención primaria en >=60 años (grado D) por sangrado.",
                            "Tamiza prediabetes y DM2 (glucosa ayuno, HbA1c o CTOG) en 35–70 años con sobrepeso/obesidad (USPSTF B) y universalmente desde los 35 años cada 3 años (ADA; antes en mexicanos con factores de riesgo). Indica además ultrasonido abdominal único para aneurisma de aorta abdominal (AAA) en varones de 65 a 75 años que fumaron alguna vez (grado B).",
                            "Indica DXA central para osteoporosis en toda mujer >=65 años o posmenopáusica <65 con riesgo de fractura por FRAX equivalente (>=8.4–9.3 %). En varones, valora DXA desde los 70 años o antes ante hipogonadismo, glucocorticoides crónicos (>=2.5–5 mg/d por >=3 meses) o fractura por fragilidad.",
                            "El tamizaje infeccioso universal en adultos incluye: VIH al menos una vez (15–65 años), anti-VHC universal (18–79 años) y triple panel de VHB (HBsAg, anti-HBs y anti-HBc total) al menos una vez en todo adulto >=18 años. El cribado de tuberculosis latente (IGRA/PPD) se dirige a contactos, VIH, migrantes de alta endemia y candidatos a biológicos.",
                        ],
                    },
                    {
                        "titulo": "Esquemas de vacunación en el adulto sano: neumococo, influenza, VSR, zóster y tétanos",
                        "rotulos": [
                            "Vacunas conjugadas antineumocócicas (PCV20/21)",
                            "Influenza estacional y virus sincicial respiratorio",
                            "Herpes zóster recombinante (RZV) y hepatitis B",
                            "Tdap, embarazo, VPH y COVID-19 actualizada",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-preventiva-vacunas",
                            "Calendario actualizado de inmunizaciones del adulto sano y criterios de selección de vacunas inactivadas vs vivas.",
                        ),
                        "puntos": [
                            "ACIP amplió en 2024 la vacunación antineumocócica universal a todos los adultos >=50 años (y 19–49 con diabetes, cardiopatía, EPOC, cirrosis, alcoholismo o tabaquismo). Esquemas equivalentes: dosis única de PCV20 o PCV21, o bien PCV15 seguida de PPSV23 >=1 año después (>=8 semanas en inmunocompromiso, implante coclear o fuga de LCR).",
                            "Todo adulto requiere influenza estacional anual, prefiriendo en >=65 años (y trasplante de órgano sólido) formulaciones de alta dosis, recombinante o adyuvada. Contra VSR se indica dosis única en todos los adultos >=75 años y en 60–74 años con alto riesgo cardiopulmonar, renal, metabólico, inmunocompromiso o residencia en asilo.",
                            "La vacuna recombinante contra herpes zóster (RZV/Shingrix, sin virus vivos) se aplica en 2 dosis (separadas 2–6 meses) en >=50 años inmunocompetentes y >=19 años inmunocomprometidos (1–2 meses), sin importar antecedente de zóster. Hepatitis B es universal en adultos de 19 a 59 años no vacunados (2 dosis Heplisav-B o 3 dosis recombinante).",
                            "Aplica Tdap una vez seguido de Td/Tdap cada 10 años, más una dosis obligatoria de Tdap en CADA embarazo (semanas 27–36) para transferir anticuerpos contra tosferina al recién nacido. Completa con VPH (hasta 26 años; decisión compartida 27–45), COVID-19 anual actualizada e inmunidad SRP/varicela.",
                        ],
                    },
                    {
                        "titulo": "Inmunizaciones en inmunocomprometidos, asplenia, VIH y receptores de trasplante",
                        "rotulos": [
                            "Contraindicaciones de vacunas vivas y ventana previa",
                            "Protocolo obligatorio en asplenia anatómica/funcional",
                            "Esquema dirigido en infección por VIH según CD4",
                            "Vacunación en biológicos, quimioterapia y trasplante",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Algoritmo de vacunación en escenarios especiales: asplenia, VIH según linfocitos CD4, terapias anti-CD20 y trasplante.",
                        ),
                        "puntos": [
                            "Las vacunas inactivadas/recombinantes son seguras en cualquier grado de inmunosupresión, pero las vivas atenuadas (SRP, varicela, fiebre amarilla, BCG, influenza intranasal) están contraindicadas en quimioterapia activa, anti-TNF/anti-CD20, prednisona >=20 mg/d por >=14 días y VIH con CD4 <200 células/µL. Aplica inactivadas >=2 semanas antes y vivas >=4 semanas antes de iniciar inmunosupresión.",
                            "En asplenia anatómica o funcional (esplenectomía, drepanocitosis, eculizumab) es obligatoria la protección contra encapsulados: PCV20/PCV21 (o PCV15 + PPSV23 a 8 sem), MenACWY (2 dosis separadas 8 sem + refuerzo c/5 años), MenB + refuerzos y Hib dosis única. En esplenectomía electiva aplicar >=2 semanas antes; en urgencia, a los 14 días posoperatorios.",
                            "En personas con VIH aplica vacunas inactivadas sin importar CD4: PCV20/21, influenza anual, VHB (doble dosis o Heplisav-B verificando anti-HBs >=10 mUI/mL), VHA, MenACWY (2 dosis + refuerzo c/5 a), VPH (3 dosis), Tdap y RZV (>=19 años). SRP y varicela solo se permiten en susceptibles con CD4 >=200 células/µL sostenidos.",
                            "Los anticuerpos anti-CD20 (rituximab, ocrelizumab) abolen la respuesta humoral por 6–12 meses, exigiendo vacunar antes del primer ciclo. Tras trasplante de médula ósea (TMO) se pierde la memoria previa y se revacuna por completo desde los 3–6 meses con inactivadas y solo tras >=24 meses sin EICH ni inmunosupresión para vacunas vivas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 41 años con púrpura trombocitopénica inmune refractaria tiene programada esplenectomía laparoscópica electiva en tres semanas. Nunca recibió vacunas para asplenia. ¿Qué vacunas específicas debes aplicarle ahora y en qué momento exacto?",
                            "respuesta": "Debes aplicarle HOY (>=14 días antes de la cirugía) vacunas contra encapsulados: neumococo conjugado (PCV20 o PCV21), primera dosis de MenACWY (segunda dosis a las 8 semanas y refuerzo c/5 años), primera dosis de MenB y una dosis única de Hib, además de influenza estacional si es temporada.",
                        },
                    },
                    {
                        "titulo": "Quimioprevención, consejería conductual y medicina preventiva en México",
                        "rotulos": [
                            "Consejería 5A y farmacoterapia antitabáquica",
                            "Profilaxis preexposición (PrEP) para VIH",
                            "Cartilla Nacional de Salud y NOM-036-SSA2",
                            "Oportunidades perdidas de vacunación hospitalaria",
                        ],
                        "puntos": [
                            "La intervención preventiva de mayor rendimiento absoluto en medicina interna continúa siendo la cesación tabáquica: aplicar el marco estructurado 5A (Averiguar, Aconsejar, Apreciar disposición, Ayudar y Acordar seguimiento) combinando consejería conductual con farmacoterapia de primera línea —vareniclina (la monoterapia más eficaz), terapia de reemplazo nicotínico combinada (parche basal más goma o pastilla de rescate) o bupropión de liberación prolongada— duplica o triplica las tasas de abstinencia sostenida a doce meses, incluso en pacientes hospitalizados por infarto o EPOC.",
                            "La profilaxis preexposición (PrEP) para prevención primaria de VIH (USPSTF grado A) debe ofrecerse activamente a personas seronegativas con alto riesgo de adquisición sexual o por uso de drogas inyectables. Las opciones aprobadas incluyen tenofovir disoproxil fumarato/emtricitabina (TDF/FTC) diario (o esquema bajo demanda 2-1-1 en hombres cisgénero que tienen sexo con hombres), TAF/FTC (útil si existe osteopenia o TFG 30–60 mL/min, sin aprobación para sexo vaginal receptivo) y cabotegravir inyectable bimensual, exigiendo siempre descartar infección aguda por VIH (Ag/Ac 4.ª generación y carga viral si síntomas) y monitorizar función renal e ITS trimestralmente.",
                            "En el sistema de salud mexicano, las acciones preventivas se organizan en la Cartilla Nacional de Salud (Adulto 20–59 años y Adulto Mayor >=60 años) y Normas Oficiales Mexicanas clave: NOM-036-SSA2 de vacunación (Td, influenza, neumococo en >=60 años y grupos de riesgo, SR, VHB en riesgo), NOM-041-SSA2 de cáncer de mama y NOM-014-SSA2 de cáncer cervicouterino, articuladas operativamente mediante estrategias como PREVENIMSS. Sin embargo, las coberturas reales de vacunación en adultos mexicanos permanecen muy por debajo de las metas óptimas, especialmente en neumococo, zóster y VHB.",
                            "El internista de tercer año desempeña un rol irreemplazable al cerrar las 'oportunidades perdidas de vacunación' durante la estancia hospitalaria: una enfermedad aguda leve o la fase de convalecencia previa al egreso NO contraindican aplicar vacunas inactivadas (influenza, PCV20/21, Tdap, VHB, COVID-19). Incorporar una lista de verificación preventiva en la nota de egreso y la consulta externa garantiza que pacientes de alto riesgo cardiovascular, pulmonar, renal o inmunocomprometido reciban protección efectiva antes de regresar a su comunidad.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen rápido de tamizajes USPSTF e inmunizaciones clave del adulto",
                    "columnas": ["Intervención preventiva", "Población objetivo", "Esquema / Frecuencia", "Nota crítica R3"],
                    "filas": [
                        ["Cáncer colorrectal", "Adultos 45–75 años (riesgo promedio)", "Colonoscopia c/10 a o FIT anual", "FIT positivo obliga colonoscopia, nunca repetir FIT"],
                        ["Cáncer de pulmón", "50–80 años, >=20 paq-año (<15 a sin fumar)", "TC de tórax dosis baja anual", "Suspender si >15 años sin fumar o no candidato a cirugía"],
                        ["Cáncer de mama / Cérvix", "Mama 40–74 · Cérvix 21–65 años", "Mastografía bienal · VPH c/5 a (30–65)", "Próstata 55–69 solo grado C; NO tamizar >=70 años (D)"],
                        ["Infeccioso y AAA", "VIH 15–65 · VHC 18–79 · VHB >=18 · AAA 65–75", "Una vez universal · US único si varón fumador", "VHB requiere triple panel (HBsAg, anti-HBs, anti-HBc)"],
                        ["Vacunas adulto sano", ">=50 a neumococo/RZV · >=75 VSR", "PCV20/21 única · RZV 2 dosis · Flu anual", "Tdap en CADA embarazo entre semanas 27–36"],
                        ["Asplenia / Inmunocomp.", "Esplenectomía, VIH, biológicos, TMO", "PCV20/21 + MenACWY + MenB + Hib", "Vivas prohibidas si inmunosupresión o CD4 <200; >=4 sem pre"],
                    ],
                },
                "banderas_rojas": [
                    "Aplicar vacunas vivas atenuadas (SRP, varicela, fiebre amarilla) a pacientes con prednisona >=20 mg/d por >=14 días, anti-TNF, rituximab o VIH con CD4 <200 células/µL.",
                    "Repetir una prueba inmunoquímica fecal (FIT) después de un resultado positivo en lugar de indicar colonoscopia diagnóstica completa.",
                    "Iniciar aspirina en prevención cardiovascular primaria en adultos >=60 años (USPSTF grado D) o solicitar PSA rutinario sin discusión en varones >=70 años.",
                    "Realizar una esplenectomía electiva o iniciar terapia anti-CD20 sin completar previamente la vacunación contra encapsulados o inactivadas dentro de la ventana segura.",
                ],
                "perlas": [
                    "Los sesgos de tiempo de adelanto (lead-time) y duración (length-time) inflan la sobrevida a 5 años sin reducir la mortalidad real; exige siempre datos de mortalidad en ensayos.",
                    "En adultos mayores frágiles, usa la expectativa de vida (>10 años) más que la edad cronológica para decidir cuándo suspender tamizajes oncológicos.",
                    "La vacuna recombinante contra herpes zóster (RZV/Shingrix) NO contiene virus vivos y es segura e indicada desde los 19 años en pacientes inmunocomprometidos.",
                    "En asplenia recuerda la tétrada contra encapsulados: neumococo conjugado (PCV20/21), MenACWY, MenB y Haemophilus influenzae tipo b (Hib).",
                    "La convalecencia previa al egreso hospitalario es un momento seguro y de altísimo impacto para aplicar vacunas inactivadas a pacientes con comorbilidades crónicas.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al tercer tema del Bloque 6: medicina preventiva del adulto e inmunizaciones. Hoy perfeccionaremos tu criterio para indicar únicamente tamizajes que reducen mortalidad real y dominarás los esquemas actuales de vacunación en adultos sanos e inmunocomprometidos.",
                "puentes": [
                    "Empecemos por las bases epidemiológicas: criterios de Wilson-Jungner, sesgos de tiempo de adelanto y duración, y prevención cuaternaria contra el sobrediagnóstico.",
                    "Revisemos las edades y modalidades vigentes de tamizaje oncológico en colon, mama, cérvix, pulmón y próstata, así como los cribados proscritos.",
                    "Continuemos con el cribado cardiovascular, metabólico, de aneurisma aórtico abdominal, densidad ósea y tamizaje infeccioso universal de VIH, VHC y VHB.",
                    "Pasemos al calendario actualizado de vacunas del adulto sano: neumococo conjugado desde los cincuenta años, influenza, VSR, zóster recombinante y Tdap.",
                    "Dominemos ahora las reglas de oro en inmunocompromiso, asplenia, VIH y terapias anti-CD20 para proteger sin causar daño por vacunas vivas.",
                    "Cerraremos con cesación tabáquica 5A, profilaxis preexposición para VIH y cómo aprovechar cada hospitalización para cerrar brechas preventivas en México.",
                ],
                "cierre": "La verdadera excelencia preventiva consiste en saber tanto qué hacer como qué dejar de hacer: aplica cribados con beneficio en mortalidad comprobado, protege contra el sobrediagnóstico y nunca dejes egresar a un paciente vulnerable sin revisar su esquema de vacunación.",
            },
            "tarjetas": [
                card("¿Qué diferencia al sesgo de tiempo de adelanto (lead-time bias) del sesgo de duración (length-time bias) en estudios de tamizaje oncológico?", "Lead-time adelanta la fecha diagnóstica sin retrasar la muerte (infla sobrevida aparente); length-time detecta desproporcionadamente tumores lentos de mejor pronóstico frente a los agresivos."),
                card("¿Qué es la prevención cuaternaria y qué horizonte de expectativa de vida guía la suspensión del tamizaje oncológico en adultos mayores?", "Acciones para evitar daño por intervencionismo médico innecesario y sobrediagnóstico; los tamizajes de colon y mama se suspenden si la expectativa de vida es <10 años."),
                card("Según las guías USPSTF vigentes, ¿a qué edades y con qué criterios exactos se indica la TC de tórax de dosis baja anual para cáncer pulmonar?", "Adultos de 50 a 80 años con tabaquismo >=20 paquetes-año que fuman actualmente o dejaron hace <15 años y son candidatos a tratamiento curativo."),
                card("¿Qué conducta obliga un resultado positivo en una prueba inmunoquímica fecal (FIT) de tamizaje colorrectal?", "Realizar colonoscopia diagnóstica completa obligatoria; nunca debe repetirse el FIT para 'confirmar' ni sustituirse por otra prueba de heces."),
                card("¿Qué pruebas componen el tamizaje infeccioso universal actual recomendado al menos una vez en adultos de riesgo promedio?", "VIH (15–65 años), anti-VHC (18–79 años) y triple panel de VHB (HBsAg, anti-HBs y anti-HBc total en todos los adultos >=18 años)."),
                card("¿Cuál es la recomendación actual de la USPSTF para iniciar aspirina en prevención cardiovascular primaria en adultos >=60 años?", "Grado D (recomendación en contra de iniciar): el riesgo de sangrado mayor supera el beneficio potencial en prevención primaria a partir de los 60 años."),
                card("¿Qué esquemas antineumocócicos simplificados recomienda el ACIP para adultos >=50 años o con comorbilidades crónicas?", "Dosis única de vacuna conjugada PCV20 o PCV21, o alternativamente PCV15 seguida de PPSV23 >=1 año después (>=8 semanas en inmunocompromiso/asplenia)."),
                card("¿En qué adultos está indicada la vacuna recombinante contra herpes zóster (RZV/Shingrix) y por qué es segura en inmunocomprometidos?", "En todos los adultos >=50 años y en inmunocomprometidos >=19 años (2 dosis); es segura porque es una vacuna recombinante adyuvada sin virus vivos."),
                card("¿Qué dosis de corticosteroides sistémicos contraindica la administración de vacunas vivas atenuadas (SRP, varicela, fiebre amarilla)?", "Prednisona >=20 mg/día (o equivalente) durante >=14 días consecutivos, así como biológicos anti-TNF/anti-CD20, quimioterapia activa y VIH con CD4 <200 células/µL."),
                card("¿Cuál es la ventana mínima recomendada para aplicar vacunas inactivadas y vacunas vivas antes de iniciar terapia inmunosupresora programada?", "Al menos 2 semanas antes para vacunas inactivadas y al menos 4 semanas antes para vacunas vivas atenuadas."),
                card("¿Qué cuatro vacunas contra patógenos encapsulados son obligatorias en pacientes con asplenia anatómica o funcional?", "Neumococo conjugado (PCV20/21), meningococo MenACWY (2 dosis + refuerzo c/5 a), meningococo MenB y Haemophilus influenzae tipo b (Hib)."),
                card("¿Cuándo debe aplicarse la vacuna Tdap en mujeres embarazadas y cuál es su objetivo inmunológico principal?", "Una dosis en CADA embarazo entre las semanas 27 y 36 de gestación, para maximizar la transferencia transplacentaria de anticuerpos contra Bordetella pertussis al recién nacido."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 54 años con artritis reumatoide grave iniciará rituximab en cinco semanas; nunca recibió vacuna de varicela ni padeció la enfermedad (serología IgG negativa), tampoco tiene PCV20 ni influenza de temporada. ¿Cuál es la secuencia de vacunación más segura y eficaz?",
                    [
                        "Aplicar HOY vacuna viva de varicela (>=4 semanas antes de rituximab) junto con PCV20 e influenza inactivada, completando vacunas inactivadas antes de iniciar la depleción de células B",
                        "Iniciar rituximab mañana y aplicar varicela viva dos semanas después de la primera infusión",
                        "Posponer todas las vacunas hasta tres meses después de rituximab cuando la respuesta humoral es máxima",
                        "Evitar PCV20 e influenza porque están contraindicadas en enfermedades autoinmunes",
                    ],
                    0,
                    "Con cinco semanas de margen se cumple la ventana segura (>=4 semanas para vivas y >=2 semanas para inactivadas) antes de rituximab, fármaco que anula la respuesta humoral durante 6–12 meses.",
                ),
                preg(
                    "Un estudio observacional reporta que un nuevo tamizaje con resonancia corporal total aumenta la sobrevida a 5 años del cáncer renal de 65 % a 88 %, pero la mortalidad acumulada específica por cáncer renal a 10 años en la población tamizada es idéntica a la no tamizada. ¿Qué sesgos explican principalmente este hallazgo?",
                    [
                        "Sesgo de memoria y sesgo de desgaste diferencial",
                        "Sesgo de tiempo de adelanto (lead-time), sesgo de duración (length-time) y sobrediagnóstico de tumores indolentes",
                        "Sesgo de confusión por indicación terapéutica únicamente",
                        "Sesgo de publicación por tamaño muestral pequeño",
                    ],
                    1,
                    "Aumentar la supervivencia aparente desde el diagnóstico sin reducir la mortalidad poblacional real es la firma clásica del lead-time bias, length-time bias y sobrediagnóstico.",
                ),
                preg(
                    "Una mujer de 67 años sana acude a control preventivo; sus últimas tres citologías cervicales y dos pruebas de VPH entre los 52 y 65 años fueron completamente negativas y nunca tuvo lesión intraepitelial. ¿Cuál es la recomendación basada en evidencia para cáncer cervicouterino?",
                    [
                        "Continuar citología cervical anual de por vida independientemente de los resultados previos",
                        "Realizar co-prueba (VPH + citología) cada dos años hasta los 80 años",
                        "Suspender el tamizaje de cáncer cervicouterino porque superó los 65 años con cribado previo adecuado negativo y sin antecedentes de NIC2+",
                        "Solicitar ultrasonido transvaginal y CA-125 en sustitución de la citología",
                    ],
                    2,
                    "USPSTF recomienda suspender el tamizaje de cáncer cervicouterino en >65 años con cribado previo adecuado negativo (3 citologías o 2 pruebas VPH negativas en los últimos 10 años, la última en <=5 años) sin historia de NIC2+.",
                ),
                preg(
                    "Un varón de 64 años con hipertensión controlada, sin enfermedad cardiovascular aterosclerótica previa y riesgo cardiovascular a 10 años de 12 %, pregunta si debe tomar aspirina 100 mg diarios para prevenir un primer infarto. ¿Cuál es la conducta basada en la evidencia USPSTF?",
                    [
                        "Iniciar aspirina 100 mg/día obligatoriamente porque su riesgo supera el 10 %",
                        "Iniciar aspirina 325 mg/día combinada con clopidogrel en prevención primaria",
                        "Indicar aspirina únicamente si suspende su estatina",
                        "No iniciar aspirina en prevención primaria (USPSTF grado D en >=60 años) y priorizar control estricto de TA, estatina de intensidad moderada y estilo de vida",
                    ],
                    3,
                    "En adultos >=60 años sin ECV establecida, la USPSTF recomienda en contra de iniciar aspirina en prevención primaria (grado D) porque el riesgo hemorrágico anula o supera el beneficio isquémico; la estatina sí está indicada.",
                ),
                preg(
                    "Un varón de 36 años recién diagnosticado con infección por VIH inicia terapia antirretroviral con linfocitos CD4 de 130 células/µL y serología negativa para sarampión, varicela y hepatitis B. ¿Qué vacunas están indicadas HOY y cuáles deben diferirse?",
                    [
                        "Aplicar hoy vacunas inactivadas/recombinantes (PCV20/21, VHB, influenza inactivada, MenACWY, RZV) y diferir SRP y varicela hasta que alcance CD4 >=200 células/µL",
                        "Aplicar hoy SRP y varicela de forma urgente antes de que bajen más los CD4",
                        "No aplicar ninguna vacuna mientras los CD4 estén debajo de 500 células/µL",
                        "Aplicar únicamente vacuna viva de fiebre amarilla y diferir neumococo",
                    ],
                    0,
                    "Con CD4 <200 células/µL las vacunas vivas (SRP, varicela) están estrictamente contraindicadas; las vacunas inactivadas y recombinantes (incluida RZV) son seguras y deben aplicarse sin demora.",
                ),
                preg(
                    "Un varón de 69 años fumador de 15 paquetes-año (dejó de fumar hace 20 años) acude a valoración preventiva. Su exploración es normal y no refiere síntomas. ¿Cuál estudio de tamizaje tiene recomendación grado B de la USPSTF en este paciente?",
                    [
                        "TC de tórax de dosis baja anual por cáncer pulmonar",
                        "Ultrasonido abdominal único para tamizaje de aneurisma de aorta abdominal (varón 65–75 años que fumó alguna vez)",
                        "Tamizaje con ultrasonido tiroideo y antígeno carcinoembrionario",
                        "Prueba de esfuerzo electrocardiográfica en banda sinfín asintomática",
                    ],
                    1,
                    "No cumple criterio de pulmón (<20 paq-año y >15 años de abstinencia), pero sí cumple indicación grado B de ultrasonido único para AAA (todo varón de 65–75 años que haya fumado >=100 cigarrillos en su vida).",
                ),
                preg(
                    "Un adulto de 77 años sano sin antecedentes de vacunación contra VSR ni herpes zóster, quien recibió únicamente PPSV23 hace 6 años, acude en octubre a consulta de Medicina Interna. ¿Qué esquema de inmunización actualizado le corresponde?",
                    [
                        "No requiere ninguna vacuna nueva porque ya recibió PPSV23 hace 6 años",
                        "Repetir únicamente PPSV23 y evitar influenza de alta dosis por su edad",
                        "Influenza de alta dosis/adyuvada anual, dosis única de PCV20 o PCV21, dosis única de vacuna VSR y serie de dos dosis de zóster recombinante (RZV)",
                        "Aplicar exclusivamente vacuna viva atenuada de herpes zóster y Td",
                    ],
                    2,
                    "En >=75 años corresponde influenza preferente (alta dosis/adyuvada/recombinante), PCV20/21 (si solo tuvo PPSV23 previa >=1 año antes), dosis única de VSR y serie de dos dosis de RZV.",
                ),
                preg(
                    "Un paciente de 52 años asintomático obtuvo un resultado positivo en una prueba inmunoquímica fecal (FIT) realizada como tamizaje anual de cáncer colorrectal. Refiere que tiene hemorroides ocasionales. ¿Cuál es la conducta diagnóstica correcta?",
                    [
                        "Atribuir el resultado a hemorroides y repetir el FIT el próximo año",
                        "Repetir tres muestras de FIT la próxima semana y solo hacer colonoscopia si todas salen positivas",
                        "Solicitar sangre oculta en heces con guayaco como desempate",
                        "Indicar colonoscopia diagnóstica completa sin demora, ya que un FIT positivo exige evaluación endoscópica total del colon independientemente de hemorroides",
                    ],
                    3,
                    "Todo FIT positivo en tamizaje obliga a colonoscopia completa; repetir pruebas en heces o atribuir el sangrado a hemorroides retrasa el diagnóstico de neoplasias colónicas curables.",
                ),
            ],
            "caso": {
                "titulo": "Consulta externa de Medicina Interna: prevención personalizada antes de inmunosupresión",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude a consulta una mujer de 58 años con lupus eritematoso sistémico y nefritis lúpica estable en remisión parcial, que toma prednisona 25 mg/día desde hace tres semanas y está programada para iniciar rituximab dentro de cuatro semanas. Fuma 1 cajetilla diaria desde los 30 años (28 paquetes-año) y nunca se ha hecho tamizajes ni vacunas de adulto. ¿Qué vacuna está ESTRICTAMENTE contraindicada hoy por su dosis actual de esteroides?",
                        "opciones": [
                            {"t": "Vacuna recombinante contra herpes zóster (RZV/Shingrix)", "ok": False, "ir": "n1", "fb": "RZV es una vacuna recombinante sin virus vivos: es segura y está fuertemente indicada en adultos inmunocomprometidos >=19 años."},
                            {"t": "Vacunas vivas atenuadas (SRP, varicela viva o fiebre amarilla) debido a prednisona >=20 mg/día por >=14 días", "ok": True, "ir": "n2", "fb": "Exacto: prednisona >=20 mg/día durante >=14 días produce inmunosupresión significativa que contraindica vacunas vivas atenuadas por riesgo de infección diseminada."},
                            {"t": "Vacuna conjugada antineumocócica PCV20 e influenza inactivada", "ok": False, "ir": "n1", "fb": "Ambas son vacunas inactivadas/conjugadas completamente seguras y urgentes antes de iniciar rituximab."},
                        ],
                    },
                    "n2": {
                        "texto": "Aprovechas las cuatro semanas previas a rituximab para aplicarle las vacunas inactivadas prioritarias antes de que ocurra depleción de linfocitos B. Además solicitas el tamizaje infeccioso obligatorio antes de anti-CD20. ¿Qué combinación de vacunas y serologías es la más acertada?",
                        "opciones": [
                            {"t": "Aplicar hoy PCV20/21, influenza inactivada y primera dosis de RZV + solicitar triple panel de VHB (HBsAg, anti-HBs, anti-HBc), anti-VHC, VIH e IGRA para TB latente", "ok": True, "ir": "n3", "fb": "Excelente manejo R3: vacunas antes de rituximab (>=2 semanas de margen) y tamizas obligatoriamente VHB (incluyendo anti-HBc por riesgo letal de reactivación con anti-CD20) y TB latente."},
                            {"t": "Esperar a terminar los dos ciclos de rituximab para que las vacunas tengan mejor respuesta y pedir solo HBsAg", "ok": False, "ir": "n2", "fb": "Error crítico: rituximab anula la respuesta humoral durante 6–12 meses y omitir anti-HBc pasa por alto infección pasada por VHB con altísimo riesgo de reactivación fulminante."},
                            {"t": "Aplicar únicamente Tdap y diferir pruebas de hepatitis porque no tiene ictericia", "ok": False, "ir": "n2", "fb": "Inaceptable antes de anti-CD20 y omite las principales causas infecciosas prevenibles en inmunocompromiso."},
                        ],
                    },
                    "n3": {
                        "texto": "Ahora integras el plan de tamizaje oncológico y de salud ósea para esta mujer de 58 años con 28 paquetes-año activos y uso crónico de glucocorticoides. ¿Qué paquete preventivo basado en evidencia corresponde ordenar?",
                        "opciones": [
                            {"t": "Ultrasonido tiroideo, CA-125 sérico y marcadores tumorales múltiples cada 6 meses", "ok": False, "ir": "n3", "fb": "Cribados grado D sin evidencia de beneficio en mortalidad y alto riesgo de sobrediagnóstico y cascadas invasivas."},
                            {"t": "Esperar hasta los 65 años para cualquier tamizaje de cáncer o densidad ósea", "ok": False, "ir": "n3", "fb": "Omite tamizajes con fuerte recomendación grado A/B que ya le corresponden hoy por edad, tabaquismo y uso de esteroides."},
                            {"t": "Mastografía bienal, tamizaje de cáncer colorrectal (colonoscopia o FIT), prueba VPH/citología cervical, TC de tórax de dosis baja anual (cumple 50–80 y >=20 paq-año) y DXA ósea por uso crónico de glucocorticoides", "ok": True, "ir": "n4", "fb": "Plan preventivo completo y basado en guías: cubre los cuatro cribados oncológicos aplicables más densitometría ósea precoz por esteroides sistémicos."},
                        ],
                    },
                    "n4": {
                        "texto": "La paciente expresa interés en dejar de fumar tras explicarle los resultados de su evaluación. ¿Qué intervención de cesación tabáquica ofrece la mayor tasa de éxito sostenido?",
                        "opciones": [
                            {"t": "Aplicar consejería estructurada 5A combinada con farmacoterapia de primera línea (vareniclina o reemplazo nicotínico combinado: parche + rescate) y cita de seguimiento", "ok": True, "ir": "fin", "fb": "Máximo nivel de evidencia: la combinación de apoyo conductual 5A y farmacoterapia duplica a triplica la abstinencia sostenida a un año."},
                            {"t": "Indicar cigarrillo electrónico sin consejería como reemplazo indefinido", "ok": False, "ir": "n4", "fb": "Los cigarrillos electrónicos no son terapia de primera línea aprobada y mantienen adicción a nicotina y daño pulmonar."},
                            {"t": "Aconsejarle que reduzca poco a poco por fuerza de voluntad sin fármacos porque tiene lupus", "ok": False, "ir": "n4", "fb": "La fuerza de voluntad aislada tiene éxito <5 % al año; la farmacoterapia de primera línea es segura y altamente eficaz."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso preventivo resuelto con excelencia. Protegiste a la paciente de vacunas vivas contraindicadas, completaste inmunizaciones y tamizaje de reactivación VHB antes de rituximab, aplicaste tamizajes USPSTF pertinentes e iniciaste cesación tabáquica efectiva.",
                    },
                },
            },
            "guias": [
                {"nombre": "USPSTF — A and B Recommendations for Adult Preventive Services", "anio": 2024, "url": "https://www.uspreventiveservicestaskforce.org/uspstf/recommendation-topics/uspstf-a-and-b-recommendations"},
                {"nombre": "CDC / ACIP — Recommended Adult Immunization Schedule (United States)", "anio": 2025, "url": "https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html"},
                {"nombre": "IDSA — Clinical Practice Guideline for Vaccination of the Immunocompromised Host", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24311479/"},
                {"nombre": "DOF México — NOM-036-SSA2-2012, Prevención y control de enfermedades. Aplicación de vacunas", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5270654&fecha=28/09/2012"},
            ],
        },
        # =====================================================================
        # TEMA 4: Determinantes sociales de la salud y medicina comunitaria
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b6-determinantes-sociales-comunitaria",
            "titulo": "Determinantes sociales de la salud y medicina comunitaria",
            "subtitulo": "Adherencia terapéutica multidimensional, inequidades en salud en México, salud en migración y control comunitario de enfermedades crónicas no transmisibles",
            "anio": "R3",
            "bloque": 6,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Determinantes sociales OMS, cinco dimensiones de adherencia, inequidades y gasto de bolsillo en México, salud migrante y estrategia HEARTS en ECNT",
            "minutos": 20,
            "preguntaInicial": "Ingresa por tercera vez en cinco meses un jornalero de 57 años con cetoacidosis diabética recurrente; en el expediente lo etiquetan como 'mal apegado', pero al interrogarlo descubres que trabaja sin refrigeración para su insulina, paga sus medicamentos de bolsillo y solo estudió tercero de primaria: ¿cómo diagnosticas sus determinantes sociales y rediseñas un plan realista que rompa el ciclo de reingresos?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El mejor algoritmo farmacológico fracasa en la realidad cotidiana si ignora el entorno social, económico y territorial donde vive el paciente. La evidencia epidemiológica demuestra que los determinantes sociales, conductuales y ambientales explican entre 50 y 80 % de los desenlaces en salud poblacional, mientras la atención clínica directa aporta apenas alrededor de 15 a 20 %. En esta lección integrarás el marco de determinantes sociales de la OMS, la ciencia de la adherencia terapéutica, las inequidades estructurales en México, el cuidado de personas migrantes y los modelos comunitarios efectivos para enfermedades crónicas no transmisibles.",
                "secciones": [
                    {
                        "titulo": "Marco conceptual de los determinantes sociales de la salud (OMS) y tamizaje clínico",
                        "rotulos": [
                            "Determinantes estructurales e intermediarios",
                            "Desigualdad frente a inequidad en salud",
                            "Gradiente socioeconómico y carga alostática",
                            "Tamizaje de necesidades sociales en clínica",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-determinantes-mexico",
                            "Arquitectura de los determinantes sociales de la salud (OMS), adherencia terapéutica, inequidades en México y cuidado de ECNT.",
                        ),
                        "puntos": [
                            "La OMS define los determinantes sociales de la salud (DSS) como las condiciones en que las personas nacen, crecen, trabajan, viven y envejecen. Distingue determinantes estructurales (contexto político-económico, ingreso, escolaridad, ocupación, género y origen étnico) e intermediarios (vivienda, alimentación, trabajo, entorno psicosocial y acceso a servicios de salud).",
                            "En salud pública conviene diferenciar desigualdad de inequidad: desigualdad es cualquier diferencia medible entre grupos (algunas biológicas inevitables), mientras inequidad es una diferencia sistemática, injusta y socialmente evitable —como mortalidad materna o por diabetes tres veces mayor en municipios altamente marginados— que exige acción clínica y política.",
                            "La posición socioeconómica opera como un gradiente social continuo: cada escalón descendente empeora la esperanza de vida saludable y eleva cardiopatía isquémica, diabetes y ERC. El estrés crónico por precariedad o discriminación incrementa la carga alostática (inflamación de bajo grado e hiperactivación HPA), traduciendo adversidad social en daño biológico.",
                            "En piso médico el tamizaje estructurado mediante herramientas breves (PRAPARE o AHC-HRSN) evalúa cinco dominios accionables: seguridad alimentaria, vivienda y electricidad (refrigeración de insulina), transporte, costo de medicamentos y alfabetización en salud, activando oportunamente trabajo social y redes comunitarias antes del alta.",
                        ],
                    },
                    {
                        "titulo": "Adherencia terapéutica: cinco dimensiones de la OMS e intervenciones con mayor evidencia",
                        "rotulos": [
                            "De cumplimiento punitivo a adherencia compartida",
                            "Cinco dimensiones de la adherencia (OMS)",
                            "Medición clínica sin estigma y PDC >=80 %",
                            "Simplificación, teach-back y entrevista motivacional",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Infografía de prevención clínica, cinco dimensiones de adherencia terapéutica e intervenciones comunitarias en México.",
                        ),
                        "puntos": [
                            "Cerca de 50 % de los pacientes con ECNT no toma sus fármacos correctamente al cabo de un año, causando fracaso terapéutico y reingresos evitables. El término punitivo 'incumplimiento' fue reemplazado por 'adherencia terapéutica': grado en que la conducta corresponde con el plan acordado de manera compartida.",
                            "La OMS identifica cinco dimensiones interactuantes de la adherencia: factores socioeconómicos (costo, transporte, red), del sistema de salud (desabasto, tiempo de consulta), de la enfermedad (cronicidad asintomática, depresión), de la terapia (polifarmacia, múltiples horarios, efectos adversos) y del paciente (creencias, olvido, alfabetización en salud).",
                            "Explora la adherencia con preguntas normalizadoras sin juzgar ('a muchos pacientes se les dificulta tomar todas sus dosis; en la última semana, ¿cuántos días faltó alguna?') para disminuir sesgo de deseabilidad. Objetivamente se evalúa mediante la proporción de días cubiertos (PDC) en farmacia, considerando buena adherencia un PDC >=80 %.",
                            "Las estrategias de mayor eficacia comprobada incluyen simplificar a combinaciones en dosis fija y tomas únicas diarias, prescribir genéricos accesibles del Compendio Nacional, aplicar la técnica teach-back (pedir al paciente explicar cómo tomará cada fármaco), pastilleros, entrevista motivacional e involucrar activamente a cuidadores.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 66 años con hipertensión, diabetes tipo 2 y cardiopatía isquémica egresa con 9 tabletas diarias repartidas en cuatro horarios distintos; a las seis semanas reingresa con TA 190/105 mmHg y HbA1c 10.4 %. Identifica tres dimensiones OMS involucradas y propone dos cambios concretos de alto impacto.",
                            "respuesta": "Intervienen factores relacionados con la terapia (polifarmacia y 4 horarios complejos), socioeconómicos/sistema (acceso y costo) y del paciente (dificultad de comprensión o memoria). Cambios prioritarios: simplificar a combinaciones en dosis fija de una toma matutina (ej. IECA/ARA-II + calcioantagonista/tiazida) disponibles en su unidad de primer nivel, y verificar comprensión con la técnica teach-back junto a un familiar usando una tabla visual de horarios.",
                        },
                    },
                    {
                        "titulo": "Inequidades en salud en México: fragmentación del sistema, brechas territoriales y gasto de bolsillo",
                        "rotulos": [
                            "Segmentación del sistema de salud mexicano",
                            "Brechas territoriales y pueblos indígenas",
                            "Gasto de bolsillo y consultorios de farmacia",
                            "Competencia cultural y equidad de género",
                        ],
                        "puntos": [
                            "El sistema sanitario mexicano es históricamente segmentado según condición laboral: seguridad social formal (IMSS, ISSSTE, PEMEX, fuerzas armadas), subsistemas públicos para población sin seguridad social (IMSS-Bienestar y servicios estatales) y sector privado heterogéneo, perpetuando brechas en presupuesto per cápita, acceso a especialistas y continuidad.",
                            "Persisten marcadas brechas norte-sur y urbano-rurales, afectando desproporcionadamente municipios de muy alta marginación y población indígena (Chiapas, Oaxaca, Guerrero): allí se concentran mayores tasas de mortalidad materna e infantil, diagnósticos oncológicos tardíos y progresión acelerada de diabetes y enfermedad renal terminal.",
                            "El gasto de bolsillo en México supera 40 % del gasto total en salud (más del doble del promedio OCDE ~18–20 %), exponiendo a millones de familias a gasto catastrófico. El desabasto y tiempos de espera impulsan el uso de consultorios adyacentes a farmacias (CAF), con atención fragmentada, sobreprescripción y nulo seguimiento crónico.",
                            "En clínica, combatir inequidades requiere competencia intercultural y perspectiva de género: emplear intérpretes para lenguas originarias, conciliar herbolaria sin descalificación, reconocer barreras por roles de cuidado en mujeres y diseñar recetas financieramente viables acordes al cuadro básico disponible.",
                        ],
                    },
                    {
                        "titulo": "Salud de personas migrantes y poblaciones móviles en el corredor Mesoamérica–México–EE.UU.",
                        "rotulos": [
                            "México como corredor migratorio cuádruple",
                            "Perfil epidemiológico dual: trauma, infección y ECNT",
                            "Marco jurídico y derecho a la salud sin estigma",
                            "Adaptaciones clínicas para poblaciones móviles",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-determinantes-mexico",
                            "Determinantes sociales en migración, protección financiera en México y red comunitaria de atención a enfermedades crónicas.",
                        ),
                        "puntos": [
                            "México constituye simultáneamente un país de origen, tránsito, destino y retorno de cientos de miles de personas migrantes provenientes de Centroamérica, el Caribe, Sudamérica y otras regiones, además de millones de jornaleros agrícolas internos. En cada fase del desplazamiento —tránsito irregular, albergues saturados, detenciones o deportación— se acumulan exposiciones extremas: deshidratación, golpes de calor, lesiones traumáticas por accidentes o violencia, violencia sexual, extorsión, trastorno de estrés postraumático y depresión grave.",
                            "Desde la perspectiva de Medicina Interna, las personas migrantes presentan un perfil epidemiológico dual. Por un lado, el hacinamiento en albergues, el acceso limitado a agua potable y los esquemas incompletos favorecen infecciones respiratorias, tuberculosis pulmonar, enfermedades prevenibles por vacunación (sarampión, varicela, influenza), parasitosis intestinales, infecciones de transmisión sexual/VIH y enfermedades vectoriales importadas según origen (dengue, enfermedad de Chagas, malaria). Por otro lado, muchos migrantes adultos padecen hipertensión, diabetes o infección por VIH cuyo tratamiento se interrumpe bruscamente durante el trayecto, debutando en urgencias con cetoacidosis, crisis hipertensiva o infecciones oportunistas.",
                            "El marco jurídico mexicano —Artículo 4.º constitucional y Ley de Migración— consagra el derecho a la protección de la salud para toda persona en territorio nacional con independencia de su situación migratoria, prohibiendo condicionar la atención de urgencia o programas de salud pública a la exhibición de documentos migratorios. El temor a la deportación o la discriminación institucional constituye una de las mayores barreras de acceso, generando retrasos críticos en enfermedades contagiosas como tuberculosis que afectan tanto al individuo como a la salud comunitaria.",
                            "El internista debe adaptar el plan terapéutico a la movilidad real del paciente: prescribir esquemas simplificados, termoestables y de amplio acceso internacional (evitando fármacos exóticos o que exijan cadena de frío si no cuenta con refrigeración), iniciar tratamientos de dosis única observada cuando aplique (por ejemplo, ITS), aplicar vacunas faltantes antes del alta, entregar un resumen clínico claro y portátil (en papel plastificado o fotografía digital en su teléfono) con diagnósticos, alergias, laboratorios y dosis genéricas, y enlazar con redes de albergues y organizaciones humanitarias.",
                        ],
                    },
                    {
                        "titulo": "Carga de enfermedades crónicas no transmisibles (ECNT) en México y determinantes comerciales",
                        "rotulos": [
                            "Panorama epidemiológico ENSANUT en México",
                            "Determinantes comerciales de la salud",
                            "Políticas fiscales y etiquetado frontal NOM-051",
                            "Cascada de atención y fracaso hospitalocéntrico",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Epidemiología de ECNT en México, determinantes comerciales y cascada poblacional de diagnóstico, tratamiento y control.",
                        ),
                        "puntos": [
                            "México atraviesa una transición epidemiológica polarizada dominada por enfermedades crónicas no transmisibles (ECNT) que representan más de 75 % de la mortalidad nacional, encabezadas por cardiopatía isquémica, diabetes mellitus, tumores malignos, enfermedad hepática y enfermedad cerebrovascular. Según los resultados recientes de la Encuesta Nacional de Salud y Nutrición (ENSANUT), más de 75 % de los adultos mexicanos vive con sobrepeso u obesidad, alrededor de 18 % padece diabetes (con cerca de un tercio sin diagnóstico previo) y entre 30 y 47 % presenta hipertensión arterial según el umbral empleado.",
                            "El concepto de determinantes comerciales de la salud explica cómo las estrategias corporativas de producción, mercadotecnia intensiva, disponibilidad ubicua y cabildeo de industrias de alimentos ultraprocesados, bebidas azucaradas, tabaco y alcohol moldean entornos obesogénicos y adictivos que superan la responsabilidad individual. Comprender estos determinantes permite al internista abandonar discursos culpabilizadores y educar al paciente sobre cómo navegar un entorno alimentario hostil.",
                            "México ha sido referente regional en políticas poblacionales basadas en evidencia para contrarrestar determinantes comerciales: el impuesto especial a bebidas azucaradas y alimentos de alta densidad calórica (reduciendo compras especialmente en hogares de menores ingresos), el etiquetado frontal de advertencia con sellos octagonales negros (NOM-051-SCFI/SSA1-2020) que facilita decisiones rápidas incluso con baja alfabetización nutricional, la prohibición de grasas trans industriales y el fortalecimiento de espacios 100 % libres de humo de tabaco.",
                            "Al analizar la 'cascada de atención' de diabetes e hipertensión en México (prevalencia -> diagnóstico -> tratamiento -> retención -> control efectivo), el mayor desplome ocurre entre el diagnóstico y el control real: menos de un tercio de los pacientes con diabetes diagnosticada alcanza HbA1c <7 % y apenas una minoría de hipertensos mantiene presión arterial <140/90 mmHg. Esto demuestra que invertir exclusivamente en hospitales de tercer nivel para tratar infartos, amputaciones y diálisis resulta financieramente insostenible sin fortalecer el control poblacional en el primer nivel.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un director hospitalario argumenta que la alta tasa de amputaciones y enfermedad renal terminal por diabetes en su región se resuelve contratando más nefrólogos y cirujanos vasculares. Desde el análisis de la cascada de atención de ECNT y determinantes sociales, ¿qué contrapropuesta estratégica le presentas?",
                            "respuesta": "Aunque se requiere capacidad resolutiva terciaria, el cuello de botella poblacional radica en la cascada primaria (diagnóstico oportuno, abasto continuo de fármacos esenciales, control glucémico/tensional efectivo y tamizaje anual de albuminuria y pie diabético). Sin fortalecer el primer nivel con protocolos estandarizados, equipos comunitarios y enlace post-egreso, la demanda de diálisis y amputaciones seguirá creciendo exponencialmente.",
                        },
                    },
                    {
                        "titulo": "Medicina comunitaria, Modelo de Atención Crónica (CCM) y abogacía clínica del internista",
                        "rotulos": [
                            "Modelo de Atención Crónica de Wagner (CCM)",
                            "Iniciativa HEARTS de la OPS/OMS en primer nivel",
                            "Equipos interprofesionales y promotores de salud",
                            "Transiciones seguras y reducción de reingresos",
                        ],
                        "puntos": [
                            "El Modelo de Atención a Enfermedades Crónicas (Chronic Care Model, CCM) de Wagner propone sustituir la consulta reactiva episódica por un sistema proactivo que produce interacciones productivas entre un paciente informado y activado y un equipo de salud preparado. Integra seis pilares: organización del sistema sanitario, apoyo a la autogestión del paciente, rediseño de la prestación de servicios (visitas programadas y seguimiento activo), soporte a decisiones basadas en guías, sistemas de información clínica (registros poblacionales de pacientes no controlados) y vinculación con recursos comunitarios.",
                            "La iniciativa técnica HEARTS en las Américas de la OPS/OMS —adoptada progresivamente en centros de salud de México— operacionaliza el manejo poblacional de hipertensión y riesgo cardiovascular mediante seis módulos: Hábitos saludables, Evidencia en protocolos farmacológicos estandarizados (favoreciendo combinaciones en dosis fija), Acceso garantizado a medicamentos esenciales y tensiómetros validados, Evaluación de Riesgo cardiovascular, Trabajo en equipos multidisciplinarios y Sistemas de monitoreo con indicadores trimestrales de cobertura y control.",
                            "La medicina comunitaria efectiva descansa en la redistribución de tareas (task-sharing) con equipos interprofesionales que integran enfermería, nutrición, psicología, trabajo social y promotores comunitarios de salud (CHW). Los promotores, al pertenecer a la misma comunidad y compartir idioma y cultura, han demostrado en ensayos aleatorizados mejorar significativamente el control de HbA1c, presión arterial, adherencia a tuberculosis y asistencia a tamizajes oncológicos en poblaciones vulnerables.",
                            "Incluso trabajando dentro de un hospital de alta especialidad, el internista R3 ejerce la medicina comunitaria y la abogacía clínica al diseñar transiciones seguras de cuidado: conciliar medicamentos según disponibilidad real del primer nivel, verificar comprensión con teach-back, asegurar abasto puente para las primeras semanas, programar telemedicina o cita confirmada dentro de los primeros 7 a 14 días post-egreso y documentar barreras sociales para activar redes de apoyo, reduciendo así los reingresos evitables a treinta días.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz operativa de determinantes sociales, adherencia y estrategias comunitarias",
                    "columnas": ["Desafío clínico-social", "Indicador o herramienta clave", "Intervención clínica inmediata", "Nivel sistémico / comunitario"],
                    "filas": [
                        ["Baja adherencia a ECNT", "PDC <80 %; 5 dimensiones OMS", "Simplificar a dosis fija combinada + entrevista motivacional", "Abasto continuo en primer nivel + seguimiento por enfermería"],
                        ["Baja alfabetización en salud", "Dificultad para leer recetas/dosis", "Técnica teach-back + tabla visual con iconos de horario", "Etiquetado frontal NOM-051 + materiales en lengua originaria"],
                        ["Barrera financiera / desabasto", "Gasto de bolsillo >40 % en México", "Prescribir genéricos del Compendio Nacional costo-efectivos", "Protección financiera pública y fortalecimiento IMSS-Bienestar"],
                        ["Paciente migrante móvil", "Interrupción de insulina/ARV/TB", "Esquema termoestable portable + resumen clínico físico/digital", "Atención sin requisitos migratorios (Art. 4) + enlace albergues"],
                        ["Descontrol masivo de HTA/DM", "Cascada de atención <30 % control", "Transición segura al alta con cita en 7–14 días", "Modelo CCM de Wagner + estrategia HEARTS OPS/OMS + promotores"],
                    ],
                },
                "banderas_rojas": [
                    "Etiquetar a un paciente como 'mal apegado' o 'rebelde' en el expediente sin haber investigado costo de medicamentos, desabasto, analfabetismo funcional, depresión o falta de refrigeración.",
                    "Condicionar la atención de urgencia o de enfermedades transmisibles (como tuberculosis o VIH) en una persona migrante a la presentación de documentación migratoria regular.",
                    "Egresar a un paciente con múltiples ECNT con un esquema de cuatro horarios y medicamentos de marca fuera del cuadro básico sin verificar si podrá adquirirlos ni aplicar teach-back.",
                    "Asumir que una persona que asiente con la cabeza durante una explicación rápida comprendió correctamente cómo titular su insulina o reconocer signos de alarma.",
                ],
                "perlas": [
                    "Los determinantes sociales, conductuales y ambientales explican 50–80 % de los resultados en salud; la atención médica directa solo aporta ~15–20 %.",
                    "La técnica teach-back no evalúa al paciente sino la claridad de nuestra explicación: pídele con calidez que te explique con sus palabras cómo tomará sus fármacos.",
                    "Un gasto de bolsillo superior al 40 % en México convierte cualquier receta innecesariamente costosa en una causa directa de abandono terapéutico y reingreso.",
                    "En personas migrantes, entregar un resumen clínico portátil con diagnósticos, alergias y fármacos genéricos garantiza continuidad vital a través de fronteras.",
                    "La iniciativa HEARTS (OPS/OMS) demuestra que protocolos estandarizados con combinaciones en dosis fija y equipos comunitarios duplican el control poblacional de hipertensión.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al cuarto tema del Bloque 6: determinantes sociales de la salud y medicina comunitaria. Hoy conectaremos la fisiopatología que dominas en piso con las fuerzas sociales, económicas y comunitarias que determinan si tu paciente se controla o reingresa el próximo mes.",
                "puentes": [
                    "Comencemos por el marco de determinantes sociales de la OMS, la diferencia entre desigualdad e inequidad y cómo tamizar necesidades sociales en clínica.",
                    "A continuación desglosaremos las cinco dimensiones de la adherencia terapéutica y las intervenciones prácticas con mayor evidencia como dosis fijas y teach-back.",
                    "Analicemos la realidad estructural de México: segmentación del sistema de salud, brechas territoriales e indígenas y el impacto del gasto de bolsillo.",
                    "Pasemos ahora a la salud de personas migrantes y poblaciones móviles en el corredor Mesoamérica–México–Estados Unidos y su marco jurídico de atención.",
                    "Revisemos la epidemia de enfermedades crónicas no transmisibles en México, los determinantes comerciales y las brechas críticas de la cascada de atención.",
                    "Cerraremos aplicando el Modelo de Atención Crónica de Wagner, la estrategia HEARTS de la OPS y las transiciones seguras desde el hospital hacia la comunidad.",
                ],
                "cierre": "Un internista completo entiende que la biología nunca ocurre en el vacío: indagar determinantes sociales, simplificar esquemas y tender puentes reales con la atención primaria y la comunidad salva tantas vidas como los fármacos más avanzados.",
            },
            "tarjetas": [
                card("¿Qué porcentaje aproximado de los desenlaces en salud poblacional explican los determinantes sociales/ambientales frente a la atención clínica directa?", "Los determinantes sociales, conductuales y ambientales explican aproximadamente 50–80 %, mientras que la atención médica directa aporta alrededor de 15–20 %."),
                card("¿Cuál es la diferencia conceptual clave entre 'desigualdad en salud' e 'inequidad en salud'?", "Desigualdad es cualquier diferencia medible entre grupos (algunas biológicas inevitables); inequidad es una diferencia sistemática, injusta y socialmente evitable."),
                card("¿Qué diferencia a los determinantes estructurales de los determinantes intermediarios en el marco de la OMS?", "Estructurales: contexto socioeconómico/político, ingresos, educación, género y etnicidad; intermediarios: vivienda, alimentación, trabajo, entorno psicosocial y acceso a servicios."),
                card("¿Cuáles son las cinco dimensiones de la adherencia terapéutica definidas por la OMS?", "Factores socioeconómicos, del sistema/equipo de salud, relacionados con la enfermedad, relacionados con la terapia y relacionados con el paciente."),
                card("¿En qué consiste la técnica clínica 'teach-back' y qué problema específico resuelve al egreso hospitalario?", "Pedir al paciente que explique con sus propias palabras cómo tomará sus medicamentos o cuidará su salud para verificar comprensión real, superando la baja alfabetización en salud."),
                card("¿Qué métrica de farmacia se usa como estándar objetivo de adherencia terapéutica y qué umbral suele definir buena adherencia?", "La proporción de días cubiertos (PDC, proportion of days covered), considerando tradicionalmente buena adherencia un PDC >=80 %."),
                card("¿Qué magnitud tiene aproximadamente el gasto de bolsillo en salud en México comparado con el promedio de la OCDE?", "En México supera el 40 % del gasto total en salud, más del doble del promedio de la OCDE (~18–20 %), generando alto riesgo de gasto catastrófico y abandono terapéutico."),
                card("¿Qué establece el marco jurídico mexicano (Art. 4.º constitucional y Ley de Migración) sobre el acceso a la salud de personas migrantes?", "Garantiza el derecho a la protección de la salud para toda persona en territorio nacional independientemente de su situación migratoria, prohibiendo exigir documentos para urgencias o salud pública."),
                card("¿Qué adaptación clínica documental es fundamental entregar al alta a un paciente migrante en tránsito con enfermedad crónica?", "Un resumen clínico portátil (físico o foto digital) con diagnósticos, alergias, laboratorios y fármacos genéricos termoestables que garantice continuidad en el siguiente punto del trayecto."),
                card("¿Qué son los 'determinantes comerciales de la salud' y qué dos políticas mexicanas los contrarrestan directamente?", "Prácticas corporativas (ultraprocesados, bebidas azucaradas, tabaco, alcohol) que moldean entornos nocivos; México aplica impuesto a bebidas azucaradas y etiquetado frontal NOM-051."),
                card("¿Qué seis pilares integran el Modelo de Atención Crónica (CCM) de Wagner para transformar el cuidado de ECNT?", "Organización del sistema, autogestión apoyada, diseño del sistema de prestación, apoyo a decisiones, sistemas de información clínica y recursos comunitarios."),
                card("¿Cuál es el propósito y los elementos centrales de la iniciativa HEARTS de la OPS/OMS en el primer nivel de atención?", "Mejorar el control poblacional de hipertensión y riesgo CV mediante hábitos saludables, protocolos estandarizados en dosis fija, abasto asegurado, evaluación de riesgo, trabajo en equipo y monitoreo."),
            ],
            "preguntas": [
                preg(
                    "Un jornalero de 57 años con diabetes tipo 2 ingresa por tercera vez en cinco meses con cetoacidosis diabética. Al aplicar un tamizaje estructurado de determinantes sociales descubres que duerme en un cuarto sin refrigerador, compra insulina con gasto de bolsillo porque su clínica queda a dos horas y no sabe leer etiquetas pequeñas. ¿Cuál es la intervención más efectiva al egreso?",
                    [
                        "Adecuar el régimen a plumas/insulina estable a temperatura ambiente o terapia costeable disponible en su centro más cercano, usar tabla visual con técnica teach-back, activar trabajo social y asegurar cita de transición",
                        "Aumentar la dosis de insulina basal-bolo a cuatro inyecciones diarias y advertirle que su falta de voluntad le causará amputación",
                        "Cambiar a un análogo ultra-costoso de patente fuera del cuadro básico sin verificar cobertura",
                        "Documentar 'incumplimiento crónico' en el expediente y dar el alta habitual sin involucrar trabajo social",
                    ],
                    0,
                    "Abordar las barreras concretas detectadas (cadena de frío, costo/acceso, baja alfabetización) mediante simplificación costo-efectiva, teach-back y trabajo social es la única vía para frenar reingresos evitables.",
                ),
                preg(
                    "Una clínica rural de primer nivel registra que 80 % de sus pacientes diagnosticados con hipertensión recibe prescripción, pero solo 22 % logra presión arterial <140/90 mmHg. Según la iniciativa HEARTS de la OPS/OMS, ¿qué intervención de rediseño del sistema tiene mayor impacto poblacional?",
                    [
                        "Referir a todos los pacientes hipertensos a cardiología de tercer nivel",
                        "Implementar protocolos farmacológicos estandarizados con combinaciones en dosis fija, abasto asegurado, tensiómetros validados, seguimiento por enfermería/promotores y monitoreo trimestral de control",
                        "Solicitar ecocardiograma y angiotomografía coronaria anual a todos los hipertensos",
                        "Sustituir los medicamentos antihipertensivos únicamente por folletos impresos sobre dieta",
                    ],
                    1,
                    "La estrategia HEARTS de la OPS/OMS demuestra incrementos sustanciales en control poblacional de hipertensión al estandarizar combinaciones en dosis fija, garantizar abasto y redistribuir tareas en equipos comunitarios.",
                ),
                preg(
                    "Acude a urgencias de un hospital público mexicano un migrante centroamericano en tránsito sin documentos migratorios regulares, con fiebre, tos productiva de cuatro semanas, pérdida de peso y baciloscopia positiva para tuberculosis pulmonar. ¿Cuál es la conducta ética, clínica y legalmente correcta?",
                    [
                        "Negar el tratamiento antifímico hasta que regularice su estatus ante el Instituto Nacional de Migración",
                        "Entregarle únicamente un analgésico y sugerirle continuar su viaje para tratarse en otro país",
                        "Iniciar inmediatamente tratamiento antituberculoso gratuito garantizado por el derecho constitucional a la salud, aplicar medidas de control de infecciones, otorgar resumen clínico portátil y coordinar red de apoyo/albergue",
                        "Solicitar el pago completo de la hospitalización por adelantado antes de administrar rifampicina e isoniazida",
                    ],
                    2,
                    "En México el derecho a la salud aplica a toda persona sin importar estatus migratorio; además, tratar oportunamente la tuberculosis protege simultáneamente la vida del paciente y la salud pública comunitaria.",
                ),
                preg(
                    "Al finalizar la consulta con un paciente de 68 años que inicia anticoagulación oral y ajuste de diuréticos tras hospitalización por insuficiencia cardiaca, ¿qué frase ejemplifica correctamente la técnica 'teach-back'?",
                    [
                        "'¿Le quedó todo claro sobre sus medicamentos nuevos? Si tiene dudas me avisa.'",
                        "'Firme aquí donde dice que recibió su receta y entendió todas las instrucciones.'",
                        "'¿Sabe usted qué es un antagonista de la vitamina K y su mecanismo en los factores dependientes?'",
                        "'Para asegurarme de que yo me expliqué bien, ¿podría contarme con sus propias palabras cómo y a qué hora tomará cada una de estas pastillas en casa?'",
                    ],
                    3,
                    "La técnica teach-back coloca la responsabilidad de la claridad en el médico y pide al paciente explicar el plan con sus propias palabras, revelando malentendidos reales antes del egreso.",
                ),
                preg(
                    "En el marco de los determinantes sociales de la OMS, ¿cuál de los siguientes factores corresponde específicamente a un determinante ESTRUCTURAL (y no meramente intermediario)?",
                    [
                        "Nivel de escolaridad, posición socioeconómica, género, origen étnico y políticas públicas de protección social",
                        "Humedad en las paredes de la vivienda del paciente",
                        "Consumo diario de tabaco y sedentarismo individual",
                        "Distancia en kilómetros al centro de salud local",
                    ],
                    0,
                    "Los determinantes estructurales son el contexto político-económico y los ejes de estratificación social (ingreso, educación, ocupación, género, etnicidad) que generan y distribuyen los determinantes intermediarios.",
                ),
                preg(
                    "Un paciente de 62 años con diabetes e hipertensión toma irregularmente sus cinco medicamentos (PDC de farmacia de 55 %). Al indagar sin juzgar refiere que olvida las tomas de mediodía y noche en su jornada laboral y que en ocasiones no alcanza a surtir los dos medicamentos que no hay en su clínica. ¿Qué combinación de dimensiones OMS de adherencia está operando?",
                    [
                        "Exclusivamente factores intrínsecos del paciente por falta de disciplina",
                        "Factores de la terapia (múltiples tomas), factores del sistema de salud (desabasto) y factores socioeconómicos (costo/horario laboral)",
                        "Únicamente factores relacionados con la enfermedad",
                        "Exclusivamente baja alfabetización numérica",
                    ],
                    1,
                    "La baja adherencia suele ser multifactorial; aquí confluyen complejidad del esquema terapéutico, desabasto del sistema de salud y barreras económicas/laborales.",
                ),
                preg(
                    "¿Por qué el etiquetado frontal de advertencia con sellos octagonales (NOM-051) y el impuesto a bebidas azucaradas en México representan intervenciones de alto impacto frente a la epidemia de ECNT?",
                    [
                        "Porque reemplazan por completo la necesidad de atención primaria y fármacos",
                        "Porque actúan únicamente sobre pacientes que ya sufrieron un infarto agudo",
                        "Porque modifican determinantes comerciales y el entorno alimentario a escala poblacional, reduciendo consumo de ultraprocesados especialmente en grupos de menor ingreso y escolaridad",
                        "Porque eliminan los factores genéticos de resistencia a la insulina en una generación",
                    ],
                    2,
                    "Las políticas fiscales y el etiquetado claro intervienen río arriba sobre determinantes comerciales y entornos obesogénicos, logrando mayor alcance poblacional y equidad que la consejería individual aislada.",
                ),
                preg(
                    "Un hospital público busca reducir los reingresos a 30 días en pacientes socialmente vulnerables con insuficiencia cardiaca descompensada. ¿Qué estrategia de transición comunitaria cuenta con mayor evidencia de efectividad?",
                    [
                        "Entregar únicamente una hoja mecanografiada de alta con términos técnicos y cita en cuatro meses",
                        "Suspender la educación al paciente porque le corresponde exclusivamente al primer nivel",
                        "Indicarle que acuda a un consultorio adyacente a farmacia si le falta el aire",
                        "Conciliación medicamentosa ajustada al cuadro básico, educación con teach-back, abasto puente de fármacos, enlace con trabajo social/promotores y seguimiento clínico o telefónico en los primeros 7–14 días",
                    ],
                    3,
                    "Las transiciones estructuradas de cuidado (conciliación, teach-back, garantía de abasto inicial y seguimiento temprano en 7–14 días) reducen significativamente reingresos hospitalarios evitables.",
                ),
            ],
            "caso": {
                "titulo": "Pase de visita con mirada social: rompiendo reingresos evitables en Medicina Interna",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a piso una mujer indígena hablante de lengua originaria (español básico) de 61 años procedente de una localidad rural a tres horas de la ciudad, con insuficiencia cardiaca descompensada y edema agudo pulmonar. Es su segundo ingreso en tres meses y la nota de urgencias dice 'paciente no adherente a tratamiento'. ¿Cuál es tu primer paso para abordar el problema real?",
                        "opciones": [
                            {"t": "Reprender a la paciente y su familia por abandonar los medicamentos y repetir la misma receta previa", "ok": False, "ir": "n1", "fb": "Culpabilizar sin investigar barreras perpetúa la inequidad y garantiza un tercer reingreso en pocas semanas."},
                            {"t": "Solicitar intérprete intercultural o familiar de confianza, realizar un interrogatorio empático sin estigma y tamizar determinantes sociales (costo, abasto, transporte, comprensión y red de apoyo)", "ok": True, "ir": "n2", "fb": "Excelente enfoque clínico y ético: superas la barrera lingüística y evalúas las cinco dimensiones de la adherencia antes de juzgar."},
                            {"t": "Aumentar al doble las dosis de diuréticos sin preguntar qué ocurrió en casa", "ok": False, "ir": "n1", "fb": "Escalar dosis sin saber si la paciente realmente tomaba el esquema previo puede provocar deshidratación o lesión renal grave si luego sí lo cumple."},
                        ],
                    },
                    "n2": {
                        "texto": "Con ayuda de la intérprete descubres tres barreras concretas: en su centro de salud rural frecuentemente no hay sacubitrilo/valsartán ni dapagliflozina y le cuesta más de la mitad del ingreso semanal de su familia comprarlos de bolsillo; además no entendió por qué debía tomar cinco pastillas distintas cuando ya no sentía falta de aire. ¿Cómo rediseñas el esquema farmacológico al estabilizarla?",
                        "opciones": [
                            {"t": "Prescribir terapia fundamental de insuficiencia cardiaca altamente efectiva y accesible en el Compendio Nacional (ej. enalapril/losartán, metoprolol succinato/carvedilol, espironolactona y furosemida según volemia) gestionando acceso real si es posible añadir iSGLT2 sin gasto catastrófico", "ok": True, "ir": "n3", "fb": "Medicina basada en evidencia y equidad: aseguras terapia modificadora de mortalidad realmente sostenible sin empobrecer al hogar."},
                            {"t": "Mantener únicamente medicamentos de patente sin verificar abasto porque son los de la guía internacional", "ok": False, "ir": "n2", "fb": "Un fármaco excelente en las guías tiene eficacia de 0 % si el paciente no puede comprarlo ni surtirlo."},
                            {"t": "Dejar solo furosemida por razón necesaria cuando vuelva a sentir disnea", "ok": False, "ir": "n2", "fb": "Subtratamiento inaceptable: omitir antagonistas neurohormonales disponibles y económicos condena a progresión rápida y muerte."},
                        ],
                    },
                    "n3": {
                        "texto": "Para superar la barrera lingüística y la baja alfabetización en salud antes del egreso, ¿qué estrategia educativa garantiza que la paciente y su hija comprendan los horarios y signos de alarma (aumento de peso, edema, disnea)?",
                        "opciones": [
                            {"t": "Entregar un folleto impreso de cuatro páginas en español técnico y pedirles que lo lean en casa", "ok": False, "ir": "n3", "fb": "Ineficaz ante barreras lingüísticas y baja escolaridad."},
                            {"t": "Explicar los fármacos rápidamente durante dos minutos preguntando únicamente '¿entendió todo?'", "ok": False, "ir": "n3", "fb": "Las preguntas cerradas generan asentimiento por cortesía y no detectan errores de dosificación."},
                            {"t": "Utilizar una tabla visual con pictogramas de horarios (amanecer/noche) y aplicar la técnica teach-back junto con su hija y la intérprete hasta confirmar comprensión exacta de dosis y signos de alarma", "ok": True, "ir": "n4", "fb": "Estrategia de altísimo rendimiento comprobado en alfabetización limitada: combina apoyo visual, participación familiar y verificación teach-back."},
                        ],
                    },
                    "n4": {
                        "texto": "¿Qué acción final completa una transición segura de cuidados conectada con la medicina comunitaria?",
                        "opciones": [
                            {"t": "Gestionar abasto puente para 30 días, enviar nota de contrarreferencia clara al médico/enfermería de su centro de salud rural para seguimiento en 7–14 días y activar trabajo social para apoyo comunitario", "ok": True, "ir": "fin", "fb": "Cierre integral del Modelo de Atención Crónica: conectas el hospital con el primer nivel y la comunidad para abatir reingresos evitables."},
                            {"t": "Dar cita abierta en consulta externa del hospital dentro de seis meses sin avisar a su clínica rural", "ok": False, "ir": "n4", "fb": "Seis meses sin enlace en primer nivel tras descompensación reciente deja al paciente en el periodo de máxima vulnerabilidad."},
                            {"t": "Pedirle que acuda a un consultorio de farmacia cada vez que necesite ajustar su diurético", "ok": False, "ir": "n4", "fb": "La atención fragmentada y episódica deteriora la continuidad de la insuficiencia cardiaca y eleva el gasto de bolsillo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con visión integral R3. Superaste etiquetas estigmatizantes, diagnosticaste barreras estructurales y de gasto de bolsillo, aplicaste teach-back intercultural y enlazaste una transición segura con el primer nivel comunitario.",
                    },
                },
            },
            "guias": [
                {"nombre": "OMS — Determinantes Sociales de la Salud y Marco Conceptual de la Comisión sobre DSS", "anio": 2024, "url": "https://www.who.int/health-topics/social-determinants-of-health"},
                {"nombre": "OPS / OMS — Iniciativa HEARTS en las Américas: Paquete Técnico para Enfermedades Cardiovasculares", "anio": 2023, "url": "https://www.paho.org/es/hearts-americas"},
                {"nombre": "INSP México — Encuesta Nacional de Salud y Nutrición (ENSANUT Continua)", "anio": 2023, "url": "https://ensanut.insp.mx/"},
                {"nombre": "OMS — Adherence to Long-Term Therapies: Evidence for Action (Cinco Dimensiones)", "anio": 2003, "url": "https://iris.who.int/handle/10665/42682"},
            ],
        },
        # =====================================================================
        # TEMA 5: Nutrición clínica avanzada
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b6-nutricion-clinica-avanzada",
            "titulo": "Nutrición clínica avanzada",
            "subtitulo": "Evaluación nutricional (GLIM y NRS-2002), soporte enteral y parenteral total, síndrome de realimentación y manejo médico post-cirugía bariátrica",
            "anio": "R3",
            "bloque": 6,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Evaluación NRS-2002/GLIM, soporte enteral y parenteral total, protocolo ASPEN de síndrome de realimentación y cuidado médico post-cirugía bariátrica",
            "minutos": 20,
            "preguntaInicial": "Ingresa un varón de 52 años con cáncer esofágico estenosante, IMC de 15.8 kg/m² y doce días con ingesta mínima de agua; tras iniciar nutrición parenteral total a 1,800 kcal/día presenta al segundo día confusión, debilidad respiratoria, QTc prolongado y fósforo sérico de 1.1 mg/dL: ¿qué ocurrió fisiopatológicamente, cómo se previene con criterios ASPEN y cómo se rescata esta emergencia?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Entre 30 y 50 % de los adultos hospitalizados en Medicina Interna presenta desnutrición o riesgo nutricional significativo al ingreso, un factor independiente de infecciones nosocomiales, úlceras por presión, estancia prolongada y mortalidad. Dominar la nutrición clínica avanzada en el R3 implica diagnosticar con rigor mediante NRS-2002 y criterios GLIM sin caer en el mito de la albúmina, prescribir soporte enteral y parenteral seguro, prevenir el síndrome de realimentación letal y atender a la población creciente de pacientes sometidos a cirugía bariátrica.",
                "secciones": [
                    {
                        "titulo": "Tamizaje de riesgo nutricional (NRS-2002/MUST) y diagnóstico formal mediante criterios GLIM",
                        "rotulos": [
                            "Tamizaje hospitalario con NRS-2002 y mNUTRIC",
                            "Criterios diagnósticos GLIM (fenotipo + etiología)",
                            "Gradación de gravedad y evaluación muscular",
                            "Mito de la albúmina y prealbúmina en inflamación",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-nutricion-avanzada",
                            "Mapa integrador de tamizaje NRS-2002, diagnóstico GLIM, soporte enteral/parenteral, realimentación ASPEN y manejo post-bariátrica.",
                        ),
                        "puntos": [
                            "La evaluación nutricional hospitalaria exige dos pasos obligatorios dentro de las primeras 24 a 48 horas del ingreso: tamizaje de riesgo seguido de diagnóstico formal. En hospitalización general, NRS-2002 evalúa deterioro nutricional (pérdida de peso, IMC e ingesta reducida), severidad de la enfermedad aguda y suma un punto adicional si la edad es >=70 años; un puntaje >=3 indica riesgo nutricional que amerita intervención activa y >=5 alto riesgo. En cuidados intensivos se utiliza mNUTRIC (>=5 alto riesgo) y en consulta ambulatoria MUST.",
                            "Ante un tamizaje positivo, el consenso global GLIM confirma el diagnóstico formal de desnutrición exigiendo al menos UN criterio fenotípico más UN criterio etiológico. Los criterios fenotípicos comprenden pérdida de peso no intencionada (>5 % en 6 meses o >10 % más allá de 6 meses), IMC bajo (<20 kg/m² en <70 años o <22 en >=70 años) y reducción objetiva de masa muscular; los criterios etiológicos incluyen ingesta o asimilación reducida (<=50 % por >1 semana o malabsorción crónica) e inflamación aguda grave o enfermedad crónica inflamatoria.",
                            "GLIM gradúa además la severidad en desnutrición moderada (Estadio 1) y grave (Estadio 2: pérdida ponderal >10 % en 6 meses, IMC <18.5 en <70 años o déficit muscular severo). Cuantificar la masa y función muscular —mediante bioimpedancia eléctrica, ultrasonido del recto femoral, tomografía abdominal a nivel L3, dinamometría de prensión manual o circunferencia de pantorrilla ajustada por IMC— resulta indispensable para identificar obesidad sarcopénica, donde un IMC elevado enmascara agotamiento proteico profundo.",
                            "Tanto la albúmina (vida media ~20 días) como la prealbúmina (~2–3 días) NO deben utilizarse para diagnosticar desnutrición aguda ni evaluar respuesta temprana al soporte nutricional: son reactantes de fase aguda negativos cuyo descenso responde a redistribución extravascular y menor síntesis hepática inducida por IL-6 durante sepsis, trauma, cirugía o cáncer. Reflejan gravedad inflamatoria y pronóstico adverso, por lo que siempre deben interpretarse junto con proteína C reactiva y evaluación clínica GLIM.",
                        ],
                    },
                    {
                        "titulo": "Requerimientos energéticos y proteicos, y nutrición enteral (NE) en el paciente hospitalizado",
                        "rotulos": [
                            "Estimación calórica y metas proteicas por escenario",
                            "Principio fisiológico y ventana de NE temprana",
                            "Selección de accesos enterales y posicionamiento",
                            "Contraindicaciones reales y mitos del residuo gástrico",
                        ],
                        "puntos": [
                            "La calorimetría indirecta es el estándar de oro para estimar gasto energético en críticos o pesos extremos; en su ausencia se calculan 25–30 kcal/kg/día en hospitalizados estables y 20–25 kcal/kg/día en fase aguda crítica evitando sobrealimentación (peso ajustado en obesidad IMC >=30 con enfoque hipocalórico-hiperproteico). Las metas proteicas son 1.2–1.5 g/kg/día en medicina interna y 1.5–2.0 g/kg/día en trauma, quemados o terapia de reemplazo renal continua; nunca se restringe proteína en encefalopatía hepática ni en LRA dializada.",
                            "Bajo el principio fisiológico 'si el intestino funciona, úsalo', la nutrición enteral (NE) siempre supera a la parenteral: mantiene el trofismo de vellosidades, preserva la inmunidad mucosa GALT, reduce translocación bacteriana, disminuye infecciones nosocomiales y abate costos. En pacientes críticos hemodinámicamente estables que no cubrirán vía oral, iniciar NE temprana dentro de las primeras 24 a 48 horas mejora desenlaces clínicos.",
                            "La selección del acceso enteral depende de la duración esperada y el riesgo de aspiración: emplea sonda nasogástrica (SNG) o sonda nasoyeyunal (SNY en gastroparesia grave, pancreatitis con intolerancia gástrica o aspiración recurrente) para soporte <4 semanas, y gastrostomía/yeyunostomía endoscópica (PEG/PEJ) cuando se anticipa soporte >=4 semanas. Mantener la cabecera elevada a 30–45° es medida obligatoria contra neumonía aspirativa.",
                            "Las contraindicaciones verdaderas de NE incluyen choque no reanimado con vasopresores en ascenso e hipoperfusión intestinal, isquemia mesentérica activa, obstrucción mecánica completa, perforación, hemorragia digestiva activa no controlada y fístulas de alto gasto sin acceso distal. En contraste, la ausencia aislada de ruidos intestinales NO contraindica iniciar NE trófica y las guías ASPEN/ESPEN recomiendan abandonar la medición rutinaria del volumen residual gástrico en pacientes asintomáticos.",
                        ],
                    },
                    {
                        "titulo": "Nutrición parenteral total (NPT): indicaciones, formulación, accesos y complicaciones",
                        "rotulos": [
                            "Indicaciones absolutas y momento de inicio",
                            "Acceso venoso central vs parenteral periférica",
                            "Formulación balanceada y emulsiones lipídicas",
                            "Prevención de CLABSI, hiperglucemia e IFALD",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Lámina clínica de soporte nutricional enteral y parenteral, prevención del síndrome de realimentación y manejo post-cirugía bariátrica.",
                        ),
                        "puntos": [
                            "La NPT se indica ante tracto GI no funcional (obstrucción, íleo prolongado, isquemia, intestino corto, fístula de alto gasto) o aporte enteral <50–60 % de metas. En alto riesgo nutricional (NRS-2002 >=5) con vía enteral inviable se inicia precozmente (24–72 h); en pacientes bien nutridos puede diferirse 5–7 días.",
                            "Las mezclas completas de NPT superan 1,200 mOsm/L y exigen catéter venoso central (punta en unión cavoatrial) con lumen exclusivo. La parenteral periférica (NPP) solo admite osmolaridad <850–900 mOsm/L, es hipocalórica y sirve únicamente como puente breve (<10–14 días).",
                            "Balancea dextrosa sin rebasar la tasa máxima de oxidación (4–5 mg/kg/min, evitando hiperglucemia, lipogénesis e hipercapnia), aminoácidos (1.2–1.5 g/kg/d), emulsiones lipídicas mixtas (oliva/pescado/TCM, vigilar TG <400 mg/dL), electrolitos, oligoelementos (Zn, Cu, Se, Mn) y multivitamínicos diarios.",
                            "Vigila sistemáticamente complicaciones mayores: bacteriemia de catéter (CLABSI: asepsia estricta, clorhexidina 2 %, lumen exclusivo), hiperglucemia (meta 140–180 mg/dL con insulina), hepatopatía asociada a falla intestinal (IFALD: evitar sobrealimentación, ciclar NPT, reducir omega-6 y dar aporte enteral mínimo) y sobrecarga hídrica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años de 70 kg recibe NPT continua con 450 g de dextrosa en 24 horas y presenta glucemias persistentes de 280 mg/dL, elevación de AST/ALT y dificultad para destete ventilatorio por hipercapnia. Calcula su tasa de infusión de glucosa (mg/kg/min) y explica el ajuste correcto.",
                            "respuesta": "450,000 mg / (70 kg × 1,440 min) = 4.46 mg/kg/min (bordeando/excediendo el límite en paciente crítico, aportando 1,530 kcal solo de dextrosa). Debe reducirse la carga de dextrosa a <=2.5–3.5 mg/kg/min ajustando calorías totales a 20–25 kcal/kg/d, optimizar control glucémico con insulina (meta 140–180 mg/dL) y vigilar CO2 y PFH.",
                        },
                    },
                    {
                        "titulo": "Síndrome de realimentación: fisiopatología, criterios ASPEN y protocolo de prevención",
                        "rotulos": [
                            "Cambio catabólico a anabólico mediado por insulina",
                            "Manifestaciones letales de hipofosfatemia severa",
                            "Estratificación de riesgo y diagnóstico ASPEN 2020",
                            "Protocolo estricto: tiamina, electrolitos y avance lento",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b6-svg-nutricion-avanzada",
                            "Fisiopatología y protocolo ASPEN 2020 de prevención, monitoreo y manejo del síndrome de realimentación.",
                        ),
                        "puntos": [
                            "Tras ayuno prolongado o desnutrición severa el organismo depende de oxidación grasa y cuerpos cetónicos con reservas intracelulares agotadas de fósforo, potasio, magnesio y tiamina (aunque el suero parezca normal). Al reintroducir carbohidratos por cualquier vía, el pico insulínico desplaza masivamente glucosa, P, K y Mg hacia el espacio intracelular, agota la tiamina residual y promueve retención renal de sodio y agua.",
                            "La hipofosfatemia aguda severa agota el ATP y el 2,3-difosfoglicerato en las primeras 72 a 120 horas, desencadenando falla cardiaca congestiva, edema pulmonar, arritmias ventriculares letales (potenciadas por hipokalemia e hipomagnesemia), insuficiencia respiratoria por debilidad diafragmática, rabdomiólisis, anemia hemolítica, convulsiones y encefalopatía aguda de Wernicke.",
                            "El consenso ASPEN 2020 identifica alto riesgo con al menos un criterio mayor: IMC <16 kg/m², pérdida ponderal >7.5 % en 3 meses o >10 % en 6 meses, ayuno o ingesta insignificante por >7 días, o niveles basales moderada/gravemente bajos de P, K o Mg (frecuente en cáncer avanzado, anorexia, alcoholismo y post-bariátrica complicada). El diagnóstico gradúa la caída de P, K o Mg en los primeros 5 días en leve (10–20 %), moderada (20–30 %) y grave (>30 % o disfunción orgánica).",
                            "El protocolo preventivo ASPEN exige cuatro pasos innegociables: administrar tiamina 100 a 300 mg IV ANTES de iniciar cualquier aporte energético (continuando 3–5 días), reponer fósforo, potasio y magnesio antes y durante el inicio, comenzar bajo y lento a 10–20 kcal/kg/día (o 5–10 kcal/kg/día en riesgo extremo) avanzando 33 % de la meta cada 1–2 días solo si los electrolitos se estabilizan, y monitorear P, K y Mg cada 12 horas durante los primeros tres días evitando sobrecarga de sodio y volumen.",
                        ],
                    },
                    {
                        "titulo": "Manejo médico post-cirugía bariátrica: anatomía, deficiencias y suplementación de por vida",
                        "rotulos": [
                            "Manga gástrica vs bypass gástrico en Y de Roux",
                            "Déficits de hierro, vitamina B12, calcio y vitamina D",
                            "Urgencia por tiamina y equilibrio cobre-zinc",
                            "Vigilancia bioquímica seriada y gastroprotección",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Vigilancia de micronutrientes, suplementación vitalicia y complicaciones metabólicas en el paciente post-cirugía bariátrica.",
                        ),
                        "puntos": [
                            "La gastrectomía vertical en manga (SG, restrictiva con descenso de grelina) y el bypass gástrico en Y de Roux (RYGB, reservorio pequeño con exclusión del duodeno y yeyuno proximal) son los procedimientos más prevalentes, junto con derivaciones más malabsortivas (BPD/DS). La exclusión duodenal e hipoclorhidria del RYGB producen malabsorción crónica de micronutrientes que obliga a vigilancia internista de por vida.",
                            "Debe realizarse seguimiento bioquímico a los 3, 6 y 12 meses el primer año y anualmente después: hierro (separado del calcio; hierro intravenoso si anemia ferropénica refractaria), vitamina B12 (350–1,000 mcg/d VO/SL o 1,000 mcg IM mensual), folato, vitamina D (meta 25-OH-D >30 ng/mL, usualmente 3,000 UI/d) y obligatoriamente CITRATO de calcio (1,200–1,500 mg/día dividido en dosis <=500 mg), pues su absorción es independiente del ácido gástrico y previene hiperparatiroidismo secundario y fracturas.",
                            "Dos urgencias neurológicas micronutricionales exigen sospecha activa: el vómito reiterado post-bariátrica agota la tiamina en apenas dos a tres semanas precipitando encefalopatía de Wernicke (administrar tiamina parenteral antes de cualquier dextrosa); por otra parte, el exceso de suplementación con zinc induce metalotioneína intestinal que bloquea la absorción de cobre, causando anemia refractaria al hierro, neutropenia y mieloneuropatía atáxica (mantener 1 mg de cobre por cada 8–15 mg de zinc). Vigila además vitaminas liposolubles A, E y K en RYGB y BPD.",
                            "Prescribe suplementación multivitamínica completa diaria de por vida (evitando gomitas masticables carentes de hierro y oligoelementos), ingesta proteica mínima de 60 a 80 g/día (1.1–1.5 g/kg de peso ideal) para preservar masa magra, y evita estrictamente AINEs crónicos y tabaquismo tras bypass gástrico por elevadísimo riesgo de úlcera marginal anastomótica sangrante o perforada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 39 años con antecedente de bypass gástrico en Y de Roux hace 2 años acude por parestesias ascendentes, ataxia de la marcha, anemia normocítica (Hb 9.2 g/dL) y neutropenia persistentes pese a ferritina normal y vitamina B12 normal; toma suplementos de zinc en dosis altas sin supervisión. ¿Qué deficiencia micronutricional oculta explicaría todo el cuadro?",
                            "respuesta": "Deficiencia severa de cobre (inducida por malabsorción duodenal post-RYGB agravada por exceso de zinc, que sobreexpresa metalotioneína intestinal y atrapa el cobre). Causa mieloneuropatía atáxica parecida al déficit de B12 junto con anemia refractaria y neutropenia; se confirma con cobre y ceruloplasmina séricos bajos y se trata reponiendo cobre IV u oral y ajustando zinc.",
                        },
                    },
                    {
                        "titulo": "Complicaciones tardías post-bariátrica: síndrome de dumping, hipoglucemia y ajustes farmacológicos",
                        "rotulos": [
                            "Dumping temprano vs hipoglucemia hiperinsulinémica",
                            "Manejo dietético y farmacológico del dumping",
                            "Colelitiasis y nefrolitiasis por hiperoxaluria entérica",
                            "Farmacocinética alterada y salud reproductiva",
                        ],
                        "puntos": [
                            "El dumping temprano (15–30 min postprandial) deriva del vaciamiento hiperosmolar rápido al yeyuno y liberación de VIP/serotonina: causa cólico, diarrea, rubor, taquicardia y mareo. La hipoglucemia hiperinsulinémica tardía (1–3 h postprandial, >1 año post-RYGB) responde a pico exagerado de GLP-1 e insulina con neuroglucopenia; si ocurre en ayuno descarta insulinoma.",
                            "La primera línea en ambos cuadros es terapia dietética estricta: 5–6 comidas pequeñas, cero azúcares simples, alta proteína/fibra y carbohidratos complejos, separando líquidos 30 min de sólidos. En hipoglucemia refractaria se escalan acarbosa (frena pico glucémico/GLP-1), bloqueadores de calcio, diazóxido o análogos de somatostatina (octreótido).",
                            "La pérdida ponderal rápida favorece colelitiasis (indicar ursodiol profiláctico 600 mg/d los primeros 6 meses si vesícula intacta). En RYGB la malabsorción grasa causa nefrolitiasis por hiperoxaluria entérica: prevenir con hidratación, restricción de oxalato y citrato de calcio JUNTO con las comidas.",
                            "Tras RYGB evita tabletas de liberación prolongada (XR/ER) prefiriendo liberación inmediata o líquidas, reduce precozmente insulina/sulfonilureas y antihipertensivos, y vigila levotiroxina/warfarina/litio. Prefiere anticoncepción no oral (DIU/implante) y pospón embarazo 12–18 meses hasta estabilización ponderal y nutricional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía operativa de nutrición clínica avanzada y seguimiento post-bariátrica",
                    "columnas": ["Escenario clínico", "Criterio / Meta clave", "Intervención de primera línea", "Trampa clínica a evitar"],
                    "filas": [
                        ["Diagnóstico de desnutrición", "NRS-2002 >=3 -> GLIM (>=1 fenotípico + >=1 etiológico)", "Soporte nutricional individualizado + evaluación muscular", "Diagnosticar desnutrición basándose solo en albúmina baja"],
                        ["Soporte enteral vs NPT", "25–30 kcal/kg (20–25 UCI); proteína 1.2–1.5 g/kg", "NE temprana (<48 h); NPT por CVC si >850 mOsm/L", "Suspender NE por ruidos ausentes o residuo gástrico rutinario"],
                        ["Riesgo de realimentación", "ASPEN alto riesgo (IMC <16, ayuno >7 d, pérdida >10 %)", "Tiamina 100–300 mg IV pre-calorías + iniciar 5–20 kcal/kg/d", "Iniciar meta calórica plena el día 1 o no medir P/K/Mg c/12 h"],
                        ["Post-bariátrica (RYGB)", "Labs 3, 6, 12 m y anual; proteína 60–80 g/d", "Citrato de calcio + Vit D + B12 + Fe (IV si refractario) + Cu/Zn", "Dar carbonato de calcio, AINEs crónicos o ignorar vómito (Wernicke)"],
                        ["Hipoglucemia post-RYGB", "1–3 h postprandial (hiperrespuesta GLP-1/insulina)", "Dieta baja en azúcares + líquidos separados -> acarbosa/octreótido", "Tratar crisis repetidas solo con jugos azucarados (rebote)"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar aporte calórico pleno (>25 kcal/kg/d) o soluciones glucosadas sin tiamina IV previa en un paciente con desnutrición grave o ayuno >7 días, precipitando síndrome de realimentación mortal.",
                    "Infundir nutrición parenteral hiperosmolar (>900 mOsm/L) por un acceso venoso periférico o compartir el lumen de NPT con antibióticos y transfusiones.",
                    "Administrar soluciones glucosadas sin tiamina parenteral en un paciente post-cirugía bariátrica que consulta a urgencias por vómito persistente, desencadenando encefalopatía de Wernicke aguda.",
                    "Prescribir AINEs crónicos en pacientes con bypass gástrico en Y de Roux, provocando úlceras marginales anastomóticas sangrantes o perforadas.",
                ],
                "perlas": [
                    "Albúmina y prealbúmina son marcadores negativos de inflamación sistémica (IL-6), no pruebas diagnósticas de estado nutricional agudo; usa NRS-2002 y criterios GLIM.",
                    "En insuficiencia renal aguda en terapia de reemplazo o en encefalopatía hepática NO se restringe proteína: aporta 1.2–1.5 g/kg/día (hasta 1.5–2.0 g/kg en CRRT).",
                    "La hipofosfatemia profunda en los primeros 3–5 días de soporte nutricional es la firma bioquímica del síndrome de realimentación y amenaza la función respiratoria y cardiaca.",
                    "Tras bypass gástrico elige siempre CITRATO de calcio (absorción independiente de ácido gástrico) y evita carbonato de calcio y gomitas multivitamínicas incompletas.",
                    "Ante anemia refractaria con neutropenia y ataxia en un paciente post-RYGB con vitamina B12 normal, mide cobre y ceruloplasmina séricos (especialmente si toma exceso de zinc).",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 6 con nutrición clínica avanzada, un dominio de altísimo impacto pronóstico donde el internista R3 evalúa desnutrición con precisión, domina soporte enteral y parenteral, previene el síndrome de realimentación y protege a pacientes post-cirugía bariátrica.",
                "puentes": [
                    "Comencemos por el tamizaje NRS-2002, el diagnóstico fenotípico-etiológico GLIM y por qué debemos desterrar el mito de la albúmina como marcador nutricional.",
                    "Revisemos el cálculo de calorías y proteínas y las reglas contemporáneas de nutrición enteral temprana frente a contraindicaciones verdaderas y mitos del residuo gástrico.",
                    "A continuación dominaremos la nutrición parenteral total: cuándo indicarla, qué acceso venoso exige su osmolaridad y cómo prevenir hiperglucemia, CLABSI e IFALD.",
                    "Analicemos la fisiopatología del síndrome de realimentación y el protocolo ASPEN paso a paso para iniciar bajo y lento con tiamina y monitoreo estrecho de fósforo.",
                    "Pasemos al seguimiento médico post-cirugía bariátrica: diferencias entre manga y bypass, suplementación vitalicia con citrato de calcio y alertas por tiamina y cobre.",
                    "Finalizaremos diferenciando el dumping temprano de la hipoglucemia hiperinsulinémica tardía, previniendo litiasis y ajustando fármacos tras cirugía bariátrica.",
                ],
                "cierre": "La nutrición clínica bien prescrita actúa como un fármaco de alto impacto: evalúa con GLIM, privilegia siempre un intestino funcional, realimenta despacio vigilando fósforo y tiamina, y acompaña de por vida las necesidades metabólicas del paciente post-bariátrica.",
            },
            "tarjetas": [
                card("¿Qué combinación de criterios exige el consenso global GLIM para establecer el diagnóstico formal de desnutrición?", "Al menos 1 criterio fenotípico (pérdida de peso, IMC bajo o reducción de masa muscular) más al menos 1 criterio etiológico (ingesta/asimilación reducida o inflamación)."),
                card("¿Por qué la albúmina y prealbúmina séricas NO deben utilizarse para diagnosticar desnutrición aguda ni medir respuesta temprana al soporte nutricional?", "Porque son reactantes de fase aguda negativos que disminuyen por inflamación y fuga capilar mediada por IL-6, reflejando severidad inflamatoria y no reservas nutricionales."),
                card("¿Cuáles son las metas calóricas y proteicas estándar en un paciente médico hospitalizado estable y en terapia de reemplazo renal continua (CRRT)?", "Estable: 25–30 kcal/kg/d y 1.2–1.5 g/kg/d de proteína (UCI aguda 20–25 kcal/kg/d); en CRRT aumentar proteína a 1.5–2.0 g/kg/d sin restricción proteica."),
                card("¿Qué establecen las guías actuales respecto a la ausencia de ruidos intestinales y la medición rutinaria del volumen residual gástrico en nutrición enteral?", "La ausencia aislada de ruidos no contraindica iniciar NE trófica y no se recomienda medir rutinariamente volumen residual gástrico en asintomáticos por provocar pausas innecesarias."),
                card("¿A partir de qué osmolaridad de la mezcla de nutrición parenteral es obligatorio utilizar un catéter venoso central (punta en unión cavoatrial)?", "Cuando la osmolaridad supera 850–900 mOsm/L (toda NPT completa supera 1,200 mOsm/L); la parenteral periférica solo admite <850–900 mOsm/L y <10–14 días."),
                card("¿Cuál es la tasa máxima de oxidación de dextrosa en nutrición parenteral y qué complicaciones ocurren al excederla?", "4 a 5 mg/kg/minuto; excederla induce hiperglucemia, esteatosis hepática (IFALD), lipogénesis y aumento de producción de CO2 que dificulta el destete ventilatorio."),
                card("¿Cuál es el mecanismo fisiopatológico central del síndrome de realimentación y su tríada electrolítica característica?", "El pico abrupto de insulina al aportar carbohidratos desplaza masivamente fósforo (hallazgo pivote), potasio y magnesio al interior celular, agotando ATP y tiamina y reteniendo sodio/agua."),
                card("Según el consenso ASPEN 2020, ¿cómo debe iniciarse el soporte nutricional en un paciente con alto riesgo de síndrome de realimentación?", "Administrar tiamina 100–300 mg IV ANTES de calorías, reponer P/K/Mg, iniciar bajo y lento a 10–20 kcal/kg/d (5–10 si riesgo extremo), avanzar 33 % c/1–2 d y vigilar electrolitos c/12 h por 3 días."),
                card("¿Qué sal de calcio está indicada específicamente tras un bypass gástrico en Y de Roux y por qué?", "Citrato de calcio (1,200–1,500 mg/día dividido en dosis <=500 mg) porque se absorbe sin requerir ácido gástrico, a diferencia del carbonato de calcio, y además quela oxalato intestinal."),
                card("¿Qué emergencia neurológica nutricional debe prevenirse de inmediato en todo paciente post-cirugía bariátrica que acude por vómito persistente?", "Encefalopatía de Wernicke por depleción aguda de tiamina (vitamina B1); administrar tiamina parenteral antes de cualquier solución glucosada."),
                card("¿Qué tríada hematológica y neurológica debe hacer sospechar deficiencia de cobre tras bypass gástrico (especialmente ante exceso de zinc)?", "Anemia refractaria al hierro, neutropenia y mieloneuropatía atáxica parecida al déficit de vitamina B12 (con niveles de B12 normales)."),
                card("¿Cómo se distingue temporal y fisiopatológicamente el dumping temprano de la hipoglucemia hiperinsulinémica post-bariátrica (dumping tardío)?", "Dumping temprano: 15–30 min postprandial por desplazamiento osmótico/VIP (síntomas GI y vasomotores); hipoglucemia tardía: 1–3 h postprandial por pico exagerado de GLP-1 e insulina."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 52 años con cáncer esofágico estenosante, IMC 15.6 kg/m², pérdida de 14 % del peso en 3 meses y ayuno casi completo de 10 días recibe NPT a 2,100 kcal/día desde ayer. Hoy presenta debilidad respiratoria progresiva, arritmias ventriculares frecuentes, confusión y fósforo sérico de 0.9 mg/dL (basal 2.9 mg/dL). ¿Cuál es el diagnóstico y el error que lo desencadenó?",
                    [
                        "Síndrome de realimentación grave por iniciar aporte calórico pleno sin protocolo ASPEN (faltó tiamina IV previa, inicio lento 5–10 kcal/kg/d y reposición proactiva de fósforo, potasio y magnesio)",
                        "Sepsis abdominal asociada a catéter que explica por sí sola la caída aislada del fósforo",
                        "Hiperparatiroidismo primario descompensado por exceso de lípidos omega-3",
                        "Deficiencia aislada de vitamina K por ayuno prolongado",
                    ],
                    0,
                    "Cumplía múltiples criterios ASPEN de alto riesgo; iniciar calorías plenas disparó un pico insulínico con desplome letal de fósforo (<1 mg/dL), agotamiento de ATP y riesgo inminente de paro cardiorrespiratorio.",
                ),
                preg(
                    "Una mujer de 67 años ingresa por sepsis urinaria con PCR de 210 mg/L, IMC de 26 kg/m², sin pérdida de peso previa y con albúmina sérica de 2.3 g/dL al tercer día de estancia. Un residente diagnostica 'desnutrición proteico-calórica grave' basándose únicamente en la albúmina. ¿Cuál es la evaluación correcta?",
                    [
                        "Confirmar desnutrición grave inmediata e iniciar nutrición parenteral total central",
                        "Reconocer que la albúmina baja es un reactante de fase aguda negativo por sepsis/inflamación y realizar tamizaje NRS-2002 más criterios GLIM (fenotipo + etiología) antes de diagnosticar desnutrición",
                        "Solicitar prealbúmina sérica porque no se altera con la inflamación sistémica",
                        "Infundir albúmina humana al 20 % diariamente para corregir el estado nutricional",
                    ],
                    1,
                    "Tanto albúmina como prealbúmina descienden por inflamación aguda (IL-6/fuga capilar) y NO diagnostican desnutrición por sí solas; el diagnóstico exige criterios fenotípicos y etiológicos GLIM.",
                ),
                preg(
                    "Un paciente de 60 años en UCI por choque séptico ya estabilizado con dosis baja y descendente de norepinefrina lleva 30 horas intubado; abdomen blando sin distensión, pero con ruidos intestinales disminuidos. ¿Cuál es la conducta nutricional respaldada por ASPEN/ESPEN?",
                    [
                        "Mantener ayuno estricto hasta que aparezcan ruidos intestinales francos y evacuación",
                        "Iniciar nutrición parenteral total por vía periférica de inmediato",
                        "Iniciar nutrición enteral temprana trófica/progresiva por sonda enteral dentro de las primeras 24–48 h vigilando tolerancia clínica sin suspender por ruidos disminuidos ni residuo gástrico rutinario",
                        "Restringir proteínas a 0.6 g/kg/día por riesgo de lesión renal",
                    ],
                    2,
                    "Con hemodinamia estabilizada/descendente y abdomen viable, la NE temprana (<48 h) protege la barrera mucosa y mejora desenlaces; la ausencia de ruidos intestinales no contraindica iniciarla.",
                ),
                preg(
                    "Una paciente de 44 años con antecedente de bypass gástrico en Y de Roux hace 14 meses consulta a urgencias por tres semanas de vómito incoercible tras ingerir sólidos; luce desorientada, con marcha atáxica y nistagmo horizontal. ¿Qué intervención inmediata debe ejecutarse antes de infundir soluciones glucosadas?",
                    [
                        "Administrar únicamente ondansetrón y solución mixta glucosada al 5 %",
                        "Solicitar niveles séricos de vitamina B1 y esperar el resultado cinco días antes de suplementar",
                        "Indicar calcio oral y citarla a consulta externa de cirugía bariátrica",
                        "Administrar inmediatamente tiamina 500 mg IV (tratamiento de encefalopatía de Wernicke post-bariátrica), reponer magnesio y electrolitos, y estudiar causa anatómica del vómito",
                    ],
                    3,
                    "El vómito persistente post-bariátrica agota las reservas de tiamina en pocas semanas; el cuadro integra encefalopatía de Wernicke y exige tiamina IV en dosis altas inmediata antes de dextrosa.",
                ),
                preg(
                    "Una mujer de 37 años sometida a bypass gástrico en Y de Roux hace dos años refiere episodios recurrentes de sudoración fría, temblor, confusión y glucemia capilar documentada de 44 mg/dL exactamente dos horas después de desayunar pan dulce y jugo de naranja; sus glucemias en ayuno siempre son de 88–94 mg/dL. ¿Cuál es el diagnóstico y el manejo inicial de primera línea?",
                    [
                        "Hipoglucemia hiperinsulinémica post-bariátrica (dumping tardío mediado por exceso de GLP-1/insulina): terapia dietética con comidas pequeñas frecuentes, eliminación de azúcares simples, alta proteína/fibra y separar líquidos 30 min; acarbosa si refractaria",
                        "Síndrome de dumping temprano: administrar líquidos azucarados abundantes durante cada comida",
                        "Insulinoma pancreático clásico confirmado por las glucemias en ayuno de 90 mg/dL",
                        "Insuficiencia suprarrenal primaria: iniciar hidrocortisona oral",
                    ],
                    0,
                    "Hipoglucemia sintomática 1–3 h postprandial tras carbohidratos simples con ayuno normal es clásica de hipoglucemia hiperinsulinémica post-RYGB; la base terapéutica es modificación dietética estricta y acarbosa si persiste.",
                ),
                preg(
                    "Una mujer de 46 años con bypass gástrico en Y de Roux hace 3 años presenta nefrolitiasis recurrente por oxalato de calcio y densidad mineral ósea en rango de osteopenia con PTH discretamente elevada. ¿Qué suplemento de calcio y momento de administración optimizan simultáneamente ambos problemas?",
                    [
                        "Carbonato de calcio 1,500 mg en una sola toma en ayuno",
                        "Citrato de calcio 1,200–1,500 mg/día dividido en dosis de <=500 mg administrado junto con las comidas (junto con vitamina D, hidratación y restricción de oxalato)",
                        "Suspender todo suplemento de calcio por riesgo de empeorar las piedras renales",
                        "Sustituir calcio por dosis altas de vitamina C para acidificar la orina",
                    ],
                    1,
                    "Tras RYGB el citrato de calcio se absorbe independientemente del pH gástrico y, al tomarse con las comidas, fija el oxalato dietético en la luz intestinal reduciendo la hiperoxaluria entérica; dosis altas de vitamina C empeoran la oxaluria.",
                ),
                preg(
                    "Un paciente de 59 años con síndrome de intestino corto por resección mesentérica masiva requiere soporte parenteral domiciliario crónico (osmolaridad calculada 1,650 mOsm/L). ¿Qué medidas de acceso y formulación previenen complicaciones mayores de la NPT a largo plazo?",
                    [
                        "Infundir por vía periférica rotando venoclisis cada 72 horas con aceite de soya puro a 40 kcal/kg/d",
                        "Compartir el lumen del catéter central con transfusiones y suspender oligoelementos para evitar toxicidad",
                        "Utilizar acceso venoso central dedicado con punta en unión cavoatrial, evitar sobrealimentación, emplear emulsiones lipídicas mixtas (oliva/pescado/TCM), ciclar infusión cuando sea estable y mantener aporte mínimo enteral si es posible",
                        "Mantener glucemia estricta entre 70 y 90 mg/dL mediante infusión agresiva de insulina",
                    ],
                    2,
                    "Osmolaridad >900 mOsm/L obliga a CVC dedicado; prevenir IFALD y CLABSI requiere evitar sobrealimentación, usar lípidos modernos balanceados, ciclar la NPT y mantener meta glucémica segura (140–180 mg/dL).",
                ),
                preg(
                    "Una mujer de 32 años con antecedente de bypass gástrico en Y de Roux hace 6 meses acude a consulta por lumbalgia mecánica y pregunta si puede tomar ibuprofeno diario y anticonceptivos orales combinados. ¿Cuál es la orientación médica correcta?",
                    [
                        "Autorizar ibuprofeno diario y píldoras anticonceptivas orales sin restricciones",
                        "Indicar ketorolaco oral de liberación prolongada y permitir embarazo inmediato",
                        "Autorizar AINEs únicamente si los toma con estómago vacío y usar gomitas multivitamínicas",
                        "Desaconsejar AINEs crónicos por alto riesgo de úlcera marginal anastomótica, preferir anticoncepción no oral (DIU/implante) por absorción alterada en RYGB y posponer embarazo 12–18 meses hasta estabilización ponderal y nutricional",
                    ],
                    3,
                    "En RYGB los AINEs causan úlceras marginales graves, los anticonceptivos orales tienen menor confiabilidad por malabsorción y se recomienda esperar 12–18 meses antes de embarazarse.",
                ),
            ],
            "caso": {
                "titulo": "Piso de Medicina Interna: prevención de realimentación y manejo complejo post-bariátrica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a piso una mujer de 43 años con antecedente de bypass gástrico en Y de Roux hace 4 años, referida por cuadro de 18 días de intolerancia a la vía oral, vómitos frecuentes y pérdida de 8 kg (IMC actual 16.2 kg/m²) secundarios a estenosis anastomótica severa. En urgencias tiene potasio de 3.1 mEq/L, magnesio 1.4 mg/dL, fósforo 2.1 mg/dL y discreto nistagmo horizontal al mirar a los lados. ¿Cuál es tu acción inmediata ANTES de administrar cualquier solución glucosada o nutrición?",
                        "opciones": [
                            {"t": "Iniciar inmediatamente NPT a 1,800 kcal/día por vía periférica para recuperar el peso perdido rápidamente", "ok": False, "ir": "n1", "fb": "Triple error grave: NPT completa exige CVC, iniciar calorías plenas dispara realimentación letal y omitir tiamina IV agrava el Wernicke incipiente."},
                            {"t": "Administrar inmediatamente tiamina 500 mg IV (sospecha de Wernicke por vómito + nistagmo), corregir potasio, magnesio y fósforo IV, y estratificarla como ALTO riesgo de síndrome de realimentación (ASPEN)", "ok": True, "ir": "n2", "fb": "Conducta ejemplar: proteges el SNC contra encefalopatía de Wernicke antes de aportar glucosa/calorías y preparas la corrección electrolítica previa a realimentar."},
                            {"t": "Dar únicamente solución glucosada al 5 % a carga rápida y esperar a que endoscopia resuelva la estenosis mañana", "ok": False, "ir": "n1", "fb": "Administrar dextrosa sin tiamina IV previa en una paciente post-RYGB con vómito y nistagmo puede precipitar daño neurológico irreversible de Wernicke-Korsakoff."},
                        ],
                    },
                    "n2": {
                        "texto": "Mientras se programa la dilatación endoscópica y con los electrolitos en reposición activa y tiamina IV administrada, la paciente requiere soporte parenteral transitorio por catéter venoso central (peso actual 44 kg). Según el consenso ASPEN 2020 para alto riesgo de realimentación, ¿cómo prescribes el inicio de la NPT?",
                        "opciones": [
                            {"t": "Iniciar bajo y lento a ~10 kcal/kg/día (~440 kcal/día) con baja carga de dextrosa, vigilancia de fósforo, potasio y magnesio cada 12 horas por 3 días, restricción prudente de sodio/agua y avance de ~33 % cada 1–2 días solo si electrolitos permanecen estables", "ok": True, "ir": "n3", "fb": "Prescripción ASPEN exacta: minimizas el pico insulínico inicial y monitorizas electrolitos cada 12 horas durante la ventana crítica de 72 horas."},
                            {"t": "Iniciar directamente a 30 kcal/kg/día (1,320 kcal/día) y repetir electrolitos hasta el quinto día", "ok": False, "ir": "n2", "fb": "Peligroso: iniciar calorías plenas sin monitoreo cada 12 horas en riesgo alto ASPEN precipita hipofosfatemia profunda, arritmias e insuficiencia respiratoria."},
                            {"t": "Aportar únicamente dextrosa pura sin aminoácidos ni electrolitos durante 5 días", "ok": False, "ir": "n2", "fb": "La dextrosa aislada dispara insulina al máximo agravando la caída intracelular de fósforo y potasio sin proveer sustrato proteico."},
                        ],
                    },
                    "n3": {
                        "texto": "Cinco días después se realiza dilatación endoscópica exitosa de la estenosis (descartando malignidad) y la paciente tolera nuevamente vía oral progresiva. Sus laboratorios de control nutricional muestran ferritina 9 ng/mL (Hb 9.6 g/dL, VCM 74 fL), 25-OH-vitamina D de 14 ng/mL, PTH de 98 pg/mL y antecedente reciente de cálculos renales de oxalato de calcio. ¿Qué esquema de suplementación post-RYGB es el más adecuado al egreso?",
                        "opciones": [
                            {"t": "Carbonato de calcio en ayuno, gomitas multivitamínicas y ácido ascórbico 2 g/día", "ok": False, "ir": "n3", "fb": "Triple error post-RYGB: carbonato se absorbe mal en hipoclorhidria, las gomitas carecen de hierro/minerales clave y dosis altas de vitamina C empeoran la nefrolitiasis por oxalato."},
                            {"t": "Suspender calcio por los cálculos renales y administrar solo multivitamínico ocasional", "ok": False, "ir": "n3", "fb": "Suspender calcio agrava el hiperparatiroidismo secundario, la pérdida ósea Y empeora la hiperoxaluria entérica al quedar más oxalato libre en colon."},
                            {"t": "Hierro intravenoso (por ferropenia significativa y malabsorción post-RYGB), citrato de calcio 1,200–1,500 mg/día dividido con comidas, vitamina D3 3,000 UI/día, vitamina B12, tiamina oral y multivitamínico completo con cobre/zinc", "ok": True, "ir": "n4", "fb": "Esquema post-RYGB impecable: corriges eficazmente la anemia ferropénica, usas citrato de calcio con comidas para proteger hueso y quelar oxalato, y cubres todos los micronutrientes críticos."},
                        ],
                    },
                    "n4": {
                        "texto": "Antes de firmar el alta, la paciente comenta que suele tomar naproxeno para migrañas y que meses atrás tenía mareos y temblor dos horas después de comer pastelillos. ¿Qué dos recomendaciones finales de seguridad cierran su consulta?",
                        "opciones": [
                            {"t": "Prohibir AINEs (riesgo de úlcera marginal anastomótica que además favorece re-estenosis) y educar sobre manejo dietético de hipoglucemia hiperinsulinémica tardía (eliminar azúcares simples, priorizar proteína/fibra y separar líquidos 30 min de sólidos)", "ok": True, "ir": "fin", "fb": "Cierre perfecto de Medicina Interna R3: atacas la causa probable de su estenosis/úlcera marginal (AINEs) y previenes episodios peligrosos de hipoglucemia post-bariátrica."},
                            {"t": "Permitir naproxeno con las comidas y recomendarle tomar un vaso de jugo dulce cada vez que sienta mareo", "ok": False, "ir": "n4", "fb": "Los AINEs causan úlcera marginal incluso con alimentos, y el jugo dulce desencadena un nuevo pico de GLP-1 e insulina empeorando la hipoglucemia de rebote."},
                            {"t": "Indicar cirugía de reversión bariátrica inmediata sin intentar modificaciones dietéticas", "ok": False, "ir": "n4", "fb": "La terapia dietética estructurada (y fármacos como acarbosa si refractaria) controla la gran mayoría de casos de hipoglucemia post-RYGB sin requerir cirugía mayor."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con maestría. Preveniste encefalopatía de Wernicke y síndrome de realimentación bajo protocolo ASPEN, optimizaste la suplementación micronutricional post-bypass con citrato de calcio y hierro IV, y cerraste con prevención de úlcera marginal e hipoglucemia tardía.",
                    },
                },
            },
            "guias": [
                {"nombre": "GLIM — Global Leadership Initiative on Malnutrition Criteria for the Diagnosis of Malnutrition", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30181091/"},
                {"nombre": "ASPEN — Consensus Recommendations for Refeeding Syndrome", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32115791/"},
                {"nombre": "ESPEN — Practical Guideline on Clinical Nutrition in Hospitalized Polymorbid Medical Patients", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37619386/"},
                {"nombre": "AACE / TOS / ASMBS — Clinical Practice Guidelines for Perioperative Nutrition, Metabolic, and Nonsurgical Support of Bariatric Surgery Patients", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31682518/"},
            ],
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(6, build_lessons(), anio="R3")
