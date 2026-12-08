"""Parche ENARM Assist v1.9 -> v1.10: amplía banco en borrador de 200 a 240 reactivos (+40, 14 casos, F/M/D 72/120/48)."""
import json
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

APP = Path(ROOT) / "apps" / "enarm"
DATA = APP / "data"

NUEVOS_CASOS = {
    "mi-alto-rendimiento.json": [
        {
            "id": "enarm_mi_c018",
            "troncal": "mi",
            "subtema": "Nefrología · Enfermedad renal crónica y nefroprotección",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "KDIGO Clinical Practice Guideline for CKD Evaluation and Management (2024) · GPC IMSS enfermedad renal crónica (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Hombre de 63 años con diabetes tipo 2 e hipertensión arterial crónica. En dos mediciones separadas por más de 3 meses presenta tasa de filtración glomerular estimada (CKD-EPI) de 26 mL/min/1.73 m² y relación albúmina/creatinina urinaria (RAC) de 420 mg/g. Toma actualmente metformina 850 mg cada 12 horas, losartán 50 mg al día y atorvastatina 40 mg al día.",
            "reactivos": [
                {
                    "id": "enarm_mi_c018_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "De acuerdo con la clasificación KDIGO 2024 por tasa de filtración glomerular y albuminuria, ¿cómo se estadifica este paciente?",
                    "opciones": [
                        "Estadio G4 A3 (riesgo muy alto de progresión y cardiovascular)",
                        "Estadio G2 A1 (función renal normal con albuminuria fisiológica)",
                        "Estadio G3a A2 (descenso leve a moderado con albuminuria moderada)",
                        "Lesión renal aguda reversible por falta de criterios de cronicidad"
                    ],
                    "correcta": 0,
                    "explicacion": "Una TFGe de 15–29 mL/min/1.73 m² durante > 3 meses corresponde a estadio G4, y una RAC > 300 mg/g corresponde a albuminuria gravemente aumentada A3 (KDIGO 2024).",
                    "descarte_distractores": [
                        "G2 A1 exige TFGe 60–89 y RAC < 30 mg/g.",
                        "G3a A2 equivale a TFGe 45–59 y RAC 30–300 mg/g.",
                        "La persistencia documentada por > 3 meses confirma enfermedad renal crónica, no lesión aguda."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c018_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Qué ajuste inmediato de su tratamiento antidiabético y nefroprotector está indicado con TFGe de 26 mL/min/1.73 m² (KDIGO 2024)?",
                    "opciones": [
                        "Duplicar la dosis de metformina a 3,000 mg/día y suspender el losartán",
                        "Suspender metformina por TFGe < 30 mL/min/1.73 m² (riesgo de acidosis láctica), mantener ARA-II (losartán) si potasio y Cr estables y añadir iSGLT2 si fue iniciado antes o valorar esquema renal seguro",
                        "Suspender tanto metformina como ARA-II y reemplazar con glibenclamida",
                        "Iniciar AINE horario para disminuir la proteinuria"
                    ],
                    "correcta": 1,
                    "explicacion": "La metformina está contraindicada cuando la TFGe cae por debajo de 30 mL/min/1.73 m² por riesgo de acidosis láctica (y se limita a ≤ 1,000 mg/día entre 30–44 mL/min). El bloqueo del SRA (IECA o ARA-II) e iSGLT2 reducen la progresión renal y albuminuria A3 vigilando K+ y elevación aceptable < 30 % de creatinina.",
                    "descarte_distractores": [
                        "Incrementar metformina en estadio G4 expone a acidosis láctica grave y suspender el ARA-II quita nefroprotección.",
                        "La glibenclamida tiene metabolitos activos de eliminación renal que causan hipoglucemia grave prolongada en ERC G4.",
                        "Los AINE son nefrotóxicos y aceleran la caída de la TFG."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c018_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Respecto al ajuste renal de estatinas en prevención cardiovascular con TFGe de 26 mL/min/1.73 m² (< 30 mL/min), ¿qué ajuste es correcto según ficha técnica y consenso (DECISIONES-MEDICO filas 17 y 29)?",
                    "opciones": [
                        "Subir atorvastatina a 80 mg/día obligatoriamente",
                        "Cambiar a rosuvastatina 40 mg/día porque casi no requiere ajuste renal",
                        "Ajustar atorvastatina a tope de 20 mg/día con TFGe < 30 mL/min (o si fuera rosuvastatina, tope 10 mg/día con TFGe < 60 y contraindicación con TFGe < 30)",
                        "Suspender cualquier estatina en pacientes con TFGe < 45"
                    ],
                    "correcta": 2,
                    "explicacion": "Conforme a los candados de seguridad renal en MG/MI Assist (filas 17 y 29): con TFGe < 30 mL/min, atorvastatina debe ajustarse (referencia 20 mg/día) y rosuvastatina tiene tope de 10 mg/día con TFGe < 60 y está contraindicada/evitada con TFGe < 30 por acumulación y miotoxicidad.",
                    "descarte_distractores": [
                        "Atorvastatina 80 mg/día sin ajuste en TFGe < 30 incrementa riesgo de toxicidad muscular enERC avanzada no dializada.",
                        "Rosuvastatina 40 mg en TFGe < 30 está contraindicada por alto riesgo de rabdomiólisis e insuficiencia renal agravada.",
                        "KDIGO recomienda mantener estatinas ajustadas en ERC ≥ 50 años no dializada por alto riesgo cardiovascular."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c019",
            "troncal": "mi",
            "subtema": "Infectología · Dengue con signos de alarma y dengue grave",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "OMS/OPS Directrices para el diagnóstico clínico y el tratamiento del dengue (2022) · GPC SSA dengue (clave y año POR PRECISAR)",
            "nom_ref": "NOM-032-SSA2-2014",
            "enlace_assist": "/apps/mg/",
            "etiquetas": ["urgencias", "gpc_nom", "salud_publica"],
            "vineta": "Mujer de 28 años residente de zona endémica en temporada de lluvias. Inició hace 5 días con fiebre de 39 °C, cefalea retroocular y mialgias intensas. Al ceder la fiebre hoy acude por dolor abdominal intenso y continuo, vómitos persistentes en cuatro ocasiones, epistaxis leve y letargo. Exploración: TA 102/70 mmHg, FC 108 lpm, hematocrito 49 % (previo 39 %) y plaquetas 38,000/mm³.",
            "reactivos": [
                {
                    "id": "enarm_mi_c019_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por presentar defervescencia acompañada de dolor abdominal intenso, vómitos persistentes, sangrado de mucosas, letargo y hemoconcentración (> 20 %), ¿cómo se clasifica este caso según OMS/OPS?",
                    "opciones": [
                        "Dengue sin signos de alarma para manejo ambulatorio en casa",
                        "Chikungunya crónica no complicada",
                        "Fiebre tifoidea en fase de convalecencia",
                        "Dengue con signos de alarma (fase crítica de fuga plasmática)"
                    ],
                    "correcta": 3,
                    "explicacion": "La fase crítica del dengue suele iniciar justo al caer la fiebre (días 3–7); dolor abdominal intenso/continuo, vómitos persistentes, acumulación de líquidos, sangrado de mucosas, letargo/irritabilidad y aumento del hematocrito con caída rápida de plaquetas definen dengue con signos de alarma y exigen hospitalización.",
                    "descarte_distractores": [
                        "Los signos de alarma y hemoconcentración contraindican el egreso a domicilio por riesgo inminente de choque.",
                        "Chikungunya predomina por poliartralgias simétricas incapacitantes sin este patrón típico de hemoconcentración y fuga capilar al defervescer.",
                        "La fiebre tifoidea cursa con fiebre escalonada continua y bradicardia relativa, sin defervescencia crítica con caída plaquetaria brusca."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c019_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Qué esquema de hidratación intravenosa y qué fármaco analgésico-antipirético están indicados al hospitalizar a esta paciente?",
                    "opciones": [
                        "Cristaloides isotónicos IV titulados (Ringer lactato o NaCl 0.9 % en cargas vigilando hematocrito y diuresis) y paracetamol como único analgésico; evitar estrictamente AINE y ácido acetilsalicílico",
                        "Metamizol + ketorolaco + diclofenaco IM para controlar el dolor abdominal y mialgias",
                        "Transfusión profiláctica urgente de concentrados plaquetarios aunque no tenga hemorragia grave",
                        "Soluciones hipotónicas glucosadas sin NaCl más prednisona IV"
                    ],
                    "correcta": 0,
                    "explicacion": "En dengue con signos de alarma, la base del tratamiento es reposición juiciosa con cristaloides isotónicos (p. ej., 10 mL/kg en 1 h según respuesta/hematocrito, luego descenso gradual) y paracetamol; los AINE/AAS están contraindicados por riesgo de hemorragia grave y lesión hepática/gástrica.",
                    "descarte_distractores": [
                        "Los AINE y la aspirina agravan disfunción plaquetaria y riesgo de sangrado digestivo masivo en dengue.",
                        "La transfusión profiláctica de plaquetas sin sangrado activo mayor aumenta sobrecarga hídrica y no reduce el sangrado.",
                        "Las soluciones hipotónicas empeoran la fuga intravascular y los corticoides no tienen beneficio en choque por dengue."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c019_r3",
                    "enfoque": "diagnostico",
                    "pregunta": "Si la paciente se encontraba en el día 5 desde el inicio de los síntomas al momento de acudir, ¿qué prueba de laboratorio confirma específicamente el diagnóstico en fase ≥ 5–6 días frente a la fase aguda temprana (días 1–5)?",
                    "opciones": [
                        "Únicamente antígeno NS1 después del día 10 de enfermedad",
                        "Serología IgM específica contra dengue (ELISA), que suele hacerse detectable a partir del día 5–6 (en los días 1–5 se prefiere NS1 o RT-PCR)",
                        "Hemocultivo en agar sangre después de 7 días",
                        "Prueba de Rosa de Bengala"
                    ],
                    "correcta": 1,
                    "explicacion": "Durante los primeros 5 días de viremia (días 1–5) el diagnóstico directo se realiza mediante RT-PCR o antígeno NS1; a partir del día 5–6 desciende NS1/viremia y aparece la IgM por ELISA (alcanzando pico hacia las 2 semanas).",
                    "descarte_distractores": [
                        "Después del día 5–7 la sensibilidad de NS1 cae drásticamente, siendo negativo hacia el día 10.",
                        "El dengue es un flavivirus y no crece en hemocultivos bacterianos convencionales.",
                        "Rosa de Bengala es prueba de tamizaje para brucelosis."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c020",
            "troncal": "mi",
            "subtema": "Reumatología · Lupus eritematoso sistémico y nefritis lúpica",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "EULAR/ACR Classification Criteria for SLE (2019) · KDIGO Lupus Nephritis Guideline (2024)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Mujer de 25 años con cuadro de 4 meses de poliartralgias simétricas en manos y muñecas, úlceras orales indoloras, alopecia no cicatricial, eritema malar fotosensible que respeta surcos nasogenianos y edema palpebral reciente. Laboratorios: Hb 10.6 g/dL, linfocitos 780/mm³, C3 y C4 disminuidos, creatinina 1.3 mg/dL, EGO con proteinuria 2.4 g/24 h y cilindros eritrocitarios.",
            "reactivos": [
                {
                    "id": "enarm_mi_c020_r1",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Según los criterios de clasificación EULAR/ACR 2019 para lupus eritematoso sistémico, ¿qué prueba inmunológica constituye el criterio obligatorio de entrada (tamizaje inicial)?",
                    "opciones": [
                        "Factor reumatoide positivo en título ≥ 1:40",
                        "Anticuerpos anticitoplasma de neutrófilos (c-ANCA / PR3)",
                        "Anticuerpos antinucleares (ANA) positivos a título ≥ 1:80 (inmunofluorescencia en células HEp-2)",
                        "Crioglobulinas séricas totales"
                    ],
                    "correcta": 2,
                    "explicacion": "Los criterios EULAR/ACR 2019 requieren ANA ≥ 1:80 en al menos una ocasión como criterio obligatorio de entrada (sensibilidad ~98 %), antes de sumar dominios clínicos e inmunológicos (anti-dsDNA, anti-Sm, hipocomplementemia).",
                    "descarte_distractores": [
                        "El factor reumatoide puede ser positivo de forma inespecífica en LES pero no es el criterio de entrada.",
                        "Los ANCA caracterizan vasculitis de pequeño vaso (granulomatosis con poliangeítis, poliangeítis microscópica).",
                        "Las crioglobulinas no son criterio de entrada ni tamizaje de LES."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c020_r2",
                    "enfoque": "estandar_oro",
                    "pregunta": "En esta paciente con proteinuria de 2.4 g/24 h, creatinina elevada y sedimento activo (cilindros eritrocitarios), ¿qué procedimiento es indispensable para definir la clase histológica y guiar la inmunosupresión?",
                    "opciones": [
                        "Ultrasonido renal Doppler como único estudio suficiente",
                        "Cistoscopia diagnóstica con biopsia vesical",
                        "Medición seriada de ácido úrico en orina de 24 h",
                        "Biopsia renal percutánea guiada por ultrasonido para clasificar nefritis lúpica (ISN/RPS)"
                    ],
                    "correcta": 3,
                    "explicacion": "Ante sospecha de nefritis lúpica activa (proteinuria ≥ 0.5 g/día o sedimento activo con deterioro renal), la biopsia renal es el estándar de oro para determinar clase histológica (especialmente clases proliferativas III/IV frente a V membranosa), índices de actividad/cronicidad y elegir esquema de inducción.",
                    "descarte_distractores": [
                        "El ultrasonido evalúa anatomía y descarta obstrucción previa a biopsia, pero no distingue clases III, IV o V.",
                        "La cistoscopia evalúa vejiga, no glomérulos.",
                        "La uricosuria no tiene relación diagnóstica con nefritis lúpica."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c020_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Salvo contraindicación retiniana o toxicidad, ¿qué fármaco modificador debe indicarse como tratamiento de base a largo plazo en TODO paciente con LES (incluida nefritis lúpica) para reducir brotes y daño orgánico (EULAR 2023 / KDIGO 2024)?",
                    "opciones": [
                        "Hidroxicloroquina (máx. 5 mg/kg/día por peso real, con vigilancia oftalmológica periódica)",
                        "Prednisona a dosis ≥ 40 mg/día de manera indefinida toda la vida",
                        "AINE continuos en nefritis lúpica clase IV",
                        "Metotrexato como monoterapia en nefritis proliferativa grave"
                    ],
                    "correcta": 0,
                    "explicacion": "La hidroxicloroquina es piedra angular en todo paciente con LES (disminuye brotes, trombosis, progresión de daño renal y mortalidad; dosis ≤ 5 mg/kg peso real para minimizar retinopatía). En nefritis proliferativa activa se combina además inducción con glucocorticoide + micofenolato mofetilo o ciclofosfamida.",
                    "descarte_distractores": [
                        "Las dosis altas crónicas de prednisona causan daño acumulativo grave y se busca reducirlas rápido tras la inducción.",
                        "Los AINE deterioran la perfusión renal en glomerulonefritis activa.",
                        "El metotrexato es útil en manifestaciones articulares/cutáneas leves, insuficiente para nefritis proliferativa grave."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c021",
            "troncal": "mi",
            "subtema": "Neurología · Estatus epiléptico convulsivo en adultos",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "American Epilepsy Society (AES) Evidence-Based Guideline for Status Epilepticus (2016) · GPC IMSS estado epiléptico (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/urg/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Hombre de 39 años sin antecedentes médicos conocidos que es ingresado por ambulancia tras presentar tres crisis convulsivas tónico-clónicas generalizadas continuas durante los últimos 12 minutos sin recuperar el estado de alerta entre ellas. TA 154/92 mmHg, FC 124 lpm, SpO2 90 % con puntas nasales, glucometría capilar urgente en 96 mg/dL.",
            "reactivos": [
                {
                    "id": "enarm_mi_c021_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Qué umbral de tiempo define operacionalmente el estatus epiléptico convulsivo generalizado para iniciar tratamiento anticonvulsivante de emergencia?",
                    "opciones": [
                        "Crisis única autolimitada de 90 segundos con recuperación inmediata",
                        "Actividad convulsiva continua ≥ 5 minutos, o dos o más crisis sin recuperación completa de conciencia entre ellas",
                        "Únicamente después de completar 60 minutos continuos de convulsiones",
                        "Solo tras obtener electroencefalograma de 24 horas"
                    ],
                    "correcta": 1,
                    "explicacion": "La ILAE y AES definen operativamente el estatus epiléptico convulsivo a los ≥ 5 minutos de crisis continua (o crisis repetidas sin recuperación interictal de conciencia), momento en el que el cese espontáneo es improbable y se exige terapia farmacológica inmediata.",
                    "descarte_distractores": [
                        "Una crisis aislada de 90 segundos con recuperación neurológica completa no es estatus epiléptico.",
                        "Esperar 60 minutos permite daño excitotóxico irreversible y refractariedad farmacológica.",
                        "Nunca se debe retrasar el manejo agudo esperando EEG en estatus convulsivo clínicamente evidente."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c021_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Asegurada la vía aérea, oxigenación y confirmada normoglucemia (96 mg/dL), ¿cuál es el tratamiento farmacológico de PRIMERA LÍNEA en la fase inicial (min 5–20)?",
                    "opciones": [
                        "Fenitoína intravenosa en bolo rápido sin benzodiacepina previa",
                        "Carbamazepina por sonda nasogástrica",
                        "Benzodiacepina parenteral a dosis adecuada (lorazepam IV, diazepam IV o midazolam IM si no hay acceso venoso)",
                        "Manitol al 20 % en bolo único"
                    ],
                    "correcta": 2,
                    "explicacion": "Las benzodiacepinas son la primera línea obligatoria (midazolam 10 mg IM en > 40 kg si no hay vía venosa, lorazepam 0.1 mg/kg hasta 4 mg IV, o diazepam 0.15–0.2 mg/kg hasta 10 mg IV, repetibles una vez si persiste).",
                    "descarte_distractores": [
                        "La fenitoína/levetiracetam/valproato corresponden a segunda línea si la crisis persiste tras benzodiacepinas (además requieren tiempo de infusión).",
                        "La vía enteral no es apropiada en estatus convulsivo agudo.",
                        "El manitol trata edema cerebral/herniación, no detiene descargas epileptiformes."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c021_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Si tras dos dosis adecuadas de benzodiacepina el paciente continúa convulsionando en el minuto 22 (estatus establecido), ¿qué opciones son válidas y equivalentes de SEGUNDA LÍNEA según el estudio ESETT / guías AES?",
                    "opciones": [
                        "Esperar 30 minutos adicionales antes de escalar medicación",
                        "Administrar otra serie de cuatro dosis consecutivas de diazepam hasta apnea",
                        "Suspender fármacos antiepilépticos y realizar punción lumbar antes de controlar la crisis",
                        "Levetiracetam IV, ácido valproico IV o fosfenitoína/fenitoína IV (eficacia similar ~45–47 %)"
                    ],
                    "correcta": 3,
                    "explicacion": "El ensayo clínico ESETT demostró eficacia equivalente (~45–47 %) entre levetiracetam (60 mg/kg, máx. 4,500 mg IV), valproato (40 mg/kg, máx. 3,000 mg IV) y fosfenitoína (20 mg PE/kg, máx. 1,500 mg IV); fenitoína IV suele usarse cuando no hay fosfenitoína en México. Si persiste > 40 min (refractario), se procede a infusión anestésica (midazolam, propofol o ketamina) con intubación.",
                    "descarte_distractores": [
                        "Demorar la segunda línea consolida la pérdida de receptores GABA y resistencia al tratamiento.",
                        "Acumular > 2 dosis de benzodiacepina incrementa depresión respiratoria e hipotensión sin mejorar control.",
                        "Controlar la actividad convulsiva y estabilizar vía aérea precede siempre a la punción lumbar."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "pedi-alto-rendimiento.json": [
        {
            "id": "enarm_pedi_c015",
            "troncal": "pedi",
            "subtema": "Infectología pediátrica · Neumonía adquirida en la comunidad (NAC)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "PIDS/IDSA Pediatric Community-Acquired Pneumonia Guideline (2011) · GPC IMSS neumonía adquirida en la comunidad en niños (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["gpc_nom", "urgencias"],
            "vineta": "Preescolar de 4 años (16 kg) con esquema de vacunación completo que consulta por fiebre de 39 °C de 3 días de evolución, tos húmeda y taquipnea leve. A la exploración: FC 118 lpm, FR 44 rpm (taquipnea para su edad ≥ 40 rpm), SpO2 94 % aire ambiente, sin tiraje intercostal grave ni cianosis; estertores crepitantes y disminución del murmullo vesicular en base pulmonar derecha; tolera adecuadamente la vía oral.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c015_r1",
                    "enfoque": "tratamiento",
                    "pregunta": "En un preescolar inmunizado con sospecha de NAC bacteriana no complicada apto para manejo ambulatorio, ¿cuál es el agente bacteriano típico más frecuente y el antibiótico oral de primera elección (PIDS/IDSA)?",
                    "opciones": [
                        "Streptococcus pneumoniae; amoxicilina VO a dosis alta de 90 mg/kg/día (en dos o tres tomas) durante 5–7 días",
                        "Staphylococcus aureus resistente a meticilina; linezolid oral de inicio ambulatorio",
                        "Pseudomonas aeruginosa; ciprofloxacino VO como primera línea",
                        "Mycoplasma pneumoniae; amikacina IM ambulatoria en todos los menores de 5 años"
                    ],
                    "correcta": 0,
                    "explicacion": "S. pneumoniae continúa siendo el patógeno bacteriano típico predominante en NAC infantil > 3 meses. La dosis alta de amoxicilina (90 mg/kg/día, tope habitual adulto según peso) supera resistencias relativas de neumococo y es primera línea ambulatoria.",
                    "descarte_distractores": [
                        "SARM es causa infrecuente de NAC ambulatoria simple; se sospecha en neumonía necrosante/empiema grave.",
                        "Pseudomonas no causa NAC habitual en niños inmunocompetentes y ciprofloxacino no es primera línea.",
                        "En < 5 años predominan virus y neumococo, no Mycoplasma (que aumenta en escolares/adolescentes) y la amikacina es nefrotóxica/ototóxica sin cobertura adecuada para neumococo."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c015_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "En este niño con cuadro clínico claro y manejo ambulatorio estable (SpO2 94 % y sin dificultad respiratoria grave), ¿qué conducta respecto a radiografía de tórax y hemocultivos recomienda IDSA/GPC?",
                    "opciones": [
                        "Tomar hemocultivo y tomografía contrastada de tórax en todos los casos ambulatorios",
                        "No se requieren radiografía de tórax ni hemocultivos de rutina en NAC no complicada de manejo ambulatorio (reservar radiografía para duda diagnóstica, hipoxemia, falla terapéutica o ingreso)",
                        "Solicitar aspirado traqueal invasivo obligatorio antes de iniciar amoxicilina",
                        "Realizar broncoscopia diagnóstica previa al tratamiento"
                    ],
                    "correcta": 1,
                    "explicacion": "En niños previamente sanos con NAC leve manejada ambulatoriamente y buena respuesta clínica, la radiografía de tórax y los hemocultivos no modifican el desenlace ni son obligatorios de rutina; se reservan para casos graves, hospitalizados, hipoxemia o falta de mejoría en 48–72 h.",
                    "descarte_distractores": [
                        "La TC y hemocultivos rutinarios en cuadros leves añaden radiación y costos con mínimo rendimiento (< 2 % bacteriemia ambulatoria).",
                        "Los procedimientos invasivos de vía aérea se reservan para UCI o huéspedes inmunocomprometidos graves.",
                        "La broncoscopia no tiene cabida en NAC ambulatoria típica."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c015_r3",
                    "enfoque": "diagnostico",
                    "pregunta": "Si 48 horas después el paciente regresa con SpO2 < 90 %, tiraje grave, rechazo a la vía oral y matidez extensa en hemitórax derecho con radiografía que muestra derrame pleural paraneumónico, ¿qué criterio y acción proceden?",
                    "opciones": [
                        "Agregar jarabe antitusígeno con codeína y citar en 1 semana",
                        "Suspender antibióticos por considerar probable etiología viral tardía",
                        "Hospitalización inmediata, oxígeno suplementario, antibiótico IV (ampicilina/ceftriaxona; añadir cobertura antiestafilocócica si sospecha de empiema grave) y ultrasonido pleural para valorar drenaje",
                        "Indicar nebulizaciones con esteroide inhalado en casa únicamente"
                    ],
                    "correcta": 2,
                    "explicacion": "La presencia de hipoxemia (< 90–92 %), dificultad respiratoria moderada-grave, intolerancia oral o derrame pleural/empiema indica hospitalización inmediata, antibióticos IV y evaluación ecográfica del derrame para toracocentesis/tubo pleural si está tabicado o es empiema.",
                    "descarte_distractores": [
                        "Los opioides antitusígenos están contraindicados en pediatría y agravan hipoventilación.",
                        "El derrame paraneumónico con empeoramiento clínico orienta a infección bacteriana complicada o empiema, nunca a suspender antibióticos.",
                        "Los esteroides inhalados no tratan neumonía bacteriana ni derrame pleural."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_pedi_c016",
            "troncal": "pedi",
            "subtema": "Nefrología pediátrica · Síndrome nefrótico idiopático (enfermedad por cambios mínimos)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "KDIGO Clinical Practice Guideline for Glomerular Diseases (2021/2024) · GPC IMSS síndrome nefrótico en pediatría (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Escolar de 5 años (18 kg) llevado a consulta por edema palpebral matutino desde hace 10 días que progresó a edema escrotal, ascitis y edema blando en miembros inferiores. TA 98/62 mmHg (percentil 50), sin hematuria macroscópica ni exantema. Laboratorios: albúmina sérica 1.8 g/dL, colesterol total 340 mg/dL, creatinina normal 0.4 mg/dL, C3/C4 normales, EGO con proteínas 4+ (índice proteína/creatinina 5.2 mg/mg) sin cilindros hemáticos.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c016_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por la edad (1–10 años), proteinuria en rango nefrótico, hipoalbuminemia (< 2.5–3 g/dL), hiperlipidemia y ausencia de hipertensión, hematuria o consumo de complemento, ¿cuál es la causa histológica más probable?",
                    "opciones": [
                        "Glomerulonefritis rápidamente progresiva por ANCA",
                        "Nefropatía membranosa secundaria a hepatitis B siempre",
                        "Glomerulonefritis posestreptocócica clásica",
                        "Enfermedad por cambios mínimos (síndrome nefrótico idiopático córticosensible en ~85–90 %)"
                    ],
                    "correcta": 3,
                    "explicacion": "Entre 1 y 10 años, ~85–90 % de los síndromes nefróticos idiopáticos puros (normotensos, sin hematuria macroscópica, función renal y C3 normales) corresponden a enfermedad por cambios mínimos y responden al tratamiento empírico con corticosteroides sin requerir biopsia inicial.",
                    "descarte_distractores": [
                        "Las glomerulonefritis rápidamente progresivas cursan con deterioro rápido de creatinina, hematuria dismórfica y cilindros hemáticos.",
                        "La nefropatía membranosa es mucho menos frecuente en preescolares y suele vincularse a causas secundarias o adolescentes.",
                        "La posestreptocócica da síndrome nefrítico (hematuria, HTA, oliguria y C3 bajo)."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c016_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la conducta diagnóstica y terapéutica inicial de primera elección en este debut típico (KDIGO)?",
                    "opciones": [
                        "Iniciar prednisona o prednisolona VO (2 mg/kg/día o 60 mg/m²/día, máx. 60 mg/día, por 4–6 semanas seguido de reducción en días alternos) sin realizar biopsia renal inicial",
                        "Realizar biopsia renal obligatoria antes de iniciar cualquier medicamento",
                        "Administrar ciclofosfamida intravenosa como primer fármaco de elección",
                        "Indicar restricción severa de proteínas de la dieta y furosemida sola sin corticoides"
                    ],
                    "correcta": 0,
                    "explicacion": "En el debut típico pediátrico (1–12 años, sin datos atípicos de síndrome nefrítico o hipocomplementemia), KDIGO indica iniciar corticoterapia oral empírica directa (prednisona 60 mg/m²/día o 2 mg/kg/día, máx. 60 mg/día × 4–6 sem, luego 40 mg/m² días alternos) y reservar biopsia para corticoresistencia (falta de remisión en 4–8 sem) o presentación atípica.",
                    "descarte_distractores": [
                        "La biopsia inicial no está indicada en debut típico por altísima probabilidad de respuesta a esteroide.",
                        "La ciclofosfamida es ahorradora de esteroide en recaídas frecuentes/corticorresistencia, nunca primera línea al debut.",
                        "Los diuréticos solos empeoran la depleción intravascular en anasarca y no inducen remisión glomerular."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c016_r3",
                    "enfoque": "complicacion",
                    "pregunta": "Durante una recaída con ascitis importante, el niño inicia súbitamente con fiebre de 39.3 °C, dolor abdominal difuso y signo de rebote. ¿Qué complicación infecciosa grave debe sospecharse primero y qué germen predomina?",
                    "opciones": [
                        "Apendicitis parasitaria por Enterobius como causa predominante",
                        "Peritonitis bacteriana espontánea (PBE), siendo Streptococcus pneumoniae el patógeno aislado con mayor frecuencia (seguido de bacilos gramnegativos como E. coli)",
                        "Colitis pseudomembranosa adquirida en comunidad sin antibióticos previos",
                        "Trombosis mesentérica por trombocitopenia severa"
                    ],
                    "correcta": 1,
                    "explicacion": "Los niños nefróticos pierden inmunoglobulinas (IgG) y factores del complemento (factor B/D) por la orina, presentando riesgo alto de infecciones por bacterias encapsuladas, destacando la peritonitis bacteriana espontánea por S. pneumoniae (requiere paracentesis diagnóstica y cobertura empírica IV p. ej. cefotaxima/ceftriaxona).",
                    "descarte_distractores": [
                        "Aunque siempre se valora abdomen quirúrgico, en un nefrótico con ascitis y fiebre la PBE neumocócica es una complicación clásica prioritaria.",
                        "Clostridioides difficile no explica peritonitis en ascitis sin exposición previa.",
                        "El síndrome nefrótico cursa con estado protrombótico (pérdida de antitrombina III), no trombocitopenia."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_pedi_c017",
            "troncal": "pedi",
            "subtema": "Endocrinología pediátrica · Cetoacidosis diabética (CAD) pediátrica",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ISPAD Clinical Practice Consensus Guidelines: DKA (2022) · DECISIONES-MEDICO filas 36–37 · GPC SSA/IMSS CAD pediátrica (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Escolar de 10 años (32 kg) con poliuria, polidipsia y pérdida de peso de 3 semanas que llega a urgencias por vómito, dolor abdominal y respiración profunda de Kussmaul. TA 96/60 mmHg, FC 128 lpm, llenado capilar 2 s, consciente pero somnoliento. Laboratorios: glucosa 460 mg/dL, pH venoso 7.12, HCO3 9 mEq/L, cetonas séricas elevadas, sodio 133 mEq/L, potasio sérico inicial 3.1 mEq/L.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c017_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Con pH venoso de 7.12 y bicarbonato de 9 mEq/L en presencia de hiperglucemia y cetonemia, ¿cómo se clasifica la gravedad de esta cetoacidosis diabética?",
                    "opciones": [
                        "CAD leve",
                        "CAD moderada",
                        "CAD moderada-grave en límite superior (pH 7.10–7.19 corresponde a moderada según ISPAD; < 7.10 es grave)",
                        "Estado hiperosmolar hiperglucémico puro sin acidosis"
                    ],
                    "correcta": 2,
                    "explicacion": "ISPAD 2022 clasifica la CAD pediátrica como: leve (pH 7.20–7.29 o HCO3 10–14), moderada (pH 7.10–7.19 o HCO3 5–9) y grave (pH < 7.10 o HCO3 < 5). Este escolar con pH 7.12 y HCO3 9 mEq/L entra en CAD moderada (cerca del umbral grave).",
                    "descarte_distractores": [
                        "CAD leve corresponde a pH ≥ 7.20 y bicarbonato ≥ 10 mEq/L.",
                        "Aunque es moderada, la opción C precisa exactamente los puntos de corte ISPAD frente a la gravedad (< 7.10 / < 5).",
                        "La presencia de cetonas positivas con acidosis pH 7.12 descarta EHH puro."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c017_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Dado que el potasio sérico inicial es de 3.1 mEq/L (< 3.5 mEq/L), ¿cuál es la regla de seguridad OBLIGATORIA antes de iniciar la infusión de insulina regular IV (ISPAD / MI & Urg Assist filas 36–37)?",
                    "opciones": [
                        "Administrar un bolo IV de insulina de 0.1 U/kg de inmediato seguido de infusión sin potasio",
                        "Administrar bicarbonato de sodio en bolo para subir primero el pH",
                        "Agregar potasio de golpe por catéter periférico sin diluir en 5 minutos",
                        "Bloquear/diferir el inicio de insulina hasta reponer potasio IV (una vez verificada diuresis) y elevar K+ a ≥ 3.5 mEq/L"
                    ],
                    "correcta": 3,
                    "explicacion": "Candado crítico en MI, Urg y ENARM (filas 36 y 37; ISPAD 2022): iniciar insulina con K+ < 3.5 mEq/L empuja potasio al compartimiento intracelular y precipita hipokalemia mortal y arritmias ventriculares. Se debe expandir volumen con NaCl 0.9 %, confirmar diuresis, reponer KCl IV y esperar K+ ≥ 3.5 mEq/L antes de encender la insulina (y en pediatría NUNCA se da bolo inicial de insulina IV).",
                    "descarte_distractores": [
                        "Dar insulina con K 3.1 mEq/L desencadena hipokalemia severa fatal; además el bolo inicial de insulina está contraindicado en pediatría por riesgo de edema cerebral.",
                        "El bicarbonato en CAD agrava hipokalemia, acidosis paradójica del SNC y riesgo de edema cerebral.",
                        "El potasio IV rápido en bolo sin dilución causa paro cardiaco por hiperkalemia aguda."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c017_r3",
                    "enfoque": "complicacion",
                    "pregunta": "Al iniciar la insulina (cuando K+ ya sea ≥ 3.5 mEq/L), ¿qué dosis se usa en pediatría y qué complicación neurológica devastadora se previene evitando cargas excesivas de volumen, bolo de insulina, bicarbonato y descenso osmolar rápido?",
                    "opciones": [
                        "Infusión continua de insulina regular a 0.05–0.1 U/kg/h SIN bolo inicial; se previene el edema cerebral agudo",
                        "Bolo de 0.2 U/kg seguido de 0.5 U/kg/h para prevenir necrosis tubular aguda",
                        "Insulina glargina SC única al ingreso para prevenir hipofosfatemia",
                        "Bicarbonato en infusión por 12 h para prevenir síndrome de Reye"
                    ],
                    "correcta": 0,
                    "explicacion": "En pediatría la insulina se administra en infusión continua sin bolo inicial (0.05–0.1 U/kg/h tras 1–2 h de hidratación inicial). La complicación más letal de la CAD infantil es el edema cerebral (signos de alarma: cefalea intensa, bradicardia relativa, ascenso de TA, letargo/irritabilidad), tratado de urgencia con manitol o NaCl 3 % y reducción del aporte hídrico.",
                    "descarte_distractores": [
                        "El bolo y dosis de 0.5 U/kg/h elevan el riesgo de edema cerebral e hipoglucemia grave.",
                        "Glargina subcutánea inicial no sustituye la insulina regular IV continua en cetoacidosis descompensada.",
                        "El bicarbonato se asocia estadísticamente a mayor incidencia de edema cerebral en niños con CAD."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "gyo-alto-rendimiento.json": [
        {
            "id": "enarm_gyo_c014",
            "troncal": "gyo",
            "subtema": "Obstetricia · Placenta previa vs desprendimiento prematuro de placenta normoinserta",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG / SMFM Obstetric Hemorrhage Guidelines · GPC IMSS hemorragia de la segunda mitad del embarazo (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Tercigesta de 34 años con antecedente de dos cesáreas previas, cursando embarazo de 33 semanas de gestación. Acude a urgencias obstétricas por presentar hace 1 hora sangrado transvaginal rojo brillante abundante de inicio súbito, completamente INDOLORO y sin antecedente de trauma. Signos vitales: TA 112/72 mmHg, FC 94 lpm; abdomen con tono uterino normal y blando, FCF 146 lpm reactiva.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c014_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por el antecedente de dos cesáreas previas y el cuadro de sangrado rojo rutilante indoloro con útero relajado y feto estable, ¿cuál es el diagnóstico más probable y qué maniobra está ESTRICTAMENTE CONTRAINDICADA de inicio?",
                    "opciones": [
                        "Desprendimiento prematuro de placenta; contraindicada la tocolisis únicamente",
                        "Placenta previa; está estrictamente CONTRAINDICADO realizar tacto vaginal antes de localizar la placenta por ultrasonido",
                        "Trabajo de parto en fase activa; realizar amniorrexis inmediata",
                        "Vasa previa rota obligadamente; aplicar fórceps en expulsivo"
                    ],
                    "correcta": 1,
                    "explicacion": "La placenta previa se caracteriza por metrorragia de la segunda mitad roja brillante, indolora, con útero normotónico, y se asocia fuertemente a cesáreas previas (así como riesgo de acretismo). Nunca debe hacerse tacto vaginal hasta descartarla por ecografía transabdominal/transvaginal cuidadosa porque puede desencadenar hemorragia catastrófica.",
                    "descarte_distractores": [
                        "El DPPNI cursa típicamente con dolor abdominal intenso, hipertonía uterina («útero leñoso»), sangrado oscuro (o hemorragia oculta) y deterioro de la FCF.",
                        "Con 33 SDG y sangrado rojo rutilante indoloro jamás debe efectuarse amniorrexis ni tacto digital a ciegas.",
                        "La vasa previa rota provoca sangrado coincidente con amniorrexis y bradicardia/patrón sinusoidal fetal súbito por exanguinación fetal."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c014_r2",
                    "enfoque": "diagnostico",
                    "pregunta": "En contraste, si otra gestante de 35 semanas con hipertensión crónica y consumo reciente de cocaína llegara con dolor abdominal intenso súbito, útero hipertónico doloroso y bradicardia fetal (FCF 85 lpm) con escaso sangrado oscuro, ¿qué entidad sospecharía?",
                    "opciones": [
                        "Placenta previa marginal benigna",
                        "Rotura de quiste ovárico simple sin repercusión obstétrica",
                        "Desprendimiento prematuro de placenta normoinserta (DPPNI / abruptio placentae)",
                        "Infección urinaria no complicada del tercer trimestre"
                    ],
                    "correcta": 2,
                    "explicacion": "Los principales factores de riesgo de DPPNI son hipertensión arterial/preeclampsia, trauma abdominal, tabaquismo y consumo de cocaína; se manifiesta con dolor uterino continuo, hipertonía/polisistolia, sangrado oscuro (no proporcional a choque si hay hematoma retroplacentario) y compromiso agudo del bienestar fetal.",
                    "descarte_distractores": [
                        "La placenta previa no causa hipertonía leñosa ni dolor súbito intenso como debut típico.",
                        "Un quiste simple no produce hipertonía uterina ni bradicardia fetal aguda.",
                        "Una infección urinaria no explica abdomen leñoso ni compromiso fetal súbito."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c014_r3",
                    "enfoque": "complicacion",
                    "pregunta": "Ante una paciente con antecedente de dos cesáreas previas y placenta previa de inserción anterior confirmada por ultrasonido actual, ¿qué patología de alto riesgo hemorrágico debe descartarse activamente mediante Doppler placentario o resonancia magnética antes del nacimiento?",
                    "opciones": [
                        "Coriocarcinoma posparto inmediato",
                        "Enfermedad hemolítica por incompatibilidad ABO",
                        "Síndrome de banda amniótica",
                        "Espectro de placenta acreta (acretismo / incretismo / percretismo placentario)"
                    ],
                    "correcta": 3,
                    "explicacion": "La combinación de placenta previa de localización anterior sobre cicatriz de cesáreas previas confiere un riesgo muy elevado de espectro de placenta acreta (hasta ~40 % con ≥ 2 cesáreas previas y placenta previa), lo que requiere planificación quirúrgica multidisciplinaria (frecuente cesárea-histerectomía programada a 34–35+6 SDG sin desprender placenta).",
                    "descarte_distractores": [
                        "El coriocarcinoma es una neoplasia trofoblástica rara y posterior al evento gestacional, no ligada a inserción anterior previa.",
                        "La incompatibilidad ABO depende del grupo sanguíneo, no de la cicatriz uterina.",
                        "Las bridas amnióticas no guardan relación con placenta previa ni cesáreas previas."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_gyo_c015",
            "troncal": "gyo",
            "subtema": "Ginecología · Síndrome de ovario poliquístico (SOP)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "International Evidence-Based Guideline for Assessment and Management of PCOS (2023) · GPC IMSS SOP (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Mujer de 26 años nuligesta con IMC de 31 kg/m². Consulta por oligomenorrea de 6 años de evolución (ciclos cada 50–70 días), acné facial persistente e hirsutismo moderado (Ferriman-Gallwey de 11 puntos). Prueba de embarazo negativa, TSH 1.9 mUI/L, prolactina 14 ng/mL, testosterona total elevada, glucemia en ayunas 104 mg/dL. Ultrasonido endovaginal: ovarios con volumen de 13 mL y 22 folículos periféricos de 2–9 mm cada uno.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c015_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Con qué criterios diagnósticos cumple esta paciente tras haber excluido embarazo, disfunción tiroidea e hiperprolactinemia?",
                    "opciones": [
                        "Criterios de Rotterdam (≥ 2 de 3: disfunción ovulatoria, hiperandrogenismo clínico/bioquímico y morfología ovárica poliquística)",
                        "Insuficiencia ovárica prematura autoinmune",
                        "Síndrome de Asherman por sinequias endometriales",
                        "Hiperplasia suprarrenal clásica perdedora de sal del adulto"
                    ],
                    "correcta": 0,
                    "explicacion": "Los criterios de Rotterdam (ratificados en la Guía Internacional SOP 2023) exigen ≥ 2 de 3 elementos: disfunción ovulatoria (oligo/anovulación), hiperandrogenismo (clínico como hirsutismo o bioquímico) y morfología poliquística en ultrasonido en adultas, tras excluir otras causas (tiroides, prolactina, hiperplasia suprarrenal no clásica con 17-OH-progesterona, etc.).",
                    "descarte_distractores": [
                        "La insuficiencia ovárica prematura cursa con FSH elevada y deficiencia estrogénica/folicular.",
                        "El síndrome de Asherman causa amenorrea tras legrado con endometrio adherido, sin hiperandrogenismo.",
                        "La hiperplasia suprarrenal perdedora de sal se manifiesta típicamente en etapa neonatal; la forma no clásica debe descartarse con 17-OHP basal, pero aquí ya cumple 3/3 criterios de SOP."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c015_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Si la paciente NO busca embarazo en este momento y desea regular ciclos menstruales, mejorar el hirsutismo y proteger el endometrio de hiperplasia, ¿qué manejo farmacológico es primera línea junto con cambios de estilo de vida?",
                    "opciones": [
                        "Letrozol diario de mantenimiento por 1 año",
                        "Anticonceptivos orales combinados (estrógeno + progestágeno; p. ej., dosis baja de etinilestradiol)",
                        "Testosterona tópica en dosis bajas",
                        "Ooforectomía bilateral laparoscópica"
                    ],
                    "correcta": 1,
                    "explicacion": "En mujeres con SOP sin deseo gestacional actual, la modificación de estilo de vida más anticonceptivos orales combinados (AOC) son la primera línea para regular el sangrado, prevenir hiperplasia/cáncer endometrial por estrógenos sin oposición, suprimir LH y elevar SHBG reduciendo andrógenos libres.",
                    "descarte_distractores": [
                        "El letrozol induce ovulación para buscar fertilidad, no regula de forma crónica ni previene embarazo.",
                        "Los andrógenos agravarían el hirsutismo y virilización.",
                        "La ooforectomía está contraindicada en una mujer joven con síndrome endocrino benigno."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c015_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Si dos años después la paciente desea embarazo y persiste anovulatoria tras bajar peso (descartado factor tubárico y masculino), ¿qué fármaco inductor de ovulación es actualmente de PRIMERA LÍNEA según la guía internacional 2023?",
                    "opciones": [
                        "Metformina sola en el 100 % sin otros inductores por ser superior en nacidos vivos",
                        "Danazol oral durante el ciclo ovulatorio",
                        "Letrozol (inhibidor de aromatasa), con mayores tasas de ovulación y nacido vivo y menor embarazo múltiple que el clomifeno",
                        "Análogos de GnRH en dosis supresoras continuas"
                    ],
                    "correcta": 2,
                    "explicacion": "Desde 2018 y reafirmado en la Guía Internacional SOP 2023, el letrozol desplazó al citrato de clomifeno como primera línea farmacológica para inducción de ovulación en SOP por lograr mayor tasa de nacido vivo y menor incidencia de embarazo múltiple.",
                    "descarte_distractores": [
                        "La metformina mejora sensibilidad a insulina pero es inferior al letrozol como inductor primario de fertilidad.",
                        "El danazol es androgénico, inhibe la ovulación y es teratogénico.",
                        "La supresión continua con GnRH bloquea el eje en lugar de inducir ovulación fisiológica."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_gyo_c016",
            "troncal": "gyo",
            "subtema": "Ginecología oncológica · Cáncer de mama y tamizaje",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "GPC IMSS Diagnóstico y tratamiento del cáncer de mama (clave y año POR PRECISAR) · NCCN Breast Cancer",
            "nom_ref": "NOM-041-SSA2-2011",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["gpc_nom", "salud_publica"],
            "vineta": "Mujer de 52 años en posmenopausia que acude con resultado de mastografía bilateral de tamizaje reportada como BI-RADS 4C por microcalcificaciones pleomórficas agrupadas asociadas a nódulo espiculado de 1.8 cm en cuadrante superoexterno de mama derecha, palpable como lesión dura, mal delimitada e indolora, sin adenopatías axilares palpables.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c016_r1",
                    "enfoque": "prevencion",
                    "pregunta": "Según la NOM-041-SSA2-2011 en México para población femenina de riesgo promedio, ¿a partir de qué edad y con qué periodicidad se indica la mastografía de tamizaje?",
                    "opciones": [
                        "A partir de los 25 años de edad cada 5 años exclusivamente",
                        "Únicamente cuando existe descarga sanguinolenta por el pezón",
                        "Solo en mujeres mayores de 65 años anualmente",
                        "Cada 2 años en mujeres de 40 a 69 años de edad (junto con autoexploración mensual desde los 20 y examen clínico anual desde los 25 años)"
                    ],
                    "correcta": 3,
                    "explicacion": "La NOM-041-SSA2-2011 vigente en México establece mastografía de tamizaje bienal para mujeres de 40 a 69 años (examen clínico anual desde los 25 y enseñanza de autoexploración desde los 20 años).",
                    "descarte_distractores": [
                        "En < 40 años con mama densa de riesgo promedio no se realiza mastografía de tamizaje rutinaria.",
                        "La telorrea hemática es un signo diagnóstico sintomático, no tamizaje en población sana.",
                        "Empezar hasta los 65 años deja sin detección el grupo etario mexicano con mayor incidencia (40–65 años)."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c016_r2",
                    "enfoque": "estandar_oro",
                    "pregunta": "Con mastografía BI-RADS 4C (alta sospecha de malignidad, 50–95 %) y nódulo palpable de 1.8 cm, ¿cuál es el procedimiento diagnóstico definitivo de elección previo a decidir cirugía o neoadyuvancia?",
                    "opciones": [
                        "Biopsia percutánea con aguja gruesa de corte (tru-cut) guiada por imagen, con determinación de RE, RP, HER2 y Ki-67",
                        "Repetir la mastografía en 6 meses (como si fuera BI-RADS 3)",
                        "Mastectomía radical inmediata sin confirmación histológica ni inmunohistoquímica",
                        "Tomar únicamente CA-15-3 sérico"
                    ],
                    "correcta": 0,
                    "explicacion": "Todo BI-RADS 4 o 5 obliga a confirmación histológica mediante biopsia con aguja de corte grueso (tru-cut), que permite diagnóstico de invasión vs in situ y análisis inmunohistoquímico (receptores de estrógeno/progesterona, HER2 y Ki-67) indispensable antes de planear el tratamiento.",
                    "descarte_distractores": [
                        "El seguimiento a 6 meses aplica solo a BI-RADS 3 (probablemente benigno < 2 %), jamás en BI-RADS 4C.",
                        "Nunca se realiza mastectomía sin biopsia e inmunohistoquímica previa.",
                        "El marcador CA-15-3 no sirve para diagnóstico primario de cáncer de mama."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c016_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "La biopsia confirma carcinoma ductal infiltrante luminal A (RE+, RP+, HER2 negativo), T1c N0 clínico (ganglios negativos en ecografía axilar), sin metástasis a distancia. Si la paciente opta por cirugía conservadora de mama (tumorectomía con márgenes negativos) y biopsia de ganglio centinela, ¿qué tratamiento locorregional complementario estándar requiere para igualar la supervivencia de mastectomía?",
                    "opciones": [
                        "Quimioterapia citotóxica sola sin radioterapia ni hormonoterapia",
                        "Radioterapia adyuvante al lecho mamario restante más terapia endocrina adyuvante (tamoxifeno o inhibidor de aromatasa en posmenopausia)",
                        "Vigilancia sin ningún tratamiento adicional tras márgenes libres",
                        "Tratamiento dirigido con trastuzumab pese a HER2 negativo"
                    ],
                    "correcta": 1,
                    "explicacion": "La cirugía conservadora de mama seguida de radioterapia adyuvante logra supervivencia global equivalente a la mastectomía; además, al expresar receptores hormonales (RE+/RP+) en posmenopausia, la hormonoterapia (inhibidor de aromatasa o tamoxifeno) reduce significativamente recurrencia y mortalidad.",
                    "descarte_distractores": [
                        "Omitir radioterapia tras tumorectomía eleva sustancialmente la recurrencia local y reduce supervivencia.",
                        "Los tumores RE+ requieren bloqueo hormonal adyuvante prolongado.",
                        "El trastuzumab actúa únicamente en tumores con sobreexpresión/amplificación HER2 positiva."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "cx-alto-rendimiento.json": [
        {
            "id": "enarm_cx_c013",
            "troncal": "cx",
            "subtema": "Cirugía general · Hernia inguinal encarcelada y estrangulada",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "HerniaSurge World Guidelines for Groin Hernia Management (2018/2023) · GPC IMSS hernia inguinal (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/cx/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Hombre de 68 años con antecedente de aumento de volumen inguinal derecho reducible de 3 años. Acude a urgencias por dolor inguinal intenso súbito de 8 horas de evolución tras cargar peso, acompañado de náusea y dos vómitos biliosos. Exploración: TA 110/70 mmHg, FC 108 lpm, T 38.1 °C, masa inguinal derecha por arriba del ligamento inguinal de 6 cm, irreductible, indurada, muy dolorosa y con eritema y edema cutáneo suprayacente.",
            "reactivos": [
                {
                    "id": "enarm_cx_c013_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por el dolor intenso continuo, irreductibilidad, fiebre, taquicardia y eritema cutáneo suprayacente, ¿cuál es el diagnóstico clínico prioritario y qué maniobra está CONTRAINDICADA?",
                    "opciones": [
                        "Hernia inguinal reducible simple; realizar reducción manual enérgica (taxis)",
                        "Hidrocele comunicante del adulto; realizar punción evacuadora en consultorio",
                        "Hernia inguinal estrangulada (compromiso vascular isquémico del contenido); está CONTRAINDICADO intentar reducción manual (taxis)",
                        "Adenitis inguinal tuberculosa; iniciar observación 15 días"
                    ],
                    "correcta": 2,
                    "explicacion": "Cuando una hernia irreducible presenta datos de sufrimiento vascular o necrosis del asa (dolor desproporcionado, fiebre, taquicardia, leucocitosis/lactato, eritema o cambio de coloración cutánea), se diagnostica estrangulación. Intentar taxis está contraindicado porque puede reintroducir un segmento intestinal necrótico o perforado a la cavidad peritoneal.",
                    "descarte_distractores": [
                        "Intentar taxis con signos de estrangulación provoca perforación iatrogénica o choque séptico intraabdominal.",
                        "Puncionar una masa herniaria perfora el intestino contenido.",
                        "El dolor agudo con vómito bilioso y masa previa inguinal corresponde a complicación herniaria aguda, no adenitis crónica."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c013_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Además de ayuno, reanimación hídrica IV, sonda nasogástrica si oclusión y cobertura antibiótica preoperatoria, ¿cuál es la conducta quirúrgica definitiva?",
                    "opciones": [
                        "Diferir la cirugía 7 días esperando ultrasonido ambulatorio",
                        "Prescribir braguero inguinal y analgesia oral exclusivamente",
                        "Colonoscopia de urgencia antes de entrar a quirófano",
                        "Exploración quirúrgica de urgencia inmediata para valorar viabilidad del contenido, resecar segmento necrótico si existe y reparar el defecto"
                    ],
                    "correcta": 3,
                    "explicacion": "Toda hernia estrangulada es una emergencia quirúrgica absoluta que requiere reanimación breve paralela al paso a quirófano para liberar el anillo, evaluar reperfusión del asa tras calor húmedo (resección/anastomosis si está necrótica) y reparar el canal inguinal.",
                    "descarte_distractores": [
                        "Cada hora de retraso incrementa necrosis transmural, perforación y mortalidad.",
                        "Los bragueros son ineficaces y agravan isquemia.",
                        "La colonoscopia no resuelve hernias ni está indicada en oclusión inguinal estrangulada."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c013_r3",
                    "enfoque": "fisiopatologia",
                    "pregunta": "Anatómicamente en la reparación del canal inguinal, ¿qué referencia distingue una hernia inguinal indirecta de una directa?",
                    "opciones": [
                        "La indirecta protruye LATERAL a los vasos epigástricos inferiores a través del anillo inguinal profundo; la directa protruye MEDIAL a ellos en el triángulo de Hesselbach",
                        "La indirecta aparece siempre por debajo del ligamento inguinal (conducto femoral)",
                        "La directa desciende siempre hasta el escroto por persistencia del proceso vaginal",
                        "Ambas protruyen exactamente por el mismo orificio lateral al músculo recto abdominal"
                    ],
                    "correcta": 0,
                    "explicacion": "La hernia inguinal indirecta sale lateral a los vasos epigástricos inferiores por el anillo inguinal profundo (siguiendo el cordón espermático/ligamento redondo, pudiendo llegar al escroto), mientras que la directa protruye por debilidad de la fascia transversalis en el triángulo de Hesselbach (medial a vasos epigástricos inferiores, lateral al recto abdominal y superior al ligamento inguinal).",
                    "descarte_distractores": [
                        "Por debajo del ligamento inguinal y medial a la vena femoral protruye la hernia femoral (crural), más frecuente en mujeres y de mayor riesgo de estrangulación.",
                        "El descenso escrotal por persistencia del proceso vaginal corresponde a la hernia indirecta.",
                        "Sus sitios anatómicos respecto a los vasos epigástricos inferiores son opuestos."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_cx_c014",
            "troncal": "cx",
            "subtema": "Trauma · Trauma craneoencefálico y hematoma epidural vs subdural",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ATLS 10.ª/11.ª ed. (ACS) · Brain Trauma Foundation Guidelines · GPC IMSS TCE (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/urg/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Hombre de 24 años que recibió golpe directo con bate en región temporal derecha. Presentó pérdida breve del estado de alerta de 1 minuto seguida de un periodo lúcido de 45 minutos conversando normal; posteriormente desarrolla deterioro rápido del sensorio con Glasgow de 8 (O2 V2 M4), anisocoria por midriasis arreactiva derecha y hemiparesia izquierda. TA 168/92 mmHg, FC 52 lpm.",
            "reactivos": [
                {
                    "id": "enarm_cx_c014_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por el mecanismo de impacto temporal, «intervalo lúcido», anisocoria ipsilateral (herniación uncal), hemiparesia contralateral y tríada de Cushing (hipertensión + bradicardia), ¿qué lesión espera encontrar en la tomografía simple de cráneo?",
                    "opciones": [
                        "Hematoma subdural crónico en forma de media luna que cruza suturas por ruptura de venas puente",
                        "Hematoma epidural agudo como colección hiperdensa biconvexa (lenticular) que no cruza líneas de sutura, típicamente por lesión de la arteria meníngea media",
                        "Hemorragia subaracnoidea aneurismática pura de fosa posterior sin trauma óseo",
                        "Atrofia cortical difusa sin efecto de masa"
                    ],
                    "correcta": 1,
                    "explicacion": "El hematoma epidural agudo ocurre clásicamente tras fractura de la escama temporal con laceración de la arteria meníngea media. Al sangrar a presión arterial entre tabla interna y duramadre firmemente adherida a suturas, produce forma lenticular biconvexa delimitada por suturas; tras intervalo lúcido puede herniar rápidamente (midriasis ipsilateral del III par + hemiparesia contralateral).",
                    "descarte_distractores": [
                        "El subdural adopta forma de media luna (cóncava-convexa), sí cruza suturas y suele verse en ancianos o trauma por aceleración/desaceleración rompiendo venas puente.",
                        "El cuadro focal con intervalo lúcido tras golpe temporal directo es típico de sangrado arterial epidural, no aneurismático.",
                        "La anisocoria, bradicardia e hipertensión indican hipertensión intracraneal aguda con herniación."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c014_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Con Glasgow de 8 y signos clínicos de herniación uncal inminente, ¿cuáles son las prioridades inmediatas antes y durante el traslado urgente a neurocirugía (ATLS)?",
                    "opciones": [
                        "Posición de Trendelenburg y restricción de oxígeno para bajar presión arterial sistólica a 70 mmHg",
                        "Administrar dexametasona 16 mg IV como tratamiento principal del hematoma traumático",
                        "Asegurar vía aérea definitiva (intubación endotraqueal evitando hipoxemia e hipotensión), cabecera a 30°, hiperosmolar IV (manitol o NaCl 3 %) ante herniación y craneotomía descompresiva de emergencia",
                        "Realizar punción lumbar urgente antes de la tomografía"
                    ],
                    "correcta": 2,
                    "explicacion": "Con Glasgow ≤ 8 se asegura la vía aérea mediante intubación con secuencia rápida neuroprotectora, manteniendo PaCO2 normocápnica (solo hiperventilación breve puente mientras llega manitol/NaCl hipertónico ante herniación activa) y evitando estrictamente los dos grandes asesinos secundarios del TCE: hipotensión (PAS < 90–110) e hipoxemia; la evacuación neuroquirúrgica urgente es definitiva.",
                    "descarte_distractores": [
                        "La hipotensión dispara la lesión cerebral secundaria isquémica al caer la presión de perfusión cerebral (PPC = PAM − PIC) y Trendelenburg sube la PIC.",
                        "Los corticosteroides están CONTRAINDICADOS en trauma craneoencefálico (estudio CRASH demostró mayor mortalidad).",
                        "La punción lumbar está estrictamente contraindicada ante sospecha de efecto de masa/herniación."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c014_r3",
                    "enfoque": "estudio_inicial",
                    "pregunta": "En adultos mayores con atrofia cerebral que sufren traumatismo leve (incluso olvidado) y presentan cefalea subaguda y deterioro cognitivo progresivo semanas después, ¿qué hematoma y morfología tomográfica predomina?",
                    "opciones": [
                        "Hematoma epidural subagudo en fosa posterior exclusivamente",
                        "Neumoencéfalo a tensión arterial por arteria oftálmica",
                        "Hemorragia talámica hipertensiva espontánea",
                        "Hematoma subdural crónico (colección hipodensa o isodensa en media luna por ruptura de venas puente corticales)"
                    ],
                    "correcta": 3,
                    "explicacion": "La atrofia cortical en ancianos y alcohólicos tensa las venas puente entre corteza y senos venosos; un trauma menor puede desgarrarlas generando hematoma subdural crónico (imagen hipodensa cóncavo-convexa / semilunar que cruza suturas y respeta la hoz/tentorio).",
                    "descarte_distractores": [
                        "El epidural es agudo y de origen predominantemente arterial tras impacto directo.",
                        "El neumoencéfalo requiere fractura de base de cráneo con entrada de aire.",
                        "La hemorragia talámica ocurre en parénquima cerebral profundo asociada a hipertensión crónica."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "ingles-medico.json": [
        {
            "id": "enarm_ingles_c011",
            "troncal": "mi",
            "subtema": "Rheumatology · Acute gout flare vs septic arthritis",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACR Guideline for the Management of Gout (2020) · GPC IMSS artritis gotosa aguda (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "A 55-year-old man with obesity, hypertension on hydrochlorothiazide and chronic kidney disease stage 3a wakes up with severe pain, warmth, erythema and swelling in his right first metatarsophalangeal joint (podagra) over the last 8 hours. Temperature is 37.6 °C. He had two similar self-limited episodes in the past year after heavy alcohol intake.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c011_r1",
                    "enfoque": "estandar_oro",
                    "pregunta": "Although the presentation is classic for acute podagra, what diagnostic procedure confirms crystal-induced arthritis and definitively rules out concomitant septic arthritis before committing solely to anti-inflammatory therapy?",
                    "opciones": [
                        "Diagnostic arthrocentesis with synovial fluid Gram stain/culture and polarized light microscopy showing strongly negatively birefringent, needle-shaped intracellular monosodium urate crystals",
                        "Single serum uric acid measurement alone (which can be normal or low during an acute flare)",
                        "Plain foot radiograph looking for bone erosions only",
                        "Immediate empiric allopurinol challenge test"
                    ],
                    "correcta": 0,
                    "explicacion": "La artrocentesis con análisis de líquido sinovial (tinción de Gram, cultivo y microscopía con luz polarizada) es el estándar de oro: los cristales de urato monosódico tienen forma de aguja con birrefringencia negativa intensa (amarillos paralelos al eje del compensador) y la tinción/cultivo descartan artritis séptica, dado que el ácido úrico sérico suele descender transitoriamente en el ataque agudo.",
                    "descarte_distractores": [
                        "Un ácido úrico normal durante el brote agudo no descarta gota ni excluye infección articular.",
                        "En brotes iniciales la radiografía solo muestra edema de partes blandas; las erosiones en sacabocado aparecen años después.",
                        "El alopurinol no tiene papel diagnóstico y nunca se utiliza como prueba provocadora."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_ingles_c011_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "In this patient with stage 3a chronic kidney disease and acute gout flare (once septic arthritis is excluded), which anti-inflammatory management is safest and most appropriate acutely, and how should urate-lowering therapy (allopurinol) be handled?",
                    "opciones": [
                        "High-dose indomethacin 50 mg tid without gastroprotection plus immediate high-dose probenecid",
                        "Oral or intra-articular corticosteroid (e.g., prednisone short course) avoiding nephrotoxic NSAIDs in CKD; do NOT stop chronic allopurinol if already taking it, or start urate-lowering therapy after flare control with prophylaxis",
                        "Intravenous vancomycin and immediate surgical synovectomy",
                        "Double-strength allopurinol 600 mg/day on day 1 as the only analgesic"
                    ],
                    "correcta": 1,
                    "explicacion": "En gota aguda se emplean AINE, colchicina a dosis baja (< 12–24 h de inicio) o corticosteroides (orales o intraarticulares); en ERC/úlcera se prefieren corticosteroides evitando AINE nefrotóxicos. El alopurinol NO trata el dolor agudo (y si ya lo toma no debe suspenderse porque las fluctuaciones bruscas prolongan el brote).",
                    "descarte_distractores": [
                        "Las dosis altas de indometacina en enfermedad renal crónica aumentan lesión renal aguda y sangrado digestivo.",
                        "Sin infección bacteriana no está indicada sinovectomía ni antibióticos IV.",
                        "El alopurinol carece de efecto antiinflamatorio y dar dosis altas de entrada sin profilaxis precipita más ataques agudos."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_ingles_c012",
            "troncal": "gyo",
            "subtema": "Obstetrics & Gynecology · Postpartum endometritis",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG Postpartum Infection Guidance · GPC IMSS infección puerperal (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "A 26-year-old woman on postoperative day 2 after an emergency cesarean delivery performed following 20 hours of ruptured membranes develops fever of 38.7 °C, chills, lower abdominal pain and malaise. On physical exam, the surgical incision is clean and dry without erythema or fluctuance, lungs are clear, breasts are soft without focal redness, and the uterine fundus is boggy and markedly tender with foul-smelling lochia.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c012_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Based on timing (> 24 hours after prolonged rupture of membranes and cesarean delivery), fever, marked uterine fundal tenderness and foul-smelling lochia with a clean incision, what is the most likely diagnosis?",
                    "opciones": [
                        "Normal physiologic breast engorgement",
                        "Superficial abdominal wound cellulitis",
                        "Postpartum endometritis (polymicrobial ascending uterine infection)",
                        "Septic pelvic thrombophlebitis as initial day-2 assumption"
                    ],
                    "correcta": 2,
                    "explicacion": "El factor de riesgo más importante para endometritis posparto es el parto por cesárea (especialmente urgente tras ruptura prolongada de membranas y múltiples tactos); es una infección polimicrobiana (aerobios + anaerobios) con fiebre, taquicardia, dolor exquisito a la palpación del fondo uterino y loquios fétidos.",
                    "descarte_distractores": [
                        "La congestión mamaria puede elevar levemente la temperatura (< 24 h), pero no produce sensibilidad uterina ni loquios fétidos.",
                        "La incisión abdominal se reporta limpia, seca y sin eritema ni fluctuación.",
                        "La tromboflebitis pélvica séptica se sospecha después, cuando la fiebre persiste > 48–72 h pese a antibióticos adecuados en endometritis."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_ingles_c012_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "What is the gold-standard empiric intravenous antibiotic regimen for postpartum endometritis (covering Gram-positives, Gram-negatives and beta-lactamase-producing anaerobes) until the patient is afebrile for 24–48 hours?",
                    "opciones": [
                        "Oral amoxicillin monotherapy outpatient",
                        "IV vancomycin alone for 14 days",
                        "Oral nitrofurantoin for 5 days",
                        "IV clindamycin plus IV gentamicin (adding ampicillin if no improvement in 48–72 h to cover Enterococcus)"
                    ],
                    "correcta": 3,
                    "explicacion": "El esquema de elección clásica en endometritis poscesárea es clindamicina (900 mg IV c/8 h) más gentamicina (5 mg/kg/día IV o esquema c/8 h), continuando hasta 24–48 h afebril y asintomática sin requerir curso oral posterior salvo bacteriemia. Si persiste fiebre a las 48 h se añade ampicilina por cobertura de Enterococcus y se descarta absceso/tromboflebitis pélvica séptica.",
                    "descarte_distractores": [
                        "La vía oral en monoterapia es inadecuada e insuficiente para anaerobios productores de betalactamasa tras cesárea.",
                        "La vancomicina carece de actividad frente a bacilos gramnegativos y anaerobios pélvicos clave.",
                        "La nitrofurantoína actúa únicamente en vías urinarias inferiores."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ]
}

# Verificar cuentas exactas del lote (+40 reactivos, 12/20/8 F/M/D, [10,10,10,10] A/B/C/D)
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

assert tot_casos == 80 and tot_r == 240, (tot_casos, tot_r)
assert tot_dif == {"facil": 72, "media": 120, "dificil": 48}, tot_dif
assert tot_corr == [60, 60, 60, 60], tot_corr

# 2) Actualizar apps/enarm/index.html -> v1.10 (71 pruebas)
h_path = APP / "index.html"
h_raw = rd(str(h_path))
h = h_raw.replace("\r\n", "\n")
h = rep(h, '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.9</span></h1>', '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.10</span></h1>')
h = rep(h, '<h4>Autodiagnóstico (70 pruebas)</h4>', '<h4>Autodiagnóstico (71 pruebas)</h4>')
h = rep(h, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (70)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (71)</button>')
h = rep(h, '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.9</span> · Parte de Resident Assist.</b></p>', '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.10</span> · Parte de Resident Assist.</b></p>')
h = rep(h, '<div class="app-foot">ENARM Assist v1.9 · Offline · Contenido en borrador</div>', '<div class="app-foot">ENARM Assist v1.10 · Offline · Contenido en borrador</div>')
h = rep(h, 'const ENARM_CFG = { id: "enarm", version: "1.9", cacheName: "enarm-v1.9", prefix: "ra_v1_enarm_", tests: 70,', 'const ENARM_CFG = { id: "enarm", version: "1.10", cacheName: "enarm-v1.10", prefix: "ra_v1_enarm_", tests: 71,')

h = rep(
    h,
    '        await t("65. Bancos v1.9: los 200 reactivos tienen dificultad calibrada 30/50/20 (60/100/40)", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 200 && d.sin_etiqueta === 0 && d.facil === 60 && d.media === 100 && d.dificil === 40;\n'
    '        });',
    '        await t("65. Bancos v1.10: los 240 reactivos tienen dificultad calibrada 30/50/20 (72/120/48)", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 240 && d.sin_etiqueta === 0 && d.facil === 72 && d.media === 120 && d.dificil === 48;\n'
    '        });',
)

h = rep(
    h,
    '        await t("69. Bancos v1.9: 66 casos en borrador sin sesgo de letra (50/50/50/50) y anclas clínicas", () => {\n'
    '          if (!S.D) return false;\n'
    '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
    '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
    '          const epoc = S.D.rx.enarm_mi_c014_r2, piloro = S.D.rx.enarm_pedi_c014_r2, exp = S.D.rx.enarm_cx_c010_r2;\n'
    '          return S.D.casos.length === 66 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "50/50/50/50" &&\n'
    '            !!epoc && /Prednisona 40 mg VO al día durante 5 días/.test(epoc.r.opciones[epoc.r.correcta]) &&\n'
    '            !!piloro && /Ultrasonido abdominal/.test(piloro.r.opciones[piloro.r.correcta]) &&\n'
    '            !!exp && /antibioticoterapia IV precoz/i.test(exp.r.opciones[exp.r.correcta]);\n'
    '        });',
    '        await t("69. Bancos v1.9: anclas clínicas de EPOC, estenosis hipertrófica del píloro y fractura expuesta", () => {\n'
    '          if (!S.D) return false;\n'
    '          const epoc = S.D.rx.enarm_mi_c014_r2, piloro = S.D.rx.enarm_pedi_c014_r2, exp = S.D.rx.enarm_cx_c010_r2;\n'
    '          return S.D.casos.length >= 66 && SCH.sesgoCorrectas(S.D.bancos).sesgo === false &&\n'
    '            !!epoc && /Prednisona 40 mg VO al día durante 5 días/.test(epoc.r.opciones[epoc.r.correcta]) &&\n'
    '            !!piloro && /Ultrasonido abdominal/.test(piloro.r.opciones[piloro.r.correcta]) &&\n'
    '            !!exp && /antibioticoterapia IV precoz/i.test(exp.r.opciones[exp.r.correcta]);\n'
    '        });',
)

TEST_70_71 = (
    '        await t("70. Bancos v1.10: 80 casos en borrador sin sesgo de letra (60/60/60/60) y anclas clínicas", () => {\n'
    '          if (!S.D) return false;\n'
    '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
    '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
    '          const erc = S.D.rx.enarm_mi_c018_r3, cadk = S.D.rx.enarm_pedi_c017_r2, pp = S.D.rx.enarm_gyo_c014_r1;\n'
    '          return S.D.casos.length === 80 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "60/60/60/60" &&\n'
    '            !!erc && /atorvastatina a tope de 20 mg/i.test(erc.r.opciones[erc.r.correcta]) && /rosuvastatina.*10 mg/i.test(erc.r.opciones[erc.r.correcta]) &&\n'
    '            !!cadk && /3\\.5 mEq\\/L/.test(cadk.r.opciones[cadk.r.correcta]) &&\n'
    '            !!pp && /CONTRAINDICADO realizar tacto vaginal/.test(pp.r.opciones[pp.r.correcta]);\n'
    '        });\n'
    '        await t("71. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {'
)

h = rep(
    h,
    '        await t("70. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {',
    TEST_70_71,
)
wr(str(h_path), eol(h_raw, h))

# 3) Actualizar apps/enarm/sw.js -> enarm-v1.10
sw_path = APP / "sw.js"
sw_raw = rd(str(sw_path))
sw = rep(sw_raw.replace("\r\n", "\n"), 'const CACHE_NAME = "enarm-v1.9";', 'const CACHE_NAME = "enarm-v1.10";')
wr(str(sw_path), eol(sw_raw, sw))

print("OK ENARM v1.10 parcheada:", tot_casos, "casos,", tot_r, "reactivos, F/M/D:", tot_dif, "A/B/C/D:", tot_corr)
