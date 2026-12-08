"""Parche ENARM Assist v1.7 -> v1.8: amplía banco en borrador de 120 a 160 reactivos (+40, 14 casos, F/M/D 48/80/32)."""
import json
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

APP = Path(ROOT) / "apps" / "enarm"
DATA = APP / "data"

NUEVOS_CASOS = {
    "mi-alto-rendimiento.json": [
        {
            "id": "enarm_mi_c010",
            "troncal": "mi",
            "subtema": "Nefrología · Hiponatremia aguda sintomática",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "European Society of Endocrinology Clinical Practice Guideline on diagnosis and treatment of hyponatraemia (2014) · GPC IMSS alteraciones del sodio (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias"],
            "vineta": "Mujer de 66 años que inició hidroclorotiazida hace 5 días y fue traída a urgencias por somnolencia progresiva, vómito en tres ocasiones y una crisis convulsiva tónico-clónica generalizada de 1 minuto. TA 126/74 mmHg, FC 88 lpm, glucosa 104 mg/dL, sodio sérico 114 mEq/L, potasio 3.6 mEq/L, osmolalidad plasmática 242 mOsm/kg.",
            "reactivos": [
                {
                    "id": "enarm_mi_c010_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Cómo se clasifica esta alteración del sodio sérico?",
                    "opciones": [
                        "Hiponatremia hipotónica sintomática grave",
                        "Pseudohiponatremia secundaria a hiperglucemia",
                        "Hiponatremia hipertónica por tiazida",
                        "Hiponatremia leve sin urgencia terapéutica"
                    ],
                    "correcta": 0,
                    "explicacion": "La osmolalidad plasmática baja (< 275 mOsm/kg) define hiponatremia hipotónica verdadera; con sodio < 125 mEq/L y síntomas neurológicos graves (vómito, somnolencia y convulsiones) se clasifica como sintomática grave (ESE 2014).",
                    "descarte_distractores": [
                        "La glucemia es normal (104 mg/dL) y la osmolalidad plasmática está disminuida, lo que descarta pseudohiponatremia.",
                        "Las tiazidas causan hiponatremia hipotónica por pérdida de sodio y alteración de dilución urinaria, no hipertónica.",
                        "La presencia de convulsiones y Na 114 mEq/L constituye una urgencia médica con riesgo de edema cerebral y herniación."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c010_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la intervención intravenosa inmediata recomendada para revertir el edema cerebral (ESE 2014)?",
                    "opciones": [
                        "Restricción hídrica sola sin soluciones intravenosas",
                        "Solución salina hipertónica al 3 % 150 mL IV en 20 minutos, vigilando respuesta clínica y sodio sérico",
                        "Solución glucosada al 5 % en infusión rápida",
                        "Furosemida intravenosa en bolo único"
                    ],
                    "correcta": 1,
                    "explicacion": "En hiponatremia con síntomas graves (convulsiones, coma, vómito grave), la guía europea ESE 2014 (implementada en MI Assist, fila 69) indica infundir 150 mL de solución salina al 3 % IV en 20 minutos (repetible según control de sodio y síntomas para lograr ascenso inicial rápido de ~5 mEq/L).",
                    "descarte_distractores": [
                        "La restricción hídrica sola es útil en hiponatremia leve o crónica asintomática, nunca ante convulsiones.",
                        "La solución glucosada al 5 % aporta agua libre y empeora el edema cerebral.",
                        "La furosemida sola sin solución hipertónica no garantiza el incremento controlado e inmediato del sodio."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c010_r3",
                    "enfoque": "complicacion",
                    "pregunta": "¿Qué complicación neurológica grave se evita al respetar el límite de corrección (no superar 8–10 mEq/L en las primeras 24 horas)?",
                    "opciones": [
                        "Hematoma subdural bilateral",
                        "Hidrocefalia obstructiva aguda",
                        "Síndrome de desmielinización osmótica (mielinólisis central pontina)",
                        "Meningitis aséptica"
                    ],
                    "correcta": 2,
                    "explicacion": "Una elevación demasiado rápida de la natremia (> 10 mEq/L en 24 h o > 8 mEq/L en alto riesgo) provoca deshidratación neuronal brusca y síndrome de desmielinización osmótica; una vez revertidos los síntomas graves, se frena la reposición hipertónica y se mide sodio cada 4–6 h.",
                    "descarte_distractores": [
                        "El hematoma subdural se asocia a trauma o atrofia cortical, no al ritmo de corrección del sodio.",
                        "La hidrocefalia obstructiva no es consecuencia de la corrección osmótica rápida.",
                        "La meningitis aséptica se relaciona con infecciones virales o fármacos, no con hipercorrección de sodio."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c011",
            "troncal": "mi",
            "subtema": "Cardiología · Insuficiencia cardiaca con FEVI reducida",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ESC Guidelines for the diagnosis and treatment of acute and chronic heart failure (2021, act. 2023) · GPC IMSS insuficiencia cardiaca crónica (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Hombre de 61 años con antecedente de infarto anterior hace 2 años. Consulta por disnea de medianos esfuerzos (clase funcional NYHA II–III) y edema maleolar vespertino. TA 116/72 mmHg, FC 74 lpm, K 4.3 mEq/L, TFG 56 mL/min/1.73 m². Ecocardiograma transtorácico reciente: fracción de eyección del ventrículo izquierdo (FEVI) de 32 % sin valvulopatía primaria.",
            "reactivos": [
                {
                    "id": "enarm_mi_c011_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Con FEVI de 32 % y síntomas típicos, ¿en qué categoría se clasifica su insuficiencia cardiaca?",
                    "opciones": [
                        "Insuficiencia cardiaca con FEVI preservada",
                        "Insuficiencia cardiaca con FEVI ligeramente reducida",
                        "Disfunción ventricular derecha aislada sin falla izquierda",
                        "Insuficiencia cardiaca con fracción de eyección reducida (ICFEr, FEVI ≤ 40 %)"
                    ],
                    "correcta": 3,
                    "explicacion": "La guía ESC 2021 define insuficiencia cardiaca con fracción de eyección reducida (ICFEr) cuando la FEVI es ≤ 40 % (ligeramente reducida: 41–49 %; preservada: ≥ 50 %).",
                    "descarte_distractores": [
                        "La FEVI preservada exige fracción de eyección ≥ 50 % con evidencia objetiva de disfunción diastólica o péptidos elevados.",
                        "La categoría ligeramente reducida abarca FEVI entre 41 % y 49 %.",
                        "El antecedente de infarto anterior y FEVI de 32 % demuestran disfunción sistólica grave del ventrículo izquierdo."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c011_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Qué cuatro grupos farmacológicos constituyen la terapia fundamental modificadora de mortalidad en ICFEr (ESC 2021/2023)?",
                    "opciones": [
                        "IECA o ARNI (sacubitrilo-valsartán), betabloqueador basado en evidencia, antagonista del receptor mineralocorticoide e inhibidor SGLT2",
                        "Digoxina, furosemida, calcioantagonista no dihidropiridínico y ácido acetilsalicílico",
                        "Bloqueador de canales de calcio, dinitrato de isosorbida solo, tiazida y amiodarona",
                        "Ivabradina como monoterapia inicial con diurético de asa"
                    ],
                    "correcta": 0,
                    "explicacion": "Los cuatro pilares que reducen hospitalizaciones y mortalidad cardiovascular en ICFEr son: IECA o ARNI, betabloqueador (bisoprolol, carvedilol, metoprolol succinato o nebivolol), antagonista mineralocorticoide (espironolactona/eplerenona) e inhibidor SGLT2 (dapagliflozina/empagliflozina), más diurético de asa solo si hay congestión.",
                    "descarte_distractores": [
                        "La digoxina y los diuréticos alivian síntomas, pero no sustituyen los cuatro pilares modificadores de pronóstico; el verapamilo/diltiazem empeoran ICFEr.",
                        "La amiodarona y los calcioantagonistas no forman parte de la cuádruple terapia basal de ICFEr.",
                        "La ivabradina se agrega solo si persiste ritmo sinusal con FC ≥ 70 lpm pese a dosis máximas toleradas de betabloqueador."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c011_r3",
                    "enfoque": "prevencion",
                    "pregunta": "Si tras ≥ 3 meses con tratamiento médico óptimo persiste con FEVI ≤ 35 % y clase funcional NYHA II–III de etiología isquémica, ¿qué dispositivo reduce muerte súbita?",
                    "opciones": [
                        "Marcapaso unicameral VVI de rutina",
                        "Desfibrilador automático implantable (DAI) en prevención primaria",
                        "Balón de contrapulsación aórtico permanente",
                        "Ablación profiláctica del nodo auriculoventricular"
                    ],
                    "correcta": 1,
                    "explicacion": "En pacientes con insuficiencia cardiaca sintomática (NYHA II–III), cardiopatía isquémica y FEVI ≤ 35 % pese a ≥ 3 meses de tratamiento médico óptimo (y expectativa de vida > 1 año), está indicado el desfibrilador automático implantable en prevención primaria de muerte súbita (ESC 2021).",
                    "descarte_distractores": [
                        "El marcapaso convencional no trata arritmias ventriculares malignas ni reduce muerte súbita en ICFEr sin bloqueo AV.",
                        "El balón de contrapulsación es un soporte mecánico temporal en choque cardiogénico hospitalario.",
                        "La ablación del nodo AV induce dependencia de marcapaso y se reserva para fibrilación auricular refractaria sin control de frecuencia."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_mi_c012",
            "troncal": "mi",
            "subtema": "Endocrinología · Hipotiroidismo primario y coma mixedematoso",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ATA Guidelines for the Treatment of Hypothyroidism (2014) · GPC IMSS hipotiroidismo en el adulto (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias"],
            "vineta": "Mujer de 74 años con hipotiroidismo diagnosticado hace 10 años, quien suspendió la levotiroxina hace 4 meses. Ingresa en invierno por letargo profundo progresivo hasta estupor tras una infección respiratoria. Temperatura 34.4 °C, TA 84/54 mmHg, FC 44 lpm, FR 10 rpm, piel seca y edema periorbitario sin fóvea. Sodio sérico 124 mEq/L, glucosa 64 mg/dL, PaCO2 56 mmHg.",
            "reactivos": [
                {
                    "id": "enarm_mi_c012_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Cuál es el diagnóstico clínico de esta urgencia endocrina?",
                    "opciones": [
                        "Tormenta tiroidea",
                        "Cetoacidosis diabética hipotérmica",
                        "Coma mixedematoso",
                        "Síndrome de secreción inapropiada de vasopresina aislado"
                    ],
                    "correcta": 2,
                    "explicacion": "La tríada clásica de alteración del estado mental, hipotermia y un evento precipitante (infección o suspensión de levotiroxina), junto con bradicardia, hipoventilación (hipercapnia), hiponatremia e hipoglucemia, define el coma mixedematoso.",
                    "descarte_distractores": [
                        "La tormenta tiroidea cursa con hipertiroidismo extremo: hipertermia, taquicardia marcada y agitación.",
                        "La glucosa está baja (64 mg/dL), opuesto a las crisis hiperglucémicas.",
                        "Aunque hay hiponatremia, la hipotermia, bradicardia e hipoventilación explican un cuadro sistémico por déficit tiroideo grave."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c012_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Además de gasometría, electrolitos y hemocultivos, ¿qué perfil bioquímico se solicita al ingreso (sin esperar el resultado para iniciar tratamiento)?",
                    "opciones": [
                        "Tiroglobulina y calcitonina séricas",
                        "Únicamente T3 reversa",
                        "Anticuerpos estimulantes del receptor de TSH",
                        "TSH, T4 libre y cortisol sérico basal (para descartar insuficiencia suprarrenal asociada)"
                    ],
                    "correcta": 3,
                    "explicacion": "En el coma mixedematoso por hipotiroidismo primario se encuentra TSH muy elevada y T4 libre baja (o ambas bajas si fuera central); siempre se toma muestra para cortisol antes de aplicar esteroide para documentar posible insuficiencia suprarrenal concomitante (ATA 2014).",
                    "descarte_distractores": [
                        "La tiroglobulina y calcitonina son marcadores de seguimiento oncológico tiroideo, no urgencias metabólicas.",
                        "La T3 reversa no se utiliza para diagnosticar coma mixedematoso.",
                        "Los anticuerpos estimulantes del receptor de TSH (TRAb) se usan en enfermedad de Graves (hipertiroidismo)."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c012_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la conducta terapéutica inicial más adecuada (ATA 2014)?",
                    "opciones": [
                        "Soporte ventilatorio/hemodinámico, recalentamiento pasivo, levotiroxina IV e hidrocortisona IV empírica desde el inicio",
                        "Levotiroxina oral sola en dosis de 25 mcg esperando 48 horas",
                        "Recalentamiento activo externo agresivo con mantas eléctricas calientes y esperar cortisol",
                        "Metimazol intravenoso y propranolol"
                    ],
                    "correcta": 0,
                    "explicacion": "La guía ATA 2014 indica iniciar de inmediato (sin esperar laboratorio): soporte de vía aérea/ventilación, líquidos y glucosa si hay hipoglucemia, recalentamiento pasivo (el activo rápido induce vasodilatación y colapso), levotiroxina IV e hidrocortisona IV empírica (para evitar crisis suprarrenal al acelerar el metabolismo del cortisol).",
                    "descarte_distractores": [
                        "En el coma mixedematoso la absorción gastrointestinal es impredecible y requiere terapia intravenosa e hidrocortisona.",
                        "El recalentamiento activo rápido empeora el choque por vasodilatación periférica, y esperar al cortisol retrasa un tratamiento vital.",
                        "El metimazol y propranolol tratan la tormenta tiroidea (hipertiroidismo), lo cual sería fatal aquí."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c013",
            "troncal": "mi",
            "subtema": "Reumatología · Artritis reumatoide",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACR/EULAR Rheumatoid Arthritis Classification Criteria (2010) · EULAR 2022 · GPC IMSS artritis reumatoide (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Mujer de 39 años con cuadro de 4 meses de evolución caracterizado por dolor e inflamación simétrica en ambas muñecas, segunda a cuarta articulaciones metacarpofalángicas e interfalángicas proximales, acompañado de rigidez articular matutina de 90 minutos y fatiga. En la exploración presenta sinovitis palpable bilateral con respeto de las interfalángicas distales.",
            "reactivos": [
                {
                    "id": "enarm_mi_c013_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Cuál es el diagnóstico clínico más probable?",
                    "opciones": [
                        "Osteoartrosis erosiva de manos",
                        "Artritis reumatoide",
                        "Artritis gotosa aguda",
                        "Lupus eritematoso sistémico sin compromiso articular"
                    ],
                    "correcta": 1,
                    "explicacion": "Poliartritis inflamatoria crónica (> 6 semanas), simétrica, de pequeñas articulaciones (muñecas, MCF, IFP) que respeta las interfalángicas distales y cursa con rigidez matutina prolongada (> 60 min) es la presentación típica de artritis reumatoide.",
                    "descarte_distractores": [
                        "La osteoartrosis afecta típicamente las articulaciones interfalángicas distales (nódulos de Heberden) con rigidez matutina breve (< 30 min).",
                        "La gota suele iniciar como monoartritis aguda intensa de primera metatarsofalángica o rodilla.",
                        "La artritis lúpica suele ser no erosiva y se acompaña de manifestaciones mucocutáneas, renales o hematológicas."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c013_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "¿Qué marcador serológico posee mayor especificidad para confirmar este diagnóstico dentro de los criterios ACR/EULAR 2010?",
                    "opciones": [
                        "Anticuerpos antinucleares (ANA) en patrón homogéneo",
                        "Ácido úrico sérico",
                        "Anticuerpos antipéptido cíclico citrulinado (anti-CCP) junto con factor reumatoide y reactantes de fase aguda",
                        "Anticuerpos anticitoplasma de neutrófilo (ANCA)"
                    ],
                    "correcta": 2,
                    "explicacion": "Los criterios ACR/EULAR 2010 combinan articulaciones afectadas, serología (factor reumatoide y anti-CCP), reactantes de fase aguda (PCR/VSG) y duración ≥ 6 semanas. El anti-CCP tiene especificidad > 95 % y valor pronóstico de daño erosivo.",
                    "descarte_distractores": [
                        "Los ANA orientan a lupus u otras enfermedades del tejido conectivo, con baja especificidad para artritis reumatoide.",
                        "El ácido úrico sirve para seguimiento de gota, no para artritis reumatoide.",
                        "Los ANCA se emplean en el diagnóstico de vasculitis de pequeño vaso."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c013_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Una vez establecido el diagnóstico (sin contraindicaciones hepáticas ni embarazo actual), ¿cuál es el tratamiento modificador de la enfermedad (FARME) de primera elección?",
                    "opciones": [
                        "Ibuprofeno solo como tratamiento único a largo plazo",
                        "Infliximab (anti-TNF) de entrada sin FARME sintético previo",
                        "Prednisona indefinida en dosis altas como monoterapia",
                        "Metotrexato semanal acompañado de suplementación con ácido fólico (pudiendo usar ciclo corto de glucocorticoide puente)"
                    ],
                    "correcta": 3,
                    "explicacion": "Las guías EULAR 2022 y ACR recomiendan iniciar metotrexato de inmediato (fármaco ancla de primera línea) junto con ácido fólico para reducir toxicidad hematológica/mucosa y considerar puente corto de glucocorticoide mientras actúa (6–12 semanas); requiere anticoncepción estricta por ser teratógeno.",
                    "descarte_distractores": [
                        "Los AINE solo controlan dolor de forma sintomática, pero no detienen la erosión articular ni modifican la evolución.",
                        "Los biológicos se reservan para falla o contraindicación a FARME convencionales sintéticos como el metotrexato.",
                        "Los corticoides solos no sustituyen al FARME y en uso crónico producen alta toxicidad metabólica y ósea."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "pedi-alto-rendimiento.json": [
        {
            "id": "enarm_pedi_c009",
            "troncal": "pedi",
            "subtema": "Neonatología · Ictericia neonatal temprana (< 24 h)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "AAP Clinical Practice Guideline: Management of Hyperbilirubinemia in the Newborn Infant ≥ 35 Weeks (2022) · GPC IMSS ictericia neonatal (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Recién nacido masculino de término (39 semanas de gestación, peso 3,200 g) producto de madre grupo O Rh positivo y padre A Rh positivo. A las 14 horas de vida presenta ictericia evidente en cara y tórax (zona II de Kramer), con adecuada succión y tono muscular normal.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c009_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por el momento de aparición (a las 14 horas de vida), ¿cómo se clasifica esta ictericia y cuál es la causa principal a descartar?",
                    "opciones": [
                        "Ictericia patológica (< 24 h de vida), obligando a descartar enfermedad hemolítica (incompatibilidad ABO o Rh, déficit de G6PD) o sepsis",
                        "Ictericia fisiológica normal del recién nacido",
                        "Ictericia tardía asociada a leche materna",
                        "Atresia de vías biliares extrahepáticas"
                    ],
                    "correcta": 0,
                    "explicacion": "Toda ictericia visible en las primeras 24 horas de vida es patológica por definición (AAP 2022) y sugiere hemólisis (aquí madre O con padre A plantea riesgo de incompatibilidad ABO) o infección neonatal; la ictericia fisiológica aparece después de las 24 h.",
                    "descarte_distractores": [
                        "La ictericia fisiológica nunca inicia en las primeras 24 horas de vida.",
                        "La ictericia por leche materna inicia después de los primeros días (pico entre el día 7 y 14).",
                        "La atresia biliar causa colestasis (bilirrubina directa elevada y acolia) habitualmente después de las 2 semanas de vida."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c009_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "¿Qué estudios iniciales de laboratorio deben solicitarse de inmediato ante ictericia en las primeras 24 horas (AAP 2022)?",
                    "opciones": [
                        "Esperar 48 horas para repetir inspección visual clínica",
                        "Bilirrubina sérica total y fraccionada urgente (o transcutánea con confirmación sérica), grupo y Rh neonatal, prueba de Coombs directa y biometría hemática con reticulocitos",
                        "Ultrasonido abdominal exclusivamente para valorar vesícula",
                        "Únicamente bilirrubina directa al egreso hospitalario"
                    ],
                    "correcta": 1,
                    "explicacion": "La estimación visual es imprecisa. Con ictericia < 24 h, la guía AAP 2022 (fila 67) exige medir bilirrubina sérica total urgente junto con estudio inmunohematológico (grupo, Rh, Coombs directo) y frotis/reticulocitos para identificar hemólisis como factor de riesgo de neurotoxicidad.",
                    "descarte_distractores": [
                        "Esperar 48 horas con sospecha de hemólisis expone al recién nacido a hiperbilirrubinemia grave y kernícterus.",
                        "El ultrasonido hepatobiliar evalúa ictericia colestásica prolongada, no hemólisis aguda en las primeras 24 horas.",
                        "La bilirrubina en hemólisis es predominantemente indirecta (no conjugada), que es la que cruza la barrera hematoencefálica."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c009_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "La bilirrubina sérica total reporta 13.5 mg/dL a las 16 horas de vida (por arriba del umbral para su edad gestacional con Coombs positivo). ¿Cuál es la conducta inmediata?",
                    "opciones": [
                        "Exposición solar indirecta en domicilio y alta hospitalaria",
                        "Suspender definitivamente la lactancia materna por 2 semanas",
                        "Iniciar fototerapia intensiva inmediata según curvas de umbral por edad en horas y vigilar ascenso o signos de encefalopatía (AAP 2022)",
                        "Administrar fenobarbital oral como primera línea"
                    ],
                    "correcta": 2,
                    "explicacion": "Con bilirrubina por arriba del umbral horario (y presencia de factor de riesgo neurotóxico por hemólisis isoimmune/Coombs positivo), la guía AAP 2022 indica fototerapia intensiva inmediata, manteniendo la alimentación al seno materno o hidratación adecuada y vigilando velocidad de ascenso por si requiriera inmunoglobulina/exanguinotransfusión.",
                    "descarte_distractores": [
                        "La exposición solar es ineficaz, insegura (riesgo de quemadura/hipotermia) y contraindicada frente a fototerapia médica (AAP 2022).",
                        "No debe suspenderse definitivamente la lactancia materna; el aporte frecuente ayuda a disminuir la circulación enterohepática.",
                        "El fenobarbital no sustituye a la fototerapia en el manejo agudo de hiperbilirrubinemia neonatal."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_pedi_c010",
            "troncal": "pedi",
            "subtema": "Neumología · Crisis asmática pediátrica moderada-grave",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "GINA Global Strategy for Asthma Management and Prevention (2025) · GPC IMSS asma en menores de 18 años (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias"],
            "vineta": "Niño de 7 años, peso 24 kg, con diagnóstico previo de asma sin apego a tratamiento controlador. Acude a urgencias por dificultad respiratoria progresiva desde hace 6 horas. Habla en frases cortas, presenta sibilancias espiratorias e inspiratorias audibles, tiraje intercostal y supraesternal. FR 36 rpm, FC 128 lpm, SpO2 90 % al aire ambiente.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c010_r1",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Qué combinación broncodilatadora inicial y oxigenoterapia corresponde en esta crisis moderada-grave (GINA 2025)?",
                    "opciones": [
                        "Oxígeno solo si SpO2 < 85 % y aminofilina IV de inicio",
                        "Salbutamol en dosis única sin broncodilatador anticolinérgico",
                        "Nebulización con solución salina hipertónica al 3 % sin broncodilatadores",
                        "Oxígeno suplementario (meta SpO2 ≥ 94 % en niños), salbutamol inhalado repetido más bromuro de ipratropio 250 mcg cada 20 min por 3 dosis"
                    ],
                    "correcta": 3,
                    "explicacion": "En crisis asmática moderada a grave en niños (GINA 2025, fila 67), se administra oxígeno suplementario para mantener SpO2 ≥ 94 % (94–98 % en niños), agonista beta-2 de acción corta (salbutamol) repetido cada 20 min la primera hora y bromuro de ipratropio (250 mcg c/20 min × 3 en crisis moderada-grave) porque reduce hospitalizaciones.",
                    "descarte_distractores": [
                        "En niños la meta de saturación en crisis asmática es ≥ 94 %, y las metilxantinas (aminofilina) tienen margen terapéutico estrecho y no son primera línea.",
                        "En crisis moderada-grave una sola dosis de salbutamol es insuficiente y omitir ipratropio pierde beneficio sinérgico.",
                        "La salina hipertónica sin broncodilatadores puede inducir broncoespasmo en el paciente asmático."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c010_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Además de los broncodilatadores, ¿qué corticoide sistémico y tope diario corresponden para su grupo de edad (7 años, 24 kg)?",
                    "opciones": [
                        "Budesonida inhalada a dosis bajas en lugar de vía oral",
                        "Prednisolona 1–2 mg/kg/día vía oral en la primera hora, respetando tope GINA de 40 mg/día para edad 6–11 años",
                        "Dexametasona 2 mg/kg/día sin tope máximo",
                        "Diferir el corticoide 24 horas hasta ver si requiere hospitalización"
                    ],
                    "correcta": 1,
                    "explicacion": "Los corticoides sistémicos tempranos (en la primera hora) reducen recaídas y hospitalizaciones. Conforme al esquema GINA adoptado en Pedi Assist (fila 67): prednisolona 1–2 mg/kg/día con tope de 20 mg (< 2 años), 30 mg (2–5 años), 40 mg (6–11 años) y 50 mg (≥ 12 años); en 24 kg corresponde 24–40 mg/día (tope 40 mg).",
                    "descarte_distractores": [
                        "Los corticoides inhalados de mantenimiento no reemplazan al esteroide sistémico durante una exacerbación moderada-grave.",
                        "La dexametasona tiene su propio esquema de dosis bajas y todo corticoide pediátrico respeta topes absolutos.",
                        "Retrasar el corticoide disminuye la eficacia porque su acción antiinflamatoria genómica inicia en 4–6 horas."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c010_r3",
                    "enfoque": "complicacion",
                    "pregunta": "Si tras la primera hora presenta ausencia súbita de sibilancias («tórax silencioso»), somnolencia y cianosis, ¿qué indica y qué manejo debe considerarse?",
                    "opciones": [
                        "Insuficiencia respiratoria inminente por obstrucción crítica y fatiga: valorar sulfato de magnesio IV, vía aérea avanzada y traslado a UCI pediátrica",
                        "Resolución completa del broncoespasmo; reducir vigilancia",
                        "Efecto esperado normal del bromuro de ipratropio",
                        "Alta con inhalador de rescate a domicilio"
                    ],
                    "correcta": 0,
                    "explicacion": "La desaparición de sibilancias acompañada de letargo, bradicardia, hipotensión o cianosis significa flujo aéreo críticamente bajo (tórax silencioso) y paro respiratorio inminente; requiere soporte inmediato en área crítica, sulfato de magnesio IV y preparación para manejo de vía aérea.",
                    "descarte_distractores": [
                        "Nunca debe interpretarse la pérdida de sibilancias con deterioro clínico como mejoría.",
                        "El ipratropio mejora la broncodilatación, no causa letargo ni cianosis.",
                        "El tórax silencioso es un signo de gravedad máxima que contraindica por completo el egreso."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_pedi_c011",
            "troncal": "pedi",
            "subtema": "Infectología · Meningitis bacteriana aguda en pediatría",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "AAP Red Book: Bacterial Meningitis (2024) · GPC IMSS meningitis bacteriana aguda en pediatría (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias"],
            "vineta": "Niña de 4 años, con esquema de vacunación incompleto. Inicia hace 18 horas con fiebre de 39.4 °C, cefalea intensa, vómito en proyectil y letargo progresivo. TA 88/54 mmHg, FC 136 lpm, rigidez de nuca franca, signos de Kernig y Brudzinski positivos y algunas petequias en tronco.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c011_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Cuál es el diagnóstico clínico prioritario y los principales agentes causales en esta edad fuera del periodo neonatal?",
                    "opciones": [
                        "Encefalitis herpética exclusivamente por virus herpes simple tipo 2",
                        "Gastroenteritis viral con deshidratación leve",
                        "Meningitis bacteriana aguda (principales agentes: Streptococcus pneumoniae y Neisseria meningitidis)",
                        "Meningitis tuberculosa subaguda de 18 horas"
                    ],
                    "correcta": 2,
                    "explicacion": "Fiebre alta, deterioro del estado de alerta, signos meníngeos (rigidez de nuca, Kernig/Brudzinski) y petequias en una niña con vacunación incompleta integran el cuadro clásico de meningitis bacteriana aguda; los agentes predominantes tras el periodo neonatal son S. pneumoniae y N. meningitidis (y H. influenzae tipo b en no vacunados).",
                    "descarte_distractores": [
                        "La encefalitis cursa sobre todo con déficit focal/alteración conductual y convulsiones, y las petequias con rigidez franca orientan fuertemente a meningococcemia/bacteriana.",
                        "La rigidez de nuca, Kernig/Brudzinski y petequias descartan un cuadro gastrointestinal simple.",
                        "La meningitis tuberculosa suele tener evolución subaguda de semanas, no un cuadro fulminante de 18 horas."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c011_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Por el letargo e inestabilidad hemodinámica inicial se decide diferir la punción lumbar hasta estabilizar o realizar tomografía. ¿Cuál es la conducta respecto al tratamiento antibiótico?",
                    "opciones": [
                        "Esperar a obtener líquido cefalorraquídeo y resultado de tomografía antes de iniciar antibióticos",
                        "Administrar ampicilina sola como monoterapia empírica a los 4 años",
                        "Indicar aciclovir oral y antipiréticos durante 24 horas",
                        "Tomar hemocultivos e iniciar de inmediato antibiótico empírico IV (ceftriaxona o cefotaxima más vancomicina) sin retrasarlo"
                    ],
                    "correcta": 3,
                    "explicacion": "Cuando hay contraindicación o demora para la punción lumbar (choque, coagulopatía, focalización, edema cerebral/hipertensión intracraneal), se toman hemocultivos y se inicia de inmediato antibioticoterapia empírica intravenosa a dosis meníngeas (cefalosporina de tercera generación más vancomicina para neumococo resistente; Red Book 2024).",
                    "descarte_distractores": [
                        "Retrasar los antibióticos en meningitis bacteriana incrementa de forma crítica la mortalidad y las secuelas neurológicas.",
                        "La ampicilina se suma en menores de 1–3 meses (cobertura para Listeria), pero no cubre por sí sola neumococo resistente a los 4 años.",
                        "El aciclovir oral no trata meningitis bacteriana y carece de indicación como monoterapia."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c011_r3",
                    "enfoque": "prevencion",
                    "pregunta": "Los hemocultivos confirman Neisseria meningitidis. Además de completar el esquema IV y mantener aislamiento por gotas las primeras 24 horas de antibiótico efectivo, ¿qué medida preventiva corresponde?",
                    "opciones": [
                        "No se requiere ninguna medida en convivientes si están asintomáticos",
                        "Indicar quimioprofilaxis oportuna (por ejemplo, rifampicina o esquema autorizado) a contactos estrechos intradomiciliarios y personal con exposición de riesgo",
                        "Aplicar vacuna antirrábica a la familia",
                        "Aislar únicamente las sábanas sin profilaxis a contactos"
                    ],
                    "correcta": 1,
                    "explicacion": "En infección invasiva por Neisseria meningitidis (o H. influenzae tipo b en contactos susceptibles), los contactos estrechos (hogar, guardería o exposición directa a secreciones respiratorias sin protección) requieren quimioprofilaxis temprana idealmente dentro de las 24 horas del diagnóstico del caso índice (Red Book 2024).",
                    "descarte_distractores": [
                        "Los convivientes cercanos de un caso de enfermedad meningocócica tienen riesgo elevado de infección secundaria grave aunque estén asintomáticos.",
                        "La vacuna antirrábica no tiene relación con patógenos bacterianos respiratorios.",
                        "El manejo ambiental sin quimioprofilaxis deja desprotegidos a los contactos estrechos colonizados en nasofaringe."
                    ],
                    "dificultad": "dificil"
                }
            ]
        }
    ],
    "gyo-alto-rendimiento.json": [
        {
            "id": "enarm_gyo_c009",
            "troncal": "gyo",
            "subtema": "Obstetricia · Hipertensión arterial grave en el embarazo",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG Committee Opinion 767: Emergent Therapy for Acute-Onset, Severe Hypertension During Pregnancy and the Postpartum Period (2019) · GPC-IMSS-020-08",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Gestante de 33 semanas que acude a urgencias obstétricas por cefalea frontal pulsátil y epigastralgia. En dos mediciones separadas por 15 minutos presenta TA de 172/114 mmHg y 170/112 mmHg, FC 92 lpm, FCF 144 lpm. Cuenta con acceso venoso periférico permeable.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c009_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Cuál es la clasificación prioritaria de esta situación clínica?",
                    "opciones": [
                        "Emergencia hipertensiva en el embarazo (TA grave sostenida ≥ 160/110 mmHg ≥ 15 min) que exige antihipertensivo en los primeros 30–60 minutos",
                        "Hipertensión reactiva transitoria que se reevalúa en consulta externa en 7 días",
                        "Hipertensión gestacional leve sin necesidad de fármacos agudos",
                        "Hipotensión ortostática del tercer trimestre"
                    ],
                    "correcta": 0,
                    "explicacion": "Cualquier cifra ≥ 160/110 mmHg persistente por 15 minutos o más en el embarazo o puerperio se trata como emergencia hipertensiva obstétrica dentro de los 30–60 minutos para prevenir evento vascular cerebral hemorrágico materno (ACOG CO 767, 2019).",
                    "descarte_distractores": [
                        "Diferir una semana cifras sostenidas ≥ 160/110 mmHg con síntomas premonitorios expone a hemorragia intracraneal y eclampsia.",
                        "La hipertensión no grave (< 160/110) no cumple criterio de terapia emergente inmediata, pero aquí ambas tomas superan 170/110 mmHg.",
                        "Las cifras se encuentran marcadamente elevadas, no bajas."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c009_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Al contar con vía venosa y no existir asma ni bradicardia materna, ¿cómo se administra el algoritmo de labetalol o hidralazina IV según ACOG CO 767 (fila 68)?",
                    "opciones": [
                        "Nitroprusiato de sodio como primera línea por su rapidez",
                        "Captopril sublingual cada 15 minutos",
                        "Labetalol IV escalonado 20 → 40 → 80 mg cada 10 minutos (máximo acumulado 300 mg), o hidralazina 5–10 mg IV cada 20 minutos (cambiar de fármaco si no responde tras 20 mg)",
                        "Furosemida intravenosa para reducir presión por depleción de volumen"
                    ],
                    "correcta": 2,
                    "explicacion": "Según ACOG CO 767 (2019, integrado en GyO Assist v1.15, fila 68), los tres fármacos de primera línea son labetalol IV (20 → 40 → 80 mg c/10 min, tope 300 mg), hidralazina IV (5–10 mg c/20 min, cambiar si tras 20 mg no hay respuesta) y nifedipino oral de liberación inmediata (si no hay vía IV).",
                    "descarte_distractores": [
                        "El nitroprusiato se reserva solo para crisis refractarias extremas en UCI por riesgo de toxicidad fetal por cianuro.",
                        "Los inhibidores de la ECA (captopril) están contraindicados en el embarazo por fetotoxicidad renal y oligohidramnios.",
                        "Los diuréticos de asa empeoran la hemoconcentración e hipoperfusión placentaria de la preeclampsia."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c009_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es el objetivo terapéutico seguro de TA durante la estabilización aguda en el embarazo?",
                    "opciones": [
                        "Normalizar de golpe por debajo de 100/60 mmHg en 10 minutos",
                        "Suspender antihipertensivos si la paciente refiere epigastralgia",
                        "Mantener la presión por arriba de 160/110 mmHg para asegurar flujo fetal",
                        "Alcanzar rango seguro aproximado de 140–150/90–100 mmHg sin descensos bruscos, e iniciar sulfato de magnesio para prevenir eclampsia"
                    ],
                    "correcta": 3,
                    "explicacion": "La reducción excesiva o abrupta compromete la perfusión uteroplacentaria y causa sufrimiento fetal; se busca llevar la TA a ~140–150/90–100 mmHg (ACOG CO 767) mientras se administra sulfato de magnesio como profilaxis de eclampsia.",
                    "descarte_distractores": [
                        "Bajar la TA por debajo de 100/60 mmHg produce hipoperfusión placentaria aguda y bradicardia fetal.",
                        "La epigastralgia en preeclampsia indica distensión de cápsula hepática (severidad), lo que refuerza el control de TA y sulfato de magnesio.",
                        "Dejar la TA ≥ 160/110 mmHg mantiene un riesgo inaceptable de hemorragia cerebral materna."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_gyo_c010",
            "troncal": "gyo",
            "subtema": "Obstetricia · Ruptura prematura de membranas pretérmino",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG Practice Bulletin 217: Prelabor Rupture of Membranes (2020) · GPC IMSS ruptura prematura de membranas (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Gestante de 30.4 semanas que acude por salida repentina de líquido claro y abundante por vagina hace 2 horas. Niega contracciones regulares, sangrado o fiebre. Temperatura 36.7 °C, TA 112/68 mmHg, FC materna 82 lpm, FCF 146 lpm con buena variabilidad; útero sin sensibilidad a la palpación ni leucocitosis.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c010_r1",
                    "enfoque": "estudio_inicial",
                    "pregunta": "¿Cuál es la maniobra exploratoria inicial indicada para confirmar el diagnóstico disminuyendo el riesgo de infección ascendente?",
                    "opciones": [
                        "Tactos vaginales seriados cada 2 horas para medir dilatación",
                        "Especuloscopia estéril (observar salida de líquido por orificio cervical, nitrazina o arborización en helecho), evitando el tacto vaginal salvo parto inminente",
                        "Amniocentesis diagnóstica obligada como primer paso en todas las pacientes",
                        "Legrado endocervical diagnóstico"
                    ],
                    "correcta": 1,
                    "explicacion": "La especuloscopia estéril permite confirmar salida de líquido amniótico de fondo de saco y estimar dilatación visualmente; el tacto digital acorta el periodo de latencia y aumenta corioamnionitis y sepsis neonatal (ACOG PB 217, 2020).",
                    "descarte_distractores": [
                        "Los tactos vaginales repetidos en ruptura de membranas pretérmino sin trabajo de parto introducen flora vaginal y reducen la latencia.",
                        "La amniocentesis se reserva para dudas muy específicas o sospecha de infección intraamniótica oculta, no como primer paso rutinario.",
                        "El legrado está contraindicado en el embarazo."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c010_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Confirmada la ruptura de membranas a las 30.4 semanas sin datos de corioamnionitis ni compromiso fetal, ¿qué pilares integran el manejo expectante hospitalario (ACOG PB 217)?",
                    "opciones": [
                        "Inducción inmediata del parto en todos los casos menores de 32 semanas",
                        "Alta a domicilio con antibiótico oral sin esquema pulmonar",
                        "Tocolisis prolongada indefinida aunque exista fiebre materna",
                        "Maduración pulmonar antenatal con corticoide (betametasona o dexametasona) y antibióticos de latencia (ampicilina más macrólido) con vigilancia estrecha"
                    ],
                    "correcta": 3,
                    "explicacion": "Entre las 24 y < 34 semanas sin infección ni sufrimiento fetal (ACOG PB 217, 2020), se ofrece manejo expectante hospitalario con esquema único de corticoides antenatales (reduce SDR, hemorragia intraventricular y mortalidad) y antibióticos de latencia para prolongar el embarazo y reducir sepsis neonatal.",
                    "descarte_distractores": [
                        "A las 30 semanas sin infección, interrumpir de inmediato aumenta morbilidad por prematuridad frente al manejo expectante con corticoides.",
                        "La ruptura de membranas pretérmino requiere hospitalización para vigilancia de corioamnionitis, desprendimiento y bienestar fetal.",
                        "Los tocolíticos no prolongan de forma segura la latencia tras RPM y están contraindicados si hay sospecha de infección."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c010_r3",
                    "enfoque": "prevencion",
                    "pregunta": "Tres días después inicia trabajo de parto espontáneo progresivo a las 31 semanas. ¿Qué fármaco se indica de forma adicional para neuroprotección fetal?",
                    "opciones": [
                        "Vitamina K materna intravenosa",
                        "Nifedipino para detener el parto en presencia de dilatación avanzada",
                        "Sulfato de magnesio intravenoso (reduce riesgo de parálisis cerebral cuando el parto < 32 SDG es inminente)",
                        "Ácido acetilsalicílico 150 mg en bolo"
                    ],
                    "correcta": 2,
                    "explicacion": "Cuando el nacimiento pretérmino por debajo de las 32 semanas es inminente (espontáneo o indicado en las siguientes 24 h), el sulfato de magnesio IV materno reduce de manera significativa el riesgo de parálisis cerebral infantil en el neonato (ACOG PB 217).",
                    "descarte_distractores": [
                        "La vitamina K materna no previene lesión neurológica fetal ni hemorragia intraventricular neonatal.",
                        "En trabajo de parto establecido tras RPM, la tocolisis no sustituye la neuroprotección y puede enmascarar infección.",
                        "El ácido acetilsalicílico no tiene indicación aguda de neuroprotección durante el trabajo de parto pretérmino."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_gyo_c011",
            "troncal": "gyo",
            "subtema": "Ginecología · Sangrado uterino anormal (PALM-COEIN)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "FIGO PALM-COEIN Classification (2018) · ACOG Practice Bulletin 136 · GPC IMSS hemorragia uterina anormal (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Mujer de 48 años con IMC de 33 kg/m² que consulta por ciclos menstruales irregulares y sangrado uterino abundante en los últimos 6 meses. Niega dismenorrea progresiva, síntomas compresivos o uso de hormonales. Exploración física con especuloscopia sin lesiones cervicales; prueba de embarazo negativa, Hb 11.1 g/dL. Ultrasonido transvaginal: útero de tamaño normal con endometrio engrosado heterogéneo de 14 mm.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c011_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Dentro de la clasificación FIGO PALM-COEIN del sangrado uterino anormal, ¿qué categorías agrupa el acrónimo PALM frente a COEIN?",
                    "opciones": [
                        "PALM agrupa causas infecciosas y COEIN neoplásicas",
                        "PALM agrupa causas obstétricas y COEIN urológicas",
                        "PALM agrupa causas estructurales (Pólipo, Adenomiosis, Leiomioma, Malignidad/hiperplasia) y COEIN causas no estructurales",
                        "Ambos acrónimos se utilizan exclusivamente en posmenopausia"
                    ],
                    "correcta": 2,
                    "explicacion": "La clasificación FIGO PALM-COEIN ordena el sangrado uterino anormal en mujeres no embarazadas en edad reproductiva: PALM (Pólipo, Adenomiosis, Leiomioma, Malignidad e hiperplasia) son estructurales evaluables por imagen/histología; COEIN (Coagulopatía, Ovulatoria, Endometrial, Iatrogénica, No clasificada) son no estructurales.",
                    "descarte_distractores": [
                        "Las infecciones no integran el acrónimo PALM y las neoplasias están en M (Malignidad/hiperplasia) dentro de PALM.",
                        "PALM-COEIN aplica a mujeres no gestantes; todo sangrado en edad fértil excluye primero embarazo.",
                        "El sistema PALM-COEIN fue diseñado para edad reproductiva (aunque hiperplasia/malignidad también se evalúa en perimenopausia y posmenopausia)."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c011_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Dada su edad (48 años), obesidad y engrosamiento endometrial de 14 mm, ¿qué procedimiento diagnóstico es obligado antes de iniciar terapia hormonal empírica?",
                    "opciones": [
                        "Biopsia de endometrio para descartar hiperplasia con atipias o carcinoma endometrial",
                        "Histerectomía abdominal total directa sin biopsia previa",
                        "Medición seriada de progesterona en fase lútea solamente",
                        "Repetir el ultrasonido en 1 año sin toma de muestra"
                    ],
                    "correcta": 0,
                    "explicacion": "Toda mujer ≥ 45 años con sangrado uterino anormal (o < 45 años con factores de riesgo para exposición estrogénica sin oposición como obesidad/anovulación crónica) debe contar con toma de biopsia endometrial para descartar hiperplasia o cáncer endometrial antes de tratar médicamente (ACOG).",
                    "descarte_distractores": [
                        "Realizar histerectomía sin diagnóstico histológico previo puede subestadificar un cáncer endometrial.",
                        "La progesterona sérica no descarta neoplasia ni hiperplasia endometrial.",
                        "Vigilar un año un endometrio de 14 mm con sangrado anormal a los 48 años retrasa peligrosamente el diagnóstico oncológico."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c011_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "La biopsia descarta atipia o malignidad (reporta endometrio proliferativo anovulatorio). Sin contraindicaciones y sin deseo gestacional, ¿qué tratamiento médico ofrece mayor reducción del sangrado a largo plazo?",
                    "opciones": [
                        "Estrógenos conjugados sin oposición de progestágeno",
                        "Sistema intrauterino liberador de levonorgestrel (o anticonceptivos/progestágenos cíclicos como alternativa)",
                        "Ácido acetilsalicílico diario",
                        "Legrado hemostático mensual de repetición"
                    ],
                    "correcta": 1,
                    "explicacion": "Una vez descartada patología maligna en sangrado anovulatorio o endometrial, el sistema intrauterino liberador de levonorgestrel es el tratamiento médico más eficaz para reducir la pérdida menstrual y proteger el endometrio (alternativas: anticonceptivos combinados, progestágenos orales o ácido tranexámico durante los días de sangrado).",
                    "descarte_distractores": [
                        "Los estrógenos sin oposición progestacional estimulan el endometrio e incrementan el riesgo de hiperplasia y cáncer.",
                        "El ácido acetilsalicílico inhibe agregación plaquetaria y puede empeorar el sangrado menstrual.",
                        "El legrado no es un tratamiento de mantenimiento y conlleva riesgos anestésicos y de sinequias uterinas."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "cx-alto-rendimiento.json": [
        {
            "id": "enarm_cx_c008",
            "troncal": "cx",
            "subtema": "Cirugía general · Diverticulitis aguda y clasificación de Hinchey",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "WSES Guidelines for the management of acute colonic diverticulitis (2020) · GPC IMSS enfermedad diverticular (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/cx/",
            "etiquetas": ["urgencias"],
            "vineta": "Hombre de 59 años con obesidad y estreñimiento crónico. Acude por dolor continuo en fosa iliaca izquierda de 48 horas, fiebre de 38.4 °C y náusea. TA 122/76 mmHg, FC 96 lpm, dolor intenso a la palpación en cuadrante inferior izquierdo con defensa muscular localizada, sin irritación peritoneal generalizada; leucocitos 14,800/mm³.",
            "reactivos": [
                {
                    "id": "enarm_cx_c008_r1",
                    "enfoque": "estudio_inicial",
                    "pregunta": "¿Cuál es el estudio de imagen de elección para confirmar el diagnóstico y estadificar complicaciones (Hinchey)?",
                    "opciones": [
                        "Colonoscopia urgente en fase aguda",
                        "Enema baritado a doble contraste",
                        "Radiografía simple de tórax en decúbito",
                        "Tomografía computarizada de abdomen y pelvis con contraste intravenoso"
                    ],
                    "correcta": 3,
                    "explicacion": "La tomografía computarizada de abdomen y pelvis con contraste IV es el estándar diagnóstico de primera línea en sospecha de diverticulitis aguda: confirma engrosamiento mural e inflamación pericólica y clasifica complicaciones (absceso o perforación libre) según Hinchey modificada (WSES 2020).",
                    "descarte_distractores": [
                        "La colonoscopia en fase aguda aumenta el riesgo de perforación por insuflación; se difiere 6–8 semanas tras resolver el cuadro para descartar neoplasia.",
                        "El bario está contraindicado ante sospecha de perforación por riesgo de peritonitis química grave.",
                        "La radiografía simple tiene sensibilidad muy baja y no caracteriza abscesos ni flemón."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c008_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "La tomografía reporta diverticulitis de sigmoides con absceso pericólico bien delimitado de 5 cm (Hinchey Ib/II), sin aire libre difuso ni peritonitis. ¿Cuál es la conducta recomendada (WSES 2020)?",
                    "opciones": [
                        "Manejo exclusivamente ambulatorio sin antibióticos",
                        "Antibioticoterapia intravenosa de amplio espectro más drenaje percutáneo guiado por tomografía o ultrasonido",
                        "Colectomía total inmediata de urgencia",
                        "Colonoscopia descompresiva en las siguientes 6 horas"
                    ],
                    "correcta": 1,
                    "explicacion": "En abscesos diverticulares ≥ 3–4 cm (Hinchey Ib o II) en paciente estable sin peritonitis difusa, el tratamiento inicial de elección combina antibióticos IV contra flora entérica (gramnegativos y anaerobios) con drenaje percutáneo guiado por imagen, evitando cirugía de urgencia con estoma (WSES 2020).",
                    "descarte_distractores": [
                        "Los abscesos ≥ 4 cm tienen alta tasa de falla sin drenaje y requieren hospitalización con antibiótico IV.",
                        "La colectomía de urgencia en absceso drenable incrementa morbilidad y tasa de colostomía innecesaria.",
                        "La colonoscopia sigue contraindicada en el episodio agudo con absceso activo."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c008_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "En un escenario diferente con neumoperitoneo abundante y peritonitis purulenta o fecal generalizada (Hinchey III–IV), ¿cuál es el tratamiento indicado?",
                    "opciones": [
                        "Intervención quirúrgica de urgencia (resección sigmoidea, procedimiento de Hartmann o resección con anastomosis primaria según estabilidad y peritonitis) tras reanimación e inicio de antibióticos IV",
                        "Mantener drenaje percutáneo único por 14 días",
                        "Observación clínica con analgésicos opioides",
                        "Alta con dieta rica en fibra"
                    ],
                    "correcta": 0,
                    "explicacion": "La diverticulitis perforada con peritonitis generalizada purulenta o fecal (Hinchey III–IV) o choque séptico es una urgencia quirúrgica absoluta (WSES 2020): reanimación, antibióticos IV y cirugía urgente para control de foco.",
                    "descarte_distractores": [
                        "La peritonitis generalizada no se resuelve con catéter percutáneo y progresa a falla orgánica múltiple.",
                        "La observación ante peritonitis generalizada y neumoperitoneo aumenta la mortalidad de forma exponencial.",
                        "La dieta con fibra es medida preventiva tras la resolución, nunca tratamiento de peritonitis aguda."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_cx_c009",
            "troncal": "cx",
            "subtema": "Cirugía general · Hemorragia de tubo digestivo alto no variceal",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding (2021) · MINT Trial NEJM 2023 (umbral en IAM) · GPC IMSS hemorragia digestiva alta (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/cx/",
            "etiquetas": ["urgencias"],
            "vineta": "Hombre de 54 años con uso diario de naproxeno por lumbalgia en el último mes. Acude a urgencias por hematemesis en dos ocasiones y melena. TA 102/64 mmHg, FC 106 lpm, sin estigmas de hepatopatía crónica ni infarto cardiaco agudo. Hemoglobina de ingreso 8.2 g/dL, plaquetas 210,000/mm³, INR 1.0.",
            "reactivos": [
                {
                    "id": "enarm_cx_c009_r1",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Tras iniciar reanimación con cristaloides e inhibidor de bomba de protones IV, ¿en qué plazo está indicada la endoscopia digestiva alta?",
                    "opciones": [
                        "Diferirla hasta completar 7 días de tratamiento médico",
                        "Realizar solo serie esofagogastroduodenal con bario",
                        "Dentro de las primeras 24 horas posteriores a la reanimación y estabilización inicial (ACG 2021)",
                        "Realizar laparotomía exploradora antes de endoscopia"
                    ],
                    "correcta": 2,
                    "explicacion": "La guía ACG 2021 recomienda reanimación inmediata, estratificación con escala de Glasgow-Blatchford y realización de panendoscopia dentro de las primeras 24 horas del ingreso una vez estabilizado el paciente (no es necesario realizarla en < 6 h si está estable, pues no mejora mortalidad frente a ≤ 24 h).",
                    "descarte_distractores": [
                        "Esperar 7 días impide diagnosticar y aplicar terapia hemostática sobre lesiones de alto riesgo de resangrado.",
                        "Los estudios baritados no permiten hemostasia y dificultan una endoscopia subsecuente.",
                        "La cirugía de entrada se reserva para sangrado masivo incoercible tras falla endoscópica y/o angiográfica."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c009_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Con hemoglobina de 8.2 g/dL, estabilidad tras cristaloides y sin infarto agudo al miocardio, ¿cuál es el umbral transfusional recomendado?",
                    "opciones": [
                        "Estrategia restrictiva: transfundir concentrado eritrocitario cuando Hb < 7 g/dL (con excepción de cardiopatía isquémica aguda / infarto, donde el umbral se sitúa en < 10 g/dL según MINT 2023)",
                        "Transfundir de rutina hasta superar 12 g/dL de hemoglobina en todos los pacientes",
                        "Transfundir 4 unidades de plasma fresco congelado aunque el INR sea 1.0",
                        "No transfundir nunca aunque la hemoglobina baje de 5 g/dL"
                    ],
                    "correcta": 0,
                    "explicacion": "La estrategia transfusional restrictiva (umbral Hb < 7 g/dL en pacientes estables sin isquemia miocárdica aguda) reduce resangrado y mortalidad en hemorragia digestiva alta (ACG 2021); en pacientes con infarto agudo al miocardio el ensayo MINT (2023, fila 69) respalda umbral < 10 g/dL.",
                    "descarte_distractores": [
                        "Transfundir de forma liberal hasta > 10–12 g/dL en ausencia de isquemia miocárdica aumenta presión portal/esplácnica y riesgo de resangrado.",
                        "El plasma fresco congelado con INR normal (1.0) aporta volumen ineficaz y riesgo transfusional sin corregir coagulopatía inexistente.",
                        "Con Hb < 7 g/dL (o inestabilidad activa) sí está indicada la transfusión de concentrado eritrocitario."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c009_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "La endoscopia identifica úlcera duodenal de 1.2 cm con vaso visible no sangrante en el lecho (Forrest IIa). ¿Qué manejo endoscópico corresponde?",
                    "opciones": [
                        "Inyección única de adrenalina diluida sin segunda modalidad",
                        "No aplicar terapia endoscópica y solo iniciar dieta blanda",
                        "Aplicación de sucralfato en polvo sobre el vaso solamente",
                        "Terapia endoscópica combinada (inyección de adrenalina más clip mecánico o coagulación térmica, nunca adrenalina sola) seguida de IBP IV"
                    ],
                    "correcta": 3,
                    "explicacion": "Las lesiones de alto riesgo (Forrest Ia sangrado en chorro, Ib babeante y IIa vaso visible) requieren hemostasia endoscópica dual (método térmico o clip mecánico, o combinación con adrenalina; nunca monoterapia con adrenalina por alto riesgo de resangrado; ACG 2021) más IBP IV por 72 h.",
                    "descarte_distractores": [
                        "La inyección aislada de adrenalina tiene vasoconstricción transitoria y mayor tasa de resangrado que la terapia dual.",
                        "Un vaso visible (Forrest IIa) tiene ~40–50 % de riesgo de resangrado sin tratamiento endoscópico.",
                        "El sucralfato no oblitera un vaso arterial visible."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "ingles-medico.json": [
        {
            "id": "enarm_ingles_c007",
            "troncal": "gyo",
            "subtema": "Obstetricia · Severe preeclampsia & magnesium sulfate in renal impairment",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG Practice Bulletin 222: Gestational Hypertension and Preeclampsia (2020) · GPC IMSS preeclampsia (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "A 29-year-old woman at 35 weeks of gestation is admitted with severe preeclampsia (BP 168/108 mmHg, headache, visual scotomas). She receives a 4 g IV loading dose of magnesium sulfate. Two hours later, her serum creatinine returns at 1.6 mg/dL and urine output has dropped to 20 mL/h over the past 2 hours.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c007_r1",
                    "enfoque": "tratamiento",
                    "pregunta": "Because magnesium is cleared renally and she has elevated creatinine (> 1.1 mg/dL) and oliguria (< 30 mL/h), how should the magnesium sulfate regimen be adjusted (ACOG PB 222)?",
                    "opciones": [
                        "Keep the 4 g loading dose already given, then reduce maintenance to 1 g/h or discontinue infusion while monitoring patellar reflexes, respiratory rate ≥ 12/min and serum magnesium levels",
                        "Increase maintenance infusion to 3 g/h to prevent seizures more aggressively",
                        "Repeat a second 4 g loading bolus immediately",
                        "Switch immediately to continuous intravenous furosemide without monitoring reflexes"
                    ],
                    "correcta": 0,
                    "explicacion": "Conforme a ACOG PB 222 (2020) y la regla en GyO Assist v1.13 (fila 52), la dosis de impregnación no cambia, pero con creatinina > 1.1 mg/dL o diuresis < 30 mL/h se reduce el mantenimiento a 1 g/h o se suspende, vigilando reflejo patelar, FR ≥ 12 rpm y magnesio sérico para evitar toxicidad.",
                    "descarte_distractores": [
                        "Aumentar la infusión con falla renal y oliguria provoca acumulación rápida y toxicidad neuromuscular/respiratoria.",
                        "Un segundo bolo de carga en paciente oligúrica dispara concentraciones tóxicas de magnesio.",
                        "La furosemida sin vigilancia estrecha agrava la hipovolemia de la preeclampsia y no evita toxicidad ya acumulada."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_ingles_c007_r2",
                    "enfoque": "complicacion",
                    "pregunta": "Thirty minutes later, deep tendon reflexes are absent and respiratory rate is 9 breaths/min. What is the immediate antidote?",
                    "opciones": [
                        "Flumazenil 0.5 mg IV",
                        "Stop magnesium sulfate infusion immediately and give calcium gluconate 1 g IV (10 mL of 10 % solution) over 3–10 minutes",
                        "Naloxone 0.4 mg IV",
                        "Protamine sulfate IV"
                    ],
                    "correcta": 1,
                    "explicacion": "La pérdida de reflejos osteotendinosos seguida de depresión respiratoria indica intoxicación por sulfato de magnesio: suspender la infusión de inmediato, apoyar vía aérea/oxigenación y administrar gluconato de calcio 1 g IV (10 mL al 10 %) en 3–10 minutos.",
                    "descarte_distractores": [
                        "El flumazenil revierte benzodiacepinas, sin efecto sobre el bloqueo neuromuscular por magnesio.",
                        "La naloxona es antagonista opioide, no de hipermagnesemia.",
                        "La protamina neutraliza heparina no fraccionada."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_ingles_c008",
            "troncal": "pedi",
            "subtema": "Infectología · Pediatric giardiasis vs amebiasis metronidazole dosing",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "AAP Red Book: Giardiasis & Amebiasis (2024) · GPC IMSS infecciones intestinales parasitarias (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "A 6-year-old boy weighing 20 kg presents with a 3-week history of foul-smelling greasy diarrhea, abdominal bloating, flatulence and poor weight gain without fever or bloody stools. Stool examination identifies trophozoites and cysts of Giardia duodenalis.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c008_r1",
                    "enfoque": "tratamiento",
                    "pregunta": "According to AAP Red Book (2024) pediatric dosing, which metronidazole regimen is appropriate for giardiasis in this 20 kg child?",
                    "opciones": [
                        "Metronidazole 750 mg every 8 hours for 14 days",
                        "Metronidazole single oral dose of 5 mg/kg",
                        "Metronidazole 15 mg/kg/day divided every 8 hours (max 250 mg/dose) for 5–7 days",
                        "Oral ciprofloxacin for 10 days"
                    ],
                    "correcta": 2,
                    "explicacion": "Para giardiasis pediátrica, Red Book 2024 (implementado en Pedi Assist v1.17, fila 67) indica metronidazol 15 mg/kg/día dividido cada 8 h (máximo 250 mg por dosis; en 20 kg = 300 mg/día = 100 mg c/8 h) durante 5–7 días.",
                    "descarte_distractores": [
                        "La dosis de hasta 750 mg/dosis corresponde al tope de amibiasis invasiva en niños mayores/adultos, excesiva para giardiasis en 20 kg.",
                        "Una dosis única de 5 mg/kg es subterapéutica para erradicar Giardia.",
                        "Las fluoroquinolonas no son tratamiento de primera línea en giardiasis ni en pediatría."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_ingles_c008_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "If this 20 kg child instead had invasive intestinal amebiasis (dysentery with hematophagous Entamoeba histolytica trophozoites), how does the metronidazole regimen change (Red Book 2024)?",
                    "opciones": [
                        "Lower the dose to 5 mg/kg/day for 3 days",
                        "Keep the exact same 15 mg/kg/day for 5 days without a luminal agent",
                        "Use topical oral nystatin only",
                        "Increase metronidazole to 35–50 mg/kg/day divided every 8 hours (max 750 mg/dose) for 7–10 days, followed by a luminal amebicide"
                    ],
                    "correcta": 3,
                    "explicacion": "En amibiasis invasiva (Red Book 2024, fila 67), la dosis tisular de metronidazol es mayor: 35–50 mg/kg/día dividida cada 8 h (máximo 750 mg/dosis) por 7–10 días, siempre seguida de un agente luminal (p. ej., paromomicina o yodoquinol) para erradicar quistes.",
                    "descarte_distractores": [
                        "Reducir la dosis falla en erradicar trofozoítos tisulares y favorece absceso hepático.",
                        "La dosis baja de giardiasis (15 mg/kg/día) es insuficiente para amibiasis invasiva y omitir el amebicida luminal deja quistes.",
                        "La nistatina es antifúngica y no tiene actividad frente a protozoarios."
                    ],
                    "dificultad": "dificil"
                }
            ]
        }
    ]
}

# Verificar invariantemente las cuentas del lote (+40 reactivos, 12/20/8 F/M/D, [10,10,10,10] A/B/C/D)
n_casos = 0
n_r = 0
dif = {"facil": 0, "media": 0, "dificil": 0}
corr = [0, 0, 0, 0]
for fn, casos in NUEVOS_CASOS.items():
    for c in casos:
        n_casos += 1
        assert len(c["vineta"]) >= 80, c["id"]
        for r in c["reactivos"]:
            n_r += 1
            dif[r["dificultad"]] += 1
            corr[r["correcta"]] += 1
            assert len(r["opciones"]) == 4 and len(set(o.strip().lower() for o in r["opciones"])) == 4, r["id"]
            assert len(r["explicacion"]) >= 20, r["id"]
            assert len(r["descarte_distractores"]) == 3 and all(len(d) >= 8 for d in r["descarte_distractores"]), r["id"]
assert n_casos == 14 and n_r == 40, (n_casos, n_r)
assert dif == {"facil": 12, "media": 20, "dificil": 8}, dif
assert corr == [10, 10, 10, 10], corr

# 1) Actualizar los 5 bancos JSON en borrador
tot_casos = 0
tot_r = 0
tot_dif = {"facil": 0, "media": 0, "dificil": 0}
tot_corr = [0, 0, 0, 0]
for fn in ["mi-alto-rendimiento.json", "pedi-alto-rendimiento.json", "gyo-alto-rendimiento.json", "cx-alto-rendimiento.json", "ingles-medico.json"]:
    p = DATA / fn
    raw = rd(str(p))
    d = json.loads(raw)
    existing_ids = {c["id"] for c in d["casos_seriados"]}
    for nc in NUEVOS_CASOS[fn]:
        assert nc["id"] not in existing_ids, f"Duplicado: {nc['id']}"
        d["casos_seriados"].append(nc)
    assert d["estado"] == "borrador" and d["aprobado"] is None and d["schema_version"] == "1.1"
    for c in d["casos_seriados"]:
        tot_casos += 1
        for r in c["reactivos"]:
            tot_r += 1
            tot_dif[r["dificultad"]] += 1
            tot_corr[r["correcta"]] += 1
    out = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
    wr(str(p), eol(raw, out))

assert tot_casos == 52 and tot_r == 160, (tot_casos, tot_r)
assert tot_dif == {"facil": 48, "media": 80, "dificil": 32}, tot_dif
assert tot_corr == [40, 40, 40, 40], tot_corr

# 2) Actualizar apps/enarm/index.html -> v1.8 (69 pruebas)
h_path = APP / "index.html"
h_raw = rd(str(h_path))
h = h_raw.replace("\r\n", "\n")
h = rep(h, '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.7</span></h1>', '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.8</span></h1>')
h = rep(h, '<h4>Autodiagnóstico (68 pruebas)</h4>', '<h4>Autodiagnóstico (69 pruebas)</h4>')
h = rep(h, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (68)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (69)</button>')
h = rep(h, '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.7</span> · Parte de Resident Assist.</b></p>', '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.8</span> · Parte de Resident Assist.</b></p>')
h = rep(h, '<div class="app-foot">ENARM Assist v1.7 · Offline · Contenido en borrador</div>', '<div class="app-foot">ENARM Assist v1.8 · Offline · Contenido en borrador</div>')
h = rep(h, 'const ENARM_CFG = { id: "enarm", version: "1.7", cacheName: "enarm-v1.7", prefix: "ra_v1_enarm_", tests: 68,', 'const ENARM_CFG = { id: "enarm", version: "1.8", cacheName: "enarm-v1.8", prefix: "ra_v1_enarm_", tests: 69,')

h = rep(
    h,
    '        await t("65. Bancos v1.7: los 120 reactivos tienen dificultad calibrada 30/50/20 (36/60/24)", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 120 && d.sin_etiqueta === 0 && d.facil === 36 && d.media === 60 && d.dificil === 24;\n'
    '        });',
    '        await t("65. Bancos v1.8: los 160 reactivos tienen dificultad calibrada 30/50/20 (48/80/32)", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 160 && d.sin_etiqueta === 0 && d.facil === 48 && d.media === 80 && d.dificil === 32;\n'
    '        });',
)

h = rep(
    h,
    '        await t("67. Bancos v1.7: 38 casos en borrador sin sesgo de letra (30/30/30/30) y anclas clínicas", () => {\n'
    '          if (!S.D) return false;\n'
    '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
    '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
    '          const hk = S.D.rx.enarm_mi_c008_r2, ana = S.D.rx.enarm_pedi_c008_r2, hpp = S.D.rx.enarm_gyo_c006_r1;\n'
    '          return S.D.casos.length === 38 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "30/30/30/30" &&\n'
    '            !!hk && /30 mL IV en 10 minutos/.test(hk.r.opciones[hk.r.correcta]) &&\n'
    '            !!ana && /0\\.3 mg/.test(ana.r.opciones[ana.r.correcta]) && /0\\.5 mg/.test(ana.r.opciones[ana.r.correcta]) &&\n'
    '            !!hpp && /300 mL/.test(hpp.r.opciones[hpp.r.correcta]);\n'
    '        });',
    '        await t("67. Bancos v1.7: anclas clínicas de hiperkalemia, anafilaxia pediátrica y HPP OMS 2025", () => {\n'
    '          if (!S.D) return false;\n'
    '          const hk = S.D.rx.enarm_mi_c008_r2, ana = S.D.rx.enarm_pedi_c008_r2, hpp = S.D.rx.enarm_gyo_c006_r1;\n'
    '          return S.D.casos.length >= 38 && SCH.sesgoCorrectas(S.D.bancos).sesgo === false &&\n'
    '            !!hk && /30 mL IV en 10 minutos/.test(hk.r.opciones[hk.r.correcta]) &&\n'
    '            !!ana && /0\\.3 mg/.test(ana.r.opciones[ana.r.correcta]) && /0\\.5 mg/.test(ana.r.opciones[ana.r.correcta]) &&\n'
    '            !!hpp && /300 mL/.test(hpp.r.opciones[hpp.r.correcta]);\n'
    '        });',
)

TEST_68_69 = (
    '        await t("68. Bancos v1.8: 52 casos en borrador sin sesgo de letra (40/40/40/40) y anclas clínicas", () => {\n'
    '          if (!S.D) return false;\n'
    '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
    '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
    '          const na = S.D.rx.enarm_mi_c010_r2, asma = S.D.rx.enarm_pedi_c010_r2, lab = S.D.rx.enarm_gyo_c009_r2;\n'
    '          return S.D.casos.length === 52 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "40/40/40/40" &&\n'
    '            !!na && /150 mL IV en 20 minutos/.test(na.r.opciones[na.r.correcta]) &&\n'
    '            !!asma && /40 mg/.test(asma.r.opciones[asma.r.correcta]) &&\n'
    '            !!lab && /300 mg/.test(lab.r.opciones[lab.r.correcta]);\n'
    '        });\n'
    '        await t("69. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {'
)

h = rep(
    h,
    '        await t("68. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {',
    TEST_68_69,
)
wr(str(h_path), eol(h_raw, h))

# 3) Actualizar apps/enarm/sw.js -> enarm-v1.8
sw_path = APP / "sw.js"
sw_raw = rd(str(sw_path))
sw = rep(sw_raw.replace("\r\n", "\n"), 'const CACHE_NAME = "enarm-v1.7";', 'const CACHE_NAME = "enarm-v1.8";')
wr(str(sw_path), eol(sw_raw, sw))

print("OK ENARM v1.8 parcheada:", tot_casos, "casos,", tot_r, "reactivos, F/M/D:", tot_dif, "A/B/C/D:", tot_corr)
